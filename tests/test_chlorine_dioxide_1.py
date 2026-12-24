"""chlorine-dioxide-1 (issue #1567): the facts its files must keep.

- the generator's Na, Cl, S, C, H and O balance on the flowsheet's own streams;
- chlorate use is above the stoichiometric floor and matches the stated efficiency;
- the ClO2 partial pressure at the design points stays below the 76 mmHg screening value (DESIGN.md
  D-006), and the 10 vol% in air holds where the gas is near atmospheric pressure (D-011);
- excessive cooling takes the gas past the screening value, and the hazard register covers it with a
  low-temperature trip (D-011);
- no gas stream holds more water vapour than saturation allows, and what K-301 condenses goes to
  effluent (D-012);
- the product has the strength and flow of kraft-pulp-1's chlorine dioxide feed, which links it;
- chlorate, methanol and acid link their library producers at the strength of those products.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import yaml

KIT = Path(__file__).resolve().parents[1]
PROC = KIT / "processes" / "chlorine-dioxide-1"
LIMIT = 10.13  # kPa, 76 mmHg
LIMIT_IN_AIR = 0.10  # volume fraction, near atmospheric pressure only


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


def _psat_water(t: float) -> float:
    """kPa, Buck's equation."""
    c = t - 273.15
    return 0.61121 * math.exp((18.678 - c / 234.5) * c / (257.14 + c))


def _cooled_gas(t: float) -> float:
    """kPa of ClO2 behind E-301 (S14) if its gas is at t: total pressure held, water at saturation,
    methanol and formic acid condensed."""
    mw, s = _molar_masses(), _streams(PROC)["S14"]
    n = {c: m / mw[c] for c, m in _mass(s).items()}
    dry = sum(v for c, v in n.items() if c not in ("H2O", "CH3OH", "HCOOH"))
    p = s["pressure"]["value"]
    assert n["H2O"] / (n["H2O"] + dry) > _psat_water(t) / p  # enough water to saturate the gas
    return (p - _psat_water(t)) * n["ClO2"] / dry


def _water_saturation(stream: dict) -> float:
    """Water partial pressure over the vapour pressure of water, the whole stream taken as gas."""
    mw = _molar_masses()
    n = {c: m / mw[c] for c, m in _mass(stream).items()}
    p_water = stream["pressure"]["value"] * n.get("H2O", 0.0) / sum(n.values())
    return p_water / _psat_water(stream["temperature"]["value"])


def test_no_gas_stream_is_supersaturated_with_water():
    streams = _streams(PROC)
    # every stream with the bleed's nitrogen is a gas, so a new one is checked without listing it here
    gases = {sid for sid, s in streams.items() if s["composition"]["values"].get("N2", 0.0) > 0}
    assert gases >= {"S8", "S9", "S14", "S19", "S20", "S22"}
    # S14 is gas with its condensate, and must say so; _cooled_gas takes its gas phase at saturation
    two_phase = {sid for sid in gases if "condensate" in streams[sid]["title"]}
    assert two_phase == {"S14"}
    assert _water_saturation(streams["S14"]) > 1
    for sid in sorted(gases - two_phase):
        assert _water_saturation(streams[sid]) <= 1.005, sid  # 0.5 %: Buck's equation against thermo


def test_vacuum_pump_condensate_goes_to_effluent():
    streams = _streams(PROC)
    suction, discharge, condensate = (_mass(streams[sid]) for sid in ("S19", "S20", "S25"))
    assert (streams["S25"]["from"].split(".")[0], streams["S25"]["to"].split(".")[0]) == ("K301", "EFF")
    assert abs(condensate["H2O"] - 2.24) < 0.01
    assert abs(suction["H2O"] - discharge["H2O"] - condensate["H2O"]) < 1e-4
    # the discharge is saturated, not dried below it
    assert abs(_water_saturation(streams["S20"]) - 1) < 0.005
    mw = _molar_masses()
    n = {c: m / mw[c] for c, m in discharge.items()}
    p_clo2 = streams["S20"]["pressure"]["value"] * n["ClO2"] / sum(n.values())
    assert abs(p_clo2 - 1.22) < 0.01


def _hazard_row(start: str) -> list[str]:
    text = (PROC / "safety" / "hazards.md").read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if line.startswith(f"| {start}")]
    assert len(rows) == 1, start
    return [cell.strip() for cell in rows[0].strip("|").split("|")]


def test_excessive_cooling_removes_the_water_vapour_that_dilutes_the_clo2():
    streams = _streams(PROC)
    design, water = streams["S14"]["temperature"]["value"], streams["S17"]["temperature"]["value"]
    flow = _load(PROC / "process" / "flowsheet.yaml")
    supply = next(p for p in flow["products"] if p["id"] == "CW")["utility"]["supply_temperature"]["value"]
    # colder is richer; the design's own cooling water cannot reach the screening value
    assert _cooled_gas(design + 5) < _cooled_gas(design) < _cooled_gas(supply) < LIMIT
    # the absorption water can: the design point is not an upper bound
    assert _cooled_gas(water) > LIMIT
    cold, warm = water, design
    for _ in range(50):
        mid = (cold + warm) / 2
        cold, warm = (mid, warm) if _cooled_gas(mid) > LIMIT else (cold, mid)
    crossing = f"{warm - 273.15:.1f} °C"
    _, effect, safeguard = _hazard_row("Excessive cooling in E-301")
    assert f"10.13 at {crossing}" in effect
    assert f"trip on low gas temperature behind E-301, set above {crossing}" in safeguard
    assert "cooling water to E-301 shut" in safeguard
    # the opposite trip must not be credited for it
    assert "no protection against excessive cooling" in _hazard_row("High gas temperature")[2]


def test_volumetric_criterion_is_applied_near_atmospheric_pressure_only():
    mw, streams = _molar_masses(), _streams(PROC)
    for sid in ("S20", "S22"):
        n = {c: m / mw[c] for c, m in _mass(streams[sid]).items()}
        assert streams[sid]["pressure"]["value"] > 100
        assert n["ClO2"] / sum(n.values()) < LIMIT_IN_AIR, sid
    # under vacuum it is exceeded, so the register must say so and claim no margin
    s = streams["S14"]
    share = _cooled_gas(s["temperature"]["value"]) / s["pressure"]["value"]
    assert share > LIMIT_IN_AIR
    hazard = _hazard_row("Chlorine dioxide gas")[1]
    assert f"{share:.0%}".replace("%", " vol%") in hazard and "No safety margin is claimed" in hazard


def test_clo2_partial_pressure_at_the_design_points_is_below_the_screening_value():
    mw, streams = _molar_masses(), _streams(PROC)
    for sid in ("S9", "S19", "S20", "S22"):
        n = {c: m / mw[c] for c, m in _mass(streams[sid]).items()}
        assert streams[sid]["pressure"]["value"] * n["ClO2"] / sum(n.values()) < LIMIT, sid
    # behind the cooler all condensables but water at its vapour pressure are liquid
    assert abs(_cooled_gas(streams["S14"]["temperature"]["value"]) - 8.5) < 0.05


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
