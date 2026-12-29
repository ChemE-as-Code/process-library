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
  **168 to 207 kg of ammonia**, against a stoichiometric minimum of 156 kg.
- **The single pass is much worse than the recycle**: the same patent's first example isolates only
  **63.1 mol%** of the charged resorcinol, and almost the whole gap to 86 mol% is recovery of product
  from the liquors, not chemistry.
- **It is a wet process.** Fresh and added water is about **4.9 t per tonne of product**, and the three
  liquors (reaction, wash, recrystallisation) are kept separate below.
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
water with a reductant; second centrifugation, washing and vacuum drying; the mother-liquor recycles
and the purge.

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
                                                   └─> recrystallisation mother liquor ─> part purged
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
mother liquor, which is why the nitrogen balance below does not close on its data.

**Second source for the same reaction, different medium.** US 5,130,489 (2) runs resorcinol with
*anhydrous* ammonia in an organic solvent over an aluminosilicate: its preferred embodiment reacts at
220 ± 5 °C and 180–220 psig for 5 h, filters the catalyst hot, strips the solvent, flash-distils and
recrystallises from n-butanol to 97–98% pure MAP (2, col. 4, l. 11–49). Over five runs with the
recovered catalyst it reports **91% resorcinol conversion per pass and an ultimate yield of 88.6%**
(2, col. 5, l. 11–13). That is a comparable ultimate yield at a lower temperature, at the cost of a
solvent loop and a solid catalyst filtration. It is kept as a variant because the aqueous route's
by-product water needs no recovery.

## Proposed basis

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of dried 3-aminophenol, 99.8 wt% | (1), col. 10, l. 23 |
| Product balance (0.2 wt%) | Water | **ASSUMED**; the patent does not say |
| Capacity | 2,500 t/a | **ASSUMED** for the model, matched to the one capacity with a named site (5, p. 22). That site uses the *other* route, so this is a size, not a route reference |
| Operating hours | 8,000 h/a | **ASSUMED**. No source found. Every per-hour figure derived later must state its sensitivity between 8,000 and 8,760 h |
| Operation | Batch or semi-continuous train | **ASSUMED**. (1) states the amination may be run batchwise, semi-continuously or continuously (col. 3, l. 68) and its flow sheet is drawn continuous (col. 8, l. 41 to col. 9, l. 25) |
| Resorcinol feed | Solid, purity not specified | **OPEN**; no open specification found. The library has no resorcinol entry (#1230) |
| Ammonia feed | Aqueous, 27.5 wt% | (1), col. 9, l. 40–41. Anhydrous ammonia plus water would be equivalent; `ammonia-1` sells anhydrous |
| Catalyst | Ammonium paramolybdate, 35 parts per 110 parts of resorcinol in the first charge; 0.75 part fresh per 80.9 parts of resorcinol in the recycle pass | (1), col. 9, l. 41–42; col. 10, l. 29–30 |
| Reductant in the recrystallisation | Sodium dithionite, 0.4 wt% of the recrystallisation water | (1), col. 10, l. 13–14 |
| Reaction | 200 °C, 6 h, autogenous (33 → 22 kg/cm²(g)) | (1), col. 9, l. 43–45 |
| Overall yield | 86 mol% on charged resorcinol | (1), col. 10, l. 50–51; recycled operation |
| Single-pass isolated yield | 63.1 mol% | *calculated* below from (1), Example 1 |
| Site | Generic, next to a resorcinol supply | **ASSUMED** |
| Utilities, duties, catalyst loss, purge rates | — | **OPEN** |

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

The 22.9-point gap between this 63.1% and the recycled 86% is therefore almost entirely **recovery of
MAP left in the liquors**, not chemistry: at the same conversion and selectivity, perfect recovery
would give 0.938 × 0.905 = 84.9%, which is 21.8 of those 22.9 points. That is what the mother-liquor
recycle of Example 2 buys.

**Nitrogen does not close on the published data.** The 53.35 parts of ammonia charged (194 × 0.275) are
3.133 kmol-equivalents. The gas recovered, 32.2 parts, is at most 1.891 if taken as pure ammonia, so at
most 1.242 was retained or reacted; the MAP formed alone accounts for 0.848, leaving 0.394 for the
by-products *and* for all the ammonia dissolved in the reaction mother liquor and in the recovered
solution, neither of which (1) assays. Only 0.089 kmol of resorcinol went to by-products, so the N in
them cannot exceed about 0.18. The balance is consistent but **under-determined**; the ammonia
dissolved in the liquor is **OPEN** and a plant model needs it.

### Per tonne of product, recycled operation

Basis: 998 kg of MAP in 1 t of product = 9.1452 kmol; overall yield 86 mol% (1).

| Quantity | Arithmetic | Result |
| --- | --- | ---: |
| Fresh resorcinol | 9.1452 / 0.86 | 10.634 kmol = **1,170.9 kg** |
| Resorcinol not in the product | 10.634 − 9.145 | 1.489 kmol |
| Ammonia, stoichiometric minimum | 9.1452 × 17.031 | 155.8 kg |

The 1.489 kmol of resorcinol that does not reach the product leaves as by-products, in the purged
liquors and in the burnt residue. **The split is OPEN**, so two bounding cases are carried:

**Case A — all of it as m-phenylenediamine (R2), the upper bound on ammonia:**

| In | kmol | kg | Out | kmol | kg |
| --- | ---: | ---: | --- | ---: | ---: |
| Resorcinol | 10.634 | 1,170.9 | **3-Aminophenol in product** | 9.145 | **998.0** |
| Ammonia | 12.123 | 206.5 | m-Phenylenediamine | 1.489 | 161.0 |
| | | | Reaction water | 12.123 | 218.4 |
| **Total** | | **1,377.4** | **Total** | | **1,377.4** |

**Case B — all of it as the dimer (R3), the lower bound:**

| In | kmol | kg | Out | kmol | kg |
| --- | ---: | ---: | --- | ---: | ---: |
| Resorcinol | 10.634 | 1,170.9 | **3-Aminophenol in product** | 9.145 | **998.0** |
| Ammonia | 9.890 | 168.4 | Dimer, 3,3'-dihydroxydiphenylamine | 0.744 | 149.8 |
| | | | Reaction water | 10.634 | 191.6 |
| **Total** | | **1,339.3** | **Total** | | **1,339.4** |

Residuals are −0.0 and −0.1 kg from rounding. **Both tables close by construction**: the outputs are
derived from the reactions and the yield, so this checks the arithmetic only, not the patent's data.
The 2 kg of water in the product (0.2 wt%, **ASSUMED**) is retained cake moisture and is not counted
again in the reaction water.

**Carry forward: resorcinol 1,171 kg/t and ammonia 168–207 kg/t**, the range being the by-product split.
The real value is inside this range and nearer the lower end if the heavy residue is mostly condensation
products, which (4, p. 369) suggests. **Tar beyond the dimer is not modelled**; it would raise the
resorcinol-equivalents per tonne of by-product and lower the ammonia, i.e. push towards Case B.

### Water, liquors and recycles

These lines are scaled from Example 1 by the isolated product, 1,000 / 68.9 = 14.514 kg per part.
**They are on a different basis from the feed lines above**: Example 1 is a single pass, Example 2 the
recycled one, and (1) does not restate the liquor masses for Example 2. The water *ratios* are the
example's; the absolute level per tonne would fall as the recycle improves the yield.

| Stream | parts | kg/t | Kind |
| --- | ---: | ---: | --- |
| Water entering with the 27.5% ammonia | 140.65 | 2,041 | Fresh |
| Water added on transfer to the crystalliser | 66.0 | 958 | Fresh |
| Recrystallisation water (with 0.4% dithionite) | 94.7 | 1,375 | Fresh |
| Crystal wash water | 36.8 | 534 | Fresh |
| **Fresh and added water** | | **4,908** | |
| Flash condensate used to wash the crude cake | 61.4 | 891 | Internal |
| Reaction mother liquor, with the catalyst | 192.3 | 2,791 | **Recycled** (1), col. 10, l. 28–33 |
| Ammonia recovered as gas | 32.2 | 467 | **Recycled** (1), col. 9, l. 53–54 |
| Washing mother liquor | 54.2 | 787 | Recycled to the crystallisation step (1), col. 4, l. 11–16 |
| Recrystallisation mother liquor | 98.5 | 1,430 | Partly recycled, **partly purged**; the split is **OPEN** (1), col. 8, l. 5–14 and col. 9, l. 17–25 |
| Aqueous distillate | 8.0 | 116 | Reusable as recrystallisation water (1), col. 8, l. 1–4 |
| Distillation residue (with catalyst) | 2.4 | 35 | Burnt; catalyst recovered as the oxide |
| Sodium dithionite | 0.38 | 5.5 | Consumed |
| Catalyst inventory in the first charge | 35.0 | 508 | **Inventory, not consumption**; the make-up is 0.75 part per 80.9 parts of resorcinol in Example 2, i.e. about 11 kg/t if that rate holds, which **(1) does not state as a steady-state loss** |

**The water loop is where this process stands or falls.** Only the recrystallisation mother liquor is
described as partly purged, so the purge rate sets both the resorcinol loss and the concentration of
m-phenylenediamine and tar in the loop. It is **OPEN**, and no inventory can be built without it.

### Sensitivity

| Case | Resorcinol, kg/t | Ammonia, kg/t |
| --- | ---: | ---: |
| **Reference (86 mol% overall, by-product split open)** | **1,171** | **168–207** |
| Single pass, no recycle (63.1 mol% isolated, Example 1) | 1,596 | 220–253 |
| Zeolite-in-solvent variant, 88.6% ultimate yield (2, col. 5, l. 11–13) | 1,136 | 166–196 |
| Perfect recovery at Example 1's conversion and selectivity (84.9 mol%) | 1,186 | 170–211 |

The single-pass ammonia is *calculated* from that example's own conversion and selectivity (14.494 kmol
of resorcinol charged, 13.59 converted, 12.30 to MAP, 1.29 to by-products), not by scaling the yield
gap: in a single pass most of the shortfall is MAP and resorcinol left in the liquors, which bind no
ammonia. Unreacted ammonia, recovered and returned, is not in any of these figures.

The last line is a bound, not a design: at Example 1's conversion and selectivity, perfect recovery
would give 84.9 mol%, so **almost the whole gap from 63.1 to 86 mol% is recovery** (21.8 of 22.9
points) and the recycle of Example 2 already captures it. Further gain must come from selectivity.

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
| `ammonia-1` | **Feed** (anhydrous; the example uses 27.5% aqueous, so water would be added) |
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

1. **The by-product split** between m-phenylenediamine, the dimer and tar, which fixes the ammonia
   demand between 168 and 207 kg/t and the composition of the purge.
2. **The purge rate** of the recrystallisation mother liquor, and with it the true resorcinol loss and
   the steady-state level of m-phenylenediamine in the loop.
3. **Ammonia dissolved in the reaction mother liquor** — not assayed in (1), and the reason the nitrogen
   balance is under-determined.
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
