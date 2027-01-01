# cheme-as-code-lci

One-call import of the ChemE-as-Code Process Atlas LCI database (a bw2io Excel workbook built by
`scripts/build_lci.py`) into a Brightway 2.5 project, linked to the background databases you
are licensed for. See [`../lci/README.md`](../lci/README.md) for the modelling rules and caveats.

```python
import bw2data as bd
from cheme_as_code_lci import install

bd.projects.set_current("my-project")          # already holds ecoinvent and its biosphere
report = install("cheme-as-code-atlas-0.1.0.xlsx", background="ecoinvent-3.11-cutoff", location="FR")
print(report.summary())                        # every Atlas-to-Atlas link and the supply chains
```

An input that another Atlas process makes links to the Atlas market of its grade (delivered,
with transport and losses); `prefer_atlas="plant"` or `pin=["<activity code>"]` links it to the
plant gate instead, and `prefer_atlas=False` to your background.

`location` installs the whole database for one region: the site inputs (grid electricity,
natural gas) take it, and every Atlas input the market of that location, else of the first
region up the hierarchy the workbook carries (country -> region -> GLO), else the plant gate, so
the chain stays in the region all the way down. A dataset's pin to a plant yields to that
market too ("pin yielded to market"), unless the build marked it fixed (`atlas pin fixed`, a
technical reason such as a grade or an integrated site). The report names, per link, the
region requested and used and flags every fallback with its reason; `report.regional("<activity code>")` gives the
share of an activity's Atlas inputs, down its chain, that are regional, fell back or are plants.
Without `location`, the build's links stay (each activity at its own location).

A market's route without an Atlas process (`route:<technology>`) links to the background
stand-in the build names (the product's background market, default variant), reported in
`report.route_stand_ins` as an estimate; without one (the open variant) it is left out of the
market, a cut-off listed in `report.route_gaps`, never renormalised. `report.chains(limit=1000)`
gives the first supply-chain paths and `report.chain_summary()` one bounded line per top
activity, which `summary()` prints when a database has more than 200 paths.

The unallocated multi-output datasets (`cheme-as-code-atlas-<version>-multifunctional.json`)
install as a Brightway `multifunctional` database, whose allocation you choose (exergy, mass,
energy, price where stated, the build's share); with each process's default it reproduces the
workbook. Needs the extra: `pip install "./python[multifunctional]"`.

```python
from cheme_as_code_lci import install_multifunctional

report = install_multifunctional("lci/", background="ecoinvent-3.11-cutoff", location="FR")
```

A database with mapping gaps (an exchange the build could not map, `lci/gaps.json`) is refused and
nothing is written; `leave_out_gaps=True` installs it without those exchanges (they count as
nothing, so the activities that reach them score low) and lists them in `report.gaps_left_out`,
as the EcoSpold2 archive and the results table leave them out.

## The open variant

The open build (`cheme-as-code-atlas-<version>-open`) needs no background database and no
biosphere3: its elementary flows are the US EPA's FEDEFL 1.4.0 and it carries the factors of the
IPCC AR6 GWP100 and GWP20, of TRACI 2.2 (particulate matter, acidification, ozone formation, ozone
depletion) and of the cumulative energy demand.
Trace air emissions (#1817) are inventory only. No human toxicity or freshwater ecotoxicity method is installed.

```python
import bw2calc as bc

report = install("dist/lci", location="FR")    # background="open" may be given; flows="open"
# -> biosphere database "fedefl-1.4.0" and the methods
#    ("ChemE-as-Code", "IPCC AR6", "climate change", "GWP100") and ("...", "GWP20"), and the particulate matter method
#    ("ChemE-as-Code", "TRACI 2.2", "human health particulate air", "PM2.5-eq"), its "acidification air", "SO2-Eq",
#    "photochemical ozone formation air", "O3-Eq" and "ozone depletion air", "CFC-11-Eq", and the cumulative energy demand in MJ
#    ("ChemE-as-Code", "CED 1.0", "cumulative energy demand", "fossil"), "nuclear", "renewable" and "total"
lca = bc.LCA({act: 1}, ("ChemE-as-Code", "IPCC AR6", "climate change", "GWP100"))
```

Report this GWP100 value as a **screening-level result** alongside
`report.screening_shares[(process_id, dataset_id)]`. Both `install` and
`install_multifunctional` report the fraction of distinct nonzero direct technosphere
keys supplied by proxies (including unit conversions) or screening open activities.
Only proxies count in the default variant. This fraction measures input coverage,
not the share of GWP100.

`flows="biosphere3"` links the same open technosphere to the project's biosphere3 through the
crosswalk the build carries, so that ecoinvent's LCIA methods apply; `methods=False` writes no
method. The default (ecoinvent) build installs exactly as above.

## Licence

This package is under the [MIT License](LICENSE), so that you can use the data installer in any
workflow. The rest of the repository is not: see [`../NOTICE`](../NOTICE). The LCI database it
installs is under CC BY 4.0.
