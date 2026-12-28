# Cultured dairy products

[#764](https://github.com/ChemE-as-Code/process-library/issues/764) · [Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174). Unreviewed discovery brief. No process ID reserved. Maturity not assessed.

## Product and boundary

Select **plain stirred cow’s milk yoghurt** at nominal **3.0% fat** (ASSUMED within [1], Fat) and **12.19% total solids** (calculated below). The basis is one tonne of bulk product at the industrial yoghurt cooler outlet. Tank fermentation allows the dairy to measure acidity and cool the stirred gel before filling [1, Stirred yoghurt, Fig. 13.11].

Start with accepted raw milk. Include separation, cream return, homogenisation, heat treatment, cooling to inoculation temperature, starter addition, fermentation, stirring and **first product cooling**. Exclude **concentration** throughout and **packaging**, including filling, containers and closures. Final chilling after packing, cold storage, distribution and upstream milk production are outside. The outlet temperature is an intermediate processing target.

## Routes

| Product | Consequence for the boundary [1, Yoghurt and Production of yoghurt] |
| --- | --- |
| Stirred, plain (selected) | Break the gel gently during transfer to the cooler. Retain the serum. |
| Set | Fill before incubation. The package enters the fermentation and cooling steps. |
| Strained | Removing serum after fermentation requires a measured acid whey stream and a new yield balance. |
| Drinking or fruit yoghurt | Specify additional shear or ingredient preparation and blending before sizing. |

## Operating basis

Homogenise the adjusted milk, then heat to **90–95 °C for 5 min** [1, Yoghurt milk preparation, Pasteurization]. Recover heat into incoming milk and finish cooling with water [1, Cooling the milk]. Feed successive insulated tanks at **42–43 °C**, adding direct starter during filling. Allow **4–5 h** for fermentation [1, Stirred yoghurt]. This excludes filling, discharge and washing. Use **pH 4.2–4.5** as the fermentation endpoint and cool to **15–22 °C** to slow acidification [1, Cooling the yoghurt]. Release pH after storage remains OPEN.

## Balance per tonne

Use raw milk with 3.9% fat and 13.0% solids [2, Table 2.3], cream at 40% fat [3, Fig. 9.1 discussion] and skim at 0.05% fat (ASSUMED). Assume no losses and negligible starter mass for the preliminary split. All masses below are calculated in kg on a wet basis.

| Stream | kg | Destination |
| --- | ---: | --- |
| Raw milk | 1,024.93 | Separator |
| Skim | 926.16 | All to blend |
| Gross cream | 98.77 | Split below |
| Returned cream | 73.84 | Blend with skim |
| Surplus cream | 24.93 | Separate treatment |
| Stirred yoghurt | 1,000.00 | Filler inlet |

For raw milk mass M, fat conservation gives 0.039 M = 30 + 0.40 (M − 1,000). Gross cream is M × (0.039 − 0.0005)/(0.40 − 0.0005). Assuming uniform composition of the fat-free phase, the blend retains 970 × (13.0 − 3.9)/(100 − 3.9) = 91.85 kg nonfat solids [2]. Adding 30 kg fat gives 121.85 kg solids and leaves 878.15 kg water by difference. These are blend estimates carried through fermentation unchanged (ASSUMED).

Added water, milk powder, protein concentrate and acid whey discharge are each zero by route choice. Freeze-dried starter [1, Stirred yoghurt] adds **C kg/t, OPEN**. With the tabulated milk feed, inputs exceed listed outputs by C. For exact mass closure at fixed output, scale every milk and cream flow by (1,000 − C)/1,000 and recalculate composition with the starter assay.

## Utilities and wastes

Thermal energy (kWh heat/t) and electricity (kWh/t) are **OPEN**. Meter heating and wash duties after heat recovery. Separate electricity for separation, pumping, homogenisation, agitation and cooling from downstream cold-room and filler loads.

Include cleaning in place for tanks, pipework and heaters. Track rinse water, sodium hydroxide and nitric acid [4, detergent discussion, paragraph on common alkalis and acids]. Quantities per wash and washes per tonne are OPEN. Segregate recoverable product before rinsing and record separator sludge, discarded gel, milk solids in rinses and spent washes separately (ASSUMED waste accounting).

## Library links

Reuse the split method from [market milk and cream](760-market-milk-cream.md). [Cheesemaking](748-cheesemaking.md) competes for milk. Check acid whey composition before proposing [whey fractionation](750-whey-fractionation.md) for a strained variant. Fortification would add an input from [dairy powders](762-dairy-powders.md).

## Open questions

- Does the unfortified blend meet viscosity and serum retention targets across seasonal milk compositions?
- What starter dose, tank turnaround and cooler throughput maintain the endpoint through discharge?
- What do measured product recovery and utility meters show over a full production and cleaning cycle?

The balance covers ideal milk standardisation. It excludes fermentation component changes, evaporation, equipment hold-up, wash losses and packaging rejects. Saleable yield remains OPEN.

## Source register

All chapters are from Tetra Pak’s [2025 edition](https://www.tetrapak.com/insights/handbooks/tetra-pak-dairy-processing-handbook) of the *Dairy Processing Handbook*, published by Tetra Pak. Each is publicly readable and treated as copyrighted. Only individual facts are used, with original descriptions and calculations.

1. [Fermented milk products](https://dairyprocessinghandbook.tetrapak.com/chapter/fermented-milk-products)
2. [The chemistry of milk](https://dairyprocessinghandbook.tetrapak.com/chapter/chemistry-milk)
3. [Pasteurized and ESL dairy products](https://dairyprocessinghandbook.tetrapak.com/chapter/pasteurized-and-esl-dairy-products)
4. [Cleaning of dairy equipment](https://dairyprocessinghandbook.tetrapak.com/chapter/cleaning-dairy-equipment)
