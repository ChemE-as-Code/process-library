"""Balance script of acrylate-esters-1: capacity, inhibitor feeds and the heat duties (DESIGN.md D-010).

Run with `cheme run scripts/ester_balance.py`; it prints the balance and, when the environment
variable BALANCE_OUTPUT names a file, writes the values process/flowsheet.yaml cites from it
(the library's balance-output contract, ADR 0027). It writes nothing else.

What it does, per case (butyl, methyl, ethyl, ethylhexyl):
- the capacity: 79.2 kmol/h of acrylic acid in every case (D-002), the process inhibitor 0.05 wt%
  of it (US 4 464 229 A, D-009) and the product stabiliser 15 ppm of the ester (D-009);
- the flows of the process streams are core's (cheme process propagate --fill --case <case>);
  this script reads them from process/flowsheet.yaml and computes the duties on them, so a
  change of the flowsheet's recoveries changes the duties on the next run;
- the duties of the bed feed preheater E-101, the four columns' reboilers and condensers, the
  thin-film evaporator E-102 (heater and condenser) and the lumped pump power (D-010). The bed's
  own duty is core's (conversion step), printed here only as the stated heat of reaction.
  Liquid enthalpies relative to 298.15 K from thermo's liquid molar heat capacities at the mean
  temperature of each stream; latent heats from thermo at the column's top temperature
  (ASSUMED per case below); the reflux ratios ASSUMED (US 4 280 009 A, column 9 at 3 and
  column 12 at 0.5 for 2-ethylhexyl acrylate); no heats of mixing (D-010). The dimer and the
  inhibitor have no thermo data: acrylic acid's heat capacity per kg stands for them.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import yaml
from thermo import Chemical

ROOT = Path(__file__).resolve().parents[1]
MAT = {c["id"]: c for c in yaml.safe_load((ROOT / "process/materials.yaml").read_text())["components"]}
MW = {k: v["molar_mass"] for k, v in MAT.items()}
CAS = {k: v["cas"] for k, v in MAT.items()}
FS = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
STREAMS = {s["id"]: s for s in FS["streams"]}
T0 = 298.15
CASES = ["butyl", "methyl", "ethyl", "ethylhexyl"]

AA_KMOL_H = 79.2          # D-002, ASSUMED: acrylic acid fed in every case (butyl: 79 kt/a of ester in 8000 h)
INHIBITOR_ON_ACID = 0.0005  # US 4 464 229 A: hydroquinone 0.05 wt% on the acid (D-009)
STABILISER_PPM = 15e-6    # D-009, ASSUMED: 15 ppm MEHQ in the product
POWER_KWH_PER_KG = 0.006  # D-010, ASSUMED: pumps and vacuum systems, order of magnitude
# reflux ratios (D-008, D-010): column 9 and column 12 of US 4 280 009 A for the recovery column
# and the rectifier, the dehydration and light-ends columns ASSUMED
REFLUX = {"C101": 1.0, "C102": 3.0, "C103": 2.0, "C104": 0.5}
# top temperatures of the columns in K, ASSUMED from the boiling points at the column pressures
T_TOP = {
    "C101": {"butyl": 349.15, "methyl": 342.15, "ethyl": 352.15, "ethylhexyl": 318.15},
    "C102": {"butyl": 366.15, "methyl": 339.15, "ethyl": 352.15, "ethylhexyl": 372.15},
    "C103": {"butyl": 343.15, "methyl": 342.15, "ethyl": 352.15, "ethylhexyl": 373.15},
    "C104": {"butyl": 352.15, "methyl": 353.15, "ethyl": 372.15, "ethylhexyl": 378.15},
}
T_COND = 313.15
T_EVAP = 408.15           # D-009: evaporator at 135 degC


def state(sid: str, case: str) -> dict:
    return STREAMS[sid]["state"][case]


def kmol(sid: str, case: str) -> dict[str, float]:
    """Component flows in kmol/h of a stream of the flowsheet."""
    d = state(sid, case)
    flow = d["flow"]["value"]
    comp = d["composition"]
    vals = {k: v for k, v in comp["values"].items() if v}
    if comp["basis"] == "mole_fraction":
        mean = sum(v * MW[k] for k, v in vals.items()) / sum(vals.values())
        return {k: flow * v / sum(vals.values()) / mean for k, v in vals.items()}
    return {k: flow * v / MW[k] for k, v in vals.items()}


def temp(sid: str, case: str) -> float:
    return state(sid, case)["temperature"]["value"]


_cache: dict = {}


def chem(c: str, t: float) -> Chemical:
    key = (c, round(t, 1))
    if key not in _cache:
        _cache[key] = Chemical(CAS[c], T=t)
    return _cache[key]


def cpl(c: str, t: float) -> float:
    """Liquid molar heat capacity, kJ/(kmol K)."""
    src, scale = c, 1.0
    if c in ("DAA", "MEHQ"):       # no thermo data: acrylic acid's per kg
        src, scale = "AA", MW[c] / MW["AA"]
    return chem(src, t).Cplm * scale


def hvap(c: str, t: float) -> float:
    """Heat of vaporisation, kJ/kmol."""
    src, scale = c, 1.0
    if c in ("DAA", "MEHQ"):
        src, scale = "AA", MW[c] / MW["AA"]
    return chem(src, t).Hvapm * scale


def h_liq(n: dict[str, float], t: float) -> float:
    """Enthalpy of a liquid relative to the components at 298.15 K, kW."""
    total = 0.0
    for c, x in n.items():
        mean_t = 0.5 * (t + T0)
        total += x * cpl(c, mean_t) * (t - T0)
    return total / 3600.0


def add(*ns: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for n in ns:
        for k, v in n.items():
            out[k] = out.get(k, 0.0) + v
    return out


def latent(n: dict[str, float], t: float) -> float:
    """Latent heat of a vapour of the composition n at t, kW."""
    return sum(x * hvap(c, t) for c, x in n.items()) / 3600.0


def column(case: str, col: str, feeds: list[str], tops: list[str], bottoms: list[str]):
    """Reboiler and condenser duties of a column (kW) from its stream temperatures."""
    d = add(*[kmol(s, case) for s in tops])
    r = REFLUX[col]
    t_top = T_TOP[col][case]
    # condenser: the vapour (1 + R) D condensed at its top temperature and cooled to T_COND
    q_cond = (1 + r) * (latent(d, t_top) + h_liq(d, t_top) - h_liq(d, T_COND))
    h_in = sum(h_liq(kmol(s, case), temp(s, case)) for s in feeds)
    h_out = sum(h_liq(kmol(s, case), temp(s, case)) for s in tops + bottoms)
    q_reb = q_cond + h_out - h_in
    return q_reb, q_cond


def balance(case: str) -> dict:
    out: dict = {}
    aa_kg = AA_KMOL_H * MW["AA"]
    out["S1"] = {"flow": round(aa_kg, 1)}
    out["S24"] = {"flow": round(INHIBITOR_ON_ACID * aa_kg, 4)}
    ester = state("S21", case)["flow"]["value"]
    out["S22"] = {"flow": round(STABILISER_PPM * ester, 3)}
    # E-101: the bed feed from the mixer temperature to the bed's
    n3 = kmol("S3", case)
    out["Q2"] = {"duty": round(h_liq(n3, temp("S4", case)) - h_liq(n3, temp("S3", case)), 1)}
    out["Q4"], out["Q5"] = [{"duty": round(v, 1)} for v in column(case, "C101", ["S5", "S24"], ["S6"], ["S7"])]
    out["Q6"], out["Q7"] = [{"duty": round(v, 1)} for v in column(case, "C102", ["S13"], ["S14", "S15"], ["S16"])]
    out["Q8"], out["Q9"] = [{"duty": round(v, 1)} for v in column(case, "C103", ["S12"], ["S17"], ["S18"])]
    out["Q10"], out["Q11"] = [{"duty": round(v, 1)} for v in column(case, "C104", ["S18"], ["S19"], ["S20"])]
    # E-102: the slip and the rectifier's bottoms heated to 135 degC, the distillate vaporised
    # and condensed again at 40 degC (the condenser's duty is the latent heat and the cooling)
    feed = add(kmol("S9", case), kmol("S20", case))
    h_feed = h_liq(kmol("S9", case), temp("S9", case)) + h_liq(kmol("S20", case), temp("S20", case))
    dist = kmol("S10", case)
    res = kmol("S11", case)
    q_heat = h_liq(res, T_EVAP) + h_liq(dist, T_EVAP) + latent(dist, T_EVAP) - h_feed
    q_cond = latent(dist, T_EVAP) + h_liq(dist, T_EVAP) - h_liq(dist, temp("S10", case))
    out["Q12"] = {"duty": round(q_heat, 1)}
    out["Q13"] = {"duty": round(q_cond, 1)}
    out["Q1"] = {"duty": round(POWER_KWH_PER_KG * ester, 2)}
    return out


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def main() -> None:
    cases = {}
    for case in CASES:
        res = balance(case)
        cases[case] = res
        ester = state("S23", case)["flow"]["value"]
        print(f"--- {case}: product {ester:.0f} kg/h")
        for k, v in res.items():
            print(f"  {k}: {v}")
        # the bed's heat of reaction as a cross-check of core's conversion duty (state Q3)
        q3 = STREAMS.get("Q3", {}).get("state", {}).get(case, {}).get("duty", {}).get("value")
        print(f"  Q3 (core, bed): {q3}")
        total_reb = sum(res[q]["duty"] for q in ("Q2", "Q4", "Q6", "Q8", "Q10", "Q12"))
        print(f"  LP steam: {total_reb:.0f} kW = {total_reb / ester:.3f} kWh/kg ester")
        cw = sum(res[q]["duty"] for q in ("Q5", "Q7", "Q9", "Q11", "Q13"))
        print(f"  cooling water: {cw:.0f} kW = {cw / ester:.3f} kWh/kg ester")
    write_balance_output(cases)


if __name__ == "__main__":
    main()
