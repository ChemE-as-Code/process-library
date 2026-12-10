"""The cradle-to-gate screening chain of tris-hydrochloride-1 (DESIGN.md D-009): tris-1 and the library's upstream entries linked into the study.

Run with `cheme run scripts/lca_chain.py` (about 5 minutes). Why a script: core resolves a `dataset:` background
only inside the study's own folder, and the library's datasets (hydrogen-1, formaldehyde-1, ...) leave their own
inputs (natural gas, power, steam, water, cooling water) without a background: linked from lca/lca.yaml alone, they
are all gaps and the footprint has no total (the library's rule, ADR 0029). This script builds, in build/chain/ (a copy,
never the committed files), the chain that open factors allow:

1. the dataset of tris-1 from its own screening chain (`cheme run scripts/lca_chain.py` in processes/tris-1 first:
   its build/chain/lca/dataset.yaml with the datasets it links), copied into build/chain/lca/datasets/ with the
   copies of hydrogen-chloride-1 (and, for its chlorine, chlor-alkali-1, and its hydrogen, hydrogen-1): each exchange
   that lacks a background gets the open factor of its kind (MAP below), as in tris-1;
2. lca/lca.yaml with the `missing:` flows of the base and the acid turned into `dataset:` links (the ethanol stays a
   gap: its ethylene has no open factor; 3.8 g per kg);
3. `cheme assess lca --write` in build/chain/, and the results copied to lca/chain-results.md and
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

# library datasets of the purchased inputs, copied and linked
COPY = ["hydrogen-chloride-1", "chlor-alkali-1", "hydrogen-1"]
TRIS = ROOT.parent / "tris-1" / "build" / "chain" / "lca"
# exchange key -> (factor id, note): the open factor of its kind (projects' lca/factors.yaml)
MAP = {
    "feed:NG": "natural-gas-upstream-kg", "feed:NGF": "natural-gas-upstream-kg", "feed:NATGAS": "natural-gas-upstream-kg",
    "feed:SYNGAS": "natural-gas-upstream-kg",
    "feed:DMW": "water-kg", "feed:PW": "water-kg", "feed:WATER": "water-kg", "feed:BFW": "water-kg",
    "feed:POWER": "eea-ener038-2024:electricity-de",
    "feed:LPS": "steam-heat", "feed:MPS": "steam-heat", "feed:HPS": "steam-heat",
    "product:CW": "cooling-water-kwh",
    "product:BD": "wastewater-kg", "product:WW": "wastewater-kg", "product:BLOWDOWN": "wastewater-kg",
}
# exchange key of a copied dataset -> (copied dataset, its product)
DATASETS = {
    "hydrogen-chloride-1": {"feed:CL2": ("chlor-alkali-1", "product:CL2"), "feed:H2": ("hydrogen-1", "product:H2")},
}
# the study's flows: key -> (dataset file in build/chain/lca/datasets, product)
FLOWS = {
    "feed:TRISF": ("tris-1", "product:TRIS"),
    "feed:HCLF": ("hydrogen-chloride-1", "product:HCLACID"),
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
    # tris-1: its chain dataset and the datasets it links
    if not (TRIS / "dataset.yaml").exists():
        print("run `cheme run scripts/lca_chain.py` in processes/tris-1 first")
        return 1
    for f in (TRIS / "datasets").glob("*.yaml"):
        if not (WORK / "lca" / "datasets" / f.name).exists():
            shutil.copy(f, WORK / "lca" / "datasets" / f.name)
    shutil.copy(TRIS / "dataset.yaml", WORK / "lca" / "datasets" / "tris-1.yaml")
    # the factors of tris-1's chain (US grid) next to the German ones
    fac = yaml.safe_load((WORK / "lca" / "factors.yaml").read_text(encoding="utf-8"))
    if "egrid-2023" not in fac["include"]:
        fac["include"].append("egrid-2023")
    (WORK / "lca" / "factors.yaml").write_text(yaml.safe_dump(fac, sort_keys=False, width=200, allow_unicode=True), encoding="utf-8")
    # the study with the base and the acid linked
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
        head = ("# Screening chain of tris-hydrochloride-1 (scripts/lca_chain.py)\n\nThe library's upstream datasets linked to open factors; a screening carbon footprint, not a complete LCA. "
                "Generated by `cheme run scripts/lca_chain.py`; the committed lca/results.md is the library's partial result.\n\n")
        (ROOT / "lca" / "chain-results.md").write_text(head + res.read_text(encoding="utf-8"), encoding="utf-8")
        shutil.copy(WORK / "lca" / "results.csv", ROOT / "lca" / "chain-contributions.csv")
        print("written lca/chain-results.md")
    else:
        print("no results; see build/chain.log")
    return 0


if __name__ == "__main__":
    sys.exit(main())
