# Quinine from cinchona bark: the one alkaloid with an open extraction balance

**Unreviewed discovery brief for [#837](https://github.com/ChemE-as-Code/process-library/issues/837) (Alkaloids, P3) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved, no `coverage.yaml` entry is proposed, and calculation maturity and review are **not assessed**.

**"Alkaloids" is a biosynthetic class, not a process.** The class covers hundreds of compounds whose shared trait is a basic nitrogen atom in a ring, not a common feedstock or chemistry, and their industrial routes have nothing in common: leaching of dried plant material, fermentation, plant cell culture, semi-synthesis and total synthesis. #837 therefore cannot be modelled as one process. This brief picks the one product whose **isolation route is carried end to end by an open, citable balance**: **quinine sulphate dihydrate (BP/USP) by alkaline-lime pre-treatment and hot toluene percolation of dried cinchona bark, with acid back-extraction, isolation as quinine bisulphate and conversion to the sulphate.**

The balance comes from a 1989 UNIDO pre-feasibility study for a 300–650 t/a bark plant in the Philippines [1]. It is the only source found that gives feed assay, solvent ratio, stage yields, utilities, effluent and product grade on one basis.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks missing or unreliable data.

Four results shape the model:

- **1 t of quinine sulphate dihydrate takes about 23.5 t of dried bark** at 5% quinine-sulphate-equivalent assay (*calculated* from [1]). At the 3% bark that the same source treats as poor quality, it takes **64.5 t** — the feed assay, not the plant, sets the scale.
- **The solvent loop, not the chemistry, sets the energy.** Toluene distillation and solvent recovery take 64% of the process steam (*calculated* from [1, report p. 70a]), and the whole plant needs about **250 GJ of fuel per tonne of product** (*calculated*).
- **Only about 3% of the quinine is lost in the spent bark.** Roughly **12%** is lost in isolation and refining, into mixed-alkaloid residues the source calls uneconomic to work up (*calculated* from [1]).
- **The source's own yields do not multiply to its own overall yield.** Its stage yields give 80.7–83.6% bark-to-salts, against the 85.0% it uses for costing (*calculated*). This gap, and a 32 kg closure gap on the extraction charge, are the first things a real design has to resolve.

## Why this product, and what was rejected

The issue asks for a saleable grade, a documented feed, the outlet, and the demonstrated scale of each route before a reference case is chosen.

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Quinine salts from cinchona bark, solvent extraction** | ~600 t/a of anhydrous quinine alkaloid worldwide from ~10,000 t/a of bark, ~55% DR Congo, 30% Indonesia, 8% India, as of the 1999 record [4]. Plants named by the 1989 study: ACF (Netherlands) ~100 t/a and Boehringer Mannheim ~125 t/a of salts, Buchler ~50 t/a, West Bengal 25 t/a, Tamil Nadu 10 t/a, and an Indonesian plan for 150 t/a of salts [1, report pp. 39–40]; Seredou (Guinea) built in 1954 for 12.5 t/a of salts, extendable to 20 t/a on extended shifts, making quinine hydrochloride and quinine formate [3, report p. 3]. These are the capacities the two reports state for their own date; **whether any of these plants still operates, and at what capacity, was not established (OPEN)** | **Reference case.** The only route with an open feed-to-product balance |
| Opiate alkaloids from poppy straw or opium | Production, manufacture and stocks are published annually by the INCB under the 1961 Single Convention [6]. Its rank among alkaloid routes by mass is **not sourced here (OPEN)**: the INCB tables were not read for this brief | **Out.** No open extraction balance was found. The crop, the straw and every manufacturing step are licensed under the 1961 Convention, which makes a generic library process a poor fit |
| Caffeine and theophylline | Covered elsewhere | **Out of scope here.** Synthesis is [#1521](1521-caffeine-theophylline.md); natural caffeine from decaffeination is [#1310](https://github.com/ChemE-as-Code/process-library/issues/1310) |
| Tropane alkaloids (hyoscine/scopolamine) from *Duboisia* leaf | Australia exports about 1,000 t/a of leaf, about 70% of world demand, at about 6% total alkaloids on leaf dry weight [5] | **Out.** Leaf tonnage and assay are open, but no open extraction or crystallisation balance was found |
| Nicotine from tobacco | Not sourced (**OPEN**) | **Out.** Searching found patents and lab studies only, no plant balance |
| Vinca and taxane alkaloids, plant cell culture, microbial routes | Not sourced (**OPEN**). No output figure for any of these products was read for this brief, and the encyclopedia record cited in #837 was not read either | **Out.** Scale and data both missing |
| Total synthesis and semi-synthesis of any alkaloid | — | **Out**, per the scope agreed for this brief |

**Quinine is not treated as a controlled substance by the sources read here**, unlike the opiate route above: the 1989 study plans the bark, the extract and the salts as ordinary traded pharmaceutical commodities and names no narcotics licence anywhere in the plant or its market chapter [1, report pp. 28 and 88]. The schedules of the 1961 Convention were not checked themselves, so the legal status is stated from that indirect evidence only (**OPEN**). Quinine is on the core list of the WHO Model List of Essential Medicines for Children for curative malaria treatment [7]; its place on the adult list was not checked (**OPEN**).

## Basis and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of quinine sulphate dihydrate, (C20H24N2O2)2·H2SO4·2H2O, BP/USP grade | **ASSUMED** from the two main salts in [1, report p. 105] |
| Feed | Dried cinchona bark, 1,000 kg as charged = 880 kg solids + 120 kg water, 8% total alkaloids and 5% quinine-sulphate-dihydrate equivalent, the source's SQ2 (4.14% quinine alkaloid, *calculated* at its factor 1.2067) [1, report p. 121] | [1] |
| Mode and capacity | Batch. 1 t bark per batch, 16 h per two batches, 9 h from a cold start, 240 d/a; 300 t/a in year 1, 450 t/a later, up to 650 t/a on three shifts without new equipment [1, report pp. 85 and 90]. These are the design figures of a 1989 pre-feasibility study, not demonstrated throughputs; **whether the plant was ever built, and whether it ran at these figures, was not established here (OPEN)** | [1] |
| Geography | Reference case sited at the plantation region, bark transport dominating [1, report p. 93] | [1] |
| Inside | Weighing, grinding, alkalising with lime, hot toluene percolation, marc steam-stripping, solvent recovery and recycle, acid back-extraction, decolourising and filtration, isolation of quinine bisulphate, conversion to quinine sulphate, drying, milling and sieving, on-site effluent tank | Scope of #837 |
| Outlets | Quinine sulphate dihydrate BP/USP; quinine hydrochloride as the second salt; mixed residual alkaloids (no market, [1, report p. 104]); wet marc at ~50% water; alkaline aqueous effluent; vented combustion gases | [1] |
| Named out | Plantation, harvesting, bark drying; conversion of quinine to quinidine; tablets and injectables; off-site treatment of effluent and marc | [1, report pp. 89 and 128] |
| Second salt | Quinine hydrochloride shares the plant. Its reagents are listed below but the balance here follows the sulphate only | **ASSUMED** |

**Grades sold.** The source's market split is quinine sulphate 40%, quinine hydrochloride 40%, quinine alkaloid about 10%, the rest mainly bisulphate and dihydrochloride [1, report p. 88]. Technical quinine bisulphate is the in-house intermediate of choice but is not a sales product [1, report p. 88].

## Process chain

| Step | Reference value | What sets it |
| --- | --- | --- |
| Grinding | Hammer mill, 500 kg/h; 20 kg of moisture lost per tonne of bark | [1, report pp. 106 and 121] |
| Alkalising | 300 kg of lime and 850 kg of process water per tonne of bark, in a 4 m³ ribbon mixer | [1, report pp. 83, 106 and 121] |
| Extraction | Batch hot percolation (Soxhlet type), 3 m³, toluene; toluene in circulation 2,130 kg per tonne of bark, a solvent-to-feed ratio of **2.13 kg/kg**, make-up 39 kg (1.8% of the circulating inventory, *calculated*) | [1, report pp. 103 and 121] |
| Marc treatment | Draining, then in-situ steam stripping of the retained toluene, which is condensed and returned to the loop (recovery, not loss); marc leaves at 2,020 kg per tonne of bark, about 50% water. Residual toluene on the marc is not quantified (**OPEN**) | [1, report pp. 103 and 128] |
| Acid back-extraction | Alkaloids extracted directly from the warm toluene with sulphuric acid in a 3 m³ agitated vessel; 24.5 kg H2SO4 and 316 kg of water per tonne of bark; the source treats the acid extraction yield as effectively complete, because entrained acid returns with the recycled toluene | [1, report pp. 103–104, 89 and 121] |
| Isolation | Decolourising with active carbon and filter aid, filter press, caustic adjustment, cooling crystallisation, vacuum filtration; quinine isolated as bisulphate at **95–98% purity** | [1, report pp. 104 and 118] |
| Salts formation | Dissolution, carbon treatment, filtration, pH adjustment with ammonia, crystallisation, centrifuge, air drying, sieving | [1, report pp. 105 and 119] |
| Residues | Mother liquors alkalised to pH 11 and filtered; the mixed alkaloids recovered are stated to have essentially no market | [1, report pp. 104 and 118] |

**Extractor choice.** The source compares four extractors and rejects three: a tumbler would need about 60 m³ per tonne of bark with mineral oil, a continuous rotary extractor was quoted at about USD 1 M installed and had never been sold for cinchona, and supercritical CO2 was quoted at USD 2.0–2.5 M with no commercial cinchona experience and poor affinity for hydroxylated alkaloids [1, report pp. 101–103]. The batch percolator was chosen for low solvent charge, low capital and existing know-how [1, report p. 103].

## Screening balance

### Per tonne of bark charged, as given

All values from [1, report p. 121], for bark of 8% total alkaloids and 5% quinine-sulphate equivalent.

| Stream | kg | Note |
| --- | ---: | --- |
| Bark in | 1,000 | 880 solids, 120 water |
| Moisture lost in grinding | −20 | |
| Lime in | 300 | |
| Process water to the mixer | 850 | |
| **Charge to the extractor** | **2,130** | 1,180 solids, 950 water |
| Marc out | 2,020 | 1,060 solids, 960 water |
| Alkaloids into the toluene | 78 | with 2,130 kg of circulating toluene |
| Toluene make-up = **net** toluene loss from the loop | 39 | 45 l, *calculated* at 0.867 kg/l, matching the 45 l/t of the chemical list [1, report p. 83]. The source does not split it between vents, marc, effluent and fugitives (**OPEN**) |
| Sulphuric acid to the back-extraction | 24.7 | 24.5 kg H2SO4 + 0.2 kg water |
| Process water to the back-extraction | 316 | |
| **Acid extract** | **418.3** | 77.6 alkaloids, 24.5 H2SO4, 316.2 water |

**The extraction leg does not close: 2,130 kg in against 2,020 + 78 = 2,098 kg out, a gap of 32 kg (1.5%).** The source does not say where it goes. Non-alkaloid extractives carried into the toluene, and steam condensate taken up by the marc (whose water rises from 950 to 960 kg), are the obvious candidates, but neither is quantified (**OPEN**).

**The acid leg closes.** 78 alkaloids + 2,130 toluene + 24.7 acid + 316 water = 2,548.7 kg in; 418.3 acid extract + 2,130 recovered dirty toluene = 2,548.3 kg out, with 0.4 kg of alkaloid staying in the toluene. The quinine sub-balance (41.4 in the bark, 1.2 lost in the marc, 40.2 in the toluene extract, 40.1 in the acid extract) leaves 0.1 kg/t of bark unaccounted for: it enters the toluene and the source shows no stream taking it out again. At steady state the recycled toluene cannot accumulate it, so this is an **unresolved residual in the source's own balance**, not an inventory term; it is carried as such in [the quinine accounting](#quinine-accounting-per-tonne-of-product) below.

### Stage yields

| Stage | Yield, in quinine terms | Source |
| --- | ---: | --- |
| Extraction, for this bark | 96.9% *calculated* (40.1 of 41.4) | [1, report p. 121] |
| Extraction, tabulated for 8.7%/6% bark | 97.2% | [1, report p. 86] |
| Isolation to processable quinine bisulphate | 85–88% for bark at 5% SQ2 or better with quinine:cinchonidine up to about 4:1; 51.7% for 3% bark at 2:1 | [1, report p. 89] |
| Salts from bisulphate, quinine sulphate | 98% (direct); the detailed salt balance gives 95.3% in quinine terms | [1, report pp. 89 and 122] |
| **Overall bark to salts used for costing** | **85.0%** for 5% bark, 51.7% for 3% bark | [1, report p. 84] |

**The source's own yield table is unreliable.** Its total-alkaloid column lists 77 and 55 kg in the charge for barks of 8.7% and 5.0% total alkaloids, where 1,000 kg of bark holds 87 and 50 kg; the quinine column of the same table is self-consistent (*calculated*), so only the quinine figures are used here.

**These do not reconcile.** 0.969 × (0.85 to 0.88) × 0.98 = **80.7–83.6%**, against the 85.0% the study uses in its own chemical-cost calculation (*calculated*). Either the isolation range is pessimistic or the overall figure is optimistic; the brief keeps 85.0% to stay with the source's own costing basis, and flags the 1.4–4.3 point gap as the first item to settle (**OPEN**).

### Per tonne of product

Dried bark per tonne of quinine sulphate dihydrate, at 5% assay and 85.0% overall yield:

1,000 / (0.05 × 0.85) = **23,530 kg of bark** (*calculated*; the source's own programme, 300 t of bark giving 12.75 t of salts, is the same 23.53 t/t).

| Item | Per t of product | Arithmetic |
| --- | ---: | --- |
| Dried bark, 5% SQ2 | 23.53 t | basis |
| Lime | 7.06 t | 300 kg/t bark |
| Toluene make-up | 918 kg (1,059 l) | 39 kg/t bark |
| Sulphuric acid, extraction | 577 kg as H2SO4 | 24.5 kg/t bark |
| Sodium hydroxide | 2.00 t | 70 kg/t bark + 350 kg/t product |
| Active carbon and charcoal | 206 kg | 6 kg/t bark + 65 kg/t product |
| Filter aid (diatomite) | 130 kg | per t of product |
| Ammonia | 183 l | per t of product |
| Hydrochloric acid | 182 kg | per t of product, **hydrochloride route only** |
| Sulphuric acid, pure | 75 l | per t of product |
| Wet marc out | 47.5 t (24.9 t dry) | 2,020 kg/t bark |
| Process water | 59.4 m³ | 2,526 l/t bark |
| Purified water | 21.7 m³ | 922 l/t bark |
| Cooling water, net | 141 m³ | 6 m³/t bark; 1,412 m³ gross through the tower |
| Fuel | 59.8 Gcal = **250 GJ** | 2.54 Gcal/t bark |
| Electricity | 2,259 kWh | 96 kWh/t bark |

Chemical quantities are from the unit-input lists [1, report p. 83], which give some reagents per tonne of bark and others per tonne of product.

**Two input figures contradict each other.** The chemical list gives 30 l of technical sulphuric acid per tonne of bark, while the mass balance uses 24.5 kg of H2SO4. 30 l of concentrated acid would be about 55 kg. The acid strength is not stated, so the two can only be reconciled by assuming a dilute technical grade; it is kept **OPEN** rather than guessed. The list per tonne of product also mixes the sulphate and hydrochloride routes, so the hydrochloric acid and part of the caustic belong to the second salt, not to this functional unit (**ASSUMED**).

### Quinine accounting per tonne of product

1,000 kg of the dihydrate carries 828.7 kg of quinine alkaloid (*calculated* at the source's 1.2067 factor; its salt balance gives the same 82.9%).

| Quinine, kg | Amount | Share |
| --- | ---: | ---: |
| In the bark | 974.1 | 100% |
| **In the product** | **828.7** | **85.1%** |
| Lost in the marc | 28.2 | 2.9% |
| Lost in isolation, refining and salts, into residues and liquors | 114.8 | 11.8% |
| Unaccounted for in the toluene leg — *unresolved residual of the source's balance* | 2.4 | 0.2% |
| illustrative only: what the 39 kg/t of net toluene loss would carry at the circulating concentration (**ASSUMED**) | 0.4 | 0.04% |

**The 2.4 kg is a balance residual, not an inventory.** The source's extraction leg shows 40.2 kg of quinine entering the toluene and 40.1 kg leaving in the acid extract per tonne of bark, and the 0.1 kg difference — 2.4 kg per tonne of product — has no outlet in the source. A recycle loop at steady state cannot absorb a continuous 0.1 kg/t: whatever enters it must leave it, so the gap is an **unresolved residual of the source's balance** and cannot be read as material held in the loop. It may be a rounding artefact of a table given to 0.1 kg, an unstated loss (marc vapour, vent, effluent, degradation), or a stream the study omitted; the source does not say, and this brief has no basis to choose (**OPEN**).

**Recovered solvent is not lost solvent.** The marc steam-stripping and the distillation and solvent-recovery duties return toluene to the percolator — they are the recovery steps that keep 2,130 kg/t of bark circulating, and the toluene they handle is not a loss. The only net loss the source gives is the **39 kg/t of bark make-up** (1.8% of the circulating charge). **How that 39 kg divides between stripper vent, marc carry-over, condenser and vacuum vents, effluent and fugitive emissions is not stated anywhere in [1] (OPEN)**, and this brief makes no claim about which route dominates.

One candidate exit can therefore be sized only as an illustration: if the lost toluene left at the quinine concentration of the circulating solvent (1.0 kg of quinine in 2,130 kg of toluene), the 39 kg/t would carry about 0.02 kg of quinine per tonne of bark, **0.4 kg per tonne of product, 0.04%** (*calculated* on that **ASSUMED** premise). A vapour route would carry less than this and an entrained-liquid route more (**ASSUMED**, from quinine being non-volatile at these conditions; the source gives no partitioning data), but the shares of the routes are not known, and neither is the residual's own origin, so the figure is **neither a bound on nor an allocation of the 2.4 kg residual**. The quinine accounting therefore closes to 99.8% of the quinine in the bark, with 0.2% unassigned (**OPEN**).

The intermediate is **1,703 kg of undried technical quinine bisulphate** per tonne of sulphate (*calculated* from the salt balance: 100 kg of bisulphate at 51.07% quinine and 30% water gives 58.73 kg of BP/USP sulphate, 5.98 kg of recovered alkaloids and 2.67 kg of loss) [1, report p. 122].

For quinine hydrochloride the same source gives a direct yield of 72.08% and an overall yield of 95.88% in quinine terms, with the alkaloid recycled [1, report p. 123].

## Utilities, effluent and wastes

The heat balance for 1,000 kg of bark closes exactly as drawn [1, report p. 70a]: fuel 2.54 Gcal → boiler 1.65 (chimney and other losses 0.89, an efficiency of **65%**, *calculated*) → steam to process 1.633 and hot water 0.017. The process steam splits into toluene distillation 0.605, solvent recovery 0.444, drying 0.227, acid–toluene extraction 0.026 and miscellaneous loss 0.331. **Solvent duties are 64% of the process steam** (*calculated*).

- **Fuel.** 300 l of bunker fuel per tonne of bark, or 2 m³ of wood [1, report p. 79]. The bunker figure carries about 2.8 Gcal at an **ASSUMED** 9,400 kcal/l, 11% above the 2.54 Gcal of the heat balance — consistent at this precision.
- **Fuel from the crop.** Mature cinchona gives about 8 t of wood per tonne of bark; sun-dried at 18% moisture and an estimated 3,850 kcal/kg, 8.25% of it would cover the plant's heat [1, report p. 70]. The source states the estimate is unproven and excludes it from its economics.
- **Marc.** 2.02 t per tonne of bark at about 50% water, proposed for land infill, or dried and burnt to cover perhaps half the steam — not commercially demonstrated [1, report p. 128]. Its lime content is a constraint on both options.
- **Effluent.** About 1,200 m³/a ±20%, 4.8 m³/d, of which about 12% may carry traces of solvent; the rest is salt-bearing water, alkaline, treated mainly by pH adjustment [1, report p. 129]. The estimated composition is SO4²⁻ 1.98, Na⁺ 0.78, Cl⁻ 0.21, NH4⁺ 0.18, OH⁻ 0.14 and organics 0.56 g/l, with barium and sulphite in traces. **The throughput that 1,200 m³/a belongs to is not stated**: at the first-year 300 t/a it is 4.0 m³ per tonne of bark, at 500 t/a only 2.4 m³, against 3.45 m³ of process plus purified water (*calculated*, **OPEN**). No COD or BOD is given for the effluent itself; the brief has no basis to estimate one.
- **Air and safety.** The plant is a toluene plant: the extraction area is a separate, flameproof-classified building [1, report p. 124]. Ammonia, hydrogen chloride and sulphuric acid are the chemicals with posted limits [1, report pp. 128–129].

## Overlap check

Checked against `coverage.yaml`, `chemicals/chemicals.yaml`, the process folders and the discovery pages in this repository. **Nothing in the library covers quinine, cinchona or any plant-alkaloid isolation**: searching for "quinine", "cinchona" and "alkaloid" across the repository returns no hit outside this page.

| Repository item | Relation |
| --- | --- |
| [#1521 synthetic caffeine and theophylline](1521-caffeine-theophylline.md) | The nearest neighbour: also a methyl-nitrogen heterocycle in pharmacopoeial grade, but a built-from-scratch synthesis with no plant feed. No shared unit, no shared feed. Its natural-caffeine counterpart is #1310, a recovery boundary on green coffee |
| [#1665 vitamin D3](1665-vitamin-d3.md) | Bulk API, bought precursor, photochemistry; shares only the crystallise-filter-dry finishing train and the pharmacopoeial release idea |
| [#1504 vitamin E](1504-vitamin-e.md) | Synthetic all-rac product; no plant extraction, no overlap of feed or unit |
| `niacin-1`, `thiamine-1` | Both chemical syntheses of a vitamin; no extraction step. No overlap beyond the finishing train |
| `cyanocobalamin-1` | **The closest process in the library**: a biological feed (fermenter broth) at very low titre taken through release, adsorption, polish and antisolvent crystallisation. The *shape* of the problem is the same — a dilute natural source, a recovery train, a crystalline API — so its structure is the model to follow if this brief becomes a process. The feed, the solvents and the unit operations differ throughout |
| `lime-1`, `hydrated-lime-1` | Possible supplier of the 7 t of lime per tonne of product, the largest reagent by mass |
| `sulfuric-acid-1`, `chlor-alkali-1`, `ammonia-1`, `activated-carbon-1` | Possible suppliers of acid, caustic, ammonia and carbon |
| `toluene-disproportionation-1`, `p-toluenesulfonyl-chloride-1` | Consume toluene; the library has no toluene production entry, so solvent make-up would need an LCI entry |
| `lci/open/heat.yaml`, electricity and water entries | Utilities, once conditions match |
| `anaerobic-wastewater-pretreatment-1`, `lci/open/wastewater-treatment.yaml` | Weak alkaline salt effluent; do not apply a municipal dataset per cubic metre without checking the load |

## Open points

1. **A balance from a running plant.** All numbers here are a 1989 pre-feasibility study; whether the plant was built, and whether any plant has run this train, is **OPEN**. A current bark-to-salts balance from Indonesia, India or DR Congo would replace the lot.
2. **The yield gap.** Reconcile 96.9% × 85–88% × 98% against the 85.0% overall used for costing, and fix the isolation yield as a function of the quinine:cinchonidine ratio.
3. **The 32 kg closure gap** on the extraction charge: how much non-alkaloid matter leaves with the toluene, and how much steam condensate stays in the marc.
4. **The 2.4 kg/t residual in the toluene leg.** 0.1 kg per tonne of bark enters the recycled solvent with no exit stream given; it cannot accumulate at steady state, so the source's extraction leg has an unresolved gap. The 39 kg/t of **net** toluene loss (make-up; distinct from the toluene recovered by stripping and distillation and returned to the loop) needs to be resolved into its routes — vents, marc carry-over, effluent, fugitives — which the source does not split, and the sub-balance re-read at better than 0.1 kg precision, before that quinine can be assigned to a flow.
5. **Acid, caustic and ammonia strengths**, so that the 30 l/t and 24.5 kg/t sulphuric figures can be reconciled and the reagents split between the sulphate and hydrochloride routes.
6. **Bark assay and supply today.** Pharmaceutical bark is specified at 6% total alkaloids or more, total alkaloids run 3–15%, and selected clones have reached 14–16% quinine on dry bark [4]. Current plantation assays, and whether 5% SQ2 is still the planning basis, are **OPEN**.
7. **Effluent load.** COD, BOD, suspended solids and the throughput basis of the 1,200 m³/a estimate.
8. **Marc disposal.** Composition, lime content, calorific value and whether burning or land application is practised.
9. **Product release.** Current BP/USP/Ph. Eur. monograph limits, residual toluene specification and drying end point.
10. **Prices and allocation.** Quinine salts moved from USD 180/kg (1977) to USD 60/kg (1982/3) and USD 80–82/kg (1994) [3, report p. 5]; the quinidine and hydrochloride co-products and the valueless residual alkaloids need a current price basis before any allocation.
11. **Whether the class issue stays open.** #837 is a class, not a product. If this brief becomes a process, the remaining alkaloid families (opiates, tropanes, nicotine, vinca and taxanes) each need their own issue and their own route evidence.

**Next bounded deliverable:** a block flow diagram of the batch train with the toluene loop, the acid loop and the mother-liquor returns drawn as streams, carrying the per-tonne-of-bark balance above and an explicit statement of where the 32 kg and the yield gap are put. A process folder should only be started once an isolation yield is sourced on a stated bark quality — until then every tonne-per-tonne figure here rests on one 1989 design study whose realisation is unverified.

## Source register

All sources were accessed on 2026-12-29. Facts are restated in our own form; no text, tables or figures are reproduced. The UNIDO reports are scans whose automatic text layer misreads digits. Every figure that carries a number in this brief was re-read from the page image (study [1]: the mass balance p. 121, the extraction-yield table p. 86, the chemical inputs p. 83, the heat balance p. 70a, the effluent estimate p. 129; report [3]: pp. 3 and 5). Figures taken from running text elsewhere in [1] were cross-checked arithmetically against those pages wherever the two overlap.

| # | Source | Read | Licence and reuse |
| --- | --- | --- | --- |
| 1 | [UNIDO, *Pre-feasibility study on processing cinchona for quinine in the Philippines* (DP/PHI/87/019, W. N. Walker & Co., August 1989)](https://downloads.unido.org/ot/48/40/4840938/15001-20000_18500.pdf), printed report page numbers | Front matter (summary, glossary); market pp. 28, 39–40; raw materials, inputs and capacity pp. 70, 70a, 79–92; technology, flow sheets and balances pp. 101–107, 116–123; effluents pp. 128–129 | UNIDO fair use policy: quoting and referencing for educational and research purposes with credit to UNIDO. Facts only |
| 2 | [UNIDO, *Report on cinchona bark analysis methods and results* (DP/PHI/87/019 Amendment 1, June 1990)](https://downloads.unido.org/ot/48/40/4840873/15001-20000_18437.pdf) | Title and synopsis only; **not used for any number here** | As above |
| 3 | [UNIDO, *Fact-finding and preparatory assistance mission … Republic of Guinea* (ISED/R.2, 17 January 1994)](https://downloads.unido.org/ot/48/06/4806030/20001-_20993.pdf), printed report page numbers | Abstract and history pp. i, 3–5 | As above |
| 4 | [PROSEA record 485, *Cinchona* L.](https://prosea.prota4u.org/view.aspx?id=485), Staritsky, Huffnagel, Dharmadi and Dalimoenthe, Plant Resources of South-East Asia 12(1), 1999 | Production, country shares, bark alkaloid contents and plantation yields | Page states CC BY-NC-SA 3.0 Netherlands for the texts, illustrations excluded. **Facts restated only; no text reused**, since the licence is not compatible with this repository's CC BY-4.0 |
| 5 | [Xue et al., *Micropropagation of Duboisia species via shoot tip meristem*, Horticulturae 9(12):1313 (2023)](https://doi.org/10.3390/horticulturae9121313), introduction | Leaf export tonnage, share of world demand and total alkaloid content | MDPI, CC BY 4.0. Facts only |
| 6 | [INCB, *Narcotic Drugs* technical report series (E/INCB/2025/2 and earlier)](https://www.incb.org/incb/en/narcotic-drugs/Technical_Reports/narcotic_drugs_reports.html) | **Not read.** Cited only as where opiate raw-material and morphine statistics are published | UN document |
| 7 | [WHO EML record for quinine](https://list.essentialmeds.org/medicines/381) | Children's core-list status and the oral solid forms | WHO list content, reproduced nowhere here; single fact only |

**Leads not used.** [Ochoa et al., *Plants* 14(3):364 (2025)](https://doi.org/10.3390/plants14030364) (CC BY 4.0) optimises microwave- and ultrasound-assisted extraction of quinine from Ecuadorian *C. officinalis* bark and reports a few mg per g of bark, with figures that differ between its abstract, results and conclusions; it is an analytical method study and gives no balance that could be used here. [Alkaloids, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a01_353.pub2) is a discovery pointer only, as recorded in #837; nothing from it is used. Company statements about current producers (Pharmakina in Bukavu, PT Sinkona Indonesia Lestari in West Java) were seen in search results but gave no citable, dated capacity, so current scale stays **OPEN**.
