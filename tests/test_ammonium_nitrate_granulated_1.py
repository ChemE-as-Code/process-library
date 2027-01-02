"""ammonium-nitrate-granulated-1 (#3133): the folder's stated numbers against its own flowsheet.

Fast and without core: the committed streams are read as YAML. Checked are the elements over the
whole plant, the granulation loop (recycle ratio, oversize, dust return), the concentrations and
the product, the emission levels, the figures stated in process.yaml, README.md and DESIGN.md,
and the LCI links.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ammonium-nitrate-granulated-1"
NM3_PER_KMOL = 22.414
# atoms of N, S (magnesium sulfate) and Al (clay) per molecule
ATOMS = {
    "N": {"NH3": 1, "HNO3": 1, "AN": 2, "N2": 2},
    "S": {"MGS": 1},
    "Al": {"CLY": 2},
}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def kg(streams, mw) -> dict[str, dict[str, float]]:
    """kg/h of each component in each material stream."""
    out = {}
    for sid, state in streams.items():
        if "flow" not in state:
            continue
        flow, comp = state["flow"]["value"], state["composition"]
        values = comp["values"]
        if comp["basis"] == "mole_fraction":
            total = flow / sum(v * mw[c] for c, v in values.items())
            values = {c: total * v * mw[c] for c, v in values.items()}
        else:
            values = {c: flow * v for c, v in values.items()}
        out[sid] = {c: values.get(c, 0.0) for c in mw}
    return out


def _duty(streams, *sids: str) -> float:
    return sum(streams[s]["duty"]["value"] for s in sids)


@pytest.mark.parametrize("element", sorted(ATOMS))
def test_elements_close_over_the_plant(kg, mw, element):
    def atoms(sids):
        return sum(kg[s][c] / mw[c] * n for s in sids for c, n in ATOMS[element].items())

    assert atoms(("S01", "S05", "S41", "S55", "S23")) == pytest.approx(atoms(("S25", "S27", "S35")), rel=1e-4)


def test_mass_closes_over_the_plant(streams):
    def flow(*sids):
        return sum(streams[s]["flow"]["value"] for s in sids)

    assert flow("S01", "S05", "S41", "S55", "S23") == pytest.approx(flow("S25", "S27", "S35"), rel=1e-5)


def test_concentrations_and_product(streams, kg):
    """D-001, D-002, D-005: 76 and 95 wt% solution; 500 kt/a of granules with 34.5 % N."""
    def w(sid, c):
        return kg[sid][c] / sum(kg[sid].values())

    assert w("S13", "AN") == pytest.approx(0.76, abs=2e-4)
    assert w("S17", "AN") == pytest.approx(0.95, abs=2e-4)
    assert streams["S25"]["flow"]["value"] * 8000 == pytest.approx(500e6, rel=1e-4)
    assert w("S25", "AN") == pytest.approx(0.985, abs=5e-4)
    assert w("S25", "MGS") == pytest.approx(0.010, abs=1e-5)
    assert w("S25", "CLY") == pytest.approx(0.002, abs=1e-5)
    assert w("S25", "H2O") == pytest.approx(0.003, abs=1e-4)
    nitrogen = w("S25", "AN") * 28.014 / 80.043
    assert nitrogen == pytest.approx(0.345, abs=5e-4)
    assert 0.335 <= nitrogen <= 0.345  # the BREF's range for AN


def test_granulation_loop(streams, kg):
    """D-007: recycle inside Uhde's 1.5 to 2, oversize 15.1 %, AP-42's dust, 95 % of it returned."""
    def flow(sid):
        return streams[sid]["flow"]["value"]

    product = flow("S25")
    assert flow("S50") / product == pytest.approx(1.75, rel=1e-4)
    assert flow("S52") / flow("S44") == pytest.approx(0.151, rel=1e-4)
    assert flow("S50") == pytest.approx(flow("S53") + flow("S54"), rel=1e-5)
    raw = kg["S48"]["AN"] + kg["S48"]["MGS"]
    assert raw / product * 1000 == pytest.approx(146 + 8.1, abs=0.6)
    assert flow("S51") / raw == pytest.approx(0.95, rel=1e-3)
    # granulation between 100 and 120 degC, below the 160 degC limit of the solution
    assert 373.15 <= streams["S42"]["temperature"]["value"] <= 393.15
    assert streams["S22"]["temperature"]["value"] < 433.15


def test_emissions_to_air(streams, kg, mw):
    """D-007: EFMA's 30 and 50 mg/Nm3 (dry) and its totals of 0.5 and 0.2 kg per t."""
    nm3 = sum(kg["S27"][c] / mw[c] for c in ("N2", "O2")) * NM3_PER_KMOL
    dust, ammonia = kg["S27"]["AN"] + kg["S27"]["MGS"], kg["S27"]["NH3"]
    assert nm3 == pytest.approx(203000, rel=1e-3)
    assert dust * 1e6 / nm3 == pytest.approx(30, abs=0.1)
    assert ammonia * 1e6 / nm3 == pytest.approx(50, abs=0.1)
    tonnes = streams["S25"]["flow"]["value"] / 1000
    assert dust / tonnes == pytest.approx(0.097, abs=5e-4) and dust / tonnes < 0.5
    assert ammonia / tonnes == pytest.approx(0.162, abs=5e-4) and ammonia / tonnes < 0.2
    assert kg["S27"]["CLY"] == 0.0


def test_stated_consumptions(streams):
    product = streams["S25"]["flow"]["value"]
    per_kg = {
        "0.210 kg": streams["S01"]["flow"]["value"] / product,
        "1.292 kg": streams["S05"]["flow"]["value"] / product,
        "0.0115 kg": streams["S41"]["flow"]["value"] / product,
        "0.372 kg": streams["S35"]["flow"]["value"] / product,
        "0.0358 kWh": _duty(streams, "P1", "P2", "P3") / product,
        "0.205 kWh": _duty(streams, "Q05", "Q06", "Q09", "Q12", "Q13") / product,
    }
    manifest = _text("process.yaml")
    for stated, value in per_kg.items():
        number = stated.split()[0]
        assert f"{value:.{len(number) - 2}f}" == number, stated
        assert stated in manifest, stated
    readme = _text("README.md")
    for stated in ("210 kg", "1292 kg", "35.8 kWh", "205 kWh", "97 g", "162 g"):
        assert stated in readme, stated


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table, kW; the steam condenser's and the evaporator's duties split as stated."""
    stated = {"Q03": 7189, "Q04": 6909, "Q11": 4371, "Q14": 368, "Q05": 3054, "Q01": 5440,
              "Q02": 1226, "Q06": 7562, "Q09": 2165, "P1": 891, "P2": 269, "P3": 1080}
    design = _text("DESIGN.md")
    for sid, kw in stated.items():
        assert _duty(streams, sid) == pytest.approx(kw, abs=1.0), sid
        assert f"{kw:,}".replace(",", " ") in design, sid


def test_lci_links_and_manifest():
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:NHF"]["dataset"] == {"path": "processes/ammonia-1/lca/dataset.yaml", "product": "product:NH3"}
    assert links["feed:HNF"]["dataset"] == {"path": "processes/nitric-acid-1/lca/dataset.yaml", "product": "product:ACID"}
    assert "feed:MGF" not in links  # a stated gap (D-010)
    keys = {e["key"] for e in _load("lca/dataset.yaml")["exchanges"]}
    assert {"product:GRAN", "feed:MGF", "emission:AN", "emission:NH3"} <= keys
    assert not any("steam" in k.lower() or k == "feed:MPS" for k in keys)  # no imported steam (D-005)
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
