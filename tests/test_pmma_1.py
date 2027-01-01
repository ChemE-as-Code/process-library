"""pmma-1 (#1217): the folder's stated numbers against its own flowsheet.

Fast, without core where it can be: the flowsheet's streams (propagated by core, some values
given by scripts/pmma_balance.py, the monomer recovery by DWSIM) are read as YAML, and the
statements the folder makes in DESIGN.md, README.md and process.yaml are checked against them:

- the specs hold: 60 kt/a of copolymer in 8000 h, the purge at 2 wt% of the pellets, 5 wt% methyl
  acrylate units in the polymer;
- the conversions per pass (0.45, 0.364) and over the train (0.65), the solution's 65 wt% polymer,
  the residual monomer (about 3000 ppm);
- the reactors' duties are their heats of reaction and sensible heats plus the agitators' power;
- the adiabatic rises of D-010 follow from the monomer left in S4 and S5, and every document
  states the same rises;
- the balance script re-solves the same plant and gives the same Q3 and Q5;
- the recovery was simulated: simulation.yaml excludes the polymer steps, the run is recorded;
- every heat and power stream reaches the LCI, which links the MMA to methyl-methacrylate-1;
- the benchmark binding names all three KPIs (no open reference); the process is public with
  CC-BY-4.0.
"""

from __future__ import annotations

import csv
import importlib.util
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "pmma-1"


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


MW = {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kg(streams: dict, sid: str) -> dict[str, float]:
    """Component mass flows, kg/h, of a stream with a mass flow and a mole or mass composition."""
    state = streams[sid]
    flow = state["flow"]["value"]
    comp = state["composition"]
    values = comp["values"]
    if comp["basis"] == "mass_fraction":
        return {k: flow * v for k, v in values.items()}
    mass = {k: v * MW[k] for k, v in values.items()}
    total = sum(mass.values())
    return {k: flow * m / total for k, m in mass.items()}


def _duty(streams: dict, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_specs_and_specific_monomer(streams):
    s1, s21, s14, s20 = (_kg(streams, s) for s in ("S1", "S21", "S14", "S20"))
    assert sum(s14.values()) * 8000 / 1000 == pytest.approx(60_000, rel=1e-4)
    assert sum(s20.values()) == pytest.approx(0.02 * sum(s14.values()), rel=1e-4)
    assert s21["MA"] / (sum(s1.values()) + sum(s21.values())) == pytest.approx(0.05, abs=1e-4)
    pma = s14["PMA"] / (s14["PMA"] + s14["PMMA"])
    assert pma == pytest.approx(0.05, abs=2e-4)
    monomer = (sum(s1.values()) + sum(s21.values())) / sum(s14.values())
    assert round(monomer, 3) == 1.020
    assert "1.020 kg" in _text("README.md") and "1.020 kg" in _text("process.yaml")


def test_conversions_solution_residual_and_vent(sheet, streams):
    steps = {s["id"]: s for s in sheet["steps"]}
    assert steps["R101"]["conversion"] == {"POLYMMA": 0.45, "POLYMA": 0.45}
    assert steps["R102"]["conversion"] == {"POLYMMA": pytest.approx(0.363636), "POLYMA": pytest.approx(0.363636)}
    s3, s4, s5 = _kg(streams, "S3"), _kg(streams, "S4"), _kg(streams, "S5")
    assert 1 - s4["MMA"] / s3["MMA"] == pytest.approx(0.45, abs=1e-4)
    assert 1 - s5["MMA"] / s3["MMA"] == pytest.approx(1 - 0.55 * (1 - 0.363636), abs=1e-4)
    assert 1 - s5["MMA"] / s3["MMA"] == pytest.approx(0.65, abs=1e-3)
    assert (s5["PMMA"] + s5["PMA"]) / sum(s5.values()) == pytest.approx(0.65, abs=1e-3)
    s14 = _kg(streams, "S14")
    ppm = 1e6 * (s14["MMA"] + s14["MA"]) / sum(s14.values())
    assert 2900 <= ppm <= 3100
    vent = streams["S18"]["flow"]["value"] / streams["S19"]["flow"]["value"]
    assert vent == pytest.approx(0.0002, abs=2e-6)


def test_reactor_duties_are_reaction_and_sensible_heat_plus_power(streams):
    mat = {c["id"]: c for c in _load("process/materials.yaml")["components"]}
    rxns = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    dh = {"MMA": rxns["POLYMMA"]["heat_of_reaction"]["value"], "MA": rxns["POLYMA"]["heat_of_reaction"]["value"]}
    assert dh["MMA"] == pytest.approx(-57800, abs=1) and dh["MA"] == pytest.approx(-78200, abs=1)

    def heat(sin, sout, tin, tout, power):
        a, b = _kg(streams, sin), _kg(streams, sout)
        cp = lambda s: sum(m / MW[k] * mat[k]["liquid_heat_capacity"] for k, m in s.items())  # noqa: E731
        made = sum((b[p] - a[p]) / MW[p] * dh[m] for p, m in (("PMMA", "MMA"), ("PMA", "MA")))
        h = made + cp(a) * (298.15 - tin) + cp(b) * (tout - 298.15)
        return -(h / 3600) + power  # heat removed, kW

    t3, t4, t5 = (streams[s]["temperature"]["value"] for s in ("S3", "S4", "S5"))
    assert heat("S3", "S4", t3, t4, _duty(streams, "P1")) == pytest.approx(_duty(streams, "Q1"), rel=1e-3)
    assert heat("S4", "S5", t4, t5, _duty(streams, "P2")) == pytest.approx(_duty(streams, "Q2"), rel=1e-3)


def test_adiabatic_rises_of_design_d010(streams):
    mat = {c["id"]: c for c in _load("process/materials.yaml")["components"]}
    cp = lambda s: sum(m * mat[k]["liquid_heat_capacity"] / MW[k] for k, m in s.items())  # noqa: E731
    for sid, stated in (("S4", 171), ("S5", 109)):
        s = _kg(streams, sid)
        heat = s["MMA"] * 57800 / MW["MMA"] + s["MA"] * 78200 / MW["MA"]
        assert round(heat / cp(s)) == stated
        for doc in ("DESIGN.md", "README.md"):
            assert f"{stated} K" in _text(doc), doc


def _balance():
    pytest.importorskip("scipy")  # the script imports scipy; thermo only where vapour data are needed
    spec = importlib.util.spec_from_file_location("pmma_balance", PROCESS / "scripts" / "pmma_balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_balance_script_resolves_the_same_plant(streams):
    module = _balance()
    from scipy.optimize import fsolve

    fresh, purge = fsolve(module.residuals, [7300.0, 0.037], xtol=1e-12)
    assert fresh == pytest.approx(streams["S1"]["flow"]["value"], abs=0.1)
    s = module.plant(fresh, purge)
    for sid in ("S2", "S3", "S11", "S16", "S20"):
        assert sum(s[sid].values()) == pytest.approx(streams[sid]["flow"]["value"], abs=0.1)
    assert sum(s["S21"].values()) == pytest.approx(streams["S21"]["flow"]["value"], abs=0.1)
    shaft = module.SHAFT_TO_BATH * (module.GEAR_PUMP_KW + module.CUTTER_AND_BATH_KW)
    assert shaft == pytest.approx(153.0)
    q5 = module.sensible(s["S11"], module.T_PELLET, module.T_V2) + shaft
    assert round(q5, 1) == _duty(streams, "Q5")


def test_hot_oil_heat_follows_the_script():
    pytest.importorskip("scipy")
    pytest.importorskip("thermo")
    module = _balance()
    from scipy.optimize import fsolve

    fresh, purge = fsolve(module.residuals, [7300.0, 0.037], xtol=1e-12)
    s = module.plant(fresh, purge)
    demand = (module.sensible(s["S5"], module.T_R102, module.T_V1) + module.sensible(s["S8"], module.T_V1, module.T_V2)
              + sum(s["S7"][k] / module.MW[k] * module.hvap(k, module.T_V1) for k in module.MON) / 3600
              + sum(s["S9"][k] / module.MW[k] * module.hvap(k, module.T_V2) for k in module.MON) / 3600)
    q3 = demand - module.SHAFT_TO_MELT * module.EXTRUDER_KW
    assert q3 == pytest.approx(_duty(_streams_of(), "Q3"), abs=0.1)


def _streams_of() -> dict:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def test_the_recovery_was_simulated():
    sim = _load("process/simulation.yaml")
    assert set(sim["exclude"]) >= {"R101", "R102", "V101", "V102", "P201", "X301"}
    assert sim["components"]["MA"] == "Ethyl acetate"
    assert (PROCESS / "process" / "simulation-run.json").is_file()
    assert "ethyl acetate" in _text("DESIGN.md")


def test_every_energy_stream_reaches_the_lci(streams):
    rows = {r["key"]: r for r in csv.DictReader((PROCESS / "lca" / "inventory.csv").open(encoding="utf-8"))}
    cw = sum(_duty(streams, q) for q in ("Q1", "Q2", "Q4", "Q5"))
    assert float(rows["product:CW"]["plant"]) == pytest.approx(cw, rel=1e-4)
    power = sum(_duty(streams, p) for p in ("P1", "P2", "P3", "P4", "P5"))
    assert float(rows["feed:POWER"]["plant"]) == pytest.approx(power)
    assert float(rows["feed:HOTOIL"]["plant"]) == pytest.approx(_duty(streams, "Q3"))
    assert float(rows["feed:POWER"]["quantity"]) == pytest.approx(0.126, abs=5e-4)
    assert "consumable:di-tert-butyl-peroxide" in rows and "consumable:n-dodecyl-mercaptan" in rows
    mappings = _load("lca/mappings.yaml")["exchanges"]
    link = mappings["feed:SM"]["dataset"]
    dataset = _load(link["path"], KIT)
    assert link["product"] in {e["key"] for e in dataset["exchanges"]}
    assert "methyl-methacrylate-1" in link["path"]
    ma = mappings["feed:SC"]["dataset"]
    assert ma["path"].startswith("processes/acrylate-esters-1/lca/datasets/")
    assert ma["path"].endswith("-methyl.yaml")
    assert ma["product"] in {e["key"] for e in _load(ma["path"], KIT)["exchanges"]}


def test_benchmark_binding_and_publication():
    bench = _load("benchmarks/polymers.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "pmma-1")
    assert set(binding["kpis"]) == {"pmma-specific-monomer", "pmma-specific-electricity", "pmma-specific-hot-oil-heat"}
    for kpi in binding["kpis"]:
        assert "no_open_reference" in bench["kpis"][kpi]
    dataset = _load("lca/dataset.yaml")
    assert binding["dataset"] == dataset["id"]
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "polymers" in manifest["families"]
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.17"


def test_registered():
    coverage = _load("coverage.yaml", KIT)
    entry = next(e for e in coverage["entries"] if e["id"] == "polymethyl-methacrylate")
    assert entry["covered_by"][0]["process"] == "pmma-1"
    assert "[`pmma-1`](processes/pmma-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")
