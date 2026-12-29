# Carbon monoxide from natural gas by partial oxidation and a cold box

**Unreviewed discovery brief · P3** for [#893](https://github.com/ChemE-as-Code/process-library/issues/893)
and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Calculation maturity and review are not assessed.

**Recommendation.** Model pipeline-grade CO of at least 99 mol%, made by partial oxidation (POX) of
natural gas with oxygen, CO2 removal and cryogenic partial condensation, with hydrogen as co-product.

- This route runs at La Porte, Texas, at about 37 t/h of CO (calculated from [1, p. 2]).
- One open patent gives a matched reactor balance [2, Table 1], a second gives product limits and
  compressor power for the cold box [3, Tables 1–2].
- Per tonne of contained CO the screening balance needs **621 kg natural gas and 740 kg oxygen**, and gives
  122 kg hydrogen.
- **Nitrogen decides the grade.** It leaves with the CO unless a nitrogen column is added. The base case reaches
  99.2 mol%, too low for two library consumers that ask for 99.5 and 99.8 mol%.

Numbers in square brackets point to the source register. "Calculated" values are ours. **ASSUMED** values
have no source.

## Product, feed and outlet

| Item | Proposed basis | Evidence |
| --- | --- | --- |
| Product | Dry gaseous CO, at least 99.0 mol%, remainder mainly nitrogen | **ASSUMED**, set by the nitrogen check below |
| Impurity limits | CH4 5 ppm, H2 50 ppm | [3, col. 11, Table 1], nominal conditions of a simulated plant. Water, CO2, sulfur, oxygen and metal carbonyl limits are open |
| Delivery pressure | 150 psia, about 10.3 bar(a) | [3, col. 11, Table 1] |
| Outlet | Plant fence, into a CO pipeline to several consumers | La Porte delivers CO and hydrogen by pipeline to off-site customers [1, p. 2] |
| Feed | Natural gas with 86.08 mol% CH4, 8.02 % C2H6, 2.66 % C3H8, 1.12 % heavier alkanes, 1.61 % CO2 and 0.52 % N2 | [2, cols. 9–10, Table 1, streams 1–4] |
| Oxidant | 99.5 mol% oxygen, remainder counted as nitrogen | [2, cols. 9–10, Table 1, stream 28] |
| Functional unit | 1 t of CO contained in the product gas | **ASSUMED** |

No open buyer specification for pipeline CO was found. The limits from [3] are design values, not a sales
specification.

## Routes and demonstrated scale

The flow in t/h for La Porte uses 379.5 standard cubic feet per lb-mol (60 °F, **ASSUMED**, the permit does not
state it). At 68 °F the result is 1.5 % lower. Flows in Nm³ use 22.414 m³/kmol.

| Route | Demonstrated scale found | Decision |
| --- | --- | --- |
| **Non-catalytic POX of natural gas**, water wash, monoethanolamine (MEA) wash, cold box, PSA for hydrogen | Air Products La Porte, unit HyCO-3: about 26.5 million standard cubic feet per day (MMSCFD) of CO, or 37 t/h, with 50.9 MMSCFD hydrogen and 5 MMSCFD synthesis gas [1, p. 2] | **Reference case.** Operating scale and matched open data |
| Autothermal reforming of natural gas with CO2 feed, amine wash, cold box, PSA | HyCO4 at La Porte is described in the operating permit [1, p. 2], which gives no rate. The owner announced a La Porte plant of over 30 MMSCFD in 2023 [5]. No source read links the two or reports output | Alternative. No open balance read |
| Steam reforming of natural gas with CO2 recycle, amine wash, membrane, cold box, PSA | Freeport HyCO Plant, Texas [4, p. 2]. The permit gives no CO rate | Alternative. Basis of the library's Tier 0 estimate. Makes more hydrogen per tonne of CO |
| Low-steam ("dry") reforming with imported CO2 | Supplier brochure: pilot reformer at Pullach, 2016–2017, then an industrial-scale plant, 2017–2018 [6, p. 7]. No capacity found | Not selected. No rate, no balance |
| CO2 electrolysis, solid oxide cells | Supplier article: 12 Nm³/h, about 15 kg/h, at La Porte since January 2016. Units offered up to 200 Nm³/h [7, p. 45] | Not selected. About 2,500 times smaller than the reference unit |
| CO2 electrolysis, low-temperature cells | Two pilot skids of 0.1 kg/h in `co2-electrolysis-bpm-1`, design duty only | Covered by its own folder |

The issue suggested high-purity CO separated from synthesis gas. This case keeps that and fixes the gas source.
Natural gas POX has a lower hydrogen to CO ratio (1.6 to 1.8 [2, col. 1, ll. 58–60]) than steam
reforming, where CH4 + H2O → CO + 3 H2 gives 3. Residue or coal gas has more CO, but brings sulfur, soot
and ash.

Absorption in copper(I) solutions, pressure swing adsorption and off-gas recovery are named in the issue's
encyclopedia notes. No open scale or balance was searched for them here.

## Overlap in the library

Checked against `coverage.yaml`, `lci/open/` and `processes/`. No entry makes purified CO above pilot scale.

| Existing work | Relation |
| --- | --- |
| [co2-electrolysis-bpm-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/co2-electrolysis-bpm-1) | The only CO product in `coverage.yaml` (`carbon-monoxide-co2-electrolysis`). Pilot scale |
| `carbon-monoxide-natural-gas-steam-reforming` in `lci/open/chemicals-feeds-b.yaml` | Tier 0 estimate for a different reactor route. Keep. Compared below |
| [hydrogen-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) (#117) | Shifts its CO to hydrogen and exports none. Reusable: PSA and desulfurisation basis |
| [syngas-residue-pox-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/syngas-residue-pox-1) (#1481) | Mixed gas with 50.0 mol% CO and about 4 ppm H2S. No CO/H2 split. Its gasifier model is the nearest template. Could feed the same cold box after deeper purification |
| [acetylene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetylene-1) | Exports synthesis gas with H2/CO 2.15 as co-product. Possible alternative feed |
| [acid-gas-removal-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acid-gas-removal-1), [carbon-capture-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | Unit models for physical and MEA washes. Neither is at these conditions |
| [asu-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | Oxygen supplier, at least 99.5 mol% at 30 bar(g). It has no argon column, so part of the impurity is argon |
| #1305 (coal gasification), #1034 (hydrogen purification) | Coal gas source and hydrogen finishing stay there |

### Consumers waiting for this product

| Process | CO assumed there | Met by the base case? |
| --- | --- | --- |
| [acetic-acid-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/acetic-acid-1/DESIGN.md), D-005 | 98.5 mol%, 32 bar(a), with 0.3 % H2 used in its hydrogen balance | Purity yes. Needs compression and a hydrogen check |
| [formic-acid-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/formic-acid-1/DESIGN.md), D-003 | 99 mol%, dry, 2 bar(a) | Yes, if water and CO2 limits are confirmed |
| [formamide-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/formamide-1/DESIGN.md) | 99 mol%, dry, 2 bar(a) | As above |
| [formate-salts-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/formate-salts-1/DESIGN.md) | 98 mol% | Yes on purity |
| [dmf-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/dmf-1/DESIGN.md), D-004 | 99.5 mol%, 0.3 % N2 | **No**, nitrogen too high |
| [phosgene-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/phosgene-1/DESIGN.md), D-003 | 99.8 mol%, 4 bar(a) | **No**, nitrogen too high |
| [ethylene-glycol-syngas-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethylene-glycol-syngas-1/DESIGN.md) | At least 99 mol%. Its supply table records CO as a **gap for #893** and warns that hydrogen in CO reduces coupling activity | Purity yes. Its hydrogen limit must be compared with 50 ppm |
| [ibuprofen-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ibuprofen-1), [pivalic-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pivalic-acid-1) | CO feed, grade not compared here | Open |

`2-ethylhexanol-1`, `n-butyraldehyde-1` and `oxo-butanols-1` need mixed H2/CO gas, and `methanol-1` needs
hydrogen-rich gas. They could take a blend or a side stream, not the pure product.

## Battery limits and block outline

**Inside:** feed desulfurisation, POX reactor, gas cooling, carbon wash, CO2 removal, drying, cold box, CO and
hydrogen compression, hydrogen PSA, tail-gas recycle, flare.
**Outside:** gas supply, air separation, power, pipeline, use of the fuel gas.

```text
natural gas -> desulfurise -> POX reactor -> cool, raise steam -> water wash -> MEA wash -> dryer -> cold box -> CO product
oxygen ----------------------^                    |                  |            |                 |  |
                                              condensate        carbon-bearing   CO2                |  +-> heavies (CH4, CO) -> fuel gas
                                                                water           outlet              v
                                                                                          crude H2 -> PSA -> hydrogen co-product
                                                                                                       |
                              syngas ahead of the cold box <- recycle compressor <- PSA tail gas, column overhead
```

- The unit sequence follows the permit [1, p. 2]. Desulfurisation, dryer and recycle placement are our additions.
  In [3] freezable components are removed upstream (col. 7, ll. 8–10) and PSA off-gas is recompressed into the feed
  (col. 8, ll. 10–14).
- Reactor conditions in [2]: natural gas at 300 °C and oxygen at about 270 °C, raw gas at about 1,305 °C and 34 bar
  (cols. 6–7 and Table 1).
- [3] starts at 508 psia, about 35 bar(a). The 34 bar reactor of [2] cannot supply that after pressure losses. Either the
  reactor pressure rises or the cold box is re-optimised.
- CO2 leaves the MEA regenerator. The permit does not say where the HyCO-3 stream goes. **ASSUMED** vented here.

## Screening balance per tonne of contained CO

**Step 1: check the reactor data.** [2, Table 1] gives molar flows and compositions. In kmol/h of atoms:

| Element | Natural gas (7,385 kmol/h) + oxygen (5,212 kmol/h) | Raw gas (24,262 kmol/h) | Difference |
| --- | ---: | ---: | ---: |
| C | 8,601.3 | 8,600.9 | −0.01 % |
| H | 31,420.2 | 31,424.1 | +0.01 % |
| O | 10,609.7 | 10,607.3 | −0.02 % |
| N | 128.9 | 131.0 | +1.6 % |

The nitrogen difference is within the rounding of 0.27 mol%. The text of [2] sends "portion 2" to the reactor, but
in the table stream 2 has only 1,200 kmol/h at 25 °C, while stream 4 has 7,385 kmol/h at 300 °C. Only the larger flow
closes carbon, so we use it. The data are a simulated design case, not plant measurements.

Raw gas in mol%: CO 33.83, H2 57.15, CO2 1.38, H2O 7.13, CH4 0.24, N2 0.27. H2/CO is 57.15 / 33.83 = 1.69.

**Step 2: split the raw gas.** All splits are **ASSUMED**:

- 98 % of the CO and 98 % of the hydrogen reach the products after tail-gas recycle. The rest goes to fuel gas.
- All CH4 goes to fuel gas, all CO2 to the CO2 outlet and all water to condensate.
- All nitrogen stays in the CO. This is the limiting case for a cold box without a nitrogen column.
- Soot, sulfur, dissolved gas and solvent losses are zero. The ppm-level impurities are left out.

CO made in [2]: 0.3383 × 24,262 × 28.010 / 1,000 = 229.9 t/h. At 98 % recovery 225.3 t/h is the divisor for every line.
Only ratios are used. The absolute size belongs to a synthetic fuels plant.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Natural gas | 620.77 | CO in product | 1,000.00 |
| Oxygen, 99.5 mol% | 739.76 | Nitrogen in product | 8.15 |
| | | Hydrogen co-product | 121.59 |
| | | Fuel gas: 20.41 CO, 2.48 H2, 4.15 CH4 | 27.04 |
| | | CO2 outlet | 65.40 |
| | | Condensate | 138.32 |
| **Total** | **1,360.53** | **Total** | **1,360.50** |

Residual: 1,360.53 − 1,360.50 = 0.03 kg. It comes from the reactor data. The splits close by
construction and are no independent check.

| Carbon, kmol | In | CO product | Fuel gas | CO2 outlet | Out − in |
| --- | ---: | ---: | ---: | ---: | ---: |
| | 38.18 | 35.70 | 0.99 | 1.49 | 0.00 |

**Product purity.** 35.70 kmol CO with 0.291 kmol N2 is **99.19 mol% CO**.

**Direct CO2.** Burning the fuel gas gives 20.41 × 44.009 / 28.010 + 4.15 × 44.009 / 16.043 = 43.5 kg CO2. With the
CO2 outlet this is about 109 kg/t. Fired preheat, regeneration heat, flaring and purchased power are not in it.

### What moves the result

| Change | Effect, calculated |
| --- | --- |
| CO recovery 95 % (**ASSUMED**) | Natural gas 640 kg, oxygen 763 kg |
| CO recovery 99.5 % (**ASSUMED**) | Natural gas 611 kg, oxygen 729 kg |
| Nitrogen in natural gas above about 0.75 mol% | CO falls below 99.0 mol% without a nitrogen column |
| Nitrogen at 1.5 mol%, as assumed in `hydrogen-1` | About 98.3 mol% CO. A nitrogen column becomes necessary |
| All CO2 returned and converted by CO2 + H2 → CO + H2O | At most 42 kg more CO and 3 kg less hydrogen per tonne. An upper limit, not a prediction |

The nitrogen lines hold the kmol of gas per tonne constant. [3, col. 9, ll. 5–7] foresees an extra column for light
components such as nitrogen. Argon from the oxygen needs its own check.

**Check against the plant.** HyCO-3 products give H2/CO = 50.9 / 26.5 = 1.92, without the 5 MMSCFD of
synthesis gas of unknown composition. Counting that gas as pure CO or pure hydrogen gives 1.62 to 2.11. The value of 1.69
lies inside, but the range is too wide to validate the balance.

## Energy

Only the separation section has a sourced figure. [3, cols. 11–12, Table 2] simulates a plant with a nominal 10,000 Nm³/h CO
(12.5 t/h), including the recycle, CO and hydrogen compressors:

| Refrigeration | Shaft power, hp | kWh per t CO, calculated | Liquid nitrogen, kg per t CO, calculated |
| --- | ---: | ---: | ---: |
| Hydrogen expander | 3,371 | 201 | 0 |
| Impure CO expander, case 2 | 3,077 | 184 | 6 |
| Impure CO expander, case 1 | 2,901 | 173 | 17 |
| Liquid nitrogen only | 2,838 | 169 | 35 |

Conversion: hp × 0.7457 / 12.50 t/h. The feed there has no nitrogen or argon and H2/CO 1.80, so a real feed needs a new
simulation. These values cover all products and are not allocated. The nominal flows are rounded: the feed holds
9,970 Nm³/h CO for 10,000 Nm³/h product, so no recovery can be derived from them.

**Open:** oxygen compression, MEA regeneration heat, steam raised from the raw gas, preheat fuel, dryer
regeneration, cooling water, motor efficiency and the power behind the liquid nitrogen.

## Allocation between CO and hydrogen

The plant sells two products, and the choice changes the result more than any split above. Shares per tonne of CO:

| Basis | CO | Hydrogen |
| --- | ---: | ---: |
| Mass (1,000 and 121.6 kg) | 89 % | 11 % |
| Lower heating value (282.9 and 241.8 MJ/kmol [8]) | 41 % | 59 % |
| Amount of substance (35.7 and 60.3 kmol) | 37 % | 63 % |
| Feed carbon | 100 % | 0 % |

**Open question for the reviewer:** which basis should apply, and should it match `hydrogen-1` and
`syngas-residue-pox-1`? The latter allocates its steam by exergy. Report the unallocated inventory first.
Fuel gas gets no credit here.

## Comparison with the Tier 0 estimate

| Per kg CO | This screen, unallocated | Tier 0, steam reforming |
| --- | ---: | ---: |
| Natural gas as feed, kg | 0.621 | 0.573, stoichiometric and charged to CO |
| Oxygen, kg | 0.740 | none |
| Reaction water, kg | none fed | 0.643 |
| Hydrogen made, kg | 0.122 | 0.216 |
| Reaction heat | From partial combustion | 7.56 MJ from a gas furnace, mass-allocated |
| Electricity, kWh | 0.17–0.20, separation only | 0.41, mass-allocated share of an ASSUMED 0.5 |

These are different routes, so neither corrects the other. The Tier 0 estimate counts no CO2 from the shift reaction and
no CO loss. No change to it is proposed.

## Safety and emissions

- **CO** is a toxic gas with a US workplace limit of 50 ppm over 8 h [9]. For transport it is a toxic gas with a flammable
  subsidiary hazard, UN1016 [10].
- **Hydrogen and oxygen** are both present at pressure. Oxygen compression, burner trips and reverse flow need a dedicated review.
- **Cold box.** A leak can release CO into the insulated casing. At Freeport it is captured and vented through a stack [4, p. 2].
- **Metal carbonyls.** Pressurised CO can form them with iron and nickel. Materials and product limits are open.
- **Outlets to quantify:** CO2 vent, flare, wash water with carbon, amine waste, deaerator vent, fugitive CO.

**Not assessed:** relief loads, gas dispersion, inventory limits, regulatory status.

## Evidence still needed

**Tier 1**

1. A plant or design inventory per tonne of CO with recovery, power, steam and fuel balance.
2. Heat demand of the CO2 wash, oxygen supply energy, and flare and vent rates.
3. A choice of site, gas composition, CO2 destination and allocation basis.

**Tier 2**

1. A POX model checked against [2, Table 1], with soot, sulfur and heat loss.
2. A cold-box simulation with validated CO/H2/CH4/N2/Ar equilibria, the recycle loop closed, and the 5 and 50 ppm limits met.
3. A decision on a nitrogen column, from the purity the consumers need.
4. CO2 wash, dryer and PSA performance at the chosen pressure.
5. A buyer specification for water, CO2, sulfur, oxygen and carbonyls.

## Source register

All sources were read on 2026-12-29. Only facts are restated. No text, table or figure was copied and no
licensed-database value was used.

| No. | Source | Read | Reuse limits |
| --- | --- | --- | --- |
| 1 | Texas Commission on Environmental Quality (TCEQ), [Statement of Basis, permit O1249, Air Products La Porte](https://www.tceq.texas.gov/assets/public/permitting/air/publicnotice/37902sob.pdf), 27 March 2026 | Process description, pp. 2–3 | [TCEQ policy](https://www.tceq.texas.gov/help/policies/linking_policy.html): site content is public domain unless noted |
| 2 | R. J. Allam and others, Air Products, [US 6,534,551 B2](https://patentimages.storage.googleapis.com/pdfs/US6534551.pdf), 2003 | Cols. 1–2 and 6–10, Table 1 read from the page image | US patent text, [USPTO terms](https://www.uspto.gov/terms-use-uspto-websites): typically no copyright restriction |
| 3 | Air Products, [US 6,266,976 B1](https://patentimages.storage.googleapis.com/pdfs/US6266976.pdf), cryogenic H2 and CO production, 2001 | Cols. 7–12, Tables 1–2 checked on the page image | As 2 |
| 4 | TCEQ, [Statement of Basis, Freeport HyCO Plant](https://www.tceq.texas.gov/assets/public/permitting/air/publicnotice/37704sob.pdf) | Process description, pp. 2–3 | As 1 |
| 5 | Air Products, [press release, 8 May 2023](https://www.prnewswire.com/news-releases/air-products-announces-two-new-world-scale-carbon-monoxide-co-projects-to-expand-the-worlds-largest-co-pipeline-network-in-the-us-gulf-coast-301818628.html) | Announced capacity only | No open licence. Fact cited as deployment evidence, not used in the balance |
| 6 | Linde and BASF, [DRYREF and SYNSPIRE brochure](https://chemical-catalysts-and-adsorbents.basf.com/dam/jcr:1fecad6c-b499-4ba6-aeed-3e1130c06887/basf/chemical-catalysts-and-adsorbents/Syngas/DRYREF_SYNSPIRE_brochure_EN.pdf), 2019 | Development phases, PDF p. 7 | As 5. Supplier claim |
| 7 | Haldor Topsoe, [Small-Scale CO from CO2 using Electrolysis](https://www.topsoe.com/hubfs/2115834/CAMPAIGNS/eCOs/Haldor%20Topsoe%20India%20article.pdf), Chemical Engineering World, March 2017 | pp. 44–45 | As 5. Supplier claim |
| 8 | C. Bell and others, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, function `Hfg` | Formation enthalpies of CO, CO2 and water vapour (−110.525, −393.474 and −241.822 kJ/mol, method `ATCT_G`) | MIT |
| 9 | US OSHA, [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | CO limit | US federal regulation, public domain |
| 10 | US DOT, [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), 2023 edition | Entry for compressed CO | As 9 |

Molar masses use the library's atomic weights in `scripts/registry.py` (C 12.011, H 1.008, O 15.999, N 14.007).
Library facts come from the named folders, CC BY 4.0.

**Not used:** the Ullmann and Kirk-Othmer chapters are leads only and were not opened. The ATSDR toxicological profile linked in
the issue could not be downloaded, so nothing is taken from it. Database names in the issue gave no data.
