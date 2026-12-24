"""phosphorus-pentasulfide-1 (#1457): stoichiometry, balances and reaction heat, recomputed.

Fast, without core. The flows are read from process/flowsheet.yaml and the LCA inventory and
checked with this module's own atomic weights and enthalpies, not with scripts/balance.py's:

- the feeds are 0.279 kg P and 0.721 kg S per kg of P4S10 made, and what is made is the product
  plus the residue, the off-spec product and the vapour in the vent;
- mass, phosphorus and sulfur close over the plant and over every step to 0.1 % or better;
- the heat rejected by the condenser equals the enthalpy released from the molten feeds to the
  liquid product (US Bureau of Mines Bulletin 689, NIST-JANAF), independent of vapour data;
- the electricity build-up of DESIGN.md D-008 is the sum of the flowsheet's powers;
- the README and DESIGN name the hazards the issue asks for.
"""

from __future__ import annotations

import csv
import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "phosphorus-pentasulfide-1"

P, S, H, O, NA = 30.974, 32.06, 1.008, 15.999, 22.990
M_P4S10 = 4 * P + 10 * S
#: mass fraction of phosphorus and sulfur in each component that carries them
P_IN = {"P4": 1.0, "P4S10": 4 * P / M_P4S10, "Na2HPO4": P / (2 * NA + H + P + 4 * O)}
S_IN = {"S8": 1.0, "P4S10": 10 * S / M_P4S10, "NaHS": S / (NA + H + S), "H2S": S / (2 * H + S)}
CAL = 4.184


@pytest.fixture(scope="module")
def flowsheet():
    return yaml.safe_load((PROCESS / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def flows(flowsheet):
    """Component flows of every material stream, kg/h."""
    out = {}
    for s in flowsheet["streams"]:
        if s.get("kind") != "energy":
            st = s["state"]["design"]
            out[s["id"]] = {c: x * st["flow"]["value"] for c, x in st["composition"]["values"].items()}
    return out


@pytest.fixture(scope="module")
def duties(flowsheet):
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in flowsheet["streams"] if s.get("kind") == "energy"}


def _ends(flowsheet, ids, side):
    return [s["id"] for s in flowsheet["streams"] if s.get("kind") != "energy" and s[side].split(".")[0] in ids]


def _balances(flows, inlets, outlets):
    for name, share in (("mass", None), ("P", P_IN), ("S", S_IN)):
        def amount(ids, share=share):
            return sum(v * (1.0 if share is None else share.get(c, 0.0)) for i in ids for c, v in flows[i].items())
        yield name, amount(inlets), amount(outlets)


def test_feeds_are_stoichiometric_with_the_stated_losses(flowsheet, flows):
    made = sum(flows[i]["P4S10"] for i in ("S17", "S6", "S18", "S9"))
    assert flows["S1"]["P4"] / made == pytest.approx(4 * P / M_P4S10, rel=1e-5) == pytest.approx(0.279, abs=5e-4)
    assert flows["S3"]["S8"] / made == pytest.approx(10 * S / M_P4S10, rel=1e-5) == pytest.approx(0.721, abs=5e-4)
    # losses are explicit and small, but not zero
    product = flows["S17"]["P4S10"]
    for sid in ("S6", "S18", "S9"):
        assert 1e-4 < flows[sid]["P4S10"] / product < 5e-3, sid


def test_plant_balances_close(flowsheet, flows):
    feeds = _ends(flowsheet, {f["id"] for f in flowsheet["feeds"]}, "from")
    outs = _ends(flowsheet, {p["id"] for p in flowsheet["products"]}, "to")
    assert len(feeds) == 6 and len(outs) == 5
    for name, x, y in _balances(flows, feeds, outs):
        assert y == pytest.approx(x, rel=1e-5), name


def test_step_balances_close(flowsheet, flows):
    for step in flowsheet["steps"]:
        for name, x, y in _balances(flows, _ends(flowsheet, {step["id"]}, "to"), _ends(flowsheet, {step["id"]}, "from")):
            assert y == pytest.approx(x, rel=1e-5, abs=1e-6), (step["id"], name)


def test_condenser_heat_is_the_reaction_heat(flows, duties):
    """Bulletin 689, p. 237-238, and JANAF P-004, S-001; the vapour's enthalpy cancels out."""
    t = 335 + 273.15
    liquid = (-90.700 + 141.457e-3 * t - 48.745) * CAL                         # kJ/mol P4S10 at 335 C
    phosphorus = 4 * (1.119 + 0.026326 * (333.15 - 317.3))                      # 60 C
    sulfur = 10 * (4.639 + (413.15 - 400.0) / 32.02 * (5.737 - 4.639))          # 140 C
    released = phosphorus + sulfur - liquid
    assert released == pytest.approx(280.5, abs=0.5)
    n = flows["S1"]["P4"] / (4 * P)                                              # kmol/h
    condenser = duties["Q1"] - duties["W4"]                                      # less the loop fan
    # what is left over: heating the nitrogen sweep, vapour and residue leaving hot (under 1 %)
    assert condenser == pytest.approx(n * released / 3.6, rel=0.01)
    # the reaction heat is exothermic at 298 K from the elements, the value DESIGN.md states
    assert -90.700 * CAL == pytest.approx(-379.5, abs=0.05)


def test_flowsheet_is_the_balance_scripts_result(flows, duties):
    spec = importlib.util.spec_from_file_location("p4s10_balance", PROCESS / "scripts" / "balance.py")
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    r = b.solve()
    for sid, comp in flows.items():
        assert sum(comp.values()) == pytest.approx(sum(r["streams"][sid].values()), rel=1e-5), sid
    for sid, kw in duties.items():
        assert kw == pytest.approx(r["duties"][sid], rel=1e-5), sid
    # a positive heat of vaporisation: the reason a published enthalpy of formation was rejected (D-006)
    assert r["info"]["dh_vap"] > 0


def test_electricity_by_group_and_inventory(flows, duties):
    product = flows["S17"]["P4S10"]
    power = sum(v for k, v in duties.items() if k.startswith("W")) / product
    text = (PROCESS / "DESIGN.md").read_text(encoding="utf-8").split("## D-008")[1].split("## D-009")[0]
    groups = [float(x) for x in re.findall(r"^\| [a-z][^|]*\| (0\.\d+) \|", text, re.M)]
    assert len(groups) == 6
    assert sum(groups) == pytest.approx(power, abs=1e-4)
    with (PROCESS / "lca" / "inventory.csv").open(encoding="utf-8", newline="") as fh:
        assert any("feed:POWER" in row and any(re.fullmatch(r"0\.063\d*", c) for c in row) for row in csv.reader(fh))


@pytest.mark.parametrize("rel", ["README.md", "DESIGN.md"])
def test_hazards_are_named(rel):
    text = " ".join((PROCESS / rel).read_text(encoding="utf-8").lower().split())
    for word in ("ignites by itself", "hydrogen sulfide", "explosive"):
        assert word in text, (rel, word)


def test_registered_as_an_unreviewed_public_concept():
    doc = yaml.safe_load((PROCESS / "process.yaml").read_text(encoding="utf-8"))
    assert doc["maturity"] == "concept" and doc["validation"]["status"] == "unreviewed"
    assert doc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
