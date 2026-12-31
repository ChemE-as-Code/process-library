# Cerium compounds: cerium carbonate from bastnaesite cerium concentrate

Discovery brief for [#1300](https://github.com/ChemE-as-Code/process-library/issues/1300) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed.** No process ID is reserved. Calculation maturity and review are **not assessed**.

This brief selects one product: **technical cerium(III) carbonate, a moist powder with 45 wt% rare
earths counted as oxide**. It is made by dissolving cerium concentrate, the leach residue of roasted
bastnaesite, in hydrochloric acid, cleaning the solution and precipitating with soda ash.

A Union Oil patent describes the hydrochloric acid route as conventional practice [1, col. 2 and 6].
The higher-yield variant used in the balance, with boric acid and potassium chloride, is shown only
in laboratory examples [1, col. 7–8]. Whether it was ever run at plant scale is **OPEN**.

**ASSUMED** marks a screening choice, **OPEN** a missing fact and *calculated* a result worked out
here. Numbers in square brackets refer to the [source register](#source-register). TREO means total
rare earths expressed as oxides.

## Which product and route?

| Candidate | Evidence of commercial scale | Verdict |
| --- | --- | --- |
| **Cerium carbonate from cerium concentrate**: strong HCl leach, purification, soda ash precipitation | Described as the conventional process, with typical yields of 35–50% [1, col. 2, 6 and 8]. Plant tonnage **OPEN** | **Keep.** Only route found with an open yield from solid feed to finished compound |
| Cerium concentrate sold as it is | A Mountain Pass product, about 60% REO [2, PDF p. 132]. MP Materials still separates cerium this way [3, PDF p. 7] | Reject as product, **use as feed**. It still holds the fluoride, iron, lead and thorium |
| Glass-polishing powder from calcined bastnaesite | Bastnaesite grades were sold for polishing powders [2, PDF p. 52] | Reject for now. Quality depends on particle size and fluorine, and no open yield or energy figure was found |
| Polishing powder from mixed carbonate, oxide and fluoride, fired at 500–1,100 °C | Patent only [4, col. 2]. Scale **OPEN** | Reject here. A later finishing step that could use this product |
| Cerium oxide, 99.5% minimum | Traded: average price 1.71 USD/kg in 2025 [5, p. 1] | Reject for now. Calcining this carbonate gives oxide, but 95% purity does not reach that grade |
| Cerium chloride solution | One of four products assumed in the 2025 Mountain Pass reserve study [3, PDF p. 35] | Reject. A planning assumption, with no recipe disclosed |
| Mischmetal by molten salt electrolysis | Traded: 5.62 USD/kg in 2025 [5, p. 1] | Reject here. Different product, feed and core equipment. Needs its own brief |

## Product specification

| Item | Screening value | Basis |
| --- | --- | --- |
| TREO | 45 wt% | **ASSUMED**. One reagent lot is certified at 46.4% [6] |
| CeO₂ in TREO | 95 wt% | **ASSUMED**, from the patent's preferred purity of at least about 95% [1, col. 6]. The patent does not state the basis |
| Other rare earths | 5 wt% of TREO, counted as lanthanum | **ASSUMED** |
| Water, bound and free | 39.7 wt% | *Calculated* by difference |
| Iron, lead, thorium, chloride, fluoride | **OPEN** | No open limit for the technical grade was found |

**Functional unit:** 1,000 kg of product at the plant gate, before packing. It contains 427.5 kg
CeO₂ equivalent and 22.5 kg La₂O₃ equivalent. Reagent-grade material is much purer: the certified
lot has at least 99.9% CeO₂ in TREO [6]. This route does not claim that grade.

## Boundary

| Gate | Included | Outside |
| --- | --- | --- |
| **Feed** | Receipt and slurrying of cerium concentrate | Mining, flotation, roasting and the weak acid leach that makes the concentrate |
| **Conversion** | Strong HCl leach, filtration, iron and lead removal, precipitation | Making acid, caustic, soda ash, boric acid and potassium chloride |
| **Finishing** | Belt filter, washing, dryer, chlorine scrubber | Packing, calcination to oxide, milling, polishing use |
| **Purchased** | Cerium concentrate, HCl, NaOH, Na₂CO₃, H₃BO₃, KCl, a little soluble sulfide, water, gas, power | |
| **Co-products** | None credited | The lanthanum, praseodymium and neodymium solution leaves *before* this gate |
| **Waste** | Leach residue with KBF₄, iron and lead cakes, salt liquor, scrubber liquor | Off-site treatment and disposal |

At an integrated mine the concentrate would be a transfer, not a purchase.

**Boundary with #1228.** The [rare-earth separation brief](1228-rare-earth-separation.md) starts from
a purified Nd/Pr chloride and splits it by solvent extraction. This brief starts from the
cerium-rich solid removed earlier, and uses no solvent extraction. The weak acid leach divides
the two branches: its solution leads towards #1228, its residue to this process. No stream or
burden is counted in both.

## Route

| Step | Conditions | Evidence |
| --- | --- | --- |
| Upstream, outside | Roast at about 400–800 °C in air to make cerium tetravalent, then leach with about 0.1–0.5 N HCl. Most cerium stays in the solid | [1, col. 2] |
| 1. Strong leach | 65 °C. Acid added over 2 h, then 7 h more, with boric acid and KCl | [1, col. 8, Example 3] |
| 2. Filter | Removes undissolved solids and KBF₄ | [1, col. 8, Example 3] |
| 3. Remove iron | NaOH to about pH 2.6, filter | [1, col. 6] |
| 4. Remove lead | Soluble sulfide, filter | [1, col. 6] |
| 5. Precipitate | Reacidify to about pH 1.0, then add soda ash slowly and stop before about pH 4.9 | [1, col. 6] |
| 6. Finish | Belt filter, dry | [1, col. 6] |

Boric acid matters because about half of the cerium can be present as fluoride [1, col. 4], which
HCl alone does not dissolve [1, col. 2]. The patent also quotes leach acid at 50–90 "weight percent
HCl" [1, col. 4]. Its examples use ordinary 37% or "concentrated" acid diluted with water, so
this brief relies on the example volumes.

Reactions used in the balance (written here, not taken from the patent):

- 2 CeO₂ + 8 HCl → 2 CeCl₃ + Cl₂ + 4 H₂O
- 4 CeF₃ + 3 H₃BO₃ + 12 HCl → 4 CeCl₃ + 3 HBF₄ + 9 H₂O
- HBF₄ + KCl → KBF₄ + HCl
- 2 CeCl₃ + 3 Na₂CO₃ → Ce₂(CO₃)₃ + 6 NaCl
- Cl₂ + 2 NaOH → NaCl + NaOCl + H₂O, in the scrubber

**The first reaction releases chlorine.** An earlier Union Oil patent confirms it for this step: the
leach runs in a closed reactor, the chlorine is purged with air and caustic soda scrubs it
[8, col. 1 and 3]. It proposes scrubbing with a slurry of roasted bastnaesite to save caustic. A
reducing agent could avoid the chlorine: the control test in [1, col. 7] used hydrogen peroxide.

## Screening balance

### Inputs to the calculation

| Quantity | Value | Basis |
| --- | --- | --- |
| Concentrate | 60 wt% cerium as CeO₂ | [1, claim 37] gives "at least about". Value **ASSUMED** |
| Form of cerium | Half CeO₂, half CeF₃ | [1, col. 4]. All fluoride as CeF₃ is **ASSUMED** |
| Reagents per 58 g concentrate | 10.95 g H₃BO₃, 13.2 g KCl, 45 mL water, 155 mL acid | [1, col. 8, Example 3] |
| Acid | 37 wt% HCl, 1.18 kg/L | **ASSUMED** for "concentrated" |
| Cerium dissolved | 92%, the same for oxide and fluoride | [1, col. 8, Example 3]. Equal split **ASSUMED** |
| Cerium in finished carbonate | 82% of feed | [1, col. 8, Example 2] |
| NaOH and Na₂CO₃ solutions | 50 wt% and 20 wt% | 50% from [1, col. 7], 20% **ASSUMED** |
| Filter cake | 35 wt% TREO | **ASSUMED** |
| Chlorine scrubber | 4 wt% NaOH, no excess, all chlorine absorbed | **ASSUMED**. The test in [8, col. 4] trapped chlorine in 1 M NaOH, which is about 4 wt% |

Examples 2 and 3 are combined, which is **ASSUMED** to be valid: Example 3 has the preferred recipe
but no final yield. Example 2 dissolved 91%, almost the same, and reports the 82%.

**Feed:** 427.5 / 0.82 = 521.3 kg CeO₂ equivalent, and 521.3 / 0.60 = **868.9 kg concentrate**
(dry). That is 3.029 kmol cerium.

### Mass balance per 1,000 kg of product

All values are *calculated*.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Cerium concentrate, dry | 868.9 | **Cerium carbonate product** | **1,000.0** |
| Hydrochloric acid, 37% | 2,740.0 | Undissolved solids | 331.9 |
| Boric acid | 164.0 | KBF₄ | 131.6 |
| Potassium chloride | 197.8 | Scrubber liquor | 1,442.6 |
| Slurry water | 674.1 | Water evaporated in dryer | 285.7 |
| NaOH solution, 50% | 1,494.5 | NaCl in salt liquor | 1,551.6 |
| Na₂CO₃ solution, 20% | 2,084.2 | Cerium lost after the leach, as CeCl₃ | 74.7 |
| NaOH solution to scrubber, 4% | 1,393.2 | Unused KCl and H₃BO₃ | 219.2 |
| | | Water in salt liquor | 4,579.5 |
| **Total** | **9,616.8** | **Total** | **9,616.8** |

Rows are rounded, so they may differ from the totals by 0.1 kg.

**The balance ends after the chlorine scrubber**, at the same gate as the boundary table. The leach
releases 49.4 kg chlorine (0.697 kmol), an internal stream. It takes up 55.7 kg NaOH, supplied as
1,393.2 kg of 4% solution. The scrubber liquor is 40.7 kg NaCl, 51.9 kg NaOCl and 1,350.1 kg water.
Purge air passes through unchanged and is left out on both sides. Its flow, the caustic excess and
any chlorine or HCl that slips through are **OPEN**.

On a 100% basis the reagents are 1,013.8 kg HCl, 802.9 kg NaOH (747.2 to the process,
55.7 to the scrubber) and 416.8 kg Na₂CO₃. Wash water, sulfide, the acid used to return to pH 1.0 and any excess soda ash are left out and are **OPEN**.
So is where the later cerium loss goes: iron cake, lead cake or liquor. All concentrate that is neither
cerium nor rare earth in the product is counted as undissolved, although some of its iron, lead and
alkaline earths will dissolve.

### Closure checks

| Check | In | Out | Result |
| --- | ---: | ---: | --- |
| Total mass, kg | 9,616.8 | 9,616.8 | Closes. Water in both liquors is calculated from the reactions, not used to close the total |
| Cerium, kg as CeO₂ | 521.3 | 427.5 product + 41.7 undissolved + 52.1 lost later | Closes. The later loss is the difference between the 92% and 82% yields |
| Chlorine, kmol Cl | 30.458 | 29.065 process streams + 1.393 scrubber liquor | Closes |
| Sodium, kmol Na | 27.941 | 26.548 salt liquor + 1.393 scrubber liquor | Closes |

These checks show that the arithmetic is consistent. They do not validate the yields. Two results can
be compared with the sources:

- **Fluorine:** half the cerium as CeF₃ gives 9.9 wt% F in the concentrate. The patent claims at
  least about 10% for a 60% CeO₂ solid [1, claim 37].
- **Remaining acid:** 18.7 of 27.8 kmol HCl is unused, about 6 N on the liquid added. The patent
  prefers at least about 4 N [1, col. 4].

### What moves the result

| Case | Cerium yield | Concentrate, kg |
| --- | ---: | ---: |
| Conventional, low | 35% | 2,036 |
| Conventional, high end of typical | 50% | 1,425 |
| Conventional, best | 65% | 1,096 |
| **Base case with boric acid and KCl** | **82%** | **869** |

**Acid excess dominates the reagents.** Two thirds of the HCl is not consumed by the leach and is
then neutralised, which uses all the NaOH outside
the scrubber and makes about 70% of the NaCl in the salt liquor. Example 1 used only
85 mL acid per 80 g concentrate but kept 61% of the cerium in solution [1, col. 7]. With no later
loss, that would mean 1,168 kg concentrate and 1,464 kg acid instead of 2,740 kg. Acid recovery or a
leaner leach should be the first thing tested.

## Energy

| Item | Calculation | MJ |
| --- | --- | ---: |
| Heat the leach from 25 to 65 °C | (868.9 kg × 0.5 + 3,775.8 kg × 3.2) kJ/(kg K) × 40 K | 501 |
| Evaporate water in the dryer | 285.7 kg × 2.257 MJ/kg | 645 |
| **Useful heat** | | **1,146** |
| Fuel for the leach | 501 / 0.80 | 626 |
| Fuel for the dryer | 645 / 0.70 | 921 |
| **Natural gas** | | **about 1,550** |

The heat of evaporation, 2.257 MJ/kg, is that of water at 100 °C and 1 atm, calculated with IAPWS-IF97
[9]. That drying needs only this heat is **ASSUMED**: warming the cake and freeing water bound in the
carbonate are not itemised, but left to the dryer efficiency. Heat capacities and both efficiencies are
**ASSUMED**. Heat losses during the 9 h leach and all heats of reaction in the leach are **OPEN**. Direct CO₂ is about 78 kg, with the gas factor in [7]. The
carbonate itself releases none before calcination.

- **Drying depends on the cake.** At 40% TREO in the cake, evaporation falls from 286 to 125 kg.
- **Neutralisation gives off about 1,040 MJ** (18.7 kmol at 55.8 MJ/kmol). The molar value is
  *calculated* from the formation enthalpies of liquid water, −285.830 kJ/mol, and aqueous OH⁻,
  −230.015 kJ/mol [10]. It holds at 25 °C and infinite dilution. Using it for this strong acid and
  50% caustic is **ASSUMED**, and leaves out their heats of dilution. Scrubber heat is **OPEN**.
  The release exceeds the leach heating duty, so cooling is needed and heat recovery is possible.
- **Electricity is OPEN.** No open figure for the filters, pumps, stirring or scrubber was found.

## Wastes and hazards

| Stream | Concern |
| --- | --- |
| Leach residue | Holds undissolved cerium compounds, including a little monazite [1, col. 7]. The concentrate also contains thorium and lead [1, col. 2]. Radioactivity and disposal class are **OPEN** |
| KBF₄ | Formed with the residue in one filter cake in Example 3. Adding KCl after filtration, as in Example 2, keeps it separate. No sale is credited |
| Iron and lead cakes | Lead sulfide is hazardous. Amounts are **OPEN** |
| Salt liquor | About 1.55 t NaCl per tonne of product, with boron. Boron may limit discharge or reuse |
| Chlorine | About 49 kg per tonne, *calculated*, absorbed in the scrubber. The liquor holds about 52 kg NaOCl, which must be destroyed or used before discharge. How is **OPEN** |

Where thorium goes must be measured before any model is built. It may follow the residue, the iron
cake or the product.

## Scale and deployment

- **Feed supply:** US concentrates held an estimated 51,000 t REO in 2025 [5, p. 1]. With cerium at
  50.2% of the rare earths at Mountain Pass [3, PDF p. 36], that is about 25,600 t CeO₂ equivalent
  (*calculated*, applying that share to all of it).
- **Ore concentrate behind one tonne:** at least 521.3 / 0.502 / 0.60 = 1,730 kg of bastnaesite
  concentrate at 60% REO [1, col. 2]. It is a minimum, because some cerium dissolves in the weak
  leach. That share is **OPEN**.
- **Today:** MP Materials removes cerium early as an insoluble solid, together with gangue, to save
  cost on NdPr [3, PDF p. 7]. Its planned 20,000 t/y of separated REO excludes cerium concentrate
  [3, PDF p. 21]. The reserve study recovers only 11.5% of the cerium as chloride
  [3, PDF p. 36], so most of it stays available. No current carbonate production from this material was found.
- **Value:** at the 2025 oxide price, the contained CeO₂ is worth about 730 USD per tonne of product
  (*calculated*). That is little to pay for more than 2 t of reagents. Reagent prices are **OPEN**.

**Status:** the conventional route is described as past practice. Current operation of either variant is
**OPEN**.

## Links to the library

| Need | Existing process |
| --- | --- |
| NaOH | `chlor-alkali-1` |
| HCl | `hydrogen-chloride-1` |
| Na₂CO₃ | `soda-ash-1`, `soda-ash-trona-1` |
| KCl | `potassium-chloride-1` |
| Chlorine scrubbing | `sodium-hypochlorite-1` as a reference. No credit taken |

The [catalytic converter brief](857-automotive-catalytic-converter.md) and the
[luminescent materials brief](1073-luminescent-materials.md) also mention cerium. Both need purer
material than this grade, so no link is proposed.

## Before a model

| Gap | Needed |
| --- | --- |
| Concentrate | Full assay: rare earths, F, Fe, Pb, Th, P and alkaline earths, plus moisture |
| Yield | One run of Example 3 carried through to dried carbonate |
| Acid | Yield against acid dose, and whether spent acid can be recycled |
| Chlorine | Measured off-gas, or a test with a reducing agent |
| Impurities | Thorium, lead, boron and fluoride in the product and in each waste |
| Filtration and drying | Cake moisture, wash ratio and final water content |
| Electricity | Metered or vendor data |
| Deployment | A named plant, its capacity and present status |

## Source register

Links were read on 2026-12-31, except sources 7 and 9. Only facts are used, in our own words. No text,
table or figure is copied, and no licensed database was used.

| Key | Source | Parts used | Reuse basis |
| --- | --- | --- | --- |
| 1 | [US 5,433,931](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5433931) (1995), Recovery of cerium | col. 2, 4, 6–8, Examples 1–3 and Table 1, claim 37 | Patent, facts cited |
| 2 | US EPA (2012), [Rare Earth Elements: A Review of Production, Processing, Recycling, and Associated Environmental Issues](https://nepis.epa.gov/Adobe/PDF/P100EUBC.pdf) | Section 4.3.1 (PDF p. 52), notes to Figure C-1 (PDF p. 132) | US government work, facts cited |
| 3 | MP Materials, [Form 10-K for 2025](https://s25.q4cdn.com/570172628/files/doc_financials/2025/q4/MP-Materials-2025-10K-FINAL.pdf) | PDF pp. 7, 21, 35, 36 | Company filing, facts cited |
| 4 | [US 6,986,798](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6986798) (2006), Cerium-based abrasive | col. 2 | Patent, facts cited |
| 5 | USGS (2026), [Mineral Commodity Summaries, Rare Earths](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths.pdf) | p. 1 | US government work. Prices are credited there to Argus Media, three values cited |
| 6 | Thermo Scientific, [certificate of analysis 15295, lot F25N16](https://assets.fishersci.com/TFS-Assets/GC/certificate/Certificate-of-Analysis/015295-F25N16.pdf) | p. 1 | Copyrighted, two values cited |
| 7 | US EIA, [Carbon Dioxide Emissions Coefficients by Fuel](https://www.eia.gov/environment/emissions/co2_vol_mass.php) | Natural gas, 52.91 kg CO₂ per million Btu, taken from the [#1293 brief](1293-calcium-sulfate.md) and not read again | US government work |
| 8 | [US 4,980,139](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4980139) (1990), Method for removing chlorine from a gas stream | col. 1, 3 and 4 | Patent, facts cited |
| 9 | [IAPWS-IF97](https://iapws.org/relguide/IF97-Rev.html) water and steam formulation, run with the `iapws` Python package | Saturated liquid and vapour enthalpy at 0.101325 MPa | Public formulation, own calculation. The linked page was not read |
| 10 | CODATA, [Key Values for Thermodynamics](https://www.codata.info/resources/databases/key1.html) | Rows H₂O (l) and OH⁻ (aq), formation enthalpy at 298.15 K | Two values cited as facts |

**Encyclopedia chapters.** The Kirk-Othmer and Ullmann chapters named in the issue were not read. No
value here comes from them, and their relevant sections are **OPEN**.

**Not reached.** Google Patents refused automated requests, so its pages were not used. The patents
above come from the USPTO. Other cerium carbonate patents found by search were not read, and their
contents are **OPEN**.
