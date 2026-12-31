# Biotechnology in weed control — treated soybean seed

**Unreviewed discovery brief** for [#1402](https://github.com/ChemE-as-Code/process-library/issues/1402) in [coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) and [parent #306](https://github.com/ChemE-as-Code/process-library/issues/306). **Priority P3.** No process ID reserved. Maturity not assessed.

Select **bagged, film-coated, herbicide-tolerant Enlist E3 soybean planting seed**. The purchased seed already carries the tolerance trait. The plant adds a protective seed treatment. Merschman Seeds markets this trait and reports routine treatment of its soybean line (2). That establishes commercial sale. Plant throughput is **OPEN** and **deployment of the exact route is unverified**.

## Interpreting the chapter title

The title (1) identifies a field of use. The route selection is ours.

| Candidate | Decision |
| --- | --- |
| Treated seed | Keep. Industrial soybean slurry treatment has been studied through storage (3). A rotating drum with spray and drying air (4) gives a plausible finishing line with a weighable outlet. |
| Microbial bioherbicide powder or oil dispersion | Exclude. This would require its own medium supply, inoculum train, production fermenter, harvest and concentration, then formulation and possibly drying. Viable spores per unit product would govern release. None of those operations supplies the seed trait. |
| Breeding or trait development alone | Exclude. Developing a variety provides no repeatable finishing balance. Close the candidate if only trait development falls within the intended scope. |

## Factory gate and battery limits

Functional unit **ASSUMED** to be **1,000 kg net treated seed** in released bags from a single identified variety and lot. Require identity, germination, coating uniformity and moisture checks before release. Acceptance limits and seeds per bag are **OPEN**. Mass alone cannot establish planting area.

| Boundary | Proposed scope (**ASSUMED**) |
| --- | --- |
| Purchased | Cleaned, graded tolerant planting seed, aqueous treatment concentrate, polymer binder, dilution water, bags and labels. Water carries the coating. Any surfactant is included in the concentrate. No fermentation medium or separate solid carrier. |
| Utilities | Electricity for drives, pumps and fans, filtered air, heat for drying and water for cleaning. |
| Inside | Verify lot, screen out damaged seed, mix and meter slurry, spray onto tumbling seed in a perforated drum, dry with air, filter exhaust, sample, weigh, bag and release. |
| Leaving | Bagged seed, water vapour in exhaust, rejected seed, collected coating residue, spent filters and cleaning effluent. Segregate wastes for external handling. No co-product credit. |
| Outside | Trait and strain development, multiplication in the field, upstream conditioning, treatment manufacture, registration, distribution, sowing, herbicide application and waste treatment. |

## Screening mass balance

All charges and splits below are **ASSUMED** for accounting only. They do not specify an application rate for a commercial treatment. Combine concentrate and binder on a nonvolatile basis and count their water with dilution water. Assume unchanged native seed moisture and full removal of added water.

| Stream per functional unit | Mass and basis |
| --- | --- |
| Seed receipt and screening | **ASSUMED** 1,000 kg received and 0.4% rejected. *Calculated* rejects 4 kg and accepted seed 996 kg. |
| Slurry charge | **ASSUMED** 10 kg containing 55% water, 25% binder solids and 20% treatment solids. *Calculated* inputs 5.5, 2.5 and 2 kg respectively. |
| Coating and drying | **ASSUMED** loss of one ninth of each solids fraction to dry residue. *Calculated* residue 4.5 / 9 = 0.5 kg, retained coating 4 kg and evaporation 5.5 kg. |
| Net product | *Calculated* 996 + 4 = 1,000 kg, including 0.4% dry coating by mass. |

*Calculated* total in = 1,000 + 10 = **1,010 kg**. Total out = 1,000 + 4 + 0.5 + 5.5 = **1,010 kg**. The screen excludes packaging, dry air, filter media and between-lot cleaning flows. Their inventories are **OPEN**. Medium charge, biomass yield on substrate and fermenter aeration are inapplicable. Drying airflow, fan electricity and heat are **OPEN** pending air conditions, residence time and a germination-compatible drying test.

## Library comparison

The existing designs (5) make lactic acid through fermentation and ester purification (`lactic-acid-1`), feed granulate (`l-lysine-1`), crystalline antibiotic salt (`penicillin-g-1`) and purified antibody via Protein A (`monoclonal-antibody-1`). The [enzyme brief](969-enzyme-production.md) tracks activity through concentration and formulation. Here the purchased seed remains in the bag. The main yield risk is loss of germination even when mass recovery looks excellent. A low-value microbial weed-control formulation would likewise prioritise viable spore recovery and formulation cost over molecular purity. Its economics cannot be assigned to branded seed.

## Source register

1. Kirk-Othmer, Biotechnology in Weed Control, [encyclopedia DOI](https://doi.org/10.1002/0471238961). Issue title and collection identifier only. Edition, chapter DOI and sections **OPEN**. No chapter content used.
2. [Merschman Seeds soybean catalogue](https://merschmanseeds.com/products/soybeans), Enlist E3 offering and standard treatment statement. Commercial facts only, no vendor material reproduced.
3. [Journal of Seed Science, industrial soybean treatment](https://www.scielo.br/scielo.php?pid=S2317-15372018000100067&script=sci_arttext&tlng=en), study objective and germination findings. Factual summary only. No cultivar results transferred to the proposed product.
4. [BCPC proceedings on seed application](https://www.bcpc.org/wp-content/uploads/2021/10/Application-to-Seeds-and-Soil-Innovative-techniques-I.pdf#page=9), drum film coating and exhaust filtration discussion. Equipment principle only. No text or figures reused.
5. Repository sources under CC BY 4.0 for designs and data. Opening design descriptions in each named process’s `DESIGN.md` and route and gate sections of [#969](969-enzyme-production.md). Internal comparison only.

## Qualification decision

**Keep at P3.** Commercial finishing is documented, but its connection to weed control depends entirely on the incoming trait. **OPEN** before promotion are chapter scope, confirmation of the coating equipment for a named variety, throughput, actual solids pickup and losses, utility metering and germination after storage. Seek paired untreated and finished lot records to establish how much saleable seed survives finishing.
