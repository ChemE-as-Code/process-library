# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Flaring of methane-rich waste gas, a library utility (process-library#45): the Atlas's flaring
service per kg of gas. Upgrade of the Tier 1 dataset (methane burnt at an ASSUMED 98 %, no
purge, pilot, CO or NOx, 2026-11) to a concept entry: design basis, a flowsheet solved by core
with closed mass and element balances, a balance script for the design rules core does not
have, and the Atlas LCI dataset written from the flowsheet. Out of scope: P&IDs, layout, HAZOP
(relief and flare load study), radiation and dispersion, TEA (concept stage). Starting point
2026-12-03: library `main` 13392768, cheme-as-code 1.13.0.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US EPA (2018) AP-42, Compilation of Air Emissions Factors, 5th ed., Vol. I, section 13.5 Industrial Flares (02/18), https://www.epa.gov/sites/default/files/2020-10/documents/13.5_industrial_flares.pdf | p. 13.5-1/2: a flare system has a header, knock-out drum, seal or purge gas, burner and stack, gas pilots and ignitor, and, if required, steam or air injection; natural gas, fuel gas, inert gas or nitrogen serve as purge gas; p. 13.5-3: combustion efficiency 96.5 % is generally taken as equivalent to 98 % destruction efficiency; waste gases with methane, hydrogen, CO and ammonia usually burn without smoke, heavier hydrocarbons tend to smoke and need steam or air; normal process blowdowns 450 to 900 kg/h; "Properly operated flares achieve at least 98 percent destruction efficiency", hydrocarbon emissions below 2 % of the hydrocarbons in the gas; p. 13.5-4: hydrocarbons above methane (C-to-H above 0.33) tend to soot; Table 13.5-1: THC (elevated flares) 0.14 lb/10^6 Btu (net heating value), NOx 0.068 lb/10^6 Btu (gross heating value), rating B, from tests with crude propylene; soot 0 ug/L for non-smoking flares, 40 lightly, 177 average, 274 heavily smoking; Table 13.5-2: CO 0.31 lb/10^6 Btu (net heating value), "Poorly", for well-operated steam- and air-assisted flares on a variety of vent gases | read; US government work, public domain | D-002, D-004, D-005 |
| SRC-2 | US EPA (2019) EPA Air Pollution Control Cost Manual, Section 3.2, Chapter 1 Flares, 7th ed., https://www.epa.gov/sites/default/files/2019-08/documents/flarescostmanualchapter7thedition_august2019vff.pdf | section 1.1: a flame present at all times, the pilot monitored by a thermocouple; non-assisted flares at 200 Btu/scf (40 CFR 60.18) or 270 Btu/scf (63.670) net heating value at least; section 1.3.2 and Table 1.1: tip velocity below 60 ft/s whatever the heating value (option 1), the tip sized at 80 % of the allowed velocity, D_min = 1.95 (Q/V_max)^0.5 (eq. 1.5), commercial sizes 1 in, 2 to 24 in in 2 in steps, 6 in steps above; section 1.3.3: at least 30 ft of stack, height from radiation; section 1.3.4: seals need 0.001 to 0.04 ft/s of purge at standard conditions, the conservative 0.04 ft/s over the tip's area (eq. 1.8); section 1.3.5: 70 scf/h per pilot of about 1000 Btu/scf gas, one pilot up to 10 in, two for 12 to 24 in (Table 1.3); section 1.3.6: some gases burn smokeless without steam, typically 0.01 to 0.6 lb steam per lb gas; eq. 1.10: 385.3 scf per lb-mol | read; US government work, public domain | D-002, D-003, D-004 |
| SRC-3 | Cox, J. D., Wagman, D. D. and Medvedev, V. A. (1989) CODATA Key Values for Thermodynamics, https://www.codata.info/resources/databases/key1.html; NO2: NIST-JANAF Thermochemical Tables (Chase 1998) via the NIST Chemistry WebBook | dHf(298.15 K): CH4(g) -74.87, CO2(g) -393.51, CO(g) -110.53, H2O(g) -241.826, H2O(l) -285.830 kJ/mol; NO2(g) +33.10 kJ/mol | single facts | reactions.yaml, D-005, D-006 |
| SRC-4 | Prohaska, T. et al. (2022) Standard atomic weights of the elements 2021, Pure Appl. Chem. 94:573 | molar masses | as chemicals/chemicals.yaml | materials, dataset |

Not read: the EU BREF for refineries (REF) and for common waste gas treatment in the chemical
sector (WGC), API 521 / ISO 23251 (licensed). Searched, not used: field measurements of black
carbon from methane flares (outside AP-42's non-smoking value).

## D-001 Scope: a concept entry of the Atlas utility, product key unchanged (2026-12-03)
Decision: the utility becomes an engineering project at the concept stage whose Atlas dataset
is still `lca/datasets/flare-methane-per-kg.yaml`, same id and uuid, version 0.2.0, reference
flow `product:flare-gas`, kg, per kg flared, as the Tier 1 dataset.
Linking (ADR 0042): no library plant links this dataset today, and this change adds no link.
The registry slug `flare-gas` has no entry in the shared lci/mappings.yaml, so a consumer's
output of flare gas is a reported gap, not a service of the Atlas (`Linker.service` needs a
`treatment: true` entry). Eight plants name this utility for a vent or purge gas, each kept as
a gap (1-4-butanediol-1, acetaldehyde-1, dmf-1, ethanol-1, hexamethylenediamine-1,
potassium-tert-butoxide-1, propylene-oxide-1, vinyl-acetate-1); none of the gases is
methane-rich (acetylene, propylene, ethylene, hydrogen-rich and CO-rich vent gases, see their
lca.yaml), and potassium-tert-butoxide-1 says so explicitly (its D-012). Adding a `flare-gas`
entry with `treatment: true` (with a background flaring activity) is a change of the shared
vocabulary (its own PR, CONTRIBUTING.md) and would link ethanol-1's `product:FUELGAS` (slug
flare-gas: an ethylene, ether and ethanol off-gas burnt in the site's fuel-gas system) here,
outside the operating range. It is left to a composition-aware flare
dataset (TODO, below).

## D-002 Basis: a routine flare for methane-rich gas at 500 kg/h (2026-12-03)
Decision: a continuous (routine) flare for waste gas taken as pure methane, dry, at 25 degC:
500 kg/h at the routine flow (ASSUMED, inside AP-42's 450 to 900 kg/h of normal process
blowdowns, SRC-1), the tip sized for 2000 kg/h (ASSUMED, the largest routine flow). Emergency
relief loads are not the design case of this LCI dataset (they set the header and stack at
basic engineering).
Assumes: the per-kg shares of purge and pilot gas (D-003) scale inversely with the routine
flow: at 50 kg/h (the low end of a refinery's regular flaring, AP-42 p. 13.5-3: 45 to 90 kg/h)
they would be about 10 % instead of 0.96 %.

## D-003 Purge and pilot gas (2026-12-03)
Decision: natural gas (taken as methane) as purge (sweep) gas at 0.04 ft/s at standard
conditions over the 12 in tip, 113 scf/h, 2.14 kg/h (SRC-2 eq. 1.8, the conservative end), and
to two pilots at 70 scf/h each (SRC-2 Table 1.3, section 1.3.5), 2.64 kg/h; 385.3 scf/lb-mol
(SRC-2). In all 4.78 kg/h, 0.956 % of the routine waste gas; both burn at the tip and in the
pilots. Linked by mass to the shared natural-gas entry. Rejected: nitrogen purge (no burden of
combustion but dilutes the gas and needs its own supply; a site choice).

## D-004 Non-assisted tip, no steam or air (2026-12-03)
Decision: a non-assisted tip. Methane burns without smoke (SRC-1 p. 13.5-3: methane, hydrogen,
CO and ammonia; hydrocarbons above methane tend to soot, p. 13.5-4), so no steam or air assist
is needed (SRC-2 section 1.3.6: some gases burn smokelessly without steam). Rejected: a
steam-assisted tip (the usual refinery flare, 0.25 lb/lb on average, SRC-2): it adds steam
(0.01 to 0.6 kg/kg) and over-steaming lowers the efficiency. The entrained air is twice the
stoichiometric (ASSUMED); it is free and changes no LCI amount except the free air.
Tip velocity at 2000 kg/h: 38 ft/s, below 0.8 x 60 ft/s (SRC-2 Table 1.1 option 1); at the routine
500 kg/h about 9.6 ft/s. The methane's net heating value (about 910 Btu/scf) is far above the
200 Btu/scf of a non-assisted flare (SRC-2 section 1.1).

## D-005 Combustion: 98 % destruction, AP-42 CO and NOx, no soot (2026-12-03)
Decision: three reactions at the tip (process/reactions.yaml), their conversions on the
methane fed (waste, purge and pilot gas) and the air's nitrogen:
- 98 % of the methane destroyed (SRC-1: at least 98 % for properly operated flares), 2 % leaves
  unburnt, as the Tier 1 dataset. This is the low end of a well-operated flare: AP-42's THC factor
  (0.14 lb/10^6 Btu, net) would give about 0.3 %, and its 98 % is stated as "at least". Kept at
  2 % as the conservative value a screening dataset needs.
- CO 0.31 lb/10^6 Btu of the gas's net heating value (SRC-1 Table 13.5-2, rated poorly):
  6.67 g CO per kg of methane fed at its LHV of 50.009 MJ/kg (SRC-3), 0.38 % of the methane to
  CO; the rest of the destroyed methane (97.62 %) to CO2.
- NOx 0.068 lb/10^6 Btu of the gross heating value, as NO2 (SRC-1 Table 13.5-1, rating B, from
  propylene tests): 1.62 g NO2 per kg of methane fed at its HHV of 55.495 MJ/kg (SRC-3).
- Soot: zero, AP-42's value for a non-smoking flare (Table 13.5-1, note d), which a methane
  flare is (D-004). Recorded in the dataset's system_boundary.
Carbon fossil (the consumers' and the natural gas's). No sulfur (methane only): no SO2.
Hazards for the record (not designed here): the purge keeps air out of the header and stack
(an air ingress makes a flammable mixture in the stack, SRC-2 section 1.3.4), the liquid seal
and the knock-out drum stop flashback and burning liquid rain-out; a flame-out releases
unburnt methane, so the pilots run continuously and are monitored (SRC-2 section 1.1); the
stack height is set by thermal radiation (SRC-2 section 1.3.3) at basic engineering.

## D-006 Energy balance at 25 degC (2026-12-03)
Decision: every stream at 25 degC, so the tip's heat release (energy stream E1, calculated by
core's conversion model) is the heat of reaction at its reference: 6862 kW at the routine flow,
of which radiation and the hot plume leave to the ambient. Pressures are nominal (about 10 kPa
above atmospheric in the header). The flue gas's real temperature is not followed (no
property package for the flame).

## D-007 Electricity not counted (2026-12-03)
Decision: the ignition panel and the thermocouples of the pilot monitoring use a few hundred
watts at most: not counted (below the cut-off), named in the dataset's system_boundary.

## D-008 Atlas dataset written from the flowsheet (2026-12-03)
Decision: scripts/write_dataset.py writes the dataset from the flowsheet per kg of routine
waste gas: every amount a formula of parameters (the routine flow and the purge and pilot gas
of streams S1, S2, S5, the conversions of process/reactions.yaml as R101 applies them, the NOx
of stream S7, molar masses), so the amounts equal the flowsheet's and the element balance (C, H,
N, O) closes exactly (`generation` tier 2: flowsheet-derived). `--check` fails when the
dataset and the flowsheet differ; tests/test_utilities.py runs it.

## Before and after, per kg of gas flared

| exchange | Tier 1 (main) | Tier 2 (this entry) |
|---|---|---|
| natural gas (purge and pilots) | not counted | 9.56 g |
| CO2, fossil | 2.688 kg | 2.703 kg |
| CH4, unburnt | 20.0 g | 20.2 g |
| CO | not counted | 6.73 g |
| NOx (as NO2) | not counted | 1.64 g |
| water vapour | 2.201 kg | 2.222 kg |
| soot | not counted | zero (non-smoking flare, recorded) |

## Core limits

- **L-1** Core's study LCI (`cheme assess lca`) takes a product of the flowsheet as its
  functional unit; a treatment service's reference flow (the gas taken in) is a feed.
  Workaround: scripts/write_dataset.py (D-008); `cheme assess lca --write/--check` do not apply
  to this folder.
- **L-2** Core has no flare model (tip sizing, purge, pilots, combustion efficiency):
  scripts/balance.py applies the EPA Cost Manual's rules and AP-42's factors (as conversions).

## TODO

- A composition-based flare dataset (carbon, hydrogen and heating value per kg, soot tendency)
  so that the eight plants with hydrocarbon, hydrogen-rich or CO-rich vent gas can link a flare,
  and then a shared `flare-gas` entry with `treatment: true` (ADR 0042).
