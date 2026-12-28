# Aromatic polysulfones (PSU, PES, PPSU)

For [#1680](https://github.com/ChemE-as-Code/process-library/issues/1680), propose **unfilled bisphenol A polysulfone (PSU) powder**. Example 1 documents PSU synthesis through salt filtration and DMSO removal (1). No process ID is reserved. Maturity and review are unassessed. Grade, scale and boundary await agreement.

## Route choice and variants

Use nucleophilic aromatic substitution to build the ether links. The common dihalide below is 4,4′-dichlorodiphenyl sulfone (DCDPS).

| Grade | Monomers | Process implications (1, 2) |
| --- | --- | --- |
| PSU, reference | Bisphenol A (BPA) and DCDPS | Form disodium bisphenolate with aqueous NaOH in dimethyl sulfoxide (DMSO), a dipolar aprotic solvent. Remove water azeotropically with chlorobenzene before adding dry DCDPS. Hydrolysis would upset the functional group balance and limit chain growth. |
| Polyethersulfone (PES) | Bisphenol S and DCDPS | Higher-temperature carbonate route in diphenyl sulfone. Water leaves without an entrainer. Include CO2 evolution and select the chloride salt according to the base. |
| Polyphenylsulfone (PPSU) | 4,4′-Biphenol and DCDPS | A PSU-like sequence is provisional. Verify solvent compatibility and isolation independently. Keep the high-temperature variant with a biphenyl-containing **dihalide** separate from this biphenol choice. |

Share reaction accounting and solvent recovery concepts across grades. The carbonate case needs different gas handling and dehydration equipment. Exclude historical electrophilic polysulfonylation because branching complicates control of linear chain structure (2).

### PSU preparation and isolation

Example 1 (1) provides laboratory starting points. Plant concentrations, temperatures and cycle times remain open.

1. Form the bisphenolate with about 50 wt% aqueous NaOH. Dehydrate at about 120–140 °C, then strip excess chlorobenzene until the mixture reaches 155–160 °C.
2. Add DCDPS in dry chlorobenzene and polymerise at about 160 °C for roughly 1 h. Above 160 °C the reaction accelerates sharply, risking solvent decomposition and gelation.
3. Terminate chain growth with methyl chloride at about 120–160 °C. Cool and dilute with chlorobenzene to 20 wt% PSU before filtering out NaCl. Extract DMSO with water.

For isolation, reference 1 disperses the chlorobenzene solution in water and coagulates the polymer with an aliphatic non-solvent (n-hexane at about 1:1 to chlorobenzene). Further hexane extraction precedes steam drying.

**ASSUMED** departure from (1) — coagulate directly with steam to avoid a separate hexane recovery loop. Separate, wash and dry the powder. Confirm in pilot trials that steam coagulation gives acceptable particle size, filterability, polymer recovery and residual solvent after drying.

Condense overheads, decant and return chlorobenzene. Concentrate and purify aqueous DMSO for return to the reactor. Keep devolatilising extrusion as an alternative for pellets pending thermal stability and residual solvent data.

## Overlap and interfaces

The local `coverage.yaml` and process records show no dedicated route for these grades. Check feed purity against `bisphenol-a-1` and aqueous NaOH against `chlor-alkali-1`. Send washed salt as contaminated brine to treatment without credit pending electrolyser feed qualification. Substitution of KOH from `potassium-hydroxide-1` would produce KCl. Screen solvents from `n-methyl-2-pyrrolidone-1` and `dmf-1` separately for stability and polymer solubility. Revisit the solvent recycle and extrusion steps in `polycarbonate-1` for equipment concepts.

The issue comparison follows #1680's supplied scope. #1634 concerns upstream DMSO. DCDPS and bisphenol S remain upstream gaps. #1139 (PEEK) shares carbonate chemistry, #1151 (polyphenylene sulfide) has a different backbone and #1212 covers downstream blending. No child issues proposed.

## Proposed basis and battery limits

| Item | Proposed basis | Evidence |
| --- | --- | --- |
| Product | 1 t dry PSU powder, no additives. Molar mass distribution, particle size, moisture, ash and final solvent limits open. Screen against the patent’s preferred residual solvent level below about 500 ppm | **ASSUMED** product basis, 1 for solvent target |
| Scale and location | Batch operation in Europe, site, batch size, annual capacity and operating hours unset | **ASSUMED** |
| Reactants | Dry solid BPA and DCDPS, pure for accounting. Aqueous NaOH counted as active base, about 50 wt% in the lab, plant strength open | 1, **ASSUMED** feed forms and purity |
| Other inputs | Methyl chloride for end-capping, with closed collection and treatment of vents containing excess reagent. Liquid DMSO and chlorobenzene makeup, nitrogen, steam and wash water. Purities and rates open | 1, **ASSUMED** vent handling and utilities |
| Gate | Feed receipt through reaction, filtration, solvent recovery and powder drying. Include brine, wastewater, still bottoms and vent losses at exit. Exclude upstream synthesis, external treatment, pelletising, packaging and use | **ASSUMED** |

## Ideal balance per tonne

BPA + 2 NaOH → C15H14Na2O2 + 2 H2O

C15H14Na2O2 + C12H8Cl2O2S → C27H22O4S (PSU repeat) + 2 NaCl

**ASSUMED** long-chain limit, complete conversion, selectivity and recovery, no end groups or catalyst. NaOH is consumed. Using the library rounding convention (3), take n = 1000 / 442.529 kmol of repeats. Multiply each molar mass by its coefficient and n.

| Stream | Formula | kg/kmol | kg per t PSU |
| --- | --- | ---: | ---: |
| BPA in | C15H16O2 | 228.291 | 515.878 |
| DCDPS in | C12H8Cl2O2S | 287.154 | 648.893 |
| NaOH in | NaOH | 39.997 | 180.766 |
| PSU out | C27H22O4S | 442.529 | 1000.000 |
| Salt out, dry equivalent | NaCl | 58.440 | 264.118 |
| Water formed | H2O | 18.015 | 81.418 |

Residual = 1345.537 − 1345.536 = **+0.001 kg/t** after rounding, zero before rounding. Caustic dilution water, steam condensate and wash water need separate balances. Solvent inventory, circulation and losses remain unknown. At steady state each solvent's makeup must replace losses in product, vents, purges and aqueous outlets.

## Evidence needed before simulation

- Obtain monomer assays, allowable water before DCDPS addition, functional group conversion per batch and overall, hydrolysis selectivity and measured molar mass distribution. Determine methyl chloride dose, excess and effect on molar mass.
- Establish plant-scale stirred reactor temperature, pressure, cycle time, kinetics, viscosity and heat removal versus solids content. Review inerting, solvent exposure, relief and materials compatibility with caustic and wet chlorides.
- Fit an activity-coefficient model such as NRTL to measured water–DMSO–chlorobenzene vapour and liquid equilibria. Verify salt effects, polymer precipitation, filter retention, salt wash demand, solvent recovery and purge composition.
- Measure steam and fuel for recovery and drying, cooling loads and electricity for agitation, pumping and solids handling per tonne. No plant consumption benchmark established.

After review, prepare a PSU block flow diagram with separate solvent loops and water outlets. The ideal balance benchmarks reactant demand only. A balanced PFD and 3D work remain outside this brief.

## References

1. [US 3,933,764 A, Coagulative recovery of polysulfone resins from solutions thereof](https://patents.google.com/patent/US3933764A/en), Example 1 for laboratory conditions, termination and workup. The recovery description and example support hexane coagulation and steam drying. The preferred residual solvent target is a screening value.
2. [Ullmann’s, Polymers, High-Temperature, pub3](https://doi.org/10.1002/14356007.a21_449.pub3), §4, pp. 15–18, especially §4.1, pp. 16–17. Scope pointer from the issue author's reading. Licensed chapter not independently reviewed or used for numerical inputs.
3. Library data (CC BY 4.0), [methanesulfonic acid, ideal reaction check](1635-methanesulfonic-acid.md#ideal-reaction-check) and [hexacyanoferrates, atomic weight calculation](1446-hexacyanoferrates.md). Local arithmetic conventions reviewed. Rounded kg/kmol used here are C 12.011, H 1.008, O 15.999, S 32.06, Cl 35.45 and Na 22.990. Stream quantities calculated here.
