"""coke-oven-1 (#970): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core) are read as YAML and checked
against what the folder states:

- 160 t/h of dry coke; dry coal, tar, benzole and clean gas per t of coke inside the BREF's ranges;
- mass, C, H, O, N, S and ash close from the coal and the air to all outlets (DESIGN.md D-009);
- the gas burnt under the ovens is no product: its carbon leaves once, with the battery stack;
- the energy shares of the allocation follow from the flows and the heating values (D-011);
- the benchmark binds existing exchange keys, and the two coke users link this dataset;
- soda-ash-1 takes dry coke, 0.98 kg per kg as fired, as this producer sells it (its D-005);
- the process water make-up follows from its source, and an input without a figure is a reported gap,
  never a cut-off of 0 kg (D-008).
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "coke-oven-1"
VM = 22.414

FEEDS = ("S1", "S5", "S6", "S16", "S22")
OUTLETS = ("S8", "S28", "S11", "S26", "S18", "S25", "S23", "S9")
ATOMIC = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06}
ELEMENTS = {"C": {"C": 1}, "S": {"S": 1}, "H2": {"H": 2}, "O2": {"O": 2}, "N2": {"N": 2}, "NB": {"N": 2},
            "H2O": {"H": 2, "O": 1}, "CH4": {"C": 1, "H": 4}, "C2H4": {"C": 2, "H": 4}, "C2H6": {"C": 2, "H": 6},
            "CO": {"C": 1, "O": 1}, "CO2": {"C": 1, "O": 2}, "H2S": {"H": 2, "S": 1}, "NH3": {"N": 1, "H": 3},
            "BZ": {"C": 6, "H": 6}, "TAR": {"C": 10, "H": 8}, "SO2": {"S": 1, "O": 2}}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def kmol() -> dict[str, dict[str, float]]:
    """kmol/h per component of every material stream."""
    mw = {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}
    out = {}
    for stream in _load("process/flowsheet.yaml")["streams"]:
        if stream.get("kind") == "energy":
            continue
        state = stream["state"]["design"]
        flow, comp = float(state["flow"]["value"]), state["composition"]
        x = {k: float(v) for k, v in comp["values"].items()}
        if comp["basis"] == "mass_fraction":
            out[stream["id"]] = {k: flow * v / mw[k] for k, v in x.items()}
        else:
            mean = sum(v * mw[k] for k, v in x.items())
            out[stream["id"]] = {k: flow * v / mean for k, v in x.items()}
    return out


@pytest.fixture(scope="module")
def kg() -> dict[str, float]:
    return {s["id"]: float(s["state"]["design"]["flow"]["value"])
            for s in _load("process/flowsheet.yaml")["streams"] if s.get("kind") != "energy"}


def _element(kmol: dict, streams: tuple[str, ...], element: str) -> float:
    return sum(n * ELEMENTS.get(c, {}).get(element, 0) for s in streams for c, n in kmol[s].items()) * ATOMIC[element]


def test_yields_inside_the_bref_ranges(kg, kmol):
    coke = kg["S8"] / 1000
    assert coke == pytest.approx(160, rel=1e-4)
    dry_coal = (kg["S1"] - kmol["S1"]["H2O"] * 18.015) / coke
    assert 1220 <= dry_coal <= 1350
    assert 26 <= kg["S11"] / coke <= 48
    assert 9.1 <= kg["S26"] / coke <= 14
    assert 0.9 <= kg["S18"] / coke <= 2
    assert 360 <= sum(kmol["S20"].values()) * VM / coke <= 518


@pytest.mark.parametrize("element", sorted(ATOMIC))
def test_elements_close(kmol, element):
    assert _element(kmol, OUTLETS, element) == pytest.approx(_element(kmol, FEEDS, element), rel=1e-4)


def test_mass_and_ash_close(kg, kmol):
    assert sum(kg[s] for s in OUTLETS) == pytest.approx(sum(kg[s] for s in FEEDS), rel=1e-4)
    assert kmol["S8"]["ASH"] == pytest.approx(kmol["S1"]["ASH"], rel=1e-4)


def test_underfiring_gas_is_counted_once(kg, kmol):
    assert kg["S20"] == pytest.approx(kg["S21"] + kg["S28"], rel=1e-5)
    assert _element(kmol, ("S23",), "C") == pytest.approx(_element(kmol, ("S21",), "C"), rel=1e-4)
    exchanges = {e["key"]: e for e in _load("lca/dataset.yaml")["exchanges"]}
    assert exchanges["product:COG"]["amount"] / exchanges["product:COKE"]["amount"] == pytest.approx(kg["S28"] / kg["S8"], rel=1e-4)
    co2 = (kmol["S23"]["CO2"] + kmol["S9"]["CO2"]) * 44.009 / kg["S8"] * 1000
    assert co2 == pytest.approx(159.5, abs=0.1)


def test_energy_shares(kg):
    streams = {"COKE": "S8", "COG": "S28", "TARP": "S11", "BENZ": "S26", "SULF": "S18"}
    lhv = {k: v["energy"] for k, v in _load("lca/lca.yaml")["allocation"]["properties"].items()}
    energy = {k: kg[s] * lhv[k] for k, s in streams.items()}
    shares = {k: v / sum(energy.values()) for k, v in energy.items()}
    assert shares == pytest.approx({"COKE": 0.8416, "COG": 0.1038, "TARP": 0.0413, "BENZ": 0.0129, "SULF": 0.0005}, abs=1e-4)


def test_benchmark_binds_existing_keys():
    binding = next(d for d in _load("benchmarks/iron-steel.yaml", KIT)["datasets"] if d["process"] == "coke-oven-1")
    dataset = _load("lca/dataset.yaml")
    assert binding["dataset"] == dataset["id"]
    keys = {e["key"] for e in dataset["exchanges"]}
    for kpi in binding["kpis"].values():
        for token in kpi["expression"].replace("(", " ").replace(")", " ").split():
            if ":" in token and not token.startswith("const:"):
                assert token in keys, token


@pytest.mark.parametrize("user", ["iron-steel-1", "soda-ash-1"])
def test_coke_users_link_this_producer(user):
    entry = _load("lca/mappings.yaml", KIT / "processes" / user)["exchanges"]["feed:COKE"]
    assert entry["dataset"] == {"path": "processes/coke-oven-1/lca/dataset.yaml", "product": "product:COKE"}


def test_soda_ash_counts_dry_coke():
    """The kiln fires coke with 2 wt% moisture; the product linked here is dry."""
    soda = KIT / "processes" / "soda-ash-1"
    exchanges = {e["key"]: e for e in _load("lca/dataset.yaml", soda)["exchanges"]}
    coke, moisture = exchanges["feed:COKE"], exchanges["feed:COKEW"]
    fuel = _load("process/furnaces.yaml", soda)["furnaces"][0]["fuel"]["ultimate"]["fractions"]
    assert fuel["moisture"] == 0.02
    assert coke["amount"] / (coke["amount"] + moisture["amount"]) == pytest.approx(0.98, abs=1e-4)
    assert coke["amount"] + moisture["amount"] == pytest.approx(3648.0, abs=0.1)  # as fired (D-004)
    assert "H2O" not in coke["composition"]["fractions"]
    assert coke["composition"]["fractions"]["C"] == pytest.approx(fuel["C"] / 0.98, abs=1e-5)
    assert moisture["free"] is True
    assert "H2O" not in next(e for e in _load("lca/dataset.yaml")["exchanges"] if e["key"] == "product:COKE")["composition"]["fractions"]


def test_process_water_follows_from_its_source(kg):
    """Lower bound of the BREF's total process water (Table 5.2), less the plant's own condensate."""
    exchanges = {e["key"]: e for e in _load("lca/dataset.yaml")["exchanges"]}
    total = 0.24 * kg["S8"]  # m3/t of coke = kg/kg
    water = exchanges["consumable:process-water"]["amount"]
    assert water == pytest.approx(total - kg["S25"], rel=1e-3)
    assert exchanges["disposal:consumable.process-water"]["amount"] == pytest.approx(water)
    # the condensate is counted once: the two waste water exchanges add up to the BREF's total
    waste = exchanges["product:WW"]["amount"] + exchanges["disposal:consumable.process-water"]["amount"]
    assert waste == pytest.approx(total, rel=1e-3)


def test_unknown_inputs_are_gaps_not_zero_cutoffs():
    study = _load("lca/lca.yaml")
    unknown = {c["id"] for c in study["consumables"] if c["per_year"] == 0}
    assert unknown == {"wash-oil", "caustic-soda", "claus-catalyst", "refractories"}
    assert all("a gap, not zero" in c["missing"] for c in study["consumables"] if c["id"] in unknown)
    gaps = (PROCESS / "lca" / "gaps.csv").read_text(encoding="utf-8")
    assert all(f"consumable:{name},missing" in gaps for name in unknown)
    assert not [c["id"] for c in study["cutoff"] if c.get("direction", "input") == "input" and not c.get("per_year")]


def test_coking_coal_supply():
    mappings = yaml.safe_load((PROCESS / "lca/mappings.yaml").read_text())
    key = mappings["exchanges"]["feed:COAL"]["use"]
    shared = yaml.safe_load((KIT / "lci/mappings.yaml").read_text())["technosphere"]
    feeds = yaml.safe_load((KIT / "lci/open/steel-feeds.yaml").read_text())
    by_id = {a["id"]: a for a in feeds["activities"]}
    blend = by_id[shared[key]["open"]["activity"]]
    coal, = blend["inputs"]
    assert coal["use"] == "hard-coal" and coal["amount"] == 1

    def fossil_co2(activity):
        return sum(e["amount"] for e in activity["emissions"]
                   if e["flow"]["name"] == "Carbon dioxide, fossil")

    # DESNZ 2026 WTT coking coal, kg CO2e/kg delivered (steel-feeds.yaml).
    assert fossil_co2(by_id["hard-coal"]) + fossil_co2(blend) == pytest.approx(0.49773658)
