# 0059. Resolve every regional link through one region hierarchy; install a whole chain for one region and report each fallback

- **Status:** Proposed, 2026-12-13
- **Deciders:** the maintainer (asked for reasonable decisions on #1752; decided on pins, exported
  energy, Iran and the missing data on 2026-12-13); drafted by an agent
- **Scope:** the LCI pipeline (`scripts/regions.py`, `scripts/markets.py`,
  `scripts/build_lci.py`), a new data file and schema (`lci/regions.yaml`,
  `schemas/regions.schema.json`), the workbook and multifunctional exchange columns,
  `datapackage.json`, and the installer (`python/cheme_as_code_lci`)

## Context

Issue #1752 asks that a dataset installed for a region keep its whole supply chain in that region:
every input that another Atlas process makes should take that region's market, down the chain,
and every fallback should be visible. Three things stood in the way.

1. **No hierarchy.** A link fell back from the consumer's location straight to `GLO`, then `RER`
   (`markets.FALLBACK_REGIONS`); a world-region market (`RAS`, `RAF`, ...) was chosen only by a
   consumer located in that very code, because no file said which country is in which region.
   The open background's grid electricity and gas fell back from a country without a version to
   their stated `GLO`, even where an EU mix exists.
2. **Markets chosen at build time.** `prefer_atlas` linked an Atlas input to the market of the
   consumer dataset's own location (mostly `GLO`), fixed in the workbook. `install(location=...)`
   moved the site inputs (grid electricity, natural gas) but not the Atlas inputs.
3. **No report.** Nothing said which region a link asked for and which it got.

Options considered for the chain:

- **(a) A regional copy of each dataset per region at build time** (`<code>@<region>`). This is
  the regional export of #1754 for tools without an install step; as the install's mechanism it
  multiplies the database by the number of regions while Brightway users regionalise at install.
- **(b) Relocate at install.** The build names, per Atlas input, the regional markets of its
  product; the installer picks the one for the install location. Because one install puts every
  plant of the database at the same site (the site inputs of every activity take *location*),
  the chain is then in that region recursively, without copies.

On (b): with one generic plant per product and the site's utilities, "the regional market of a
single-route product" *is* that plant with the region's grid and gas: there is nothing else for
a market to add. A production mix adds the region's **route shares** (ADR 0047) and its delivery.
So a market of the region matters only where the region's route mix is sourced; elsewhere the
install's relocation already gives the regional plant.

## Decision

1. **One hierarchy, one file.** `lci/regions.yaml` (schema `schemas/regions.schema.json`, read
   by `scripts/regions.py`) is a tree: every country (ISO 3166-1 alpha-2) belongs to one region,
   every region but `GLO` has a parent: `RER` (M49 Europe), `EU` (the 27 member states, under
   `RER`), `RAS` (M49 Asia), `RME` (M49 Western Asia and Iran, under `RAS`), `RAF` (M49
   Africa), `RNA` (M49 Northern America), `RLA` (M49 Latin America and the Caribbean), `OCE` (M49
   Oceania), `GLO`. Membership is taken in our own form from the UN M49 standard (open), the EU
   members from the EU's list; departures are noted in the file (Cyprus under `EU`; Iran, M49
   Southern Asia, under `RME`, as the Middle East is commonly taken to include it, while Egypt
   stays in `RAF`; Taiwan, not in M49, under `RAS`; Antarctica directly under `GLO`). A
   subdivision (`CA-BC`) takes its country. The load checks the schema, a country in one region only, parents that exist and no cycle.
2. **Every regional fallback walks it.** A link at location *X* tries *X*, its regions up the
   tree, then `GLO` (`Hierarchy.chain`), and gives the reason when it did not get *X*
   (`regions.resolve`):
   - an Atlas input's **market** (`markets.choose`): the chain, then `RER` (the last fallback,
     outside the hierarchy, kept from before so that the build does not change), then the
     product's only market when it weights the Atlas's own producers (`markets.anywhere`, as
     before), else the plant gate;
   - an **open background activity that follows the site** (grid electricity, natural gas): its
     version at the first region of the chain that has one, else the entry's stated `fallback`;
   - a **background activity that follows the site** (the licensed background): when the
     background lacks the site's country, the first region up the chain at which it has an
     activity of that name and reference product; with none the exchange stays unlinked and
     nothing is written, as before;
   - any later regional market (the site steam market of #1750) uses the same `resolve`.
   A market's region must be a country or region of the file, or `RoW` (`markets.load`).
3. **The build names the regional markets of every Atlas input.** Beside the market it chose for
   the consumer's own location (unchanged), an input carries `atlas markets` (the codes of the
   exported regional markets of its product and unit, `markets.candidates`) and, where it
   applies, `atlas market fallback`; a pinned input (`link.dataset`) carries them too. The
   workbook's database sheet carries the tree (`atlas regions`, code -> parent), so the MIT
   installer needs no copy of the library's file; it holds its own copy of the resolve rule, and
   `tests/test_regions.py` checks that the two agree.
4. **`install(location=X)` installs the whole chain for X.** Every site input takes X (as
   before), and every Atlas input (with `prefer_atlas=True`) the market of X along the hierarchy,
   else the plant gate. Since every plant of the database is installed with X's site inputs,
   each market's suppliers, their inputs and their markets are X's, recursively: one install is
   one region. A market fallback changes the route mix and the delivery of that input only;
   the plants behind it still run on X's site inputs. Without a location the build's links stay
   (each activity's inputs at its own location) and the report says so.
5. **A pin yields to the region's market, unless it is fixed.** In an install for a region
   (`location` given), an input pinned to a plant (`link.dataset`) takes the market of its
   product on the consumer's region chain where one exists (the chain only: no `RER` step and no
   market of another region); the report names it "pin yielded to market (pinned to ...)"
   (`InstallReport.regional(...)["yielded"]`). Most pins only name "the Atlas producer" of the
   product, which is the plant the market's mix already weights, so the region's market is the
   better supplier for a region. A pin stays only where its override says so:
   `regional: {fixed: <reason>}` (schema `exchange_override.regional`, at least 20 characters;
   the build refuses it on an input that is not pinned), for a technical reason: a grade the
   market does not deliver, an integrated site's own stream, or a route that defines the product
   (an e-fuel's electrolytic hydrogen). The build writes it as `atlas pin fixed` and in
   `atlas_links[].region.fixed`. Without a location nothing changes: the pin stays, as the build
   linked it. `prefer_atlas="plant"` and a user's `pin=` work as before (a `pin=` key keeps its
   plant).
6. **The report names the region of every link.** `datapackage.json` `atlas_links[].region`
   gives, per input, the region requested (the consumer's location), the region used (`null` for
   a plant), the fallback's reason (`null` when there was none) and the product's regional
   markets; `regions` gives the tree, its source and the counts (regional, fallback, plant,
   pinned, pinned past a market). The installer's `AtlasLink` carries the same for the install
   location (`requested`, `used`, `fallback`, `markets`); `InstallReport.summary()` prints them,
   flagging each fallback.
7. **The chain-level check.** `InstallReport.regional(code)` walks the Atlas links from an
   activity down its chain (through markets to their suppliers and their inputs) and gives the
   number and share of its Atlas inputs that took the market of the region asked for
   (`regional`), that fell back (`fallback`: a market up the hierarchy, or the plant gate where
   the product has markets of other regions), and that are plants (`plant`: no market, or
   pinned), with every fallback's reason and every bypassed market.
8. **Exported energy is not a grid supplier.** A plant's electricity or steam co-product (a
   product of chemical `electricity` or `steam` in a dataset that has another, non-energy product:
   iron-steel-1's exported power, ammonia-1's and hydrogen-1's export steam) is never an automatic
   Atlas producer (`prefer_atlas`, the open background's Atlas alternatives, `exported_energy` in
   `build_lci.py`): a grid or site energy input takes its shared entry (grid electricity, the steam
   entry). Only an explicit pin (`link.dataset`) links
   such a co-product. A plant whose only product is the energy (utility-steam-ng-boiler) stays a
   producer.
9. **No invented shares.** A region gets a market only where a statistic gives its route shares
   (ADR 0047). Where none exists the input falls back up the hierarchy, and the report says so.
10. **A market's route without an Atlas process installs.** Such a route (`route:<technology>`
    with `atlas gap`, ADR 0047) made `install()` refuse every database with a production mix:
    135 routes in the full open workbook. In the default variant the build now names its
    background stand-in (`atlas stand-in activity`, `... reference product`, `... location`): the
    market product's own entry of `lci/mappings.yaml` (named as its chemical, of the market's unit,
    at a fixed location), the background market a consumer takes without the Atlas; the installer
    links the route to it and reports it as an estimate (`report.route_stand_ins`). A route with
    no stand-in (the open variant, whose profile counts such routes as gaps of the market: the
    product's open target would be the Atlas market itself; or a product without an entry) is
    left out of its market at install, a cut-off listed with its amount and reason
    (`report.route_gaps`): the market is short by that share, never renormalised. The route stays
    a gap of the market's coverage (`datapackage.json` `markets[].coverage`) in both variants.
11. **The install summary is bounded.** `InstallReport.chains()` enumerated every supply-chain
    path, which on the full open database ran out of memory (29 GB). It now yields the first
    `limit` paths (default 1000); `chain_summary()` gives, per activity nothing in the Atlas takes,
    its Atlas inputs, the Atlas activities its chain reaches and its levels, in linear time; and
    `summary()` lists the paths only when there are at most 200, else one line per activity.

## Consequences

- The default build changes in one way beside the added fields (`atlas markets`, `atlas market
  fallback`, `atlas pin fixed`, the `atlas regions` metadata, `atlas_links[].region`, `regions`):
  310 grid electricity inputs that `prefer_atlas` had linked to iron-steel-1's exported power now
  take the shared grid electricity entry (decision 8; no input had linked an exported steam).
  The gaps are unchanged (2, the known mapping gaps), in the open build too. No dataset of the library
  sits in a country whose region has a market the old rule missed, so no market link changed.
  A consumer located in a country now takes its world region's market before `GLO` (FR takes
  `RER`, JP takes `RAS`), which changes links as soon as such a consumer and market meet.
- An installed database is one region. Two regions in one study need two installs (two
  database names) or the regional export (#1754).
- **Pins.** Of 598 pinned inputs, 142 have a market on their consumer's own region chain
  (`regions.links.pinned_bypassing_a_market`); in an install for a region more yield wherever that
  region's chain has a market. 14 pinned exchanges (28 links over the datasets of their
  processes) are fixed, each for a reason its source text gives: grade (hydrotreating-1,
  methanethiol-1, hydrogen-iodide-1: PSA hydrogen, not reformer net gas or wet cell hydrogen),
  integration (hydrocracking-1's hydrogen plant, hydrogen-chloride-1's chlor-alkali hydrogen,
  vcm-1's chlorine and ethylene, polyethylene-1's cracker ethylene, npk-fertilizers-1's ammonia,
  phosphoric-acid-1's sulfuric acid) and route (e-fuels-1 and e-methane-1's electrolytic
  hydrogen, bio-ethylene-1's bioethanol). The rest name only "the Atlas producer" and a grade the
  market's product has, and yield.
- **Data that is missing** (regional production mixes, ADR 0047; not added here). Installed for
  CN, PTA's 72 Atlas inputs down its chain take 6 markets of CN (methanol, chlorine, sulfuric
  acid, through the yielded pins), 20 fall back (to `GLO`) and 46 are plants; over the whole
  database 99 of 1369 inputs are regional, 279 fall back and 991 are plants. 97 markets are
  exported (2026-12-13); missing are:
  - regional markets for the PTA chain's own intermediates: p-xylene, mixed xylenes, reformate,
    acetic acid, iodomethane, hydrogen bromide, sodium hydroxide;
  - demineralised water in every region (it has only a `GLO` market);
  - 17 markets whose shares are sourced but none of whose routes has an Atlas process, so they
    are not exported (`status: planned`): hydrogen and ammonia for CN (coal gasification),
    methanol for `RER` and ZA, propylene for `RER` and US, chlorine, sulfuric acid and soda ash
    for US, sulfuric acid for JP, ethanol for TH, crude steel for EG and SA, soda ash for BW and
    KE, argon for `RER`;
  - nitrogen and oxygen outside `RER`, ethylene and propylene outside CN, hydrogen for `RAS`;
  - nearly every product for `RME`, `RLA` and `OCE`.
- The full open workbook installs for CN apart from the 2 known mapping gaps (aluminium-1's C,
  polyamide-6-1's CYD, elementary flows without a biosphere identity): its 135 market routes
  without an Atlas process are left out (cut-offs), and the summary takes 2882 lines and under
  200 MB. In the default variant 33 of the 135 routes have a stand-in (ammonia, ethylene,
  hydrogen, methanol, propylene, soda ash, sulfuric acid); the routes of chlorine, cement
  clinker, crude steel, ethanol, PVC, titanium dioxide and wood pulp, whose products have no
  entry, are cut-offs there too until an entry or an Atlas process exists.
- The installer gains a database lookup for site exchanges (`bw2data`'s `ActivityDataset`, by
  name); with another bw2data layout it skips the fallback and the exchange is matched as before.
- `RME` is M49 Western Asia with Iran (decision 1); Egypt stays in `RAF` (Africa). A market
  statistic of another grouping states its area (`statistic.area`, ADR 0047) as before.

## Evidence

- Issue #1752 (child of #49); #1751 and ADR 0047 for the production mixes; #1750 for steam;
  #1754 for the regional export.
- `lci/regions.yaml`, `schemas/regions.schema.json`, `scripts/regions.py`; `scripts/markets.py`
  (`candidates`, `anywhere`, `choose`, the region check in `load`); `scripts/build_lci.py`
  (`Linker.regional_markets`, `link_atlas`, `regional_summary`, the `atlas regions` metadata);
  `python/cheme_as_code_lci/install.py` (`region_chain`, `resolve_region`, `_relocate`,
  `_site_version`, `_background_sites`, `_yield_pin`, `AtlasLink`, `InstallReport.regional`) and
  `unallocated.py`; `exported_energy` and `_pin_fixed` in `build_lci.py`; the `regional.fixed`
  overrides in `processes/*/lca/mappings.yaml`.
- Tests: `tests/test_regions.py` (the file, the rule, its copy in the installer, the build's
  fields), `tests/test_lci_brightway.py`
  (`test_a_chain_installed_for_a_region_links_its_markets_and_reports_each_fallback`, the
  acceptance of #1752 on a three-step fixture chain; `test_a_site_input_the_background_lacks_falls_back_up_the_hierarchy`),
  `tests/test_markets.py` and `tests/test_production_mixes.py` (the hierarchy in `choose`).
- Docs: [Regionalisation](../regionalisation.md) sections 2, 4 and 7, [Markets](../markets.md)
  (Chaining), `lci/README.md` (Import), `python/README.md`.
