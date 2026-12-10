"""nitromethane-1: the folder's stated numbers against its own flowsheet (fast, without core).

- the four product streams carry the stated purities and the mass shares of the allocation (nitromethane 20.8 %);
- the product mix of the crude (S7) follows the published vapour-phase split renormalised (D-003);
- the overall mass and the C, H, N, O element balances close on the boundary feeds and products;
- nitric acid consumption is complete per pass, the propane:acid ratio is 4:1 and the acid injected is 70 wt% (D-003, D-004);
- the heated propane carries no nitric acid (a fired coil never holds a premixed feed) and every reboiler is on LP steam (D-007, D-010);
- the acid nitrogen split is 36 % nitroalkanes, about 60 % NO, 1 % N2O (D-004);
- the allocation entry of lci/mappings.yaml is mass, stated as a deviation (D-008);
- the entry is public with CC-BY-4.0 (ADR 0036).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "nitromethane-1"
ATW = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999}


@pytest.fixture(scope="module")
def fs():
    return yaml.safe_load((PROCESS / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def mats():
    d = yaml.safe_load((PROCESS / "process" / "materials.yaml").read_text(encoding="utf-8"))
    return {c["id"]: c for c in d["components"]}


def streams(fs):
    return {s["id"]: s["state"]["design"] for s in fs["streams"] if s.get("kind") != "energy"}


def mass_fractions(st, mats):
    x = st["composition"]["values"]
    m = {c: v * mats[c]["molar_mass"] for c, v in x.items()}
    t = sum(m.values())
    return {c: v / t for c, v in m.items()}


def elements(st, mats):
    kmol = st["flow"]["value"] / sum(v * mats[c]["molar_mass"] for c, v in st["composition"]["values"].items())
    out = {k: 0.0 for k in "CHNO"}
    for c, x in st["composition"]["values"].items():
        for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", str(mats[c]["formula"])):
            if el in out:
                out[el] += kmol * x * (int(n) if n else 1)
    return out


def test_product_purities_and_mass_shares(fs, mats):
    st = streams(fs)
    pur = {"S36": ("NM", 0.98), "S38": ("NE", 0.94), "S40": ("NP2", 0.99), "S41": ("NP1", 0.98)}
    for sid, (comp, low) in pur.items():
        assert mass_fractions(st[sid], mats)[comp] > low
    flows = {k: st[k]["flow"]["value"] for k in pur}
    share_nm = flows["S36"] / sum(flows.values())
    assert share_nm == pytest.approx(0.2076, abs=0.002)  # DESIGN D-008: mass allocation share of nitromethane 20.8 %


def test_crude_mix_is_the_published_split(fs, mats):
    s7 = mass_fractions(streams(fs)["S7"], mats)
    nitro = {k: s7[k] for k in ("NM", "NE", "NP2", "NP1")}
    t = sum(nitro.values())
    assert nitro["NM"] / t == pytest.approx(20.4 / 97.6, abs=0.002)
    assert nitro["NE"] / t == pytest.approx(5.0 / 97.6, abs=0.002)
    assert nitro["NP2"] / t == pytest.approx(56.5 / 97.6, abs=0.002)
    assert nitro["NP1"] / t == pytest.approx(15.7 / 97.6, abs=0.002)


def test_acid_converted_ratio_and_strength(fs, mats):
    st = streams(fs)
    assert st["S7"]["composition"]["values"].get("HNO3", 0.0) == pytest.approx(0.0, abs=1e-9)
    x = st["S9"]["composition"]["values"]
    assert x["C3H8"] / x["HNO3"] == pytest.approx(4.0, rel=0.01)
    assert mass_fractions(st["S53"], mats)["HNO3"] == pytest.approx(0.70, abs=0.002)


def test_no_premixed_firing_and_lp_steam(fs, mats):
    st = streams(fs)
    assert "HNO3" not in st["S6"]["composition"]["values"]
    assert st["S6"]["temperature"]["value"] < 773.15          # propane preheat below the 500 C of US 2,153,065
    en = [s for s in fs["streams"] if s.get("kind") == "energy" and s["from"].startswith(("LPS.", "MPS."))]
    assert en and all(s["from"].startswith("LPS.") for s in en)


def test_acid_nitrogen_split(fs, mats):
    st = streams(fs)
    # extents are in process/reactions.yaml conversions; use the stream balance: N in NO, N2O, N2 of the reactor outlet
    out = st["S7"]["composition"]["values"]
    flow = st["S7"]["flow"]["value"] / sum(v * mats[c]["molar_mass"] for c, v in out.items())
    feed = st["S9"]["composition"]["values"]
    flow_in = st["S9"]["flow"]["value"] / sum(v * mats[c]["molar_mass"] for c, v in feed.items())
    # made = out - in for the recycled inerts (they pass the reactor unchanged); acid consumed = feed HNO3
    acid = flow_in * feed["HNO3"]
    n2o = (flow * out["N2O"] - flow_in * feed.get("N2O", 0.0)) * 2
    assert n2o / acid == pytest.approx(0.01, abs=0.001)
    nitro = flow * sum(out[k] for k in ("NM", "NE", "NP2", "NP1"))
    assert nitro / acid == pytest.approx(0.358, abs=0.01)


def test_overall_balance_closes(fs, mats):
    st = streams(fs)
    feeds = [i for i in ("S1", "S2", "S25", "S26", "S45", "S46", "S60") if i in st]
    prods = ["S36", "S38", "S40", "S41", "S42", "S51", "S48"]
    fin = sum(st[i]["flow"]["value"] for i in feeds)
    fout = sum(st[i]["flow"]["value"] for i in prods)
    assert fout == pytest.approx(fin, rel=2e-3)
    ein = {k: sum(elements(st[i], mats)[k] for i in feeds) for k in "CHNO"}
    eout = {k: sum(elements(st[i], mats)[k] for i in prods) for k in "CHNO"}
    for k in "CHNO":
        assert eout[k] == pytest.approx(ein[k], rel=3e-3), k


def test_allocation_entry_is_mass_deviation():
    m = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    a = m["allocation"]["nitromethane-1"]
    assert a["method"] == "mass" and a["rule"] == "deviation" and a["reason"]
    assert "no physical relationship" not in a["reason"]


def test_public_cc_by():
    p = yaml.safe_load((PROCESS / "process.yaml").read_text(encoding="utf-8"))
    assert p["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert p["id"] == "nitromethane-1"
