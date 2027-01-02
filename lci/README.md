# Atlas LCI export for Brightway

The Process Atlas publishes its processes as one versioned **foreground database** for
[Brightway 2.5](https://docs.brightway.dev): a workbook in bw2io's Excel format that you import
into your own project and link to the background databases you are licensed for, in one call.

> **Bring your own ecoinvent.** The export contains only the Atlas's own foreground data.
> Background activities (electricity, steel, transport, ...) are referenced by name, reference
> product, unit and location; no ecoinvent data is shipped or needed to build it. You need your
> own licensed background database in the project you install into. Without a licence, build
> the [open background variant](#open-background-variant) (ADR 0052): incomplete while its
> open targets are being added.

## Citing

Cite the Process Atlas paper (in preparation, 2026), by Artur M. Schweidtmann and Jana M. Weber,
and the database version. It has no DOI yet. `datapackage.json` `citation` and each activity's
`citation` say the same.

## Import

```python
import bw2data as bd
from cheme_as_code_lci import install       # pip install ./python (cheme-as-code-lci)

bd.projects.set_current("my-lca")           # a project that already holds ecoinvent + biosphere
report = install(
    "cheme-as-code-atlas-0.1.0.xlsx",       # or the downloaded folder with index.json
    background="ecoinvent-3.11-cutoff",     # your background database's name
    location="FR",                          # the plant site: grid electricity and other site inputs
)
print(report.summary())

goxp = bd.get_node(database="cheme-as-code-atlas-0.1.0", code="asu-1:asu-1-500-t-d-gox:product:GOXP")
```

`install(path_or_version, background="ecoinvent-3.11-cutoff", biosphere=None, location=None,
prefer_atlas=True, overwrite=False, expect=None, pin=(), flows=None, methods=True, leave_out_gaps=False)`:

- runs `bw2io.ExcelImporter` and its standard strategies, then `match_database` against
  `background` (name, reference product, unit, location) and the biosphere (name, categories,
  unit); `biosphere` defaults to `biosphere3`, else the one `*biosphere` database in the project;
- `location` installs the database for one region (ADR 0059): it replaces the location of every
  input marked `atlas location rule: site` (where your background has no activity of that
  country, the first region up the hierarchy of `lci/regions.yaml` that it has, with a warning),
  and with `prefer_atlas` links every Atlas input to the market of that location, else of its
  regions up the hierarchy, else the plant gate, so that the whole chain is in the region.
  Without it the workbook's default site (`DE`) is used for the site inputs, the Atlas inputs keep
  the markets the build chose for each dataset's own location, and the report says so;
- `prefer_atlas=True` (or `"market"`) links an input that another Atlas process makes (e.g.
  liquid nitrogen from ASU-1) to the Atlas **market** of its grade instead of the background:
  delivered, with transport and losses ([markets](../docs/markets.md)). `prefer_atlas="plant"`
  links it to the plant gate instead, and `pin=["<activity code>", "<code>/<atlas key>"]` does so
  for single inputs; `False` keeps the background. Without a market of the grade the link goes to
  the plant;
- the report lists **every Atlas-to-Atlas link** (`report.atlas_links`: inputs, a market's
  suppliers, `link.dataset`) with the build's compatibility check (grade, unit, system model,
  allocation, boundary), for each input the region requested and used and the reason of a
  fallback (`requested`, `used`, `fallback`), the supply chains (`report.chains(limit=1000)`,
  the first paths; `report.chain_summary()`, per top activity the Atlas activities its chain
  reaches and its levels, which `summary()` prints instead of the paths when there are more than
  200) and, per
  activity, the chain-level share of regional inputs (`report.regional("<code>")`: regional,
  fallback, plant, with every fallback, every market a pinned input bypasses and every pin that
  yielded to the install region's market; a pin with `regional: {fixed: ...}`, `atlas pin fixed`
  in the workbook, keeps its plant, ADR 0059), prints the Atlas system model
  and methodology version, and warns (`report.warnings`) about an incompatible link, an unused
  pin, or a background that records another system model;
- links an elementary flow by its biosphere3 UUID (`atlas flow uuid`) when the biosphere
  database has a flow of that code and unit, else by name, categories and unit; writes the
  `atlas pedigree` scores as Brightway's `pedigree`;
- reports the database's **system model** and methodology version (`report.system_model`,
  `report.methodology_version`, in `summary()`), and lists deprecated activities with their
  successors (`report.superseded`);
- writes the database **only if every exchange is linked**; otherwise nothing is written and
  `report.unlinked` lists each exchange that found no partner (fix the name in your background
  or in `lci/mappings.yaml`; an `atlas gap` exchange has no mapping yet and is never linked). So
  a database with gaps, the current public one included, does not install this way until they are
  mapped; `lci/gaps.json` lists them. `leave_out_gaps=True` installs it anyway without those
  exchanges, as the EcoSpold2 archive and the results table leave them out: they count as nothing,
  so the activities that reach them score low, and `report.gaps_left_out` and `summary()` list them
  (ADR 0065). Nothing is dropped silently. The exception is a market's
  route without an Atlas process (`atlas key: route:<technology>`, ADR 0047): it links to the
  build's background stand-in (`atlas stand-in activity`, `... reference product`, `...
  location`: the product's own entry, default variant only), else it is left out of the market
  as a cut-off; `report.route_stand_ins` and `report.route_gaps` list them, and `summary()` counts
  them (ADR 0059);
- refuses to replace an existing database of the same name unless `overwrite=True`.

Without the helper, plain bw2io works too (`bi.ExcelImporter(path)`, `apply_strategies()`,
`match_database(...)`), but then site locations, Atlas links and treatment signs (below) are yours
to handle.

## What is in the download

| file | |
|---|---|
| `lci/cheme-as-code-atlas-<version>.xlsx` | the database `cheme-as-code-atlas-<version>`: an `about` sheet (skipped by the importer), a `database` sheet, one sheet per process, a `markets` sheet, a `proxies` sheet, an `elementary flows` sheet (the biosphere3-FEDEFL crosswalk, skipped by the importer; ADR 0060) and in the open variant a `method` sheet (IPCC AR6 GWP factors, skipped). Exchange columns beyond bw2io's: `atlas key`, `atlas flow uuid`, `atlas biosphere3 uuid` and `atlas biosphere3 factor` (open variant), `atlas split` (ADR 0055), `atlas pedigree`, `atlas carrier`, the linking fields, the regional markets of an Atlas input's product (`atlas markets`, `atlas market fallback`) and a pin kept in every region (`atlas pin fixed`, ADR 0059) and, for an exchange linked to an estimate proxy, `atlas proxy` and `atlas estimate` (ADR 0039); the `database` sheet holds the region hierarchy (`atlas regions`) |
| `lci/datapackage.json` | version, library commit, per process: title, design maturity, review status, data status (exchanges by provenance), factor status of the study, allocation and shares, functional unit, activities (each with its `chemical` slug and registry `grade`, null when none), and per dataset its `property_checks` and `benchmarks` (below) |
| | `activities`: one entry per exported activity (datasets, markets and proxies) with what its Atlas page `/lci/<code>/` shows: exchanges per unit of the reference product with unit, provenance, source, pedigree and lognormal, background link target by name or Atlas activity by code, elementary flows with biosphere3 UUID and compartment, the flowsheet `streams` an exchange derives from, `used_by`, header (geography, time, technology, classification with ISIC from the families and CPC/HS and CAS from the registry), allocation share, `closure` (or `not-assessed` with the reason), citation (the Process Atlas paper and the database version; DOI null), each database file that holds it with how to find it there (workbook and multifunctional JSON by code, or the dataset code of the unallocated form; openLCA JSON-LD by process id and member), a market's suppliers, shares, transport and losses with status and source (`market`, from `markets`), and `publication` (a market is public when all its suppliers are), and `supply_chain_quality` (Data quality rating, below). No impact values (ADR 0015, `scripts/lci_activities.py`) |
| `lci/benchmarks.json` | the stored benchmark report of the build: every KPI result (process, dataset, value, allocated value, status, reference, reason) and the counts by status, in total and per process ([benchmarks](../docs/benchmarks.md)) |
| `lci/cheme-as-code-atlas-<version>-olca-jsonld.zip` | the same database for **openLCA** (JSON-LD, olca-schema 2): one unallocated multi-output process per dataset with allocation factors (below); markets and proxies as single-output processes, the default provider of every exchange linked to them |
| `lci/cheme-as-code-atlas-<version>-multifunctional.json` | the **unallocated multi-output** datasets for Brightway's `multifunctional` package, with allocation properties (below); `install_multifunctional()` |
| `lci/cheme-as-code-atlas-<version>-ecospold2.zip` | the same activities in **EcoSpold 2** (ecoSpold02), ecoinvent's exchange format, for SimaPro, openLCA, bw2io and others: one `.spold` per activity in `datasets/`, the `MasterData/` they use, elementary flows by biosphere3 UUID in both variants (below, ADR 0065) |
| `lci/cheme-as-code-atlas-<version>-open-lcia-results.csv` | open variant only: the cradle-to-gate **IPCC AR6 GWP100 and GWP20** of every activity, computed by the build, with data-quality status, reference year, main sources and flags (below, ADR 0066) |
| `lci/gaps.json` | the mapping gaps (`cheme-as-code/lci-gaps/v1`): `preliminary`, the processes that have any, and per process each unlinked exchange with dataset, path, key, type, the link it lacks (`technosphere` or `biosphere`) and the reason; `count` 0 without gaps (Linking, below) |
| `lci/index.json` | what the Atlas site reads: file names, sizes, sha256, `format` and `format_version` of every file, activities per process, exported markets, caveats, system model, `gaps` per process and `preliminary` |
| `lci/changes.json`, `lci/CHANGES.md` | with `--previous`: the change report against the earlier build (below) |

Each `processes[].datasets[]` entry records `screening_definition`
(`direct-nonzero-technosphere-keys-v1`) and `screening_share` =
`screening_inputs` / `relevant_inputs` (zero if empty). Count nonzero direct technosphere
keys once across co-products, including gaps, markets and proxies. The numerator counts direct
proxies (including unit conversions) and open activities marked `screening`. In the default
variant only proxies enter the numerator. Both installers report `screening_shares` after
site and provider selection. See [ADR 0077](../docs/adr/0077-count-direct-screening-inputs.md).

`datapackage.json` also records the **system model** (`system_model`: id, label, methodology
document and version, the exchanges excluded under cut-off with their decisions, allocation
findings), the **markets** (every market of `markets/` with its status, suppliers and shares,
and each number with its status and source), the **Atlas links** (`atlas_links`: every
Atlas-to-Atlas link with its compatibility checks; an input's `region`: requested, used, the
reason of a fallback and its product's regional markets), the **regions** (`regions`: the
hierarchy of `lci/regions.yaml` with its source and how the inputs resolved, ADR 0059) and, per dataset, its **version**, `methodology_version`, `content_sha256`, `review`
record (`unreviewed` by default), `valid_until`, and the allocation with the rule of the
hierarchy that justifies it. These come from the dataset itself when it states them (core's
dataset contract v2, below); otherwise the build's methodology version and `0.1.0`. A dataset
also carries its `system_model` (null when it states none), its `data_quality` rating from
`lca/manifest.json` (below), a `documentation` block (uuid, geography, time, technology,
classification, production volume, data generator, as the dataset gives them) and, when it is
deprecated, `deprecated: true` and `superseded_by`.

Activity codes are stable: `<process>:<dataset>:<product key>` (e.g.
`asu-1:asu-1-500-t-d-gox:product:GOXP`), `market:<product>:<region>` (e.g.
`market:nitrogen/lin:RER`; a technology market adds `:<technology>`) and `proxy:<id>`.

## Modelling rules

The methodology is [docs/system-model.md](../docs/system-model.md) (methodology version in every
build); governance (versions, change reports, releases, review) is
[docs/governance.md](../docs/governance.md). Written into each activity's `comment` as well.

- **System model: attributional, cut-off** (`system_model: cutoff` in `lci/mappings.yaml`). The
  default build has no avoided-burden credits: an exchange that resolves to an id in
  `cutoff_exclusions:` (material recycling, energy recovery) is not exported, and its decision is
  written into the comment and `datapackage.json`; any negative technosphere amount fails the
  build; a proxy with a negative input outside `substitution:` fails to load.
- **Substitution variant.** `--system-model substitution` builds a separate database,
  `cheme-as-code-atlas-<version>-substitution`, that adds the credits of `substitution:`
  (technosphere entries and proxies). Never mix it with the cut-off database in one study.
- **Open background variant** (ADR 0052, [below](#open-background-variant)). `--background open`
  builds `cheme-as-code-atlas-<version>-open`, cut-off only, whose every input links inside the
  database: no licensed background. Never mix it with the default database in one study.
- **Source.** Core's unallocated LCI dataset of each process (`kind: lci_dataset`):
  `processes/<id>/lca/dataset.yaml` of a plantcode project (`cheme assess lca --write`), or
  hand-written `processes/<id>/lca/datasets/*.yaml` of a manifest-only process, and a design
  case's own dataset `lca/datasets/<dataset id>-<case>.yaml` of a project with a second computed
  design (`cheme assess lca --write --case <case>`, core ADR 0045). A case dataset's activities
  are named `<title>, case <case>`; the study's allocation and data quality apply to
  `lca/dataset.yaml` only, and a market or an Atlas link takes the study's dataset first
  ([ADR 0034](../docs/adr/0034-design-case-lci-datasets.md)). The builder
  reads `schema: cheme/lci_dataset/v2` and the v1 files (`cheme/lca/v1`,
  `plantcode/lca/v1`); `cheme migrate --write` rewrites a hand-written v1 dataset to v2.
- **Co-products.** One single-output activity per co-product, per 1 unit (kg) of it, allocated
  by the hierarchy of docs/system-model.md: a curated rule in `lci/mappings.yaml` `allocation:`
  first; else the study's (`lca/lca.yaml`) or the dataset's method if it is the WBCSD
  price-ratio choice (economic above a ratio of 5 of the prices per kg, else mass); else the
  method of the study or dataset with its `allocation.deviation` (core allows the field in both;
  the study's first), as rule `deviation` and no finding; else the price-ratio choice, with a
  finding; else the given method, with a finding. A curated `rule: deviation` in the mappings
  still works and wins over the study's. Findings are
  warnings (`--strict` fails). Proportional methods (mass, economic, energy, exergy, shares)
  only; substitution and `none` are refused. bw2io's Excel importer has no clean representation
  of the unallocated multi-output form, so the workbook holds the allocated activities; the
  multi-output form is in the openLCA and multifunctional files ([Other formats](#other-formats)).
- **Construction, maintenance, transport, end of life** are technosphere inputs per unit of
  product, already spread over the plant's life (hours x years) by core.
- **Amounts** are quantities of the linked activity's reference product, as in core's study. A
  link to a treatment activity (production -1, ecoinvent's convention for wastes) gets its sign
  flipped at install, so the result is the same.
- **Not exported:** free inputs (ambient air), outputs released to the environment (counted by
  their `emission:*` exchanges), and free pass-through emissions (below).
- **Uncertainty and pedigree:** an exchange with a lognormal `gsd2` gets Brightway's lognormal
  (type 2, `scale = ln(gsd2)/2`). An exchange without its own distribution gets the lognormal of
  its pedigree on its `basic_uncertainty` (required: the build refuses a pedigree without one; core fills it from its table by exchange type), `gsd2 = exp(sqrt(ln(basic)^2 +
  sum(ln(U_i)^2)))` with the empirically based factors of Ciroth et al. (2016), as core
  computes it. Normal, triangular and uniform distributions are not exported (a warning names
  the exchange; Brightway sees it as deterministic). The five scores are written in the `atlas pedigree` column (`r,c,t,g,f`);
  `install()` turns them into Brightway's `pedigree` field. The study's default distributions
  (`lca/lca.yaml` `uncertainty.defaults`) are not known to the dataset and are not applied, so
  a Monte Carlo in Brightway can differ from core's where a study default wins there.
- **Units.** Quantities are brought to one unit per kind before allocation: g and t to kg, MWh to
  kWh, GJ to MJ, km to m, L to m3; m2*a (land occupation) becomes `square meter-year` and kBq
  `kilo Becquerel`, biosphere3's units. Gas volumes at a reference state keep their unit
  (`Nm3` is bw2io's `normal cubic meter`, `Sm3` its `standard cubic meter`; biosphere3 counts
  `Gas, natural` in Sm3), without conversion between the two. Item-time (`ea*h`, `ea*a`) has no
  Brightway unit: the build refuses it with the reason (state the amount as items). An amount is never converted to a unit the linked
  activity does not count in: a mapping in kWh refuses an exchange in MJ.
- **Carriers and product state.** A `carrier` (kind, temperature, pressure, level, LHV) is
  written in the exchange's `atlas carrier` column and a product's `state` (phase, pressure,
  purity, grade) in the activity's `atlas product state` and its comment, and in
  `datapackage.json` activities. They document the exchange; the background link is still chosen
  by the mapping (a steam or heat carrier does not yet pick a different activity).
- **Reference product.** A product whose flow has a grade in the chemicals registry
  (`chemical: <slug>/<grade>` in `process.yaml`, or the registry's `flow_grades`) is named after
  the grade: ASU-1's `Oxygen, GOX to pipeline` is now `Oxygen, gaseous, >= 99.5 mol%, 30 barg`.
  Without a grade it is the substance's name with the exchange title, as before. Activity codes do
  not change, so match on the code, not on the name. An input whose grade another Atlas process
  makes prefers that producer.
- **Markets** ([docs/markets.md](../docs/markets.md)): `markets/<substance>.yaml` gives per
  product and region the Atlas producers weighted by production volume (or sourced shares), the
  transport legs (ton kilometer of a `lci/mappings.yaml` entry) and the losses on the way, each
  number with its status (cited, calculated, assumed) and source. They are activities of the
  same database. An Atlas input links to the market of its grade by default, with the plant
  beside it for pinning; a producer of another grade is refused; a link at a plant gate because
  no market exists is a warning. ASU-1 supplies the first four: LOX and LIN by cryogenic road
  tanker with boil-off and transfer losses, GOX and GAN by pipeline; argon markets are planned.
- **Property checks.** Each product's study `exergy` and `energy` (per kg) are compared with its
  grade's (else its substance's) registry `exergy` and `lhv`. `datapackage.json` records each as
  `match`, `mismatch`, `overridden` (a `properties_reason` in `lci/mappings.yaml`) or
  `unchecked` (no registry value, or a product not counted in kg). A mismatch over 2 % is a
  warning, so it fails `--strict` ([registry rules](https://github.com/ChemE-as-Code/process-library/blob/main/docs/registry.md), "Study properties against the registry").
- **Benchmarks.** Each dataset's KPIs of the benchmark registry (`benchmarks/<family>.yaml`,
  e.g. ASU-1's specific power per t GOX) are recorded in `datapackage.json` with their value,
  allocated value, status (`inside`, `outside`, `explained`, `no-reference`, `unchecked`) and
  reference. A value outside its range without an `out_of_range_reason` is a warning, so it fails
  `--strict`. A public process with fewer than two KPIs is a warning that does not fail it
  (ADR 0026) ([benchmarks](https://github.com/ChemE-as-Code/process-library/blob/main/docs/benchmarks.md)).

## Linking (`lci/mappings.yaml`)

Curated, library level, schema `schemas/lci-mappings.schema.json`: the shared vocabulary
(technosphere entries by chemical or utility slug or factor id, proxies, biosphere identities,
pass-through decisions, cut-off exclusions, the substitution variant, allocation). A process's
own overrides live with it in `processes/<id>/lca/mappings.yaml` (schema
`schemas/lci-process-mappings.schema.json`): `exchanges:` keyed by the dataset's exchange key
(`<kind>:<id>`), each entry `use`s a technosphere entry, gives the exchange's `chemical` slug,
a `dataset` (an Atlas producer, `{path, product}`, for an input the background vocabulary does not
hold), `atlas: false`, a `properties_reason`, or for an emission or a resource a `biosphere` entry (ADR 0053). The build merges them; the same exchange overridden in
`lci/mappings.yaml` (`"<id>/<key>"`) too is an error (ADR 0022). Per exchange: an override, else
the dataset exchange's own `link` (a Brightway activity, biosphere flow or another Atlas
dataset), else its chemical slug, else its `link.factor` id, in `technosphere:`.

**A component of an Atlas product** (ADR 0043). A `dataset` override links kg for kg. When the
exchange counts one component of a product that is a mixture (a plant counts pure CaO, lime-1
sells quicklime with 93.6 wt% CaO), the override adds `content: {component, fraction}`: the
component as the product's composition names it and its mass fraction there. The build checks
the fraction against the composition the product exchange states (within 0.0001; a component it
does not state, or a product without a composition, is refused), checks that the consumer's own
stated composition, if any, is that component alone, and exports 1/fraction kg of the product per
kg the exchange counts, with the column `atlas content` (and `datapackage.json` `atlas.content`)
saying so. An error otherwise, in every build. The factor acts in this build only: the
consumer's own `lca/dataset.yaml` (core) keeps its amount of the component.

A missing mapping (no technosphere mapping, or an emission or resource without a biosphere
identity) is a **gap**, for every process and in every build, `--public` and `--strict` included
(ADR 0022, ADR 0026). The process's LCI is still built and marked **preliminary**: the exchange
is exported **unlinked** (amount and unit kept, no `database`, categories or Atlas alternative,
column `atlas gap` with the reason), never linked to a guess, dropped or zero-filled. An unlinked
exchange counts no burden, so a preliminary inventory is incomplete and any result from it is too
low by an unknown amount. A **declared zero** is not a gap (ADR 0053): an exchange of amount
exactly 0 with provenance `calculated` or `given` and no flow identity or mapping is left out of
the export, listed under "Not exported" in the activity's comment and as an advisory in the build
log; a zero assumed, estimated or without a provenance may be a placeholder and stays a gap.

How it is marked: the activity's `atlas gaps` count and `atlas preliminary`, `PRELIMINARY` and
`UNLINKED` comment lines, a line on the workbook's `about` sheet, `datapackage.json`
`processes[].preliminary`, `gap_count` and `gaps`, and `activities[].preliminary` and `gaps` (a
market is preliminary when a supplier is), `index.json` `preliminary`, `gaps` and each activity's
`preliminary`, `lci/gaps.json`, a caveat, the build report (`gap:` lines), and the catalog
(`catalog.json` `preliminary`, `gap_count` and the LCA headline's `preliminary`;
`processes/<id>.json` `preliminary`, `gap_count` and `lci_gaps`). The catalog's headline `value` is
null with `not_computed: true` where nothing was characterised, never 0. `publication`
stays a separate field: a public activity can be preliminary. `install()` reports a gap as
unlinked and writes nothing.

**Estimate proxies** (ADR 0039). A proxy of `proxies:` with a `basis` stands for a substance no
library process makes (`chemical`, a registry slug) by other products: background entries
(`use`) and **library products** (`dataset: {path, product}`), each with its amount per kg of the
proxy and, for a mixture, the `content` (component and mass fraction) that counts on the basis
(on a library product only: the schema refuses a content on a background entry, which states no
composition to check it against).
`basis: mass` and `basis: stoichiometric` (with its `reaction`) must sum to 1 kg per kg on the
basis, in kilogram throughout; `basis: non-mass` states its `basis_reason`. The build refuses a
mass that is not conserved and, once an exchange uses the proxy, a missing product, a content
whose component the product's composition does not state (or states with another fraction) and a
circular link (the proxy's products reaching back to an activity that consumes it). A library
producer of the proxy's `chemical` in the build always takes precedence, also over a proxy the
build refuses or cannot use: the exchange links it inside the Atlas and the build advises that
the proxy can go. Otherwise the exchange links the
proxy and is marked an **estimate**: columns `atlas proxy` and `atlas estimate`, the activity's
`atlas estimates` and an `ESTIMATE:` comment line, its further technological correlation pedigree
raised to at least 4 (the lognormal widens), `datapackage.json` `estimate` on the exchange,
`estimated` and `estimates` on the activity, the proxy's own `estimate` entry (preliminary when a
product it names is, preview unless all of them are public), and the dataset's `data_quality`
recomputed with the penalty (`proxy_penalty`, below). The proxy's library products are Atlas
links with their check (`atlas_links`, kind `proxy`). Each such exchange is listed per process
(`datapackage.json` `processes[].estimates`, `estimate_count`, `estimated`; `index.json`
`estimated` and `estimates`; an `ESTIMATED` caveat) and in the catalog (`estimated`,
`estimate_count`, `lci_estimates`), where the process stays `preliminary` even with no gap left.
`preliminary` in the LCI files keeps meaning gaps (install() links an estimate). A public build
that does not hold a product a proxy names leaves the exchange a gap, unless a producer is
linked. First use: chlorosulfonic acid for
p-toluenesulfonyl-chloride-1 (SO3 from the background, HCl from hydrogen-chloride-1).

Everything else stays an error or warning for every process: a unit mismatch with a mapping, an
override naming an unknown entry, dataset or `chemical`, an override key matching no exchange of a
loaded process, an uncurated free emission, a schema error. Without that key check, a mistyped
override would only show as a gap.

Emissions and resources (the `resource` exchange type of the v2 contract: water, CO2 in air,
land) are biosphere exchanges, identified by the **biosphere3 UUID** of the dataset exchange's
`flow:` identity, which core writes from its curated crosswalk
(`data/elementary-flows.yaml`, UUIDs read from ecoinvent's published elementary-exchange list as
shipped with bw2io, BSD-3-Clause). The identity's name, categories and unit are exported and
its `per_unit` converts an amount in kg (water is derived in kg and exported in m3, 0.001 m3/kg;
a model substance in kg is exported as another in kg, e.g. utility-wwtp's CH2O as COD at 32/30.026,
#695); an amount already in the list's unit (other than kg) is taken as it is. The
UUID goes in the `atlas flow uuid` column. `biosphere:` of the mappings is keyed by flow
identity too: an entry keyed by a UUID corrects the name and categories the dataset gives; an
entry keyed by component (`CO2/biogenic`, `CH4/fossil`, ...) serves a dataset without identities
(v1, hand-written), and its optional `flow.uuid` is exported the same way. An entry keyed by
receiving compartment and CAS number (`air:79-10-7`, optionally `/<origin>`) serves an exchange
that states both (`cas`, and `link.elementary`, whose compartment defaults to air), whatever its
component id is called in its process; an exchange without `link.elementary` states no
compartment and is not looked up by CAS. An exchange override may name the entry
(`biosphere: air:127-18-4`, with a `source`), checked against the compartment, CAS number and
origin the exchange states; an entry found by lookup whose compartment differs from the stated
one does not apply (ADR 0053). Order: identity, `link.biosphere`, the override's entry,
`<component>/<origin>`, `<component>`, `<compartment>:<CAS>/<origin>`, `<compartment>:<CAS>`.

**Emissions without a flow of their own** (ADR 0055). An entry may count an exchange as several
flows or at a factor, with a `basis`: `size` (dust of unknown size split into biosphere3's
< 2.5, 2.5-10 and > 10 um classes by a cited US EPA AP-42 distribution of the same kind of source
and control device; the factors sum to 1), `reaction` (a species that hydrolyses in moist air as
its products, by the stated `reaction`), `element` (a species as its element or ion by mass,
HBr as Bromine) or `volume` (water vapour counted in m3 of liquid water, biosphere3's unit of Water to air:
one flow, `factor` 0.001 m3 per kg, exported in cubic meter). The first flow is `flow` (with `factor`), the others are `with:` items. An entry
or `with` item may list `subcompartments:` (core's ids to the biosphere3 UUID of the same flow
there): an exchange that states one (`link.elementary.subcompartment`) takes that flow. Organic
species without a biosphere3 air flow are counted by mass as NMVOC (`air:<CAS>` entries). The
build exports one exchange per flow, all with the dataset exchange's key and each with the column
`atlas split` (`datapackage.json` `flow.split`) saying what it counts. Dust whose dataset states no
compartment is named to air by its process's override. `install()` links an
elementary flow by its code in the biosphere database first (when the unit agrees) and falls back
to name, categories and unit; the report counts both. EF 3.1 identities are not used here: core
records none yet (`uuid: null`).

Decisions for ASU-1:

- **Electricity:** market for electricity, high voltage, at the site's location: ASU-1 takes
  its power at 33 kV (D-036), which ecoinvent counts as high voltage (above 24 kV). Medium voltage
  stays the library default for a process that does not state its supply voltage.
- **Materials** as the dataset counts them: steel (low-alloyed, hot rolled), stainless (18/8),
  aluminium (primary ingot), concrete (m3), zeolite for the adsorbent, lubricating oil, lorry
  transport.
- **Screening proxies** where the dataset counts a flow in a unit ecoinvent has no activity for:
  cooling water as heat rejected (0.01 kWh electricity per kWh; kept on it until ASU-1 decides
  its cooling configuration, see Library utilities), pipe per m (20 kg steel), fittings
  per piece (15 kg steel), grating per m2 (30 kg steel), insulation per m2 (2 kg aluminium
  cladding; insulant not yet counted). The masses are assumptions chosen to be plausible and
  consistent with the example factors.
- **Allocation: exergy** (`allocation.asu-1`, rule `physical-exergy`): one separation, products
  in different thermodynamic states; the same method as the study (D-056).
- **End-of-life recycling: excluded under cut-off** (`cutoff_exclusions`): the steel and
  aluminium scrap leave burden-free, with no credit. The study's credits (-0.5 kg steel per kg
  steel scrap, -0.7 kg aluminium per kg aluminium scrap, ASSUMED) are proxies of the
  substitution variant only. `processes/asu-1/` is unchanged: its study keeps the credits for
  its own question.
- **Atmospheric pass-through** (N2, O2, Ar, H2O, and CO2 taken from the air and returned by the
  TSA): not exported, nor the air intake. Never as "Carbon dioxide, fossil" (that would add about
  2 kg CO2-eq/t GOX); writing both an "in air" resource and an emission is a net zero that LCIA
  methods do not all score as zero. Core's study treats them as free in the same way.

The background names follow ecoinvent 3.11 conventions. They are verified only by a recorded
check against a licensed copy (ADR 0017):

```sh
# in a Brightway project that holds the licensed background and its biosphere
uv run --with bw2data --with pyyaml --with jsonschema --with openpyxl scripts/check_mappings.py \
    --project my-lca --background ecoinvent-3.11-cutoff --version 3.11 \
    --checked-by "<name>" --site DE --site NL --write
```

It checks every `technosphere` and `substitution.technosphere` activity (name, reference product,
unit, location; a `location: site` once per `--site`) and every `biosphere` flow (UUID, else name
and categories), exactly as the installer matches them, and writes
`lci/mapping-checks/<date>-<database>.yaml` (schema `schemas/lci-mapping-check.schema.json`):
the database and version, the date, who checked, the sites, and every unmatched name with the
reason (and, for a wrong location, the locations at which the name exists). It holds our own
names only, no background data. The build reads the latest record and writes
`datapackage.json` `brightway.background_check` with `status`:

| status | meaning |
|---|---|
| `unchecked` | no record in `lci/mapping-checks/` |
| `failed` | the latest record lists unmatched names |
| `stale` | a checked name in `lci/mappings.yaml` changed (or was added) after the latest record |
| `verified` | every name matched, and none changed since |

Anything but `verified` is also listed in `index.json` `caveats`. An invalid record fails the
build. Flows that a dataset links by its own crosswalk UUID are not in the mappings, so this
check does not cover them; `install()` reports any that do not link.

## Open background variant

`build_lci.py --background open` (ADR 0052) builds the database `cheme-as-code-atlas-<version>-open`
for anyone without a licensed background ([background data](../docs/background.md), #1755). It
is a separate build, with the cut-off system model only (`--system-model substitution` is
refused); the default build does not change with anything below.

- **`open:` targets.** Each `technosphere:` entry of `lci/mappings.yaml` may name, beside its
  `activity:`, what it links to in this variant (schema `$defs/open_target`, with a `source`):
  `atlas: <chemical>[/<grade>]` (the Atlas market of the product at the entry's location, else
  GLO or RER, else its first producer: as `prefer_atlas` picks it), `dataset: {path, product}`
  (an explicit Atlas product, with an optional `content`, ADR 0043), `proxy: <id>` (an Atlas
  proxy in the entry's unit), `activity: <id>` (an open background activity, below) or `io: <id>`
  (an input-output estimate, below). A unit
  proxy entry (`steam`, `natural-gas`, `wastewater`, ...) has none: its proxy's inputs resolve
  under the open profile. Today `ammonia`, `nitrogen` (their Atlas markets), `lorry` and `diesel` (open background activities) have one.
- **Linked at build time, explicit targets only.** The target is the exchange's own link inside
  the database (`atlas link: open`, with the compatibility check of an Atlas target). No Atlas
  alternative is attached: an entry is never linked to a producer picked automatically (with
  `prefer_atlas` most electricity inputs would get a steel works' exported power). An override's
  or a dataset's own `dataset:` link stays, and so does ADR 0039's rule that a library producer of
  an estimate proxy's chemical replaces the proxy; a dataset's `link.activity` (a background
  activity by name) has no open target. A linked Atlas target may have gaps of its own (the
  seeds' markets have a road leg without an open target): they are counted at that market or
  process, not at each consumer.
- **Open background activities** (`lci/open/*.yaml`, schema
  `schemas/lci-open-background.schema.json`, `cheme-as-code/lci-open-background/v1`): `id`,
  `name`, `reference_product`, `unit`, `location`, `inputs` (`use` a technosphere entry, or a
  `dataset`), `emissions` and `resources` (biosphere3 UUID with name, categories and unit), an
  amount and a `source` per row, a `source`, and `data_quality`: `status` `screening` or
  `sourced`, `sources` with their licence (an allow-list: `CC0-1.0`, `CC-BY-4.0`,
  `OGL-UK-3.0`, `MIT`, `public-domain`, `own-work`, `cited-facts` for single numbers from a work that is not
  openly licensed, cited by table; the reuse terms in words in `terms`), `reference_year`, `geography`. Exported in this
  variant only, every one of them whether an exchange reaches it or not (ADR 0063: a standalone
  screening product of #1811 is published too; one whose input has no open target fails the build), on the sheet `open background` with code
  `open:<id>` and in `datapackage.json` (`activities` of kind `open`, `background.open_activities`
  with their data quality). Built from open data only: never a licensed database's names or
  values, and never calibrated against or derived from licensed results (a peer-reviewed result
  published under an open licence is used as published, cited, ADR 0052); an activity whose text
  names a licensed database (ecoinvent, GaBi, Sphera, ...), even to deny using it, is refused.
  Every build checks the files and the targets that name them: a typo in an id, a chemical, a
  grade or a dataset path fails the default build; versions of one id share name, reference
  product and unit; no two activities share name, reference product, location and unit. The files of `lci/open/` are listed below; the tests use a synthetic fixture.
- **Open grid electricity** (`lci/open/electricity.yaml`, generated by `scripts/open_electricity.py`;
  `--check` fails when it is stale). All 80 locations (78 countries, `EU` and `GLO`) have
  `electricity-lv`, `electricity-mv` and `electricity-hv` (2025, screening, with 2024 retained for QA, BW, DZ, VE, LA and BH).
  The corresponding mappings are `electricity-low-voltage`, `electricity` and `electricity-high-voltage`.
  The final fallback is `GLO`. Inputs: Ember's generation by source
  (`lci/open/sources/ember-generation.csv`, CC BY 4.0, extract of the columns used;
  `--extract` rebuilds it from the full file, pinned by sha256) and `lci/open/sources/electricity-factors.yaml`
  (every factor with its source: IPCC 2006 Table 2.2 combustion factors times the fuel input,
  AR5 Annex III upstream and life cycle medians, losses from Eurostat (EU members) and the US EIA international
  electricity data (all other locations, 2024, public domain), one third of the loss at
  transmission, ASSUMED). Net imports are ignored in phase 1. Germany is built from its 2024 energy
  balance instead (`scripts/open_electricity_balance.py`, `lci/open/sources/electricity-balance-2024.csv`,
  Eurostat, CC BY 4.0; `electricity-mv` and `-lv` are `sourced`, #3162).
- **Energy, water, air pollutants, nutrients and minerals** (#1813, #1818): `scripts/open_categories.py` with `lci/open/sources/category-factors.yaml`.
  The cooling water of power plants is the median of US plants (EIA, public domain): `scripts/open_cooling_water.py`, `lci/open/sources/cooling-water-2024.csv`.
  It adds energy resources, water withdrawal and evaporation, PM, SO2, NOx, NH3, NMVOC and CO,
  nitrate and phosphate to water, and the metals and minerals of the mines to every activity, in the hand-written files between marker comments (`--check` fails when one is stale; run it after changing an input or
  adding an activity) and inside the other generators (rerun them after changing a factor). The notes of each activity end
  with what it carries, what comes through its inputs and what is not modelled. Record: `docs/open-coverage.md` section 8.
- **Open natural gas per country** (`lci/open/natural-gas-country.yaml`, generated by
  `scripts/open_gas.py`; `--check` fails when it is stale). `natural-gas-supply` per location (the
  original 30 electricity countries and `EU`; `GLO` stays in `fuels-waste.yaml` as the fallback),
  2024, screening, climate change only, with fossil CO2 and fossil CH4 as elementary flows. Inputs:
  Climate TRACE country emissions of oil and gas production and transport (CC BY 4.0), the US EIA
  international data for dry gas production, consumption and trade (public domain) and Eurostat
  `nrg_ti_gas` import origins for the EU members (CC BY 4.0), as extracts of the columns used
  (`lci/open/sources/natural-gas-2024-extract.csv`, `natural-gas-eurostat-2024.csv`; `--extract`
  rebuilds them from the raw files, pinned by sha256) and `lci/open/sources/natural-gas-factors.yaml`.
  The energy split of Climate TRACE's combined oil and gas emissions between gas and oil and the
  origin mix outside the EU (export pool) are ASSUMED. The distribution to the low-pressure grid, LNG
  shipping and infrastructure are not counted; the GLO figure (DESNZ well-to-tank) counts up to the
  burner, so the two are not the same boundary.
- **Open crops per country** (`lci/open/crops.yaml`, generated by `scripts/open_crops.py`; `--check` fails when
  it is stale; #1815). Wheat, barley, paddy rice, soybeans, rapeseed, potatoes, sugar beet and sugar cane, 48 crop
  and country versions, each its own id (`wheat-grain-fr`), per kg at the farm gate, crop years around 2018, screening,
  **direct land-use change over 20 years included** as two rows marked `LUC` (biomass and soil carbon, ADR 0075;
  `lci/open/sources/crops-land-use-extract.csv`) and land occupation and transformation (m2) as resource flows. Inputs: FAOSTAT yields, residue nitrogen, rice methane and
  fertiliser products (CC BY 4.0) and fertiliser rates by crop (Ludemann et al. 2022, CC0), as the extract
  `lci/open/sources/crops-2018-extract.csv` (`--extract` rebuilds it from the raw files), and
  `lci/open/sources/crops-factors.yaml`, every factor with its source or ASSUMED. The field emissions are rows of
  their own, marked `FIELD`; straw is burden-free. Results and comparisons:
  [open-coverage.md](../docs/open-coverage.md), section 8. Electricity follows the install site, not the crop's country.
- **The other files of `lci/open/`** (#1755; all `screening`, read each activity's `source` and
  `data_quality` before use):
  - `electricity-renewable.yaml`: onshore wind electricity per kWh generated (`GLO`, the
    IPCC AR5 Annex III life cycle median, the same value as the grid mixes' wind share; no grid
    loss), the target of `electricity-wind-onshore`, a power purchase agreement (#117);
  - `steam.yaml` and `steam-boilers.yaml` (generated by `scripts/open_steam.py`, ADR 0058, #1750):
    `heat-from-steam` per MJ for each of 53 locations (EU members and the EU from Eurostat nrg_bal_c
    2024, the US from EIA MECS 2018 and its four census regions from MECS 2022, 11 countries, 3 regional tables applied to countries and the world
    (`GLO`, the fallback) from EIA IEO 2023), the library's gas boiler (processes/utility-steam-ng-boiler)
    and open boilers for hard coal, fuel oil and wood chips (`steam-boilers.yaml`, IPCC 2006 Table 2.3,
    efficiencies of Regulation (EU) 2015/2402, per kWh of heat) weighted by the fuel mix of industrial heat.
    The entry `heat-from-steam` follows the site through `open: {site: true, fallback: GLO}` although its
    licensed activity stays `RER`; the steam-mp and steam-heat-kwh proxies (the latter per kWh of condensing duty, ADR 0081) reach it, so steam follows
    `install(location=...)` in the open variant. No gas CHP, no distribution loss, climate change only;
  - `wastewater-treatment.yaml`: wastewater treatment per m3 through processes/utility-wwtp;
  - `lorry.yaml`: road diesel well-to-tank and the average HGV per tonne-kilometre (DESNZ 2026,
    OGL v3.0; attribution in `lci/open/NOTICE.md`);
  - `transport.yaml` and `lorry.yaml` share the site-dependent road freight id. With
    `install(location="US")`, use `lorry` for the average across all medium and heavy trucks
    as a proxy for combination trucks, `freight-rail` for diesel rail, `freight-inland-barge`
    for inland barge and `freight-pipeline-gas` for gas recompression. Each falls back to GLO.
    US rail uses EPA Hub 2025 Table 8 for 2022 freight. The other modes divide EPA fuel
    totals by BTS/FHWA FAF 5.4 work for 2022. Truck and barge use Hub CH4 and N2O per
    kg CO2 scaled to their distillate estimates. All three diesel modes use global diesel
    supply and European EMEP/EEA proxies for other exhaust flows (no NH3 for marine diesel).
    Pipeline uses site-specific gas supply and direct CO2 only.
    SmartWay carrier data are excluded because their
    public-domain status was unconfirmed.
  - `fuels-waste.yaml`: natural gas supply per m3 (`GLO`, the fallback of every site; the country
    versions are in `natural-gas-country.yaml`), heat from a natural gas furnace, lubricating oil (a fuel-supply figure
    used as a proxy of production) and inert landfill (DESNZ 2026);
  - `steel-feeds.yaml`: iron ore, pellets, hard coal (DESNZ 2026, OGL v3.0), steel scrap (cut-off), argon,
    ferroalloys (Nuss and Eckelman 2014, CC BY 4.0) and clay; mining, pelletising, scrap and argon energies
    are ASSUMED; no sea freight (#1755, #309);
  - `coke.yaml`: metallurgical coke per MJ (coking coal supply, DESNZ 2026, OGL v3.0; oven coal,
    underfiring, electricity and steam from the EU Iron and Steel BREF 2013, single figures as
    `cited-facts`; energy-allocated against the by-products coke oven gas, tar and benzole);
  - `chemicals-tier0.yaml`: Tier-0 route estimates from library products (KOH, R134a, rock salt and
    brine, liquid CO2, ferric chloride, sodium sulfite, SO3, zeolite adsorbent), the library's own work;
  - `chemicals-feeds-b.yaml`: Tier-0 route estimates of chemical feeds (#309 group B: activated carbon,
    by-product CO2, phosphorus and its trichloride, triphenylphosphine, sodium methoxide, oxalic acid,
    n-hexane, CO, n-butanol, ethyl acetate, bromomethane, magnesium, PET flake and others), own work;
  - `chemicals-feeds-c1.yaml`: Tier-0 estimates of 39 single-use chemical feeds (#309, group C1: route stoichiometry from library products with ASSUMED energy; maize, glucose, molasses, crude oil, charcoal and fluorspar as documented placeholders; a generic organic-chemical average for trace reagents), the library's own work;
  - `chemicals-feeds-c2.yaml`: chemical feeds that were mapping gaps, group C2 (#309): Tier-0 route
    estimates from library products (NMP, linear paraffins, P2O5, PVA, potassium metal, prebaked anode,
    titanium slag, thiocyanate, thiosulfate, sulfolane, tert-butyl chloride, tetrachloroethylene, DABCO,
    trioctylamine, tetrabutylammonium bromide, methyl isobutyl carbinol, oleum, quartz, sylvinite, a generic
    specialty-reagent proxy), DESNZ 2026 (OGL v3.0) supply chains of n-butane, propane, petroleum coke and
    wood chips, and treatment of the residues
    potash tailings and brine, char, sugar residue, glycol residue and a nitrous off-gas;
  - `chemicals-feeds-w7.yaml`: chemical feeds that were mapping gaps, wave 7C (#309): Tier-0 route estimates
    from library products (triethyl phosphate, hydrated lime, butanone, disodium phosphate, 2-ethylanthraquinone,
    liquid SO2, sodium sulfate, succinimide, MDEA, ammonium chloride, DMDS, p-toluenesulfonic acid, zinc chloride
    and acetate), copper and zinc (Nuss and Eckelman 2014, CC BY 4.0) and sucrose (a cited Poore and Nemecek 2018
    figure);
  - `metals-minerals.yaml`: platinum, rhodium, cobalt oxide and molybdenum trioxide (Nuss and
    Eckelman 2014, CC BY 4.0, climate change only), steel sections (iron-steel-1 plus hot rolling),
    stainless steel 18/8 (a stoichiometric estimate), crushed limestone (one quarry) and concrete
    per m3 (cement-clinker-1, a stated mix design), bauxite delivered by sea (Lian et al. 2025, CC BY 4.0, mining
    diesel and electricity; an ASSUMED haul on the bulk carrier of `freight-sea.yaml`, DESNZ 2026, OGL v3.0).
  - `consumables-w7.yaml`: the metals of catalysts, electrodes and consumables that were mapping gaps (#309, wave 7A: palladium, iridium, silver, nickel, copper, lead, tin, antimony, vanadium, chromium, manganese, cobalt, titanium, bismuth, and a manganese ore by its contained manganese), single figures of Nuss and Eckelman 2014 (CC BY 4.0, climate change only); the catalysts, resins and other consumables are estimate proxies of `lci/mappings.yaml` over them, with ASSUMED compositions unless the entry cites a source: `pt-sn-alumina-catalyst` (0.3 wt% Pt from open reforming and propane dehydrogenation papers; 0.3 wt% Sn from the reforming paper only, still ASSUMED for propylene-pdh-1, whose dehydrogenation sources give 0.17 to 0.20 wt%), `cobalt-acetate` (per kg of the tetrahydrate, its water of crystallisation counted) and `nickel-silica-alumina-catalyst` (30 % Ni, a patent; for propane-1-3-diol-1, whose own `lca/mappings.yaml` has to name it) (#1783). `4-methoxyphenol` keeps the generic Tier-0 organic: its entry records the open route from hydroquinone and why it cannot be an estimate proxy yet.
  - `feeds-w8c.yaml`: tungsten, boron (read per kg of contained boron, ASSUMED) and lithium, single figures of Nuss and Eckelman 2014 (CC BY 4.0, climate change only), under the Wave 8C block of `lci/mappings.yaml` (#309): screening proxies for wellfield brine (pumping power), crude glycerol (biodiesel-1's co-product by its glycerol content), LNG, raw gas and methanol syngas (natural gas, ASSUMED liquefaction fuel and an oxygen-blown reformer balance), potassium borate, the caesium tungstate catalyst (its caesium estimated from pollucite ore, two patents, #1782), mineral salts and the phosphogypsum stack and pond (inert landfill plus ASSUMED pumping; radon and fluoride not counted). Soybean oil stays a gap.
  - `waste-treatment.yaml`: flaring through processes/utility-flare, thermal treatment without energy
    recovery at a level of the waste's fossil carbon (`incineration-cNN`, `thermal-oxidation-cNN`: the
    carbon's CO2 plus ASSUMED support fuel and power) and hazardous-waste landfill (ADR 0054, #309).
  Every background entry of `lci/mappings.yaml` has an open target; coke is a Tier-0 estimate until
  the Atlas has a coke oven process (#970).
- **Site location.** Several activities may share an id, one per location, when an entry with
  `location: site` names it (electricity, natural gas); they are coded `open:<id>:<location>`,
  and the entry's target names a `fallback` location (such an entry takes an `activity:` target
  only). The exchange links the version at the default site location (`DE`), else the fallback
  (an advisory in the build log), and keeps `atlas location rule: site` with
  `atlas open fallback`. `install(location="FR")` takes the version for FR, else the version of the
  first region up the hierarchy that has one (`FR -> EU -> RER -> GLO`, ADR 0059), else the
  fallback, with a warning in the report.
- **Gaps.** An exchange whose entry has no `open:` target, or whose chain reaches one without (a
  proxy's or an open activity's input, a target not in the build), is exported unlinked
  (`atlas gap: unlinked, no open target: <chain>`) and listed in `lci/gaps.json` with link `open`;
  a market's transport leg without one is a gap of the market. `gaps.json` `open` counts them
  apart from the mapping gaps of the default build (`mapping_gaps`) and names each entry without
  a target with its number of exchanges (`missing_targets`: per entry, an exchange lacking two
  entries counts under both, so the sum exceeds `open.count`). The top-level `count` includes the
  markets' legs; `processes` lists the datasets' gaps. On a cycle of open activities a gap
  anywhere on it is a gap of every entry on it. `--strict` fails on them in this
  variant. CI builds it in the library job, report only.
- **Completeness check** (#1789). `scripts/check_open_background.py --build <dir>` reads a finished
  open build and reports every unresolved exchange, whether the technosphere matrix is square and
  non-singular, whether the database installs and solves in an empty Brightway project without a
  background, and the share of exchanges per dataset that resolve through the whole chain
  (definitions: [Background](../docs/background.md), section 4). `--json` and `--markdown` write the
  whole report, `--strict` exits 1 on any finding. It is not a CI step yet.
- **Input-output estimates** ([ADR 0062](../docs/adr/0062-an-input-output-backstop-for-the-open-background.md),
  #1812). An open activity with an `input_output` block (`model`, `sector`, `sector_name`,
  `region`, `currency` such as `USD2022`, and the `price` per unit that turns the model's factors
  per currency unit into factors per unit) is a sector average, not a process. It has no `inputs`,
  is always `screening`, has one location, and comes only from a model of `IO_MODELS` in
  `scripts/build_lci.py` (today USEEIO, public domain). An entry names it with
  `open: {io: <id>, chemical: <slug>}`, never with `activity:`. When the build has an Atlas
  activity of `chemical`, the target is a gap until it is linked with `atlas:` or `dataset:`.
  Every exchange linked to an estimate has an `atlas check` starting "input-output estimate, low
  resolution". `datapackage.json` `background.input_output` lists the estimates and counts the
  exchanges per consuming activity, and `index.json` has `input_output_exchanges`. The flags
  of the results table give the share of each GWP100 that comes from estimates.
  - `input-output-useeio.yaml`: 18 estimates per kg, generated by `scripts/open_input_output.py` (`--check` fails
    when it is stale) from our own crosswalk `lci/open/sources/input-output-crosswalk.yaml`: product, NAICS and
    USEEIO sector, US import lines. The factors are US EPA Supply Chain GHG Emission Factors v1.3 (USEEIO v2.2.22-GHG,
    USD 2022), the prices US import unit values of 2022 (US Census Bureau), landed with duty; `--verify DIR` compares
    the crosswalk with the raw files. Ids end in `-io`. Crosswalk, results and what was left out:
    [open-coverage.md](../docs/open-coverage.md), section 8.
- **Install** with no background database, the biosphere only:

  ```python
  report = install("dist/lci", location="FR")   # cheme-as-code-atlas-<version>-open
  ```

  `install()` and `install_multifunctional()` refuse a `background` (other than the untouched
  default or `"open"`) and `expect` for it, and refuse `background=None` or `"open"` for the
  default database.
- **Elementary flows: FEDEFL** (ADR 0060, #1790). The variant exports every elementary exchange
  under its US EPA FEDEFL 1.4.0 identity (name = flowable, categories = context split at `/`,
  FEDEFL's unit, `atlas flow uuid` = the FEDEFL UUID), with `atlas biosphere3 uuid` and, where the
  units differ, `atlas biosphere3 factor` (biosphere3 units per exported unit) beside it. The
  crosswalk is `lci/flows/fedefl-crosswalk.yaml` (schema `cheme-as-code/lci-flow-crosswalk/v1`,
  licence and source in `lci/flows/NOTICE.md`): per biosphere3 UUID the FEDEFL flow, `match`
  `exact` or `near` with a `review` reason, and `factor` (water: 1000 kg per m3, hydrogen:
  142.857 MJ per kg, fuels: MJ of net calorific value; the amount and the lognormal's location move with it). An elementary
  exchange without an entry fails the open build; `tests/test_flow_crosswalk.py` checks that every
  flow the library can emit has one. The default build keeps biosphere3 and carries the same
  crosswalk as data.
- **Method: IPCC AR6 GWP100 and GWP20** (`lci/methods/ipcc-ar6-gwp.yaml`, schema
  `cheme-as-code/lci-method/v1`): one factor per FEDEFL flowable to air, each with its table, row
  and page of AR6 WG1 Chapter 7 (Table 7.15, Table 7.SM.7); biogenic carbon 0/0; species without
  an AR6 row are listed in `not_characterised` with the reason. Carried as the workbook's
  `method` sheet, the multifunctional file's `method` table and described (no factor) in
  `datapackage.json` `elementary_flows.method`. Characterisation factors, not results (ADR 0015).
- **Toxicity (#1817)** carries trace air emissions only. Human toxicity and freshwater ecotoxicity methods remain OPEN pending redistribution rights.
- **Method: TRACI 2.2 particulate matter** (`lci/methods/traci-2.2-particulate.yaml`, same schema, #1813): PM2.5
  equivalents of PM2.5, SO2, NOx, NH3 and CO (US EPA, public domain), carried beside the AR6 method and listed
  with it in `elementary_flows.methods`; it is not in the results table. Every further file of `lci/methods/` is
  carried in the same way.
- **Methods: TRACI 2.2 acidification, photochemical ozone formation and ozone depletion** (`lci/methods/traci-2.2-acidification.yaml`,
  `traci-2.2-ozone-formation.yaml`, `traci-2.2-ozone-depletion.yaml`, #1818): SO2, O3 and CFC-11 equivalents of emissions to air,
  each factor with its row. Species of the crosswalk without a factor are in `not_characterised`.
- **Method: cumulative energy demand 1.0** (`cumulative_energy_demand` in `lci/open/sources/category-factors.yaml`, ADR 0074, #1813): the
  energy resources in MJ (net calorific value) as `fossil`, `nuclear`, `renewable` and `total`; biomass, in kg in FEDEFL, at
  16.34 MJ per kg. Carried and listed like the others; a change of a factor, a group or the convention changes its `version`.
- **Install with its own flow list** (default `flows="open"`): the FEDEFL flows go into the
  biosphere database `fedefl-1.4.0` (codes = FEDEFL UUIDs) and the methods
  `("ChemE-as-Code", "IPCC AR6", "climate change", "GWP100")` and `GWP20` are written; no
  biosphere3 is needed. `flows="biosphere3"` links the open technosphere to the project's
  biosphere3 through the crosswalk instead (for ecoinvent's LCIA methods), and writes the AR6
  methods for biosphere3 flows too; `methods=False` writes none.

## Library utilities

Site utilities and end-of-pipe treatment are ordinary library processes (process-library#45),
so every process links to the same documented models instead of its own proxy:

| process | dataset, per | operating range |
|---|---|---|
| `utility-steam-ng-boiler` | saturated steam, natural-gas boiler, kg | steam at 11 bar(a) or below, heat up to 184 degC; emission factors for a boiler up to about 30 t/h of steam (not checked), above which NOx may be 1.7 to 2.8 times higher |
| `utility-chp-gas` | saturated steam (kg) and net electricity (kWh), gas turbine CHP, allocated by exergy | pinned only, never an automatic link; steam at 11 bar(a) or below; base load, NOx without SCR |
| `utility-cooling-tower` | heat rejected, evaporative tower, kWh | cooling water at 25 degC supply or warmer |
| `utility-wwtp` | wastewater, activated sludge with pre-denitrification, kg (1 m3 = 1000 kg) | one defined influent, the IWA BSM1's (COD 381, TKN 54, TP 12.5 g/m3) |
| `utility-flare` | gas flared, as methane, kg | methane-rich gas, routine flow 500 kg/h |
| `utility-chiller` | cold, chilled water, kWh | 6 degC or warmer |
| `utility-instrument-air` | dry instrument air, 8 bar(a), kg | 8 bar(a) (not checked yet) |

- **Where they live.** `processes/utility-*`, not a separate `utilities/` tree: both builders
  find processes as `processes/*/process.yaml`, the Atlas URL is the folder id, the taxonomy
  already has the families (`steam-and-heat`, `utilities`, `wastewater-treatment`,
  `waste-treatment`, ISIC 3530, 3600, 3700, 3821) and `coverage.yaml` names covering processes
  by id. A `utility-` prefix keeps them together without a second discovery path.
- **Datasets.** The utilities began as manifest-only processes with one hand-written
  `lca/datasets/*.yaml` each, in core's Tier 1 form: every amount a `formula` of the dataset's
  `parameters`, the element balance recorded and closed, every design parameter **ASSUMED** with
  a TODO, pedigree `[4, 4, 3, 4, 4]`. All six are now concept-stage engineering projects (Tier 2):
  a flowsheet with its balance solved by core, and a dataset written from it that keeps the Tier 1
  dataset's id, uuid, product key and unit, so their Atlas activity codes did not change. What
  each leaves out is in its `system_boundary.excluded` and README (e.g. the boiler's water
  chemicals, cooling-water chemicals, the WWTP's sludge dewatering).
- **Tier 2 utilities, two dataset forms.**
  - `utility-chiller`, `utility-instrument-air`, `utility-steam-ng-boiler` and
    `utility-cooling-tower`: `lca/dataset.yaml` generated by `cheme assess lca --write` (the
    chiller and instrument air also keep the functional unit, each DESIGN.md D-008). The dataset
    basis is core's "1 h of operation" instead of the Tier 1 per-unit basis (the build normalises
    per unit of the reference product either way). The chiller counts its refrigerant losses
    (HFC-134a to air, biosphere identity `R134A`) and its R-134a make-up (technosphere
    `1-1-1-2-tetrafluoroethane`).
  - `utility-wwtp` and `utility-flare`: their dataset, in the same form as the Tier 1 one
    (`lca/datasets/*.yaml`) and with the same product key, is written from the solved flowsheet
    by `scripts/write_dataset.py` (core's `cheme assess lca` cannot take a treatment service, a
    feed, as the functional unit), with `generation.tier: 2` and its sources in each DESIGN.md.
- **Linking: Atlas first, background as the alternative.** Each utility product has a registry
  slug of kind `utility` (`steam`, `cooling-water`, `wastewater`, `flare-gas`, `chilled-water`,
  `instrument-air`). A consumer's input of one, and also its *output* of a utility service (heat
  to cooling water, wastewater, gas to the flare), names the Atlas utility as `atlas activity`, so
  `install(prefer_atlas=True)` links it there; with `prefer_atlas=False` it keeps the background
  mapping of `technosphere:` (unit proxies convert kg of steam, gas and wastewater to the
  background's MJ and m3). An `exchanges:` override with `atlas: false` keeps an exchange on its
  background. The open background variant (ADR 0052) is the second profile, a build of its own;
  a study cannot select a background per input.
- **Operating range.** A utility product states its level as a `carrier` (steam pressure, cold
  temperature); a steam product counted in kg whose dataset states none takes it from its
  registry grade (ADR 0044). An exchange whose own `carrier` is outside it is not linked to the utility: the
  build warns (failing `--strict`) and keeps the background; an explicit `link.dataset` outside the
  range is an error (`carrier_refusal`: steam serves steam at its pressure or below and heat up to
  its temperature; cold serves a need at its temperature or warmer). An exchange without a
  carrier is not checked. A shared `technosphere:` entry may state a range too (`carrier`,
  ADR 0048): `chilled-water`, the chiller's screening proxy, serves cold at 6 degC or warmer, so
  heat to a colder chilled water or a brine does not link at the 6 degC chiller's electricity.
  It links the colder level that serves it most closely (`levels`, ADR 0049): of `chilled-water`
  and its levels `chilled-water-1c` (ice water at 1 degC, `utility-ice-water`),
  `brine-minus-15c` and `brine-minus-30c` (glycol brine, `utility-brine-minus-15` and
  `utility-brine-minus-30`), the warmest supply at or below the exchange's temperature, in the
  background (the level's proxy) and in the Atlas (the level's utility; producers of a warmer or
  colder level do not compete). A duty colder than -30 degC is a reported gap (an error when an
  override names an entry outside its range). Core's carriers describe energy only, so a gas
  product's pressure (instrument air) is not checked yet.
- **Nitrogen** needs no utility dataset: a consumer's `nitrogen` input links ASU-1's GANP (or
  LIN, by the grade it names) with `prefer_atlas`, and merchant LIN in the background otherwise.
- **ASU-1** keeps its cooling-water screening proxy (`exchanges: asu-1/product:CW: atlas:
  false`) until it decides its site's cooling configuration; removing the override links it to
  the cooling tower, with its make-up water resource.

## Governance fields and deprecated datasets

A dataset's own `version`, `methodology_version`, `review`, `valid_until` and `system_model`
are read when present. A dataset that states a system model must fit the build: the
cut-off build takes `cutoff`; the substitution variant takes `cutoff` or `substitution`; `apos`
and `consequential` datasets are refused rather than mixed into one database.

`superseded_by: {id, version}` marks a dataset as deprecated. It stays in the database, so links
to it still resolve, with a pointer to its successor:

- `datapackage.json`: the dataset has `deprecated: true` and `superseded_by` (id, version,
  process, the successor's activity codes, `resolved`); its activities list `superseded_by`;
- the workbook: the activity is named `<title> [superseded by <id> <version>]` (two activities
  must differ in name, reference product, location or unit), has the `atlas superseded by`
  metadata (the successor's activity code for the same product) and a `DEPRECATED` line in its
  comment;
- `install()`: installs it, and `report.superseded` and the summary list each deprecated
  activity with its successor. An input another Atlas process makes links to a current producer
  before a deprecated one;
- a successor that is not in the build, or has another version than named, is a warning.

## Data quality rating

`processes/<id>/lca/manifest.json` (written by `cheme assess lca --write`) carries the rating of
the plant's dataset in `data_quality`: the TfS DQR with TeR, GeR and TiR, the
PEF-style P, C and DQR, the primary data share, the basis it is weighted by and the weakest
indicator. It is copied unchanged into the dataset's `data_quality` in `datapackage.json`; a
dataset without a manifest, or with one written before core recorded it, has `null`.

A dataset with an exchange linked to an estimate proxy (ADR 0039) gets the penalty: the build
raises that exchange's technological score (TeR) to at least 4 and, for an unweighted rating its
pedigrees reproduce, recomputes TeR, DQR, DQR_PEF and the weakest indicator as core does;
`data_quality.proxy_penalty` names the exchanges, the rule and the values before. A weighted
rating is kept, with `proxy_penalty.recomputed: false` (the exported pedigrees carry the
penalty).

That is the rating of the dataset's **own process**. Every entry of `datapackage.json` `activities`
also has one over its **supply chain**, `supply_chain_quality` (ADR 0076,
[system model](../docs/system-model.md), section 6; `scripts/lci_results.py`):

- `TeR`, `GeR`, `TiR`, `P`, `dqr` (TfS), `dqr_pef` (PEF-style) and `weakest`: each direct input's own
  supply-chain rating weighted by its absolute share of the activity's GWP100, and the own-process
  rating by the share of its direct emissions;
- `weighted` and `basis`: what it is weighted by. The open variant uses its own network. The default and
  substitution variants use the same foreground linked to the open background, which stands in for the
  background they only name: this is not a rating of ecoinvent data. An activity without GWP100 keeps its
  own rating (`weighted: false`);
- `own_process`: the own-process rating, its `source` (the manifest, the exchanges' pedigrees, or a
  stated default) and its `share`;
- `inputs`: the share of each direct input, by code, largest first. Exchanges
  with one provider are added as absolute contributions, not netted; `credit_share` is the part of the
  share that is negative contributions (absent when there is none). In the default and substitution variants a code `open:*` is an activity of the open
  variant;
- `raised_to_own`: the indicators in which an estimate (proxy, input-output, `screening` open activity)
  would have rated better than itself and was held at its own rating;
- `incomplete`: `mapping gap` or `route cut off` when the chain holds one. Its burden is unknown, so it
  has no weight.

The defaults for what states no rating are ASSUMED and listed in ADR 0076.

## Caveats

- ASU-1's characterisation factors (`lca/factors.yaml`, `example: true`) are placeholders: the
  plantcode results they give are not meaningful numbers. The LCI itself carries no factors.
- The datasets are screening level (concept-stage flows and duties, about +/-30 %); each process
  states its design maturity and review status (`datapackage.json`, activity comments).
- The ASU dataset is from example-asu PR #11 (in review): numbers may still change.

## Other formats

Written by `scripts/export_formats.py`, which `build_lci.py` calls after the workbook. Both read
the build's own activities and the unallocated datasets behind them (same mappings, same
linking): there is no second source of truth. `index.json` lists each file with its sha256,
`format` and `format_version`.

**openLCA JSON-LD** (`-olca-jsonld.zip`, olca-schema 2, written with the pinned `olca-schema`
2.6.2 package):

- one **multi-output unit process per dataset** with every co-product as an output, plus the
  screening proxies as single-output processes. Allocation factors: the build's method as the
  default allocation method, with exactly the build's shares (exergy, energy and mass as
  `PHYSICAL`, economic as `ECONOMIC`, given shares as `CAUSAL`), and beside it `PHYSICAL` by mass
  or `ECONOMIC` by price where every co-product has the property. openLCA's allocated result per
  unit of a product is then the workbook's activity; the process description lists the factors;
- an input another Atlas process makes is linked to that process (`defaultProvider`), as
  `install(prefer_atlas=True)`. A background input is a product flow named by its reference
  product (ecoinvent 3.11 cut-off naming, unchecked), with the provider by name, reference
  product and location in the exchange's description: map these flows to your background with
  the package's own **flow mapping** (next point). An input your background models as a waste treatment must be mapped to
  the waste flow as an output (the build cannot tell; the Brightway installer flips its sign);
- `flow_mappings/<id>.json` (ADR 0079) is an olca-schema `FlowMap` for openLCA's flow mapping tool: one
  entry per flow you must map (background products, mapping gaps, elementary flows with an Atlas
  identifier), **without a target**, because the build does not know your background's identifiers. A
  background flow's description lists the providers its exchanges name. A package with nothing to
  map has no such file. Steps: [Using the LCI database](../docs/using-the-lci-database.md#openlca);
- there are **no parameters**: the datasets state fixed amounts;
- the package holds the **unit groups and flow properties** it uses (ADR 0064), written by the
  build with openLCA's reference-data UUIDs as identifiers (`olca_schema.units`), only the units the
  package uses and our own conversion factors (`export_formats.UNIT_GROUPS`): it imports into an
  **empty** openLCA database. The identifiers are openLCA's standard ones; importing into a database
  that already has reference data, choose the import option that does not overwrite existing
  entities ("never update", keep the existing). A unit openLCA has no reference unit for (Brightway's standard cubic meter)
  fails the build;
- the **open variant's** package also holds the library's methods (ADR 0060, ADR 0074): the four TRACI 2.2 methods, the cumulative energy demand and the **IPCC AR6 method**, as an
  `ImpactMethod` "ChemE-as-Code Atlas: IPCC AR6 global warming potentials (GWP100, GWP20)" with an
  `ImpactCategory` per indicator, every factor on a FEDEFL flow of the package: create a product
  system and calculate with it, nothing else to import. The default variant has no method (its
  biosphere3 flows meet your ecoinvent background, whose methods you use);
- the lognormal is written as openLCA's (geometric mean, GSD); the pedigree scores are in the
  exchange's description (no data quality system is referenced);
- identifiers (uuid5, namespace `uuid5(NAMESPACE_URL, "https://github.com/ChemE-as-Code/process-library/lci")`,
  `export_formats.atlas_uuid`): a dataset's process is the **dataset's own `uuid`** (core: uuid5
  of plant and dataset id) in the default build, `atlas_uuid("process", <code>)` without one, and
  `atlas_uuid("process", <system model>, <code>)` in a labelled variant, so that the
  substitution build does not overwrite the default in one openLCA database. Atlas product flows
  are `atlas_uuid("flow", <activity code>)`, background flows `atlas_uuid("flow", "background",
  <reference product>, <unit>)`, locations `atlas_uuid("location", <code>)` (Atlas locations,
  not openLCA's reference locations);
- **elementary flows** keep their **biosphere3 UUID** where the build has one (`atlas flow
  uuid`: ecoinvent's elementary exchange id as distributed with bw2io); in the open variant their
  **FEDEFL UUID**, as the US EPA's openLCA flow list has it (ADR 0060). A flow without one gets
  `atlas_uuid("flow", "elementary", <name>, <categories>, <unit>)` and says in its description
  that it is not an EF 3.1 or ecoinvent UUID: map it by name and category. EF 3.1 UUIDs are not
  recorded by core yet and are never guessed. Whether a biosphere3 UUID matches a flow
  of your openLCA database depends on that database's elementary flow list.

**Brightway multifunctional** (`-multifunctional.json`, schema
`cheme-as-code/lci-multifunctional/v1`, for `multifunctional` 1.1, BSD-3-Clause): one
multi-output process per dataset (amounts per dataset basis, e.g. 1 h of operation), each
co-product a functional production edge with its allocation properties: `mass` (1 for a product
in kg), `exergy` and `energy` (kJ per unit, as the dataset or study states them; core
`ProductProperties`), `price` (only where stated) and `share` (the build's share). Nothing is
filled in that the dataset does not state: ASU-1 has mass, exergy and share, no price and no LHV.
Each process's `default_allocation` is the build's method (`exergy` for ASU-1), or `share` where
the properties cannot reproduce it. A single-output dataset is an ordinary process under its
activity code.

```python
from cheme_as_code_lci import install_multifunctional   # pip install "./python[multifunctional]"

report = install_multifunctional("lci/", background="ecoinvent-3.11-cutoff", location="FR")
mf = report.database                                       # cheme-as-code-atlas-<version>-multifunctional
node = bd.get_node(database=mf, code="asu-1:asu-1-500-t-d-gox")
node["default_allocation"] = "mass"                        # or exergy, energy, price, share, equal
node.save(); bd.Database(mf).process()                     # re-allocates
```

It links exactly as `install()` and refuses to write while anything is unlinked. The allocated
read-only activities carry the workbook's codes (`asu-1:asu-1-500-t-d-gox:product:GOXP`); with
the default strategy they are the workbook's activities. The strategies `exergy`, `energy` and
`share` are added to the project (`multifunctional.add_custom_property_allocation_to_project`).
The allocated workbook stays the default download.

**EcoSpold 2** (`-ecospold2.zip`, ecoSpold02, `scripts/export_ecospold2.py`, ADR 0065), both
variants, laid out as ecoinvent's archives:

- `datasets/<activity id>_<product id>.spold`: one single-output unit process per activity of the
  workbook (allocated, cut-off, per 1 unit of its reference product), linked as `install()` links
  the workbook with its defaults (site inputs at the default site `DE`, `prefer_atlas`). Each
  carries activity name, geography, ISIC class, reference product with CPC class and production
  volume, time period, technology level and text, the workbook's comment, data-quality status and
  main sources, the licence (CC BY 4.0) and the citation, and per exchange its lognormal (`mu` = ln
  amount; `variance` the basic uncertainty's (ln GSD)^2, `varianceWithPedigreeUncertainty` the total, the squared Brightway scale) and pedigree matrix;
- an input another activity of the database provides names it (`activityLinkId`) and its product
  (`intermediateExchangeId`, one id per reference product and unit, shared by its producers and
  markets); in the default variant a background input names ecoinvent 3.11 cut-off's reference
  product, the provider's name and location in its comment, without `activityLinkId`: map it to
  your background in your tool. A tool that drops unlinked inputs (bw2io's importer does, and reports
  none unlinked) gives silently low results, so the default variant is not for plain bw2io;
- **elementary flows are biosphere3 flows in both variants** (`elementaryExchangeId` = the biosphere3
  UUID): the open variant's FEDEFL flows go back through the crosswalk (UUID, name, compartment,
  unit, amount times `atlas biosphere3 factor`), so ecoinvent's and SimaPro's methods apply;
- a mapping gap and a market's route without an Atlas process are left out of the dataset and named
  in its general comment (the open variant links completely);
- `MasterData/`: the intermediate and elementary exchanges, units, geographies, compartments and
  activity names the datasets use, written by the build (no ecoinvent master data); `README.txt`;
- identifiers: `atlas_uuid("ecospold2", "activity", <variant>, <code>)` (variant `cutoff`,
  `cutoff-open`, `substitution`), `atlas_uuid("ecospold2", "intermediate exchange", <reference
  product>, <unit>)`; a geography is the JSON-LD location id. `datapackage.json` names each
  activity's file (`downloads[].member`).

```python
import bw2data as bd, bw2io as bi                       # the open variant, in a project with biosphere3
imp = bi.SingleOutputEcospold2Importer("ecospold2/datasets", "atlas-open")
imp.apply_strategies(); imp.statistics(); imp.write_database()
```

Unzip the archive first and point the importer at `datasets/`. Use it for the open variant only:
the default variant's background inputs have no link and bw2io drops them silently.

**LCIA results** (`-open-lcia-results.csv`, UTF-8 with BOM, comma-separated, point decimals; in an Excel with a decimal-comma locale use Data > From Text/CSV, UTF-8, delimiter comma; open variant only, `scripts/lci_results.py`, ADR 0066):
per activity and indicator one row with the columns `code`, `activity`, `reference product`,
`location`, `unit`, `indicator` (`IPCC AR6 GWP100`, `IPCC AR6 GWP20`), `value`, `value unit`
(`kg CO2-Eq per <unit>`), `data-quality status`, `reference year`, `main sources` and `flags`. The
build computes them from the database itself and the library's method (biogenic carbon 0/0), one
sparse solve of the linked technosphere (as installed without `location`: site inputs at `DE`).
`flags` lists what the result contains or leaves out anywhere in its supply chain: `mapping gap`
(an unlinked exchange, counted as nothing), `route cut off` (a market route without an Atlas
process), `input-output estimate N%` (with its direct share of GWP100), `estimate proxy`, `ASSUMED
parts`, `site inputs at DE`. Then the data quality ratings (ADR 0076, Data quality rating above), the same
in both rows of an activity: `own-process DQR`, `supply-chain TeR`, `supply-chain GeR`, `supply-chain TiR`,
`supply-chain DQR`, `supply-chain DQR (PEF-style)` and `supply-chain DQR basis`. UTF-8 with a byte-order mark (Excel opens it as is; Python:
`encoding="utf-8-sig"`). These are computed results of the library's own data, kept out of every
`datapackage.json` entry (ADR 0015).

**Not yet:** ILCD (EF 3.1 flavour) needs EF 3.1 elementary flow UUIDs and the EC's
ILCD validator; SimaPro CSV and PACT PCF are open (#51).

## Build

```sh
uv run scripts/build_lci.py --library <process-library> --out <dir> --version 0.1.0 [--strict] \
    [--public] [--system-model substitution | --background open] [--previous <earlier build>]
# -> <dir>/lci/cheme-as-code-atlas-0.1.0.xlsx, -olca-jsonld.zip, -multifunctional.json, -ecospold2.zip,
#    (--background open: also -open-lcia-results.csv)
#    <dir>/lci/datapackage.json, benchmarks.json, gaps.json, index.json
#    (+ changes.json, CHANGES.md with --previous)
```

`<dir>/lci/` is replaced; nothing else in `<dir>` is touched. Mappings come from
`<library>/lci/mappings.yaml`, else the process library's own, plus each
`<library>/processes/<id>/lca/mappings.yaml`, and the open background activities from
`lci/open/*.yaml` beside the mappings. `--strict` fails on warnings too, except a public process's
benchmark gap, and not on mapping gaps (ADR 0026). Two runs on the same input are
byte-identical (the workbook's document dates and zip entry dates are fixed; the JSON-LD zip has
sorted entries, fixed dates and no `lastChange` stamps).

The build first validates `chemicals/chemicals.yaml` against its schema and the registry checks
(`scripts/registry.py` `check`: CAS check digits, InChIKeys, properties against the formula,
duplicate crosswalk names, unknown `flow_grades` grades) and stops on any problem, before it
reads a process.

## Change reports

`--previous <dir>` (a folder holding an earlier build's `lci/`, or that `lci/` itself; not the
output folder) writes `lci/changes.json` and `lci/CHANGES.md`: per dataset its status (by content
hash and its allocation method and shares), version before and after and whether a changed
dataset's version was raised; per
activity the exchanges added, removed and changed (amount with relative change, or link).

**Reference impacts** (`scripts/reference_impacts.py`): per dataset and activity, GWP100 per 1 unit
of the activity's reference product in both builds, with the absolute and relative delta; an added
or removed dataset or activity gets its one value and no delta. The report states its method and
background (`changes.json` `impact`, and the section "Reference impacts" of `CHANGES.md`):

- method: core's packaged characterisation of direct emissions, `ipcc2021-gwp100` (IPCC 2021 AR6,
  with its source, from `chemeascode/domains/assessment/lca/data/methods.yaml` of the installed
  `cheme-as-code`); flows are matched by biosphere3 UUID, else name and categories, through
  core's elementary-flow crosswalk. No factor is stored in the library;
- background: **none** (`none-atlas-foreground-only`). The value is the activity's own
  characterised emissions plus those of the Atlas activities it links to (as `install()` links
  them with `prefer_atlas=True`). Every background input (electricity, materials, construction,
  transport, treatment), the inputs of the proxies, the exchanges the build leaves out and the
  uncharacterised flows contribute 0; each activity lists its background inputs and
  uncharacterised flows (`excluded`). No licensed background (ecoinvent) is used or packaged.

So the value is a screening reference for comparing releases, not an LCA result: a process whose
burden is all in the background (ASU-1: electricity; its emissions are pass-through) shows 0.
An unchanged dataset can still show a delta when an Atlas activity it draws on changed
(`atlas_upstream`). Without core installed, the report says the impacts are not computed. The CI
stub background (below) is a test device, not a reference background. Releases: docs/governance.md and
`.github/workflows/release.yml` (started by hand; drafts the artefacts and the Zenodo metadata,
publishes nothing).

## Verification

`tests/test_lci_brightway.py` (marker `brightway`) builds ASU-1's export, installs it with
`install()` into a temporary Brightway project (bw2io's packaged default biosphere3, no network)
against a **stub background** in which every mapped activity emits its example factor as fossil
CO2, and checks that an LCA of 1 t GOXP in the **substitution variant** reproduces plantcode's
baseline (`results.csv`, which includes the study's recycling credits) to the precision
plantcode prints, and that the default **cut-off** database differs from it by exactly those
credits. It also covers Atlas-internal linking, treatment signs, the overwrite
refusal and the unlinked report on the fixture library, and the **multifunctional round trip**:
installed with `install_multifunctional()` and allocated with each process's default strategy,
the multi-output datasets give the workbook's activities code for code (fixture library and
ASU-1); re-allocated by mass, ASU-1 conserves the unallocated total.

`tests/test_export_formats.py` checks the **JSON-LD** structurally: every entity loads with
olca-schema and writes back unchanged, the processes, reference products and one full exchange list are
those of the dataset files, the flow mapping names exactly the flows to map, every reference resolves inside the package (units among
its own unit groups, which carry openLCA's reference identifiers), elementary flows keep their
biosphere3 UUIDs, the open variant's AR6 method has the method file's factors on the package's
flows, and openLCA's allocation of each multi-output process gives the workbook's amounts per unit
of product. The import into openLCA itself (olca-ipc against a running openLCA) is not run in CI.
`tests/test_check_open_background.py` checks the **completeness check** of the open variant (each
kind of unresolved exchange, a non-square and a singular matrix, hand-computed shares, the install).
`tests/test_export_ecospold2.py` checks the **EcoSpold2** archive (layout, links inside it,
biosphere3 flows of both variants, a byte-identical archive) and `tests/test_lci_results.py` the
**results table** (the solve and the flags, the columns, the files). One chain, four paths:
`test_open_results_jsonld_and_ecospold2_agree_with_brightway` installs the open fixture with
`install()` and computes every activity's GWP100 and GWP20 with bw2calc, and checks that the
results table, our own solve over the JSON-LD package and its method, and the EcoSpold2 archive
imported with bw2io (0 unlinked) give the same numbers.

```sh
uv run --python 3.12 --with pytest --with pyyaml --with jsonschema --with openpyxl \
  --with ./python --with bw2calc --with olca-schema==2.6.2 --with multifunctional==1.1.2 \
  pytest -m brightway tests
```

## Open plausibility report

After an open build, run
`uv run scripts/check_open_plausibility.py --build dist-open --json report.json --markdown report.md`.
Omit both output paths to print Markdown. Findings are advisory (exit 0, or 1 with
`--strict`). Invalid inputs are errors. See [background, section 6](../docs/background.md)
for coverage and assumptions. A screening dataset with no findings is still unreviewed
and still `screening`.

## Open background GWP100 contributions

After a public open build (`build_lci.py --public --background open`), regenerate
[the ranking](open/coverage/contributions.json) from its output directory:

```sh
uv run scripts/open_contributions.py --build dist-open --json lci/open/coverage/contributions.json --markdown contributions.md
```

Omit both output paths to print Markdown. The ranking uses unrounded values, then
stores activity impacts to six significant figures, the total to three decimal
places and cumulative shares to 0.01 percentage points.

The library test requires the same top 30 activity codes in the same order and
allows each cumulative share to differ by up to **0.5 percentage points** (for
example, 38.77% to 39.27%). Small process changes can shift every share through
the library-wide denominator. Refresh the snapshot when the top 30 change order
or membership, or when any of their cumulative shares exceeds this tolerance.

The report demands one functional unit of each Atlas dataset output, including allocated
co-products. It follows all linked inputs and credits through the workbook, counting
each open activity's own GWP100 at its net required amount. Locations rank separately.
Reach counts distinct process IDs across nonzero paths, even when credits cancel purchases.
The cumulative share divides the running sum by the full signed GWP100, including plant
and proxy emissions, so it need not end at 100%. This sum across different functional
units prioritises review and does not represent a production mix.
