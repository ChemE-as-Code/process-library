"""Synthetic inventories, one kg of carbon per reference unit."""

import csv
import json
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_open_plausibility as tool


@pytest.fixture
def library(tmp_path):
    def write(path, data):
        file = tmp_path / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(yaml.safe_dump(data))

    write(
        "chemicals/chemicals.yaml",
        {
            "chemicals": [
                {"slug": "carbon", "name": "Carbon", "formula": "C"},
                {"slug": "carbon-dioxide", "name": "Carbon dioxide", "formula": "CO2"},
            ]
        },
    )
    units = {
        "carbon": "kilogram",
        "diesel": "kilogram",
        "electricity": "kilowatt hour",
        "heat-from-steam": "megajoule",
        "lorry": "ton kilometer",
    }
    write(
        "lci/mappings.yaml",
        {"technosphere": {k: {"activity": {"unit": u}} for k, u in units.items()}},
    )
    activities = []
    (tmp_path / "build").mkdir()
    with (tmp_path / "build" / "test-lcia-results.csv").open("w") as stream:
        writer = csv.writer(stream)
        writer.writerow(["code", "indicator", "unit", "value", "value unit"])
        # Median 3, MAD 1, interval [-2, 8].
        for i, score in enumerate([1, 2, 3, 4, 9]):
            writer.writerow(
                [
                    f"open:a{i}",
                    "IPCC AR6 GWP100",
                    "kilogram",
                    score,
                    "kg CO2-Eq per kilogram",
                ]
            )
            inputs = [
                {"use": "carbon", "amount": [1, 2, 2, 1, 6][i]},
                {"use": "electricity", "amount": 99 if i < 4 else 100},
                {"use": "heat-from-steam", "amount": 3.6},
                {"use": "lorry", "amount": 50},
            ]
            a = {
                "id": f"a{i}",
                "reference_product": "carbon",
                "unit": "kilogram",
                "location": "GLO",
                "inputs": inputs,
            }
            if i in (1, 2):
                # About one kg C emitted, plus one in product.
                a["emissions"] = [
                    {
                        "flow": {"name": "Carbon dioxide, fossil", "unit": "kilogram"},
                        "amount": 44 / 12,
                        "source": "CO2e carried as fossil CO2"
                        if i == 2
                        else "oxidation",
                    }
                ]
            if i == 3:
                inputs.append({"use": "diesel", "amount": 10})
            activities.append(a)
    write("lci/open/test.yaml", {"activities": activities})
    return tmp_path


def test_screens(library):
    report = tool.check(library, library / "build")
    rows = {(r["id"], r["check"]): r for r in report["rows"]}
    for check in tool.CHECKS:
        assert rows["open:a0", check]["status"] == "assessed"
        assert rows["open:a4", check]["status"] == "flagged"
    assert rows["open:a4", "carbon"]["value"] == pytest.approx(5 / 6)
    assert rows["open:a1", "carbon"]["status"] == "assessed"
    assert "CO2e" in rows["open:a2", "carbon"]["reason"]
    assert rows["open:a3", "mass"]["value"] == 1
    assert rows["open:a4", "energy"]["value"] == 101
    assert rows["open:a4", "gwp100"]["limit"] == (-2, 8)
    assert report["counts"]["carbon"] == {
        "assessed": 3,
        "flagged": 1,
        "not assessed": 2,
    }


def test_cli(library):
    args = [
        "--build",
        str(library / "build"),
        "--json",
        str(library / "r.json"),
        "--markdown",
        str(library / "r.md"),
    ]
    assert tool.main(args, library) == 0
    assert tool.main(args + ["--strict"], library) == 1
    assert "open:a4" in (library / "r.md").read_text()
    assert (
        json.loads((library / "r.json").read_text())["counts"]["mass"]["flagged"] == 1
    )
    with pytest.raises(SystemExit) as exc:
        tool.main(["--build", str(library / "missing")], library)
    assert exc.value.code == 2


def test_incomplete(library):
    path = library / "lci/open/test.yaml"
    data = yaml.safe_load(path.read_text())
    first = data["activities"][0]
    first["reference_product"] = "mixture"
    first["inputs"] = first["inputs"][:1]
    path.write_text(yaml.safe_dump(data))
    report = tool.check(library, library / "build")
    reasons = {r["check"]: r["reason"] for r in report["rows"] if r["id"] == "open:a0"}
    assert "composition" in reasons["carbon"]
    assert "no direct" in reasons["energy"]
    assert report["counts"]["gwp100"]["not assessed"] == 5


@pytest.mark.parametrize(
    "service", ["inert-waste-landfill", "textile-wet-processing-synthetic"]
)
def test_kilogram_service(library, service):
    mappings = tool.read(library / "lci/mappings.yaml")
    mappings["technosphere"][service] = {"activity": {"unit": "kilogram"}}
    activity = {
        "reference_product": "carbon",
        "inputs": [{"use": "carbon", "amount": 0.1}, {"use": service, "amount": 1}],
    }
    rows = {
        k: (v, reason)
        for k, v, _, reason in tool.inventory(activity, mappings, {"carbon": 1}, {})
    }
    assert rows["mass"] == (0.1, "")
    assert rows["carbon"] == (0.9, "")


@pytest.mark.parametrize(
    "name", ["Methane, difluoro-, HFC-32", "Ethane, pentafluoro-, HFC-125"]
)
def test_unknown_emission_preserves_identity(library, name):
    mappings = tool.read(library / "lci/mappings.yaml")
    activity = {
        "reference_product": "carbon",
        "inputs": [{"use": "carbon", "amount": 1}],
        "emissions": [{"flow": {"name": name, "unit": "kilogram"}, "amount": 1}],
    }
    carbon = {"carbon": 1, "methane": 0.75, "ethane": 0.8}
    reasons = {
        k: reason for k, _, _, reason in tool.inventory(activity, mappings, carbon, {})
    }
    assert reasons["carbon"] == "unknown emission: " + name.lower()


def test_known_emission_names(library):
    mappings = tool.read(library / "lci/mappings.yaml")
    activity = {
        "reference_product": "carbon",
        "inputs": [{"use": "carbon", "amount": 1.75}],
        "emissions": [
            {"flow": {"name": name, "unit": "kilogram"}, "amount": 1}
            for name in ("Methane, non-fossil", "Dinitrogen monoxide")
        ],
    }
    carbon = {"carbon": 1, "methane": 0.75, "nitrous oxide": 0}
    rows = {
        k: (v, reason)
        for k, v, _, reason in tool.inventory(activity, mappings, carbon, {})
    }
    assert rows["carbon"] == (0, "")
