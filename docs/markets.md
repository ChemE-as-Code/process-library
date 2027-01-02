# Markets and supply chains

> **Status: draft for decision**, like [system-model.md](system-model.md). It was written for
> process-library#49 from the coordinator's decisions of 2026-10-25. Most distances and losses of
> the first markets are ASSUMED screening values, labelled as such.

A plant dataset ends at the plant gate. ASU-1's liquid oxygen, for example, stops at its storage
tank. A consumer, though, takes the product where it is delivered: by road tanker, with some of
it boiled off on the way, or through a pipeline from the plant next door. **Markets** add that
step. A market is an activity of the Atlas database that takes its product from the Atlas
producers, weighted by production volume, and adds the transport and the losses on the way to
the consumer. When an Atlas input is made by another Atlas process, it links to the market by
default, not to a plant.

## Layers

The layering follows common LCI practice (ecoinvent's markets, and the plant / site / national
mix layers that Carbon Minds describes in its published cm.chemicals methodology):

| layer | what it is | in the library |
|---|---|---|
| **technology-specific** | one technology in one region | `layer: technology`, with `technology:`; code `market:<product>:<region>:<technology>`. A consumer chooses it explicitly. It is never the default link |
| **production mix** | the producers in a region, weighted by production volume, or the region's routes weighted by their shares from an open statistic | `layer: production-mix`; code `market:<product>:<region>`. It states how it stands for consumption (`consumption: {equals_production, reason}`); with `statistic:` it carries route shares (below, [ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md)) |
| **consumption mix** | production plus imports minus exports, with transport for the imports | `layer: consumption-mix`; code `market:<product>:<region>`. Its suppliers are domestic plants and the markets of other regions (`market: <region>`), with shares from trade data (`trade_source`) |
| **integrated site** | a plant on an integrated site takes from the site's own plants first, and the rest from the national consumption mix | documented below; built once a second process exists |

A region has one market that consumers link to: a production mix or a consumption mix. The first
consumption mixes are recorded but not built yet ([Consumption mixes](#consumption-mixes)).
Trade data is packaged only if its licence allows redistribution under CC BY 4.0: Eurostat Comext
does, UN Comtrade does not, CEPII BACI is open ([Consumption mixes](#consumption-mixes)). Without
such data a production mix takes consumption as equal to production and says why.

## A market file

`markets/<substance>.yaml`, schema [`schemas/markets.schema.json`](https://github.com/ChemE-as-Code/process-library/blob/main/schemas/markets.schema.json),
one file per substance with any number of markets:

```yaml
schema: cheme-as-code/markets/v1
markets:
  - product: nitrogen/lin          # a registry slug or <slug>/<grade>
    region: RER                    # ISO 3166-1 alpha-2, GLO, a world region (RER, RNA, RLA, RAS, RME, RAF, OCE), RoW
    layer: production-mix
    consumption: {equals_production: true, reason: "..."}
    suppliers:
      - process: asu-1             # its activity of nitrogen/lin
        production_volume: {value: 3948, unit: t/a, status: calculated, source: "..."}
    distribution:                  # producers -> consumer, per kg delivered
      - mode: cryogenic-trailer
        use: lorry                 # a technosphere entry of lci/mappings.yaml, in ton kilometer
        distance: {value: 100, unit: km, status: assumed, source: "ASSUMED ..."}
    losses:
      - {kind: boil-off, fraction: 0.005, released_as: N2, status: assumed, source: "ASSUMED ..."}
    excluded: ["The customer's storage tank ..."]
```

- **Sources.** Every share, production volume, distance and loss has a `status` and a `source`.
  The status is `cited` (a source states the value), `calculated` (derived from cited or design
  values, and the source says how) or `assumed` (an estimate, written "ASSUMED ..." with the
  reason, to be replaced). No number is entered without one of these.
- **Weights.** Either every supplier has a `production_volume`, all in one unit, or every
  supplier has a `share`, and the shares sum to 1. A consumption mix uses shares.
- **Transport.** A leg is the mass carried times the distance, in ton kilometer, linked to the
  background through `use:`. The mass carried includes what is lost later in the chain. A
  pipeline that runs on the producer's delivery pressure names no activity: its distance is
  recorded, and its infrastructure is stated as outside the market.
- **Losses** multiply. The market takes `1 / prod(1 - fraction)` kg from its suppliers per kg
  delivered. The lost product is released as `released_as`: an emission of `lci/mappings.yaml`
  `biosphere` (hydrogen, methane, ...) is exported. An atmospheric constituent of `pass_through`
  (O2, N2, Ar) is not exported, as for the plants, and the activity comment says so.
- **Planned markets** (`planned:` with the reason, no suppliers) are listed in
  `datapackage.json` but not exported. In a public build, a market whose supplier is not public
  is `withheld`.

## Production mixes with route shares

A production mix with `statistic:` weights the region's **routes** by their shares from an open
statistic, not the Atlas's own plants ([ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md),
[Regionalisation](regionalisation.md), section 5). Every route of the region is a supplier, whether
the library has a process of it or not:

```yaml
  - product: chlorine
    region: DE
    layer: production-mix
    consumption: {equals_production: true, reason: "..."}
    statistic: {basis: capacity, year: 2026}   # production or capacity; area: when not exactly the region
    suppliers:
      - process: chlor-alkali-1                # an Atlas process of the route
        technology: membrane-cell
        share:
          value: 0.680514
          status: calculated                   # cited or calculated, never assumed
          source: "Euro Chlor, ...: Germany's membrane capacity 3604 kt divided by its total 5296 kt"
          url: https://www.chlorineindustryreview.com/assets/Euro-Chlor-Industry-Review-2025-2026.pdf
          locator: "p. 21, table January 2026 capacities, row Germany Total"
          accessed: "2026-12-12"
      - technology: diaphragm-cell             # no Atlas process: a stated gap
        gap: "Diaphragm-cell electrolysis: no Atlas process ..."
        share: {value: 0.213935, status: calculated, source: "...", url: ..., locator: ..., accessed: ...}
      - technology: other-processes
        gap: "Euro Chlor's Others: ..."
        share: {...}
      # a route may instead name a stand-in, marked an estimate:
      #   proxy: {process: <another Atlas process of the product>, reason: "..."}
      #   proxy: {use: <lci/mappings.yaml technosphere id>, reason: "..."}
```

- **Each route once**, with its `technology` and `share`; the shares sum to 1 over all routes.
  They are **never renormalised** over the routes the Atlas has: a route without an Atlas process
  keeps its share.
- **A gap** (`gap:` with the reason) is exported as an unlinked exchange (`atlas gap`, named
  "<product>, <route> route (no Atlas process)"), like a dataset's mapping gap, and stays a gap
  of the market's coverage. At install it takes the background stand-in the default build names
  for it (`atlas stand-in activity`: the product's own entry of `lci/mappings.yaml`, the market a
  consumer takes without the Atlas; an estimate the report lists); without one (the open variant,
  whose profile counts it a gap of the market, or no entry for the product) it is left out of the
  market, a cut-off the report lists with its amount, never renormalised (ADR 0059, decision 10).
- **A proxy** (`proxy:` with the reason) links the route to a stand-in: another Atlas process of
  the same product, or an `lci/mappings.yaml` technosphere entry in the market's unit (a
  background activity, or an estimate proxy of the same chemical, ADR 0039). The exchange is
  marked `atlas estimate`. A proxy a build cannot use (left out of a public build, refused) makes
  the route a gap there.
- **Sources**: every share is cited or calculated, with `source`, `url`, `locator` and
  `accessed`; one `year` per market. Open sources only, never licensed capacity databases, and
  only the per-route figures in our own form, never a source's table.
- **A region whose routes are all gaps** has no Atlas supplier: it is `planned`, and keeps its
  sourced gap routes.
- **World regions.** A statistic of a world region (`RNA`, `RLA`, `RAS`, `RME`, `RAF`, `OCE`, and
  `RER`) states the countries it covers in `statistic.area`: the statistic's grouping rarely
  matches the countries of the region hierarchy (`lci/regions.yaml`, ADR 0059). A statistic of
  another grouping (an association's region, such as IAI's Gulf Cooperation Council) is filed
  under the nearest code with its area. A market's region is a country or region of
  `lci/regions.yaml`, or `RoW`.
- **Grades.** A market of the substance (no grade) takes a supplier's product of one grade of it
  when the supplier makes the substance under no other grade: `market:wood-pulp:<region>` takes
  kraft-pulp-1's `wood-pulp/bleached-kraft`. A market of a grade takes only that grade.
- **Coverage.** `datapackage.json` `markets[].coverage` gives the statistic and the share of the
  region's production covered by Atlas processes (`atlas`), proxies (`proxy`) and gaps (`gap`),
  with every route (`routes`); a market without a statistic gives `null`, since it states no
  share of the region's production. `index.json` lists the three per market, the market's
  comment and a caveat state them, `build_lci.py` prints a summary, and the change report
  (`--previous`) lists the markets whose coverage changed.

## Consumption mixes

The first consumption mixes (#1753) cover five traded products in five countries each, for 2024.
Each is an entry of `markets/consumption/<substance>.yaml`, in the format of a market file.
**They are not in the database yet**: the build reads `markets/*.yaml` only (see
[When a consumption mix is the default](#when-a-consumption-mix-is-the-default)). A test loads them
together with the production mixes they import from, under the build's own rules.

| product | HS 2022 | PRODCOM | countries | domestic supply |
|---|---|---|---|---|
| ammonia | 2814.10 | 20151075 (counted as nitrogen) | FR, ES, PL, SK, RO | 40 to 99.9 %, on ammonia-1 |
| polyvinyl chloride | 3904.10 | 20163010 | FR, HU, RO, AT, BG | 65 %, 67 % and 11 % on pvc-1; none in AT and BG (ASSUMED in BG) |
| aluminium | 7601.10 | 24421130 | AT, BE, SI, HR, SK | none (ASSUMED in BE and HR) |
| methanol | 2905.11 | 20142210 | ES, PT, RO, BG, SK | none (ASSUMED in PT and BG; Spain exports more than its 1 kt) |
| soda ash | 2836.20 | 20134310 | FR, ES, PT, AT, SE | 63 % and 41 % on soda-ash-1; none in PT (ASSUMED), AT and SE |

**Shares.** With production *P*, exports *X* and imports *M* by mass, the domestic supply is
`D = P - X`, its share `D / (D + M)`, and an origin's share `M_i / (D + M)`. Where the exports exceed
the production, the excess is a re-export of imports: `D = 0`, and every origin gives up the same
fraction. *P* is PRODCOM's **total** production, which counts what a producer uses itself (most
ammonia), not only what it sells.
For six mixes PRODCOM gives no total production for 2024, only the flag `-`, which its metadata does
not define. There *P* is **ASSUMED** to be 0: the sold production is 0, and the last totals
PRODCOM states, up to 2020, are 0 (Bulgaria's methanol up to 2019; its 2020 total is confidential).
Own use in 2024 is not excluded.

**Suppliers.** The domestic share links to the Atlas plant of the product, on the ASSUMED route
stated in its source. An origin links to the **production mix** of its country, else of the first
region up the hierarchy (`lci/regions.yaml`) that has an exported one, never to another
consumption mix, so that no market is its own supplier through a loop. A market with under 0.5 %
of the supply joins the next one up. The world market is therefore often the supplier: it stands
for Trinidad and Tobago's ammonia and Türkiye's soda ash with the world's routes, including its gaps.
The European market includes the importing country's own plants.

### Trade sources

| source | terms (read 2026-12-31) | decision |
|---|---|---|
| Eurostat Comext (`DS-045409`; by transport mode `DS-059334`) and PRODCOM (`DS-059359`) | [Copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice): reuse of the data, commercial too, is authorised with the source acknowledged. Among its exceptions for commercial reuse are data for countries outside the EU, EFTA and the candidates, trade declared by Switzerland and Liechtenstein, and trade declared by Austria at eight digits | **used**: only what EU member states declare, at six digits, as shares and rounded masses in our own form |
| UN Comtrade | [Licence agreement](https://comtrade.un.org/en/license-agreement), section 5: copying, automated downloading, redistribution, publication and commercial use need the United Nations' prior written permission | **not used**; nothing in the library's consumption mixes comes from it. Whether derived shares could be published is a question for the UN Statistics Division |
| CEPII BACI | [Item page](https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37): Etalab 2.0 (as noted in #1753, 2026-12-14) | **OPEN, not used**: it is built from UN Comtrade, and whether that agreement carries over is a question for CEPII |

Consumption mixes outside the EU wait for a source whose terms allow them, for example a country's own
open customs statistics.

### HS codes and registry grades

A consumption mix uses the six-digit HS code that holds its product, and says what else the code
holds. A code that covers several registry grades is used only for a market of the substance; it
is never split between grades without a source.

| HS 2022 | registry | what the code does not tell apart | use |
|---|---|---|---|
| 2814.10 | `ammonia` | one product (anhydrous); aqueous ammonia is 2814.20 | used |
| 3904.10 | `polyvinyl-chloride` | suspension and emulsion resin (one registry entry) | used |
| 7601.10 | `aluminium` | primary metal and remelted unalloyed metal; alloyed metal is 7601.20 | used, taken as primary |
| 2905.11 | `methanol` | one product; fossil and renewable alike | used |
| 2836.20 | `sodium-carbonate`, `sodium-carbonate/dense` | dense and light, natural and synthetic | used for the substance |
| 2804.40 | `oxygen/lox`, `oxygen/gox-30barg-99.5` | liquid and gas | not used |
| 2804.30 | `nitrogen/lin`, `nitrogen/gan-8barg-10ppm` | liquid and gas | not used |
| 2804.21 | `argon/lar`, `argon/gar` | liquid and gas | not used |
| 2804.10 | `hydrogen` and its four co-product gases | purity and origin | not used |
| 2807.00 | `sulfuric-acid`, `oleum/free-so3-32` | acid and oleum (two registry entries) | not used |

Other products of `markets/` have no mapping yet.

### Transport of imports

Every distance is an ASSUMED own estimate, rounded to 50 km: Comext states no distance. Each
import has up to two legs, the mean over its origins weighted by mass (origins under 2 % of the
supplier's mass are left out of the mean):

- **Mode.** For an origin outside the EU, the mode at the EU border in `DS-059334` where the origin
  can be reached by land; every other origin goes by sea. Kazakhstan is taken overland. Trade inside
  the EU has no mode in Comext and is ASSUMED to go by road.
- **Sea** (`ship`): from a main port of the origin to one of the importing country (Koper for
  Austria, Slovakia and Hungary), along great-circle legs through the straits and canals. Asia and
  the Gulf go through Suez, although many ships took the Cape in 2024. The background's bulk
  carrier stands in for the ammonia and methanol tankers.
- **Road** (`road-tanker`, `lorry`): 1.3 times the great circle (an ASSUMED detour) between the two
  capitals, or from the port of entry to the capital. Rail and inland waterway are counted as road,
  which overstates their burden.

Delivery inside the importing country is not counted, except ammonia's 100 km placeholder from the
domestic plants. An import from the European ammonia market carries the same 100 km inside it.

### When a consumption mix is the default

**Not decided; no default changes.** The build links an input to the first market up the region
hierarchy, of either layer. In `markets/`, France's ammonia mix would replace Europe's market for a
consumer in France and for `install(location="FR")`. The mixes therefore stay in
`markets/consumption/`. Building them takes one of two decisions by the maintainers: accept them
as their countries' defaults (move the entries into `markets/<substance>.yaml`), or change the
build so that it exports them without linking to them by default (with an ADR).

**Proposal, for the maintainers' decision.** A consumption mix may become a region's default market
when all of these hold:

1. **Terms**: the trade and the production data may be republished under CC BY 4.0.
2. **Same year**: production, exports and imports are of one year, at most five years old.
3. **Production is stated**: not confidential, not an estimate, and in the unit of the trade data or
   converted with a stated factor.
4. **Origins are known**: origins kept secret are under 5 % of the imports.
5. **One grade**: the HS code holds one registry grade, or the market is of the substance.
6. **Routes are not lost**: the domestic supply keeps the route shares of the production mix it
   replaces. The format cannot state this yet (a consumption mix takes no gaps, and one market
   per region leaves the production mix no code of its own), so it needs a decision and an ADR first.
7. **It matters**: imports are at least 5 % of the supply; below that the production mix stands.

Nineteen of the 25 mixes above meet 1 to 5. Six **fail 3**, because their zero production is ASSUMED:
polyvinyl chloride in BG, aluminium in BE and HR, methanol in PT and BG, and soda ash in PT (see
Shares). Their import shares are marked assumed too. Poland's, Slovakia's and Romania's ammonia
fail 7.

**Known limits.** Inside the EU, Comext names the country that sent the goods, not the one that
made them: the Netherlands send Austria 162 kt of unalloyed aluminium, mostly goods in transit, which
then link to Europe's smelters. Romania sends Bulgaria methanol although it makes none.

## In the database

`build_lci.py` writes each market as an activity of the same database (sheet `markets`). Its
name is `market for <reference product>`, its reference product the registry grade's name, its
location the region, and it delivers 1 unit. Its exchanges are the suppliers (Atlas activities),
the transport legs (background) and any exported releases. The comment states the layer, the
suppliers and their shares, the consumption statement, what is not exported and what is outside
the market. `datapackage.json` `markets` lists every market with its status, suppliers and
shares, gross input, and every number with its status and source. `index.json` lists the
exported markets. Market activities are part of the default cut-off database and of the
substitution variant.

## Chaining Atlas processes

When an input's chemical is made by another Atlas process, the build names an Atlas activity
beside the input's background link, and `install(prefer_atlas=True)` links to it:

1. **The candidates** are the other processes' activities of the input's chemical, in the same
   unit. A producer of the grade the input names comes first. **A producer of another grade is
   refused**: LIN never stands in for pipeline GAN. A refusal is recorded in `atlas_links`, and
   the input keeps its background link.
2. **The market** of the input's grade (or of the first candidate's grade when the input names
   only the substance) is the default target: the market of the consumer's region, else of its
   regions up the hierarchy (`lci/regions.yaml`: `FR -> EU -> RER -> GLO`, `JP -> RAS -> GLO`),
   else `RER`, else the only one (`markets.choose`), unless that one holds another country's
   route shares ([ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md)). A market
   supplied only by the consumer's own process is never chosen. The build chooses for the
   consumer dataset's own location and names the product's other regional markets beside it
   (`atlas markets`); `install(location=...)` picks the market of the install location along the
   same hierarchy, down the whole chain, and reports each fallback
   ([ADR 0059](adr/0059-regional-supply-chains-through-one-region-hierarchy.md),
   [Regionalisation](regionalisation.md), section 7).
3. **The plant** stays beside the market (`atlas plant activity`) for pinning:
   `install(prefer_atlas="plant")` links every Atlas input to its plant, and
   `install(pin=["<activity code>"])` (or `"<code>/<atlas key>"`) pins single inputs. A dataset
   pins a plant itself with `link.dataset`; in an install for a region such a pin yields to the
   region's market of its product unless its override keeps it with a technical reason
   (`regional: {fixed: ...}`, ADR 0059). A plant's exported electricity or steam is never an
   automatic producer of the grid or site commodity; only a pin links it. Likewise a process
   that re-delivers a product it did not make (a storage or ship-loading terminal) declares
   `atlas: false` on that product in its `lca/mappings.yaml` and is no automatic producer of it
   either ([ADR 0068](adr/0068-a-process-that-re-delivers-a-product-is-not-its-producer.md)).
4. **Without a market** of the grade, the link goes to the plant gate, and the build warns
   (`--strict` fails). A consumer of "nitrogen, liquid" must therefore find a market: the test
   `test_a_consumer_of_liquid_nitrogen_links_to_the_market` checks it for ASU-1's LIN. A site
   utility (steam, cooling water, wastewater treatment; kind `utility` in the registry) has no
   market yet: it links to the utility plant without that warning, and its check notes the
   plant gate. Demineralised water is different: it is a grade of the substance `water`
   (`water/demineralised`, kind `substance`), made on the site that uses it, and has a market
   (`markets/water.yaml`) that the `water` inputs of the library link by default. The utility's carrier (pressure, temperature) must cover the consumer's
   (`carrier_refusal`): outside its operating range a default link is refused (a warning, and a
   `refused` entry in `atlas_links`) and a `link.dataset` is an error.

### Compatibility check

Every Atlas-to-Atlas link is checked: a consumer's input to a market or a plant, a market's
suppliers, a consumption mix's imports, and an explicit `link.dataset`. The result is written into
the workbook (`atlas check`, `atlas plant check`) and into `datapackage.json` (`atlas_links`:
consumer, key, provider, kind, compatible, checks). `install()` lists every link with it, and the
supply chains (`report.chains()`, e.g. *inerting <- market for nitrogen, liquid <- ASU-1 LIN*).
Each input's link also records the region requested and the region used, with the reason of a
fallback (`atlas_links[].region`, ADR 0059).

| aspect | ok | note | mismatch |
|---|---|---|---|
| reference product grade and state | the provider's grade is the input's | the input names only the substance, or the provider has no grade | another grade (refused before it is linked) |
| unit | the same unit (candidates are filtered by unit) | | |
| carrier (utilities) | the provider's carrier covers the consumer's | | outside the operating range (refused before it is linked) |
| system model | one database, one system model | | |
| allocation | the provider's datasets follow the allocation hierarchy | a dataset with an allocation finding | |
| boundary | a market (delivered), or a plant feeding a market | a plant gate (pinned, or no market) | |

`install()` also compares the Atlas database's system model with the background's recorded
`system_model`. A different one, for example an APOS background under the cut-off Atlas, is a
warning in the report. The report prints the Atlas system model and methodology version too.

## Double counting

- **One market per product and region.** A process is in a chain once: as a supplier of the
  market, or pinned. An input never links to both.
- **Integrated sites** (concept, not built yet): a plant on a site with its own producer of an
  input (for example ammonia next to nitric acid, or an ASU on a steel site) takes the input
  from that plant first, as a pinned link, and only the rest from the national consumption mix.
  The site then needs a site dataset with the shares of each source. Shared utilities belong to
  the site, not to each plant (#45). This is built when the library has a second process that
  shares a site with another; until then every plant is a stand-alone plant feeding its markets.
- **CO2 along chains**: a CO2 input from an Atlas point source is a technosphere link,
  never a removal, and the source's capture is counted once, at the source.

## Regional and technology variants

[Regionalisation](regionalisation.md) sets out the planned method for regional markets: steam
that follows the site, production and consumption mixes per region, the region hierarchy and its
fallbacks, and an optional regional export.

A market is per region; the plant datasets stay the same foreground. `install(location=X)`
installs every plant with X's site inputs and links every Atlas input to the market of X along the
region hierarchy, so a market's suppliers are the plants of X's install (ADR 0059). Core's regional
scenarios (`lca/scenarios/`) change a plant's background (grid, location); the regional export
(#1754) is to write such variants as datasets of their own for tools without an install step. A technology market (`layer: technology`) keeps a single technology's supply for
comparisons (for example cryogenic versus PSA oxygen) without changing the regional mix.

## The first markets

The oxygen, nitrogen and argon markets came first (#49); the demineralised water market followed
with its plant (#470), and the ammonia markets with ammonia-1 as their Atlas supplier, so that a consumer
naming the slug `ammonia` without pinning a plant (nitric-acid-1's feed) links to a market and
not to the plant gate.

| market | supplier | distribution | losses | status |
|---|---|---|---|---|
| `market:oxygen/lox:RER` | ASU-1 LOX (3948 t/a, calculated from the dataset) | cryogenic road tanker, 100 km, ASSUMED | boil-off 0.5 %, transfer 1 %, ASSUMED (O2, not exported) | exported |
| `market:nitrogen/lin:RER` | ASU-1 LIN (3948 t/a, calculated) | cryogenic road tanker, 100 km, ASSUMED | boil-off 0.5 %, transfer 1 %, ASSUMED (N2, not exported) | exported |
| `market:oxygen/gox-30barg-99.5:RER` | ASU-1 GOX (175224 t/a, calculated) | pipeline, 5 km, ASSUMED (no recompression) | leakage 0, ASSUMED | exported |
| `market:nitrogen/gan-8barg-10ppm:RER` | ASU-1 GAN (105084 t/a, calculated) | pipeline, 5 km, ASSUMED | leakage 0, ASSUMED | exported |
| `market:argon/lar:RER`, `market:argon/gar:RER` | none: ASU-1 has no argon column | | | planned |
| `market:water/demineralised:GLO` | demineralised-water-1 (400000 t/a, calculated) | on-site pipeline header, 1 km, ASSUMED (no recompression) | none counted | exported |
| `market:ammonia:RER` | route shares of the EU's hydrogen capacity for ammonia, 2025 (European Hydrogen Observatory): steam reforming (ammonia-1) 99.4 %, electrolysis and by-product hydrogen as gaps | road tanker (lorry), 100 km, ASSUMED | none counted (no open source read) | exported |
| `market:ammonia:<region>` (GLO, IN, US; CN) | IEA Ammonia Technology Roadmap, 2020: natural gas (ammonia-1) 72 %, coal, oil products and other routes as gaps; China 85 % coal; India all natural gas (CEEW, 2023); United States 97.4 % natural gas, petroleum coke 2.6 % as an upper bound (EPA inventory 2022 and a Form 10-K) | none counted | none counted | exported; CN planned |
| `market:aluminium:<region>` (GLO, CN, CA, RER, RAF, RAS, RME, RNA, OCE, RLA) | primary aluminium, all Hall-Héroult (aluminium-1), with the smelters' 2019 power mix (IAI) in the statistic's note; IAI's regions are filed under the world-region codes with their countries in `statistic.area` (Russia and Eastern Europe has no code and is left out); aluminium-1 takes its site's grid electricity | none counted | none counted | exported (primary aluminium only) |
| `market:ethanol:<region>` (RER, BR, AR, US, IN, TH) | fermentation ethanol by feedstock: corn (bioethanol-1) 27 to 99 %, sugarcane juice (bioethanol-sugarcane-1) 5 % in Thailand, and as a proxy 73 % in Brazil, where the statistic also counts molasses, and 16 % in India, where it also counts sugar and syrup; wheat, other cereals, Argentina's sugarcane, sugar beet, molasses, cassava and lignocellulosic ethanol as gaps (ePURE 2024, Conab 2025/26, Argentina 2025, EIA 2024, India 2024-25, Thailand 2025) | none counted | none counted | exported |
| `market:chlorine:<region>` (RER, DE, FR, ES, BE, NL; CN, JP, IN; US) | route shares of installed capacity, January 2026 (Euro Chlor): membrane cells (chlor-alkali-1) 68 to 100 %, diaphragm cells and other processes as gaps; China 2013, Japan 1999 and India 2011 from national statements; US half diaphragm cells (2026) | none counted (no open source read; mostly used on or next to the site) | none counted | exported, the first production mixes with route shares (ADR 0047); US planned |
| `market:crude-steel:<region>` (GLO, RER, 17 countries; SA, EG) | worldsteel, 2025 production by process: oxygen route (iron-steel-1) 4 to 89 %, electric furnaces 7 to 96 % on the scrap arc furnace electric-arc-furnace-steel-1 as a proxy (the statistic also counts direct reduced iron, hot metal and induction furnaces), other processes as gaps | none counted | none counted | exported; SA and EG planned (electric furnaces only, kept as a gap: a proxy alone exports no market) |
| `market:hydrogen:<region>` (GLO, RER, US, RAF; CN) | IEA Global Hydrogen Review 2026 (GLO 2025, Africa 2024), European Hydrogen Observatory (EU capacity 2025), US DOE: natural-gas reforming (hydrogen-1) 61 to 95 %, coal, by-product hydrogen, electrolysis as gaps; China 60 % coal (Global Hydrogen Review 2025, 2024) | none counted | none counted | exported; CN planned |
| `market:methanol:<region>` (GLO, CN, EG, ZA; RER) | IRENA (GLO 2019), China Nitrogen Fertilizer Industry Association (2023), IEA (Egypt, South Africa), European Hydrogen Observatory (EU): natural gas (methanol-1) 5 to 100 %, coal (methanol-coal-1) 35 to 100 %, coke oven gas as a gap | none counted | none counted | exported; RER planned |
| `market:polyvinyl-chloride:<region>` (GLO, RER, CN, IN, RAS) | vinyl chloride from ethylene (pvc-1) 28 to 99 %, from carbide acetylene as a gap (Healthy Building Network 2018, also for Asia as a whole, LVOC BREF 2017 with 2013 capacities, China Chlor-Alkali Industry Association 2025) | none counted | none counted | exported |
| `market:ethylene:CN` | China 2017 production (Jiang et al. 2024, CC BY 4.0, from CNPC's research institute): methanol and coal to olefins (mto-olefins-1) 20 %, steam cracking (not split by feed) 80 % on the naphtha cracker ethylene-naphtha-1 as a proxy; no other region has an open output-basis statistic yet | none counted | none counted | exported |
| `market:formaldehyde:RER` | European capacity (LVOC BREF 2017, in words only: "roughly equally"): silver catalyst (formaldehyde-silver-1) 50 %, metal oxide catalyst (formaldehyde-1) 50 %, both formalin 50 wt% by mass of the solution | none counted | none counted | exported |
| `market:propylene:<region>` (CN; US, RER) | China 2024 capacity (Zhengzhou Commodity Exchange): propane dehydrogenation (propylene-pdh-1) 32 %, methanol to olefins (mto-olefins-1) 16 %, steam cracking (not split by feed) 34 % on the naphtha cracker ethylene-naphtha-1 as a proxy, catalytic cracking (propylene-fcc-1) 18 %; United States 2020 (EIA): refineries (propylene-fcc-1) 60 %, petrochemical plants as a gap; Europe's steam cracking stays a gap (a proxy alone exports no market) | none counted | none counted | CN and US exported; RER planned |
| `market:p-xylene:CN` | China, operating capacity at the end of July 2025 (Huatai Futures): integrated refineries from crude oil (p-xylene-1) 82.1 %, plants on bought naphtha, condensate, fuel oil or mixed xylenes 17.9 % on the same p-xylene-1 as a proxy; no usable open source for GLO, RER or US | none counted | none counted | exported |
| `market:acetic-acid:CN` | China, October 2017 capacity (China Chemical Information Weekly): methanol carbonylation (acetic-acid-1) 94.9 %, acetaldehyde oxidation 5.1 % as a gap (acetic-acid-oxidation-1 has no inventory dataset yet); no usable open source for GLO, RER or US | none counted | none counted | exported |
| `market:sulfuric-acid:<region>` (RER, CN, CL; JP, US) | sulfur burning (sulfuric-acid-1) 13 to 44 %, smelter off-gas, pyrite, spent acid and other sources as gaps (LVIC-AAF BREF 2005, China Sulphuric Acid Industry Association 2024, Cochilco 2023); Japan 82 % smelter acid (2014) and the United States 7 % smelter acid (2025, a rough calculation), the rest unsplit | none counted | none counted | exported; JP and US planned |
| `market:sodium-carbonate:<region>` (GLO, CN, DE, US, KE; BW) | world production 2024 (USGS): synthetic (soda-ash-1, Solvay) 73.9 %, natural (soda-ash-trona-1) 26.1 %; China 2025 capacity: Solvay 31 %, natural 23 %, combined (Hou) process as a gap; Germany Solvay only; US and Kenya natural only | none counted | none counted | exported; BW planned (its natural soda ash comes from brine, a gap) |
| `market:titanium-dioxide:<region>` (US, CN, JP, IN, GLO) | chloride process (titanium-dioxide-1) 17 to 100 %, sulfate process (titanium-dioxide-sulfate-1) in CN, IN and GLO, JP non-chloride share (60.5 %) unassigned (USGS 2022, China TiO2 alliance 2023, Japan 2022, Indian Minerals Yearbook 2022, a producer's 10-K for the world 2024) | none counted | none counted | exported |
| `market:cement-clinker:<region>` (US, RER, CN, IN, AT) | dry kilns (cement-clinker-1) 90 to 99 %, wet, semi-dry and other kilns as gaps (USGS 2023, CLM BREF 2007, a 2022 paper for China, WBCSD for India, TU Wien for Austria) | none counted | none counted | exported |
| `market:wood-pulp:<region>` (GLO, RER, 13 countries) | FAOSTAT 2024 production by pulp grade (CC BY 4.0): bleached kraft (kraft-pulp-1, the grade `wood-pulp/bleached-kraft`) 21 to 100 %, unbleached kraft, sulphite, mechanical and semi-chemical and dissolving pulp as gaps | none counted | none counted | exported |
| `market:butanone:GLO` | world capacity 2006 (PBL/TNO MIDDEN report 2020, citing a source not read): dehydrogenation of 2-butanol (butanone-1) 92 %, other routes 8 % as a gap; the split between direct and sulfuric acid hydration of the n-butenes is not in the source | none counted | none counted | exported |

What is behind the numbers:

- **Distances.** No open source with the delivery distance of merchant liquid oxygen or
  nitrogen, or of merchant ammonia, in Europe was found, so 100 km by road is an ASSUMED round
  screening placeholder for the three road markets (markets/ammonia.yaml reuses the oxygen and
  nitrogen value). Ammonia also travels by rail, ship and pipeline, or over the fence on the
  producer's site; each would change its leg. The pipeline distances (5 km for gaseous oxygen
  and nitrogen, 1 km for the demineralised water header) are ASSUMED as well. TODO
  (unverified, not a citation): check whether the standard transport distances of ecoinvent v2
  (Frischknecht et al. 2007, ecoinvent report No. 1) give 100 km by road for chemicals, or replace
  the value with a cited distance. The
  background's lorry carries its average load factor, which covers the tanker's empty return; it
  has no cryogenic tanker activity and no pressurised or refrigerated ammonia tanker activity.
- **Losses.** No open source with a boil-off or transfer loss per delivery was found. The
  oxygen and nitrogen values are ASSUMED and shown in every market comment. A pipeline leakage
  of 0 is recorded as ASSUMED rather than invented. The ammonia market counts no losses on the
  way (vapour vented or flared on loading, transfer and tanker venting), and the water market no
  header leakage: no open source with a value was read, so none is counted rather than an
  invented fraction, and the market's `excluded` list says so.
- **Outside the markets:** the customer's storage tank, its boil-off and the vaporiser (the
  consumer's system), ASU-1's own LOX and LIN tanks (the plant dataset ends at the tank), and
  pipeline infrastructure; for ammonia, the customer's storage and vaporiser and the
  refrigeration or pressurisation of the stored ammonia (the consumer's system) and ammonia-1's
  refrigerated storage (its product leaves the plant dataset at the battery limit, stream S60);
  for demineralised water, the site's header and the consumers' storage tanks. Each market's
  `excluded` list in markets/ is the full record.
- **Production equals consumption:** trade statistics report oxygen (HS 2804.40) and nitrogen
  (HS 2804.30) without telling liquid from gas, so none is packaged. The European ammonia market
  has no trade data either; single countries do ([Consumption mixes](#consumption-mixes)).
  Demineralised water is made and used on one site and not traded.
- **Representativeness:** the markets without route shares have one Atlas producer each: ASU-1 for oxygen and nitrogen,
  and demineralised-water-1 for demineralised water. A market stands for that plant's technology
  (cryogenic air separation; reverse osmosis and mixed-bed ion exchange), not for the region's
  actual production, and the build's caveats say so. The chlorine markets are the first with route
  shares: membrane cells are chlor-alkali-1, and the diaphragm cells and Euro Chlor's other
  processes (hydrochloric acid electrolysis, oxygen-depolarised cathodes, molten salt, alcoholates)
  are gaps with their shares, 17.8 % of European capacity and 31.9 % of German capacity. The
  other production mixes follow the same rule (the table above); the European ammonia market,
  first a single-supplier market of ammonia-1, now carries the EU's route shares.

A utility market (steam, cooling water) follows when the utility processes exist (#45). The
first site utility with a market is demineralised water (a substance grade, see above): an
on-site header, consumption equal to production, its consumers 96 `water` inputs of 55
processes in the Atlas build of #470 (processes/demineralised-water-1 DESIGN.md D-008).

## References

- Weidema, B. P., et al. (2013). *Overview and methodology. Data quality guideline for the
  ecoinvent database version 3*. ecoinvent report 1 (v3) (market activities and their layers).
- Carbon Minds GmbH, *cm.chemicals database methodology*, version 2.03, 2026 (layered model:
  plant, integrated site, national mixes; cited for its approach only, no content reproduced).

To check (not cited): Frischknecht, R., Jungbluth, N., et al. (2007). *Overview and Methodology*.
ecoinvent report No. 1, Swiss Centre for Life Cycle Inventories, Dübendorf, for its standard
transport distances (see Distances above).
