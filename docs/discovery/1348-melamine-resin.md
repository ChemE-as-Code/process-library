# Melamine resin: aqueous impregnating resin for decorative paper

[Issue #1348](https://github.com/ChemE-as-Code/process-library/issues/1348) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are not assessed.

**Recommendation: keep at P3, and start with one liquid resin.** The reference grade is a water-based
melamine-formaldehyde (MF) resin for impregnating decorative paper, with 1.8 mol formaldehyde per mol melamine. It is
cooked in a batch kettle and stabilised with a little urea. The process ends at the resin storage tank. Drying and
curing in the paper belong to the laminate maker.

**One tonne of liquid resin takes about 400 kg melamine, 343 kg of 50 wt% formalin, 228 kg water and 29 kg urea**
(*calculated* from a patent recipe).

**The main gap is a plant batch record.** The recipe was published at 8 kg scale. Industrial production of MF resin is
documented, but not for this grade.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. F/M is mol formaldehyde per mol melamine.

## Product and functional unit

**Functional unit: 1 t of liquid resin at the storage tank outlet.** It contains 575 kg of resin solids in the reference
case. Results per tonne of solids are given next to it, because most published data use that basis.

| Property | Reference grade | Basis |
| --- | --- | --- |
| Use | Impregnating decorative paper for chipboard, fibreboard and laminates | [1, col. 3] |
| F/M | 1.8 | [1, Example 1]. The patent covers 1.7 to 3.5 |
| Stabiliser | Urea, 3% of the liquid resin | [1, Example 1] |
| Solids | 57.5 wt%, *calculated* with an **ASSUMED** degree of reaction | The patent gives 50–65 wt% as the usual range [1, col. 2]. The value for Example 1 is **OPEN** |
| Final pH | 10.1 at 25 °C | [1, Example 1] |
| Shelf life | About 8 weeks | [1, Example 1]. The storage temperature is **OPEN** |
| Free formaldehyde | **OPEN** | See [Releases and energy](#releases-and-energy) for similar resins |
| Viscosity and density | **OPEN** | |

Shelf life depends strongly on the recipe. An MF resin without urea kept for one week in [2, Comparative Experiment B].
A laboratory resin with F/M 2.5 and no modifier kept for two days [3, Table 1].

## Boundary: synthesis, not curing

| Stage | Treatment |
| --- | --- |
| Receiving and diluting formalin, handling melamine powder | Inside |
| Kettle reaction, cooling, urea addition, pH adjustment | Inside |
| Kettle cleaning, vent treatment, resin storage | Inside |
| Making melamine, formalin, urea, caustic and formic acid | Outside, linked as purchased feeds |
| Adding hardener, impregnating and drying the paper | Outside |
| Pressing and curing | Outside |

In the kettle, formaldehyde adds to melamine, and the product starts to link into short, still soluble chains. Curing
completes the network and makes it insoluble. One patent example dries the impregnated paper at 130–150 °C and presses it for
10 minutes at 140 °C [4, Example 1].

**Curing has its own releases, which must not be booked here:**

- **Water in the resin:** about 425 kg per tonne of liquid resin leaves in the paper dryer and press (*calculated*).
- **New water of reaction:** at most 77 kg per tonne of liquid resin (*calculated*), if every formaldehyde
  finally releases one water molecule.
- **Formaldehyde:** released when ether links between melamine units break down to shorter links (general chemistry, no
  source read). The amount is **OPEN**.

## Route and grade screen

| Option | Demonstrated scale | Decision |
| --- | --- | --- |
| **Aqueous resin, stabilised with urea** | This recipe: 7.9 kg batch [1, Example 1]. MF resin in general: US plants reported 2019 production data, all from batch operation [5, pp. 19–20 and 36]. Tonnage and kettle size are not published | **Selected.** The recipe gives every main charge, the pH steps and the end point. It needs no evaporation |
| Aqueous resin without modifier | Laboratory [2, 3] | Rejected. The two examples we found keep for only days to a week |
| Aqueous resin with acetoguanamine | About 100 kg batch [6, Example VII] | Variant for laminates that are bent after pressing. Needs a guanamine supply |
| Spray-dried powder | Called a commercial product in [4, Example 1]. US EPA describes drying the syrup [7, p. 28]. Tonnage **OPEN** | Later variant. The same kettle plus a dryer that removes about 740 kg water per tonne of solids (*calculated*) |
| Resin etherified with methanol | 13 m³ reactor, about 1,970 kg per batch [8, PDF pp. 7–9] | Rejected here, needs its own issue. A coating crosslinker with another recipe |

The etherified route is a different process. The example in [8] charges F/M 11 (*calculated*) and 3,440 kg methanol per
batch. Its excess formaldehyde and methanol must be recovered, and hydrochloric acid ends up as salt.

**Scale was not the reason for the choice.** The etherified resin has the best published batch size. We chose the
aqueous grade because its data are more complete and the process is simpler.

## Batch steps

All values are from [1, Example 1] unless stated.

| Step | Conditions | End point |
| --- | --- | --- |
| 1. Charge | Formalin, water and melamine in a stirred glass or stainless steel vessel | – |
| 2. Set pH | 9.2 with sodium hydroxide | pH |
| 3. Heat | To reflux in about 50 min. Example 7 uses 98 °C | Temperature |
| 4. React | Hold at reflux | **Water compatibility of 4.0**: one volume of resin takes four volumes of water before it turns cloudy |
| 5. Cool | To 40 °C in about 1 h | Temperature |
| 6. Stabilise | pH 8.8 with 25% formic acid, then add urea | Urea dissolved |
| 7. Finish | pH 10.1 with sodium hydroxide at 25 °C | pH |

**The hold time in step 4 is OPEN.** Another MF resin (F/M 1.8, *calculated*) needed 110 minutes at reflux, but it was cooked further, to
a water tolerance of 1.0 g/g [2, Comparative Experiment A]. The end point is therefore a test on samples and not a fixed time.

Other sources support the window. One prefers F/M 1.6–1.7 and pH 9.0–9.5, reacts at 90–120 °C, and reports 6–10 weeks
of stability [9, cols. 3–4].

## Screening balance

**Inputs:** the charges in [1, Example 1] are 3,680.5 g of 36.7% formalin, 819.5 g water, 3,153.3 g melamine and 229.5 g urea.
Together they are 7,882.8 g.

- Formaldehyde: 3,680.5 × 0.367 = 1,350.7 g, or 44.99 mol. Melamine: 3,153.3 ÷ 126.12 = 25.00 mol. F/M = 1.80.
- Rest of the formalin: 3,680.5 − 1,350.7 = 2,329.8 g. We count it as water. Its methanol content is **OPEN**.
- Water of reaction: **ASSUMED** 0.25 mol per mol formaldehyde. 44.99 × 0.25 × 18.015 = 202.6 g.
- Solids: 1,350.7 + 3,153.3 + 229.5 − 202.6 = 4,530.9 g, or 57.5%.
- **ASSUMED:** no loss, no evaporation. The caustic and formic acid are left out because the patent gives no amounts.

| Stream, kg | Per t liquid resin | Per t resin solids |
| --- | ---: | ---: |
| Melamine | 400.0 | 695.9 |
| Formaldehyde, as 100% | 171.4 | 298.1 |
| Water in the 36.7% formalin | 295.5 | 514.2 |
| Added water | 104.0 | 180.9 |
| Urea (the only modifier) | 29.1 | 50.7 |
| **Total in** | **1,000.0** | **1,739.8** |
| Resin solids | 574.8 | 1,000.0 |
| Water in the resin | 425.2 | 739.8 |
| **Total out** | **1,000.0** | **1,739.8** |
| *Of this water, formed by reaction* | *25.7* | *44.7* |

**To convert:** divide a value per tonne of liquid by 0.5748 to get the value per tonne of solids. The balance closes by
construction, so it does not test the recipe. Free formaldehyde is counted inside the solids.

### How much the assumed reaction water matters

| Water formed, mol per mol formaldehyde | Solids, wt% | Melamine, kg per t solids | Formaldehyde, kg per t solids |
| --- | ---: | ---: | ---: |
| 0 (only addition) | 60.0 | 666 | 285 |
| **0.25 (reference)** | **57.5** | **696** | **298** |
| 1 (upper limit) | 49.8 | 804 | 344 |

The charge per tonne of **liquid** resin is the same in all three cases. Only the split into solids and water moves. A drying test
on a real batch would settle it.

**Check against industry:** the US survey reports 727 kg melamine and 276 kg formaldehyde per tonne of MF solids, F/M 1.6
[5, pp. 35–36]. Our values are 4% lower and 8% higher, as expected for a higher F/M and some urea. The survey covers wood
adhesives and not our grade.

**The survey also lists 108 kg methanol per tonne of solids, which we cannot place.** Only 0.24 kg leaves to air. Melamine
and formaldehyde alone already add up to 1,003 kg. The methanol may stay in the resin or in the shipped liquid. This is **OPEN**.

## Fit with existing entries

| Entry | Relation |
| --- | --- |
| [Amino resins, #846](846-amino-resins.md) | Selected urea-formaldehyde and left MF to this issue. The kettle is similar, but that recipe has an acid stage and vacuum evaporation. Ours has neither. No overlap in product |
| [Melamine, #1080](1080-melamine-guanamines.md) | Supplies the melamine. Its boundary stops before resin production. It also defers the guanamines that the bendable laminate variant needs |
| `formaldehyde-1` | **Its 50 wt% formalin fits after dilution.** See below |
| `urea-1` | Can supply the urea |
| `melamine-formaldehyde-resin` in `lci/open/chemicals-organics-b3.yaml` | Existing screening estimate per kg of solids. **It assumes F/M 3.0**, so it holds 583 kg melamine and 417 kg formaldehyde per tonne |

**Formaldehyde strength:** 171.4 kg formaldehyde needs 342.7 kg of 50 wt% formalin. This brings 170.4 kg water and 1.0 kg
methanol (0.28 wt%, from `formaldehyde-1`). Another 228.2 kg water gives the same charge as the patent recipe. The
diluted solution has 30.0 wt% formaldehyde, which is why weaker formalin also works. The US plants received 50–53%
formaldehyde [5, p. 35]. Strong formalin must be kept warm until it is diluted, as noted in `formaldehyde-1`.

**The existing inventory probably understates melamine.** At F/M 1.6–1.8 the melamine need is 696–727 kg per tonne of
solids, which is 19–25% more than the 583 kg used now. Melamine causes 88% of the climate impact of MF resin in
[5, p. 62], so the difference matters. We changed nothing here. It should get its own issue.

**Size check** for an **ASSUMED** 10,000 t/a of liquid resin: 4,000 t/a melamine and 3,430 t/a of 50 wt% formalin. This
is about 2% of the 160,000 t/a of formalin that `formaldehyde-1` makes.

## Releases and energy

| Item | Published value | Status for this grade |
| --- | --- | --- |
| Free formaldehyde in the resin | 0.10–0.2% for resins with F/M 1.40–1.65 and acetoguanamine [6, Examples I and VII, Experiment A]. 1.15% at F/M 2.5 without modifier [3, Table 1] | **OPEN**. We expect the urea to lower it (not measured) |
| Formaldehyde to air, US plants 2019 | 0.019 kg per t solids [5, p. 36] | Usable for screening, about 0.011 kg per t liquid (*calculated*) |
| Formaldehyde to air, uncontrolled, older estimate | 0.15–1.5 kg per t of 37% formalin used [7, p. 28] | About 0.07–0.7 kg per t liquid (*calculated*). Covers urea resins too, and vacuum water removal, which we do not have |
| Methanol to air | 0.24 kg per t solids [5, p. 36] | Depends on the methanol in the formalin, **OPEN** |
| Wastewater | 1.3 kg per t solids sent to treatment [5, p. 36] | **Kettle wash water is OPEN.** The low figure suggests that wash water is reused or not counted |
| Electricity | 69 kWh per t solids [5, p. 36] | About 40 kWh per t liquid (*calculated*) |
| Natural gas | 26.7 m³ per t solids [5, p. 36] | About 15 m³ per t liquid (*calculated*) |
| Cooling duty and heat of reaction | – | **OPEN** |

The survey assigns the energy of on-site formaldehyde production to formaldehyde by an allocation rule [5, p. 23].
Its energy values are therefore not metered for the MF kettle alone.

**Heat check:** warming 1 t of charge by 75 K at an **ASSUMED** 3 kJ/(kg·K) takes 225 MJ. The survey gas equals about
580 MJ per tonne of liquid at an **ASSUMED** 38 MJ/m³. The order of magnitude fits, with room for boiler losses,
reflux and cleaning.

**Emission points:** US EPA names vacuum water removal, kettle cleaning between batches, and leaks from valves and pumps
[7, p. 28]. Our route has no vacuum step and hence no distillate. The vents that remain are charging, reflux, cleaning and
tank breathing.

**US rule:** for resins that are not solvent-based, one compliance option caps organic hazardous air pollutants from all
reactor batch vents at 0.0057 kg per t of product in existing plants and 0.0004 kg in new ones [10, § 63.1406(a)].
Flaring and percentage reduction are the other options. A design needs vent treatment either way. Its type is **OPEN**.

**Hazards:** the reaction releases heat, so charging and heating need control. Formaldehyde vapour and melamine dust need
containment. A resin batch left too long or acidified by mistake can set solid in the kettle.

## Before opening a folder

**Keep P3.** The feeds are well covered and the balance is simple. But a folder built now would rest on an 8 kg recipe and
on energy data for another MF grade. The urgent and cheap step is to correct F/M in the existing inventory record.

| Needed | Why |
| --- | --- |
| One plant batch sheet for an impregnating resin: charges, times, kettle size, batches per day | Moves the recipe from laboratory to plant scale |
| Solids by drying test, free formaldehyde, viscosity and density of the same batch | Fixes the solids split and the product specification |
| Caustic and formic acid use | Left out of the balance |
| Methanol in the formalin, and where it goes | Explains the 108 kg in the survey |
| Volume and formaldehyde content of kettle wash water | Largest unknown waste stream |
| Metered steam, power and cooling per batch | Replaces allocated survey data |
| Vent flow, composition and treatment | Needed for the emission inventory |
| A producer that confirms this grade and its yearly tonnage | Deployment of the selected route is still **unverified** |

## Source register

Read in part, at the places cited. Numbers are restated in our own form. Patents were used for facts only.

1. [US 4,454,277](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4454277), storage-stable aqueous MF
   resin solutions, cols. 1–6. **Reference recipe.**
2. [US 6,706,856 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6706856), crystalline melamine and
   its use in resins, col. 7.
3. Lan et al. (2019), Melamine formaldehyde resins, *BioResources* 14(4), 9916–9927,
   [PDF](https://bioresources.cnr.ncsu.edu/wp-content/uploads/2019/10/BioRes_14_4_9916_Lan_YMCB_Prodn_High_Flexib_MF_Resins_EthyleneGlycol_Caprolactam_16452.pdf).
4. [US 4,038,229](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4038229), impregnating melamine
   resins, col. 3.
5. Athena Sustainable Materials Institute (2022),
   [LCA of North American Wood Resins](https://www.compositepanel.org/wp-content/uploads/Wood-Resins-LCA-Report_Final_Athena-With-CRS_Feb-2022-1.pdf).
   Only its plant survey data and one result share were used, and none of the licensed database values it compares with.
6. [EP 0 561 432 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0561432NWA1/document.pdf),
   guanamine-modified MF resin, pp. 3–4.
7. US EPA (1991), [Locating and Estimating Air Emissions from Sources of Formaldehyde](https://www.epa.gov/sites/default/files/2020-11/documents/formaldehyde.pdf),
   EPA-450/4-91-012, printed pp. 23 and 28.
8. [EP 0 070 924 A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP0070924NWA2/document.pdf),
   hexakis(methoxymethyl)melamine, Example 1.
9. [US 6,001,925](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6001925), modified MF resins for
   laminates, cols. 3–4.
10. [40 CFR § 63.1406](https://www.law.cornell.edu/cfr/text/40/63.1406), US emission standard for amino and phenolic resins.

**Not reached, so OPEN:** Google Patents and the Schwerin state environmental office (StALU Westmecklenburg) refused our
requests. The second has a 2021 notice on a glue and impregnating resin plant in Wismar, which is a good lead for plant scale. A product page
for a laminating resin powder at Knowde and the UK copy of the EU conclusions on wood-based panels returned no content.

**Encyclopedia record:** [Kirk-Othmer](https://doi.org/10.1002/0471238961), Melamine Resins. Title only, no values used.
