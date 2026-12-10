"""One-at-a-time sensitivities of cocarboxylase-1 (DESIGN.md D-016): reruns the flowsheet and the LCA
in a scratch copy of the process folder with one assumption changed, and prints per kg of crystals
the partial climate result, the process mass intensity, the thiamine use, the phosphorus to the
effluent and the water.

    python scripts/sensitivity.py            # needs `cheme` (core main) on PATH, or CHEME="uv run --project <core> cheme"

Changes it makes in the copy (the folder itself is never touched):
  strip-1cv    the HCl strip of C402 at 1 CV instead of 2 (the evaporator duties Q9, Q10 scaled with the
               vapour of S_C2)
  rinse-3cv    the final rinse of C402 at 3 CV instead of 6 (and C401's at 1.5 instead of 3)
  The once-through HCl case (the strip acid not recycled) is the pre-D-017 flowsheet; its numbers are in DESIGN.md D-017
  tmp-recycle-off is not rerun: the linear unit model scripts/thiamine_units_model.py gives its thiamine use
The partial climate result is the sum of the factored exchanges of lca/results.md: thiamine, hydrochloric
acid, methanol, extractant and resin are gaps in it, so it is a lower bound of a cradle-to-gate result.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CHEME = os.environ.get("CHEME", "cheme").split()


def run(cwd, *args):
    r = subprocess.run([*CHEME, *args], cwd=cwd, capture_output=True, text=True)
    return r.stdout + r.stderr


def metrics(cwd):
    out = run(cwd, "assess", "metrics", "--component", "THDP4W")
    pmi = float(re.search(r"\| PMI \| ([\d.]+)", out).group(1))
    water = float(re.search(r"\| PMI water \| ([\d.]+)", out).group(1))
    res = run(cwd, "assess", "lca", "--write")
    md = (Path(cwd) / "lca/results.md").read_text(encoding="utf-8")
    gwp = float(re.search(r"\| Climate change \| kg CO2-eq \| ([\d.]+)", md).group(1))
    thia = float(re.search(r"feed:THIAF \(input\) \| operation \| ([\d.]+)", md).group(1))
    ww = float(re.search(r"product:WW \(output\) \| operation \| ([\d.]+)", md).group(1))
    return {"PMI": pmi, "water": water, "partial GWP": gwp, "thiamine": thia, "effluent": ww}


def variant(name, edit):
    tmp = Path(tempfile.mkdtemp(prefix="coc-sens-"))
    dst = tmp / "p"
    shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".claude", "build", "__pycache__"))
    p = dst / "process/flowsheet.yaml"
    doc = yaml.safe_load(p.read_text(encoding="utf-8"))
    edit(doc)
    p.write_text(yaml.safe_dump(doc, sort_keys=False, width=250, default_flow_style=None), encoding="utf-8")
    for _ in range(3):  # the second pass lets the hand duties follow the first pass's vapour
        run(dst, "process", "propagate", "--fill")
        doc = yaml.safe_load(p.read_text(encoding="utf-8"))
        s = {x["id"]: x for x in doc["streams"]}
        vap = s["S_C2"]["state"]["design"]["flow"]["value"]
        for q in ("Q9", "Q10"):
            s[q]["state"]["design"]["duty"]["value"] = round(23.6 * vap / BASE_VAP, 3)
        # the strip acid's make-up (hand arithmetic of D-017): the strip acid less the evaporator condensate
        s_hr, c2 = s["S_HR"]["state"]["design"], s["S_C2"]["state"]["design"]
        # S_C2 is a mole-fraction stream of HCl and water (and traces): convert exactly
        mfs = c2["composition"]["values"]
        mmass = {"HCL": 36.461, "H2O": 18.015}
        tot_m = sum(x * mmass.get(k, 0.0) for k, x in mfs.items())
        hcl_c2 = c2["flow"]["value"] * mfs.get("HCL", 0.0) * 36.461 / tot_m
        h2o_c2 = c2["flow"]["value"] * mfs.get("H2O", 0.0) * 18.015 / tot_m
        hr_flow = s_hr["flow"]["value"]
        hrf = (0.10 * hr_flow - hcl_c2) / 0.33
        hrw = 0.90 * hr_flow - h2o_c2 - 0.67 * hrf
        s["S_HRF"]["state"]["design"]["flow"]["value"] = round(max(hrf, 0.0), 5)
        s["S_HRW"]["state"]["design"]["flow"]["value"] = round(max(hrw, 0.0), 5)
        p.write_text(yaml.safe_dump(doc, sort_keys=False, width=250, default_flow_style=None), encoding="utf-8")
    run(dst, "process", "propagate", "--fill")
    return metrics(dst)


def strip_1cv(doc):
    for st in doc["steps"]:
        if st["id"] == "C402":
            for ph in st["column"]["phases"]:
                if ph["id"] == "strip":
                    ph["volumes"] = 1


def rinse_3cv(doc):
    for st in doc["steps"]:
        if st["id"] == "C402":
            for ph in st["column"]["phases"]:
                if ph["id"] == "rinse":
                    ph["volumes"] = 3
        if st["id"] == "C401":
            for ph in st["column"]["phases"]:
                if ph["id"] == "rinse":
                    ph["volumes"] = 1.5


def no_edit(doc):
    pass


if __name__ == "__main__":
    base_doc = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    BASE_VAP = {x["id"]: x for x in base_doc["streams"]}["S_C2"]["state"]["design"]["flow"]["value"]
    rows = {"base": variant("base", no_edit), "strip-1cv": variant("strip", strip_1cv), "rinse-3cv": variant("rinse", rinse_3cv)}
    print("case          PMI   water  partial GWP  thiamine  effluent   (per kg of the product stream)")
    for k, v in rows.items():
        print(f"{k:<12}{v['PMI']:7.0f}{v['water']:7.0f}{v['partial GWP']:10.1f}{v['thiamine']:10.3f}{v['effluent']:10.0f}")
