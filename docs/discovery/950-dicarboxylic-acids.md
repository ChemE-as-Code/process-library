# Dicarboxylic acids — succinic acid from glucose

**Unreviewed discovery brief for [#950](https://github.com/ChemE-as-Code/process-library/issues/950) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

Select **crystalline bio-based succinic acid** for the family gap. Sarnia remains the historical reference because BioAmber documented the dextrose syrup feed, commercial yeast fermentation and plant design capacity (1). Production stopped in August 2018 after BioAmber filed for bankruptcy in May. An LCY company bought the assets in October 2018 and expected the plant to remain idle for several months (5, 6). Subsequent operation is OPEN. Roquette provides an independent market specification (2). Keep this at discovery priority P3 pending an isolated yield and recovery inventory. No existing process buys this acid.

## Boundary and product

Functional unit — **1 t dry crystals at the dryer outlet**, targeting white powder with at least 99.5 wt% succinic acid on dry solids, following BIOSUCCINIUM (2). This is a grade benchmark. Sarnia lot compliance is OPEN.

| Step | Gate or operation |
| --- | --- |
| In | Purchased dextrose syrup (1), CO₂, water, nutrients and utilities. Exclude starch processing and gas production. |
| Conversion | Yeast fermentation to aqueous succinic acid (1). |
| Isolation | ASSUMED clarification, concentration, crystallisation, solid separation and drying. Include mother liquor recycle and purge. |
| Out | Bulk free acid before packaging, vent to gas handling, cells to treatment and purge and wash water to wastewater treatment. Exclude distribution and polymerisation. |

## Routes and demonstrated scale

| Route | Demonstration and limits |
| --- | --- |
| Sugar fermentation | BioAmber, Sarnia, Ontario, started commercial production in October 2015. The 2016 Form 10-K expected full capacity only by 2018 (1). No evidence reviewed shows that output reached the **30,000 t/year nameplate**. BioAmber filed for bankruptcy in May 2018 and stopped production in August. LCY Biotechnology bought the assets in October, with an idle period expected (5, 6). Later operation OPEN. |
| Maleic anhydride hydrogenation and hydration | Nippon Shokubai identifies industrial hydrogenation and dates its commercial acid launch to 1950 (3). That year dates the product only. Specific unit, nameplate and output OPEN. Fossil maleic feed would miss the renewable carbon target. |
| Recovery from adipic acid manufacture | The library models a mixed purge. No dated demonstration of isolated saleable succinic acid from that stream established here. Scale OPEN, excluded. |

The laboratory glucose batches of van Heerden and Nicol (2013, table 3) support a separate stoichiometric check (4). Their experimental yields do not establish commercial yeast performance.

## Balance per tonne

Use the ideal glucose–CO₂ balance of van Heerden and Nicol (4), scaled to whole molecules:

    7 C6H12O6 + 6 CO2 → 12 C4H6O4 + 6 H2O

ASSUMED limiting case with complete conversion at the theoretical yield, complete recovery and pure dry product. This gives *calculated* 1.124 kg acid/kg glucose. Using formula masses of 180.156, 44.009, 118.088 and 18.015 kg/kmol respectively gives the following dry-feed equivalent.

| Flow | kg per functional unit | Basis and fate |
| --- | ---: | --- |
| Glucose in | 889.94 | *calculated*, dry syrup solids as glucose |
| CO₂ in | 186.34 | *calculated*, net uptake only |
| Succinic acid out | 1,000.00 | ASSUMED pure basis, to sale |
| Reaction water out | 76.28 | *calculated*, joins process water |

**Closure residual** (*calculated*, inputs less outputs) = 889.94 + 186.34 − 1,000.00 − 76.28 = **0.00 kg/t** for this reaction alone. Net uptake cannot establish purchased gas demand or a carbon credit.

**Laboratory comparison.** Van Heerden and Nicol report a final batch yield of 0.94 g succinic acid/g glucose (4). That implies about **1,064 kg glucose/t acid** (1,000 ÷ 0.94) before recovery losses. Sarnia’s yield remains OPEN.

Whole-plant closure is OPEN. Syrup water, dilution and wash water, nutrients, air, gas losses, cell solids, side acids, dissolved product losses, condensate and wastewater are OPEN. Steam for concentration and drying, cooling duty and electricity are OPEN.

No glycerol, pelargonic acid or caprylic acid arises in this reaction. No salt export is assumed. Neutralisation and re-acidification could send salts to the purge (OPEN quantity and treatment). Under the [system model](../system-model.md), retain single output if residues are wastes. If a salt or biomass is sold, first examine subdivision, then determine whether prices require economic or mass allocation of shared burdens.

## Library overlap

[#1365](https://github.com/ChemE-as-Code/process-library/issues/1365) covers both succinic acid and succinic anhydride. Reuse this fermentation assessment for its acid candidate to avoid a duplicate process entry. Anhydride production lies outside this brief.

Checked 2026-12-29 against the local tree, including discovery briefs.

| Scope | processes/ and coverage.yaml | chemicals/chemicals.yaml and lci/mappings.yaml |
| --- | --- | --- |
| Succinic acid | No isolated product. The DBA waste of adipic-acid-1 contains succinic and glutaric acids. The [GBL brief](880-butyrolactone.md) mentions a possible use. | No succinic acid slug or dedicated mapping. |
| Reference feeds | Glucose syrup is already used by lactic-acid-1. No standalone glucose production identified. | Glucose and carbon dioxide registered and mapped. Check gas origin before using the CO₂ mapping. |
| Other family members outside scope | adipic-acid-1, fumaric-acid-1 and oxalic-acid-1 already exist. sebacic-acid-1 takes castor oil and azelaic-acid-1 takes oleic acid. | Castor oil and oleic acid registered, no dedicated mappings under those slugs. |
| C12 chain outside scope | butadiene-1 and butadiene-dehydrogenation-1 supply butadiene. [Cyclododecatriene](939-cyclododecatriene.md) remains a discovery topic. dodecanedioic-acid-1 starts at cyclododecanol and cyclododecanone. | Butadiene registered with butadiene-atlas mapping. No cyclododecatriene slug or mapping found. |
| Potential consumers | polyamide-66-1 and polyester-polyols-1 use adipic acid, polyamide-6-1 and polyamide-12-1 use lactams, pet-1 uses aromatic diacids. | No succinate feed mapping to replace. |

A new entry would add a product but **close no current feed gap**.

## Open points

- Verify whether succinic acid production resumed after the October 2018 sale and obtain measured annual output. The shutdown and planned idle period are documented (5, 6). Subsequent operating status and attainment of nameplate remain OPEN.
- Obtain a matched syrup analysis, fermentation yield, broth concentration and isolated recovery for one commercial route.
- Verify purification, salt formation, purge composition and utility measurements against that same boundary.
- Identify a buyer such as a future polybutylene succinate process and confirm its impurity limits.

## Source register

1. [BioAmber, 2016 Form 10-K](https://www.sec.gov/Archives/edgar/data/1534287/000156459017004653/bioa-10k_20161231.htm), Item 1, Sarnia facility and sugar sourcing.
2. [Roquette, BIOSUCCINIUM product brochure](https://www.roquette.com/-/media/documentation/biosuccinium/roquette-brochure-biosuccinium-general-enabling-sustainable-materials.pdf#page=4), grade and renewable carbon claim.
3. [Nippon Shokubai, succinic acid](https://www.shokubai.co.jp/en/products/detail/succinic/), production chemistry and launch history.
4. [Van Heerden and Nicol, Microbial Cell Factories 12, 80 (2013)](https://doi.org/10.1186/1475-2859-12-80), optimum overall stoichiometry and laboratory batches.
5. [Biomass Magazine, LCY Chemical purchases BioAmber assets, Sarnia biorefinery](https://biomassmagazine.com/articles/lcy-chemical-purchases-bioamber-assets-sarnia-biorefinery-15729), bankruptcy and asset sale.
6. [Bringing BioAmber back will take time, 9 November 2018](https://cknewstoday.ca/sarnia/news/2018/11/09/bringing-bioamber-back-will-take-time), Sarnia shutdown and restart expectations.
