"""tris-1 and tris-hydrochloride-1 (#1404): the folders' stated numbers against their own files.

Fast, without core: reads the flowsheets propagate wrote, the recipes, the reactions and the manifests, and checks the
statements DESIGN.md, process.yaml and README.md make:

- the element balance of every reaction closes on its stoichiometry;
- the design specifications hold in the written streams (capacity, ratios);
- each recipe's batch closes its flowsheet's product rate;
- the per-kg figures of process.yaml follow the streams;
- the entries are public with CC-BY-4.0, their chemicals are in the registry and the coverage lists them.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
FOLDERS = ["tris-1", "tris-hydrochloride-1"]


def _yaml(folder: str, rel: str) -> dict:
    return yaml.safe_load((KIT / "processes" / folder / rel).read_text(encoding="utf-8"))


def _mass(stream: dict, mm: dict[str, float]) -> dict[str, float]:
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    vals = comp["values"]
    if comp["basis"] == "mole_fraction":
        tot = sum(x * mm[k] for k, x in vals.items())
        return {k: flow * x * mm[k] / tot for k, x in vals.items()}
    return {k: flow * x for k, x in vals.items()}


def _streams(folder: str) -> tuple[dict, dict[str, float]]:
    comps = {c["id"]: c for c in _yaml(folder, "process/materials.yaml")["components"]}
    mm = {k: c["molar_mass"] for k, c in comps.items()}
    return {s["id"]: s for s in _yaml(folder, "process/flowsheet.yaml")["streams"]}, mm


def _total(streams: dict, mm: dict, sid: str) -> float:
    return sum(_mass(streams[sid], mm).values())


def _duty(streams: dict, sid: str) -> float:
    return streams[sid]["state"]["design"]["duty"]["value"]


@pytest.mark.parametrize("folder", FOLDERS)
def test_reactions_balance_elements(folder: str) -> None:
    formula = {c["id"]: c["formula"] for c in _yaml(folder, "process/materials.yaml")["components"]}

    def atoms(f: str) -> dict[str, int]:
        out: dict[str, int] = {}
        for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f):
            out[el] = out.get(el, 0) + int(n or 1)
        return out

    for r in _yaml(folder, "process/reactions.yaml")["reactions"]:
        tot: dict[str, int] = {}
        for cid, nu in r["stoichiometry"].items():
            for el, n in atoms(formula[cid]).items():
                tot[el] = tot.get(el, 0) + nu * n
        assert all(v == 0 for v in tot.values()), (r["id"], tot)


def test_tris_1_capacity_and_recipe() -> None:
    streams, mm = _streams("tris-1")
    product = _total(streams, mm, "S40")
    assert product * 7920 / 1000 == pytest.approx(2000, rel=2e-3)
    recipe = _yaml("tris-1", "process/recipe.yaml")
    assert recipe["batch_size"]["stream"] == "S40"
    assert recipe["batch_size"]["value"] == pytest.approx(product * 9.5, rel=1e-3)
    nm = _total(streams, mm, "S6")
    assert nm / product == pytest.approx(0.577, abs=1.5e-3)
    # 3.30 mol of formaldehyde per mol of nitromethane after the evaporator's loss
    ch2o = _mass(streams["S2"], mm)["CH2O"] / mm["CH2O"]
    assert ch2o / (nm / mm["NM"]) == pytest.approx(3.30, rel=0.01)
    # the molar yield on nitromethane
    tris = sum(v for k, v in _mass(streams["S40"], mm).items() if k.startswith("TRIS")) / mm["TRIS"]
    assert tris / (nm / mm["NM"]) == pytest.approx(0.87, abs=0.005)
    assert "87 %" in (KIT / "processes" / "tris-1" / "DESIGN.md").read_text(encoding="utf-8")
    # LP steam with the columns simulated at 1.25 x their minimum reflux (scripts/columns.py, D-015), E-301 included
    steam = sum(_duty(streams, q) for q in ["Q1", "Q6", "Q9", "Q11", "Q13", "Q15"])
    assert steam / product == pytest.approx(7.38, abs=0.05)
    for q in ("Q6", "Q7", "Q13", "Q14"):
        assert streams[q]["state"]["design"]["duty"]["source"].startswith("scripts/columns.py: "), q
    assert "7.4 kWh LP steam" in (KIT / "processes" / "tris-1" / "README.md").read_text(encoding="utf-8")
    # the brief's 95 % methanol recovery: the make-up the losses need
    assert _total(streams, mm, "S50") / product == pytest.approx(0.508, abs=5e-3)
    loss = sum(_total(streams, mm, s) for s in ("S52", "S53", "S56", "S57"))
    recovered = _total(streams, mm, "S25") + _total(streams, mm, "S43")
    assert loss / recovered == pytest.approx(0.05, rel=1e-3)


def test_tris_1_hydrogen_is_what_the_batch_draws() -> None:
    streams, mm = _streams("tris-1")
    h2 = _total(streams, mm, "S14") / mm["H2"]
    nm = _total(streams, mm, "S6") / mm["NM"]
    # 3.33 mol of hydrogen per mol of nitromethane (the nitro group's three, the excess formaldehyde's)
    assert h2 / nm == pytest.approx(3.33, abs=0.02)


def test_tris_1_hazard_settings_are_recorded() -> None:
    fs = _yaml("tris-1", "process/flowsheet.yaml")
    r101 = next(s for s in fs["steps"] if s["id"] == "R101")
    r201 = next(s for s in fs["steps"] if s["id"] == "R201")
    assert r101["reactor"] == "semibatch" and r201["reactor"] == "semibatch"
    on_demand = next(d for d in r201["batch"]["dosing"] if "on_demand" in d)["on_demand"]
    assert on_demand["gas"] == "H2" and on_demand["kla"] == 0.05
    text = (KIT / "processes" / "tris-1" / "DESIGN.md").read_text(encoding="utf-8")
    assert "MTSR 357 K" in text and "No TD24" in text
    # the reactors reject their heat to the declared chilled water, as the recipe's jacket check assumes
    to = {s["id"]: s["to"] for s in fs["streams"]}
    assert to["Q3"].startswith("CHW.") and to["Q4"].startswith("CHW.")
    chw = next(p for p in fs["products"] if p["id"] == "CHW")
    assert chw["utility"]["supply_temperature"]["value"] == pytest.approx(283.15)


def test_tris_hydrochloride_1_capacity_ratios_and_recipe() -> None:
    streams, mm = _streams("tris-hydrochloride-1")
    product = _total(streams, mm, "S13")
    assert product * 7920 / 1000 == pytest.approx(500, rel=2e-3)
    recipe = _yaml("tris-hydrochloride-1", "process/recipe.yaml")
    assert recipe["batch_size"]["value"] == pytest.approx(product * 7.0, rel=1e-3)
    base = _mass(streams["S1"], mm)["TRIS_S"] / mm["TRIS_S"]
    acid = _mass(streams["S2"], mm)["HCL"] / mm["HCL"]
    assert acid / base == pytest.approx(1.0003, abs=1e-4)
    assert _total(streams, mm, "S1") / product == pytest.approx(0.771, abs=1.5e-3)
    # the brief's 95 % ethanol recovery
    loss = _total(streams, mm, "S22") + _total(streams, mm, "S23")
    assert loss / _total(streams, mm, "S21") == pytest.approx(0.05, rel=1e-3)
    assert _total(streams, mm, "S2") / product == pytest.approx(0.703, abs=1.5e-3)
    # the crystalliser's feed: 1.2 kg of water per kg of salt, 3.0 kg of ethanol per kg of water
    s19 = _mass(streams["S19"], mm)
    assert s19["H2O"] / s19["TRISHCL"] == pytest.approx(1.2, rel=1e-3)
    assert _mass(streams["S9"], mm)["ETOH"] / s19["H2O"] == pytest.approx(3.0, rel=1e-3)
    steam = sum(_duty(streams, q) for q in ["Q3", "Q5", "Q7"])
    assert steam / product == pytest.approx(4.75, abs=0.02)
    assert streams["Q5"]["state"]["design"]["duty"]["source"].startswith("scripts/columns.py: ")
    # the distillate below the ethanol-water azeotrope (0.876 mole fraction in the NRTL model, D-011)
    s21 = streams["S21"]["state"]["design"]["composition"]
    assert s21["basis"] == "mole_fraction" and s21["values"]["ETOH"] == pytest.approx(0.84, abs=0.005)


@pytest.mark.parametrize("folder", FOLDERS)
def test_public_manifest_registry_and_coverage(folder: str) -> None:
    manifest = _yaml(folder, "process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    slugs = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    # a slug that a library entry not yet merged adds (nitromethane-1 adds nitromethane; integration PR)
    pending = {"nitromethane": "nitromethane-1"}
    for group in ("inputs", "outputs", "utilities"):
        for flow in manifest["chemistry"][group]:
            slug = flow["chemical"]
            if slug in pending and not (KIT / "processes" / pending[slug]).exists():
                continue
            assert slug in slugs, slug
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))
    assert any(c["process"] == folder for i in coverage["entries"] for c in i.get("covered_by", []))


@pytest.mark.parametrize("folder", FOLDERS)
def test_no_licensed_chapter_is_cited(folder: str) -> None:
    for rel in ("DESIGN.md", "process.yaml", "process/reactions.yaml", "process/flowsheet.yaml", "README.md"):
        text = (KIT / "processes" / folder / rel).read_text(encoding="utf-8")
        assert "Markofsky" not in text and "a17_401" not in text, rel
