# check-script: DESIGN.md D-006 (kLa of R201)
"""kLa and uptake check of the hydrogenation R201 (DESIGN.md D-006): how low may kLa fall before the gas-liquid
transfer, not the catalyst's kinetics, limits the uptake?

Run with `cheme run scripts/kla_check.py`. It copies process/ and plant.yaml into a scratch folder (build/kla/),
sets `batch.dosing[].on_demand.kla` of R201 to each value below, and runs `cheme process reactors --json`
and `cheme process reactor-hazards --json` there, printing the share of the batch time the transfer limits
(`gas_limited_fraction`), the largest accumulation of the dosed nitro compound and the peak hydrogen draw.
The kLa of the base case (0.05 1/s) is ASSUMED: no measured value of the plant's hydrogenator is read; the
Henry constant of hydrogen in methanol is the one point of Liu, Takemura and Yabe (1996) at 293 K with an
ASSUMED temperature dependence.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "build" / "kla"
VALUES = [0.05, 0.02, 0.01, 0.006, 0.004, 0.003, 0.002]


def run(*args: str) -> dict:
    exe = shutil.which("cheme") or "cheme"
    out = subprocess.run([exe, *args, "--json"], cwd=WORK, capture_output=True, text=True, check=False)
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError:
        return {"error": (out.stdout + out.stderr)[-400:]}


def main() -> int:
    for kla in VALUES:
        if WORK.exists():
            shutil.rmtree(WORK)
        WORK.mkdir(parents=True)
        shutil.copytree(ROOT / "process", WORK / "process")
        shutil.copy(ROOT / "plant.yaml", WORK / "plant.yaml")
        fs = WORK / "process" / "flowsheet.yaml"
        doc = yaml.safe_load(fs.read_text(encoding="utf-8"))
        for st in doc["steps"]:
            if st["id"] == "R201":
                for dose in st["batch"]["dosing"]:
                    if "on_demand" in dose:
                        dose["on_demand"]["kla"] = kla
        fs.write_text(yaml.safe_dump(doc, sort_keys=False, width=200), encoding="utf-8")
        rx = run("process", "reactors")
        haz = run("process", "reactor-hazards")
        r201 = next((r for r in rx.get("reactors", []) if r.get("node") == "R201" or r.get("id") == "R201"), {})
        od = (r201.get("tank") or {}).get("on_demand") or {}
        print(f"kla {kla:6.3f} 1/s: gas-limited fraction {od.get('gas_limited_fraction')}, peak {od.get('peak_kg_h')} kg/h, feed limited by {od.get('feed_limited_by')}")
        h = next((r for r in haz.get("reactors", []) if r.get("node") == "R201"), {}) if isinstance(haz, dict) else {}
        if h:
            print(f"      accumulation {h.get("accumulation")}, MTSR {h.get('mtsr')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
