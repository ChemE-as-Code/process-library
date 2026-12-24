"""What core cannot calculate in the epichlorohydrin plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the capacity, the equimolar chlorine, the dilution, the lime
and the milk of lime), the conversion steps R101, R102, N201, R201 and R202 and the component
separators. No property package of core covers the chlorinated C3 compounds in water or a
calcium chloride brine (DESIGN.md L-2), so this script gives every temperature that follows from
a heat of reaction and every duty on simple, stated data:

- the heats of reaction from formation enthalpies (chemicals 1.5.2: liquid values of the
  organic compounds, the solids' standard formation enthalpies; the NBS tables' aqueous HCl and
  CaCl2), the adiabatic temperature of R101 (S5 to S7), the slaker R102 (S12), the mixer M201
  (S13), N201 (S14), R201 (S15) and R202 (S16);
- the feed-effluent exchanger E-201 (Q1, the brine's outlet temperature S19) and the brine cooler (Q8);
- the stripper C-201: reboiler (Q2) and condenser (Q3) at a steam to epichlorohydrin ratio of the
  overhead vapour (ASSUMED, from SRC-1's top distillate);
- the drying column C-301 (Q4, Q5);
- the vacuum finishing column C-302: its reboiler (Q6), condenser (Q7) and the heavy ends'
  temperature (S24) are DWSIM's (`cheme process simulate`, D-012), the product cooler Q9 follows
  from the distillate's temperature S26 as DWSIM gives it; the Underwood estimate below is a
  cross-check only (printed, never written to the balance output);
- the pumps and the lime agitators (P1).

Enthalpy basis: liquids from 298.15 K at a constant specific heat capacity (water-based
streams 4.15 kJ/(kg K), organic liquids 2.0, both ASSUMED); latent heats from chemicals 1.5.2's
Riedel estimate at the normal boiling point carried to the temperature by Watson's relation;
vapour pressures from the Clausius-Clapeyron relation anchored at the normal boiling point.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from chemicals import Hfl, Hfs, Pc, Riedel, Tb, Tc, Watson

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618  # J/(mol K)

# --- data (DESIGN.md SRC-9) ----------------------------------------------------------------
# Aqueous formation enthalpies at infinite dilution, kJ/mol: the NBS tables (Wagman et al. 1982,
# J. Phys. Chem. Ref. Data 11 Suppl. 2), single values
H_AQ = {"HCl": -167.159, "CaCl2": -877.1}
H_H2O_L = -285.83  # kJ/mol, liquid water as chemicals 1.5.2 packages it
CAS = {"ALC": "107-05-1", "D23": "616-23-9", "D13": "96-23-1", "TCP": "96-18-4",
       "ECH": "106-89-8", "MCH": "96-24-2"}
MW = {"ALC": 76.523, "CL2": 70.90, "H2O": 18.015, "HCL": 36.458, "D23": 128.980, "D13": 128.980,
      "TCP": 147.423, "BCE": 239.945, "ECH": 92.522, "MCH": 110.537, "CAO": 56.077,
      "CAOH2": 74.092, "CACL2": 110.978}

# --- design choices (ASSUMED, DESIGN.md D-005 to D-008) -------------------------------------
CP_AQ = 4.15           # kJ/(kg K), liquors with 95 wt% or more water (the brine 3 wt% CaCl2)
CP_ORG = 2.0           # kJ/(kg K), organic liquids
STEAM_RATIO = 1.5      # kg water vapour per kg epichlorohydrin in the stripper's overhead (SRC-1's top distillate)
H_VAP_WATER = 2257.0   # kJ/kg at 373 K
T_AZEO = 361.15        # K, the overhead of C-201 and C-301 (the epichlorohydrin-water heterogeneous azeotrope), ASSUMED
REFLUX_C301 = 3.0      # kg reflux per kg distillate of the drying column, ASSUMED
REFLUX_FACTOR = 1.3    # R = 1.3 Rmin in C-302
P_C302 = 40.0          # kPa(a), the finishing column's top
P_C302_BOT = 45.0      # kPa(a), its bottom
PUMP_DP_KPA = 300.0
PUMP_EFFICIENCY = 0.5
AGITATORS_KW = 20.0    # the slaker, the lime milk tank and the reactor, ASSUMED
RHO_LIQ = 1000.0       # kg/m3 for the pump power (the milk of lime 1.1)
T_BOT_C302_GUESS = 421.0


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, streams


def kmol(stream):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * MW[c] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / MW[c] for c in x if x[c] > 0}


def val(stream, key):
    return stream["state"]["design"][key]["value"]


def hvap(name, t):
    """J/mol, Riedel at the normal boiling point, Watson to t."""
    n = CAS[name]
    return Watson(t, Riedel(Tb(n), Tc(n), Pc(n)), Tb(n), Tc(n))


def psat(name, t):
    """kPa, Clausius-Clapeyron anchored at the normal boiling point (constant heat of vaporization)."""
    n = CAS[name]
    dh = Riedel(Tb(n), Tc(n), Pc(n))
    return 101.325 * math.exp(-dh / R * (1.0 / t - 1.0 / Tb(n)))


def solve_t(func, target, lo, hi):
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if func(mid) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def cp_of(stream):
    return CP_AQ if kmol(stream).get("H2O", 0) * MW["H2O"] / val(stream, "flow") > 0.5 else CP_ORG


def main() -> None:
    flowsheet, streams = load()
    f = {sid: kmol(s) for sid, s in streams.items() if "composition" in s["state"]["design"]}
    m = {sid: val(s, "flow") for sid, s in streams.items() if "flow" in s["state"]["design"]}
    T = {sid: val(s, "temperature") for sid, s in streams.items() if "temperature" in s["state"]["design"]}
    out: dict[str, dict] = {}

    # formation enthalpies, kJ/mol (liquids at 298.15 K)
    hf = {n: Hfl(CAS[n]) / 1000.0 for n in ("D23", "D13", "TCP", "ECH", "MCH")}
    hf["ALC"] = -5.6 - hvap("ALC", T0) / 1000.0      # gas value NIST WebBook as chemicals packages it, less the heat of vaporization
    h_caoh2 = Hfs("1305-62-0") / 1000.0
    h_cao = Hfs("1305-78-8") / 1000.0
    dh = {
        "HYD23": hf["D23"] + H_AQ["HCl"] - (hf["ALC"] + H_H2O_L),
        "HYD13": hf["D13"] + H_AQ["HCl"] - (hf["ALC"] + H_H2O_L),
        "TCP": hf["TCP"] - hf["ALC"],
        "NEUT": 0.5 * H_AQ["CaCl2"] + H_H2O_L - (H_AQ["HCl"] + 0.5 * h_caoh2),
        "SAP13E": hf["ECH"] + 0.5 * H_AQ["CaCl2"] + H_H2O_L - (hf["D13"] + 0.5 * h_caoh2),
        "SAP23E": hf["ECH"] + 0.5 * H_AQ["CaCl2"] + H_H2O_L - (hf["D23"] + 0.5 * h_caoh2),
        "SAP13M": hf["MCH"] + 0.5 * H_AQ["CaCl2"] - (hf["D13"] + 0.5 * h_caoh2),
        "SAP23M": hf["MCH"] + 0.5 * H_AQ["CaCl2"] - (hf["D23"] + 0.5 * h_caoh2),
        "SLAKE": h_caoh2 - (h_cao + H_H2O_L),
    }
    dh["BCE"] = 2.0 * dh["HYD23"] + 0.0  # ASSUMED, no ether data
    print("heats of reaction (kJ/mol, negative exothermic): "
          + ", ".join(f"{k} {v:.1f}" for k, v in dh.items()))

    def kw(extent_kmol_h, dh_kj_mol):
        return extent_kmol_h * dh_kj_mol * 1000.0 / 3600.0   # kW released when negative dh

    # R-101: adiabatic, extents from S5's compositions
    f5 = f["S5"]
    q_r101 = -(kw(f5["D23"], dh["HYD23"]) + kw(f5["D13"], dh["HYD13"]) + kw(f5["TCP"], dh["TCP"])
               + kw(f5.get("BCE", 0.0), dh["BCE"]))
    t5 = T["S4"] + q_r101 * 3600.0 / (m["S4"] * CP_AQ)
    out["S5"] = {"temperature": round(t5, 2)}
    out["S6"] = {"temperature": round(t5, 2)}
    out["S7"] = {"temperature": round(t5, 2)}
    print(f"R-101: heat released {q_r101:.0f} kW, S5 {t5:.2f} K")

    # E-201: S7 to S8 against the brine S18 to S19
    q1 = m["S7"] * CP_AQ * (T["S8"] - t5) / 3600.0
    t19 = T["S18"] - q1 * 3600.0 / (m["S18"] * CP_AQ)
    out["Q1"] = {"duty": round(q1, 1)}
    out["S19"] = {"temperature": round(t19, 2)}
    print(f"E-201: Q1 {q1:.0f} kW, brine out {t19:.2f} K ({t19 - t5:.1f} K above the cold inlet)")

    # R-102 slaker, M-201 mixer, N-201 neutralisation, R-201, R-202
    q_slake = -kw(f["S9"]["CAO"], dh["SLAKE"])
    t12 = T["S11"] + q_slake * 3600.0 / (m["S11"] * CP_AQ)
    out["S12"] = {"temperature": round(t12, 2)}
    t13 = (m["S8"] * T["S8"] + m["S12"] * t12) / (m["S8"] + m["S12"])
    out["S13"] = {"temperature": round(t13, 2)}
    q_neut = -kw(f["S7"]["HCL"], dh["NEUT"])
    t14 = t13 + q_neut * 3600.0 / (m["S13"] * CP_AQ)
    out["S14"] = {"temperature": round(t14, 2)}
    f14, f15, f16 = f["S14"], f["S15"], f["S16"]
    d13_conv = f14.get("D13", 0.0) - f15.get("D13", 0.0)
    ech15 = f15.get("ECH", 0.0)
    mch15 = f15.get("MCH", 0.0)
    q_r201 = -(kw(ech15, dh["SAP13E"]) + kw(mch15, dh["SAP13M"]))
    t15 = t14 + q_r201 * 3600.0 / (m["S14"] * CP_AQ)
    out["S15"] = {"temperature": round(t15, 2)}
    ech16 = f16.get("ECH", 0.0) - ech15
    mch16 = f16.get("MCH", 0.0) - mch15
    q_r202 = -(kw(ech16, dh["SAP23E"]) + kw(mch16, dh["SAP23M"]))
    t16 = t15 + q_r202 * 3600.0 / (m["S15"] * CP_AQ)
    out["S16"] = {"temperature": round(t16, 2)}
    print(f"slaking {q_slake:.0f} kW -> S12 {t12:.1f} K; S13 {t13:.2f} K; neutralisation {q_neut:.0f} kW -> "
          f"S14 {t14:.2f} K; S15 {t15:.2f} K; S16 {t16:.2f} K (1,3-isomer converted {d13_conv:.3f} kmol/h)")

    # C-201: reboiler and condenser
    ech_top = m["S17"] * f["S17"]["ECH"] * MW["ECH"] / sum(f["S17"][c] * MW[c] for c in f["S17"])
    w_vap = STEAM_RATIO * ech_top
    latent = w_vap * H_VAP_WATER + ech_top / MW["ECH"] * hvap("ECH", T_AZEO)   # kJ/h (kmol/h times J/mol)
    q3 = (latent + m["S17"] * CP_ORG * (T_AZEO - T["S17"])) / 3600.0
    h_feed = m["S16"] * CP_AQ * (t16 - T0)
    h_bot = m["S18"] * CP_AQ * (T["S18"] - T0)
    h_dist = m["S17"] * CP_ORG * (T["S17"] - T0)
    q2 = q3 + (h_bot + h_dist - h_feed) / 3600.0
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q3"] = {"duty": round(q3, 1)}
    print(f"C-201: overhead water {w_vap:.0f} kg/h with {ech_top:.0f} kg/h epichlorohydrin, reboiler {q2:.0f} kW, condenser {q3:.0f} kW")

    # E-202 brine cooler
    q8 = m["S19"] * CP_AQ * (t19 - T["S20"]) / 3600.0
    out["Q8"] = {"duty": round(q8, 1)}

    # C-301: drying column
    d = m["S21"]
    latent = (1.0 + REFLUX_C301) * d * H_VAP_WATER
    q5 = (latent + d * 4.18 * (T_AZEO - T["S21"])) / 3600.0
    h_in = m["S17"] * CP_ORG * (T["S17"] - T0)
    h_bot = m["S22"] * CP_ORG * (T["S22"] - T0)
    h_top = d * 4.18 * (T["S21"] - T0)
    q4 = q5 + (h_bot + h_top - h_in) / 3600.0
    out["Q4"] = {"duty": round(q4, 1)}
    out["Q5"] = {"duty": round(q5, 1)}
    print(f"C-301: reboiler {q4:.0f} kW, condenser {q5:.0f} kW")

    # C-302: the reboiler Q6, the condenser Q7 and the heavy ends' temperature S24 are DWSIM's
    # (D-012, `cheme process simulate --fill`). Underwood for epichlorohydrin / trichloropropane
    # on Clausius-Clapeyron data is printed as a cross-check of them.
    t_top = solve_t(lambda t: psat("ECH", t), P_C302, 250.0, 450.0)
    f24 = f["S24"]
    org = {c: n for c, n in f24.items() if c in CAS}
    tot = sum(org.values())

    def bub(t):
        return sum(n / tot * psat(c, t) for c, n in org.items())

    t24 = solve_t(bub, P_C302_BOT, 300.0, 600.0)
    alpha = psat("ECH", t_top) / psat("TCP", t_top)
    nf22 = sum(f["S22"].values())
    xf = f["S22"]["ECH"] / nf22
    nd = sum(f["S26"].values())
    xd = f["S26"]["ECH"] / nd
    rmin = (xd / xf - alpha * (1 - xd) / (1 - xf)) / (alpha - 1)
    reflux = REFLUX_FACTOR * rmin
    # latent heat: kmol/h times J/mol is kJ/h
    latent = (reflux + 1.0) * nd * hvap("ECH", t_top)                 # kJ/h
    q7_est = latent / 3600.0
    q6_est = q7_est + (m["S26"] * CP_ORG * (t_top - T0) + m["S24"] * CP_ORG * (t24 - T0)
                       - m["S22"] * CP_ORG * (T["S22"] - T0)) / 3600.0
    print(f"C-302 cross-check (Underwood, alpha {alpha:.2f}, Rmin {reflux / REFLUX_FACTOR:.3f}, R {reflux:.3f}): "
          f"top {t_top:.1f} K, bottoms {t24:.1f} K, reboiler {q6_est:.0f} kW, condenser {q7_est:.0f} kW")

    # E-301: the distillate S26 (T from DWSIM, else the estimate) cooled to S23's temperature
    t26 = T.get("S26", t_top)
    q9 = m["S26"] * CP_ORG * (t26 - T["S23"]) / 3600.0
    out["Q9"] = {"duty": round(q9, 1)}
    print(f"E-301: distillate {t26:.1f} K to {T['S23']:.1f} K, {q9:.0f} kW")

    # pumps and agitators
    m3h = sum(m[s] for s in ("S1", "S3", "S7", "S10", "S12", "S18", "S22", "S23")) / RHO_LIQ
    p1 = m3h * PUMP_DP_KPA / 3600.0 / PUMP_EFFICIENCY + AGITATORS_KW
    out["P1"] = {"duty": round(p1, 1)}

    product = m["S23"]
    # Q6 and Q7 are the flowsheet's (DWSIM's) values, read for the totals only
    duty = {q["id"]: q["state"]["design"]["duty"]["value"] for q in flowsheet["streams"]
            if q.get("kind") == "energy" and "duty" in q.get("state", {}).get("design", {})}
    q6, q7 = duty.get("Q6", q6_est), duty.get("Q7", q7_est)
    shown = {**{k: v["duty"] for k, v in out.items() if "duty" in v}, "Q6": q6, "Q7": q7}
    for key in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "P1"):
        print(f"{key:3s} {shown[key]:9.1f} kW  {shown[key] / product:.4f} kWh/kg product")
    steam = out["Q2"]["duty"] + out["Q4"]["duty"] + q6
    cw = out["Q3"]["duty"] + out["Q5"]["duty"] + q7 + out["Q8"]["duty"] + out["Q9"]["duty"]
    print(f"steam {steam / product:.3f} kWh/kg, cooling water {cw / product:.3f} kWh/kg, power {p1 / product:.4f} kWh/kg")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
