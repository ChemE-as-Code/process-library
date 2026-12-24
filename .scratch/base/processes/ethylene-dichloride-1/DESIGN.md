# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Values marked
ASSUMED are engineering choices of this concept study, not data. Issue ChemE-as-Code/process-library#905.

## Source register

| id | source | what was used | how read | decisions |
|---|---|---|---|---|
| SRC-1 | Falcke, H. et al. (2017) Best Available Techniques Reference Document for the Production of Large Volume Organic Chemicals, JRC EUR 28882 EN, doi:10.2760/77304, chapter 11 (EDC/VCM) | 11.2.2: the direct chlorination of ethylene to EDC, reaction heat about -180 kJ/mol, in liquid EDC with dissolved FeCl3, 35-120 C and up to 5 bar, more than 99 % EDC with less than 1 % by-products, mainly 1,1,2-trichloroethane and ethyl chloride; low-temperature (LTC) and high-temperature (HTC) variants, HTC mostly about 100 C, boiling EDC, its heat distils the EDC and needs no washing of the product; 11.2.2.5 to 11.2.2.7 (purification by light-ends and heavy-ends columns, vent treatment, residue incineration with HCl recovery); 11.3.3 Table 11.12 and 11.3.5 Table 11.13 (consumptions of the balanced complex per t VCM); 11.3.6 (light and heavy residues 20-62 kg/t VCM) | read for vcm-1 (full chapter 11 text, 2026-12-03, PDF of the JRC site); not re-read for this entry; EU publication, reuse authorised with acknowledgement; facts only, our own words | D-001, D-004, D-005, D-007, D-010 |
| SRC-2 | Directive 2010/75/EU on industrial emissions, Article 50(2) | waste incineration at 1100 C for two seconds after the last combustion air when the waste holds more than 1 % halogenated organic substances (as chlorine), 850 C otherwise | EU law, public | D-010 |
| SRC-3 | NIOSH Pocket Guide to Chemical Hazards: ethylene dichloride (npgd0271), https://www.cdc.gov/niosh/npg/ | EDC: lower and upper explosive limits 6.2 and 16 %, flash point 56 F, potential occupational carcinogen, REL 1 ppm, IDLH 50 ppm | read for vcm-1 (2026-12-03); US government, public domain; facts only | D-014 |
| SRC-4 | `chemicals` 1.5.2 (Caleb Bell, MIT), queried through `cheme chemistry thermo` | ideal-gas formation enthalpies (ATcT; CRC for 1,1,2-trichloroethane), entropies and Poling et al. heat capacities of process/materials.yaml; single facts with the package named (library ADR 0037) | queried | D-004, D-005, D-010 |
| SRC-5 | processes/ethylene-1, chlor-alkali-1 (this library) | the products ETHYLENE (at least 99.95 mol% C2H4, ethane the rest, 400 kPa(a) at the battery limit), CL2 (99.19 wt% Cl2, 0.81 wt% O2), NAOH (50 wt%) | library | D-003, D-011 |
| SRC-6 | processes/vcm-1 (this library) | its balanced EDC/VCM unit, the same direct chlorination as an internal step (HTC at 393 K, 99.4 % of the chlorine to EDC and 0.3 % to 1,1,2-trichloroethane, incinerator at 1373 K), the data of materials.yaml; the design to avoid duplicating confusingly | library | D-001, D-004 |
| SRC-7 | DWSIM 9.0.5 (GPL) through `cheme process simulate` | Peng-Robinson property package, conversion reactor, flash, cooler, valve, pump and shortcut column models, the ChemSep component data | run (Docker image cheme-dwsim:9.0.5) | D-005 to D-008, D-012, D-013 |
| SRC-8 | CRC Handbook of Chemistry and Physics, standard values | aqueous formation enthalpies of NaOH, NaCl and liquid water, and water's liquid heat capacity, in scripts/edc_balance.py | single values, facts only | D-010 |
| SRC-9 | Antoine constants of the NIST WebBook for water (1 to 100 C) | the saturation pressure at the stack's 343 K, 31.2 kPa, to check that the scrubbed gas is saturated | single values, facts only | D-010 |
| SRC-10 | US 7,182,840 B1 (Uhde GmbH, priority DE 199 53 762, 1999, granted 2007): method and device for exploiting heat resulting from the production of 1,2-dichloroethane, https://patents.google.com/patent/US7182840 | a boiling direct-chlorination loop reactor at about 110 C and 2.1 bar(a) with natural circulation, supported by an EDC part stream pumped into the downpipe; the reactor's EDC vapour condensed in a falling-film evaporator that heats a column whose bottom is about 10 K colder (110 C against 100 C); the patent states no pump pressures or powers | read 2026-12-17 (Google Patents full text); a patent, public; facts only, our own words | D-016, D-017 |
| SRC-11 | `thermo` 0.6.1 and `chemicals` 1.5.2 (Caleb Bell, MIT) | EDC's heat of vaporisation (306.9 kJ/kg) and liquid density (1108 kg/m3) at 386.15 K, 1202 kg/m3 at 328 K, 1148 kg/m3 at 362 K; water's saturation temperature at 110 kPa(a) (375.4 K, IAPWS-97) and at 150 kPa(a) (384.5 K) | queried 2026-12-17 | D-016, D-017 |
| SRC-12 | processes/utility-brine-minus-30 (this library) | the electricity of the library's two-stage ammonia brine plant, 0.532 kWh per kWh of cold at -30 C (its lca/inventory.csv) | library | D-016 |

The EU LVOC BREF is the source of the route and of the operating window, not of any plant figure for a
stand-alone EDC plant: it reports consumptions for the balanced EDC/VCM complex only. No open
source with a merchant EDC plant's consumptions was found, so the benchmarks of this entry record
`no_open_reference` (D-011).

## D-001 Scope: a merchant EDC plant by direct chlorination only (2026-12-13)

Decision: the entry is the stand-alone plant that makes EDC from ethylene and chlorine by high-temperature
direct chlorination (HTC) and sells it; battery limit from the ethylene and chlorine at 400 kPa(a)
and the caustic soda to the EDC at 300 kPa(a) in storage, including the incineration of the vent and the
heavy ends with caustic scrubbing. Outside: the oxychlorination and the cracking (vcm-1), the EDC tanks, the
biological treatment of the brine, the site's steam, cooling-water and brine systems.

Reason: SRC-1 describes two routes to EDC, direct chlorination (ethylene + Cl2) and oxychlorination (ethylene +
HCl + O2). Oxychlorination needs HCl, which only a VCM cracker or another chlorination process
supplies, so it is a part of the balanced complex (vcm-1), not of a merchant plant. Direct chlorination needs
only chlorine, which chlor-alkali-1 supplies, and the BREF names it the route for EDC that is not
balanced against a VCM cracker. HTC is chosen over LTC because it needs no washing of the product with water and
caustic (SRC-1 11.2.2.1), has no effluent from it, runs the reactor at a pressure at which its heat boils the
EDC (the heat can be raised as steam), and is what vcm-1 uses (so the two entries are comparable).

Rejected: the balanced plant (that is vcm-1: duplicating its oxychlorination, its cracker and its HCl loop would
make two entries for the same plant; the new entry contains no unit of vcm-1 that makes VCM and sells EDC as
the product); LTC (a wash train and an effluent); oxychlorination alone (needs an HCl supply no library process
offers as a merchant product). vcm-1's direct chlorination (R101, E101 and the condensing steps) is the
same chemistry at the same scale class; ethylene-dichloride-1 differs in being a plant of its own with its
own purification to a sold product and the heat of the reactor not used for a VCM purification (D-009).

Assumes: SRC-1's description holds for a stand-alone unit.

## D-002 Capacity: 400 kt/a (2026-12-13)

Decision: the chlorine feed, 36 600 kg/h of chlorine gas (511.99 kmol/h of Cl2 at 99.19 wt%), fixes the plant; the EDC
is 50 328.6 kg/h, 402.6 kt/a in 8000 h, rounded to 400 kt/a in the title. ASSUMED 8000 h a year.

Reason: one direct-chlorination train of a world-scale EDC/VCM complex; a stand-alone merchant EDC plant has no capacity
the open sources state. The design is scale-independent in every ratio, so the LCI per kg does not depend on it.

Product quality: modelled 99.6 mol% EDC (99.8 wt%), the rest 0.15 mol% 1,1,2-trichloroethane, 0.09 mol% chloroethane
and 0.15 mol% dissolved ethylene, ethane, oxygen and HCl (D-007). ASSUMED design target at least 99.5 wt% EDC; no open
merchant specification was read.

## D-003 Feeds (2026-12-13)

Decision: ethylene from ethylene-1 (99.95 mol% C2H4, 0.05 mol% ethane, 400 kPa(a), 313 K) and dry chlorine gas
from chlor-alkali-1 (99.19 wt% Cl2, 0.81 wt% O2, 400 kPa(a), 313 K) (SRC-5); caustic soda 50 wt% from chlor-alkali-1
for the scrubber; process water for the flue-gas quench; natural gas and air for the incinerator. 1.005 mol of ethylene per
mol of chlorine (ASSUMED slight excess: the chlorine must be used up so that none reaches the EDC, as vcm-1 does;
SRC-1 notes that either reactant may be in slight excess).

Reason: the two producers are the library's; EDC plants are supplied with pipeline ethylene and chlorine
(SRC-1 11.3.3). The oxygen of the chlorine (0.81 wt%) is inert in the reactor and leaves in the vent.

## D-004 Chemistry and the model compounds (2026-12-13)

Decision (process/reactions.yaml): three reactions, all on the chlorine of the inlet:

| reaction | share of the chlorine | heat of reaction (kJ/mol of its equation) |
|---|---|---|
| DCL: C2H4 + Cl2 -> C2H4Cl2 | 99.2 % | -182.65 |
| DCS: C2H4 + 2 Cl2 -> C2H3Cl3 + HCl | 0.6 % | -296.03 |
| DCB: 2 C2H4 + 2 Cl2 -> C2H3Cl3 + C2H5Cl | 0.2 % | -367.66 |

1,1,2-Trichloroethane (TCE) stands for all heavy chlorinated by-products (SRC-1 names it the main by-product; the
isomer is the product of the substitution of EDC) and chloroethane (ETCL) for the light ends; the BREF says
"more than 99 % EDC, less than 1 % others, mainly 1,1,2-trichloroethane and ethyl chloride", which the shares inside
this range (99.2 % EDC) respect. ASSUMED splits: 0.3 mol TCE per 100 mol Cl2 from DCS and 0.1 mol each of TCE and ETCL from DCB.
The substitution is written from ethylene (net of the EDC step) because DWSIM's conversion reactor applies each
conversion to the inlet; the product amounts are the same as with a second reactor on EDC. The heat of the
direct chlorination from the ideal-gas formation enthalpies of materials.yaml (SRC-4) is -182.65 kJ/mol, within 1.5 % of the
BREF's about -180. Ferric chloride, the catalyst, is not a component (it stays in the reactor; D-011).

## D-005 Reactor R-101: boiling EDC at 386 K and 250 kPa(a) as a conversion reactor (2026-12-13)

Decision: a conversion reactor with the outlet temperature 386.15 K, outlet pressure 250 kPa(a) (feeds at 400 kPa(a),
150 kPa let down), a vapour outlet and a liquid outlet. At the outlet temperature the EDC (normal boiling point 356.65 K)
is a two-phase mixture: DWSIM puts 23.6 t/h with the by-product gases in the vapour and 27.5 t/h in the liquid (the reactor
liquid is a bleed in the flowsheet and in reality the circulating boiling EDC of the loop reactor). The reactor's
duty, 27.4 MW, is the heat released by the reaction and the heating of the feed to 386 K, and is raised as steam (D-009).

Reason: SRC-1 gives HTC at about 100 C and up to 5 bar; the LVOC BREF describes the boiling reactor whose heat distils the EDC.
386 K at 250 kPa(a) is in the window (EDC's saturation at 250 kPa(a) is 391 K by thermo, as in vcm-1; Peng-Robinson in DWSIM puts the
two-phase range of the mixture around 386 K, so the model's 386 K gives a two-phase outlet and the outlet temperature is a modelling choice that sets the vapour/liquid split, not a
design value: 392.15 K put everything in the vapour and gave a failed conversion check in DWSIM, 380 K too much liquid).

Assumes: no kinetics (conversion by shares of the chlorine); the FeCl3 catalyst is not modelled; no mass-transfer or circulation model.

## D-006 Condensation, degassing and vent train (2026-12-13)

Decision: the reactor vapour is condensed on cooling water to 343 K at 230 kPa(a) (E-101, 2.3 MW); the uncondensed gases
(944 kg/h, with 28 mol% EDC) go to the vent condenser. The condensate and the reactor's liquid bleed are mixed (S8, 367 K),
let down to 150 kPa(a) (VLV101) and degassed in a drum (V-101), whose vapour joins the gases of E-101. The gases are
condensed to 263 K on chilled brine (E-102, 142 kW), the condensate returns to the crude, and the vent gas (460 kg/h,
24 mol% ethylene, 8.5 mol% HCl, 65 mol% oxygen, 1 mol% EDC) goes to the incinerator (D-010).
The oxygen is the 0.81 wt% O2 of chlor-alkali-1's cell chlorine (S2, D-003, about 9.3 kmol/h): inert in the
reactor, it passes the two condensers and leaves almost all in the vent, where it is concentrated as the EDC
condenses out. No air ingress is modelled. The vent is therefore an ethylene-oxygen mixture well inside the
flammable range: an open safety item (D-014, D-015), not resolved in this concept.

Reason: SRC-1 11.2.2 and 11.4.1.1.3 (vent condensation down to -20 C in the EDC complex); the 263 K is 10 K above the brine supply
(ASSUMED). The 150 kPa(a) of the drum is ASSUMED so that the crude is nearly free of the dissolved HCl and ethylene before the column.

Assumes: Peng-Robinson with no fitted interaction parameters for the HCl-EDC and ethylene-EDC pairs (not checked, which DWSIM's set covers);
the dissolved gases' solubility is the equation of state's, not data.

## D-007 Heavy-ends column and product (2026-12-13)

Decision: C-201, a shortcut column (Underwood/Fenske/Gilliland in DWSIM) at 60 kPa(a) in the condenser and 75 kPa(a) in the reboiler, a total condenser
on cooling water and a reboiler on LP steam at 300 kPa(a) (8.06 MW). Keys: EDC (light) and 1,1,2-trichloroethane (heavy). The heavy-ends
bottoms hold 37.3 mol% EDC (ASSUMED: a purge that still flows and burns) and the distillate 1500 ppm mol of TCE; reflux ratio 0.75, about 1.07 times the
Underwood minimum DWSIM finds (0.70). DWSIM's shortcut column does not re-close its outlets: the bottoms' mole fractions are made to close to 1 (within 5e-5) by
the choice of the EDC share in the bottoms, 0.372845 (found by scanning; the sum moves with the spec in steps), so the TCE share in the product
is 1500 ppm mol rather than 500 ppm. The distillate leaves at 328 K, the product cooler (E-201, 0.26 MW) brings it to 313 K, and the pump P-201
lifts it to 300 kPa(a) (4.2 kW at an efficiency of 0.65, ASSUMED). The heavy ends, 247 kg/h (0.0049 kg per kg of EDC), go to the incinerator.

Light-ends column: real plants have a light-ends column (SRC-1 11.2.2.5) that takes chloroethane and the dissolved gases overhead
with a refrigerated partial condenser. It is not modelled: DWSIM's rigorous column does not converge with these trace volatile gases (several
condenser specifications tried), and its shortcut column reports a distillate temperature of 106 to 121 K with HCl and ethylene in the
distillate, a result no physical column gives. The consequence is a product with 0.09 mol% chloroethane and 0.15 mol% dissolved
gases (0.0008 ethylene, 0.0001 ethane, 0.0006 HCl, 0.0001 oxygen by mole fraction), 99.6 mol% EDC; it meets the ASSUMED 99.5 wt%
but not the dissolved-gas free product of a real plant. The column's stage count (about 29) is DWSIM's estimate, not a design.

Rejected: a rigorous column (not converging); a light-ends column in the shortcut model (unphysical); a washing train (HTC needs none, D-001).

## D-008 Simulation results and checks (2026-12-13)

DWSIM 9.0.5 with Peng-Robinson solves the sections DCH and EDP. Energy closure of the reactor on the formation basis: residual -0.03 kW against a
tolerance of 277 kW (the simulated reaction heat differs by -55 kW from the formation enthalpies of materials.yaml, mostly the 300 kJ/kmol of
EDC's formation enthalpy between the two sources, within the data tolerance of 259 kW); of the plant: 1.1 kW against 311 kW.
`cheme process simulate` also warns that STMX "cannot cool" R101, as the utility check
looks at the reactor's inlet range from 313 K; the reaction heat is released at the 386 K outlet. Until 2026-12-17 the steam was raised at 150 kPa(a) (384.5 K), a
driving force of only 1.6 K at the outlet temperature; D-017 lowers it to 110 kPa(a) (375.4 K, 10.7 K). The warning about the inlet range is kept, not silenced (D-009, D-015).
Duties (kW): R-101 27 389 raised as steam; E-101 2 344; E-102 142; C-201 reboiler 8 063 and condenser 8 691; E-201 262; P-201 4.2; R-501 1 282 (script);
the drives of D-016 (script): P-101 34.5, P-202/P-203 4.1, K-201 1.5, K-501 17.1, P-501 13.2.

## D-009 Utilities and heat integration (2026-12-13)

Decision: cooling water 298 to 308 K (ASSUMED); LP steam 300 kPa(a) (406.7 K) for the reboiler; chilled brine 253/258 K for the vent condenser;
the reactor's heat raised as steam at 110 kPa(a) (375.4 K; 150 kPa(a) until D-017) and exported (STMX), not integrated with the reboiler and not credited. The heat
integration is not credited because the allocation of exported steam depends on a site network not chosen (D-011), as in ethylbenzene-1.

Why not integrated: the vacuum column's reboiler at 75 kPa(a) boils at about 362 K and R-101's heat at 386 K could heat it (27 MW against 8 MW; 24 K, as SRC-10 does with reactor vapour).
The model does not do it: the plant would then import no steam (0.16 kWh/kg less) and export 19 MW. Recorded as the main open design improvement (D-015).
Electricity: until 2026-12-17 only the product pump (4.2 kW) was counted; D-016 adds the loop condensate pump, the column's reflux, heavy-ends and
vacuum pumps, the incinerator's fan and the scrubber's circulation pump (74.5 kW in all). The refrigeration compressor stays in the brine utility that is bought (D-016).

## D-010 Incineration and caustic scrubbing (2026-12-13)

Decision: the vent (S13) and the heavy ends (S16) burn in an adiabatic incinerator (X-501) with pilot fuel (20 kg/h of natural gas as methane, ASSUMED)
and 5 862 kg/h of air, the flow at which the flue gas reaches 1373 K (1100 C, SRC-2 for waste with more than 1 % halogenated organics) and holds 14.8 mol% O2 wet,
from an enthalpy balance (scripts/edc_balance.py on the formation basis of materials.yaml; the heavy ends and EDC treated as gases, their latent heat is below 1 %
of the heat released, ASSUMED). The excess air holds the temperature: the vent, heavy ends and pilot fuel release about 2.2 MW of heat of combustion, so a stoichiometric
fire (1 280 kg/h of air) would reach about 2200 K (calculated; no dissociation) and the 1373 K needs 4.6 times the stoichiometric air. Quench water (3 070 kg/h) cools the flue gas to 343 K in a scrubber (R-501) that takes the HCl with
5 % excess of 50 wt% caustic soda (582 kg/h, one design specification of the flowsheet); the stack gas is saturated with water at 343 K (31.4 kPa partial pressure
against 31.2 kPa saturation, checked by the script and the tests) and the brine has 17 wt% NaCl and 0.5 wt% NaOH, 2 445 kg/h, to the biological treatment (0.0486 kg/kg).
The duty of the quench and scrubber, 1 282 kW, comes from the same script.

Not in DWSIM: the HCl-water system is an electrolyte which the DWSIM route of cheme (`cheme.process-sim-electrolyte`) refuses, so M501, X501, R501 and V501 are
excluded from `simulation.yaml` and their streams keep the values of `cheme process propagate` (material balance by the combustion and neutralisation
reactions of reactions.yaml, the splits of V501) and the script (D-012). The water split of V501 (45 % of the water to the gas) is chosen so that the gas is saturated; the quench water matches.

Reason for incineration without HCl recovery: a merchant plant has no use for the 8.5 mol% HCl in 460 kg/h of vent (6.9 kmol/h of HCl in the flue gas in all, 0.7 % of the chlorine atoms fed); recovery
(SRC-1 11.2.2.6) would need an absorber to 30 wt% acid and a market. Rejected as a named variant.

Assumes: complete destruction of every organic and no residual HCl, Cl2, NOx, CO or dioxin emission after the scrubber (not estimated; declared in lca/lca.yaml).

## D-011 LCI: foreground, links and what is not counted (2026-12-13)

Decision (lca/lca.yaml, lca/mappings.yaml): cradle-to-gate, case design, per kg of EDC, preliminary. Ethylene and chlorine link to ethylene-1 and chlor-alkali-1 (as vcm-1), the caustic to chlor-alkali-1,
natural gas by mass to the shared entry, the LP steam as heat delivered (steam-heat), electricity, cooling water and the effluent through the
shared mappings, the refrigeration brine to the shared chilled-water level; the quench water is a water resource. The steam raised (0.544 kWh/kg) is a co-product
with allocation shares 1/0 (all burden to the EDC, no credit), as ethylbenzene-1 does with its exported steam; the library hierarchy would allocate by energy
or exergy; recorded as a deviation for the LCA practitioner. CO2 from the stack is fossil (0.0114 kg/kg).

Not counted (declared): the FeCl3 catalyst (named in the BREF, no amount sourced; a cut-off with per_year 0), fugitive losses, tank breathing, the incinerator's residual
emissions after the scrubber, the brine's organic traces, the construction. The electricity of the drives is counted since 2026-12-17 (D-016, 1.48 kWh/t); lighting, instruments,
buildings, trace heating and the site utilities' own pumps are not.

Benchmarks (benchmarks/chlorinated-organics.yaml): ethylene, chlorine and steam use per kg of EDC are computed and
shown as `no_open_reference`: no open source gives a stand-alone EDC plant's consumptions (the BREF's tables are per t of VCM of the balanced complex). Stoichiometric floors
are noted: 0.2835 kg ethylene and 0.7166 kg Cl2 per kg of EDC.

## D-012 What DWSIM covers, and what it could not do (2026-12-13)

Covered: the reaction (conversion reactor, energy closure on the formation basis), the condenser, the let-down and degassing flash, the vent condenser, the heavy-ends column
as a shortcut column, the product cooler and pump (simulation.yaml specs `R101`, `E101`, `VLV101`, `V101`, `E102`, `C201`, `E201`, `P201`; Peng-Robinson).

Not covered or not done, in order of weight:
1. The light-ends column and the dissolved-gas removal: DWSIM did not converge with the rigorous column, and its shortcut column gave an unphysical condenser temperature (D-007).
   The product therefore keeps 0.15 mol% dissolved gases and 0.09 mol% chloroethane.
2. The heavy-ends column is a shortcut model; the bottoms' fractions do not close by themselves, the EDC split was found by scanning (D-007); a rigorous column with trays and a
   feed stage is open.
3. The incinerator and scrubber (an electrolyte system, refused): material balance by core, air and duty by a script (D-010). No DWSIM check of the flame temperature (the formation-basis
   balance is its own); the incinerator's reaction heat is not in the simulated energy closure.
4. The utility-level warning of STMX (D-008).
5. Composition sum: shortcut-column outlets can be off by up to 1 % without the tuning of D-007 (they are not normalised).
6. The recycle of the circulating boiling EDC of the loop reactor and the catalyst are not modelled.

## D-013 Property method (2026-12-13)

Decision: Peng-Robinson as DWSIM's package (SRC-7), with no interaction parameters beyond the defaults, and `property_method` of materials.yaml as a placeholder
(`air-pr-chemsep`), since no benchmarked property package of core covers the chlorinated hydrocarbons with HCl. `cheme process props` calculates nothing for the process's streams
(the warnings `process-property-unsupported`); the simulation's own values are the only property data of the flowsheet. Accuracy not stated; the model is a concept-stage
estimate, not qualified against EDC vapour-liquid data. `method_selection.facts` of simulation.yaml says weakly polar, no electrolyte in the simulated part, pressure up to 4 bar(a).

## D-014 Hazards (2026-12-13)

EDC is a flammable liquid (flash point 56 F, explosive limits 6.2 to 16 %) and a potential occupational carcinogen (SRC-3); chlorine is toxic and oxidising; mixtures of ethylene and
chlorine are flammable and explosive, and the plant keeps the ethylene in slight excess; FeCl3 in the loop is corrosive with moisture (a dry plant, carbon steel, SRC-1); the vent holds 65 mol% oxygen with 24 mol% ethylene and must be kept away from the flammable
range before the incinerator (not analysed: a flammability check of the vent and an inert-gas or fuel-lean design are basic-engineering items). No HAZOP study is made at this stage.

## D-015 Open items

- Open safety item, before any further use of the design: the vent S13 (65 mol% O2 from the chlorine's oxygen, 24 mol% ethylene, D-006) is
  flammable as modelled. Needed: a flammability analysis of the vent train (E-101 to E-102 and the line to X-501), and a design that keeps it
  out of the flammable range (inert-gas dilution, liquefied or oxygen-stripped chlorine, or a vent oxidiser of its own), with its effect on the inventory.
- Stage 2 (basic engineering): the light-ends column and stripping of the dissolved gases, a rigorous heavy-ends column, a vent flammability study, the loop reactor's circulation, the FeCl3 make-up and its sludge, the P&IDs.
- Use the reactor's steam for the reboiler (D-009), which removes the imported LP steam; the exported steam then falls to about 19 MW.
- An open source for the per-t consumptions of a merchant EDC plant, to replace the `no_open_reference` of the benchmarks.
- The incinerator's flame temperature and residual emissions (NOx, CO, dioxins), an HCl recovery variant.
- The drives of D-016 are sized from flows and ASSUMED pressure rises, not from a hydraulic design; the loop's circulation (natural, or forced through the steam generator, about +350 kW) is a basic-engineering choice.
- A cradle-to-gate carbon footprint needs the Atlas build with the background linked (the per-plant result is the foreground's 0.0114 kg CO2 per kg only).

## D-016 Electricity of the drives that DWSIM does not model (2026-12-17)

Issue #1899: the electricity was 4.21 kW (0.084 kWh/t), the product pump P-201 only. The other drives are now counted, each calculated in
scripts/edc_balance.py from a flow of the solved flowsheet and an ASSUMED pressure rise and efficiency, and written to energy streams Q9 to Q13 from POWER
(power-only steps P101, P202, K201, excluded from DWSIM, and the excluded X501 and R501):

| drive | basis (calculated) | ASSUMED | kW |
|---|---|---|---|
| P-101 loop condensate pump (Q9) | the reaction heat Q1 leaves the boiling loop as EDC vapour, condenses in the steam generator and is pumped back: 27 389 kW / 306.9 kJ/kg (SRC-11) = 89.2 kg/s, 321 t/h at 1108 kg/m3 | 300 kPa (about 10 m of lift and a 200 kPa downpipe nozzle, as SRC-10's pumped part stream that supports the natural circulation), efficiency 0.70 | 34.5 |
| P-202 reflux pump and P-203 heavy-ends pump (Q10) | reflux 0.75 x S17 = 37.7 t/h at 1202 kg/m3; heavy ends S16 247 kg/h from 75 kPa(a) | 300 kPa for the reflux (a 29-stage column), 600 kPa(a) at the liquid burner, efficiencies 0.65 and 0.40 | 4.1 |
| K-201 vacuum pump of C-201 (Q11) | isothermal compression at 313 K from the condenser's 60 kPa(a) to 110 kPa(a) | 15 kg/h of air in-leakage, the molar load doubled for the vapour it carries, liquid-ring isothermal efficiency 0.30 | 1.5 |
| K-501 combustion-air fan (Q12) | S31, 5 862 kg/h at 298 K (1.38 m3/s), from 101.3 kPa to its 110 kPa(a) | efficiency 0.70 | 17.1 |
| P-501 quench and scrubber circulation pump (Q13) | the liquor that carries Q8 (1 282 kW) through its cooler: 38.3 kg/s at the cp of water (ASSUMED, see below) | 8 K cooling range, 250 kPa (about 10 m of tower, the spray nozzles, the cooler), 1120 kg/m3, efficiency 0.65 | 13.2 |
| P-201 product pump (Q7, DWSIM, unchanged) | 50.3 t/h from 60 to 300 kPa(a) | efficiency 0.65 | 4.2 |

P-501's flow uses the heat capacity of water (4.19 kJ/(kg K), SRC-8) with the density of the 17 wt% NaCl liquor; both are used on purpose, the cp as an ASSUMED simplification. The liquor's own cp is lower, roughly 3.5 to 3.6 kJ/(kg K) (ASSUMED, no open value checked), so its flow and Q13 are about 15 to 18 % low, about 2.4 kW or 0.05 kWh/t, inside the spread of the ASSUMED head and efficiency.

Total 74.5 kW, 1.48 kWh per t of EDC (before: 0.084). The loop is a natural-circulation loop (SRC-10), so no pump circulates the reactor's liquid; the heat leaves as
vapour, as in SRC-10 where the reactor vapour heats an evaporator. If the heat were instead taken by forced circulation of the reactor's liquid through the steam generator
(1.41 kJ/(kg K), 10 K range, 1 945 kg/s, 150 kPa, efficiency 0.75, all ASSUMED), the loop pump would need about 350 kW more, about 7 kWh/t: an upper bound of the choice, recorded and not used.

Not in feed:POWER, and why:
- The brine chiller's compressor (brine supplied at 253 K and returned at 258 K, served by the -30 degC brine plant, ADR 0049): E-102's 142 kW of cold is bought as product:BRINE and linked to the library's brine plant, whose own electricity (0.532 kWh per kWh of cold,
  SRC-12) is counted there, about 75 kW or 1.5 kWh/t. Counting it here as well would count it twice.
- The cooling-water pumps and tower fans, and the boiler-feed-water pumps of the raised steam: in the site's utility systems (D-001), the cooling water through its linked utility.
- Lighting, instruments, control room, trace heating: not estimated (no open source for a merchant EDC plant); declared here.

The issue's comparison estimated about 5 to 20 kWh/t. The calculated 1.48 kWh/t on site plus about 1.5 kWh/t in the brine utility is below that range; the difference is
mostly a forced-circulation loop (the bound above) and general site loads. No open source gives a merchant EDC plant's electricity (the LVOC BREF reports the balanced
EDC/VCM complex only, D-011), so the calculated value stands, with its assumptions named.

## D-017 Steam level of the raised steam: 110 kPa(a) for a 10 K approach (2026-12-17)

Decision: STMX, the steam raised from R-101's heat, is raised at 110 kPa(a), saturated at 375.4 K (SRC-11), instead of 150 kPa(a) (384.5 K). The heat is taken from the
reactor's EDC vapour, which condenses at about 386 K in the steam generator and returns to the loop by P-101 (D-016). The approach is 10.7 K, against 1.6 K before.

Reason: issue #1899: a 1.6 K approach is not a feasible exchanger, and the entry's own simulate warning flagged it. SRC-10 heats a column with reactor vapour at about 10 K
(110 C reactor, 100 C column bottom), which sets the minimum approach used here (ASSUMED 10 K). The level is the highest with that approach (saturation at 376.15 K is 112.8 kPa(a));
110 kPa(a) is rounded down. The amount of heat raised is unchanged (27.4 MW, 0.544 kWh/kg, 1.96 GJ/t): only its temperature, and so its exergy, falls. Because the steam has
allocation share 0 and no credit (D-011), the EDC's inventory does not change with it.

Rejected: keeping 150 kPa(a) (infeasible approach); raising the reactor temperature (D-005: the reactor outlet temperature sets DWSIM's vapour/liquid split and was chosen for
the simulation's convergence; a change needs a new simulation and is not in the scope of #1899); integrating the heat with C-201's reboiler (D-009, D-015: the better
design, which removes the imported LP steam, but a change of the flowsheet beyond this issue, left open).

Assumes: steam at 110 kPa(a), about 9 kPa above the atmosphere, has a user on the site (deaerator, tracing, a low-pressure header); if not, the heat goes to cooling water, and
the inventory of the EDC is the same (share 0).

## D-018 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/ethylene-dichloride-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It holds the mixer M-101, the conversion reactor R-101 (three reactions, conversions of chlorine 0.992, 0.006 and 0.002 in parallel, as in D-005; the draft's review note on SERIES is met: the conversions are fractions of the inlet that sum to 1), its adiabatic flash, E-101, E-102 (flashes at the case's T), the mixers, the valve and flash V-101, the DSTWU column C-201 with the D-007 recoveries (design specs restate the key mole fractions) and E-201 and P-201; Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: EDC is `C2H4CL2-2` (the bare formula `C2H4CL2` is not in the databank; `-1` is 1,1-dichloroethane, 330 K; `-2` boils at 359 K in Peng-Robinson against 356.6 K measured: 1,2-dichloroethane); `HCL` and `NACL` instead of the drafted `CLH` and `CLNA`, `NAOH` instead of `HNAO`; the feed S2 written as mass fractions as the case gives them (the draft converts them to mole fractions, which the cross-check rejects: core#579). Trichloroethane (`C2H3CL3`, 386.8 K, the 1,1,2- isomer), chloroethane (`C2H5CL`, 285 K) and the gases were checked by boiling point and are the intended compounds. The model ends with no error and 1 warning (NaOH's vapour pressure at its normal boiling point looks unreasonable; NaOH and NaCl carry no flow in the simulated part).

Temperatures, pressures and the reactor and flash duties are authored by the case; what the check tests is the vapour-liquid split of the reactor product, the column and the energy balance. Listed differences (ADR 0113); none is a **convention**:
- S4 and S5 (R-101 vapour and liquid, 250 kPa(a), 386.15 K): vapour 13.0 against 23.6 t/h (-44.7 %), liquid 38.0 against 27.5 t/h (+38.3 %), EDC in the vapour 0.893 against 0.936 mole fraction. **Property data**, cause found: the reactor boils EDC near its vapour pressure at the reactor pressure, so the split is very sensitive to it. Aspen's vapour pressure of EDC at 386.15 K is 223 kPa; thermo 0.6.1 (the correlation of the open literature) gives 235.7 kPa (Aspen -5.3 %), and DWSIM's split corresponds to K(EDC) = 0.942, a vapour pressure of about 235 kPa. Trichloroethane agrees (99.4 against 99.3 kPa). A 5 % lower vapour pressure of the main component moves 10 t/h from vapour to liquid. Critical for the vent train and condensers, not for a product specification: sizing takes DWSIM's (the literature's) split.
- Q1 (R-101, steam raised): 28 370 against 27 389 kW (+3.6 %), **property data**: the 10.5 t/h of EDC that Aspen condenses in the reactor and DWSIM keeps as vapour (106 kmol/h at about 31 MJ/kmol, about 0.9 MW of the 1.0 MW difference by a hand estimate; the rest is the formation enthalpies and heat capacities of the two databanks). Critical (steam raising of D-017); sizing takes Aspen's 28.4 MW, the more demanding.
- Q2 (E-101): 1 280 against 2 344 kW (-45.4 %), **property data**, the same cause: it cools the S4 vapour, 45 % less in Aspen. Critical; sizing keeps DWSIM's 2.34 MW, the more demanding.
- S10, S12 (V-101 vapour, M-103 outlet), Q3 (E-102 brine chiller), S14: S10 1 341 against 577 kg/h (+132.6 %), S12 +49.1 %, S14 +69.8 %, Q3 240 against 142 kW (+69.4 %): **property data**, follow from the S4/S5 split (the extra liquid flashes in V-101 and the extra EDC arrives at the chiller). S8 +8.9 K, S9 +5.3 K, S12 +7.5 K, S15 +3.7 K: the mixing of a larger 386 K liquid stream with the 343 K condensate. S13 (vent) +1.2 % in flow, oxygen -0.008 in mole fraction, so the vent stays flammable (D-015). Critical for E-102 only: sizing takes Aspen's 240 kW (brine duty), the more demanding; the brine plant's electricity scales with it (D-016).
- S17 (C-201 distillate, 60 kPa(a)) 334.4 against 328.1 K (+6.3 K) and Q6 (E-201): 378 against 262 kW (+44.2 %): the distillate temperature of the shortcut column, **model choice** (each simulator's definition of the DSTWU/shortcut top temperature) with **property data**; cause not established. Both are below the pure-EDC bubble point at 60 kPa (340.8 K from the same open correlation) because of the dissolved light gases. E-201 follows from it (Q6 scales with T - 313 K). Not critical for a product specification: S17's EDC differs by +0.0005 mole fraction; sizing takes Aspen's 378 kW, the more demanding.
- The column duties Q4 and Q5 agree within 2 % (-1.3 % and -1.7 %), the other streams within 0.1 % in flow.

Open: none that changes a specification; D-015 keeps the vent flammability. The tracker is #1942.

Update 2026-12-19 (D-019, ADR 0118): C-201 is a rigorous column in both simulators now (RADFRAC in the Aspen model). The column duties Q4 and Q5 then agree within 0.4 %, and the S17 / Q6 difference above (+6.4 K, +44.8 %) stays with stage-by-stage columns on both sides, so it is property data, not the shortcut's top-temperature definition.

## D-019 C-201 rigorous in DWSIM and in Aspen RADFRAC (2026-12-19)

ADR 0118: `cheme process rigorous-spec` seeded the heavy-ends column from the shortcut run (D-006, D-007); the ends are the reflux ratio and the shortcut run's bottoms flow, the key fractions are results checked against the flowsheet's. **DWSIM:** the seed converges at once: **23 stages (1.1 x Gilliland's count, plus the condenser), feed stage 13, reflux ratio 0.75 (the shortcut's, 1.07 x its minimum 0.597), bottoms 2.04794 kmol/h**, total condenser, 60 / 75 kPa(a). Key fractions: TCE in the distillate (S17) 2.2e-4 (limit 1.5e-3), EDC in the bottoms (S16) 0.054 (the shortcut's 0.3728, which was tuned so that DWSIM's shortcut outlets closed to 1, D-007, and is a ceiling here: the rigorous purge holds less EDC). More stages and reflux do not converge: 30 stages (feed 17, reflux 1.5) and 40 stages (feed 22, reflux 2) fail "mass balance for 1,1,2-trichloroethane" (0.28 and 0.33 %); the seed is kept. Duties against the shortcut: condenser 8 696.2 kW (shortcut 8 690.9, +0.1 %), reboiler 8 068.6 kW (8 062.9, +0.1 %), E-201 262.0 kW (262.4). The purge stream S16 is 269.4 kg/h at 374.1 K (shortcut 246.9 kg/h at 362.5 K, +9.1 %), the product S17 50 306 kg/h with EDC 0.99725 (shortcut 50 329 kg/h, 0.99597); `propagate` carried S16 to the incinerator section (6 streams), everything upstream is unchanged.

**Aspen Plus:** C-201 is a RADFRAC with DWSIM's design (`process/aspen/ethylene-dichloride-1.inp`: the DSTWU block and its two design specifications replaced by the drafted RADFRAC block, bottoms 2.04794 kmol/h; `.bkp` rebuilt, user name removed; the mapping `process/simulation.aspen-plus.yaml` is unchanged). The model runs with the 1 warning of D-018 and no error. Key fractions in Aspen: EDC in the bottoms 0.0996, TCE in the distillate 4.0e-4 (limits 0.3728 and 1.5e-3, met). Condenser 8 686.3 kW, reboiler 8 099.8 kW.

**Differences (ADR 0113).** Reboiler Q4 8 099.8 against 8 068.6 kW (+0.4 %), condenser Q5 8 686.3 against 8 696.2 kW (-0.1 %): the rigorous columns of the two simulators agree within 0.4 %, where D-018's DSTWU against the shortcut differed by -1.3 % and -1.7 %. That difference was **model choice**, now gone; sizing takes Aspen's reboiler 8 100 kW and DWSIM's condenser 8 696 kW (the more demanding, ADR 0113). S16 (purge) 372.5 against 374.1 K, flow -1.2 %, EDC +0.046 in mole fraction (0.100 against 0.054), a **property-data** difference of the EDC / TCE vapour-liquid equilibrium at the column's bottom; not critical (the incinerator's duty follows the 270 kg/h). **S17 and Q6 are not model choice, as D-018 had them:** the distillate temperature is 334.5 against 328.0 K (+6.4 K) and E-201's duty 379.4 against 262.0 kW (+44.8 %) with a stage-by-stage column on both sides, as before with the shortcuts (+6.3 K, +44.2 %). So it is **property data**: the bubble point of the distillate with its dissolved light gases (HCl, O2, ethylene; the binary parameters of Peng-Robinson in the two databanks); cause not narrowed further. Not critical for a product specification (S17 EDC +0.0003); sizing takes Aspen's 379 kW, the more demanding. The other differences of D-018 (S4, S5, Q1, Q2, Q3, S10, S12, S14) do not depend on C-201 and are unchanged. The rigorous design runs in both simulators; the Aspen run needs an AspenTech licence to repeat.

Update 2026-12-22, the incinerator section closed again after the larger purge: `propagate` had carried the new S16 to the incinerator, but the values that `scripts/edc_balance.py` sets (D-010, D-016) still held the shortcut run's purge, so the flue gas reached 1359 K instead of 1373 K and the balance-script check failed (S31 and Q8 outside their tolerance). Rerun of the script: combustion air **S31 5 765.1 kg/h** (was 5 861.6), adiabatic at 1373.2 K. With less air the stack gas carries the same water in less dry gas, 102.3 % of saturation; the water split of V501 to the gas (D-010) is therefore **0.44** (was 0.45), which gives 31.40 kPa against 31.18 kPa saturation (100.7 %) and a brine of 17.5 wt% NaCl. Then Q8 1 283.5 kW (was 1 281.7), K-501 (Q12) 16.77 kW (was 17.05), P-501 (Q13) 13.16 kW (was 13.15); the drives total 74.3 kW, 1.48 kWh/t. The caustic S34 follows the HCl of the heavier purge: 0.0127 kg/kg (was 0.0116). The figures of D-008, D-010 and D-016 above are those before this update; process.yaml, lca/lca.yaml and the tests carry the current ones.
