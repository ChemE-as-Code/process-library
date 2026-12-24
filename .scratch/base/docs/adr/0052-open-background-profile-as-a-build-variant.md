# 0052. The open background profile is a build variant whose every input links inside the database

- **Status:** Proposed, 2026-12-12
- **Amended 2026-12-13:** an `atlas:` target with no market of its chemical and grade and more
  than one producing process is a gap naming those processes until the curator pins one with
  `dataset:` (decision 2). Found by a plausibility check: `naphtha` and `propylene` had silently
  taken the first producer by code (e-fuels-1's Fischer-Tropsch naphtha, ethylene-1's
  ethane-cracker propylene).
- **Amended 2026-12-13 (ADR 0062):** `CC-BY-SA-4.0` is removed from the source licence allow-list
  (decision 4). Values from a share-alike source would carry its share-alike condition into a
  database published under CC BY 4.0. No open activity used it.
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for #1755; the
  design choices 1 to 7 below were taken by the coordinating session and are recorded here)
- **Scope:** the LCI pipeline: `scripts/build_lci.py` (`--background open`,
  `load_open_background`, `Linker.open_chain`, `Linker.open_link`, `open_closure`,
  `open_background_activities`), `scripts/lci_activities.py` (activities of kind `open`), the
  shared mappings `lci/mappings.yaml` and their schema `schemas/lci-mappings.schema.json`
  (`technosphere.<id>.open`), the new file family `lci/open/*.yaml` with
  `schemas/lci-open-background.schema.json`, the installer `python/cheme_as_code_lci`
  (`install`, `install_multifunctional`) and the library job of `.github/workflows/validate.yml`.
  It adds a profile beside [ADR 0008](0008-brightway-workbook-linked-by-name.md) (background
  linked by name at install), which stays the default, and follows the variant pattern of
  [ADR 0007](0007-cut-off-system-model-and-allocation-hierarchy.md) (the substitution variant).

## Context

The Atlas LCI database is a foreground database. Its background inputs are linked at install
time, by name, to a licensed background the user holds (ADR 0008; 35 named activities in
`lci/mappings.yaml` `technosphere:` on 2026-12-11, ecoinvent 3.11 names). Screening, unit and
estimate proxies (`proxies:`, ADR 0039) are Atlas activities whose inputs are background
entries or library products; they cannot carry elementary flows. `prefer_atlas` links an input
another Atlas process makes to an Atlas market or plant, also at install time. Without a
licence nobody can compute a result. The tracker #1755 asks for an **open background profile**:
the same foreground, computable without licensed data, with ecoinvent kept as the profile for
those who have it (`docs/background.md`, provider profiles of core#14).

Forces:

- **The default build must not move.** The Atlas site, the releases and every consumer read the
  default database; the open profile is work in progress (#1756 to #1761) and will have many
  gaps for months.
- **One database must never mix two backgrounds**, as it must never mix two system models
  (ADR 0007): a study that links part of its inputs to ecoinvent and part to open datasets has
  no defined background.
- **Licences.** An open dataset must be built from open sources only. A value read off a
  licensed result (an ecoinvent score used to "calibrate" a Tier-0 estimate) would carry the
  licence into a CC BY 4.0 file (CLAUDE.md, Sources and licences).
- **The site.** Electricity and natural gas (`location: site`) follow `install(location=...)`
  today: the installer replaces the location of every exchange marked `atlas location rule:
  site` and matches the background by name at that location. An open grid mix exists per country
  only where someone built one.
- **Automatic Atlas links are not open targets.** With `prefer_atlas`, 173 of the 175
  `electricity` exchanges of the library get iron-steel-1's exported surplus electricity (a plant
  gate, no market) as their Atlas alternative; under a licensed background the user decides at
  install, under the open profile nobody would.

Options considered:

1. **An install option** (`install(profile="open")`, the workbook carrying both targets). The
   workbook would hold a second set of linking columns per exchange, open background activities
   would have to be in the default database (or a second file installed beside it), and the
   default build's bytes would change with every open target added. A partly open install would
   be one call away. Rejected.
2. **Open datasets as library processes** (`processes/<id>/`, as `docs/background.md` first
   sketched). A grid mix per country or a lorry per tonne-kilometre is not a process design:
   it has no flowsheet, no study and no design maturity, and a manifest per country would swamp
   the catalog. Atlas processes and markets stay targets (option 3 links them); the Tier-0 and
   statistics-based activities get their own small file family. Rejected for those.
3. **This design**: a build variant with its own database name, an `open:` target per
   technosphere entry, open background activities in `lci/open/*.yaml`, linked at build time.

## Decision

1. **A build variant, not an install option.** `scripts/build_lci.py --background open` builds a
   separate database `cheme-as-code-atlas-<version>-open` (as `--system-model substitution`
   builds `-substitution`). It is built with the cut-off system model only: `--background open
   --system-model substitution` is refused with the reason. The default build (no
   `--background`) is byte-identical to the build before this decision; `open:` targets and
   `lci/open/` files do not change it (`tests/test_build_lci.py`
   `test_open_targets_leave_the_default_build_unchanged`). The variant's `datapackage.json`
   records `system_model.default: false`, `brightway.default_background: null` and a
   `background` block (profile, open activities with their data quality, gap count, entries
   without a target); `index.json` records `background: open`; its openLCA process ids are those
   of a labelled variant, so it never overwrites the default in one openLCA database.
2. **`open:` per technosphere entry** (`schemas/lci-mappings.schema.json` `$defs/open_target`),
   beside `activity:` and with a `source`. Exactly one of:
   - `atlas: <chemical>[/<grade>]`: the Atlas market of that product at the entry's location
     (`markets.choose`, else GLO, RER), else its producer of that grade, the choice
     `install(prefer_atlas=True)` makes for an input of it. *Amended 2026-12-13:* when no market
     is exported and more than one current process (not deprecated, not a design case) makes the
     product, the target is a gap whose reason names those processes (`Linker.open_atlas_ambiguous`):
     taking the first by code let a producer added later redirect every consumer without review.
     The curator pins one plant with `dataset:` and says why in `source`;
   - `dataset: {path, product}` (with an optional `content`, ADR 0043): an explicit Atlas product;
   - `proxy: <id>`: an Atlas proxy of `proxies:` in the entry's unit (a screening, unit or
     estimate proxy; ADR 0039);
   - `activity: <id>`: an open background activity of `lci/open/*.yaml`; on an entry with
     `location: site` with a `fallback` location (decision 4). An entry with `location: site`
     takes this kind only: an Atlas activity, a dataset or a proxy has one location, so the
     install site would be ignored silently; the build refuses it.

   An entry that is itself a unit proxy (`proxy:`, such as `steam` -> `steam-mp`) has no
   `open:`: its proxy's inputs resolve under the open profile. In the open variant the target is
   the exchange's link at **build** time, inside the one database (`database` is the database's
   own name, `atlas link: open`, with the compatibility check of an Atlas target). There is no
   licensed background to fall back to, and **an entry is linked only to its explicit target**:
   the variant attaches no Atlas alternative (`atlas activity`), so neither the build nor
   `install(prefer_atlas=...)` links an automatically picked Atlas producer. Explicit links of a
   dataset stay what they are (an override's or the dataset's `dataset:`, and ADR 0039's rule
   that a library producer of an estimate proxy's chemical takes precedence). A dataset's own
   `link.activity` (a background activity by name) has no open target.
3. **Open background activities** live in `lci/open/*.yaml` (schema
   `cheme-as-code/lci-open-background/v1`, `schemas/lci-open-background.schema.json`). Each has
   an `id`, `name`, `reference_product`, `unit`, `location`, `inputs` (a technosphere entry by
   `use`, resolved under the open profile, or an Atlas product by `dataset`, each with an amount
   and a `source`), `emissions` and `resources` (an elementary flow by biosphere3 UUID with name,
   categories and unit, an amount and a `source`; an entry of `biosphere:` keyed by the UUID
   corrects name and categories, as for datasets), a `source` and a required `data_quality`
   block: `status` `screening` (a Tier-0 estimate, a single factor or a proxy) or `sourced`
   (built from cited data for this activity), the `sources` with their licence, the
   `reference_year` and the `geography`. A source's `licence` is one of an allow-list of open
   licences (`CC0-1.0`, `CC-BY-4.0`, `OGL-UK-3.0`, `MIT`, `public-domain` for a
   work such as the US Government's, `own-work` for what the library computes from its own open
   data, `cited-facts` for single facts and numbers from a work that is not openly licensed,
   such as an emission factor of the IPCC guidelines, used in our own form with the table cited
   as CLAUDE.md and ADR 0037 allow, never a copied table), with the reuse terms in words in `terms` where needed; another licence is added to the
   list by a decision, never by spelling it differently. They are exported in the open variant only, those an
   exchange reaches (through any chain), as ordinary activities with production +1 (a treatment
   service too: the consumer's positive amount is the service bought, as for the Atlas
   utilities), on a workbook sheet `open background`, with code `open:<id>`, or
   `open:<id>:<location>` for an activity that follows the site. **Never ecoinvent names, never
   values from a licensed database, and no open dataset may be calibrated against or derived
   from licensed results** (scores, contribution shares, ratios to an ecoinvent activity). A peer-reviewed result published under a licence on the allow-list (for example the metal
   figures of Nuss and Eckelman 2014, CC BY 4.0) may be used as published, cited, even when its
   authors computed it on a licensed database: it is their published result, not ours derived
   from one (maintainer decision, 2026-12-13); `terms` says so. The
   build refuses an open activity any of whose texts (name, sources, citations, notes, the source
   of each input and flow), or an `open:` target's source, names a licensed database or
   restricted terms (ecoinvent, GaBi, Sphera, thinkstep, proprietary, all rights reserved, EULA,
   non-commercial), even to deny using one: a tripwire, not a proof; the rule is the reviewer's.
   Every build reads and checks the files and targets: the schema; an id and location defined
   twice; versions of one id with another name, reference product or unit (the installer moves
   a site exchange between versions by location and code only); two open activities, or an open
   activity and an Atlas dataset or market, with one name, reference product, location and unit
   (the installer could not tell them apart); an input naming no entry; and every `open:` target
   naming an unknown activity, proxy, chemical or grade of the registry, or a path and product no
   library dataset has, another unit, an id with several locations from a fixed entry, or a site
   entry without a `fallback` among the id's locations. So a typo fails the default build too,
   never a silent gap of the variant. A target the build does not hold (a public build leaves
   unpublished processes out; no Atlas activity of the chemical) is a gap of the variant.
4. **Site location.** Several activities may share an id with different locations only when an
   entry with `location: site` names it; their codes are `open:<id>:<location>`. The exported
   exchange keeps `atlas location rule: site`, links the version at the build's
   `default_site_location` (else the `fallback`, with an advisory in the build log) and carries
   `atlas open fallback`. `install()`
   (and `install_multifunctional()`) replaces the location of a site exchange with
   `install(location=...)` as before, then takes the activity's version at that location, else
   the fallback, with a warning in the install report (`_site_version`). An open activity's own
   `use: electricity` input follows the site the same way. Every location of a site-following
   activity is exported, so the install can choose.
5. **Completeness.** In the open variant an exchange whose entry has no `open:` target, or
   whose chain reaches one without (a proxy's input, an open activity's input, a target not in
   the build), is a gap: exported unlinked with `atlas gap: unlinked, no open target: <chain>`,
   listed in that build's `lci/gaps.json` with link `open`, and its process is preliminary (ADR
   0026). A proxy or open activity with an incomplete chain is never exported partly: the
   consuming exchange is the gap. On a cycle of open activities (a grid mix using electricity
   for its losses), a gap anywhere on the cycle is a gap of every entry on it. A market's transport leg or route without an open target is
   exported unlinked as a gap of the market (`gaps.json` `open.markets`). `gaps.json` `open`
   counts these apart from the mapping gaps the default build has too (`mapping_gaps`) and
   names each entry without a target with the number of exchanges it leaves unlinked
   (`missing_targets`: per entry, so an exchange lacking two entries is counted under both, and
   the sum exceeds the count); the top-level `count` is every exchange exported unlinked, the
   markets' legs included; the build log prints the same. `--strict` fails on an exchange without
   an open target in the open variant; the other gaps stay as ADR 0026 has them. CI builds the
   open variant non-strict in the library job, after the other LCI builds, and prints the count
   (one step, no new job); strict follows once #1756 to #1761 are done. Elementary flows stay
   biosphere3 (the open flow list is #1790).
6. **Installer.** `install()` installs the open database (`atlas background profile: open` in
   its metadata) with no background database, against the biosphere only; it refuses another
   `background` than the untouched default, and `expect`. A database linked by name refuses
   `background=None`. The existing API and its defaults are unchanged.
7. **Seeds.** Two entries have open targets today, to prove the mechanism end to end:
   `ammonia` (the Atlas market `market:ammonia:RER`) and `nitrogen` (`market:nitrogen/lin:RER`,
   asu-1). `lci/open/` holds no activity yet: only real sourced datasets go there; the tests use
   a synthetic fixture (`tests/fixtures/open-background/fixture.yaml`). The remaining entries are
   the children of #1755.

## Consequences

- The default database, its install and its consumers are unchanged; the open variant can grow
  one entry at a time, and its gap count measures progress (on 2026-12-12: 1007 exchanges
  without an open target, 1004 of datasets and 3 market transport legs, beside the 845 mapping
  gaps of the default build; the open build takes about 15 s locally, as the default one).
- An open-variant result and a default one differ only in what the background entries link to,
  except where the default install links an Atlas alternative (`prefer_atlas`) that the open
  variant does not: such an exchange stays on its entry's open target (or is a gap). A
  comparison of the profiles (#1755) must state this, or give those entries an `atlas:` target.
- **"Linked" is not "complete".** An `atlas:` or `dataset:` target links an Atlas activity
  that may have gaps of its own (the seeds link `market:ammonia:RER` and
  `market:nitrogen/lin:RER`, whose road legs and suppliers' electricity have no open target
  yet). Those gaps are reported where they sit, at that market or process, not propagated to
  each consumer, so nothing is counted twice; a consumer's exchange counts as linked. The open
  variant is complete when its `gaps.json` `open.count` is zero, not when one process has no
  gap.
- The open variant has no install-time choice: no `prefer_atlas` alternative, no `pin`, no
  `prefer_atlas="plant"`. A study that wants another Atlas producer edits the mappings and
  rebuilds.
- Unit proxies such as `steam-mp`, `wastewater-kg` and `natural-gas-kg` serve both profiles:
  their background inputs (`heat-from-steam`, `wastewater-treatment`, `natural-gas-m3`) each need
  one `open:` target, not the proxy.
- An open activity's elementary flows are named by biosphere3 UUIDs (ecoinvent's elementary
  flow list as shipped with bw2io, BSD-3-Clause), so a result still needs biosphere3 and a
  method keyed to it until #1790.
- The data-quality block is per activity; the share of a foreground dataset's result resting on
  screening activities (#1791) is not computed yet.

## Open questions

- **`atlas:` targets follow the market choice of the build.** A new market file or a new
  producer can change what `atlas: <chemical>` links, silently. If that proves fragile, require
  an explicit market code or `dataset:` instead.
- **Fallback per entry, not per region.** A country without a grid version falls back to one
  stated location (e.g. `GLO`), not to its region (#1758 asks for a region fallback). A
  country-to-region table (#1752) could replace the single `fallback` later.
- **Exports of a site-following activity at every location** make the open database grow with
  each country added (one activity per country and voltage); acceptable at the size #1758
  plans (about 30 countries).
- **Strict switch.** Whether the switch to `--strict` in CI also requires zero mapping gaps
  (ADR 0026 lets them pass) is for the completeness check, #1789.

## Evidence

- `scripts/build_lci.py`: `BACKGROUNDS`, `OpenGap`, `LICENSED_SOURCES`, `load_open_background`,
  `check_open_targets`, `Linker.open_chain`,
  `Linker.open_link`, `open_closure`, `open_background_activities`, `build(..., background=)`,
  `--background`; `scripts/lci_activities.py` (`kind: open`).
- `schemas/lci-mappings.schema.json` (`$defs/open_target`), `schemas/lci-open-background.schema.json`.
- `python/cheme_as_code_lci/install.py` (`_open_profile`, `_site_version`),
  `python/cheme_as_code_lci/unallocated.py`.
- Tests: `tests/test_build_lci.py` (the open variant's links, explicit targets only, a proxy's
  chain, a gap on a cycle, a market leg's gap, the site fallback, the default and public builds
  unchanged by every kind of target, the checks of the files and targets),
  `tests/test_lci_brightway.py` (`test_open_variant_installs_without_a_background_and_follows_the_site`:
  installed with no background, scores at DE and with the GLO fallback for FR).
- `.github/workflows/validate.yml`, library job, step "LCI database (open background, report only)".
- Issues #1755 (tracker), #1756 to #1761, #1789, #1790, #1791; core#14 (provider profiles).
