#!/usr/bin/env python3
"""Screen every distillation column of the process library for a design reflux ratio below the
minimum reflux ratio (an infeasible split), by an ideal-solution (Raoult) Underwood estimate.

WHAT IT DOES
    1. Walks ``processes/*/process/flowsheet.yaml`` and takes every step of class ``Distilling``
       (schema ``cheme schema process-flowsheet``: ``steps[]`` with ``ports``; streams run
       ``from: STEP.port`` to ``to: STEP.port`` and carry ``state.design.{pressure,temperature,
       flow,composition}``; flows are kg/h, compositions mole or mass fractions, components
       defined in ``process/materials.yaml`` with CAS and molar mass).
    2. Feed = the stream(s) into the step's material ``in`` ports; distillate = the outlets
       ``top/ovhd/dist/vap/...`` (plus a vent and a decanted aqueous draw); bottoms = the outlets
       ``bot/btm/res/...``. Steps with a side draw, a stripping or solvent feed, a gas/liquid
       absorber layout or a batch still are listed as not analysed, with the reason.
    3. The design reflux ratio is looked up wherever the entry records it, in this order:
       ``process/simulation*.yaml`` and ``pac/simulation-basis.yaml`` (keyed by the step id),
       ``equipment/datasheets/<TAG>.yaml``, the ``equipment-list.yaml`` item of the tag, and
       lines of DESIGN.md, process.yaml, design-basis.yaml and ``scripts/*.py`` that name the
       column and the word reflux. Text hits are heuristics: the matching line is printed.
    4. Vapour pressures: ``chemicals`` data tables (DIPPR 101 of Perry's table first, then the
       Poling Antoine set, then Wagner/McGarry, then the TRC extended Antoine), extrapolated
       log-linearly in 1/T outside the fitted range (flagged). Relative volatilities
       alpha_i = Psat_i / Psat_HK at the column's own temperature: the dew point of the
       distillate at the top pressure and the bubble point of the bottoms, with the geometric
       mean used for Underwood and Fenske (both end values are printed).
    5. Minimum reflux by Underwood (all components, those distributing between the keys included:
       one root per interval between the key volatilities, the largest Rmin taken; the
       distillate composition read from the product streams). The feed condition q is an
       enthalpy balance at the column's mean pressure, with the feed's enthalpy taken at its own
       T, P and vapour fraction, so a let-down through the feed valve conserves it (a subcooled
       liquid gives 1 + Cp_L (T_bubble - T) / Hvap; Cp by Rowlinson-Poling on the ideal-gas Cp
       of ``chemicals``' Poling table, Hvap from the slope of the vapour pressure; see
       ``feed_q``). Minimum stages by Fenske
       (total reflux, keys only). The bottoms bubble point is taken at the reboiler pressure
       when the entry records one.
    6. A column the entry solves stage by stage (``unit: distillation_column`` in
       ``process/simulation.yaml``, ADR 0118) is reported with its stages and reflux; when the
       screen flags it, its tier is R: the converged rigorous column outweighs this estimate, so
       its simulation results are what to check.

ALSO REPORTED
    alpha "needed": the alpha_LK/HK at which the Underwood minimum equals the recorded design
    reflux (how far the activity coefficients would have to move the volatility to rescue the
    column; a value near the Raoult alpha means a small non-ideality could, a large one means
    it cannot). "recorded Rmin (origin)": a minimum reflux the entry itself records, labelled
    simulator run, hand calculation, both or unclear from the wording around it; a minimum
    from DWSIM/Aspen rests on whatever activity-model parameters the simulator used or
    estimated (core#566), so it is NOT a reference for the Raoult number. Flags mark weak
    inputs (pressure taken from a product stream, non-condensables in the distillate where R
    may be quoted on the condensate, several reflux values found). Reflux and Rmin recorded in
    free text are heuristics: read the printed source before relying on a row.

THE LIMIT THAT MATTERS
    Everything here is RAOULT'S LAW, an ideal-solution estimate. An activity coefficient moves
    alpha, and so the minimum reflux, by a large factor in either direction (an azeotrope
    removes the separation altogether). The estimate is therefore EVIDENCE, NOT A VERDICT: a
    column flagged below minimum is a candidate, a column that passes is only an ideal-solution
    pass. Each row carries a credibility grade of Raoult for its mixture (high: hydrocarbons and
    permanent gases; medium: polar aprotic or halogenated compounds; low: water, alcohols,
    phenols, acids, amines, amides, ammonia, glycols or any known azeotropic pair) and a
    rank in which a flagged column on a near-ideal pair outranks one on a non-ideal pair.
    Report the ratio, never a bare pass/fail. The estimate's own uncertainty (property data,
    q, keys, pressure) is of the order of 10 %, so ratios under about 1.1 deserve a look too.

USAGE
    uv run --with pyyaml --with chemicals --with numpy --with scipy \\
        scripts/audit/minimum_reflux_screen.py [--processes DIR] [--only NAME ...]
        [--md OUT.md] [--csv OUT.csv] [--json OUT.json] [--verbose]

    Without --md/--csv/--json the table is printed to stdout. The script only reads the entries.

Property data: ``chemicals`` (MIT) tables; this script copies no third-party text. Underwood,
A. J. V., Chem. Eng. Prog. 44 (1948) 603; Fenske, M. R., Ind. Eng. Chem. 24 (1932) 482.
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import math
import os
import re
import sys
from dataclasses import dataclass, field, asdict

import yaml

try:
    from yaml import CSafeLoader as _Loader
except ImportError:  # pragma: no cover
    from yaml import SafeLoader as _Loader

import chemicals.vapor_pressure as _vp
from chemicals.dippr import EQ101

R_GAS = 8.314462618

# ---------------------------------------------------------------------------------------------
# Port vocabulary of the library's Distilling steps (read from the flowsheets, not guessed).
TOP_PORTS = {"top", "ovhd", "ovh", "dist", "distillate", "vap", "lights", "hcn", "overhead"}
VENT_PORTS = {"vent", "purge", "aq", "water", "decant", "off"}  # merged into the distillate
BOT_PORTS = {"bot", "btm", "bottoms", "res", "residue", "liquid", "heavies", "tails"}
FEED_PORTS = {"in", "feed", "feed1", "feed2", "in1", "in2", "crude", "liq", "vap_in", "vap_feed"}
SIDE_PORTS = {"side", "side1", "side2", "sidedraw", "lachmann"}
AGENT_PORTS = {"steam", "strip", "motive", "solvent", "regen", "n2", "lin", "ln", "vac", "reflux",
               "gox", "lox", "waste", "hot", "cold"}

# Pairs known to form azeotropes / strongly non-ideal liquids (frozenset of lower-case names
# or fragments); a small curated list, grading the pair "low" when both are present.
AZEO_FRAGMENTS = [
    ("ethanol", "water"), ("methanol", "acetone"), ("acetone", "chloroform"),
    ("isopropan", "water"), ("propan", "water"), ("butanol", "water"), ("acetic acid", "water"),
    ("formic acid", "water"), ("tetrahydrofuran", "water"), ("benzene", "cyclohexane"),
    ("benzene", "methanol"), ("ethyl acetate", "ethanol"), ("ethyl acetate", "water"),
    ("methyl acetate", "methanol"), ("hydrogen chloride", "water"), ("cyclohexane", "ethanol"),
    ("toluene", "methanol"), ("phenol", "cyclohexanone"), ("phenol", "water"),
    ("c4", "methanol"), ("butene", "methanol"), ("mtbe", "methanol"), ("acrylic acid", "water"),
    ("ethylene glycol", "water"), ("dimethylamine", "methanol"), ("ammonia", "water"),
    ("dimethylamine", "trimethylamine"), ("methylamine", "ammonia"),
    ("propylene oxide", "water"), ("ethylene oxide", "water"), ("acetaldehyde", "water"),
    ("benzene", "water"), ("toluene", "water"), ("styrene", "water"),
]
POLAR_LOW = ("water", "alcohol", "phenol", "acid", "amine", "amide", "ammonia", "glycol",
             "hydrogen fluoride", "hydrogen chloride", "hydrazine", "hydrogen peroxide",
             "sulfuric", "nitric", "phosphoric", "glycerol", "formamide", "pyrrolidone",
             "caprolactam", "sulfolane", "dmso", "sulfoxide")
POLAR_MED = ("one", "aldehyde", "acetate", "ate", "ether", "nitrile", "chloro", "bromo",
             "fluoro", "chloride", "oxide", "furan", "dioxane", "formate", "anhydride",
             "ester", "nitro", "epoxy", "sulfide", "mercaptan", "thiol", "carbon dioxide",
             "sulfur", "hydrogen sulfide", "acrylo", "acrolein", "methylal", "ketene")


# ---------------------------------------------------------------------------------------------
@dataclass
class Component:
    id: str
    name: str
    formula: str
    cas: str
    mw: float
    nbp: float = 0.0
    cls: str = "unknown"          # hydrocarbon | gas | polar-low | polar-med | other


@dataclass
class Row:
    process: str
    step: str
    tag: str = ""
    title: str = ""
    status: str = "analysed"      # analysed | not-analysed
    reason: str = ""
    design_R: float | None = None
    design_R_source: str = ""
    rmin: float | None = None
    ratio: float | None = None
    rmin_recorded: float | None = None   # a minimum the entry itself records, if any
    alpha_breakeven: float | None = None  # alpha_LK/HK at which Rmin equals the design reflux
    rmin_recorded_origin: str = "not recorded"  # simulator | hand calculation | both | unclear | not recorded
    rmin_recorded_source: str = ""
    nmin: float | None = None
    alpha_top: float | None = None
    alpha_bot: float | None = None
    alpha_used: float | None = None
    T_top: float | None = None
    T_bot: float | None = None
    P_top_kPa: float | None = None
    P_source: str = ""
    q: float | None = None
    lk: str = ""
    hk: str = ""
    keys_source: str = ""
    credibility: str = ""         # high | medium | low
    credibility_why: str = ""
    flags: list = field(default_factory=list)
    self_known: str = ""          # snippet where the entry itself discusses the minimum reflux
    rigorous: str = ""            # the entry's stage-by-stage column (ADR 0118), if any
    q_note: str = ""
    tier: int = 99
    note: str = ""


# ---------------------------------------------------------------------------------------------
# Vapour pressure from `chemicals` data tables
class Psat:
    """Psat(T) for one CAS. Every table of ``chemicals`` that holds the compound is a candidate
    source (DIPPR 101 of Perry's table, Poling Antoine, VDI PPDS Wagner, McGarry Wagner, TRC
    extended Antoine, Landolt-Boernstein Antoine); the first whose fitted range covers T is used,
    else the first available one, extrapolated log-linearly in 1/T from its range edge."""

    def __init__(self, cas: str):
        self.cas = cas
        self.sources = []   # (name, fn, tmin, tmax)
        self._build()

    @staticmethod
    def _row(tab, c):
        r = tab.loc[c]
        if getattr(r, "ndim", 1) > 1:   # duplicated index: widest fitted range
            r = r.iloc[int((r["Tmax"] - r["Tmin"]).values.argmax())] if "Tmax" in r else r.iloc[0]
        return r

    def _build(self):
        c = self.cas
        S = self.sources
        def has(name):
            try:
                return c in getattr(_vp, name).index
            except Exception:
                return False
        try:
            if has("Psat_data_Perrys2_8"):
                r = self._row(_vp.Psat_data_Perrys2_8, c)
                co = [float(r["C%d" % i]) for i in range(1, 6)]
                S.append(("DIPPR101", lambda T, co=co: EQ101(T, *co), float(r["Tmin"]), float(r["Tmax"])))
            if has("Psat_data_AntoinePoling"):
                r = self._row(_vp.Psat_data_AntoinePoling, c)
                A, B, C = float(r["A"]), float(r["B"]), float(r["C"])
                S.append(("Antoine(Poling)", lambda T, A=A, B=B, C=C: _vp.Antoine(T, A, B, C), float(r["Tmin"]), float(r["Tmax"])))
            if has("Psat_data_VDI_PPDS_3"):
                r = self._row(_vp.Psat_data_VDI_PPDS_3, c)
                Tc, Pc = float(r["Tc"]), float(r["Pc"])
                a = [float(r[k]) for k in "ABCD"]
                S.append(("Wagner(VDI PPDS)", lambda T, Tc=Tc, Pc=Pc, a=a: _vp.Wagner(T, Tc, Pc, *a), float(r["Tm"]), 0.98 * Tc))
            if has("Psat_data_WagnerMcGarry"):
                r = self._row(_vp.Psat_data_WagnerMcGarry, c)
                a = [float(r[k]) for k in "ABCD"]
                Tc, Pc = float(r["Tc"]), float(r["Pc"])
                S.append(("Wagner(McGarry)", lambda T, Tc=Tc, Pc=Pc, a=a: _vp.Wagner_original(T, Tc, Pc, *a), float(r["Tmin"]), 0.98 * Tc))
            if has("Psat_data_AntoineExtended"):
                r = self._row(_vp.Psat_data_AntoineExtended, c)
                p = [float(r[k]) for k in ("Tc", "to", "A", "B", "C", "n", "E", "F")]
                tmin, tmax = float(r["Tmin"]), float(r["Tmax"])
                if tmax > tmin:
                    S.append(("Antoine(TRC ext.)", lambda T, p=p: _vp.TRC_Antoine_extended(T, *p), tmin, tmax))
            if has("Psat_data_Landolt_Antoine"):
                r = self._row(_vp.Psat_data_Landolt_Antoine, c)
                A, B, C = float(r["A"]), float(r["B"]), float(r["C"])
                S.append(("Antoine(Landolt)", lambda T, A=A, B=B, C=C: math.exp(A - B / (T + C)), float(r["Tmin"]), float(r["Tmax"])))
        except Exception:
            pass
        self.sources = [x for x in S if self._sane(x)]

    @staticmethod
    def _sane(src):
        _, fn, lo, hi = src
        try:
            v = [fn(lo), fn(0.5 * (lo + hi)), fn(hi)]
            return all(x > 0 and math.isfinite(x) for x in v) and v[0] < v[1] < v[2]
        except Exception:
            return False

    @property
    def ok(self):
        return bool(self.sources)

    def __call__(self, T: float):
        """Return (Psat in Pa, extrapolated?, source name)."""
        pick = next((s for s in self.sources if s[2] <= T <= s[3]), None)
        if pick is not None:
            return pick[1](T), False
        name, fn, lo, hi = min(self.sources, key=lambda s: min(abs(T - s[2]), abs(T - s[3])))
        edge, other = (lo, lo + 0.05 * (hi - lo)) if T < lo else (hi, hi - 0.05 * (hi - lo))
        pe, po = fn(edge), fn(other)
        slope = (math.log(pe) - math.log(po)) / (1.0 / edge - 1.0 / other)
        return math.exp(math.log(pe) + slope * (1.0 / T - 1.0 / edge)), True


_psat_cache: dict[str, Psat] = {}


def psat_of(cas: str) -> Psat:
    if cas not in _psat_cache:
        _psat_cache[cas] = Psat(cas)
    return _psat_cache[cas]


# ---------------------------------------------------------------------------------------------
# Ideal-solution thermodynamics
def _bisect(f, lo, hi, n=200):
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        return None
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
        if hi - lo < 1e-7:
            break
    return 0.5 * (lo + hi)


def bubble_T(x: dict, P_pa: float, ps: dict):
    comps = [c for c in x if x[c] > 0 and ps[c].ok]
    def f(T):
        return math.log(max(sum(x[c] * ps[c](T)[0] for c in comps), 1e-300) / P_pa)
    return _bisect(f, 60.0, 1000.0)


def dew_T(y: dict, P_pa: float, ps: dict):
    comps = [c for c in y if y[c] > 0 and ps[c].ok]
    def f(T):
        return math.log(max(P_pa * sum(y[c] / ps[c](T)[0] for c in comps), 1e-300))
    return _bisect(f, 60.0, 1000.0)


def vapour_fraction(z: dict, T: float, P_pa: float, ps: dict):
    """Rachford-Rice with Raoult K = Psat/P; non-volatile species (no data) stay in the liquid."""
    comps = {c: v for c, v in z.items() if v > 0}
    K = {c: (ps[c](T)[0] / P_pa if ps[c].ok else 0.0) for c in comps}
    if sum(comps[c] * K[c] for c in comps) <= 1.0:
        return 0.0
    if sum(comps[c] / K[c] for c in comps if K[c] > 0) <= 1.0 and all(K[c] > 0 for c in comps):
        return 1.0
    def f(V):
        return sum(comps[c] * (K[c] - 1) / max(1 + V * (K[c] - 1), 1e-12) for c in comps)
    V = _bisect(f, 0.0, 1.0)
    return V if V is not None else float("nan")


def underwood(alpha: dict, z: dict, xD: dict, q: float, lk: str, hk: str):
    """Underwood minimum reflux with every component, distributing ones included.

    The roots of sum(alpha z/(alpha-theta)) = 1-q lie one in each interval between adjacent
    relative volatilities from the heavy to the light key: one root for a pair of adjacent keys,
    one more per component whose volatility lies between them. With the distillate composition
    known (read from the flowsheet), each root gives an estimate of Rmin + 1 from
    sum(alpha xD/(alpha-theta)); the largest is taken (Shiras, Hanson and Gibson's conservative
    choice for a specified distribution of the intermediate components). Leaving the
    intermediates out drops their share of the distillate and understates the minimum."""
    a_hk, a_lk = alpha[hk], alpha[lk]
    comps = [c for c in z if z[c] > 0 or xD.get(c, 0.0) > 0]
    def f(th):
        return sum(alpha[c] * z[c] / (alpha[c] - th) for c in comps if z[c] > 0) - (1.0 - q)
    poles = sorted({alpha[c] for c in comps if z[c] > 0 and a_hk <= alpha[c] <= a_lk})
    best, best_th = None, None
    for lo, hi in zip(poles, poles[1:]):
        eps = 1e-9 * max(1.0, hi)
        th = _bisect(f, lo + eps, hi - eps)
        if th is None:
            continue
        r = sum(alpha[c] * xD.get(c, 0.0) / (alpha[c] - th) for c in comps) - 1.0
        if best is None or r > best:
            best, best_th = r, th
    if best is None:
        return None, None
    return max(best, 0.0), best_th


def intermediates(alpha: dict, z: dict, lk: str, hk: str, zmin=1e-4):
    """Components whose volatility lies between the keys, at a feed fraction of at least zmin."""
    return sorted(c for c in z if c not in (lk, hk) and z[c] >= zmin and alpha[hk] < alpha[c] < alpha[lk])


# ---------------------------------------------------------------------------------------------
# Feed condition q from an enthalpy balance (ideal solution)
_cp_cache: dict[str, tuple] = {}


def _cp_data(cas):
    """(Cp ideal gas J/mol/K as a function of T, Tc, omega) for a CAS, or None."""
    if cas in _cp_cache:
        return _cp_cache[cas]
    out = None
    try:
        from chemicals import acentric, critical
        from chemicals.heat_capacity import Cp_data_Poling
        if cas in Cp_data_Poling.index:
            r = Cp_data_Poling.loc[cas]
            a = [float(r["a%d" % i]) for i in range(5)]
            if all(math.isfinite(x) for x in a):
                cpig = lambda T, a=a: R_GAS * (a[0] + a[1] * T + a[2] * T ** 2 + a[3] * T ** 3 + a[4] * T ** 4)
                Tc, om = critical.Tc(cas), acentric.omega(cas)
                out = (cpig, Tc, om)
    except Exception:
        out = None
    _cp_cache[cas] = out
    return out


def cp_liquid(cas, T):
    """Liquid heat capacity J/mol/K by Rowlinson-Poling (corresponding states on the ideal-gas
    Cp of the Poling table); None without data or above Tr 0.95."""
    d = _cp_data(cas)
    if not d or not d[1] or d[2] is None or T >= 0.95 * d[1]:
        return None
    from chemicals.heat_capacity import Rowlinson_Poling
    return Rowlinson_Poling(T, d[1], d[2], d[0](T))   # the liquid Cp itself, not a departure


def cp_gas(cas, T):
    d = _cp_data(cas)
    return d[0](T) if d else None


def hvap(ps, T):
    """Heat of vaporisation J/mol from the slope of ln Psat against 1/T (Clausius-Clapeyron,
    ideal gas, liquid volume neglected): an estimate that grows too large near the critical point."""
    h = 1e-3 * T
    p1, p2 = ps(T - h)[0], ps(T + h)[0]
    return -R_GAS * (math.log(p2) - math.log(p1)) / (1.0 / (T + h) - 1.0 / (T - h))


def _mean_cp(fn, zf, comps, T):
    """Mole-weighted heat capacity; the species without data take the mean of those with data.
    (value or None, mole fraction covered)."""
    cpi = {c: fn(comps[c].cas, T) for c in zf if zf[c] > 0}
    known = {c: v for c, v in cpi.items() if v is not None}
    cover = sum(zf[c] for c in known) / sum(zf[c] for c in cpi) if cpi else 0.0
    if not known:
        return None, cover
    return sum(zf[c] * v for c, v in known.items()) / sum(zf[c] for c in known), cover


def feed_q(zf: dict, Tf: float, Pf_pa: float, Pcol_pa: float, ps: dict, comps: dict):
    """(q, note): q = (H_V,sat - H_F) / (H_V,sat - H_L,sat) at the column pressure.

    The feed's enthalpy is that of its own state (vapour fraction V_F of an isothermal Raoult
    flash at its own T and P), so a let-down through the feed valve conserves it. One reference
    state, the saturated liquid at the feed's bubble point T_b at the column pressure (the
    vapour is the liquid vaporised at T_b, then heated as an ideal gas):
        h_L(T) = Cp_L (T - T_b),   h_V(T) = Hvap(T_b) + Cp_V (T - T_b),
        H_F = (1 - V_F) h_L(Tf) + V_F h_V(Tf),
        q = (h_V(T_d) - H_F) / (h_V(T_d) - 0),   T_d the feed's dew point at the column pressure.
    A saturated liquid gives 1, a saturated vapour 0, a subcooled liquid more than 1, a liquid
    let down from above the column's bubble point less than 1. Without heat capacity data for
    90 mol% of the feed, q = 1 - V_F at the feed's own pressure (flagged)."""
    vol = {c: x for c, x in zf.items() if x > 0 and ps[c].ok}
    Tb = bubble_T(vol, Pcol_pa, ps)
    Td = dew_T(vol, Pcol_pa, ps)
    if Tb is None or Td is None:
        return 1.0, "q set to 1: no bubble or dew point of the feed at the column pressure"
    VF = vapour_fraction(zf, Tf, Pf_pa, ps)
    if VF != VF:
        return 1.0, "q set to 1: the feed flash did not converge"
    own = "liquid" if VF == 0.0 else "vapour" if VF == 1.0 else "%.0f %% vapour" % (100 * VF)
    rel = ("%.0f K below the column's bubble point" % (Tb - Tf) if Tf < Tb - 1.0 else
           "%.0f K above the column's dew point" % (Tf - Td) if Tf > Td + 1.0 else
           "between the column's bubble and dew points")
    if (VF == 0.0 and abs(Tf - Tb) <= 1.0) or (VF == 1.0 and abs(Tf - Td) <= 1.0):
        return 1.0 - VF, ""                       # saturated within 1 K
    state = "%s at its own %.0f kPa(a), %s" % (own, Pf_pa / 1000.0, rel)
    H = sum(x / sum(vol.values()) * hvap(ps[c], Tb) for c, x in vol.items())
    cpl, cov_l = _mean_cp(cp_liquid, zf, comps, 0.5 * (Tf + Tb))
    cpv, cov_v = _mean_cp(cp_gas, zf, comps, 0.5 * (max(Tf, Td) + Tb))
    need_l = VF < 1.0                              # the vapour Cp always enters h_V(T_d)
    if H <= 0 or (need_l and (cpl is None or cov_l < 0.9)) or cpv is None or cov_v < 0.9:
        q = 1.0 - VF
        return q, "feed %s; q = %.2f from its own vapour fraction alone (heat capacity data for too few species)" % (state, q)
    hL = (cpl or 0.0) * (Tf - Tb)
    hV = H + cpv * (Tf - Tb)
    HF = (1.0 - VF) * hL + VF * hV
    HVsat = H + cpv * (Td - Tb)
    return (HVsat - HF) / HVsat, "feed " + state


# ---------------------------------------------------------------------------------------------
# Reading an entry
def load_yaml(path):
    try:
        with open(path, encoding="utf8") as fh:
            return yaml.load(fh, Loader=_Loader)
    except Exception:
        return None


def read_text(path):
    try:
        with open(path, encoding="utf8", errors="replace") as fh:
            return fh.read()
    except Exception:
        return ""


_smiles_cache = {}


def _smiles(cas):
    if cas not in _smiles_cache:
        try:
            from chemicals.identifiers import search_chemical
            _smiles_cache[cas] = search_chemical(cas).smiles or ""
        except Exception:
            _smiles_cache[cas] = ""
    return _smiles_cache[cas]


def classify_component(name: str, formula: str, cas: str = "") -> str:
    """hydrocarbon | gas | polar-low (water, hydroxyl, acid, amine/amide, ammonia, ionic) |
    polar-med (other hetero-atom compounds) | other. SMILES from `chemicals` when known."""
    n = re.sub(r"\(.*", "", name or "").strip().lower()
    f = formula or ""
    elems = set(re.findall(r"[A-Z][a-z]?", f))
    if f == "H2O" or n in ("water", "steam"):
        return "polar-low"
    if f in ("H2", "N2", "O2", "Ar", "He", "Ne", "Kr", "Xe", "CO", "Cl2"):
        return "gas" if f != "Cl2" else "polar-med"
    if elems and elems <= {"C", "H"} and "C" in elems:
        return "hydrocarbon"
    if elems & {"Na", "K", "Ca", "Mg", "Li", "Ba", "Fe", "Cu", "Zn", "Al", "Ti", "Ni", "Co", "Mn"} and not (elems <= {"C", "H", "O", "Cl", "Si", "N"}):
        return "polar-low"   # ionic / metal compound: Raoult is meaningless
    if f in ("NH3", "HCl", "HF", "HBr", "HCN", "N2H4", "H2O2") or f.startswith("NH"):
        return "polar-low"
    sm = _smiles(cas) if cas else ""
    if sm:
        if re.search(r"C\(=O\)O(?=$|\))", sm) or "S(=O)(=O)O" in sm:
            return "polar-low"                                   # carboxylic / sulfonic acid
        if re.search(r"(?<!=)O(?=$|\))", sm) or re.search(r"\[OH\]|\)O$", sm):
            return "polar-low"                                   # hydroxyl: alcohol, phenol, glycol
        if re.search(r"(?<![=#\[+])N(?![=#+\]])", sm) and "N(=O)" not in sm and "[N+]" not in sm:
            return "polar-low"                                   # amine / amide (N-H bonding)
        if "N" in elems or "O" in elems or elems & {"Cl", "F", "Br", "S", "P", "Si", "I"}:
            return "polar-med"
        return "other"
    if any(k in n for k in POLAR_LOW) or re.search(r"(ol|amine|amide|acid)$", n):
        return "polar-low"
    if elems & {"N", "O", "Cl", "F", "Br", "S", "P", "Si", "I"}:
        return "polar-med"
    return "other"


def load_materials(pdir):
    m = load_yaml(os.path.join(pdir, "process", "materials.yaml")) or {}
    comps = {}
    for c in m.get("components", []) or []:
        try:
            comps[c["id"]] = Component(c["id"], c.get("name", ""), c.get("formula", ""),
                                       str(c.get("cas", "") or ""), float(c.get("molar_mass") or 0.0))
            comps[c["id"]].nbp = float(c.get("normal_boiling_point") or 0.0)
            comps[c["id"]].cls = classify_component(c.get("name", ""), c.get("formula", ""), str(c.get("cas", "") or ""))
        except Exception:
            continue
    return comps


def num(v):
    """A number from a bare number or a {value: n} mapping."""
    if isinstance(v, dict):
        v = v.get("value")
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def unit_scale(units: dict, kind: str):
    u = (units or {}).get(kind, "")
    if kind == "pressure":   # to kPa (every flowsheet of the library uses kPa(a) today)
        if u.startswith("bar"):
            return 100.0, 0.0
        if u.startswith("MPa"):
            return 1000.0, 0.0
        if u.startswith("atm"):
            return 101.325, 0.0
        if u.startswith("Pa"):
            return 0.001, 0.0
        return 1.0, 0.0
    if kind == "temperature":
        if "C" in u and "K" not in u:
            return 1.0, 273.15
        return 1.0, 0.0
    return 1.0, 0.0


def stream_state(s, units, case="design"):
    """(T[K], P[kPa], mass flow kg/h, {comp: mole fraction-or-mass-fraction}, basis) or Nones."""
    st = (s.get("state") or {})
    d = st.get(case) or (next(iter(st.values())) if st else None)
    if not isinstance(d, dict):
        return None
    ps, po = unit_scale(units, "pressure")
    ts, to = unit_scale(units, "temperature")
    T = num(d.get("temperature"))
    P = num(d.get("pressure"))
    F = num(d.get("flow"))
    comp = d.get("composition") or {}
    vals = comp.get("values") if isinstance(comp, dict) else None
    return dict(T=None if T is None else T * ts + to, P=None if P is None else P * ps + po,
                F=F, comp=vals, basis=(comp or {}).get("basis") if isinstance(comp, dict) else None)


def molar_flows(state, comps):
    """{comp: kmol/h} from mass flow and composition; None when not computable."""
    if not state or state["F"] is None or not state["comp"]:
        return None
    vals = {k: float(v) for k, v in state["comp"].items() if v}
    if any(k not in comps or comps[k].mw <= 0 for k in vals):
        return None
    if state["basis"] == "mass_fraction":
        mass = {k: v * state["F"] for k, v in vals.items()}
    else:  # mole fraction -> mass via MW
        tot = sum(v * comps[k].mw for k, v in vals.items())
        if tot <= 0:
            return None
        mass = {k: v * comps[k].mw / tot * state["F"] for k, v in vals.items()}
    return {k: m / comps[k].mw for k, m in mass.items()}


def split_endpoint(e):
    if not isinstance(e, str) or "." not in e:
        return (e, None)
    a, b = e.split(".", 1)
    return a, b


# ---------------------------------------------------------------------------------------------
# Where the entry records reflux / pressure / keys
REFLUX_RE = re.compile(
    r"reflux(?![A-Za-z0-9_])(?:\s+ratios?)?(?:\s*\(?\bR\b\)?)?\s*(?:of|at|is|to|=|:|≈|~|set\s+to)?\s*[=:]?\s*"
    r"(\d+(?:\.\d+)?)(?!\s*(?:kg|t/h|kmol|kW|MW|m3|m\^3|mol|%|wt|kPa|bar|K\b|degC|C\b))", re.I)
RMIN_RE = re.compile(r"(?:minimum\s+reflux(?:\s+ratio)?|R\s*_?min|Rmin)\s*(?:of|is|=|:|about|at|~|\u2248)?\s*(?:about\s*)?"
                     r"(\d+(?:\.\d+)?)(?![\d-])(?!\s*(?:kW|MW|kPa|bar|K\b|t/h|kg))", re.I)


def find_reflux(text):
    """First design reflux ratio in `text`: a number after the word reflux, not a minimum
    ('minimum reflux 1.96'), not a multiple of one ('1.3 x the Underwood minimum')."""
    for m in REFLUX_RE.finditer(text):
        before = text[max(0, m.start() - 14):m.start()]
        if re.search(r"(?:minimum|min\.?|total|Underwood'?s?)\s*$", before, re.I):
            continue
        tail = text[m.end():m.end() + 30]
        if re.search(r"^\s*(?:x|\u00d7|times)\s*(?:the\s*)?(?:Underwood|minimum|Rmin)", tail, re.I):
            continue
        return m
    return None
KNOWS_RE = re.compile(r"minimum reflux|Rmin|R_min|Underwood|below (?:the )?minimum|infeasib|"
                      r"pinch", re.I)
P_TOP_RE = [
    re.compile(r"(\d+(?:\.\d+)?)\s*(kPa\(a\)|kPa|bar\(a\)|bara|bar|MPa)\s*(?:\(a\))?\s*(?:at the )?top", re.I),
    re.compile(r"top\s*(?:pressure|at|of|:|=)?\s*(\d+(?:\.\d+)?)\s*(kPa\(a\)|kPa|bar\(a\)|bara|bar|MPa)", re.I),
    re.compile(r"(?:column|operating)\s+pressure\s*(?:of|at|:|=)?\s*(\d+(?:\.\d+)?)\s*(kPa\(a\)|kPa|bar\(a\)|bara|bar|MPa)", re.I),
]


def to_kpa(v, u):
    u = u.lower()
    if u.startswith("bar"):
        return v * 100.0
    if u.startswith("mpa"):
        return v * 1000.0
    return v


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


def find_keyed(o, key):
    """Dicts that are the value of `key` anywhere in the tree."""
    out = []
    if isinstance(o, dict):
        for k, v in o.items():
            if str(k) == key and isinstance(v, dict):
                out.append(v)
            out += find_keyed(v, key)
    elif isinstance(o, list):
        for v in o:
            out += find_keyed(v, key)
    return out


def tag_variants(tag, sid):
    out = {sid}
    if tag:
        out |= {tag, tag.replace("-", "")}
    return {t for t in out if t}


def tag_regex(variants):
    return re.compile(r"(?<![A-Za-z0-9])(?:%s)(?![0-9A-Za-z])" % "|".join(re.escape(v) for v in sorted(variants, key=len, reverse=True)))


class EntryInfo:
    """Everything the entry says about one column, collected once per process."""

    def __init__(self, pdir):
        self.pdir = pdir
        self.sim = []          # (path, yaml)
        for pat in ("process/simulation*.yaml", "pac/simulation-basis.yaml", "process/simulation-basis.yaml"):
            for p in sorted(glob.glob(os.path.join(pdir, pat))):
                y = load_yaml(p)
                if y is not None:
                    self.sim.append((os.path.relpath(p, pdir).replace("\\", "/"), y))
        self.eqlist = load_yaml(os.path.join(pdir, "equipment", "equipment-list.yaml")) or {}
        self.datasheets = {}
        for p in glob.glob(os.path.join(pdir, "equipment", "datasheets", "*.yaml")):
            self.datasheets[os.path.splitext(os.path.basename(p))[0]] = (p, load_yaml(p))
        self.texts = []        # (relpath, [lines])
        cands = ["DESIGN.md", "process.yaml", "process/design-basis.yaml", "README.md", "PROGRESS.md"]
        cands += [os.path.relpath(p, pdir) for p in glob.glob(os.path.join(pdir, "scripts", "*.py"))]
        cands += [r for r, _ in self.sim]
        for c in cands:
            t = read_text(os.path.join(pdir, c))
            if t:
                self.texts.append((c.replace("\\", "/"), t.splitlines()))

    # --- reflux ------------------------------------------------------------------------------
    def reflux(self, tag, sid):
        """(value, source, recorded_rmin, light_key, heavy_key, P_kPa, P_source, hits)"""
        res = dict(R=None, Rsrc="", rmin=None, rmin_src="", lk=None, hk=None, P=None, Psrc="", others=[], known="",
                   Pbot=None, rigorous="")
        variants = tag_variants(tag, sid)
        # 1. structured simulation inputs / datasheets, keyed by the step id or the tag
        for path, y in self.sim:
            for key in variants:
                for d in find_keyed(y, key):
                    # ADR 0118: a stage-by-stage column the entry solves at its own reflux
                    if not res["rigorous"] and (d.get("unit") == "distillation_column" or (
                            d.get("unit") is None and "stages" in d and "condenser_spec" in d)):
                        cs = d.get("condenser_spec") or {}
                        res["rigorous"] = "%s %s: distillation_column, %s stages, feed stage %s, reflux %s" % (
                            path, key, d.get("stages", "?"), d.get("feed_stage", "?"),
                            cs.get("reflux_ratio", "?") if isinstance(cs, dict) else "?")
                    if res["Pbot"] is None and "reboiler_pressure" in d:
                        res["Pbot"] = num(d["reboiler_pressure"])
                    for sub in walk(d):
                        if res["R"] is None:
                            v = num(sub.get("reflux_ratio")) if "reflux_ratio" in sub else None
                            if v is not None:
                                res["R"], res["Rsrc"] = v, "%s %s.reflux_ratio" % (path, key)
                        if res["rmin"] is None and "minimum_reflux_ratio" in sub:
                            res["rmin"] = num(sub["minimum_reflux_ratio"])
                        for kk, att in (("light_key", "lk"), ("heavy_key", "hk")):
                            if res[att] is None and isinstance(sub.get(kk), str):
                                res[att] = sub[kk]
                        if res["P"] is None and "condenser_pressure" in sub:
                            v = num(sub["condenser_pressure"])
                            if v is not None:
                                res["P"], res["Psrc"] = v, "%s condenser_pressure" % path
        for t in variants:
            for cand in (t, t.replace("-", "")):
                if cand in self.datasheets:
                    p, y = self.datasheets[cand]
                    for sub in walk(y or {}):
                        if res["R"] is None and "reflux_ratio" in sub and num(sub["reflux_ratio"]) is not None:
                            res["R"], res["Rsrc"] = num(sub["reflux_ratio"]), "datasheets/%s.yaml reflux_ratio" % cand
                        if res["rmin"] is None and "minimum_reflux_ratio" in sub:
                            res["rmin"] = num(sub["minimum_reflux_ratio"])
                            mr = sub["minimum_reflux_ratio"]
                            res["rmin_src"] = "datasheets/%s.yaml: %s" % (cand, str(mr.get("source", "") if isinstance(mr, dict) else "")[:300])
                    for k in ("operating_pressure", "top_pressure"):
                        for sub in walk(y or {}):
                            if res["P"] is None and k in sub and num(sub[k]) is not None:
                                res["P"], res["Psrc"] = num(sub[k]), "datasheets/%s.yaml %s" % (cand, k)
        # 2. the equipment-list item of the tag
        if tag:
            for item in walk(self.eqlist):
                if item.get("TagName") == tag:
                    txt = " ".join(str(v) for v in item.values() if isinstance(v, (str, int, float)))
                    m = find_reflux(txt)
                    mm_ = RMIN_RE.search(txt)
                    if mm_ and res["rmin"] is None:
                        res["rmin"], res["rmin_src"] = float(mm_.group(1)), "equipment-list note: %r" % txt[max(0, mm_.start() - 40):mm_.end() + 80]
                    if m and res["R"] is None:
                        res["R"], res["Rsrc"] = float(m.group(1)), "equipment-list note: %r" % txt[max(0, m.start() - 20):m.end() + 25]
                    elif m and res["R"] is not None:
                        res["others"].append(("equipment-list", float(m.group(1))))
                    if res["P"] is None:
                        for pr in P_TOP_RE:
                            mp = pr.search(txt)
                            if mp:
                                res["P"], res["Psrc"] = to_kpa(float(mp.group(1)), mp.group(2)), "equipment-list note: %r" % mp.group(0)
                                break
                    if res["P"] is None:   # a single pressure named in the note is taken as the column's
                        ps_ = set(re.findall(r"(\d+(?:\.\d+)?)\s*(kPa\(a\)|bar\(a\)|bara|MPa)", txt))
                        if len(ps_) == 1:
                            v_, u_ = next(iter(ps_))
                            res["P"], res["Psrc"] = to_kpa(float(v_), u_), "equipment-list note, the only pressure named: %s %s" % (v_, u_)
        # 3. free text lines naming the column
        rx = tag_regex(variants)
        for path, lines in self.texts:
            block = set()
            if path.endswith(".yaml") and path.startswith(("process/simulation", "pac/simulation")):
                for i, ln in enumerate(lines):   # lines under a `  <tag>:` key belong to the column
                    mk = re.match(r"^(\s*)(?:%s):\s*(?:#.*)?$" % "|".join(re.escape(v) for v in variants), ln)
                    if mk:
                        ind = len(mk.group(1))
                        for j in range(i + 1, len(lines)):
                            if lines[j].strip() and len(lines[j]) - len(lines[j].lstrip()) <= ind:
                                break
                            block.add(j)
            for i, ln in enumerate(lines):
                if not rx.search(ln) and i not in block:
                    continue
                m = find_reflux(ln)
                if m:
                    if True:
                        v = float(m.group(1))
                        if res["R"] is None:
                            res["R"], res["Rsrc"] = v, "%s:%d: %r" % (path, i + 1, ln.strip()[:160])
                        else:
                            res["others"].append((path + ":%d" % (i + 1), v))
                if KNOWS_RE.search(ln) and ("reflux" in ln.lower() or "Rmin" in ln or "Underwood" in ln):
                    res["known"] += ("%s:%d: %s || " % (path, i + 1, ln.strip()[:240]))
                if res["P"] is None:
                    for pr in P_TOP_RE:
                        mp = pr.search(ln)
                        if mp:
                            res["P"], res["Psrc"] = to_kpa(float(mp.group(1)), mp.group(2)), "%s:%d: %r" % (path, i + 1, mp.group(0))
                            break
                if res["rmin"] is None and i in block:
                    ma = re.search(r"minimum[^.;]{0,40}?\(?(\d+\.\d+)", ln, re.I)
                    if ma:
                        res["rmin"] = float(ma.group(1))
                        res["rmin_src"] = "%s:%d: %s" % (path, i + 1, ln.strip()[:300])
                if res["rmin"] is None:
                    mm = RMIN_RE.search(ln)
                    if mm:
                        res["rmin"] = float(mm.group(1))
                        res["rmin_src"] = "%s:%d: %s" % (path, i + 1, ln.strip()[:300])
        # 4. python tables such as COLUMNS = {"C105": (150.0, 1.5)} under a comment naming
        #    the pressure and the reflux ratio (the tuple order is read from that comment)
        for path, lines in self.texts:
            if not path.endswith(".py"):
                continue
            for i, ln in enumerate(lines):
                if re.search(r"pressure.*reflux|reflux.*pressure", ln, re.I) and "#" in ln:
                    first_p = re.search(r"pressure", ln, re.I).start() < re.search(r"reflux", ln, re.I).start()
                    for j in range(i, min(i + 8, len(lines))):
                        for k in variants:
                            m = re.search(r"[\"']%s[\"']\s*:\s*\(\s*([\d.]+)\s*,\s*([\d.]+)\s*\)" % re.escape(k), lines[j])
                            if m:
                                a, b = float(m.group(1)), float(m.group(2))
                                Pv, Rv = (a, b) if first_p else (b, a)
                                if res["R"] is None:
                                    res["R"], res["Rsrc"] = Rv, "%s:%d tuple table %r" % (path, j + 1, m.group(0))
                                if res["P"] is None:
                                    res["P"], res["Psrc"] = Pv, "%s:%d tuple table %r" % (path, j + 1, m.group(0))
        return res


def rmin_origin(src: str, have: bool):
    """Where a recorded minimum reflux comes from: simulator run, hand calculation, both."""
    if not have:
        return "not recorded"
    sim = re.search(r"DWSIM|Aspen|simulat|IDAES|shortcut_column|cheme process", src, re.I)
    hand = re.search(r"Underwood|Fenske|by hand|hand calc|Raoult|datasheet_sizing|scripts/|script|balance|calculat", src, re.I)
    if sim and hand:
        return "both (simulator and hand wording)"
    if sim:
        return "simulator"
    if hand:
        return "hand calculation"
    return "unclear (value recorded, method not stated)"


# ---------------------------------------------------------------------------------------------
def pair_credibility(comps, feed_mol, lk, hk):
    """Grade the credibility of Raoult's law for this column: high | medium | low (+ why)."""
    tot = sum(feed_mol.values()) or 1.0
    present = {c: v / tot for c, v in feed_mol.items() if v / tot >= 0.01}
    names = {c: (comps[c].name or c).lower() for c in present if c in comps}
    classes = {c: comps[c].cls for c in present if c in comps}
    why = []
    low = [c for c, k in classes.items() if k == "polar-low"]
    if low:
        why.append("polar/H-bonding species at >=1 mol%%: %s" % ", ".join(sorted(names[c] for c in low)))
    for c in (lk, hk):
        if c in comps and comps[c].cls == "polar-low" and c not in low:
            why.append("key %s is polar/H-bonding" % c)
    hay = list(names.values())
    for a, b in AZEO_FRAGMENTS:
        if any(a in n for n in hay) and any(b in n for n in hay):
            # fragments must hit two different species
            hits_a = {c for c, n in names.items() if a in n}
            hits_b = {c for c, n in names.items() if b in n}
            if any(x != y for x in hits_a for y in hits_b):
                why.append("known azeotropic / strongly non-ideal pair (%s + %s)" % (a, b))
                break
    if why and low and set(low) <= {lk, hk} and lk in comps and hk in comps \
            and comps[lk].formula == comps[hk].formula and len(why) == 1:
        return "medium", "isomeric alcohols/polar isomers as the only polar pair: closer to ideal than the class suggests"
    if why:
        return "low", "; ".join(why)
    med = [c for c, k in classes.items() if k in ("polar-med", "other")]
    kc = {comps[c].cls for c in (lk, hk) if c in comps}
    if med:
        return "medium", "polar aprotic / halogenated / hetero-atom species present: %s" % ", ".join(sorted(names[c] for c in med))
    if kc <= {"hydrocarbon", "gas"}:
        return "high", "hydrocarbons / permanent gases only (still: Raoult is an estimate, not verification)"
    return "medium", "unclassified species"


def key_pair(alpha_order, z, rec, comps, zmin=1e-3):
    """LK = least volatile component predominantly in the distillate, HK = most volatile
    predominantly in the bottoms, among components with feed fraction >= zmin."""
    tot = sum(z.values())
    cand = [c for c in z if z[c] / tot >= zmin and c in rec]
    lk = [c for c in cand if rec[c] >= 0.5]
    hk = [c for c in cand if rec[c] < 0.5]
    if not lk or not hk:
        return None, None
    lkc = min(lk, key=lambda c: alpha_order[c])
    hkc = max(hk, key=lambda c: alpha_order[c])
    return lkc, hkc


def analyse(pname, pdir, fs, comps, info: EntryInfo, rows, verbose=False):
    units = fs.get("units") or {}
    streams = fs.get("streams") or []
    by_to, by_from = {}, {}
    for s in streams:
        fa, fp = split_endpoint(s.get("from"))
        ta, tp = split_endpoint(s.get("to"))
        by_from.setdefault((fa, fp), []).append(s)
        by_to.setdefault((ta, tp), []).append(s)
    for st in fs.get("steps") or []:
        if st.get("class") != "Distilling":
            continue
        sid = st["id"]
        refs = [l.get("ref") for l in st.get("links", []) or [] if l.get("target") == "equipment"]
        tag = next((r for r in refs if re.match(r"^[A-Z]+-?\d+", r or "")), (refs[0] if refs else ""))
        row = Row(pname, sid, tag=tag, title=(st.get("title") or "")[:70])
        rows.append(row)
        if "still" in st:
            row.status, row.reason = "not-analysed", "batch still (no reflux ratio concept)"
            continue
        ports = [p for p in st.get("ports", []) if p.get("kind") != "energy"]
        ins = [p["id"] for p in ports if p["direction"] == "in"]
        outs = [p["id"] for p in ports if p["direction"] == "out"]
        if any(p in AGENT_PORTS for p in ins) or any(p in AGENT_PORTS for p in outs):
            row.status, row.reason = "not-analysed", "stripping-agent / solvent / cold-box port layout (%s)" % ",".join(ins + outs)
            continue
        if any(p in SIDE_PORTS for p in outs):
            row.status, row.reason = "not-analysed", "side draw (Underwood for two products only)"
            continue
        feed_ports = [p for p in ins if p in FEED_PORTS]
        top_ports = [p for p in outs if p in TOP_PORTS]
        vent_ports = [p for p in outs if p in VENT_PORTS]
        bot_ports = [p for p in outs if p in BOT_PORTS]
        unknown = [p for p in ins + outs if p not in FEED_PORTS | TOP_PORTS | VENT_PORTS | BOT_PORTS]
        if unknown or not feed_ports or not (top_ports or vent_ports) or not bot_ports:
            # fallback for free port names: one feed (or only feed-type ins) and exactly two
            # material outlets; the one of lower mean normal boiling point is the distillate
            if len(ins) == 1 and len(outs) == 2 and not (set(ins + outs) & (AGENT_PORTS | SIDE_PORTS)):
                def mean_nbp(p):
                    tot, wsum = 0.0, 0.0
                    for s in by_from.get((sid, p), []):
                        mf = molar_flows(stream_state(s, units), comps)
                        if not mf:
                            return None
                        for k, v in mf.items():
                            tot += v * comps[k].nbp
                            wsum += v
                    return tot / wsum if wsum else None
                nb = [mean_nbp(p) for p in outs]
                if None in nb:
                    row.status, row.reason = "not-analysed", "unrecognised port layout (%s) and no outlet composition" % ",".join(ins + outs)
                    continue
                feed_ports = ins
                top_ports = [outs[0] if nb[0] <= nb[1] else outs[1]]
                bot_ports = [outs[1] if nb[0] <= nb[1] else outs[0]]
                vent_ports = []
                row.flags.append("outlet roles by mean boiling point: top=%s" % top_ports[0])
            else:
                row.status, row.reason = "not-analysed", "unrecognised port layout (%s)" % ",".join(ins + outs)
                continue

        def collect(plist):
            tot, ok, T, P = {}, True, None, None
            for p in plist:
                for s in by_from.get((sid, p), []) + by_to.get((sid, p), []):
                    state = stream_state(s, units)
                    mf = molar_flows(state, comps)
                    if mf is None:
                        ok = False
                        continue
                    for k, v in mf.items():
                        tot[k] = tot.get(k, 0.0) + v
                    T = state["T"] if T is None else T
                    P = state["P"] if P is None else P
            return tot, ok, T, P

        feed, okf, _, _ = collect(feed_ports)
        dist, okd, _, Pd = collect(top_ports + vent_ports)
        bots, okb, _, Pb = collect(bot_ports)
        if not (okf and okd and okb) or not feed or not dist or not bots:
            row.status, row.reason = "not-analysed", "stream composition/flow not in the flowsheet (feed %s, distillate %s, bottoms %s)" % (okf, okd, okb)
            continue
        # per-feed state for q
        fstreams = [s for p in feed_ports for s in by_to.get((sid, p), [])]
        # components
        allc = set(feed) | set(dist) | set(bots)
        ps = {}
        missing = []
        for c in allc:
            cas = comps[c].cas
            ps[c] = psat_of(cas) if cas else Psat("")
            if not ps[c].ok:
                missing.append(c)
        Ftot = sum(feed.values())
        z = {c: feed.get(c, 0.0) / Ftot for c in allc}
        Dtot, Btot = sum(dist.values()), sum(bots.values())
        xD = {c: dist.get(c, 0.0) / Dtot for c in allc}
        xB = {c: bots.get(c, 0.0) / Btot for c in allc}
        rec = {c: (dist.get(c, 0.0) / feed[c] if feed.get(c, 0) > 0 else 0.0) for c in allc}
        # the balance should close; record a bad closure
        closure = abs(Ftot - Dtot - Btot) / Ftot
        if closure > 0.05:
            row.flags.append("balance-open %.0f%%" % (100 * closure))
        # volatile data required for components that matter
        bad = [c for c in missing if z[c] > 1e-4 and rec[c] > 1e-3]
        if bad:
            row.status, row.reason = "not-analysed", "no vapour-pressure data for %s (in the distillate)" % ",".join(bad)
            continue
        # non-volatile species without data: assumed non-volatile (alpha 0) with a flag
        if missing:
            row.flags.append("no Psat data, taken non-volatile: " + ",".join(missing))
        vol = [c for c in allc if ps[c].ok]
        # column pressure
        look = info.reflux(tag, sid)
        Ptop = look["P"]
        row.P_source = look["Psrc"]
        if Ptop is None:
            Ptop = Pd if Pd else None
            row.P_source = "distillate stream pressure (weak: may be a pumped value)" if Pd else ""
            if Ptop:
                row.flags.append("P from product stream")
        if not Ptop:
            row.status, row.reason = "not-analysed", "no operating pressure found"
            continue
        row.P_top_kPa = Ptop
        row.rigorous = look["rigorous"]
        Ppa = Ptop * 1000.0
        Pbot = look["Pbot"] if look["Pbot"] and look["Pbot"] >= Ptop else Ptop   # reboiler pressure when recorded
        Pcol = 0.5 * (Ptop + Pbot) * 1000.0                                       # the feed enters at about the mean
        Td = dew_T({c: xD[c] for c in vol if xD[c] > 0}, Ppa, ps)
        Tb = bubble_T({c: xB[c] for c in vol if xB[c] > 0}, Pbot * 1000.0, ps)
        if Td is None or Tb is None:
            row.status, row.reason = "not-analysed", "Raoult dew/bubble point not found (non-condensables?)"
            continue
        row.T_top, row.T_bot = Td, Tb
        # alphas relative to the heavy key later; first the ordering at mean T
        Tm = 0.5 * (Td + Tb)
        order = {c: ps[c](Tm)[0] for c in vol}
        order.update({c: 0.0 for c in allc if c not in vol})
        # keys: declared if present, else from the split
        lk, hk, ksrc = None, None, ""
        if look["lk"] in allc and look["hk"] in allc:
            lk, hk, ksrc = look["lk"], look["hk"], "declared in the entry (simulation.yaml)"
        else:
            lk, hk = key_pair(order, z, rec, comps)
            ksrc = "from the split (LK = least volatile mostly overhead, HK = most volatile mostly bottoms)"
        if not lk or not hk:
            row.status, row.reason = "not-analysed", "no key pair: the split does not separate the feed into two groups"
            continue
        row.lk, row.hk, row.keys_source = lk, hk, ksrc
        if verbose:
            row.note = "; ".join("%s z=%.4f D-rec=%.3f psat(Tm)=%.3g" % (c, z[c], rec[c], order[c])
                                 for c in sorted(vol, key=lambda c: -order[c]) if z[c] > 1e-5)
        if not ps[lk].ok or not ps[hk].ok:
            row.status, row.reason = "not-analysed", "no vapour-pressure data for a key"
            continue
        if order[lk] <= order[hk]:
            row.status = "inverted"
            row.reason = ("split opposite to the Raoult volatility order: %s (overhead) is less volatile than %s (bottoms) "
                          "at %.0f K: azeotrope / non-ideality / entry data, not computable" % (lk, hk, Tm))
            alo = order[lk] / order[hk] if order[hk] else None
            row.alpha_used = alo
            row.credibility, row.credibility_why = pair_credibility(comps, feed, lk, hk)
            row.design_R, row.design_R_source = look["R"], look["Rsrc"]
            row.rmin_recorded = look["rmin"]
            row.rmin_recorded_source = look["rmin_src"]
            row.rmin_recorded_origin = rmin_origin(look["rmin_src"], look["rmin"] is not None)
            row.self_known = look["known"][:600]
            continue
        def alphas(T):
            p_hk = ps[hk](T)[0]
            return {c: (ps[c](T)[0] / p_hk if ps[c].ok else 0.0) for c in allc}
        a_top, a_bot = alphas(Td), alphas(Tb)
        alpha = {c: math.sqrt(a_top[c] * a_bot[c]) for c in allc}
        if any(ps[c](T)[1] for c in (lk, hk) for T in (Td, Tb)):
            row.flags.append("Psat of a key extrapolated")
        row.alpha_top, row.alpha_bot = a_top[lk], a_bot[lk]
        row.alpha_used = alpha[lk]
        # q of the feed (flow-weighted over the feed streams)
        # (the feed as it enters the column, at the column's mean pressure, not the stream's own
        # pressure upstream of the feed valve; subcooling and superheat by an enthalpy balance)
        qs, wts, notes = [], [], []
        for s in fstreams:
            state = stream_state(s, units)
            mf = molar_flows(state, comps)
            if not mf:
                continue
            zf = {c: v / sum(mf.values()) for c, v in mf.items()}
            Tf = state["T"]
            if Tf is None:
                qs.append(1.0)
                notes.append("q set to 1: feed temperature not stated")
            else:
                Pf = state["P"] * 1000.0 if state["P"] else Pcol
                qv, note = feed_q({c: zf.get(c, 0.0) for c in zf}, Tf, Pf, Pcol, ps, comps)
                qs.append(qv)
                if note:
                    notes.append(note)
            wts.append(sum(mf.values()))
        q = sum(a * b for a, b in zip(qs, wts)) / sum(wts) if wts else 1.0
        row.q = q
        row.q_note = "; ".join(notes)
        if any("from the vapour fraction alone" in n or "q set to 1" in n for n in notes):
            row.flags.append(row.q_note)
        mids = intermediates(alpha, z, lk, hk)
        if mids:
            row.flags.append("distributing components between the keys: %s" % ",".join(mids))
        try:
            rmin, theta = underwood(alpha, z, xD, q, lk, hk)
        except Exception as e:  # pragma: no cover
            rmin, theta = None, None
        if rmin is None:
            row.status, row.reason = "not-analysed", "Underwood root not bracketed"
            continue
        row.rmin = rmin
        # non-condensables in the distillate: the reflux ratio of a partial condenser is
        # usually quoted on the condensed part, so L/D(total) may not be the recorded quantity
        nc = sum(xD[c] for c in vol if xD[c] > 0 and ps[c](Td)[0] > 10.0 * Ppa)
        if nc > 0.05:
            row.flags.append("%.0f mol%% of the distillate is non-condensable at the top (partial condenser: R may be quoted on the condensate)" % (100 * nc))
        # Fenske
        try:
            num_ = (xD[lk] / xD[hk]) * (xB[hk] / xB[lk])
            row.nmin = math.log(num_) / math.log(alpha[lk] / alpha[hk]) if num_ > 1 and alpha[lk] > alpha[hk] else None
        except (ZeroDivisionError, ValueError):
            row.nmin = None
        row.design_R, row.design_R_source = look["R"], look["Rsrc"]
        row.rmin_recorded = look["rmin"]
        row.rmin_recorded_source = look["rmin_src"]
        row.rmin_recorded_origin = rmin_origin(look["rmin_src"], look["rmin"] is not None)
        if row.design_R is not None and len(look["others"]) and any(abs(v - row.design_R) > 1e-6 for _, v in look["others"]):
            row.flags.append("several reflux values recorded: %s" % "; ".join("%s=%s" % o for o in look["others"][:3]))
        if row.design_R is not None:
            # factor on alpha_LK/HK (all alphas raised to a power kappa) at which Rmin = design R
            def rmin_k(kap):
                al = {c: (alpha[c] ** kap if alpha[c] > 0 else 0.0) for c in alpha}
                if not al[lk] > al[hk]:
                    return None
                r_, _ = underwood(al, z, xD, q, lk, hk)
                return r_
            try:
                lo_, hi_ = 0.05, 30.0
                if (rmin_k(lo_) or 0) >= row.design_R >= (rmin_k(hi_) or 0):
                    for _ in range(80):
                        mid = math.sqrt(lo_ * hi_)
                        rv = rmin_k(mid)
                        if rv is None or rv > row.design_R:
                            lo_ = mid
                        else:
                            hi_ = mid
                    row.alpha_breakeven = alpha[lk] ** math.sqrt(lo_ * hi_)
            except Exception:
                pass
            row.ratio = row.design_R / rmin if rmin > 1e-9 else float("inf")
        row.credibility, row.credibility_why = pair_credibility(comps, feed, lk, hk)
        row.self_known = look["known"][:600]
        if row.alpha_used < 1.05:
            row.flags.append("alpha < 1.05: close-boiling keys")
        if any(comps[c].cls == "polar-low" and z[c] > 0.01 for c in z if c in comps) and (xD.get("H2O", 0) > 0.05):
            row.flags.append("water overhead: decanter/heteroazeotrope likely")


def rank(row: Row):
    """Strongest evidence of a design defect first. Lower tier = stronger."""
    cred = {"high": 0, "medium": 1, "low": 2}.get(row.credibility, 2)
    weak = any(("non-condensable" in f) or f.startswith("P from product") or f.startswith("several reflux")
               or f.startswith("balance-open") for f in row.flags)
    textR = row.design_R_source and not row.design_R_source.startswith(("process/simulation", "datasheets/", "equipment-list", "scripts/"))
    w = (1 if weak else 0) + (1 if textR else 0)
    if row.status == "inverted":
        return ((9 if row.rigorous else 6 + cred), w, 0.0)
    if row.status != "analysed" or row.ratio is None:
        return (20 if row.status == "analysed" else 30, w, 0.0)
    r = row.ratio
    if row.rigorous and r < 1.10:
        # ADR 0118: the entry solves this column stage by stage at its reflux; a converged
        # rigorous column that meets its keys outweighs an ideal-solution estimate
        return (9, w, r)
    if r < 1.0:
        return (cred, w, r)
    if r < 1.10:
        return (3 + cred, w, r)
    return (10 + cred, w, r)


def tier_label(row):
    t = rank(row)[0]
    return {0: "A infeasible, near-ideal", 1: "B infeasible, moderately polar", 2: "C infeasible, non-ideal mixture (candidate only)",
            3: "D marginal <1.10x, near-ideal", 4: "D marginal <1.10x, moderately polar", 5: "D marginal <1.10x, non-ideal",
            6: "E split against Raoult order, near-ideal", 7: "E split against Raoult order, moderately polar",
            8: "E split against Raoult order, non-ideal",
            9: "R flagged, but the entry solves the column stage by stage (ADR 0118): check its simulation, not this estimate"}.get(t, "F passes ideal screen" if t < 20 else
                                                          ("G no design reflux recorded" if t == 20 else "H not analysed"))


# ---------------------------------------------------------------------------------------------
def fmt(v, n=2):
    return "" if v is None else ("inf" if v == float("inf") else ("%.*f" % (n, v)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--processes", default=None, help="processes directory (default: <repo>/processes)")
    ap.add_argument("--only", nargs="*", help="process names to screen")
    ap.add_argument("--md")
    ap.add_argument("--csv")
    ap.add_argument("--json")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv)
    root = a.processes or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "processes")
    root = os.path.abspath(root)
    rows: list[Row] = []
    nproc = 0
    for fp in sorted(glob.glob(os.path.join(root, "*", "process", "flowsheet.yaml"))):
        pdir = os.path.dirname(os.path.dirname(fp))
        pname = os.path.basename(pdir)
        if a.only and pname not in a.only:
            continue
        fs = load_yaml(fp)
        if not isinstance(fs, dict):
            continue
        nproc += 1
        comps = load_materials(pdir)
        info = EntryInfo(pdir)
        try:
            analyse(pname, pdir, fs, comps, info, rows, a.verbose)
        except Exception as e:  # keep going, but never silently
            r = Row(pname, "?", status="not-analysed", reason="script error: %r" % (e,))
            rows.append(r)
            print("ERROR in %s: %r" % (pname, e), file=sys.stderr)
    for r in rows:
        r.tier = rank(r)[0]
    rows.sort(key=lambda r: (rank(r), r.process, r.step))

    out = []
    n_all = len(rows)
    ana = [r for r in rows if r.status == "analysed"]
    with_R = [r for r in ana if r.design_R is not None]
    out.append("# Minimum-reflux screen (Raoult / Underwood, ideal-solution estimate)\n")
    out.append("Processes with a flowsheet: %d. Distilling steps: %d. Minimum reflux computed: %d "
               "(of which %d have a recorded design reflux ratio). Split against Raoult order: %d. "
               "Not analysed: %d.\n" % (nproc, n_all, len(ana), len(with_R),
                                       sum(r.status == "inverted" for r in rows),
                                       sum(r.status == "not-analysed" for r in rows)))
    out.append("Every number is an ideal-solution (Raoult) estimate: evidence, not a verdict. "
               "Credibility grades how far Raoult can be trusted for the mixture.\n")
    out.append("| tier | process | step (tag) | R design | Rmin | design/min | alpha (top / bot / used) / breakeven | T top-bot K | P kPa | q | LK / HK | Nmin | Raoult credible | recorded Rmin (origin) | flags |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        if r.status in ("analysed", "inverted"):
            out.append("| %s | %s | %s (%s) | %s | %s | %s | %s / %s / %s (needed %s) | %s-%s | %s | %s | %s / %s | %s | %s | %s | %s |" % (
                tier_label(r).split()[0], r.process, r.step, r.tag, fmt(r.design_R), fmt(r.rmin), fmt(r.ratio),
                fmt(r.alpha_top, 3), fmt(r.alpha_bot, 3), fmt(r.alpha_used, 3), fmt(r.alpha_breakeven, 2), fmt(r.T_top, 0), fmt(r.T_bot, 0),
                fmt(r.P_top_kPa, 0), fmt(r.q, 2), r.lk, r.hk, fmt(r.nmin, 1), r.credibility,
                ("%s (%s)" % (fmt(r.rmin_recorded), r.rmin_recorded_origin)) if r.rmin_recorded is not None else "not recorded",
                "; ".join(r.flags + ([r.reason] if r.status == "inverted" else [])
                          + ([r.q_note] if r.q_note and r.q_note not in r.flags else [])
                          + (["rigorous: " + r.rigorous] if r.rigorous else []))))
    out.append("\n## Not analysed\n")
    out.append("| process | step (tag) | reason |")
    out.append("|---|---|---|")
    for r in rows:
        if r.status == "not-analysed":
            out.append("| %s | %s (%s) | %s |" % (r.process, r.step, r.tag, r.reason))
    text = "\n".join(out)
    if a.md:
        with open(a.md, "w", encoding="utf8") as fh:
            fh.write(text + "\n")
    else:
        print(text)
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf8") as fh:
            w = csv.writer(fh)
            cols = list(asdict(rows[0]).keys()) if rows else []
            w.writerow(cols)
            for r in rows:
                d = asdict(r)
                w.writerow([("; ".join(v) if isinstance(v, list) else v) for v in d.values()])
    if a.json:
        with open(a.json, "w", encoding="utf8") as fh:
            json.dump([asdict(r) | {"tier_label": tier_label(r)} for r in rows], fh, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
