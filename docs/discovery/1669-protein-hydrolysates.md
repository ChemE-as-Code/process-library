# Protein hydrolysates and derivatives

For [#1669](https://github.com/ChemE-as-Code/process-library/issues/1669), start with **spray-dried collagen peptides for cosmetic formulation**, made by partial enzymatic hydrolysis of purchased bovine hide gelatin. Buying gelatin separates peptide size control from hide preparation and collagen extraction. A powder provides a common dry basis for comparing recovery and ash across routes.

Unreviewed discovery brief. No ID reserved or maturity assigned. The following boundary and equipment choices are **ASSUMED** pending review. Numbers in parentheses refer to the source register.

## What leaves the plant

Use **one tonne of dry solids in saleable powder** as the accounting basis (**ASSUMED**), including ash. Report shipped mass separately using measured moisture. Annual capacity, batch size, operating calendar, geography and utility mix are **OPEN**.

| Release measure | Proposed definition | Evidence still needed |
| --- | --- | --- |
| Molecular mass | Use 3–6 kDa for collagen hydrolysates (2) as an **ASSUMED** screening target. Gelatin hydrolysates commonly span 1–24 kDa depending on source, enzyme and conditions (3). Report size-exclusion chromatogram area below, within and above the band | Calibration, required fraction in band and limits on both tails **OPEN**. The review gives no guarantee for this feed and enzyme |
| Ash | Maximum ignition residue as mass fraction of dry powder | Method and ceiling **OPEN**. Measure feed minerals and retained neutralisation salts separately |
| Nitrogen | Minimum total N by combustion on dry powder, with free amino N reported separately | Both limits **OPEN**. Include enzyme nitrogen in the balance and check free amino acids independently |
| Powder quality | Moisture, colour after redissolution, solubility and microbial counts | Buyer methods and limits **OPEN** |

These are proposed measurements, insufficient for grade release. A mean molecular mass alone could conceal both uncut gelatin and extensive cleavage to small fragments.

## Route selection and battery limits

The route families come from (1). The comparison below is a design judgement.

- **Enzymatic** cleavage lets the operator sample the distribution and stop digestion before drying. Start with a soluble endoprotease such as papain (3). Reserve exopeptidase treatment for a different free amino nitrogen target. Enzyme activity and the delay during heat inactivation become critical uncertainties.
- **Mineral acid** digestion followed by caustic neutralisation puts a bulk salt load on purification. With hydrochloric acid, screen for chlorohydrins including 3-MCPD and check residual feed lipids before considering this route. No contaminant removal credit is assumed.
- **Lime or magnesia** digestion trades enzyme procurement for slurry handling. Acid work-up requires a calcium or magnesium balance across precipitate, liquor and product. Test filtration and scaling before reusing the reference polishing train.

Fish gelatin studies in (3), §4.1.2.4, targeted antioxidant peptides. You et al. (ref. 184) optimised papain digestion at 2 % enzyme/substrate, 56.8 °C and pH 7.4 for 2.11 h, reaching about 50 % degree of hydrolysis. Kittiphattanabawon et al. (ref. 192) used 3 % (w/v) papaya latex enzyme on blacktip shark skin gelatin at 40 °C and pH 7.5. Neither study establishes the fraction in the target band. Bovine enzyme dose, temperature, pH and time remain **OPEN**.

For comparison, Example 4 of (4) used Alcalase at 60 °C for 1.5 h to digest pollack skin extract, followed by a 10 min boil to inactivate the enzyme. The authors centrifuged and vacuum concentrated the liquor, then treated it with activated carbon, filtered and spray dried it. Moving carbon treatment before concentration and adding ion exchange are **ASSUMED** changes for the bovine route.

For the reference, receive dry gelatin, demineralised water, enzyme preparation, aqueous NaOH and HCl for pH adjustment and regeneration, cleaning agents, granular activated carbon and ion-exchange resins. Obtain gelatin moisture, protein, fat, ash, nitrogen and initial size distribution, plus enzyme activity and carrier composition. All analyses, charge rates and solution strengths are **OPEN**.

1. Hydrate and dissolve gelatin in a jacketed stirred batch vessel. Adjust pH, add enzyme and sample through digestion. Heat to stop activity, cool and clarify. Assume single-use enzyme. Verify residual activity after the hold.
2. Pass clarified liquor through carbon for decolourisation, then cation and anion beds for ash control. Include bed rinsing and resin regeneration. Measure colour, conductivity and peptide nitrogen around each bed. Adsorption of product could outweigh the benefit of polishing.
3. Concentrate under vacuum, spray dry, collect fines and pack. Count condensate, exhaust losses and cleaning drains. No recycle credit until condensate quality and fines recovery are known.

Dedicated bitter-peptide adsorption is outside the cosmetic case. Membrane fractionation stays outside unless the reactor misses the distribution target. In that case test peptide rejection and nitrogen recovery before selecting cut-offs. Preserved liquid would bypass drying and require a separate preservative and shelf-life specification. Plant protein feeds, food and technical grades, total seasoning hydrolysates and fish feed products require separate feed or release criteria.

## Downstream variants

Take polished liquor before evaporation as the interface. **Fatty acylation first** would test whether the same liquor can supply reactive amino groups without drying and redissolving. Example XI of (5) added lard-derived fatty acid chloride to acid-hydrolysed, peroxide-treated gelatin with stirring and NaOH control at pH 7.5. In its discussion of Tucker’s earlier process, (5) reports that only 50 % of the acid chloride reacted with hydrolysed gelatin. Soap formation is one possible loss route, but the patent gives no soap yield for that case. Transfer to enzymatic liquor and the proposed precipitation and washing steps are **ASSUMED**. Measure available amine equivalents before sizing reagent supply.

| Variant (1) | Additional boundary and waste |
| --- | --- |
| Fatty or resin acid condensation | Buy the corresponding acid chloride. Acylate in aqueous alkali, acidify to precipitate, separate, wash and neutralise. Competing acid chloride hydrolysis consumes reagent and produces soap in alkali. Track soap, chloride and lost peptide in mother liquor |
| Cationic quaternisation | Buy a chlorohydrin-derived quaternary epoxide for alkylation. Specify charge density and assay residual reagent and chlorohydrins |
| Carboxymethylation | Supply sodium chloroacetate from neutralised monochloroacetic acid. Track substitution, chloride, unreacted chloroacetate and glycolate from hydrolysis |

## Library interfaces and effluent

A scan of `coverage.yaml` and `processes/` found no matching gelatin-to-peptide or modified peptide route. The linked issue descriptions leave these choices open.

- [#1017](https://github.com/ChemE-as-Code/process-library/issues/1017) asks for a gelatin grade, feed and outlet. Dry bovine hide gelatin at receipt is this brief’s **ASSUMED** interface.
- [#1252](https://github.com/ChemE-as-Code/process-library/issues/1252) asks for a surfactant family and dispatch active matter concentration. Check for shared finishing once selected.
- [#845](https://github.com/ChemE-as-Code/process-library/issues/845) covers amino acids. This brief retains a peptide mixture.
- [#911](https://github.com/ChemE-as-Code/process-library/issues/911) covers chloroacetic acids. Confirm monochloroacetic acid grade before linking carboxymethylation.

No children proposed.

| Demand | Potential producer or gap |
| --- | --- |
| Water, carbon, caustic and hydrochloric acid | `demineralised-water-1`, `activated-carbon-1`, `chlor-alkali-1` and `hydrogen-chloride-1`, respectively. Verify purity and dilution |
| Alternative digestion or work-up | `hydrated-lime-1` for lime and `sulfuric-acid-1` for sulfuric acid |
| Derivative precursors | `chloroacetic-acid-1` plus caustic for chloroacetate. `epichlorohydrin-1` is upstream of the cationising reagent and cannot supply the finished epoxide directly |
| Purchased gaps | Bovine gelatin, formulated protease, qualified exchange media, fatty and resin acid chlorides and finished quaternary epoxide |

**Salt load drives effluent segregation.** For chemical digestion include bulk neutralisation (HCl + NaOH → NaCl + H₂O). For the enzyme case quantify pH trim and resin regeneration first. Send concentrated regenerant and salty mother liquor to segregated industrial brine treatment for evaporation and residue disposal, subject to site acceptance. Separate fatty material before routing acylation washes. Hold reactive derivative residues, including chloroacetate, for specialist chemical waste treatment. Equalise dilute biodegradable washes for aerobic treatment with nitrogen removal. Biological treatment receives no desalination credit. Send spent carbon for reactivation and assess filter solids and spent resin for disposal.

## Next deliverable and review gates

Prepare a **block flow diagram with a sampling plan**. Track water, ash, nitrogen and peptide size fractions at digestion, polishing and drying. Each peptide bond cleaved consumes one water molecule and forms an amine and a carboxyl end. Determine cleavage from end-group assays and distribution data. Conversion, selectivity, enzyme dose and life, pH, temperature, pressure, residence time, separation splits and overall recovery remain **OPEN**.

Start with nonvolatile peptide fractions and aqueous electrolytes. Validate viscosity, heat capacity, boiling-point elevation and water evaporation against measured liquor data. No kinetic fit or liquid phase split data selected. Meter steam for heating and evaporation, cooling water for quenching, dryer fuel and electricity for agitation, pumping and fans per tonne. Specific duties are **OPEN**. Review stainless steel grades for storage against chloride and cleaning exposure, enzyme sensitisation, corrosive dosing and combustible powder hazards before equipment selection.

Obtain a matched feed and powder assay, batch time course and polishing loss measurements before a balanced PFD. Use the reported ranges and fish trials as comparisons only. Reviewer acceptance, Project updates and any further modelling remain pending. No 3D work proposed.

## Source register

1. [#1669 discovery notes](https://github.com/ChemE-as-Code/process-library/issues/1669) pointing to *Proteins*, Ullmann’s Encyclopedia of Industrial Chemistry, original edition, §4, pp. 418–423, [DOI 10.1002/14356007.a22_289](https://doi.org/10.1002/14356007.a22_289). Issue author reports reading the production sections. Only the supplied issue summary was reviewed here. Proprietary chapter, route pointers only.
2. [Hydrolyzed Collagen—Sources and Applications](https://doi.org/10.3390/molecules24224031), *Molecules* 24 (2019), 4031, [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6891674/), §2.1 following Fig. 1 (proteolysis and mass range) and §3.1.1 (bovine sources). CC BY 4.0.
3. [Production of Plant Proteases and New Biotechnological Applications: An Updated Review](https://doi.org/10.1002/open.202200017), *ChemistryOpen* 11 (2022), e202200017, [open text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8919702/), §4.1.2.4, refs. 183–184 and 192. CC BY-NC 4.0. Individual facts only, no text, tables or figures reused.
4. [US 2005/0124034 A1, Method for producing fish gelatin peptide](https://patents.google.com/patent/US20050124034A1/en), Example 4, printed paragraphs [0039]–[0041] ([PDF, p. 4](https://patentimages.storage.googleapis.com/3c/88/dd/396e5e286d275c/US20050124034A1.pdf#page=6)), pollack scale-up. Public US patent application, process facts only.
5. [US 2,728,759 A, Acylated protein](https://patents.google.com/patent/US2728759A/en), Example XI, column 4, lines 47–70, gelatin and lard fatty acids ([PDF, p. 2](https://patentimages.storage.googleapis.com/a8/1e/c7/698032f24729ea/US2728759.pdf#page=2)). Column 1, lines 35–39 and 52–58, soap formation and Tucker’s process. Public US patent, process facts only.
