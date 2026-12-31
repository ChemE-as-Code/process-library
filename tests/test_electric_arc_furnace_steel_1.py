"""electric-arc-furnace-steel-1 (#1820): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, energy streams given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- 125 t/h of cast steel; the total, iron and carbon balances of the shop close within 1 %;
- the direct CO2 of the inventory is the carbon balance's;
- scrap, oxygen, slag, dust, CO2 and electricity inside the BREF's Table 8.1 ranges (DESIGN.md D-012);
- slag and dust have a stated treatment, and the exchanges without a link are listed gaps;
- the electric furnace route of every exported crude steel market is a proxy to this process, with a
  reason; the planned ones (Saudi Arabia, Egypt) keep a gap; the shares still sum to 1.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
NAME = "electric-arc-furnace-steel-1"
PROCESS = KIT / "processes" / NAME
VM = 22.414

FEEDS = ("S1", "S2", "S3", "S4", "S5", "S6", "S7", "S13", "S14", "S15", "S16", "S23", "S27", "S28")
OUTLETS = ("S21", "S25", "S26", "S29", "S31", "S32")


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def kg(sheet, mw) -> dict[str, dict[str, float]]:
    """kg/h of each component in each material stream."""
    out = {}
    for stream in sheet["streams"]:
        if stream.get("kind") == "energy":
            continue
        state = stream["state"]["design"]
        comp = state["composition"]
        mass = {
            k: float(v) * (mw[k] if comp["basis"] == "mole_fraction" else 1.0)
            for k, v in comp["values"].items()
        }
        total = sum(mass.values())
        out[stream["id"]] = {k: float(state["flow"]["value"]) * v / total for k, v in mass.items()}
    return out


@pytest.fixture(scope="module")
def ls(kg) -> float:
    """t/h of liquid steel to the caster."""
    return sum(kg["S18"].values()) / 1000


@pytest.fixture(scope="module")
def exchanges() -> dict[str, dict]:
    return {e["key"]: e for e in _load("lca/dataset.yaml")["exchanges"]}


def _carbon(stream: dict[str, float], mw: dict[str, float]) -> float:
    return sum(stream.get(c, 0.0) * 12.011 / mw[c] for c in ("C", "CO", "CO2", "CH4", "CACO3"))


def _iron(stream: dict[str, float], mw: dict[str, float]) -> float:
    atoms = {"FE": 1, "FEO": 1, "FE2O3": 2}
    return sum(stream.get(c, 0.0) * n * 55.845 / mw[c] for c, n in atoms.items())


def test_rate_and_boundary_streams(sheet, kg):
    assert sum(kg["S21"].values()) == pytest.approx(125000, rel=1e-4)
    outside = {f["id"] for f in sheet["feeds"]} | {p["id"] for p in sheet["products"]}
    material = [s for s in sheet["streams"] if s.get("kind") != "energy"]
    assert {s["id"] for s in material if s["from"].split(".")[0] in outside} == set(FEEDS)
    assert {s["id"] for s in material if s["to"].split(".")[0] in outside} == set(OUTLETS)


def test_total_iron_and_carbon_balances_close(kg, mw):
    for measure in (lambda s: sum(s.values()), lambda s: _iron(s, mw), lambda s: _carbon(s, mw)):
        fed = sum(measure(kg[s]) for s in FEEDS)
        left = sum(measure(kg[s]) for s in OUTLETS)
        assert left == pytest.approx(fed, rel=1e-4)


def test_direct_co2_is_the_carbon_balance(kg, mw, exchanges):
    cast = sum(kg["S21"].values()) / 1000
    fed = sum(_carbon(kg[s], mw) for s in FEEDS)
    co2 = (fed - _carbon(kg["S21"], mw)) * 44.009 / 12.011 / cast
    assert co2 == pytest.approx(83.6, abs=0.1)
    ratio = exchanges["emission:CO2"]["amount"] / exchanges["product:STEEL"]["amount"]
    assert ratio * 1000 == pytest.approx(co2, rel=1e-3)


def test_inside_the_bref_ranges(sheet, kg, mw, ls):
    """Iron and Steel BREF (EUR 25521 EN), Table 8.1, per t of liquid steel."""
    duty = {
        s["id"]: float(s["state"]["design"]["duty"]["value"])
        for s in sheet["streams"]
        if s.get("kind") == "energy"
    }
    assert set(duty) == {"P1", "P2", "P3", "P4"}
    assert duty["P1"] / ls == pytest.approx(474.7, abs=0.5)
    assert 404 <= sum(duty.values()) / ls <= 748
    assert 1039 <= sum(kg["S1"].values()) / ls <= 1232
    assert 5 <= kg["S7"]["O2"] / mw["O2"] * VM / ls <= 65
    assert 60 <= sum(kg["S11"].values()) / ls <= 270
    assert 10 <= sum(kg["S19"].values()) / ls <= 80
    assert 10 <= sum(kg["S25"].values()) / ls <= 30
    assert 72 <= (kg["S26"]["CO2"] + kg["S29"]["CO2"]) / ls <= 180
    dust = kg["S25"]
    assert 0.21 <= dust["ZNO"] * 65.38 / mw["ZNO"] / sum(dust.values()) <= 0.43
    slag = kg["S11"]
    assert 1.8 <= slag["CAO"] / slag["SIO2"] <= 2.1


def test_residues_have_a_treatment_and_gaps_stay_listed():
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["product:SLAGU"]["use"] == "material-recovery"
    assert mappings["product:DUST"]["use"] == "material-recovery"
    assert mappings["product:SLAGL"]["use"] == "inert-waste-landfill"
    assert {mappings[k]["use"] for k in ("feed:REF", "feed:REFL")} == {"magnesium-oxide"}
    assert not {"use", "dataset"} & set(mappings["emission:PM-EAF"])
    gaps = (PROCESS / "lca" / "gaps.csv").read_text(encoding="utf-8")
    assert ",emission:PM-EAF,missing," in gaps


def test_electric_furnace_routes_are_proxies_to_this_process():
    markets = _load("markets/crude-steel.yaml", KIT)["markets"]
    assert len(markets) == 21
    for market in markets:
        suppliers = market["suppliers"]
        route = [s for s in suppliers if s["technology"] == "electric-furnace"]
        assert len(route) == 1, market["region"]
        assert sum(s["share"]["value"] for s in suppliers) == pytest.approx(1.0, abs=2e-3)
        if market["region"] in ("SA", "EG"):  # the only route: a proxy alone exports no market
            assert market["planned"] and NAME in route[0]["gap"]
            continue
        assert "gap" not in route[0] and "planned" not in market
        assert route[0]["proxy"]["process"] == NAME
        assert "direct reduced iron" in route[0]["proxy"]["reason"]
    shares = {
        m["region"]: s["share"]["value"]
        for m in markets
        for s in m["suppliers"]
        if s["technology"] == "electric-furnace"
    }
    assert (shares["GLO"], shares["CN"], shares["RER"], shares["US"]) == (0.303, 0.106, 0.458, 0.713)


def test_product_and_registration():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    main = [o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product"]
    assert [(o["chemical"], o["inventory_key"]) for o in main] == [("crude-steel", "product:STEEL")]
    entry = next(e for e in _load("coverage.yaml", KIT)["entries"] if e["id"] == "iron-steel")
    assert NAME in [c["process"] for c in entry["covered_by"]]
    bound = [d for d in _load("benchmarks/iron-steel.yaml", KIT)["datasets"] if d["process"] == NAME]
    assert len(bound) == 1
    assert bound[0]["dataset"] == _load("lca/dataset.yaml")["id"]
    assert {"eaf-electricity", "eaf-direct-co2"} <= set(bound[0]["kpis"])
    for form in sorted((KIT / ".github" / "ISSUE_TEMPLATE").glob("[1-4]-*.yml")):
        assert f'- "{NAME}"' in form.read_text(encoding="utf-8")
