# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Linear low-density polyethylene (LLDPE) by gas-phase copolymerisation of ethylene with 1-hexene
in a fluidised bed, issue ChemE-as-Code/process-library#1514, a continuous Tier 2 entry of the
library and the second route of the polyethylene variant `lldpe-gas-phase` in `coverage.yaml`.
Concept stage: design basis, balanced BFD/PFD solved by core (propagate for the material balance,
DWSIM with Peng-Robinson for the gas loop), duties, equipment list and a preliminary
cradle-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-13): library branch with `linear-alpha-olefins-1` (products C6 and C8) and
`polyethylene-1` (HDPE by the slurry loop route, the template for the polymer rules, the balance
script and the LCI structure). Requires cheme-as-code 1.17.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC (2007) Reference Document on Best Available Techniques in the Production of Polymers (POL BREF), https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf | section 3.2.3.2 (gas-phase process description: fluidised bed, degassing at about 0.15 MPa, recovery compressor), Table 3.7 (gas phase 80-105 degC, 0.7-2 MPa), Table 3.13 (LLDPE plants: monomer 1015-1026 kg/t, direct energy 580-890 kWh/t, VOC 180-1580 g/t, dust 11-58 g/t), Table 13.5 (BAT: monomer 1015 kg/t, 2.08 GJ/t for new plants, VOC 200-500 g/t, dust 11 g/t) | open (EU publication), read | D-001, D-004, D-006, D-008, D-011, D-012 |
| SRC-2 | Plastics Europe (2026) Eco-profile of Polyolefins (HDPE, LDPE, LLDPE, PP), January 2026, ifeu, https://plasticseurope.org/wp-content/uploads/2026/03/PE-and-PP.zip | LLDPE description (density 0.87-0.94, crystallinity 30-45 %, comonomer typically 2.5-3.5 wt%), Table 5 (LLDPE per kg: ethylene 0.94, hydrogen 2.2e-4, organic chemicals including comonomers 8.7e-2, inorganic chemicals 2.9e-3, electricity 0.362 kWh) | open, read | D-002, D-003, D-004, D-008, D-011 |
| SRC-3 | US 4,543,399 A (1985) Fluidized bed reactor and process using an induced condensing agent | claims and description: liquid in the recycle up to about 20 wt%, bed 75-95 degC for copolymers, an inert condensable (isopentane) | open (patent) | D-004 |
| SRC-4 | US 5,352,749 A (1994) Process for polymerizing monomers in fluidized beds | 15-50 wt% liquid, isopentane 3-20 mol% for film grades, hexene to ethylene 0.05-0.20 mol/mol | open (patent) | D-004 |
| SRC-5 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data and heat-capacity fits of ethylene, ethane, hydrogen, 1-hexene, isopentane, nitrogen, oxygen, carbon dioxide and water (formation enthalpies, entropies, critical data) | package values with the source recorded, a single fact each | D-004, D-008, D-009 |
| SRC-6 | US EPA AP-42, section 13.5 Industrial Flares | the 98 % destruction efficiency commonly used for well-operated flares | not read in this work; cited as the usual basis of the ASSUMED value | D-007 |
| SRC-7 | processes/ethylene-1, linear-alpha-olefins-1, asu-1, demineralised-water-1, polyethylene-1 (this library) | ethylene-1's product (99.95 mol% ethylene, 1900 kPa(a)), linear-alpha-olefins-1's product C6, the polymer rule and balance script of polyethylene-1 | library | D-001, D-003, D-005, D-010 |
| SRC-8 | Heat of ethylene polymerisation, -107.6 kJ/mol (Ostrovskii et al. 1969, as cited in the public polyethylene literature) | one value | secondary, not read in the original | D-004 |
| SRC-9 | Ullmann's Encyclopedia, Polyethylene; licensor brochures (Univation Unipol, INEOS Innovene G) | - | not read (licensed or vendor material) | - |

## D-001 Route and boundary (2026-12-13)

Decided: LLDPE by gas-phase copolymerisation of ethylene and 1-hexene in **one fluidised-bed
reactor** at 358 K and 2000 kPa(a) with a supported **Ziegler-Natta** catalyst and
triethylaluminium, running in **condensed mode** (isopentane as the induced condensing agent), with
a degassing vessel, a nitrogen purge bin, gas and condensate recovery, a flare, extrusion with
underwater pelletising and air-swept silos. Boundary: ethylene from `ethylene-1`, 1-hexene from
`linear-alpha-olefins-1`, hydrogen, isopentane, nitrogen, demineralised water, air and utilities at
the battery limit, pellets at the product silos.

Why: the gas-phase fluidised bed is the route of the polymer's LLDPE grades in the POL BREF
(SRC-1, section 3.2.3.2) and the `lldpe-gas-phase` variant of `coverage.yaml`. Rejected: a
solution process (a different plant), a metallocene catalyst (no open consumption figure for the
catalyst; the loop, mass and energy balances are the same), 1-butene as the comonomer (the
existing `polyethylene-1` already uses it; hexene gives the film grades and uses the new
`linear-alpha-olefins-1` product C6, as the brief asks).

## D-002 Capacity and product grade (2026-12-13)

Decided: 300 kt/a of pellets in 8000 h/a (37.5 t/h; ASSUMED, a typical single-line size, within
the range the POL BREF's plants span), a film-grade copolymer with **6 wt% hexene units** (about 11
butyl branches per 1000 backbone carbons) and a number-average molar mass near 32 000 g/mol. The
eco-profile states 2.5-3.5 wt% as a typical comonomer content and 8.7e-2 kg/kg of organic chemicals
including comonomers (SRC-2); 6 wt% is the upper, film-grade end chosen so that the comonomer link
to `linear-alpha-olefins-1` carries weight in the inventory. The grade is ASSUMED, not a licensor
figure.

## D-003 Comonomer 1-hexene and the ethylene feed (2026-12-13)

Decided: 1-hexene is taken as pure (ASSUMED) from the product C6 of `linear-alpha-olefins-1`,
dataset-linked in `lca/mappings.yaml`; polymer-grade ethylene (99.95 mol%, ethane 0.05 mol%, 1900
kPa(a)) from `ethylene-1`. The solved feeds are ethylene 949 kg/t and hexene 61 kg/t of pellets;
the sum is 1010 kg/t against 1015 kg/t (BAT, SRC-1 Table 13.5) and 1015-1026 kg/t (Table 3.13).
The ethylene is 0.949 kg/kg against the eco-profile's 0.94 (SRC-2).

## D-004 Cycle gas, condensed mode, reactor and catalyst (2026-12-13)

Decided: the reactor R-101 is carried by core's conversion step (no energy port, adiabatic): per
pass 10 % of the ethylene polymerises (POL, heat -107.6 kJ/mol, SRC-8), 3.9 % of the hexene
copolymerises (COP), 0.1 % of the hydrogen transfers a chain (CT), and 0.005 % of the ethylene
hydrogenates (HYD, ASSUMED). The cycle gas (about 1.17 million kg/h, 37.1 mol% ethylene, 3.5 mol%
hydrogen, 13.5 mol% isopentane, 38 mol% nitrogen) leaves the bed at 358 K and is compressed to 2200
kPa(a), cooled to 318 K with cooling water **below its dew point**, so that about 17 wt% condenses
(V-101) and the liquid is injected into the bed; its evaporation takes the polymerisation heat
(US 4,543,399 A, US 5,352,749 A: liquid up to 20 or 15-50 wt%; isopentane 3-20 mol%: SRC-3, SRC-4).
The nitrogen and the isopentane levels, hydrogen to ethylene (0.104 mol/mol) and the 6 wt% hexene
units are the design specifications of the flowsheet. The bed's heat balance on Peng-Robinson
enthalpies (`scripts/balance.py`) closes with a residual of 0.8 % of the 38.4 MW released: the
gas takes 37.3 MW and the polymer discharge 1.4 MW. Per-pass conversion and gas flow follow from
that balance; they are not measured data.

The catalyst (2.9 kg per t of polymer, the eco-profile's inorganic chemicals, taken as the supported
titanium catalyst, SRC-2), the cocatalyst (0.2 kg/t, ASSUMED order of magnitude) and the additives
(1.5 kg/t, ASSUMED) are consumables in `lca/lca.yaml` outside the material balance.

Rejected: a bed with a heat exchanger or jacket (gas-phase beds remove heat with the gas); dry mode
without isopentane (a 10 % conversion per pass would need a much larger gas flow for the same
heat); the reaction kinetics (the conversion is given, not predicted).

## D-005 Polymer representation and the molecular weight (2026-12-13)

Decided: as in `polyethylene-1`, the polymer is carried per structural unit: PEU (ethylene unit),
PHU (hexene unit) and HEND (chain-end hydrogen). Every chain is ended by hydrogen (transfer
dominates), so Mn is the polymer mass over the chain ends: 31 850 g/mol at the design point, a
degree of polymerisation near 1090 units per chain (`scripts/balance.py`). The hydrogen feed is
0.15 g/kg of polymer, close to the eco-profile's 2.2e-4 kg/kg (SRC-2). The solid is excluded from
the DWSIM run (`exclude:` in `process/simulation.yaml`, D-009).

## D-006 Degassing, purge bin, recovery, pelletising and silos (2026-12-13)

Decided, after the POL BREF's description (SRC-1 section 3.2.3.2): the discharged powder with its
gas goes to a degassing vessel V-201 at 150 kPa(a) and 348 K (ASSUMED), then to the purge bin C-201
with nitrogen once through (12 kg/t, ASSUMED), to the extruder with an underwater pelletiser (pellet
water make-up 100 kg/t, leaving as blowdown, ASSUMED), then to air-swept silos (0.2 kg air per kg of
pellets, ASSUMED). The degassing gas is compressed in three stages with intercoolers to 2000 kPa(a)
and separated (V-202): the gas returns to the cycle gas junction, the condensate (hexene and
isopentane) to the reactor feed. The purge bin gas goes through a three-stage compressor, is
joined by the 0.08 % purge of the cycle gas (which holds ethane and nitrogen), chilled to 278 K with
glycol (V-203), the condensate returns to the reactor, the off-gas goes to the flare. 0.2 % of the
pellets leave as polymer waste to incineration (ASSUMED).

## D-007 Flare (2026-12-13)

Decided: the vent recovery off-gas (about 1.06 t/h) burns in an elevated flare with air solved for
8 mol% oxygen in the flue gas, 98 % destruction of every combustible (SRC-6, ASSUMED), flame
temperature from the energy balance (about 1620 K). Flare NOx, CO and soot are not estimated
(declared exclusions in `lca/lca.yaml`). The flare as a core reaction step (R-401) has no energy
stream, so the boundary check warns of an unassigned utility; the flare's heat goes to the air.

## D-008 Energy and utilities (2026-12-13)

Decided: electricity 248 kWh/t: the cycle gas compressor 3.39 MW (DWSIM, isentropic efficiency 0.78
ASSUMED), the ethylene feed compressor 54 kW, the recovery compressors 189 kW, pumps 3 kW, the
chiller compressor 19 kW (coefficient of performance 3.0 ASSUMED), the extruder line 5.2 MW (the
polymer's enthalpy rise from 343 K to a 473 K melt, solid and melt heat capacities and heat of
fusion ASSUMED, over a drive efficiency) and the silo blowers and conveying 0.4 MW. The eco-profile
gives 0.362 kWh/kg for the whole plant and the POL BREF 580-890 kWh/t of direct energy including
steam (SRC-1, SRC-2): the counted 248 kWh/t is below both because site utilities and steam are not in
the balance. Cooling water 1.2 MWh/t (the cycle gas cooler 1.06 MWh/t, 39.7 MW); the glycol is a
free utility, the chiller power is in the electricity. Steam: none counted.

## D-009 Simulation scope and method (2026-12-13)

Decided: the recycle gas loop is simulated in DWSIM 9.0.5 with Peng-Robinson (the Docker image
`cheme-dwsim:9.0.5`): compressors K-101, K-102 (K-201 and K-203 as three-stage intercooled
compressors), cooler E-101, flash separators V-101, V-202, V-203, pumps and the chiller. The
polymer, the reactor, the extruder, the silos and the flare are excluded and are balanced by
propagate (`conversion:` and `recovery:`). The separators' `recovery:` splits in the flowsheet
were copied from the DWSIM runs (propagate never runs the simulator); after the final run the
deviations are 0 and the loop's energy closes within 0.06 kW. The tear is S14 (the reactor feed),
the only stream that cuts every recycle. P-6, the chiller power, is an assumed duty on M203: simulate
reports it as ignored.

Limits: Peng-Robinson with default binary parameters for the hexene-isopentane-light-gas mixture;
condensed-mode fractions depend on it; the polymer's presence in the bed (sorption of hexene and
isopentane in the polymer, which raises the apparent solubility) is not modelled.

## D-010 Preliminary LCI and the library link (2026-12-13)

Decided: `lca/lca.yaml` takes the foreground exchanges per kg of pellets from the balance: ethylene
(link: ethylene-1 product ETHYLENE), hexene (link: linear-alpha-olefins-1 product C6), nitrogen
(asu-1), pellet water (demineralised-water-1), hydrogen (shared background), electricity, cooling
water, wastewater and waste polymer incineration through shared mappings, the catalyst,
triethylaluminium and additives through the shared screening entries `ziegler-natta-catalyst`,
`triethylaluminium` and `specialty-organic-additive`; isopentane (no library producer, not in the
shared vocabulary) is **counted as isobutane**, a stated proxy (1.3 g/kg of pellets, so a small
share of the burden; replace it when a C5 producer exists). The result of `assess lca` in the process folder is partial (the
climate result counts only the flare's CO2, 0.026 kg/kg); the Atlas build adds the linked
backgrounds. Fugitive losses, flare NOx, CO and soot and the treaters' regeneration
are declared exclusions.

## D-011 Benchmarks (2026-12-13)

KPIs in `benchmarks/polyolefins.yaml` against the POL BREF's LLDPE plant data and the eco-profile:
monomer consumption 1010 kg/t against 1015 kg/t (BAT) and 1015-1026 (average, Table 3.13);
electricity 248 kWh/t against 362 kWh/t of the eco-profile (a lower bound: the utilities are not
counted); dust 11 g/t (BAT level, taken as the emission estimate). VOC and direct energy: the
concept has no fugitive or steam model, so they are not compared.

## D-012 Polymer dust (2026-12-13)

Decided: the dust of the dryer, conveying and silos, which the flowsheet's vents do not carry, is an
emission estimate of 11 g/t of product (the BAT-associated level, SRC-1 Table 13.5), added to the
inventory as `emission:PEU` and characterised through the shared mapping to particulate matter.
The European average of 27 g/t of Table 3.13 would be 2.5 times higher.

## D-013 The Aspen Plus cross-check (2026-12-19)
An Aspen Plus V14 model of the simulated part (`process/aspen/lldpe-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It holds what D-009 simulates and nothing of the polymer: the cycle gas loop (K-101, K-102, E-101, V-101, the splitter S-101, the mixers), the pumps P-101 and P-102, the recovery gas compressor K-201 with its coolers and V-202, the vent recovery K-203, M-203, E-203, V-203 and the let-down VV-01. The bed, degasser, purge bin, extruder and silos are left out as in DWSIM (`exclude`), and their outlets S16, S21 and S25 are the model's feeds; Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: (1) aliases: the draft stopped on the isomer formulas. Ethylene `C2H4`, 1-hexene `1-HEXENE` (336.4 K probed at 101.3 kPa, measured 336.6 K) and isopentane `C5H12-2` (300.3 K, measured 301.0 K; `C5H12-1` boils at 309.5 K, n-pentane, and `C5H12-3` at 282.6 K, neopentane). (2) The three polymer compounds PEU, PHU and HEND are in no databank: they carry no flow in the simulated part (D-009: the polymer units are at zero there), so they are in the model with a hand-written `PROP-DATA` of molecular weights only (28.054, 84.162 and 2.016), as tdi-1 did (core#584). (3) The compressors K-201 and K-203 are multistage compressors with intercoolers where isopentane condenses; Aspen stops on "liquid phase present, no liquid separation specified". Each now has a liquid product (`PRODUCTS gas / liquid GLOBAL L`) and a mixer at the outlet pressure (2000 kPa and 2100 kPa) joins it to the gas, so S26 and S29 are the plant's two-phase streams. The liquid is not pumped back to the discharge pressure, which costs nothing in the mixer. (4) Without (3) the run solved with errors and K-201's power was 30.6 % above DWSIM's.

The model ends with no error in the input; the run has 1 block message (P-102 below). Temperatures, pressures and the flash splits are authored by the case, so the check tests the compressors and pumps, the energy balance and the loop. Of 284 values compared, 2 duties and 6 fractions are beyond the listing threshold. Listed differences (ADR 0113); none is critical:
- P3 (P-101, make-up liquid pump): 2.68 against 2.98 kW (-9.9 %), and P7 (P-102, recovered liquid pump): 0.222 against 0.203 kW (+9.3 %). **Model choice** with **property data** (the pump work follows the liquid density of 1-hexene and isopentane in each databank; cause not traced further, the absolute differences are 0.3 and 0.02 kW). Not critical; sizing takes the larger of the two for each.
- S27 and S28 (V-202 vapour and liquid): the vapour flow +4.6 %, nitrogen -0.012 in S27's mole fraction, S27/S28 temperature +3.2 K (321.4 against 318.15 K). **Model choice**: V-202 is adiabatic (the case authors its duty as zero), so its temperature follows the mixed compressor outlet; in Aspen the liquid is separated at each cooler (3) and is not compressed in the next stage, as it is in DWSIM, which changes the enthalpy of the mixed outlet; not established beyond that. Not critical: the stream is the recovery loop's, and the cycle gas itself agrees.
- P4 (K-201) +3.7 %, P5 (K-203) +3.2 %, Q2 (K-201's coolers) -1.4 %, P2 (K-102) +0.2 %, Q1 (E-101) -1.0 %: within the listing threshold and not listed in the cross-check; cited for the loop's agreement (the cycle gas compressor, 3.4 MW, is the plant's largest machine). The cycle gas S5 to S6 and S8 to S14 agree within 0.6 % in flow and 0.0017 in fraction.
- P-102 warns that its feed has 0.11 % vapour: **convention**: the feed is a liquid at its bubble point and a trace of vapour in Aspen's flash is a matter of the two databanks' vapour pressures; the pump's 0.2 kW is not affected materially.

Open: none. The tracker is #1942.
## Limits

- L-1 The conversion per pass, the bed temperature and the gas flow are balanced, not predicted: no
  kinetics, no mixing, no sorption, no particle model; the bed heat residual is 0.8 %.
- L-2 Peng-Robinson default binary parameters; the dew point of the cycle gas with hexene and
  isopentane is the model's, not measured.
- L-3 Catalyst, cocatalyst, additives, treaters, steam, flare NOx, fugitives and site utilities are
  assumed or left out (D-008, D-010).
- L-4 No grade changes, start-ups or catalyst kill; one steady design case.
- L-5 No P&IDs, layout or safety study; the equipment list is not sized.
