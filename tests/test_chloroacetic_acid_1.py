"""chloroacetic-acid-1 (issue #911): the facts its files must keep.

Fast and without core: the propagated flowsheet is read as YAML.

- the process is public with CC-BY-4.0, its chemicals are in the registry, coverage names it;
- every reaction balances by element, and so does the whole plant on its boundary streams;
- the acetic acid and the chlorine used lie above the stoichiometric minimum;
- the crude, the product, the hydrochloric acid and the hydrogen ratio meet their specifications;
- the consumptions the README states are the flowsheet's;
- V-201's split and E-202's duty come from one flash (same HCl partition, same vapours);
- DESIGN.md gives each candidate route a demonstrated scale or calls it unverified;
- the feeds link to their library producers, and glycine-1 links its feed to this product, whose
  strength is the one glycine-1 takes.
"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROC = KIT / "processes" / "chloroacetic-acid-1"


def _load(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _elements(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


@pytest.fixture(scope="module")
def flow() -> dict:
    return _load(PROC / "process" / "flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load(PROC / "process" / "materials.yaml")["components"]}


@pytest.fixture(scope="module")
def kg(flow, comps):
    """Component flows, kg/h, of a stream."""
    states = {s["id"]: s["state"]["design"] for s in flow["streams"] if s.get("kind") != "energy"}

    def of(sid: str) -> dict[str, float]:
        comp, total = states[sid]["composition"], states[sid]["flow"]["value"]
        x = dict(comp["values"])
        if comp["basis"] == "mole_fraction":
            x = {c: v * comps[c]["molar_mass"] for c, v in x.items()}
        norm = sum(x.values())
        return {c: total * v / norm for c, v in x.items()}

    return of


def test_public_registry_and_coverage():
    manifest = _load(PROC / "process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    main = [o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product"]
    assert [(o["chemical"], o["inventory_key"]) for o in main] == [("chloroacetic-acid", "product:MCAP")]
    slugs = {c["slug"] for c in _load(KIT / "chemicals" / "chemicals.yaml")["chemicals"]}
    assert "dichloroacetic-acid" in slugs
    for group in ("inputs", "outputs", "utilities"):
        for item in manifest["chemistry"][group]:
            assert item["chemical"].split("/")[0] in slugs, item["chemical"]
    entry = next(e for e in _load(KIT / "coverage.yaml")["entries"] if e["id"] == "chloroacetic-acid")
    assert [(c["process"], c["tier"]) for c in entry["covered_by"]] == [("chloroacetic-acid-1", 2)]
    assert entry["feeds"] == ["glycine"]


def test_reactions_balance_by_element(comps):
    for rx in _load(PROC / "process" / "reactions.yaml")["reactions"]:
        total: dict[str, float] = {}
        for cid, nu in rx["stoichiometry"].items():
            for el, n in _elements(comps[cid]["formula"]).items():
                total[el] = total.get(el, 0) + nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), (rx["id"], total)


def _boundary(flow) -> tuple[list[str], list[str]]:
    feeds, products = {f["id"] for f in flow["feeds"]}, {p["id"] for p in flow["products"]}
    material = [s for s in flow["streams"] if s.get("kind") != "energy"]
    return ([s["id"] for s in material if s["from"].split(".")[0] in feeds],
            [s["id"] for s in material if s["to"].split(".")[0] in products])


def test_plant_balances_by_mass_and_element(flow, comps, kg):
    sides = []
    for ids in _boundary(flow):
        total: dict[str, float] = {"mass": 0.0}
        for sid in ids:
            for cid, m in kg(sid).items():
                total["mass"] += m
                for el, n in _elements(comps[cid]["formula"]).items():
                    total[el] = total.get(el, 0.0) + n * m / comps[cid]["molar_mass"]
        sides.append(total)
    fed, made = sides
    assert set(fed) == {"mass", "C", "H", "O", "Cl"}
    for key, value in fed.items():
        assert made[key] == pytest.approx(value, rel=1e-3), key


def test_consumptions_above_stoichiometry_and_as_stated(comps, kg):
    mca = kg("S38")["MCA"]
    assert mca * 8000 == pytest.approx(30e6, rel=1e-3)
    acetic, chlorine = kg("S1")["HAC"] / mca, kg("S4")["CL2"] / mca
    assert acetic > comps["HAC"]["molar_mass"] / comps["MCA"]["molar_mass"]
    assert chlorine > comps["CL2"]["molar_mass"] / comps["MCA"]["molar_mass"]
    readme = " ".join((PROC / "README.md").read_text(encoding="utf-8").split())
    anhydride, acid = sum(kg("S2").values()) / mca, sum(kg("S30").values()) / mca
    for stated in (f"{sum(kg('S1').values()) / mca:.3f} kg acetic acid", f"{anhydride:.4f} kg acetic anhydride",
                   f"{chlorine:.3f} kg chlorine", f"{acid:.3f} kg of 32 wt% hydrochloric acid"):
        assert stated in readme, stated


def test_streams_meet_their_specifications(comps, kg):
    def share(sid: str, cid: str) -> float:
        return kg(sid)[cid] / sum(kg(sid).values())

    assert share("S7", "MCA") == pytest.approx(0.68, abs=1e-4)
    assert share("S38", "MCA") == pytest.approx(0.75, abs=1e-4)
    assert share("S30", "HCL") == pytest.approx(0.32, abs=1e-4)
    assert share("S38", "DCA") < 0.0015
    ratio = (kg("S19")["H2"] / comps["H2"]["molar_mass"]) / (kg("S16")["DCA"] / comps["DCA"]["molar_mass"])
    assert ratio == pytest.approx(3.72, abs=0.01)


def test_effluent_cooler_and_separator_share_one_flash(flow):
    spec = importlib.util.spec_from_file_location("mca_balance", PROC / "scripts" / "balance.py")
    bal = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bal)
    whole, gas, liquid = (bal.kmol(s) for s in ("S22", "S23", "S24"))
    t, p = bal.val("S22", "temperature"), bal.val("S22", "pressure")
    # the gas V-201 sends out is the flash of S22 with V-201's own HCl partition
    partition = next(s for s in flow["steps"] if s["id"] == "V201")["recovery"]["outlets"]["gas"]["HCL"]
    assert gas["HCL"] / whole["HCL"] == pytest.approx(partition, rel=1e-4)
    vapour = bal.evaporated(whole, t, p, dissolved={"HCL": liquid["HCL"]})
    for cid in ("HAC", "H2O", "MCA", "DCA"):
        assert gas[cid] == pytest.approx(vapour[cid], rel=0.01), cid
    # and E-202 cools S21 to exactly that gas and liquid
    hot = bal.two_phase_enthalpy(bal.kmol("S21"), bal.val("S21", "temperature"), bal.val("S21", "pressure"))
    cold = bal.enthalpy(gas, t, vapour=True) + bal.enthalpy(liquid, t)
    duty = next(s for s in flow["streams"] if s["id"] == "Q7")["state"]["design"]["duty"]["value"]
    assert (hot - cold) / 3600 == pytest.approx(duty, abs=0.2)


def test_design_gives_every_route_its_scale():
    text = (PROC / "DESIGN.md").read_text(encoding="utf-8")
    table = text.split("### Demonstrated scale of the candidate routes")[1].split("\n## ")[0]
    rows = [r.strip("|").split("|") for r in table.splitlines() if r.startswith("| ")][1:]
    assert len(rows) == 8
    for route, _, status in rows:
        assert re.search(r"\*\*[^*]*(demonstrated|unverified)[^*]*\*\*", status), route


def test_links_to_producers_and_from_glycine():
    links = _load(PROC / "lca" / "mappings.yaml")["exchanges"]
    for key, producer in (("feed:HACF", "acetic-acid-1"), ("feed:AANF", "acetic-anhydride-1"),
                          ("feed:CL2F", "chlor-alkali-1"), ("feed:H2F", "hydrogen-1")):
        assert links[key]["dataset"]["path"] == f"processes/{producer}/lca/dataset.yaml"
    shares = _load(PROC / "lca" / "lca.yaml")["allocation"]["shares"]
    assert shares == {"MCAP": 1.0, "HCLAQ": 0.0}
    glycine = KIT / "processes" / "glycine-1"
    feed = _load(glycine / "lca" / "mappings.yaml")["exchanges"]["feed:MCAF"]
    assert feed["dataset"] == {"path": "processes/chloroacetic-acid-1/lca/dataset.yaml", "product": "product:MCAP"}
    taken = next(s for s in _load(glycine / "process" / "flowsheet.yaml")["streams"] if s["from"].startswith("MCAF."))
    comp = taken["state"]["design"]["composition"]
    assert comp["basis"] == "mass_fraction"
    assert max(comp["values"].values()) == pytest.approx(0.75)
