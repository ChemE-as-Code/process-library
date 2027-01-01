# Using the LCI database

This page is for LCA practitioners who know ecoinvent and want to use the Process Atlas LCI
database in their usual tool. It says which download to take and how to open it. The details of
each file are in [LCI export](lci.md).

Every release has two **variants** of the same foreground (the Atlas's own plant datasets,
markets and proxies), each offered in several **formats**. Download them from the Process Atlas
(<https://atlas.cheme-as-code.org>) or build them yourself ([Building](building.md)). The data is
under CC BY 4.0: cite the Process Atlas paper and the database version (each file says how).

## Which variant?

| | default | open (`-open`) |
|---|---|---|
| background (electricity, steel, transport, chemicals the Atlas does not make) | **yours**: linked by name to ecoinvent 3.11 cut-off | the library's **own open background**, at screening level ([background](background.md)) |
| licence you need | an ecoinvent licence (bring your own) | none |
| elementary flows | biosphere3 (ecoinvent's) | FEDEFL 1.4.0 (US EPA); biosphere3 in the EcoSpold2 archive |
| impact method shipped | none: use your own | IPCC AR6 GWP100 and GWP20 |
| ready-made results | none | the results table (CSV) |

- **You have ecoinvent** and want the Atlas inside your usual background: take the **default**
  variant. Its results are as good as the Atlas foreground plus your ecoinvent.
- **You have no licence**, or want a complete, self-contained database or quick numbers: take the
  **open** variant. Its background is screening data (published statistics and simple models),
  so label each result as screening and read its `flags`. Report the dataset's
  [direct screening input share](background.md#6-data-quality-of-the-open-background)
  (`screening_share` in `datapackage.json`) alongside the footprint. This counts inputs
  and does not measure their contribution to the impact.

## Which file for which tool?

| file | format string in `index.json` | variant | use it with |
|---|---|---|---|
| `cheme-as-code-atlas-<version>[-open].xlsx` | `bw2io ExcelImporter workbook` | both | Brightway, Excel |
| `cheme-as-code-atlas-<version>[-open]-olca-jsonld.zip` | `openLCA JSON-LD (olca-schema)` | both | openLCA 2 |
| `cheme-as-code-atlas-<version>[-open]-ecospold2.zip` | `EcoSpold 2 (ecoSpold02)` | both | SimaPro, openLCA, Brightway, other EcoSpold 2 readers |
| `cheme-as-code-atlas-<version>-open-lcia-results.csv` | `Atlas LCIA results (CSV)` | open | Excel, any spreadsheet or script |
| `cheme-as-code-atlas-<version>[-open]-multifunctional.json` | `Brightway 2.5 multifunctional database (JSON, for the multifunctional package)` | both | Brightway with your own allocation |

`index.json` in the same folder lists every file with its size and SHA-256 checksum.

## Brightway

Install the data installer once (MIT licence; Python 3.12 to 3.14, Brightway 2.5; the `calc` extra adds `bw2calc` for the calculation below):

```sh
pip install "cheme-as-code-lci[calc] @ git+https://github.com/ChemE-as-Code/process-library.git#subdirectory=python"
```

**Default variant**, in a project that already holds your ecoinvent and biosphere3:

```python
import bw2data as bd
import bw2calc as bc
from cheme_as_code_lci import install

bd.projects.set_current("my-lca")
report = install(
    "cheme-as-code-atlas-<version>.xlsx",    # or the downloaded folder with index.json
    background="ecoinvent-3.11-cutoff",      # the name of your ecoinvent database
    location="DE",                           # your plant site: grid electricity and other site inputs
    leave_out_gaps=True,                     # see below
)
print(report.summary())                      # every link, the supply chains, what was left out

act = bd.get_node(database="cheme-as-code-atlas-<version>", code="market:ammonia:RER")
method = ...                                 # any climate change method of your project (list(bd.methods))
lca = bc.LCA({act: 1}, method)
lca.lci(); lca.lcia(); print(lca.score)
```

An activity's code is on its Atlas page and in the first column of the results table.

**Open variant**, in any project (no ecoinvent, no biosphere3 needed):

```python
report = install("cheme-as-code-atlas-<version>-open.xlsx", location="DE", leave_out_gaps=True)
# writes the database, the FEDEFL 1.4.0 flows and the methods
# ("ChemE-as-Code", "IPCC AR6", "climate change", "GWP100") and (..., "GWP20")
```

In a project that has biosphere3, `flows="biosphere3"` links the open variant's elementary flows
to it instead, so that ecoinvent's methods apply.

**Mapping gaps.** A few exchanges of a release may have no mapping yet (`gaps.json` lists them).
The installer refuses such a database by default and writes nothing; `leave_out_gaps=True`
installs it without them. They then count as nothing, so the activities that use them score
low; `report.gaps_left_out` names them. The EcoSpold2 archive and the results table leave them
out the same way, and the results table flags the activities concerned.

Plain bw2io works for the **open variant only**: `bi.ExcelImporter` on the workbook, or
`bi.SingleOutputEcospold2Importer` on the EcoSpold2 archive. Unzip the archive first and point the
importer at its `datasets/` folder; the project needs biosphere3 (`bi.bw2setup()`, or
`bi.create_default_biosphere3()` for biosphere3 alone). The open variant links completely.
**Do not import the default variant with plain bw2io.** Its background inputs are named, not
linked (no `activityLinkId`); bw2io's EcoSpold2 importer deletes exchanges it cannot link and then
reports none unlinked, so the database installs without them and every result is silently low.
Use `install()` above, which links them to your ecoinvent. Without the installer, the site
location, the links to Atlas markets and the sign of waste treatments are yours to handle.

## openLCA

Take the JSON-LD package (`-olca-jsonld.zip`) and import it into a **new, empty database**
(openLCA 2: create the database, then import the zip as a JSON-LD package). It brings everything
it refers to: processes, product and elementary flows, locations, unit groups and flow properties
(the units and flow properties with openLCA's standard identifiers, so they are the same as in
openLCA's reference data).

- **Open variant:** it also brings the method **"ChemE-as-Code Atlas: IPCC AR6 global warming
  potentials (GWP100, GWP20)"** (folder "ChemE-as-Code Atlas") with its two categories, keyed by
  the package's own FEDEFL flows. Create a product system from any Atlas process with that
  method: it calculates without anything else in the database.
- **Default variant:** its background inputs are product flows without a provider. Import it
  into the database that holds your ecoinvent (choose not to overwrite existing entities) and map
  those inputs; the elementary flows carry biosphere3 identifiers.

To map the default variant's inputs, use the flow mapping in the package
([ADR 0079](adr/0079-the-openlca-package-carries-the-flows-to-map.md)):

1. After the import, open the same zip in openLCA's flow mapping tool and select the mapping
   "...: flows to map to your background". It lists every flow that needs a target.
2. Set your database as both the source and the target system.
3. For each entry, choose the target flow and its provider. The entry has the ecoinvent 3.11 name of
   the product; the flow's description lists the providers (activity, product, location) to look
   for. Choose them by hand: automatic matching in one database matches an Atlas flow to itself.
4. Check the mappings, then apply them to the database, to the Atlas processes only.

Three things the mapping cannot do for you: where a flow's description says that its exchanges name
**several providers**, set the others in the process; where your background models a **waste
treatment**, change the input to an output of the waste flow; and an entry in "unlinked (mapping
gaps)" has no known background product, so an entry you leave out counts as nothing. We have not
tested these steps in a running openLCA.

The EcoSpold2 archive can also be imported into openLCA, but the JSON-LD package is the native
and complete route.

## SimaPro and other tools (EcoSpold 2)

Take the EcoSpold2 archive (`-ecospold2.zip`): it is laid out as ecoinvent's archives, with one
`.spold` file per activity in `datasets/` (a single-output unit process per 1 unit of its
reference product, cut-off) and the `MasterData/` it uses. Each dataset carries its geography,
ISIC and CPC classes, time period, technology level, uncertainty (lognormal with the pedigree
matrix), data-quality status, main sources, licence and citation.

- **Elementary flows are biosphere3 flows in both variants**, so the climate change and other
  methods you use with ecoinvent apply directly.
- **Open variant:** links completely inside the archive.
- **Default variant:** a background input names ecoinvent 3.11 cut-off's reference product (with
  the provider's name and location in its comment) but is **not linked** to a provider: you must
  map each one (over a thousand in a release) to your own ecoinvent in your tool, as you would for any
  foreground dataset, or install the default variant with the Brightway installer instead. A
  tool that drops inputs without a link (bw2io does, and reports nothing unlinked) gives
  silently low results; check that the inputs are still there after the import.
- A mapping gap or a market route without an Atlas process is left out of the dataset and named
  in its general comment.

## Excel, or no LCA tool

- **The numbers:** the results table (`-open-lcia-results.csv`, open variant) holds the
  cradle-to-gate **IPCC AR6 GWP100 and GWP20** of every activity, computed by the build from the
  open database (site inputs at `DE`). Open it in Excel as is, or, in a locale with a decimal comma, via **Data > From Text/CSV** (file origin UTF-8, delimiter comma); a double-click would put each row in one cell there. Its columns: `code`, `activity`,
  `reference product`, `location`, `unit`, `indicator`, `value`, `value unit` (e.g. `kg CO2-Eq per
  kilogram`), `data-quality status`, `reference year`, `main sources`, `flags`, and the data quality ratings below.
- **The flags** say what a result contains or leaves out anywhere in its supply chain:
  `mapping gap` (an exchange without a mapping, counted as nothing: the value may be low), `route cut
  off` (a market route without an Atlas process, left out), `input-output estimate N%` (an
  economic estimate stands for a process; N is its share), `estimate proxy`, `ASSUMED parts`
  (assumed amounts), `site inputs at DE` (grid electricity and other site inputs taken in
  Germany). A result without flags has none of these anywhere in its supply chain.
- **The data quality ratings** run from 1 (best) to 5. `own-process DQR` rates the process itself;
  `supply-chain DQR` rates everything behind the result, each input weighted by its share of the
  GWP100. A much worse supply-chain rating means that the result rests on weak background data
  ([system model](system-model.md), section 6).
- **The inventories:** the workbook (`.xlsx`) has one sheet per process, with every exchange per
  unit of product, its source, pedigree and uncertainty, and a `markets` and a `proxies` sheet.
  Read it as is; the `about` sheet explains it.

These are screening results of open data, not ecoinvent results: for a study, compute with your
own background and method in an LCA tool.

## More

- What each file holds, field by field: [LCI export](lci.md).
- How the background and the open variant are built: [Background data](background.md).
- The decisions: [ADR 0064](adr/0064-the-openlca-package-imports-into-an-empty-database.md)
  (openLCA package), [ADR 0065](adr/0065-an-ecospold2-export-with-biosphere3-flows-in-both-variants.md)
  (EcoSpold 2), [ADR 0066](adr/0066-publish-computed-gwp-results-of-the-open-variant.md) (results table).
