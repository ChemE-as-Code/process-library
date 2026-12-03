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
- the clay treater feed heater E-301 (Q5), the rundown coolers (Q8, Q11, Q14, Q15) and the
  pumps (P1).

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
    q8 = h_liq(n["S25"], t22) - h_liq(n["S26"], temp["S26"])
    q11 = h_liq(n["S27"], t27) - h_liq(n["S29"], temp["S29"])
    q14 = h_liq(n["S30"], t30) - h_liq(n["S32"], temp["S32"])
    q15 = h_liq(n["S33"], t33) - h_liq(n["S34"], temp["S34"])

    values = {
        "Q1": duty["C101"][0], "Q2": duty["C101"][1], "Q3": q3, "Q4": q4, "Q5": q5,
        "Q6": duty["C401"][0], "Q7": duty["C401"][1], "Q8": q8,
        "Q9": duty["C402"][0], "Q10": duty["C402"][1], "Q11": q11,
        "Q12": duty["C403"][0], "Q13": duty["C403"][1], "Q14": q14, "Q15": q15, "P1": p1,
    }
    for key, value in values.items():
        out[key] = {"duty": round(float(value), 1)}

    for key, value in out.items():
        print(key, value)
    for line in report:
        print(line)
    btx = mass["S26"] + mass["S29"] + mass["S32"]
    steam = q3 + q5 + duty["C401"][0] + duty["C402"][0] + duty["C403"][0]
    cooling = q4 + duty["C101"][1] + duty["C401"][1] + duty["C402"][1] + duty["C403"][1] + q8 + q11 + q14 + q15
    print(f"benzene + toluene + xylenes {btx:.1f} kg/h; per t of them: fired heat (C-101) {duty['C101'][0] / btx * 1000:.1f} kWh, "
          f"MP steam {steam / btx * 1000:.1f} kWh (extraction {q3 / btx * 1000:.1f}, E-301 {q5 / btx * 1000:.1f}, "
          f"C-401 {duty['C401'][0] / btx * 1000:.1f}, C-402 {duty['C402'][0] / btx * 1000:.1f}, C-403 {duty['C403'][0] / btx * 1000:.1f}), "
          f"power {p1 / btx * 1000:.2f} kWh (extraction {p_ext / btx * 1000:.2f}), cooling water {cooling / btx * 1000:.1f} kWh")

    # cross-check, not a flowsheet value: the plant's energy closure (no reaction)
    h_feeds = h_liq(n["S1"], temp["S1"]) + h_liq(n["S20"], temp["S20"]) + h_liq(n["S21"], temp["S21"])
    h_products = sum(h_liq(n[s], temp[s]) for s in ("S7", "S16", "S26", "S29", "S32", "S34")) + h_liq(n["S24"], t22)
    e_in = duty["C101"][0] + steam + p1 + h_feeds
    e_out = cooling + h_products
    print(f"energy closure: in {e_in:.1f} kW, out {e_out:.1f} kW, difference {(e_in - e_out) / e_in * 100:.3f} %")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
