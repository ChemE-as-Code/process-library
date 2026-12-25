"""benzoic-acid-1 (#870): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, duties and temperatures from
scripts/balance.py) are read as YAML and the statements of DESIGN.md, README.md, process.yaml and
lca/ are checked against them:

- the design specifications hold (75 kt/a, 4 mol% oxygen in the vent);
- mass and the elements C, H and O close over the plant;
- the plant stays at the patent figures it is set to, and toluene stays above the stoichiometric
  0.754 kg/kg by the losses DESIGN.md lists;
- the specific consumptions the documents state follow from the streams and the LCI dataset;
- the LCI has one product, links its producer, and benzoyl-chloride-1 has not pinned another one;
- the entry claims no more than concept, unreviewed, and no simulator run.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "benzoic-acid-1"
HOURS = 8000
# atoms of C, H and O per molecule
ATOMS = {
    "TOL": (7, 8, 0), "BAL": (7, 6, 1), "BZOH": (7, 8, 1), "BA": (7, 6, 2), "BB": (14, 12, 2),
    "H2O": (0, 2, 1), "O2": (0, 0, 2), "N2": (0, 0, 0), "CO2": (1, 0, 2), "CO": (1, 0, 1),
}
FEEDS, PRODUCTS = ("S1", "S3"), ("S8", "S12", "S18", "S19")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def molar_mass() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def kmol(streams, molar_mass) -> dict[str, dict[str, float]]:
    out = {}
    for sid, state in streams.items():
        if "flow" not in state:
            continue
        x = state["composition"]["values"]
        assert state["composition"]["basis"] == "mole_fraction"
        total = state["flow"]["value"] / sum(v * molar_mass[c] for c, v in x.items())
        out[sid] = {c: total * v for c, v in x.items()}
    return out


def _flow(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def _duty(streams, *ids: str) -> float:
    return sum(streams[i]["duty"]["value"] for i in ids)


def test_the_design_specifications_hold(streams, kmol):
    assert _flow(streams, "S19") * HOURS / 1000 == pytest.approx(75000, rel=1e-4)
    vent = kmol["S7"]
    assert vent["O2"] / sum(vent.values()) == pytest.approx(0.04, abs=1e-5)


def test_mass_and_elements_close(streams, kmol):
    assert sum(_flow(streams, s) for s in FEEDS) == pytest.approx(sum(_flow(streams, s) for s in PRODUCTS), rel=1e-5)
    for i in range(3):
        fed, left = (sum(n * ATOMS[c][i] for s in ids for c, n in kmol[s].items()) for ids in (FEEDS, PRODUCTS))
        assert fed == pytest.approx(left, rel=1e-4)


def test_the_plant_stays_at_its_patent_figures(streams, kmol, molar_mass):
    # US 4,339,599 A: 909 mol of acid per 1000 mol of toluene, cobalt without manganese
    recovered = 1000 * kmol["S19"]["BA"] / kmol["S1"]["TOL"]
    assert recovered == pytest.approx(909, rel=0.01)
    assert recovered == pytest.approx(902.5, abs=0.1)
    # US 4,578,511 A: 25 to 35 % acid and about 2 % benzaldehyde in the reactor liquid
    crude = {c: n * molar_mass[c] / _flow(streams, "S9") for c, n in kmol["S9"].items()}
    assert 0.25 < crude["BA"] < 0.35
    assert crude["BAL"] == pytest.approx(0.02, abs=0.003)
    # the technical grade of the design basis
    assert kmol["S19"]["BA"] * molar_mass["BA"] / _flow(streams, "S19") >= 0.995


def test_the_toluene_losses_add_up(kmol):
    """DESIGN.md D-004: where 1000 mol of toluene go."""
    k = 1000 / kmol["S1"]["TOL"]
    burnt_per_pass = sum(r["conversion"]["value"] for r in _load("process/reactions.yaml")["reactions"] if r["id"] in ("OX5", "OX6"))
    parts = {
        "902.5 product acid": kmol["S19"]["BA"] * k,
        "44.6 high boilers in the tar": 2 * kmol["S18"]["BB"] * k,
        "4.4 high boilers in the product": 2 * kmol["S19"]["BB"] * k,
        "19.8 vent": kmol["S7"]["TOL"] * k,
        "17.5 acid in the tar": kmol["S18"]["BA"] * k,
        "10.5 burnt": burnt_per_pass * kmol["S5"]["TOL"] * k,
    }
    design = _text("DESIGN.md")
    for words, value in parts.items():
        assert float(words.split()[0]) == pytest.approx(value, abs=0.06), words
        assert words in design, words
    assert sum(parts.values()) == pytest.approx(1000 - 0.6, abs=0.1)


def test_the_stated_consumptions_follow_from_the_streams(streams, kmol, molar_mass):
    acid = _flow(streams, "S19")
    toluene = _flow(streams, "S1") / acid
    assert toluene > molar_mass["TOL"] / molar_mass["BA"] == pytest.approx(0.7545, abs=1e-4)
    stated = {
        "0.832": toluene,
        "2.23": _flow(streams, "S3") / acid,
        "0.062": _flow(streams, "S18") / acid,
        "0.163": _flow(streams, "S8") / acid,
        "0.084": kmol["S12"]["CO2"] * molar_mass["CO2"] / acid,
        "0.266": _duty(streams, "Q7", "Q9") / acid,
        "0.160": _duty(streams, "P1", "P2") / acid,
        "0.043": _duty(streams, "Q5") / acid,
        "2.05": _duty(streams, "Q1", "Q4", "Q6", "Q8", "Q10", "Q11", "Q12") / acid,
    }
    manifest = _text("process.yaml")
    for words, value in stated.items():
        assert float(words) == pytest.approx(value, abs=0.51 * 10 ** -len(words.split(".")[1])), words
        assert words in manifest, words
    for words in ("0.832 kg toluene", "0.266 kWh HP steam", "0.160 kWh electricity", "0.062 kg tar"):
        assert words in _text("README.md"), words


def test_the_lci_dataset_is_the_flowsheets_and_has_one_product(streams):
    dataset = _load("lca/dataset.yaml")
    amounts = {e["key"]: e["amount"] for e in dataset["exchanges"]}
    acid = amounts["product:BAF"]
    assert amounts["feed:TOLF"] / acid == pytest.approx(_flow(streams, "S1") / _flow(streams, "S19"), rel=1e-4)
    assert amounts["feed:HPS"] / acid == pytest.approx(_duty(streams, "Q7", "Q9") / _flow(streams, "S19"), rel=1e-4)
    outputs = _load("process.yaml")["chemistry"]["outputs"]
    assert [o["chemical"] for o in outputs if o["role"] in ("main-product", "co-product")] == ["benzoic-acid"]


def test_the_spent_catalyst_leaves_and_the_mass_closes_with_it(streams):
    """D-007, D-008: the cobalt acetate is outside the flowsheet, so the LCI must let it out again."""
    exchanges = {e["key"]: e for e in _load("lca/dataset.yaml")["exchanges"]}
    fed, spent = exchanges["consumable:cobalt-acetate"], exchanges["disposal:consumable.cobalt-acetate"]
    # 80 ppm(wt) Co in the oxidiser's liquid feed, as cobalt(II) acetate tetrahydrate
    assert fed["amount"] == pytest.approx(_flow(streams, "S5") * 80e-6 / (58.933 / 249.08), rel=0.005)
    assert (fed["type"], spent["type"], fed["unit"], spent["unit"]) == ("input", "output", "kg", "kg")
    assert spent["amount"] == pytest.approx(fed["amount"], rel=1e-9)
    assert spent["treatment"]["kind"] == "waste" and "incineration" in spent["treatment"]["route"]
    # the tar is the organics of S18 only: the catalyst is counted once
    tar = exchanges["product:TAR"]["amount"]
    assert tar == pytest.approx(_flow(streams, "S18"), abs=0.01)
    # every kg exchange of the dataset, the stack by its emissions
    kg = {k: e for k, e in exchanges.items() if e["unit"] == "kg" and k != "product:STACK"}
    entering = sum(e["amount"] for e in kg.values() if e["type"] == "input")
    leaving = sum(e["amount"] for e in kg.values() if e["type"] != "input")
    assert entering == pytest.approx(leaving, abs=0.5)
    # the tolerance is tight enough to miss the catalyst if it did not leave
    assert abs(entering - (leaving - spent["amount"])) > 0.5
    # DESIGN.md states both closures and what goes to the incinerator
    flowsheet = sum(_flow(streams, s) for s in FEEDS)
    design = _text("DESIGN.md")
    for words, value in {
        "28 737.5 kg/h in and out": flowsheet,
        "28 747.5 kg/h in and out": flowsheet + fed["amount"],
        "591.53 kg/h go to the incinerator": tar + spent["amount"],
    }.items():
        assert float(words.split(" kg/h")[0].replace(" ", "")) == pytest.approx(value, abs=0.06), words
        assert words in design, words
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["disposal:consumable.cobalt-acetate"]["use"] == "incineration-c15"


def test_the_lci_links():
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:TOLF"]["dataset"] == {"path": "processes/btx-1/lca/dataset.yaml", "product": "product:TOLUENE"}
    # benzoyl-chloride-1 links by the slug: no override of its own points feed:BA elsewhere
    consumer = yaml.safe_load((KIT / "processes/benzoyl-chloride-1/lca/mappings.yaml").read_text(encoding="utf-8"))
    assert "feed:BA" not in (consumer.get("exchanges") or {})


def test_the_claims_stay_honest():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert not (PROCESS / "process" / "simulation-run.json").exists()
    assert "No process simulator was run" in _text("DESIGN.md")
