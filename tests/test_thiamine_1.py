"""thiamine-1 (#1408): the folder's stated numbers against its own files.

Fast, without core: reads the flowsheet, materials, reactions and manifests and checks the statements
DESIGN.md, process.yaml, README.md and lca/ make:

- the plant closes its mass and its element balances from the feeds to the products;
- the oxidation takes 3.15 mol of hydrogen peroxide per mol of thiothiamine;
- the per-kg figures of process.yaml follow from the streams;
- the economic allocation shares follow from the stated prices;
- the CO2 vent is an emission and the salt cake is linked to the inert landfill;
- the entry is public with CC-BY-4.0, in the nitrogen-organics family, and registry, coverage and benchmarks name it.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "thiamine-1"


def _yaml(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


def _elements(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


@pytest.fixture(scope="module")
def plant():
    fs = _yaml("process/flowsheet.yaml")
    mats = {c["id"]: c for c in _yaml("process/materials.yaml")["components"]}
    streams = {}
    for s in fs["streams"]:
        if s.get("kind") == "energy":
            continue
        st = s["state"]["design"]
        mass = st["flow"]["value"]
        comp = st["composition"]["values"]
        streams[s["id"]] = {"from": s["from"], "to": s["to"], "mass": mass, "comp": {c: mass * x for c, x in comp.items()}}
    return fs, mats, streams


def _kind(fs, node):
    name = node.split(".")[0]
    for t in ("feeds", "products"):
        for n in fs[t]:
            if n["id"] == name:
                return t, n
    return None, None


def test_the_plant_closes_mass_and_every_element(plant) -> None:
    fs, mats, streams = plant
    mass_in = mass_out = 0.0
    el_in: dict[str, float] = {}
    el_out: dict[str, float] = {}
    for sid, s in streams.items():
        kf, nf = _kind(fs, s["from"])
        kt, nt = _kind(fs, s["to"])
        if kf == "feeds" and nf.get("category") == "raw_material":
            tgt, sign = el_in, 1
            mass_in += s["mass"]
        elif kt == "products" and nt.get("category") != "utility":
            tgt, sign = el_out, 1
            mass_out += s["mass"]
        else:
            continue
        for c, m in s["comp"].items():
            kmol = m / mats[c]["molar_mass"]
            for el, n in _elements(mats[c]["formula"]).items():
                tgt[el] = tgt.get(el, 0.0) + sign * n * kmol
    assert mass_in == pytest.approx(mass_out, rel=1e-4)
    for el in set(el_in) | set(el_out):
        assert el_in.get(el, 0.0) == pytest.approx(el_out.get(el, 0.0), rel=2e-4, abs=1e-6), el


def test_the_oxidation_takes_three_mol_of_peroxide_per_mol_of_thiothiamine(plant) -> None:
    _, mats, streams = plant
    h2o2 = streams["S92"]["comp"]["H2O2"] / mats["H2O2"]["molar_mass"]
    tt = streams["S90"]["comp"]["TT"] / mats["TT"]["molar_mass"]
    assert h2o2 / tt == pytest.approx(3.15, rel=1e-3)


def test_the_product_rate_and_the_per_kg_figures(plant) -> None:
    _, _, streams = plant
    thcl = streams["S101"]["comp"]["THCL"]
    assert thcl == pytest.approx(250.0, rel=1e-4)             # 2000 t/a in 8000 h
    note = _text("process.yaml")
    assert streams["S1"]["mass"] / thcl == pytest.approx(0.579, abs=6e-4)
    assert "Acrylonitrile (acrylonitrile-1), 0.579 kg/kg" in note
    assert streams["S92"]["mass"] / thcl == pytest.approx(0.804, abs=1e-3)
    assert "0.804 kg/kg (3.15 mol per mol thiothiamine)" in note
    assert streams["S124"]["mass"] / thcl == pytest.approx(24.3, abs=0.06)
    assert streams["S15"]["mass"] + streams["S39"]["mass"] == pytest.approx(3.1585 * thcl, rel=1e-3)


def test_the_cs2_steps_are_not_on_steam(plant) -> None:
    fs, _, _ = plant
    served = {s["to"].split(".")[0] for s in fs["streams"] if s.get("kind") == "energy" and s["from"].startswith("MPS.")}
    assert "RT1" not in served and "ST" not in served
    hot = {s["to"].split(".")[0] for s in fs["streams"] if s.get("kind") == "energy" and s["from"].startswith("HWT.")}
    assert {"RT1", "ST"} <= hot


def test_the_allocation_follows_the_stated_prices(plant) -> None:
    _, _, streams = plant
    lca = _yaml("lca/lca.yaml")
    thcl = streams["S101"]["mass"] * 28.0
    meoh = (streams["S15"]["mass"] + streams["S39"]["mass"]) * 0.4
    share = thcl / (thcl + meoh)
    assert lca["allocation"]["shares"]["THCL"] == pytest.approx(share, abs=5e-4)
    assert sum(lca["allocation"]["shares"].values()) == pytest.approx(1.0)


def test_the_lci_treats_the_co2_vent_and_the_salt_cake(plant) -> None:
    lca = _yaml("lca/lca.yaml")
    flows = {f["key"]: f for f in lca["flows"]}
    assert flows["product:CO2V"].get("emission") is True
    assert flows["emission:CO2"]["elementary"]["origin"] == "fossil"
    maps = _yaml("lca/mappings.yaml")["exchanges"]
    assert maps["product:SOLIDW"]["use"] == "inert-waste-landfill"
    assert "dataset" in maps["feed:ACNF"] and maps["feed:H2O2F"]["dataset"]["product"] == "product:PROD"
    assert lca["functional_unit"]["product"] == "THCL"


def test_the_entry_is_public_and_filed(plant) -> None:
    proc = _yaml("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert proc["families"] == ["nitrogen-organics"]
    reg = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]
    slugs = {c["slug"]: c for c in reg}
    assert "thiamine-chloride-hydrochloride" in slugs and "cas" not in slugs["thiamine-chloride-hydrochloride"]
    for c in proc["chemistry"]["inputs"] + proc["chemistry"]["outputs"] + proc["chemistry"]["utilities"]:
        assert c["chemical"].split("/")[0] in slugs
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "thiamine")
    assert entry["family"] == "nitrogen-organics" and entry["covered_by"][0]["process"] == "thiamine-1"
    bench = (KIT / "benchmarks" / "nitrogen-organics.yaml").read_text(encoding="utf-8")
    assert "thiamine-specific-acrylonitrile" in bench and "process: thiamine-1" in bench


def test_the_design_notes_state_the_corrected_sources() -> None:
    design = _text("DESIGN.md")
    assert "3 mol of H2O2 per mol of thiothiamine" in design
    assert "-907 kJ/mol" in design
    assert "111-94-4" in design
    assert "only the run under carbon monoxide" in design or "run under carbon monoxide" in design


def test_the_library_result_stays_partial_and_the_screening_chain_is_labelled() -> None:
    import csv

    proc = PROCESS
    # the library's own result counts only the CO2 vent (every background a gap, D-017); the chain is in lca/screening/ (D-019)
    assert "| Climate change | kg CO2-eq | 0.22179 |" in (proc / "lca" / "results.md").read_text(encoding="utf-8")
    rows = [r for r in csv.DictReader((proc / "lca" / "screening" / "chain-contributions.csv").open(encoding="utf-8"))
            if r["scenario"] == "baseline" and r["category"] == "climate-change"]
    total = next(float(r["impact"]) for r in rows if r["key"] == "total")
    assert total == pytest.approx(25.6, abs=0.05)
    linked = {r["key"] for r in rows if r["key"].startswith("feed:")}
    assert {"feed:ACNF", "feed:NAOMEF", "feed:AMDHCLF", "feed:MPS"} <= linked
    rng = {r["quantity"]: float(r["kg_co2e_per_kg"]) for r in csv.DictReader((proc / "lca" / "screening" / "chain-range.csv").open(encoding="utf-8"))}
    assert rng["floor"] < rng["low"] < rng["best"] < rng["high"]
    assert (rng["low"], rng["high"]) == (pytest.approx(17.5, abs=0.05), pytest.approx(42.4, abs=0.05))
    head = (proc / "lca" / "screening" / "chain-results.md").read_text(encoding="utf-8").splitlines()[0]
    assert head.startswith("# Screening chain of thiamine-1")
    assert "25.6" in (proc / "DESIGN.md").read_text(encoding="utf-8") and "25.6" in (proc / "README.md").read_text(encoding="utf-8")
