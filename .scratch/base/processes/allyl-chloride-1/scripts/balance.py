"""What core cannot calculate in the allyl chloride plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the propene : chlorine ratio of US 6 011 186 A, the purge for
10 mol% propane in the recycle and 32 wt% hydrochloric acid), the chlorinator R101 (all the
chlorine converted with the patent's selectivities), the component separators and the propylene
recycle (tear S18). No property package of core covers the chlorinated C3 components or
HCl-water (DESIGN.md L-2), so this script gives every energy flow on its own data:

- the adiabatic chlorinator's energy check: the outlet temperature its feeds' preheat gives,
  against the patent's 505 C (D-005);
- the feed-effluent exchanger E-101/E-102 (Q1), the temperatures of the mixed propylene S3, the
  cooled effluent S7 and the recycle S18 after the compressor;
- the chlorine heater (Q2), the effluent cooler (Q3);
- the prefractionator C-101: reboiler (Q4), refrigerated condenser (P1, heat to cooling water Q5);
- the HCl absorber's cooling (Q6) from the NBS integral heat of solution;
- the propylene chiller-dryer (P2, Q7) and the compressor K-101 (P3);
- the lights and allyl chloride columns (Q8 to Q11) at 1.3 times Underwood's minimum reflux;
- the pumps (P4);
- checks: A101's water split against saturation, the dew point of S8, the bubble points the
  flowsheet states.

Enthalpy basis: formation enthalpies at 298.15 K of the ideal gases (process/reactions.yaml's
values), ideal-gas heat capacities (Poling et al. from process/materials.yaml; the chlorinated
C3 components from the cubic fits below), liquids at the gas's enthalpy less the heat of
vaporization of process/materials.yaml, plus their constant liquid heat capacity from 298.15 K.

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

# --- data (DESIGN.md SRC-8) ----------------------------------------------------------------
# Ideal-gas formation enthalpies of the chlorinated C3 components, kJ/kmol, as chemicals 1.5.2
# packages them (process/reactions.yaml): allyl chloride and 1-chloropropene NIST WebBook,
# 2-chloropropene CRC, 1,2-dichloropropane API TDB, 2,3-dichloropropene Yaws (estimate),
# 1,3-dichloropropene Joback (estimate)
DHF = {"ALC": -5600.0, "CP2": -21000.0, "CP1": -4600.0, "DCP": -165690.0,
       "D13": -19510.0, "D23": -47900.0}
# Their ideal-gas cp/R = a0 + a1 T + a2 T^2 + a3 T^3, least-squares fits over 298-800 K of
# thermo 0.6.1's HeatCapacityGas (TRC polynomials for ALC, CP2, DCP; Joback estimates for CP1,
# D13, D23, ASSUMED); the fits are within 0.06 cp/R of the package's values
CP_FIT = {
    "ALC": (0.565192, 0.0339054, -1.99722e-05, 4.01094e-09),
    "CP2": (0.62998, 0.037263, -2.92615e-05, 9.91367e-09),
    "CP1": (-0.135908, 0.0379604, -2.92983e-05, 9.73003e-09),
    "DCP": (0.909949, 0.0454898, -3.34527e-05, 1.01946e-08),
    "D13": (1.41452, 0.0387758, -3.17519e-05, 1.08125e-08),
    "D23": (2.79766, 0.0339529, -2.47039e-05, 7.4208e-09),
}
# Vapour pressures, ln(P / kPa) = A - B / (T + C), Antoine fits over 240-420 K (propylene
# 220-360 K) of thermo 0.6.1's VaporPressure (ALC and DCP Wagner-McGarry, CP2 Landolt, CP1,
# D13 and D23 Ambrose-Walton estimates, propylene and water the HEOS/IAPWS fits); within 3.4 %
ANTOINE = {
    "C3H6": (14.33555, 2111.20358, -8.17948),
    "ALC": (14.03096, 2593.30955, -42.38325),
    "CP2": (13.83403, 2353.39792, -40.37491),
    "CP1": (13.97404, 2569.39001, -33.68358),
    "DCP": (14.98846, 3599.37896, -22.61173),
    "D13": (14.01694, 3042.79075, -41.99963),
    "D23": (13.96884, 3029.91862, -40.9585),
    "H2O": (16.6352, 4033.12466, -37.59439),
}
# integral heat of solution of HCl gas to 32 wt% acid (4.30 mol water per mol HCl), kJ/kmol:
# the NBS tables (Wagman et al. 1982, J. Phys. Chem. Ref. Data 11 Suppl. 2, p. 2-47) as
# processes/benzyl-chloride-1 reads and interpolates them (its D-006, SRC-9), D-006
H_ABS_HCL = -61563.0
CP_ACID = 2.5  # kJ/(kg K) of 32 wt% hydrochloric acid, ASSUMED (as benzyl-chloride-1)
H2O_LIQ_DHF = -285830.0  # kJ/kmol, ATcT as chemicals 1.5.2 packages it
CONDENSABLE = ("ALC", "CP2", "CP1", "DCP", "D13", "D23", "H2O")

# --- design choices (ASSUMED, DESIGN.md D-005 to D-008) -----------------------------------
BOILUP_C101 = 0.3     # kmol of vapour per kmol of bottoms, the stripping of C-101
REFLUX_FACTOR = 1.3   # R = 1.3 Rmin in C-201 and C-202
COP_C101 = 1.5        # refrigeration at 228 K (C-101's condenser at 233 K) to cooling water
COP_D101 = 4.0        # chilled glycol at 273 K (the dryer's chiller at 278 K)
ETA_K101 = 0.75       # isentropic efficiency of the recycle compressor
ETA_DRIVE = 0.95      # its motor and gear
PUMP_EFFICIENCY = 0.5
PUMP_DP_KPA = 300.0
RHO_LIQ = 1000.0      # kg/m3 for the pump power (allyl chloride 0.94, the acid 1.16)
T_TOP_C202 = None     # computed: allyl chloride's bubble point at 130 kPa(a)
P_TOP_C202 = 130.0    # kPa(a)
P_BOT_C202 = 150.0
P_BOT_C201 = 320.0
P_BOT_C101 = 310.0
T_FEED_SATURATION = 308.15  # A101's top on the fresh water (S13's temperature)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, streams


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


def state(stream, key):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else None


def h_sens(c, comps, t):
    """Ideal-gas sensible enthalpy from 298.15 K, kJ/kmol."""
    a = comps[c]["ideal_gas"]["cp_R"] if c in comps and "ideal_gas" in comps[c] else CP_FIT[c]

    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(len(a)))

    return R * (integral(t) - integral(T0))


def cp_gas(c, comps, t):
    a = comps[c]["ideal_gas"]["cp_R"] if c in comps and "ideal_gas" in comps[c] else CP_FIT[c]
    return R * sum(a[i] * t**i for i in range(len(a)))


def dhf(c, comps):
    if c in DHF:
        return DHF[c]
    return comps[c]["ideal_gas"]["dHf_298"]


def h_gas(flows, t, comps):
    """kW, every component as ideal gas, formation basis."""
    return sum(n * (dhf(c, comps) + h_sens(c, comps, t)) for c, n in flows.items()) / 3600.0


def h_liq(flows, t, comps):
    """kW, the condensables as liquids (gas less heat of vaporization, constant cp from
    298.15 K), dissolved permanent gases as ideal gases."""
    total = 0.0
    for c, n in flows.items():
        if c in CONDENSABLE:
            hf = H2O_LIQ_DHF if c == "H2O" else dhf(c, comps) - comps[c]["heat_of_vaporization"]
            total += n * (hf + comps[c]["liquid_heat_capacity"] * (t - T0))
        else:
            total += n * (dhf(c, comps) + h_sens(c, comps, t))
    return total / 3600.0


def solve_t(func, target, lo, hi):
    """Temperature where func(t) == target (func increasing), bisection."""
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if func(mid) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def psat(c, t):
    a, b, cc = ANTOINE[c]
    return math.exp(a - b / (t + cc))


def bubble_t(flows, p):
    """Bubble point, Raoult's law, of the chlorides of a liquid (dissolved propylene and HCl
    left out, ASSUMED), kPa(a) -> K."""
    org = {c: n for c, n in flows.items() if c in ANTOINE and c not in ("C3H6", "H2O")}
    tot = sum(org.values())
    return solve_t(lambda t: sum(n / tot * psat(c, t) for c, n in org.items()), p, 200.0, 500.0)


def dew_sum(flows, p, t):
    """sum y_i P / Psat_i of the condensables (below 1: all vapour)."""
    tot = sum(flows.values())
    return sum(n / tot * p / psat(c, t) for c, n in flows.items() if c in ANTOINE and c != "C3H6")


def rmin_underwood(alpha, xf, xd):
    """Minimum reflux of a binary split of a saturated-liquid feed (Underwood)."""
    return (xd / xf - alpha * (1 - xd) / (1 - xf)) / (alpha - 1)


def main() -> None:
    flowsheet, comps, streams = load()
    f = {sid: kmol(s, comps) for sid, s in streams.items() if "composition" in s["state"]["design"]}
    out: dict[str, dict] = {}
    T = {sid: state(s, "temperature") for sid, s in streams.items()}

    # K-101: the recycle compressed from S17 to S18 (isentropic at the inlet's cp, ETA_K101)
    n17 = f["S17"]
    t17, p17, p18 = T["S17"], state(streams["S17"], "pressure"), state(streams["S18"], "pressure")
    cp17 = sum(n * cp_gas(c, comps, t17) for c, n in n17.items()) / sum(n17.values())
    k = cp17 / (cp17 - R)
    t18 = t17 * (1 + ((p18 / p17) ** ((k - 1) / k) - 1) / ETA_K101)
    p3 = (h_gas(n17, t18, comps) - h_gas(n17, t17, comps)) / ETA_DRIVE
    out["S18"] = {"temperature": round(t18, 2)}
    out["P3"] = {"duty": round(p3, 1)}

    # M101: the fresh propylene S1 and the recycle S18 mixed adiabatically (gases)
    h_mix = h_gas(f["S1"], T["S1"], comps) + h_gas(f["S18"], t18, comps)
    t3 = solve_t(lambda t: h_gas(f["S3"], t, comps), h_mix, 250.0, 500.0)
    out["S3"] = {"temperature": round(t3, 2)}

    # E-101: S3 heated to S4 by the effluent (Q1), E-102: S6 cooled to S7 by the same duty
    q1 = h_gas(f["S4"], T["S4"], comps) - h_gas(f["S3"], t3, comps)
    t7 = solve_t(lambda t: h_gas(f["S7"], t, comps), h_gas(f["S6"], T["S6"], comps) - q1, 300.0, 900.0)
    out["Q1"] = {"duty": round(q1, 1)}
    out["S7"] = {"temperature": round(t7, 2)}

    # E-103: the chlorine warmed from S2 to S5 on LP steam
    q2 = h_gas(f["S5"], T["S5"], comps) - h_gas(f["S2"], T["S2"], comps)
    out["Q2"] = {"duty": round(q2, 1)}

    # R-101: adiabatic. The outlet temperature its feeds give, against the patent's
    h_in = h_gas(f["S4"], T["S4"], comps) + h_gas(f["S5"], T["S5"], comps)
    t_ad = solve_t(lambda t: h_gas(f["S6"], t, comps), h_in, 400.0, 1200.0)
    gap = h_in - h_gas(f["S6"], T["S6"], comps)
    q_rx = (h_gas(f["S6"], T0, comps) - h_gas(f["S4"], T0, comps) - h_gas(f["S5"], T0, comps))
    print(f"R-101: heat of the reactions {-q_rx:.1f} kW; adiabatic outlet {t_ad:.1f} K "
          f"against {T['S6']} K given (US 6 011 186 A); unclosed heat at the given outlet {gap:.1f} kW")

    # E-104: S7 cooled to S8 (still a gas: check its dew point)
    q3 = h_gas(f["S7"], t7, comps) - h_gas(f["S8"], T["S8"], comps)
    out["Q3"] = {"duty": round(q3, 1)}
    ds8 = dew_sum(f["S8"], state(streams["S8"], "pressure"), T["S8"])
    t_dew8 = solve_t(lambda t: -dew_sum(f["S8"], state(streams["S8"], "pressure"), t), -1.0, 250.0, 400.0)
    print(f"S8: sum y P/Psat {ds8:.3f} at {T['S8']} K (below 1: vapour), dew point {t_dew8:.1f} K")

    # C-101: the bottoms at the chlorides' bubble point; the reboiler boils BOILUP_C101 kmol per
    # kmol of bottoms (stripping the propylene and HCl), the condenser closes the balance
    t10 = bubble_t(f["S10"], P_BOT_C101)
    out["S10"] = {"temperature": round(t10, 2)}
    org10 = {c: n for c, n in f["S10"].items() if c in CONDENSABLE}
    hvap10 = sum(n * comps[c]["heat_of_vaporization"] for c, n in org10.items()) / sum(org10.values())
    q4 = BOILUP_C101 * sum(f["S10"].values()) * hvap10 / 3600.0
    q_cond101 = q4 - (h_gas(f["S9"], T["S9"], comps) + h_liq(f["S10"], t10, comps)
                      - h_gas(f["S8"], T["S8"], comps))
    p1 = q_cond101 / COP_C101
    out["Q4"] = {"duty": round(q4, 1)}
    out["P1"] = {"duty": round(p1, 1)}
    out["Q5"] = {"duty": round(q_cond101 + p1, 1)}

    # A-101: HCl absorbed at H_ABS_HCL; the acid leaves at S12's temperature, the wet gas at S13's
    acid = f["S12"]
    m12 = state(streams["S12"], "flow")
    h_acid = (acid["HCL"] * (dhf("HCL", comps) + H_ABS_HCL) + acid["H2O"] * H2O_LIQ_DHF) / 3600.0
    h_acid += m12 * CP_ACID * (T["S12"] - T0) / 3600.0
    q6 = (h_gas(f["S9"], T["S9"], comps) + h_liq(f["S11"], T["S11"], comps)
          - h_acid - h_gas(f["S13"], T["S13"], comps))
    out["Q6"] = {"duty": round(q6, 1)}
    dry13 = sum(n for c, n in f["S13"].items() if c != "H2O")
    pw_sat = psat("H2O", T_FEED_SATURATION)
    n_w_sat = dry13 * pw_sat / (state(streams["S13"], "pressure") - pw_sat)
    share_gas = n_w_sat / (f["S11"]["H2O"] + f["S9"].get("H2O", 0.0))
    stated = 1.0 - a101_split(flowsheet)
    print(f"A101: water to the gas {f['S13'].get('H2O', 0):.3f} kmol/h (model), saturation "
          f"{n_w_sat:.3f} kmol/h; share {share_gas:.5f} against {stated:.5f} in the flowsheet")

    # D-101: S13 chilled to 278 K, the water condensed (the sieves take the rest), on glycol
    gas14 = f["S14"]
    q_chill = (h_gas(f["S13"], T["S13"], comps) - h_gas(gas14, T["S14"], comps)
               - h_liq(f["S15"], T["S15"], comps))
    p2 = q_chill / COP_D101
    out["P2"] = {"duty": round(p2, 1)}
    out["Q7"] = {"duty": round(q_chill + p2, 1)}

    # C-201: lights column, partial condenser at S19's temperature
    t20 = bubble_t(f["S20"], P_BOT_C201)
    out["S20"] = {"temperature": round(t20, 2)}
    # the key pair is 1-chloropropene (light key) against allyl chloride (heavy key); King's
    # form of Underwood's equation for a saturated-liquid feed:
    # Rmin = (xD,LK / xF,LK - alpha xD,HK / xF,HK) / (alpha - 1)
    alpha201 = psat("CP1", 340.0) / psat("ALC", 340.0)
    nf, nd = sum(f["S10"].values()), sum(f["S19"].values())
    xf, xd = f["S10"]["CP1"] / nf, f["S19"]["CP1"] / nd
    rmin = (xd / xf - alpha201 * (f["S19"]["ALC"] / nd) / (f["S10"]["ALC"] / nf)) / (alpha201 - 1)
    reflux = REFLUX_FACTOR * rmin
    d19 = sum(f["S19"].values())
    q9 = reflux * d19 * comps["ALC"]["heat_of_vaporization"] / 3600.0
    q8 = q9 + h_gas(f["S19"], T["S19"], comps) + h_liq(f["S20"], t20, comps) - h_liq(f["S10"], t10, comps)
    out["Q8"] = {"duty": round(q8, 1)}
    out["Q9"] = {"duty": round(q9, 1)}
    print(f"C-201: xF {xf:.4f}, xD {xd:.4f}, alpha {alpha201:.3f}, Rmin {rmin:.2f}, R {reflux:.2f}, "
          f"reboiler {q8:.1f} kW, condenser {q9:.1f} kW, bottoms {t20:.1f} K")

    # C-202: allyl chloride column, total condenser at the top's bubble point, product cooled
    t_top = bubble_t(f["S21"], P_TOP_C202)
    t22 = bubble_t(f["S22"], P_BOT_C202)
    out["S22"] = {"temperature": round(t22, 2)}
    alpha202 = psat("ALC", 345.0) / psat("D23", 345.0)
    lk = ("CP1", "ALC")
    xf = sum(n for c, n in f["S20"].items() if c in lk) / sum(f["S20"].values())
    xd = sum(n for c, n in f["S21"].items() if c in lk) / sum(f["S21"].values())
    rmin = rmin_underwood(alpha202, xf, xd)
    reflux = REFLUX_FACTOR * rmin
    d21 = f["S21"]
    vap = {c: n * (reflux + 1) for c, n in d21.items()}
    q11 = sum(n * comps[c]["heat_of_vaporization"] for c, n in vap.items()) / 3600.0
    q11 += h_liq(d21, t_top, comps) - h_liq(d21, T["S21"], comps)
    q10 = q11 + h_liq(d21, T["S21"], comps) + h_liq(f["S22"], t22, comps) - h_liq(f["S20"], t20, comps)
    out["Q10"] = {"duty": round(q10, 1)}
    out["Q11"] = {"duty": round(q11, 1)}
    print(f"C-202: xF {xf:.4f}, xD {xd:.5f}, alpha {alpha202:.2f}, Rmin {rmin:.3f}, R {reflux:.3f}, "
          f"top {t_top:.1f} K, bottoms {t22:.1f} K, reboiler {q10:.1f} kW, condenser and cooler {q11:.1f} kW")

    # P4: the liquid pumps (water, acid, crude, C-201 bottoms, product, heavies)
    m3h = sum(state(streams[s], "flow") for s in ("S10", "S11", "S12", "S20", "S21", "S22")) / RHO_LIQ
    p4 = m3h * PUMP_DP_KPA / 3600.0 / PUMP_EFFICIENCY
    out["P4"] = {"duty": round(p4, 1)}

    product = state(streams["S21"], "flow")
    print(f"temperatures: S3 {t3:.2f} K, S7 {t7:.2f} K, S10 {t10:.2f} K, S18 {t18:.2f} K, "
          f"S20 {t20:.2f} K, S22 {t22:.2f} K")
    for key in ("Q1", "Q2", "Q3", "Q4", "P1", "Q5", "Q6", "P2", "Q7", "P3", "Q8", "Q9", "Q10", "Q11", "P4"):
        print(f"{key:4s} {out[key]['duty']:9.1f} kW  {out[key]['duty'] / product:.4f} kWh/kg product")
    if abs(share_gas - stated) > 0.02 * share_gas:
        raise SystemExit(f"A101's water share to the gas {stated:.5f} differs from saturation "
                         f"{share_gas:.5f}: update the flowsheet (D-006)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def a101_split(flowsheet) -> float:
    step = next(s for s in flowsheet["steps"] if s["id"] == "A101")
    return step["recovery"]["outlets"]["acid"]["H2O"]


if __name__ == "__main__":
    main()
