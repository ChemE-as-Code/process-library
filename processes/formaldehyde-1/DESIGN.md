# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. The
numbers live in the YAML (`process/*.yaml`, `lca/lca.yaml`); `cheme process streams --md`
prints the stream table. Issue: ChemE-as-Code/process-library#169. Library and core at the start
of this run: library `11d50ef`, `cheme` as installed in this environment (cheme-as-code >= 0.8).

## Source register

BREF, EPA91 and NIST were read for this run in the parts cited. ULL was not read (no access). The
`chemicals` row is two open-source packages queried, not the works behind their values, which
were not read. Facts are restated in our own words; no table, figure or text is reproduced.

| id | source | locator | access, terms | used for |
|---|---|---|---|---|
| BREF | European Commission JRC (2017), *Best Available Techniques (BAT) Reference Document for the Production of Large Volume Organic Chemicals*, EUR 28882 EN, https://eippcb.jrc.ec.europa.eu/sites/default/files/inline-files/JRC109279LvocBref.pdf | ch. 6: s. 6.2.3 pp. 338-339 (metal oxide process); s. 6.3.1.2 Tables 6.6 and 6.7 p. 344; s. 6.3.1.4 Table 6.9 p. 346; s. 6.3.2 p. 346; s. 6.3.3-6.3.4 Table 6.10 p. 347; s. 6.3.5 Table 6.11 p. 348; BAT 45 Table 13.2 p. 607 | open; EU reuse policy (Commission Decision 2011/833/EU), facts cited | route, yield, conversion, off-gas composition, emissions, steam and power ranges, wastes |
| EPA91 | US EPA (1991), *Locating and Estimating Air Emissions from Sources of Formaldehyde (Revised)*, EPA-450/4-91-012, https://www.epa.gov/sites/default/files/2020-11/documents/formaldehyde.pdf | pp. 10 and 17 of the report (PDF pp. 17 and 24): metal oxide process description | US government work, public domain | reactor feed 5-10 vol% methanol, O2 below 10.9 % in the feed, converter about 345 C, yield 91-93 %, product methanol about 0.8 % |
| ULL | Reuss, G. et al., *Formaldehyde*, Ullmann's Encyclopedia of Industrial Chemistry, doi:10.1002/14356007.a11_619 | not read in this run (no access) | licensed | route reference lead only; no value taken |
| NIST | NIST Chemistry WebBook, SRD 69 | water and methanol enthalpy of vaporisation at 298 K; saturated steam at 1500 kPa(a) | US government, facts | liquid-side enthalpies of the balance script |
| chemicals | chemicals 1.5.2 and thermo 0.6.1 packages of core's environment (open-source, MIT; the versions core pins), through `cheme chemistry thermo`. Gas formation enthalpies from chemicals' Active Thermochemical Tables data (`ATCT_G`, all components). Standard entropies from its packaged CRC Handbook table (`CRC`, all components); the CRC Handbook of Chemistry and Physics is a licensed book, not read here. Ideal-gas cp from chemicals' Poling polynomials (`Poling`: methanol, N2, Ar, CO, CO2, DME; Poling, Prausnitz and O'Connell, The Properties of Gases and Liquids, 5th ed., a licensed book, not read here), or fitted by core to thermo's `HEOS_FIT` correlation (O2, water: thermo's fits to the CoolProp reference equations of state) or to thermo's `TRCIG` correlation (formaldehyde: TRC ideal-gas coefficients). Critical constants from chemicals' `HEOS` data (the CoolProp reference equations of state; all but formaldehyde) and `PSRK` table (formaldehyde; Horstmann et al. 2005, the PSRK revision as chemicals cites it). The ATcT, CoolProp, TRC and PSRK works behind these values were not read either. | printed per component in `process/materials.yaml` (source fields name the method) | open-source packages queried; single values, facts only; not open data (library ADR 0037) | ideal-gas enthalpies, reaction heats, critical constants |

## D-001 Route and boundary: metal oxide (Formox type) process, methanol as boundary feed (2026-10-28)
Decision: Formaldehyde by partial oxidation of methanol with excess air over an iron
molybdate catalyst, with off-gas recycle, absorption in water to formalin and catalytic
oxidation of the vent (ECS), as the case notes of the run ask. Gate-to-gate boundary: methanol,
air and process water in; formalin, treated off-gas, exported steam and the heat to cooling water
out; electricity in. Methanol is a boundary feed; in this library it is made by
`processes/methanol-1` (Grade AA), whose LCI dataset the library build links since #309 (D-013). Product storage, ion exchange
(formic acid removal), boiler feed water preparation, the cooling tower and the tank farm are
outside the boundary.
Reason: the metal oxide route reaches a higher yield than the silver route (BREF s. 6.3.3,
Table 6.10: 91-94 % against 87-90 %) and needs no methanol distillation, because conversion is
above 99 % (BREF s. 6.2.3; EPA91 p. 10). It runs lean, below the lower explosion limit, so no
start-up venting (BREF s. 6.2.4.1; EPA91 p. 17).
Rejected: the silver catalyst routes (high and partial conversion), which run rich above the
upper explosion limit with an H2-containing off-gas burned for energy (BREF s. 6.2.2); their
selectivity data are not mixed into this model (issue note).
Assumptions: one reactor line; the BREF also names a turbocharger on the air as an energy
option (s. 6.3.4), left out.

## D-002 Capacity and product (2026-10-28)
Decision: 20 t/h formalin at 50.0 wt% HCHO (10 t/h HCHO, 80 000 t/a at 8000 h/a), methanol in
the product as it follows from the conversion (0.28 wt%), delivered at 333 K to heated tanks.
Reason: the BREF gives 37-60 wt% as the product range of the oxide process and 0.2-0.3 wt%
methanol as attainable (s. 6.2.3); 50 wt% sits in the 37-55 wt% range of the case notes and is
a common resin-grade strength. Strong formalin is kept warm against paraformaldehyde
precipitation (EPA91 p. 18: heated storage, about 54 C bulk temperature in its example). The
capacity is ASSUMED, a large single line; at this size two reactors in parallel are likely
(open input).
Rejected: 37 wt% (more water to carry; can be made by dilution downstream).
Assumptions: formalin represented as HCHO + CH3OH + H2O on the monomer basis; methylene glycol
and oligomers and formic acid (EPA91: 0.005 % in the absorber product, removed by ion exchange)
are not modelled.

## D-003 Methanol feed (2026-10-28)
Decision: pure methanol at 298 K and 400 kPa(a) from the tank farm.
Reason: Grade AA (water at most 0.1 wt%) as methanol-1 makes it; the BREF reports operators
using 97-99.9 vol% methanol, above 99 % preferred (s. 6.3.3). The water is neglected (< 12 kg/h).

## D-004 Reaction set and reactor model: sourced selectivity model, not kinetics (2026-10-28)
Decision: three reactions on the Fe-Mo catalyst: FORMOX (methanol to formaldehyde), HCHO_OX
(over-oxidation of formaldehyde to CO) and DME_FORM (dimethyl ether). R101 is a conversion
reactor with a per-pass methanol conversion and molar selectivities to HCHO, CO and DME
(`process/flowsheet.yaml`), derived in `scripts/formox_balance.py` from three plant targets:
- yield to formaldehyde in the product 93.0 % of the methanol fed: the BREF gives 91-94 % with
  1135-1151 kg methanol per t HCHO (Table 6.10); 93 % means 1147 kg/t, inside that range.
  EPA91 gives 91-93 % (p. 17); the BREF text of s. 6.2.3 gives 88-91 % of theoretical: the
  newer industry-amended Table 6.10 is used and the lower figure kept as a sensitivity;
- plant methanol conversion 99.3 % (BREF s. 6.2.3: above 99 mol%);
- DME 1.0 kmol/h ASSUMED, which gives about 2000 mg/Nm3 in the absorber off-gas (BREF
  Table 6.6: 6-10 000 mg/Nm3, DME the largest share of the TVOC).
The rest of the converted methanol becomes CO (5.7 % of the converted methanol). CO2 from the
reactor and formic acid are neglected.
Reason: the BREF names DME, CO and formic acid as the by-products (s. 6.2.3) and over-oxidation
to CO and CO2 as the main yield loss (s. 6.3.4). No open kinetics were taken; the selectivity
model is a labelled plant-level model and reproduces the open ranges.
Rejected: an equilibrium model (all reactions are far from equilibrium, `cheme process
reactors` ln(Q/K) of -37 for FORMOX) and invented kinetics.
Assumptions: the heat of FORMOX from the components' formation data is -150.3 kJ/mol at 298 K
(-148.7 kJ/mol at the reactor, `cheme process reactors`); the BREF quotes -159 kJ/mol
(s. 6.2.3). The formation data are used; the difference (6 %) is within the concept accuracy.
Note: BREF Table 6.6 lists 4 % CO2 in the absorber off-gas of older plants; at 93 % yield the
carbon not in the product cannot make more than about 2 % in the vent after full oxidation, so
that row is not consistent with Table 6.10 and is not used.

## D-005 Gas loop: reactor feed, recycle, temperatures and pressures (2026-10-28)
Decision: reactor inlet 8.5 mol% methanol and absorber off-gas 6.0 mol% O2; these fix the fresh
air (1200.7 kmol/h dry) and the recycle (71.2 % of the off-gas). The reactor inlet then holds
9.7 mol% O2. Blower 100.5 -> 150 kPa(a); reactor inlet 145, outlet 128, absorber inlet 124, top
112 kPa(a). Reactor outlet 553.15 K; the methanol is vaporised and the feed heated to 399 K
against the reaction gas (E-101), which leaves for the absorber at 403.15 K. Humid air: 1.0 mol%
water; the 0.04 % CO2 of air is neglected (0.48 kmol/h, about 2 % of the 23.3 kmol/h stack
CO2).
Reason: EPA91 gives 5-10 vol% methanol in the feed and O2 below 10.9 % in the feed so that the
methanol stays below the lower explosion limit (pp. 10, 17); the BREF gives 5-7 % O2 in the
absorber off-gas (Table 6.6), atmospheric pressure and 270-430 C on the catalyst (s. 6.2.3), and
names the reaction gas as the usual heat source of the vaporiser (s. 6.2.3). The result,
2414 Nm3 vent gas per t HCHO, is just above the upper end of the BREF's 2300-2400 Nm3/t
(Table 6.6, 0.6 % over), an independent check.
Rejected: steam-heated vaporisation (would import LP steam).
Assumptions: the feed enters the tubes at 399 K, below the catalyst window (543-703 K): it is
heated to reaction temperature on the hot oil in the inert-ring section at the tube inlet
(BREF s. 6.2.3). `cheme validate` warns (`cheme.process-catalyst`) on S6; the warning is accepted
for this reason, not silenced. Pressures and temperatures are ASSUMED.

## D-006 Absorber and its balance (2026-10-28)
Decision: the absorber outlets are set by the balance script: off-gas at 303.15 K / 112 kPa(a),
saturated with water (Antoine, pure water: 3.8 mol%), with 300 mg/Nm3 formaldehyde and
1000 mg/Nm3 methanol (BREF Table 6.6: 150-700 and 500-2000 mg/Nm3); no N2, O2, Ar, CO or DME
dissolves; the formalin leaves at 333.15 K; the process water closes the water balance for
50 wt% (3.71 t/h). The cooling duty (13.1 MW) is the enthalpy balance with ideal-gas enthalpies
for the gas, the vaporisation enthalpies of water (44.0 kJ/mol) and methanol (37.4 kJ/mol) at
298 K (NIST), an ASSUMED heat of solution of gaseous formaldehyde in water of 62 kJ/mol and an
ASSUMED liquid heat capacity of 3.3 kJ/(kg K).
Reason: no property method of core covers formaldehyde in water (chemical solution as methylene
glycol and oligomers), so the absorber cannot be simulated (D-009). The heat of solution is the
largest single term (about 5.7 MW). A web search (2026-10-28) found the same figure, about
-62 kJ/mol and nearly independent of concentration, attributed to the Ullmann chapter (ULL,
section on aqueous solutions); the publisher version was not read, so the value stays
ASSUMED until it is checked there or in another primary source. Open dilute-limit reference
(added 2026-12-18, #1907 review): Sander (2023), Compilation of Henry's law constants v5.0.0,
Atmos. Chem. Phys. 23, 10901-12440, doi:10.5194/acp-23-10901-2023 (CC BY 4.0;
henrys-law.org, CAS 50-00-0), gives the effective temperature dependence of formaldehyde,
hydration included, as 6800-7200 K (7100 K recommended), i.e. 56.5-59.9 kJ/mol at infinite
dilution; 62 kJ/mol lies 4-10 % above it, plausibly because 50 wt% formalin is not dilute. The
integral heat at 50 wt% is not sourced; at 59 kJ/mol the cooling duty would fall by about 0.3 MW.
Assumptions: rinse and ion-exchange regeneration waters (BREF s. 6.3.2: discontinuous) are not
in the design case.

## D-007 Utilities, machines and steam level (2026-10-28)
Decision: electric drives; blower isentropic efficiency 0.75 and motor 0.95 (1.61 MW electric);
pumps 80 kW ASSUMED lump. Reactor heat goes through a boiling hot-oil loop (natural
circulation, no pump counted) to a steam generator; steam is raised at 1500 kPa(a) (saturation
471.4 K) and exported, with the ECS steam. Cooling water 298/308 K.
Reason: electricity of the oxide process is 80-190 kWh/t HCHO (BREF Table 6.10); the design
gives 169 kWh/t, inside it. Net steam export of the oxide process is about 2.0 t/t HCHO
(Table 6.10); the design's 11.2 MW of steam duty is about 1.7 t/t at about 2350 kJ/kg
(BFW at 378 K to saturated steam at 1500 kPa(a)), plausible since the vaporiser uses process
heat and the ECS heat is small at 93 % yield.
Assumptions: steam level, efficiencies and the pump lump ASSUMED; hot-oil and steam-system
losses neglected.

## D-008 Emission control system (2026-10-28)
Decision: the vent (28.8 % of the off-gas) is oxidised over a noble-metal catalyst with steam
recovery. CO 99.8 %, HCHO and methanol 99.5 %, DME 99.0 % converted (ASSUMED); preheater,
oxidiser and steam generator lumped in R301, stack at 423.15 K.
Reason: BAT 45 (b) for the oxide process is a catalytic oxidiser with energy recovery (BREF
13.5.1). The result is HCHO 1.5 mg/Nm3 (BAT-AEL 2-5), TVOC about 13 mg C/Nm3 (BAT-AEL
< 5-30) and CO 48 mg/Nm3 (plants report 1-250 mg/Nm3, Table 6.7).
Assumptions: NOx formed in the oxidiser (Table 6.7: < 10 to 250 mg/Nm3 where reported) is not
in the flowsheet (no nitrogen chemistry); it is listed as an open emission in the LCI (D-010).

## D-009 Property methods and energy closure (2026-10-28)
Decision: no property package is set. `cheme process props --coverage` covers no stream (O2,
water, methanol and formaldehyde are outside both packaged property packages), and `cheme
process methods` lists no qualified activity-coefficient or chemical-solution model for
formaldehyde-water-methanol. The energy balances are therefore not evaluable in core (`cheme
process energy`); the reactor duties are (ideal gas, from the formation data) and match the
script.
Gated step: an energy-closed, simulated absorber and gas loop needs a qualified model for
aqueous formaldehyde (chemical theory of methylene glycol and poly(oxymethylene) glycols, or a
qualified NRTL/UNIFAC with formaldehyde) and an ideal-gas or EOS package for the
N2/O2/H2O/CH3OH/HCHO/CO/DME gas: core's polar / activity-coefficient benchmark and
whole-flowsheet energy basis; core's electrolyte speciation does not apply, formalin is
not an electrolyte.

## D-010 Preliminary gate-to-gate LCI (2026-10-28)
Decision: functional unit 1 kg formalin 50 wt% at the gate (0.5 kg HCHO); every foreground
exchange from the balanced flowsheet (`lca/lca.yaml`, written by `cheme assess lca --inventory
--write` to `lca/inventory.csv`, `dataset.yaml`, `gaps.csv`); no background linked: every
input, the heat to cooling water and the exported steam are declared `missing:` with the
activity each should connect to. The exported steam is a co-product; its credit or allocation
was left open (cheme's default put 100 % on the formalin, the only material product) until D-012
allocated by exergy. Catalysts, oil and filters are consumables from the BREF waste
rates; NOx from the ECS is an emission estimate; fugitives, storage and wastewater are
excluded with their reasons; paraformaldehyde residue is cut off (7 g/t formalin).
Reason: the run's scope (preliminary inventory, backgrounds as gaps, ADR 0022). The steam
export (terminal `MPS`, exchange `product:MPS`) is also left open in the library's Atlas build:
`lca/mappings.yaml` has no override and the steam row of `process.yaml` chemistry has no
`inventory_key`, so the build reported the export as a gap (until D-012). An earlier override mapped it to the
library's `steam-heat` entry; a positive technosphere exchange is a consumption, so that booked
the exported steam as 2.02 MJ of steam heat bought in per kg formalin (the `steam-heat` cases of
hda-1, nitric-acid-1, chlor-alkali-1 and soda-ash-1 are steam inputs, not exports). The terminal
was called `STEAM` before; that key resolved to the registry slug `steam`, counted in kg, and the
build stopped on the kWh/kg unit mismatch, hence the new name (2026-11-19, audit fix).

### LCI result (per kg formalin 50 wt%, design case, unallocated)

Since D-012 `lca/inventory.csv` gives the formalin 92.7 % of these inputs and emissions (methanol
0.532 kg, fossil CO2 0.0474 kg); the table keeps the unallocated amounts of the flowsheet.


| exchange | amount | provenance |
|---|---|---|
| methanol in (feed:MEOH) | 0.57373 kg | S4, assumed (yield 93 %, BREF Table 6.10) |
| air in (feed:AIR, free) | 1.74955 kg | S1 |
| demineralised water in (feed:PW) | 0.18555 kg | S9 |
| electricity in (feed:POWER) | 0.084495 kWh | Q1 + Q2 |
| Fe-Mo catalyst / ECS catalyst / oil and filters | 3.0e-5 / 7.5e-6 / 3.0e-5 kg | BREF Table 6.11 |
| MP steam exported (product:MPS, co-product) | 0.561275 kWh (2.02 MJ) | Q3 + Q4 |
| heat to cooling water (product:CW) | 0.65496 kWh (2.36 MJ) | Q5 |
| stack gas (product:STACK) | 1.50884 kg | S13 |
| of which CO2 (fossil) | 0.0511593 kg | S13 (cheme, R301) |
| CO / DME / methanol / formaldehyde | 5.69e-5 / 2.30e-5 / 6.04e-6 / 1.81e-6 kg | S13 |
| NOx as NO2 (estimate) | 1.20e-5 kg | 10 mg/Nm3, BREF Table 6.7 |

Per t of 100 % HCHO this is 1147 kg methanol (BREF Table 6.10: 1135-1151), 169 kWh
electricity (80-190), 4.04 GJ steam export (about 1.7 t; BREF about 2.0 t), 4.7 GJ to cooling
water and 102 kg fossil CO2 at the stack.

Checks: the inventory's mass closes (in 2.50883 kg = air + methanol + water; out 2.50884 kg =
formalin + stack gas, the same as the flowsheet boundary) and its carbon closes (4301.3 kg C/h
fossil in = 4021.3 in the formalin + 280.0 at the stack, `cheme assess lca --balance`). The
element balance is reported "not assessable" only because the consumables carry no
composition, which this cheme version (0.8.0) cannot take on a consumable. The "energy closure
75.9 %" of `--balance` counts only utilities and excludes the chemical energy of the methanol
and the formalin: it is not an energy balance of the plant.
Before D-012 (2026-12-13), the partial screening had 14 gaps (9 exchanges without a
background, 5 emissions outside the climate method). The unallocated 0.051 kg CO2-eq covered only the
direct fossil CO2 of the stack: no footprint is claimed. The library LCI build
(`scripts/build_lci.py` into a scratch folder, library at the 2026-11-19 audit fix) lists 6 gaps
for this process and no error: methanol (feed:MEOH), the exported steam (product:MPS), the two
catalysts, the oil and filters and their disposal. The emissions now link to the library's
biosphere identities; the 8 gaps of 2026-10-28 counted the emissions without one and booked the
steam on the override.

## Open inputs and gated steps

- **Energy closure in core** (gated): no property package for the O2-containing
  gas with water and organics or for aqueous formaldehyde (D-009); the duties rest on the
  script's ideal-gas enthalpies and the ASSUMED heat of solution.
- **Heat of solution of formaldehyde in water** (open input, D-006): the dilute-limit value
  is now cited (Sander 2023, 56.5-59.9 kJ/mol); the integral heat at 50 wt% (largest term of the
  cooling duty) is still to be sourced.
- **Yield and by-product split** (open input, D-004): a plant- or licensor-specific yield and
  CO/CO2/DME split; the BREF text range 88-91 % against the table's 91-94 % is the main
  sensitivity of the methanol use (+2 to +6 %).
- **Reactor design** (out of scope): no kinetics, catalyst volume or tube count; number of
  reactors at this capacity.
- **NOx, fugitives, storage**: NOx is a two-plant estimate; fugitives need the P&ID take-off.
- **Registry** (one consolidated library PR): `chemicals/chemicals.yaml` lacks `formaldehyde`
  (CAS 50-00-0) with a `formalin` grade (50 wt%, as made here), `methanol` (67-56-1),
  `carbon-monoxide` (630-08-0) and `dimethyl-ether` (115-10-6). The Atlas links of methanol
  (to methanol-1), the catalysts, the oil and filters and their disposal are in
  `lca/mappings.yaml` since #309 (D-013).
- **Allocation of the steam export**: settled by exergy (D-012); a substitution credit or
  economic allocation stays a scenario.

## D-011 Lists (2026-10-28)
Decision: equipment and line lists hold the items of the PFD; design pressure 3.5 barg for the
gas loop and 15 barg for the steam sides, design temperatures operating + 25 K; line sizes from
20 m/s gas and 1.5 m/s liquid velocity. All ASSUMED concept values.

## D-012 Exergy allocation between the formalin and the exported MP steam (2026-12-13)
Context: the library's system model treats exported steam as a co-product, allocated by energy
or exergy and never credited (docs/system-model.md section 2); library ADR 0056 settles it as
exergy, so the 2.02 MJ of MP steam per kg formalin no longer leaves without a burden.
Decision: `lca/lca.yaml` allocates by exergy between FORMALIN and MPS. The formalin's standard
chemical exergy, 9166 kJ/kg, is computed from its composition: formaldehyde and methanol on the
ideal-gas basis (formation enthalpy and absolute entropy from the chemicals package 1.5.2, element
exergies of Szargut, Morris and Steward 1988, model II, 298.15 K), the water as liquid (50 kJ/kg);
the Gibbs energy of solution of the formaldehyde is not counted. The steam's exergy per kWh is
the Carnot factor at the mean temperature of raising steam from feed water (D-014). Shares:
formalin 92.7 %, MP steam 7.3 %; fossil CO2
0.047 kg per kg formalin (lca/results.md). The library build uses the same method (rule
physical-exergy); the steam row in process.yaml keeps no `inventory_key`, so it does not become an
Atlas supplier of `steam` to other plants.
Rejected: energy allocation (it weighs heat like the formalin's chemical energy and would give the
steam 21 %); 100 % to the formalin (a burden-free export, against the system model); a
substitution credit (the cut-off model gives none).

## D-013 Product grade by mass; methanol link text brought up to date (2026-12-17)
Context: the Port of Rotterdam comparison (issue #1897, tracker #1887) found two defects in the
published dataset. (1) The `product:FORMALIN` state gave `purity: 0.62245, basis: mole,
component: H2O`: cheme reads a product's purity off the largest fraction of its stream, and on a
mole basis the formalin's largest fraction is water (HCHO 0.376, H2O 0.622 mol/mol). (2) The
`feed:MEOH` text in `lca/lca.yaml` (and so in the generated dataset, inventory, gaps and results)
still said "methanol-1 has no dataset yet", and the `lca/mappings.yaml` header still said "There is
no override", although `lca/mappings.yaml` links `feed:MEOH` to methanol-1's `product:MEOH` since
the #309 wave (2026-12-13).
Decision: stream S14 (formalin) carries its composition as mass fractions (HCHO 0.500, CH3OH
0.0028, H2O 0.4972), the basis of its grade (50 wt% HCHO, D-002); `scripts/formox_balance.py`
reports S14 by mass for the balance-output check. The dataset now records `purity: 0.5, basis:
mass, component: HCHO`. The same composition, so no inventory amount, allocation share or result
changes (lca/results.md: 0.0474 kg fossil CO2 per kg formalin, exergy-allocated, before and
after). The `feed:MEOH` text
says that the library's Atlas build links methanol-1 and that this project's own assessment,
without a Brightway background, keeps it as a gap; the mappings header lists the overrides it has.
D-001 and the open-inputs list no longer call the methanol link missing.
Rejected: leaving the mole basis and dropping the state's purity (core derives it from the stream,
with no per-product override); stating the purity in the design basis only (not what the dataset
reads).
Revised 2026-12-27 (library #1782): the iron of the Fe-Mo catalyst's proxy (iron-molybdate-catalyst)
is counted as Fe2O3, 0.143 kg per kg of catalyst at the ASSUMED 10 wt% Fe, by the library's open red
iron oxide pigment; before, as iron ore. The link itself (consumable:femo-catalyst) is unchanged.

## D-014 Feed water for steam exergy (2026-12-23)

D-007 uses 378 K boiler feed water to convert the steam duty to mass. We retain that design
assumption. Set the steam utility's `return_temperature` explicitly so the allocation basis
survives changes to defaults. The supply-temperature Carnot factor overstates the value of the
heat absorbed below saturation. Keep exergy allocation and the existing steam duty.

At 1500 kPa(a), core gives Tm = Δh/Δs = 462.43 K and 1278.94 kJ/kWh (`lca/dataset.yaml`).
Independent check with CoolProp (Water, liquid feed to saturated vapour at that pressure) gives
Δh = 2350.295 kJ/kg and Δs = 5.082430 kJ/(kg K), hence Tm = 462.44 K and 3600 × (1 − 298.15
K/Tm) = 1278.94 kJ/kWh. Both agree within 0.5 %.

The previous prose gave 92.5 % to formalin and 7.5 % to steam. The generated shares remain 92.7
% and 7.3 % before and after the explicit feed temperature (one decimal place).
