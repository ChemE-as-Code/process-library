"""delayed-coking-1 (#1501): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the temperatures, duties and
the fuel given by scripts/balance.py) are read as YAML, and the statements the folder makes in
README.md, process.yaml, DESIGN.md and lca/ are checked against them:

- the feed lumps carry the residue's 1.84 wt% S; every reaction is balanced;
- the total mass closes within 0.1 % and C, H and S within 1 % between all feeds and products;
- the heater's fuel covers the heater duty and its CO2 is the fuel's carbon; the air specification;
- the per-t yields of README.md follow from the streams;
- the functional unit and allocation decision (D-009): coke, energy allocation over the five
  products and the exported steam, the link to refinery-distillation-1, and the shared
  petroleum-coke mapping left alone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "delayed-coking-1"
ATOMIC = {"C": 12.011, "H": 1.008, "S": 32.06, "N": 14.007, "O": 15.999, "Ar": 39.948}
COPRODUCTS = {"COKE", "GAS", "NAPH", "LCGO", "HCGO", "STX"}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def flowsheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(flowsheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in flowsheet["streams"] if "state" in s}


def _kg(state: dict, comps, element: str | None = None) -> float:
    """The stream's flow in kg/h, or the mass flow of one element in it."""
    comp, flow = state["composition"], state["flow"]["value"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    if comp["basis"] == "mass_fraction":
        kg = {c: flow * v for c, v in x.items()}
    else:
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        kg = {c: flow * v * comps[c]["molar_mass"] / mw for c, v in x.items()}
    if element is None:
        return sum(kg.values())
    return sum(m / comps[c]["molar_mass"] * _atoms(comps[c]["formula"]).get(element, 0) * ATOMIC[element]
               for c, m in kg.items())


def _boundary(flowsheet) -> tuple[list[str], list[str]]:
    """The ids of the material streams that enter from a feed and leave to a product."""
    feeds = {f["id"] for f in flowsheet["feeds"]}
    products = {p["id"] for p in flowsheet["products"]}
    material = [s for s in flowsheet["streams"] if s.get("kind") != "energy"]
    return ([s["id"] for s in material if s["from"].split(".")[0] in feeds],
            [s["id"] for s in material if s["to"].split(".")[0] in products])


def test_feed_carries_the_residue_sulfur(streams, comps):
    feed = streams["S1"]
    total = _kg(feed, comps)
    assert total == pytest.approx(125000.0)
    assert 100 * _kg(feed, comps, "S") / total == pytest.approx(1.84, abs=0.01)
    assert 100 * _kg(feed, comps, "N") / total == pytest.approx(0.58, abs=0.01)


def test_reactions_are_balanced(comps):
    for r in _load("process/reactions.yaml")["reactions"]:
        net: dict[str, float] = {}
        for c, nu in r["stoichiometry"].items():
            for el, n in _atoms(comps[c]["formula"]).items():
                net[el] = net.get(el, 0) + nu * n
        assert all(abs(v) < 1e-6 for v in net.values()), (r["id"], net)


def test_mass_and_elements_close_over_the_boundary(flowsheet, streams, comps):
    feeds, products = _boundary(flowsheet)
    assert {"S1", "S10", "S28", "S29"} <= set(feeds)
    assert {"S11", "S13", "S23", "S25", "S26", "S27", "S30"} <= set(products)
    for element, tolerance in ((None, 1e-3), ("C", 1e-2), ("H", 1e-2), ("S", 1e-2)):
        into = sum(_kg(streams[s], comps, element) for s in feeds)
        out = sum(_kg(streams[s], comps, element) for s in products)
        assert out == pytest.approx(into, rel=tolerance), element


def test_residue_elements_leave_in_the_five_products(streams, comps):
    """Without water, air and flue gas: a gap here could hide in the total."""
    slate = ("S11", "S26", "S27", "S23", "S25")
    for element in ("C", "S", "N"):
        assert sum(_kg(streams[s], comps, element) for s in slate) == pytest.approx(
            _kg(streams["S1"], comps, element), rel=1e-2), element


def test_heater_fuel_covers_the_duty_and_its_co2_is_the_fuel_carbon(flowsheet, streams, comps):
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in flowsheet["streams"] if s.get("kind") == "energy"}
    fired_kw = _kg(streams["S28"], comps) * 50.01 / 3.6
    assert duty["Q2"] * 3.6 / 125.0 == pytest.approx(1045.3, abs=0.5)
    assert 0.85 < duty["Q2"] / fired_kw < 0.95
    assert duty["Q4"] == pytest.approx(0.02 * fired_kw, rel=0.005)
    flue = streams["S30"]
    assert _kg(flue, comps, "C") == pytest.approx(_kg(streams["S28"], comps, "C"), rel=1e-4)
    assert flue["composition"]["values"]["O2"] == pytest.approx(0.025, abs=1e-4)
    with (PROCESS / "lca" / "inventory.csv").open(encoding="utf-8", newline="") as f:
        assert any("emission:CO2" in row.values() for row in csv.DictReader(f))
    co2 = next(e for e in _load("lca/dataset.yaml")["exchanges"] if e["key"] == "emission:CO2")
    assert co2["amount"] == pytest.approx(_kg(streams["S28"], comps, "C") * 44.009 / 12.011, rel=1e-3)


def test_feed_composition_is_cited_to_the_yield_script(streams):
    """ADR 0027: only a source that starts with the script's path is re-run and compared in CI."""
    assert streams["S1"]["composition"]["source"].startswith("scripts/yields.py:")
    assert 'os.environ.get("BALANCE_OUTPUT")' in (PROCESS / "scripts" / "yields.py").read_text(encoding="utf-8")


def test_pressure_rises_only_across_pumps_and_the_compressor(flowsheet, streams):
    """Every single-inlet pass-through step; the lumped gas plant C301 is documented in D-008."""
    steps = {s["id"]: s for s in flowsheet["steps"]}
    material = [s for s in flowsheet["streams"] if s.get("kind") != "energy"]
    rising = set()
    for sid in steps:
        into = [s["id"] for s in material if s["to"].split(".")[0] == sid]
        out = [s["id"] for s in material if s["from"].split(".")[0] == sid]
        if len(into) == len(out) == 1 and (
            streams[out[0]]["pressure"]["value"] > streams[into[0]]["pressure"]["value"]):
            rising.add(sid)
    assert rising == {"P101", "P201", "P202", "K201"}
    driven = {s["to"].split(".")[0] for s in flowsheet["streams"] if s["from"].startswith("POWER.")}
    assert rising <= driven


def test_water_streams_have_the_phase_of_their_pressure_and_temperature(streams):
    """Steam is not colder, liquid water not hotter, than saturation at the stream's own pressure."""
    iapws = pytest.importorskip("chemicals.iapws")
    phases = {}
    for sid, state in streams.items():
        comp = state.get("composition")
        if comp and {c for c, x in comp["values"].items() if x > 0} == {"H2O"}:
            t, t_sat = state["temperature"]["value"], iapws.iapws95_Tsat(state["pressure"]["value"] * 1e3)
            phases[sid] = state["phase"]["value"]
            assert t >= t_sat if phases[sid] == "vapor" else t <= t_sat, (sid, phases[sid], t, t_sat)
    assert phases == {"S4": "vapor", "S7": "vapor", "S15": "vapor", "S12": "vapor",
                      "S10": "liquid", "S13": "liquid", "S14": "liquid", "S21": "liquid"}


def test_quench_ends_at_saturation_at_the_pressure_of_its_steam(flowsheet, streams, comps):
    """D-006: the heat of the coke and the drum steel that evaporates the quench water counts down to the
    boiling point at the pressure of S12, 393.4 K at 200 kPa(a), not at 1 atm (373 K, 5 % more steam)."""
    iapws = pytest.importorskip("chemicals.iapws")
    t_end = iapws.iapws95_Tsat(streams["S12"]["pressure"]["value"] * 1e3)

    def coke_kw(t: float) -> float:
        """Heat of the hot coke S9 above t, by the heat capacities of materials.yaml."""
        coke, t_hot = streams["S9"], streams["S9"]["temperature"]["value"]
        x = {c: v for c, v in coke["composition"]["values"].items() if v > 0}
        kmol_h = coke["flow"]["value"] / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        heat = sum(v * a / (k + 1) * (t_hot ** (k + 1) - t ** (k + 1))
                   for c, v in x.items() for k, a in enumerate(comps[c]["ideal_gas"]["cp_R"]))
        return kmol_h * 8.314462618 * heat / 3600.0

    def h(sid: str) -> float:
        """kJ/kg of a water stream, IAPWS-95."""
        t, p = (streams[sid][k]["value"] for k in ("temperature", "pressure"))
        return iapws.iapws95_properties(t, p * 1e3)[3] / 1000.0

    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in flowsheet["streams"] if s.get("kind") == "energy"}
    assert duty["Q14"] == pytest.approx(0.15 * coke_kw(t_end), rel=1e-3)
    evaporated = 1.15 * coke_kw(t_end) * 3600.0 / (h("S12") - h("S10"))
    assert streams["S12"]["flow"]["value"] == pytest.approx(evaporated, rel=2e-3)
    assert duty["Q6"] == pytest.approx(evaporated * (h("S12") - h("S14")) / 3600.0, rel=2e-3)
    assert streams["S10"]["flow"]["value"] == pytest.approx(
        streams["S12"]["flow"]["value"] + streams["S13"]["flow"]["value"], rel=1e-4)


@pytest.mark.parametrize("draw,pumped,power,cooler,step", [("S22", "S32", "P5", "Q11", "E202"),
                                                           ("S24", "S33", "P6", "Q12", "E203")])
def test_rundown_pump_power(flowsheet, streams, comps, draw, pumped, power, cooler, step):
    """D-008: hydraulic power at 750 kg/m3, 70 % pump and 95 % motor efficiency."""
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in flowsheet["streams"] if s.get("kind") == "energy"}
    rise = streams[pumped]["pressure"]["value"] - streams[draw]["pressure"]["value"]
    assert duty[power] == pytest.approx(_kg(streams[draw], comps) / 750.0 * rise / 3600.0 / 0.70 / 0.95, abs=0.06)
    ends = {s["id"]: (s["from"], s["to"]) for s in flowsheet["streams"]}
    assert ends[pumped][1] == f"{step}.in" and ends[cooler][0] == f"{step}.heat"


@pytest.mark.parametrize("sid,per_t", [("S11", 252.3), ("S26", 89.5), ("S27", 162.9), ("S23", 187.0),
                                       ("S25", 308.3), ("S10", 69.65), ("S12", 41.6), ("S13", 28.0), ("S28", 23.24)])
def test_readme_yields_follow_the_streams(streams, comps, sid, per_t):
    assert _kg(streams[sid], comps) / 125.0 == pytest.approx(per_t, abs=0.06)


def test_liquid_yield_comparison_of_d004(streams, comps):
    """C5+ liquid on fresh residue against SRC-3 slide 15, interpolated to 19.0 wt% carbon residue."""
    liquid = 100 * sum(_kg(streams[s], comps) for s in ("S27", "S23", "S25")) / _kg(streams["S1"], comps)
    assert liquid == pytest.approx(65.8, abs=0.05)
    # C4 and lighter stay out of the liquid, C5+ out of the gas
    carbon = {s: [_atoms(comps[c]["formula"]).get("C", 0) for c, v in streams[s]["composition"]["values"].items() if v > 1e-6]
              for s in ("S26", "S27", "S23", "S25")}
    assert max(carbon["S26"]) <= 4 and "H2S" not in {c for s in ("S27", "S23", "S25")
                                                     for c, v in streams[s]["composition"]["values"].items() if v > 1e-6}
    share = (19.0 - 15.43) / (22.96 - 15.43)
    conventional, conoco = 69.9 + share * (59.5 - 69.9), 71.6 + share * (60.6 - 71.6)
    design = _text("DESIGN.md")
    assert f"| 15 | {conventional:.1f} | {liquid - conventional:+.1f} |" in design
    assert f"| 15 | {conoco:.1f} | {liquid - conoco:+.1f} |" in design


def test_functional_unit_allocation_and_links():
    lca = _load("lca/lca.yaml")
    assert lca["functional_unit"]["product"] == "COKE"
    assert lca["allocation"]["method"] == "energy"
    assert set(lca["allocation"]["coproducts"]) == COPRODUCTS
    outputs = _load("process.yaml")["chemistry"]["outputs"]
    keyed = {o["inventory_key"] for o in outputs if o["role"] in ("main-product", "co-product") and "inventory_key" in o}
    assert keyed == {"product:NAPH", "product:LCGO", "product:HCGO"}
    target = _load("lca/mappings.yaml")["exchanges"]["feed:VR"]["dataset"]
    assert target["path"] == "processes/refinery-distillation-1/lca/dataset.yaml"
    assert any(e["key"] == target["product"] for e in _load(target["path"], KIT)["exchanges"])


def test_energy_shares_sum_to_one_and_match_the_readme():
    energy = {k: p["energy"] for k, p in _load("lca/lca.yaml")["allocation"]["properties"].items()}
    amount = {e["key"].removeprefix("product:"): e["amount"] for e in _load("lca/dataset.yaml")["exchanges"]
              if e["key"].removeprefix("product:") in COPRODUCTS}
    assert set(amount) == set(energy) == COPRODUCTS
    total = sum(energy[k] * amount[k] for k in energy)
    shares = {k: energy[k] * amount[k] / total for k in energy}
    assert shares["COKE"] == pytest.approx(0.198, abs=0.0006)
    stated = re.search(r"\(`lca.yaml`, `results.md`\): (.+?)\. The functional", _text("lca/README.md")).group(1)
    printed = {k: float(v) for k, v in re.findall(r"(\w+) ([\d.]+) %", stated)}
    assert set(printed) == COPRODUCTS
    assert sum(printed.values()) == pytest.approx(100.0, abs=0.3)
    assert all(printed[k] == pytest.approx(100 * shares[k], abs=0.06) for k in shares)


def test_shared_petroleum_coke_mapping_is_not_re_pointed():
    shared = _load("lci/mappings.yaml", KIT)
    assert shared["allocation"]["delayed-coking-1"]["method"] == "energy"
    users = [e for e in _entries(shared, "petroleum-coke")]
    assert users and all(e["open"]["activity"] == "petroleum-coke-supply" for e in users)


def _entries(node, name):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == name and isinstance(v, dict) and "open" in v:
                yield v
            yield from _entries(v, name)


#: material streams that are no pipe (D-011): inside an item, solids, air and flue gas of the heater
NO_LINE = {"S6", "S31", "S9", "S11", "S13", "S29", "S30"}


def test_line_list_follows_the_flowsheet(flowsheet):
    """D-011: one line per piped stream, between the equipment of the steps the stream connects."""
    items = {e["TagName"]: e["id"] for e in _load("equipment/equipment-list.yaml")["equipment"]}
    ends = {s["id"]: items[s["links"][0]["ref"]] for s in flowsheet["steps"] if s.get("links")}
    ends["M101"] = items["F-101"]  # velocity steam injection into the coil
    material = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    lines = _load("piping/line-list.yaml")["lines"]
    assert len({ln["id"] for ln in lines}) == len({ln["LineNumber"] for ln in lines}) == len(lines) == 28
    by_stream = {ln["note"].split()[0]: ln for ln in lines if ln["note"].startswith("S")}
    assert set(by_stream) == set(material) - NO_LINE
    for sid, line in by_stream.items():
        assert line["LineNumber"].endswith(f"-{100 + int(sid[1:])}"), sid
        start, end = (ends.get(material[sid][k].split(".")[0], "battery_limit") for k in ("from", "to"))
        if sid == "S12":  # the quench steam leaves the drum; the flowsheet has the quench in step X102
            start = items["R-101A/B"]
        assert (line["from"], line["to"]) == (start, end), sid
    # the decoking pump, which the flowsheet shows by its power only
    assert [(ln["from"], ln["to"]) for ln in lines if ln["note"].startswith("P3")] == [
        (items["X-102"], items["P-301"]), (items["P-301"], items["R-101A/B"])]
    # every listed item is on a line
    assert {ln[k] for ln in lines for k in ("from", "to")} - {"battery_limit"} == set(items.values())


def test_instrument_list_refers_to_listed_lines_streams_and_equipment(flowsheet):
    instruments = _load("control/instrument-list.yaml")["instruments"]
    tags = {i["tag"] for i in instruments}
    assert len({i["id"] for i in instruments}) == len(tags) == len(instruments) == 52
    assert all(i["id"] == "in_" + i["tag"].lower().replace("-", "_") and i["service"] for i in instruments)
    lines = {ln["LineNumber"] for ln in _load("piping/line-list.yaml")["lines"]}
    equipment = {e["TagName"].removesuffix("A/B") for e in _load("equipment/equipment-list.yaml")["equipment"]}
    streams = {s["id"] for s in flowsheet["streams"]}
    for i in instruments:
        text = f"{i['service']} {i['note']}"
        assert set(re.findall(r"\b[A-Z]{2}-\d{3}\b", text)) <= lines | tags, i["tag"]
        assert set(re.findall(r"\b[A-Z]-\d{3}\b", text)) - {f"D-{n:03}" for n in range(1, 12)} <= equipment, i["tag"]
        assert set(re.findall(r"\b[SQP]\d{1,2}\b", text)) <= streams, i["tag"]
    # trips are proposals for the HAZOP: none is entered as an interlock
    assert sum(i["note"].startswith("TRIP candidate") for i in instruments) == 7
    assert _load("control/cause-effect.yaml")["interlocks"] == []


def test_requires_core_1_17_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.17"
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert "Needs cheme-as-code 1.17" in _text("process.yaml")
