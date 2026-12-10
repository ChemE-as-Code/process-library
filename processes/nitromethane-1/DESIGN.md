# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Every value without a
source is ASSUMED. The balance behind the flowsheet is `scripts/nm_balance.py`; `scripts/gen_reactions.py` and
`scripts/gen_flowsheet.py` write `process/reactions.yaml` and `process/flowsheet.yaml` from it. Tools: cheme
(core main, commit 2513faf1a55f8f1166d2000b2a69b78de18cab71, core-new of the work tree, 2026-12-10).

## D-001 Scope: a multi-output plant, nitromethane as the functional unit (2026-12-10)
Decision: model the vapour-phase nitration of propane with nitric acid as one plant that makes nitromethane,
nitroethane, 2-nitropropane and 1-nitropropane; the functional unit of the LCI is 1 kg of nitromethane at the
plant gate. Tier 1 sourced inventory plus a balanced PFD at concept level (Tier 2 target in the priority brief),
not a kinetic design.
Reason: all published vapour-phase processes give the four products together in a fixed mix (WO2009129099A1).
Rejected: a nitromethane-only model (it would hide the allocation); the Kolbe-type route (chloroacetate plus
nitrite, RU2258062C1) and nitration of methane or of an ethane/propane mix: sourced only in outline, left as
variants (D-011).
Assumes: the four products leave in the proportions of D-003.

## D-002 Capacity and operating time (ASSUMED)
5 kt/a nitromethane at 8000 h/a (625 kg/h), with 1.1 kg of the other three nitroalkanes per kg of nitromethane
(3054 kg/h of product in total). The US reported aggregate volume of nitromethane was about 11 kt in 2023
(PubChem CID 6375, EPA CDR); the capacity is a chosen mid-size plant, not a producer figure. Own product targets
are in the design basis (no producer specification is used).

## D-003 Product mix and feed acid
Decision: the crude nitroalkane mix is the vapour-phase case of US 8,410,323 B2 (Table 3, which lists the
vapour-phase crude as nitromethane 20.4, nitroethane 5.0, 2-nitropropane 56.5 and 1-nitropropane 15.7 wt%; its
conditions are 70 wt% acid, 185 psi, 370 C, 2.3 s residence and propane:acid 4:1), renormalised to 100 %.
Reason: the only open document that gives a complete four-product split together with conditions. Other open
splits (nitromethane share): about 25 wt% in the commercial process (WO2009129099A1, background), 13 wt% without
additive at 425 C and 69 wt% acid (US 3,272,874, run A), 4-7 % selectivity (CN104003885A), 23-35 wt% in the NO2
route (US 4,260,838). The share of nitromethane therefore ranges between about 4 and 35 wt%; it changes the plant
size per kg of nitromethane and the nitromethane purification but not the mass-allocated burden (D-008).
Feed acid: 60 wt% (the weak acid of nitric-acid-1, so that the LCI link is exact); the sources use 69-70 wt%. A
concentrating step is not modelled (I-09).
Assumes: the mix does not change with the recycles, with the acid strength used here or with the pressure.

## D-004 Reaction model: stoichiometric lump with a specified split
Decision: seven lumped reactions in `process/reactions.yaml`: four nitrations (nitromethane with acetaldehyde,
nitroethane with formaldehyde, 2-nitropropane, 1-nitropropane), oxidation to acetone, and two oxidations to CO2
(with NO and with N2O as reduction product); NO is the nitric acid's reduction product in the C-C scission
routes. Conditions: propane:acid 4:1 (US 2,153,065 claim and US 8,410,323 B2; CN104003885A gives 2-6), acid
converted completely per pass, propane conversion per pass 12.6 %, reactor outlet 643 K (mean 370 C of US
8,410,323 B2) at 1275 kPa(a) (185 psi), feed 440 K (above the feed's dew point, ASSUMED), cooled reactor.
Split of the propane that reacts, on carbon, ASSUMED: 70 % to nitroalkanes (the mix of D-003), 16 % acetone,
13 % CO2 with NO, 1 % CO2 with N2O. The resulting nitric acid use is 1.98 mol per mol of propane reacted, of
which 35 % ends in nitroalkanes (the rest as NO, which is recovered, and N2O).
Reason: no open source gives yields on nitric acid or propane for the vapour-phase process (US 3,272,874 and
US 2,153,065 report none; US 4,260,838 gives consumptions for the NO2 route: 1.95 kg propane and 1.27 kg NO2 per
kg of nitroalkanes in its control run, which suggests our 70 % carbon selectivity, with propane recycle, is not
pessimistic). The acetone share, the CO2 routes and the N2O share are ASSUMED; US 8,410,323 B2 reports acetone
in the high-pressure crude only. The N2O route has no open number and is a driver of the climate result (D-009).
Rejected: kinetic radical model (no kinetic data).

## D-005 Separation: layers, stripper and columns
Decision: quench to 313 K at 1200 kPa(a) and a three-phase split: gas (propane, CO2, NO, N2O); organic layer with
the fractions of ASSUMED phase distribution (nitromethane 68, nitroethane 80, nitropropanes 95, acetaldehyde 20,
formaldehyde 5, acetone 40 % to the organic layer; water in the organic layer 1.5 wt%); aqueous layer. The
nitromethane in the aqueous layer is 2.1 wt%, below its water solubility (9.5 g per 100 g at 20 C, RU2258062C1).
The aqueous stripper returns 99 to 99.9 % of the nitroalkanes, 90 % of the acetone and 20-50 % of the aldehydes
to the organic layer; the organic layers go to a light-ends and dehydration column (aldehydes and 99.5 % of the
acetone out; 97 % of the water to a decanter), then three columns: nitromethane (99.5 % of the nitromethane
overhead), nitroethane, 2-nitropropane against 1-nitropropane. The calculated product purities are 98.6, 94.6,
99.6 and 98.9 wt%. All splits are ASSUMED; they are consistent with a published extractive heads column
(US 4,394,220: water extraction removes about 90 % of the formaldehyde and 80 % of NOx from the heads) and with
the neutralisation and water wash named in US 8,410,323 B2 for acids (not modelled: I-08). Column duties:
(R + 1) times the distillate's latent heat, with reflux ratios of 2, 8, 6, 6 and a stripping steam of 0.15 kg/kg
feed, ASSUMED. For comparison the dividing-wall column of US 8,410,323 B2 (one column for the 2-nitropropane cut)
needs 1835 BTU per lb of its crude feed.
Rejected: azeotropic detail of nitromethane and water (no open VLE used); a heterogeneous model.

## D-006 NOx, propane and vent
Decision: propane recovery 99.8 % (absorption, lumped), recycled by a compressor. The off-gas NO is oxidised with
air (1.5 times the stoichiometric oxygen) and absorbed to 45 wt% acid with 95 % NO recovery (ASSUMED; US
8,519,199 states the non-nitroalkane nitric acid is recovered as NO), and the recovered acid goes to the reactor.
The vent, at 1 mol% NO, 0.4 mol% N2O, 7 mol% CO2, passes a thermal oxidiser for the 0.4 mol% propane slip. No NOx
or N2O abatement (I-03). Dissolved gases in the liquid layers are neglected (I-07).
Reason: the sources say NOx is recovered and recycled, with no numbers. Mixing air with the NO-propane
mixture is a hazard; here air meets only the off-gas that holds 0.4 mol% propane (I-02).

## D-007 Energy and utilities
Decision: fired heater (efficiency 85 %, ASSUMED) heats the reactor feed from 308 to 440 K and vaporises the
acid, water and fresh propane; the reactor's removed heat (0.9 MW) goes into it; the light ends (5.8 MW) and 200
kg/h of natural gas supply the fuel. Utilities: LP steam 450 kPa(a), MP steam 1500 kPa(a), cooling water 25/35 C,
electricity for compression (propane recycle, air to 1.2 MPa, 70 % isothermal) and pumps (5 kWh/t of liquid).
Reason: the reactor needs vapour feed above the dew point and only fired heat reaches 440 K from the available
steam levels; burning the aldehyde-bearing light ends is a use of a waste or fuel stream. Fuel nitrogen of the
nitroalkane traces in the light ends goes to N2 (NOx not estimated, I-05).
Duty values come from `scripts/nm_balance.py` (ideal-gas enthalpies of process/materials.yaml, heats of
vaporisation of the thermo package, frozen in the script). Core's heat of reaction for T-401 (Q13) is the
model's. The heater duty Q1 and the reactor heat Q2 are the script's; core's firebox heat is not written
(no energy_port set).

## D-008 Allocation between the four nitroalkanes: mass
Decision: the LCI is allocated by mass between nitromethane, nitroethane, 2-nitropropane and 1-nitropropane
(share of nitromethane 20.8 %); one kg of any of them carries the same burden. The Atlas entry is
`allocation.nitromethane-1` of lci/mappings.yaml, rule `deviation` (the WBCSD fallback when prices are
missing).
Reason, in the order of the library's hierarchy (ADR 0007): (1) subdivision is impossible (one reactor, one
quench and recovery set, shared columns); (2) no physical relationship sets the shares; they are chemicals sold by
mass; (3) the WBCSD price rule needs the price per kg of each product, and there is no open price (the registry
records none); with a price ratio below 5 (ASSUMED) the rule gives mass. Result per kg nitromethane: 6.5 kg
CO2-eq (partial, D-009). Energy (LHV) allocation is computed in lca/results.md for comparison: nitromethane would
carry 12.2 % (LHV 11.1 MJ/kg against 17-21 MJ/kg for the others) and 3.8 kg CO2-eq. Economic allocation: not
computed; nitromethane is usually the dearer of the four, which would raise its share (I-04).
A property of the rule: the burden per kg does not move when the product mix or the plant
split changes, only the absolute size does.
Rejected: system expansion (the other routes for nitromethane are not modelled); allocation by the carbon or
nitrogen content (not a rule of the hierarchy).

## D-009 LCI, backgrounds and what the result is
Cradle-to-gate, 1 kg nitromethane, foreground from the flowsheet (lca/lca.yaml). Backgrounds: nitric acid from
nitric-acid-1 kg for kg of 60 wt% solution; propane as the NGL of natural-gas-processing-1 (PROXY: an ethane-
propane mix, mass allocated with sales gas; the fractionation of propane itself is not in the dataset);
steam as heat from steam; process water, cooling water and wastewater through the shared entries and utility
datasets; electricity from US EPA eGRID2023 (subregion SRMV, at generation, direct emissions only: no upstream
and no losses); natural gas upstream is a gap in the stand-alone study and linked in the Atlas build. The
carbon-footprint result of the stand-alone study (6.5 kg CO2-eq per kg nitromethane) holds only the foreground
emissions and the electricity, because the open packages have no chemicals backgrounds; 8 exchanges are gaps.
It is dominated (82 %) by the ASSUMED N2O of the vent (D-004). Not a complete LCA; a screening carbon
footprint; the library Atlas build links the nitric acid and propane proxy and shows no gap for this entry.
Climate method: GWP100 (the eGRID and packaged factor sets differ in AR5/AR6: flagged by core as a method
mix). Consistency with the TfS PCF Guideline v3 (checked against its main rules, not certified): cradle-to-gate
boundary, declared unit 1 kg, GWP100, fossil carbon only (no biogenic carbon here), allocation by the
hierarchy with mass as the stated fallback when prices are missing, no primary data (all values concept
estimates, so the result is a screening value, not a PCF to be reported), capital goods excluded (cut off).

## D-010 Reactor-hazard screen
`cheme process reactor-hazards`: the reactor R-101 has an adiabatic temperature rise of 596 K for the feed
mixture (MTSR 1036 K) from 440 K; the cooling of the tubular reactor and the large propane excess are the
safeguards that the design relies on, not yet analysed. No MTT and no TD24 (no sourced decomposition
calorimetry of nitromethane or of the nitric acid/propane mixture), so no Stoessel class is assigned (a recorded
data gap). Nitromethane is an energetic compound: sensitised by bases and amines; no dry nitronate salts; avoid
adiabatic compression and alkaline washes. The LCI and the PFD do not contain a caustic wash (I-08).
Core: the energetic-compound screen (core issue 455) is not run here (RDKit extra not used).

## D-011 Variants not modelled
(a) The Kolbe-type chloroacetate/nitrite route (RU2258062C1: 101-110 C, 50-55 % yield, NaCl, CO2, glycolate
by-products) and the dimethyl sulfate route (CN103553924B, RU2109728C1): sourced in outline only; single-product,
large salt load. (b) Nitration of an ethane/propane mix or of methane (US 4,421,940: methane to nitromethane at
about 35-41 % selectivity and 8-9 % conversion, 380-425 C): a product mix richer in nitromethane; the vapour-phase
reactor here could take it. (c) The high-pressure liquid-phase route (WO2009129099A1, 215-325 C, at least about 6.9 MPa):
2-nitropropane selective, at most 3 wt% nitromethane.

## Open items
- I-01 Product split and yield on nitric acid and propane for the vapour-phase process: no open complete source
  (best: US 8,410,323 B2 for the split). Look for Nakahara et al. 1979 and Albright 1966 (not accessed).
- I-02 Hazard analysis of the NO oxidation with air next to propane, and of the nitromethane columns.
- I-03 NOx and N2O abatement of the vent (95 % NO recovery is ASSUMED, N2O not abated, no SCR).
- I-04 Prices of the four products for the economic allocation and the WBCSD ratio.
- I-05 Heater and oxidiser NOx, CO and unburnt organics (AP-42 factors).
- I-06 Fugitive emissions (component counts).
- I-07 Dissolved gases and vent streams of the columns.
- I-08 Acid removal wash of the organic layer (acetic acid), its waste and the hazard of alkaline salts.
- I-09 Concentrating the 60 wt% acid to 70 wt% (the patents' strength) and its energy.
- I-10 Propane as a pure fractionated product instead of the NGL proxy; the US Gulf Coast background.
- I-11 TD24, MTT and Stoessel class of the reactor and column hazards from calorimetry.
- I-12 Equipment list, sizing, P&IDs: not started (concept stage only).
