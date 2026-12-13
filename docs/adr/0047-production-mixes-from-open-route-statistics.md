# 0047. Take a production mix's route shares from an open statistic; name every route, cover the missing ones by proxy or gap

- **Status:** Proposed, 2026-12-12
- **Amended 2026-12-12** (the follow-up of #1751): the world-region codes and the rule for
  statistics of other areas (decision 5), and a market of a substance takes a supplier's single
  grade (decision 7).
- **Deciders:** the maintainer (asked for reasonable decisions on #1751); drafted by an agent
- **Scope:** the markets schema (`schemas/markets.schema.json`), `scripts/markets.py`, the LCI
  pipeline (`scripts/build_lci.py`, `scripts/lci_activities.py`), `datapackage.json`,
  `index.json` and the change report; with the amendment the registry
  (`chemicals/chemicals.yaml`: `wood-pulp` and its grade `bleached-kraft`)

## Context

A production mix (`layer: production-mix`, [Markets](../markets.md)) is meant to stand for what a
region makes: "methanol, CN" should be China's route mix, largely coal-based, not one plant
design. Until now every market weighted the Atlas's own producers, mostly one plant, by that
plant's production volume. [Regionalisation](../regionalisation.md), section 5, set out the method
for #1751 and left one question to an ADR: where the shares of the routes come from.

Two ways were weighed.

**(a) A capacity census.** Record every plant of a product in a region, with its route and
capacity, and compute the shares: as a new record kind, or as a `coverage: census` flag on the
deployment files of [ADR 0045](0045-deployment-records.md) with completeness rules of its own.
It is traceable plant by plant and reuses the deployment records' sources. But deployment records
are deliberately a sample, not a census: a missing plant is not evidence that it does not exist.
Making them complete for about 50 products in 10 to 15 regions each, from open sources only,
means several thousand plants, each found, sourced and kept current. The open registers that list
every plant (EU ETS installations, the EU Industrial Emissions Portal, US EPA GHGRP) cover only
some regions and products, and name an installation, often not its route or its capacity. Most of
the regions that matter (China, India, the Middle East, Russia) have no such register. A census
would stay incomplete where it matters most, and an incomplete census gives wrong shares without
saying so.

**(b) Shares taken directly from an open statistic.** Associations, statistical offices and
public agencies publish capacity or production by route for many products and regions (Euro Chlor
by electrolysis process, USGS Minerals Yearbooks for inorganics, national statistics, published
papers and agency reports). One sourced number per route and region is maintainable, and the
source carries its own completeness claim. The cost: the shares can be checked only against the
source, not plant by plant, and statistics differ in year, area and in what they count (capacity
or output).

Further questions had to be settled with it: how a route without a library process is counted,
which regions, how a share records its source and year, which sources are allowed, and how a
consumer learns what part of a market is real Atlas data.

## Decision

1. **Route shares come from an open statistic, on the market itself (option b, the default).**
   A production mix with `statistic: {basis, year}` weights the region's **routes**, not the
   Atlas's plants. `basis` is `production` or `capacity` (installed capacity taken for production,
   stated as such); `year` is the year the shares hold for (a capacity at 1 January counts for
   that year), one per market; `area` states the area the statistic covers when it is not exactly
   the region (an association's member countries for `RER`, for example).
2. **Every supplier is one route** with its `technology` (a route slug such as `membrane-cell`
   or `coal-gasification`) and its `share`; a route appears once. The shares sum to 1 over **all**
   routes (`markets.load` refuses anything else), so they are never renormalised over the routes
   the Atlas happens to have. Where the library has several designs of one route, the market names
   one; a share is not split between designs without a source.
3. **A route without an Atlas process** stays in the market with its share, as one of:
   - `proxy: {process | use, reason}`: linked to a stand-in, either another Atlas process of the
     same product (another route) or an entry of `lci/mappings.yaml` `technosphere` in the
     market's unit (a background activity, or an estimate proxy of [ADR 0039](0039-estimate-proxies-may-name-library-products.md)
     that stands for the same chemical). The exchange is linked and marked `atlas estimate`.
   - `gap: <reason>`: exported as an unlinked exchange (`atlas gap`, the exchange name says
     "<product>, <route> route (no Atlas process)"), as the build exports a dataset's mapping gaps
     ([ADR 0026](0026-public-processes-may-be-preliminary.md)). The market is then `atlas
     preliminary` and counts the routes in `atlas gaps`; `install()` refuses an unlinked exchange
     until it is covered, as for a process gap. (Amended by [ADR 0059](0059-regional-supply-chains-through-one-region-hierarchy.md),
     decision 10: `install()` links such a route to the build's background stand-in, else leaves
     it out of the market as a reported cut-off, still not renormalised.)

   A proxy the build cannot use (its process is left out of a public build, or the estimate proxy
   is refused or unavailable) makes the route a gap, never a partial stand-in. A market needs at
   least one Atlas supplier; a region whose routes are all gaps is recorded `planned`, keeping its
   sourced shares.
4. **Sources.** Every route share is `cited` (the source states it) or `calculated` (derived from
   the source's numbers, and `source` says how); never `assumed`. It carries `source` (who, what,
   in words), `url`, `locator` (table, page, row) and `accessed` (the date read). Open sources only:
   association and company publications, public registers and permits (EU ETS, the EU Industrial
   Emissions Portal, US EPA GHGRP), USGS and other agencies' statistics, national statistics,
   papers. No licensed capacity or plant database (IHS/S&P, ICIS, Nexant, GlobalData and the like),
   no ecoinvent or other licensed LCI data, also not for checking. Only the per-route figures are
   taken, in our own form; a source's table is never copied ([ADR 0024](0024-agpl-for-code-skills-and-scripts.md),
   the library `CLAUDE.md`).
5. **Regions** are the markets schema's: ISO 3166-1 alpha-2 for a country, `GLO`, and the world
   regions `RER` (Europe), `RNA` (North America), `RLA` (Latin America and the Caribbean), `RAS`
   (Asia), `RME` (Middle East), `RAF` (Africa) and `OCE` (Oceania), the ecoinvent-style codes of
   [Regionalisation](../regionalisation.md), section 4; `RoW` is not a target of the Atlas's own
   markets. The world regions have no country list yet (#1752), so a market of one states the
   countries its statistic covers in `statistic.area` (`markets.load` refuses it otherwise), and a
   statistic of another grouping is filed under the nearest code with its area: IAI's Gulf
   Cooperation Council under `RME`, its Asia without China under `RAS`, its South America under
   `RLA`. A grouping that no code fits (IAI's Russia and Eastern Europe) is not encoded. Only this
   vocabulary is implemented, not the hierarchy: a world-region market is chosen only by a consumer
   located in that very code, never by a country of it. A consumer without a market of its region
   links, as `markets.choose` does today, to `GLO`, else `RER`, else the only market, except that
   the only market is not taken when it holds one country's route shares (the consumer then keeps
   its plant-gate link, a build warning); the country, world-region, `GLO` hierarchy with the
   fallback recorded per link follows with #1752. A region without a statistic gets no regional
   market: it falls back, and is never given another country's shares.
6. **Coverage is reported per market.** `datapackage.json` `markets[].coverage` gives the
   statistic and the share of the region's production covered by Atlas processes (`atlas`), by
   proxies (`proxy`) and by gaps (`gap`), with each route and what covers it (`routes`). A market
   without a statistic reports `null` for the three, since it states no share of the region's
   production. `index.json` lists the three numbers per market, the activity's page
   (`activities[]`) carries `coverage`, `gaps` and `estimates`, the market comment and a caveat
   state them, `build_lci.py` prints a summary line, and the change report (`changes.json`
   `markets`, `CHANGES.md`) lists each market whose status or coverage changed.
7. **A market of a substance takes a supplier's single grade of it.** A production mix is of the
   substance when its routes make different grades: wood pulp's routes make bleached kraft,
   unbleached kraft, sulphite, mechanical and dissolving pulp, which FAOSTAT counts as wood pulp
   together. A market without a grade therefore takes a supplier's product of a grade of the
   substance when that supplier makes the substance under no other grade
   (`build_lci._market_producers`); a market of a grade still takes only that grade, and a
   supplier of several grades is refused as before. kraft-pulp-1's product moved from the
   substance `bleached-kraft-pulp` to the grade `wood-pulp/bleached-kraft` of the new substance
   `wood-pulp` ([Registry](../registry.md)); no consumer named it, and its activity code is
   unchanged.
8. **The census (option a) stays an upgrade**, not built now. Where an open register lists every
   plant of a product in a region, a census may replace the statistic for that market. It then
   needs its own ADR with at least these rules: the register and its completeness claim are named
   per product and region; every plant of the register is recorded, including idle ones with their
   status; the capacity basis and date are one per census; plants whose route the register does
   not state are counted as an "unknown route" gap, not dropped; and the census is re-checked
   against the register's next release. Until then deployment files stay a sample (ADR 0045) and
   are never summed into shares.

## Consequences

- A production mix now says how much of the region's production the Atlas actually models.
  "Chlorine, DE" (the first statistic, `markets/chlorine.yaml`) is 68 % membrane cells
  (chlor-alkali-1) and 32 % diaphragm and other processes, which stay visible gaps instead of
  silently becoming membrane chlorine.
- A gap counts no burden, so a market with gaps understates its impacts by an unknown amount. It
  is marked preliminary, listed in the caveats, and `install()` refuses it as it refuses process
  gaps. A proxy route is an estimate of a different technology: honest about its share, not about
  its burden.
- A supplier is the Atlas design as built, not a plant of the region: its background follows
  `install(location=...)` for the whole database, and the regional copies of a dataset come with
  #1754. A country's mix therefore differs from another's only in its route shares for now.
- Statistics are of different years, areas and bases. One market holds one statistic; mixing
  sources inside a market is possible (each share has its own source) but must keep one year, and
  the reviewer checks that the parts add up. Capacity shares overstate routes that run below
  average utilisation.
- Shares cannot be checked automatically against their source; review reads the cited page, as
  for deployment records. URLs rot; `accessed` dates the reading.
- Each new product or region is one market entry with a few sourced numbers. The schema stays
  `cheme-as-code/markets/v1`: the new fields are optional, and the existing markets are unchanged.
- Consumers that pin a plant (`link.dataset`) keep their pin; only default links
  (`prefer_atlas`) reach a regional mix.
- A world-region market serves no consumer yet: Atlas plants are located in countries, and the
  country-to-region fallback is #1752's. The markets are exported, with their coverage, for
  consumers who choose them, and become default links once #1752 maps the countries.
- A market of the substance hides the grade from its consumers: a consumer that needs bleached
  kraft pulp names the grade and links to kraft-pulp-1, not to the wood pulp mix.

## Evidence

#1751 (this change), #49, #1326, [Regionalisation](../regionalisation.md) section 5,
[Markets](../markets.md); `schemas/markets.schema.json` (`statistic`, a supplier's `gap` and
`proxy`, a share's `url`, `locator` and `accessed`), `scripts/markets.py` (`_route_problems`,
`Market.routes`, `Market.coverage`), `scripts/build_lci.py` (`_route`, `build_markets`,
`market_changes`), `scripts/lci_activities.py`, `markets/chlorine.yaml`,
`tests/test_production_mixes.py`. The amendment: `schemas/markets.schema.json` (`region`),
`scripts/markets.py` (`WORLD_REGIONS`, `choose`), `scripts/build_lci.py` (`_market_producers`),
`markets/wood-pulp.yaml`, `markets/aluminium.yaml`.
