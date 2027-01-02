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
| grid electricity | coal-heavy versus hydro-heavy grids | **follows the site**: `install(location=...)`; in the open variant, the open grid mix of the site's country (78 countries, 27 US eGRID subregions, EU, `GLO`; [Background](background.md), 3.3); a country without one takes its region's, up the hierarchy (section 4) | |
| natural gas supply | upstream methane emissions per supplying region | **follows the site** (background); in the open variant, the open gas supply of the site's country (30 countries, 27 US regions, EU, `GLO`; [Background](background.md), 3.4); fallback up the hierarchy | |
| steam and heat | coal-fired versus gas-fired industrial steam | open variant: **follows the site** (per-country fuel mix, 49 locations, `GLO`, ADR 0058); default build: fixed to `RER` | default build per country (not planned, section 3) |
| route mix of a product | coal-based versus gas-based methanol | **production mixes with route shares** from open statistics, per region (section 5, ADR 0047); the suppliers are the Atlas designs as built | more products and regions (#1751) |
| origin of the inputs | imports of a feedstock from other regions | production taken as consumption; consumption mixes for five products in five EU countries each are recorded, not built | their use as default markets, section 6 (#1753) |
| regional supply chains | a plant in one country buying that country's intermediates | **follows the install location**: `install(location=...)` links every Atlas input to the market of that location along the region hierarchy, down the chain, and reports each fallback (sections 4 and 7, ADR 0059) | more regional markets (#1751) |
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

What follows the site today: grid electricity (low, medium and high voltage) and natural gas at high
pressure, each falling back up the region hierarchy where the background has no activity of the
site's country (section 4), and every input that another Atlas process makes: with a location,
`install` links it to the market of that location along the hierarchy (section 7). What does
not: steam and heat (`heat-from-steam` and the furnace heat entry have fixed locations) and
transport. Without a location the Atlas inputs keep the markets the build chose for each
dataset's own location.

In the open variant, pass `location="US-ERCT"` for the ERCOT grid or replace ERCT with
another [EPA eGRID](https://www.epa.gov/egrid/download-data) subregion acronym. For example,
the Freeport, Texas deployment of `epichlorohydrin-1` can use US-ERCT (ASSUMED grid
supply based on eGRID2023 rev2, PLNT23, Freeport Energy Center, ORISPL 56152).
The installer uses US for site inputs with a US version and no subregional version.
Passing `location="US"` selects the national grid. There is no lookup by town.

The subregional grids use 2023 output rates, national gross loss and explicit fossil fuel
suppliers. The national grid uses Ember generation and life cycle proxies. A comparison
therefore includes differences in year and modelling as well as geography.
In the open cut-off build for #3163, relinking site inputs throughout the chain while
holding Atlas market links fixed gave 3.758 kg CO₂e per kg epichlorohydrin for US-ERCT
and 3.695 for US (GWP100, screening). Both used the national gas supply; US-ERCT now has its own.

**Natural gas in US regions** (#3164, [ADR 0086](adr/0086-us-regional-gas-and-site-inputs-at-a-version-s-own-location.md)).
`lci/open/natural-gas-us.yaml` has gas for 22 eGRID subregions, at the same location codes as the
grids, so `location="US-ERCT"` takes both and the US-ERCT grid burns US-ERCT gas, as built too. It
also has EIA's five storage regions of the lower 48 states: `US-EIA-EAST`, `US-EIA-MIDWEST`,
`US-EIA-SOUTHCENTRAL`, `US-EIA-MOUNTAIN` and `US-EIA-PACIFIC` (their electricity is the US grid).

eGRID subregions follow the power system and cross state lines; gas statistics are per state, and no
set of gas regions fits them. The mapping is therefore computed, not drawn: gas is traced state by
state, and a subregion takes the mean of its states weighted by the gas-fired generation of its
plants in each (eGRID2023, PLNT23). US-SPNO, for example, is 57 % Missouri, 42 % Kansas and 2 %
Oklahoma. A subregion that holds part of a state (US-SPSO and the Texas Panhandle) gets that state's
average gas. Alaska (US-AKGD, US-AKMS) and Puerto Rico (US-PRMS) have no version and take US: EIA
does not separate the fuel used on the North Slope, and its state movements leave Puerto Rico out
(OPEN). The two Hawaiian grids burn no gas.

The results range from 0.19 (US-RFCE, mostly Pennsylvania gas) to 0.41 kg CO₂e per m³ (US-SPNO), with
a mean of 0.28 for the lower 48 states, against 0.37 for the US version. That last difference comes
from the sources (EPA inventory and EIA here, Climate TRACE there; 4.5 against 7.5 g methane per m³),
so compare US regions with each other, not with US.

A regional result today is therefore "this design, at a plant in country X, with country X's
grid and gas, the markets of X (or of its regions) for its Atlas inputs, every plant of the
chain at X's site, and European steam". The install report states the location used and every
fallback; sections 3 and 8 remove the remaining fixed parts.

## 3. Steam and heat follow the site

*Open variant built (#1750, [ADR 0058](adr/0058-steam-and-heat-follow-the-site-in-the-open-profile.md)); the method below is the plan it implements in simplified form: the shares are those of industrial heat, `market:steam/<grade>:<region>` is the open activity `heat-from-steam` per location, CHP is left out, the default (licensed) build keeps `RER`.*

**What is built.** `lci/open/steam.yaml` (generated by `scripts/open_steam.py`) holds `heat-from-steam` per MJ for 49 locations: the 27 EU members and the EU (Eurostat `nrg_bal_c` 2024, chemical and petrochemical industry, industry where the chemical sector burns under 1000 TJ), the US (EIA MECS 2018, chemicals), CA, MX, BR, RU, JP, KR, CN, IN (EIA International Energy Outlook 2023, industrial sector, 2022), GB and CH (the IEO Western Europe table), AU (Australia and New Zealand), AE, SA, QA, IR (Middle East), ID, MY, SG, TH (Other Asia-Pacific) and `GLO` (the world industrial mix, the fallback; so `TR`, `TW` and every other country fall back to it, named in the install report). Each market weights the library's natural-gas boiler (`utility-steam-ng-boiler`) and the open coal, fuel oil and wood-chip boilers of `steam-boilers.yaml` by the fuel energy of the statistic times the boiler efficiency (EU 2015/2402). The IEO figures include feedstock liquids and the coal of coke and steel, so the oil and coal shares of the IEO countries are upper bounds. Gas CHP is not in the markets (multi-output, no open statistic of its heat share); a gas turbine CHP plant exists as a library utility (`utility-chp-gas`, steam and electricity allocated by exergy) that a study can pin, but no market uses it. Fuel supply chains are the existing open entries, so the gas boiler follows the country's gas and its electricity the country's grid.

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

*Today (#1752, [ADR 0059](adr/0059-regional-supply-chains-through-one-region-hierarchy.md)).*
Every regional link resolves through one hierarchy, `lci/regions.yaml`:

    country (ISO 3166-1 alpha-2)  ->  region (-> its parent region)  ->  GLO

| region | name | basis (UN M49, open) | parent |
|---|---|---|---|
| `RER` | Europe | M49 150 Europe, without the EU member states | `GLO` |
| `EU` | European Union | the 27 member states (EU's list; Cyprus included, though M49 places it in Western Asia) | `RER` |
| `RAS` | Asia | M49 142 Asia, without Western Asia and Iran; Taiwan (not in M49) | `GLO` |
| `RME` | Middle East | M49 145 Western Asia, and Iran (M49 Southern Asia; the maintainer's departure); Egypt stays in `RAF` | `RAS` |
| `RAF` | Africa | M49 002 Africa | `GLO` |
| `RNA` | North America | M49 021 Northern America | `GLO` |
| `RLA` | Latin America and the Caribbean | M49 419 | `GLO` |
| `OCE` | Oceania | M49 009 Oceania | `GLO` |

So `FR -> EU -> RER -> GLO`, `SA -> RME -> RAS -> GLO`, `CN -> RAS -> GLO`; a subdivision takes
its country (`CA-BC -> CA -> RNA -> GLO`), and an unknown code goes to `GLO`. The file is read by
`scripts/regions.py`, which checks that a country is in one region only and that every chain ends
at `GLO`; the build writes the tree into the workbook (`atlas regions`) for the installer. A
market's region must be a country or region of the file, or `RoW`. A market statistic of a world
region still states the countries it covers in `statistic.area`
([ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md)): a statistic's grouping
rarely matches the file's.

**Fallback rule.** A link asks for the most specific region (the site's country). If no target
exists there, it tries the parent regions, then `GLO`:

- an Atlas input's market: the chain, then `RER` (the last fallback, outside the hierarchy, kept
  from before #1752), then the product's only market when it weights the Atlas's own producers,
  else the plant gate;
- an open background activity that follows the site (grid electricity, natural gas): its version
  at the first region of the chain that has one, else its stated `fallback`;
- a background activity that follows the site: the first region up the chain at which the
  background has the activity; with none the exchange is reported unlinked, as before;
- the site steam market (section 3) is to use the same rule.

Every fallback is written into the install report and `datapackage.json` (region requested,
region used, reason); a link never falls back silently. `RoW` is used only where a background
names it, never as a target of the Atlas's own markets.

## 5. Production mixes per region

*Today (#1751, [ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md)): the format,
the build and the coverage report; statistics for chlorine, crude steel, ammonia, hydrogen,
methanol, ethanol, primary aluminium, polyvinyl chloride, propylene, sulfuric acid, soda ash,
titanium dioxide, cement clinker, wood pulp, ethylene, and p-xylene and acetic acid for China
([Markets](markets.md), the first markets). Planned: the remaining core products and regions, and suppliers in the region's variant (#1754).* A production mix is the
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
shares; it is never given another region's. A consumer in a region without one falls back up the
hierarchy (its regions, `GLO`, then `RER`, else the only market unless it holds another country's
route shares; section 4), and the report records each fallback.

## 6. Consumption mixes

*Today (#1753): ammonia, polyvinyl chloride, aluminium, methanol and soda ash in five EU countries
each, from Eurostat data for 2024, recorded in `markets/consumption/` and not built yet
([Markets](markets.md), Consumption mixes). Planned: their use as default markets, and countries
outside the EU, once a trade source allows it.* A consumption mix is the `consumption-mix` layer of
[Markets](markets.md): what a region uses, from its own production and from imports.

**Method.** For product *p* in region *r*, the supply shares are

    domestic share  = (P(r) - X(r)) / (P(r) - X(r) + M(r))
    import share i  = M(i -> r)     / (P(r) - X(r) + M(r))

with *P* production, *X* exports, *M* imports and `M(i -> r)` the imports from region *i*. Each
import share links to the market of the exporting region (its production mix), with a transport
leg by mode and distance. The domestic share links to the region's Atlas plants. Where *X* exceeds *P*,
the domestic share is 0 and the excess is a re-export of imports.

- **Trade data**: Eurostat Comext for EU countries. UN Comtrade forbids republication without
  permission and is not used; the CEPII BACI reconciliation of it is open. [Markets](markets.md),
  Trade sources, records the check.
- **Product codes.** Trade statistics use HS codes; the registry records HS and CPC codes per
  product. Where one HS code covers several registry grades (for example oxygen and nitrogen
  without telling liquid from gas), the market says how the code is split or that it is not
  used.
- **When a consumption mix becomes the default.** A region has one market that consumers link
  to ([Markets](markets.md), Layers). A consumption mix becomes it only when its trade data meet a
  minimum quality: [Markets](markets.md), When a consumption mix is the default, proposes one, not
  yet decided. Until then the mixes are not built, and the production mix states
  `consumption: {equals_production, reason}`.

## 7. Regional supply chains

*Today (#1752, [ADR 0059](adr/0059-regional-supply-chains-through-one-region-hierarchy.md)).*
`install(location="CN")` installs the whole database for one region:

- every site input takes CN (grid electricity, natural gas; section 2);
- every Atlas input takes the market of CN, else of the first region up the hierarchy that has
  one (section 4), else the plant gate. The build names, per input, the regional markets of its
  product (`atlas markets`); the installer picks among them;
- every plant in the database is installed with CN's site inputs, so a market's suppliers, their
  Atlas inputs and those inputs' markets are CN's too: the chain stays in the region all the way
  down. With one generic plant per product, "the regional market" of a single-route product is
  that plant with the region's grid and gas; a production mix adds the region's route shares
  (section 5). A fallback therefore changes the route mix and the delivery of one input, never the
  site inputs of the plants behind it;
- an input pinned to a plant (`link.dataset`) yields to the market of its product on CN's
  chain where one exists ("pin yielded to market" in the report); only a pin whose override
  states a technical reason, `regional: {fixed: "<reason>"}` (a grade the market does not
  deliver, an integrated site's own stream, a route that defines the product), keeps its plant
  in every region. Without a location every pin stays;
- a plant's exported electricity or steam (iron-steel-1's power, ammonia-1's export steam) is
  never the automatic supplier of a grid or site energy input; only a pin links it;
- without a location, the build's links stay: each dataset's Atlas inputs take the markets of its
  own location.

The reports:

- per link, the region requested and the region used, and each fallback with its reason:
  `datapackage.json` `atlas_links[].region` (each consumer at its own location, as built), the
  install report's `atlas_links` (`requested`, `used`, `fallback`) and its summary;
- per dataset, the chain-level check: `report.regional("<code>")` counts the Atlas inputs down
  its chain that took the market of the region (`regional`), fell back (`fallback`) or are plants
  (`plant`), with their shares, every fallback and every bypassed market; `datapackage.json`
  `regions.links` gives the build's totals;
- every refusal of the compatibility check of [Markets](markets.md) (grade, unit, carrier,
  system model, allocation, boundary), as before.

**What the data allows today** (2026-12-31, open build). Installed for CN, 16 of PTA's 65 Atlas inputs
down its chain take a market of CN (p-xylene, acetic acid, methanol, chlorine, ethylene, soda ash and
sulfuric acid, through pins that yield), 7 fall back to `GLO` (demineralised water, hydrogen and
ammonia; the CN markets of the last two are planned) and 42 are plants.
The regional markets the chains still need are listed in ADR 0059 (Consequences): mostly
production mixes of their own intermediates (#1751).

**Double counting** is avoided by the rules of [Markets](markets.md) (one market per product and
region; a process enters a chain once).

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
| region hierarchy and regional supply chains | #1752 | P2 | #1751; hierarchy, relocation and reports done (ADR 0059), regional markets per #1751 |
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
