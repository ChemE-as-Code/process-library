# Design decisions

Hydrogen by PEM water electrolysis, concept stage (issue ChemE-as-Code/process-library#117,
coverage item `hydrogen`, variant `pem`). One entry per decision: what was decided, why, what was
rejected, and what it assumes. The numbers live in the YAML files and in `scripts/balance.py`;
this file keeps the reasons.

## Source register

The sources read for this entry (SRC-1 to SRC-5, SRC-8, SRC-9) and the packages queried for property values
(SRC-6, SRC-7); facts and numbers are restated in our own words with their locator. No table,
figure or text is copied.

| id | source | access | what it gives here |
|---|---|---|---|
| SRC-1 | Wang, X.; Star, A.G.; Ahluwalia, R.K. (2023) Performance of Polymer Electrolyte Membrane Water Electrolysis Systems: Configuration, Stack Materials, Turndown and Efficiency, *Energies* 16, 4964, doi:10.3390/en16134964 (Argonne National Laboratory; PDF read 2026-12-13) | CC BY 4.0 (NOTICE.md); facts restated, nothing copied | Table 1 (status of a 1 MW stack): 30 bar (450 psi) hydrogen outlet, 80 C, 2 A/cm2 at 1.9 V, stack 51.1 kWh/kg (65.3 %) and system 55.3 kWh/kg (60.3 %), water stoichiometry 183, 60 000 h stack life. Section 4.1: 200-300 cells of nearly 1000 cm2 in a 1 MW stack at 500-600 V; differential pressure with the cathode up to 3 MPa; a thick membrane (N117) and a platinum recombination layer against hydrogen crossover. Section 4.2: the anode near ambient pressure, an anode loop with a mixed-bed deioniser, a radiator with a 5-10 C temperature rise, up to 10 kg/s of water per MW. Section 4.3: high-pressure water separator, chiller below 30 C, low-pressure hydrogen separator venting the dissolved hydrogen, two-bed TSA regenerated with 20 % of the dry hydrogen heated to 200 C and a blower of about 6 psi. Section 4.4, Eq. 15: transformer-rectifier efficiency 95 % at rated power. Section 4.6: hydrogen crossover loss 1.3 % at 2 A/cm2 (N117, 3.10 MPa cathode), 1.8 % at 1, 2.9 % at 0.5 and 4.8 % at 0.25 A/cm2; 0.3 % dissolved in the recovered water; Henry constant 1.56 mg H2 per kg water and bar; the anode gas reaches 4 % H2 in O2 at 150 mA/cm2 and stays below half the lower flammability limit (about 2 %) above 350 mA/cm2. Section 4.7: system 55.2 kWh/kg at the beginning and 61.5 at the end of life |
| SRC-2 | Hubert, M.; Peterson, D.; Miller, E.; Vickers, J.; Mow, R.; Howe, C. (2024) *Clean Hydrogen Production Cost Scenarios with PEM Electrolyzer Technology*, US DOE Hydrogen Program Record 24005, 20 May 2024 (PDF read 2026-12-13) | US government work, public domain; facts restated | Table 1: plant 50 000 kg/day, system about 57 kWh/kg, stack replacement every 40 000 h; footnote f: 30 bar hydrogen outlet. Section on system electricity usage and lifetime (p. 8): the 2022 status stack at 2 A/cm2 and 1.9 V at the beginning of life (51 kWh/kg) plus 4.2 kWh/kg of balance of plant (water treatment, power electronics, thermal management, hydrogen drying) = 55.2 kWh/kg; 4.8 mV per 1000 h over 40 000 h, stack 55.6 kWh/kg at the end of life and 53.3 on average, system 57.5 kWh/kg on average |
| SRC-3 | IRENA (2020) *Green Hydrogen Cost Reduction: Scaling up Electrolysers to Meet the 1.5 C Climate Goal*, International Renewable Energy Agency, Abu Dhabi, ISBN 978-92-9260-295-6 (PDF read 2026-12-13) | free use with acknowledgement of IRENA (its terms, NOTICE.md); facts restated | p. 35: a PEM system needs a gas separator, a de-oxygenation step (typically not needed for differential pressure) and a dryer on the cathode side; differential pressure typically 30-70 bar. p. 40: 9 kg of water per kg of hydrogen stoichiometrically, 18-24 kg with demineralisation at typical consumption. Table 6 (p. 65), PEM 2020: cell pressure below 30 bar, hydrogen purity 99.9-99.9999 %, stack 47-66 and system 50-83 kWh/kg, 50-80 C, stack life 50 000-80 000 h |
| SRC-4 | US DOE Hydrogen and Fuel Cell Technologies Office, *Technical Targets for Proton Exchange Membrane Electrolysis* (web page, read 2026-12-13), https://www.energy.gov/eere/fuelcells/technical-targets-proton-exchange-membrane-electrolysis | US government work, public domain; facts restated | the 2022 status: stack 51 kWh/kg (65 % LHV) and system 55 kWh/kg (61 %) at 2.0 A/cm2 and 1.9 V, degradation 4.8 mV per 1000 h, 40 000 h; the efficiencies include a 2.5 % hydrogen crossover loss. A cross-check of SRC-2 |
| SRC-5 | IPCC (2014) Annex III: Technology-specific cost and performance parameters, in *Climate Change 2014: Mitigation of Climate Change*, WGIII contribution to AR5, Table A.III.2 | cited facts (the library's terms for IPCC single values, lci/open/NOTICE.md) | onshore wind life cycle emissions, median 11 g CO2eq/kWh (7.0-56); the value of lca/factors.yaml and lci/open/electricity-renewable.yaml (D-011) |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (Caleb Bell, MIT) through `cheme chemistry thermo hydrogen oxygen water --fit 250,600`: ideal-gas formation enthalpies (ATcT, `ATCT_G`), standard entropies (CRC), heat capacities fitted to `HEOS_FIT` (H2, O2) and `TRCIG` (H2O) over 250-600 K, critical constants (`HEOS`) | open-source packages; single values, facts only, with their source (library ADR 0037) | process/materials.yaml; every gas enthalpy of scripts/balance.py (D-005) |
| SRC-7 | Wagner, W.; Pruss, A. (2002) The IAPWS formulation 1995 for water, J. Phys. Chem. Ref. Data 31, 387, as implemented in `chemicals` 1.5.2 (`iapws95_Psat`, `iapws95_rhol_sat`); CODATA Key Values (Cox, Wagman, Medvedev 1989) for the formation enthalpy of liquid water | open formulation; package values (ADR 0037); CODATA single values | the water vapour that saturates every gas, the anode loop's density (D-005, D-007); the heat of reaction of WS and the liquid water's enthalpy |
| SRC-8 | Badgett, A.; Brauch, J.; Thatte, A.; Rubin, R.; Skangos, C.; Wang, X.; Ahluwalia, R.; Pivovar, B.; Ruth, M. (2024) *Updated Manufactured Cost Analysis for Proton Exchange Membrane Water Electrolyzers*, NREL/TP-6A20-87625 (PDF read 2026-12-13) | US government laboratory report, public domain; facts restated | Table 1 (baseline 1 MW stack): Nafion 117 membrane, iridium anode at 2 mg/cm2, platinum cathode at 1 mg/cm2, platinum-coated sintered titanium anode transport layer, carbon-paper cathode layer, platinum-coated titanium bipolar plates, thermoplastic frames, 300 cells of about 900 cm2; section 2.1.3: bipolar plates of 1.5 mm titanium (the text gives a literature range of 0.1 to 5 mm) with a physical-vapour-deposited platinum film; the platinum film of the transport layer is 0.1 um thick |
| SRC-9 | Nuss, P.; Eckelman, M.J. (2014) Life cycle assessment of metals: a scientific synthesis, PLOS ONE 9(7): e101298, doi:10.1371/journal.pone.0101298, Supporting Information S1 Table S38 (read 2026-12-13) | CC BY 4.0 (NOTICE.md); single figures restated | global cradle-to-gate climate change of iridium (8 860 kg CO2-eq/kg, 95 % interval 7 000 to 11 200), platinum (12 500) and titanium (8.1), through the shared entries of lci/open (D-014) |

Read but not used for numbers: Commission Delegated Regulation (EU) 2023/1184 is named as the
context of the electricity decision (D-011) only; its articles were not read in this session.
Not read, so not used: the papers SRC-1 cites for its crossover model and flammability limits
(Schroeder et al.), and the H2A model files behind SRC-2.

## Core and library models checked

- **Core's cell model** (`cheme process cell`, core 1.17.0): a Faraday balance from a specified
  current, Faradaic efficiency and voltage, with a crossover of each product to the other
  electrode's outlet; the DC power is counted once on W0. No polarisation model: the voltage is
  an input (D-004). It reports the isothermal heat Q = P - extent x dH at 298 K; the stack heat
  the flowsheet carries (Q2) comes from the balance script's energy balance of the step (L-2).
- **Core's adsorption model** (`cheme process adsorption`): needs sourced isotherms of water on
  the dryer's adsorbent; none was read, so the TSA dryer is a component separator (D-008, L-4).
- **Library producers**: hydrogen-1 makes hydrogen by steam methane reforming and chlor-alkali-1
  as a co-product of chlorine; neither is water electrolysis. demineralised-water-1 makes the feed
  water (D-009). The library had no renewable electricity entry: the shared `electricity` is the
  site's grid; this entry adds `electricity-wind-onshore` (D-011).

## D-001 Route: PEM water electrolysis, differential pressure (2026-12-13)

Decision: water electrolysis in proton exchange membrane (PEM) stacks operated at differential
pressure, the cathode at about 3 MPa and the anode near atmospheric pressure, with the system
configuration of SRC-1 (sections 4.1 to 4.4). Process id `hydrogen-pem-electrolysis-1`: the
route in the id as for co2-electrolysis-bpm-1 and ammonia-cracking-1, so that an alkaline entry
(`hydrogen-alkaline-electrolysis-1`) can follow beside it.

Reason: issue #117 asks for PEM and alkaline electrolysis first. PEM goes first because (1) it
delivers the hydrogen at 30 bar without a compressor (SRC-1 Table 1, SRC-2 footnote f), which is
e-fuels-1's feed pressure (3.0 MPa(a)) and leaves a let-down for e-methane-1; (2) SRC-3 (p. 26)
finds both alkaline and PEM stacks flexible enough to follow wind and solar, the system's
flexibility being limited by the balance of plant such as compressors, which this design does not
have; (3) one open, CC BY source (SRC-1) gives a complete
system configuration with its losses, and the US DOE's status (SRC-2, SRC-4) gives a
cross-checked stack performance and degradation, so both the stack and the balance of plant are
sourced.

Rejected:
- **Alkaline electrolysis** first: the most installed technology, but no open source read gives a
  system configuration with its losses at the same depth as SRC-1, and the atmospheric designs
  need a compressor to 30 bar. It is the next variant (coverage `alkaline`).
- **Balanced-pressure PEM** (both sides at 30 bar): no oxygen at pressure is wanted (D-010), and
  SRC-1 analyses the differential design.
- **Solid oxide and AEM electrolysis**: lower maturity (SRC-3 Table 6).
- **Steam methane reforming**: hydrogen-1 already covers it (#117's reference).

## D-002 Capacity, operating hours and design point (2026-12-13)

Decision: 100 stacks of the 1 MW class, 2070.5 kg/h (49.7 t/d) of dry hydrogen, about the
50 000 kg/day plant of SRC-2's cost scenarios. One steady design point at rated current density;
8000 h/a full-load equivalent (ASSUMED).

Reason: SRC-2's plant size, so the system figures compare directly; the per-kg inventory does not
depend on the hours, which only scale the annual figures.

Rejected: a renewable profile with part load (SRC-2's 50-75 % capacity factors): the efficiency
rises at part load and the hydrogen in the oxygen rises too (SRC-1 section 4.6); no part-load
model is built at the concept stage (L-5).

Assumptions: 8000 h/a; steady state.

## D-003 Stack arrangement (2026-12-13)

Decision: 100 stacks of 280 cells of 1000 cm2 active area at 2 A/cm2 (2000 A per cell), 28 000
cells modelled as one DC load in process/cells.yaml.

Reason: SRC-1 section 4.1 gives 200-300 cells of nearly 1000 cm2 per 1 MW stack at 500-600 V;
280 x 1.996 V = 559 V lies in that range and 280 x 2000 A x 1.996 V = 1.12 MW per stack. 2 A/cm2
is the rated point of SRC-1 Table 1, SRC-2 and SRC-4.

Assumptions: the split into stacks and rectifier circuits does not change the balance.

## D-004 Cell performance: the lifetime-average voltage, crossover and recombination (2026-12-13)

Decision: the cell at 1.996 V, the average over a 40 000 h stack life of SRC-2's 1.9 V at the
beginning of life rising 4.8 mV per 1000 h (1.9 + 0.0048 x 20). Of the hydrogen the current
makes, 1.3 % crosses the membrane (SRC-1 section 4.6 at 2 A/cm2 and 3.10 MPa); an ASSUMED three
quarters of it is oxidised back to water by the membrane's platinum recombination layer (SRC-1
section 4.1) and a quarter reaches the anode gas. To the cell model the recombined hydrogen is a
Faradaic loss (0.99025) and the rest a crossover of 0.3282 % of the hydrogen formed; an ASSUMED
0.1 % of the oxygen formed crosses to the cathode. 80 C, isothermal.

Reason: an inventory for a plant over its life should carry its average performance, not the
best day: SRC-2 gives both and states the average system figure (57.5 kWh/kg). The recombination
share comes from SRC-1's own figures: at 350 mA/cm2 the anode gas holds about 2 % H2 (section
4.6), while the crossover loss there is about 4.0 % (between 4.8 % at 250 and 2.9 % at 500
mA/cm2), which would give about 7.5 % if all of it reached the anode gas; a quarter matches. At
2 A/cm2 the anode gas then holds 0.65 vol% H2 (dry). Counting all 1.3 % in the anode gas would
give 2.5 vol%, above SRC-1's limit of half the lower flammability limit at rated load, which
SRC-1 does not report.

Rejected: the beginning-of-life voltage (the best case; the script still reports the plant's
beginning-of-life figure, 54.6 kWh/kg, against SRC-1's 55.3 and SRC-2's 55.2); SRC-1's 60 000 h
life (SRC-2's 40 000 h is the replacement interval of the costed plant and SRC-4's status).

Assumptions: the recombination share constant with current density; the voltage linear in time;
Faradaic losses other than the recombined crossover neglected.

## D-005 Balance of plant and energy (2026-12-13)

Decision: transformer-rectifiers at 95 % (SRC-1 Eq. 15 at rated power); the anode water loop
circulates 183 times the water consumed (SRC-1 Table 1) with a pump of 300 kPa head and 75 %
efficiency (ASSUMED); every heat goes to air: the stack heat through a radiator (dry cooler), the
oxygen cooler to 40 C (ASSUMED), with fans of 0.01 kW per kW rejected (ASSUMED); a hydrogen
chiller to 30 C at a COP of 4 (ASSUMED). The stack heat to the loop (Q2, 23.8 MW) is the energy
balance of the stacks in scripts/balance.py: the DC power less the enthalpy the two outlets carry
above the water fed (ideal-gas H2, O2 and vapour from SRC-6; liquid water at 75.3 J/(mol K)).

Reason: SRC-1 names these units and their sizes; the efficiencies are ordinary values for such
equipment. The result, 0.49 kWh/kg of balance of plant beside 2.84 kWh/kg of rectifier loss,
gives a system of 57.31 kWh/kg against SRC-2's 57.5 (and 54.58 at the beginning of life against
55.2 and 55.3); the loop's temperature rise, 6.1 K, lies in SRC-1's 5-10 K.

Rejected: cooling water (no site utility at a generic wind site; a cooling tower would add water
consumption); a heat user for the 80 C loop heat (none at the generic site).

Assumptions: pump head, fan powers, chiller COP; no transformer no-load or auxiliary loads (control
system, ventilation, lighting).

## D-006 Hydrogen purity: deoxo bed and TSA dryer (2026-12-13)

Decision: a palladium deoxo bed (R-201, adiabatic, 99 % of the oxygen converted, ASSUMED) after
the knock-out and a two-bed TSA dryer (A-201). Product: dry hydrogen with about 5 ppm(mol) O2, at
least 99.999 mol% H2, at 3000 kPa(a) and 303-311 K.

Reason: the e-fuel catalysts downstream (nickel methanation, Fischer-Tropsch cobalt) and a
fuel-cell use want oxygen and water in the ppm range; IRENA (SRC-3 p. 35) lists a deoxo step for
PEM, typically not needed for differential pressure, so it is kept as cheap insurance for the
ASSUMED oxygen crossover. The purity lies in SRC-3's 99.9-99.9999 % for PEM.

Rejected: no deoxo (SRC-1's configuration): the cathode gas would carry about 500 ppm O2 at the
ASSUMED crossover.

Assumptions: the deoxo water is removed by the dryer; the dryer removes water below the product
specification (a few ppm, not counted).

## D-007 Water separation and the dissolved hydrogen (2026-12-13)

Decision: the cathode outlet (hydrogen, vapour and about 131 t/h of water dragged through the
membrane, 3.5 H2O per proton) passes a high-pressure water separator at 80 C (V-102), a chiller
and knock-out at 30 C (E-103, V-103), and the recovered water is degassed at 120 kPa(a) (V-104)
before it returns to the tank. The dragged water is sized so that the hydrogen dissolved in it at
the cathode pressure is SRC-1's 0.3 % (Henry's law with SRC-1's constant); that hydrogen is
vented at V-104. Separators are component separators with the script's splits; gases leave
saturated (IAPWS-95, Raoult and Dalton). Pressure drops ASSUMED (3100 to 3000 kPa(a)).

Reason: SRC-1 section 4.3's configuration; its 0.3 % loss sets the drag.

Rejected: recovering the vented hydrogen (a compressor for 6 kg/h is not justified at concept).

## D-008 TSA regeneration (2026-12-13)

Decision: a closed regeneration loop with 20 % of the dry hydrogen heated to 200 C and a blower of
about 6 psi (SRC-1 section 4.3), the regeneration gas cooled and its condensate returned to the
tank; heater on half of the time (ASSUMED), blower efficiency 0.6 (ASSUMED); 183 kW.

Reason: SRC-1's configuration loses no hydrogen to regeneration.

## D-009 Water supply (2026-12-13)

Decision: demineralised water from demineralised-water-1 (reverse osmosis and mixed-bed ion
exchange, 5 bar(a)), polished further by a mixed-bed ion exchanger in a side stream of the anode
loop (SRC-1 section 4.2). The make-up closes the tank: 9.35 kg per kg of hydrogen, of which 9.00 kg
is split in the stacks and 0.36 kg leaves as vapour with the vents. With demineralised-water-1's
raw water (about 1.4 kg per kg of product) the plant takes about 13 kg of raw water per kg of
hydrogen, against SRC-3's 18-24 kg with demineralisation (p. 40), which includes cooling water
this air-cooled plant does not use.

Rejected: raw water treated inside the boundary (demineralised-water-1 already models it with its
reject).

## D-010 Oxygen: vented; hydrogen in the oxygen (2026-12-13)

Decision: the anode oxygen (16.5 t/h, 7.99 kg per kg of hydrogen) is cooled to 40 C, its
condensate returned, and vented with its crossover hydrogen (6.8 kg/h, 0.65 vol% dry) and water
vapour. In the inventory it is an emission without burden (O2 and H2O free); hydrogen is the only
product, no allocation (docs/system-model.md).

Reason: at a generic site there is no oxygen buyer, and selling it needs compression, drying and
a purity specification that are not designed. If it were sold, it would be a co-product: its
price per kg is a small fraction of hydrogen's, so the system model would allocate economically
and most of the burden would stay with the hydrogen; that case is left to a variant with a buyer.

Hazards (concept): the anode gas must stay below half the lower flammability limit of hydrogen in
oxygen (about 2 %, SRC-1 section 4.6); at rated load it holds 0.65 %, but it rises at part load
(4 % at 150 mA/cm2 in SRC-1), which limits the turndown to about 15 % of rated power (SRC-1); a
hydrogen-in-oxygen analyser with a trip, the oxygen vent's location and oxygen-enriched zones are
for basic engineering. Hydrogen at 30 bar: leaks, embrittlement-resistant materials, purging.

## D-011 Electricity: onshore wind under a power purchase agreement (2026-12-13)

Decision: the plant's electricity (57.31 kWh/kg AC) is onshore wind bought directly under a power
purchase agreement. Core's study characterises it with the IPCC AR5 life cycle median, 11 g
CO2eq/kWh (SRC-5, lca/factors.yaml); the Atlas build links the new shared entry
`electricity-wind-onshore` (lci/mappings.yaml), whose open target
(lci/open/electricity-renewable.yaml) carries the same value; scenarios on the 2025 German and
EU-27 grids (Ember 2025, packaged in core) show the same plant on grid power.

Reason: the consumers of electrolytic hydrogen in the library are e-fuels, which are only
defensible on renewable power, and the EU rules for such fuels (Commission Delegated Regulation
(EU) 2023/1184, context only, not read here) set when a grid or direct supply counts as
renewable. The IPCC median is the open renewable factor already approved for the library's grid
mixes (lci/open/sources/electricity-factors.yaml), so a kWh of wind weighs the same everywhere in
the library. Onshore rather than offshore: the more common supply for an inland site (ASSUMED);
the medians differ by 1 g (12 offshore).

Rejected: the grid default (`electricity`): a German grid mix makes 19.1 kg CO2-eq per kg of
hydrogen (scenario grid-de), more than steam reforming, and is not what an e-fuel plant would
buy; solar PV (a lower capacity factor, so more part load, D-002).

Assumptions: no grid loss, storage or backup supply; a global median for a German site (the
geography warning of core's study); 8000 h/a of wind supply is optimistic for a single onshore
farm (D-002).

## D-012 LCI scope (2026-12-13)

Decision: a gate-to-gate inventory per kg of hydrogen (S18) from the design case, cut-off system
model, one product. Inputs: demineralised water (linked to demineralised-water-1 in the Atlas
build; a gap in core's own study, which has no factor for it) and electricity. Outputs: the vented
oxygen and hydrogen as emissions (the hydrogen as an elementary flow to air, 6.3 g per kg; the
packaged GWP100 method has no factor for it, so it is a reported gap of the footprint, not 0),
heat to air free, and the stack replacement as consumables (D-014). Excluded and stated: the ion-exchange
resin, the adsorbent and the deoxo catalyst, start-up purges, and the plant itself (no construction phase).

Result: 0.63 kg CO2-eq per kg of hydrogen on wind (lca/results.md, the electricity, the only
exchange with a factor in core's own study), 19.1 on the German and 12.1 on the EU-27 grid of 2025.
The stack materials add 0.016 kg in the Atlas build (D-014).

## D-013 Maturity claim (2026-12-13)

Decision: `maturity: concept`, `validation: unreviewed`.

Reason: the stack and the configuration are published status figures, the balance of plant
assumed efficiencies, no equipment is sized and nothing is reviewed.

## D-014 Stack replacement as consumables (2026-12-13)

Decision: the replacement of the stacks every 40 000 h (SRC-2) is booked as five consumables of
lca/lca.yaml, each `per_replacement` for all 28 000 cells with `every_years: 5` (40 000 h at
8000 h/a): the iridium of the anode, the platinum of the cathode and recombination layers, the
platinum coating of the titanium parts, the titanium of the transport layers and bipolar plates,
and the PFSA membranes. Per kg of hydrogen the stack life of 40 000 h makes 82.8 t of hydrogen
(2070.5 kg/h).

What is replaced: the whole stack. SRC-2 costs the replacement at 11 % of the total installed
capital (about 15 % of the direct capital, as H2A does) and says it "primarily" covers the stack,
with minor parts; no source read says that only the membrane electrode assemblies are renewed. The
inventory therefore counts the cell parts of SRC-8's stack that carry the metals and the polymer
(membrane, catalysts, titanium transport layer and bipolar plate) and leaves out the carbon-paper
cathode layer, the frames, the end plates and tie rods (not counted, small by mass of metals).

Per cell of 1000 cm2 (28 000 cells; 56.0 kg of iridium per stack life is 0.5 g/kW at 2 A/cm2 and
1.996 V):

| part | per cell | per stack life (28 000 cells) | per kg of hydrogen | basis |
|---|---|---|---|---|
| Ir, anode | 2.0 g | 56.0 kg | 0.676 mg | 2 mg/cm2, SRC-1 Table 1 and SRC-8 Table 1 (status); the oxide and its titania support are not counted (ASSUMED) |
| Pt, cathode and membrane layer | 1.025 g | 28.7 kg | 0.347 mg | 1 mg/cm2 cathode and 0.025 mg/cm2 recombination layer, SRC-1 Table 1 |
| Pt, coating of titanium parts | 0.665 g | 18.6 kg | 0.225 mg | 0.1 um film (SRC-8, transport layer) at 21.45 g/cm3 on an ASSUMED 3100 cm2 (transport layer plus both faces of the bipolar plate flow field) |
| Ti, transport layer and plates | 1.176 kg | 32.9 t | 0.398 g | bipolar plate 1.5 mm (SRC-8) on an ASSUMED 1500 cm2; transport layer an ASSUMED 0.5 mm, 35 % porosity, 1100 cm2 (SRC-1 section 4.1 gives 0.25-3 mm and 20-50 %); 4.51 g/cm3 |
| PFSA membrane | 42.7 g | 1196 kg | 14.4 mg | N117, 7 mil = 178 um (SRC-1 Section 5, SRC-8); ASSUMED 1200 cm2 and 2.0 g/cm3 dry |

The catalyst loadings are the 2022 status of SRC-1 and SRC-8; the next-generation values (0.4
mg Ir/cm2, 0.1 mg Pt/cm2, SRC-1 Table 1) would cut the metals by a factor 5 to 10 and are not used,
as the voltage of D-004 is the status voltage.

Backgrounds (lca/mappings.yaml, lci/mappings.yaml): iridium is a new shared entry on Nuss and
Eckelman (SRC-9, 8 860 kg CO2-eq/kg, a primary route only), platinum (12 500) and titanium (8.1) the
existing ones. The metals are counted as bought: no credit for the metal recovered at the end of the
stack life (cut-off, docs/system-model.md); their disposal goes to material recovery, burden-free. The
PFSA has no open figure and the library no PTFE or fluoropolymer entry, so it uses a new screening
proxy `pfsa-membrane` (ADR 0039 conventions, lci/mappings.yaml): the polymer's fluorine
(67.7 wt% for an equivalent weight of 1100, our own sum) as 0.71 kg of the library's anhydrous
hydrogen fluoride per kg. It is LOW by an unknown, probably large factor (the chloroform and
tetrafluoroethylene steps and the polymerisation are not counted), but 10 mg of hydrogen fluoride per kg
of hydrogen cannot move the result. The spent membrane goes to incineration at level c15 (about 22 wt%
carbon; the fluoride is not counted).

Result (Atlas build, open background, climate change): iridium 6.0 g, platinum 7.1 g, titanium 3.2 g
CO2-eq per kg of hydrogen, 16.4 g together with the membrane's few mg: 0.647 against 0.630 kg on wind
(+2.6 %), 19.17 on the German grid. Core's own study has no factor for these and lists them as gaps
(gaps.csv), as for the water; its 0.63 is the electricity alone.

Rejected: counting a credit for the recovered iridium and platinum (the library's rule for precious
metals); only the MEAs (no source); the ionomer of the catalyst layers (about 10 wt% of them, SRC-1
section 4.1, not quantified); a degradation of the loading with the 2030 targets.

Assumptions: the stack at the status loadings is bought new every 40 000 h, 20 a plant life
(four replacements; the first stack is the plant's, so the average here counts the stack life's
share continuously); all areas, thicknesses, porosity and densities marked ASSUMED; the metal values
of SRC-9 are 2008 production mixes with the secondary share inside the figure.

## Core limits

- **L-1** No simulation: the stacks are core's cell model, the separators, mixers and the deoxo
  bed core's propagate, and the water saturation, dissolved hydrogen and every duty
  scripts/balance.py (ideal gas for the gases, liquid water at a constant heat capacity).
- **L-2** Core's cell model gives the isothermal heat at 298 K (29.6 MW); the stack heat to the
  loop that the balance script gives (Q2, 23.8 MW) also counts the vapour leaving with the two
  gases (latent heat) and the sensible heat of the feed water from the tank's 344.5 K to 353 K, so
  the two differ by about 6 MW. `cheme.cell-flowsheet-duty` warns on Q2; the script's value is the
  one the energy balance needs. `cheme.cell-temperature` notes the 298 K heat of reaction.
- **L-3** Ideal-gas enthalpies for H2, O2 and vapour up to 3.1 MPa; hydrogen's non-ideality there
  is small against the other assumptions.
- **L-4** The TSA dryer is a component separator with its water fully removed: no adsorption cycle
  (core needs sourced isotherms); its regeneration energy is the script's estimate (D-008).
- **L-5** One steady load point: no part load, turndown, start-up or degradation over time (the
  voltage is the lifetime average, D-004).
- **L-6** The stack materials (D-014) are screening: the transport layer, plate and membrane areas
  and the transport layer's thickness are ASSUMED, the PFSA is a hydrogen-fluoride proxy, and the
  catalyst-layer ionomer, frames, end plates and carbon-paper layer are not counted.
