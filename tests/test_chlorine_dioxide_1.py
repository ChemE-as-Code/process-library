"""chlorine-dioxide-1 (issue #1567): the facts its files must keep.

- the generator's Na, Cl, S, C, H and O balance on the flowsheet's own streams;
- chlorate use is above the stoichiometric floor and matches the stated efficiency;
- the ClO2 partial pressure along the gas line stays below the 76 mmHg limit (DESIGN.md D-006);
- the product has the strength and flow of kraft-pulp-1's chlorine dioxide feed, which links it;
- chlorate, methanol and acid link their library producers at the strength of those products.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

KIT = Path(__file__).resolve().parents[1]
PROC = KIT / "processes" / "chlorine-dioxide-1"
LIMIT = 10.13  # kPa, 76 mmHg


def _load(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _streams(process: Path) -> dict[str, dict]:
    flow = _load(process / "process" / "flowsheet.yaml")
    return {s["id"]: {**s, **s["state"]["design"]} for s in flow["streams"] if s.get("kind") != "energy"}


def _molar_masses() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load(PROC / "process" / "materials.yaml")["components"]}


def _mass(stream: dict) -> dict[str, float]:
    return {c: f * stream["flow"]["value"] for c, f in stream["composition"]["values"].items()}


def _elements(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


def test_generator_closes_by_element():
    formulas = {c["id"]: c["formula"] for c in _load(PROC / "process" / "materials.yaml")["components"]}
    mw, streams = _molar_masses(), _streams(PROC)

    def atoms(side: str) -> dict[str, float]:
        out: dict[str, float] = {}
        for s in streams.values():
            if s[side].split(".")[0] != "R201":
                continue
            for c, m in _mass(s).items():
                for el, n in _elements(formulas[c]).items():
                    out[el] = out.get(el, 0.0) + n * m / mw[c]
        return out

    fed, left = atoms("to"), atoms("from")
    assert {"Na", "Cl", "S", "C", "H", "O"} <= set(fed)
    for el in fed:
        assert abs(fed[el] - left[el]) <= 1e-4 * fed[el], el


def test_chlorate_use_matches_the_stated_efficiency():
    mw, streams = _molar_masses(), _streams(PROC)
    chlorate, clo2 = _mass(streams["S1"])["NaClO3"], _mass(streams["S24"])["ClO2"]
    floor = mw["NaClO3"] / mw["ClO2"]
    assert chlorate / clo2 > floor
    assert abs(floor * clo2 / chlorate - 0.956) < 1e-3
    # the lost chlorate and the chloride impurity leave as chlorine, near the 0.025 of US 4,770,868 A
    assert 0.02 < _mass(streams["S9"])["Cl2"] / clo2 < 0.03


def test_clo2_partial_pressure_stays_below_the_decomposition_limit():
    mw, streams = _molar_masses(), _streams(PROC)
    for sid in ("S9", "S19", "S20", "S22"):
        n = {c: m / mw[c] for c, m in _mass(streams[sid]).items()}
        assert streams[sid]["pressure"]["value"] * n["ClO2"] / sum(n.values()) < LIMIT, sid
    # behind the cooler all condensables but water at its vapour pressure (4.25 kPa at 303 K) are liquid
    s = streams["S14"]
    n = {c: m / mw[c] for c, m in _mass(s).items() if c not in ("H2O", "CH3OH", "HCOOH")}
    p = (s["pressure"]["value"] - 4.247) * n["ClO2"] / sum(n.values())
    assert abs(p - 8.5) < 0.05


def test_product_is_kraft_pulps_chlorine_dioxide_water():
    ours, theirs = _streams(PROC)["S24"], _streams(KIT / "processes" / "kraft-pulp-1")["S14"]
    assert abs(ours["composition"]["values"]["ClO2"] - theirs["composition"]["values"]["ClO2"]) < 1e-6
    assert abs(ours["flow"]["value"] - theirs["flow"]["value"]) < 1.0
    link = _load(KIT / "processes" / "kraft-pulp-1" / "lca" / "mappings.yaml")["exchanges"]["feed:CLO2"]
    assert link["dataset"] == {"path": "processes/chlorine-dioxide-1/lca/dataset.yaml", "product": "product:CLO2W"}


def test_feeds_have_the_strength_of_the_products_they_link():
    links = _load(PROC / "lca" / "mappings.yaml")["exchanges"]
    streams = _streams(PROC)
    for key, sid, ours, theirs, tolerance in (("feed:CHLF", "S1", "NaClO3", ("NaClO3", "NaClO3_s"), 0.001),
                                              ("feed:ACF", "S7", "H2SO4", ("H2SO4",), 0.001),
                                              ("feed:MEOHF", "S4", "CH3OH", None, 0.002)):
        dataset = links[key]["dataset"]
        exchanges = _load(KIT / dataset["path"])["exchanges"]
        fractions = next(e for e in exchanges if e["key"] == dataset["product"])["composition"]["fractions"]
        made = sum(fractions.get(c, 0.0) for c in theirs) if theirs else max(fractions.values())
        assert abs(streams[sid]["composition"]["values"][ours] - made) <= tolerance, (key, made)
