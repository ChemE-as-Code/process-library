"""What core cannot calculate in the butanone plant (DESIGN.md D-004 to D-011, D-013).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications), the reactors R101 and R201 and the heater H201 (conversion steps),
the component separators, the splits and the five recycles. Core also writes the heater's casing
loss (Q13) and compares the reactor duty Q12 given here with its own conversion-step duty. This
script reads the propagated streams and gives what core has no model for: the temperatures of
mixed, vaporised and distilled streams, the duties, the compressor and pump powers and the fuel.

Two property bases:
- hydration section (S4 to S20, near-critical C4 up to 72 bar): Peng-Robinson with zero binary
  interaction parameters (thermo 0.6.1 PRMIX) for the C4 / 2-butanol / water-vapour phase; free
  liquid water apart, as the ideal gas less its heat of vaporization;
- dehydrogenation and purification (S20 to S51, up to 5.5 bar): ideal gas; a liquid is the ideal
  gas less the heat of vaporization at its temperature (no heat of mixing). Phase equilibrium by
  modified UNIFAC (Dortmund) with thermo's vapour pressures and an ideal vapour.
All enthalpies start from the formation enthalpies and fitted heat capacities of
process/materials.yaml.

It also prints the checks DESIGN.md quotes: both reactors against equilibrium, the splits of V201
and T201 against a flash and a Kremser calculation, the lower heating values for the allocation.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from functools import lru_cache
from pathlib import Path

import yaml
from scipy.optimize import brentq, fsolve

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618
CAS = {"SBA": "78-92-2", "MEK": "78-93-3", "H2O": "7732-18-5", "DBE": "6863-58-7", "C8K": "541-85-5", "BUT": "624-64-6"}
CONDENSABLE = tuple(CAS)

# design choices (DESIGN.md D-004 to D-011), ASSUMED unless a source is named
E102_APPROACH = 10.0  # K, effluent inlet to C-101's feed (D-005)
E102_HOT_OUT = 378.15  # K, coldest effluent leaving E-102; E-103 trims to 373.15 K (D-005)
C101_REFLUX = 0.3  # US 4 476 333 (SRC-1)
K101_ISENTROPIC, K101_DRIVE = 0.75, 0.95  # (D-005)
VAPORISER_KPA = 270.0
C201_TOP, C201_BOT = 400.0, 420.0  # kPa(a)
C202_TOP, C202_FEED, C202_BOT = 110.0, 125.0, 140.0
C203_TOP, C203_FEED, C203_BOT = 500.0, 510.0, 520.0
C204_BOT = 110.0  # kPa(a), used for the whole column; its condensate drum V-203 is open to the atmosphere (D-013)
V203_KPA = 101.325
DECANTER_K = 313.15
RMIN_FACTOR = 1.3  # reflux or boil-up over the minimum (D-009)
CASING_LOSS = 0.015  # of the fired heat, LHV (D-007)
STACK_APPROACH = 30.0  # K over E-203's inlet S28 (D-007)
FLUE_O2 = 0.03
KREMSER_STAGES = 8  # theoretical stages of T-201 (D-008)
PUMP_EFF = 0.65
RHO = {"BUT": 600.0, "C4A": 570.0, "H2O": 990.0, "SBA": 780.0, "DBE": 740.0, "MEK": 780.0, "C8K": 800.0}  # kg/m3, rounded

COMPS: dict = {}
_CHEM: dict = {}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    COMPS.update({c["id"]: c for c in materials["components"]})
    return flowsheet


def kmol(stream: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * COMPS[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / COMPS[c]["molar_mass"] for c, v in x.items()}


def read_streams(flowsheet: dict) -> tuple[dict, dict, dict, dict]:
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    st = {sid: s["state"]["design"] for sid, s in streams.items()}
    return ({sid: kmol(s) for sid, s in streams.items()}, {k: v["temperature"]["value"] for k, v in st.items()},
            {k: v["pressure"]["value"] for k, v in st.items()}, {k: v["flow"]["value"] for k, v in st.items()})


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_ig(c: str, t: float, formation: bool = True) -> float:
    """Ideal-gas molar enthalpy, kJ/kmol, from materials.yaml."""
    ig = COMPS[c]["ideal_gas"]
    a = ig["cp_R"]
    return R * sum(a[i] / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i in range(len(a))) + (ig["dHf_298"] if formation else 0.0)


def s_ig(c: str, t: float) -> float:
    ig = COMPS[c]["ideal_gas"]
    a = ig["cp_R"]
    return ig["S_298"] + R * (a[0] * math.log(t / T0) + sum(a[i] / i * (t**i - T0**i) for i in range(1, len(a))))


def hvap(c: str, t: float) -> float:
    return chem(c).EnthalpyVaporization(t)


def h_vap(n: dict, t: float) -> float:
    """Ideal-gas enthalpy of a stream, kW."""
    return sum(v * h_ig(c, t) for c, v in n.items()) / 3600.0


def h_liq(n: dict, t: float) -> float:
    """Liquid enthalpy, kW (dissolved hydrogen and butanes as gas)."""
    return sum(v * (h_ig(c, t) - (hvap(c, t) if c in CONDENSABLE else 0.0)) for c, v in n.items()) / 3600.0


# ---- Peng-Robinson for the hydration section -------------------------------------------------
def pr(n: dict, t: float, p_kpa: float):
    from thermo import PRMIX

    ids = [c for c in n if n[c] > 1e-12]
    tot = sum(n[c] for c in ids)
    cr = [COMPS[c]["critical"] for c in ids]
    return ids, PRMIX(T=t, P=p_kpa * 1000.0, Tcs=[x["Tc"] for x in cr], Pcs=[x["Pc"] * 1000.0 for x in cr],
                      omegas=[x["omega"] for x in cr], zs=[n[c] / tot for c in ids])


def root(eos) -> str:
    """The stable volume root: 'l' or 'g'."""
    has_l, has_g = hasattr(eos, "V_l"), hasattr(eos, "V_g")
    if has_l and has_g:
        return "g" if eos.G_dep_g < eos.G_dep_l else "l"
    return "l" if has_l else "g"


def pr_flash(n: dict, t: float, p_kpa: float) -> tuple[dict, dict]:
    """Vapour and liquid (kmol/h) by successive substitution. The vapour share may leave 0 to 1 on
    the way (negative flash); one phase when it ends there or both phases become the same."""
    ids = [c for c in n if n[c] > 1e-12]
    f = sum(n[c] for c in ids)
    z = {c: n[c] / f for c in ids}
    k = {c: COMPS[c]["critical"]["Pc"] / p_kpa * math.exp(5.373 * (1 + COMPS[c]["critical"]["omega"]) * (1 - COMPS[c]["critical"]["Tc"] / t)) for c in ids}
    if max(k.values()) <= 1.0 or min(k.values()) >= 1.0:  # start from a relative volatility around 1
        mid = math.exp(sum(z[c] * math.log(k[c]) for c in ids))
        k = {c: k[c] / mid for c in ids}
    v = 0.5
    for _ in range(3000):
        hi, lo = max(k.values()), min(k.values())
        if hi - 1.0 < 1e-7 or 1.0 - lo < 1e-7:
            v = 2.0 if root(pr(n, t, p_kpa)[1]) == "g" else -1.0
            break
        a, b = 1.0 / (1.0 - hi), 1.0 / (1.0 - lo)
        eps = 1e-10 * (b - a)
        v = brentq(lambda q: sum(z[c] * (k[c] - 1) / (1 + q * (k[c] - 1)) for c in ids), a + eps, b - eps)
        x = {c: z[c] / (1 + v * (k[c] - 1)) for c in ids}
        y = {c: x[c] * k[c] for c in ids}
        el, eg = pr(x, t, p_kpa)[1], pr(y, t, p_kpa)[1]
        pl = el.phis_l if hasattr(el, "V_l") else el.phis_g
        pg = eg.phis_g if hasattr(eg, "V_g") else eg.phis_l
        kn = {c: a_ / b_ for c, a_, b_ in zip(ids, pl, pg)}
        done = max(abs(math.log(kn[c] / k[c])) for c in ids) < 1e-9
        k = kn
        if done:
            break
    if v >= 1.0:
        return dict(n), {}
    if v <= 0.0:
        return {}, dict(n)
    return {c: f * v * y[c] for c in ids}, {c: f * (1 - v) * x[c] for c in ids}


def h_pr(n: dict, t: float, p_kpa: float, flash: bool = False) -> float:
    """Enthalpy, kW, of a Peng-Robinson stream: one dense phase, or flashed."""
    if flash:
        vap, liq = pr_flash(n, t, p_kpa)
        return sum(h_pr(part, t, p_kpa) for part in (vap, liq) if part)
    ids, eos = pr(n, t, p_kpa)
    dep = getattr(eos, "H_dep_" + root(eos))
    return sum(n[c] * (h_ig(c, t) + dep) for c in ids) / 3600.0


def s_pr(n: dict, t: float, p_kpa: float) -> float:
    """Entropy of a dense phase, kW/K, up to the constant of mixing."""
    ids, eos = pr(n, t, p_kpa)
    dep = getattr(eos, "S_dep_" + root(eos))
    return sum(n[c] * (s_ig(c, t) - R * math.log(p_kpa / 100.0) + dep) for c in ids) / 3600.0


def pr_bubble_or_dew(n: dict, p_kpa: float, dew: bool, lo: float, hi: float) -> float:
    """Temperature where the flash's vapour share reaches 1 (dew) or 0 (bubble), by bisection."""
    for _ in range(45):
        mid = 0.5 * (lo + hi)
        vap, liq = pr_flash(n, mid, p_kpa)
        above = (not liq) if dew else bool(vap)
        lo, hi = (lo, mid) if above else (mid, hi)
    return 0.5 * (lo + hi)


# ---- modified UNIFAC for the low-pressure sections --------------------------------------------
def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    return UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                                 version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG).gammas()


def k_values(x: dict[str, float], t: float, p_kpa: float) -> dict[str, float]:
    ids = [c for c in x if x[c] > 0]
    tot = sum(x[c] for c in ids)
    return {c: gi * chem(c).VaporPressure(t) / (p_kpa * 1000.0) for gi, c in zip(gammas(ids, [x[c] / tot for c in ids], t), ids)}


def bubble(n: dict[str, float], p_kpa: float) -> float:
    x = {c: v for c, v in n.items() if c in CONDENSABLE and v > 1e-12}
    tot = sum(x.values())

    def f(t):
        k = k_values(x, t, p_kpa)
        return sum(x[c] / tot * k[c] for c in x) - 1.0

    return brentq(f, 250.0, 520.0)


def dew(n: dict[str, float], p_kpa: float) -> float:
    y = {c: v / sum(n.values()) for c, v in n.items() if v > 1e-12}

    def f(t):
        x = dict(y)
        for _ in range(80):
            k = k_values(x, t, p_kpa)
            s = sum(y[c] / k[c] for c in y)
            xn = {c: y[c] / k[c] / s for c in y}
            done = max(abs(xn[c] - x[c]) for c in y) < 1e-10
            x = xn
            if done:
                break
        k = k_values(x, t, p_kpa)
        return sum(y[c] / k[c] for c in y) - 1.0

    return brentq(f, 320.0, 500.0)


def flash(n: dict[str, float], t: float, p_kpa: float) -> tuple[dict[str, float], dict[str, float]]:
    """Isothermal flash; hydrogen stays in the gas."""
    cond = [c for c in n if c in CONDENSABLE and n[c] > 0]
    nc = sum(v for c, v in n.items() if c not in CONDENSABLE)
    f_tot = sum(n.values())
    x = {c: n[c] for c in cond}
    for _ in range(200):
        k = k_values(x, t, p_kpa)
        v = brentq(lambda q: nc + sum(n[c] * k[c] * q / (f_tot - q + k[c] * q) for c in cond) - q, nc * (1 + 1e-9), f_tot * (1 - 1e-12))
        xn = {c: n[c] * (f_tot - v) / (f_tot - v + k[c] * v) for c in cond}
        done = max(abs(xn[c] - x[c]) for c in cond) < 1e-10
        x = xn
        if done:
            break
    return {c: n[c] - x.get(c, 0.0) for c in n}, x


def h_flash(n: dict, t: float, p_kpa: float) -> float:
    vap, liq = flash(n, t, p_kpa)
    return h_vap(vap, t) + h_liq(liq, t)


def binary_y(light: str, heavy: str, x: float, p_kpa: float) -> float:
    n = {light: x, heavy: 1.0 - x}
    return x * k_values(n, bubble(n, p_kpa), p_kpa)[light]


def rmin_binary(light: str, heavy: str, z: float, xd: float, p_kpa: float) -> tuple[float, float]:
    """Minimum reflux of a saturated-liquid feed: the largest (xD - y)/(y - x) on the equilibrium
    curve from the feed to the distillate (a tangent pinch shows there)."""
    best, xp = 0.0, z
    for i in range(300):
        x = z + (xd * 0.9999 - z) * i / 299
        y = binary_y(light, heavy, x, p_kpa)
        if y <= x:
            return math.inf, x
        r = (xd - y) / (y - x)
        if r > best:
            best, xp = r, x
    return best, xp


def share(n: dict, keys: tuple[str, ...]) -> float:
    """Mole fraction of the components counted as the light key."""
    return sum(n.get(c, 0.0) for c in keys) / sum(n.values())


@lru_cache(maxsize=None)
def lle(t: float) -> tuple[float, float]:
    """Butanone mole fraction in the ketone-rich and in the water-rich layer (modified UNIFAC)."""

    def f(v):
        g1, g2 = gammas(["MEK", "H2O"], [v[0], 1 - v[0]], t), gammas(["MEK", "H2O"], [v[1], 1 - v[1]], t)
        return [math.log(g1[0] * v[0] / (g2[0] * v[1])), math.log(g1[1] * (1 - v[0]) / (g2[1] * (1 - v[1])))]

    a, b = fsolve(f, [0.67, 0.07])
    return float(a), float(b)


@lru_cache(maxsize=None)
def decanter_pressures(t: float = DECANTER_K) -> dict[str, float]:
    """Partial pressures, kPa, of butanone and water over the two layers of V-202: x gamma Psat of
    the ketone-rich layer (the water-rich one gives the same, lle)."""
    x = lle(t)[0]
    layer = {"MEK": x, "H2O": 1 - x}
    return {c: layer[c] * k for c, k in k_values(layer, t, 1.0).items()}


def decanter_vent(n_but: float, p_kpa: float) -> dict[str, float]:
    """The vent S37, kmol/h: the n-butenes of the crude ketone saturated with butanone and water at
    the decanter's temperature and pressure (D-009). n-Butenes dissolved in the layers are neglected."""
    p = decanter_pressures()
    total = n_but / (1.0 - sum(p.values()) / p_kpa)
    return {"BUT": n_but, **{c: total * v / p_kpa for c, v in p.items()}}


def y_water(x_w: float, organics: dict | None = None) -> float:
    """Water in the vapour over a liquid of x_w water in butanone, or in the given organics."""
    org = organics or {"MEK": 1.0}
    tot = sum(org.values())
    n = {"H2O": x_w, **{c: (1 - x_w) * v / tot for c, v in org.items()}}
    return x_w * k_values(n, bubble(n, C201_TOP), C201_TOP)["H2O"]


def dewatering(n39: dict, n37: dict, n40: dict, n41: dict) -> dict:
    """C-201: a rectifying section refluxed with the ketone-rich layer lifts the overhead vapour
    from the feed's water content into the two-liquid region. C-204's overhead returns to the
    decanter, so what leaves the envelope of column top, decanter and stripper is the stripped
    water S40 and the vent S37: the net distillate. Pseudo-binary water / organics; the least
    vapour is the largest over the section of (W - D x) / (y* - x), W and D the net water and the
    net total, y* over butanone and, at the feed, over the feed's own organics too."""
    org = {c: v for c, v in n39.items() if c not in ("H2O", "BUT", "H2") and v > 1e-9}
    f_w = n39["H2O"]
    x_f = f_w / (f_w + sum(org.values()))
    x_org, x_aq = lle(DECANTER_K)
    x_r = 1 - x_org  # water in the reflux
    net_w = n40["H2O"] + n37["H2O"]
    net = net_w + n40["MEK"] + n37["MEK"]

    def need(x, y):
        return (net_w - net * x) / (y - x) if y > x else math.inf

    points = [(need(x, y_water(x)), x) for x in (x_f + (x_r - x_f) * i / 60 for i in range(61))]
    points.append((need(x_f, y_water(x_f, org)), x_f))
    v_min, x_pinch = max(points)
    v = RMIN_FACTOR * v_min
    y_w = ((v - net) * x_r + net_w) / v
    t_top = dew({"MEK": 1 - y_w, "H2O": y_w}, C201_TOP)
    return {"v_min": v_min, "v": v, "net": net, "net_w": net_w, "y_w": y_w, "t_top": t_top,
            "q18": condenser_c201(v, y_w, t_top, n37), "x_org": x_org, "x_aq": x_aq,
            "x_f": x_f, "x_pinch": x_pinch, "boilup": v / sum(n41.values())}


def condenser_c201(v: float, y_w: float, t_top: float, n37: dict) -> float:
    """Duty, kW, of condensing C-201's overhead (v kmol/h of butanone and water with the vent's
    butenes) and cooling it to the decanter; the vent S37 stays vapour. C-204's overhead arrives
    already condensed at the decanter's temperature (E-210) and adds nothing here."""
    over = {"MEK": v * (1 - y_w), "H2O": v * y_w}
    liquid = {c: w - n37[c] for c, w in over.items()}
    return h_vap({**over, "BUT": n37["BUT"]}, t_top) - h_vap(n37, DECANTER_K) - h_liq(liquid, DECANTER_K)


# ---- the water stripper C-204, butanone / water at about atmospheric pressure -------------------
@lru_cache(maxsize=None)
def y_strip(x: float) -> tuple[float, float]:
    """Butanone in the vapour over x mol butanone per mol of liquid, and the temperature, at
    C-204's bottom pressure. Above the water-rich binodal the tray holds two liquids and the vapour
    stays that of the binodal."""
    if "strip" not in _CHEM:
        t = 347.0
        for _ in range(4):
            x_sat = lle(t)[1]
            t = bubble({"MEK": x_sat, "H2O": 1 - x_sat}, C204_BOT)
        _CHEM["strip"] = x_sat
    x = min(x, _CHEM["strip"])
    n = {"MEK": x, "H2O": 1 - x}
    t = bubble(n, C204_BOT)
    return x * k_values(n, t, C204_BOT)["MEK"], t


def mix(n: float, x: float) -> dict[str, float]:
    return {"MEK": n * x, "H2O": n * (1 - x)}


def strip_ends(n40: dict, y_d: float) -> dict:
    """C-204 around its ends for an overhead of y_d mol butanone per mol: the flows by the butanone
    balance, the condenser and reboiler duties by the energy balance. The cold water-rich layer is
    the only liquid fed to the top tray: no reflux of the overhead."""
    w = n40["MEK"] + n40["H2O"]
    x_b, x_f = n40["MEK"] / w, lle(DECANTER_K)[1]
    d = w * (x_f - x_b) / (y_d - x_f)
    y_strip(x_b)  # sets the binodal
    x_1 = brentq(lambda x: y_strip(x)[0] - y_d, x_b, _CHEM["strip"])
    t_d = y_strip(x_1)[1]
    cond = h_vap(mix(d, y_d), t_d) - h_liq(mix(d, y_d), DECANTER_K)
    reb = cond + h_liq(mix(d, y_d), DECANTER_K) + h_liq(mix(w, x_b), y_strip(x_b)[1]) - h_liq(mix(d + w, x_f), DECANTER_K)
    return {"w": w, "d": d, "f": d + w, "x_b": x_b, "x_f": x_f, "y_d": y_d, "x_1": x_1, "t_d": t_d, "cond": cond, "reb": reb}


def strip_pinch(w: float, x_b: float, x: float) -> float:
    """Reboiler duty, kW, at which the section below a tray of liquid x is pinched there: vapour
    rising to it and vapour leaving it are the same."""
    y, t = y_strip(x)
    v = w * (x - x_b) / (y - x)
    return h_vap(mix(v, y), t) + h_liq(mix(w, x_b), y_strip(x_b)[1]) - h_liq(mix(v + w, x), t)


def strip_minimum(n40: dict) -> tuple[float, float, float]:
    """Least reboiler duty of C-204, kW, for the bottoms S40; the largest pinch duty; the richest
    overhead. Two limits: the overhead cannot be richer than the vapour over two liquid layers,
    and with it the overhead flow and the duty have a least value; and the duty must exceed the
    pinch duty of every tray liquid from the bottoms to that point (a tangent pinch counts)."""
    w = n40["MEK"] + n40["H2O"]
    x_b = n40["MEK"] / w
    y_strip(x_b)  # sets the binodal
    x_top = _CHEM["strip"] * 0.999999
    y_max = y_strip(x_top)[0]
    pinch = max(strip_pinch(w, x_b, x_b + (x_top - x_b) * i / 60) for i in range(1, 61))
    return max(strip_ends(n40, y_max)["reb"], pinch), pinch, y_max


def stripper(n40: dict) -> dict:
    """C-204 at RMIN_FACTOR times its least reboiler duty; the overhead follows."""
    q_min, pinch, y_max = strip_minimum(n40)
    y_d = brentq(lambda y: strip_ends(n40, y)["reb"] - RMIN_FACTOR * q_min, lle(DECANTER_K)[1] * 1.5, y_max)
    return {**strip_ends(n40, y_d), "q_min": q_min, "pinch": pinch, "y_max": y_max}


def main() -> None:
    fs = load()
    n, temp, pres, mass = read_streams(fs)
    out: dict[str, dict] = {}

    def put_t(sid, t):
        out[sid] = {"temperature": round(float(t), 2)}
        temp[sid] = round(float(t), 2)

    def put_q(qid, q, digits=1):
        out[qid] = {"duty": round(float(q), digits)}

    # ---- V-101 and E-102: the effluent liquefied against C-101's feed
    h9 = h_pr(n["S9"], temp["S9"], pres["S9"])
    h13 = h_pr(n["S13"], temp["S12"], pres["S12"], flash=True)  # V-101 is isothermal
    h12 = h13 + h_liq(n["S10"], temp["S12"])
    t13 = brentq(lambda t: h_pr(n["S13"], t, pres["S13"], flash=True) - h13, 290.0, 373.0)
    put_t("S13", t13)

    def h_eff(t):  # cooled effluent at 3050 kPa(a): V-101's water as free liquid, the rest flashed
        return h_pr(n["S13"], t, pres["S11"], flash=True) + h_liq(n["S10"], t)

    t_let = brentq(lambda t: h_pr(n["S9"], t, pres["S11"]) - h9, 340.0, 423.0)  # effluent let down
    q2_hot = h9 - h_eff(E102_HOT_OUT)
    q2_cold = h_pr(n["S15"], t_let - E102_APPROACH, pres["S15"], flash=True) - h13
    q2 = min(q2_hot, q2_cold)
    t11 = brentq(lambda t: h_eff(t) - (h9 - q2), 373.2, 423.0)
    put_t("S11", t11)
    t15 = brentq(lambda t: h_pr(n["S15"], t, pres["S15"], flash=True) - (h13 + q2), t13 - 5, t_let)
    put_t("S15", t15)
    put_q("Q2", q2)
    q3 = h9 - q2 - h12
    put_q("Q3", q3)
    # ---- C-101: reflux 0.3 of the overhead gas
    t16 = pr_bubble_or_dew(n["S16"], pres["S16"], True, 300.0, 380.0)
    for sid in ("S16", "S17", "S19"):
        put_t(sid, t16)
    t16l = pr_bubble_or_dew(n["S16"], pres["S16"], False, 290.0, t16)
    q5 = C101_REFLUX * (h_pr(n["S16"], t16, pres["S16"]) - h_pr(n["S16"], t16l, pres["S16"], flash=True))
    t20 = bubble(n["S20"], pres["S20"])
    for sid in ("S20", "S21", "S22"):
        put_t(sid, t20)
    q4 = h_pr(n["S16"], t16, pres["S16"]) + h_pr(n["S20"], t20, pres["S20"]) + q5 - (h13 + q2)
    put_q("Q4", q4)
    put_q("Q5", q5)
    q6 = h_pr(n["S17"], t16, pres["S17"]) - h_pr(n["S18"], temp["S18"], pres["S18"], flash=True)
    put_q("Q6", q6)
    # ---- K-101
    s19, h19 = s_pr(n["S19"], t16, pres["S19"]), h_pr(n["S19"], t16, pres["S19"])
    t_is = brentq(lambda t: s_pr(n["S14"], t, pres["S14"]) - s19, t16, 520.0)
    shaft = (h_pr(n["S14"], t_is, pres["S14"]) - h19) / K101_ISENTROPIC
    t14 = brentq(lambda t: h_pr(n["S14"], t, pres["S14"]) - h19 - shaft, t16, 560.0)
    put_t("S14", t14)
    p4 = shaft / K101_DRIVE
    # ---- reactor feed: water apart from the C4 phase
    h6 = h_liq(n["S5"], temp["S5"]) + h_liq(n["S10"], temp["S10"])
    t6 = brentq(lambda t: h_liq(n["S6"], t) - h6, 290.0, 380.0)
    put_t("S6", t6)

    def h_feed(m, t, p):
        return h_pr({c: v for c, v in m.items() if c != "H2O"}, t, p) + h_liq({"H2O": m["H2O"]}, t)

    h7 = h_pr(n["S4"], temp["S4"], pres["S4"], flash=True) + h6 + h19 + shaft
    t7 = brentq(lambda t: h_feed(n["S7"], t, pres["S7"]) - h7, 300.0, 470.0)
    put_t("S7", t7)
    t8 = brentq(lambda t: h_feed(n["S8"], t, pres["S8"]) - h9, 330.0, 500.0)
    put_t("S8", t8)
    q1 = h7 - h_feed(n["S8"], t8, pres["S8"])  # the compressed recycle gas brings more than the reactor needs
    put_q("Q1", q1)

    # ---- absorber T-201 and its wash alcohol
    q7 = h_liq(n["S22"], t20) - h_liq(n["S23"], temp["S23"])
    q8 = h_liq(n["S23"], temp["S23"]) - h_liq(n["S24"], temp["S24"])
    put_q("Q7", q7)
    put_q("Q8", q8)
    h_in = h_vap(n["S34"], temp["S34"]) + h_liq(n["S24"], temp["S24"]) - h_vap(n["S36"], temp["S36"])
    t25 = brentq(lambda t: h_liq(n["S25"], t) - h_in, 275.0, 330.0)
    put_t("S25", t25)
    # ---- dehydrogenation
    h26 = h_liq(n["S21"], t20) + h_liq(n["S25"], t25) + h_liq(n["S50"], bubble(n["S50"], C203_TOP))
    t26 = brentq(lambda t: h_liq(n["S26"], t) - h26, 290.0, 460.0)
    put_t("S26", t26)
    t27 = dew(n["S26"], VAPORISER_KPA)
    put_t("S27", t27)
    q9 = h_vap(n["S27"], t27) - h26
    put_q("Q9", q9)
    q10 = h_vap(n["S28"], temp["S28"]) - h_vap(n["S27"], t27)
    put_q("Q10", q10)
    t31 = brentq(lambda t: h_vap(n["S31"], t) - (h_vap(n["S30"], temp["S30"]) - q10), 300.0, 573.0)
    put_t("S31", t31)
    q11 = h_vap(n["S29"], temp["S29"]) - h_vap(n["S28"], temp["S28"])
    q12 = h_vap(n["S30"], temp["S30"]) - h_vap(n["S29"], temp["S29"])
    put_q("Q11", q11)
    put_q("Q12", q12)
    # ---- H-201: the fuel for Q11 + Q12, the casing loss and the flue gas at the stack
    a = (2.0 + FLUE_O2) / (1.0 - FLUE_O2 / 0.21)  # kmol O2 in the air per kmol CH4
    lhv_ch4 = h_ig("CH4", T0) - h_ig("CO2", T0) - 2 * h_ig("H2O", T0)
    t_stack = temp["S28"] + STACK_APPROACH
    put_t("S62", t_stack)
    flue = {"CO2": 1.0, "H2O": 2.0, "O2": a - 2.0, "N2": a * 0.79 / 0.21}

    def flue_sens(t):
        return sum(v * h_ig(c, t, False) for c, v in flue.items())

    n_ch4 = (q11 + q12) * 3600.0 / ((1.0 - CASING_LOSS) * lhv_ch4 - flue_sens(t_stack))
    out["S60"] = {"flow": round(n_ch4 * COMPS["CH4"]["molar_mass"], 2)}
    fired = n_ch4 * lhv_ch4 / 3600.0
    t_bridge = brentq(lambda t: n_ch4 * (flue_sens(t) - flue_sens(t_stack)) / 3600.0 - q11, t_stack, 1200.0)
    # ---- effluent condensation
    h32 = h_flash(n["S32"], temp["S32"], pres["S32"])
    vap33, liq33 = flash(n["S33"], temp["S33"], pres["S33"])
    h33 = h_vap(vap33, temp["S33"]) + h_liq(liq33, temp["S33"])
    q14 = h_vap(n["S31"], t31) - h32
    q15 = h32 - h33
    put_q("Q14", q14)
    put_q("Q15", q15)
    h38 = h_vap(n["S36"], temp["S36"]) + h_vap(n["S37"], temp["S37"])
    put_t("S38", brentq(lambda t: h_vap(n["S38"], t) - h38, 270.0, 330.0))
    # ---- purification
    t41, t42 = bubble(n["S41"], C201_BOT), bubble(n["S42"], C202_FEED)
    put_t("S41", t41)
    put_t("S42", t42)
    q16 = h_liq(n["S41"], t41) - h_liq(n["S42"], t42)
    put_q("Q16", q16)
    t39 = brentq(lambda t: h_liq(n["S39"], t) - h_liq(n["S35"], temp["S35"]) - q16, 283.0, t41 - 5.0)
    put_t("S39", t39)
    t40 = bubble(n["S40"], pres["S40"])
    put_t("S40", t40)
    c201 = dewatering(n["S39"], n["S37"], n["S40"], n["S41"])
    q18 = c201["q18"]
    # C-204's condensed overhead S47 comes back to the decanter, its feed S46 leaves it
    q17 = (q18 + h_liq(n["S41"], t41) + h_liq(n["S46"], temp["S46"]) + h_vap(n["S37"], temp["S37"])
           - h_liq(n["S39"], t39) - h_liq(n["S47"], temp["S47"]))
    put_q("Q17", q17)
    put_q("Q18", q18)
    c204 = stripper(n["S40"])
    # duties on the propagated streams S46, S40 and S47
    q25 = h_vap(n["S47"], c204["t_d"]) - h_liq(n["S47"], temp["S47"])
    q24 = q25 + h_liq(n["S40"], t40) + h_liq(n["S47"], temp["S47"]) - h_liq(n["S46"], temp["S46"])
    put_q("Q24", q24, 2)
    put_q("Q25", q25, 2)
    t43, t45 = bubble(n["S43"], C202_TOP), bubble(n["S45"], C202_BOT)
    put_t("S43", t43)
    put_t("S45", t45)
    r202min, x202 = rmin_binary("MEK", "SBA", share(n["S42"], ("MEK", "H2O")), share(n["S43"], ("MEK", "H2O")), C202_FEED)
    r202 = RMIN_FACTOR * r202min
    q20 = (r202 + 1.0) * sum(v * hvap(c, t43) for c, v in n["S43"].items()) / 3600.0
    q19 = q20 + h_liq(n["S43"], t43) + h_liq(n["S45"], t45) - h_liq(n["S42"], t42)
    put_q("Q19", q19)
    put_q("Q20", q20)
    put_q("Q21", h_liq(n["S43"], t43) - h_liq(n["S44"], temp["S44"]))
    q21 = out["Q21"]["duty"]
    light = ("SBA", "MEK", "H2O")
    t50, t51 = bubble(n["S50"], C203_TOP), bubble(n["S51"], C203_BOT)
    put_t("S50", t50)
    put_t("S51", t51)
    r203min, x203 = rmin_binary("SBA", "DBE", share(n["S45"], light), share(n["S50"], light), C203_FEED)
    r203 = RMIN_FACTOR * r203min
    q23 = (r203 + 1.0) * sum(v * hvap(c, t50) for c, v in n["S50"].items()) / 3600.0
    q22 = q23 + h_liq(n["S50"], t50) + h_liq(n["S51"], t51) - h_liq(n["S45"], t45)
    put_q("Q22", q22)
    put_q("Q23", q23)

    # ---- pumps (V dP / efficiency)
    def pump(sid, dp_kpa, factor=1.0):
        vol = sum(v * COMPS[c]["molar_mass"] / RHO[c] for c, v in n[sid].items() if c in RHO)
        return factor * vol / 3600.0 * dp_kpa / PUMP_EFF

    powers = {
        "P1": pump("S4", pres["S7"] - pres["S4"]),
        "P2": pump("S5", pres["S6"] - pres["S5"]) + pump("S10", pres["S6"] - pres["S10"]),
        "P3": pump("S16", 200.0, C101_REFLUX),
        "P4": p4,
        "P5": pump("S25", pres["S26"] - pres["S25"]),
        "P6": pump("S35", pres["S35"] - pres["S33"]) + pump("S41", 200.0, c201["v"] / sum(n["S41"].values())),
        "P7": pump("S47", pres["S47"] - V203_KPA),
        "P8": pump("S43", 150.0, r202) + pump("S43", pres["S44"] - C202_TOP),
        "P9": pump("S45", pres["S45"] - C202_BOT) + pump("S50", 150.0, r203 + 1.0),
    }
    for key, value in powers.items():
        put_q(key, value, 4 if key == "P7" else 2)

    for k, v in out.items():
        print(k, v)
    product = mass["S44"]
    # ---- checks printed for DESIGN.md
    print(f"E-102: effluent let down to {t_let:.1f} K; hot side limit {q2_hot:.0f} kW, cold side limit {q2_cold:.0f} kW")
    feed34 = {c: vap33[c] / n["S33"][c] for c in vap33 if n["S33"].get(c)}
    print("V-201 flash, shares to the gas: " + ", ".join(f"{c} {v:.4f}" for c, v in feed34.items()))
    g_in, l_in = sum(n["S34"].values()), sum(n["S24"].values())
    krem = {}
    for c in ("MEK", "BUT", "H2O"):
        k = gammas([c, "SBA"], [1e-6, 1 - 1e-6], t25)[0] * chem(c).VaporPressure(t25) / (pres["S34"] * 1000.0)
        af = l_in / (k * g_in)
        krem[c] = (af - 1.0) / (af ** (KREMSER_STAGES + 1) - 1.0)
    y_sba = chem("SBA").VaporPressure(temp["S24"]) / (pres["S36"] * 1000.0)
    print(f"T-201: L/G {l_in / g_in:.3f} mol/mol; Kremser ({KREMSER_STAGES} stages, K-values at the bottom's {t25:.1f} K) leaves in the gas: "
          + ", ".join(f"{c} {v:.4f}" for c, v in krem.items())
          + f"; 2-butanol at saturation y {y_sba:.5f} = {y_sba * sum(n['S36'].values()) / (n['S34'].get('SBA', 0) + n['S24']['SBA']):.5f} of what enters"
          + f" (flowsheet y {n['S36'].get('SBA', 0) / sum(n['S36'].values()):.5f})")
    in_mek, in_w = n["S39"]["MEK"] + c204["d"] * c204["y_d"], n["S39"]["H2O"] + c204["d"] * (1 - c204["y_d"])
    print(f"C-204: least reboiler duty {c204['q_min']:.2f} kW (overhead at most {c204['y_max']:.3f} mol butanone per mol; pinch {c204['pinch']:.2f} kW), design {c204['reb']:.2f} kW; feed {c204['f']:.4f} kmol/h, "
          f"overhead {c204['d']:.4f} kmol/h of {c204['y_d']:.4f} mol butanone per mol at {c204['t_d']:.1f} K, top tray x {c204['x_1']:.4f}")
    p37, eq37 = decanter_pressures(), decanter_vent(n["S39"]["BUT"], pres["S37"])
    y37 = {c: v / sum(n["S37"].values()) for c, v in n["S37"].items()}
    print(f"V-202 vent at {DECANTER_K} K and {pres['S37']:.0f} kPa(a): equilibrium partial pressures MEK {p37['MEK']:.3f}, H2O {p37['H2O']:.3f} kPa; "
          f"flowsheet {y37['MEK'] * pres['S37']:.3f}, {y37['H2O'] * pres['S37']:.3f} kPa")
    print("C-204 and the decanter as recoveries for flowsheet.yaml: "
          f"C204 ovh MEK {c204['d'] * c204['y_d'] / (c204['f'] * c204['x_f']):.6f}, H2O {c204['d'] * (1 - c204['y_d']) / (c204['f'] * (1 - c204['x_f'])):.6f}; "
          f"C201 aq MEK {c204['f'] * c204['x_f'] / in_mek:.7f}, H2O {c204['f'] * (1 - c204['x_f']) / in_w:.6f}; "
          f"vent MEK {eq37['MEK'] / in_mek:.8f}, H2O {eq37['H2O'] / in_w:.7f}")
    print(f"C-201: net distillate {c201['net']:.2f} kmol/h (S40 and the vent), water-rich layer {sum(n['S46'].values()):.2f} kmol/h, least overhead vapour {c201['v_min']:.1f}, used {c201['v']:.1f} kmol/h "
          f"({c201['boilup']:.3f} of the bottoms), {c201['y_w']:.3f} mol water per mol (ketone-rich layer {1 - c201['x_org']:.3f}), pinch x {c201['x_pinch']:.4f}, feed x {c201['x_f']:.4f}, top {c201['t_top']:.1f} K; "
          f"decanter layers x(butanone) {c201['x_org']:.3f} / {c201['x_aq']:.3f}")
    print(f"C-202: Rmin {r202min:.3f} (pinch x {x202:.4f}), reflux {r202:.3f}; C-203: Rmin {r203min:.3f} (pinch x {x203:.4f}), reflux {r203:.3f}")
    print(f"H-201: fuel {n_ch4:.3f} kmol/h, fired {fired:.1f} kW (LHV), casing {CASING_LOSS * fired:.1f} kW, stack {t_stack:.2f} K, "
          f"flue gas leaving the radiant section {t_bridge:.0f} K, efficiency {(q11 + q12) / fired:.3f}")
    # R-201 against equilibrium
    t, p = temp["S30"], pres["S30"] / 100.0
    dg = sum(s * (h_ig(c, t) - t * s_ig(c, t)) for c, s in (("MEK", 1), ("H2", 1), ("SBA", -1)))
    k_dh = math.exp(-dg / (R * t))
    f29 = n["S29"]
    tot0, s0, m0 = sum(f29.values()), f29["SBA"], f29.get("MEK", 0.0)
    x_eq = brentq(lambda x: (m0 + s0 * x) * s0 * x * p / (s0 * (1 - x) * (tot0 + s0 * x)) - k_dh, 0.01, 0.99999)
    x_des = 1 - n["S30"]["SBA"] / s0
    print(f"R-201: K {k_dh:.2f} bar at {t} K; equilibrium conversion {x_eq:.4f} at {pres['S30']} kPa(a) with the feed's butanone, design {x_des:.4f}")
    # R-101 against equilibrium: fugacities by Peng-Robinson, water at saturation, isomers of butene in equilibrium
    t = temp["S9"]
    k_iso = []
    for h, s, cp in ((-30.0, 307.88, [3.05781, 0.0151478, 5.34005e-05, -8.90664e-08, 4.24742e-11]),
                     (-11180.0, 296.48, COMPS["BUT"]["ideal_gas"]["cp_R"]),
                     (-7330.0, 301.17, [4.06788, 0.00259948, 8.61909e-05, -1.25128e-07, 5.73409e-11])):
        COMPS["ISO"] = {"ideal_gas": {"dHf_298": h, "S_298": s, "cp_R": cp}}  # 1-, trans-2-, cis-2-butene (chemicals 1.5.2)
        dg = sum(v * (h_ig(c, t) - t * s_ig(c, t)) for c, v in (("SBA", 1), ("ISO", -1), ("H2O", -1)))
        k_iso.append(math.exp(-dg / (R * t)))
    k_hyd = 1.0 / sum(1.0 / k for k in k_iso)
    ids, eos = pr(n["S9"], t, pres["S9"])
    phi = dict(zip(ids, getattr(eos, "phis_" + root(eos))))
    psat = chem("H2O").VaporPressure(t)
    f_w = 0.96 * psat / 1e5 * math.exp(1.97e-5 * (pres["S9"] * 1000 - psat) / (R * t))  # liquid water, bar
    q_hyd = n["S9"]["SBA"] * phi["SBA"] / (n["S9"]["BUT"] * phi["BUT"] * f_w)
    print(f"R-101: K {k_hyd:.5f} 1/bar over the equilibrated n-butenes at {t} K; reaction quotient {q_hyd:.5f}, {q_hyd / k_hyd:.2f} of equilibrium; "
          f"conversion per pass {1 - n['S9']['BUT'] / n['S8']['BUT']:.4f}, over the plant {1 - n['S18']['BUT'] / n['S4']['BUT']:.4f}")
    # lower heating values, kJ/kg (water as vapour)
    lhv = {c: h_ig(c, T0) - f[0] * h_ig("CO2", T0) - f[1] / 2 * h_ig("H2O", T0)
           for c, f in {"SBA": (4, 10), "MEK": (4, 8), "H2O": (0, 2), "BUT": (4, 8), "DBE": (8, 18), "C8K": (8, 16), "H2": (0, 2)}.items()}
    for sid, liquid in (("S44", True), ("S38", False), ("S51", True)):
        heat = sum(v * (lhv[c] - (hvap(c, T0) if liquid else 0.0)) for c, v in n[sid].items())
        print(f"LHV {sid}: {heat / mass[sid]:.0f} kJ/kg, {heat / 3600:.0f} kW, {mass[sid] / product:.4f} kg/kg")
    per = {"MP steam": q4 + q22, "LP steam": q9 + q17 + q19 + q24, "natural gas LHV": fired, "electricity": sum(powers.values()),
           "cooling water": q1 + q3 + q5 + q6 + q7 + q14 + q18 + q20 + q21 + q23 + q25, "chilled water": q8 + q15}
    print("kWh per kg of product: " + ", ".join(f"{k} {v / product:.4f}" for k, v in per.items())
          + "; kg/kg: " + ", ".join(f"{s} {mass[s] / product:.5f}" for s in ("S1", "S2", "S3", "S5", "S18", "S38", "S40", "S51", "S60", "S62")))
    print(f"2-butanol made {(n['S9']['SBA']) * 74.122 / product:.4f} kg/kg; hydrogen in S38 {n['S38']['H2'] * 2.0159 / product:.5f} kg/kg")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
