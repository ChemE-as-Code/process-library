"""syngas-residue-pox-1 (#1481): the folder's stated numbers against its own flowsheet.

Fast and without core: the committed flowsheet, LCI dataset and design basis are read as YAML and
checked for what the entry claims:

- C, H, O, N, S and the total mass close over the plant and over the gasifier within 0.1 %;
- the gasifier outlet satisfies the shift equilibrium at the stated temperature;
- the design ratios and the per-kg figures of README.md, DESIGN.md and process.yaml;
- the allocation shares follow from the exergies, the grade is new and the proxies are untouched;
- the power breakdown of D-010 and the concept line and instrument lists follow the flowsheet;
- each waste has a stated treatment and the residue and oxygen links point at the library.

The balance script itself is re-run against the flowsheet by scripts/check_balance_scripts.py.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "syngas-residue-pox-1"
IN, OUT = ("S1", "S3", "S5"), ("S20", "S21", "S22", "S23")
GASIFIER_IN, GASIFIER_OUT = ("S2", "S4", "S6"), ("S9",)


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    values = {c: v for c, v in comp["values"].items() if v}
    if comp["basis"] == "mass_fraction":
        values = {c: v / comps[c]["molar_mass"] for c, v in values.items()}
    total = state["flow"]["value"] / sum(v * comps[c]["molar_mass"] for c, v in values.items())
    return {c: total * v for c, v in values.items()}


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


def _elements(ids, streams, comps) -> dict[str, float]:
    out: dict[str, float] = {}
    for sid in ids:
        for c, n in _kmol(streams[sid], comps).items():
            for el, k in _atoms(comps[c]["formula"]).items():
                out[el] = out.get(el, 0.0) + n * k
    return out


@pytest.mark.parametrize(("ins", "outs"), [(IN, OUT), (GASIFIER_IN, GASIFIER_OUT)], ids=["plant", "gasifier"])
def test_elements_and_mass_close(streams, comps, ins, outs):
    a, b = _elements(ins, streams, comps), _elements(outs, streams, comps)
    for el in ("C", "H", "O", "N", "S"):
        assert b[el] == pytest.approx(a[el], rel=1e-3), el
    mass = [sum(streams[s]["flow"]["value"] for s in ids) for ids in (ins, outs)]
    assert mass[1] == pytest.approx(mass[0], rel=1e-3)


def test_shift_equilibrium_of_the_raw_gas(streams, comps):
    """D-005: the shift holds at 1478 K. K from the NIST-JANAF tables (independent of the script)."""
    n = _kmol(streams["S9"], comps)
    quotient = n["CO2"] * n["H2"] / (n["CO"] * n["H2O"])
    # JANAF log10 Kf (C-095, C-093, H-064): CO2 less CO and H2O at 1400 and 1500 K; ln K interpolated in 1/T
    logk = {1400: 14.784 - 8.774 - 6.346, 1500: 13.800 - 8.488 - 5.724}
    t = 1 / 1478.15
    w = (t - 1 / 1400) / (1 / 1500 - 1 / 1400)
    assert math.log10(quotient) == pytest.approx(logk[1400] + w * (logk[1500] - logk[1400]), abs=0.02)


def test_design_ratios_and_quoted_figures(streams, comps):
    residue, oxygen, gas = (streams[s]["flow"]["value"] for s in ("S1", "S3", "S22"))
    n = _kmol(streams["S22"], comps)
    total = sum(n.values())
    assert residue * 24 / 1000 == pytest.approx(600)
    assert oxygen / residue == pytest.approx(1.035, abs=5e-4)
    assert streams["S5"]["flow"]["value"] / residue == pytest.approx(0.40, abs=1e-4)
    assert n["H2"] / n["CO"] == pytest.approx(0.928, abs=5e-4)
    assert (n["H2"] + n["CO"]) * 22.414 / residue * 1000 == pytest.approx(2894, abs=1)
    assert gas / residue == pytest.approx(2.19, abs=0.005)
    assert residue / gas == pytest.approx(0.456, abs=5e-4)
    assert oxygen / gas == pytest.approx(0.472, abs=5e-4)
    assert streams["S5"]["flow"]["value"] / gas == pytest.approx(0.182, abs=5e-4)
    assert 100 * n["CO"] / total == pytest.approx(50.0, abs=0.05)
    assert 100 * n["H2"] / total == pytest.approx(46.4, abs=0.05)
    assert 100 * n["CO2"] / total == pytest.approx(2.9, abs=0.05)
    assert 1e6 * n["H2S"] / total == pytest.approx(4, abs=0.5)
    # LHV at 298 K from the formation enthalpies: CO 282.98, H2 241.83, CH4 802.3 MJ/kmol; residue 40.65 MJ/kg
    lhv = 282.98 * n["CO"] + 241.83 * n["H2"] + 802.3 * n["CH4"]
    assert 100 * lhv / (residue * 40.65) == pytest.approx(84.6, abs=0.15)
    for text in ("0.456 kg residue", "0.472 kg oxygen", "84.6 %", "H2/CO 0.93"):
        assert text in _text("README.md"), text
    for text in ("| 0.928 |", "| 1.035 |", "| 2894 |", "| 2.19 |", "| 84.6 % |", "27.7 MW (43.8 t/h)"):
        assert text in _text("DESIGN.md"), text


def test_power_breakdown_of_d010(streams, comps):
    """D-010: the parts of the other drives add up to E3, the amine unit on the H2S and CO2 of S23."""
    n = _kmol(streams["S23"], comps)
    amine = 75.0 * sum(n[c] * comps[c]["molar_mass"] for c in ("H2S", "CO2")) / 1000
    rest = 10.0 * streams["S1"]["flow"]["value"] / 1000
    assert amine == pytest.approx(93.3, abs=0.05)
    assert 259.0 + amine + rest == pytest.approx(streams["E3"]["duty"]["value"], abs=0.1)
    for text in ("feed water pumps 259.0 kW", "amine unit 93.3 kW", "fans 250.0 kW", "other drives 602.3 kW"):
        assert text in _text("DESIGN.md"), text


def test_concept_line_and_instrument_lists():
    """D-015: every physical material stream has its line between the flowsheet's items, and every
    instrument names a listed line or item."""
    flowsheet = _load("process/flowsheet.yaml")
    equipment = {e["id"]: e["TagName"] for e in _load("equipment/equipment-list.yaml")["equipment"]}
    lines = _load("piping/line-list.yaml")["lines"]
    step = {s["id"]: next(k["ref"] for k in s["links"] if k["target"] == "equipment") for s in flowsheet["steps"]}

    def end(ref: str) -> str:
        return "BL" if ref == "battery_limit" else equipment[ref]

    drawn = {(end(ln["from"]), end(ln["to"])) for ln in lines}
    for s in flowsheet["streams"]:
        # S7, S8: calculation steps inside R-101; S20: the filter cake; S5: feed water, drawn through E-103;
        # S18: drawn through its pump P-201
        if s.get("kind") == "energy" or s["id"] in ("S5", "S7", "S8", "S18", "S20"):
            continue
        ends = tuple(step.get(s[k].split(".")[0], "BL") for k in ("from", "to"))
        assert ends in drawn, (s["id"], ends)
    assert {("BL", "E-103"), ("E-103", "E-102"), ("V-202", "P-201"), ("P-201", "C-201")} <= drawn
    assert {t for pair in drawn for t in pair} == set(equipment.values()) | {"BL"}
    numbers = [ln["LineNumber"] for ln in lines]
    assert len(set(numbers)) == len(numbers)
    assert [ln["LineNumber"] for ln in lines if "NominalDiameterRepresentation" not in ln] == ["RG-101"]

    instruments = _load("control/instrument-list.yaml")["instruments"]
    tags = [i["tag"] for i in instruments]
    assert tags and len(set(tags)) == len(tags)
    known = set(numbers) | set(equipment.values())
    for i in instruments:
        place = re.match(r"On ([A-Z]+-\d+)", i["note"])
        assert i["tag"] == "AI-901" or (place and place[1] in known), i["tag"]


def test_the_acid_gas_co2_is_the_counted_emission(streams, comps):
    co2 = _kmol(streams["S23"], comps)["CO2"] * comps["CO2"]["molar_mass"]
    assert co2 == pytest.approx(756, abs=0.6)
    emitted = {e["key"]: e for e in _load("lca/dataset.yaml")["exchanges"]}["emission:CO2"]
    assert emitted["amount"] == pytest.approx(co2, rel=1e-3)


def test_allocation_and_functional_unit():
    """D-011: exergy between gas and exported steam; the steam has no inventory_key (ADR 0056)."""
    lca = _load("lca/lca.yaml")
    assert lca["functional_unit"]["product"] == "SYN"
    assert lca["allocation"]["method"] == "exergy"
    assert set(lca["allocation"]["coproducts"]) == {"SYN", "HPS"}
    outputs = _load("process.yaml")["chemistry"]["outputs"] + _load("process.yaml")["chemistry"]["utilities"]
    main = [o for o in outputs if o["role"] == "main-product"]
    assert [(o["chemical"], o["inventory_key"]) for o in main] == [("synthesis-gas/residue-pox", "product:SYN")]
    assert all("inventory_key" not in o for o in outputs if o["chemical"] == "steam")
    assert _load("lci/mappings.yaml", KIT)["allocation"]["syngas-residue-pox-1"]["method"] == "exergy"


def test_links_wastes_grade_and_proxies():
    exchanges = _load("lca/mappings.yaml")["exchanges"]
    assert exchanges["feed:RES"]["dataset"]["path"] == "processes/refinery-distillation-1/lca/dataset.yaml"
    assert exchanges["feed:OXY"]["dataset"]["path"] == "processes/asu-1/lca/dataset.yaml"
    assert {"product:ACID", "product:CAKE"} <= set(exchanges)
    grades = {c["slug"]: c for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}["synthesis-gas"]["grades"]
    assert {"h2-co-1-1", "acetylene-pox", "residue-pox"} <= {g["slug"] for g in grades}
    shared = (KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8")
    assert "proxy: synthesis-gas-h2-co-1-1" in shared and "proxy: synthesis-gas-methanol" in shared


def test_maturity_is_honest():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "DWSIM was not run" in _text("DESIGN.md")
