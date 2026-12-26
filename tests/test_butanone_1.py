"""butanone-1 (#736): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the temperatures and duties
given by scripts/balance.py) are read as YAML, and the statements the folder makes are checked:

- the raffinate and the hydration are US 4,476,333 A's mass balance;
- carbon, hydrogen and oxygen close over the plant, and no reactor converts more than the
  stoichiometry allows: 2-butanol above 1.028 kg/kg, hydrogen near 0.028 kg/kg;
- the dehydrogenation stays below the equilibrium recomputed here from materials.yaml;
- the specific consumptions of process.yaml, README.md and DESIGN.md follow from the streams;
- heavies, wastewater and hydrogen have an amount and a route; the LCI subdivides the raffinate
  and allocates by the energy of the streams; hydrazine-1's butanone links here by its market.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "butanone-1"
R = 8.314462618


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kg(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow * v * comps[c]["molar_mass"] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _kmol(state: dict, comps) -> dict[str, float]:
    return {c: v / comps[c]["molar_mass"] for c, v in _kg(state, comps).items()}


def _w(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _duty(streams, *ids: str) -> float:
    return sum(streams[i]["duty"]["value"] for i in ids)


def test_the_hydration_is_the_patents_mass_balance(streams, comps):
    """D-003, D-004: 87 wt% n-butenes, 1.9 of 3.6 mol converted, 78 to 81 % in the mixed C4 gas."""
    s1, s2 = streams["S1"]["flow"]["value"], streams["S2"]["flow"]["value"]
    assert s2 / s1 == pytest.approx(1.7 / 1.9, rel=1e-5)
    assert _w(streams["S4"], comps, "BUT") == pytest.approx(0.87, abs=1e-5)
    n_in, n_out = _kmol(streams["S8"], comps)["BUT"], _kmol(streams["S9"], comps)
    assert 1 - n_out["BUT"] / n_in == pytest.approx(0.18377, abs=1e-4)
    # what the plant converts is exactly feed:BUC, the n-butenes that carry the raffinate's burden
    assert _kg(streams["S18"], comps)["BUT"] == pytest.approx(s2, rel=1e-4)
    mixed = _kg(streams["S8"], comps)
    assert 0.78 < mixed["BUT"] / (mixed["BUT"] + mixed["C4A"]) < 0.81
    # selectivity to 2-butanol above 99 %
    made = n_out["SBA"] - _kmol(streams["S8"], comps)["SBA"]
    assert made / (n_in - n_out["BUT"]) > 0.99


def test_elements_close_over_the_plant(streams, comps):
    """C, H and O of the process streams: feeds S1 to S3, S5; products S18, S38, S40, S44, S51."""

    def atoms(ids):
        total = {"C": 0.0, "H": 0.0, "O": 0.0}
        for sid in ids:
            for c, n in _kmol(streams[sid], comps).items():
                for el, k in re.findall(r"([A-Z])(\d*)", comps[c]["formula"]):
                    total[el] += n * int(k or 1)
        return total

    fed, left = atoms(("S1", "S2", "S3", "S5")), atoms(("S18", "S38", "S40", "S44", "S51"))
    for el in fed:
        assert left[el] == pytest.approx(fed[el], rel=1e-3), el


def test_product_alcohol_and_hydrogen(streams, comps):
    """D-001, D-002: 90 kt/a; 2-butanol above the stoichiometric use; hydrogen near 0.028 kg/kg."""
    p = streams["S44"]["flow"]["value"]
    assert p * 8000 / 1e6 == pytest.approx(90.0, rel=1e-4)
    assert _w(streams["S44"], comps, "MEK") == pytest.approx(0.9978, abs=1e-4)
    alcohol = _kg(streams["S20"], comps)["SBA"] / p
    assert alcohol > 74.122 / 72.106
    assert alcohol == pytest.approx(1.068, abs=5e-4)
    assert _kg(streams["S38"], comps)["H2"] / p == pytest.approx(0.0282, abs=5e-5)


def test_the_dehydrogenation_is_below_equilibrium(streams, comps):
    """D-006: K = 9.73 bar at 573 K, 91 % allowed at 2 bar, 85 % taken, 97 % of it to butanone."""
    t, p = streams["S30"]["temperature"]["value"], streams["S30"]["pressure"]["value"] / 100

    def gibbs(c):
        ig = comps[c]["ideal_gas"]
        a, t0 = ig["cp_R"], 298.15
        h = ig["dHf_298"] + R * sum(a[i] / (i + 1) * (t ** (i + 1) - t0 ** (i + 1)) for i in range(len(a)))
        s = ig["S_298"] + R * (a[0] * math.log(t / t0) + sum(a[i] / i * (t**i - t0**i) for i in range(1, len(a))))
        return h - t * s

    k = math.exp(-(gibbs("MEK") + gibbs("H2") - gibbs("SBA")) / (R * t))
    assert k == pytest.approx(9.73, abs=0.02)
    out = _kmol(streams["S30"], comps)
    quotient = out["MEK"] * out["H2"] * p / (out["SBA"] * sum(out.values()))
    assert quotient < k  # the effluent itself has not reached equilibrium
    fed = _kmol(streams["S29"], comps)
    converted = fed["SBA"] - out["SBA"]
    assert converted / fed["SBA"] == pytest.approx(0.85, abs=1e-4)
    assert converted / fed["SBA"] < math.sqrt(k / (k + p))
    assert (out["MEK"] - fed["MEK"]) / converted == pytest.approx(0.97, abs=1e-4)


# Modified UNIFAC (Dortmund) for butanone / water, written out here so that the check shares no code
# with scripts/balance.py: groups CH3, CH2, CH3CO, H2O with (R, Q, main group) and the interaction
# coefficients a + b T + c T2 of main groups 1 (CH2), 7 (H2O) and 9 (CH2CO), as thermo 0.6.1 gives them.
_GROUP = {"CH3": (0.6325, 1.0608, 1), "CH2": (0.6325, 0.7081, 1), "CH3CO": (1.7048, 1.67, 9), "H2O": (1.7334, 2.4561, 7)}
_MOLECULE = {"MEK": ("CH3", "CH2", "CH3CO"), "H2O": ("H2O",)}
_A = {(1, 7): (1391.3, -3.6156, 0.001144), (7, 1): (-17.253, 0.8389, 0.0009021),
      (1, 9): (433.6, 0.1473, 0.0), (9, 1): (199.0, -0.8709, 0.0),
      (7, 9): (190.5, -3.669, 0.008838), (9, 7): (770.6, -0.5873, -0.003252)}


def _gammas(x: dict[str, float], t: float) -> dict[str, float]:
    r = {i: sum(_GROUP[g][0] for g in gs) for i, gs in _MOLECULE.items()}
    q = {i: sum(_GROUP[g][1] for g in gs) for i, gs in _MOLECULE.items()}

    def psi(m, n):
        a, b, c = _A.get((_GROUP[m][2], _GROUP[n][2]), (0.0, 0.0, 0.0))
        return math.exp(-(a + b * t + c * t * t) / t)

    def residual(mix):
        """ln Gamma of each group in a mixture of molecules."""
        amount = {g: sum(v * _MOLECULE[i].count(g) for i, v in mix.items()) for g in _GROUP}
        area = sum(n * _GROUP[g][1] for g, n in amount.items())
        theta = {g: n * _GROUP[g][1] / area for g, n in amount.items()}
        s = {m: sum(theta[k] * psi(k, m) for k in _GROUP) for m in _GROUP}
        return {k: _GROUP[k][1] * (1 - math.log(s[k]) - sum(theta[m] * psi(k, m) / s[m] for m in _GROUP)) for k in _GROUP}

    out, mixed = {}, residual(x)
    for i in x:
        v = r[i] / sum(x[j] * r[j] for j in x)
        v34 = r[i] ** 0.75 / sum(x[j] * r[j] ** 0.75 for j in x)
        f = q[i] / sum(x[j] * q[j] for j in x)
        pure = residual({i: 1.0})
        out[i] = math.exp(1 - v34 + math.log(v34) - 5 * q[i] * (1 - v / f + math.log(v / f))
                          + sum(mixed[g] - pure[g] for g in _MOLECULE[i]))
    return out


@pytest.mark.parametrize(("component", "expected"), [("MEK", 19.23), ("H2O", 7.04)])
def test_the_decanter_vent_is_at_equilibrium(streams, comps, component, expected):
    """D-009: S37 at 313.15 K and 380 kPa(a) holds the partial pressures over V-202's two layers."""
    vent = streams["S37"]
    t, p = vent["temperature"]["value"], vent["pressure"]["value"]
    assert (t, p) == (313.15, 380)
    n = _kmol(vent, comps)
    partial = p * n[component] / sum(n.values())
    assert partial == pytest.approx(expected, abs=0.01)
    # the same from the water-rich layer S46 by x gamma Psat; vapour pressures at 313.15 K, kPa
    psat = {"MEK": 23.65, "H2O": 7.385}
    aq = _kmol(streams["S46"], comps)
    x = {c: aq[c] / sum(aq.values()) for c in psat}
    assert x[component] * _gammas(x, t)[component] * psat[component] == pytest.approx(partial, rel=2e-3)


def test_the_vent_reaches_the_hydrogen_and_its_heating_value(streams, comps):
    """D-008, D-012: S38 is S36 plus S37, and the allocation uses the LHV of that gas."""
    gas, vent, total = (_kg(streams[s], comps) for s in ("S36", "S37", "S38"))
    for c in total:
        assert total[c] == pytest.approx(gas.get(c, 0.0) + vent.get(c, 0.0), rel=1e-3), c
    # formation enthalpies of the combustion products CO2 and water vapour, kJ/kmol
    heat = 0.0
    for c, n in _kmol(streams["S38"], comps).items():
        atoms = {el: int(k or 1) for el, k in re.findall(r"([A-Z])(\d*)", comps[c]["formula"])}
        heat += n * (comps[c]["ideal_gas"]["dHf_298"] + 393510 * atoms.get("C", 0) + 241820 * atoms.get("H", 0) / 2)
    stated = _load("lca/lca.yaml")["allocation"]["properties"]["H2P"]["energy"]
    assert stated == pytest.approx(heat / streams["S38"]["flow"]["value"], rel=5e-4)


def test_the_water_stripper_and_its_recycle(sheet, streams, comps):
    """D-013: C-204's overhead goes back to the decanter by a pump, closes the balance and has its own utilities."""
    feed, over, water = (_kmol(streams[s], comps) for s in ("S46", "S47", "S40"))
    for c in ("MEK", "H2O"):
        assert feed[c] == pytest.approx(over[c] + water[c], rel=1e-4), c
        # around the dewatering column, decanter and stripper the recycle cancels
        out = sum(_kmol(streams[s], comps).get(c, 0.0) for s in ("S37", "S40", "S41"))
        assert out == pytest.approx(_kmol(streams["S39"], comps)[c], rel=1e-4), c
    y = over["MEK"] / sum(over.values())
    assert y < 0.640  # the vapour over two liquid layers, the richest a stripper gives (check_columns.py)
    assert _w(streams["S40"], comps, "MEK") == pytest.approx(0.00117, abs=2e-5)
    # liquid, delivered above the decanter's pressure (its vent S37)
    assert streams["S47"]["phase"]["value"] == "liquid"
    assert streams["S47"]["pressure"]["value"] > streams["S37"]["pressure"]["value"]
    ends = {s["id"]: (s["from"], s["to"]) for s in sheet["streams"]}
    assert ends["S47"] == ("C204.ovh", "C201.ret")
    assert (ends["Q24"], ends["Q25"], ends["P7"]) == (("LPS.c204", "C204.stm"), ("C204.cw", "CW.e210"), ("POWER.p202", "C204.pw"))
    assert _duty(streams, "Q24") > _duty(streams, "Q25") > 0
    tags = {e["TagName"] for e in _load("equipment/equipment-list.yaml")["equipment"]}
    assert {"C-204", "E-210", "V-203", "P-202", "V-202"} <= tags


def test_specific_consumptions_as_stated(streams):
    p = streams["S44"]["flow"]["value"]
    stated = {
        "0.816 kg": streams["S1"]["flow"]["value"] / p,
        "0.265 kg": streams["S5"]["flow"]["value"] / p,
        "0.387 kWh": _duty(streams, "Q4", "Q22") / p,
        "0.881 kWh": _duty(streams, "Q9", "Q17", "Q19", "Q24") / p,
        "0.123 kWh": _duty(streams, "P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9") / p,
        "0.308 kWh": streams["S60"]["flow"]["value"] * 13.897 / p,
        "1.405 kWh": _duty(streams, "Q1", "Q3", "Q5", "Q6", "Q7", "Q14", "Q18", "Q20", "Q21", "Q23", "Q25") / p,
    }
    for text, value in stated.items():
        number = text.split()[0]
        assert value == pytest.approx(float(number), abs=5.1e-4), text
        assert number in _text("DESIGN.md"), text
        assert number in _text("process.yaml"), text
        assert number in _text("README.md"), text


def test_every_outlet_has_an_amount_and_a_route(streams):
    flows = {f["key"]: f for f in _load("lca/lca.yaml")["flows"]}
    for sid in ("S18", "S38", "S40", "S51", "S62"):
        assert streams[sid]["flow"]["value"] > 0, sid
    assert "boiler" in flows["product:HVY"]["treatment"]["route"]
    assert "biological" in flows["product:WW"]["treatment"]["route"]
    assert _load("lca/mappings.yaml")["exchanges"]["product:HVY"]["use"] == "energy-recovery"


def test_the_lci_subdivides_the_raffinate_and_allocates_by_energy(streams):
    """D-012: the converted n-butenes carry the burden; 88.8 % to butanone by the LHVs."""
    lca = _load("lca/lca.yaml")
    flows = {f["key"]: f for f in lca["flows"]}
    for key in ("feed:BUU", "feed:C4I", "product:RAF3"):
        assert flows[key].get("free") is True, key
    assert "free" not in flows["feed:BUC"]
    assert lca["allocation"]["method"] == "energy"
    heat = {k: v["energy"] for k, v in lca["allocation"]["properties"].items()}
    mek = heat["MEKP"] * streams["S44"]["flow"]["value"]
    gas = heat["H2P"] * streams["S38"]["flow"]["value"]
    assert mek / (mek + gas) == pytest.approx(0.888, abs=5e-4)
    curated = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))["allocation"]["butanone-1"]
    assert (curated["method"], curated["rule"]) == ("energy", "physical-energy")


def test_hydrazine_links_the_butanone_market():
    hydrazine = yaml.safe_load((KIT / "processes" / "hydrazine-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    assert hydrazine["exchanges"]["feed:MEKF"]["chemical"] == "butanone"
    market = yaml.safe_load((KIT / "markets" / "butanone.yaml").read_text(encoding="utf-8"))["markets"][0]
    assert (market["product"], market["region"]) == ("butanone", "GLO")
    assert [s.get("process") for s in market["suppliers"]] == ["butanone-1", None]
    assert sum(s["share"]["value"] for s in market["suppliers"]) == pytest.approx(1.0)


def test_honest_claims():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert not (PROCESS / "process" / "simulation.yaml").exists()
    assert "No DWSIM run" in _text("process.yaml")
