"""n-butyraldehyde-1 (coverage rank 171): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the column and coolers
solved by DWSIM, the oxo section's duties from scripts/balance.py) are read as YAML, and the
statements the folder makes in DESIGN.md, process.yaml and lca/ are checked against them:

- the design specification for 120 kt/a of n-butanal into C-102 holds, and the product and
  the isobutanal carry the purities of DESIGN.md D-005;
- the specific consumptions stated in process.yaml and the README follow from the streams;
- 99.3 % of the propylene fed becomes aldehyde (D-004), n/iso 18.8 : 1 by mole;
- DESIGN.md D-007's duty table matches every energy stream, and the steam, cooling water and
  power per kg are as stated;
- C-102's feed is let down across a valve and two-phase, and the column is sized for it (D-014);
- the LCI's energy allocation (with the off-gas as a co-product) follows from the streams, the
  synthesis gas links to the shared stoichiometric estimate proxy, and the consumer
  trimethylolpropane-1 links to the product with its n-butanal content (ADR 0043);
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "n-butyraldehyde-1"
DATASET_ID = "n-butyraldehyde-by-propylene-hydroformylation-aqueous-rh-tppts-and-n-iso-butanal-distillation-120-kt-a"


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def duties(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


def _kg(state: dict, mw: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(v * mw[c] for c, v in x.items())
        return {c: flow * v * mw[c] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _kmol(state: dict, mw: dict) -> dict[str, float]:
    return {c: v / mw[c] for c, v in _kg(state, mw).items()}


def _flow(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def test_rate_and_purities(streams, mw):
    """D-002, D-005: 120 kt/a of n-butanal into C-102 in 8000 h; product 98.7 wt% n-butanal with
    0.2 wt% isobutanal; isobutanal 99.9 wt%."""
    assert _kg(streams["S17"], mw)["NBAL"] * 8000 / 1000 == pytest.approx(120000, rel=1e-4)
    product = _kg(streams["S21"], mw)
    total = sum(product.values())
    assert product["NBAL"] / total == pytest.approx(0.987, abs=5e-4)
    assert product["IBAL"] / total == pytest.approx(0.002, abs=2e-4)
    iso = _kg(streams["S19"], mw)
    assert iso["IBAL"] / sum(iso.values()) >= 0.998


@pytest.mark.parametrize(("sid", "per_kg"), [
    ("S1", 0.622), ("S2", 0.462), ("S4", 0.011), ("S19", 0.051), ("S22", 0.032), ("S16", 0.011),
])
def test_specific_flows_as_stated(streams, sid, per_kg):
    """process.yaml chemistry notes and the README, per kg of product before allocation."""
    assert _flow(streams, sid) / _flow(streams, "S21") == pytest.approx(per_kg, rel=0.05)


def test_propylene_to_aldehydes_and_n_iso(streams, mw):
    """D-004: 99.3 % of the propylene fed becomes aldehyde (the heavies are two aldehydes each);
    n/iso 18.8 : 1 by mole."""
    out = [_kmol(streams[s], mw) for s in ("S16", "S19", "S21", "S22")]
    nbal = sum(n.get("NBAL", 0.0) for n in out) + 2 * sum(n.get("BUBU", 0.0) for n in out)
    ibal = sum(n.get("IBAL", 0.0) for n in out)
    c3 = _kmol(streams["S1"], mw)["C3H6"]
    assert (nbal + ibal) / c3 == pytest.approx(0.993, abs=0.002)
    assert nbal / ibal == pytest.approx(18.8, abs=0.2)


def test_design_table_matches_energy_streams(duties):
    """DESIGN.md D-007's duty table holds every energy stream's duty."""
    text = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table: dict[str, float] = {}
    for ids, values in re.findall(r"^\| ((?:[QP]\d+)(?:, [QP]\d+)*) \| ([\d.]+(?:, [\d.]+)*) \|", text, re.M):
        for sid, value in zip(ids.split(", "), values.split(", "), strict=True):
            table[sid] = float(value)
    assert set(table) == set(duties)
    for sid, value in duties.items():
        assert table[sid] == pytest.approx(value, abs=0.15), sid


def test_cooling_water_and_power_as_stated(sheet, streams, duties):
    """D-007, D-014: 0.148 kWh/kg of MP steam, 0.695 kWh/kg to cooling water, 0.0050 kWh/kg of
    electricity."""
    energy = {s["id"]: s for s in sheet["streams"] if s.get("kind") == "energy"}
    to_cw = sum(duties[i] for i, s in energy.items() if s["to"].startswith("CW."))
    power = sum(duties[i] for i, s in energy.items() if s["from"].startswith("POWER."))
    product = _flow(streams, "S21")
    steam = sum(duties[i] for i, s in energy.items() if s["from"].startswith("MPS."))
    assert to_cw / product == pytest.approx(0.695, abs=0.001)
    assert power / product == pytest.approx(0.0050, abs=0.0001)
    assert steam / product == pytest.approx(0.148, abs=0.001)


def test_c102_feed_is_let_down_and_two_phase(sheet, streams):
    """D-014: the stripper's liquid S23 passes the let-down valve and enters C-102 two-phase, colder
    than it left the stripper."""
    ends = {s["id"]: (s["from"], s["to"]) for s in sheet["streams"]}
    assert ends["S23"] == ("C102V.org", "VLV102.in") and ends["S17"] == ("VLV102.out", "C102.feed")
    before, after = streams["S23"], streams["S17"]
    assert before["phase"]["value"] == "liquid" and after["phase"]["value"] == "two-phase"
    assert before["pressure"]["value"] == streams["S14"]["pressure"]["value"]
    assert after["pressure"]["value"] == 200
    assert after["temperature"]["origin"] == "simulated"
    assert after["temperature"]["value"] == pytest.approx(370.7, abs=0.5)
    assert after["flow"]["value"] == pytest.approx(before["flow"]["value"])


def test_c102_is_sized_for_the_true_feed(duties):
    """D-014: the RADFRAC duties with the liquid feed; R-101's heat and MP steam make up the
    reboiler; DWSIM's shortcut column at the design reflux is within the 5 % of a cross-check."""
    assert duties["Q8"] == 9921 and duties["Q5"] == 10025
    assert duties["Q1"] + duties["Q17"] + duties["Q19"] == pytest.approx(duties["Q8"], abs=0.2)
    assert duties["Q18"] == 0
    assert _load("process/simulation.yaml")["specs"]["C102"]["reflux_ratio"] == 110
    run = _load("process/simulation-run.json")["cases"]["design"]
    column = next(u for u in run["units"] if u["id"] == "C102")["results"]
    assert run["converged"]
    assert column["reboiler_kW"] == pytest.approx(duties["Q8"], rel=0.05)
    assert column["condenser_kW"] == pytest.approx(duties["Q5"], rel=0.05)


def _balance():
    spec = importlib.util.spec_from_file_location("nbal_balance", PROCESS / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_allocation_and_links(streams, mw):
    """D-009 amendment: the off-gas is an exported fuel, a co-product allocated by LHV with the
    two butanals (from the formation enthalpies of scripts/balance.py, CO2 and H2O(g) of CODATA);
    the synthesis gas links to the shared estimate proxy, so the plant has no gap left."""
    bal = _balance()
    atoms = {"C3H6": (3, 6), "C3H8": (3, 8), "CO": (1, 0), "H2": (0, 2), "NBAL": (4, 8),
             "IBAL": (4, 8), "BUBU": (8, 16)}

    def energy(sid, gas):  # MJ/h
        total = 0.0
        for c, n in _kmol(streams[sid], mw).items():
            if c not in atoms:
                continue
            hf = bal.HF[c] + (bal.HVAP[c] if gas and c not in bal.GASES else 0.0)
            nc, nh = atoms[c]
            total += n * -(nc * -393510.0 + nh / 2 * -241826.0 - hf)
        return total / 1000

    e = {"NBAL": energy("S21", False), "IBAL": energy("S19", False), "OFFGAS": energy("S22", True)}
    lca = _load("lca/lca.yaml")
    shares = lca["allocation"]["shares"]
    assert lca["allocation"]["method"] == "shares" and "deviation" in lca["allocation"]
    assert set(shares) == set(e)
    for k, v in e.items():
        assert shares[k] == pytest.approx(v / sum(e.values()), abs=1e-4), k
    assert "OFFGAS" in lca["allocation"]["substitution"]
    flows = {f["key"]: f for f in lca["flows"]}
    assert "product:OFFGAS" not in flows
    assert "synthesis-gas-h2-co-1-1" in flows["feed:SYN"]["missing"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:C3"]["dataset"]["path"] == "processes/propylene-pdh-1/lca/dataset.yaml"
    assert maps["feed:SYN"]["use"] == "synthesis-gas-h2-co-1-1"
    chemistry = {i["inventory_key"]: i for g in ("inputs", "outputs") for i in _load("process.yaml")["chemistry"][g]}
    assert chemistry["feed:SYN"]["chemical"] == "synthesis-gas/h2-co-1-1"
    assert chemistry["product:OFFGAS"] == {**chemistry["product:OFFGAS"], "chemical": "oxo-off-gas", "role": "co-product"}


def test_syngas_proxy_is_stoichiometric():
    """The shared proxy: CH4 + CO2 -> 2 CO + 2 H2 by the registry's molar masses, the methane
    counted by volume at natural-gas-kg's density, the reforming heat as fired natural-gas heat;
    acetylene-1's H2-rich gas is another grade."""
    mappings = _load("lci/mappings.yaml", KIT)
    proxy = mappings["proxies"]["synthesis-gas-h2-co-1-1"]
    reg = {c["slug"]: c for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    m = {s: reg[s]["properties"]["molar_mass"]["value"] for s in ("methane", "carbon-dioxide", "carbon-monoxide", "hydrogen")}
    gas = 2 * m["carbon-monoxide"] + 2 * m["hydrogen"]
    assert m["methane"] + m["carbon-dioxide"] == pytest.approx(gas, abs=0.002)
    amounts = {i.get("use") or i["dataset"]["product"]: i["amount"] for i in proxy["inputs"]}
    density = 1 / mappings["proxies"]["natural-gas-kg"]["inputs"][0]["amount"]
    assert amounts["natural-gas-m3"] * density == pytest.approx(m["methane"] / gas, abs=1e-5)
    assert amounts["product:CO2"] == pytest.approx(m["carbon-dioxide"] / gas, abs=1e-6)
    assert proxy["chemical"] == "synthesis-gas" and proxy["basis"] == "non-mass"
    assert "reforming heat" in proxy["source"]
    # the reforming heat as fired natural-gas heat at the standard reaction enthalpy
    # (CH4 -74.873 NIST-JANAF; CO2 -393.51, CO -110.53 kJ/mol CODATA), MJ per kg of gas
    dh = 2 * -110.53 - (-74.873) - (-393.51)
    assert amounts["heat-natural-gas-furnace"] == pytest.approx(dh / gas, abs=1e-4)
    assert mappings["technosphere"]["heat-natural-gas-furnace"]["activity"]["unit"] == "megajoule"
    grades = {g["slug"] for g in reg["synthesis-gas"]["grades"]}
    assert {"h2-co-1-1", "acetylene-pox"} <= grades
    assert _load("chemicals/chemicals.yaml", KIT)["flow_grades"]["acetylene-1/product:SYNGAS"] == "synthesis-gas/acetylene-pox"


def test_rhodium_consumable_and_ligand_cutoff(streams):
    """D-009 amendment: rhodium at the open upper bound of 1 ppb of the aldehyde made, linked to
    rhodium; the TPPTS make-up an unsourced catalyst cut-off."""
    lca = _load("lca/lca.yaml")
    rh = next(c for c in lca["consumables"] if c["id"] == "rhodium-loss")
    aldehydes = (_flow(streams, "S21") + _flow(streams, "S19")) * lca["operation"]["hours_per_year"]
    assert rh["per_year"] == pytest.approx(1e-9 * aldehydes, rel=1e-3)
    assert rh["metals"] == {"Rh": 1.0} and rh["catalyst"] is True
    assert _load("lca/mappings.yaml")["exchanges"]["consumable:rhodium-loss"]["use"] == "rhodium"
    assert any(c["id"] == "tppts-make-up" and c.get("catalyst") for c in lca["cutoff"])


def test_property_package_substitution_recorded():
    """D-008 amendment: NRTL recorded as the accepted substitute for UNIFAC."""
    sim = _load("process/simulation.yaml")
    assert sim["property_package"] == "NRTL"
    assert "accepted by the owner" in sim["method_selection"]["substitution"]


def test_consumer_trimethylolpropane_links_the_n_butanal_content():
    """D-009, ADR 0043: trimethylolpropane-1's feed:BA links to product:NBAL with the n-butanal
    fraction the dataset's product carries."""
    dataset = _load("lca/dataset.yaml")
    assert dataset["id"] == DATASET_ID
    product = next(e for e in dataset["exchanges"] if e["key"] == "product:NBAL")
    fraction = product["composition"]["fractions"]["NBAL"]
    link = _load("processes/trimethylolpropane-1/lca/mappings.yaml", KIT)["exchanges"]["feed:BA"]
    assert link["dataset"] == {"path": "processes/n-butyraldehyde-1/lca/dataset.yaml", "product": "product:NBAL"}
    assert link["content"]["component"] == "NBAL"
    assert link["content"]["fraction"] == pytest.approx(fraction, abs=1e-6)


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert {"n-butyraldehyde", "isobutyraldehyde", "propylene", "synthesis-gas"} <= chems
    cov = _load("coverage.yaml", KIT)["entries"]
    entry = next(e for e in cov if e["id"] == "n-butyraldehyde")
    assert entry["rank"] == 171 and entry["covered_by"][0]["process"] == "n-butyraldehyde-1"
    bench = _load("benchmarks/oxygenates.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "n-butyraldehyde-1")
    assert binding["dataset"] == DATASET_ID and len(binding["kpis"]) >= 2
    assert "[`n-butyraldehyde-1`](processes/n-butyraldehyde-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"requires: cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_text_files_are_lf():
    crlf = [p.relative_to(PROCESS).as_posix() for p in PROCESS.rglob("*")
            if p.is_file() and ".claude" not in p.parts and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
            and b"\r\n" in p.read_bytes()]
    assert crlf == []
