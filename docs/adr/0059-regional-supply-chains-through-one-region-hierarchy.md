# 0059. Resolve every regional link through one region hierarchy; install a whole chain for one region and report each fallback

- **Status:** Proposed, 2026-12-13
- **Deciders:** the maintainer (asked for reasonable decisions on #1752); drafted by an agent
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
   `RER`), `RAS` (M49 Asia), `RME` (M49 Western Asia, under `RAS`), `RAF` (M49 Africa), `RNA`
   (M49 Northern America), `RLA` (M49 Latin America and the Caribbean), `OCE` (M49 Oceania),
   `GLO`. Membership is taken in our own form from the UN M49 standard (open), the EU members from
   the EU's list; departures are noted in the file (Cyprus under `EU`; Taiwan, not in M49, under
   `RAS`; Antarctica directly under `GLO`). A subdivision (`CA-BC`) takes its country. The load
   checks the schema, a country in one region only, parents that exist and no cycle.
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
5. **Pins stay pinned.** An input pinned to a plant (`link.dataset`, a design's choice of
   supplier, or an integrated site's own plant, docs/markets.md) keeps its plant in every region;
   the plant is installed for X like every other. The report names the market of X's chain it
   bypasses. `prefer_atlas="plant"` and `pin=` work as before.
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
8. **No invented shares.** A region gets a market only where a statistic gives its route shares
   (ADR 0047). Where none exists the input falls back up the hierarchy, and the report says so.

## Consequences

- The default build is unchanged apart from the added fields (`atlas markets`, `atlas market
  fallback`, the `atlas regions` metadata, `atlas_links[].region`, `regions`): no dataset of the
  library sits in a country whose region has a market the old rule missed. The open build is
  unchanged too. A consumer located in a country now takes its world region's market before
  `GLO` (FR takes `RER`, JP takes `RAS`), which changes links as soon as such a consumer and
  market meet.
- An installed database is one region. Two regions in one study need two installs (two
  database names) or the regional export (#1754).
- **Data that is missing.** On `main` (2026-12-13) the core chains have few regional markets to
  link: installed for CN, PTA's 102 Atlas inputs down its chain take 0 markets of CN, 17 fall
  back to `GLO` (demineralised water, which has only a `GLO` market, and ammonia, whose CN
  market is planned) and 85 are
  plants, nearly all pinned. The pins bypass the CN markets that do exist (methanol, chlorine,
  sulfuric acid) and the `GLO` hydrogen market. Production mixes per region are still missing
  for the PTA chain's own intermediates (p-xylene, mixed xylenes, reformate, acetic acid,
  iodomethane, hydrogen bromide, sodium hydroxide) and for demineralised water and the CN
  hydrogen market (planned: its coal route has no Atlas process). Over the whole library, 243 of
  598 pinned inputs pass a market of their consumer's chain (`regions.links`). Whether a pin that
  only names "the Atlas producer" should yield to the region's market in a relocated install is
  left to the maintainer.
- The installer gains a database lookup for site exchanges (`bw2data`'s `ActivityDataset`, by
  name); with another bw2data layout it skips the fallback and the exchange is matched as before.
- `RME` follows M49 Western Asia: Iran (Southern Asia) and Egypt (Africa) are not in it; a market
  statistic of another grouping states its area (`statistic.area`, ADR 0047) as before.

## Evidence

- Issue #1752 (child of #49); #1751 and ADR 0047 for the production mixes; #1750 for steam;
  #1754 for the regional export.
- `lci/regions.yaml`, `schemas/regions.schema.json`, `scripts/regions.py`; `scripts/markets.py`
  (`candidates`, `anywhere`, `choose`, the region check in `load`); `scripts/build_lci.py`
  (`Linker.regional_markets`, `link_atlas`, `regional_summary`, the `atlas regions` metadata);
  `python/cheme_as_code_lci/install.py` (`region_chain`, `resolve_region`, `_relocate`,
  `_site_version`, `_background_sites`, `AtlasLink`, `InstallReport.regional`) and
  `unallocated.py`.
- Tests: `tests/test_regions.py` (the file, the rule, its copy in the installer, the build's
  fields), `tests/test_lci_brightway.py`
  (`test_a_chain_installed_for_a_region_links_its_markets_and_reports_each_fallback`, the
  acceptance of #1752 on a three-step fixture chain; `test_a_site_input_the_background_lacks_falls_back_up_the_hierarchy`),
  `tests/test_markets.py` and `tests/test_production_mixes.py` (the hierarchy in `choose`).
- Docs: [Regionalisation](../regionalisation.md) sections 2, 4 and 7, [Markets](../markets.md)
  (Chaining), `lci/README.md` (Import), `python/README.md`.
