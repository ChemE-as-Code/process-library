"""What core cannot calculate in the bio-ethylene plant (DESIGN.md D-008, D-010).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
design specifications (the ethanol for 200 kt/a, the purge that gives 1 kg of dilution steam per kg
of ethanol, the caustic, the combustion air), the conversion reactors R101, R202 and H101, the
component separators, the splitter and the dilution-steam recycle (tear S24), and writes R-101's
conversion duty Q4 (the heat of F-101's three interheater coils) on the elements basis from the
ideal-gas data of process/materials.yaml (core ADR 0059). This script reads the streams propagate
wrote and gives what core has no model for (DESIGN.md L-2 to L-4):

- the temperatures of the adiabatic mixers M101 (S4), M401 (S26), M501 (S32) and M601 (S34), of
  the pumped ethanol (S2), of the effluent after E-102 (S8), E-103 (S38) and E-104 (S40, both
  partly condensed: water to saturation by IAPWS-95) and of K-201's discharge (S11);
- every other duty and power (kW): Q1 to Q3, Q5 to Q19, P1 to P4;
- the natural gas S33, from the firebox's energy balance.

S33 changes the air that propagate solves, and the air the flue gas this script balances: run
propagate and this script in turn until neither changes (one round from a converged state).

One enthalpy basis per component throughout:
- ethanol, water, diethyl ether and acetaldehyde (CONDENSABLE): liquids from 298.15 K at a
  constant heat capacity, vapours from the liquid at 298.15 K through the heat of vaporization at
  298.15 K and the ideal-gas heat capacity of process/materials.yaml;
- the hydrocarbons and permanent gases: ideal gases from 298.15 K; where they are liquid (the C2
  splitter's product, reflux and bottoms) the heat of vaporization at that temperature is taken
  off; dissolved in water they are counted as gases (their heat of solution is left out, L-2);
- NaOH and Na2CO3 carry no sensible heat (their water does).
The liquid heat capacities and heats of vaporization are thermo 0.6.1's values (DESIGN.md SRC-5),
single facts with the method named (library ADR 0037). The firebox is balanced on the ideal-gas
basis with the lower heating values from the formation enthalpies of process/materials.yaml.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from chemicals.iapws import iapws95_Psat

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618  # kJ/(kmol K)

# liquid heat capacities, kJ/(kmol K): thermo 0.6.1 HeatCapacityLiquid, the mean over the range
# each liquid sees here (ethanol HEOS_FIT 298-436 K; water HEOS_FIT 298-390 K; diethyl ether
# HEOS_FIT and acetaldehyde DADGOSTAR_SHAW 270-300 K), DESIGN.md SRC-5
CP_LIQ = {"ETOH": 145.0, "H2O": 75.6, "DEE": 169.8, "ACH": 74.6}
# heats of vaporization at 298.15 K, kJ/kmol: thermo 0.6.1 EnthalpyVaporization (HEOS_FIT; acetaldehyde
# DIPPR_PERRY_8E), SRC-5
HVAP_298 = {"ETOH": 42413.0, "H2O": 43987.0, "DEE": 27152.0, "ACH": 25480.0}
CONDENSABLE = tuple(HVAP_298)
NO_HEAT = ("NAOH", "NA2CO3")
# heats of vaporization of the light hydrocarbons where they are liquid, kJ/kmol (thermo 0.6.1,
# HEOS_FIT), SRC-5: ethylene at the joint condenser (248.15 K) and the product (251.15 K); the
# bottoms at 267.4 K
HVAP_C2H4_248 = 8739.0
HVAP_LIGHT = {
    251.15: {"C2H4": 8416.0},
    267.4: {"C2H4": 6335.0, "C2H6": 9722.0, "C3H6": 16264.0, "C4H8": 21990.0},
}
HVAP_H2O_365 = 41027.0  # water at the stripper's reflux condenser
RHO_ETOH = 785.0  # kg/m3 at 298 K (thermo 0.6.1)
RHO_H2O = 965.0  # kg/m3 near 360 K (thermo 0.6.1, rounded)

# from SRC-1 (Arvidsson and Lundin 2011): the joint condenser's 8.5 MW at -25 degC for 23 415 kg/h
# of ethylene (section 4.2.2 and Table 4.4); the reflux ratio it implies over the distillate:
SRC1_COND_KW = 8500.0
SRC1_ETHYLENE_KMOLH = 23415.0 / 28.053
REFLUX_C301 = SRC1_COND_KW * 3600.0 / (SRC1_ETHYLENE_KMOLH * HVAP_C2H4_248) - 1.0

# design choices (DESIGN.md D-008, D-010), ASSUMED unless a source is named
ETA_COMPRESSOR = 0.72  # isentropic efficiency of K-201's stages (SRC-1 section 3.2.4: 72 %)
ETA_DRIVE = 0.95  # motor and gear
ETA_PUMP = 0.70
CARNOT_SHARE = 0.60  # refrigeration COP as a share of Carnot's (as ethylene-1, D-014 there)
T_EVAP = 243.15  # K, propylene evaporating 5 K below the joint condenser
T_COND = 313.15  # K, propylene condensing on cooling water
STRIP_VL = 0.25  # stripper boil-up, mol vapour per mol of feed (1.7 x the minimum, D-007)
DH_ADS = 55000.0  # kJ/kmol, heat of adsorption of water on 3A sieve
REGEN_FACTOR = 4.0  # regeneration heat per heat of desorption (bed, vessel and gas heated)
QUENCH_DT = 50.0  # K, rise of the quench tower's circulating water
QUENCH_HEAD_KPA = 400.0  # kPa, its pump head
PUMPS_OTHER_KW = 60.0  # caustic, reflux, bottoms and transfer pumps
FURNACE_LOSS = 0.02  # casing and radiation loss of F-101, share of the fuels' LHV
O2_FLUE = 0.025  # mol fraction in the wet flue gas (the spec air)
X_O2_AIR = 0.2095


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    combustion = {r["conversion"]["key"]: r["stoichiometry"] for r in reactions["reactions"]
                  if r["id"].startswith("CB_")}
    return comps, streams, energy, combustion


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def h_ig(comp, t):
    """Ideal-gas sensible enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]

    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(len(a)))

    return R * (integral(t) - integral(T0))


def enthalpy(flows, t, phase, comps):
    """kW of a stream on the basis of the module docstring."""
    total = 0.0
    light_hvap = HVAP_LIGHT.get(round(t, 2), {})
    for c, n in flows.items():
        if c in NO_HEAT:
            continue
        if c in CONDENSABLE:
            h = CP_LIQ[c] * (t - T0) if phase == "liquid" else HVAP_298[c] + h_ig(comps[c], t)
        else:
            h = h_ig(comps[c], t)
            if phase == "liquid" and c in light_hvap:
                h -= light_hvap[c]
        total += n * h
    return total / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, flows, phase, comps, lo=200.0, hi=900.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, phase, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def cp_mix(flows, t, comps):
    n = sum(flows.values())
    return sum(f * (h_ig(comps[c], t + 0.5) - h_ig(comps[c], t - 0.5))
               for c, f in flows.items() if c not in NO_HEAT) / n


def main() -> None:
    comps, streams, energy, combustion = load()
    temps: dict[str, float] = {}
    out: dict[str, dict] = {}

    def t_of(sid):
        return temps.get(sid, state(streams[sid], "temperature"))

    def f(sid):
        return kmol(streams[sid], comps)

    def h(sid, t=None, phase=None):
        s = streams[sid]
        return enthalpy(f(sid), t if t is not None else t_of(sid),
                        phase or state(s, "phase", "vapor"), comps)

    def mix(out_sid, in_sids):
        t = solve_t(sum(h(s) for s in in_sids), f(out_sid), state(streams[out_sid], "phase"), comps)
        temps[out_sid] = t
        return t

    def mass(sid):
        return streams[sid]["state"]["design"]["flow"]["value"]

    # ---------------------------------------------------------------- feed and reaction
    # P-101: the ethanol from 300 to 1450 kPa(a)
    dp = state(streams["S2"], "pressure") - state(streams["S1"], "pressure")
    out["P1"] = mass("S1") / RHO_ETOH / 3600.0 * dp / ETA_PUMP / ETA_DRIVE
    temps["S2"] = t_of("S1") + out["P1"] * ETA_DRIVE * (1 - ETA_PUMP) / (
        mass("S1") / 3600.0 * 2.44)  # pump heat into the liquid (cp 2.44 kJ/(kg K))
    # E-103: the liquid ethanol preheated to S37 against the effluent S8 (Q18)
    out["Q18"] = h("S37") - h("S2")
    # E-101: vaporised and superheated to S3 on MP steam (Q1)
    out["Q1"] = h("S3") - h("S37")
    # M101: the ethanol vapour and the dilution steam S24
    mix("S4", ("S3", "S24"))
    # E-102: the feed S4 heated to S5 against the effluent S7, which leaves as S8 (Q2)
    out["Q2"] = h("S5") - h("S4")
    temps["S8"] = solve_t(h("S7") - out["Q2"], f("S8"), "vapor", comps)
    # F-101 feed coil: S5 to 723.15 K (Q3); the interheaters are R-101's duty Q4 (propagate)
    out["Q3"] = h("S6") - h("S5")
    q4 = energy["Q4"]["state"]["design"]["duty"]["value"]

    # ---------------------------------------------------------------- quench, compression, caustic, drying
    # E-103's hot side: S8 cooled and partly condensed to S38; its temperature is where the
    # effluent, its water condensed down to saturation (IAPWS-95, the other condensables left in
    # the vapour), holds h(S8) - Q18
    g8 = f("S8")
    n_other = sum(n for c, n in g8.items() if c != "H2O")

    def h_wet(t, p):
        psat = iapws95_Psat(t) / 1000.0
        w_vap = min(g8["H2O"], n_other * psat / max(p - psat, 1e-9))
        vap = dict(g8)
        vap["H2O"] = w_vap
        return (enthalpy(vap, t, "vapor", comps)
                + enthalpy({"H2O": g8["H2O"] - w_vap}, t, "liquid", comps))

    def t_wet(target, p, hi):
        lo = 300.0
        for _ in range(100):
            mid = (lo + hi) / 2
            if h_wet(mid, p) > target:
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2

    h38 = h("S8") - out["Q18"]
    temps["S38"] = t_wet(h38, state(streams["S38"], "pressure"), t_of("S8"))
    # C-401: its feed S28 at the process water's temperature (M401: S10 and S14 mixed); boil-up
    # STRIP_VL x the feed's moles; the overhead S29 leaves as vapour, the rest of the vapour is
    # condensed as reflux (Q16); the reboiler E-104 closes the balance (Q15) on the effluent S38,
    # which leaves as S40
    mix("S26", ("S10", "S14"))
    v = STRIP_VL * sum(f("S28").values())
    out["Q16"] = (v - sum(f("S29").values())) * HVAP_H2O_365 / 3600.0
    out["Q15"] = out["Q16"] + h("S29") + h("S30") - h("S28", t_of("S26"), "liquid")
    h40 = h38 - out["Q15"]
    temps["S40"] = t_wet(h40, state(streams["S40"], "pressure"), temps["S38"])
    # T-201: the effluent quenched to the gas S9 (313 K, saturated) and the net water S10 (363 K);
    # its circulating water cooled on cooling water (Q5)
    out["Q5"] = h40 - h("S9") - h("S10")
    # K-201: two intercooled stages of equal ratio, ideal gas, the intercooler to 313.15 K (Q6),
    # SRC-1's 72 % isentropic efficiency; the water condensing in the intercooler is counted in E-201
    g = f("S9")
    ratio = math.sqrt(state(streams["S11"], "pressure") / state(streams["S9"], "pressure"))
    w_total = 0.0
    t_in = t_of("S9")
    t_out = t_in
    for stage in (1, 2):
        cp = cp_mix(g, t_in, comps)
        t_s = t_in * ratio ** (R / cp)
        w = (enthalpy(g, t_s, "vapor", comps) - enthalpy(g, t_in, "vapor", comps)) / ETA_COMPRESSOR
        t_out = solve_t(enthalpy(g, t_in, "vapor", comps) + w, g, "vapor", comps)
        w_total += w
        if stage == 1:
            out["Q6"] = enthalpy(g, t_out, "vapor", comps) - enthalpy(g, 313.15, "vapor", comps)
            t_in = 313.15
    temps["S11"] = t_out
    out["P2"] = w_total / ETA_DRIVE
    # E-201 and V-201: the gas cooled to 313 K, the water and oxygenates condensed (Q7)
    out["Q7"] = h("S11") - h("S13") - h("S14", None, "liquid")
    # A-203: the water desorbed from the sieve at REGEN_FACTOR x its heat of adsorption, the
    # regeneration gas then cooled and its water condensed on cooling water (Q8 in, Q9 out)
    n_w = f("S20").get("H2O", 0.0)
    out["Q8"] = REGEN_FACTOR * n_w * DH_ADS / 3600.0
    out["Q9"] = out["Q8"]

    # ---------------------------------------------------------------- cold section
    # E-301: the dry gas chilled to S21 (Q10)
    out["Q10"] = h("S19") - h("S21")
    # C-301 / C-302: the joint condenser at 248 K condenses (R + 1) x the product's moles of
    # ethylene, R from SRC-1's condenser duty (Q11); the reboilers close the balance (Q12)
    d = sum(f("S22").values())
    out["Q11"] = (REFLUX_C301 + 1.0) * d * HVAP_C2H4_248 / 3600.0
    out["Q12"] = out["Q11"] + h("S22") + h("S23") + h("S25") - h("S21")
    # K-501: propylene refrigeration at T_EVAP rejecting at T_COND, COP CARNOT_SHARE x Carnot; its
    # condensing refrigerant heats the reboilers (Q12), the rest to cooling water (Q13)
    cop = CARNOT_SHARE * T_EVAP / (T_COND - T_EVAP)
    out["P3"] = (out["Q10"] + out["Q11"]) / cop / ETA_DRIVE
    out["Q13"] = out["Q10"] + out["Q11"] + out["P3"] - out["Q12"]

    # ---------------------------------------------------------------- process water and dilution steam
    # E-401: the process water S27 evaporated to the dilution steam S24 on MP steam (Q14)
    out["Q14"] = h("S24") - h("S27", t_of("S26"), "liquid")
    # (C-401 is balanced above, with E-104)
    # E-402: the stripped water cooled (Q17); M501: the effluent
    out["Q17"] = h("S30") - h("S31")
    mix("S32", ("S31", "S18", "S20"))
    # pumps: the quench water circulation (Q5 at QUENCH_DT rise), the DSG feed (900 to 1500 kPa)
    # and the others (P4)
    q_circ = out["Q5"] / (CP_LIQ["H2O"] / 18.015 * QUENCH_DT) / RHO_H2O  # m3/s
    p_quench = q_circ * QUENCH_HEAD_KPA / ETA_PUMP / ETA_DRIVE
    p_dsg = mass("S27") / RHO_H2O / 3600.0 * (state(streams["S27"], "pressure") - 900.0) / ETA_PUMP / ETA_DRIVE
    out["P4"] = p_quench + p_dsg + PUMPS_OTHER_KW

    # ---------------------------------------------------------------- fuel and firebox
    # E-601: the bottoms S25 vaporised to S39 on LP steam (Q19); M601: the lights S23, the
    # vaporised bottoms S39 and the natural gas S33; the stripper overhead S29 on its own burner
    out["Q19"] = h("S39") - h("S25")
    hf = {c: comps[c]["ideal_gas"]["dHf_298"] for c in comps if "ideal_gas" in comps[c]}

    def lhv(c):
        st = combustion[c]
        return -sum(nu * hf[k] for k, nu in st.items())  # kJ/kmol of c burnt (nu of c is -1)

    def h_igbasis(sid):
        """A vapour stream on the ideal-gas basis (the condensables' heat of vaporization off)."""
        fl = f(sid)
        return h(sid) - sum(fl.get(c, 0.0) * HVAP_298[c] for c in CONDENSABLE) / 3600.0

    absorbed = out["Q3"] + q4
    fixed = {}
    for sid in ("S23", "S39", "S29"):
        for c, n in f(sid).items():
            fixed[c] = fixed.get(c, 0.0) + n
    lhv_fixed = sum(n * lhv(c) for c, n in fixed.items() if c in combustion) / 3600.0
    h_fixed = h_igbasis("S23") + h_igbasis("S39") + h_igbasis("S29")
    t_flue = t_of("S36")
    air = f("S35")
    n_air_x = {c: n / sum(air.values()) for c, n in air.items()}

    def flue_for(n_ng):
        fuel = dict(fixed)
        fuel["CH4"] = fuel.get("CH4", 0.0) + n_ng
        o2 = 0.0
        flue: dict[str, float] = {}
        for c, n in fuel.items():
            if c in combustion:
                for k, nu in combustion[c].items():
                    if k == "O2":
                        o2 += -nu * n
                    elif k != c:
                        flue[k] = flue.get(k, 0.0) + nu * n
            else:
                flue[c] = flue.get(c, 0.0) + n
        n_flue_no_air = sum(flue.values())
        # (x a - o2) = y (n + a - o2): the O2 left over a flue of the products and the air less
        # the O2 burnt
        a = ((1 - O2_FLUE) * o2 + O2_FLUE * n_flue_no_air) / (X_O2_AIR - O2_FLUE)
        for c, x in n_air_x.items():
            flue[c] = flue.get(c, 0.0) + a * x
        flue["O2"] -= o2
        return flue, a

    def residual(n_ng):
        flue, _ = flue_for(n_ng)
        fired = lhv_fixed + n_ng * lhv("CH4") / 3600.0
        h_ng = n_ng * h_ig(comps["CH4"], t_of("S33")) / 3600.0
        h_flue = sum(n * h_ig(comps[c], t_flue) for c, n in flue.items()) / 3600.0
        return fired * (1 - FURNACE_LOSS) + h_fixed + h_ng - h_flue - absorbed

    lo, hi = 0.0, 2000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if residual(mid) > 0:
            hi = mid
        else:
            lo = mid
    n_ng = (lo + hi) / 2
    out["S33"] = {"flow": round(n_ng * comps["CH4"]["molar_mass"], 1)}
    flue, a = flue_for(n_ng)
    fired = lhv_fixed + n_ng * lhv("CH4") / 3600.0
    # S34's temperature: S23, S39 and S33 mixed adiabatically
    mix("S34", ("S23", "S39", "S33"))

    result = {}
    for k, v in out.items():
        result[k] = v if isinstance(v, dict) else {"duty": round(v, 1)}
    for sid, t in temps.items():
        result.setdefault(sid, {})["temperature"] = round(t, 2)

    eth = mass("S22") / 1000.0  # t/h of product
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"C-301 reflux ratio from SRC-1's condenser duty: {REFLUX_C301:.3f}; refrigeration COP {cop:.3f}")
    print(f"F-101: absorbed {absorbed:.1f} kW (Q3 {out['Q3']:.1f}, Q4 {q4:.1f}); fired {fired:.1f} kW LHV, "
          f"of which by-products {lhv_fixed:.1f} kW and natural gas {fired - lhv_fixed:.1f} kW "
          f"({out['S33']['flow']} kg/h); efficiency on LHV {absorbed / fired:.3f}; air {a * 28.85:.0f} kg/h "
          f"(propagate's S35: {mass('S35'):.0f})")
    mp = out["Q1"] + out["Q14"] + out["Q8"]
    lp = out["Q19"]
    power = out["P1"] + out["P2"] + out["P3"] + out["P4"]
    cw = sum(out[k] for k in ("Q5", "Q6", "Q7", "Q9", "Q13", "Q16", "Q17"))
    print(f"per t of ethylene: MP steam {mp / eth:.1f} kWh, LP steam {lp / eth:.1f} kWh, "
          f"natural gas {(fired - lhv_fixed) / eth:.1f} kWh (LHV), electricity {power / eth:.1f} kWh "
          f"(refrigeration {out['P3'] / eth:.1f}), cooling water {cw / eth:.1f} kWh")

    # plant energy balance on the formation-enthalpy basis (ideal gas at 298.15 K; a condensable's
    # liquid is its gas less HVAP_298): the feeds, steam, power and the natural gas's heat of
    # formation in; the products, cooling water, flue gas and casing loss out. NaOH and Na2CO3 are
    # left out (the caustic's heat of neutralisation, some 35 kW, is not counted, D-006).
    def h_abs(sid, t=None, phase=None):
        fl = f(sid)
        base = sum(n * hf[c] for c, n in fl.items() if c in hf) / 3600.0
        cond = sum(fl.get(c, 0.0) * HVAP_298[c] for c in CONDENSABLE) / 3600.0
        return base + h(sid, t, phase) - cond

    h_ng = n_ng * (hf["CH4"] + h_ig(comps["CH4"], t_of("S33"))) / 3600.0
    flue_abs = sum(n * (hf[c] + h_ig(comps[c], t_flue)) for c, n in flue.items()) / 3600.0
    e_in = h_abs("S1") + h_abs("S15") + h_ng + mp + lp + power
    e_out = (h_abs("S22") + h_abs("S32") + flue_abs + FURNACE_LOSS * fired + cw)
    print(f"plant energy balance: in {e_in:.1f} kW, out {e_out:.1f} kW, difference "
          f"{e_in - e_out:.1f} kW ({(e_in - e_out) / (mp + lp + power + fired) * 100:.2f} % of the "
          f"heat, power and fuel put in)")
    for k in sorted(result):
        print(k, result[k])
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
