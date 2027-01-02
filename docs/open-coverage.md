# Open coverage: ranking of products for climate screening

> **Status: ranking and plan, 2026-12-13.** First scope item of #1811 (tracker #1810): a ranking of
> 951 candidate products from open data, a gap analysis against what the library covers, and a
> proposed plan of batches. Batch 1 is written (section 8); how a batch is written is section 7. The figures are orders of
> magnitude entered from the cited statistics (section 5) and still unverified: all figures are re-read from their source at the start of each batch, and the ranking is good to a factor of 2 to 3.

The open background profile ([background.md](background.md), [ADR 0052](adr/0052-open-background-profile-as-a-build-variant.md))
closes every supply chain of the Atlas processes without a licence, but only for what those processes
consume. A study of a product outside those chains still needs a licensed database. #1811 grows the open
database to the products that carry most of the climate result of typical studies. This page records which
products those are, which are already covered, and in which order the rest are written. The data are in
[`lci/open/coverage/candidates.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/coverage/candidates.yaml), one line per candidate.

## 1. Method

1. **Candidate list.** Products of the categories of #1811: fuels, electricity, steam and heat, transport
   services, basic and bulk chemicals, fertilisers, metals, cement, concrete and lime, steel, plastics and
   polymers, glass, paper and pulp, common crops and food commodities, waste treatment, water, industrial gases
   and building materials. Slugs of the chemicals registry (`chemicals/chemicals.yaml`) are reused where the
   product has an entry; other ids are new and descriptive. The list was written by us from the categories and
   from the open statistics of section 5. **No licensed database's product list was used or consulted**, and no
   comparison with one was made (the comparison belongs to a licence holder, #1814, and stays private).
2. **Volume and intensity.** For each candidate a world production volume with year and source, and a typical
   cradle-to-gate GWP100 (kg CO2e per product unit) with source. Both are single numbers, rounded to one or two
   figures. Where no single open source is recorded the value is marked `ASSUMED` (source key `est-assumed`;
   for chemicals the intensity key `tier0-assumed`: stoichiometry plus a route energy estimate, as in
   `lci/open/chemicals-tier0.yaml`).
3. **Atlas consumption.** The number of Atlas processes that list the product among their `chemistry.inputs`
   (by registry slug, from `processes/*/process.yaml`).
4. **Coverage status**, from the library's own files at the date of this page:
   - `atlas-product`: an Atlas process lists it among its main products or co-products (`chemistry.outputs`),
     directly or as a grade of the same registry substance. `covered_by` means "can supply the product": a
     grade that the registry names as not a product grade of the substance (a cut that goes back to another
     plant or to blending, such as p-xylene-1's `toluene/rich-cut`, #1875) does not make its process a
     producer of the substance, and a row's optional `note` says why such a process is left out;
   - `open-activity`: an activity of `lci/open/*.yaml` is its open target (a `technosphere:` entry of
     `lci/mappings.yaml` with an `open:` activity, an activity id equal to the slug, or a named alias);
   - `uncovered`: neither.
5. **Rank** by the score below.

### Ranking metric

relevance = world volume x GWP100 intensity (Mt CO2e per year); score = |relevance| x (1 + min(n, 25) / 5),
where n is the number of Atlas processes that consume the product. The boost is at most a factor of six, so that
a product the Atlas needs rises above one of equal relevance that it does not, without letting consumption alone
decide. Fuels count their supply chain only (the combustion is the emission of the process that burns them).
The relevance of rows that overlap (a technology row inside its product row, the three voltage levels of one grid,
crude steel and its two routes) is not additive.

## 2. Result

<!-- coverage:counts:start -->
951 candidates: **187 are Atlas products**, **576 have an open activity**,
**188 are not covered** (all open activities are at `screening`, #1791). Of the open activities, 18 are
input-output estimates of low resolution, not process data (ADR 0062). By category:

| category | candidates | Atlas product | open activity | uncovered |
|---|---:|---:|---:|---:|
| building-materials | 53 | 0 | 34 | 19 |
| cement-lime | 27 | 2 | 24 | 1 |
| chemicals-inorganic | 108 | 35 | 68 | 5 |
| chemicals-organic | 189 | 94 | 91 | 4 |
| crops-food | 102 | 0 | 12 | 90 |
| electricity | 23 | 1 | 17 | 5 |
| fertilisers | 23 | 2 | 16 | 5 |
| fibres-textiles | 13 | 0 | 7 | 6 |
| fuels | 41 | 15 | 19 | 7 |
| glass | 18 | 0 | 13 | 5 |
| industrial-gases | 23 | 10 | 9 | 4 |
| metals | 91 | 1 | 89 | 1 |
| paper-pulp | 24 | 2 | 16 | 6 |
| plastics | 64 | 12 | 47 | 5 |
| steam-heat | 23 | 6 | 14 | 3 |
| steel | 26 | 4 | 22 | 0 |
| transport | 35 | 0 | 35 | 0 |
| waste-treatment | 48 | 0 | 35 | 13 |
| water | 20 | 3 | 8 | 9 |
<!-- coverage:counts:end -->

The two covered columns are not the same quality: an Atlas product is a gate-to-gate process dataset of a
concept-level plant whose background is the open profile; an open activity is a Tier-0 or single-source
screening estimate. The coverage report with data quality per product (the last scope item of #1811) follows
the batches.

### The 30 highest ranked uncovered products

<!-- coverage:top30:start -->
| rank | id | category | volume | kg CO2e per unit | relevance, Mt CO2e/a | batch |
|---:|---|---|---:|---:|---:|---:|
| 7 | `cattle-beef` | crops-food | 70 Mt/a | 60 | 4,200 | 8 |
| 20 | `milk-cow` | crops-food | 930 Mt/a | 2.4 | 2,230 | 8 |
| 22 | `rice-milled` | crops-food | 530 Mt/a | 3.5 | 1,860 | 8 |
| 37 | `animal-feed-compound` | crops-food | 1300 Mt/a | 0.8 | 1,040 | 8 |
| 41 | `vegetable-oil-blend` | crops-food | 220 Mt/a | 3.8 | 836 | 8 |
| 42 | `pork` | crops-food | 115 Mt/a | 7.2 | 828 | 8 |
| 47 | `flour-wheat` | crops-food | 700 Mt/a | 1.1 | 770 | 8 |
| 59 | `poultry-chicken-meat` | crops-food | 100 Mt/a | 6.1 | 610 | 8 |
| 64 | `electricity-transmission-loss-service` | electricity | 28000 TWh/a | 0.02 | 560 | 1 |
| 67 | `fish-farmed-aquaculture` | crops-food | 100 Mt/a | 5 | 500 | 8 |
| 69 | `cheese` | crops-food | 22 Mt/a | 21 | 462 | 8 |
| 72 | `eggs` | crops-food | 93 Mt/a | 4.7 | 437 | 8 |
| 78 | `sheep-goat-meat` | crops-food | 16 Mt/a | 25 | 400 | 8 |
| 84 | `cattle-beef-dairy-herd` | crops-food | 15 Mt/a | 25 | 375 | 8 |
| 95 | `steel-structural-fabricated` | building-materials | 150 Mt/a | 2 | 300 | 6 |
| 96 | `waste-manure-storage` | waste-treatment | 3000 Mt/a | 0.1 | 300 | 2 |
| 101 | `fish-wild-capture` | crops-food | 92 Mt/a | 3 | 276 | 8 |
| 103 | `tomatoes` | crops-food | 190 Mt/a | 1.4 | 266 | 8 |
| 104 | `cassava` | crops-food | 330 Mt/a | 0.8 | 264 | 8 |
| 105 | `palm-oil` | crops-food | 78 Mt/a | 3.3 | 257 | 8 |
| 108 | `yoghurt-fresh-dairy` | crops-food | 100 Mt/a | 2.5 | 250 | 8 |
| 110 | `shale-oil-tight-oil` | fuels | 400 Mt/a | 0.6 | 240 | 1 |
| 115 | `sugar-raw-cane` | crops-food | 120 Mt/a | 2 | 240 | 8 |
| 116 | `waste-municipal-open-dump-burning` | waste-treatment | 400 Mt/a | 0.6 | 240 | 2 |
| 117 | `palm-fruit` | crops-food | 770 Mt/a | 0.3 | 231 | 8 |
| 123 | `synthetic-crude-oil-sands` | fuels | 200 Mt/a | 1 | 200 | 1 |
| 127 | `processed-meat-sausage` | crops-food | 25 Mt/a | 8 | 200 | 8 |
| 135 | `coffee-green` | crops-food | 11 Mt/a | 17 | 187 | 8 |
| 152 | `beer` | crops-food | 190 Mt/a | 0.8 | 152 | 8 |
| 157 | `soybean-meal` | crops-food | 250 Mt/a | 0.6 | 150 | 8 |
<!-- coverage:top30:end -->

The tables above are generated from `lci/open/coverage/candidates.yaml` by `scripts/open_coverage_report.py`
(a batch updates the ranking and runs it; CI checks that they are current). The batches written so far are in
section 8. Chemicals other than
the very large ones rank low by climate relevance; they rank high by the Atlas's own need (and these are
largely covered already).

## 3. Data quality of the ranking

- **Orders of magnitude.** Volumes and intensities were entered rounded from the cited statistics and from
  published ranges; none was downloaded and re-read in this pass. The ranking is sound to roughly a factor of
  two to three in relevance, not more; positions within a few ranks of each other are not distinguishable. Each
  value is re-read from its source at the start of its batch, and a value that moved the product by more than a
  tier is corrected here.
- **Basis flags.** 841 of 951 rows have at least one `ASSUMED` figure (volume or intensity, no single source). The other
  figures are `unverified`: rounded figures of the named source entered from memory, not re-read. No figure is marked
  `stated` yet (`stated` is reserved for a figure re-read from its source; an attempt to read the EIA database in this pass
  failed because its pages are dynamic). All figures are re-read at the start of each batch.
- **System boundaries differ by source.** Cradle-to-gate for metals (Nuss and Eckelman 2014), food at the farm
  gate (Poore and Nemecek 2018, without land-use change), plastics at the factory gate (Plastics Europe, ranking only), electricity
  by life cycle (IPCC AR5), cement by net CO2 per tonne (GCCA). The batch step re-states each on the boundary of the
  open profile (cut-off, no co-product credits).
- **Years.** Mostly 2022 to 2024; the year of each figure is in its row.
- **Coverage by name.** A product counts as covered only when the slug or a named alias matches. Grades and
  variants (HDPE, LDPE and LLDPE against the Atlas `polyethylene`) are recorded as covered by the main entry; their
  per-grade difference is a quality note of the batch, not a gap here.
- **Rows that are not products.** A few rows are services or use-phase carriers: refrigerants and SF6 (their
  intensity is the GWP of the substance when released, `ipcc-ar6`), passenger transport, carbon storage (a negative
  intensity). They are kept because studies need them.

## 4. Proposed batches

The 676 uncovered products are grouped into nine batches of 45 to 98 products, each sharing routes and sources, ordered
by the relevance they carry. Each batch follows #1811: a review pass, benchmarks where an open reference exists, new
datasets as `screening` with year, geography and sources, and an updated status in the data file. Per-country variants only where the
grid or fuel mix dominates (#1750, #1752). The review capacity, not the writing, is the bottleneck (#1827).

| batch | scope | products | relevance sum, Mt CO2e/a | main sources | Tier 0 |
|---:|---|---:|---:|---|---|
| 1 | Energy carriers, utilities and water | 72 | 33,788 | IPCC AR5 Annex III, Ember, IEA, IPCC 2006 | little |
| 2 | Transport services and waste treatment | 74 | 9,410 | IPCC 2006 Vol. 5, UNEP, ITF, IMO | partly |
| 3 | Organic chemicals | 84 | 577 | stoichiometry, handbooks | mostly |
| 4 | Inorganic chemicals, industrial gases and fertilisers | 87 | 1,688 | stoichiometry, BREF LVIC, USGS, IPCC AR6 | mostly |
| 5 | Metals, ferroalloys and steel products | 83 | 9,944 | Nuss and Eckelman, worldsteel, IAI, BREF IS and NFM | steel products, ferroalloys |
| 6 | Cement, concrete, lime, glass, ceramics and other building materials | 82 | 11,150 | BREF CLM, Glass, Ceramics, GCCA, IPCC 2006 | mix designs, stoichiometry |
| 7 | Plastics, polymers and rubbers | 51 | 877 | own monomer plants plus polymerisation energy, JRC recycling reports; eco-profiles as benchmarks only | polymers from monomers |
| 8 | Crops, livestock, food and feed | 98 | 24,127 | Poore and Nemecek (OWID), FAOSTAT, IPCC 2019 | processed foods only |
| 9 | Wood, paper, pulp, fibres and textiles | 45 | 2,559 | BREF Pulp and Paper, FAO forestry | converted products |

By climate relevance the order is 1, 8, 6, 5, 2, 9, 4, 7, 3. The order proposed for writing is 1, 5, 6, 2, 4, 3, 7, 8, 9: batch 1
supplies the energy entries that every Tier-0 estimate of the other batches calls (grid, steam, fuels), batches 5 and 6 are the
most material for a typical chemicals or materials study, and batch 8 waits for the geography decisions of agriculture
(#1815) and land use (#1816).

### Batch 1: Energy carriers, utilities and water (72 products)

Sum of the relevance column of the batch: 33,788 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `electricity-coal`, `electricity-grid-world-lv`, `electricity-gas`, `steam-medium-pressure`, `heat-natural-gas-boiler`, `heat-natural-gas-direct-kiln`, `heat-coal-kiln`, `steam-high-pressure`.

- **Routes and sources.** Tier 0 for little; mostly literature. Electricity by technology: IPCC AR5 WGIII Annex III life-cycle medians (already used for onshore wind) and Ember generation shares; fuel supply chains: IPCC 2006 emission factors plus the upstream shares of the IEA Global Methane Tracker and the EIA International Energy Data; heat and steam: boiler efficiency and fuel factors, following ADR 0058 (steam and heat follow the site) and #1750; water: pumping and treatment energy from the electricity entries (Tier 0, grid-dependent).
- **Tier 0 or literature.** Tier 0: heat by fuel and boiler, steam by pressure, compressed air, cooling and chilled water, demineralised and boiler-feed water (energy times the grid or fuel entry). Literature: the electricity technologies, fuel upstream, desalination. Each country-dependent entry follows #1750 and #1752 (per-country variants only where the grid or fuel mix dominates).

### Batch 2: Transport services and waste treatment (74 products)

Sum of the relevance column of the batch: 9,410 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `passenger-car-average`, `waste-gas-venting-methane`, `freight-lorry-over-32t`, `waste-municipal-landfill-no-recovery`, `waste-municipal-landfill`, `freight-lorry-16-32t`, `passenger-air-long-haul`, `waste-food-landfill`.

- **Routes and sources.** Literature plus Tier 0. Transport: fuel use per tonne-kilometre by mode from the IMO GHG study and ITF figures, with the diesel and fuel-oil entries of batch 1; waste: IPCC 2006 Vol. 5 (landfill methane by first-order decay, incineration by carbon content as in the existing `incineration-cNN` entries) and the UNEP Global Waste Management Outlook shares.
- **Tier 0 or literature.** Tier 0: incineration, thermal oxidation, flaring and venting (carbon content and combustion stoichiometry), transport by mode (fuel per tkm times the diesel entry). Literature: landfill with and without gas capture, composting, anaerobic digestion, recycling credits (cut-off: none taken, the collection and sorting burden only).

### Batch 3: Organic chemicals (84 products)

Sum of the relevance column of the batch: 577 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `starch-maize`, `tire-rubber-compound`, `fatty-acid-methyl-ester`, `polyether-polyol`, `carbon-black`, `diphenylmethane-diamine`, `propane-dehydrogenation-propylene`, `natural-rubber`.

- **Routes and sources.** Mostly Tier 0 on top of existing Atlas products: most feeds are Atlas products already (ethylene, propylene, benzene, ethylene oxide, ethanol, ...). Stoichiometry of the main route (PubChem and handbook reactions), a route energy estimate marked ASSUMED, co-products by mass allocation as in `chemicals-tier0.yaml`.
- **Tier 0 or literature.** Tier 0 for the majority (derivatives of Atlas intermediates: esters, amines, glycol ethers, surfactant precursors, resins). Literature for fermentation products (amino acids, citric acid, vitamins) and for rubbers and carbon black, where the energy is not a simple route energy; Plastics Europe eco-profiles are not a source of values (see section 5).

### Batch 4: Inorganic chemicals, industrial gases and fertilisers (87 products)

Sum of the relevance column of the batch: 1,688 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `refrigerant-r134a`, `refrigerant-r410a`, `sulfur-hexafluoride`, `manure-cattle-slurry-as-fertiliser`, `refrigerant-r32`, `urea-ammonium-nitrate-solution`, `monoammonium-phosphate`, `magnesium-oxide`.

- **Routes and sources.** Tier 0 for the sulfur, chlorine, nitrogen, phosphorus and carbonate chemistry on top of Atlas products (sulfuric acid, ammonia, nitric acid, phosphoric acid, sodium carbonate); literature for mined and brine products (potash, borates, bromine, helium, rare earth oxides) and for fertiliser application emissions; F-gas refrigerants and SF6 as use-phase GWP carriers (IPCC AR6 table), not production burden.
- **Tier 0 or literature.** Tier 0 for compound fertilisers (NPK, DAP, MAP, TSP, UAN from ammonia, urea, phosphoric acid and potash entries), peroxides, silicates, aluminium and iron salts, industrial-gas cryogenics (electricity per kg of the ASU). Literature for the mined minerals (USGS, BREF LVIC-S) and for the HFC and SF6 manufacturing emissions.

### Batch 5: Metals, ferroalloys and steel products (83 products)

Sum of the relevance column of the batch: 9,944 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `pig-iron`, `steel-hot-rolled-coil`, `steel-cold-rolled-coil`, `aluminium-semis-rolled`, `steel-rebar`, `aluminium-extrusion`, `crude-steel-eaf`, `steel-low-alloy`.

- **Routes and sources.** Literature first: Nuss and Eckelman (2014) for metals (already used for several metal activities), worldsteel and IAI for steel and aluminium, EU BREFs (Iron and Steel, Non-Ferrous Metals) for energy and process emissions; Tier 0 for the rolling and finishing steps on top of crude steel and aluminium ingot (energy per tonne from the BREF, loss factor).
- **Tier 0 or literature.** Tier 0 for steel products (hot and cold rolling, galvanising, tubes, wire: crude steel entry plus rolling energy and scale loss, as for `steel-sections`), aluminium semis and extrusions, ferroalloys by carbothermic stoichiometry. Literature for primary mining and smelting of the long tail (gallium, germanium, indium, rare earths, tantalum), where only a single published figure exists and the interval is wide; mark as such.

### Batch 6: Cement, concrete, lime, glass, ceramics and other building materials (82 products)

Sum of the relevance column of the batch: 11,150 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `concrete-ready-mix`, `cement-portland`, `cement-blended-cem-ii`, `ceramic-tile`, `brick-clay-fired`, `concrete-precast-element`, `steel-structural-fabricated`, `mortar-cement`.

- **Routes and sources.** Literature and Tier 0: process CO2 of calcination from stoichiometry (IPCC 2006 Vol. 3, CaCO3 to CaO 0.785 t CO2 per t) and kiln fuel from the BREF Cement, Lime and Magnesium Oxide and the GCCA figures; mix designs for concrete, mortar and blocks from the `concrete` entry (cement clinker, limestone, water); glass batch and furnace energy from the BREF Glass Manufacturing; ceramics from the BREF Ceramics.
- **Tier 0 or literature.** Tier 0: cement by clinker factor and supplementary materials, concrete and mortar mix designs, plasterboard (gypsum calcination), bricks and tiles (clay, firing energy from the BREF), glass by batch stoichiometry (soda ash and limestone CO2) plus furnace fuel. Literature: insulation materials, paints and adhesives (composition-based Tier 0 from Atlas monomers where known).

### Batch 7: Plastics, polymers and rubbers (51 products)

Sum of the relevance column of the batch: 877 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `plastic-injection-moulded-part`, `polyethylene-terephthalate-fibre`, `polyethylene-film`, `plastic-extruded-profile`, `abs-resin`, `plastic-bag-lldpe`, `polystyrene-expandable`, `polyurethane-flexible-foam`.

- **Routes and sources.** Tier 0 on top of Atlas monomers and intermediates (polymers are largely `monomer plus polymerisation energy`, as `chemicals-tier0.yaml` does for others); Polymers are built from our own monomer plants plus polymerisation energy; Plastics Europe eco-profiles (no open licence) serve at most as benchmarks to flag outliers, never as values; recycled-pellet entries need the collection, sorting and washing energy (JRC reports already cited in `coverage.yaml`).
- **Tier 0 or literature.** Tier 0: addition and condensation polymers from their monomers, converted products (film, bottle, moulded part) as polymer plus conversion electricity (single published figures per kg), thermosets from resin plus hardener. Literature: engineering plastics, fluoropolymers and specialties where the route is complex; mechanical and chemical recycling.

### Batch 8: Crops, livestock, food and feed (98 products)

Sum of the relevance column of the batch: 24,127 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `cattle-beef`, `milk-cow`, `rice-paddy`, `rice-milled`, `wheat`, `animal-feed-compound`, `vegetable-oil-blend`, `pork`.

- **Routes and sources.** Literature only (agriculture is its own tracker, #1815): Poore and Nemecek (2018) as published by Our World in Data for greenhouse gas emissions per kg of food at farm gate, FAOSTAT for volumes, IPCC 2019 Refinement Vol. 4 for N2O from fertiliser and manure (formula). Land-use change is not counted (#1816, #1804). Not Tier 0.
- **Tier 0 or literature.** Tier 0 only for processed foods that are a stoichiometric or mass-balance step on a crop already covered (flour from wheat with an extraction rate, refined oil from crude oil, ethanol from sugar or maize, milk powder). Everything else from the cited single figures at screening level; per-country variants only for the five or six crops that dominate (rice, wheat, maize, soybean, palm oil, beef) and only after #1815 sets the geography.

### Batch 9: Wood, paper, pulp, fibres and textiles (45 products)

Sum of the relevance column of the batch: 2,559 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `polyester-fibre`, `cotton-fabric`, `polyester-fabric`, `corrugated-board-box`, `paperboard-containerboard`, `paper-printing-writing`, `cotton-lint`, `pulp-recycled-recovered-paper`.

- **Routes and sources.** Literature: BREF Production of Pulp, Paper and Board, FAO forestry volumes, and published carbon footprints of pulp and paper (CEPI and NCASI figures stated as single numbers); textile fibres from published fibre-level footprints (cotton, polyester from the PET entry, viscose).
- **Tier 0 or literature.** Tier 0: converted products on top of pulp and board (corrugated board, boxes), polyester and nylon fibre from the Atlas PET, PA6 and PA66 products plus spinning energy. Literature: pulp mills (kraft recovery boiler, bio-energy self-supply, outside the cut-off boundary choices), cotton and wool (agriculture, #1815).

Batches 3 and 4 largely reuse existing Atlas products as feeds, so one reviewer who knows the Tier-0 pattern
can check them quickly. Batch 8 is the one most exposed to the open decisions on land-use change (#1804, #1816). The ids of each batch are the
rows of the data file with `batch: N`.

## 5. Sources

Single figures with source and year, our own compilation (CLAUDE.md, [section 7 of the background page](background.md)).
No table is copied. Counts are the rows citing the key for volume and for intensity.

| key | source | volume | intensity |
|---|---|---:|---:|
| `eia-intl-2023` | U.S. Energy Information Administration, International Energy Data (world production of crude oil, natural gas, coal, refined products, 2023), US government work, public domain. | 14 | 0 |
| `usgs-mcs-2025` | U.S. Geological Survey (2025), Mineral Commodity Summaries 2025, world production tables by commodity (US government work, public domain). | 126 | 0 |
| `faostat-2022` | FAO, FAOSTAT crops and livestock products, world production 2022 (single national and world figures used as facts). | 104 | 0 |
| `faostat-forestry-2022` | FAO, FAOSTAT forestry production and trade, world production of roundwood, sawnwood, panels, pulp, paper and paperboard 2022. | 32 | 0 |
| `fao-fishstat-2022` | FAO (2024), The State of World Fisheries and Aquaculture 2024, world capture and aquaculture production 2022. | 2 | 0 |
| `fao-aquastat-2022` | FAO, AQUASTAT, global water withdrawal by sector. | 14 | 0 |
| `ida-2023` | International Desalination Association, desalination yearbook (global installed capacity, order of magnitude). | 2 | 0 |
| `iea-bio-2024` | IEA (2024), Renewables 2024, IEA, Paris, | 4 | 0 |
| `iea-ghr-2024` | IEA (2024), Global Hydrogen Review 2024, IEA, Paris, | 2 | 1 |
| `iea-weo-2023` | IEA (2023), World Energy Outlook 2023, IEA, Paris, | 23 | 0 |
| `iea-methane-2024` | IEA (2024), Global Methane Tracker 2024, IEA, Paris, | 1 | 0 |
| `iea-petchem-2018` | IEA (2018), The Future of Petrochemicals, IEA, Paris, | 4 | 0 |
| `iea-ammonia-2021` | IEA (2021), Ammonia Technology Roadmap, IEA, Paris, | 0 | 1 |
| `ember-2024` | Ember (2024), Global Electricity Review 2024, generation by source 2023 and emission intensity (CC BY 4.0; already used in lci/open/electricity.yaml). | 16 | 10 |
| `wna-2024` | World Nuclear Association, World Nuclear Performance Report and uranium production figures (single figures as facts). | 1 | 0 |
| `ifa-2023` | International Fertilizer Association, public production and consumption statistics (single figures as facts); FAOSTAT inputs as a cross-check. | 19 | 0 |
| `worldsteel-2024` | worldsteel (2024), World Steel in Figures 2024 and the sustainability indicators (CO2 intensity of crude steel about 1.9 t CO2 per t, 2022; single figures as facts). | 27 | 23 |
| `iai-2023` | International Aluminium Institute, primary aluminium production and greenhouse gas statistics (single figures as facts). | 1 | 2 |
| `gcca-2023` | Global Cement and Concrete Association (2023), GCCA Getting the Numbers Right data and Industry Net Zero Roadmap, net CO2 per tonne of cement about 0.6 t. | 0 | 25 |
| `plasticseurope-2023` | Plastics Europe (2023), Plastics - the fast Facts 2023, world plastics production about 400 Mt in 2022. | 60 | 0 |
| `plasticseurope-eco` | Plastics Europe, Eco-profiles of polymers (rounded cradle-to-gate GWP per kg). These are GaBi-computed results without an open licence: used ONLY to order the candidates, as rounded orders of magnitude (maintainer decision 2026-12-13); a batch-7 dataset builds the polymer from our own monomer plants plus polymerisation energy and uses the eco-profile at most as a benchmark to flag outliers. | 0 | 57 |
| `spasojevic-2018` | Spasojevic M. et al. (2018), J. Electrochem. Soc. 165, E8-E19, doi:10.1149/2.0291802jes (world sodium chlorate production 3.6 Mt, 2015). | 1 | 0 |
| `unctad-rmt-2023` | UNCTAD (2023), Review of Maritime Transport 2023, seaborne trade and tonne-miles. | 6 | 0 |
| `itf-outlook-2023` | International Transport Forum (2023), ITF Transport Outlook 2023, freight and passenger activity (order of magnitude). | 29 | 0 |
| `unep-gwmo-2024` | UNEP (2024), Global Waste Management Outlook 2024, municipal solid waste generation about 2.1 Gt (2023) and its treatment shares. | 23 | 0 |
| `unep-fwi-2024` | UNEP (2024), Food Waste Index Report 2024, food waste about 1.05 Gt (2022). | 1 | 0 |
| `un-gewm-2024` | UNITAR and ITU (2024), The Global E-waste Monitor 2024, 62 Mt of e-waste generated in 2022. | 1 | 0 |
| `gccsi-2024` | Global CCS Institute (2024), Global Status of CCS 2024, operating capture and storage capacity. | 1 | 0 |
| `world-bank-ggfr-2024` | World Bank, Global Gas Flaring Volumes, World Bank Data Catalog, | 1 | 0 |
| `ipcc-2006` | IPCC (2006), Guidelines for National Greenhouse Gas Inventories, Vol. 2 Energy (default emission factors of fuels) and Vol. 3 Industrial Processes. | 0 | 12 |
| `ipcc-2006-v5` | IPCC (2006), Guidelines for National Greenhouse Gas Inventories, Vol. 5 Waste (landfill, incineration, composting, wastewater). | 0 | 46 |
| `ipcc-ar5-annex3` | Schlomer S. et al. (2014), Annex III Technology-specific cost and performance parameters, in IPCC AR5 WGIII, life cycle emissions of electricity generation (medians; already used in lci/open/electricity-renewable.yaml). | 0 | 17 |
| `ipcc-ar6` | Forster P. et al. (2021), IPCC AR6 WGI Chapter 7 Supplementary Material, Table 7.SM.7, GWP100 of greenhouse gases. | 0 | 6 |
| `ne2014` | Nuss P., Eckelman M.J. (2014), Life cycle assessment of metals: a scientific synthesis, PLOS ONE 9(7): e101298, doi:10.1371/journal.pone.0101298 (CC BY 4.0; global cradle-to-gate GWP of metals, Supporting Information Table S38). Figures here are rounded orders of magnitude. | 0 | 70 |
| `poore-nemecek-2018` | Poore J., Nemecek T. (2018), Reducing food's environmental impacts through producers and consumers, Science 360:987-992, doi:10.1126/science.aaq0216, with the figures as published by Our World in Data (CC BY 4.0), greenhouse gas emissions per kg of food product at the farm gate or retail. Rounded; land-use change included in the source, not here. | 0 | 98 |
| `tier0-assumed` | ASSUMED: the library's Tier-0 method (stoichiometry plus an energy and feedstock estimate of the main route, as in lci/open/chemicals-tier0.yaml), order of magnitude only; no external value copied. | 0 | 291 |
| `est-assumed` | ASSUMED: order of magnitude from published industry and encyclopaedic figures (association pages, review articles, handbooks), no single source recorded yet; re-sourced when the product's batch is written. | 436 | 292 |

Full citations with links are in the `sources:` block of the data file.

### Licence notes and open decisions

- **Licences decided (maintainer, 2026-12-13).**
  - IEA: a figure is kept only where the specific report carries CC BY 4.0 on its page (Global Hydrogen Review 2024,
    Ammonia Technology Roadmap, The Future of Petrochemicals, World Energy Outlook 2023 report body, Renewables 2024, Global
    Methane Tracker 2024; checked 2026-12-13, the source entries say "License: CC BY 4.0" in IEA's citation format). Nothing is
    taken from IEA datasets, data annexes (WEO Annex A is CC BY NC SA 4.0) or the Oil Market Report: the IEA's other terms
    limit the data points that may be redistributed. Refinery output, oil, gas and coal production come from the public-domain
    US EIA International Energy Data (`eia-intl-2023`). The Energy Institute Statistical Review is not used.
  - World Bank gas flaring: one single fact (about 167 billion m3 flared, 2025) cited to the World Bank Data Catalog dataset
    (CC BY 4.0), not to the 2024 tracker report (CC BY-NC 3.0 IGO).
  - FAOSTAT, UNEP, ITF, UNCTAD, USGS, worldsteel, IAI, GCCA, IFA: only single numbers as facts with the citation, never a
    table; their terms were not re-read, and each figure is re-read from its source in its batch.
- **Food intensities** come from Poore and Nemecek (2018) as published by Our World in Data (CC BY 4.0); the
  underlying study's supplementary data are not used.
- **Plastics Europe eco-profiles** (`plasticseurope-eco`, 58 rows): GaBi-computed results without an open licence. Used only
  to order the candidates, as rounded orders of magnitude; no dataset takes a value from them. Batch 7 builds each polymer
  from our own monomer plants plus polymerisation energy; an eco-profile serves at most as a benchmark to flag an outlier.
  The Fast Facts volumes (`plasticseurope-2023`) are unchanged.
- **IPCC AR5 and AR6** tables: single values, already used by `lci/open/electricity-renewable.yaml`.
- The ranking was not checked against any licensed product list, and the `tier0-assumed` and `est-assumed` figures
  are not calibrated to any licensed result (rule of #1755).

## 6. Using and updating the data file

`lci/open/coverage/candidates.yaml` is a documentation data file: no schema or build reads it (only
`tests/test_open_coverage_report.py` does, to check the generated tables and the `covered_by` rule of #1875), and it sits in a
subfolder so that the `lci/open/*.yaml` glob of the build is not affected. When a batch lands, change the `status` and
`covered_by` of its products and re-read their volume and intensity from the source; counts in section 2 follow from the
file. The ranking is repeated when a large batch lands or a tracker child (#1815 to #1825) adds products.

## 7. Writing a batch

The pattern settled by batch 1 ([ADR 0063](adr/0063-every-open-activity-is-published-in-the-open-variant.md)); later
batches follow it. One worktree and branch per batch from `origin/main`, one PR "Open screening batch N: <scope> (#1811)".

1. **Re-read and decide per product.** For each row of `candidates.yaml` with `batch: N`: is it already an Atlas
   product (a `processes/*` main or co-product: utilities count, e.g. `utility-instrument-air`) or an existing open
   activity (`lci/open/*.yaml`, a proxy of `lci/mappings.yaml`)? Then it is covered: record it, write nothing new.
   Else find one open source per group (licence rules of section 5 and the brief: CC BY papers, IPCC single factors,
   DESNZ (OGL v3.0), US EIA/EPA/USGS (public domain), Ember (CC BY 4.0); never licensed databases, NETL, UNFCCC CRF,
   World Bank losses, Energy Institute, IEA datasets). Re-read every figure from its source; a figure that cannot be
   re-read is `ASSUMED` with the reason. A product without a defensible source is skipped, with the reason.
2. **Files.** Put activities into a topic file of `lci/open/` (schema `cheme-as-code/lci-open-background/v1`):
   extend a file whose header covers the topic, else add one (`heat.yaml`, `fuels-supply.yaml`, `water.yaml`). A
   family computed by one formula over many locations is generated by a script from a committed factors file
   (`scripts/open_electricity.py` with `lci/open/sources/electricity-factors.yaml`; regenerate, never hand-edit;
   `--check` runs in the tests). Third-party attributions go into `lci/open/NOTICE.md`.
3. **Fields of an activity.** `id` (the product, `-supply` for a fuel's supply chain, as `diesel-supply`), our own
   `name` and `reference_product` (never a licensed database's name), `unit`, `location` (`GLO` unless per country),
   `inputs` (`use: <technosphere entry>` with `amount` and a `source` that shows the arithmetic), `emissions`
   (biosphere3 UUIDs: fossil CO2 `349b29d1-...`, fossil CH4 `0795345f-...`, N2O `20185046-...`; a CO2e figure of a
   source is carried as fossil CO2 and says so), a `source` saying what the activity models and leaves out, and the
   data-quality mark of #1791 in its minimum form: `data_quality.status: screening`, `reference_year`, `geography`
   in words, `sources` (citation, `licence` from the schema's allow-list, `terms`, `url`), `notes`. Estimates say
   `ASSUMED` in the row's `source`. Climate first: the dominant CO2, CH4 and N2O and the main inputs.
4. **Linking.** An input is always a technosphere entry: grid `electricity` (medium voltage), `electricity-high-voltage`,
   `electricity-low-voltage`, `natural-gas-m3`, `heat-from-steam`, `hard-coal`, `fuel-oil`, `diesel`, `hydrogen`,
   `water`, ... Those that follow the site (grid, gas, steam) are relinked at install to the study's country (ADR
   0059). Never copy another activity's numbers: take it as an input (`bitumen-supply` takes 1 kg of `fuel-oil`). A
   new product that a later batch will consume gets a technosphere entry with `open: {activity: <id>}`; a product
   with per-country versions needs an entry with `location: site`, `open: {activity, fallback: GLO}` (ADR 0063
   decision 3). Per-country versions only where the grid or fuel mix dominates (#1750, #1752); everything else is
   one `GLO` activity that reaches the country through its site inputs.
5. **Verify** (core pin from `.github/workflows/validate.yml`): the default and the `--background open` build with
   `--strict` (no mapping gaps beyond the known ones of the default build's `gaps.json`, 7 in 5 preliminary processes
   on 2026-12-17; the open build reports 0 exchanges without an open target and the
   new count of open activities: every activity of `lci/open` is exported, ADR 0063); a climate result per new
   activity (IPCC AR6 GWP100) from the open build installed for one or two sites, compared with an open benchmark
   where one exists, outliers above a factor 2 listed in the PR; hand-checked cases in
   `tests/test_open_background_climate.py` (one test per batch, `test_batch_1811_N_...`); the full suite and
   `mkdocs build --strict`.
6. **Update the ranking.** In `lci/open/coverage/candidates.yaml` set, per covered product, `status`
   (`open-activity` or `atlas-product`), `covered_by` (a list: `["lci/open: <id>"]` or `["processes/<id>", ...]`) and
   `batch: null`, keeping the row on one line;
   correct a re-read volume or intensity that moves the product by more than a tier; leave skipped products
   `uncovered` with their batch. Then run `scripts/open_coverage_report.py` (it rewrites section 2's counts and
   top 30; `tests/test_open_coverage_report.py` checks them; after a merge conflict in those tables take either side
   and run it again) and add the batch to section 8 below: products
   covered (new, Atlas, existing), skipped with reasons, results and outliers.

## 8. Batches written

### Freight services (#1822, 2026-12-31)

Eight new electric screening scenarios cover the seven remaining ranked freight services
and dense CO₂ pumping outside the ranking. No modes skipped. No existing product links
changed. The road scenarios assume depot charging and equal outbound and return distances.
The two specialist trailers carry hydrogen, so their small payloads make them poor proxies
for denser cargo. Construction and maintenance remain open under #1824.

German grid results use IPCC AR6 GWP100 per net tonne-kilometre. Energy comparisons are
checks on the assumed operating conditions. Grid emissions depend on the installation site.

| Service | kWh/tkm | kg CO₂e/tkm (DE) | Comparison |
|---|---:|---:|---|
| Natural gas | 0.145 | 0.0545 | 0.522 MJ/tkm, near the RIVM lower bound of 0.56 |
| Crude oil | 0.0261 | 0.00983 | 0.094 MJ/tkm against RIVM 0.10 |
| Refined products | 0.0347 | 0.0131 | 0.125 MJ/tkm within the RIVM range |
| Dense CO₂ | 0.0231 | 0.00871 | 2.31 kWh/t over 100 km at VITO's low pressure drop |
| Chemical tank wagon | 0.0503 | 0.0182 | 29% above the EU-Rail electric average with empty return |
| Liquid hydrogen tanker | 0.815 | 0.306 | 3 t payload |
| Hydrogen tube trailer | 2.88 | 1.08 | 0.85 t payload |
| Last-mile van | 0.718 | 0.270 | 400 kg outbound, empty return |

The [RIVM study](https://www.rivm.nl/bibliotheek/rapporten/773002020.pdf#page=15)
compares direct energy across drive types. The gas estimate covers electric compression
alone. A larger discrepancy arises for CO₂. A
[German review citing VGB 2002](https://edocs.tib.eu/files/e01fb08/559674988.pdf#page=97)
implies 106 − 93 = 13 kWh/t after removing liquefaction over 100 km, about 5.6 times our
estimate. That liquid transport residual would require 281 bar of lift at our density and
efficiency if entirely pumping. We model only a 50 bar dense-phase booster, excluding
initial compression, cooling and injection. The residual's breakdown remains OPEN.
No independent matched climate benchmarks were identified for the specialist trips.

### Batch 1: energy carriers, utilities and water (2026-12-13)

Of the 72 products of batch 1, **36 are new open activities**, **12 were already Atlas products** (the ranking had
missed the utility processes), and **24 are skipped** (left `uncovered` with `batch: 1` in `candidates.yaml`). 90 activities were added to the open database (407 in all, with `lube-oil` and `steam-boiler-electric`, which an entry names but no dataset used, now exported too):
the low-voltage grid of all 40 locations, the medium- and high-voltage grid of 8 more of the largest producers
(Viet Nam, South Africa, Egypt, Norway, Argentina, Pakistan, the Philippines, Kazakhstan; Iraq left out, its EIA loss
share is 51 %), and the activities below.

| group | activities (`lci/open`) | method and source |
|---|---|---|
| electricity by technology | `electricity-coal`, `-gas-open-cycle`, `-oil`, `-nuclear`, `-hydro`, `-solar-pv-utility`, `-solar-pv-rooftop`, `-solar-csp`, `-wind-offshore`, `-geothermal`, `-biomass`, `-biogas` (`electricity.yaml`, generated) | the factors of the grid mixes per kWh generated: IPCC AR5 WGIII Annex III medians; fossil: IPCC 2006 Table 2.2 combustion at the AR5 or US EIA (Table 8.1, 8.2) efficiency plus the AR5 upstream; biogas upstream DESNZ 2026 |
| grid electricity | `electricity-lv` per location (entry `electricity-low-voltage`), `electricity-mv`/`-hv` for 8 more countries | Ember 2025 shares (2024 for QA, BW, DZ, VE, LA and BH) (CC BY 4.0) x the technology factors, US EIA International Energy Data losses; low voltage carries the total loss like medium voltage |
| heat and steam | `steam-low-pressure`, `steam-high-pressure`, `heat-natural-gas-kiln`, `heat-coal-kiln`, `heat-district-boiler`, `heat-district-chp`, `electricity-chp-gas`, `heat-heat-pump`, `heat-hydrogen-furnace` (`heat.yaml`) | steam per kg: the site steam market times the IAPWS-95 enthalpy; kilns per MJ of fuel: IPCC 2006 Table 2.3 plus the fuel chain; CHP: exergy allocation (ADR 0056) of an ASSUMED 35/45 % plant; heat pump: SPF 2.6 (Commission Decision 2013/114/EU) |
| fuels | `gasoline-supply`, `bitumen-supply`, `lignite-supply`, `fuelwood-supply`, `wood-pellets-supply`, `biogas-supply`, `biomethane-supply`, `sustainable-aviation-fuel-supply` (`fuels-supply.yaml`) | DESNZ 2026 well-to-tank (OGL v3.0); bitumen as residual fuel oil (ASSUMED); lignite Tier 0 (surface-mining methane ASSUMED, the IPCC chapter not readable) |
| water | `water-tap`, `water-groundwater-pumped`, `water-surface-pumped`, `water-desalinated-ro`, `water-desalinated-thermal` (`water.yaml`) | DESNZ 2026 water supply; pumping rho g H / eta (ASSUMED head); RO 4.0 kWh/m3 (Schunke et al. 2020, CC BY); MSF/MED 360 MJ + 2.75 kWh/m3 (Thabit et al. 2022, CC BY) |

Atlas products: `electricity-gas` (power-generation-1), `steam-medium-pressure` and `heat-natural-gas-boiler`
(utility-steam-ng-boiler), `compressed-air-service` (utility-instrument-air), `cooling-water-service`
(utility-cooling-tower), `chilled-water-service` (utility-chiller), `refrigeration-cold-minus30`
(utility-brine-minus-30), `water-demineralised`, `water-hydrogen-electrolysis-feed` and `water-boiler-feed`
(demineralised-water-1), `hydrogen-electrolytic` (hydrogen-pem-electrolysis-1, on wind power), `fischer-tropsch-fuel`
(e-fuels-1). The product `electricity-grid-world-lv` is `electricity-lv` at `GLO`; `water-seawater-cooling` is
`water-surface-pumped`.

Skipped, with the reason: `electricity-hydro-run-of-river` (AR5 has one hydropower median, no open run-of-river
figure read); `electricity-waste-incineration` (burden-free under the cut-off; with the incineration of batch 2);
`electricity-ev-charging` (no open charging-loss figure read); `electricity-transmission-loss-service` (not a product:
the losses are in the voltage levels); `electricity-battery-storage` (no open battery inventory read);
`heat-industrial-waste` (no burden of its source under the cut-off; network burden unsourced); `heat-solar-thermal`,
`heat-geothermal` (no open life-cycle figure read); `shale-oil-tight-oil`, `synthetic-crude-oil-sands` (no open
per-kg upstream figure read); `blast-furnace-gas`, `coke-oven-gas` (co-products: their allocation belongs to coke
and iron making, batch 5); `coal-briquettes` (no source for briquetting); `uranium-nuclear-fuel` (no open figure read;
the fuel cycle is inside `electricity-nuclear`); `peat-fuel` (the extraction-site emissions need the IPCC Wetlands
Supplement per hectare, not read); `water-steam-condensate-return`, `water-supply-network-loss` (not products);
`water-industrial-process-treated`, `water-cooling-makeup`, `water-reclaimed-reuse`, `water-ultrapure-semiconductor`,
`water-ice` (no open treatment-energy source read; `water-surface-pumped` and `water-tap` bound them);
`water-irrigation-drip` (on-farm, #1815); `water-bottled-pet` (packaging, batch 7).

Results (IPCC AR6 GWP100 from the open build installed for DE; in brackets for CN where the site matters), kg CO2e
per unit: coal 0.94 per kWh (AR5 life cycle median 0.82), gas open cycle 0.78, oil 0.96, biomass 0.23, biogas 0.044,
gas CHP electricity 0.55 (0.56) and heat 0.027 per MJ; low-voltage grid GLO 0.50, DE 0.38, CN 0.60; LP steam 0.20
(0.31) and HP steam 0.21 (0.32) per kg; kilns 0.066 (gas) and 0.11 (coal) per MJ of fuel; district heat from a boiler
0.079 per MJ; heat pump 0.040 (0.064) per MJ; hydrogen furnace 0.092 per MJ; gasoline 0.82, bitumen 0.71, lignite 0.028,
fuelwood 0.052, pellets 0.18, biogas 0.10, biomethane 0.77, renewable jet fuel 0.67 per kg; tap water 0.19, groundwater
0.085 (0.14), surface water 0.017, RO 1.5 (2.4), thermal desalination 28 (44) per m3. Against the ranking's
order-of-magnitude intensities (not a benchmark: written from memory, section 3) more than a factor 2 apart:
`electricity-biogas` (0.044 against 0.2) and `biogas-supply` (0.10 against 0.3: DESNZ's digestion chain, leakage as
DESNZ counts it), `lignite-supply` (0.028 against 0.12: no transport, ASSUMED methane), `sustainable-aviation-fuel`
(0.67 against 2.0: waste-based UK fuel), `heat-hydrogen-furnace` (0.092 against 0.002: the open hydrogen is the
reforming mix, not electrolytic), `water-desalinated-thermal` (28 against 10: steam at full boiler burden, an upper
bound). The only open benchmarks are the AR5 medians, which the technology activities reproduce (coal and the fossil
technologies above them by the IPCC 2006 combustion factors at the AR5 efficiency).

### Batch 5: metals, ferro-alloys and steel (2026-12-13)

Of the 83 products of batch 5, **75 are new open activities** (74 activities: `copper-secondary` also covers
`copper-scrap-refined`), **2 are Atlas co-products** (`blast-furnace-slag-granulated` and `cast-steel-slag-product`,
the slag co-products of `iron-steel-1`), **5 were already covered** (`zinc-galvanising-coating` is the open `zinc`;
the four catalysts have the screening proxies of `lci/mappings.yaml`) and **1 is skipped**. Two helper activities that
no ranking row names were added so that the steel routes close (`crude-steel-dri-eaf`, `crude-steel-world`): 76 new
activities in all, in `metals-alloys.yaml`, `steel-routes.yaml` and `ferroalloys.yaml`. Per-country versions are not
written: the arc furnace routes, ferro-alloys and aluminium forming take the grid and gas of the site (ADR 0059), so an
install for a country gives that country's plant; the results below are installed for DE, CN, NO and IN.

| group | activities | method and source |
|---|---|---|
| further elements | gold, molybdenum, niobium, ferroniobium, tantalum, cadmium, ruthenium, beryllium, neodymium, dysprosium, indium, gallium, selenium, mercury, germanium, tellurium, hafnium, rhenium, zirconium, titanium sponge, electrolytic manganese, arsenic trioxide, strontium carbonate, zircon sand, secondary lead and copper, ferronickel, nickel pig iron | one row of Table S38 of Nuss and Eckelman 2014 (CC BY 4.0), as fossil CO2; ferronickel per kg of Ni from the 25 % alloy row |
| alloys, compounds, catalyst | ferrovanadium, ferromolybdenum, ferrotitanium, ferrotungsten, ferrosilicon magnesium, cobalt sulfate, vanadium pentoxide, brass, bronze, solder, copper-zinc oxide catalyst | the existing element activities by mass fraction (stoichiometry, ASSUMED grades) plus an ASSUMED melting electricity |
| iron making | `iron-ore-sinter`, `pig-iron`, `direct-reduced-iron`, `hot-briquetted-iron` | energy of the Iron and Steel BREF 2013 as read for iron-steel-1 (sinter, coke 310 and coal 170 kg per t of hot metal) with our own carbon balance (IPCC coke and coal carbon, recalled); DRI 10.5 GJ of gas per t ASSUMED |
| crude steel by route | `crude-steel-eaf`, `crude-steel-dri-eaf`, `crude-steel-world` | arc furnace 576 kWh per t (BREF Table 8.1 midpoint) at the site grid; BOF steel is the Atlas iron-steel-1; route shares 72 / 21 / 7 % of worldsteel 2023 |
| rolled and finished steel | hot-rolled coil, plate, low-alloy, rebar, wire rod, drawn wire, mesh, fasteners, cold-rolled coil, galvanised sheet, tinplate, electrical steel, tubes, forgings, castings, vessel, cast iron, tool steel, ferritic stainless | reheating, rolling, annealing and coating line energy: midpoints of the Commission's 2001 ferrous metals processing document (Tables A.3-2, A.3-4, A.3-12, A.3-17, A.3-21, B.3-1); the rest ASSUMED |
| ferro-alloys, chromite | `ferrosilicon`, `ferrochrome`, `chromite`, `silicomanganese`, `ferromanganese-high-carbon` | submerged-arc furnace: stoichiometric carbon with the carbon balance as CO2, ASSUMED electricity (ferrosilicon 8.55 kWh/kg from silicon-metal-1 x 0.75) at the site grid |
| aluminium, copper | `aluminium-secondary`, `aluminium-semis-rolled`, `aluminium-extrusion`, `copper-wire-rod`, `copper-concentrate` | remelt and forming energies ASSUMED; ingot is the Atlas aluminium-1; cathode is the existing Nuss and Eckelman copper |

Also corrected: `steel-sections` and `stainless-steel` took their reheating gas from the `natural-gas` entry, which
counts the supply chain only, so the furnace's combustion CO2 (about 0.09 kg per kg) was missing; they now take
`heat-natural-gas-furnace`.

Results (kg CO2e per kg, IPCC AR6 GWP100, open build installed for DE, CN, NO, IN): pig iron 1.78 (Nuss and Eckelman
pig iron 1.5), crude steel from scrap 0.38 / 0.52 / 0.17 / 0.64 (worldsteel 2022 scrap-EAF 0.68), from DRI 1.16 / 1.37 / 0.88 / 1.59
(worldsteel 1.37), the iron-steel-1 BF-BOF steel gives 1.70 in the world mix (worldsteel 2.33), world mix 1.39 (1.91),
hot-rolled coil 1.56, cold-rolled 1.74, galvanised 1.93, primary-ingot aluminium sheet 10.0 / 13.9 / 5.1 / 16.5,
ferrosilicon 6.8 / 8.8 / 3.9 / 10.2, ferrochrome 3.3 / 4.2 / 2.0 / 4.8, silicomanganese 3.9, ferromanganese 3.6.

Outliers (above a factor 2 against the ranking's figure; the ranking's figures were unverified, most come from Nuss and
Eckelman as published): `rhenium` 450 (ranking 100), `tantalum` 260 (100), `zircon-sand` 0.7 (0.3), `strontium-carbonate` 3.2
(1.5), `copper-secondary` 1.8 (0.5, for `copper-scrap-refined`), and lower than the ranking: `chromite` 0.02 (0.4),
`arsenic-trioxide` 0.2 (3), `selenium` 3.6 (25), `beryllium` 122 (400), `cast-iron-foundry` 0.53 (1.7), `steel-casting` 0.64
(1.9) (both at the DE grid; 0.7 and 0.9 at CN), `manganese-metal-electrolytic` 2.6 (7), `tellurium` 22 (50), `hafnium` 131 (300),
`cobalt-sulfate` 3.2 (7), `stainless-steel-ferritic` 1.55 (3.5). Against worldsteel the scrap-EAF at the German or
Norwegian grid is below 0.68 (the grid decides: India gives 0.64).

Skipped, with the reason: `barium-metal` (Nuss and Eckelman give barite, 0.2, no metal row; the metal needs an
aluminothermic or electrolytic step with no open source read).
### Batch 4: inorganic chemicals, industrial gases, refrigerants and fertilisers (2026-12-13)

Of the 87 products of batch 4, **60 are new open activities** (61 activities: the R-125 that R-410A consumes is the
one without a row), **4 were already Atlas products** (hydrochloric acid, aqua ammonia, ammonia as a refrigerant,
fluorosilicic acid), **5 were already open** (R-134a and propane as a refrigerant by existing activities; sodium
hydrosulfite, chlorine dioxide and chromium chemicals by the screening proxies `sodium-dithionite`,
`chlorine-dioxide-solution-1` and `sodium-dichromate` of `lci/mappings.yaml`) and **18 are skipped** (left
`uncovered` with `batch: 4`). The activities are in `lci/open/inorganics-gases-fertilisers.yaml`; seven of them (R-32, R-125,
sodium silicate, magnesia, copperas, calcium carbide, borax) have a technosphere entry because another estimate
consumes them. The open database has 468 activities (407 before the batch, 61 added). Every energy figure comes from
the EU BREFs LVIC-AAF and LVIC-S (2007) and the cement, lime and magnesium oxide BREF (2013), each cited with its table, or is
`ASSUMED` with its basis; process CO2 is the stoichiometry of the reaction (IPCC 2006 Vol. 3 Ch. 3 could not be read:
the IPCC site refused automated access, so no default of that chapter is used). Per-country versions: none, no product of the batch is
dominated by its grid alone (the electrolytic products, such as persulfate and fluorine for SF6, reach the country through the
site electricity of their inputs).

| group | activities | method and source |
|---|---|---|
| refrigerants and gases | R-32, R-125, R-410A, SF6, dry ice, nitrous oxide | R-32 and R-125 by fluorination of dichloromethane and tetrachloroethylene at stoichiometry, energy ASSUMED as for the existing R-134a; R-410A 50:50 by mass; SF6 from sulfur and F2 by HF electrolysis (Faraday, ASSUMED 9.5 V, 95 %); dry ice from liquid CO2 with an ASSUMED 15 % loss; N2O by the decomposition of the Atlas ammonium nitrate |
| alkalis, acids and salts | hypochlorite, bicarbonate, silicate, aluminate, polyaluminium chloride, 40 % HF, potassium carbonate, STPP, percarbonate, perborate, borax, persulfate, P2S5, sulfamic acid, natural soda ash | stoichiometry with the Atlas chlorine, caustic soda, soda ash, acids and the open entries; STPP, percarbonate, perborate and silicate raw material and energy from LVIC-S Tables 6.6 to 6.8, 7.83, 7.85, 7.55; trona soda ash 6.1 to 7.7 GJ/t (LVIC-S Table 2.1) |
| magnesium, zinc, copper, lead, iron | MgO, Mg(OH)2, MgCl2, MgSO4, ZnO, ZnSO4, CuSO4, PbO, copperas, iron oxide pigment | magnesia 6 to 12 GJ/t and the carbonate CO2 (CLM BREF); ZnO and PbO on the metals of Nuss and Eckelman with the energy of LVIC-S Tables 7.95 and 7.43; copperas 0.1 to 0.6 GJ/t and the pigment 28 GJ/t (LVIC-S Tables 7.18, 7.34) |
| fertilisers | UAN-30, MAP, SSP, TSP, ASN, UAP, UAS, coated urea, APP 10-34-0, KNO3, Ca(NO3)2, NH4HCO3, K2SO4, langbeinite, DCD | UAN from the BREF's raw material table (LVIC-AAF Table 8.12); MAP, SSP, TSP energy from LVIC-AAF Tables 7.3, 10.3, 10.4; blends of Atlas urea, ammonium nitrate and sulfate and the DAP estimate by mass with an ASSUMED mixing energy |
| other inorganic | calcium carbide, TiCl4, synthetic graphite, precipitated silica, Li2CO3 and LiOH | carbide: lime, coke, electrodes and 3000 to 3300 kWh/t (LVIC-S 7.2.3.4) with the carbon balance; precipitated silica 15 to 24 GJ/t, water glass and acid (LVIC-S Tables 5.10, 5.11); Li on the lithium of Nuss and Eckelman (7.1 kg CO2e per kg Li); TiCl4 and graphite ASSUMED energy |
| mined minerals | ground limestone, agricultural lime, anhydrite, barite, talc, diatomite, kaolin, bentonite, natural graphite | the library's crushed limestone (a quarry's electricity and diesel) as the mining proxy at an ASSUMED ore ratio plus ASSUMED milling and drying energy (the dolomite precedent); USGS Mineral Commodity Summaries as context only |

Skipped, with the reason: the four pesticide rows (herbicide, insecticide, fungicide, glyphosate: organic fine chemicals
of many routes, no open energy figure read); `manure-cattle-slurry-as-fertiliser`, `compost`, `digestate` (agricultural
residues and field emissions, belong to the agriculture batch #1815, no product route); `rare-earth-oxides` (a mixture;
the oxides of Nuss and Eckelman are per element, none mapped to a market of mixed oxides); `manganese-dioxide` (electrolytic
or chemical grade, no open energy figure read); `uranium-hexafluoride` (the conversion and enrichment chain, no open
figure read); `helium`, `neon`, `krypton`, `xenon` (co-products of natural gas and of air separation: no allocation
without an economic key, no open figure read); `heavy-water-deuterium-oxide`, `ozone` (no open energy figure read),
`refrigerant-r1234yf` (a four-step route from a chlorinated propene, no open figure read) and `sodium-borohydride`.

Results (IPCC AR6 GWP100 from the open build installed for DE; in brackets for CN where the grid matters), kg CO2e per
kg: R-32 3.0 (4.4), R-125 4.7 (7.0), R-410A 3.9 (5.7), SF6 5.0 (7.7), dry ice 0.64, N2O 2.8, hypochlorite 1.1 (1.8),
bicarbonate 0.62, silicate 0.87, aluminate 0.83 (1.2), PAC 0.64 (1.0), 40 % HF 0.37, K2CO3 0.89, MgO 1.8,
Mg(OH)2 1.3, MgCl2 1.4 (1.9), MgSO4 0.81, ZnO 2.7, ZnSO4 1.5, CuSO4 1.3, PbO 1.4, copperas 0.026, iron oxide pigment 2.2,
Li2CO3 1.3, LiOH 2.1, UAN-30 1.0, MAP 0.93, SSP 0.12, TSP 0.46, ASN 1.1, UAP 1.3, UAS 1.1, coated urea 1.2, APP 0.64, KNO3 1.3,
Ca(NO3)2 1.4, NH4HCO3 0.45, K2SO4 0.62, langbeinite 0.13, calcium carbide 3.2, DCD 7.2, TiCl4 1.5 (2.0), synthetic graphite
3.2 (4.4), precipitated silica 2.7, STPP 1.4, percarbonate 1.1 (1.4), borax 0.31, perborate 0.67, persulfate 0.94 (1.2), P2S5
2.9 (3.8), sulfamic acid 0.81, natural soda ash 0.67, ground limestone 0.035, agricultural lime 0.012, anhydrite 0.016, barite
0.053, talc 0.078, diatomite 0.44, kaolin 0.44, bentonite 0.27, natural graphite 0.28.
Against the ranking's order-of-magnitude intensities (not a benchmark: written from memory, section 3) more than a factor 2
apart: low in the open estimate: `single-superphosphate` (0.12 against 0.5) and `triple-superphosphate` (0.46 against 1.3: the
Atlas acids and the BREF's modest granulation energy), `lithium-carbonate` (1.3 against 8: the ranking's figure reads as per
kg of lithium; Nuss and Eckelman give 7.1 per kg Li, 1.3 per kg Li2CO3), `titanium-tetrachloride` (1.5 against 4.0),
`synthetic-graphite` (3.2 against 8: ASSUMED 5 kWh/kg), `ammonium-persulfate` (0.94 against 3.0), `copper-sulfate` (1.3 against
3.0: the metal of the ranking is primary), `sulfamic-acid` (0.81 against 2.0), `ammonium-polyphosphate` (0.64 against 1.8),
`borax` (0.31 against 0.8), `perborate` (0.67 against 1.5), `barite` (0.053 against 0.2), `natural-graphite` (0.28 against 0.8),
`copperas` (0.026 against 0.2: cut-off, only the crystalliser energy), `hydrofluoric-acid-solution` (0.37 against 2.0: a 40 %
solution, 0.92 per kg HF); high: `precipitated-silica` (2.7 against 0.5: the BREF's 15 to 24 GJ/t drying energy),
`magnesium-chloride` (1.4 against 0.5: the magnesia route, brines are far cheaper), `sodium-hypochlorite` (1.1 per kg of
NaOCl against 0.4: 0.15 per kg of a 15 % bleach), `kaolin` (0.44 against 0.2), `refrigerants` (R-32 3.0, R-125 4.7, R-410A
3.9 and SF6 5.0 are production footprints against the ranking's use-phase GWPs of 700 to 25000: the two are different
quantities). The R-134a, ammonia and propane rows keep the activities that exist. Open benchmarks: none exists for these products
(Fertilizers Europe's published carbon footprints of fertiliser products are not used as values; the Atlas plants they
would benchmark are in the Atlas already).

Fugitive losses of the product gases (amendment of ADR 0060, 2026-12-14): the crosswalk now holds HFC-23, HFC-32,
HFC-125 and SF6 (biosphere3 to FEDEFL 1.4.0, by CAS number, for `air` and the non-urban variant) and the AR6 method holds
HFC-23, HFC-32 and HFC-125 (GWP100 14600, 771, 3740; GWP20 12400, 2690, 6740: Table 7.SM.7, values not re-read from the
table itself, see the method file), so R-32, R-125, R-410A, SF6 and nitrous oxide carry a fugitive loss of their own
product gas to air, an ASSUMED 0.5 % of production (R-410A: 0.5 % of the blend at blending and filling, half R-32 and half
R-125), the order of the IPCC 2006 Tier 1 default for fluorochemical production losses; the guideline could not be read and no
value is taken from it, so the rate is an order of magnitude, not a plant figure. GWP100 of the open build (GLO, kg CO2e per
kg) before and after: R-32 3.45 to 7.30 (+3.855), R-125 4.85 to 23.55 (+18.7), R-410A 4.16 to 26.71 (+22.555, its own blending
loss 11.2775 plus half of each component's loss), SF6 5.13 to 126.63 (+121.5), nitrous oxide 2.81 to 4.17 (+1.365); the figures of
the results list above are those before the loss. Still not counted: the release in use (the ranking's GWPs of 700 to 25000
per kg are use-phase figures), the losses at the plants of the inputs beyond their own activities, and the HFC-23 by-product:
no activity of the library makes HCFC-22 (checked: HCFC-22 appears in no open activity, only as a use of chloroform), so there
is none to count. The R-134a activity of batch 0 (`r134a-from-ethylene-chlorine-hf`) is likewise a production lower bound
without a fugitive loss.

### Batch 6: Cement, concrete, lime, glass, ceramics and other building materials (82 products)

Sum of the relevance column of the batch: 11,150 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `concrete-ready-mix`, `cement-portland`, `cement-blended-cem-ii`, `ceramic-tile`, `brick-clay-fired`, `concrete-precast-element`, `steel-structural-fabricated`, `mortar-cement`.

- **Routes and sources.** Literature and Tier 0: process CO2 of calcination from stoichiometry (IPCC 2006 Vol. 3, CaCO3 to CaO 0.785 t CO2 per t) and kiln fuel from the BREF Cement, Lime and Magnesium Oxide and the GCCA figures; mix designs for concrete, mortar and blocks from the `concrete` entry (cement clinker, limestone, water); glass batch and furnace energy from the BREF Glass Manufacturing; ceramics from the BREF Ceramics.
- **Tier 0 or literature.** Tier 0: cement by clinker factor and supplementary materials, concrete and mortar mix designs, plasterboard (gypsum calcination), bricks and tiles (clay, firing energy from the BREF), glass by batch stoichiometry (soda ash and limestone CO2) plus furnace fuel. Literature: insulation materials, paints and adhesives (composition-based Tier 0 from Atlas monomers where known).

### Batch 7: Plastics, polymers and rubbers (51 products)

Sum of the relevance column of the batch: 877 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `plastic-injection-moulded-part`, `polyethylene-terephthalate-fibre`, `polyethylene-film`, `plastic-extruded-profile`, `abs-resin`, `plastic-bag-lldpe`, `polystyrene-expandable`, `polyurethane-flexible-foam`.

- **Routes and sources.** Tier 0 on top of Atlas monomers and intermediates (polymers are largely `monomer plus polymerisation energy`, as `chemicals-tier0.yaml` does for others); Polymers are built from our own monomer plants plus polymerisation energy; Plastics Europe eco-profiles (no open licence) serve at most as benchmarks to flag outliers, never as values; recycled-pellet entries need the collection, sorting and washing energy (JRC reports already cited in `coverage.yaml`).
- **Tier 0 or literature.** Tier 0: addition and condensation polymers from their monomers, converted products (film, bottle, moulded part) as polymer plus conversion electricity (single published figures per kg), thermosets from resin plus hardener. Literature: engineering plastics, fluoropolymers and specialties where the route is complex; mechanical and chemical recycling.

### Batch 8: Crops, livestock, food and feed (98 products)

Sum of the relevance column of the batch: 24,127 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `cattle-beef`, `milk-cow`, `rice-paddy`, `rice-milled`, `wheat`, `animal-feed-compound`, `vegetable-oil-blend`, `pork`.

- **Routes and sources.** Literature only (agriculture is its own tracker, #1815): Poore and Nemecek (2018) as published by Our World in Data for greenhouse gas emissions per kg of food at farm gate, FAOSTAT for volumes, IPCC 2019 Refinement Vol. 4 for N2O from fertiliser and manure (formula). Land-use change is not counted (#1816, #1804). Not Tier 0.
- **Tier 0 or literature.** Tier 0 only for processed foods that are a stoichiometric or mass-balance step on a crop already covered (flour from wheat with an extraction rate, refined oil from crude oil, ethanol from sugar or maize, milk powder). Everything else from the cited single figures at screening level; per-country variants only for the five or six crops that dominate (rice, wheat, maize, soybean, palm oil, beef) and only after #1815 sets the geography.

### Batch 9: Wood, paper, pulp, fibres and textiles (45 products)

Sum of the relevance column of the batch: 2,559 Mt CO2e per year (rows overlap, so it is not a share of any total). Highest ranked: `polyester-fibre`, `cotton-fabric`, `polyester-fabric`, `corrugated-board-box`, `paperboard-containerboard`, `paper-printing-writing`, `cotton-lint`, `pulp-recycled-recovered-paper`.

- **Routes and sources.** Literature: BREF Production of Pulp, Paper and Board, FAO forestry volumes, and published carbon footprints of pulp and paper (CEPI and NCASI figures stated as single numbers); textile fibres from published fibre-level footprints (cotton, polyester from the PET entry, viscose).
- **Tier 0 or literature.** Tier 0: converted products on top of pulp and board (corrugated board, boxes), polyester and nylon fibre from the Atlas PET, PA6 and PA66 products plus spinning energy. Literature: pulp mills (kraft recovery boiler, bio-energy self-supply, outside the cut-off boundary choices), cotton and wool (agriculture, #1815).

Batches 3 and 4 largely reuse existing Atlas products as feeds, so one reviewer who knows the Tier-0 pattern
can check them quickly. Batch 8 is the one most exposed to the open decisions on land-use change (#1804, #1816). The ids of each batch are the
rows of the data file with `batch: N`.

## 5. Sources

Single figures with source and year, our own compilation (CLAUDE.md, [section 7 of the background page](background.md)).
No table is copied. Counts are the rows citing the key for volume and for intensity.

| key | source | volume | intensity |
|---|---|---:|---:|
| `eia-intl-2023` | U.S. Energy Information Administration, International Energy Data (world production of crude oil, natural gas, coal, refined products, 2023), US government work, public domain. | 14 | 0 |
| `usgs-mcs-2025` | U.S. Geological Survey (2025), Mineral Commodity Summaries 2025, world production tables by commodity (US government work, public domain). | 126 | 0 |
| `faostat-2022` | FAO, FAOSTAT crops and livestock products, world production 2022 (single national and world figures used as facts). | 104 | 0 |
| `faostat-forestry-2022` | FAO, FAOSTAT forestry production and trade, world production of roundwood, sawnwood, panels, pulp, paper and paperboard 2022. | 32 | 0 |
| `fao-fishstat-2022` | FAO (2024), The State of World Fisheries and Aquaculture 2024, world capture and aquaculture production 2022. | 2 | 0 |
| `fao-aquastat-2022` | FAO, AQUASTAT, global water withdrawal by sector. | 14 | 0 |
| `ida-2023` | International Desalination Association, desalination yearbook (global installed capacity, order of magnitude). | 2 | 0 |
| `iea-bio-2024` | IEA (2024), Renewables 2024, IEA, Paris, | 4 | 0 |
| `iea-ghr-2024` | IEA (2024), Global Hydrogen Review 2024, IEA, Paris, | 2 | 1 |
| `iea-weo-2023` | IEA (2023), World Energy Outlook 2023, IEA, Paris, | 23 | 0 |
| `iea-methane-2024` | IEA (2024), Global Methane Tracker 2024, IEA, Paris, | 1 | 0 |
| `iea-petchem-2018` | IEA (2018), The Future of Petrochemicals, IEA, Paris, | 4 | 0 |
| `iea-ammonia-2021` | IEA (2021), Ammonia Technology Roadmap, IEA, Paris, | 0 | 1 |
| `ember-2024` | Ember (2024), Global Electricity Review 2024, generation by source 2023 and emission intensity (CC BY 4.0; already used in lci/open/electricity.yaml). | 16 | 10 |
| `wna-2024` | World Nuclear Association, World Nuclear Performance Report and uranium production figures (single figures as facts). | 1 | 0 |
| `ifa-2023` | International Fertilizer Association, public production and consumption statistics (single figures as facts); FAOSTAT inputs as a cross-check. | 19 | 0 |
| `worldsteel-2024` | worldsteel (2024), World Steel in Figures 2024 and the sustainability indicators (CO2 intensity of crude steel about 1.9 t CO2 per t, 2022; single figures as facts). | 27 | 23 |
| `iai-2023` | International Aluminium Institute, primary aluminium production and greenhouse gas statistics (single figures as facts). | 1 | 2 |
| `gcca-2023` | Global Cement and Concrete Association (2023), GCCA Getting the Numbers Right data and Industry Net Zero Roadmap, net CO2 per tonne of cement about 0.6 t. | 0 | 25 |
| `plasticseurope-2023` | Plastics Europe (2023), Plastics - the fast Facts 2023, world plastics production about 400 Mt in 2022. | 60 | 0 |
| `plasticseurope-eco` | Plastics Europe, Eco-profiles of polymers (rounded cradle-to-gate GWP per kg). These are GaBi-computed results without an open licence: used ONLY to order the candidates, as rounded orders of magnitude (maintainer decision 2026-12-13); a batch-7 dataset builds the polymer from our own monomer plants plus polymerisation energy and uses the eco-profile at most as a benchmark to flag outliers. | 0 | 57 |
| `spasojevic-2018` | Spasojevic M. et al. (2018), J. Electrochem. Soc. 165, E8-E19, doi:10.1149/2.0291802jes (world sodium chlorate production 3.6 Mt, 2015). | 1 | 0 |
| `unctad-rmt-2023` | UNCTAD (2023), Review of Maritime Transport 2023, seaborne trade and tonne-miles. | 6 | 0 |
| `itf-outlook-2023` | International Transport Forum (2023), ITF Transport Outlook 2023, freight and passenger activity (order of magnitude). | 29 | 0 |
| `unep-gwmo-2024` | UNEP (2024), Global Waste Management Outlook 2024, municipal solid waste generation about 2.1 Gt (2023) and its treatment shares. | 23 | 0 |
| `unep-fwi-2024` | UNEP (2024), Food Waste Index Report 2024, food waste about 1.05 Gt (2022). | 1 | 0 |
| `un-gewm-2024` | UNITAR and ITU (2024), The Global E-waste Monitor 2024, 62 Mt of e-waste generated in 2022. | 1 | 0 |
| `gccsi-2024` | Global CCS Institute (2024), Global Status of CCS 2024, operating capture and storage capacity. | 1 | 0 |
| `world-bank-ggfr-2024` | World Bank, Global Gas Flaring Volumes, World Bank Data Catalog, | 1 | 0 |
| `ipcc-2006` | IPCC (2006), Guidelines for National Greenhouse Gas Inventories, Vol. 2 Energy (default emission factors of fuels) and Vol. 3 Industrial Processes. | 0 | 12 |
| `ipcc-2006-v5` | IPCC (2006), Guidelines for National Greenhouse Gas Inventories, Vol. 5 Waste (landfill, incineration, composting, wastewater). | 0 | 46 |
| `ipcc-ar5-annex3` | Schlomer S. et al. (2014), Annex III Technology-specific cost and performance parameters, in IPCC AR5 WGIII, life cycle emissions of electricity generation (medians; already used in lci/open/electricity-renewable.yaml). | 0 | 17 |
| `ipcc-ar6` | Forster P. et al. (2021), IPCC AR6 WGI Chapter 7 Supplementary Material, Table 7.SM.7, GWP100 of greenhouse gases. | 0 | 6 |
| `ne2014` | Nuss P., Eckelman M.J. (2014), Life cycle assessment of metals: a scientific synthesis, PLOS ONE 9(7): e101298, doi:10.1371/journal.pone.0101298 (CC BY 4.0; global cradle-to-gate GWP of metals, Supporting Information Table S38). Figures here are rounded orders of magnitude. | 0 | 70 |
| `poore-nemecek-2018` | Poore J., Nemecek T. (2018), Reducing food's environmental impacts through producers and consumers, Science 360:987-992, doi:10.1126/science.aaq0216, with the figures as published by Our World in Data (CC BY 4.0), greenhouse gas emissions per kg of food product at the farm gate or retail. Rounded; land-use change included in the source, not here. | 0 | 98 |
| `tier0-assumed` | ASSUMED: the library's Tier-0 method (stoichiometry plus an energy and feedstock estimate of the main route, as in lci/open/chemicals-tier0.yaml), order of magnitude only; no external value copied. | 0 | 291 |
| `est-assumed` | ASSUMED: order of magnitude from published industry and encyclopaedic figures (association pages, review articles, handbooks), no single source recorded yet; re-sourced when the product's batch is written. | 436 | 292 |

Full citations with links are in the `sources:` block of the data file.

### Licence notes and open decisions

- **Licences decided (maintainer, 2026-12-13).**
  - IEA: a figure is kept only where the specific report carries CC BY 4.0 on its page (Global Hydrogen Review 2024,
    Ammonia Technology Roadmap, The Future of Petrochemicals, World Energy Outlook 2023 report body, Renewables 2024, Global
    Methane Tracker 2024; checked 2026-12-13, the source entries say "License: CC BY 4.0" in IEA's citation format). Nothing is
    taken from IEA datasets, data annexes (WEO Annex A is CC BY NC SA 4.0) or the Oil Market Report: the IEA's other terms
    limit the data points that may be redistributed. Refinery output, oil, gas and coal production come from the public-domain
    US EIA International Energy Data (`eia-intl-2023`). The Energy Institute Statistical Review is not used.
  - World Bank gas flaring: one single fact (about 167 billion m3 flared, 2025) cited to the World Bank Data Catalog dataset
    (CC BY 4.0), not to the 2024 tracker report (CC BY-NC 3.0 IGO).
  - FAOSTAT, UNEP, ITF, UNCTAD, USGS, worldsteel, IAI, GCCA, IFA: only single numbers as facts with the citation, never a
    table; their terms were not re-read, and each figure is re-read from its source in its batch.
- **Food intensities** come from Poore and Nemecek (2018) as published by Our World in Data (CC BY 4.0); the
  underlying study's supplementary data are not used.
- **Plastics Europe eco-profiles** (`plasticseurope-eco`, 58 rows): GaBi-computed results without an open licence. Used only
  to order the candidates, as rounded orders of magnitude; no dataset takes a value from them. Batch 7 builds each polymer
  from our own monomer plants plus polymerisation energy; an eco-profile serves at most as a benchmark to flag an outlier.
  The Fast Facts volumes (`plasticseurope-2023`) are unchanged.
- **IPCC AR5 and AR6** tables: single values, already used by `lci/open/electricity-renewable.yaml`.
- The ranking was not checked against any licensed product list, and the `tier0-assumed` and `est-assumed` figures
  are not calibrated to any licensed result (rule of #1755).

## 6. Using and updating the data file

`lci/open/coverage/candidates.yaml` is a documentation data file: no schema or build reads it (only
`tests/test_open_coverage_report.py` does, to check the generated tables and the `covered_by` rule of #1875), and it sits in a
subfolder so that the `lci/open/*.yaml` glob of the build is not affected. When a batch lands, change the `status` and
`covered_by` of its products and re-read their volume and intensity from the source; counts in section 2 follow from the
file. The ranking is repeated when a large batch lands or a tracker child (#1815 to #1825) adds products.

## 7. Writing a batch

The pattern settled by batch 1 ([ADR 0063](adr/0063-every-open-activity-is-published-in-the-open-variant.md)); later
batches follow it. One worktree and branch per batch from `origin/main`, one PR "Open screening batch N: <scope> (#1811)".

1. **Re-read and decide per product.** For each row of `candidates.yaml` with `batch: N`: is it already an Atlas
   product (a `processes/*` main or co-product: utilities count, e.g. `utility-instrument-air`) or an existing open
   activity (`lci/open/*.yaml`, a proxy of `lci/mappings.yaml`)? Then it is covered: record it, write nothing new.
   Else find one open source per group (licence rules of section 5 and the brief: CC BY papers, IPCC single factors,
   DESNZ (OGL v3.0), US EIA/EPA/USGS (public domain), Ember (CC BY 4.0); never licensed databases, NETL, UNFCCC CRF,
   World Bank losses, Energy Institute, IEA datasets). Re-read every figure from its source; a figure that cannot be
   re-read is `ASSUMED` with the reason. A product without a defensible source is skipped, with the reason.
2. **Files.** Put activities into a topic file of `lci/open/` (schema `cheme-as-code/lci-open-background/v1`):
   extend a file whose header covers the topic, else add one (`heat.yaml`, `fuels-supply.yaml`, `water.yaml`). A
   family computed by one formula over many locations is generated by a script from a committed factors file
   (`scripts/open_electricity.py` with `lci/open/sources/electricity-factors.yaml`; regenerate, never hand-edit;
   `--check` runs in the tests). Third-party attributions go into `lci/open/NOTICE.md`.
3. **Fields of an activity.** `id` (the product, `-supply` for a fuel's supply chain, as `diesel-supply`), our own
   `name` and `reference_product` (never a licensed database's name), `unit`, `location` (`GLO` unless per country),
   `inputs` (`use: <technosphere entry>` with `amount` and a `source` that shows the arithmetic), `emissions`
   (biosphere3 UUIDs: fossil CO2 `349b29d1-...`, fossil CH4 `0795345f-...`, N2O `20185046-...`; a CO2e figure of a
   source is carried as fossil CO2 and says so), a `source` saying what the activity models and leaves out, and the
   data-quality mark of #1791 in its minimum form: `data_quality.status: screening`, `reference_year`, `geography`
   in words, `sources` (citation, `licence` from the schema's allow-list, `terms`, `url`), `notes`. Estimates say
   `ASSUMED` in the row's `source`. Climate first: the dominant CO2, CH4 and N2O and the main inputs.
4. **Linking.** An input is always a technosphere entry: grid `electricity` (medium voltage), `electricity-high-voltage`,
   `electricity-low-voltage`, `natural-gas-m3`, `heat-from-steam`, `hard-coal`, `fuel-oil`, `diesel`, `hydrogen`,
   `water`, ... Those that follow the site (grid, gas, steam) are relinked at install to the study's country (ADR
   0059). Never copy another activity's numbers: take it as an input (`bitumen-supply` takes 1 kg of `fuel-oil`). A
   new product that a later batch will consume gets a technosphere entry with `open: {activity: <id>}`; a product
   with per-country versions needs an entry with `location: site`, `open: {activity, fallback: GLO}` (ADR 0063
   decision 3). Per-country versions only where the grid or fuel mix dominates (#1750, #1752); everything else is
   one `GLO` activity that reaches the country through its site inputs.
5. **Verify** (core pin from `.github/workflows/validate.yml`): the default and the `--background open` build with
   `--strict` (no mapping gaps beyond the known ones of the default build's `gaps.json`, 7 in 5 preliminary processes
   on 2026-12-17; the open build reports 0 exchanges without an open target and the
   new count of open activities: every activity of `lci/open` is exported, ADR 0063); a climate result per new
   activity (IPCC AR6 GWP100) from the open build installed for one or two sites, compared with an open benchmark
   where one exists, outliers above a factor 2 listed in the PR; hand-checked cases in
   `tests/test_open_background_climate.py` (one test per batch, `test_batch_1811_N_...`); the full suite and
   `mkdocs build --strict`.
6. **Update the ranking.** In `lci/open/coverage/candidates.yaml` set, per covered product, `status`
   (`open-activity` or `atlas-product`), `covered_by` (a list: `["lci/open: <id>"]` or `["processes/<id>", ...]`) and
   `batch: null`, keeping the row on one line;
   correct a re-read volume or intensity that moves the product by more than a tier; leave skipped products
   `uncovered` with their batch. Then run `scripts/open_coverage_report.py` (it rewrites section 2's counts and
   top 30; `tests/test_open_coverage_report.py` checks them; after a merge conflict in those tables take either side
   and run it again) and add the batch to section 8 below: products
   covered (new, Atlas, existing), skipped with reasons, results and outliers.

## 8. Batches written

### Freight services (#1822, 2026-12-31)

Eight new electric screening scenarios cover the seven remaining ranked freight services
and dense CO₂ pumping outside the ranking. No modes skipped. No existing product links
changed. The road scenarios assume depot charging and equal outbound and return distances.
The two specialist trailers carry hydrogen, so their small payloads make them poor proxies
for denser cargo. Construction and maintenance remain open under #1824.

German grid results use IPCC AR6 GWP100 per net tonne-kilometre. Energy comparisons are
checks on the assumed operating conditions. Grid emissions depend on the installation site.

| Service | kWh/tkm | kg CO₂e/tkm (DE) | Comparison |
|---|---:|---:|---|
| Natural gas | 0.145 | 0.0545 | 0.522 MJ/tkm, near the RIVM lower bound of 0.56 |
| Crude oil | 0.0261 | 0.00983 | 0.094 MJ/tkm against RIVM 0.10 |
| Refined products | 0.0347 | 0.0131 | 0.125 MJ/tkm within the RIVM range |
| Dense CO₂ | 0.0231 | 0.00871 | 2.31 kWh/t over 100 km at VITO's low pressure drop |
| Chemical tank wagon | 0.0503 | 0.0182 | 29% above the EU-Rail electric average with empty return |
| Liquid hydrogen tanker | 0.815 | 0.306 | 3 t payload |
| Hydrogen tube trailer | 2.88 | 1.08 | 0.85 t payload |
| Last-mile van | 0.718 | 0.270 | 400 kg outbound, empty return |

The [RIVM study](https://www.rivm.nl/bibliotheek/rapporten/773002020.pdf#page=15)
compares direct energy across drive types. The gas estimate covers electric compression
alone. A larger discrepancy arises for CO₂. A
[German review citing VGB 2002](https://edocs.tib.eu/files/e01fb08/559674988.pdf#page=97)
implies 106 − 93 = 13 kWh/t after removing liquefaction over 100 km, about 5.6 times our
estimate. That liquid transport residual would require 281 bar of lift at our density and
efficiency if entirely pumping. We model only a 50 bar dense-phase booster, excluding
initial compression, cooling and injection. The residual's breakdown remains OPEN.
No independent matched climate benchmarks were identified for the specialist trips.

### Batch 1: energy carriers, utilities and water (2026-12-13)

Of the 72 products of batch 1, **36 are new open activities**, **12 were already Atlas products** (the ranking had
missed the utility processes), and **24 are skipped** (left `uncovered` with `batch: 1` in `candidates.yaml`). 90 activities were added to the open database (407 in all, with `lube-oil` and `steam-boiler-electric`, which an entry names but no dataset used, now exported too):
the low-voltage grid of all 40 locations, the medium- and high-voltage grid of 8 more of the largest producers
(Viet Nam, South Africa, Egypt, Norway, Argentina, Pakistan, the Philippines, Kazakhstan; Iraq left out, its EIA loss
share is 51 %), and the activities below.

| group | activities (`lci/open`) | method and source |
|---|---|---|
| electricity by technology | `electricity-coal`, `-gas-open-cycle`, `-oil`, `-nuclear`, `-hydro`, `-solar-pv-utility`, `-solar-pv-rooftop`, `-solar-csp`, `-wind-offshore`, `-geothermal`, `-biomass`, `-biogas` (`electricity.yaml`, generated) | the factors of the grid mixes per kWh generated: IPCC AR5 WGIII Annex III medians; fossil: IPCC 2006 Table 2.2 combustion at the AR5 or US EIA (Table 8.1, 8.2) efficiency plus the AR5 upstream; biogas upstream DESNZ 2026 |
| grid electricity | `electricity-lv` per location (entry `electricity-low-voltage`), `electricity-mv`/`-hv` for 8 more countries | Ember 2025 shares (2024 for QA, BW, DZ, VE, LA and BH) (CC BY 4.0) x the technology factors, US EIA International Energy Data losses; low voltage carries the total loss like medium voltage |
| heat and steam | `steam-low-pressure`, `steam-high-pressure`, `heat-natural-gas-kiln`, `heat-coal-kiln`, `heat-district-boiler`, `heat-district-chp`, `electricity-chp-gas`, `heat-heat-pump`, `heat-hydrogen-furnace` (`heat.yaml`) | steam per kg: the site steam market times the IAPWS-95 enthalpy; kilns per MJ of fuel: IPCC 2006 Table 2.3 plus the fuel chain; CHP: exergy allocation (ADR 0056) of an ASSUMED 35/45 % plant; heat pump: SPF 2.6 (Commission Decision 2013/114/EU) |
| fuels | `gasoline-supply`, `bitumen-supply`, `lignite-supply`, `fuelwood-supply`, `wood-pellets-supply`, `biogas-supply`, `biomethane-supply`, `sustainable-aviation-fuel-supply` (`fuels-supply.yaml`) | DESNZ 2026 well-to-tank (OGL v3.0); bitumen as residual fuel oil (ASSUMED); lignite Tier 0 (surface-mining methane ASSUMED, the IPCC chapter not readable) |
| water | `water-tap`, `water-groundwater-pumped`, `water-surface-pumped`, `water-desalinated-ro`, `water-desalinated-thermal` (`water.yaml`) | DESNZ 2026 water supply; pumping rho g H / eta (ASSUMED head); RO 4.0 kWh/m3 (Schunke et al. 2020, CC BY); MSF/MED 360 MJ + 2.75 kWh/m3 (Thabit et al. 2022, CC BY) |

Atlas products: `electricity-gas` (power-generation-1), `steam-medium-pressure` and `heat-natural-gas-boiler`
(utility-steam-ng-boiler), `compressed-air-service` (utility-instrument-air), `cooling-water-service`
(utility-cooling-tower), `chilled-water-service` (utility-chiller), `refrigeration-cold-minus30`
(utility-brine-minus-30), `water-demineralised`, `water-hydrogen-electrolysis-feed` and `water-boiler-feed`
(demineralised-water-1), `hydrogen-electrolytic` (hydrogen-pem-electrolysis-1, on wind power), `fischer-tropsch-fuel`
(e-fuels-1). The product `electricity-grid-world-lv` is `electricity-lv` at `GLO`; `water-seawater-cooling` is
`water-surface-pumped`.

Skipped, with the reason: `electricity-hydro-run-of-river` (AR5 has one hydropower median, no open run-of-river
figure read); `electricity-waste-incineration` (burden-free under the cut-off; with the incineration of batch 2);
`electricity-ev-charging` (no open charging-loss figure read); `electricity-transmission-loss-service` (not a product:
the losses are in the voltage levels); `electricity-battery-storage` (no open battery inventory read);
`heat-industrial-waste` (no burden of its source under the cut-off; network burden unsourced); `heat-solar-thermal`,
`heat-geothermal` (no open life-cycle figure read); `shale-oil-tight-oil`, `synthetic-crude-oil-sands` (no open
per-kg upstream figure read); `blast-furnace-gas`, `coke-oven-gas` (co-products: their allocation belongs to coke
and iron making, batch 5); `coal-briquettes` (no source for briquetting); `uranium-nuclear-fuel` (no open figure read;
the fuel cycle is inside `electricity-nuclear`); `peat-fuel` (the extraction-site emissions need the IPCC Wetlands
Supplement per hectare, not read); `water-steam-condensate-return`, `water-supply-network-loss` (not products);
`water-industrial-process-treated`, `water-cooling-makeup`, `water-reclaimed-reuse`, `water-ultrapure-semiconductor`,
`water-ice` (no open treatment-energy source read; `water-surface-pumped` and `water-tap` bound them);
`water-irrigation-drip` (on-farm, #1815); `water-bottled-pet` (packaging, batch 7).

Results (IPCC AR6 GWP100 from the open build installed for DE; in brackets for CN where the site matters), kg CO2e
per unit: coal 0.94 per kWh (AR5 life cycle median 0.82), gas open cycle 0.78, oil 0.96, biomass 0.23, biogas 0.044,
gas CHP electricity 0.55 (0.56) and heat 0.027 per MJ; low-voltage grid GLO 0.50, DE 0.38, CN 0.60; LP steam 0.20
(0.31) and HP steam 0.21 (0.32) per kg; kilns 0.066 (gas) and 0.11 (coal) per MJ of fuel; district heat from a boiler
0.079 per MJ; heat pump 0.040 (0.064) per MJ; hydrogen furnace 0.092 per MJ; gasoline 0.82, bitumen 0.71, lignite 0.028,
fuelwood 0.052, pellets 0.18, biogas 0.10, biomethane 0.77, renewable jet fuel 0.67 per kg; tap water 0.19, groundwater
0.085 (0.14), surface water 0.017, RO 1.5 (2.4), thermal desalination 28 (44) per m3. Against the ranking's
order-of-magnitude intensities (not a benchmark: written from memory, section 3) more than a factor 2 apart:
`electricity-biogas` (0.044 against 0.2) and `biogas-supply` (0.10 against 0.3: DESNZ's digestion chain, leakage as
DESNZ counts it), `lignite-supply` (0.028 against 0.12: no transport, ASSUMED methane), `sustainable-aviation-fuel`
(0.67 against 2.0: waste-based UK fuel), `heat-hydrogen-furnace` (0.092 against 0.002: the open hydrogen is the
reforming mix, not electrolytic), `water-desalinated-thermal` (28 against 10: steam at full boiler burden, an upper
bound). The only open benchmarks are the AR5 medians, which the technology activities reproduce (coal and the fossil
technologies above them by the IPCC 2006 combustion factors at the AR5 efficiency).

### Batch 5: metals, ferro-alloys and steel (2026-12-13)

Of the 83 products of batch 5, **75 are new open activities** (74 activities: `copper-secondary` also covers
`copper-scrap-refined`), **2 are Atlas co-products** (`blast-furnace-slag-granulated` and `cast-steel-slag-product`,
the slag co-products of `iron-steel-1`), **5 were already covered** (`zinc-galvanising-coating` is the open `zinc`;
the four catalysts have the screening proxies of `lci/mappings.yaml`) and **1 is skipped**. Two helper activities that
no ranking row names were added so that the steel routes close (`crude-steel-dri-eaf`, `crude-steel-world`): 76 new
activities in all, in `metals-alloys.yaml`, `steel-routes.yaml` and `ferroalloys.yaml`. Per-country versions are not
written: the arc furnace routes, ferro-alloys and aluminium forming take the grid and gas of the site (ADR 0059), so an
install for a country gives that country's plant; the results below are installed for DE, CN, NO and IN.

| group | activities | method and source |
|---|---|---|
| further elements | gold, molybdenum, niobium, ferroniobium, tantalum, cadmium, ruthenium, beryllium, neodymium, dysprosium, indium, gallium, selenium, mercury, germanium, tellurium, hafnium, rhenium, zirconium, titanium sponge, electrolytic manganese, arsenic trioxide, strontium carbonate, zircon sand, secondary lead and copper, ferronickel, nickel pig iron | one row of Table S38 of Nuss and Eckelman 2014 (CC BY 4.0), as fossil CO2; ferronickel per kg of Ni from the 25 % alloy row |
| alloys, compounds, catalyst | ferrovanadium, ferromolybdenum, ferrotitanium, ferrotungsten, ferrosilicon magnesium, cobalt sulfate, vanadium pentoxide, brass, bronze, solder, copper-zinc oxide catalyst | the existing element activities by mass fraction (stoichiometry, ASSUMED grades) plus an ASSUMED melting electricity |
| iron making | `iron-ore-sinter`, `pig-iron`, `direct-reduced-iron`, `hot-briquetted-iron` | energy of the Iron and Steel BREF 2013 as read for iron-steel-1 (sinter, coke 310 and coal 170 kg per t of hot metal) with our own carbon balance (IPCC coke and coal carbon, recalled); DRI 10.5 GJ of gas per t ASSUMED |
| crude steel by route | `crude-steel-eaf`, `crude-steel-dri-eaf`, `crude-steel-world` | arc furnace 576 kWh per t (BREF Table 8.1 midpoint) at the site grid; BOF steel is the Atlas iron-steel-1; route shares 72 / 21 / 7 % of worldsteel 2023 |
| rolled and finished steel | hot-rolled coil, plate, low-alloy, rebar, wire rod, drawn wire, mesh, fasteners, cold-rolled coil, galvanised sheet, tinplate, electrical steel, tubes, forgings, castings, vessel, cast iron, tool steel, ferritic stainless | reheating, rolling, annealing and coating line energy: midpoints of the Commission's 2001 ferrous metals processing document (Tables A.3-2, A.3-4, A.3-12, A.3-17, A.3-21, B.3-1); the rest ASSUMED |
| ferro-alloys, chromite | `ferrosilicon`, `ferrochrome`, `chromite`, `silicomanganese`, `ferromanganese-high-carbon` | submerged-arc furnace: stoichiometric carbon with the carbon balance as CO2, ASSUMED electricity (ferrosilicon 8.55 kWh/kg from silicon-metal-1 x 0.75) at the site grid |
| aluminium, copper | `aluminium-secondary`, `aluminium-semis-rolled`, `aluminium-extrusion`, `copper-wire-rod`, `copper-concentrate` | remelt and forming energies ASSUMED; ingot is the Atlas aluminium-1; cathode is the existing Nuss and Eckelman copper |

Also corrected: `steel-sections` and `stainless-steel` took their reheating gas from the `natural-gas` entry, which
counts the supply chain only, so the furnace's combustion CO2 (about 0.09 kg per kg) was missing; they now take
`heat-natural-gas-furnace`.

Results (kg CO2e per kg, IPCC AR6 GWP100, open build installed for DE, CN, NO, IN): pig iron 1.78 (Nuss and Eckelman
pig iron 1.5), crude steel from scrap 0.38 / 0.52 / 0.17 / 0.64 (worldsteel 2022 scrap-EAF 0.68), from DRI 1.16 / 1.37 / 0.88 / 1.59
(worldsteel 1.37), the iron-steel-1 BF-BOF steel gives 1.70 in the world mix (worldsteel 2.33), world mix 1.39 (1.91),
hot-rolled coil 1.56, cold-rolled 1.74, galvanised 1.93, primary-ingot aluminium sheet 10.0 / 13.9 / 5.1 / 16.5,
ferrosilicon 6.8 / 8.8 / 3.9 / 10.2, ferrochrome 3.3 / 4.2 / 2.0 / 4.8, silicomanganese 3.9, ferromanganese 3.6.

Outliers (above a factor 2 against the ranking's figure; the ranking's figures were unverified, most come from Nuss and
Eckelman as published): `rhenium` 450 (ranking 100), `tantalum` 260 (100), `zircon-sand` 0.7 (0.3), `strontium-carbonate` 3.2
(1.5), `copper-secondary` 1.8 (0.5, for `copper-scrap-refined`), and lower than the ranking: `chromite` 0.02 (0.4),
`arsenic-trioxide` 0.2 (3), `selenium` 3.6 (25), `beryllium` 122 (400), `cast-iron-foundry` 0.53 (1.7), `steel-casting` 0.64
(1.9) (both at the DE grid; 0.7 and 0.9 at CN), `manganese-metal-electrolytic` 2.6 (7), `tellurium` 22 (50), `hafnium` 131 (300),
`cobalt-sulfate` 3.2 (7), `stainless-steel-ferritic` 1.55 (3.5). Against worldsteel the scrap-EAF at the German or
Norwegian grid is below 0.68 (the grid decides: India gives 0.64).

Skipped, with the reason: `barium-metal` (Nuss and Eckelman give barite, 0.2, no metal row; the metal needs an
aluminothermic or electrolytic step with no open source read).
### Batch 4: inorganic chemicals, industrial gases, refrigerants and fertilisers (2026-12-13)

Of the 87 products of batch 4, **60 are new open activities** (61 activities: the R-125 that R-410A consumes is the
one without a row), **4 were already Atlas products** (hydrochloric acid, aqua ammonia, ammonia as a refrigerant,
fluorosilicic acid), **5 were already open** (R-134a and propane as a refrigerant by existing activities; sodium
hydrosulfite, chlorine dioxide and chromium chemicals by the screening proxies `sodium-dithionite`,
`chlorine-dioxide-solution-1` and `sodium-dichromate` of `lci/mappings.yaml`) and **18 are skipped** (left
`uncovered` with `batch: 4`). The activities are in `lci/open/inorganics-gases-fertilisers.yaml`; seven of them (R-32, R-125,
sodium silicate, magnesia, copperas, calcium carbide, borax) have a technosphere entry because another estimate
consumes them. The open database has 468 activities (407 before the batch, 61 added). Every energy figure comes from
the EU BREFs LVIC-AAF and LVIC-S (2007) and the cement, lime and magnesium oxide BREF (2013), each cited with its table, or is
`ASSUMED` with its basis; process CO2 is the stoichiometry of the reaction (IPCC 2006 Vol. 3 Ch. 3 could not be read:
the IPCC site refused automated access, so no default of that chapter is used). Per-country versions: none, no product of the batch is
dominated by its grid alone (the electrolytic products, such as persulfate and fluorine for SF6, reach the country through the
site electricity of their inputs).

| group | activities | method and source |
|---|---|---|
| refrigerants and gases | R-32, R-125, R-410A, SF6, dry ice, nitrous oxide | R-32 and R-125 by fluorination of dichloromethane and tetrachloroethylene at stoichiometry, energy ASSUMED as for the existing R-134a; R-410A 50:50 by mass; SF6 from sulfur and F2 by HF electrolysis (Faraday, ASSUMED 9.5 V, 95 %); dry ice from liquid CO2 with an ASSUMED 15 % loss; N2O by the decomposition of the Atlas ammonium nitrate |
| alkalis, acids and salts | hypochlorite, bicarbonate, silicate, aluminate, polyaluminium chloride, 40 % HF, potassium carbonate, STPP, percarbonate, perborate, borax, persulfate, P2S5, sulfamic acid, natural soda ash | stoichiometry with the Atlas chlorine, caustic soda, soda ash, acids and the open entries; STPP, percarbonate, perborate and silicate raw material and energy from LVIC-S Tables 6.6 to 6.8, 7.83, 7.85, 7.55; trona soda ash 6.1 to 7.7 GJ/t (LVIC-S Table 2.1) |
| magnesium, zinc, copper, lead, iron | MgO, Mg(OH)2, MgCl2, MgSO4, ZnO, ZnSO4, CuSO4, PbO, copperas, iron oxide pigment | magnesia 6 to 12 GJ/t and the carbonate CO2 (CLM BREF); ZnO and PbO on the metals of Nuss and Eckelman with the energy of LVIC-S Tables 7.95 and 7.43; copperas 0.1 to 0.6 GJ/t and the pigment 28 GJ/t (LVIC-S Tables 7.18, 7.34) |
| fertilisers | UAN-30, MAP, SSP, TSP, ASN, UAP, UAS, coated urea, APP 10-34-0, KNO3, Ca(NO3)2, NH4HCO3, K2SO4, langbeinite, DCD | UAN from the BREF's raw material table (LVIC-AAF Table 8.12); MAP, SSP, TSP energy from LVIC-AAF Tables 7.3, 10.3, 10.4; blends of Atlas urea, ammonium nitrate and sulfate and the DAP estimate by mass with an ASSUMED mixing energy |
| other inorganic | calcium carbide, TiCl4, synthetic graphite, precipitated silica, Li2CO3 and LiOH | carbide: lime, coke, electrodes and 3000 to 3300 kWh/t (LVIC-S 7.2.3.4) with the carbon balance; precipitated silica 15 to 24 GJ/t, water glass and acid (LVIC-S Tables 5.10, 5.11); Li on the lithium of Nuss and Eckelman (7.1 kg CO2e per kg Li); TiCl4 and graphite ASSUMED energy |
| mined minerals | ground limestone, agricultural lime, anhydrite, barite, talc, diatomite, kaolin, bentonite, natural graphite | the library's crushed limestone (a quarry's electricity and diesel) as the mining proxy at an ASSUMED ore ratio plus ASSUMED milling and drying energy (the dolomite precedent); USGS Mineral Commodity Summaries as context only |

Skipped, with the reason: the four pesticide rows (herbicide, insecticide, fungicide, glyphosate: organic fine chemicals
of many routes, no open energy figure read); `manure-cattle-slurry-as-fertiliser`, `compost`, `digestate` (agricultural
residues and field emissions, belong to the agriculture batch #1815, no product route); `rare-earth-oxides` (a mixture;
the oxides of Nuss and Eckelman are per element, none mapped to a market of mixed oxides); `manganese-dioxide` (electrolytic
or chemical grade, no open energy figure read); `uranium-hexafluoride` (the conversion and enrichment chain, no open
figure read); `helium`, `neon`, `krypton`, `xenon` (co-products of natural gas and of air separation: no allocation
without an economic key, no open figure read); `heavy-water-deuterium-oxide`, `ozone` (no open energy figure read),
`refrigerant-r1234yf` (a four-step route from a chlorinated propene, no open figure read) and `sodium-borohydride`.

Results (IPCC AR6 GWP100 from the open build installed for DE; in brackets for CN where the grid matters), kg CO2e per
kg: R-32 3.0 (4.4), R-125 4.7 (7.0), R-410A 3.9 (5.7), SF6 5.0 (7.7), dry ice 0.64, N2O 2.8, hypochlorite 1.1 (1.8),
bicarbonate 0.62, silicate 0.87, aluminate 0.83 (1.2), PAC 0.64 (1.0), 40 % HF 0.37, K2CO3 0.89, MgO 1.8,
Mg(OH)2 1.3, MgCl2 1.4 (1.9), MgSO4 0.81, ZnO 2.7, ZnSO4 1.5, CuSO4 1.3, PbO 1.4, copperas 0.026, iron oxide pigment 2.2,
Li2CO3 1.3, LiOH 2.1, UAN-30 1.0, MAP 0.93, SSP 0.12, TSP 0.46, ASN 1.1, UAP 1.3, UAS 1.1, coated urea 1.2, APP 0.64, KNO3 1.3,
Ca(NO3)2 1.4, NH4HCO3 0.45, K2SO4 0.62, langbeinite 0.13, calcium carbide 3.2, DCD 7.2, TiCl4 1.5 (2.0), synthetic graphite
3.2 (4.4), precipitated silica 2.7, STPP 1.4, percarbonate 1.1 (1.4), borax 0.31, perborate 0.67, persulfate 0.94 (1.2), P2S5
2.9 (3.8), sulfamic acid 0.81, natural soda ash 0.67, ground limestone 0.035, agricultural lime 0.012, anhydrite 0.016, barite
0.053, talc 0.078, diatomite 0.44, kaolin 0.44, bentonite 0.27, natural graphite 0.28.
Against the ranking's order-of-magnitude intensities (not a benchmark: written from memory, section 3) more than a factor 2
apart: low in the open estimate: `single-superphosphate` (0.12 against 0.5) and `triple-superphosphate` (0.46 against 1.3: the
Atlas acids and the BREF's modest granulation energy), `lithium-carbonate` (1.3 against 8: the ranking's figure reads as per
kg of lithium; Nuss and Eckelman give 7.1 per kg Li, 1.3 per kg Li2CO3), `titanium-tetrachloride` (1.5 against 4.0),
`synthetic-graphite` (3.2 against 8: ASSUMED 5 kWh/kg), `ammonium-persulfate` (0.94 against 3.0), `copper-sulfate` (1.3 against
3.0: the metal of the ranking is primary), `sulfamic-acid` (0.81 against 2.0), `ammonium-polyphosphate` (0.64 against 1.8),
`borax` (0.31 against 0.8), `perborate` (0.67 against 1.5), `barite` (0.053 against 0.2), `natural-graphite` (0.28 against 0.8),
`copperas` (0.026 against 0.2: cut-off, only the crystalliser energy), `hydrofluoric-acid-solution` (0.37 against 2.0: a 40 %
solution, 0.92 per kg HF); high: `precipitated-silica` (2.7 against 0.5: the BREF's 15 to 24 GJ/t drying energy),
`magnesium-chloride` (1.4 against 0.5: the magnesia route, brines are far cheaper), `sodium-hypochlorite` (1.1 per kg of
NaOCl against 0.4: 0.15 per kg of a 15 % bleach), `kaolin` (0.44 against 0.2), `refrigerants` (R-32 3.0, R-125 4.7, R-410A
3.9 and SF6 5.0 are production footprints against the ranking's use-phase GWPs of 700 to 25000: the two are different
quantities). The R-134a, ammonia and propane rows keep the activities that exist. Open benchmarks: none exists for these products
(Fertilizers Europe's published carbon footprints of fertiliser products are not used as values; the Atlas plants they
would benchmark are in the Atlas already).

Gaps recorded, not invented: the open flow list and the AR6 method hold no flow for HFC-23 (the by-product of
HCFC-22 production), HFC-32 and HFC-125, and the crosswalk from biosphere3 holds none for SF6 (the method has the FEDEFL
factor of 24300, but no activity can emit it), so the fugitive losses of the fluorinated gases and the N2O of the medical
gas are not counted; the process emissions of these productions would need those flows and the IPCC 2006 Vol. 3 Ch. 3
defaults, which could not be read. HCFC-22 is not a product of this batch. The R-134a activity of batch 0 (`r134a-from-ethylene-chlorine-hf`)
is likewise a production lower bound.

### Batch 6: cement, concrete, lime, glass, ceramics and building materials (2026-12-13)

Of the 82 products of batch 6, **50 are covered by 48 new open activities** (aliases share one: `glass-flat` and
`glass-flat-float`, `glass-bottle-light-weight` and `glass-container`, `glass-fibre-wool` and `glass-wool`,
`glass-fibre-reinforcement` and `glass-fibre-continuous`), **2 are covered by activities that already existed**
(`concrete-ready-mix` by `concrete`, the C25/30 mix of `metals-minerals.yaml`; `aggregates-crushed-stone` by
`limestone`), **none was an Atlas product** (the Atlas has the clinker and the quicklime, `cement-clinker-1` and
`lime-1`, and both are consumed here), and **30 are skipped** (left `uncovered` with `batch: 6`). The open database
has 455 activities (407 before). Three new files: `cement-concrete.yaml`, `glass.yaml`, `building-products.yaml`; 15 new
technosphere entries in `lci/mappings.yaml` name the products that other activities consume.

| group | activities (`lci/open`) | method and source |
|---|---|---|
| constituents | `aggregates-sand-gravel`, `gypsum-natural` (0.5 of the open crushed limestone quarry, ASSUMED), `fly-ash`, `slag-ggbs`, `silica-fume` (cut-off by-products with ASSUMED handling, drying, grinding and haul), `metakaolin-calcined-clay` (clay by stoichiometry, ASSUMED kiln gas) | own work, ASSUMED energies |
| cement and lime | `cement-cem-i`, `-cem-ii-a-ll`, `-cem-iii-a`, `-fly-ash-blended`, `-white`, `-calcium-aluminate`, `dolomitic-lime` | the library's clinker (cement-clinker-1, product:CLK, a dataset input) with gypsum, limestone, slag or fly ash in ASSUMED shares inside the EN 197-1 ranges, ASSUMED grinding electricity (CLM BREF: 90 to 150 kWh per tonne for the whole plant); white and aluminate cement and dolime by stoichiometry of the carbonates (IPCC 2006 Vol 3 Ch 2 factors are the same numbers) with ASSUMED kiln gas (CLM BREF Table 2.23 for lime) |
| concrete and cement products | `concrete-lean` (C8/10), `-c30-37`, `-high-strength` (C50/60), `-precast-element`, `shotcrete`, `mortar-cement`, `screed-cement`, `grout-cementitious`, `aerated-concrete-block`, `brick-calcium-silicate` | ASSUMED mix designs of the usual order per strength class, the open cement and aggregates, tap water, ASSUMED batching electricity and hauls (cement 100 km, aggregate 30 km); autoclave steam and lime-1 quicklime for the autoclaved products |
| glass | `glass-flat-float`, `-solar-low-iron`, `-flat-tempered`, `glass-container`, `-tableware`, `-wool`, `stone-wool`, `insulation-mineral-wool`, `glass-fibre-continuous`, `glass-borosilicate`, `-pharma-tubing`, `glass-cullet-recycled`, `soda-lime-glass-batch` | batch by stoichiometry of an ASSUMED oxide composition (the Atlas soda ash, dolomite, limestone, quartz, boric acid), carbonate CO2 from molar masses, melting energy: midpoint of the EU Glass BREF Table 4.43 range of the sector as kiln gas, cullet rates from its Section 3.2.3, ASSUMED electricity |
| ceramics and gypsum | `brick-clay-fired`, `roof-tile-clay`, `ceramic-tile`, `sanitaryware-ceramic`, `refractory-bricks`, `plaster-gypsum`, `plasterboard` | EU Ceramics BREF Table 1.2 sector energy (GJ per tonne, 2003; ASSUMED 92 % kiln gas, 8 % electricity), ASSUMED clay bodies and carbonate CO2; gypsum by stoichiometry of the dehydration with ASSUMED gas |
| asphalt, roofing, insulation | `asphalt-mixture`, `-warm`, `bitumen-emulsion`, `bitumen-roofing-membrane`, `insulation-cellulose` | ASSUMED mixes, a heating balance for the drum dryer, the open bitumen (residual fuel oil chain); recovered paper burden-free (cut-off) |

Skipped, with the reason: `steel-structural-fabricated`, `rebar-epoxy-coated`, `cast-iron-pipe`, `copper-pipe`,
`aluminium-window-frame` (metals and steel are batch 5, written in parallel; the forming and coating of each needs its
own source); `paint-water-based`, `paint-solvent-based`, `varnish-coating-powder`, `adhesive-polyurethane`,
`adhesive-acrylic-dispersion`, `adhesive-epoxy`, `sealant-silicone`, `pvc-pipe`, `pe-pipe`, `pvc-window-profile`,
`insulation-eps`, `insulation-xps`, `insulation-pur-foam`, `carbon-fibre` (formulated products and polymer articles
that need the polymers and resins of batch 7 and a source for the converting); `cement-board-fibre`,
`cement-fibre-pipe` (a fibre input the library does not have); `marble-granite-slab`, `stone-natural-dimension`
(no open sawing and quarrying figure read); `insulation-wood-fibre` (no defensible refining energy); `glass-flat-laminated`
(no PVB interlayer), `glass-display-lcd`, `glass-optical-fibre`, `glass-ceramic`, `glass-vial-pharma`, `enamel-frit`
(no open converting or melting source read; the chains are not the soda-lime melts of the BREF).

Results (IPCC AR6 GWP100 from the open build installed for DE), kg CO2e per kg unless stated: CEM I 0.87, CEM II/A-LL
0.74, CEM III/A 0.47, fly ash blended 0.58, white cement 0.84, calcium aluminate 0.74, dolomitic lime 1.24, calcined
clay 0.23, GGBS 0.065, fly ash 0.014, sand and gravel 0.0023; concrete per m3: lean 128, C30/37 269, C50/60 412, precast
389, shotcrete 491 (about 0.05 to 0.21 per kg at 2.3 to 2.4 t per m3); mortar 0.125, screed 0.11, grout 0.31, aerated
concrete 0.37, calcium silicate brick 0.15; float glass 0.85, tempered 1.08, low-iron 0.96, container 0.57, tableware 0.83,
glass wool 0.77, stone wool 0.93, mineral wool 0.85, continuous fibre 1.23, borosilicate 1.31, tubing 1.65, cullet 0.044;
brick and roof tile 0.18, tile 0.41, sanitaryware 1.51, refractory 0.40; plaster 0.12, plasterboard 0.29; asphalt 0.068
(warm 0.064), emulsion 0.43, roofing membrane 0.45, cellulose insulation 0.090. The clinker is the partial result of
`cement-clinker-1` (a concept-stage kiln with coal at 3.1 GJ per tonne), so the cements are as good as that kiln.
Benchmarks: the GCCA global average of CO2 per tonne of cementitious product (about 0.56 for 2020 as the Transition
Pathway Initiative quotes it, 0.63 in the older GNR report; the GCCA pages could not be fetched, so these are second-hand
and not values of the library) lies between CEM III/A and CEM II/A-LL here, as a mix of CEM I, II and slag cements should.
EPD programme averages were not read. Against the ranking's order-of-magnitude intensities (written from memory, section
3, not a benchmark) more than a factor 2 apart: `refractory-bricks` (0.40 against 1.5: fireclay only; magnesia and chrome
bricks need sintered magnesia, not covered), `insulation-cellulose` (0.09 against 0.3: recovered paper at cut-off, no
biogenic credit), `glass-cullet-recycled` (0.044 against 0.15: cut-off, treatment and haul only), `gypsum-natural`
(0.0023 against 0.03: a quarry proxy; the ranking figure is likely an FGD-gypsum or processed value), `silica-fume`
(0.050 against 0.02: the ASSUMED 300 km haul), `ceramic-tile` (0.41 against 0.8, 1.97x: the 2003 sector energy at
92 % gas), and `glass-fibre-continuous` (1.23 against 2.5, 2.03x: melting only, no sizing or winding). The glass wool
and roofing membrane results are lower bounds (binder, polyester carrier not counted). Sanitaryware at 21.9 GJ per
tonne is the BREF sector average including rejects and is 1.3 times the ranking figure.

### Batch 9: wood, paper, pulp, fibres and textiles (2026-12-13)

Of the 45 products of batch 9, **28 are new open activities** (30 activities with the two intermediates `resin-urea-formaldehyde` and `textile-wet-processing-synthetic`), **1 is an Atlas product** (`pulp-chemical-kraft-bleached`, `processes/kraft-pulp-1`; paper and board take its market pulp through the entry `kraft-pulp-bleached`) and **16 are skipped** (left `uncovered` with `batch: 9`). Files: `wood-products.yaml`, `pulp-paper.yaml`, `fibres-textiles.yaml`; the open database has 604 activities. Biogenic CO2 of wood and fibre is not a flow (convention of the open background); land use and land-use change are excluded (#1816).

| group | activities | method and source |
|---|---|---|
| wood | `wood-roundwood-industrial`, `sawnwood`, `plywood`, `glulam-clt-engineered-timber` | machine diesel 1.7 L per m3 (Skogforsk 2006 survey, one figure, found by search and not re-read in the report) plus ASSUMED haul; sawnwood, plywood, glulam yields and energy ASSUMED |
| panels | `particleboard`, `fibreboard-mdf`, `oriented-strand-board`, `resin-urea-formaldehyde` | EU Wood-based Panels BREF (2016) Table 3.2 site-level power and heat per m3 (midpoints), Table 1.1 densities, Table 3.1 composition; heat 80 % wood-residue boiler (ASSUMED); UF resin solids as batch 3's 65 wt% UF solution from Atlas urea-1 and formaldehyde-1 (#1849); pMDI of OSB not modelled (UF stand-in) |
| pulp | `pulp-mechanical`, `pulp-recycled-recovered-paper`, `pulp-dissolving`, `paper-recovered-collection` | EU Pulp, Paper and Board BREF (2015) Table 2.9 note 8 (TMP) and Table 6.1 (stock preparation); recovered paper burden-free with ASSUMED collection (cut-off); dissolving pulp as 1.35 times Atlas kraft pulp (ASSUMED) |
| paper and board | `paper-newsprint`, `-uncoated-woodfree`, `-coated`, `-printing-writing`, `-specialty`, `-tissue`, `-kraft-sack`, `paperboard-containerboard`, `-folding-boxboard`, `cardboard-recycled`, `corrugated-board-box` | BREF Tables 2.9, 5.17 and 6.25 midpoints of power and heat per tonne; furnish ASSUMED; heat 50 % biomass boiler, 50 % site steam (ASSUMED) |
| fibres and fabrics | `polyester-fibre`, `nylon-fibre`, `acrylic-fibre`, `viscose-fibre`, `polyester-fabric`, `nonwoven-polypropylene`, `textile-wet-processing-synthetic` | Atlas pet-1, polyamide-6-1, acrylonitrile-1, polypropylene-1 plus ASSUMED spinning and forming electricity; viscose recipe ASSUMED; wet processing from the 2003 EU Textiles BREF (3.5 to 17 kWh per kg, electricity 1.5 to 6) |

Skipped, with the reason: `cotton-lint`, `cotton-fabric`, `wool-greasy`, `leather-bovine`, `jute-fibre`, `flax-linen-fibre`, `bamboo-products` (agricultural fibres: land use and farm inputs belong to batch 8 and #1815, #1816; cotton fabric needs cotton lint); `pulp-chemical-kraft-unbleached`, `pulp-semi-chemical` (no open energy and chemical figure read; the Atlas kraft pulp is bleached); `black-liquor-kraft`, `kraft-lignin`, `tall-oil-pitch` (co-products of kraft pulping: allocation belongs with kraft-pulp-1); `timber-treated`, `paper-labels-self-adhesive`, `paperboard-cartonboard-liquid-packaging`, `carpet-synthetic` (preservative, adhesive, polyethylene and backing chains without a source or a batch 7 product on main).

Results (IPCC AR6 GWP100, kg CO2e per kg, open build installed for DE; CN in brackets): roundwood 0.019, sawnwood 0.083 (0.107), plywood 0.28, particleboard 0.31 (0.41), MDF 0.55 (0.77), OSB 0.19 (0.26), mechanical pulp 1.06 (1.68), recycled pulp 0.24 (0.38), newsprint 0.91, printing and writing paper 0.81, tissue 0.98, containerboard 0.42, folding boxboard 1.19, corrugated board 0.61, polyester fibre 2.07, nylon fibre 6.41, acrylic fibre 3.59, viscose fibre 3.86, polyester fabric 5.65, nonwoven PP 1.62. Outliers above 2x against the ranking figure (all lower): `sawnwood` 0.083 against 0.2 (2.4x), `oriented-strand-board` 0.19 against 0.5 (2.6x, no pMDI chain), `paper-tissue` 0.98 against 2.3 (2.4x), `polyester-fibre` 2.07 against 4.5 (2.2x; the Atlas PET is a concept process), `pulp-dissolving` 0.42 against 1.8 (4.3x). The low paper and pulp values trace to the Atlas kraft-pulp-1, whose fossil CO2 is the lime-kiln gas only (0.31 kg per kg of dissolving pulp divided by 1.35, against 0.9 in the ranking): an open question of the cut-off treatment of the black-liquor power and of biogenic carbon.

With #1849 (2026-12-17; open build for DE, the figures before and after from the same core) the UF resin solids are
batch 3's 65 wt% UF solution counted by its solids, which carries the steam and power of the resin reaction that the
inline monomers left out, at a formaldehyde to urea ratio of 1.15 (1.1 before): UF resin 1.10 to 1.26 (+14.5 %), plywood 0.287 to 0.299, particleboard 0.320 to 0.331, MDF 0.560 to
0.576, OSB 0.196 to 0.200, glulam 0.128 to 0.130. The results above are those of 2026-12-13. `urea-prilled` and
`formalin-50`, the two batch 9 entries of `lci/mappings.yaml` that only the inline UF resin used, were removed.

### Batch 2: transport services and waste treatment (2026-12-13)

Of the 74 products of batch 2, **43 are new open activities** (`lci/open/transport.yaml`, 26 activities;
`lci/open/waste-screening.yaml`, 17), **4 are covered by an existing open activity** (`incineration-c90`,
`inert-waste-landfill` for three) and **27 are skipped** (left `uncovered` with `batch: 2`). No product was an Atlas product:
`waste-incineration-1` makes net electricity and heat from a burden-free waste (cut-off), not the treatment service.
The open database has 450 activities (407 before). A new unit, `person kilometer`, was added to the open-activity
schema and to the openLCA unit table for the passenger activities.

| group | activities | method and source |
|---|---|---|
| road freight | `lorry-articulated-over-33t`, `lorry-rigid-over-17t`, `lorry-articulated-tanker-empty-return`, `lorry-refrigerated`, `van-freight-diesel` | DESNZ 2026 (OGL v3.0) direct CO2, CH4, N2O per tonne-km; diesel (with its well-to-tank) as an input at the CO2 of the fuel; tanker = the 50 % laden row (full out, empty back, ASSUMED) |
| sea and air freight | `container-ship-freight`, crude, products, chemical, LNG tankers, `roro-ferry-freight`, `ropax-ferry-freight`, `reefer-ship-freight`, `air-freight-long-haul`, `air-freight-short-haul` | DESNZ 2026 fleet averages plus its well-to-tank (CO2e as fossil CO2); aircraft without radiative forcing |
| rail, barge | `rail-freight-diesel`, `inland-barge-freight`, `rail-freight-electric` | US EPA GHG Emission Factors Hub 2025 Table 8 (public domain) with the diesel input; barge = the US waterborne average (ASSUMED proxy); electric rail 0.14 MJ per tonne-km (Europe's Rail JU 2025, single fact) on the site's high-voltage grid |
| passenger | `passenger-car-average`, `passenger-car-electric`, `passenger-bus-local`, `passenger-rail-national`, `passenger-air-long-haul`, `-short-haul`, `passenger-ferry`, `passenger-motorcycle` | DESNZ 2026 per passenger-km; cars and motorcycles per vehicle-km at an ASSUMED occupancy of 1.6 and 1.1; the battery electric car is DESNZ's 0.204 kWh per km on the site's low-voltage grid |
| landfill | `msw-landfill`, `food-waste-landfill`, `wood-waste-landfill`, `plastic-waste-landfill`, `textile-waste-landfill` | EPA hub Table 9 (WARM) split into transport and equipment (fossil CO2) and the methane of decomposition (AR4 GWP 25, non-fossil methane); textiles from DESNZ 2026 |
| incineration, composting | `msw-incineration`, `plastic-waste-incineration`, `wood-waste-incineration`, `food-waste-incineration`, `tyre-waste-combustion`, `biowaste-composting` | EPA hub Table 9 combusted and composted factors; energy recovery follows the cut-off rule: no credit, recovered energy burden-free (the hub excludes the credit) |
| recycling (burden only) | `plastic-waste-recycling-sorting`, `paper-waste-recycling-sorting`, `glass-cullet-sorting`, `construction-waste-recycling` | EPA hub Table 9 recycled factors (collection and sorting); no avoided-material credit |
| venting, burning | `methane-venting`, `agricultural-residue-open-burning` | mass balance; IPCC 2006 Vol. 4 Table 2.5 factors (2.7 g CH4, 0.07 g N2O per kg dry matter), ASSUMED, entered from memory, not re-read |

Electric rail and the battery electric car take the site's grid through the `electricity-high-voltage` and
`electricity-low-voltage` entries (`location: site`), so one `GLO` activity reaches any country; no per-country copies were
written. Vehicles, ships, rolling stock and infrastructure are not counted (stated in each activity).

The IPCC 2006 and 2019 Refinement Vol. 5 chapters could not be read (the IPCC site returns HTTP 403 to automated
access), so no first-order-decay landfill model with DOC, DOCf, MCF and oxidation, and no IPCC fossil carbon fractions,
was built: the EPA hub's typical-practice factors stand in, and the activities say so. `ASSUMED`: occupancies, the tanker
empty return, the barge proxy, the agricultural residue burning factors, `plastic-waste-landfill` as transport only.

Skipped, with the reason: `waste-municipal-landfill-no-recovery` (the hub gives only typical practice, the IPCC chapter was
not readable); `waste-manure-storage`, `waste-municipal-open-dump-burning` (IPCC Vol. 4 and 5 factors, not readable);
`waste-nitrous-oxide-abatement`, `waste-co2-capture-storage` (avoided or negative burden, not a cut-off treatment);
`freight-last-mile-van` (no load factor source), `freight-cryogenic-lorry`, `freight-pressurised-gas-trailer` (payload
fractions not sourced), `freight-pipeline-gas`, `-oil`, `-products` (no open energy-per-tonne-km figure read),
`freight-tank-wagon-chemicals` (no empty-return figure for rail); `waste-weee-treatment`,
`waste-battery-lithium-ion-recycling`, `waste-battery-lead-acid-recycling`, `waste-plastic-recycling-chemical`,
`waste-hazardous-solvent-recovery`, `waste-oil-used-regeneration`, `waste-hazardous-cement-kiln`,
`waste-sewage-sludge-incineration`, `-agriculture`, `-anaerobic-digestion` (no open process-energy or emission figure read);
`waste-metal-scrap-collection` (metals, batch 5), `waste-tailings-mining`, `waste-slag-treatment`,
`waste-red-mud-disposal`, `waste-phosphogypsum-stack` (storage or utilisation, no open emission figure; the stack proxy
of `lci/mappings.yaml` exists for phosphogypsum).

Results (IPCC AR6 GWP100 from the open build, GLO; the electric ones for DE), kg CO2e per unit: articulated lorry over 33 t
0.097, rigid over 17 t 0.21, tanker lorry 0.12, refrigerated lorry 0.15, van 0.79, container ship 0.020, crude tanker 0.0056,
products tanker 0.011, chemical tanker 0.013, LNG 0.014, roro 0.063, RoPax ferry 0.46, reefer ship 0.016, air freight long
0.67 and short 0.96, diesel rail 0.018, barge 0.066, electric rail 0.014 per tkm; car 0.13, battery car 0.048 (DE), bus
0.13, rail 0.040, air long 0.12 and short 0.098, ferry 0.14, motorcycle 0.13 per pkm; landfill of MSW 0.69, food 0.81,
wood 0.20, plastic 0.022, textiles 0.50; incineration of MSW 0.47, plastic 2.6, wood 0.055, food 0.055, tyres 2.4;
composting 0.14; sorting for recycling: plastic 0.24, paper 0.077, glass 0.055, concrete 0.011; methane venting 29.8;
agricultural residue burning 0.092 per kg.

Benchmarks (US EPA hub Table 8 and 10, public domain, tank-to-wheel only, converted: 1 short ton-mile = 1.46 tonne-km): US
trucks 0.127 per tonne-km (the DESNZ UK average HGV 0.104 plus its well-to-tank 0.024: agree), aircraft 0.74 (DESNZ air
freight 0.53 plus 0.14), car 0.185 per vehicle-km (DESNZ 0.165 + 0.044), bus 0.041 per passenger-km. DESNZ household
residual waste landfill 0.50 against 0.69 of the EPA MSW factor, food waste 0.70 against 0.81.

Outliers above a factor 2 against the ranking's order-of-magnitude intensities (not a benchmark, section 3):
`freight-ferry` (0.46 against 0.1: DESNZ puts the whole RoPax vessel's fuel on the freight), `freight-ro-ro-sea` (0.063
against 0.03), `waste-tyres-treatment` (2.4 against 0.6: the hub's fossil carbon of burnt tyres; the ranking assumed a
credit), `waste-agricultural-residue-burning` (0.092 against 0.4: the ranking counted CO2, biogenic here; ASSUMED
factors), `waste-municipal-composting` (0.14 against 0.05), `waste-glass-recycling` (0.055 against 0.02),
`waste-wood-landfill` (0.20 against 0.5), `waste-plastic-landfill` (0.022 against 0.05), `waste-paper-recycling` (a burden
of 0.077 against a net credit of -0.2: cut-off has no credit). Against EPA/DESNZ: the DESNZ local bus 0.125 per
passenger-km is 3 times the US EPA bus (UK occupancy), `inland-barge-freight` is an upper proxy, and the hub's landfill of
inert materials (0.022 per kg) is 17 times DESNZ's 0.00127 used by `inert-waste-landfill`.


### Batch 3: organic chemicals, monomers, rubbers, resins, surfactants and fermentation products (2026-12-13)

Of the 84 products of batch 3, **78 are covered**: **75 by new open activities** (`lci/open/chemicals-organics-b3.yaml`,
one per product, no aliases), **2 were Atlas products** (`fatty-acid-methyl-ester` is the `biodiesel` of `biodiesel-1`;
`propane-dehydrogenation-propylene` is `propylene-pdh-1`) and **1 already had an entry** (`white-mineral-oil`, the
proxy of `lube-base-oils-1`). Six entries of `lci/mappings.yaml` were added for the products that another activity of
the file consumes (`melamine`, `isoprene`, `fatty-alcohols-c12-c18`, `sorbitol`, `carbon-black`,
`styrene-butadiene-rubber`); nothing else of the vocabulary changed and no registry entry was added (the activities are
standalone screening products, as those of batches 1 and 6). The open build now holds 530 activities.

| group | activities | method |
|---|---|---|
| intermediates and solvents | cyclohexane, cyclohexanol, DME, ETBE, MIBK, n-butyl and isopropyl acetate, glycol ethers (EGBE, mixed), GBL, DMSO, benzaldehyde, DMC, ethylene and propylene carbonate, DPC, chloroform, CCl4, TCE, aromatic solvent naphtha, methacrylic acid, MDA, DMT | the main route's stoichiometry (atom-balanced in the generator) from Atlas products and entries; yield and the burnt loss as fossil CO2 by the carbon balance where a selectivity is assumed |
| plasticisers, polyols, resins | DOTP, DEHP, polyether and polyester polyols, silicone oil, epoxy, PF, UF (65 % and UFC 85), MF, alkyd, acrylic and PVAc dispersions, hydrocarbon resin, melamine | route stoichiometry; ASSUMED recipes where the product is a mixture (stated in the row) |
| rubbers and carbon black | emulsion SBR, NBR, butyl, EPDM, polyisoprene, polyisobutylene, chloroprene, isoprene (Prins), carbon black, tyre compound | monomer shares and yield ASSUMED; carbon black by the carbon balance of an ASSUMED oil yield (tail-gas CO2); natural rubber replaced by synthetic in the tyre compound |
| oleochemicals and surfactants | fatty alcohols, lauric acid, soap, alcohol ethoxylate, SLES, LAS, crude glycerine | refined soybean oil as the proxy of the lauric and palm oils (land-use change excluded, as in `soybean-oil-refined`); ethoxylation and sulfation by stoichiometry |
| fermentation and sugars | starch, HFCS, sorbitol, lysine, MSG, citric acid, threonine, tryptophan, gluconic acid, xanthan, vitamin C | glucose of `glucose-corn-wet-milling`; the yield per kg of glucose and the energy ASSUMED; fermentation CO2 and biomass are biogenic and not counted |
| cellulose derivatives, pulping by-products | cellulose acetate, nitrocellulose, CMC, methyl cellulose, tall oil, turpentine, lignosulfonate, recovered glycol | the cellulose of `kraft-pulp-1` as a proxy for dissolving pulp; the by-products of pulping and the spent glycol at cut-off (collection and processing only) |

All electricity and steam figures are ASSUMED (the BREF on large volume organic chemicals was not read in this pass) and
each row states the unit operations it stands for; no co-product credit is taken (HCl, glycerol, salts, the second
product of a shared plant), so chlorinations and alkoxylations are high for their products.

Skipped, with the reason: `natural-rubber` (a plantation crop; no open per-kg figure read, belongs with batch 8's land-use
decisions); `vitamin-e` (the isophytol and trimethylhydroquinone chains have no open source and no Atlas intermediate);
`vanillin` (the guaiacol or lignin routes have no Atlas feed and no open source); `rosin-gum` (pine tapping, forestry);
`cyclopentane` (no resolved cyclopentane feed: the NGL of `natural-gas-processing-1` holds ethane and
propane only, the naphtha has no resolved C5 fraction).

Results (IPCC AR6 GWP100 from the open build installed for DE; in brackets CN, where it differs by more than 30 %), kg
CO2e per kg: solvents and intermediates 1.0 to 2.8 (cyclohexane 1.46, DME 1.04, ETBE 2.1, MIBK 2.4, EGBE 2.7, DMC 1.3,
chloroform 1.27, TCE 1.7, MAA 2.8, MDA 2.7); melamine 5.5; plasticisers 1.7 (DOTP) and 1.9 (DEHP); silicone oil 5.2;
resins 0.8 (UF 65 %) to 3.6 (MF); SBR 3.4, NBR 3.5, butyl 3.2, EPDM 2.7, polyisoprene 5.2, chloroprene 3.6, carbon black
3.2, tyre compound 2.5; starch 0.56, HFCS 1.2, sorbitol 1.3 (1.9), lysine 4.2 (6.3), MSG 3.9 (6.0), citric acid 3.1 (4.5),
tryptophan 10.7 (16.2), vitamin C 6.9 (10.6); fatty alcohols 1.25, lauric acid 1.09, soap 0.81, LAS 1.48, SLES 1.52,
ethoxylate 1.95; cellulose acetate 2.7, CMC 1.7, methyl cellulose 2.7; tall oil 0.17, turpentine 0.07, lignosulfonate 0.57.
There is no open benchmark for any of these products (the Plastics Europe and Cefic eco-profiles are not read as values),
so the comparison is with the ranking's rounded intensities, written from memory (section 3). More than a factor 2 apart:
`polyester-polyol` (12.3 against 3.5: the adipic acid of `adipic-acid-1`, 0.82 kg per kg, carries about 15 kg CO2e per kg
in the Atlas dataset, an open question about that process), `isoprene` (4.0 against 1.7: the on-purpose Prins route, an
upper bound for the cracker's by-product isoprene), `turpentine` (0.07 against 1.0) and `monoethylene-glycol-recycled`
(0.23 against 1.0) and `tall-oil-crude` (0.17 against 0.3, within 2x): by-products at cut-off carry only their processing,
`fatty-alcohols` (1.25 against 3.0), `lauric-acid` (1.09 against 2.5), `alkyd-resin` (1.10 against 3.0), `vitamin-c` (6.9
against 15) and the oleochemical glycerine (0.49 against 1.0): refined soybean oil without land-use change as the oil,
`diphenyl-carbonate` (1.64 against 4.0), `acrylic-polymer-dispersion` and `polyvinyl-acetate-emulsion` (1.2 and 1.0 against
3.0 and 2.5: counted per kg of a 50 % dispersion, so 2.5 and 2.0 per kg of solids), `carboxymethylcellulose` (1.7 against
3.5). The activities that consume `ethylene-oxide-1` (ethylene carbonate, ethoxylate, SLES) and `vinyl-acetate-1` come out
lower at CN than at DE, which is not the site dependence of the other activities (cause not investigated here; both Atlas
plants export steam); it is left to those processes.

### Batch 7: plastics, polymers and conversion (2026-12-13)

Of the 51 products of batch 7, **42 are new open activities** (43 activities with the helper `polyether-polyol`, which
the foams and TPU consume), **0 were Atlas products** (the base polymers PE, PP, PS, PVC, PET, PA, PC are already
Atlas processes and are inputs here, never duplicated) and **9 are skipped** (left `uncovered` with `batch: 7`):
PTFE, PVDF, PPS, polyimide, PEEK, polysulfone and liquid crystal polymer (specialty polymers with no open energy or
route figure and no Atlas monomer plant; the fluoropolymers need chlorodifluoromethane, the others multi-step
aromatics), the PVC heat stabiliser and the nucleating additive (unspecified chemistry). The rubbers, UF, alkyd and
liquid epoxy, phenol-formaldehyde and melamine-formaldehyde resins of the polymer family are rows of batch 3, written
in parallel; the epoxy, phenolic and melamine activities here first built their resin inline. Since #1849 the cured
epoxy and the melamine laminate take batch 3's resin activities as inputs (`epoxy-resin-liquid`,
`melamine-formaldehyde-resin`), so that each of those resins is modelled once. The phenolic moulding compound keeps its
inline novolac (formaldehyde to phenol about 0.8): batch 3's phenol formaldehyde resin is a resol (ratio 1.5, about 20 %
less phenol and 50 % more formaldehyde per kg), a different product, and the library has no novolac activity. The open database has 498 activities (455 before). Files: `lci/open/polymers.yaml` (29),
`plastics-conversion.yaml` (14); 33 technosphere entries in `lci/mappings.yaml` (30 Atlas monomer and polymer plants
with ids ending `-atlas`, so that no Atlas process exchange is relinked by its chemical slug, and 3 open activities).
Since #1849, `epichlorohydrin-atlas` and `urea-atlas` had no consumer left and were removed from `lci/mappings.yaml`;
`epoxy-resin-liquid` and `melamine-formaldehyde-resin` were added.

| group | activities | method and source |
|---|---|---|
| commodity and engineering polymers | ABS, SAN, EPS beads, EVA, PE wax, EVOH, PBT, PBAT, PLA, POM, PHA, thermoplastic starch, SBS, TPO | the library's monomer plants by stoichiometry or an ASSUMED recipe; polymerisation energy from the EU Polymers BREF (Tables 3.10, 3.11, 4.10, 4.12, 4.14, 7.3: EPS 1.8 GJ, GPPS 1.08, HIPS 1.48, EVA 1250 kWh per tonne, ESBR steam and power), else ASSUMED |
| polyurethanes | polyether polyol, flexible foam (TDI), rigid foam (polymeric MDI, pentane), TPU | ASSUMED recipes, CO2 of the water-isocyanate reaction as fossil CO2, foaming energy DOE Table 3-2 |
| resins | cured epoxy, unsaturated polyester, melamine laminate, phenolic moulding compound, silicone rubber | batch 3's liquid epoxy and melamine formaldehyde resins plus ASSUMED hardener, paper and conversion energy (#1849); inline stoichiometry from phenol and formalin (novolac, with wood flour), maleic and phthalic anhydride and glycol (BREF Table 6.6 energy) and chlorosilane |
| plasticisers, additives | DINP, ATBC citrate, TBBPA, ATH, white masterbatch | stoichiometry from phthalic anhydride, butanol, bromine (HBr recycled), aluminium hydroxide, TiO2; ASSUMED energies |
| conversion | injection moulding, blown film, bag, extruded profile, blow moulding, thermoforming, BOPP and PET film, PET fibre, PVC flooring | polymer plus the on-site energy per lb of resin of the US DOE bandwidth study (Table 3-2, public domain), split ASSUMED 60 % electricity, 40 % gas heat, with an ASSUMED yield |
| recycled pellets | HDPE, LDPE, PP, PET | burden-free bales (cut-off, ADR 0056), ASSUMED sorting and washing energy, DOE sheet-extrusion energy; PET from the library's washed flake |

The Plastics Europe eco-profiles and other licensed results were not used as values. Results (AR6 GWP100, kg CO2e per
kg, open build for DE): ABS 2.44, SAN 2.34, EPS beads 2.16, EPS foam 2.68, EVA 2.54, PE wax 2.38, EVOH 4.38, PBT 1.77,
PBAT 6.68, PLA 4.03, POM 1.35, PHA 5.87, starch 0.88, SBS 2.79, TPO 1.67; polyol 2.98, flexible foam 2.99, rigid foam
2.76, TPU 2.55; epoxy 3.52, UP resin 2.70, melamine laminate 1.89, phenolic compound 0.83, silicone rubber 4.46; DINP
1.81, ATBC 2.86, TBBPA 2.30, ATH 0.65, masterbatch 3.35; injection part 2.59, PE film 2.81, bag 2.95, profile 2.27,
bottle 3.00, tray 3.07, BOPP 2.40, PET film 2.99, PET fibre 2.32, PVC flooring 1.30; recycled HDPE, LDPE, PP 0.51, PET
0.61. Against the ranking's from-memory intensities (not a benchmark) six are off by more than a factor 2: PLA (4.0
against 1.8: the ranking's value is probably a biogenic-credit figure), PBT (1.8 against 4.0), POM (1.35 against 4.0),
phenolic compound (0.83 against 3.0: wood flour and the allocated phenol), TBBPA (2.3 against 5.0: HBr recycled) and PVC
flooring (1.3 against 2.8: 40 % limestone filler). The energies of the conversion steps are US averages including base
load, which makes the conversion of a kg of plastic 1 to 1.5 kg CO2e on a grid of 0.4 to 0.5 kg per kWh.
The results above are those of 2026-12-13. With #1849 (2026-12-17; open build for DE, the figures before and after
from the same core): epoxy 3.69 to 3.70 (+0.3 %; the old inline recipe counted the caustic twice: the `sodium-hydroxide`
entry is on a NaOH basis, and the recipe divided the NaOH by 0.5 for the solution), melamine laminate 1.94 to 1.85
(-5.1 %); the phenolic compound is unchanged at 0.86.

### Batch 8, first part: arable crops per country (2026-12-31, #1815)

Of the 98 products of batch 8, **8 are new open activities** in **48 crop and country versions** (`lci/open/crops.yaml`,
generated by `scripts/open_crops.py` from `lci/open/sources/crops-factors.yaml` and `crops-2018-extract.csv`): wheat (9
countries), barley (7), paddy rice, soybeans and rapeseed (6 each), potatoes and sugar beet (5 each) and sugar cane (4). Each country has an
id of its own (`wheat-grain-fr`): several locations of one id need a technosphere entry that follows the site. One entry was
appended to `lci/mappings.yaml`: `triple-superphosphate`, a phosphate fertiliser without nitrogen, which no entry supplied.

| item | method and source |
|---|---|
| yield | FAOSTAT (CC BY 4.0), mean of 2017 to 2019 |
| N, P2O5, K2O | rates per crop and country around 2018, Ludemann et al. 2022 (CC0); `other cereals` stands for barley and `roots/tubers` for potatoes |
| products | N as urea (share from FAOSTAT where reported, else ASSUMED) and ammonium nitrate, P2O5 as triple superphosphate, K2O as potassium chloride (ASSUMED) |
| field N2O, direct and indirect | the IPCC 2006 Tier 1 factors as FAOSTAT applies them, on fertiliser and crop residue nitrogen; Argonne 2025 for rapeseed residues, ASSUMED for beet and cane |
| paddy CH4 | FAOSTAT Tier 1 emission over harvested area |
| CO2 of urea and lime | IPCC factors as stated by Menegat et al. 2022 and Pereira et al. 2025; lime rates for Brazil only |
| field diesel | Paris et al. 2022 (EU averages), Argonne 2025 (US wheat, Canadian canola), Pereira et al. 2025 (Brazil), Nguyen et al. 2019 (rice); elsewhere ASSUMED the same |
| drying, irrigation | drying where a figure was read; pumping for rice, wheat in India and China and cane in India from blue water, 0.81 kWh per m3 in India, ASSUMED 0.4 elsewhere |

**Direct land-use change** is a component of its own since 2027-01-01 (#1816, next section); the results below are without it. The whole burden goes to the main crop and straw is burden-free;
no allocation rule was added. Manure, seed, pesticides, residue burning, soil carbon and machinery are not counted, so the
results are low by these. Electricity follows the site the database is installed for, not the crop's country.

Not reachable, left **OPEN**: the IPCC guidelines (the site refuses automated access, so the factors come from the publications
above), the USDA and USDA ERS pages and a Swedish potato study (HTTP 403), EUR-Lex (no content returned to an automated client) and the JRC
biofuel input data report (service unavailable on that day). Qin et al. 2024 (Nature Communications 15: 3084), global
irrigation energy, is **retracted** (note of 2026-09-22) and was not used.

Skipped, with the reason: `sunflower-seed`, `sorghum`, `oats`, `rye`, `millet` (the fertiliser survey reports them only inside groups they do
not lead); `straw-cereal` (burden-free here); `soybean-meal`, `flour-wheat`, `corn-starch`, sugar, oils and other processed food (a
processing step); fruit, vegetables, plantation crops (perennials, land use); livestock and dairy (feed, enteric CH4 and manure); feed,
hay and silage. They stay `uncovered` with `batch: 8`. Maize keeps `corn-grain-farm-assumed` and soybean oil its own farm figure.

Results (IPCC AR6 GWP100, open build, electricity of the crop's country, for Bangladesh of the world), kg CO2e per kg, with the share of field N2O:

| crop | kg CO2e per kg (share of field N2O) |
|---|---|
| `barley-grain` | AU 0.29 (57 %), CA 0.31 (57 %), DE 0.31 (52 %), ES 0.54 (46 %), FR 0.32 (52 %), GB 0.32 (51 %), RU 0.33 (35 %) |
| `potatoes` | CN 0.13 (43 %), DE 0.062 (45 %), FR 0.055 (45 %), NL 0.062 (45 %), US 0.077 (48 %) |
| `rapeseed` | CA 0.64 (60 %), CN 1.04 (46 %), DE 0.74 (50 %), FR 0.76 (51 %), IN 0.90 (38 %), PL 0.88 (48 %) |
| `rice-paddy` | BD 0.97 (18 %), CN 1.12 (18 %), ID 1.51 (10 %), IN 1.45 (18 %), TH 1.98 (12 %), VN 1.25 (15 %) |
| `soybeans` | AR 0.11 (64 %), BR 0.25 (36 %), CA 0.14 (58 %), CN 0.40 (56 %), IN 0.51 (58 %), US 0.13 (57 %) |
| `sugar-beet` | DE 0.037 (52 %), FR 0.029 (54 %), PL 0.051 (53 %), RU 0.061 (50 %), US 0.037 (50 %) |
| `sugar-cane` | BR 0.033 (27 %), CN 0.076 (46 %), IN 0.081 (21 %), TH 0.026 (31 %) |
| `wheat-grain` | AU 0.36 (57 %), CA 0.37 (57 %), CN 0.63 (45 %), DE 0.33 (55 %), FR 0.36 (55 %), IN 0.77 (34 %), RU 0.34 (41 %), UA 0.44 (49 %), US 0.37 (55 %) |

Comparison with open published values, without land-use and soil carbon change:

| crop | here | published | source |
|---|---:|---:|---|
| wheat, FR, DE, US, AU | 0.36, 0.33, 0.37, 0.36 | 0.59, 0.65, 0.60, 0.59 | Bamber, Turner and Pelletier, preprint, doi:10.21203/rs.3.rs-3359627/v1 (CC BY 4.0) |
| wheat, CN | 0.63 | 0.66 | Yan et al., eastern China, as quoted by Fan et al. 2022, IJERPH 19: 13896 (CC BY 4.0) |
| rice, CN | 1.12 | 0.8 | the same |
| barley, FR, AU, RU, CA | 0.32, 0.29, 0.33, 0.31 | 0.26, 0.26, 0.25, 0.17 | Global Institute for Food Security 2025, barley and oats report |
| rapeseed, DE, FR | 0.74, 0.76 | 0.99, 0.94 | Bamber, Turner and Pelletier, as above |
| rapeseed, CA | 0.64 | 0.70 | Argonne 2025, Table 7 (317 g per lb, US spring canola) |
| soybeans, BR | 0.25 | 0.32 | Pereira et al. 2025 |
| soybeans, US | 0.13 | 0.29 | Argonne 2025, Table 7 (7,843 g per bushel) |
| sugar cane, BR | 0.033 | 0.042 | Pereira et al. 2025 |

One is more than a factor of 2 apart: soybeans of the US (2.2). The Argonne figure counts N2O of biological nitrogen fixation and
residues, 0.20 of its 0.29 kg; Tier 1 has no emission for fixation. Wheat of Germany is 1.9 times lower: manure, lime and soil nitrogen are
not counted here. No open published value was read for potatoes and sugar beet. The ranking's figures (from memory, after Poore
and Nemecek 2018, retail and with land-use change) are 1.4 to 8 times higher for wheat, rice, soybeans, barley and potatoes; they are no benchmark.

### Land occupation and land-use change of the crops (2027-01-01, #1816)

All 48 crop and country versions now carry land occupation and **direct land-use change over 20 years** (1998 to 2018, three-year means)
as two rows marked `LUC`, biomass and soil carbon ([ADR 0075](adr/0075-open-crops-carry-direct-land-use-change-as-a-component-of-its-own.md)).
The sources are FAOSTAT (cropland, forest, grassland, harvested area, forest biomass carbon) and the IPCC 2006 defaults as FAO
restates them; climate and soil class are ASSUMED per country. The table gives every crop with a value or a sensitivity above 0, in kg
CO2 per kg; add it to the results above.

| crop | biomass | soil | direct land-use change | sensitivity: statistical |
|---|---:|---:|---:|---:|
| `soybeans-ar` | 0.56 | 0.95 | 1.52 | 1.12 |
| `soybeans-br` | 0.96 | 0.26 | 1.22 | 0.85 |
| `barley-grain-au` | 0 | 0.21 | 0.21 | 0.27 |
| `sugar-cane-br` | 0.035 | 0.0092 | 0.044 | 0.038 |
| `sugar-cane-th` | 0.0007 | 0.0066 | 0.0073 | 0.0040 |
| `rice-paddy-th` | 0.0029 | 0 | 0.0029 | 0.095 |
| `rice-paddy-vn` | 0.0023 | 0 | 0.0023 | 0.25 |
| `potatoes-nl` | 0.0001 | 0.0012 | 0.0013 | 0.014 |
| `wheat-grain-au` | 0 | 0 | 0 | 0.33 |
| `rice-paddy-id` | 0 | 0 | 0 | 0.41 |

The other 38 are 0 because the country's cropland did not grow; net statistics do not see conversion that is offset elsewhere in the
country. Brazil's soybeans compare with about 0.69 in Pereira et al. 2025 (from maps, 2000 to 2019), 1.8 times lower; no open value was
read for the others.

Land transformation is in the inventory too, in m2 per kg: from forest, from grassland, from unspecified (the statistics show no
previous use) and to annual crop, for example 0.0285 for `soybeans-br` and 0.0954 for `soybeans-ar`. FEDEFL has no such flow, so
these four are flows of the library's own list (`lci/flows/library-flows.yaml`).

**OPEN:** occupation of forestry and mining; wood
products and perennial crops; maps instead of national statistics; characterisation of land use (#1790).

### Input-output backstop: products without a process dataset (2026-12-31, #1812)

**These are not process data.** 18 estimates were built for 19 candidates originally without a process-based
supply route ([ADR 0062](adr/0062-an-input-output-backstop-for-the-open-background.md)). Each is the average of
a US sector per USD, turned into a value per kg with a price. Use one to see whether an input matters, never to compare
two products. The ids end in `-io`, and every exchange linked to one says that it is a low-resolution estimate.

Method: emission per kg = sector factor (kg per USD) x price (USD per kg).

- **Factors:** US EPA, Supply Chain GHG Emission Factors v1.3 (USEEIO v2.2.22-GHG), cradle to factory gate without
  margins, per USD of 2022 at purchaser price; public domain. CO2, CH4 and N2O are rows of their own, the fluorinated
  gases one row of CO2e.
- **Prices:** US imports for consumption of 2022 (US Census Bureau, public domain): CIF value plus calculated duty over
  mass. Price year and model year are both 2022, so **no deflator is needed**. Trade margins and transport inside the
  US are missing, which makes the results somewhat low.
- **Sector:** our own crosswalk, following the concordance to NAICS in the Census file. The two exceptions are recorded
  in [`input-output-crosswalk.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/sources/input-output-crosswalk.yaml) (`sector_note`).

| estimate | candidate | sector: NAICS 2017 (USEEIO code) | US import lines (HTS) | USD 2022 per kg | kg CO2e per USD (EPA, AR5) | kg CO2e per kg (AR6 GWP100) | ranking figure |
|---|---|---|---|---:|---:|---:|---:|
| `cotton-fabric-io` | `cotton-fabric` | 313210 Broadwoven Fabric Mills (313200) | all of 5208, all of 5209 | 12 | 0.48 | 5.8 | 12 |
| `paint-water-based-io` | `paint-water-based` | 325510 Paint and Coating Manufacturing (325510) | 3209100000, 3209900000 | 5.71 | 0.264 | 1.5 | 2.5 |
| `paint-solvent-based-io` | `paint-solvent-based` | 325510 Paint and Coating Manufacturing (325510) | 3208100000, 3208200000, 3208900000 | 8.56 | 0.264 | 2.3 | 3.5 |
| `pesticide-herbicide-io` | `pesticide-herbicide-generic` | 325199 All Other Basic Organic Chemical Manufacturing (325190) | 2926902500, 2931490020, 2933392500, 2933591000, 2934991500 | 13.5 | 1.166 | 16 | 10 |
| `stone-slab-io` | `marble-granite-slab` | 327991 Cut Stone and Stone Product Manufacturing (327991) | 6802910500, 6802911500, 6802930025 | 1.11 | 0.148 | 0.17 | 0.3 |
| `stone-dimension-io` | `stone-natural-dimension` | 212311 Dimension Stone Mining and Quarrying (212310) | 2515110000, 2515121000, 2515122000, 2516110000, 2516120030, 2516120060 | 0.428 | 0.193 | 0.083 | 0.1 |
| `adhesive-polyurethane-io` | `adhesive-polyurethane` | 325520 Adhesive Manufacturing (325520) | 3506915000 | 6.07 | 0.502 | 3.1 | 4 |
| `pesticide-glyphosate-io` | `pesticide-herbicide-glyphosate` | 325199 All Other Basic Organic Chemical Manufacturing (325190) | 2931490020 | 9.08 | 1.166 | 11 | 8 |
| `sealant-silicone-io` | `sealant-silicone` | 325520 Adhesive Manufacturing (325520) | 3214100010 | 5.03 | 0.502 | 2.5 | 6 |
| `manganese-dioxide-io` | `manganese-dioxide` | 325180 Other Basic Inorganic Chemical Manufacturing (325180) | 2820100000 | 3.17 | 0.974 | 3.1 | 3 |
| `paper-labels-self-adhesive-io` | `paper-labels-self-adhesive` | 322220 Paper Bag and Coated and Treated Paper Manufacturing (322220) | 4821902000 | 6.79 | 0.33 | 2.3 | 2 |
| `polymer-stabiliser-pvc-io` | `polymer-stabiliser-heat-pvc` | 325998 All Other Miscellaneous Chemical Product and Preparation Manufacturing (3259A0) | 3812399000 | 9.33 | 0.472 | 4.4 | 4 |
| `enamel-frit-io` | `enamel-frit` | 325510 Paint and Coating Manufacturing (325510) | 3207401000, 3207405000 | 3.34 | 0.264 | 0.89 | 1.5 |
| `isopentane-io` | `isopentane` | 325110 Petrochemical Manufacturing (325110) | 2901103000 | 1.15 | 0.794 | 0.92 | 0.5 |
| `polyvinylidene-fluoride-io` | `polyvinylidene-fluoride` | 325211 Plastics Material and Resin Manufacturing (325211) | 3904695000 | 29.2 | 1.022 | 30 | 12 |
| `polyarylene-sulfide-sulfone-io` | `polyphenylene-sulfide`, `polysulfone` | 325211 Plastics Material and Resin Manufacturing (325211) | 3911902500 | 14.1 | 1.022 | 14 | 5; 6 |
| `refrigerant-r1234yf-io` | `refrigerant-r1234yf` | 325120 Industrial Gas Manufacturing (325120) | 2903511000 | 22.1 | 1.163 | 26 | 5 |
| `vanillin-io` | `vanillin` | 325199 All Other Basic Organic Chemical Manufacturing (325190) | 2912410000 | 34.1 | 1.166 | 40 | 12 |

The last column is the unverified order of magnitude of the ranking, not a benchmark. Six estimates are more than a
factor of 2 away from it. R-1234yf (5 times higher), vanillin (3.3), polyvinylidene fluoride (2.5) and the estimate of
polyphenylene sulfide (2.9) and polysulfone (2.4) are dear products of sectors dominated by cheap ones. Silicone sealant
(2.4 times lower) takes the price and sector of all caulking compounds, and cotton fabric is 2.1 times lower.

**A process dataset wins, also over part of a product.** Products that are mostly one material the library already makes
got no estimate, because a process activity (that material plus its forming) is within reach and the estimate would
stand beside it. A trial with the same method shows why this matters. The sector average came out below the library's
result for the material alone for structural steel (0.69 against 1.56 kg CO2e per kg of hot-rolled coil), aluminium windows
(1.6 against 10.3 for extrusions), PVC pipe and window profile (1.3 and 1.2 against 1.96 for PVC), PE pipe (0.93 against
2.29 for HDPE), extruded polystyrene (1.25 against 2.2 for polystyrene) and fibre-cement board (0.19 against 0.87 for
cement, of which it is a part). They stay `uncovered` with their batch, for a process activity.

| left out | reason |
|---|---|
| `steel-structural-fabricated`, `aluminium-window-frame`, `copper-pipe`, `rebar-epoxy-coated`, `pvc-pipe`, `pvc-window-profile`, `pe-pipe`, `insulation-xps`, `cement-board-fibre`, `cement-fibre-pipe`, `carpet-synthetic`, `polytetrafluoroethylene`, `carbon-fibre`, `adhesive-epoxy`, `adhesive-acrylic-dispersion`, `glass-flat-laminated`, `glass-vial-pharma`, `paperboard-cartonboard-liquid-packaging`, `timber-treated` | mostly one material, or made from one, that the library makes |
| `cast-iron-pipe`, `insulation-eps`, `insulation-pur-foam`, `pulp-chemical-kraft-unbleached` | supplied in substance by `cast-iron-foundry`, `plastic-foam-packaging-eps`, `polyurethane-rigid-foam` and kraft-pulp-1; whether a row is then covered is for its batch to decide |
| `pesticide-insecticide-generic`, `pesticide-fungicide-generic` | the import lines named so hold only newer, dear compounds, not the class |
| `rare-earth-oxides`, `sodium-borohydride` | prices from 5 to 59 USD per kg between lines; no line of its own |
| `leather-bovine`, `glass-display-lcd`, `glass-optical-fibre`, `helium` and the other rare gases | traded by area, length or volume, without a mass |
| crops, food, feed and natural fibres | #1815 and #1816 |
| waste, water, energy and fuels | services and carriers without a price per kg, or a batch of their own |

The other uncovered rows were not examined.

The 17 unused mappings retain their `io:` targets. The one consuming exchange, isopentane for
`expandable-polystyrene-1`, now uses `isopentane-c5-distillation` (#3167). The C5 drag of
`butane-isomerisation-1` contains 77.2 % isopentane by mass. The screening estimate adds an
ASSUMED separation of the remaining n-butane and retains the full burden of the feed.
`isopentane-io` remains available for comparison. No exchange uses a sector estimate.

In the default-site open build for #3167, IPCC AR6 GWP100 was 1.060 kg CO2e/kg for recovered
isopentane versus 0.922 for the backstop (+15.0 % relative to USEEIO). Expandable polystyrene
was the only Atlas product to change, from 2.282 to 2.291 kg CO2e/kg (+0.40 %). The comparison
is between two screening estimates, with no measured plant result to establish the actual error.

Not reachable, left **OPEN**: the US export file of December 2022 (HTTP 404 at the address the Census page lists), so the
prices are import prices only; the UN Comtrade terms of use (the page returned no text), so no Comtrade value is used.

### Energy, water and particulate matter for every open activity (2026-12-31, #1813)

The first categories beyond climate change. [`scripts/open_categories.py`](https://github.com/ChemE-as-Code/process-library/blob/main/scripts/open_categories.py)
writes them from the factors and rules of
[`category-factors.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/sources/category-factors.yaml),
for the hand-written files and inside the other generators. An activity carries only what it takes or emits itself; the rest
comes through its inputs. The notes of each activity end with a statement per category: `carried here`,
`through the inputs` or `not modelled`, with the reason. `tests/test_open_categories.py` fails when a statement and the flows disagree.

| category | what is carried | sources | method |
|---|---|---|---|
| energy resources | fuel at its supply, the energy behind electricity, fuel of ships, aircraft and cars; net calorific value | IPCC 2006 Tables 1.2 and 1.4; UN energy balances (nuclear and solar thermal 33 %, geothermal 10 %, hydro, wind and photovoltaic at the electricity) | cumulative energy demand 1.0.0, the library's own: `cumulative_energy_demand` in `category-factors.yaml` ([ADR 0074](adr/0074-the-cumulative-energy-demand-is-defined-with-the-energy-factors.md)) |
| water | withdrawal, evaporation and return of power plants; withdrawal of the water-supply activities | Macknick et al. 2011 (NREL/TP-6A20-50900), medians, tower cooling ASSUMED | **inventory only** |
| particulate matter | PM in three size classes ([ADR 0055](adr/0055-emissions-without-a-flow-of-their-own-count-as-nmvoc-products-or-size-classes.md)), SO2, NOx and NH3 of combustion, engines, mining, coke, glass, sinter, pig iron and arc furnaces; NH3 of fertiliser | EMEP/EEA guidebook 2023, Tier 1 (steel and glass Tier 2) | TRACI 2.2 (US EPA, public domain): `lci/methods/traci-2.2-particulate.yaml` |

**Cumulative energy demand.** The open variant carries and installs it as
`("ChemE-as-Code", "CED 1.0", "cumulative energy demand", <group>)`, in MJ at the net calorific value. Every energy resource stands in one
group, and `total` is the sum of the three:

| group | resources | factor per unit of the FEDEFL flow |
|---|---|---|
| `fossil` | hard coal, lignite, natural gas, crude oil | 1 MJ per MJ |
| `nuclear` | uranium ore | 1 MJ per MJ (reactor heat) |
| `renewable` | hydro, wind, solar, geothermal | 1 MJ per MJ |
| `renewable` | biomass, which FEDEFL has in kg only | 16.34 MJ per kg (FEDEFL's own alternative unit) |

On biosphere3 flows the factors are the energy contents of `category-factors.yaml` (hard coal 25.8 MJ per kg, for example), and
biomass, in MJ there, counts 1. The build fails when the two do not agree.

**Why water has no method.**

- The terms of AWARE 2.0 allow its use (CC BY 4.0, [doi:10.5281/zenodo.15133241](https://doi.org/10.5281/zenodo.15133241)).
  Its factors depend on the country or basin, and the open water flows carry no place, so a factor per flow would be wrong
  for most sites. The method schema (`schemas/lci-method.schema.json`) also holds emissions to air only. Consumption is the water to air, plus what a user withdraws and does not return.

**Not covered.**

- Energy: the energy the fuel supply chains use themselves, and the construction of plants. The sums are a lower bound.
- Water: process and cooling water of industrial sites, oil and gas production, evaporation from reservoirs (the median of the
  report, 0.017 m3 per kWh, charges the whole reservoir to the electricity), once-through cooling, and irrigation (#1815).
- Particulate matter: process dust and gases without a rule (kilns' raw materials, ferro-alloys, smelters, chemicals), waste
  incineration, tyre, brake and road wear, aircraft (the guidebook has no factor per kg of fuel in flight), and the supply chains given
  as one CO2e figure. Particles above 2.5 um are carried but not characterised: the PM10 factor of TRACI includes the part below 2.5 um.
- The metals after Nuss and Eckelman, the waste factors of EPA and DESNZ and the input-output estimates carry none of the three:
  their sources, as used here, give greenhouse gases only. The metals carry their mineral since #1818, below.

**Read the results as screening values.** The guidebook's Tier 1 SO2 of coal is without desulfurisation (1 % sulfur), and all
bioenergy of a grid counts as solid biomass with its high PM2.5 default, so grids with coal or bioenergy come out high. The
grids do not split hard coal from lignite. Some IPCC defaults of calorific value and CO2 are recalled, not re-read: the IPCC site
refused the download (HTTP 403), which is left **OPEN**. So is the Eurostat page of the primary energy convention
(temporarily unavailable); the UN publication gives the same convention.

Spot checks by hand (each is a test):

| activity | stated amount | energy that follows | flow carried |
|---|---|---:|---:|
| `electricity-coal`, 1 kWh | efficiency 0.39 | 3.6 / 0.39 = 9.231 MJ | 0.35778 kg x 25.8 = 9.231 MJ |
| `electricity-mv` FR, 1 kWh | nuclear share and grid loss of its notes | share x 3.6 / 0.33 / (1 - loss) | uranium, 8.07 MJ |
| `heat-natural-gas-furnace`, 1 MJ | 0.031826 m3 of gas; 0.064361 kg CO2 | 1.149 MJ; over 56.1 g per MJ: 1.147 MJ | through `natural-gas-supply`, 1.149 MJ |
| `container-ship-freight`, 1 t km | direct CO2 0.01592 kg | over 77.4 g per MJ: 0.2057 MJ | 0.0048626 kg x 42.3 = 0.2057 MJ |

Results of the open build for the default site (DE), per unit, over the whole chain:

| product | fossil, MJ | nuclear, MJ | renewable, MJ | withdrawal, m3 | evaporated, m3 | PM2.5-eq (TRACI 2.2), g |
|---|---:|---:|---:|---:|---:|---:|
| electricity DE, 1 kWh | 3.71 | 0 | 3.16 | 0.0016 | 0.0011 | 0.32 |
| electricity FR, 1 kWh | 0.46 | 8.07 | 1.30 | 0.0033 | 0.0020 | 0.045 |
| electricity CN, 1 kWh | 5.89 | 0.51 | 1.34 | 0.0026 | 0.0018 | 0.33 |
| average lorry, 1 t km | 1.39 | 0 | 0 | 0 | 0 | 0.024 |
| cement CEM I, 1 kg | 3.38 | 0 | 0.35 | 0.00018 | 0.00012 | 0.097 |
| pig iron, 1 kg | 16.5 | 0 | 0.39 | 0.00023 | 0.00014 | 0.20 |
| container glass, 1 kg | 6.42 | 0 | 1.12 | 0.0019 | 0.00042 | 0.36 |
| wheat FR, 1 kg | 1.62 | 0 | 0.083 | 0.00017 | 0.00003 | 0.24 |

The climate results did not change: all 3,398 rows of the open variant's results table are the same before and after.

### Acidification, ozone, nutrients and minerals for every open activity (2027-01-01, #1818)

The categories after those of #1813, written by the same script from the same factor file, with the same rule: the notes of
each of the 985 activities say for every category `carried here`, `through the inputs` or `not modelled`, and a test
compares the statement with the flows.

| category | what is carried | sources | method and version |
|---|---|---|---|
| acidification | SO2, NOx and NH3 to air, the flows of #1813 | EMEP/EEA guidebook 2023 | TRACI 2.2 (US EPA, public domain), SO2 equivalents: [`traci-2.2-acidification.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/methods/traci-2.2-acidification.yaml) |
| photochemical ozone formation | NOx; new: NMVOC and CO (CO of biomass apart) of combustion, engines, coal mining, coke, glass wool, sinter, pellets and arc furnaces; the methane already there | EMEP/EEA guidebook 2023 | TRACI 2.2, O3 equivalents: [`traci-2.2-ozone-formation.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/methods/traci-2.2-ozone-formation.yaml) |
| ozone depletion | **no flow**: no open activity counts a loss of an ozone-depleting substance | - | TRACI 2.2, CFC-11 equivalents: [`traci-2.2-ozone-depletion.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/methods/traci-2.2-ozone-depletion.yaml); it acts on the methyl bromide of the process datasets and on what a study adds |
| freshwater eutrophication (phosphorus to water) | phosphate from the fields of the crops; the wastewater plant of the library has its own effluent | 5 % of the phosphorus applied, Recommendation (EU) 2021/2279 | **inventory only**, accepted |
| marine eutrophication (nitrogen to water) | nitrate from the fields of the crops; the wastewater plant has its own effluent | 30 % of the nitrogen leached, the share the crops already use for N2O (IPCC) | **inventory only**, accepted |
| mineral resources | the metal or mineral in the product of 16 mines and ore compounds, and 40 primary metals | composition of the product, grades ASSUMED where the row says so | **inventory only**, accepted |
| fossil resources | the fuels of #1813 | as there | cumulative energy demand 1.0.0, group `fossil` |
| ionising radiation | nothing | - | not modelled |

**Eutrophication and minerals are inventory only.** The maintainer accepted this coverage for #1818, for freshwater eutrophication, marine
eutrophication and mineral resources: the activities carry the flows, and no method characterises them. The method schema
(`schemas/lci-method.schema.json`) stays as it is. It fixes two constants for the flow of every factor, `context: emission/air` and
`unit: kg`, so it refuses a factor on a flow to water or on a resource in the ground. ADR 0074 met the same limit for energy.

- **OPEN** ([#1791](https://github.com/ChemE-as-Code/process-library/issues/1791)): characterisation methods for the three categories. They need
  a schema whose `emission/air` constant also admits `emission/water/fresh water body` and `resource/ground`, and whose `kg` constant is
  reviewed for the method chosen (the flows here are in kg). That change needs its own ADR. The factors are to be sourced too: the
  site-generic spreadsheet of TRACI 2.2 has none for these categories. The EPA's spatial eutrophication factors (Henderson et al. 2021,
  [doi:10.1007/s11367-021-01956-4](https://doi.org/10.1007/s11367-021-01956-4)) could not be reached: the data.gov entry its page links returned "not found" on
  2027-01-01. A method for mineral resources whose terms allow publication is still to be chosen. The inventory can stay as it is.

**Not covered.**

- Acidification and ozone formation: the processes without a guidebook rule (see #1813 above: kilns' raw materials, ferro-alloys,
  smelters, chemicals), solvent and storage losses, and supply chains given as one CO2e figure.
- Ozone depletion: losses of refrigerants, solvents and feedstock halocarbons. We have no sourced loss rate for the open activities, so none is
  invented. **A score of zero means not modelled, not none.** TRACI gives N2O no factor either, although it depletes ozone.
- Freshwater eutrophication: wastewater of industrial sites and mines, and soil erosion.
- Marine eutrophication: the same wastewater, and the NOx and NH3 deposited from the air, which the notes name under acidification only. All
  nitrogen leached is counted as nitrate that reaches surface water (ASSUMED, an upper value).
- Minerals: what is lost in mining and refining (the copper concentrate alone includes it), co-products and gangue, rock,
  sand and clay. Primary metals count 1 kg per kg, ASSUMED all from ore.
- Ionising radiation: the flow list of the library holds no radionuclide, and its main source, the nuclear fuel chain, is one
  CO2e figure here.
- The TRACI factors are US averages without a place. They are screening values elsewhere and do not compare with EF 3.1.

Factors checked against the spreadsheet of the EPA (each is a test):

| method | factors |
|---|---|
| acidification, kg SO2-eq per kg | SO2 1; NOx 0.7; NH3 1.88 |
| ozone formation, kg O3-eq per kg | NOx 24.7936; NMVOC (unspecified) 3.59536; CO 0.0556223 |
| ozone depletion, kg CFC-11-eq per kg | methyl bromide 0.51; CFC-11 1 |

By hand, 1 kWh of `electricity-coal` burns 9.231 MJ at 820 g SO2 and 209 g NOx per GJ: (820 + 0.7 x 209) x 0.009231 / 1000 =
0.00892 kg SO2-eq, as the activity gives.

Results of the open build for the default site (DE), per unit, over the whole chain:

| product | acidification, g SO2-eq | ozone formation, g O3-eq |
|---|---:|---:|
| electricity DE, 1 kWh | 2.5 | 18 |
| electricity FR, 1 kWh | 0.17 | 1.9 |
| electricity CN, 1 kWh | 5.5 | 30 |
| average lorry, 1 t km | 0.59 | 21 |
| cement CEM I, 1 kg | 1.3 | 25 |
| pig iron, 1 kg | 0.46 | 8.4 |
| container glass, 1 kg | 1.3 | 17 |
| wheat FR, 1 kg | 5.7 | 13 |

Of the inventory-only flows, 1 kg of wheat FR releases 0.047 kg nitrate and 0.00018 kg phosphate to water, 1 kg of pig iron takes
1.01 kg iron from the ground, and 1 kg of copper concentrate 1.11 kg copper, the
copper lost to the tailings included.

The climate results did not change: all 3,416 values of the open variant's results table are the same before and after. Its `main
sources` and `flags` columns differ in some rows, because they also read the sources and ASSUMED marks of the new flows.

### Construction materials for power plants and transmission pipelines (#1824)

Six standalone screening activities in `lci/open/infrastructure.yaml` cover three plant equivalents and
three alternative wall thicknesses per metre of 36-inch steel oil pipeline. No dataset links these
activities yet. Existing results still exclude explicit infrastructure. Adding a separate plant to
a life-cycle electricity factor could count construction twice.

[Peterson (2008), p. 14](https://rael.berkeley.edu/old_drupal/sites/default/files/old-site-files/apsenergy/4.4%20Peterson%20Mar%202.2008.pdf#page=14)
expresses steel and concrete per average MW. Multiply by rated MW times capacity factor to obtain
the inventory. For this check alone, divide the open build's plant GWP100 by rated MW × 1000 ×
capacity factor × 8760 hours/year × design life. Each unit represents 1 MW of a utility-scale plant under ASSUMED linear scaling.

| Plant | Capacity factor | Years | kg CO₂e/kWh from materials |
| --- | ---: | ---: | ---: |
| Onshore wind, 1 MW | 25% | 15 | 0.00823 |
| Coal steam, 1 MW | 78% | 30 | 0.000853 |
| Gas combined cycle, 1 MW (structures and piping only) | 75% | 30 | 0.0000489 |

For scale, [IPCC AR5 WGIII Annex III, Table A.III.2](https://www.ipcc.ch/site/assets/uploads/2018/02/ipcc_wg3_ar5_annex-iii.pdf#page=7)
puts onshore wind infrastructure and supply chains at 0.015 kg CO₂e/kWh, within a factor of two
even for this older turbine design. The corresponding pulverised coal and combined-cycle gas
estimates (0.0096 and 0.0016 kg CO₂e/kWh) are about 11 and 33 times higher. Their boundary includes
supplying fuel throughout operation. Here only the initial steel and concrete count, with no fuel
extraction, processing or delivery, equipment fabrication or site work.

The gas inventory also excludes equipment steel. [Meier (2002), Table A21](https://fti.neep.wisc.edu/fti.neep.wisc.edu/pdf/fdm1181.pdf#page=135)
counts about 1,543 t of structural steel, rebar, panelling and pipe. Dividing by 620 MW × 0.75
gives Peterson’s rounded 3.3 t per average MW. Meier accounts for equipment separately by cost
(section 5.1.A.4). The 33-fold gap therefore cannot establish how much steel the whole plant uses.

For wind and coal, [Pacca and Horvath (2002), Tables 3 and 4](https://energyandthebuiltenvironment.weebly.com/uploads/4/3/2/3/43239083/pacca_gha_emissions_from_power_plants_2002.pdf#page=4)
report aggregate steel totals. Equipment steel coverage could not be verified. The wind reference
year is the assumed midpoint of Peterson’s 1990s vintage (1995, 6.4 m/s). Coal and gas use the
underlying studies’ publication year (2002). These comparisons do not set inventory inputs.

### Trace emissions to air (2027-01-01, #1817)

**Inventory only.** Human toxicity and freshwater ecotoxicity in the activity notes describe
the availability of trace flows. Neither category has an installed score. The published results
remain climate change only.

The screening model applies European defaults from the
[EMEP/EEA 2023 guidebook](https://www.eea.europa.eu/en/analysis/publications/emep-eea-guidebook-2023)
across locations and years. In `lci/open/sources/category-factors.yaml`, each `trace_mg` key
uses the pollutant rows of the corresponding set. Metals are mass of element. The biosphere
species are ASSUMED Hg(II), Cd(II), Pb(II), Cr(III), Ni(II) and arsenic ion of unknown valence.
FEDEFL represents the last as total As. Benzo[a]pyrene represents itself only. PCDD/F I-TEQ
is carried as equivalent TCDD mass, not a measured release of that congener.

- Electricity uses 1.A.1.a tables 3-2, 3-4, 3-6 and 3-8 for hard coal, gas, heavy oil and solid
  biomass. Industrial firing uses the same factors per net GJ as a coarse ASSUMED proxy.
  Gas uses the Pb, Cd, Cr and Ni limits as upper estimates. Only the burner counts fuel
  emissions. A steam market inherits its boilers. Coal Hg per kWh is
  1.4 mg/GJ × 0.0036 GJ / 0.39 = 1.29231e-8 kg. The source range is 1.02–2.38 mg/GJ.
- Coke ovens use 1.B.1.b table 3-1 (continuation on p. 11), with the existing allocation
  per MJ. Sinter, pellets, pig iron and electric arc steel use 2.C.1 tables 3-2, 3-3, 3-8 and 3-15. Lead production uses
  2.C.5 table 3-1, so 1.8 g Pb per tonne gives 1.8e-6 kg/kg.
- Municipal waste uses 5.C.1.a table 3-1 as a proxy for controlled incineration with energy
  recovery. Its 18.8 mg Hg per tonne gives 1.88e-8 kg/kg. The PCDD/F row lacks an explicit
  I-TEQ basis. It is omitted. No extrapolation to individual waste fractions.
- For sensitivity analysis vary each coarse estimate from 0.1 to 10 times the inventory
  (ASSUMED scenario range, not a confidence interval). Fuel composition, controls and
  metal speciation can dominate. A missing factor does not establish zero emissions.

**OPEN inventory gaps.** No register ratio was derived. We lack same-year output matched
to the reporting facilities in E-PRTR, TRI or NEI, so dividing reported releases by national
production could dilute the factors. Clinker is a foreground dataset linked from the cement
activities. Kiln releases belong there, outside these background rules. Other organics,
trace releases to water and soil and crop pesticides (#1815) remain unmodelled pending
verified compartment factors and, for pesticides, matched application rates and release fractions.

**OPEN characterisation.** The EPA [TRACI 2.2 workbook](https://www.epa.gov/system/files/documents/2024-01/traci_2_2.xlsx)
(Substances E–F and M–P, inspected 2027-01-01) has freshwater ecotoxicity and human
cancer and non-cancer factors for urban and continental air. References cites USEtox 1.00
(2010-02-15). The [USEtox licence](https://usetox.org/model/license) restricts redistribution
of components. We could not verify permission to republish those factors under CC BY 4.0
through TRACI or directly. EF 3.1 redistribution is also unresolved (see [background](background.md)).
An explicit grant or independently redistributable factors are needed before method installation
and non-zero toxicity score tests.

### Batch 2 follow-up, waste treatment (#3170, 2027-01-02)

Of 20 outstanding services, four have new screening inventories in `waste-screening.yaml`, three use
existing proxies and 13 remain open. No Atlas product was counted as a treatment service.

| Service | Boundary | kg CO2e/kg, AR6 GWP100, DE site |
|---|---|---:|
| Municipal landfill without collection | US EPA WARM v16, exhibits 6-17 and 6-18, methane after oxidation plus transport, no storage credit | 1.76 |
| Waste electronics | US EPA Hub 2025, Table 9, mixed electronics through sorting | 0.022 |
| Scrap metal | Same table, mixed metals through sorting | 0.254 |
| Chemical recycling | `plastic-pyrolysis-1` operating rates per incoming bale mass before allocation to oil and gas | 0.382 |
| Mine tailings | ASSUMED dry placement as in the `potash-tailings` mapping to `inert-waste-landfill` | 0.00127 |
| Slag utilisation | ASSUMED ground cement addition route from granulated slag, `slag-ggbs` | 0.0649 |
| Phosphogypsum | Existing `phosphogypsum-stack` proxy for wet cake, including pumping | 0.00238 |

The pyrolysis result includes grid electricity, cooling, nitrogen, caustic and water.
The build flags upstream mapping gaps and incomplete market coverage for this route.
Its unallocated burdens would be counted twice if combined with the design's allocated
oil or gas inventory.

The [EPA data terms](https://pasteur.epa.gov/license/sciencehub-license.html) cover EPA-produced data
as public domain. The landfill calculation removes the storage credit from the no-recovery scenario
and converts the methane contribution back to mass with WARM's GWP of 25. As a cross-check, WARM's
gross methane potential of 1.62 tonnes CO2e per short ton (exhibit 6-16) after 10% oxidation gives
1.46, the same methane contribution to rounding.

Differences over a factor of two from the ASSUMED ranking intensities concern electronics (sorting
only), metals (EPA mixed scrap), slag (drying and fine grinding) and pyrolysis (sorted feed through
raw oil separation). The ranking estimates are not independent benchmarks. No ranking estimate
was used as an inventory flow.

The remaining gaps are recorded per candidate. Manure storage, open dumping and burning, and the
three sludge routes lack verified feed properties and route-specific emissions. Both battery
routes, oil regeneration, solvent recovery, kiln co-processing and red mud disposal lack verified
inputs or emissions per kg received. Geological storage needs an injection and monitoring inventory.
Avoided N2O requires a counterfactual outside the cut-off model.

**OPEN** on the ranking sources. The IPCC Volume 5 page returned an access challenge.
The UNEP global total does not verify the assumed route splits. Neither e-waste generation
nor capture capacity establishes the mass treated or permanently stored. The original
ranking figures remain ASSUMED. The open build exports 1,072 activities with zero missing
open targets beyond the default build's 96 mapping gaps.

## 9. Chemical long tail (#3168, part of #3152)

The [long-tail worksheet](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/coverage/long-tail.yaml)
ranks 77 specialty chemicals separately from the volume-weighted climate list. The first 44 have
Atlas consumers and the other 33 come from the literature review. The climate ranking and its coverage totals stay unchanged.

1. At revision `8f6b1efc1`, read each `processes/*/process.yaml` once. Count each distinct
   `chemical` in that file's `chemistry.inputs` once, across all roles, using exact registry
   slugs. Exclude climate candidate IDs, main products and co-products, including the
   oxygen, nitrogen and syngas grades already supplied by Atlas. Exclude open activity IDs
   and reference products (lowercase with spaces changed to hyphens). Also match quartz
   to silicon dioxide, natural gypsum to gypsum, diammonium phosphate to diammonium
   hydrogen phosphate, R134a to its numbered chemical slug and cobalt chloride hexahydrate
   to the cobalt chloride input that specifies this hydrate.
   Generic or estimate proxies alone do not remove a chemical such as hydroquinone.
   Keep distinct supply forms, including dry potassium acetate versus the 5% solution.
   Omit wastes and scrap, raw resources and agricultural feeds (including air, ores
   and castor oil), and bulk blends or unspecified formulations such as C4 raffinate
   and wash additives. Retain named specialty additives and single-solute solutions.
2. Select families from the open references keyed in the worksheet. The CHEM21 guide motivates
   ester solvents, FDA ingredient descriptions motivate preservative and buffer salts, and
   the NIOSH entry motivates solid fluorides. Include related acids' esters and salts by
   chemical analogy. Supported catalyst studies motivate metal sources and carriers, including
   [cobalt nitrate on alumina](https://pmc.ncbi.nlm.nih.gov/articles/PMC7701272/).
   Family references establish a use case and need not mention every analogue. No licensed
   product list or inventory was consulted.
3. Sort by decreasing process count, breaking positive ties by slug. Nine inputs occur
   in two processes each and 35 occur in one each. Among zero-count ties put literature
   examples and catalyst components first, then related compounds with a balance from
   available feeds, then follow-ups needing route or feed review.

Run `python3 scripts/check_long_tail.py` in a checkout containing the snapshot commit
to print every input, count and exclusion reason or ranked status. The script lists
the exact discretionary exclusions and checks the worksheet against that Git revision.
Counts stay fixed between reviews.

### Batch 1

Run `python3 scripts/open_long_tail.py` to regenerate the 30 activities marked by
reaction fields or add `--check` to verify them. The 47 three-field rows are follow-ups.
Each reaction row gives one mole of product and two
formula/coefficient pairs for feeds. The generator balances remaining H and O as water
and converts molar ratios to mass per kg using
[CIAAW atomic weights](https://www.ciaaw.org/abridged-atomic-weights.htm).
For instance, magnesium nitrate needs two moles of nitric acid, so each kg takes
2 × 63.012 / 148.313 / 0.60 = 1.416 kg of the Atlas acid solution.
The formula for a salt denotes dry equivalent even where the commercial product is hydrated.

These are global Tier-0 screening estimates. Routes, ideal recycle and utilities are ASSUMED.
The common separation duty is especially uncertain for dilute feeds and distillations.
Activated alumina covers dehydration only, without shaping or pore control. The model
omits process losses, including fluoride releases. No independent product-specific open
climate benchmarks were established for this batch.

In the default-site open build, all 30 have IPCC AR6 GWP100 results, from 1.15
(activated alumina) to 8.53 (dimethyl adipate) kg CO2e/kg. These screening results
exclude any unlinked upstream exchanges. The plausibility screen flags the purchased
mass for nickel oxide. The 0.786 kg nickel input plus 0.214 kg oxygen from ambient
air closes one kg of NiO. Air is outside the purchased inputs.
