# Tetrabromobisphenol A: brominated flame retardant from bisphenol A

**Unreviewed discovery brief for [#875](https://github.com/ChemE-as-Code/process-library/issues/875) (bromine compounds) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

Numbers in parentheses point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic. TBBPA is tetrabromobisphenol A, C₁₅H₁₂Br₄O₂, CAS 79-94-7.

**Recommended first model:** TBBPA powder from bisphenol A and bromine in chlorobenzene. Hydrogen peroxide turns the hydrogen bromide back into bromine inside the reactor. The product crystallises from the solvent, and the mother liquor is recycled.

Five findings matter most:

1. **Peroxide halves the bromine demand.** The reaction needs 0.588 kg Br₂ per kg TBBPA instead of 1.175 kg (*calculated*). The cited example charges 0.626 kg.
2. **No hydrogen bromide co-product leaves.** Without peroxide it would be 0.595 kg per kg TBBPA (*calculated*).
3. **Yield is known, conversion is not.** The example gives 96.7% isolated yield. Another 1.6% stays in the last mother liquor. Nobody measured leftover bisphenol A, so its conversion is OPEN. It is at least 98.2% if the product is pure (*calculated*).
4. **Full recycle does not hold the quality.** The colour is worse than a published quality target in batches 9 and 10, so the plant needs a mother-liquor bleed.
5. **The best-documented operating plant uses another solvent.** Albemarle's site in Arkansas brominates in ethanol. We found no usable yield and by-product balance for it, so it stays a variant.

## Why this product

The library already covers many bromine compounds. A new entry should add one it lacks.

| Member of the family | Status in the library |
| --- | --- |
| Bromine | `bromine-1` |
| Hydrogen bromide, 48 wt% acid | `hydrogen-bromide-1` |
| Bromomethane, ethylene dibromide, carbon tetrabromide, benzyl bromide | `bromomethane-1`, `ethylene-dibromide-1` (design brief only), `carbon-tetrabromide-1`, `benzyl-bromide-1` |
| N-Bromosuccinimide, phosphorus tribromide | `n-bromosuccinimide-1`, `phosphorus-tribromide-1` |
| Methylmagnesium bromide, methyltriphenylphosphonium bromide | `methylmagnesium-bromide-1`, `methyltriphenylphosphonium-bromide-1` |
| Calcium, sodium, zinc, lithium, potassium and ammonium bromide; bromates | [Bromide and bromate salts brief](1588-bromide-bromate-salts.md) |
| **Brominated flame retardants** | **Not covered** |

Flame retardants and clear drilling brines are the two leading uses of bromine worldwide (1, p. 1). The brines are scoped in the salts brief, so flame retardants are the main gap. TBBPA is the choice within them because:

- It has historically been the flame retardant with the largest production volume worldwide (2, PDF p. 17).
- Three of its feeds have a library process: `bisphenol-a-1`, `bromine-1` and `hydrogen-peroxide-1`, which already delivers 50 wt% peroxide.
- Patents disclose full recipes with yields.

Other flame retardants stay with [#997](https://github.com/ChemE-as-Code/process-library/issues/997). Bromochloromethane, dibromomethane, 1-bromo-3-chloropropane and the fine intermediates stay with #875 as variants. No library LCI mapping uses TBBPA, so there is nothing to replace today.

## Product and functional unit

| Item | Proposal | Status |
| --- | --- | --- |
| Functional unit | **1 kg dry TBBPA powder** at the plant gate | Proposed |
| Purity | At least 98.5 wt% TBBPA | Proposed. US 5,527,971 gives this for its most preferred products (7, col. 18 l. 34–36). Composite samples from the main suppliers tested at 98.9–99.17% (3, p. 5) |
| Colour | Below about 50 APHA | Quality claimed in the same patent (7, col. 12 l. 33–35) |
| Hydrolysable bromide | Below about 60 ppm | Same patent (7, col. 12 l. 35–36). **Route A is not shown to meet it**, see [quality](#mother-liquor-bleed-and-quality) |
| Melting point | 178–182 °C, as measured on ten batches | Reported, not a limit (4, Table 2) |
| Water content | **OPEN** | No eligible source for a limit |

These are targets from a patent and test results from a public report. They are not a sales specification. A buyer's limits are still needed (**O-7**).

The example gives no assay. The balance below counts its dry product as pure TBBPA (**ASSUMED**).

## Routes and demonstrated scale

| Route | Demonstrated scale | Verdict |
| --- | --- | --- |
| **A. Bromine and peroxide in chlorobenzene, sulfite wash, mother liquor recycled** | The patent says peroxide bromination in chlorobenzene was already run on the industrial scale, without mother-liquor recycle (4, col. 2 l. 11–20). The recycle version was run at pilot scale (4, col. 4 l. 37–47). Tonnage and present use OPEN | **Selected** |
| B. Bromine in ethanol, bromide brine sent back to bromine recovery | **Operating plant.** The 2022 air permit for Albemarle's Magnolia site describes it (5, PDF p. 93). USGS reported a 50,000 t/a TBBPA plant there in 2000, with a continuous process (6, p. 15.3). That the 2000 plant used ethanol is our inference | *Variant*, and the first alternative to work up |
| C. Bromine in methanol, methyl bromide as co-product | Commercial in the 1990s (7, col. 1 l. 12–33; 8, col. 1 l. 17–30). Tonnage OPEN | *Rejected*: up to 0.4–0.5 kg methyl bromide per kg TBBPA (7, col. 1 l. 17–20), an ozone-depleting substance |
| D. Bromine and peroxide in methanol and water | Laboratory examples. Claims 0.002–0.010 kg methyl bromide per kg TBBPA (7, col. 2 l. 36–44) | *Variant* of B |
| E. Hydrobromic acid and peroxide in chlorobenzene | Ten laboratory batches, 94.5% yield (4, Example 2) | *Variant* of A for sites with spare acid |
| F. Sodium bromide, sodium bromate and hydrochloric acid in dichloromethane | Three recycled batches of 0.5 kg bisphenol A, 85.4% yield (9, Example 8) | *Rejected*: laboratory scale, and a sodium chloride effluent |

**Why A and not B.** Route B has the better proof of operation. Route A has the better open data: feed ratios, ten batch yields, solvent volumes and a by-product amount in one source. It also avoids an alkyl bromide co-product. The permit names ethyl bromide as a by-product of route B but gives no quantity. If a balance for B is found, compare the two again (**O-1**).

**Drawbacks of A**, as a competing patent sees them: the cost of handling, purifying and recycling the halogenated solvent, and the energy and time for cooling crystallisation (7, col. 2 l. 4–10).

**Market size.** The EU risk assessment quotes two estimates of world output from 2001: more than 120,000 t/a and 150,000 t/a. The second includes derivatives. It also quotes an industry figure for demand in 1999: 121,300 t/a in the United States, Europe and Asia together (3, pp. 17–19). We found no newer world figure that we may use. US manufacture and import together were 10–50 million lb in 2023 (2, PDF p. 17), or 4,500–22,700 t (*calculated*).

## Boundary

| Boundary | Content |
| --- | --- |
| Feeds | Solid bisphenol A, liquid bromine, 50 wt% hydrogen peroxide, sulfuric acid, sodium sulfite, chlorobenzene make-up, water |
| Inside | Bromination, heating and phase split, sulfite wash, two water washes, cooling crystallisation, centrifuge, dryer with solvent recovery, mother-liquor recycle, bleed distillation, vent scrubbing |
| Outside | Making the feeds, wastewater treatment beyond the plant fence, compounding, epoxy resin, use and disposal |
| Bromine source | Purchased liquid bromine, `bromine-1` |
| Hydrogen bromide | **Recovered and reused in the reactor** by peroxide. No acid is exported. Slip to the vent is OPEN |
| Scale | **OPEN.** The 50,000 t/a figure belongs to route B and is not carried over |
| Operating mode | Batch, as in the example |

For orientation only: each 10,000 t/a of TBBPA would draw 6,260 t/a of bromine, 21% of the 30,000 t/a of `bromine-1` (*calculated*).

## Reactions

| Step | Equation | Per kg TBBPA formed, *calculated* |
| --- | --- | --- |
| Bromination | C₁₅H₁₆O₂ + 4 Br₂ → C₁₅H₁₂Br₄O₂ + 4 HBr | 0.420 kg bisphenol A, 1.175 kg Br₂, 0.595 kg HBr |
| Reoxidation | 2 HBr + H₂O₂ → Br₂ + 2 H₂O | – |
| **Net, route A** | **C₁₅H₁₆O₂ + 2 Br₂ + 2 H₂O₂ → C₁₅H₁₂Br₄O₂ + 4 H₂O** | **0.420 kg bisphenol A, 0.588 kg Br₂, 0.125 kg H₂O₂, 0.132 kg water** |
| Tribromophenol by-product, **ASSUMED** path | C₁₅H₁₆O₂ + 3 Br₂ + 3 H₂O₂ → 2 C₆H₃Br₃O + C₃H₆O + 5 H₂O | See [balance](#mass-balance) |
| Bromine removal in the wash | Na₂SO₃ + Br₂ + H₂O → Na₂SO₄ + 2 HBr | See [wash](#sulfite-wash-and-wastewater) |
| Peroxide removal in the wash | Na₂SO₃ + H₂O₂ → Na₂SO₄ + H₂O | See [wash](#sulfite-wash-and-wastewater) |

Molar masses in g/mol: bisphenol A 228.291, TBBPA 543.875, Br₂ 159.808, H₂O₂ 34.014, HBr 80.912, 2,4,6-tribromophenol 330.801, Na₂SO₃ 126.037, from the atomic masses in (11). The patent names tribromophenol but not how it forms. The path above, with acetone (C₃H₆O) as the fragment, is ours.

**Check of route C.** If all hydrogen bromide became methyl bromide, it would give 0.698 kg per kg TBBPA. The reported upper range of 0.4–0.5 kg is 57–72% of that, so the figure is plausible.

## Mass balance

### The cited example

Example 1 of US 5,068,463 (4, col. 4 l. 61 to col. 5 l. 50) ran ten batches in an enamelled vessel.

- **Feed per mole of bisphenol A:** 2.06 mol bromine and 2.1 mol peroxide. The peroxide is a 50 wt% solution, acidified with 3 wt% sulfuric acid.
- **Solvent:** 800 mL chlorobenzene per mole of bisphenol A, in the first batch only. The whole mother liquor went into the next batch. Solvent losses were not replaced, so the batches became smaller.
- **Totals:** adding the ten rows of the patent's table gives 3,293 g bisphenol A in and 7,583 g dry TBBPA out.
- **Left in the last mother liquor:** 124 g TBBPA and 100 g tribromophenol in 920 mL.

### Conversion and yield

These are different numbers, and the example measured only the yield. Theory is 3,293 g = 14.425 mol bisphenol A, or 7,845 g TBBPA.

| Quantity, *calculated* | Value | Basis |
| --- | ---: | --- |
| **Isolated yield** | **96.7%** | 7,583 g dry product / 7,845 g. The patent states 96.4%. We use the weights, and the difference is not explained |
| TBBPA in the last mother liquor | 1.6% | 124 g / 7,845 g, as the patent states. Not sold product |
| **Total yield of TBBPA formed** | **98.2%** | Sum of the two |
| Bisphenol A split to tribromophenol | 1.0% | 100 g holds 0.302 mol. Two form per bisphenol A in the assumed path |
| Bisphenol A not accounted for | 0.7% | Difference. Unconverted, partly brominated or lost as other by-products |
| **Conversion of bisphenol A** | **OPEN; at least 98.2%** | The patent gives no analysis for bisphenol A. The bound is the total TBBPA yield. It rises to 99.3% if all tribromophenol came by the assumed path |
| Selectivity to TBBPA | 98.2–98.9% | Total yield divided by a conversion of 100% or 99.3% |

- **The bound needs pure product.** At 98.9% purity, the low end of the tested commercial samples (3, p. 5), the isolated yield would be 95.6%.
- **Do not enter 96.7% as a conversion.** A model needs the conversion, the selectivity and the recovery in crystallisation as three separate inputs.

### Consolidated balance per kg dry TBBPA

The table covers the whole ten-batch campaign: reaction, solvent, sulfite wash, water washes and dryer. Each row is a campaign total divided by 7.583 kg (*calculated*).

| In | g | Basis |
| --- | ---: | --- |
| Bisphenol A | 434.3 | Weighed |
| Bromine | 626.2 | 2.06 mol per mol |
| Hydrogen peroxide, as H₂O₂ | 135.9 | 2.1 mol per mol |
| Water with the peroxide | 135.9 | 50 wt% solution |
| Sulfuric acid | 8.2 | 3 wt% on top of the peroxide solution, **ASSUMED** |
| Chlorobenzene, charged once in batch 1 | 291.4 | 1,997 mL at 1.106 kg/L |
| Sodium sulfite | 57.9 | 0.25 mol per mol TBBPA |
| Water in the sulfite solution | 459.7 | 1 kg water per L of solution, **ASSUMED** |
| Two water washes | 919.3 | 459.7 g each, **ASSUMED**. The patent gives no volume |
| **Total in** | **3,068.7** | |

| Out | g | Basis |
| --- | ---: | --- |
| **Dry product: TBBPA** | **1,000.0** | Weighed, counted as pure |
| **Last mother liquor:** chlorobenzene | 118.8 | 920 mL less the volume of the solids |
| TBBPA | 16.4 | Measured |
| Tribromophenol | 13.2 | Measured |
| **Dryer:** chlorobenzene from the cake | 81.1 | 7.5% in the moist cake, the middle of 5–10% |
| **Aqueous layer after reaction:** water | 272.3 | 135.9 fed and 136.5 formed |
| Hydrogen peroxide left over | 6.7 | Stoichiometry |
| Sulfuric acid | 8.2 | As fed |
| **Spent sulfite wash:** water | 457.5 | 2.2 g is used up by the bromine |
| Sodium sulfate | 17.2 | From 19.4 g leftover bromine |
| Sodium bromide | 25.0 | Same bromine |
| Sodium sulfite and bisulfite | 37.3 | 12.1 and 25.3 g, the sulfite not oxidised |
| **Spent water washes:** water | 919.3 | As fed |
| **Not located:** chlorobenzene | 91.5 | Water, vent or handling |
| Bisphenol A not accounted for | 3.1 | 0.7% of the feed, counted as bisphenol A |
| Acetone from splitting | 1.2 | Assumed path |
| **Total out** | **3,068.7** | |

Rows are rounded, so each side adds up to 0.1 g more than its total.

**What the closure proves.** The totals agree by construction, because water, salts and leftover reagents come from stoichiometry. They do not confirm the example. The measured values leave three open amounts:

| Not measured | g | Reading |
| --- | ---: | --- |
| Chlorobenzene | 91.5 | 31% of the first charge |
| Bromine | 19.4 | 3.1% of the charge. The table puts it in the sulfite wash. Some may leave by the vent or in other by-products |
| Bisphenol A | 3.1 | See above |

**The balance is for a campaign, not a steady state.** The mother liquor was not topped up, so the solvent charge of batch 1 is spread over all ten batches. The solvent consumed is the charge less the last mother liquor, 172.6 g per kg. A plant with a bleed needs a new solvent balance (**O-5**).

### Bromine: demand against charge

| Per kg dry TBBPA, *calculated* | kg Br₂ |
| --- | ---: |
| Without reoxidation, 4 mol per mol | 1.175 |
| **Stoichiometric demand with peroxide, 2 mol per mol** | **0.588** |
| **Charged in the example** | **0.626** |
| Charged above demand | 0.039 (6.6%) |

Of the bromine atoms charged, 93.8% are in the dry product, 1.5% in dissolved TBBPA, 1.5% in tribromophenol and 3.1% unaccounted for.

### Tribromophenol check

- TBBPA dry and dissolved takes 98.2% of the bisphenol A. The other 1.8% is 0.254 mol.
- Splitting that would free 0.508 mol of phenol rings. The 100 g of tribromophenol holds 0.302 mol, or 59% of them.

Splitting of bisphenol A can therefore explain all the tribromophenol. The remaining 41% is the 0.7% of bisphenol A not accounted for.

## Mother liquor, bleed and quality

| Batch | Colour of TBBPA, APHA (4, Table 1) | Target of below 50 (7, col. 12 l. 33–35) |
| --- | ---: | --- |
| 1–3 | 10 | Met |
| 4–6 | 30–40 | Met |
| 7–8 | 50 | At the limit |
| 9–10 | 60–70 | **Missed** |

The two patents measure colour in acetone at different strengths: 50 wt% (4) and 80 g in 100 mL (7). The comparison is therefore approximate.

**Bromide is the harder target.** Saponifiable bromide rises from 300 to 590 ppm. Even the first batch is far above the 60 ppm of hydrolysable bromide in (7). The example boils the product with sodium hydroxide for an hour, and we did not establish that the two tests are equivalent. Whether route A can meet 60 ppm is OPEN (**O-7**).

The patent recommends withdrawing 5–10% of the mother liquor each time and distilling it (4, col. 4 l. 23–34). The solvent returns, and tribromophenol leaves at the bottom.

**Does that bleed fit the balance?** (*calculated*)

- The example circulated 1.93 L of liquor per kg TBBPA. A 5–10% bleed is 0.10–0.19 L per kg.
- To remove the 13.2 g of tribromophenol made per kg, that bleed would settle at 68–136 g/L. The last batch reached 109 g/L.
- **A bleed at the low end is too small for quality**, because its level is higher than in batch 10, which already missed the colour target. This assumes that colour follows tribromophenol.
- At the last batch's 135 g/L, the bleed also carries 13–26 g of TBBPA per kg product. Whether it can be recovered from the still bottoms is OPEN.

## Chlorobenzene

- **Density used:** 1.106 kg/L at 20 °C. Measured values are 1,101, 1,095 and 1,090 kg/m³ at 25, 30 and 35 °C (10). We extended their straight-line fit by 5 °C (*calculated*, **ASSUMED** linear).
- **Loss in Example 1:** 1,997 mL was charged. The last mother liquor was 920 mL, including 224 g of dissolved solids. At a relative density of 2.12 for TBBPA (3, p. 7), **ASSUMED** for both solids and with additive volumes, they fill 106 mL. That leaves 814 mL of solvent.
- **Result:** 156 mL or 173 g lost per kg TBBPA (*calculated*). Without the correction for solids it would be 142 mL or 157 g.
- **Check from Example 2:** 100 mL was added to each of nine batches, 900 mL for 5,347 g of TBBPA. That is 168 mL or 186 g per kg (*calculated*).
- **Where it goes:** the centrifuge cake holds 5–10% chlorobenzene (4, col. 5 l. 14–16), or 53–111 g per kg dry product (*calculated*). The other 61–120 g left with water, vent or handling.
- **For the plant:** the dryer must recover solvent. Its recovery and the make-up rate are OPEN. The laboratory loss must not be used as a plant value.
- Chlorobenzene has no library process, so it would be a bought feed.

## Sulfite wash and wastewater

**Dose.** 250 mL of 1 mol/L sodium sulfite per mole TBBPA (4, col. 5 l. 8–12). That is 460 mL with 0.460 mol or 57.9 g Na₂SO₃ per kg (*calculated*), inside the patent's range of 25–100 g per kg.

**What is left to remove.** These are the same amounts as in the balance. One mole of either oxidant uses one mole of sulfite.

| Per kg dry TBBPA, *calculated* | Br₂, mol | H₂O₂, mol |
| --- | ---: | ---: |
| Charged | 3.919 | 3.995 |
| Used for TBBPA, 2 mol of each per mol | 3.737 | 3.737 |
| Used for tribromophenol, 1.5 mol of each per mol | 0.060 | 0.060 |
| **Left over** | **0.121 (19.4 g)** | **0.197 (6.7 g)** |

The recipe's nominal excess is a little different: 0.114 mol bromine and 0.190 mol peroxide. Leftovers are higher because some bisphenol A is not accounted for, and lower because tribromophenol takes more bromine per bisphenol A.

**Is the dose enough?** It depends on how much peroxide leaves with the first aqueous layer, which was not measured.

| Per kg dry TBBPA, *calculated* | Bromine only, used in the balance | Bromine and all peroxide, upper bound |
| --- | ---: | ---: |
| Sulfite oxidised, mol | 0.121 | 0.319 |
| Dose divided by demand | 3.8 | 1.44 |
| Sulfite left, mol | 0.338 | 0.141 |
| Hydrogen bromide formed, mol | 0.243 | 0.243 |
| Sodium sulfate, g | 17.2 | 45.3 |
| Sodium bromide, g | 25.0 | 25.0 |
| Sodium sulfite / bisulfite left, g | 12.1 / 25.3 | 0 / 4.1 |
| Sulfur dioxide set free, g | 0 | 6.5 |

- **The dose covers the oxidants in both cases**, by a factor of 1.44 at worst.
- **It may not cover the acid.** Each mole of bromine gives two moles of hydrogen bromide, which turn sulfite into bisulfite and then sulfur dioxide. In the upper-bound case the acid exceeds the sulfite left. A plant design must check pH and sulfur dioxide.
- **ASSUMED:** the bromine left over is all Br₂ and reaches the wash, no peroxide decomposes, no sulfuric acid is carried over, and the acid reacts completely in the order given.
- **Bromide loss:** 25.0 g sodium bromide per kg TBBPA. It is an upper value, because some bromine may leave elsewhere. Recovering it is an option, not part of the reference case.

| Aqueous streams per kg TBBPA, *calculated* | L |
| --- | ---: |
| Reaction water and peroxide water | 0.27 |
| Sulfite solution | 0.46 |
| Two water washes, **ASSUMED** 0.46 L each because the patent gives no volume | 0.92 |
| **Total without reuse** | **1.65** |
| Total if one wash makes up the next sulfite solution, as the patent suggests (4, col. 3 l. 53–57) | 1.19 |

The table counts 1 kg of water as 1 L. The water carries sulfate, bromide, sulfuric acid, dissolved chlorobenzene and bromophenols. Apart from the calculated salts above, their concentrations are OPEN.

## Process sequence

1. Suspend bisphenol A in chlorobenzene and acidified 50 wt% peroxide in an enamelled reactor.
2. Meter in bromine with brine cooling, at no more than 30 °C.
3. Heat to 80 °C until all TBBPA dissolves. Let the layers separate and draw off the water.
4. Wash the hot organic layer once with sodium sulfite and twice with water, at about 80 °C.
5. Cool slowly to 20 °C to crystallise.
6. Centrifuge. Dry the cake and recover its solvent.
7. Return the mother liquor. Send a bleed to the still.

Steps 1–6 follow Example 1 (4, col. 4 l. 65 to col. 5 l. 16), and the bleed follows (4, col. 4 l. 23–34). Solvent recovery in the dryer is our addition. TBBPA dissolves to 185 g/L at 20 °C and 805 g/L at 90 °C (4, col. 4 l. 11–13), which drives the crystallisation. US 3,929,907 supports the chemistry with another solvent: in benzene, repeated use of the mother liquor gave 93% average yield (12, Example 7).

**Hazards to study.** Bromine is toxic and corrosive. Peroxide and an organic solvent share one vessel, and the reaction gives off much heat. TBBPA forms dust. This brief gives no safe operating limits.

## Data gaps before a model

| ID | Gap |
| --- | --- |
| O-1 | A yield, ethyl bromide and solvent balance for route B, to test the choice of route |
| O-2 | Tonnage and present operation of any plant that uses route A |
| O-3 | Plant capacity and location |
| O-4 | Heat of reaction, and energy for heating, crystallisation, drying and the bleed still. No energy figure was found |
| O-5 | Chlorobenzene make-up with solvent recovery |
| O-6 | Bleed rate that holds the colour limit at steady state |
| O-7 | Product assay, water content and a buyer's limits. The example gives colour, bromide and yield only. Whether route A meets 60 ppm hydrolysable bromide |
| O-8 | Fate of the leftover bromine and peroxide, bromine or HBr in the vent, and sulfur dioxide from the wash |
| O-9 | Wash water volumes and wastewater composition |
| O-10 | Bisphenol A conversion and partly brominated products, by analysis of the reaction mass |
| O-11 | Safe operating window for peroxide, bromine and chlorobenzene |

## Next deliverable

A block flow diagram with a stream register for 1 kg dry TBBPA by route A. It should carry the balance above, a steady-state bleed instead of the ten-batch series, and explicit solvent, vent and wastewater streams. Settle O-1 and O-3 first. This brief does not authorise a process folder or a coverage entry.

## Source register

Read on 2026-12-29. Facts are restated or recalculated in our own form. No text, table or figure is reproduced.

| No. | Source | Read | Licence and use |
| --- | --- | --- | --- |
| 1 | [USGS, Mineral Commodity Summaries 2026, Bromine](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-bromine.pdf) | p. 1 | US government work, public domain |
| 2 | [US EPA, Draft Risk Evaluation for TBBPA, June 2026](https://www.epa.gov/system/files/documents/2026-06/01-tbbpa-draft-risk-evaluation-public-release-june-2026.pdf) | Production volume section only | US government work. A draft, not a final evaluation |
| 3 | European Chemicals Bureau, [EU Risk Assessment Report, tetrabromobisphenol-A, Part II – human health](https://echa.europa.eu/documents/10162/32b000fe-b4fe-4828-b3d3-93c24c1cdd51), EUR 22161 EN, vol. 63, 2006. Read from the [web archive copy](https://web.archive.org/web/2020id_/https://echa.europa.eu/documents/10162/32b000fe-b4fe-4828-b3d3-93c24c1cdd51) | Printed pp. 5–7 (identity, purity, density) and 17–19 (production, consumption) | © European Communities. Its legal notice allows reproduction if the source is acknowledged. The market estimates and the density are quoted there from other works, which we did not read |
| 4 | [US 5,068,463, Process for the preparation of tetrabromo-4,4'-alkylidenediphenols](https://patents.google.com/patent/US5068463A/en) | Full text; page images for the columns and tables cited | Published US patent, no copyright notice seen in the text. Facts and numbers restated, no text or drawing copied |
| 5 | [Arkansas air permit 0762-AOP-R31, Albemarle South Plant, 3 June 2022](https://adeq.state.ar.us/downloads/WebDatabases/PermitsOnline/Air/0762-AOP-R31.pdf) | Description of the NC-23 unit | Public record, licence not stated. Cited for the existence and type of the unit. No process number taken |
| 6 | [USGS Minerals Yearbook 2000, Bromine](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/bromine/130400.pdf) | Production section | US government work, public domain |
| 7 | [US 5,527,971, Process for the preparation of tetrabromobisphenol-A](https://patents.google.com/patent/US5527971A/en) | Columns 1–2, 12 and 18, parts of the examples | As source 4 |
| 8 | [US 5,059,726, Process for producing tetrabromobisphenol A](https://patents.google.com/patent/US5059726A/en) | Description | As source 4 |
| 9 | [US 6,365,786 B1, Preparation of high purity tetrabromobisphenol-A](https://patents.google.com/patent/US6365786B1/en) | Examples 1–8 | As source 4 |
| 10 | NIST, [ThermoML Archive](https://doi.org/10.18434/mds2-2422), [data file](https://trc.nist.gov/ThermoML/10.1021/je0201828.json) for J. N. Nayak, M. I. Aralaguppi and T. M. Aminabhavi, *J. Chem. Eng. Data* 48(3), 628–631 (2003), [doi:10.1021/je0201828](https://doi.org/10.1021/je0201828) | Pure chlorobenzene, mass density by pycnometer at 101.3 kPa. The file gives an expanded uncertainty of 1.2–1.3 kg/m³. The article was not read | [NIST open licence](https://www.nist.gov/open/license): reuse and derivatives allowed with acknowledgement. We fitted and extrapolated the values |
| 11 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | `chemicals.elements.periodic_table`, atomic masses only. No property correlation is used | MIT licence |
| 12 | [US 3,929,907, Halogenation of phenolic compounds](https://patents.google.com/patent/US3929907A/en) | Example 7 | As source 4 |
| Index | [Bromine Compounds, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a04_405.pub2) | Known only through issue #875. No number taken | Licensed encyclopedia. Pointer only |

**Set aside.** An earlier version of this brief took product limits from a distributor's web page, market figures from an OSPAR report and a density from a correlation in `chemicals`. The first two have no open licence, and the correlation's underlying source was not established. All their values were removed.

Patent examples report what the applicant claims. Patent status was not checked.
