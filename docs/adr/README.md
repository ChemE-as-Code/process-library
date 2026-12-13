# Architecture decision records

These records explain **why the process library is built the way it is**. An Architecture
Decision Record (ADR) records one decision about the library's **structure, file formats and
schemas, and build pipelines** (the Atlas catalog, the LCI database, publication and releases):
its context, the decision, and its consequences, including the negative ones.

They are not the place for engineering decisions about a plant. **Each process's engineering
decisions live in its own `DESIGN.md`** (`processes/<id>/DESIGN.md`, numbered D-NNN), next to
the files they govern. An ADR may cite a D-NNN; it does not repeat it. Decisions about
ChemE-as-Code core (the `cheme` tool, its dataset contracts) are recorded in core's own
`docs/adr`.

## Status

- **Proposed**: drafted and applied where noted, but awaiting the owner's (or an expert's)
  decision. The library's methodology and governance documents that are drafts are Proposed.
- **Accepted**: in force.
- **Superseded by NNNN** / **Deprecated**: kept for the record; never deleted.

ADRs 0002 to 0014 were written **retroactively** on 2026-10-25 from the repository history.
Their Status date is the date the decision reached `main` (the merge of its pull request), and
each cites the commits and pull requests that introduced it in its Evidence section.

## Adding an ADR

A change to the library structure, a schema, the LCI pipeline or the publication rules comes
with an ADR in the same pull request.

1. Copy [template.md](template.md) to `NNNN-kebab-title.md` with the next free number.
2. Fill in Status (normally Proposed until the pull request is merged), Context, Decision,
   Consequences and Evidence. Name the files that hold or enforce the rule.
3. Add it to the index below and to the `nav` of `mkdocs.yml` (the docs build is strict and
   warns about pages missing from the nav).
4. To reverse a decision, write a new ADR that supersedes it and set the old one's Status to
   "Superseded by NNNN". Do not rewrite an accepted ADR's decision.

## Index

| ADR | Decision | Status |
|---|---|---|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted, 2026-10-25 |
| [0002](0002-one-folder-per-process-single-source.md) | One folder per process; the library is the single source of the Atlas and its LCI database | Accepted, 2026-10-23 |
| [0003](0003-move-example-asu-into-processes-asu-1.md) | Turn example-asu into the library by moving the ASU to processes/asu-1 with its history | Accepted, 2026-10-23 |
| [0004](0004-process-manifest-and-entry-kinds.md) | process.yaml: an Atlas manifest with honest maturity, review and publication status | Accepted, 2026-10-23; partly superseded by 0036 (the default publication status) |
| [0005](0005-chemicals-registry-and-family-taxonomy.md) | Chemicals registry with slugs and grades; family taxonomy mapped to ISIC/NACE | Accepted, 2026-10-25 |
| [0006](0006-unallocated-datasets-allocated-at-build.md) | LCI data enters as unallocated datasets; the build allocates per co-product | Accepted, 2026-10-23 |
| [0007](0007-cut-off-system-model-and-allocation-hierarchy.md) | Attributional cut-off system model, substitution as a separate database, allocation hierarchy | **Proposed**, 2026-10-25 |
| [0008](0008-brightway-workbook-linked-by-name.md) | Brightway Excel workbook and installer, background linked by name, no licensed data | Accepted, 2026-10-23 |
| [0009](0009-ci-validates-every-plant-and-the-library.md) | CI validates every engineering project with cheme and builds the library | Accepted, 2026-10-23; extended by 0038 (the per-plant LCA check) |
| [0010](0010-public-and-preview-builds-fail-closed.md) | Preview and public builds; the public build fails closed | Accepted, 2026-10-23; partly superseded by 0036 (the default status and the separate publishing change) |
| [0011](0011-benchmark-registry-with-cited-ranges.md) | Benchmark registry of KPIs with cited open reference ranges | Accepted, 2026-10-25 |
| [0012](0012-versioning-releases-and-dois.md) | Semantic versions; releases drafted by CI, decided by the owner | **Proposed**, 2026-10-25 |
| [0013](0013-licences-and-no-third-party-content.md) | MIT for code, CC BY 4.0 for data; never copy third-party content | Superseded by 0024 for the code licence, 2026-11-01 |
| [0014](0014-coverage-roadmap-as-a-plan.md) | Ranked coverage roadmap with planned tiers, a plan not a commitment | Accepted as a working plan, 2026-10-25 |
| [0015](0015-datapackage-documents-every-activity.md) | datapackage.json documents every exported activity; the Atlas renders it without LCI logic | **Proposed**, 2026-10-26 |
| [0016](0016-scenario-comparability-in-the-catalog.md) | Carry core's scenario comparability verdict and factor scope into the catalog | **Proposed**, 2026-10-26 |
| [0017](0017-recorded-check-of-background-mappings.md) | Verify background mappings by a recorded check against a licensed copy | **Proposed**, 2026-10-27 |
| [0018](0018-stored-benchmark-report-per-build.md) | Store each build's benchmark comparison as benchmarks.json | Accepted, 2026-10-28 |
| [0019](0019-process-development-tracking.md) | Process issues and Project workflow separate from evidence and maturity | **Proposed**, 2026-10-27 |
| [0020](0020-run-records-per-process.md) | Record each design run with its process, organised by run, kept out of publication | **Proposed**, 2026-10-27 |
| [0021](0021-design-maturity-calculation-maturity-review-status.md) | Name the three axes design maturity, calculation maturity and review status; labels only | **Proposed**, 2026-10-27 |
| [0022](0022-lci-gaps-for-unpublished-processes-and-per-process-mappings.md) | Report LCI mapping gaps of unpublished processes; keep a process's overrides with it | Accepted, 2026-10-28 |
| [0023](0023-reactions-in-the-catalog.md) | List the processes' reactions in the catalog as reactions.json, each reaction once | **Proposed**, 2026-10-30 |
| [0024](0024-agpl-for-code-skills-and-scripts.md) | AGPL for code, skills and scripts; MIT for the LCI data installer; CC BY 4.0 for data and designs | Accepted, 2026-11-01; the MIT licence of `python/` awaits the owner's confirmation |
| [0025](0025-skills-not-in-git.md) | Keep the agent skills out of git; a person installs them with `cheme skills update` | **Proposed**, 2026-11-01 |
| [0026](0026-public-processes-may-be-preliminary.md) | Public processes may carry LCI mapping gaps, marked preliminary | Accepted, 2026-11-01 |
| [0027](0027-balance-scripts-reproduce-the-flowsheet.md) | Balance scripts write the values the flowsheet cites; CI re-runs them and compares | **Proposed**, 2026-10-31 |
| [0028](0028-registry-covers-main-products-and-feeds.md) | Register every process's main product and feeds with verified identities; label functional units by product name | **Accepted**, 2026-10-31 |
| [0029](0029-no-total-when-every-contribution-is-a-gap.md) | Give no total, with the reason, when every contribution to a category is a gap | **Proposed**, 2026-10-30 |
| [0030](0030-reference-reproduction-benchmarks.md) | Keep reference reproductions in benchmarks/reproductions/, tolerances committed before the run | Accepted, 2026-11-06 |
| [0031](0031-case-studies-reproduction-plus-design-extension.md) | A case study is a reference reproduction plus one labelled design extension, rerun by one command | Accepted, 2026-11-06 |
| [0032](0032-measured-series-as-design-inputs.md) | A process may use measured series from a pinned dataset; reproduction results stay held out | Accepted, 2026-11-06 |
| [0033](0033-engineering-regeneration-tests-own-ci-job.md) | A process's regeneration test runs in its own CI job, marked `engineering` | Accepted, 2026-11-06 |
| [0034](0034-design-case-lci-datasets.md) | An engineering project may export a design case's own LCI dataset beside its study's | Accepted, 2026-11-06 |
| [0035](0035-batch-processes-on-a-dedicated-train.md) | A batch process folder describes a dedicated train; campaigns on a multipurpose plant are out of scope | **Proposed**, 2026-11-05 |
| [0036](0036-public-is-the-default-publication-status.md) | Public is the default publication status; the public build stays fail-closed | Accepted, 2026-11-06 |
| [0037](0037-package-property-values-are-single-facts.md) | Property values an open-source package computes from bundled coefficients (thermo's DIPPR_PERRY_8E, chemicals' CRC tables) are single facts with their source; no tables copied, no open-data claim | Accepted, 2026-11-06 |
| [0038](0038-ci-checks-each-plants-lca-files.md) | CI fails a plant whose LCA files are not current (`cheme assess lca --check` per plant) | **Proposed**, 2026-11-12 |
| [0039](0039-estimate-proxies-may-name-library-products.md) | An LCI proxy may name library products with an amount on a checked basis; a dedicated producer takes precedence and every proxied exchange is marked an estimate with a pedigree and DQR penalty | **Proposed**, 2026-11-12 |
| [0040](0040-functional-unit-named-from-the-main-product-note.md) | The catalog names a functional unit from a main product without an inventory key when its note starts with the key; partly supersedes 0028's label rule | **Proposed**, 2026-11-19 |
| [0041](0041-benchmark-constants-with-units-and-sources.md) | A benchmark binding may name constants with a unit and a source (a heating value, an enthalpy), used as `const:<name>`; added terms convert to a common unit | **Proposed**, 2026-11-19 |
| [0042](0042-an-output-never-links-to-a-supply.md) | A dataset output links only to a treatment entry (`treatment: true`) or a cut-off exclusion, never to a supply: an explicit mapping that does is an error, an inventory key that would is a reported gap | **Proposed**, 2026-12-03 |
| [0043](0043-a-dataset-link-may-count-a-component.md) | An exchange override's `dataset:` link may carry `content: {component, fraction}`: the fraction is checked against the product's stated composition and the link takes 1/fraction kg of the product per kg of the component | **Proposed**, 2026-12-03 |
| [0044](0044-generated-utility-datasets-keep-their-links.md) | A steam product counted in kg whose dataset states no `carrier` takes it from its registry grade (`grade_carrier`), and an input "taken from nature" is skipped as a released output is, so that a generated Tier 2 utility dataset keeps its operating range and water accounting | **Proposed**, 2026-12-03 |
| [0045](0045-deployment-records.md) | Real plants are recorded as sourced files per product or process (`deployments/`), every stated fact cited and confidence capped by the sources; the catalog writes `deployments.json` | Accepted, 2026-12-08 |
| [0046](0046-ci-checks-the-plants-a-change-can-affect-slowest-first.md) | CI validates only the plants a change can affect (a registry, data or test change none), the slowest plants first and in three parallel parts, and runs the tooling tests on all cores | Accepted, 2026-12-10 |
| [0047](0047-production-mixes-from-open-route-statistics.md) | A production mix takes its route shares from an open statistic (`statistic: {basis, year}`), not from a plant census; every route is named with its sourced share, a route without an Atlas process is a proxy (an estimate) or a gap (exported unlinked), shares are never renormalised, and `datapackage.json` reports per market the share covered by Atlas processes, proxies and gaps; amended: world-region codes with the area stated, and a market of a substance takes a supplier's single grade | **Proposed**, 2026-12-12 |
| [0048](0048-chilled-water-is-a-treatment-entry-with-an-operating-range.md) | `chilled-water` is a treatment entry (heat to chilled water is a service, as heat to cooling water) whose background proxy is the library chiller; a shared technosphere entry may state an operating range as a `carrier`, and an exchange outside it is a gap (implicit link) or an error (override) | **Proposed**, 2026-12-12 |
| [0049](0049-cold-levels-link-the-closest-serving-refrigeration-utility.md) | A cold treatment entry may list colder `levels` (`chilled-water`: ice water at 1 degC, brine at -15 and -30 degC, one ammonia refrigeration utility each); an exchange links the level with the warmest supply at or below its temperature, in the background and in the Atlas, where producers of other levels do not compete | **Proposed**, 2026-12-12 |
| [0050](0050-an-estimate-proxy-may-state-co-products-and-allocate.md) | An estimate proxy may state its route's co-products (`coproducts`, kg per kg) with an `allocation`: the route's inputs make up 1 kg plus the co-products, and the build gives the proxy its share by the hierarchy's step 3 (economic above a price ratio of 5, else mass; mass without prices; another method only with a `deviation`); the proxy stays one product, the allocation is shown on it | **Proposed**, 2026-12-12 |
| [0051](0051-library-tooling-changes-check-no-plant.md) | A change to library tooling that no plant job reads (the library scripts listed in `ci_scope.py`, the JSON schemas, `python/`) checks no plant, balance script or engineering test; a change to the balance checker checks every process's balance scripts only; a test parses `validate.yml` and fails when a plant job reads a listed path; amends 0046 | **Proposed**, 2026-12-12 |
| [0052](0052-open-background-profile-as-a-build-variant.md) | The open background profile is a build variant (`--background open`, database `<name>-open`, cut-off only): each technosphere entry may name an `open:` target (an Atlas market or product, a proxy, or an open background activity of `lci/open/*.yaml` with its data quality, per location for a site entry with a stated fallback), linked at build time; an entry without one is a gap of link `open`, never an automatically picked Atlas producer; `--strict` fails on those in the variant; `install()` takes it with no background; amended: an `atlas:` target with no market and several producing processes is a gap until pinned with `dataset:`; `CC-BY-SA-4.0` removed from the source licence allow-list (ADR 0062) | **Proposed**, 2026-12-12 |
| [0053](0053-elementary-flows-by-compartment-and-cas-and-per-exchange.md) | A `biosphere:` entry may be keyed by receiving compartment and CAS number (`air:79-10-7`), matched only for an exchange that states both; an exchange override may name the entry (`biosphere:`), checked against the compartment, CAS number and origin the exchange states; a component-id entry of another compartment than the stated one does not apply; an exchange of amount exactly 0 (calculated or given) without a flow identity or mapping is a declared zero, an advisory, not a gap | **Proposed**, 2026-12-13 |
| [0054](0054-wastes-link-by-their-route-to-treatment-or-recovery.md) | A waste or vent links by the route its dataset states first: energy or material recovery to the cut-off exclusions `energy-recovery` and `material-recovery`, thermal treatment to `incineration-cNN` or `thermal-oxidation-cNN` at the level of its fossil carbon (its CO2 counted in the open profile), a flare to the `flare-gas` utility, landfill to inert or `hazardous-waste-landfill`, effluents to `wastewater`; no recovery credit in the substitution variant yet | **Proposed**, 2026-12-13 |
| [0055](0055-emissions-without-a-flow-of-their-own-count-as-nmvoc-products-or-size-classes.md) | An organic emission without a biosphere3 air flow of its own counts by mass as NMVOC (volatile at 293.15 K or in the gas phase where it is released); an inorganic one as the products it forms in moist air (`basis: reaction`) or as its element or ion (`basis: element`); dust of unknown size splits into the three biosphere3 size classes by a cited US EPA AP-42 distribution of the same kind of source and control device (`basis: size`); an entry may list `with` flows and `subcompartments`; dust without a stated compartment is named to air, unspecified, by a process override | **Proposed**, 2026-12-13 |
| [0056](0056-exported-steam-by-exergy-and-outputs-that-are-not-products.md) | Exported steam is a co-product allocated by exergy in the study and the database (`rule: physical-exergy`; the steam's Carnot exergy, each product's standard chemical exergy from its composition) and carries no `inventory_key`; an output released unchanged is a `pass_through` override, a flow inside one plant whose burden other exchanges count is `internal` (`counted_by`), a combustion booked as a technosphere exchange links to an emission proxy (`proxies.*.emissions`), a vent that is an emission is fixed in the study, a by-product sold for use is `material-recovery` | **Proposed**, 2026-12-13 |
| [0058](0058-steam-and-heat-follow-the-site-in-the-open-profile.md) | The open profile's steam follows the site: an `open:` target may say `site: true` on an entry whose licensed activity is fixed (`heat-from-steam` stays `RER` in the default build); per-country steam markets (`lci/open/steam.yaml`) weight the library's gas boiler and open coal, fuel oil and wood boilers (`steam-boilers.yaml`) by the fuel mix of industrial heat from Eurostat, US EIA MECS and IEO (public domain), `GLO` the fallback; gas CHP not modelled | **Proposed**, 2026-12-13 |
| [0059](0059-regional-supply-chains-through-one-region-hierarchy.md) | Every regional link resolves through one region hierarchy (`lci/regions.yaml`, from UN M49: country -> region -> GLO): Atlas markets (then RER, then the only market), open and background site activities; the build names each input's regional markets, `install(location=X)` links every Atlas input to X's market along the hierarchy so that one install is one region down the chain, a pin yields to that market unless fixed for a technical reason (`regional.fixed`), exported energy is never an automatic grid supplier, a market route without an Atlas process installs to its background stand-in or as a reported cut-off, and the build and the installer report per link the region requested and used and every fallback with its reason, with a chain-level share (`InstallReport.regional`) | **Proposed**, 2026-12-13 |
| [0060](0060-an-open-elementary-flow-list-and-method-for-the-open-background.md) | The open background variant exports its elementary flows under US EPA FEDEFL 1.4.0 identities (MIT), through the library's crosswalk `lci/flows/fedefl-crosswalk.yaml` (per biosphere3 UUID, exact or near with a reason, unit factors) that both builds carry; it carries an IPCC AR6 GWP100/GWP20 method (`lci/methods/ipcc-ar6-gwp.yaml`, biogenic 0/0, each factor with its table) installed as Brightway methods; `flows="biosphere3"` links the open technosphere to biosphere3 instead; EF 3.1 not used (licence not verified) | **Proposed**, 2026-12-13 |
| [0061](0061-a-process-flow-may-name-its-chemical-per-design-case.md) | A `process.yaml` flow may carry `case: <design case>`: it names the chemical of its inventory key in that case's own dataset only, so a one-flowsheet plant whose cases make different products (acrylate-esters-1) exports each case's dataset under its own product; the flow without `case` is the default of the study and the other cases | **Proposed**, 2026-12-13 |
| [0062](0062-an-input-output-backstop-for-the-open-background.md) | The open variant takes input-output estimates as a labelled backstop: an open activity with an `input_output` block (model, sector, region, currency with its price year, price per unit; no inputs, `screening` only), named by `open: {io: <id>}` and never by `activity:`; only models of `IO_MODELS` (USEEIO, public domain; EXIOBASE and BONSAI not, by licence); `CC-BY-SA-4.0` removed from the source allow-list of ADR 0052; an `io:` target whose `chemical` the build makes is a gap (a process dataset always wins); every linked exchange says it is a low-resolution sector average, and `datapackage.json` `background.input_output` counts them per activity; no IO data yet (#1812) | **Proposed**, 2026-12-13 |
| [0063](0063-every-open-activity-is-published-in-the-open-variant.md) | The open variant exports every activity of `lci/open/*.yaml`, also one no exchange reaches (a #1811 standalone screening product); a standalone activity whose input has no open target fails the build; an id with several locations keeps its site entry; the data-quality mark of #1791 is, for now, the existing `data_quality` block (`screening`, reference year, geography, sources with licence) and nothing new; new activities go into topic files, generated ones from a committed factors file | **Proposed**, 2026-12-13 |
