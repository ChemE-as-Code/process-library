# Combinatorial chemistry · a 96-compound screening library by parallel solid-phase synthesis

[Issue #1312](https://github.com/ChemE-as-Code/process-library/issues/1312) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief · no process ID is reserved · maturity and review not assessed.**
There is no process folder, no `coverage.yaml` entry and no reserved slug. Capacity, site and
geography are **OPEN**. Commercial deployment of the route as a *library* plant is **unverified**.

**Recommendation: close the candidate for a process folder, and keep this brief as the record.**
The title names a *method*, not a product. The one manufacturing activity inside it — making
a plate of screening compounds by parallel solid-phase synthesis — is a multiproduct campaign on a
multipurpose train, which [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) puts out
of scope, and its 96 co-equal products cannot be reduced to the one main product that names a
process's functional unit. See [Can this become an entry?](#can-this-become-an-entry).

**The central fact is a solvent-dominated inventory.** For the reference case below, releasing 96
compounds at 10 mg each (**0.96 g of product, of which 62 mg is the dry film in the plate and 898 mg
is the retained re-order stock**) takes about **9.0 kg of purchased material, 99.5 % of it liquid**:
a mass intensity of about **9,300 kg/kg of released compound** (*calculated* from **ASSUMED**
volumes). Of that 9.0 kg, **8.46 kg (94.4 %) is solvent** — 5.58 kg of it organic and 2.87 kg
chromatography water — **0.46 kg (5.1 %) is liquid reagents** (piperidine, trifluoroacetic acid,
DIPEA, triisopropylsilane) and 44 g is solids. Washing alone is 3.1 kg of the solvent, and what
fraction of the spent solvent is recovered rather than incinerated is **OPEN**.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own
choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. No
encyclopedia text, table or figure is used; only the chapter title from the issue.

## One deliverable, and a gate

Read as a service, the way [disinfection](1324-disinfection.md) is read: the output is not a
kilogram of a named chemical but a **delivered, characterised set of compounds**.

**Functional unit: one released library — 96 distinct compounds, 10 mg each at 90 % purity or
better, as a dry lyophilised solid (0.96 g in total), delivered as a filled 96-well plate plus the
retained stock of the same compounds.**

The unit is the *released mass*, not the plate. The two are not the same thing, and conflating them
would misstate the result by more than an order of magnitude — see
[Plate, stock and functional unit](#plate-stock-and-functional-unit) below.

| Element | Reference case | Basis |
| --- | --- | ---: |
| Compounds per plate | 96, one per well, position-addressable | Parallel synthesis gives known structures per well [1, *Generation of Combinatorial Libraries*] |
| Chemistry | Fmoc/tBu solid-phase synthesis of a 5-residue peptidomimetic on Rink amide AM resin | A worked manual protocol on this resin [2, SI §3.3]; the cycle structure from [3, SI *Solid-phase peptide synthesis*] |
| Scale per well | 25 µmol of resin-bound sites | **ASSUMED**; a quarter of the 0.1 mmol batch of [3] |
| Mass released per compound | 10 mg | *Calculated*: 25 µmol × 650 g/mol (**ASSUMED** mean mass) × 0.98⁵ coupling yield × 0.70 recovery from preparative HPLC, all **ASSUMED** = 10.3 mg |
| Purity gate | ≥ 90 % | The purity a screening facility states for a drug-like diversity set [4, *Maybridge HitFinder*]. The analytical method behind it is **OPEN** |
| Plated per well | 1 µmol as a dry film = 0.65 mg (*calculated* at the **ASSUMED** 650 g/mol) | A vendor plates 1 µmol per well in a 96-well plate and 0.25 µmol in a 384-well plate [5, *Supply formats*] |
| Retained per compound | 9.35 mg, in a vial (*calculated*, 10 − 0.65) | The same vendor holds about 95 % of its collection in stocks above 5 mg and 90 % above 50 mg, and sells re-orders from them [5, *Availability and stock quantities*] |

**The gate is what makes this a manufacturing activity.** A compound only counts when it is
released: purified past the purity gate, dried, weighed and filled. Resin-bound material, a crude
cleavage liquor and a well that failed the gate are not product.

#### Plate, stock and functional unit

The plate is a *package*, not the output. One synthesis at 25 µmol per well releases 10 mg per
compound and fills two packages from it (*calculated*, all masses **ASSUMED** through the 650 g/mol):

| Package | Per compound | Per library | Why it is product |
| --- | ---: | ---: | --- |
| Dry film in the 96-well plate | 0.65 mg | **62 mg** | What the vendor format holds, 1 µmol per well [5] |
| Retained stock in vials | 9.35 mg | **898 mg** | Sold as re-orders from the same synthesis [5]; the same substance, another package |
| **Released, the functional unit** | **10 mg** | **0.96 g** | Both packages passed the same gate |

**Which of the two the result is reported against changes it by a factor of 15.** On the released
0.96 g the mass intensity is 9,330 kg/kg; on the plated 62 mg alone it would be about
**143,600 kg/kg** (*calculated*). The second number is not wrong, it answers a different question —
what a plate of *screening material* costs — and it would only be the honest denominator if the
stock were treated as a co-product or thrown away. We report against the released mass, because the
synthesis is sized by it and the vendor sells both packages [5]. Any future entry must say which
denominator it uses in the same sentence as the number.

A consequence worth stating: the plate's own 62 mg is why nobody sizes a library train by plate
demand. **Were the stock not retained, the same 9 kg of purchased liquid would deliver 62 mg**, and a
deliberately plate-only process would instead be run at a fifteenth of the scale, with its own
(unsourced) wash volumes — **OPEN**, and not what is modelled here.

### What is not a manufacturing activity

The title spans a research workflow. Most of what it covers has no battery limits and cannot be an
entry. The rejections below rest on the independent review [1], not on the encyclopedia chapter,
which we did not read.

| Reading of the title | Why it is rejected here |
| --- | --- |
| Virtual library design, docking, ADMET filters, SMILES enumeration | Computation, not a material transformation. One cited method enumerates about 70,000 molecules per second [1, *Computational Chemistry for Combinatorial Library Design*] — a figure with no mass, energy or equipment behind it |
| High-throughput screening and the assays themselves (binding, enzymatic, cell-based) | Measurement on the delivered plate. It consumes the product, so it is downstream of the gate and a different functional unit [1, *Screening of Combinatorial Libraries*] |
| Decoding and informatics: chemical or physical barcodes, DNA tag sequencing | Analysis of a screening result. The sequencing step alone can give over 10 million tags per flow-lane [1], which is an instrument throughput, not a plant output |
| One-bead one-compound (OBOC) split-and-pool libraries | Thousands to millions of compounds, each present on single beads and non-addressable until decoded [1]. There is no releasable, weighable product per compound, so no functional unit of mass and purity |
| DNA-encoded chemical libraries (DECL) | The compound is made attached to its oligonucleotide tag, and the usable output is a sequencing readout, not isolated compounds [1] |
| Phage, yeast, bacteria and mRNA display | Biological, not chemical, synthesis; the product is a selected organism or transcript [1] |
| Planar microarrays synthesised in situ | Compounds stay on the slide and are never released [1] |
| Buying a diversity set and re-plating it | What a screening facility actually does: its sets are commercially available and individually re-orderable [4]. Re-plating is a logistics step; the synthesis happened at a supplier |

**Only the addressable parallel synthesis survives**, and the review is plain about its size:
focused parallel libraries hold hundreds to a few thousand compounds, against the millions the
display and encoded methods reach [1]. The reference case is one plate of that activity.

## Battery limits

| Side | Items |
| --- | --- |
| **Purchased, crossing the boundary in** | Polystyrene Rink amide AM resin with its linker (0.7 mmol/g [2]), Fmoc-protected building blocks, coupling reagents (HATU, 6-Cl-HOBt) and base (DIPEA), piperidine for deprotection, trifluoroacetic acid and triisopropylsilane for cleavage, DMF, dichloromethane, methanol, hexane/diethyl ether, HPLC-grade water and acetonitrile, the empty plates and frits, electricity, cooling and vacuum |
| **Inside** | Resin swelling; five deprotection/wash/coupling/wash cycles; cleavage from the resin and resin separation; precipitation, centrifugation and washing of the crude; preparative reversed-phase purification; pooling, concentration and lyophilisation; weighing, plate filling and release testing |
| **Outside, upstream** | Making the building blocks, the resin and the reagents; making the solvents (the library already holds `dmf-1` for DMF); plate and consumable manufacture |
| **Outside, downstream** | Screening assays, hit decoding, data handling and informatics; storage and shipping of the plate; off-site destruction of the waste (`waste-incineration-1`, `chlorinated-residue-incineration-1`) |
| **Co-product** | None. The spent resin is a waste, not a co-product, and the retained stock is the same released product in another package, counted inside the functional unit |

A deliberate choice: **building-block synthesis stays outside**, as in the library's other
fine-chemical entries, and the purchased Fmoc-amino acids enter at their own gate. This matters
because the building blocks are 185 mg per well against 88 g of solvent — moving that line changes
almost nothing in the balance below, and everything in a cradle-to-gate result.

## Screening mass balance per functional unit

All volumes per well are **ASSUMED**; the arithmetic is *calculated*. Resin per well is
25 µmol ÷ 0.7 mmol/g = **35.7 mg** (*calculated*, loading from [2]).

**The cycle, from the cited protocols.** Swell in DMF; then per residue: deprotect with 20 %
piperidine in DMF (two treatments), wash DMF 4× and DCM 2×, couple in DMF, wash DMF 4× and DCM 2×
[3, SI]. That is **12 washes and 3 reaction charges per residue**, or 56 DMF-based and 20 DCM
charges over five residues (*calculated*). The protocols state the solvents and the number of
washes but not the volume per wash, so **one charge is ASSUMED to be 0.5 mL per well** — enough to
cover 36 mg of swollen resin in a 2 mL frit.

Cleavage and work-up are scaled from the worked protocol of [2, SI §3.3], which used 400 mg of the
same resin: 10 mL of TFA/DCM/TIS 90:8.5:1.5 for 1 h, a 5 mL cocktail wash and 3 × 5 mL of TFA, then
30 mL of cold hexane/diethyl ether to precipitate and 3 × 5 mL to wash. Per gram of resin that is
25 mL of cocktail, 12.5 mL of wash and 37.5 mL of TFA; per mmol of sites, 107 mL of precipitant and
54 mL of precipitate wash (*calculated*).

Purification is **ASSUMED**: one semi-preparative injection per compound and 50 mL of eluent, taken
as 60:40 water/acetonitrile by volume — 30 mL of water and 20 mL of acetonitrile, a mean density of
0.913 g/mL (*calculated*). Of those 50 mL, **ASSUMED** 10 mL (20 %) is pooled as the product-bearing
fraction and goes to the freeze dryer; the other 40 mL (80 %) is waste at the fraction collector. The
eluent's acid modifier is neglected.

### Purchased, per well and per library

Grouped as solvents, liquid reagents and solids, because the three are not interchangeable and the
brief's percentages below name which group they are taken against.

| Stream | Role | Per well | g/well | g/library |
| --- | --- | ---: | ---: | ---: |
| DMF (swelling, deprotection diluent, coupling, washes) | solvent | 27.0 mL | 25.5 | 2,447 |
| Dichloromethane (washes, and 8.5 % of the cleavage cocktail) | solvent | 10.1 mL | 13.4 | 1,287 |
| Methanol (final wash before drying, **ASSUMED** 2 × 0.5 mL) | solvent | 1.0 mL | 0.79 | 76 |
| Hexane/diethyl ether 1:1, cold (precipitation) | anti-solvent | 4.02 mL | 2.76 | 265 |
| HPLC water | solvent | 30.0 mL | 29.9 | 2,871 |
| HPLC acetonitrile | solvent | 20.0 mL | 15.7 | 1,509 |
| **Solvents** | | | **88.1** | **8,455** |
| — of which organic | | | 58.2 | 5,584 |
| — of which chromatography water | | | 29.9 | 2,871 |
| Piperidine (20 % of the 10 deprotection charges) | liquid reagent | 1.0 mL | 0.86 | 83 |
| Trifluoroacetic acid (cocktail and resin washes) | liquid reagent | 2.54 mL | 3.79 | 364 |
| DIPEA, 8 equiv × 5 (a liquid base, dosed neat into the coupling) | liquid reagent | 1,000 µmol = 0.17 mL | 0.129 | 12.4 |
| Triisopropylsilane (scavenger) | liquid reagent | 0.02 mL | 0.02 | 1.5 |
| **Liquid reagents** | | | **4.80** | **460** |
| **Purchased liquid** (solvents + liquid reagents) | | | **92.9** | **8,916** |
| Rink amide AM resin | solid support | 35.7 mg | 0.036 | 3.4 |
| Fmoc-amino acids, 4 equiv × 5 couplings (**ASSUMED** mean 370 g/mol) | solid building block | 500 µmol | 0.185 | 17.8 |
| HATU, 4 equiv × 5 | solid reagent | 500 µmol | 0.190 | 18.2 |
| 6-Cl-HOBt, 2 equiv × 5 | solid reagent | 250 µmol | 0.043 | 4.1 |
| **Solids** | | | **0.454** | **43.6** |
| **Total purchased** | | | **93.3** | **8,959** |

**DMF is the largest organic solvent, not the largest single input.** Its 2,447 g per library is
43.8 % of the organic solvent and 27.3 % of everything purchased, while the 2,871 g of chromatography
water is the largest stream by mass (*calculated*). The organic solvents rank DMF 2,447 g,
**acetonitrile 1,509 g**, dichloromethane 1,287 g, hexane/diethyl ether 265 g and methanol 76 g: the
purification eluent's acetonitrile, not the wash dichloromethane, is the second organic charge.

Densities used, in g/mL and **ASSUMED** for screening: DMF 0.944, piperidine 0.861, DCM 1.326,
methanol 0.792, TFA 1.489, TIS 0.773, hexane/ether 0.686, water 0.997, acetonitrile 0.786, DIPEA
0.742. These are the usual ambient values; we read no source for them here and no licensed database
was touched. DIPEA alone is charged by mole and converted to a volume with its density; piperidine,
TFA and TIS are charged by volume, as a share of the deprotection charge and of the cleavage cocktail,
and converted to mass. Equivalents are the 4/4/2 of [2, SI §3.3]; the
DIPEA charge is **ASSUMED**.

### Closing the balance

| Leaves the boundary | g/library | How |
| --- | ---: | --- |
| **Released product, plated** | **0.062** | 96 × 1 µmol dry film in the plate [5] |
| **Released product, retained stock** | **0.898** | 96 × 9.35 mg in vials, the same gate |
| Spent resin with cleaved linker | 3.43 | Filtered off after cleavage, solvent-wet |
| Spent solvent, reagent residues, lost product and rejected fractions | 8,954.9 | Wash liquors, cleavage liquor, precipitation liquor, the 80 % of the eluent that is not pooled, and the 877 g of pooled eluent the freeze dryer removes |
| **Total** | **8,959** | *Calculated*: equals the total purchased, by construction |

**Mass intensity: 8,959 g ÷ 0.96 g = 9,330 kg of purchased material per kg of released compound**
(*calculated*), or 143,600 kg/kg against the plated film alone. **Solvent is 8,455 g of that, 94.4 %;
purchased liquid as a whole is 8,916 g, 99.5 %** (*calculated*; on solvent alone, 8,808 kg/kg). The
library's existing fine-chemical comparison is the same order, and the two comparisons below are each
made on their own basis:

| Basis | This brief | The library's record | Ratio |
| --- | ---: | ---: | ---: |
| Total purchased per kg of product | 9,330 kg/kg | 13,063 kg/kg mean for late-stage and commercial solid-phase peptide processes, from an open industry survey [6] | 0.7 |
| Organic solvent per kg of product | 5,820 kg/kg | 61 kg/kg for the solution-phase dipeptide of brief #1206 [6] | 95 |

The second row is the finding: **a solid-phase, wash-driven route takes about two orders of magnitude
more organic solvent per kg than the solution-phase route the library already models**, while sitting
in the same band as the industrial solid-phase processes. Comparing our 9,330 kg/kg with that 61 kg/kg
would compare everything purchased against organic solvent alone, and is not done here.

### Where the purchased liquid goes

The three blocks below are exclusive and sum to the 8,916 g of **purchased liquid** — solvents plus
the liquid reagents dosed into them, which cannot be split by step without double counting the
piperidine in its DMF and the trifluoroacetic acid in its dichloromethane (the rows are rounded to the
gram). The wash line is a part of the first block, not a fourth block. The dichloromethane of the
cleavage cocktail (0.15 g per well) is counted in the cleavage block, not in the washes, and the DIPEA
in the coupling block.

| Block | g/library | Share of purchased liquid |
| --- | ---: | ---: |
| Synthesis: swelling, deprotection, coupling and washes | 3,891 | 43.6 % |
| — of which the washes alone, every gram of it solvent | 3,085 | 34.6 % |
| Cleavage, precipitation and crude work-up | 644 | 7.2 % |
| Preparative purification (30 mL water + 20 mL acetonitrile per compound) | 4,380 | 49.1 % |
| **Total purchased liquid** | **8,916** | **100 %** |

Taken against the solvent alone (8,455 g), the washes are 36.5 % (*calculated*).

Three checks (*calculated*, and they are checks, not confirmations):

- **Washing is 79 % of the synthesis block**, which is where the inventory is made or saved. The
  reference case spends 30 mL of the 39 mL of liquid charged in the synthesis block on pushing the
  previous reagent out of the resin bed, not on making bonds — and all 30 mL of it is plain solvent,
  never a reagent.
- Synthesis plus cleavage is 50.9 % of the purchased liquid and purification 49.1 %, against the
  52.6 % / 46.3 % / 1.1 % synthesis / purification / isolation split of the industry survey [6]. The
  agreement is close enough to say the shape of the inventory is right and loose enough that it
  proves nothing: our purification charge is a single **ASSUMED** number.
- **Our DMF share is lower than the industry's.** DMF is 54 % of the liquid charged in the synthesis
  and cleavage blocks here, and 60 % of the solvent in them (*calculated*), against the 89.2 % of
  synthesis solvent the survey reports [6]. Part of the gap is the denominator, the rest is that the
  cited laboratory protocols interleave DCM washes. A plant protocol would likely be DMF-only, and
  the dichloromethane inventory would move into DMF.

Published figures for the share of solid-phase synthesis *waste* that comes from the washes are
**OPEN**: the papers we identified sit behind publisher hosts that refused our requests (see the
register). We did not take a number from a search summary.

### Lyophilisation and chilled water

| Load | Arithmetic, all inputs **ASSUMED** | Per library |
| --- | --- | ---: |
| Pooled fraction removed by freeze drying | 10 mL × 0.913 g/mL × 96 | 0.877 kg |
| Sublimation duty | 0.877 kg × 2.83 MJ/kg, the latent heat of water taken for the mixture | 2.48 MJ = 0.69 kWh |
| Electricity for the freeze dryer | **ASSUMED** 3 × the sublimation duty for shelves, condenser and vacuum pump | **about 2.1 kWh** |
| Condenser refrigeration | **OPEN** | — |

The 3× factor is a placeholder, not a measurement, and the condenser load is **OPEN** on purpose: a
freeze-dryer condenser runs tens of degrees below zero, so it is a refrigeration duty and **not** the
library's chilled-water service: `utility-chiller` delivers water at 6 °C. Reporting the condenser as
chilled water would be wrong, and sizing a sub-zero refrigeration unit is outside this brief.
Electricity for the synthesiser, the centrifuge, the preparative pump and the plate handler is
**OPEN**.

### Solvent fate

**What fraction is recovered and what fraction is incinerated is OPEN**, and it is the single
number that would decide this candidate's footprint.

- The streams are not separable by a simple distillation. The wash liquor carries DMF and
  dichloromethane together with piperidine and dibenzofulvene adducts, the cleavage liquor carries
  TFA and scavengers, and the eluent is water/acetonitrile with acid. The two wash solvents boil far
  apart — DMF near 153 °C against about 40 °C for dichloromethane, and acetonitrile near 82 °C
  (**ASSUMED**: the usual handbook values at atmospheric pressure, no source read for them here; the
  library's registry records molar mass and composition for these solvents but no boiling point).
  A wide-boiling cut is not the difficulty; the dissolved amine, acid and adducts are, and no
  openly readable figure for what a library laboratory actually recovers was found.
- No recovery credit is taken here. The screening balance is gross purchased mass.
- If the residues went off site, the chlorinated and fluorinated fraction would not fit
  `chlorinated-residue-incineration-1`, which recovers hydrochloric acid: TFA would put fluorine in
  the flue gas and that entry says nothing about HF. The non-halogenated fraction could in principle
  go to `waste-incineration-1`. Neither is evidence that it does.

## Can this become an entry?

Compared with the library's fine-chemical batch entries, the boundary above is recognisable but the
*plant* is not.

| Entry | What it is | How this candidate differs |
| --- | --- | --- |
| `penicillin-g-1` | 2,000 t/a of one crystalline salt from nine staggered fed-batch fermenters | One product, one train, a year average per kg. Here: 96 products per run, and the year average of any one of them is meaningless |
| `n-bromosuccinimide-1` | 500 t/a of NBS in 1,495 batches on a dedicated train | The first entry written under ADR 0035, and the shape an entry must have: one product, one recipe, one batch size |
| [Peptide manufacture, #1206](1206-peptide-manufacture.md) | L-carnosine by solution-phase coupling, with a solid-phase comparator | The same chemistry family and the same solvent question, already covering the solid-phase comparator for *one* peptide |
| `dmf-1` | 50 kt/a of DMF | **Supplies this candidate.** Its product is the largest organic solvent charge here, 2,447 g per library, 43.8 % of the organic solvent; the largest stream by mass is the 2,871 g of chromatography water |
| `waste-incineration-1`, `chlorinated-residue-incineration-1` | Destruction with energy or HCl recovery | Possible downstream of the waste. Neither covers a fluorinated residue |

**One rule decides it, and two more make the entry impractical.** We state them in that order, and
with what each document actually says.

1. **ADR 0035 decides it.**
   [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) is explicit: a batch or
   semi-batch process folder describes **one dedicated train**, a real multipurpose plant is
   described *as if* the train were dedicated to this product, and **campaigns on a multipurpose
   plant are out of scope** until a later campaign ADR takes up option 1 or 2 of its context
   (CONTRIBUTING.md repeats this in *A batch process*, adding that changeovers between products are
   outside the boundary). A library plant is the limiting case of a multipurpose plant: it runs 96
   products *simultaneously* in one run, so there is no product to dedicate the train to, and the
   changeover cleaning ADR 0035 puts outside the boundary is most of what such a train does between
   libraries. The permitted workaround produces a plant that makes one compound 96 times — which is
   a single-compound solid-phase plant, not combinatorial chemistry. **This exclusion stands on its
   own**, whatever the rest of this section says.
2. **The main product and the functional unit make it impractical.**
   A process lists its main product with `role: main-product` and `inventory_key: product:<id>`
   (CONTRIBUTING.md §3, *Main product*). [docs/registry.md](../registry.md) explains why that
   matters: the main product links producers to consumers in the Atlas graph, the LCI export names
   it as the reference product, the catalog labels the LCA functional unit from it
   ([ADR 0040](../adr/0040-functional-unit-named-from-the-main-product-note.md)), and the catalog
   build warns for a process without one. The library's 96 compounds are co-equal. Declaring one of
   them main and ninety-five co-products is formally possible, but it then needs an allocation of
   the 9 kg of shared solvent and reagents between them — and the bases the library allows do not
   discriminate:
   the released masses are equal by construction, and `chemicals/chemicals.yaml` records no prices,
   so the WBCSD fallback to mass (*Missing prices*) splits every burden into 96 identical
   ninety-sixths. The arithmetic would run; it would carry no information.
3. **The registry makes it costly, not forbidden.**
   Every chemical under `chemistry` must be a slug of `chemicals/chemicals.yaml`, and **new ones are
   added in the same change**, with CAS, InChIKey and ChEBI *where they exist* and properties only
   with a source (CONTRIBUTING.md §3). So a novel compound is not barred — the registry is built to
   take one. What does not scale is the shape: 96 new entries per library, most of them compounds
   with no CAS number and no published property, a fresh 96 for the next library, in a registry
   whose purpose is to be the shared graph that joins one process's product to another's feed. On
   the input side there is nothing to solve: `dimethylformamide`, `dichloromethane`, `methanol`,
   `acetonitrile`, `n-hexane` and `polystyrene` are registered today, and piperidine, trifluoroacetic
   acid, triisopropylsilane, diethyl ether and the Fmoc building blocks would be ordinary additions.

For completeness: [ADR 0002](../adr/0002-one-folder-per-process-single-source.md) is often quoted
here, but it decides repository structure — one folder per process, the folder as the unit that is
added, reviewed and published as a whole, and its slug fixed forever because it is the Atlas URL. It
does not itself say "one product per folder"; that reading comes from ADR 0035's context, which
describes a folder as holding one engineering project (ADR 0002) **and** one product's route. We
rest the argument on ADR 0035 and on the main-product rule, which say it directly.

**A functional unit of "a plate" does not rescue it either.** The disinfection brief could define a
service unit because the service acts on one named stream with one named duty, and its result is
reported per 1,000 m³ of that stream. Here the unit would stand for 96 unnamed molecules whose only
common property is that someone will assay them; the LCI would still have to name a reference product
(point 2), and a plate is a package, not a product — as the factor of 15 between the plated film and
the released mass above shows.

## Open items

| Needed | Why |
| --- | --- |
| One real plate protocol with metered volumes: mL per wash per well, washes per cycle, cleavage and eluent volumes | Every volume in the balance above is **ASSUMED**. The mass intensity moves proportionally |
| Measured released mass and purity per well across a whole plate, and the failure rate | Fixes the functional unit, and tells us what fraction of the solvent is spent on wells that never pass the gate |
| The recovered/incinerated split of the 8.5 kg of spent solvent, measured | The decisive number, and taken as zero recovery here |
| Freeze-dryer and synthesiser electricity, and the condenser refrigeration duty | Both **OPEN**; the 2.1 kWh is a placeholder |
| Whether anyone operates a *dedicated* library train at a stated annual output | Deployment of a library plant as a plant is **unverified**. Vendor collections of 10,000 to 51,000 compounds [4, 5] prove a catalogue, not a train |
| A campaign ADR (ADR 0035's own follow-up, core#166), with a rule for allocating shared equipment and changeovers | Without it, the ADR 0035 exclusion stands and no library plant can be an entry |
| Sources we could not reach | Listed in the register. Recorded as **OPEN**, not retried behind another identity |

## Recommendation

**Close the candidate.** Do not reserve a process ID, do not add a `coverage.yaml` entry, and do not
open a folder. The reason is not that the chemistry is uninteresting — it is that the deliverable
cannot be written down under the library's current rules. **ADR 0035 excludes the plant**: a batch
folder is one dedicated train and campaigns on a multipurpose plant are out of scope. On top of that,
the main-product rule leaves a 96-product library without a reference product to name its functional
unit, and an allocation between 96 equal masses with no registry prices would carry no information. A
folder opened anyway would either describe a dedicated single-compound train, which is not
combinatorial chemistry, or publish a 1/96 allocation dressed as a result.

**What to keep.** The solvent finding is reusable and belongs to the library whether or not this
candidate ever becomes an entry: solid-phase, wash-driven fine chemistry sits near 10⁴ kg of
purchased material per kg, of which about 94 % is solvent, which is about two orders above the
solution-phase routes the library already models, and its inventory is set by wash volume and cycle
count, not by stoichiometry. That belongs in the peptide-manufacture brief
(#1206), which already carries the solid-phase comparator for a single peptide.

**If the candidate is reopened**, it should be reopened as *one* named compound made by solid-phase
synthesis on a dedicated train — a Tier 2 batch entry under ADR 0035, with the wash liquor as a
`per_batch` consumable — and not as a library.

## Source register

All were read in part, at the places cited, and all numbers are restated in our own form. No text,
table or figure is reproduced.

1. R. Liu, X. Li and K. S. Lam, *Combinatorial Chemistry in Drug Discovery*, **Curr. Opin. Chem.
   Biol.** 2017, 38, 117–126, [doi:10.1016/j.cbpa.2017.03.017](https://doi.org/10.1016/j.cbpa.2017.03.017);
   read as the free author manuscript at
   [escholarship.org](https://escholarship.org/content/qt0zw9r98f/qt0zw9r98f_noSplash_c674f72376a2b912961c541f63d60c20.pdf).
   Sections *Computational Chemistry for Combinatorial Library Design*, *Generation of Combinatorial
   Libraries*, *Screening of Combinatorial Libraries* and *Conclusion and Perspectives*. Used for
   what each library method delivers and at what diversity; no numbers from it enter the balance.
2. J. Brango-Vanegas, L. A. Martinho, L. J. Bessa, A. G. Vasconcelos, A. Plácido, A. L. Pereira,
   J. R. S. A. Leite and A. H. L. Machado, *Synthesis of novel sulfide-based cyclic peptidomimetic
   analogues to solonamides*, **Beilstein J. Org. Chem.** 2019, 15, 2544–2551,
   [doi:10.3762/bjoc.15.247](https://doi.org/10.3762/bjoc.15.247). Supporting information §2.1 and
   §3.3, which the file itself places under CC BY 4.0. Source of the resin loading (0.7 mmol/g), the
   coupling equivalents, and the cleavage and precipitation volumes scaled here.
3. S. N. Fischer and A. Geyer, *Assembly of synthetic Aβ miniamyloids on polyol templates*,
   **Beilstein J. Org. Chem.** 2015, 11, 2646–2653,
   [doi:10.3762/bjoc.11.284](https://doi.org/10.3762/bjoc.11.284), CC BY. Supporting information,
   *Solid-phase peptide synthesis*: the 0.1 mmol batch size and the cycle — deprotection, DMF 4× and
   DCM 2×, coupling, DMF 4× and DCM 2× — that fixes the wash count. The volume per wash is not
   stated there and is **ASSUMED** here.
4. University of Colorado Boulder, High-Throughput Screening facility,
   [Compound Libraries](https://www.colorado.edu/lab/hts/compound-libraries). Collection sizes of
   1,200 to 14,400 compounds, reformatting into 96- and 384-well plates, the "greater than 90 %"
   purity statement for the diversity set, and the statement that the compounds are commercially
   available and individually re-orderable. A facility page, not a process source.
5. Thermo Fisher Scientific,
   [High-throughput screening in drug discovery](https://www.thermofisher.com/us/en/home/industrial/pharma-biopharma/drug-discovery-development/screening-compounds-libraries-hit-identification/high-throughput-screening-drug-discovery.html),
   sections *Supply formats* and *Availability and stock quantities*. Vendor statements only: 1 µmol
   dry film per 96-well, 0.25 µmol per 384-well, mass-based plates at ≥ 2 µmol or ≥ 0.5 mg, a
   collection of over 51,000 compounds, and stock availability above 5 mg for about 95 % of it. Used
   for the release form and the retained stock. No purity method is stated there.
6. This library's own [peptide manufacture brief (#1206)](1206-peptide-manufacture.md), source
   register entries 3–5, for the 13,063 kg/kg mean process mass intensity of late-stage and
   commercial solid-phase peptide processes, the 52.6 / 46.3 / 1.1 solvent split and the 89.2 % DMF
   share of synthesis solvent, all from an openly readable industry survey, and for the 61 kg/kg
   organic solvent of its solution-phase dipeptide. **We did not re-read the underlying survey
   today** — the host answered our request with a browser check — so these figures are carried over
   on the authority of brief #1206 and must be re-verified before any design value is taken from
   them.

**Not reached, so OPEN.** A 2022 *Green Chemistry* critical review on the sustainability of peptide
manufacturing (repository copy, 403), the 2023 *Nature Communications* paper on eliminating washes in
solid-phase peptide synthesis (redirected to a sign-in page), a 2026 *Green Chemistry* paper listed
as open access (403), a PubMed Central article on macroporous resins with green solvents (browser
check), a ChemRxiv preprint on N-to-C peptide synthesis (403), and one Beilstein supporting-information
file (404). Each was requested once, with our own user agent; none was retried behind a different
identity or another endpoint of the same service. Their wash-share, process-mass-intensity and
solvent-recovery figures therefore stay **OPEN** in this brief.

**Encyclopedia records:** [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Combinatorial
Chemistry*. The title and the issue's scope note only. No chapter text, table, figure or value was
read or used.
