# Electronic chemicals — semiconductor-grade hydrogen peroxide

Unreviewed P3 discovery brief for [#963](https://github.com/ChemE-as-Code/process-library/issues/963), under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID reserved. Maturity not assessed. Discovery priority pending qualification.

## Route evidence and selection

| Candidate and route | Demonstrated scale | Decision |
| --- | --- | --- |
| Peroxide by reverse osmosis (RO), ion exchange and final filtration | A laboratory flat-sheet study tested RO on industrial peroxide [2]. Verified integrated throughput **OPEN**. | Retain for screening to test whether RO reduces the metal load on the resin [2]. |
| Hydrogen peroxide by distillation (rectification) plus ion exchange | Demonstrated scale for this combination **OPEN** [4] | Use as the benchmark for impurity removal, yield and energy demand. |
| Peroxide by RO alone | Laboratory membrane screening [2] | Metal rejection alone does not establish particle quality or purity after filling. |
| Electronic isopropanol by redistillation and filtration | Electronic finishing scale **OPEN** | The commodity model ends after dehydration. No paired impurity assays and distillation cut yields established here. |
| Electronic sulfuric acid by distillation | Electronic finishing scale **OPEN** | No qualified acid cut recovery or clean fill data identified here. |

Review [4] describes the complete membrane cascade as conceptual and treats membranes as complementary to distillation and ion exchange. With purchased feed already at 50 wt%, the proposed train needs no concentration step. Retain one RO purification step followed by ion exchange and filtration [3] pending a comparison with the benchmark at equal filled quality.

Patent [3] claims annual capacities of 6,000 t/a G4 and 15,000 t/a G1 electronic peroxide plus 1,523 t/a industrial-grade by-product. These figures are unverified and cover the integrated process including rectification.

Select **30 wt% aqueous hydrogen peroxide**, targeting Penta semiconductor grade 33360, sold in a 1 L pack [1]. The grade controls individual metals at ppb levels. Sodium at most 50 ppb is one screening criterion [1]. Release requires checking the full impurity profile, including acidity and residue, plus an agreed particle test on filled samples. No SEMI equivalence or supplier manufacturing route inferred.

## Boundary

Purchase technical 50 wt% peroxide at the gate. The patent blends industrial feed of this strength with concentrate from rectification of weaker liquor [3, claim 5]. **ASSUMED** purchased feed alone replaces that blend. Omit the concentrator and verify stabilisers, organics and metals at receipt. Upstream anthraquinone synthesis belongs to `hydrogen-peroxide-1`. IPA synthesis in `isopropanol-1` is also outside.

Use RO to remove trace impurities at approximately constant peroxide assay. Polish the 50 wt% permeate by ion exchange, dilute to 30 wt% with purchased ultrapure water (UPW), filter for particles and fill under clean conditions. This bulk dilution is **ASSUMED**. End at **1 t net accepted solution at the fill point** in 1 L bottles (**ASSUMED** precleaned HDPE, compatibility and closure qualification **OPEN**). Exclude container manufacture, distribution, fab use, external reject treatment and UPW production.

## Screening balance

Masses in kg per functional unit. Treat the liquid as peroxide and water only. **ASSUMED** steady operation with no decomposition, sampling loss or bed hold-up change. Patent [3] reports 31 wt% permeate and 50–70 wt% concentrate. That split is inconsistent with its statement that preferred membranes pass peroxide and water at about the same rate, preserving concentration. **ASSUMED** feed, permeate and reject all contain 50 wt% peroxide.

Before purge losses, 600 kg of 50 wt% feed plus 400 kg UPW gives 1,000 kg of 30 wt% solution. For screening, **ASSUMED** 96% RO mass recovery with the remaining 4% of feed purged to remove retained impurities.

| Stream or demand | Basis per tonne |
| --- | --- |
| Accepted fill | *Calculated* 300 kg peroxide and 700 kg water at the nominal target [1]. |
| RO permeate before dilution | *Calculated* 300 / 0.50 = 600 kg. |
| Purchased technical solution | *Calculated* 600 / 0.96 = 625 kg. |
| RO reject purge | *Calculated* 625 × 0.04 = 25 kg containing 12.5 kg peroxide to segregated recovery outside the gate. |
| UPW | *Calculated* dilution demand = 1,000 − 600 = 400 kg. Startup and rinse demand **OPEN** pending campaign length and flush volumes. |
| Rework and recycle | **ASSUMED** 0 kg failed fills and 0 kg internal recycle. Quarantine failed lots if encountered. No credit for concentrate reuse described in [3]. |
| Resin and filters | Replacement mass and regenerant demand **OPEN** pending breakthrough, replacement policy and rinse tests. |
| Purification energy | Pumping and cooling in kWh/t **OPEN** pending measured pressure drops, circulation rates, pump efficiency and heat load. |

*Calculated* total mass residual = 625 + 400 − 25 − 1,000 = 0 kg/t. Peroxide residual = 625 × 0.50 − 25 × 0.50 − 300 = 0 kg/t. Peroxide utilisation = 300 / 312.5 = 96%, set by the assumed recovery. Cleaning and consumables are excluded.

On a product mass basis, the claimed by-product ratio is 1,523 / (6,000 + 15,000) = 7.25% (72.5 kg/t), about 2.9 times the screening purge of 25 kg/t (2.5%). The patent covers two grades and additional operations, so its by-product ratio cannot establish RO recovery for this boundary.

## Library overlap

Checked against `coverage.yaml`. No dedicated electronic peroxide finishing entry found.

| Neighbour | Coverage entry | Interface |
| --- | --- | --- |
| `hydrogen-peroxide-1` | Yes | 50 wt% feed candidate, trace composition unresolved |
| `isopropanol-1` | Yes | Commodity solvent for alternative case |
| `demineralised-water-1` | Yes | Potential feed to further water polishing, UPW quality unverified |
| [Ultrapure water #815](https://github.com/ChemE-as-Code/process-library/issues/815) | No dedicated entry | Dilution and rinse supply |
| `hydrogen-fluoride-1` | Yes | Separate etchant precursor |
| `quartz-sand-1` | Yes | Sand beneficiation excludes high-purity grades |
| `silicon-metal-1` | Yes | Separate silicon supply chain |

## Open points and priority

Keep **P3**. Measure feed and both RO outlet flows, peroxide assays and trace impurities simultaneously. Verify assay preservation, determine the purge needed for stable rejection and check for impurity buildup under reuse. Confirm UPW purity and dilution demand at the measured permeate assay. Compare resin life, yield and energy with rectification plus ion exchange. Require sustained membrane and resin compatibility data [4], decomposition monitoring, and paired pre-fill and bottled analyses before claiming grade or estimating saleable yield. Set an operating assay margin above the minimum once measurement uncertainty is known.

## Sources

1. Penta, [33360-11000 product listing and specification](https://www.pentachemicals.eu/en/chemicals/hydrogen-peroxide-30-595/33360-11000).
2. [RO removal of ionic metals from peroxide](https://www.sciencedirect.com/science/article/abs/pii/S1383586610003758), public abstract and experimental preview.
3. [US 2021/0009417 A1](https://patents.google.com/patent/US20210009417A1/en), claims 5–8 and process description.
4. [Review of membrane purification and concentration of electronic peroxide](https://www.mdpi.com/2077-0375/16/7/229), open review, research gaps.
