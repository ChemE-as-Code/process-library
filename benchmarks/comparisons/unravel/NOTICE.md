# Third-party data in this folder

`reference.json` and the external values in `comparison.json` and `comparison.md` are derived
from the following UNRAVEL process datasheets (TU Delft, Zenodo community
[`vici_unravel`](https://zenodo.org/communities/vici_unravel)), each licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):

| label | record | authors | DOI |
|---|---|---|---|
| BM61 | ACS-based BM61. Isobutene production (360 kt) | Stepchuk, I.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14826089](https://doi.org/10.5281/zenodo.14826089) |
| BO1 | ACS-based BO1. Biomass FT+MTO production (water electrolysis workbook) | Manalal, J. T.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14893888](https://doi.org/10.5281/zenodo.14893888) |
| BP31 | ACS-based BP31. PG (31kt) & (80kt) production | Stepchuk, I.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14910522](https://doi.org/10.5281/zenodo.14910522) |
| BP32 | ACS-based BP32. PO (23kt) & (60kt) production | Stepchuk, I.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14910579](https://doi.org/10.5281/zenodo.14910579) |
| CO1 | ACS-based CO1. CO2 to olefin production (329kt/y Ethylene) | Manalal, J. T.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14894342](https://doi.org/10.5281/zenodo.14894342) |
| M6 | Fossil-based M6. MTBE production (400kt/y) | Tan, M.; Stepchuk, I.; Manalal, J. T.; Ibarra González, P.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14825922](https://doi.org/10.5281/zenodo.14825922) |
| MO1 | ACS-based MO1. MTO production (314kt/y Ethylene) | Manalal, J. T.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14894523](https://doi.org/10.5281/zenodo.14894523) |
| O1 | Fossil-based O1. Olefin production (3000kt/y Naphtha) | Manalal, J. T.; Tan, M.; Stepchuk, I.; Ibarra González, P.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14825234](https://doi.org/10.5281/zenodo.14825234) |
| P1 | Fossil-based P1. PO/TBA production (PO:250/TBA:603 kt) | Tan, M.; Stepchuk, I.; Manalal, J. T.; Ibarra González, P.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14825844](https://doi.org/10.5281/zenodo.14825844) |
| P3 | Fossil-based P3. PGME (90kt) production | Consonni, F.; Stepchuk, I.; Tan, M.; Manalal, J. T.; Ibarra González, P.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14906547](https://doi.org/10.5281/zenodo.14906547) |
| P31 | Fossil-based P31. PG (80kt) production | Stepchuk, I.; Manalal, J. T.; Tan, M.; Ibarra González, P.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14906587](https://doi.org/10.5281/zenodo.14906587) |
| PO1 | ACS-based PO1. Plastic pyrolysis (1055kt/y Naphtha) | Manalal, J. T.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14894590](https://doi.org/10.5281/zenodo.14894590) |
| U6 | Fossil-based U6.I1&2 LLPs production (1671 kt) | Tan, M.; Stepchuk, I.; Manalal, J. T.; Ibarra González, P.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14825977](https://doi.org/10.5281/zenodo.14825977) |

`reference.json` also carries the balances of the two open records that are not compared, because
no library process makes their product (same licence):

| label | record | authors | DOI |
|---|---|---|---|
| CP4 | ACS-based CP4. Polyol (70kt) production | Stepchuk, I.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14910447](https://doi.org/10.5281/zenodo.14910447) |
| P4 | Fossil-based P4. Polyol (70kt) production | Stepchuk, I.; Tan, M.; Manalal, J. T.; Ibarra González, P.; Pérez-Fortes, M.; Ramirez, A. | [10.5281/zenodo.14906619](https://doi.org/10.5281/zenodo.14906619) |

**Changes made.** Stream flows, net utility duties and the stated direct CO2 were read from the
"Mass balances" and "Energy balances" sheets, converted from kt/a and TJ/a to kg/a and MJ/a, and
recomputed per unit of product. A few single facts in the
notes and explanations of `pairs.yaml` (a route, a stream purity, the duty of one unit) come from the
other sheets of BM61, BP32, CO1 and U6, in our own words. No workbook, sheet text, flow diagram, Aspen diagram or
equipment list is copied. The stream names are the datasheets' labels, kept so that each value
can be found in its sheet.

**Not endorsed.** The comparison is the ChemE-as-Code library's own. The authors of the
datasheets have not reviewed it, and it does not imply their endorsement.
