"""What core cannot calculate in the propylene glycol plant (DESIGN.md D-004, D-005, D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
propylene oxide feed and the make-up water (design specifications), the hydrator R101 (a
conversion step given by its selectivities), the component separators EV201, C201, C301, C302
and C303, the bleed splitter and the water recycle (tear S3). This script reads the propagated
streams and gives what core has no model for:

- the glycol split of R101: a consecutive-reaction model (PO + H2O -> PG, PO + PG -> DPG,
  PO + DPG -> TPG, PO + TPG -> heavier) with one relative rate r (a glycol's rate constant over
  water's, per mole), integrated to complete conversion. r = 1.76 reproduces EP 2 108 639 A1
  Comparative Example 1 (MPG/DPG 10.7 by weight at 16.1 mol water per mol PO, 250 degC); the
  script prints the selectivities at the flowsheet's water ratio (a cross-check of R101's
  `selectivity:`, not a balance output) and the split against the water ratio (D-004);
- the temperatures: the reactor feed (adiabatic mixing), the adiabatic outlet of R101, the
  evaporator effects and their condensate, the column products (bubble points at the column
  pressures), the recycle water (adiabatic mixing);
- the duties: the feed heater E-101, the evaporator EV-201 on a sourced steam economy, the
  reboilers and condensers of C-201, C-301, C-302 and C-303, the product coolers and the drives.

Phase equilibrium: modified UNIFAC (Dortmund) activity coefficients with thermo's vapour
pressures, ideal vapour (thermo 0.6.1; DPG as 1,1'-oxydi-2-propanol, CAS 110-98-5; an estimate,
DESIGN.md SRC-9, L-2). Enthalpy basis: each component as a liquid at 298.15 K, its liquid heat
capacity integrated (thermo's HeatCapacityLiquid); a vapour adds its heat of vaporization at its
temperature (thermo's EnthalpyVaporization). Heats of mixing are left out.

Evaporator (D-005, D-008): four effects, forward feed, from 700 to 40 kPa(a). Its steam is the
water evaporated over the steam economy ECONOMY (kg of water per kg of steam, a mass ratio), times
the MP steam's latent heat at its supply pressure, less the heat the reactor effluent brings above
the first effect's boiling point (it flashes there and works like steam in the first effect). ECONOMY = 3.2: four effects at 0.8 kg
per kg each, from the EU Food, Drink and Milk BREF (2019), section 2.3.2.2.4: a single-stage
evaporator takes 1.2 to 1.4 t of steam per t of water (1/1.25 = 0.8 per effect), and one unit of
steam in a multiple-effect plant removes three to six units of water. The cooling water closes
the evaporator's energy balance.

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
CAS = {"PO": "75-56-9", "H2O": "7732-18-5", "PG": "57-55-6", "DPG": "110-98-5", "TPG": "24800-44-0"}

# design choices (DESIGN.md D-004 to D-008), ASSUMED unless a source is named
R_REL = 1.76  # relative rate glycol/water per mole, fitted to EP 2 108 639 A1 Comp. Ex. 1 (D-004)
EV_P_KPA = (700.0, 330.0, 150.0, 40.0)  # four effects, forward feed (D-005)
ECONOMY = 3.2  # kg water per kg steam: 4 effects x 0.8 (FDM BREF 2019, 2.3.2.2.4; D-005)
ECONOMY_RANGE = (3.0, 6.0)  # FDM BREF: one unit of steam removes three to six units of water
STEAM_K = 471.44  # MP steam 1500 kPa(a), saturation
COLUMNS = {  # id: feed, top, bottom, top kPa(a), bottom kPa(a), reflux ratio (ASSUMED)
    "C201": ("S9", "S10", "S11", 20.0, 25.0, 0.5),
    "C301": ("S11", "S14", "S15", 10.0, 14.0, 1.0),
    "C302": ("S15", "S17", "S18", 3.0, 5.0, 1.0),
    "C303": ("S18", "S20", "S21", 1.0, 3.0, 1.0),
}
PRODUCT_K = 313.15
PUMP_EFF = 0.65
VACUUM_KW = 25.0  # per vacuum system (EV-201's last effect, C-201, C-301, C-302, C-303), ASSUMED


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps, reactions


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


def h_comp(c: str, t: float) -> float:
    """kJ/kmol of a liquid above the liquid at 298.15 K."""
    return chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t)


def h_liq(n: dict[str, float], t: float) -> float:
    """kW: a liquid stream."""
    return sum(v * h_comp(c, t) for c, v in n.items()) / 3600.0


def latent(n: dict[str, float], t: float) -> float:
    """kW: the heat of vaporization of the stream n at t."""
    return sum(v * chem(c).EnthalpyVaporization(t) for c, v in n.items()) / 3600.0


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def bubble(n: dict[str, float], p_kpa: float) -> float:
    """Bubble point (K) of a liquid: modified UNIFAC (Dortmund), ideal vapour (SRC-9)."""
    from scipy.optimize import brentq

    ids = [c for c in CAS if n.get(c, 0) > 1e-9]
    total = sum(n[c] for c in ids)
    xs = [n[c] / total for c in ids]

    def f(t: float) -> float:
        g = gammas(ids, xs, t)
        return sum(x * gi * chem(c).VaporPressure(t) for x, gi, c in zip(xs, g, ids)) / (p_kpa * 1000.0) - 1.0

    return brentq(f, 250.0, 650.0)


def tsat_water(p_kpa: float) -> float:
    from scipy.optimize import brentq

    return brentq(lambda t: chem("H2O").VaporPressure(t) - p_kpa * 1000.0, 280.0, 600.0)


def mix_t(parts: list[tuple[dict[str, float], float]], n_out: dict[str, float]) -> float:
    from scipy.optimize import brentq

    h_in = sum(h_liq(n, t) for n, t in parts)
    return brentq(lambda t: h_liq(n_out, t) - h_in, 250.0, 600.0)


def rho(n: dict[str, float], comps: dict, t: float) -> float:
    """Liquid density, kg/m3: thermo's VolumeLiquid at t and 1 MPa, volumes additive (ASSUMED)."""
    kg = vol = 0.0
    for c, v in n.items():
        kg += v * comps[c]["molar_mass"]
        vol += v * 1000.0 * chem(c).VolumeLiquid(t, 1.0e6)
    return kg / vol


def glycol_split(ratio: float, r: float = R_REL) -> list[float]:
    """kmol of PG, DPG, TPG and heavier (tetra+) per kmol of PO converted, complete conversion:
    the consecutive ring openings with one relative rate r per mole (D-004)."""
    from scipy.integrate import solve_ivp

    def f(_t, y):
        w, po, g1, g2, g3, _g4 = y
        rw, r1, r2, r3 = w * po, r * g1 * po, r * g2 * po, r * g3 * po
        return [-rw, -(rw + r1 + r2 + r3), rw - r1, r1 - r2, r2 - r3, r3]

    def end(_t, y):
        return y[1] - 1e-10

    end.terminal = True
    sol = solve_ivp(f, [0, 1e5], [ratio, 1.0, 0, 0, 0, 0], events=end, method="LSODA", rtol=1e-10, atol=1e-13)
    return list(sol.y[2:, -1])


def main() -> None:
    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    given_t = {sid: s["state"]["design"].get("temperature", {}).get("value") for sid, s in streams.items()}
    pres = {sid: s["state"]["design"]["pressure"]["value"] for sid, s in streams.items()}
    mw = {c: comps[c]["molar_mass"] for c in comps}
    out: dict[str, dict] = {}

    # --- R101's split (cross-check of the flowsheet's selectivity:) and its dependence on the ratio
    ratio = n["S4"]["H2O"] / n["S4"]["PO"]
    g = glycol_split(ratio)
    sel = {"PG": g[0], "DPG": g[1], "TPG": g[2] + 4.0 / 3.0 * g[3]}
    r101 = next(st for st in fs["steps"] if st["id"] == "R101")["selectivity"]["products"]
    print(f"R101 at {ratio:.3f} mol water per mol PO, r = {R_REL}: model " +
          ", ".join(f"{k} {v:.6f}" for k, v in sel.items()) + "; flowsheet " +
          ", ".join(f"{k} {v}" for k, v in r101.items()))
    print("split against the water ratio (r = 1.76; complete conversion; TPG with the heavier lumped):")
    print("  mol/mol | MPG mol/mol PO | MPG wt% of glycols | DPG wt% | TPG+ wt% | MPG/DPG wt | kg PO per kg MPG | kg water to evaporate per kg MPG")
    for rr in (5.0, 10.0, 12.0, 15.0, 16.1, 20.0, 25.0):
        q = glycol_split(rr)
        w = [q[0] * mw["PG"], q[1] * mw["DPG"], (q[2] + 4.0 / 3.0 * q[3]) * mw["TPG"]]
        water_left = (rr - sum(q)) * mw["H2O"]
        print(f"  {rr:7.1f} | {q[0]:.4f} | {100 * w[0] / sum(w):.2f} | {100 * w[1] / sum(w):.2f} | {100 * w[2] / sum(w):.3f}"
              f" | {w[0] / w[1]:.2f} | {mw['PO'] / w[0]:.4f} | {water_left / w[0]:.3f}")

    # --- feed, heater, adiabatic reactor
    t6 = given_t["S6"]
    # the recycle water's temperature (tear S3) needs the evaporator's condensate and C-201's
    # distillate: solved below, then the feed mixing
    # evaporator effects: liquid after each effect, equal evaporation per effect (ASSUMED)
    n7 = n["S7"]
    evap = {c: n7.get(c, 0.0) - n["S9"].get(c, 0.0) for c in n7}  # kmol/h into the condensate
    t_eff, t_sat = [], []
    liquid = dict(n7)
    for i, p in enumerate(EV_P_KPA):
        liquid = {c: n7[c] - evap.get(c, 0.0) * (i + 1) / len(EV_P_KPA) for c in n7}
        t_eff.append(bubble(liquid, p))
        t_sat.append(tsat_water(p))
    t8 = sum(t_sat) / len(t_sat)  # condensates collected at the mean condensing temperature (ASSUMED)
    t9 = t_eff[-1]
    # columns: product temperatures at their bubble points
    tb = {}
    for cid, (feed, top, bot, ptop, pbot, _rr) in COLUMNS.items():
        tb[top] = bubble(n[top], ptop)
        tb[bot] = bubble(n[bot], pbot)
    t10, t11 = tb["S10"], tb["S11"]
    t12 = mix_t([(n["S8"], t8), (n["S10"], t10)], n["S12"])
    t3 = t12
    t4 = mix_t([(n["S1"], given_t["S1"]), (n["S2"], given_t["S2"]), (n["S3"], t3)], n["S4"])
    v4 = mass["S4"] / 3600.0 / rho(n["S4"], comps, t4)  # m3/s
    p_feed = v4 * (pres["S5"] - pres["S4"]) / PUMP_EFF  # kW
    t5 = t4  # the pump's heat (about 50 kW) left out, ASSUMED
    q_e101 = h_liq(n["S6"], t6) - h_liq(n["S5"], t5)
    rx = {r["id"]: r for r in reactions["reactions"]}
    po_in = n["S6"]["PO"]
    tpg = r101["TPG"] * po_in
    dpg = r101["DPG"] * po_in
    xi = {"HYD3": tpg, "HYD2": dpg + tpg, "HYD1": r101["PG"] * po_in + dpg + tpg}
    released = sum(-rx[k]["heat_of_reaction"]["value"] * v for k, v in xi.items()) / 3600.0
    from scipy.optimize import brentq

    h6 = h_liq(n["S6"], t6)
    t7 = brentq(lambda t: h_liq(n["S7"], t) - h6 - released, 350.0, 600.0)
    # the same on materials.yaml's constant heat capacities (core's liquid basis), a cross-check
    cp_const = sum(n["S7"][c] * comps[c]["liquid_heat_capacity"] for c in n["S7"]) / 3600.0
    cp_in = sum(n["S6"][c] * comps[c]["liquid_heat_capacity"] for c in n["S6"]) / 3600.0
    t7_const = T0 + (cp_in * (t6 - T0) + released) / cp_const

    # --- evaporator
    e_water = evap["H2O"] * mw["H2O"]  # kg/h
    lam = chem("H2O").EnthalpyVaporization(STEAM_K) / mw["H2O"]  # kJ/kg: the MP steam's, condensing
    q_flash = h_liq(n7, t7) - h_liq(n7, t_eff[0])
    q_ev = e_water / ECONOMY * lam / 3600.0 - q_flash  # steam (kg/h) = water / economy
    q_ev_range = [e_water / e * lam / 3600.0 - q_flash for e in ECONOMY_RANGE]
    q_ev_cw = q_ev + h_liq(n7, t7) - h_liq(n["S8"], t8) - h_liq(n["S9"], t9)

    # --- columns
    duty = {}
    for cid, (feed, top, bot, ptop, pbot, rr) in COLUMNS.items():
        t_feed = t9 if feed == "S9" else tb[feed]
        q_cond = (rr + 1.0) * latent(n[top], tb[top])
        q_reb = q_cond + h_liq(n[top], tb[top]) + h_liq(n[bot], tb[bot]) - h_liq(n[feed], t_feed)
        duty[cid] = (q_reb, q_cond)
    q_e301 = h_liq(n["S14"], tb["S14"]) - h_liq(n["S16"], PRODUCT_K)
    q_e302 = h_liq(n["S17"], tb["S17"]) - h_liq(n["S19"], PRODUCT_K)
    q_e303 = h_liq(n["S20"], tb["S20"]) - h_liq(n["S22"], PRODUCT_K)

    # --- drives: the feed pump, the product, residue and bleed pumps and the refluxes (one kW
    # figure, P1), the vacuum systems (P2)
    def pump(sid: str, t: float, dp: float, factor: float = 1.0) -> float:
        return factor * mass[sid] / 3600.0 / rho(n[sid], comps, t) * dp / PUMP_EFF

    p1 = (p_feed + pump("S16", PRODUCT_K, 300.0) + pump("S19", PRODUCT_K, 300.0) + pump("S22", PRODUCT_K, 300.0)
          + pump("S21", tb["S21"], 300.0) + pump("S13", t12, 200.0) + pump("S8", t8, 300.0)
          + sum(pump(top, tb[top], 200.0, rr) for _c, (_f, top, _b, _pt, _pb, rr) in COLUMNS.items()))
    p2 = VACUUM_KW * 5

    temps = {"S3": t3, "S4": t4, "S5": t5, "S7": t7, "S8": t8, "S9": t9, "S12": t12, "S13": t12}
    temps.update(tb)
    for sid in sorted(temps, key=lambda s: int(s[1:])):
        out[sid] = {"temperature": round(temps[sid], 2)}
    energy = {"Q1": q_e101, "Q2": q_ev, "Q3": q_ev_cw, "Q4": duty["C201"][0], "Q5": duty["C201"][1],
              "Q6": duty["C301"][0], "Q7": duty["C301"][1], "Q8": q_e301, "Q9": duty["C302"][0],
              "Q10": duty["C302"][1], "Q11": q_e302, "Q12": duty["C303"][0], "Q13": duty["C303"][1],
              "Q14": q_e303, "P1": p1, "P2": p2}
    for key, value in energy.items():
        out[key] = {"duty": round(float(value), 1)}
    for key, value in out.items():
        print(key, value)

    product = mass["S16"]
    steam = q_e101 + q_ev + sum(d[0] for d in duty.values())
    cooling = q_ev_cw + sum(d[1] for d in duty.values()) + q_e301 + q_e302 + q_e303
    print(f"R101: {released:.1f} kW released, outlet {t7:.2f} K (on materials.yaml's constant heat capacities {t7_const:.2f} K)")
    print("evaporator effects: boiling " + ", ".join(f"{t:.1f}" for t in t_eff) + " K; condensing "
          + ", ".join(f"{t:.1f}" for t in t_sat) + " K; temperature differences "
          + ", ".join(f"{a - b:.1f}" for a, b in zip([STEAM_K] + t_sat[:-1], t_eff)) + " K")
    print(f"evaporator: {e_water:.0f} kg/h water ({e_water / product:.3f} kg per kg MPG), latent {lam:.1f} kJ/kg, "
          f"flash credit {q_flash:.1f} kW, steam {q_ev:.1f} kW at economy {ECONOMY}; at economy "
          f"{ECONOMY_RANGE[0]}: {q_ev_range[0]:.1f} kW, at {ECONOMY_RANGE[1]}: {q_ev_range[1]:.1f} kW")
    print(f"per kg MPG: MP steam {steam / product:.4f} kWh ({steam / product * 3.6:.3f} GJ/t): E-101 {q_e101 / product:.4f}, "
          f"EV-201 {q_ev / product:.4f}, " + ", ".join(f"{c} {d[0] / product:.4f}" for c, d in duty.items())
          + f"; cooling water {cooling / product:.4f} kWh; power {(p1 + p2) / product:.5f} kWh")
    print("steam per kg MPG at the economy range: " + ", ".join(
        f"{e}: {(steam - q_ev + q) / product * 3.6:.3f} GJ/t" for e, q in zip(ECONOMY_RANGE, q_ev_range)))

    # energy closure of the plant (a cross-check): feeds and products on the same basis
    h_feeds = sum(h_liq(n[s], given_t[s]) for s in ("S1", "S2"))
    h_products = (h_liq(n["S16"], PRODUCT_K) + h_liq(n["S19"], PRODUCT_K) + h_liq(n["S22"], PRODUCT_K)
                  + h_liq(n["S21"], tb["S21"]) + h_liq(n["S13"], t12))
    e_in = steam + released + h_feeds
    e_out = cooling + h_products
    print(f"energy closure (without the drives): in {e_in:.1f} kW, out {e_out:.1f} kW, difference {(e_in - e_out) / e_in * 100:.3f} %")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
