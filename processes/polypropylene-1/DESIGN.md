# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Polypropylene homopolymer by bulk polymerisation of propylene in loop reactors, issue
ChemE-as-Code/process-library#616, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0, and the Tier 1
entry of this folder (`process.yaml`, `README.md`, a hand-written LCI dataset of the gate-to-gate
data of three US plants, about two-thirds bulk loop and one-third gas phase, ACC/Franklin 2021;
PR #385 and its review fixes). This change keeps the entry's id, coverage rank (16), family and
registry slug, narrows the route to the bulk loop homopolymer process (D-001) and replaces the
Tier 1 dataset by the flowsheet's (D-011). The git history keeps the Tier 1 dataset; its sources
are SRC-8 to SRC-10 here. Templates: `polystyrene-1` (an addition polymer per repeat unit, a
balance script), `propylene-oxide-1` (an upgrade in place, design specifications, the propylene
link), `pet-1` (open PR #610: chain ends as a pseudo-component, core#410) and `polyamide-66-1`.
Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC (2007) Reference Document on Best Available Techniques in the Production of Polymers (POL BREF), August 2007, https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf | 3.1.2: isotactic PP is the PP of industrial interest, crystallinity 40 to 60 %. 3.2.5: PP made in gas-phase and suspension processes; modern suspension processes use liquid monomer ("bulk"). 3.2.5.1: catalyst generations; 4th generation the industry standard, 30 to 50 t of polymer per kg of catalyst, 2 to 5 % atactic, phthalate/silane donors on a spherical support, no removal of catalyst or atactic polymer; 5th generation with diether and succinate donors, higher yields; metallocenes below 5 % of PP. 3.2.5.2: the traditional hexane slurry process (60 to 80 C, below 2 MPa) with alcohol/water wash only for speciality grades, about 1 t steam/t PP. 3.2.5.2.1 (Spheripol): homopolymers and impact copolymers; catalyst left in the product below 100 g/t; about 70 C and about 4 MPa in liquid propylene in one or more loop reactors, an axial agitator per loop, water-cooled walls, typically about 40 wt% polymer; catalyst, cocatalyst and a Lewis-base stereoregulator fed continuously, optional prepolymerisation; one to two hours per reactor, two loops in series possible; the suspension through a heated zone to a cyclone, unreacted propylene evaporated, condensed with cooling water and recycled; a compressor for the second cyclone; catalyst deactivated with steam, volatiles removed with hot nitrogen, then extrusion. 3.2.5.2.3 (Borstar), 3.2.5.3 (gas phase: fluidised bed below 88 C and 4 MPa; vertical stirred bed 70 to 80 C and 3 to 4 MPa with about 6 t of propylene evaporated per t of polymer; horizontal stirred bed). Table 3.8: suspension 60 to 80 C, 2 to 5 MPa, 2 h residence (Spheripol); gas phase 70 to 90 C, 2 to 4 MPa; maximum capacity 300 kt/a each. 3.3.3, Table 3.11 (HDPE, 1999, 24 plants): monomer 1008 to 1066 kg/t (average 1027), direct energy 570 to 940 kWh/t, VOC 650 to 5750 g/t, dust 56 to 175 g/t. 3.3.5: no PP data reported; PP comparable with PE processes, suspension PP with the HDPE slurry process for energy | read (PDF text, 2026-12-03); EU publication, facts only | D-001, D-002, D-005, D-007, D-008, benchmarks |
| SRC-2 | RINA Consulting for Ceyhan Polipropilen Uretim A.S. (2022) Ceyhan Propane Dehydrogenation - Polypropylene Production Project, Life Cycle Assessment Report (ESIA Annex S), Doc. No. P0031918-1-H2 Rev. 1, https://www3.dfc.gov/environment/eia/ceyhan_turkey/Annexes/ANNEX-S%20Life%20Cycle%20Assessment%20Report_final.pdf | 3.1: 556 000 t/a of propane to 472 500 t/a of homopolymer in about 8000 h; the PDH unit makes "59,981 t/h" of propylene, the PP unit "59,062.5 t/h" of polymer (read as 59.981 and 59.0625 t/h, 1.01556 t/t); the PP unit a LyondellBasell Spheripol homopolymer unit, no ethylene; catalyst slurry with cold (10 C) propylene to a cooled prepolymerisation reactor, then tubular loop reactors fed with catalyst, liquid propylene and hydrogen for the molecular weight, a finishing section evaporating the liquid propylene at high polymer concentration, separating and recycling the monomer. Figure 3.2 (listed, not reproduced): the PP unit's sections (catalyst preparation, prepolymerisation, loop reactors, polymer degassing, propylene storage, steaming, drying, monomer purification, additivation and extrusion, pellet conveying and blending), its raw materials (propylene, hydrogen, cocatalysts, catalyst, additives), utilities (cooling water, LP steam, nitrogen, electric power, HP steam for the extruder barrels) and recoveries ("purge gas" and "propylene back" to the battery limit); a refrigeration unit and nitrogen compression; the finishing vent gas to a regenerative thermal oxidiser. Table 4.1, phase PP, per t of PP: renewable electricity 0.354 MWh, catalysts 0.228 kg, solid additives 2.955 kg, peroxide 0.205 kg, natural gas 8.096 MJ, talc 0.800 kg, liquid additives 0.056 kg, raw water 2.027 m3; utilities and offsites (U&O) 0.269 MWh | read (PDF text and page 14 rendered, 2026-12-03); a published ESIA annex, facts only | D-001 to D-003, D-008, D-010, benchmarks |
| SRC-3 | Lee, J.C., Kofi, O.S., Kim, S.H., Hong, S.U., Oh, M. (2015) Polypropylene production simulation with CAPE-OPEN interfacing of PRO/II and gPROMS. Journal of Engineering Science and Technology, Special Issue SOMCHE 2014 & RSCE 2014, 48-61, https://www.colan.org/wp-content/uploads/2014/10/SOMCHE_2014_2_2015_048_061.pdf | Table 2 (reactor simulation conditions after a reference plant of Daelim, 1998): 318 K, 38.2 bar, 53 000 kg/h, mass fractions propylene 0.904, propane 0.095, catalyst 6.15e-5, hydrogen 3.72e-5, AlR3 1.61e-3. Table 3 (a simulated reference plant): two reactor feeds with 9.245 and 9.489 wt% propane and 0.00004 hydrogen; 54 wt% polymer from the reactor; the flash drum after a heater at 70 C and 2.0 kg/cm2(g); polymer from the bag filter at 65 C and 0.5 kg/cm2(g) with 0.276 wt% propylene; from the steamer at 104.3 C with 3.27 wt% water and 0.004 wt% propylene; from the dryer at 89 C with 0.042 wt% water | read (PDF text, 2026-12-03); journal article, facts only | D-005, D-007, D-008 |
| SRC-4 | Manuyko, G. et al. (2022) Modelling of propylene polymerization in a loop reactor on the titanium-magnesium catalyst taking into account the transformation of active centers. Processes 10, 2705, doi 10.3390/pr10122705 | section 1: a 4th-generation titanium-magnesium catalyst pre-activated with aluminium alkyl and an external donor, fed with monomer and hydrogen to the first loop; the second loop with a side feed; the solid polymer separated from the monomer, deactivated with steam, extruded; gas-phase reactors for impact copolymers; loops liquid-full, an axial pump at 5 to 7 m/s; liquid-phase processes about 35 % of PP; most TiCl4/MgCl2 catalysts fastest at 60 to 70 C | read (PDF text, 2026-12-03); CC BY 4.0, facts only | D-001, D-005, D-009 |
| SRC-5 | US 10 487 247 B2 (2019) Adhesive composition, Dow Global Technologies LLC, https://patents.google.com/patent/US10487247B2/en | detailed description: polymerisation exothermic, about 900 BTU released per pound (2009 kJ/kg) of propylene polymerised (1500 BTU/lb, 3489 kJ/kg, for ethylene); a low-pressure solution loop reactor. The patent's conversion is inconsistent: 900 BTU/lb is 2093 kJ/kg (a 4 % band); the 2009 kJ/kg agrees within 1 % with the textbook -84 kJ/mol (D-005) | read (Google Patents, via a fetch summary of the passage, 2026-12-03; re-read by the review of #621); patent, facts only | D-005 |
| SRC-6 | Gaur, U., Wunderlich, B. (1981) Heat capacity and other thermodynamic properties of linear macromolecules. IV. Polypropylene. J. Phys. Chem. Ref. Data 10, 1051, doi 10.1063/1.555650 (NIST reprint https://srd.nist.gov/jpcrdreprint/1.555650.pdf) | repeat unit 42.08 g/mol; isotactic crystallinity 0.45 to 0.65; crystalline density 946, amorphous 855.4 kg/m3; equilibrium melting 460.7 K; heat of fusion 6.94 +/- 0.76 kJ/mol; crystalline Cp = 1.5912e6/T^2 + 0.3837 T - 64.551 J/(mol K) (230 to 350 K, used to 460.7 K, eq. 5); amorphous and molten Cp = 0.151291 T + 42.9561 J/(mol K) (260 to 600 K, eq. 9) | read (PDF text, 2026-12-03); NIST reference data, facts only | materials, D-006, scripts/balance.py |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`, ATcT and CRC formation enthalpies, TRC and HEOS heat capacities, HEOS critical constants); liquid heat capacities, heats of vaporization, vapour pressures and saturated liquid volumes of propylene, propane and water (HEOS fits); CoolProp 8.0.0 for the steam enthalpy of the benchmark constant | open-source packages queried 2026-12-03; single values, facts only, with their source (library ADR 0037); the underlying works were not read here | materials, reactions (CT), scripts/balance.py, benchmarks |
| SRC-8 | Franklin Associates, a Division of Eastern Research Group (2021) Cradle-to-gate life cycle analysis of polypropylene (PP) resin, final report for the American Chemistry Council Plastics Division, Table 12 | three US plants of 2015-2016, about two-thirds bulk loop and one-third gas phase: propylene 1014 kg/t, nitrogen 64 kg/t, electricity 300 kWh/t (160 grid, 140 cogeneration), natural gas 34.0 m3/t | read by the Tier 1 entry (2026-11-05), not re-read | D-010 (nitrogen), benchmarks |
| SRC-9 | Plastics Europe (2026) Eco-profile of Polyolefins (HDPE, LDPE, LLDPE, PP), January 2026, ifeu, Table 5 | European PP plants of 2011 (33 units, 72 % of the capacity), gate-to-gate: 0.352 kWh/kg electricity, 0.808 MJ/kg net thermal energy, 0.988 kg propylene and 0.05 kg ethylene per kg (copolymers included) | read by the Tier 1 entry (2026-11-05), not re-read | benchmarks |
| SRC-10 | Saygin, D. et al. (2009) IEA Information Paper, Chemical and Petrochemical Sector, Tables 1 and 13 | PP, process not named, after Schyns (2006), final energy: electricity 0.9 GJ/t (best practice) and 1.0 GJ/t (Western European average); steam 0.1 and 1.0 GJ/t (the Steam column; primary 0.1 and 1.1) | re-read (PDF text, 2026-12-03) | benchmarks |
| SRC-11 | US 11 180 587 B2 (2021) Polymerization of propylene, Chevron Phillips Chemical, https://patents.google.com/patent/US11180587B2/en | a current space-time yield of propylene polymerisation of about 0.273 t of polypropylene per h and m3; the loop slurry reactor at about 400 to 1000 psig | read (Google Patents, via a fetch summary, 2026-12-03); patent, facts only | D-005 (loop volume check) |
| SRC-12 | processes/propylene-pdh-1, hydrogen-1, asu-1, ethylene-1, utility-steam-ng-boiler, polystyrene-1, polyamide-66-1, propylene-oxide-1 (this library); pet-1 in PR #610 | propylene-pdh-1 polymer-grade propylene (its source is the Ceyhan design, SRC-2); hydrogen-1 hydrogen 99.9 mol% at 2850 kPa(a); asu-1 gaseous nitrogen at 9 bar(a); ethylene-1's propylene 99.5 mol%, a minor co-product (2.6 % of the ethylene); the natural-gas boiler's 11 bar(a) steam; the polymer rule and pseudo-components of the polymer entries | library, internal | D-003, D-005, D-010 |
| SRC-13 | Malpass, D.B., Band, E.I. (2012) Introduction to Industrial Polypropylene; Moore, E.P. (1996) Polypropylene Handbook; Zacca and Ray (1993) and Luo et al. (2010) loop reactor models; S&P Global PEP reports on polypropylene | - | not read (licensed, or not found open); named for the next stage (catalyst productivity, hydrogen response, molar-mass distributions, consumptions) | leads only |

## D-001 Route and boundary (2026-12-03)

Decision: **isotactic homopolymer by bulk polymerisation in liquid propylene in two loop reactors
in series** (Spheripol type, SRC-1 3.2.5.2.1, SRC-2, SRC-4), on a 4th/5th-generation
Ziegler-Natta catalyst (TiCl4 on MgCl2 with an internal donor), triethylaluminium (TEAL) and an
external silane donor, hydrogen as chain transfer agent; high-pressure flash with the propylene
condensed on cooling water, low-pressure flash with a recycle compressor, a propane purge,
steamer, nitrogen dryer, extruder and underwater pelletiser. Boundary: polymer-grade propylene
and hydrogen at the battery limit (their guard beds not modelled) to pellets at the blending
silos; the catalyst system, additives and conveying nitrogen as consumables; the thermal
oxidiser, flare, steam and cooling water outside.

Reason: bulk loop is the PP route with the most open data (SRC-1's description and Table 3.8,
SRC-2's 2022 design, SRC-3's stream table, SRC-4); the Tier 1 entry's data were two-thirds bulk
loop already; the only feeds are propylene and hydrogen, both made in the library; a homopolymer
is one product of one repeat unit. **Homopolymer only, no gas-phase reactor** (the brief's choice
to record): the Ceyhan design (SRC-2), the closest open design and the source of the linked
propylene producer, makes homopolymer only; an impact copolymer adds an ethylene feed
(ethylene-1), a second polymer component (the ethylene-propylene rubber) and a gas-phase reactor
with its own compressor and recycle, for which no open conditions were read. It is a later
design case of this folder (open input), not a gap of this one.

Rejected and recorded:
- **Gas-phase processes** (fluidised bed, Unipol type; vertical or horizontal stirred bed,
  Novolen and Innovene types, SRC-1 3.2.5.3): the coverage's second variant; heat removed by
  evaporating about 6 t of propylene per t (SRC-1) through a compressor loop; no open stream data
  read. A later entry (`polypropylene-2`).
- **Hexane slurry with alcohol/water wash** (SRC-1 3.2.5.2): only for speciality grades, about
  1 t steam/t, a diluent and alcohol recovery.
- **Borstar** (loop at supercritical conditions and gas-phase reactor in series, SRC-1
  3.2.5.2.3) and **Hypol** (stirred autoclaves with evaporative cooling): the same chemistry, fewer
  open numbers.
- **Metallocene catalysts** (below 5 % of PP, SRC-1 3.2.5.1.6).
- **Keeping the Tier 1 mix** (two-thirds bulk, one-third gas phase): a mix has no flowsheet.

## D-002 Capacity, product and operating hours (2026-12-03)

400 kt/a of homopolymer pellets in 8000 h (50 t/h), ASSUMED: one line between SRC-1's maximum
of 300 kt/a (Table 3.8, 2007) and SRC-2's 472.5 kt/a Spheripol unit (2022). Product: a
general-purpose isotactic homopolymer, number-average degree of polymerisation 1500 (D-005),
about 0.04 wt% water (SRC-3's dryer outlet), no additives counted in the flowsheet (D-010). The
melt flow rate is not calculated (L-1).

## D-003 Feeds (2026-12-03)

- **Propylene**, polymer grade, 99.5 mol% with 0.5 mol% propane (ASSUMED: the grade of
  ethylene-1's propylene; propylene-pdh-1 states polymer grade without a purity), from the
  producer's storage at 298 K and 1.8 MPa(a), pumped to 4.4 MPa(a). Linked to propylene-pdh-1
  (D-010): the producer that acrylic-acid-1, acrylonitrile-1, 2-ethylhexanol-1 and
  propylene-oxide-1 link, whose source is a PDH-PP complex (SRC-2). ethylene-1's propylene is a
  minor co-product of an ethane cracker (2.6 % of its ethylene), mass-allocated: not chosen.
  Catalyst poisons (water, CO, CO2, COS, oxygenates, arsine) are removed in guard beds at the
  battery limit (SRC-2's "monomer purification"), not modelled.
- **Hydrogen** from hydrogen-1 (99.9 mol%, taken as pure) at 2850 kPa(a), boosted to the loops'
  feed (the booster, about 1.7 kg/h, not modelled).
- **Catalyst system** (catalyst, TEAL, donor) and **additives**: LCI consumables after SRC-2
  (D-010).

## D-004 Polymer representation (2026-12-03)

The polymer is the component **PP, one repeat unit C3H6** per kmol (the registry's polymer rule,
docs/registry.md; as polystyrene-1's PS), so that propylene -> PP is one kmol for one kmol and
the element balance closes. A second pseudo-component, **HEND**, carries the hydrogen bound in the
chain ends (formula H2, one per chain transferred to hydrogen; D-005): the number-average degree
of polymerisation is PP / HEND (mol/mol) and the chain transfer's hydrogen consumption is a
stream of the balance, the same idea as pet-1's chain-end glycol EGE (PR #610). Neither has a
vapour pressure: both stay with the powder. Tacticity (2 to 5 % atactic with 4th-generation
catalysts, SRC-1) is not split; the molar-mass distribution, the melt flow rate and the
crystallinity are not stream properties (L-1, core#410).

## D-005 Loops and reaction model (2026-12-03)

- **Two reactions** (process/reactions.yaml): POLY, propylene -> PP with 2009 kJ/kg (SRC-5,
  stated for a solution loop process; -84 541 kJ/kmol at 298.15 K, liquid to polymer ASSUMED).
  The patent's own conversion is inconsistent: 900 BTU/lb is 2093 kJ/kg, not 2009, so its figure
  carries a 4 % band; the 2009 kJ/kg (84.5 kJ/mol) is used because it agrees within 1 % with the
  textbook standard enthalpy of propylene polymerisation, about -84 kJ/mol (Odian, Principles of
  Polymerization, Table 3-14, licensed, the value a fact; reviewer's cross-check, not read here),
  and with the usual about -20 kcal/mol for olefins. CT, H2 -> HEND, one H2 per chain: its heat is
  taken as the saturation of one double bond (-124 760 kJ/kmol from chemicals' gas-phase formation
  enthalpies, SRC-7), which over-counts, since POLY already credits every repeat unit, also the
  one inserted into Ti-H: the net change per chain is the hydrogenolysis of one C-C link, about
  -40 to -60 kJ/mol. Either way under 0.1 % of the loops' heat (0.08 % as taken).
- **Loop conditions:** both loops at 343.15 K (SRC-1: about 70 C; Table 3.8: 60 to 80 C; SRC-4:
  fastest at 60 to 70 C) and 4.0 / 3.9 MPa(a) (SRC-1: about 4 MPa), liquid-full above the feed's
  bubble pressure (propylene's vapour pressure at 343 K is 3.08 MPa, thermo). The prepolymeriser
  (SRC-1, SRC-2: cooled, at about 10 C) is lumped into R101.
- **Conversions per pass (ASSUMED):** 0.35 of the propylene in R101 and 0.31 in R102, 0.55 over
  the train, so that the slurry leaves R101 with 31.7 wt% and R102 with 49.9 wt% polymer, between
  SRC-1's "typically about 40 wt%" and SRC-3's 54 wt%. R101 makes 63 % of the polymer.
- **Reactor feed (design specifications):** 9.5 wt% propane (SRC-3: 9.245 and 9.489 wt% in its
  reactor feeds) and 40 ppm(wt) hydrogen (SRC-3: 0.00004 in both feeds); D-007.
- **Chain transfer (ASSUMED):** every chain ends by transfer to hydrogen; a number-average degree
  of polymerisation of 1500 (Mn 63.1 kg/mol; a general-purpose grade, no open Mn was read). The
  CT conversions (0.2529 in R101, 0.1949 in R102) are calculated by hand from that target, the
  feed composition and the POLY conversions, so that both loops make chains of the same length;
  scripts/balance.py prints DP 1500 for both. 32 g of the 33 g of hydrogen per t is bound. The
  molar mass is in reality set by the hydrogen-to-propylene ratio through the catalyst's chain
  transfer constants, not by a conversion (L-1).
- **Size (a check, not a design):** about 150 m3 per loop (ASSUMED: a 0.65 m bore, about 450 m
  of legs), residence about 0.75 and 0.85 h at the outlet's volumetric flow (liquid C3 at about
  413 kg/m3 from thermo's saturated volume, powder at 900 kg/m3), 1.6 h in all against SRC-1's
  one to two hours per reactor; 0.167 t/(h m3) against SRC-11's "current" 0.273. The jackets need
  about 420 W/(m2 K) to remove R101's 15.3 MW over about 920 m2 at a 40 K mean difference to
  cooling water.
- **Axial pumps (scripts/balance.py):** 6 m/s in the 0.65 m bore (SRC-4: 5 to 7 m/s), 1.99 m3/s,
  raised by 200 kPa (ASSUMED: friction of the legs and bends of a slurry of about 570 kg/m3) at
  75 %: 531 kW each. Their work ends as heat in the loops and core counts it in Q1 and Q2.
- **Duties (core):** Q1 15.29 MW, Q2 10.97 MW (the heat released, 27.93 MW = 2.01 GJ/t, plus the
  pumps' 1.06 MW, less the feed's warming from 305.6 to 343.15 K on constant liquid heat
  capacities, D-006).

## D-006 Physical properties (2026-12-03)

Propylene, propane, hydrogen, water and nitrogen from chemicals/thermo (SRC-7; materials.yaml).
The liquid heat capacities core takes are constants at 328.15 K; propylene's rises steeply towards
its critical point (364.2 K), so the loops' sensible heat is uncertain by about 15 % (some
3 % of Q1 + Q2). PP: Gaur and Wunderlich (SRC-6) for the amorphous and molten heat capacity
(materials.yaml, at 328.15 K: 92.6 kJ/(kmol K)); scripts/balance.py uses a crystallinity of 0.5
(ASSUMED, in SRC-6's 0.45 to 0.65) with their crystalline and amorphous equations below 460.7 K
and the heat of fusion (6.94 kJ/mol x 0.5) for the melt. No phase equilibrium of the monomer with
the polymer (sorption of propylene in the amorphous phase) is modelled (L-2).

## D-007 Degassing, monomer recovery and the propane purge (2026-12-03)

- **Flash line E-201** (SRC-1: the suspension runs through a heated zone into a cyclone): the
  slurry let down from 3.9 to 1.8 MPa(a) and held at 343.15 K with LP steam; the propylene
  evaporates at the liquid's bubble point at 1.8 MPa(a), 318.5 K (Raoult, thermo's vapour
  pressures): Q3 3.26 MW.
- **High-pressure flash V-201** at 1.8 MPa(a): 93 % of the C3 to the vapour (ASSUMED), the rest
  held in the powder; chosen so that the vapour condenses on cooling water (dew point 318.7 K,
  propylene's vapour pressure 1648 kPa at 313 K) without a compressor (SRC-1: the first cyclone's
  propylene is condensed with cooling water). **E-202** condenses it and the compressed
  low-pressure gas and subcools to 313.15 K: Q4 4.81 MW.
- **Low-pressure flash V-202** at 150 kPa(a) and 338 K (SRC-3: 0.5 kg/cm2(g), 65 C): 96 % of the
  remaining C3 to the gas (ASSUMED), 0.28 wt% C3 left in the powder (SRC-3: 0.276 wt% propylene).
  **K-201** (SRC-1: a compressor for the second cyclone) takes 3.4 t/h to 1.8 MPa(a) in two
  ideal-gas stages at 75 % with an intercooler to 313 K and an aftercooler to 323 K (6 K above
  the gas's dew point): P3 213 kW, Q5 254 kW.
- **Propane purge.** The fresh propylene's propane (5.4 kg/t) builds up in the recycle; a purge of
  the condensate (2.56 %, set by the design specification of 9.5 wt% propane in the reactor feed)
  takes 25.6 kg/t (81 wt% propylene, 19 wt% propane) back to the propylene producer's C3 splitter
  at the battery limit, as SRC-2's design returns its "purge gas" and "propylene" to the battery
  limit. Rejected: burning it (20.7 kg/t of propylene lost); a propylene/propane splitter in this
  plant (the producer has one). The purge sets the gross propylene, 1028 kg/t (D-011).
- **Hydrogen in the recycle** is taken as dissolved in the condensate (ASSUMED; about 50 ppm(wt));
  V-203's non-condensable vent is not modelled (an emission exclusion of the LCI).
- **Pumps (P4):** the recycle from 1.75 and the fresh propylene from 1.8 MPa(a) to 4.4 MPa(a),
  saturated liquid densities, 65 % with the motor: 229 kW.

## D-008 Steamer, dryer and the finishing vent (2026-12-03)

- **Steamer X-301** (SRC-1, SRC-2, SRC-4: the catalyst deactivated with steam): live LP steam
  (450 kPa(a), saturated) at 64 kg/t, the amount that closes the steamer's heat balance in
  scripts/balance.py (the powder heated from 338 to 377 K and the last C3 stripped; gap 3 kW);
  56 % of the steam stays in the powder as water, 3.46 wt% (SRC-3: 3.27 wt% at 104.3 C), 44 %
  leaves overhead with 98.5 % of the residual C3 (ASSUMED). The steam also hydrolyses the TEAL
  (to aluminium hydroxide and ethane, not modelled; 0.2 kg/t of catalyst system in all, D-010).
- **E-301** condenses the overhead to 313 K on cooling water (Q6 0.99 MW): 28 kg/t of condensate to
  wastewater treatment; the C3 (2.8 kg/t) to the vent.
- **Dryer X-302** (SRC-1: hot nitrogen): 20 kg/t of nitrogen purged once through (ASSUMED), the
  powder dried to 0.04 wt% water at 362 K (SRC-3: 0.042 wt% at 89 C); the circulating nitrogen
  heated on LP steam by what closes the dryer's balance, Q7 0.63 MW.
- **Finishing vent** (steamer gas and dryer purge, 58 kg/t: 35 kg water vapour, 20 kg nitrogen,
  2.8 kg C3) to a regenerative thermal oxidiser (SRC-2). Its combustion is a gap of the LCI.

## D-009 Extrusion, pelletising and electric drives (2026-12-03)

- **Extruder X-401:** the powder to 503 K and about 15 MPa at the die (ASSUMED); its drive P6
  8.0 MW, 160 kWh/t (ASSUMED: no open specific energy read); melting the powder takes 123 kWh/t
  (6.16 MW, scripts/balance.py's check with SRC-6's heat capacities and heat of fusion), 77 % of
  the drive, the rest leaves through the barrel cooling, the gearbox and the motor (not counted
  in the cooling water).
- **Pelletiser X-402:** underwater cutting, water loop cooler Q8 7.60 MW (the melt cooled and
  crystallised to pellets at 323 K, plus 90 % of the cutter's and water pump's power); its drives,
  the pellet dryer, pneumatic conveying and blending P7 1.35 MW (ASSUMED, itemised in the
  flowsheet).
- **Other drives (ASSUMED):** P5 0.6 MW (dryer blower, powder conveying, steamer, catalyst feeds);
  the loops' pumps P1, P2 (D-005); K-201 P3 and the pumps P4 (D-007).
- Electricity in all: 229 kWh/t (D-012 for the comparison). Not counted: cooling-water pumps and
  fans (in the shared cooling-water entry), nitrogen compression (in asu-1), refrigeration of the
  prepolymeriser's feed (SRC-2 has a refrigeration unit), instrument air, the thermal oxidiser,
  packaging, lighting and buildings. HP steam for the extruder barrels (SRC-2) is a start-up duty
  and not counted.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`lca/lca.yaml` takes every exchange of the design case per kg of pellets (`cheme assess lca
--write`, `lca/dataset.yaml`). Polypropylene is the one product; no allocation.
- **Linked** (`lca/mappings.yaml`): feed:C3F to propylene-pdh-1 (`product:propylene`), feed:H2F to
  hydrogen-1 (`product:H2`), feed:NIT and consumable:nitrogen to asu-1 (`product:GANP`),
  feed:STM to utility-steam-ng-boiler (`product:steam`, by mass, as acrylic-acid-1 and styrene-1
  link their process steam), feed:LPS as heat from steam (kWh). Electricity, cooling water and
  the condensate go through the shared lci/mappings.yaml.
- **The C3 purge** (product:C3RET) is `recyclable`: back to the producer, burden-free under
  cut-off with no credit, so this plant carries all 1028 kg/t of propylene it takes. A crediting
  system model would lower that by up to the purge's 20.7 kg/t of propylene. propylene-pdh-1's
  propane per t is derived from the integrated Ceyhan complex (SRC-2), whose PP unit returns its
  purge to the PDH unit: charging the gross 1028 kg/t against it double-counts nothing but may
  overstate PP's propylene burden by up to the 2.5 % return.
- **Gaps:** product:VENT (the finishing vent to the regenerative thermal oxidiser; no shared
  treatment entry, as vinyl-acetate-1's and propylene-oxide-1's vents); the consumables below; the
  conveying nitrogen's release (inert).
- **Consumables** (amounts, not in the flowsheet): the catalyst system 0.228 kg/t (SRC-2's
  "Catalysts" for the PP unit, ASSUMED to be catalyst, TEAL and donor together; SRC-1's 30 to
  50 t/kg gives 20 to 33 g/t of solid catalyst); additives 3.011 kg/t (SRC-2: 2.955 kg solid and
  0.056 kg liquid; their 0.3 wt% in the pellets is outside the flowsheet's mass); SRC-2's peroxide
  (0.205 kg/t) and talc (0.800 kg/t), for controlled-rheology and nucleated grades, left out for
  this general-purpose grade (ASSUMED); nitrogen for conveying, blanketing and purges 44 kg/t
  (SRC-8's 64 kg/t less the dryer's 20 kg/t, ASSUMED).
- **Emission exclusions:** fugitive C3, the thermal oxidiser's combustion of the vent's 2.8 g C3/kg
  (about 8.6 g CO2/kg) and its support fuel (SRC-2: 8.1 MJ/t of natural gas in the PP unit), V-203's
  non-condensable vent, powder dust.
- **Cut off: the unit's auxiliaries and offsites** (`cutoff: unit-auxiliaries` in lca/lca.yaml):
  refrigeration of the catalyst and prepolymeriser feed, instrument air, the thermal oxidiser's
  fans, nitrogen compression on site, product storage, blending and bagging, lighting and
  buildings, and the extruder barrels' HP steam. No open source splits them. Their size: the
  flowsheet's 229 kWh/t of electricity is 21 kWh/t below the IEA's best practice (250 kWh/t,
  SRC-10) and 125 kWh/t below SRC-2's Spheripol unit (354 kWh/t); SRC-2 lists another 269 kWh/t
  for the whole complex's utilities and offsites, not split between PDH and PP (D-009, D-012).

## D-011 What changed from the Tier 1 entry (2026-12-03)

The Tier 1 dataset (`lca/datasets/polypropylene-bulk-gas-phase.yaml`, US plants, SRC-8) is
removed; its figures are benchmark references now (benchmarks/polyolefins.yaml). Per t of resin:

| | Tier 1 (three US plants, bulk and gas phase) | Tier 2 (this flowsheet, bulk loop homopolymer) |
|---|---|---|
| propylene | 1014 kg (gap: no supplier) | 1028 kg gross (propylene-pdh-1); 26 kg of it back to the producer as the purge |
| hydrogen | not reported | 0.033 kg (hydrogen-1) |
| nitrogen | 64 kg | 20 kg (dryer) + 44 kg consumable (asu-1) |
| electricity | 300 kWh | 229 kWh (process drives only, D-009) |
| heat | 23.0 kg natural gas burnt (about 320 kWh), 73 kg CO2 | 78 kWh LP steam heat + 64 kg live steam (background steam) |
| catalyst, additives | not reported | 0.228 kg and 3.0 kg (gaps) |
| emissions | reported NMVOC, PM, NOx and others | the vent to the thermal oxidiser (gap), fugitives not estimated |

## D-012 Benchmarks (2026-12-03)

`benchmarks/polyolefins.yaml`, the new dataset bound to four KPIs:
- `pp-specific-propylene` 1028 kg/t gross, **inside** the LLDPE monomer range 1015 to 1043 kg/t
  (SRC-1 Table 3.13, top-half to 4th-quartile averages, European average 1026). The BREF gives no
  PP figures; section 3.3.5 pairs the PP suspension (bulk) process with a modern PE gas-phase
  process, the LLDPE-type plants, so that range is the stated proxy; the HDPE range 1008 to 1066
  (Table 3.11) is recorded beside it, with SRC-2's design 1015.6 (whether its purge return is
  netted out is not stated) and SRC-8's US plants 1014 kg/t. **The gross value is inside only
  because 25.6 kg/t goes back to the producer with the propane purge.** Net of that return the
  flowsheet takes 1002 kg/t of feed (1027.9 less 25.6), 1001.8 kg/t of propylene (1022.5 less the
  purge's 20.7), below both top-half averages (LLDPE 1015, HDPE 1008): the flowsheet loses only
  the vent's 2.3 kg/t of propylene, because fugitives, flaring, V-203's vent, off-spec and grade
  transitions are excluded (D-010). An open input, not a validation.
- `pp-specific-electricity` 229 kWh/t, **explained**, 8 % below the IEA's best practice (250,
  SRC-10) and 35 % below SRC-2's Spheripol unit (354); below SRC-8 (300) and SRC-9 (352): process
  drives only (D-009). The unit's auxiliaries and offsites are a `cutoff:` entry of the LCI with
  that gap, about 125 kWh/t against SRC-2 (D-010).
- `pp-specific-steam` 0.451 GJ/t (LP steam heat plus the live steam at 0.745 kWh/kg), **inside** the
  IEA's 0.1 to 1.0 GJ/t (SRC-10).
- `pp-direct-energy` 354 kWh/t, **explained**, below the BREF's HDPE 570 to 940 kWh/t and SRC-9's
  about 576 kWh/t (0.352 kWh/kg and 0.808 MJ/kg): no diluent, process duties only, ASSUMED drives.

## D-013 Hazards and operability (2026-12-03)

- **Runaway in the loops.** `cheme process reactor-hazards` screens R101 and R102 as conversion
  steps: complete polymerisation of the feed adiabatically would raise R101 by 564 K (MTSR 869 K)
  and R102 by 408 K (MTSR 751 K); chain transfer adds under 1 K. The loops run liquid-full at
  343 K and 4.0 MPa(a), only 21 K below propylene's critical temperature (364 K) and 0.55 MPa below
  its critical pressure (4.56 MPa). On a loss of cooling or of the axial pump the pressure of the
  liquid-full loop rises hydraulically first (thermal expansion of a liquid near its critical
  point), and near or above the critical point there is little or no liquid to boil, so
  vaporisation through the relief gives little tempering. The relief must take a supercritical
  or two-phase discharge with polymer, which can foul or plug the legs and the relief path.
  **The primary protection is therefore a catalyst kill**: an injected deactivator (carbon
  monoxide or a similar poison; not sourced here) on loss of the axial pump, of cooling water or
  on high temperature or pressure, with the loops' **pressure relief the last line**. The MTT and
  TD24 are open (no heats of vaporization at 4 MPa given, no calorimetry), so no criticality class;
  the kill system, its injection points and its response time, and the relief cases are the next
  stage's.
- **Pressurised liquid propylene** (about 100 t/h through the loops at 4 MPa, 50 t/h of condensate
  at 1.8 MPa): extremely flammable, a large inventory; releases flash and form vapour clouds;
  fire relief of the loops, flashes and drums; low-temperature embrittlement of carbon steel on a
  C3 letdown (materials, basic engineering).
- **Triethylaluminium** is pyrophoric and reacts violently with water: handled under nitrogen in
  closed systems (SRC-2: cocatalyst in drums and ISO containers); the steamer hydrolyses its
  residues to ethane.
- **Hydrogen** in the reactor feed (flammable, small amounts) and in V-203's vent; it collects in
  V-203's vapour space if it does not dissolve (D-007), so the drum needs a vent to the flare or
  the producer.
- **The finishing vent.** The dryer's gas is nitrogen and water vapour with traces of C3, inert
  until it meets air; the steamer's gas after E-301 (S21, 2.8 kg/t) is almost pure propylene and
  propane. Mixed with air in the thermal oxidiser's inlet it must be diluted to well below the
  lower flammable limit (about 2 vol% for propylene; the usual design is a quarter of it, not
  read here), with an LEL analyser on the oxidiser's inlet, or the steamer gas goes to the flare
  instead. Not modelled; basic engineering.
- **Powder and dust:** PP powder in the flashes, steamer, dryer and conveying is a combustible dust;
  the dryer and conveying run under nitrogen (asphyxiation in confined spaces) and are earthed
  (static).
- **Hybrid mixtures in the bins and silos.** Residual propylene and propane desorb from the powder
  and the pellets in the purge bins and the powder and pellet silos and form hybrid dust-vapour
  mixtures, flammable below either one's own limit. The flowsheet's pellets carry no C3 (the
  steamer and dryer recoveries, D-008); that is a model idealisation, not the hazard basis. The
  bins and silos need ventilation or a nitrogen purge with LEL monitoring, and explosion venting
  or suppression on the powder and pellet silos (basic engineering).
- **Hot melt** at 503 K and about 15 MPa at the die; the extruder's start-up.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S2, S17, S22, the X201 split and every flow and composition but the feeds' | propagate: three specs, R101, R102, separators, tear S3 | reactions.yaml, the recoveries, the targets |
| Q1, Q2 | propagate: conversion-step duties with P1 and P2 | the heats of reaction, the liquid heat capacities, the temperatures of S4, S5, S6, P1, P2 |
| Q3 to Q8, P1 to P4, the temperatures of S4, S13, S25 | scripts/balance.py | any stream (rerun the script after propagate, write its values, then propagate again for Q1 and Q2) |
| P5, P6, P7 | ASSUMED allowances (D-009) | by hand |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with three design specifications: a feed's flow for an annual product (with two
  feeds following it at fixed ratios), a feed's flow for a mass fraction, and a split for a mass
  fraction (ADR 0070)
- `recovery:` component separators on seven steps (ADR 0070)
- `tears:` on the recycle, converged with the specifications (ADR 0060)
- `reactor: conversion` with two reactions on two keys in two steps with their own conversions,
  duties on the liquid basis with the pumps' work (ADR 0059)
- `cheme process reactor-hazards` for the adiabatic rise and the MTSR

## Core limits hit (each a candidate core issue)

- **L-1** No polymer representation (core#410, commented with this chain-growth case): the degree
  of polymerisation is PP / HEND by hand; a chain-growth polymer's molar mass is set by the
  hydrogen-to-monomer ratio through chain transfer constants, not by a conversion, so a spec on
  Mn would need a kinetic relation; the melt flow rate, the tacticity and the catalyst's
  productivity are no stream properties; a copolymer (impact PP) would need a second segment.
- **L-2** No polymer-monomer phase equilibrium and no solid phase: the flashes, steamer and dryer
  are component splits with ASSUMED recoveries; the powder's residual monomer is not derived from
  sorption; one constant heat capacity per component (the powder's, below the melt, differs from
  the melt's; the script handles it).
- **L-3** No property package covers the polymer: the bubble and dew points, the latent and
  sensible heats and the melting heat stay outside core in the script.
- **L-4** The outlet temperatures of the adiabatic mixers M101, M201 and M301 are not derived by
  propagate (core#399, open).
- **L-5** A separator writes all of its inlet template's components to every outlet, so the
  monomer and gas templates carry the polymer components at zero (materials.yaml).
- **L-6** reactor-hazards gives no MTT without heats of vaporization at the loops' pressure and
  no TD24 without calorimetry; an open input more than a core limit.

## Open inputs

- An impact-copolymer case with a gas-phase reactor and ethylene (D-001); a gas-phase entry.
- The catalyst's productivity and the hydrogen response (melt flow rate against H2/C3), a
  product's Mn and molar-mass distribution (D-005); the loops' kinetics and sizes.
- The flash and steamer recoveries against sorption data; the steam and nitrogen rates (D-007,
  D-008).
- The extruder's specific energy and the drives (D-009); a plant's consumptions for the benchmarks.
- What the catalyst system and additives are, and open datasets for them (D-010).
- V-203's vent and its hydrogen; whether the producer nets the purge (D-007, D-010).
