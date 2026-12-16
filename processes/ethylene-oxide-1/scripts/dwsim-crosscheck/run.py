"""Run a DWSIM cross-check of ethylene-oxide-1 on a temporary copy (DESIGN.md D-012).

    python scripts/dwsim-crosscheck/run.py gas-loop|columns [--cheme PATH-TO-cheme]

The plant's own `process/simulation.yaml` runs what the flowsheet AS DRAWN lets DWSIM carry.
Two parts of the plant are drawn with more than one energy stream on one unit, which DWSIM
refuses ("more than one energy stream per duty"):

- gas-loop: R-101 raises steam for four consumers (Q1 to Q4);
- columns: the stripper C-102 has two reboiler streams (Q1 and Q5), the EO column C-104 an
  auxiliary-power stream P6 beside its reboiler Q3, the product chiller E-104 a power stream P5
  beside its cooling Q14.

For each label this script copies the plant to a temporary folder, deletes the named energy
streams from the COPY's flowsheet (nothing else: no stream value, spec or composition changes),
installs scripts/dwsim-crosscheck/<label>.yaml as the copy's process/simulation.yaml and runs
`cheme process simulate --check` there. It writes nothing into the plant. A reader compares the
reported duties with the flowsheet's by hand, as DESIGN.md D-012 does (for example DWSIM's
R-101 duty with Q1 + Q2 + Q3 + Q4, DWSIM's C-102 reboiler with Q1 + Q5).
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
        print(f"(run on a temporary copy without {', '.join(DROP[args.label])}; exit code {done.returncode}:"
              " 1 is normal, it only reports deviations)")
        return 0 if done.returncode in (0, 1) else done.returncode


if __name__ == "__main__":
    raise SystemExit(main())
