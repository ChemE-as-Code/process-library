# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
High-density polyethylene (HDPE) by slurry polymerisation of ethylene in a loop reactor with
isobutane as the diluent, issue ChemE-as-Code/process-library#614, a continuous Tier 2 entry of
the library. Concept stage: design basis, balanced BFD/PFD solved by core, duties, equipment list
and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library main at 265a0d4a (after #607; core pin v1.13.0) and the
Tier 1 entry of this folder (`process.yaml`, `README.md`, a hand-written LCI dataset
`lca/datasets/hdpe-low-pressure-eu-average.yaml` from the Plastics Europe eco-profile's European
HDPE averages of 2011, slurry and gas-phase plants together, with POL BREF checks). This change
keeps that entry's id, product (HDPE), registry slug (`polyethylene`), coverage rank (15), its
ethylene producer link (`ethylene-1`) and its comonomer (1-butene), and replaces its dataset with
one written from a flowsheet of one route (D-011 lists what changed). Templates: `pet-1` (open
PR #610, a polymer per structural unit with chain-end pseudo-components), `polyamide-66-1` and
`polystyrene-1` (the polymer rule), `vinyl-acetate-1` (structure and register). Requires
cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC (2007) Reference Document on Best Available Techniques in the Production of Polymers (POL BREF), https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf | section 3.2.3 (pp. 43-50): HDPE by suspension (stirred tanks in hexane at 0.5-1 MPa and 80-90 degC, centrifuge and fluidised-bed dryer; loop reactors in isobutane at 90-110 degC and 3-4.5 MPa, slurry pumped at 6-10 m/s, 30-50 wt% polymer in the loop and 55-65 wt% after the sedimentation zone, 96-98 % of the ethylene polymerised, flash at about 0.15 MPa, the gas filtered, compressed and distilled, the ethylene partly recycled with a small purge, the diluent and comonomer recycled through alumina or molecular sieve beds, heated rotary dryer, purge column and purge bin with nitrogen, the hydrocarbons in the purge gas recovered or flared, extruder with additives, underwater pelletiser with a small water side-stream, air dryer, silos degassed with air to atmosphere; loop in hexane with steam stripping; gas phase at 80-105 degC and 0.7-2 MPa; Borstar propane loop with gas phase), Table 3.5 (catalysts, diluents and HDPE types per process), Table 3.6 (loop 15-100 m3, 3-6.5 MPa, 80-110 degC, up to 350 kt/yr), section 3.3.3 Table 3.11 (24 HDPE plants, 1999: monomer 1008/1027/1066 kg/t top 50 %/average/4th quartile; direct energy 570/700/940 kWh/t; VOC 650/2300/5750 g/t; dust 56/97/175 g/t; water 1.9-3.1 m3/t; hazardous waste 3.1-5.6 kg/t; inert waste 0.5-8.1 kg/t), Table 3.12 (Germany: VOC 640-670 g/t, dust 16-30 g/t), section 3.3.6 Table 3.14 (every HDPE process priced with butene-1 and a Ziegler-Natta catalyst, 200 kt/a), section 13.2 Table 13.4 (BAT-AELs for HDPE: monomer 1008 kg/t, direct energy 2.05 GJ/t new and 2.05-2.52 GJ/t existing, VOC 0.3-0.5 kg/t new and 0.5-1.8 kg/t existing), Table 12.8 (LDPE extruder power) | read (the PDF's text, 2026-12-03); EU publication, facts only | D-001, D-002, D-004, D-006, D-010, benchmarks |
| SRC-2 | Plastics Europe (2026) Eco-profile of Polyolefins (HDPE, LDPE, LLDPE, PP), January 2026, ifeu, https://plasticseurope.org/wp-content/uploads/2026/03/PE-and-PP.zip | p. 6: HDPE has 3 to 5 ethyl or butyl side groups per 1000 backbone carbons; p. 7: residual monomers separated and recycled or flared, a purge back to the cracker or a purification unit, hot melt extruder, underwater pelletiser, drying and degassing; Table 2 (p. 8): HDPE by slurry, gas phase, slurry/gas phase or solution, in stirred tanks, loops or fluidised beds, with Ziegler-Natta, Phillips or metallocene catalysts; Table 4 (p. 11): HDPE wastes 2.2 kg/t in total; Table 5 (p. 17): the HDPE column of 2011 (19 units), per kg: ethylene 1.00 kg, hydrogen 2.4E-04 kg, organic chemicals including comonomers 2.2E-02 kg, inorganic chemicals 2.6E-04 kg, organic solvent 5.9E-03 kg, electricity 0.432 kWh, thermal energy (net) 1.345 MJ, CO2 3.5E-02 kg, CO 6.7E-05 kg, NOx 1.2E-05 kg, ethylene to air 2.6E-04 kg | read (the PDF in the zip, 2026-12-03); public report, facts only; its aggregated results and ILCD datasets not used | D-003, D-004, D-006, benchmarks |
| SRC-3 | Saygin, D. et al. (2009) Chemical and Petrochemical Sector, IEA Information Paper, OECD/IEA, https://iea.blob.core.windows.net/assets/c2d071e4-4142-44f1-8a41-88ece29be439/ChemicalandPetrochemicalSector.pdf | HDPE (after Schyns 2006), final energy: best practice 0.9 GJ/t electricity and 1.0 GJ/t steam (Table 1, p. 16); Western European average 0.9 GJ/t electricity and 2.9 GJ/t steam (Table 13, p. 51) | read (the PDF's text, 2026-12-03); benchmarks only | benchmarks, D-008 |
| SRC-4 | Wikipedia, Polyethylene and High-density polyethylene (accessed 2026-12-03) | Polyethylene: heat of polymerisation -25.71 +/- 0.59 kcal/mol (-107.6 +/- 2.5 kJ/mol) after Ostrovskii et al. (1969, Doklady Chemistry 184); formation enthalpy -28 to -29 kJ/mol per CH2 after Splitstone and Johnson (1974, J. Res. NBS); HDPE: density 930-970 kg/m3 (961 in its table), melting point 131.8 degC, crystallinity 61 %, specific heat 1331 to 2400 J/(kg K), latent heat of fusion 188.6 kJ/kg | read (fetch summaries); CC BY-SA text, facts only; the primary works not read | reactions, materials, D-005, D-008 |
| SRC-5 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of ethylene, ethane, hydrogen, 1-butene, isobutane, N2, O2, CO2 and water (formation enthalpies ATCT_G, entropies CRC or YAWS, cp fitted to HEOS_FIT); liquid heat capacities, heats of vaporization, vapour pressures and densities of isobutane and 1-butene; saturation temperature of steam (IAPWS-95) | open-source packages queried 2026-12-03; single values, facts only, with their source (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py |
| SRC-6 | US EPA AP-42, section 13.5 Industrial Flares | the 98 % destruction efficiency commonly used for well-operated flares | not read in this work; cited as the usual basis of the ASSUMED value | D-007 |
| SRC-7 | processes/ethylene-1, asu-1, demineralised-water-1, pet-1, polyamide-66-1, polystyrene-1, polypropylene-1 (this library) | ethylene-1's product (99.95 mol% ethylene, 0.05 mol% ethane, 1900 kPa(a), stream S505); the producers linked; the polymer rule | library, internal | D-003, D-005, D-010 |
| SRC-8 | The Tier 1 entry of this folder (lca/datasets/hdpe-low-pressure-eu-average.yaml, removed here) | its sources were SRC-1 and SRC-2 | library history (git) | D-011 |
| SRC-9 | Ullmann's Encyclopedia, Polyethylene; licensor brochures (Chevron Phillips MarTECH, INEOS Innovene S) | - | not read (licensed or vendor material) | - |

## D-001 Route and boundary (2026-12-03)

Decided: HDPE by slurry (suspension) polymerisation of ethylene in **one vertical loop reactor
with isobutane as the diluent**, a supported **Ziegler-Natta** (titanium) catalyst with
triethylaluminium, **1-butene** as the comonomer and **hydrogen** for the molar mass, as SRC-1
section 3.2.3.1.2 describes it: flash at low pressure, nitrogen purge column, flash gas
compressed, condensed and distilled, the ethylene partly recycled with a purge, the diluent and
comonomer recycled through treaters, extrusion and underwater pelletising, air-swept silos. The
boundary runs from the ethylene pipeline (ethylene-1) and the comonomer, hydrogen, isobutane and
nitrogen supplies to the product silos; steam, cooling water, nitrogen, demineralised water,
wastewater treatment and the flare's pilot gas are utilities from outside; the flare is inside.

Why: the coverage row names `hdpe-slurry` as the market-mix variant; the loop in a light diluent
separates the diluent by a flash instead of a centrifuge, dryer and distillation of a heavy
solvent (SRC-1), so its flowsheet is the simplest slurry plant to balance from open sources; a
loop with a Ziegler catalyst in isobutane is one of SRC-1's listed combinations (Table 3.5,
type 1 HDPE) and SRC-1 prices every HDPE process with butene-1 and a Ziegler-Natta catalyst
(Table 3.14). The Tier 1 entry's comonomer (1-butene), hydrogen and assumed isobutane diluent
are kept.

Rejected and recorded:
- **Stirred-tank slurry in hexane** (Hostalen type, SRC-1 3.2.3.1.1): two or more reactors at
  0.5-1 MPa, a centrifuge, a fluidised-bed dryer and a hexane recovery by distillation. More steam,
  more steps without open numbers; a candidate `polyethylene-2` for bimodal HDPE.
- **Loop in hexane with steam stripping** (SRC-1 3.2.3.1.2.2): heavier diluent, wet polymer.
- **Gas-phase fluidised bed** (SRC-1 3.2.3.2): no diluent circuit, cycle gas compressor and
  (super)condensed mode; it covers LLDPE too and is the coverage row's `lldpe-gas-phase` variant,
  a separate entry.
- **Borstar** (propane loop and gas phase, SRC-1 3.2.3.3): bimodal products, two reactors and a
  flash between them; more than a concept balance can source.
- **Phillips (chromium) catalyst**: makes broad-distribution type 2 HDPE in a single loop
  (SRC-1), with a catalyst activation furnace and little hydrogen response; the Tier 1 entry's
  hydrogen consumption points to a Ziegler-Natta grade.
- **1-hexene**: common in loop plants but no more sourced here than 1-butene, and neither has a
  library producer; 1-butene keeps the Tier 1 entry's branch-count basis.
- **Solution process** (type 1 only, C6-C9 solvent): an LLDPE route in SRC-1.
- **Bimodal (two loops in series)**: a grade choice; one reactor gives a unimodal grade.

## D-002 Capacity, product and operating hours (2026-12-03)

300 kt/a of pellets in 8000 h (37.5 t/h, 900 t/d), ASSUMED: one loop line, below SRC-1's
largest loop plant of 350 kt/yr (Table 3.6) and above its cost basis of 200 kt/a (Table 3.14).
Product: unimodal (type 1) HDPE pellets, 1.6 wt% butene units (D-003), number-average molar mass
about 20 000 g/mol (D-005). Additives (D-006) are outside the balance. The grade (melt index,
density) is not specified beyond that; the BREF notes that bimodal and high molar mass grades can
deviate strongly in energy.

## D-003 Feeds (2026-12-03)

- **Ethylene**: ethylene-1's polymer-grade product, 99.95 mol% ethylene and 0.05 mol% ethane at
  1900 kPa(a) (its stream S505), warmed to 293 K (ASSUMED); 0.992 kg/kg, solved by the rate spec.
  The ethane is inert in the loop and leaves with the purge.
- **1-Butene**: solved for 1.6 wt% butene units in the polymer (spec `butene`): SRC-2 gives 3 to
  5 ethyl or butyl branches per 1000 backbone carbons for HDPE; the midpoint 4, each an ethyl
  branch of one 1-butene unit (two backbone and two branch carbons), gives 4 x 56.108 /
  (4 x 56.108 + 496 x 28.054) = 1.59 wt% (ASSUMED that every branch is a 1-butene unit). 16.1 g/kg,
  inside SRC-2's 22 g/kg of organic chemicals including comonomers.
- **Hydrogen**: 0.24 g per kg of polymer, SRC-2's HDPE average, in the rate spec's `with:`.
- **Isobutane**: the make-up solved for the discharge's solids (spec `diluent`, D-004); taken as
  pure (commercial isobutane carries n-butane and propane, ASSUMED absent).
- **Nitrogen** 10 kg/t once through the purge column and **demineralised water** 100 kg/t for the
  pellet water make-up, both ASSUMED (no open figure read), in the rate spec's `with:`; **air** for
  the silos (0.2 kg/kg, ASSUMED) and the flare (its own spec, D-007).

## D-004 Loop reactor (2026-12-03)

- One vertical loop R101 at **373 K and 4100 kPa(a)** (SRC-1: 90-110 degC, 3-4.5 MPa), the slurry
  circulated by an axial pump; its power, 1.5 MW (ASSUMED, no open figure read), heats the slurry
  and is removed with the reaction heat by the cooling-water jackets (Q1). Volume and residence
  time are not sized.
- **97 % of the ethylene polymerised per pass** (SRC-1: 96-98 %, the midpoint).
- The reactor feed S7 is every inflow mixed: fresh ethylene (compressed in K101 to 4400 kPa(a)
  without an aftercooler), 1-butene, hydrogen, the isobutane make-up, the recycled diluent and
  the recycled lights. It is the tear stream (ADR 0060) that every recycle passes; the solver
  converges it with the four specs in a few Broyden iterations.
- **Discharge solids**: the isobutane make-up is solved for 59 wt% ethylene units (about 60 wt%
  polymer) in the discharge S8 (spec `diluent`), inside SRC-1's 55-65 wt% after the
  sedimentation zone; the loop itself runs at 30-50 wt% (SRC-1), which is inside the loop and not
  in the balance. The circulating diluent is then 0.58 kg of isobutane per kg of polymer.
- **Catalyst**: supported titanium with triethylaluminium, consumables of `lca/lca.yaml` outside
  the balance: 0.26 kg/t of catalyst (SRC-2's inorganic chemicals for HDPE, identity not stated)
  and 0.2 kg/t of cocatalyst (ASSUMED). Both stay in the polymer as residues.

## D-005 The polymer, the molar mass and the conversions (2026-12-03)

**Representation** (materials.yaml, reactions.yaml). Core has no polymer component (L-1). The
chain H-(CH2-CH2)n-H with ethyl branches is written as ethylene units PEU (C2H4, the registry's
repeat unit of `polyethylene`), 1-butene units PBU (C4H8) and one pseudo-component per chain,
HEND (formula H2): on a Ziegler-Natta catalyst hydrogen ends a chain by hydrogenolysis of the
titanium-carbon bond, and the titanium hydride starts the next chain, so each chain takes up one
H2. Every chain is taken as ended by hydrogen (ASSUMED); chains ended by beta-hydride elimination
(a vinyl end, no hydrogen taken up) are not counted, so the Mn below is an upper bound for the
same conversions. The element balance closes exactly with these formulas.

**Reactions.** POL (ethylene to an ethylene unit, 97 % per pass, SRC-1), COP (1-butene to a butene
unit, 25 % per pass, ASSUMED: 1-butene enters the chain far more slowly than ethylene, and the rest
recycles with the diluent), CT (hydrogen to a chain end, 21 % per pass, ASSUMED) and HYD (ethylene
hydrogenation to ethane, 0.03 % of the ethylene, about 0.3 kg/t, ASSUMED).

**Heats.** The polymerisation heat is -107.6 kJ/mol of ethylene (SRC-4 after Ostrovskii et al.),
gaseous ethylene to semicrystalline polymer; the formation enthalpy of linear polyethylene (-28
to -29 kJ/mol per CH2, Splitstone and Johnson via SRC-4) with ethylene(g) at +52.56 kJ/mol
(chemicals 1.5.2, ATCT_G) gives -108.6 to -110.6, in agreement. That is 3.84 MJ per kg of polymer.
1-Butene is given the same heat per double bond (ASSUMED analogue, 1 % of the units); chain transfer
is negligible (50 mol/t). Written from the gas, the heat includes the ethylene's dissolution in
the diluent (L-3).

**Molar mass.** The CT conversion is set so that the pellets have a number-average degree of
polymerisation of 710 units and Mn of about 20 100 g/mol (printed by `scripts/balance.py`).
Mn 20 000 g/mol is ASSUMED for a unimodal injection or blow moulding grade (no open figure read);
it fixes the hydrogen taken up (0.10 kg/t) out of the 0.24 kg/t fed (SRC-2); the rest leaves
with the purge (0.12 kg/t, burnt) or as ethane. The hydrogen-to-ethylene ratio in the discharge
is 0.16 mol/mol (printed). The hydrogen fed is the source's; the CT conversion that matches it
to Mn 20 000 is the assumption.

## D-006 Degassing, recovery, extrusion and silos (2026-12-03)

All separations are component splits with ASSUMED shares (`recovery:` in flowsheet.yaml); no
property package covers the mixtures (L-2).
- **Flash** V201 at 150 kPa(a) (SRC-1: about 0.15 MPa) through a steam-traced flash line that
  delivers gas and powder at 343 K (ASSUMED); the powder keeps 2.5 % of the isobutane, 3 % of the
  1-butene and 0.5 % of the ethylene and ethane, about 1.6 wt% hydrocarbons.
- **Purge column** C201 (C-201): counter-current nitrogen (10 kg/t, ASSUMED) strips the powder to about
  90 ppm hydrocarbons (0.5 % of the isobutane and 1 % of the 1-butene left). In plants the purge
  nitrogen is often moist, to kill the catalyst and the aluminium alkyl before the powder meets
  air (practice, not modelled: the water is a few g/t).
- **Vent recovery** V203 on the purge-column gas (39 mol% isobutane in nitrogen): compression to
  1500 kPa(a), condensation at 313 K and chilling, a membrane; 95 % of the isobutane and 1-butene
  and 30 % of the ethylene and ethane recovered to the diluent recycle, the nitrogen and the rest
  to the flare (SRC-1: the purge gas's hydrocarbons recovered or flared).
- **Recycle compressor** K201 (two stages with an intercooler, 150 to 1450 kPa(a)) and
  **condenser** V202 at 313 K, 1400 kPa(a) (isobutane's vapour pressure at 313 K is about 530 kPa,
  thermo 0.6.1): 99 % of the isobutane and 1-butene, half of the ethylene, 60 % of the ethane and
  5 % of the hydrogen in the condensate, which returns to the loop through the treaters V-204
  (alumina and molecular sieve, SRC-1) and the pump P201.
- **Lights column** C301 on the uncondensed gas: hydrogen, 99 % of the ethylene and 95 % of the
  ethane overhead through a refrigerated partial condenser at 243 K (ASSUMED reflux 1 mol/mol),
  1 % of the isobutane with them. **This departs from SRC-1**, which sends the whole compressed
  flash gas to a distillation column that separates the ethylene from the diluent and comonomer.
  Here the condensate (96 % of the flash gas) returns to the loop directly after condensation and
  the column takes only the gas that does not condense (3.7 % of the flash gas): ASSUMED
  (practice; no open source read), with no diluent slipstream column. The steam such a
  distillation would take, roughly 20 to 50 kWh/t by the PR review's estimate (a deethaniser on
  the whole condensate, more with a heavies column), is excluded and named in the dataset's
  `system_boundary.excluded`. A heavies column (oligomers, hexane) is not modelled.
- **Lights purge** S301: 35 % of the overhead to the flare (ASSUMED), the rest back to the loop
  (K301). It holds the ethane (0.5 kg/t from the feed, 0.3 kg/t formed) and the hydrogen in steady
  state; it costs 5.2 kg/t of ethylene. A purge back to the cracker (SRC-2) would recover it; this
  entry assumes a stand-alone flare.
- **Extruder** X301 with melt pump, **underwater pelletiser**, pellet water loop and centrifugal
  dryer (SRC-1): the powder melted to 493 K (ASSUMED die temperature), 0.2 % of the polymer lost as
  lumps, start-up and changeover purges and fines to incineration (2 kg/t, ASSUMED; SRC-2's total
  HDPE waste is 2.2 kg/t of every kind, hazardous and non-hazardous, mostly to recovery, Table 4,
  and SRC-1's hazardous plus inert waste is 3.6 to 13.7 kg/t, so 2 kg/t of polymer is plausible
  but not sourced); the pellet water make-up (100 kg/t, ASSUMED) leaves as
  blowdown. Stabilisers and calcium stearate (1.5 kg/t, ASSUMED) are dosed here, a consumable
  outside the balance.
- **Silos** T401 (T-401): the pellets' last hydrocarbons (0.09 kg/t) swept out with air (0.2 kg/kg,
  ASSUMED) to atmosphere (SRC-1).

## D-007 Flare (2026-12-03)

The lights purge (6.2 kg/t: ethylene 5.2, ethane 0.8, hydrogen 0.12 kg/t) and the vent recovery's
off-gas (11.0 kg/t, nitrogen 10.0 and hydrocarbons 0.9 kg/t) go to an elevated flare X-401
(R401). It burns 98 % of every hydrocarbon and of the hydrogen (ASSUMED, the value commonly used
for well-operated flares, SRC-6 not read); the air the flame draws is solved for 8 mol% O2 in the
flue gas (ASSUMED; it only sets the free N2 and O2). The flare is adiabatic
(`process/simulation.yaml`): its heat leaves with the flue gas, whose adiabatic flame temperature
the script gives (1679 K, no radiation loss). Flue gas: 21.2 kg/t fossil CO2 and 0.14 kg/t
unburnt hydrocarbons. NOx, CO and soot are not estimated (a declared exclusion). In plants the
purge may go back to a cracker or to fuel gas (SRC-1, SRC-2); a flare is the conservative case for
a stand-alone site.

## D-008 Heat and power: every energy flow (2026-12-03)

Core writes the loop's conversion-step duty Q1 (ADR 0059): the reaction heat and the feed's
heating from 334 K to 373 K on the liquid basis, plus the loop pump's power (P2). Everything else
comes from `scripts/balance.py` on materials.yaml's constant heat capacities, thermo 0.6.1's heats
of vaporization and vapour pressures, and the ideal-gas data: compressors as ideal-gas stages at
an isentropic efficiency of 0.75 (ASSUMED), the flash, the condenser, the column (energy balance
with the ASSUMED reflux), the vent recovery, the extruder and the temperatures of S7, S16, S21,
S22, S5, S6, S32, S33 and S34.

| stream | kW | kWh/t | what |
|---|---|---|---|
| Q1 | 39 327 | 1048.7 | loop reactor: polymerisation heat and pump power to the jackets (core, cooling water) |
| Q2 | 459 | 12.2 | flash-line heaters (script, LP steam) |
| Q3 | 3 304 | 88.1 | recycle condenser and K201's intercooler (script, cooling water) |
| Q4 | 56 | 1.5 | lights column reboiler (script, LP steam) |
| Q5 | 129 | 3.4 | vent recovery condenser (script, cooling water) |
| Q6 | 6 216 | 165.8 | pellet water cooler (script, cooling water) |
| P1 | 1 089 | 29.0 | ethylene feed compressor, 1900 to 4400 kPa(a) |
| P2 | 1 500 | 40.0 | loop circulation pump (ASSUMED) |
| P3 | 1 089 | 29.0 | recycle gas compressor, 150 to 1450 kPa(a) |
| P4 | 50 | 1.3 | lights column condenser's refrigeration (COP 2, ASSUMED) |
| P5 | 19 | 0.5 | lights recycle compressor |
| P6 | 58 | 1.5 | diluent recycle pump |
| P7 | 69 | 1.9 | vent recovery compressor and chiller |
| P8 | 6 715 | 179.1 | extruder line: main drive 170.7 kWh/t, pelletiser, pellet water pumps and dryer 8.0 kWh/t |
| P9 | 401 | 10.7 | silo blowers, pneumatic conveying and blending (10 kWh/t, ASSUMED) |

**The extruder** is the largest power user. Its main drive is calculated, not taken from a vendor:
the powder from 338 K to the solid's melting point (405 K, SRC-4) at 2.3 kJ/(kg K) (ASSUMED,
inside SRC-4's 1.331 to 2.4), the heat of fusion 188.6 kJ/kg (SRC-4) and the melt to 493 K at
2.6 kJ/(kg K) (ASSUMED) is 572 kJ/kg, all of it mechanical energy in an adiabatic extruder, over a
drive efficiency of 0.93 (ASSUMED): 171 kWh/t. Barrel heating, gear pump work and grade effects
are not counted (SRC-1: high molar mass grades need much more extrusion energy).

**Totals per t of pellets:** electricity 293 kWh, LP steam 13.7 kWh (49 MJ), cooling water
1306 kWh removed (1049 of it the loop). Against the references (benchmarks): the electricity lies
between the IEA's 250 kWh/t (best practice and Western European average alike, SRC-3) and SRC-2's
2011 European average of 432 kWh/t. The steam is far below SRC-3's 1.0 to 2.9 GJ/t (278 to
806 kWh/t) and SRC-2's 1.345 MJ/kg of net thermal energy (374 kWh/t), and the direct energy
(307 kWh/t) below SRC-1's 570 to 940 kWh/t: the flowsheet counts the process duties of a
light-diluent loop only. A flash from 373 K evaporates the isobutane mostly with the slurry's own
heat (a property of the light diluent); and the condensate returns without distillation, an
ASSUMED choice that departs from SRC-1's loop process, whose distillation of the flash gas would
add roughly 20 to 50 kWh/t of steam (D-006, excluded). The European averages include
stirred-tank plants in hexane (a centrifuge, a dryer and the solvent's distillation, SRC-1),
gas-phase plants, and what this flowsheet leaves out: SRC-1's heated rotary dryer after the flash,
the treaters' regeneration, heat tracing,
tank and building heat, smokeless-flare steam, the purge-column nitrogen's heating, chilled water,
compressed air, the utilities' own power (the cooling water's pumps and fans are in the linked
cooling-water service, the nitrogen's power in asu-1), start-ups and grade changes. The dataset
states these exclusions (`system_boundary.excluded`).

## D-009 Hazards and operability (2026-12-03)

- **Flammable inventory.** The loop holds liquid isobutane with dissolved ethylene and hydrogen at
  4.1 MPa and 373 K, above isobutane's normal boiling point (261 K): a leak flashes and can form a
  vapour cloud. Ethylene, 1-butene, isobutane and hydrogen are all extremely flammable.
- **Loss of cooling or circulation.** The polymerisation heat is 39 MW. Core's screening
  (`cheme process reactor-hazards`) gives an adiabatic rise of 1111 K if the whole fresh feed
  reacted with no cooling (accumulation 1, MTSR 1445 K): a screening bound, not the plant's
  inventory, which holds only the unreacted ethylene (about 3 % of the feed). A loop pump trip
  lets the polymer settle and foul. Plants have a catalyst kill system (practice, ASSUMED here),
  relief to the flare and a pump trip interlock; MTT and decomposition data are open inputs.
- **Aluminium alkyls.** Triethylaluminium is pyrophoric and reacts violently with water: closed
  handling under nitrogen.
- **Powder and pellets.** HDPE powder and fines are a dust explosion hazard in the purge column,
  conveying and silos. The silo air carries the pellets' last hydrocarbons, on average about
  0.02 mol% (isobutane and 1-butene) in the design case, about a hundredth of isobutane's lower
  flammable limit (1.8 vol% in the usual tables, not read here); locally, in a silo's headspace
  with little sweep, it is higher; a powder that was not degassed (purge column
  upset) can raise it into the flammable range, so the residual hydrocarbons in the powder are a
  safety variable.
- **Purge gas and flare.** The purge-column gas is about 39 mol% isobutane in nitrogen with no
  oxygen; the flare header must be kept free of air (purge gas, seal). Nitrogen is an asphyxiant
  in the purge column, the silos and confined spaces.
- **Hydrogen** in the loop and the lights: leaks, embrittlement of the gas lines.
- **Compressors** on hydrocarbon gas (K101, K201, K301, V203): seal leaks, surge.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet; the Tier 1 dataset
`lca/datasets/hdpe-low-pressure-eu-average.yaml` is removed (a dataset of the same product, as
pet-1 and terephthalic-acid-1 removed theirs; its sources stay in this register, SRC-8).
- **Linked** (lca/mappings.yaml): ethylene to ethylene-1 (`product:ETHYLENE`, kg for kg, fossil
  polymer grade; bio-ethylene-1 is not the supplier of a fossil plant next to a cracker), the purge
  nitrogen to asu-1 (`product:GANP`), the pellet water to demineralised-water-1
  (`product:DEMIN`), the isobutane diluent make-up to butane-isomerisation-1 (`product:IC4P`, kg
  for kg, its 0.09 wt% n-butane counted as isobutane; linked 2026-12-17, #1889), hydrogen to the shared background (`atlas: false`, supplier not chosen, as
  the Tier 1 entry), the LP steam as steam heat; electricity, cooling water and wastewater through
  the shared vocabulary.
- **Gaps:** 1-butene (no library producer, no shared entry), the polymer waste's
  incineration (no treatment entry for plastics in the shared vocabulary; `waste-incineration-1`
  is not linked because it burns mixed municipal waste per t as a producer of power and heat,
  with a different composition and heating value, not a treatment service for polyethylene), the
  catalyst, cocatalyst and additives
  (consumables without a background), the unburnt hydrocarbons and hydrogen to air (no factor in
  the packaged GWP100), the template components declared not a flow.
- **Emissions to air:** 21.2 g fossil CO2 per kg from the flare; hydrocarbons 0.23 g/kg (ethylene
  0.11, isobutane 0.09, ethane 0.02, 1-butene 0.02: the flare's 2 % and the silo air), below
  SRC-1's HDPE VOC of 0.65-5.75 kg/t, which includes fugitives that are not estimated here (a
  declared exclusion), and below even the BAT-AEL for new plants (0.3-0.5 kg/t).
- **Wastewater** 0.10 kg/kg of pellet water blowdown (its hydrocarbons not modelled).
- **Not counted:** fugitives, NOx, CO and soot of the flare, polymer dust (counted since D-012: 56 g/t, SRC-1 56-175 g/t),
  the treaters' regeneration gas, the adsorbents (cut off with an amount), the flare's pilot gas.

No library plant consumes polyethylene: a search of every `processes/*/lca/mappings.yaml` and
`lca.yaml` finds no PE feed or proxy (monoclonal-antibody-1's single-use bags are multilayer film
of several polymers, named only in a `missing:` text; plastic-pyrolysis-1 takes post-consumer
waste, burden-free under cut-off). The LCA has one product (no allocation).

## D-011 Tier 1 to Tier 2 (2026-12-03)

Per t of HDPE:

| exchange | Tier 1 (eco-profile averages) | Tier 2 (flowsheet) |
|---|---|---|
| ethylene | 1000 kg | 992.0 kg |
| 1-butene | 16.0 kg | 16.1 kg |
| hydrogen | 0.24 kg | 0.24 kg |
| diluent make-up | 5.9 kg | 0.82 kg isobutane |
| nitrogen, pellet water | not counted | 10.0 kg, 100 kg demineralised water |
| electricity | 432 kWh | 293 kWh |
| heat | 374 kWh (1.345 MJ/kg, net) | 13.7 kWh LP steam |
| CO2 to air | 35 kg | 21.2 kg (flare) |
| ethylene to air | 0.26 kg | 0.11 kg |
| ethylene not itemised | 10.2 kg, unlinked | none: every carbon is placed |
| polymer waste | not counted | 2.0 kg to incineration |
| wastewater | 1.6 t (with the cooling water's blowdown, ASSUMED) | 0.10 t pellet water blowdown |

The Tier 1 entry was a European average of slurry and gas-phase plants; this entry is one slurry
loop. The monomer use falls from 1016 to 1008.1 kg/t, at SRC-1's top-half average and BAT-AEL
(1008, a group average, not a lower bound) through two ASSUMED values: without the 2 kg/t of
polymer waste it would be 1006, and the 35 % lights purge sets the 5.2 kg/t of ethylene flared.
The electricity and heat to the process
duties of one loop (D-008), and the ethylene that the Tier 1 dataset could not place is now the
purge to the flare and the polymer waste. The isobutane make-up is a seventh of the source's
organic solvent, which averages every slurry plant (hexane plants among them) and losses the
flowsheet does not carry (fugitives, treater regeneration).

## D-012 Polymer dust to air (2026-12-13)

Decision: the dust of the powder dryer, the pneumatic conveying and the silos is estimated at **56 g
per t of HDPE** (ASSUMED: a judgement among the BREF's figures), `emission_estimates` polymer-dust
on the product HDPE, 2.1 kg/h. The vents S30 and S33 keep their 0 kg of PEU; the estimate is added
to it. The dust is mapped to particulate matter by size (lca/mappings.yaml, `dust.polymer-fines-fabric-filter`
of lci/mappings.yaml).

Source: POL BREF (2007) Table 13.4, the BAT-associated emission level for HDPE, 56 g of dust per t of
product; its Table 3.11 gives the same value as the average of the best half of 24 European plants,
97 g/t as the European average and 175 g/t for the worst quarter ("dust emission mainly from
drying powder prior to extrusion"). The BAT level is taken for a new plant of the concept design; the
range of the plants (56 to 175 g/t) is the uncertainty. The BREF's section 12.1.5 names cyclones and
fabric filters on the conveying and dedusting air as the dust measure.

Size: the BREF gives a mass only and US EPA AP-42 has no distribution for polymer dust, so the
distribution of the mechanically generated dust of AP-42 Appendix B.2 (Table B.2-2 category 4) after
a fabric filter is taken (ASSUMED, as `dust.sic-crushing-fabric-filter`): 46 % below 2.5 um, 42 %
2.5 to 10 um, 12 % above 10 um.

The pellet-dust emission exclusion is removed; D-010's "polymer dust not counted" is superseded.
Not counted still: fugitives, the flare's NOx, CO and soot.

## Method and dependency table

| result | method | depends on |
|---|---|---|
| feeds, recycle, every stream | core propagate: 4 specs, 1 tear, 2 conversion steps, 7 component separators, 1 split | D-003 to D-007 |
| Mn and degree of polymerisation | the CT conversion of D-005, checked by scripts/balance.py | D-005 |
| loop reactor duty Q1 | core conversion-step duty | reactions' heats, materials' cp, S7's temperature (script), P2 |
| compressors, flash, condenser, column, vent recovery, extruder, drives, flame temperature | scripts/balance.py | propagated flows, thermo 0.6.1, ASSUMED efficiencies and heat capacities |

## Core features used (core 1.13.0)

- Design specifications on a feed flow with linked feeds (`with:`), a mass fraction on one stream
  and a mole fraction (ADR 0070), solved with one tear (ADR 0060).
- Conversion steps with several reactions and per-step conversions; the loop's duty written on
  its energy stream net of the pump's power (ADR 0059).
- Component separators (`recovery:`), a splitter, compressor and pump steps, `process/simulation.yaml`
  for the adiabatic flare.
- `cheme process reactor-hazards`, `cheme process build`, `cheme assess lca --write`.

## Core limits hit (each a candidate core issue)

- **L-1: no polymer representation.** The molar mass is not a stream property and no spec can
  target it; for a chain-growth polymer the chain count comes from chain transfer, so the
  conversion of a pseudo-reaction (CT) is tuned by hand to the target Mn, and the script prints it.
  The comonomer content is a spec target only as a unit's mass fraction. Workaround: the
  chain-end hydrogen pseudo-component HEND. Existing **core#410** (commented: chain-growth case).
- **L-2: no property package** for isobutane-ethylene-hydrogen mixtures with a polymer: every
  separation is a component split with ASSUMED shares instead of a flash; thermo's heats of
  vaporization and vapour pressures in the script.
- **L-3: no solid phase, one constant heat capacity per component, no dissolved-gas basis.** The
  powder and pellets are written as liquid; ethylene, ethane and hydrogen are supercritical in
  the loop and get their ideal-gas heat capacity as a "liquid" one; the polymerisation heat is
  written from the gas, so the heat of solution is inside it; the heat of fusion and the melt's
  heat capacity are in the script only.
- **L-4: compressors are pass-through steps.** Their shaft power and discharge temperature are not
  calculated by propagate; the script computes them as ideal-gas stages. **New core issue
  core#411.**
- **L-5: no continuous column model.** C301 is a component split; its reboiler and condenser come
  from the script's energy balance with an ASSUMED reflux. Existing core#400 (commented).
- **L-6: adiabatic mixer and reactor temperatures** (the reactor feed S7, the recycled diluent
  S22, the flare gas S32 and the flare's flame temperature S33) from the script. Existing
  core#399 (commented).

## Open inputs

- An open source for a loop plant's specific steam, electricity and isobutane losses (licensor
  or plant data), the loop pump's power and the discharge's diluent content.
- 1-butene incorporation per pass, the hydrogen response (H2/C2H4 for a melt index), Mn and the
  chain-end types of a grade.
- The flash and condenser splits from an equation of state (L-2); a heavies column.
- The purge's destination (flare, fuel gas or cracker) and the flare's emissions.
- A library producer of 1-butene; a treatment entry for plastic waste.

2026-12-25 — For #879 the Atlas link for feed:C4E now takes 1-butene-1 S7 kg for kg, treating its 21.5 ppm(wt) ethylene as comonomer. This supersedes the D-010 gap in the linked inventory only. Trace purity and delivery pumping remain outside that link.
