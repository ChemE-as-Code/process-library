"""Independent boundary and interface checks for #1455."""
import runpy
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes"
PLANT = ROOT / "phosphoric-acid-purified-1"
DATA = runpy.run_path(str(PLANT / "scripts/balance.py"))["balance"]()


def mass(tag, component):
    return DATA[tag]["flow"] * DATA[tag]["composition"][component]


def test_merchant_interface():
    upstream = ROOT / "phosphoric-acid-1/process"
    streams = yaml.safe_load((upstream / "flowsheet.yaml").read_text())["streams"]
    assay = next(s for s in streams if s["id"] == "S33")["state"]["design"]["composition"]
    assert assay["basis"] == "mole_fraction"
    components = yaml.safe_load((upstream / "materials.yaml").read_text())["components"]
    weights = {c["id"]: c["molar_mass"] * assay["values"][c["id"]] for c in components}
    fraction = weights["H3PO4"] / sum(weights.values())
    assert fraction == pytest.approx(DATA["Feed"]["composition"]["H3PO4"], abs=1e-5)
    assert fraction * 141.943 / (2 * 97.994) == pytest.approx(0.54, abs=1e-4)
    link = yaml.safe_load((PLANT / "lca/mappings.yaml").read_text())["exchanges"]["feed:MGA"]
    assert link["dataset"] == dict(path="processes/phosphoric-acid-1/lca/dataset.yaml",
                                   product="product:MGA")


def test_closure_and_recovery():
    feeds = ["Feed", "Makeup", "Wash", "Strip"]
    products = ["Acid", "Return", "Reject", "Drain", "Purge", "Condensate"]
    for component in DATA["Feed"]["composition"]:
        assert sum(mass(s, component) for s in feeds) == pytest.approx(
            sum(mass(s, component) for s in products), abs=1e-7)
    for tag, share in [("Acid", .70), ("Return", .30)]:
        assert mass(tag, "H3PO4") == pytest.approx(share * mass("Feed", "H3PO4"))
    assert mass("Recycle", "MIBK") + mass("Makeup", "MIBK") == pytest.approx(
        mass("Loaded", "MIBK") + mass("Bottom", "MIBK"))
    assert DATA["Acid"]["composition"]["H3PO4"] == pytest.approx(.85)
    assert DATA["Qev"]["duty"] * 3600 >= mass("Condensate", "H2O") * 2300
    assert DATA["Qrec"]["duty"] > 0 and DATA["Qstrip"]["duty"] > 0
    solution = DATA["Acid"]["composition"]
    assert solution["H2SIF6"] * (6 * 18.998 / 144.089) * 1e6 <= 10
    assert mass("Loaded", "H2SO4") / mass("Clean", "H2SO4") == pytest.approx(
        71 * 266e-6 / (13 * .0026))
    assert solution["H2SO4"] * (96.056 / 98.072) * 1e6 == pytest.approx(1720, abs=1)

    # A boundary total alone could hide compensating errors around the recycle.
    sheet = yaml.safe_load((PLANT / "process/flowsheet.yaml").read_text())
    for step in sheet["steps"]:
        for component in solution:
            residual = 0.0
            for stream in sheet["streams"]:
                if stream.get("kind") == "energy":
                    continue
                for port, sign in [("from", -1), ("to", 1)]:
                    if stream[port].split(".")[0] == step["id"]:
                        residual += sign * mass(stream["id"], component)
            assert residual == pytest.approx(0, abs=1e-7), (step["id"], component)


def test_solvent_losses_and_heat():
    for tag in ("Bottom", "Weak"):
        assert DATA[tag]["composition"]["MIBK"] == pytest.approx(.015)
    assert mass("Return", "MIBK") == pytest.approx(62.07, abs=.01)
    assert mass("Purge", "MIBK") == pytest.approx(9.707)
    assert mass("Makeup", "MIBK") == pytest.approx(71.78, abs=.01)
    assert mass("Heads", "MIBK") == pytest.approx(mass("Weak", "MIBK"))
    assert DATA["Qstrip"]["duty"] == pytest.approx(
        (100 * 2300 + mass("Weak", "MIBK") * 350) * 1.25 / 3600)


def test_flowsheet_matches_balance():
    sheet = yaml.safe_load((PLANT / "process/flowsheet.yaml").read_text())
    for stream in sheet["streams"]:
        state = stream["state"]["design"]
        for key, value in DATA[stream["id"]].items():
            field = "values" if key == "composition" else "value"
            assert state[key][field] == pytest.approx(value)
