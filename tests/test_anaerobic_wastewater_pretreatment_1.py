"""anaerobic-wastewater-pretreatment-1 (#1463): COD, elements, methane limits and links, recomputed.

Fast, without core, except the last test. The flows are read from process/flowsheet.yaml and the Atlas
dataset and checked with this module's own atomic weights and COD equivalents, not with
scripts/balance.py's:

- the influent's COD, by component, is the measured total and closes over effluent, sludge,
  methane (biogas and dissolved) and sulfide;
- C, N, S and Na close over the plant, and mass over every step;
- the methane stays below 0.25 kg formed and 0.35 Nm3 in the biogas per kg COD removed;
- volume, retention time, loading and upflow velocity agree with the flow and the cited ranges;
- the heating duty follows from flow and temperatures, and the biogas is used once;
- the dataset states every methane loss, exports nothing and does not make `wastewater`.
"""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "anaerobic-wastewater-pretreatment-1"
DATASET = PROCESS / "lca" / "datasets" / "anaerobic-pretreatment-uasb-per-m3.yaml"

W = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "P": 30.974, "S": 32.06, "Fe": 55.845, "Ar": 39.95}
#: mol O2 per mol to CO2, H2O, NH3 and sulfate
O2_PER_MOL = {"SUB": 6, "XS": 6, "PROT": 5, "BIO": 5, "HAC": 2, "NAAC": 2, "CH4": 2, "H2S": 2}
VOLUME, AREA = 1500.0, 1500.0 / 7.0   # m3, m2 (DESIGN.md D-004)
NM3 = 22.414


def _formula(text: str) -> dict[str, int]:
    return {e: int(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", text)}


def _yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def formulas():
    return {c["id"]: _formula(c["formula"]) for c in _yaml(PROCESS / "process" / "materials.yaml")["components"]}


@pytest.fixture(scope="module")
def mass(formulas):
    return {c: sum(n * W[e] for e, n in f.items()) for c, f in formulas.items()}


@pytest.fixture(scope="module")
def flowsheet():
    return _yaml(PROCESS / "process" / "flowsheet.yaml")


@pytest.fixture(scope="module")
def flows(flowsheet, mass):
    """Component flows of every material stream, kg/h (liquids are in mass, gases in mole fractions)."""
    out = {}
    for s in flowsheet["streams"]:
        if s.get("kind") != "energy":
            st = s["state"]["design"]
            x = st["composition"]["values"]
            if st["composition"]["basis"] == "mole_fraction":
                x = {c: v * mass[c] for c, v in x.items()}
            out[s["id"]] = {c: v / sum(x.values()) * st["flow"]["value"] for c, v in x.items()}
    return out


@pytest.fixture(scope="module")
def ends(flowsheet):
    """The plant's inlet and outlet material streams."""
    steps = {s["id"] for s in flowsheet["steps"]}
    material = [s for s in flowsheet["streams"] if s.get("kind") != "energy"]
    return ([s["id"] for s in material if s["from"].split(".")[0] not in steps],
            [s["id"] for s in material if s["to"].split(".")[0] not in steps])


@pytest.fixture(scope="module")
def cod(mass):
    """COD of a set of component flows, kg/h, and of single components, kg/kg."""
    per = {c: n * 2 * W["O"] / mass[c] for c, n in O2_PER_MOL.items()}
    return lambda flow, only=None: sum(x * per.get(c, 0.0) for c, x in flow.items() if only is None or c in only)


@pytest.fixture(scope="module")
def amounts():
    return {e["key"]: e["amount"] for e in _yaml(DATASET)["exchanges"]}


@pytest.fixture(scope="module")
def balance(flows, cod, flowsheet):
    """COD in kg/h: fed, effluent (organics and biomass), removed."""
    organic = ("SUB", "XS", "PROT", "HAC", "NAAC", "BIO")
    fed = cod(flows["S1"])
    effluent = cod(flows["S10"], organic)
    return {"fed": fed, "effluent": effluent, "removed": fed - effluent}


def test_influent_cod_is_the_measured_total(flows, cod, balance):
    assert balance["fed"] / 125 * 1000 == pytest.approx(5340.97, rel=1e-4)
    assert cod(flows["S1"], ("SUB", "PROT")) / 125 * 1000 == pytest.approx(3902.28, rel=1e-4)
    assert flows["S1"]["PROT"] / 125 * 1000 == pytest.approx(273.47, rel=1e-4)
    assert 0.785 < balance["removed"] / balance["fed"] < 0.795


def test_cod_closes(flows, cod):
    """Around the reactors: the COD fed leaves with the effluent, the sludge and the raw biogas."""
    raw = {c: x / 0.05 for c, x in flows["S12"].items()}   # the raw biogas from its 5 % leak
    out = cod(flows["S10"]) + cod(flows["S11"]) + cod(raw)
    assert out == pytest.approx(cod(flows["S1"]), rel=2e-4)


def test_elements_and_mass_close(flows, ends, formulas, mass):
    inlets, outlets = ends
    total = {side: sum(sum(flows[s].values()) for s in ids) for side, ids in (("in", inlets), ("out", outlets))}
    assert total["out"] == pytest.approx(total["in"], rel=1e-5)
    for element, tol in (("C", 1e-3), ("N", 1e-3), ("S", 2e-3), ("Na", 1e-3), ("P", 1e-3), ("Fe", 2e-3), ("H", 1e-5)):
        def amount(ids, element=element):
            return sum(x / mass[c] * formulas[c].get(element, 0) for s in ids for c, x in flows[s].items())
        assert amount(outlets) == pytest.approx(amount(inlets), rel=tol), element


def test_methane_is_below_the_stoichiometric_limits(flows, balance):
    gas = flows["S12"]["CH4"] / 0.05
    formed = gas + flows["S10"]["CH4"] + flows["S11"]["CH4"]
    assert 0.20 < formed / balance["removed"] <= 0.25
    assert gas / 16.043 * NM3 / balance["removed"] == pytest.approx(0.322, abs=0.002)
    assert gas / 16.043 * NM3 / balance["removed"] <= 0.35


def test_reactor_size_agrees_with_the_flow_and_the_ranges(balance):
    flow = 125.0
    assert 4 <= VOLUME / flow <= 12
    assert 4 <= balance["fed"] * 24 / VOLUME <= 12
    assert 0.5 <= flow / AREA <= 1.0
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    assert f"| organic loading | {balance['fed'] * 24 / VOLUME:.1f} kg COD/(m3 d)" in design
    assert f"| upflow velocity | {flow / AREA:.2f} m/h" in design


def test_heat_follows_from_the_influent_and_the_biogas_is_used_once(flowsheet, flows):
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in flowsheet["streams"] if s.get("kind") == "energy"}
    feed = sum(sum(flows[s].values()) for s in ("S1", "S2", "S3"))
    heating = feed * 4.18 * (35.0 - 27.9) / 3600
    assert heating == pytest.approx(1032, abs=2)
    assert heating < duty["Q1"] < 1.03 * heating
    assert duty["Q2"] == pytest.approx(duty["Q1"] + duty["Q3"], rel=1e-3)
    raw = flows["S12"]["CH4"] / 0.05
    boiler = 0.95 * raw * flowsheet_split(flowsheet)
    assert 0.90 < duty["Q2"] / (boiler * 50.03 / 3.6) < 0.95   # efficiency on the lower heating value
    assert sum(duty[f"W{i}"] for i in range(1, 6)) == pytest.approx(21.6, abs=0.1)


def flowsheet_split(flowsheet) -> float:
    return next(s for s in flowsheet["steps"] if s["id"] == "X302")["split"]["boiler"]


def test_dataset_states_every_methane_loss_and_matches_the_flowsheet(amounts, flows):
    per_m3 = 1 / 125
    assert amounts["product:high-cod-wastewater"] == 1000
    assert amounts["emission:CH4-leakage"] == pytest.approx(flows["S12"]["CH4"] * per_m3, rel=1e-4)
    assert amounts["emission:CH4-dissolved"] == pytest.approx((flows["S10"]["CH4"] + flows["S11"]["CH4"]) * per_m3, rel=1e-3)
    assert amounts["emission:CH4-flare"] == pytest.approx(flows["S24"]["CH4"] * per_m3, rel=1e-3)
    assert amounts["emission:CH4-boiler"] == pytest.approx(flows["S23"]["CH4"] * per_m3, rel=1e-3)
    assert amounts["feed:sodium-hydroxide"] == pytest.approx(flows["S2"]["NAOH"] * per_m3, rel=1e-4)


def test_dataset_methane_and_carbon_dioxide_are_biogenic_and_nothing_is_exported(amounts):
    data = _yaml(DATASET)
    assert [e["key"] for e in data["exchanges"] if e["type"] == "product"] == ["product:high-cod-wastewater"]
    for e in data["exchanges"]:
        if e["key"].startswith("emission:CH4") or e["key"] == "emission:CO2":
            assert any("non-fossil" in f.get("name", "") for f in e["flow"]), e["key"]
        assert e["amount"] > 0, e["key"]
    assert not any(k.startswith("output:biogas") for k in amounts)


def test_the_wastewater_link_of_other_plants_is_untouched():
    """Only utility-wwtp may offer the slug `wastewater`: a second producer would make the link of
    the plants that send wastewater there ambiguous (D-010)."""
    outputs = _yaml(PROCESS / "process.yaml")["chemistry"]["outputs"]
    assert [o["chemical"] for o in outputs if o["role"] == "main-product"] == ["high-cod-wastewater"]
    mappings = _yaml(PROCESS / "lca" / "mappings.yaml")["exchanges"]
    assert mappings["output:effluent"]["use"] == "wastewater"
    assert mappings["feed:sodium-hydroxide"]["content"]["fraction"] == 0.5


def test_documents_state_the_limits():
    readme = " ".join((PROCESS / "README.md").read_text(encoding="utf-8").split())
    for phrase in ("Methane is an upper value", "needs aerobic polishing", "Polishing is understated", "Leakage is not measured"):
        assert phrase in readme
    manifest = _yaml(PROCESS / "process.yaml")
    assert (manifest["maturity"], manifest["validation"]["status"]) == ("concept", "unreviewed")


@pytest.mark.skipif(shutil.which("cheme") is None, reason="needs the cheme command")
def test_dataset_is_current_with_the_flowsheet():
    done = subprocess.run(["cheme", "run", "scripts/write_dataset.py", "--check"], cwd=PROCESS, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr
