# Aminophenols: 3-aminophenol from resorcinol and ammonia

**Reference case proposed for [#847](https://github.com/ChemE-as-Code/process-library/issues/847)**: 1 t of
distilled and recrystallised 3-aminophenol (m-aminophenol, MAP), made from resorcinol and aqueous
ammonia over a dissolved molybdate catalyst, with the catalyst liquor recycled. The parent trackers are
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) (process development) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) (future-process catalogue).

This is an unreviewed brief. **No process ID is selected or reserved**, nothing is added to
`coverage.yaml`, `lci/` or the schemas, and **calculation maturity and review are not assessed**.
Numbers in parentheses such as (1) point to the [source register](#source-register). Every value
without a source is **ASSUMED**, *calculated* here, or **OPEN**.

**Main results:**

- **The library already covers the 4-isomer** (`4-aminophenol-1`, #506). This brief therefore takes an
  isomer that is not covered. Of the two candidates it takes **3-aminophenol**, because the
  one route that reduction cannot reach (#847's own scope note) is the only one with an open source
  that gives a *closable* balance with its recycles: US 4,675,444 (1).
- **Per tonne of product: 1,171 kg of resorcinol** (86 mol% overall yield with the liquors recycled) and
  about **230 kg of fresh ammonia**, of which 189 kg reacts. The nitrogen in the product alone needs
  156 kg; no upper bound is supported.
- **One balance covers the whole process**: 2,630.8 kg/t in and out, closed by construction with
  stated assumptions. The patent's own example leaves 14.9% of its input unreported.
- **The single pass is much worse than the recycle**: the same patent's first example isolates only
  **63.1 mol%** of the charged resorcinol, and most of the gap to 86 mol% is product and feed left in
  the liquors, which the recycle returns.
- **It is a wet process.** With the liquors recycled it still takes about **1.2 t of fresh water per tonne
  of product**, and the mother liquors and wash streams are listed separately below.
- **The route is demonstrated at plant scale**, but by one company: a producer's own account places a
  resorcinol-amination plant in commercial production from January 1989, expanded in 1990 (4).
  The competing nitrobenzene route is also in production today at 2,500 t/a at one named site (5).
- **The feed is a gap.** The library has no resorcinol entry (#1230 is open), so this process would
  start from a bought feed.

## Why this product and this isomer

"Aminophenols" is a family, not a product. `4-aminophenol-1` already models the 4-isomer by
nitrobenzene hydrogenation in acid, and `paracetamol-1` consumes it. The gap is therefore the 2- and
3-isomers.

| Isomer | Covered? | What an entry would add | Decision |
| --- | --- | --- | --- |
| 4-Aminophenol | Yes, `4-aminophenol-1` (#506) | Nothing | Out |
| 2-Aminophenol | No | Hydrogenation of 2-nitrophenol; the hydrogenation section itself largely repeats `4-aminophenol-1` and the open leads are CN patents | Out, see below |
| **3-Aminophenol** | No | A **non-reductive** route (amination of a dihydric phenol), a dissolved catalyst with a liquor recycle, and a distillation plus recrystallisation work-up | **Reference** |

**Why not the 2-isomer.** The route is catalytic hydrogenation of 2-nitrophenol. The sources found for
it are Chinese patents (6), whose reuse terms are not established, so no number from them is used here;
qualitatively, (6) states that batch autoclave hydrogenation over Raney nickel is the conventional
industrial practice and proposes a continuous fixed bed over Pd/Al₂O₃ instead. Without an openly
licensed example, a 2-aminophenol brief would have an unsourced balance, and its reactor and work-up
would largely repeat `4-aminophenol-1`. It is left as an open lead.

**Why 3-aminophenol is not just another reduction.** The issue's own scope note records that reduction
of 3-nitrophenol is not practical, so this isomer is made either by sulfonation–reduction–alkali fusion
from nitrobenzene, or by amination of resorcinol. Neither is in the library, and the second brings a
unit operation the library does not yet have for this family: a homogeneous, recovered catalyst in an
aqueous reaction liquor that is crystallised and returned.

### Evidence that the grade is sold

| Evidence | What it shows | Source |
| --- | --- | --- |
| Producer's investor presentation, Q4 FY2024 | Meta amino phenol is listed as a product with a capacity of 2,500 t/a, alongside a derivative (DEMAP, 500 t/a) and nitrobenzene (12,000 t/a); the company states it is backward integrated from benzene through nitrobenzene to MAP | (5), pp. 20, 22, 25 |
| The same presentation | Product purity is stated as 99.95%, against up to 98% attributed there to competitors; the product form is white flakes obtained by distilling crude MAP directly | (5), p. 25. These are the seller's claims about its own and others' material |
| Credit-rating report, December 2025 | The same company's nitrobenzene is described as captively consumed to make meta aminophenol, the base chemical for about 12 downstream products | (7), p. 4 |
| Producer's technical account, 1992 | MAP is described as an intermediate for pharmaceuticals, agrochemicals and dyes, with a stated purity of at least 99.5% and a reaction selectivity of 95 mol% for the resorcinol route | (4), pp. 367, 371 |
| The same account | Demand is put at about 1,200 t/a *formerly*, mostly pharmaceutical (including an antituberculosis drug), and is said to have fallen sharply since, with agrochemical and dye use — thermal-paper dyes in particular — growing instead | (4), p. 367. The only demand figure found, and it is historical |

**What this does not show.** No open sales specification (colour, residual resorcinol, residual
m-phenylenediamine, melting range) was found, and no price. Purity is the only quality figure.

## Routes and demonstrated scale

| Route | Feed | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Resorcinol + aqueous ammonia, molybdate catalyst in water** | Resorcinol, ammonia | The developer states that the process was established in 1984, completed in November 1987, that the production plant was finished in 1988, that commercial production began in January 1989 and that capacity was increased in 1990 (4, p. 371). No tonnage is given there | **Reference** (1 for the balance, 4 for the scale) |
| Resorcinol + anhydrous ammonia, zeolite or acid clay in an organic solvent | Resorcinol, ammonia, phenol or xylene | Patent flow diagram and five consecutive runs with the recovered catalyst (2); no plant named | Variant, data below |
| Resorcinol + aqueous ammonia, no catalyst | Resorcinol, ammonia | Described in (3) as run under elevated pressure in the presence of water; no plant named | Not used for numbers; (3) has no open licence |
| Nitrobenzene → sulfonation → reduction → alkali fusion (and the variant that fuses before reducing) | Nitrobenzene, sulfuric acid and SO₂, iron or hydrogen, caustic soda | In production: 2,500 t/a at one named site, from its own nitrobenzene (5, 7). (4, p. 368) describes it as the classical route and names its drawbacks: large acid and base consumption, salt-laden effluent and corrosion | **Not selected**; see below |
| Hydrolysis of m-phenylenediamine | m-Phenylenediamine | Named in (3) as a known route. (8) is the reverse step (diamine → resorcinol) and shows the same chemistry run the other way with an ammonium bisulfate melt regenerated thermally | Out of scope |
| Dehydrogenation of 3-amino-2-cyclohexen-1-one | Cyclohexane-1,3-dione route | (9) describes it as aimed at a commercial process; no plant named | Out of scope |

**Why the amination route is the reference, although the nitrobenzene route has the only sourced
tonnage.** The nitrobenzene route is three reaction stages, two of them (sulfonation with SO₂ and
caustic fusion) with no open example that would close a balance; its salt by-products would dominate
the inventory and are not quantified anywhere we may use. The amination route is one reaction step
whose by-product is water, and (1) gives a complete worked example including every liquor. The
trade-off is explicit: **the selected route has the better data, the rejected route has the better
deployment evidence.** A Tier 1 entry should record this.

**Conflicting capacity claims were set aside.** Chinese-language trade pages give design capacities for
several producers that disagree with each other by a factor of five, and a market page gives a national
output figure. None has an established licence and none is used here (see the register).

## Boundary

**Inside:** resorcinol and ammonia receipt and charging; the pressure amination reactor with its
catalyst liquor; ammonia flash and recovery; crystallisation of the crude product from the catalyst
liquor; centrifugation and washing; vacuum distillation of the washed cake; recrystallisation from
water with a reductant; second centrifugation, washing and vacuum drying; secondary crystallisation of
the recrystallisation mother liquor; the liquor recycles and the purge.

**Outside:** manufacture of resorcinol, ammonia and the molybdate catalyst; treatment of the purged
liquors and of the distillation residue; catalyst reclamation from the burnt residue; packing and
transport; all derivatives (N,N-dialkyl MAP, fluoran dyes, oxydianilines).

```text
resorcinol ──┐
ammonia ─────┼─> amination ─> NH3 flash ─> crystallisation ─> centrifuge ─> distillation ─┐
catalyst ────┘   200 °C      140 °C         65 → 30 °C        + wash       160 °C, 7 mmHg │
      ^              │           │                │                               │        │
      │              │           └─> NH3 gas      └─> reaction mother liquor      │        │
      │              │               (recycle)        with the catalyst ──────────┘        │
      └──────────────┴───────────────────────────────── recycle ───────────────────────────┘
                                                                                           v
   water + reductant ─> recrystallisation ─> centrifuge + wash ─> vacuum dryer ─> 3-aminophenol
                             80→40 °C              │                  ~100 °C
                                                   └─> recrystallisation mother liquor ─> secondary
                                                        crystals to the still; waste liquor out
```

## Reported operation

All values are from US 4,675,444 (1). The example is at laboratory scale ("parts by weight"); the
patent states the process is for industrial production but gives no plant size.

| Item | Value | Location in (1) |
| --- | --- | --- |
| Charge, Example 1 | 110 parts resorcinol, 194 parts 27.5% aqueous ammonia, 35 parts ammonium paramolybdate (NH₄)₆Mo₇O₂₄·4H₂O, under nitrogen | col. 9, l. 39–43 |
| Reaction | 200 °C, 6 h, stirred; pressure falls from 33 to 22 kg/cm²(g) | col. 9, l. 43–45 |
| Declared ranges | 170–350 °C (preferably 180–300 °C); 5–150 kg/cm²(g) (preferably 10–50); ammonia at least 1 mol, preferably 1–5 mol per mol of dihydric phenol; catalyst 0.01–2 mol (preferably 0.05–1) per mol; water 10–1,000 parts per 100 parts of phenol | col. 3, l. 2, l. 47–50, l. 59–67; col. 12, l. 10–14 |
| Ammonia removal | Mixture cooled to 140 °C and flashed; 93.7 parts removed, split in a stripper at 95 °C into 32.2 parts of ammonia gas and 61.4 parts of an aqueous "recovered solution" | col. 9, l. 46–57 |
| Crystallisation | Transferred with 66 parts of water, held at 65 °C, cooled to 30 °C over 4 h | col. 9, l. 58–64 |
| Separation | Centrifuged on a 100-mesh basket; 192.3 parts of reaction mother liquor containing the catalyst | col. 9, l. 65 to col. 10, l. 1 |
| Wash | Cake washed under centrifugation with all 61.4 parts of the recovered solution: 91.3 parts of washed wet cake, 54.2 parts of washing mother liquor | col. 10, l. 1–6 |
| Distillation | 160 °C at 7 mmHg: 78.9 parts of crude MAP distillate, 2.4 parts of residue, 8.0 parts of (aqueous) distillate. Declared range 0.1–600 mmHg and 120–250 °C; the distillate is at least 90 wt% aminophenol | col. 10, l. 7–11; col. 7, l. 17 and l. 23–24 |
| Recrystallisation | 94.7 parts of water containing 0.4% sodium dithionite, 80–85 °C, cooled to 40 °C over 4 h; 98.5 parts of recrystallisation mother liquor | col. 10, l. 12–20 |
| Wash and dry | Crystals washed with 36.8 parts of water and dried: **68.9 parts at 99.8% purity** | col. 10, l. 21–23 |
| Reaction result, Example 1 | Resorcinol conversion 93.8 mol%, selectivity to MAP 90.5 mol% | col. 10, l. 24–26 |
| Example 2 (recycled) | 80.9 parts fresh resorcinol and 0.75 part fresh catalyst added to 150.7 parts of Example 1's reaction mother liquor, with Example 1's recovered ammonia and 15.9 parts of fresh ammonia; secondary crystals and the recrystallisation liquors reused. Result: 69 parts at 99.8%, conversion 99.1 mol%, selectivity 91.2 mol%, **total yield 86 mol% on charged resorcinol** | col. 10, l. 28–51 |
| Residue and catalyst | The distillation residue holds catalyst with the high boilers; it is burnt and the metal recovered as the oxide, reusable directly | col. 7, l. 23–32 |
| By-products named | Phenylenediamine and a trace of a colouring high-boiling material | col. 4, l. 2–4 |

**Limits of this example.** It is a batch autoclave at laboratory scale. Residence-time distribution,
agitation, heat-up and cool-down times, catalyst make-up per pass, catalyst loss, purge rate and all
duties are absent. The patent also does not state how much ammonia remains dissolved in the reaction
mother liquor, which is why the nitrogen balance of Example 1 below does not close on its data.

**Second source for the same reaction, different medium.** US 5,130,489 (2) runs resorcinol with
*anhydrous* ammonia in an organic solvent over an aluminosilicate: its preferred embodiment reacts at
220 ± 5 °C and 180–220 psig for 5 h, filters the catalyst hot, strips the solvent, flash-distils and
recrystallises from n-butanol to 97–98% pure MAP (2, col. 4, l. 11–49). Over five runs with the
recovered catalyst it reports **91% resorcinol conversion per pass and an ultimate yield of 88.6%**
(2, col. 5, l. 11–13). That is a comparable ultimate yield at a **higher** temperature (220 °C against 200 °C), with a
solvent loop and a solid catalyst filtration on top. It is kept as a variant because the aqueous route
needs no organic solvent.

## Proposed basis

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of dried 3-aminophenol, 99.8 wt% | (1), col. 10, l. 23 |
| Product balance (0.2 wt%) | Water | **ASSUMED**; the patent does not say |
| Capacity | 2,500 t/a | **ASSUMED** for the model, matched to the one capacity with a named site (5, p. 22). That site uses the *other* route, so this is a size, not a route reference |
| Operating hours | 8,000 h/a | **ASSUMED**. No source found. Every per-hour figure derived later must state its sensitivity between 8,000 and 8,760 h |
| Operation | Batch or semi-continuous train | **ASSUMED**. (1) states the amination may be run batchwise, semi-continuously or continuously (col. 3, l. 68) and its flow sheet is drawn continuous (col. 8, l. 41 to col. 9, l. 25) |
| Resorcinol feed | Solid, purity not specified | **OPEN**; no open specification found. The library has no resorcinol entry (#1230) |
| Ammonia feed | Anhydrous make-up to the recycled liquor | (1), Example 2, col. 10, l. 28–33, adds fresh ammonia as gas; only the first charge (Example 1) used 27.5 wt% aqueous. `ammonia-1` sells anhydrous |
| Catalyst | Ammonium paramolybdate, 35 parts per 110 parts of resorcinol in the first charge; 0.75 part fresh per 80.9 parts of resorcinol in the recycle pass | (1), col. 9, l. 41–42; col. 10, l. 29–30 |
| Reductant in the recrystallisation | Sodium dithionite, 0.4 wt% of the recrystallisation water | (1), col. 10, l. 13–14 |
| Reaction | 200 °C, 6 h, autogenous (33 → 22 kg/cm²(g)) | (1), col. 9, l. 43–45 |
| Overall yield | 86 mol% on charged resorcinol | (1), col. 10, l. 50–51; recycled operation |
| Single-pass isolated yield | 63.1 mol% | *calculated* below from (1), Example 1 |
| Site | Generic, next to a resorcinol supply | **ASSUMED** |
| Utilities and duties | — | **OPEN** |
| Catalyst loss, purge rates | See the closed balance | **ASSUMED** there; no measured value |

**On the yield figures.** The patent's 86 mol% is a molar yield on charged resorcinol for the recycled
operation. It is not stated whether it is corrected for the product assay; the isolated yield computed
below *is* assay-corrected, and for this product the difference is negligible (99.8% assay): 63.1%
assay-corrected against 63.2% gross.

## Material balance

### Reactions

| No. | Reaction | Note |
| --- | --- | --- |
| R1 | C₆H₆O₂ + NH₃ → C₆H₇NO + H₂O | Resorcinol to 3-aminophenol. The by-product is water (4, p. 368) |
| R2 | C₆H₇NO + NH₃ → C₆H₈N₂ + H₂O | Further amination of the product to m-phenylenediamine (4, p. 369, Scheme 5) |
| R3 | C₆H₆O₂ + C₆H₇NO → C₁₂H₁₁NO₂ + H₂O | Condensation to the dimer 3,3'-dihydroxydiphenylamine; (4, p. 369) also names trimers and higher material as tar |

Molar masses from the `chemicals` package (10): resorcinol 110.111, 3-aminophenol 109.126, ammonia
17.031, water 18.015, m-phenylenediamine 108.141 g/mol; the dimer is 110.111 + 109.126 − 18.015 =
201.222 g/mol.

### Single pass, Example 1, step by step (parts by weight)

Every mass below is from (1); only the subtractions are ours.

| Step | Arithmetic | Result |
| --- | --- | ---: |
| Reactor contents | 110 + 194 + 35 | 339.0 |
| After the flash | 339.0 − 93.7 | 245.3 |
| To the crystalliser | 245.3 + 66 | 311.3 |
| Wet crude cake | 311.3 − 192.3 (mother liquor) | 119.0 |
| Wash step, in | 119.0 + 61.4 (recovered solution) | 180.4 |
| Wash step, out | 91.3 (washed cake) + 54.2 (washing mother liquor) | 145.5 |
| **Wash step, open residual** | 180.4 − 145.5 | **34.9** |
| Distillation | 91.3 in; 78.9 + 2.4 + 8.0 out | **open residual 2.0** |
| Recrystallisation, wet crystals | 78.9 + 94.7 − 98.5 | 75.1 |
| Final wash and drying | 75.1 + 36.8 − 68.9 | **43.0 not reported** |

**The patent's own example does not close at three points** (34.9, 2.0 and 43.0 parts). It reports no
wash-step loss, no second wash liquor and no dryer vapour, and those are the three places the missing
mass must go. We do not claim an error in the source: these streams are simply not stated. They are
carried as **OPEN** and no value is fitted to make them disappear.

**Over the whole example:** in, 110 + 194 + 35 + 66 + 94.7 + 36.8 = 536.5 parts; out, 32.2 (ammonia gas) +
192.3 + 54.2 + 98.5 (the three mother liquors) + 2.4 + 8.0 + 68.9 = 456.5 parts. **Residual 80.0 parts,
14.9% of the input**: the three gaps above plus 0.1 of rounding in the flash split.

**Reaction result, same example.**

| Quantity | Arithmetic | Result |
| --- | --- | ---: |
| Resorcinol charged | 110 / 110.111 | 0.9990 kmol-equivalents |
| Converted | 0.9990 × 0.938 | 0.9372 |
| MAP formed | 0.9372 × 0.905 | 0.8481 (92.5 parts) |
| MAP isolated | 68.9 × 0.998 / 109.126 | 0.6301 |
| **Isolated yield on charged resorcinol** | 0.6301 / 0.9990 | **63.1 mol%** |
| **Recovery of the MAP formed** | 0.6301 / 0.8481 | **74.3%** |
| Resorcinol to by-products | 0.9372 − 0.8481 | 0.0891 |

Of the MAP formed, a quarter is therefore left in the liquors, along with the 6.2% of the resorcinol that
did not react. Returning them is what the recycle of Example 2 buys. Example 2 also reports a higher
conversion on its fresh resorcinol (99.1 mol%) at nearly the same selectivity (91.2 mol%).

**Nitrogen does not close on the published data.** The 53.35 parts of ammonia charged (194 × 0.275) are
3.133 kmol-equivalents. The gas recovered, 32.2 parts, is at most 1.891 if taken as pure ammonia, so at
least 1.242 was retained or reacted; the MAP formed alone accounts for 0.848, leaving at least 0.394 for the
by-products *and* for all the ammonia dissolved in the reaction mother liquor and in the recovered
solution, neither of which (1) assays. Only 0.089 kmol of resorcinol went to by-products, so the N in
them cannot exceed about 0.18. The balance is consistent but **under-determined**; the ammonia
dissolved in the liquor is **OPEN** and a plant model needs it.

### Closed process balance, recycled operation

**One basis for every line: 1,000 kg of dried product (998 kg of MAP, 2 kg of water), recycled operation at
steady state.** The boundary is the one drawn above. This is a *calculated* design balance; (1) reports
no steady state. Its reported values and our assumptions are kept apart:

| No. | Input to the balance | Value | Status |
| --- | --- | --- | --- |
| A1 | Overall yield | 86 mol% on fresh resorcinol | (1), col. 10, l. 50–51 |
| A2 | Conversion and selectivity | 99.1 and 91.2 mol% on fresh resorcinol | (1), Example 2, col. 10, l. 28–51. Applying them to a steady state is **ASSUMED** |
| A3 | Fresh ammonia | 15.9 parts per 80.9 parts of fresh resorcinol | (1), Example 2. That this one pass is the steady make-up is **ASSUMED** |
| A4 | Fresh catalyst | 0.75 part per 80.9 parts of fresh resorcinol | (1), Example 2. That it equals the loss, and that the loss leaves whole in the still residue, is **ASSUMED** |
| A5 | Work-up flows: recovered solution 61.4, washing mother liquor 54.2, crude distillate 78.9, residue 2.4, aqueous distillate 8.0, recrystallisation solvent 94.7, its mother liquor 98.5, crystal wash 36.8, ammonia gas 32.2, reaction mother liquor 192.3 | Example 1 parts × 1,000 / 68.9 = 14.514 kg per part | (1), Example 1. (1) does not restate them for Example 2 but says its work-up was the same and gave 69 parts; carrying them over is **ASSUMED** |
| A6 | Still residue | Catalyst of A4 plus the dimer of R3 as the only heavy product; no MAP | **ASSUMED** |
| A7 | Remaining by-product | m-Phenylenediamine (R2); it and the unconverted resorcinol distil over and leave in the final waste liquor | **ASSUMED** |
| A8 | MAP formed but not sold | All in the final waste liquor | **ASSUMED** |
| A9 | Secondary crystallisation | Pure MAP crystals; the waste liquor holds the same MAP-to-water ratio as the first recrystallisation mother liquor, so the rest of the water is evaporated | **ASSUMED** |
| A10 | Reaction and washing mother liquors | Returned whole to the reactor and the crystalliser. Water formed in the reactor beyond what the washed cake carries out is bled from the flash condensate | **ASSUMED**. Example 2 returned only 150.7 of the 192.3 parts of reaction mother liquor and does not say where the rest went |
| A11 | Final crystals | 5 wt% moisture to the dryer; the liquor on the crystals and the wash liquor are counted as water | **ASSUMED** |
| A12 | Ammonia gas, flash condensate, aqueous distillate | Counted as pure ammonia, water and water | **ASSUMED**; (1) says the condensate holds a little ammonia |

**Reaction and by-products**, in kmol/t:

| Quantity | Arithmetic | Result |
| --- | --- | ---: |
| MAP in the product | 998 / 109.126 | 9.145 |
| Fresh resorcinol | 9.145 / 0.86 | 10.634 |
| Unconverted resorcinol | 10.634 × (1 − 0.991) | 0.096 |
| MAP formed | 10.634 × 0.991 × 0.912 | 9.611 |
| MAP lost | 9.611 − 9.145 | 0.466 |
| Resorcinol to by-products | 10.634 × 0.991 × 0.088 | 0.927 |
| Dimer | (34.8 − 10.9) kg / 201.222 | 0.119, using 0.238 of resorcinol |
| m-Phenylenediamine | 0.927 − 0.238 | 0.689 |
| Ammonia reacted | 9.611 + 0.119 + 2 × 0.689 | 11.108 = 189.2 kg |
| Water formed | 11.108 + 0.119 | 11.228 = 202.3 kg |

**Process-wide balance.** Only streams that cross the boundary appear here.

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Resorcinol | 1,170.9 | **Product** (998.0 MAP, 2.0 water) | **1,000.0** |
| Fresh ammonia | 230.1 | Final waste liquor, from the recrystallisation mother liquor | 1,186.7 |
| Fresh catalyst | 10.9 | Still residue (24.0 dimer, 10.9 catalyst) | 34.8 |
| Fresh recrystallisation water | 679.3 | Water evaporated before the secondary crystallisation | 231.7 |
| Crystal wash water | 534.1 | Dryer vapour | 50.5 |
| Sodium dithionite | 5.5 | Flash condensate bled | 86.2 |
| | | Unreacted ammonia lost, **by difference** | 40.9 |
| **Total** | **2,630.8** | **Total** | **2,630.8** |

**Residual: 0.0 kg/t.** It is zero **by construction**: the ammonia loss is the difference between the
fresh ammonia (A3) and the ammonia reacted, and the condensate bleed closes the water. Carbon
(63.81 kmol/t in and out) and nitrogen (13.51 kmol/t, without the catalyst) also close. This tests the
arithmetic, not the plant. The evidence for the real process is the measured residual of Example 1
above: **80.0 of 536.5 parts, or 14.9%, unreported**.

The final waste liquor is 1,045.3 water, 50.8 MAP, 74.5 m-phenylenediamine, 10.5 resorcinol and 5.5
dithionite (counted as fed). Where the 40.9 kg of ammonia leaves, as vent gas or dissolved in the
liquors, is **OPEN**.

**Mother liquors and wash streams**, each on the same basis. None of these is added to the table above;
the last column says where each goes.

| Stream | kg/t | Content | Destination |
| --- | ---: | --- | --- |
| Reaction mother liquor | 2,791.0 | 508 catalyst (Example 1's charge); the rest is water and dissolved organics, not assayed | Reactor, whole (A10) |
| Ammonia gas | 467.3 | Ammonia (A12) | Reactor |
| Recovered solution (flash condensate) used as crude-cake wash | 891.1 | Water (A12) | Crude-cake wash |
| Washing mother liquor | 786.6 | Not assayed | Crystalliser, whole, in place of fresh transfer water |
| Aqueous still distillate | 116.1 | Water (A12) | Recrystallisation solvent |
| Recrystallisation mother liquor | 1,429.6 | 1,277.0 water, 62.1 MAP, 74.5 m-phenylenediamine, 10.5 resorcinol, 5.5 dithionite | Secondary crystallisation |
| Secondary crystals | 11.3 | MAP (A9) | Still |
| Crystal wash liquor | 573.6 | Water (A11) | Recrystallisation solvent |

**Each step closes on these streams:**

| Step | In, kg/t | Out, kg/t |
| --- | --- | --- |
| Reactor, flash and crystalliser | 1,170.9 resorcinol + 230.1 ammonia + 10.9 catalyst + 2,791.0 reaction mother liquor + 467.3 ammonia gas + 786.6 washing mother liquor = **5,456.8** | 467.3 ammonia gas + 891.1 recovered solution + 86.2 bleed + 40.9 ammonia lost + 2,791.0 reaction mother liquor + 1,180.3 crude cake = **5,456.8** |
| Crude-cake wash | 1,180.3 + 891.1 = **2,071.4** | 1,284.8 washed cake + 786.6 = **2,071.4** |
| Still | 1,284.8 + 11.3 secondary crystals = **1,296.1** | 1,145.1 crude MAP + 34.8 residue + 116.1 = **1,296.0** |
| Recrystallisation | 1,145.1 + 679.3 fresh water + 5.5 dithionite + 573.6 + 116.1 = **2,519.6** | 1,429.6 + 1,090.0 wet crystals = **2,519.6** |
| Crystal wash and dryer | 1,090.0 + 534.1 = **1,624.1** | 1,000.0 + 573.6 + 50.5 = **1,624.1** |
| Secondary crystallisation | **1,429.6** | 11.3 + 231.7 + 1,186.7 = **1,429.7** |

The differences of 0.1 are rounding. Two checks against (1) were not imposed: the crude distillate comes
out at 92.6 wt% MAP, above the 90 wt% that (1) states (col. 7, l. 23–24), and the washed cake at 1,285
kg/t is 3% below Example 1's 91.3 parts (1,325 kg/t). The crude cake before washing does **not** agree:
1,180 kg/t here against 1,727 from the 119.0 parts found by difference above, mostly because the 34.9 parts
missing from Example 1's wash step are not assigned to any stream.

**What the balance shows about water.** Fresh water is 679.3 + 534.1 = **1,213 kg/t**. Example 1, run once
through with aqueous ammonia, took in 337.8 parts of water for 68.9 parts of product. The reactor loop makes
more water (202 kg/t) than the washed cake removes (116 kg/t), so **the loop needs a bleed even with dry
feeds**; feeding 27.5% aqueous ammonia would add about 607 kg/t of water to it.

### Ammonia demand

**No upper bound can be given.** Only one limit follows from stoichiometry alone: the nitrogen in the
product needs 9.145 × 17.031 = **155.8 kg/t**. Everything above that depends on the by-products and on
ammonia lost unreacted, and (1) measures neither.

| Quantity | Ammonia, kg/t | Status |
| --- | ---: | --- |
| Nitrogen in the product | 155.8 | *Calculated*; the floor |
| Reacted in the balance above | 189.2 | *Calculated* with A2, A6 and A7 |
| **Fresh ammonia in the balance above** | **230.1** | Example 2's make-up (A3); one pass, not a measured steady state |

At the same conversion and selectivity, the reacted ammonia would be 163.7 kg/t if the by-products held
no nitrogen, 171.6 if all were dimer and 195.3 if all were m-phenylenediamine. These are
**illustrations, not bounds**: they fix the yield terms and leave out unreacted ammonia. The fresh ammonia
of Example 2 is above all three.

### Sensitivity to yield

| Case | Resorcinol, kg/t | Ammonia, kg/t |
| --- | ---: | --- |
| **Reference (86 mol% overall)** | **1,171** | **230 fresh, 189 reacted** |
| Single pass, no recycle (63.1 mol% isolated, Example 1) | 1,596 | **OPEN** |
| Zeolite-in-solvent variant, 88.6% ultimate yield (2, col. 5, l. 11–13) | 1,136 | **OPEN** |
| All MAP formed recovered, at Example 2's conversion and selectivity (90.4 mol%) | 1,114 | **OPEN** |

The floor of 155.8 kg/t holds for every case. The last line is a limit, not a design: about 4.4 points
separate the 86 mol% from it, and the remaining 9.6 points are by-products and unconverted resorcinol.

**The 86 mol% is itself not a proven steady state.** It equals Example 2's product over Example 2's fresh
resorcinol (69 × 0.998 / 109.126 against 80.9 / 110.111, 85.9%), so it credits MAP and resorcinol
carried in with Example 1's liquor and secondary crystals. (1) shows one recycle, not a series.

## Energy and property notes

**No reaction enthalpy is given here.** `chemicals` (10) returns the solid-phase formation enthalpy of
resorcinol from the CRC compilation but has no value for 3-aminophenol other than one carried from the
NIST WebBook, whose compilation we do not take values from. The heat of R1 is therefore **OPEN**. A
Tier 1 entry needs a measured or independently sourced formation enthalpy, or a calorimetric heat for
this reaction in water.

**Melting and boiling points** from `chemicals` 1.5.2, method `CRC_ORG` (10), underlying compilation the
CRC Handbook of Chemistry and Physics, not read here:

- 3-Aminophenol melts at 395.65 K (122.5 °C). The patent's recrystallisation at 80–85 °C and its
  distillation at 160 °C and 7 mmHg therefore both sit below the melt in solution and above it in the
  still, consistent with (1).
- Resorcinol melts at 382.95 K and boils at 553.15 K; m-phenylenediamine melts at 338.65 K and boils at
  555.15 K. **The by-product and the feed boil within 2 K of each other at atmospheric pressure**, so
  the vacuum still cannot be relied on to split them, which is why (1) adds a recrystallisation at all.
  No boiling point for 3-aminophenol is available in that compilation (only a group-contribution
  estimate), so the separation order in the still is **OPEN**.

**Duties are not estimated.** Heating 339 parts of aqueous charge to 200 °C under pressure, the flash,
the two cooling crystallisations (65 → 30 °C over 4 h and 85 → 40 °C over 4 h), the vacuum still and
the dryer each need a duty, and none can be taken from (1). They are **OPEN**. Nothing here supports a
kWh/t or steam figure, and none is given.

## Hazards

**Not assessed.** What the sources do show:

- 3-Aminophenol carries the harmonised classification H302 (harmful if swallowed), H332 (harmful if
  inhaled) and H411 (toxic to aquatic life with long-lasting effects) under Regulation (EC) No
  1272/2008, as recorded by PubChem (11). Notifier classifications in the ECHA C&L inventory add H317
  (skin sensitisation) and H400 for part of the notifications (11).
- The reaction runs at 200 °C with ammonia under 22 to 33 kg/cm²(g) in a stirred autoclave.
- The product darkens: (1) adds a reductant to the recrystallisation water and (4, p. 371) describes
  colour formation as the main quality problem of this product, solved by choosing conditions that do
  not form the colouring species.

**OPEN:** exposure limits, ammonia release on depressurising, the reactivity of the molybdate liquor,
the composition of the purge and of the burnt residue, and the aquatic load of the purge.

## Library interfaces and overlap

Checked on 2026-12-29 against `main` at commit `fa8f4b711`.

| Entry, brief or issue | Relation |
| --- | --- |
| `4-aminophenol-1` (#506) | **The closest entry and the reason this brief takes another isomer.** Reusable: the crystallisation, centrifuge, cold-water cake wash and vacuum dryer pattern (its D-008), and the practice of holding an air-sensitive aminophenol under nitrogen. **Not reusable:** its reactor (three-phase hydrogenation over Pt/C in dilute sulfuric acid with a nitrobenzene heel), its acid–ammonia neutralisation and ammonium sulfate liquor, and its aniline co-product and still. The feeds do not overlap at all |
| `paracetamol-1` (#481) | Consumes the 4-isomer; no link to this product |
| `nitrobenzene-1`, `aniline-1` (#578, #148) | Feeds of the **rejected** nitrobenzene route to this isomer. If that route is ever modelled it starts from `nitrobenzene-1`; the amination route does not touch them |
| `m-phenylenediamine-1` | Makes the **by-product** of this route as its product, from benzene dinitration and hydrogenation. If a plant wanted to sell the by-product rather than purge it, that entry sets the specification to meet; nothing here is reusable for it |
| `chloronitrobenzenes-1` | Mixed-acid nitration of chlorobenzene with isomer separation. Shares nothing with this route; relevant only to a 2-aminophenol entry via 2-chloronitrobenzene |
| `ammonia-1` | **Feed** (anhydrous, as the make-up in the balance; only the first charge needs aqueous ammonia) |
| Resorcinol (#1230) | **Feed, and a gap**: no `coverage.yaml` entry and no process. This brief's reference case cannot be built end-to-end inside the library until #1230 lands |
| [Hydrogenation and dehydrogenation sections](1452-hydrogenation-section.md) | **No overlap with the selected route** (no hydrogen is used). It remains the right reference for a 2-aminophenol entry, and its `aniline-1` row already flags that nitro reduction needs its own heat balance |
| [Nitro and nitroso dyes](1662-nitro-nitroso-dyes.md) | Names #847 as related; the aminophenols there are dye intermediates. Agree ownership of any shared intermediate there before opening a child issue |
| [Quinacridone pigments](1661-quinacridone-pigments.md) | Points at `4-aminophenol-1` for vacuum drying only |
| #1036 (hydroquinone) | The same patent family (1) covers hydroquinone amination to 4-aminophenol; a 4-aminophenol *from hydroquinone* case would be a second route for an already-covered product and is not proposed |

**Checked and not found:** `coverage.yaml` has entries for 4-aminophenol, paracetamol and
phenylenediamines (`m-phenylenediamine-1`) but none for 2- or 3-aminophenol or resorcinol; no `processes/` entry names any of them as a
product; `lci/` has no aminophenol estimate other than through the 4-isomer's chain; and no other
discovery brief covers an aminophenol as a product.

## Open questions

1. **The by-product split** between m-phenylenediamine, the dimer and tar. The balance infers it from one
   residue mass (A6, A7); it sets the ammonia reacted and the composition of the waste liquor.
2. **The purge rates**: the final waste liquor (A8, A9) and the loop bleed (A10) are assumed, and with
   them the MAP loss and the steady-state level of m-phenylenediamine in the loop.
3. **Ammonia lost unreacted and dissolved in the liquors**: not assayed in (1). The 40.9 kg/t in the
   balance is a difference, and the steady-state ammonia make-up is not measured.
4. **Catalyst**: the steady-state molybdate make-up, the loss to the burnt residue, and whether the
   recovered oxide returns at full activity after more than the two passes shown.
5. **The three unreported streams** of Example 1 (34.9, 2.0 and 43.0 parts): the wash loss, the still
   loss and the final wash liquor plus dryer vapour.
6. **Duties** for the heat-up, flash, two crystallisations, still and dryer, and the operating hours
   behind any per-hour figure.
7. **A sales specification** (colour, residual resorcinol and m-phenylenediamine, melting range) and a
   boiling point for 3-aminophenol from a compilation we may use.
8. **Deployment**: a tonnage for a plant running *this* route, and an independent capacity for the
   nitrobenzene route beyond the producer's own presentation.
9. **Hazards**, as listed above; nothing in this brief is a hazard assessment.

**For a Tier 1 entry**, points 1 to 3 need sourced or clearly assumed values and a stream table that
closes with all three recycles at steady state, plus a resorcinol feed (#1230) or an explicit gap.
**For Tier 2**, point 6 and a solubility curve for 3-aminophenol in the catalyst liquor and in water
are also needed; neither was found openly.

## Source register

Accessed 2026-12-29. Patents are cited for single facts; an example shows what was tried, not what a
plant runs. US patent text and drawings are typically free of copyright under the
[USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites), except the notices of 37 CFR
1.71(d)/(e) and 1.84(s).

| No. | Source | Used for | Reuse status |
| ---: | --- | --- | --- |
| 1 | [US 4,675,444](https://patents.google.com/patent/US4675444A/en), *Process for producing aminophenols*, F. Matsunaga, E. Kato, T. Kimura and Y. Isota, Mitsui Petrochemical Industries and Honshu Chemical Industry, granted 23 June 1987. Columns 3–10 read from the [grant scan](https://patentimages.storage.googleapis.com/pdfs/US4675444.pdf); column and line numbers taken from the printed margin markers | **Reference case**: the whole balance, conditions and recycles | US patent |
| 2 | [US 5,130,489](https://patents.google.com/patent/US5130489A/en), *Process for the preparation of m-aminophenols from resorcinol*, H. Dressler, Indspec Chemical Corporation, granted 14 July 1992 | Solvent and zeolite variant: flow description (col. 4), conversion and ultimate yield (col. 5) | US patent |
| 3 | [EP 0 197 633 A1](https://patents.google.com/patent/EP0197633A1/en), *Method for the production of m-aminophenol*, Sumitomo Chemical, published 15 October 1986 | **Qualitative only**: that a non-catalytic pressure variant and the m-phenylenediamine hydrolysis route exist. No value from it is used | EPO: no open licence for EP text ([terms of use](https://www.epo.org/en/terms-and-conditions-use-website-european-patent-office-0), 6.1/6.6); restated facts only |
| 4 | M. Kuwahara, H. Hayashi and M. Tanaka, *Development and Application of New Process of Making m-Aminophenol* (in Japanese), Journal of the Japan Petroleum Institute (Sekiyu Gakkaishi) **35** (5) (1992) 367–375, [doi:10.1627/jpi1958.35.367](https://doi.org/10.1627/jpi1958.35.367) | Plant history and dates (p. 371), the classical nitrobenzene route and its drawbacks (p. 368), the by-product scheme (p. 369), selectivity and product purity of the industrial process (p. 371) | Japan Petroleum Institute copyright, no open licence; facts restated in our own words, nothing reproduced |
| 5 | Sadhana Nitro Chem Ltd, *Investor Presentation Q4 FY24*, filed with BSE Limited on [19 June 2024](https://www.bseindia.com/xml-data/corpfiling/AttachHis/4f70c831-2f97-43f6-892e-66b2c0b44917.pdf), pp. 10, 20, 22, 25 | Capacity of the nitrobenzene route, product portfolio, purity and route claims | Company copyright; single facts restated. Self-reported, including the comparison with competitors |
| 6 | [CN 103739505 A](https://patents.google.com/patent/CN103739505A/en), *Process for preparing ortho-aminophenol by continuous catalytic hydrogenation* | **Qualitative only**, for the 2-isomer discussion: that batch Raney-nickel autoclave hydrogenation of 2-nitrophenol is the stated conventional practice and a Pd/Al₂O₃ fixed bed is proposed. No value from it is used | CN patent text: no licence established; not used for numbers |
| 7 | Infomerics Valuation and Rating, *Sadhana Nitro Chem Limited*, press release, [11 December 2025](https://infomericstorage.blob.core.windows.net/uploads/PR_Sadhana_Nitro_Chem_11_Dec25_6abff938be.pdf), p. 4 | That the company's nitrobenzene is captively converted to meta aminophenol | Agency copyright; one fact restated |
| 8 | [US 3,862,246](https://patents.google.com/patent/US3862246A/en), *Hydrolysis of meta-phenylenediamine*, N. P. Greco, granted 21 January 1975 | That the diamine–resorcinol pair interconverts, and the ammonium bisulfate melt regeneration; context for the rejected hydrolysis route | US patent |
| 9 | [US 5,202,488](https://patents.google.com/patent/US5202488A/en), *Method for the manufacture of 3-aminophenol*, granted 1993 | The cyclohexenone dehydrogenation route and its own summary of the two classical routes | US patent |
| 10 | [`chemicals` 1.5.2](https://pypi.org/project/chemicals/1.5.2/), Python package, Caleb Bell, 2024 | Molar masses; melting and boiling points by `Tm(cas, method="CRC_ORG")` and `Tb(cas, method="CRC_ORG")`. The underlying CRC Handbook of Chemistry and Physics was **not read here**. Its WebBook-derived formation enthalpies were deliberately **not used** | MIT |
| 11 | PubChem, [CID 11568 (3-aminophenol)](https://pubchem.ncbi.nlm.nih.gov/compound/11568), PUG View heading *GHS Classification*, read by the REST API | Classification under Regulation (EC) No 1272/2008 and the ECHA C&L notifier summary | NCBI sets no restriction but cannot grant contributors' rights; the CLP entry is the one used |

**Set aside, no values taken.**

- Chinese trade and market pages giving design capacities for 3-aminophenol producers: the figures
  disagree with one another by about a factor of five, and no licence is established.
- An S&P Global (SRI) PEP review of m-aminophenol from resorcinol (1988): paywalled summary only, and
  not openly licensed.
- The Ullmann and Kirk-Othmer articles named in #847: leads only. **No text, table, figure or value
  from them is used.** The issue's own cross-reference comment is the only part relied on, for scope.
- The NIST WebBook formation enthalpies reached through (10), for the reason given above.
