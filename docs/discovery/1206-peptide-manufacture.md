---
stage: design-brief/v1
issue: 1206
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: pharmaceuticals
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
# Peptide manufacture · L-carnosine by solution-phase coupling

[Issue #1206](https://github.com/ChemE-as-Code/process-library/issues/1206) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not
assessed*. There is no process folder, coverage entry or reserved slug. Capacity, site
and geography are **OPEN**. Commercial deployment of the selected route is **unverified**.

Numbers in parentheses refer to the source register. *Calculated* figures screen material
loads only. **ASSUMED** identifies modelling choices and **OPEN** identifies missing evidence.
Ullmann's *Peptide Synthesis* (pub2, DOI 10.1002/14356007.a19_157.pub2) is a reading
pointer only. No chapter content or values enter this brief. No medical, potency or
product-grade claims are made.

## Scope, and what is out

Select **L-carnosine**, the dipeptide β-alanyl-L-histidine. A bulk supplier offers
25–100 kg packs (1), and the laboratory material is classified as nonhazardous under
US OSHA hazard communication rules (2). That classification covers the product alone.
The synthesis uses hazardous solvents, hydrogen and supported palladium (3).
Pack size establishes commercial availability at kilogram scale. Neither annual sales
nor the supplier's process can be inferred from it.

## Product, scale and functional unit

Recommend **solution-phase synthesis through isolated, vacuum-dried crystals**.
One peptide bond suffices and a single worked example follows both coupling and
isolation (3). Use 1 kg dry L-carnosine equivalent at the plant gate. **ASSUMED**
for screening, the reported dry solid counts at full mass. Assay and residual moisture
corrections remain **OPEN**.

| Route | Demonstration and relevance |
| --- | --- |
| Solution phase | Mixed-anhydride activation of Cbz-protected β-alanine, coupling with silylated histidine and hydrogenolysis gave 11.5 g isolated (3). Longer chains can join protected fragments in solution. Here each partner is one residue. |
| Fmoc/tBu solid-phase peptide synthesis (SPPS) | Industrial surveys include 13 late-stage or commercial SPPS processes spanning 6–43 residues (4, 5). Batch mass for this dipeptide is **OPEN**. A support and cleavage operation would serve just one coupling. |
| Hybrid | Kilogram-scale tirzepatide demonstrates resin-made fragments joined in solution (6). There are no intermediate fragments to assemble here. |
| Recombinant expression | Insulin demonstrates industrial expression. A review puts total insulin output above 40 tonnes/year across production, a market figure independent of host (7). Standard translation does not directly install β-alanine. A separate enzymatic route and its scale would need evidence. |

**ASSUMED** dedicated train under proposed [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md).
Use 1 kg isolated per batch and ten consecutive batches per campaign, giving
10 × 1 = 10 kg (*calculated*). Allocate one **ASSUMED** terminal clean over 10 kg
and routine cleaning to each batch. This implies 1,000 / 11.5 = 87 times the example
output (*calculated*). No cycle time or annual throughput is implied.

## Boundary

| Operation | Bulk synthesis | Isolated product |
| --- | --- | --- |
| Purchased building blocks, reagents and utilities | Inputs inside, upstream manufacture outside | Same |
| Solution reference | Inside through activation, coupling, solvent exchanges and deprotection to crude slurry | Also include filtration, carbon treatment, catalyst removal, concentration, ethanol crystallisation, washing and vacuum drying |
| SPPS comparator | Inside through resin loading, cycles, cleavage and spent resin separation, ending at crude peptide off resin | Also include preparative reversed-phase HPLC, pooling, concentration and lyophilisation to dry API |
| Cleaning, on-site solvent recovery and waste collection | Inside to crude gate | Inside through dryer cleanout |
| Off-site disposal, formulation, filling, distribution and use | Outside | Outside |

Compare crude streams by contained peptide mass, never slurry or cleavage liquor mass.
The crude gate hides both lost product and separation solvent. The isolated gate measures
both and matches the traded powder form. HPLC in the reference example is analytical.
Adding a preparative column or freeze dryer would change the demonstrated process.

## Screening balance per functional unit

For (3), divide grams charged by 11.5 g recovered for kg/kg and mL by 11.5 for L/kg.
All ratios below are *calculated* gross charges before recovery.

| Input | Arithmetic | Per kg isolated |
| --- | --- | --- |
| L-histidine and Cbz-β-alanine | 10.06 / 11.5 and 16.9 / 11.5 | 0.875 and 1.47 kg |
| Pivaloyl chloride and triethylamine | 9.12 / 11.5 and 7.68 / 11.5 | 0.793 and 0.668 kg |
| Hexamethyldisilazane and sulfuric acid | 41.61 / 11.5 and 0.06 / 11.5 | 3.62 and 0.0052 kg |
| Chloroform | (40 + 23 + 10) / 11.5 | 6.35 L |
| Methanol including cake wash | (250 + 250 + 25 + 50) / 11.5 | 50.0 L |
| Wet Pd/C and additional activated carbon | 2.7 / 11.5 and 0.8 / 11.5 | 0.235 and 0.070 kg |
| Water including rinse and redissolution | (125 + 50 + 10) / 11.5 | 16.1 L |
| Ethanol including final wash | (125 + 50) / 11.5 | 15.2 L |

The sole coupling gives 56.9 / 64.4 = 88.4% on histidine (*calculated*, protected
intermediate in suspension). Overall isolated yield is 79% (3). Thus approximately
79 / 88.4 = 89% survives subsequent chemistry and recovery together (*calculated*).
Crude assay is **OPEN**, so the crystalliser alone cannot be assigned that yield.

**ASSUMED** screening densities in kg/L of 1.49 for chloroform and 0.79 each for
methanol and ethanol give 6.35 × 1.49 + (50 + 15.2) × 0.79 = 61 kg organic
solvent/kg (*calculated*, rounded). Isolation from the slurry accounts for
(50 / 11.5 + 15.2) × 0.79 = 15.4 kg/kg of that total (*calculated*).
Hydrogen uptake, inert gas, filter aid, cleaning and net fresh solvent remain **OPEN**.

### What the SPPS benchmark measures

The reported late-stage/commercial mean process mass intensity (PMI) is 13,063 kg
total inputs/kg API (5). Solvent use in that development group splits approximately
52.6% synthesis, 46.3% purification and 1.1% isolation (4). Across the survey,
DMF represents 89.2% of synthesis solvent, while water and acetonitrile account
for 77.3% and 18.4% of purification solvent (4). These are different denominators.

For a sensitivity only, **ASSUMED** solvent fraction 90% of PMI and **ASSUMED**
applicability of pooled compositions to that group give the following *calculated*
kg/kg API, rounded to tens. These are comparator loads, excluded from the carnosine balance.

- Total solvent including water is 13,063 × 0.90 ≈ 11,760.
- Synthesis DMF is 11,760 × 0.526 × 0.892 ≈ 5,520.
- Purification solvent is 11,760 × 0.463 ≈ 5,440, including
  5,440 × 0.773 ≈ 4,210 water and 5,440 × 0.184 ≈ 1,000 acetonitrile.
  The survey does not separate column eluent from other purification charges.

**ASSUMED** SPPS comparison uses histidine-loaded Wang resin, piperidine for Fmoc
removal, DIC/Oxyma activation and TFA cleavage with scavengers. DMSO/ethyl acetate
is a solvent substitution candidate (4). Product-specific resin loading, wash volumes,
reagent kg/kg, replacement solvent demand and yields are **OPEN**. None of these
SPPS inputs occurs in the selected solution example.

### Wastes and utilities

Segregate chlorinated condensate from alcohol streams. Track salt and silicon residues,
spent carbon, Pd-bearing filter solids, mother liquor and peptide losses separately.
Take **ASSUMED** zero recovery credit pending solvent assays and measured recycle.
The SPPS alternative adds spent resin, coupling by-products, basic washes, acidic
scavenger liquor and rejected chromatographic fractions. Meter evaporation, cooling
and vacuum duty separately from any comparator freeze-drying load.

## Library links and open points

Reuse separation accounting concepts from `monoclonal-antibody-1` and the distinction
between fermentation output and isolated product in `penicillin-g-1`. The
[vaccine](1611-vaccine-manufacture.md) and [microbial recombinant protein](1613-recombinant-protein-microbial.md)
briefs address host production and biological recovery. Neither belongs upstream of
this chemical coupling. A distinct process ID would be warranted later if plant-scale
route evidence, component balances, cycle times, utility loads and recovery data
support a dedicated train. Keep priority at P3 pending that evidence.

## Source register

Only public facts and independent calculations are used. No text, graphics or datasets
are reproduced.

1. Nutri Avenue, [L-carnosine](https://www.nutriavenue.com/ingredients/l-carnosine/), bulk packaging discussion. Public vendor offer, pack sizes only.
2. Thermo Fisher Scientific, [L-carnosine SDS](https://www.fishersci.com/store/msds?countryCode=US&language=en&partNumber=AC208170010), sections 1–2. Public classification fact only.
3. WIPO, [WO2019049824A1](https://patents.google.com/patent/WO2019049824A1/en), worked sequence identifiable by 10.06 g histidine and 11.5 g dry carnosine. Public patent experimental facts only. No freedom-to-operate assessment.
4. American Chemical Society, [peptide PMI survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC11002941/), solvent analysis including Fig. 11 and synthesis and purification breakdowns. Open full text, aggregate facts only.
5. American Chemical Society, [residual piperidine monitoring](https://pubs.acs.org/doi/10.1021/acs.oprd.3c00339), introduction summarising the industrial survey. Public numerical summary only.
6. American Chemical Society, [hybrid tirzepatide manufacture](https://pubs.acs.org/oprdfk/article/25/7/1628/456969/Kilogram-Scale-GMP-Manufacture-of-Tirzepatide), public title and abstract only, route and scale facts.
7. Elsevier, [insulin expression in yeast](https://www.sciencedirect.com/science/article/pii/S016777992300286X), introductory production discussion. Public industry scale estimate only.
