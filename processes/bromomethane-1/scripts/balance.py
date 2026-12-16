"""Mass and energy balance of bromomethane-1 (design case), DESIGN.md D-006.

Independent of cheme: it gives the stream values that process/flowsheet.yaml carries as
`assumed` (source: scripts/balance.py) and the duties of the energy streams. Run with
`cheme run scripts/balance.py`; it writes nothing, it prints the values (and, with the
environment variable BALANCE_OUTPUT set, the JSON of the balance-output contract).

Route: methanol + hydrobromic acid -> bromomethane + water in a reactive still (reactor acid
about 45 wt-% HBr, 121 C, water reflux), the overhead partly condensed, the aqueous condensate
steam-stripped of its dissolved bromomethane (returned to the still), the gas dried and freed of
dimethyl ether in concentrated sulfuric acid, compressed and condensed with cooling water.

Every input is sourced or ASSUMED in DESIGN.md (D-xxx in the comments):
- product 500 kg/h liquid bromomethane (D-002, ASSUMED capacity);
- aqueous distillate: 0.2 wt-% HBr, 0.3 wt-% methanol (D-005, ASSUMED inside the ranges of the
  examples of EP 0 446 537 A1), bromomethane dissolved at 1.75 g/100 g solution (D-007,
  Ullmann Bromine Compounds, DOI 10.1002/14356007.a04_405, Sec. 1.4.6, p. 11, 20 C value
  applied at 313 K, an upper bound);
- 0.5 mol-% of the methanol fed to dimethyl ether (D-005, ASSUMED);
- stripper boil-up 3 wt-% of its feed, 99.9 % of the dissolved bromomethane stripped (D-007);
- sulfuric acid dryer: 98 wt-% make-up, 90 wt-% spent, 90 % of the DME absorbed (D-008, ASSUMED);
- compressor 95 -> 400 kPa(a), isentropic efficiency 0.75 (D-009, ASSUMED); product condensed
  at 313.15 K, 390 kPa(a): all of the dry gas condenses (bubble pressure of the ideal liquid
  below, vapour pressures from thermo), so there is no vent in the design case (D-009);
- reflux ratio 1.0 mol/mol of the net overhead water (D-006, ASSUMED), its heat load counted in
  the still's steam and in the dephlegmator's cooling water, its flow not drawn;
- integral heat of solution of HBr(g) to 48 wt-% acid -72.0 kJ/mol (D-006, ASSUMED, the value of
  hydrogen-bromide-1 D-009), 48 wt-% acid cp 2.10 kJ/(kg K) (ASSUMED, same source).
Ideal-gas heat capacities and formation enthalpies are the ones `cheme chemistry thermo` prints
(ATcT, Poling 5th ed., thermo TRC fits); liquid heat capacities, vaporisation enthalpies and
vapour pressures are thermo 0.6.1 values (Psat at 313.15 K: bromomethane 345.42 kPa, dimethyl
ether 889.74 kPa, water 7.385 kPa).
"""
import math

M = {"MEBR": 94.939, "MEOH": 32.042, "H2O": 18.015, "HBR": 80.912, "DME": 46.068, "H2SO4": 98.079}
R = 8.314462618
T0 = 298.15
# cp/R = a0 + a1 T + a2 T^2 + a3 T^3 + a4 T^4 (ideal gas)
CP = {
    "MEBR": [2.00229, 0.0109073, -2.753e-07, -5.97681e-09, 2.91117e-12],
    "MEOH": [4.714, -0.006986, 4.211e-05, -4.443e-08, 1.535e-11],
    "DME": [4.361, 0.00607, 2.899e-05, -3.581e-08, 1.282e-11],
    "H2O": [4.395, -0.004186, 1.405e-05, -1.564e-08, 6.32e-12],
    "HBR": [3.842, -0.003098, 9.17e-06, -1.032e-08, 4.26e-12],
}
HF_G = {"MEBR": -36380.0, "MEOH": -200700.0, "DME": -184020.0, "H2O": -241822.0, "HBR": -35850.0}  # kJ/kmol
HVAP298 = {"MEBR": 23319.0, "MEOH": 37457.0, "DME": 18444.0, "H2O": 43987.0}                       # kJ/kmol
CPL = {"MEBR": 67.1, "MEOH": 81.2, "DME": 112.2, "H2O": 75.33}                                      # kJ/(kmol K)
HF_L = {c: HF_G[c] - HVAP298[c] for c in HVAP298}
DH_SOL = -72000.0           # kJ/kmol HBr(g) -> 48 wt-% acid at 298.15 K, ASSUMED (D-006)
CP_ACID = 2.10              # kJ/(kg K), 48 wt-% acid, ASSUMED (D-006)
PSAT_W_313 = 7.385          # kPa, water at 313.15 K (IAPWS-IF97 / thermo)
PSAT_MEBR_313, PSAT_DME_313 = 345.42, 889.74   # kPa at 313.15 K (thermo)
HVAP_W_370 = 40799.0        # kJ/kmol water at 370 K (thermo)
H_LPS_LATENT = 2120.0       # kJ/kg, condensing LP steam 450 kPa(a) (IAPWS-IF97)


def hg(c, t):
    """Ideal-gas enthalpy incl. formation, kJ/kmol."""
    a = CP[c]
    f = lambda x: sum(a[i] * x ** (i + 1) / (i + 1) for i in range(5))
    return HF_G[c] + R * (f(t) - f(T0))


def sg(c, t):
    """Ideal-gas entropy function int cp/T dT from T0, kJ/(kmol K)."""
    a = CP[c]
    return R * (a[0] * math.log(t / T0) + sum(a[i] * (t ** i - T0 ** i) / i for i in range(1, 5)))


def hl(c, t):
    """Liquid enthalpy incl. formation, kJ/kmol (constant liquid cp)."""
    return HF_L[c] + CPL[c] * (t - T0)


# --- inputs ---------------------------------------------------------------------------
PRODUCT = 500.0             # kg/h liquid bromomethane product S12 (D-002)
S_DME = 0.005               # mol of methanol fed to DME per mol fed, 2 MeOH -> DME + H2O (D-005)
W_HBR_AQ, W_MEOH_AQ = 0.002, 0.003   # wt-% of the aqueous distillate (D-005)
W_MEBR_SOL = 0.0175         # g bromomethane per g solution (D-007)
BOIL = 0.03                 # stripper boil-up / feed mass (D-007)
STRIP = 0.999               # fraction of the dissolved bromomethane stripped (D-007)
DME_ABS = 0.90              # fraction of the DME absorbed in the sulfuric acid (D-008)
W_H2SO4_IN, W_H2SO4_OUT = 0.98, 0.90   # D-008
W_HBR_ACID = 0.48           # hydrobromic acid feed (hydrogen-bromide-1 S12)
T_ACID, P_ACID = 313.15, 300.0
T_MEOH, P_MEOH = 298.15, 200.0
T_POT, T_TOP, P_TOP = 394.15, 370.0, 105.0     # still pot 121 C, head 97 C (D-004)
REFLUX = 1.0                # mol reflux / mol net overhead water (D-006)
T_E101, P_E101 = 313.15, 100.0
T_C201, P_C201 = 313.15, 95.0
P_K, ETA_K = 400.0, 0.75
T_E301, P_E301 = 313.15, 390.0
T_STRIP_TOP, T_STRIP_BOT, P_STRIP = 373.15, 376.15, 115.0
Y_W_E101 = PSAT_W_313 / P_E101

# --- balance for 1 kmol/h methanol, then scaled to the product -------------------------
n_meoh = 1.0
n_dme = 0.5 * S_DME * n_meoh
v_w = 0.0
for _ in range(300):
    # unknowns of the loop: stripper boil-up water v_w (kmol/h), dissolved bromomethane m_d
    # aqueous solution A = water + HBr + MeOH (kg/h) of the condensate S5 (excluding MeBr); its
    # HBr and methanol are fixed fractions of A, the methanol balance gives the MeBr formed
    formed = n_meoh - 2 * n_dme
    n_hbr_loss = 0.0
    for _ in range(200):
        n_hbr_feed = formed + n_hbr_loss
        m_acid = n_hbr_feed * M["HBR"] / W_HBR_ACID
        w_feed = (m_acid - n_hbr_feed * M["HBR"]) / M["H2O"]
        w_formed = formed + n_dme
        n_g = formed + n_dme     # bromomethane + DME in the gas S4 (MeBr loss in S4 is second order)
        w_gas = n_g * Y_W_E101 / (1 - Y_W_E101)
        w5 = w_feed + w_formed + v_w - w_gas
        a_mass = w5 * M["H2O"] / (1 - W_HBR_AQ - W_MEOH_AQ)
        n_hbr_loss = a_mass * W_HBR_AQ / M["HBR"]
        n_meoh_loss = a_mass * W_MEOH_AQ / M["MEOH"]
        formed_new = n_meoh - 2 * n_dme - n_meoh_loss
        if abs(formed_new - formed) < 1e-14:
            break
        formed = formed_new
    n_hbr_feed = formed + n_hbr_loss
    m_d = a_mass * W_MEBR_SOL / (1 - W_MEBR_SOL) / M["MEBR"]          # kmol/h dissolved in S5
    s5_mass = a_mass + m_d * M["MEBR"]
    v_new = BOIL * s5_mass / M["H2O"]
    if abs(v_new - v_w) < 1e-14:
        break
    v_w = v_new

# stream compositions (kmol/h) at n_meoh = 1
mebr3 = formed + STRIP * m_d
S3 = {"MEBR": mebr3, "DME": n_dme, "H2O": w_feed + w_formed + v_w, "HBR": n_hbr_loss, "MEOH": n_meoh_loss}
S4 = {"MEBR": formed - (1 - STRIP) * m_d, "DME": n_dme, "H2O": w_gas}
S5 = {"MEBR": m_d, "H2O": w5, "HBR": n_hbr_loss, "MEOH": n_meoh_loss}
S6 = {"MEBR": STRIP * m_d, "H2O": v_w}
S7 = {"MEBR": (1 - STRIP) * m_d, "H2O": w5 - v_w, "HBR": n_hbr_loss, "MEOH": n_meoh_loss}
S9 = {"MEBR": S4["MEBR"], "DME": n_dme * (1 - DME_ABS)}

# E301: all of the dry gas condenses (no non-condensable enters): bubble pressure of the
# ideal liquid at the condenser temperature must be below the condenser pressure
z_tot = sum(S9.values())
x = {c: n / z_tot for c, n in S9.items()}
P_BUBBLE = x["MEBR"] * PSAT_MEBR_313 + x["DME"] * PSAT_DME_313
assert P_BUBBLE < P_E301, "product does not condense at the condenser pressure"
S12 = dict(S9)

# scale to the product
prod_mass = sum(n * M[c] for c, n in S12.items())
scale = PRODUCT / prod_mass


def sc(d):
    return {c: n * scale for c, n in d.items() if n * scale > 0}


S3, S4, S5, S6, S7, S9, S12 = (sc(d) for d in (S3, S4, S5, S6, S7, S9, S12))
n_meoh *= scale
n_hbr_feed *= scale
n_dme *= scale
w_gas *= scale
S1 = {"MEOH": n_meoh}
acid_hbr = n_hbr_feed
acid_w = (n_hbr_feed * M["HBR"] / W_HBR_ACID - n_hbr_feed * M["HBR"]) / M["H2O"]
S2 = {"HBR": acid_hbr, "H2O": acid_w}
dme_abs = n_dme * DME_ABS
m98 = W_H2SO4_OUT * (w_gas * M["H2O"] + dme_abs * M["DME"]) / (W_H2SO4_IN - W_H2SO4_OUT)   # kg/h
S8 = {"H2SO4": m98 * W_H2SO4_IN / M["H2SO4"], "H2O": m98 * (1 - W_H2SO4_IN) / M["H2O"]}
S10 = {"H2SO4": S8["H2SO4"], "H2O": S8["H2O"] + w_gas, "DME": dme_abs}


def mass(d):
    return {c: n * M[c] for c, n in d.items()}


SHOWN = {}


def show(name, kmol, t, p):
    m = mass(kmol)
    tot = sum(m.values())
    frac = {c: round(v / tot, 7) for c, v in m.items() if v > 0}
    SHOWN[name.split()[0]] = {"temperature": t, "pressure": p,
                              "flow": {"value": tot, "basis": "mass"},
                              "composition": {"values": {c: v / tot for c, v in m.items()},
                                              "basis": "mass_fraction"}}
    print(f"{name}: T {t:.2f} K, p {p:.1f} kPa(a), flow {tot:.3f} kg/h, mass fractions {frac}")
    return tot


print("== streams (design case) ==")
show("S1 methanol feed", S1, T_MEOH, P_MEOH)
show("S2 hydrobromic acid 48 wt-%", S2, T_ACID, P_ACID)
show("S3 still overhead vapour", S3, T_TOP, P_TOP)
show("S4 gas after the condenser", S4, T_E101, P_E101)
show("S5 aqueous condensate", S5, T_E101, P_E101)
show("S6 stripper vapour to the still", S6, T_STRIP_TOP, P_STRIP)
show("S7 stripped aqueous effluent", S7, T_STRIP_BOT, P_STRIP)
show("S8 sulfuric acid make-up", S8, 298.15, 200.0)
show("S9 dry gas to the compressor", S9, T_C201, P_C201)
show("S10 spent sulfuric acid", S10, T_C201, 150.0)
n9 = sum(S9.values())

# compressor: isentropic outlet from the entropy function of the mixture, then efficiency
def mix_h(d, t):
    return sum(n * hg(c, t) for c, n in d.items())


def mix_s(d, t):
    return sum(n * sg(c, t) for c, n in d.items())


tot9 = sum(S9.values())
lo_t, hi_t = T_C201, 700.0
for _ in range(100):
    tm = 0.5 * (lo_t + hi_t)
    if mix_s(S9, tm) - mix_s(S9, T_C201) < tot9 * R * math.log(P_K / P_C201):
        lo_t = tm
    else:
        hi_t = tm
t2s = 0.5 * (lo_t + hi_t)
dh_s = mix_h(S9, t2s) - mix_h(S9, T_C201)
dh_a = dh_s / ETA_K
lo_t, hi_t = T_C201, 800.0
for _ in range(100):
    tm = 0.5 * (lo_t + hi_t)
    if mix_h(S9, tm) - mix_h(S9, T_C201) < dh_a:
        lo_t = tm
    else:
        hi_t = tm
t2 = 0.5 * (lo_t + hi_t)
q_k301 = dh_a / 3600
show("S11 compressed gas", S9, t2, P_K)
show("S12 liquid bromomethane product", S12, T_E301, P_E301)
print(f"compressor outlet {t2:.1f} K (isentropic {t2s:.1f} K), ratio {P_K / P_C201:.2f}")

# --- energy ---------------------------------------------------------------------------
def h_liq_stream(d, t):
    return sum(n * hl(c, t) for c, n in d.items() if c in HF_L)


def h_vap_stream(d, t):
    return sum(n * hg(c, t) for c, n in d.items())


m_acid_kg = sum(mass(S2).values())
h_acid = S2["HBR"] * (HF_G["HBR"] + DH_SOL) + S2["H2O"] * HF_L["H2O"] + m_acid_kg * CP_ACID * (T_ACID - T0)
h_meoh = hl("MEOH", T_MEOH) * S1["MEOH"]
h_s6 = h_vap_stream(S6, T_STRIP_TOP)
h_s3 = h_vap_stream(S3, T_TOP)
q_net = h_s3 - h_s6 - h_acid - h_meoh      # kJ/h, the still's net heating (reaction + vaporisation)
lam_w = HVAP_W_370
w_net_overhead = S3["H2O"] - S6["H2O"]
q_reflux = REFLUX * w_net_overhead * lam_w   # kJ/h, boil-up and dephlegmator duty of the reflux
q1 = (q_net + q_reflux) / 3600               # kW, LP steam to the still
q2 = q_reflux / 3600                         # kW, dephlegmator cooling water
h_s4 = h_vap_stream(S4, T_E101)
h_s5 = h_liq_stream(S5, T_E101) + S5["HBR"] * (HF_G["HBR"] + DH_SOL)
q3 = (h_s3 - h_s4 - h_s5) / 3600            # kW, E101 partial condenser cooling water
h_s7 = h_liq_stream(S7, T_STRIP_BOT) + S7["HBR"] * (HF_G["HBR"] + DH_SOL)
q4 = (h_s6 + h_s7 - h_s5) / 3600            # kW, stripper reboiler, LP steam
h_s11 = h_vap_stream(S9, t2)
h_s12 = h_liq_stream(S12, T_E301)
q6 = (h_s11 - h_s12) / 3600         # kW, product condenser cooling water
q7 = w_gas * HVAP_W_370 / 3600              # kW, acid circuit cooler: latent heat of the water absorbed (heat of dilution not estimated)
q8 = 5.0                                    # kW, pumps, instruments, analysers (ASSUMED)
print("== energy ==")
print(f"Q1 R101 LP steam: {q1:.2f} kW = {q1 * 3600 / H_LPS_LATENT:.1f} kg/h (net {q_net / 3600:.2f} kW, reflux {q2:.2f} kW)")
print(f"Q2 R101 dephlegmator cooling water: {q2:.2f} kW")
print(f"Q3 E101 condenser cooling water: {q3:.2f} kW")
print(f"Q4 C101 reboiler LP steam: {q4:.2f} kW = {q4 * 3600 / H_LPS_LATENT:.1f} kg/h")
print(f"Q5 K301 compressor power: {q_k301:.2f} kW")
print(f"Q6 E301 product condenser cooling water: {q6:.2f} kW")
print(f"Q7 C201 acid cooler cooling water: {q7:.2f} kW; Q8 aux power {q8:.1f} kW (ASSUMED)")
dh_rxn = (HF_G["MEBR"] + HF_L["H2O"]) - (HF_L["MEOH"] + HF_G["HBR"] + DH_SOL)
print(f"reaction MeOH(l) + HBr(48 % acid) -> MeBr(g) + H2O(l) at 298.15 K: {dh_rxn:.0f} kJ/kmol")

# --- checks ---------------------------------------------------------------------------
m_in = sum(mass(S1).values()) + sum(mass(S2).values()) + sum(mass(S8).values())
m_out = sum(mass(S12).values()) + sum(mass(S10).values()) + sum(mass(S7).values())
print("== checks ==")
print(f"mass in {m_in:.3f} kg/h, out {m_out:.3f} kg/h, diff {m_in - m_out:.2e}")
br_in = S2["HBR"]
br_out = S12["MEBR"] + S7["MEBR"] + S7["HBR"]
c_in = S1["MEOH"]
c_out = S12["MEBR"] + S7["MEBR"] + S7["MEOH"] + 2 * (S12.get("DME", 0) + dme_abs)
print(f"Br in {br_in:.6f}, out {br_out:.6f} kmol/h; C in {c_in:.6f}, out {c_out:.6f} kmol/h")
mebr_made = S12["MEBR"] + S7["MEBR"]
print(f"MeBr: product {S12['MEBR'] * M['MEBR']:.2f}, "
      f"effluent loss {S7['MEBR'] * M['MEBR']:.3f} kg/h; yield on methanol {mebr_made / S1['MEOH']:.4f} mol/mol")
print(f"per kg product: methanol {sum(mass(S1).values()) / PRODUCT:.4f} kg, 48 % acid {m_acid_kg / PRODUCT:.4f} kg, "
      f"H2SO4 98 % {m98 / PRODUCT:.4f} kg, steam {(q1 + q4) * 3600 / H_LPS_LATENT / PRODUCT:.3f} kg")
print(f"bubble pressure of the product at 313.15 K: {P_BUBBLE:.1f} kPa(a) (condenser {P_E301:.0f})")
print(f"check: Psat(MeBr, 293.15 K) thermo 184.1 kPa against Ullmann 189.3 kPa (Sec. 1.4.6)")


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


# the values process/flowsheet.yaml cites from this script (balance-output contract)
SHOWN.update({"Q1": {"duty": q1}, "Q2": {"duty": q2}, "Q3": {"duty": q3}, "Q4": {"duty": q4},
              "Q5": {"duty": q_k301}, "Q6": {"duty": q6}, "Q7": {"duty": q7}, "Q8": {"duty": q8}})
write_balance_output({"design": SHOWN})
