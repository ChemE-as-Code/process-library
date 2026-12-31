# Sensitizing dyes: a sulfopropyl thiacarbocyanine for silver halide emulsions

[Issue #1333](https://github.com/ChemE-as-Code/process-library/issues/1333) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

**Reading of the record.** Only the encyclopedia title was used, and it fits three product
families. This brief selects **spectral sensitisers for silver halide emulsions**: cyanine
and merocyanine dyes that make the emulsion respond to light it would not otherwise use. A
current producer names this use [3], and an open patent gives a recipe with an isolated yield
[1]. Dyes for solar cells and sensitisers for photoinitiator systems are screened below and
not selected.

**Result.** One kilogram of the selected dye takes about **4.2 kg of reagents** before
solvents. Only 47% of the heterocyclic base ends up in the product, on a gram-scale recipe.
The solvent quantities and any plant record are **OPEN**. Keep **P3**.

*Calculated* marks our arithmetic, **ASSUMED** our estimates and **OPEN** what we could not
source. Numbers in brackets refer to [Sources](#sources). Patents are cited as column:line.

## Difference from neighbouring briefs

| Brief | Its product | Relation |
| --- | --- | --- |
| [#1091 methine dyes](1091-methine-polymethine-dyes.md) | Basic Yellow 28 textile liquid | Closest in structure. It leaves photographic cyanines to #1333 |
| [#897 cationic dyes](897-cationic-dyes.md) | Basic Blue 41 textile liquid | An azo dye, sold without isolation |
| [#1193 dyes survey](1193-dyes-general-survey.md) | Reactive Black 5 | An azo reactive dye for textiles |
| [#1001 fluorescent pigments](1001-fluorescent-dyes-pigments.md) | Dyed resin pigment | A resin process |
| [#1084 metal-complex dyes](1084-metal-complex-dyes.md) | Acid Black 172, a chromium complex | A ruthenium solar-cell dye would sit closer to this brief than to #1333 |
| [#1616 film and paper](1616-photographic-film-paper.md) | Colour negative film | The customer. It buys its dyes and puts their synthesis outside |

None of them covers an isolated photographic sensitiser, so #1333 is not a duplicate.

## Route screen

| Candidate | Evidence of commercial scale | Decision |
| --- | --- | --- |
| Carbocyanine from a sulfopropyl benzothiazolium salt and an orthoester | For the family: Nagase ChemteX lists silver halide and X-ray photography among the uses of its functional dyes [3]. Its dye business dates from 1947, and its present Okayama plant from 1988 [4]. Dye, route and tonnage are **OPEN** | **Select.** Feed masses and isolated yield are published [1, 11:37–50] |
| Dicarbocyanine from the same type of salt and a three-carbon acetal | As above for the family; this dye **OPEN** | Infrared variant. Two methods on one dye are described, one with a 21.5% yield [2, 8:39–68] |
| Merocyanine from a sulfoalkyl salt and 3-ethylrhodanine | As above for the family; this dye **OPEN** | Variant. A gram-scale recipe exists [1, 14:13–30] |
| Ruthenium dye for dye-sensitised solar cells | **OPEN**. The supplier and journal pages tried could not be read | Different chemistry and customer |
| Sensitiser for photoinitiator systems | **OPEN**, not searched | Not selected: a different use, light curing of resins |

**Choice of alkylating agent.** Propane sultone is the known alternative for adding the
sulfopropyl group. The patent avoids sultones because some are considerably carcinogenic
[1, 1:47–51] and uses a hydroxyalkanesulfonate instead. Which agent present producers use is
**OPEN**.

**Demand.** Silver used in photography fell from 34.7 million oz in 2016 to 25.5 million oz in
2024, or 27% (*calculated*), and the survey expects a slow structural decline to continue
[5, printed pp. 9 and 17].
At an **ASSUMED** 0.1 to 1 mmol of dye per mole of silver, the 2024 silver (793 t) would need
roughly 0.5 to 5 t/a of all sensitising dyes together (*calculated*). This is an order of
magnitude for judging priority, not a market figure. It points to batch campaigns.

## Product and functional unit

| Item | Value |
| --- | --- |
| Dye | Potassium salt of anhydro-5,5′,9-trimethyl-3,3′-bis(3-sulfopropyl)thiacarbocyanine hydroxide [1, 11:38–39] |
| Formula | C₂₆H₂₉KN₂O₆S₄, 632.86 g/mol (*calculated* from the structure) |
| Identity checks | Melting point 298–302 °C, absorption maximum 548 nm, log ε 5.08 [1, 11:48–49] |
| Form | Dry crystalline powder, recrystallised from methanol |
| Purity | **ASSUMED** at least 98% by HPLC area. The patent states none. A related recrystallised dye reached 98% [2, 8:52 to 9:3] |
| CAS number, commercial name, sale of this exact dye | **OPEN** |

**Functional unit: 1 kg of dye salt, dry, at the plant gate.** The balance counts pure salt. The
impurities in the sold powder, including residual potassium bromide, are **OPEN**.

## Boundary

| | Items | Reason |
| --- | --- | --- |
| **Purchased** | 2,5-Dimethylbenzothiazole hydrobromide, potassium 3-hydroxypropanesulfonate, triethyl orthoacetate, triethylamine, potassium acetate, *m*-cresol, methanol | Each is a separate organic synthesis or a general chemical |
| **Inside** | Quaternisation, condensation to the dye, exchange to the potassium salt, isolation, recrystallisation, filtration, drying, solvent recovery | The quaternary salt is best used without isolation [1, 4:56–61], so its step belongs with the dye |
| **Out** | Dry dye; aqueous distillate; spent liquor with lost dye, salts and ethanol; still residues; solvent vapour | |
| **Outside** | Synthesis of the purchased intermediates; emulsion making, dye addition and coating ([#1616](1616-photographic-film-paper.md)) | Different plants; the emulsion maker buys dye by the kilogram |

No saleable co-product is claimed. Ethanol leaves mixed with the solvents, and its recovery is
**OPEN**.

## Process steps

1. **Quaternise.** Heat the base salt with the sulfonate at 180 °C for 1.5 h
   [1, 11:40–42]. Water forms and is preferably removed, for example under vacuum or with dry
   nitrogen [1, 4:18–31].
2. **Condense.** Dissolve the melt in *m*-cresol and react with triethyl orthoacetate and
   triethylamine at 60 °C [1, 11:43–45]. The reaction time is **OPEN**.
3. **Exchange and isolate.** Convert to the potassium salt with potassium acetate
   [1, 11:45–47]. How the dye is separated from the cresol is **OPEN**.
4. **Recrystallise and dry.** Recrystallise from methanol [1, 11:47]. Drying conditions are
   **OPEN**; the related dyes were dried under vacuum [2, 9:28–29].

Overall reaction, with B for the base C₉H₉NS:

2 B·HBr + 2 HO(CH₂)₃SO₃K + CH₃C(OC₂H₅)₃ + N(C₂H₅)₃ + CH₃COOK →
dye-K + 2 KBr + 2 H₂O + 3 C₂H₅OH + [HN(C₂H₅)₃][CH₃COO]

Both sides weigh 1,206.35 g per mole of dye (*calculated*).

## Screening balance per kilogram of dye

The example charges 7.4 g of base salt (30.3 mmol) and 6.1 g of sulfonate (34.2 mmol) and
isolates 4.5 g of dye (7.11 mmol). The yield over all steps is therefore
2 × 7.11 / 30.3 = **46.9%** on the base (*calculated*). The split between steps is **OPEN**.

**ASSUMED:** orthoacetate, triethylamine and potassium acetate are charged at the
stoichiometric amount for the base, because the example gives no quantities. An excess is
likely, so these three are minimum values. All base is **ASSUMED** to form dye, and the
missing 53.1% to leave as dye in the liquors. In practice part of it will be unreacted
intermediates and by-products. That would change the composition of the outlets, not their
total.

| Reagent balance | In, kg | Out, kg |
| --- | ---: | ---: |
| 2,5-Dimethylbenzothiazole hydrobromide | 1.644 | |
| Potassium 3-hydroxypropanesulfonate | 1.356 | |
| Triethyl orthoacetate, minimum | 0.546 | |
| Triethylamine, minimum | 0.341 | |
| Potassium acetate, minimum | 0.331 | |
| **Dry dye** | | **1.000** |
| Dye and dye-equivalent losses in liquors | | 1.131 |
| Potassium bromide | | 0.802 |
| Triethylammonium acetate | | 0.543 |
| Ethanol | | 0.465 |
| Excess sulfonate | | 0.155 |
| Water of reaction | | 0.121 |
| **Total** | **4.218** | **4.217** |

The totals agree to rounding. This confirms the arithmetic, not plant performance.
About 1.5 kg of salts, counting the excess sulfonate, must be kept out of the product. In
another example the patent takes up the melt in methanol and filters off the potassium bromide
[1, 13:9–11]. Where the bromide leaves in the selected recipe is **OPEN**.

### Solvents

The example names both solvents without quantities. These rows are placeholders for sizing.

| Solvent | Charged, kg | Recovered, kg | Lost and made up, kg | Basis |
| --- | ---: | ---: | ---: | --- |
| *m*-Cresol | 5.49 | 4.94 | 0.55 | **ASSUMED** 2.76 L per kg of quaternary salt, the ratio of acetic anhydride used for a related dye (30 mL on 10.86 g) [2, 8:40–43]; density 1.034 kg/L and 90% recovery **ASSUMED** |
| Methanol | 39.55 | 37.57 | 1.98 | **ASSUMED** 50 L per kg of dye, density 0.791 kg/L, 95% recovery |

Solvent make-up equals solvent loss, so the overall balance still closes, at about 6.7 kg in
and out per kilogram of dye. Each extra 10 L of methanol per kilogram adds 7.9 kg to the
distillation load and 0.4 kg to the loss. The split of the losses between vapour, liquor and
still residue is **OPEN**, as are wash solvents, energy, nitrogen and cleaning between
batches.

## Open items

1. A producer's batch record: dye, route, batch size, yield per step and annual output.
2. A sale specification for one sensitising dye, with purity, residual salt and solvent limits.
3. Reagent excesses, solvent charges, and the solubility of the dye in methanol and cresol.
4. Isolation from *m*-cresol, and the route of potassium bromide out of the process.
5. Treatment of the coloured, bromide-bearing and cresol-bearing liquors.
6. Suppliers and upstream inventories for the two main intermediates.

## Recommendation

Keep **P3** and do not open a process folder yet. The product is distinct and its family has a
named producer, but volumes are small, photographic demand is falling, and the only balance
rests on one gram-scale example. Open items 1 to 3 decide whether a model is worthwhile. Until
then, [#1616](1616-photographic-film-paper.md) can treat sensitising dyes as a purchased input
in milligram amounts per mole of silver.

## Sources

1. Agfa-Gevaert AG, [US 4,539,408](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4539408),
   *Process for the preparation of sulphoalkyl quaternary salts*, 1985. Example 34 is the
   selected recipe. Read from page scans.
2. [US 5,254,455](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5254455),
   *Silver halide emulsions spectrally sensitized to infrared radiation with novel cyanine
   dyes*. Compounds I and II. Read from page scans.
3. Nagase ChemteX, [Functional dyes](https://group.nagase.com/nagasechemtex/en/products/product-information/functional-dyes/),
   product page, read 2026-12-31.
4. Nagase ChemteX, [History](https://group.nagase.com/nagasechemtex/en/company/history/),
   entries for 1947, 1988 and 1999, read 2026-12-31.
5. Silver Institute and Metals Focus,
   [World Silver Survey 2025](https://silverinstitute.org/wp-content/uploads/2025/04/World_Silver_Survey-2025.pdf).

Molar masses are *calculated* from standard atomic weights. Facts are restated in our own
words; no text, table or figure is copied.
