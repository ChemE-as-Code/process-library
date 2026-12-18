# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. The
numbers live in the YAML (`process/*.yaml`, `lca/lca.yaml`); `cheme process streams --md`
prints the stream table. Issue: ChemE-as-Code/process-library#1907 (tracker #1887). Core:
cheme-as-code 1.17 (`b20bbcc`).

## Source register

Every source below was read for this run in the parts cited. Facts are restated in our own
words; no table, figure or text is reproduced. No encyclopedia (Ullmann's, Kirk-Othmer) and no
licensed database was used.

| id | source | locator | access, terms | used for |
|---|---|---|---|---|
| BREF | European Commission JRC (2017), *Best Available Techniques (BAT) Reference Document for the Production of Large Volume Organic Chemicals*, EUR 28882 EN, https://eippcb.jrc.ec.europa.eu/reference/production-large-volume-organic-chemicals-0 | ch. 6: s. 6.2.1 and Table 6.2 (process options, route split, conditions, yields); s. 6.2.2.1 (silver process description, high conversion); s. 6.2.2.2 (partial conversion); s. 6.3.1.1 Tables 6.3 to 6.5 (off-gas and oxidiser emissions); Table 6.9; s. 6.3.2; s. 6.3.3-6.3.4 Table 6.10; s. 6.3.5 Table 6.11; s. 6.4.1.1.1 (thermal oxidation 99.8 %); BAT 45 | open; EU reuse policy (Commission Decision 2011/833/EU), facts cited | route, conditions, yield and conversion ranges, off-gas, emissions, energy and waste ranges, route shares |
| PAT | US 4,072,717 A (BASF AG), *Manufacture of formaldehyde*, granted 1978-02-07, https://patents.google.com/patent/US4072717A/en | claims; description (feed, bed, quench); Example 1 | public patent document, facts cited | feed water and air ratios, temperature, bed, yield (89.88 % of theory on methanol converted; 5.218 t/h HCHO from 6.28 t/h methanol fed = 88.7 % on methanol fed), conversion 98.6 %, product 50.4 wt%, off-gas CO/CO2 |
| ROT | Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024), *Representative model of the Port of Rotterdam input data*, 4TU.ResearchData, doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545 (paper doi:10.1007/s43615-024-00410-5) | node M7 (formaldehyde): FS-CH3OH, FS-AIR-1, FS-AIR-2, WS-FG, product streams, energy fields (LLPS, MPS, HPS, electricity) | CC BY 4.0, attribution in NOTICE.md; individual values only | capacity, hours, process-air humidity and temperature (FS-AIR-1), combustion-air temperature (FS-AIR-2, given dry), flue O2 and temperature, cross-checks |
| NIST | NIST Chemistry WebBook, SRD 69 | water and methanol enthalpy of vaporisation at 298 K; saturated steam at 350, 1000 and 4000 kPa(a) | US government, facts | liquid-side enthalpies, steam levels |
| chemicals | chemicals 1.5.2 and thermo 0.6.1 packages of core's environment (open-source, MIT), through `cheme chemistry thermo`, as in formaldehyde-1's register (same components, plus H2 with the same methods) | printed per component in `process/materials.yaml` | open-source packages queried; single values (library ADR 0037) | ideal-gas enthalpies, reaction heats |
| HLC | Sander, R. (2023), *Compilation of Henry's law constants (version 5.0.0) for water as solvent*, Atmos. Chem. Phys. 23, 10901-12440, doi:10.5194/acp-23-10901-2023; online at https://www.henrys-law.org (CAS 50-00-0) | formaldehyde: temperature dependence d ln H/d(1/T) 7100 K (Burkholder et al. 2015/2019, Sander et al. 2006/2011) and 6800 K (Staudinger and Roberts; Warneck and Williams), effective values that include hydration | CC BY 4.0 (the paper), facts cited | dilute-limit check of the ASSUMED heat of solution (D-006) |
| SZ | Szargut, J., Morris, D. R., Steward, F. R. (1988), standard element exergies, reference environment model II, as formaldehyde-1 D-012 uses them | C, H2, O2 element exergies | facts | formalin exergy for the allocation |

## D-001 Route and boundary: high-conversion silver process, single pass (2026-12-17)
Decision: Formaldehyde by oxidative dehydrogenation of methanol over a thin silver bed with a
methanol-rich methanol/air/steam feed (water ballast process, BASF type), as issue #1907 asks.
The gas is quenched in a waste-heat boiler under the bed, absorbed in water to 50 wt% formalin,
and the absorber off-gas is burnt in a thermal oxidiser with an HP steam boiler (BAT 45 c).
Gate-to-gate boundary: methanol, air, process water, LP steam and power in; formalin, flue gas,
MP and HP steam and the heat to cooling water out. Methanol is a boundary feed made in this
library by `processes/methanol-1`. Tank farm, ion exchange of the product, boiler feed water
preparation and the cooling tower are outside the boundary.
Reason: high conversion dominates new silver units and needs no methanol recovery column (BREF
s. 6.2.1); the patent gives a complete, consistent example of this variant (PAT Example 1).
Rejected: the partial-conversion variant with a methanol recovery column (BREF s. 6.2.2.2:
about 80 % conversion, vacuum distillation, product about 62 % HCHO; Table 6.10: net steam
export only 0.4-1.2 t/t). The issue names the column as optional; it is a scenario for a later
run, not modelled. Off-gas recycle to the reactor (PAT Example 1 recycles off-gas): rejected
for the base case because the Rotterdam node does not show it and it needs a recycle tear
without a yield gain that the open sources quantify. Off-gas use in gas engines (BREF Table
6.5): an alternative to the oxidiser, not chosen.
Assumptions: one reactor line; the bed diameter from the patent's loading, 1.8-3.1 m, is at or
below the BREF's remark that new reactors are typically above 3 m (s. 6.2.2.1); not sized further.

## D-002 Capacity and product (2026-12-17)
Decision: 6.25 t/h HCHO (100 %) = 50 kt/a at 8000 h/a, delivered as 12.5 t/h formalin 50 wt%.
Reason: ROT node M7 makes 135 kt/a of 37 wt% formalin (104 kt/a to a consumer plus 31 kt/a sold),
i.e. 49.95 kt/a HCHO, at 8000 h/a (checked from the node's mole and mass rates). The HCHO rate
is kept; the product strength is not (deviation below).
Deviation from ROT: 50 wt% instead of 37 wt%. formaldehyde-1 and the patent make 50 wt%, and the
formaldehyde market (markets/formaldehyde.yaml) mixes both suppliers kg for kg of solution, so
the two entries must deliver the same product. 37 % formalin would be a dilution outside the
boundary.
Assumptions: product temperature 333 K against paraformaldehyde (as formaldehyde-1); formic
acid and methyl formate not modelled.

## D-003 Feeds: methanol and steam ballast (2026-12-17)
Decision: methanol Grade AA as pure CH3OH (ROT M7: 99.85 wt%; BREF s. 6.2.1: 99.5-99.9 %);
demineralised water to the vaporiser at 0.25 kg per kg methanol (PAT Example 1: 1.57 steam per
6.28 methanol, inside the patent's 0.2-0.7 mol/mol; here 0.44 mol/mol). The vaporiser column and
its heaters are lumped into the junction M101 and the steam heater E101.
Reason: the patent's ratio is a sourced, consistent operating point. The BREF's "about 60 %
methanol" in the vaporiser feed includes recycled formaldehyde/water: as fresh water it would
need more water than a 50 wt% product can hold (checked by hand: the absorber water would turn
negative), so it is not used.
Rejected: recycling a methanol/formaldehyde/water stream from the absorber to the vaporiser
(BREF s. 6.2.2.1): needs a tear stream and VLE that core cannot qualify (D-009).

## D-004 Reaction set and reactor model: sourced selectivity model, adiabatic bed (2026-12-17)
Decision: four reactions on the silver bed R101: dehydrogenation (DEHYD), hydrogen combustion
(H2_OX), formaldehyde decomposition to CO and H2 (HCHO_DEC) and total oxidation of methanol to
CO2 (MEOH_COMB) (BREF s. 6.2.2.1 and Table 6.2). R101 is a selectivity model (`cheme process
propagate` computes its outlet) with: plant yield 0.887 HCHO per methanol fed and conversion
0.986 (PAT Example 1 at steady state: 5.218 t/h HCHO from 6.28 t/h methanol = 0.887 mol/mol on
methanol fed; the patent's "89.88 % of theory" is the yield on methanol converted, 0.887/0.986,
as its Examples 2 and 3 confirm; BREF Table 6.2: 89.5-90.5 % and 97.5-99.5 %, Table 6.10: 87-90 %
and 1185-1226 kg/t, bases not stated); carbon lost split CO/CO2 = 0.5/4.4 (PAT Example 1 off-gas); the dry
air rate that keeps the adiabatic bed at 953.15 K (680 C, BREF s. 6.2.2.1: 650-700 C) found by
`scripts/silver_balance.py`, with an O2 slip of 0.05 % of the O2 fed (ASSUMED: the BREF names no
O2 in the off-gas). The H2 selectivity follows from the O2 the bed consumes. The HCHO make
includes the 300 mg/Nm3 lost with the off-gas, so the product holds exactly 88.7 % of the
methanol fed (selectivity to HCHO 0.900 per methanol converted).
PAT Example 1 itself runs at about 0.54 mol O2 per mol methanol (14.6 parts air to 6.28 parts
methanol by weight), with recycled off-gas as thermal ballast. Without that recycle (D-001) the
adiabatic bed allows less air, so the example's selectivities, CO/CO2 split and off-gas CO2 are
carried over to the lower air rate as an assumption (ASSUMED); the off-gas H2 shows the difference
(23 vol% here against the example's 17.7 vol%).
Result: O2/methanol 0.353 mol/mol (PAT: 0.3-0.8, preferred 0.4-0.6; ROT M7 process air: 0.392);
off-gas 23.0 vol% H2 and 4.4 vol% CO2 (BREF Table 6.3: 18-27 % and 4 %; PAT Example 1: CO2
4.4 vol%); 1204 kg methanol per t HCHO (PAT Example 1: 6.28/5.218 = 1204 kg/t).
Heat of the bed reactions: from the ATcT formation data of process/materials.yaml, DEHYD is
+91.5 kJ/mol at 298 K (about +98 kJ/mol at 953 K), above the BREF's +84 kJ/mol, which rests on
older formaldehyde formation data; with the ATcT basis the bed needs about 4 % more air than with
the BREF figure.
Rejected: kinetics (no open rate set for silver read); an equilibrium reactor (the yield is set
by the selectivity, not by equilibrium).
Assumptions: inlet 378.15 K (superheated, ASSUMED); the catalyst window warning for the cold
inlet is accepted in checks/checks.yaml (the bed lights the feed within its first layers);
process/simulation.yaml declares R101 adiabatic. The bed loading check (equipment list) uses the
patent's 1-3 t methanol per m2 and h.

## D-005 Air, pressures and temperatures (2026-12-17)
Decision: process air at 293.15 K with 0.44 mol% water (ROT M7 FS-AIR-1); combustion air at
293.15 K (ROT M7 FS-AIR-2, which M7 gives dry) with the process air's 0.44 mol% water (ASSUMED);
dry air
N2/O2/Ar 78.084/20.946/0.934 (CO2 neglected). Blower discharge 155 kPa(a) (PAT: 1.2-1.55 bar),
reactor 150 -> 140 kPa(a), absorber gas inlet 135 kPa(a), off-gas 115 kPa(a); ASSUMED.
Reason: the Rotterdam node gives the air condition; the pressures are a plausible pressure
drop chain for a near-atmospheric plant.

## D-006 Quench, absorber and the balance script (2026-12-17)
Decision: E-102 cools the reaction gas from 953 to 473 K (MP steam saturation + 20 K, ASSUMED)
and raises MP steam. C-201 (gas cooler, absorption stages and pump-around coolers lumped) takes
the gas to 313 K off-gas, saturated with water, holding 300 mg/Nm3 HCHO and 1500 mg/Nm3 methanol
(BREF Table 6.3: 25-1000 and 300-5000 mg/Nm3; ASSUMED within). The absorber water closes the
balance for 50 wt% product. All liquid-side heats are in `scripts/silver_balance.py`: methanol
and water enter liquid at 298 K (NIST vaporisation enthalpies), formaldehyde dissolves with an
ASSUMED heat of solution of 62 kJ/mol (as formaldehyde-1), product cp 3.3 kJ/(kg K) ASSUMED.
The open reference is the dilute limit only: the effective Henry's-law temperature dependence of
formaldehyde, hydration included, is 6800-7200 K (HLC; 7100 K recommended), i.e. 56.5-59.9
kJ/mol at infinite dilution. 62 kJ/mol is kept, 4-10 % above that bracket, because 50 wt%
formalin (methylene glycol oligomers) is not infinitely dilute and the compilation notes that
the effective constant rises with concentration; the integral heat at 50 wt% is not sourced.
The heat of solution is about 3.6 MW of C-201's 7.3 MW duty; at 59 kJ/mol it would be 3.4 MW.
Result: product methanol 0.71 wt% (PAT Example 1: 0.85 wt%; BREF: up to 3 wt%), off-gas 1711
Nm3/t HCHO (BREF Table 6.3: 1500-1700; 0.7 % above the range's top, not tuned), off-gas heating
value 2580 kJ/Nm3 (BREF s. 6.4.1.1.1: about 2200 kJ/Nm3), absorber water 2.20 t/h.

## D-007 Utilities, machines and steam levels (2026-12-17)
Decision: LP steam 350 kPa(a) imported for vaporisation and superheating (E-101, 4.2 MW); MP
steam 1000 kPa(a) raised in E-102 (4.6 MW); HP steam 4000 kPa(a) raised in the oxidiser boiler
(6.7 MW); cooling water 298/308 K; electric drives. Blower and fan at isentropic efficiency 0.75
and motor 0.95; a pumps lump of 80 kW (vaporiser circulation, absorber pump-arounds, water and
product pumps). All levels and efficiencies ASSUMED.
Reason: ROT M7 imports LP steam (net 72 TJ/a) and exports MP and HP steam, which the design
follows; the levels themselves are this study's.
Result and cross-check: electricity 295 kW = 47 kWh/t HCHO, below the BREF's 50-100 kWh/t (Table
6.10, incl. off-gas combustion) and ROT M7's 54 kWh/t. Why it is low: the drives counted are the
air blower and the combustion air fan (computed at ASSUMED efficiencies) and an 80 kW pumps lump;
there is no off-gas machine (gas engine) and no product ion exchange or tank-farm load, which
plant figures may include. It is not tuned up to meet the range; the pumps lump is the weakest
number. Net steam export about 1.65 t/t HCHO (7.09 t/h MP + 10.18 t/h HP - 6.95 t/h LP,
BFW at 105 C), below the BREF's 2.6 t/t (Table 6.10, about 45 % from off-gas combustion): the
off-gas part (1.6 t/t) is somewhat above the BREF's share (1.2 t/t), the reactor side is low,
because the base case vaporises methanol with LP steam. Taking E-101's heat from the first
absorber circuit, as plants often do (BREF s. 6.2.2.1), would lift the net export to about 2.8
t/t; it is
an open heat-integration item, not modelled (it needs the absorber temperature profile).

## D-008 Thermal oxidiser (2026-12-17)
Decision: the off-gas burns with combustion air (fan K-301) in R-301 without support fuel
(BREF s. 6.3.1.1: about 900-950 C); destruction 99.8 % for H2, CO, formaldehyde and methanol
(BREF s. 6.4.1.1.1: 99.8 %, ASSUMED per component); flue gas 6.0 mol% O2 wet (ROT M7 WS-FG:
6.2 mol%), stack 428.15 K (ROT M7 WS-FG: 155 C); heat to HP steam = combustion heat less the
stack's sensible heat.
Result: flue gas formaldehyde 0.3, CO 6.1, TVOC about 0.7 mg/Nm3 (BREF Table 6.4: 0.06-4,
0.4-80, up to 30 mg/Nm3; BAT-AEL HCHO 2-5 mg/Nm3). Flue flow 974 kmol/h against ROT M7's 1301
kmol/h (ROT's combustion air is 606 kmol/h against 553 here; the rest of the difference is not
traced, open item).
Assumptions: start-up burner and its fuel not in the PFD; NOx is an LCA estimate (D-010).

## D-009 Property methods and energy closure (2026-12-17)
Decision: no property package of core is qualified for aqueous formaldehyde, so every duty,
the air rate and the absorber outlets come from the independent script (ideal-gas enthalpies
from process/materials.yaml, NIST vaporisation heats, ASSUMED heat of solution); they enter the
flowsheet as `assumed` with the script as source and are re-checked by the library's
scripts/check_balance_scripts.py. cheme computes and balances the mass, component and element
flows (R101 and R301 outlets, mixers, pass-throughs).
Share of energy on assumptions: of the 23.0 MW of duties and power, 100 % rest on the script;
the ASSUMED heat of solution carries 3.6 MW (16 %); the rest are ideal-gas or NIST enthalpies
at ASSUMED temperatures.

## D-010 Preliminary gate-to-gate LCI and exergy allocation (2026-12-17)
Decision: `cheme assess lca --write` per kg formalin 50 wt%, exergy allocation among the formalin
(9265 kJ/kg: 0.5 HCHO and 0.0071 methanol on the gas basis with SZ element exergies, the water
liquid; the method of formaldehyde-1 D-012) and the MP and HP steam exports (core's Carnot factor
at the mean temperature Tm = dh/ds, IAPWS-IF97, of raising the steam from 105 C feed water: 1201
and 1456 kJ/kWh): formalin 88.4 %, MP steam 4.2 %, HP steam 7.4 %. Direct fossil CO2 0.084 kg/kg
formalin unallocated, 0.074 kg/kg allocated. Mappings (lca/mappings.yaml): methanol to methanol-1's
dataset, LP steam as steam heat, silver make-up to the shared silver entry, oil and filters as
lubricating oil with incineration; water, electricity and cooling water through the chemistry
slugs of process.yaml. Silver: spent catalyst 0.07 kg/t HCHO (BREF Table 6.11: 0.04-0.1) goes to
a refiner and returns as new catalyst; 1 % of it (ASSUMED, BREF s. 6.3.5: more than 99 %
recovered) is counted as silver make-up; the refining itself is a declared cut-off. NOx from
the flame: 20 mg/Nm3 wet (BREF Table 6.4: < 2 to 65.7 mg/Nm3 at about 3 % O2; 30 ASSUMED,
corrected to 7.0 % O2 dry and wet).
Gaps (honest): the IPCC GWP100 set has no factor for CO, methanol, formaldehyde, H2 and NOx (reported
as gaps, not zero); fugitive, storage and effluent emissions are excluded with reasons.

## D-011 Lists (2026-12-17)
Decision: an equipment list with the PFD's items and ASSUMED concept design pressures and
temperatures; no line or instrument list, no P&ID (concept stage, per the brief).

## D-012 Library links: market, benchmarks, coverage (2026-12-17)
Decision: the new `markets/formaldehyde.yaml` (RER, capacity basis) splits European formalin
between this process and formaldehyde-1 at 0.5 each, cited from BREF s. 6.2.1 ("roughly
equally", no figures, no reference year: the statistic's note says so). No other region has an
open route statistic, so there is no other market. Two KPIs in `benchmarks/oxygenates.yaml`,
both on BREF Table 6.10: methanol per t HCHO (1204 kg/t, inside 1185-1226; partly dependent,
since the yield of D-004 was checked against the same table) and electricity per t HCHO (47
kWh/t, below 50-100, explained by D-007). The coverage roadmap's formaldehyde entry (rank 35)
already lists the silver variant, so this process is added to its `covered_by`; no new entry.
What the market changes for existing consumers: the six Atlas consumers (1-4-butanediol-1,
mdi-1, neopentyl-glycol-1, pentaerythritol-1, trimethylolpropane-1, tris-1) keep their dataset
pins to formaldehyde-1 in the default and unlocated builds. In an install for a European location
(RER, EU or a member state) those pins yield to market:formaldehyde:RER under library ADR 0059
rule 5, because none is marked `regional: {fixed: ...}`; none is known to need the metal-oxide
product technically, so none is fixed here. The shared open target `formalin-50` of
lci/mappings.yaml (`open: {atlas: formaldehyde}`, GLO) now resolves to the market instead of
formaldehyde-1's plant (ADR 0052), so the open activity resin-urea-formaldehyde
(lci/open/wood-products.yaml) and the UF-bonded panels that use it (particleboard, MDF, OSB) take
half silver-route formalin; their source texts and docs/open-coverage.md now name the market.
Without the market, two producers would have made that target an ambiguity gap.

## Rotterdam node M7: how it is used and where this design deviates
Used (cited per value in the YAML): operating hours, HCHO capacity, process air temperature and
humidity (FS-AIR-1), combustion air temperature (FS-AIR-2; M7 gives it dry, so its humidity here
is ASSUMED as the process air's), flue gas O2 and temperature, methanol purity. Cross-checked:
M7's yield (90.3 % on methanol fed, 1182 kg/t) is 1.6 points above this design's 88.7 % (1204
kg/t, patent-based, D-004); its O2 use (exactly 0.5 per HCHO plus 1.5 per CO2) agrees with D-004; electricity 54 kWh/t; LP steam imported, MP and HP exported.
Deviations: product 50 wt% instead of 37 wt% (D-002); air rate from the adiabatic balance at 680 C
instead of M7's O2/methanol 0.392 (D-004); M7 burns all hydrogen, here 0.2 % slips (D-008);
lower electricity (D-007).

## ASSUMED items (all in the YAML with their reason)
Capacity basis 50 wt% (D-002); methanol purity as pure CH3OH; ballast ratio taken from one
patent example; reactor inlet 378 K; bed 953 K inside the sourced range; O2 slip 0.05 %; CO/CO2
split from one example; pressures; quench 473 K; off-gas 313 K and its HCHO and methanol contents
inside the BREF ranges; heat of solution 62 kJ/mol (dilute-limit reference 56.5-59.9 kJ/mol); combustion-air humidity; product cp; blower, fan and motor
efficiencies; pumps 80 kW; steam levels; cooling water temperatures; oxidiser destruction per
component; flue O2 6.0 %; NOx 30 mg/Nm3 at 3 % O2; silver loss 1 %; 20 a service life; equipment
design data. The flowsheet holds 60 assumed, 3 given and 17 calculated values.

## Open items
- Heat of solution of formaldehyde in water at 50 wt% (the largest assumed term, D-006): the
  open dilute-limit value (56.5-59.9 kJ/mol, HLC) is cited; an open integral heat at product
  strength is still to be found.
- Off-gas volume 1711 Nm3/t HCHO, just above the BREF's 1500-1700 (D-006): check the air rate
  against the ATcT/BREF dehydrogenation heat difference (D-004) at basic engineering.
- Heat integration of the vaporiser with the first absorber circuit (D-007); then the net steam
  export can be checked against the BREF's 2.6 t/t.
- Partial-conversion variant with a methanol recovery column as a scenario (D-001).
- Formic acid and methyl formate by-products, product ion exchange (D-002).
- Catalyst poisons: not named in the open sources read; left out of process/catalysts.yaml.
- Electricity below the BREF range (D-007): check the pumps lump at basic engineering.
- Start-up burner fuel and NOx of the start-up mode.
