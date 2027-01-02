---
stage: design-brief/v1
issue: 1090
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1090-methacrylic-acid.md
    issue: 1090
    author: claude
  sha256: bb163b7739b4992858fd7664f4d0b175a69f18849e01a8a466c37dd16624b518
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of glacial acid and a chosen capacity of 25 kt/a, matching the
          size announced for Shanghai.
      feeds:
        state: present
        evidence: Result table gives 1,504.5 kg tert-butanol, fed at 85 wt% with 265.5 kg water, and 1,593.9
          kg oxygen consumed per tonne.
      product_grade_state:
        state: present
        evidence: Product sets inhibited glacial acid of at least 99.5% with at most 0.1% water and 200
          ppm MEHQ, held in the storage tank.
      route:
        state: present
        evidence: Routes selects two-stage oxidation of tert-butanol through methacrolein, then heptane
          extraction and vacuum distillation.
      boundary:
        state: present
        evidence: Boundary covers both oxidations, quench, methacrolein recovery, purification and off-gas
          treatment. Feed and catalyst making and esterification are out.
      assumptions:
        state: present
        evidence: Basis for 1,000 kg assumes a 5% purification loss. Boundary assumes heptane recovers
          as much acid as the xylene mixture in the patent balance.
      comparison:
        state: present
        evidence: Sensitivity cross-checks the 60.2 mol% yield against a producer article's 0.86 t isobutene
          per t MMA, equal to 65.2 mol%.
      target:
        state: present
        evidence: Priority points to a concept-level model as the use of this balance, after open points
          1 to 3. The wording is thin and names no diagram or stream table.
    consistency:
      confirmed: true
      evidence: Recomputed the 98.2% carbon closure, 57.2 mol% isolated yield, every balance line, heat
        of 18.8 GJ, treated CO2, sensitivity cases and ACH acid demand; all agree within rounding. Tert-butanol-1
        supplies 100 kt/a against 37.6 needed.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] 25,000 metric tons and added glacial acid in Shanghai; [2] the C4 plant,
        isobutene by pipeline and an acid unit on site; [3] C4 in China, acetone and hydrogen cyanide
        at Worms and Wesseling; [6] the grade, inhibitor and storage limits; [7] crude above 98% and glacial
        above 99.5%, over 35 years at Ludwigshafen; [8] 1982 start, the 1989 C2 plant, 0.86 t isobutene
        per t MMA, 65% yield and the isobutane figures; [14] melting point, flash point, explosive limit
        and polymerisation. Unreachable: patents [4], [5], [9]-[12] and [15] (HTTP 429, rate limit). For
        [13] only the project page was read, without the enthalpies.'
    open:
    - 'Sources not read: patents [4] (stream tables behind the whole balance and the 60.2% yield), [5]
      (glacial column and 99.9% acid), [9] (one-pass yield and reactor temperatures), [10] (ACH yield
      and acid ratio), [11] and [12] (C2 yields) and [15] (oxygen to inhibitor ratio), all HTTP 429; [13]
      formation enthalpies, not shown on the page read. Needed: a reader who checks Example 1 and Tables
      1-3 of [4] first, then [5] Example 1, then the rest.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Current catalyst yield with recycle, glacial column recovery and heptane extraction data, which
      the brief wants before the model.
    - Steam, power and refrigeration of an acid-only plant.
    - Flammability limits, column inhibition and polymerisation safeguards.
---
# Methacrylic acid by two-stage oxidation of tert-butanol

[Issue #1090](https://github.com/ChemE-as-Code/process-library/issues/1090) · P1 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: model glacial methacrylic acid (MAA) made from tert-butanol by two gas-phase oxidations through methacrolein, then solvent extraction and vacuum distillation.** The plant ends at the inhibited acid in the storage tank. Esterification to methyl methacrylate (MMA) and all other derivatives are outside.

This is an unreviewed discovery brief, not a design. Maturity and review are **not assessed**, and no process ID is reserved.

Numbers in brackets such as [1] point to the [sources](#sources). *Calculated* marks a value derived here, **ASSUMED** a choice or estimate without a source, and **OPEN** a gap.

What the evidence supports:

- **Route: usable.** A C4 complex in Shanghai was expanded to 25,000 t of methacrylic acid to supply more glacial grade [1, 2, 3]. That its acid unit uses the C4 route is inferred, not stated.
- **Reaction and recovery balance: usable for screening.** One patent example prints every main stream from feed to solvent extract [4]. Its carbon closes to 98% (*calculated*).
- **Final purification: weak.** A second patent reaches 99.9 wt% acid but gives no recovery [5]. The 5% loss used below is **ASSUMED**.
- **Utilities and capital: OPEN.** No source read gives them for the acid.

## Product

| Item | Value | Status |
| --- | --- | --- |
| Substance | Methacrylic acid, C4H6O2, CAS 79-41-4 | Identity [6] |
| Grade | Glacial: at least 99.5% by gas chromatography, at most 0.1% water, colour at most 20 APHA | Producer specification [6, p. 1] |
| Inhibitor | 200 ± 20 ppm hydroquinone monomethyl ether (MEHQ) | Producer specification [6, p. 1] |
| Functional unit | 1,000 kg of glacial acid at the plant gate, taken as 999 kg MAA and 1 kg water | Composition **ASSUMED**, within the specification |
| Capacity | 25 kt/a, the size announced for Shanghai [1] | Choice |

Crude acid, sold or used on site for esters, is a different product. One licensor puts crude at above 98 wt% and glacial at above 99.5 wt% [7].

## Routes and demonstrated scale

| Route | Demonstrated scale | Yield evidence | Decision |
| --- | --- | --- | --- |
| **C4 oxidation** of isobutene or tert-butanol through methacrolein | Commercial since 1982 [8, p. 2], mostly for MMA. Shanghai: C4 plant fed with isobutene [2], glacial acid expanded to 25,000 t in 2010 [1]. Present output **OPEN** | 60.2 mol% MAA into the extract, methacrolein recycled ([below](#check-of-the-patent-example)); 68.4–68.7 mol% in one pass at the reactor outlet [9, Example 2] | **Selected** |
| **Acetone cyanohydrin (ACH)**, amide in sulfuric acid, then hydrolysis with water | Commercial for MMA, for example at Worms and Wesseling [3]. Capacity for the acid itself **OPEN** | 90.6 mol% of ACH to amide plus acid after cracking, bench scale [10, Example 2]. Hydrolysis and purification losses not included | Second variant |
| **C2**: propionaldehyde and formaldehyde to methacrolein, then oxidation | One plant, Ludwigshafen, over 35 years [7]; built in 1989 for 40,000 t/a MMA and 5,000 t/a MAA [8, p. 8] | 94.2% methacrolein on propionaldehyde [11, Example 17] × 83.4 mol% MAA on methacrolein [12, Example] = 78.6% (*calculated*; two separate experiments) | Third variant |
| Isobutane in one step | Not commercial in 2004 [8, p. 9] | About 10% per pass; about 52% estimated with recycle [8, pp. 9–11] | Rejected |
| Isobutyric acid dehydrogenation | Abandoned [8, p. 9] | None collected | Rejected |

**Why C4.** It is the only route found with both a printed stream table and a matching purification to glacial grade in open patents. It has been run by several companies in several countries [8, pp. 3–4]. Its feeds are already library products.

**This differs from the first literature scan on the issue**, which proposed the C2 route because a producer describes it through to glacial acid. C2 has the higher yield on paper. Against it: one known plant, two unconnected patent examples, and a propionaldehyde feed that the library has only as a [brief](835-propionaldehyde.md). If merchant-acid practice matters more than a connected balance, C2 is the alternative to take.

**Why not ACH first.** `methyl-methacrylate-1` already models the same chemistry up to the amide. The route also produces large amounts of ammonium bisulfate:

- The bench feeds correspond to 1.47 mol H2SO4 per mol ACH (*calculated* from [10, Example 1]).
- At 90.6% yield and no later loss, 1,000 kg of product needs 1,090 kg ACH and 1,844 kg H2SO4 (*calculated*).
- At least 1,336 kg NH4HSO4 forms with the product acid (*calculated* from C4H7NO + H2SO4 + H2O chemistry, 1 mol per mol). Excess acid and organics come on top.

**Tert-butanol or isobutene.** Both are used commercially; tert-butanol splits into isobutene and water on the first catalyst [8, p. 5]. Tert-butanol is chosen because the full balance in [4] uses it. An isobutene case is a small change: the same patent has one [4, Example 2].

## Boundary

**Inside**

1. **First oxidation.** Tert-butanol, air and recycled inert gas pass over a Mo–Bi–Fe oxide catalyst to give methacrolein. Example temperature: 340 °C salt bath [9, Example 1].
2. **Second oxidation.** The gas, with recycled methacrolein and more air, passes over a P–Mo heteropolyacid catalyst. Example temperature: 280 °C [9, Example 1].
3. **Quench.** Circulating aqueous acid cools the gas and condenses MAA, acetic acid and water; 50 °C at the bottom [4, Table 1].
4. **Methacrolein recovery.** Cold aqueous acid absorbs methacrolein from the gas, and inert gas strips it back to step 2 [4, Table 1].
5. **Extraction.** A solvent takes the MAA out of water. The patent balance uses xylene with MMA [4]; the glacial example uses *n*-heptane [5, Example 1]. Heptane is chosen, so that no ester enters the acid plant. That it recovers as much MAA is **ASSUMED**.
6. **Solvent removal**, by distillation, with the solvent returned.
7. **Glacial column.** Side draw at 78 °C bottom temperature and 24 mbar head pressure, with a hydroquinone-type inhibitor in the reflux [5, Example 1].
8. **Treatment** of off-gas, wastewater and residue by oxidation, plus inhibited, temperature-controlled storage.

**Outside:** production of tert-butanol or isobutene, catalyst manufacture, esterification, amide, anhydride and polymer production, and recovery of acetic acid for sale.

## Mass balance

### Check of the patent example

Example 1 of [4] feeds 9.3 mol/h of 85 wt% tert-butanol containing 57.95 mol% tert-butanol, or 5.389 mol/h. The table gives the products leaving the unit, net of recycled gas and solvent (*calculated* from Tables 2 and 3):

| Product | mol/h | mol per 100 mol tert-butanol |
| --- | ---: | ---: |
| MAA in extract (line 30 less line 29) | 3.243 | 60.2 |
| Acetic acid | 1.267 | 23.5 |
| Carbon monoxide | 2.202 | 40.9 |
| Carbon dioxide (line 18 less lines 3 and 24) | 2.716 | 50.4 |
| Methacrolein in vent | 0.109 | 2.0 |
| Light by-products, printed as acetone | 0.053 | 1.0 |
| Heavier by-products, printed as acrylic acid | 0.040 | 0.75 |

- **Carbon out is 98.2% of carbon in.** Nitrogen out in line 18 is 99.3% of nitrogen in through lines 2, 3, 24 and 41.
- **The 60.2% is an overall yield with methacrolein recycle.** It is measured in the extract and is not an isolated yield.
- **Conversion of methacrolein per pass is 60%** in the second reactor (6.43 mol/h in, 2.58 out), with 80% selectivity to MAA.
- It is a small pilot unit (0.4 kg/h tert-butanol) with catalysts of about 1980.

### Basis for 1,000 kg

- **Main reaction:** C4H10O + 1.5 O2 → C4H6O2 + 2 H2O.
- **Yield into extract:** 60.2 mol%, overall, from the example.
- **Isolated yield:** 60.18% × 0.95 = **57.2 mol%**. The 5% purification loss is **ASSUMED** and leaves as residue.
- **By-products:** the ratios in the table, except CO2.
- **CO2 closes carbon.** This gives 58.1 instead of the measured 50.4 mol per 100 mol, and so puts the missing 1.8% of carbon into CO2.
- **Water and oxygen** follow from the hydrogen and oxygen balances.
- **Methacrolein still in the liquids** (0.08 mol per 100 mol) and MAA in the wastewater (0.09) are counted as CO2.

### Result, before off-gas and waste treatment

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| tert-Butanol, 100% basis | 1,504.5 | **Glacial MAA** | **1,000.0** |
| Water in 85 wt% feed | 265.5 | MAA lost to residue (**ASSUMED**) | 52.6 |
| Oxygen consumed | 1,593.9 | Acetic acid | 286.6 |
| | | Carbon monoxide | 232.3 |
| | | Carbon dioxide | 518.9 |
| | | Methacrolein | 28.9 |
| | | Light by-products, as acetone | 11.6 |
| | | Heavier by-products, as acrylic acid | 11.0 |
| | | Water (265.5 fed + 957.7 formed − 1.0 in product) | 1,222.2 |
| **Total** | **3,363.9** | **Total** | **3,363.9** |

**Residual: 0.0 kg from unrounded values** (printed rows add to 3,364.1 out, from rounding). It is zero by construction, because CO2, water and oxygen were set by element balances. The independent test is the 98.2% carbon closure of the measured data.

Worked main line: 999 / 86.09 = 11.604 kmol MAA; 11.604 / 0.5717 = 20.297 kmol tert-butanol; × 74.12 = 1,504 kg. The theoretical minimum is 860 kg.

**Not in the table:** air nitrogen, unused oxygen, recycled gas, solvent, inhibitor and catalyst. At the example's 89 mol of air per 5.389 mol tert-butanol, fresh air is about 9,670 kg (*calculated*). Solvent make-up and catalyst life are **OPEN**.

### Sensitivity

Tert-butanol in kg per 1,000 kg of product (*calculated*):

| Yield before purification | 10% loss | 5% loss | 2% loss |
| --- | ---: | ---: | ---: |
| 60.2%, base | 1,588 | **1,504** | 1,458 |
| 68.7%, best one-pass result with tert-butanol [9, Example 2] | 1,391 | 1,318 | 1,278 |

The second row assumes that all MAA leaving the reactor reaches the extract and gives no credit for recycled methacrolein.

**Cross-check:** a 2004 producer article states 0.86 t isobutene per t MMA [8, p. 11, Table 5]. That is 65.2 mol% (*calculated*), in line with the 65% MAA yield it lists. The base case is therefore on the cautious side. Settling the catalyst yield matters more than any other input here.

## Heat, utilities and emissions

| Item | Per 1,000 kg | Status |
| --- | --- | --- |
| Heat released in both reactors | About 18.8 GJ (5.2 MWh) | *Calculated* at 25 °C, all species as gas, from the balance and formation enthalpies [13] |
| Heat from oxidising CO, methacrolein and other organic by-products | About 7.8 GJ | *Calculated* on the same basis; before evaporating any wastewater |
| Steam, electricity, cooling, refrigeration | **OPEN** | Reactor heat can raise steam; the net balance is not known |
| CO2 after treatment, without residue | 1,423 kg | *Calculated*, full oxidation |
| CO2 if the residue is burned too | 1,530 kg | *Calculated*. Fossil if the C4 feed is fossil. Fuel and power excluded |

The producer article lists 500 kWh of electricity and 1 t of steam *exported* per t of MMA [8, p. 11, Table 5]. That includes esterification and must not be used for the acid.

**Wastes and emissions**

- **Wastewater.** The example's stream holds 18.4 wt% acetic acid [4, Table 3, line 34]. At the same ratio it is about 1,520 kg per 1,000 kg of product (*calculated*). The patent evaporates it and burns the vapour over a catalyst. Biological treatment alone is described as unsuitable for the usual, weaker streams because of their high oxygen demand [4, description].
- **Off-gas** with CO, methacrolein and organics goes to an oxidiser. Part of the clean gas returns as diluent [4]. Destruction efficiency, NOx and CO slip: **OPEN**.
- **Residue** of polymer and heavies: composition **OPEN**; combustion **ASSUMED**.
- **Spent catalysts** contain molybdenum with bismuth or vanadium, depending on the recipe. Quantity and recycling route: **OPEN**.

## Hazards

- **Runaway polymerisation is the main hazard.** It can start spontaneously, above all at low inhibitor levels, and can burst a closed container [14].
- **MEHQ needs oxygen.** Store under air, never under inert gas [6, p. 2]. The columns also need inhibitor and an oxygen-containing gas; a patent example for ACH-based acid feeds 2.6 mol O2 per mol MEHQ [15, Example 2]. Air in the columns must be checked against flammability limits.
- **Freezing and thawing.** The acid melts at about 16 °C (61 °F) [14]. The producer asks for storage at 18–25 °C and warns that improper thawing can cause violent polymerisation [6, p. 2].
- **Corrosive and combustible.** It attacks tissue and metals. Flash point 170 °F (77 °C), lower explosive limit 2.4% [14].
- **Oxidation reactors.** Organics and oxygen are mixed at 280–340 °C. Feed composition must stay outside the explosive range, and methacrolein can self-oxidise between the stages [9, description]. Flammability data for the real mixture: **OPEN**.
- **Fouling.** Tar and polymer block the second catalyst bed and coolers [9, 12].

## Library overlap

| Entry | Relation |
| --- | --- |
| `tert-butanol-1` | **Main feed.** Sells 100 kt/a dry tert-butanol. This plant at 25 kt/a needs 37.6 kt/a (*calculated*). The feed is diluted to 85 wt% on site |
| `isobutene-1`, `isobutene-tba-1` | Feeds for the isobutene case: 28.5 kt/a at the same molar yield (**ASSUMED**) |
| `methyl-methacrylate-1` | Makes the ester by the ACH route with acid recycling. It neither isolates nor sells MAA, so there is no duplicate product. It is the template for an ACH variant |
| `acetone-1`, `hydrogen-cyanide-1`, `sulfuric-acid-1` | Feeds for the ACH variant only |
| `formaldehyde-1`, [propionaldehyde brief](835-propionaldehyde.md) | Feeds for the C2 variant only |
| `acrylic-acid-1` | Similar two-stage oxidation; useful as a modelling template |
| [#826](https://github.com/ChemE-as-Code/process-library/issues/826), methacrolein | Intermediate here, not a product |
| `methacrylic-acid-acetone-cyanohydrin` in `lci/open/chemicals-organics-b3.yaml` | Existing open Tier-0 estimate for the ACH route. It stays valid as a separate route |

**Point to check in the Tier-0 estimate.** It uses an assumed 90% overall yield and 1,266 kg H2SO4 per 1,000 kg, based on 1 mol of acid per mol, and calls the acid charge an upper bound. The bench data in [10] give 90.6% *before* hydrolysis and purification, and 1.47 mol acid fed per mol. Without acid recovery, demand would be about 1,844 kg. This brief does not change the estimate.

`coverage.yaml` and `chemicals/chemicals.yaml` have no methacrylic acid entry yet. A process would need both.

## Open points

1. **Yield of a current catalyst** with methacrolein recycle, over its life.
2. **Recovery in the glacial column**, and use of its top and bottom streams. [5] sends them to esterification, which is outside this boundary.
3. **Heptane extraction:** distribution data, solvent ratio and losses.
4. **Steam, power and refrigeration** for an acid-only plant.
5. **Tandem or separate oxidation stages.** Both are commercial [8, pp. 5–6]; the balance here is for the tandem layout.
6. **Acetic acid:** burn it, as here, or recover it.
7. **Present capacity by route** for the merchant acid, and whether Shanghai still runs at 25 kt/a.
8. **Vapour–liquid model** for MAA, water and acetic acid, including dimers in the vapour.

## Priority

**Keep P1.** The acid is a shared input for methacrylate esters, polymers and coatings, the main feed exists in the library, and the reaction balance is good enough for a concept-level model. Resolve points 1 to 3 first. Energy results should stay marked as estimates until point 4 is closed.

## Sources

Accessed 2026-12-29. Facts are restated in our own words; no table, figure or text is copied. Patents were read as Google Patents machine text, not checked against the page scans, so they are cited by example or table. US patent text is usually free of copyright unless it carries a notice; none was seen. For sources marked †, no open licence was found and only single facts are cited.

1. Evonik, 26 April 2010, [Evonik expands methacrylic acid capacities in China](https://publications.evonik.com/en/media/press-releases/corporate/evonik-expands-methacrylic-acid-capacities-in-china-april-26-2010-102854.html).† States 25,000 metric tons and additional glacial acid. The period is not printed; read here as per year. It does not name the route.
2. Evonik, 2009, [Evonik blazes a €250 million trail in Shanghai](https://publications.evonik.com/en/media/press-releases/corporate/evonik-blazes-a-250-million-trail-in-shanghai-104408.html).† C4 plant for MMA, isobutene by pipeline, methacrylic acid unit on the same site. That the acid unit uses the C4 route is inferred from [1], [2] and [3] together.
3. Röhm, [CHEManager interview with Hans Bohnen](https://www.roehm.com/en/detail/chemanager-magazine-interview-with-ceo-hans-bohnen).† C4 process in China, acetone and hydrogen cyanide process at Worms and Wesseling.
4. [US 4,618,709 A](https://patents.google.com/patent/US4618709A/en), waste water treatment in the production of methacrylic acid. **Main source of the balance:** Example 1, Tables 1–3.
5. [US 8,426,637 B2](https://patents.google.com/patent/US8426637B2/en) (Evonik Röhm), high purity methacrylic acid. Example 1, Tables 1 and 2: 99.91 wt% acid with 80 ppm water.
6. BASF, October 2017, [TI/CP 1655 e, Methacrylic acid, glacial](https://chemicals.basf.com/dam/jcr:2eca0412-c3cb-3509-a034-73be44ec6ce5/TI_CP_1655_e_Methacrylic_acid_glacial_190419_SCREEN_02.pdf).†
7. BASF, [SYNCRA MAA technology licensing](https://chemicals.basf.com/global/en/Petrochemicals/Technology-Licensing/MAA).†
8. K. Nagai and T. Ui, 2004, [Trends and future of monomer-MMA technologies](https://www.sumitomo-chem.co.jp/english/rd/report/files/docs/20040200_30a.pdf), *Sumitomo Kagaku* 2004-II.† A producer of C4-based MMA, so not neutral between routes.
9. [US 4,954,650 A](https://patents.google.com/patent/US4954650A/en) (Sumitomo Chemical, Nippon Shokubai), method for production of methacrylic acid. Examples 1 and 2, Table 1.
10. [US 9,260,368 B2](https://patents.google.com/patent/US9260368B2/en) (Rohm and Haas), MMA and/or MAA from acetone cyanohydrin and sulfuric acid. Examples 1 and 2.
11. [US 4,408,079 A](https://patents.google.com/patent/US4408079A/en), preparation of alpha-alkylacroleins. Example 17.
12. [US 5,087,744 A](https://patents.google.com/patent/US5087744A/en), preparation of methacrylic acid. Example and Table 1.
13. Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 (MIT licence), default gas-phase formation enthalpies in kJ/mol: tert-butanol −312.5, MAA −368.4, methacrolein −112.7, acetic acid −432.2, acetone −216.1, acrylic acid −330.6, water −241.8, CO −110.5, CO2 −393.5. The underlying tables were not read.
14. NOAA CAMEO Chemicals, [methacrylic acid](https://cameochemicals.noaa.gov/chemical/3869). US government site; values credited there to NTP (1992) and USCG (1999).
15. [US 7,253,307 B1](https://patents.google.com/patent/US7253307B1/en), process for production of methacrylic acid. Examples 1 and 2: inhibitor and air in the glacial columns.

The Ullmann and Kirk-Othmer chapters named in the issue were not opened. The issue thread carries a summary of the Ullmann chapter; no number here comes from it.
