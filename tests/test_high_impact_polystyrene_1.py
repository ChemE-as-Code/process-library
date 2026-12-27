"""high-impact-polystyrene-1 (#1515): the folder's stated numbers against its own flowsheet.

Without core: the flowsheet's streams are read as YAML and the statements of DESIGN.md, README.md
and process.yaml are checked against them: the specs, the product's composition, the C, H, O and
mass balance, the reactors' heat balances, the losses, the energy and its comparison with
polystyrene-1, the balance script, the library links, the registry identity and the benchmarks.
"""

from __future__ import annotations

import csv
import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "high-impact-polystyrene-1"
ATOMS = {"C": 12.011, "H": 1.008, "O": 15.999}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def kg(streams, materials) -> dict[str, dict[str, float]]:
    """Component mass flows, kg/h, of every material stream."""
    out = {}
    for sid, state in streams.items():
        if "flow" not in state:
            continue
        comp = state["composition"]
        weight = {k: v * (1 if comp["basis"] == "mass_fraction" else materials[k]["molar_mass"])
                  for k, v in comp["values"].items()}
        out[sid] = {k: state["flow"]["value"] * w / sum(weight.values()) for k, w in weight.items()}
    return out


def _duty(streams: dict, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def _elements(stream: dict[str, float], materials: dict) -> dict[str, float]:
    out = dict.fromkeys(ATOMS, 0.0)
    for k, m in stream.items():
        for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", materials[k]["formula"]):
            out[el] += m / materials[k]["molar_mass"] * int(n or 1) * ATOMS[el]
    return out


def test_specs_and_product_composition(kg):
    pellets = kg["S18"]
    total = sum(pellets.values())
    assert total * 8000 / 1000 == pytest.approx(60_000, rel=1e-4)
    share = {k: v / total for k, v in pellets.items()}
    assert share["PBD"] == pytest.approx(0.07, abs=1e-5)
    assert share["MO"] == pytest.approx(0.02, abs=1e-5)
    assert share["AO"] == pytest.approx(0.003, abs=1e-5)
    assert round(100 * share["PS"], 2) == 90.64 and "90.64 wt% polystyrene" in _text("DESIGN.md")
    assert round(1e6 * (share["STY"] + share["EB"])) == 568 and "568 ppm" in _text("DESIGN.md")
    assert kg["S7"]["EB"] / sum(kg["S7"].values()) == pytest.approx(0.07, abs=1e-5)


def test_c_h_o_and_mass_close_within_a_tenth_of_a_percent(kg, materials):
    ins, outs = ("S1", "S3", "S5", "S6", "S17"), ("S18", "S19", "S20", "S23", "S25")
    mass_in, mass_out = (sum(sum(kg[s].values()) for s in side) for side in (ins, outs))
    assert mass_out == pytest.approx(mass_in, rel=1e-4)
    for el in ATOMS:
        a, b = (sum(_elements(kg[s], materials)[el] for s in side) for side in (ins, outs))
        assert b == pytest.approx(a, rel=1e-3), el


def test_conversions_and_solids(kg):
    s7, s8, s9 = kg["S7"], kg["S8"], kg["S9"]
    assert 1 - s8["STY"] / s7["STY"] == pytest.approx(0.34, abs=1e-5)
    assert 1 - s9["STY"] / s8["STY"] == pytest.approx(0.64, abs=1e-5)
    assert 1 - s9["STY"] / s7["STY"] == pytest.approx(1 - 0.66 * 0.36, abs=1e-5)
    solids = {n: (s["PS"] + s["PBD"]) / sum(s.values()) for n, s in (("S8", s8), ("S9", s9))}
    assert round(100 * solids["S8"], 1) == 34.4 and round(100 * solids["S9"], 1) == 70.8
    assert s7["PBD"] / sum(s7.values()) == pytest.approx(0.0508, abs=5e-5)


def test_heat_of_polymerisation_is_balanced_per_section(streams, kg, materials):
    dhr = _load("process/reactions.yaml")["reactions"][0]["heat_of_reaction"]["value"]
    assert dhr == pytest.approx(-710 * 104.152, abs=1)

    def cp(s):
        return sum(m / materials[k]["molar_mass"] * materials[k]["liquid_heat_capacity"] for k, m in s.items())

    for sin, sout, power, q, stated in (("S7", "S8", "P3", "Q1", (599.7, 464.6, 225.2)),
                                        ("S8", "S9", "P4", "Q2", (745.1, 167.1, 638.0))):
        a, b = kg[sin], kg[sout]
        tin, tout = (streams[s]["temperature"]["value"] for s in (sin, sout))
        heat = -(b["PS"] - a["PS"]) / 104.152 * dhr / 3600
        warm = (cp(b) * (tout - 298.15) - cp(a) * (tin - 298.15)) / 3600
        assert heat + _duty(streams, power) - warm == pytest.approx(_duty(streams, q), abs=0.2)
        assert (heat, warm, _duty(streams, q)) == pytest.approx(stated, abs=0.1)
        for value in stated:
            assert f"{value}" in _text("DESIGN.md")
    for sid, rise in (("S7", 348), ("S8", 230), ("S9", 83)):  # D-010
        assert round(-kg[sid]["STY"] / 104.152 * dhr / cp(kg[sid])) == rise
        assert f"{rise} K" in _text("DESIGN.md")


def test_specific_consumptions_and_losses(streams, kg):
    pellets = sum(kg["S18"].values())
    styrene = sum(kg["S1"].values()) / pellets
    assert round(styrene, 4) == 0.9145
    for doc in ("DESIGN.md", "README.md", "process.yaml"):
        assert "0.915" in _text(doc), doc
    assert round(sum(kg["S3"].values()) / pellets, 4) == 0.0702
    assert sum(kg["S17"].values()) / pellets == pytest.approx(0.519, abs=5e-5)
    lost = (kg["S25"]["STY"], kg["S19"]["STY"] + kg["S19"]["PS"], kg["S18"]["STY"], kg["S23"]["STY"])
    assert [round(1000 * v / pellets, 1) for v in lost] == [3.5, 2.7, 0.4, 0.1]
    assert kg["S1"]["STY"] == pytest.approx(kg["S18"]["PS"] + sum(lost), rel=1e-4)
    assert kg["S1"]["STY"] / kg["S9"]["PS"] == pytest.approx(1.004, abs=5e-4)
    assert sum(kg["S25"].values()) / sum(kg["S24"].values()) == pytest.approx(0.0125, abs=5e-6)


def test_energy_against_polystyrene_1_and_the_bref():
    def dataset(root):
        ex = {e["key"]: e["amount"] for e in _load("lca/dataset.yaml", root)["exchanges"]}
        return {k: ex[k] / ex["product:PELLETS"] for k in ("feed:SM", "feed:POWER", "feed:HOTOIL")}

    hips, gpps = dataset(PROCESS), dataset(KIT / "processes" / "polystyrene-1")
    energy = [3.6 * (d["feed:POWER"] + d["feed:HOTOIL"]) for d in (hips, gpps)]
    assert [round(e, 2) for e in energy] == [0.54, 0.49]
    row = next(line for line in (PROCESS / "DESIGN.md").read_text(encoding="utf-8").splitlines()
               if line.startswith("| electricity and heat, GJ"))
    assert row == "| electricity and heat, GJ | 0.54 | 0.49 | 1.48 to 1.80 |"
    assert round(1000 * hips["feed:POWER"]) == 70 and round(1000 * hips["feed:HOTOIL"]) == 79
    assert round(gpps["feed:SM"], 3) == 1.006


def test_balance_script_solves_the_same_plant(streams, kg):
    pytest.importorskip("scipy")
    spec = importlib.util.spec_from_file_location("hips_balance", PROCESS / "scripts" / "hips_balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    fresh, purge = module.solve()
    s = module.plant(fresh, purge)
    for sid, flows in s.items():
        for k, m in flows.items():
            assert m == pytest.approx(kg[sid][k], rel=1e-4, abs=0.02), (sid, k)
    duty = module.flowsheet_duties()
    assert round(module.solution_temperature(s, duty["P2"]), 2) == streams["S7"]["temperature"]["value"]
    assert round(module.q3_duty(s), 1) == _duty(streams, "Q3")
    assert round(module.q5_duty(s, duty), 1) == _duty(streams, "Q5")


def test_line_and_instrument_lists_follow_the_flowsheet(capsys):
    lines = _load("piping/line-list.yaml")["lines"]
    instruments = _load("control/instrument-list.yaml")["instruments"]
    numbers, tags = [x["LineNumber"] for x in lines], [x["tag"] for x in instruments]
    assert len(set(numbers)) == len(numbers) and len(set(tags)) == len(tags)
    equipment = {e["id"] for e in _load("equipment/equipment-list.yaml")["equipment"]}
    ends = equipment | {x["id"] for x in lines} | {"battery_limit"}
    for line in lines:
        assert {line["from"], line["to"]} <= ends, line["LineNumber"]
        assert line["LineNumber"].split("-")[1] == str(100 + int(re.match(r"S(\d+) ", line["note"])[1]))
    design = _text("DESIGN.md")
    sized = sum("NominalDiameterRepresentation" in x for x in lines)
    assert f"{len(lines)} lines, one for each" in design and f"{sized} of them with a first-pass DN" in design
    assert f"control/instrument-list.yaml: {len(tags)} functions" in design
    for item in instruments:  # the lines and functions a service or note names exist
        text = f"{item['service']} {item.get('note', '')}"
        assert set(re.findall(r"\b(?:SM|RM|RC|MO|PS|PM|MV|VG|PW|WW|PP)-1\d\d\b", text)) <= set(numbers), item["tag"]
        assert set(re.findall(r"\b[A-Z]{2,4}-1[2-6]\d\b", text)) <= set(numbers) | set(tags), item["tag"]
    spec = importlib.util.spec_from_file_location("hips_line_sizes", PROCESS / "scripts" / "line_sizes.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.main() == 0, capsys.readouterr().out


def test_limits_are_stated_and_no_property_is_claimed():
    design = _text("DESIGN.md")
    assert "grafting, gel content, rubber particle size and phase inversion are not modelled" in design
    assert "no product property (impact strength, gloss, gel, swelling, melt flow) is claimed" in design
    assert design.count("**Not covered.**") == 2
    assert "Grafting, gel content, particle size and phase inversion are not modelled" in _text("README.md")


def test_links_and_waste_treatment(streams):
    rows = {r["key"]: r for r in csv.DictReader((PROCESS / "lca" / "inventory.csv").open(encoding="utf-8"))}
    power = sum(_duty(streams, f"P{i}") for i in range(1, 8))
    assert power == 526 == pytest.approx(float(rows["feed:POWER"]["plant"]))
    cooling = sum(_duty(streams, q) for q in ("Q1", "Q2", "Q4", "Q5"))
    assert float(rows["product:CW"]["plant"]) == pytest.approx(cooling, rel=1e-4)
    mappings = _load("lca/mappings.yaml")["exchanges"]
    for key, path in (("feed:SM", "processes/styrene-1/lca/dataset.yaml"),
                      ("feed:RUB", "processes/polybutadiene-1/lca/dataset.yaml")):
        link = mappings[key]["dataset"]
        assert link["path"] == path
        exchange = next(e for e in _load(path, KIT)["exchanges"] if e["key"] == link["product"])
        if key == "feed:RUB":
            content = mappings[key]["content"]
            assert exchange["composition"]["fractions"][content["component"]] == content["fraction"]
    assert {k: mappings[k]["use"] for k in ("product:OFFSPEC", "product:PURGE", "product:VENT")} == {
        "product:OFFSPEC": "material-recovery", "product:PURGE": "incineration-c90",
        "product:VENT": "thermal-oxidation-c75"}


def test_library_descriptions_tell_the_feed_rubber_from_the_pellet_rubber(kg):
    feed, pellets = (100 * kg[s]["PBD"] / sum(kg[s].values()) for s in ("S7", "S18"))
    assert (f"{feed:.2f}", f"{pellets:.0f}") == ("5.08", "7")  # D-004, D-002
    coverage = next(e for e in _load("coverage.yaml", KIT)["entries"] if e["id"] == "high-impact-polystyrene")
    bench = next(d for d in _load("benchmarks/polymers.yaml", KIT)["datasets"] if d["process"] == PROCESS.name)
    reference = next(line for line in (KIT / "REFERENCE.md").read_text(encoding="utf-8").splitlines()
                     if line.startswith(f"| [`{PROCESS.name}`]"))
    for text, product in ((coverage["covered_by"][0]["note"], "7 wt% in the finished pellets"),
                          (bench["conditions"]["technology"], "7 wt% polybutadiene, 2 wt% mineral oil"),
                          (reference, "7 wt% in the pellets")):
        assert "5.08 wt% in the reactor feed" in text and product in text
        assert "7 wt% dissolved" not in text


def test_registry_identity_coverage_benchmarks_and_status():
    chemicals = {c["slug"]: c for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert chemicals["high-impact-polystyrene"]["kind"] == "mixture"
    manifest = _load("process.yaml")
    main = [o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product"]
    assert [o["chemical"] for o in main] == ["high-impact-polystyrene"]
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    coverage = {e["id"]: e for e in _load("coverage.yaml", KIT)["entries"]}
    assert coverage["high-impact-polystyrene"]["covered_by"][0]["process"] == "high-impact-polystyrene-1"
    assert [c["process"] for c in coverage["polystyrene"]["covered_by"]] == ["polystyrene-1"]
    bench = _load("benchmarks/polymers.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "high-impact-polystyrene-1")
    assert binding["dataset"] == _load("lca/dataset.yaml")["id"]
    assert set(binding["kpis"]) == {"hips-specific-styrene", "hips-specific-energy"}
    for form in sorted((KIT / ".github" / "ISSUE_TEMPLATE").glob("[1-4]-*.yml")):
        assert '- "high-impact-polystyrene-1"' in form.read_text(encoding="utf-8"), form.name
