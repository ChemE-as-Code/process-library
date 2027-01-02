"""propylene-oxide-tba-1 (#1887): the folder's stated numbers against its own flowsheet.

Fast and without core: the propagated streams and the duties of scripts/balance.py are read as
YAML, and what DESIGN.md, README.md, process.yaml, lca/ and NOTICE.md state is checked against them:

- the design specifications hold (250 kt/a, oxygen to inerts 1 to 12 in the vent, 2.56 mol
  propylene per mol hydroperoxide), and R-101's effluent is the oxidate of the patent example;
- C, H, O and argon balance over every step and over the plant, and the two recycles are tears;
- the vents are near vapour-liquid equilibrium, and no stream is cooled too close to the supply
  temperature of its coolant;
- the steam raised in the plant is used in the plant, at a level that fits the columns;
- the purities, the specific consumptions and the allocation shares are the ones stated;
- the feeds link to their library producers, no consumer moved here, the Rotterdam dataset is
  attributed, and the coverage entries, REFERENCE.md and issue forms name the process.
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
NAME = "propylene-oxide-tba-1"
PROCESS = KIT / "processes" / NAME
ROTTERDAM = "10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


def _atoms(formula: str) -> Counter:
    return Counter({e: int(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)})


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def state(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"]}


@pytest.fixture(scope="module")
def kmol(sheet, comps) -> dict[str, dict[str, float]]:
    out = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        st = s["state"]["design"]
        assert st["composition"]["basis"] == "mole_fraction", s["id"]
        x = st["composition"]["values"]
        total = st["flow"]["value"] / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        out[s["id"]] = {c: total * v for c, v in x.items()}
    return out


@pytest.fixture(scope="module")
def kg(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["flow"]["value"] for s in sheet["streams"] if s.get("kind") != "energy"}


@pytest.fixture(scope="module")
def utilities(sheet) -> dict[str, float]:
    """kW per utility terminal."""
    names = {t["id"] for t in [*sheet["feeds"], *sheet["products"]] if t.get("category") == "utility"}
    out: Counter = Counter()
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            for end in (s["from"], s["to"]):
                if end.split(".")[0] in names:
                    out[end.split(".")[0]] += s["state"]["design"]["duty"]["value"]
    return dict(out)


def _elements(kmol, comps, sids) -> Counter:
    out: Counter = Counter()
    for sid in sids:
        for c, v in kmol[sid].items():
            for e, k in _atoms(comps[c]["formula"]).items():
                out[e] += k * v
    return out


def _ends(sheet) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    into, out = {}, {}
    for s in sheet["streams"]:
        if s.get("kind") != "energy":
            out.setdefault(s["from"].split(".")[0], []).append(s["id"])
            into.setdefault(s["to"].split(".")[0], []).append(s["id"])
    return into, out


def test_the_design_specifications_hold(kmol, kg):
    assert kg["S29"] * 8000 / 1000 == pytest.approx(250000, rel=1e-4)
    assert kmol["S6"]["AR"] / kmol["S6"]["O2"] == pytest.approx(12, rel=5e-3)
    assert kmol["S21"]["C3"] / kmol["S21"]["TBHP"] == pytest.approx(2.56, rel=1e-4)


def test_the_oxidate_is_the_patent_examples(kmol):
    """US 5,149,885 A's example: 62 mol% isobutane, 15 tert-butanol, 20 hydroperoxide, 3 others."""
    n = kmol["S7"]
    total = sum(n.values())
    percent = {c: v / total * 100 for c, v in n.items()}
    assert percent["IC4"] == pytest.approx(62, abs=0.3)
    assert percent["TBA"] == pytest.approx(15, abs=0.3)
    assert percent["TBHP"] == pytest.approx(20, abs=0.3)
    assert percent["ACE"] + percent["MEOH"] == pytest.approx(3, abs=0.3)


def test_every_reaction_balances(comps):
    for r in _load("process/reactions.yaml")["reactions"]:
        net: Counter = Counter()
        for c, nu in r["stoichiometry"].items():
            for e, k in _atoms(comps[c]["formula"]).items():
                net[e] += nu * k
        assert not any(net.values()), r["id"]


def test_elements_balance_over_every_step_and_the_plant(sheet, kmol, comps):
    into, out = _ends(sheet)
    steps = [s["id"] for s in sheet["steps"]]
    assert {"R101", "R201"} <= set(steps)
    feeds = [s for t in sheet["feeds"] for s in out.get(t["id"], [])]
    products = [s for t in sheet["products"] for s in into.get(t["id"], [])]
    for name, a, b in [*((s, into[s], out[s]) for s in steps), ("plant", feeds, products)]:
        left, right = _elements(kmol, comps, a), _elements(kmol, comps, b)
        for e in left | right:
            assert right[e] == pytest.approx(left[e], rel=5e-5, abs=0.01), (name, e)


def test_the_two_recycles_are_tears_and_close(sheet, kg):
    assert {t["stream"] for t in sheet["tears"]} == {"S3", "S19"}
    into, out = _ends(sheet)
    for node in ("E101", "E201"):
        assert sum(kg[s] for s in out[node]) == pytest.approx(sum(kg[s] for s in into[node]), rel=1e-5)


# Vapour pressures, kPa (thermo 0.6.1, by CAS number)
PROPYLENE_PSAT = {300.15: 1213.0, 313.15: 1648.4}


def test_the_propylene_vent_meets_its_vapour_liquid_equilibrium(state, kmol):
    vent, liquid = kmol["S26"], kmol["S19"]
    ideal = PROPYLENE_PSAT[state["S26"]["temperature"]["value"]] / state["S26"]["pressure"]["value"]
    # Raoult's law is the lower bound; the real gas and the pressure on the liquid add up to 10 %
    assert ideal <= vent["C3"] / sum(vent.values()) <= 1.10 * ideal
    assert PROPYLENE_PSAT[state["S19"]["temperature"]["value"]] < state["S19"]["pressure"]["value"]
    assert 0.0014 < liquid["O2"] / sum(liquid.values()) < 0.0022


def test_the_steam_raised_in_r101_is_used_in_the_plant(sheet, state, kg):
    raised = {s["id"]: s["to"].split(".")[0] for s in sheet["streams"] if s.get("kind") == "energy" and s["from"].startswith("R101.")}
    assert raised == {"Q1": "C302", "Q2": "C301", "Q11": "C401"}
    total = sum(state[q]["duty"]["value"] for q in raised)
    assert total / 1000 == pytest.approx(34.6, abs=0.05)
    assert f"{total / kg['S29']:.3f} kWh per kg of steam that R-101 raises" in _text("lca/lca.yaml")
    # 150 kPa(a) steam, 384.5 K, at least 10 K above the bottoms of C-301 and C-401
    for bottom in ("S28", "S32"):
        assert state[bottom]["temperature"]["value"] <= 374.5


def test_no_stream_is_cooled_to_its_coolants_supply_temperature(sheet):
    """A step on cooling water alone leaves 10 K, one that also has chilled water 4 K."""
    supply = {t["id"]: t["utility"]["supply_temperature"]["value"] for t in sheet["products"] if t["id"] in ("CW", "CHW")}
    coolants: dict[str, set[str]] = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy" and s["to"].split(".")[0] in supply:
            coolants.setdefault(s["from"].split(".")[0], set()).add(s["to"].split(".")[0])
    for s in sheet["streams"]:
        used = coolants.get(s["from"].split(".")[0]) if s.get("kind") != "energy" else None
        if used:
            limit = supply["CHW"] + 4.0 if "CHW" in used else supply["CW"] + 10.0
            assert s["state"]["design"]["temperature"]["value"] >= limit - 1e-6, s["id"]


def test_the_stated_purities(kmol, kg, comps):
    def wt(sid: str, c: str) -> float:
        return kmol[sid][c] * comps[c]["molar_mass"] / kg[sid] * 100

    assert wt("S29", "PO") > 99.99
    assert wt("S33", "TBA") == pytest.approx(99.2, abs=0.05)
    assert wt("S33", "TBHP") == pytest.approx(0.7, abs=0.05)
    assert wt("S12", "TBHP") == pytest.approx(59, abs=0.5)
    # the crude propylene oxide of US 5,133,839 A
    assert wt("S27", "ACE") > 0.3 and wt("S27", "MEOH") > 0.15 and wt("S27", "TBA") < 0.1


def test_the_stated_specific_consumptions(kg, utilities):
    po = kg["S29"]
    readme, design, lca = _text("README.md"), _text("DESIGN.md"), _text("lca/lca.yaml")
    assert f"{kg['S33'] / po:.3f} kg tert-butanol" in readme
    for sid, name in (("S1", "isobutane"), ("S2", "oxygen"), ("S20", "propylene")):
        assert f"{kg[sid] / po:.3f} kg {name}" in readme
        assert f"stream {sid}, {kg[sid] / po:.3f} kg per kg" in lca
        assert f"| {name}, t | {kg[sid] / po:.2f} |" in design
    assert f"{utilities['LPS'] / po:.3f} kWh bought steam and {utilities['POWER'] / po:.3f} kWh power" in readme
    assert f"| steam bought, GJ | {utilities['LPS'] / po * 3.6:.2f} |" in design
    assert f"| power, kWh | {utilities['POWER'] / po * 1000:.0f} |" in design
    assert f"| cooling water, GJ | {utilities['CW'] / po * 3.6:.1f} |" in design
    assert f"| chilled water, GJ | {utilities['CHW'] / po * 3.6:.2f} |" in design


def test_the_allocation_is_by_mass_with_the_stated_shares(kg):
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "mass"
    assert lca["allocation"]["coproducts"] == ["POP", "TBP"]
    po, tba = kg["S29"], kg["S33"]
    lhv = {k: v["energy"] for k, v in lca["allocation"]["properties"].items()}
    text = " ".join(lca["allocation"]["deviation"].split())
    assert f"mass {po / (po + tba) * 100:.1f} %" in text
    for price in (1.5, 2.0):
        assert f"{price * po / (price * po + tba) * 100:.1f} %" in text
    assert f"{po * lhv['POP'] / (po * lhv['POP'] + tba * lhv['TBP']) * 100:.1f} %" in text


def test_the_feeds_link_to_their_producers():
    links = _load("lca/mappings.yaml")["exchanges"]
    producer = {k: v["dataset"]["path"].split("/")[1] for k, v in links.items() if "dataset" in v}
    assert producer == {"feed:ICF": "butane-isomerisation-1", "feed:OXF": "asu-1", "feed:PRF": "propylene-pdh-1"}


def test_no_consumer_was_moved_to_this_producer():
    for path in KIT.glob("processes/*/lca/mappings.yaml"):
        if path.parts[-3] != NAME:
            assert f"processes/{NAME}/" not in path.read_text(encoding="utf-8"), path
    assert f"processes/{NAME}/" not in (KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8")


def test_the_rotterdam_dataset_is_attributed():
    notice = _text("NOTICE.md")
    assert ROTTERDAM in notice and "CC BY 4.0" in notice and "Changes made" in notice
    assert ROTTERDAM in _text("DESIGN.md")
    assert ROTTERDAM in {r.get("doi") for r in _load("process.yaml")["references"]}


def test_the_package_properties_have_a_full_register(comps):
    """ADR 0037: package and version, method or table, underlying work (not read), values, decisions."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    row = next(line for line in design.splitlines() if line.startswith("| SRC-8 |"))
    for part in ("`chemicals` 1.5.2", "`thermo` 0.6.1", "open-source package queried; single values, facts only",
                 "not read here", "process/materials.yaml", "D-011"):
        assert part in row, part
    register = design.split("### Property register (SRC-8)")[1].split("\n## ")[0]
    methods, works = register.split("Underlying works, none of them read here:")
    cited = {w for line in methods.splitlines() if line.startswith("|") for w in re.findall(r"W-\d+", line)}
    assert cited == set(re.findall(r"^- \*\*(W-\d+)\.\*\*", works, re.MULTILINE))
    values = {line.split("|")[1].strip() for line in works.splitlines() if line.startswith("|")}
    assert set(comps) <= values


def test_manifest_coverage_and_forms_name_the_process():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    entries = {e["id"]: e for e in yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]}
    for eid in ("propylene-oxide", "tert-butanol"):
        assert NAME in {c["process"] for c in entries[eid]["covered_by"]}
        assert "po-tba" in {v["id"] for v in entries[eid]["variants"]}
    assert f"[`{NAME}`](processes/{NAME}/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")
    for n in ("1-action-item", "2-engineering-hold", "3-technical-query", "4-design-change"):
        assert f'"{NAME}"' in (KIT / ".github" / "ISSUE_TEMPLATE" / f"{n}.yml").read_text(encoding="utf-8")


def test_published_steam_carries_the_lower_bound_warning():
    exchanges = _load("lca/dataset.yaml")["exchanges"]
    steam = next(e for e in exchanges if e["key"] == "feed:LPS")
    notes = steam["link"]["notes"]
    assert "lower bound" in notes and "D-012" in notes
    assert "UNRAVEL node P1" in notes and "total steam" in notes
    assert "benchmarks/comparisons/unravel/comparison.md" in notes
    uncertainty = steam["uncertainty"]
    assert uncertainty["gsd2"] == 2.0
    assert "ASSUMED" in uncertainty["source"] and "D-012" in uncertainty["source"]
