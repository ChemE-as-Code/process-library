"""Check the published states independently of the shaft and furnace calculations."""
import re
from collections import Counter
from pathlib import Path

import yaml


def test_dri_eaf_elements():
    folder = Path(__file__).resolve().parents[1] / "processes/dri-eaf-steel-1/process"
    materials = yaml.safe_load((folder / "materials.yaml").read_text())
    components = {item["id"]: item for item in materials["components"]}
    streams = yaml.safe_load((folder / "flowsheet.yaml").read_text())["streams"]
    for step in ("DR1", "EAF1"):
        residue = Counter()
        for stream in streams:
            state = stream["state"]["design"]
            if "flow" not in state:
                continue
            sign = int(stream["to"].startswith(step + ".")) - int(stream["from"].startswith(step + "."))
            mass = sign * state["flow"]["value"]
            residue["mass"] += mass
            for key, fraction in state["composition"]["values"].items():
                component = components[key]
                amount = mass * fraction / component["molar_mass"]
                for atom, count in re.findall(r"([A-Z][a-z]?)(\d*)", component["formula"]):
                    residue[atom] += amount * int(count or 1)
        assert set(residue) >= {"Fe", "C", "O"}
        assert max(map(abs, residue.values())) < 1e-6, residue
