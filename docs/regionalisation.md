# Regionalisation

> **Status: plan, partly built.** This page describes how the Atlas LCI database is to represent
> where a product is made. It was written on 2026-12-12 for the issues #1750 to #1754 (children of
> #49). Sections marked *today* describe the build on `main`; sections marked *planned* describe
> the method the issues are to implement. A planned rule becomes binding only with its
> implementation and, where it changes the LCI pipeline, an ADR.

The same chemical made in two countries can have very different footprints. A plant's own
process (its foreground) usually differs less between countries than what it takes in: the
electricity grid, the fuel that raises its steam, the route by which its feedstocks are made,
and where those feedstocks come from. Regionalisation is the set of rules that make those inputs
follow the region, while the foreground of a process stays one design.

## 1. What changes between regions

| driver | example | today | planned |
|---|---|---|---|
| grid electricity | coal-heavy versus hydro-heavy grids | **follows the site**: `install(location=...)`; in the open variant, the open grid mix of the site's country (30 countries, EU, `GLO`; [Background](background.md), 3.3) | fallback by region instead of `GLO` (#1752) |
| natural gas supply | upstream methane emissions per supplying region | **follows the site** (background); in the open variant, the open gas supply of the site's country (30 countries, EU, `GLO`; [Background](background.md), 3.4) | fallback by region instead of `GLO` (#1752) |
| steam and heat | coal-fired versus gas-fired industrial steam | **does not follow the site**: fixed to `RER` (default build) or to utility-steam-ng-boiler (open variant) | site steam market, section 3 (#1750) |
| route mix of a product | coal-based versus gas-based methanol | **production mixes with route shares** from open statistics, per region (section 5, ADR 0047); the suppliers are the Atlas designs as built | more products and regions (#1751) |
| origin of the inputs | imports of a feedstock from other regions | production taken as consumption | consumption mixes, section 6 (#1753) |
| regional supply chains | a plant in one country buying that country's intermediates | markets of a few countries, `RER` and `GLO`, chosen for the consumer dataset's location at build time | region hierarchy and regional markets, sections 4 and 7 (#1752) |
| plant performance | older or smaller plants, other efficiencies | one design case per process | design cases and deployments (outside this page) |

The first two rows cost the library almost nothing: they are links to datasets of the site's
country. The next rows need data the library has to collect itself, and that is where most of
the effort of regionalisation lies.

## 2. The site location at install

*Today.* Background entries of `lci/mappings.yaml` written with `location: site` take the
country given to `install(location=...)`. Without a location, `default_site_location` (`DE`) is
used and the install report says so. The background must hold an activity of that name for that
country; otherwise the exchange does not link and `install()` refuses to write the database
(nothing is dropped silently, [LCI export](lci.md)).

What follows the site today: grid electricity (medium and high voltage) and natural gas at high
pressure. What does not: steam and heat (`heat-from-steam` and the furnace heat entry have fixed
locations), transport, and every input that another Atlas process makes (those link to Atlas
markets chosen at build time for the consumer dataset's own location, else `GLO`, else `RER`, not for the install location).

A regional result today is therefore "this design, at a plant in country X, with country X's
grid and gas, and European steam and supply chains". The install report states the location
used; this page's sections 3 to 7 remove the remaining fixed parts.

## 3. Steam and heat follow the site

*Planned (#1750).*

Steam is counted in the library by mass at a pressure level (registry grades such as
`steam/mp-11bara`) or as heat delivered in kWh. Today both units reach the background through
unit proxies (`steam-mp`, `steam-heat-kwh`) that link to one background activity for European
chemical-industry steam.

**Method.** Each region gets a site steam market `market:steam/<grade>:<region>`, built from the
library's boiler utilities:

    steam(r) = sum over boiler types b of  w(b, r) * boiler_b(grade)

where `w(b, r)` is the share of steam raised by boiler type *b* (natural gas, coal, fuel oil,
biomass, electric, gas-fired combined heat and power) in region *r*, and `boiler_b` the library's
utility dataset of that boiler type for the steam grade, with its fuel, feedwater, blowdown,
boiler chemicals and combustion emissions. The boilers' fuels link to the fuel supplies of
[Background](background.md), 3.4.

- **Shares** are the fuel shares of heat raised in the chemical sector, or in industry where
  the chemical sector is not reported separately, from open energy statistics: Eurostat energy
  balances for EU countries, the UN Energy Statistics Database, the US EIA Manufacturing Energy
  Consumption Survey, and national statistics where open. Each share carries its source and
  year. IEA world energy balances are licensed and not used.
- **Combined heat and power** is multi-output: heat and electricity are co-products, allocated
  by energy or exergy as [System model](system-model.md), section 2, sets out for exported
  utilities, and never credited in the cut-off build; the method is recorded per dataset.
- **A plant that raises its own steam** in its design (a waste-heat boiler, a fired heater)
  keeps that steam in its foreground; only purchased steam links to the site steam market.
- **Fallback.** A region without shares uses its parent region (section 4), then `GLO`; the
  install report names the market used and why.

**Effect.** For steam-intensive products (distillation-heavy organics, evaporative inorganics),
steam can matter as much as electricity, so this step is expected to change regional results
more than any other single step. Benchmarks of steam-heavy datasets are re-run and the changes
recorded with the implementation.

## 4. Region hierarchy

*Planned (#1752).* Every regional link resolves through one hierarchy:

    country (ISO 3166-1 alpha-2)  ->  world region  ->  GLO

The world regions follow common LCI practice (for example `RER` for Europe, `RNA` for North
America, `RAS` for Asia, `RLA` for Latin America, `RAF` for Africa, `RME` for the Middle East);
the exact list, and which country belongs where, is a data file of the library with its source.
Today the markets schema allows ISO 3166-1 alpha-2 codes, `GLO`, `RoW` and the world regions
`RER`, `RNA`, `RLA`, `RAS`, `RME`, `RAF` and `OCE` (Oceania), so that a statistic of a world
region can be filed ([ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md)); each
such market states its countries in `statistic.area`. The country membership and the fallback
from a country to its world region come with #1752; until then a world-region market is chosen
only by a consumer located in that code, and a country falls back to `GLO`, then `RER`, as before.

**Fallback rule.** A link asks for the most specific region (the site's country). If no target
exists there, it tries the parent region, then `GLO`. Every fallback is written into the install
report and `datapackage.json` (region requested, region used, reason); a link never falls back
silently. `RoW` is used only where a background names it, never as a target of the Atlas's own
markets.

## 5. Production mixes per region

*Today (#1751, [ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md)): the format,
the build and the coverage report; statistics for chlorine, crude steel, ammonia, hydrogen,
methanol, ethanol, primary aluminium, polyvinyl chloride, propylene, sulfuric acid, soda ash,
titanium dioxide, cement clinker, wood pulp and ethylene ([Markets](markets.md), the first markets). Planned: the remaining core products and regions, and suppliers in the region's variant (#1754).* A production mix is the
`production-mix` layer of [Markets](markets.md): the producers of one product grade in one
region, weighted by production. Regionalised, it answers "which routes make this product in this
region, and in what proportion".

**Method.**

1. **Products.** The core products first: the highest-ranked entries of
   [Coverage](coverage.md) with Tier 2 processes, about 50, each in the regions that hold most of
   its production (typically 10 to 15).
2. **Routes.** For each product and region, the routes in operation and their shares. A share is
   computed from capacity (as a proxy for production, stated as such) or taken from a production
   statistic by route where one is published.
3. **Suppliers.** Each route links to an Atlas process of that route; the region's variant (site
   location set to the region) follows with the regional export (#1754), and until then the
   supplier is the design as built. A route without an Atlas process is named in the market,
   with its share, and linked to a proxy or left as a stated gap; **shares are never renormalised
   over the routes the Atlas happens to have**. `datapackage.json` reports, per market, the share
   of production covered by Atlas processes, by proxies and by gaps (`markets[].coverage`).
4. **Sources.** Company reports and permits, the EU industrial emissions registers and EU ETS
   installation data, US EPA Greenhouse Gas Reporting Program facility data, USGS minerals
   statistics for inorganic products, national statistics. No licensed capacity or plant
   databases.

**Deployments and census.** [Deployments](deployments.md) records real plants as **a sample, not
a census**: a missing plant is not evidence that it does not exist (ADR 0045). A production mix
needs shares, which a sample cannot give. [ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md)
decides that the shares come directly from published statistics by route, recorded on the market
(`statistic: {basis, year}`, each share with its source, locator and access date). A capacity
census from an open register that lists every plant stays an optional upgrade for single
products and regions, with completeness rules set in its own ADR; deployment files are never
summed into shares.

**Regions without data.** A region gets a production mix only where a statistic gives its route
shares; it is never given another region's. A consumer in a region without one falls back as
today (`GLO`, else `RER`, else the only market unless it holds another country's route shares;
section 4 and #1752 add the parent region and record each fallback).

## 6. Consumption mixes

*Planned (#1753).* A consumption mix is the `consumption-mix` layer of [Markets](markets.md):
what a region uses, from its own production and from imports.

**Method.** For product *p* in region *r*, the supply shares are

    domestic share  = (P(r) - X(r)) / (P(r) - X(r) + M(r))
    import share i  = M(i -> r)     / (P(r) - X(r) + M(r))

with *P* production, *X* exports, *M* imports and `M(i -> r)` the imports from region *i*. Each
import share links to the market of the exporting region (its production mix), with a transport
leg by mode and distance. A domestic share links to the region's own production mix.

- **Trade data**: Eurostat Comext for EU countries, UN Comtrade (or the CEPII BACI reconciliation
  of it) elsewhere. As [Markets](markets.md) says, trade data is packaged only if its licence
  allows redistribution under CC BY 4.0; the terms are checked and recorded first.
- **Product codes.** Trade statistics use HS codes; the registry records HS and CPC codes per
  product. Where one HS code covers several registry grades (for example oxygen and nitrogen
  without telling liquid from gas), the market says how the code is split or that it is not
  used.
- **When a consumption mix becomes the default.** A region has one market that consumers link
  to ([Markets](markets.md), Layers). A consumption mix replaces the production mix as the
  default only when its trade data meet a minimum quality set with the implementation; until
  then the production mix states `consumption: {equals_production, reason}`.

## 7. Regional supply chains

*Planned (#1752).* With production mixes and markets per region, a chain can stay in its region:
a plant installed for country X links its Atlas inputs to the markets of X (or of X's parent
region, section 4), and those markets' suppliers are plants installed for their own regions. The
build resolves the chain to its end and reports:

- per link, the region requested and the region used;
- per dataset, the share of its Atlas inputs that are regional, and the share that fell back;
- every refusal of the compatibility check of [Markets](markets.md) (grade, unit, carrier,
  system model, allocation, boundary), as today.

**Double counting** is avoided by the rules of [Markets](markets.md) (one market per product and
region; a process enters a chain once). An integrated site keeps its own pinned links first.

## 8. A regional export

*Planned (#1754), last in the sequence.* Brightway users regionalise at install time. Tools without
an install step (openLCA, SimaPro) import the database as built. A regional build serves them:

- **What it contains**: for each region in a configured list (about 20 to 30 producing regions),
  a copy of each dataset with its site inputs set to the region, its steam from the region's
  steam market, and its Atlas inputs linked to the region's markets, with every fallback
  recorded per activity.
- **Codes**: a regional copy has its own code, for example `<code>@<region>`, so that it never
  replaces the default activity.
- **What it is not**: a regional copy is the same foreground relocated, not an independent
  dataset. `datapackage.json` says so per activity, and dataset counts in documentation or
  release notes count designs and regions separately.
- **Not the default build**: the default download stays one database with install-time
  regionalisation; the regional build is an option of `build_lci.py`.
- **No impact values**, as for every build ([ADR 0015](adr/0015-datapackage-documents-every-activity.md)).

It is built only once sections 3 to 7 exist: before that, a regional copy would differ from the
default only in its grid and gas, which `install(location=...)` already provides.

## 9. Sequence

| step | issue | priority | depends on |
|---|---|---|---|
| steam and heat follow the site | #1750 | P1 | boiler utilities (#45) |
| production mixes for the core products | #1751 | P2 | ADR 0047 (statistics, not a census): format and build done, data per product |
| region hierarchy and regional supply chains | #1752 | P2 | #1751 |
| consumption mixes from trade data | #1753 | P3 | trade data terms, #1751 |
| regional export | #1754 | P3 | #1750, #1751, #1752 |

The open background profile ([Background](background.md)) is built (ADR 0052): its grid mixes
(#1758) and gas supplies (#1759) per country are the open counterparts of the first two rows of
section 1. The steam market of section 3 is to serve both profiles, and is now the largest part
of regionalisation still missing.

## References

- Weidema, B. P., et al. (2013). *Overview and methodology. Data quality guideline for the
  ecoinvent database version 3*. ecoinvent report 1 (v3) (market activities, geographies and
  their hierarchy).
- Carbon Minds GmbH, *cm.chemicals database methodology*, version 2.03, 2026 (layered model with
  plant, integrated site and national production and consumption mixes; cited for its approach
  only, no content reproduced).
- Eurostat, energy balances (`nrg_bal_c`) and Comext international trade statistics.
- United Nations, Energy Statistics Database; UN Comtrade.
- US Energy Information Administration, Manufacturing Energy Consumption Survey (MECS).
