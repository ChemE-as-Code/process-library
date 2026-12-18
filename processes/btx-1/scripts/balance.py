"""What core cannot calculate in the BTX extraction plant (DESIGN.md D-007).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
reformate splitter, the extractor, the raffinate wash, the solvent recovery column, the
regenerator and the benzene, toluene and xylenes columns as specified splits, the lean solvent
recycle (tear S12) and the sulfolane and water make-ups (design specifications). No step
reacts, so core writes no duty. This script reads the propagated streams and gives:

- the temperatures of the column products (S3, S22 to S25, S27, S28, S30, S31: bubble points
  at the column pressures) and of the joined C9+ aromatics (S33, adiabatic mixing);
- the reboiler and condenser duties of the reformate splitter C-101 (Q1 fired, Q2) and of the
  benzene, toluene and xylenes columns (Q6/Q7, Q9/Q10, Q12/Q13): reflux REFLUX_FACTOR times
  Underwood's minimum, the condenser from the vapour's heat of vaporization, the reboiler from
  the column's energy balance;
- the extraction section's heat (Q3), 526 Btu per lb of extract, the conventional scheme of
  US 5,176,821 (DESIGN.md SRC-3), and its heat rejected (Q4) from its energy balance;
- the clay treater feed heater E-301 (Q5), the rundown coolers (air coolers down to T_AIR_CW,
  Q16 to Q19, and cooling-water trims, Q8, Q11, Q14, Q15) and the pumps (P1);
- the fans (DESIGN.md D-014), from the air flow each needs: at C-101 the furnace's
  forced-draft (combustion-air) fan and the condenser's air-cooler fans (P2; the furnace's
  induced-draft fan is not counted, it is in the lca/lca.yaml cut-off other-power); in the
  fractionation the fans of the condensers (Q7, Q10, Q13) and of the rundown air coolers (Q16
  to Q19) (P3).

Phase equilibrium: Raoult's law with thermo's vapour pressures (thermo 0.6.1); the aromatics
and the lumped non-aromatics are taken as an ideal liquid (an estimate, DESIGN.md L-2), water
as immiscible (left out of the bubble points). Enthalpy basis: each component as a liquid at
298.15 K; a liquid's enthalpy is thermo's HeatCapacityLiquid integrated from 298.15 K, a
vapour adds the heat of vaporization at its temperature (EnthalpyVaporization). Heats of
mixing are left out.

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
CAS = {"BZ": "71-43-2", "TOL": "108-88-3", "XYL": "108-38-3", "C9A": "95-63-6",
       "NA": "142-82-5", "SULF": "126-33-0", "H2O": "7732-18-5"}
HC = ("BZ", "TOL", "XYL", "C9A", "NA")  # in the bubble points; water and sulfolane left out

# design choices (DESIGN.md D-004 to D-007), ASSUMED unless a source is named
REFLUX_FACTOR = 1.3  # reflux / Underwood minimum, a common design factor
COLUMNS = {  # top and bottom pressure (kPa(a)), light and heavy key, feed, distillate, bottoms
    "C101": {"top": 200.0, "bot": 230.0, "lk": "XYL", "hk": "C9A", "F": "S1", "D": "S2", "B": "S3"},
    "C401": {"top": 130.0, "bot": 160.0, "lk": "BZ", "hk": "TOL", "F": "S19", "D": "S22", "B": "S23"},
    "C402": {"top": 120.0, "bot": 150.0, "lk": "TOL", "hk": "XYL", "F": "S23", "D": "S27", "B": "S28"},
    "C403": {"top": 60.0, "bot": 80.0, "lk": "XYL", "hk": "C9A", "F": "S28", "D": "S30", "B": "S31"},
}
EXTRACTION_HEAT = 526.0 * 2.326  # kJ per kg of extract: 526 Btu/lb (US 5,176,821 Table I, prior art)
PUMP_EFF = 0.65  # pump and motor
DP = {  # pressure rises, kPa, of the pumped streams (flowsheet pressures; refluxes 300 kPa)
    "S1": 300.0,  # reformate into C-101
    "S2": 700.0,  # C-101's top (200) to the extractor bottom (900)
    "S12": 840.0,  # lean solvent from the recovery column bottom (60) to the extractor (900)
    "S10": 1462.0,  # extract from the 38 kPa(a) receiver to the clay treaters (1500)
    "S26": 270.0, "S29": 280.0, "S32": 340.0, "S34": 300.0,  # products to storage
}
REFLUX_DP = 300.0
# air coolers and fans (DESIGN.md D-014), ASSUMED unless a source is named
T_AIR_CW = 328.15  # K: heat above to air coolers, below to cooling water (as refinery-distillation-1 D-010)
AIR_T_IN = 298.15  # K: ambient air, the cooling water's supply temperature (D-007)
AIR_DT = 20.0  # K: air temperature rise across an air cooler (10 K below the coldest process outlet, 328 K)
FAN_DP = 150.0  # Pa: fan static pressure of an air cooler (bundle and plenum)
FAN_EFF = 0.65  # fan, drive and motor
FURNACE_EFF = 0.90  # C-101 furnace: absorbed duty per fuel LHV, with an air preheater
CH4_LHV = 802.3 / 16.043  # MJ/kg: methane, standing for natural gas (heat of combustion, gas water)
AIR_PER_CH4 = 2.0 / 0.2095 * 28.96 / 16.043  # kg of stoichiometric air per kg of methane
EXCESS_AIR = 0.15  # fraction of excess combustion air
FD_DP = 2500.0  # Pa: forced-draft fan, burners, air preheater and ducts (no induced-draft fan, D-014)
CP_AIR = 1.006  # kJ/(kg K)
RHO_AIR = 101325.0 * 28.96e-3 / (8.314 * AIR_T_IN)  # kg/m3, ideal gas at the fan inlet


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
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_liq(n: dict[str, float], t: float) -> float:
    """kW: a liquid stream above the liquids at 298.15 K."""
    return sum(v * chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t) for c, v in n.items()) / 3600.0


def h_vap_latent(n: dict[str, float], t: float) -> float:
    """kW: the heat of vaporization of a stream at t."""
    return sum(v * chem(c).EnthalpyVaporization(t) for c, v in n.items()) / 3600.0


def psat(c: str, t: float) -> float:
    return chem(c).VaporPressure(t)


def bubble(n: dict[str, float], p_kpa: float) -> float:
    """Bubble point (K) by Raoult's law over the hydrocarbons (water and sulfolane left out)."""
    from scipy.optimize import brentq

    ids = [c for c in HC if n.get(c, 0) > 0]
    total = sum(n[c] for c in ids)
    return brentq(lambda t: sum(n[c] / total * psat(c, t) for c in ids) / (p_kpa * 1000.0) - 1.0, 250.0, 600.0)


def underwood_rmin(col: dict, n: dict, t_mean: float) -> tuple[float, dict]:
    """Minimum reflux by Underwood for a saturated-liquid feed (q = 1); components below 0.5 mol%
    of the feed are left out (they do not move the root); volatilities relative to the heavy key
    at the column's mean temperature."""
    from scipy.optimize import brentq

    feed, dist = n[col["F"]], n[col["D"]]
    ids = [c for c in HC if c in feed]
    tf = sum(feed[c] for c in ids)
    ids = [c for c in ids if feed[c] / tf >= 0.005 or c in (col["lk"], col["hk"])]
    tf = sum(feed[c] for c in ids)
    alpha = {c: psat(c, t_mean) / psat(col["hk"], t_mean) for c in ids}
    z = {c: feed[c] / tf for c in ids}
    lo, hi = alpha[col["hk"]], alpha[col["lk"]]
    theta = brentq(lambda th: sum(alpha[c] * z[c] / (alpha[c] - th) for c in ids), lo + 1e-9, hi - 1e-9)
    dtot = sum(dist.get(c, 0.0) for c in ids)
    rmin = sum(alpha[c] * dist.get(c, 0.0) / dtot / (alpha[c] - theta) for c in ids) - 1.0
    return rmin, alpha


def rho(n: dict[str, float], comps: dict, t: float) -> float:
    """Liquid density, kg/m3: thermo's VolumeLiquid at t and 1 MPa, volumes additive (ASSUMED)."""
    kg = vol = 0.0
    for c, v in n.items():
        kg += v * comps[c]["molar_mass"]
        vol += v * 1000.0 * chem(c).VolumeLiquid(t, 1.0e6)
    return kg / vol


def main() -> None:
    from scipy.optimize import brentq

    fs, comps = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # bubble points of the column products
    t = {}
    for cid, col in COLUMNS.items():
        t[col["D"] + "_top"] = bubble(n[col["D"]], col["top"])
        t[col["B"]] = bubble(n[col["B"]], col["bot"])
    t3 = t["S3"]
    t22 = t["S22_top"]  # benzene distillate with its water at the receiver
    t23 = t["S23"]
    t27 = t["S27_top"]
    t28 = t["S28"]
    t30 = t["S30_top"]
    t31 = t["S31"]
    t2top = t["S2_top"]
    t33 = brentq(lambda x: h_liq(n["S33"], x) - h_liq(n["S3"], t3) - h_liq(n["S31"], t31), 280.0, 600.0)
    for sid, value in (("S3", t3), ("S22", t22), ("S23", t23), ("S24", t22), ("S25", t22), ("S27", t27),
                       ("S28", t28), ("S30", t30), ("S31", t31), ("S33", t33)):
        out[sid] = {"temperature": round(value, 2)}

    # columns: reflux REFLUX_FACTOR x Underwood's minimum, total condenser, reboiler by balance
    duty = {}
    report = []
    for cid, col in COLUMNS.items():
        t_top = t[col["D"] + "_top"]
        t_bot = t[col["B"]]
        rmin, alpha = underwood_rmin(col, n, 0.5 * (t_top + t_bot))
        r = REFLUX_FACTOR * rmin
        dist = {c: v for c, v in n[col["D"]].items() if c != "H2O"}
        q_cond = (r + 1.0) * h_vap_latent(dist, t_top)
        h_dist = h_liq(n[col["D"]], t_top)
        h_feed = h_liq(n[col["F"]], temp[col["F"]] if col["F"] != "S23" else t23)
        if col["F"] == "S28":
            h_feed = h_liq(n["S28"], t28)
        if cid == "C101":
            # the heart cut is also cooled from its bubble point to the extractor's S2
            q_cond += h_dist - h_liq(n["S2"], temp["S2"])
            h_dist = h_liq(n["S2"], temp["S2"])
        q_reb = q_cond + h_dist + h_liq(n[col["B"]], t_bot) - h_feed
        duty[cid] = (q_reb, q_cond, r)
        report.append(f"{cid}: top {t_top:.1f} K at {col['top']} kPa(a), bottom {t_bot:.1f} K at {col['bot']}; "
                      f"alpha LK/HK {alpha[col['lk']]:.3f}; Rmin {rmin:.3f}, R {r:.3f}; reboiler {q_reb:.0f} kW, "
                      f"condenser {q_cond:.0f} kW")

    # extraction section: heat per kg of extract (SRC-3), heat rejected by its energy balance
    q3 = EXTRACTION_HEAT * mass["S10"] / 3600.0

    # pumps
    def pump(sid: str, tt: float, dp: float, flow: float | None = None) -> float:
        m = mass[sid] if flow is None else flow
        return m / 3600.0 / rho(n[sid], comps, tt) * dp / PUMP_EFF

    p_ext = pump("S2", temp["S2"], DP["S2"]) + pump("S12", temp["S11"], DP["S12"]) + pump("S10", temp["S10"], DP["S10"])
    p_rest = pump("S1", temp["S1"], DP["S1"]) + sum(pump(s, temp[s], DP[s]) for s in ("S26", "S29", "S32", "S34"))
    for cid, col in COLUMNS.items():
        dsid = col["D"]
        p_rest += pump(dsid, t[dsid + "_top"], REFLUX_DP, duty[cid][2] * mass[dsid])
    p1 = p_ext + p_rest
    h_ext_in = h_liq(n["S2"], temp["S2"]) + h_liq(n["S20"], temp["S20"]) + h_liq(n["S21"], temp["S21"])
    h_ext_out = h_liq(n["S7"], temp["S7"]) + h_liq(n["S10"], temp["S10"]) + h_liq(n["S16"], temp["S16"])
    q4 = q3 + p_ext + h_ext_in - h_ext_out

    q5 = h_liq(n["S10"], temp["S18"]) - h_liq(n["S10"], temp["S10"])

    # rundown coolers: an air cooler down to T_AIR_CW, a cooling-water trim below (D-014)
    def rundown(hot: str, t_hot: float, cold: str) -> tuple[float, float]:
        t_split = max(T_AIR_CW, temp[cold])
        air = h_liq(n[hot], t_hot) - h_liq(n[hot], t_split) if t_hot > t_split else 0.0
        return air, h_liq(n[hot], min(t_hot, t_split)) - h_liq(n[cold], temp[cold])

    q16, q8 = rundown("S25", t22, "S26")
    q17, q11 = rundown("S27", t27, "S29")
    q18, q14 = rundown("S30", t30, "S32")
    q19, q15 = rundown("S33", t33, "S34")

    # fans (D-014): air-cooler fans from the air flow each duty needs; the furnace's
    # combustion-air fan from the fuel the C-101 furnace burns
    def fan(q_kw: float) -> float:
        return q_kw / (CP_AIR * AIR_DT) / RHO_AIR * FAN_DP / FAN_EFF / 1000.0

    q_air_frc = duty["C401"][1] + duty["C402"][1] + duty["C403"][1] + q16 + q17 + q18 + q19
    q_air = duty["C101"][1] + q_air_frc
    fuel_kg_s = duty["C101"][0] / FURNACE_EFF / 1000.0 / CH4_LHV
    p_fd = fuel_kg_s * AIR_PER_CH4 * (1.0 + EXCESS_AIR) / RHO_AIR * FD_DP / FAN_EFF / 1000.0
    p2 = p_fd + fan(duty["C101"][1])  # C-101: furnace combustion-air fan and condenser fans
    p3 = fan(q_air_frc)  # fractionation: condenser and rundown air-cooler fans

    values = {
        "Q1": duty["C101"][0], "Q2": duty["C101"][1], "Q3": q3, "Q4": q4, "Q5": q5,
        "Q6": duty["C401"][0], "Q7": duty["C401"][1], "Q8": q8,
        "Q9": duty["C402"][0], "Q10": duty["C402"][1], "Q11": q11,
        "Q12": duty["C403"][0], "Q13": duty["C403"][1], "Q14": q14, "Q15": q15,
        "Q16": q16, "Q17": q17, "Q18": q18, "Q19": q19, "P1": p1, "P2": p2, "P3": p3,
    }
    for key, value in values.items():
        out[key] = {"duty": round(float(value), 1)}

    for key, value in out.items():
        print(key, value)
    for line in report:
        print(line)
    btx = mass["S26"] + mass["S29"] + mass["S32"]
    steam = q3 + q5 + duty["C401"][0] + duty["C402"][0] + duty["C403"][0]
    cw = q4 + q8 + q11 + q14 + q15
    per_t = lambda kw: kw / btx * 1000.0  # noqa: E731
    print(f"benzene + toluene + xylenes {btx:.1f} kg/h; per t of them: fired heat (C-101) {per_t(duty['C101'][0]):.1f} kWh, "
          f"MP steam {per_t(steam):.1f} kWh (extraction {per_t(q3):.1f}, E-301 {per_t(q5):.1f}, "
          f"C-401 {per_t(duty['C401'][0]):.1f}, C-402 {per_t(duty['C402'][0]):.1f}, C-403 {per_t(duty['C403'][0]):.1f}), "
          f"electricity {per_t(p1 + p2 + p3):.2f} kWh (pumps {per_t(p1):.2f}, of them extraction {per_t(p_ext):.2f}; "
          f"furnace fan {per_t(p_fd):.2f}; air-cooler fans {per_t(p2 + p3 - p_fd):.2f}), "
          f"heat to air {per_t(q_air):.1f} kWh, cooling water {per_t(cw):.1f} kWh")
    print(f"air-cooler fans {(p2 + p3 - p_fd) / q_air * 1000.0:.2f} kW per MW rejected; "
          f"furnace fuel {fuel_kg_s * 3600:.0f} kg/h as methane, combustion-air fan {p_fd:.1f} kW")

    # cross-check, not a flowsheet value: the plant's energy closure (no reaction)
    h_feeds = h_liq(n["S1"], temp["S1"]) + h_liq(n["S20"], temp["S20"]) + h_liq(n["S21"], temp["S21"])
    h_products = sum(h_liq(n[s], temp[s]) for s in ("S7", "S16", "S26", "S29", "S32", "S34")) + h_liq(n["S24"], t22)
    e_in = duty["C101"][0] + steam + p1 + h_feeds
    e_out = cw + q_air + h_products
    print(f"energy closure: in {e_in:.1f} kW, out {e_out:.1f} kW, difference {(e_in - e_out) / e_in * 100:.3f} %")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
