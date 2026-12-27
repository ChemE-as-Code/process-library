"""epoxidized-soybean-oil-1 (#1475): the folder's stated numbers against its own model.

Fast, without core: the double bonds, iodine value and oxirane oxygen agree with one another and
with the specification; the peroxide is in excess of the oxirane and accounted for to the oxygen
in the vents; every reaction and the plant close on C, H, O and Na; the shipped solutions match the
strengths of the library's producers; the hazard findings and the land-use exclusion are stated;
the LCI outputs are current.
"""

import hashlib
import json
import re
from pathlib import Path

import pytest
import yaml

LIBRARY = Path(__file__).resolve().parents[1]
PROCESS = LIBRARY / "processes" / "epoxidized-soybean-oil-1"
I2, O = 253.81, 15.999


def _yaml(rel: str):
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def fs():
    return _yaml("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps():
    return {c["id"]: c for c in _yaml("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def kmol(fs, comps):
    """kmol/h of each component per material stream."""
    out = {}
    for s in fs["streams"]:
        if s.get("kind") == "energy":
            continue
        d = s["state"]["design"]
        x, flow = d["composition"]["values"], d["flow"]["value"]
        if d["composition"]["basis"] == "mass_fraction":
            out[s["id"]] = {k: flow * v / comps[k]["molar_mass"] for k, v in x.items()}
        else:
            mw = sum(v * comps[k]["molar_mass"] for k, v in x.items())
            out[s["id"]] = {k: flow / mw * v for k, v in x.items()}
    return out


def _elements(formula: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)([\d.]*)", formula):
        out[el] = out.get(el, 0.0) + float(n or 1)
    return out


def test_oil_figures_are_consistent(comps):
    m = comps["UOIL"]["molar_mass"]
    assert m == pytest.approx((885.45 + 879.40) / 2 / 4.5, rel=1e-4)  # triolein, trilinolein
    assert 1000 / m == pytest.approx(5.10, abs=0.005)
    assert I2 * 100 / m == pytest.approx(129.4, abs=0.05)
    assert 100 * O / comps["EOIL"]["molar_mass"] == pytest.approx(7.54, abs=0.005)
    assert comps["EOIL"]["molar_mass"] - m == pytest.approx(O, abs=1e-3)


def test_product_meets_its_specification_and_not_the_food_one(kmol, comps):
    p = kmol["S19"]
    mass = sum(n * comps[k]["molar_mass"] for k, n in p.items())
    units = p["UOIL"] + p["EOIL"] + p["HYFO"]
    oxirane = 100 * p["EOIL"] * O / mass
    iodine = 100 * p["UOIL"] * I2 / mass
    assert oxirane >= 6.5 and iodine <= 2.5
    assert oxirane == pytest.approx(6.60, abs=0.01)
    assert iodine == pytest.approx(2.4, abs=0.05)
    assert 1 - p["UOIL"] / units == pytest.approx(0.979, abs=0.0006)
    assert p["HYFO"] / units == pytest.approx(0.089, abs=0.001)
    assert oxirane < 7.0 and "does not meet 21 CFR 172.723" in _text("DESIGN.md")


def test_peroxide_is_in_excess_and_accounted_for(kmol):
    fed, oil, prod = kmol["S5"]["HP"], kmol["S1"]["UOIL"], kmol["S19"]
    assert fed / oil == pytest.approx(1.388, abs=0.001)
    assert kmol["S2"]["FA"] / oil == pytest.approx(0.218, abs=0.0005)
    assert fed / prod["EOIL"] == pytest.approx(1.56, abs=0.006)
    batch = kmol["S6"]
    epoxidized = batch["EOIL"] + batch["HYFO"]
    r101 = epoxidized + batch["HP"] + batch["PFA"] + kmol["S7"]["CO2"] + 2 * kmol["S7"]["O2"]
    assert r101 == pytest.approx(fed, rel=1e-4)
    # the peroxide left over goes to oxygen in T-401 or stays as a trace
    left = kmol["S23"]["HP"]
    assert 2 * kmol["S25"]["O2"] + kmol["S26"]["HP"] == pytest.approx(left, rel=1e-4)


def test_residual_peroxide_is_polished_before_biological_treatment(fs, kmol, comps):
    """S26 still carries peroxide: every file that routes it says so, and the numbers are S26's."""
    s26 = kmol["S26"]
    hp = s26["HP"] * comps["HP"]["molar_mass"]
    ppm = 1e6 * hp / sum(n * comps[k]["molar_mass"] for k, n in s26.items())
    assert ppm == pytest.approx(920, abs=5)
    design = _text("DESIGN.md")
    assert "S26 must not go to a biological plant as it is" in design
    assert "920 mg/kg" in design and "920 mg/kg" in _text("equipment/equipment-list.yaml")
    ww = next(p for p in fs["products"] if p["id"] == "WW")
    assert "peroxide polishing before biological treatment" in ww["title"]
    lca = _yaml("lca/lca.yaml")
    flow = next(f for f in lca["flows"] if f["key"] == "product:WW")
    assert "peroxide polishing (required" in flow["treatment"]["route"]
    # the wastewater service is the biological step only: the polishing is a declared cut-off
    link = _yaml("lca/mappings.yaml")["exchanges"]["product:WW"]
    assert link["use"] == "wastewater" and "peroxide polishing" in link["source"]
    cut = next(c for c in lca["cutoff"] if c["id"] == "peroxide-polishing")
    assert cut["per_year"] == pytest.approx(hp * 126.04 / 34.0147 * 7920, rel=2e-3)


def test_reactions_and_plant_close_on_the_elements(kmol, comps):
    el = {k: _elements(c["formula"]) for k, c in comps.items()}
    for r in _yaml("process/reactions.yaml")["reactions"]:
        for e in ("C", "H", "O", "Na"):
            assert sum(nu * el[k].get(e, 0) for k, nu in r["stoichiometry"].items()) == pytest.approx(0, abs=1e-3)
    ins, outs = ("S1", "S2", "S5", "S10", "S11", "S20"), ("S7", "S19", "S25", "S26")
    for e in ("C", "H", "O", "Na"):
        a = sum(n * el[k].get(e, 0) for s in ins for k, n in kmol[s].items())
        b = sum(n * el[k].get(e, 0) for s in outs for k, n in kmol[s].items())
        assert a == pytest.approx(b, rel=1e-4), e


def test_batch_makes_the_capacity(fs):
    recipe = _yaml("process/recipe.yaml")
    s19 = next(s for s in fs["streams"] if s["id"] == "S19")["state"]["design"]["flow"]["value"]
    assert s19 * recipe["hours_per_year"]["value"] / 1000 == pytest.approx(5000, rel=1e-4)
    assert recipe["batch_size"]["value"] / s19 == pytest.approx(12.33, abs=0.01)


def test_solutions_are_fed_at_the_producers_strength(fs):
    """No content or factor in the mappings: a kg of S5, S2 or caustic is a kg of the producer's."""
    w = {s["id"]: s["state"]["design"]["composition"]["values"] for s in fs["streams"] if s.get("kind") != "energy"}
    assert (w["S5"]["HP"], w["S2"]["FA"], w["S10"]["NAOH"], w["S20"]["NAOH"]) == (0.5, 0.85, 0.5, 0.5)
    m = _yaml("lca/mappings.yaml")["exchanges"]
    for key, path in {"feed:HPF": "hydrogen-peroxide-1", "feed:FAC": "formic-acid-1", "feed:NAOHF": "chlor-alkali-1"}.items():
        assert m[key]["dataset"]["path"] == f"processes/{path}/lca/dataset.yaml"
        assert not {"content", "link", "factor"} & set(m[key])
    assert m["feed:OIL"]["use"] == "soybean-oil-refined"
    assert "EXCLUDING land-use change" in m["feed:OIL"]["source"]
    assert "excludes land-use change" in _text("DESIGN.md")


def test_hazard_findings_and_status_are_stated():
    design, manifest = _text("DESIGN.md"), _yaml("process.yaml")
    for phrase in ("cheme.reactor-hazard-mtsr", "cheme.reactor-hazard-vent", "No TD24 of this mixture", "no simulator result is claimed"):
        assert phrase in design
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}


def test_normal_vent_flow_includes_the_nitrogen_sweep():
    """D-011: reaction gas plus sweep, at 333 K, dry; the purge before the charge stays apart."""
    design = _text("DESIGN.md")
    nitrogen = next(c for c in _yaml("lca/lca.yaml")["consumables"] if c["id"] == "nitrogen")
    rate, hours = map(float, re.search(r"sweep of ([\d.]+) Nm3/h over ([\d.]+) h", nitrogen["source"]).groups())
    purge = 3 * 16
    assert (purge + rate * hours) * 1.2506 == pytest.approx(nitrogen["per_batch"], abs=0.5)
    sweep = rate * 333.15 / 273.15
    reaction = float(re.search(r"generated by the reactions, peak \| ([\d.]+) m3/h", design)[1])
    assert f"x 333.15 / 273.15 | {sweep:.1f} m3/h" in design
    assert f"**combined, dry, peak** | **{reaction + sweep:.1f} m3/h**" in design
    assert f"initial inerting purge, {purge} Nm3 per batch" in design


def test_lca_outputs_are_current_with_their_inputs():
    """cheme assess lca --check fails when an input changed after --write; so does this."""
    manifest = json.loads((PROCESS / "lca" / "manifest.json").read_text(encoding="utf-8"))
    recorded = {**manifest["inputs"], **_yaml("lca/dataset.yaml")["provenance"]["files"]}
    assert "process.yaml" in recorded and "process/flowsheet.yaml" in recorded
    stale = [rel for rel, h in recorded.items() if "sha256:" + hashlib.sha256((PROCESS / rel).read_bytes()).hexdigest() != h]
    assert not stale, f"edited after cheme assess lca --write: {stale}; rerun it and commit"
