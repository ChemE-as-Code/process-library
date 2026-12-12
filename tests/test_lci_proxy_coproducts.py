"""Estimate proxies whose route has co-products (ADR 0050): the inputs are the whole route's, the
mass on the basis counts the co-products, and the build allocates the inputs by the hierarchy of
docs/system-model.md (WBCSD price ratio, else mass) before linking."""

from __future__ import annotations

import pytest

yaml = pytest.importorskip("yaml")
pytest.importorskip("openpyxl")

from test_lci_estimate_proxies import H2, H2_PATH, USER, _activities, _build, _consumer, _exchange, _json, _proxy, library  # noqa: E402,F401

DB = "cheme-as-code-atlas-0.1.0"
#: the route: 0.4 kg of hydrogen and 1.6 kg of water make 1 kg of the solvent and 1 kg of oxygen
ROUTE = [
    {"dataset": {"path": H2_PATH, "product": "product:H2"}, "amount": 0.4, "source": "fixture: the route's hydrogen"},
    {"use": "water", "amount": 1.6, "source": "fixture: the route's water"},
]
OXYGEN = [{"chemical": "oxygen", "amount": 1.0, "source": "fixture: the co-product"}]


def _prices(solvent: float, oxygen: float) -> dict:
    return {
        "unused-solvent": {"value": solvent, "unit": "USD/kg", "year": 2024, "source": "fixture price"},
        "oxygen": {"value": oxygen, "unit": "USD/kg", "year": 2024, "source": "fixture price"},
    }


def test_mass_allocation_gives_the_proxy_its_share_of_the_route(library, tmp_path) -> None:
    _proxy(library, inputs=ROUTE, coproducts=OXYGEN, allocation={"method": "mass", "source": "fixture: no open price"})
    _consumer(library)
    out = tmp_path / "out"
    report = _build(library, out)
    assert report.errors == [] and report.gaps == [], (report.errors, report.gaps)

    activities = _activities(out / "lci" / f"{DB}.xlsx")
    proxy = activities["proxy:solvent"]
    hydrogen = next(e for e in proxy["exchanges"] if e.get("atlas code") == H2)
    assert hydrogen["amount"] == pytest.approx(0.2) and "0.4 x 0.5, mass allocation, ADR 0050" in hydrogen["comment"]
    assert _exchange(proxy, "proxy:water")["amount"] == pytest.approx(0.8)
    meta = proxy["meta"]
    assert (meta["atlas allocation"], meta["atlas allocation share"], meta["atlas coproducts"]) == ("mass", 0.5, "oxygen 1 kg/kg")
    assert "co-products (ADR 0050), allocated by mass (price ratio unknown" in meta["comment"]
    solvent = _exchange(activities[USER], "feed:SOLVENT")
    assert "co-products take 0.5 of the inputs by mass allocation (ADR 0050)" in solvent["atlas estimate"]

    package = _json(out / "lci" / "datapackage.json")
    page = next(a for a in package["activities"] if a["code"] == "proxy:solvent")
    allocation = page["estimate"]["allocation"]
    assert (allocation["method"], allocation["share"], allocation["follows_hierarchy"], allocation["price_ratio"]) == ("mass", 0.5, True, None)
    assert allocation["outputs"] == {"unused-solvent": 1.0, "oxygen": 1.0} and allocation["shares"]["oxygen"] == pytest.approx(0.5)


def test_economic_allocation_when_the_price_ratio_is_above_five(library, tmp_path) -> None:
    _proxy(library, inputs=ROUTE, coproducts=OXYGEN, allocation={"method": "economic", "prices": _prices(10.0, 1.0), "source": "fixture"})
    _consumer(library)
    out = tmp_path / "out"
    report = _build(library, out)
    assert report.errors == [], report.errors
    proxy = _activities(out / "lci" / f"{DB}.xlsx")["proxy:solvent"]
    share = 10.0 / 11.0
    assert proxy["meta"]["atlas allocation share"] == pytest.approx(share)
    assert _exchange(proxy, "proxy:water")["amount"] == pytest.approx(1.6 * share)
    page = next(a for a in _json(out / "lci" / "datapackage.json")["activities"] if a["code"] == "proxy:solvent")
    assert page["estimate"]["allocation"]["price_ratio"] == 10.0


@pytest.mark.parametrize(
    "changes, message",
    [
        ({"inputs": [{**ROUTE[0], "amount": 0.2}, {**ROUTE[1], "amount": 0.8}], "coproducts": OXYGEN, "allocation": {"method": "mass", "source": "fixture"}},
         "kg per kg, not 1 + co-products 1 = 2"),
        ({"inputs": ROUTE, "coproducts": OXYGEN, "allocation": {"method": "economic", "source": "fixture"}},
         "allocation.method economic is not the hierarchy's mass (price ratio unknown"),
        ({"inputs": ROUTE, "coproducts": OXYGEN, "allocation": {"method": "mass", "prices": _prices(10.0, 1.0), "source": "fixture"}},
         "allocation.method mass is not the hierarchy's economic (price ratio 10"),
        ({"inputs": ROUTE, "coproducts": [{"chemical": "unused-solvent", "amount": 1.0, "source": "fixture"}], "allocation": {"method": "mass", "source": "fixture"}},
         "is named twice, or is the proxy's own chemical"),
        ({"inputs": ROUTE, "coproducts": OXYGEN, "allocation": {"method": "mass", "prices": {"water": {"value": 1, "unit": "USD/kg", "year": 2024, "source": "fixture"}}, "source": "fixture"}},
         "allocation.prices names water, which is not one of its products"),
        ({"basis": "non-mass", "basis_reason": "fixture: the amounts are not masses", "inputs": ROUTE, "coproducts": OXYGEN, "allocation": {"method": "mass", "source": "fixture"}},
         "the proxy needs a mass or stoichiometric basis, not non-mass"),
        ({"inputs": ROUTE, "coproducts": OXYGEN}, "'allocation' is a dependency of 'coproducts'"),
    ],
    ids=["mass-with-coproducts", "economic-without-prices", "mass-against-the-ratio", "own-chemical", "stray-price", "non-mass", "no-allocation"],
)
def test_the_route_and_its_allocation_are_checked(library, tmp_path, changes: dict, message: str) -> None:
    _proxy(library, **changes)
    report = _build(library, tmp_path / "out")
    assert any(("proxies.solvent" in e or "proxies/solvent" in e) and message in e for e in report.errors), report.errors


def test_a_stated_deviation_keeps_another_method(library, tmp_path) -> None:
    allocation = {"method": "mass", "prices": _prices(10.0, 1.0), "deviation": "fixture: a sector rule allocates this route by mass", "source": "fixture"}
    _proxy(library, inputs=ROUTE, coproducts=OXYGEN, allocation=allocation)
    _consumer(library)
    out = tmp_path / "out"
    assert _build(library, out).errors == []
    page = next(a for a in _json(out / "lci" / "datapackage.json")["activities"] if a["code"] == "proxy:solvent")
    assert (page["estimate"]["allocation"]["share"], page["estimate"]["allocation"]["follows_hierarchy"]) == (0.5, False)
    assert "deviation: fixture: a sector rule" in _activities(out / "lci" / f"{DB}.xlsx")["proxy:solvent"]["meta"]["comment"]


def test_an_unregistered_coproduct_is_refused(library, tmp_path) -> None:
    _proxy(library, inputs=ROUTE, coproducts=[{"chemical": "not-in-registry", "amount": 1.0, "source": "fixture"}], allocation={"method": "mass", "source": "fixture"})
    _consumer(library)
    report = _build(library, tmp_path / "out")
    assert any("proxies.solvent" in e and "co-product 'not-in-registry' is not in the registry" in e for e in report.errors), report.errors
