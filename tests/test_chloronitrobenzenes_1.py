"""chloronitrobenzenes-1 (#1525): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core) are read as YAML and checked:

- the isomer shares, the feed ratio and the mixed acid are those of US 6,586,645 B2, Example 1;
- every reaction, every element and the total mass close, with the recycles converged;
- chlorobenzene and nitric acid stay above the stoichiometric floors, and equal what a balance over
  the plant's outlets alone needs;
- no crystalliser recovers more than the eutectic allows; the products have their stated purity;
- the meta isomer and the dinitro compound have outlets of their own;
- the duties typed in the flowsheet are those of scripts/balance.py, whose plant balance closes;
- the burdens are shared by mass between the two isomers, and the wastes take none;
- the figures of DESIGN.md are those of the flowsheet; links, registry, coverage, benchmarks and
  issue forms name the process.
"""

from __future__ import annotations

import csv
import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "chloronitrobenzenes-1"

# US 6,586,645 B2, Example 1: wt% of the crude; kg/h of the feeds and their strengths
CRUDE = {"CB": 8.97, "OCN": 34.14, "MCN": 0.87, "PCN": 55.83, "DNCB": 0.19}
ACID, NITRIC, ORGANIC = (186.0, 0.81), (13.3, 0.706), 19.7
EUTECTIC = 0.335  # para in para + ortho, US 3,368,365 A
ISOMERS = ("PCN", "OCN", "MCN")
FEEDS = ("S1", "S2", "S3", "S21", "S23")
OUTLETS = ("S9", "S27", "S33", "S36", "S40", "S46", "S49")


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _stated(value: float, rel: str, pattern: str) -> None:
    """*value* rounds to the number *pattern* (one group) finds in *rel*, to its digits."""
    text = " ".join((PROCESS / rel).read_text(encoding="utf-8").split())
    found = re.search(pattern, text)
    assert found, f"{rel}: no match for {pattern!r}"
    number = found.group(1)
    decimals = len(number.split(".")[1]) if "." in number else 0
    assert value == pytest.approx(float(number), abs=0.5 * 10**-decimals + 1e-9), f"{pattern}: {value} against {number}"


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def states(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"]}


@pytest.fixture(scope="module")
def mass(states, comps) -> dict[str, dict[str, float]]:
    """kg/h per component."""
    out = {}
    for sid, state in states.items():
        if "flow" not in state:
            continue
        basis, x = state["composition"]["basis"], state["composition"]["values"]
        w = {k: v * (comps[k]["molar_mass"] if basis == "mole_fraction" else 1.0) for k, v in x.items()}
        total = sum(w.values())
        out[sid] = {k: state["flow"]["value"] * w.get(k, 0.0) / total for k in comps}
    return out


@pytest.fixture(scope="module")
def kmol(mass, comps) -> dict[str, dict[str, float]]:
    return {s: {k: v / comps[k]["molar_mass"] for k, v in m.items()} for s, m in mass.items()}


@pytest.fixture(scope="module")
def reactions() -> dict[str, dict]:
    return {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}


@pytest.fixture(scope="module")
def inventory() -> dict[str, float]:
    with (PROCESS / "lca/inventory.csv").open(encoding="utf-8") as f:
        return {row["key"]: float(row["quantity"]) for row in csv.DictReader(f)}


@pytest.fixture(scope="module")
def balance():
    spec = importlib.util.spec_from_file_location("chloronitrobenzenes_1_balance", PROCESS / "scripts/balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _elements(formula: str) -> dict[str, float]:
    return {e: float(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)}


def _para_share(m: dict[str, float]) -> float:
    return m["PCN"] / (m["PCN"] + m["OCN"])


def test_the_isomer_shares_are_the_patents_example(reactions, kmol, mass, comps):
    x = {i: r["conversion"]["value"] for i, r in reactions.items()}
    assert all(r["conversion"]["key"] == "HNO3" for r in reactions.values())
    assert sum(x.values()) == pytest.approx(0.996, abs=1e-5)
    mono = sum(CRUDE[k] for k in ISOMERS)
    made = {"PCN": x["PARA"], "OCN": x["ORTHO"], "MCN": x["META"]}
    for k in ISOMERS:
        assert made[k] / sum(made.values()) == pytest.approx(CRUDE[k] / mono, abs=1e-5), k
    dinitro = x["DINITRO"] / 2 * comps["DNCB"]["molar_mass"] / (sum(made.values()) * comps["PCN"]["molar_mass"])
    assert dinitro == pytest.approx(CRUDE["DNCB"] / mono, rel=1e-3)
    assert "ASSUMED" in reactions["PHENOL"]["conversion"]["source"]
    _stated(100 * CRUDE["PCN"] / mono, "DESIGN.md", r"para / ortho / meta \| ([\d.]+) /")
    _stated(CRUDE["PCN"] / CRUDE["OCN"], "DESIGN.md", r"para/ortho ([\d.]+) \|")
    # the feeds: chlorobenzene per nitric acid and the mixed acid's strength
    total = ACID[0] + NITRIC[0]
    assert mass["S5"]["HNO3"] / sum(mass["S5"].values()) == pytest.approx(NITRIC[0] * NITRIC[1] / total, abs=2e-4)
    assert mass["S5"]["H2SO4"] / sum(mass["S5"].values()) == pytest.approx(ACID[0] * ACID[1] / total, abs=1e-3)
    ratio = kmol["S6"]["CB"] / kmol["S5"]["HNO3"]
    assert ratio == pytest.approx(1.09, abs=1e-3)
    pure = ORGANIC * 0.925 / comps["CB"]["molar_mass"] / (NITRIC[0] * NITRIC[1] / comps["HNO3"]["molar_mass"])
    assert ratio == pytest.approx(pure, abs=0.01)


def test_reactions_are_balanced_in_every_element(reactions, comps):
    for i, r in reactions.items():
        change: dict[str, float] = {}
        for k, nu in r["stoichiometry"].items():
            for e, n in _elements(comps[k]["formula"]).items():
                change[e] = change.get(e, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in change.values()), (i, change)


def test_the_plant_closes_in_mass_and_per_element(sheet, kmol, mass, comps):
    ends = {"feeds": set(), "products": set()}
    feeds, products = {f["id"] for f in sheet["feeds"]}, {p["id"] for p in sheet["products"]}
    for s in sheet["streams"]:
        if s["id"] in mass:
            if s["from"].split(".")[0] in feeds:
                ends["feeds"].add(s["id"])
            if s["to"].split(".")[0] in products:
                ends["products"].add(s["id"])
    assert ends == {"feeds": set(FEEDS), "products": set(OUTLETS)}
    fed, left = (sum(sum(mass[s].values()) for s in sids) for sids in (FEEDS, OUTLETS))
    assert left == pytest.approx(fed, rel=1e-6)

    def total(sids):
        out: dict[str, float] = {}
        for sid in sids:
            for k, v in kmol[sid].items():
                for e, n in _elements(comps[k]["formula"]).items():
                    out[e] = out.get(e, 0.0) + n * v
        return out

    into, out = total(FEEDS), total(OUTLETS)
    assert set(into) == {"C", "H", "N", "O", "S", "Cl", "Na"}
    for e, v in into.items():
        assert out[e] == pytest.approx(v, rel=1e-4), e


def test_every_step_closes_in_mass(sheet, mass):
    steps = {s["id"]: 0.0 for s in sheet["steps"]}
    size = dict(steps)
    for s in sheet["streams"]:
        if s["id"] not in mass:
            continue
        flow = sum(mass[s["id"]].values())
        for end, sign in ((s["from"], -1), (s["to"], 1)):
            step = end.split(".")[0]
            if step in steps:
                steps[step] += sign * flow
                size[step] += flow
    for step, gap in steps.items():
        assert abs(gap) <= 1e-5 * size[step] + 0.01, step


def test_feeds_against_the_stoichiometric_floors(kmol, mass, comps):
    made = sum(kmol[s][k] for s in OUTLETS for k in ISOMERS)
    kg = made * comps["PCN"]["molar_mass"]
    floor_cb = comps["CB"]["molar_mass"] / comps["PCN"]["molar_mass"]
    floor_na = comps["HNO3"]["molar_mass"] / comps["PCN"]["molar_mass"]
    assert floor_cb == pytest.approx(0.714, abs=5e-4) and floor_na == pytest.approx(0.400, abs=5e-4)
    assert floor_cb < mass["S1"]["CB"] / kg < 1.01 * floor_cb
    assert floor_na < mass["S2"]["HNO3"] / kg < 1.02 * floor_na
    # recomputed from the outlets alone
    out = {k: sum(kmol[s][k] for s in OUTLETS) for k in comps}
    aromatic = made + out["DNCB"] + out["CDNP"] + out["CB"]
    assert kmol["S1"]["CB"] == pytest.approx(aromatic, rel=1e-4)
    nitrogen = made + 2 * out["DNCB"] + 2 * out["CDNP"] + out["NOX"] + out["HNO3"]
    assert kmol["S2"]["HNO3"] == pytest.approx(nitrogen, rel=1e-4)


@pytest.mark.parametrize(("feed", "product", "liquor", "key"), [
    ("S35", "S36", "S37", "PCN"),
    ("S48", "S49", "S50", "OCN"),
])
def test_no_crystalliser_passes_the_eutectic(mass, feed, product, liquor, key):
    share = _para_share(mass[feed])
    side = 1 if key == "PCN" else -1
    assert side * (share - EUTECTIC) > 0 and side * (_para_share(mass[liquor]) - EUTECTIC) > 0
    other = "OCN" if key == "PCN" else "PCN"
    ratio = EUTECTIC / (1 - EUTECTIC) if key == "PCN" else (1 - EUTECTIC) / EUTECTIC
    # the other isomer, less what the product takes with it, holds back its share at the eutectic
    limit = 1 - ratio * (mass[feed][other] - mass[product][other]) / mass[feed][key]
    recovery = mass[product][key] / mass[feed][key]
    assert recovery < limit
    column = 1 if key == "PCN" else 2
    _stated(100 * recovery, "DESIGN.md", r"recovery per pass, % \| " + r"[\d.]+ \| " * (column - 1) + r"([\d.]+)")
    _stated(100 * limit, "DESIGN.md", r"most the eutectic allows, % \| " + r"[\d.]+ \| " * (column - 1) + r"([\d.]+)")


def test_products_and_the_outlets_of_the_by_products(mass):
    para, ortho = mass["S36"], mass["S49"]
    assert sum(para.values()) == pytest.approx(2500, rel=1e-4)
    for m, key, purity in ((para, "PCN", 0.990), (ortho, "OCN", 0.992)):
        assert m[key] / sum(m.values()) == pytest.approx(purity, abs=1e-4)
    cut, residue = mass["S40"], mass["S46"]
    assert cut["MCN"] / sum(cut.values()) == pytest.approx(0.52, abs=0.01)
    assert residue["DNCB"] / sum(residue.values()) == pytest.approx(0.50, abs=0.005)
    made = {k: mass["S7"][k] - mass["S6"][k] for k in ("MCN", "DNCB")}
    out = {k: sum(mass[s][k] for s in OUTLETS) for k in made}
    for k, v in made.items():
        assert out[k] == pytest.approx(v, rel=1e-3), k
    assert cut["MCN"] > 0.9 * out["MCN"]
    _stated(sum(cut.values()), "DESIGN.md", r"47 % para, (\d+) kg/h")
    _stated(sum(residue.values()), "DESIGN.md", r"Its residue, (\d+) kg/h")


def test_duties_are_the_scripts_and_the_plant_balance_closes(states, balance):
    out, info = balance.calculate()
    for sid, values in out.items():
        for name, value in values.items():
            tolerance = 0.5 if name == "temperature" else 1.0 + 0.005 * abs(value)
            assert states[sid][name]["value"] == pytest.approx(value, abs=tolerance), (sid, name)
    assert abs(info["plant energy balance residual, kW"]) < 0.05
    duty = {s: v["duty"]["value"] for s, v in states.items() if "duty" in v}
    hot = sum(duty[q] for q in ("Q3", "Q7", "Q8", "Q12", "Q13", "Q15", "Q17", "Q21"))
    _stated(sum(duty[q] for q in ("Q3", "Q8", "Q13", "Q15", "Q17")), "DESIGN.md", r"MP steam rises from (\d+)")
    _stated(hot / (2500 + 1523.27), "DESIGN.md", r"steam ([\d.]+) kWh, electricity")
    _stated(info["nitration heat, kW"], "DESIGN.md", r"150\.1\. (\d+) kW")


def test_mass_allocation_between_the_isomers_only(mass):
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["coproducts"] == ["PCNP", "OCNP"]
    assert "method" not in lca["allocation"]  # mass, core's default (lca.yaml says why)
    assert "no open, dated prices" in lca["allocation"]["deviation"]
    share = sum(mass["S36"].values()) / sum(sum(mass[s].values()) for s in ("S36", "S49"))
    _stated(100 * share, "DESIGN.md", r"Allocation by mass\*\*, ([\d.]+) %")
    treatment = {f["key"]: f.get("treatment", {}).get("kind") for f in lca["flows"]}
    assert all(treatment[f"product:{k}"] == "waste" for k in ("MCUT", "RES", "WWA", "WWB", "OFFG"))


def test_stated_consumptions(inventory, mass):
    both = sum(mass["S36"].values()) + sum(mass["S49"].values())
    for key, sid, pattern in (
        ("feed:CBF", "S1", r"both products: chlorobenzene ([\d.]+) kg"),
        ("feed:NAF", "S2", r"nitric acid ([\d.]+) kg of 60 wt% solution"),
        ("feed:DMW", "S21", r"water ([\d.]+) kg, steam"),
        ("product:WWA", "S33", r"effluents ([\d.]+) and"),
        ("product:WWB", "S27", r"effluents [\d.]+ and ([\d.]+) kg"),
    ):
        value = sum(mass[sid].values()) / both
        assert inventory[key] == pytest.approx(value, rel=1e-4), key  # per kg, by mass
        _stated(value, "DESIGN.md", pattern)
    for key, pattern in (("feed:SAF", r"sulfuric acid ([\d.]+) g, caustic"), ("product:MCUT", r"meta-rich cut ([\d.]+) g"),
                         ("product:RES", r"residue ([\d.]+) g")):
        _stated(1000 * inventory[key], "DESIGN.md", pattern)
    _stated(mass["S2"]["HNO3"] / both, "DESIGN.md", r"\(([\d.]+) kg as 100 %\)")


def test_the_library_names_the_process(mass):
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:CBF"]["use"] == "chlorobenzene" and "Tier 0" in links["feed:CBF"]["source"]
    assert links["feed:NAF"]["dataset"] == {"path": "processes/nitric-acid-1/lca/dataset.yaml", "product": "product:ACID"}
    # both sides count 60 wt% solution
    assert mass["S2"]["HNO3"] / sum(mass["S2"].values()) == pytest.approx(0.60, abs=1e-6)
    registry = {c["slug"]: c for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert {row["chemical"] for part in manifest["chemistry"].values() for row in part} <= set(registry)
    cas = {"2": "88-73-3", "3": "121-73-3", "4": "100-00-5"}
    assert {n: registry[f"{n}-chloronitrobenzene"]["cas"] for n in cas} == cas
    item = next(e for e in _load("coverage.yaml", KIT)["entries"] if e["id"] == "chloronitrobenzenes")
    cover = item["covered_by"][0]
    assert item["tier"] == 2 and cover["process"] == "chloronitrobenzenes-1"
    assert "NOT covered: 3-chloronitrobenzene" in cover["note"]
    bench = _load("benchmarks/chlorinated-organics.yaml", KIT)
    entry = next(d for d in bench["datasets"] if d["process"] == "chloronitrobenzenes-1")
    assert entry["dataset"] == _load("lca/dataset.yaml")["id"] and len(entry["kpis"]) >= 2
    isomers = sum(sum(mass[s].values()) for s in ("S36", "S49", "S40"))
    _stated(mass["S1"]["CB"] / isomers, "DESIGN.md", r"meta-rich cut: chlorobenzene ([\d.]+)")
    _stated(mass["S2"]["HNO3"] / isomers, "DESIGN.md", r"and nitric acid ([\d.]+) kg/kg, against")
    # the plant's stated t/a times its concentration, per 30 kt/a: pure component, one value, no width
    for kpi, tonnes, strength in (("chlorobenzene", 21742.56, 0.99), ("nitric-acid", 12314.88, 0.98)):
        (reference,) = bench["kpis"][f"chloronitrobenzene-specific-{kpi}"]["references"]
        assert reference["range"] == [round(tonnes * strength / 30000, 4)] * 2
    for form in ("1-action-item", "2-engineering-hold", "3-technical-query", "4-design-change"):
        assert '- "chloronitrobenzenes-1"' in (KIT / f".github/ISSUE_TEMPLATE/{form}.yml").read_text(encoding="utf-8")
