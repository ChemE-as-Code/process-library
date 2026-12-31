"""Market datasets: the supply-chain layer of the Atlas LCI database.

``markets/<substance>.yaml`` (schema ``schemas/markets.schema.json``) names per product (a
registry slug or ``<slug>/<grade>``) and region the market a consumer links to: the Atlas
producers of the product weighted by production volume or by sourced shares, the transport from
them to the consumer (mode and distance) and the losses on the way (boil-off, handling, pipeline
leakage). Rules in docs/markets.md.

A production mix may instead carry the region's **route shares** from an open statistic
(``statistic: {basis, year}``, ADR 0047): every route of the region is a supplier with its
``technology`` and ``share``, an Atlas process where the library has one, else a ``proxy`` (a
stand-in, marked an estimate) or a ``gap`` (exported unlinked). The shares sum to 1 over all
routes: they are never renormalised over the routes the Atlas happens to have.
:meth:`Market.coverage` is the share of production covered by Atlas processes, by proxies and by
gaps.

- :func:`load` reads and checks the files: schema, products and grades against the registry,
  one market per code, the layer's rules (a production mix states how it stands for
  consumption, a consumption mix names its trade data, a technology market its technology),
  weights of one kind per market (volumes in one unit, or shares that sum to 1), and the rules of
  route shares (each route once, every share cited or calculated with its url and access date);
- :meth:`Market.weights` and :meth:`Market.gross` are the numbers the builder writes: each
  supplier's share, and the kg taken from the suppliers per kg delivered;
- :func:`choose` picks the market an input links to by default (``prefer_atlas``): a production
  mix, never a consumption mix or a technology market (ADR 0074).

``build_lci.py`` turns each market into a Brightway activity with the code
``market:<product>:<region>`` (``market:<product>:<region>:<technology>`` for a technology
market), in the same database as the plant activities.

Every script imports it from beside itself (``scripts/`` is on ``sys.path`` when one runs).
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

import regions as rg
import registry as reg

SCHEMA = "cheme-as-code/markets/v1"
#: The shares of a market sum to 1 within this.
SHARE_TOLERANCE = 1e-6
#: The statuses a route share of a statistic may have: a share is read or derived, never assumed.
ROUTE_SHARE_STATUS = ("cited", "calculated")
#: How a route of a production mix is covered (``Market.coverage``).
COVERED_BY = ("atlas", "proxy", "gap")
#: The world regions a market may cover besides a country, GLO and RoW (ecoinvent-style codes,
#: docs/regionalisation.md section 4). Which country belongs to which is lci/regions.yaml (ADR
#: 0059): a consumer falls back from its country to these along that hierarchy (``choose``).
WORLD_REGIONS = {
    "RER": "Europe", "RNA": "North America", "RLA": "Latin America and the Caribbean", "RAS": "Asia",
    "RME": "Middle East", "RAF": "Africa", "OCE": "Oceania",
}
LAYERS = {
    "technology": "technology-specific: one technology, one region",
    "production-mix": "production mix: the region's producers weighted by production volume",
    "consumption-mix": "consumption mix: production plus imports minus exports, from trade data",
}
#: The layer of a production mix with route shares (ADR 0047), in a market activity's comment.
ROUTE_SHARES = "production mix: the region's routes weighted by their shares from an open statistic"


@dataclass
class Market:
    path: str  # from the library root
    data: dict
    chemical: str
    grade: str | None

    @property
    def product(self) -> str:
        return self.data["product"]

    @property
    def region(self) -> str:
        return self.data["region"]

    @property
    def layer(self) -> str:
        return self.data["layer"]

    @property
    def technology(self) -> str | None:
        return self.data.get("technology") if self.layer == "technology" else None

    @property
    def planned(self) -> bool:
        return bool(self.data.get("planned"))

    @property
    def code(self) -> str:
        return f"market:{self.product}:{self.region}" + (f":{self.technology}" if self.technology else "")

    @property
    def suppliers(self) -> list[dict]:
        return self.data.get("suppliers") or []

    @property
    def statistic(self) -> dict | None:
        """``{basis, year, area?, note?}`` of a production mix with route shares (ADR 0047), else None."""
        return self.data.get("statistic")

    def routes(self) -> list[dict]:
        """Each supplier of a market with route shares as ``{technology, share, covered_by, ...}``:
        ``atlas`` with its ``process``, ``proxy`` with the stand-in, ``gap`` with the reason.
        Empty for a market without a statistic."""
        if not self.statistic:
            return []
        found = []
        for supplier, weight in zip(self.suppliers, self.weights()):
            route = {"technology": supplier.get("technology"), "share": weight}
            if "process" in supplier:
                route.update(covered_by="atlas", process=supplier["process"])
            elif "proxy" in supplier:
                route.update(covered_by="proxy", proxy={k: " ".join(str(v).split()) for k, v in supplier["proxy"].items()})
            else:
                route.update(covered_by="gap", gap=" ".join(supplier["gap"].split()))
            found.append(route)
        return found

    def coverage(self, routes: list[dict] | None = None) -> dict:
        """The share of the region's production covered by Atlas processes, by proxies and by gaps
        (ADR 0047), from :meth:`routes` or the *routes* the build resolved (a proxy it cannot use
        is a gap there). A market without a statistic weights the Atlas's own producers: it states
        no share of the region's production, so the three are None."""
        statistic = self.statistic
        if not statistic:
            return {
                "statistic": None, "atlas": None, "proxy": None, "gap": None, "routes": [],
                "note": "no statistic of the region's production: the market weights the Atlas's own producers, so it covers an unknown share of the region's production",
            }
        routes = self.routes() if routes is None else routes
        totals = {kind: sum(r["share"] for r in routes if r["covered_by"] == kind) for kind in COVERED_BY}
        return {"statistic": dict(statistic), **{k: round(float(v), 12) for k, v in totals.items()}, "routes": routes}

    def weights(self) -> list[float]:
        """Each supplier's share of the market, in the order of ``suppliers``."""
        raw = [float((s.get("share") or s.get("production_volume"))["value"]) for s in self.suppliers]
        total = sum(raw)
        return [w / total for w in raw] if total > 0 else raw

    def gross(self) -> float:
        """kg taken from the suppliers per kg delivered: the losses multiply."""
        kept = math.prod(1.0 - float(loss["fraction"]) for loss in self.data.get("losses") or [])
        return 1.0 / kept

    def facts(self) -> list[dict]:
        """Every number of the market with its status and source, for datapackage.json."""
        found = []
        for number, supplier in enumerate(self.suppliers):
            who = supplier.get("process") or (f"market {supplier['market']}" if "market" in supplier else f"route {supplier.get('technology')} ({'proxy' if 'proxy' in supplier else 'gap'})")
            for what in ("production_volume", "share"):
                if what in supplier:
                    found.append({"what": f"suppliers[{number}] {who} {what}", **supplier[what]})
            for leg in supplier.get("transport") or []:
                found.append({"what": f"suppliers[{number}] {who} transport {leg['mode']}", **leg["distance"]})
        for leg in self.data.get("distribution") or []:
            found.append({"what": f"distribution {leg['mode']}", **leg["distance"]})
        for loss in self.data.get("losses") or []:
            found.append({"what": f"loss {loss['kind']}", "value": loss["fraction"], "unit": "kg/kg", "status": loss["status"], "source": loss["source"]})
        return found


def _check(market: Market, products: reg.Registry) -> list[str]:
    data, problems = market.data, []
    if market.chemical not in products.chemicals:
        problems.append(f"product {market.product}: {market.chemical!r} is not a slug of chemicals/chemicals.yaml")
    elif market.grade and (market.chemical, market.grade) not in products.grades:
        problems.append(f"product {market.product}: unknown grade (add it under grades of {market.chemical} in chemicals/chemicals.yaml)")
    suppliers = market.suppliers
    # a route without an Atlas process (gap, proxy) does not make a market: a planned one may keep its gap routes
    atlas = [s for s in suppliers if "process" in s or "market" in s]
    if market.planned and (atlas or any("proxy" in s for s in suppliers)) or not market.planned and not suppliers:
        problems.append("a market has suppliers, or is planned (with the reason) and has none")
    elif not market.planned and not atlas:
        problems.append("every route is a gap or a proxy: a market needs an Atlas supplier, else it is planned (with the reason)")
    statistic = data.get("statistic")
    uncovered = [s for s in suppliers if "gap" in s or "proxy" in s]
    if statistic and market.layer != "production-mix":
        problems.append(f"route shares from a statistic make a production mix, not a {market.layer}")
    if uncovered and not statistic:
        problems.append("a route without an Atlas process (gap, proxy) belongs in a production mix with route shares (statistic: basis, year)")
    if statistic:
        problems.extend(_route_problems(suppliers))
        if market.region in WORLD_REGIONS and not statistic.get("area"):
            problems.append(f"{market.region}: a world region's statistic states the area it covers (statistic.area); it rarely matches the countries of lci/regions.yaml")
    layer = market.layer
    if layer == "technology":
        if not data.get("technology"):
            problems.append("a technology market names its technology")
        other = sorted({s["technology"] for s in suppliers if s.get("technology") and s["technology"] != data.get("technology")})
        if other:
            problems.append(f"technology market {data.get('technology')!r} has suppliers of {', '.join(other)}")
    elif data.get("technology"):
        problems.append(f"technology is for a technology market, not a {layer}")
    if layer == "production-mix" and "consumption" not in data:
        problems.append("a production mix states how it stands for consumption (consumption: equals_production, reason)")
    if layer == "consumption-mix":
        if not data.get("trade_source"):
            problems.append("a consumption mix names its trade data (trade_source)")
        if "consumption" in data:
            problems.append("consumption is the statement of a production mix; a consumption mix has trade_source")
    if layer != "consumption-mix" and any("market" in s for s in suppliers):
        problems.append(f"imports (suppliers with market:) belong in a consumption mix, not a {layer}")
    if any(s.get("market") == market.region for s in suppliers):
        problems.append("a market cannot import from itself")
    if suppliers:
        kinds = {("share" in s, "production_volume" in s) for s in suppliers}
        if kinds == {(True, False)}:
            total = sum(float(s["share"]["value"]) for s in suppliers)
            if abs(total - 1.0) > SHARE_TOLERANCE:
                problems.append(f"the shares sum to {total:.6g}, not 1")
        elif kinds == {(False, True)}:
            if layer == "consumption-mix":
                problems.append("a consumption mix weights its suppliers by shares from its trade data, not by production volume")
            units = {s["production_volume"]["unit"] for s in suppliers}
            if len(units) > 1:
                problems.append(f"production volumes in several units: {', '.join(sorted(units))}")
            if sum(float(s["production_volume"]["value"]) for s in suppliers) <= 0:
                problems.append("the production volumes sum to 0")
        else:
            problems.append("every supplier has a share, or every supplier a production_volume, not both or neither")
        processes = [s["process"] for s in suppliers if "process" in s]
        doubled = sorted({p for p in processes if processes.count(p) > 1})
        if doubled:
            problems.append(f"suppliers appear twice: {', '.join(doubled)}")
    for leg in [*(data.get("distribution") or []), *(leg for s in suppliers for leg in s.get("transport") or [])]:
        if leg["mode"] != "pipeline" and not leg.get("use") and leg["distance"]["value"] > 0:
            problems.append(f"transport by {leg['mode']} needs a technosphere entry (use:), only a pipeline may name none")
    return problems


def _route_problems(suppliers: list[dict]) -> list[str]:
    """The rules of route shares (ADR 0047): each supplier is one route with its share, each route
    once, and every share read from a source (cited or calculated, with its url and access date)."""
    problems = []
    if any("share" not in s for s in suppliers):
        problems.append("route shares: every supplier has a share (the region's route share), not a production_volume")
    if any(not s.get("technology") for s in suppliers):
        problems.append("route shares: every supplier names its route (technology)")
    routes = [s["technology"] for s in suppliers if s.get("technology")]
    doubled = sorted({r for r in routes if routes.count(r) > 1})
    if doubled:
        problems.append(f"route shares: a route appears twice: {', '.join(doubled)} (one supplier per route; its share is not split between designs without a source)")
    for supplier in suppliers:
        share, who = supplier.get("share") or {}, supplier.get("technology") or supplier.get("process") or "?"
        if share and share.get("status") not in ROUTE_SHARE_STATUS:
            problems.append(f"route shares: the share of {who} is {share.get('status')}: a route share is cited or calculated from a source, never assumed")
        missing = [k for k in ("url", "accessed") if share and not share.get(k)]
        if missing:
            problems.append(f"route shares: the share of {who} names no {' and no '.join(missing)} of its source")
    return problems


def load(folder: Path, schema_path: Path, products: reg.Registry, root: Path | None = None, hierarchy: rg.Hierarchy | None = None) -> tuple[list[Market], list[str]]:
    """The markets of ``markets/*.yaml`` and the problems found (empty when there is no folder).
    A market's region is a country or region of *hierarchy* (default: lci/regions.yaml), or RoW."""
    if not folder.is_dir():
        return [], []
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    markets: list[Market] = []
    problems: list[str] = []
    seen: dict[str, str] = {}
    for path in sorted(folder.glob("*.yaml")):
        where = str(path.relative_to(root)) if root else path.name
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        errors = sorted(validator.iter_errors(data), key=lambda e: list(map(str, e.absolute_path)))
        if errors:
            problems.extend(f"{where}: {'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}" for e in errors)
            continue
        for number, entry in enumerate(data["markets"]):
            chemical, grade = reg.split(entry["product"])
            market = Market(where, entry, chemical, grade)
            at = f"{where} markets[{number}] {market.code}"
            if chemical != path.stem:
                problems.append(f"{at}: a market of {chemical} belongs in markets/{chemical}.yaml")
            if market.code in seen:
                problems.append(f"{at}: the same market as {seen[market.code]}")
                continue
            seen[market.code] = at
            found = _check(market, products)
            if market.region != "RoW" and not (hierarchy or rg.default()).known(market.region):
                found.append(f"region {market.region} is neither a country nor a region of lci/regions.yaml (ADR 0059)")
            problems.extend(f"{at}: {p}" for p in found)
            if not found:
                markets.append(market)
    # one market a consumer links to per product and region: a technology market is chosen explicitly
    regional = [m for m in markets if m.layer != "technology"]
    for market in markets:
        for supplier in market.suppliers:
            if "market" in supplier and not any(m.product == market.product and m.region == supplier["market"] for m in regional):
                problems.append(f"{market.path} {market.code}: imports from market {market.product}:{supplier['market']}, which is not defined")
    return markets, problems


def candidates(markets: list[Market], chemical: str, grade: str | None, exclude: str | None = None) -> list[Market]:
    """The regional markets of ``<chemical>/<grade>`` an input may link to by default, by region:
    no technology market and no consumption mix (both chosen explicitly; ADR 0074), no planned
    market, and no market whose only Atlas supplier is *exclude* (the consumer's own process; its
    gap and proxy routes do not count)."""
    return sorted(
        (
            m for m in markets
            if m.chemical == chemical and m.grade == grade and m.layer == "production-mix" and not m.planned
            and not (exclude and all(s.get("process") == exclude for s in m.suppliers if "process" in s or "market" in s))
        ),
        key=lambda m: m.region,
    )


def anywhere(found: list[Market]) -> Market | None:
    """The market any location may take when its chain finds none: the product's only market,
    unless it holds a region's route shares (ADR 0047: a region is never given another region's
    shares). A market without a statistic weights the Atlas's own producers and stands for no
    region's production."""
    return found[0] if len(found) == 1 and not found[0].statistic else None


def choose(markets: list[Market], chemical: str, grade: str | None, location: str | None, exclude: str | None = None, hierarchy: rg.Hierarchy | None = None) -> tuple[Market | None, list[Market]]:
    """The market of ``<chemical>/<grade>`` an input at *location* links to by default, and the
    other regional markets of the product (:func:`candidates`): the first market along the region
    hierarchy (ADR 0059, ``regions.resolve``: the location, its regions, GLO, then RER), else the
    product's only market (:func:`anywhere`). None when there is none, or when only markets of
    regions off the chain exist (the caller reports it)."""
    found = candidates(markets, chemical, grade, exclude)
    by_region = {m.region: m for m in found}
    other = anywhere(found)
    region, _ = rg.resolve(by_region, location, hierarchy or rg.default(), other.region if other else None)
    if region is None:
        return None, found
    chosen = by_region[region]
    return chosen, [m for m in found if m is not chosen]
