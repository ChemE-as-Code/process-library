# Alcohols: C13/C15 detergent oxo alcohol

**Reference case proposed for [#834](https://github.com/ChemE-as-Code/process-library/issues/834)**: 1 t of distilled C13/C15 primary alcohol, made from a C12/C14 alpha-olefin cut by cobalt hydroformylation, hydrogenation and distillation. The parent trackers are [#306](https://github.com/ChemE-as-Code/process-library/issues/306) (process development) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174) (future-process catalogue).

This is an unreviewed brief. No process ID is selected or reserved. Calculation maturity and review are **not assessed**. Numbers in parentheses such as (1) point to the [source register](#source-register). Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**.

**Main results, per tonne of alcohol:**

- **Olefin: 923 kg**, against 846 kg in theory. The overall yield is 91.7% (*calculated* from one patent example).
- **Carbon monoxide: 140 kg. Hydrogen: 20.6 kg**, about half of it used in each reaction step.
- **By-products: 42 kg of paraffins and 31 kg of heavy ends**, plus 10 kg of alcohol lost in distillation.
- **Reaction heat: about 1.1 GJ** to remove. Steam and power for the plant are **OPEN**.
- **The alcohol itself is on sale**, without ethoxylation: BASF lists it as C13-C15 Alcohol, CAS 85566-16-1 (14, 15).
- **The library has a feed, but not a ready one.** The C12–C14 cut of `linear-alpha-olefins-1` could give about 30 kt/a of this alcohol. It first needs a splitter that removes surplus C14 and the C16 olefin, which would otherwise become C17 alcohol.

## Why this product

"Alcohols" is a category, not a product. The short-chain, plasticiser and polyhydric alcohols have their own entries or issues. The gap is the **detergent range**, roughly C12 to C18, which feeds ethoxylates and sulfates.

Within that range this brief takes the **C13/C15 oxo alcohol**, for three reasons:

1. **The unethoxylated alcohol is a commercial product**; see the next section.
2. **One source covers feed, conversion, selectivity, work-up and product analysis.** That is US 7,183,446 B2 (1), and its olefin feed has the same 67:33 split.
3. **It does not repeat #979.** That issue covers fatty alcohols in general, where natural oils are the main feed. This brief takes the petrochemical oxo route and leaves the methyl ester route to #979.

### Evidence that the grade is sold

The product here is the **bare alcohol**, before any ethylene oxide is added.

| Evidence | What it shows | Source |
| --- | --- | --- |
| BASF product page | C13-C15 Alcohol is listed under its own name and CAS number 85566-16-1, as a mixture of tridecanol to pentadecanol isomers. Making surfactants with ethylene oxide is given as a *use* of it | (14) |
| BASF product table, May 2024 | The same product and CAS number, with formulas from C₁₃H₂₇OH to C₁₅H₃₁OH and no ethylene oxide units | (15) |
| BASF safety data sheet, December 2025 | Issued by BASF's petrochemicals division for this product. Content of "alcohols, C13-15-branched and linear" is at least 99% by mass | (16) |
| BASF surfactant guide | The separate Lutensol AO ethoxylates are based on a C13/C15 oxo alcohol with about 67% C13 and 33% C15 | (17) |

**What this does not show.** Sources 14 to 16 give no C13:C15 ratio, and the 99% covers the whole C13–C15 substance. That the alcohol sold is the same 67:33 material as the ethoxylate base is an **inference** from the shared supplier and name. No price, sales volume or sales specification was found.

## Routes and demonstrated scale

| Route | Feed | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Oxo, unmodified cobalt** | Linear olefins | Cobalt is the catalyst used for detergent-range olefins (3, p. 1338, footnote 2). BASF's oxo alcohol capacity at Ludwigshafen is put at 170 kt/a in 2000 and 310 kt/a in 2005 (3, p. 1338); its catalyst is not stated there | **Reference** |
| Oxo, cobalt with phosphine | Linear olefins | Shell lists 425 kt/a of higher alcohols at Geismar, plasticiser grades included (4). That Geismar uses this catalyst is an inference from Shell's patents (5, 6) | Variant with data below |
| Oxo, rhodium | Fischer-Tropsch or other olefins | The licensor reports one world-scale detergent alcohol plant on Fischer-Tropsch olefins (7, p. 7). Sasol's coal-based plant at Secunda opened in 2002 with 120 kt/a (8). That both describe the same plant is an inference | Variant with data below |
| Ziegler | Ethylene, aluminium | Sasol added a unit of 173 kt/a of alcohol and 32 kt/a of alumina at Lake Charles in 2020 (9) | Separate entry; shares chain growth with #1131 |
| Methyl ester hydrogenation | Palm kernel or coconut oil | The licensor claims the largest number of natural detergent alcohol plants (10), without a capacity. All routes together had 3.35 Mt/a in 2012 (3, p. 1339) | #979 |

**Why cobalt is the reference.** The unmodified cobalt example gives the cobalt removal step as well as the reaction. The rhodium example gives a better yield, but it uses a special polymer ligand, and no plant running that ligand was found.

**The page linked in the issue no longer exists.** On 2026-12-28 it redirected to a general Honeywell page. An archived copy (11) covers oxo alcohols, butanediol and propylene glycol, not a detergent grade.

## Boundary

**Inside:** compression of synthesis gas and hydrogen, hydroformylation, pressure let-down, cobalt removal and return, hydrogenation, water separation, and distillation to alcohol, paraffins and heavy ends.

**Outside:** production of olefins, synthesis gas and hydrogen; ethoxylation and sulfation; packing and transport.

```text
C12/C14 olefin ──┐
CO + H2 ─────────┼─> hydroformylation ─> let-down ─> cobalt removal ─> hydrogenation ─> distillation ─┬─> C13/C15 alcohol
cobalt ──────────┘    140 °C, 280 bar      │ gas      air, aqueous       170 °C, 280 bar              ├─> paraffins
     ^                                     v          acetic acid         + H2, 10% water              └─> heavy ends
     │                                  recycle            │
     └───────────── cobalt acetate solution ───────────────┘
```

## Reported operation

All values are from Example 2 of the patent (1), or from Example 1 where Example 2 refers back to it. The equipment was small: two stirred reactors in series, each holding 1.6 L of liquid, run continuously.

| Item | Value | Location in (1) |
| --- | --- | --- |
| Olefin feed | 67% C12 and 33% C14 by mass; 88.6% alpha, 2.5% internal linear, 8.9% branched and other isomers | Table I, col. 23–24 |
| Synthesis gas | CO:H₂ = 1:1 | col. 23, l. 24–25 |
| Hydroformylation | 140 °C in both reactors, 280 bar | col. 23, l. 22; col. 24, l. 34–36 |
| Catalyst | Dicobalt octacarbonyl, 2 g Co per kg of reactor contents | col. 24, l. 30–33 |
| Olefin conversion | 98 to 99% | col. 24, l. 33–34 |
| Selectivity | 94% aldehyde and alcohol, 3% paraffin, 3% heavy condensation products | col. 24, l. 36–39 |
| Cobalt removal | Aqueous acetic acid and air oxidise the carbonyl to cobalt acetate; the water phase is then separated | col. 24, l. 39–43 |
| Hydrogenation | 170 °C, 280 bar H₂, 10% water added, supported copper catalyst, fixed bed | col. 23, l. 45–52 |
| Final step | Fractional distillation; hydrocarbons discarded, C13–C15 alcohol fractions combined | col. 23, l. 52–57 |

**Two limits.** Example 2 is the patent's comparative example, so its owner had no reason to optimise it. Residence time, gas excess, cobalt loss and distillation conditions are not given and stay **OPEN**.

## Proposed basis

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of distilled C13/C15 alcohol | Choice |
| Capacity | 30 kt/a | **ASSUMED**, matched to the library olefin cut below |
| Operating hours | 8,000 h/a | **ASSUMED**, as in `linear-alpha-olefins-1` |
| Site | Generic, next to an olefin plant | **ASSUMED** |
| Feed | 67:33 C12:C14 olefin by mass | (1, Table I) |
| Product, chain length | 67.5% C13 and 32.5% C15 by mass | *Calculated* from the feed |
| Product, isomers | 58% unbranched | (1, Table III, col. 24) |
| Product, hydroxyl value | 269 mg KOH/g | *Calculated*: 56,105 / 208.69 |
| Product, assay | At least 99% C13 and C15 alcohols by mass | **ASSUMED**. BASF's 99% (16) is for all C13–C15 alcohols together. The balance treats the product as pure |
| C11 and C17 alcohols | Within the remaining 1% | **ASSUMED**; none form from the reference feed, but they do from the library cut, see [the supply check](#olefin-supply-check) |
| Residual aldehyde, paraffin, colour, water | None set | **OPEN**; no open sales specification was found |

## Material balance

### Reactions

Written for an olefin with *n* carbon atoms:

| No. | Reaction | Basis |
| --- | --- | --- |
| R1 | CₙH₂ₙ + CO + H₂ → aldehyde | Hydroformylation |
| R2 | aldehyde + H₂ → alcohol | Hydrogenation |
| R3 | CₙH₂ₙ + H₂ → paraffin | Side reaction |
| R4 | 2 aldehyde + 2 H₂ → saturated dimer alcohol + H₂O | **ASSUMED** form of the "condensation products" |

**Other assumptions:**

- Conversion is 98.5%, the middle of the reported range.
- The selectivities are moles per mole of converted olefin. The patent does not state the basis.
- All unconverted olefin becomes paraffin in the hydrogenation.
- Distillation recovers 99% of the alcohol.

### Calculation

Start from 1,000 kg of olefin, with 670 kg of C12 (168.324 g/mol) and 330 kg of C14 (196.378 g/mol).

| Step | Arithmetic | Result |
| --- | --- | ---: |
| Olefin fed | 670/168.324 + 330/196.378 | 5.6609 kmol |
| Mean molar mass, olefin | 1,000/5.6609 | 176.65 |
| Mean molar mass, alcohol | 176.65 + 28.010 + 2 × 2.016 | 208.69 |
| Olefin converted | 5.6609 × 0.985 | 5.5759 kmol |
| Alcohol formed | 5.5759 × 0.94 | 5.2414 kmol |
| Alcohol recovered | 5.2414 × 0.99 × 208.69 | 1,082.9 kg |
| **Olefin per tonne** | 1,000/1.0829 | **923.4 kg** |

### Result per tonne of alcohol

| In | kmol | kg | Out | kmol | kg |
| --- | ---: | ---: | --- | ---: | ---: |
| C12/C14 olefin | 5.227 | 923.4 | **C13/C15 alcohol** | 4.792 | **1,000.0** |
| Carbon monoxide | 4.995 | 139.9 | Alcohol lost in distillation | 0.048 | 10.1 |
| Hydrogen | 10.222 | 20.6 | Paraffins | 0.233 | 41.6 |
| | | | Heavy ends, as dimer alcohol | 0.077 | 30.9 |
| | | | Reaction water | 0.077 | 1.4 |
| **Total** | | **1,083.9** | **Total** | | **1,084.0** |

The residual is −0.1 kg from rounding, and zero before rounding. Carbon also closes, at 70.83 kmol in and out. **This closure only checks the arithmetic.** The outputs follow from the reactions, so it does not test the patent's data.

**An independent check supports the molar mass.** The patent charges 416 g of this alcohol with 616 g of ethylene oxide for a product with 7 EO (1, Example 5). That is 616/44.053 = 13.98 mol of ethylene oxide on 416/208.69 = 1.993 mol of alcohol, or **7.01 EO**.

### Hydrogen by step

This split assumes that all product leaves the first reactor as aldehyde. Any alcohol formed there moves hydrogen use from step 2 to step 1.

| Step | Hydrogen use | kmol | kg |
| --- | --- | ---: | ---: |
| Hydroformylation | 4.995 for R1, 0.154 for R3 | 5.149 | 10.4 |
| Hydrogenation | 4.840 for R2, 0.154 for R4, 0.078 for leftover olefin | 5.073 | 10.2 |

### Sensitivity

| Case | Olefin, kg/t | Paraffins, kg/t | Heavy ends, kg/t |
| --- | ---: | ---: | ---: |
| **Reference** | **923** | **42** | **31** |
| Conversion 98% | 928 | 46 | 31 |
| Conversion 99% | 919 | 37 | 31 |
| Distillation recovery 97% (**ASSUMED**) | 942 | 42 | 31 |
| Rhodium with polymer ligand: 98.3% conversion, selectivity 98/1/1 (1, col. 23, l. 38–41) | 888 | 24 | 10 |
| Cobalt with phosphine, C12 olefin only: 98.5% converted, 86.9% to alcohol, 11.6% to paraffin (5, Example 6, col. 11, l. 27–38) | 976 | 129 | None reported |

The phosphine case runs near 1,200 psig (about 83 bar) instead of 280 bar and makes alcohol in one step. In exchange it turns **about three times as much olefin into paraffin**. In a related example with the same catalyst family, 89% of the C13 alcohol was linear (5, col. 10, l. 33–44), against 58% in the reference.

## Catalyst, water and heat

**Cobalt must be recycled.** The reactor liquid is about 1,074 kg/t (olefin, CO and step 1 hydrogen; no solvent **ASSUMED**). At 2 g/kg it carries **2.1 kg of cobalt per tonne of alcohol**. Cobalt acetate holds 2 mol of acetate per mol of cobalt, so about 4.4 kg of acetic acid circulates with it. The losses are **OPEN**, and so is the step that turns the acetate back into active catalyst.

**Water is a loop, not only a reaction product.** The 10% added before hydrogenation is about 107 kg/t, against 1.4 kg/t from R4. How much is reused, and what the purge contains, is **OPEN**. So is the water used in cobalt removal.

**Reaction heat is about 1.08 GJ/t**, from heats of formation at 25 °C (12):

| Reaction | Arithmetic, kJ/mol | Heat, kJ/mol | kmol/t | MJ/t |
| --- | --- | ---: | ---: | ---: |
| Olefin to alcohol (R1 + R2) | −554.55 − (−226.2) − (−110.5) | −217.9 | 4.840 | 1,054 |
| Olefin to paraffin (R3) | −350.9 − (−226.2) | −124.7 | 0.233 | 29 |

- The C12 olefin stands for both olefins.
- The value for liquid 1-tridecanol is the mean of those for 1-dodecanol (−528.5) and 1-tetradecanol (−580.6).
- The heat of R4 is left out, so the total is slightly low.

This is heat to remove, not a steam credit. How much is recovered depends on the reactor cooling, which is **OPEN**.

**Compression needs at least about 20 kWh/t.** This is the ideal-gas, isothermal minimum, RT ln(p₂/p₁), at 25 °C for the gas that reacts. It uses the library's own supply pressures:

| Gas | kmol/t | From, bar | To, bar | kWh/t |
| --- | ---: | ---: | ---: | ---: |
| Synthesis gas of `syngas-residue-pox-1` (50.0% CO) | 9.99 | 58.5 | 280 | 10.8 |
| Hydrogen of `hydrogen-1` | 5.59 | 28.5 | 280 | 8.8 |

A real machine needs more, and the gas recycles are not included.

**Distillation has a close cut.** At atmospheric pressure, n-tetradecane boils at 526.7 K and 1-tridecanol at 560.2 K (12), a gap of about 33 K. Branched C13 alcohols are likely to boil lower and narrow it. The steam demand is **OPEN** until a column is calculated.

**No published energy figure is used.** The open LCA paper (3) tabulates a plant inventory, but takes it from ecoinvent, so those values stay out. The European surfactant study (13) collected data for C12–C13 oxo alcohol from three suppliers (§3.1.1), but lists its petrochemical alcohol dataset as unpublished (Table 1, note a).

## Library interfaces

| Entry or issue | Relation |
| --- | --- |
| `linear-alpha-olefins-1` | **Olefin feed**; see the check below |
| `syngas-residue-pox-1` | Synthesis gas with 50.0% CO, 46.4% H₂ and 2.9% CO₂. At 4.995 kmol CO it is 0.51 kmol/t short of hydrogen for step 1. The effect of its CO₂ and 4 ppm H₂S on cobalt is **OPEN** |
| `hydrogen-1` | Hydrogen for step 2 and the shortfall above |
| `acetic-acid-1` | Make-up for cobalt removal |
| `fatty-alcohol-ethoxylates-1` | Possible customer, **not a drop-in**: its design uses a C12–14 alcohol with a hydroxyl value of 289, against 269 here |
| `oxo-butanols-1`, `2-ethylhexanol-1`, `n-butyraldehyde-1` | Same chemistry on propylene with rhodium; no shared balance |
| #979, #1131, #1201 | Fatty alcohols, alpha-olefins and hydroformylation in general |

### Olefin supply check

Stream S25 of `linear-alpha-olefins-1` is 4,450 kg/h. Its mole fractions convert to the masses below. Each olefin gains one carbon, so **C10 and C16 olefins become C11 and C17 alcohols**, which are outside the C13–C15 grade.

The yield is that of the reference, 0.985 × 0.94 × 0.99 = 0.9166 mol of recovered alcohol per mol of olefin, **ASSUMED** equal for every chain length.

| Olefin | kg/h | % by mass | Alcohol | Whole cut, kg/h | Split to 67:33, kg/h |
| --- | ---: | ---: | --- | ---: | ---: |
| C10 | 4.3 | 0.10 | C11 | 4.8 | 4.8 |
| C12 | 2,349.7 | 52.80 | C13 | 2,563.8 | 2,563.8 |
| C14 | 2,038.3 | 45.80 | C15 | 2,173.3 | 1,233.9 |
| C16 | 57.9 | 1.30 | C17 | 60.7 | 0 |
| **Total** | **4,450.2** | **100** | **All alcohols** | **4,802.6** | **3,802.6** |
| | | | **C13 and C15 only** | **4,737.1** | **3,797.7** |
| | | | C13 and C15, share of all alcohols | 98.64% | 99.87% |

**Whole cut, C11 and C17 left in.** This gives 38.4 kt/a of mixed alcohol: 0.10% C11, 53.4% C13, 45.3% C15 and 1.26% C17. It **misses the 99% assay** and is not the C13–C15 grade.

**Whole cut, C11 and C17 taken out.** This gives **37.9 kt/a** of C13/C15 alcohol, at 54:46 instead of 67:33, so it is still a different grade. The removed alcohols are extra outlets. Per tonne of C13/C15 alcohol:

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Olefin, whole cut | 939.4 | **C13/C15 alcohol** | **1,000.0** |
| Carbon monoxide | 139.1 | C17 alcohol | 12.8 |
| Hydrogen | 20.5 | C11 alcohol | 1.0 |
| | | Alcohol lost in distillation | 10.2 |
| | | Paraffins | 42.3 |
| | | Heavy ends, as dimer alcohol | 31.3 |
| | | Reaction water | 1.4 |
| **Total** | **1,099.0** | **Total** | **1,099.0** |

This assumes a perfect separation, which is doubtful **after** the reactor:

- **C17 alcohol** is close to C15. Source 12 lists linear 1-pentadecanol at 591.2 K and 1-heptadecanol at 597.2 K. It also lists 1-hexadecanol higher, at 598.2 K, so the C17 value is suspect and the true gap is **OPEN**. BASF's grade boils at 265–292 °C, or 538–565 K (15), below the linear C15 value. Real column data for the branched mixture are therefore needed.
- **C16 paraffin**, 2.6 kg/h from the C16 olefin, boils at 560.1 K, the same as 1-tridecanol at 560.2 K. Simple distillation would leave it in the product, at about 0.05%.
- **C11 alcohol** boils at 519.2 K, between the C12 and C14 paraffins. It would leave with them.

**Split to 67:33, the proposed case.** An olefin splitter **before** the reactor takes all C12 overhead with 1,157.3 kg/h of C14. The surplus 881.0 kg/h of C14 leaves at the bottom with all 57.9 kg/h of C16. A sharp split is **ASSUMED**. The product is then **30.4 kt/a**, and no C17 alcohol forms. The C10 olefin goes overhead. Its alcohol would be 0.13% of the total if none were removed, which stays within the 99% assay.

This splitter is **not in the library or in the boundary above**. Its duty, and an outlet for the 939 kg/h of C14/C16 olefin, are **OPEN**.

The library cut is modelled as pure linear alpha-olefins, while the patent feed had 11.4% other isomers. The patent's yield and isomer split may therefore not carry over exactly.

### Overlap check

Checked on 2026-12-29 against `main` at commit `51273d3e9`:

- **Discovery briefs.** All 262 files in `docs/discovery/` were searched for detergent, fatty, higher and oxo alcohols, hydroformylation, alpha-olefins, surfactants, #979, #1131 and #1201. **None covers a detergent-range alcohol or its manufacture.** The nearest are listed below; other hits only mention a term.
- **Coverage plan and processes.** `coverage.yaml` and `processes/` have no detergent alcohol as a product. Nothing is added here.
- **LCI estimates.** `lci/open/chemicals-organics-b3.yaml` has `fatty-alcohols-c12-c18-hydrogenolysis`, an open Tier 0 estimate **from vegetable oil**. It is the #979 route, not this one.
- **Issues.** A title search for "alcohol" found one other open issue on this product family, #979.

| Brief | Common ground | Result |
| --- | --- | --- |
| [2-Methyl-1,3-propanediol](1425-methyl-propane-1-3-diol.md) | Hydroformylation, then hydrogenation, of allyl alcohol | Different feed and product |
| [Hydrogenation section](1452-hydrogenation-section.md) | Reusable hydrogenation boundary; names #979 as the fatty alcohol supply question | Possible method for step 2; no product overlap |
| [11-Aminoundecanoic acid](1510-11-aminoundecanoic-acid.md) | Names hydroformylation of decenenitrile as a route | Different feed and product |
| [Paste PVC](1666-paste-pvc.md) | Uses fatty alcohol in the emulsion | Possible user |
| [Soap](1688-soap.md) | Neighbouring surfactant; points to #1252 | Different product |

**Boundary with #979.** This brief owns the oxo route from C12/C14 olefins. #979 keeps the natural-oil route, and the Ziegler route is unassigned. If #979 later selects an oxo alcohol, it should reuse this case.

## Open points

1. **Conversion and selectivity at plant scale**, and whether the reported selectivities are by mole.
2. **Cobalt cycle:** loss per tonne, regeneration of the carbonyl, and cobalt in the wastewater.
3. **Gas side:** excess, recycle, purge and inert build-up.
4. **Distillation:** vapour–liquid data for paraffins with branched and linear C13 alcohols, column pressures and steam. For the library feed, also the olefin splitter and the outlet for its C14/C16 bottoms.
5. **Sales specification**, including the C13:C15 ratio of the alcohol sold, limits on C11 and C17 alcohols, and residual aldehyde, which affects colour and odour.
6. **Heavy ends:** real composition in place of the assumed dimer alcohol, and their use as fuel or product.
7. **Catalyst in named plants**, to confirm the scale evidence for each oxo variant.
8. **Hazards are not assessed.** Points to cover first are carbon monoxide and hydrogen at 280 bar, cobalt carbonyl, air contacting the organic phase during cobalt removal, and aquatic toxicity of the alcohol.

**For a Tier 1 entry**, points 1 to 3 need sourced or clearly assumed values and a stream table that closes with the recycles. **For Tier 2**, a simulation of the reactors and columns is also needed, which depends on point 4.

## Source register

Sources 1 to 13 were accessed on 2026-12-28 and sources 14 to 17 on 2026-12-29. Patents are cited for single facts; an example shows what was tried, not what a plant runs. US patent text is typically free of copyright under the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites).

| No. | Source | Used for | Reuse status |
| ---: | --- | --- | --- |
| 1 | [US 7,183,446 B2](https://patents.google.com/patent/US7183446B2/en), *Alcohol mixtures having 13 and 15 carbon atoms and the use thereof in the preparation of surface-active substances*, Zeller et al., 27 February 2007 | **Reference case**, rhodium variant, ethoxylation check. Columns 23–24 read from the page image | US patent |
| 2 | Ataman Chemicals, [C13-15 Alcohol 4 EO](https://www.atamanchemicals.com/c13-15-alcohol-4-eo_u36229/), product page | No longer used for a value: a reseller's page on the ethoxylate, replaced by sources 14 to 17 | Company copyright, no open licence; not used for values |
| 3 | J. Shah et al., *Comparison of Oleo- vs Petro-Sourcing of Fatty Alcohols via Cradle-to-Gate Life Cycle Assessment*, J. Surfact. Deterg. 19 (2016) 1333–1351, [doi:10.1007/s11743-016-1867-y](https://doi.org/10.1007/s11743-016-1867-y) | Capacities and catalyst type. The capacities come from works it cites, not read here. Its Table 1 is based on ecoinvent and is not used | CC BY 4.0 |
| 4 | Shell, [Manufacturing locations](https://web.archive.org/web/20201206021904/https://www.shell.com/business-customers/chemicals/manufacturing-locations.html), archived 6 December 2020 | Geismar capacity | Company copyright; one fact restated |
| 5 | [US 3,420,898](https://patents.google.com/patent/US3420898A/en), *Single stage hydroformylation of olefins to alcohols*, Van Winkle et al., Shell Oil, 1969 | Phosphine variant: Example 3 (second run) and Example 6 | US patent |
| 6 | [US 3,369,050](https://patents.google.com/patent/US3369050A/en), *Separation, recovery and recycle of the catalyst complex in the oxo process*, Greene, Shell Oil, 13 February 1968 | Shell's interest in detergent alcohols (col. 10, l. 33–37). Its flow diagram and Examples I–III show how this variant returns its catalyst | US patent |
| 7 | Johnson Matthey, [Licensed processes brochure](https://www.digitalrefining.com/literature/1001204/johnson-matthey-licensed-processes), 2021 | Detergent alcohol plant on Fischer-Tropsch olefins (p. 7) | Company copyright; one fact restated |
| 8 | M. McCoy, *Below the Surface*, C&EN 82 (4), 26 January 2004, [archived copy](https://web.archive.org/web/20250219090103/https://cen.acs.org/articles/82/i4/BELOW-SURFACE.html) | Secunda capacity and start-up | ACS copyright; one fact restated |
| 9 | Sasol, [Beneficial operations of the fifth and sixth Lake Charles facilities](https://www.sasol.com/sasol-announces-beneficial-operations-fifth-and-sixth-lake-charles-chemicals-project-facilities), 23 June 2020 | Ziegler unit capacity | Company copyright; facts restated |
| 10 | Johnson Matthey, [Natural detergent alcohols process](https://web.archive.org/web/20230927221557/https://matthey.com/products-and-markets/chemicals/process-licensing/natural-detergent-alcohols-process), archived 27 September 2023 | Licensor's claim for the ester route | Company copyright; one fact restated |
| 11 | Johnson Matthey, [Alcohols](https://web.archive.org/web/20250320092322/https://matthey.com/en/products-and-markets/chemicals/petrochemicals/alcohols), archived 20 March 2025 | What the page linked in the issue covered | Company copyright; not used for values |
| 12 | [`chemicals` 1.5.2](https://pypi.org/project/chemicals/1.5.2/), Python package, Caleb Bell | Heats of formation and boiling points, listed below | MIT |
| 13 | D. Schowanek et al., *New and updated life cycle inventories for surfactants used in European detergents*, Int. J. Life Cycle Assess. 23 (2018) 867–886, [doi:10.1007/s11367-017-1384-x](https://doi.org/10.1007/s11367-017-1384-x) | Number of suppliers (§3.1.1) and the unpublished alcohol dataset (Table 1, note a) | CC BY 4.0 |
| 14 | BASF, [Alcohols and aldehydes](https://chemicals.basf.com/global/en/Petrochemicals/alcohols-glycol_ethers-and-solvents/products/alcohols-and-aldehydes), product page, entry C13-C15 Alcohol | The unethoxylated alcohol is offered as a product | Company copyright; facts restated |
| 15 | BASF, [Alcohols, Glycol Ethers & Acetates from BASF](https://chemicals.basf.com/dam/jcr:e97d38fe-d7a7-357a-b4aa-d90f08295c39/basf/chemicals/global/petrochemicals/alcohols-and-solvents/Alcohols_Glycol_Ethers_and_Acetates_from_BASF-Technical.pdf), May 2024, p. 1 | CAS number and formula range | Company copyright; facts restated |
| 16 | BASF, [Safety data sheet C13-C15 ALCOHOL](https://download.basf.com/p1/000000000030206470_SDS_GEN_00/en_UN/C13-C15_ALCOHOL_30206470_SDS_GEN_00_en_6-0.pdf), UN GHS, version 8.0, 2 December 2025, sections 1 and 3. The link's file name says 6-0, but it delivered version 8.0 | Supplier, identity and content | Company copyright; facts restated |
| 17 | BASF, [Lutensol surfactants product guide](https://assets-global.website-files.com/5fc922269c5ed09aea1f7c22/60dc560c58d63355794e0b08_Lutensol%20Brochure12012020.pdf), pp. 7 and 13 | C13:C15 split of the alcohol behind the ethoxylates | Company copyright; one fact restated |

**Values from source 12.** The underlying handbook tables, the CRC Handbook of Chemistry and Physics, were not read here.

- **Liquid heats of formation**, `Hfl(CAS, method="CRC")`, kJ/mol: 1-dodecene −226.2, 1-dodecanol −528.5, 1-tetradecanol −580.6, n-dodecane −350.9.
- **Gas heat of formation**, `Hfg(CAS, method="CRC")`, kJ/mol: carbon monoxide −110.5.
- **Boiling points**, `Tb(CAS, method="CRC_ORG")`, K: n-dodecane 489.45, n-tetradecane 526.65, n-hexadecane 560.05, 1-undecanol 519.15, 1-tridecanol 560.15, 1-pentadecanol 591.15, 1-hexadecanol 598.15, 1-heptadecanol 597.15.
- **Molar masses** use C 12.011, H 1.008 and O 15.999.

**Not read.** The Ullmann and Kirk-Othmer articles named in the issue are leads only. No text, table, figure or value from them is used.
