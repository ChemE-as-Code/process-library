# Inorganic bromide and bromate salts · defined brief for #1588

**Recommendation: take a calcium bromide completion-fluid brine as the reference product, 53.5 wt%
CaBr2 at about 1.705 g/cm3 (14.2 lb/gal), made in water from hydrated lime, bromine and formic acid
by reductive bromination, then neutralised with lime and filtered.** Calcium bromide is chosen
because it has the best open process evidence of the family, all three of its feeds already have a
library process, and its brine needs no evaporator (shown below). Sodium, zinc, lithium, potassium
and ammonium bromide are variants of the same sequence. Sodium and potassium bromate are a separate
electrolytic variant that shares the bromide feed but none of the equipment.

This is a discovery brief for a P3 research candidate (parents #306 and #174). It reserves no
process ID, claims no maturity or review, and authorises no plant design. The boundary ends at the
**filtered brine at the plant gate**; blending, use at the well site and biocide formulation stay
outside.

Numbers in square brackets point to the source register at the end. **ASSUMED** marks our own
choice. Everything else is calculated here, with the arithmetic shown.

## Existing coverage and overlap

| Library entry | Overlap | What a future entry would do with it |
|---|---|---|
| `bromine-1` | none in product; it stops at liquid bromine | bromine feed, 0.80 t per t CaBr2 |
| `hydrogen-bromide-1` | makes 48 wt% acid; no salt is made from it | feed of the neutralisation route only |
| `hydrated-lime-1` | makes dry hydrate at 96.9 wt% Ca(OH)2 | base feed; the issue names `lime-1`, which is one step further back |
| `formic-acid-1` | makes 85 wt% acid | reductant feed |
| `chlor-alkali-1`, `potassium-hydroxide-1`, `ammonia-1` | none | feeds of the sodium, potassium and ammonium variants |
| `sodium-chlorate-1` | the bromate cell is its bromide analogue: undivided cell, crystalliser, liquor loop | template for the bromate variant, not a feed |

- `coverage.yaml` has no metal bromide or bromate entry, so there is no route to merge with. #875
  is the broader bromine-compounds candidate and #1327 tracks drilling fluids as an application.
- Zinc oxide and lithium carbonate have no library process.
- **LCI mappings: nothing to replace today.** No `lca/mappings.yaml` in the library has a
  metal bromide or bromate feed. `carbon-tetrabromide-1` and `n-bromosuccinimide-1` send sodium
  bromide out in their effluents, and both name bromide recovery as not modelled; those are waste
  gaps that this product does not close. A new entry would itself link to the four feeds above.

## Route comparison

| Route | Evidence read | For | Against |
|---|---|---|---|
| **A. Bromine + base + formic acid** (selected) | bench examples; yield above 90 % on the starting materials [1] | no hydrogen bromide plant; reductant leaves as CO2 and water; every feed in the library | foaming from CO2; fossil CO2 with formic acid from `formic-acid-1`; no pilot data found |
| B. Bromine + base + ammonia | a pilot batch with 8.6 t bromine [2]; bench and continuous examples [3] | **the best-evidenced route**; cheap reductant; nitrogen off-gas | residual ammonia to strip [2]; ammonium bromide can form [3] |
| C. Hydrobromic acid + base | the conventional lithium bromide route [4]; zinc bromide from HBr and zinc oxide [5] | simplest chemistry; no redox control | needs `hydrogen-bromide-1` upstream; with 48 wt% acid the CaBr2 brine needs an evaporator |
| D. Bromine + base + methanol or formaldehyde | bench examples [6, 7] | liquid, common reductants | up to 0.38 wt% methanol left in the brine [6]; formaldehyde residue is hard to remove, according to a competing patent [2] |
| E. Zinc metal + bromine | patent description, below about 60 °C [8] | no reductant and no off-gas in principle | zinc only |

Route A is the issue's route and gives the simplest closed basis from library feeds. Route B is a
real competitor, not a fallback: a balanced PFD should settle A against B first (**O-1**).

## Proposed basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of contained CaBr2, delivered as brine | proposed |
| Product grade | 53.5 wt% CaBr2 at 1.705 g/cm3 [5], which is 14.23 lb/gal | sourced; the source gives no temperature |
| Commercial check | one supplier specifies at least 14.2 lb/gal at 70 °F and pH 7.0 minimum at 1:10 dilution, without stating wt% [9] | sourced |
| Impurity targets | bromate below 50 ppm, ammonia below 1000 ppm | from a route B patent [3]; no formate limit found |
| Capacity | 10 kt/a contained CaBr2 over 8000 h/a, 1.25 t/h | **ASSUMED**; draws 8.0 kt/a Br2, 27 % of `bromine-1`'s 30 kt/a |
| Operating mode | batch or semi-batch | **ASSUMED**, following [1]; a continuous loop reactor is patented for route B [3] |
| Geography | not fixed | open |

| Crossing the boundary | Stream | State of knowledge |
|---|---|---|
| In | liquid bromine, dry hydrated lime, 85 wt% formic acid | quantified below |
| In | process water | quantified below |
| In | electricity, cooling, filter aid, scrubber caustic | not quantified, except the reaction heat |
| Out | calcium bromide brine | quantified below |
| Out | CO2 vent, through a scrubber for bromine | CO2 quantified; bromine slip unknown |
| Out | filter cake: lime inerts, filter aid, retained brine | brine loss unknown |

For variants, the base and reductant change and the same boundary holds. A solid product adds an
evaporator with crystalliser or spray dryer inside the boundary. For the bromate variant, bromide
solution and electric power come in, and crystalline bromate and cell hydrogen go out.

## Reactions

```
R1  Ca(OH)2 + Br2 + HCOOH  ->  CaBr2 + CO2 + 2 H2O        selected route
R2  Ca(OH)2 + 2 HBr        ->  CaBr2 + 2 H2O              neutralisation
R3  3 Ca(OH)2 + 3 Br2 + 2 NH3  ->  3 CaBr2 + N2 + 6 H2O   ammonia route
R4  Br- + 3 H2O            ->  BrO3- + 3 H2               bromate cell, 6 electrons
R5  3 Br2 + 6 OH-          ->  BrO3- + 5 Br- + 3 H2O      bromate from hot alkali
```

All the formic acid carbon leaves as CO2 in R1; none stays in the brine except as unreacted acid or
formate. R5 is also the side reaction to avoid in R1: bromate forms when bromine meets base without
reductant, and at pH below 1 it is converted back to bromine and bromide [3].

Conditions for route A, all from [1]: about half the lime is first turned into calcium formate;
bromine and the rest of the lime then go in alternately with the pH kept below 7, preferably below
2.5, so that CO2 comes off steadily and foam stays manageable. The start is at 40 °C or more, the
maximum about 100 °C, with formic acid 3–5 % in excess. A last lime addition brings the pH to 7–8.
No residence time or pressure is given.

### Stoichiometric balance, 1 t contained CaBr2

With M(CaBr2) = 199.886 g/mol [10], 1 t is 5.00285 kmol. Pure reagents, no excess, no loss:

| kg per t contained CaBr2 | R1 in | R1 out | R2 in | R2 out | R3 in | R3 out |
|---|---:|---:|---:|---:|---:|---:|
| Ca(OH)2 (74.092) | 370.67 | | 370.67 | | 370.67 | |
| Br2 (159.808) | 799.50 | | | | 799.50 | |
| Formic acid (46.025) | 230.26 | | | | | |
| HBr (80.912) | | | 809.58 | | | |
| NH3 (17.031) | | | | | 56.80 | |
| CaBr2 | | 1000.00 | | 1000.00 | | 1000.00 |
| Water | | 180.25 | | 180.25 | | 180.25 |
| CO2 (44.009) | | 220.17 | | | | |
| N2 (28.014) | | | | | | 46.72 |
| **Total** | **1400.43** | **1400.42** | **1180.25** | **1180.25** | **1226.97** | **1226.97** |

The largest residual is 0.01 kg, under 0.001 %, from rounding the rows. Bromine is the dominant
feed: 57 % of the R1 input mass.

### Water balance: why the reference brine needs no evaporator

One tonne of CaBr2 at 53.5 wt% is 1869.16 kg of brine (1.096 m3) holding 869.16 kg of water. For
R1 with library feeds and formic acid at 4 % excess (mid-range of [1]):

| Water, kg per t contained CaBr2 | Amount | Arithmetic |
|---|---:|---|
| Made by reaction | 180.25 | 2 × 18.015 × 5.00285 |
| With 85 wt% formic acid | 42.26 | 230.26 × 1.04 × 0.15/0.85 |
| With hydrated lime | 1.91 | 370.67/0.969 × 0.005 |
| **Process water to add** | **644.74** | by difference |
| Water in the brine | 869.16 | |

This water closure ignores vapour losses with the CO2, wash water and the small mass of the excess
acid. Water has to be *added*, so evaporation is zero at this grade. The same lime and water make a
slurry of 382.5/(382.5 + 644.7) = 37.2 wt% solids, against the 37.6 % slurry used in an independent
patent [3].

With 48 wt% hydrobromic acid instead (R2), the acid alone brings 877.05 kg of water. The total is
180.25 + 877.05 + 1.91 = 1059.21 kg, so about **190 kg of water per t CaBr2 must be evaporated**.
The issue's note that evaporation is the main energy demand therefore holds for the acid route and
for solid products, not for the recommended brine.

### Checks against the patent recipes

- **Route A, example I of [1]: 53.9 wt% CaBr2, an idealised calculation.** The example reports no
  concentration. Ours is for the solution before the final lime adjustment and assumes full
  conversion of the 0.5 mol of lime and bromine by R1, all CO2 released, no water or bromine lost,
  and the part of the 25.6 g acid charge that is not its stated 0.525 mol HCOOH taken as water
  (**ASSUMED**).

    | In | g | Out | g |
    |---|---:|---|---:|
    | Water | 65.00 | CaBr2, 0.5 mol | 99.94 |
    | Ca(OH)2, 0.5 mol | 37.05 | Water: 65.00 charged + 1.44 with the acid + 18.02 from R1 | 84.45 |
    | Br2, 0.5 mol | 79.90 | Excess HCOOH, 0.025 mol, left in solution | 1.15 |
    | Formic acid charge | 25.60 | **Solution** | **185.55** |
    | | | CO2 released, 0.5 mol | 22.00 |
    | **Total** | **207.55** | **Total** | **207.55** |

    That is 99.94/185.55 = **53.86 wt%** (rows are rounded separately). The final lime adjustment to pH 7–8 has no stated amount.
    If it only neutralised the excess acid to calcium formate, it would take 0.0125 mol, 0.93 g, of
    Ca(OH)2 and give 99.94/186.47 = 53.6 wt%. The result supports reaching the grade without
    evaporation, but it is not a measured strength: [1] claims only a yield above 90 %, and describes
    the solution before the adjustment as still holding free bromine and HBr.

- **Route B, first pilot batch of [2].** 18,960 lb bromine is 53.8 kmol, 9,310 lb hydrated lime
  57.0 kmol (5.9 % excess), and the initial 7,105 lb of 20 % ammonia 37.8 kmol against 35.9 needed
  (5.5 % excess). Full conversion with no water loss gives 52.5 wt%. The reported 14.52 lb/gal is
  denser than that composition suggests beside [5]; evaporation during the hot batch would explain
  it, but the patent does not say so.
- The second batch of [2] charged only 50.5 kmol of lime for the same bromine, so its log is not
  used as a mass-balance basis.

### Reaction heat

From standard formation enthalpies at 298 K, in kJ/mol (Ca2+ aq −543.0, Br− aq −121.41, CO2 −393.51,
water −285.83 [11]; Ca(OH)2 solid −985.2, liquid formic acid −425.0 [12]):

- R1: −543.0 − 242.82 − 393.51 − 571.66 + 985.2 + 425.0 = **−340.8 kJ/mol, 1.70 GJ per t CaBr2**
- R2 from dissolved HBr: −543.0 − 571.66 + 985.2 = −129.5 kJ/mol, 0.65 GJ per t

These are infinite-dilution values. They set the scale of the cooling duty, about 0.6 MW at
1.25 t/h, and not a design value for a 53.5 wt% brine (**O-3**). The pilot batch of route B had to be
cooled to hold 85–100 °C [2].

## Process sequence

1. Lime slurry make-up with the process water.
2. Agitated, cooled reactor with formic acid and subsurface bromine addition, pH control, and a vent
   scrubber.
3. Lime trim to pH 7–8.
4. Filtration with filter aid to a clear brine.
5. Density trim with water, then storage.

One supplier lists carbon steel, stainless steel, copper and aluminium as generally unsuitable for
this brine, and fibre-reinforced plastic, titanium and high-nickel alloys as suitable [9]. The
reactor sees free bromine as well, so its material is open (**O-7**). The main hazards are the
bromine inventory, loss of reductant or cooling, and foam-over.

Reusable operations: gas scrubbing from `hydrogen-bromide-1` and lime handling from
`hydrated-lime-1`. Utilities are cooling water, power and scrubber caustic.

## Bromide variants

Feeds per tonne of contained salt for the reductive route, stoichiometric. Each row closes to
within 0.02 kg. The last column is the hydrobromic acid that would replace bromine and reductant.

| Salt | Base, kg | Br2, kg | HCOOH, kg | CO2 out, kg | Water out, kg | or HBr, kg |
|---|---:|---:|---:|---:|---:|---:|
| **CaBr2** | Ca(OH)2 370.67 | 799.50 | 230.26 | 220.17 | 180.25 | 809.58 |
| NaBr | NaOH 388.72 | 776.57 | 223.65 | 213.86 | 175.08 | 786.36 |
| KBr | KOH 471.46 | 671.45 | 193.38 | 184.91 | 151.38 | 679.92 |
| LiBr | Li2CO3 425.41 | 920.09 | 264.99 | 506.76 | 103.72 | 931.69 |
| ZnBr2 | ZnO 361.38 | 709.66 | 204.38 | 195.43 | 80.00 | 718.62 |

Half of the lithium row's CO2 comes from the carbonate; that half remains on the HBr route too.

| Variant | Form and grade | What it adds to the sequence |
|---|---|---|
| Sodium bromide | brine, 44.0–46.0 wt% NaBr, specific gravity 1.470–1.510 at 70 °F [13] | 50 wt% caustic replaces lime, so no slurry and little cake. Caustic, 85 % acid and reaction bring 603 kg water per t against 1222 kg in a 45 wt% brine, so no evaporator either |
| Zinc bromide | usually blended with CaBr2; one example is 59.6 wt% ZnBr2 with 19.9 wt% CaBr2 at 20.10 lb/gal [5] | zinc feed outside the library; acidic brine, final pH 5.5 [5]; route E is the likely choice |
| Lithium bromide | solution, 53.0–55.0 wt% LiBr, 1.6 g/cm3 at 20 °C [14] | lithium carbonate feed; tight Ca, Mg and sulfate limits [14], so a purification step |
| Potassium bromide | solid, grade not sourced | potassium hydroxide feed; evaporation, crystallisation, drying |
| Ammonium bromide | solid, grade not sourced | NH3 + HBr → NH4Br needs 173.9 kg NH3 and 826.1 kg HBr per t; no metal base, then crystallisation |

## Bromate variant

Electrolysis is preferred to hot alkali. By R5, 1 t of NaBrO3 uses 3177 kg of bromine and leaves
3410 kg of NaBr to sell or recycle; only one bromine atom in six ends in the bromate. By R4:

| Per t of bromate, stoichiometric | NaBrO3 | KBrO3 |
|---|---:|---:|
| Bromide salt in, kg | 681.9 | 712.6 |
| Water in, kg | 358.2 | 323.6 |
| Bromate out, kg | 1000.0 | 1000.0 |
| Hydrogen out, kg | 40.1 | 36.2 |
| Charge at 100 % current efficiency, kAh | 1065.7 | 962.9 |

The totals close to 0.02 kg. Hydrogen uses M = 2.016 g/mol and the charge F = 26.8015 Ah/mol.

- **The NaBrO3 cell energy is unknown.** No sodium figure was found, and none is estimated here.
- **One potassium figure is sourced, and it is old.** A 1957 paper on a commercial Japanese plant
  (24 cells, lead dioxide anodes, stainless steel cathodes) reports 3.84 kWh DC per kg KBrO3 at
  90–92 % current efficiency and mostly 3.5 V per cell [15]. Our check: 3.84 × 0.91/0.9629 = 3.63 V,
  close to the reported 3.5–3.8 V. It must not be carried over to sodium bromate or a modern anode.
- In the same plant the liquor went from about 215 g/L KBr to 270 g/L KBrO3 and 90 g/L KBr. Cooling
  crystallised about 87 % of the bromate, and re-dosing the liquor with bromide raised that to 97 %
  without evaporation [15]. This is the liquor loop to compare with `sodium-chlorate-1`.
- **Current efficiency is contested.** A 2022 review cites 67 % on a RuO2/TiO2 anode above pH 8.5
  and 98–99 % on the same type of anode with dichromate at pH 8.5–9.5 [16]. We read the review, not
  the papers it cites.
- The older cells use chromate or dichromate [15, 17], so the variant inherits a chromium(VI)
  question. Bromates are strong oxidisers: store them away from organics and other combustibles.

Differences from the chlorate template: alkaline rather than slightly acidic liquor, and a
much smaller scale [15], so its cell data must not be scaled across.

## Uses and market context

World bromine production was estimated at 430 kt in 2025, excluding the United States. Clear brine
drilling fluids are one of the two leading uses, and bromides of ammonium, calcium, zinc, sodium
and potassium made up almost 90 % of US bromine imports by content [18]. No open production figure
for any single salt was found, so no volume band is proposed. Calcium and sodium bromide are also
used to remove mercury from coal flue gas [3], sodium bromide is activated by an oxidant as a
biocide [13], and lithium bromide is a working medium for air conditioning and gas drying [14].

## Simulation basis: what is known and what is missing

| Item | State |
|---|---|
| Components | CaBr2, Ca(OH)2, Ca(HCOO)2, Br2, HBr, HCOOH, CO2, H2O; bromate as a trace |
| Property model | a concentrated-electrolyte activity model (Pitzer or electrolyte NRTL class) is needed for density, water activity and heat of dilution. `hydrogen-bromide-1` already records that the pinned tool has no HBr–water package |
| Conversion | above 90 % yield on starting materials [1]; per-reagent selectivity unknown |
| Kinetics | none found; treat the reactor as specified conversion |
| Benchmarks | brine density [5, 9], slurry strength [3]; the recipe concentration from [1] is our idealised calculation, not a measurement |

## Limits and open points

1. **O-1** Formic acid or ammonia as reductant. The pilot evidence favours ammonia; library linkage
   and the simpler residue favour formic acid.
2. **O-2** Actual yield and bromine loss to vent and cake. Only the above-90 % statement exists.
3. **O-3** Heat of solution at 53.5 wt%, and so the true cooling duty.
4. **O-4** Residual formate in the brine and any customer limit on it.
5. **O-5** Density temperature basis and crystallisation temperature at 53.5 wt%. The nearest value
   read is 68 °F for a 58.5 wt% brine [19].
6. **O-6** Capacity, geography, and whether the product should be brine only or also solid.
7. **O-7** Reactor material, bromine storage limits and scrubber duty.
8. **O-8** Lime impurities. The library lime's CaO, CaCO3 and MgO also take up acid, and its silica
   goes to the cake; both are left out of the balances above.
9. **O-9** Sodium bromate cell voltage, current efficiency and energy on a modern anode, and
   whether chromium can be avoided.
10. **O-10** Specifications of solid potassium and ammonium bromide and of both bromates.

## Next deliverable

A **block flow diagram with a stream register** for 1 t of contained CaBr2 as 53.5 wt% brine by
route A, with route B as a second case on the same basis. It should carry the R1 and R3 balances
and the water closure above, a stated yield, and the vent and cake as explicit streams. Settle O-1
and give O-2 a sourced or owner-given basis before calling anything a balanced PFD. The bromate
variant should become a separate candidate if it is wanted, because it shares no unit with the
brine plant. Nothing here authorises a process folder, a coverage entry or 3D work.

## Sources

Read on 2026-12-28, except source 10 and the index entry as noted. Facts and figures are restated or recalculated in our own form; no text,
table or figure is reproduced.

| ID | Source | What was read | Reuse |
|---|---|---|---|
| 1 | [US 4,083,942 A, Process for producing metal bromides (1978)](https://patents.google.com/patent/US4083942A/en) | description, example I, and the additions of examples II–V | published patent; facts cited, no text reproduced |
| 2 | [US 7,087,209 B2, Method for producing a halide brine](https://patents.google.com/patent/US7087209B2/en) | background, description, pilot-plant example and both batch logs. The kg conversions there are rounded inconsistently, so the lb figures are used | as source 1 |
| 3 | [US 9,688,543 B2, Method for making bromides](https://patents.google.com/patent/US9688543B2/en) | description and examples 1–3 | as source 1 |
| 4 | [US 6,555,078 B1, Method of preparing lithium salts](https://patents.google.com/patent/US6555078B1/en) | background section only | as source 1 |
| 5 | [US 4,304,677 A, Method of servicing wellbores (1981)](https://patents.google.com/patent/US4304677A/en) | examples 2 and 3: brine strength, density and product compositions | as source 1 |
| 6 | [US 4,514,374 A, Metal bromide preparation](https://patents.google.com/patent/US4514374A/en) | examples 1–3 and claim 1 | as source 1 |
| 7 | [US 4,248,850 A, Preparation of metal bromides](https://patents.google.com/patent/US4248850A/en) | summary, examples 1 and 2 | as source 1 |
| 8 | [US 6,036,937 A, Method for producing zinc bromide](https://patents.google.com/patent/US6036937A/en) | background, summary and the start of the detailed description | as source 1 |
| 9 | [Albemarle, WELLBROM 14.2 Completion Fluid, BFC-0005 (08/23)](https://www.albemarle.com/sites/default/files/documents/WELLBROM%C2%AE%2014.2%20Completion%20Fluid.pdf) | specification, physical properties, material compatibility | copyrighted datasheet; single facts cited |
| 10 | [CIAAW, abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | source of the atomic weights behind the molar masses; not re-opened for this brief | values used, sums are our own |
| 11 | [CODATA Key Values for Thermodynamics](https://www.codata.info/resources/databases/key1.html) | formation enthalpies of the four species named | single values, cited |
| 12 | `chemicals` Python package (C. Bell et al.) | solid Ca(OH)2 and liquid HCOOH formation enthalpies | open-source package; single values |
| 13 | [Albemarle, SANIBROM 45 Biocide datasheet (04-2024)](https://www.albemarle.com/sites/default/files/documents/Albemarle-Sanibrom-45-Technical-Data-Sheet-EN-2024-04-26.pdf) | assay, specific gravity, use with an oxidiser | as source 9 |
| 14 | [Albemarle, Lithium Bromide typ. 54 % solution, datasheet 401200 (2018)](https://www.albemarle.com/sites/default/files/tds_uploads/TDS_00000110_Lithium_Bromide_typ._54_solution_in_w_E_2.pdf) | specification, density, application | as source 9 |
| 15 | [T. Osuga, K. Sugino, Electrolytic Production of Bromates, J. Electrochem. Soc. 104 (1957) 448–451](https://doi.org/10.1149/1.2428623) | full paper, in a copy hosted by a third party | copyrighted article; facts only |
| 16 | [N. V. Kartashova et al., A Hydrogen-Bromate Flow Battery as a Rechargeable Chemical Power Source, Membranes 12 (2022) 1228](https://doi.org/10.3390/membranes12121228) | the passage reviewing bromide electrolysis | CC BY 4.0; facts only |
| 17 | [US 2,191,574 A, Preparation of bromates (1940)](https://patents.google.com/patent/US2191574A/en) | description, from machine-read text; its garbled voltages are not quoted | as source 1 |
| 18 | [USGS, Mineral Commodity Summaries 2026, Bromine](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-bromine.pdf) | both pages | US government work, public domain |
| 19 | [US 4,465,601 A, Composition and method for servicing wellbores](https://patents.google.com/patent/US4465601A/en) | table I, one value; the patent takes it from a solubility handbook not read here | as source 1 |
| Index | [Bromine Compounds, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a04_405.pub2), pub2, Section 2.1.2 pp. 22–25 and Section 2.4 pp. 27–28 | indexed through issue #1588 only; not read for this brief and no number taken from it | licensed encyclopedia; pointer only |

Patent examples report what the applicant claims, mostly at laboratory scale, and are not a licence
to operate; patent status was not checked. Issue review and Project acceptance remain pending, and
calculation maturity is not assessed.
