# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Waste incineration with energy recovery (mixed MSW, moving grate, heat-oriented CHP), issue
ChemE-as-Code/process-library#595. The folder held a Tier 1 manifest-only entry (README,
process.yaml, a hand-written LCI dataset `msw-incineration-grate-chp` per t of waste from WI BREF
ranges and IPCC factors). This change upgrades it in place to a concept-stage Tier 2 entry:
design basis, balanced BFD/PFD solved by core, an energy balance of the furnace, boiler and
steam cycle, hazards and a preliminary gate-to-gate LCI written from the flowsheet. The folder
id and the coverage rank (50) are kept. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Issue #595 asked to link the SNCR's ammonia water to `ammonium-hydroxide-1` kg for kg of the
25 wt% solution, which the Tier 1 dataset could not do without re-basing its closed element
balance. The Tier 2 flowsheet carries the solution as a feed stream (S4, NH3 and water), its
water leaves in the flue gas and the element balance is core's (D-006, D-011).

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0. Templates:
`vcm-1` (an in-place upgrade with a combustion step, a design specification for combustion air
and a balance script), `kraft-pulp-1` (a nonconventional solid as lumped model components with a
nominal formula), `power-generation-1` (a steam cycle given from a script with an electrical
bus). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read for the Tier 1 entry" means the
locator was read when the Tier 1 dataset was written (2026-11-05, reviewed in PR #398 and the
audit PR #530) and is quoted here as that dataset quoted it; it was not re-read in this work.
The `chemicals`, `thermo` and CoolProp packages were queried for single values (library ADR
0037); the works behind them were not read and are named.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Neuwahl, F., Cusano, G., Gómez Benavides, J., Holbrook, S., Roudier, S. (2019) Best Available Techniques (BAT) Reference Document for Waste Incineration, JRC EUR 29971 EN, doi:10.2760/761437 | section 1.4, Table 1.6, p. 9 (German municipal waste: water 15-40 %, of the dry waste C 18-40 %, H 1-5 %, O 15-22 %, N 0.2-1.5 %, S 0.1-0.5 %, Cl 0.1-1 %, F 0.01-0.035 %); section 2.3.1, p. 37 (about 90 % of European MSW installations on grates); section 2.4.2.1, Table 2.10, p. 79 (mixed MSW LHV, average 9 GJ/t, range 6.3-10.5); section 3.2.1, p. 152 (33-50 % of the CO2 fossil; 0.7-1.7 t CO2/t); section 3.4.1, Table 3.13, p. 244 (bottom ash 150-350 kg/t; boiler ash 20-40 kg/t); section 3.5.3, Table 3.37, p. 277 (own electricity 107 kWh/t average); section 3.7.2.2, p. 286 (ammonia water for SNCR, typically 2-2.5 kg/t, 25 % NH3); section 3.7.2.3, p. 287 (support fuel 4.5-20 m3/t, Austrian plants); section 4.1.2, p. 294 (continuous operation); section 4.5.3.2, Table 4.23, p. 387 (semi-wet FGC: quicklime 7-10 kg/t, residue with fly ash 25-50 kg/t); section 4.5.5.5, p. 416 (activated carbon 0.5-3 kg/t typical for MSWIs); BAT 20, Table 5.2, p. 490 (gross energy efficiency, MSW, 72-91 %); BAT conclusions, General considerations, p. 475 (11 % O2 reference); Tables 5.3 to 5.8, pp. 493-499 (BAT-AELs: dust < 2-5; HCl < 2-8, HF < 1, SO2 5-40; NOx 50-150, CO 10-50, NH3 2-10, 2-15 with SNCR without wet abatement (footnote 3); TVOC < 3-10 mg C; PCDD/F < 0.01-0.06 ng I-TEQ; Hg < 5-20 ug, all per Nm3 dry at 11 % O2, existing plants); Annex 8.2.2, Table 8.4, p. 528 (example CHP plant FR53: 5.8 MW electric, 26.2 MW to district heating, 1.7 bar(a) exhaust). Read in the independent review of PR #628 (2026-12-03) and quoted from it: section 3.1.3, Table 3.6, p. 144 (raw flue gas after the boiler of MSW plants at 11 % O2: HCl 500-2000, SO2 200-1000, NOx as NO2 150-500, HF 5-20, dust 1000-5000, N2O < 40 mg/Nm3); Table 4.23, p. 387 (reagent stoichiometry 1.4-2.5 for semi-wet FGC); section 4.5.4.3, Table 4.33, p. 403 (SNCR: reagent stoichiometry 2-3, reagent use 1-4 kg/t; NH3 slip taken up by the FGC residue, cross-media effects); BAT conclusions, p. 477 (gross efficiency (We + Qhe + Qde + Qi) / Qth, Qth including auxiliary fuels used continuously); Table 8.4 (FR53: 40.6 bar(a), 410 degC, 2.73 kg steam per kg of waste at 8.36 MJ/kg, gross efficiency 91.82 %); section 2.5.8, p. 116 and section 4.5.5.2, p. 411 (PCDD/F de novo formation at 200-450 degC) | read for the Tier 1 entry (the later locators in the PR #628 review); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-013 |
| SRC-2 | IPCC (2006) Guidelines for National Greenhouse Gas Inventories, Vol. 5 Waste, ch. 5 (Table 5.2 oxidation factor 100 % for MSW incineration; Table 5.6, p. 5.22, N2O 50 g/t wet MSW for continuous incinerators; section 5.4.2, p. 5.20, CH4 of continuous incineration from Vol. 2) and Vol. 2 Energy, ch. 2, Table 2.2, p. 2.17 (CH4 of municipal wastes 30 kg/TJ, 10-100) | read for the Tier 1 entry; IGES, free to use with citation; facts only | D-004, D-005 |
| SRC-3 | Channiwala, S.A., Parikh, P.P. (2002) A unified correlation for estimating HHV of solid, liquid and gaseous fuels. Fuel 81(8):1051-1063, doi:10.1016/S0016-2361(01)00131-4 | the HHV correlation on the dry ultimate analysis | read for the Tier 1 entry; the correlation as a fact | D-003 |
| SRC-4 | Reimann, D.O. (2012) CEWEP Energy Report III (Status 2007-2010), Confederation of European Waste-to-Energy Plants | Table 2 (184 of 314 plants and 41 of 59 Mt/a in CHP); Annex A, p. 29 (CHP plants: self-used heat 163 kWh/t weighted mean, range 20-387; exported electricity 7-899, weighted mean 338 kWh/t; exported heat 4-3267, weighted mean 938 kWh/t) | read for the Tier 1 entry and its benchmarks; open download; facts only | D-001, D-009, D-013 |
| SRC-5 | Directive 2010/75/EU (Industrial Emissions Directive), Article 50(2) | gas of an MSW incinerator raised to at least 850 degC for 2 s after the last injection of combustion air | not re-read in this work (common knowledge of the sector, named for the reader); EU law, free reuse | D-004, D-010 |
| SRC-6 | processes/ammonium-hydroxide-1, lime-1 (this library) | product AQ (aqueous ammonia, 25.0 wt% NH3); quicklime counted as CaO | library | D-006, D-007, D-011 |
| SRC-7 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell, MIT); CoolProp 8.0.0 (MIT) | ideal-gas formation enthalpies (Hfg); ideal-gas heat capacities (HeatCapacityGas: HEOS_FIT for most gases, TRCIG for NO2 and HF; propylene's for the lumped TVOC); solid heat capacities (HeatCapacitySolid: WEBBOOK_SHOMATE for quartz, CaO, Ca(OH)2, CaCl2, CaF2; PERRY151 for CaSO4; JANAF_FIT for carbon); water's heat of vaporization at 298.15 K (43,987 kJ/kmol, HEOS_FIT); water and steam IAPWS-95 (Wagner and Pruss 2002) via CoolProp | queried; single facts (library ADR 0037) | D-008, D-009, scripts/balance.py |
| SRC-8 | processes/waste-incineration-1 at 265a0d4a (the Tier 1 entry) | its dataset `msw-incineration-grate-chp`: parameters, sources and the closure of the carbon on the LHV | library | D-003, D-012 |

## D-001 Route (2026-12-03)

**Decided.** Keep the Tier 1 entry's route: mixed MSW burnt on a moving grate in one continuous
line, a heat recovery boiler, a back-pressure steam turbine whose exhaust condenses in a
district-heating condenser (heat-oriented CHP), SNCR with 25 % ammonia water, and semi-wet
flue-gas cleaning (quicklime slaked to a slurry and atomised into a spray absorber, activated
carbon injection, bag filter). The grate is the route of about 90 % of European MSW
installations, continuous operation is BAT, and CHP is the configuration most European waste is
burnt in (SRC-1 section 2.3.1, section 4.1.2; SRC-4 Table 2).

**Rejected.**
- Fluidised bed and rotary kiln: need a pre-treated waste (fluidised bed) or serve hazardous
  waste (kiln); the library's chemical plants that name "incineration" for their residues
  (caprolactam-1, ibuprofen-1, paracetamol-1, ...) mean a hazardous-waste incinerator, which
  this entry is not (D-002).
- Electricity only (condensing turbine) and heat only: the coverage entry links steam and heat,
  and CHP is the majority case (SRC-4).
- SCR instead of SNCR, and dry (sodium bicarbonate) or wet FGC: possible variants, but the Tier 1
  entry and its sources are SNCR and semi-wet lime; a wet scrubber would add an effluent and
  is not needed to reach the BAT-AEL midpoints in this model (D-007).
- Gasification and pyrolysis of MSW: not the reference technology (SRC-1 section 2.3.1).

## D-002 Capacity, functional unit and multi-functionality (2026-12-03)

**Capacity.** One line of 20 t/h (ASSUMED), 160 kt/a in 8000 h (ASSUMED), 50 MW thermal at
9 GJ/t. A normalisation basis for the inventory: every exchange scales with the waste; only the
own electricity of the drives is sized per t (D-009).

**Functional unit.** 1 kWh of net electricity at the plant fence, the heat a co-product.
Following the library's cut-off model (docs/system-model.md section 3), waste sent to
incineration with energy recovery leaves its producer without burden and the user of the
recovered energy carries the treatment. So the waste is a free input (`feed:MSW`, free: true)
and the products are the net electricity (ELEC) and the net heat (DH). The treatment of the
waste is not a product of the cut-off build. One kWh of electricity treats 3.20 kg of waste.

**Allocation.** Exergy: electricity 3600 kJ/kWh, the heat the Carnot factor of steam condensing
at 170 kPa(a), 388.30 K, against 298.15 K: 835.8 kJ/kWh. This gives 45.1 % to electricity and
54.9 % to heat (Tier 1: 49 / 51 %, its heat export was smaller, D-012). Energy allocation would
weigh a kWh of heat at 388 K like a kWh of work. It is the curated library rule
`allocation.waste-incineration-1` (rule `deviation`, exergy) in lci/mappings.yaml, kept as it
is; lca/lca.yaml records the same with its deviation. Delivered as network water (for example
90/50 degC) the heat would carry about 470 kJ/kWh and electricity would take a larger share.

**Treatment service and ADR 0042.** ADR 0042 (#596, #597) makes an output link only to a
shared technosphere entry marked `treatment: true` or to a cut-off exclusion. This entry does
not become such a treatment entry: under section 3 the library treats waste to energy recovery
as a cut-off point, not as a service the waste producer buys, and a treatment product
(`product:msw` carrying the burden, energy burden-free) would be the other convention that
section 3 rejects. No `treatment: true` entry and no cut-off exclusion for MSW are added here;
both would be a library decision (an ADR), not this entry's. The library's chemical plants whose
residues say "connect to: incineration ... (e.g. processes/waste-incineration-1)" (bhet-pet-
glycolysis-1, benzyl-alcohol-1, caprolactam-1, hexamethylenediamine-1, ibuprofen-1,
paracetamol-1, 4-aminophenol-1) stay gaps: their wastes are hazardous chemical residues for a
rotary kiln, not mixed MSW, and an MSW grate's inventory per t of MSW would not stand for them.
Their texts name this entry only as an example and stay correct.

## D-003 The waste (2026-12-03)

**Decided.** One average mixed MSW, as the Tier 1 entry defined it (SRC-8): water 27.5 % and,
of the dry waste, H 3 %, O 18.5 %, N 0.85 %, S 0.3 %, Cl 0.55 %, F 0.0225 % (the midpoints of
SRC-1 Table 1.6), carbon 37.78 % (inside the 18-40 % range, its upper part) and the mineral
matter by difference (28.27 % of the wet waste). The carbon is an ASSUMED closure: with the
other elements at their midpoints, the Channiwala and Parikh HHV correlation (SRC-3) less the
latent heat of the water (2.4417 MJ/kg) gives the BREF's average LHV of 9 GJ/t (SRC-1 Table
2.10). At the carbon midpoint, 29 %, the composition would give only 6.6 GJ/t. 41.5 % of the
carbon is fossil (the midpoint of SRC-1 section 3.2.1's 33-50 % of the CO2).

**How core carries it.** Mixed waste has no molecular identity. As kraft-pulp-1 represents wood,
the waste is two lumped model components with one nominal formula, C10000H9462O3676N193S30Cl49F4
(the dry waste's C, H, O, N, S, Cl and F per 10,000 carbon atoms; core's formulas take integer
counts), one for the fossil carbon (ORGF) and one for the biogenic (ORGB), and the mineral
matter lumped as silica (ASH). The S, Cl, F and N follow the carbon in both lumps (ASSUMED):
only the carbon's origin matters to the inventory. Rounding to integers moves the S by +0.8 %,
the Cl by -0.7 % and the F by +6 % (0.01 kg/t) against the midpoints; the C, H, O and N within
0.1 %. The LHV is the design basis (9 GJ/t), not a property core computes (L-1).

## D-004 Combustion and air (2026-12-03)

**Decided.**
- Complete burnout of the combustible matter (IPCC oxidation factor 100 %, SRC-2): carbon to CO2
  (fossil and biogenic apart: CO2 and CO2B), hydrogen to water, nitrogen to N2, and all S, Cl
  and F to SO2, HCl and HF in the gas (ASSUMED; in a real plant part of the S and Cl stays in the
  bottom ash, so the acid-gas load and the lime demand are upper values). The bottom ash's
  unburnt carbon is not counted.
- Combustion air: dry ambient air at 298.15 K (chemicals/chemicals.yaml air; the argon carries
  the other trace gases; humidity and CO2 not counted), not preheated (ASSUMED). Its flow is
  core's design specification `air`: 7 mol% O2 in the wet gas at the boiler inlet (about 8.5 %
  dry, ASSUMED excess air of a grate). It gives 112.1 t/h of air, 5.61 t per t of waste.
- Support gas: 12.25 Nm3/t, the midpoint of SRC-1 section 3.7.2.3 (Austrian plants), taken as
  methane, burnt in the same furnace (F101). It is a year average for start-up, shutdown and
  temperature support (it keeps the gas above 850 degC for 2 s, SRC-5), not a full-load rate,
  and it is in the design case so that the year's inventory carries it.
- The furnace (F101) and the SNCR zone (R102) are adiabatic steps (process/simulation.yaml): the
  heat leaves with the gas, and the boiler (H101) takes it, membrane-walled passes included.

## D-005 Products of incomplete combustion, CH4 and N2O (2026-12-03)

The cleaned gas leaves with CO at 30 mg/Nm3 and TVOC at 6.5 mg C/Nm3 (BAT-AEL midpoints, SRC-1
Tables 5.6 and 5.7), CH4 at 30 kg/TJ of the waste's LHV (0.27 kg/t, SRC-2 Vol. 2 Table 2.2) and
N2O at 50 g/t (SRC-2 Vol. 5 Table 5.6), as in the Tier 1 entry. In the flowsheet they are small
conversions in F101 so that the element balance closes exactly: CO, CH4 and TVOC (lumped as C3H6)
take their carbon from the support gas, N2O its nitrogen from the N2 at the furnace inlet. This
is bookkeeping, not a mechanism: the carbon is fossil either way, as the Tier 1 entry counted
CO and CH4 (ASSUMED, the higher-impact choice; about 58 % of the waste's carbon is biogenic).
3.1 % of the support gas's methane is thus "unburnt" (the IPCC CH4 of the waste), 1.1 % goes to
CO and 0.55 % to TVOC. Concentrations are per Nm3 of dry gas brought to 11 % O2 with air of the
plant's composition: V_ref = V_dry x (0.209476 - x_O2) / (0.209476 - 0.11); 5600 Nm3/t, as in
the Tier 1 entry (BREF: 4000-7000 Nm3/t).

## D-006 SNCR and the ammonia water (2026-12-03)

**Decided.** 2.25 kg/t of ammonia water at 25 wt% NH3 (SRC-1 section 3.7.2.2, the midpoint of
2-2.5 kg/t) is a feed stream (S4, 45 kg/h) injected into the upper furnace (R102); its water
evaporates into the flue gas. The solution is `ammonium-hydroxide-1`'s product AQ (25.0 wt%),
linked kg for kg in lca/mappings.yaml: this resolves issue #595.
- The slip is the BAT-AEL midpoint for an existing plant with SNCR and no wet abatement,
  8.5 mg/Nm3 (2-15, SRC-1 Table 5.6 footnote 3; the semi-wet absorber is not a wet technique).
- Of the ammonia that does not slip, half reduces NOx (4 NH3 + 4 NOx + O2 -> 4 N2 + 6 H2O, the
  NOx counted as NO2) and half is oxidised to N2 (ASSUMED): about twice the stoichiometric
  ammonia, at the low end of the reagent stoichiometry of 2-3 that SRC-1 section 4.5.4.3, Table
  4.33, p. 403 gives for SNCR (its reagent use, 1-4 kg/t, holds the 2.25 kg/t too).
- The raw NOx is then what leaves 100 mg/Nm3 (the BAT-AEL midpoint, SRC-1 Table 5.6) after SNCR:
  224 mg/Nm3, a 55 % reduction. It follows from the assumed ammonia use and is inside the raw-gas
  range of 150-500 mg/Nm3 (as NO2, 11 % O2) of SRC-1 section 3.1.3, Table 3.6, p. 144.
- The heat of solution of the ammonia is left out (about 23 kW, 0.04 % of the heat input).

## D-007 Flue-gas cleaning, residues and water (2026-12-03)

- **Quicklime:** 8.5 kg/t, the midpoint of 7-10 kg/t for semi-wet FGC (SRC-1 Table 4.23),
  counted as CaO (lime-1's product), slaked completely in R302 (CaO + H2O -> Ca(OH)2).
- **Spray absorber R301:** the slurry is atomised into the gas at the boiler exit (473 K) and
  its water evaporated, cooling the gas to 413 K (ASSUMED). The process water (159 kg/t: 156
  kg/t evaporated, 2.7 kg/t slaking) is from scripts/balance.py's energy balance; the slaking and
  neutralisation heats are left out (adiabatic steps).
- **Acid gases:** HCl, SO2 and HF are neutralised to CaCl2, CaSO4 (the sulfite counted as
  sulfate, ASSUMED) and CaF2 at the conversions that leave the BAT-AEL midpoints at the stack
  (HCl 5, SO2 22.5 mg/Nm3; HF the upper bound 1 mg/Nm3, SRC-1 Table 5.5): 99.3, 97.1 and 96.9 %.
- **Raw gas against SRC-1 Table 3.6 (p. 144, after the boiler of MSW plants, 11 % O2):** HCl
  728 mg/Nm3 (500-2000), SO2 783 (200-1000), NOx 224 (150-500), dust about 3270 (the 18.3 kg/t
  of fly ash over 5600 Nm3/t; 1000-5000) and N2O about 9 (< 40) are inside its ranges. HF, 33
  mg/Nm3, is **above** its 5-20: all the waste's F goes to the gas (D-004) and the lump formula
  rounds the F up by 6 % (D-003).
- **Lime ratio:** the lime's stoichiometric ratio over the acid gases is 1.18, **below** the
  1.4-2.5 that SRC-1 Table 4.23 (p. 387) gives for semi-wet FGC: the lime is the BREF midpoint
  while all the S, Cl and F go to the gas (D-004), so the removal at 99.3 / 97.1 / 96.9 % is
  optimistic for this lime rate. In a real plant part of the S and Cl stays in the bottom ash and
  part of the removal happens in the filter cake.
- **Activated carbon:** 1.75 kg/t (SRC-1 section 4.5.5.5), injected into the absorber's outlet
  duct, retained with the residue.
- **Ash:** of the waste's mineral matter (282.7 kg/t), the boiler ash is 30 kg/t (the midpoint
  of SRC-1 Table 3.13); the dust at the stack is the BAT-AEL midpoint 3.5 mg/Nm3 (SRC-1 Table
  5.3); the fly ash reaching the bag filter (18.3 kg/t) is set so that the FGC residue (fly ash,
  salts, excess lime, carbon) equals the BREF midpoint 37.5 kg/t (25-50, SRC-1 Table 4.23): the
  residue is therefore not an independent result. The rest is bottom ash, 234.4 kg/t dry (BREF
  150-350 kg/t, Table 3.13: inside).
- **Water not counted:** the bottom ash's quench water (it leaves with the ash as moisture), the
  boiler's make-up water and blowdown (lca.yaml cut-offs).

## D-008 Energy balance of the gas side (2026-12-03)

scripts/balance.py on one basis: ideal gases above 298.15 K with water as vapour (the LHV's
basis), thermo 0.6.1 heat capacities and chemicals 1.5.2 formation enthalpies (SRC-7). Per hour:

| term | kW | per t of waste |
|---|---|---|
| waste, 20 t/h x 9 GJ/t (LHV) | 50,000 | 9.00 GJ |
| support gas (combustion less CO, CH4 and TVOC unburnt) | 2,347.5 | 0.42 GJ |
| NOx and N2O formation | -5.7 | |
| SNCR reactions, less the ammonia water's evaporation | +33.2 | |
| bottom ash leaving the grate at 773 K (ASSUMED) | 622.2 | |
| gas and dust at the boiler exit, 473 K (ASSUMED) | 6,667.5 | |
| wall loss of furnace and boiler, 1 % of the heat input (ASSUMED) | 523.5 | |
| **boiler duty to the water-steam side (Q1)** | **44,561.9** | 8.02 GJ |

The adiabatic temperature of the gas with all the mineral matter is 1478 K (S5), 1500 K once
the bottom ash has left at 773 K (S7); the membrane walls take heat from there, so the real
furnace exit is lower; the 850 degC for 2 s (SRC-5) is a design rule of the furnace's geometry,
beyond the concept. Pressures are ASSUMED: furnace at slight negative pressure, about 1 kPa
loss in the boiler and the absorber each, 1.5 kPa in the bag filter, an ID fan of 5.5 kPa rise
(75 % fan and motor, ASSUMED: 327 kW).

## D-009 Steam cycle, electricity and heat (2026-12-03)

**Decided.** Live steam 4.0 MPa(a), 673 K (ASSUMED, close to the example plant FR53's 40.6
bar(a) and 410 degC, SRC-1 Table 8.4; a moderate steam temperature because of the superheaters'
chloride corrosion in MSW boilers), expanded in a back-pressure turbine
(78 % isentropic, generator 97.5 %, ASSUMED) to 170 kPa(a), the example plant's back pressure
(SRC-1 Table 8.4). The exhaust condenses in the district-heating condenser to saturated liquid
at 388.30 K, which the feed pump (70 %, ASSUMED) returns at 4.5 MPa(a); deaeration, blowdown and
make-up are not modelled. IAPWS-95 via CoolProp (SRC-7).

- Steam 58.86 t/h (2.94 kg per kg of waste); generator 8,390 kW (420 kWh/t); condenser 36,050
  kW (1,802 kWh/t).
- **Own electricity:** 107 kWh/t, the BREF average for MSW plants (SRC-1 Table 3.37), taken from
  the plant's own generation: the feed pump (107 kW) and the ID fan (327 kW) by calculation, the
  rest (1,706 kW) as other loads.
- **Own heat:** 163 kWh/t from the exhaust header, the weighted mean self-used heat of 184 CHP
  plants (SRC-4 Annex A). The Tier 1 entry took the BREF's all-plant average, 505 kWh/t, and
  called it likely high for a CHP plant (its own note); with the steam cycle now modelled
  (deaeration and air preheating are what a plant's own heat feeds, and neither is preheating
  the air here, D-004), CEWEP's CHP mean fits better.
- **Net:** 312.5 kWh of electricity and 1,639.5 kWh of heat per t (6,250 kW and 32,790 kW).
- **Checks.** Gross efficiency under the BREF's definition (SRC-1 BAT conclusions, p. 477:
  (We + Qhe + Qde + Qi) / Qth, where Qth includes auxiliary fuels used continuously, not those
  for start-up) is **84.9 %**: the support gas burns continuously in the design case, so it is in
  the input. That is inside the BAT-AEEL 72-91 % for MSW with a back-pressure CHP (SRC-1 Table
  5.2, p. 490); on the waste's LHV alone it would be 88.9 %. The example plant FR53 reports
  91.82 % with 2.73 kg of steam per kg of waste at 8.36 MJ/kg (SRC-1 Table 8.4), which scales to
  this model's 2.94 kg/kg at 9 GJ/t. The electricity's share of the
  gross output is 18.9 %, against 18.1 % of the example plant FR53 (5.8 / 32.0 MW, SRC-1 Table
  8.4; the same document, an independent design). The energy balance closes to 0.000 kW in the
  script (heat in = products + own use + losses).
- **The design case is at full district-heating load:** every kWh of exhaust heat is sold. Over
  a year a heat-oriented CHP plant sells less heat in summer (dumped or not raised), so the
  annual heat export per t is lower than this design value; a part-load or summer case is an
  open input. CEWEP's surveyed CHP plants export a weighted mean of 938 kWh/t (D-013).

## D-010 Hazards (2026-12-03)

Concept-level screening, no HAZOP:
- **Furnace and burners:** loss of draught or ID fan trip (positive pressure, flue gas into the
  bunker hall), support-gas burner flame-out and furnace explosion on relight (purge before
  ignition), CO from incomplete combustion; the gas must stay above 850 degC for 2 s (SRC-5)
  with the support burners as the measure.
- **Waste bunker:** fires in the stored waste (detection, monitors), dust and odour (the bunker
  air is drawn as combustion air), sharp and hazardous items in the waste.
- **Pressure parts:** 4.0 MPa steam at 673 K, boiler tube failures from chloride corrosion and
  erosion; the district-heating condenser is the turbine's only heat sink: on loss of the
  district-heating load the exhaust must go to a dump condenser or the turbine trips (a dump
  condenser is outside this model).
- **Ammonia water:** a toxic and corrosive solution; its storage tank vents ammonia when warm
  (ammonium-hydroxide-1's hazards apply at the receiving end).
- **Quicklime and slaking:** corrosive dust, exothermic slaking (hot slurry, steam).
- **Activated carbon:** self-heating and fires in the silo and in the bag filter's hoppers, dust
  explosion of the powder.
- **PCDD/F:** de novo formation in the boiler's cooling gas in the 200-450 degC window (SRC-1
  section 2.5.8, p. 116; section 4.5.5.2, p. 411), the temperatures between the superheaters and
  the boiler exit; the absorber inlet at 473 K (200 degC) sits at its lower edge. The measures in
  the model are the carbon injection and the bag filter; boiler cleaning and fast cooling through
  the window are design measures.
- **Residues:** the FGC residue and the boiler ash carry heavy metals, chlorides and PCDD/F and
  are hazardous waste (underground storage); the bottom ash leaves the quench wet and hot. The
  SNCR's ammonia slip is partly taken up by the CaCl2 of the FGC residue and released again as
  ammonia when the residue is wetted (SRC-1 section 4.5.4.3, cross-media effects): handling and
  storage of the residue need ventilation.

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

Written by `cheme assess lca --write` from the design case (lca/dataset.yaml, per hour of
operation; lca/results.md per kWh). Functional unit and allocation: D-002.
- **Free:** the waste (cut-off, D-002) and the combustion air; the losses (AMBIENT).
- **Linked in the Atlas build (lca/mappings.yaml):** ammonia water to ammonium-hydroxide-1
  `product:AQ`, kg for kg of the 25 wt% solution (issue #595; Tier 1: ammonia-1's anhydrous
  NH3 for the NH3 contained); quicklime to lime-1 (as before); support gas by mass to the shared
  natural-gas entry; process water to the shared water entry.
- **Gaps (reported, not guessed):** activated carbon (no producer, no shared entry); the bottom
  ash, boiler ash and FGC residue treatments (no shared treatment entry yet).
- **Stack dust:** the lumped mineral matter (`emission:ASH`) has no CAS number, so core's own
  LCA cannot characterise it (`missing:` in lca.yaml). The Atlas build links it by a shared
  `biosphere: ASH:` entry to "Particulate Matter, < 2.5 um" (air, unspecified,
  21e46cb8-6233-4c99-bac3-c41d2ab99498), as the Tier 1 dataset did (size ASSUMED below 2.5 um
  after a bag filter). The build reads `pass_through` only for exchanges marked free and
  `biosphere` for the others, so biogas-1's declared zero `ASH` (free) is not affected, as `HCl`
  and `H2` already sit in both lists.
- **Emissions:** the stack gas's components as elementary flows to air, high stack (CO2 fossil,
  CO2 biogenic, CO and CH4 counted fossil, NOx as NO2, N2O, NH3, HCl, SO2, HF, TVOC as NMVOC);
  mercury and PCDD/F as an emission estimate (`stack-traces`: the BAT-AEL midpoints, SRC-1
  Tables 5.7 and 5.8, times 111,995 Nm3/h). HF, Hg and PCDD/F were linked by biosphere3 UUID in
  the Tier 1 dataset; the generated dataset gets flow identities only from core's crosswalk or
  the shared list, so three entries are added to lci/mappings.yaml `biosphere:` with the same
  names and UUIDs (HF, Hg as "Mercury II", PCDD-F as 2,3,7,8-TCDD). The zero-amount solids of the
  stack's template (ORGF, ORGB, CAO, CAOH2, CACL2, CASO4, CAF2, AC) are declared zeros in its
  `pass_through:`, as biogas-1's and bioethanol-1's are.
- **Excluded, declared:** metals other than Hg (their BAT-AELs are sums), bunker and ash-handling
  diffuse emissions, start-up and upsets (emission_exclusions); quench water, boiler water,
  scrap (cut-offs without amounts).
- **Balance:** `cheme assess lca --balance` closes mass and every element (C, H, O, N, S, Cl, F,
  Ca, Si, Ar) to better than 0.001 %; the carbon is 2,440 kg/h fossil and 3,205 kg/h biogenic
  in, the same out (carbon_accounting: the waste 58.5 % biogenic).
- **Screening result** (DESNZ 2026 open factors, climate only, partial): 0.665 kg CO2-eq per kWh
  of electricity with exergy allocation, the direct fossil CO2 dominating; 1.48 unallocated.

## D-012 Tier 1 against Tier 2, and the Tier 1 dataset (2026-12-03)

The Tier 1 dataset `lca/datasets/msw-incineration-grate-chp.yaml` is removed: the Tier 2
dataset replaces it for the same products (the addendum's rule; as vcm-1 and adipic-acid-1
did). Its sources are SRC-1 to SRC-4 here and in process.yaml. Per t of waste:

| | Tier 1 | Tier 2 | why |
|---|---|---|---|
| net electricity, kWh | 262.3 | 312.5 | steam cycle modelled instead of the BAT-AEEL midpoint (81.5 %) and FR53's split |
| net heat, kWh | 1163.2 | 1639.5 | the same, and own heat 163 instead of 505 kWh/t; full district-heating load (D-009) |
| fossil / biogenic CO2, kg | 439.5 / 587.1 | 439.5 / 587.1 | same carbon |
| water vapour, kg | 489.3 | 649.5 | the ammonia water's water (1.7 kg) and the spray water (156 kg) now counted |
| ammonia feed | 0.5625 kg NH3 (ammonia-1) | 2.25 kg of 25 wt% solution (ammonium-hydroxide-1) | issue #595 |
| process water, kg | not counted | 159.0 | slaking and slurry water |
| bottom ash, kg dry | 231.7 | 234.4 | fly ash now split from the residue |
| allocation to electricity | 49 % | 45.1 % | more heat |

The emissions at the BAT-AEL midpoints, the reagents and the residues are the same sourced
values. Issue #595's element-balance figures for the Tier 1 dataset (H 55.022, O 1182.907 kg)
do not apply any more: the balance is now core's over the flowsheet.

## D-013 Benchmarks (2026-12-03)

benchmarks/waste-treatment.yaml binds its four KPIs to the new dataset (`product:ELEC`,
`product:DH`, `emission:CO2` + `emission:CO2B`, `product:BA`, each per `feed:MSW`):
- electricity exported 312.5 kWh/t, **inside** CEWEP's CHP range 7-899 (weighted mean 338);
- heat exported 1639.5 kWh/t, **inside** 4-3267 (weighted mean 938): the design case's full
  district-heating load puts it well above the mean (D-009);
- CO2 1.027 t/t, **inside** the BREF's 0.7-1.7;
- bottom ash 234.4 kg/t, **inside** the BREF's 150-350.
The ranges are wide; "inside" is a weak test (the file's header says so).

## D-014 Consumers (2026-12-03)

A grep of every `processes/*/lca/mappings.yaml` finds no consumer of this entry's products (its
products carry no inventory_key on purpose, process.yaml header). Its own feeds' producers:
ammonium-hydroxide-1 (now linked, its D-010 amended) and lime-1 (linked as before).

## Method and dependency table

| quantity | method | depends on |
|---|---|---|
| S2 | design specification `air` (core ADR 0070) | 7 mol% O2 at the boiler inlet (D-004) |
| S5 to S27 flows and compositions | conversion steps F101, R102, R302, R301 and component separators V101, V102, F301 (core propagate) | the conversions and splits of scripts/balance.py (D-005 to D-007) |
| conversions of the minor reactions, the splits | scripts/balance.py (iterated with the flue-gas volume) | the BAT-AEL midpoints, IPCC factors, BREF residues |
| S21, temperatures of S5, S7, S8, S25, S27, the water-steam streams S30 to S33, Q1 to Q10 | scripts/balance.py (library ADR 0027, 23 values re-checked by scripts/check_balance_scripts.py) | SRC-7, the ASSUMED efficiencies and temperatures (D-008, D-009) |

## Core features used (core 1.13.0)

Lumped model components with nominal formulas; conversion steps with several reactions keyed on
one component; component separators with a specified split; a design specification on a mole
fraction; adiabatic steps declared in process/simulation.yaml; BFD/PFD generation; LCA dataset
with co-product allocation by exergy, carbon accounting, an emission estimate per Nm3 and
declared exclusions and cut-offs; `cheme assess lca --balance`.

## Core limits hit (each a candidate core issue)

- **L-1** No fuel given by its ultimate analysis and heating value: core has no property data
  for a lumped solid (no formation enthalpy, no heat capacity) and formulas take integer atom
  counts only, so the waste is C10000H9462O3676N193S30Cl49F4 and the furnace's heat comes from
  the LHV in scripts/balance.py, not from a conversion duty. Opened ChemE-as-Code/core#413.
- **L-2** No water-steam cycle model: the boiler's water side, the turbine, the condenser and
  the feed pump are pass-through steps whose flows, temperatures and duties come from the
  script on IAPWS-95 (as power-generation-1's L-2). Opened ChemE-as-Code/core#414.
- **L-3** A design specification cannot vary a reaction conversion or a component separator's
  share, nor target a concentration at a reference state (mg/Nm3 dry at 11 % O2): the
  conversions and splits that set the emissions and residues are iterated in the script and
  given as ASSUMED values (related: core#401, varying a recovery share; commented there).

## Open inputs

- The partition of S, Cl and F between the bottom ash and the gas (the raw HF is above SRC-1
  Table 3.6's range, the lime ratio below Table 4.23's, D-007); a measured SNCR ammonia use.
- The annual heat sale of a heat-oriented CHP plant (a summer or part-load case) and the plant's
  real own heat use.
- Measured emissions instead of BAT-AEL midpoints; the bottom ash's unburnt carbon and quench
  water; the dust's size fraction.
- Background entries for activated carbon and the three residue treatments; a process-water
  entry (the shared `water` entry is deionised water, which overstates the slaking and spray
  water slightly).
