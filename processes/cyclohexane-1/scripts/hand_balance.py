"""Hand balance, equilibrium check and product exergy of cyclohexane-1 (DESIGN.md D-004 to D-013).

Run with `cheme run scripts/hand_balance.py` (or any Python with chemicals 1.5.2 and thermo
0.6.1); prints, writes nothing. No flowsheet value cites this script: the stream values are
DWSIM's (process/simulation-run.json); this script gives the first numbers (the feed flows, the
tear guess of process/simulation.yaml) and three cross-checks:

1. Stoichiometric hand balance of the hydrogen loop for the ASSUMED design values of DESIGN.md
   (benzene conversion 0.9999 per pass, 1 in 10 000 of the benzene to methylcyclopentane,
   hydrogen 1.8 times the stoichiometric need at the reactor inlet, 4 % of the separator gas
   purged; dissolved gas in the separator liquid taken as 1.2 mol% hydrogen, a guess the DWSIM
   flash replaces).
2. Distance of the main reaction from equilibrium at the reactor outlet: ideal-gas K(T) from the
   formation enthalpies, entropies and heat-capacity polynomials of process/materials.yaml
   (chemicals 1.5.2 / thermo 0.6.1, written there with their methods), against the outlet's
   partial pressures of the hand balance.
3. The standard chemical exergy of the liquid product (allocation, D-013): ideal-gas Gibbs energy
   of formation from the same data plus the standard element exergies of Szargut, Morris and
   Steward (1988, reference environment II: C 410.26 kJ/mol, H2 236.09 kJ/mol; element
   entropies graphite 5.74, H2 130.68 J/(mol K)), less the Gibbs energy of condensation
   RT ln(P0/Psat) at 298.15 K (vapour pressure from thermo); impurities (0.2 wt%) counted as
   cyclohexane, physical exergy at 313 K neglected.
4. The exergy of the exported steam per kWh of heat raised in R-101 (allocation, D-013):
   saturated steam at 600 kPa(a) from boiler feed water at 378.15 K (ASSUMED), dead state liquid
   water at 298.15 K and 101.325 kPa, IAPWS-95 through thermo.
"""
import math

R = 8.314462618  # J/(mol K)
T0, P0 = 298.15, 101325.0

# process/materials.yaml ideal-gas data (chemicals 1.5.2; cp/R fitted to thermo 0.6.1 TRCIG/HEOS_FIT)
IG = {
    "BZ": (83180.0, 269.2, [-4.15483, 0.0532689, -1.37596e-05, -2.7343e-08, 1.77774e-11]),
    "CYH": (-122080.0, 298.19, [0.997103, 0.0153923, 0.000128252, -1.81379e-07, 7.56539e-11]),
    "H2": (0.0, 130.7, [2.65667, 0.0059255, -1.51667e-05, 1.69621e-08, -6.86071e-12]),
}
MW = {"BZ": 78.112, "TOL": 92.138, "CYH": 84.159, "MCH": 98.186, "MCP": 84.159, "H2": 2.0159, "N2": 28.013}


def h_s(comp, T):
    """Ideal-gas H (J/mol) and S at 1 bar (J/(mol K)) at T from the 298.15 K data."""
    h0, s0, a = IG[comp]
    def cp(t):
        return R * sum(c * t**i for i, c in enumerate(a))
    n = 400
    dt = (T - T0) / n
    dh = ds = 0.0
    for i in range(n):
        t = T0 + (i + 0.5) * dt
        dh += cp(t) * dt
        ds += cp(t) / t * dt
    return h0 + dh, s0 + ds


def dG_rxn(T):
    """C6H6 + 3 H2 -> C6H12, ideal gas, standard state 1 bar: dH, dG in J/mol."""
    hb, sb = h_s("BZ", T)
    hc, sc = h_s("CYH", T)
    hh, sh = h_s("H2", T)
    dh = hc - hb - 3 * hh
    ds = sc - sb - 3 * sh
    return dh, dh - T * ds


# ---- 1. hand balance (kmol/h) -------------------------------------------------------------
product_target = 12500.0          # kg/h, 100 kt/a in 8000 h (D-002)
x_bz = 0.9999                     # benzene conversion per pass (D-005)
f_mcp = 1.0e-4                    # share of the benzene converted to methylcyclopentane (D-005)
h2_ratio = 1.8 * 3                # H2 per benzene at the reactor inlet (D-004, US 4,108,912)
purge = 0.04                      # fraction of the separator gas purged (D-006)
loss_cyh = 0.0025                 # cyclohexane to purge and off-gas, first guess (D-006)
y_bz, y_tol = 0.999, 0.001        # hda-1 benzene, mole fractions (D-003)
y_h2, y_n2 = 0.998996, 0.00100356 # hydrogen-1 product S17, mole fractions (D-003)

mw_feed = y_bz * MW["BZ"] + y_tol * MW["TOL"]
n_prod_cyh = product_target / MW["CYH"]        # product taken as cyclohexane by mass for sizing
n_bz = n_prod_cyh / (x_bz * (1 - loss_cyh))    # benzene in the fresh feed
n_feed = n_bz / y_bz
n_tol = n_feed * y_tol
m_feed = n_feed * mw_feed
h2_cons = 3 * (n_bz + n_tol) * x_bz
h2_in = h2_ratio * n_bz
h2_sep = h2_in - h2_cons
h2_diss = 0.012 * n_bz                          # guess: 1.2 mol% H2 in the separator liquid
h2_gas = h2_sep - h2_diss
h2_purge = purge * h2_gas
h2_rec = h2_gas - h2_purge
h2_mu = h2_cons + h2_purge + h2_diss
n_mu = h2_mu / y_h2
m_mu = n_mu * (y_h2 * MW["H2"] + y_n2 * MW["N2"])
print(f"fresh feed {m_feed:.1f} kg/h ({n_feed:.3f} kmol/h, benzene {n_bz:.3f}, toluene {n_tol:.4f})")
print(f"H2 at inlet {h2_in:.1f}, consumed {h2_cons:.1f}, purge {h2_purge:.2f}, dissolved {h2_diss:.2f}, recycle {h2_rec:.1f} kmol/h")
print(f"make-up {n_mu:.2f} kmol/h = {m_mu:.1f} kg/h; H2 used/fed {h2_cons / h2_mu:.4f}")
n2_mu = n_mu * y_n2
print(f"N2 in with the make-up {n2_mu:.3f} kmol/h; at steady state ~{n2_mu / (purge * (h2_gas + 1)) * 100:.1f} mol% N2 in the recycle (N2 leaving with the purge only)")

# ---- 2. equilibrium at the reactor outlet --------------------------------------------------
T_out, P_out = 503.15, 2700.0     # K, kPa(a) (D-004)
dh298, _ = dG_rxn(T0)
print(f"heat of reaction (ideal gas, 298.15 K) {dh298 / 1000:.2f} kJ/mol = {-dh298 / MW['CYH']:.0f} kJ/kg cyclohexane")
dh, dg = dG_rxn(T_out)
K = math.exp(-dg / (R * T_out))
n_out = {"BZ": n_bz * (1 - x_bz), "CYH": n_bz * x_bz, "H2": h2_in - h2_cons}
n_tot = sum(n_out.values()) + n_tol + n_mu * y_n2 / purge
p = {k: v / n_tot * P_out / 100.0 for k, v in n_out.items()}  # bar
Q = p["CYH"] / (p["BZ"] * p["H2"] ** 3)
y_bz_eq = n_out["CYH"] / (K * p["H2"] ** 3) / n_tot
print(f"T_out {T_out} K: dH {dh / 1000:.1f} kJ/mol, K {K:.3e} bar^-3; reaction quotient at 0.9999 conversion {Q:.3e}")
print(f"equilibrium benzene/cyclohexane at the outlet {1 / (K * p['H2'] ** 3):.2e} (design 1e-4): far from equilibrium, conversion set by the catalyst")
for T in (523.15, 573.15, 623.15):
    _, g = dG_rxn(T)
    k = math.exp(-g / (R * T))
    print(f"  at {T:.2f} K the equilibrium benzene/cyclohexane ratio is {1 / (k * p['H2'] ** 3):.2e}")

# ---- 3. chemical exergy of liquid cyclohexane ----------------------------------------------
S_el = 6 * 5.74 + 6 * 130.68
dGf = IG["CYH"][0] - T0 * (IG["CYH"][1] - S_el)
ex_el = 6 * 410.26e3 + 6 * 236.09e3
try:
    from thermo import Chemical
    psat = Chemical("110-82-7").VaporPressure(T0)
except Exception:  # pragma: no cover - thermo missing
    psat = 13000.0
ex_l = dGf + ex_el - R * T0 * math.log(P0 / psat)
print(f"cyclohexane: dGf(g) {dGf / 1000:.2f} kJ/mol, Psat(298 K) {psat:.0f} Pa, ex_ch(l) {ex_l / 1000:.1f} kJ/mol = {ex_l / MW['CYH']:.0f} kJ/kg")

# ---- 4. exergy of the exported steam per kWh of heat raised (allocation, D-013) -------------
# Saturated steam at 600 kPa(a) raised from boiler feed water at 378.15 K (ASSUMED deaerator
# outlet); dead state liquid water at 298.15 K, 101.325 kPa; IAPWS-95 through thermo.
try:
    from chemicals.iapws import iapws95_Tsat
    from thermo import IAPWS95Gas, IAPWS95Liquid
except Exception:  # pragma: no cover - thermo missing
    raise SystemExit(0)
M_W = 18.015268e-3
P_ST = 6.0e5
t_sat = iapws95_Tsat(P_ST)


def hs(ph):
    return ph.H() / M_W / 1e3, ph.S() / M_W / 1e3  # kJ/kg, kJ/(kg K)


h_0, s_0 = hs(IAPWS95Liquid(T=T0, P=P0, zs=[1.0]))
h_b, s_b = hs(IAPWS95Liquid(T=378.15, P=1.0e6, zs=[1.0]))
h_g, s_g = hs(IAPWS95Gas(T=t_sat + 0.01, P=P_ST, zs=[1.0]))  # 0.01 K above saturation: the vapour root
q = h_g - h_b
ex_add = ((h_g - h_0) - T0 * (s_g - s_0)) - ((h_b - h_0) - T0 * (s_b - s_0))
print(f"steam 600 kPa(a): Tsat {t_sat:.2f} K, heat {q:.1f} kJ/kg, exergy added {ex_add / q * 3600:.1f} kJ per kWh of heat")
