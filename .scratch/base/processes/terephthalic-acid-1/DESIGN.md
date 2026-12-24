# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Purified terephthalic acid (PTA) by air oxidation of p-xylene and hydropurification, issue
ChemE-as-Code/process-library#599, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): the library's overnight integration branch at e77d3c4d (core pin
v1.13.0) and the Tier 0 entry of this folder (`process.yaml`, `README.md`, a hand-written LCI
dataset from patent CN105001073A's feeds, the MIDDEN report's electricity, the IEA's
best-practice steam and AP-42's vent factors). This change keeps that entry's id, route, registry
slug, coverage rank (20) and its consumer's link, and replaces its dataset with one written from
a flowsheet (D-011 lists what changed). Templates: `tert-butanol-1` (an upgrade in place),
`phthalic-anhydride-1` (an oxidation raising steam, the export allocated nothing),
`vinyl-acetate-1` (structure and register). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | CN 105001073 A, CNPC and China Kunlun Contracting and Engineering Corp. (2015): PTA production method with low energy consumption, low material consumption and low refuse discharge, https://patents.google.com/patent/CN105001073A/en | background on conventional 1.2 Mt/a plants: p-xylene 655 to 657 kg/t (midpoint 656), acetic acid 38 to 40 kg/t (39), demineralised water 2.2 to 3.0 t/t (midpoint 2.6), steam 0.7 to 1.0 t/t at an unstated pressure; with the oxidation residue 0.5 to 1.0 kg/t acetic acid, 0.01 kg/t cobalt and 0.02 kg/t manganese, with the converted residue about 2 to 3 kg/t p-xylene, 0.03 kg/t cobalt and 0.03 kg/t manganese; 2 to 3 t/t of refined wastewater with 300 to 600 ppm acetic acid (0.6 to 1.8 kg/t, derived). Worked example: 650 kg p-xylene and 35 kg acetic acid per t for the invention against 655 and 38 (and 0.04 kg cobalt) for a conventional plant on the same site | read in Google's machine translation by the Tier 0 entry (2026-11-05) and re-read 2026-12-03; patent, facts only | D-003 to D-005, D-010, benchmarks |
| SRC-2 | US EPA (1983, reformatted 1995) AP-42, 5th ed., section 6.11 Terephthalic Acid, https://www.epa.gov/sites/default/files/2020-10/documents/c06s11.pdf | the Mid-Century process: p-xylene, acetic acid, Mn or Co acetate and sodium bromide with recovered acid fed to the reactor, air compressed to about 2000 kPa, about 200 degC held by the boiling pressure; off-gas to a high-pressure water absorber; flash crystallisers, solid/liquid separators, dryers with inert gas; mother liquor to a residue still, the overhead to an azeotrope still with n-propyl acetate; methyl acetate formed in significant amounts and burnt as fuel; purification by hydrogenation over palladium at about 232 degC and recrystallisation from water; Table 6.11-1 uncontrolled vent factors (reactor vent 15 g VOC and 17 g CO per kg; crystallisation, separation and drying 1.9; distillation 1.1; product transfer 1.8 g VOC, 2 g CO and 0.7 g particulate per kg), thermal oxidation more than 99 % of VOC and CO | read (the PDF's text, 2026-12-03); US government work | D-001, D-004, D-005, D-007, D-010 |
| SRC-3 | US 5 961 942 A (1999): Effluent gas treatment, https://patents.google.com/patent/US5961942A/en | the typical effluent gas of an aromatic-acid oxidation plant, at about 40 degC and 10 to 16 bara (taken here as the gas after the high-pressure absorber; the patent does not say so): 94.5 % N2, 3.0 % O2, 0.45 % CO, 1.35 % CO2, 0.5 % water, 0.2 % organics (acetic acid, methyl acetate, methanol, benzene, toluene, p-xylene, methyl bromide), about 50 ppm methyl bromide; at 5 to 25 (typically 10 to 16) bara and about 40 degC; preheated to 250 to 400 (about 300) degC; combusted over Pt and/or Pd (space velocity 5000 to 20000 1/h preferred) with methyl acetate as preferred combustion assistant to about 400 degC or more (typically 480 degC); methyl bromide substantially completely to HBr and Br2; the expander after the combustor, its outlet about 1.2 bara and 140 to 200 degC; desuperheating and scrubbing after it (HBr in HBr solution, Br2 in alkaline or reducing solutions) to below 4 ppm v/v bromine | read (Google Patents, via a fetch summary, 2026-12-03); patent, facts only | D-004, D-007 |
| SRC-4 | US 3 584 039 A, Standard Oil (1971): Purification of crude terephthalic acid, https://patents.google.com/patent/US3584039A/en | hydrogenation of the crude acid in water (at least about 10 wt%) over a Group VIII noble metal on carbon, 0.3 to 1.0 wt% Pd preferred; 200 degC to water's critical temperature, 240 to 280 degC preferred; pressure above the solution's vapour pressure, H2 partial pressure 10 to 150 psi; 1 to 5 mol hydrogen excess over the need of 4-carboxybenzaldehyde and the colour bodies; percolation feeds of 1900 to 6600 ppm 4-carboxybenzaldehyde to 10 to 16 ppm in the product, space velocity 34.5 to 81 lb of solution per hour and ft3 of bed; severe hydrogenation gives p-toluic acid; crystallisation by flashing, the crystals separated at 50 to 150, advantageously 80 to 150 degC; fibre grade at most 25 ppm 4-carboxybenzaldehyde | read (Google Patents, via a fetch summary of the first 100 000 characters, 2026-12-03; some numbers garbled in the OCR); patent, facts only | D-006 |
| SRC-5 | US 5 723 656 A, Amoco (1998): Process for preparing aromatic carboxylic acids with efficient energy recovery, https://patents.google.com/patent/US5723656A/en | oxidation at 120 to 240 (FIG. 1: 170 to 210) degC and 0 to 35 (typically 10 to 20) kg/cm2 gauge; cobalt 0.2 to 10 mga per gmol p-xylene, manganese 0.2 to 10 per mga cobalt, bromine 0.2 to 1.5 per mga of cobalt and manganese; residence 30 to 120 min preferred; 0.5 to 8 vol% O2 in the exhaust; a high-pressure water-removal column on the reactor overhead (at least 30 theoretical plates, overhead below 0.5 wt% acetic acid); catalytic oxidation of the off-gas, an aqueous scrubber for bromine and HBr, a preheater to 200 to 235 degC and an expander driving the air compressor and a generator, at least about 0.3 kWh per lb of acid recovered; hydrogenation at 275 to 300 degC preferred (FIG. 1: 260 to 290), 900 to 1200 psig, H2 partial pressure 30 to 200 psig, Pd on carbon | read (Google Patents, via a fetch summary, 2026-12-03; no examples read); patent, facts only | D-001, D-004, D-006, D-007 |
| SRC-6 | Tran, A. and West, K.J. (2021) Decarbonisation options for the Dutch bottle-grade PET industry, PBL and TNO (MIDDEN) 4617 | section 2.3: bubble column at 175 to 225 degC and 15 to 30 bar, PX to PTA 98.3 % (98.9 % with post-oxidation), the Indorama Rotterdam plant Eastman-based with post-oxidation; Table 3: 0.346 GJ electricity and 0.981 GJ steam per t PTA; Table 4: acetic acid burning 23.1 kt CO2 in 2016; a waste-gas expander among the site's utilities | read (the PDF's text, 2026-12-03) | D-001, D-008 cross-checks, benchmarks |
| SRC-7 | LBNL-2001585 (Karali et al. 2024) and the IEA information paper (Saygin et al. 2009) | PTA acetic acid 0.04 to 0.09 t/t and energy 5.3 to 9.7 GJ/t (LBNL); best practice 0.3 + 2.6 GJ/t, Western European average 1.7 + 1.7 + 1.6 GJ/t (IEA) | read by the Tier 0 entry, not re-read; benchmarks only | benchmarks |
| SRC-8 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304, section 2.1.2.3.8 | terephthalic acid made by oxidation of p-xylene; no figures | read by the Tier 0 entry, not re-read | D-001 |
| SRC-9 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); condensed formation enthalpies (CRC, ATcT, via `chemicals.reaction`); liquid heat capacities at 420 K (HEOS_FIT, VDI_TABULAR, ZABRANSKY_SPLINE) and solid ones (LASTOVKA_S, CRCSTD); heats of vaporization and vapour pressures of water, acetic acid, methyl acetate, p-xylene and n-propyl acetate | open-source packages queried 2026-12-03; single values, facts only, with their source (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py |
| SRC-10 | processes/acetic-acid-1, hydrogen-1, hydrogen-bromide-1, chlor-alkali-1, btx-1, pet-1, phthalic-anhydride-1 (this library) | the producers linked (glacial acetic acid, hydrogen 99.9 mol% at 2850 kPa(a), hydrobromic acid 48 wt%, caustic soda 50 wt%); btx-1 exports mixed xylenes only; pet-1 consumes PTA; phthalic-anhydride-1's steam export allocated nothing | library, internal | D-003, D-010 |
| SRC-11 | Ullmann's Encyclopedia, Terephthalic acid; the two open MDPI papers on PTA of 2026 (Sustainability 18:10769, Clean Technologies 8:78) | - | not read (licensed; the MDPI pages answered HTTP 403 to the Tier 0 entry) | - |

## D-001 Route and boundary (2026-12-03)

Decided: purified terephthalic acid by the Amoco (Mid-Century) process: liquid-phase air
oxidation of p-xylene in acetic acid with cobalt, manganese and bromide, crystallisation and
drying of the crude acid, then hydrogenation of the crude acid dissolved in hot water over
palladium on carbon and recrystallisation (SRC-2, SRC-4, SRC-5). The plant includes the solvent
recovery (residue still, azeotropic dehydration column), the off-gas treatment (high-pressure
absorber, catalytic oxidiser, expander, caustic scrubber) and the heat recovery from the
reactor (LP steam) and from the purification's flash crystallisers. The boundary is the plant
gate: p-xylene, acetic acid, hydrobromic acid, hydrogen, caustic and water bought in;
utilities from the site; the LP steam the plant does not use leaves to the site's header.

Rejected:
- **The DMT route** (esterification of the crude acid with methanol and distillation of dimethyl
  terephthalate, SRC-2): LBNL (SRC-7, via the Tier 0 entry) puts over 98 % of PET on PTA, the
  coverage entry and the consumer pet-1 name PTA, and a DMT plant makes a different product.
- **Medium-purity acid by post-oxidation without hydrogenation** (the Eastman-based plant of
  SRC-6): its product is not the hydropurified grade the coverage entry names; the MIDDEN report
  gives energy figures but no hydrogenation step and no open process figures to model it. A
  second entry could cover it as a variant.
- **Oxygen instead of air with purification by sublimation** (Olin-Mathieson, SRC-2): an old,
  minor process.
- **Water removal by a high-pressure column on the reactor overhead** (SRC-5): it recovers the
  overhead's energy and is the newer arrangement, but no open source read here gives its
  stage count, reflux and duty beyond the minimum of 30 theoretical plates; the azeotropic
  still of SRC-2 is modelled (D-005). Recorded as the main open improvement of the energy
  balance (D-008).
- **The off-gas order of SRC-5** (catalytic oxidiser, scrubber, preheater, expander): SRC-3's
  order (oxidiser straight into the expander, scrubbing after it) recovers more power because
  the expander sees the oxidiser's hot gas; both are patents of the same field (D-007).
- **p-Xylene made inside the boundary** from btx-1's mixed xylenes (para-xylene recovery and
  isomerisation): a separate aromatics entry, p-xylene-1; here p-xylene is bought in, linked
  to that entry in the LCI (D-010).
- **Bio-based or recycled terephthalic acid** (bio-p-xylene, depolymerisation): other routes,
  other entries (bhet-pet-glycolysis-1 covers glycolysis of PET).

## D-002 Capacity, product and operating hours (2026-12-03)

1000 kt/a of PTA in 8000 h, 125 t/h, ASSUMED: one world-scale line (SRC-1's conventional
plants make 1.2 Mt/a). The product is 99.99 wt% terephthalic acid with about 5 ppm
4-carboxybenzaldehyde and 70 ppm p-toluic acid, below the 25 ppm 4-carboxybenzaldehyde of
fibre grade (SRC-4); no commercial specification for p-toluic acid was read. Product to silos
at 353 K.

## D-003 Feeds (2026-12-03)

- p-Xylene taken as pure (commercial grades are about 99.7 wt%; the other C8 aromatics not
  modelled). 2200 kPa(a) at the reactor.
- Acetic acid make-up: glacial, acetic-acid-1's product.
- The bromide promoter as hydrobromic acid 48 wt% (hydrogen-bromide-1's product). SRC-2 names
  sodium bromide, SRC-5 bromine in general; HBr keeps the balance free of sodium in the
  reactor. The cobalt and manganese acetates are not flowsheet components: their make-up is
  bought per year (lca/lca.yaml consumables, D-010) and their recycle with the mother liquor is
  not modelled (L-3).
- Air with argon counted as nitrogen (21/79 mol%).
- Demineralised water to the absorber (0.15 kg/kg p-xylene, ASSUMED) and to the purification
  (2.6 t/t PTA, the midpoint of SRC-1's 2.2 to 3.0 t/t for conventional plants).
- Hydrogen of hydrogen-1 (99.9 mol%) as pure, boosted to 8500 kPa(a) (booster not modelled).
- Caustic soda 50 wt% of chlor-alkali-1 for the scrubber, about 1.2 times the HBr formed.

## D-004 Oxidation: reaction model (2026-12-03)

R101 is one conversion step at 473 K and 2000 kPa(a) (SRC-2; SRC-5: 170 to 210 degC in its
plant; SRC-6: 175 to 225 degC, 15 to 30 bar), with ten reactions (process/reactions.yaml). Each
conversion is the fraction of its key's inlet flow, all at once (core). The values are ASSUMED
and chosen so that the plant reproduces the sourced figures:

| reaction | key, conversion | what it sets | sourced check |
|---|---|---|---|
| OX1 to TA | PX 0.9730 | with OX2 to OX4, 99.85 % of the p-xylene converted in a pass | 655.2 kg p-xylene per t PTA, inside SRC-1's 655 to 657 kg/t for conventional plants (midpoint 656) |
| OX2 to 4-CBA | PX 0.0040 | 3258 ppm 4-CBA in the crude acid | inside SRC-4's 1900 to 6600 ppm |
| OX3 to p-toluic acid | PX 0.0045 | 602 ppm p-toluic acid in the crude acid; the rest in the mother liquor | - |
| OX4 p-xylene burnt | PX 0.0170 | 11.1 kg p-xylene per t burnt to CO2 | Tier 0's carbon balance: 39 kg CO2/t from p-xylene (here 37.0) |
| OX5 recycled p-toluic acid | PT 0.70 | the mother liquor's p-toluic acid oxidised on | - |
| OX6 recycled 4-CBA | CBA 0.50 | the mother liquor's 4-CBA oxidised on | - |
| AC1, AC2 acetic acid to CO2, CO | HAC 0.0065, 0.0063 | 34.4 kg acetic acid burnt in the reactor per t; 13.5 kg CO and 60.8 kg CO2 | make-up 39.0 kg/t, the midpoint of SRC-1's 38 to 40 kg/t for conventional plants; CO:CO2 after the absorber 0.35 against SRC-3's 0.33; CO against SRC-2's 17 g/kg uncontrolled |
| AC3 methyl acetate | HAC 0.0021 | 3.0 kg methyl acetate per t | SRC-2: formed in significant amounts (no figure) |
| AC4 methyl bromide | HBR 0.13 | 45 ppm methyl bromide after the absorber | SRC-3: about 50 ppm in the oxidation effluent gas |

The 4-carboxybenzaldehyde's formation enthalpy is not in the packages: -517.9 kJ/mol for the
solid is ESTIMATED as terephthalic acid's plus the difference between benzaldehyde and benzoic
acid (CRC values, SRC-9). It enters OX2, OX6 and HY1 only; an error of 50 kJ/mol moves R101's
heat by 0.1 %. AC4's stoichiometry is a lumped oxidative decarboxylation, ASSUMED. The solvent
ratio (3.5 kg acetic acid per kg p-xylene in the liquid feed) and the HBr (800 ppm(wt)) are
ASSUMED design specifications: SRC-5 gives the catalyst as atom ratios, not concentrations.
The air is set for 3.0 mol% O2 after the absorber (SRC-3's typical effluent gas, which this
design takes as the gas after the absorber; inside SRC-5's 0.5 to 8 %). The first version of
this entry tuned AC1 and AC2 to 40.3 kg/t of acetic acid against a misquoted range; after
re-reading SRC-1 they were lowered so that the make-up lands on its 38 to 40 kg/t (review of
the branch, 2026-12-03).

## D-005 Crude acid recovery and solvent recovery (2026-12-03)

- **Overhead (V101).** The reactor's vapour is condensed in LP steam generators and trim
  condensers; the off-gas leaves at 313 K and 1950 kPa(a) with 1.2 % of the acetic acid and 3 %
  of the water of S7. 53 % of the water and 8.4 % of the acetic acid are drawn from the
  condensate to C-301 (ASSUMED), which holds the reactor liquid at 8.4 wt% water; the rest
  refluxes. A design specification on the reactor water would set the draw share, but core
  cannot vary a recovery share yet (L-6).
- **Crystallisers and filter (CR201).** Flash crystallisers to 383 K (ASSUMED) and a rotary
  filter (SRC-2, SRC-6). The cake takes 99.85 % of the terephthalic acid, 80 % of the 4-CBA (it
  co-crystallises), 12 % of the p-toluic acid and 12 % of the liquor (ASSUMED).
- **Dryer (D201).** Drives off all the liquor; the vapour goes to C-301 as vapour (SRC-2 sends
  its condensate there).
- **Mother liquor (X201).** 95 % back to the reactor with the catalyst and the intermediates,
  5 % to the residue still (ASSUMED; no open figure read).
- **Residue still (E202).** Recovers the purge's water, methyl acetate and 97 % of its acetic
  acid (ASSUMED); the residue (3.1 kg/t) goes to incineration and catalyst recovery. Its 2.7 kg
  of acetic acid is above SRC-1's 0.5 to 1.0 kg/t with the oxidation residue (a conventional
  plant's thin-film evaporator recovers more), and its 0.34 kg of aromatic acids is below
  SRC-1's 2 to 3 kg/t of p-xylene lost with the converted residue: the model puts more of the
  p-xylene loss into the burn (OX4) and the purification mother liquor. The total consumptions,
  which the conversions are tuned to, agree with SRC-1 either way.
- **High-pressure absorber (A101).** Water (0.15 kg/kg p-xylene, ASSUMED) takes back 97 % of the
  off-gas's acetic acid (ASSUMED), 20 % of its methyl acetate and 80 % of its p-xylene; the gas
  leaves with 0.5 mol% water (SRC-3).
- **Dehydration column (C301).** Azeotropic distillation with n-propyl acetate (SRC-2). 93 % of
  its feed's water leaves overhead with 0.3 wt% acetic acid (SRC-5's water-removal overhead:
  below 0.5 wt%), all methyl acetate with it (SRC-2 strips it in a further still, not
  modelled); the bottoms return 95.5 wt% acetic acid to the reactor. The entrainer is not a
  flowsheet component (its make-up is a cut-off, D-010).

## D-006 Purification (2026-12-03)

- **Slurry.** The crude acid in 2.6 t of water per t PTA (the midpoint of SRC-1's 2.2 to 3.0 t/t
  of demineralised water for a whole conventional plant), 27.8 wt% (SRC-4: at least
  10 %). The water is first heated to 401 K by the mother liquor (E-402).
- **Preheat and reactor.** Five flash crystallisers from 558 to 423 K in equal steps preheat
  the slurry stage by stage, each up to 10 K below its own temperature (ASSUMED), to 521 K
  (E-401); a hot-oil heater takes it to 558 K (core's duty of R401, Q12). The reactor is a
  trickle bed of 0.5 wt% Pd on carbon (SRC-4's preferred 0.3 to 1.0 wt%) at 558 K (SRC-5:
  260 to 290 degC in its plant; SRC-4: 240 to 280 preferred) and 8000 kPa(a) (SRC-5: 900 to
  1200 psig). 99.5 % of the 4-CBA is hydrogenated to p-toluic acid (SRC-4: 99.5 to 99.8 % in
  its percolation runs), hydrogen at about 3 times the need (SRC-4: 1 to 5 mol excess). The
  colour bodies and the over-hydrogenation of terephthalic acid are not modelled.
- **Crystallisation and filtration (CR401).** Separation at 423 K (SRC-4: 80 to 150 degC
  advantageous): the cake takes 99.7 % of the terephthalic acid, 30 % of the 4-CBA, 2 % of the
  p-toluic acid and 6 % of the water (ASSUMED). The excess hydrogen is vented from the first
  crystalliser (V401) with a little steam.
- **Dryer (D401)** on LP steam; the water vapour to atmosphere.
- **Mother liquor** (2.45 t/t with 3.0 kg terephthalic and 3.5 kg p-toluic acid per t) to
  wastewater treatment after E-402. Modern plants recover part of it or its solids (not
  modelled).

## D-007 Off-gas treatment and energy recovery (2026-12-03)

After SRC-3, whose typical effluent gas (about 40 degC, 10 to 16 bara) is taken as the gas
after the absorber: the absorber's gas (11 339 kmol/h at 1900 kPa(a) and 313 K) is preheated by
the reactor's LP steam to 413 K (Q8) and by hot oil (Q9) to 601.7 K, the temperature at which the
adiabatic Pt/Pd oxidiser (R102) leaves at 673 K (SRC-3: about 400 degC or more; its combustion
assistant, methyl acetate, is the plant's own here). R102 oxidises 99 % of the CO, methyl
acetate, methyl bromide, acetic acid and p-xylene (ASSUMED; SRC-2: thermal oxidation more than
99 %). The expander X-101 takes the gas from 1800 to 120 kPa(a) (SRC-3: about 1.2 bara) at an
isentropic efficiency of 0.85 (ASSUMED): 28.6 MW on the air compressor's shaft, leaving at
372 K (SRC-3: 140 to 200 degC from a hotter inlet). A caustic scrubber (R103 with V102)
neutralises 99 % of the HBr; Br2 is not modelled (L-5; an emission exclusion with its upper
bound). Core passes no stream through a turbine step, so the expander's outlet flow and
composition are the script's copy of its inlet (L-4).

## D-008 Heat and power: every energy flow (2026-12-03)

The reactor's heat leaves by boiling the solvent; the overhead condensers raise LP steam at
500 kPa(a) (425 K). Core's conversion-step duty of R101 on the condensed basis (the aromatic
acids as solids at their solid heat capacity, L-3) is 278.2 MW, 8.01 GJ/t. The plant's own LP
users take 90.1 MW (Q4, Q6, Q7, Q8, Q14) through energy streams from R101, so core writes the
rest, 188.2 MW, on Q1, the LP steam exported (as phthalic-anhydride-1 nets its salt-bath steam).
The air compressor (three intercooled stages at 0.82, ASSUMED) and the expander share a shaft;
the motor gives the difference (P1). Hot oil from a natural-gas-fired heater (603/573 K) takes
the off-gas above 413 K and the purification's final heat. Scripts/balance.py gives everything
but Q1 and Q12, on materials.yaml's constant heat capacities and thermo's heats of
vaporization; the n-propyl acetate/water heteroazeotrope boils at 354.2 K with 48.9 mol% water
(14.4 wt%, two immiscible liquids on thermo's vapour pressures), and C-301 boils up 1.3 times
the vapour that carries its water overhead (ASSUMED).

| stream | kW | MJ/t PTA | what |
|---|---|---|---|
| Q1 | 188174.0 | 5419 | LP steam exported (core, R101 net) |
| Q2 | 16045.3 | 462 | trim condensers (cooling water) |
| Q3 | 23271.9 | 670 | crude acid crystallisers' flash (cooling water) |
| Q4 | 66276.7 | 1909 | C-301 reboiler (own LP steam) |
| Q5 | 76934.3 | 2216 | C-301 condenser (cooling water) |
| Q6 | 1858.7 | 54 | residue still (own LP steam) |
| Q7 | 4897.2 | 141 | crude acid dryer (own LP steam) |
| Q8 | 9269.5 | 267 | off-gas preheat to 413 K (own LP steam) |
| Q9 | 17815.5 | 513 | off-gas preheat to 601.7 K (hot oil) |
| W1 | 28569.7 | 823 | expander to the air compressor |
| P1 | 12995.4 | 374 | air compressor motor (41 565 kW compressor less W1) |
| P2 | 1352.2 | 39 | pumps and drives, oxidation (1000 kW allowance, ASSUMED) |
| P3 | 2618.4 | 75 | pumps and drives, purification (1000 kW allowance, ASSUMED) |
| Q11 | 52707.9 | 1518 | purification flash vapour to the slurry preheaters |
| Q12 | 16150.7 | 465 | hydrogenation final heater (hot oil; core, R401) |
| Q13 | 6261.3 | 180 | purification flash to cooling water |
| Q14 | 7769.9 | 224 | PTA dryer (own LP steam) |
| Q15 | 40088.7 | 1155 | mother liquor to demineralised water (E-402) |

Per t of PTA the plant buys 0.489 GJ (136 kWh) of electricity and 0.978 GJ of hot-oil heat,
rejects 3.53 GJ to cooling water and exports 5.42 GJ of LP steam. Cross-checks:
- SRC-6's Eastman-based plant uses 0.346 GJ electricity and 0.981 GJ steam per t; its site has
  a waste-gas expander. Our electricity is higher (the air compressor's motor takes 0.374 GJ),
  our steam need is covered by the reactor.
- SRC-1's conventional plants buy 0.7 to 1.0 t steam per t. Here the reactor's steam covers
  the plant's LP users (2.6 GJ/t); the purification's heat is hot oil.
- SRC-5's at least 0.3 kWh per lb of acid recovered (about 660 kWh/t) is not met by the
  expander alone (229 kWh/t); the patent's figure likely counts its high-pressure column's
  energy too (not read).
- A condensing turbine on the exported LP steam (5.42 GJ/t at, say, 15 % to shaft power,
  ASSUMED) would give about 230 kWh/t, more than the motor's 104 kWh/t: the usual drive of the
  air compressor in such plants. Not modelled; the export is allocated nothing (D-010), so the
  PTA's footprint is conservative.
- The heat from the crude acid crystallisers' flash (Q3, 0.67 GJ/t at 383 to 473 K) goes to
  cooling water here; recovering it is open.

## D-009 Hazards and operability (2026-12-03)

- **Flammable off-gas and oxygen.** The reactor's vapour space holds acetic acid and p-xylene
  with air; the off-gas O2 is held at 3 % after the absorber (SRC-3), below the limiting
  oxygen concentration of acetic acid and p-xylene vapours (about 8 to 10 %, not read here,
  to be sourced). Oxygen analysers on the off-gas with an air trip are the first safeguard.
- **Thermal.** The reaction heat is large (1363 kJ/mol p-xylene, 278 MW); it is taken by boiling
  the solvent at the reactor's pressure, a tempered system; the air feed limits the rate, so
  little oxidant accumulates. Core's screening cannot run on R101 (several inlets, core#398);
  R102's adiabatic rise is 51 K (core).
- **Corrosion.** Hot acetic acid with bromide needs titanium in the oxidation section; HBr and
  Br2 after the oxidiser are kept above their dew point through the expander (SRC-3).
- **Toxic.** Methyl bromide (an ozone-depleting substance) and CO in the off-gas are destroyed
  in R102; HBr and Br2 are scrubbed.
- **High pressure and temperature water.** The purification runs at 558 K and 8000 kPa(a);
  hydrogen at 8500 kPa(a).
- **Dust.** PTA powder in dryers, conveying and silos (AP-42's vent D: 0.7 g/kg particulate
  before control).

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet; the Tier 0 dataset
`lca/datasets/pta-px-air-oxidation.yaml` is removed, as tert-butanol-1 and benzyl-alcohol-1 did
on their upgrades.
- **Linked** (lca/mappings.yaml): p-xylene to p-xylene-1 (99.76 wt%, by mass; added
  2026-12-12 with that producer, issue #1102), acetic acid to acetic-acid-1, hydrobromic acid 48 wt% to
  hydrogen-bromide-1 (kg for kg of acid), hydrogen to hydrogen-1, caustic soda 50 wt% to
  chlor-alkali-1 (kg of solution); both demineralised waters to the shared deionised water;
  hot oil as heat from natural gas; electricity, cooling water and both wastewaters through the
  shared vocabulary.
- **Gaps:** the residue's incineration; the cobalt and manganese acetates (0.169 and 0.223 kg/t, from SRC-1's metal
  losses); the Pd/C (about 50 t of 0.5 wt% Pd every 2 years, ASSUMED) and the Pt/Pd monolith
  (ASSUMED) catalysts, never cut for their metals; the template components declared not a flow.
- **Allocation:** PTA 1, LP steam export 0 (shares; deviation recorded in lca.yaml), a
  deliberate conservative choice as phthalic-anhydride-1 and maleic-anhydride-1 make for steam
  raised from reaction heat. The steam is a co-product output, never booked as bought in (ADR
  0042); the general treatment of exported steam is the maintainer's pending decision (ADR 0042,
  Consequences). Exergy allocation is computable (formation data and standard element exergies,
  as aniline-1 and acrylic-acid-1 do): with PTA at about 20 MJ/kg and the 5.42 GJ/t of LP steam
  at about 1.6 MJ per kg PTA, it would move about 7 % of the burden to the steam.
- **Emissions to air:** 87.6 g fossil CO2, 0.13 g CO, 3.8 mg methyl bromide, 23 mg methyl
  acetate, 8 mg acetic acid, 1 mg p-xylene and 0.18 g hydrogen per kg PTA. Methyl bromide has
  a GWP in IPCC AR6 that core's packaged factors lack: a gap of about 0.01 g CO2-eq, not a
  total.
- **Cut off with amounts:** the n-propyl acetate make-up (0.1 kg/t, ASSUMED). **Excluded with
  their order of magnitude:** Br2 after the scrubber (up to 0.06 kg/t), the vents AP-42 counts
  apart (crystallisers, dryer, distillation, silos), NOx of the oxidiser, fugitives.

Consumer: `pet-1` (Tier 0) already linked the Tier 0 dataset; its `feed:terephthalic-acid` now
links `lca/dataset.yaml`, `product:PTA`, kg for kg. pet-1 has no plant.yaml, so `cheme assess
lca --check` does not apply there; its hand-written dataset is unchanged and the Atlas build
resolves the new link.

## D-011 Tier 0 to Tier 2 (2026-12-03)

Per t of PTA:

| exchange | Tier 0 (hand-written) | Tier 2 (flowsheet) |
|---|---|---|
| p-xylene | 656 kg (SRC-1 midpoint) | 655.2 kg |
| acetic acid | 39 kg | 39.0 kg |
| promoter | not counted | 0.91 kg hydrobromic acid 48 wt% |
| cobalt, manganese | 0.04, 0.03 kg as metals | 0.169, 0.223 kg as acetate tetrahydrates (0.04, 0.05 kg as metals; consumables) |
| hydrogen | not counted | 0.265 kg |
| demineralised water | 2.6 t | 2.70 t (2.60 purification, 0.10 absorber) |
| electricity | 96 kWh (SRC-6) | 136 kWh |
| steam / heat | 722 kWh steam (IEA best practice) | 272 kWh hot oil; no steam bought, 1505 kWh LP steam exported |
| CO2 to air | 95 kg (carbon balance) | 87.6 kg |
| CO, VOC | AP-42 less 99 % | from the flowsheet (0.13 kg CO) |
| wastewater | 2.85 t | 2.79 t (0.34 oxidation, 2.45 purification) |
| residue | 4.8 kg p-xylene as p-toluic acid | 3.1 kg (2.7 acetic acid) |

The Tier 0 entry's p-xylene and acetic acid came from SRC-1; the flowsheet is tuned to the same
figures, so they agree by construction. The energy differs most: Tier 0 bought the IEA's
best-practice steam, the flowsheet covers its LP users with the reactor's own steam and buys
hot oil for the purification's top heat.

## Method and dependency table

| result | method | depends on |
|---|---|---|
| feeds, recycles, every stream | core propagate: 4 specs, 2 tears, 4 conversion steps, 10 separators | D-002 to D-007 |
| R101 heat, LP export (Q1) | core conversion-step duty, net of energy streams | reactions' heats, materials' cp, Q4, Q6 to Q8, Q14 |
| R401 hot oil (Q12) | core conversion-step duty | S45 temperature (script), HY1 heat |
| compressor, expander, preheat, dehydration, flash cascade, dryers | scripts/balance.py | propagated flows, thermo 0.6.1 |

## Core features used (core 1.13.0)

- Design specifications on a feed flow with linked feeds (`with:`), a ratio and two fractions
  (ADR 0070), solved with two tears (ADR 0060).
- Conversion steps with several reactions and recycled intermediates; conversion-step duties
  written on energy streams, net of a step's other energy streams (ADR 0059).
- Component separators (`recovery:`) and a splitter.
- `process/simulation.yaml` marks the oxidiser and the scrubber adiabatic.
- `cheme process build`, `cheme assess lca --write`.

## Core limits hit (each a candidate core issue)

- **L-1: no continuous column model.** C-301 and E202 are component splits; their duties come
  from the script. Existing core#400 (commented).
- **L-2: no property package** for acetic acid, water, the aromatic acids and the metal bromides,
  or for hot aqueous terephthalic acid: constant heat capacities in the script and in core's
  duty.
- **L-3: no solid phase and no heats of solution or crystallisation in a conversion step's
  duty.** The aromatic acids carry their solid heat capacity in `liquid_heat_capacity`; the
  dissolution of terephthalic acid in the purification (endothermic, given back in the
  crystallisers) is not in R401's duty or the flash cascade. The catalyst metals are not
  components.
- **L-4: a turbine step (`DrivingByTurbine`) passes no stream.** The expander's outlet S27 is
  the script's copy of S26, as nitric-acid-1 does. New core issue core#407.
- **L-5: Br2 and the scrubber's liquor circulation are not modelled** (a model simplification,
  not a core limit).
- **L-6: a design specification cannot vary a recovery share.** V101's draw share sets the
  reactor's water content by hand. Existing core#401 (commented).
- **L-7: no thermal screening of R101** (several inlet streams). Existing core#398 (commented).

## Open inputs

- An open plant figure for the solvent ratio, the bromide concentration, the mother-liquor purge
  and the methyl acetate formed.
- The high-pressure water-removal column of SRC-5 instead of the azeotropic still.
- The limiting oxygen concentration of the reactor's vapour (D-009).
- The Pd/C and oxidiser catalyst inventories and lives.
- A p-xylene producer in the library: closed 2026-12-12 by p-xylene-1 (linked in the LCI, D-010).
