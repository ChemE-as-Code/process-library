"""What core cannot calculate in the ethylene oxide plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate and the reactor feed of US 7 193 094 B2
Example 1), the conversion steps R101 and R201, the component separators, the splitters and the
three recycles (tears S3, S21, S23), and writes R101's duty Q1 on the elements basis from the
ideal-gas data of process/materials.yaml and R201's duty Q8 on Hess's path for a liquid step
(core ADR 0059). This script reads the streams propagate wrote and gives what core has no model
for:

- the temperatures of the streams core does not derive (DESIGN.md L-4): the outlets of the
  adiabatic mixers M101 (S4), M102 (S6), M103 (S3), M104 (S15) and M201 (S24), the cycle gas
  at K-101's discharge (S16, S17, S18) and the rich absorbent leaving the adiabatic absorber
  (S22);
- every other duty and power (kW), the energy streams Q2 to Q7, Q9 to Q15 and P1 to P6, on one
  enthalpy basis: liquids from 298.15 K at a constant heat capacity, vapours from the liquid at
  298.15 K through the heat of vaporization at 298.15 K and the ideal-gas heat capacity of
  process/materials.yaml; the permanent gases (also where the absorbent carries them dissolved)
  as ideal gases. The heats of vaporization are the differences of the liquid and ideal-gas
  formation enthalpies, so the vapour is the ideal gas that R-101's duty uses and the dissolved
  ethylene oxide is the liquid that R201's heat of hydrolysis uses. No property package of core
  covers these mixtures (DESIGN.md L-2): heats of mixing (ethylene oxide in water, glycol in
  water) are left out, and the heat of absorption of ethylene oxide is taken as its heat of
  condensation.

The EO stripper C-201 (step C102) has a short rectifying section above its feed and a reflux
from the overhead condenser E-203 (DESIGN.md D-015): an activity coefficient of ethylene
oxide in water of 6.5 (ASSUMED central value; the open measured source gives about 5.9, DESIGN.md
D-015 item 1) sets its minimum reflux by Underwood's method on
an adiabatic flash of the feed, with the vapour pressures of `thermo` (the property extra of
cheme-as-code). The reflux adds its condensing duty to the reboiler (Q1 + Q5) and to E-203 (Q10);
the drawn streams S26 and S30 stay the net overhead and condensate.

The overhead condenser (step C103, DESIGN.md D-019) cools S26 to 303 K on cooling water (E-203,
where the reflux is drawn) and to 288 K on chilled water (E-206, a refrigeration unit); the split
at 303 K is the vapour fraction per component of an Aspen Plus flash (process/aspen/
c103-c106-design.inp). The drum's vapour S13 is scrubbed in the adiabatic light-ends reabsorber
(step C106, C-204) by the EO column bottoms S23 and a lean slipstream S38, both cooled to 303 K on
cooling water and to 288 K on chilled water (E-205); K-102 compresses the scrubbed gas S35.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml
from thermo import VaporPressure

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618  # kJ/(kmol K)

# liquid heat capacities, kJ/(kmol K): process/materials.yaml (thermo 0.6.1, mean over 313-410 K)
CONDENSABLE = ("H2O", "EO", "MEG")
# heats of vaporization at 298.15 K from the liquid to the ideal gas, kJ/kmol: the difference of
# the gas and liquid standard formation enthalpies of chemicals 1.5.2 (DESIGN.md SRC-5):
# water ATcT -241.822 - (-285.825); ethylene oxide ATcT gas -52.68, CRC liquid -78.0; ethylene
# glycol ATcT gas -389.42, CRC liquid -460.0 kJ/mol
HVAP_298 = {"H2O": 44003.0, "EO": 25320.0, "MEG": 70580.0}

# design choices (DESIGN.md D-008), ASSUMED
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-101 and of each stage of K-102
ETA_DRIVE = 0.95  # motor and gear
REGEN_KJ_PER_KG_CO2 = 3000.0  # hot carbonate regenerator steam per kg CO2 stripped
C104_REFLUX = 1.0  # reflux ratio of the EO column (mol reflux per mol distillate)
C104_TOP_T = 314.0  # condensing temperature of ethylene oxide at 300 kPa(a) (thermo)
C105_TOP_T = 373.15  # the bleed concentrator's vapour, atmospheric
CHILLER_COP = 3.0  # refrigeration units of the EO product chiller, E-206 and E-205 (evaporating near 278 K)
PUMP_EFF = 0.65  # lean absorbent pumps, hydraulic efficiency
LEAN_DENSITY = 1000.0  # kg/m3, the lean absorbent (water with about 9 wt% glycol)
CARBONATE_PUMPS_KW = 300.0  # solution pumps of A-101
AUX_KW = 150.0  # EO column reflux and bottoms pumps, condensate, bleed and product pumps

# EO stripper C-201 (step C102) with a rectifying section and reflux (DESIGN.md D-015)
# ASSUMED central value for EO in water at the stripper's conditions; the open measured source
# (Conway et al. 1983 via Sander 2023) gives about 5.8 to 5.9 at 384 to 388 K; DESIGN.md D-015 item 1
GAMMA_EO = 6.5
C102_FEED_STAGE_KPA = 260.0  # ASSUMED, between the 250 kPa(a) top and the 270 kPa(a) bottoms
C102_REFLUX_FACTOR = 1.2  # reflux ratio over its minimum, ASSUMED (1.2 to 1.35 is the usual range)
VLE_CAS = {"EO": "75-21-8", "H2O": "7732-18-5", "MEG": "107-21-1"}
# ASSUMED: the dissolved gases as five times as volatile as EO (they leave overhead;
# Rmin 0.760 at 1.01 times, 0.745 as the factor goes to infinity; Q5 within 0.1 MW)
GAS_ALPHA_FACTOR = 5.0

# overhead condenser and light-ends reabsorber (DESIGN.md D-019)
C103_CW_T = 303.15  # E-203's outlet on cooling water (298.15 K supply), ASSUMED; the reflux is drawn here
# vapour fraction of each component of S26 at 303.15 K and 240 kPa(a): Aspen Plus V14 flash, NRTL with
# VLE-IG's EO-water pair, the gases as Henry components (process/aspen/c103-c106-design.inp)
C103_CW_VAPOUR = {"C2H4": 0.998946, "C2H6": 0.999585, "CH4": 0.99969, "O2": 0.999698, "AR": 0.999671,
                  "CO2": 0.992619, "H2O": 0.0158401, "EO": 0.344569}
SOLVENT_T = 288.15  # the reabsorber's solvent after E-205's chilled section, ASSUMED (above the EO hydrate)


def load(root=ROOT):
    flowsheet = yaml.safe_load((root / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((root / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    return comps, streams, energy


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


def cp_ig(comp, t):
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(a[i] * t ** i for i in range(len(a)))


def enthalpy(flows, t, phase, comps):
    """kW of a stream on the basis of the module docstring."""
    total = 0.0
    for c, n in flows.items():
        if phase == "liquid" and c in CONDENSABLE:
            h = comps[c]["liquid_heat_capacity"] * (t - T0)
        elif c in CONDENSABLE:
            h = HVAP_298[c] + h_ig(comps[c], t)
        else:  # permanent gases, also where a liquid carries them
            h = h_ig(comps[c], t)
        total += n * h
    return total / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, flows, phase, comps, lo=250.0, hi=800.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, phase, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def compress(flows, t_in, ratio, comps):
    """Isentropic ideal-gas compression with the mean cp at the inlet: (work kW, outlet K)."""
    n = sum(flows.values())
    cp = sum(f * cp_ig(comps[c], t_in) for c, f in flows.items()) / n
    t_s = t_in * ratio ** (R / cp)
    w_s = enthalpy(flows, t_s, "vapor", comps) - enthalpy(flows, t_in, "vapor", comps)
    w = w_s / ETA_COMPRESSOR
    t_out = solve_t(enthalpy(flows, t_in, "vapor", comps) + w, flows, "vapor", comps)
    return w, t_out


def bisect(f, lo, hi, n=200):
    """The root of an increasing f on (lo, hi)."""
    for _ in range(n):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def stripper_reflux(feed, t_feed, distillate, comps):
    """C-201's minimum reflux (Underwood, constant volatility) at the ASSUMED activity coefficient.

    The feed (liquid at t_feed) is flashed adiabatically at the feed stage's pressure: K = gamma
    psat / P with gamma 6.5 for EO and 1 for water and glycol (all ASSUMED), the dissolved gases all
    to the vapour; the energy on this script's enthalpy basis. Its liquid fraction is Underwood's
    q, its temperature sets the relative volatilities. Returns (Rmin, q, flash K, alpha EO/H2O).
    """
    vp = {c: VaporPressure(CASRN=cas) for c, cas in VLE_CAS.items()}
    gamma = {"EO": GAMMA_EO, "H2O": 1.0, "MEG": 1.0}
    p = C102_FEED_STAGE_KPA * 1e3
    n_f = sum(feed.values())
    gas = {c: n for c, n in feed.items() if c not in CONDENSABLE}
    cond = {c: n for c, n in feed.items() if c in CONDENSABLE}

    def split(t):
        k = {c: gamma[c] * vp[c](t) / p for c in cond}
        z = {c: n / n_f for c, n in cond.items()}
        zg = sum(gas.values()) / n_f
        # Rachford-Rice with the gases at infinite K; decreasing in the vapour fraction b
        b = bisect(lambda b: -(sum(z[c] * (k[c] - 1) / (1 + b * (k[c] - 1)) for c in z) + zg / b),
                   1e-9, 0.999)
        vap = {c: n_f * b * z[c] * k[c] / (1 + b * (k[c] - 1)) for c in z}
        vap.update(gas)
        liq = {c: cond[c] - vap[c] for c in cond}
        return vap, liq

    h_feed = enthalpy(feed, t_feed, "liquid", comps)

    def excess(t):  # the flash's outlets' enthalpy less the feed's: increases with t
        vap, liq = split(t)
        return enthalpy(vap, t, "vapor", comps) + enthalpy(liq, t, "liquid", comps) - h_feed

    t_flash = bisect(excess, 300.0, t_feed)
    vap, liq = split(t_flash)
    q = sum(liq.values()) / n_f
    alpha = {c: gamma[c] * vp[c](t_flash) / vp["H2O"](t_flash) for c in cond}
    for c in gas:
        alpha[c] = GAS_ALPHA_FACTOR * alpha["EO"]
    zf = {c: n / n_f for c, n in feed.items()}
    n_d = sum(distillate.values())
    xd = {c: n / n_d for c, n in distillate.items()}
    theta = bisect(lambda th: sum(alpha[c] * zf[c] / (alpha[c] - th) for c in zf) - (1 - q),
                   1.0 + 1e-9, alpha["EO"] - 1e-9)
    r_min = sum(alpha[c] * xd[c] / (alpha[c] - theta) for c in xd) - 1
    return r_min, q, t_flash, alpha["EO"]


def main(root: Path = ROOT, quiet: bool = False, strict: bool = True) -> dict:
    """Solve and print the balance; return the duties and the key figures.

    scripts/selectivity_sensitivity.py calls it on a copy of the plant (quiet, not strict: a
    selectivity that raises more steam than the plant uses gives a negative Q5, a surplus).
    """
    comps, streams, energy = load(root)
    say = (lambda *a, **k: None) if quiet else print
    temps: dict[str, float] = {}

    def t_of(sid):
        return temps.get(sid, state(streams[sid], "temperature"))

    def h(sid, t=None, phase=None):
        s = streams[sid]
        return enthalpy(kmol(s, comps), t if t is not None else t_of(sid),
                        phase or state(s, "phase", "vapor"), comps)

    def mix(out_sid, in_sids):
        """An adiabatic mixer's outlet temperature from its inlets' enthalpy."""
        t = solve_t(sum(h(s) for s in in_sids), kmol(streams[out_sid], comps),
                    state(streams[out_sid], "phase"), comps)
        temps[out_sid] = t
        return t

    def duty(eid):
        return energy[eid]["state"]["design"]["duty"]["value"]

    out: dict[str, dict] = {}

    # ---- cycle gas: K-102 (the reabsorber's gas S35, two stages, intercooled), M104, K-101, M103
    f35 = kmol(streams["S35"], comps)
    ratio = state(streams["S14"], "pressure") / state(streams["S35"], "pressure")
    stage = ratio ** 0.5
    w102 = 0.0
    q15 = 0.0
    t_in = t_of("S35")
    for _ in range(2):
        w, t_out = compress(f35, t_in, stage, comps)
        w102 += w
        q15 += enthalpy(f35, t_out, "vapor", comps) - enthalpy(f35, t_of("S14"), "vapor", comps)
        t_in = t_of("S14")
    out["P2"] = {"duty": round(w102 / ETA_DRIVE, 1)}
    out["Q15"] = {"duty": round(q15, 1)}

    mix("S15", ("S12", "S14"))
    f15 = kmol(streams["S15"], comps)
    w101, t16 = compress(f15, temps["S15"],
                         state(streams["S16"], "pressure") / state(streams["S15"], "pressure"), comps)
    out["P1"] = {"duty": round(w101 / ETA_DRIVE, 1)}
    for sid in ("S16", "S17", "S18"):
        temps[sid] = t16

    # ---- A-101: regenerator steam per kg of CO2 stripped (Q2, raised in R-101), rejected with
    # the gas's sensible change to cooling water (Q12); solution pumps (P4)
    co2_kg = kmol(streams["S19"], comps).get("CO2", 0.0) * comps["CO2"]["molar_mass"]
    q2 = co2_kg * REGEN_KJ_PER_KG_CO2 / 3600.0
    q12 = q2 + h("S17") - h("S19") - h("S20")
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q12"] = {"duty": round(q12, 1)}
    out["P4"] = {"duty": CARBONATE_PUMPS_KW}

    mix("S3", ("S18", "S20"))
    mix("S4", ("S1", "S2", "S3"))
    mix("S6", ("S4", "S5"))

    # ---- E-101/E-102: the feed S6 heated to S7 by the effluent S8 (Q6), the rest of the
    # effluent's cooling to S9 on cooling water (Q7)
    q6 = h("S7") - h("S6")
    q7 = h("S8") - h("S9") - q6
    out["Q6"] = {"duty": round(q6, 1)}
    out["Q7"] = {"duty": round(q7, 1)}

    # ---- C-101: adiabatic absorber; the rich absorbent's temperature from its balance
    t22 = solve_t(h("S9") + h("S37") - h("S10"), kmol(streams["S22"], comps), "liquid", comps)
    temps["S22"] = t22

    # ---- C-204 (step C106, D-019): the solvent S23 + S38 cooled in E-205 to 303 K on cooling water
    # and to 288 K on chilled water (refrigeration work P8; Q17 takes both sections and the work);
    # the absorber is adiabatic, its bottoms' temperature from its balance (the heat of absorption
    # of the ethylene oxide taken as its heat of condensation, as in C-101)
    solvent = ("S23", "S38")
    h_solv_in = sum(h(s) for s in solvent)
    h_solv_cw = sum(h(s, C103_CW_T, "liquid") for s in solvent)
    h_solv = sum(h(s, SOLVENT_T, "liquid") for s in solvent)
    q_ch205 = h_solv_cw - h_solv
    p8 = q_ch205 / CHILLER_COP
    out["P8"] = {"duty": round(p8, 1)}
    out["Q17"] = {"duty": round(h_solv_in - h_solv_cw + q_ch205 + p8, 1)}
    temps["S36"] = solve_t(h("S13") + h_solv - h("S35"), kmol(streams["S36"], comps), "liquid", comps)

    # ---- M201 and the stripper C-102 (equipment C-201, D-015): the reboiler closes the balance of
    # the drawn streams and adds the condensing duty of the reflux (Q1 R-101's steam, Q5 imported
    # MP steam). The reflux is condensate of S30's composition, from S26's temperature to E-203's
    # outlet (D-019: drawn before the chilled trim).
    mix("S24", ("S22", "S36"))
    f26 = kmol(streams["S26"], comps)
    r_min, q_feed, t_flash, alpha_eo = stripper_reflux(kmol(streams["S25"], comps), t_of("S25"), f26, comps)
    reflux_ratio = C102_REFLUX_FACTOR * r_min
    f30 = kmol(streams["S30"], comps)
    n30 = sum(f30.values())
    reflux = {c: n / n30 * reflux_ratio * sum(f26.values()) for c, n in f30.items()}
    q_reflux = enthalpy(reflux, t_of("S26"), "vapor", comps) - enthalpy(reflux, C103_CW_T, "liquid", comps)
    q_closure = h("S26") + h("S27") - h("S25")
    q_reb102 = q_closure + q_reflux

    # ---- E-103: lean absorbent from S29 to S21, the heat to the rich side (Q8, propagate) and
    # to cooling water (Q9); the pumps' work (P3) ends up in the absorbent
    dp = state(streams["S21"], "pressure") - state(streams["S29"], "pressure")
    m29 = streams["S29"]["state"]["design"]["flow"]["value"]
    p3 = m29 / 3600.0 / LEAN_DENSITY * dp / PUMP_EFF
    q8 = duty("Q8")
    q9 = h("S29") + p3 - h("S21") - q8
    out["P3"] = {"duty": round(p3 / ETA_DRIVE, 1)}
    out["Q9"] = {"duty": round(q9, 1)}

    # ---- C103 (E-203, E-206, V-201; D-019): the stripper overhead to 303 K on cooling water with the
    # reflux (Q10), then to 288 K on chilled water (E-206, refrigeration work P7; Q16 the trim's heat
    # with the work), the drum's vapour S13 and condensate S30
    v303 = {c: n * C103_CW_VAPOUR.get(c, 0.0) for c, n in f26.items()}
    l303 = {c: n - v303[c] for c, n in f26.items()}
    h303 = enthalpy(v303, C103_CW_T, "vapor", comps) + enthalpy(l303, C103_CW_T, "liquid", comps)
    q10 = h("S26") - h303 + q_reflux
    q_trim = h303 - h("S13") - h("S30")
    p7 = q_trim / CHILLER_COP
    out["Q10"] = {"duty": round(q10, 1)}
    out["P7"] = {"duty": round(p7, 1)}
    out["Q16"] = {"duty": round(q_trim + p7, 1)}

    # ---- C-104: condenser at the reflux ratio (Q11); the reboiler (Q3, R-101's steam) closes
    # the balance
    f31 = kmol(streams["S31"], comps)
    v = {c: n * (C104_REFLUX + 1) for c, n in f31.items()}
    q11 = enthalpy(v, C104_TOP_T, "vapor", comps) - enthalpy(v, t_of("S31"), "liquid", comps)
    q3 = q11 + h("S31") + h("S23") - h("S30")
    out["Q11"] = {"duty": round(q11, 1)}
    out["Q3"] = {"duty": round(q3, 1)}
    out["P6"] = {"duty": AUX_KW}

    # ---- E-104: the product chilled from S31 to S32 by a refrigeration unit (P5), its heat and
    # work rejected to cooling water (Q14)
    q_chill = h("S31") - h("S32")
    p5 = q_chill / CHILLER_COP
    out["P5"] = {"duty": round(p5, 1)}
    out["Q14"] = {"duty": round(q_chill + p5, 1)}

    # ---- C-105: the bleed's water evaporated (Q4, R-101's steam) and condensed (Q13)
    f33 = kmol(streams["S33"], comps)
    q13 = enthalpy(f33, C105_TOP_T, "vapor", comps) - h("S33")
    q4 = q13 + h("S33") + h("S34") - h("S28")
    out["Q13"] = {"duty": round(q13, 1)}
    out["Q4"] = {"duty": round(q4, 1)}

    # ---- R-101: its heat raises steam for Q2, Q3 and Q4; propagate writes what is left (Q1) to
    # the stripper's reboiler, whose rest is imported (Q5)
    q1 = duty("Q1")
    q5 = q_reb102 - q1
    out["Q5"] = {"duty": round(q5, 1)}
    # cross-check of R-101 (printed only, propagate owns Q1): the gas-phase heat released at
    # 298.15 K less the gas's sensible heating from S7 to S8 (ideal gas, no latent heats)
    f7, f8 = kmol(streams["S7"], comps), kmol(streams["S8"], comps)
    ext = f8["EO"] - f7.get("EO", 0.0)
    comb = f7["C2H4"] - f8["C2H4"] - ext
    q_rxn = (ext * 105240.0 + comb * 1323150.0) / 3600.0
    sensible = (sum(n * h_ig(comps[c], t_of("S8")) for c, n in f8.items())
                - sum(n * h_ig(comps[c], t_of("S7")) for c, n in f7.items())) / 3600.0
    shell = q_rxn - sensible

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}
    say("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    say(f"R-101: {ext:.1f} kmol/h EO, {comb:.1f} kmol/h C2H4 burnt; reaction heat {q_rxn:.1f} kW, "
          f"gas heating {sensible:.1f} kW, to the shell {shell:.1f} kW (cross-check); "
          f"Q1 (propagate) {q1} + Q2 {q2:.1f} + Q3 {q3:.1f} + Q4 {q4:.1f} = {q1 + q2 + q3 + q4:.1f} kW")
    n25 = sum(kmol(streams["S25"], comps).values())
    v_top = sum(f26.values()) * (1 + reflux_ratio)
    v_strip = v_top - (1 - q_feed) * n25
    k_eo = GAMMA_EO * VaporPressure(CASRN=VLE_CAS["EO"])(t_flash) / (C102_FEED_STAGE_KPA * 1e3)
    say(f"C-201 (C102): feed flashes at {C102_FEED_STAGE_KPA:.0f} kPa(a) to {t_flash:.2f} K, q {q_feed:.5f};"
          f" alpha(EO/H2O) {alpha_eo:.1f} at gamma {GAMMA_EO}; Underwood Rmin {r_min:.3f}, design R {reflux_ratio:.3f}"
          f" ({C102_REFLUX_FACTOR} x Rmin), reflux {reflux_ratio * sum(f26.values()):.1f} kmol/h")
    say(f"   top vapour {v_top:.1f} kmol/h; stripping-section vapour {v_strip:.1f} kmol/h against L'/K(EO)"
          f" {(q_feed * n25 + reflux_ratio * sum(f26.values())) / k_eo:.1f} kmol/h at the feed stage (K {k_eo:.1f})")
    say(f"C-102 reboiler {q_reb102:.1f} kW = balance of the drawn streams {q_closure:.1f} + reflux {q_reflux:.1f}"
          f" = Q1 {q1} + imported Q5 {q5:.1f}")
    say(f"C103: E-203 to {C103_CW_T} K {q10:.1f} kW (reflux {q_reflux:.1f}), chilled trim E-206 {q_trim:.1f} kW"
        f" (P7 {p7:.1f}); C-204's solvent: E-205 cooling water {h_solv_in - h_solv_cw:.1f} kW, chilled"
        f" {q_ch205:.1f} kW (P8 {p8:.1f}); S36 {temps['S36']:.2f} K; EO to K-102"
        f" {f35.get('EO', 0.0):.3f} kmol/h ({100 * f35.get('EO', 0.0) / sum(f35.values()):.2f} mol%)")
    say(f"E-103: lean side {h('S29') + p3 - h('S21'):.1f} kW: Q8 {q8} to the rich side, Q9 {q9:.1f} to cooling water")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        say(k, out[k])
    if q5 < 0 and strict:
        raise SystemExit("R-101's steam exceeds the stripper's reboiler: route the excess (D-008)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")
    return {"out": out, "q_reb": q_reb102, "q_reflux": q_reflux, "r_min": r_min, "reflux_ratio": reflux_ratio,
            "q1": q1, "q2": q2, "q3": q3, "q4": q4, "q5": q5, "shell": shell}


if __name__ == "__main__":
    main()
