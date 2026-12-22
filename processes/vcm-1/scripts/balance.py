"""What core cannot calculate in the vinyl chloride plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the oxychlorination feed of US 6 180 841 B1
Example 3, the purge, the caustic and the combustion air), the conversion reactors, the component
separators, the splitter and the three recycles (tears S10, S13, S43), and writes the conversion
duties of R101 (Q20, the rest of its heat after Q1), R201 (Q2, the rest of its heat after Q3 to Q6
and Q8) and R401 (Q9) on the elements basis from the ideal-gas data of process/materials.yaml
(core ADR 0059). This script reads the streams propagate wrote and gives what core has no model
for (DESIGN.md L-2, L-3):

- the temperatures of the adiabatic mixers M201 (S14), M301 (S30) and M601 (S60), and of the
  recycle gas S13 at the compressor's discharge;
- every other duty and power (kW): the energy streams Q1, Q3 to Q6, Q8, Q10 to Q19, P1 to P4;
- the natural gas S44 of the cracking furnace, from the firebox's energy balance.

Q1 depends on the propagated Q2 and Q2 on this script's Q3 to Q8: run propagate and this script
in turn until neither changes (two rounds from a converged state).

One enthalpy basis throughout: liquids from 298.15 K at a constant heat capacity; vapours from
the liquid at 298.15 K through the heat of vaporization at 298.15 K and the ideal-gas heat
capacity of process/materials.yaml; the permanent gases and HCl as ideal gases, also where a
liquid carries them (their heats of solution are left out, L-2); NaOH and NaCl carry no sensible
heat (their water does). The liquid heat capacities and heats of vaporization are thermo 0.6.1's
values (DESIGN.md SRC-6), single facts with the method named (library ADR 0037).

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
R = 8.314462618  # kJ/(kmol K)

# liquid heat capacities, kJ/(kmol K): thermo 0.6.1 HeatCapacityLiquid, the mean over the range
# each liquid sees here (EDC HEOS_FIT 128.9 at 298 K, 137.4 at 373 K; VCM HEOS_FIT 94.8 at 298,
# 97.8 at 313 K; water HEOS_FIT; the others DADGOSTAR_SHAW at 298-350 K), DESIGN.md SRC-6
CP_LIQ = {"EDC": 133.0, "VCM": 97.0, "H2O": 75.4, "TCE": 113.0, "ETCL": 100.0, "CLP": 128.0, "CHLR": 101.0}
# heats of vaporization at 298.15 K, kJ/kmol: thermo 0.6.1 EnthalpyVaporization (EDC, VCM, water
# HEOS_FIT; TCE and chloroethane DIPPR_PERRY_8E; chloroprene and chloral MORGAN_KOBAYASHI, an
# estimation), SRC-6
HVAP_298 = {"EDC": 35089.0, "VCM": 20404.0, "H2O": 43987.0, "TCE": 39273.0, "ETCL": 24076.0,
            "CLP": 28912.0, "CHLR": 37632.0}
CONDENSABLE = tuple(HVAP_298)
NO_HEAT = ("NAOH", "NACL")  # dissolved salts: their water carries the sensible heat
# at the condensers' temperatures, kJ/kmol (thermo 0.6.1, HEOS_FIT), SRC-6
HVAP_HCL_246 = 13213.0  # HCl at its saturation at 1200 kPa(a), 246.5 K
HVAP_EDC_345 = 32715.0  # EDC at C-301's top
HVAP_EDC_360 = 31900.0  # EDC at C-302's top, 110 kPa(a) (interpolated 345-373 K)
HVAP_VCM_313 = 19557.0  # VCM at C-402's top, 600 kPa(a)
PSAT_EDC_313 = 20.67  # kPa, EDC's vapour pressure at 313.15 K (thermo 0.6.1 HEOS_FIT)
PSAT_EDC_253 = 0.778  # kPa, at 253.15 K

# design choices (DESIGN.md D-008), ASSUMED
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-201
ETA_DRIVE = 0.95  # motor and gear
ETA_PUMP = 0.70
COP_253 = 2.0  # refrigeration for V-201's condensers, evaporating near 245 K
COP_241 = 1.8  # refrigeration for C-401's condenser, evaporating near 238 K
C301_VAPOUR_PER_FEED = 0.15  # mol of overhead vapour per mol of C-301's feed (drying column)
C302_REFLUX = 0.8  # reflux ratio of the heavy-ends column (about 1.9 x its minimum, D-007)
C401_REFLUX = 1.0  # reflux ratio of the HCl column over its HCl distillate
C402_REFLUX = 0.4  # reflux ratio of the VCM column (relative volatility VCM/EDC about 10)
FURNACE_LOSS = 0.02  # casing and radiation loss of F-401, share of the fuel's LHV
HEAT_NEUT = 130800.0  # kJ/kmol HCl: absorbed from the gas into water and neutralised (D-010)
PUMPS_OTHER_KW = 150.0  # reflux, transfer, quench and caustic pumps
RHO_EDC = 1180.0  # kg/m3, liquid EDC near 353 K (thermo 0.6.1, rounded)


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


def h_ig(comp, t):
    """Ideal-gas sensible enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]

    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(len(a)))

    return R * (integral(t) - integral(T0))


def enthalpy(flows, t, phase, comps):
    """kW of a stream on the basis of the module docstring."""
    total = 0.0
    for c, n in flows.items():
        if c in NO_HEAT:
            continue
        if c in CONDENSABLE and phase != "vapor":
            h = CP_LIQ[c] * (t - T0)
        elif c in CONDENSABLE:
            h = HVAP_298[c] + h_ig(comps[c], t)
        else:
            h = h_ig(comps[c], t)
        total += n * h
    return total / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, flows, phase, comps, lo=200.0, hi=900.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, phase, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main() -> None:
    comps, streams, energy = load()
    temps: dict[str, float] = {}
    out: dict[str, dict] = {}

    def t_of(sid):
        return temps.get(sid, state(streams[sid], "temperature"))

    def f(sid):
        return kmol(streams[sid], comps)

    def h(sid, t=None, phase=None):
        s = streams[sid]
        return enthalpy(f(sid), t if t is not None else t_of(sid),
                        phase or state(s, "phase", "vapor"), comps)

    def mix(out_sid, in_sids):
        t = solve_t(sum(h(s) for s in in_sids), f(out_sid), state(streams[out_sid], "phase"), comps)
        temps[out_sid] = t
        return t

    def duty(eid):
        return energy[eid]["state"]["design"]["duty"]["value"]

    # ---------------------------------------------------------------- direct chlorination
    # V-101: the product vapour S3 condensed to the vent S4 and the EDC S5 (Q11)
    out["Q11"] = h("S3") - h("S4") - h("S5")

    # ---------------------------------------------------------------- oxychlorination
    # K-201: the recycle gas S22 compressed to S13's pressure, ideal gas, mean cp at the inlet
    f22 = f("S22")
    t22 = t_of("S22")
    n22 = sum(f22.values())
    cp = sum(n * (h_ig(comps[c], t22 + 1) - h_ig(comps[c], t22)) for c, n in f22.items()) / n22
    t13s = t22 * (state(streams["S13"], "pressure") / state(streams["S22"], "pressure")) ** (R / cp)
    h22 = enthalpy(f22, t22, "vapor", comps)
    w = (enthalpy(f22, t13s, "vapor", comps) - h22) / ETA_COMPRESSOR
    temps["S13"] = solve_t(h22 + w, f22, "vapor", comps)
    out["P1"] = w / ETA_DRIVE

    # M201: the HCl S10, the ethylene S11, the oxygen S12 and the recycle gas S13; E-201 heats the
    # mixture to S15 with R-201's steam (Q3)
    mix("S14", ("S10", "S11", "S12", "S13"))
    out["Q3"] = h("S15") - h("S14")

    # E-202: the effluent S16 cooled to S17 on cooling water (Q12)
    out["Q12"] = h("S16") - h("S17")

    # V-201: quench to 313 K on cooling water, then refrigeration to 253 K of the gas and the
    # organic phase, with the EDC that is still vapour at 313 K condensed (Raoult, x = 1)
    gas = f("S18")
    n_nc = sum(n for c, n in gas.items() if c not in CONDENSABLE)
    p = state(streams["S18"], "pressure")
    edc_313 = n_nc * PSAT_EDC_313 / (p - PSAT_EDC_313)
    edc_253 = n_nc * PSAT_EDC_253 / (p - PSAT_EDC_253)
    q_ref = (h("S18", 313.15) - h("S18") + h("S19", 313.15) - h("S19")
             + (edc_313 - edc_253) * HVAP_298["EDC"] / 3600.0)
    out["P2"] = q_ref / COP_253
    out["Q13"] = h("S17") - h("S18") - h("S19") - h("S20") + out["P2"]

    # R-202 and C-202: the neutralised water S24 heated and the overhead S25 stripped as vapour,
    # the stripped water S26 at its bubble point (Q6); the heat of neutralisation helps
    xi202 = f("S20").get("HCL", 0.0)
    out["Q6"] = h("S25") + h("S26") - h("S24") - xi202 * HEAT_NEUT / 3600.0

    # ---------------------------------------------------------------- EDC purification
    # C-301: the feed S30 (M301: the crude S19, the stripper overhead S25, the unconverted EDC S43);
    # overhead vapour C301_VAPOUR_PER_FEED x feed, condensed on cooling water (Q14); the reboiler
    # (Q4, R-201's steam) closes the column's balance
    mix("S30", ("S19", "S25", "S43"))
    v301 = C301_VAPOUR_PER_FEED * sum(f("S30").values())
    out["Q14"] = v301 * HVAP_EDC_345 / 3600.0
    out["Q4"] = out["Q14"] + h("S31") + h("S32") + h("S33") - h("S30")

    # C-302: the dry EDC S33 and the DC EDC S5; the pure EDC overhead at C302_REFLUX, condensed at
    # 360 K and subcooled to S34 (Q15); the reboiler is R-101's heat Q1, R-201's rest Q2 and the
    # imported steam Q7
    d34 = sum(f("S34").values())
    out["Q15"] = ((C302_REFLUX + 1) * d34 * HVAP_EDC_360 / 3600.0
                  + h("S34", 360.15, "liquid") - h("S34"))
    reb302 = out["Q15"] + h("S34") + h("S35") - h("S33") - h("S5")

    # ---------------------------------------------------------------- cracking
    # E-401: the EDC S34 evaporated and superheated to S36 in the convection section (Q10); the
    # coil R-401 takes Q9 (propagate); the firebox burns natural gas with air at 2.5 mol% O2 in the
    # wet flue gas, the flue gas leaving at S46's temperature, FURNACE_LOSS of the fuel lost
    out["Q10"] = h("S36") - h("S34")
    q9 = duty("Q9")
    ch4 = comps["CH4"]["ideal_gas"]["dHf_298"]
    lhv = -(comps["CO2"]["ideal_gas"]["dHf_298"] + 2 * comps["H2O"]["ideal_gas"]["dHf_298"] - ch4)
    air = f("S45")
    n_air = sum(air.values())
    x_air = {c: n / n_air for c, n in air.items()}
    # per kmol CH4: air a kmol with y_O2 = 0.025 in the flue: (a x_O2 - 2) / (a + 0) = 0.025 (the
    # moles do not change on burning methane)
    a = (2 + 0.025 * 1) / (x_air["O2"] - 0.025)
    flue = {c: a * x for c, x in x_air.items()}
    flue["O2"] -= 2
    flue["CO2"] = flue.get("CO2", 0.0) + 1
    flue["H2O"] = flue.get("H2O", 0.0) + 2
    h_flue = sum(n * h_ig(comps[c], t_of("S46")) for c, n in flue.items())  # kJ per kmol CH4
    n_ch4 = (q9 + out["Q10"]) * 3600.0 / (lhv * (1 - FURNACE_LOSS) - h_flue)
    m_ng = n_ch4 * comps["CH4"]["molar_mass"]
    out["S44"] = {"flow": round(m_ng, 1)}
    eta = (q9 + out["Q10"]) * 3600.0 / (n_ch4 * lhv)

    # E-402: the cracked gas S37 quenched and cooled to S38, HCl as a gas, the organics condensed (Q16)
    out["Q16"] = h("S37") - h("S38", None, "liquid")

    # C-401: HCl overhead at 246.5 K, reflux C401_REFLUX, refrigerated condenser (P3 at COP_241,
    # its heat with the power to cooling water, Q17); the reboiler closes the balance (Q8, R-201's
    # steam)
    d10 = sum(f("S10").values())
    q_c401 = C401_REFLUX * d10 * HVAP_HCL_246 / 3600.0
    out["P3"] = q_c401 / COP_241
    out["Q17"] = q_c401 + out["P3"]
    out["Q8"] = q_c401 + h("S10") + h("S39") - h("S38", None, "liquid")

    # C-402: VCM overhead at reflux C402_REFLUX, condensed at 313 K (Q18); the reboiler (Q5, R-201's
    # steam) closes the balance
    d40 = sum(f("S40").values())
    out["Q18"] = (C402_REFLUX + 1) * d40 * HVAP_VCM_313 / 3600.0
    out["Q5"] = out["Q18"] + h("S40") + h("S43") - h("S39")

    # pumps: the EDC feed of the cracker from about 110 to 2900 kPa(a), and the others (P4)
    m34 = streams["S34"]["state"]["design"]["flow"]["value"]
    dp = (state(streams["S34"], "pressure") - 110.0)  # kPa
    p_edc = m34 / RHO_EDC / 3600.0 * dp / ETA_PUMP / ETA_DRIVE
    out["P4"] = p_edc + PUMPS_OTHER_KW

    # ---------------------------------------------------------------- incinerator and effluent
    # R-501: the flue gas S53 (at the incinerator's 1373 K) and the caustic S55 quenched and
    # scrubbed; the HCl absorbed and neutralised; the gas S57 and the brine S58 at 343 K (Q19)
    xi501 = f("S53").get("HCL", 0.0)
    out["Q19"] = (h("S53") + h("S55") - h("S57") - h("S58") + xi501 * HEAT_NEUT / 3600.0)
    mix("S60", ("S26", "S32", "S58"))

    # ---------------------------------------------------------------- R-201's steam, R-101's heat and C-302
    # R-201's steam serves E-201, C-301, C-402, C-202 and C-401; propagate writes the rest (Q2) to
    # C-302's reboiler. R-101's heat covers the rest of that reboiler (Q1); propagate writes what
    # R-101 has beyond it to its own condenser on cooling water (Q20). The only steam import, Q21 to
    # C-402 (D-016), is a flowsheet stream on top of this balance, not computed here.
    q2 = duty("Q2")
    out["Q1"] = reb302 - q2
    r101 = duty("Q1") + duty("Q20")  # R-101's conversion duty, as propagate split it
    r201 = q2 + out["Q3"] + out["Q4"] + out["Q5"] + out["Q6"] + out["Q8"]

    result = {}
    for k, v in out.items():
        result[k] = v if isinstance(v, dict) else {"duty": round(v, 1)}
    for sid, t in temps.items():
        result.setdefault(sid, {})["temperature"] = round(t, 2)
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"R-201 heat (Q2 + Q3..Q6 + Q8): {r201:.1f} kW, of which Q2 to C-302 {q2:.1f} kW")
    print(f"C-302 reboiler {reb302:.1f} kW = Q2 {q2:.1f} + Q1 {out['Q1']:.1f}; R-101 {r101:.1f} kW, "
          f"to cooling water {r101 - out['Q1']:.1f} kW")
    print(f"F-401: absorbed {q9 + out['Q10']:.1f} kW (Q9 {q9:.1f}, Q10 {out['Q10']:.1f}); natural gas "
          f"{m_ng:.1f} kg/h; efficiency on LHV {eta:.3f}; air {a:.2f} kmol per kmol CH4")
    for k in sorted(result):
        print(k, result[k])
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")

    # checked on the propagated duties Q2 and Q20, which follow this script's values (rerun
    # propagate after changing them, D-008)
    if q2 < 0 or out["Q1"] < 0:
        raise SystemExit("R-201's steam exceeds its users and C-302: route the excess (D-008)")
    if out["Q1"] > r101 + 1.0:
        raise SystemExit("C-302's reboiler exceeds R-101's and R-201's heat: import steam (D-008)")


if __name__ == "__main__":
    main()
