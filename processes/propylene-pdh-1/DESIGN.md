# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Propylene by catalytic propane dehydrogenation, issue ChemE-as-Code/process-library#624, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties, equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout,
HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0, and the
manifest-only entry of this folder (`process.yaml`, `README.md`, a hand-written Tier 1 LCI
dataset `lca/datasets/propylene-propane-dehydrogenation.yaml` built from one published design,
with the net gas burnt on site). This change keeps the entry's id, coverage rank (17), family,
registry slug and the product's key, unit and grade (`product:propylene`, kg, polymer grade), and
moves its four linked consumers to the generated dataset (D-011). The Tier 1 dataset is removed;
its sources stay in the register below (SRC-6) and its numbers in the comparison of D-011.
Templates: `propylene-oxide-1` and `terephthalic-acid-1` (upgrades in place, balance-output
script), `ethylene-1` (the firebox as a conversion step with the steam export as its duty).
Requires cheme-as-code 1.13 (plant.yaml).

The route is the Oleflex type, described generically from open sources only: no licensor design
data beyond what the licensor has published (SRC-1, SRC-2) and its patents (SRC-3, SRC-5).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Marsh, M., Wery, J. (2019) Filling the propylene gap: shaping the future with on-purpose technologies. Honeywell UOP white paper UOP8395 | p. 3: PDH has the highest propylene yield of the on-purpose routes, 85 %; one feed, propylene the primary product, hydrogen a by-product for fuel or export. p. 4: a fractionation section (depropaniser, deethaniser, propane-propylene splitter, a small selective hydrogenation of the diolefins in the recycled propane) and a reaction section of four heater cells with four vertical reactors and an independent CCR section, the platinum catalyst circulating slowly. p. 5: positive reactor pressures (a smaller effluent compressor than under vacuum), no steam added, lower coke, light ends (C2-) for fuel or export, the platinum recoverable. p. 9: newer designs reach the same conversions at lower temperatures and a lower hydrogen-to-hydrocarbon ratio; enhanced sulfur injection. Cover photo caption: a heat pump compressor shelter and the cold box | read (PDF text, 2026-12-03); manufacturer literature, facts only | D-001, D-003, D-005, D-009, benchmarks |
| SRC-2 | UOP LLC (2017) UOP Oleflex process for propylene production, datasheet UOP4524-2c | reactor section of four radial-flow reactors, charge and interstage heaters and a reactor feed-effluent exchanger; the effluent cooled, compressed, dried and sent to a cryogenic system separating hydrogen from the hydrocarbons; hydrogen recycle and net gas (recovered or fuelled); separator liquid to a selective hydrogenation, a deethaniser and the P-P splitter; unconverted propane recycled; platinum catalyst; PSA units named | read (PDF text, 2026-12-03); manufacturer literature, facts only | D-001, D-005, D-008, D-009 |
| SRC-3 | US 4,376,225 A (UOP Inc., B. V. Vora; priority 1981-08-05, granted 1983-03-08), https://patents.google.com/patent/US4376225A/en | propane dehydrogenation at about 600 to 700 degC and 1.0 to 3.0 atmospheres, hydrogen to total hydrocarbon 1:1 to 5:1, LHSV about 1 to 8 1/h, bed inlets 650 to 690 degC; catalyst of a platinum group metal (about 0.1 to 1.0 wt% platinum), tin (Sn:Pt 1:1 to about 6:1) and an alkali metal; two to six beds; a moving bed with the catalyst flowing down by gravity | read (Google Patents, fetch summary of the description, 2026-12-03); patent, facts only | D-004, D-005, D-012 |
| SRC-4 | Zuo, C., Su, Q. (2023) Research progress on propylene preparation by propane dehydrogenation. Molecules 28, 3594, doi 10.3390/molecules28083594 | Table 1, Oleflex column: moving bed, 3 to 4 reactors, Pt-Sn/Al2O3, regeneration cycle 2 to 7 d, 550 to 620 degC, H2 diluent, propylene selectivity 89 to 91 %. The same table prints for Oleflex a pressure of "2~3" in a row labelled MPa and a propane conversion of 80 to 88, and for Catofin a selectivity of 25: rows that look shifted or mislabelled, not used. Section 2.3: industrial PDH runs at 500 to 700 degC | read (Europe PMC full text, 2026-12-03); CC BY 4.0, facts only | D-004, D-005, benchmarks |
| SRC-5 | US 10,843,984 B2 (UOP LLC; priority 2017-11-02, granted 2020-11-24), https://patents.google.com/patent/US10843984B2/en | claim 1: hydrogen to hydrocarbon 0.01 to 0.4; summary: reactor inlet temperature 500 to 645 degC; Example 1, Table 2: a base case at 635 degC and H2/HC 0.50 against the target at H2/HC 0.40 and about 630 degC; Example 2: propane dehydrogenation commonly with 3 to 4 reactors in series, H2/HC reduced from 0.5 to 0.4 at about 5 degC lower inlet temperatures | read (Google Patents, fetch summary, 2026-12-03); patent, facts only | D-005 |
| SRC-6 | RINA Consulting for Ceyhan Polipropilen Uretim A.S. (2022) Ceyhan PDH-PP Project, Life Cycle Assessment Report (ESIA Annex S), Doc. P0031918-1-H2 Rev. 1, published by the US DFC (2023) | section 3.1: 556,000 t/a of propane to 472,500 t/a of polypropylene in about 8000 h; the PDH unit's capacity printed "59,981 t/h" and the PP unit's "59,062.5 t/h" (kg/h, a unit misprint); hydrogen used as fuel, no hydrogen outlet. Table 4.1 (p. 15), PDH unit per t of polypropylene: propane 1,236 kg, raw water 6.613 m3, renewable electricity 0.860 MWh, Oleflex catalyst 0.026 kg, activated alumina 1.850 kg, dimethyl disulfide 0.462 kg, caustic solution 50 % 2.160 kg, phosphate 0.134 kg, chlorine 0.161 kg; U&O electricity 0.269 MWh | read (PDF text, 2026-12-03, re-read for this upgrade); facts only | D-012, benchmarks (it was the Tier 1 dataset's only numeric source) |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`: ATcT formation enthalpies, CRC and Yaws entropies, heat capacities fitted to the TRC and HEOS correlations); vapour pressures and heats of vaporization (thermo's VaporPressure and EnthalpyVaporization) | open-source packages queried 2026-12-03; single values with their source (library ADR 0037); the underlying works were not read here | materials, scripts/balance.py, D-004, D-010 |
| SRC-8 | Ceyhan PDH-PP Project ESIA Final Draft Report (February 2023), Chapter 2, section 2.1.1, https://www3.dfc.gov/environment/eia/ceyhan_turkey/ | the PDH plant (UOP Oleflex): feed treated for basic nitrogen and metals, dried and fed with recycled propane to a depropaniser; four reactors and four fired heaters (one charge heater, three interheaters); the propane mixed with the hydrogen-rich "recycle gas" and heat-exchanged against the reactor effluent to the vapour "combined feed"; effluent cooled, compressed and passed over adsorbents, then to the separation system; secondary operations: solvent recovery column, regenerant gas scrubber, PSA and hydrogen booster compressors; CCR section; Table 2-13: a propylene-propane splitter 113.3 m long | read (PDF text, 2026-12-03); facts only | D-001, D-005, D-006, D-008 |
| SRC-9 | RINA Consulting (2022) Ceyhan PDH-PP Project, BAT-BREF Evaluation (ESIA Annex P) | air emission sources of the PDH unit named (heater stacks, regenerator vent), not quantified per t | read by the Tier 1 entry (2026-11-05), not re-read | D-012 |
| SRC-10 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304, sections 2.2.7 and 3.2.1 | PDH named, not described (two European plants in 2007) | read by the Tier 1 entry (2026-11-05), not re-read | D-001 |
| SRC-11 | NIST Chemistry WebBook, SRD 69, graphite (condensed phase), https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782425&Mask=2 | S(solid, 298.15 K) 5.6 J/(mol K), the page's average; Cp at 298 K between about 7.8 and 10.1 J/(mol K) in the listed works; the Butland and Maddison (1973) fit, evaluated at 1000 K, about 21.5 J/(mol K) | read (fetch summary, 2026-12-03); US government data, facts only | materials.yaml (coke) |
| SRC-12 | processes/chlor-alkali-1, ethylene-1, hydrogen-1, natural-gas-processing-1, acrylic-acid-1, acrylonitrile-1, 2-ethylhexanol-1, propylene-oxide-1, polypropylene-1, cumene-1 (this library) | chlor-alkali-1's caustic soda and chlorine; ethylene-1's firebox model; hydrogen-1's PSA as a specified split; natural-gas-processing-1 exports a mixed C2+ NGL, not propane; the four consumers that link this entry and the two that name it a candidate | library, internal | D-007, D-008, D-011 |
| SRC-13 | Sattler, J.J.H.B. et al. (2014) Chem. Rev. 114, 10613 (light alkane dehydrogenation); Monai, M. et al. (2021) Chem. Soc. Rev. 50, 11503; S&P Global (IHS) PEP reports 267A to 267D on PDH | - | not read (licensed, or the publisher refused the automated fetch); named for the next stage (kinetics, by-product split, utilities) | leads only |

## D-001 Route and boundary (2026-12-03)

Decided: the variant `pdh` of `coverage.yaml`, catalytic dehydrogenation of propane in
moving-bed reactors with continuous catalyst regeneration (the Oleflex type), as the Tier 1
entry: C3H8 <=> C3H6 + H2. Platinum-tin on alumina (SRC-3, SRC-4) in four radial-flow reactors with
a charge heater and three interheaters (SRC-1, SRC-2, SRC-8); the hydrogen-rich recycle gas mixed
with the propane and heated against the effluent in one combined feed exchanger (SRC-8); the
effluent cooled, compressed, dried, chilled in a cold box; a PSA on the net gas; a deethaniser
and a heat-pumped propane-propylene splitter, the propane recycled to the reactors (SRC-1,
SRC-2). The boundary is the plant gate: propane in, polymer-grade propylene, hydrogen and HP
steam out, flue and regenerator vent gas to air, electricity and cooling water from the site.

**The hydrogen is exported, unlike the Tier 1 entry.** The design SRC-6 burns its net gas in its
heaters and boilers. Both are open options (SRC-1, SRC-2: the net gas recovered as a hydrogen
by-product or burnt as fuel). This entry exports the PSA hydrogen because it is the more general
case for a library producer: the hydrogen's burden then leaves with it by allocation (D-011),
and a plant that burns it is the special case of zero export (the Tier 1 dataset, kept in the
git history).

Rejected:
- **Cyclic fixed beds with a chromium oxide catalyst (Catofin type)**, vacuum, frequent
  air reheating: a second producer, not this folder (`coverage.yaml` lists it apart); fewer
  open numbers were found for it.
- **Steam-diluted processes (STAR type) and oxidative dehydrogenation**: other technologies; ODH
  is not commercial for propane.
- **The licensor's proprietary data** (catalyst composition, bed sizes, heater duties from
  licensor packages): not open; nothing of it is used.
- **Burning the hydrogen as fuel** (SRC-6's choice): see above.
- **A depropaniser for the feed's butanes, the selective hydrogenation of dienes and acetylenes
  and the solvent recovery column**: in the real unit (SRC-1, SRC-2, SRC-8), not here, because
  the feed is taken as pure propane and the reaction model forms no C4+, no dienes and no
  acetylenes (D-003, D-004). Each is an open input.

## D-002 Capacity, product and operating hours (2026-12-03)

480 kt/a of polymer-grade propylene in 8000 h (60 t/h), ASSUMED: the scale of SRC-6's design
(about 480 kt/a), the only open design read. The product is the splitter's distillate, 99.6
mol% propylene with 0.39 mol% propane and about 50 ppm(mol) of C2s (D-009), pumped to storage
at 1800 kPa(a) and 313 K. No commercial polymer-grade specification was read; the purity is
the splits' and the impurity limits of a real specification (water, sulfur, CO, acetylenes,
dienes, oxygenates) are not modelled.

## D-003 Feed (2026-12-03)

Propane, taken as pure, liquid from storage at 298 K and 600 kPa(a) (S1). A real C3 LPG holds
ethane and butanes; SRC-8 treats it for basic nitrogen and metals and dries it, and the
depropaniser removes the butanes (D-001). 1.188 kg per kg of propylene (D-013). No library
process makes propane, so the feed is an LCI gap (D-011).

## D-004 Reaction model: equilibrium dehydrogenation, assumed side reactions (2026-12-03)

The reactor train is two steps:
- **R101, a conversion step with the side reactions** on the propane entering the train
  (fractions of it, ASSUMED): cracking to ethylene and methane (CRK, 1.50 %), hydrogenolysis to
  ethane and methane (HGL, 1.58 %) and coke (COK, C3H8 -> 3 C + 4 H2, 0.05 %). No open source read
  splits the by-products of a commercial unit; the three were chosen so that 90.0 % of the
  propane converted per pass becomes propylene, the middle of SRC-4's 89 to 91 % for the
  Oleflex process, with the light ends about evenly split between cracking and hydrogenolysis.
- **R102, the dehydrogenation as an ideal-gas equilibrium** (`reactor: equilibrium`), which core
  solves at the last bed's outlet, 873.15 K and 150 kPa(a), with an approach of -10 K (D-005): the
  equilibrium constant is taken at 863.15 K, so the gas leaves short of equilibrium as a bed of
  finite activity does. The constant comes from the ideal-gas data of materials.yaml (SRC-7);
  the reaction heat is about +125 kJ/mol at 298 K.

Result (scripts/balance.py's printout): 31.3 % of the propane entering the train is converted
per pass, 90.0 % of it to propylene. The equilibrium conversion of the same feed at the outlet
without side reactions would be 32.1 %; the outlet's reaction quotient is 0.80 of the constant
at 873.15 K. A per-pass conversion of this order is what an equilibrium-limited process at about
600 degC, 1.5 atm and 0.4 mol hydrogen per mol gives; no open figure of a commercial unit's
per-pass conversion was read (SRC-4's conversion row is not usable, SRC-13 not read).

- **Coke** is laid down at 1.5 kg per t of propylene (91 kg/h), ASSUMED: SRC-1 says only that
  the coke make is low. It is carried as graphite (formula C) with the solid's data in the
  ideal-gas block of materials.yaml (SRC-11), as a "vapour" stream to the regenerator (the
  schema has no solid phase, L-6). Real coke holds some hydrogen.
- **Lumping** the four beds and heaters into one train holds the overall energy balance (the
  heat the heaters add is the enthalpy of the outlet less that of the inlet, whatever the
  profile) but not the bed-by-bed temperatures: each bed's inlet at about 630 degC (SRC-5's target
  case) and its drop are not modelled.
- No kinetics, no catalyst deactivation, no C4+ or aromatics. A rate law and a by-product split
  from plant data are the next stage's (SRC-13).

## D-005 Reactor conditions and the combined feed (2026-12-03)

- **Hydrogen to hydrocarbon 0.40 mol/mol** at the reactor inlet (design specification `h2hc`,
  written as 0.4/1.4 mol hydrogen per mol of combined feed, every other component being a
  hydrocarbon): SRC-5's reduced ratio (its base case 0.50, its target 0.40, claimed 0.01 to 0.4),
  well below SRC-3's older 1 to 5. Core varies the recycle-gas share of SP301 (0.618 of the
  cold box's gas).
- **Last bed's outlet 873.15 K and 150 kPa(a)**, ASSUMED: inside SRC-3's 600 to 700 degC and 1 to 3
  atm and SRC-4's 550 to 620 degC, below SRC-5's bed inlets of about 630 degC, and a positive
  pressure (SRC-1).
- **Combined feed exchanger E-101**: the liquid propane (fresh and recycled) and the recycle gas
  mix and flash to 240.5 K at 300 kPa(a) (66 % vapour), then take 102 MW from the effluent, which
  leaves at 393 K (ASSUMED); the feed reaches 743 K. The charge heater and interheaters add the
  rest: 32.2 MW to the outlet temperature with the side reactions (Q2, core's conversion duty of
  R101, which core checks against the script's value) and 51.8 MW of dehydrogenation heat (Q3,
  from the script, core#403). The exchanger's temperature profile and pinch are not checked.

## D-006 Catalyst regeneration (2026-12-03)

The coke leaves the last reactor on the catalyst (X101), which a lift carries to the regenerator
R201, where it burns with air (BURN, complete, ASSUMED) to a vent of 2 mol% oxygen (design
specification `regen-air`, ASSUMED: the burn zone runs lean to hold the catalyst's temperature).
The vent is cooled (0.81 MW, Q8, core's duty) and scrubbed with caustic for the chloride (SRC-8
names a regenerant gas scrubber) and leaves at 423 K: 7.6 kmol/h of CO2, 5.6 kg per t of
propylene. Not in the balance: the circulating catalyst, the oxychlorination with chlorine
make-up (SRC-6's chlorine, D-012), the drying and the reduction of the catalyst with the
plant's hydrogen (returned with it, a cut-off with no net amount), the lift and seal gases, the
fines. Electricity for the regeneration air blower (to 300 kPa(a)) is in P3.

## D-007 Fired heaters, fuel and the steam export (2026-12-03)

- **Fuel**: all of the PSA tail gas (S20) and the deethaniser off-gas (S21), 8.8 t/h, 124.3 MW
  (LHV): hydrogen, methane, the C2s and C3s equal to 2.3 % of the propylene product (D-008, D-009). No natural
  gas. Combustion air for 3 mol% oxygen in the wet flue gas (design specification `air`, about 15
  % excess air, ASSUMED), no air preheat; stack at 423 K (ASSUMED).
- **The heaters' duties**: 84.1 MW to the reactor train (Q2 + Q3), 18.8 MW of steam to the
  deethaniser's reboiler (Q4; 13.4 MW before the column was designed stage by stage, D-015), a
  casing loss of 1.5 % of the fired heat (Q5, ASSUMED as ethylene-1), and the rest, **12.5 MW,
  raised as HP steam in the convection sections and exported** (Q6, core's firebox duty: the
  fuel's heat at the stack temperature less the other four; 18.0 MW before D-015). The fuel the
  reactors need is less than the plant's light ends: 68 % of the fired heat goes to the reactors,
  83 % to the process with the reboiler.
- Why export steam and not fuel gas or power: the heat is there in any case (the light ends are
  not worth more as fuel elsewhere), SRC-6's design raises steam from its fuel gas in the site
  boilers, and SRC-1 names light ends for fuel or export. Rejected: exporting part of the fuel
  gas (a split core would have to vary for an energy target, core#409); driving the effluent
  compressor with a steam turbine (another drive model, an option); importing natural gas (not
  needed).
- Combustion is complete (ASSUMED); NOx, CO, unburnt hydrocarbons and particulate matter are
  emission exclusions (D-012).

## D-008 Compression, drying, cold box and hydrogen (2026-12-03)

- **E-102** cools the effluent to 313 K (11.9 MW). **K-201** compresses it from 120 to 1300 kPa(a)
  in three stages with intercooling to 313 K, isentropic efficiency 0.78 (ASSUMED), 21.4 MW, the
  plant's largest power user. 1300 kPa(a) is ASSUMED: high enough for a cold box at moderate
  refrigeration. **D-201**, dryers and a sulfur guard (SRC-8: adsorbents), passes every modelled
  component; the water and hydrogen sulfide it takes out are not in the balance.
- **Cold box C-301**, a component split (ASSUMED): 99 % of the C3s condense; 99.5 % of the hydrogen,
  95 % of the methane, 70 % of the ethylene and 60 % of the ethane stay in the gas. The gas is
  warmed to 303 K against the feed; the liquid leaves at 288 K, pumped to 2700 kPa(a). Net
  refrigeration 22.4 MW, after 1.6 MW of cold from expanding the recycle gas from 1200 to 300
  kPa(a) (efficiency 0.80, ASSUMED); a propylene refrigeration cycle evaporating at 238 K with a
  COP of 0.55 x Carnot (1.64, ASSUMED) needs 13.7 MW (P2). The cold box's internal exchange and
  temperatures are not modelled.
- **Hydrogen**: the gas is split by the `h2hc` specification into the recycle gas and the net gas
  (7.6 t/h), whose hydrogen a PSA recovers at 88 % (ASSUMED, as hydrogen-1 specifies its PSA;
  SRC-2 names PSA units) at 1150 kPa(a), counted as pure: 2.38 t/h, 39.7 kg per t of propylene,
  83 % of the 47.9 kg/t that stoichiometry would give. The PSA's purity (real 99.9 % or more) and
  the export compression (SRC-8's hydrogen booster) are not modelled.

## D-009 Fractionation (2026-12-03)

- **Deethaniser C-401** at 2700 kPa(a), a component split (ASSUMED): the hydrogen and methane, 99.95
  % of the ethylene and 99.9 % of the ethane overhead, with 0.4 % of the propylene and 0.2 % of the
  propane. Top 275.7 K (the overhead's dew point, a refrigerated partial condenser at reflux 1.5
  on its condensables, ASSUMED), bottom 342.5 K (bubble point); reboiler 13.4 MW on
  convection-section steam (Q4). The overhead joins the fuel (D-007). **Superseded by D-015**:
  that reflux and boil-up could not strip the ethane; now 100 stages at reflux 19 per mol of the
  vapour distillate, the ethylene all overhead, 0.54 % of the propylene and 0.14 % of the propane
  overhead (the stage-by-stage column's), top 267.8 K, reboiler 18.8 MW.
- **Propane-propylene splitter C-402** with an open heat pump, a component split (ASSUMED): 98.5 %
  of the propylene and 0.16 % of the propane overhead, which gives 99.6 mol% propylene; the
  bottoms (99.4 mol% propane) return to the reactors. Top 1000 kPa(a) and 292.5 K, bottom 1100
  kPa(a) and 303.9 K (Raoult). The reflux of 15 first assumed here was below the minimum;
  **reflux 20.5 on 175 stages, D-014**. The heat pump compresses the overhead vapour to 1601
  kPa(a), where it condenses 8 K above the bottoms (ASSUMED), efficiency 0.80, 12.6 MW (P4);
  the trim condenser takes 21.7 MW (Q12). SRC-1's photo caption names a heat pump compressor
  shelter.
- Pumps (S16 to the deethaniser, the product, the splitter's reflux, the feed) are in P3.

## D-010 Energy flows, utilities and the thermodynamics of the script (2026-12-03)

| per t of propylene | kWh | from |
|---|---|---|
| electricity | 862 | K-201 357, cold box 228, heat pump 209 (D-014), the deethaniser condenser's refrigeration 55 (D-015), pumps, fans and blower 13 |
| fired heat (LHV) | 2072 (7.46 GJ) | the plant's own fuel gas, no import |
| HP steam exported | 209 | core's firebox duty Q6 (300 before D-015) |
| cooling water | 1731 | E-102, E-103, the refrigeration (the deethaniser's included) and heat-pump condensers, the regenerator vent cooler |

- Electric drives for every machine (ASSUMED). No heat integration beyond E-101 and the heat
  pump.
- scripts/balance.py (balance-output contract) computes on the ideal-gas data of materials.yaml
  (the same as core's), with a liquid's enthalpy as its ideal-gas enthalpy less each component's
  heat of vaporization (thermo 0.6.1), and phase equilibrium by Raoult's law with hydrogen and
  methane non-condensable (SRC-7). This is a screening model for light hydrocarbons up to 2.7 MPa:
  no non-ideality, no heats of mixing, no pressure effect on enthalpies (L-2). Its R101 duty agrees
  with core's (32205.3 against 32205.6 kW before D-015; 32251.0 kW now, inside core's check), its
  steam export with core's Q6 (12.53 MW). The deethaniser's condenser and reboiler are the
  exception: the script takes them from the Peng-Robinson column of scripts/c401_column.py
  (D-015).

## D-011 Preliminary gate-to-gate LCI and the change from the Tier 1 dataset (2026-12-03)

`cheme assess lca --write` from the design case, per kg of propylene, `lca/dataset.yaml`. The
Tier 1 dataset `lca/datasets/propylene-propane-dehydrogenation.yaml` is removed.

- **Allocation by energy content** between propylene (45.78 MJ/kg, the LHV of S23 from the
  formation enthalpies), hydrogen (119.95 MJ/kg) and the exported steam (the heat it carries):
  89.2 %, 9.3 % and 1.5 % (88.7 %, 9.2 % and 2.1 % before D-015 cut the steam export). The library's hierarchy names energy for co-produced hydrogen and
  allocates exported steam by energy or exergy, never by credit (docs/system-model.md section 2,
  ADR 0042: an output never links to a supply). The curated rule `propylene-pdh-1` in
  lci/mappings.yaml makes it the Atlas build's (rule physical-energy). Mass allocation between
  propylene and hydrogen alone would give the hydrogen about 4 %.
- **Linked**: caustic soda 50 wt% and chlorine to chlor-alkali-1 (lca/mappings.yaml, as the Tier 1
  entry); electricity and cooling water through the shared entries. **Gaps**: propane (no library
  producer; natural-gas-processing-1 exports a mixed NGL), the dehydrogenation catalyst (never
  cut), activated alumina in and out, DMDS, phosphate; the fossil C3H6 and coke emissions (zero,
  template components without a biosphere identity).
- **Consumables** from SRC-6's Table 4.1 (D-012).
- **Consumers.** acrylic-acid-1, acrylonitrile-1, 2-ethylhexanol-1 and propylene-oxide-1 linked
  `processes/propylene-pdh-1/lca/datasets/propylene-propane-dehydrogenation.yaml`,
  `product:propylene`; their `lca/mappings.yaml` now link `processes/propylene-pdh-1/lca/dataset.yaml`,
  the same key `product:propylene`, kg, polymer grade. Their own LCA files do not change (the
  link is the Atlas build's), and `cheme assess lca --check` stays current in each.
  polypropylene-1 and cumene-1 name this entry a candidate supplier and keep their gaps.

Tier 1 against Tier 2, per t of propylene:

| | Tier 1 (one design, net gas burnt) | Tier 2 (this flowsheet) |
|---|---|---|
| propane | 1187.9 kg (midpoint of SRC-6's 1158.7 and 1217.1) | 1187.8 kg (1187.6 before D-015) |
| electricity | 846.8 kWh (SRC-6) | 862.0 kWh (808.7 before D-015, 754.7 before D-014) |
| hydrogen exported | none (burnt) | 39.8 kg |
| HP steam exported | none counted (the source's boiler steam unquantified) | 208.9 kWh (300.1 before D-015) |
| fossil CO2 | 419.1 kg | 419.5 kg (heaters 413.9, regenerator 5.6) |
| allocation | none (propylene carries all) | energy: propylene 89.2 % |

The propane and the CO2 agree by construction more than by tuning: every carbon atom not in the
propylene is burnt in both, and the hydrogen carries no carbon. The Tier 2 propane was not tuned to
SRC-6; it follows from SRC-4's selectivity and the ASSUMED splits (D-013).

## D-012 Consumables and what the balance leaves out (2026-12-03)

From SRC-6's Table 4.1 (PDH unit, per t of polypropylene), converted to propylene with its
production rates (x 59,062.5 / 59,981) and to a year at 480 kt/a, as lca/lca.yaml consumables:
catalyst 0.0256 kg/t (12.3 t/a; platinum 0.3 wt%, ASSUMED inside SRC-3's 0.1 to 1 wt%, to a
precious-metal refiner), activated alumina 1.82 kg/t (to landfill, ASSUMED equal to the make-up),
DMDS 0.455 kg/t, caustic 50 % 2.13 kg/t, phosphate 0.132 kg/t, chlorine 0.159 kg/t. Their uses
(the alumina in the dryers and guards, the DMDS for the sulfur injection SRC-1 names, the caustic
in the vent scrubber, the chlorine for the oxychlorination, the phosphate for boiler water) are our
reading. Left out, as emission exclusions with their reasons: NOx, CO, unburnt hydrocarbons and
dust of the heaters (SRC-9 names them, unquantified); the sulfur of the DMDS (0.31 kg S/t) as H2S
or SO2; the regenerator's chloride and the spent caustic; fugitive losses; flaring. SRC-6's raw
water (6.6 m3/t of PP) and its shared utilities are not counted.

## D-013 Hazards and plausibility (2026-12-03)

Hazards for the next stage's HAZOP (not assessed here):
- **Flammable gases and liquids in large inventories**: propane and propylene liquefied under
  pressure (the splitter and the heat pump, the storage) and the hydrogen-rich gas, which ignites
  over a wide range; vapour cloud explosion and BLEVE scenarios.
- **Hot hydrogen service**: the reactors, heaters and exchanger at up to 873 K with hydrogen
  partial pressures near 0.6 bar(a) in the effluent; the materials against high-temperature
  hydrogen attack and coking are a basic-engineering choice.
- **Fired heaters**: tube rupture into the firebox, flame-out and re-ignition, firing on a fuel
  gas of variable hydrogen content.
- **Catalyst transfer between hydrogen and air**: the moving catalyst passes from the hydrocarbon
  and hydrogen side to the oxygen-containing regenerator and back; the isolation (lock hoppers,
  nitrogen purges) is what keeps air and hydrocarbons apart; a coke burn running away overheats
  the catalyst.
- **Chlorine, HCl and DMDS**: toxic chlorine make-up and HCl in the regenerator vent; DMDS and the
  H2S it forms.
- **Cold box**: low-temperature embrittlement, hydrogen leaks into the cold box's casing.

Plausibility:
- **Yield 0.842 kg/kg** (propylene per propane): inside SRC-6's two figures (0.822 to 0.863, near
  their midpoint), 0.008 below SRC-1's 85 %. The 90 % selectivity per pass is SRC-4's; C3s equal to 2.3 % of
  the product leave with the fuel gas (the cold box's 1 % slip into the net gas and the
  deethaniser's), ASSUMED splits.
- **Electricity 862 kWh/t** (809 before D-015, 755 before D-014), 1.8 % above SRC-6's 847 kWh/t:
  not counted are the cooling-water pumps and fans (in the shared proxy), feed treatment,
  nitrogen and instrument air, buildings; the refrigeration and heat-pump powers rest on ASSUMED
  efficiencies.
- **Hydrogen 39.8 kg/t** against 47.9 kg/t from stoichiometry: the hydrogenolysis consumes some,
  12 % stays in the PSA tail gas, the coke makes a little.
- **Energy**: fired heat 7.46 GJ/t, of which 5.0 GJ/t go to the reactors (the dehydrogenation heat
  alone is 3.1 GJ/t at 873 K).

## D-014 The C3 splitter's reflux was below its minimum: reflux 20.5 on 175 stages (2026-12-23)

**Finding.** A library-wide screen (ideal solution, Underwood) put C-402's minimum reflux at
about 15.8 against D-009's reflux of 15. Checked here independently with Peng-Robinson
(thermo 0.6.1, SRC-7; propylene-propane kij 0.0078 from thermo's ChemSep PR table), the
column's pressures (1000 kPa(a) top, 1100 kPa(a) bottom, D-009) and the real feed: S22 leaves
the deethaniser as saturated liquid at 2700 kPa(a) and flashes when let down onto the feed
stage, 41 % of it to vapour (q 0.59), not a saturated liquid. The relative volatility of
propylene to propane from PR is not constant: 1.10 at the top (99.6 % propylene), 1.19 at
the feed, 1.21 at the bottom. Underwood with q 0.59 gives 16.8 with the bottom's volatility,
19.0 with the feed's and 33.7 with the top's; the pinch on the PR equilibrium curve with
constant molar overflow is at the feed, 18.9. Stage by stage (scripts/c402_column.py, below)
the reflux the split needs falls with the stages to 22.5 at 150, 20.3 at 175, 19.4 at 200 and
18.7 at 300 stages (each with its best feed stage): **the minimum reflux is about 18.7**. At
reflux 15 the column reaches 86 mol% propylene overhead and 85 % recovery whether it has 175
or 300 stages, against 99.6 mol% and 98.5 % (D-009). The design could not make its product.

**Model.** ADR 0118 models every column stage by stage. This entry has no simulation model
(no process/simulation.yaml; its reactors, cold box and PSA are core's propagation with
ASSUMED splits), so the column is our own script, as the heat pump is the balance script's:
scripts/c402_column.py reads S22 and S23, solves the propylene-propane column with PR on N
equilibrium stages (total condenser and partial reboiler included, pressure linear from top to
bottom), the component balances by Newton's method and the vapour flows from each stage's
energy balance, and writes nothing. The flowsheet keeps C402 a component separator with D-009's
split; the script shows the split is reached and sets the reflux the heat pump is sized on.
Limits: the feed's 15 ppm of C2s are left out (they go overhead); one kij, so the volatility
near pure propylene (1.10), which sets the stages, carries PR's uncertainty: a few per cent in
it moves the minimum reflux by several units; ideal stages.

**Decided** (ASSUMED): reflux **20.5**, 1.1 x the stage-by-stage minimum, on **175 equilibrium
stages** (173 trays and the condenser and reboiler), feed on stage 113, the best for 175. The
script gives 99.657 mol% propylene on a C3 basis (the split's 99.614), 98.54 % recovery
(98.5 %) and 0.61 mol% propylene in the bottoms; condenser 124.8 MW, reboiler 116.8 MW (the
feed's flash vapour is why the reboiler needs less than the condenser removes). A heat-pumped
splitter trades reflux for stages, its energy being the compressor's; 1.1 x the minimum is
the usual order for close-boiling splitters, and 175 stages keep the tower in the range SRC-8's
113.3 m splitter suggests (our arithmetic, not the source's: 173 trays at an ASSUMED 0.9 tray
efficiency and 0.6 m spacing are about 115 m).

**Consequences** (scripts/balance.py at C402_REFLUX 20.5, written into the flowsheet): the heat
pump compressor P4 12.56 MW (9.34 before), the trim condenser Q12 21.73 MW (18.52), P3 902 kW
(874; the reflux pump). The overhead vapour's latent heat (124 MW by thermo's heats of
vaporization) covers the 117 MW the reboiler needs; the rest condenses in the trim condenser.
Electricity 808.7 kWh/t (754.7), cooling water 1538 kWh/t (1485); the material balance, the
steam export and the allocation shares do not change (the split is the same). The LCA is
regenerated (`cheme assess lca --write`); the benchmark reason for the electricity (847 kWh/t,
SRC-6) is updated.

Rejected: more stages at reflux 15 (infeasible at any count); a lower purity or recovery (the
product specification is D-002's); cooling the feed to a saturated liquid (it would lower the
minimum by about one unit, but the bubble point at the feed stage, 299 K, is below the cooling
water's return).

**C-401 checked briefly, not changed.** The same screen flagged the deethaniser (reflux 1.5 on
the condensables against a minimum of about 3). With PR at 2700 kPa(a): the feed S16 at 288 K
is 48 K below its bubble point (q 1.62); D-009's reflux is 1.11 per mol of the vapour
distillate (hydrogen and methane included); Underwood gives anything from 1.8 (the top's
volatilities) to 21.6 (the bottom's), 6.4 with their geometric mean, so it settles nothing for
this non-sharp split (propane and propylene both slip overhead). The tighter limit looks to be
the stripping: with the balance script's reboiler (13.4 MW, about 5000 kmol/h of boil-up) the
stripping factor of ethane at the reboiler is 0.92, below 1, so no number of stages leaves only
0.1 % of the ethane in the bottoms as the split assumes; a stripping factor of 1 needs about
16 MW. Settled stage by stage in D-015: the stripping limit holds (minimum boil-up about 6000
kmol/h), the minimum reflux is about 14 per mol of distillate, the design 19 on 100 stages.

## D-015 The deethaniser could not strip its ethane: reflux 19 on 100 stages (2026-12-24)

**Finding.** D-014's brief check holds stage by stage. D-009's split leaves 0.1 % of the feed's
ethane in the bottoms (the ethane C-402 then carries into the propylene). The bottoms leave at
341.7 K and 2700 kPa(a), where Peng-Robinson puts ethane's K-value at 1.815. The stripping factor
K V / L at the reboiler, with L = V + B and B = 4892 kmol/h, reaches 1 only for a boil-up of
B / (K - 1) = **6000 kmol/h, the minimum boil-up whatever the stages** (about 16 MW). At D-009's
reflux the column on 100 stages boils up 3900 kmol/h and leaves 87 % of the ethane in the
bottoms, not 0.1 %. The design could not make its split, and more stages could not fix it: the
boil-up follows from the reflux, so the reflux has to rise.

**Reflux definition.** Reflux per mol of the vapour distillate S21, hydrogen and methane
included, as the library's minimum-reflux screen measures it. D-009's "1.5 on its condensables"
is 1.11 on this basis (S21's C2s and C3s are 74 mol% of it).

**Model.** scripts/c401_column.py, our own, the sibling of D-014's c402_column.py:
- Peng-Robinson for both phases (thermo 0.6.1, SRC-7), kij from thermo's ChemSep PR table for
  every pair but ethylene with propylene and with propane (not in the table, zero);
- the six components of S16; K-values from each phase's fugacity coefficients at the stage's
  temperature and compositions. The dissolved hydrogen and methane are handled by the equation of
  state and leave in the vapour of the partial condenser (stage 1), which is the distillate S21;
- stage N is the reboiler; 2700 kPa(a) throughout (no pressure drop);
- the feed S16 enters as liquid at 288.15 K, 47.6 K below its bubble point (335.8 K);
- the bubble-point method: component balances by the Thomas algorithm, stage temperatures from
  bubble points, vapour flows from each stage's energy balance with PR enthalpies;
- specified: S21's flow (140.6 kmol/h) and the reflux. The ethane slip is the target, the C3
  slips are results.

The script writes nothing. scripts/balance.py calls it at the design for the reboiler Q4, the
condenser (its refrigeration in P3 at the COP of 2.63, and Q11) and S21's temperature leaving
the condenser. Underwood (D-014: 1.8 to 21.6) brackets the minimum but cannot fix it for this
non-sharp split with a heavily subcooled feed.

**Minimum reflux.** The reflux needed for 0.1 % of the ethane in the bottoms, each count with
about its best feed stage:

| stages | 40 | 60 | 80 | 100 | 120 | 200 | 300 |
|---|---|---|---|---|---|---|---|
| reflux | 38.8 | 26.4 | 21.0 | 18.9 | 17.7 | 15.8 | 15.0 |

The best feed is near the top, about a tenth of the way down: the subcooled feed condenses vapour
where it enters. On 100 stages, feeding on stage 11 needs 18.9; stage 8 or 15 needs 19.2, and
stage 5 needs 21.2. Extrapolated to infinite stages, **the minimum reflux is about 14** (13.6
with a power law in N, 14.6 with an exponential, through the 120- to 300-stage points). The boil-up
approaches the stripping limit: 6340 kmol/h on 300 stages at reflux 15.0 (reboiler 16.9 MW).

**Decided** (ASSUMED): **100 equilibrium stages** (the partial condenser and the reboiler
included), **feed on stage 11**, **reflux 19 per mol of the vapour distillate**, 1.3 to 1.4 x the
minimum. Fewer stages cost reflux steeply (80 stages need 21, 60 need 26), and more save little
(120 need 17.7). Results:
- ethane in the bottoms 0.091 % (the split's 0.1 %); propylene overhead 0.54 % and propane 0.14
  % (D-009 assumed 0.4 % and 0.2 %); the ethylene all overhead;
- condenser 267.8 K (D-009's Raoult dew point was 275.7 K); bottom 341.7 K (the balance script's
  Raoult bubble point, 342.5 K, stays S22's temperature);
- boil-up 7056 kmol/h, a stripping factor of 1.07 at the reboiler;
- condenser 8.66 MW with refrigerant at 263 K; reboiler 18.83 MW.

**Flowsheet.** C401's recovery keeps the ethane's 0.999 (the specification). It takes the
column's ethylene (1.0), propylene (0.0054) and propane (0.0014). After propagation the
propylene going to fuel rises by 2 kmol/h, and the propane fed rises by 10.5 kg/h (1187.8 kg per
t, from 1187.6). The column was rerun on the propagated S16 (5032 kmol/h) and gives the figures
above.

**C-402.** The ethane C-401 leaves in its bottoms goes over the top of C-402 into the product: 36
ppm of C2s in the propylene, with no ethylene now. c402_column.py on the new S22 gives 99.651
mol% propylene (specification 99.613) and 98.54 % recovery, so D-014's design stands. The ethane
specification was kept rather than relaxed. At 1 % in the bottoms the product would carry about
360 ppm of ethane. The flowsheet's product, 99.61 mol% at C-402's split, would fall to about
99.58 mol%, below D-002's 99.6. Only the column's small margin (99.65 on a C3 basis) would
still cover it.

**Consequences** (scripts/balance.py, written into the flowsheet, propagated for Q6):

| | now | before |
|---|---|---|
| Q4, reboiler | 18.83 MW | 13.38 MW |
| P3, with the condenser's refrigeration | 4.06 MW | 0.90 MW |
| Q11 | 11.95 MW | 0.48 MW |
| Q6, HP steam exported | 12.53 MW | 18.01 MW |

The fuel is set by the light ends, so every MW of reboiler steam is a MW less exported. Per t of
propylene:

| | now | before |
|---|---|---|
| electricity | 862.0 kWh | 808.7 kWh |
| steam exported | 208.9 kWh | 300.1 kWh |
| cooling water | 1731 kWh | 1538 kWh |
| fossil CO2 | 419.5 kg | 419.0 kg |

The allocation shares move to 89.2 / 9.3 / 1.5 % (88.7 / 9.2 / 2.1). The LCA is regenerated, and
the benchmark reason for the electricity is updated: 1.8 % above SRC-6's 847 kWh/t, where it was
4.5 % below.

Rejected:
- more stages at D-009's reflux: the stripping limit;
- a relaxed ethane specification: C-402's purity, above;
- 1.2 x the minimum: about 17 would need well over 120 stages for little saving.

Not studied: preheating the subcooled feed against a process stream, which would move duty from
the reboiler but leave the minimum boil-up as it is; a lower pressure with colder refrigeration;
tray efficiency and the column's height.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S31, S35, the recycle-gas share, every flow and composition but the feeds' | propagate: four specs, R101, R102 (equilibrium), H101, R201, separators, tears S17 and S24 | reactions.yaml, the splits, the targets, the temperature and pressure of S7, R102's approach |
| Q6, Q8 | propagate: conversion-step duties | the fuel, the air, the temperatures, Q2 to Q5 |
| Q1 to Q5, Q7, Q9 to Q12, P1 to P4, the temperatures of S4, S5, S12, S22, S24 | scripts/balance.py | any stream (rerun the script after propagate, write its values, then propagate again for Q6 and Q8) |
| C402's reflux (balance.py's C402_REFLUX), stages and feed stage | scripts/c402_column.py (stage by stage, Peng-Robinson; writes nothing) | S22, S23, the splitter's pressures (D-014) |
| C401's stages, feed stage and reflux; Q4 and the condenser in P3 and Q11 (through balance.py); C401's C3 and ethylene recoveries | scripts/c401_column.py (stage by stage, Peng-Robinson; writes nothing; balance.py calls it) | S16, S21, the deethaniser's pressure (D-015); a changed C3 slip is copied into C401's recovery by hand and propagated |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `reactor: equilibrium` with an `approach` (R102), an ideal-gas equilibrium at the outlet's
  temperature and pressure
- `reactor: conversion` with gas-phase reactions and duties on the ideal-gas basis (ADR 0059):
  R101 checked against a given duty, H101 and R201 written
- `specs:` with four design specifications: a feed's flow for an annual product, a splitter's
  fraction for a mole fraction, and two feeds' flows for mole fractions (ADR 0070)
- `recovery:` component separators on seven steps (ADR 0070); `tears:` on two streams (ADR 0060)

## Core limits hit (each a candidate core issue)

- **L-1** No continuous column model: C-401 and C-402 are component splits, their duties and the
  heat pump from the script; core#400 (commented with this case). Both columns are checked stage
  by stage in our own Peng-Robinson scripts (D-014, D-015).
- **L-2** No property package for C2/C3 hydrocarbons with hydrogen (the benchmarked syngas package
  stops at methane): bubble and dew points, the flashes and the latent heats stay in the script on
  Raoult's law.
- **L-3** Core writes no duty for an equilibrium reactor step: R102's dehydrogenation heat (Q3)
  comes from the script; core#403 (commented).
- **L-4** A firebox (a conversion step) can take its other energy streams only as given or
  assumed duties, not as another model's calculated duty, so Q2 is the script's (core checks it
  against R101's model); and no design specification can vary a fuel or a fuel split for an
  energy target, so the steam export is the remainder; core#409 (commented).
- **L-5** No shaft power of a compressor or expander (K-201, the heat pump, the recycle-gas
  expander) from core; core#411 (commented).
- **L-6** No solid phase: the coke is a "vapour" stream with graphite's data in the ideal-gas
  block, and the circulating catalyst is not a stream.
- **L-7** No isothermal flash for the cold box, the combined feed or the deethaniser's
  condenser: core#397 (commented).

## Open inputs

- The by-product split and the coke make of a commercial unit, a rate law and the bed-by-bed
  temperatures (D-004).
- The combined feed exchanger's profile and approach (D-005).
- The cold box's splits and refrigeration against a property package (D-008); the PSA's recovery
  and purity.
- The splitter's stages and reflux against a measured propylene-propane VLE or a second
  property package (D-014: Peng-Robinson with one kij), the heat pump's temperature lift (D-009).
- The deethaniser C-401 against a second property package or measured VLE with hydrogen and
  methane, its tray efficiency and pressure drop, and the ethylene-propylene and
  ethylene-propane kij the ChemSep table lacks (D-015); whether the reboiler steam is better
  spent there or exported (D-007).
- A depropaniser and the selective hydrogenation with a real C3 LPG feed (D-001, D-003).
- The steam export against a turbine drive or fuel-gas export (D-007).
- Heater emissions, the sulfur and chloride fates (D-012); a commercial product specification
  (D-002); a second open source with a unit's consumptions for the benchmarks.
