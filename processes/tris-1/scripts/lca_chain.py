"""The cradle-to-gate screening chain of tris-1 (DESIGN.md D-012): the library's upstream entries linked into the study.

Run with `cheme run scripts/lca_chain.py` (about 5 minutes). Why a script: core resolves a `dataset:` background
only inside the study's own folder, and the library's datasets (hydrogen-1, formaldehyde-1, ...) leave their own
inputs (natural gas, power, steam, water, cooling water) without a background: linked from lca/lca.yaml alone, they
are all gaps and the footprint has no total (the library's rule, ADR 0029). This script builds, in build/chain/ (a copy,
never the committed files), the chain that open factors allow:

1. copies of the library datasets of the purchased inputs and of their own purchased inputs (hydrogen-1,
   formaldehyde-1, methanol-1, nitric-acid-1, ammonia-1) into build/chain/lca/datasets/, and gives each exchange
   that lacks a background the open factor of its kind (MAP below): natural gas by its upstream (well-to-tank)
   factor only, because its combustion CO2 is already a characterised emission of the dataset, electricity the US
   Gulf Coast grid, steam heat, cooling water, process water and wastewater the project factors of lca/factors.yaml;
2. the nitromethane placeholder: scripts/nitromethane-proxy/ (a Tier 0 stoichiometric estimate, CH4 + HNO3 ->
   CH3NO2 + H2O at an ASSUMED efficiency) generated with `cheme assess lci-estimate --write`, its inputs linked to
   the nitric-acid-1 copy and to natural gas, its energy to the project factors;
3. lca/lca.yaml with the three `missing:` flows (formalin, nitromethane, hydrogen) turned into `dataset:` links;
4. `cheme assess lca --write` in build/chain/, and the results copied to lca/chain-results.md and
   lca/chain-contributions.csv (the committed lca/results.md stays the library's partial result).

The gaps that remain (KOH, triethylamine, oxalic acid, carbon, Raney nickel, the incineration and metal recovery,
the syngas of methanol-1 counted as natural gas upstream only: the reformer's CO2 is not in it) are listed in
lca/chain-results.md: the chain is a screening carbon footprint, never a complete LCA.
"""

from __future__ import annotations

import csv
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT.parent
WORK = ROOT / "build" / "chain"
EXE = shutil.which("cheme") or "cheme"

# purchased inputs of the study and the library datasets that make them (copied, linked)
COPY = ["hydrogen-1", "formaldehyde-1", "methanol-1", "nitric-acid-1", "ammonia-1"]
# exchange key -> (factor id, note): the open factor of its kind (projects' lca/factors.yaml)
MAP = {
    "feed:NG": "natural-gas-upstream-kg", "feed:NGF": "natural-gas-upstream-kg", "feed:NATGAS": "natural-gas-upstream-kg",
    "feed:SYNGAS": "natural-gas-upstream-kg",
    "feed:DMW": "water-kg", "feed:PW": "water-kg", "feed:WATER": "water-kg", "feed:BFW": "water-kg",
    "feed:POWER": "egrid-2023:electricity-us-srmv",
    "feed:LPS": "steam-heat", "feed:MPS": "steam-heat", "feed:HPS": "steam-heat",
    "product:CW": "cooling-water-kwh",
    "product:BD": "wastewater-kg", "product:WW": "wastewater-kg", "product:BLOWDOWN": "wastewater-kg",
}
# exchange key of a copied dataset -> (copied dataset, its product)
DATASETS = {
    "formaldehyde-1": {"feed:MEOH": ("methanol-1", "product:MEOH")},
    "nitric-acid-1": {"feed:NH3": ("ammonia-1", "product:NH3")},
}
# the study's flows: key -> (dataset file in build/chain/lca/datasets, product)
FLOWS = {
    "feed:FORMALIN": ("formaldehyde-1", "product:FORMALIN"),
    "feed:H2F": ("hydrogen-1", "product:H2"),
    "feed:NMF": ("nitromethane-proxy", "product:NM"),
}


def run(args: list[str], cwd: Path) -> str:
    out = subprocess.run([EXE, *args], cwd=cwd, capture_output=True, text=True, check=False)
    return out.stdout + out.stderr


def link_dataset(path: Path, own: dict[str, tuple[str, str]]) -> None:
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    for e in doc["exchanges"]:
        if e.get("free") or e["type"] in ("product", "emission"):
            continue
        key = e["key"]
        link = e.get("link") or {}
        if "factor" in link or "dataset" in link or "elementary" in link:
            continue
        if key in own:
            name, product = own[key]
            e["link"] = {"dataset": {"path": f"lca/datasets/{name}.yaml", "product": product},
                         "source": "the copy of the library dataset " + name + " (scripts/lca_chain.py)"}
        elif key in MAP:
            e["link"] = {"factor": MAP[key], "source": "open factor of its kind (scripts/lca_chain.py MAP)",
                         "proxy": "natural gas upstream only (the combustion or reforming CO2 is a characterised emission of the dataset)" if "natural-gas" in MAP[key] else ""}
            if not e["link"]["proxy"]:
                del e["link"]["proxy"]
    path.write_text(yaml.safe_dump(doc, sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")


def main() -> int:
    if WORK.exists():
        shutil.rmtree(WORK)
    shutil.copytree(ROOT, WORK, ignore=shutil.ignore_patterns("build", ".git", "__pycache__", "BFD.xml", "PFD.xml", "datasets"))
    (WORK / "lca" / "datasets").mkdir(parents=True, exist_ok=True)
    for name in COPY:
        shutil.copy(LIB / name / "lca" / "dataset.yaml", WORK / "lca" / "datasets" / f"{name}.yaml")
        link_dataset(WORK / "lca" / "datasets" / f"{name}.yaml", DATASETS.get(name, {}))
    # the nitromethane placeholder
    nm = WORK / "nm"
    shutil.copytree(ROOT / "scripts" / "nitromethane-proxy", nm)
    print(run(["assess", "lci-estimate", "--write"], nm)[-300:])
    produced = nm / "lca" / "datasets" / "nitromethane-proxy.yaml"
    shutil.copy(produced, WORK / "lca" / "datasets" / "nitromethane-proxy.yaml")
    link_dataset(WORK / "lca" / "datasets" / "nitromethane-proxy.yaml", {"feed:HNO3": ("nitric-acid-1", "product:ACID")})
    # nitromethane's own gas and energy
    p = WORK / "lca" / "datasets" / "nitromethane-proxy.yaml"
    doc = yaml.safe_load(p.read_text(encoding="utf-8"))
    for e in doc["exchanges"]:
        if e["key"] == "feed:CH4":
            e["link"] = {"factor": "natural-gas-upstream-kg", "source": "methane feedstock: upstream factor only", "proxy": "natural gas stands for the methane feed"}
        if e["key"] == "input:electricity":
            e["link"] = {"factor": "egrid-2023:electricity-us-srmv", "source": "the Tier 0 default's electricity"}
        if e["key"] == "input:heat":
            e["link"] = {"factor": "steam-heat", "source": "the Tier 0 default's heat"}
    p.write_text(yaml.safe_dump(doc, sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")
    shutil.rmtree(nm)
    # the study with the three flows linked
    lca = yaml.safe_load((WORK / "lca" / "lca.yaml").read_text(encoding="utf-8"))
    for f in lca["flows"]:
        if f["key"] in FLOWS:
            name, product = FLOWS[f["key"]]
            f.pop("missing", None)
            f["dataset"] = {"path": f"lca/datasets/{name}.yaml", "product": product}
    (WORK / "lca" / "lca.yaml").write_text(yaml.safe_dump(lca, sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")
    log = run(["assess", "lca", "--write"], WORK)
    (ROOT / "build").mkdir(exist_ok=True)
    (ROOT / "build" / "chain.log").write_text(log, encoding="utf-8")
    res = WORK / "lca" / "results.md"
    if res.exists():
        head = ("# Screening chain of tris-1 (scripts/lca_chain.py)\n\nThe library's upstream datasets linked to open factors; a screening carbon footprint, not a complete LCA. "
                "Generated by `cheme run scripts/lca_chain.py`; the committed lca/results.md is the library's partial result.\n\n")
        (ROOT / "lca" / "chain-results.md").write_text(head + res.read_text(encoding="utf-8"), encoding="utf-8")
        shutil.copy(WORK / "lca" / "results.csv", ROOT / "lca" / "chain-contributions.csv")
        print("written lca/chain-results.md")
    else:
        print("no results; see build/chain.log")
    return 0


if __name__ == "__main__":
    sys.exit(main())
