"""What core cannot calculate in the isophorone plant (DESIGN.md D-004 to D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
fresh acetone and the KOH (design specifications), the conversion steps R101, R102
and R201, the component separators C101, V201, C301, C302, C401 and F401, and the two recycles
(tears S3 and S11). This script reads the propagated streams and gives what core has no model
for:

- the temperatures: the reactor feed (adiabatic mixing), the adiabatic inlet of R-101 for its
  outlet of 493.15 K, the column products (bubble points at the column pressures; C-401's
  vapour at its dew point), the hydrolysis feed and product (two-phase at their bubble points),
  the flash;
- the duties: the feed heater E-101, the reboilers and condensers of C-101, C-301 and C-302,
  the reboiler of C-401 (whose vapour heats the hydrolysis R-201, adiabatic), the coolers
  E-201, E-301, E-401 and E-402, and the drives;
- cross-checks (printed, not balance outputs): R-101's bubble pressure against its 5.0 MPa(a),
  the adiabatic flash fraction of F-401 against the patent's 25 %, the approach of each
  reboiler to its steam, the plant's energy closure, and per-kg figures.

Phase equilibrium: modified UNIFAC (Dortmund) activity coefficients with thermo's vapour
pressures, ideal vapour (thermo 0.6.1). One liquid phase is assumed in the bubble-point
calculation even where isophorone and water split into two (an estimate, DESIGN.md L-2). KOH is
left out of the phase equilibrium (non-volatile, its boiling-point rise neglected). HC takes the
properties of 2-(1-cyclohexenyl)cyclohexanone (materials.yaml header). Enthalpy basis: each
component as a liquid at 298.15 K, its liquid heat capacity integrated (thermo's
HeatCapacityLiquid); a vapour adds its heat of vaporization at its temperature (thermo's
EnthalpyVaporization). Heats of mixing are left out. Heats of reaction: process/reactions.yaml.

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
CAS = {"ACE": "67-64-1", "H2O": "7732-18-5", "MO": "141-79-7", "IP": "78-59-1", "HC": "1502-22-3"}
VOLATILE = list(CAS)

# design choices (DESIGN.md D-004 to D-009), ASSUMED unless a source is named
T_R101_OUT = 493.15  # DE 1 095 818 comparative test II, 220 degC (D-004)
# share of the mesityl oxide R102 converts that goes to higher condensates (2 MO -> C12H18O +
# H2O) instead of isophorone: 0 in the flowsheet (ASSUMED, D-004); the sensitivity below prints
# what other shares would do to the acetone per kg of isophorone (a cross-check, not a balance
# output)
MO_TO_HEAVIES = (0.0, 0.1, 0.2, 0.5, 1.0)
HYDROLYSIS = 0.20  # R201's conversion of the higher condensates (process/reactions.yaml HYDR)
COLUMNS = {  # id: feed, top, bottom, head kPa(a), bottom kPa(a), reflux ratio (molar, ASSUMED)
    "C101": ("S7", "S8", "S9", 150.0, 180.0, 1.0),
    "C301": ("S15", "S17", "S18", 110.0, 130.0, 1.0),
    "C302": ("S18", "S19", "S21", 10.0, 15.0, 0.5),
}
C401_P = (3700.0, 3750.0)  # head, bottom kPa(a) (D-006)
FLASH_KPA = 300.0  # F-401 (D-006)
PRODUCT_K = 313.15
PUMP_EFF = 0.65
VACUUM_KW = 25.0  # C-302's vacuum system, ASSUMED (D-009)
STEAM = {"MPS": 471.44, "HPS": 548.7}  # saturation of 1500 and 6000 kPa(a) (thermo 0.6.1, IAPWS)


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

        _CHEM[c] = Chemical("1310-58-3" if c == "KOH" else CAS[c])
    return _CHEM[c]


def cp_int(c: str, t: float) -> float:
    """kJ/kmol of a liquid component above the liquid at 298.15 K."""
    if c == "KOH":  # dissolved hydroxide: materials.yaml's constant (WEBBOOK_SHOMATE, ASSUMED)
        return 83.1 * (t - T0)
    return chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t)


def h_liq(n: dict[str, float], t: float) -> float:
    """kW: a liquid stream."""
    return sum(v * cp_int(c, t) for c, v in n.items()) / 3600.0


def latent(n: dict[str, float], t: float) -> float:
    """kW: the heat of vaporization of the volatile part of n at t."""
    return sum(v * chem(c).EnthalpyVaporization(t) for c, v in n.items() if c in CAS) / 3600.0


def h_vap(n: dict[str, float], t: float) -> float:
    return h_liq(n, t) + latent(n, t)


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def _liquid(n: dict[str, float]):
    ids = [c for c in VOLATILE if n.get(c, 0) > 1e-9]
    total = sum(n[c] for c in ids)
    return ids, [n[c] / total for c in ids]


def bubble_p(n: dict[str, float], t: float) -> float:
    """Bubble pressure (kPa(a)) of a liquid at t."""
    ids, xs = _liquid(n)
    g = gammas(ids, xs, t)
    return sum(x * gi * chem(c).VaporPressure(t) for x, gi, c in zip(xs, g, ids)) / 1000.0


def bubble(n: dict[str, float], p_kpa: float) -> float:
    """Bubble point (K) of a liquid: modified UNIFAC (Dortmund), ideal vapour."""
    from scipy.optimize import brentq

    return brentq(lambda t: bubble_p(n, t) / p_kpa - 1.0, 250.0, 700.0)


def dew(n: dict[str, float], p_kpa: float) -> float:
    """Dew point (K) of a vapour, ideal liquid (an estimate for a water-rich vapour)."""
    from scipy.optimize import brentq

    ids, ys = _liquid(n)
    return brentq(lambda t: sum(y * p_kpa * 1000.0 / chem(c).VaporPressure(t) for y, c in zip(ys, ids)) - 1.0,
                  250.0, 700.0)


def tsat_water(p_kpa: float) -> float:
    from scipy.optimize import brentq

    return brentq(lambda t: chem("H2O").VaporPressure(t) - p_kpa * 1000.0, 280.0, 640.0)


def solve_t(f, lo: float = 250.0, hi: float = 700.0) -> float:
    from scipy.optimize import brentq

    return brentq(f, lo, hi)


def rho(n: dict[str, float], comps: dict, t: float) -> float:
    """Liquid density, kg/m3: thermo's VolumeLiquid at t and 1 MPa, volumes additive (ASSUMED);
    KOH's volume left out."""
    kg = vol = 0.0
    for c, v in n.items():
        kg += v * comps[c]["molar_mass"]
        if c in CAS:
            vol += v * 1000.0 * chem(c).VolumeLiquid(t, 1.0e6)
    return kg / vol


def main() -> None:
    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    given_t = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    pres = {sid: s["state"]["design"]["pressure"]["value"] for sid, s in streams.items()}
    rx = {r["id"]: r for r in reactions["reactions"]}
    steps = {st["id"]: st for st in fs["steps"]}
    dh = {k: r["heat_of_reaction"]["value"] / 1000.0 for k, r in rx.items()}  # kJ/mol = MJ/kmol... kJ/kmol below
    temps: dict[str, float] = {}

    # --- column temperatures (bubble points at the column pressures)
    for cid, (feed, top, bot, ptop, pbot, _rr) in COLUMNS.items():
        temps[top] = bubble(n[top], ptop)
        temps[bot] = bubble(n[bot], pbot)
    temps["S10"] = temps["S9"]
    temps["S11"] = dew(n["S11"], C401_P[0])
    temps["S22"] = bubble(n["S22"], C401_P[1])
    t_flash = tsat_water(FLASH_KPA)
    temps["S23"] = temps["S25"] = t_flash

    # --- reactor feed: adiabatic mixing of the fresh feeds and the three recycles (all liquid)
    parts = [("S1", given_t["S1"]), ("S2", given_t["S2"]), ("S8", temps["S8"]), ("S17", temps["S17"]),
             ("S24", given_t["S24"])]
    h_in = sum(h_liq(n[s], t) for s, t in parts)
    temps["S3"] = solve_t(lambda t: h_liq(n["S3"], t) - h_in)
    temps["S4"] = temps["S3"]  # the pump's heat left out (D-009)

    # --- R-101 adiabatic: extents of the conversion steps, the inlet for an outlet of 493.15 K
    conv = steps["R101"]["conversion"]
    ace_in = n["S5"]["ACE"]
    xi = {"IPF": conv["IPF"] * ace_in / 3.0, "MOF": conv["MOF"] * ace_in / 2.0, "HCF": conv["HCF"] * ace_in / 4.0,
          "MOIP": steps["R102"]["conversion"]["MOIP"] * n["S6"]["MO"]}
    released = sum(-dh[k] * 1000.0 * v for k, v in xi.items()) / 3600.0  # kW
    h7 = h_liq(n["S7"], T_R101_OUT)
    temps["S5"] = solve_t(lambda t: h_liq(n["S5"], t) + released - h7)
    temps["S6"] = temps["S7"] = T_R101_OUT
    p_bub_r101 = bubble_p(n["S7"], T_R101_OUT)
    t_bub_r101 = bubble(n["S7"], pres["S7"])  # the effluent's bubble point at the reactor pressure
    q_e101 = h_liq(n["S5"], temps["S5"]) - h_liq(n["S4"], temps["S4"])

    # --- hydrolysis: S10 (liquid) and S11 (vapour) mixed at 3.6 MPa(a); R-201 adiabatic. The
    # vapour brings more heat than the liquid needs: the mixture boils at the hydrolysis pressure,
    # so S12 and S13 are two-phase at their bubble points and E-201 condenses and cools the rest
    # (D-006, D-009)
    h12 = h_liq(n["S10"], temps["S10"]) + h_vap(n["S11"], temps["S11"])
    temps["S12"] = bubble(n["S12"], pres["S12"])
    vf12 = (h12 - h_liq(n["S12"], temps["S12"])) / latent(n["S12"], temps["S12"])
    xi_h = steps["R201"]["conversion"]["HYDR"] * n["S12"]["HC"]
    q_hyd_rx = dh["HYDR"] * 1000.0 * xi_h / 3600.0  # kW, endothermic
    h13 = h12 - q_hyd_rx
    temps["S13"] = bubble(n["S13"], pres["S13"])
    vf13 = (h13 - h_liq(n["S13"], temps["S13"])) / latent(n["S13"], temps["S13"])
    q_e201 = h13 - h_liq(n["S14"], given_t["S14"])

    # --- columns C-101, C-301, C-302
    duty = {}
    feed_t = {"S7": T_R101_OUT, "S15": given_t["S15"], "S18": temps["S18"]}
    for cid, (feed, top, bot, ptop, pbot, rr) in COLUMNS.items():
        q_cond = (rr + 1.0) * latent(n[top], temps[top])
        q_reb = q_cond + h_liq(n[top], temps[top]) + h_liq(n[bot], temps[bot]) - h_liq(n[feed], feed_t[feed])
        duty[cid] = (q_reb, q_cond)
    # C-101's distillate and C-301's distillate leave at their bubble points, C-301's and
    # C-302's subcooling of the products is in E-301 only
    q_e301 = h_liq(n["S19"], temps["S19"]) - h_liq(n["S20"], PRODUCT_K)

    # --- C-401: reboiler only (its vapour is the hydrolysis's water and heat), the flash F-401
    q_c401 = h_vap(n["S11"], temps["S11"]) + h_liq(n["S22"], temps["S22"]) - h_liq(n["S16"], given_t["S16"])
    lam_f = chem("H2O").EnthalpyVaporization(t_flash)
    f_adiab = (h_liq({"H2O": n["S22"]["H2O"]}, temps["S22"]) - h_liq({"H2O": n["S22"]["H2O"]}, t_flash)) * 3600.0 \
        / (n["S22"]["H2O"] * lam_f)
    q_flash = h_liq(n["S22"], temps["S22"]) - h_vap(n["S23"], t_flash) - h_liq(n["S25"], t_flash)  # kW left over
    q_e401 = h_vap(n["S23"], t_flash) - h_liq(n["S24"], given_t["S24"])
    q_e402 = h_liq(n["S25"], t_flash) - h_liq(n["S26"], given_t["S26"])

    # --- drives
    def pump(sid: str, t: float, dp: float, factor: float = 1.0) -> float:
        return factor * mass[sid] / 3600.0 / rho(n[sid], comps, t) * dp / PUMP_EFF

    p3 = pump("S9", temps["S9"], pres["S10"] - pres["S9"])
    p1 = (pump("S3", temps["S3"], pres["S4"] - pres["S3"])
          + pump("S16", given_t["S16"], 300.0) + pump("S8", temps["S8"], 200.0) + pump("S17", temps["S17"], 250.0)
          + pump("S20", PRODUCT_K, 300.0) + pump("S21", temps["S21"], 300.0)
          + sum(pump(top, temps[top], 200.0, rr) for _c, (_f, top, _b, _pt, _pb, rr) in COLUMNS.items()))
    p2 = VACUUM_KW

    out: dict[str, dict] = {}
    for sid in ("S3", "S4", "S5", "S8", "S9", "S10", "S11", "S12", "S13", "S17", "S18", "S19", "S21", "S22", "S23", "S25"):
        out[sid] = {"temperature": round(temps[sid], 2)}
    energy = {"Q1": q_e101, "Q2": duty["C101"][0], "Q3": duty["C101"][1], "Q4": q_e201,
              "Q5": duty["C301"][0], "Q6": duty["C301"][1], "Q7": duty["C302"][0], "Q8": duty["C302"][1],
              "Q9": q_e301, "Q10": q_c401, "Q11": q_e401, "Q12": q_e402, "P1": p1, "P2": p2, "P3": p3}
    for key, value in energy.items():
        out[key] = {"duty": round(float(value), 1)}
    for key, value in out.items():
        print(key, value)

    product = mass["S20"]
    mps = q_e101 + duty["C101"][0]
    hps = duty["C301"][0] + duty["C302"][0] + q_c401
    cooling = duty["C101"][1] + duty["C301"][1] + duty["C302"][1] + q_e201 + q_e301 + q_e401 + q_e402
    print(f"R-101: {released:.1f} kW released (IPF {xi['IPF']:.2f}, MOF {xi['MOF']:.2f}, HCF {xi['HCF']:.2f}, "
          f"MOIP {xi['MOIP']:.2f} kmol/h), inlet {temps['S5']:.2f} K, adiabatic rise {T_R101_OUT - temps['S5']:.1f} K")
    print(f"R-101 bubble pressure at {T_R101_OUT} K: {p_bub_r101:.0f} kPa(a) against {pres['S7']} kPa(a); "
          f"bubble point at {pres['S7']} kPa(a): {t_bub_r101:.1f} K, {t_bub_r101 - T_R101_OUT:.1f} K above the outlet; "
          f"acetone's critical temperature {chem('ACE').Tc:.1f} K, {chem('ACE').Tc - T_R101_OUT:.1f} K above the outlet")
    # sensitivity: a share f of the mesityl oxide R102 converts goes to higher condensates instead
    # of isophorone (D-004). Per kmol so diverted: one isophorone and one acetone (MOIP's) less
    # are made and used; half a kmol of C12H18O more is formed, of which HYDROLYSIS is split back
    # into 4 acetone each; the product is scaled back to 40 kt/a by the fresh acetone.
    xi_moip = xi["MOIP"]
    ip_kmol = n["S20"]["IP"]
    ace_kmol = n["S1"]["ACE"]
    base = ace_kmol / ip_kmol
    print("sensitivity, share of the recycled mesityl oxide lost to higher condensates (flowsheet 0): "
          "kg acetone per kg isophorone")
    for f in MO_TO_HEAVIES:
        d = f * xi_moip
        ace = ace_kmol - d - HYDROLYSIS * 4.0 * d / 2.0
        ip = ip_kmol - d
        r = ace / ip
        print(f"  {f:.1f}: {r * comps['ACE']['molar_mass'] / comps['IP']['molar_mass']:.4f} kg/kg "
              f"({100 * (r / base - 1):+.2f} %), isophorone from recycled mesityl oxide "
              f"{100 * (xi_moip - d) / ip:.1f} % of the product")
    print(f"R-201: feed {temps['S12']:.2f} K with {vf12:.3f} of its latent heat as vapour (molar basis, ASSUMED "
          f"equal heats), outlet {temps['S13']:.2f} K with {vf13:.3f}; hydrolysis heat {q_hyd_rx:.1f} kW")
    print(f"F-401: adiabatic flash from {temps['S22']:.1f} K to {t_flash:.1f} K vaporises {f_adiab:.3f} of the water "
          f"(flowsheet 0.25); heat left over {q_flash:.1f} kW")
    for cid, (feed, top, bot, ptop, pbot, rr) in COLUMNS.items():
        print(f"{cid}: head {temps[top]:.1f} K, bottom {temps[bot]:.1f} K, reboiler {duty[cid][0]:.1f} kW, "
              f"condenser {duty[cid][1]:.1f} kW")
    print(f"C-401: vapour {temps['S11']:.1f} K, bottom {temps['S22']:.1f} K, reboiler {q_c401:.1f} kW")
    print("approach to the steam: " + ", ".join(
        f"{k} {STEAM[s] - t:.1f} K" for k, s, t in (("E-101", "MPS", temps["S5"]), ("C-101", "MPS", temps["S9"]),
                                                    ("C-301", "HPS", temps["S18"]),
                                                    ("C-302", "HPS", temps["S21"]), ("C-401", "HPS", temps["S22"]))))
    print(f"per kg isophorone: MP steam {mps / product:.4f} kWh, HP steam {hps / product:.4f} kWh "
          f"(steam {(mps + hps) / product * 3.6:.3f} GJ/t), cooling water {cooling / product:.4f} kWh, "
          f"power {(p1 + p2 + p3) / product:.5f} kWh")
    print(f"per kg isophorone: acetone {mass['S1'] / product:.4f} kg, KOH {mass['S2'] / product:.5f} kg, "
          f"residue {mass['S21'] / product:.4f} kg, wastewater {mass['S26'] / product:.4f} kg")

    # energy closure of the plant (a cross-check): feeds and products on the same liquid basis
    h_feeds = h_liq(n["S1"], given_t["S1"]) + h_liq(n["S2"], given_t["S2"])
    h_products = (h_liq(n["S20"], PRODUCT_K) + h_liq(n["S21"], temps["S21"]) + h_liq(n["S26"], given_t["S26"]))
    e_in = mps + hps + released + h_feeds
    e_out = cooling + h_products + q_hyd_rx + q_flash
    # closes by construction: every reboiler and cooler duty is the residual of its unit's balance;
    # F-401's -18 kW (its flash share given, not its heat) is the only free residual (D-009)
    print(f"energy closure (without the drives; by construction, F-401's {q_flash:.1f} kW the only free residual): "
          f"in {e_in:.1f} kW, out {e_out:.1f} kW, difference {(e_in - e_out) / e_in * 100:.3f} %")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
