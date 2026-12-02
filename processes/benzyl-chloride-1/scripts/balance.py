"""What core cannot calculate in the benzyl chloride plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for 30 kt/a of benzyl chloride, the crude's 45 wt% benzyl chloride
and 32 wt% hydrochloric acid), the photochlorinator R101 (the chlorine converted with the
selectivities of CN 107473931 A), the component separators and the toluene recycle (tear S10),
and writes R101's duty Q1 from the heats of reaction, the streams' sensible heat and the lamps'
power P1 (core ADR 0059). This script reads the streams propagate wrote and gives what core has
no model for (DESIGN.md L-1 to L-4):

- the lamps' power P1, scaled on the chlorine from US 3 816 287 A (D-005);
- the temperature of the mixed toluene S3 (M101, adiabatic; L-4);
- the vent condenser's brine duty Q2 and a check of V101's toluene split (D-005);
- the absorber's cooling Q3 from an ASSUMED integral heat of solution of HCl (D-006);
- the columns' reboilers and condensers Q4 to Q7 from the minimum reflux (Underwood, binary
  key pair, constant relative volatility from thermo 0.6.1's vapour pressures) times 1.3, and
  the energy balance of each column on liquid enthalpies (D-007);
- the vacuum and liquid pumps P2.

Enthalpy basis: liquids from 298.15 K at the constant heat capacities of process/materials.yaml;
gases as ideal gases with its cp_R polynomials. No property package of core covers these
mixtures (DESIGN.md L-2).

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

# --- data (DESIGN.md SRC-1, SRC-4, SRC-6) ---------------------------------------------------
# lamp power per chlorine converted: US 3 816 287 A (SRC-4), section 1 of its cascade, five
# 2000 W mercury immersion lamps for 129 m3/h of chlorine, the volume taken at 273.15 K and
# 101.325 kPa (22.414 m3/kmol), ASSUMED
LAMP_KWH_PER_KMOL_CL2 = 5 * 2.0 / (129.0 / 22.414)
# toluene's vapour pressure, Pa: the DIPPR equation 101 of Perry's 8th ed. table 2-8 as
# chemicals 1.5.2 packages it (178-592 K); thermo 0.6.1 gives the same within 1 % at 258-363 K
TOL_PSAT = (76.945, -6729.8, -8.179, 5.3017e-06, 2.0)
# integral heat of solution of HCl gas to 32 wt% acid (4.3 mol water per mol HCl), kJ/kmol:
# ASSUMED -62000, 83 % of the heat at infinite dilution (-74.85 kJ/mol from the CODATA
# formation enthalpies of HCl(aq) -167.16 and HCl(g) -92.31 kJ/mol); the integral heat falls in
# magnitude as the acid gets stronger. To be replaced by a sourced value (D-006).
H_ABS_HCL = -62000.0
CP_ACID = 2.5  # kJ/(kg K) of 32 wt% hydrochloric acid, ASSUMED (D-006)
# relative volatilities from thermo 0.6.1's vapour pressures (Raoult's law, D-007):
# toluene/benzyl chloride 15.1 at C-201's top (330 K) and 8.1 at its bottom (390 K), the
# geometric mean 11.1; benzyl chloride/benzal chloride 2.34 over 330-390 K
ALPHA_C201 = math.sqrt(15.15 * 8.11)
ALPHA_C202 = 2.34
REFLUX_FACTOR = 1.3  # R = 1.3 Rmin, ASSUMED (D-007)
T_TOP_C202 = 361.99  # K, benzyl chloride's bubble point at 5 kPa(a) (thermo 0.6.1, D-007)
T_REFLUX = 308.15  # K, the gas leaving R-101's reflux condensers on cooling water (D-005)
VACUUM_PUMPS_KW = 2 * 15.0  # one for each column, ASSUMED (D-008)
PUMP_EFFICIENCY = 0.5  # liquid pumps, wire to water, ASSUMED
PUMP_DP_KPA = 300.0  # every pumped liquid lifted to 300 kPa(a) from its source, ASSUMED
RHO_LIQ = 1000.0  # kg/m3 for the pump power, ASSUMED (toluene 0.87, benzyl chloride 1.10)

CONDENSABLE = ("TOL", "BNCL", "BZCL2", "BTC", "H2O")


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


def h_liquid(flows, t, comps):
    """kW of a liquid stream from 298.15 K (permanent gases in it as ideal gases)."""
    total = 0.0
    for c, n in flows.items():
        cp = comps[c].get("liquid_heat_capacity")
        total += n * (cp * (t - T0) if c in CONDENSABLE else h_ig(comps[c], t))
    return total / 3600.0


def h_gas(flows, t, comps):
    """kW of a gas of permanent gases (no condensable in it), from 298.15 K."""
    return sum(n * h_ig(comps[c], t) for c, n in flows.items()) / 3600.0


def state(stream, key):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else None


def tol_psat(t):
    c1, c2, c3, c4, c5 = TOL_PSAT
    return math.exp(c1 + c2 / t + c3 * math.log(t) + c4 * t**c5) / 1000.0  # kPa


def rmin_underwood(alpha, xf, xd):
    """Minimum reflux of a binary split of a saturated-liquid feed (Underwood)."""
    return (xd / xf - alpha * (1 - xd) / (1 - xf)) / (alpha - 1)


def column(name, feed, top, bottom, light, alpha, t_top, t_dist, comps, streams):
    """Reboiler and condenser of a column: Rmin for the light key against the rest, R = 1.3
    Rmin, the vapour (R + 1) D condensed at its bubble point and the distillate cooled to
    t_dist; the reboiler closes the column's energy balance on liquid enthalpies."""
    f, d, b = (kmol(streams[s], comps) for s in (feed, top, bottom))
    xf = sum(n for c, n in f.items() if c in light) / sum(f.values())
    xd = sum(n for c, n in d.items() if c in light) / sum(d.values())
    rmin = rmin_underwood(alpha, xf, xd)
    reflux = REFLUX_FACTOR * rmin
    v = {c: n * (reflux + 1) for c, n in d.items()}
    q_cond = sum(n * comps[c]["heat_of_vaporization"] for c, n in v.items()) / 3600.0
    q_cond += h_liquid(d, t_top, comps) - h_liquid(d, t_dist, comps)
    q_reb = (q_cond + h_liquid(d, t_dist, comps) + h_liquid(b, state(streams[bottom], "temperature"), comps)
             - h_liquid(f, state(streams[feed], "temperature"), comps))
    print(f"{name}: xF {xf:.4f}, xD {xd:.5f}, alpha {alpha:.2f}, Rmin {rmin:.3f}, R {reflux:.3f}, "
          f"boil-up {sum(v.values()):.1f} kmol/h, reboiler {q_reb:.1f} kW, condenser {q_cond:.1f} kW")
    return q_reb, q_cond


def main() -> None:
    comps, streams, energy = load()
    out: dict[str, dict] = {}

    # P1: the lamps of R-101 on the chlorine fed (all of it converted, D-004)
    cl2 = kmol(streams["S2"], comps)["CL2"]
    p1 = LAMP_KWH_PER_KMOL_CL2 * cl2
    out["P1"] = {"duty": round(p1, 1)}

    # S3: M101 mixes the fresh toluene S1 and the recycle S10 adiabatically (liquids)
    h_in = sum(h_liquid(kmol(streams[s], comps), state(streams[s], "temperature"), comps)
               for s in ("S1", "S10"))
    f3 = kmol(streams["S3"], comps)
    cp3 = sum(n * comps[c]["liquid_heat_capacity"] for c, n in f3.items()) / 3600.0
    t3 = T0 + h_in / cp3
    out["S3"] = {"temperature": round(t3, 2)}

    # V101: the gas leaves R-101's reflux condensers saturated with toluene at T_REFLUX, the
    # brine condenser cools it to S5's temperature and condenses toluene down to saturation
    # there; the condensate returns to the crude
    gas5 = kmol(streams["S5"], comps)
    inert = {c: n for c, n in gas5.items() if c not in CONDENSABLE}
    n_inert = sum(inert.values())
    p5, t5 = state(streams["S5"], "pressure"), state(streams["S5"], "temperature")
    def tol_sat(t):
        return n_inert * tol_psat(t) / (p5 - tol_psat(t))
    n_tol_hot, n_tol_cold = tol_sat(T_REFLUX), tol_sat(t5)
    share = n_tol_cold / kmol(streams["S4"], comps)["TOL"]
    hvap_tol = comps["TOL"]["heat_of_vaporization"]
    q2 = (h_gas(inert, T_REFLUX, comps) - h_gas(inert, t5, comps)
          + (n_tol_hot - n_tol_cold) * hvap_tol / 3600.0
          + n_tol_hot * comps["TOL"]["liquid_heat_capacity"] * (T_REFLUX - t5) / 3600.0)
    out["Q2"] = {"duty": round(q2, 1)}
    print(f"V101: toluene in S5 {gas5.get('TOL', 0):.4f} kmol/h (model), saturation at {t5} K "
          f"{n_tol_cold:.4f} kmol/h, share of R101's toluene {share:.6f}")

    # A101: HCl absorbed at H_ABS_HCL into the water; the acid leaves at S8's temperature, the
    # tail gas at S9's; the rest goes to cooling water
    acid = streams["S8"]
    n_abs = kmol(acid, comps)["HCL"]
    h_acid = state(acid, "flow") * CP_ACID * (state(acid, "temperature") - T0) / 3600.0
    vent = kmol(streams["S9"], comps)
    vent_gas = {c: n for c, n in vent.items() if c not in CONDENSABLE}
    vent_tol = vent.get("TOL", 0.0)
    h_vent = h_gas(vent_gas, state(streams["S9"], "temperature"), comps)
    h_vent += vent_tol * (hvap_tol + h_ig(comps["TOL"], state(streams["S9"], "temperature"))) / 3600.0
    h_gas5 = h_gas(inert, t5, comps) + gas5.get("TOL", 0.0) * (hvap_tol + h_ig(comps["TOL"], t5)) / 3600.0
    h_water = h_liquid(kmol(streams["S7"], comps), state(streams["S7"], "temperature"), comps)
    q3 = -n_abs * H_ABS_HCL / 3600.0 + h_gas5 + h_water - h_acid - h_vent
    out["Q3"] = {"duty": round(q3, 1)}

    # C-201 and C-202 (D-007)
    q4, q5 = column("C-201", "S6", "S10", "S11", ("TOL",), ALPHA_C201,
                    state(streams["S10"], "temperature"), state(streams["S10"], "temperature"),
                    comps, streams)
    q6, q7 = column("C-202", "S11", "S12", "S13", ("TOL", "BNCL"), ALPHA_C202,
                    T_TOP_C202, state(streams["S12"], "temperature"), comps, streams)
    out["Q4"] = {"duty": round(q4, 1)}
    out["Q5"] = {"duty": round(q5, 1)}
    out["Q6"] = {"duty": round(q6, 1)}
    out["Q7"] = {"duty": round(q7, 1)}

    # P2: the vacuum pumps and the liquid pumps (feed, crude, recycle, product, heavies, water)
    m3h = sum(state(streams[s], "flow") for s in ("S1", "S6", "S7", "S10", "S12", "S13")) / RHO_LIQ
    p2 = VACUUM_PUMPS_KW + m3h * PUMP_DP_KPA / 3600.0 / PUMP_EFFICIENCY
    out["P2"] = {"duty": round(p2, 1)}

    q1 = energy["Q1"]["state"]["design"]["duty"]["value"]
    print(f"R-101 Q1 (propagate) {q1} kW; lamps P1 {p1:.1f} kW; mixed toluene S3 {t3:.2f} K")
    product = state(streams["S12"], "flow")
    for k in ("P1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "P2"):
        print(f"{k} {out[k]['duty']:8.1f} kW  {out[k]['duty'] / product:.4f} kWh/kg product")
    if abs(share - streams_split(streams)) > 0.01 * share:
        raise SystemExit(f"V101's toluene split {streams_split(streams)} differs from saturation {share:.6f}: update the flowsheet (D-005)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def streams_split(streams) -> float:
    """V101's toluene share to the gas as the flowsheet states it."""
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    step = next(s for s in flowsheet["steps"] if s["id"] == "V101")
    return step["recovery"]["outlets"]["gas"]["TOL"]


if __name__ == "__main__":
    main()
