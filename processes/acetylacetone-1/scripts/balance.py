"""Concept heat and material balance of acetylacetone-1 (DESIGN.md D-003 to D-010).

Solves the plant on its own (four recycles, scaled to the product rate) and gives
process/flowsheet.yaml what core has no model for: the small feeds, the furnace's natural gas
and air, the quench split, temperatures, duties and powers. `cheme process propagate --fill`
solves the same material balance from the same conversions and splits; tests/test_acetylacetone_1.py
compares the two. It also prints checks that fill nothing: the reactor duty from formation
enthalpies against the patent's electrical input, the enolisation liquor against the patent's
composition range, and Fenske/Underwood limits of the columns.

Enthalpies: ideal gas and liquid formation enthalpies at 298.15 K and heat capacities from
`chemicals` 1.5.2 / `thermo` 0.6.1 (single values, library ADR 0037). No mixing heats.

Run: cheme run scripts/balance.py
"""

import json
import math
import os
from pathlib import Path

from chemicals import Hfg, Hfl
from thermo import Chemical

CAS = dict(ACOH="64-19-7", KET="463-51-4", H2O="7732-18-5", CH4="74-82-8", CO2="124-38-9",
           CO="630-08-0", C2H4="74-85-1", ACE="67-64-1", IPAC="108-22-5", ACAC="123-54-6",
           AC2O="108-24-7", IPH="78-59-1", N2="7727-37-9", O2="7782-44-7")
MW = dict(ACOH=60.052, KET=42.037, H2O=18.015, CH4=16.043, CO2=44.009, CO=28.010, C2H4=28.054,
          ACE=58.080, IPAC=100.117, ACAC=100.117, AC2O=102.089, IPH=138.210, DHA=168.148,
          TEP=182.156, NH3=17.031, H2SO4=98.072, N2=28.014, O2=31.998)
PASSIVE = ("TEP", "NH3", "H2SO4")  # carried with a sensible heat only
CP_PASSIVE = 2.0  # kJ/(kg K), ASSUMED
HFL_DHA = 2 * -233.1  # kJ/mol: dehydroacetic acid taken as two diketene (CRC), ASSUMED
HFL_IPH = -251.0 - 56.2  # kJ/mol: isophorone's gas value (Joback) less its vaporisation heat at 298 K
T0, R = 298.15, 8.314462618e-3

# --- design basis (sources and reasons in DESIGN.md) ----------------------------------------
PRODUCT = 625.0  # kg/h, 5 kt/a in 8000 h (D-002)
CRACK, S_KET, S_CH4 = 0.84, 0.92, 0.04  # US 4,455,439 (D-004)
W_TEP, NH3_PER_P = 0.002, 2.0  # D-004
REC_ACID, W_ACID = 0.99, 0.998  # D-005
ACE_PER_KET = 1.17  # mol/mol, US 3,142,700 Example 1 (D-006)
W_H2SO4 = 0.014  # of the acetone fed, US 2,481,669 (D-006)
# D-006: both patent figures are per mole of ketene FED, so they are not multiplied with each other
X_KET_TOTAL = 0.969  # ketene converted per ketene fed, US 3,142,700 Example 1
Y_IPAC = 0.71  # ester made per ketene fed, US 2,476,860 Example 1; selectivity 0.71 / 0.969 = 0.733
X_COND = 0.05 * X_KET_TOTAL  # to acetone condensation, ASSUMED
X_KET = {"ENOL": Y_IPAC, "OLIGO": X_KET_TOTAL - Y_IPAC - X_COND, "COND": X_COND}  # share of the ketene fed
X_IPAC = 0.654 / 0.852  # US 6,310,258 B1 Example 1 (D-008)
LOSS = {"RETRO": 0.050, "HEAVY": 0.048, "GAS": 0.050}  # of the converted ester, D-008
QUENCH = 3.0  # kg per kg of reactor effluent (D-008)
E_REACTOR = 108.0 / 500.0  # kWh/kg of ester, US 6,310,258 B1 Example 1 (D-008)
SPLIT = {
    "V201": {"gas": dict(KET=1, CH4=1, CO2=1, CO=1, C2H4=1, ACE=0.01, IPAC=0.002)},
    "V202": {"vap": dict(ACE=0.998, IPAC=0.985, AC2O=0.3, IPH=0.05, ACOH=0.9)},
    "C201": {"top": dict(ACE=0.995, IPAC=0.01)},
    "C202": {"top": dict(ACE=1, IPAC=0.99, ACOH=0.5, AC2O=0.02, ACAC=0.3)},
    "C301": {"gas": dict(KET=1, CH4=1, CO2=1, ACE=0.03, IPAC=0.003),
             "dist": dict(ACE=0.97, IPAC=0.992, ACOH=0.10, ACAC=0.003)},
    "C302": {"top": dict(ACOH=0.98, IPAC=1.0, ACAC=0.02, AC2O=0.02)},
    "C303": {"top": dict(ACAC=0.97, ACOH=1.0, AC2O=0.03)},
}
REFLUX = {"C201": 3.2, "C202": 1.0, "C301": 17.0, "C302": 110.0, "C303": 5.0}  # D-007, D-009
ETA_RING, ETA_PUMP_POWER = 0.35, 15.0  # liquid ring; kW of pumps and column vacuum, ASSUMED
Q_ARU = 3.0  # MJ LP steam per kg of water in the dilute acid (D-005)
EXCESS_O2, T_STACK, LOSS_FIRED = 0.15, 443.15, 0.02  # D-010
BRINE_SHARE = 0.20  # of the condensation heat of E-102 (D-005)

# --- properties -----------------------------------------------------------------------------
_c = {k: Chemical(v) for k, v in CAS.items()}


def psat(c, t):
    return _c[c].VaporPressure(t) / 1000.0


def hvap(c, t):
    return _c[c].EnthalpyVaporization(t) / 1000.0


def hg(c, t):
    if c in PASSIVE:
        return CP_PASSIVE * MW[c] * (t - T0) / 1000.0
    return Hfg(CAS[c]) / 1000.0 + _c[c].HeatCapacityGas.T_dependent_property_integral(T0, t) / 1000.0


def hl(c, t):
    if c in PASSIVE:
        return CP_PASSIVE * MW[c] * (t - T0) / 1000.0
    if c == "DHA":
        return HFL_DHA + CP_PASSIVE * MW[c] * (t - T0) / 1000.0
    if c == "KET":  # dissolved traces only
        return -67.9
    hf = HFL_IPH if c == "IPH" else Hfl(CAS[c]) / 1000.0
    return hf + _c[c].HeatCapacityLiquid(0.5 * (T0 + t)) * (t - T0) / 1000.0


def H(n, t, phase):
    f = hg if phase == "g" else hl
    return sum(x * f(c, t) for c, x in n.items() if x) / 3.6  # kW


def add(*ns):
    out = {}
    for n in ns:
        for c, x in n.items():
            out[c] = out.get(c, 0.0) + x
    return out


def kg(n):
    return sum(x * MW[c] for c, x in n.items())


def split(step, n):
    outs, rest = {}, dict(n)
    for port, rec in SPLIT[step].items():
        outs[port] = {c: n[c] * rec[c] for c in n if rec.get(c)}
        rest = {c: rest[c] - outs[port].get(c, 0.0) for c in rest}
    return outs, {c: x for c, x in rest.items() if x > 1e-15}


# --- material balance for one kmol/h of acid cracked, then scaled -----------------------------
def plant(scale):
    s, f = {}, scale
    xi1, xi2 = CRACK * (1 - S_CH4) * f, CRACK * S_CH4 * f
    ket = CRACK * S_KET * f
    xi3 = (xi1 - ket) / 2
    left = (1 - CRACK) * f
    s["S3"] = {"ACOH": REC_ACID * left}
    s["S3"]["H2O"] = s["S3"]["ACOH"] * MW["ACOH"] * (1 - W_ACID) / W_ACID / MW["H2O"]
    s["S1"] = {"ACOH": f - s["S3"]["ACOH"]}
    dry = add(s["S1"], s["S3"])
    s["S2"] = {"TEP": W_TEP * kg(dry) / (1 - W_TEP) / MW["TEP"]}
    s["S4"] = s["S5"] = add(dry, s["S2"])
    s["S6"] = add(s["S4"], {"ACOH": -(xi1 + xi2), "KET": ket, "H2O": xi1, "CH4": xi2, "CO2": xi2,
                            "C2H4": xi3, "CO": 2 * xi3})
    s["S7"] = {"NH3": NH3_PER_P * s["S2"]["TEP"]}
    s["S8"] = s["S9"] = add(s["S6"], s["S7"])
    s["S10"] = s["S13"] = {c: s["S8"][c] for c in ("KET", "CH4", "CO2", "C2H4", "CO")}
    s["S11"] = {c: s["S8"][c] for c in ("ACOH", "H2O", "TEP", "NH3")}
    s["S12"] = add(s["S11"], {c: -x for c, x in s["S3"].items()})
    acetone = ACE_PER_KET * ket
    s["S16"] = {"H2SO4": W_H2SO4 * acetone * MW["ACE"] / MW["H2SO4"]}
    s["S15"], s["S30"] = {"ACE": 0.3 * ket}, {"IPAC": 0.2 * ket}
    for _ in range(400):
        old = [dict(s[k]) for k in ("S15", "S30")]
        s["S14"] = {"ACE": acetone - s["S15"].get("ACE", 0.0)}
        s["S17"] = add(s["S13"], s["S14"], s["S15"], s["S16"])
        k = ket
        s["S18"] = add(s["S17"], {
            "KET": -k * sum(X_KET.values()), "IPAC": k * X_KET["ENOL"],
            "DHA": k * X_KET["OLIGO"] / 4, "IPH": k * X_KET["COND"] / 4,
            "AC2O": k * X_KET["COND"] / 2,
            "ACE": -k * (X_KET["ENOL"] + 0.75 * X_KET["COND"])})
        o, s["S20"] = split("V201", s["S18"])
        s["S19"] = o["gas"]
        o, s["S22"] = split("V202", s["S20"])
        s["S21"] = o["vap"]
        o, s["S23"] = split("C201", add(s["S21"], s["S30"]))
        s["S15"] = o["top"]
        o, s["S25"] = split("C202", s["S23"])
        s["S24"] = o["top"]
        c = s["S24"]["IPAC"] * X_IPAC
        s["S26"] = add(s["S24"], {
            "IPAC": -c, "ACAC": c * (1 - sum(LOSS.values())), "ACE": c * LOSS["RETRO"],
            "KET": c * LOSS["RETRO"], "IPH": c * (LOSS["HEAVY"] + LOSS["GAS"]) / 3,
            "AC2O": c * (LOSS["HEAVY"] + LOSS["GAS"]) / 3, "ACOH": c * LOSS["HEAVY"] / 3,
            "CH4": c * LOSS["GAS"] / 3, "CO2": c * LOSS["GAS"] / 3})
        # the quench is column bottoms: it leaves C-301 as it came, so the splits act on the
        # quenched effluent with the bottoms' own recycle solved component by component
        q = QUENCH * kg(s["S26"])
        beta = q / (q + 1.0)
        for _ in range(60):
            crude, feed = {}, {}
            for comp, x in s["S26"].items():
                keep = 1 - sum(p.get(comp, 0.0) for p in SPLIT["C301"].values())
                feed[comp] = x / (1 - beta * keep)
                if keep > 1e-12:
                    crude[comp] = feed[comp] * keep * (1 - beta)
            beta = q / (q + kg(crude))
        s["beta"], s["S28"] = beta, feed
        o, s["S31"] = split("C301", feed)
        s["S29"], s["S30"] = o["gas"], o["dist"]
        s["S27"] = s["S32"] = {c: beta * x for c, x in s["S31"].items()}
        s["S33"] = {c: (1 - beta) * x for c, x in s["S31"].items()}
        err = sum(abs(s[k].get(c, 0) - o.get(c, 0)) for k, o in zip(("S15", "S30"), old)
                  for c in set(s[k]) | set(o))
        if err < 1e-12 * scale:
            break
    o, s["S35"] = split("C302", s["S33"])
    s["S34"] = o["top"]
    o, s["S37"] = split("C303", s["S35"])
    s["S36"] = o["top"]
    s["S38"] = add(s["S22"], s["S25"], s["S34"], s["S37"])
    return s


S = plant(PRODUCT / kg(plant(1.0)["S36"]))
T = dict(feed=298.15, vap=367.0, crack=973.15, cond=268.15, ring=313.15, enol=328.15, vent=268.15,
         still=363.15, c201t=327.15, c201b=371.15, c202t=371.15, c202b=393.15, react=803.15,
         c301=401.15, quench=343.15, dist=313.15, c301b=415.15, c302t=343.15, c302b=353.15,
         c303t=348.15, c303b=373.15, product=313.15)  # K, D-004 to D-009

# --- duties (kW) ------------------------------------------------------------------------------
Q = {}
mean = 0.5 * (T["feed"] + T["vap"])
Q["Q1"] = sum(x * (_c[c].HeatCapacityLiquid(mean) * (T["vap"] - T["feed"]) / 1000 + hvap(c, T["vap"]))
              for c, x in S["S4"].items() if c != "TEP") / 3.6  # to the associated acid vapour
Q["COIL"] = H(S["S6"], T["crack"], "g") - H(S["S4"], T["feed"], "l") - Q["Q1"]
q102 = (H(S["S6"], T["crack"], "g") + H(S["S7"], T["feed"], "g") - H(S["S10"], T["cond"], "g")
        - H(S["S11"], T["cond"], "l"))
latent = sum(S["S11"][c] * (hg(c, T0) - hl(c, T0)) for c in ("ACOH", "H2O")) / 3.6
wet = {c: S["S11"][c] for c in ("ACOH", "H2O")}
Q["Q3"] = (BRINE_SHARE * latent + H(S["S10"], T["ring"], "g") - H(S["S10"], T["cond"], "g")
           + H(wet, T["ring"], "l") - H(wet, T["cond"], "l"))
Q["Q2"] = q102 - Q["Q3"]
Q["Q4"] = Q_ARU * S["S11"]["H2O"] * MW["H2O"] / 3.6
Q["Q5"] = Q["Q4"] + H(S["S11"], T["cond"], "l") - H(S["S3"], T["feed"], "l") - H(S["S12"], 313.15, "l")
Q["P1"] = sum(S["S10"].values()) / 3.6 * R * 300 * math.log(120 / 27) / ETA_RING
Q["Q6"] = Q["P1"] + H(S["S10"], T["cond"], "g") - H(S["S13"], T["ring"], "g")
h17 = H(S["S13"], T["ring"], "g") + H(S["S14"], T["feed"], "l") + H(S["S15"], T["c201t"] - 15, "l") \
    + H(S["S16"], T["feed"], "l")
cond_vent = sum(S["S18"][c] * 0.05 * (hg(c, T0) - hl(c, T0)) for c in ("ACE", "IPAC")) / 3.6
Q["Q8"] = cond_vent + H(S["S19"], T["enol"], "g") - H(S["S19"], T["vent"], "g")  # brine, D-006
Q["Q7"] = h17 - H(S["S20"], T["enol"], "l") - H(S["S19"], T["vent"], "g") - Q["Q8"]
Q["Q9"] = H(S["S21"], T["still"], "g") + H(S["S22"], T["still"], "l") - H(S["S20"], T["enol"], "l")


def boil(n, t):
    return sum(x * hvap(c, min(t, 0.95 * _c[c].Tc)) for c, x in n.items()
               if c in CAS and c not in ("KET", "CH4", "CO2")) / 3.6


Q["Q11"] = (1 + REFLUX["C201"]) * boil(S["S15"], T["c201t"]) \
    + H(S["S15"], T["c201t"], "l") - H(S["S15"], T["c201t"] - 15, "l")
Q["Q10"] = (Q["Q11"] + H(S["S15"], T["c201t"] - 15, "l") + H(S["S23"], T["c201b"], "l")
            - H(S["S21"], T["still"], "g") - H(S["S30"], T["dist"], "l"))
Q["Q13"] = REFLUX["C202"] * boil(S["S24"], T["c202t"])
Q["Q12"] = Q["Q13"] + H(S["S24"], T["c202t"], "g") + H(S["S25"], T["c202b"], "l") \
    - H(S["S23"], T["c201b"], "l")
Q["P2"] = E_REACTOR * kg(S["S24"])
react_ideal = H(S["S26"], T["react"], "g") - H(S["S24"], T["c202t"], "g")
Q["LOSS"] = Q["P2"] - react_ideal
Q["Q14"] = H(S["S32"], T["c301b"], "l") - H(S["S27"], T["quench"], "l")
Q["Q16"] = 0.1 * boil(S["S30"], T["c202t"])  # vent condenser on brine, ASSUMED 10 % (D-008)
Q["Q15"] = (1 + REFLUX["C301"]) * boil(S["S30"], T["c202t"]) + H(S["S30"], T["c202t"], "l") \
    - H(S["S30"], T["dist"], "l") + H(S["S29"], T["c202t"], "g") - H(S["S29"], T["vent"], "g") - Q["Q16"]
Q["Q17"] = (Q["Q15"] + Q["Q16"] + H(S["S29"], T["vent"], "g") + H(S["S30"], T["dist"], "l")
            + H(S["S31"], T["c301b"], "l") - H(S["S26"], T["react"], "g") - H(S["S27"], T["quench"], "l"))
Q["Q19"] = (1 + REFLUX["C302"]) * boil(S["S34"], T["c302t"])
Q["Q18"] = Q["Q19"] + H(S["S34"], T["c302t"], "l") + H(S["S35"], T["c302b"], "l") - H(S["S33"], T["c301b"], "l")
Q["Q21"] = (1 + REFLUX["C303"]) * boil(S["S36"], T["c303t"]) + H(S["S36"], T["c303t"], "l") \
    - H(S["S36"], T["product"], "l")
Q["Q20"] = Q["Q21"] + H(S["S36"], T["product"], "l") + H(S["S37"], T["c303b"], "l") - H(S["S35"], T["c302b"], "l")
Q["P3"] = ETA_PUMP_POWER

# --- firebox: vents + natural gas (as methane) with 15 % excess air (D-010) ----------------------
COMB = dict(CH4=(2, 1, 2), CO=(0.5, 1, 0), C2H4=(3, 2, 2), KET=(2, 2, 1), ACE=(4, 3, 3),
            IPAC=(6, 5, 4), CO2=(0, 1, 0))  # O2, CO2, H2O per mol


def firebox(ng):
    fuel = add(S["S19"], S["S29"], {"CH4": ng})
    o2 = sum(x * COMB[c][0] for c, x in fuel.items())
    air = {"O2": o2 * (1 + EXCESS_O2)}
    air["N2"] = air["O2"] * 0.79 / 0.21
    flue = {"CO2": sum(x * COMB[c][1] for c, x in fuel.items()),
            "H2O": sum(x * COMB[c][2] for c, x in fuel.items()), "N2": air["N2"], "O2": o2 * EXCESS_O2}
    lhv = H(fuel, T0, "g") - H({c: flue[c] for c in ("CO2", "H2O")}, T0, "g")
    avail = (H(S["S19"], T["vent"], "g") + H(S["S29"], T["vent"], "g") + H({"CH4": ng}, T0, "g")
             + H(air, T0, "g") - H(flue, T_STACK, "g") - LOSS_FIRED * lhv)
    return avail, air, flue, lhv


lo, hi = 0.0, 500.0
for _ in range(100):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if firebox(mid)[0] < Q["COIL"] else (lo, mid)
S["S40"] = {"CH4": hi}
_, S["S41"], S["S43"], lhv = firebox(hi)


def quality(n, h_feed, t):
    """Liquid fraction q of a feed of enthalpy h_feed (kW) against saturation at t."""
    n = {c: x for c, x in n.items() if c in CAS and c not in ("KET", "CH4", "CO2")}
    return (H(n, t, "g") - h_feed) / (H(n, t, "g") - H(n, t, "l"))


def pinch_reflux(alpha, xf, xd, q):
    """Binary minimum reflux: the pinch where the feed line meets the equilibrium curve."""
    lo, hi = 0.0, 1.0
    for _ in range(80):
        x = (lo + hi) / 2
        y = alpha * x / (1 + (alpha - 1) * x)
        lo, hi = (x, hi) if q * x + (1 - q) * y < xf else (lo, x)
    return (xd - y) / (y - x)


def fenske(alpha, rec_light, rec_heavy_top):
    return math.log(rec_light / (1 - rec_light) * (1 - rec_heavy_top) / rec_heavy_top) / math.log(alpha)


def column_checks():
    f301 = add(S["S28"], {c: -S["S28"][c] for c in ("KET", "CH4", "CO2")})
    h301 = H(S["S26"], T["react"], "g") + H(S["S27"], T["quench"], "l") \
        - H({c: S["S28"][c] for c in ("KET", "CH4", "CO2")}, T["c301"], "g")
    f201 = add(S["S21"], S["S30"])
    pairs = {"C201": ("ACE", "IPAC", "S15", f201, 345.0,
                      H(S["S21"], T["still"], "g") + H(S["S30"], T["dist"], "l")),
             "C202": ("IPAC", "ACAC", "S24", S["S23"], T["c202t"], H(S["S23"], T["c201b"], "l")),
             "C301": ("IPAC", "ACAC", "S30", f301, T["c301"], h301),
             "C302": ("ACOH", "ACAC", "S34", S["S33"], 348.15, H(S["S33"], T["c301b"], "l")),
             "C303": ("ACAC", "AC2O", "S36", S["S35"], 355.0, H(S["S35"], T["c302b"], "l"))}
    out = {}
    for col, (lk, hk, top, feed, t, h) in pairs.items():
        a = psat(lk, t) / psat(hk, t)
        d = S[top]
        q = quality(feed, h, t)
        xf = feed[lk] / (feed[lk] + feed[hk])
        xd = d[lk] / (d[lk] + d.get(hk, 0.0))
        out[col] = dict(alpha=a, q=q, rmin=pinch_reflux(a, xf, xd, q), reflux=REFLUX[col],
                        nmin=fenske(a, d[lk] / feed[lk], d.get(hk, 0.0) / feed[hk]))
    return out


INPUTS = ("S2", "S7", "S16", "S40", "S41")


def results():
    out = {k: {"flow": kg(S[k])} for k in INPUTS}
    burner = add(S["S19"], S["S29"], S["S40"], S["S41"])
    for k, n in (("S42", burner), ("S43", S["S43"])):
        total = sum(n.values())
        out[k] = {"flow": kg(n), "composition": {c: x / total for c, x in n.items()}}
    out.update({k: {"duty": v} for k, v in Q.items() if k != "LOSS"})
    return out


if __name__ == "__main__":
    for k in sorted((k for k in S if k[0] == "S" and k[1:].isdigit()), key=lambda k: int(k[1:])):
        m = kg(S[k])
        print(f"{k:4s} {m:9.2f} kg/h  " + " ".join(f"{c}:{x * MW[c] / m:.4f}" for c, x in S[k].items() if x > 1e-9))
    print("quench fraction", S["beta"])
    print(" ".join(f"{k}={v:.1f}" for k, v in Q.items()))
    m_in = sum(kg(S[k]) for k in ("S1", "S2", "S7", "S14", "S16", "S40", "S41"))
    m_out = sum(kg(S[k]) for k in ("S12", "S36", "S38", "S43"))
    print(f"mass in {m_in:.3f} out {m_out:.3f} kg/h; fired {lhv:.0f} kW, coil {Q['COIL']:.0f} kW")
    p = kg(S["S36"])
    print(f"purity {S['S36']['ACAC'] * MW['ACAC'] / p:.5f}; acetone {kg(S['S14']) / p:.4f}, acid {kg(S['S1']) / p:.4f}, "
          f"gas {kg(S['S40']) / p:.4f}, residue {kg(S['S38']) / p:.4f}, water {kg(S['S12']) / p:.4f} kg/kg")
    st = ("Q1", "Q4", "Q9", "Q10", "Q12", "Q17", "Q18", "Q20")
    print(f"steam {sum(Q[k] for k in st) / p:.3f} kWh/kg, power {(Q['P1'] + Q['P2'] + Q['P3']) / p:.3f} kWh/kg")
    print(f"rearrangement: enthalpy balance {react_ideal:.1f} kW against {Q['P2']:.1f} kW from the patent's ratio")
    lq = kg(S["S20"])
    heavy = {c: S["S20"].get(c, 0) for c in ("DHA", "IPH", "AC2O", "H2SO4")}
    print(f"liquor wt%: ester {S['S20']['IPAC'] * MW['IPAC'] / lq:.3f}, acetone {S['S20']['ACE'] * MW['ACE'] / lq:.3f}, rest {kg(heavy) / lq:.3f}")
    gas = add({}, {c: S["S26"][c] for c in ("KET", "CH4", "CO2")})
    print(f"gas by-products {kg(gas) / kg(S['S24']):.4f} kg per kg of ester fed")
    for k, v in column_checks().items():
        print(k, {a: round(b, 2) for a, b in v.items()})
    print("acetylacetone vapour pressure at 342.7 / 378 K:", round(psat("ACAC", 342.7), 1), round(psat("ACAC", 378.15), 1), "kPa")
    if target := os.environ.get("BALANCE_OUTPUT"):
        Path(target).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py",
                                            "cases": {"design": results()}}, indent=1, default=float))
