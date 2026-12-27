# Design decisions

Anhydrous ammonia storage and ship-loading terminal, candidate issue
ChemE-as-Code/process-library#1412.
Status: concept level, built from one article that gives no stream data. One entry per
decision: what was decided, why, what was rejected, what it assumes. The numbers live in
`process/*.yaml`; this file keeps the reasons. Facts are restated in our own words; no table,
figure or passage is copied.

## Source register

| id | source | locator | used for |
|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, "Ammonia, 1. Introduction", DOI 10.1002/14356007.a02_143.pub3 | Sec. 4.1.1-4.1.2 pp. 117-119, Table 9 p. 117, Fig. 5; Sec. 4.2 pp. 120-121; Sec. 5 p. 121, Table 10 and footnote | storage types and their pressure, temperature and size ranges; atmospheric tank design pressure 1.1-1.5 bar; about 20 days of storage customary; ambient ammonia flashed to -33 C with the flash vapour recompressed; two-stage reciprocating compressors, standby unit mostly diesel; inerts about 50 mL/kg in atmospheric storage; inert bleed to a water wash; commercial grade at least 99.5 wt%; 25 wt% aqueous ammonia limit; about 80 kWh per t for a terminal that also receives and delivers pressurised ammonia |
| SRC-2 | CoolProp 8.0.0 (Bell et al.), ammonia reference equation of state | `scripts/ammonia_terminal_balance.py` (CoolProp 8.0.0) | saturation temperature of the tank, enthalpies, compressor and condenser duties of D-006 |

Not used: the article's physical-property tables (its Table 1 is scrambled in the text copy, so
the dossier marked them derived); no property value of the article is relied on.

## D-001 Route and boundary
Decision: base case is the large-scale low-temperature (atmospheric, about -33 C in the article, -31.7 C at the modelled 110 kPa) storage terminal
that receives ambient-temperature liquid ammonia from a synthesis loop and loads a refrigerated
ship. Why: it is the dossier's best-supported route (article Sec. 4.1.2 describes the flash,
recompression and inert bleed in enough detail to fix the flowsheet topology) and the one with a
refrigeration loop worth modelling. Boundary: loop liquid and wash water in; refrigerated ammonia
to the ship line, aqueous ammonia and washed inert vent out; electric power, cooling air and
cooling water as utilities. Other routes, noted only: pressure storage (spheres or bullets at
16-18 bar, ambient temperature, no refrigeration), semi-refrigerated spheres (3-5 bar, about
0 C, 450-2700 t), underground rock caverns (not built for a long time), aqueous ammonia storage
(absorption in water, up to 25 wt%), rail, truck, barge and pipeline interfaces (pipeline ammonia
warmed at the supplier and re-cooled at the receiver). The boil-off return from the ship
(vapour displaced by loading) is not drawn; in a terminal it joins the compressor suction
(open item I-03).

## D-002 Capacity (ASSUMED)
Decision: 350 kt/a loaded (43 750 kg/h at 8000 h/a, about 1000 t/d), with 20 000 t of tank
inventory (about 20 days). The article gives size ranges (4500-45 000 t per tank, up to 50 000 t
in the text; ships up to 50 000 t) and says about 20 days of storage is customary, but no
terminal throughput. A 1000 t/d plant is a common modern single train, chosen, not sourced.

## D-003 Feed condition (ASSUMED)
Decision: loop liquid at 303.15 K and 1800 kPa(a). The article says the incoming ammonia is at
ambient temperature and is flashed to -33 C; the pressure is chosen above the vapour pressure at
that temperature (the article's pressure bullets run at 16-18 bar). The feed and the flash
vessel are one stream pair per case; the real loop letdown pressure is a licensor value (I-01).

## D-004 Boil-off (ASSUMED)
Decision: 417 kg/h of tank boil-off from heat ingress, 0.05 percent per day of 20 000 t, about
158 kW of heat leak. The article gives no heat-leak or boil-off figure (dossier modelling gap);
0.05 percent per day is a typical order of magnitude for a large insulated tank, stated here as
a guess. It is small against the flash vapour (about 12 000 kg/h), so the balance is dominated
by the feed cooling, not by this value.

## D-005 Inerts (ASSUMED, partly sourced)
Decision: the cold product keeps about 50 mL of inerts per kg (the article's figure for
atmospheric storage, read as gas volume at 0 C and 101.325 kPa); the loop liquid carries 200 mL/kg
(a guess, four times the product) and the rest leaves with the flash vapour and the condenser
vent. The inerts are one lumped mixture of H2 0.30, N2 0.45, CH4 0.15, Ar 0.10 mole fraction
(the article names the four gases but not the split). The inerts leave the condenser with
the saturation ammonia of the 1450 kPa and 308 K gas (about 0.93 mole fraction ammonia, ideal gas
at the saturation pressure from the equation of state), which is why the vent carries 67 kg/h
of ammonia. A vent condenser or a lower condensing temperature would cut it (I-04).

## D-006 Vapour loop balance (ASSUMED, `scripts/ammonia_terminal_balance.py`)
Decision: the loop is solved as steady state. Condensate (liquid at 308.15 K from the
condenser) is returned to the flash vessel, so the vessel flashes the fresh feed and the
recycle together to the tank pressure; flash vapour plus boil-off go to the compressor; the
condenser returns liquid plus the vent. The unknown recycle (12 317 kg/h) follows from the
enthalpy balance of the flash on the ammonia equation of state; the vapour fraction of the
flash is about 21 percent. Two compression stages with intercooling to 313.15 K, isentropic
efficiency 0.75 each (ASSUMED), condensing at 1450 kPa(a) (saturation 310.7 K, outlet liquid at
308.15 K, a few kelvin subcooled ignored), give 1.8 MW of shaft power, 0.3 MW intercooler duty
and 5.1 MW condenser duty. Energy per tonne loaded: about 41 kWh/t of compression. The article's
80 kWh/t is for a terminal that also receives and delivers pressurised ammonia at ambient
temperature (more pumping, standby and auxiliary drives), so it is a ceiling for this case,
not a contradiction; the two are not reconciled (I-02). The calculation is `scripts/ammonia_terminal_balance.py` (run with `cheme run`; CI re-runs it
and compares 47 flowsheet values, ADR 0027); its inputs are ASSUMED. The first hand run gave a
recycle 5 kg/h (0.04 percent) higher than the script; the flowsheet keeps the hand values, which
agree within the checker tolerance, except the ammonia fraction of the washed vent S12, now the
script's (0.01159, was 0.01202). A DWSIM run was tried and not used (D-011).

## D-007 Pressures and phases (partly given)
The tank pressure of 110 kPa(a) lies in the 1.1-1.2 bar the article's Table 9 gives for
low-temperature storage; it is given as sourced on the tank-side streams. The tank temperature
(241.48 K or -31.7 C, saturation at 110 kPa) is calculated on the equation of state. The article
quotes -33 C for the flash and -33.43 C (239.72 K) for the boiling point in its property table
(its table of physical properties); the CoolProp 8.0.0 reference equation gives 239.83 K, and the NIST WebBook page prints no
boiling point (Antoine data only). The modelled tank is 1.65 K warmer than the boiling point, the
effect of the chosen 110 kPa. The condenser vent is let down to 120 kPa(a) for the
wash (the article bleeds inerts through a pressure-reducing valve into a water wash); its
temperature after the valve (272 K) is the same-enthalpy result on the equation of state for
pure ammonia vapour, ASSUMED.

## D-008 Utilities (ASSUMED)
Electric compressor and loading pump drives (the article's standby is mostly diesel, not
drawn), air-cooled condenser and intercooler at 303.15 K ambient (the article's Fig. 5 shows an
air-cooled condenser), cooling water 298.15/308.15 K for the wash.

## D-009 Water wash (ASSUMED)
Decision: the vent gas is washed with water; 99.9 percent of its ammonia is absorbed into a
25 wt% solution (the article's maximum for storage and transport up to 35 C), so 3 kg of water
per kg of ammonia absorbed; the wash is cooled by cooling water for a duty of 37 kW at a heat of
solution of 34 kJ/mol (the dossier reads 30.7-36.5 kJ/mol from the article's Table 8, flagged as
derived: the table is not relied on and 34 is stated as an assumption). The washed vent
carries the inerts and 0.1 percent of the vent ammonia. Water vapour in the vent is neglected.

## D-010 Product quality (partly given)
The product is about 99.996 wt% ammonia with the inerts above, inside the commercial grade
(at least 99.5 wt%). The article says about 0.2 wt% water is a common stress-corrosion inhibitor
for ammonia in transport vessels and mandatory in the US for shipped and piped ammonia; that dosing is not
modelled (87 kg/h would be added at the ship) and the Table 10 limits (scrambled in the text
copy) are not used (I-05).

## Mass balance
Mass, component and element balances close on every block and step (cheme process streams, cheme
validate). Overall: 44 025.4 kg/h in (loop liquid 43 823.2 plus wash water 202.2), out 43 750.0
product, 269.6 aqueous ammonia and 5.8 vent. Energy balances are the hand estimate of D-006 (not simulated, D-011).

## ASSUMED values (short list, with reasons)
1. Throughput 350 kt/a and 8000 h/a: no throughput in the article (D-002).
2. Tank inventory 20 000 t: from the customary 20 days (D-002).
3. Feed 303.15 K and 1800 kPa(a): the article says only "ambient" (D-003).
4. Boil-off 0.05 percent per day: not in the article (D-004).
5. Loop liquid inerts 200 mL/kg: not in the article (D-005).
6. Inert composition H2/N2/CH4/Ar: not in the article (D-005).
7. Condensing at 1450 kPa and 308.15 K outlet: air-cooled condenser, ambient 303.15 K (D-006).
8. Two stages, 0.75 efficiency each, intercooling to 313.15 K (D-006).
9. Recycle of the condensate to the flash vessel: topology choice (D-006).
10. Ideal-gas saturation for the vent composition (D-005).
11. Vent let down to 120 kPa at 272 K (D-007).
12. Wash: 99.9 percent absorbed, 25 wt%, 34 kJ/mol, outlets at 313.15 K, water at 298.15 K (D-009).
13. Loading pump: 500 kPa(a) delivery, efficiency 0.7 (D-006).
14. Utility levels and drives (D-008).
15. All stream temperatures other than the given tank pressure basis (D-006, D-007).
16. Water inhibitor not dosed (D-010).
17. No ship vapour return (D-001).

## Open items needing sources beyond the article
- I-01 Loop letdown pressure and temperature of the real feed (Ullmann Ammonia 2 and 3, EFMA
  Booklet 1, the licensor).
- I-02 Boil-off and heat ingress per tank, refrigeration COP and the 80 kWh/t of a combined
  terminal (tank vendors, LNG and LPG terminal analogues such as `lng-terminal-1`, the article's
  ref. [79 Vol. IV]).
- I-03 Ship vapour return and the loading rate (jetty data).
- I-04 Vent treatment: a vent condenser and the NH3 loss to the wash.
- I-05 The article's Table 1 and Table 10 are scrambled in the text copy: re-read the printed
  tables for the grade limits; materials.yaml has no ideal-gas or critical data (needs the
  `props` extra of `cheme`, `cheme chemistry thermo`).
- I-06 No registry entry exists for cooling air; the registry slug `ammonium-hydroxide` stands for
  the aqueous by-product; the library files outside this folder (coverage.yaml, the issue-form
  process dropdowns, deployments, markets) are not changed by this entry.

## D-011 DWSIM tried and not used; the plant values stay the hand estimate (2026-12-16)
Decision: no `process/simulation.yaml` and no filled DWSIM values. The loop was run in DWSIM 9.0.5
(Peng-Robinson, letdown valves, flash, two-stage compressor, condenser, one tear, converged) and
the result was rejected for two reasons, both reproduced in isolation:
1. The flash vessel adds energy. With no duty spec and no energy stream attached to it (the
   flowsheet and the translation give the step none; only a pressure from the valves upstream),
   the vessel reports 318 kW of heat input, also when it is run alone with the same two inlets
   (317.7 kW). Fed pure ammonia instead of the inerts mixture the same vessel reports -4500 kW,
   so the figure depends on the inlet composition and is not a physical heat flow. An independent
   Peng-Robinson check outside DWSIM (python `thermo`, same inlets, zero interaction parameters)
   gives an adiabatic vapour of about 12.4 t/h, DWSIM 13.1 t/h; the difference is about 0.7 t/h, i.e.
   about 260 kW of latent heat. So the DWSIM vapour, recycle (13.4 against 12.3 t/h), compressor
   power (1985 against 1799 kW) and vent (112 against 73 kg/h) were inflated; the cause (an
   enthalpy inconsistency of the DWSIM vessel's inlet mixing or PH flash) is not found and is not
   proven a core translation fault. Evidence kept: scratch runs of 2026-12-16, not in the folder.
2. Near saturation Peng-Robinson and the reference equation differ by 0.15 K (241.64 K against
   241.48 K at 110 kPa(a)). A boundary stream at the hand-estimate temperature is then a liquid
   in DWSIM: the loading pump (inlet at the tank bubble point) returned 0 kW and the
   compressor, fed the hand suction vapour, compressed a liquid (1047 kW, plant energy
   closure off by 7.4 MW). A model that needs a 1 K subcooling of the tank to run is not used: the
   tank liquid stays at its bubble point (241.48 K) and no static head is modelled.
So the filled values of the first run (compressor 1985 kW, recycle 13 424 kg/h) were dropped and
the entry carries the hand estimate of D-006 as ASSUMED. Remaining DWSIM use would need a
property package matched to the reference equation (CoolProp is listed in the skill but was not
tried for the inerts mixture) and a core check of the vessel; open item I-07.
The tank, wash and pump are not simulated in any case (no tank unit; ammonia-water wash;
pump power 10 kW from D-006).

## D-012 Letdown valves LV1 to LV3 added to the flowsheet (2026-12-16)
Decision: the flowsheet has three letdown valves (class SteeringFlow): LV1 on the loop liquid
(1800 to 110 kPa(a)), LV2 on the condensate return (1450 to 110 kPa(a)) and LV3 on the condenser
vent (1450 to 120 kPa(a), the pressure-reducing valve the article names for the inert bleed).
Why: a flash vessel receives its feed at its own pressure; without the valves the flash drew
streams at 1800 and 1450 kPa straight into a 110 kPa vessel, which no real terminal does and
which a simulator cannot treat as adiabatic. The valves are isenthalpic and move no mass; their
outlet streams S14, S15, S16 carry the flow and composition of their inlet and the tank state of
D-006 (241.48 K, 110 kPa(a) given) as ASSUMED values. S14 and S15 are two-phase, not liquid: the
isenthalpic letdown of the loop liquid (303.15 K, 1800 kPa) to 110 kPa gives a vapour fraction of
0.209 and that of the condensate (308.15 K, 1450 kPa) 0.227 by mass (CoolProp, printed by the script);
the flash vessel then only separates the phases. Rejected: leaving the vessel to throttle
internally (hides the letdown from the PFD and the equipment list).

Open item I-07: the hand estimate itself condenses at 1450 kPa(a) (saturation about 310.7 K, outlet
308.15 K) against cooling air that returns at 323.15 K, inside the 5 K least approach of the
utility terminal; about 1700 kPa(a) or a water condenser would fit 30 C ambient air. Not changed
here. Also open: a DWSIM or other run needs a package that matches the reference equation near
saturation and a core check of the flash vessel's energy (D-011). Inert gases dissolved in the
product are the article's 50 mL/kg (an assumption of D-005, not predicted).

Open item I-08: the second-stage discharge is 447 K (174 C) at the equal pressure ratio of 3.63
(D-006). Reciprocating ammonia compressors are normally held to about 140-150 C for oil and valve
life (engineering judgement of the review, not a calculation here), which in practice would call for
a third stage or more intercooling; the two-stage machine is the article's description of the
terminal, so the design is kept and the question is open (a third stage lowers the discharge and the
power slightly).
Open item I-09: the `equipment/equipment-list.yaml` is empty (`equipment: []`): the equipment
(tank, flash vessel, compressor, condenser, wash column, pump, valves) is only in the flowsheet and
the DESIGN decisions; no list, sizing, line or instrument list, no P&IDs exist at the concept stage.
Open item I-06 (registration): the entry is not in `coverage.yaml` and not in REFERENCE.md's process
table; ranks are assigned centrally. A coverage entry for an ammonia storage and terminal
(`lng-terminal-1` is the analogue) is worth adding.
I-07 addendum (letdown state): the DWSIM probes used letdown valves computed by DWSIM itself (isenthalpic,
two-phase outlets, 0.21 and 0.23 vapour), not a declared saturated liquid, so the vessel was not
asked to supply latent heat for a declared-liquid feed; the declared liquid state of S14, S15 in the
first draft of the flowsheet (corrected, D-012) does not explain the 318 kW. Not tested further.

## D-013 Preliminary gate-to-gate LCI, all backgrounds open (2026-12-16)
Decision: `lca/lca.yaml` states the scope (per kg of ammonia loaded, cradle-to-gate, design case) and
`cheme assess lca --write` writes the inventory from the flowsheet: the loop ammonia (the stored
product itself, 1.002 kg per kg loaded), wash water, power, cooling water, the aqueous ammonia
by-product (no co-product allocation is made, mass share 0.6 percent) and the washed vent by
component (nitrogen and argon free; ammonia, methane and hydrogen released, the packaged climate
method has no factor for ammonia and hydrogen: gaps). The cooling air is a free sink. Every
background is a gap (`missing:`); no impact result is claimed and `lca.source` stays `none`.
Omissions are declared (standby diesel, fugitive leaks, relief and loading-arm purges, fan power).
The flows rest on the ASSUMED throughput, boil-off and inert content.

## D-014 The terminal is not an automatic producer of ammonia (2026-12-16)
Decision: `lca/mappings.yaml` marks `product:SHIP` with `atlas: false` (ADR 0068). The terminal
receives liquid ammonia from a synthesis loop (`feed:FEED`, 1.002 kg per kg loaded) and
re-delivers it, so it adds distribution and storage, not production. Left as an automatic
producer it made every ammonia consumer that names no plant (nitric-acid-1 and the three brine
and ice utilities) refuse to choose between it and the world ammonia market in a strict build.
With the mark, those consumers keep linking to the ammonia markets (which stand for the step from
plant gate to consumer) and the ammonia market does not list the terminal as a supplier, so the
ammonia is not counted twice. A user who wants the terminal's ammonia (a ship-loaded supply
chain) pins it with `link.dataset`. The dataset, its flows and its gaps are unchanged.

## D-015 The aqueous ammonia leaves at the cut-off (2026-12-24)
Decision: `product:AQ` (25 wt% aqueous ammonia, 6.2 g per kg loaded) goes to the cut-off exclusion
`material-recovery`: no burden leaves with it and no credit is given.
Reason: the first route the study states is sale or use as aqueous ammonia, and ADR 0054 and ADR
0056 send a by-product by its first route. An output may not link to the ammonium hydroxide
supply (ADR 0042). All burdens stay with the loaded ammonia, as in D-013.
Rejected: wastewater treatment. The shared entry models a dilute sewage influent and would not
represent a 25 wt% ammonia solution.
Assumes that a user is found; none is named. Without one, its treatment has to be counted.
