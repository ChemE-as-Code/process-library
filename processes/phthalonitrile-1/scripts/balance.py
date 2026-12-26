"""Temperatures and duties core does not calculate for phthalonitrile-1 (DESIGN.md D-009).

Run with `cheme run scripts/balance.py` from the process folder, after `cheme process propagate
--fill`. Reads the flows and compositions of process/flowsheet.yaml and the components' ideal-gas
data of process/materials.yaml, and gives:

- the adiabatic mixing temperatures of S2, S8, S27 and S31, and the outlet of K-101 (S7);
- the electric power of K-101 (Q1) and of the off-gas chiller (Q2);
- the effluent cooler E-101 (Q5), the vaporisers (Q8, Q9), the dryer (Q10), the cold recovered
  from the tail gas (Q14) and the cooling water (Q11 to Q13);
- the casing loss of the oxidiser (Q15), a share of the heat it releases, which raises no steam;
- the bought steam of the ammonia stripper (Q7): its duty less the steam that the reactor (Q4),
  E-101 (Q5) and the oxidiser (Q6) raise.

Q4 and Q6 are core's (`cheme process propagate`, conversion duty; Q6 net of Q15); the script reads
them, so after a change of Q15 propagate runs again before Q7 is taken.
Printed only: the reaction heat of R-101 recalculated from the formation enthalpies, the firebox
temperature of the oxidiser, its heat balance and the oxygen in its flue gas, the water partial pressures behind the
recovery splits, and the feed gas against the flammability limits.

With BALANCE_OUTPUT set, writes the values the flowsheet cites from this script (balance-output
contract, library ADR 0027).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462618  # kJ/(kmol K)
T0 = 298.15

# --- ASSUMED equipment figures (DESIGN.md D-003 to D-009)
ETA_IS, ETA_MOTOR = 0.80, 0.95  # K-101
COP = 3.5  # electric, chiller at about 270 K evaporation
ETA_DRYER = 0.80  # heat of evaporation over steam
T_CW = 308.15  # K, gas or liquid cooled by cooling water (25/35 C, 10 K approach)
BOILUP = 0.50  # kmol water vapour raised in C-302 and C-303 per kmol ammonia
LOADING = 1.07  # kmol ammonia per m3 of solution, rich less lean (US 4 287 162, Example 1)
RHO_SOL, CP_SOL = 1350.0, 3.0  # kg/m3, kJ/(kg K), concentrated phosphate solution
APPROACH = 10.0  # K, lean/rich exchanger
T_PREHEAT = 823.15  # K, tail gas behind the oxidiser's recuperator
OXIDISER_LOSS = 0.03  # of the heat released, lost through the casing of H-401 (Q15)
CP_SOLID = 1.3  # kJ/(kg K), phthalonitrile crystals

# --- sourced data (source register, DESIGN.md)
# enthalpy of vaporisation, kJ/kmol (thermo 0.6.1; water as a table over temperature)
HVAP_W = [(278.15, 44840.8), (298.15, 43987.4), (313.15, 43344.3), (343.15, 42030.2), (378.15, 40410.3)]
HVAP_298 = {"OX": 43423.3, "NH3": 19854.5, "OTN": 56988.8}
# enthalpy of sublimation, kJ/kmol (NIST WebBook)
HSUB = {"PN": 86900.0, "PI": 106300.0}
# liquid heat capacities at 298 K, kJ/(kmol K) (thermo 0.6.1); o-tolunitrile taken as o-xylene per kg
CP_L = {"OX": 187.4, "NH3": 81.4, "H2O": 75.33}
# ammonia out of the phosphate solution, kJ/kmol: 34.9 (Sander 2023) + 51.95 (NH4+ ionisation)
# - 3.6 (second ionisation of phosphoric acid)
H_DESORB = 34900.0 + 51950.0 - 3600.0
H_NH3_SOLUTION = 34900.0  # ammonia into water (Sander 2023)
P_WATER = {278.15: 0.873, 308.15: 5.629, 333.15: 19.946, 343.15: 31.201}  # kPa (thermo 0.6.1)


def load(path: Path = ROOT / "process/flowsheet.yaml"):
    fs = yaml.safe_load(path.read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in mat["components"]}
    states = {s["id"]: s["state"]["design"] for s in fs["streams"]}
    return states, comps


def moles(state, comps):
    """kmol/h per component of a stream given in kg/h with mole or mass fractions."""
    comp = state["composition"]
    x = {k: v for k, v in comp["values"].items() if v}
    if comp["basis"] == "mass_fraction":
        return {k: state["flow"]["value"] * v / comps[k]["molar_mass"] for k, v in x.items()}
    mm = sum(v * comps[k]["molar_mass"] for k, v in x.items())
    return {k: state["flow"]["value"] / mm * v for k, v in x.items()}


def h_gas(comp, t):
    """Ideal-gas enthalpy above 298.15 K, kJ/kmol (integral of the Cp/R polynomial)."""
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(c * (t ** (i + 1) - T0 ** (i + 1)) / (i + 1) for i, c in enumerate(a))


def cp_r(comp, t):
    return sum(c * t**i for i, c in enumerate(comp["ideal_gas"]["cp_R"]))


def hvap_water(t):
    for (t1, h1), (t2, h2) in zip(HVAP_W, HVAP_W[1:]):
        if t <= t2:
            return h1 + (h2 - h1) * (t - t1) / (t2 - t1)
    return HVAP_W[-1][1]


def gas(n, comps, t1, t2):
    """kW to take the gas flows *n* (kmol/h) from t1 to t2."""
    return sum(v * (h_gas(comps[k], t2) - h_gas(comps[k], t1)) for k, v in n.items()) / 3600.0


def bisect(f, lo, hi):
    """Root of the increasing function *f*."""
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return 0.5 * (lo + hi)


def mix(parts, comps):
    """Adiabatic mixing temperature of the gases [(flows, T)]."""
    ts = [t for _, t in parts]
    return bisect(lambda t: sum(gas(n, comps, ti, t) for n, ti in parts), min(ts), max(ts))


def mix_mass(a, b, ta, tb):
    """Mixing temperature of two liquids of about equal heat capacity per kg."""
    return (a * ta + b * tb) / (a + b)


def compressor(n, comps, t1, ratio):
    """(shaft kW, outlet K) of an ideal-gas compression at ETA_IS."""
    total = sum(n.values())

    def entropy(t):
        steps = 100
        dt = (t - t1) / steps
        return sum(sum(v * cp_r(comps[k], t1 + (i + 0.5) * dt) for k, v in n.items()) / total
                   / (t1 + (i + 0.5) * dt) * dt for i in range(steps)) - math.log(ratio)

    work = gas(n, comps, t1, bisect(entropy, t1, 900.0)) / ETA_IS
    return work, bisect(lambda t: gas(n, comps, t1, t) - work, t1, 900.0)


def calculate():
    st, comps = load()
    n = {k: moles(v, comps) for k, v in st.items() if "flow" in v}
    t = {k: v["temperature"]["value"] for k, v in st.items() if "temperature" in v}
    kg = {k: st[k]["flow"]["value"] for k in n}
    out, info = {}, {}

    # feeds (D-003, D-009)
    t2 = mix_mass(kg["S1"], kg["S25"], t["S1"], t["S25"])
    shaft, t7 = compressor(n["S6"], comps, t["S6"], st["S7"]["pressure"]["value"] / st["S6"]["pressure"]["value"])
    t8 = mix([(n["S3"], t["S3"]), (n["S5"], t["S5"]), (n["S7"], t7), (n["S19"], t["S19"])], comps)
    out["S2"] = {"temperature": t2}
    out["S7"] = {"temperature": t7}
    out["S8"] = {"temperature": t8}
    out["Q1"] = {"duty": shaft / ETA_MOTOR}
    cp_org = CP_L["OX"] / comps["OX"]["molar_mass"]
    latent = sum(v * HVAP_298.get(k, HSUB.get(k, 0.0)) for k, v in n["S2"].items()) / 3600.0
    out["Q8"] = {"duty": kg["S2"] * cp_org * (T0 - t2) / 3600.0 + latent + gas(n["S2"], comps, T0, t["S3"])}
    out["Q9"] = {"duty": n["S4"]["NH3"] * HVAP_298["NH3"] / 3600.0 + gas(n["S4"], comps, T0, t["S5"])}

    # effluent cooler and quench (D-005)
    out["Q5"] = {"duty": gas(n["S9"], comps, t["S10"], t["S9"])}
    t27 = mix_mass(kg["S22"], kg["S26"], t["S22"], t["S26"])
    out["S27"] = {"temperature": t27}
    tq = t["S12"]
    dissolved = n["S13"].get("NH3", 0.0)  # what the liquor takes up beyond the returned filtrate
    evaporated = n["S12"]["H2O"] - n["S10"]["H2O"]
    out["Q11"] = {"duty": gas(n["S10"], comps, tq, t["S10"])
                  + sum((n["S10"][k] - n["S12"].get(k, 0.0)) * HSUB[k] for k in HSUB) / 3600.0
                  + dissolved * H_NH3_SOLUTION / 3600.0
                  - evaporated * hvap_water(tq) / 3600.0
                  - n["S27"]["H2O"] * CP_L["H2O"] * (tq - t27) / 3600.0}
    solids = sum(n["S13"].get(k, 0.0) * comps[k]["molar_mass"] for k in HSUB)
    dry = (n["S16"]["H2O"] * hvap_water(t["S16"]) + n["S16"]["NH3"] * H_NH3_SOLUTION
           + n["S13"]["H2O"] * CP_L["H2O"] * (t["S16"] - t["S13"]) + solids * CP_SOLID * (t["S16"] - t["S13"])) / 3600.0
    out["Q10"] = {"duty": dry / ETA_DRYER}

    # ammonia recovery (D-006)
    nh3 = n["S20"]["NH3"]
    per_kmol = {"desorption": H_DESORB, "boil-up": BOILUP * hvap_water(t["S20"]),
                "solution": RHO_SOL * CP_SOL * APPROACH / LOADING}
    strip = nh3 * sum(per_kmol.values()) / 3600.0
    own = {q: st[q]["duty"]["value"] for q in ("Q4", "Q6")}
    own["Q5"] = out["Q5"]["duty"]
    out["Q7"] = {"duty": strip - sum(own.values())}
    ta = t["S18"]
    out["Q12"] = {"duty": strip + gas(n["S17"], comps, ta, t["S17"]) + gas(n["S19"], comps, t["S19"], ta)
                  + n["S21"]["H2O"] * hvap_water(ta) / 3600.0}

    # tail gas: cooling water to T_CW, cold recovery, chiller to S24 (D-007)
    dry_gas = {k: v for k, v in n["S18"].items() if k not in ("H2O", "OTN", "PN")}
    p_w = P_WATER[T_CW] / (st["S24"]["pressure"]["value"] - P_WATER[T_CW])
    w35 = sum(dry_gas.values()) * p_w
    cold = gas(n["S28"], comps, t["S28"], t["S33"])
    cw = gas(n["S18"], comps, T_CW, t["S18"]) + (n["S18"]["H2O"] - w35) * hvap_water(313.15) / 3600.0
    organic = sum(v * HVAP_298.get(k, HSUB.get(k, 0.0)) for k, v in n["S25"].items()) / 3600.0
    chill = (gas(dry_gas, comps, t["S24"], T_CW) + (w35 - n["S28"]["H2O"]) * hvap_water(288.15) / 3600.0
             + (n["S18"]["H2O"] * CP_L["H2O"] + kg["S25"] * cp_org) * (T_CW - t["S24"]) / 3600.0 + organic - cold)
    out["Q14"] = {"duty": cold}
    out["Q2"] = {"duty": chill / COP}
    out["Q13"] = {"duty": cw + chill + chill / COP}

    # oxidiser (D-008)
    t31 = mix([(n["S33"], t["S33"]), (n["S29"], t["S29"]), (n["S30"], t["S30"])], comps)
    out["S31"] = {"temperature": t31}
    released = sum((n["S31"].get(k, 0.0) - n["S32"].get(k, 0.0)) * comps[k]["ideal_gas"]["dHf_298"]
                   for k in comps) / 3600.0
    loss = OXIDISER_LOSS * released
    out["Q15"] = {"duty": loss}
    info["firebox K"] = bisect(lambda x: gas(n["S32"], comps, T0, x) - gas(n["S31"], comps, T0, T_PREHEAT)
                               - (released - loss), 700.0, 2500.0)
    info["heat released in the oxidiser kW"] = released
    info["flue O2 vol%"] = 100 * n["S32"]["O2"] / sum(n["S32"].values())
    given_up = released + gas(n["S31"], comps, T0, t31) - gas(n["S32"], comps, T0, t["S32"])
    info["heat given up by the oxidiser's gas kW (Q6 + Q15)"] = given_up
    info["Q6 from formation enthalpies kW"] = given_up - loss
    info["Q6 of the flowsheet kW"] = own["Q6"]

    # cross-checks
    reaction = sum((n["S8"].get(k, 0.0) - n["S9"].get(k, 0.0)) * comps[k]["ideal_gas"]["dHf_298"] for k in comps) / 3600.0
    info["reaction heat at 298.15 K kW"] = reaction
    info["Q4 from formation enthalpies kW"] = reaction + gas(n["S8"], comps, T0, t8) - gas(n["S9"], comps, T0, t["S9"])
    info["Q4 of the flowsheet kW"] = own["Q4"]
    info["stripper duty kW"] = strip
    info["stripper MJ per kmol NH3"] = sum(per_kmol.values()) / 1000.0
    tot8 = sum(n["S8"].values())
    info["R-101 feed vol% o-xylene"] = 100 * n["S8"]["OX"] / tot8
    info["R-101 feed vol% ammonia"] = 100 * n["S8"]["NH3"] / tot8
    info["R-101 feed vol% oxygen"] = 100 * n["S8"]["O2"] / tot8
    fuel = {"OX": n["S8"]["OX"] + n["S8"].get("OTN", 0.0), "NH3": n["S8"]["NH3"]}
    info["fuel vol% of the feed"] = 100 * sum(fuel.values()) / tot8
    info["LFL vol% (Le Chatelier)"] = sum(fuel.values()) / (fuel["OX"] / 0.9 + fuel["NH3"] / 15.0)
    info["UFL vol% (Le Chatelier)"] = sum(fuel.values()) / (fuel["OX"] / 6.7 + fuel["NH3"] / 28.0)
    for s, temp in (("S12", 343.15), ("S18", 333.15), ("S28", 278.15)):
        info[f"{s} water kPa (pure water {P_WATER[temp]} kPa)"] = (
            n[s]["H2O"] / sum(n[s].values()) * st[s]["pressure"]["value"])
    info["S19 water mol%"] = 100 * n["S19"]["H2O"] / sum(n["S19"].values())
    info["mash solids wt%"] = 100 * sum(n["S11"][k] * comps[k]["molar_mass"] for k in HSUB) / kg["S11"]
    info["mash liquor ammonia wt%"] = 100 * n["S14"]["NH3"] * comps["NH3"]["molar_mass"] / kg["S14"]
    info["cake liquor wt%"] = 100 * (1 - solids / kg["S13"])
    info["product phthalonitrile wt%"] = 100 * n["S15"]["PN"] * comps["PN"]["molar_mass"] / kg["S15"]
    return out, info


def main():
    out, info = calculate()
    out = {i: {k: round(v, 2 if k == "temperature" else 1) for k, v in d.items()} for i, d in sorted(out.items())}
    for i, d in out.items():
        for k, v in d.items():
            print(f"{i:4s} {k:12s} {v:10.2f} {'K' if k == 'temperature' else 'kW'}")
    for k, v in info.items():
        print(f"{k}: {v:.4g}")
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
