"""Kiln energy balance of lime-1 (quicklime in a parallel flow regenerative kiln), concept stage.

Run with `cheme run scripts/balance.py` from the process folder (`--write` also rewrites
process/furnaces.yaml). It gives the values process/flowsheet.yaml cites from it (DESIGN.md
D-007, D-010):

- S2, the natural gas: the fuel that closes the kiln's energy balance. The balance is core's
  furnace model (chemeascode.domains.process.furnace, `cheme process furnace`): condensed-phase
  NASA Glenn data in Cantera for calcite, lime and the inert oxides, ideal gases for the off-gas,
  the degree of calcination and the temperatures given, the fuel solved. This script only feeds
  it: the propagated limestone S1, the air ratio of the flowsheet's `air` specification and the
  ASSUMED temperatures and losses below, and writes the result to process/furnaces.yaml so that
  `cheme process furnace` reproduces it;
- Q1, the shell loss: an ASSUMED share of the fuel heat;
- P1 and P2, the electricity: specific values per t of lime (D-010).

Workaround (DESIGN.md L-1): core's furnace model takes CaCO3 as the only carbonate (MgO, SiO2,
Al2O3, Fe2O3 are inert). The stone's MgCO3 is therefore entered as its MgO, the furnace feed is
the stone less the MgCO3's CO2, and the heat to decompose the MgCO3 at 298.15 K (from the
formation enthalpies of the `chemicals` package) plus the sensible heat of its CO2 up to the
off-gas temperature (NASA data, through core) are added to the furnace's `losses.heat` with the
shell loss. The fuel is iterated until the shell loss is its share of the fuel heat.

The flowsheet's mass balance (stone, conversions, splits) is core's (`cheme process propagate`);
the fuel does not change the stone flow, which the product specification sets on the solids.
"""

import json
import os
import sys
from pathlib import Path

import yaml
from chemeascode.domains.process import furnace as fm

ROOT = Path(__file__).resolve().parents[1]
FLOWSHEET = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
MATERIALS = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
MW = {c["id"]: c["molar_mass"] for c in MATERIALS["components"]}
REACTIONS = yaml.safe_load((ROOT / "process" / "reactions.yaml").read_text(encoding="utf-8"))
CASE = "design"

# ---- design inputs (DESIGN.md D-007, D-010) ---------------------------------------------------
T_AMB = 298.15  # K, stone, gas and air; the furnace model's data start here
T_LIME = 353.15  # K, lime drawn below 100 C (CLM BREF 2.2.6.2), ASSUMED 80 C
T_EXHAUST = 373.15  # K, exhaust off the preheating zone, ASSUMED about 100 C (US 6 453 831 B1)
T_CALCINING = 1173.15  # K, equilibrium check: the low end of the PFRK's 900-1100 C (BREF p. 205)
SHELL_LOSS = 0.05  # of the fuel heat (LHV), ASSUMED, no open figure read
KILN_KWH_PER_T = 30.0  # per t of the kiln's lime, midpoint of 20-40 (BREF Table 2.23)
CRUSH_KWH_PER_T = 3.0  # per t of run-of-kiln lime, ASSUMED (below 4-10 for coarse grinding)
# MgCO3 -> MgO + CO2 at 298.15 K from the `chemicals` 1.5.2 formation enthalpies (kJ/mol):
# MgCO3(s) -1095.8 and MgO(s) -601.6 (CRC), CO2(g) -393.474 (ATcT): +100.726 kJ/mol
DH_MGCO3 = (-601.6 - 393.474 + 1095.8) * 1000.0  # kJ/kmol


def state(stream: str) -> dict:
    for s in FLOWSHEET["streams"]:
        if s["id"] == stream:
            return s["state"][CASE]
    raise KeyError(stream)


def flow(stream: str) -> float:
    return float(state(stream)["flow"]["value"])


def mass_fractions(stream: str) -> dict[str, float]:
    comp = state(stream)["composition"]
    values = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mass_fraction":
        return values
    total = sum(x * MW[k] for k, x in values.items())
    return {k: x * MW[k] / total for k, x in values.items()}


def air_ratio() -> float:
    """Air ratio of the flowsheet's `air` specification: O2 per CH4 (mole) over 2."""
    spec = next(s for s in FLOWSHEET["specs"] if s["id"] == "air")
    return float(spec["target"]["value"]) / 2.0


def conversion() -> float:
    return float(next(r for r in REACTIONS["reactions"] if r["id"] == "CAL")["conversion"]["value"])


def furnace_doc(stone_kg_h: float, w: dict[str, float], losses_kw: float, parts: str) -> dict:
    """The furnaces.yaml content for the stone S1 (MgCO3 entered as its MgO, L-1)."""
    mg = w.get("MGCO3", 0.0)
    co2_mg = mg * MW["CO2P"] / MW["MGCO3"]  # kg CO2 per kg stone
    keep = 1.0 - co2_mg
    fr = {
        "CaCO3": w["CACO3"] / keep,
        "MgO": mg * MW["MGO"] / MW["MGCO3"] / keep,
        "SiO2": w["SIO2"] / keep,
        "Al2O3": w["AL2O3"] / keep,
        "Fe2O3": w["FE2O3"] / keep,
        "H2O": w["H2O"] / keep,
    }
    fr = {k: round(v, 7) for k, v in fr.items()}
    fr["CaCO3"] = round(1.0 - sum(v for k, v in fr.items() if k != "CaCO3"), 7)
    return {
        "id": "KILN",
        "name": "Parallel flow regenerative kiln, natural gas (both shafts, averaged over the cycle)",
        "block": "KLN",
        "kiln_type": "parallel-flow-regenerative",
        "reaction": "calcination-caco3",
        "method": "energy-balance",
        "feed": {
            "mass_flow": {"value": round(stone_kg_h * keep, 2), "unit": "kg/h", "provenance": "assumed",
                          "source": "scripts/balance.py: flowsheet stream S1 less the CO2 of its MgCO3 (L-1)"},
            "temperature": {"value": T_AMB, "unit": "K", "provenance": "assumed", "source": "stream S1 (D-007)"},
            "composition": {"fractions": fr, "provenance": "assumed",
                            "source": "scripts/balance.py: stream S1 (D-004) with its MgCO3 as MgO, renormalised (L-1)"},
        },
        "conversion": {"value": conversion(), "unit": "1", "provenance": "assumed",
                       "source": "process/reactions.yaml CAL (D-006)"},
        "product_temperature": {"value": T_LIME, "unit": "K", "provenance": "assumed", "source": "stream S5 (D-007)"},
        "off_gas_temperature": {"value": T_EXHAUST, "unit": "K", "provenance": "assumed", "source": "stream S6 (D-007)"},
        "calcining_temperature": {"value": T_CALCINING, "unit": "K", "provenance": "assumed",
                                  "source": "D-007: the low end of the PFRK's 900 to 1100 C (CLM BREF p. 205), the top of the calcite data"},
        "fuel": {"gas": {"fractions": {"CH4": 1.0}, "provenance": "assumed", "source": "stream S2: natural gas as methane (D-007)"},
                 "temperature": {"value": T_AMB, "unit": "K", "provenance": "assumed", "source": "stream S2"}},
        "air": {"excess": {"value": air_ratio(), "unit": "1", "provenance": "assumed",
                           "source": "flowsheet specification air (D-007)"},
                "temperature": {"value": T_AMB, "unit": "K", "provenance": "assumed", "source": "stream S3"}},
        "losses": {"heat": {"value": round(losses_kw, 1), "unit": "kW", "provenance": "assumed",
                            "source": f"scripts/balance.py: {parts}"}},
    }


def evaluate(doc: dict):
    model = fm.FurnacesFile.model_validate({"schema": fm.SCHEMA, "furnaces": [doc]})
    return fm.evaluate(model.furnaces[0])


def solve() -> dict:
    stone = flow("S1")
    w = mass_fractions("S1")
    mg_kmol = stone * w.get("MGCO3", 0.0) / MW["MGCO3"]
    data = fm._Data()
    q_mg = mg_kmol * (DH_MGCO3 + data.sensible("CO2", T_EXHAUST)) / 3600.0  # kW
    shell = 0.0
    for _ in range(50):
        parts = (f"{shell:.1f} kW shell loss ({SHELL_LOSS:.0%} of the fuel heat, ASSUMED, D-007) plus "
                 f"{q_mg:.1f} kW to decompose the stone's MgCO3 and heat its CO2 to the off-gas "
                 f"temperature (not in the furnace model, L-1)")
        doc = furnace_doc(stone, w, shell + q_mg, parts)
        res = evaluate(doc)
        errors = [f for f in res.findings if f.level == "error"]
        if errors:
            sys.exit("furnace refused: " + "; ".join(f.message for f in errors))
        new = SHELL_LOSS * res.heat_input_kW
        if abs(new - shell) < 1e-3:
            break
        shell = new
    doc = furnace_doc(stone, w, shell + q_mg, parts)
    res = evaluate(doc)
    return {"doc": doc, "res": res, "shell": shell, "q_mg": q_mg, "stone": stone, "w": w}


def yaml_text(doc: dict) -> str:
    head = (
        "# Energy basis of the kiln: `cheme process furnace` (core's furnace model, extra cantera).\n"
        "# Schema: `cheme schema furnaces`. WRITTEN by `cheme run scripts/balance.py --write` from the\n"
        "# propagated limestone S1 and the flowsheet's air ratio; do not edit by hand (DESIGN.md D-007).\n"
        "# The fuel is solved here (no mass_flow given) and copied into stream S2 by the script's\n"
        "# balance output. The stone's MgCO3 is entered as its MgO and its decomposition heat is in\n"
        "# losses.heat, because the model takes CaCO3 as the only carbonate (DESIGN.md L-1).\n"
    )
    body = yaml.safe_dump({"schema": fm.SCHEMA, "furnaces": [doc]}, sort_keys=False, width=100,
                          allow_unicode=True)
    return head + body


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON
    (the process library's balance-output contract, its docs/adr/0027)."""
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def main() -> None:
    out = solve()
    res = out["res"]
    fuel = res.fuel_kg_h
    kiln_lime = res.product_total_kg_h  # the kiln's solids (the stone's MgO included)
    rok = flow("S5")
    product = flow("S9")
    p1 = KILN_KWH_PER_T * kiln_lime / 1000.0
    p2 = CRUSH_KWH_PER_T * rok / 1000.0
    if "--write" in sys.argv:
        (ROOT / "process" / "furnaces.yaml").write_text(yaml_text(out["doc"]), encoding="utf-8")
        print("process/furnaces.yaml written")
    co2 = res.co2_kg_h
    co2_mg = out["stone"] * out["w"].get("MGCO3", 0.0) * MW["CO2P"] / MW["MGCO3"]
    print(f"stone S1 {out['stone']:.1f} kg/h; kiln lime {kiln_lime:.1f} kg/h; product S9 {product:.1f} kg/h")
    print(f"fuel S2 {fuel:.2f} kg/h, heat input {res.heat_input_kW:.1f} kW (LHV {res.fuel_lhv_kJ_kg:.0f} kJ/kg)")
    print(f"air (furnace, with its CO2) {res.air_kg_h:.1f} kg/h")
    print(f"shell loss Q1 {out['shell']:.1f} kW; MgCO3 heat {out['q_mg']:.1f} kW; residual {res.residual_kW:.3g} kW")
    for t in res.terms:
        print(f"  {t.side:3s} {t.kW:10.1f} kW  {t.name}")
    print(f"heat use {res.heat_input_kW * 3.6 / kiln_lime:.3f} GJ/t kiln lime, "
          f"{res.heat_input_kW * 3.6 / product:.3f} GJ/t product (BREF PFRK 3.2-4.2)")
    print(f"residual CO2 {res.residual_co2_mass_percent:.2f} wt% (furnace product, MgO in)")
    print(f"CO2 calcination {co2.get('calcination', 0):.1f} + MgCO3 {co2_mg:.1f} kg/h, fuel {co2.get('fuel', 0):.1f} kg/h")
    print(f"per t product: process CO2 {(co2.get('calcination', 0) + co2_mg) / product:.4f} t, "
          f"fuel CO2 {co2.get('fuel', 0) / product:.4f} t, stone {out['stone'] / product:.4f} t, "
          f"fuel {fuel / product * 1000:.2f} kg")
    print(f"P1 {p1:.1f} kW, P2 {p2:.1f} kW; per t product {(p1 + p2) / product * 1000:.2f} kWh")
    write_balance_output({CASE: {
        "S2": {"flow": round(fuel, 2)},
        "P1": {"duty": round(p1, 1)},
        "P2": {"duty": round(p2, 1)},
        "Q1": {"duty": round(out["shell"], 1)},
    }})


if __name__ == "__main__":
    main()
