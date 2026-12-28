# Recombinant protein from a microbial host (interferon alfa as the reference case)

[Issue #1613](https://github.com/ChemE-as-Code/process-library/issues/1613) ·
[Tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**P3 · Defined brief for review.** Candidate ID `recombinant-protein-microbial-1` is uncommitted:
no process folder, no `coverage.yaml` entry, no chemicals entry, no reserved ID. Calculation
maturity and review are both **not assessed**. Capacity and site are **OPEN**.

Numbers in parentheses such as (1) point to the source register at the end, which states the reuse
basis of every source. US patents are cited by column and line. Values without a source are
marked **ASSUMED**, and questions left open are marked **OPEN**. The Ullmann chapter named in
#1613 is a reading pointer: no value, table or sentence of it is used or restated here.

## Reference case and functional unit

Take **interferon alfa-2b bulk drug substance expressed in *Escherichia coli*** as the reference
case, as #1613 proposes. It is a real, licensed product with a published mass-to-potency
conversion, which is what makes it usable as a design basis at all.

**The functional unit is one gram of purified protein**, with the batch reported alongside it.
The chapter behind #1613 states its yields as biological activity, and #1613 warns that one of
its steps reports more than complete recovery; an activity basis also cannot be added across
steps, cannot be element-balanced and cannot be mapped onto an LCI. Potency is therefore carried
as a **release attribute, not as the basis**. The conversion is published in an EU document:
1 mg of recombinant interferon alfa-2b corresponds to **2.6 × 10⁸ IU** (1), the same figure the
US label carries in its description (2).

Three statements of the same quantity, so that a later entry can move between them:

| basis | value | note |
|---|---|---|
| 1 g of protein | **2.6 × 10¹¹ IU**, that is 260 000 million IU | calculated from (1) |
| 1 vial, 10 million IU, powder for injection | **0.038 mg** of protein | stated on the label (2) |
| 1 g of protein | about **26 000** vials of 10 million IU | calculated from (2): 1 g ÷ 0.038 mg |

A dose basis is rejected for the same reason: the label carries at least five dose regimens
across four indications (2), so "per dose" would not be one number.

## Boundary

**Start at the fermenter inlet.** The boundary opens at the battery limit of the seed train and
the production fermenter — glucose and the salt medium, water for injection, process air,
ammonia and acid for pH control — and closes at **purified bulk drug substance in its container,
held frozen**. The IntronA assessment report states that the bulk substance's stability data
support 24 months at **−80 °C** (1), which fixes a real cold-storage duty at the gate; the
filgrastim report gives **2–8 °C** for the equivalent *E. coli* product (3), so the storage
condition is product-specific and goes in the design basis, not in a convention.

Out of scope: cell-line and plasmid development, medium and buffer *generation* utilities
(#1460 scopes those), formulation, fill and finish, pegylation, and the water-for-injection and
clean-steam plants themselves, which are counted as purchased utilities with their own sourced
coefficients (8).

#1613 offers the alternative of starting at the harvested cell slurry. **Reject it**, for three
reasons. A downstream-only entry cannot state a basis per gram without a titre, so it would have
to invent one anyway. `processes/monoclonal-antibody-1` starts at the medium, and the whole point
of this candidate is to sit beside it on the same boundary. And the upstream turns out to be the
*better*-sourced half: open, CC BY fermentation models for *E. coli* exist (5, 6), while the
purification train has to be assembled from patents. The consequence is honest and must be
written into the design basis: **the upstream of this entry is not sourced from the chapter of
#1613 at all** — it comes from the sources below, and the chapter contributes route structure
only.

## The two purification trains, and the one to build

#1613 records two trains sharing one acid extraction: **Train A** (precipitation, solvent
extraction, dye affinity, ultrafiltration) and **Train B** (silica adsorption, dye affinity,
anion exchange, immunoaffinity polish).

**Take Train B as the base case.** Every step is a packed-bed adsorption that maps onto core's
column steps ([core#450](https://github.com/ChemE-as-Code/core/issues/450)) and onto the
conventions `monoclonal-antibody-1` already uses for a chromatography step. Train A needs two
things the library cannot support: a liquid–liquid extraction of a protein, which `cheme process
extract` cannot touch (it runs on NRTL and has no protein pseudo-component), and an
ultrafiltration as a *critical-path* step rather than a buffer exchange, which core has no model
for at all. Train A also carries an organic-solvent inventory and the recovery loop that goes
with it — a second utility system, for a train whose other steps are no better sourced.

**Then substitute two of Train B's four steps, and say so plainly.** The strongest open source
for this product class, US 5,710,027 (9), runs a train of exactly Train B's shape — silica
adsorption first, an anion exchanger last — with **hydrophobic interaction** and **cation
exchange** in between where Train B has dye affinity and an immunoaffinity polish, and it
publishes mass-based per-step yields for six replicate purifications:

| step | conditions (9) | step yield | purity reached |
|---|---|---|---|
| acid extraction with polyethyleneimine | 1 % acetic acid, PEI to 0.25 % w/v, pH 10.0 for 2 h at 0 °C, back to pH 7.5 (col. 14, lines 5–14) | **29.3 ± 5.9 %** | 4.5 ± 1.8 % of total protein |
| silica adsorption | 35 mg protein per mL of column, wash 100 mM TMAC, elute 800 mM TMAC (col. 14, lines 24–33) | **83.4 ± 12.8 %** | 16.7 ± 4.4 % |
| hydrophobic interaction | load at 20 % ammonium sulfate, gradient to 30 % ethylene glycol, pH 7.5 (col. 14, lines 37–45) | **93.2 ± 7.3 %** | 71.2 ± 15.5 % |
| cation exchange | succinate pH 5.0, load at pH 3.0, gradient to 500 mM NaCl (col. 14, lines 48–58) | **70.9 ± 14.8 %** | 97.6 ± 4.6 % |
| anion exchange | bisTris pH 5.8, gradient to 500 mM NaCl with 0.1 % Tween 20 (col. 14, lines 61–67) | **86.9 ± 9.2 %** | 100 ± 0 % |

Overall, that patent reports a purification yield of **56.1 ± 22.2 %** on the extract and
**340 ± 120 mg of purified protein per kg of biomass** (Table 7, col. 16). Those are mass yields
with a stated spread, from one documented process, which is exactly what #1613 says the chapter
cannot give.

Keep the dye-affinity and immunoaffinity steps of Train B as **named variants**, not as the base
case. Dye affinity is well documented — Cibacron Blue capacity, elution at 1 M salt, 80–90 %
stated yield and the regeneration schedule are all in (12), and a blue-gel step at 81 % with
33-fold purification, followed by a metal chelate at 87 %, is in (13) — but it is a step the
modern literature has replaced. The immunoaffinity polish is worse: it makes this entry's resin
inventory depend on an entire second biopharmaceutical process (see the ligand calculation
below), and its ligand-leaching specification has no open source.

**The shared front end is well sourced and is common to both trains.** Acidify the broth to
**pH 1.3–4.0, preferably 2.0–2.5** (14, col. 1, line 49), hold about 1 h at 25–37 °C after
adjusting with 10 N phosphoric acid to pH 2.1, centrifuge at about 5000 × g, resuspend the cells
at **10 % w/v** in 50 mM Tris with 0.15 M NaCl at pH 7.5, neutralise with 3 N NaOH to pH ≈ 7.3
and clarify again (14, col. 2, lines 45–65). Sulfuric or phosphoric acid are preferred over
hydrochloric, which attacks the fermentation equipment (14). The same acid inactivation at
harvest, with sulfuric acid to pH 2.0 and cooling to about 10 °C, is in (9, col. 13, lines
64–67). #1613 is right that this front end is the chapter's own organising idea; it is also the
step that makes the whole process unlike a mammalian one, because the product is not secreted.

## Endotoxin removal: an option, and not for the reason the issue gives

#1613 proposes scoping the recycling isoelectric focusing step as an option with the endotoxin
release limit as its driver. Scope it as an option — but the driver as stated does not survive a
check.

**Calculated, from public-domain US sources.** The endotoxin limit of a parenteral product is
K/M, with **K = 5.0 EU per kg of body weight** and M the maximum human dose per kg in one hour
(4; K = 0.2 EU/kg for an intrathecal product). The highest regimen on the IntronA label is
20 million IU/m² daily by intravenous infusion (2). **ASSUMED** 1.73 m² of body surface and 70 kg
of body weight: M = 34.6 × 10⁶ IU ÷ 70 kg = 0.494 × 10⁶ IU/kg, so the limit is
5.0 ÷ 0.494 × 10⁶ = **about 10 EU per million IU**, or 350 EU per dose. Converting with (1),
that dose holds 0.133 mg of protein, so the limit on a **mass** basis is about
**2.6 × 10³ EU per mg of protein**.

That ceiling is looser than what a purification train of this shape already claims. US 6,310,186
(15) describes endotoxin adsorption onto a hydrophobic phase in chaotrope followed by an anion
exchanger, and states levels below 1500, 1000, 500, 250, 100 and down to 50 EU/mg (col. 4,
lines 20–23). So the statutory arithmetic does **not** by itself force a dedicated endotoxin unit
on a product dosed in micrograms — the binding constraint is the endotoxin per millilitre and per
container of the finished product, which follows from the fill volume and not from the protein
mass, together with an in-house release specification that no public document states. The
IntronA assessment report confirms the shape of this gap: it says the finished product is tested
for bacterial endotoxins and that the proposed limits are acceptable, and publishes **no number**
(1).

So: carry the focusing cell as an **option**, with its driver recorded as *the site's own release
specification, OPEN*, not as the pharmacopoeial limit. Two further findings belong in the record.
No US patent for recycling isoelectric focusing applied to endotoxin removal could be found; the
technique traces to a journal paper that is not openly licensed, so it can be cited as a pointer
and no number taken from it. And 21 CFR 610.13(b), which #1613's class of product must satisfy,
is a **rabbit pyrogen test** requirement — an injection of at least 3 mL/kg, with the retest
criteria of three of eight rabbits at 0.6 °C and a sum of 3.7 °C — and carries no numeric
endotoxin limit at all (7).

For the two neighbouring impurity classes: residual host-cell DNA has generally been reduced to
**below 10 ng per dose** in recombinant biotherapeutics according to WHO TRS 987 Annex 4,
section A.4.2.1 (16), which also warns that for a bacterial host the non-endotoxin
pro-inflammatory contaminants, peptidoglycan among them, may need testing of their own. No
public WHO, FDA or EMA document states a numeric host-cell-protein limit; it is set per product
in the application (16). And because *E. coli* does not support the growth of viruses, **no viral
clearance study is required** — the filgrastim assessment report states this explicitly (3), and
it is the single largest structural difference from `monoclonal-antibody-1`.

## What this process actually consumes — calculated screening figures

This is where the entry earns its place, and the arithmetic is worth doing before anyone opens a
folder. Every figure below is **calculated** from the sourced inputs named with it; none is a
design value.

**The method is checked against a published inventory first.** Petrides et al. (7 in
`monoclonal-antibody-1`'s register, (10) here) run a Protein A step at a binding capacity of
15 g/L with 19 column volumes of buffer per cycle (14 for equilibration, wash and regeneration
plus 5 for elution) and report an overall downstream yield of 64.4 %. Buffer per gram of
*loaded* product is 19 ÷ 15 = 1.27 L/g; per gram of *final* product, 1.27 ÷ 0.644 = **1.97 L/g**,
that is 1970 kg per kg. The same paper's own table reports the three Protein A buffers at
1090 + 494 + 296 = **1880 kg per kg of antibody** (10, Table 1). The two agree within 5 %, so the
arithmetic is sound and can be carried to a column whose capacity is not 15 g/L.

**It is not 15 g/L.** The only open figure for an interferon affinity column at manufacturing
scale is US 4,432,895 (11): a 720 mL bed of agarose carrying 9.2 g of anti-interferon monoclonal
antibody, loaded with about 900 mg of interferon per cycle (col. 6, line 66; col. 7, line 16).
That is **1.25 g of product per litre of gel**, twelve times less than a Protein A column and
eighty times less than the 100 g/L an anion exchanger reaches in an open *E. coli* plant model
(5). With the same 19 column volumes per cycle (5, supplementary section 3: 6 equilibration +
5 wash + 4 elution + 4 regeneration) and the 56.1 % purification yield of (9), one such step
alone takes 19 ÷ 1.25 ÷ 0.561 = **about 27 000 kg of buffer per kg of purified protein**.

**The extraction is the same order.** Resuspending at 10 % w/v (14) is 10 L of buffer per kg of
biomass; at (9)'s 340 mg of product per kg of biomass that is 1 ÷ 0.340 = 2.94 kg of biomass and
therefore **about 29 000 kg of extraction buffer per kg of product**. On the lower productivity
of US 5,196,323 — 251 g of biomass giving 16.1 mg in the main pool, a **calculated** 64 mg/kg
(17, col. 15, line 40 to col. 17, line 14) — the same step takes 156 000 kg/kg.

**Which puts the water plant, not the fermenter, at the centre of the burden.** Taking 27 t of
water for injection per kg of product and the coefficients of (8): a water-for-injection skid
returns 70 % of its feed water, so 1 m³ of product water needs 1.43 m³ of feed (8, Table 4), and
raising the plant steam the still consumes takes 1.4 t of steam per t of water for injection at
814 kWh per t of plant steam. That is 38.6 t of feed water and **about 31 MWh of thermal energy
per kg of purified protein** — against the 248 kWh/kg of process-drive electricity that
`monoclonal-antibody-1` reports for the antibody. Three to four orders of magnitude. Even if the
buffer intensity is wrong by a factor of ten, the conclusion does not move: **for a
high-potency, low-capacity protein the inventory is water, and the water is energy.**

**The immunoaffinity ligand couples two library entries.** US 4,432,895's bed carries
9.2 g ÷ 0.720 L = 12.8 g of monoclonal antibody per litre of gel (11, col. 6, line 66). At an
**ASSUMED** 100 cycles of resin life — the figure an open *E. coli* plant model uses (5),
against 60 for Protein A in (10) and 150 in (18) — the bed passes 125 g of interferon per litre
over its life, so **0.10 kg of monoclonal antibody is consumed per kg of interferon**. The
library already makes antibody, at 123 kg a year (`monoclonal-antibody-1`). That link is the
clearest argument for keeping the immunoaffinity polish out of the base case.

## Inventory lines a later entry has to carry

Named here so that a Tier-1 or Tier-2 entry does not rediscover them. Quantities are **OPEN**
except where a calculation above gives an order of magnitude.

- **Feeds.** Glucose and the salt medium — an openly licensed, complete *E. coli* fed-batch
  recipe with its growth stoichiometry exists and should be adopted rather than assumed (6,
  Additional file 1, Tables S1 and S2); ammonia for pH control, with per-batch consumption
  reported in (19, Table 1); process air at 1 vvm (6) or oxygen-enriched air (19); an inducer, or
  none at all if the entry adopts phosphate-depletion autoinduction (5) or stepwise temperature
  induction (20, 21), which removes IPTG — a significant cost and burden line (22) — from the
  inventory altogether; an antibiotic (the IntronA label names tetracycline hydrochloride at
  5–10 mg/L in the fermentation medium (2), and the filgrastim report records that the
  casamino acids in such a medium may be of bovine-milk origin, acid-hydrolysed at pH 1.0 and
  120 °C (3)).
- **Acid and base.** Phosphoric or sulfuric acid for the extraction and sodium hydroxide for the
  neutralisation (14); the library makes all three (`phosphoric-acid-1`, `sulfuric-acid-1`,
  `chlor-alkali-1`).
- **Extraction and precipitation chemicals.** Polyethyleneimine at 0.1–0.25 % (9, 17);
  ammonium sulfate to 65 % of saturation, which is 430 g per litre of extract (17, col. 15,
  lines 54–61) — `ammonium-sulfate-1` makes it; acetic acid (`acetic-acid-1`).
- **Chromatography media and their buffers.** Porous silica (no library producer; not
  `quartz-sand-1`), an anion and a cation exchanger, a hydrophobic-interaction medium, and in
  the variants a dye-affinity gel or an immobilised antibody. Buffer salts: Tris
  (`tris-1`, `tris-hydrochloride-1`), sodium chloride and tetramethylammonium chloride, sodium
  succinate, ethylene glycol as an eluent modifier at up to 55 % (`ethylene-glycol-1`), urea or
  guanidine hydrochloride where a variant refolds (`urea-1`; no producer for guanidine). **Resin
  lifetime is a consumable**, ASSUMED 100 cycles (5).
- **Utilities.** Water for injection, purified water and clean steam, all three with published
  yields on feed water, electrical loads per skid and costs per tonne (8, Tables 4–6); clean
  steam for sterilisation in place, 50 min per cycle of which 30 min is steaming (5); chilled
  water for the cold room, the 0 °C extraction and the focusing cell; electricity for the
  homogeniser, the centrifuges and the chromatography and filtration skids.
- **Cleaning.** One cleaning and one sterilisation in place per batch for every non-disposable
  item, the cleaning cycle 110 min with two water rinses, 5 % v/v phosphoric acid, 0.5 M sodium
  hydroxide and a final water-for-injection rinse, and the columns sanitised with 0.5 M sodium
  hydroxide for 4 h (5). **The masses are not published anywhere open** and will have to be
  derived from vessel volumes and marked ASSUMED; #1460 owns that block.
- **Wastes.** Spent buffers with their salt load, to inactivation then `utility-wwtp`; cell
  debris and spent cell paste; spent resin and membranes; recovered or incinerated solvent in
  the Train A variant. Carbon dioxide from the culture, biogenic, from the medium's glucose.

## Beside `processes/monoclonal-antibody-1`

| | monoclonal antibody (entry exists) | this candidate |
|---|---|---|
| host, mode | CHO fed batch, 500 L, secreted | *E. coli* fed batch, secreted or in inclusion bodies |
| titre | 6.6 g/L, sourced | **OPEN**; 2.7 g/L is reached for another protein in an open *E. coli* model (5) |
| product per batch | 2.05 kg | grams, **OPEN** |
| capture | Protein A, 15 g/L | silica adsorption, 35 mg protein per mL (9) |
| the product is released by | nothing — it is in the supernatant | acid extraction of the cells at pH 2 (14) |
| viral clearance | low-pH inactivation plus a 20 nm filter | **none needed** (3) |
| impurities that set the train | host-cell protein, aggregates, leached Protein A, virus | host-cell protein, **endotoxin**, host-cell DNA, peptidoglycan, misfolded and oxidised forms |
| bulk storage | frozen | −80 °C for this product (1) |
| water per kg of product | 3082 kg | order 10⁴–10⁵ kg, calculated above |

**Reusable as they stand**: the batch-recipe pattern and the dedicated-train convention
([ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md)); the chromatography step as a
component separator carrying a sourced step yield, with column volumes, cycles and buffer volumes
computed in a `scripts/balance.py`; the one-averaged-buffer convention (its D-008), with the same
loss — which salt sits in which step's waste; the ultrafiltration and diafiltration step as a
component separator with a water share and a diavolume count; the LCI's habit of recording an
unmapped feed as a gap with the activity it should connect to, never as zero.

**Different, and needing new decisions**: there is no affinity capture to lean on, so the first
column does the purification that Protein A does in one step over three or four steps here; the
acid extraction has no analogue; the refolding and solubilisation chemistry of the
inclusion-body variant has none either; and the plant is stainless and cleaned, not single-use,
so the cleaning and sterilisation inventory that `monoclonal-antibody-1` is allowed to leave
mostly out becomes a real line here.

## Overlap with the library

`coverage.yaml` has **no entry** for interferon, for a recombinant protein from a microbial host,
or for any product of the `biopharmaceuticals` family other than `monoclonal-antibody` (rank 144,
covered by `monoclonal-antibody-1` at tier 2). `chemicals/chemicals.yaml` has no interferon and
no generic recombinant-protein slug. No process folder covers this route. **No overlap, and no
child issue is proposed.**

Microbial precedents whose conventions this candidate would follow: `penicillin-g-1` and
`cyanocobalamin-1` (aerobic fed batch checked by core's fermenter model for oxygen uptake, kLa,
air, power and heat; `cyanocobalamin-1` also does an acid release, a decanter, a ceramic
ultrafiltration and two adsorption columns — the closest existing flowsheet shape),
`l-lysine-1`, `propane-1-3-diol-fermentation-1` and `niacin-1`. Utilities and feeds already in
the library: `utility-chiller`, `utility-ice-water`, `utility-steam-ng-boiler`, `utility-wwtp`,
`demineralised-water-1`, `water-softening-1`, `chlor-alkali-1`, `sulfuric-acid-1`,
`phosphoric-acid-1`, `acetic-acid-1`, `ammonium-sulfate-1`, `ethylene-glycol-1`, `urea-1`,
`tris-1`, `tris-hydrochloride-1`, `glycine-1`. Not in the library: porous silica adsorbent,
chromatography resins of any kind, guanidine hydrochloride, polyethyleneimine,
tetramethylammonium chloride, water for injection as a produced utility, clean steam.

Related issues, as recorded in #1613: #572 (the mammalian counterpart, implemented), #1460 (the
medium, sterilisation and cleaning block this would share), #1239, #174, #306.

## What core would have to grow, and why it is not a blocker

`monoclonal-antibody-1` already records the gaps this entry would hit (its DESIGN.md, L-1 to
L-9): no culture kinetics, no chromatography isotherm or breakthrough, **no membrane model at
all** for ultrafiltration and diafiltration, no impurity or endotoxin model, no property package
for a protein solution or a buffer, no notion of a buffer recipe made from solids and water at a
stated molarity. #1613 names the ultrafiltration and diafiltration gap in particular; it is real
(core#450 covers column steps, nothing covers membranes), and it is the main reason Train A is
not the base case.

None of this blocks a Tier-2 entry. `monoclonal-antibody-1` is in the library with exactly these
substitutions, and they are honest because they are written down. The additional substitutions
this candidate needs — an acid extraction and neutralisation as two component separators with
sourced splits, and the focusing cell as an option that is left out of the base balance — are of
the same kind. **No core change is required first.**

## Weakest numbers

1. **Productivity per unit of biomass spans a factor of five across two patents of the same
   era**: 340 ± 120 mg/kg (9, Table 7) against a calculated 64 mg/kg from (17)'s worked example.
   The whole basis per gram rides on this, and nothing open resolves it.
2. **No titre for interferon alfa at scale.** The only bioreactor dataset found is a complex-medium
   batch at about 1.9 g/L of biomass reaching 44.5 mg/L of product, that is 23.4 mg per g of dry
   cells (21, Table 1) — three orders of magnitude below an industrial fed batch, and under a
   share-alike licence, so it is a cited fact and nothing more. Multiplying its yield per unit of
   biomass by a high-cell-density 100 g/L (5) would suggest about 2 g/L, but that extrapolation
   is not a design value and must not be used as one.
3. **The buffer and water figures are calculated from a column capacity measured once, in 1984**
   (11). They are order-of-magnitude statements about a class of process, not a specification.
4. **Wet and dry biomass are not distinguished** in the patents' "biomass" and "cell paste"; the
   conversion from optical density at the end of a fed batch to kilogrammes of paste is ASSUMED
   throughout and should be replaced by a sourced one.
5. **The cleaning and sterilisation masses do not exist in any open source** — only the recipe
   and the cycle time do (5).
6. Published specific activities disagree with the licensed product's: 322 × 10⁶ IU/mg in (17,
   col. 17, lines 11–14) against 2.6 × 10⁸ IU/mg on the label (1, 2). Different assays, and a
   reminder that the activity numbers are not a currency to convert freely.

## Open questions for the reviewer

1. Capacity and campaign: grams or kilogrammes a year, how many batches, and on a dedicated train
   or a multi-product one.
2. Whether the base case expresses the protein **secreted** (as (9) does, which makes the acid
   extraction a cell-surface release) or in **inclusion bodies** (as the filgrastim product does
   (3), which adds a wash, a solubilisation in chaotrope and a refolding step, and for which the
   best open per-step mass yields exist (20, Table 1: 65 %, 69 %, 86 %, 76 % with the masses
   behind them)). This is the largest single open decision and it changes half the flowsheet.
3. Whether to keep interferon alfa at all, or to move the reference product to one with a
   modern, mass-based, openly published train and keep interferon as the route-structure case —
   #1613 raises this itself, and the evidence above supports it: the best open sources for a
   microbial recombinant-protein plant are not about interferon (5, 6, 20).
4. The release specification for endotoxin, host-cell protein and host-cell DNA, none of which is
   public.
5. Site and geography, which decide the grid factor and therefore most of the result, given that
   the burden is water and energy.

## Next deliverable

A **block flow diagram with an inventory sketch** on the boundary and functional unit above: the
seed train, the fermenter, the acid inactivation and extraction, the four adsorption steps, the
ultrafiltration and diafiltration, and the buffer, water-for-injection, clean-steam and waste
lines, with the per-step yields of (9) and the buffer arithmetic of this brief carried through to
one kg of product. Not a balanced PFD: items 1 and 2 above have to be settled first, by a person.
No 3D work, no plant approval, and no `coverage.yaml` entry until the brief is accepted.

## Source register

All links accessed 2026-12-28. Facts are restated in our own words; **nothing is copied**. US
patents are cited by column and line; the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites)
state that the text of a US patent is typically not subject to copyright restrictions except
where it carries a notice under 37 CFR 1.71(d), and no such notice appears in the parts read of
any patent below. That concerns copyright, not freedom to operate.

**Openly licensed or public-domain sources, from which values are used**

1. European Medicines Agency, [IntronA EPAR scientific discussion](https://www.ema.europa.eu/en/documents/scientific-discussion/introna-epar-scientific-discussion_en.pdf), 2005, section 2, active substance. Read. The mass-to-potency conversion, the *E. coli* host, the −80 °C bulk storage and the fact that endotoxin limits are not published. EU document, reuse with attribution to the European Medicines Agency, Decision 2011/833/EU.
2. [INTRON A label, DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=30789790-8317-49f9-b97b-8c5ba17b53d2), description and dosage sections. Read. Specific activity, protein mass per vial, the fermentation antibiotic, the dose regimens. US National Library of Medicine publication of manufacturer-authored label text: facts and citation only, no text reused.
3. European Medicines Agency, [Filgrastim ratiopharm EPAR public assessment report](https://www.ema.europa.eu/en/documents/assessment-report/filgrastim-ratiopharm-epar-public-assessment-report_en.pdf), 2008, active substance manufacture. Read. The unit-operation sequence of an *E. coli* inclusion-body process, the 2–8 °C bulk storage, the raw-material origin control, and the statement that no viral clearance study is needed. EU document, reuse with attribution.
4. US Food and Drug Administration, [Inspection Technical Guide 40, Bacterial Endotoxins/Pyrogens](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-technical-guides/bacterial-endotoxinspyrogens), 1985, section on the endotoxin limit formula. Read. K/M, K = 5.0 EU/kg and 0.2 EU/kg intrathecal. US federal government work, public domain.
5. J. S. Decker, R. Menacho-Melgar and M. D. Lynch, *Low-cost, large-scale production of the antiviral lectin griffithsin*, Frontiers in Bioengineering and Biotechnology 8:1020, 2020, [doi:10.3389/fbioe.2020.01020](https://doi.org/10.3389/fbioe.2020.01020), results and supplementary data sheet 1, section 3. Read including the supplement. The only openly licensed microbial plant model with consumables: buffer schedule per cycle, resin life in cycles, loading capacities, membrane life and flux, the cleaning and sterilisation recipe and durations, phosphate-depletion autoinduction, 30 m³ fermenters. **CC BY**.
6. R. de G. Ferreira, A. R. Azzoni and S. Freitas, *Techno-economic analysis of the industrial production of a low-cost enzyme using E. coli*, Biotechnology for Biofuels 11:81, 2018, [doi:10.1186/s13068-018-1077-0](https://doi.org/10.1186/s13068-018-1077-0), Table 1 and Additional file 1, Tables S1–S4. Read including the supplements. A complete *E. coli* fed-batch medium, feed solutions, growth stoichiometry, 100 m³ design basis and downstream unit parameters. **CC BY 4.0**. Its supplementary cost table prints electricity in US$ per kWh with a value that can only be per MWh; do not transcribe it.
7. US Code of Federal Regulations, [21 CFR 610.13](https://www.govinfo.gov/content/pkg/CFR-2025-title21-vol7/xml/CFR-2025-title21-vol7-sec610-13.xml), paragraph (b), 2025 annual edition. Read. The rabbit pyrogen requirement and its test criteria, and that it sets no numeric endotoxin limit. US federal regulation, public domain.
8. A. L. Cataldo and others, *Water related impact of energy: cost and carbon footprint analysis of water for biopharmaceuticals from tap to waste*, Chemical Engineering Science: X 8:100083, 2020, [doi:10.1016/j.cesx.2020.100083](https://doi.org/10.1016/j.cesx.2020.100083), Tables 1–6. Read (the publisher's site refuses automated access; the identical text was read in the first author's open thesis, which carries no licence of its own and is therefore not cited as the source). Yields of purified water, water for injection and clean steam on feed water, the plant-steam demand of a still, skid electrical loads, water-plant costs and grid carbon intensities. **CC BY 4.0**.
9. Boehringer Ingelheim International GmbH, [US 5,710,027, Process and vector for expressing alpha-interferon in E. coli](https://patents.google.com/patent/US5710027A/en), 1998. Read. The reference train: medium and feed (col. 12, line 67 to col. 13, line 36), fermenter and feed ramp (col. 13, lines 44–59), harvest and acid inactivation (col. 13, lines 61–67), extraction (col. 14, lines 5–14), the four columns (col. 14, lines 24–67), and the step yields, purities and overall productivity of Tables 5–7 (col. 16). Patent text, facts only.
10. D. Petrides, D. Carmichael, C. Siletti and A. Koulouris, *Biopharmaceutical process optimization with simulation and scheduling tools*, Bioengineering 1(4):154–187, 2014, [doi:10.3390/bioengineering1040154](https://doi.org/10.3390/bioengineering1040154), section 2.2 and Tables 1 and 5. Read here for the buffer, water-for-injection, resin-lifetime and column-sizing figures, which `processes/monoclonal-antibody-1` already uses as its SRC-2. A mammalian benchmark, used here only to verify the buffer arithmetic. **CC BY**.
11. Hoffmann-La Roche Inc., [US 4,432,895, Monomeric interferons](https://patents.google.com/patent/US4432895A/en), 1984. Read. The 10 kg-scale immunoaffinity train: extraction buffer per kg of cell paste (col. 6, line 29), the antibody column and its ligand loading (col. 6, lines 66–67), the load per cycle (col. 7, line 16), the wash and elution schedule in bed volumes (col. 7, lines 9–14) and the buffer table (col. 8, lines 47–52). Patent text, facts only.
12. Agence Nationale de Valorisation de la Recherche, [US 4,172,071, Chromophore blue adsorbent method for the purification of preparations having an interferon type activity](https://patents.google.com/patent/US4172071A/en), 1979. Read. Dye-affinity capacity in IU per mL of gel (col. 6, line 18), the equilibration and desorption salt windows and stated yields (claims 7 and 8), and the regeneration schedule. Patent text, facts only.
13. Toray Industries Inc., [US 4,541,952, Purification method of human interferon](https://patents.google.com/patent/US4541952A/en), 1985. Read. The dye-affinity and metal-chelate pair with per-step recoveries and purification factors (col. 8, lines 31–51), the ethylene-glycol elution, and the alkali and chelator regeneration of both media. Its claims are to a different interferon; Example 5 (col. 12, line 12 onwards) uses an *E. coli* host. Patent text, facts only.
14. Schering Corporation, [US 4,315,852](https://patents.google.com/patent/US4315852A/en) and [US 4,364,863](https://patents.google.com/patent/US4364863A/en), Extraction of interferon from bacteria, 1982. Read. The shared acid extraction: pH window (US 4,315,852, col. 1, line 49), neutralisation window (col. 2, line 8), fermentation charge and medium (col. 2, lines 45–48), acid treatment, centrifugation and resuspension at 10 % w/v (col. 2, lines 54–65), and the preference for sulfuric or phosphoric over hydrochloric acid. Patent text, facts only.
15. [US 6,310,186 B1, Purification of biological preparations](https://patents.google.com/patent/US6310186B1/en), 2001. Read. Endotoxin adsorption onto a hydrophobic phase in chaotrope followed by anion exchange, with the stated endotoxin levels reached (col. 4, lines 20–23; col. 5, lines 54–59) and the inclusion-body solubilisation ratio (col. 6, line 30). The product is not an interferon and the levels are claimed ranges, not a measured before-and-after. Patent text, facts only.
16. World Health Organization, [TRS 987, Annex 4: guidelines on the quality, safety and efficacy of biotherapeutic protein products prepared by recombinant DNA technology](https://cdn.who.int/media/docs/default-source/biologicals/biotherapeutics/trs_987_annex4.pdf), 2013, sections A.4.2, A.4.2.1 and A.5. Read. Residual host-cell DNA generally below 10 ng per dose, the absence of a numeric host-cell-protein limit, peptidoglycan as a contaminant of a bacterial host, and specific activity as the consistency measure. **CC BY-NC-SA 3.0 IGO** — the non-commercial term is incompatible with this library's licences, so the facts are restated with attribution and no text is reused.
17. Boehringer Ingelheim International GmbH, [US 5,196,323, Process for preparing and purifying alpha-interferon](https://patents.google.com/patent/US5196323A/en), 1993. Read. The precipitation and immunoaffinity train with a full volume, activity, protein and yield balance for one worked example (col. 15, line 40 to col. 17, line 14), the polyethyleneimine and ammonium sulfate charges, and the column loading per gram of biomass (col. 9, line 67). Patent text, facts only.
18. J. J. Romero, E. Jenkins, M. Birtwistle and S. M. Husson, *Techno-economic analysis of membrane-based continuous capture chromatography platforms for large-scale antibody production*, Biotechnology Progress 41(5):e70033, 2025, [doi:10.1002/btpr.70033](https://doi.org/10.1002/btpr.70033), Table 1 and section 3.4.3. Read (main text). Buffer consumption per gram of product and a media lifetime of 150 cycles, as a second opinion on resin life. Mammalian. **CC BY 4.0**.
19. V. Babaeipour, S. A. Shojaosadati and N. Maghsoudi, *Maximizing production of human interferon-γ in HCDC of recombinant E. coli*, Iranian Journal of Pharmaceutical Research 12(3):563–572, 2013, methods and Table 1. Read. Glucose and ammonia consumption per batch, biomass yield on substrate, batch time and the induction policy of a high-cell-density *E. coli* fed batch. **CC BY 3.0**. Its reported product titre is not physically plausible and is not used.
20. C. K. Kim, C. H. Lee, S.-B. Lee and J.-W. Oh, *Simplified large-scale refolding, purification and characterization of recombinant human granulocyte-colony stimulating factor in E. coli*, PLoS ONE 8(11):e80109, 2013, [doi:10.1371/journal.pone.0080109](https://doi.org/10.1371/journal.pone.0080109), methods and Table 1. Read. The cleanest open per-step **mass** balance for an *E. coli* inclusion-body product at 300 L, with stepwise temperature induction. **CC BY 4.0**. Its cell-paste basis and its stated dry-cell weight are mutually inconsistent; the relative step yields are the robust part.

**Sources used as cited facts only, under a licence that does not allow reuse here**

21. M. S. Mansey and others, *Glucose concentration affects recombinant interferon alfa-2b production in E. coli using thermo-induction system*, Journal of Applied Pharmaceutical Science 4(5):1–5, 2014, [doi:10.7324/JAPS.2014.40501](https://doi.org/10.7324/JAPS.2014.40501), Table 1. Read. The only interferon alfa-2b bioreactor dataset found: product per unit of biomass and the thermo-induction policy. **CC BY-NC-SA 3.0** — facts and citation only.
22. W. J. Sagues and others (J. Cunniffe and others), *Techno-economic analysis of industrial-scale fermentation for formate dehydrogenase production*, Bioresources and Bioprocessing 12(1):145, 2025, [doi:10.1186/s40643-025-00985-3](https://doi.org/10.1186/s40643-025-00985-3), sensitivity analysis. Read. That the inducer and the affinity-resin replacement frequency dominate the variable operating cost of a recombinant-protein plant. **CC BY 4.0**; a different host, used as a direction only.
23. National Institute for Biological Standards and Control, instructions for use of the [3rd WHO International Standard for interferon alpha 2b, 95/656](https://www.nibsc.org/documents/ifu/95-656.pdf). Read. That the international unit of this product is defined by the contents of an ampoule of that standard, and that the protein in it was expressed in *E. coli*. No open licence; cited with its catalogue number, no text or value reproduced beyond that fact.

**Pointers only, no value taken**

24. [Interferons, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a14_365) and [Bioseparation, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.b03_11.pub2), the two chapters #1613 records as read by its author. **Not accessed for this brief.** The structure of the two purification trains, of the shared acid extraction and of the endotoxin-removal option is taken from the scope note of #1613 itself, not from the chapters. All rights reserved.
25. Ph. Eur. and USP ⟨85⟩ *Bacterial endotoxins test*, named as the governing texts for the endotoxin limit. Paywalled, not consulted; no limit is taken from them. © EDQM and © USP, all rights reserved.
26. Recycling isoelectric focusing for endotoxin removal traces to a 1990 journal paper in *Electrophoresis*, which is not openly licensed. A full-text patent search returned no US patent applying the technique to endotoxin removal, and the related apparatus patent US 4,963,236 does not mention endotoxin. **Recorded as a gap, not as an absence of data.**
27. K. Budzinski and others, *Introduction of a process mass intensity metric for biologics*, New Biotechnology 49:37–42, 2019, [doi:10.1016/j.nbt.2018.07.005](https://doi.org/10.1016/j.nbt.2018.07.005). Closed access, not read. The origin of the biologics process-mass-intensity metric; the figures widely quoted from it are **not** used here. Source (8) restates the water share of that metric under CC BY and is cited instead.

**Library records consulted**, as of this brief: `coverage.yaml`, `chemicals/chemicals.yaml`,
`.github/workflows/`, and the files of `processes/monoclonal-antibody-1` (`README.md`,
`DESIGN.md` source register and D-008 to D-012, `process/flowsheet.yaml`, `lca/lca.yaml`),
`processes/cyanocobalamin-1`, `processes/penicillin-g-1` and the discovery briefs
`docs/discovery/1460-bioprocess-medium-cip-sip.md` and `docs/discovery/1602-lactulose.md`.
Data under CC BY 4.0.
