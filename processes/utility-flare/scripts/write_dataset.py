"""Write the Atlas LCI dataset of utility-flare from the solved flowsheet.

Run with `cheme run scripts/write_dataset.py` in the process folder (`--check` compares and writes
nothing). It reads the design case of process/flowsheet.yaml (every flow below the feeds is
calculated by `cheme process propagate`, DESIGN.md D-001) and writes
lca/datasets/flare-methane-per-kg.yaml: the flaring service per kg of waste gas, the reference
flow the library's consumers link (`product:flare-gas`, kg, as the Tier 1 dataset it replaces).

Why a script and not `cheme assess lca`: core's study LCI takes a product of the flowsheet as
its functional unit, and a treatment service's reference flow is the waste gas it takes in, a
feed (DESIGN.md L-1). The amounts are formulas of parameters, each parameter a value of the
flowsheet or a sourced constant, so core's lci_dataset validator re-checks every amount and the
element balance is recorded (generation tier 2: flowsheet-derived).
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

from chemeascode.domains.assessment.lca import balance as core_balance
from chemeascode.domains.assessment.lca import schemas

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "lca" / "datasets" / "flare-methane-per-kg.yaml"
CROSSWALK = "core's elementary-flow crosswalk (data/elementary-flows.yaml: ecoinvent elementary exchanges 3.9 via bw2io 0.9.17, BSD-3-Clause)"
FS = "process/flowsheet.yaml, design case (cheme process propagate)"
PEDIGREE = {
    "scores": [3, 4, 3, 4, 3],
    "reason": "derived from the concept flowsheet's balance on EPA AP-42 13.5 factors and the EPA Cost Manual's design rules (DESIGN.md): reliability 3 (calculated on sourced factors and ASSUMED design flow), completeness 4 (one design case), temporal 3 (AP-42 2018), geographical 4 (US factors, generic site), technological 3 (a generic non-assisted flare)",
}


def flows() -> dict[str, dict[str, float]]:
    """Stream -> component -> kg/h of the design case."""
    fs = yaml.safe_load((HERE / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    mats = yaml.safe_load((HERE / "process" / "materials.yaml").read_text(encoding="utf-8"))
    mm = {c["id"]: c["molar_mass"] for c in mats["components"]}
    out = {}
    for s in fs["streams"]:
        st = s.get("state", {}).get("design", {})
        if "flow" not in st:
            continue
        flow, comp = st["flow"]["value"], st["composition"]
        x = comp["values"]
        if comp["basis"] == "mole_fraction":
            mean = sum(x[c] * mm[c] for c in x)
            w = {c: x[c] * mm[c] / mean for c in x}
        else:
            w = dict(x)
        out[s["id"]] = {c: flow * f for c, f in w.items()}
    return out


def param(name, value, unit, description, source):
    return {"name": name, "value": value, "unit": unit, "description": description, "source": source}


def build() -> dict:
    f = flows()
    rx = {r["id"]: r["conversion"]["value"] for r in yaml.safe_load((HERE / "process" / "reactions.yaml").read_text(encoding="utf-8"))["reactions"]}
    mm = {c["id"]: c["molar_mass"] for c in yaml.safe_load((HERE / "process" / "materials.yaml").read_text(encoding="utf-8"))["components"]}
    r6 = lambda v: float(f"{v:.6g}")  # noqa: E731
    p = [
        param("gas", 1.0, "kg", "Waste gas sent to the flare (the basis), taken as methane.", "basis; methane ASSUMED (DESIGN.md D-002), as the Tier 1 dataset"),
        param("wg", r6(f["S1"]["CH4"]), "kg/h", "Routine waste gas flow of the design case.", f"{FS}: stream S1; ASSUMED 500 kg/h inside AP-42's 450-900 kg/h of normal process blowdowns (SRC-1 p. 13.5-3, D-002). TODO: a site's own flaring rate"),
        param("ng", r6(f["S2"]["CH4"] + f["S5"]["CH4"]), "kg/h", "Purge (sweep) and pilot natural gas, as methane.", f"{FS}: streams S2 (purge, 0.04 ft/s over the 12 in tip, SRC-2 eq. 1.8) and S5 (two pilots at 70 scf/h, SRC-2 section 1.3.5, Table 1.3), D-003"),
        param("x_comb", rx["COMB"], "1", "Share of the methane fed burnt to CO2.", "process/reactions.yaml COMB, as the flowsheet's tip R101: destruction efficiency 0.98 (AP-42 p. 13.5-3: properly operated flares at least 98 percent, SRC-1) less the share to CO, D-005"),
        param("x_pco", rx["PCO"], "1", "Share of the methane fed burnt to CO.", "process/reactions.yaml PCO, as R101: AP-42 Table 13.5-2, 0.31 lb CO per 10^6 Btu of the vent gas's net heating value (SRC-1, rated poorly), on the LHV 50.009 MJ/kg, D-005"),
        param("nox", r6(f["S7"]["NO2"]), "kg/h", "NOx in the flue gas, as NO2.", f"{FS}: stream S7 (reaction NOX): AP-42 Table 13.5-1, 0.068 lb NOx per 10^6 Btu of the vent gas's gross heating value (SRC-1, rating B), D-005"),
        *[param(f"M_{c}", mm[c], "g/mol", f"Molar mass of {c}.", "IUPAC 2021 abridged standard atomic weights (Prohaska et al. 2022, Pure Appl. Chem. 94:573), as process/materials.yaml") for c in ("CH4", "O2", "N2", "CO2", "CO", "H2O", "NO2")],
    ]
    pv = {x["name"]: x["value"] for x in p}
    # each amount: gas x (flowsheet kg/h) / (routine waste gas kg/h)
    def ex(key, title, typ, formula, unit="kg", **kw):
        amount = eval(formula, {}, dict(pv))  # noqa: S307 (our own formulas)
        return {"key": key, "title": title, "type": typ, "amount": amount, "unit": unit, "formula": formula, **kw}

    def bio(name, uuid, comp, unit="kg", per_unit=None):
        flow = {"list": "biosphere3", "uuid": uuid, "name": name, "categories": comp, "unit": unit}
        if per_unit:
            flow["per_unit"] = per_unit
        return [{"list": "ef-3.1", "uuid": None}, flow]

    calc = {"provenance": "calculated", "origin": "estimate"}
    exchanges = [
        ex("product:flare-gas", "Gas flared (as methane), 1 kg", "product", "gas", provenance="given"),
        ex("feed:gas", "Gas to the flare (from the consumer)", "input", "gas", free=True, source="the consumer's waste gas: no burden", **calc),
        ex("feed:natural-gas", "Purge (sweep) and pilot natural gas (as methane)", "input", "gas * ng / wg", **calc,
           link={"factor": "natural-gas", "source": "natural gas, by mass (lci/mappings.yaml natural-gas)"},
           carrier={"kind": "fuel", "lhv": 50.01, "composition": "pure methane (ASSUMED for natural gas)"},
           source="purge and pilot gas per kg of routine waste gas: 4.78 kg/h over 500 kg/h (D-003)", pedigree=PEDIGREE, basic_uncertainty=1.2),
        ex("feed:O2", "Combustion oxygen, from ambient air", "input", "gas * (1 + ng / wg) * (2 * x_comb + 1.5 * x_pco) * M_O2 / M_CH4 + gas * nox / wg * M_O2 / M_NO2", free=True, source="ambient air is free", **calc),
        ex("feed:N2", "Air nitrogen fixed as NOx", "input", "gas * nox / wg * M_N2 / (2 * M_NO2)", free=True, source="ambient air is free", **calc),
        ex("emission:CO2", "CO2 from combustion (waste, purge and pilot gas)", "emission", "gas * (1 + ng / wg) * x_comb * M_CO2 / M_CH4", cas="124-38-9", **calc,
           flow=bio("Carbon dioxide, fossil", "349b29d1-3e58-4c66-98b9-9d1a076efd2e", ["air"]),
           source=f"stream S7; fossil carbon ASSUMED (the consumers' and the natural gas's); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=PEDIGREE, basic_uncertainty=1.05),
        ex("emission:CH4", "Unburnt methane", "emission", "gas * (1 + ng / wg) * (1 - x_comb - x_pco)", cas="74-82-8", **calc,
           flow=bio("Methane, fossil", "0795345f-c7ae-410c-ad25-1845784c75f5", ["air"]),
           source=f"stream S7: 2 % of the methane fed (AP-42's at least 98 % destruction, so an upper value for a well-operated flare; AP-42 Table 13.5-1's THC factor, 0.14 lb/10^6 Btu, would give about 0.3 %); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=PEDIGREE, basic_uncertainty=1.5),
        ex("emission:CO", "Carbon monoxide", "emission", "gas * (1 + ng / wg) * x_pco * M_CO / M_CH4", cas="630-08-0", **calc,
           flow=bio("Carbon monoxide, fossil", "ba2f3f82-c93a-47a5-822a-37ec97495275", ["air"]),
           source=f"stream S7: AP-42 Table 13.5-2 (SRC-1); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=PEDIGREE, basic_uncertainty=2.0),
        ex("emission:NOx", "NOx from the flame, as NO2", "emission", "gas * nox / wg", cas="10102-44-0", **calc,
           flow=bio("Nitrogen oxides", "c1b91234-6f24-417b-8309-46111d09c457", ["air"]),
           source=f"stream S7: AP-42 Table 13.5-1 (SRC-1); biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=PEDIGREE, basic_uncertainty=1.5),
        ex("emission:H2O", "Water vapour from combustion", "emission", "gas * (1 + ng / wg) * (x_comb + x_pco) * 2 * M_H2O / M_CH4", cas="7732-18-5", **calc,
           flow=bio("Water", "075e433b-4be4-448e-9510-9a5029c1ce94", ["air"], unit="m3", per_unit=0.001),
           source=f"stream S7; biosphere3 UUID, name and categories from {CROSSWALK}", pedigree=PEDIGREE, basic_uncertainty=1.05),
    ]
    data = {
        "schema": "cheme/lci_dataset/v2",
        "kind": "lci_dataset",
        "id": "flare-methane-per-kg",
        "title": "Flaring of methane-rich waste gas, per kg",
        "description": "Per 1 kg of waste gas (taken as methane) burnt in a non-assisted elevated flare at its routine flow (500 kg/h), from the concept flowsheet: the purge and pilot natural gas, CO2 and water of the burnt methane, 2 % unburnt methane (98 % destruction), CO and NOx at the EPA AP-42 section 13.5 factors.",
        "basis": "1 kg of gas flared",
        "boundary": "gate-to-gate: flare header from the consumers' battery limit, knock-out drum and seal, stack, tip and pilots",
        "technology": "elevated flare, non-assisted tip (12 in) with two pilots, natural-gas purge",
        "geography": {"description": "Generic; emission factors of US flares (EPA AP-42)."},
        "classification": {"isic": "3821"},
        "system_boundary": {
            "included": [
                "purge (sweep) and pilot natural gas and its combustion",
                "CO2 and water of the burnt fraction, unburnt methane (2 %), CO and NOx (EPA AP-42 13.5)",
            ],
            "excluded": [
                "soot: zero for a non-smoking flare (AP-42 Table 13.5-1, note d); methane burns without smoke (AP-42 p. 13.5-3), so none is counted (DESIGN.md D-005)",
                "assist steam or air: none, the tip is non-assisted for methane (D-004)",
                "electricity of the ignition panel and the pilot monitoring: small, not counted (D-007)",
                "gases other than methane: they need their own composition (carbon, hydrogen, heating value, soot tendency); a consumer must not link another gas here (README, operating range)",
                "emergency relief loads: the per-kg shares of purge and pilot gas are for the routine flow (D-002)",
                "infrastructure",
            ],
            "cutoff": "none applied; the excluded flows are named above",
            "infrastructure": "excluded",
            "non_routine": "excluded",
        },
        "uuid": "56272fbe-424b-57bc-89c0-3779b2e7e982",
        "version": "0.2.0",
        "methodology_version": "1.0.0",
        "system_model": "cutoff",
        "location": "GLO",
        "year": 2026,
        "valid_until": 2031,
        "time": {"start": 2026, "description": "Concept design of 2026; AP-42 section 13.5 of February 2018; EPA Cost Manual chapter of 2019."},
        "technology_level": "current",
        "modelling": {"principle": "attributional", "multifunctionality": "single output (the flaring service): no allocation"},
        "review": "unreviewed",
        "rights": "CC-BY-4.0",
        "data_generator": "ChemE-as-Code process library",
        "parameters": p,
        "exchanges": exchanges,
        "provenance": {
            "generator": "scripts/write_dataset.py from the design case of process/flowsheet.yaml (cheme process propagate); amounts are the formulas of the parameters",
            "notes": "Every parameter is a flowsheet value or the basis; the flowsheet's inputs are sourced (EPA AP-42 13.5, EPA Cost Manual 3.2 ch. 1) or ASSUMED in DESIGN.md. No value from a licensed database.",
        },
        "generation": {
            "tier": 2,
            "method": "flowsheet-derived: the concept flowsheet's design case (process/flowsheet.yaml, solved by cheme process propagate) per kg of routine waste gas",
            "components": {},
            "formulas": {},
            "balance": None,
        },
    }
    comp = {"feed:gas": "CH4", "feed:natural-gas": "CH4", "feed:O2": "O2", "feed:N2": "N2", "emission:CO2": "CO2",
            "emission:CH4": "CH4", "emission:CO": "CO", "emission:NOx": "NO2", "emission:H2O": "H2O"}
    data["generation"]["components"] = comp
    data["generation"]["formulas"] = dict(comp)
    data["generation"].pop("balance")
    found = core_balance.element_balance(schemas.LciDataset.model_validate(data))
    data["generation"]["balance"] = found.record().model_dump()
    schemas.LciDataset.model_validate(data)
    return data


def main() -> int:
    data = build()
    text = "# Atlas LCI dataset of utility-flare, written by scripts/write_dataset.py from the design case of\n# process/flowsheet.yaml (DESIGN.md L-1). Never edit by hand: change the flowsheet or the script\n# and rerun `cheme run scripts/write_dataset.py`; `--check` compares.\n" + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100)
    if "--check" in sys.argv:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            print(f"{OUT.relative_to(HERE)}: out of date with the flowsheet; rerun cheme run scripts/write_dataset.py")
            return 1
        print(f"{OUT.relative_to(HERE)}: current")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"{OUT.relative_to(HERE)}: written")
    for e in data["exchanges"]:
        print(f"  {e['key']:>20}: {e['amount']:.6g} {e['unit']}")
    print("  balance closed:", data["generation"]["balance"]["closed"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
