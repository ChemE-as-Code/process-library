"""Audit cited measurements against local simulation files. Never execute a model."""

import argparse
from hashlib import sha256
import math
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile, is_zipfile

import yaml


HERE = Path(__file__).resolve().parent


def attached(graphic, side):
    return any(c.get("IsAttached", "").lower() == "true"
               for c in graphic.findall(f"{side}Connectors/Connector"))


def verify(path, records, pairs):
    # Parse only a known simulation, never the outer archive with its abstract.
    record = records[sha256(path.read_bytes()).hexdigest()]
    number = record["fossee"]
    pair = pairs.get(number)
    if is_zipfile(path):
        with ZipFile(path) as archive:
            root = ElementTree.fromstring(archive.read(archive.namelist()[0]))
    else:
        root = ElementTree.parse(path).getroot()
    graphics = {g.findtext("Name"): g for g in root.find("GraphicObjects")}
    inputs = outputs = 0.0
    product = feed = None
    calculated = True
    loops = []
    objects = root.find("SimulationObjects")
    package_ids = {s.findtext("PropertyPackage") for s in objects}
    packages = {p.findtext("ComponentName") or p.findtext("Type").split(".")[-1]
                for p in root.find("PropertyPackages") if p.findtext("ID") in package_ids}
    for obj in objects:
        kind = obj.findtext("Type").split(".")[-1]
        if kind == "EnergyStream":
            continue
        calculated &= obj.findtext("Calculated") == "true"
        if kind == "Recycle":
            loops.append(obj.findtext("Converged"))
        if kind != "MaterialStream":
            continue
        graphic = graphics[obj.findtext("Name")]
        tag = graphic.findtext("Tag")
        upstream = attached(graphic, "Input")
        downstream = attached(graphic, "Output")
        if upstream and downstream:
            continue
        phase = obj.find("Phases")[0]
        rate = float(phase.findtext("Properties/massflow") or "nan") * 3.6
        if upstream:
            outputs += rate
            if tag == record["outlet"]:
                product = rate
        else:
            inputs += rate
            if pair and tag == pair["feed"]:
                feed = rate
                if pair["feed_basis"] != "whole stream":
                    name = pair["feed_basis"].removesuffix(" component")
                    compound = next(c for c in phase.find("Compounds") if c.findtext("Name") == name)
                    feed *= float(compound.findtext("MassFraction"))
    balance = "OPEN"
    if inputs > 0 and math.isfinite(inputs + outputs):
        balance = "closed" if abs(outputs / inputs - 1) <= 0.001 else "fails"
    convergence = "OPEN"
    if "false" in loops:
        convergence = "no"
    elif calculated and all(flag == "true" for flag in loops):
        convergence = "yes"
    if product is None:
        raise ValueError(f"{number}: outlet missing")
    checks = {
        "packages": (packages, set(record["packages"])),
        "mass_balance": (balance, record["mass_balance"]),
        "converged": (convergence, record["converged"]),
        "stream_t_h": (float(f"{product:.5g}") if math.isfinite(product) else None,
                       record["stream_t_h"]),
    }
    if pair:
        checks["kg_per_kg"] = (round(feed / product, 6), pair["kg_per_kg"])
    for key, (actual, expected) in checks.items():
        if actual != expected:
            raise ValueError(f"{number}: {key} {actual} != {expected}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models", nargs="+", type=Path)
    args = parser.parse_args()
    candidates = yaml.safe_load((HERE / "candidates.yaml").read_text())["candidates"]
    records = {r["sha256"]: r for r in candidates if "sha256" in r}
    pairs = {p["fossee"]: p for p in yaml.safe_load((HERE / "pairs.yaml").read_text())["pairs"]}
    for path in args.models:
        verify(path, records, pairs)
    print(f"Verified {len(args.models)} model files")
