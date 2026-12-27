# Iron-ore beneficiation · defined brief for #1615

**Recommendation: start with one case, a magnetite concentrator that makes pellet feed by
low-intensity magnetic separation.** It has the best open data, and it supplies the
`iron-ore-pellets-1` brief. It does not make sinter fines or lump ore: those need a second case on
rich hematite ore. Next step: a block flow diagram with a solids, iron and water balance.

This P3 proposal (parents #306 and #174) reserves no process ID and claims no maturity, review or
design approval. Numbers marked [n] come from the source register at the end. ASSUMED marks our own
choices, and "our arithmetic" marks values calculated here.

## Boundary

| | Proposed limit |
|---|---|
| Start | Run-of-mine ore delivered to the primary crusher. Drilling, blasting, loading and haulage are outside. |
| End | Filtered pellet feed, sinter fines or screened lump ore, loaded at the concentrator gate. Balling and firing (#1614), sintering (#659) and transport to the customer are outside. |
| Tailings | An outlet with its own mass, iron content and water. Pumping to the pond and water return are inside. Pond construction, closure and long-term seepage are outside, listed as open points. |
| Other feeds | Process water, grinding media, flocculant, flotation reagents, electricity. Fuel only in the roasting routes. |

Three products do not mean one plant that makes all three. Which products leave depends on the ore, so
each case must name its own product set.

## Overlap with the library

- **Coverage.** No entry or process covers iron-ore beneficiation. `coverage.yaml` has `iron-steel` and
  `iron-ore-pellets`, both downstream. The chemical `iron-ore` exists, without a composition.
- **[iron-ore-pellets-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-ore-pellets-1)
  (#1614)** starts at delivered wet filter cake and leaves grinding and filtration to this issue. The
  hand-over is the filter cake.
- **#1054, direct reduced iron:** a later customer with tighter gangue limits. No shared step.
- **#783, manganese ore beneficiation:** a different ore and product, but likely the same crushing,
  gravity and dewatering blocks. Build them once.
- **#1169, primary zinc:** starts from a sulfide concentrate. No shared step.
- **[quartz-sand-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/quartz-sand-1)
  (#1529):** a precedent for washing, desliming and wet tailings, modelled with assumed splits.
- **Open background activity `iron-ore`** in
  [steel-feeds.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-feeds.yaml):
  one activity for fines and lump that includes the mine's diesel, with an ASSUMED 17 kWh/t. See
  [Energy](#energy) for why this does not fit ground magnetite.

## What it would supply to `iron-steel-1`

Read from the works' `design-basis.yaml`, `flowsheet.yaml` and `DESIGN.md` (D-004). Nothing there is changed.
Rates are as received, per tonne of crude steel.

| Feed of `iron-steel-1` | Rate | Grade there (ASSUMED, dry) | Supplied by |
|---|---:|---|---|
| `ORE`, sinter fines | 0.88 t | 63.5 % Fe, 5.2 % SiO2; 7 % moisture | the hematite case (washing or gravity) |
| `LUMP`, lump ore | 0.15 t | as the fines; 3 % moisture | the washing case only |
| `PEL`, fluxed pellets | 0.29 t | 66.0 % Fe, 2.5 % SiO2 | the magnetite case, through `iron-ore-pellets-1` |

So the recommended first case reaches the works only through the pellets. The hematite case matters more
for the works by tonnage; it comes second because its open data are weaker.

## Route comparison

| Route | What distinguishes it | Evidence read | Evidence still missing |
|---|---|---|---|
| **1. Rich ore: crush, screen, wash** | No fine grinding. Scrubbing removes clay. Gives lump above 10 mm, sinter feed below it, and slimes. | Indian practice: slimes are 10–25 wt% of the feed [6]. One description has about 60 % Fe ore losing 20 wt% as slimes at about 45 % Fe [7]. | Lump-to-fines ratio, power and water per tonne; a non-Indian plant |
| **2. Magnetite: low-intensity magnetic separation** | Waste is rejected in stages between grinding steps, so less material is ground fine. | Operating: Kiruna and Malmberget (Sweden) [1]. Design study with streams, grades, power and water: Shymanivske (Ukraine) [2]. | Measured power and a head grade from an operating plant |
| **3a. Hematite: gravity (spirals)** | Works on coarse, well-liberated ore; one autogenous mill and three spiral stages. Loses fine iron. | Design study: Fire Lake North (Canada), 30.0 to 65.0 % Fe at 82 % recovery, ground to 850 µm [3]. | Operating data; total plant power |
| **3b. Hematite: reverse flotation** | For fine ore. Silica floats; iron stays in the sink. Needs desliming, starch and amine. | US practice [4]. Bench tests on 43.7 % Fe itabirite with 600 g/t starch and 40 g/t amine at pH 10.5 [8]. | A plant balance, and the reagent, water and slimes figures of one plant |
| **4. Roasting, then magnetic separation** | Fuel turns weakly magnetic hematite or siderite into magnetite. Siderite also releases CO2. | Pilot tests only: mixed ore [9], siderite [10]. | A current industrial plant; dust, off-gas and power data |

High-intensity magnetic separation is a tool inside routes 1 and 3 for weakly magnetic minerals, not a separate route.
Siderite is not always roasted: Erzberg (Austria) upgrades it by dense-medium and dry high-intensity
magnetic separation [1].

US figures for 1990 show how routes 2 and 3b combine: 51 % of the ore treated went through
magnetic separation followed by flotation, 42 % through magnetic separation alone and 6 % through flotation
alone [4]. They are old and describe US taconite, not the world.

**Why not roasting.** For the siderite pilot [10] (21.38 % Fe ore; middle of the reported ranges, 60.4 % Fe and 79.3 %
recovery), our arithmetic gives 3.56 t ore per tonne of concentrate. At 42.4 kg standard coal per tonne of ore
(29.3 MJ/kg) that is about 4.4 GJ of fuel. If all the iron is siderite, `3 FeCO3 + ½ O2 → Fe3O4 + 3 CO2`
adds about 0.60 t CO2, before fuel CO2.

## Reference case and basis

**Basis: 1 t of dry solids in the filter cake at the concentrator gate.**

| Item | Value | Status |
|---|---|---|
| Ore | Magnetite-bearing ore, 31.4 % Fe in total, of which 19.3 points magnetic | design study [2] |
| Product | Pellet feed, 68 % Fe, 80 % passing 32 µm | grade target ASSUMED, equal to the study's specification [2] |
| Moisture | 9 % of the wet cake | design study [2]; `iron-ore-pellets-1` assumes 8 % |
| Geography | Generic European site | ASSUMED; no site or power mix selected |
| Capacity, hours | Not selected | the study's line is 515 t/h dry at 90 % utilisation |
| Phosphorus and sulfur limits | Not selected | depend on the ore; see [Open points](#open-points) |

The study [2] is a preliminary economic assessment. It describes a planned plant, not a running one.

**Units in order** [2]: gyratory and cone crushing with screens; high-pressure grinding rolls; coarse
magnetic separation (cobbing); ball mill with rougher magnetic separation; tower mills with cyclones and
cleaner magnetic separation; finisher magnetic separation; sulfide flotation; concentrate thickener and
filter presses; tailings cyclones and thickener. There is no chemical reaction.

## Mass check

With ore grade *f*, concentrate grade *c*, tailings grade *t* (all mass fraction Fe) and mass yield *Y*
(dry concentrate per dry ore):

- iron recovery: `R = Y · c / f`
- ore needed per tonne of concentrate: `1 / Y = c / (R · f)`
- tailings grade: `t = (f − Y · c) / (1 − Y)`

**Magnetite case**, from the study's dry flows of 1818 t/h ore and 515 t/h concentrate [2]:

- `Y = 515 / 1818 = 0.283`, so 3.53 t ore and 2.53 t tailings per tonne of concentrate
- `R = 0.283 × 0.68 / 0.314 = 0.613` (the study states 61.9 %)
- `t = (0.314 − 0.283 × 0.68) / (1 − 0.283) = 0.169`

| kg per t dry concentrate | Ore | Concentrate | Tailings |
|---|---:|---:|---:|
| Dry solids | 3530 | 1000 | 2530 |
| Iron | 1108 | 680 | 428 |
| Magnetite | 992 | 924 | 68 |
| Everything else (gangue and other iron minerals) | 2538 | 76 | 2462 |

The magnetite row uses the study's nominal grades, 28.1 % in the ore and 92.4 % in the concentrate [2],
which reproduce its stated 93 % magnetite recovery.

**What this shows.** About 89 % of the lost iron (379 of 428 kg) is not magnetite, so better
low-intensity separation would not recover it. With this ore, that method can recover at most about 65 % of the total iron
(992 × 0.7236 / 1108). A model must carry magnetic and non-magnetic iron separately.

**One mismatch to resolve.** The study's average ore holds 19.3 % magnetic iron, but its nominal
magnetite grade of 28.1 % equals 20.3 %. The two bases must not be mixed in a flowsheet.

**Other routes, same equations:**

| Case | f | c | R | Ore per t product | Tailings Fe | Status |
|---|---:|---:|---:|---:|---:|---|
| Spirals, hematite [3] | 30.0 % | 65.0 % | 82 % | 2.64 t | 8.7 % | matches the study's stated 8.7 % |
| Washing [7] | 60 % | 63.8 % | 85 % | 1.25 t | 45 % | c and R calculated from the 20 wt% slimes |

The washed product comes out close to the 63.5 % Fe that `iron-steel-1` assumes for its fines and lump.

### Does 68 % Fe satisfy the pellet case?

No. We applied the recipe of `iron-ore-pellets-1` (D-003: 6 kg bentonite and 20 kg CaCO3 per tonne, all
iron as magnetite, that brief's rounded atomic masses):

| Concentrate | Fired pellet |
|---|---|
| 68.0 % Fe (this case) | 64.7 % Fe |
| 68.8 % Fe (its assumption, 95 % magnetite) | 65.5 % Fe |
| 69.4 % Fe | 66.0 % Fe, the grade in `iron-steel-1` |

Silica misses too: the study's concentrate has 4.5 % SiO2 [2], while the works' pellets have 2.5 %. A
person must choose between a cleaner concentrate, with finer grinding or silica flotation and more
iron lost, and a lower pellet grade in the two downstream entries.

## Water and tailings

The study's water flows [2] close for the plant: 523 + 187 + 43 m³/h in, 702 + 51 m³/h out. Per
tonne of dry concentrate (our arithmetic, 1 m³ taken as 1 t):

| Stream | t water |
|---|---:|
| Out with the tailings, holding 2.53 t solids | 1.36 |
| Out with the filter cake | 0.10 |
| Returned from the pond | 0.40 |
| In with the ore | 0.08 |
| New to the circuit: make-up 0.43, storm water, pit and dump water 0.55 | 0.98 |

These are external flows. The water circulating between the thickeners and mills is much larger and has no
figure here.

**Operating check.** Kiruna took in 61 Mm³ for 23 Mt of ore in 2001, or 2.65 m³/t ore; 49 Mm³ (80 %) came
back from its clarification pond [1]. The study sends far less water to the pond (0.39 t/t ore) because
it thickens the tailings first. Water per tonne therefore depends on where the thickening is done, and one plant's
figure must not be applied to another. US practice spans 600–7000 gallons per ton of concentrate, with
about 10 % new water in 1984 [4].

**Tailings leave in two forms.** Kiruna sent about 5 Mt/a of coarse, dry-separated tailings to heaps and
1.7 Mt/a of fines to ponds, from 20–23 Mt/a of crude ore [1]. The model needs both outlets if it
includes dry separation.

## Energy

Annual electricity in the study [2], divided by 515 t/h × 7884 h = 4.06 Mt of dry concentrate:

| Step | GWh/a | kWh/t concentrate | kWh/t ore |
|---|---:|---:|---:|
| Crushing, screening and grinding rolls | 111.5 | 27.5 | 7.8 |
| Mills and magnetic separation | 151.2 | 37.2 | 10.5 |
| Thickening | 29.2 | 7.2 | 2.0 |
| **Beneficiation plant** | **291.9** | **71.9** | **20.4** |
| Tailings and water supply | 8.5 | 2.1 | 0.6 |

We assigned the grinding rolls to the first row from the study's plant areas. It does not say where filtration
and flotation are booked, so **filtration energy is still needed** as a separate figure.

- **Cross-check.** The whole site, mine included, uses 349.8 GWh/a, or 86 kWh/t concentrate. With 0.952 t
  concentrate per tonne of pellets and the 21.25 kWh/t that `iron-ore-pellets-1` assumes, that is about
  103 kWh/t pellets. A US figure from 1985 is 100–150 kWh per short ton of pellets, or 110–165 kWh/t [5].
  The study is just below that range.
- **Not used.** The beneficiation table of the same US report [5] gives about 3.8 kWh/t, from a cost
  model of a hypothetical mine. That is too low for fine grinding and contradicts its own plant figure.
- **Hematite with spirals:** the autogenous mill needs 4.8 kWh/t ore [3], or 12.7 kWh/t concentrate. Crushing,
  pumping and filtration come on top.
- **Washing:** no open figure read.

**Consequence for the library.** The background activity `iron-ore` assumes 17 kWh/t, and the pellet
activity uses it. Ground magnetite concentrate needs about four times that. A later change should add a
separate concentrate activity instead of raising the figure for lump and fines.

## Simulation basis

| Topic | Collected | Still needed |
|---|---|---|
| Feeds and products | Grades, yields and moisture above | Full assays: Al2O3, P, S, CaO, MgO; size distributions |
| Reactions, reactor | None in routes 1–3 | Only if roasting is reopened |
| Separation train | Unit order; magnetite recovery by stage: cobbing 97.1 %, primary 99.0 %, secondary 99.0 %, finisher 99.5 %, flotation 98.2 % [2] | Recovery by particle size; bypass of fines; recycle loads |
| Utilities | Electricity and external water above | Compressed air for filters and flotation; circulating water |
| Consumables | Kiruna, per tonne of ore processed: 12.6 g fatty acid, 65 g sodium silicate, 2.6 g NaOH [1] | Grinding media and flocculant; reagents for the reference ore |
| Property model | Solid densities and mass balance are enough; no VLE or kinetics. Suggested solids: Fe3O4, Fe2O3, SiO2, one lumped silicate | Mineral analysis that closes on iron |

The stage recoveries multiply to 93 % (0.971 × 0.990 × 0.990 × 0.995 × 0.982 = 0.930), as the study states.
The Kiruna reagent rates are annual totals [1] divided by 23 Mt of ore; the year of the totals is not stated.

**Modelling.** Treat each separator as a two-outlet split with one recovery for magnetite and one for the other
solids. That reproduces a known plant but cannot predict what finer grinding would change. Whether core can
carry particle sizes was not tested.

**Hazards.** Dust with respirable silica in dry crushing and screening; tailings dam failure; noise and rotating
equipment; strong magnetic fields; alkali and amine handling in flotation. Abrasive slurry controls the
materials: lined mills, pumps and pipes. No material was selected.

## Open points

Decisions for a person:

1. Accept magnetite pellet feed as the first case, with hematite fines and lump as a second one.
2. Choose the concentrate grade: 68 % Fe as in the study, or about 69.4 % Fe to meet the pellets of `iron-steel-1`.
3. Choose the ore. Kiruna-type ore is high in phosphorus [1] and needs different flotation from
   the study's sulfur-bearing ore.
4. Choose site, capacity and power mix.

Evidence to find:

1. Paired ore, concentrate and tailings analyses with metered power from one operating plant.
2. Separate energy for filtration, and use of grinding media and flocculant.
3. An operating washing plant with its lump-to-fines ratio, power and water.
4. An operating flotation plant with reagents, slimes and water on one basis.
5. Tailings water that is lost for good: held in the pond, evaporated or seeped.

## Next deliverable

A **block flow diagram with a stream table** for the magnetite case: about ten blocks, two solids classes
(magnetite and the rest) and water with pond return. Accept it when solids, iron and water close, and when it reproduces
the 28.3 % yield and 93 % magnetite recovery of [2] on one ore basis. An inventory follows only after a
person has settled the four decisions above. No plant design or 3D work is proposed.

## Source register

All read on 2026-12-27, selectively. Facts and single figures only, in our own words; no table, figure or passage
is reproduced, and no right to republish the sources is assumed.

| # | Source | Sections used | Read status and limits |
|---|---|---|---|
| 1 | European Commission (2009), [Management of Tailings and Waste-Rock in Mining Activities, BREF](https://web.archive.org/web/2016/http://eippcb.jrc.ec.europa.eu/reference/BREF/mmr_adopted_0109.pdf) | §3.1.4.1 p. 174; §3.1.4.2 pp. 177–178; §3.1.4.5.1 pp. 194–195 | Read in the Internet Archive copy. Operating data from about 2001. Superseded by the [2018 BREF on extractive waste](https://ec.europa.eu/environment/pdf/waste/mining/MWEI%20BREF.pdf), which was searched and gives no iron-ore process balance. |
| 2 | BBA for Black Iron (2020), [Shymanivske, NI 43-101 preliminary economic assessment, amended](https://blackiron.com/wp-content/uploads/2021/07/202003-Black-Iron-Amended-PEA.pdf) | Table 13-17 p. 13-33; §17.1–17.4 pp. 17-1 to 17-11 (Tables 17-1, 17-2, Figure 17-3); Table 18-1 p. 18-5 | Read. Company design study, not operating data. |
| 3 | BBA for Champion Iron (2013), [Fire Lake North, NI 43-101 preliminary feasibility study](https://www.championiron.com/wp-content/uploads/2014/04/TechReport-Cnsltd-FireLakeNorth-NI43-101-ENG1.pdf) | §17.3–17.4 pp. 17-3 to 17-12 (Tables 17-1 to 17-4) | Read. Design values, partly assumed by its authors from similar plants. |
| 4 | US EPA, [Mining Industry Profile: Iron](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/iron.pdf) | §1.4.2 pp. 1-14 to 1-17 (Table 1-4); flotation part of the same section | Read. US practice of 1984–1991. |
| 5 | BCS for US DOE (2002), [Energy and Environmental Profile of the US Mining Industry, ch. 4](https://www.energy.gov/sites/prod/files/2013/11/f4/iron.pdf) | §4.3.2 pp. 4-9 to 4-12 (Table 4-4) | Read. Table 4-4 rejected, see [Energy](#energy). |
| 6 | Singh and Mehrotra (2007), [Iron ore resources and beneficiation practices](https://eprints.nmlindia.org/5900/1/1-16.PDF), National Metallurgical Laboratory | pp. 2, 9–10, 14 | Read. Indian plants. |
| 7 | Krishna et al. (2013), [Iron ore slimes from wash plant](https://www.ijert.org/research/fine-particle-processing-of-iron-ore-slimes-from-wash-plant-IJERTV2IS80121.pdf), IJERT 2(8) | pp. 207–208 | Introduction read. Weak source: it also gives 52–63 % Fe for the national slimes total. |
| 8 | Ferreira and Peres (2021), [Polyacrylamides in reverse cationic iron ore flotation](https://doi.org/10.1590/0370-44672020740104), REM 74(3) | §§1–2 pp. 391–392 | Read. Bench scale. |
| 9 | Chen et al. (2022), [Suspension magnetization roasting of mixed ore](https://doi.org/10.3390/su141610353), Sustainability 14, 10353 | §§2.1, 4.4, conclusions | Read. 24 h pilot run: 35.68 to 57.18 % Fe at 92.2 % recovery. |
| 10 | Jiu et al. (2023), [Conveyor bed magnetization roasting of siderite](https://doi.org/10.3390/pr11041020), Processes 11, 1020 | §2.1, heat and mass balance, conclusions | Read. Pilot scale, 600–800 kg/h. |

**Indexed through the issue only, not opened, no values used:** Ullmann's Encyclopedia,
[Iron, 1](https://doi.org/10.1002/14356007.a14_461.pub6),
[Flotation](https://doi.org/10.1002/14356007.b02_23.pub2) and
[Magnetic Separation](https://doi.org/10.1002/14356007.b02_19).
