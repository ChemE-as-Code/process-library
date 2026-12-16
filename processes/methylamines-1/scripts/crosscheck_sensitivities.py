"""Sensitivities of the DWSIM cross-check (DESIGN.md D-015, D-017, D-018): three reruns.

Run: cheme run scripts/crosscheck_sensitivities.py  (needs DWSIM, as `cheme process simulate`)
-> prints the unit results of each variant and writes process/crosscheck-sensitivities.json.

Variants (each starts from process/simulation.yaml, the Peng-Robinson cross-check):
- nrtl: process/simulation.nrtl.yaml instead (DWSIM's NRTL package with its own parameters; C104
  and SPM excluded, C104 does not converge with it);
- c104_keys_1e-3: C-104's two ASSUMED key fractions relaxed from 1e-4 to 1e-3 (the balance has
  an exact zero there; D-018 reports the effect on the reboiler duty and the stage count);
- c105_heavy_key_1e-2: C-105's ASSUMED heavy-key fraction in the distillate relaxed from 1e-3 to
  1e-2 (checks that the minimum reflux of D-017 is not an artefact of that number).

The plant folder is copied to a scratch directory, the variant put there as process/simulation.yaml
and `cheme process simulate --fill` run in the copy, so nothing in this folder is filled or
recorded (ADR 0113: a cross-check fills no plant value). No flowsheet value cites this script
(ADR 0027 contract honoured only in form: an empty case goes to BALANCE_OUTPUT when that is set).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKIP = {"build", "runs", "lca", "reviews", ".git", "__pycache__"}
SKIP_FILES = {"PFD.xml", "BFD.xml"}
KEEP = {"S10", "S11", "S14", "S19", "S20", "S21"}   # the streams D-018 compares


def cheme():
    """The `cheme` of the interpreter running this script (not whichever is first on PATH)."""
    sibling = Path(sys.executable).parent / ("cheme.exe" if os.name == "nt" else "cheme")
    return str(sibling) if sibling.exists() else shutil.which("cheme")


def base():
    return yaml.safe_load((ROOT / "process" / "simulation.yaml").read_text())


def variants():
    nrtl = yaml.safe_load((ROOT / "process" / "simulation.nrtl.yaml").read_text())
    c104 = base()
    c104["specs"]["C104"]["light_key_in_bottoms"] = 0.001
    c104["specs"]["C104"]["heavy_key_in_distillate"] = 0.001
    c105 = base()
    c105["specs"]["C105"]["heavy_key_in_distillate"] = 0.01
    return {"nrtl": nrtl, "c104_keys_1e-3": c104, "c105_heavy_key_1e-2": c105}


def run(spec):
    with tempfile.TemporaryDirectory() as scratch:
        work = Path(scratch) / "plant"
        shutil.copytree(ROOT, work, ignore=lambda folder, names: [
            n for n in names if n in SKIP or n in SKIP_FILES])
        (work / "process" / "simulation.yaml").write_text(yaml.safe_dump(spec, sort_keys=False))
        done = subprocess.run([cheme(), "process", "simulate", "--fill"], cwd=work, check=False,
                              capture_output=True, text=True)
        text = done.stdout + done.stderr
        record = json.loads((work / "process" / "simulation-run.json").read_text())["cases"]["design"]
    units = {}
    for line in text.splitlines():
        m = re.match(r"^(C\d+): condenser ([\d.e+-]+) kW, reboiler ([\d.e+-]+) kW, minimum reflux "
                     r"ratio ([\d.e+-]+), minimum stages ([\d.e+-]+), stages ([\d.e+-]+)", line)
        if m:
            units[m.group(1)] = dict(zip(
                ("condenser_kW", "reboiler_kW", "min_reflux", "min_stages", "stages"),
                (float(v) for v in m.groups()[1:])))
        m = re.match(r"^(P101|E10\d): ([\d.e+-]+) kW", line)
        if m:
            units[m.group(1)] = {"duty_kW": float(m.group(2))}
    streams = {s["id"]: s["values"] for s in record.get("streams", []) if s["id"] in KEEP}
    return {"exit_code": done.returncode, "converged": record.get("converged"),
            "status": record.get("status"), "units": units, "streams": streams}


def main():
    result = {}
    for name, spec in variants().items():
        result[name] = run(spec)
        print(name, json.dumps(result[name]["units"]))
    target = ROOT / "process" / "crosscheck-sensitivities.json"
    target.write_text(json.dumps(result, indent=1) + "\n")
    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        Path(out).write_text(json.dumps({"contract": "balance-output/1",
                                         "script": "scripts/crosscheck_sensitivities.py",
                                         "cases": {"design": {}}}))


if __name__ == "__main__":
    main()
