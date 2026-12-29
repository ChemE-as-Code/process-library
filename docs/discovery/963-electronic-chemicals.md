# Electronic chemicals — semiconductor-grade hydrogen peroxide

Unreviewed P3 discovery brief for [#963](https://github.com/ChemE-as-Code/process-library/issues/963), under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID reserved. Maturity not assessed. Discovery priority pending qualification.

## Route evidence and selection

| Candidate and route | Demonstrated scale | Decision |
| --- | --- | --- |
| Peroxide by reverse osmosis (RO), ion exchange and final filtration | A laboratory flat-sheet study tested RO on industrial peroxide [2]. The patent describes an integrated train through filling [3]. Integrated throughput and commercial deployment **OPEN**. | Retain the polishing sequence. Both feed and intermediate assays are documented. |
| Peroxide by RO alone | Laboratory membrane screening [2] | Metal rejection alone does not establish particle quality or purity after filling. |
| Electronic isopropanol by redistillation and filtration | Electronic finishing scale **OPEN** | The commodity model ends after dehydration. No paired impurity assays and distillation cut yields established here. |
| Electronic sulfuric acid by distillation | Electronic finishing scale **OPEN** | No qualified acid cut recovery or clean fill data identified here. |

Select **30 wt% aqueous hydrogen peroxide**, targeting Penta semiconductor grade 33360, sold in a 1 L pack [1]. The grade controls individual metals at ppb levels. Sodium at most 50 ppb is one screening criterion [1]. Release requires checking the full impurity profile, including acidity and residue, plus an agreed particle test on filled samples. No SEMI equivalence or supplier manufacturing route inferred.

## Boundary

Purchase technical 50 wt% peroxide at the gate. The patent blends industrial feed of this strength with concentrate from rectification of weaker liquor [3, claim 5]. **ASSUMED** purchased feed alone replaces that blend. Omit the concentrator and verify stabilisers, organics and metals at receipt. Upstream anthraquinone synthesis belongs to `hydrogen-peroxide-1`. IPA synthesis in `isopropanol-1` is also outside.

Pass feed through RO, polish the dilute permeate by ion exchange, adjust assay with purchased ultrapure water (UPW), filter for particles and fill under clean conditions. The assay trim is an **ASSUMED** addition to [3]. End at **1 t net accepted solution at the fill point** in 1 L bottles (**ASSUMED** precleaned HDPE, compatibility and closure qualification **OPEN**). Exclude container manufacture, distribution, fab use, external reject treatment and UPW production.

## Screening balance

Masses in kg per functional unit. Treat the liquid as peroxide and water only. **ASSUMED** steady operation with no decomposition, sampling loss or bed hold-up change. The patent reports a 31 wt% dilute stream and a concentrated stream spanning 50–70 wt% [3]. Choose 60 wt% reject **ASSUMED** to test once-through operation.

| Stream or demand | Basis per tonne |
| --- | --- |
| Accepted fill | *Calculated* 300 kg peroxide and 700 kg water at the nominal target [1]. |
| RO permeate before trim | *Calculated* P = 300 / 0.31 = 967.74 kg. |
| Concentrate purge | *Calculated* R = P × (0.50 − 0.31) / (0.60 − 0.50) = 1,838.71 kg to segregated recovery outside the gate. |
| Purchased technical solution | *Calculated* P + R = 2,806.45 kg. |
| UPW | *Calculated* trim = 1,000 − P = 32.26 kg. Startup and rinse demand **OPEN** pending campaign length and flush volumes. |
| Rework and recycle | **ASSUMED** 0 kg failed fills and 0 kg internal recycle. Quarantine failed lots if encountered. No credit for concentrate reuse described in [3]. |
| Resin and filters | Replacement mass and regenerant demand **OPEN** pending breakthrough, replacement policy and rinse tests. |
| Purification energy | Pumping and cooling in kWh/t **OPEN** pending measured pressure drops, circulation rates, pump efficiency and heat load. |

*Calculated* liquid residual = 2,806.45 + 32.26 − 1,838.71 − 1,000 = 0.00 kg/t. Peroxide residual before rounding = 0.50(P + R) − 0.60R − 300 = 0 kg/t. This excludes cleaning and consumables. Only *calculated* 21.4% of incoming peroxide reaches the fill. The assumed reject assay drives that result. At feed strength the reject could no longer balance a weaker permeate without another stream.

## Library overlap

Checked against `coverage.yaml`. No dedicated electronic peroxide finishing entry found.

| Neighbour | Coverage entry | Interface |
| --- | --- | --- |
| `hydrogen-peroxide-1` | Yes | 50 wt% feed candidate, trace composition unresolved |
| `isopropanol-1` | Yes | Commodity solvent for alternative case |
| `demineralised-water-1` | Yes | Potential feed to further water polishing, UPW quality unverified |
| [Ultrapure water #815](https://github.com/ChemE-as-Code/process-library/issues/815) | No dedicated entry | Trim and rinse supply |
| `hydrogen-fluoride-1` | Yes | Separate etchant precursor |
| `quartz-sand-1` | Yes | Sand beneficiation excludes high-purity grades |
| `silicon-metal-1` | Yes | Separate silicon supply chain |

## Open points and priority

Keep **P3**. First obtain simultaneous flow and assay measurements on both RO outlets with the proposed feed. Test whether concentrate reuse accumulates impurities. Require sustained membrane and resin compatibility data [4], decomposition monitoring, and paired pre-fill and bottled analyses before claiming grade or estimating saleable yield. Set an operating assay margin above the minimum once measurement uncertainty is known.

## Sources

1. Penta, [33360-11000 product listing and specification](https://www.pentachemicals.eu/en/chemicals/hydrogen-peroxide-30-595/33360-11000).
2. [RO removal of ionic metals from peroxide](https://www.sciencedirect.com/science/article/abs/pii/S1383586610003758), public abstract and experimental preview.
3. [US 2021/0009417 A1](https://patents.google.com/patent/US20210009417A1/en), claims 5–8 and process description.
4. [Review of membrane purification and concentration of electronic peroxide](https://www.mdpi.com/2077-0375/16/7/229), open review, research gaps.
