# Synthetic oligonucleotides and in vitro transcribed mRNA

Sourcing brief for [#1655](https://github.com/ChemE-as-Code/process-library/issues/1655), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value nobody has sourced yet, and *calculated* our own arithmetic.

## Decision

**Reference product: bulk mRNA drug substance made by in vitro transcription (IVT) from a purchased linearised DNA template, purified to a frozen aqueous bulk. Solid-phase phosphoramidite synthesis of a therapeutic oligonucleotide stays a named variant with a sketched boundary and no balance.**

The issue carries two products. They share almost nothing: one is a stepwise organic synthesis dominated by solvent, the other an enzymatic reaction dominated by buffer, water and single-use plastic. Only one of them can be the first entry, and the choice here is made on evidence, not on which is larger:

1. **Only the mRNA route has an open, process-resolved inventory.** [A] publishes a full foreground life-cycle inventory of a simulated BNT162b2 drug-substance plant, normalised to 1 g of mRNA, under CC BY 4.0 — every reagent, buffer, cleaning chemical, membrane, utility and waste stream with a number against it (Tables S43 and S44). [B], by an overlapping group, gives the scale, titre and loss assumptions behind that model class. Nothing comparable exists in the open literature for industrial solid-phase oligonucleotide synthesis (SPOS): what [C] can report of SPOS is a single aggregate process mass intensity and a range of phosphoramidite equivalents.
2. **It reuses the library's only biopharmaceutical entry.** `monoclonal-antibody-1` already carries single-use handling, buffer and water-for-injection sizing from column volumes, tangential-flow filtration, a packed-bed chromatography step and a batch recipe. The mRNA train is the same skeleton with a different reaction at the front.
3. **The chemistry needs no new reactor model.** IVT is one isothermal enzymatic batch reaction with a stoichiometry we can write down and check (below). SPOS is 60 to 180 sequential column operations per batch, which core has no step model for.

Three findings matter most:

1. **Buffer and cleaning water, not reagents, make the mass.** Summing the process materials of [A, Table S43] gives about 335 kg of input per g of mRNA, of which phosphate-buffered saline alone is 267 kg/g; adding the on-site cleaning solution takes the count to about 543 kg per g, that is **543,000 kg per kg of mRNA** (*calculated*). The chemical-synthesis route the issue starts from runs at about 4,300 kg/kg for a 20-mer [C, §3.7]. These are two different worlds and the brief should not pretend one metric ranks them.
2. **The capping reagent is charged far above its stoichiometry and dominates cost.** In [A]'s inventory the 100 mM cap-analogue solution is charged at essentially the same molarity as each nucleoside triphosphate — about one cap per four nucleotides incorporated (*calculated*) — while one cap per chain of a few thousand nucleotides is what the product needs. It is 44.6 % of the annual bulk-material cost of the stainless-steel facility [A, Table S15].
3. **The published triphosphate charge is at or below its own stoichiometric floor.** The charge works out at 3.03 mmol of triphosphate per g of drug substance against a stoichiometric need of 3.08 mmol/g (*calculated*), that is 98.6 % of the minimum, while [B] assumes 44 % combined downstream and formulation losses. The two cannot both hold. Something in the conversion from a 100 mM solution mass to moles, or in where the losses are applied, is unresolved — see [Weakest numbers](#weakest-numbers).

## Product definition

| Property | Reference product | Status |
| --- | --- | --- |
| Identity | Single-stranded, 5′-capped, 3′-polyadenylated, nucleoside-modified messenger RNA | [A], summary |
| Chain length | A few thousand nucleotides | **OPEN**; no length is stated in [A] or [B] and no open source was found for the reference construct |
| Uridine | N1-methylpseudouridine in place of uridine (nucleoside-modified) | [A, Table S43] charges a "modified UTP"; [B, Table 1] separates modified from wild-type UTP vaccines |
| Form at the boundary | Frozen aqueous bulk | **ASSUMED**. [A] stops at bulk lipid-nanoparticle-formulated drug substance instead, see below |
| Identity, purity, integrity and residual limits | **OPEN** | No specification from an openly licensed source. Double-stranded RNA, residual template DNA, residual T7 polymerase, capping efficiency and poly(A) length are the named attributes in the field; none has a sourced limit here |
| Dose basis used by the sources | 30 µg of mRNA per dose | [A], goal and scope; [B, Table 1] spans 0.1 to 100 µg per dose |

**The reference boundary stops short of [A]'s.** [A]'s functional unit is 1 g of mRNA contained in *bulk mRNA–lipid-nanoparticle drug substance*: its inventory therefore includes ethanol (1.598 kg/g), an ionisable lipid (0.007 kg/g), cholesterol (0.003 kg/g), a PEG lipid (0.001 kg/g), a phospholipid (0.002 kg/g), sucrose and the citrate buffer of the particle step [A, Table S43]. Lipid nanoparticle formulation is kept **outside** the reference boundary here because the ionisable lipid is proprietary, has no openly published synthesis and would make the entry's largest single material a black box; those lines must be stripped from [A]'s inventory before it is used for the reference product, and the brief does so explicitly where it matters.

## Routes compared

| Route | Open evidence | Decision |
| --- | --- | --- |
| **Enzymatic in vitro transcription** from a linearised plasmid template with T7 RNA polymerase, co-transcriptional capping, DNase digestion and a filtration/chromatography train | Full normalised inventory of a simulated five-facility plant [A, Tables S43, S44]; scale, titre and loss assumptions [B] | **Selected** |
| Solid-phase phosphoramidite synthesis on controlled-pore glass, cycle of detritylation, coupling, capping, oxidation or sulfurisation, then cleavage, deprotection and chromatography | Process mass intensity about 4,300 kg/kg for a 20-mer, about 200 kg/kg per nucleotide, and 2–3 or more equivalents of phosphoramidite at large scale, both as reported in [C, §3.7]; chemistry and purification principles in [D, §7] | **Variant**, sketched below. No open per-cycle reagent or solvent charge was found |
| Liquid-phase synthesis on a soluble 4-arm PEG support with membrane diafiltration between cycles | Gram-scale experimental route with its own measured numbers: 1.5 equivalents of phosphoramidite, about 72 % crude purity for an 18-mer, 5 diavolumes per extension, nanofiltration at 750 Da and 10 bar or ultrafiltration at 2 kDa and 5 bar in acetonitrile, process mass intensity 718 kg/kg falling to 108 with 85 % solvent recovery, 103 at 5 % w/v and 16 with both [C] | **Variant.** The best-documented chemical route, but gram scale only |
| Convergent liquid-phase synthesis with precipitation | Process mass intensity about 63 kg/kg at kilogram scale, as reported in [C, §3.7] | Noted. Primary source not read |
| Template-independent enzymatic synthesis | Named as a developing alternative in [D, §7.4] | Out of scope. No process data |

## Boundary and basis

| Item | Reference value | Status |
| --- | --- | --- |
| Functional unit | 1 g of mRNA in purified bulk drug substance | Follows [A]'s functional unit, less the formulation step |
| Batch output | about 156 g of mRNA per batch | *calculated* from [A]: 5,509,294 g over five facilities and 20 years at 1,770 batches a year |
| Plant output | about 55 kg of mRNA a year per facility, 275 kg a year over the five modelled facilities | *calculated* from [A], consistent with its 9.2 billion doses a year at 30 µg |
| Batch duration | 59 h, batches overlapping | [A], production capacity |
| Operating profile | 345 days a year, 1,770 batches a year over five facilities for the stainless-steel case and 1,850 for the single-use case | [A], production capacity |
| Transcription titre | 5 g/L baseline, 4 to 6 g/L examined | [B], §2.2 and §3.2 |
| Combined downstream and formulation loss | 44 % | [B], Figure 1 legend |
| Transcription scale | 30 L bioreactor working volume assumed as the scalability limit | [B], §2.2. **ASSUMED** by that source, not measured |
| Site | Generic; [A] adds Spain and South Korea electricity cases | [A], regional sensitivity |
| Reaction temperature, time, pH and magnesium concentration | **OPEN** | Neither source states the IVT operating window |

- **In:** linearised plasmid DNA template, the four nucleoside triphosphates with the modified uridine triphosphate, cap analogue, T7 RNA polymerase, inorganic pyrophosphatase, RNase inhibitor, DNase I, Tris, magnesium chloride, potassium chloride, calcium chloride, spermidine, dithiothreitol, sodium acetate, phosphate-buffered saline, RNase-free and process water, sodium hydroxide, clean steam, power.
- **Inside:** buffer and reagent make-up, the transcription reactor, DNase digestion, first tangential-flow filtration, chromatographic polishing on a core-bead resin, second tangential-flow filtration, sterile dead-end filtration, hold vessels, cleaning and sterilisation in place for the reusable case, single-use assembly handling for the disposable case.
- **Out:** purified mRNA bulk, process wastewater, spent membranes and filters, spent plastics, pyrophosphate-bearing permeate.
- **Excluded, with reasons:**
  - **Plasmid template manufacture and linearisation.** Bought in at 1 mg/mL. It is an *E. coli* fermentation with its own lysis and purification train, closer to [#1613](https://github.com/ChemE-as-Code/process-library/issues/1613) than to this entry, and the reference inventory treats it as a purchased solution [A, Table S43].
  - **Enzyme manufacture** (T7 polymerase, pyrophosphatase, DNase I, RNase inhibitor). Purchased solutions in [A]; belongs with [#969](https://github.com/ChemE-as-Code/process-library/issues/969) and [#971](https://github.com/ChemE-as-Code/process-library/issues/971).
  - **Cap analogue and triphosphate manufacture.** Purchased. Their synthesis is the nucleoside and nucleotide chemistry that #1655 itself says should be scoped separately.
  - **Lipid nanoparticle formulation.** Reason above. It is inside [A]'s boundary, so its lines must be removed, not ignored.
  - **Fill and finish, cold chain, packaging.** Outside [A]'s and [B]'s scope too; the bottleneck argument in [B, §3.4] is about this step and is worth keeping as a note, not as a balance.

## Selected process

1. **Make up buffers and reagent solutions.** Tris-HCl, magnesium chloride, potassium chloride, calcium chloride, spermidine, dithiothreitol, sodium acetate and phosphate-buffered saline, in RNase-free water.
2. **Transcribe.** Charge the linearised template, the four triphosphates, the cap analogue, T7 RNA polymerase, pyrophosphatase and RNase inhibitor into the reactor and hold. Pyrophosphatase is there to hydrolyse the pyrophosphate that every coupling releases and so keep magnesium pyrophosphate from precipitating.
3. **Digest the template.** DNase I.
4. **First tangential-flow filtration.** Removes unreacted triphosphates, cap, salts and nucleotide fragments.
5. **Polish by chromatography.** A core-bead resin, charged at 0.019 L per g of mRNA and treated as reusable with its material amortised over the cycles [A, filtration and membrane consumables].
6. **Second tangential-flow filtration and buffer exchange.**
7. **Sterile dead-end filtration** into the bulk container, 0.013 cartridges per g of mRNA [A, Table S43].
8. **Clean and sterilise** (stainless-steel case) or **discard the flow path** (single-use case).

The unit names are those of [A]'s simulation (seed/inoculum vessel, IVT product hold, TFF-1, column, TFF-2, formulation hold, two dead-end filters), read from its equipment tables [A, Tables S12, S13 and the stream list of Table S13]. Step yields per unit are **OPEN**: [B] gives only the 44 % combined loss, and [A] reports no split.

## Screening balance

### Transcription stoichiometry (*calculated*)

Each nucleotide added consumes one triphosphate and releases one pyrophosphate. Molar masses from the molecular formulas with standard atomic weights [E]: ATP C₁₀H₁₆N₅O₁₃P₃ 507.18, CTP C₉H₁₆N₃O₁₄P₃ 483.16, GTP C₁₀H₁₆N₅O₁₄P₃ 523.18, N1-methylpseudouridine-5′-triphosphate C₁₀H₁₇N₂O₁₅P₃ 498.17, pyrophosphate H₄P₂O₇ 177.97 g/mol.

**ASSUMED:** the four bases are incorporated in equal numbers, which is what [A]'s equal triphosphate charges imply, and the 5′ terminus and cap are a negligible part of the mass.

- Average triphosphate 502.92 g/mol; average residue in the chain 502.92 − 177.97 = **324.95 g/mol**.
- **1.55 kg of triphosphate per kg of mRNA** at complete conversion, releasing **0.55 kg of pyrophosphate per kg of mRNA**.
- With wild-type uridine triphosphate the ratio is 1.55 as well (499.41 and 321.44 g/mol).

That 0.55 kg/kg of pyrophosphate is why pyrophosphatase is dosed, and it is the magnesium sink a later model has to close.

### Reagents against that floor (*calculated* from [A, Table S43], 5,509,294 g of mRNA basis)

**ASSUMED:** the stated solution molarities are per litre and the solutions have a density of 1.00 kg/L; neither is given.

| Input | [A]'s charge | Per g of mRNA | Check |
| --- | --- | --- | --- |
| Each of ATP, CTP, GTP, modified UTP, as 100 mM solution | 41,800 kg | 7.59 g of solution, 0.759 mmol | Four together 3.03 mmol/g against the 3.08 mmol/g floor above: **98.6 % of the stoichiometric minimum** |
| Cap analogue, as 100 mM solution | 42,500 kg | 7.71 g of solution, 0.771 mmol | One cap per 3.9 nucleotides incorporated |
| Linearised DNA template, 1 mg/mL | 52,200 kg | 9.47 g of solution | **9.5 mg of template per g of mRNA**, an RNA-to-DNA mass ratio of about 105 |
| T7 RNA polymerase solution | 17,400 kg | 3.16 g | Concentration not stated: **OPEN** |
| Pyrophosphatase solution | 41,800 kg | 7.59 g | Concentration not stated: **OPEN** |
| DNase I solution | 1,000 kg | 0.18 g | Concentration not stated: **OPEN** |

### Where the mass is (per g of mRNA, stainless-steel case [A, Table S43])

| Stream | kg per g of mRNA | Share of the 543 kg/g count |
| --- | --- | --- |
| Phosphate-buffered saline | 267.39 | 49 % |
| On-site dilution water for the 0.5 M cleaning solution | 204.24 | 38 % |
| 250 mM potassium chloride solution | 28.09 | 5 % |
| Process water for sterilisation in place and routine use | 22.76 | 4 % |
| Sodium citrate buffer | 7.02 | formulation side |
| Sodium acetate solution | 5.68 | 1 % |
| Active sodium hydroxide for the cleaning solution | 4.17 | 0.8 % |
| Tris-HCl 1× buffer | 1.76 | 0.3 % |
| Ethanol | 1.60 | formulation side |
| All reagents, enzymes, template, lipids and sucrose together | about 0.11 | 0.02 % |

Totals (*calculated*): process materials **334.75 kg/g**, with the cleaning solution **543.15 kg/g**. Clean steam is a further 22.91 kg/g and process wastewater leaves at 225.56 kg/g [A, Table S43]. Strip the formulation lines (ethanol, the four lipids, citrate, sucrose) and the count falls by about 8.6 kg/g, that is under 2 %: the boundary question above changes the cost and the chemistry, not the mass.

### What dominates the inventory

- **For the stainless-steel case, cleaning.** Sodium hydroxide production is 52.5 MJ/g of mRNA and 81 % of the primary-production energy; electric clean-steam generation is 55.1 MJ/g and 95 % of operational energy; together about 82 % of the configuration's life-cycle energy and 84 % of its emissions [A, contribution structure]. Total 131 MJ/g and 11.9 kg CO₂-equiv/g.
- **For the single-use case, plastic.** 5.7 kg of LDPE per g of mRNA against 0.26 kg of PTFE, roughly 23 times the polymer of the stainless-steel case on this functional unit; polymer production and conversion are 193 and 28.4 MJ/g, about 94 % of the total 235 MJ/g, and 17.7 of the 21.2 kg CO₂-equiv/g [A, material demand and life-cycle results]. Wastewater drops from 225.56 to 2.37 kg/g.
- **For cost, the purchased reagents.** Raw materials are 88 % of operating cost for the stainless-steel case and 72 % for the single-use case; within bulk materials the cap analogue is 44.6 %, the modified uridine triphosphate 22.2 %, the DNA template 13.4 %, T7 polymerase 5.5 % and pyrophosphatase 3.0 % [A, Table S15].

**How a later dataset should handle it.** The exchange that decides the answer is the one neither source characterises: [A] states plainly that production of the transcription reagents, enzymes, lipids, buffers, salts and solvents and the supplier sterilisation of single-use assemblies are inventoried but left uncharacterised, and are excluded from its quantified totals. A dataset built here must either carry those as cut-offs and say so, or build them — and the cap analogue and modified triphosphate, which are a two-thirds share of material cost, are exactly the ones with no open synthesis. Do not take the 131 and 235 MJ/g as a cradle-to-gate result for mRNA; they are an equipment-and-utilities comparison under a declared cut-off. The disposable-versus-reusable choice is a configuration flag, not a variant of the chemistry, and should be modelled as one, with the cleaning-solution concentration (0.1, 0.5 and 1.0 M were tested) and bag sizes as the levers [A, sensitivity analysis].

## Named variant: solid-phase phosphoramidite synthesis

Boundary sketch only; nothing is balanced.

- **In:** 5′-protected nucleoside phosphoramidites, a functionalised controlled-pore-glass or polystyrene support, an activator, a capping pair, an oxidant or sulfurising agent, a dichloroacetic acid detritylation solution, acetonitrile, ammonia or amine deprotection reagents, chromatography solvents and buffers.
- **Inside:** synthesiser columns with reagent and solvent delivery, the repeated detritylate–couple–cap–oxidise cycle, cleavage from the support, base, phosphate and 2′-hydroxyl deprotection, reversed-phase or ion-exchange chromatography, desalting, lyophilisation.
- **Out:** purified oligonucleotide, spent support, solvent to recovery or incineration, aqueous waste.
- **Excluded:** phosphoramidite monomer and support manufacture, conjugation, fill and finish.
- **What is sourced:** process mass intensity about 4,300 kg/kg for a 20-mer, about 200 kg/kg per nucleotide, and 2 to 3 or more equivalents of phosphoramidite at large scale, both as reported in [C, §3.7]. The two figures in that sentence are not dimensionally consistent with each other in the source's own wording — 4,300 for a 20-mer is 215 per nucleotide, yet the same section calls 718 kg/kg a per-nucleotide figure for its own route. Treat them as order-of-magnitude benchmarks, not as a balance.
- **What is missing:** per-cycle charges of amidite, activator, capping reagents, oxidant and acetonitrile; wash volumes per column volume; loading of the support in µmol/g; the shortmer distribution that #1655 names as the quality driver; the split of solvent between synthesis and chromatography; any scale above grams for the liquid-phase alternative; solvent recovery rates other than the 85 % acetonitrile figure [C] attributes to a third party.

A brief that chose this as its reference product would have to mark almost every number **ASSUMED**. That is the reason it is the variant.

## Overlap and reuse in this library

| Record checked | Result |
| --- | --- |
| `coverage.yaml` | No entry for mRNA, RNA, oligonucleotides, nucleotides, plasmid DNA or vaccines. Nothing to extend; a new entry would be needed |
| `chemicals/chemicals.yaml` | No nucleotide, nucleoside, cap analogue or RNA slug. Sucrose and ethanol are present; the triphosphates, spermidine, dithiothreitol, Tris and the lipids are not |
| `processes/monoclonal-antibody-1` | The closest template and the intended one: single-use consumables, buffer and water-for-injection sizing from column volumes, depth and virus filtration, a chromatographic capture-and-polish train, UF/DF, a batch recipe and a preliminary gate-to-gate inventory. `maturity: concept`, `validation.status: unreviewed` |
| `docs/discovery/1460-bioprocess-medium-cip-sip.md` | Owns the medium, cleaning-in-place and sterilisation-in-place accounting question. Its decision — keep the accounting block in the consuming entry and report one consuming batch with separate counts per cleaning and sterilisation cycle — is the one to follow here, and [A]'s split of cleaning sodium hydroxide from its carrier and dilution water is exactly that accounting |
| [#1611](https://github.com/ChemE-as-Code/process-library/issues/1611) vaccine manufacture, [#1613](https://github.com/ChemE-as-Code/process-library/issues/1613) recombinant protein | No brief under `docs/discovery/` for either at the time of writing. #1613 should own plasmid template manufacture; #1611 is the application, and the fill-to-finish bottleneck argument of [B, §3.4] belongs there |
| [#1206](https://github.com/ChemE-as-Code/process-library/issues/1206) peptide manufacturing | The solid-phase analogue. If the phosphoramidite variant is ever taken up it should share a cycle model with that entry, not with this one |
| Core chromatography and ion-exchange steps ([ChemE-as-Code/core#450](https://github.com/ChemE-as-Code/core/issues/450)) | The polishing step depends on it. Tangential-flow filtration as a sized unit is a separate gap, not covered by a column step |

## Simulation basis

| Item | Status |
| --- | --- |
| Feeds and products, rates and basis | Partly sourced. Per-gram charges of every reagent from [A, Table S43]; 156 g per batch and 55 kg a year per facility *calculated*. Solution concentrations behind the reagent masses are **OPEN** |
| Reactions and stoichiometry | **Sourced here by calculation**: 1.55 kg of triphosphate and 0.55 kg of released pyrophosphate per kg of mRNA. Conversion of triphosphate per pass, capping efficiency and the fraction of chains that are full-length are **OPEN** |
| Reactor | Batch, aqueous, single phase until pyrophosphate precipitates. 30 L working volume as a scalability assumption [B]; temperature, time, pH and magnesium window **OPEN** |
| Separation train | Units in order are sourced from [A]'s equipment tables. Key splits, step yields and specifications are **OPEN** apart from the 44 % combined loss [B] |
| Utilities | 0.589 kWh of process electricity, 22.91 kg of clean steam and 0.154 kWh of cleanroom electricity per g of mRNA for the stainless-steel case; 0.588 kWh, 0.154 kg and 0.247 kWh for the single-use case [A, Tables S43, S44] |
| Property model | Aqueous electrolyte solutions with a macromolecular solute. No vapour-liquid equilibrium is needed inside the boundary. The real modelling problems are membrane rejection, resin capacity and magnesium pyrophosphate solubility, none of which core has |
| Wastes, co-products, materials of construction, hazards | Wastewater 225.56 kg/g (stainless steel) or 2.37 kg/g (single use); spent PTFE membranes 0.093 and 0.168 kg/g to recycling, landfill and incineration in the proportions of [A, Table S43]. No co-product |

## Hazards

Nothing in the boundary is a severe process hazard: the reaction is aqueous, isothermal and at ambient pressure, and the largest chemical inventories are buffer salts and 0.5 M sodium hydroxide cleaning solution. The real exposures are elsewhere and are **OPEN**: ethanol in the excluded formulation step, the occupational and containment regime for a biological drug substance, and dithiothreitol and spermidine handling. No hazard classification was taken from any source for this brief.

## Open questions

1. Is the reference product the purified mRNA bulk, as set here, or the bulk lipid-nanoparticle drug substance, as in [A]? A decision is needed before any balance is written, because it decides whether a proprietary lipid sits inside the entry.
2. Which chain length and construct? Everything per-chain — cap stoichiometry, template demand, poly(A) — scales with it, and no open source gives it for the reference construct.
3. Where are the 44 % losses incurred? Without a split per unit there is no recovery to validate.
4. What are the real solution concentrations behind [A]'s reagent masses? Without them the enzyme and template charges cannot be converted into kg of active material.
5. Reusable or disposable as the reference configuration? [A] shows the choice swings life-cycle energy by about 80 % and reverses the capital-to-operating cost balance.
6. Should the entry carry the uncharacterised reagent production as cut-offs, and if so, does the library's publication rule allow a dataset whose largest cost item is a declared cut-off?

## Weakest numbers

- **The triphosphate charge against its own stoichiometry.** 98.6 % of the stoichiometric minimum (*calculated*) cannot coexist with 44 % downstream losses [B]. Either the losses are applied after the reagent charge in the source model, or the solutions are not 100 mM in the sense assumed here, or the two sources describe different cases. Resolve this before any balance is believed.
- **One cap per 3.9 nucleotides** (*calculated*). Large molar excesses are normal for co-transcriptional capping, but a factor of roughly a thousand over the per-chain need deserves a check against a protocol, not an inference from a cost table.
- **The 30 L scalability limit** [B]. An explicit assumption of a 2020 paper written during a pandemic, carried forward ever since. [A]'s own equipment list has vessels of 1,421 and 8,796 L, so the limit plainly applies to the transcription step alone, and which vessel in that list is the transcription reactor is not stated.
- **Every life-cycle figure in [A]** is under a cut-off that excludes the production of the reagents, enzymes, lipids, buffers, salts and solvents. The numbers are sound for the equipment-and-utilities question they were built for and wrong for any other.
- **The solid-phase route's 4,300 kg/kg** is a second-hand aggregate with inconsistent per-nucleotide wording in the source that reports it.

## Next deliverable

**A block-flow diagram with a closed screening balance for the purified-mRNA boundary, on a basis of 1 g of mRNA and one 156 g batch**, taking the reagent charges from [A] and the stoichiometry from the calculation above, and reporting the triphosphate inconsistency as an unresolved check rather than smoothing it away. That is one step, not a process folder: no ID should be reserved, no `coverage.yaml` entry added and no dataset built until questions 1, 3 and 4 above have an answer.

What would unlock the step after that: a protocol-level source for the transcription operating window and the cap and triphosphate concentrations; any open source for step yields across the filtration and chromatography train; and the chain length of a named reference construct. Until those exist, a tier-2 entry here would be a recipe copied from one simulation study, and the library's own rule — that `maturity` and `validation.status` be honest — would make it `concept, unreviewed` at best.

## Source register

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| A | J. Z. Lian, A. Nair, L. Clarke, K. Ma, S. Cucurachi, Z. Kis and F. Meng, *Life cycle environmental assessment of stainless-steel and single-use technologies for mRNA vaccine manufacturing*, Cell Reports Sustainability 4, 100928, 2027 (online 23 November 2026), [doi:10.1016/j.crsus.2026.100928](https://doi.org/10.1016/j.crsus.2026.100928). Read as the [published version deposited in White Rose Research Online](https://eprints.whiterose.ac.uk/id/eprint/248917/), article plus supplemental methods. Cited by named section and by supplemental table number | Every per-gram charge, the equipment and unit list, batch duration and count, annual output, the material and consumable cost shares, the energy and emission results and the declared cut-off | CC BY 4.0 |
| B | Z. Kis, C. Kontoravdi, R. Shattock and N. Shah, *Resources, Production Scales and Time Required for Producing RNA Vaccines for the Global Pandemic Demand*, Vaccines 9(1):3, 2021, [doi:10.3390/vaccines9010003](https://doi.org/10.3390/vaccines9010003) (correction: Vaccines 9(3):205). Read, §2.2 and §3 | The 5 g/L titre and its ±20 % band, the 44 % combined downstream and formulation loss, the 30 L scalability assumption, the dose range, the platform description and the fill-to-finish bottleneck argument | CC BY 4.0 |
| C | R. Kelly, C. Parga and S. Ferguson, *Scalable Membrane Enabled One-Pot Liquid-Phase Oligonucleotide Synthesis*, Org. Process Res. Dev. 29, 1577–1592, 2025, [doi:10.1021/acs.oprd.5c00117](https://doi.org/10.1021/acs.oprd.5c00117). Read as the full text at [PMC12186683](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12186683/), §3.7 and the membrane conditions table | The solid-phase and liquid-phase process mass intensities, the phosphoramidite equivalents of both, the membrane pressures, solvent, diavolume count and crude purity of its own route | CC BY 4.0 (ACS AuthorChoice) |
| D | [Nucleic Acids, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a18_001.pub3), §7 | The scope pointer of #1655: the synthesis strategies, protecting groups, support functionalisation and purification principles, and that template-independent enzymatic synthesis is a developing alternative. **No value is taken from it** | All rights reserved. Named as the chapter to read, not reproduced |
| E | IUPAC Commission on Isotopic Abundances and Atomic Weights, [standard atomic weights](https://www.ciaaw.org/atomic-weights.htm) | Atomic masses for the molar masses computed above | Facts, used in our own arithmetic |

No value from a licensed database, no table, figure or passage from any source, and no vendor document is reproduced here. Where a number is quoted it is quoted as reported, with its section. Data under CC BY 4.0.
