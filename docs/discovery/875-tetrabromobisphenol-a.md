# Tetrabromobisphenol A: brominated flame retardant from bisphenol A

**Unreviewed discovery brief for [#875](https://github.com/ChemE-as-Code/process-library/issues/875) (bromine compounds) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

Numbers in parentheses point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic. TBBPA is tetrabromobisphenol A, C₁₅H₁₂Br₄O₂, CAS 79-94-7.

**Recommended first model:** TBBPA powder from bisphenol A and bromine in chlorobenzene. Hydrogen peroxide turns the hydrogen bromide back into bromine inside the reactor. The product crystallises from the solvent, and the mother liquor is recycled.

Five findings matter most:

1. **Peroxide halves the bromine demand.** The reaction needs 0.588 kg Br₂ per kg TBBPA instead of 1.175 kg (*calculated*). The cited example charges 0.626 kg.
2. **No hydrogen bromide co-product leaves.** Without peroxide it would be 0.595 kg per kg TBBPA (*calculated*).
3. **The cited example closes to 2.4% of the input mass** over ten batches with full mother-liquor recycle (*calculated*).
4. **Full recycle does not hold the quality.** The colour passes a supplier's limit in batches 9 and 10, so the plant needs a mother-liquor bleed.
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
| Purity | At least 58 wt% bromine and at most 0.1 wt% water | A supplier's limits (3) |
| Colour and melting point | At most 50 APHA, at least 180 °C | Same supplier (3) |
| Meaning of the bromine limit | Pure TBBPA holds 58.77 wt% Br, so 58 wt% equals 98.7 wt% TBBPA if nothing else carries bromine | *Calculated* |

The example gives no assay. The balance below counts its dry product as pure TBBPA. At 98.7 wt% the TBBPA yield would be 1.3% lower in relative terms.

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

**Market size.** World output was put at 120,000–150,000 t/a in a 2011 review of older estimates (10). US manufacture and import together were 10–50 million lb in 2023 (2, PDF p. 17), or 4,500–22,700 t (*calculated*).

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
| Bromine removal in the wash | Na₂SO₃ + Br₂ + H₂O → Na₂SO₄ + 2 HBr | See [wash](#sulfite-wash-and-wastewater) |

Molar masses in g/mol: bisphenol A 228.291, TBBPA 543.875, Br₂ 159.808, H₂O₂ 34.014, HBr 80.912, 2,4,6-tribromophenol 330.801.

**Check of route C.** If all hydrogen bromide became methyl bromide, it would give 0.698 kg per kg TBBPA. The reported upper range of 0.4–0.5 kg is 57–72% of that, so the figure is plausible.

## Mass balance

### The cited example

Example 1 of US 5,068,463 (4, col. 4 l. 61 to col. 5 l. 50) ran ten batches in an enamelled vessel.

- **Feed per mole of bisphenol A:** 2.06 mol bromine and 2.1 mol peroxide. The peroxide is a 50 wt% solution, acidified with 3 wt% sulfuric acid.
- **Solvent:** 800 mL chlorobenzene per mole of bisphenol A, in the first batch only. The whole mother liquor went into the next batch. Solvent losses were not replaced, so the batches became smaller.
- **Totals:** adding the ten rows of the patent's table gives 3,293 g bisphenol A in and 7,583 g dry TBBPA out.
- **Left in the last mother liquor:** 124 g TBBPA and 100 g tribromophenol in 920 mL.

**Yield**

- 3,293 g is 14.425 mol, which could give 7,845 g TBBPA.
- 7,583 / 7,845 = **96.7%** in dry product. The patent states 96.4%. We use the weights, because the balance is built on them. The difference is not explained.
- 124 / 7,845 = 1.6% in the mother liquor, as the patent states.

### Balance per kg dry TBBPA

All rows are the ten-batch totals divided by 7.583 kg (*calculated*). The table covers the reaction. Chlorobenzene and wash streams follow below.

| In | g | Out | g |
| --- | ---: | --- | ---: |
| Bisphenol A | 434.3 | **TBBPA, dry product** | **1,000.0** |
| Bromine | 626.2 | TBBPA in the last mother liquor | 16.4 |
| Hydrogen peroxide, as H₂O₂ | 135.9 | Tribromophenol in the last mother liquor | 13.2 |
| Water with the peroxide | 135.9 | Water formed by the net reaction | 134.7 |
| Sulfuric acid | 8.2 | Water from the peroxide | 135.9 |
| | | Sulfuric acid | 8.2 |
| | | **Not measured, by difference** | **32.2** |
| **Total** | **1,340.4** | **Total** | **1,340.4** |

**ASSUMED:** the 3 wt% acid comes on top of a solution that is half peroxide and half water. The total does not add up exactly from the rounded rows.

**The residual is 32.2 g, or 2.4% of the input.** It splits as follows:

| Part of the residual | g | Reading |
| --- | ---: | --- |
| Bromine | 19.4 | 3.1% of the bromine charged. The recipe's own excess is 0.06 / 2.06 = 2.9%, so most of this is unreacted excess |
| Hydrogen peroxide | 8.7 | The excess peroxide. It leaves with the water or decomposes |
| Bisphenol A fragments | 4.0 | Other by-products, not identified |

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

Splitting of bisphenol A can therefore explain all the tribromophenol, and the balance is consistent.

## Mother liquor, bleed and quality

| Batch | Colour of TBBPA, APHA (4, Table 1) | Supplier limit of 50 (3) |
| --- | ---: | --- |
| 1–3 | 10 | Met |
| 4–6 | 30–40 | Met |
| 7–8 | 50 | Just met |
| 9–10 | 60–70 | **Missed** |

Saponifiable bromide also rises, from 300 to 590 ppm. The patent recommends withdrawing 5–10% of the mother liquor each time and distilling it (4, col. 4 l. 23–34). The solvent returns, and tribromophenol leaves at the bottom.

**Does that bleed fit the balance?** (*calculated*)

- The example circulated 1.93 L of liquor per kg TBBPA. A 5–10% bleed is 0.10–0.19 L per kg.
- To remove the 13.2 g of tribromophenol made per kg, that bleed would settle at 68–136 g/L. The last batch reached 109 g/L.
- **A bleed at the low end is too small for quality**, because its level is higher than in batch 10, which already missed the colour limit. This assumes that colour follows tribromophenol.
- At the last batch's 135 g/L, the bleed also carries 13–26 g of TBBPA per kg product. Whether it can be recovered from the still bottoms is OPEN.

## Chlorobenzene

- **Loss in Example 1:** at least 142 mL per kg TBBPA, from 1,997 mL charged and 920 mL left (*calculated*). That is 157 g at 1.105 kg/L (11). The true loss is a little higher, because the final volume includes dissolved solids.
- **Check from Example 2:** 100 mL was added to each of nine batches, 900 mL for 5,347 g of TBBPA. That is 168 mL per kg (*calculated*).
- **Where it goes:** the centrifuge cake holds 5–10% chlorobenzene (4, col. 5 l. 14–16), or 53–111 g per kg dry product (*calculated*). The other 46–104 g left with water, vent or handling.
- **For the plant:** the dryer must recover solvent. Its recovery and the make-up rate are OPEN. The laboratory loss must not be used as a plant value.
- Chlorobenzene has no library process, so it would be a bought feed.

## Sulfite wash and wastewater

- **Dose:** 250 mL of 1 mol/L sodium sulfite per mole TBBPA (4, col. 5 l. 8–12). That is 460 mL with 57.9 g Na₂SO₃ per kg (*calculated*), inside the patent's range of 25–100 g per kg.
- **Is it enough?** It holds 0.46 mol sulfite. The excess bromine is 0.11 mol and the excess peroxide 0.19 mol (*calculated*). It covers both 1.5 times.
- **Bromide loss:** if the 19.4 g of missing bromine all ended as sodium bromide, it would be 25.0 g per kg TBBPA (*calculated*). Recovering it is an option, not part of the reference case.

| Aqueous streams per kg TBBPA, *calculated* | L |
| --- | ---: |
| Reaction water and peroxide water | 0.27 |
| Sulfite solution | 0.46 |
| Two water washes, **ASSUMED** 0.46 L each because the patent gives no volume | 0.92 |
| **Total without reuse** | **1.65** |
| Total if one wash makes up the next sulfite solution, as the patent suggests (4, col. 3 l. 53–57) | 1.19 |

The table counts 1 kg of water as 1 L. The water carries sulfate, bromide, sulfuric acid, dissolved chlorobenzene and bromophenols. Their concentrations are OPEN.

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
| O-7 | Product assay. The example gives colour, bromide and yield only |
| O-8 | Fate of the unaccounted bromine, and bromine or HBr in the vent |
| O-9 | Wash water volumes and wastewater composition |
| O-10 | Safe operating window for peroxide, bromine and chlorobenzene |

## Next deliverable

A block flow diagram with a stream register for 1 kg dry TBBPA by route A. It should carry the balance above, a steady-state bleed instead of the ten-batch series, and explicit solvent, vent and wastewater streams. Settle O-1 and O-3 first. This brief does not authorise a process folder or a coverage entry.

## Source register

Read on 2026-12-29. Facts are restated or recalculated in our own form. No text, table or figure is reproduced.

| No. | Source | Read | Licence and use |
| --- | --- | --- | --- |
| 1 | [USGS, Mineral Commodity Summaries 2026, Bromine](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-bromine.pdf) | p. 1 | US government work, public domain |
| 2 | [US EPA, Draft Risk Evaluation for TBBPA, June 2026](https://www.epa.gov/system/files/documents/2026-06/01-tbbpa-draft-risk-evaluation-public-release-june-2026.pdf) | Production volume section only | US government work. A draft, not a final evaluation |
| 3 | [ChemPoint, BroShield 59-B product page](https://www.chempoint.com/en-mx/products/st-louis-group/flame-retardants/broshield-brominated-flame-retardants/broshield-59-b) | Specification list | Copyrighted page. Single facts cited |
| 4 | [US 5,068,463, Process for the preparation of tetrabromo-4,4'-alkylidenediphenols](https://patents.google.com/patent/US5068463A/en) | Full text; page images for the columns and tables cited | Published patent. Facts cited |
| 5 | [Arkansas air permit 0762-AOP-R31, Albemarle South Plant, 3 June 2022](https://adeq.state.ar.us/downloads/WebDatabases/PermitsOnline/Air/0762-AOP-R31.pdf) | Description of the NC-23 unit | Public record, licence not stated. Facts cited |
| 6 | [USGS Minerals Yearbook 2000, Bromine](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/bromine/130400.pdf) | Production section | US government work, public domain |
| 7 | [US 5,527,971, Process for the preparation of tetrabromobisphenol-A](https://patents.google.com/patent/US5527971A/en) | Columns 1–2, parts of the examples | As source 4 |
| 8 | [US 5,059,726, Process for producing tetrabromobisphenol A](https://patents.google.com/patent/US5059726A/en) | Description | As source 4 |
| 9 | [US 6,365,786 B1, Preparation of high purity tetrabromobisphenol-A](https://patents.google.com/patent/US6365786B1/en) | Examples 1–8 | As source 4 |
| 10 | [OSPAR, Background Document on Tetrabromobisphenol-A, 2011 update](https://www.ospar.org/documents?v=7270) | Summary and production section | Copyrighted report. Single facts cited |
| 11 | `chemicals` Python package (C. Bell et al.) | Liquid density of chlorobenzene at 20 °C, from its density correlation | Open-source package. Single value |
| 12 | [US 3,929,907, Halogenation of phenolic compounds](https://patents.google.com/patent/US3929907A/en) | Example 7 | As source 4 |
| Index | [Bromine Compounds, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a04_405.pub2) | Known only through issue #875. No number taken | Licensed encyclopedia. Pointer only |

Patent examples report what the applicant claims. Patent status was not checked.
