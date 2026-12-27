"""Arithmetic checks of acetic-anhydride-1 against open data (DESIGN.md D-015).

Reads only the entry's own process/flowsheet.yaml and process/materials.yaml and the open
`thermo` / `chemicals` packages (vapour pressures, liquid heat capacities, enthalpies of
vaporisation, heats of formation per source). It fills no value and writes nothing: it prints,
and every number it prints names its basis. Where a check and the design disagree both numbers
are the result; the design is left alone.

Run (no CI job runs it, it needs the `props` extra of the core project, issue #1878):

    uv run --project <core> --extra props cheme run scripts/check_open_data.py

Sections: 1 vapour pressure bases; 2 ketene thermochemistry and the reaction enthalpy's phase
basis; 3 energy balance of every column, exchanger, reactor and the whole plant; 4 Underwood
minimum reflux and Fenske minimum stages of C-201 and C-202 (top, bottoms, end to end, on two
vapour pressure bases) and reachability; 5 stream states against bubble and dew points;
6 the two neglected vapour terms (absorber vent, ketene gas wetness).

Bases: "package" = Peng-Robinson vapour pressure from the critical data of materials.yaml (what
the DWSIM Peng-Robinson package implements); "correlated" = the fitted correlation `thermo`
selects for the component (acetic acid and anhydride: Wagner, water: IAPWS-95). Mixtures are
ideal solutions (ASSUMED: no open activity coefficient data were read for acid/anhydride);
acetic acid vapour association is not in either basis.
"""

import math
from pathlib import Path

import yaml
from thermo import Chemical
from thermo.eos import PR

ROOT = Path(__file__).resolve().parent.parent
FS = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
MAT = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
R = 8.314462618e-3  # kJ/(mol K)
T0 = 298.15
CAS = {c["id"]: c["cas"] for c in MAT["components"]}
MW = {c["id"]: c["molar_mass"] for c in MAT["components"]}
COMP = {c["id"]: c for c in MAT["components"]}
HFG = {k: v["ideal_gas"]["dHf_298"] / 1000 for k, v in COMP.items() if "ideal_gas" in v}
CPR = {k: v["ideal_gas"]["cp_R"] for k, v in COMP.items() if "ideal_gas" in v}
STREAM = {s["id"]: s for s in FS["streams"]}


def st(sid):
    d = STREAM[sid]["state"]["design"]
    if d.get("duty") is not None:
        return {"duty": d["duty"]["value"]}
    kgh = d["flow"]["value"]
    x = d["composition"]["values"]
    mw = sum(x[c] * MW[c] for c in x)
    n = {c: kgh / mw * x[c] for c in x if x[c] > 0}  # kmol/h
    return {"T": d["temperature"]["value"], "P": d["pressure"]["value"], "kg": kgh, "n": n}


def Q(sid):
    return STREAM[sid]["state"]["design"]["duty"]["value"]


# ---- property helpers ---------------------------------------------------------------------
_chem = {}


def chem(c):
    if c not in _chem:
        _chem[c] = Chemical(CAS[c])
    return _chem[c]


def dh_ig(c, t1, t2):
    a = CPR[c]
    f = lambda t: sum(a[i] * t ** (i + 1) / (i + 1) for i in range(5))
    return R * (f(t2) - f(t1))  # kJ/mol


def h_sens_liq(c, t):
    """Liquid sensible enthalpy from 298.15 K, kJ/mol: integral of thermo's liquid Cp."""
    ch = chem(c)
    cp = ch.HeatCapacityLiquid
    try:
        v = cp.T_dependent_property_integral(T0, t)
    except Exception:
        v = None
    if v is None:  # no liquid Cp for the species (DHA, NH3 dissolved): acetic anhydride's, ASSUMED
        v = chem("AC2O").HeatCapacityLiquid.T_dependent_property_integral(T0, t) * MW[c] / MW["AC2O"]
    return v / 1000


def hvap(c, t):
    return chem(c).EnthalpyVaporization.T_dependent_property(t) / 1000  # kJ/mol


HFL = {"ACOH": -483.58, "H2O": -285.825, "AC2O": -624.4}  # liquid, CRC/ATcT via chemicals.Hfl


def hf_check():
    from chemicals.reaction import Hfl
    for c, cas in (("ACOH", "64-19-7"), ("H2O", "7732-18-5"), ("AC2O", "108-24-7")):
        assert abs(Hfl(cas) / 1000 - HFL[c]) < 1.0, c


hf_check()


def H_liq(n, t, formation=True):
    """kW. Liquid enthalpy of n (kmol/h): formation (liquid, where tabulated) + sensible."""
    s = 0.0
    for c, x in n.items():
        s += x * ((HFL.get(c, 0.0) if formation else 0.0) + h_sens_liq(c, t))
    return s * 1000 / 3600


def H_gas(n, t, skip=()):
    return sum(x * (HFG[c] + dh_ig(c, T0, t)) for c, x in n.items() if c not in skip) * 1000 / 3600


# ---- vapour pressure bases ------------------------------------------------------------------
_pr = {}


def psat_package(c, t):
    crit = COMP[c]["critical"]
    if c not in _pr:
        _pr[c] = (crit["Tc"], crit["Pc"] * 1000, crit["omega"])
    tc, pc, om = _pr[c]
    return PR(Tc=tc, Pc=pc, omega=om, T=min(t, 0.99 * tc), P=1e5).Psat(t) / 1000


def psat_corr(c, t):
    return chem(c).VaporPressure.T_dependent_property(t) / 1000


BASES = {"package": psat_package, "correlated": psat_corr}


def bubble_T(x, p, psat):
    lo, hi = 250.0, 600.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if sum(xi * psat(c, mid) for c, xi in x.items()) < p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def dew_T(y, p, psat):
    lo, hi = 250.0, 600.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if sum(yi / psat(c, mid) for c, yi in y.items()) > 1.0 / p:
            lo = mid  # still too cold: the mixture is not yet all vapour
        else:
            hi = mid
    return 0.5 * (lo + hi)


def frac(n):
    s = sum(n.values())
    return {c: v / s for c, v in n.items()}


# ============================================================================================
print("=" * 100)
print("1. Vapour pressure bases, kPa (package = Peng-Robinson from materials.yaml critical data;")
print("   correlated = thermo's fitted correlation). Acetic acid / acetic anhydride relative volatility")
print("=" * 100)
for t in (368.0, 391.0, 413.0, 435.0):
    row = []
    for b, f in BASES.items():
        pa, po, pw, pd = f("ACOH", t), f("AC2O", t), f("H2O", t), f("DHA", t)
        row.append(f"{b}: ACOH {pa:7.2f} AC2O {po:7.2f} H2O {pw:7.2f} DHA {pd:6.2f} | a(ACOH/AC2O) {pa / po:5.3f}")
    print(f"T {t:5.1f} K  " + "  ||  ".join(row))
print("Package acetic acid at its normal boiling point (391.05 K): "
      f"{psat_package('ACOH', 391.05):.1f} kPa against 101.3 kPa correlated (no association in a cubic EOS).")

# ============================================================================================
print()
print("=" * 100)
print("2. Ketene thermochemistry and the phase basis of the reaction enthalpies (kJ/mol, 298.15 K)")
print("=" * 100)
from chemicals.reaction import Hfg, Hfg_methods, Hfl
print("entry's ketene heat of formation (materials.yaml, gas): "
      f"{HFG['KET']:.2f}  [{COMP['KET']['ideal_gas']['source'].split(',')[0]}]")
ket_methods = {m: Hfg(CAS["KET"], method=m) / 1000 for m in Hfg_methods(CAS["KET"])}
print("chemicals gas-phase ketene, per source:", {k: round(v, 2) for k, v in ket_methods.items()})
print("   DWSIM's ChemSep value (reported by cheme's formation-data check, cheme.process-sim-formation-data): -61.10")
print(f"   chemicals liquid ketene (CRC): {Hfl(CAS['KET']) / 1000:.2f}  -> implied heat of vaporisation "
      f"{ket_methods['ATCT_G'] - Hfl(CAS['KET']) / 1000:.1f} kJ/mol on the entry's gas value")
hf = {**{k: HFG[k] for k in HFG}}
hl = HFL
H = lambda ket: dict(CRACK=ket + hf["H2O"] - hf["ACOH"])
print("CRACK  CH3COOH -> CH2CO + H2O")
print(f"   gas -> gas (ideal monomer acid), entry's ketene   : {HFG['KET'] + HFG['H2O'] - HFG['ACOH']:8.2f}   (reactions.yaml 141.808)")
print(f"   liquid acid -> gas ketene + gas water            : {HFG['KET'] + HFG['H2O'] - HFL['ACOH']:8.2f}   (liquid feed: adds acid's latent heat to the ideal monomer gas)")
print("ABSORB CH2CO + CH3COOH -> (CH3CO)2O")
print(f"   gas, gas -> gas   (reactions.yaml 'gas' basis)    : {HFG['AC2O'] - HFG['KET'] - HFG['ACOH']:8.2f}   (reactions.yaml -91.73)")
print(f"   ketene gas + acid liquid -> anhydride liquid      : {HFL['AC2O'] - HFG['KET'] - HFL['ACOH']:8.2f}   (the absorber's real phases; DESIGN I-04 '-92')")
kl = Hfl(CAS["KET"]) / 1000
print(f"   ketene liquid + acid liquid -> anhydride liquid   : {HFL['AC2O'] - kl - HFL['ACOH']:8.2f}   (chemicals liquid ketene {kl:.1f})")
print("   gas-phase absorption heat for each tabulated ketene value (US 8,653,303 states -63):")
for m, v in sorted(ket_methods.items(), key=lambda kv: kv[1]):
    print(f"      ketene {m:8s} {v:7.2f}  -> {HFG['AC2O'] - v - HFG['ACOH']:8.2f}")
hit = [m for m, v in ket_methods.items() if abs(HFG['AC2O'] - v - HFG['ACOH'] + 63) < 1.0]
print(f"   -63 is reproduced to 1 kJ/mol only by: {hit} (gas basis): the patent's figure sits on the outlier ketene value")
n_ab = None  # filled in section 3 (needs the absorber extent)

# ============================================================================================
print()
print("=" * 100)
print("3. Energy balances from the flowsheet's own streams, independent enthalpy bookkeeping")
print("   (formation basis: liquid CRC/ATcT + integrated thermo liquid Cp; gas from materials.yaml;")
print("    latent heat from thermo's Hvap correlation). Residual = published - recomputed.")
print("=" * 100)
S = {k: st(k) for k in ("S33", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10", "S11", "S12", "S13", "S14",
                         "S15", "S16", "S17", "S18", "S19", "S20", "S21", "S22", "S25", "S30", "S31", "S32")}
lq = lambda k, t=None, skip=(): H_liq({c: v for c, v in S[k]["n"].items() if c not in skip}, t or S[k]["T"])

# E-101 vaporiser: liquid cracker feed to saturated vapour (associated), Q1
n5 = {c: v for c, v in S["S5"]["n"].items() if c not in ("TEP",)}
q1 = sum(v * (h_sens_liq(c, S["S6"]["T"]) - h_sens_liq(c, S["S5"]["T"]) + hvap(c, S["S6"]["T"])) for c, v in n5.items()) * 1000 / 3600
print(f"E-101 vaporiser  : published Q1 {Q('Q1'):8.1f} kW | recomputed {q1:8.1f} kW | residual {Q('Q1') - q1:+7.1f} kW "
      f"(liquid {S['S5']['T']:.1f} K to saturated associated vapour at {S['S6']['T']:.1f} K; TEP left out)")

n_abs_pre = S["S14"]["n"]["AC2O"] - S["S13"]["n"].get("AC2O", 0.0)
# R-101 coil: associated vapour at 367 K to ideal-gas products at 973 K (monomer ideal gas basis)
n6 = {c: v for c, v in S["S6"]["n"].items() if c != "TEP"}
H6 = sum(v * (HFL.get(c, 0) + h_sens_liq(c, S["S6"]["T"]) + hvap(c, S["S6"]["T"])) for c, v in n6.items()) * 1000 / 3600
H7 = H_gas(S["S7"]["n"], S["S7"]["T"], skip=("TEP",))
q2 = H7 - H6
print(f"R-101 coil       : published Q2 {Q('Q2'):8.1f} kW | recomputed {q2:8.1f} kW | residual {Q('Q2') - q2:+7.1f} kW "
      "(phase-consistent: real vapour in, ideal monomer gas out)")
xi_crack = S["S7"]["n"]["KET"] + 2 * (S["S7"]["n"]["C2H4"])  # ketene made = in S7 + the ketene decomposed (2 per C2H4)
acid_react = S["S6"]["n"]["ACOH"] - S["S7"]["n"]["ACOH"]
xi_decarb = S["S7"]["n"]["CH4"]
xi_ketdec = S["S7"]["n"]["C2H4"]
xi_crack = acid_react - xi_decarb
dH_crack = HFG["KET"] + HFG["H2O"] - HFG["ACOH"]
dH_decarb = HFG["CH4"] + HFG["CO2"] - HFG["ACOH"]
dH_ketdec = HFG["C2H4"] + 2 * HFG["CO"] - 2 * HFG["KET"]
q_rxn = (xi_crack * dH_crack + xi_decarb * dH_decarb + xi_ketdec * dH_ketdec) * 1000 / 3600
H6_ideal = H_gas(n6, S["S6"]["T"])
sens_out = sum(v * dh_ig(c, T0, S["S7"]["T"]) for c, v in S["S7"]["n"].items() if c != "TEP") * 1000 / 3600
sens_in = -sum(v * dh_ig(c, T0, S["S6"]["T"]) for c, v in n6.items()) * 1000 / 3600
dissoc = H6_ideal - H6
print(f"   decomposition : (A) reaction at 298 K, gas phase, extents {xi_crack:.2f}, {xi_decarb:.2f}, {xi_ketdec:.2f} kmol/h: {q_rxn:8.1f} kW")
print(f"                   (B) product gas 298 -> 973 K, ideal gas {sens_out:8.1f} kW; (C) ideal feed 367 -> 298 K {sens_in:8.1f} kW")
print(f"                   (D) dissociation of the acid vapour's dimers (real vapour to ideal monomer gas at 367 K) {dissoc:8.1f} kW "
      f"= {dissoc * 3.6 / n6['ACOH']:.1f} kJ/mol acid; A+B+C+D = {q_rxn + sens_out + sens_in + dissoc:8.1f} kW")
wrong_liq = q2 + 0  # alternatives on other bases
alt_liquid_basis = (xi_crack * (dH_crack + (HFG['ACOH'] - HFL['ACOH'])) + xi_decarb * (dH_decarb + (HFG['ACOH'] - HFL['ACOH']))
                    + xi_ketdec * dH_ketdec) * 1000 / 3600
print(f"   liquid-basis reaction enthalpy (193.2 per CRACK) applied on top of the vaporiser E-101 would add "
      f"{alt_liquid_basis - q_rxn:8.1f} kW to the coil (the acid's ideal latent heat counted twice): "
      f"{Q('Q2') + alt_liquid_basis - q_rxn:8.1f} kW. The published {Q('Q2'):.1f} does not do this.")
dket = ket_methods["WEBBOOK"] - HFG["KET"]
print(f"   sensitivity to ketene's heat of formation: chemicals' WEBBOOK value {ket_methods['WEBBOOK']:.2f} (entry {HFG['KET']:.2f}) "
      f"moves the coil duty by {xi_crack * dket * 1000 / 3600:+.1f} kW; CRC {ket_methods['CRC']:.2f}: "
      f"{xi_crack * (ket_methods['CRC'] - HFG['KET']) * 1000 / 3600:+.1f} kW; TRC {ket_methods['TRC']:.2f}: "
      f"{xi_crack * (ket_methods['TRC'] - HFG['KET']) * 1000 / 3600:+.1f} kW")

print("   ketene heat of formation, effect on the two ketene-bearing duties (published: coil Q2 / absorber Q5):")
for m, v in sorted(ket_methods.items(), key=lambda kv: kv[1]):
    d_coil = xi_crack * (v - HFG["KET"]) * 1000 / 3600
    d_abs = n_abs_pre * (v - HFG["KET"]) * 1000 / 3600
    print(f"      {m:8s} {v:7.2f}: coil {Q('Q2') + d_coil:8.1f} kW ({d_coil / Q('Q2'):+6.1%}), absorber {Q('Q5') + d_abs:8.1f} kW ({d_abs / Q('Q5'):+6.1%})")

# E-102 condenser train
H9 = H_gas(S["S9"]["n"], S["S9"]["T"], skip=("TEP", "NH3"))
H9_973 = H_gas(S["S9"]["n"], S["S7"]["T"], skip=("TEP", "NH3"))
H11 = H_gas(S["S11"]["n"], S["S11"]["T"])
s12 = {c: v for c, v in S["S12"]["n"].items() if c in ("ACOH", "H2O")}
H12 = H_liq(s12, S["S12"]["T"])
q_e102_960 = H9 - H11 - H12
q_e102_973 = H9_973 - H11 - H12
print(f"E-102 condensers : published Q3+Q4 {Q('Q3') + Q('Q4'):8.1f} kW | recomputed from S9 at {S['S9']['T']:.0f} K {q_e102_960:8.1f} kW "
      f"(residual {Q('Q3') + Q('Q4') - q_e102_960:+7.1f}); from S7's 973 K {q_e102_973:8.1f} (residual {Q('Q3') + Q('Q4') - q_e102_973:+7.1f})")

# T-301 absorber
n_abs = S["S14"]["n"]["AC2O"] - S["S13"]["n"].get("AC2O", 0.0)
H_in = H_gas(S["S11"]["n"], S["S11"]["T"]) + lq("S3") + lq("S25")
H_out = lq("S16", skip=("DHA",)) + H_gas(S["S15"]["n"], S["S15"]["T"])
q5 = H_in - H_out
print(f"T-301 absorbers  : published Q5 {Q('Q5'):8.1f} kW | recomputed {q5:8.1f} kW | residual {Q('Q5') - q5:+7.1f} kW "
      f"(ketene gas + liquid acids in, liquid crude + vent out; heavy-ends formation heat neglected as in the design)")
print(f"   anhydride formed {n_abs:.3f} kmol/h x {HFG['AC2O'] - HFG['KET'] - HFG['ACOH']:.2f} (gas basis) = {n_abs * -(HFG['AC2O'] - HFG['KET'] - HFG['ACOH']) / 3.6:7.1f} kW;"
      f" x {HFL['AC2O'] - HFG['KET'] - HFL['ACOH']:.2f} (real phases) = {n_abs * -(HFL['AC2O'] - HFG['KET'] - HFL['ACOH']) / 3.6:7.1f} kW;"
      f" x -63 (US 8,653,303) = {n_abs * 63 / 3.6:7.1f} kW; x {HFG['AC2O'] - ket_methods['WEBBOOK'] - HFG['ACOH']:.2f} (WEBBOOK ketene) = "
      f"{n_abs * -(HFG['AC2O'] - ket_methods['WEBBOOK'] - HFG['ACOH']) / 3.6:7.1f} kW")

# distillation columns and C-401 (non reactive: sensible only)
def col(name, feed, outs, qr, qc, notes=""):
    dh = sum(H_liq(s[0], s[1], formation=False) for s in outs) - H_liq(feed[0], feed[1], formation=False)
    print(f"{name}: published reboiler {qr:7.1f} - condenser {qc:7.1f} = {qr - qc:7.1f} kW | enthalpy change of its own streams {dh:7.1f} kW"
          f" | residual {qr - qc - dh:+7.1f} kW {notes}")


col("C-201 acid column ", (S["S16"]["n"], S["S16"]["T"]), [(S["S25"]["n"], S["S25"]["T"]), (S["S18"]["n"], S["S18"]["T"])], Q("Q8"), Q("Q9"))
col("C-202 anhydr. col.", (S["S18"]["n"], S["S18"]["T"]), [(S["S19"]["n"], S["S19"]["T"]), (S["S20"]["n"], S["S20"]["T"])], Q("Q10"), Q("Q11"))
col("C-401 acid recov. ", (S["S12"]["n"], S["S12"]["T"]), [(S["S21"]["n"], S["S21"]["T"]), (S["S22"]["n"], S["S22"]["T"])], Q("Q12"), Q("Q13"),
    "(heat of mixing ignored)")

# whole plant, formation basis
h_feeds = (lq("S1") + lq("S4", skip=()) + H_gas(S["S8"]["n"], S["S8"]["T"]) + H_gas(S["S30"]["n"], S["S30"]["T"])
           + H_gas(S["S31"]["n"], S["S31"]["T"]))
h_prods = (lq("S19") + lq("S20", skip=("DHA",)) + lq("S22", skip=("TEP", "NH3")) + H_gas(S["S32"]["n"], S["S32"]["T"]))
ve = {c: v for c, v in S["S15"]["n"].items()}
lhv = sum(v * (HFG[c] - {"CH4": 1, "CO": 1, "C2H4": 2, "KET": 2}.get(c, 0) * HFG["CO2"]
                - {"CH4": 2, "C2H4": 2, "KET": 1}.get(c, 0) * HFG["H2O"]) for c, v in {**ve, "CH4": ve.get("CH4", 0) + S["S30"]["n"]["CH4"]}.items()
          if c not in ("CO2",)) * 1000 / 3600
q_in = Q("Q1") + Q("Q8") + Q("Q10") + Q("Q12") + Q("Q6") + Q("Q7")
q_out = Q("Q3") + Q("Q4") + Q("Q5") + Q("Q9") + Q("Q11") + Q("Q13")
res = h_feeds + q_in - h_prods - q_out - 0.02 * lhv
print(f"Whole plant      : feeds {h_feeds:9.1f} kW + steam/power in {q_in:8.1f} kW - products {h_prods:9.1f} kW - cooling/brine {q_out:8.1f} kW "
      f"- radiation 2 % of fired LHV {0.02 * lhv:6.1f} kW = residual {res:+7.1f} kW (vent compression power enters the vent stream S17)")

# firebox
fl = S["S32"]["n"]
fuel_in = H_gas(S["S33"]["n"], S["S33"]["T"])
q_fb = fuel_in - H_gas(fl, S["S32"]["T"]) - 0.02 * lhv
print(f"H-101 firebox    : published Q2 {Q('Q2'):8.1f} kW | S33 enthalpy - S32 enthalpy - 2 % radiation loss (ASSUMED) = {q_fb:8.1f} kW "
      f"(residual {Q('Q2') - q_fb:+6.1f}); LHV efficiency {Q('Q2') / lhv:.3f} on fired {lhv:.1f} kW")

# ============================================================================================
print()
print("=" * 100)
print("4. Distillation: Underwood minimum reflux, Fenske minimum stages, reachability")
print("   alpha at the top, bottoms and feed bubble points of the flowsheet's own streams; 'end to end' =")
print("   geometric mean of the top and bottoms alpha (the column's effective alpha). q = feed thermal condition.")
print("=" * 100)


def underwood(alpha, F, D, q, lk, hk):
    ftot = sum(F.values())
    comps = [c for c in alpha]
    lo, hi = alpha[hk] + 1e-9, alpha[lk] - 1e-9
    f = lambda th: sum(alpha[c] * F[c] / (alpha[c] - th) for c in comps) - ftot * (1 - q)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    th = 0.5 * (lo + hi)
    vmin = sum(alpha[c] * D.get(c, 0.0) / (alpha[c] - th) for c in comps)
    return vmin / sum(D.values()) - 1, th


def q_factor(feed_n, tf, p, psat):
    x = frac(feed_n)
    tb = bubble_T(x, p, psat)
    # q = 1 + cp (Tb - Tf) / latent heat of the mixture (liquid; thermo correlations)
    cp = sum(x[c] * (h_sens_liq(c, tb) - h_sens_liq(c, tf)) for c in x) / (tb - tf) if abs(tb - tf) > 1e-6 else 0.0
    lam = sum(x[c] * hvap(c, tb) for c in x if c in ("ACOH", "AC2O", "H2O"))
    return 1 + cp * (tb - tf) / lam, tb


def column(name, feed, dist, bott, p_top, p_bot, p_feed, lk, hk, r_design, qr_pub, qc_pub, keys_note):
    Fn, Dn, Bn = S[feed]["n"], S[dist]["n"], S[bott]["n"]
    Dm = sum(Dn.values())
    print(f"--- {name}: feed {feed} {sum(Fn.values()):.2f} kmol/h at {S[feed]['T']:.1f} K, distillate {dist} {Dm:.2f} kmol/h, "
          f"bottoms {bott} {sum(Bn.values()):.2f} kmol/h; design reflux ratio R = L/D = {r_design}; keys {lk}/{hk}")
    xd, xb = frac(Dn), frac(Bn)
    out = {}
    for b, ps in BASES.items():
        tt = bubble_T(xd, p_top, ps)
        tb = bubble_T(xb, p_bot, ps)
        q, tfeed = q_factor(Fn, S[feed]["T"], p_feed, ps)
        res = {}
        for lab, t in (("top", tt), ("bottoms", tb), ("feed", tfeed)):
            alpha = {c: ps(c, t) / ps(hk, t) for c in Fn}
            res[lab] = (alpha, t)
        a_top, a_bot = res["top"][0], res["bottoms"][0]
        a_e2e = {c: math.sqrt(a_top[c] * a_bot[c]) for c in Fn}
        res["end-to-end"] = (a_e2e, None)
        res["q"] = q
        out[b] = res
        print(f"  [{b}] bubble T top {tt:6.1f} K ({p_top} kPa), bottoms {tb:6.1f} K ({p_bot} kPa), feed {tfeed:6.1f} K -> q {q:.3f} "
              f"(q = 1 saturated liquid also shown)")
        for lab in ("top", "bottoms", "feed", "end-to-end"):
            alpha = res[lab][0]
            rm1, th1 = underwood(alpha, Fn, Dn, 1.0, lk, hk)
            rmq, thq = underwood(alpha, Fn, Dn, q, lk, hk)
            dhk = Dn.get(hk, 0.0)
            floor = ""
            if dhk <= 0:  # no heavy key in the distillate by the flowsheet: Fenske needs a purity; 100 ppm mol (ASSUMED)
                dhk, floor = 1e-4 * Dm, "*"
            fmin = math.log((Dn[lk] / dhk) * (Bn[hk] / Bn.get(lk, 1e-12))) / math.log(alpha[lk])
            print(f"     alpha({lk}/{hk}) {alpha[lk]:6.3f} [{lab:10s}] Rmin q=1 {rm1:6.2f}  q={q:.2f} {rmq:6.2f} | design R {r_design:4.2f} "
                  f"margin {r_design / rm1 - 1:+7.1%} (q=1) {r_design / rmq - 1:+7.1%} (actual q) | Fenske Nmin {fmin:5.1f}{floor}")
    # published duty against the boil-up the design reflux implies and the boil-up Rmin x 1.0 / 1.2 would need
    lam = lambda t: sum(frac(Dn)[c] * hvap(c, t) for c in Dn if c in ("ACOH", "AC2O"))
    tt = out["correlated"]["top"][1]
    v_design = (r_design + 1) * Dm * lam(tt) / 3.6
    print(f"  boil-up at the design reflux: (R+1) D lambda = {v_design:7.1f} kW at the top (lambda {lam(tt):.1f} kJ/mol at {tt:.1f} K); "
          f"published condenser {qc_pub:7.1f} kW incl. distillate cooling")
    for qlab, qv in (("q=1", 1.0), (f"actual q={out['correlated']['q']:.2f}", out["correlated"]["q"])):
        rmin_corr = underwood(out["correlated"]["end-to-end"][0], Fn, Dn, qv, lk, hk)[0]
        for mult in (1.0, 1.2):
            r = mult * rmin_corr
            print(f"  at R = {mult:.1f} x Rmin(correlated, end-to-end, {qlab}) = {r:5.2f}: condensing duty {(r + 1) * Dm * lam(tt) / 3.6:7.1f} kW "
                  f"-> {(r + 1) * Dm * lam(tt) / 3.6 / v_design:4.2f} x the design's; {keys_note}")
    return out


c201 = column("C-201 acid column", "S16", "S25", "S18", 101.3, 110.0, 105.0, "ACOH", "AC2O", 3.0, Q("Q8"), Q("Q9"),
              "acid/anhydride split, no azeotrope screen beyond ideal alpha")
c202 = column("C-202 anhydride column", "S18", "S19", "S20", 101.3, 120.0, 110.0, "AC2O", "DHA", 1.0, Q("Q10"), Q("Q11"),
              "anhydride/heavy-ends split (heavy ends = DHA, estimated vapour pressure)")

# reachability: azeotrope screen by the ideal relative volatility over the whole composition range
print("(* Fenske with 100 ppm mol of heavy ends in the distillate, ASSUMED: the flowsheet has none, which no finite stage count reaches)")
print("Reachability, acid/anhydride (C-201): ideal alpha stays above 1 at every composition and temperature of the column "
      f"({min(c201[b][l][0]['ACOH'] for b in BASES for l in ('top', 'bottoms', 'feed')):.2f} to "
      f"{max(c201[b][l][0]['ACOH'] for b in BASES for l in ('top', 'bottoms', 'feed')):.2f}); an azeotrope needs |ln gamma ratio| > ln alpha "
      "(about 0.6 to 0.7), which no data read here supports for this pair (ASSUMED ideal): the split 98 wt % acid / 0.84 mol % acid is "
      "reachable in principle, at the reflux and stage counts above, and no stage count reaches it at R below Rmin.")
Wd, Aa = S["S12"]["n"], None
# C-401 plain distillation of the dilute acid, ideal alpha water/acid for the sake of the pinch remark
pw, pa = psat_corr("H2O", 391.05), psat_corr("ACOH", 391.05)
x_top = 0.9956; x_bot_acid = 0.9934
nmin_plain = math.log((S["S22"]["n"]["H2O"] / S["S22"]["n"]["ACOH"]) * (S["S21"]["n"]["ACOH"] / S["S21"]["n"]["H2O"])) / math.log(pw / pa)
print(f"C-401 as plain distillation of S12 into S22 (water, {S['S22']['n']['ACOH'] / sum(S['S22']['n'].values()):.4f} mol acid) and S21 "
      f"(99.8 wt % acid): ideal alpha water/acid at 391 K {pw / pa:.2f} (Raoult, correlated), Fenske Nmin {nmin_plain:.1f}; with the real "
      "alpha near pure acid smaller (association, tangent pinch: not quantified, no open VLE data read) the count only grows, which is why "
      "the entry assumes extraction plus azeotropic dehydration, a lumped step with no model here.")
mw_water = S["S12"]["n"]["H2O"] * MW["H2O"]
lam_w = hvap("H2O", 373.15) / MW["H2O"] * 1000  # kJ/kg
q_bound = S["S22"]["n"]["H2O"] * MW["H2O"] * lam_w / 3600
print(f"C-401 steam: published Q12 {Q('Q12'):.1f} kW = {Q('Q12') * 3.6 / (S['S12']['n']['H2O'] * MW['H2O']):.2f} MJ/kg of the dilute acid's water; "
      f"latent heat of the water leaving as wastewater alone {q_bound:.1f} kW ({lam_w / 1000:.2f} MJ/kg): published is {Q('Q12') / q_bound:.2f} x that. "
      "Not a bound on an extraction route (the water need not boil); information only.")

# ============================================================================================
print()
print("=" * 100)
print("5. Stream states against bubble and dew points (ideal mixtures, two vapour pressure bases)")
print("=" * 100)
for sid, p, kind in (("S6", 45.0, "dew"), ("S18", 110.0, "bubble"), ("S20", 120.0, "bubble")):
    n = {c: v for c, v in S[sid]["n"].items() if c in ("ACOH", "AC2O", "H2O", "DHA")}
    x = frac(n)
    row = []
    for b, ps in BASES.items():
        tt = dew_T(x, p, ps) if kind == "dew" else bubble_T(x, p, ps)
        row.append(f"{b} {tt:6.1f} K")
    print(f"{sid} at {p:5.1f} kPa: stream {S[sid]['T']:6.1f} K ({STREAM[sid]['title'][:40]:40s}) {kind} point: " + ", ".join(row))
print("   S20 (residue) at 450 K, 120 kPa(a): bubble pressure there "
      f"{sum(x * psat_corr(c, 450.0) for c, x in frac({c: v for c, v in S['S20']['n'].items()}).items()):.0f} kPa (correlated, ideal) "
      "against 120 kPa: the stated state is a vapour, not a liquid residue.")

# ============================================================================================
print()
print("=" * 100)
print("6. The two terms the design neglects (Raoult, correlated basis)")
print("=" * 100)
x16 = frac({c: v for c, v in S["S16"]["n"].items()})
tv = S["S15"]["T"]
pv = {c: x16[c] * psat_corr(c, tv) for c in ("ACOH", "AC2O")}
P = S["S15"]["P"]
nc = sum(S["S15"]["n"].values())
n_acid_vent = nc * pv["ACOH"] / (P - pv["ACOH"] - pv["AC2O"])
n_anh_vent = nc * pv["AC2O"] / (P - pv["ACOH"] - pv["AC2O"])
m_v = n_acid_vent * MW["ACOH"] + n_anh_vent * MW["AC2O"]
print(f"Absorber vent at {tv:.1f} K, {P:.0f} kPa over the crude: p(ACOH) {pv['ACOH']:.2f} kPa, p(AC2O) {pv['AC2O']:.2f} kPa -> "
      f"{n_acid_vent:.2f} kmol/h acid + {n_anh_vent:.2f} kmol/h anhydride = {m_v:.0f} kg/h on the vent's {S['S15']['kg']:.0f} kg/h "
      f"({m_v / (m_v + S['S15']['kg']):.0%} of the wet vent); product anhydride {S['S19']['n']['AC2O'] * MW['AC2O']:.0f} kg/h, "
      f"loss {n_anh_vent * MW['AC2O'] / (S['S19']['n']['AC2O'] * MW['AC2O']):.1%} of it (DESIGN D-007 neglects it, I-03).")
x12 = frac({c: v for c, v in S["S12"]["n"].items() if c in ("ACOH", "H2O")})
tg, pg = S["S11"]["T"], S["S11"]["P"]
pw_ = x12["H2O"] * psat_corr("H2O", tg)
pa_ = x12["ACOH"] * psat_corr("ACOH", tg)
ng = sum(S["S11"]["n"].values())
nw = ng * pw_ / (pg - pw_ - pa_)
print(f"Ketene gas S11 over the dilute acid at {tg:.1f} K, {pg:.0f} kPa: p(H2O) {pw_:.3f} kPa, p(ACOH) {pa_:.3f} kPa -> "
      f"{nw:.2f} kmol/h water in the 'dry' gas ({nw / S['S11']['n']['KET']:.1%} of the ketene) which would turn that much ketene to acid "
      "in the absorber (D-006 takes the gas dry).")
