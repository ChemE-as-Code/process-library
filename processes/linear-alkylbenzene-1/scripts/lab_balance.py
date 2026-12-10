"""Concept heat and material balance of linear-alkylbenzene-1 (DESIGN.md D-006).

Purchased C10-C13 n-paraffins are dehydrogenated (Pacol-type, Pt on alumina, adiabatic bed with
hydrogen recycle), the diolefins are selectively hydrogenated (DeFine-type), light ends are
stripped, the aromatic by-products are adsorbed (PEP-type), and the olefins alkylate benzene on
a fluorided silica-alumina solid acid (Detal-type). Benzene, the unconverted paraffins and the
linear alkylbenzene (LAB) are recovered in three columns; the heavy alkylate is the bottoms.

The C10-C13 cut is represented by C12 surrogates (D-004): n-dodecane, dodecene, dodecadiene,
hexylbenzene for the dehydrogenation aromatics, dodecylbenzene for LAB and didodecylbenzene for
the heavy alkylate; propane stands for the cracked light ends.

Core has no qualified property package for these hydrocarbons, so this script supplies every
value the flowsheet cannot compute itself: separator, column and adsorber outlets, recycles,
temperatures of adiabatic reactors, and the utility duties. They are entered in
process/flowsheet.yaml as ASSUMED with this script as their source; reactor outlets, mixers and
splitters are recalculated by `cheme process propagate --fill` from the same specifications.

Run: cheme run scripts/lab_balance.py

Property data: ideal-gas formation enthalpies and heat-capacity polynomials as in
process/materials.yaml (the `chemicals` package); liquid heat capacities, enthalpies of
vaporisation and vapour pressures from the `thermo` package (Chemical(...)). The diolefin uses
dodecene's liquid data and the heavy alkylate dodecylbenzene's, scaled by molar mass (D-004).
Every design specification is ASSUMED unless a source is named (decision ids of DESIGN.md).
"""

import math

from thermo import Chemical

R = 8.314462618e-3  # kJ/(mol K)

C = ["NC12", "C12E", "C12DE", "ARO", "C3H8", "H2", "BZ", "LAB", "HAB"]
# Molar masses from the formulas with C 12.011 and H 1.008 (IUPAC abridged), so every reaction
# conserves mass exactly.
MW = {"NC12": 170.340, "C12E": 168.324, "C12DE": 166.308, "ARO": 162.276, "C3H8": 44.097,
      "H2": 2.016, "BZ": 78.114, "LAB": 246.438, "HAB": 414.762}
# Ideal-gas formation enthalpy kJ/mol (process/materials.yaml); C12DE and HAB by group increments
# (D-005): dodecadiene = dodecene + (dodecene - dodecane); didodecylbenzene = LAB + (LAB - benzene).
HFG = {"NC12": -289.4, "C12E": -165.4, "ARO": -54.6, "C3H8": -104.39, "H2": 0.0, "BZ": 83.18,
       "LAB": -179.0}
HFG["C12DE"] = HFG["C12E"] + (HFG["C12E"] - HFG["NC12"])
HFG["HAB"] = HFG["LAB"] + (HFG["LAB"] - HFG["BZ"])
CPR = {
    "NC12": [-0.964584, 0.137572, -7.56513e-05, 1.58278e-08, 0.0],
    "C12E": [-1.94948, 0.126607, -3.21895e-05, -4.75769e-08, 2.69827e-11],
    "ARO": [-4.07278, 0.113855, -3.22481e-05, -3.63324e-08, 2.13818e-11],
    "C3H8": [0.494764, 0.0292638, -7.28252e-07, -1.47066e-08, 6.65385e-12],
    "H2": [2.94657, 0.00350536, -7.83009e-06, 7.47656e-09, -2.45987e-12],
    "BZ": [-5.66748, 0.0651307, -4.71742e-05, 1.28733e-08, 2.50823e-13],
    "LAB": [-5.47454, 0.179041, -4.40402e-05, -7.00952e-08, 3.93844e-11],
}
CPR["C12DE"] = CPR["C12E"]  # proxy (D-004)
CAS = {"NC12": "112-40-3", "C12E": "112-41-4", "ARO": "1077-16-3", "BZ": "71-43-2",
       "LAB": "123-01-3"}
LIQ_PROXY = {"C12DE": ("C12E", 1.0), "HAB": ("LAB", MW["HAB"] / MW["LAB"])}
C12S = ["NC12", "C12E", "C12DE", "ARO"]  # the C12 range lumped in the flash of V-101
LIQ = C12S + ["BZ"]  # liquid in the Pacol section's separator and the DeFine section
GASES = ["H2", "C3H8"]

# --- design specifications ---------------------------------------------------------------------
LAB_KG_H = 12500.0          # D-002: 100 kt/a at 8000 h/a
X_PACOL = 0.116             # D-007: paraffin conversion per pass (He et al. 2015, industrial PACOL run)
S_MO = 0.941                # D-007: mono-olefin selectivity (same source)
S_DO, S_ARO, S_CRK = 0.025, 0.025, 0.009   # D-007: ASSUMED split of the remainder
H2_HC = 6.0                 # D-007: mol H2 per mol hydrocarbon at the reactor inlet, ASSUMED
T_PACOL_IN = 758.15         # D-007: 485 C (EP 0 589 511 B1, Example 1)
P_PACOL_IN, P_PACOL_OUT = 250.0, 200.0     # kPa(a); outlet near EP 0 589 511 B1 Ex. 1 (196 kPa)
T_FEHE_COLD_OUT = 693.15    # D-007: feed/effluent exchanger cold outlet, ASSUMED
P_SEP, T_SEP = 160.0, 313.15
P_COMP = 320.0
H2_SPLIT_GAS = 0.9995       # D-007: V-101 gas recoveries, ASSUMED
C3_SPLIT_GAS = 0.95
H2_PER_DO = 1.15            # D-008: mol H2 per mol diolefin (EP 0 589 511 B1, Example 3)
DO_TO_MO, DO_TO_PAR = 0.90, 0.10           # D-008: diolefin conversion 1.0, selectivity 0.90
T_DEFINE = 353.15           # D-008: 80 C (EP 0 589 511 B1, Example 3)
P_DEFINE = 300.0
STRIP_BOILUP = 0.10         # D-008: stripper vapour per mol feed, ASSUMED
PEP_ARO_REMOVAL = 0.95      # D-009: aromatics adsorbed, ASSUMED
BZ_OLEFIN = 20.0            # D-010: mol benzene per mol olefin (US 5 196 574: 8-20 preferred)
X_OLEFIN = 0.995            # D-010: olefin conversion (US 5 196 574: at least 98 %)
SEL_MONO = 0.915            # D-010: mol monoalkylbenzene per mol olefin converted (US 5 196 574:
                            # selectivity defined in moles; Example 4 at 25:1, applied at 20:1)
T_DETAL_IN = 408.15         # D-010: 135 C (US 5 196 574, Example 4)
P_DETAL = 3550.0            # D-010: 500 psig (US 5 196 574 examples)
BZ_TOP_C501 = 0.9999        # D-011: benzene recovered overhead in C-501, ASSUMED
LAB_TO_HEAVY = 0.002        # D-011: LAB left in the heavy alkylate (EP 0 589 511 B1: 0.8-3 % of it)
REFLUX = {"C501": 0.6, "C502": 0.5, "C503": 0.5}            # D-011, ASSUMED
P_COL = {"C501": 150.0, "C502": 20.0, "C503": 5.0}          # D-011, ASSUMED top pressures
ETA_COMP, ETA_PUMP = 0.75, 0.65                              # D-012, ASSUMED

# fraction of the converted olefin that forms LAB; the rest forms dialkylbenzene (2 olefins each)
F_LAB = SEL_MONO

_chem = {}


def chem(c):
    if c not in _chem:
        _chem[c] = Chemical(CAS[c])
    return _chem[c]


def h_ig(c, t):
    """Ideal-gas enthalpy kJ/mol at t, formation basis at 298.15 K."""
    a = CPR.get(c)
    if a is None:  # HAB: LAB's Cp scaled by molar mass (D-004)
        return HFG[c] + (h_ig("LAB", t) - HFG["LAB"]) * MW["HAB"] / MW["LAB"]
    f = lambda T: sum(a[i] * T ** (i + 1) / (i + 1) for i in range(5))
    return HFG[c] + R * (f(t) - f(298.15))


def hvap(c, t):
    base, k = LIQ_PROXY.get(c, (c, 1.0))
    return chem(base).EnthalpyVaporization(min(t, chem(base).Tc - 5)) / 1000.0 * k


def h_l(c, t):
    """Liquid enthalpy kJ/mol: ideal gas minus the enthalpy of vaporisation at t."""
    return h_ig(c, t) - hvap(c, t)


def H(n, t, liquid=()):
    """Stream enthalpy kW; components in `liquid` (all if liquid is True) as liquid."""
    s = 0.0
    for c, v in n.items():
        if v == 0:
            continue
        liq = liquid is True or c in liquid
        s += v * (h_l(c, t) if liq else h_ig(c, t))
    return s / 3.6  # kmol/h * kJ/mol -> kW (1000 mol/kmol / 3600 s/h)


def psat(c, t):
    base, _ = LIQ_PROXY.get(c, (c, 1.0))
    return chem(base).VaporPressure(t) / 1000.0  # kPa


def tsat(c, p):
    base, _ = LIQ_PROXY.get(c, (c, 1.0))
    return chem(base).VaporPressure.solve_property(p * 1000.0)


def add(*ns):
    out = {c: 0.0 for c in C}
    for n in ns:
        for c, v in n.items():
            out[c] += v
    return out


def scale(n, f):
    return {c: v * f for c, v in n.items()}


def kg(n):
    return sum(v * MW[c] for c, v in n.items())


def nz(**kw):
    out = {c: 0.0 for c in C}
    out.update(kw)
    return out


def flash_c12(n, t, p):
    """V-101 / FEHE flash: H2 and C3H8 non-condensable; the C12 range one pseudo-component
    with dodecane's vapour pressure (Raoult). Returns (vapour, liquid) molar dicts."""
    ng = sum(n[c] for c in GASES)
    nh = sum(n[c] for c in C12S)
    ps = psat("NC12", t)
    if ps >= p:
        return dict(n), nz()
    nv = min(nh, ng * ps / (p - ps))
    f = nv / nh if nh else 0.0
    vap = {c: (n[c] if c in GASES else n[c] * f if c in C12S else 0.0) for c in C}
    liq = {c: n[c] - vap[c] for c in C}
    return vap, liq


def h_flash(n, t, p):
    vap, liq = flash_c12(n, t, p)
    return H(vap, t) + H(liq, t, liquid=True)


def solve_t(f, lo, hi, tol=1e-6):
    flo = f(lo)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)


# --- the plant for 1 kmol/h fresh paraffin; scaled to the LAB rate afterwards --------------------
def plant(fresh_par):
    s = {}
    rec_par = nz()          # paraffin column distillate to M-101
    rec_gas = nz(H2=1.0)    # recycle gas from SP-101
    rec_bz = nz()
    for _ in range(500):
        s["S1"] = nz(NC12=fresh_par)
        hc = add(s["S1"], rec_par)
        nhc = sum(hc[c] for c in C12S)
        # recycle gas set by the H2/HC ratio at the reactor inlet
        gas_comp = rec_gas
        g_tot = sum(gas_comp.values())
        xh2 = gas_comp["H2"] / g_tot
        s["S3"] = scale(gas_comp, H2_HC * nhc / xh2 / g_tot)
        s["S4"] = add(hc, s["S3"])                     # M-101 out
        # R-101 Pacol: conversions of the inlet paraffin
        p_in = s["S4"]["NC12"]
        x = X_PACOL * p_in
        out = dict(s["S4"])
        out["NC12"] -= x
        out["C12E"] += x * S_MO
        out["C12DE"] += x * S_DO
        out["ARO"] += x * S_ARO
        out["H2"] += x * S_MO + 2 * x * S_DO + 4 * x * S_ARO - 3 * x * S_CRK
        out["C3H8"] += 4 * x * S_CRK
        s["S7"] = out
        vap, liq = flash_c12(out, T_SEP, P_SEP)
        # V-101 split (ASSUMED recoveries on top of the C12 flash: none of the C12 to the gas)
        gas = nz(H2=out["H2"] * H2_SPLIT_GAS, C3H8=out["C3H8"] * C3_SPLIT_GAS)
        s["S10"] = gas
        s["S11"] = {c: out[c] - gas[c] for c in C}
        # DeFine H2 from the compressed gas, then the recycle, the rest is net gas
        g_tot = sum(gas.values())
        h2_define = H2_PER_DO * s["S11"]["C12DE"]
        s["S13"] = scale(gas, h2_define / gas["H2"])
        s["S3_new"] = scale(gas, s["S3"]["H2"] / gas["H2"]) if gas["H2"] else nz()
        s["S14"] = {c: gas[c] - s["S13"][c] - s["S3_new"][c] for c in C}
        # R-201 DeFine
        m = add(s["S11"], s["S13"])
        s["S16"] = m
        do = m["C12DE"]
        r = dict(m)
        r["C12DE"] -= do
        r["C12E"] += do * DO_TO_MO
        r["NC12"] += do * DO_TO_PAR
        r["H2"] -= do * DO_TO_MO + 2 * do * DO_TO_PAR
        s["S17"] = r
        # C-201 stripper: lights overhead
        s["S18"] = {c: (r[c] if c in GASES + ["BZ"] else 0.0) for c in C}
        s["S19"] = {c: r[c] - s["S18"][c] for c in C}
        # A-301 PEP aromatics adsorption
        s["S20"] = nz(ARO=s["S19"]["ARO"] * PEP_ARO_REMOVAL)
        s["S21"] = {c: s["S19"][c] - s["S20"][c] for c in C}
        # M-401: benzene to the olefin ratio
        ol = s["S21"]["C12E"]
        bz_need = BZ_OLEFIN * ol
        conv = X_OLEFIN * ol
        n_lab = conv * F_LAB
        n_hab = conv * (1 - F_LAB) / 2
        bz_used = n_lab + n_hab
        # fresh benzene = benzene consumed + the C-501 bottoms slip (leaves with the lights)
        slip = (bz_need - bz_used) * (1 - BZ_TOP_C501)
        s["S22"] = nz(BZ=bz_used + slip)
        s["S23"] = nz(BZ=(bz_need - bz_used) * BZ_TOP_C501)
        s["S24"] = add(s["S21"], s["S22"], s["S23"])
        d = dict(s["S24"])
        d["C12E"] -= conv
        d["BZ"] -= bz_used
        d["LAB"] += n_lab
        d["HAB"] += n_hab
        s["S27"] = d
        # C-501 benzene column, C-502 paraffin column, C-503 LAB column (sharp splits, D-011)
        s["S28"] = nz(BZ=d["BZ"] * BZ_TOP_C501)
        s["S29"] = {c: d[c] - s["S28"][c] for c in C}
        top = {c: (s["S29"][c] if c in LIQ else 0.0) for c in C}
        s["S30"] = top
        s["S31"] = {c: s["S29"][c] - top[c] for c in C}
        s["S33"] = {c: 0.0 for c in C}
        s["S32"] = nz(LAB=s["S31"]["LAB"] * (1 - LAB_TO_HEAVY))
        s["S33"] = {c: s["S31"][c] - s["S32"][c] for c in C}
        new_par = s["S30"]
        err = sum(abs(new_par[c] - rec_par[c]) for c in C)
        err += sum(abs(gas[c] / g_tot - rec_gas[c] / sum(rec_gas.values())) for c in C)
        rec_par = new_par
        rec_gas = gas
        if err < 1e-12:
            break
    s["S3"] = s.pop("S3_new")
    return s


s1 = plant(1.0)
f = LAB_KG_H / (s1["S32"]["LAB"] * MW["LAB"])
S = plant(f)

# check the scaled loop again for closure
for k in S:
    for c in C:
        if abs(S[k][c]) < 1e-12:
            S[k][c] = 0.0

# --- temperatures, pressures and duties --------------------------------------------------------
T = {}
P = {}
T["S1"], P["S1"] = 313.15, 500.0
T["S30"], P["S30"] = 313.15, 500.0          # paraffin recycle cooled
T["S3"], P["S3"] = None, P_COMP             # compressor discharge (below)
# K-101: recycle-gas compressor (ideal gas, polytropic simplification)
gas_in = add(S["S3"], S["S13"], S["S14"])
cp_mix = sum(v * (h_ig(c, T_SEP + 1) - h_ig(c, T_SEP)) for c, v in gas_in.items()) / sum(gas_in.values())
k_ratio = cp_mix / (cp_mix - R)
t2s = T_SEP * (P_COMP / P_SEP) ** ((k_ratio - 1) / k_ratio)
w_isen = sum(v * (h_ig(c, t2s) - h_ig(c, T_SEP)) for c, v in gas_in.items()) / 3.6
W_K101 = w_isen / ETA_COMP
T_K = solve_t(lambda t: sum(v * (h_ig(c, t) - h_ig(c, T_SEP)) for c, v in gas_in.items()) / 3.6 - W_K101, T_SEP, 600)
for k in ("S3", "S13", "S14"):
    T[k], P[k] = T_K, P_COMP
T["S12"], P["S12"] = T_K, P_COMP
# M-101 mixed feed (adiabatic: liquid hydrocarbons and warm gas)
hc_l = add(S["S1"], S["S30"])
H_mix = H(hc_l, 313.15, liquid=True) + H(S["S3"], T_K)
T["S4"] = solve_t(lambda t: h_flash(S["S4"], t, P_COMP - 10) - H_mix, 280, 500)
P["S4"] = P_COMP - 10
# E-101 cold side to T_FEHE_COLD_OUT (all vapour), H-101 to the reactor inlet
T["S5"], P["S5"] = T_FEHE_COLD_OUT, P_PACOL_IN + 20
Q_E101 = H(S["S4"], T["S5"]) - h_flash(S["S4"], T["S4"], P["S4"])
T["S6"], P["S6"] = T_PACOL_IN, P_PACOL_IN
Q_H101 = H(S["S4"], T_PACOL_IN) - H(S["S4"], T["S5"])
# R-101 adiabatic outlet
H_in = H(S["S4"], T_PACOL_IN)
T["S7"] = solve_t(lambda t: H(S["S7"], t) - H_in, 500, T_PACOL_IN)
P["S7"] = P_PACOL_OUT
# E-102 hot side gives Q_E101 back
H7 = H(S["S7"], T["S7"])
T["S8"] = solve_t(lambda t: h_flash(S["S7"], t, P_PACOL_OUT - 10) - (H7 - Q_E101), 300, T["S7"])
P["S8"] = P_PACOL_OUT - 10
# E-103 trim cooler to the separator
T["S9"], P["S9"] = T_SEP, P_SEP
Q_E103 = h_flash(S["S7"], T["S8"], P["S8"]) - H(S["S10"], T_SEP) - H(S["S11"], T_SEP, liquid=LIQ)
for k in ("S10", "S11"):
    T[k], P[k] = T_SEP, P_SEP
# P-201 and E-201 DeFine feed heater (LP steam)
T["S15"], P["S15"] = T_SEP, P_DEFINE + 50
T["S16"], P["S16"] = T_DEFINE, P_DEFINE
# E-201 heats the liquid so that the mix with the warm H2 S13 is at T_DEFINE
H16 = H(S["S11"], T_DEFINE, liquid=LIQ) + H(S["S13"], T_DEFINE)
T["S34"] = solve_t(lambda t: H(S["S11"], t, liquid=LIQ) + H(S["S13"], T_K) - H16, T_SEP, 450)
P["S34"] = P_DEFINE + 20
Q_E201 = H(S["S11"], T["S34"], liquid=LIQ) - H(S["S11"], T_SEP, liquid=LIQ)
T["S17"] = solve_t(lambda t: H(S["S17"], t, liquid=LIQ) - H16, T_DEFINE, 450)
P["S17"] = P_DEFINE - 20
# C-201 stripper: lights overhead at 313 K, bottoms cooled to 313 K to the PEP unit
nfeed = sum(S["S19"][c] for c in C12S)
Q_C201_REB = STRIP_BOILUP * nfeed * hvap("NC12", tsat("NC12", P_DEFINE - 40)) / 3.6
T["S18"], P["S18"] = 313.15, P_DEFINE - 50
T["S19"], P["S19"] = 313.15, P_DEFINE - 40
Q_C201_CW = H(S["S17"], T["S17"], liquid=LIQ) + Q_C201_REB - H(S["S18"], 313.15) - H(S["S19"], 313.15, liquid=True)
# A-301 PEP
for k in ("S20", "S21"):
    T[k], P[k] = 313.15, P_DEFINE - 60
# M-401, P-401, E-401, R-401
T["S22"], P["S22"] = 303.15, 300.0
T["S23"], P["S23"] = 313.15, 300.0
T["S28"], P["S28"] = 313.15, 300.0
H24 = H(S["S21"], 313.15, liquid=True) + H(S["S22"], 303.15, liquid=True) + H(S["S23"], 313.15, liquid=True)
T["S24"] = solve_t(lambda t: H(S["S24"], t, liquid=True) - H24, 290, 330)
P["S24"] = 240.0
rho = {"BZ": 876.0, "NC12": 750.0, "C12E": 758.0, "ARO": 861.0}  # kg/m3 at 20-25 C, D-012 ASSUMED
vol = sum(S["S24"][c] * MW[c] / rho[c] for c in rho)  # m3/h
W_P401 = vol / 3600 * (P_DETAL + 100 - P["S24"]) / ETA_PUMP  # kW
T["S25"], P["S25"] = T["S24"] + 1.0, P_DETAL + 100
Q_E401 = H(S["S24"], T_DETAL_IN, liquid=True) - H(S["S24"], T["S25"], liquid=True)
T["S26"], P["S26"] = T_DETAL_IN, P_DETAL + 50
H26 = H(S["S24"], T_DETAL_IN, liquid=True)
T["S27"] = solve_t(lambda t: H(S["S27"], t, liquid=True) - H26, T_DETAL_IN, 520)
P["S27"] = P_DETAL
# Columns: Q_cond = (1+R) D Hvap(top); reboiler from the column's energy balance
cols = {}


def column(cid, feed, tf, top, tdel_top, bot, tbot_out, key_top, tb_bot_key, dT_bot=0.0):
    p = P_COL[cid]
    ttop = tsat(key_top, p)
    tbot = tsat(tb_bot_key, p * 1.3) + dT_bot   # bottoms about 30 % above the top pressure, ASSUMED
    ntop = sum(top.values())
    q_cond = (1 + REFLUX[cid]) * ntop * hvap(key_top, ttop) / 3.6
    q_cool = H(top, ttop, liquid=True) - H(top, tdel_top, liquid=True)
    h_in = H(feed, tf, liquid=True)
    q_reb = H(top, tdel_top, liquid=True) + H(bot, tbot, liquid=True) + q_cond + q_cool - h_in
    cols[cid] = {"p_top": p, "t_top": ttop, "t_bot": tbot, "q_cond": q_cond + q_cool, "q_reb": q_reb}
    return tbot


T["S29"] = column("C501", S["S27"], T["S27"], S["S28"], 313.15, S["S29"], None, "BZ", "NC12")
P["S29"] = P_COL["C501"] * 1.3
T["S31"] = column("C502", S["S29"], T["S29"], S["S30"], 313.15, S["S31"], None, "NC12", "LAB")
P["S31"] = P_COL["C502"] * 1.3
T["S33"] = column("C503", S["S31"], T["S31"], S["S32"], 313.15, S["S33"], None, "LAB", "LAB", dT_bot=60.0)
P["S33"] = P_COL["C503"] * 1.3
T["S32"], P["S32"] = 313.15, 300.0
# heavy alkylate cooled to storage (in C-503's cooler duty)
Q_HAB_COOL = H(S["S33"], T["S33"], liquid=True) - H(S["S33"], 333.15, liquid=True)
cols["C503"]["q_cond"] += Q_HAB_COOL
T["S33"] = 333.15
P["S33"] = 300.0
T["S20"] = 313.15
# P-201 power (liquid to DeFine)
W_P201 = kg(S["S11"]) / 750.0 / 3600 * (P_DEFINE + 50 - P_SEP) / ETA_PUMP

# --- report ------------------------------------------------------------------------------------
TITLES = {
    "S1": "fresh n-paraffin", "S3": "recycle gas", "S4": "Pacol combined feed", "S7": "Pacol effluent",
    "S10": "separator gas", "S11": "separator liquid", "S13": "H2 to DeFine", "S14": "net gas",
    "S16": "DeFine feed", "S17": "DeFine outlet", "S18": "stripper lights", "S19": "stripper bottoms",
    "S20": "PEP aromatics", "S21": "olefin/paraffin to Detal", "S22": "fresh benzene",
    "S23": "benzene recycle", "S24": "Detal feed", "S27": "Detal effluent", "S28": "C-501 top",
    "S29": "C-501 bottoms", "S30": "paraffin recycle", "S31": "C-502 bottoms", "S32": "LAB",
    "S33": "heavy alkylate"}


def comp(n):
    tot = sum(n.values())
    return {c: round(v / tot, 6) for c, v in n.items() if v > 0}


FLOWSHEET = {}
for k in TITLES:
    FLOWSHEET[k] = {"flow": round(kg(S[k]), 2), "composition": comp(S[k])}
    if T.get(k) is not None:
        FLOWSHEET[k]["temperature"] = round(T[k], 2)

DUTY = {
    "H101": Q_H101, "E101": Q_E101, "E103": Q_E103, "K101": W_K101, "P201": W_P201,
    "E201": Q_E201, "C201_reb": Q_C201_REB, "C201_cw": Q_C201_CW, "P401": W_P401, "E401": Q_E401,
    "C501_reb": cols["C501"]["q_reb"], "C501_cw": cols["C501"]["q_cond"],
    "C502_reb": cols["C502"]["q_reb"], "C502_cw": cols["C502"]["q_cond"],
    "C503_reb": cols["C503"]["q_reb"], "C503_cw": cols["C503"]["q_cond"],
}

if __name__ == "__main__":
    print(f"F_LAB (mol LAB per mol olefin converted) = {F_LAB:.5f}")
    for k, t in TITLES.items():
        n = S[k]
        print(f"{k:4s} {t:28s} {kg(n):10.2f} kg/h {sum(n.values()):9.3f} kmol/h  "
              f"T={T.get(k) or 0:7.2f} P={P.get(k) or 0:7.1f}  {comp(n)}")
    for k, v in DUTY.items():
        print(f"duty {k:9s} {v:10.1f} kW")
    for cid, c in cols.items():
        print(cid, {k: round(v, 2) for k, v in c.items()})
    inn = kg(S["S1"]) + kg(S["S22"])
    out = kg(S["S14"]) + kg(S["S18"]) + kg(S["S20"]) + kg(S["S32"]) + kg(S["S33"])
    print(f"overall in {inn:.3f} out {out:.3f} kg/h")
    print(f"per t LAB: paraffin {kg(S['S1'])/LAB_KG_H:.4f}, benzene {kg(S['S22'])/LAB_KG_H:.4f}, "
          f"heavy {kg(S['S33'])/LAB_KG_H:.4f}, net gas {kg(S['S14'])/LAB_KG_H:.4f}, "
          f"lights {kg(S['S18'])/LAB_KG_H:.4f}, aromatics {kg(S['S20'])/LAB_KG_H:.4f}")
    print(f"H2 in net gas {S['S14']['H2']*MW['H2']:.1f} kg/h")
    fired = Q_H101 + DUTY["C201_reb"] + DUTY["C501_reb"] + DUTY["C502_reb"] + DUTY["C503_reb"]
    print(f"fired heat {fired:.0f} kW = {fired*3.6/LAB_KG_H:.2f} GJ/t; power "
          f"{(W_K101+W_P201+W_P401)/LAB_KG_H*1000:.1f} kWh/t")
    print(f"R-101 outlet T {T['S7']:.1f} K, R-401 outlet {T['S27']:.1f} K")
    # overall energy balance of the plant (enthalpies on the formation basis)
    h_in = H(S["S1"], 313.15, liquid=True) + H(S["S22"], 303.15, liquid=True)
    h_out = (H(S["S14"], T["S14"]) + H(S["S18"], 313.15) + H(S["S20"], 313.15, liquid=True)
             + H(S["S32"], 313.15, liquid=True) + H(S["S33"], 333.15, liquid=True))
    q_in = sum(DUTY[k] for k in ("H101", "E201", "E401", "C201_reb", "C501_reb", "C502_reb",
                                 "C503_reb", "K101"))
    q_out = sum(DUTY[k] for k in ("E103", "C201_cw", "C501_cw", "C502_cw", "C503_cw"))
    resid = h_in + q_in - q_out - h_out
    print(f"plant energy balance: H_in {h_in:.0f} + Q_in {q_in:.0f} - Q_out {q_out:.0f} - H_out "
          f"{h_out:.0f} = {resid:.0f} kW ({100 * resid / q_in:.2f} % of the heat and work in; "
          f"pump work and the pump's 1 K not counted)")
    g = S["S10"]["H2"]
    print(f"SP-101 split: recycle {S['S3']['H2']/g:.6f}, DeFine {S['S13']['H2']/g:.6f}, net {S['S14']['H2']/g:.6f}")
    print(f"S24 BZ mole fraction {S['S24']['BZ']/sum(S['S24'].values()):.6f}; S4 H2 {S['S4']['H2']/sum(S['S4'].values()):.6f}")
    print("temperatures", {k: round(v, 2) for k, v in T.items() if v})
    print("pressures", {k: round(v, 1) for k, v in P.items() if v})
    import sys
    if len(sys.argv) > 1:  # a JSON dump of the values the flowsheet takes (for its author)
        import json
        tp = {k: [round(T[k], 2), round(P[k], 1)] for k in T if T.get(k) and P.get(k)}
        dump = {"tp": tp, "duty": {k: round(v, 1) for k, v in DUTY.items()}, "fs": FLOWSHEET,
                "bz_frac": round(S["S24"]["BZ"] / sum(S["S24"].values()), 6)}
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            json.dump(dump, fh, indent=1)


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    import json
    import os
    from pathlib import Path

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


# The flowsheet's energy streams and the duties they take from this script.
ENERGY = {"Q1": "E101", "Q2": "H101", "Q3": "E103", "P1": "K101", "P2": "P201", "Q4": "E201",
          "Q5": "C201_reb", "Q6": "C201_cw", "P3": "P401", "Q7": "E401", "Q8": "C501_reb",
          "Q9": "C501_cw", "Q10": "C502_reb", "Q11": "C502_cw", "Q12": "C503_reb",
          "Q13": "C503_cw"}
OUT = {k: {"temperature": round(v, 2)} for k, v in T.items() if v and k != "S28"}
OUT.update({q: {"duty": round(DUTY[key], 1)} for q, key in ENERGY.items()})
write_balance_output({"design": OUT})
