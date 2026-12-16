"""Run a DWSIM cross-check of ethylene-oxide-1 on a temporary copy (DESIGN.md D-012).

    python scripts/dwsim-crosscheck/run.py gas-loop|columns [--cheme PATH-TO-cheme]

The plant's own `process/simulation.yaml` runs what the flowsheet AS DRAWN lets DWSIM carry.
Two parts of the plant are drawn with more than one energy stream on one unit, which DWSIM
refuses ("more than one energy stream per duty"):

- gas-loop: R-101 raises steam for four consumers (Q1 to Q4);
- columns: the stripper (step C102, equipment C-201) has two reboiler streams (Q1 and Q5), the EO
  column (step C104, equipment C-202) an auxiliary-power stream P6 beside its reboiler Q3, the
  product chiller (step E104, equipment E-204) a power stream P5 beside its cooling Q14.

For each label this script copies the plant to a temporary folder, deletes the named energy
streams from the COPY's flowsheet (nothing else: no stream value, spec or composition changes),
installs scripts/dwsim-crosscheck/<label>.yaml as the copy's process/simulation.yaml and runs
`cheme process simulate --check` there. It writes nothing into the plant.

Because the copy keeps only ONE of a unit's energy streams, `simulate`'s own deviation line for
that stream (for example `[Q1] duty simulated 26502.8 kW, calculated 12691.1 kW`) compares DWSIM's
whole duty with a single stream and contradicts DESIGN.md D-013. The script therefore reads the
dropped streams' duties from the flowsheet BEFORE deleting them and prints the comparison D-013
makes, summed over all the unit's streams (R-101: Q1 + Q2 + Q3 + Q4; the stripper's reboiler:
Q1 + Q5), so that a re-run shows drift. Nothing runs this script in CI (DESIGN.md D-012).
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DROP = {
    "gas-loop": ("Q2", "Q3", "Q4"),
    "columns": ("Q5", "P5", "P6"),
}
# What DWSIM's one remaining energy stream stands for: the flowsheet streams to sum (kept and dropped),
# the DWSIM line that reports the unit's whole duty (always printed, unlike the deviation line), the
# unit's name and a note.
COMPARE = {
    "gas-loop": (("Q1", "Q2", "Q3", "Q4"), re.compile(r"^R101: (-?[0-9.]+) kW", re.M), "R101 shell duty",
                 "specified conversions: this checks arithmetic and the gas's sensible heat, not the reaction heat"),
    "columns": (("Q1", "Q5"), re.compile(r"^C102: .*reboiler ([0-9.]+) kW", re.M), "C102 reboiler",
                "at a TUNED reflux of 5.0 with a total condenser on the dissolved gases: not a duty claim"
                " (DESIGN.md D-014 item 1)"),
}
NOTES = {
    "gas-loop": ("NOTE: Q7 (E-102's trim cooling, {Q7} kW) is not simulated (the info line above): the hot side stops at the"
                 " exchanger's own outlet, so S9's simulated temperature is that intermediate temperature and the"
                 " warning on S9 is an artefact of the dropped trim duty, not a difference (DESIGN.md D-012, D-013)."),
    "columns": ("NOTE: the cheme.process-sim-utility-level [E104, CW] warning comes from modelling a refrigerated"
                " chiller as a cooling-water cooler; the composition-sum warnings are shortcut columns that do not"
                " re-close their outlets (DESIGN.md D-013)."),
}
DUTY = re.compile(r"^\s+- \{id: ([A-Z]+[0-9]+), .*?duty: \{value: ([0-9.eE+-]+),")


def flowsheet_duties(lines: list[str]) -> dict[str, float]:
    """Duties (kW) of the flow-style energy-stream lines of the flowsheet, read-only."""
    duties = {}
    for ln in lines:
        m = DUTY.match(ln)
        if m:
            duties[m.group(1)] = float(m.group(2))
    return duties


def compare(label: str, duties: dict[str, float], out: str) -> None:
    ids, unit_re, what, caveat = COMPARE[label]
    hit = unit_re.search(out)
    missing = [i for i in ids if i not in duties]
    if missing or not hit:
        print(f"comparison: could not read {missing or what} - read the run above by hand (DESIGN.md D-013)")
        return
    flow = sum(duties[i] for i in ids)
    sim = abs(float(hit.group(1)))
    ratio = sim / flow
    diff = f"x{ratio:.1f}" if ratio >= 2 or ratio <= 0.5 else f"{100 * (ratio - 1):+.1f} %"
    print(f"comparison (flowsheet duties summed, as D-013 does): {' + '.join(ids)} = {flow:.0f} kW"
          f" vs DWSIM {what} {sim:.0f} kW ({diff}); {caveat}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("label", choices=sorted(DROP))
    ap.add_argument("--cheme", default=os.environ.get("CHEME", "cheme"))
    args = ap.parse_args()

    with tempfile.TemporaryDirectory(prefix=f"eo-{args.label}-") as tmp:
        work = Path(tmp) / "plant"
        shutil.copytree(
            ROOT, work,
            ignore=shutil.ignore_patterns(".git", ".claude", "runs", "__pycache__"),
        )
        flowsheet = work / "process/flowsheet.yaml"
        pattern = re.compile(r"^\s+- \{id: (" + "|".join(DROP[args.label]) + r"),")
        lines = flowsheet.read_text(encoding="utf-8").split("\n")
        duties = flowsheet_duties(lines)  # read BEFORE the streams are dropped from the copy
        kept = [ln for ln in lines if not pattern.match(ln)]
        if len(lines) - len(kept) != len(DROP[args.label]):
            raise SystemExit(f"expected to drop {DROP[args.label]}, dropped {len(lines) - len(kept)} lines")
        flowsheet.write_text("\n".join(kept), encoding="utf-8")
        shutil.copy(ROOT / f"scripts/dwsim-crosscheck/{args.label}.yaml", work / "process/simulation.yaml")
        stale = work / "process/simulation-run.json"
        if stale.exists():
            stale.unlink()
        done = subprocess.run([args.cheme, "process", "simulate", "--check"], cwd=work,
                              capture_output=True, text=True)
        sys.stdout.write(done.stdout)
        sys.stderr.write(done.stderr)
        compare(args.label, duties, done.stdout + done.stderr)
        if args.label in NOTES:
            print(NOTES[args.label].format(Q7=f"{duties.get('Q7', float('nan')):.0f}"))
        print(f"(run on a temporary copy without {', '.join(DROP[args.label])}; exit code {done.returncode}:"
              " 1 is normal, it only reports deviations)")
        return 0 if done.returncode in (0, 1) else done.returncode


if __name__ == "__main__":
    raise SystemExit(main())
