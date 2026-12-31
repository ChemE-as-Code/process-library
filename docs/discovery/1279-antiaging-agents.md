# Antiaging agents: L-ascorbic acid (vitamin C) by two-step fermentation

Discovery brief for [#1279](https://github.com/ChemE-as-Code/process-library/issues/1279) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed.** No process ID is reserved, no folder, dataset or schema change belongs to this
brief. Calculation maturity and review are **not assessed**.

**Selected product: crystalline L-ascorbic acid, CAS 50-81-7, food and pharmacopoeia grade**, made
from sorbitol by the two-step fermentation to 2-keto-L-gulonic acid (2-KGA) followed by
acid-catalysed lactonisation. Sources were read on 2026-12-31. Numbers in square brackets point to
the [source register](#source-register); **ASSUMED** marks a screening choice, **OPEN** a fact we
could not source, and *calculated* our own arithmetic.

Three findings matter most:

- **The reaction is cheap and the water is not.** At the best sourced broth titre, 1,000 kg of
  ascorbic acid carries about 17 m³ of fermentation broth (*calculated*), so evaporation and
  crystallisation, not the two biotransformations, set the energy bill.
- **The chemical step carries a solvent inventory many times the product mass.** Scaling the one
  patent example with a stated yield gives about 7,100 L of toluene and 980 L of acetone per tonne
  of product in the batch charge [4, Ex. 1] (*calculated*). Recovery rates are **OPEN** and decide
  the inventory.
- **The balance below covers reaction yields only, and that is not enough to judge the library's
  open activity.** Reaction yields alone give 1.187 kg of sorbitol per kg of product; adding the
  one cited recovery figure (85 % for 2-KGA) and the cited 1 % clarification loss — the latter
  **ASSUMED** here to fall proportionally on the 2-KGA — already takes it to 1.410 kg/kg, within
  reach of the 1.591 kg/kg the open Tier-0 activity assumes, and the purification loss on top of
  that is **OPEN**. **No change to `lci/open` is recommended.**

## How the encyclopedia title was read

The issue names one Kirk-Othmer record, "Antiaging Agents". Crossref metadata for the chapter (DOI
`10.1002/0471238961.0114200910151212.a01.pub2`, Cottam, 2003; first edition of the article
`…a01`, Jolley and Cottam, 2000) places it in **human ageing** — cellular and molecular damage,
environmental, dietary and genetic influences [1]. It is **not** a chapter on rubber and polymer
protection. **Only the Crossref title, authors, year and abstract metadata were read; the chapter
itself is unread**, and no value in this brief comes from it.

The planning comment on #1279 therefore does not apply as written: a rubber antidegradant (6PPD,
TMQ) would not fit this chapter. Those products are kept where they already sit in the library's
issue map:

| Brief | What it covers | Why this brief is different |
| --- | --- | --- |
| [#1527 rubber chemicals](1527-rubber-chemicals.md) | CBS accelerator from aniline through MBT, with **6PPD as a named variant** (its stoichiometry, and the 6PPD-quinone concern with its US EPA source) | Rubber antidegradants, a different field and a different chapter. 6PPD and its quinone are discussed there, not here |
| [#853 antioxidant 1076](853-antioxidant-1076.md) | A hindered-phenol antioxidant for polymers | Polymer stabilisation, not human ageing |
| [#1240 skin-care formulation](1240-skin-care-cosmetic-formulation.md), [#946 dermatologicals](946-dermatologicals.md) | Formulating and filling a balm and an ointment | Those are mixing plants. This is the synthesis of an active |

**6PPD-quinone is out of scope here on purpose.** It belongs to the rubber reading of the title and
is already recorded with its source in #1527. Nothing in this brief bears on it.

## Why ascorbic acid, among antiaging agents

| Candidate active | Fit and evidence | Verdict |
| --- | --- | --- |
| **L-ascorbic acid** | A dietary antioxidant and the most studied topical "cosmeceutical" active: it is a cofactor of collagen synthesis and gives antioxidant protection against UV photodamage, and skin levels are lower in aged or photodamaged skin [2]. A bulk commodity: the world market for vitamin C and its derivatives was USD 1.24 billion in 2022 [5, §1]. **World capacity in tonnes is OPEN** | **Selected** |
| Nicotinamide (niacinamide) | Also a topical antiaging active, but the library **already makes it**: `niacin-1` (Tier 2, 500 kg/h nicotinamide) | Rejected: duplicate coverage |
| Retinol and retinyl esters | The strongest clinical antiaging evidence, but the C15 + C5 synthesis is a long proprietary chain | Rejected for a screening brief: route data not sourced, **OPEN** |
| Hyaluronic acid | Streptococcal or recombinant fermentation; a plausible later candidate | Not researched here |
| Hormones, senolytics, caloric restriction | Also in the chapter's field [1] | Not manufacturable products of this kind |

**Overlap check.** `coverage.yaml` has **no** ascorbic-acid entry and no process folder makes it.
The only library record is the open Tier-0 activity
`ascorbic-acid-sorbitol-two-step-fermentation` in `lci/open/chemicals-organics-b3.yaml`, whose
yield, methanol loss and energy are all ASSUMED, and candidate rank 683 in
`lci/open/coverage/candidates.yaml` (0.2 Mt/a and 15 kg CO₂-eq/kg, both ASSUMED). This brief is the
first sourced description.

## Product specification

| Item | Screening value | Basis |
| --- | --- | --- |
| Substance | L-ascorbic acid, C₆H₈O₆, CAS 50-81-7, M = 176.124 kg/kmol | Formula; molar mass from the `chemicals` package [8] |
| **Functional unit** | **1,000 kg of pure L-ascorbic acid as dried crystals at the plant gate** | Chosen here; not a plant size |
| Grade | Food or pharmacopoeia, ≥ 99 % | **ASSUMED**. No specification sheet was read, so the limits are **OPEN** |
| Crude from the chemical step | 94.6 wt% in the example used for the balance [4, Ex. 1] | The recrystallisation from crude to ≥ 99 % is **not** in the balance; its loss is **OPEN** |
| Design capacity, operating hours | **OPEN** | No design basis sourced; see [Scale](#scale-and-producer-evidence) for context only |

## Route comparison

| Route | Chemistry | Demonstrated scale | Verdict |
| --- | --- | --- | --- |
| **Two-step fermentation** (reference) | Sorbitol → L-sorbose (*Gluconobacter oxydans*); L-sorbose → 2-KGA (*Ketogulonicigenium vulgare* with a helper *Bacillus*); 2-KGA → ascorbic acid, chemically | **Industrial.** One reported pairing of its two biotransformations is called the preferred process applied at industrial scale for vitamin C [5, §3.2], and the enzymes of its first organism are said to be used by industrial producers in China [5, §3.2]. **No share of world production is attributed to this route by any source read** (see the note below), and no tonnage for any named plant was sourced: both **OPEN** | **Selected** |
| Reichstein–Grüssner | Glucose → sorbitol (Ni); sorbitol → L-sorbose (*Acetobacter*); acetone + sulfuric acid → diacetone-L-sorbose; oxidation over platinum to diacetone-2-KGA; hydrolysis; lactonisation | **Industrial.** The same review states that current industrial production methods are based on this process [5, §3.1] — see the note below. The Dalry site in Scotland has made vitamin C since 1979 and is described by its owner as the only Western producer [6]. **Which route Dalry runs today is OPEN** | Variant. Kept for the acetone and solvent questions it raises |
| Two-stage 2,5-diketo-D-gluconate route | Glucose → calcium 2,5-diketo-D-gluconate (*Erwinia* sp. mutant); stereospecific reduction to calcium 2-keto-L-gulonate (*Corynebacterium* sp. mutant) | **Pilot/demonstration.** Four runs in 10 m³ fermenters averaged 106.3 mg/mL of the calcium salt at 84.6 % yield on D-glucose [7, abstract] | Not selected. The highest single sourced yield on glucose, but no evidence of commercial operation |
| One-step fermentation to ascorbic acid | Engineered yeasts, fungi and mixed cultures | **Laboratory.** Titres of 3.58 mg/L (*S. cerevisiae* YLAA), 14.40 mg/L (*K. lactis*), 170 mg/L (*A. niger*) [5, §3.3] | Not selected. Three orders of magnitude below the two-step route |

**Why the reference route and not Reichstein.** The two-step route replaces the acetone protection,
the platinum oxidation and the hydrolysis with one more fermentation. It is also the route the open
Tier-0 activity already assumes, so a sourced balance for it is directly usable by the library.

**No source read here gives either route a share of production, and the one review contradicts
itself on which is current.** Section 3.1 says current industrial methods are based on the
Reichstein process; section 3.2 calls the two-step fermentation the preferred process applied at
industrial scale [5, §3.1, §3.2]. Its conclusions, which a machine summary suggested settle the
point, **could not be read** (see the source register). The reference route above is therefore a
choice of *this brief*, defended by §3.2 and by the library's own open activity — **not** a sourced
statement that most of the world's vitamin C is made this way.

**Reichstein's own yield is contradictory in the one open source read.** [5, §3.1] states that only
15–18 % of the glucose becomes vitamin C, while the step yields in the same article's Figure 5
caption (100 % reduction; 60–95 % sorbose; then 80 %, 90 % and 75 %) multiply out to 32–51 %
(*calculated*). The caption also gives three numbers for four steps. **The Reichstein overall yield
is therefore OPEN.** Taken at the caption's figures, sorbitol demand would be 2.02 to 3.19 kg per kg
of ascorbic acid (*calculated*: 1.03434 / (0.513 … 0.324)), against 1.187 kg/kg for the reference
route below — a difference large enough to decide the route on feed cost alone, if it holds.

### Reference sequence

| Step | Operation | Evidence |
| --- | --- | --- |
| 1. Medium preparation and sterilisation | L-sorbose or sorbitol with urea, corn steep liquor, CaCO₃, MgSO₄, KH₂PO₄ | Medium composition of the 68.94 g/L result [5, §3.2] |
| 2. First oxidation | Sorbitol → L-sorbose over *G. oxydans*, aerated, about 24 h; substrate conversion up to 98 % | [5, §3.2] |
| 3. Second oxidation | L-sorbose → 2-KGA, *K. vulgare* with a *Bacillus* helper; sorbose conversion raised from 82.7 % to 95 % with a mutant pair; a second reported pairing gives 97 % | [5, §3.2] |
| 4. Broth clarification | Cells and protein removed by filtration or ultrafiltration; about 1 % of **total mass** lost — the source does not say how much of that is 2-KGA | [5, §4] |
| 5. 2-KGA recovery | Cation exchange then crystallisation of 2-KGA monohydrate, 85 % recovery in the cited invention | [5, §4] |
| 6. Lactonisation | Acid-catalysed conversion of 2-KGA to ascorbic acid | Two options below |
| 7. Isolation | Vacuum concentration, cold crystallisation in acid medium, drying | [5, §4] |

### The chemical step: two sourced options

| Option | Reported result | Limits |
| --- | --- | --- |
| **Solvent lactonisation with HCl and an acid chloride** (used in the balance) | 100 g of 97.7 % 2-KGA in 575 mL toluene + 30 mL acetone + 18.3 mL of 37 % HCl, with 9.4 mL acetyl chloride in 50 mL acetone, 7 h at 60 °C: 85.9 g of 94.6 % product, **91.7 % of theory** [4, Ex. 1]. Thionyl chloride 91.9 %, diphosgene 91.5 %, a 200 g run 91.4 % [4, Ex. 2–4] | Laboratory batches of 100–200 g. Acetyl chloride hydrolyses to acetic acid and HCl (about 4.8 g of HCl per 100 g of 2-KGA, *calculated*). Toluene, acetone and chloride recovery are **OPEN**: the patent describes only HCl removal by distillation |
| Aqueous lactonisation, self- or resin-catalysed, with simulated-moving-bed recycle | Target of at least 50, preferably 60 or 65 mol% overall, at 40–220 °C and 1–30 atm with a per-pass conversion of 5–80 % (preferred 30–60 %) [9, description]. Worked examples: 80 % selectivity at about 50 % conversion over 350 g of Amberlyst-15 at 85 °C [9, Ex. 4]; 52 % conversion and 73 % selectivity self-catalysed in an 86 mL tube at 180 °C and 165 psi over 190 h [9, Ex. 7]; a two-week pilot run at 177–180 °C and 65–75 mL/min with conversion of about 55–65 % and selectivity 62.5–78.1 %, above 70 % in 10 of 12 runs [9, Ex. 12] | **No example reports an isolated yield or a recovery of L-ascorbic acid** — only conversion and selectivity, with the SMB purities on a KLG/ascorbic-acid-only basis (92.4 wt% in the raffinate, 85.5 wt% in the extract [9, Ex. 10]). Named by-products in the description: 2-furaldehyde, furylformic acid, high-molecular-weight dimers; non-volatile impurities about 25–30 wt% of the total solids |

The aqueous route avoids the solvents entirely and is the one to prefer if a process folder is
started, but it **cannot be balanced from the open text**: no example states an isolated yield.
The solvent route is used below because it is the only sourced number that closes.

**A check on the patent's own yield.** 100 g of feed at 97.7 % purity holds 97.7 g, or 0.5032 mol,
of 2-KGA, whose theoretical product is 0.5032 × 176.1241 = 88.63 g; the isolated 85.9 g at 94.6 %
is 81.26 g of pure acid, and 81.26 / 88.63 = 91.7 % (*calculated*). The reported figure is therefore a yield on
*contained* 2-KGA, which is how it is used here.

### Scaling the patent batch

Both purities matter, and ignoring them understates every charge by about 2.4 %. One batch of
[4, Ex. 1] takes **100 g of material as charged**, of which 97.7 g is 2-KGA and 2.3 g water, and
gives **81.26 g of pure ascorbic acid** inside 85.9 g of 94.6 % crude. Per 1,000 kg of pure product
(*calculated*):

- Charges: 1,000,000 / 81.26 = **12,306**, not the 12,021 that scaling on contained 2-KGA alone
  would give.
- 2-KGA as charged: 12,306 × 0.1 kg = **1,230.6 kg**, holding 1,202.3 kg of 2-KGA — which agrees
  with the 1,202.06 kg of the molar balance to 0.02 %, i.e. to the rounding of the example's own
  figures.
- Crude product: 12,306 × 85.9 g = **1,057.1 kg** at 94.6 %, which still has to be recrystallised
  to a sale grade at an **OPEN** loss.
- Every solvent and reagent volume quoted in this brief is 12,306 × the example's charge.

## Gate-to-gate boundary

| Gate | Included | Outside |
| --- | --- | --- |
| **Feed** | Receipt and sterilisation of sorbitol syrup and media; air compression | Glucose hydrogenation to sorbitol, media manufacture, inbound transport |
| **Conversion** | Both fermentations, broth clarification, 2-KGA recovery, lactonisation | — |
| **Finishing** | Concentration, crystallisation, filtration, drying, milling, packing | Blending, coating, tableting, formulation (see #1240) |
| **Purchased** | Sorbitol (70 wt% syrup, **ASSUMED**), urea, corn steep liquor, limestone or lime, mineral salts, HCl, acetone, toluene, acetyl chloride, ion-exchange regenerants, process water, steam, electricity, air | |
| **Leaves as co-product** | Recovered acetone and toluene (internal recycle; net losses count as waste), spent biomass as a possible feed or digester substrate (**ASSUMED**, no outlet sourced) | Its further use |
| **Waste and vents** | Fermenter off-gas (CO₂, water-saturated air), biomass filter cake, mother liquor with by-products (2-furaldehyde, furylformic acid, dimers [9]), chloride- and sulfate-bearing wastewater, solvent-laden vents, dryer vapour | Off-site wastewater treatment and incineration (linked, not modelled) |

**Hydrogen appears upstream, not here.** The reduction of glucose to sorbitol consumes about
0.011 kg H₂ per kg of sorbitol in the library's open sorbitol activity; at this brief's feed that is
13 kg of hydrogen per tonne of product (*calculated*), outside the gate.

### Possible library suppliers

| Library entry | Supplies | State |
| --- | --- | --- |
| `lci/open: sorbitol-glucose-hydrogenation`, briefs [#702](702-sorbitol.md) and [#729](729-glucose-syrup-dextrose.md) | Sorbitol, and the glucose behind it | Open Tier-0 activity plus two briefs; no process folder |
| `hydrogen-1` | Hydrogen for that hydrogenation, one step further out | Has an LCI dataset |
| `acetone-1` | Acetone: 984 L per tonne of pure product in the solvent lactonisation (*calculated* from [4, Ex. 1]), and the protecting agent of the Reichstein variant | Has an LCI dataset. **The strongest direct link of this brief to an existing process** |
| `btx-1` | Toluene for the same step | Has an LCI dataset |
| `hydrogen-chloride-1`, `chlor-alkali-1` | HCl, caustic soda, and the chlorine behind the acid chloride | Both have LCI datasets |
| `sulfuric-acid-1` | Sulfuric acid of the Reichstein acetonation and of ion-exchange regeneration | Has an LCI dataset |
| `lime-1` | Lime or limestone for the fermenter pH and the calcium salt variant | Has an LCI dataset |
| `methanol-1` | Methanol, only for the ester variant of the chemical step | Has an LCI dataset |
| `niacin-1` | Nothing. Named because it already makes the **other** antiaging active considered here | Tier 2, materials inventory only |
| `aniline-1`, `nitrobenzene-1` | **Nothing.** They belong to the rubber-antidegradant reading of the title, which [the chapter metadata rejects](#how-the-encyclopedia-title-was-read); they stay with #1527 | Both have LCI datasets |

## Screening balance per 1,000 kg of ascorbic acid

**Scope of the balance: reaction yields only.** It converts the three reactions at their cited
yields and nothing else. It deliberately leaves out every recovery and purification loss — the
85 % recovery of 2-KGA from the broth [5, §4], the ~1 % mass loss on clarification [5, §4] (whose
split between water, biomass and product is **ASSUMED** below), the
mother liquor of the crystallisation, and the recrystallisation of the 94.6 % crude [4, Ex. 1] to a
sale grade. The feed figures below are therefore **lower bounds**, not an inventory;
[what they become when the cited recovery is added](#what-the-recovery-does-to-the-feed) is shown
after the table.

Reactions, with molar masses from the `chemicals` package [8]:

| | Reaction | M (kg/kmol) |
| --- | --- | --- |
| R1 | C₆H₁₄O₆ + ½ O₂ → C₆H₁₂O₆ + H₂O | sorbitol 182.1718, L-sorbose 180.1559 |
| R2 | C₆H₁₂O₆ + O₂ → C₆H₁₀O₇ + H₂O | 2-KGA 194.1394 |
| R3 | C₆H₁₀O₇ → C₆H₈O₆ + H₂O | ascorbic acid 176.1241 |

**Yields used:** R1 98 % and R2 97 %, the pairing reported for an industrial-scale process
[5, §3.2]; R3 91.7 % on contained 2-KGA [4, Ex. 1]. Combined: 0.98 × 0.97 × 0.917 = **0.8717**
(*calculated*). Unconverted material is **ASSUMED** to leave as the unreacted molecule; in reality
part of it is biomass, by-products and mother-liquor solids, so these three rows are an accounting
device, not a stream specification.

**Arithmetic, worked from the product backwards:**

- Ascorbic acid: 1,000 / 176.1241 = **5.67781 kmol**
- 2-KGA fed to R3: 5.67781 / 0.917 = 6.19173 kmol = 6.19173 × 194.1394 = **1,202.06 kg**
- L-sorbose fed to R2: 6.19173 / 0.97 = 6.38322 kmol = **1,149.98 kg**
- Sorbitol fed to R1: 6.38322 / 0.98 = 6.51349 kmol = **1,186.58 kg**
- Oxygen: R1 6.38322 × 0.5 × 31.9988 = 102.13 kg; R2 6.19173 × 31.9988 = 198.13 kg; total **300.26 kg**
- Water of reaction: R1 115.00 + R2 111.55 + R3 102.29 = **328.83 kg**
- Unconverted: sorbitol (6.51349 − 6.38322) × 182.1718 = 23.73 kg; sorbose 34.50 kg; 2-KGA 99.77 kg

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Sorbitol (as dry matter) | 1,186.58 | L-ascorbic acid | 1,000.00 |
| Oxygen (from air) | 300.26 | Water of reaction | 328.83 |
| | | Unconverted sorbitol | 23.73 |
| | | Unconverted L-sorbose | 34.50 |
| | | Unconverted 2-KGA and its by-products | 99.77 |
| **Total** | **1,486.83** | **Total** | **1,486.83** |

**Total mass closure: exact to 0.01 kg** (the two totals agree to the last digit printed). The
closure proves the arithmetic only: the three loss rows are found from the yields, not measured.

**Stoichiometric minimum**, for comparison: C₆H₁₄O₆ + 1½ O₂ → C₆H₈O₆ + 3 H₂O gives 1,034.34 kg of
sorbitol and 272.52 kg of oxygen in, 1,000 kg of product and 306.86 kg of water out; closure
1,306.86 kg both sides (*calculated*). The sourced yields therefore cost 152 kg of sorbitol per
tonne over the minimum.

### What the recovery does to the feed

The one recovery figure in the sources read is 85 % for 2-KGA, by cation exchange and
crystallisation of the monohydrate, and about 1 % of total mass lost on clarification [5, §4]. Both
sit between R2 and R3. The recovery multiplies straight into the feed; the clarification figure does
not, because the source states it as a loss of **total mass** — mostly water and biomass — and not
as a loss of 2-KGA. Applying it as a proportional 2-KGA loss is **ASSUMED**, and it is an upper
bound in that reading: if the solids carry no product, the true factor is 1.00 and the third row
below collapses onto the second.

| Accounting scope | Combined molar yield on sorbitol | Sorbitol per kg of product |
| --- | ---: | ---: |
| Reactions only (the balance above) | 0.8717 | 1.187 kg |
| Reactions × 85 % 2-KGA recovery [5, §4] | 0.7409 | **1.396 kg** |
| … and × a 1 % clarification loss on the 2-KGA (**ASSUMED**, from the 1 % of *total mass* in [5, §4]) | 0.7335 | **1.410 kg** |
| Purification of the 94.6 % crude to grade | **OPEN** — above the 1.410 kg either way | **OPEN** |
| `lci/open` today (ASSUMED 0.65) | 0.65 | 1.591 kg |

All four numbers are *calculated* as 182.1718 / 176.1241 divided by the yield. **The sourced
reaction yields are therefore not evidence that the library's ASSUMED 0.65 is wrong**: once the
cited recovery and clarification losses are in, the gap is 11 %, and one unsourced purification
loss would close it. The recovery figure is itself from a single cited invention in a review, not
from a plant.

### What the balance does not contain

| Stream | Screening figure | Basis |
| --- | --- | --- |
| Sorbitol syrup as delivered | 1,695 kg at 70 wt% dry matter, carrying 509 kg of water | *Calculated*; the 70 wt% grade is the reference product of [#702](702-sorbitol.md) |
| Fermentation broth | **17.4 m³ per tonne of product** at the best sourced titre of 68.94 g/L 2-KGA, or 21.7 m³ at 55.38 g/L [5, §3.2] | *Calculated*: 1,202.06 / 0.06894 kg/L. Titres are for the free acid; the plant may run the calcium salt, which changes this |
| Media | Urea 12, corn steep liquor 10, CaCO₃ 5, MgSO₄ 0.2, KH₂PO₄ 1 g/L of the second-stage medium [5, §3.2]; at 17.4 m³ that is 209, 174, 87, 3.5 and 17 kg per tonne (*calculated*) | Laboratory medium, scaled. Real industrial media are **OPEN** |
| Aeration air | **OPEN**. Only the stoichiometric oxygen is counted; a stirred aerobic fermenter transfers a small fraction of the oxygen it blows | No oxygen-transfer figure sourced |
| Solvent charge of the chemical step | Toluene 7,076 L, acetone 984 L, 37 % HCl 225 L, acetyl chloride 116 L per tonne of **pure** product | *Calculated* by scaling [4, Ex. 1] on both purities: see [the scaling note](#scaling-the-patent-batch) — 12,306 charges, not 12,021. **Recovery is OPEN**, so these are inventories, not consumptions |
| Chloride load | At least 4.8 g of HCl per charge from hydrolysis of the acetyl chloride alone, i.e. **59 kg** per tonne of pure product, plus the 225 L of charged 37 % acid | *Calculated* from [4, Ex. 1] at 12,306 charges |
| Feed as charged, and crude product | 1,230.6 kg of 97.7 % 2-KGA (1,202.3 kg contained, 28.3 kg water) in, 1,057.1 kg of 94.6 % crude out | *Calculated*; [the scaling note](#scaling-the-patent-batch) |
| Recrystallisation from 94.6 % crude to ≥ 99 % | **OPEN** | No source read gives the loss |
| Steam, electricity, cooling, fuel | **OPEN**. The open Tier-0 activity's 3.5 kWh electricity and 12 kWh steam heat per kg are the library's own ASSUMED figures, not measurements | `lci/open/chemicals-organics-b3.yaml` |

**Where the energy will be.** 17.4 m³ of broth per tonne of product, sterilisation of two media, and
a cold crystallisation reported at 4 °C over 54 h [5, §4] mean the plant is an evaporation and
refrigeration plant with two fermenters attached. Any future inventory should be built around the
water, not the reactions.

## Scale and producer evidence

- **World capacity in tonnes: OPEN.** A capacity figure for the defendants in the US vitamin C
  litigation (reported elsewhere as 82,000 t and about 68 % of world capacity, 2008) **could not be
  verified**: the public copies of the opinion refused automated reading (see
  [Not reached](#source-register)), so neither it nor any world total derived from it is used here.
  An earlier draft of this brief quoted both; they are withdrawn.
- **Market size, the only sourced scale figure:** the world market for vitamin C and derivatives was
  USD 1.24 billion in 2022, exports up 22.06 % on USD 1.01 billion, with China at USD 773 million,
  the USA at USD 86.1 million and the UK at USD 81.6 million [5, §1]. This is value, not tonnage.
- **Where it is made, by country and not by route:** more than 80 % of current world vitamin C
  production comes from Chinese manufacturers [5, §2]; Northeast Pharmaceutical Group, Weisheng
  Pharmaceutical and Aland Nutraceutical are named [5, §2]. **That section ties no manufacturing
  route to the share**, and no other passage read attributes a production share to a route. The
  review's conclusions, where a machine summary placed such a statement, **could not be read**. So
  the 80 % is used here as a geographic share only; an earlier draft of this brief read it as the
  share of output made by the two-step route, and that reading is withdrawn.
- **Outside China:** Dalry, Scotland, operating since 1979 and described by its owner as the only
  Western vitamin C site [6]. **Its route, capacity and present status are OPEN**; a 2023 company
  restructuring refocusing vitamin C on Dalry was reported in the trade press, which we did not
  read as a primary source.
- **Historical producers:** BASF, Roche, Merck and Takeda in Europe and Japan [5, §2] — the same
  four named in the European Commission's 2001 vitamins decision, which we did not read.
- **Largest sourced equipment scale, by route:** 10 m³ fermenters for the 2,5-DKG route
  [7, abstract]; for the aqueous chemical step, a 10-column simulated moving bed of 1.27 in × 30 in
  columns [9, Ex. 10] and a two-week continuous run at 65–75 mL/min [9, Ex. 12]. Both of the latter
  are the patentee's own pilot work, not a plant.

**Status: the route is in industrial use [5, §3.2], but its share of world output is OPEN, no
single plant has been tied to it with a capacity in this brief, and no tonnage figure survived
verification.**

## Health, safety and environment (separate from the balance)

- The product is a vitamin; the hazards belong to the plant, not the molecule.
- **The solvent route is the hazard.** Acetyl chloride, thionyl chloride and diphosgene [4] are
  water-reactive and, in the case of diphosgene, acutely toxic. Hot toluene and acetone with HCl
  need their own area classification. This is one more reason to prefer the aqueous route [9].
- **By-products of the lactonisation** include 2-furaldehyde and furylformic acid [9, description];
  the mother liquor is coloured and carries about 25–30 wt% non-volatile impurities of total solids
  [9, description]. Its outlet is **OPEN**.
- **Fermentation waste:** biomass filter cake and a high-BOD mother liquor. No load was sourced.
- No environmental concern of the 6PPD-quinone kind applies to this product; that concern belongs
  to [#1527](1527-rubber-chemicals.md) and is deliberately not restated here.

## Open items before a process folder is started

| Gap | What is needed |
| --- | --- |
| Chemical step | An isolated yield for the **aqueous** lactonisation. Without it the only closeable balance is the solvent one, which no modern plant is known to run |
| Solvent and acid recovery | Recovery rates for toluene, acetone and chloride, or a decision to drop the solvent route |
| Broth titre and volume | A plant or pilot titre for 2-KGA, as the free acid or the calcium salt. This single number drives the energy |
| Oxygen transfer | Air rate and transfer efficiency of both fermenters |
| Media | Industrial medium composition and its own upstream burden |
| Recovery train | Which of ion exchange, electrodialysis and crystallisation an industrial line uses, and the recovery of each |
| Purification | Crude-to-grade recrystallisation loss and the product specification |
| Utilities | Steam, electricity, cooling and refrigeration, metered. All are ASSUMED in `lci/open` today |
| Deployment | One named plant with a capacity, for either route. Every tonnage figure in this field remains **OPEN** after this pass |
| Reichstein | Whether Dalry runs it, and a defensible overall yield to replace the contradictory 15–18 % |

**Value to the library without a folder.** The brief adds a sourced reaction chain, a sourced
isolated yield for one chemical step, and the broth volume that will govern the energy. It is
**not** a basis for changing `ascorbic-acid-sorbitol-two-step-fermentation` in `lci/open`: as
[the recovery comparison](#what-the-recovery-does-to-the-feed) shows, the sourced reaction yields
plus the one cited recovery figure land within 11 % of that activity's ASSUMED 0.65, and the
purification loss that would close the gap is OPEN. Its energy figures stay ASSUMED either way. Any
change to that activity needs the recovery train measured first, and its own issue.

**Recommended priority: keep at P3.** The product is real, the route is in industrial use and the
stoichiometry is firm, but no plant capacity and no route share survived verification, every utility and every recovery
rate is OPEN, and the one step that would be modelled as chemistry rather than biology has no
sourced isolated yield for the route a new plant would actually use. The useful next step is
sourcing the recovery train and one plant capacity, not a process folder and not an `lci/open` edit.

## Source register

Pages were read on 2026-12-31. Facts are restated in our own words; no text, table or figure is
reproduced, and no licensed database was used.

| Key | Source | What was read | Reuse basis |
| --- | --- | --- | --- |
| 1 | Kirk-Othmer Encyclopedia of Chemical Technology, "Antiaging Agents" (Cottam, 2003), [doi:10.1002/0471238961.0114200910151212.a01.pub2](https://doi.org/10.1002/0471238961.0114200910151212.a01.pub2), and its first edition "Antiaging Agent" (Jolley and Cottam, 2000), [doi:10.1002/0471238961.0114200910151212.a01](https://doi.org/10.1002/0471238961.0114200910151212.a01) | **Crossref metadata only** (title, authors, year, abstract). **The chapters are unread.** No value here comes from them | Copyrighted; metadata via the Crossref API, used to read the title's field |
| 2 | Pullar, Carr and Vissers (2017), *The Roles of Vitamin C in Skin Health*, Nutrients 9(8):866, [PMC5579659](https://pmc.ncbi.nlm.nih.gov/articles/PMC5579659) | Abstract and summary statements on collagen synthesis, UV photodamage and lower vitamin C in aged skin. Full text **not read** | Open-access article; qualitative facts cited |
| 3 | *In re Vitamin C Antitrust Litigation*, US District Court E.D.N.Y. (2008), 584 F. Supp. 2d 546 | **Nothing. The opinion could not be read** (see Not reached), so **no figure from it is used**: the capacity and world-share numbers an earlier draft took from search-result summaries are withdrawn and the tonnage is **OPEN** | US court record; not used |
| 4 | Merck Patent GmbH, [US 5,744,618 A](https://patents.google.com/patent/US5744618A/en) (1998), lactonisation of 2-keto-L-gulonic acid | Description and Examples 1–4 and the comparative example | Patent note |
| 5 | Tucaliuc, Cîșlaru, Kloetzer and Blaga (2022), *Strain Development, Substrate Utilization, and Downstream Purification of Vitamin C*, Processes 10(8):1595, [doi:10.3390/pr10081595](https://doi.org/10.3390/pr10081595) | Sections 1, 2, 3.1–3.3 and the first part of section 4, read as page text (both the article URL and its `/htm` view stop in section 4, at about 40,000 of 97,000 characters). **Tables 1 and 2, the conclusions, the later part of section 4 and the reference list are unread**, and nothing from them is used; the PDF on the publisher's CDN returned compressed streams with no readable body text. Two consequences: the review's conclusions cannot be used to attribute a share of production to a route, and §3.1 ("current industrial methods … are based on" the Reichstein process) stands unreconciled against §3.2 ("the preferred process applied for the industrial-scale production"). Its §2 share of more than 80 % is for **Chinese manufacturers** and names no route. The Figure 5 step yields are used only to show the contradiction noted above | MDPI open access (the journal publishes under CC BY 4.0; **the licence line is not in the page text we could read**). Facts cited, nothing reproduced |
| 6 | dsm-firmenich, [Committing to quality and sustainability with Quali-C](https://www.dsm-firmenich.com/en/businesses/health-nutrition-care/news/talking-nutrition/committing-to-quality-and-sustainability-with-quali-c.html) | The Dalry site's "only Western producer" claim and its 1979 start, from the page summary. The page itself was **not fetched directly** | Company statement, copyrighted; two facts cited, both marked as the company's own claim |
| 7 | Sonoyama *et al.* (1982), *Production of 2-keto-L-gulonic acid from D-glucose by two-stage fermentation*, Appl. Environ. Microbiol. 43(5):1064–1069, [PMC244186](https://pmc.ncbi.nlm.nih.gov/articles/PMC244186) | **Abstract only**: organisms, 328.6 and 106.3 mg/mL, 94.5 % and 84.6 % yields, 10 m³ fermenters, 26 h and ~50 h stages. The body pages are page images and were not read | ASM copyright; numeric facts cited |
| 8 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) (`molecular_weight`, `simple_formula_parser`) | Molar masses only | MIT licence |
| 9 | Eastman Chemical Co., [US 6,610,863 B2](https://patents.google.com/patent/US6610863B2/en) (2003), continuous process for L-ascorbic acid | Read as page text to about 80,000 of 150,000 characters: the definitions and summary (feed concentrations, catalysts, 40–220 °C, 1–30 atm, per-pass conversion 5–80 % with a preferred 30–60 %, the ≥ 50/60/65 mol% yield targets, SMB ratios, named by-products, clarification) and **Examples 1, 3, 4, 5, 6, 7, 10, 11 and 12, which are the ones cited here**. **Examples 2, 8 and 9, Table 2 and the claims are unread and nothing from them is used**; a second SMB run, a pilot reactor volume and an ascorbic-acid recovery above 90 wt% appeared only in an automatic summary of the unread part and are **withdrawn** | Patent note |

**Patent note.** Per the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites), US
patent text is typically not under copyright unless it carries a notice under 37 CFR 1.71(d). Only
single facts and numbers are used. Yields are the patentees' own laboratory or pilot claims, not
plant data, and validity was not checked.

**Not reached.** The scanned USPTO image copies of US 6,610,863 and US 6,197,977 have no text layer
and could not be read; the Google Patents text of the first was read instead, and US 6,197,977 was
not read at all. Three public copies of the 2008 E.D.N.Y. opinion (leagle.com and two Justia URLs)
answered 403 Forbidden, and the CourtListener search API answered 401, requiring credentials; those
refusals were taken as the answer and not retried behind anything else, so **source 3 contributes
nothing** and both the 82,000 t figure and the world capacity derived from it are withdrawn. The
European Commission's 2001 vitamins decision (2003/2/EC) was not opened either. **No tonnage figure
for world capacity or for any single named plant is sourced in this brief.**
