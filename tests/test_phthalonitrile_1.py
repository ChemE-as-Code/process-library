"""phthalonitrile-1 (#1506): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core) are read as YAML and checked:

- the reactor's conversions follow from the masses of EP 0 222 249 B1, Example 1;
- o-xylene and ammonia per kg of product, recomputed from the yields, the recoveries and the
  nitrogen balance alone, agree with the feeds of the converged flowsheet;
- every component and element closes over the plant, the recycles are consistent;
- the reactor's steam (core) agrees with the formation enthalpies within the 1 % DESIGN.md states;
- the oxidiser's recovered heat and casing loss add up to what its gas gives up, and only the
  recovered part is credited against the bought steam;
- the feed is above the upper limit of the ambient-temperature Le Chatelier screening and the stated
  limits are the calculated ones; this does not establish whether the feed is outside the flammable
  range at reactor conditions, and README.md and the equipment list say so;
- no steam leaves the plant, so the LCI allocates nothing, and lca/README.md says so;
- the figures of DESIGN.md and README.md are those of the flowsheet; links, registry, coverage,
  benchmarks and issue forms name the process.
"""

from __future__ import annotations

import csv
import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "phthalonitrile-1"

# EP 0 222 249 B1, Example 1: parts by mass
OX_IN, PN_OUT, OTN_OUT, PN_FROM_OTN = 2687.0, 2581.0, 195.0, 170.0


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


def _stated(value: float, rel: str, pattern: str) -> None:
    """*value* rounds to the number *pattern* (one group) finds in *rel*, to its digits."""
    found = re.search(pattern, _text(rel))
    assert found, f"{rel}: no match for {pattern!r}"
    text = found.group(1)
    decimals = len(text.split(".")[1]) if "." in text else 0
    assert value == pytest.approx(float(text), abs=0.5 * 10**-decimals + 1e-9), f"{pattern}: {value} against {text}"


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
def kmol(states, comps) -> dict[str, dict[str, float]]:
    out = {}
    for sid, state in states.items():
        if "flow" not in state:
            continue
        comp = state["composition"]
        assert comp["basis"] == "mole_fraction"
        mm = sum(x * comps[k]["molar_mass"] for k, x in comp["values"].items())
        out[sid] = {k: state["flow"]["value"] * x / mm for k, x in comp["values"].items()}
    return out


@pytest.fixture(scope="module")
def reactions() -> dict[str, dict]:
    return {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}


@pytest.fixture(scope="module")
def recovery(sheet) -> dict[str, dict]:
    return {s["id"]: s["recovery"]["outlets"] for s in sheet["steps"] if "recovery" in s}


@pytest.fixture(scope="module")
def balance():
    spec = importlib.util.spec_from_file_location("phthalonitrile_1_balance", PROCESS / "scripts/balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_slate_is_the_patents_example(reactions, comps):
    m = {k: c["molar_mass"] for k, c in comps.items()}
    x = {i: r["conversion"]["value"] for i, r in reactions.items()}
    fed = OX_IN / m["OX"]
    assert x["AMMOX"] == pytest.approx(PN_OUT / m["PN"] / fed, abs=2e-5)
    assert x["OTN_F"] == pytest.approx(OTN_OUT / m["OTN"] / fed, abs=2e-5)
    assert x["OTN_PN"] == pytest.approx((PN_FROM_OTN / m["PN"]) / (OTN_OUT / m["OTN"]), abs=2e-5)
    on_ox = [r["conversion"]["value"] for r in reactions.values() if r["conversion"]["key"] == "OX"]
    assert sum(on_ox) == pytest.approx(1.0, abs=1e-5)
    # the source's overall figure, 84.8 mol% on converted o-xylene, which full conversion reproduces
    assert x["AMMOX"] + x["OTN_F"] * x["OTN_PN"] == pytest.approx(0.848, abs=5e-4)
    for i in ("AMMOX", "OTN_F", "OTN_PN"):
        assert "EP 0 222 249 B1" in reactions[i]["conversion"]["source"]
    for i in ("OX_CO2", "OX_CO", "OX_HCN", "NH3_OX", "PI_F"):
        assert "ASSUMED" in reactions[i]["conversion"]["source"]


def test_reactions_are_balanced_in_mass(reactions, comps):
    for i, r in reactions.items():
        change = sum(nu * comps[k]["molar_mass"] for k, nu in r["stoichiometry"].items())
        size = sum(abs(nu) * comps[k]["molar_mass"] for k, nu in r["stoichiometry"].items())
        assert abs(change) < 1e-4 * size, i


def test_o_xylene_and_ammonia_from_yields_and_losses(kmol, states, reactions, recovery, comps):
    """The feeds, without the flowsheet's recycle solution: only yields, splits and the product."""
    x = {i: r["conversion"]["value"] for i, r in reactions.items()}
    product = states["S15"]["flow"]["value"]
    pn_product = kmol["S15"]["PN"]
    back = recovery["V301"]["organic"]["OTN"]  # o-tolunitrile returned per pass
    # per kmol o-xylene: o-tolunitrile made, fully converted when returned
    otn_returned = back * x["OTN_F"]
    pn_made = x["AMMOX"] + otn_returned * x["OTN_PN"]
    # phthalonitrile lost from the quench and the dryer returns with the organics: none is lost
    assert recovery["V301"]["organic"]["PN"] == 1.0
    ox = pn_product / pn_made
    assert ox == pytest.approx(kmol["S1"]["OX"], rel=1e-3)
    assert ox * comps["OX"]["molar_mass"] / product == pytest.approx(0.962, abs=1e-3)

    # nitrogen: into the products and burnt with them, burnt to N2, and the slip of the recovery
    n_organic = 2 * x["AMMOX"] + x["OTN_F"] + x["PI_F"] + 8 * x["OX_HCN"] + otn_returned * x["OTN_PN"]
    # The feed is 25.77 kmol per kmol o-xylene, 2 % of it burnt; the slip is taken on what is left
    ratio = 25.77
    left = ratio * (1 - x["NH3_OX"]) - n_organic
    slip = left * (1 - recovery["A301"]["vapour"]["NH3"])
    purge = left * (1 - recovery["C303"]["top"]["NH3"])
    ammonia = ox * (n_organic + ratio * x["NH3_OX"] + slip + purge)
    assert ammonia == pytest.approx(kmol["S4"]["NH3"], rel=2e-3)
    assert ammonia * comps["NH3"]["molar_mass"] / product == pytest.approx(0.366, abs=1e-3)
    # above the stoichiometric floors
    assert ox > pn_product and ammonia > 2 * pn_product


def _elements(formula: str) -> dict[str, float]:
    return {e: float(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)}


def test_the_plant_closes_per_element(kmol, comps):
    def total(sids):
        out: dict[str, float] = {}
        for sid in sids:
            for k, v in kmol[sid].items():
                for e, n in _elements(comps[k]["formula"]).items():
                    out[e] = out.get(e, 0.0) + n * v
        return out

    fed, left = total(["S1", "S4", "S6", "S29", "S30"]), total(["S15", "S23", "S32"])
    assert set(fed) == {"C", "H", "N", "O", "Ar"}
    for e, v in fed.items():
        assert left[e] == pytest.approx(v, rel=1e-3), e


def test_the_ammonia_loop(kmol, recovery, reactions):
    feed = kmol["S8"]
    assert feed["NH3"] / feed["OX"] == pytest.approx(25.77, rel=1e-3)
    assert feed["O2"] / feed["OX"] == pytest.approx(5.0, rel=1e-3)
    assert kmol["S9"]["O2"] > 0
    assert kmol["S19"]["NH3"] + kmol["S4"]["NH3"] == pytest.approx(feed["NH3"], rel=1e-3)
    # what returns of the unconverted ammonia is the two recoveries in series
    returned = kmol["S19"]["NH3"] / kmol["S9"]["NH3"]
    splits = recovery["A301"]["vapour"]["NH3"] * recovery["C303"]["top"]["NH3"]
    assert returned == pytest.approx(splits, abs=1e-4)
    # and the make-up replaces the ammonia consumed and the two losses
    consumed = feed["NH3"] - kmol["S9"]["NH3"]
    tail_gas, wastewater = kmol["S18"]["NH3"], kmol["S23"]["NH3"]
    make_up = kmol["S4"]["NH3"]
    assert make_up == pytest.approx(consumed + tail_gas + wastewater, rel=1e-3)
    text = "DESIGN.md"
    _stated(100 * returned, text, r"Together ([\d.]+) % of the reactor's unconverted ammonia returns")
    _stated(kmol["S19"]["NH3"], text, r"S19 over S9: ([\d.]+) of")
    _stated(kmol["S9"]["NH3"], text, r"S19 over S9: [\d.]+ of ([\d.]+) kmol/h")
    _stated(reactions["NH3_OX"]["conversion"]["value"] * feed["NH3"], text, r"of which ([\d.]+) burnt")
    _stated(consumed, text, r"D-004\) \| ([\d.]+) \|")
    _stated(tail_gas, text, r"burnt in H-401 \| ([\d.]+) \|")
    _stated(wastewater, text, r"wastewater \(S23\) \| ([\d.]+) \|")
    _stated(make_up, text, r"kg per kg product \| ([\d.]+) \|")


def test_reactor_steam_agrees_with_the_formation_enthalpies(states, balance):
    out, info = balance.calculate()
    q4 = states["Q4"]["duty"]
    assert q4["provenance"] == "calculated"  # core's
    assert info["Q4 from formation enthalpies kW"] == pytest.approx(q4["value"], rel=0.01)
    assert info["Q6 from formation enthalpies kW"] == pytest.approx(states["Q6"]["duty"]["value"], rel=0.01)
    assert info["firebox K"] > 1073
    # the script's values are those typed in the flowsheet
    for sid, values in out.items():
        for name, value in values.items():
            tolerance = 0.5 if name == "temperature" else 1.0 + 0.005 * abs(value)
            assert states[sid][name]["value"] == pytest.approx(value, abs=tolerance), (sid, name)
    text = "DESIGN.md"
    _stated(q4["value"], text, r"and (\d+) kW leaves as steam")
    _stated(info["reaction heat at 298.15 K kW"], text, r"the reactor (\d+) kW with its burning")


def test_the_oxidiser_heat_balance_closes_with_its_loss(sheet, states, kmol, comps, balance):
    """Recomputed here from the streams: combustion + gas in - gas out = steam + casing loss."""
    t0 = 298.15

    def sensible(sid):  # kW above 298.15 K, ideal gas
        t = states[sid]["temperature"]["value"]
        return sum(n * 8.314462618 * c * (t ** (i + 1) - t0 ** (i + 1)) / (i + 1)
                   for k, n in kmol[sid].items()
                   for i, c in enumerate(comps[k]["ideal_gas"]["cp_R"])) / 3600

    released = sum((kmol["S31"][k] - kmol["S32"][k]) * comps[k]["ideal_gas"]["dHf_298"] for k in comps) / 3600
    given_up = released + sensible("S31") - sensible("S32")
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}
    assert duty["Q15"] == pytest.approx(0.03 * released, abs=0.1)
    assert duty["Q6"] + duty["Q15"] == pytest.approx(given_up, abs=1.0)
    # the loss is no steam: tight enough to fail if it were counted (24 kW)
    assert duty["Q6"] == pytest.approx(given_up - 0.03 * released, abs=1.0)
    ends = {s["id"]: (s["from"], s["to"]) for s in sheet["streams"]}
    assert ends["Q15"] == ("R401.loss", "AMBIENT.r401")
    # the stripper: own steam and bought steam make up its duty, the loss does not
    stripper = balance.calculate()[1]["stripper duty kW"]
    assert duty["Q4"] + duty["Q5"] + duty["Q6"] + duty["Q7"] == pytest.approx(stripper, abs=0.5)
    into = {i for i, (_, to) in ends.items() if to.startswith("A301.") and i.startswith("Q")}
    assert into == {"Q3", "Q4", "Q5", "Q6", "Q7"}  # Q3 is power
    # and the bought steam of the inventory is that of the flowsheet
    with (PROCESS / "lca/inventory.csv").open(encoding="utf-8") as f:
        inventory = {row["key"]: float(row["quantity"]) for row in csv.DictReader(f)}
    bought = sum(duty[q] for q in ("Q7", "Q8", "Q9", "Q10")) / states["S15"]["flow"]["value"]
    assert inventory["feed:MPS"] == pytest.approx(bought, rel=1e-4)
    text = "DESIGN.md"
    _stated(released, text, r"burning releases (\d+) kW")
    _stated(given_up, text, r"gives up (\d+) kW")
    _stated(duty["Q15"], text, r"3 % loss, (\d+) kW through")
    _stated(duty["Q6"], text, r"so (\d+) kW raises steam")
    _stated(duty["Q7"], text, r"D-201 \| (\d+) /")


def test_the_feed_is_above_the_ambient_le_chatelier_upper_limit(balance):
    """A screening with limits at ambient temperature, not a statement about reactor conditions."""
    info = balance.calculate()[1]
    fuel, upper = info["fuel vol% of the feed"], info["UFL vol% (Le Chatelier)"]
    assert fuel > 2 * upper
    _stated(fuel, "DESIGN.md", r"the feed is ([\d.]+) vol% fuel")
    _stated(info["LFL vol% (Le Chatelier)"], "DESIGN.md", r"gives ([\d.]+) to")
    _stated(upper, "DESIGN.md", r"gives [\d.]+ to ([\d.]+) vol%")
    caveat = "does not establish whether the feed is outside the flammable range at reactor conditions"
    for rel in ("README.md", "equipment/equipment-list.yaml"):
        assert caveat in _text(rel), rel


def test_no_steam_is_exported_and_nothing_allocated(sheet, states):
    steam = {s["id"]: s["to"] for s in sheet["streams"] if s["id"] in ("Q4", "Q5", "Q6")}
    assert all(to.startswith("A301.") for to in steam.values())
    assert not [p for p in sheet["products"] if p.get("utility", {}).get("kind") == "steam"]
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "none"
    readme = _text("lca/README.md")
    assert "nothing is allocated" in readme and "none is exported" in readme
    own = sum(states[q]["duty"]["value"] for q in ("Q4", "Q5", "Q6"))
    _stated(own, "DESIGN.md", r"All (\d+) kW the plant raises")


def test_stated_consumptions(states, kmol, comps):
    product = states["S15"]["flow"]["value"]
    assert product == pytest.approx(1250, rel=1e-3)
    with (PROCESS / "lca/inventory.csv").open(encoding="utf-8") as f:
        inventory = {row["key"]: float(row["quantity"]) for row in csv.DictReader(f)}
    figures = {
        "feed:OXF": r"o-xylene ([\d.]+) kg, ammonia",
        "feed:AMMF": r"ammonia ([\d.]+) kg, natural gas",
        "feed:NG": r"natural gas ([\d.]+) kg, steam",
        "feed:MPS": r"steam ([\d.]+) kWh, electricity",
        "feed:POWER": r"electricity ([\d.]+) kWh",
        "product:CW": r"cooling ([\d.]+) kWh",
        "product:WW": r"wastewater ([\d.]+) kg",
        "emission:CO2": r"fossil CO2 ([\d.]+) kg",
    }
    for key, pattern in figures.items():
        _stated(inventory[key], "DESIGN.md", pattern)
    assert inventory["feed:OXF"] == pytest.approx(states["S1"]["flow"]["value"] / product, rel=1e-3)
    # the estimated emissions are in the inventory
    for key, pattern in {"emission:NO": r"NO ([\d.]+) g, HCN", "emission:HCN": r"HCN ([\d.]+) g, ammonia",
                         "emission:NH3": r"ammonia ([\d.]+) g, CO"}.items():
        assert inventory[key] > 0
        _stated(1000 * inventory[key], "DESIGN.md", pattern)
    overall = kmol["S15"]["PN"] / kmol["S1"]["OX"]
    _stated(100 * overall, "DESIGN.md", r"Overall ([\d.]+) mol% of the o-xylene")
    _stated(100 * kmol["S15"]["PN"] * comps["PN"]["molar_mass"] / product, "DESIGN.md", r"One grade: ([\d.]+) wt%")


def test_the_library_names_the_process():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    links = _load("lca/mappings.yaml")["exchanges"]
    # the o-xylene of its own column, never mixed xylenes or p-xylene
    assert links["feed:OXF"]["dataset"] == {"path": "processes/p-xylene-1/lca/dataset.yaml", "product": "product:OX"}
    assert links["feed:AMMF"]["dataset"] == {"path": "processes/ammonia-1/lca/dataset.yaml", "product": "product:NH3"}
    slugs = {c["slug"] for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    used = {row["chemical"] for part in manifest["chemistry"].values() for row in part}
    assert used <= slugs
    coverage = _load("coverage.yaml", KIT)
    item = next(e for e in coverage["entries"] if e["id"] == "phthalonitrile")
    assert item["tier"] == 2 and item["covered_by"][0]["process"] == "phthalonitrile-1"
    bench = _load("benchmarks/nitrogen-organics.yaml", KIT)
    entry = next(d for d in bench["datasets"] if d["process"] == "phthalonitrile-1")
    assert entry["dataset"] == _load("lca/dataset.yaml")["id"]
    assert len(entry["kpis"]) >= 2
    for form in ("1-action-item", "2-engineering-hold", "3-technical-query", "4-design-change"):
        assert '- "phthalonitrile-1"' in (KIT / f".github/ISSUE_TEMPLATE/{form}.yml").read_text(encoding="utf-8")
