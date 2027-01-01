"""mtbe-tba-1 (#1887, the MTBE half of #1909): the folder's stated numbers against its flowsheet.

Fast and without core: the propagated streams are read as YAML, and what the documents state is
checked against them. Also here: every process that cites the Rotterdam dataset has a NOTICE.md
with its CC BY 4.0 attribution, an acceptance item of the tracker #1887.
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
NAME = "mtbe-tba-1"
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
def kg(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["flow"]["value"] for s in sheet["streams"] if s.get("kind") != "energy"}


@pytest.fixture(scope="module")
def kmol(sheet, comps, kg) -> dict[str, dict[str, float]]:
    out = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        comp = s["state"]["design"]["composition"]
        assert comp["basis"] == "mole_fraction", s["id"]
        x = comp["values"]
        total = kg[s["id"]] / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        out[s["id"]] = {c: total * v for c, v in x.items()}
    return out


@pytest.fixture(scope="module")
def kw(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


def _ends(sheet) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    into, out = {}, {}
    for s in sheet["streams"]:
        if s.get("kind") != "energy":
            out.setdefault(s["from"].split(".")[0], []).append(s["id"])
            into.setdefault(s["to"].split(".")[0], []).append(s["id"])
    return into, out


def test_the_design_specifications_hold(kmol, kg):
    assert kg["S13"] * 8000 / 1000 == pytest.approx(150000, rel=1e-4)
    assert kmol["S3"]["MEOH"] / kmol["S3"]["IB"] == pytest.approx(1.1, rel=1e-4)


def test_every_reaction_balances(comps):
    for r in _load("process/reactions.yaml")["reactions"]:
        net: Counter = Counter()
        for c, nu in r["stoichiometry"].items():
            for e, k in _atoms(comps[c]["formula"]).items():
                net[e] += nu * k
        assert not any(net.values()), r["id"]


def test_elements_balance_over_every_step_and_the_plant(sheet, kmol, comps):
    into, out = _ends(sheet)
    feeds = [s for t in sheet["feeds"] for s in out.get(t["id"], [])]
    products = [s for t in sheet["products"] for s in into.get(t["id"], [])]
    assert set(feeds) == {"S1", "S2"} and set(products) == {"S9", "S13"}
    steps = [s["id"] for s in sheet["steps"] if s["id"] in into]
    assert {"R101", "R102", "C101"} <= set(steps)

    def elements(sids) -> Counter:
        total: Counter = Counter()
        for sid in sids:
            for c, v in kmol[sid].items():
                for e, k in _atoms(comps[c]["formula"]).items():
                    total[e] += k * v
        return total

    for name, a, b in [*((s, into[s], out[s]) for s in steps), ("plant", feeds, products)]:
        left, right = elements(a), elements(b)
        for e in left | right:
            assert right[e] == pytest.approx(left[e], rel=5e-5, abs=0.01), (name, e)


def test_the_recycle_is_a_tear(sheet):
    assert {t["stream"] for t in sheet["tears"]} == {"S10"}


def test_the_conversions_and_the_selectivity_are_the_stated_ones(kmol):
    ib = {s: kmol[s]["IB"] for s in ("S3", "S4", "S6")}
    assert 1 - ib["S4"] / ib["S3"] == pytest.approx(0.88, abs=1e-3)
    assert 1 - ib["S6"] / ib["S4"] == pytest.approx(0.54, abs=1e-3)
    assert 1 - ib["S6"] / ib["S3"] == pytest.approx(0.945, abs=1e-3)
    made = kmol["S6"]["MTBE"] - kmol["S3"]["MTBE"]
    assert made / (ib["S3"] - ib["S6"]) == pytest.approx(0.995, abs=3e-4)


def test_the_methanol_leaves_the_column_overhead_with_more_mtbe_than_its_azeotrope(kmol, comps):
    """scripts/limits_check.py: at 700 kPa(a) the azeotrope holds 30.9 wt% methanol (D-005)."""
    n = {c: v * comps[c]["molar_mass"] for c, v in kmol["S8"].items()}
    assert n["MEOH"] / (n["MEOH"] + n["MTBE"]) < 0.309


def test_the_stated_purity(kmol, kg, comps):
    def wt(c: str) -> float:
        return kmol["S13"][c] * comps[c]["molar_mass"] / kg["S13"] * 100

    assert wt("MTBE") == pytest.approx(99.66, abs=0.005)
    assert wt("DIB") == pytest.approx(0.26, abs=0.005)
    assert wt("TBA") == pytest.approx(0.08, abs=0.005)
    assert wt("MEOH") < 0.001
    for rel in ("README.md", "DESIGN.md", "process.yaml", "process/design-basis.yaml"):
        assert "99.66 wt%" in _text(rel), rel


def test_the_stated_specific_consumptions(kg, kw):
    t = kg["S13"] / 1000
    readme, design = _text("README.md"), _text("DESIGN.md")
    ib, meoh, steam = kg["S1"] / t, kg["S2"] / t, kw["Q5"] / t * 3.6 / 1000
    water = sum(kw[q] for q in ("Q1", "Q2", "Q3", "Q6", "Q7")) / t
    power = (kw["P1"] + kw["P2"]) / t
    for part in (f"{ib:.0f} kg of isobutene", f"{meoh:.0f} kg of methanol", f"{steam:.3f} GJ of LP steam",
                 f"{water:.0f} kWh to cooling water", f"{power:.1f} kWh of electricity"):
        assert part in readme, part
    assert f"| methanol, t | {meoh / 1000:.3f} |" in design
    # with the dehydration: 7.32 GJ of steam per t of isobutene (isobutene-tba-1 DESIGN.md D-012)
    assert f"| steam, GJ | {steam:.3f} | {steam + 7.32 * ib / 1000:.2f} |" in design


def test_the_feeds_link_to_their_producers():
    links = _load("lca/mappings.yaml")["exchanges"]
    producer = {k: v["dataset"]["path"].split("/")[1] for k, v in links.items() if "dataset" in v}
    assert producer["feed:IBF"] == "isobutene-tba-1"
    assert producer["feed:MEOF"] == "methanol-1"


def test_the_open_end_of_the_chain_is_stated_as_long_as_it_is_open():
    """isobutene-tba-1 takes isobutene-based tert-butanol, so the chain is not PO/TBA's (D-008)."""
    upstream = (KIT / "processes/isobutene-tba-1/lca/mappings.yaml").read_text(encoding="utf-8")
    assert "processes/tert-butanol-1/" in upstream, "link moved: update D-008, I-01, README.md and process.yaml"
    assert "Do not quote the linked footprint for the PO/TBA chain yet" in _text("README.md")


def test_every_process_citing_the_rotterdam_dataset_attributes_it():
    """#1887: processes citing the dataset carry a NOTICE.md with the CC BY 4.0 attribution."""
    citing = set()
    for path in KIT.glob("processes/*/**/*"):
        if path.suffix in {".md", ".yaml"} and path.name != "NOTICE.md" and "build" not in path.parts:
            if ROTTERDAM in path.read_text(encoding="utf-8"):
                citing.add(path.relative_to(KIT / "processes").parts[0])
    assert {NAME, "isobutene-tba-1", "toluene-disproportionation-1"} <= citing
    for name in sorted(citing):
        notice = KIT / "processes" / name / "NOTICE.md"
        assert notice.is_file(), name
        text = notice.read_text(encoding="utf-8")
        assert ROTTERDAM in text and "CC BY 4.0" in text, name


def test_manifest_coverage_and_forms_name_the_process():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert ROTTERDAM in {r.get("doi") for r in manifest["references"]}
    entries = {e["id"]: e for e in yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]}
    assert NAME in {c["process"] for c in entries["methyl-tert-butyl-ether"]["covered_by"]}
    assert f"[`{NAME}`](processes/{NAME}/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")
    for form in sorted((KIT / ".github" / "ISSUE_TEMPLATE").glob("[1-4]-*.yml")):
        assert f'"{NAME}"' in form.read_text(encoding="utf-8"), form.name
