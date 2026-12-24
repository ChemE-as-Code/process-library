# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Saturated MP steam from a natural-gas fired packaged boiler, a site utility of the library
(issues ChemE-as-Code/process-library#45 and #122). Concept stage, Tier 2: design basis, a
BFD/PFD balanced by core (the burner as a conversion step) and a balance script for the water
and steam side, and a preliminary gate-to-gate LCI that replaces the hand-written Tier 1 dataset
of the same id, product and basis. Out of scope: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 13392768 with the core pin 1.13.0. The entry was a
manifest with a Tier 1 dataset (`lca/datasets/steam-mp-11bara-natural-gas-boiler.yaml`,
version 0.2.0, first-principles screening model with ASSUMED design parameters and EPA AP-42
emission factors). Templates: `power-generation-1` (combustion as a conversion step, AP-42
emission estimates), `demineralised-water-1` (a utility as an engineering project).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Commission Delegated Regulation (EU) 2015/2402 of 12 October 2015 reviewing harmonised efficiency reference values for separate production of electricity and heat, read at https://www.legislation.gov.uk/eur/2015/2402/annex/II | Annex II, fuel G10 (natural gas, LPG, LNG and biomethane): steam 85 % (built before 2016) and 87 % (from 2016), hot water 90/92 %, direct use of exhaust gases 82/84 %; on net calorific value at standard ISO conditions; footnote: a steam plant that does not account for the condensate return in its CHP heat efficiency increases the steam values by 5 percentage points | read; EU legislation, facts only | D-003 |
| SRC-2 | U.S. DOE Advanced Manufacturing Office (2012) Steam Tip Sheet #4, Improve Your Boiler's Combustion Efficiency, DOE/GO-102012-3405 | table "Combustion Efficiency for Natural Gas": at 15.0 % excess air (3.0 % O2) 85.2, 82.8, 80.4, 77.9, 75.4 % for a flue gas minus combustion air temperature of 200, 300, 400, 500, 600 degF (complete combustion, dry air); 10 % excess air attainable on well-designed gas systems | read; U.S. government work, facts only | D-006, benchmark |
| SRC-3 | U.S. DOE AMO (2012) Steam Tip Sheet #18, Deaerators in Industrial Steam Systems, DOE/GO-102012-3399 | a small fraction of the deaerator's steam, usually 5 % to 14 %, is vented for stripping; the vent rate is highest with cold, oxygen-rich make-up; deaerators operate from 215 to more than 350 degF; 5 ppb O2 or lower in the feedwater | read; U.S. government work, facts only | D-004 |
| SRC-4 | U.S. DOE AMO (2012) Steam Tip Sheets #9, Minimize Boiler Blowdown (DOE/GO-102012-3406), and #23, Install an Automatic Blowdown-Control System (DOE/GO-102012-3402) | blowdown typically 4 to 8 % of feedwater (#9), 1 to 8 % (#23); a low condensate return means more blowdown (#23) | read for the Tier 1 dataset (its parameter `blowdown`), not re-read in this work | D-005 |
| SRC-5 | U.S. EPA (2026) AP-42, Section 1.4 Natural Gas Combustion, April 2026 (factors unchanged in the July 1998 and October 2026 editions) | Table 1.4-1, small boilers below 100 MMBtu/h, uncontrolled: NOx 100 (B), CO 84 (B) lb/10^6 scf; Table 1.4-2: CH4 2.3 (B), N2O uncontrolled 2.2 (E), PM total 7.6 (D) lb/10^6 scf, all PM below 1 um (footnote c); factors at 1020 Btu/scf HHV (Table 1.4-1 footnote a) | read for the Tier 1 dataset (three editions compared there), not re-read in this work | D-008 |
| SRC-6 | Wagner and Pruss (2002), IAPWS-95, J. Phys. Chem. Ref. Data 31:387, evaluated with CoolProp 8.0.0 (Bell et al. 2014) | water and steam states: saturation at 1100 kPa(a) 457.21 K, h_g 2780.648, h_f 781.028 kJ/kg; 120 kPa(a) 377.93 K, h_f 439.359, h_g 2683.053 kJ/kg; water at 15 degC 63.077 kJ/kg (1 atm) | computed in this work (scripts/balance.py) | D-002 to D-005 |
| SRC-7 | `chemicals` 1.5.2 via `cheme chemistry thermo` (ATcT formation enthalpies, Poling cp polynomials), as power-generation-1 | ideal-gas data of CH4, CO2, H2O, N2, O2, Ar in process/materials.yaml; methane HHV 55.49 MJ/kg and dry air (U.S. Standard Atmosphere 1976) from chemicals/chemicals.yaml | library ADR 0037 | D-006, D-008 |
| SRC-8 | processes/demineralised-water-1, utility-wwtp (this library) | the make-up's producer (Atlas market of water/demineralised) and the blowdown's treatment | library, internal | D-008 |

Searched and not found openly (2026-12-03): the auxiliary electricity of a packaged shell boiler
per tonne of steam with its conditions; a shell (radiation) loss of a packaged boiler from an open
source; the blowdown from a feedwater TDS and a boiler water limit (ASME and EN 12953-10 limits are
not open). The EU LCP BREF covers plants of 50 MW thermal input and more and was not used for this
17 MW boiler.

## D-001 Route and boundary (2026-12-03)
Decision: a natural-gas fired packaged shell (fire-tube) boiler for saturated steam with a
forced-draught burner, no economiser, a deaerator heated by let-down steam, a boiler feed pump
and continuous blowdown; make-up of demineralised water without condensate return. Boundary:
boiler, burner and fan, deaerator, feed pump; the demineralised water, natural gas and
electricity come in, the blowdown goes to the site's wastewater treatment.

Why: the Tier 1 dataset's route and basis, which every consumer links (D-008); a packaged gas
boiler is the common site steam source of a chemical plant below about 30 t/h.

Rejected:
- an economiser on the flue gas (stack about 120 to 150 degC): a variant; it would raise the
  efficiency above the reference value of SRC-1 that D-003 takes;
- condensate return: depends on the site; a variant (its own dataset) rather than a silent
  change of this one, as #122's literature notes say;
- a water-tube boiler or CHP: larger plants, other pressure levels, multi-output; separate
  entries (power-generation-1 and waste-incineration-1 already export steam).

## D-002 Capacity, pressure and the product (2026-12-03)
Decision: 20 t/h of saturated steam exported at 1100 kPa(a) (457.21 K), 8000 h/a (ASSUMED). The
product is the stream S7 to the terminal `steam` (registry grade steam/mp-11bara), key
`product:steam`, counted in kg; the LCI's functional unit is 1 t, as the Tier 1 dataset's basis.

Why: the library's MP steam level and product key are fixed by the consumers that link them
(acrylic-acid-1, polypropylene-1 and styrene-1 pin this dataset, D-008). 20 t/h at 87 % (D-003)
is a fuel input of 17.4 MW LHV (19.2 MW HHV, 65.7 MMBtu/h), inside the AP-42 small-boiler class
below 100 MMBtu/h whose factors the LCI uses (D-008); the dataset is per unit of steam and holds
for boilers of that class, up to about 30 t/h at this efficiency.

The dataset id `steam-mp-11bara-natural-gas-boiler` is kept: core names a generated dataset after
its flowsheet title, so the flowsheet is titled "Steam MP 11bara natural-gas boiler".

## D-003 Boiler efficiency and the losses (2026-12-03)
Decision: the fuel is the export steam's heat above make-up at 15 degC divided by 87 % of the
fuel's LHV: S12 = 20 000 x (2780.648 - 63.077) / (0.87 x 50 027) = 1248.78 kg/h. 87 % is the EU
harmonised efficiency reference value for a natural-gas steam boiler built from 2016, on the net
calorific value (SRC-1). Within the 13 % loss, the balance script gives the shell loss (1 % of
the LHV input, ASSUMED, TODO a source), the blowdown's heat (1.1 %) and the deaerator vent's
(1.6 %), and the stack takes the rest (9.4 %): the stack temperature at which core's burner model
(D-006) hands the water side exactly its duty, 493.09 K (220 degC), is the script's result.

Why: SRC-1 is an open, official value on the LHV basis the brief asks for, for this fuel and
service. The Tier 1 dataset read a DOE example of 80 % as HHV (88.8 % LHV), which the DOE sheets
did not state as a basis; SRC-1 does.

What the footnote of SRC-1 means here: the 87 % applies to steam plants that account for the
condensate return in their heat output; one that does not raises the steam value by 5 points (92
%). This boiler has no return, and its useful heat is counted above the make-up's 15 degC, which
is the accounting with the return (none) included; 87 % is taken. With 92 % the fuel and its CO2
would be 5.4 % lower.

Check: the dataset's stack loss at 220 degC (369 degF above the air) is a combustion efficiency
of 81.7 % on HHV; SRC-2 gives 81.1 % at 15 % excess air interpolated at 369 degF (80.4 % at 400
degF, 82.8 % at 300 degF). The 0.6 points difference is methane against SRC-2's natural gas and
the ideal-gas data (benchmarks/steam-and-heat.yaml). The whole boiler is 78.4 % on HHV, near the
80 % of the DOE examples the Tier 1 dataset used.

Rejected: deriving the efficiency from an ASSUMED stack temperature (the efficiency would then
rest on a guess, not a source); 92 % (above).

## D-004 Deaerator and make-up (2026-12-03)
Decision: a deaerator at 120 kPa(a) (377.93 K, 220.6 degF, inside SRC-3's 215 to over 350 degF)
heated by MP steam let down through V101 (S2, 425.91 K after the isenthalpic throttling), 10 % of
its steam vented (SRC-3: usually 5 to 14 %, the middle taken; the vent is highest on cold make-up,
which this is). Make-up of demineralised water at 15 degC (ASSUMED, as the Tier 1 dataset and
the shared steam-mp unit proxy) and 300 kPa(a). The deaerator's heat balance (scripts/balance.py)
gives 3796.8 kg/h of steam to it and 379.7 kg/h of vent; feedwater S4 24 788.3 kg/h; make-up S1
21 371.2 kg/h = 1.069 t per t of steam exported.

Not in the balance: the dissolved O2, N2 and CO2 the deaerator strips (mg per kg of make-up; an
emission exclusion in lca/lca.yaml), and the oxygen scavenger that polishes the last ppb.

## D-005 Blowdown (2026-12-03)
Decision: continuous blowdown 4 % of the feedwater (S9, 991.5 kg/h, saturated liquid at 1100
kPa(a)), the low end of SRC-4's 4 to 8 %, because the make-up is demineralised (below 1 uS/cm,
demineralised-water-1). No flash recovery. Its dissolved solids and the boiler water chemicals
(phosphate or polymer, oxygen scavenger, amines) are not in the balance: their dosing is not
sourced (an emission exclusion and a system-boundary exclusion, D-008). TODO: derive the blowdown
from a feedwater analysis and a boiler water limit.

## D-006 Burner, air and fuel (2026-12-03)
Decision: natural gas taken as pure methane (ASSUMED), burnt completely in 15 % excess air
(SRC-2's table row, 3.0 % O2 dry; the dataset gives 3.01 %) as a conversion step R101 (core's
model from the ideal-gas data of SRC-7: flue gas S13 and its heat Q1 to the water side, less the
shell loss Q2). Dry air at 15 degC (U.S. Standard Atmosphere 1976 composition; argon 0.00934 with
the CO2 and traces lumped as argon, 0.009684). The fan's input heats the air by 3.1 K (S11).

Why methane: the shared `natural-gas` entry (lci/mappings.yaml) counts the fuel by mass as
methane (natural-gas-kg proxy, 0.7175 kg/m3); a sourced pipeline gas (e.g. NETL's, as
power-generation-1 uses) would be converted to volume with methane's density and its LHV per kg
would differ, so the two would not agree. TODO with a natural gas grade in the registry.

CO, unburnt methane, NOx, N2O and PM are not in the balance; they are emission estimates (D-008).

## D-007 Feed pump and fan (2026-12-03)
Decision: feed pump from 120 to 1250 kPa(a) (steam pressure plus 150 kPa for the feed valve and
the boiler, ASSUMED) at 0.60 (ASSUMED): 13.58 kW; forced-draught fan 2.5 kPa (burner, furnace and
flue path of a packaged boiler, ASSUMED) at 0.65 (ASSUMED): 21.59 kW. Together 1.759 kWh per t of
steam (Tier 1: 1.601, which had no deaerator steam to pump). Controls, lighting and the burner's
ignition are not counted. TODO a source (benchmarks/steam-and-heat.yaml records none found).

## D-008 Preliminary gate-to-gate LCI and its links (2026-12-03)
Decision: `cheme assess lca --write` from the flowsheet (lca/lca.yaml), per 1 t of steam, keeping
what consumers link: the dataset id, the product key `product:steam` in kg and the registry grade
steam/mp-11bara. The Tier 1 dataset of the same product is removed (its sources are SRC-4, SRC-5
and SRC-6 here). Links in the Atlas build:
- feed:DMW (registry water): the Atlas market of demineralised water (demineralised-water-1);
- feed:NG: the shared natural-gas entry by mass, `atlas: false` (lca/mappings.yaml: hda-1's fuel
  gas, the only Atlas producer of the slug methane, is not natural gas);
- feed:POWER: grid electricity, medium voltage; product:BD: wastewater, with prefer_atlas the
  library's utility-wwtp;
- the combustion emissions: CO2 and water vapour from the balance; NOx, CO, CH4, N2O and PM2.5
  from SRC-5 by the fuel's HHV input (69.29 GJ/h), as the Tier 1 dataset, now as core's
  emission estimate `boiler-combustion` (add: true). The carbon of CO, CH4 and PM is not taken
  out of the CO2 (complete combustion in the balance), so the CO2 is about 0.15 % high
  (Tier 1 took it out).
- PM2.5 has no CAS number, so core cannot name its elementary flow (L-3): the shared biosphere
  entry `PM2.5` added to lci/mappings.yaml links it, as the Tier 1 dataset did.

Consumers: acrylic-acid-1, polypropylene-1 and styrene-1 pin this dataset by path in their own
lca/mappings.yaml; the path moved from `lca/datasets/steam-mp-11bara-natural-gas-boiler.yaml` to
`lca/dataset.yaml` in the same change. Their own LCA (`cheme assess lca --check`) does not read
it.

What changes per t of steam (Tier 1 0.2.0 -> Tier 2 0.3.0): natural gas 61.89 -> 62.44 kg (+0.9
%), CO2 169.54 -> 171.28 kg (+1.0 %), make-up 1041.7 -> 1068.6 kg (+2.6 %, the deaerator vent),
blowdown 41.7 -> 49.6 kg (4 % of a feedwater that now includes the deaerator steam), electricity
1.601 -> 1.759 kWh (+9.8 %), NOx 0.1448 -> 0.1460 kg, water vapour to air 139.0 -> 159.2 kg.

Gaps (exclusions, not zeros): boiler water chemicals, SO2 and trace species, start-up, gas leaks,
infrastructure (lca/lca.yaml).

## D-009 Id and family (2026-12-03)
Kept: id `utility-steam-ng-boiler`, family steam-and-heat, coverage entry steam-generation (tier
1 -> 2), publication public CC-BY-4.0.

## D-010 Hazard screening (2026-12-03)
Concept-stage screening, not a HAZOP:
- natural gas at the burner: flammable; a gas-fired boiler needs a burner management system with
  a pre-ignition purge of the furnace, flame supervision and a double block and vent on the gas
  train, as the codes for gas-fired boilers require; a fuel-rich flame or a lost flame with gas
  flowing is the main explosion scenario;
- low water in the drum: overheating of the tubes; low-water cut-out and feedwater level control;
- overpressure: the boiler's safety valves sized for the full firing rate;
- the deaerator vent releases steam and the stripped O2/N2/CO2 to atmosphere at a safe height:
  hot, not flammable; the blowdown is saturated water at 184 degC, flashed in a blowdown vessel
  before the drain;
- flue gas: CO and NOx at the stack; combustion air without trim gives CO.
Nothing here is a design of these safeguards.

## Method and dependency table

| quantity | how | provenance |
|---|---|---|
| flue gas S13, heat to the water side Q1 | core conversion step R101 | calculated |
| pump outlet S5 flow, header split S8, air after the fan S11 | core pass-through and splitter | calculated |
| water and steam states, deaerator, blowdown, fuel, stack temperature, powers | scripts/balance.py (IAPWS-95) | assumed, script named |
| NOx, CO, CH4, N2O, PM2.5 | lca/lca.yaml emission estimate (SRC-5) | estimated |

## Core features used (core 1.13.0)

Conversion step with heats of reaction and ideal-gas data (duty written by propagate, ADR 0059),
pass-through and splitter propagation, emission estimates (combustion, add), utility terminals
with carriers, `cheme assess lca --write` with dataset documentation.

## Core limits hit (each a candidate core issue)

- L-1 No property package for water and steam: the deaerator, the drum and the feed pump's states
  come from scripts/balance.py (IAPWS-95 via CoolProp). Core issue #414 covers the water-steam
  steps; a comment for this case (a deaerator with a vent share, a steam-raising step from the
  burner's Q1) was prepared but could not be posted (permission denied in the run).
- L-2 Core writes a `carrier` only for an energy terminal: the steam product counted in kg gets
  none, so the Atlas build would lose the operating range (steam at 11 bar(a) or below). Worked
  around in the library: the build takes the carrier from the registry grade (library ADR 0044).
  Candidate core issue (not opened: permission denied for core in the run).
- L-3 An elementary emission without a CAS number (particulate matter) cannot be named by
  `elementary.flow` (cheme.lca-elementary): PM2.5 is `missing` here and linked by the shared
  biosphere entry. Candidate core issue (not opened, as L-2).

## Open inputs

A boiler test or vendor data for the efficiency and the shell loss; the site's condensate
return; a feedwater analysis for the blowdown; the boiler water treatment programme; a sourced
pipeline gas composition with its sulfur (SO2).
