# Gellan gum

Sourcing brief for [#717](https://github.com/ChemE-as-Code/process-library/issues/717), under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). P2 candidate, established
commercial product. Calculation maturity and review are **not assessed**. No process ID is
reserved and no design is approved. **ASSUMED** marks a proposed modelling choice, **OPEN** a
missing number or a pending decision. Every balance below is our own arithmetic from the stated
sources, and no table, figure or passage of any source is reproduced.

The unit-operation train is the one the xanthan brief
([#713](https://github.com/ChemE-as-Code/process-library/issues/713),
[713-xanthan-gum.md](713-xanthan-gum.md)) describes — aerobic batch fermentation of a sugar,
heat treatment of the beer, precipitation with aqueous isopropanol, pressing, drying, milling and
a closed alcohol-recovery loop — with one extra section that is the subject of this brief. Read
that brief first; this one does not repeat its treatment of the circulating-alcohol inventory,
only applies it.

## Decision

**Reference product: dry, milled, food-grade *low-acyl* (deacylated, clarified) gellan gum,
meeting the US definition in 21 CFR 172.665 [6] and the EU specification for E 418 [7], made by
aerobic batch fermentation of glucose with *Sphingomonas elodea* (ATCC 31461, described in the
founding patents as *Pseudomonas elodea*), hot-alkali deacylation of the whole beer, acid
neutralisation, hot filtration with a filter aid, precipitation with aqueous isopropanol,
pressing, drying and milling, with a closed alcohol-recovery loop.**

The reasons for taking low acyl rather than native (high-acyl) gum as the product at the boundary:

- **Both grades come off the same fermentation line**, and the grade is decided by one step, the
  alkali treatment of the broth, as the Ullmann summary recorded in #717 states and as the
  producer's own patent confirms: the native gum is recovered directly from the broth, while
  gellan "may be deacylated" to the low-acyl form, and *currently* the gum is deacylated by
  treating the broth with strong alkali at high temperature, which also lyses the cells, with the
  solids then removed by acidification and filtration [3, col. 2, ln. 24–31].
- **The low-acyl route is the longer train and contains the high-acyl one as a prefix.** Modelling
  it first means the native grade is obtained by deleting operations, not by adding them.
- **It is the grade the producer's own patent calls the current commercial product**, naming the
  ceiling of that product's gel strength — a 0.2 % curdmeter gel strength of about 290 g/cm², the
  figure the patent's "high performance" gums are claimed to beat [3, col. 2, ln. 33–36].
- Neither regulator distinguishes the grades. The US definition and the EU entry both describe one
  additive, "substituted with acyl (glyceryl and acetyl) groups", purified by recovery with
  propan-2-ol (the EU entry also allows ethanol) [6; 7]. **The acylation grade is therefore a
  commercial and functional specification, not a regulatory one**, and a process folder must carry
  it explicitly: a gellan process.yaml that says only "gellan gum, food grade" is under-specified.

**OPEN: which grade dominates the market by tonnage.** No openly licensed source read states the
split, and vendor literature may not supply a figure here.

**Acyl content is the number that defines the grade.** The producer's patent fixes all three
classes by total acyl content on the polymer: high acyl 11–13 % glycerate with 4–5 % acetate,
15–18 % total; low acyl below 1 % of each, under 2 % total; partially deacylated in between, 2–15 %
total [3, col. 3, ln. 33–36]. Those are the numbers a `process.yaml` should carry as the product
specification, because the whole balance below follows from them.

## The question this brief was asked: which operations depend on the acylation grade

**Answer: four operations exist only for the low-acyl grade — hot-alkali deacylation of the beer,
acid neutralisation, clarifying filtration and filter-aid handling — and three more are *sized*
differently by the grade: the fermentation (15 % more broth per tonne sold), the alcohol
loop (in proportion to that broth), and the effluent (which carries the saponified acyl groups as
potassium salts, and the neutralisation salt).
Drying and milling are unchanged. The one operation the native route needs and the low-acyl route
does not is a separate pasteurisation, because the alkali step already does that duty.**

| Operation | Low-acyl (deacylated) | High-acyl (native) | Why |
| --- | --- | --- | --- |
| Beer heat treatment | At pH 9.5–12.5, about 88–99 °C [3, col. 7, ln. 28–32]; worked at pH 10 with 25 % KOH, 90 °C, 15 min in the fermenter [2, col. 9, ln. 61–64] | Pasteurisation only, 90–95 °C for 10–15 min [1, col. 8, ln. 58–60] | The alkali both strips the acyl esters and lyses the cells [3, col. 2, ln. 25–28]; pasteurisation only kills them |
| Neutralisation | Required, to pH 3.5–9, preferably 4–7, with sulfuric acid [3, col. 7, ln. 32–35]; worked at pH 7 with dilute H₂SO₄ [1, col. 9, ln. 25] | Not required | The gum must not be precipitated from strong alkali |
| Clarification | Practicable: hot filtration with a filter aid, 10 g/L dosed [1, col. 9, ln. 26–31] | Possible but not part of the direct route | The alkali lyses the cells, which is what makes the broth filterable to a clear gum [3, col. 2, ln. 25–29] |
| Precipitation | Must follow the filtration **immediately** to prevent gelation [1, col. 9, ln. 33–34] | Follows pasteurisation directly, and the heat treatment is what makes good fibres form [1, col. 8, ln. 57–62] | A low-acyl filtrate sets as it cools; a native beer that has not been heat-thinned gives poor fibre |
| Fermentation size | **15 % more** broth and sugar per tonne sold (76.9 against 66.7 m³, below) | Reference | The chain loses 13.3 % of its mass when the esters are saponified (below) |
| Alcohol loop | Scales with the broth: 120–161 t of isopropanol per tonne of product | 104–139 t on the same ratios | 2 volumes of 99 % IPA [1, col. 8, ln. 62; 2, col. 9, ln. 65–66] or 3 volumes of the constant-boiling mixture [3, col. 8, ln. 57–58] per volume of beer |
| Effluent | Carries 276 kg of potassium glycerate and acetate per tonne of product, the neutralisation salt (quantity **OPEN**) and the spent filter cake | Carries none of the three | From the saponification stoichiometry and the acid that follows it, below |
| Product nitrogen | 0.42 % N on a deacetylated, **clarified** sample [2, col. 8, ln. 5] | 2.67 % N on a deacetylated but **unclarified** sample [2, col. 7, ln. 50] — the nearest proxy read for a route that does not filter, against an EU limit of 3 % [7] | Unremoved cells report to the product |
| Drying, milling | Unchanged | Unchanged | — |

**The nitrogen line is the constraint a first flowsheet must check.** The EU specification caps
nitrogen at 3 % [7]. The only elemental analyses in the founding patents are 2.67 % N for
deacetylated, non-clarified gum and 0.42 % N for the clarified material [2, col. 7, ln. 50 and
col. 8, ln. 5] — the first within 11 % of the limit, the second an order of magnitude inside it.
The same pair of samples is reported as about 17 % protein unclarified against no more than about
2 % clarified [2, col. 7, ln. 39 and ln. 67]. **An unclarified route has no margin on this
specification**, which is a second, independent reason for the low-acyl clarified product at the
boundary. (The two analyses are of deacetylated material in both cases, so they isolate
clarification, not deacylation. **OPEN:** the nitrogen of a *native*, unclarified commercial gum.)

## Mass balance per tonne of product (our arithmetic)

Basis: **1 t of dry, milled low-acyl gum at an ASSUMED 10 wt% water** (the EU loss-on-drying limit
is 15 % [7]), so 900 kg of gum solids. Chain of reasoning, each step with its source:

1. **Recovery.** **ASSUMED 90 %** of the deacylated polymer in the beer reaches the bag. No source
   read gives a recovery; see §"Weakest numbers". So the deacylation must deliver **1,000 kg of
   low-acyl polymer** in the beer, of which 100 kg stays in the mother liquor.
2. **Acyl loss, by stoichiometry rather than by mass fraction.** Saponifying an ester takes the
   acyl group off the chain and puts a hydrogen on it, so the chain loses (acyl − H), not the acyl
   content as reported. At 12 % glycerate and 4.5 % acetate of the native polymer
   [3, col. 3, ln. 33–34], read as the anions (glycerate 105.07, acetate 59.04 g/mol — an
   **ASSUMED** reading of what "content" means), the chain keeps
   1 − [0.12 × (89.07 − 1.01)/105.07 + 0.045 × (43.04 − 1.01)/59.04] = **86.7 %** of its mass. So
   1,000 kg of low-acyl polymer comes from **1,153 kg of native polymer**; over the full
   15–18 % acyl range the factor is 85.5–87.9 %, i.e. 1,138–1,170 kg. (An earlier version of this
   brief subtracted the acyl content as a mass fraction, 15–18 %, which overstates the loss because
   it drops the hydrogen that replaces the acyl group.)
3. **Titre. ASSUMED to be a pre-recovery broth titre.** 1.5 wt% of gum on a 3 % glucose medium is
   the average the patent reports for its 20 L and 70 L fermenters [1, col. 8, ln. 63–64], i.e.
   15 g/L; it is **native** gum, since Example 1 does not deacylate. Taking it as the concentration
   *in the beer*, the beer is **76.9 m³ per tonne of product** (beer density **ASSUMED** 1.0 kg/L).
   **That reading is ours and the patent does not establish it.** The sentence sits in the recovery
   description of Example 1D, after the pasteurisation and the isopropanol precipitation, and no
   assay of the beer before recovery is reported anywhere in the columns read. It may therefore
   equally be an *isolated* yield — dry gum weighed out of the bag per volume of beer — in which
   case the recovery loss is already inside it and the 90 % of step 1 **double counts it**.
   On that alternative reading the 15 g/L is native gum *recovered* per volume of beer, which on
   the deacylating route becomes 15 × 0.867 = 13.0 g of low-acyl gum recovered per litre, so the
   900 kg of product solids need 900 / 13.0 = **69.2 m³ of beer per tonne of product**, and every
   broth-proportional quantity in
   this brief — sugar, medium solids and water, filter aid, air, the alcohol inventory and the
   still duty — is **10 % lower** than the figures given, while the gum left in the mother liquor
   becomes unquantifiable rather than 100 kg.
   **The 50 % conversion cross-check of step 4 cannot settle which reading is right**: that figure
   comes from the same patent and, if it too is stated on recovered gum, it scales with the titre
   and stays at exactly 0.50 g/g under either reading. Until a source distinguishes the two, the
   pre-recovery reading is carried as the base case because it is the conservative one for sizing,
   and the 10 % band it opens is on top of every other uncertainty in §"Weakest numbers".
4. **Sugar.** The medium charges 3.0 % glucose [1, col. 8, ln. 37], so **2,306 kg** per tonne of
   product. This is self-consistent with the patent's own statement of about 50 % conversion
   efficiency [1, col. 5, ln. 36–37]: 1,153 kg of native gum from 2,306 kg of glucose is exactly
   0.50 g/g, so the sugar line is a consequence of the titre, not an independent check of it.
5. **Medium solids other than sugar.** The worked medium charges about 4.0 g/L outside the glucose
   — 0.9 g/L ammonium nitrate, 2 g/L corn steep liquor, 0.5 g/L soy protein concentrate, 0.5 g/L
   phosphate, 0.1 g/L magnesium sulfate and trace metals [1, col. 8, ln. 30–45] — hence **307 kg**
   per tonne of product. **ASSUMED:** the patent's percentages are of the made-up medium, as
   charged.
6. **Medium water.** The made-up medium is **ASSUMED** to have the volume and density of the beer,
   so water is the rest of it: 76,859 − 2,306 − 307 = **74,246 kg**.

**The same balance on a tonne of *dry* gum.** The basis above is a tonne of bagged product, which
is 900 kg of gum solids at the ASSUMED 10 % water, so it is not a tonne of polymer. An LCI or a
comparison with another gum needs the dry basis, and every quantity in this brief converts to it by
the single factor 1/0.90 = **1.111**, because nothing but the product's own water sits between the
two bases. Per **tonne of dry gum solids**:

| Quantity | Per t of product (10 % water) | Per t of dry gum |
| --- | ---: | ---: |
| Low-acyl polymer to be recovered, in the beer | 1,000 kg | **1,111 kg** |
| Native polymer before deacylation | 1,153 kg | **1,281 kg** |
| Beer | 76.9 m³ | **85.4 m³** |
| Glucose | 2,306 kg | **2,562 kg** |
| Other medium solids | 307 kg | **341 kg** |
| Medium water | 74.2 t | **82.5 t** |
| KOH, saponification floor | 123 kg | **137 kg** |
| Potassium glycerate and acetate to the liquor | 276 kg | **307 kg** |
| Filter aid, at the laboratory dose | 769 kg | **854 kg** |
| Stills bottoms, water | 73.9 t | **82.1 t** |
| Alcohol circulating (2 vol 99 % … 3 vol CBM) | 120–161 t | **133–179 t** |
| Distillate to be boiled | 140–189 t | **156–209 t** |
| Still duty, on the assumptions of §"The alcohol loop" | 250–510 GJ | **280–570 GJ, i.e. 77–157 kWh/kg** |
| Isopropanol make-up per 1 % of loop loss | 1.2–1.6 t | **1.3–1.8 t** |

The dry-basis duty is the one to quote against any other gum's energy figure; the caveats of
§"The alcohol loop" apply to it unchanged, and **no energy figure from this brief, on either basis,
may be carried into an inventory**. The rest of this brief stays on the per-tonne-of-product basis,
so that the in/out table below closes on streams that actually cross the battery limits.

**Scope of the table.** It is a condensed-phase balance: the gas phase is excluded on **both**
sides — sterile air in, fermenter vent gas out — and so is the circulating alcohol and the water
that rides it, which are a loop inventory rather than a feed or an effluent (the reason the xanthan
brief gives). What crosses the battery limits as a *net* gas transfer, oxygen taken up less carbon
dioxide given off, is **OPEN**.

| In (across the battery limits) | kg | Out (across the battery limits) | kg |
| --- | ---: | --- | ---: |
| Glucose | 2,306 | Product (900 kg gum + 100 kg water) | 1,000 |
| Process water with the medium | 74,246 | Stills bottoms, water | 73,868 |
| Nitrogen source, corn steep liquor, salts | 307 | Low-acyl gum not recovered, to the liquor | 100 |
| Potassium hydroxide, for deacylation | **123 (floor, see below)** | Potassium glycerate and acetate, to the liquor | 276 |
| Acid, for neutralisation | **OPEN** | Dryer water vapour (to the stills with the recovered alcohol, or vented) | 278 |
| Filter aid | 769 | Filter aid in the cake | 769 |
| Isopropanol make-up | **OPEN** (1.2–1.6 t per 1 % of loop loss) | Cells, debris and retained liquor in the cake | **OPEN** |
| | | Unconsumed sugar and medium solids, in the bottoms | **OPEN** |
| **Counted in** | **77,751** | **Counted out** | **76,291** |

**Closure: the counted streams leave a residual of 1,460 kg, 1.9 % of the counted throughput, and
it is accounted for, not hidden.** It is the sum of exactly two quantities that the table carries
as **OPEN** on the out side:

- **1,153 kg of glucose that did not become gum.** Of the 2,306 kg charged, 1,153 kg ends as native
  polymer at the stated 50 % conversion [1, col. 5, ln. 36–37]; the rest leaves as carbon dioxide
  (excluded with the gas phase), as cells in the filter cake, and as metabolic water in the
  bottoms, against which the oxygen taken up from the air adds mass. None of those three is
  sourced, so none is counted.
- **307 kg of medium solids** — nitrogen source, corn steep liquor and salts — which leave
  unconsumed or as soluble debris in the bottoms and are counted on the in side only.

1,153 + 307 = 1,460, which is the residual exactly. **The water line, by contrast, closes by
construction and is not a check**: the bottoms water is obtained as the medium water less the water
retained in the press cake. **No independent check of it is available in this brief** — the loop
arithmetic of §"The alcohol loop" starts from the same by-difference medium water, so it tests the
loop's own bookkeeping, not the water line.

**Alkali is our own stoichiometry; the acid is not, and the earlier figure for it has been
withdrawn.** Per tonne of product the 1,153 kg of native polymer in the beer carries, at 12 %
glycerate and 4.5 % acetate [3, col. 3, ln. 33–34], 1.32 kmol of glyceryl and 0.88 kmol of acetyl
ester, 2.20 kmol in all. Saponification takes one hydroxide per ester:

- **KOH floor: 123 kg** (2.20 kmol), carrying **86 kg of potassium**.
- **Acyl removed from the chain: 153 kg**, as (acyl − H).
- **Potassium glycerate and acetate formed: 276 kg**, dissolved in the beer. 153 + 123 = 276, so
  this sub-balance closes identically — saponification consumes and produces no water.

**The acid demand does not follow from this stoichiometry, and the 101 kg "floor" an earlier
version of this brief gave was wrong.** The hydroxide consumed by saponification is no longer free
base: it is bound in the carboxylate salts above. What the neutralisation to pH 3.5–9
[3, col. 7, ln. 32–35] has to neutralise is the *free* alkali held at pH 9.5–12.5, plus whatever
the broth's own buffering takes, and at pH 4–7 the released glycerate and acetate stay largely
ionised rather than being protonated back. None of those three quantities is in any source read, so
**the acid charge is OPEN**, and with it the potassium sulfate: an earlier version of this brief
reported about 180 kg of K₂SO₄, which is withdrawn.

**Potassium accounting, which the acid decides.** Into the plant: at least the 86 kg of K in the
saponification floor, plus the alkali that holds the deacylation pH and the KOH used for pH control
during the fermentation if the potassium salt form is made [1, col. 8, ln. 44] — both **OPEN**. Out
of the plant: 86 kg as potassium glycerate and acetate in the bottoms (counted above); the
counter-ion on the gum's own glucuronic acid, which leaves in the product, since the additive is a
mixed potassium, sodium, calcium and magnesium salt [6, §172.665(a); 7] — quantity **OPEN**, and it
is what the 3.3–6.8 % CO₂ assay [7] indirectly constrains; and potassium sulfate from the
neutralisation of the free alkali, **OPEN** with the acid. **No potassium figure here may be
carried into an inventory until the working alkali charge is known.**

**ASSUMED simplifications in the alkali block:** glycerate and acetate contents read as the anions;
one hydroxide per ester and complete deacylation; no excess alkali; no buffering by the medium or
by the gum's own glucuronic acid; counter-ion mass on the chain unchanged by the treatment.

**The filter aid is of the same order as the product.** At 10 g per litre of material filtered
[1, col. 9, ln. 26–27] and 76.9 m³ of beer, **769 kg of filter aid per tonne of product**, which
leaves as a wet cake with the lysed cells. That dose is a laboratory pressure-filter dose on a
136 cm² unit [1, col. 9, ln. 28–31] and a plant rotary or pressure filter would run leaner;
**the number is carried only to show that the filter cake is a first-order waste stream of the
low-acyl route, not a trim**. **OPEN:** plant filter-aid dose and cake moisture.

**Air.** The only modern aeration schedule found is a 12 L fermenter at 7.5 L working volume, run
at 4 L/min for 12 h and 8 L/min thereafter, 30 °C and pH 7, for 48 h [4, col. 3, ln. 47–49 and
col. 4, ln. 8–9] — 0.53 then 1.07 vvm. Carried unchanged to 76.9 m³ of broth that is
**207,000 m³ of air per tonne of product**; at a flat **ASSUMED** 0.5 vvm it is 111,000 m³.
Specific aeration does
not scale, so both are order-of-magnitude figures. **OPEN:** oxygen uptake, kLa and agitator power
at plant scale, and the heat of fermentation — the broth reaches 4,000–8,000 cP by the end of the
batch [1, col. 8, ln. 53–55], so oxygen transfer into a thickening non-Newtonian broth is the
fermenter's design problem, exactly as for xanthan.

### The titre is the number everything above turns on

15 g/L comes from 1980s pilot fermenters [1, col. 8, ln. 63–64]. Two later readings sit **below**
it, not above:

- A 2021 patent's worked example reaches 5.0–6.0 g of gum per kg of broth after 48 h from a medium
  charging 15 g/kg glucose [4, Table 2, which falls at col. 4, ln. 36–43; medium at col. 3,
  ln. 47–49] — 0.33–0.40 g/g on sugar, against the 0.50 g/g of [1].
- An openly licensed flask study reports 4.45 g/L for the type strain ATCC 31461 and 9.43 g/L for
  an optimised mutant on a 3 % glucose medium [8, §3.3 and abstract].

Neither is a plant. But a titre of 9.4 g/L instead of 15 g/L would raise the beer to 122 m³ per
tonne and the alcohol loop with it, by 59 %. **The single most valuable number a reader with access
could add to this brief is a plant titre for a commercial gellan fermentation.**

## The alcohol loop, and why it is larger than xanthan's

Per tonne of product, on the two precipitation ratios in the art, with no dilution of the beer.
**The stream that is precipitated is not the beer: it is the beer after deacylation,
neutralisation and filtration**, and this table is reconciled with the mass balance above rather
than carrying the native polymer through. Of the 1.15 t of native gum in the beer, the alkali
leaves **1.00 t of low-acyl polymer** and transfers the other 0.15 t into the aqueous phase as
part of the 276 kg of potassium acyl salts (the balance of which is the 123 kg of KOH). The
treated stream is therefore 76,859 kg of beer + 123 kg of KOH = **76,982 kg, about 77.0 m³**,
carrying **1.00 t of dissolved low-acyl polymer and 76.0 t of aqueous phase** — the medium water
with its dissolved solids and the acyl salts. Two additions to it are **OPEN** and are left out:
the neutralising acid and its salt, and the liquor the filter cake retains with the 769 kg of
filter aid; they work in opposite directions and each is small against 77 t. The other inputs are
a press cake of 900 kg of solids retaining 522 kg of alcohol and 378 kg of water,
99 wt% isopropanol **ASSUMED** 0.787 kg/L and the 85 wt% mixture **ASSUMED** 0.82 kg/L. (The
correction from the earlier version, which precipitated 1.15 t of polymer out of a 75.7 t aqueous
phase, moves the mother liquor by 0.3 t in 196 t and changes no figure in the table.)

| Route | Precipitant charged | Alcohol in the loop | Water riding it | Mother liquor | Distillate to be boiled |
| --- | --- | ---: | ---: | --- | ---: |
| 2 volumes of 99 wt% IPA per volume of beer [1, col. 8, ln. 61–63; 2, col. 9, ln. 65–66] | 154 m³, 121.0 t | 119.8 t | 1.2 t | 196 t at 61 wt% alcohol | **140 t** |
| 3 volumes of the 85:15 constant-boiling mixture [3, col. 8, ln. 57–58] | 231 m³, 189.1 t | 160.7 t | 28.4 t | 264 t at 61 wt% alcohol | **188 t** |

**The last column is the whole overhead, not the alcohol in it**, and that distinction is what an
earlier version of this brief got wrong. A column cannot take isopropanol overhead dry: the best it
can do is the 85:15 constant-boiling mixture the art itself names [5, col. 3, ln. 14], so recovering
119.8 t of alcohol means boiling 119.2 / 0.85 = 140.3 t of distillate (the 119.2 t being what
reaches the stills after the press cake takes 522 kg), and 160.2 t of alcohol means boiling
188.5 t. The duty follows from that mass, not from the alcohol alone.

**Where the aqueous phase goes, which is bookkeeping and not a check.** On the CBM route the
76.0 t of aqueous phase entering the precipitator plus the 28.4 t riding the precipitant, less the
0.38 t held in the press cake, makes a mother liquor of 104.0 t of aqueous phase. The distillate
takes 28.3 t of water back to the precipitator — which is the circulating water, and is why it
appears on neither side of the balance — leaving **75.7 t** as bottoms, against the **73.9 t** of
*water* the condensed-phase balance gets by difference.

**That 1.8 t difference is not resolved here, and this arithmetic is not an independent check of
the water line.** It is not independent because the 76.0 t it starts from is the medium water of
step 6, which was itself obtained by difference from the same beer volume; the loop can therefore
only confirm that the loop was added up consistently. Nor can the difference be quantified away:
about 0.58 t of it is dissolved solids the balance lists separately (307 kg of medium solids and
276 kg of potassium acyl salts), but the remaining **1.2 t is the unassigned part of the 1,153 kg
of glucose that did not become gum**, which this arithmetic carries as liquid mass while the
balance leaves it **OPEN**, split in unknown proportions between vented carbon dioxide, cells in
the filter cake and metabolic water in the liquor. Until that split is sourced the residual stays
a residual, and **the water line of the balance has no check in this brief at all**.

Four consequences, all of them our own arithmetic:

- **The loop is three to four times xanthan's.** The xanthan brief puts 32–53 t of isopropanol per
  tonne of product on the undiluted route; gellan carries 120–161 t on the ratios above. Two causes
  compound: the titre is half (15 against 30 g/L), and the art precipitates with 2–3 volumes rather
  than 1.5. **This, not the fermenter, is the plant.**
- **A 99 wt% precipitant cannot come out of a simple column.** It is above the constant-boiling
  composition [5, col. 3, ln. 14], so a loop returning 99 % alcohol needs azeotropic or extractive
  distillation, or adsorption, on top of the recovery column; the CBM route of [3] does not. The
  size of that extra section follows from the same arithmetic: the column's 140.3 t of overhead
  carries 21.0 t of water, of which only 1.2 t may return with a 99 wt% precipitant, so **19.8 t of
  water per tonne of product has to leave through the dehydration section**, and the column bottoms
  fall from 75.7 t to 55.8 t by the same amount — the two streams still summing to the same
  75.6 t of aqueous effluent, residual and all, that the paragraph above arrives at. **This is a
  flowsheet decision with a large capital and energy difference, and no source read states which a
  plant uses.**
- **The still duty, crudely estimated, is far larger than anything the rest of the flowsheet
  carries.** At an **ASSUMED** reflux ratio of 1–2, so a vapour load of (1 + R) times the
  distillate, and an **ASSUMED** mean latent heat of 0.9 MJ/kg — the same assumption the xanthan
  brief makes, so that the two briefs' duties are comparable — boiling 140.3 t costs **253–379 GJ**
  and boiling 188.5 t costs **339–509 GJ** per tonne of product: **250–510 GJ/t of product, i.e.
  70–140 kWh per kg of product, which is 280–570 GJ or 77–157 kWh per kg on the dry-gum basis
  tabulated in §"Mass balance per tonne of product"**, before the dehydration section of the
  99 % route and before medium
  sterilisation, fermenter heating and the dryer. The dryer itself is small against this: the press
  cake puts about 0.5 t of alcohol and 0.28 t of water per tonne of product through it
  [5, col. 3, ln. 3–4 and ln. 46–47, **ASSUMED** transferred from xanthan], roughly 1 GJ, though it
  is what makes the dryer a *solvent* dryer that must be inerted with vent recovery.
- **What that estimate does and does not license us to say.** It does **not** show that the
  commercial process is infeasible, and no conclusion of that kind is drawn here: we have no
  sourced plant energy figure, no sourced product price and no plant record this library may take a
  number from, so we cannot weigh 250–510 GJ/t against what the product bears. What it does show is
  that **this particular combination of inputs is not a description of a plant** — a 15 g/L beer,
  2–3 volumes of precipitant, one column, no heat integration — because the energy it implies is
  out of proportion to every other quantity in the brief. At least one input must be
  unrepresentative, and the candidates are stated rather than chosen: the precipitant ratio (both
  figures come from laboratory and early-plant practice on small volumes), the titre (§"The titre
  is the number everything above turns on"), the recovery of 90 %, and the assumption of a single
  non-integrated column — multiple-effect operation, vapour recompression or counter-current
  washing would each cut the duty by a large factor. **No energy figure from this brief may be
  carried into an inventory**; the ratio and the titre have to be sourced first, and that is the
  first piece of work a gellan folder needs.

**OPEN: the alcohol recovery fraction.** As in the xanthan brief, no source this brief may take a
number from states one. At the inventories above, **every 1 % of loss is 1.2–1.6 t of isopropanol
per tonne of product** — a figure that would dominate the inventory and the VOC. It must be sourced
or measured before any LCI is published.

## Operations for the first flowsheet

1. **Medium preparation and sterilisation.** Glucose 3.0 %, with an organic nitrogen source and
   mineral salts; the founding medium charges 3.0 % glucose, 0.01 % MgSO₄·7H₂O, 0.09 % NH₄NO₃,
   0.05 % soy protein concentrate, 0.05 % di-sodium or di-potassium phosphate, a trace-metal
   solution and 0.2 % corn steep liquor, with the pH held on NaOH or on KOH according to which salt
   form is wanted [1, col. 8, ln. 30–45]. Sterilisation in the tank at up to about 121 °C
   [1, col. 5, ln. 26–28]. A modern patent example uses 15 g/kg glucose with soy protein isolate,
   phosphates and magnesium sulfate [4, col. 3, ln. 47–49]. Carbohydrate generally 2–4 wt% and
   nitrogen source 0.05–0.2 wt% [3, col. 4, ln. 49–51].
2. **Seed train.** Agar or slant, shake flask, then seed fermenters; the founding patent uses the
   production medium in one-gallon seed vessels [1, col. 8, ln. 22–25]. A 2021 patent proposes
   retaining 3–50 % (preferably 5–10 %) of a finished broth in the fermenter as the seed for the
   next batch, removing the separate seed train [4, col. 2, ln. 61–63] — a flowsheet variant worth
   carrying as an alternative, not as the base case.
3. **Production fermentation.** Aerobic, sterile, batch. 25–35 °C, preferably 28–32 °C, pH 6–8,
   2–4 days [1, col. 4, ln. 60–62 and col. 5, ln. 29–32]; complete in about 50 h with the beer at
   4,000–8,000 cP [1, col. 8, ln. 53–55]. Modern example: 30.0 ± 0.1 °C, pH 7.0 ± 0.1, 600 → 1,000
   rpm, 48 h [4, col. 4, ln. 8–12].
4. **Deacylation — the grade-defining step.** In the fermenter, on the whole beer: caustic (KOH
   preferred) to pH 9.5–12.5, held at about 88–99 °C [3, col. 7, ln. 22–32]; the worked procedure
   is 90 °C, pH 10 with 25 % KOH, 15 min [2, col. 9, ln. 61–64]. **The extent of the alkali
   treatment sets the grade and also cuts the molecular weight** — strong treatment gives the firm,
   brittle low-acyl gel of the current commercial product, milder treatment leaves a partially
   deacylated gum with a more flexible gel and less depolymerisation [3, col. 7, ln. 36–46]. Omit
   this step and pasteurise instead (90–95 °C, 10–15 min [1, col. 8, ln. 58–60]) and the product is
   the native high-acyl grade.
5. **Neutralisation.** To pH 3.5–9, preferably 4.0–7.0, with sulfuric, hydrochloric or phosphoric
   acid, sulfuric preferred [3, col. 7, ln. 32–35]; worked at pH 7 with dilute H₂SO₄, or pH 6–8
   [1, col. 9, ln. 24–25]. **Choice of acid decides the salt in the effluent and in the product
   ash** and is a design decision for the folder.
6. **Clarification.** Hot pressure filtration with a filter aid at 10 g/L and 20–30 psi
   [1, col. 9, ln. 26–31]. A chemical/enzymatic alternative — chelant, antioxidant, lysozyme,
   surfactant and protease at 30–70 °C — is claimed to give clarity without a filter press
   [3, col. 2, ln. 53–56, and the section headed "Enzymatic Clarification" from col. 5, ln. 10;
   worked at col. 8, ln. 44–56]; it trades the filter cake
   for an enzyme and surfactant cost and is a variant, not the base case.
7. **Precipitation.** Immediately after filtration, to prevent gelation [1, col. 9, ln. 33–34].
   2 volumes of 99 % isopropanol per volume of beer [1, col. 8, ln. 61–63; 2, col. 9, ln. 65–66],
   or 3 volumes of an isopropanol/water azeotropic mixture [3, col. 8, ln. 57–58].
8. **Pressing.** **ASSUMED** from the xanthan basis: a cake of about 50 % solids whose retained
   liquid is about 58:42 alcohol:water [5, col. 3, ln. 3–4 and ln. 46–47]. **OPEN** for gellan: no
   source read presses a gellan cake to a stated solids content.
9. **Drying and milling.** Forced-air tray drying at 50–55 °C for up to an hour, then milling
   [1, col. 8, ln. 66–67; 2, col. 9, ln. 66–68]; a tray drier and a mill in the modern example
   [3, col. 8, ln. 59–60]. The dryer is a **solvent** dryer: see the alcohol section.
10. **Alcohol recovery.** Settling and distillation back to the working strength, with vent
    recovery on the dryer and the tank farm. **The target strength is a decision**: 99 % needs
    dehydration beyond the azeotrope, the 85:15 mixture does not [5, col. 3, ln. 14].
11. **Effluent.** Stills bottoms — about 74 t of water per tonne of product — carrying residual
    sugar, the medium solids, the potassium acyl salts, the neutralisation salt and any unfiltered
    cells. A high-strength organic stream.

**Inside the boundary:** seed train, medium make-up and sterilisation, fermentation, deacylation,
neutralisation, clarification, precipitation, pressing, drying, milling, bagging, alcohol recovery
and the on-site handling of the stills bottoms to the point of discharge to treatment.
**Outside:** manufacture of the glucose syrup, of the nitrogen source, of the alcohol make-up and
of the filter aid; standardisation or blending of the milled gum to a sold gel-strength grade (with
potassium or calcium salts, or with native gum to reach an intermediate texture — blends of native
and low-acyl gellan give gels of intermediate texture [3, col. 2, ln. 22–23]); and all formulation
into food or culture media.

## Basis and product specification

**ASSUMED** basis for a first flowsheet: batch fermentation on a dedicated train with staggered
fermenters feeding a continuous recovery line, as for xanthan, using ADR
[0035](../adr/0035-batch-processes-on-a-dedicated-train.md). **OPEN: plant capacity.** No openly
licensed source read gives a nameplate for any gellan plant, and the known western site makes
xanthan and gellan on shared lines (see the xanthan brief, source [22] there), so a gellan folder
modelling a dedicated train is modelling an idealisation — which is what ADR 0035 requires, but the
folder must say so.

Regulatory limits, which are minima and not a grade:

| Property | Value | Origin |
| --- | --- | --- |
| Definition | Pure-culture fermentation of a carbohydrate, purified by recovery with propan-2-ol (EU also allows ethanol), dried and milled | [6, §172.665(a)]; [7] |
| Free of viable cells | Required (US) | [6, §172.665(c)] |
| Assay, as CO₂ on the dried basis | 3.3–6.8 % | [7] |
| Loss on drying | not more than 15 % (105 °C, 2.5 h) | [7] |
| Nitrogen | not more than 3 % | [7] |
| Propan-2-ol | not more than 750 mg/kg (EU); residual IPA not more than 0.075 % (US) | [7]; [6, §172.665(d)(2)] |
| Lead / arsenic / mercury / cadmium | 2 / 3 / 1 / 1 mg/kg | [7] |
| Total plate count; yeasts and moulds | not more than 10,000 and 400 per gram | [7] |
| *E. coli*; *Salmonella* | negative in 5 g; negative in 10 g | [7] |
| Molecular weight | approximately 500,000 | [7] |
| Total acyl content | high acyl 15–18 %; low acyl under 2 %; partially deacylated 2–15 % | [3, col. 3, ln. 33–36] — **not a regulatory limit** |
| Gel strength, clarity, particle size | **OPEN** | the commercial ceiling named is a 0.2 % curdmeter gel strength of about 290 g/cm² [3, col. 2, ln. 33–36] |

**Note the contrast with xanthan**, whose EU entry caps nitrogen at 1.5 %: E 418 allows 3 %
[7], which is consistent with a route that may leave cells in the product — and, as §"the question
this brief was asked" shows, leaves almost no margin if it does.

## What this means for the library

There is **no** gellan entry in `lci/` or in `coverage.yaml` today, so nothing is contradicted by
this brief. A folder built from it would want:

| Feed | Supplier in this library | Fit |
| --- | --- | --- |
| Glucose, 2.3 t per tonne of product | `glucose-corn-wet-milling` (open background) | **Partial**, as for xanthan: a background activity, not a process folder; syrup strength **OPEN** |
| Isopropanol make-up | `isopropanol-1` | **Fits on chemistry.** Quantity depends on the loop loss, which is **OPEN**; the grade must suit a 99 wt% or an 85 wt% working fluid, which is itself an open decision |
| Potassium hydroxide | `potassium-hydroxide-1` | **Fits.** 123 kg/t is our saponification floor; the working charge, which includes the alkali that holds the pH, is **OPEN** |
| Sulfuric acid | `sulfuric-acid-1` | **Fits on chemistry; quantity OPEN.** The acid neutralises the *free* alkali, not the saponification stoichiometry, so no floor can be given |
| Sterile air | `asu-1`, compressed and sterile-filtered | **Check**: fermenter air is not instrument air |
| Steam, cooling water, effluent treatment | `utility-steam-ng-boiler`, `utility-cooling-tower`, `wwtp-adm1` | **Fits in kind.** The bottoms are a high-strength organic stream; anaerobic treatment is the closer model |
| Filter aid (diatomite or perlite) | none | **Missing.** About 0.8 t per tonne of product on the lab dose: a gellan folder would need a background for it, or an explicit cut-off |

Neighbouring fermentation folders — `lactic-acid-1`, `l-lysine-1`, `penicillin-g-1` — already carry
seed trains, sterilisation and batch recipes to reuse, and a xanthan folder, if it is built first,
should be built so that its recovery section is shared (the xanthan brief says the same from its
side).

## Hazards

- **Isopropanol is the dominant inventory and the dominant hazard**, more so than for xanthan: 120
  to 161 t circulating per tonne of product, against 32–53 t there. Precipitation, pressing, drying
  and milling all sit in a flammable-solvent area, and the dryer raises roughly half a tonne of
  alcohol vapour per tonne of product, so inerting, oxygen control on the dryer loop and the dust of
  milling a dry polymer in an alcohol-wet area are the obvious study nodes. These are our
  engineering judgements for a later study, **not an assessment**.
- **Hot caustic on a hot, viscous beer** is new relative to xanthan: KOH to pH up to 12.5 at up to
  about 99 °C in the fermenter [3, col. 7, ln. 28–32], then an acid addition to it. Exotherm,
  splashing and material selection are **not assessed** here.
- **Sterility** is a process constraint: medium sterilisation, filtered air, and a product the US
  rule requires to be free of viable cells [6, §172.665(c)].
- **Effluent**: about 74 t per tonne of product, high in organics and potassium, and in sulfate if
  sulfuric acid is used for the neutralisation. Load
  **OPEN**.
- **Not assessed:** nothing in this brief constitutes a hazard assessment, and no inventory above
  has been compared with a threshold.

## Weakest numbers

1. **Recovery of 90 %** is ours, with no source. It sets the broth, the sugar and the alcohol
   together — and it may be **counted twice**, if the patent's 1.5 % is an isolated yield rather
   than a broth titre (next item).
2. **Titre of 15 g/L** is a 1980s pilot average [1, col. 8, ln. 63–64]; the two later readings found
   are 5–6 g/kg [4] and 4.45–9.43 g/L in flasks [8]. The whole balance scales inversely with it.
   **Reading it as a pre-recovery broth concentration is ASSUMED**: the patent states it inside the
   recovery description of Example 1D and assays no beer, so it may be dry gum recovered per volume
   of beer, in which case the 90 % above double counts the recovery and every broth-proportional
   figure in this brief is 10 % high (step 3 of the balance).
3. **The 2–3 volumes of precipitant** are laboratory and early-plant ratios; applied to this titre
   they give a duty out of proportion to the rest of the flowsheet, which says that they, the
   titre, the recovery or the single-column assumption is unrepresentative of a plant — the brief
   does not claim to know which.
4. **The alkali charge of 123 kg** is a saponification floor from the acyl content, not a
   consumption: the excess that holds pH 9.5–12.5 against the broth's buffering is **OPEN** and is
   probably the larger term. **The acid charge has no floor at all** and is OPEN, and with it the
   potassium sulfate and the sulfate load of the effluent.
5. **The reading of "glycerate content" and "acetate content"** as anion mass fractions sets the
   ester moles, and through them the alkali, the salts and the 13.3 % mass loss on the chain. If
   the patent means the acyl groups instead, the moles rise by about 18 % for the glyceryl term.
6. **The filter-aid dose** is a 136 cm² laboratory filter's dose [1, col. 9, ln. 26–31] carried to
   a plant.
7. **The press cake** is borrowed from the xanthan art [5], on a different gum that does not gel on
   cooling. A low-acyl gellan filtrate gels [1, col. 9, ln. 33–34], so its cake may behave quite
   differently. It is also the only term that splits the alcohol and water between the dryer and
   the stills.
8. **The still duty** rests on three assumptions and no column design: a distillate at the
   constant-boiling composition, a reflux ratio of 1–2 and a mean latent heat of 0.9 MJ/kg. The
   last is carried unchanged from the xanthan brief so that the two are comparable; neither brief
   sources it.
9. **Air at 0.53–1.07 vvm** is a 7.5 L working volume scaled directly to 76.9 m³.

## Open questions

- What is a commercial titre, and what is the recovery from beer to bag? The two have to be
  separated: the one figure this brief has, 1.5 % on the beer, may already be the product of both.
- What precipitant strength and ratio does a plant actually run, and does it return 99 % alcohol
  (needing dehydration past the azeotrope) or the 85:15 constant-boiling mixture?
- Is the beer concentrated before precipitation? Nothing read says so, and at 15 g/L it is the
  obvious way to cut the loop — the xanthan art instead *dilutes* to filter, which would be worse
  here.
- Filtration or the chemical/enzymatic clarification [3]? The first puts 0.77 t of filter aid per
  tonne into a wet cake; the second brings an enzyme and surfactant bill and a different effluent.
- How much alkali does the deacylation really take, and how far does the depolymerisation go — i.e.
  what is the molecular-weight and gel-strength loss the grade is paid for?
- What is the market split between the grades, and does a plant make both on one line by stopping
  before the alkali step?
- Heat of fermentation, oxygen uptake, kLa and agitator power — none sourced, as for xanthan.
- Steam, power, cooling water and air per tonne: no openly licensed source gives any of them.
- Wastewater load: organic strength, potassium, sulfate and nitrogen per tonne. The 1,460 kg
  residual of the balance above is the place to start: it is carbon dioxide, cells, metabolic water
  and unconsumed medium solids, and none of the four is sourced.
- What acid, and how much, does the neutralisation take, and where does the potassium end up —
  on the gum, as potassium glycerate and acetate, or as sulfate in the effluent?

## Next deliverable

One block flow diagram of the low-acyl route — sterilisation, seed train, fermentation, in-vessel
alkali deacylation, neutralisation, hot filtration, precipitation, pressing, drying, milling, and
the alcohol-recovery loop closing on the precipitator — with the native route drawn as the same
diagram with operations 4–6 bypassed, and with the table of §"The alcohol loop" as its stream
table. Settle the titre and the precipitant ratio first: until they are settled the energy of this
process cannot be stated at all. Acceptance of this brief and any Project update remain with the
maintainers. No automatic progression to a process folder or to 3D.

## Source register

**The rule this register applies** is the one stated in the xanthan brief
([713-xanthan-gum.md](713-xanthan-gum.md), §"Source register"): a source may supply a *figure* here
only if its terms permit publishing a derived figure under CC BY 4.0; a source whose terms do not
may be named and may support a statement in our own words, and where such a source held the only
figure, the figure is marked **OPEN**. No table, figure, drawing or passage from any source is
reproduced anywhere in this brief, and every balance, ratio and per-tonne number is our own
arithmetic from the cited quantities.

**Patent note.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state
that the text of a US patent is typically not subject to copyright restrictions, except where it
carries a notice under 37 CFR 1.71(d); no such notice was seen in the parts read. Only facts are
used, in our own words. This concerns copyright, not freedom to operate, which was not checked.

**How the patent locators were obtained.** Every patent citation gives column and line. The column
is the number printed at the head of the column in the patent facsimile, and the line is
interpolated between the printed margin markers that bracket the quoted line, not counted from the
top of the column (headings, blank lines and table rows are numbered too). The facsimiles were read
on 2026-12-28 from `patentimages.storage.googleapis.com`. **Interpolated line numbers are
reproducible to about ±1**, and the OCR of the 1980s scans garbles some characters, so each quoted
fact was also checked against the running text of the Google Patents page for the same patent.

### Numerical sources

| Key | Source | Read status and use | Reuse basis |
| --- | --- | --- | --- |
| 1 | [US 4,326,053](https://patents.google.com/patent/US4326053A/en), Kang *et al.*, Merck & Co., granted 1982, *Polysaccharide S-60 and bacterial fermentation process for its preparation* | Columns 3, 5, 8 and 9 read from the facsimile. Fermentation 25–35 °C, preferably 28–32 °C, pH 6–8, 2–4 days (col. 4, ln. 60–62; col. 5, ln. 29–32); sterilisation at up to about 121 °C (col. 5, ln. 26–28); conversion efficiency about 50 %, beer 4,000–8,000 cP (col. 5, ln. 36–37); Example 1 medium with 3.0 % glucose, 0.09 % NH₄NO₃, 0.05 % soy protein concentrate, phosphate, trace metals and 0.2 % corn steep liquor, with NaOH or KOH pH control (col. 8, ln. 30–45); fermentation complete in about 50 h (col. 8, ln. 53–55); pasteurisation 90–95 °C for 10–15 min, without which fibres do not form well, then 2 volumes of 99 % isopropanol per volume of beer (col. 8, ln. 57–63); average yields of 1.5 % gum on 3 % glucose in 20 L and 70 L fermenters, stated at the end of the recovery description of Example 1D and not as an assay of the beer (col. 8, ln. 63–64); tray drying 50–55 °C for up to one hour (col. 8, ln. 66–67); Example 2, the combined deacetylation and clarification: beer to pH 10 with KOH at 90–95 °C for 15 min, neutralised to pH 6–8 with dilute acid, 10 g/L of filter aid, pressure filtration at 20–30 psi on a 136 cm² unit, and precipitation of the filtrate immediately to prevent gelation (col. 9, ln. 20–34) | Patent note |
| 2 | [US 4,326,052](https://patents.google.com/patent/US4326052A/en), Kang *et al.*, Merck & Co., granted 1982, *Deacetylated polysaccharide S-60* | Columns 7, 8 and 9 read from the facsimile. Deacetylation of the dry polymer or of the broth at high pH, 90–100 °C for 10–45 min (col. 7, ln. 28–33); the deacetylated, non-clarified gum about 17 % protein, elemental N 2.67 % (col. 7, ln. 39 and ln. 50); the clarified material no more than about 2 % protein, elemental N 0.42 % (col. 7, ln. 67; col. 8, ln. 5); Example 3, the fermenter-scale route: liquor heated to 90 °C, pH to 10 with 25 % KOH, 15 min, neutralised with concentrated acid, drained hot and recovered with 2 volumes of 99 % IPA, dried at 55 °C and milled (col. 9, ln. 61–68) | Patent note |
| 3 | [US 8,231,921 B2](https://patents.google.com/patent/US8231921B2/en), CP Kelco U.S., Inc., granted 2012, *High performance gellan gums and methods for production thereof* | Columns 2, 3, 4, 6, 7 and 8 read from the facsimile. The broth is pasteurised to kill viable cells (col. 2, ln. 11); blends of native and low-acyl gellan give intermediate textures (col. 2, ln. 20–23); the current commercial deacylation — strong alkali at high temperature on the broth, which strips acyl and lyses the cells, then acid and filtration, at the cost of molecular weight (col. 2, ln. 24–31); the commercial ceiling of about 290 g/cm² at 0.2 % (col. 2, ln. 33–36); acyl classes 15–18 %, under 2 %, and 2–15 % (col. 3, ln. 33–36); carbohydrate 2–4 wt%, nitrogen source 0.05–0.2 wt% (col. 4, ln. 49–51); the chemical/enzymatic clarification, summarised at col. 2, ln. 51–56 and detailed from col. 5, ln. 10; caustic choice, pH 9.5–12.5, 190–210 °F, acid back to pH 3.5–9 preferably 4–7, and the effect of treatment strength on grade and molecular weight (col. 7, ln. 22–46); worked example — pH 11.34, down to 5.59 with sulfuric acid, precipitation with three volumes of isopropanol/water azeotrope per volume of broth, tray drying and milling (col. 8, ln. 44–60) | Patent note |
| 4 | [US 11,149,293 B2](https://patents.google.com/patent/US11149293B2/en), DSM IP Assets B.V. / Zhejiang DSM Zhongken Biotechnology, granted 2021, *Fermentation method for producing gellan gum* | Columns 2, 3 and 4 read from the facsimile. Retaining 3–50 %, preferably 5–10 %, of the broth as the seed for the next batch (col. 2, ln. 61–63); Example 1 fermentation medium, 15 g/kg glucose with soy protein isolate, phosphates, magnesium sulfate and antifoam, 7.5 L in a 12 L fermenter (col. 3, ln. 45–49); the process table — 30.0 ± 0.1 °C, 4 L/min for 0–12 h then 8 L/min, pH 7.0 ± 0.1, 600 → 1,000 rpm — which falls between col. 4, ln. 5 and ln. 13; 48 h batches and the results table, 5.04–5.97 g/kg, which falls between col. 4, ln. 36 and ln. 43. A patent table's rows are set tighter than the numbered line grid, so the tables are located by the lines their heading and end fall on, and the values by row and column heading | Patent note |
| 5 | [US 4,260,741](https://patents.google.com/patent/US4260741A/en), Merck & Co., granted 1981 | Column 3 read from the facsimile, for the two facts this brief borrows from the xanthan art: the 85:15 alcohol:water constant boiling mixture that gum precipitation normally uses (col. 3, ln. 14), and the conventional presscake of about 50 % solids whose retained liquid is about 58 % alcohol (col. 3, ln. 3–4 and ln. 46–47). Both are statements about **xanthan**, used here as an **ASSUMED** transfer and flagged as such in §"Weakest numbers" | Patent note |
| 6 | [21 CFR 172.665](https://www.govinfo.gov/content/pkg/CFR-2023-title21-vol3/xml/CFR-2023-title21-vol3-sec172-665.xml) (GPO, rev. 2023-04-01) | Read in full. The definition (pure-culture fermentation, purified by recovery with isopropyl alcohol, tetrasaccharide repeat unit, acyl substituents, mixed salt), freedom from viable cells, the two identification tests and the 0.075 % residual IPA limit. The limit's test method is incorporated by reference from the Food Chemicals Codex, which was **not** consulted and is not reproduced | US federal regulation, a US government work in the public domain |
| 7 | Commission Regulation (EU) No 231/2012, Annex, entry E 418, as adopted ([copy read](https://www.legislation.gov.uk/eur/2012/231/annex/division/169/adopted)) | Entry read in full: definition and recovery with propan-2-ol or ethanol, approximate molecular weight, CO₂ assay range, loss on drying, nitrogen, propan-2-ol, heavy-metal and microbiological limits. The UK assimilated copy of this Regulation is marked revoked and the current EU consolidated text was **not** re-read, so the figures above are "as adopted"; no amendment to the E 418 entry was found, but that search was not exhaustive | © European Union, reuse with attribution under Commission Decision 2011/833/EU; the copy linked is the UK assimilated-law text, Crown copyright under the Open Government Licence v3.0. Facts restated in our own words; no entry text reproduced |
| 8 | Fu, Shi, Li *et al.* (2022), *Rapid screening of high-yield gellan gum mutants of* Sphingomonas paucimobilis *ATCC 31461 by combining atmospheric and room temperature plasma mutation with near-infrared spectroscopy monitoring*, *Foods* **11**(24) 4078, [10.3390/foods11244078](https://doi.org/10.3390/foods11244078) | Full text read on 2026-12-28 from the Europe PMC copy (PMC9777525). Used only for the flask-scale titres: the parent strain at about 4.45 g/L and the selected mutant at 9.43 g/L under optimised conditions (abstract and §3.3), with glucose the best carbon source at 3 % (§3.5.1). These are shake-flask figures and are used only as a cross-check on the patent titre | **CC BY 4.0**, as stated in the article's permissions statement in the Europe PMC record (checked 2026-12-28). Attribution: the authors, *Foods*, MDPI, 2022 |

### Sources that may not carry a number

| Key | Source | Read status and use | Reuse basis |
| --- | --- | --- | --- |
| — | [Ullmann's Encyclopedia, *Polysaccharides*, §12](https://doi.org/10.1002/14356007.a21_a25.pub2); [Kirk-Othmer, commercial gums](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2) | **Not accessed.** Known only through the summaries in #717, from which this brief takes one qualitative statement — that the native and the low-acyl grade come off the same fermentation line, the low-acyl grade by an alkaline deacylation of the broth before the gum is recovered — which is independently sourced above to [2] and [3] | © Wiley, all rights reserved |
| — | Giavasis, Harvey and McNeil (2000), *Gellan gum*, *Critical Reviews in Biotechnology* **20**(3) 177–211 | **Not accessed.** Named here only because the 2021 patent [4] points to it for the separation and purification steps it declines to describe, so a reader with access should start there | © the publisher, all rights reserved |
| — | CP Kelco product and plant literature (Kelcogel; the Okmulgee plant sheet used as source [22] of the xanthan brief) | **Not re-opened for this brief.** Used only for the cross-reference that the known western site makes xanthan and gellan on shared lines | © CP Kelco, all rights reserved. Vendor literature: nothing reproduced, no figure rests on it |
| — | Oklahoma DEQ permit record for that site (source [15] of the xanthan brief) | Not used here. It carries no licence that permits a figure, as that brief establishes | No licence established |
| — | EFSA, re-evaluation of gellan gum (E 418), 2018 | **Not read.** Listed so a reader knows it exists | CC BY-ND: the no-derivatives term is incompatible with this library's licence, so it could support nothing here |

Patent legal status and freedom to operate were not checked.
