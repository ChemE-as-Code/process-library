"""Mass, component, element and energy balance of oleum-1 (oleum 32 wt% and liquid SO3).

Run with ``cheme run scripts/balance.py`` from the process folder. It prints the balances and,
with the environment variable ``BALANCE_OUTPUT`` set, writes the values that
``process/flowsheet.yaml`` cites from this script (the library's balance-output contract, ADR 0027
of the process library; ``scripts/check_balance_scripts.py`` re-runs it in CI).

Boundary (DESIGN.md D-001, D-004): the SO3-rich contact gas of processes/sulfuric-acid-1 before its
intermediate absorber (its stream S13, taken as stated) passes an oleum tower and returns, cooled and
leaner in SO3, to that absorber. For the inventory the gas is split, as an accounting step only, into
the SO3 this plant absorbs (feed SO3A) and the rest (feed CGR), which a junction recombines into S13.

Model (DESIGN.md D-005 to D-010):
- oleum tower C-101: the gas is cooled from 453.15 K to 333.15 K and gives up SO3 to circulating
  32 wt% oleum fed at 323.15 K; the sump leaves at 338.15 K; the circulation follows from the
  tower's adiabatic energy balance. SO3 absorption is a physical dissolution (no reaction);
- pump tank V-101: the sump oleum, the 98.5 wt% trim acid and the lean oleum return mix; the water
  of the acid reacts with free SO3 (SO3 + H2O -> H2SO4, all of the water), adiabatic;
- loop pump P-101 and oleum cooler E-101 (to 323.15 K), then the loop splits to the tower, to the
  SO3 evaporator and to the product (32 wt% oleum through the product cooler E-104 to 313.15 K);
- SO3 distillation: interchanger E-102 (rich side heated by the lean side, 15 K approach), the
  evaporator E-103 on MP steam strips the 32 wt% oleum to 20 wt% at its boiling point at
  115 kPa(a), and the SO3 vapour is condensed and subcooled to 311.15 K in E-105.

Enthalpies, one basis throughout (kJ/kmol of each component, formation from the elements at
298.15 K):
- gas: ideal gas, dHf_298 and cp_R of process/materials.yaml (chemicals: CRC, ATcT; cp Poling);
- liquid SO3: the gas's dHf_298 less the vaporization enthalpy of SO3 at 298.15 K from the NBS
  tables (SO3 g -395.72, l -441.04 kJ/mol: 45.32 kJ/mol), cp 3.22 kJ/(kg K) (Veolia bulletin);
- SO3 dissolved in oleum: the gas's enthalpy at the same temperature less the desorption enthalpy
  of SO3 from 20 to 30 wt% oleum, calculated below by Clausius-Clapeyron from vapour pressures at
  20 C and atmospheric boiling points (Veolia bulletin; Brand and Rutherford 1952 credited there).
  The desorption enthalpy is so the same at every temperature, as the Clausius-Clapeyron fit
  that gives it, the oleum vapour pressures and the boiling points all take it (ASSUMED, D-009);
- H2SO4 in oleum and in the trim acid: liquid H2SO4 of the NBS tables (-813.989 kJ/mol), its
  heat of mixing with SO3 and water taken as zero (ASSUMED, D-009: an order-of-magnitude
  estimate below, which likely understates it);
- water in the trim acid: liquid water of the NBS tables (-285.830 kJ/mol), its heat of dilution
  in the acid ASSUMED zero (D-009: the same estimate);
- liquid heat capacities: oleum 1.34 kJ/(kg K) (Veolia: 0.32 cal/(g C) for 20 to 30 wt%). The
  dissolved SO3 carries the gas's cp, so the H2SO4 of the oleum gets the cp that makes 32 wt%
  oleum average 1.34 kJ/(kg K) between 298.15 K and the evaporator's boiling point (ASSUMED,
  D-009); 98.5 wt% acid 1.416 kJ/(kg K) (NBS Cp of H2SO4 l, 138.91 J/(mol K)).

Every value is a concept estimate: the products' rates, temperatures, pressures, approaches and
pump data are ASSUMED (DESIGN.md); the property data come from the NBS tables, the Veolia bulletin
and single values from the chemicals 1.5.2 package (CRC Handbook and ATcT for dHf_298, Poling et
al. 5th ed. for cp; those works not read here).
"""

from __future__ import annotations

import math
from pathlib import Path

R = 8.314462618  # J/(mol K)
T0 = 298.15
G = 9.80665

# ---- components (process/materials.yaml; molar masses as in processes/sulfuric-acid-1)
MW = {"N2": 28.013, "O2": 31.999, "AR": 39.948, "SO2": 64.064, "SO3": 80.063, "H2SO4": 98.078, "H2O": 18.015}
GAS = ["N2", "O2", "AR", "SO2", "SO3"]
# ideal gas: dHf_298 (kJ/kmol) and cp/R polynomial a0..a4 (process/materials.yaml, Poling 5th ed.)
DHF_G = {"N2": 0.0, "O2": 0.0, "AR": 0.0, "SO2": -296800.0, "SO3": -395700.0}
CP_R = {
    "N2": [3.539, -0.000261, 7e-08, 1.57e-09, -9.9e-13],
    "O2": [3.63, -0.001794, 6.58e-06, -6e-09, 1.79e-12],
    "AR": [2.5, 0.0, 0.0, 0.0, 0.0],
    "SO2": [4.417, -0.002234, 2.344e-05, -3.271e-08, 1.393e-11],
    "SO3": [3.426, 0.006479, 1.691e-05, -3.356e-08, 1.59e-11],
}

# ---- property data
NBS_SO3_G, NBS_SO3_L = -395.72, -441.04  # kJ/mol, Wagman et al. 1982 (NBS tables), 298.15 K
DHVAP_SO3_298 = (NBS_SO3_G - NBS_SO3_L) * 1000.0  # kJ/kmol
H2SO4_L = -813989.0  # kJ/kmol, NBS tables
H2O_L = -285830.0  # kJ/kmol, NBS tables
CP_OLEUM = 1.34  # kJ/(kg K): Veolia bulletin, 0.32 cal/(g C) for 20-30 wt% oleum
CP_ACID = 138.91 / 98.078  # kJ/(kg K): NBS Cp of liquid H2SO4
CP_SO3_L = 3.22  # kJ/(kg K): Veolia bulletin, liquid SO3
# Oleum vapour pressure of SO3 at 20 C (mmHg, read from the Veolia bulletin's Figure 4B, credited
# there to Brand and Rutherford, J. Chem. Soc. 1952, 3916) and atmospheric boiling point (C, Veolia
# Table 3), per wt% free SO3.
P20_MMHG = {10: 0.40, 15: 0.63, 20: 1.05, 25: 1.7, 30: 2.55, 35: 4.5}
BP_C = {20: 142.0, 25: 131.0, 30: 121.0}

# ---- design basis (DESIGN.md)
S13 = {  # processes/sulfuric-acid-1 process/flowsheet.yaml stream S13, taken as stated (D-004)
    "pressure": 128.0, "temperature": 453.15, "flow": 120971.0,
    "y": {"N2": 0.826339, "O2": 0.0421792, "AR": 0.00983736, "SO2": 0.00608222, "SO3": 0.115562},
}
OLEUM_RATE = 12500.0  # kg/h of 32 wt% oleum, ASSUMED (D-002): 100 kt/a in 8000 h
SO3L_RATE = 2500.0  # kg/h of liquid SO3, ASSUMED (D-002): 20 kt/a in 8000 h
W_OLEUM = 0.32  # wt% free SO3 of the product and of the loop (D-003, D-006)
W_LEAN = 0.20  # wt% free SO3 of the evaporator's lean oleum, ASSUMED (D-008)
W_ACID = 0.985  # H2SO4 in the trim acid, sulfuric-acid-1's product S27 (D-004)
T_ACID, P_ACID = 313.15, 300.0  # sulfuric-acid-1 stream S27
T_LOOP = 323.15  # oleum to the tower after E-101 (US 9,849,419 B2: 40-70 C, preferred 50 C), D-006
T_GAS_OUT = 333.15  # gas leaving the tower, 10 K above the oleum fed, ASSUMED (D-006)
T_SUMP = 338.15  # tower sump, ASSUMED (D-006): sets the circulation
DP_TOWER = 3.0  # kPa, ASSUMED
P_TANK = 110.0  # kPa(a), pump tank V-101 (ASSUMED, D-006)
PUMP_HEAD, PUMP_EFF, MOTOR_EFF = 30.0, 0.70, 0.96  # m, -, - ASSUMED as sulfuric-acid-1 D-010
RHO_OLEUM = 1900.0  # kg/m3, ASSUMED for hot oleum (Veolia Table 3: SG 1.915-1.952 at 15.6 C, 20-30 wt%); discharge pressure only
DP_COOLER = 50.0  # kPa, ASSUMED
T_PRODUCT, P_PRODUCT = 313.15, 300.0  # oleum to storage, ASSUMED (D-002)
P_EVAP, P_COND = 115.0, 110.0  # kPa(a), ASSUMED (D-008)
APPROACH = 15.0  # K, E-102 interchanger, ASSUMED (D-008)
T_SO3L = 311.15  # liquid SO3 to storage (Veolia: store at 35-41 C), D-008
P_MPS = 900.0  # kPa(a), MP steam, ASSUMED (D-008)


def cp_int(comp: str, t1: float, t2: float) -> float:
    """Integral of cp dT for an ideal gas component, kJ/kmol."""
    a = CP_R[comp]
    def prim(t: float) -> float:
        return sum(a[k] * t ** (k + 1) / (k + 1) for k in range(5))
    return R * (prim(t2) - prim(t1))


def h_gas(kmol: dict, t: float) -> float:
    """Enthalpy flow of an ideal gas, kW (kmol/h in)."""
    return sum(n * (DHF_G[c] + cp_int(c, T0, t)) for c, n in kmol.items()) / 3600.0


def desorption_enthalpy() -> dict:
    """Desorption enthalpy of SO3 from oleum (kJ/kmol) by Clausius-Clapeyron between the vapour
    pressure at 20 C and the atmospheric boiling point, per strength with both data."""
    out = {}
    for w, bp in BP_C.items():
        p20 = P20_MMHG[w] * 101.325 / 760.0
        out[w] = R * math.log(101.325 / p20) / (1.0 / 293.15 - 1.0 / (bp + 273.15))  # J/mol = kJ/kmol
    return out


DH_DES_ALL = desorption_enthalpy()
DH_DES = sum(DH_DES_ALL.values()) / len(DH_DES_ALL)  # kJ/kmol, taken constant (ASSUMED, D-009)
H_SO3_DISS = DHF_G["SO3"] - DH_DES  # kJ/kmol at 298.15 K
H_SO3_LIQ = DHF_G["SO3"] - DHVAP_SO3_298


def p_so3_oleum(w: float, t: float) -> float:
    """SO3 partial pressure over oleum of strength w (mass fraction) at t (K), kPa: log-linear
    interpolation of the 20 C data, then Clausius-Clapeyron with DH_DES."""
    pct = w * 100.0
    keys = sorted(P20_MMHG)
    lo = max(k for k in keys if k <= pct)
    hi = min(k for k in keys if k >= pct)
    if lo == hi:
        p20 = P20_MMHG[lo]
    else:
        f = (pct - lo) / (hi - lo)
        p20 = math.exp(math.log(P20_MMHG[lo]) + f * (math.log(P20_MMHG[hi]) - math.log(P20_MMHG[lo])))
    return p20 * 101.325 / 760.0 * math.exp(DH_DES / R * (1.0 / 293.15 - 1.0 / t))


def t_boil(w_pct: int, p: float) -> float:
    """Boiling point of oleum at p (kPa(a)) from its atmospheric boiling point and DH_DES."""
    return 1.0 / (1.0 / (BP_C[w_pct] + 273.15) - R * math.log(p / 101.325) / DH_DES)


def liq(mass: dict) -> dict:
    """kg/h -> kmol/h."""
    return {c: m / MW[c] for c, m in mass.items()}


# Oleum's sensible heat: the dissolved SO3 follows the gas (so the desorption enthalpy DH_DES holds
# at every temperature), and the H2SO4 of the oleum takes the cp that makes the product strength
# average CP_OLEUM between T0 and the evaporator's boiling point (ASSUMED, D-009).
T_CP_HI = t_boil(int(round(W_LEAN * 100)), P_EVAP)
CP_H2SO4_OLEUM = (CP_OLEUM * (T_CP_HI - T0) - W_OLEUM * cp_int("SO3", T0, T_CP_HI) / MW["SO3"]) / (
    (1.0 - W_OLEUM) * (T_CP_HI - T0))  # kJ/(kg K)


def h_oleum(mass: dict, t: float) -> float:
    """Enthalpy flow of oleum (H2SO4 with dissolved SO3), kW."""
    n = liq(mass)
    h_so3 = n.get("SO3", 0.0) * (DHF_G["SO3"] + cp_int("SO3", T0, t) - DH_DES)
    h_acid = n.get("H2SO4", 0.0) * H2SO4_L + mass.get("H2SO4", 0.0) * CP_H2SO4_OLEUM * (t - T0)
    return (h_so3 + h_acid) / 3600.0


def t_oleum(mass: dict, h_kw: float) -> float:
    """Temperature of oleum with enthalpy flow h_kw (bisection; h_oleum rises with t)."""
    lo, hi = 250.0, 600.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if h_oleum(mass, mid) < h_kw:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def h_acid(mass: dict, t: float) -> float:
    """Enthalpy flow of the trim acid (liquid H2SO4 and water), kW."""
    n = liq(mass)
    h298 = n.get("H2SO4", 0.0) * H2SO4_L + n.get("H2O", 0.0) * H2O_L
    return (h298 + sum(mass.values()) * CP_ACID * (t - T0)) / 3600.0


def h_so3_liquid(kg: float, t: float) -> float:
    return (kg / MW["SO3"] * H_SO3_LIQ + kg * CP_SO3_L * (t - T0)) / 3600.0


def oleum(total: float, w: float) -> dict:
    return {"H2SO4": total * (1.0 - w), "SO3": total * w}


def mass_frac(mass: dict) -> dict:
    tot = sum(mass.values())
    return {c: m / tot for c, m in mass.items()}


def mole_frac(kmol: dict) -> dict:
    tot = sum(kmol.values())
    return {c: n / tot for c, n in kmol.items()}


def elements(mass: dict) -> dict:
    """kg/h of each element in a stream given by component mass flows."""
    atoms = {"N2": {"N": 2}, "O2": {"O": 2}, "AR": {"Ar": 1}, "SO2": {"S": 1, "O": 2}, "SO3": {"S": 1, "O": 3},
             "H2SO4": {"H": 2, "S": 1, "O": 4}, "H2O": {"H": 2, "O": 1}}
    aw = {"N": 14.0065, "O": 15.9995, "Ar": 39.948, "S": 32.064, "H": 1.008}
    out: dict = {}
    for c, m in mass.items():
        n = m / MW[c]
        for e, k in atoms[c].items():
            out[e] = out.get(e, 0.0) + n * k * aw[e]
    return out


def solve() -> dict:
    # ---- contact gas S13 and its accounting split
    y = S13["y"]
    norm = sum(y.values())
    y = {c: v / norm for c, v in y.items()}
    mw_gas = sum(y[c] * MW[c] for c in GAS)
    n_gas = S13["flow"] / mw_gas
    gas_in = {c: n_gas * y[c] for c in GAS}  # kmol/h

    # ---- product split and trim acid (H2SO4 balance: the trim acid's H2SO4 plus the acid its water forms)
    so3_in_oleum = OLEUM_RATE * W_OLEUM
    h2so4_in_oleum = OLEUM_RATE * (1.0 - W_OLEUM)
    acid = h2so4_in_oleum / (W_ACID + (1.0 - W_ACID) * MW["H2SO4"] / MW["H2O"])
    water = acid * (1.0 - W_ACID)
    so3_reacted = water / MW["H2O"] * MW["SO3"]
    absorbed = so3_in_oleum + SO3L_RATE + so3_reacted  # kg/h SO3 taken from the gas
    n_abs = absorbed / MW["SO3"]
    if n_abs >= gas_in["SO3"]:
        raise SystemExit("the products need more SO3 than the contact gas carries")
    rest = dict(gas_in)
    rest["SO3"] -= n_abs
    gas_out = dict(rest)  # the lean gas returned = the rest of the contact gas

    # ---- evaporator: rich 32 % in, lean 20 % out, SO3 vapour
    feed_evap = SO3L_RATE / (1.0 - (1.0 - W_OLEUM) / (1.0 - W_LEAN))
    lean = feed_evap - SO3L_RATE
    t_evap = t_boil(int(round(W_LEAN * 100)), P_EVAP)

    # ---- tower energy balance: circulation C at T_LOOP, sump (C + absorbed) at T_SUMP
    p_gas_out = S13["pressure"] - DP_TOWER
    h_gas_in = h_gas(gas_in, S13["temperature"])
    h_gas_out = h_gas(gas_out, T_GAS_OUT)
    # H(circ at T_LOOP) + h_gas_in = H(sump at T_SUMP) + h_gas_out, linear in C
    def resid(c: float) -> float:
        circ = oleum(c, W_OLEUM)
        sump = {"H2SO4": circ["H2SO4"], "SO3": circ["SO3"] + absorbed}
        return h_oleum(circ, T_LOOP) + h_gas_in - h_oleum(sump, T_SUMP) - h_gas_out
    r0, r1 = resid(0.0), resid(1.0e6)
    circ_rate = -r0 * 1.0e6 / (r1 - r0)
    circ = oleum(circ_rate, W_OLEUM)
    sump = {"H2SO4": circ["H2SO4"], "SO3": circ["SO3"] + absorbed}

    # ---- pump tank: sump + trim acid + lean return -> loop oleum (reaction SO3 + H2O -> H2SO4)
    acid_mass = {"H2SO4": acid * W_ACID, "H2O": water}
    lean_mass = oleum(lean, W_LEAN)
    # lean return temperature: E-102 lean side leaves APPROACH above the cold rich inlet (T_LOOP)
    t_lean_ret = T_LOOP + APPROACH
    tank_out = {
        "H2SO4": sump["H2SO4"] + acid_mass["H2SO4"] + lean_mass["H2SO4"] + water / MW["H2O"] * MW["H2SO4"],
        "SO3": sump["SO3"] + lean_mass["SO3"] - so3_reacted,
    }
    h_tank_in = h_oleum(sump, T_SUMP) + h_acid(acid_mass, T_ACID) + h_oleum(lean_mass, t_lean_ret)
    t_tank = t_oleum(tank_out, h_tank_in)
    loop_total = sum(tank_out.values())
    w_loop = tank_out["SO3"] / loop_total

    # ---- pump P-101: shaft power into the liquid, motor losses to ambient
    shaft = loop_total / 3600.0 * G * PUMP_HEAD / PUMP_EFF / 1000.0  # kW
    power = shaft / MOTOR_EFF
    t_pump = t_oleum(tank_out, h_oleum(tank_out, t_tank) + shaft)
    p_pump = P_TANK + RHO_OLEUM * G * PUMP_HEAD / 1000.0
    p_loop = p_pump - DP_COOLER

    # ---- cooler E-101
    q_e101 = h_oleum(tank_out, t_pump) - h_oleum(tank_out, T_LOOP)

    # ---- product cooler E-104
    prod = oleum(OLEUM_RATE, W_OLEUM)
    q_e104 = h_oleum(prod, T_LOOP) - h_oleum(prod, T_PRODUCT)

    # ---- interchanger E-102 and evaporator E-103
    rich = oleum(feed_evap, W_OLEUM)
    q_e102 = h_oleum(lean_mass, t_evap) - h_oleum(lean_mass, t_lean_ret)
    t_rich = t_oleum(rich, h_oleum(rich, T_LOOP) + q_e102)
    vap = {"SO3": SO3L_RATE / MW["SO3"]}
    q_e103 = h_gas(vap, t_evap) + h_oleum(lean_mass, t_evap) - h_oleum(rich, t_rich)

    # ---- condenser E-105
    q_e105 = h_gas(vap, t_evap) - h_so3_liquid(SO3L_RATE, T_SO3L)
    t_cond = 1.0 / (1.0 / (44.8 + 273.15) - R * math.log(P_COND / 101.325) / (546.8 * MW["SO3"]))  # Veolia bp, dHvap

    # ---- checks: mass, components (by element), energy
    feeds_mass = {
        "SO3A": {"SO3": absorbed},
        "CGR": {c: rest[c] * MW[c] for c in GAS},
        "ACID": acid_mass,
    }
    prods_mass = {
        "OLEUM": prod,
        "SO3L": {"SO3": SO3L_RATE},
        "RGAS": {c: gas_out[c] * MW[c] for c in GAS},
    }
    m_in = sum(sum(v.values()) for v in feeds_mass.values())
    m_out = sum(sum(v.values()) for v in prods_mass.values())
    el_in: dict = {}
    el_out: dict = {}
    for v in feeds_mass.values():
        for e, m in elements(v).items():
            el_in[e] = el_in.get(e, 0.0) + m
    for v in prods_mass.values():
        for e, m in elements(v).items():
            el_out[e] = el_out.get(e, 0.0) + m
    h_in = (h_gas({"SO3": n_abs}, S13["temperature"]) + h_gas(rest, S13["temperature"])
            + h_acid(acid_mass, T_ACID) + power + q_e103)
    h_out = (h_gas(gas_out, T_GAS_OUT) + h_oleum(prod, T_PRODUCT) + h_so3_liquid(SO3L_RATE, T_SO3L)
             + q_e101 + q_e104 + q_e105 + (power - shaft))

    # tank heat of reaction at 298.15 K and the estimate of D-009
    dh_rxn = H2SO4_L - H_SO3_DISS - H2O_L  # kJ/kmol
    q_rxn = water / MW["H2O"] * -dh_rxn / 3600.0
    # integral heat of solution of H2SO4 in 1.0 mol H2O (NBS: -841.791 against -813.989 kJ/mol for the
    # liquid), per mol of H2SO4 and so, on average, per mol of water between 0 and 1 mol per mol
    # H2SO4. The trim acid's water sits at about 0.08 mol per mol H2SO4, where each mol of water
    # releases more than this average: an order-of-magnitude estimate of the heat left out, which
    # likely understates it (D-009)
    nbs_mix_1to1 = (-841.791 - (-813.989)) * 1000.0  # kJ/kmol
    est_dilution = water / MW["H2O"] * abs(nbs_mix_1to1) / 3600.0

    # where the cooling and the steam come from (kW): the tower's gas cooling rests on the ASSUMED
    # gas outlet temperature, the absorption and desorption heats on the calculated DH_DES
    gas_sensible = h_gas(gas_in, S13["temperature"]) - h_gas(gas_in, T_GAS_OUT)
    q_absorption = n_abs * DH_DES / 3600.0  # the tower's absorption heat in the balance (DH_DES constant)
    q_desorption = SO3L_RATE / MW["SO3"] * DH_DES / 3600.0
    q_e103_sensible = h_oleum(rich, t_evap) - h_oleum(rich, t_rich)  # q_e103 = q_desorption + this

    # equilibrium driving forces in the tower
    y_out = gas_out["SO3"] / sum(gas_out.values())
    w_sump = sump["SO3"] / sum(sump.values())
    drive = {
        "top": {"p_gas": y_out * p_gas_out, "p_oleum": p_so3_oleum(W_OLEUM, T_LOOP)},
        "bottom": {"p_gas": S13["y"]["SO3"] / norm * S13["pressure"], "p_oleum": p_so3_oleum(w_sump, T_SUMP)},
    }

    return locals()


def fmt(x: float, nd: int = 2) -> float:
    return round(float(x), nd)


def comp(fracs: dict, nd: int = 6) -> dict:
    return {c: float(f"{v:.{nd}g}") for c, v in fracs.items()}


def cases(r: dict) -> dict:
    """The flowsheet's values, in its units (kPa(a), K, kg/h, kW) and composition bases."""
    gas_y = mole_frac(r["gas_in"])
    rest_y = mole_frac(r["rest"])
    loop_w = mass_frac(r["tank_out"])
    d = {
        "S1": {"pressure": S13["pressure"], "temperature": S13["temperature"], "flow": fmt(r["absorbed"]), "composition": {"SO3": 1.0}},
        "S2": {"pressure": S13["pressure"], "temperature": S13["temperature"], "flow": fmt(S13["flow"] - r["absorbed"]), "composition": comp(rest_y)},
        "S3": {"pressure": S13["pressure"], "temperature": S13["temperature"], "flow": fmt(S13["flow"]), "composition": comp(gas_y)},
        "S4": {"pressure": r["p_gas_out"], "temperature": T_GAS_OUT, "flow": fmt(S13["flow"] - r["absorbed"]), "composition": comp(rest_y)},
        "S5": {"pressure": S13["pressure"], "temperature": T_SUMP, "flow": fmt(sum(r["sump"].values())), "composition": comp(mass_frac(r["sump"]))},
        "S6": {"pressure": P_ACID, "temperature": T_ACID, "flow": fmt(r["acid"]), "composition": comp(mass_frac(r["acid_mass"]))},
        "S7": {"pressure": P_TANK, "temperature": fmt(r["t_tank"]), "flow": fmt(r["loop_total"]), "composition": comp(loop_w)},
        "S8": {"pressure": fmt(r["p_pump"], 1), "temperature": fmt(r["t_pump"]), "flow": fmt(r["loop_total"]), "composition": comp(loop_w)},
        "S9": {"pressure": fmt(r["p_loop"], 1), "temperature": T_LOOP, "flow": fmt(r["loop_total"]), "composition": comp(loop_w)},
        "S10": {"pressure": fmt(r["p_loop"], 1), "temperature": T_LOOP, "flow": fmt(r["circ_rate"]), "composition": comp(loop_w)},
        "S11": {"pressure": fmt(r["p_loop"], 1), "temperature": T_LOOP, "flow": fmt(r["feed_evap"]), "composition": comp(loop_w)},
        "S12": {"pressure": fmt(r["p_loop"], 1), "temperature": T_LOOP, "flow": fmt(OLEUM_RATE), "composition": comp(loop_w)},
        "S13": {"pressure": P_PRODUCT, "temperature": T_PRODUCT, "flow": fmt(OLEUM_RATE), "composition": comp(loop_w)},
        "S14": {"pressure": fmt(r["p_loop"] - DP_COOLER, 1), "temperature": fmt(r["t_rich"]), "flow": fmt(r["feed_evap"]), "composition": comp(loop_w)},
        "S15": {"pressure": P_EVAP, "temperature": fmt(r["t_evap"]), "flow": fmt(SO3L_RATE), "composition": {"SO3": 1.0}},
        "S16": {"pressure": P_EVAP, "temperature": fmt(r["t_evap"]), "flow": fmt(r["lean"]), "composition": comp(mass_frac(r["lean_mass"]))},
        "S17": {"pressure": P_EVAP - 3.0, "temperature": fmt(r["t_lean_ret"]), "flow": fmt(r["lean"]), "composition": comp(mass_frac(r["lean_mass"]))},
        "S18": {"pressure": P_COND, "temperature": T_SO3L, "flow": fmt(SO3L_RATE), "composition": {"SO3": 1.0}},
        "P1": {"duty": fmt(r["power"], 1)},
        "Q1": {"duty": fmt(r["q_e101"], 1)},
        "Q2": {"duty": fmt(r["q_e104"], 1)},
        "Q3": {"duty": fmt(r["q_e102"], 1)},
        "Q4": {"duty": fmt(r["q_e103"], 1)},
        "Q5": {"duty": fmt(r["q_e105"], 1)},
    }
    return {"design": d}


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    import json
    import os

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def main() -> None:
    r = solve()
    print("SO3 desorption enthalpy (kJ/mol) by strength:", {k: round(v / 1000, 2) for k, v in DH_DES_ALL.items()},
          "mean", round(DH_DES / 1000, 2))
    print(f"contact gas S13: {S13['flow']:.1f} kg/h, {sum(r['gas_in'].values()):.2f} kmol/h, SO3 {r['gas_in']['SO3'] * MW['SO3']:.1f} kg/h")
    print(f"SO3 absorbed {r['absorbed']:.2f} kg/h ({r['absorbed'] / (r['gas_in']['SO3'] * MW['SO3']):.1%} of the gas's SO3); "
          f"trim acid {r['acid']:.2f} kg/h, its water binds {r['so3_reacted']:.2f} kg/h SO3")
    print(f"evaporator feed {r['feed_evap']:.2f} kg/h at {W_OLEUM:.0%}, lean {r['lean']:.2f} kg/h at {W_LEAN:.0%}, boiling at {r['t_evap']:.2f} K and {P_EVAP} kPa(a)")
    print(f"circulation {r['circ_rate']:.1f} kg/h; sump {r['w_sump']:.4f} free SO3; loop after tank {r['w_loop']:.6f} at {r['t_tank']:.2f} K, after pump {r['t_pump']:.2f} K")
    print(f"duties kW: E-101 {r['q_e101']:.1f}, E-104 {r['q_e104']:.1f}, E-102 {r['q_e102']:.1f} (rich to {r['t_rich']:.2f} K), "
          f"E-103 steam {r['q_e103']:.1f}, E-105 {r['q_e105']:.1f}; P-101 {r['power']:.1f} kW (shaft {r['shaft']:.1f})")
    print(f"pure-SO3 condensing temperature at {P_COND} kPa(a): {r['t_cond']:.2f} K")
    print(f"tank reaction heat {r['q_rxn']:.1f} kW (dH {r['dh_rxn'] / 1000:.2f} kJ/mol); dilution heat left out, estimate (likely low) {r['est_dilution']:.1f} kW")
    for k, v in r["drive"].items():
        print(f"tower {k}: SO3 partial pressure gas {v['p_gas']:.2f} kPa > oleum {v['p_oleum']:.2f} kPa: {v['p_gas'] > v['p_oleum']}")
    print(f"mass in {r['m_in']:.3f}, out {r['m_out']:.3f}, diff {r['m_in'] - r['m_out']:.2e} kg/h")
    for e in sorted(r["el_in"]):
        print(f"  element {e}: in {r['el_in'][e]:.3f} out {r['el_out'].get(e, 0.0):.3f}")
    print(f"energy in {r['h_in']:.3f} kW, out {r['h_out']:.3f} kW, diff {r['h_in'] - r['h_out']:.2e} kW")
    cooling = r["q_e101"] + r["q_e104"] + r["q_e105"]
    print(f"cooling {cooling:.1f} kW: tower gas sensible heat (453 -> 333 K) {r['gas_sensible']:.1f} kW "
          f"({r['gas_sensible'] / cooling:.1%}), SO3 absorption {r['q_absorption']:.1f} kW, tank reaction {r['q_rxn']:.1f} kW, "
          f"SO3 condensation {r['q_e105']:.1f} kW; steam {r['q_e103']:.1f} kW = SO3 desorption {r['q_desorption']:.1f} kW "
          f"+ rich oleum heated to boiling {r['q_e103_sensible']:.1f} kW")
    print(f"cp of the H2SO4 in oleum {CP_H2SO4_OLEUM:.4f} kJ/(kg K) (32 wt% oleum averages {CP_OLEUM} between {T0} and {T_CP_HI:.2f} K)")
    steam_kwh = r["q_e103"] / SO3L_RATE
    print(f"steam heat per kg liquid SO3 {steam_kwh:.4f} kWh/kg; power per kg product {r['power'] / (OLEUM_RATE + SO3L_RATE):.5f} kWh/kg")
    assert abs(r["m_in"] - r["m_out"]) < 1e-6
    assert all(abs(r["el_in"][e] - r["el_out"][e]) < 1e-6 for e in r["el_in"])
    assert abs(r["h_in"] - r["h_out"]) < 1e-6
    assert abs(r["w_loop"] - W_OLEUM) < 1e-9
    assert abs(r["q_e103"] - r["q_desorption"] - r["q_e103_sensible"]) < 1e-6
    assert all(v["p_gas"] > v["p_oleum"] for v in r["drive"].values())
    write_balance_output(cases(r))


if __name__ == "__main__":
    main()
