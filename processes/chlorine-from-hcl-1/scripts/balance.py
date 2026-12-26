"""Material and energy balance of chlorine from HCl by catalytic oxidation (DESIGN.md D-002 to D-011).

Core has no model that closes this plant: aqueous HCl near its azeotrope, sulfuric acid drying and
a reactor on heat-transfer salt with two recycles (oxygen gas, recovered HCl). The script solves the
two recycles by direct substitution and gives every stream and duty of process/flowsheet.yaml:

- HCl guard bed and compressor, cooled fixed-bed reactor at a specified single-pass conversion
  (checked against the equilibrium by scripts/check_equilibrium.py), feed/effluent exchanger;
- quench and absorption of the unreacted HCl in recycled acid; desorption of HCl under pressure and
  removal of the reaction water under vacuum, so that all recovered HCl returns to the reactor;
- drying with sulfuric acid, compression, chlorine condensation (chilled water, then brine) and
  stripping of the liquid (Peng-Robinson, all interaction parameters zero, D-008);
- recycle of the uncondensed oxygen, a purge that holds its inerts, and the caustic purge scrubber.

Properties: ideal-gas formation enthalpies (Hfg of `chemicals`), heat capacities (HeatCapacityGas
of `thermo`), Peng-Robinson flashes (`thermo`), water from CoolProp (IAPWS-95), the heat of
solution and dilution of HCl from Parker (1965) NSRDS-NBS 2. Single facts with the method named
(library ADR 0037).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from functools import lru_cache
from pathlib import Path

from chemicals import Hfg
from CoolProp.CoolProp import PropsSI
from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, HeatCapacityGas, PRMIX

T0, R = 298.15, 8.314462618
AW = {"H": 1.008, "O": 15.999, "Cl": 35.45, "Ar": 39.948, "C": 12.011, "S": 32.06, "Na": 22.990}
FORMULA = {
    "HCL": {"H": 1, "Cl": 1}, "O2": {"O": 2}, "CL2": {"Cl": 2}, "H2O": {"H": 2, "O": 1},
    "AR": {"Ar": 1}, "ODCB": {"C": 6, "H": 4, "Cl": 2}, "H2SO4": {"H": 2, "S": 1, "O": 4},
    "NAOH": {"Na": 1, "O": 1, "H": 1}, "NACL": {"Na": 1, "Cl": 1}, "NACLO": {"Na": 1, "Cl": 1, "O": 1},
}
MM = {k: sum(AW[e] * n for e, n in f.items()) for k, f in FORMULA.items()}
CAS = {"HCL": "7647-01-0", "O2": "7782-44-7", "CL2": "7782-50-5", "H2O": "7732-18-5", "AR": "7440-37-1"}
_CP = {k: HeatCapacityGas(CASRN=c) for k, c in CAS.items()}
HFG = {k: Hfg(c) for k, c in CAS.items()}  # J/mol = kJ/kmol

# ---------------------------------------------------------------- design basis (DESIGN.md)
F_HCL, W_ODCB = 11019.9, 1.3521e-5  # kg/h and mass fraction: the whole HCl by-product of tdi-1, its stream S55 (D-002)
T_HCL, P_HCL = 258.15, 150.0        # K, kPa(a), tdi-1 S55 (D-002)
GOX_X = {"O2": 0.997115, "AR": 0.002885}  # asu-1's oxygen purity; the balance taken as argon (D-002)
HOURS = 8000.0
TOL_CLOSURE = 0.001  # kg/h, plant mass and each element at full precision; the rounded flowsheet has its own, 0.1 (D-010)
X_PASS = 0.85        # single-pass HCl conversion, Sumitomo's demonstration target (D-004)
HCL_O2 = 2.0         # mol HCl per mol O2 at the reactor inlet, a ratio of Sumitomo's equilibrium curves (D-004)
P_MIX, P_RIN, P_ROUT = 550.0, 520.0, 450.0     # kPa(a), ASSUMED (D-004)
T_RIN, T_ROUT = 523.15, 583.15                 # K, ASSUMED inside the patents' 473 to 653 K (D-004)
P_ABS, T_ABS_CW, T_ABS = 400.0, 308.15, 298.15  # kPa(a), K: cooling water, then chilled water (D-005)
X_ABS = 0.9995       # HCl absorbed, ASSUMED (D-005)
W_DES, W_VAC = 0.17, 0.22   # wt HCl of the desorber and dewatering bottoms, inside EP 1 981 806 B1's 15-21 and 20-28 % (D-006)
W_WATER_HCL = 0.001  # HCl in the water taken overhead, ASSUMED (D-006)
Y_RHCL_W = 0.005     # mole fraction of water in the recycled HCl, ASSUMED (D-006)
P_DES, P_VAC = 600.0, 15.0  # kPa(a), inside the patent's 2-10 and 0.05-0.2 bar (D-006)
T_AZ = 381.7         # K, boiling point of the azeotrope at 101.3 kPa (108.6 C), scaled with water's (D-006)
R_WAT, R_COND = 0.5, 0.15   # reflux of the water column; mol water per mol HCl in the desorber's overhead vapour, ASSUMED (D-006)
W_ACID_IN, W_ACID_OUT, X_DRY = 0.98, 0.78, 0.9995   # sulfuric acid; water removed, ASSUMED (D-007)
P_DRY, P_LIQ, N_STAGE, ETA = 370.0, 1600.0, 3, 0.75  # kPa(a), stages, isentropic efficiency (D-008)
T_CW = 308.15        # K after a cooling-water cooler (D-008)
T_CHW, T_BRINE = 285.15, 248.15  # K, condensing against chilled water and -30 C brine (D-008)
X_O2_PROD, N_TH = 0.0008, 6      # O2 in the product, Sumitomo's 0.08 %; theoretical stripping stages (D-008)
Y_INERT = 0.10       # argon in the recycle gas, ASSUMED (D-009)
NAOH_EXCESS, W_SALT, C_VENT = 1.10, 0.10, 1.0  # -, mass fraction, mg Cl2/m3 (BAT 8 of the CAK BREF, top) (D-009)
ETA_PUMP, RHO_ACID = 0.65, 1100.0  # ASSUMED (D-010)
COP_SPEC = {"chilled": 0.2038, "brine": 0.532}  # kWh per kWh of cold: utility-chiller, utility-brine-minus-30 (D-010)
DH_INF = -74840.0    # kJ/kmol, HCl(g) to infinite dilution at 298.15 K, Parker 1965 (D-006)
HF_WATER_L = -285830.0  # kJ/kmol, CODATA


# ---------------------------------------------------------------- helpers
def mass(c):
    return sum(n * MM[k] for k, n in c.items())


def add(*cs):
    out = {}
    for c in cs:
        for k, v in c.items():
            out[k] = out.get(k, 0.0) + v
    return out


def scale(c, f):
    return {k: v * f for k, v in c.items()}


def hg(c, t):
    """kJ/h of an ideal gas on the formation basis."""
    return sum(n * (HFG[k] + _CP[k].T_dependent_property_integral(T0, t)) for k, n in c.items() if n)


def cpg(c, t):
    return sum(n * _CP[k].T_dependent_property(t) for k, n in c.items() if n) / sum(c.values())


def hwl(t):
    return HF_WATER_L + (PropsSI("H", "T", t, "Q", 0, "Water") - PropsSI("H", "T", T0, "Q", 0, "Water")) * MM["H2O"] / 1000


def psat(t):
    return PropsSI("P", "T", t, "Q", 0, "Water") / 1000


def cp_acid(w):
    """kJ/(kg K) of hydrochloric acid, ASSUMED linear in strength (D-006)."""
    return 4.18 - 5.3 * w


def h_acid(c, t):
    """kJ/h of hydrochloric acid: heat of solution at its strength at 298 K, then its heat capacity.

    The relative apparent molar enthalpy is an own fit, 71 + 13250/n cal/mol, through Parker's
    values at n = 5 and 10 mol water per mol HCl (1.1 % off at n = 7)."""
    n = c["H2O"] / c["HCL"]
    phi_l = 4.184 * (71 + 13250 / n)
    return c["HCL"] * (HFG["HCL"] + DH_INF + phi_l) + c["H2O"] * HF_WATER_L + mass(c) * cp_acid(c["HCL"] * MM["HCL"] / mass(c)) * (t - T0)


def compress(c, t1, p1, p2, stages=1, t_inter=None):
    """(kW, outlet K, intercooling kW): isentropic ideal-gas stages of equal ratio with coolers between."""
    n = sum(c.values()) / 3600
    r, w, q, t = (p2 / p1) ** (1 / stages), 0.0, 0.0, t1
    for i in range(stages):
        cp = cpg(c, t + 40)
        t2 = t + t * (r ** (R / cp) - 1) / ETA
        w += (hg(c, t2) - hg(c, t)) / 3600
        if i < stages - 1:
            q += (hg(c, t2) - hg(c, t_inter)) / 3600
            t = t_inter
    return w, t2, q


LIQ = ["O2", "CL2", "AR", "HCL"]


@lru_cache(maxsize=1)
def flasher():
    con, prop = ChemicalConstantsPackage.from_IDs([CAS[k] for k in LIQ])
    kw = dict(Tcs=con.Tcs, Pcs=con.Pcs, omegas=con.omegas)
    gas = CEOSGas(PRMIX, kw, HeatCapacityGases=prop.HeatCapacityGases)
    liq = CEOSLiquid(PRMIX, kw, HeatCapacityGases=prop.HeatCapacityGases)
    return FlashVL(con, prop, liquid=liq, gas=gas)


def flash(c, **spec):
    """Peng-Robinson flash of a kmol/h dict: (vapour, liquid, H in kW)."""
    n = sum(c[k] for k in LIQ)
    r = flasher().flash(zs=[c[k] / n for k in LIQ], **spec)
    v = r.VF
    gas = {k: n * v * y for k, y in zip(LIQ, r.gas.zs)} if v > 0 else dict.fromkeys(LIQ, 0.0)
    return gas, {k: c[k] - gas[k] for k in LIQ}, n * r.H() / 3600, r


# ---------------------------------------------------------------- the balance
def liquefaction(dry):
    """Condensers and stripper of C-401: strip vapour returns to the condensers (D-008)."""
    p = P_LIQ * 1000
    strip = dict.fromkeys(LIQ, 0.0)
    for _ in range(80):
        gas_in = add({k: dry.get(k, 0.0) for k in LIQ}, strip)
        g1, l1, h1, _r = flash(gas_in, T=T_CHW, P=p)
        g2, l2, h2, _r = flash(g1, T=T_BRINE, P=p)
        liq = add(l1, l2)
        n = sum(liq.values())
        # stripping factor for the product's O2 over N_TH stages (Kremser), then the boil-up
        target = X_O2_PROD * n / liq["O2"]
        lo, hi = 1.0001, 50.0
        for _i in range(80):
            s = (lo + hi) / 2
            left = (s - 1) / (s ** (N_TH + 1) - 1)
            lo, hi = (s, hi) if left > target else (lo, s)
        probe = flash({"CL2": 0.99, "O2": 0.01, "AR": 1e-9, "HCL": 1e-9}, P=p, VF=0.0)[3]
        k_o2 = probe.gas.zs[0] / probe.liquids[0].zs[0]
        ks = {c: probe.gas.zs[i] / probe.liquids[0].zs[i] for i, c in enumerate(LIQ)}
        boil = s / k_o2 * n  # V = (S/K) L, L taken as the liquid fed to the stripper
        prod = {}
        for c in LIQ:
            if c == "CL2":
                continue
            sc = ks[c] * boil / n
            left = (sc - 1) / (sc ** (N_TH + 1) - 1) if abs(sc - 1) > 1e-6 else 1 / (N_TH + 1)
            prod[c] = liq[c] * left
        new = {c: liq[c] - prod[c] for c in prod}
        new["CL2"] = max(boil - sum(new.values()), 0.0)
        prod["CL2"] = liq["CL2"] - new["CL2"]
        d = sum(abs(new[k] - strip[k]) for k in LIQ)
        strip = new
        if d < 1e-8:
            break
    h_feed = flash({k: dry.get(k, 0.0) for k in LIQ}, T=T_CW, P=p)[2]
    h_strip = flash(strip, P=p, VF=1.0)[2]
    hl1, hg1 = flash(l1, P=p, VF=0.0)[2], flash(g1, T=T_CHW, P=p)[2]
    q_chw = h_feed + h_strip - hl1 - hg1
    q_brine = hg1 - flash(g2, T=T_BRINE, P=p)[2] - flash(l2, P=p, VF=0.0)[2]
    # the stripper bottoms leave at their own bubble point: one flash gives S25's temperature and enthalpy
    _g, _l, h_prod, bubble = flash(prod, P=p, VF=0.0)
    t_b = bubble.T
    q_reb = h_strip + h_prod - hl1 - flash(l2, P=p, VF=0.0)[2]
    q_prod = h_prod - flash(prod, T=T_CW, P=p)[2]
    return dict(gas=g2, prod=prod, t_b=t_b, k_o2=k_o2, s=s, boil=boil, q_chw=q_chw, q_brine=q_brine, q_reb=q_reb, q_prod=q_prod, x1=l1)


def balance():
    odcb = F_HCL * W_ODCB / MM["ODCB"]
    hcl = {"HCL": F_HCL * (1 - W_ODCB) / MM["HCL"]}
    rgas = {"O2": 100.0, "CL2": 14.7, "AR": 12.8, "HCL": 0.0}
    rhcl = {"HCL": 53.2, "H2O": 0.27}
    ox = 80.0
    for it in range(400):
        # reactor inlet: fresh oxygen from the HCl/O2 ratio
        n_hcl = hcl["HCL"] + rhcl["HCL"] + rgas["HCL"]
        ox = (n_hcl / HCL_O2 - rgas["O2"]) / GOX_X["O2"]
        gox = scale(GOX_X, ox)
        feed = add(hcl, gox, rhcl, rgas)
        xi = X_PASS * feed["HCL"] / 4
        prod = add(feed, {"HCL": -4 * xi, "O2": -xi, "CL2": 2 * xi, "H2O": 2 * xi})
        # absorber: gas saturated with water at T_ABS (over pure water, conservative)
        gas = {k: v for k, v in prod.items() if k not in ("H2O", "HCL")}
        gas["HCL"] = prod["HCL"] * (1 - X_ABS)
        gas["H2O"] = sum(gas.values()) * psat(T_ABS) / (P_ABS - psat(T_ABS))
        # acid loop: water leaves only with the water column's overhead, the gas and the recycled HCl
        w_out = prod["H2O"] - gas["H2O"] - rhcl["H2O"]           # kmol/h of water overhead
        wat = {"H2O": w_out, "HCL": w_out * MM["H2O"] * W_WATER_HCL / (1 - W_WATER_HCL) / MM["HCL"]}
        m_lean = mass(wat) * (W_DES - W_WATER_HCL) / (W_VAC - W_DES)
        lean = {"HCL": m_lean * W_VAC / MM["HCL"], "H2O": m_lean * (1 - W_VAC) / MM["H2O"]}
        weak = add(lean, wat)
        n_rh = prod["HCL"] - gas["HCL"] - wat["HCL"]
        new_rhcl = {"HCL": n_rh, "H2O": n_rh * Y_RHCL_W / (1 - Y_RHCL_W)}
        rich = add(weak, new_rhcl)
        # drying
        dry = {k: v for k, v in gas.items()}
        h2o_rem = gas["H2O"] * X_DRY
        dry["H2O"] = gas["H2O"] - h2o_rem
        liq = liquefaction(dry)
        top = dict(liq["gas"])
        inert_in = gox["AR"] - liq["prod"]["AR"]
        y_in = top["AR"] / sum(top.values())
        f_purge = min(max(inert_in / Y_INERT / sum(top.values()), 0.002), 0.5)
        new_rgas = scale(top, 1 - f_purge)
        d = sum(abs(new_rgas[k] - rgas[k]) for k in LIQ) + abs(new_rhcl["HCL"] - rhcl["HCL"])
        rgas, rhcl = new_rgas, new_rhcl
        if d < 1e-5:  # kmol/h, against flows of 50 to 560
            break
    purge = scale(top, f_purge)
    # the last ppm of water leaves with the product (carried by the flowsheet as its water)
    cl2 = add(liq["prod"], {"H2O": dry["H2O"]})
    m_w = h2o_rem * MM["H2O"]
    m_a = m_w * W_ACID_OUT / (W_ACID_IN - W_ACID_OUT)
    acid = {"H2SO4": m_a * W_ACID_IN / MM["H2SO4"], "H2O": m_a * (1 - W_ACID_IN) / MM["H2O"]}
    spent = add(acid, {"H2O": h2o_rem})
    # purge scrubber
    v_vent = (sum(purge.values()) - purge["CL2"] - purge["HCL"]) * 22.414  # m3/h dry at 273.15 K
    cl2_v = C_VENT * v_vent * 1e-6 / MM["CL2"]
    e_cl2, e_hcl = purge["CL2"] - cl2_v, purge["HCL"]
    naoh = NAOH_EXCESS * (2 * e_cl2 + e_hcl)
    caus = {"NAOH": naoh, "H2O": naoh * MM["NAOH"] / MM["H2O"]}
    salts = {"NAOH": naoh - 2 * e_cl2 - e_hcl, "NACL": e_cl2 + e_hcl, "NACLO": e_cl2}
    m_eff = mass(salts) / W_SALT
    vent = {"O2": purge["O2"], "AR": purge["AR"], "CL2": cl2_v}
    vent["H2O"] = sum(vent.values()) * psat(T_ABS_CW) / (101.3 - psat(T_ABS_CW))
    eff = add(salts, {"H2O": (m_eff - mass(salts)) / MM["H2O"]})
    scw = {"H2O": eff["H2O"] + vent["H2O"] - caus["H2O"] - e_cl2 - e_hcl}

    # ------------------------------------------------------------ energy (kW)
    p1, t_k1, _ = compress(hcl, T_HCL, P_HCL, P_MIX)
    # the oxygen and the recycle gas are let down (isenthalpic, ideal gas)
    h_mix = hg(hcl, t_k1) + hg(gox, 313.15) + hg(rhcl, 313.15) + hg(rgas, T_BRINE)

    def solve(c, h):
        lo, hi = 200.0, 1500.0
        for _i in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if hg(c, m) < h else (lo, m)
        return lo

    t_mix = solve(feed, h_mix)
    q_e101 = (hg(feed, T_RIN) - h_mix) / 3600
    q_r = (hg(feed, T_RIN) - hg(prod, T_ROUT)) / 3600           # to the salt and its boiler
    t_e101 = solve(prod, hg(prod, T_ROUT) - q_e101 * 3600)
    dh_r = 2 * HFG["H2O"] - 4 * HFG["HCL"]                       # kJ/kmol of the reaction as written (4 HCl)
    t_des, t_vac = (T_AZ / 373.124 * PropsSI("T", "P", p * 1000, "Q", 0, "Water") for p in (P_DES, P_VAC))
    # absorber: chilled section from 308 to 298 K, the rest to cooling water; acid out at 313 K
    gas_cw = dict(gas)
    dry_n = sum(v for k, v in gas.items() if k != "H2O")
    gas_cw["H2O"] = dry_n * psat(T_ABS_CW) / (P_ABS - psat(T_ABS_CW))
    q_chw1 = (hg(gas_cw, T_ABS_CW) - hg(gas, T_ABS) - (gas_cw["H2O"] - gas["H2O"]) * hwl(T_ABS)) / 3600
    t_rich = 313.15
    q_abs = (hg(prod, t_e101) + h_acid(lean, T_CW) - hg(gas, T_ABS) - h_acid(rich, t_rich)) / 3600 - q_chw1
    # rich/weak acid exchanger, 15 K approach at the hot end of the feed
    t_rich2 = t_des - 25.0
    q_e201 = (h_acid(rich, t_rich2) - h_acid(rich, t_rich)) / 3600
    t_weak = t_des - q_e201 * 3600 / (mass(weak) * cp_acid(W_DES))
    n36 = (0.64 / MM["H2O"]) / (0.36 / MM["HCL"])
    wv = R_COND * rhcl["HCL"]
    refl = {"H2O": wv, "HCL": wv / n36}
    q_c201 = (hg(add(rhcl, refl), t_rich2) - hg(rhcl, 313.15) - h_acid(refl, 313.15)) / 3600
    q_r201 = (hg(rhcl, 313.15) + h_acid(weak, t_des) - h_acid(rich, t_rich2)) / 3600 + q_c201
    # water column: overhead condensed at its saturation temperature
    t_top = PropsSI("T", "P", P_VAC * 1000, "Q", 0, "Water")
    lat = PropsSI("H", "P", P_VAC * 1000, "Q", 1, "Water") - PropsSI("H", "P", P_VAC * 1000, "Q", 0, "Water")
    q_c202 = (1 + R_WAT) * wat["H2O"] * MM["H2O"] * lat / 3.6e6
    h_wat = wat["H2O"] * hwl(t_top) + wat["HCL"] * (HFG["HCL"] + DH_INF)
    q_r202 = (h_wat + h_acid(lean, t_vac) - h_acid(weak, t_weak)) / 3600 + q_c202
    q_e202 = (h_acid(lean, t_vac) - h_acid(lean, T_CW)) / 3600
    pump1 = mass(rich) / RHO_ACID / 3600 * (P_DES + 100 - P_ABS) / ETA_PUMP
    pump2 = mass(lean) / RHO_ACID / 3600 * (P_ABS + 100 - P_VAC) / ETA_PUMP
    p3, t_k3, q_int = compress(dry, T_ABS, P_DRY, P_LIQ, N_STAGE, T_CW)
    q_aft = (hg(dry, t_k3) - hg(dry, T_CW)) / 3600
    cold = liq["q_chw"] + q_chw1
    refrig = COP_SPEC["chilled"] * cold + COP_SPEC["brine"] * liq["q_brine"]
    return dict(it=it, hcl=hcl, odcb=odcb, gox=gox, feed=feed, prod=prod, gas=gas, lean=lean, wat=wat, weak=weak, rich=rich,
                rhcl=rhcl, dry=dry, acid=acid, spent=spent, cl2=cl2, top=top, rgas=rgas, purge=purge, caus=caus, scw=scw,
                eff=eff, vent=vent, f_purge=f_purge, liq=liq, xi=xi, t_k1=t_k1, t_mix=t_mix, t_e101=t_e101, t_des=t_des,
                t_vac=t_vac, t_rich2=t_rich2, t_weak=t_weak, t_top=t_top, t_k3=t_k3, dh_r=dh_r, p1=p1, p3=p3, pump1=pump1, pump2=pump2,
                q_r=q_r, q_e101=q_e101, q_abs=q_abs, q_chw1=q_chw1, q_e201=q_e201, q_c201=q_c201, q_r201=q_r201, q_c202=q_c202,
                q_r202=q_r202, q_e202=q_e202, q_int=q_int, q_aft=q_aft, refrig=refrig, y_in=y_in)


def outputs(b):
    """Every value process/flowsheet.yaml cites from this script, in its units and basis."""
    q = b["liq"]
    out = {
        "S3": {"temperature": b["t_k1"]}, "S4": {"flow": mass(b["gox"])}, "S7": {"temperature": b["t_mix"]},
        "S10": {"temperature": b["t_e101"]}, "S15": {"temperature": b["t_rich2"]}, "S16": {"temperature": b["t_des"]},
        "S17": {"temperature": b["t_weak"]}, "S18": {"temperature": b["t_top"]}, "S19": {"temperature": b["t_vac"]},
        "S20": {"temperature": b["t_vac"]}, "S21": {"flow": mass(b["acid"])}, "S25": {"temperature": q["t_b"]},
        "S29": {"flow": mass(b["caus"])}, "S30": {"flow": mass(b["scw"])},
    }
    steam1 = min(b["q_r"], b["q_r201"])  # the salt boiler's steam goes to the desorber first (D-010)
    duties = {
        "Q1": b["p1"], "Q2": b["q_e101"], "Q3": steam1, "Q4": b["q_r"] - steam1, "Q5": b["q_abs"], "Q6": b["q_chw1"],
        "Q7": b["pump1"], "Q8": b["pump2"], "Q9": b["q_e201"], "Q10": b["q_c201"], "Q11": b["q_r202"] - b["q_r"] + steam1,
        "Q12": b["q_c202"], "Q13": b["q_e202"], "Q14": b["p3"], "Q15": b["q_int"] + b["q_aft"], "Q16": q["q_chw"],
        "Q17": q["q_brine"], "Q18": q["q_reb"], "Q19": q["q_prod"],
    }
    out = {k: {a: round(v, 2) for a, v in d.items()} for k, d in out.items()}
    out.update({k: {"duty": round(v, 1)} for k, v in duties.items()})
    return out


def splits(b):
    """Recoveries of the component separators and the purge split of the flowsheet."""
    q = b["liq"]
    gas_h2o = b["gas"]["H2O"] / (b["prod"]["H2O"] + b["lean"]["H2O"])
    return {
        "C101 gas": {"HCL": b["gas"]["HCL"] / (b["prod"]["HCL"] + b["lean"]["HCL"]), "H2O": gas_h2o},
        "C201 gas": {k: b["rhcl"][k] / b["rich"][k] for k in ("HCL", "H2O")},
        "C202 water": {k: b["wat"][k] / b["weak"][k] for k in ("HCL", "H2O")},
        "C301 spent": {"H2O": 1 - b["dry"]["H2O"] / (b["gas"]["H2O"] + b["acid"]["H2O"])},
        "C401 liquid": {k: q["prod"][k] / b["dry"][k] for k in LIQ},
        "X401 purge": b["f_purge"],
        "R501": {"CL2": 1 - b["vent"]["CL2"] / b["purge"]["CL2"]},
        "V501 bleed": {"H2O": b["eff"]["H2O"] / (b["eff"]["H2O"] + b["vent"]["H2O"])},
    }


def main():
    b = balance()
    m = b["cl2"]["CL2"] * MM["CL2"]
    names = ("hcl", "gox", "feed", "prod", "gas", "lean", "wat", "weak", "rich", "rhcl", "dry", "acid", "spent", "cl2",
             "top", "rgas", "purge", "caus", "scw", "eff", "vent")
    for k in names:
        n = sum(b[k].values())
        print(f"{k:6s} {mass(b[k]):10.2f} kg/h {n:9.3f} kmol/h  " + ", ".join(f"{i} {v / n:.5f}" for i, v in b[k].items()))
    out = outputs(b)
    print("duties, kW: " + ", ".join(f"{k} {v['duty']}" for k, v in out.items() if k[0] == "Q"))
    print("temperatures, K: " + ", ".join(f"{k} {v['temperature']}" for k, v in out.items() if "temperature" in v))
    for k, v in splits(b).items():
        print(f"split {k}: {v}")
    print(f"chlorine {m:.1f} kg/h Cl2 ({m * HOURS / 1e6:.1f} kt/a), {100 * b['cl2']['CL2'] / sum(b['cl2'].values()):.3f} mol% Cl2; "
          f"rich acid {100 * b['rich']['HCL'] * MM['HCL'] / mass(b['rich']):.2f} wt% HCl")
    print(f"per kg Cl2: HCl {mass(b['hcl']) / m:.4f} kg (stoichiometry 1.0285), O2 {b['gox']['O2'] * MM['O2'] / m:.4f} kg "
          f"(0.2257), oxygen gas {mass(b['gox']) / m:.4f} kg, sulfuric acid {mass(b['acid']) / m * 1000:.1f} g")
    shaft = b["p1"] + b["p3"] + b["pump1"] + b["pump2"]
    print(f"power: shaft {shaft:.1f} kW + refrigeration {b['refrig']:.1f} kW = {(shaft + b['refrig']) / m * 1000:.1f} kWh/t Cl2; "
          f"heat import {out['Q11']['duty'] + out['Q18']['duty']:.1f} kW; stripper S {b['liq']['s']:.3f}, K(O2) {b['liq']['k_o2']:.1f}")
    print(f"reaction heat {-b['dh_r'] / 2000:.2f} kJ/mol Cl2 at 298 K; reactor to salt {b['q_r']:.1f} kW; "
          f"compressor outlets {b['t_k1']:.1f} and {b['t_k3']:.1f} K")
    # closure of the plant: elements and energy
    ins = add(b["hcl"], b["gox"], b["acid"], b["caus"], b["scw"])
    outs = add(b["cl2"], b["wat"], b["spent"], b["eff"], b["vent"])
    gaps = {e: sum((ins.get(k, 0) - outs.get(k, 0)) * f.get(e, 0) for k, f in FORMULA.items()) * AW[e] for e in ("H", "Cl", "O", "Ar", "S", "Na")}
    print(f"mass in {mass(ins):.3f}, out {mass(outs):.3f} kg/h; in - out, kg/h: mass {mass(ins) - mass(outs):.2e}, "
          + ", ".join(f"{e} {v:.2e}" for e, v in gaps.items()))
    gaps["mass"] = mass(ins) - mass(outs)
    if still_open := {k: v for k, v in gaps.items() if not abs(v) <= TOL_CLOSURE}:
        raise SystemExit(f"balance open by more than {TOL_CLOSURE} kg/h: {still_open} (D-010)")
    # energy from the HCl, oxygen and power to the liquid chlorine, the water and the purge gas; the
    # sulfuric acid's and the scrubber's heats are outside (D-010)
    d = {k: v["duty"] for k, v in out.items() if k[0] == "Q"}
    prod = {k: b["liq"]["prod"][k] for k in LIQ}
    h_cl2 = sum(prod[k] * HFG[k] for k in LIQ) / 3600 + flash(prod, T=T_CW, P=P_LIQ * 1000)[2]
    e_in = (hg(b["hcl"], T_HCL) + hg(b["gox"], 313.15)) / 3600 + sum(d[q] for q in ("Q1", "Q7", "Q8", "Q11", "Q14", "Q18"))
    e_out = h_cl2 + (b["wat"]["H2O"] * hwl(b["t_top"]) + b["wat"]["HCL"] * (HFG["HCL"] + DH_INF) + hg(b["purge"], T_BRINE)
                     + (b["gas"]["H2O"] - b["dry"]["H2O"]) * hg({"H2O": 1.0}, T_ABS)) / 3600
    e_out += sum(d[q] for q in ("Q5", "Q6", "Q10", "Q12", "Q13", "Q15", "Q16", "Q17", "Q19"))
    print(f"energy in - out {e_in - e_out:.1f} kW of {sum(d[q] for q in ('Q5', 'Q6', 'Q10', 'Q12', 'Q13', 'Q15', 'Q16', 'Q17', 'Q19')):.0f} kW removed")
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
