"""What core cannot calculate in the 1,6-hexanediol plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the methanol ratio and the fresh hydrogen),
the conversion reactors R101 and R201, the component separators, the purge and the four
recycles (tears S8, S11, S26, S28); it also writes R-101's duty (Q1) from its heats of reaction.
This script reads the streams propagate wrote and gives what core has no model for (DESIGN.md
L-2, L-3):

- the temperatures of the streams core does not derive: the dissolver's outlet (S3, S4), the
  pumps' and compressors' discharges (S13, S14, S26), the hydrogenation feed (S15), R-201's
  adiabatic outlet (S18) and the effluent after the feed/effluent exchanger (S19);
- every other duty and power (kW), the energy streams Q2 to Q18 and P1 to P5;
- the dew-point check of R-201's outlet and the plant's overall energy closure.

One enthalpy basis, the formation enthalpies at 298.15 K (so the heats of reaction are inside
the balances): a liquid at Hf(liquid) + cp_liquid (T - 298.15); a vapour at Hf(liquid) +
Hvap(298.15 K) + cp_ideal_gas (T - 298.15); hydrogen and nitrogen are gases everywhere (their
solution in the liquids is not modelled, DESIGN.md L-5); the adipic acid feed is a solid.
Constant heat capacities at 400 K. Every number is a single fact as `chemicals` 1.5.2 or
`thermo` 0.6.1 package it (DESIGN.md SRC-7), or ASSUMED where so marked.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618  # kJ/(kmol K)

# Liquid formation enthalpies at 298.15 K, kJ/kmol (chemicals 1.5.2, SRC-7): methanol and water
# ATcT; DMA the NIST WebBook value as packaged; HDO and 1-hexanol CRC; adipic acid the CRC solid
# value -994300 plus its heat of fusion 36300 (chemicals 1.5.2), as dissolved acid (ASSUMED: the
# heat of fusion stands for its heat of solution in methanol). MMA, MHC and HHHC have no packaged
# value: ASSUMED by the group argument of D-008 (MMA the mean of adipic acid and DMA, MHC the
# mean of DMA and HDO, HHHC = MHC + HDO - methanol).
HF_LIQ = {
    "AA": -958000.0, "MEOH": -238400.0, "H2O": -285825.0, "MMA": -910400.0,
    "DMA": -862800.0, "HDO": -548600.0, "MHC": -705700.0, "HEXOL": -377500.0,
    "HHHC": -1015900.0,
}
HF_SOLID_AA = -994300.0  # CRC, as packaged
CP_SOLID_AA = 200.0  # kJ/(kmol K), ASSUMED (only 15 K of sensible heat ride on it)
# Heats of vaporization at 298.15 K, kJ/kmol: the gas less the liquid formation enthalpy where
# both are packaged (methanol and water ATcT, HDO and 1-hexanol CRC); thermo's Morgan-Kobayashi
# estimate for DMA and MMA; MHC the mean of DMA and HDO, HHHC = MHC + HDO - methanol (ASSUMED)
HVAP = {
    "MEOH": 37700.0, "H2O": 44003.0, "MMA": 96022.0, "DMA": 66559.0, "HDO": 87400.0,
    "MHC": 76980.0, "HEXOL": 61600.0, "HHHC": 126680.0, "AA": 130270.0,
}
# Ideal-gas heat capacities at 400 K, kJ/(kmol K), thermo 0.6.1's default methods (HEOS fits for
# hydrogen, nitrogen, methanol and water, TRCIG for 1-hexanol, Joback for the rest); MHC and
# HHHC by the same group argument (ASSUMED)
CP_IG = {
    "H2": 29.2, "N2": 29.2, "MEOH": 51.6, "H2O": 34.3, "MMA": 241.6, "DMA": 270.6,
    "HDO": 211.7, "MHC": 241.2, "HEXOL": 196.5, "HHHC": 401.3, "AA": 214.4,
}
GASES = ("H2", "N2")
LIGHT = ("MEOH", "H2O")  # vapour in the two-phase streams S15, S19 (D-008)

# HDO's vapour pressure for the dew-point check (D-005, D-008): Clausius-Clapeyron through its
# normal boiling point 523.15 K (SRC-8) with thermo's Morgan-Kobayashi heat of vaporization
# there, 66.2 kJ/mol; thermo's default (Ambrose-Walton) gives half of it near the boiling point
HDO_TB, HDO_HVAP_TB = 523.15, 66200.0

# design choices (DESIGN.md D-004 to D-008), ASSUMED
ETA_PUMP = 0.70
ETA_COMPRESSOR = 0.75  # isentropic, K-201 and K-202
ETA_DRIVE = 0.95  # motor and gear
RHO_LIQ = 900.0  # kg/m3, the esterification feed (methanol-rich) and DMA (1060) taken alike
RHO_DMA = 1060.0
P5_ALLOWANCE_KW = 80.0  # vacuum pumps of C-103, C-302, C-303, reflux and transfer pumps
REFLUX = {"C101": 0.5, "C102": 1.0, "C103": 0.5, "C301": 0.3, "C302": 5.0, "C303": 1.0}
T_TOP = {  # temperatures at which the overheads condense, K
    "C101": 343.15,  # methanol/water at 120 kPa(a)
    "C102": 338.15,  # methanol at 110 kPa(a)
    "C103": 388.15,  # DMA at 1.8 kPa(a), US 8 124 815 B2
    "C301": 338.15,  # methanol at 110 kPa(a)
    "C302": 340.0,  # the light ends at 10 kPa(a): hexanol and esters condensed, ASSUMED
    "C303": 454.0,  # HDO at 10 kPa(a), the distillate S32
}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    return comps, streams, energy


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def h_liq(c, t, comps):
    return HF_LIQ[c] + comps[c]["liquid_heat_capacity"] * (t - T0)


def h_vap(c, t):
    if c in GASES:
        return CP_IG[c] * (t - T0)
    return HF_LIQ[c] + HVAP[c] + CP_IG[c] * (t - T0)


def enthalpy(flows, t, phase, comps):
    """kW of component flows (kmol/h) at t. phase: liquid, vapor, two-phase (LIGHT and gases
    vapour, the rest liquid) or solid (the adipic acid feed)."""
    total = 0.0
    for c, n in flows.items():
        if phase == "solid":
            total += n * (HF_SOLID_AA + CP_SOLID_AA * (t - T0))
        elif c in GASES or phase == "vapor" or (phase == "two-phase" and c in LIGHT):
            total += n * h_vap(c, t)
        else:
            total += n * h_liq(c, t, comps)
    return total / 3600.0


def solve_t(target_kw, flows, phase, comps, lo=250.0, hi=700.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, phase, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def psat_hdo(t):
    return 101.325 * math.exp(-HDO_HVAP_TB / R * (1.0 / t - 1.0 / HDO_TB))


def main() -> None:
    comps, streams, energy = load()
    temps: dict[str, float] = {}
    out: dict[str, dict] = {}

    def f(sid):
        return kmol(streams[sid], comps)

    def state(sid, key, default=None):
        v = streams[sid]["state"]["design"].get(key)
        return v["value"] if v else default

    def t_of(sid):
        return temps.get(sid, state(sid, "temperature"))

    def phase_of(sid):
        return "solid" if sid == "S1" else state(sid, "phase", "liquid")

    def h(sid, t=None, phase=None):
        return enthalpy(f(sid), t if t is not None else t_of(sid), phase or phase_of(sid), comps)

    def mass(sid):
        return streams[sid]["state"]["design"]["flow"]["value"]

    def condenser(sid, column):
        """(1 + R) x the distillate condensed at T_TOP, then cooled to the distillate's T."""
        d, t_top = f(sid), T_TOP[column]
        latent = enthalpy(d, t_top, "vapor", comps) - enthalpy(d, t_top, "liquid", comps)
        return (1.0 + REFLUX[column]) * latent + enthalpy(d, t_top, "liquid", comps) - h(sid)

    def compressor(sid_in, sid_out):
        n = f(sid_in)
        t1 = t_of(sid_in)
        ntot = sum(n.values())
        cp = sum(n[c] * CP_IG[c] for c in n) / ntot
        ratio = state(sid_out, "pressure") / state(sid_in, "pressure")
        t2s = t1 * ratio ** (R / cp)
        w = ntot * cp * (t2s - t1) / ETA_COMPRESSOR / 3600.0  # kW of shaft work into the gas
        temps[sid_out] = solve_t(h(sid_in) + w, n, "vapor", comps)
        return w

    def pump(sid_in, sid_out, rho):
        v = mass(sid_in) / rho / 3600.0
        w = v * (state(sid_out, "pressure") - state(sid_in, "pressure")) / ETA_PUMP
        temps[sid_out] = solve_t(h(sid_in) + w, f(sid_out), phase_of(sid_out), comps)
        return w

    # ---- esterification ---------------------------------------------------------------
    h_in_m101 = sum(h(s) for s in ("S1", "S2", "S8", "S11", "S28"))
    temps["S3"] = solve_t(h_in_m101, f("S3"), "liquid", comps)
    w_p101 = pump("S3", "S4", RHO_LIQ)
    q1_script = h("S5") - h("S4")  # R-101's feed heater and heat of esterification
    q1_core = energy["Q1"]["state"]["design"]["duty"]["value"]

    # C-101's overhead goes to C-102 as vapour (S6): its condenser returns the reflux only
    d6 = f("S6")
    q3 = REFLUX["C101"] * (enthalpy(d6, T_TOP["C101"], "vapor", comps)
                           - enthalpy(d6, T_TOP["C101"], "liquid", comps))
    q2 = q3 + h("S6") + h("S9") - h("S5")
    q5 = condenser("S8", "C102")
    q4 = q5 + h("S8") + h("S7") - h("S6")
    q6 = h("S7") - h("S35")
    q8 = condenser("S10", "C103")
    q7 = q8 + h("S10") + h("S11") - h("S9")

    # ---- hydrogenation ----------------------------------------------------------------
    w_k201 = compressor("S12", "S13")
    w_p201 = pump("S10", "S14", RHO_DMA)
    w_k202 = compressor("S23", "S26")
    temps["S15"] = solve_t(h("S13") + h("S14") + h("S26"), f("S15"), "two-phase", comps)
    q9 = h("S16") - h("S15")  # the exchanger's cold side: DMA vaporised, the feed to 453 K
    q10 = h("S17") - h("S16")
    temps["S18"] = solve_t(h("S17"), f("S18"), "vapor", comps)  # adiabatic R-201
    temps["S19"] = solve_t(h("S18") - q9, f("S19"), "two-phase", comps)
    q11 = h("S19") - h("S21") - h("S27")

    # R-201's outlet against its dew point (HDO the least volatile main component)
    n18 = f("S18")
    y_hdo = n18["HDO"] / sum(n18.values())
    p_hdo = y_hdo * state("S18", "pressure")
    dew_margin = p_hdo / psat_hdo(temps["S18"])
    # R-201's inlet: DMA's partial pressure against its vapour pressure at S16 (thermo, Landolt)
    n16 = f("S16")
    p_dma = n16["DMA"] / sum(n16.values()) * state("S16", "pressure")

    # thermal screening of R-201 (D-009): the design rise, and the rise if the cycle gas is
    # lost (K-202 trip) while the DMA and the fresh hydrogen keep coming, H1's heat into the DMA
    # and 4.5 mol of hydrogen per mol (vapour heat capacities at 400 K, no losses)
    dt_design = temps["S18"] - t_of("S17")
    dt_no_cycle = 66360.0 / (CP_IG["DMA"] + 4.5 * CP_IG["H2"])

    # ---- distillation -----------------------------------------------------------------
    q13 = condenser("S28", "C301")
    q12 = q13 + h("S28") + h("S29") - h("S27")
    q15 = condenser("S30", "C302")
    q14 = q15 + h("S30") + h("S31") - h("S29")
    q17 = condenser("S32", "C303")
    q16 = q17 + h("S32") + h("S34") - h("S31")
    q18 = h("S32") - h("S33")

    duties = {"Q2": q2, "Q3": q3, "Q4": q4, "Q5": q5, "Q6": q6, "Q7": q7, "Q8": q8, "Q9": q9,
              "Q10": q10, "Q11": q11, "Q12": q12, "Q13": q13, "Q14": q14, "Q15": q15,
              "Q16": q16, "Q17": q17, "Q18": q18}
    shaft = {"P1": w_p101, "P2": w_k201, "P3": w_p201, "P4": w_k202}
    for k, v in duties.items():
        out[k] = {"duty": round(v, 1)}
    for k, v in shaft.items():
        out[k] = {"duty": round(v / ETA_DRIVE, 1)}
    out["P5"] = {"duty": P5_ALLOWANCE_KW}
    for sid in ("S3", "S4", "S13", "S14", "S15", "S18", "S19", "S26"):
        out[sid] = {"temperature": round(temps[sid], 2)}

    # ---- overall energy balance: feeds + heat + shaft work = products + cooling water ----
    feeds = h("S1") + h("S2") + h("S12")
    prods = h("S22") + h("S30") + h("S33") + h("S34") + h("S35")
    heat_in = q1_script + q2 + q4 + q7 + q10 + q12 + q14 + q16
    cw = q3 + q5 + q6 + q8 + q11 + q13 + q15 + q17 + q18
    imbalance = feeds + heat_in + sum(shaft.values()) - prods - cw

    product = mass("S33")
    hdo_kmol = f("S33")["HDO"]
    steam = {"LPS": q1_core + q2 + q4, "MPS": q7 + q12, "HPS": q10 + q14 + q16}
    power = sum(out[p]["duty"] for p in ("P1", "P2", "P3", "P4", "P5"))
    print("temperatures: " + ", ".join(f"{s} {temps[s]:.2f} K" for s in out if s.startswith("S")))
    print(f"R-101 duty: script {q1_script:.1f} kW, core (Q1) {q1_core:.1f} kW")
    print(f"R-201: inlet H2/DMA {n16['H2'] / n16['DMA']:.1f} mol/mol, DMA {p_dma:.1f} kPa at "
          f"{t_of('S16'):.1f} K; outlet {temps['S18']:.2f} K, HDO {p_hdo:.1f} kPa against "
          f"{psat_hdo(temps['S18']):.1f} kPa vapour pressure ({dew_margin:.2f} of saturation)")
    print(f"R-201 thermal screening: design rise {dt_design:.1f} K; without the cycle gas "
          f"{dt_no_cycle:.0f} K from {t_of('S17'):.0f} K (MTSR about {t_of('S17') + dt_no_cycle:.0f} K)")
    print(f"E-201: {q9:.1f} kW; hot side leaves at {temps['S19']:.1f} K, cold side enters at "
          f"{temps['S15']:.1f} K")
    print(f"overall energy balance closes within {imbalance:.2f} kW (R-101 by the script)")
    print(f"per kg HDO: LP steam {steam['LPS'] / product:.4f}, MP steam {steam['MPS'] / product:.4f},"
          f" HP steam {steam['HPS'] / product:.4f}, cooling water {cw / product:.4f},"
          f" electricity {power / product:.4f} kWh")
    print(f"yield on adipic acid {hdo_kmol / f('S1')['AA']:.4f} mol/mol; hydrogen "
          f"{mass('S12') / product:.5f} kg/kg; methanol make-up {mass('S2') / product:.5f} kg/kg")
    for k in sorted((k for k in out if not k.startswith("S")), key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    if temps["S19"] < temps["S15"] + 10.0:
        raise SystemExit("E-201: the hot side leaves within 10 K of the cold inlet (D-008)")
    if dew_margin > 0.9:
        raise SystemExit("R-201's outlet within 10 % of its dew point (D-005)")
    if abs(imbalance) > 1.0:
        raise SystemExit(f"energy balance open by {imbalance:.1f} kW")
    write_balance_output({"design": out})


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
