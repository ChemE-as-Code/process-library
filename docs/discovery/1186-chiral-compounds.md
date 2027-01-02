---
stage: design-brief/v1
issue: 1186
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: specialty chemicals
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# L-(−)-menthol by resolution of racemic menthyl benzoate

[Issue #1186](https://github.com/ChemE-as-Code/process-library/issues/1186) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed* ·
deployment of the selected route **unverified**

Numbers in parentheses point to the source register at the end, which gives each source's publisher,
licence or reuse status and whether numbers were taken from it. Every figure below is either
*calculated* from a cited figure, marked **ASSUMED** (our choice, not a sourced value) or marked
**OPEN** (not available to us). **No number here comes from an encyclopedia, a licensed database or a
source without an open reuse status**: the quantities are from granted US patents (1, 2, 3, 4, 5, 7, 11,
12), one US patent read for a single qualitative statement (6), the US EPA's Chemical Data Reporting
files (8) and the MIT-licensed `chemicals` package (9). Nothing is copied: every patent statement is
restated in our own words with a column or example locator.

## Why this brief exists, and what it selects

The Ullmann record on #1186 is a **methods chapter**, not a product chapter: it classifies the ways to
reach a single enantiomer (resolution of a racemate, chiral pool, stoichiometric auxiliaries,
asymmetric catalysis with metals, organocatalysis, enzymes) and names industrial examples without
giving balances. A library entry cannot be built from a classification, so this brief converts the
chapter into **one enantiopure product made at industrial scale, by one route, with a balance**.

**Selected product: L-(−)-menthol** (CAS 2216-51-5), the single enantiomer sold as crystals.
It is not a product the library already makes, and it does not duplicate the amino-acid briefs
[#1610](1610-aspartic-acid-alanine.md) and [#845](845-amino-acids-glutamate.md) or the alkaloid brief
[#837](837-quinine-cinchona.md). The library's one chiral-drug process, `ibuprofen-1`, makes the
**racemate** and is not a single-enantiomer process; this brief's scope is explicitly single-enantiomer
and does not overlap it.

**Selected route: resolution of the racemate** — racemic menthol is esterified with benzoic acid, the
racemic ester is resolved by seeded preferential crystallisation into the two enantiomers, each ester is
saponified, and the unwanted d-menthol is rearranged back to the racemate over a fixed bed and recycled.
The three stages come from three different granted patents (2, 1, 3); **the composite is ours**, not a
description of any one plant, and that is stated again at the balance.

**The product was chosen against one real competitor, not from a shortlist of names.** (S)-naproxen
was taken as far as reading its process patent, and it has the better *loop*: (12, Example 29,
col. 20–21) runs 2.0 kg of racemic naproxen with 2.54 kg of N-n-octyl-D-glucamine in methanol and
toluene, crystallises the diastereomeric salt, splits it with 300 g of potassium hydroxide, recovers
**2.42 kg (95.2 %) of the resolving agent** in two drops, isolates **838.0 g of the (S)-acid
(41.9 wt % of the charge, [α]D +66.6°)**, and racemises the mother liquors with 431 g of potassium
hydroxide at 130 °C under 30 psi for three hours to give **1,122 g (56.1 %)** of racemate for recycle —
**98.0 % of the charge accounted for** (*calculated*), with a true chiral resolving agent and a measured
recovery. It was **not** selected for one reason: **no openly licensed production volume for it could be
found**. The EPA CDR files (8) contain no naproxen row at all (searched by CASRN 22204-53-1 and by name
across every CSV in the 2024 archive: zero hits), because they report TSCA substances and a drug
substance is not one. A brief with a loop but no scale would fail the issue's own scope note, which asks
for the saleable product and its demonstrated deployment; L-menthol has a sourced tonnage band and a
named manufacturing site. (S)-metolachlor and sitagliptin were also named as candidates; **no source for
either was read for this brief, so nothing about them is asserted here.**

## Product and sold grade

| Property | Figure used | Source |
| --- | --- | --- |
| Substance | L-(−)-menthol, (1R,2S,5R)-5-methyl-2-(propan-2-yl)cyclohexan-1-ol, CAS 2216-51-5 | TSCA Inventory name and CASRN as printed in the CDR files (8) |
| Form | Crystals; the patent recrystallises its distilled menthol from an organic solvent and describes the crystals as large and clear (restated) | (2, col. 3, step (i)) |
| Melting point | **42–44 °C**, the figure the 1938 patent gives for its crystalline product and for US Pharmacopoeia menthol of that time. A modern patent gives **44 °C** for enantiomerically pure L-menthol, and **41 °C** for the racemate | (2, col. 1 and col. 3, step (i)); (7, Example 1); (3, col. 3) |
| Optical rotation | specific laevorotation **46–50°** (sodium D line) for the patent's product, against the synthetic menthols it was improving on, which it describes as only weakly laevorotatory or optically inactive (restated) | (2, col. 1) |
| Enantiomeric excess of the sold grade | **OPEN.** (1) reports only that the crystals and the menthol from them are optically pure and gives no ee. For scale: a 2011 hydrogenation patent on the *asymmetric* route reports product at **99.8 % ee** and 99.6 GC area % menthol | (1, col. 4 and col. 5); (7, Example 1 and its Table 1) |

The US Pharmacopoeia text itself is **not** reproduced or relied on here — it is not openly licensed; the
melting point and rotation above are the patent's own statements about its product. A current
commercial specification (assay, ee, residual solvent, isomer limits) is **OPEN**.

**Scale, from an open government file.** EPA's 2024 Chemical Data Reporting public files (8) put the
nationally aggregated production volume of CAS 2216-51-5 at **10,000,000 – <25,000,000 lb** in each of
2020, 2021, 2022 and 2023, i.e. **4,540–11,340 t/a** (*calculated* at the international pound,
0.453 592 37 kg). The dictionary that ships with those files states that a production volume is
domestically manufactured **plus** imported material, so this band is US supply, not US output. Of the
sites reporting that CASRN, exactly one reports the activity **Manufacture** — Symrise Inc.,
Goose Creek, South Carolina (volumes claimed confidential) — and the same site reports **Both**
(manufacture and import) for the racemate, CAS 89-78-1. Every other site reports Import only, among
them Takasago International Corporation, Harriman, New York, at **2,133,146 lb (2020)**, 942,563 (2021),
1,334,103 (2022) and 475,117 (2023), i.e. **968 t falling to 216 t** (*calculated*).
**CDR records no route**: that one US site manufactures both the racemate and the single enantiomer is
consistent with a resolution route there, but it is not evidence of one, and the issue's
"deployment unverified" line stands for the route selected below.

## Routes considered

A patent background in our sources divides the known menthol syntheses into exactly two families —
optical resolution of dl-menthol, and asymmetric synthesis through l-isopulegol (6, col. 1) — which is
the same split the encyclopedia chapter draws for chiral products generally.

| Route | Largest scale demonstrated in an openly usable source | What the source shows | Taken? |
| --- | --- | --- | --- |
| **Preferential (seeded) crystallisation of racemic menthyl benzoate, with racemisation of the unwanted enantiomer** | **Continuous**: ~15 kg/h *each* of d- and l-menthyl benzoate from a 500 L dissolver and two 250 L crystallisers (1, Example 2, col. 4–5) = **9.0 kg/h of l-menthol equivalent**, i.e. **72 t/a** at an **ASSUMED** 8,000 h/a (*calculated*; 79 t/a at 8,760 h). Batch: two 100 kg melts, ~6.5 kg of each ester per cycle (1, unnumbered example between Examples 2 and 4, col. 5). Racemisation of the d-isomer: **1,400 g/h** of d-menthol over 1.4 L of catalyst, still active after **7,000 h** (3, Example 1, col. 3–4) | A complete loop: every stage has charges, temperatures and a product mass, and the unwanted enantiomer has a demonstrated outlet | **Yes** |
| Asymmetric isomerisation of a geranyl/neryl amine over a rhodium–BINAP complex (the "Takasago" family), then cyclisation to l-isopulegol and hydrogenation | Batch: **334 g** of N,N-diethylgeranylamine per charge, the procedure repeated **25 times** on recycled catalyst (5, Application Example 1, col. 6–7). Hydrogenation of l-isopulegol: **24.5 g/h** continuous (7, Example 1) | Highest optical purity and a measured catalyst-reuse scheme, but the open examples are bench-scale and the cyclisation step's own charges are in a non-open primary source | No — kept as the comparison in "Catalyst metal on the asymmetric alternative" |
| Hydrogenation of thymol (or of another menthol-skeleton precursor) straight to the racemate | Continuous, 0.2–0.3 g of thymol per mL of catalyst per hour for **>1,000 h**; product **54–56 GC area %** d,l-menthol, 28–32 % d,l-neomenthol, no thymol left (4, Example 2, col. 5–6) | Makes the **racemate**, so it is a feed to the selected route, not a competitor to it | Upstream, outside the boundary |
| Kinetic resolution of a menthyl ester with a lipase | — | Named by the encyclopedia chapter as the enzymatic option for this product class. **No openly licensed source with charges, conversion or ee was read for this brief** | No, for lack of a usable source |
| Isolation from *Mentha* oils | — | (1, col. 1) states that at its filing date large-scale production of optically pure menthol had to start from natural material, whose quality and composition vary with origin (restated) | Out of scope: an agricultural and distillation chain, not a chiral-separation process |

## Functional unit and boundary

The functional unit is **1 t of crystalline L-menthol** leaving the recrystallisation and packing
station, at the grade in the table above.

| | Contents |
| --- | --- |
| **In** | Racemic menthol, **purchased**; benzoic acid; sodium hydroxide; sulfuric acid; hydrogen for the racemisation loop; petroleum spirit ("petrol" in (1)) and recrystallisation solvent, both as make-up; electricity, heat and refrigeration |
| **Inside** | Esterification of the racemate with benzoic acid; distillation to recover unreacted menthol and excess acid; seeded preferential crystallisation of the racemic ester into d- and l-menthyl benzoate with mother-liquor recirculation; saponification of **both** esters; acid wash, water wash and vacuum distillation of the freed menthol; recrystallisation and packing of the L-menthol; **racemisation of the d-menthol over a fixed bed under hydrogen, with the off-isomers recycled** |
| **Out** | 1 t of L-menthol; water of esterification (with entrained organics); the spent saponification liquor carrying the benzoate; hydrocarbon by-products of the racemisation; wash water; heavy ends and menthone-type by-products (quantity **OPEN**) |
| **Outside** | **Manufacture of the racemate.** It is bought at the gate. The nearest sourced upstream is the continuous thymol hydrogenation of (4), which yields a 54–56 % menthol crude at equilibrium; no library entry makes it. Also benzoic acid, caustic, acid and solvent manufacture, hydrogen supply, the racemisation catalyst, wastewater treatment, packaging and distribution |

Two choices define this boundary and both are deliberate:

- **The racemate is purchased, the racemisation is inside.** Buying the racemate keeps the brief about
  the chiral separation. Keeping racemisation inside is what makes the unwanted enantiomer a *recycle*
  rather than a *co-product*, and it is the step the encyclopedia chapter names as the thing that makes
  a resolution competitive.
- **Both esters are saponified inside**, because the d-menthol has to be liberated before it can be
  racemised. Per tonne of product this doubles the caustic and the benzoate throughput, and that is the
  single largest consequence of choosing a resolution over an asymmetric synthesis.

## Material balance per tonne of L-menthol

**What this balance is.** A screening balance for the composite route, at steady state, with the
d-isomer recycled to extinction. The stage data come from three patents of different decades and
companies — (2) for the esterification and the saponification, (1) for the resolution, (3) for the
racemisation — and **no source describes the whole chain**. One borrowing needs stating plainly: (2) is
not a resolution patent. It starts from hydrogenated isopulegol, i.e. from an already laevorotatory
crude, and its benzoate crystallisation separates the high-melting ester fraction from the other
*diastereomers*, not one enantiomer from the other. **Only its esterification, saponification, washing,
distillation and recrystallisation steps are used here**; its separation step is replaced by the
enantiomer separation of (1). Molar masses are computed from the atomic
masses in `chemicals` 1.5.2 (9): menthol 156.265, benzoic acid 122.121, menthyl benzoate 260.371,
NaOH 39.997, sodium benzoate 144.103, H₂SO₄ 98.078, Na₂SO₄ 142.042, water 18.015 g/mol.

One tonne of L-menthol is **6.399 kmol** (*calculated*). Because the d-half is recycled, **2 t of
racemic menthol are esterified and saponified per tonne of product** (12.799 kmol), which fixes every
reagent line below.

| Stream | kg per t of product | Basis |
| --- | ---: | --- |
| Fresh racemic menthol, purchased | 1,009 | 1,000 kg replaces the product, 9.3 kg replaces what the racemisation destroys (*calculated* below) |
| Benzoic acid, net consumption (bound into the ester) | 1,563 | *calculated*: 12.799 kmol × 122.121. Net consumption only; the **gross charge** to the esterifier is larger and is worked out under "The benzoate account" below — **2,149–2,540 kg**, because (2, col. 2, step (b)) takes 110–130 % of theory **on the menthol actually charged**, which at 80 % per-pass conversion is 2,500 kg and not 2,000 kg. The excess is recovered by distillation (step (c)) and recharged, so it does not cross the boundary |
| Sodium hydroxide solution, 15 wt %, at 110 % of theory | 3,754 | *calculated* from (2, col. 3, step (f)), which prescribes about 110 % of the theoretical caustic **as a 15 % aqueous solution** and warns that stronger liquor crystallises sodium benzoate on cooling: 563 kg NaOH in 3,191 kg water |
| Sulfuric acid, for the free alkali only | 63 | *calculated*: the 10 % caustic excess, 1.280 kmol, needs 0.640 kmol of H₂SO₄. (2, col. 3, step (g)) washes the menthol with a small amount of dilute sulfuric acid but gives no quantity; **the benzoate-bound alkali is not free and is not counted here** |
| Hydrogen, net | 0.12 | *calculated* for the hydrogenolysis case below; the loop circulates far more (3, Example 1: 10 standard m³/h against 1.4 kg/h of menthol) |
| Petroleum spirit and recrystallisation solvent, make-up | **OPEN** | Both are recirculated; no source gives a loss |
| **Total in** | **6,389** | |
| L-menthol | 1,000 | |
| Water of esterification | 231 | *calculated*: 12.799 kmol × 18.015. (2, col. 2, step (b)) condenses this water together with a little entrained oil, and uses the amount collected to follow the reaction, so **the condensate is not pure water** and its organic content is **OPEN** |
| Spent saponification liquor | 5,149 | *calculated*: 1,844 kg sodium benzoate, 91 kg sodium sulfate, 3,214 kg water |
| Hydrocarbon by-products of the racemisation | 8.4 | *calculated* below from the ≤0.5 wt % limit stated in (3, col. 3) |
| Water from the same by-product formation | 1.1 | *calculated*, **ASSUMED** stoichiometry (menthol → *p*-menthane + H₂O) |
| Heavy ends, menthone-type by-products, mechanical losses | **OPEN** | (4, col. 1) names menthones, menthenes and menthanes as by-products of this chemistry; (2) distils and recrystallises but reports no loss |
| **Total out** | **6,389** | |

**Open residual: −0.0 kg/t** (in minus out, *calculated* from the unrounded figures). That is not a
check: the liquor line and the fresh-menthol line are both obtained from the stoichiometry, so the
table closes by construction. The real loss terms — crystallisation mother-liquor carry-over,
distillation residues, filter cake — are **OPEN**, and their absence is why the fresh-menthol demand
above should be read as a floor on purchases, not as a plant figure.

### Where the unwanted enantiomer goes

It is **recycled, not sold and not discarded**. Per tonne of product the resolution hands over
**1,666 kg of d-menthyl benzoate** (*calculated*: 6.399 kmol × 260.371), which saponifies to
**1,000 kg of d-menthol**. That stream goes to the fixed-bed rearrangement of (3):

- Conditions from (3, Example 1, col. 3–4): 1.4 L of tablets of nickel (54 wt %), manganese (15 %) and
  barium (1.5 %) (hydr)oxides in a 45 mm × 1 m high-pressure tube; **300 bar hydrogen**; d-menthol of
  99.9 wt % purity fed at **1,400 g/h**, preheated to 290 °C; weight hourly space velocity
  **1.0 kg per litre of catalyst per hour**; still highly active after **7,000 h**.
- The rearrangement is an equilibration, not a clean inversion. (3, col. 3) states the equilibrium lies
  at **59.8 %** menthol and that unusable by-products such as hydrocarbons stay below **0.5 wt %**;
  independently, (4, col. 1) gives the equilibrium as about **6 : 3 : 1 : 0.2 by weight** of d,l-menthol,
  d,l-neomenthol, d,l-isomenthol and d,l-neoisomenthol, i.e. **58.8 % menthol** (*calculated*). The two
  figures agree to about one point.
- With the three off-isomers distilled out and returned (which is what (3, col. 3) describes, the first
  distillate fraction and the bottoms going back to the reactor) and **ASSUMED** recycled to extinction,
  the reactor throughput per tonne of product is **1,672 kg** (*calculated*: 1,000 / 0.598), of which
  **672 kg is recirculated off-isomer**.
- By-product formation at the ≤0.5 wt % limit is then **≤8.4 kg per tonne of product** (*calculated* on
  that throughput). Taking the by-product as *p*-menthane (**ASSUMED**; (4, col. 1) names menthanes
  among them but no source we read speciates this stream), 8.4 kg of it consumes **9.3 kg of menthol**
  and **0.12 kg of hydrogen** and makes **1.1 kg of water** (*calculated*). This is the only sourced
  loss term in the whole balance, and it is an upper bound on *that* term only.
- Scaled to the 72 t/a of the continuous resolution example, the rearrangement reactor would pass
  **15.0 kg/h** and, at the patent's own space velocity, hold about **15 L of catalyst** (*calculated*;
  the patent's own 1.4 L bed at 1.4 kg/h is the same ratio). Catalyst consumption per tonne is **OPEN**:
  (3, col. 3) claims operating lives of 20,000–25,000 h but reports no replacement or metal loss.

**What is not known about this loop**: the per-pass menthol yield is an equilibrium figure, not a
measured recycle; the separation of menthol from neomenthol by distillation is asserted in (3) and not
quantified anywhere we read; and no source gives the d-menthol inventory held in the loop. A real plant
could also *sell* d-menthol or the off-isomers instead of recycling them, which would change the
functional unit's allocation entirely. That option is **OPEN**.

### The benzoate account

Benzoic acid is **not** a chiral resolving agent — this route resolves a conglomerate by seeding, so
there is no chiral auxiliary and no diastereomeric salt. (1, col. 1) describes the older alternative,
fractional crystallisation of salts of optically active amines (cinchonine, brucine, strychnine,
ephedrine) with menthyl hydrogen phthalate or succinate, and gives two reasons against it: the bases
are hard to prepare, and they must be removed with great care because the menthol goes into food and
body-care products (restated). Benzoic acid here is an **achiral derivatising agent**: it exists only to
turn an oil that will not resolve into a crystalline ester that will. Its account is nevertheless the
largest reagent flow in the brief, and it has **two cases**, because no source we read says what is done
with the benzoate after saponification.

| | **Case A — once-through benzoate** (what (2) describes) | **Case B — acidulation and recycle** (**ASSUMED**; no source read) |
| --- | ---: | ---: |
| Benzoic acid bought, kg/t | 1,563 | make-up only = losses, **OPEN** |
| Sulfuric acid, kg/t | 63 (free alkali only) | 690 (*calculated*: 7.040 kmol, free alkali plus all the benzoate) |
| Benzoic acid recovered, kg/t | 0 | 1,563 (*calculated*, at an **ASSUMED** quantitative springing) |
| Sodium benzoate leaving, kg/t | 1,844 | 0 |
| Sodium sulfate leaving, kg/t | 91 | 1,000 (*calculated*) |
| Aqueous effluent, kg/t | 5,149 | same order; the water is unchanged and the salt is exchanged |

Case A is the balance table above. Case B is the obvious industrial variant and is **not** in any source
we read, so neither its acid demand nor its recovery is evidence of anything; it is shown to make the
size of the exchange visible — **about 1.6 t of benzoate per tonne of product has to be either bought
and discharged or sprung and recycled**, and the choice moves roughly a tonne of sodium salt per tonne
of menthol either way. The esterification's *excess* acid is a third, separate recycle that (2, col. 2,
step (c)) does describe: unreacted menthol and excess benzoic acid are taken off by fractional
distillation and used on the next batch.

For scale, a resolution that *does* report its agent recovery puts it at **95.2 %** of the charge, in
two drops from a 2.0 kg run (12, Example 29, col. 20). Nothing of that kind exists for the benzoate here,
which is why the two cases above are presented as cases and not as a recovery figure.

The esterification itself is deliberately incomplete. (2, col. 2, step (b)) heats the crude menthol with
110–130 % of the theoretical benzoic acid at **190–210 °C for 16–24 h** and stops at about **80 %
completion**, which it describes as as far as the reaction can practically be taken (restated). At that
per-pass conversion and with the unreacted menthol recycled, **2,500 kg of menthol passes through the esterifier per tonne
of product** (*calculated*: 2,000 / 0.80). The 20 % that goes round again is an inventory and a heat
load, not a loss.

**The gross benzoic-acid charge follows from that conversion, and is not 110–130 % of the net
consumption.** The patent's excess is specified against the menthol in the pot, so the theoretical acid
for one pass is **1,954 kg** (*calculated*: 2,500 / 156.265 = 15.998 kmol × 122.121), and the charge at
110–130 % of it is:

| | kg per t of product | Basis |
| --- | ---: | --- |
| Menthol charged per pass (net 2,000 kg at 80 % per-pass conversion) | 2,500 | *calculated*: 2,000 / 0.80 |
| Benzoic acid, theory on the charged menthol | 1,954 | *calculated*: 15.998 kmol × 122.121 |
| **Benzoic acid, gross charge at 110–130 % of theory** | **2,149–2,540** | *calculated* from (2, col. 2, step (b)) |
| Benzoic acid bound into the ester (net consumption) | 1,563 | *calculated*: 12.799 kmol × 122.121 |
| Excess acid recovered by distillation and recharged | 586–977 | *calculated*: gross charge minus net consumption |

Only the **1,563 kg** crosses the boundary and appears in the balance table; the **586–977 kg** of
excess is a recycle, not a purchase, and (2, col. 2, step (c)) is explicit that the unreacted menthol
and the excess acid are taken off together by fractional distillation and used on the next batch. The
distinction matters for the *equipment*, not the gate: the esterifier and its column see up to **2,540 kg
of acid and 2,500 kg of menthol per tonne of product**, about **1.6 times** the net reagent lines. Any
acid actually lost from that loop (to the condensed water of reaction, to the heavy ends, to the
benzoate liquor as an un-saponified residue) would be a purchase on top of the 1,563 kg and is **OPEN**:
no source we read reports a recovery on this recycle, and the 95.2 % quoted above is a different
patent's figure for a different agent.

### Resolution yield: the gross figure, and what the missing ee does to it

The issue asks for the resolution's yield both gross and corrected for enantiomeric excess. The gross
figure can be calculated from (1); **the correction cannot be evaluated, because the ee is OPEN**, so it
is given below as a formula with a sensitivity, and not as a number.

**Gross.** Per tonne of product the resolution must deliver **3,332 kg of resolved ester** (*calculated*:
2 × 6.399 kmol × 260.371), i.e. 1,666 kg of each hand. Measured against the charge in front of it,
(1, Example 1) crystallises **38 kg of ester (19 + 19) from a charge of about 350 kg (a small part of it left undissolved) in one 1 h pass =
10.9 % per pass gross**, or **8.0 % net** of the 28 kg that is not held back as seed (*calculated*). That
per-pass figure is **not** a yield loss: the mother liquor is reheated and resaturated against a solid
heel, so the ester that did not crystallise stays in the loop. Measured against the **fresh** racemic
ester instead, the recipe gives **28 kg of resolved ester per 28 kg of make-up = 100 % gross yield**
(*calculated*) — and that is a **closure by construction, not a measurement**: the patent chose the
make-up to match its own net make, and no source we read weighs what leaves the loop as purge, adhering
liquor or filter cake. **119 cycles** (batch) or **111 h** of the continuous unit per tonne follow from
this 100 % figure, so both are **floors**.

**ee-corrected.** Write *e* for the enantiomeric excess of the harvested crystals, as a fraction. A mass
*G* of l-crystals at excess *e* contains *G*(1 + *e*)/2 of l-ester and *G*(1 − *e*)/2 of d-ester, so its
enantiopure-equivalent content is **G·e**, and the ester the resolution must make rises to **3,332 / e
kg per tonne**. The off-enantiomer that comes with it does not vanish: it either **lowers the sold
grade's ee to e**, or it is rejected at the final recrystallisation and **returns to the racemisation
loop**, adding to the 1,000 kg/t of d-menthol already circulating there.

| Crystal ee | Resolved ester needed, kg/t | Batch cycles | Continuous hours | d-menthol carried into the l-stream, kg/t |
| --- | ---: | ---: | ---: | ---: |
| **Sourced value** | — | — | — | — |
| *(1) reports only "optically pure"* | **OPEN** | **OPEN** | **OPEN** | **OPEN** |
| **Illustrations only, all ASSUMED** | | | | |
| 100 % (the floor used above) | 3,332 | 119 | 111 | 0 |
| 99 % | 3,366 | 121 | 112 | 5.1 |
| 98 % | 3,400 | 122 | 113 | 10.2 |
| 95 % | 3,508 | 126 | 117 | 26.3 |

All four rows are *calculated* from the formula above (the d-menthol column as
*G*(1 − *e*)/2 × 156.265 / 260.371, cycles rounded up to a whole cycle); **none of the three ee values is
sourced**, and they are shown only to size the effect. Two things follow even without the measurement.
First, the effect on **capacity is second-order**: five points of ee cost about **6 % more crystalliser
time**. Second, the effect on **grade is first-order**: at 95 % ee the l-stream carries 26 kg of
d-menthol per tonne, which is either in the product or in the recycle, and the brief's whole claim to a
single-enantiomer product rests on which. Recycling it is nearly free in mass terms — at the ≤0.5 wt %
by-product limit of (3) the extra racemisation throughput destroys about **0.1 kg of menthol per tonne at
98 % ee and 0.2 kg at 95 %** (*calculated* on the 9.3 kg of menthol lost per 1,672 kg of rearranger
throughput derived above) — but it only works if the recrystallisation of (2, col. 3, step (i)) actually rejects the
d-isomer, and **no source we read reports an ee across that step either**.

Three ee measurements would close this: on the harvested crystals, on the mother liquor and on the
finished menthol. We have none of them, which is why the balance table runs on the 100 % row and why
point 4 of "Open points" keeps the ee as the first thing an engineering model would have to obtain.

### Solvent inventory, recirculation and why no recovery duty is quoted

The resolution does not distil its solvent at all, and that is its chief utility advantage.
(1, Examples 1 and 2) keeps the petroleum spirit in a closed loop: saturated solution is warmed by
about 2 °C to dissolve stray seeds, cooled 1–3 °C below saturation, seeded, and the mother liquor is
reheated and returned to the dissolver to be resaturated against a solid heel of racemic ester.

| Quantity | Figure | Basis |
| --- | --- | --- |
| Batch charge (1, Example 1, col. 4) | **220 L of petrol, measured before any ester is dissolved in it**; **about 350 kg** of racemic ester stirred in at +3 °C until a small residue stays undissolved; the solution split in two, cooled to 0 °C, **5 kg** of seed of each enantiomer, 1 h, **~19 kg of each ester** centrifuged off and washed with cold petrol | 5 kg of each is held back as the next seed, so the **net** make is 14 kg of each, 28 kg a cycle — and the patent replenishes the dissolver with **28 kg** of fresh racemic ester, so the recipe's own make-up closes against its own net yield (*calculated*). The **volume of the saturated solution** is **OPEN**: it is larger than 220 L by whatever the dissolved ester adds, and (1) gives neither that volume nor a density |
| Cycles per tonne of product | **119** (*calculated*: 3,332 kg of ester needed / 28 kg a cycle) | The same petrol is resaturated and reused each cycle, so the cycle count is not a solvent consumption. Nothing says the 119 cycles are 119 batches of one vessel rather than fewer, larger ones |
| Saturated solution circulated by the batch route, per tonne of product | **OPEN** | It is 119 times the solution volume of one cycle, and that volume is **OPEN** (row above). Multiplying the cycles by 220 L would count petrol alone and is **not** a solution throughput, so no figure is given |
| Petrol inventory of the batch route | **220 L** charged at the start (1, Example 1), for a plant of that one batch size | Excludes the wash petrol and any spare or stored solvent, both **OPEN**; the make-up that replaces losses is **OPEN** |
| Continuous unit, flows (1, Example 2, col. 4–5) | Two streams of **250 L/h** of solution warmed +3 → +5 °C, cooled to 0 °C and fed to the two crystallisers; **190 L/h** of solution drawn back off each so that the suspension builds; **60 L** of suspension taken about hourly from each; seed loading **200–300 g per litre of solvent**; product **~15 kg/h of each ester** | Per tonne of product: **111 h** of operation and **55,500 L of saturated solution pumped out of the dissolver** (*calculated*: 111 h × 500 L/h). Here the patent's pump rates are for the **solution itself**, so this throughput does not rest on the batch charge. It is not a solvent consumption, and the petrol contained in it is **OPEN** |
| Continuous unit, nominal vessel capacity (1, col. 3 and Example 2) | One **500 L** dissolver and two **250 L** crystallisers, **1,000 L in total** (*calculated*) | **Equipment size, not contents.** (1) states no fill level for any of the three |
| Continuous unit, actual liquid and solvent inventory | **OPEN**, both | The **liquid** hold-up differs from 1,000 L in both directions: headspace, the undissolved ester in the dissolver and the crystals in the crystallisers reduce it, while the filters, heat exchangers, pipework, measuring vessels and centrifuges add to it. With hourly draw-off each crystalliser's contents also rise and fall by about 60 L (*calculated*: 250 − 190 L/h over 1 h). The **petrol** inventory is smaller again than the liquid, because the liquid is a concentrated ester solution of unstated composition by volume |
| Continuous unit, passes round the loop per tonne of product | **OPEN**; about **55 turnovers of the nominal vessel capacity** (*calculated*: 55,500 / 1,000) | The 55 is a **ratio to equipment size**. It equals the number of passes made by the liquid only if the actual liquid hold-up is 1,000 L (**ASSUMED**, for illustration); otherwise the passes are 55,500 L divided by the actual hold-up in litres. As that hold-up may lie on either side of 1,000 L, 55 is **neither an upper nor a lower bound** |
| Seed inventory (1, Example 1 and Example 2) | Batch: **5 kg of each enantiomer** per 220 L of petrol charged. Continuous: **50–75 kg per crystalliser** (*calculated*: 200–300 g/L × 250 L), **a working inventory, not a consumption** | Three qualifications, all of them ours. (a) The patent states the loading **per litre of solvent**; we have applied it to the crystalliser's 250 L, which is a **nominal vessel capacity**, so equating the two is **ASSUMED** and makes 50–75 kg an **upper bound** — the solvent in a 250 L vessel that also holds crystals, dissolved ester and possibly headspace is less than 250 L. (b) The seed is **the product's own crystals**: in Example 1, 5 kg of the 19 kg harvested is held back for the next cycle, so after a single start-up charge the inventory is self-sustaining and appears in no input line; only the **first fill — 50–75 kg of each hand, 100–150 kg in total across the two crystallisers** (*calculated*, continuous case) — has to come from somewhere, and (1) does not say from where. (c) Whether 200–300 g/L is the steady suspension density or only the initial seeding density is **not stated**; no crystal size, habit or solid density is given anywhere in (1), so this is a mass inventory and not a solids volume fraction |
| Wash solvent, and losses | **OPEN** | The crystals are washed with cold petrol (1, Examples 1 and 2) and, in the melt variant, with cold methanol (1, unnumbered example, col. 5). No source gives a wash ratio, an adhering-liquor figure or a solvent loss |
| Recrystallisation of the finished menthol | **OPEN** | (2, col. 3, step (i)) dissolves the distilled menthol in alcohol, toluene, benzene or solvent naphtha and recrystallises it, with no quantity. If an alcohol is used, its recovery column tops out at an alcohol–water azeotrope and not at pure solvent, so the distillate — and therefore the duty — is larger than the solvent recovered; we have read no openly licensed azeotrope composition, so **no recovery duty is given**, rather than an invented one |

Refrigeration is the utility this route buys instead of distillation: the continuous example holds two
vessels of 250 L nominal capacity at 0 °C and swings 500 L/h of saturated solution through a ±2–5 K loop (1, Example 2). The duty is **OPEN** —
"petrol" is an undefined light cut, and no density, heat capacity or heat of crystallisation for it or
for the ester is in any source we read.

### One worked heat duty: the saponification

An estimate, not a design. (2, col. 3, step (f)) saponifies in a stirred autoclave at **180–220 °C** and
**120–300 psi** (8.3–20.7 bar), complete in 1.5–3 h at about 200 °C and 200 psi. Per tonne of product
both esters go through it: 3,332 kg of ester and 3,754 kg of 15 % caustic, heated from an **ASSUMED**
20 °C to 200 °C.

| Input | Value | How obtained |
| --- | ---: | --- |
| Mean isobaric heat capacity of water, 20–200 °C at 20 bar | 4.268 kJ/(kg·K) | *calculated* (9): mean of `chemicals.iapws.iapws95_properties(T, 2.0e6)` isobaric *C*ₚ at 293.15 K to 473.15 K in 20 K steps (4,178.2 → 4,493.2 J/(kg·K)); the method is IAPWS-95, not a handbook correlation |
| Heat capacity of the caustic solution | taken as that of water | **ASSUMED**; the dissolved NaOH lowers it, so this overstates the duty |
| Heat capacity of menthyl benzoate | 1.9 kJ/(kg·K) | **ASSUMED**; no measured value is in our sources. The 1.6–2.2 band below is the sensitivity |
| Heat of reaction, heat of mixing, autoclave losses, cooling-down duty, heat recovery | — | **OPEN** |

Sensible heat = (3,754 × 4.268 + 3,332 × *c*ₚ,org) × 180 K = **4.0 GJ per tonne of product**
(*calculated*; **3.8–4.2 GJ/t** across the assumed 1.6–2.2 kJ/(kg·K)). The esterification's own duty —
2,500 kg of menthol and up to 2,540 kg of benzoic acid held at 190–210 °C for 16–24 h, plus 231 kg of
water taken overhead — and the vacuum distillation at about 10 mmHg (2, col. 3, step (h)) are **OPEN**
for want of heat capacities and a column specification. Electricity for the centrifuges, pumps and the
refrigeration plant is **OPEN**.

## Catalyst metal on the asymmetric alternative

For the comparison route, the metal account is the thing a model needs, and one patent states it
directly. (5, col. 4) says the allylamine is isomerised at a molar ratio of amine to rhodium complex of
**6,000 : 1 to 8,000 : 1**; that in the following reactions the complex need only be **supplemented by
7–8 wt % of the first charge**; and that by repeating this, an amount of allylamine about **130,000
times** that of the complex can be isomerised. (5, Application Example 1, col. 6–7) is the procedure
behind that claim: 334 g of N,N-diethylgeranylamine per charge with 0.2 mmol of the complex in 200 mL
of tetrahydrofuran at 100 °C for 15 h; the enamine distilled off; the residue washed twice with 10 mL
of n-heptane, the catalyst taken up in 200 mL of fresh solvent and returned with 0.014 mmol of fresh
complex and the next 334 g of amine; the sequence repeated 25 times.

- At that cumulative ceiling, and **ASSUMED** that every mole of amine ends as a mole of menthol, a
  tonne of L-menthol needs **0.049 mol, i.e. 5.1 g, of rhodium** (*calculated*: 6.399 kmol / 130,000,
  × 102.906 g/mol from (9)). Every real loss downstream — the cyclisation, the crystallisation that
  removes the wrong diastereomers, the hydrogenation — raises it, so **5.1 g/t is a floor, not an
  estimate**, and it holds only if the patent's cumulative claim is reached in practice.
- **Rhodium loss per tonne is OPEN.** No patent we read reports a metal assay on a purge, a leach figure
  or a recovery. The 7–8 wt % make-up per pass is a quantity added, not a quantity measured as lost.
- The ligand is as much of the cost as the metal and is not accounted here at all: (5) prepares its
  p-tolyl-BINAP by resolving a racemic phosphine oxide with dibenzoyl tartrate (col. 4), so the
  asymmetric route carries a classical resolution *inside its own catalyst synthesis*.
- The second metal, zinc, is also **OPEN**: (6, col. 1) states that the zinc bromide cyclisation of
  d-citronellal has already been put to practical use, and gives the l-isopulegol to other-isomer ratio
  as **94/6** (restated), but the charges behind that statement are in a Japanese application and a 1978
  journal paper, neither openly licensed, so no zinc loading is taken.
- The unwanted stereoisomers on this route leave at the isopulegol crystallisation, and the yield cost
  is visible: (11, Example 1) takes 500 g of 97.1 % pure, 97.5 % ee l-isopulegol with 1,500 mL of
  acetone at **−40 °C**, gets 367 g of crystals, and after distilling them on a 40-plate column
  **305 g** of 100 % pure, 100 % ee material. That is **61 % recovered** (*calculated*), with **27 % of
  the charge left in the cold mother liquor** and a further **12 % not recovered from the distillation**
  (*calculated*). What becomes of either stream is **OPEN**.

The comparison is therefore: the resolution route recycles its wrong isomer and pays in caustic,
benzoate and refrigeration; the asymmetric route pays in precious metal and in a deep-cold
crystallisation whose mother liquor carries off more than a quarter of the intermediate.

## Library crosswalk

| Library entry | Connection |
| --- | --- |
| `ibuprofen-1` | **Racemic**, by design. It is the library's only chiral-drug process and it makes the racemate, so it neither duplicates nor supplies this brief. If a single-enantiomer ibuprofen were ever added it would be a separate entry with its own resolution or asymmetric step |
| `benzoic-acid-1` | Candidate supplier of the 1.56 t/t of benzoic acid in case A, and of the make-up in case B |
| `chlor-alkali-1` | Candidate supplier of the 563 kg/t of sodium hydroxide, which arrives as a 15 % solution here |
| `sulfuric-acid-1` | 63 kg/t in case A, 690 kg/t in the acidulation case |
| `hydrogen-1` | The racemisation loop's make-up: tiny in net terms (0.12 kg/t *calculated*) but circulated at 10 standard m³/h per 1.4 kg/h of feed in (3) |
| `utility-wwtp`, `waste-incineration-1` | Destination of the 5.1 t/t of benzoate or sulfate liquor. Neither its organic load nor its treatability has been assessed here |
| [#1536 terpene chemicals from pinenes](1536-pinene-terpene-chemicals.md), [#1712 pine oil and terpineol](1712-pine-oil-terpineol.md) | Nearest terpene entries. Neither makes citronellal, isopulegol or menthol; #1536's myrcene chemistry is the entry point of the *asymmetric* route, not of this one |
| [#998 flavours and fragrances](998-flavours-fragrances.md) | Same product family and the same question of a published grade; it selects a natural oil, this brief a synthetic single enantiomer |
| [#932 cough remedies](932-cough-remedies.md) | A **consumer**: its syrup formulation doses menthol at 0.24 g per litre. A route from this brief to that one would need the grade question settled first |
| [#821 shoe polish](821-shoe-polish.md), [#1504 vitamin E](1504-vitamin-e.md), [#1523 hydrocarbon resins](1523-hydrocarbon-resins.md) | Mention menthol or terpene feeds in passing; no quantitative link |
| [#1610 L-aspartic acid and L-alanine](1610-aspartic-acid-alanine.md), [#845 amino acids](845-amino-acids-glutamate.md), [#837 quinine and cinchona](837-quinine-cinchona.md), [#1175 immobilised biocatalyst](1175-biocatalysis.md) | The library's other single-enantiomer briefs. #1175 is the enzymatic counterpart to the metal and crystallisation routes compared here; (1, col. 1) names cinchonine as a classical resolving agent, which is the chemical #837 covers |
| `lci/open/`, `lci/mappings.yaml` | No menthol, isopulegol, citronellal or menthyl benzoate entry, and no background for benzoic acid as a derivatising agent at this scale. **No LCI is proposed here** |
| `coverage.yaml` | Deliberately not edited: this brief opens no process and reserves no ID |

## Open points

**Keep P3, and do not open a process folder.** What is missing before an engineering model:

1. **A single-plant source.** Every number above comes from a stage patent; no source describes this
   chain end to end, and the three stages are 1938, 1976 and 1998 and from three companies. A modern
   plant may not esterify at 80 % conversion, may not use petroleum spirit, and may spring its benzoate.
2. **Losses.** The balance closes by construction and carries only one sourced loss term (the ≤0.5 wt %
   racemisation by-product). Mother-liquor carry-over, distillation residues, filter and centrifuge
   losses and the menthone-type by-products of the rearrangement are all **OPEN**, and together they set
   the real racemic-menthol demand above the 1,009 kg/t floor.
3. **The benzoate decision.** Case A against case B is a difference of about 690 kg/t of sulfuric acid
   and a tonne per tonne of sodium salt. Nothing we read settles it.
4. **The ee of the sold grade, and the resolution's own optical yield.** (1) reports the crystals and
   the menthol from them as optically pure and gives no measurement. Without an ee on the crystals, on
   the mother liquor and on the finished menthol, the resolution's selectivity — and therefore the real
   size of the racemisation loop — is unknown. "Resolution yield" above gives the gross figure
   (100 % on fresh ester, a closure by construction) and the ee-corrected figure as the formula
   3,332 / *e* kg of ester per tonne, with *e* **OPEN**; every ee in its sensitivity rows is **ASSUMED**.
   This is the one open point that changes what the product *is*, not merely what it costs.
5. **The off-isomer separation.** Menthol has to be separated from neomenthol, isomenthol and
   neoisomenthol by distillation after the rearrangement. (3) asserts it; no source we read gives a
   column, a reflux or a recovery.
6. **Utilities.** Refrigeration for the 0 °C crystallisers, the esterification and distillation duties,
   vacuum-pump work and electricity for the centrifuges are all **OPEN**; only the saponification
   sensible heat (≈4.0 GJ/t, *calculated* on two **ASSUMED** heat capacities) is quantified.
   **Solvent** is open too: the volume and composition of the saturated solution, the fill levels of
   the continuous unit's vessels, and so the liquid and petrol inventories, the batch route's solution
   throughput and the number of passes round the loop. A density of the saturated solution and a
   working volume for each vessel would settle these; the make-up needs a measured loss.
7. **Effluent.** About 5.1 t of aqueous liquor per tonne of product, carrying 1.8 t of sodium benzoate
   in case A. Its treatability, oxygen demand and the fate of the benzoate have not been assessed.
8. **Hazards. Not assessed.** No source here was read for safety data, and no statement in this brief
   should be read as one. The topics an assessment would have to cover, each taken from an operating
   condition or an inventory above and none of them characterised here: the saponification autoclave at
   180–220 °C and 8.3–20.7 bar (2, col. 3, step (f)); the rearrangement loop at 300 bar hydrogen over a
   reduced nickel catalyst (3, Example 1); the petroleum spirit held in stirred vessels at
   0 °C (1, Example 2), whose quantity is **OPEN**; hot caustic at 15 wt %; the esterifier at 190–210 °C; and the handling of a
   crystalline product that is ground, washed and packed. Whether any of these is severe is **OPEN**.

## Source register

Facts and numbers are used in our own form with their source. No table, figure or passage is
reproduced. Each entry states its reuse status and whether numbers were taken from it.

1. [US 3,943,181 A](https://patents.google.com/patent/US3943181A/en), *Separating optically pure d- and
   l-isomers of menthol, neomenthol and isomenthol*, J. Fleischer, K. Bauer and R. Hopp,
   Haarmann & Reimer GmbH, filed 3 September 1974 as a continuation of a February 1972 application
   (German priorities 27 February 1971 and 2 February 1972), granted 9 March 1976. Read from the
   patent-office facsimile at `patentimages.storage.googleapis.com/pdfs/US3943181.pdf`. Used: col. 1
   (the older amine-salt resolutions and their drawbacks; the natural-material state of the art),
   col. 3–4 (the continuous apparatus description), Example 1 at col. 4 (220 L of petrol, 350 kg, seeding, 19 kg,
   28 kg make-up), Example 2 at col. 4–5 (the continuous duties and 15 kg/h), and the unnumbered melt
   example at col. 5 (100 kg batches; its printed example number is lost in the scan, so it is cited by
   position between Examples 2 and 4). **Reuse: granted US patent.** USPTO's terms state that the text
   and drawings of a US patent are typically not subject to copyright, apart from any author's notice
   preserved under 37 CFR 1.71(d)–(e) or 1.84(s); none appears here. **Numbers taken.**
2. [US 2,120,131 A](https://patents.google.com/patent/US2120131A/en), *Process of making crystalline
   menthol*, M. Harris, assignor by mesne assignments to T. Swann, applied for 17 October 1936, patented
   7 June 1938. Read from
   `patentimages.storage.googleapis.com/pdfs/US2120131.pdf`. Used: col. 1 (melting point and rotation of
   the product and of the synthetic menthols it improves on), col. 2, steps (b)–(e) (benzoic acid at
   110–130 % of theory, 190–210 °C, 16–24 h, about 80 % completion, recovery of unreacted menthol and
   excess acid by fractional distillation, the condensed water as the measure of extent), col. 3,
   steps (f)–(i) (caustic at about 110 % of theory as a 15 % solution, 180–220 °C, 120–300 psi,
   1.5–3 h at 200 °C/200 psi, the sodium-benzoate crystallisation that limits the concentration, the
   dilute sulfuric acid wash, vacuum distillation at about 10 mmHg and recrystallisation from alcohol,
   toluene, benzene or solvent naphtha). **Reuse: granted US patent, as for (1). Numbers taken.**
3. [US 5,756,864 A](https://patents.google.com/patent/US5756864A/en), *Process for preparing
   d,l-menthol from d-menthol*, G. Darsow and G.-M. Petruck, Bayer AG, filed 10 May 1996 (German
   priority 17 May 1995), granted 26 May 1998. Read from
   `patentimages.storage.googleapis.com/pdfs/US5756864.pdf`. Used: col. 3 (at least a five-fold molar
   hydrogen excess; by-products below 0.5 wt %; the equilibrium at 59.8 %; recycle of the first
   distillate fraction and the bottoms; product at ≥99.9 wt % and melting at 41 °C; claimed catalyst
   lives of 20,000–25,000 h) and Example 1 at col. 3–4 (the 1.4 L Ni/Mn/Ba bed, 300 bar, 1,400 g/h,
   290 °C preheat, WHSV 1.0, still active at 7,000 h). The printed sentence giving the equilibrium reads
   "L-menthol" where its neighbours concern d,l-menthol; we use it only as the 59.8 % equilibrium figure
   and cross-check it against (4). **Reuse: granted US patent. Numbers taken.**
4. [US 5,300,706 A](https://patents.google.com/patent/US5300706A/en), *Process for the preparation of
   d,l-menthol*, O. Immel, G. Darsow and H.-J. Buysch, Bayer AG, filed 10 March 1993 (German priority 17 March 1992),
   granted 5 April 1994. Read from
   `patentimages.storage.googleapis.com/pdfs/US5300706.pdf`. Used: col. 1 (the equilibrium isomer ratio
   of about 6 : 3 : 1 : 0.2 by weight, reached regardless of starting material, and the menthone,
   menthene and menthane by-products) and Example 2 at col. 5–6 (continuous thymol hydrogenation at
   0.2–0.3 g per mL of catalyst per hour, 270 bar, GC composition 54–56 % d,l-menthol and 28–32 %
   d,l-neomenthol over more than 1,000 h, no thymol left). **Reuse: granted US patent. Numbers taken**
   (for the upstream racemate and the equilibrium cross-check only).
5. [US 4,604,474 A](https://patents.google.com/patent/US4604474A/en), *Rhodium-phosphine complex*,
   H. Kumobayashi and S. Akutagawa, Takasago Perfumery Co., filed 21 March 1985 (Japanese priority
   22 March 1984), granted 5 August 1986. Read from
   `patentimages.storage.googleapis.com/pdfs/US4604474.pdf`. Used: col. 4 (amine-to-complex ratio
   6,000–8,000 : 1, 7–8 wt % supplement per subsequent reaction, about 130,000 times cumulatively;
   also the dibenzoyl-tartrate resolution used to make the ligand) and Application Example 1 at
   col. 6–7 (334 g per charge, 0.2 mmol of complex, 200 mL of solvent, 100 °C, 15 h, the heptane wash
   and the 25 repetitions). **Reuse: granted US patent. Numbers taken.**
6. [US 6,774,269 B2](https://patents.google.com/patent/US6774269B2/en), *Process for producing
   isopulegol*, T. Iwata, Y. Okeda and Y. Hori, Takasago International Corp., filed 15 January 2002 (Japanese priority
   18 January 2001), granted 10 August 2004.
   Read from `patentimages.storage.googleapis.com/pdfs/US6774269.pdf`. Used: col. 1 only — that menthol
   syntheses divide into resolution of dl-menthol and asymmetric synthesis, and that the zinc bromide
   cyclisation of d-citronellal has been put to practical use at an l-isopulegol to other-isomer ratio
   of 94/6. **Reuse: granted US patent.** One ratio taken; no charge or yield from its examples is used.
7. [US 7,960,593 B2](https://patents.google.com/patent/US7960593B2/en), *Process for preparation of
   menthol by hydrogenation of isopulegol*, G. Gralla, G. Heydrich, E. J. Bergner and K. Ebel, BASF SE,
   granted 14 June 2011. Read from `patentimages.storage.googleapis.com/pdfs/US7960593.pdf`. Used:
   Example 1 and its Table 1 — L-menthol melting at 44 °C, obtained at 99.8 % ee and 99.6 GC area %
   from 99.8 % ee isopulegol at 40 bar, 597 g at 24.9 g/h. **Reuse: granted US patent. Numbers taken**
   (as the comparison grade only).
8. **US EPA, Toxic Substances Control Act Chemical Data Reporting, 2024 public database.** Files read:
   *2024 CDR Nationally Aggregated Production Volumes*, *2024 CDR Manufacture-Import Information* and
   the *2024 CDR Public Database Data Dictionary* (April 2026), from the zip archive at
   `www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip`. Used: the four annual
   national bands for CAS 2216-51-5, 89-78-1 and 1490-04-6; the ACTIVITY, SITE NAME and per-site import
   volumes quoted above; and the dictionary's overview statement that a production volume is
   domestically manufactured plus imported material, reported in pounds. **Reuse: a work of the US
   federal government, not under copyright. Numbers taken.** Volumes claimed confidential are printed as
   CBI in the files and are reported as such here.
9. `chemicals`, version 1.5.2, by Caleb Bell and contributors, the chemical-properties component of the
   Chemical Engineering Design Library
   ([github.com/CalebBell/chemicals](https://github.com/CalebBell/chemicals)), installed from PyPI for
   this brief. Used: `chemicals.elements.periodic_table` for the atomic masses behind every molar mass
   above, and `chemicals.iapws.iapws95_properties` for the isobaric heat capacity of liquid water at
   20 bar. **Reuse: MIT licence** (declared in the package metadata). The method behind the water values
   is IAPWS-95; its underlying publications — IAPWS R6-95(2018) and W. Wagner and A. Pruß, "The IAPWS
   Formulation 1995 for the Thermodynamic Properties of Ordinary Water Substance for General and
   Scientific Use", *Journal of Physical and Chemical Reference Data* **31**(2) (2002) 387–535 — were
   **not read here**; the values used are the package's own output at the conditions stated beside them.
10. Ullmann's Encyclopedia of Industrial Chemistry, "Chiral Compounds" (edition pub2),
    [doi:10.1002/14356007.a18_177.pub2](https://doi.org/10.1002/14356007.a18_177.pub2). **Used for the
    route classification only**, as recorded on #1186: which families of route exist and that resolution
    with recycle of the resolving agent and racemisation of the unwanted enantiomer is the dominant one
    for drugs. **No number, table, figure or sentence is taken from it**, and nothing in this brief
    depends on it.
11. [US 5,773,410 A](https://patents.google.com/patent/US5773410A/en), *Method for purifying
    (−)-n-isopulegol and citrus perfume composition containing (−)-n-isopulegol obtained by the method*,
    T. Yamamoto, Takasago International Corp., filed 24 July 1995 (Japanese priority 29 July 1994),
    granted 30 June 1998. Read from
    `patentimages.storage.googleapis.com/pdfs/US5773410.pdf`. Used: Example 1 — 500 g of 97.1 % pure,
    97.5 % ee isopulegol with 1,500 mL of acetone at −40 °C giving 367 g of crystals and, after
    distillation, 305 g at 100 % chemical and optical purity. **Reuse: granted US patent. Numbers
    taken** (for the asymmetric-route comparison only).
12. [US 4,246,193 A](https://patents.google.com/patent/US4246193A/en), *Process for the resolution of
    d,l-2-(6-methoxy-2-naphthyl)propionic acid* with N-R-D-glucamine resolving agents, P. G. Holton,
    Syntex Corporation, filed 26 November 1979, granted 20 January 1981. Read from
    `patentimages.storage.googleapis.com/pdfs/US4246193.pdf`. Used: Example 29 at col. 20–21 — the
    2.0 kg resolution with 2.54 kg of N-n-octyl-D-glucamine in methanol and toluene, the potassium
    hydroxide cleavage, the two resolving-agent drops totalling 2.42 kg (95.2 %), the 838.0 g of product
    at 41.9 wt % of the charge with m.p. 153.5–156.0 °C and [α]D +66.6°, and the racemisation of the
    liquors with 431 g of potassium hydroxide at 130 °C, cooled to 50 °C under 30 psi over three hours,
    returning 1,122 g (56.1 %) of racemate. **Reuse: granted US patent. Numbers taken**, for the
    product-selection comparison only; nothing from it enters the menthol balance.

Leads left unopened, and why no number comes from them:

- The FAO/JECFA flavouring specification for menthol. **FAO's terms permit non-commercial use with
  acknowledgement and require permission for commercial use and adaptation**, which this library's
  CC BY 4.0 publication cannot accommodate, so **no assay, melting range or rotation is taken from it**
  and the sold-grade question stays open.
- 21 CFR 172.515 and 182.20 list menthol as a permitted flavouring and a GRAS essential-oil component.
  They are US federal works and would be usable, but they **carry no purity, melting point or rotation**,
  so nothing is taken from them beyond the knowledge that no numeric specification is there.
- A 2022 review of menthol manufacture in *Flavour and Fragrance Journal* carries a **CC BY-NC**
  licence, which this library cannot use, so **no tonnage or route share is taken from it**; that is why
  the scale section rests on the CDR bands alone.
- The primary sources for the zinc bromide cyclisation (a Japanese published application and a 1978
  journal paper) are not openly licensed and were not read.

All calculations and prose here are original.
