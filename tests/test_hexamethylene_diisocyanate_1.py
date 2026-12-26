"""Issue #1488. Check the unallocated patent basis and the HDI inventory."""

from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes" / "hexamethylene-diisocyanate-1"


def load(name):
    return yaml.safe_load((PROCESS / name).read_text(encoding="utf-8"))


def test_recycle_and_isolated_yield():
    """US20050070734A1 Example 1 gives gross reactor rates and isolated yield."""
    mw = {c["id"]: c["molar_mass"] for c in load("process/materials.yaml")["components"]}
    flows = {s["id"]: s["state"]["design"]["flow"]["value"]
             for s in load("process/flowsheet.yaml")["streams"] if "template" in s}
    extent = flows["S1"] / mw["HMDA"]
    assert (flows["S2"] + flows["S7"]) / mw["PH"] == pytest.approx(4 * extent)
    assert flows["S14"] / mw["CB"] == pytest.approx(extent)
    assert flows["S12"] / mw["HDI"] == pytest.approx(0.985 * extent)
    assert flows["S8"] / mw["HCL"] == pytest.approx(4 * extent)
    assert flows["S2"] - 2 * extent * mw["PH"] == pytest.approx(flows["S9"])
    assert flows["S9"] > 0
    assert flows["S13"] == pytest.approx(flows["S3"] + 0.015 * extent * mw["HDI"])


def test_inventory_boundary_and_shares():
    data = load("lca/dataset.yaml")
    amounts = {e["key"]: e["amount"] for e in data["exchanges"]}
    assert sum(v for k, v in amounts.items() if k.startswith("feed:") and k != "feed:POWER") == pytest.approx(
        sum(amounts[f"product:{k}"] for k in ("HDIP", "HCLG", "RES", "VENT"))
    )
    assert amounts["product:VENT"] > 0
    assert load("lca/lca.yaml")["allocation"]["method"] == "mass"
    assert set(data["allocation"]["coproducts"]) == {"HDIP", "HCLG"}
    total = amounts["product:HDIP"] + amounts["product:HCLG"]
    results = (PROCESS / "lca/results.md").read_text(encoding="utf-8")
    for key in ("HDIP", "HCLG"):
        assert f"{key} {amounts['product:' + key] / total:.1%}" in results
