# Enzyme production for lignocellulose hydrolysis

**Discovery brief for [#969](https://github.com/ChemE-as-Code/process-library/issues/969)** in [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Unreviewed. No process ID reserved. Maturity unassessed.

The proposed saleable product is **bulk liquid cellulase for breaking down lignocellulose before fuel production** (1, 2). The gate is the formulation tank after activity testing. Food enzymes and catalysts for organic synthesis belong to [#971](https://github.com/ChemE-as-Code/process-library/issues/971). Neither application is included here.

## Route evidence and selection

| Route | Demonstrated scale and limits |
| --- | --- |
| Solid-state fungal fermentation | Industrial production reported for Trichoderma cellulases (3). Plant output and recovery to the specified liquid grade are **OPEN**. |
| Submerged fungal fermentation | Industrial production reported (3). A commercial liquid grade identifies *Trichoderma reesei* and submerged production (1). The sheet gives no vessel size or feeding mode. Glucose and lactose fed-batch experiments with this fungus are documented at laboratory flask scale (4). |
| On-site submerged fed-batch with glucose | NREL models 12 t protein per reactor-week (5). This is a design scenario for captive use. Demonstrated capacity and performance through formulation are **OPEN**. |

Select **submerged fed-batch with the filamentous fungus *T. reesei***. The commercial evidence connects the host and submerged route to a measurable outlet. The glucose basis allows a separate engineering screen. Deployment of that complete combination remains unverified. In particular, the flask work (4) shows poor protein production on glucose alone. Whether the reference host requires an inducing sugar is a decision point before design.

## Gate and functional unit

- **In** come glucose on a dry basis, ammonia for nitrogen, corn steep liquor, mineral salts including phosphate and magnesium sulfate, sulfur source, antifoam, air and water (5). Formulation inputs include sorbitol, sodium chloride and potassium sorbate (1). Steam, cooling and electricity cross the utility boundary.
- **Inside** are medium make-up and sterilisation, seed train, production fermenter, cell separation, ultrafiltration (UF) concentration, formulation and cleaning. Separation and purification are documented (1). UF is **ASSUMED** for the proposed plant.
- **Out** go formulated concentrate, wet fungal biomass, spent broth including UF permeate, wash water, off-gas and condensate. Keep the solids and liquid wastes separate pending characterisation.
- **Outside** are strain development, feed manufacture, waste treatment, granulation, packaging and use.

The functional unit is **1 t of formulated liquid at a minimum of 700 EGU/g** using the Celluclast 1.5 L specification (1). The minimum shipment activity is *calculated* as 700 × 1,000,000 = **700 million EGU**. Filter-paper activity cannot be substituted without paired assays.

For comparison only, (2) cites a protein measurement of 4.0 g per 100 mL. Combining it with the approximate density of 1.22 kg/L (1) gives *calculated* protein of 1,000 × 0.040 / 1.22 = **32.8 kg/t**. Thus **1 kg enzyme protein corresponds to 30.5 kg liquid** if all measured protein is enzyme and the measurements represent the same grade (**ASSUMED**). Neither protein purity nor a fixed EGU per kg protein is guaranteed.

## Screening balance per tonne

Use (5), section 3.4, as a proxy for fermentation only. Let R be the fraction of harvested enzyme protein reaching the gate. R is **OPEN**. The figures below take R = 1 (**ASSUMED** lossless limit). Divide upstream quantities by R for proportional losses at unchanged composition.

| Quantity | Basis and result |
| --- | --- |
| Titre and yield | **ASSUMED** model values (5) of 50 kg protein/m³ harvest and 0.24 kg protein/kg glucose. |
| Harvest and substrate | *Calculated* 32.8 / 50 = 0.656 m³ broth and 32.8 / 0.24 ≈ 137 kg dry glucose. Additional seed and formulation demands outside these ratios are **OPEN**. |
| Oxygen transfer | *Calculated* from model uptake (5) with transfer equal to uptake, 8.4 kmol/h × 120 h × 32 kg/kmol × 32.8 / 12,000 ≈ 88 kg oxygen. Actual peak transfer is **OPEN**. |
| Aeration and mixing | Model compressor power is 1,408 kW at plant scale (5). *Calculated* compressor energy ≈ 78 kWh and agitation ≈ 129 kWh using 32.8 × 9 kWh/kg × each power share (1,408 and 2,326 kW respectively out of 5,340 kW). Batch peak power is **OPEN**. |
| Cooling duty | *Calculated* chiller electricity ≈ 88 kWh from the same allocation (1,587 / 5,340). Thermal removal is 88 × chiller coefficient of performance in kWh thermal. That coefficient and non-chilled loads are **OPEN**. |
| Sterilisation steam | **OPEN** kg/t. Divide net heat for medium and equipment by useful enthalpy released per kg steam. Sterilised mass, heat recovery, heat losses and steam conditions are missing. |

**Closure check.** On the glucose carbon basis of (5), *calculated* input ≈ 137 × 72 / 180 = 54.8 kg C. Model carbon fractions give 17.0 kg C in protein, 2.2 in biomass and 35.6 in carbon dioxide. Residual = 54.8 − 17.0 − 2.2 − 35.6 = **0.0 kg C** at shown precision. This checks the assumed partition only. Total plant mass closure remains **OPEN**, including carbon from other feeds and formulation.

The implied product volume is *calculated* as 1,000 / 1.22 ≈ 820 L, already larger than the lossless harvest of 656 L. UF would increase the volume gap. Verify dilution and stabiliser additions against actual retentate activity before sizing recovery.

## Library overlap

| Entry | Connection and limit |
| --- | --- |
| `lactic-acid-1` | Compare sugar accounting. Acid recovery does not apply. |
| `l-lysine-1` | Compare aerobic fermentation utilities. Fungal broth needs its own transfer data. |
| `bioethanol-1` | Corn dry grind processes starch. Do not assign this cellulase demand to it. |
| `monoclonal-antibody-1` | Compare fed-batch scheduling and protein recovery boundaries. CHO purification requirements differ. |
| [729-glucose-syrup-dextrose.md](729-glucose-syrup-dextrose.md) | Possible upstream glucose supply. Reconcile dry glucose and syrup water. |
| `utility-wwtp` | Potential liquid waste receiver pending flow, organic load, salts and treatability data. |

## Open points and priority

**Retain P3.** Seek a pilot or plant campaign linking feed composition, measured titre, activity recovery and saleable output. Obtain matched protein and activity assays through storage, waste analyses and metered utilities including UF and cleaning. Reconsider priority when these data support a closed balance and an annual capacity.

## Source register

Public references support individual facts only. No inventory database or encyclopedia values are used. Third-party publications retain their own terms.

1. Novozymes, [Celluclast 1.5 L product sheet](https://www.sinerji-as.com/files/3d93b0f2-b6e8-4dcb-af88-3f383b85aff3.pdf), 2009, p. 1. Historical commercial specification.
2. [Analytical enzymatic saccharification review](https://doi.org/10.3390/en11112936), 2018, discussion of commercial preparations and reference 44. Application and protein assay variability.
3. [Laboratory and pilot production of Trichoderma cellulase](https://www.sciencedirect.com/science/article/pii/0960852491900996), public abstract. Industrial route evidence only.
4. [Glucose and lactose feed study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7731781/), results around figure 1. Laboratory evidence for feed sensitivity.
5. Humbird et al., [NREL/TP-5100-47764](https://www.energy.gov/sites/default/files/2014/03/f14/47764.pdf), 2011, section 3.4, especially tables 18–21. Conceptual on-site enzyme model.
