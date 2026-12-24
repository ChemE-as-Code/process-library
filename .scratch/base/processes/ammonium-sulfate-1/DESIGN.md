# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Ammonium sulfate by direct neutralisation, issue ChemE-as-Code/process-library#613, a continuous
Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by core, duties,
equipment list, hazards at concept level and a preliminary gate-to-gate LCI. Out of scope here:
P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0, and the
manifest-only entry of this folder (`process.yaml`, `README.md`, one hand-written Tier 0 LCI dataset
`ammonium-sulfate-neutralisation`, a stoichiometric screening with US EPA dryer dust, an NBS
enthalpy balance and an ASSUMED electricity analogue). This change keeps the entry's id, coverage
rank (43), family and registry slug, and replaces the Tier 0 dataset by the dataset generated from
the flowsheet (D-012). The git history keeps it. Templates: `ammonium-nitrate-1` (#611, the same
kind of plant: ammonia neutralised with an acid, its heat used to evaporate water),
`potassium-chloride-1` and `bisphenol-a-1` (core's crystallizer, centrifuge and dryer models),
`vcm-1` (an upgrade in place with a balance-output script). Requires cheme-as-code 1.13
(plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US EPA (1993, reformatted 1995) AP-42, Compilation of Air Pollutant Emission Factors, 5th ed., Vol. I, section 8.4 Ammonium Sulfate, https://gaftp.epa.gov/ap42/ch08/s04/final/c08s04_1995.pdf | 8.4.1 (US production 1991, about 35 plants); 8.4.2: about 90 % of production by three routes (caprolactam by-product, synthetic, coke-oven by-product), the rest from nickel and methyl methacrylate manufacture and sulfuric acid tail-gas scrubbing; synthetic: anhydrous ammonia and sulfuric acid combined in a reactor; liquor circulated through an evaporator, crystals separated in a centrifuge, 1 to 2.5 wt% moisture after it, dried in a fluidized-bed (continuously steam heated) or rotary dryer; about 0.05 % of a heavy organic as anticaking agent at synthetic plants; dryer exhaust through a wet scrubber that reclaims product; screening enclosed; 8.4.3: the dryer exhaust carries nearly all the particulate, evaporation, screening and handling are not significant sources, fluidized-bed dryers emit more than rotary ones (higher gas velocity), wet scrubbers recycle the dust in process liquor; Table 8.4-1: fluidized-bed dryers 109 kg/Mg uncontrolled and 0.14 kg/Mg with a wet scrubber (rating C), rotary dryers 23 and 0.02 kg/Mg (the latter rating A) | read (PDF text, 2026-12-03); US government work, facts only | D-001, D-006, D-010, benchmarks |
| SRC-2 | UNIDO, fertilizer manual chapter VIII, Ammonium Salts, Nitric Acid, and Nitrates (UNIDO Open Archive document 19836, undated, literature to 1992), https://downloads.unido.org/ot/48/19/4819811/15001-20000_19836.pdf | Ammonium sulfate: by-product sources (coke-oven gas, caprolactam); Table 1, properties of pure ammonium sulfate (molar mass 132.14, 21.2 % N; specific heat of the solid 0.345 at 91 degC; of saturated solutions 0.67 at 20 degC and 0.63 at 100 degC; heat of crystallization 11.6 per kg in a 42 % solution, printed as cal/kg; decomposes above 280 degC; pH 5.0; bulk density 962 kg/m3; stoichiometric requirements 0.2578 t ammonia and 0.7422 t sulfuric acid per t; critical relative humidity 81.1 %; solubility 70.6 g/100 g water at 0 degC and 103.8 at 100 degC); production methods; crystallization technology (nuclei and growth, washing with water or weak ammonia, rotary drier, fines redissolved); specifications (at least 20.5 % N, about 0.2 % free H2SO4 and 0.2 % free water; crystals 1 to 3 mm for direct use); Production Details: saturator-crystallizers under vacuum or at atmospheric pressure, heat of reaction removed by evaporating water of the acid or water added for temperature control; 2 NH3(g) + H2SO4(l) -> (NH4)2SO4(s), 67 710 cal/mol, about 2350 kcal per kg N; Krystal (Oslo) units: ammonia and acid into the slurry recycle line, flash at 55 to 58 cm of mercury, pH 3.0 to 3.5, free acidity 1.0 to 1.5 g H2SO4 per litre; atmospheric units at 63 to 66 degC; liquors corrosive, stainless steel or rubber-lined steel; modifiers (trivalent metal salts) and inhibitors (phosphoric acid traces); by-product liquor recovery worth it above about 35 % salt | read (PDF text of a scanned document, 2026-12-03); UN document, openly downloadable, facts only | D-001 to D-007, D-009, benchmarks |
| SRC-3 | Pacific Environmental Services for US EPA (1996) Background report, AP-42 section 6.18 (now 8.4), Ammonium Sulfate, https://epa.gov/sites/production/files/2020-09/documents/final_background_document_for_ammonium_sulfate_section_8.4.pdf | 2.2 as SRC-1; 4.1 the tests behind Table 8.4-1: the fluidized-bed factors come from one caprolactam by-product plant (Dow-Badische, Freeport, 1978/79; 29.2 short tons/h, 26.5 t/h converted by us, throughput assumed near capacity; steam-heated drying air at the front, ambient cooling air at the back of the bed; venturi scrubber); rotary dryers from three plants (17, 16.7 and 9.2 short tons/h, 15.4, 15.2 and 8.3 t/h converted) and a 1990 compliance test (7.326 short tons/h, 6.6 t/h converted, estimated from TVA data); the report gives the rates in short tons per hour (TPH), the metric tables in Mg/h | read (PDF text, 2026-12-03); US government work, facts only | D-002, D-006 |
| SRC-4 | US EPA (1980) Standards of Performance for New Stationary Sources; Ammonium Sulfate Manufacture, 45 Fed. Reg. 74846 (40 CFR 60 subpart PP), https://19january2021snapshot.epa.gov/sites/static/files/2015-07/documents/45fedreg74851.pdf | 60.422: 0.15 kg of particulate per Mg of ammonium sulfate from the dryer | as the Tier 0 entry and benchmarks/fertilizers.yaml read it (2026-11-05); not re-read; US government work | benchmarks |
| SRC-5 | European Commission, JRC (2007) LVIC-AAF BREF, https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf | no ammonium sulfate chapter: a text search (2026-12-03) finds ammonium sulfate only as an outlet of phosphogypsum (Table 5.10), as a fertiliser cooled in plate-bank coolers (section 7.4) and as an additive to urea and AN; Table 9.3 solid AN electricity (25 to 60 kWh/t), the Tier 0 entry's analogue | read (PDF text, 2026-12-03); EU document, reuse with attribution (Commission Decision 2011/833/EU), facts only | D-001, D-010 |
| SRC-6 | GEA Messo PT (2010) Ammonium Sulfate, Fertilizer Industry, brochure 03/2010, https://www.gea.com/assets/170152 | by-products (caprolactam, methyl methacrylate, acrylonitrile) 60 to 70 % of about 17 Mt/a world output (PDF p. 3); 80 to 90 % of crystallizers in the steam-heated evaporative mode; a reaction crystallizer with reasonably concentrated reactants needs no external heat (PDF p. 4, p. 6) | as the Tier 0 entry read it (2026-11-05); the URL refuses automated download now (HTTP 403, 2026-12-03), not re-read; manufacturer literature, facts only | D-001, D-005 |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); CRC formation enthalpies (NH3 gas -45.9, H2SO4 liquid -814.0, (NH4)2SO4 solid -1180.9 kJ/mol); CRC standard heat capacities (H2SO4 liquid 138.9, (NH4)2SO4 solid 187.5 J/(mol K)); water's and ammonia's heats of vaporization, vapour pressures and heat capacities (HEOS fits); ammonia's flammability limits (15 and 33.6 vol%) and exposure limits (TWA 25 ppm, STEL 35 ppm), sulfuric acid's TWA (0.05 ppm) | open-source packages queried 2026-12-03; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (CRC, ATcT, HEOS, ACGIH) were not read here | materials, reactions, scripts/balance.py, D-004, D-008, D-009 |
| SRC-8 | Wagman, D. D. et al. (1982) The NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11 Suppl. 2, https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf | the Tier 0 entry's heat of reaction from it, 274.6 kJ/mol, and the heat of solution at infinite dilution, +6.57 kJ/mol | as the Tier 0 entry read it; not re-read here | D-004 (cross-check) |
| SRC-9 | processes/ammonia-1, sulfuric-acid-1, caprolactam-1 (this library) | ammonia-1's refrigerated liquid ammonia at 240.15 K and 110 kPa(a); sulfuric-acid-1's 98.5 wt% acid at 313.15 K; caprolactam-1 makes 2.48 kg of ammonium sulfate per kg of caprolactam as a co-product | library, internal | D-001, D-003, D-011 |

## D-001 Route, product and boundary (2026-12-03)

Decided: **crystalline fertiliser-grade ammonium sulfate by direct (synthetic) neutralisation** of
gaseous ammonia with 98.5 wt% sulfuric acid in a continuous vacuum saturator-crystallizer
(SRC-2: large tonnages are made this way; SRC-1: the synthetic route). The heat of neutralisation
evaporates water from the circulating liquor, which supersaturates it; the crystals are
centrifuged and washed, dried in a steam-heated fluid-bed dryer with a cooling zone and screened.
The boundary is the plant gate: liquid ammonia and 98.5 wt% acid from their producers, process
water, air, LP steam, power and cooling water from the site; the cleaned dryer exhaust and vacuum
vent to atmosphere, the surplus process condensate to the site's water treatment.

**Most of the world's ammonium sulfate is not made this way.** It is a by-product: of caprolactam
(the largest single source), of coke-oven gas (ammonia scrubbed out with sulfuric acid), of methyl
methacrylate and acrylonitrile manufacture, of nickel refining and of sulfuric acid tail-gas
scrubbing (SRC-1 8.4.2; SRC-2). GEA puts the by-products from caprolactam, methyl methacrylate and
acrylonitrile alone at 60 to 70 % of about 17 Mt/a (SRC-6, as the Tier 0 entry read it). This entry
is nevertheless the direct route, for three reasons:
- it is the only route whose purpose is ammonium sulfate. A by-product's inventory is an
  allocation share of its main process's multi-output dataset, and belongs there: the caprolactam
  route is in `caprolactam-1` (D-011), coke-oven gas belongs to a coke or iron-and-steel entry;
- it consumes the library's own `ammonia-1` and `sulfuric-acid-1`, so the entry closes a value
  chain the library already has;
- it is the route with a defined plant: open sources describe its equipment and conditions (SRC-1,
  SRC-2), while a by-product unit's design depends on its host plant's liquor.
A reader who needs the market average must combine this entry with the by-product routes
(coverage variants `as-synthetic`, `as-caprolactam`, `as-coke-oven`); the direct route is the
smaller share.

Rejected alternatives for making the salt on purpose:
- **Atmospheric saturator with air blowing** (SRC-2: preferred for small and medium outputs,
  crystallizing at 63 to 66 degC): it sends the reaction heat and the evaporated water to the air
  as a humid plume with ammonia traces, which the vacuum design condenses and recycles; rejected for
  a 150 kt/a plant.
- **Spray-tower reaction of gaseous ammonia and acid** to an amorphous product, and **granulation**
  of the crystals (SRC-2): niche; a granulation loop with recycle is not a solids model core has.
- **Gypsum (Merseburg) process** (ammonium carbonate with gypsum, SRC-2): another chemistry,
  needs CO2 and a gypsum source and much steam to recover the salt from dilute liquor.
- **Steam-heated evaporative crystallizer** on dilute or spent acid: the mode of most by-product
  crystallizers (SRC-6); with 98.5 wt% acid there is no water to evaporate beyond what the reaction
  heat removes.

Product: crystals of 99.88 wt% (NH4)2SO4 (21.2 % N, 24.2 % S) with 0.12 wt% water, screened, at 318
K; no anticaking agent counted (D-010). Inside the usual specification: at least 20.5 % N, at most
0.2 % free acid and 0.2 % free water (SRC-2). The crystal size is not predicted (L-5).

**Consumers.** Every `processes/*/lca/mappings.yaml` and every LCA file of the library was searched
for ammonium sulfate (slug, name, (NH4)2SO4): **no plant consumes it.** npk-fertilizers-1 is the
nitrophosphate route and takes no ammonium sulfate. caprolactam-1 makes it as a co-product (an
output); 4-aminophenol-1 and acrylonitrile-1 carry it in liquors to treatment (outputs whose
`missing:` texts name this entry as the product's maker "another way", still true). An output
never links to a supply (library ADR 0042), so there is nothing to link.

## D-002 Capacity and operating hours (2026-12-03)

18.75 t/h of product, 150 kt/a in 8000 h, 450 t/d (ASSUMED). The dryer throughputs of the plants
tested for AP-42 lie between 6.6 and 26.5 t/h (SRC-3 gives 7.3 to 29.2 short tons per hour; converted by us at 0.9072 t per short ton); 18.75 t/h sits inside them. The design case is
one steady state; start-up, shutdown and turndown are not modelled.

## D-003 Feeds (2026-12-03)

- **Ammonia** from ammonia-1 as refrigerated liquid (240.15 K, SRC-9), pumped to 700 kPa(a),
  vaporised at 287 K and superheated to 320 K in E-101 on the crystallizer's condensing vapour
  (Q02, 2.00 MW), so that the saturator receives gas, as UNIDO's reaction is written (SRC-2) and the
  liquid ammonia's latent heat does not take away evaporation. Taken as pure: ammonia-1's inerts
  (0.02 mol%) are left out.
- **Sulfuric acid** from sulfuric-acid-1 as 98.5 wt% acid at 313.15 K (SRC-9); 0.02 % of it goes to
  the vent scrubber (D-007), the rest to the saturator.
- **Ammonia ratio:** 2.002 mol per mol of acid at the reaction zone (spec `ammonia`), a 0.1 %
  excess, ASSUMED. The excess is the slip of unabsorbed ammonia that leaves with the flash vapour
  (D-007). In a real saturator the liquor is held slightly *acid* (UNIDO: pH 3.0 to 3.5, 1.0 to
  1.5 g/l free acid, about 0.1 wt%), and the slip comes from gas that escapes the reaction zone,
  not from an alkaline liquor; the model has no pH (L-2) and represents the slip by the excess.
- **Process water**: 0.05 kg per kg of crystals for the centrifuge wash (spec `wash`, ASSUMED;
  SRC-2: crystals washed with water).

Per t of product: 257.5 kg ammonia (257.8 per t of (NH4)2SO4 contained, stoichiometry 257.77) and
752.8 kg of 98.5 wt% acid (741.5 kg H2SO4; 742.4 per t contained, stoichiometry 742.2), UNIDO's
stoichiometric requirements 0.2578 and 0.7422 t/t (SRC-2 Table 1). The losses are the dust that
leaves (0.14 kg/t of salt), the ammonia in the surplus condensate (11 g/t) and to air (0.5 g/t).

## D-004 Reaction model and heats (2026-12-03)

Decision: one conversion step R101 for the saturator's reaction zone with two reactions
(process/reactions.yaml):
- **NEU**, 2 NH3 + H2SO4 -> (NH4)2SO4, the acid the key, converted completely (SRC-1, SRC-2: fast
  and complete in the circulating slurry);
- **DIS**, the recycled dust and fines dissolving, (NH4)2SO4(s) -> (NH4)2SO4(aq), complete.

Heat of reaction. From CRC's formation enthalpies, one compilation (SRC-7): NH3 gas -45.9, H2SO4
liquid -814.0 and (NH4)2SO4 solid -1180.9 kJ/mol give **-275.1 kJ/mol** to the crystalline salt.
Cross-checks: NBS -274.6 kJ/mol (SRC-8, the Tier 0 entry's value), UNIDO 67 710 cal/mol = -283.3
kJ/mol, 3 % more (SRC-2). The salt forms dissolved in the saturated liquor and crystallizes in
CR101, whose energy balance takes UNIDO's heat of crystallization, 11.6 per kg in a 42 % solution
(SRC-2 Table 1). UNIDO prints the unit as cal/kg; read as kcal/kg (cal/g), it is 48.5 kJ/kg = 6.41
kJ/mol, the size of NBS's heat of solution at infinite dilution (+6.57 kJ/mol, SRC-8). Our
reading of the unit; at cal/kg it would be negligible and inconsistent with the solution data.
NEU is therefore written to the dissolved salt with -275.1 + 6.41 = -268.7 kJ/mol, and DIS with
+6.41 kJ/mol. Over the plant the two terms cancel for what crystallizes, so the heat released is
275.1 kJ per mol of product.

The 98.5 wt% acid's heat of dilution is inside the heat of reaction (it starts from liquid H2SO4;
the acid's 1.5 % water is counted as water). The ammonia's heat of solution in the condensate and
the acid's dilution in the vent scrubber are left out (a few kW, L-2).

Result: R101 releases 10.54 MW (141.75 kmol/h neutralised, 23.70 kmol/h of crystals redissolved);
after heating its feed from 329.17 to 343.15 K it hands **9.85 MW (Q01)** to the crystallizer
(core's conversion-step duty, ADR 0059; scripts/balance.py reproduces it to 0.2 kW).

## D-005 Saturator-crystallizer (2026-12-03)

Decision: one vacuum saturator-crystallizer CR-101 of the Oslo (Krystal) type (SRC-2): a
suspension vessel under a flash chamber; ammonia and acid are fed into the slurry circulation line,
react, warm the slurry by a few K and flash in the chamber.
- **Temperature 343.15 K** (70 degC), ASSUMED, a little above UNIDO's 63 to 66 degC for
  atmospheric units (SRC-2). **Flash chamber 25.3 kPa(a)**: the pressure at which the saturated
  liquor boils at 343.15 K, its water activity taken as 0.811, UNIDO's critical relative humidity
  of ammonium sulfate (SRC-2 Table 1; read as the water activity of the saturated solution, our
  reading, and taken as independent of temperature), times water's 31.2 kPa (SRC-7). UNIDO's flash
  at 55 to 58 cm of mercury is read as vacuum below one atmosphere (76 cm), i.e. 24.0 to 28.0
  kPa(a) (our reading); 25.3 kPa(a) lies inside it.
- **Model:** core's crystallizer (`crystallizer:`, basis solubility), the liquor leaving saturated
  at 0.938 kg per kg of water (48.4 wt%), linear between UNIDO's 70.6 and 103.8 g/100 g at 0 and
  100 degC (SRC-2 Table 1; the solubility curve is in fact slightly curved, L-2).
- **Evaporation and energy:** the crystallizer's energy balance (core) spends Q01 on evaporating
  water at 2333.1 kJ/kg (SRC-7) and gains UNIDO's heat of crystallization; the water that uses Q01
  exactly, **15.66 t/h (0.836 kg per kg of product)**, is the spec `vapour`, its ratio computed by
  scripts/balance.py and entered by hand (L-1). `cheme process crystallizers` gives 9855.1 kW
  against Q01's 9854.3 kW. No steam reaches the crystallizer, as UNIDO and GEA describe for
  concentrated reactants (SRC-2, SRC-6).
- **Circulation:** the evaporation share of the crystallizer feed's water (0.43, entered by hand,
  L-1) fixes how much mother liquor circulates; it is chosen so that the slurry to the centrifuge
  holds 35 wt% crystals (ASSUMED). The reaction line's liquor circulation (about 3500 m3/h for a 3 K
  rise, ASSUMED) is in the power only (D-008).
- **pH, free acid and impurities** are not modelled (L-2): UNIDO's pH 3.0 to 3.5 and 1.0 to 1.5
  g/l free acid matter for crystal shape and growth, not for the balance (about 0.1 wt% of the
  liquor). Crystal modifiers and inhibitors (SRC-2) are cut off (D-010). No mother-liquor purge:
  the feeds are clean and the sources describe the liquors as recycled (emission exclusion
  `purges`, D-010).

## D-006 Centrifuge, drying, dust and screening (2026-12-03)

- **CF-301**, pusher centrifuge (core's solid separation): 99.5 % of the crystals to the cake
  (ASSUMED; the fines that pass go back with the mother liquor and redissolve), a cake of 2 wt%
  liquid (1.9 wt% water, inside AP-42's 1 to 2.5 %, SRC-1), a displacement wash of 0.05 kg water per
  kg of crystals at an efficiency of 0.8 (ASSUMED), which leaves 1.9 % of the cake's liquor in it.
  The cake and the mother liquor leave at 341.73 K (the slurry and the wash mixed, scripts/balance.py).
- **DR-401**, steam-heated fluid-bed dryer (AP-42: fluidized-bed dryers are continuously steam
  heated, SRC-1) with a cooling zone on ambient air, as in the plant behind AP-42's fluid-bed
  factors (SRC-3). Core's dryer model: the cake from 341.73 to 373.15 K, its water to 0.1 wt%
  residual (ASSUMED, below the 0.2 % specification, SRC-2), latent heat 2256.4 kJ/kg (SRC-7), cake
  heat capacity 1.48 kJ/(kg K) (crystals 1.419 from CRC, SRC-7, and the water), efficiency 0.55
  (ASSUMED: the rest of the steam's heat leaves with the exhaust air): **Q04 = 997.5 kW of LP steam
  heat, 53.2 kWh per t** (about 93 kg of 700 kPa(a) steam per t). The cooling zone takes the
  crystals to 318.15 K (ASSUMED).
- **Air** (spec `air`, ratio entered by hand, L-1): drying air heated to 423.15 K on Q04 (ASSUMED)
  plus cooling air warmed from 298.15 to 333.15 K (ASSUMED), 76.4 t/h, 59 400 Nm3/h. The exhaust
  leaves at 340.2 K (scripts/balance.py).
- **Dust:** 109 kg per t of product leaves the bed with the air (D401), AP-42's uncontrolled factor
  for fluidized-bed dryers (SRC-1 Table 8.4-1, rating C), and the venturi scrubber S-401 lets 0.14
  kg/t pass (the factor with a wet scrubber, rating C). Both come from **one caprolactam by-product
  plant** tested in 1978/79 (SRC-3), not from a synthetic plant, and the uncontrolled factor is a
  dust load at the scrubber inlet; synthetic plants making large crystals may entrain much less
  (rotary dryers: 23 kg/t uncontrolled, SRC-1). The 0.14 kg/t is just inside the 1980 NSPS limit of
  0.15 kg/t (SRC-4).
- **Scrubber liquor:** the dust is taken up in condensate to a 30 wt% liquor (spec `scrub-water`,
  ASSUMED, below saturation at ambient temperature) and returned to the saturator (SRC-1 8.4.3),
  where it dissolves (DIS, D-004) and crystallizes again. The 11 % dust recycle costs no extra heat:
  its water is part of the water the reaction heat evaporates anyway (D-007).
- **X-401**, screens: 5 % of the crystals as undersize, redissolved in the saturator (SRC-2; share
  ASSUMED). Screening is enclosed (SRC-1); its dust is not estimated (emission exclusion).

## D-007 Vapour, condensate, ammonia slip and vent (2026-12-03)

- The flash vapour (15.66 t/h), the ammonia slip (4.8 kg/h) and 20 kg/h of air leaking into the
  vacuum system (ASSUMED) are condensed in the surface condenser E-201 to 313.15 K (ASSUMED), which
  first vaporises the ammonia feed (Q02, 2.00 MW) and rejects 8.69 MW to cooling water (Q03).
- D-201/P-201: the air and 20 % of the slip go to the liquid-ring vacuum pump (ASSUMED; the rest
  dissolves in the condensate, about 0.25 g/kg ammonia).
- **Vent scrubber S-201**: packed, irrigated with 10 wt% acid (spec `vent-water`; the acid at
  1.05 times the vent's ammonia, spec `vent-acid`; both ASSUMED), 99 % of the ammonia absorbed
  (ASSUMED). The cleaned vent: 20 kg/h of air with about 800 ppm(mol) ammonia, **0.5 g of ammonia
  per t of product**. The liquor returns to the saturator. No open figure for the ammonia
  emissions of an ammonium sulfate plant was found (AP-42 gives particulate and VOC only, SRC-1).
- **Condensate distribution** (SP201): 64 % back to the saturator, 30 % to the venturi scrubber,
  0.1 % to the vent scrubber; **5.5 % surplus (46 kg/t) to the site's water treatment.** The
  surplus is the variable that holds the evaporated water (spec `vapour`): with every liquor
  recycled, the plant's water balance is the acid's water (212 kg/h) and the wash water (1087 kg/h)
  in, the dryer's vapour (418 kg/h), the product's water (22 kg/h) and the surplus (860 kg/h) out.
  Without a surplus the water loop would have no steady state that the evaporation can set (a
  closed loop leaves the circulating water undetermined).
- Not modelled (L-3): the venturi scrubber saturates the exhaust and evaporates water from its
  liquor, about 70 kg per t (scripts/balance.py's adiabatic-saturation estimate). That is more than
  the 46 kg/t surplus: the real plant would export no condensate and take about 24 kg/t of make-up
  water instead. The LCI declares it as an emission exclusion (water vapour is free).

## D-008 Heat and power: every energy flow (2026-12-03)

All in kW for the design case; the duties not from core are scripts/balance.py's, on the liquid
basis of process/materials.yaml (enthalpies from 298.15 K with constant liquid heat capacities,
crystals with their solid value, water vapour with its latent heat at its temperature, ammonia
and air as ideal gases).

| stream | what | kW | from |
|---|---|---|---|
| Q01 | heat of neutralisation to the flash | 9854.3 | core (conversion step R101) |
| Q02 | crystallizer vapour to the ammonia vaporiser | 2003.9 | script (thermo's ammonia data) |
| Q03 | surface condenser to cooling water | 8692.6 | script |
| Q04 | LP steam to the fluid-bed dryer | 997.5 | core's dryer model, given |
| P1 | circulation pump (74.9), feed, slurry, mother-liquor, condensate and scrubber-liquor pumps, vacuum pump (15) | 101.6 | script, ASSUMED heads and efficiencies |
| P2 | pusher centrifuge (3 kWh per t of cake) | 66.6 | script, ASSUMED |
| P3 | fluid-bed and scrubber fans (11 kPa, 327.5), screens and conveyors (1.5 kWh/t) | 355.6 | script, ASSUMED |

Per t of product: **cooling water 464 kWh, LP steam heat 53.2 kWh (dryer only), electricity 27.9
kWh** (fans 17.5). The plant's energy closure in scripts/balance.py: in 10058.9 kW (reactions
10537.8 less the heats of crystallization and the liquid-basis term of D-004, steam 997.5, feeds),
out 10057.9 kW (cooling water and the products' enthalpies), **0.01 %**. The liquid-basis term
(84.6 kW) arises because the crystals' heat capacity (187.5) differs from the dissolved salt's
(146.6 kJ/(kmol K)) while core takes the heat of crystallization at 343 K (L-2).

The steam and electricity have no open reference (benchmarks/fertilizers.yaml); the Tier 0
entry's analogue of 42.5 kWh/t from solid AN is not used.

## D-009 Hazards and safeguards (concept level) (2026-12-03)

The hazards are mild for a chemical plant, but real:
- **Ammonia** (refrigerated liquid at 240 K, gas at 650 to 700 kPa(a) to the saturator): toxic
  (TWA 25 ppm, STEL 35 ppm), flammable between 15 and 33.6 vol% in air (SRC-7). The largest
  inventory is upstream in storage; here the vaporiser E-101 and the gas line. Safeguards at
  concept: excess-flow and remote isolation on the ammonia feed, ammonia detectors, the vaporiser's
  heating side at vacuum (no ammonia into the condenser shell under pressure is an item for the
  HAZOP). The vacuum vent holds 5.8 mol% ammonia before the scrubber (below the lower flammable
  limit) and about 800 ppm after it, in 20 kg/h of air: discharged at a safe height.
- **Sulfuric acid 98.5 wt%**: corrosive, reacts violently with water (heat of dilution); acid
  mist (TWA 0.05 ppm, SRC-7). Acid fed into the circulating liquor, never water into acid; the vent
  scrubber's 10 wt% acid is made by adding acid to the condensate.
- **Ratio upsets:** too little acid makes the liquor alkaline and sends ammonia to the vapour and
  the vent; too much acid makes thin crystals, encrustation and corrosion (SRC-2). Ratio and pH
  control with alarms; ammonia in the vent measured.
- **Reaction heat:** `cheme process reactor-hazards` gives an adiabatic rise of 183 K for the
  whole saturator feed and an MTSR of 512 K, but the reaction is instantaneous (no accumulation of
  unreacted feed) and the liquor boils first (about 390 K at the reaction line's 150 kPa(a), with the water activity of D-005): a loss
  of vacuum or circulation stops the evaporation, the liquor heats to its boiling point and the
  ammonia and acid feeds must be tripped (low circulation flow, high temperature, high pressure).
  No MTT or TD24 without calorimetry.
- **Ammonium sulfate**: low toxicity; the dust irritates eyes and airways (enclosed screening,
  dust extraction). It is not combustible, but decomposes above 280 degC (SRC-2 Table 1) to ammonia,
  sulfur oxides and nitrogen: keep the dryer's air below that (it is heated to 423 K here). With
  strong bases it releases ammonia; keep it apart from nitrates and chlorates in storage.
- **Corrosive liquors and hot slurry** at 343 K: stainless steel or rubber-lined steel (SRC-2),
  burns, encrustation in lines (flushing).

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

Generated with `cheme assess lca --write` from the design case (lca/lca.yaml): one product, so no
allocation. Per kg of product: ammonia 0.2575 kg, 98.5 wt% acid 0.7528 kg, process water 0.058 kg,
LP steam heat 0.0532 kWh, electricity 0.0279 kWh, cooling water 0.464 kWh; surplus condensate
0.046 kg to treatment; to air 0.14 g of ammonium sulfate dust and 0.5 mg of ammonia; air and the
dryer's water vapour free.
- **Linked** (lca/mappings.yaml): `feed:NHF` to ammonia-1 (`product:NH3`), `feed:ACF` to
  sulfuric-acid-1 (`product:ACID`, by mass of the 98.5 wt% acid, the same grade), `feed:LPS` as
  steam heat. Electricity, cooling water, process water and the wastewater go through the shared
  lci/mappings.yaml.
- **Gaps:** the dust (`emission:AS_s`): the crosswalk has no particulate identity (as
  ammonium-nitrate-1's and ethylene-1's dust); `emission:AS` and `emission:H2SO4` are zero in the
  design case but are carried as template components without a biosphere identity.
- **Cut off:** the anticaking agent (about 0.05 %, identity not stated, SRC-1) and crystal
  modifiers and inhibitors (SRC-2).
- **Emission exclusions:** the scrubber's humidification (L-3), handling and screening dust,
  purges, fugitives, storage breathing.

## D-011 Linking, coverage and benchmarks (2026-12-03)

- No library plant consumes ammonium sulfate (D-001): nothing to relink.
- Coverage (`coverage.yaml`): rank 43 goes from tier 0 to 2, with three variants: `as-synthetic`
  (this entry), `as-caprolactam` (caprolactam-1, which makes the salt as a co-product, tier 2) and
  `as-coke-oven` (not covered).
- Benchmarks (`benchmarks/fertilizers.yaml`), bound to the new dataset and keys:
  - `as-dryer-dust`: 0.140 kg/t, **inside** the NSPS limit of 0.15 kg/t (just);
  - new `as-specific-ammonia` 0.25783 and `as-specific-sulfuric-acid` 0.74237 t per t contained,
    against UNIDO's stoichiometric 0.2578 and 0.7422: **explained** (stoichiometry plus the small
    losses, D-003). These check the stoichiometry, not plant data;
  - `as-specific-electricity` (27.9 kWh/t) and `as-specific-steam-heat` (53.2 kWh/t):
    `no_open_reference` kept; the values now come from the flowsheet, not an analogue.

## D-012 The Tier 0 dataset, replaced (2026-12-03)

`lca/datasets/ammonium-sulfate-neutralisation.yaml` is removed (same product, so no coverage is
lost; the git history keeps it, as adipic-acid-1, vcm-1 and ammonium-nitrate-1 did). Its sources
(AP-42, the background report, UNIDO, GEA, the NBS tables, the BREF and the NSPS) are kept in the
source register and in process.yaml. Comparison per t of product:

| | Tier 0 | Tier 2 (this) | why |
|---|---|---|---|
| ammonia | 257.8 kg | 257.5 kg | Tier 2 per t of a 99.88 % product |
| acid 98.5 wt% | 753.6 kg | 752.8 kg | the same |
| cooling water | 470 kWh | 464 kWh | Tier 0 took the ammonia as liquid; here the vapour vaporises it |
| steam heat | 20.9 kWh | 53.2 kWh | Tier 0: rotary dryer, latent heat only at 50 %; here the cake heated too, 55 %, fluid bed |
| electricity | 42.5 kWh | 27.9 kWh | Tier 0: an analogue (solid AN midpoint); here pumps, centrifuge and fans |
| dust to air | 0.02 kg | 0.14 kg | Tier 0: rotary dryer (AP-42 rating A); here a fluid bed (rating C) |
| make-up / surplus water | 4.4 kg make-up | 58 kg wash in, 46 kg surplus out | the wash counted; the scrubber's humidification not (L-3) |

## Method and dependency table

| result | depends on |
|---|---|
| feeds per t | stoichiometry, the ammonia excess (D-003), the dust that leaves (D-006) |
| Q01, the evaporated water, cooling water | the heat of reaction (D-004), UNIDO's heat of crystallization, the feed temperatures (D-003, D-007) |
| circulating mother liquor | the evaporation share (D-005, L-1) |
| steam | the cake moisture, the dryer efficiency (D-006) |
| air and fan power | the dryer's heat, the cooling zone (D-006), the ASSUMED pressure drops (D-008) |
| dust to air | AP-42's fluid-bed factors (D-006) |
| ammonia to air | the ASSUMED slip and scrubber shares (D-007) |

## Core features used (core 1.13.0)

- A conversion step with two reactions whose duty core writes to the crystallizer's energy stream
  (ADR 0059); the liquid basis of materials.yaml.
- Core's crystallizer (basis solubility, evaporation, energy balance compared with Q01), solid
  separation with a displacement wash, and dryer with its energy model (ADR 0056, 0057, 0076).
- Eight design specifications (ADR 0070) with one tear (ADR 0060), component separators with
  `recovery:`.
- `lca.yaml` with emission exclusions and cut-offs; the balance-output contract (library ADR 0027).

## Core limits hit (each a candidate core issue)

- **L-1: a design specification cannot target an energy balance or vary a crystallizer's
  evaporation share or a separator's recovery.** The water the crystallizer evaporates (so that its
  energy balance uses Q01) and the fluid bed's air (for its heat balance) are ratios computed by
  scripts/balance.py and entered by hand in the specs `vapour` and `air`; the evaporation share
  (0.43) and D401's dust share (0.0938) are set by hand. Open core issues: core#409 (energy-target
  specification) and core#401 (a specification varying a recovery share).
- **L-2: no electrolyte model for ammonium sulfate liquors.** No ions, bisulfate, free acid or pH;
  the solubility is UNIDO's two points, linear; the boiling point from UNIDO's critical relative
  humidity as a constant water activity; heats of solution only through UNIDO's heat of
  crystallization; the liquid-basis heat capacities of crystals and dissolved salt differ (84.6
  kW, D-008). `cheme process methods` lists electrolytes other than NaCl as unsupported.
- **L-3: a component separator has no energy balance.** The venturi scrubber's humidification of
  the exhaust (about 70 kg/t of water) and the gas temperatures of the fluid bed are the script's.
  `cheme process energy` cannot evaluate a step with component separators (core#60).
- **L-4: core's dryer model has no gas phase.** It is a batch or vacuum dryer model used here for
  a continuous convective fluid bed: the air, its temperatures and the dust entrainment are
  outside it (D401, scripts/balance.py). Related: core#236 (drying models and rating).
- **L-5: no crystal size distribution.** The screen undersize share (5 %) and the centrifuge's
  solid recovery are ASSUMED; product size (UNIDO: 1 to 3 mm for direct use) is not predicted.

## Open inputs

| id | what | why it matters |
|---|---|---|
| O-1 | ammonia emissions of an ammonium sulfate plant (vent and dryer) from an open source | the 0.5 g/t rests on ASSUMED shares |
| O-2 | dust load of a synthetic plant's fluid bed (large crystals) | AP-42's 109 kg/t comes from a caprolactam plant; it sets the dust recycle and the scrubber water |
| O-3 | electricity and steam of a real plant (no open figure found) | the benchmarks have no reference |
| O-4 | heat of crystallization of ammonium sulfate from a second source (UNIDO's unit is ambiguous) | 0.3 MW in the crystallizer's balance |
| O-5 | water balance with the scrubber's humidification (make-up instead of surplus) | the wastewater flow and the water input |
