"""What core cannot calculate in the PET plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
three design specifications (PTA for the rate, the fresh glycol for the paste ratio, the air of
the SSP gas cleaning), the glycol recycle (tear S4), the conversion steps R101, R102, R103, R201
and R202 and the component separators. It writes the conversion-step duties of the esterifiers
(Q1), the prepolymerisers (Q4), the finisher (Q6, net of the agitator power P2) and the gas
cleaning (Q14), on the liquid (or for R202 the ideal-gas) basis: a conversion step has one
outlet and counts the vapour it forms as liquid (L-4). This script reads the propagated streams
and gives what core has no model for:

- the paste temperature S5 (adiabatic mixing on the constant heat capacities), the process
  column's bottoms temperature S10 (bubble point by Raoult's law) and the gas cleaning's inlet
  temperature S33 (adiabatic mixing of ideal gases);
- the evaporation of the vapour each reactor forms (Q2, Q5, Q7: the heat of vaporization of the
  vapour at the vessel's temperature, on top of core's liquid-basis duty);
- the process column's condenser Q3 (the column's energy balance: the esterifier vapour in, the
  column water and the bottoms out; the column has no reboiler, the esterifiers boil it up);
- the spray condensers Q9, the glycol vapour ejectors' motive glycol Q8 and the vacuum system's
  after-condensers Q10;
- the pelletiser's cooling Q11, the crystallisers' heating Q12 on MP steam and the chip cooler
  Q13 (the chips' solid heat capacity, not the melt's);
- the drives P1 to P5;
- the number-average degree of polymerisation at each stage (units over chain-end glycol), as a
  check of the conversions in flowsheet.yaml (printed, D-005).

Enthalpy basis, as core's conversion-step duty (ADR 0059): liquids from 298.15 K at
materials.yaml's constant liquid_heat_capacity, a condensable in a vapour stream with its heat of
vaporization (thermo 0.6.1 EnthalpyVaporization) at the stream's temperature, gases at their
ideal-gas cp polynomial. The heat of crystallisation of the chips and the heats of solution are
left out (L-3).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618
CAS = {"EG": "107-21-1", "H2O": "7732-18-5", "AA": "75-07-0"}
CONDENSABLE = ("EG", "H2O", "AA")
UNITS = ("PETU", "PEIU", "DEGU")

# design choices (DESIGN.md D-006 to D-008), ASSUMED unless a source is named
CP_CHIPS = 1.3  # kJ/(kg K), the chips between 333 and 483 K (Wikipedia: 1.0 at room temperature;
#                 rising with temperature; ASSUMED)
CP_PELLET = 1.7  # kJ/(kg K), mean from the 557 K melt to the 333 K chips (between the melt's
#                  ASSUMED 2.0 and the solid's), ASSUMED
CP_WATER = 4.18  # kJ/(kg K), cutter water
CUTTER_OUT_K = 323.15  # the cutter water's blowdown temperature (S23)
TOP_K = 373.15  # the process column's top, water at about 1 atm, ASSUMED
C101_REFLUX = 0.5  # process column reflux ratio (mol reflux per mol of column water), ASSUMED:
#                    the esterifiers boil it up again (Q2) and the condenser takes it (Q3)
MOTIVE_RATIO = 3.0  # kg motive glycol vapour per kg of suction vapour (S19), ASSUMED
MOTIVE_K = 498.15  # the ejectors' motive glycol vapour, about 200 kPa(a), ASSUMED
COLD_K = 313.15  # spray glycol, condensate and after-condensers
PUMP_EFF = 0.60
RHO_PASTE = 1300.0  # kg/m3, ASSUMED
RHO_MELT = 1150.0  # kg/m3, ASSUMED (amorphous 1370 kg/m3 at room temperature, Wikipedia; the melt
#                    lighter)
MELT_DP_KPA = 15000.0  # the two melt pumps (prepolymer and finisher discharge, melt filter), ASSUMED
HTM_DT_K = 20.0  # HTM supply/return difference (design basis)
HTM_CP = 2.3  # kJ/(kg K), ASSUMED for a diphenyl/diphenyl oxide type medium
HTM_RHO = 850.0
HTM_DP_KPA = 500.0
AGITATORS_KW = {"paste": 150.0, "esterifiers": 300.0, "prepolymerisers": 200.0, "finisher": 300.0}
VACUUM_KW = 250.0  # liquid-ring pumps and spray glycol pumps, ASSUMED
PELLETISER_KW = 350.0  # cutter, cutter water pumps, centrifugal dryer, ASSUMED
CONVEYING_KWH_T = 5.0  # pneumatic chip conveying per t, ASSUMED
GAS_DT_K = 80.0  # the crystallisers' nitrogen cools by 80 K across the chips, ASSUMED
GAS_CP = 1.05  # kJ/(kg K) nitrogen
GAS_RHO = 0.85  # kg/m3 at about 450 K and 110 kPa(a)
CRY_DP_KPA = 10.0  # crystallisers' blower
SSP_GAS_RATIO = 0.8  # kg nitrogen per kg chips through the SSP reactor, ASSUMED
SSP_DP_KPA = 30.0
BLOWER_EFF = 0.70


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def hvap(c: str, t: float) -> float:
    """kJ/kmol at t (thermo 0.6.1 EnthalpyVaporization; acetaldehyde above its critical
    temperature, 466 K, taken as 0: it is a gas there)."""
    ch = chem(c)
    if t >= ch.Tc:
        return 0.0
    return ch.EnthalpyVaporization(t)


def psat(c: str, t: float) -> float:
    """kPa at t (thermo 0.6.1 VaporPressure)."""
    return chem(c).VaporPressure(t) / 1000.0


def h_ig(comp: dict, t: float) -> float:
    """Sensible ideal-gas enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(k / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, k in enumerate(a))


def h(n: dict[str, float], t: float, comps: dict, vapour: bool = False) -> float:
    """kW: the stream's sensible enthalpy on the condensed basis (vapour: a condensable with its
    heat of vaporization at t)."""
    total = 0.0
    for c, v in n.items():
        cl = comps[c].get("liquid_heat_capacity")
        if cl is not None:
            total += v * cl * (t - T0)
            if vapour and c in CONDENSABLE:
                total += v * hvap(c, t)
        else:
            total += v * h_ig(comps[c], t)
    return total / 3600.0


def h_gas(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: ideal-gas sensible enthalpy (no phase change), for the SSP loop gas."""
    return sum(v * h_ig(comps[c], t) for c, v in n.items()) / 3600.0


def solve_t(f, lo: float, hi: float) -> float:
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def dp(n: dict[str, float]) -> float:
    """Number-average degree of polymerisation counting every chain end: the chains are the
    hydroxyl-ended ones (EGE, one glycol per chain) and the acid-ended ones (a free PTA or IPA,
    two carboxyl ends), the free acids counted as units; Mn = 2 / ([OH] + [COOH])."""
    acid = n.get("PTA", 0.0) + n.get("IPA", 0.0)
    return (sum(n.get(u, 0.0) for u in UNITS) + acid) / (n["EGE"] + acid)


def main() -> None:
    fs, comps = load()
    st = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {k: kmol(s, comps) for k, s in st.items() if "flow" in s["state"]["design"]}
    mass = {k: s["state"]["design"]["flow"]["value"] for k, s in st.items() if "flow" in s["state"]["design"]}
    temp = {k: s["state"]["design"]["temperature"]["value"] for k, s in st.items()
            if "temperature" in s["state"]["design"]}
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"]
            if s.get("kind") == "energy" and "state" in s and "duty" in s["state"]["design"]}
    out: dict[str, dict] = {}

    # --- S5: the paste, S1 to S4 mixed adiabatically on the constant heat capacities
    feeds = ("S1", "S2", "S3", "S4")
    h_in = sum(h(n[s], temp[s], comps) for s in feeds)
    mixed = {}
    for s in feeds:
        for c, v in n[s].items():
            mixed[c] = mixed.get(c, 0.0) + v
    t5 = solve_t(lambda t: h(mixed, t, comps) - h_in, 280.0, 400.0)
    out["S5"] = {"temperature": round(t5, 2)}

    # --- evaporation of the vapour each reactor forms, at the vessel's temperature (Q2, Q5, Q7)
    def latent(s: str) -> float:
        return sum(v * hvap(c, temp[s]) for c, v in n[s].items() if c in CONDENSABLE) / 3600.0

    # --- C101's reflux: C101_REFLUX mol per mol of column water, condensed at the top (373 K) and
    # boiled up again in the esterifiers at their temperature; the same heat goes into Q2 and Q3
    reflux = sum(C101_REFLUX * v * (comps[c]["liquid_heat_capacity"] * (temp["S7"] - TOP_K) + hvap(c, temp["S7"]))
                 for c, v in n["S9"].items() if c in CONDENSABLE) / 3600.0

    out["Q2"] = {"duty": round(latent("S7") + reflux, 1)}
    out["Q5"] = {"duty": round(latent("S13"), 1)}
    out["Q7"] = {"duty": round(latent("S16"), 1)}

    # --- C101: bottoms at their bubble point at 110 kPa(a), condenser from the energy balance
    p10 = st["S10"]["state"]["design"]["pressure"]["value"]
    x10 = {c: v / sum(n["S10"].values()) for c, v in n["S10"].items()}
    t10 = solve_t(lambda t: sum(x * psat(c, t) for c, x in x10.items()) - p10, 300.0, 500.0)
    out["S10"] = {"temperature": round(t10, 2)}
    q3 = (h(n["S7"], temp["S7"], comps, vapour=True) - h(n["S9"], temp["S9"], comps) - h(n["S10"], t10, comps)
          + reflux)
    out["Q3"] = {"duty": round(q3, 1)}

    # --- V104 spray condensers: the two vacuum vapours, each at its own temperature, to the
    # condensate S11 and the vapour S19 at 313 K
    q9 = (h(n["S13"], temp["S13"], comps, vapour=True) + h(n["S16"], temp["S16"], comps, vapour=True)
          - h(n["S11"], temp["S11"], comps) - h(n["S19"], temp["S19"], comps, vapour=True))
    out["Q9"] = {"duty": round(q9, 1)}

    # --- V105: the ejectors' motive glycol raised on HTM (Q8) and condensed again with the
    # suction vapour's water and glycol in the after-condensers (Q10)
    motive = MOTIVE_RATIO * mass["S19"] / comps["EG"]["molar_mass"]  # kmol/h
    q8 = motive * (comps["EG"]["liquid_heat_capacity"] * (MOTIVE_K - COLD_K) + hvap("EG", MOTIVE_K)) / 3600.0
    q10 = q8 + h(n["S19"], temp["S19"], comps, vapour=True) - h(n["S20"], temp["S20"], comps) \
        - h(n["S21"], temp["S21"], comps, vapour=True)
    out["Q8"] = {"duty": round(q8, 1)}
    out["Q10"] = {"duty": round(q10, 1)}

    # --- P101: melt to chips in the cutter water; the cutter water's make-up leaves warm
    q11 = (mass["S35"] * CP_PELLET * (temp["S35"] - temp["S24"])
           - mass["S22"] * CP_WATER * (CUTTER_OUT_K - temp["S22"])) / 3600.0
    out["Q11"] = {"duty": round(q11, 1)}

    # --- CR201: chips heated from 333 to 483 K, their volatiles evaporated into the nitrogen
    q12 = (mass["S26"] * CP_CHIPS * (temp["S26"] - temp["S24"]) / 3600.0
           + h(n["S25"], temp["S25"], comps, vapour=True) - h(n["S25"], temp["S24"], comps))
    out["Q12"] = {"duty": round(q12, 1)}

    # --- E201: chips cooled to the silos
    q13 = mass["S29"] * CP_CHIPS * (temp["S29"] - temp["S30"]) / 3600.0
    out["Q13"] = {"duty": round(q13, 1)}

    # --- S33: the loop gas to the oxidiser, S25, S28, S31 and S32 mixed on ideal gases
    gas_in = ("S25", "S28", "S31", "S32")
    hg = sum(h_gas(n[s], temp[s], comps) for s in gas_in)
    gmix = {}
    for s in gas_in:
        for c, v in n[s].items():
            gmix[c] = gmix.get(c, 0.0) + v
    t33 = solve_t(lambda t: h_gas(gmix, t, comps) - hg, 280.0, 600.0)
    out["S33"] = {"temperature": round(t33, 2)}

    # --- drives
    def pump(kg_h: float, dp_kpa: float, rho: float) -> float:
        return kg_h / 3600.0 / rho * dp_kpa / PUMP_EFF

    htm = sum(duty.get(q, 0.0) for q in ("Q1", "Q4", "Q6")) + out["Q2"]["duty"] + out["Q5"]["duty"] \
        + out["Q7"]["duty"] + q8
    htm_kg_h = htm / (HTM_CP * HTM_DT_K) * 3600.0
    p1 = (AGITATORS_KW["paste"] + AGITATORS_KW["esterifiers"] + pump(mass["S5"], 400.0, RHO_PASTE)
          + pump(htm_kg_h, HTM_DP_KPA, HTM_RHO))
    p2 = AGITATORS_KW["prepolymerisers"] + AGITATORS_KW["finisher"] + pump(mass["S35"], MELT_DP_KPA, RHO_MELT)
    p3 = VACUUM_KW
    p4 = PELLETISER_KW
    cry_gas = q12 / (GAS_CP * GAS_DT_K)  # kg/s
    ssp_gas = SSP_GAS_RATIO * mass["S26"] / 3600.0
    p5 = ((cry_gas * CRY_DP_KPA + ssp_gas * SSP_DP_KPA) / GAS_RHO / BLOWER_EFF
          + CONVEYING_KWH_T * mass["S30"] / 1000.0)
    for k, v in {"P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5}.items():
        out[k] = {"duty": round(v, 1)}

    for k, v in out.items():
        print(k, v)
    product = mass["S30"] / 1000.0
    print("degree of polymerisation ((units + acid) / (chain-end glycol + acid)): oligomer S8 %.1f, "
          "prepolymer S14 %.1f, melt S17 %.1f, chips S30 %.1f" % (dp(n["S8"]), dp(n["S14"]), dp(n["S17"]), dp(n["S30"])))
    w30 = {c: v * comps[c]["molar_mass"] / mass["S30"] for c, v in n["S30"].items()}
    acid_ends = 2 * (n["S30"].get("PTA", 0) + n["S30"].get("IPA", 0)) / mass["S30"] * 1e6  # mmol/kg
    oh_ends = 2 * n["S30"]["EGE"] / mass["S30"] * 1e6  # mmol/kg
    print("chips: DEG %.2f wt%% (as diethylene glycol), hydroxyl ends %.0f and carboxyl ends %.0f mmol/kg "
          "(Mn %.0f g/mol), acetaldehyde %.1f ppm, free glycol %.0f ppm"
          % (100 * n["S30"]["DEGU"] * 106.12 / mass["S30"], oh_ends, acid_ends, 2e6 / (oh_ends + acid_ends),
             1e6 * w30.get("AA", 0), 1e6 * w30.get("EG", 0)))
    print("process column reflux (ratio %.2f): %.1f kW in Q2 and Q3" % (C101_REFLUX, reflux))
    print("paste %.2f K, column bottoms %.2f K, gas to the oxidiser %.2f K" % (t5, t10, t33))
    print("per t of PET: HTM %.0f MJ (core Q1 %.0f, Q4 %.0f, Q6 %.0f; evaporation Q2 %.0f, Q5 %.0f, Q7 %.0f; "
          "motive Q8 %.0f), MP steam %.0f MJ, cooling water %.0f MJ, electricity %.1f kWh"
          % (htm * 3.6 / product, duty.get("Q1", 0) * 3.6 / product, duty.get("Q4", 0) * 3.6 / product,
             duty.get("Q6", 0) * 3.6 / product, out["Q2"]["duty"] * 3.6 / product,
             out["Q5"]["duty"] * 3.6 / product, out["Q7"]["duty"] * 3.6 / product, q8 * 3.6 / product,
             q12 * 3.6 / product,
             (q3 + q9 + q10 + q11 + q13 + duty.get("Q14", 0)) * 3.6 / product,
             (p1 + p2 + p3 + p4 + p5) / product))

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
