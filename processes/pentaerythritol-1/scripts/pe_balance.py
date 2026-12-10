"""What core cannot calculate in the pentaerythritol plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
four design specifications (acetaldehyde for the rate, the formalin for 6 mol formaldehyde per
mol acetaldehyde, the dilution water for 15 wt% formaldehyde, the dissolving water for 45 wt%
dry matter), the three recycles (tears S12, S24, S30), the conversion steps R101 and N101 and the
component separators. It also writes R101's duty Q1 (core's conversion-step duty, ADR 0059),
once the reactor feed's temperature is known. This script reads the propagated streams and
gives what core has no model for:

- the temperatures of the adiabatic mixers M101 (S6), M301 (S14), M402 (S20) and of the
  neutraliser N101 (S9);
- the dealdehyding column's reboiler (Q2), the overhead's heat to the evaporator's first effect
  (Q3) and to cooling water (Q4), the evaporator's last-effect condenser (Q5);
- the crystallisers' cooling (Q6, Q8), the dissolver heater (Q7), the formate
  evaporator-crystalliser (Q10) and its condenser (Q11), the dryers (Q9, Q12);
- the drives (P1, P2), ASSUMED allowances.

Enthalpy basis, as core's conversion-step duty on the condensed basis (ADR 0059): every
component as a liquid from 298.15 K at materials.yaml's constant liquid_heat_capacity, a vapour
stream with its components' heat_of_vaporization on top. Heats of solution, dilution and
crystallisation are left out (DESIGN.md L-2). The reaction heat is the reactions.yaml heats of
reaction times the extents of the propagated R101 outlet (cross-check of core's Q1).

Run: cheme run scripts/pe_balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15

# design choices (DESIGN.md D-008), ASSUMED unless a source is named
E301_ECONOMY = 1.8  # kg water evaporated per kg of heating vapour, two effects (0.9 per effect)
DRYER_EFFICIENCY = 0.65  # heat to the evaporation and the solids over the steam's heat
P1_KW = 150.0  # reactor agitators, feed, recycle and column pumps
C201_TOP_K = 400.15  # C-201 overhead at 250 kPa(a): water's saturation 400.6 K (thermo 0.6.1, IAPWS)
E301_FIRST_EFFECT_K = 381.15  # the first effect's boiling liquor (S16): 373 K plus an ASSUMED 8 K boiling-point rise
MIN_DRIVING_FORCE_K = 10.0  # least temperature difference across E-301's calandria (ASSUMED)
P2_KW = 450.0  # evaporator and crystalliser pumps and agitators, three centrifuges, vacuum, dryer fans, conveying


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    rxn = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in mat["components"]}
    streams = {s["id"]: s for s in fs["streams"]}
    return fs, comps, streams, {r["id"]: r for r in rxn["reactions"]}


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a stream (flow in kg/h, composition by mass or mole)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mass_fraction":
        return {c: flow * w / comps[c]["molar_mass"] for c, w in x.items()}
    mw = sum(v * comps[c]["molar_mass"] for c, v in x.items())
    return {c: flow / mw * v for c, v in x.items()}


def temp(stream: dict) -> float:
    return stream["state"]["design"]["temperature"]["value"]


def h_liq(n: dict, comps: dict, t: float) -> float:
    """kW, liquid basis from 298.15 K."""
    return sum(f * comps[c]["liquid_heat_capacity"] for c, f in n.items()) * (t - T0) / 3600.0


def h_vap(n: dict, comps: dict, t: float) -> float:
    """kW, a vapour: the liquid basis plus the heat of vaporization."""
    return h_liq(n, comps, t) + sum(f * comps[c]["heat_of_vaporization"] for c, f in n.items()) / 3600.0


def mix_temperature(inlets: list[tuple[dict, float]], outlet: dict, comps: dict, q_kw: float = 0.0) -> float:
    """Adiabatic outlet temperature (constant liquid heat capacities), plus q_kw released."""
    h_in = sum(h_liq(n, comps, t) for n, t in inlets) + q_kw
    cp = sum(f * comps[c]["liquid_heat_capacity"] for c, f in outlet.items()) / 3600.0
    return T0 + h_in / cp


def main() -> None:
    fs, comps, S, rx = load()
    n = {k: kmol(s, comps) for k, s in S.items() if s.get("kind", "material") == "material"}
    out: dict[str, dict] = {}

    # --- adiabatic mixers and the neutraliser --------------------------------------------
    t6 = mix_temperature([(n[k], temp(S[k])) for k in ("S1", "S2", "S3", "S4", "S12")], n["S6"], comps)
    out["S6"] = {"temperature": round(t6, 2)}
    neut = n["S7"].get("NAOH", 0.0)  # kmol/h of hydroxide the formic acid converts
    q_neut = neut * -rx["NEUT"]["heat_of_reaction"]["value"] / 3600.0
    t9 = mix_temperature([(n["S7"], temp(S["S7"])), (n["S8"], temp(S["S8"]))], n["S9"], comps, q_neut)
    out["S9"] = {"temperature": round(t9, 2)}
    t14 = mix_temperature([(n[k], temp(S[k])) for k in ("S11", "S24", "S30")], n["S14"], comps)
    out["S14"] = {"temperature": round(t14, 2)}
    t20 = mix_temperature([(n[k], temp(S[k])) for k in ("S17", "S19")], n["S20"], comps)
    out["S20"] = {"temperature": round(t20, 2)}

    # --- R101 reaction heat (cross-check of core's Q1) ------------------------------------
    xi = {
        "PE_FORM": n["S7"].get("PE", 0.0) - n["S6"].get("PE", 0.0),
        "DPE_FORM": n["S7"].get("DPE", 0.0) - n["S6"].get("DPE", 0.0),
        "PEF_FORM": n["S7"].get("PEF", 0.0) - n["S6"].get("PEF", 0.0),
        "CANNIZZARO": n["S7"].get("MEOH", 0.0) - n["S6"].get("MEOH", 0.0),
    }
    q_rxn = sum(x * -rx[r]["heat_of_reaction"]["value"] for r, x in xi.items()) / 3600.0
    q1 = h_liq(n["S6"], comps, t6) + q_rxn - h_liq(n["S7"], comps, temp(S["S7"])) + P1_KW  # agitator work to heat, as core counts it

    # --- FRC: dealdehyding column (250 kPa(a)) and methanol column ------------------------
    # The overhead leaves C-201 as vapour at C201_TOP_K and gives Q3 to E-301's first effect in
    # the calandria; S10 is what is left (condensate and rest vapour), which C-202 takes at
    # atmospheric pressure: Q4 is C-202's condensers and coolers.
    h9 = h_liq(n["S9"], comps, t9)
    h10 = h_vap(n["S10"], comps, C201_TOP_K)  # the overhead as it leaves C-201
    q2 = h10 + h_liq(n["S11"], comps, temp(S["S11"])) - h9
    out["Q2"] = {"duty": round(q2, 1)}
    # E301: heat to evaporate its water and heat its feed, over the steam economy of two effects
    vap15 = n["S15"]
    q_evap = sum(f * comps[c]["heat_of_vaporization"] for c, f in vap15.items()) / 3600.0
    h14 = h_liq(n["S14"], comps, t14)
    h16 = h_liq(n["S16"], comps, temp(S["S16"]))
    q3 = q_evap / E301_ECONOMY + max(0.0, h16 - h14)
    out["Q3"] = {"duty": round(q3, 1)}
    latent10 = sum(f * comps[c]["heat_of_vaporization"] for c, f in n["S10"].items()) / 3600.0
    assert q3 < latent10, "E-301 needs more heat than the C-201 overhead's condensation gives"
    dt_e301 = C201_TOP_K - E301_FIRST_EFFECT_K
    assert dt_e301 >= MIN_DRIVING_FORCE_K, "no driving force across E-301's calandria"
    assert abs(temp(S["S16"]) - E301_FIRST_EFFECT_K) < 0.01
    q4 = h10 - h_liq(n["S12"], comps, temp(S["S12"])) - h_liq(n["S13"], comps, temp(S["S13"])) - q3
    out["Q4"] = {"duty": round(q4, 1)}
    q5 = q3 + h14 - h_liq(n["S15"], comps, temp(S["S15"])) - h16
    out["Q5"] = {"duty": round(q5, 1)}

    # --- CRY ----------------------------------------------------------------------------------
    q6 = h16 - h_liq(n["S17"], comps, temp(S["S17"])) - h_liq(n["S18"], comps, temp(S["S18"]))
    out["Q6"] = {"duty": round(q6, 1)}
    q7 = h_liq(n["S21"], comps, temp(S["S21"])) - h_liq(n["S20"], comps, t20)
    out["Q7"] = {"duty": round(q7, 1)}
    q8 = h_liq(n["S22"], comps, temp(S["S22"])) - h_liq(n["S23"], comps, temp(S["S23"])) - h_liq(n["S24"], comps, temp(S["S24"]))
    out["Q8"] = {"duty": round(q8, 1)}
    q9 = (h_vap(n["S26"], comps, temp(S["S26"])) + h_liq(n["S25"], comps, temp(S["S25"]))
          - h_liq(n["S23"], comps, temp(S["S23"]))) / DRYER_EFFICIENCY
    out["Q9"] = {"duty": round(q9, 1)}

    # --- SFR ----------------------------------------------------------------------------------
    t_e501 = temp(S["S28"])
    h18 = h_liq(n["S18"], comps, temp(S["S18"]))
    h27_hot = h_vap(n["S27"], comps, t_e501)
    q10 = h27_hot + h_liq(n["S28"], comps, t_e501) + h_liq(n["S29"], comps, temp(S["S29"])) - h18
    out["Q10"] = {"duty": round(q10, 1)}
    q11 = h27_hot - h_liq(n["S27"], comps, temp(S["S27"]))
    out["Q11"] = {"duty": round(q11, 1)}
    q12 = (h_vap(n["S33"], comps, temp(S["S33"])) + h_liq(n["S32"], comps, temp(S["S32"]))
           - h_liq(n["S28"], comps, t_e501)) / DRYER_EFFICIENCY
    out["Q12"] = {"duty": round(q12, 1)}

    out["P1"] = {"duty": P1_KW}
    out["P2"] = {"duty": P2_KW}

    # --- thermal screening of R101 (D-009): what core's reactor-hazards cannot do here --------
    # Adiabatic temperature rise of the whole reactor feed if all its acetaldehyde reacted at
    # the design selectivities without cooling (accumulation 1: a cascade whose cooling and
    # stirring fail with the full feed in it), and the MTSR from the feed temperature and from
    # the outlet temperature (the conservative bound).
    cp6 = sum(f * comps[c]["liquid_heat_capacity"] for c, f in n["S6"].items()) / 3600.0  # kW/K
    dt_ad = q_rxn / cp6
    print(f"R101 screening: dT_ad {dt_ad:.1f} K; MTSR {t6 + dt_ad:.1f} K from the feed at {t6:.1f} K, "
          f"{temp(S['S7']) + dt_ad:.1f} K from the outlet temperature; MTT 334.88 K (hazard.mtt: acetaldehyde's "
          f"saturation at the relief set pressure 400 kPa(a)); FAILS: MTSR above MTT on either basis")

    # --- report -------------------------------------------------------------------------------
    prod = S["S25"]["state"]["design"]["flow"]["value"]
    steam = q2 + q7 + q9 + q10 + q12
    cw = q1 + q4 + q5 + q6 + q8 + q11
    print(f"S6 {t6:.2f} K, S9 {t9:.2f} K (neutralisation {q_neut:.1f} kW), S14 {t14:.2f} K, S20 {t20:.2f} K")
    print(f"R101: reaction heat {q_rxn:.1f} kW, Q1 (cross-check of core) {q1:.1f} kW")
    print(f"E-301 first effect: {dt_e301:.1f} K across the calandria, Q3 {q3:.1f} kW of the overhead's "
          f"{latent10:.1f} kW latent heat ({q3 / latent10:.0%} condensed there)")
    for k in ("Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10", "Q11", "Q12", "P1", "P2"):
        print(f"{k:4s} {out[k]['duty']:10.1f} kW")
    print(f"product {prod:.1f} kg/h; LP steam {steam:.0f} kW = {steam * 3.6 / prod:.2f} GJ/t "
          f"(about {steam * 3.6 / prod / 2.1:.1f} t of steam per t at 2.1 GJ/t condensing heat); "
          f"cooling water {cw:.0f} kW; power {(P1_KW + P2_KW) / prod * 1000:.0f} kWh/t")
    write_balance_output({"design": out})


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    import json
    import os

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
