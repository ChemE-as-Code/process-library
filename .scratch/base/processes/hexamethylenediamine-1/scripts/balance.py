"""What core cannot calculate in the hexamethylenediamine plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the hydrogen circulation and the purge), the
conversion reactor R101 with its selectivities, the component separators, the splitter and the
recycle (tear S10), and writes R101's duty Q1 from the heats of reaction of
process/reactions.yaml (liquid basis) with the streams' sensible heats (core ADR 0059). This
script reads the streams propagate wrote and gives what core has no model for:

- the temperatures core does not derive (DESIGN.md L-4): the recycle gas S10 at the
  circulator's discharge, the reactor's gas feed S5 (fresh hydrogen and recycle mixed) and the
  aqueous effluent S24 (M201 adiabatic);
- the circulator's power P1, the pumps and vacuum systems P2, and the duties of the three
  columns (reboilers Q2, Q4, Q6, condensers Q3, Q5, Q7) and of the product cooler Q8, from
  ASSUMED reflux ratios on a shortcut basis (DESIGN.md L-1): the minimum reflux of each key
  pair by Underwood's relation for a saturated-liquid feed, the relative volatility from the
  two normal boiling points by Clausius-Clapeyron at one heat of vaporization, the condenser
  the (R + 1) moles of distillate condensed, the reboiler closing the column's balance.

Enthalpy basis: liquids from 298.15 K at the constant heat capacities of process/materials.yaml
(liquid_heat_capacity), the gases as ideal gases (cp_R of process/materials.yaml); heats of
vaporization at the column tops as listed below. No property package of core covers these
amines, adiponitrile and caustic water (DESIGN.md L-2).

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

# Heats of vaporization, kJ/kmol, at the column tops (DESIGN.md SRC-6): water at 342 K from
# IAPWS-95 (thermo 0.6.1, HEOS_FIT); HMDA at 398 K and hexamethyleneimine at 343 K from thermo
# 0.6.1's MORGAN_KOBAYASHI estimate; 1,2-diaminocyclohexane taken as HMDA's (ASSUMED: thermo's
# estimate rests on a reduced-pressure boiling point); dissolved ammonia's heat of desorption
# about 30 kJ/mol (ASSUMED).
HVAP = {"H2O": 42070.0, "HMDA": 57000.0, "DCH": 57000.0, "HMI": 39600.0, "NH3": 30000.0}
# Dissolved ammonia's liquid heat capacity, kJ/(kmol K): liquid ammonia's about 80 (ASSUMED);
# ammonia has only ideal-gas data in process/materials.yaml.
CP_NH3_LIQ = 80.0

# Design choices (DESIGN.md D-007, D-008), ASSUMED
ETA_CIRCULATOR = 0.70        # isentropic efficiency of K-101
ETA_DRIVE = 0.95             # motor and coupling
R_C201 = 0.5                 # reflux ratio of the dewatering column (water from the amines: easy)
R_FACTOR = 1.2               # reflux = 1.2 x minimum for the lights and the HMDA columns
# kJ/kmol, for the relative volatilities from the normal boiling points: the Clausius-Clapeyron
# slope of thermo 0.6.1's LANDOLT vapour pressure of HMDA (the curve the flowsheet's bubble points
# use) between 10 kPa (398.15 K) and 101.325 kPa (472.59 K), 48.67 kJ/mol; the relative
# volatilities stay ASSUMED (DESIGN.md D-007). HVAP["HMDA"] above is the latent heat at the
# columns' 398 K top, which the condensers take; the curve's mean slope over 398-473 K is the
# value for the volatility near the normal boiling points (MORGAN_KOBAYASHI gives 50.3 kJ/mol at
# 470 K, close to it).
HVAP_ALPHA = 48670.0
T_TOP = {"C201": 342.25, "C202": 390.0}   # K: water at 30 kPa(a) (IAPWS-95); C-202's top, ASSUMED
ADN_DENSITY = 951.0          # kg/m3 at 298 K (Wikipedia, Adiponitrile: 0.951 g/mL)
DP_ADN_PUMP = 2600.0         # kPa, storage to the reactor
ETA_PUMP = 0.6
VACUUM_AND_COLUMN_PUMPS_KW = 120.0   # three vacuum systems and the column pumps, ASSUMED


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


def h_ig(comp, t):
    """Ideal-gas sensible enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]

    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(len(a)))

    return R * (integral(t) - integral(T0))


def cp_liq(comps, c):
    return CP_NH3_LIQ if c == "NH3" else comps[c]["liquid_heat_capacity"]


def h_liq(flows, t, comps):
    """kW of a liquid stream (dissolved ammonia at its liquid heat capacity)."""
    return sum(n * cp_liq(comps, c) * (t - T0) for c, n in flows.items()) / 3600.0


def h_gas(flows, t, comps):
    return sum(n * h_ig(comps[c], t) for c, n in flows.items()) / 3600.0


def state(stream, key):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else None


def solve_t(fun, target, lo=250.0, hi=700.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fun(mid) > target:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def alpha(tb_light, tb_heavy):
    """Relative volatility from two normal boiling points (Clausius-Clapeyron, one heat of
    vaporization): ln(alpha) = dHvap / R (1/Tb_light - 1/Tb_heavy), the same at every
    pressure in this approximation."""
    return math.exp(HVAP_ALPHA / R * (1 / tb_light - 1 / tb_heavy))


def rmin(feed, dist, lk, hk, a):
    """Underwood's minimum reflux for a saturated-liquid feed, on the key pair."""
    f_tot, d_tot = sum(feed.values()), sum(dist.values())
    xf_l, xf_h = feed[lk] / f_tot, feed[hk] / f_tot
    xd_l, xd_h = dist.get(lk, 0.0) / d_tot, dist.get(hk, 0.0) / d_tot
    return (xd_l / xf_l - a * xd_h / xf_h) / (a - 1.0)


def main() -> None:
    fs, comps, streams = load()
    out: dict[str, dict] = {}
    f = {sid: kmol(s, comps) for sid, s in streams.items()}
    t = {sid: state(s, "temperature") for sid, s in streams.items()}

    # K-101: the recycle gas S9 compressed isentropically to S10's pressure, ideal gas
    t9 = t["S9"]
    n9 = sum(f["S9"].values())
    cp9 = sum(n * (h_ig(comps[c], t9 + 1) - h_ig(comps[c], t9)) for c, n in f["S9"].items()) / n9
    ratio = state(streams["S10"], "pressure") / state(streams["S9"], "pressure")
    t10s = t9 * ratio ** (R / cp9)
    w = (h_gas(f["S9"], t10s, comps) - h_gas(f["S9"], t9, comps)) / ETA_CIRCULATOR
    t10 = solve_t(lambda x: h_gas(f["S9"], x, comps), h_gas(f["S9"], t9, comps) + w)
    out["S10"] = {"temperature": round(t10, 2)}
    out["P1"] = {"duty": round(w / ETA_DRIVE, 1)}

    # M101: the fresh hydrogen S2 into the recycle gas S10
    h_in = h_gas(f["S2"], t["S2"], comps) + h_gas(f["S10"], t10, comps)
    t5 = solve_t(lambda x: h_gas(f["S5"], x, comps), h_in)
    out["S5"] = {"temperature": round(t5, 2)}

    # C-201, dewatering: distillate S17 (water, ammonia, half of the imine) boiled up at
    # (R + 1), condensed at the top and subcooled to S17's temperature (Q3); the reboiler (Q2)
    # closes the balance with the feed S16 and the bottoms S18
    d = f["S17"]
    v = {c: n * (R_C201 + 1) for c, n in d.items()}
    q3 = (sum(n * HVAP[c] for c, n in v.items()) / 3600.0
          + h_liq(v, T_TOP["C201"], comps) - h_liq(v, t["S17"], comps))
    q2 = q3 + h_liq(f["S17"], t["S17"], comps) + h_liq(f["S18"], t["S18"], comps) \
        - h_liq(f["S16"], t["S16"], comps)
    out["Q2"], out["Q3"] = {"duty": round(q2, 1)}, {"duty": round(q3, 1)}

    # C-202, lights: key pair DCH / HMDA
    a_dch = alpha(comps["DCH"]["normal_boiling_point"], comps["HMDA"]["normal_boiling_point"])
    r202 = R_FACTOR * rmin(f["S18"], f["S19"], "DCH", "HMDA", a_dch)
    v = {c: n * (r202 + 1) for c, n in f["S19"].items()}
    q5 = (sum(n * HVAP.get(c, HVAP["HMDA"]) for c, n in v.items()) / 3600.0
          + h_liq(v, T_TOP["C202"], comps) - h_liq(v, t["S19"], comps))
    q4 = q5 + h_liq(f["S19"], t["S19"], comps) + h_liq(f["S20"], t["S20"], comps) \
        - h_liq(f["S18"], t["S18"], comps)
    out["Q4"], out["Q5"] = {"duty": round(q4, 1)}, {"duty": round(q5, 1)}

    # C-203, HMDA: key pair HMDA / ACN; the distillate condensed at its bubble point
    a_acn = alpha(comps["HMDA"]["normal_boiling_point"], comps["ACN"]["normal_boiling_point"])
    r203 = R_FACTOR * rmin(f["S20"], f["S21"], "HMDA", "ACN", a_acn)
    v = {c: n * (r203 + 1) for c, n in f["S21"].items()}
    q7 = sum(n * HVAP.get(c, HVAP["HMDA"]) for c, n in v.items()) / 3600.0
    q6 = q7 + h_liq(f["S21"], t["S21"], comps) + h_liq(f["S23"], t["S23"], comps) \
        - h_liq(f["S20"], t["S20"], comps)
    out["Q6"], out["Q7"] = {"duty": round(q6, 1)}, {"duty": round(q7, 1)}

    # E-201: the distillate S21 cooled to storage S22
    q8 = h_liq(f["S21"], t["S21"], comps) - h_liq(f["S22"], t["S22"], comps)
    out["Q8"] = {"duty": round(q8, 1)}

    # M201: the alkaline phase S15 and C-201's overhead S17, adiabatic
    h24 = h_liq(f["S15"], t["S15"], comps) + h_liq(f["S17"], t["S17"], comps)
    t24 = solve_t(lambda x: h_liq(f["S24"], x, comps), h24)
    out["S24"] = {"temperature": round(t24, 2)}

    # P2: the adiponitrile feed pump and the ASSUMED vacuum systems and column pumps
    adn_m3s = streams["S1"]["state"]["design"]["flow"]["value"] / ADN_DENSITY / 3600.0
    p_adn = adn_m3s * DP_ADN_PUMP / ETA_PUMP / ETA_DRIVE
    out["P2"] = {"duty": round(p_adn + VACUUM_AND_COLUMN_PUMPS_KW, 1)}

    energy = {s["id"]: s for s in fs["streams"] if s.get("kind") == "energy"}
    q1 = energy["Q1"]["state"]["design"]["duty"]["value"]
    product = streams["S22"]["state"]["design"]["flow"]["value"]
    print(f"alpha DCH/HMDA {a_dch:.3f}, R202 {r202:.1f}; alpha HMDA/ACN {a_acn:.3f}, R203 {r203:.3f}")
    print(f"ADN pump {p_adn:.1f} kW; R-101 Q1 (propagate) {q1} kW")
    steam = q2 + q4 + q6
    cw = q1 + q3 + q5 + q7 + q8
    power = out["P1"]["duty"] + out["P2"]["duty"]
    print(f"per kg HMDA: MP steam {steam / product:.4f} kWh, cooling water {cw / product:.4f} kWh, "
          f"power {power / product:.5f} kWh")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
