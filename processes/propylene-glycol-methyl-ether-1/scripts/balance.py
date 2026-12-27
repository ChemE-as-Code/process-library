"""What core cannot calculate in the PGME plant (DESIGN.md D-004, D-005, D-006, D-007).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
propylene oxide, fresh methanol and catalyst feeds (design specifications), the reactor R101 (a
conversion step given by its selectivities), the component separators C201, C301, C302 and
C303, the purge splitter X201 and the methanol recycle (tear S4). This script reads the
propagated streams and gives what core has no model for:

- the temperatures: the reactor feed (adiabatic mixing), the adiabatic outlet of R101 (the cold
  feed cools the tubes in the shell, so the reactor is adiabatic overall, D-003), the column
  products (bubble points at the column pressures);
- the duties: the reboilers and condensers of C-201, C-301, C-302 and C-303, the coolers E-301
  to E-304 and the drives (pumps, the vacuum systems of C-301, C-302 and C-303).

Phase equilibrium (D-007, L-2): modified UNIFAC (Dortmund) activity coefficients (thermo 0.6.1;
DPGME with the groups of its isomer 1-(2-methoxypropoxy)propan-2-ol, CAS 13429-07-7), ideal
vapour, sodium methoxide non-volatile (it counts in the liquid's mole fractions, the activity
coefficients are taken on the salt-free liquid, ASSUMED). Vapour pressures: thermo's
correlations for propylene oxide, methanol and PGME. For 2-methoxy-1-propanol and DPGME
thermo's estimates miss the normal boiling point in pressure (by -45 % and +71 %), so the
Lee-Kesler correlation is used with chemicals 1.5.2's critical constants and an acentric factor
refitted to the normal boiling point (CRC) instead; TPGME's estimate is within 3 % at its
boiling point (Yaws), and it is refitted the same way for consistency (one correlation and one
Clausius-Clapeyron heat of vaporization for all the heavier ethers). Heats of vaporization:
thermo's correlations for propylene oxide and methanol; Clausius-Clapeyron on the refitted
Lee-Kesler curve for the other three; PGME's follows NIST's measured value (HVAP_ANCHOR).

Enthalpy basis: each component as a liquid at 298.15 K, its liquid heat capacity integrated
(thermo's HeatCapacityLiquid); a vapour adds its heat of vaporization at its temperature.
Sodium methoxide's heat capacity and the heats of mixing are left out (D-007). The heats of
reaction of reactions.yaml are quoted at 430.15 and 450.15 K (FVO 3206); they are carried to
the 298.15 K liquid basis with the same heat capacities (Kirchhoff) before they enter the
reactor's energy balance (D-004, D-007).

Column duties: condenser = (reflux + 1) x the distillate's heat of vaporization at its bubble
point; reboiler = condenser + distillate + bottoms - feed (liquid enthalpies). The refluxes are
those of FVO 3206's columns (D-005, D-006).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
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
R_GAS = 8.314462618  # J/(mol K)
CAS = {"PO": "75-56-9", "MEOH": "67-56-1", "PGME": "107-98-2", "MP1": "1589-47-5",
       "DPGME": "34590-94-8", "TPGME": "25498-49-1"}
GROUPS_CAS = {"DPGME": "13429-07-7"}  # UNIFAC (Dortmund) groups of the isomer (D-007)
REFIT = ("MP1", "DPGME", "TPGME")  # Lee-Kesler refitted to Tb (D-007)
# PGME's heat of vaporization: NIST WebBook's 46.2 kJ/mol over 331-373 K (Antosik et al. 2004,
# taken at the range's middle, 352 K), carried to other temperatures by Watson's rule with
# chemicals' Tc; thermo's estimate (Morgan-Kobayashi) is 13 % lower (D-007)
HVAP_ANCHOR = {"PGME": (46200.0, 352.0)}
VOLATILE = list(CAS)

# design choices (DESIGN.md D-003 to D-007), ASSUMED unless a source is named
COLUMNS = {  # id: feed, top, bottom, top kPa(a), bottom kPa(a), reflux ratio
    "C201": ("S7", "S8", "S9", 101.3, 131.3, 0.22),   # FVO 3206 T7: 1.26 / 5.79 kg/s
    "C301": ("S9", "S11", "S13", 50.0, 70.0, 4.93),  # reflux FVO 3206 T12: 13.86 / 2.81 kg/s; vacuum ASSUMED
    "C302": ("S13", "S14", "S16", 20.0, 30.0, 2.28),  # reflux FVO 3206 T21: 3.29 / 1.44 kg/s (ASSUMED analogy)
    "C303": ("S16", "S17", "S19", 5.0, 10.0, 0.16),   # reflux FVO 3206 T28: 0.08 / 0.50 kg/s; vacuum ASSUMED
}
COOLERS = {"E301": ("S11", "S12"), "E302": ("S14", "S15"), "E303": ("S17", "S18"), "E304": ("S19", "S20")}
PUMP_EFF = 0.65
VACUUM_KW = 10.0  # per vacuum system (C-301, C-302, C-303), ASSUMED, no source read
N_VACUUM = 3
LPS_K, MPS_K = 420.79, 471.44  # saturation at 450 and 1500 kPa(a)
ROTTERDAM = {  # Tan et al. 2024, 4TU dataset, node P3 (TJ/a for 90.0 kt/a PGME), comparison only
    "steam_TJ": 39.86 + 505.13 + 4.93, "cooling_TJ": 663.52, "electricity_TJ": 1.25, "pgme_kt": 89.999}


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
_OMEGA: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def omega_fit(c: str) -> float:
    """Acentric factor that puts the Lee-Kesler curve through (Tb, 101.325 kPa)."""
    if c not in _OMEGA:
        from chemicals.vapor_pressure import Lee_Kesler
        from scipy.optimize import brentq

        ch = chem(c)
        _OMEGA[c] = brentq(lambda w: Lee_Kesler(ch.Tb, ch.Tc, ch.Pc, w) - 101325.0, -0.5, 2.5)
    return _OMEGA[c]


def psat(c: str, t: float) -> float:
    """Pa."""
    if c in REFIT:
        from chemicals.vapor_pressure import Lee_Kesler

        ch = chem(c)
        return Lee_Kesler(t, ch.Tc, ch.Pc, omega_fit(c))
    return chem(c).VaporPressure(t)


def hvap(c: str, t: float) -> float:
    """kJ/kmol."""
    if c in HVAP_ANCHOR:
        h_ref, t_ref = HVAP_ANCHOR[c]
        tc = chem(c).Tc
        return h_ref * ((tc - t) / (tc - t_ref)) ** 0.38  # Watson
    if c in REFIT:
        dt = 0.01
        dlnp = (math.log(psat(c, t + dt)) - math.log(psat(c, t - dt))) / (2 * dt)
        return R_GAS * t * t * dlnp  # J/mol = kJ/kmol
    return chem(c).EnthalpyVaporization(t)


def h_comp(c: str, t: float) -> float:
    """kJ/kmol of a liquid above the liquid at 298.15 K (sodium methoxide left out, D-007)."""
    if c == "NAOME":
        return 0.0
    return chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t)


def h_liq(n: dict[str, float], t: float) -> float:
    """kW: a liquid stream."""
    return sum(v * h_comp(c, t) for c, v in n.items()) / 3600.0


def dh298(reaction: dict) -> float:
    """kJ/kmol of extent: the heat of reaction on the 298.15 K liquid basis, carried from its
    quoted temperature with the liquid heat capacities (Kirchhoff, D-004)."""
    hr = reaction["heat_of_reaction"]
    t = hr.get("temperature", T0)
    return hr["value"] - sum(nu * h_comp(c, t) for c, nu in reaction["stoichiometry"].items())


def latent(n: dict[str, float], t: float) -> float:
    """kW: the heat of vaporization of the stream n at t."""
    return sum(v * hvap(c, t) for c, v in n.items() if c in VOLATILE) / 3600.0


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo import Chemical
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    groups = [Chemical(GROUPS_CAS[c]).UNIFAC_Dortmund_groups if c in GROUPS_CAS else chem(c).UNIFAC_Dortmund_groups
              for c in ids]
    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=groups, version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def bubble(n: dict[str, float], p_kpa: float) -> float:
    """Bubble point (K) of a liquid: modified UNIFAC (Dortmund), ideal vapour, the catalyst
    non-volatile (D-007)."""
    from scipy.optimize import brentq

    ids = [c for c in VOLATILE if n.get(c, 0) > 1e-9]
    total = sum(n.values())
    vol = sum(n[c] for c in ids)
    xs_free = [n[c] / vol for c in ids]
    xs = [n[c] / total for c in ids]

    def f(t: float) -> float:
        g = gammas(ids, xs_free, t)
        return sum(x * gi * psat(c, t) for x, gi, c in zip(xs, g, ids)) / (p_kpa * 1000.0) - 1.0

    return brentq(f, 250.0, 700.0)


def mix_t(parts: list[tuple[dict[str, float], float]], n_out: dict[str, float]) -> float:
    from scipy.optimize import brentq

    h_in = sum(h_liq(n, t) for n, t in parts)
    return brentq(lambda t: h_liq(n_out, t) - h_in, 250.0, 600.0)


def rho(n: dict[str, float], comps: dict, t: float) -> float:
    """Liquid density, kg/m3: thermo's VolumeLiquid at t and 1 MPa, volumes additive, the
    catalyst counted at the solution's volume (ASSUMED)."""
    kg = vol = 0.0
    for c, v in n.items():
        kg += v * comps[c]["molar_mass"]
        if c != "NAOME":
            vol += v * 1000.0 * chem(c).VolumeLiquid(t, 1.0e6)
    return kg / vol


def series_split(ratio: float, r: float) -> list[float]:
    """Cross-check of the specified split (D-004): kmol of methoxypropanols, DPGME and TPGME per
    kmol of propylene oxide in a series model with one relative rate r (an ether alcohol's
    hydroxyl group against methanol's, per mole), complete conversion."""
    from scipy.integrate import solve_ivp

    def f(_t, y):
        m, po, g1, g2, _g3 = y
        a, b, c = m * po, r * g1 * po, r * g2 * po
        return [-a, -(a + b + c), a - b, b - c, c]

    def end(_t, y):
        return y[1] - 1e-10

    end.terminal = True
    sol = solve_ivp(f, [0, 1e6], [ratio, 1.0, 0, 0, 0], events=end, method="LSODA", rtol=1e-10, atol=1e-13)
    return list(sol.y[2:, -1])


def main() -> None:
    from scipy.optimize import brentq

    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    given_t = {sid: s["state"]["design"].get("temperature", {}).get("value") for sid, s in streams.items()}
    pres = {sid: s["state"]["design"]["pressure"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # --- property cross-checks
    print("vapour pressure at the normal boiling point (thermo's correlation) and the refit:")
    for c in CAS:
        ch = chem(c)
        line = f"  {c}: Tb {ch.Tb:.2f} K, thermo {ch.VaporPressure(ch.Tb) / 1000:.1f} kPa ({ch.VaporPressure.method})"
        if c in REFIT:
            line += f"; Lee-Kesler omega {omega_fit(c):.4f} (chemicals: {ch.omega}) -> {psat(c, ch.Tb) / 1000:.2f} kPa"
        print(line + f"; heat of vaporization at Tb {hvap(c, ch.Tb) / 1000:.1f} kJ/mol")
    print(f"  PGME heat of vaporization at 350 K: {hvap('PGME', 350.0) / 1000:.1f} kJ/mol used (NIST WebBook: "
          f"46.2 kJ/mol over 331-373 K, Antosik et al. 2004); thermo's estimate "
          f"{chem('PGME').EnthalpyVaporization(350.0) / 1000:.1f} kJ/mol")
    from chemicals import Hfg, Hfl

    hr_gas = Hfg("107-98-2") - Hfl("75-56-9") - Hfl("67-56-1")
    hr_liq = hr_gas - hvap("PGME", T0)
    hr_liq_thermo = hr_gas - chem("PGME").EnthalpyVaporization(T0)
    rx = {r["id"]: r for r in reactions["reactions"]}
    print(f"MP2F on the liquid basis at 298.15 K from chemicals' Joback ideal-gas PGME: {hr_liq / 1000:.1f} kJ/mol "
          f"with the NIST-anchored heat of vaporization (HVAP_ANCHOR, Watson), {hr_liq_thermo / 1000:.1f} kJ/mol with "
          f"thermo's; reactions.yaml: FVO 3206's {rx['MP2F']['heat_of_reaction']['value'] / 1000:.2f} kJ/mol at "
          f"{rx['MP2F']['heat_of_reaction']['temperature']:.2f} K, {dh298(rx['MP2F']) / 1000:.2f} kJ/mol at 298.15 K")
    for k, r in rx.items():
        print(f"  {k}: {r['heat_of_reaction']['value'] / 1000:.2f} kJ/mol at {r['heat_of_reaction']['temperature']:.2f} K "
              f"-> {dh298(r) / 1000:.2f} kJ/mol at 298.15 K (Kirchhoff on the liquid heat capacities)")

    # --- the specified split against a one-parameter series model (D-004)
    r101 = next(st for st in fs["steps"] if st["id"] == "R101")["selectivity"]["products"]
    ratio = n["S5"]["MEOH"] / n["S5"]["PO"]
    target = r101["DPGME"] / (r101["PGME"] + r101["MP1"])
    r_fit = brentq(lambda r: (lambda q: q[1] / q[0])(series_split(ratio, r)) - target, 0.01, 50.0)
    q = series_split(ratio, r_fit)
    print(f"R101 split (Rotterdam node): DPGME/methoxypropanols {target:.4f}, TPGME/DPGME "
          f"{r101['TPGME'] / r101['DPGME']:.4f} mol/mol; a series model at {ratio:.2f} mol/mol reproduces the first "
          f"with r = {r_fit:.3f} and then gives TPGME/DPGME {q[2] / q[1]:.4f}")

    # --- temperatures: recycle, mixed feed, adiabatic reactor
    tb = {}
    for cid, (feed, top, bot, ptop, pbot, _rr) in COLUMNS.items():
        tb[top] = bubble(n[top], ptop)
        tb[bot] = bubble(n[bot], pbot)
    t4 = tb["S8"]  # the recycle pumped from the reflux drum at its bubble point (ASSUMED, no subcooling)
    t5 = mix_t([(n["S1"], given_t["S1"]), (n["S2"], given_t["S2"]), (n["S3"], given_t["S3"]), (n["S4"], t4)], n["S5"])
    v5 = mass["S5"] / 3600.0 / rho(n["S5"], comps, t5)  # m3/s
    p_feed = v5 * (pres["S6"] - pres["S5"]) / PUMP_EFF  # kW
    t6 = t5  # the pump's heat left out (D-007)
    po_in = n["S6"]["PO"]

    def extents(split: dict[str, float]) -> dict[str, float]:
        """kmol/h of each reaction's extent for a split in kmol product per kmol oxide."""
        x = {"TPF": split["TPGME"] * po_in}
        x["DPF"] = split["DPGME"] * po_in + x["TPF"]
        x["MP1F"] = split["MP1"] * po_in
        x["MP2F"] = split["PGME"] * po_in + x["DPF"]
        return x

    def outlet(split: dict[str, float], h_in: float) -> tuple[float, float]:
        """kW released and the adiabatic outlet (K) for a split, complete conversion."""
        x = extents(split)
        q = sum(-dh298(rx[k]) * v for k, v in x.items()) / 3600.0
        n_out = dict(n["S6"])
        for k, v in x.items():
            for c, nu in rx[k]["stoichiometry"].items():
                n_out[c] = n_out.get(c, 0.0) + nu * v
        n_out = {c: v for c, v in n_out.items() if v > 1e-12}
        return q, brentq(lambda t: h_liq(n_out, t) - h_in - q, 300.0, 650.0)

    xi = extents(r101)
    released = sum(-dh298(rx[k]) * v for k, v in xi.items()) / 3600.0
    released_quoted = sum(-rx[k]["heat_of_reaction"]["value"] * v for k, v in xi.items()) / 3600.0
    h6 = h_liq(n["S6"], t6)
    t7 = brentq(lambda t: h_liq(n["S7"], t) - h6 - released, 300.0, 650.0)
    # cross-checks of the outlet (D-003, I-02): FVO 3206's first-reactor split (Appendix E1.2, kmol
    # per kmol oxide: PGME 0.892, 2-isomer 0.0933, DPGME 0.0069, TPGME 2.35e-5), pure PGME, and
    # the feed temperature that would hold the outlet at FVO's 170 degC limit
    q_fvo, t7_fvo = outlet({"PGME": 0.892, "MP1": 0.0933, "DPGME": 0.0069, "TPGME": 2.35e-5}, h6)
    q_pure, t7_pure = outlet({"PGME": 1.0, "MP1": 0.0, "DPGME": 0.0, "TPGME": 0.0}, h6)
    t6_limit = brentq(lambda t: h_liq(n["S7"], 443.15) - released - h_liq(n["S6"], t), 200.0, 443.0)
    cp_in = sum(n["S6"][c] * comps[c].get("liquid_heat_capacity", 0.0) for c in n["S6"]) / 3600.0
    cp_out = sum(n["S7"][c] * comps[c].get("liquid_heat_capacity", 0.0) for c in n["S7"]) / 3600.0
    t7_const = T0 + (cp_in * (t6 - T0) + released) / cp_out
    p7_bubble = None
    try:
        p7_bubble = brentq(lambda p: bubble(n["S7"], p) - t7, 100.0, 10000.0)
    except ValueError:
        pass

    # --- columns and coolers
    duty = {}
    for cid, (feed, top, bot, ptop, pbot, rr) in COLUMNS.items():
        t_feed = t7 if feed == "S7" else tb[feed]
        q_cond = (rr + 1.0) * latent(n[top], tb[top])
        q_reb = q_cond + h_liq(n[top], tb[top]) + h_liq(n[bot], tb[bot]) - h_liq(n[feed], t_feed)
        duty[cid] = (q_reb, q_cond)
    cool = {e: h_liq(n[a], tb[a]) - h_liq(n[b], given_t[b]) for e, (a, b) in COOLERS.items()}

    # --- drives: the feed pump, the recycle, reflux, product and waste pumps (P1), the vacuum (P2)
    def pump(sid: str, t: float, dp: float, factor: float = 1.0) -> float:
        return factor * mass[sid] / 3600.0 / rho(n[sid], comps, t) * dp / PUMP_EFF

    p1 = (p_feed + pump("S4", t4, pres["S4"] - pres["S8"]) + pump("S12", 313.15, 300.0) + pump("S18", 313.15, 300.0)
          + pump("S15", 313.15, 300.0) + pump("S20", 313.15, 300.0) + pump("S10", t4, 200.0)
          + sum(pump(top, tb[top], 200.0, rr) for _c, (_f, top, _b, _pt, _pb, rr) in COLUMNS.items()))
    p2 = VACUUM_KW * N_VACUUM

    temps = {"S4": t4, "S5": t5, "S6": t6, "S7": t7, "S10": t4}
    temps.update(tb)
    for sid in sorted(temps, key=lambda s: int(s[1:])):
        out[sid] = {"temperature": round(temps[sid], 2)}
    energy = {"Q1": duty["C201"][0], "Q2": duty["C201"][1], "Q3": duty["C301"][0], "Q4": duty["C301"][1],
              "Q5": cool["E301"], "Q6": duty["C302"][0], "Q7": duty["C302"][1], "Q8": cool["E302"],
              "Q9": duty["C303"][0], "Q10": duty["C303"][1], "Q11": cool["E303"], "Q12": cool["E304"],
              "P1": p1, "P2": p2}
    for key, value in energy.items():
        out[key] = {"duty": round(float(value), 1)}
    for key, value in out.items():
        print(key, value)

    product = mass["S12"]
    steam_lp = duty["C201"][0]
    steam_mp = sum(duty[c][0] for c in ("C301", "C302", "C303"))
    steam = steam_lp + steam_mp
    cooling = sum(d[1] for d in duty.values()) + sum(cool.values())
    print(f"R101: {released:.1f} kW released ({released * 3600 / po_in / 1000:.2f} kJ/mol oxide on the 298.15 K basis; "
          f"{released_quoted:.1f} kW with the heats as quoted), feed {t6:.2f} K, adiabatic outlet {t7:.2f} K "
          f"(on materials.yaml's constant heat capacities {t7_const:.2f} K); outlet bubble pressure "
          + (f"{p7_bubble:.0f} kPa(a)" if p7_bubble else "not found"))
    print(f"R101 cross-checks: FVO 3206's first-reactor split {q_fvo * 3600 / po_in / 1000:.2f} kJ/mol oxide, outlet "
          f"{t7_fvo:.2f} K; pure PGME {q_pure * 3600 / po_in / 1000:.2f} kJ/mol oxide, outlet {t7_pure:.2f} K; "
          f"feed temperature for a 443.15 K outlet {t6_limit:.2f} K; mean liquid heat capacity of the reactor "
          f"stream over the rise {released / (mass['S7'] / 3600.0) / (t7 - t6):.3f} kJ/(kg K)")
    print("columns: " + "; ".join(f"{c} top {tb[COLUMNS[c][1]]:.1f} K, bottom {tb[COLUMNS[c][2]]:.1f} K, "
                                   f"reboiler {d[0]:.0f} kW, condenser {d[1]:.0f} kW" for c, d in duty.items()))
    print(f"per kg PGME: steam {steam / product:.4f} kWh ({steam / product * 3.6:.3f} GJ/t; LP {steam_lp / product:.4f}, "
          f"MP {steam_mp / product:.4f} kWh), cooling water {cooling / product:.4f} kWh ({cooling / product * 3.6:.3f} GJ/t), "
          f"power {(p1 + p2) / product:.5f} kWh")
    rt = ROTTERDAM
    print(f"Rotterdam node P3 per t PGME: steam {rt['steam_TJ'] / rt['pgme_kt']:.3f} GJ/t, cooling water "
          f"{rt['cooling_TJ'] / rt['pgme_kt']:.3f} GJ/t, electricity {rt['electricity_TJ'] / rt['pgme_kt'] / 3.6:.5f} kWh/kg")

    # energy closure of the plant (a cross-check): feeds and products on the same basis
    h_feeds = sum(h_liq(n[s], given_t[s]) for s in ("S1", "S2", "S3"))
    h_products = sum(h_liq(n[s], given_t[s]) for s in ("S12", "S15", "S18", "S20")) + h_liq(n["S10"], t4)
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
