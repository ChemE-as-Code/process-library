# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Ammonium nitrate by pressure neutralisation, issue ChemE-as-Code/process-library#609, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties, equipment list, hazards at concept level and a preliminary gate-to-gate LCI. Out of
scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at fc30ffac with the core pin v1.13.0, and the
manifest-only entry of this folder (`process.yaml`, `README.md`, two hand-written Tier 1 LCI
datasets, solid AN and CAN, from LVIC-AAF BREF chapter 9 values). This change keeps the entry's
id, coverage rank (21), family and registry slug, models **fertiliser-grade AN prills** at Tier 2
(D-001) and replaces the solid AN dataset by the dataset generated from the flowsheet (the git
history keeps it). The **CAN dataset stays**, hand-written at Tier 1, beside it (D-001, review of
PR #611). Templates: `propylene-oxide-1`, `adipic-acid-1` and `terephthalic-acid-1`
(upgrades in place, balance-output script), `nitric-acid-1` (the acid's producer). Requires
cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission, JRC (2007) Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals - Ammonia, Acids and Fertilisers (LVIC-AAF BREF), chapter 9, https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf | 9.1 products (AN 33.5 to 34.5 % N, CAN below 28 % N, plants of a few hundred to 3600 t/d); 9.2.1 to 9.2.7: 50 to 70 wt% acid and gaseous ammonia, neutralisation, evaporation (below 1 % water for prilling, up to 8 % for some granulation; saturated steam to avoid decomposition), process steam purification (demisters, scrubbers acidified with nitric acid), prilling (ammonia scrubbed, miniprills, sub-micron fume) and granulation (less air to treat), cooling (bulk-flow plate cooler), conditioning; 9.2.2: a 4 bar neutraliser holding 76 % is at 180 degC, temperature limited by recycled condensate or weaker acid, pH and temperature control, impurity control, pipe reactor (4 to 7 bar at the head, about 1 bar in the separator; 63 % acid preheated to 60 degC gives 97 % solution); Table 9.3 energy (solid AN: 25 to 60 kWh/t, 0 to 50 kg/t steam; 0.7 GJ/t European average, 0.09 to 0.22 GJ/t modern plants); Table 9.4 emissions to air (AMI Linz, DSM Geleen, Terra Severnside 30 g/t from a prilling tower with state-of-the-art abatement, Terra Billingham 400 g/t from prill towers and coolers); Tables 9.5, 9.6 water; Table 9.7 decomposition parameters (impurity limits: organics below 100 ppm carbon, chloride below 300 ppm, Cu, Zn, Mn, Fe, Cr below 50 ppm, nitrite below 200 ppm); Table 9.8 (Uhde 2003: new plants, 60 % acid to 96 % solution: 213 kg ammonia, 789 kg acid; steam import 130, 10 and 52 kg/t for vacuum, 2 bar and 4 bar neutralisation, 4 bar exporting 240 kg/t; electricity 2.0 to 4.8 kWh/t); 9.4.2 absorption chilling on 125 to 130 degC process steam; 9.4.4 condensate treatment (stripping, distillation, reverse osmosis; ion exchange with safety concerns) and outlets; 9.5 BAT | read (PDF text, 2026-12-03); EU document, reuse with attribution (Commission Decision 2011/833/EU), facts only | D-001 to D-010, benchmarks |
| SRC-2 | EFMA (2000) Best Available Techniques for Pollution Prevention and Control in the European Fertilizer Industry, Booklet No. 6 of 8: Production of Ammonium Nitrate and Calcium Ammonium Nitrate (Fertilizers Europe), https://www.fertilizerseurope.com/wp-content/uploads/2019/08/Booklet_6_final.pdf | 1 introduction (EC fertiliser requirements: combustible material below 0.2 % above 31.5 % N, pH of a 10 % solution above 4.5, chlorine below 0.02 %; waste heat for the ammonia's latent heat); 2.1 neutralisation (preheat from an enthalpy balance; two-stage or single-stage; alarms backed by independent trips, water drench; steam with a few thousand ppm ammonia and AN, a few hundred with careful design; acid added to the scrubbers); 2.1.3 condensate treatment (stripping, distillation, reverse osmosis, ion exchange with safety concerns); 2.2 evaporation (below 1 % water for prilling; ammonia lost and replaced before solidification); 2.3 prilling and granulation (irrigated candle filters, at least EUR 3.75 million for 1500 t/d; shroud collecting about 30 % of the air; candle filters to 15 mg/m3); 4.1 inputs (25 to 60 kWh/t for a new solid AN facility, 0 to 50 kg/t steam, up to 170 kg/t export for solution only); 4.3 emissions unabated (up to 2 kg/t dust and ammonia each to air; 6 and 3 kg/t N to water); 6 major hazards (fire, decomposition: melts at 169 degC, up to about 250 degC mainly N2O and water, above 300 degC N2, NO, NO2; catalysts of decomposition: acids, chlorides, organics, chromates, Mn, Cu, Ni salts, Zn, Cu, Pb; alkaline conditions suppress it, ammonia a major safeguard; explosion by heating under confinement, pump explosions; hot solutions 120 to 180 degC); 8.1 achievable levels for new plants (prill towers 15 mg/Nm3 dust, 10 mg/Nm3 ammonia; in total at most 0.5 kg dust and 0.2 kg ammonia per t; water 0.2 kg N/t; no solid waste); 8.3 costs (condensate concentrate 5 to 30 % of the flow; prill tower fan up to 70 kWh/t when all air goes to ground level) | read (PDF text, 2026-12-03); trade association booklet, openly downloadable, facts only | D-001 to D-010, benchmarks |
| SRC-3 | US 4,645,656 A, Pouilliart, R. V. and Van Hecke, F. C. (priority LU 84636, 1983-02-08; granted 1987-02-24), Process and apparatus for the production of ammonium nitrate, https://patents.google.com/patent/US4645656A/en | heat available from neutralising 54 to 60 wt% acid with gaseous ammonia about 104 MJ/kmol; reaction under 3 to 10 bar, loop at about 4.6 bar, temperature limited to 180 degC; ammonia and acid preheated to about 65 degC, acid preheat limited to about 70 degC; flash to about 1 bar; 95 % solution from the reaction heat, autothermal at 54 % acid; ammonia slightly in excess in the reactor, neutralised downstream; clean 5 bar steam in a kettle | read (Google Patents, via a fetch summary of the full text, 2026-12-03); expired patent, facts only | D-003, D-004, D-005 |
| SRC-4 | Pacific Environmental Services for US EPA (1996) Background Report, AP-42 Section 6.8 (now 8.3), Ammonium Nitrate Fertilizer, https://www.epa.gov/sites/production/files/2020-09/documents/final_background_document_for_ammonium_nitrate_section_8.3_pdf.pdf | 2.2: melt of 95 to 99.8 % at about 149 degC from the concentrator; low-density prills from 95 to 97.5 %, high-density (fertiliser) prills from 99.5 to 99.8 % melt; drum granulation from 99.0 to 99.8 %; product leaves the solids formation at 66 to 124 degC; Table 2.3-1 emission factors (high-density prill towers 1.59 kg/Mg particulate uncontrolled, 0.60 controlled; coating 0.02 and bulk loading 0.01 kg/Mg) | read (PDF text, 2026-12-03); US government work, facts only | D-005, D-007, D-010 |
| SRC-5 | processes/ammonia-1, nitric-acid-1, npk-fertilizers-1 (this library) | ammonia-1's refrigerated liquid ammonia at 240.15 K and 110 kPa(a); nitric-acid-1's 60 wt% acid at 313.15 K and 500 kPa(a); npk-fertilizers-1 makes AN solution and calcium carbonate as co-products (not consumers of AN) | library, internal | D-003, D-010 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); formation enthalpies NH3 gas (ATcT), HNO3 liquid and NH4NO3 solid (CRC); ammonium nitrate's melting point (442.85 K) and heat of fusion (5.86 kJ/mol); CRC's solid heat capacity of NH4NO3 (139.3 J/(mol K)) and liquid heat capacity of HNO3 (109.9 J/(mol K)); the Dadgostar-Shaw estimate of liquid NH4NO3 (137.1 J/(mol K) at 420 K); water's and ammonia's heats of vaporization, vapour pressures and heat capacities (HEOS fits) | open-source packages queried 2026-12-03; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (ATcT, CRC, the HEOS correlations) were not read here | materials, reactions, scripts/balance.py, D-004, D-008 |
| SRC-7 | NBS Tables of Chemical Thermodynamic Properties (Wagman et al. 1982, J. Phys. Chem. Ref. Data 11 Suppl. 2) for the enthalpies of HNO3 and NH4NO3 in water | - | downloaded, but a scanned PDF without text: not read; named for the next stage (heats of dilution and solution, L-2) | leads only |
| SRC-8 | Laurent, B. (Kemira, 2002) Straight ammonium nitrate fertilizer granule-prill stabilization: theoretical possibilities. IFA Technical Conference, Chennai, 24-27 September 2002, https://www.fertilizer.org/wp-content/uploads/2023/01/2002_tech_laurent.pdf | section 1.3.1, Table 4: the crystal forms of AN on cooling with their transition temperatures and heats: melt to I at 169.6 degC (heat of fusion 16.75 to 18.3 kcal/kg), I to II at 125.2 degC (13.25 kcal/kg), II to III at 84.2 degC (4.03 kcal/kg), III to IV at 32.3 degC (5.08 kcal/kg); section 1.3.2: form II can pass directly to IV at about 51 degC (5.56 kcal/kg) | read (PDF text, 2026-12-03); IFA conference paper, openly downloadable, facts only | D-007, scripts/balance.py |

## D-001 Product, route and boundary (2026-12-03)

Decided: **fertiliser-grade ammonium nitrate as high-density prills**, made by neutralising 60 wt%
nitric acid with gaseous ammonia in a single-stage pressure neutraliser, concentrating the
solution with the heat of neutralisation, finishing it to a 99.7 wt% melt and prilling it. This
is the route by which essentially all AN is made (SRC-1 9.2.1, SRC-2 section 1: made
exclusively from gaseous ammonia and aqueous nitric acid). The boundary is the plant gate: liquid
ammonia and 60 wt% acid from their producers, air, MP steam, power and cooling water from the
site; the cleaned prill tower air to atmosphere, the clean condensate to the site's biological
treatment.

Product grade, decided against the alternatives:
- **Fertiliser AN prills** (chosen): the main marketable solid AN (33.5 to 34.5 % N, SRC-1 9.1);
  high-density prills from a 99.5 to 99.8 % melt need no dryer (SRC-4); prilling is used in many
  AN plants (SRC-1 9.2.5) and its emissions (fume and ammonia from a tall air-cooled tower) are
  the plant's main air issue, so the entry shows them. Counted as 99.7 wt% NH4NO3 with 0.3 wt%
  water, 34.9 % N: the stabiliser and coating that bring commercial grades to 33.5 to 34.5 % N
  are cut off (D-010).
- **Granulated AN** at Tier 2: granulation needs recycle loops, a drier and screens (SRC-1
  9.2.5.2) that core cannot model as solids; it treats far less air (the BREF's environmental
  advantage). Not modelled here; since January 2027 it is its own entry,
  `ammonium-nitrate-granulated-1` (#3133), with the screens as a splitter.
- **CAN** (calcium ammonium nitrate) is a different product and **stays at Tier 1**: the
  hand-written dataset `lca/datasets/calcium-ammonium-nitrate-granulation.yaml` of the
  manifest-only entry (about 27 % N, limestone filler, LVIC-AAF BREF chapter 9 values) is kept
  unchanged beside the generated `lca/dataset.yaml`, with its own keys, mappings (ammonia-1,
  nitric-acid-1, background limestone and steam) and benchmarks. Removing it would have left
  `calcium-ammonium-nitrate` without a producer, a maintainer's decision this upgrade does not
  take (review of PR #611). Its AN is made inside the dataset from ammonia and nitric acid: it has
  no AN input, so it cannot link to the prills' dataset without being rewritten, and it is left
  as it is. Later, CAN can be derived from this flowsheet's AN: the 95 % solution of E-201 mixed
  with ground limestone or dolomite and granulated (SRC-1 9.2.5, SRC-2 2.3), or fed by
  npk-fertilizers-1's AN solution and calcium carbonate; a Tier 2 CAN design is an open input.
- **Technical (low-density, porous) AN** for explosives: from a 95 to 97.5 % melt with a dryer
  (SRC-4); a different market with its own safety regime; not modelled.
- **AN solution** only: no finishing; not modelled.

The folder id `ammonium-nitrate-1` stays (it is the Atlas URL and never changes, CONTRIBUTING),
as do the coverage rank, the family and the registry grade `ammonium-nitrate/solid`.

**Consumers.** Every `processes/*/lca/mappings.yaml` and every LCA file of the library was searched
for ammonium nitrate (slug, name, NH4NO3, CAS): no plant consumes it. npk-fertilizers-1 makes AN
solution as a co-product; caprolactam-1 carries some in a purge. No link changes.

## D-002 Capacity, product and operating hours (2026-12-03)

62.5 t/h of prills, 500 kt/a in 8000 h, 1500 t/d (ASSUMED). EU plants run from a few hundred to
3600 t/d (SRC-1 9.1, SRC-2 section 1); 1500 t/d is EFMA's example size for the prill tower's
candle filters and the condensate treatment costs (SRC-2 2.3.1, 8.3). The design case is one
steady state; start-up, shutdown and turndown are not modelled.

## D-003 Feeds (2026-12-03)

- **Ammonia** from ammonia-1 as refrigerated liquid (240.15 K, SRC-5), pumped to 700 kPa(a),
  vaporised at 287 K and superheated to 320 K in E-101 on the condensing vapour of the vacuum
  evaporator (waste heat, as SRC-2 section 1 asks). Taken as pure: the inerts a real ammonia
  carries are vented from the neutraliser (emission exclusion, D-010).
- **Nitric acid** from nitric-acid-1 at 60 wt% (313.15 K, SRC-5), inside the 50 to 70 % the BREF
  names and the "around 60 %" of SRC-2 4.1. Preheated to 333.15 K (60 degC) in E-102 on the same
  vapour: the preheat of the BREF's pipe reactor (SRC-1 9.2.2) and under SRC-3's limit of about
  70 degC. With these feeds the neutraliser has heat to spare, and the BREF's way of limiting its
  temperature (weaker acid or recycled condensate, SRC-1 9.2.2) is not needed: the spare heat goes
  to the evaporator (D-005).
- **Ammonia excess**: 1.0005 mol per mol of acid at the neutraliser (spec `ammonia`, ASSUMED):
  SRC-3 keeps the ammonia slightly in excess and neutralises it downstream; the alkaline side is
  the safe side (SRC-2 section 6.1). The excess leaves with the process steam (90 %) and the
  solution and is neutralised with acid in R-201 (D-006).
- **Ammonia to the melt**: 0.04 wt% free ammonia dosed before the prill tower (spec `dosing`,
  ASSUMED amount): SRC-2 2.2 says the ammonia lost in evaporation is replaced before
  solidification (pH above 4.5 for the EC grade, SRC-2 section 1).
- **Acid to the two neutralisations of free ammonia**: 1.05 mol per mol in R-201 and R-301 (specs
  `condensate-acid`, `scrubber-acid`, ASSUMED). The propagate converges the condensate's ratio to
  1.0447 (inside the flowsheet's tolerance); the effect is 0.2 kg/h of acid.

## D-004 Reaction model and heat of reaction (2026-12-03)

NH3 + HNO3 -> NH4NO3, complete on the acid in R-101 (`NEU`), and the same reaction on the ammonia
as key in R-201 and R-301 (`NEA`). Fast and complete in the liquid; a conversion step, no kinetics
(SRC-1 9.2.1, SRC-2 4.1).

**Heat of reaction: -104 MJ/kmol at 298.15 K** (SRC-3: the heat available from 54 to 60 wt% acid
and gaseous ammonia). Our reading: ammonia as a gas, the acid in its aqueous solution, the salt in
the concentrated solution the neutraliser makes; the patent states no reference state. It lies
below the 145.6 MJ/kmol of the formation enthalpies (ammonia gas, liquid HNO3, solid NH4NO3,
SRC-6) by the acid's heat of dilution and the salt's heats of fusion and solution, which are
inside it.

Check (scripts/balance.py): the BREF's pipe reactor makes a 97 % solution from 63 % acid preheated
to 60 degC without evaporation (SRC-1 9.2.2). On this heat of reaction, the liquid heat capacities
of materials.yaml and water's heat of vaporization at 453 K, the heat available (114.1 MJ/kmol)
is 0.8 % below the heat that needs (115.0): the value reproduces the BREF's statement within the
outlet temperature, which the BREF does not give (taken as 453 K).

## D-005 Neutraliser, separator and evaporation (2026-12-03)

- **R-101 and D-101**: a single-stage pressure neutraliser with a circulation loop, 400 kPa(a)
  and 453.15 K, the solution held at 76 wt% (SRC-1 9.2.2: 4 bar, 76 %, 180 degC; "4 bar" read as
  absolute, ASSUMED). 180 degC is also the temperature limit (SRC-3) for safety (D-009). Single
  stage instead of two (acid first stage, neutral second): simpler and cheaper (SRC-1 9.2.2); the
  two-stage neutraliser's lower ammonia loss matters less here, because the steam's ammonia is
  neutralised in the condensate (D-006). D-101's water split (0.39835 of the inlet water to the
  steam) is the share for 76 % (L-1); 90 % of the free ammonia and 300 ppm(wt) of AN droplets go
  with the steam (ASSUMED within "a few hundred ppm", SRC-2 2.1.1). Steam: 13.0 t/h, 0.21 t per t
  of prills.
- **E-201**, vacuum evaporator, two falling-film stages at 30 kPa(a) (ASSUMED): to 95 wt% at
  423.15 K (150 degC, about the 149 degC melt of SRC-4's concentrators). 95 % is what pressure
  neutralisation reaches without additional energy (SRC-1 9.4.3; SRC-3). Its heat, 11.0 MW, comes
  from the neutraliser's loop (Q04, 7.0 MW, core's conversion-step duty) and the process steam
  (Q11, 4.0 MW): the loop's 453 K bundle drives the second stage, the 417 K steam the first,
  which runs at a lower concentration. The two stages are one step (their split is an open input).
  The scrubber liquor and the RO concentrate join its feed (M202).
- **E-202**, final concentrator to a 99.7 wt% melt at 448.15 K (SRC-4: 99.5 to 99.8 % for
  high-density prills; SRC-1 9.2.3: below 1 % water), on saturated MP steam at 1200 kPa(a)
  (461 K): saturated steam at a controlled temperature, so the melt cannot be overheated (SRC-1
  9.2.3, D-009). 2.59 MW, 75 kg of steam per t.
- Temperatures and pressures of the evaporators are ASSUMED: no vapour-liquid or solid-liquid
  equilibrium of ammonium nitrate solutions is modelled (L-2). The concentrations are the design
  inputs, set by hand on the splits (L-1).

## D-006 Process steam and condensate (2026-12-03)

- **E-203** condenses the process steam (400 kPa(a), 417 K), heating E-201's first stage (Q11);
  the surplus, 3.9 MW, goes to cooling water (Q05). Using it is the BAT direction (SRC-1 9.5:
  steam export, chilling, condensate treatment); a clean-steam kettle as in SRC-3 or the 4 bar
  plant of SRC-1 Table 9.8 (240 kg/t export) is the next-stage option, not modelled.
- **E-204** condenses E-201's vapour (near 342 K) and gives 5.5 MW to the ammonia vaporiser and
  1.2 MW to the acid preheater; 7.3 MW to cooling water (Q06).
- The condensates (36.6 t/h, about 1000 ppm(wt) AN and 180 ppm(wt) free ammonia) are joined and
  their ammonia **neutralised with nitric acid in R-201** (SRC-2 4.3: ammonia in the drain
  normally neutralised; SRC-1 Table 9.9: acidic treatment of the process steam), cooled to 313 K
  (E-206) and **cleaned by reverse osmosis (C-202)** (SRC-1 9.4.4, SRC-2 2.1.3): 90 % of the water
  to the permeate, the concentrate (10 %, inside SRC-2's 5 to 30 %) with 99 % of the salt back to
  the evaporator (ASSUMED rejections). Ion exchange was rejected (SRC-2: nitrated resins are a
  hazard); steam stripping removes ammonia but not nitrate (SRC-2 8.3 iv).
- The permeate (11 mg/kg AN) feeds the prill tower scrubber (SRC-1 9.4.4 names the scrubbing
  section as an outlet) and the rest, 0.52 t per t of prills, goes to biological treatment (BAT,
  SRC-1 9.5): 2 g N per t against EFMA's 0.2 kg N/t for new plants (SRC-2 8.1.2). Reuse as
  nitric acid absorber water or boiler feed is an option (SRC-1 9.4.4), not linked, because it
  would couple this dataset to nitric-acid-1's water balance.

## D-007 Prilling, abatement and cooling (2026-12-03)

- **PT-101**, prill tower: the 448 K melt sprayed against rising ambient air; prills leave at
  373 K (SRC-4: 66 to 124 degC), the air at 333 K (ASSUMED). The air, 458 t/h (356 000 Nm3/h,
  5.63 kg N2 per kg AN, spec `air`), follows from the tower's heat balance in scripts/balance.py:
  4.51 MW from the melt's sensible heat, its heat of fusion and one solid heat capacity (SRC-6) and
  the heat of the I/II crystal transition at 125.2 degC (13.25 kcal/kg, SRC-8), which the prills
  cross before 373 K; the transition adds about a quarter to the air (review of PR #611). The
  ratio is entered by hand (L-1). The II/III transition at 84.2 degC (4.03 kcal/kg) falls in the
  prill cooler E-301 and is counted there; III/IV at 32.3 degC is not reached at 313 K.
- **Uncontrolled emissions**: 1.6 kg of AN dust and fume per t to the air (SRC-4 Table 2.3-1,
  high-density prill towers, 1.59 kg/Mg) and all of the melt's free ammonia (0.4 kg/t, ASSUMED).
- **S-301 and R-301**: the whole tower air through a wet scrubber acidified with nitric acid and
  irrigated glass-fibre candle filters (SRC-1 9.2.5.1, Table 9.10; SRC-2 2.3.1), to 15 mg/Nm3 AN
  and 10 mg/Nm3 ammonia (SRC-2 8.1.1: 15 and 10 mg/Nm3 for prill towers of new plants): 85 g of
  dust and 57 g of ammonia per t, inside SRC-2's totals of 0.5 and 0.2 kg/t. The shares (5.35 % of
  the dust and 14.2 % of the ammonia reaching the air) are set to these levels for the
  flowsheet's air (ASSUMED; the script prints them, L-1). The scrubbing water is permeate (spec `scrub-water`: 30 wt% AN in
  the liquor, ASSUMED); the liquor's ammonia is neutralised (R-301) and the liquor returns to the
  evaporator. EFMA's shroud (about 30 % of the air to the candle filters) would cut the fan power
  but is not chosen: the whole air is treated. SRC-2 8.3 i puts the fan for bringing all prill
  tower air to ground-level abatement at up to 70 kWh/t; here 10.3 kWh/t at an ASSUMED 4 kPa
  through tower, scrubber and candle filters, so the fan power is at the low end and an open input.
- **E-301**: bulk-flow plate cooler on cooling water to 313 K (SRC-1 9.2.6 and BAT 9.5: plate bank
  cooling, no air, no dust), 2.11 MW with the II/III transition. Screening, conveying, coating and
  loading are outside this flowsheet and declared as a cut-off (D-010).
- The scrubbed air's cooling and humidification are not modelled (L-3).

## D-008 Heat and power: every energy flow (2026-12-03)

Enthalpy basis of scripts/balance.py: each component as a liquid at 298.15 K with materials.yaml's
constant liquid heat capacities (the basis of core's conversion-step duty), ammonia, nitrogen and
oxygen as gases, water vapour with its heat of vaporization at its temperature, the prills with
the heat of fusion, the solid heat capacity (SRC-6) and the heats of the crystal transitions they
cross (SRC-8).

| stream | what | kW | from |
|---|---|---|---|
| R-101 | heat of reaction | 22 444 | 104 MJ/kmol x 776.7 kmol/h |
| Q03 | R-101 to D-101: the process steam boiled at 453 K | 7 274 | script |
| Q04 | R-101's loop to E-201 | 6 991 | core (conversion duty, less Q03) |
| Q11 | process steam (E-203) to E-201 | 3 985 | script: E-201's need less Q04 |
| Q05 | E-203 surplus to cooling water | 3 900 | script |
| Q01, Q02 | E-204 to the ammonia vaporiser and the acid preheater | 5 504, 1 240 | script |
| Q06 | E-204 to cooling water | 7 270 | script |
| Q07 | MP steam to E-202 | 2 587 | script |
| Q08, Q09, Q10 | E-205, E-206, E-301 to cooling water | 2 141, 2 270, 2 112 | script |
| Q12, Q13 | R-201, R-301 to cooling water | 45 in all | core (conversion duties) |
| P1 | fans, 121 m3/s at 4 kPa, efficiency 0.75 (ASSUMED) | 644 | script |
| P2 | pumps (efficiency 0.65), the neutraliser loop (10 times the solution at 300 kPa), the RO pump (3 MPa), 60 kW of vacuum pumps (all ASSUMED) | 233 | script |

The rest of R-101's heat warms the feeds to 453 K. The plant's energy balance closes to 0.05 %
(scripts/balance.py). Per t of prills: MP steam 41.4 kWh (75 kg), electricity 14.0 kWh, cooling
water 284 kWh. No heat leaves as steam export. Cooling water: 25/35 degC (ASSUMED).

## D-009 Hazards and safeguards (concept level) (2026-12-03)

Ammonium nitrate is an **oxidiser** (UN transport classification above set AN contents, SRC-1
9.1, SRC-2 section 1) that can **decompose**, and under heat and confinement or with contaminants,
**explode** (SRC-2 section 6). The hazards and the standard safeguards named in the open sources,
at concept level (no HAZOP, no SIL; skill `process-safety` not run beyond the screening):

- **Decomposition at high temperature.** AN melts at 169 degC; above it, it decomposes, up to
  about 250 degC mainly to N2O and water, above 300 degC also to N2, NO and NO2, exothermic and
  irreversible; free escape of the ammonia and nitric acid vapours limits the temperature, their
  confinement does not and a runaway follows (SRC-2 6.1). Here the neutraliser runs at its limit
  of 180 degC (SRC-1 9.2.2, SRC-3) only because the acid's water boils: `cheme process
  reactor-hazards` gives an adiabatic rise of 321 K on the liquid basis (MTSR 653 K) if no water
  boiled, far beyond decomposition. Safeguards: the temperature held by the pressure (boiling) and
  the acid strength; pH and temperature control with reliable, routinely tested equipment; alarms
  backed by independent trips and a **water drench** of the neutraliser (SRC-2 2.1.1); the melt
  and the final concentrator heated only by **saturated** steam at a controlled pressure (SRC-1
  9.2.3), 1200 kPa(a) (461 K) here. The neutraliser's relief must stay open: building pressure can
  cause a physical explosion and pressure must always be relievable (SRC-1 Table 9.7). MTT and
  TD24 need calorimetry (open input, L-4).
- **pH.** Acidic AN solutions are less stable than alkaline ones; alkalinity, and ammonia in
  particular, is a major safeguard (SRC-1 9.2.2, SRC-2 6.1). Hence the slight ammonia excess in the
  neutraliser and the ammonia dosing of the melt (D-003). R-201 and R-301 run slightly acid on
  dilute solutions (below 1 % AN in R-201, 30 % in R-301) at 323 to 366 K, far from
  decomposition; their acid dosing is ratio-controlled to the ammonia (D-006, D-007).
- **Contamination.** Organics (below 100 ppm carbon on AN), chlorides (below 300 ppm), heavy
  metals (Cu, Zn, Mn, Fe, Cr below 50 ppm) and nitrite (below 200 ppm) catalyse decomposition
  (SRC-1 Table 9.7; SRC-2 6.1 adds chromates, Ni, Pb). Safeguards: raw material control, no copper,
  zinc or their alloys in AN service (equipment list), no organic anticaking agent recycled to the
  neutraliser (screenings not recycled, SRC-1 9.2.2), no ion-exchange resin that could be nitrated
  or reach the process (D-006), oil-free pumps and seals; the EC grade limits combustible matter to
  0.2 % (SRC-2 section 1).
- **Confinement and pumps.** AN heated under confinement can detonate; AN pumps have exploded with
  no or too little flow, poor design, maintenance or contamination (SRC-2 6.1). Safeguards: low-flow
  and high-temperature trips on the solution and melt pumps (SRC-2 6.1), no dead legs or closed
  heated sections, drained lines when stopped (next stage).
- **Fire.** AN does not burn but supports and intensifies fires and cannot be smothered (it
  supplies its own oxygen); hot solution can ignite rags and wood (SRC-2 6.1). Safeguards:
  housekeeping, no combustibles near hot AN, storage per national rules (SRC-2 6.2), outside this
  boundary.
- **Toxic and corrosive materials.** Ammonia (liquid at 240 K and gas at 650 kPa(a), toxic),
  nitric acid 60 wt% (corrosive, NOx fumes) and the decomposition's NOx and N2O; hot AN solutions
  of 120 to 180 degC cause burns (SRC-2 6.1, 7).

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from lca/lca.yaml: one product (the prills), no allocation.
- Linked in lca/mappings.yaml: the liquid ammonia to ammonia-1 (`product:NH3`), the 60 wt% acid to
  nitric-acid-1 (`product:ACID`, by mass of solution) and the MP steam as heat; electricity,
  cooling water and the effluent through the shared mappings. The air is free.
- Emissions to air by component: ammonia (characterised in the crosswalk) and AN dust, which stays
  a gap: the crosswalk has no particulate identity yet (as ethylene-1's emission:PM). Nitric acid
  and water are zero in the design case.
- Not counted: the electricity of screening, conveying, coating and loading (cut-off
  `product-handling`: not in this flowsheet, no open figure), the anticaking agent and coating,
  the RO membranes and the candle filter elements (cut off without amounts); N2O from AN
  decomposition (no open figure; an emission exclusion);
  the neutraliser's inert vent, the vacuum vents, the dust of screening, coating and loading,
  fugitive losses and tank breathing (emission exclusions). The effluent's nitrogen goes with the
  shared wastewater mapping by mass, without its nitrate (the crosswalk's water flows do not
  carry it).
- Changed from the manifest-only entry: the solid AN dataset is replaced by this one (its
  ammonia and acid links stay, now on the flowsheet's keys). The CAN dataset
  (`lca/datasets/calcium-ammonium-nitrate-granulation.yaml`) is kept unchanged at Tier 1 with its
  own keys and links (feed:ammonia to ammonia-1, feed:nitric-acid to nitric-acid-1, feed:limestone
  and feed:steam to the shared entries) and its CAN benchmarks; it is not part of lca/lca.yaml's
  study. Its AN is made inside it, so it does not link to the prills (D-001).

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S01, S05, S23, the splits of SP101, SP102, SP202 and every flow and composition but the feeds' | propagate: seven specs, R101, R201, R301, separators, tears S29 and S31 | reactions.yaml, the splits, the targets |
| Q04, Q12, Q13 | propagate: conversion-step duties | the heat of reaction, the liquid heat capacities, the temperatures of S10, S11, S28 to S31, Q03 |
| Q01 to Q03, Q05 to Q11, P1, P2, the temperatures of S10, S15, S30, S31 | scripts/balance.py | any stream (rerun the script after propagate, write its values, then propagate again for Q04) |
| the water splits of D101, E201, E202 and the air ratio | by hand from the script's printout (L-1) | the targets or the recycles |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with seven design specifications: a feed's flow for an annual product and for a molar
  ratio, three splitter outlets for a mass fraction and for molar ratios across streams, the air
  for a mass ratio (ADR 0070)
- `recovery:` component separators on six steps (ADR 0070)
- `tears:` on two streams, converged with the specifications (ADR 0060)
- `reactor: conversion` with the heat leaving through a step-to-step energy stream named by
  `energy_port` and a second, given energy stream subtracted (ADR 0059)
- `cheme process reactor-hazards` for the adiabatic rise and the MTSR

## Core limits hit (each a candidate core issue)

- **L-1** A design specification cannot vary a separator's recovery: the water splits of D101,
  E201 and E202 are set by hand to the concentrations 76, 95 and 99.7 wt%, and the air ratio to
  the prill tower's heat balance; the script prints the shares that hit the targets. The same
  limit as adipic-acid-1's (core#401, open). An energy target (core#409, open: a spec that varies
  a feed until a heat balance closes) would remove the air's hand entry. This case is still to be
  added to both issues.
- **L-2** No property model for aqueous ammonium nitrate (an electrolyte, refused by `process
  simulate`): no boiling points, no crystallisation temperature, no heats of dilution or solution
  beyond the heat of reaction, and no solid phase: the prills' heat (fusion, the crystal
  transitions from SRC-8, one solid heat capacity for every crystal form) is counted in the script.
  Temperatures of the evaporators and the prill tower are ASSUMED from the sources; the script uses
  constant heat capacities.
- **L-3** A component separator has no energy balance: the prill tower scrubber's outlet
  temperatures and the air's humidification are ASSUMED (no water to the air).
- **L-4** reactor-hazards gives no MTT without heats of vaporization at the neutraliser's pressure
  and no TD24 without calorimetry of AN decomposition; an open input more than a core limit.

## Open inputs

- A Tier 2 CAN (granulation) design, from this flowsheet's AN or npk-fertilizers-1's AN solution
  and calcium carbonate, to replace the Tier 1 CAN dataset (D-001).
- The electricity of product handling (cut off) and the prill tower fans' pressure drop (D-007).
- Boiling and crystallisation points of AN solutions for the evaporators' pressures and
  temperatures; the split between E-201's two stages (D-005, L-2).
- Heats of dilution of nitric acid and of solution of AN (SRC-7) to check the 104 MJ/kmol (D-004).
- Use of the surplus process steam (clean-steam export or chilling) and the evaporator vapour
  (D-006).
- The RO's rejections and power; the condensate's reuse in the nitric acid plant (D-006).
- The prill tower's air and its shroud; the scrubber's water and air balance (D-007, L-3).
- N2O from decomposition in the neutraliser and the melt (D-010).
- MTT and TD24 by calorimetry; a HAZOP of the neutraliser and the melt pumps (D-009).
