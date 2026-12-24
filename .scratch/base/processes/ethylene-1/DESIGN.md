# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Numbers live in the YAML files (`process/`, `lca/`) and in `scripts/balance.py`; this file keeps
the reasons. Stream table: `cheme process streams --md` (generated, not copied here).

Run of 2026-10-28 (agent, issue ChemE-as-Code/process-library#176): library base commit
`11d50ef`, cheme-as-code 0.8.0 (pyDEXPI 2.1.0). Stage: concept. Nothing here is reviewed.

## Source register

| id | source | locator | read | use |
|---|---|---|---|---|
| BREF | Falcke et al. (2017) Best Available Techniques Reference Document for the Production of Large Volume Organic Chemicals, JRC109279, EUR 28882 EN, doi:10.2760/77304 (EU, reuse with attribution) | ch. 3 Lower olefins: §3.2.2.4 (fractionation schemes), Table 3.3 (once-through furnace yields, p. 133), §3.2.3.1 (decoking), Table 3.4 (furnace emissions to air), §3.3.1.4 (fugitive VOC), §3.3.4 (energy), §3.3.4.2 (steam/feed ratio), ch. 13 Table 13.1 (BAT-AELs NOx, CO) | full text read for these sections | furnace yields (D-005), emission factors (D-017), energy check (D-018) |
| IPCC | 2006 IPCC Guidelines for National GHG Inventories, Vol. 2, Ch. 2, Table 2.3 | natural gas, manufacturing industries: CH4 1 kg/TJ, N2O 0.1 kg/TJ | default values (known table, not re-fetched in this run) | CH4/N2O of the firebox, proxy (D-017) |
| ULL | Zimmermann, Walzl: Ethylene, Ullmann's, doi:10.1002/14356007.a10_045.pub2 | - | not read (lead from the issue) | none yet |
| OLE | skill `tech-petchem-olefins` (Speight 2011, ch. 11) | coil outlet 800-880 C, CGC discharge 17-35 bar | skill text | ranges for D-004, D-008 |
| CORE | `cheme chemistry library ethane_cracking --add` (C2H6, C2H4, H2, C3H8, CH4) and `cheme chemistry thermo NAME --fit 298.15,1200` (the others), on the chemicals 1.5.2 and thermo 0.6.1 packages of core's environment (open-source, MIT; the versions core 0e85885 pins): gas formation enthalpies from chemicals' Active Thermochemical Tables 1.112 data (`ATCT_G`; C4H6's from its packaged CRC Handbook table); standard entropies from chemicals' packaged CRC Handbook table `heat_capacity.CRC_standard_data` (CRC Handbook of Chemistry and Physics, 2014 edition as chemicals cites it; a licensed book, not read here) or, for five components, its packaged Yaws table `Hfg_S0g_YAWS_data` (C. L. Yaws, Thermophysical Properties of Chemicals and Hydrocarbons; a licensed book, not read here); critical constants by chemicals' `HEOS` method; ideal-gas cp/R polynomials fitted to thermo's TRCIG correlation (coefficients from Kabo and Roganov, Thermodynamics of Organic Compounds in the Gas State, TRC 1994; not read here), H2O's to thermo's HEOS_FIT, and N2's and O2's to thermo's default for them (HEOS_FIT in thermo 0.6.1; materials.yaml does not print it) | printed per component with its method in process/materials.yaml | open-source packages queried; single values, facts only (library ADR 0037) | reactor duties, firebox balance, all sensible heats of scripts/balance.py |
| THERMO | thermo 0.6.1 (open-source, MIT; the version core 0e85885 pins), `Chemical(CAS, T).Hvapm` in scripts/balance.py `hvap()`: molar heat of vaporization by thermo's default method, HEOS_FIT for every component and temperature used (checked with `.EnthalpyVaporization.method`, 2026-11-19). HEOS_FIT is thermo's own polynomial fit to the published reference Helmholtz equations of state of each fluid, evaluated, thermo states, with NIST REFPROP; the reference equations were not read here | values used (kJ/mol): H2O 43.344 at 313.15 K (quench, Q201, Q302, Q304); CH4 7.141 at 140 K (demethaniser condenser); C2H6 10.544 at 258.15 K (T501); C2H4 9.200 at 243.15 K (T502); C3H6 12.264 and C4H6 19.590 at 318.15 K (T601/T602, T603); at 200 K for the chilling train: C2H4 12.132, C2H6 14.069, C2H2 15.979, C3H6 19.600, C3H8 20.112, C3H4 21.686, C4H6 25.777, C4H8 25.266, C4H10 25.794, C6H6 39.197 | open-source package queried; single values, facts only (library ADR 0037) | condenser and reboiler duties Q501-Q606, chilling train Q401, quench and interstage condensation (D-007, D-008, D-014), hence feed:LPS, the refrigeration power and part of product:CW |
| COOLPROP | CoolProp 8.0.0 (open-source, MIT; core's environment), `PropsSI(..., "Water")`: IAPWS-95 (Wagner and Pruss 2002, J. Phys. Chem. Ref. Data 31, 387, as CoolProp implements it; not read here) | water saturation pressure and temperature, and enthalpies of BFW, saturated and superheated SHP steam (11500 kPa(a), 520 C) and of the dilution steam, at the conditions in scripts/balance.py | open-source package queried; single values, facts only | SHP steam export Q102/Q103 (product:HPS, D-007), dilution steam generator Q210 (D-004), quench water saturation |

No figure, table or text of a source is copied; values are restated with their locator.

## D-001 Route: ethane steam cracking (2026-10-28)
Decision: ethane feed, molecular components only.
Reason: the issue recommends a molecular ethane brief unless a traceable naphtha assay exists.
None was found in this run. Ethane needs no pseudocomponents (core's support for naphtha
assays is recent and cannot enter `simulation.yaml`), and core's reaction library has
`ethane_cracking`. The BREF gives sourced once-through yields for ethane.
Rejected: naphtha. It would need a sourced assay, a much larger yield slate (aromatics, fuel
oil) and pseudocomponents. It stays a later case (`ethylene-2`).
Consequence: propylene is a minor co-product (2.6 % of the ethylene) and there is no pyrolysis
fuel oil. The BREF gives no C7+ yield for ethane, so no fuel oil is invented. This deviates
from the issue's co-product list on purpose.

## D-002 Capacity, hours, product grades (ASSUMED)
1000 kt/a polymer-grade ethylene, 8000 h/a (125 t/h): a world-scale single cracker, chosen
here, not a client figure. Ethylene 99.95 mol% (ethane the only modelled impurity), propylene
99.5 mol%. The acetylene, CO, CO2, H2 and oxygenate limits of polymer grade are not modelled.

## D-003 Feed (ASSUMED)
Purity ethane: 96.8 mol% C2H6, 2.5 % C3H8, 0.5 % CH4, 0.2 % CO2, 3000 kPa(a), 40 C. No
pipeline specification was sourced. Sulphur and the DMDS doping are not modelled.

## D-004 Furnace conditions
Coil outlet 840 C (inside the 800-880 C range of OLE and core's 1073-1173 K library window),
200 kPa(a) (ASSUMED, inside the 150-250 kPa(a) window), dilution steam 0.30 kg/kg hydrocarbon
(ASSUMED). The BREF (§3.3.4.2) only says ethane runs below the 0.85 of liquid feeds.

## D-005 Furnace model: sourced once-through yields as a conversion model
Decision: H101 (ethane coils) uses ten formation reactions from ethane. Their conversions
(`process/reactions.yaml`) are computed by `scripts/balance.py` so that pure ethane gives the
BREF Table 3.3 ethane column: 70 % conversion; wt%: H2 4.3, CH4 4.2, C2H2 0.4, C2H4 56,
C2H6 30, propadiene 0.1, C3H6 1.0, C3H8 0.2, butadiene 1.6, butylenes 0.2, butane 0.2,
C5/C6 1.8. A separate coil H103 (block CRK3) cracks the recycled propane with three reactions
that reproduce the ethylene (40.9), propylene (11.5) and ethane (3.6 wt%) yields of the propane
column. Its conversion is 82 % instead of the BREF 95 %; the rest of the propane recycles.
Lumps: C5/C6 as benzene (pyrolysis gasoline), propadiene for MAPD, 1-butene for butylenes.
Because the lumps are hydrogen-poor, the hydrogen yield comes out at 4.39 instead of 4.3 wt%,
so that hydrogen balances.
Why separate coils: propane reactions are linear combinations of the ethane set (12 species,
2 elements: rank 10). In one step or block the balance check cannot find unique extents. Recycle
furnaces for C3 are also common practice. At recycle to extinction the propane ends up at the
same products either way.
Basis: a sourced conversion/yield model, not kinetics; no severity response. Coke, CO and the
steam-reforming side reactions are not modelled (no sourced yield).
Consequences (review 2026-10-28-pfd-lci-review#8): the propane of the fresh feed (2.5 mol%)
passes the ethane coils uncracked (propane rises across H101 because the ethane set also makes
some) and is cracked only in H103 after the C3 splitter. H103 reproduces only three BREF propane
yields; the remaining carbon goes to CH4 (25 wt%) with 0.3 wt% H2 and no C4+, so its H2 and
C4+ slate is not the BREF's. The effect is small: the propane coil sees 7.6 t/h of 225 t/h
hydrocarbon feed.

## D-006 Balance method
`scripts/balance.py` (run with `cheme run`) converges the ethane and propane recycles and the
firebox heat balance and writes the stream values. Separators and columns are specified splits.
Feeds, separator outlets and duties are typed into `process/flowsheet.yaml` as ASSUMED with the
script as source. Mixers, the furnace coils, the hydrogenation reactors and the firebox are
recalculated by `cheme process propagate --fill` (provenance calculated) and agree with the
script. `cheme process reactors` reproduces the script's duties: H101 372.2 MW, H103 9.5 MW,
H102 -586.6 MW (= coils + convection steam + 1.5 % casing loss). Since D-019 the convection
steam Q102 is written by cheme from H102's model, less the coils and the casing loss Q105.
Temperatures and pressures are design choices.

## D-007 Heat recovery, quench and dilution steam (ASSUMED)
TLE outlet 350 C; SHP steam at 11500 kPa(a), 520 C from BFW at 115 C. BFW preheat and
superheat happen in the convection section, evaporation in the TLE: 416 t/h, exported (D-015).
The quench tower cools to 40 C at 150 kPa(a); its heat goes to cooling water. The usual use of
quench water heat for reboiling and DSG preheat is not credited. All process water (quench,
CGC drums, dryer) returns to the stripper/DSG on MP steam (1800 kPa(a)) and makes 0.30 kg/kg
dilution steam at 800 kPa(a). 3 % is blown down and replaced by BFW. Dissolved oil and
hydrocarbons are not modelled.

## D-008 Cracked gas compression and drying (ASSUMED)
Five stages, 150 to 3600 kPa(a) (ratio 1.89 per stage, inside OLE's 17-35 bar(g)),
intercooling to 40 C, isentropic efficiency 0.78, ideal gas. The caustic tower sits after
stage 3. The knock-out drums remove water only (no hydrocarbon condensate). The dryers remove
all water. Regeneration gas and heat are not modelled.

## D-009 Caustic wash (ASSUMED)
CO2 + 2 NaOH -> Na2CO3 + H2O, complete. Fresh caustic 10 wt% at 3 mol NaOH per mol CO2. Spent
caustic goes to treatment outside the boundary. H2S, red oil and dissolved hydrocarbons are not
modelled. NaOH comes from the library's chlor-alkali-1 (boundary feed).
The 3:1 ratio has no source: it is an ASSUMED excess (one third of the NaOH leaves unused), and
the feed CO2 (0.2 mol%, D-003) is ASSUMED too. Together they set about 9 kg NaOH and 95 kg spent
caustic per t ethylene with mass allocation (10 kg and 104 kg unallocated; 8.5 kg and 88 kg with the exergy allocation of D-020 and D-021, lca/inventory.csv), so both LCI exchanges (feed:CAUSTIC, product:SPENTCAUSTIC) are flagged
in `lca/lca.yaml` as upper-bound assumptions (review #9).

## D-010 Separation sequence and splits (ASSUMED)
Front-end demethaniser (named in the BREF §3.2.2.4 as one of three schemes): all H2 and CH4
overhead with 0.3 % of the ethylene. A cold box gives 95 mol% H2 for the converters; the rest
goes to fuel. Deethaniser and depropaniser are sharp splits. The C2 splitter has a
pasteurisation vent (all H2/CH4 and 0.2 % of the ethylene, to fuel); its bottoms carry
1 mol% ethylene back to the furnace. The C3 splitter bottoms carry 5 mol% propylene. The
debutaniser gives crude C4 overhead and pyrolysis gasoline as bottoms.
Rejected for now: front-end deethaniser/depropaniser with front-end hydrogenation. It may save
energy (BREF §3.3.4.3) but needs a hydrogenation model of the full cracked gas.

## D-011 Acetylene and MAPD hydrogenation (ASSUMED)
Tail-end, adiabatic (declared in `process/simulation.yaml`). 80 % of the acetylene to
ethylene and 20 % to ethane; 90/10 for MAPD to propylene/propane. H2 is fed at 1.5 mol per mol
alkyne. No selectivity was sourced: these are placeholders to replace with catalyst data.

## D-012 Thermodynamics and the gated energy balance
No core property package covers C2+ hydrocarbons (`air-pr-chemsep`, `syngas-pr-vapor` only),
so `cheme process props` fills nothing. DWSIM simulation is not qualified for this mixture,
and the stream energy balances are "not evaluable" in `cheme process energy`.
Gated step: the energy closure of the separation train and an equilibrium-stage design of the
columns (relative volatilities, stages, reflux) wait for a qualified Peng-Robinson/SRK
package for light hydrocarbons in core. The reactor and firebox energy closure is
evaluated by core on ideal-gas data (D-006). The LCI "energy closure 57.8 %" of
`cheme assess lca --balance` counts only utilities, not the fuels' LHV, and does not measure the
plant's heat balance.

## D-013 Fuel system and firebox (ASSUMED)
Tail gas (87 mol% H2), the C2 and C3 vents and a natural-gas make-up (95 % CH4) are burnt with
15 % excess air (3.2 vol% O2 dry). The stack is at 120 C and the casing loss is 1.5 % of the
LHV (9.16 MW, its own energy stream Q105 to the ambient air since D-019). The natural-gas make-up (9.6 t/h) closes the firebox heat balance. Fired duty is 611 MW
LHV = 17.6 GJ/t ethylene. There is no fuel gas export: the fuel gas co-product is used in the
furnaces.

## D-014 Refrigeration, columns, utility levels (ASSUMED)
Column duties are (R+1) x distillate x heat of vaporisation (thermo's HEOS_FIT, source THERMO). Reflux ratios: deethaniser
1, C2 splitter 4, depropaniser 1, C3 splitter 15, debutaniser 1. The deethaniser,
depropaniser, C3 splitter and debutaniser reboilers run on LP steam 450 kPa(a). The C2
splitter (T502) and demethaniser (T401) reboilers are not modelled: in a real cracker they are
heated by condensing refrigerant or by cracked-gas chilling, but neither duty is in the
flowsheet and nothing is credited against the refrigeration load. Refrigeration loads are the
chilling train (70 % of the condensation at the propylene level), the demethaniser, deethaniser
and C2 splitter condensers, charged in full to K701. COP is 60 % of Carnot per level,
condensing at 40 C. Cooling water 25/35 C.
The condenser duties use the pure key component's latent heat (ethane for the deethaniser,
whose overhead is 67 mol% ethylene near its critical point; ethylene for the C2 splitter).
Upper bound (review 2026-10-28-pfd-lci-review#2): the refrigeration shaft power (Q402,
78.3 MW, about twice the CGC's 40.6 MW, whereas the CGC is normally the largest machine of an
ethane cracker) is therefore a conservative upper estimate, and so is feed:POWER
(0.87 kWh/kg ethylene with mass allocation, 91.6 %, 0.81 kWh/kg with the exergy allocation of
D-020 and D-021, 84.6 %; 0.95 kWh/kg unallocated, i.e. the 3.42 GJ/t of D-018). Crediting the T401/T502 reboilers and using mixture latent heats waits for
the qualified property package (D-012).

## D-015 Machine drives in the inventory
The CGC (40.6 MW) and refrigeration compressors (78.3 MW) are shown as electric motors
(feed:POWER) and the SHP steam as an export (product:HPS, 337 MW of steam enthalpy). A real
cracker drives them with SHP steam turbines, which would net most of the export against the
power. Keeping both gross exchanges makes the inventory transparent; the netting is a later
design choice.
Consequence for the LCI (review #3, until D-020): the SHP export carried no burden. It is outside the mass
allocation, while the fuel that preheats and superheats it (convection duty Q102, 196 MW, about
32 % of the 611 MW fired) and that fuel's CO2 were allocated to the hydrocarbon products, and
the compressors are charged again as grid power. Since D-020 the steam is a co-product of the
exergy allocation and takes its share (8.1 %, D-021). The CO2 and power per kg ethylene are
therefore both gross. This is stated next to the CO2 figure in `process.yaml` and in the
allocation `source:` of `lca/lca.yaml`. Still open as scenarios: netting HPS against POWER
(steam-turbine drives) or crediting the export by substitution.

## D-016 Preliminary gate-to-gate LCI
Functional unit 1 kg polymer-grade ethylene at the gate. Every foreground exchange comes from
the flowsheet (feeds, products, energy streams). In this folder's cheme LCI every background is
left unmapped (`missing:` names the activity to link: ethane from NGL fractionation, natural gas, grid
electricity HV, site MP/LP steam from utility-steam-ng-boiler, cooling water from
utility-cooling-tower, NaOH from chlor-alkali-1, wastewater treatment from utility-wwtp).
These are gaps, not zeros (ADR 0022). Mass allocation over ethylene, propylene, crude C4 and
pyrolysis gasoline was proposed (ethylene share 91.6 %); D-020 replaced it with an exergy
allocation that includes the exported steam (ethylene share 84.6 %, D-021). `lca/inventory.csv` is per functional
unit with the allocation applied to the inputs and emissions, while the co-products are
listed unallocated; `lca/dataset.yaml` (per hour) is the unallocated dataset (corrected after
review #1). `lca/mappings.yaml` holds the overrides for the library's Atlas build: the steam
bought in (MPS, LPS), counted as heat in kWh, uses the library's `steam-heat` entry instead of
the mass-based `steam` slug (as hda-1 and nitric-acid-1 do), and since the mapping step of
2026-11-01 (ADR 0026) feed:NATGAS links to the shared `natural-gas` proxy. The exported SHP steam
(product:HPS) has no override: a positive technosphere exchange is a consumption, so
`steam-heat` would book the 337 MWh/h export as steam bought in (2.47 kWh/kg ethylene after mass allocation, about 3.7
times the MPS and LPS the plant buys; corrected 2026-11-19, as acrylonitrile-1 did). Its steam
row under `chemistry.outputs` in process.yaml has no `inventory_key` either, on purpose: with one,
the Atlas build gives product:HPS the registry slug `steam`, which is counted by mass (kg), and
refuses the kWh exchange (as formaldehyde-1 found). It was a
reported gap in the Atlas build until D-020 made it a co-product of the allocation. Mass allocation departed from the library's WBCSD price-ratio
hierarchy because no co-product prices are set at concept stage (stated as
`allocation.deviation`); the exergy allocation of D-020 is the library's own rule for exported
steam (ADR 0056) and needs no deviation. The zero flue-gas
C2H4 and C2H6 are elementary emissions to air, not `free`. An unburnt hydrocarbon is not
burden-free, and the library's pass-through list does not hold them. At zero amount they are
reported gaps without a GWP factor.
Registry entries: ethylene, propylene, ethane, sodium-hydroxide, crude-c4, pyrolysis-gasoline,
carbon-monoxide and nitrous-oxide now exist in chemicals/chemicals.yaml (ADR 0028), and natural
gas links through the shared proxy of lci/mappings.yaml. Still missing: nitrogen-oxides.

## D-017 Emissions not carried by streams
Firebox: activity 2199.3 GJ/h LHV; flue gas 239.3 Nm3 dry at 3 % O2 per GJ (balance script).
NOx 100 mg/Nm3 is the upper end of the new-furnace BAT-AEL (BREF Table 13.1), giving
23.9 g/GJ. CO 50 mg/Nm3 is the upper end of the indicative 10-50 (Table 13.1 note 3), giving
12.0 g/GJ. Dust 7.1 mg/Nm3 is the upper end of Table 3.4, giving 1.7 g/GJ. CH4 1 g/GJ and N2O
0.1 g/GJ are IPCC defaults for natural gas, used as a proxy for the H2-rich fuel. A high-H2
fuel tends to raise NOx (BREF §3.3.1.1.1).
Open, not quantified: decoking (CO, CO2, dust), fugitive VOC (BREF: 30-1925 t/a per plant),
SO2 from sulphur doping, non-routine flaring, effluent loads. Each is declared in
`emission_exclusions` with its reason, not as negligible.

## D-018 Plausibility checks
- Ultimate ethylene yield 0.788 kg/kg fresh feed (S101, 95.8 wt% ethane), 0.82 kg/kg ethane.
- Fired fuel 17.6 GJ/t ethylene against the BREF's 13.5-16.2 GJ/t for the cracking section
  (§3.3.4, ethane and naphtha together). Ours is somewhat higher; it includes SHP superheat and
  BFW preheat.
- Shaft power 3.42 GJ/t (electric drives, CGC plus refrigeration). At a power-plant efficiency
  of 35-40 % this is 8.6-9.8 GJ/t primary, at or below the lower end of the BREF's
  9.8-12.5 GJ/t. The comparison is loose: the BREF range covers compression and separation
  including steam and refrigeration, ours is shaft power only, and the refrigeration part is
  an upper estimate (D-014).
- Furnace CO2 0.472 kg/kg ethylene unallocated; 0.433 kg/kg ethylene with mass allocation
  (91.6 %), 0.400 kg/kg with the exergy allocation of D-020 and D-021 (84.6 %), which gives the exported
  SHP steam its share of the fuel (D-015).

## D-019 Casing loss as its own stream; convection duty from core's model (2026-11-12)
Context: since core 1.9.0 (its ADR 0059) a conversion step's model gives the duty of its heat
stream and counts its other energy streams as work. The firebox H102 burns the fuel S802 with
the air S803 to the flue gas S804. Its enthalpy change is -586 554.2 kW on the elements basis,
ideal gas, and its other energy streams take 381 708.7 kW out to the coils (Q101 372 194.5 kW,
Q104 9 514.2 kW). For the convection steam Q102 the model left 204 845.5 kW against the typed
195 682.0 kW, and `cheme.process-duty` warned (issue #396). The gap, 9 163.5 kW, is the
casing loss of D-013: scripts/balance.py closes the firebox with 1.5 % of the fired 610.92 MW
LHV lost through the casing (9 163.8 kW), which the model did not know.
Decision: the hand value holds a loss the model leaves out, so the stream is split. The casing
loss is its own assumed energy stream Q105 (H102 to a new terminal AMBIENT, utility kind
`other`, so it is not a heat utility), 9 163.8 kW from scripts/balance.py. H102 names
`energy_port: hps`, and the model's heat less the coils and Q105 goes on Q102. The typed Q102
is removed and `cheme process propagate --fill` writes it; scripts/balance.py keeps its
convection steam as a printed cross-check and no longer gives Q102 in its balance output.
Result: Q102 = 586 554.2 - 381 708.7 - 9 163.8 = 195 681.7 kW, written as 195 682.0 kW
(calculated), the same as before. SHP steam export, fuel and CO2 are unchanged. The inventory
gains the casing loss, product:AMBIENT, 0.0671 kWh per kg ethylene, free (heat to the air
carries no burden, lca/lca.yaml).
Rejected: taking the model's 204 845 kW (it would export the casing loss as steam, 4.7 % more
than the convection section raises); dropping the casing loss (the natural-gas make-up that
closes the firebox would then be overstated against the steam).

## D-020 Exergy allocation including the exported SHP steam (2026-12-13)
Context: the library's system model treats exported steam as a co-product, allocated by energy
or exergy and never credited (docs/system-model.md section 2). Library ADR 0056 settles it as
exergy, so the 337 MW SHP export no longer leaves without a burden (D-015, D-016).
Decision: `lca/lca.yaml` allocates by exergy over ETHYLENE, PROPYLENE, CRUDEC4, PYGAS and HPS.
The steam's exergy per kWh is computed by core from its carrier (D-021: the Carnot factor of
the mean temperature of raising it from BFW, 0.477, not the 0.62 of the 520 C supply
temperature this entry first stated). Each hydrocarbon
product's standard chemical exergy (kJ/kg) is computed from its stream composition: the
ideal-gas formation enthalpy and absolute entropy of each component (the chemicals package
1.5.2) with the element exergies of Szargut, Morris and Steward (1988, reference environment
model II, 298.15 K), gas-phase basis, mixing and condensation terms neglected (about 1 %).
Ethylene 48 524, propylene 47 581, crude C4 46 537, pyrolysis gasoline 42 246 (taken as
benzene). Shares (lca/results.md, since D-021): ethylene 84.6 %, propylene 2.2 %, crude C4
2.8 %, pyrolysis gasoline 2.3 %, SHP steam 8.1 %. Per kg ethylene: CO2 0.400 kg, power
0.805 kWh (lca/inventory.csv).
The library build (lci/mappings.yaml) uses the same method (rule physical-exergy); the steam has
no `inventory_key`, so it does not become an Atlas supplier of `steam` to other plants.
Rejected: energy allocation (it weighs 1 kWh of heat as 1 kWh of chemical energy and would give
the steam 16 %); keeping the steam outside the allocation (a burden-free export, against the
system model); a substitution credit (the library's cut-off model gives none).

## D-021 The steam's exergy: mean temperature of raising it from the BFW (2026-12-17)
Context (issue #1893): D-020, process.yaml, lca/lca.yaml and lci/mappings.yaml stated 82.6 % to
ethylene and 10.3 % to the steam (CO2 0.390 kg/kg, power 0.79 kWh/kg). Those shares follow from
an exergy of 0.624 kWh per kWh of steam, the Carnot factor of the 520 C supply temperature. The
generated lca/results.md and inventory.csv said 84.7 % and 8.0 % (CO2 0.40005 kg/kg, power
0.8055 kWh/kg): the pinned core (core ADR 0105, the fix library ADR 0056 proposed) computes the
exergy of exported steam as the Carnot factor of the mean temperature Tm = dh/ds of raising it
from feed water, and, with no return temperature on the HPS utility, took core's default feed
water of 105 C (ASSUMED there, a deaerator outlet): Tm 566.11 K, 1704.0 kJ/kWh. The prose was
written from the supply temperature and not updated when the core pin moved.
Decision: the mean-temperature exergy is the right one. The 337 MW of product:HPS are the heat
taken up from BFW to 520 C steam, most of it well below 520 C, and ADR 0056 already names the
supply-temperature factor an upper bound for superheated steam. The HPS utility in
process/flowsheet.yaml now states `return_temperature` 388.15 K, the 115 C BFW of D-007 and
scripts/balance.py (BFW_T), so core raises the steam from the same feed water as the kWh it
counts. Tm = 570.03 K, 0.4770 kWh of exergy per kWh, 1717.04 kJ/kWh (calculated by core,
IAPWS-IF97; checked by hand with CoolProp IAPWS-95 at 11.5 MPa, 115 C liquid to 520 C: same
value). Regenerated: ethylene 84.6 %, propylene 2.2 %, crude C4 2.8 %, pyrolysis gasoline 2.3 %,
SHP steam 8.1 %; per kg ethylene CO2 0.3998 kg (was 0.40005 generated, 0.390 stated), power
0.8050 kWh (was 0.8055 generated, 0.79 stated), climate change 0.4007 kg CO2-eq (was 0.4009).
The prose now quotes the generated numbers.
Rejected: keeping core's 105 C default (it disagrees with the 115 C BFW from which the steam's
kWh are counted; the difference is 0.06 points of share); the supply-temperature Carnot factor
(an upper bound that overstates the steam's exergy by 31 %).

## Open inputs and next stage
Sourced feed specification and capacity; sourced hydrogenation selectivities; a coke make and
decoking schedule; quench and dilution steam heat integration; drive choice (D-015); a
qualified property package for columns and the energy balance. Next stage: basic
engineering of the separation train with simulated columns once core's property-package qualification allows. Before that:
link the LCI backgrounds (library processes first).
No stage sign-off (review #10): this case study is not taken to a concept sign-off in this
issue. The concept gate `layout-plot-plan` (and the basic and detail gates for P&IDs, layout,
lifting, MTO and datasheets) fail on purpose because the plot plan, P&IDs and layout are outside
its scope; `cheme check --stage concept --write` would be refused until a plot plan exists.
