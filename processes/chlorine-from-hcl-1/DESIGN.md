# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Issue
ChemE-as-Code/process-library#1487. Concept stage, unreviewed. Numbers live in the YAML files
(`process/flowsheet.yaml`, `scripts/balance.py`); this file keeps the decisions and their sources.
Facts and numbers are in our own words with their source; no table, figure or text passage of a
source is copied. No encyclopedia text or value is used.

## Source register

| id | source | used for | status |
|---|---|---|---|
| SRC-1 | Iwanaga et al. (2004), Sumitomo Kagaku 2004-I (sumitomo-chem.co.jp, 20040100_p0e.pdf) | flowsheet (Fig. 8), equilibrium curves (Fig. 9), multi-zone salt-cooled fixed bed, materials (p. 8), chlorine purity (Table 5), unit consumptions for the benchmarks only (Table 6) | read 2026-12-24 |
| SRC-2 | Ando et al. (2010), Sumitomo Kagaku 2010-II, Report 1 (01_2010-2e.pdf) | 85 % conversion held for two years (p. 6, Fig. 13), reaction heat 59 kJ/mol Cl2, no side reactions, HCl recycle by pressure distillation, purge to a caustic scrubber | read 2026-12-24 |
| SRC-3 | EP 1 981 806 B1 (Sesing et al.) | HCl recovery by pressure and vacuum distillation, acid strengths, gas cooling before drying, dryness, compression, condensation levels, chlorine column | read 2026-12-24 (Google Patents text) |
| SRC-4 | US 9,242,860 B2 (Haas, Bruns, Loddenkemper) | conversion range, sulfur limits, guard bed, catalyst of Example 1 (composition, space-time yield) | read 2026-12-24 (Google Patents text) |
| SRC-5 | US 5,871,707 A (Hibi, Nishida, Abekawa) | supported ruthenium oxide, 200 to 380 C preferred | read 2026-12-24 (Google Patents text) |
| SRC-6 | US 2008/0287282 A1 (Haas et al.) | usual conditions of the ruthenium process: 220 to 350 C, 2 to 15 bar, two- to fourfold oxygen excess | read 2026-12-24 (Google Patents text) |
| SRC-7 | CAK BREF, Brinkmann et al. (2014), EUR 26844 EN, doi 10.2791/13138 | chlorine and materials (2.6.2, 2.6.3), drying, liquefaction (2.6.8), BAT 8 for chlorine to air | read 2026-12-24 (open PDF) |
| SRC-8 | Parker (1965), NSRDS-NBS 2, doi 10.6028/NBS.NSRDS.2 | heat of solution of HCl at infinite dilution, relative apparent molar enthalpy (Table XI, p. 51) | read 2026-12-24 |
| SRC-9 | De Dietrich, HCl distillation page (dedietrich.com/en/node/901) | azeotrope of HCl and water at 1 atm: 20.2 wt%, about 108 C | read 2026-12-24; manufacturer |
| SRC-10 | NIOSH Pocket Guide, chlorine (npgd0115); OSHA chemical data (650) | exposure limits (D-011) | read 2026-12-24 |
| SRC-11 | Nuss and Eckelman (2014), doi 10.1371/journal.pone.0101298, CC BY 4.0, as recorded in `lci/open/metals-alloys.yaml` | screening of the ruthenium gap (D-013) | from the library |
| SRC-12 | tdi-1, asu-1, chlor-alkali-1, utility-chiller, utility-brine-minus-30 (this library) | feed states, grades, refrigeration power | flowsheets and datasets |
| SRC-13 | `chemicals` 1.5.2, `thermo` 0.6.1 (C. Bell and contributors, MIT) and CoolProp 8.0.0 (Bell et al. 2014, MIT), the versions core b20bbcc pins. Methods: `ATCT_G`, `CRC`, `HEOS`, `HEOS_FIT`, `PRMIX` and CoolProp's water; each with its underlying work in the table below | formation enthalpies, entropies, heat capacities, critical constants, Peng-Robinson flashes, water (D-004 to D-008, D-010) | open-source packages queried 2026-12-24; single values, facts only (library ADR 0037). The underlying works were not read here |

SRC-13 by property. The scripts name no method, so each is the package's default for the component,
read back from the property objects during a run of the three scripts. B is `scripts/balance.py`, E
`scripts/check_equilibrium.py`, L `scripts/check_product_liquid.py` (which imports B's flash).

| property, components | package call and method | used by | underlying work, as the package names it |
|---|---|---|---|
| ideal-gas formation enthalpy at 298.15 K: HCl -92.173, H2O -241.822 kJ/mol; O2, Cl2, Ar 0 (elements) | `chemicals.Hfg`, `ATCT_G` | B; E without Ar | Active Thermochemical Tables 1.112 (Ruscic et al.); not read |
| ideal-gas entropy at 298.15 K: HCl 186.9, O2 205.2, Cl2 223.1, H2O 188.8 J/(mol K) | `chemicals.S0g`, `CRC` | E | CRC Handbook of Chemistry and Physics (Haynes et al., 2014), a licensed book; not read |
| ideal-gas heat capacity and its integrals: HCl, O2, Cl2, H2O, Ar | `thermo.HeatCapacityGas`, `HEOS_FIT` | B; E without Ar; L without H2O | polynomial fits to Helmholtz equations of state as calculated with NIST REFPROP; the package does not name the equation of each fluid; REFPROP and its equations not read |
| critical temperature, critical pressure, acentric factor: O2, Cl2, Ar, HCl | `ChemicalConstantsPackage.from_IDs`, the values of `chemicals`' `HEOS` method (`Tc`, `Pc`, `omega`) | B, L | NIST REFPROP and other reference equations of state; not read |
| vapour-liquid equilibrium and enthalpy departure: O2, Cl2, Ar, HCl | `thermo` `FlashVL` with `CEOSGas` and `CEOSLiquid` on `PRMIX`, all interaction parameters zero (ASSUMED, D-008) | B, L | Peng and Robinson (1976), doi 10.1021/i160057a011; Robinson, Peng and Chung (1985), doi 10.1016/0378-3812(85)87035-7; not read |
| water at saturation: pressure at 298.15 and 308.15 K, temperature at 15 and 600 kPa(a), liquid and vapour enthalpy at 15 kPa(a), liquid enthalpy at 298.15 K | CoolProp `PropsSI`, fluid `Water`, its default Helmholtz equation of state | B | IAPWS-95: Wagner and Pruss (2002), doi 10.1063/1.1461829; not read. The paper on CoolProp itself, doi 10.1021/ie4033999, was not read either |

Not from a package: the formation enthalpy of liquid water in B, -285.830 kJ/mol, is the CODATA key
value (Cox, Wagman and Medvedev, 1989), entered by hand; that work was not read either.

`HEOS_FIT` for chlorine ends at 440 K. Above it, in the reactor and E-101, `thermo` extrapolates
linearly without a warning; the other four components stay inside their ranges. With `POLING_POLY`
(`thermo`; Poling et al., *The Properties of Gases and Liquids*, 5th ed., not read; valid to 1000 K)
for chlorine instead, the reactor duty is 2174 instead of 2172 kW and the equilibrium conversion
moves by 0.0002 at most up to 653 K, so the values stand.

## D-001 Route and scope (2026-12-24)

Decision: gas-phase oxidation of anhydrous HCl with oxygen (4 HCl + O2 = 2 Cl2 + 2 H2O) over a
supported ruthenium oxide catalyst in one cooled multi-tubular fixed bed. Then quench and
absorption of the unreacted HCl, its desorption and recycle, drying with sulfuric acid,
compression, liquefaction with oxygen stripping, oxygen recycle and a scrubbed purge.
Reason: SRC-1 and SRC-2 describe this sequence for a process in industrial use since 2003, with
the conversion, the purity and the materials in the open.
Rejected:
- Hydrochloric acid electrolysis: the other half of the issue, with its own cell model. It is not
  covered, and this entry does not stand for it.
- Fluidised bed: named in patents, but no open operating data as complete as SRC-1's were read.
- Selling the unreacted HCl as 35 % acid (SRC-1's base case): it makes a co-product that has to be
  allocated and lowers the chlorine returned to the isocyanate plant. SRC-2 names pressure
  distillation and recycle as the option for a higher chlorine yield; it is taken here (D-006).
Assumptions: the catalyst is described only as "supported ruthenium oxide". The conversion comes
from a RuO2/TiO2 catalyst (SRC-2), the inventory from a Ru on SnO2/Al2O3 one (SRC-4, D-013),
because no single open source read gives both.

## D-002 Basis and feeds (2026-12-24)

Decision: the plant takes the whole by-product HCl of the library's TDI plant tdi-1: its stream
S55, 11 019.9 kg/h at 150 kPa(a) and 258 K with 14 ppm by mass of o-dichlorobenzene, 8000 h/a.
That gives 10 695 kg/h of Cl2, 85.6 kt/a. Oxygen is asu-1's gaseous product (99.71 mol%; the
balance is taken as argon).
Reason: a real source inside the library, with a known state and impurity, and the closed loop
SRC-1 shows for TDI.
Assumptions: the oxygen reaches the plant at 313 K and is let down from 31 bar(a) without
recovering the pressure (ASSUMED).

## D-003 Feed clean-up (2026-12-24)

Decision: a guard bed of activated carbon (V-101) holds all the o-dichlorobenzene, 0.149 kg/h.
Reason: SRC-4 names a guard bed ahead of the catalyst and limits sulfur in the feed. Chlorinated
aromatics would otherwise burn or chlorinate further on the catalyst.
Assumptions, all ASSUMED: complete retention; a loading of 0.2 kg per kg of carbon (5.96 t/a of
carbon); incineration of the spent carbon. tdi-1's HCl is taken as free of sulfur and of carbon
monoxide, as its flowsheet lists neither. A real phosgenation gas can carry both (open item O-2).

## D-004 Reactor and the equilibrium check (2026-12-24)

Decision: HCl/O2 = 2 mol/mol at the reactor inlet; 85 % HCl conversion per pass; inlet 523 K and
520 kPa(a), outlet 583 K and 450 kPa(a). The heat goes to molten salt and from there to a boiler.
Reason: SRC-2 reports 85 % as the target held for two years in the 1000 t/a demonstration plant;
SRC-4 prefers 40 to 85 %. The temperature lies inside SRC-5's 200 to 380 C and SRC-6's 220 to
350 C; the pressure inside SRC-6's 2 to 15 bar. HCl/O2 = 2 is one of the two ratios of SRC-1's
equilibrium curves, a twofold excess over the stoichiometric 4.
Check: `scripts/check_equilibrium.py` solves the ideal-gas equilibrium at the outlet from the
actual inlet gas, which already holds 2.6 mol% of recycled chlorine:

| outlet, 450 kPa(a) | equilibrium HCl conversion |
|---|---|
| 553 K | 0.950 |
| **583 K (design)** | **0.932** |
| 613 K | 0.912 |
| 653 K | 0.879 |

The specified 0.850 is 91 % of the equilibrium value and stays below it up to 653 K. The script
exits with an error if the conversion ever exceeds the equilibrium.
Heat: 57.5 kJ/mol Cl2 released at 298 K from formation enthalpies; SRC-2 states 59. The reactor
gives 2172 kW to the salt after heating the feed from 523 to 583 K. The feed/effluent exchanger
E-101 (790 kW) preheats the feed.
Rejected: a kinetic model (no open rate law with parameters for a commercial catalyst was read).
Assumptions: temperatures, pressures and pressure drops ASSUMED inside the ranges above. The
hot-spot temperature is not calculated. Chlorine's heat capacity is extrapolated above 440 K
(SRC-13); the effect is under 0.1 % of the duty.

## D-005 Quench and absorption (2026-12-24)

Decision: the effluent at 409 K is quenched and its HCl absorbed at 400 kPa(a) in recycled 22 wt%
acid (C-101), giving 28.7 wt% acid; the gas leaves at 298 K after a chilled-water section.
Reason: SRC-3 gives a quench acid of 27 to 35 wt% and gas below 25 C before drying, which cuts the
water to the dryer. 298 K stays above the 15 C at which SRC-7 warns of chlorine hydrate.
The acid dew point ahead of the quench is at most about 399 K: the boiling point of the azeotrope
at the 181 kPa of HCl and water together, scaled as in D-006. E-101 therefore stays dry by at
least 10 K.
Assumptions: 99.95 % of the HCl absorbed; water in the gas as over pure water (an upper value);
chlorine dissolved in the acid is stripped by the oxygen feed (SRC-3) and not modelled. All ASSUMED.

## D-006 Recovery of the unreacted HCl (2026-12-24)

Decision: all unreacted HCl goes back to the reactor. The desorber C-201 at 600 kPa(a) takes HCl
overhead and leaves 17 wt% acid; the vacuum column C-202 at 15 kPa(a) takes the water of reaction
overhead and leaves 22 wt% acid for the absorber. Water leaves with 0.1 wt% HCl (2.7 kg/h).
Reason: SRC-3 gives this pair and its ranges: 2 to 10 bar with 15 to 21 wt%, and 0.05 to 0.2 bar
with 20 to 28 wt%. The azeotrope moves with pressure, so no salt or sulfuric acid is needed.
Result: 1.030 kg HCl per kg Cl2 against the stoichiometric 1.029. The 0.2 % excess is the chlorine
of the purge (17 kg/h, D-009) and the HCl in the water. SRC-1 states 1.05 at a 99 % yield, so this
balance is optimistic: it counts no fugitive or upset losses.
Rejected: hydrochloric acid as a co-product (D-001).
Assumptions, all ASSUMED: the acid strengths inside the ranges; HCl in the water; 0.5 mol% water in
the recycled HCl; reflux 0.5 in C-202; overhead water of C-201; boiling temperatures from the 1 atm
azeotrope (SRC-9) scaled with those of water; heat capacity of the acid. The heat of solution is
SRC-8's; its concentration term is our own two-constant fit (1.1 % off at the check point).

## D-007 Drying (2026-12-24)

Decision: 98 wt% sulfuric acid in C-301, spent at 78 wt%: 158 kg/h, 14.7 g per kg Cl2. The dry gas
holds about 1 mg of water per kg.
Reason: SRC-7 describes drying with 96 to 98 % acid to below 20 mg/kg; SRC-3 asks for 10 ppm.
Fate of the spent acid: 198 kg/h to reconcentration or re-use off site, a cut-off without credit
in the LCI, as chlor-alkali-1's.
Assumptions: the spent strength and 99.95 % water removal ASSUMED; the acid's heat of dilution
is not in the energy balance.

## D-008 Compression, liquefaction and chlorine purity (2026-12-24)

Decision: three compression stages from 370 to 1600 kPa(a) with cooling to 308 K; condensation on
chilled water (285 K), then on brine at -30 C (248 K); a stripping section of six theoretical
stages takes the oxygen out of the liquid. Product: 99.9 mol% Cl2 with 0.08 % O2, liquid at 308 K.
Reason: the purity is SRC-1's (Table 5). SRC-3 gives 10 to 40 bar, brine of -10 to -40 C and 5 to
30 stages. 1600 kPa(a) is about the top of what SRC-7 gives for turbo compressors. No stage
outlet is above 363 K, below the 393 K limit for dry chlorine on carbon steel (SRC-7).
Result: 536 kW to chilled water, 346 kW to brine, 175 kW of steam to the stripper. The
uncondensed gas still holds 11.5 mol% Cl2, which circulates through the reactor and lowers the
equilibrium conversion slightly (D-004 counts it).
The liquid leaves the stripper at the bubble point of its own mixture, 326.6 K at 1600 kPa(a); the
0.08 % of oxygen puts it 1.5 K below that of pure chlorine. `scripts/check_product_liquid.py`
confirms from the flowsheet that S25 is saturated liquid, S26 subcooled liquid and the cooler duty
Q19 (55.4 kW) the enthalpy difference between them.
Assumptions: Peng-Robinson with all interaction parameters zero (ASSUMED; no benchmarked
parameters for chlorine with oxygen or HCl were read); efficiency 0.75 ASSUMED.

## D-009 Oxygen recycle, purge and chlorine abatement (2026-12-24)

Decision: the uncondensed gas returns to the reactor on the pressure of the chlorine compressor,
without a recycle blower. 1.6 % of it is purged, which holds argon at 10 mol%. The purge is
scrubbed with caustic soda (C-501) to 1 mg Cl2 per m3.
Reason: SRC-1 and SRC-2 purge the recycle to a caustic scrubber. BAT 8 of SRC-7 gives 0.2 to
1.0 mg/m3 for chlorine to air.
Result: 0.231 kg O2 per kg Cl2 against the stoichiometric 0.226. The 2.5 % excess is the oxygen of
the purge (52 kg/h) and the 0.08 % in the product. The gas supplied, with its argon, is 162 Nm3 per
t of chlorine; SRC-1 states 163.
Fate of the purged chlorine: 17 kg/h to NaCl and NaOCl in a 338 kg/h bleed. The hypochlorite must
be reduced before biological treatment; that step is not designed.
Assumptions: 10 mol% argon, 10 % caustic excess, a 10 wt% salt bleed, all ASSUMED. With nitrogen
in the HCl or the oxygen the purge grows in proportion.

## D-010 Energy, utilities and simulation (2026-12-24)

| per t of Cl2 | value |
|---|---|
| shaft power (HCl compressor 378 kW, chlorine compressor 410 kW, acid pumps 3 kW) | 74 kWh |
| refrigeration power (583 kW at 6 C, 346 kW at -30 C) | 28 kWh |
| **electric power in all** | **102 kWh** |
| LP steam bought (1955 kW) | 183 kWh |
| reaction heat used inside the plant (2172 kW) | 203 kWh |
| heat to cooling water (6555 kW) | 613 kWh |

The reactor's steam drives the desorber (1392 kW) and part of the water column (780 kW); no steam
is exported. Full HCl recovery makes the plant a net steam user.
SRC-1 states 165 kWh per t of chlorine without its boundary. The salt and acid circulation
pumps, the vacuum set and the cooling-water system are not counted here, so 102 is optimistic.
Refrigeration power uses the library's utility-chiller (0.2038 kWh/kWh) and utility-brine-minus-30
(0.532).
Closure of the plant's mass (13 983 kg/h), two tolerances:

| balance | tolerance, mass and each element | found | checked by |
|---|---|---|---|
| full precision, `scripts/balance.py` | 0.001 kg/h (H, Cl, O, Ar, S, Na) | mass 0.0004, worst element 0.0003 (Ar) | the script, which fails above it |
| committed `process/flowsheet.yaml` | 0.1 kg/h (also C) | mass 0.0671, worst element 0.0651 (Cl) | `tests/test_chlorine_from_hcl_1.py` |

The committed streams close less tightly because `cheme process propagate` writes six significant
digits and passes the rounded values on: S2 is 11 019.8 for 11 019.751 kg/h of HCl, and the chlorine
S26 is 10 700.2 against the script's 10 700.135 kg/h. 0.1 kg/h is one unit of the last digit of those
flows, 7 ppm of the feed. It is a rounding residual, not a loss.

Energy: 45 kW in excess of 7484 kW removed (0.6 %), from joining Peng-Robinson
enthalpies in C-401 to ideal-gas enthalpies elsewhere; the drying acid's dilution and the scrubber's
heat (about 7 kW, an estimate) are outside this balance.
`cheme process propagate` solves the three recycles by itself from the script's splits and meets the
script's recycle flows with a worst residual of 0.004 kg/h.
DWSIM was not run: L-1. All approach temperatures and efficiencies are ASSUMED.

## D-011 Chlorine, oxygen and materials (2026-12-24)

Toxicity: chlorine is immediately dangerous to life at 10 ppm; the limits are 0.5 ppm (NIOSH
ceiling) and 1 ppm (OSHA ceiling) (SRC-10). The plant holds liquid chlorine at 1600 kPa(a) and
sends chlorine with the oxygen through the hot reactor. A real design needs gas detection, remote
isolation, a chlorine-containing building or equivalent, and an emergency absorption unit on
independent power and with its own caustic store. C-501 is sized for the purge only and is not
that unit. No HAZOP was made.

| service | limit or practice | source |
|---|---|---|
| hot HCl, chlorine, oxygen and steam (R-101, E-101) | nickel; stainless 316L and 310S corrode in it | SRC-1 p. 8 |
| wet acid with chlorine and oxygen (C-101, C-201, C-202) | fluoropolymer lining or tantalum; graphite ASSUMED possible only where oxidation is excluded | SRC-1 p. 8 |
| drying tower (C-301) | fluoropolymer or nickel alloys such as Hastelloy | SRC-1 p. 8 |
| dry chlorine (K-301, C-401) | carbon steel, below 120 C and below 20 mg water per kg; iron ignites in chlorine from 150 to 250 C | SRC-7 2.6.2 |
| titanium | never in dry chlorine, where it ignites near 20 C; used for wet chlorine | SRC-7 2.6.2 |
| wet chlorine | above 15 C against hydrate | SRC-7 2.6.3 |

Chlorine with oxygen: the limits of SRC-7 are for chlorine alone. The gas compressed in K-301 holds
36 mol% oxygen, which can lower the ignition temperature of steel, and oil and grease must be
excluded from both sides of the plant. Material and speed limits for the mixture are open (O-3).
Organics slipping the guard bed meet oxygen and chlorine at 583 K (D-003).

## D-012 LCI, the burden of the HCl and the market (2026-12-24)

Decision: functional unit 1 kg of liquid chlorine, the only product, so nothing is allocated here.
The HCl links tdi-1's `product:HCLG` with the burden tdi-1 allocates to it by mass; the oxygen
links asu-1's `product:GOXP`. The HCl never links a hydrochloric acid dataset.
Reason: the gas is a co-product with uses, not a waste, so the cut-off for wastes does not apply.
Sensitivity, from the library's open-background build (IPCC AR6 GWP100, 2026-12-24, German grid):

| HCl feed | kg CO2e per kg Cl2 |
|---|---|
| allocated by mass in tdi-1 (the dataset) | 2.69 |
| burden-free (the HCl's 2.57 taken out) | 0.13 |
| for comparison: chlor-alkali-1's chlorine, same build | 0.54 |

The result is decided by the allocation in tdi-1, not by this plant: 95 % of it is the HCl. Mass
allocation gives a kilogram of HCl the footprint of a kilogram of TDI (2.49). The two rows bound
the choice; neither shows by itself that the route is better or worse than electrolysis. A study
of recycling should take TDI and chlorine together as one system. Of the 0.13, 0.05 is
steam, 0.03 oxygen, 0.03 shaft power and 0.01 refrigeration.
Market: `markets/chlorine.yaml` gets a technology market, `hydrogen-chloride-oxidation`, chosen
explicitly. The published route shares are unchanged. This plant does not fill the gap
`other-processes`, which Euro Chlor uses for other routes. Existing chlorine consumers keep
their links.

## D-013 Catalyst inventory (2026-12-24)

Decision: 22.3 t of catalyst, replaced every two years, counted as its ruthenium (434 kg), the tin
of its support (14.5 t) and its alumina (3.3 t).
Reason: Example 1 of SRC-4 gives a constant 0.48 kg Cl2 per kg of catalyst and hour at 300 C on a
catalyst of 10 g of ruthenium chloride hydrate on 200 g of SnO2/Al2O3 (85:15).
Result: 2.5 g of ruthenium and 85 g of tin per t of chlorine. Tin and alumina are linked. The
**ruthenium is a stated gap**: the shared vocabulary has no entry for it, although the open
background holds one (2110 kg CO2e/kg, SRC-11). At that factor it would add 0.005 kg CO2e per kg
of chlorine, 4 % of the burden-free result (O-4).
Assumptions, all ASSUMED: 40 wt% Ru in the hydrate (1.95 wt% Ru in the catalyst); a life of two
years (SRC-2 reports two years of operation, not the end of life); a laboratory space-time yield,
measured with a larger oxygen excess and nitrogen, holds in the plant. The ruthenium's recovery by
a refiner is not credited.

## D-014 Benchmarks (2026-12-24)

Three KPIs in `benchmarks/chlor-alkali.yaml` against the single values of SRC-1's Table 6: HCl 1.030
against 1.05 t/t, oxygen 162.4 against 163 Nm3/t, power 102 against 165 kWh/t. All three are below
the reference; the reasons are in D-006, D-009 and D-010. The reference is the licensor's own.

## Limits

- **L-1** No vapour-liquid model for hydrochloric acid: no benchmarked package of the toolchain covers
  it near the azeotrope, and Parker's data give enthalpies, not equilibria. Acid strengths are set
  points inside patent ranges and the column duties estimates. This is also why DWSIM was not run.
- **L-2** Every separation is a specified recovery, not a stage calculation, except the chlorine
  stripper (Kremser on Peng-Robinson K values).

## Open items

- **O-1** Hydrochloric acid electrolysis, the other half of issue #1487, needs its own entry.
- **O-2** Carbon monoxide, phosgene and sulfur compounds of a real phosgenation gas: effect on the guard
  bed, the catalyst and the purge.
- **O-3** Materials and ignition limits for chlorine with 36 mol% oxygen at the compressor.
- **O-4** A `ruthenium` entry in the shared `lci/mappings.yaml`, in its own pull request.
- **O-5** Reactor sizing: tube count, salt zones and hot spot, from an open rate law.
- **O-6** The emergency chlorine absorption, the reduction of the hypochlorite bleed, and a HAZOP.
