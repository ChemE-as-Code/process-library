"""Selectivity sensitivity of ethylene-oxide-1 over the BREF's 75-90 % range (DESIGN.md D-016).

The design case takes 85 % of the ethylene converted per pass to ethylene oxide (D-004, ASSUMED
inside the 75-90 % of BREF LVOC 2017 section 7.2.1.1.1 for the oxygen process). This script
re-solves the plant at other selectivities with the same 9 % per-pass conversion: for each case it
copies the plant to a temporary folder, sets R101's two conversions (EOX 0.09 x S, COMB 0.09 x (1 -
S)) in process/reactions.yaml, lets `cheme process propagate --fill` re-solve the material balance
with the five design specifications (160 kt/a of EO, the reactor feed of US 7 193 094 B2 Example 1,
the lean absorbent), and runs scripts/balance.py on the copy. The plant itself is not changed.

What it prints per case (per kg of EO): ethylene, oxygen and methane fed, the CO2 vented, the
steam R-101 raises, the steam the plant's users take (the EO stripper with its reflux, the CO2
regenerator, the EO column, the bleed concentrator), the difference (import if positive, a surplus
if negative), power, cooling water, and the direct climate change of the CO2 vent (IPCC 2021
GWP100: CO2 1, fossil methane 29.8, as lca/results.csv). Other inputs follow the design case's
assumptions (the CO2 regenerator's 3.0 GJ/t CO2, the stripper's reflux at 1.2 times its minimum).
Stream temperatures that scripts/balance.py writes (the mixers', K-101's) keep their design values
in the copy, a small error next to the reaction heat.

Run: cheme run scripts/selectivity_sensitivity.py
"""

from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SELECTIVITIES = (0.75, 0.80, 0.85, 0.90)
CONVERSION = 0.09  # per-pass ethylene conversion of the design case (D-004)
GWP = {"CO2": 1.0, "CH4": 29.8}  # IPCC 2021 AR6 GWP100, fossil (as lca/results.csv)
MW = {"C2H4": 28.054, "C2H6": 30.070, "CH4": 16.043, "O2": 31.998, "AR": 39.95, "CO2": 44.009,
      "H2O": 18.015, "EO": 44.053, "MEG": 62.068}


def balance_module():
    spec = importlib.util.spec_from_file_location("eo_balance", ROOT / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def set_selectivity(folder: Path, s: float) -> None:
    path = folder / "process" / "reactions.yaml"
    text = path.read_text(encoding="utf-8")
    for rid, value in (("EOX", CONVERSION * s), ("COMB", CONVERSION * (1 - s))):
        pattern = re.compile(rf"(- id: {rid}\n(?:    .*\n)*?    conversion: \{{key: C2H4, value: )[0-9.]+")
        text, n = pattern.subn(rf"\g<1>{value:.6f}", text)
        if n != 1:
            raise SystemExit(f"could not set the conversion of {rid}")
    path.write_text(text, encoding="utf-8")


def streams(folder: Path) -> dict:
    flowsheet = yaml.safe_load((folder / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    return {s["id"]: s["state"]["design"] for s in flowsheet["streams"]}


def kg_of(stream: dict, comp: str) -> float:
    x = stream["composition"]["values"]
    flow = stream["flow"]["value"]
    if stream["composition"]["basis"] == "mole_fraction":
        return flow / sum(x[c] * MW[c] for c in x) * x.get(comp, 0.0) * MW[comp]
    return flow * x.get(comp, 0.0)


def case(balance, s: float) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / "plant"
        shutil.copytree(ROOT, folder, ignore=shutil.ignore_patterns(".claude", "__pycache__"))
        set_selectivity(folder, s)
        run = subprocess.run(["cheme", "process", "propagate", "--fill"], cwd=folder,
                             capture_output=True, text=True)
        if run.returncode != 0:
            raise SystemExit(f"propagate failed at S = {s}:\n{run.stdout}\n{run.stderr}")
        st = streams(folder)
        res = balance.main(root=folder, quiet=True, strict=False)
    # R-101's steam: propagate's Q1 is the reactor's duty less the users' duties given in the copy
    given = sum(st[q]["duty"]["value"] for q in ("Q2", "Q3", "Q4"))
    raised = st["Q1"]["duty"]["value"] + given
    users = res["q_reb"] + res["q2"] + res["q3"] + res["q4"]
    out = res["out"]
    product = st["S32"]["flow"]["value"]
    power = sum(out[p]["duty"] for p in ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"))
    cw = sum(out[q]["duty"] for q in ("Q7", "Q9", "Q10", "Q11", "Q12", "Q13", "Q14", "Q15", "Q16", "Q17"))
    co2, ch4 = kg_of(st["S19"], "CO2"), kg_of(st["S19"], "CH4")
    return {
        "S": s,
        "ethylene": st["S1"]["flow"]["value"] / product,
        "oxygen": st["S5"]["flow"]["value"] / product,
        "methane": st["S2"]["flow"]["value"] / product,
        "co2": co2 / product,
        "raised_mw": raised / 1e3,
        "users_mw": users / 1e3,
        "stripper_mw": res["q_reb"] / 1e3,
        "net_mw": (users - raised) / 1e3,
        "net_kwh": (users - raised) / product,
        "power_kwh": power / product,
        "cw_kwh": cw / product,
        "gwp_direct": (co2 * GWP["CO2"] + ch4 * GWP["CH4"]) / product,
    }


def main() -> None:
    balance = balance_module()
    rows = [case(balance, s) for s in SELECTIVITIES]
    print("| selectivity | ethylene kg/kg | oxygen kg/kg | methane kg/kg | CO2 vented kg/kg | R-101 steam MW"
          " | steam users MW (stripper) | import (+) / surplus (-) MW | kWh/kg | power kWh/kg | cooling kWh/kg"
          " | direct GWP kg CO2-eq/kg |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {100 * r['S']:.0f} % | {r['ethylene']:.3f} | {r['oxygen']:.3f} | {r['methane']:.4f} | {r['co2']:.3f}"
              f" | {r['raised_mw']:.1f} | {r['users_mw']:.1f} ({r['stripper_mw']:.1f}) | {r['net_mw']:+.1f}"
              f" | {r['net_kwh']:+.3f} | {r['power_kwh']:.3f} | {r['cw_kwh']:.2f} | {r['gwp_direct']:.3f} |")


if __name__ == "__main__":
    main()
