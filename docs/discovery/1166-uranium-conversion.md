---
stage: design-brief/v1
issue: 1166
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
# Uranium conversion (ore concentrate to natural UF₆)

[Issue #1166](https://github.com/ChemE-as-Code/process-library/issues/1166) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

**Select the wet route as run by Orano in France**, from ore concentrate through UF₄ at Malvési to UF₆ at
Tricastin. It is the only case found with recent output and energy published by the operator, and INL also takes the wet
route as its reference because most plants use it [2, PDF p. 45]. The dry route (Metropolis, USA) is the comparison case.

This brief stays at the level of published, aggregate flows. Operating conditions, equipment and
reactor design are left out on purpose. It gives no safety, safeguards or compliance assurance.

## Scope

| Step | Status |
| --- | --- |
| **Conversion**, concentrate to UF₆ | **This brief** |
| Enrichment | **OUT OF SCOPE for this library**, by maintainer decision on #1166. Separative work, cascades, equipment, throughput and energy are not gaps to be filled |
| Fuel fabrication, enriched UF₆ to finished assemblies | Separate brief, to have its own issue. It takes enriched UF₆ as a declared black-box input and states the assay with its source |
| Mining, milling, reprocessing, reactor operation, disposal | Excluded |

- **Functional unit:** 1 kg of uranium (kg U) in natural UF₆, filled in transport cylinders at the plant gate.
  This is 1.479 kg of UF₆ (*calculated*). The uranium keeps its natural isotopic composition throughout.
- **Battery limits:** from received drums of concentrate to filled cylinders. Fluorine production from HF is inside,
  as in [2, PDF p. 44]. So are nitric acid recovery, off-gas washing and effluent treatment.
  The transfer of UF₄ between the two sites is inside too, but its distance and burden are **OPEN**.
- **Product quality:** INL gives at least 99.99% purity as the need of the next step [2, PDF p. 44]. The product
  specification itself was not read, so its impurity limits are **OPEN**.

## Route

| Step | Wet route (selected) | Dry route (comparison) |
| --- | --- | --- |
| 1. Purification | Concentrate dissolved in nitric acid, uranium extracted with tributyl phosphate in a hydrocarbon | None at this point |
| 2. Oxide | Uranyl nitrate decomposed to UO₃, then reduced to UO₂ | Concentrate ground and reduced to UO₂ |
| 3. Hydrofluorination | UO₂ and HF give UF₄ and water | Same |
| 4. Fluorination | UF₄ and F₂ give UF₆. The F₂ is made on site by electrolysis of HF | Same |
| 5. Final purification | None | Distillation of UF₆ |

The steps are from [2, PDF p. 44]. At Malvési, thermal denitration fired with natural gas replaced
precipitation with ammonia in 2016, and nitrous vapours are turned back into nitric acid for the dissolution step
[4, PDF p. 5]. **Chemical figures from before 2016 therefore describe a different plant.**

## Scale

| Site | Published output | Uranium content (*calculated*) |
| --- | ---: | ---: |
| Malvési, 2023 | 10,368 t UF₄ [4, PDF p. 6] | 7,859 t U |
| Philippe Coste plant, Tricastin, 2023 | 10,060 t natural UF₆ [5, PDF p. 15] | 6,802 t U |
| Metropolis, USA | 15,000 t/a authorised capacity [6]. The notice does not say if this is U or UF₆ | **OPEN** |

The two French outputs differ by about 1,060 t U. The reports do not explain it. Stock changes are likely (**ASSUMED**),
so the ratio must not be read as a yield. We read the tonnages as mass of UF₄ and UF₆, not of uranium (**ASSUMED**).

## Material balance

**Molar mass basis for every calculated quantity in this brief:** the IUPAC abridged standard atomic weights [7],
in g/mol: H 1.008, N 14.007, O 15.999, F 18.998, Ca 40.078, U 238.03. They give HF 20.006, H₂O 18.015, NH₃ 17.031,
CaF₂ 78.074, UF₄ 314.02, UF₆ 352.02 and U₃O₈ 842.08. Uranium is 75.80% of UF₄ and 67.62% of UF₆ by mass.
Calculations use unrounded values, and results are rounded only for display.

The table gives the theoretical minimum for the whole chain: pure U₃O₈, no uranium loss, no excess reagent and all
nitric acid recovered (all **ASSUMED**). Six HF are needed per uranium atom [1, PDF p. 72]. Four go in directly and two through F₂.

| Stream | kg per kg U (*calculated*) |
| --- | ---: |
| U₃O₈ in | 1.1792 |
| Oxygen taken up, U₃O₈ to UO₃ | 0.0224 |
| Hydrogen in, UO₃ to UO₂ | 0.0085 |
| HF in | 0.5043 |
| **Total in** | **1.7144** |
| UF₆ out | 1.4789 |
| Water out, reduction | 0.0757 |
| Water out, hydrofluorination | 0.1514 |
| Hydrogen out, electrolysis | 0.0085 |
| **Total out** | **1.7144** |

The internal F₂ demand is **0.160 kg per kg U**. The excess F₂ and its recovery are **OPEN**.
Real concentrate carries 1 to 20% impurities [2, PDF p. 44], which leave with the raffinate and are not in the table.

### Published chemical use

| Input, kg per kg U | Operator data, 2008 [1, PDF p. 72] | Wet model plant [2, PDF p. 47] | Use |
| --- | ---: | ---: | --- |
| HF | 0.69 (0.6862 before rounding) | 0.58 | Take 0.58, with 0.50 to 0.69 as the range |
| Nitric acid | 2.07 | 0.90, of which about 45% is fresh | 0.41 fresh (*calculated*). The present Malvési figure is **OPEN** |
| Ammonia | 0.54 | 0.415, for reduction gas | See below |
| Potassium hydroxide | — | 0.117 | Off-gas washing |
| Tributyl phosphate | — | 0.0235 | Assumes 1% of the inventory lost per year |
| Hexane | — | 0.037 | Same assumption |
| Ammonium sulfate, sodium hydroxide, barium carbonate | — | 0.015, 0.009, 0.005 | Minor |

- **The model plant is a 1983 design study** quoted by INL. Its HF figure is the stoichiometric need plus an assumed 15%, not a measurement.
- **The 2008 figures** are INL's division of the operator's site totals by the uranium in 12,300 t of UF₆. They predate the new Malvési plant.
  For HF, 5,707 t over 8,317 t U (12,300 × 0.6762) is **0.6862 kg per kg U** (*calculated*), which INL prints as 0.69.
- **Ammonia:** the hydrogen for the reduction needs only 0.048 kg of ammonia per kg U (*calculated*). The model plant's
  0.415 also covers the nitrogen in its feed gas. The present demand is **OPEN**.
- **Do not use the dry-route HF figure.** INL lists 0.281 kg per kg U [2, PDF p. 180], but this is scaled from site
  inventory and is below the 0.504 needed by stoichiometry.

### Fluorine that does not reach the product

The excess is the HF used less the stoichiometric 0.5043 kg. If all of it were neutralised with lime (**ASSUMED**, upper
limit for CaF₂), each kg of HF would give 78.074 / (2 × 20.006) = 1.9513 kg of dry CaF₂.

| kg per kg U (*calculated*) | HF used | Excess HF | CaF₂ if all neutralised |
| --- | ---: | ---: | ---: |
| Model plant | 0.5800 | 0.5800 − 0.5043 = **0.0757** | 0.0757 × 1.9513 = **0.148** |
| Operator data, 2008 | 0.6862 | 0.6862 − 0.5043 = **0.1819** | 0.1819 × 1.9513 = **0.355** |

The 2008 row uses the unrounded 0.6862. Starting from the rounded 0.69 would give 0.186 kg of HF and 0.362 kg of CaF₂,
about 2% more, which is rounding error and not a different result.

In practice the excess leaves as weak acid for sale or as fluoride waste. The Tricastin plant does list calcium fluoride and potassium
fluoride among its outputs [5, PDF p. 14], without tonnages. The real split is **OPEN**.

## Energy

**The literature disagrees by a factor of about seven on heat. The lower figures are the better ones.**

| Source | Electricity, kWh/kg U | Natural gas, MJ/kg U | Total direct, MJ/kg U |
| --- | ---: | ---: | ---: |
| Metropolis, dry route, plant data 2007–2010 [2, PDF p. 180] | 6.8 | 166 | **191** |
| Model plant, half wet and half dry, 1974 [2, PDF p. 47] | 11.0 | 134 | **173** |
| French design study for reprocessed uranium [3, PDF p. 16] | 28.1 | 71 | **172** |
| Average of a literature review, 2010 [1, PDF p. 69–70] | 15 | 1,202 (all heat) | 1,256 |

Gas volumes are converted at 36.4 MJ/m³, the factor INL uses [2, PDF p. 115]. The totals count electricity at 3.6 MJ/kWh.

- **Reject 1,202 MJ/kg U.** The 2010 review found no plant data and averaged earlier studies. One of these is a 1975 study
  whose gas use is 33,900 m³/t U [2, PDF p. 209], or 1,234 MJ/kg U. INL's 2013 report did not use that value, and the plant data do not support it.
- **The review's explanation does not hold either.** It calls the two fluorination reactions endothermic, but prints
  negative enthalpies for both, −229 and −233 kJ/mol [1, PDF p. 68]. They release heat.

### Check against the French plants

Malvési reports energy and water for the whole site [4, PDF p. 26–27]. We divide by the uranium in its UF₄ (*calculated*).

| Per kg U in UF₄ | 2021 | 2022 | 2023 |
| --- | ---: | ---: | ---: |
| Electricity, kWh | 5.7 | 5.5 | **5.1** |
| Natural gas, kWh | 11.9 | 10.0 | **8.2** |
| Fuel oil, kWh | 0.4 | 0.3 | 0.3 |
| Total, MJ | 65 | 57 | **49** |
| Water withdrawn, L | 50 | 49 | 40 |

- **The gas figure was still falling.** An electric unit replaced a gas burner in August 2023. The operator expects
  10 GWh less gas and 3.5 GWh more electricity from it.
- **These are upper values for the UF₄ step,** because they include the site's waste management and a UO₂ workshop that was starting up.
- **Fluorine cells:** the [#1002 brief](1002-fluorine.md) gives 15.5 kWh of grid electricity per kg F₂, from assumed cell data.
  At 0.160 kg this is **2.5 kWh per kg U**. The sum with Malvési is 7.6 kWh per kg U,
  near the Metropolis and 1974 figures.
- **The rest of the Tricastin plant is OPEN.** We found no separate energy figure for it in [5]. The French total is therefore incomplete.

**Starting values for a model:** 7.6 kWh of electricity and 8.2 kWh (30 MJ) of natural gas per kg U, plus the Tricastin utilities.
Use 191 MJ per kg U as the high case.

## Emissions and waste

- **CO₂ from natural gas:** 8.2 kWh at 0.202 kg/kWh (**ASSUMED**, usual factor on the lower heating value) gives about 1.7 kg per kg U (*calculated*).
  The basis of the reported gas energy is not stated.
- **Nitrate effluent:** this is the main legacy of the wet route. Malvési holds about 400,000 m³ of nitrate liquor from more than
  60 years [4, PDF p. 26]. The nitrate released per kg U today is **OPEN**.
- **Solid residues:** sludge from purification stays on site. The rate per kg U is **OPEN**.
- **Radioactivity and dose:** **OPEN**. The sources contain figures, but we did not check their basis and give none here.

## Library links

| Entry | Connection |
| --- | --- |
| `hydrogen-fluoride-1` | Supplies HF. 0.58 kg needs about 1.2 kg of fluorspar at that entry's 2.08 kg/kg (*calculated*) |
| [#1002](1002-fluorine.md), fluorine | The cell section. Here it is captive and must not be counted twice |
| `nitric-acid-1`, `ammonia-1` | Make-up acid and reduction gas. Check the acid strength before linking |
| `phosphoric-acid-purified-1` | Excludes uranium. Uranium recovered from phosphoric acid would be another source of concentrate, not modelled here |
| `uranium-hexafluoride` in `lci/open/coverage/candidates.yaml` | Its 20 kg CO₂e/kg is an assumed ranking value. This brief gives the first sourced inputs to replace it |

No library data were changed.

## Open points

1. Energy and utilities of the UF₆ plant at Tricastin.
2. Present HF, nitric acid and ammonia use of the French plants, after the 2016 change.
3. Fate of excess fluorine: weak acid sold, CaF₂ and potassium salts.
4. Nitrate and sludge per kg U.
5. Documents we could not read. The NRC site refused our crawler, so the 2019 environmental assessment of Metropolis
   (ML19273A012) was not opened. The NETL unit processes on EDX were refused as well.

## Priority recommendation

**Keep P3.** The material balance closes and the energy range is now narrow enough for a concept-stage inventory of
conversion alone. Settle points 1 to 3 first, and model the fluorine cells under #1002 before this process.
A library entry must end at the natural UF₆ cylinder. Fuel fabrication needs its own issue.

## Source register

Read on 2026-12-30. Facts are restated in our own form. PDF pages count from the first page of the file.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | Schneider, Carlsen, Tavrides, [INL/EXT-10-20652](https://inldigitallibrary.inl.gov/sites/STI/STI/4731816.pdf), August 2010, chapter 4 | 2008 chemical use, literature energy | US national laboratory report, no licence stated. Facts only |
| 2 | [INL/EXT-14-32302](https://inldigitallibrary.inl.gov/sites/sti/sti/6102000.pdf), July 2013, section 5.3, appendices E and H | Route, model plant, dry-route data | As 1. It quotes AEC 1974, ORNL 1983, Rotty 1975 and Enercon 2012, which we did not read |
| 3 | [INL/EXT-21-61659, Module B](https://fuelcycleoptions.inl.gov/Shared%20Documents/2020_Module_B.pdf), February 2021, p. B-8 | Energy comparison | As 1 |
| 4 | Orano, [Malvési site report 2023](https://cdn.orano.group/orano/docs/default-source/orano-doc/groupe/publications-reference/tricastin---malv%C3%A9si-2023/ora_malvesi-tsn_2023_vf.pdf) (French) | UF₄ output, energy, water, process changes | Operator copyright. Facts only |
| 5 | Orano, [Tricastin figures 2023](https://cdn.orano.group/orano/docs/default-source/orano-doc/groupe/publications-reference/tricastin---malv%C3%A9si-2023/supp_orano_tsn-chiffres_2023.pdf) (French) | UF₆ output, flows of the plant | Operator copyright. Facts only |
| 6 | US NRC, [84 FR 55339](https://www.govinfo.gov/content/pkg/FR-2019-10-16/html/2019-22550.htm), 16 October 2019 | Metropolis licence and capacity | US government work, public domain |
| 7 | IUPAC CIAAW, [Abridged standard atomic weights, 2024](https://www.ciaaw.org/abridged-atomic-weights.htm) | Molar masses | Facts only |

USLCI and ProBas are leads only. We did not open their datasets. The three Ullmann articles cited on the issue were not used.
No tables, figures or passages are reproduced.
