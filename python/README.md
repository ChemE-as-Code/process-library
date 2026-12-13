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

The unallocated multi-output datasets (`cheme-as-code-atlas-<version>-multifunctional.json`)
install as a Brightway `multifunctional` database, whose allocation you choose (exergy, mass,
energy, price where stated, the build's share); with each process's default it reproduces the
workbook. Needs the extra: `pip install "./python[multifunctional]"`.

```python
from cheme_as_code_lci import install_multifunctional

report = install_multifunctional("lci/", background="ecoinvent-3.11-cutoff", location="FR")
```

## The open variant

The open build (`cheme-as-code-atlas-<version>-open`) needs no background database and no
biosphere3: its elementary flows are the US EPA's FEDEFL 1.4.0 and it carries the IPCC AR6
GWP100 and GWP20 factors.

```python
import bw2calc as bc

report = install("dist/lci", location="FR")    # background="open" may be given; flows="open"
# -> biosphere database "fedefl-1.4.0" and the methods
#    ("ChemE-as-Code", "IPCC AR6", "climate change", "GWP100") and ("...", "GWP20")
lca = bc.LCA({act: 1}, ("ChemE-as-Code", "IPCC AR6", "climate change", "GWP100"))
```

`flows="biosphere3"` links the same open technosphere to the project's biosphere3 through the
crosswalk the build carries, so that ecoinvent's LCIA methods apply; `methods=False` writes no
method. The default (ecoinvent) build installs exactly as above.

## Licence

This package is under the [MIT License](LICENSE), so that you can use the data installer in any
workflow. The rest of the repository is not: see [`../NOTICE`](../NOTICE). The LCI database it
installs is under CC BY 4.0.
