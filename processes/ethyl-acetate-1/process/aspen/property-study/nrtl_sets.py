"""The two NRTL parameter sets compared in the property study (DESIGN.md D-014), for the three
pairs of the issue (ester/water, ethanol/water, ethanol/ester), and the NRTL expressions used to
screen them. Aspen's convention throughout: tau_ij = a_ij + b_ij / T (T in K), G_ij = exp(-c_ij tau_ij).

(A third set, the published one of Lai et al. 2007, was compared locally; its coefficients are not
published here, D-007 and ADR 0037.) Each number below is one fact with its source, entered for this comparison only; none of the sets is
a table copied from its source (only the three pairs of the question, the acid pairs are not given).

  ASPEN   Aspen Plus V14, retrieved and printed by a run with PROPERTY-REP PARAMS:
          ETOH/EAC and ETOH/H2O from the databank VLE-IG (the plant's model, as in
          process/aspen/ethyl-acetate-1.inp); EAC/H2O from the databank LLE-ASPEN (valid 273 to
          343.55 K), which the plant's model did not retrieve (VLE-IG holds no pair for it).
  DWSIM   DWSIM 9.0.5's own NRTL package, read from the package by the cheme worker
          (integrations.dwsim.solve with details): A12, A21 in cal/mol, alpha12, tau = A / (R T),
          R = 1.98721 cal/(mol K), converted to b = A / R in K (a = 0).
"""
import math

R_CAL = 1.98721  # cal/(mol K)

# (i, j): (a_ij, b_ij, a_ji, b_ji, c)  with i listed first
ASPEN = {
    ("ETOH", "EAC"): (-1.1512, 524.424, -0.2431, 282.956, 0.3),
    ("ETOH", "H2O"): (-0.8009, 246.18, 3.4578, -586.081, 0.3),
    ("EAC", "H2O"): (-3.7198, 1286.14, 9.4632, -1705.68, 0.2),
}
# DWSIM: pair stored as (EAC, ETOH): A12 = 305.6041, A21 = 330.5105, alpha 0.2988;
# (ETOH, H2O): -57.9601, 1241.7396, 0.2937; (EAC, H2O): 1285.988, 1606.082, 0.4393
DWSIM = {
    ("EAC", "ETOH"): (0.0, 305.6041 / R_CAL, 0.0, 330.5105 / R_CAL, 0.2988),
    ("ETOH", "H2O"): (0.0, -57.9601 / R_CAL, 0.0, 1241.7396 / R_CAL, 0.2937),
    ("EAC", "H2O"): (0.0, 1285.988 / R_CAL, 0.0, 1606.082 / R_CAL, 0.4393),
}
SETS = {"Aspen": ASPEN, "DWSIM": DWSIM}
NAMES = ["ETOH", "EAC", "H2O"]


def pairs(setname):
    """(tau a, tau b, alpha) matrices of a set over NAMES; a pair not in the set is ideal (zero)."""
    n = len(NAMES)
    a = [[0.0] * n for _ in range(n)]
    b = [[0.0] * n for _ in range(n)]
    c = [[0.0] * n for _ in range(n)]
    for (p, q), (aij, bij, aji, bji, alpha) in SETS[setname].items():
        i, j = NAMES.index(p), NAMES.index(q)
        a[i][j], b[i][j], a[j][i], b[j][i] = aij, bij, aji, bji
        c[i][j] = c[j][i] = alpha
    return a, b, c


def ln_gamma(setname, T, x):
    """ln gamma_i of the NRTL model (x over NAMES)."""
    a, b, c = pairs(setname)
    n = len(NAMES)
    tau = [[a[i][j] + b[i][j] / T for j in range(n)] for i in range(n)]
    G = [[math.exp(-c[i][j] * tau[i][j]) for j in range(n)] for i in range(n)]
    out = []
    for i in range(n):
        s1 = sum(x[j] * tau[j][i] * G[j][i] for j in range(n)) / sum(x[k] * G[k][i] for k in range(n))
        s2 = 0.0
        for j in range(n):
            den = sum(x[k] * G[k][j] for k in range(n))
            s2 += x[j] * G[i][j] / den * (
                tau[i][j] - sum(x[m] * tau[m][j] * G[m][j] for m in range(n)) / den
            )
        out.append(s1 + s2)
    return out


def ln_gamma_inf(setname, T, solute, solvent):
    x = [0.0] * len(NAMES)
    x[NAMES.index(solvent)] = 1.0
    x[NAMES.index(solute)] = 1e-12
    x[NAMES.index(solvent)] = 1 - 1e-12
    return ln_gamma(setname, T, x)[NAMES.index(solute)]
