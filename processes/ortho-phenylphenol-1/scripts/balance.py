"""What core cannot calculate in the 2-phenylphenol plant (DESIGN.md D-009).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
fresh cyclohexanone and the combustion air (design specifications), the two conversion reactors
R101 and R301, the burners H301, the component separators D102, V102, C201, C202, V301, C401,
C402 and X401, the two splits and the two recycles (tears S2 and S14). It also writes R101's reaction duty
(Q2) and H301's casing loss (Q16, the residual of the heater's energy balance). This script reads
the propagated streams and gives what core has no model for:

- the temperatures of the column products (bubble points at the column pressures), of the three
  mixers (adiabatic, M101, M102 and M501) and of the compressor discharge;
- the duties of the feed preheater (Q1), the dehydration take-off of R-101 (Q17) and its
  condenser E-102 (Q18), the four columns' condensers and reboilers (Q3 to Q6, Q10 to Q13), the
  dimer vaporiser and superheater (Q7), the effluent condenser (Q9), the two sides of the melt
  crystalliser -- the crystallisation cooling Q14 and the remelting heat Q19, which are separate
  duties on separate utilities and are never netted against each other (D-007) -- and the flaker
  (Q15), and the shaft powers P1 to P4;
- the duty Q8 that the heater puts into the reactor tubes: the ideal-gas enthalpy of S16 less
  S15 with the formation enthalpies of process/materials.yaml, which is what core's own
  conversion duty of R301 is. The heater's energy balance needs it as a given number, so the
  flowsheet takes it from here and core's R301 model checks it (core ADR 0059).

It stops with an error when the reactor's gas streams S13, S15 or S16, whose enthalpies are taken
as those of a gas, are not entirely vapour in the Raoult flash at their own temperature and
pressure (D-006), and prints their dew points and superheat.

It also stops when a column's `recovery:` sends less of a component overhead than of one that is
less volatile over the whole column (D-007).

It also prints, as cross-checks that no flowsheet value depends on:

- the Raoult flash of S17 at 353.15 K and 110 kPa(a), the basis of V301's ASSUMED `recovery:`,
  and the ideal-solution freezing point of the crude it leaves behind, which is what sets that
  353.15 K: the crude is 89.7 mol% 2-phenylphenol and would crystallise at 326 K (D-007);
- the Raoult flash of S6 at the reactor's own 453.15 K and 250 kPa(a), the basis of D102's
  ASSUMED `recovery:` (the organics the dehydration vapour carries per mol of water), and the
  bubble point of S6 at 250 kPa(a), which says the reactor liquid boils at 453 K (D-004);
- the minimum stages (Fenske) and minimum reflux (Underwood) of the four vacuum columns at
  constant relative volatility, the basis of the reflux ratios used for their duties, with the
  thermal condition q in which each feed stream really arrives (no feed heater or cooler is
  modelled, so its enthalpy is the one at the feed stream's own temperature), and the
  temperature difference each reboiler has against the HP steam;
- the overhead shares of the columns' non-key components in the flowsheet and in the Fenske
  distribution on the keys, the basis of C402's dibenzofuran share (D-007);
- the fired heat of the fuel share of the net gas (lower heating value) against the heater's
  absorbed duty, which is how the split SP302 was sized;
- the mass, carbon, hydrogen and oxygen balances of the whole plant, and its energy balance,
  which stops the script when it is open by more than 1 kW beyond the two known enthalpy bases of
  R-101 (core's duty takes the liquid as an ideal gas) and E-302 (O-14).

Model and its limits (DESIGN.md D-009, D-011): ideal gas from the formation enthalpies and
fitted heat capacities of process/materials.yaml (reference: ideal gas at 298.15 K, the
flowsheet's `enthalpy_reference`); a liquid is the ideal gas less thermo 0.6.1's heat of
vaporization at its temperature; phase equilibrium is Raoult's law on thermo 0.6.1's vapour
pressures, with no activity coefficients (the mixture is one ketone, two phenols and their
hydrocarbons, so the deviations are moderate but real, and the water/cyclohexanone pair is not
ideal at all: the decanter V-102 is a specified split, not a calculated one). The condensation
heavies TRI have no measured data at all: their vapour pressure and heat of vaporization are
estimated from the boiling point and the critical constants of process/materials.yaml (Riedel
at the boiling point, Watson exponent 0.38, Clausius-Clapeyron), as is their heat capacity.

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
R = 8.314462618
CAS = {"CHN": "108-94-1", "DIM": "1502-22-3", "OPP": "90-43-7", "DBF": "132-64-9",
       "CHP": "119-42-6", "BIP": "92-52-4", "H2O": "7732-18-5"}
NONCOND = ("H2", "N2", "O2", "CO2")
# the lumped condensation heavies: no measured data, estimated from materials.yaml (D-005)
TRI_TB, TRI_TC, TRI_PC = 620.0, 900.0, 2200.0

# design choices (DESIGN.md D-004 to D-010), ASSUMED unless a source is named
P_COL = {  # (top kPa(a), bottom kPa(a))
    "C201": (20.0, 30.0), "C202": (2.5, 4.0), "C401": (8.0, 12.0), "C402": (3.0, 6.0),
}
# (light key, heavy key, top stream, bottom stream, feed stream)
COLS = {
    "C201": ("CHN", "DIM", "S9", "S10", "S8"),
    "C202": ("DIM", "TRI", "S11", "S12", "S10"),
    "C401": ("BIP", "OPP", "S26", "S27", "S19"),
    "C402": ("OPP", "CHP", "S28", "S29", "S27"),
}
RMIN_FACTOR = 1.3      # reflux over the minimum (D-005, D-007)
PUMP_EFF = 0.65        # pump and motor (D-010)
COMP_EFF, COMP_MECH = 0.75, 0.95   # K-301 isentropic and mechanical (D-010)
HPS_TSAT = 523.5       # K, saturation of HP steam 4000 kPa(a) (D-010)
# V-301 (D-006): 353.15 K, not 313.15 K. The crude it drops out is 89.7 mol% 2-phenylphenol and
# freezes at about 326 K (ideal solubility on the heat of fusion of chemicals 1.5.2, printed as
# crude_freezing_T_K), so the separator, its condenser E-302 and the line to C-401 are held 27 K
# above that.
T_FLASH, P_FLASH = 353.15, 110.0
T_REACT, P_REACT = 453.15, 250.0   # R-101 and its dehydration take-off D-102 (D-004)
# E-301 outlet (D-006): 14 K above the dew point of the undiluted dimer at S13's 150 kPa(a). The
# reactor's enthalpy (h_gas of S13, S15 and S16) holds only for a dry gas; main() refuses a wet one.
T_VAP = 573.15
VAPOUR_STREAMS = ("S13", "S15", "S16")
T_DECANT = 313.15     # K, the dehydration condensate decanted in V-102 (D-004)
T_PROD_MELT = 343.15   # K, the crystallizate remelted (D-007)
T_MOTHER = 318.15      # K, the last stage's mother liquor (D-007)
T_FLAKE = 313.15       # K, the flakes (D-007)
T_STACK = 523.15       # K, flue gas at the stack (D-008)

COMPS: dict = {}
_CHEM: dict = {}


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mats = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    return fs, {c["id"]: c for c in mats["components"]}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical
        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def kmol(state: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * COMPS[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / COMPS[c]["molar_mass"] for c, v in x.items()}


def h_ig(c: str, t: float, formation: bool = True) -> float:
    ig = COMPS[c]["ideal_gas"]
    a = ig["cp_R"]
    sens = R * sum(a[i] / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i in range(len(a)))
    return sens + (ig["dHf_298"] if formation else 0.0)


def hvap_tri(t: float) -> float:
    """Heat of vaporization of the lumped heavies, kJ/kmol (Riedel at Tb, Watson to T)."""
    tbr = TRI_TB / TRI_TC
    h_tb = 1.093 * R * TRI_TB * (math.log(TRI_PC / 100.0) - 1.013) / (0.930 - tbr)
    return h_tb * ((1 - t / TRI_TC) / (1 - tbr)) ** 0.38


def hvap(c: str, t: float) -> float:
    if c == "TRI":
        return hvap_tri(t)
    if c in NONCOND:
        return 0.0
    tc = COMPS[c]["critical"]["Tc"]
    return chem(c).EnthalpyVaporization(min(t, 0.999 * tc)) / 1000.0 * 1000.0


def psat(c: str, t: float) -> float:
    """Vapour pressure, kPa."""
    if c in NONCOND:
        return 1.0e9
    if c == "TRI":
        h = hvap_tri(TRI_TB)
        return 101.325 * math.exp(-h / R * (1.0 / t - 1.0 / TRI_TB))
    return chem(c).VaporPressure.T_dependent_property(t) / 1000.0


def raoult_flash(n: dict[str, float], t: float, p: float) -> dict[str, float]:
    """Share of each component that leaves in the gas of an isothermal Raoult flash.

    From the same Rachford-Rice solution as flash_tp, so that it stays right when most of a
    component vaporises (a successive-substitution form of this loses the water at 353 K).
    """
    f = flash_tp(n, t, p)
    tot = sum(n.values())
    return {c: min(f["V"] * f["y"][c] * tot / v, 1.0) if v else 0.0 for c, v in n.items()}


def freezing_point(n: dict[str, float], c: str) -> float:
    """Ideal-solution saturation temperature of component c in the liquid mixture n, K.

    ln x = -dHfus/R (1/T - 1/Tm): the temperature at which the first crystals of c appear
    (an ideal-solution estimate; no measured solid-liquid data was used, D-007).
    """
    from chemicals.phase_change import Hfus
    x = n[c] / sum(n.values())
    h = Hfus(CASRN=CAS[c])
    return 1.0 / (1.0 / COMPS[c]["melting_point"] - R * math.log(x) / h)


def flash_tp(n: dict[str, float], t: float, p: float) -> dict:
    """Isothermal Raoult flash (Rachford-Rice) of a condensable mixture: vapour fraction and y."""
    tot = sum(n.values())
    z = {c: v / tot for c, v in n.items()}
    k = {c: psat(c, t) / p for c in z}
    lo, hi = 0.0, 1.0
    for _ in range(300):
        v = 0.5 * (lo + hi)
        if sum(z[c] * (k[c] - 1.0) / (1.0 + v * (k[c] - 1.0)) for c in z) > 0:
            lo = v
        else:
            hi = v
    v = 0.5 * (lo + hi)
    y = {c: z[c] * k[c] / (1.0 + v * (k[c] - 1.0)) for c in z}
    return {"V": v, "y": y, "ratio": {c: y[c] / y["H2O"] for c in y} if y.get("H2O") else {}}


def h_liq(n: dict[str, float], t: float, formation: bool = False) -> float:
    """Liquid enthalpy, kW."""
    return sum(v * (h_ig(c, t, formation) - hvap(c, t)) for c, v in n.items()) / 3600.0


def h_gas(n: dict[str, float], t: float, formation: bool = False) -> float:
    return sum(v * h_ig(c, t, formation) for c, v in n.items()) / 3600.0


def bubble(n: dict[str, float], p: float, lo: float = 250.0, hi: float = 750.0) -> float:
    tot = sum(n.values())
    x = {c: v / tot for c, v in n.items()}

    def f(t):
        return sum(x[c] * psat(c, t) for c in x) - p

    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def dew(n: dict[str, float], p: float, lo: float = 250.0, hi: float = 750.0) -> float:
    """Raoult dew point of the gas mixture n at p, K: sum(y p / psat) = 1."""
    tot = sum(n.values())
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if sum(v / tot * p / psat(c, mid) for c, v in n.items()) > 1.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def mix_temperature(parts, p, liquid=True):
    """Adiabatic mixing temperature of (kmol dict, T) parts, by enthalpy."""
    h = sum((h_liq if liquid else h_gas)(n, t, formation=True) for n, t in parts)
    total = {}
    for n, _ in parts:
        for c, v in n.items():
            total[c] = total.get(c, 0.0) + v
    lo, hi = 250.0, 900.0
    fn = h_liq if liquid else h_gas
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if fn(total, mid, formation=True) > h:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi), total


def feed_condition(f, t_feed, p_feed):
    """The feed's thermal condition q at the feed tray, and the state it enters in.

    The liquid f arrives at t_feed and is let down to p_feed at constant enthalpy. Above its
    bubble point there it flashes (q = 1 less the vapour fraction of the adiabatic flash); below
    it, the subcooled liquid condenses vapour from the stripping section (q > 1 by its sensible
    heat over its heat of vaporisation at the bubble point).
    """
    h_f = h_liq(f, t_feed, True)
    t_bub = bubble(f, p_feed)
    h_bub = h_liq(f, t_bub, True)
    if h_f <= h_bub:
        lam = sum(v * hvap(c, t_bub) for c, v in f.items()) / 3600.0
        return {"q": 1.0 + (h_bub - h_f) / lam, "t_bubble": t_bub, "t_flash": t_feed}
    tot = sum(f.values())

    def flashed(t):
        fl = flash_tp(f, t, p_feed)
        vap = {c: min(fl["V"] * fl["y"][c] * tot, v) for c, v in f.items()}
        return fl["V"], h_gas(vap, t, True) + h_liq({c: v - vap[c] for c, v in f.items()}, t, True)

    lo, hi = t_bub, t_feed          # the flash cools: the outlet lies between the two
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if flashed(mid)[1] > h_f:
            hi = mid
        else:
            lo = mid
    t = 0.5 * (lo + hi)
    return {"q": 1.0 - flashed(t)[0], "t_bubble": t_bub, "t_flash": t}


def split_check(name, S, t_top, t_bot):
    """Refuse a column split that contradicts the volatilities, and give the Fenske shares.

    A component more volatile than another at the top, at the bottom and at their mean cannot
    have the smaller overhead share. The Fenske distribution d/b = (d/b)_hk alpha^N on the
    column's two keys, at the mean and at the bottoms volatilities, says what a non-key does
    (D-007).
    """
    lk, hk, top, bot, feed = COLS[name]
    share = {c: S[top].get(c, 0.0) / (S[top].get(c, 0.0) + S[bot].get(c, 0.0)) for c in S[feed]}
    t_m = 0.5 * (t_top + t_bot)
    for a in share:
        for b in share:
            alpha = min(psat(a, t) / psat(b, t) for t in (t_top, t_m, t_bot))
            if alpha > 1.0 and share[a] < share[b] - 1e-4:
                raise SystemExit(f"{name}: {a} is at least {alpha:.2f} times as volatile as {b} "
                                 f"throughout, but its overhead share {share[a]:.4f} is below "
                                 f"{share[b]:.4f} (D-007)")

    def fenske(t):
        r_hk = share[hk] / (1.0 - share[hk])
        n = (math.log(share[lk] / (1.0 - share[lk]) / r_hk)
             / math.log(psat(lk, t) / psat(hk, t)))
        r = {c: r_hk * (psat(c, t) / psat(hk, t)) ** n for c in share if c not in (lk, hk)}
        return {c: round(v / (1.0 + v), 6) for c, v in r.items()}

    return {"flowsheet": {c: round(v, 6) for c, v in share.items() if c not in (lk, hk)},
            "fenske_mean": fenske(t_m), "fenske_bottoms": fenske(t_bot)}


def column(name, S, T, P):
    """Fenske / Underwood check and the duties of a two-product column.

    The feed enters with the enthalpy of the stream the flowsheet delivers (its own temperature,
    no feed heater or cooler in between, D-009), in the reboiler's balance and in Underwood's q.
    """
    lk, hk, top, bot, feed = COLS[name]
    ptop, pbot = P_COL[name]
    d, b, f = S[top], S[bot], S[feed]
    t_top, t_bot, t_feed = T[top], T[bot], T[feed]
    # h_liq below is only right for a feed that arrives as a liquid at its line pressure
    if bubble(f, P[feed]) < t_feed - 0.01:
        raise SystemExit(f"{feed}, the feed of {name}, is taken as a liquid but is above its "
                         f"bubble point at {t_feed:.2f} K and {P[feed]} kPa(a) (D-009)")
    cond = feed_condition(f, t_feed, 0.5 * (ptop + pbot))
    # relative volatility at the mean of the end temperatures
    t_m = 0.5 * (t_top + t_bot)
    alpha = {c: psat(c, t_m) / psat(hk, t_m) for c in set(list(d) + list(b))}
    xd = {c: d.get(c, 0.0) / sum(d.values()) for c in alpha}
    xb = {c: b.get(c, 0.0) / sum(b.values()) for c in alpha}
    xf = {c: f.get(c, 0.0) / sum(f.values()) for c in alpha}
    nmin = (math.log((xd[lk] / max(xd[hk], 1e-12)) * (xb[hk] / max(xb[lk], 1e-12)))
            / math.log(alpha[lk]))
    # Underwood with the feed's own q: sum(alpha xf / (alpha - theta)) = 1 - q. A flashed feed
    # raises the minimum reflux; a subcooled one would lower it, and no credit is taken for that
    # (C-401's would fall to 0.03, a reflux too small to wet a column), so q is capped at 1 here.
    # The reboiler's balance below always carries the feed's whole enthalpy (D-009).
    q_uw = min(cond["q"], 1.0)
    keys = [c for c in alpha if xf[c] > 1e-9 and alpha[c] > 0]
    lo, hi = 1.0 + 1e-9, alpha[lk] - 1e-9
    for _ in range(300):
        th = 0.5 * (lo + hi)
        s = sum(alpha[c] * xf[c] / (alpha[c] - th) for c in keys if abs(alpha[c] - th) > 1e-12)
        if s > 1.0 - q_uw:
            hi = th
        else:
            lo = th
    theta = 0.5 * (lo + hi)
    rmin = sum(alpha[c] * xd[c] / (alpha[c] - theta) for c in keys
               if abs(alpha[c] - theta) > 1e-12) - 1.0
    rmin = max(rmin, 0.0)
    reflux = RMIN_FACTOR * rmin
    # condenser: the distillate and its reflux condensed at the top temperature
    lam = sum(xd[c] * hvap(c, t_top) for c in xd)
    qc = sum(d.values()) * (1.0 + reflux) * lam / 3600.0
    # reboiler from the column's energy balance on the enthalpy the feed stream brings
    qr = qc + h_liq(d, t_top, True) + h_liq(b, t_bot, True) - h_liq(f, t_feed, True)
    return {"nmin": nmin, "rmin": rmin, "reflux": reflux, "theta": theta,
            "alpha_lk": alpha[lk], "qc": qc, "qr": qr, "t_feed": t_feed,
            "feed_q": cond["q"], "feed_bubble_T": cond["t_bubble"], "feed_tray_T": cond["t_flash"],
            "dT_steam": HPS_TSAT - t_bot}


def main() -> None:
    global COMPS
    fs, COMPS = load()
    st = {s["id"]: s["state"]["design"] for s in fs["streams"] if "state" in s}
    S = {k: kmol(v) for k, v in st.items() if "composition" in v}
    P = {k: v["pressure"]["value"] for k, v in st.items() if "pressure" in v}
    mw = lambda n: sum(v * COMPS[c]["molar_mass"] for c, v in n.items())

    T = {"S1": 298.15, "S5": 453.15, "S6": 453.15, "S7": 313.15,
         "S34": T_REACT, "S35": T_REACT, "S36": T_DECANT, "S37": T_DECANT,
         "S13": T_VAP, "S16": 633.15, "S17": T_FLASH, "S18": T_FLASH, "S19": T_FLASH,
         "S20": T_FLASH, "S21": T_FLASH, "S22": T_FLASH, "S23": T_FLASH, "S24": 298.15,
         "S25": T_STACK, "S30": T_PROD_MELT, "S31": T_MOTHER, "S32": T_FLAKE}
    # column product temperatures: bubble points at the column pressures
    for name, (lk, hk, top, bot, feed) in COLS.items():
        T[top] = bubble(S[top], P_COL[name][0])
        T[bot] = bubble(S[bot], P_COL[name][1])
    # the recycle leaves C-201 at its bubble point and is pumped
    T["S2"] = T["S9"]
    # and so does the dimer leave C-202, pumped by P-301 to the vaporiser (D-006)
    T["S38"] = T["S11"]
    T["S3"], _ = mix_temperature([(S["S1"], T["S1"]), (S["S2"], T["S2"])], P["S3"])
    T["S4"] = T["S3"]
    # K-301: adiabatic compression of an ideal gas with the mixture's cp at the inlet
    n20 = S["S20"]
    cp = sum(n20[c] * R * sum(COMPS[c]["ideal_gas"]["cp_R"][i] * T_FLASH ** i
                              for i in range(len(COMPS[c]["ideal_gas"]["cp_R"])))
             for c in n20) / sum(n20.values())
    k = cp / (cp - R)
    pr = P["S14"] / P["S20"]
    T["S14"] = T_FLASH * (1.0 + (pr ** ((k - 1) / k) - 1.0) / COMP_EFF)
    T["S15"], _ = mix_temperature([(S["S13"], T["S13"]), (S["S14"], T["S14"])], P["S15"],
                                  liquid=False)
    # the gas enthalpies below are only right for a dry gas: check it on the entry's own flash
    vapour = {s: flash_tp(S[s], T[s], P[s])["V"] for s in VAPOUR_STREAMS}
    dew_T = {s: dew(S[s], P[s]) for s in VAPOUR_STREAMS}
    for s in VAPOUR_STREAMS:
        if vapour[s] < 1.0 - 1e-9:
            raise SystemExit(f"{s} is taken as a gas but is {vapour[s]:.1%} vapour at {T[s]:.2f} K "
                             f"and {P[s]} kPa(a) (dew point {dew_T[s]:.2f} K, D-006)")
    # M-102: the reactor's liquid draw meets the decanted organic phase (D-004)
    T["S8"], _ = mix_temperature([(S["S35"], T["S35"]), (S["S37"], T["S37"])], P["S8"])
    T["S33"], _ = mix_temperature([(S["S12"], T["S12"]), (S["S26"], T["S26"]),
                                   (S["S29"], T["S29"]), (S["S31"], T["S31"])], P["S33"])

    q = {}
    q["Q1"] = h_liq(S["S5"], T["S5"], True) - h_liq(S["S4"], T["S4"], True)
    # D-102, the dehydration take-off: the heat the reactor's jacket must add on top of the
    # reaction heat to raise the vapour S34 and leave the liquid draw S35 behind, and E-102,
    # which condenses that vapour and cools it to the decanter's 313 K (D-004).
    q["Q17"] = (h_gas(S["S34"], T["S34"], True) + h_liq(S["S35"], T["S35"], True)
                - h_liq(S["S6"], T["S6"], True))
    q["Q18"] = h_gas(S["S34"], T["S34"], True) - h_liq(S["S36"], T["S36"], True)
    splits = {n: split_check(n, S, T[c[2]], T[c[3]]) for n, c in COLS.items()}
    cols = {name: column(name, S, T, P) for name in COLS}
    q["Q3"], q["Q4"] = cols["C201"]["qr"], cols["C201"]["qc"]
    q["Q5"], q["Q6"] = cols["C202"]["qr"], cols["C202"]["qc"]
    q["Q10"], q["Q11"] = cols["C401"]["qr"], cols["C401"]["qc"]
    q["Q12"], q["Q13"] = cols["C402"]["qr"], cols["C402"]["qc"]
    q["Q7"] = h_gas(S["S13"], T["S13"], True) - h_liq(S["S38"], T["S38"], True)
    q["Q8"] = h_gas(S["S16"], T["S16"], True) - h_gas(S["S15"], T["S15"], True)
    # E-302: the effluent cooled to 40 C; everything but the permanent gases condenses
    liq17 = {c: v for c, v in S["S17"].items() if c not in NONCOND}
    gas17 = {c: v for c, v in S["S17"].items() if c in NONCOND}
    h17 = h_liq(liq17, T["S17"], True) + h_gas(gas17, T["S17"], True)
    q["Q9"] = h_gas(S["S16"], T["S16"], True) - h17
    # X-401 and FL-401 carry the heat of fusion of the product explicitly. The crystals leave the
    # last stage at T_MOTHER as a solid, are remelted at T_PROD_MELT and are frozen again on the
    # flaker belt, so three duties on three sides and none of them is netted against another
    # (D-007): Q14 cooling water, Q19 HP steam, Q15 cooling water.
    from chemicals.phase_change import Hfus
    hfus = {c: Hfus(CASRN=CAS[c]) or 0.0 for c in S["S30"] if c in CAS}
    tm = COMPS["OPP"]["melting_point"]
    h_fusion = sum(S["S30"][c] * hfus[c] for c in hfus) / 3600.0        # kW
    cpl = sum(S["S30"][c] * chem(c).HeatCapacityLiquid.T_dependent_property(0.5 * (T_PROD_MELT + tm))
              for c in S["S30"] if c in CAS)
    cps_melt = sum(S["S30"][c] * chem(c).HeatCapacitySolid.T_dependent_property(0.5 * (tm + T_MOTHER))
                   for c in S["S30"] if c in CAS)
    cps = sum(S["S30"][c] * chem(c).HeatCapacitySolid.T_dependent_property(0.5 * (tm + T_FLAKE))
              for c in S["S30"] if c in CAS)
    # the crystals as a solid at the last stage's temperature: the melt at its melting point,
    # less the heat of fusion, less the solid's sensible heat down to T_MOTHER
    h_crystals = (h_liq(S["S30"], tm, True) - h_fusion
                  - cps_melt * (tm - T_MOTHER) / 3600.0)
    # X-401, cooling water: the feed cooled from C-402's condenser temperature to the last
    # stage's, the crystallised product frozen and the mother liquor left behind
    q["Q14"] = h_liq(S["S28"], T["S28"], True) - h_crystals - h_liq(S["S31"], T["S31"], True)
    # X-401, HP steam: the drawn crystals warmed to the melting point, melted and the melt
    # brought to T_PROD_MELT. No heat recovery from Q14 is claimed: that heat is rejected at
    # 318 K, below the 331 K melting point, so it cannot drive this remelt (D-007, O-10).
    q["Q19"] = h_liq(S["S30"], T["S30"], True) - h_crystals
    # FL-401: the melt cooled to its freezing point, frozen and cooled to 313 K
    q["Q15"] = (cpl * (T_PROD_MELT - tm) + sum(S["S30"][c] * hfus[c] for c in hfus)
                + cps * (tm - T_FLAKE)) / 3600.0
    # pumps and the compressor
    def vdot(sid):
        # kmol/h x 1000 mol/kmol x m3/mol = m3/h
        # (Vml at 298.15 K; the lumped heavies have no data and are left out)
        return sum(1000.0 * S[sid][c] * chem(c).Vml for c in S[sid] if c in CAS)
    q["P1"] = vdot("S3") * (P["S4"] - P["S3"]) / 3600.0 / PUMP_EFF
    q["P2"] = vdot("S9") * (P["S2"] - P["S9"]) / 3600.0 / PUMP_EFF
    q["P3"] = (h_gas(n20, T["S14"], True) - h_gas(n20, T_FLASH, True)) / COMP_MECH
    q["P4"] = vdot("S11") * (P["S38"] - P["S11"]) / 3600.0 / PUMP_EFF

    # ---- cross-checks (printed only)
    flash = raoult_flash(S["S17"], T_FLASH, P_FLASH)
    # the basis of D-102's ASSUMED split: the vapour a Raoult flash of the reactor effluent
    # raises at the reactor's own temperature and pressure (D-004)
    dehy = flash_tp(S["S6"], T_REACT, P_REACT)
    lhv = {"H2": 241822.0, "CHN": 3343854.0, "OPP": 5947798.0, "BIP": 6112198.0}
    fired = sum(S["S22"].get(c, 0.0) * lhv[c] for c in lhv) / 3600.0
    absorbed = q["Q7"] + q["Q8"]
    available = (h_gas(S["S22"], T_FLASH, True) + h_gas(S["S24"], 298.15, True)
                 - h_gas(S["S25"], T_STACK, True))
    stack = fired - available
    q["Q16"] = available - absorbed   # casing loss, the residual of the heater's balance
    # the energy balance of the whole plant: every feed, product and utility at the gate. A step
    # whose duty starts from another enthalpy than its feed stream brings shows up here (D-009).
    cw_total = st["Q2"]["duty"]["value"] + sum(
        q[k] for k in ("Q18", "Q4", "Q6", "Q9", "Q11", "Q13", "Q14", "Q15"))
    steam_total = sum(q[k] for k in ("Q1", "Q17", "Q3", "Q5", "Q10", "Q12", "Q19"))
    e_in = (h_liq(S["S1"], T["S1"], True) + h_gas(S["S24"], T["S24"], True) + steam_total
            + q["P1"] + q["P2"] + q["P3"] + q["P4"])
    e_out = (h_liq(S["S7"], T["S7"], True) + h_gas(S["S23"], T["S23"], True)
             + h_gas(S["S25"], T["S25"], True) + h_liq(S["S33"], T["S33"], True)
             + h_liq(S["S30"], T["S30"], True) - q["Q15"] + cw_total + q["Q16"])
    # two known differences of enthalpy basis, not hidden and not corrected here (O-14): core's
    # conversion duty Q2 takes R-101's liquid as an ideal gas, and Q9 condenses the small share of
    # condensables that leaves V-301 with the gas
    e_known = {
        "R101": st["Q2"]["duty"]["value"] - (h_liq(S["S5"], T["S5"], True)
                                             - h_liq(S["S6"], T["S6"], True)),
        "E302": h_gas(S["S18"], T["S18"], True) + h_liq(S["S19"], T["S19"], True) - h17,
    }
    e_open = e_out - e_in - sum(e_known.values())
    if abs(e_open) > 1.0:
        raise SystemExit(f"the plant's energy balance is open by {e_open:.2f} kW (D-009)")
    import re as _re

    def atoms(formula):
        out = {}
        for el, n in _re.findall(r"([A-Z][a-z]?)(\d*)", formula):
            if el:
                out[el] = out.get(el, 0) + (int(n) if n else 1)
        return out

    feeds = ["S1", "S24"]
    outs = ["S7", "S23", "S25", "S32", "S33"]
    bal = {}
    for el in ("C", "H", "O", "N"):
        a = sum(S[s].get(c, 0.0) * atoms(COMPS[c]["formula"]).get(el, 0)
                for s in feeds for c in S[s])
        b = sum(S[s].get(c, 0.0) * atoms(COMPS[c]["formula"]).get(el, 0)
                for s in outs for c in S[s])
        bal[el] = (a, b, (b - a) / a * 100 if a else 0.0)
    m_in = sum(mw(S[s]) for s in feeds)
    m_out = sum(mw(S[s]) for s in outs)

    prod = mw(S["S32"])
    out = {
        "streams": {sid: {"T_K": round(T[sid], 2), "P_kPa": P.get(sid),
                          "kmol_h": round(sum(S[sid].values()), 5),
                          "kg_h": round(mw(S[sid]), 3),
                          "y": {c: round(v / sum(S[sid].values()), 8) for c, v in S[sid].items()}}
                    for sid in sorted(S, key=lambda s: int(s[1:]))},
        "duties_kW": {k: round(v, 4) for k, v in q.items()},
        "columns": {n: {k: round(v, 4) for k, v in c.items()} for n, c in cols.items()},
        "checks": {
            "product_kg_h": round(prod, 2),
            "product_OPP_wt": round(S["S32"]["OPP"] * COMPS["OPP"]["molar_mass"] / prod, 6),
            "cyclohexanone_kg_per_kg": round(mw(S["S1"]) / prod, 4),
            "cyclohexanone_stoichiometric_kg_per_kg": round(2 * COMPS["CHN"]["molar_mass"]
                                                            / COMPS["OPP"]["molar_mass"], 4),
            "net_hydrogen_kg_per_kg": round(S["S23"].get("H2", 0.0) * COMPS["H2"]["molar_mass"] / prod, 5),
            "hydrogen_made_kg_per_kg": round((S["S21"].get("H2", 0.0)) * COMPS["H2"]["molar_mass"] / prod, 5),
            "hydrogen_stoichiometric_kg_per_kg": round(4 * COMPS["H2"]["molar_mass"]
                                                       / COMPS["OPP"]["molar_mass"], 5),
            "carrier_H2_per_dimer_mol": round(S["S14"].get("H2", 0.0) / S["S13"]["DIM"], 3),
            "HP_steam_kWh_per_kg": round(steam_total / prod, 4),
            "power_kWh_per_kg": round((q["P1"] + q["P2"] + q["P3"] + q["P4"]) / prod, 6),
            "cooling_water_kWh_per_kg": round(cw_total / prod, 4),
            "plant_energy_out_less_in_kW": round(e_out - e_in, 2),
            "plant_energy_known_basis_kW": {k: round(v, 2) for k, v in e_known.items()},
            "plant_energy_unexplained_kW": round(e_open, 2),
            "fired_LHV_kW": round(fired, 2),
            "heater_absorbed_kW": round(absorbed, 2),
            "heater_stack_loss_kW": round(stack, 2),
            "heater_available_kW": round(available, 2),
            "heater_casing_residual_kW": round(available - absorbed, 2),
            "heater_casing_share": round((available - absorbed) / fired, 4) if fired else None,
            "coproduct_gas_LHV_kW": round(sum(S["S23"].get(c, 0.0) * lhv[c] for c in lhv) / 3600.0, 2),
            "V301_gas_share_from_Raoult": {c: round(v, 6) for c, v in flash.items()},
            "reactor_gas_vapour_fraction": {s: round(v, 6) for s, v in vapour.items()},
            "reactor_gas_dew_point_K": {s: round(v, 2) for s, v in dew_T.items()},
            "reactor_gas_superheat_K": {s: round(T[s] - v, 2) for s, v in dew_T.items()},
            "nonkey_top_share": splits,
            "V301_T_K": T_FLASH,
            "crude_freezing_T_K": round(freezing_point(S["S19"], "OPP"), 2),
            "crude_freezing_margin_K": round(T_FLASH - freezing_point(S["S19"], "OPP"), 2),
            "crystalliser_cooling_kW": round(q["Q14"], 2),
            "crystalliser_remelt_kW": round(q["Q19"], 2),
            "R101_bubble_T_at_250_kPa": round(bubble(S["S6"], P_REACT), 2),
            "dehydration_vapour_fraction_of_S6": round(dehy["V"], 5),
            "dehydration_vapour_mol_per_mol_water": {c: round(v, 6) for c, v in dehy["ratio"].items()},
            "dehydration_take_off_share_of_S34": {c: round(S["S34"].get(c, 0.0) / v, 6)
                                                  for c, v in S["S6"].items() if v},
            "mass_in_kg_h": round(m_in, 3), "mass_out_kg_h": round(m_out, 3),
            "mass_closure_pct": round((m_out - m_in) / m_in * 100, 5),
            "element_balance_pct": {el: round(bal[el][2], 5) for el in bal},
        },
    }
    print(json.dumps(out, indent=1, default=float))
    (ROOT / "build").mkdir(exist_ok=True)
    (ROOT / "build/balance.json").write_text(json.dumps(out, indent=1, default=float))

    cited = {sid: {"temperature": T[sid]} for sid in
             ("S2", "S3", "S4", "S8", "S9", "S10", "S11", "S12", "S14", "S15", "S26", "S27",
              "S28", "S29", "S33", "S38")}
    # Q2 and Q8 are reactor duties that `cheme process propagate` itself writes; the contract
    # refuses a value given twice, so they stay out of the output.
    for k in ("Q1", "Q3", "Q4", "Q5", "Q6", "Q7", "Q9", "Q10", "Q11", "Q12", "Q13",
              "Q14", "Q15", "Q16", "Q17", "Q18", "Q19", "P1", "P2", "P3", "P4"):
        cited[k] = {"duty": q[k]}
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        Path(target).write_text(json.dumps(
            {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
             "cases": {"design": cited}}, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
