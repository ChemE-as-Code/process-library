# Synthetic oligonucleotides and in vitro transcribed mRNA

Sourcing brief for [#1655](https://github.com/ChemE-as-Code/process-library/issues/1655), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value nobody has sourced yet, and *calculated* our own arithmetic.

**Every quantity taken from [A] is a formulated-product benchmark.** [A]'s functional unit is 1 g of mRNA contained in *bulk mRNA–lipid-nanoparticle drug substance*, so its batch output, plant output and whole per-gram inventory are per g of mRNA in the formulated product. The reference product chosen below stops earlier, at the purified mRNA bulk before formulation. The two bases are not the same, and nothing in [A] or [B] converts between them: [B]'s 44 % loss is explicitly a *combined* downstream and formulation figure with no split, so the formulation-step yield that would rebase [A]'s numbers is **OPEN**. Those numbers are quoted here as benchmarks on [A]'s basis and are marked as such at each use; the pre-formulation per-gram basis of the reference product is **OPEN** until that split is sourced.

## Decision

**Reference product: bulk mRNA drug substance made by in vitro transcription (IVT) from a purchased linearised DNA template, purified to a frozen aqueous bulk. Solid-phase phosphoramidite synthesis of a therapeutic oligonucleotide stays a named variant with a sketched boundary and no balance.**

The issue carries two products. They share almost nothing: one is a stepwise organic synthesis dominated by solvent, the other an enzymatic reaction dominated by buffer, water and single-use plastic. Only one of them can be the first entry, and the choice here is made on evidence, not on which is larger:

1. **Only the mRNA route has an open, process-resolved inventory.** [A] publishes a full foreground life-cycle inventory of a simulated BNT162b2 drug-substance plant, normalised to 1 g of mRNA, under CC BY 4.0 — every reagent, buffer, cleaning chemical, membrane, utility and waste stream with a number against it (Tables S43 and S44). [B], by an overlapping group, gives the scale, titre and loss assumptions behind that model class. Nothing comparable exists in the open literature for industrial solid-phase oligonucleotide synthesis (SPOS): what [C] can report of SPOS is a single aggregate process mass intensity and a range of phosphoramidite equivalents.
2. **It reuses the library's only biopharmaceutical entry.** `monoclonal-antibody-1` already carries single-use handling, buffer and water-for-injection sizing from column volumes, tangential-flow filtration, a packed-bed chromatography step and a batch recipe. The mRNA train is the same skeleton with a different reaction at the front.
3. **The chemistry needs no new reactor model.** IVT is one aqueous enzymatic batch reaction with a stoichiometry we can write down and check (below); its operating window is **OPEN**. SPOS repeats a detritylate–couple–cap–oxidise column cycle once per nucleotide, over the 15 to 25 nucleotides of a typical therapeutic oligonucleotide [C, §1], and core has no step model for such a cycle.

Three findings matter most:

1. **Buffer and cleaning water, not reagents, make the mass.** Summing the process materials of [A, Table S43] gives about 335 kg of input per g of mRNA in formulated drug substance, of which phosphate-buffered saline alone is 267 kg/g; adding the on-site cleaning solution takes the count to about 543 kg per g, that is **543,000 kg per kg of formulated-basis mRNA** (*calculated*). Both are benchmarks on [A]'s formulated functional unit; the same count per g of *purified bulk* is **OPEN**. The chemical-synthesis route the issue starts from runs at about 4,300 kg/kg for a 20-mer [C, §1]. These are two different worlds and the brief should not pretend one metric ranks them.
2. **The capping reagent is charged far above its stoichiometry and dominates cost.** In [A]'s inventory the 100 mM cap-analogue solution is charged at essentially the same molarity as each nucleoside triphosphate — about one cap per four nucleotides incorporated (*calculated*) — while the product needs one cap per chain. How large an excess that is depends on the chain length, which is **OPEN**, so no factor is given here; see [Weakest numbers](#weakest-numbers). The cap analogue is 44.6 % of the annual bulk-material cost of one stainless-steel facility [A, Table S15, "100 mM Cl_CapAU" line].
3. **The published triphosphate charge is at or below its own stoichiometric floor.** The charge works out at 3.03 mmol of triphosphate per g of mRNA in formulated drug substance against a stoichiometric need of 3.08 mmol/g on that same basis (*calculated*), that is 98.6 % of the minimum, while [B] assumes 44 % combined downstream and formulation losses. The two cannot both hold. Something in the conversion from a 100 mM solution mass to moles, or in where the losses are applied, is unresolved — see [Weakest numbers](#weakest-numbers).

## Product definition

| Property | Reference product | Status |
| --- | --- | --- |
| Identity | Single-stranded, 5′-capped, 3′-polyadenylated, nucleoside-modified messenger RNA | [A, Table S43] charges a cap analogue and a modified uridine triphosphate; the modelled construct is BNT162b2 [A, Table S22] |
| Chain length | Not set here | **OPEN**; no length is stated in [A] or [B] and no open source was found for the reference construct, so every per-chain quantity in this brief is left open too |
| Uridine | N1-methylpseudouridine in place of uridine (nucleoside-modified) | [A, Table S43] charges a "modified UTP"; [B, Table 1] separates modified from wild-type UTP vaccines |
| Form at the boundary | Frozen aqueous bulk, before lipid-nanoparticle formulation | **ASSUMED**. [A] stops at bulk lipid-nanoparticle-formulated drug substance instead, see below |
| Conversion from [A]'s basis to this one | Not available | **OPEN**. The formulation-step yield is inside [B]'s combined 44 % downstream-and-formulation loss and is not split out, so no [A] per-gram figure can be restated per g of purified bulk |
| Identity, purity, integrity and residual limits | **OPEN** | No specification from an openly licensed source. Double-stranded RNA, residual template DNA, residual T7 polymerase, capping efficiency and poly(A) length are the named attributes in the field; none has a sourced limit here |
| Dose basis used by the sources | 30 µg of mRNA per dose | [A], Results, "Production capacity and operating profile"; [B, Figure 1A and Table 1] span 0.1 to 100 µg per dose |

**The reference boundary stops short of [A]'s.** [A]'s functional unit is 1 g of mRNA contained in *bulk mRNA–lipid-nanoparticle drug substance*: its inventory therefore includes the sodium citrate buffer of the particle step (7.02 kg/g), ethanol (1.598 kg/g), an ionisable lipid (0.007 kg/g), cholesterol (0.003 kg/g), a PEG lipid (0.001 kg/g), a phospholipid (0.002 kg/g) and sucrose [A, Table S43]. Lipid nanoparticle formulation is kept **outside** the reference boundary here because the ionisable lipid is proprietary and has no openly published synthesis, so it could only enter a dataset as a cut-off. It is not the entry's largest material by mass: at 0.007 kg/g it is well below the two largest formulation lines, sodium citrate buffer at 7.02 kg/g and ethanol at 1.598 kg/g, and four orders of magnitude below phosphate-buffered saline (267 kg/g), the largest material inside the boundary either way [A, Table S43]. Nor is it the largest cost item — that is the cap analogue [A, Table S15]. The reason is its opacity, not its size.

**What that costs us is the basis.** Those formulation lines must be stripped from [A]'s inventory before it is used for the reference product, and the brief does so where it matters. But stripping inputs does not rebase a per-gram figure: [A]'s denominator is 1 g of mRNA *leaving* formulation, and the mRNA entering it is more than that by the formulation-step loss, which [B] reports only inside a combined 44 % figure. So the whole per-gram inventory, the batch output and the plant output stay **OPEN** on the reference product's own pre-formulation basis, and are quoted below only as [A]-basis benchmarks.

## Routes compared

| Route | Open evidence | Decision |
| --- | --- | --- |
| **Enzymatic in vitro transcription** from a linearised plasmid template with T7 RNA polymerase, co-transcriptional capping, DNase digestion and a filtration/chromatography train | Full normalised inventory of a simulated five-facility plant [A, Tables S43, S44]; scale, titre and loss assumptions [B] | **Selected** |
| Solid-phase phosphoramidite synthesis on controlled-pore glass, cycle of detritylation, coupling, capping, oxidation or sulfurisation, then cleavage, deprotection and chromatography | Process mass intensity about 4,300 kg/kg for a 20-mer [C, §1], restated in [C, §3.7] as roughly 4,300 kg/kg of product, or about 200 kg/kg per nucleotide; 2 to 3 equivalents or more of phosphoramidite at large scale [C, §3.2 and §3.7]. Both are values [C] attributes to earlier work, not measurements of its own; chemistry and purification principles in [D, §7] | **Variant**, sketched below. No open per-cycle reagent or solvent charge was found |
| Liquid-phase synthesis on a soluble 4-arm PEG support with membrane diafiltration between cycles | Gram-scale experimental route with its own measured numbers: 1.5 equivalents of phosphoramidite and about 72 % crude purity for an 18-mer [C, §3.5], 5 diavolumes per extension [C, §2.5.2.2], nanofiltration at 750 Da and 10 bar or ultrafiltration at 2,000 Da and 5 bar in acetonitrile [C, Table 1]. Its process mass intensity is reported **per nucleotide**: 718 kg/kg per nucleotide on a 1 kg 20-mer basis, falling to 108 with 85 % distillative recovery of the diafiltration solvent, 103 at 5 % w/v, and 16 with both [C, §3.7 and Figure 9] | **Variant.** The best-documented chemical route, but gram scale only |
| Convergent liquid-phase synthesis with precipitation | Process mass intensity about 63 kg/kg at kilogram scale, which [C, §3.7] attributes to work by Zhou et al. at Biogen | Noted. Primary source not read |
| Template-independent enzymatic synthesis | Named as a developing alternative in [D, §7.4] | Out of scope. No process data |

## Boundary and basis

| Item | Reference value | Status |
| --- | --- | --- |
| Functional unit | 1 g of mRNA in purified bulk, before formulation | **ASSUMED** here. It is *not* [A]'s unit, which is 1 g of mRNA in formulated bulk drug substance; the offset between them is **OPEN** |
| Batch output | about 156 g of mRNA per batch, **as formulated product** | Formulated-product benchmark, *calculated* from [A]: 5,509,294 g of mRNA over five facilities and 20 years [A, Table S43] at 1,770 batches a year [A, Results, "Production capacity and operating profile"]. The purified-bulk output of the same batch is higher by the unsplit formulation loss: **OPEN** |
| Plant output | about 55 kg of mRNA a year per facility, 275 kg a year over the five modelled facilities, **as formulated product** | Formulated-product benchmark, *calculated* from the same two figures, consistent with the 9.2 billion doses a year at 30 µg that [A] reports for the stainless-steel case [A, Results, "Production capacity and operating profile"; Table S22]. Pre-formulation: **OPEN** |
| Batch duration | 59 h, batches overlapping | [A], Results, "Production capacity and operating profile" |
| Operating profile | 345 days a year, 1,770 batches a year over five facilities for the stainless-steel case and 1,850 for the single-use case | [A], Results, "Production capacity and operating profile"; Table S22 |
| Transcription titre | 5 g/L baseline, 4 and 6 g/L as the low and high scenarios (±20 %) | [B, §2.2]; the sensitivity analysis spans 2 to 7 g/L [B, Figure 1A] |
| Combined downstream and formulation loss | 44 % | [B, Figure 1 caption], as part of the baseline scenario definition |
| Transcription scale | 30 L bioreactor working volume assumed as the scalability limit | [B, §2.2] takes scale-up beyond this volume to be technologically infeasible. **ASSUMED** by that source, not measured |
| Site | Generic; [A] adds Spain and South Korea electricity cases | [A], Results, "Regional sensitivity analysis" |
| Reaction temperature, time, pH and magnesium concentration | **OPEN** | Neither source states the IVT operating window |

- **In:** linearised plasmid DNA template, the four nucleoside triphosphates with the modified uridine triphosphate, cap analogue, T7 RNA polymerase, inorganic pyrophosphatase, RNase inhibitor, DNase I, Tris, magnesium chloride, potassium chloride, calcium chloride, spermidine, dithiothreitol, sodium acetate, phosphate-buffered saline, RNase-free and process water, sodium hydroxide, clean steam, power.
- **Inside:** buffer and reagent make-up, the transcription reactor, DNase digestion, first tangential-flow filtration, chromatographic polishing on a core-bead resin, second tangential-flow filtration, sterile dead-end filtration, hold vessels, cleaning and sterilisation in place for the reusable case, single-use assembly handling for the disposable case.
- **Out:** purified mRNA bulk, process wastewater, spent membranes and filters, spent plastics, pyrophosphate-bearing permeate.
- **Excluded, with reasons:**
  - **Plasmid template manufacture and linearisation.** Bought in at 1 mg/mL. It is an *E. coli* fermentation with its own lysis and purification train, closer to [#1613](https://github.com/ChemE-as-Code/process-library/issues/1613) than to this entry, and the reference inventory treats it as a purchased solution [A, Table S43].
  - **Enzyme manufacture** (T7 polymerase, pyrophosphatase, DNase I, RNase inhibitor). Purchased solutions in [A]; belongs with [#969](https://github.com/ChemE-as-Code/process-library/issues/969) and [#971](https://github.com/ChemE-as-Code/process-library/issues/971).
  - **Cap analogue and triphosphate manufacture.** Purchased. Their synthesis is the nucleoside and nucleotide chemistry that #1655 itself says should be scoped separately.
  - **Lipid nanoparticle formulation.** Reason above. It is inside [A]'s boundary, so its lines must be removed, not ignored.
  - **Fill and finish, cold chain, packaging.** Outside [A]'s and [B]'s scope too; the fill-to-finish bottleneck argument in [B, §3.4] is about this step and is worth keeping as a note, not as a balance.

## Selected process

1. **Make up buffers and reagent solutions.** Tris-HCl, magnesium chloride, potassium chloride, calcium chloride, spermidine, dithiothreitol, sodium acetate and phosphate-buffered saline, in RNase-free water.
2. **Transcribe.** Charge the linearised template, the four triphosphates, the cap analogue, T7 RNA polymerase, pyrophosphatase and RNase inhibitor into the reactor and hold. Pyrophosphatase hydrolyses the pyrophosphate that every nucleotide addition releases; that this is done to keep magnesium pyrophosphate from precipitating is the standard explanation and is not sourced here.
3. **Digest the template.** DNase I.
4. **First tangential-flow filtration.** Removes unreacted triphosphates, cap, salts and nucleotide fragments.
5. **Polish by chromatography.** A core-bead resin, listed as a consumable input of 0.019 L per g of formulated-basis mRNA [A, Table S43, "CaptoCore 700 chromatography resin" line]. [A] states no cycle life for it, so how many batches that charge covers is **OPEN**.
6. **Second tangential-flow filtration and buffer exchange.**
7. **Sterile dead-end filtration** into the bulk container, 0.013 cartridges per g of formulated-basis mRNA [A, Table S43].
8. **Clean and sterilise** (stainless-steel case) or **discard the flow path** (single-use case).

The unit names and sizes are those of [A]'s simulation: for the stainless-steel facility, bioreactor R-101 at 1,421.55 L, seed bioreactor SBR-101 at 59.86 L, packed-bed adsorption column C-101 at 2.94 L, diafilters DF-101, DF-102 and DF-103, and dead-end filters DE-101 and DE-102, with the blending and receiver tanks around them [A, Table S12]; the single-use counterparts are in Table S13 and the functional mapping between the two configurations in Table 2. [A] places its third diafiltration stage at the formulation hold (LD-104) [A, Methods, parameter sensitivities], so on our reading only two of the three fall inside the boundary set here; [A] does not state that split. The flowsheets themselves (Figures S1 and S2) are not reproduced. Step yields per unit are **OPEN**: [B] gives only the 44 % combined loss, and [A] reports no split.

## Screening balance

### Transcription stoichiometry (*calculated*)

Each nucleotide added consumes one triphosphate and releases one pyrophosphate. Molar masses from the molecular formulas with standard atomic weights [E]: ATP C₁₀H₁₆N₅O₁₃P₃ 507.18, CTP C₉H₁₆N₃O₁₄P₃ 483.16, GTP C₁₀H₁₆N₅O₁₄P₃ 523.18, N1-methylpseudouridine-5′-triphosphate C₁₀H₁₇N₂O₁₅P₃ 498.17, pyrophosphate H₄P₂O₇ 177.97 g/mol.

**ASSUMED:** the four bases are incorporated in equal numbers, which is what [A]'s equal triphosphate charges imply, and the 5′ terminus and cap are a negligible part of the mass.

- Average triphosphate 502.92 g/mol; average residue in the chain 502.92 − 177.97 = **324.95 g/mol**.
- **1.55 kg of triphosphate per kg of mRNA** at complete conversion, releasing **0.55 kg of pyrophosphate per kg of mRNA**.
- With wild-type uridine triphosphate the ratio is 1.55 as well (499.41 and 321.44 g/mol).

That 0.55 kg/kg of pyrophosphate is why pyrophosphatase is dosed, and it is the magnesium sink a later model has to close.

### Reagents against that floor (*calculated* from [A, Table S43], 5,509,294 g of formulated-basis mRNA)

Every figure in this table is per g of mRNA **in formulated drug substance**, [A]'s basis; per g of purified bulk each is **OPEN**. The comparison against the stoichiometric floor is unaffected, because charge and floor are both on that same basis.

**ASSUMED:** the stated solution molarities are per litre and the solutions have a density of 1.00 kg/L; neither is given.

| Input | [A]'s charge | Per g of mRNA | Check |
| --- | --- | --- | --- |
| Each of ATP, CTP, GTP, modified UTP, as 100 mM solution | 41,800 kg | 7.59 g of solution, 0.759 mmol | Four together 3.03 mmol/g against the 3.08 mmol/g floor above: **98.6 % of the stoichiometric minimum** |
| Cap analogue, as 100 mM solution | 42,500 kg | 7.71 g of solution, 0.771 mmol | One cap per 3.9 nucleotides incorporated |
| Linearised DNA template, 1 mg/mL | 52,200 kg | 9.47 g of solution | **9.5 mg of template per g of formulated-basis mRNA**, an RNA-to-DNA mass ratio of about 105 on that basis |
| T7 RNA polymerase solution | 17,400 kg | 3.16 g | Concentration not stated: **OPEN** |
| Pyrophosphatase solution | 41,800 kg | 7.59 g | Concentration not stated: **OPEN** |
| DNase I solution | 1,000 kg | 0.18 g | Concentration not stated: **OPEN** |

### Where the mass is (per g of mRNA in formulated drug substance, stainless-steel case [A, Table S43])

| Stream | kg per g of formulated-basis mRNA | Share of the 543 kg/g formulated-basis count |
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

Totals (*calculated*, all on [A]'s formulated basis): process materials **334.75 kg/g**, with the cleaning solution **543.15 kg/g**. Clean steam is a further 22.91 kg/g and process wastewater leaves at 225.56 kg/g [A, Table S43]. The formulation lines (ethanol, the four lipids, citrate, sucrose) are about 8.6 kg/g of that count and come out with the step. Both corrections to this count push the same way. Mass intensity is input mass over product mass: dropping the formulation inputs lowers the numerator, and rebasing to the larger pre-formulation mRNA quantity raises the denominator, so the count per g of purified bulk is **lower than 543 kg/g on both counts**. How much lower is **OPEN**: the first correction is worth about 8.6 kg/g, but the second is unquantified until the formulation loss is split out of [B]'s combined 44 %, so no rebased figure is given here.

### What dominates the inventory

All of [A]'s per-gram and per-megajoule figures below are formulated-product benchmarks; none has been rebased to the purified bulk.

- **For the stainless-steel case, cleaning.** Sodium hydroxide production is 52.5 MJ/g of formulated-basis mRNA and 81 % of the primary-production energy; electric clean-steam generation is 55.1 MJ/g and 95 % of operational energy [A, Results, "Contribution structure"]; together about 82 % of the configuration's life-cycle energy and 84 % of its emissions, on a total of 131 MJ/g and 11.9 kg CO₂-equiv/g [A, Results, "Life cycle energy and GHG emissions"; Table S30].
- **For the single-use case, plastic.** 5.7 kg of LDPE and 0.26 kg of PTFE per g of formulated-basis mRNA against 0.26 kg of PTFE for the stainless-steel case, which [A] reports as about 23 times the total polymer demand on this functional unit [A, Results, "Material demand"]. Polymer production and conversion are 193 and 28.4 MJ/g, about 94 % of the total 235 MJ/g, and together 17.7 of the 21.2 kg CO₂-equiv/g [A, Results, "Life cycle energy and GHG emissions"]. Wastewater drops from 225.56 to 2.37 kg/g [A, Tables S43 and S44].
- **For cost, the purchased reagents.** Raw materials are 88 % of operating cost for the stainless-steel case and 72 % for the single-use case [A, Results, "Economic structure and cost drivers"]; within the bulk-material cost of one stainless-steel facility the cap analogue is 44.6 %, the modified uridine triphosphate 22.2 %, the DNA template 13.4 %, T7 polymerase 5.5 % and pyrophosphatase 3.0 % [A, Table S15].

**How a later dataset should handle it.** The exchange that decides the answer is the one neither source characterises: [A] states plainly that production of the transcription reagents (nucleoside triphosphates, cap analogue, linearised DNA template), enzymes, lipids, buffers, salts and organic solvents and the supplier sterilisation of single-use assemblies are inventoried but left uncharacterised, and are excluded from its quantified totals [A, Discussion, "Future work"; the note introducing Table S44; Table S42b]. A dataset built here must either carry those as cut-offs and say so, or build them — and the cap analogue and modified triphosphate, which together are 66.8 % of the bulk-material cost (*calculated* from [A, Table S15]), are exactly the ones with no open synthesis. Do not take the 131 and 235 MJ/g as a cradle-to-gate result for mRNA; they are an equipment-and-utilities comparison under a declared cut-off. The disposable-versus-reusable choice is a configuration flag, not a variant of the chemistry, and should be modelled as one, with the cleaning-solution concentration (0.1, 0.5 and 1.0 M were tested at a fixed prepared-solution quantity of about 33 t per batch) and bag sizes as the levers [A, Results, "Sensitivity analysis"; Methods, parameter sensitivities; Table S47].

## Named variant: solid-phase phosphoramidite synthesis

Boundary sketch only; nothing is balanced.

- **In:** 5′-protected nucleoside phosphoramidites, a functionalised controlled-pore-glass or polystyrene support, an activator, a capping pair, an oxidant or sulfurising agent, a dichloroacetic acid detritylation solution, acetonitrile, ammonia or amine deprotection reagents, chromatography solvents and buffers.
- **Inside:** synthesiser columns with reagent and solvent delivery, the repeated detritylate–couple–cap–oxidise cycle, cleavage from the support, base, phosphate and 2′-hydroxyl deprotection, reversed-phase or ion-exchange chromatography, desalting, lyophilisation.
- **Out:** purified oligonucleotide, spent support, solvent to recovery or incineration, aqueous waste.
- **Excluded:** phosphoramidite monomer and support manufacture, conjugation, fill and finish.
- **What is sourced:** process mass intensity about 4,300 kg/kg for a 20-mer [C, §1], given in [C, §3.7] both as that same figure per kilogram of product and as about 200 kg/kg per nucleotide, and 2 to 3 equivalents or more of phosphoramidite at large scale [C, §3.2 and §3.7]. The two forms of the mass intensity agree on a 20-mer basis (4,300 ÷ 20 = 215, *calculated*), and the comparison [C] draws with its own liquid-phase route is also per nucleotide: 718 against about 200 kg/kg per nucleotide. Treat them as order-of-magnitude benchmarks, not as a balance: [C] takes them from earlier work and publishes no inventory behind them.
- **What is missing:** per-cycle charges of amidite, activator, capping reagents, oxidant and acetonitrile; wash volumes per column volume; loading of the support in µmol/g; the shortmer distribution that #1655 names as the quality driver; the split of solvent between synthesis and chromatography; any scale above grams for the liquid-phase alternative; solvent recovery rates other than the 85 % acetonitrile recovery that [C, §3.7] attributes to work by Novartis.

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
| Feeds and products, rates and basis | Partly sourced, **on [A]'s formulated-product basis**: per-gram charges of every reagent from [A, Table S43]; 156 g per batch and 55 kg a year per facility *calculated*. Restating any of them per g of purified bulk needs the formulation-step loss, which is **OPEN**. Solution concentrations behind the reagent masses are **OPEN** too |
| Reactions and stoichiometry | **Sourced here by calculation**: 1.55 kg of triphosphate and 0.55 kg of released pyrophosphate per kg of mRNA. Conversion of triphosphate per pass, capping efficiency and the fraction of chains that are full-length are **OPEN** |
| Reactor | Batch, aqueous, single phase until pyrophosphate precipitates. 30 L working volume as a scalability assumption [B]; temperature, time, pH and magnesium window **OPEN** |
| Separation train | Units in order are sourced from [A, Table 2 and Tables S12 and S13]. Key splits, step yields and specifications are **OPEN** apart from the 44 % combined loss [B] |
| Utilities | Per g of formulated-basis mRNA: 0.589 kWh of process electricity, 22.91 kg of clean steam and 0.154 kWh of cleanroom electricity for the stainless-steel case; 0.588 kWh, 0.154 kg and 0.247 kWh for the single-use case [A, Tables S43, S44]. Pre-formulation basis **OPEN** |
| Property model | Aqueous electrolyte solutions with a macromolecular solute. No vapour-liquid equilibrium is needed inside the boundary. The real modelling problems are membrane rejection, resin capacity and magnesium pyrophosphate solubility, none of which core has |
| Wastes, co-products, materials of construction, hazards | On [A]'s formulated basis: wastewater 225.56 kg/g (stainless steel) or 2.37 kg/g (single use); spent PTFE membranes 0.093 and 0.168 kg/g to recycling, landfill and incineration in the proportions of [A, Table S43]. No co-product. Hazards **not assessed**, see [Hazards](#hazards) |

## Hazards

**Not assessed.** No hazard assessment was carried out for this brief and no hazard classification, exposure limit, reactivity or thermal-stability datum was taken from any source, so nothing here supports a statement that the boundary is safe or benign. What is on record is only what the inventories list: the largest chemical quantities inside the stainless-steel boundary are phosphate-buffered saline, potassium chloride and sodium acetate solutions and 4.17 kg of active sodium hydroxide per g of formulated-basis mRNA, prepared on site as a 0.5 M cleaning solution [A, Table S43]; the reaction is run in aqueous buffer, and neither [A] nor [B] states its temperature or pressure.

The following are **OPEN** and have to be assessed before any balance or dataset is published: the hazard classification and exposure controls for the sodium hydroxide cleaning solution, dithiothreitol, spermidine and the triphosphate and cap solutions; the burn and pressure hazards of clean steam and sterilisation in place; the occupational and biological containment regime for a nucleic-acid drug substance and for T7 polymerase, DNase I and RNase inhibitor preparations; and ethanol handling in the excluded lipid-nanoparticle formulation step.

## Open questions

1. Is the reference product the purified mRNA bulk, as set here, or the bulk lipid-nanoparticle drug substance, as in [A]? A decision is needed before any balance is written, because it decides whether a proprietary lipid sits inside the entry.
2. Which chain length and construct? Everything per-chain — cap stoichiometry, template demand, poly(A) — scales with it, and no open source gives it for the reference construct.
3. Where are the 44 % losses incurred? Without a split per unit there is no recovery to validate — and in particular, what share falls on the formulation step? That share is what converts [A]'s whole formulated-basis inventory to the pre-formulation basis of the reference product, and until it exists that basis stays **OPEN**.
4. What are the real solution concentrations behind [A]'s reagent masses? Without them the enzyme and template charges cannot be converted into kg of active material.
5. Reusable or disposable as the reference configuration? [A] reports the stainless-steel case at about 44 % lower life-cycle energy demand and emissions than the single-use case with 1 L bags at the two downstream holds, with the ranking reversing at 10 L bags, and it reverses the capital-to-operating cost balance: 30 % higher initial capital for stainless steel against 29 % higher annual operating cost for single use [A, Results, "Life cycle energy and GHG emissions", "Economic structure and cost drivers" and "Sensitivity analysis"; Table S47].
6. Should the entry carry the uncharacterised reagent production as cut-offs, and if so, does the library's publication rule allow a dataset whose largest cost item is a declared cut-off?

## Weakest numbers

- **The basis of every figure taken from [A].** They are per g of mRNA in *formulated* bulk drug substance, while the reference product here is the purified bulk before formulation. No source converts between the two, because [B] reports downstream and formulation losses only combined, at 44 %. Treat them as formulated-product benchmarks; any per-gram, per-batch or per-year figure restated on the pre-formulation basis is **OPEN**, and an **ASSUMED** formulation yield would move all of them together.
- **The triphosphate charge against its own stoichiometry.** 98.6 % of the stoichiometric minimum (*calculated*) cannot coexist with 44 % downstream and formulation losses [B, Figure 1 caption]. Either the losses are applied after the reagent charge in the source model, or the solutions are not 100 mM in the sense assumed here, or the two sources describe different cases. Resolve this before any balance is believed.
- **One cap per 3.9 nucleotides** (*calculated*). Large molar excesses are normal for co-transcriptional capping. How large this one is cannot be stated, because the product needs one cap per chain and the chain length is **OPEN**: at a thousand nucleotides the charge would be about 250 times the per-chain need, at ten thousand about 2,500 times (*calculated*, on an **ASSUMED** length). The charge deserves a check against a transcription protocol rather than an inference from an inventory and a cost table.
- **The 30 L scalability limit** [B, §2.2]. An explicit assumption of a paper written during the pandemic and published in January 2021, carried forward ever since. [A] sizes the transcription vessel, R-101, at 1,421.55 L [A, Table S12]. How the two relate is left **unresolved** here: [B]'s 30 L is a working volume, while [A]'s equipment table gives a vessel capacity, and neither source states the working volume or fill fraction behind that capacity, so the two cannot be compared and no ratio between them is claimed. Neither source discusses the other's figure, and neither says which basis is meant to apply to the step that defines the process. Settling the fill fraction behind [A]'s vessel is a prerequisite for any transcription-scale assumption in a later dataset.
- **Every life-cycle figure in [A]** is under a cut-off that excludes the production of the reagents, enzymes, lipids, buffers, salts and solvents [A, Discussion, "Future work"; Table S42b]. The numbers are sound for the equipment-and-utilities question they were built for and wrong for any other.
- **The solid-phase route's 4,300 kg/kg** is a second-hand aggregate: [C, §1 and §3.7] cites it to earlier work and gives no inventory, process scale or boundary behind it.

## Next deliverable

**A block-flow diagram with a closed screening balance for the purified-mRNA boundary**, taking the reagent charges from [A] and the stoichiometry from the calculation above, and reporting the triphosphate inconsistency as an unresolved check rather than smoothing it away.

It has to carry the basis corrected above, not [A]'s:

- **State the basis as 1 g of mRNA in purified bulk, before formulation, and keep it visibly distinct from [A]'s formulated gram.** Every charge lifted from [A, Table S43] enters the balance as a formulated-product benchmark and must be labelled so in the diagram and its table.
- **Do not reuse the 156 g batch as the purified-bulk batch size.** It is [A]'s formulated output per batch; the purified-bulk output of the same batch is larger by the formulation-step loss and is **OPEN**. Either carry the batch basis as **OPEN**, or state an explicit **ASSUMED** formulation yield, show the rebasing arithmetic, and flag every figure that moves with it.
- **Close the balance on one basis only.** Mixing [A]'s per-gram charges with a pre-formulation product quantity without that conversion would misstate the balance; where the conversion is missing, leave the line **OPEN** rather than closing it on a mixed basis.
- **Strip the formulation lines** (citrate, ethanol, the four lipids, sucrose). Both that and the rebasing lower the mass intensity, so the pre-formulation count is below 543 kg/g; leave the rebased figure itself **OPEN** until the formulation yield is sourced, rather than quoting 543 − 8.6.

That is one step, not a process folder: no ID should be reserved, no `coverage.yaml` entry added and no dataset built until questions 1, 3 and 4 above have an answer.

What would unlock the step after that: a protocol-level source for the transcription operating window and the cap and triphosphate concentrations; any open source for step yields across the filtration and chromatography train; and the chain length of a named reference construct. Until those exist, a tier-2 entry here would be a recipe copied from one simulation study, and the library's own rule — that `maturity` and `validation.status` be honest — would make it `concept, unreviewed` at best.

## Source register

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| A | J. Z. Lian, A. Nair, L. Clarke, K. Ma, S. Cucurachi, Z. Kis and F. Meng, *Life cycle environmental assessment of stainless-steel and single-use technologies for mRNA vaccine manufacturing*, Cell Reports Sustainability 4, 100928, 2027 (online 23 November 2026), [doi:10.1016/j.crsus.2026.100928](https://doi.org/10.1016/j.crsus.2026.100928). Read as the [published version deposited in White Rose Research Online](https://eprints.whiterose.ac.uk/id/eprint/248917/), article plus supplemental methods. Cited by named section and by supplemental table number | Every per-gram charge, the equipment and unit list, batch duration and count, annual output, the material and consumable cost shares, the energy and emission results and the declared cut-off | CC BY 4.0 |
| B | Z. Kis, C. Kontoravdi, R. Shattock and N. Shah, *Resources, Production Scales and Time Required for Producing RNA Vaccines for the Global Pandemic Demand*, Vaccines 9(1):3, 2021, [doi:10.3390/vaccines9010003](https://doi.org/10.3390/vaccines9010003) (correction: Vaccines 9(3):205). Read: §2.2, §3.2, §3.4 and the caption of Figure 1 | The 5 g/L titre and its ±20 % band, the 44 % combined downstream and formulation loss, the 30 L scalability assumption, the dose range, the platform description and the fill-to-finish bottleneck argument | CC BY 4.0 |
| C | R. Kelly, C. Parga and S. Ferguson, *Scalable Membrane Enabled One-Pot Liquid-Phase Oligonucleotide Synthesis*, Org. Process Res. Dev. 29, 1577–1592, 2025, [doi:10.1021/acs.oprd.5c00117](https://doi.org/10.1021/acs.oprd.5c00117). Read as the full text at [PMC12186683](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12186683/): §1, §3.2, §3.5, §3.7, Table 1 (membrane conditions) and the caption of Figure 9. Cited by numbered section | The solid-phase and liquid-phase process mass intensities, the phosphoramidite equivalents of both, the membrane pressures, solvent, diavolume count and crude purity of its own route | CC BY 4.0 (ACS AuthorChoice) |
| D | [Nucleic Acids, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a18_001.pub3), §7 | The scope pointer of #1655: the synthesis strategies, protecting groups, support functionalisation and purification principles, and that template-independent enzymatic synthesis is a developing alternative. **No value is taken from it** | All rights reserved. Named as the chapter to read, not reproduced |
| E | IUPAC Commission on Isotopic Abundances and Atomic Weights, [standard atomic weights](https://www.ciaaw.org/atomic-weights.htm) | Atomic masses for the molar masses computed above | Facts, used in our own arithmetic |

No value from a licensed database, no table, figure or passage from any source, and no vendor document is reproduced here. Where a number is quoted it is quoted as reported, with its section. Data under CC BY 4.0.
