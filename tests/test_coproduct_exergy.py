"""Exported steam allocated by exergy (ADR 0056): the stated exergies against the compositions.

The processes that export steam (ethylene-1, ethylene-naphtha-1, mto-olefins-1, acrylonitrile-1,
formaldehyde-1)
allocate by exergy over their products and the steam. lca/lca.yaml states each material
product's standard chemical exergy in kJ/kg. This test recomputes it from the product's
composition in the regenerated lca/dataset.yaml: the ideal-gas formation enthalpy and absolute
entropy of each component (the chemicals package, looked up by the CAS number of
process/materials.yaml) give its Gibbs energy of formation, and the element exergies of Szargut,
Morris and Steward (1988, reference environment model II, 298.15 K) its chemical exergy. Gas-phase
basis, mixing terms neglected, as the lca.yaml sources state; the water of the formalin is taken
as liquid (its standard chemical exergy, 0.9 kJ/mol).

It also checks that the steam is a co-product of the allocation, has no inventory_key in
process.yaml (with the slug steam it would become an Atlas supplier of steam to other plants),
and that the library build's curated allocation uses the same method.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]

# element standard chemical exergies, kJ/mol of the element in its standard state (Szargut,
# Morris and Steward 1988, model II), and the absolute entropies of the elements, J/(mol K)
ELEMENT_EXERGY = {"C": 410.26, "H": 236.09 / 2, "O": 3.97 / 2, "N": 0.72 / 2, "Ar": 11.69}
ELEMENT_ENTROPY = {"C": 5.74, "H": 130.68 / 2, "O": 205.152 / 2, "N": 191.61 / 2, "Ar": 154.846}
T0 = 298.15
LIQUID_WATER = 0.9 / 18.01528 * 1000  # kJ/kg, Szargut's H2O(l)

STEAM = {
    "ethylene-1": ("HPS", set()),
    "ethylene-naphtha-1": ("HPS", set()),
    "mto-olefins-1": ("HPS", set()),
    "acrylonitrile-1": ("HPS", set()),
    "formaldehyde-1": ("MPS", {"FORMALIN"}),  # products whose water is liquid
}


def _load(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for element, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[element] = out.get(element, 0) + (int(n) if n else 1)
    return out


def _exergy(cas: str, formula: str) -> float:
    """Standard chemical exergy of an ideal gas, kJ/kg."""
    from chemicals import MW, S0g, Hfg

    atoms = _atoms(formula)
    s_elements = sum(n * ELEMENT_ENTROPY[e] for e, n in atoms.items())
    gf = Hfg(cas) / 1000 - T0 * (S0g(cas) - s_elements) / 1000
    return (gf + sum(n * ELEMENT_EXERGY[e] for e, n in atoms.items())) / MW(cas) * 1000


@pytest.mark.parametrize("process", sorted(STEAM))
def test_stated_exergy_matches_the_composition(process: str) -> None:
    pytest.importorskip("chemicals")
    folder = KIT / "processes" / process
    lca = _load(folder / "lca" / "lca.yaml")
    steam, liquid_water = STEAM[process]
    allocation = lca["allocation"]
    assert allocation["method"] == "exergy"
    assert steam in allocation["coproducts"]
    assert "deviation" not in allocation  # the library's own rule for exported steam
    cas = {c["id"]: str(c["cas"]) for c in _load(folder / "process" / "materials.yaml")["components"]}
    dataset = _load(folder / "lca" / "dataset.yaml")
    products = {e["key"].split(":", 1)[1]: e for e in dataset["exchanges"] if e["type"] == "product"}
    assert set(products) == set(allocation["coproducts"])  # the steam too, written as a product
    del products[steam]
    for name, exchange in products.items():
        fractions = exchange["composition"]["fractions"]
        formulas = exchange["composition"]["formulas"]
        value = 0.0
        for component, x in fractions.items():
            if component == "H2O" and name in liquid_water:
                value += x * LIQUID_WATER
            else:
                value += x * _exergy(cas[component], formulas[component])
        stated = allocation["properties"][name]["exergy"]
        assert value == pytest.approx(stated, abs=1.0), f"{process} {name}: {value:.1f} kJ/kg against {stated}"


@pytest.mark.parametrize("process", sorted(STEAM))
def test_exported_steam_is_a_coproduct_not_a_supplier(process: str) -> None:
    folder = KIT / "processes" / process
    steam, _ = STEAM[process]
    chemistry = _load(folder / "process.yaml")["chemistry"]
    rows = [r for group in chemistry.values() if isinstance(group, list) for r in group]
    assert all(r.get("inventory_key") != f"product:{steam}" for r in rows)
    dataset = _load(folder / "lca" / "dataset.yaml")
    exchange = next(e for e in dataset["exchanges"] if e["key"] == f"product:{steam}")
    assert exchange["type"] == "product"  # written as a co-product by core
    curated = _load(KIT / "lci" / "mappings.yaml")["allocation"]
    entry = curated[process]
    assert entry["method"] == "exergy"
    assert entry["rule"] == "physical-exergy"
