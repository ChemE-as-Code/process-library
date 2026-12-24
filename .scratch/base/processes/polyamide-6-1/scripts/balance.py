"""What core cannot calculate in the polyamide 6 plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
two design specifications (caprolactam for the rate, demineralised water for the extraction
water ratio), the recycles (tear S19), the conversion step R101 (the VK tube's reaction zones),
the component separators and the condensate purge. It writes R101's conversion-step duty Q2 on
the liquid basis. This script reads the propagated streams and gives what core has no model for:

- the VK tube feed's temperature S4 and the evaporator feed's S19 (adiabatic mixing);
- the VK tube's top zone Q1 (the feed heated to 473 K, the surplus water and a little
  caprolactam boiled off) and its reflux condenser Q3;
- the strand casting and cutting water's cooling Q4: the melt from 533 K to 323 K chips, with
  the polymer's heat capacity of Gaur et al. (1983, eq. 9) and the heat of crystallisation at an
  ASSUMED crystallinity;
- the extraction water heater Q5 (the extractor's energy balance), the dryer's nitrogen heater
  Q6 and its condenser and cooling zone Q7, the evaporator's steam Q8 and condenser Q9;
- the drives P1 to P5 (ASSUMED specific powers);
- the number-average degree of polymerisation and molar mass counting every chain end
  (PA6U / (WEND + ACEND)), the melt's extractables and the product's residuals, as a check of
  the conversions and splits in flowsheet.yaml (printed, D-005).

Enthalpy basis: every component from 298.15 K as a liquid (water, acetic acid and the chain ends
on materials.yaml's constant heat capacities; caprolactam on thermo 0.6.1's liquid heat
capacity, ZABRANSKY_SPLINE_C, integrated; the polymer unit and the cyclic oligomers (two units)
on Gaur et al.'s eq. 9 for molten and amorphous nylon 6, integrated), plus the heat of
crystallisation of the solid chips and the heats of vaporization of what evaporates (water
IAPWS-95 via thermo's HEOS_FIT, caprolactam thermo's MORGAN_KOBAYASHI).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
POLY = ("PA6U", "WEND", "ACEND")

# design choices (DESIGN.md D-006 to D-008), ASSUMED unless a source is named
CP_A, CP_B = 0.1526, 223.95  # kJ/(kmol K): Cp = A T + B, molten and amorphous nylon 6, 313-600 K (Gaur et al. 1983, eq. 9)
H_FUS = 26000.0  # kJ/kmol of units, 100 % crystalline nylon 6 (Gaur et al. 1983, Table 15)
CRYST = 0.35  # crystallinity of the chips after casting, extraction and drying, ASSUMED
T_VAP = 373.15  # the VK tube's vapour leaves the reflux column as steam at atmospheric pressure
T_DRY = 393.15  # the dryer's nitrogen and the chips' highest temperature, ASSUMED
DRY_LOSS = 0.10  # dryer: nitrogen loop and casing losses on the heat to the chips, ASSUMED
EVAP_ECONOMY = 2.5  # kg of water evaporated per kg of steam in three effects, ASSUMED
T_CONC = 393.15  # the concentrate leaves the first effect (S3)
KWH_T = {"P1": 15.0, "P2": 20.0, "P3": 5.0, "P4": 50.0, "P5": 8.0}  # kWh per t of chips, ASSUMED (D-008)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CL = None


def cl_chem():
    global _CL
    if _CL is None:
        from thermo import Chemical

        _CL = Chemical("105-60-2")
    return _CL


def h_cl(t: float) -> float:
    """kJ/kmol, liquid caprolactam from 298.15 K (thermo 0.6.1, integrated; below its 342 K
    melting point the subcooled liquid, as core's basis)."""
    return cl_chem().HeatCapacityLiquid.T_dependent_property_integral(T0, t)


def hvap_cl(t: float) -> float:
    return cl_chem().EnthalpyVaporization(t)


_W = None


def hvap_w(t: float) -> float:
    global _W
    if _W is None:
        from thermo import Chemical

        _W = Chemical("7732-18-5")
    return _W.EnthalpyVaporization(t)


def h_unit(t: float) -> float:
    """kJ/kmol of nylon 6 units from 298.15 K on Gaur et al.'s eq. 9 (amorphous and melt)."""
    return CP_A / 2 * (t * t - T0 * T0) + CP_B * (t - T0)


def h(n: dict[str, float], t: float, comps: dict, crystalline: bool = False) -> float:
    """kW: sensible enthalpy of a liquid (or chip) stream from 298.15 K; crystalline: the
    polymer's crystalline fraction carries its heat of fusion as a negative term."""
    total = 0.0
    for c, v in n.items():
        if c == "CL":
            total += v * h_cl(t)
        elif c == "PA6U":
            total += v * (h_unit(t) - (CRYST * H_FUS if crystalline else 0.0))
        elif c == "CYD":
            total += v * 2 * h_unit(t)
        elif c == "N2":
            total += v * comps[c]["liquid_heat_capacity"] * (t - T0)
        else:
            total += v * comps[c]["liquid_heat_capacity"] * (t - T0)
    return total / 3600.0


def solve_t(f, lo: float, hi: float) -> float:
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def mix_t(parts: list[tuple[dict, float]], comps: dict) -> float:
    h_in = sum(h(n, t, comps) for n, t in parts)
    tot: dict[str, float] = {}
    for n, _ in parts:
        for c, v in n.items():
            tot[c] = tot.get(c, 0.0) + v
    return solve_t(lambda t: h(tot, t, comps) - h_in, 280.0, 500.0)


def dp_mn(n: dict[str, float], comps: dict) -> tuple[float, float, float]:
    chains = n.get("WEND", 0.0) + n.get("ACEND", 0.0)
    mass = sum(n.get(c, 0.0) * comps[c]["molar_mass"] for c in POLY)
    return n["PA6U"] / chains, mass / chains, n.get("ACEND", 0.0) / chains


def main() -> None:
    fs, comps = load()
    st = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {k: kmol(s, comps) for k, s in st.items() if "flow" in s["state"]["design"]}
    mass = {k: s["state"]["design"]["flow"]["value"] for k, s in st.items() if "flow" in s["state"]["design"]}
    temp = {k: s["state"]["design"]["temperature"]["value"] for k, s in st.items()
            if "temperature" in s["state"]["design"]}
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"]
            if s.get("kind") == "energy" and "state" in s and "duty" in s["state"]["design"]}
    out: dict[str, dict] = {}
    product = mass["S16"] / 1000.0  # t/h

    # --- S4: the VK tube feed, fresh caprolactam, acid and hot concentrate mixed adiabatically
    t4 = mix_t([(n["S1"], temp["S1"]), (n["S2"], temp["S2"]), (n["S3"], temp["S3"])], comps)
    out["S4"] = {"temperature": round(t4, 2)}

    # --- V101: the top zone heats the feed to S6's 473 K and boils off the vapour (water and
    # caprolactam as vapour at 373 K, the reflux column's top); E-101 condenses it to S5
    vap = n["S5"]
    h_vap = (h(vap, T_VAP, comps) + vap.get("H2O", 0.0) * hvap_w(T_VAP) / 3600.0
             + vap.get("CL", 0.0) * hvap_cl(T_VAP) / 3600.0)
    q1 = h(n["S6"], temp["S6"], comps) + h_vap - h(n["S4"], t4, comps)
    out["Q1"] = {"duty": round(q1, 1)}
    q3 = h_vap - h(vap, temp["S5"], comps)
    out["Q3"] = {"duty": round(q3, 1)}

    # --- X201: the melt cast, cooled in the water bath and cut; the chips crystallise
    q4 = h(n["S7"], temp["S7"], comps) - h(n["S9"], temp["S9"], comps, crystalline=True) \
        - h(n["S8"], temp["S8"], comps)
    out["Q4"] = {"duty": round(q4, 1)}

    # --- C301 with its water heater E-301: the extraction's energy balance (heat losses not counted)
    q5 = (h(n["S13"], temp["S13"], comps, crystalline=True) + h(n["S14"], temp["S14"], comps)
          - h(n["S9"], temp["S9"], comps, crystalline=True) - h(n["S10"], temp["S10"], comps)
          - h(n["S11"], temp["S11"], comps))
    out["Q5"] = {"duty": round(q5, 1)}
    t12_check = mix_t([(n["S10"], temp["S10"]), (n["S11"], temp["S11"])], comps)

    # --- D401: hot nitrogen loop at 393 K: the chips heated and the water evaporated (at the
    # chips' mean temperature), with the loop's losses; the condenser and cooling zone on cooling water
    w_evap = n["S13"].get("H2O", 0.0) - n["S16"].get("H2O", 0.0)
    t_ev = 0.5 * (temp["S13"] + T_DRY)
    chips_hot = dict(n["S16"])
    q_chips = h(chips_hot, T_DRY, comps, crystalline=True) - h(n["S16"], temp["S13"], comps, crystalline=True)
    q_ev = w_evap * (comps["H2O"]["liquid_heat_capacity"] * (t_ev - temp["S13"]) + hvap_w(t_ev)) / 3600.0
    q_n2 = h(n["S15"], T_DRY, comps) - h(n["S15"], temp["S15"], comps)
    q6 = (q_chips + q_ev + q_n2) * (1.0 + DRY_LOSS)
    out["Q6"] = {"duty": round(q6, 1)}
    q_cool = h(chips_hot, T_DRY, comps, crystalline=True) - h(n["S16"], temp["S16"], comps, crystalline=True)
    q_cond = w_evap * (hvap_w(t_ev) + comps["H2O"]["liquid_heat_capacity"] * (t_ev - temp["S17"])) / 3600.0
    q_n2out = h(n["S18"], T_DRY, comps) - h(n["S18"], temp["S18"], comps)
    q7 = q_cool + q_cond + q_n2out  # the loop's losses go to the surroundings, not to the cooling water
    out["Q7"] = {"duty": round(q7, 1)}

    # --- S19: the evaporator feed mixed adiabatically
    t19 = mix_t([(n["S14"], temp["S14"]), (n["S5"], temp["S5"]), (n["S17"], temp["S17"])], comps)
    out["S19"] = {"temperature": round(t19, 2)}

    # --- E501: three effects; the steam from the water evaporated over an ASSUMED economy, the
    # condensers' cooling water from the energy balance
    w_ev = n["S19"].get("H2O", 0.0) - n["S3"].get("H2O", 0.0)
    cl_ev = n["S20"].get("CL", 0.0)
    q8 = (w_ev * hvap_w(T_VAP) + cl_ev * hvap_cl(T_VAP)) / 3600.0 / EVAP_ECONOMY
    out["Q8"] = {"duty": round(q8, 1)}
    q9 = q8 + h(n["S19"], t19, comps) - h(n["S3"], temp["S3"], comps) - h(n["S20"], temp["S20"], comps)
    out["Q9"] = {"duty": round(q9, 1)}

    # --- drives
    for k, v in KWH_T.items():
        out[k] = {"duty": round(v * product, 1)}

    for k, v in out.items():
        print(k, v)
    # checks printed (not written)
    dp7, mn7, acid = dp_mn(n["S7"], comps)
    m7 = {c: v * comps[c]["molar_mass"] for c, v in n["S7"].items()}
    m16 = {c: v * comps[c]["molar_mass"] for c, v in n["S16"].items()}
    M7, M16 = sum(m7.values()), sum(m16.values())
    print("melt S7: DP (units / every chain) %.1f, Mn %.0f g/mol, acid-capped chains %.3f; caprolactam %.4f, "
          "oligomers %.4f, water %.4f wt" % (dp7, mn7, acid, m7.get("CL", 0) / M7, m7.get("CYD", 0) / M7, m7.get("H2O", 0) / M7))
    ends = (n["S16"].get("WEND", 0) + n["S16"].get("ACEND", 0)) / (M16 / 1000.0)
    amine = n["S16"].get("WEND", 0) / (M16 / 1000.0)
    print("chips S16: caprolactam %.4f, oligomers %.4f, water %.5f wt; amine ends %.1f mmol/kg, carboxyl ends %.1f mmol/kg"
          % (m16.get("CL", 0) / M16, m16.get("CYD", 0) / M16, m16.get("H2O", 0) / M16, amine * 1000, ends * 1000))
    print("extraction water heater alone (S10, S11 to 373 K): %.1f kW; S10+S11 adiabatic mix %.2f K"
          % (h(n["S12"], temp["S12"], comps) - h(n["S10"], temp["S10"], comps) - h(n["S11"], temp["S11"], comps), t12_check))
    elec = sum(out[k]["duty"] for k in KWH_T)
    htm = out["Q1"]["duty"] + duty.get("Q2", 0.0)
    steam = out["Q5"]["duty"] + out["Q6"]["duty"] + out["Q8"]["duty"]
    cw = out["Q3"]["duty"] + out["Q4"]["duty"] + out["Q7"]["duty"] + out["Q9"]["duty"]
    print("per t of chips: electricity %.1f kWh, heat-transfer oil %.1f kWh (top zone %.1f, reaction zones %.1f), "
          "LP steam %.1f kWh (extraction %.1f, dryer %.1f, evaporator %.1f), cooling water %.1f kWh; "
          "heat + power %.2f GJ/t; water evaporated in E501 %.3f t/t"
          % (elec / product, htm / product, out["Q1"]["duty"] / product, duty.get("Q2", 0.0) / product,
             steam / product, out["Q5"]["duty"] / product, out["Q6"]["duty"] / product, out["Q8"]["duty"] / product,
             cw / product, (elec + htm + steam) * 3.6 / 1000.0 / product, w_ev * 18.015 / 1000.0 / product))

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
