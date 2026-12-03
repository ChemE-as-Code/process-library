"""hydrogen-iodide-1 (#149): the folder's stated numbers against its own files.

Fast, without core: the flowsheet's streams (propagated by core) are read as YAML. The numbers
the folder states in DESIGN.md, process.yaml, the README and the design basis are written here as
constants and checked against those streams:

- the equilibrium constant reproduces the NIST-JANAF points it was fitted to, and R-101's outlet
  is at that equilibrium;
- the H2/I2 ratio at the reactor and the nitrogen of the recycle gas are the specifications';
- the separators' shares follow the sublimation and vapour pressures DESIGN.md D-006/D-007 name;
- the iodine, hydrogen and sodium balances close over the plant's boundary;
- the specific consumptions and utilities per kg HI the folder states;
- the Tier 0 dataset is gone, the benchmarks are bound to the flowsheet dataset, the mappings
  link the library producers, and the process is public with CC-BY-4.0 on core 1.13.
"""

from __future__ import annotations

import math
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "hydrogen-iodide-1"
M_I = 126.90

# DESIGN.md SRC-4 (NIST-JANAF, HI(g)): log10 Kf at T for 1/2 H2 + 1/2 I2(g) -> HI
JANAF_LOG_KF = {500: 1.054, 600: 0.953, 700: 0.877, 800: 0.818}
# DESIGN.md SRC-5 (thermo 0.6.1), kPa
PSUB_I2_273 = 0.0040043
PSAT_HI_238 = 103.135
PSAT_HI_313 = 1157.383


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kmol(streams, mw, sid: str) -> dict[str, float]:
    s = streams[sid]
    x = s["composition"]["values"]
    flow = s["flow"]["value"]
    if s["composition"]["basis"] == "mole_fraction":
        total = flow / sum(x[c] * mw[c] for c in x)
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / mw[c] for c, v in x.items()}


def _y(flows: dict[str, float], comp: str) -> float:
    return flows.get(comp, 0.0) / sum(flows.values())


def _duty(streams, *ids: str) -> float:
    return sum(streams[i]["duty"]["value"] for i in ids)


def _ln_k(t: float) -> float:
    k = _load("process/reactions.yaml")["reactions"][0]["equilibrium_constant"]
    return k["a"] + k["b"] / t


def test_equilibrium_constant_reproduces_janaf():
    for t, log_kf in JANAF_LOG_KF.items():
        assert abs(_ln_k(t) - 2 * math.log(10) * log_kf) < 0.015


def test_reactor_outlet_at_equilibrium(streams, mw):
    out = _kmol(streams, mw, "S8")
    q = _y(out, "HI") ** 2 / (_y(out, "H2") * _y(out, "I2"))
    t = streams["S8"]["temperature"]["value"]
    assert t == 623.15
    assert abs(math.log(q) - _ln_k(t)) < 1e-4
    feed = _kmol(streams, mw, "S7")
    assert 1 - out["I2"] / feed["I2"] == pytest.approx(0.964, abs=0.001)  # D-005: 96.4 % per pass


def test_specifications(streams, mw):
    feed = _kmol(streams, mw, "S6")
    assert feed["H2"] / feed["I2"] == pytest.approx(2.7, rel=1e-4)
    assert _y(_kmol(streams, mw, "S23"), "N2") == pytest.approx(0.05, rel=1e-4)
    hi = _kmol(streams, mw, "S20")["HI"] * mw["HI"]
    assert hi * 8000 / 1000 == pytest.approx(1000, rel=1e-5)
    naoh = _kmol(streams, mw, "S25")["NaOH"]
    assert naoh / _kmol(streams, mw, "S24")["HI"] == pytest.approx(1.5, rel=1e-4)


def test_separator_shares_follow_the_vapour_pressures(streams, mw):
    # X-101: iodine at its sublimation pressure at 273.15 K (D-006)
    gas = _kmol(streams, mw, "S12")
    assert streams["S12"]["temperature"]["value"] == 273.15
    y = PSUB_I2_273 / streams["S12"]["pressure"]["value"]
    assert _y(gas, "I2") == pytest.approx(y, rel=0.005)
    # V-102: HI at its vapour pressure at 238.15 K over nearly pure liquid HI (D-007)
    flash = _kmol(streams, mw, "S16")
    assert streams["S16"]["temperature"]["value"] == 238.15
    assert _y(flash, "HI") == pytest.approx(PSAT_HI_238 / streams["S16"]["pressure"]["value"], rel=0.005)
    assert _y(_kmol(streams, mw, "S17"), "HI") > 0.998
    # C-101's vent: HI at its vapour pressure at 313.15 K (D-007)
    vent = _kmol(streams, mw, "S19")
    assert _y(vent, "HI") == pytest.approx(PSAT_HI_313 / streams["S19"]["pressure"]["value"], rel=0.005)


def test_element_balances_close(streams, mw):
    def element(sid, counts):
        f = _kmol(streams, mw, sid)
        return sum(f.get(c, 0.0) * n for c, n in counts.items())

    iodine = {"I2": 2, "HI": 1, "NaI": 1}
    i_in = element("S1", iodine)
    i_out = sum(element(s, iodine) for s in ("S4", "S20", "S28", "S29"))
    assert i_out == pytest.approx(i_in, rel=1e-5)
    hydrogen = {"H2": 2, "HI": 1, "H2O": 2, "NaOH": 1}
    h_in = sum(element(s, hydrogen) for s in ("S1", "S5", "S25", "S26"))
    h_out = sum(element(s, hydrogen) for s in ("S4", "S20", "S28", "S29"))
    assert h_out == pytest.approx(h_in, rel=1e-5)
    sodium = {"NaOH": 1, "NaI": 1}
    assert element("S28", sodium) == pytest.approx(element("S25", sodium), rel=1e-5)


def test_specific_consumptions(streams, mw):
    hi = streams["S20"]["flow"]["value"]
    assert hi == pytest.approx(125.0, rel=1e-6)
    i2 = _kmol(streams, mw, "S1")["I2"] * mw["I2"]
    assert streams["S1"]["flow"]["value"] / hi == pytest.approx(0.995, abs=0.0005)
    assert i2 / hi == pytest.approx(0.993, abs=0.0005)
    assert hi * mw["I2"] / (2 * mw["HI"]) / i2 == pytest.approx(0.999, abs=0.0005)  # efficiency
    h2 = _kmol(streams, mw, "S5")["H2"] * mw["H2"]
    assert streams["S5"]["flow"]["value"] / hi * 1000 == pytest.approx(8.14, abs=0.005)
    assert hi * mw["H2"] / (2 * mw["HI"]) / h2 == pytest.approx(0.982, abs=0.0005)
    assert _duty(streams, "Q1", "Q8", "Q11") / hi == pytest.approx(0.092, abs=0.0005)  # LP steam
    assert _duty(streams, "Q3") / hi == pytest.approx(0.062, abs=0.0005)  # MP steam
    assert _duty(streams, "P1", "P2", "P3", "P4") / hi == pytest.approx(0.076, abs=0.0005)
    assert _duty(streams, "Q2", "Q6", "Q9", "Q12", "Q13") / hi == pytest.approx(0.208, abs=0.0005)
    nai = _kmol(streams, mw, "S28")["NaI"] * mw["NaI"]
    assert nai / streams["S28"]["flow"]["value"] == pytest.approx(0.20, abs=0.005)
    assert streams["S20"]["composition"]["values"]["HI"] > 0.999999 or (
        _kmol(streams, mw, "S20")["HI"] * mw["HI"] / hi > 0.999999
    )


def test_vaporiser_below_iodine_saturation(streams, mw):
    feed = _kmol(streams, mw, "S6")
    p_i2 = _y(feed, "I2") * streams["S6"]["pressure"]["value"]
    assert p_i2 < 70.34  # iodine's vapour pressure at 443.15 K (D-004)
    # E-102 keeps the effluent above its iodine frost point: about 351 K (D-006)
    eff = _kmol(streams, mw, "S10")
    assert _y(eff, "I2") * streams["S10"]["pressure"]["value"] > 1.66  # Psub at 350 K
    assert streams["S10"]["temperature"]["value"] > 351


def test_tier0_dataset_replaced_and_links():
    assert not (PROCESS / "lca" / "datasets").exists() or not any((PROCESS / "lca" / "datasets").iterdir())
    dataset = _load("lca/dataset.yaml")
    keys = {e["key"] for e in dataset["exchanges"]}
    meta = _load("process.yaml")
    for group in ("inputs", "outputs", "utilities"):
        for item in meta["chemistry"][group]:
            assert item["inventory_key"] in keys, item["inventory_key"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:IOD"]["dataset"]["path"] == "processes/iodine-1/lca/dataset.yaml"
    assert maps["feed:H2F"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"
    assert maps["feed:NAOH"]["dataset"]["path"] == "processes/chlor-alkali-1/lca/dataset.yaml"
    for m in maps.values():
        if "dataset" in m:
            assert (KIT / m["dataset"]["path"]).is_file()
    bench = yaml.safe_load((KIT / "benchmarks" / "inorganic-chemicals.yaml").read_text(encoding="utf-8"))
    bound = [p for p in bench["datasets"] if p["process"] == "hydrogen-iodide-1"]
    assert len(bound) == 1 and bound[0]["dataset"] == dataset["id"]


def test_public_and_core_version():
    meta = _load("process.yaml")
    assert meta["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
