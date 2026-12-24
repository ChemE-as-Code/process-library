"""propylene-oxide-sm-1 (#1520): the folder's stated numbers against its own flowsheet.

Fast and without core: the propagated streams and the duties of scripts/balance.py are read as
YAML, and what DESIGN.md, README.md, process.yaml and lca/ state is checked against them:

- the design specifications hold (300 kt/a, 4 mol% oxygen in the off-gas, 11 mol propylene per mol
  hydroperoxide, 5 % hydrogen purge);
- C, H, O, N and Na balance over every reactor and over the plant, and the three recycles leave
  no difference at the nodes that close them;
- E-301's vent and condensate are near vapour-liquid equilibrium at their stated temperatures, and
  no stream is cooled too close to the supply temperature of its coolant;
- the off-gas of the oxidation carries no more water than there is (Q3), and the neutralisation
  of the caustic wash releases heat (Q6);
- the purities, the styrene to propylene oxide ratio, the specific consumptions and the
  allocation shares are the ones stated;
- the feeds link to their library producers, no consumer of propylene oxide or styrene moved here,
  and the coverage entries and issue forms name the process.
"""

from __future__ import annotations

import importlib.util
import re
from collections import Counter
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
NAME = "propylene-oxide-sm-1"
PROCESS = KIT / "processes" / NAME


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
def kmol(sheet, comps) -> dict[str, dict[str, float]]:
    out = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        state = s["state"]["design"]
        x, flow = state["composition"]["values"], state["flow"]["value"]
        if state["composition"]["basis"] == "mole_fraction":
            total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
            out[s["id"]] = {c: total * v for c, v in x.items()}
        else:
            out[s["id"]] = {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}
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


@pytest.fixture(scope="module")
def balance():
    """scripts/balance.py as a module; it imports thermo only when it needs a property."""
    spec = importlib.util.spec_from_file_location("posm_balance", PROCESS / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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
    assert kg["S29"] * 8000 / 1000 == pytest.approx(300000, rel=1e-4)
    assert kmol["S7"]["O2"] / sum(kmol["S7"].values()) == pytest.approx(0.04, rel=1e-3)
    assert kmol["S19"]["C3"] / kmol["S19"]["EBHP"] == pytest.approx(11, rel=1e-4)
    assert kmol["S48"]["H2"] / kmol["S46"]["H2"] == pytest.approx(0.05, rel=1e-3)
    assert kmol["S12"]["NAOH"] / kmol["S11"]["BZA"] == pytest.approx(1.1, rel=1e-3)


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
    assert {"R101", "R201", "R301", "R501", "R601", "X101"} <= set(steps)
    feeds = [s for t in sheet["feeds"] for s in out.get(t["id"], [])]
    products = [s for t in sheet["products"] for s in into.get(t["id"], [])]
    for name, a, b in [*((s, into[s], out[s]) for s in steps), ("plant", feeds, products)]:
        left, right = _elements(kmol, comps, a), _elements(kmol, comps, b)
        for e in left | right:
            assert right[e] == pytest.approx(left[e], rel=2e-5, abs=0.01), (name, e)


def test_the_three_recycles_are_tears_and_close(sheet, kg):
    assert {t["stream"] for t in sheet["tears"]} == {"S3", "S18", "S49"}
    into, out = _ends(sheet)
    for node in ("M402", "E301", "V601"):
        assert sum(kg[s] for s in out[node]) == pytest.approx(sum(kg[s] for s in into[node]), rel=1e-5)


# Vapour pressure of propylene, kPa (thermo 0.6.1, by CAS number)
PROPYLENE_PSAT = {300.15: 1213.0, 313.15: 1648.4}


def test_the_propylene_vent_meets_its_vapour_liquid_equilibrium(sheet, kmol):
    state = {s["id"]: s["state"]["design"] for s in sheet["streams"] if s.get("kind") != "energy"}
    vent, liquid = kmol["S25"], kmol["S18"]
    t, p = state["S25"]["temperature"]["value"], state["S25"]["pressure"]["value"]
    y = vent["C3"] / sum(vent.values())
    # Raoult's law is the lower bound; the real gas and the pressure on the liquid add up to 10 %
    ideal = PROPYLENE_PSAT[t] / p
    assert ideal <= y <= 1.10 * ideal
    # the drum: propylene must condense at S18's conditions, and the condensate dissolves oxygen
    t, p = state["S18"]["temperature"]["value"], state["S18"]["pressure"]["value"]
    assert PROPYLENE_PSAT[t] < p
    assert 0.0014 < liquid["O2"] / sum(liquid.values()) < 0.0020


def test_a_gas_carries_no_more_vapour_than_there_is(balance):
    # nothing runs out: both saturated
    load = balance.vapour_load(90.0, {"A": 0.04, "B": 0.06}, {"A": 100.0, "B": 100.0})
    assert load == pytest.approx({"A": 4.0, "B": 6.0})
    # B runs out: all of it is in the gas, and A saturates the smaller gas
    load = balance.vapour_load(90.0, {"A": 0.04, "B": 0.06}, {"A": 100.0, "B": 1.0})
    assert load == pytest.approx({"A": 0.04 * 91.0 / 0.96, "B": 1.0})
    # above the boiling point everything there is evaporates
    assert balance.vapour_load(90.0, {"A": 1.2}, {"A": 5.0}) == {"A": 5.0}


# Vapour pressures of water and ethylbenzene, kPa (thermo 0.6.1, by CAS number)
OFF_GAS_PSAT = {313.15: {"H2O": 7.38, "EB": 2.87}, 283.15: {"H2O": 1.23, "EB": 0.51}}


def test_the_off_gas_chiller_condenses_only_the_water_there_is(sheet, kmol, balance):
    """Q3 by hand: with the gas saturated with water at 313 K it was 1.05 MW too large."""
    state = {s["id"]: s["state"]["design"] for s in sheet["streams"]}
    p, t_vent = state["S7"]["pressure"]["value"], state["S7"]["temperature"]["value"]
    dry = sum(kmol["S7"][c] for c in ("O2", "N2", "CO2"))
    there = {"H2O": kmol["S7"]["H2O"] + kmol["S8"]["H2O"], "EB": kmol["S6"]["EB"]}
    warm, cold = (balance.vapour_load(dry, {c: v / p for c, v in OFF_GAS_PSAT[t].items()}, there) for t in (313.15, t_vent))
    assert dry * OFF_GAS_PSAT[313.15]["H2O"] / p > 2 * there["H2O"]  # saturation needs more than there is
    assert warm["H2O"] == pytest.approx(there["H2O"])
    assert cold["H2O"] == pytest.approx(kmol["S7"]["H2O"], rel=0.02)
    # MJ/kmol: 29.2 kJ/(kmol K) for the gas; heat of vaporisation at 283 K and 30 K of vapour cooling
    by_hand = dry * 0.0292 * 30.0 + sum((warm[c] - cold[c]) * h + cold[c] * s for c, h, s in (("H2O", 45.6, 1.0), ("EB", 47.0, 3.8)))
    assert state["Q3"]["duty"]["value"] == pytest.approx(by_hand / 3.6, rel=0.03)


def test_the_neutralisation_releases_heat(balance, monkeypatch):
    """R-201 (Q6): aqueous ions, so acid and caustic release what H+ and OH- do, whatever the acid's value."""
    water = -285.83e3  # kJ/kmol, liquid at 298.15 K
    for acid in (-374.0e3, 0.0):
        monkeypatch.setattr(balance, "hf_liquid", lambda c, acid=acid: {"BZA": acid}[c])
        released = acid + balance.hl("NAOH", 298.15) - balance.hl("NABZ", 298.15) - water
        assert released == pytest.approx(55.8e3, rel=0.005)
    assert "releases 55.8 kJ/mol" in _text("DESIGN.md")


def test_no_stream_is_cooled_to_its_coolants_supply_temperature(sheet):
    """A step on cooling water alone leaves 10 K, one that also has chilled water 4 K."""
    supply = {t["id"]: t["utility"]["supply_temperature"]["value"] for t in sheet["products"] if t["id"] in ("CW", "CHW")}
    coolants: dict[str, set[str]] = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy" and s["to"].split(".")[0] in supply:
            coolants.setdefault(s["from"].split(".")[0], set()).add(s["to"].split(".")[0])
    assert coolants["C304"] == coolants["E301"] == {"CW", "CHW"}
    for s in sheet["streams"]:
        used = coolants.get(s["from"].split(".")[0]) if s.get("kind") != "energy" else None
        if used:
            limit = supply["CHW"] + 4.0 if "CHW" in used else supply["CW"] + 10.0
            assert s["state"]["design"]["temperature"]["value"] >= limit - 1e-6, s["id"]


def test_the_stated_purities_and_ratio(kmol, kg, comps):
    def wt(sid: str, c: str) -> float:
        return kmol[sid][c] * comps[c]["molar_mass"] / kg[sid] * 100

    assert round(wt("S29", "PO"), 2) in (99.99, 100.0)
    assert wt("S42", "STY") == pytest.approx(99.97, abs=0.01)
    assert wt("S11", "EBHP") == pytest.approx(35, abs=0.3)
    ratio = kg["S42"] / kg["S29"]
    assert ratio == pytest.approx(2.162, abs=0.001)
    assert "2.162 kg styrene" in _text("README.md")
    assert "| styrene / propylene oxide, t/t | 2.16 |" in _text("DESIGN.md")


def test_the_stated_specific_consumptions(kg, utilities):
    po, sm = kg["S29"], kg["S42"]
    readme, design = _text("README.md"), _text("DESIGN.md")
    for sid, digits in (("S1", 3), ("S17", 3)):
        value = f"{kg[sid] / po:.{digits}f} kg"
        assert value in readme and value in design, value
    steam = utilities["MPS"] + utilities["LPS"]
    for value in (f"{steam / po:.2f} kWh", f"{utilities['FH'] / po:.3f} kWh", f"{utilities['POWER'] / po:.3f} kWh"):
        assert value in readme and value in design, value
    assert f"| {utilities['CW'] / po:.2f} kWh rejected |" in design
    assert f"| chilled water | {utilities['CHW'] / po:.3f} kWh |" in design
    assert f"| steam, kWh/t | {steam / sm * 1000:.0f} |" in design
    assert f"| power, kWh/t | {utilities['POWER'] / sm * 1000:.0f} |" in design
    assert f"| ethylbenzene, t/t styrene | {kg['S1'] / sm:.3f} |" in design
    assert f"{steam / sm * 1000:.0f} kWh/t" in _text("process.yaml")


def test_the_allocation_is_by_mass_with_the_stated_shares(kg):
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "mass"
    assert lca["allocation"]["coproducts"] == ["POP", "STP"]
    share = kg["S29"] / (kg["S29"] + kg["S42"])
    lhv = {k: v["energy"] for k, v in lca["allocation"]["properties"].items()}
    energy = kg["S29"] * lhv["POP"] / (kg["S29"] * lhv["POP"] + kg["S42"] * lhv["STP"])
    text = " ".join(lca["allocation"]["deviation"].split())
    assert f"mass {share * 100:.1f} %" in text
    assert f"{energy * 100:.1f} %" in text


def test_the_feeds_link_to_their_producers():
    links = _load("lca/mappings.yaml")["exchanges"]
    producer = {k: v["dataset"]["path"].split("/")[1] for k, v in links.items() if "dataset" in v}
    assert producer == {"feed:EBF": "ethylbenzene-1", "feed:PRF": "propylene-pdh-1", "feed:H2F": "hydrogen-1", "feed:NAF": "chlor-alkali-1"}


def test_no_consumer_was_moved_to_this_producer():
    for path in KIT.glob("processes/*/lca/mappings.yaml"):
        if path.parts[-3] != NAME:
            assert f"processes/{NAME}/" not in path.read_text(encoding="utf-8"), path
    assert f"processes/{NAME}/" not in (KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8")


def test_manifest_coverage_and_forms_name_the_process():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    entries = {e["id"]: e for e in yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]}
    for eid in ("propylene-oxide", "styrene"):
        assert NAME in {c["process"] for c in entries[eid]["covered_by"]}
    for n in ("1-action-item", "2-engineering-hold", "3-technical-query", "4-design-change"):
        assert f'"{NAME}"' in (KIT / ".github" / "ISSUE_TEMPLATE" / f"{n}.yml").read_text(encoding="utf-8")
