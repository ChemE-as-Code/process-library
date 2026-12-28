# Hydroxypropylcellulose by slurry etherification

**Discovery brief only, unreviewed** · [#722](https://github.com/ChemE-as-Code/process-library/issues/722) · [tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3 · Maturity unassessed.

## Grade and feed

Target soluble hydroxypropylcellulose (HPC) for modified-release pharmaceutical formulations, using Hercules Example 1 (1) as the reference grade. Aim for a powder with molar substitution (MS) 3.7, median particle diameter 52 µm, moisture below 5 wt% and viscosity 1,800 mPa·s in 1 wt% aqueous solution. These are example targets. Release tolerances, residual solvent limits and pharmacopoeial qualification remain **OPEN**.

MS counts incorporated propylene oxide (PO) molecules per anhydroglucose unit (AGU). Side chains can grow by further PO addition, so MS can exceed three. Degree of substitution counts occupied original hydroxyl sites per AGU and cannot be inferred from MS alone.

Buy purified wood dissolving pulp. **ASSUMED** receiving specification for screening is 98 wt% alpha-cellulose on dry solids and 5 wt% moisture as received. The patent specifies purified cellulose without this analysis. Verify pulp viscosity and purity against the target polymer before selecting a supplier.

## Route choice and variants

1. Cut pulp and stir with aqueous NaOH in heptane and tert-butanol to form alkali cellulose (1).
2. Add PO and hold the slurry at 105 °C through reaction. Cool and neutralise excess alkali with acetic acid (1).
3. Filter off the solvent liquor. Wash the retained polymer with hot water and filter again (1). Above its lower critical solution temperature (LCST), soluble HPC separates from water, allowing sodium acetate and soluble glycols to leave with the liquor. Verify the cloud point in the actual wash liquor before specifying wash temperature.
4. Dewater, dry at the example's 130–140 °C and mill to powder (1).

Gas-phase etherification would change the solvent circuit. Low-substituted, swellable HPC (2) would require a separate substitution and recovery basis. Exclude both variants. The scope also excludes hydroxyethyl, carboxymethyl and mixed methyl ethers in the neighbouring #719–#723 family. PO is the sole etherifying reagent here.

## Overlap with the library

The checkout has no HPC entry in `coverage.yaml` and no identified process consuming HPC. `processes/propylene-oxide-1` and `processes/chlor-alkali-1` are potential PO and caustic suppliers. Check dissolving-grade suitability before connecting `processes/kraft-pulp-1`. `processes/viscose-staple-1` shares the purchased pulp basis. The [#719 CMC brief](719-carboxymethylcellulose.md) uses monochloroacetic acid and an alcohol wash. Its salt balance does not transfer to HPC.

## Proposed basis and battery limits

Count 1,000 kg of dry milled HPC before packaging. Include pulp cutting through milling, solvent collection and recycle, vent capture and segregation of wash liquor. Exclude pulp making, reagent manufacture, final effluent treatment and tablet formulation. Send purge, wastewater and captured residues to the site boundary. The screen below tests mass conservation only. Verify these limits before modelling equipment or energy demand.

## Screening balance per tonne of dry HPC

Use rounded formula masses in g/mol. Each AGU gains 3.7 × 58.08 g of PO per mole without eliminating water. Thus 1,000 / (162 + 3.7 × 58.08) = 2.653 kmol AGU requires 429.83 kg cellulose and binds 570.17 kg PO. **ASSUMED** all alpha-cellulose reaches product and all other pulp solids leave as rejects. Wet pulp is 429.83 / (0.98 × 0.95) kg.

Apply the example charges (1) per kg of reactive dry cellulose (**ASSUMED** scaling). Charge 2.6 kg PO, 0.2 kg of 50 wt% NaOH solution and 0.5 kg additional water. Gross solvent circulation is 7 kg heptane and 2 kg tert-butanol per kg cellulose. **ASSUMED** complete solvent return cancels these flows from the net table.

Implied PO incorporation efficiency is 570.17 / 1,117.55 = 51.0% (**ASSUMED** recovery basis). For a limiting case, hydrate all 547.38 kg remaining PO to propylene glycol using 18 / 58.08 kg water per kg PO (**ASSUMED**). Neutralise all charged NaOH with pure acetic acid (**ASSUMED**), giving 82 kg sodium acetate and 18 kg water per 40 kg NaOH and 60 kg acid. Allow **ASSUMED** 5 kg wash water per kg dry HPC to expose the water load.

| Net stream | In (kg) | Out (kg) |
|---|---:|---:|
| Wet pulp | 462 | |
| PO | 1,118 | |
| NaOH as dry equivalent | 43 | |
| Slurry water including caustic dilution | 258 | |
| Acetic acid | 64 | |
| Wash water | 5,000 | |
| Dry HPC | | 1,000 |
| Other pulp solids | | 9 |
| Sodium acetate | | 88 |
| Propylene glycol equivalent | | 717 |
| Water across liquors, dryer vapour and product | | 5,131 |
| **Total** | **6,945** | **6,945** |

Residual (in minus out) = **0 kg** at displayed precision. Outlet water includes 23.08 kg pulp moisture and 19.34 kg neutralisation water, less 169.64 kg consumed by hydration.

## Open points

- **OPEN** Measure PO losses and the split between propylene glycol, dipropylene glycol and higher oligomers. Chain growth consumes less water per PO than the screening case.
- **OPEN** Establish solvent recovery, makeup, purge composition and polymer losses in both filtrations.
- **OPEN** Obtain wash trials linking water demand, cake retention and residual salt to product purity. Determine effluent flow and organic load after solvent recovery.
- **OPEN** Confirm batch cycle, capacity, reaction cooling, wash heating, drying and solvent recovery utilities before a numerical flowsheet.

## Source register

1. Hercules LLC, [WO2021222369A1](https://patents.google.com/patent/WO2021222369A1/en), Example 1, paragraph [0075]. Slurry charge ratios, reaction temperature, neutralisation, filtration and hot washing, drying conditions and measured powder properties. The derived efficiency and net balance are screening calculations.
2. [Commission Regulation (EU) No 231/2012](https://eur-lex.europa.eu/eli/reg/2012/231/2026-05-09/eng), Annex, E 463 chemical formula and E 463a definition. Side-chain structure and distinction between ordinary and low-substituted HPC. Food additive specifications are outside the pharmaceutical release basis.
