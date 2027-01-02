---
stage: design-brief/v1
issue: 1228
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Separated neodymium oxide from mixed chlorides

[Issue #1228](https://github.com/ChemE-as-Code/process-library/issues/1228) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3.
Unreviewed. No process ID reserved. Calculation maturity not assessed.

**Select the Nd/Pr split for a 99.9 wt% minimum Nd₂O₃ target.**
[US 2015/0104361 A1, stream 360 and subsequent calcination](https://patents.google.com/patent/US20150104361A1/en)
reports over 99.9% oxide purity in a different train. The dry mass specification here is
ASSUMED. The selected experiment falls just short on its printed assays even before
other impurities. Commercial deployment and product qualification remain OPEN.

## Where the product changes hands

| Material | Boundary and responsibility |
| --- | --- |
| Bulk mineral concentrate | Outside, upstream beneficiation. Concentrate assay and element distribution linked to this experiment are OPEN. No ore tonnage inferred. |
| Cracked mixed intermediate | Outside, upstream digestion, impurity removal and group separation must deliver the binary chloride feed below. Neither total rare-earth oxide (REO) in ore nor mixed NdPr counts as separated Nd₂O₃. |
| Individual oxide | #1228 here covers one solvent extraction split. Carry the Nd strip through proposed oxalate precipitation, filtration, washing and calcination to dry oxide. Keep the Pr-rich raffinate for separate recovery. |
| Nd metal | #1228 retains oxide-to-metal conversion as a separate future electrolysis balance. The [magnet brief](1636-rare-earth-magnets.md) estimates 527 kg Nd₂O₃ per tonne of magnet including reduction losses. Apply those losses once at the metal step. |
| Finished magnet | #1636 buys metal and owns alloying through coating and magnetisation. [#1194](1194-nickel-metal-and-alloys.md) concerns refined nickel potentially used downstream for coating. [#1623](1623-ferronickel.md) supplies an Fe-Ni alloy, outside both this split and the refined nickel specification. |

## Route decision

| Route | Demonstration and decision |
| --- | --- |
| Chloride solvent extraction with DODGAA in 1-hexanol | **Selected.** [US 8177881 B2, example 20](https://patents.google.com/patent/US8177881B2/en) gives a continuous 15 L/h feed test with both outlet assays and solvent recycle. Use 24 extraction, 24 scrub and 8 strip stages. |
| PC-88A in kerosene | Same patent, comparison following example 20, same feed rate and similar strip purity but 72 extraction and 72 scrub stages plus 8 strip stages. Retain as a comparison pending solvent cost and loss data. |
| Chelating elution on cation exchange resin | [US 2956858 A, fractionation examples](https://patents.google.com/patent/US2956858A/en) demonstrates kilogram quantities of heavy oxides including erbium oxide. Equivalent Nd/Pr throughput and yield remain OPEN. |

## One tonne of dry oxide at the indicated split

All flows below are calculated from example 20. ASSUMED for screening only,
both strip elements pass quantitatively to oxide and no other solids enter.
Use rounded formula weights equivalent to 168.24 g Nd₂O₃ per mol Nd and
170.24 g Pr₆O₁₁ per mol Pr. These are accounting equivalents throughout.

The feed contains 0.1 mol/L total rare earths in equal molar shares, hence
16.924 g REO/L, 49.70% Nd₂O₃ and 50.30% Pr₆O₁₁ by REO mass.
Multiply each concentration by its stream flow and oxide equivalent.
The 3 L/h strip carries 0.200 mol/L Nd and 0.0002 mol/L Pr, giving
0.101046 kg REO/h or 9,896.47 test hours per tonne. The 16.75 L/h
raffinate contains 0.0002 mol/L Nd and 0.040 mol/L Pr.

| Stream | kg Nd₂O₃ | kg Pr₆O₁₁ | kg REO |
| --- | ---: | ---: | ---: |
| Mixed feed | 1,248.74 | 1,263.58 | 2,512.32 |
| Oxide from strip | 998.99 | 1.01 | 1,000.00 |
| Raffinate | 5.58 | 1,128.80 | 1,134.38 |
| Unresolved feed less measured outlets | 244.17 | 133.77 | 377.94 |

The measured outlets account for only **84.96%** of feed REO. Including the
unresolved amount leaves 0.00 kg arithmetic residual. Keep that amount
unallocated until simultaneous assays, flow measurements and inventory changes
explain it. Apparent Nd recovery to strip is 0.60/0.75 = **80%**.
The calculated 99.8989 wt% oxide needs confirmation with unrounded assays
and a finished product analysis before claiming the target.

| Input per tonne | Calculation from example 20 | Interpretation |
| --- | --- | --- |
| HCl | 3 L/h × 4 mol/L × 9,896.47 h = 118.76 kmol | Gross strip acid |
| NaOH | 0.75 L/h × 4 mol/L × 9,896.47 h = 29.69 kmol | Gross base charge |
| DODGAA | 6 L/h × 0.3 mol/L × 9,896.47 h = 17.81 kmol | Circulation in 59.38 m³ organic phase |

Fresh extractant and diluent makeup, net acid and base after recovery,
scrub additions and finishing reagent demand are OPEN. Measure solvent
entrainment, mother liquor and wash losses, calciner dust and off-gas before
extending the REO check to a plant balance. No credit is taken for Pr stock.
