# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Every value without a
source is ASSUMED. The balance behind the flowsheet is `scripts/nm_balance.py`; `scripts/gen_materials.py`,
`scripts/gen_reactions.py` and `scripts/gen_flowsheet.py` write `process/materials.yaml`,
`process/reactions.yaml` and `process/flowsheet.yaml` from it. Tools: cheme 1.14.0 at the library's CI pin
(core commit 067587fa5985952c087d02f14ed36b61f40fc86a), 2026-12-10; the ideal-gas data of materials.yaml come from
`cheme chemistry thermo` of core main (commit 2513faf1), the same `chemicals` package values.

## D-001 Scope: a multi-output plant, nitromethane as the functional unit (2026-12-10)
Decision: model the vapour-phase nitration of propane with nitric acid as one plant that makes nitromethane,
nitroethane, 2-nitropropane and 1-nitropropane; the functional unit of the LCI is 1 kg of nitromethane at the
plant gate. Tier 1 sourced inventory plus a balanced PFD at concept level, not a kinetic design.
Reason: all published vapour-phase processes give the four products together in a fixed mix (WO2009129099A1).
Rejected: a nitromethane-only model (it would hide the allocation); the Kolbe-type route (chloroacetate plus
nitrite) and nitration of methane or of an ethane/propane mix: sourced only in outline, left as variants
(D-011) and as an open follow-up of the entry's issue (I-14).
Assumes: the four products leave in the proportions of D-003.

## D-002 Capacity and operating time (ASSUMED)
5 kt/a nitromethane at 8000 h/a (625 kg/h), with 3.8 kg of the other three nitroalkanes per kg of nitromethane
(3054 kg/h of product in total: 634 NM, 162 NE, 1766 2-NP, 492 1-NP). The US reported aggregate volume of
nitromethane was about 11 kt in 2023 (PubChem CID 6375, EPA CDR); the capacity is a chosen mid-size plant, not a
producer figure. Own product targets are in the design basis (no producer specification is used).

## D-003 Product mix and acid strength
Decision: the crude nitroalkane mix is the vapour-phase case of US 8,410,323 B2 (Table 3, which lists the
crude after its neutralisation and water wash as nitromethane 20.4, nitroethane 5.0, 2-nitropropane 56.5 and
1-nitropropane 15.7 wt%; its conditions are 70 wt% acid, 185 psi, 370 C, 2.3 s residence and propane:acid 4:1),
renormalised to 100 %. Other open splits (nitromethane share): about 25 wt% in the commercial process
(WO2009129099A1, background), 13 wt% without additive at 425 C and 69 wt% acid (US 3,272,874, run A), 4-7 %
selectivity (CN104003885A), 23-35 wt% in the NO2 route (US 4,260,838). The share of nitromethane therefore ranges
between about 4 and 35 wt%; it changes the plant size per kg of nitromethane and the nitromethane purification
but not the mass-allocated burden (D-008).
Acid at the reactor: 70 wt% (US 8,410,323 B2 70; US 3,272,874 69; US 2,418,241 75-78). The library's supply is the
60 wt% acid of nitric-acid-1 (so that the LCI link is kg for kg); a concentrator C-501 (lumped azeotrope-breaking
distillation: the HNO3-water azeotrope boils at about 68 wt%, so 70 wt% needs an entrainer or extractive agent,
not modelled in detail) takes the fresh 60 wt% acid and the recovered 45 wt% acid to 70 wt%; its reboiler is
1.5 times the latent heat of the water removed (ASSUMED) on LP steam (3.5 MW), and its overhead water (3.7 t/h,
taken as free of acid) is the NOx absorber's water, leaving 1.5 t/h of process-water make-up. Result: the reactor
sees 70 wt% acid as in the source case, instead of the 50 wt% of a plain mix of the two acids that the first
version of this folder had (that mix doubled the water to be vaporised and was outside every source).
Assumes: the product mix does not change with the recycles or the pressure.

## D-004 Reaction model: stoichiometric lump with a specified split
Decision: eight lumped reactions in `process/reactions.yaml`: four nitrations (nitromethane with acetaldehyde,
nitroethane with formaldehyde, 2-nitropropane, 1-nitropropane), oxidation to acetone, and three oxidations to CO2
with NO, N2O or N2 as the acid's reduction product (NO is also the reduction product of the C-C scission
routes). Conditions: propane:acid 4:1 (US 2,153,065 claim and US 8,410,323 B2; CN104003885A gives 2-6; US
2,418,241 4-6), acid converted completely per pass, propane conversion per pass 12.8 %, reactor outlet 643 K (mean
370 C of US 8,410,323 B2) at 1275 kPa(a) (185 psi), feed 440 K (above the feed's dew point, ASSUMED), cooled reactor.
Split of the propane MOLECULES that react, ASSUMED: 70 % to the four nitration routes, 16 % acetone, 14 % to the CO2
routes. On a carbon basis that is 55.8 % of the reacting carbon in nitroalkanes, 14.2 % in aldehydes, 16.0 % in
acetone and 14.0 % in CO2 (the first version said "70 % on carbon", which it was not).
Acid nitrogen: 35.8 % ends in nitroalkanes (by construction), 60.2 % as NO, 3 % as N2 (ASSUMED) and 1 % as N2O
(ASSUMED base, range 0.15 to 3 %), acid use 1.96 mol per mol of propane reacted. Open evidence: US 2,418,241
(vapour phase, 75-78 wt% acid, propane:acid about 4-6:1) states that about 37 mol% of the acid is converted to
nitroalkanes, about 57 % is reduced to NO and the rest is lost, mostly as acid in the water formed, so N2O plus
N2 is well below 6 % of the acid nitrogen; the model's 35.8 / 60.2 / 4 is within that. The liquid-phase,
235-285 C, 1400 psi examples of US 8,519,199 B2 / WO2009129099A1 measure N2O at 0.03-0.15 kg per kg of
nitroalkanes (about 7.7 % of the acid nitrogen in their Example 1) and N2 at about 13 %: a different regime, an
upper analogue and not a base. The N2O range 0.15 to 3 %: the low end follows from the reported N2O of the whole
site of the sole US producer (EPA GHGRP facility 1002263, subpart V nitric acid, 28-128 t/a for 2010-2023, 63 t in
2023) if the plant's vent were absorbed in that site's nitric acid plant; it is a cross-check of order of
magnitude only, since a nitroparaffin vent is not a GHGRP source category and the routing is not known. The acid
nitrogen split is the main driver of the LCA (D-009). A CO route is not modelled (the oxidiser would turn it into
CO2; negligible for the climate result).
Reason: no open source gives yields on nitric acid or propane for the vapour phase except that single sentence of US
2,418,241; US 4,260,838 gives consumptions for the NO2 route (1.95 kg propane and 1.27 kg NO2 per kg of
nitroalkanes in its control run, 0.82 kg propane in a run with 2-nitropropane recycle; 0.96-1.08 at 300-320 C),
and the model's 0.79 kg propane per kg of product is near the low runs. The acetone share and the CO2 routes are
ASSUMED.
Rejected: kinetic radical model (no kinetic data).

## D-005 Separation: layers, stripper and columns
Decision: quench to 313 K at 1200 kPa(a) and a three-phase split: gas (propane, CO2, NO, N2O, N2); organic layer
with the fractions of ASSUMED phase distribution (nitromethane 68, nitroethane 80, nitropropanes 95, acetaldehyde 20,
formaldehyde 5, acetone 40 % to the organic layer; water in the organic layer 1.5 wt%); aqueous layer. The
nitromethane in the aqueous layer is 3.5 wt%, below its water solubility (9.5 g per 100 g at 20 C, RU2258062C1).
The aqueous stripper returns 99 to 99.9 % of the nitroalkanes, 90 % of the acetone and 20-50 % of the aldehydes
to the organic layer; the organic layers go to a light-ends and dehydration column (aldehydes and 99.5 % of the
acetone out; 97 % of the water to a decanter), then three columns: nitromethane (99.5 % of the nitromethane
overhead), nitroethane, 2-nitropropane against 1-nitropropane. The calculated product purities are 98.6, 94.6, 99.6
and 98.9 wt%. All splits are ASSUMED; they are consistent with a published extractive heads column (US 4,394,220:
water extraction removes up to 90 % of the formaldehyde and up to 80 % of NOx from the heads) and with the
neutralisation and water wash named in US 8,410,323 B2 for acids (not modelled: I-08). Column duties:
(R + 1) times the distillate's latent heat, with reflux ratios of 2, 8, 6, 6 and a stripping steam of 0.15 kg/kg
feed, ASSUMED; each condenser duty is set equal to its reboiler duty (concept simplification). For comparison the
dividing-wall column of US 8,410,323 B2 (one column for the 2-nitropropane cut) needs 1835 BTU per lb of its crude
feed (1855 in a figure caption of the patent).
The wastewater (5.1 t/h) is 5.3 wt% organics (acetaldehyde 3.6, formaldehyde 0.9, acetone 0.6 wt%), a theoretical
oxygen demand of about 90 g O2/kg, and goes to deep-well disposal (D-009).
Rejected: azeotropic detail of nitromethane and water (no open VLE used); a heterogeneous model.

## D-006 Propane recovery, NOx and vent
Decision. Propane recovery (S-301): partial condensation of the quench gas (1.2 MPa) at 253 K with propane
refrigeration (propane vapour pressure there 244.5 kPa, heat of vaporisation 17.7 kJ/mol; thermo package), which
leaves about 20 mol% propane in the gas; the rest is absorbed in a lean oil and stripped (lumped, solvent
circulation and make-up not modelled), for 99.8 % propane recovery overall (ASSUMED). Cold duty 2.2 MW, COP half the
Carnot value (1.95), refrigeration power 1.1 MW and heat rejected 3.3 MW to cooling water, stripper 0.17 MW LP steam.
The recovered propane carries 5 % of the CO2, NO, N2O and N2 of the gas with it (ASSUMED, dissolved or entrained), so
the recycle loop holds these inerts at steady state (they pass the reactor unchanged, ASSUMED) and the rest leaves as
the off-gas, which is the purge. The recycle compressor handles 16.4 t/h.
The off-gas NO is oxidised with air (1.5 times the stoichiometric oxygen) and absorbed to 45 wt% acid with 95 % NO
recovery (ASSUMED; US 8,519,199 states the non-nitroalkane nitric acid is recovered as NO); the recovered acid
goes to the concentrator (D-003). The vent (0.96 mol% NO, 0.39 mol% N2O, 7 mol% CO2) passes a thermal oxidiser for the
propane slip and the surplus light ends. No NOx or N2O abatement in the base case (I-03).
Abatement variant (computed sensitivity, not a flowsheet case): tertiary N2O decomposition and SCR as in
nitric-acid-1 at 90 % each (ASSUMED) leave 0.00076 kg N2O and 0.0031 kg NO per kg of product, and consume about 0.016
kg NH3 per kg of product (1 mol NH3 per mol NO removed, ASSUMED; no mapping, a gap); the climate result of D-009
falls to 1.33 kg CO2-eq per kg nitromethane.
Reason: the sources say NOx is recovered and recycled, with no numbers; real plants abate NOx. Mixing air with the NO
and propane-bearing off-gas is a hazard; here air meets only the off-gas, whose propane slip is 0.4 mol% (I-02).

## D-007 Energy and utilities
Decision: the propane (fresh and recycled, with its inerts) is heated alone in a fired heater coil from 308 to about
694 K (421 C, below the 500 C of US 2,153,065 and below its cracking limit), efficiency 85 % ASSUMED; the 70 wt% acid
is injected into the hot propane at the reactor inlet and vaporised there, so that the mixture is at 440 K; the
reactor's removed heat (1.5 MW) goes into the propane heating. The heater fuel is the light ends: 78 % of the 5.8 MW
of the light ends cover the fired duty (4.5 MW fuel, 3.8 MW delivered); the rest goes to the oxidiser; no natural
gas is needed in the base case. Fuel nitrogen of the nitroalkane traces goes to N2 (NOx not estimated, I-05).
All reboilers, the acid concentrator and the strippers use LP steam 450 kPa(a) (421 K): the nitroalkane columns have
bottoms at 390-400 K, so the wall temperature stays below 421 K (D-010). Electricity: propane recycle compressor,
absorber air to 1.2 MPa (70 % isothermal), refrigeration, pumps (5 kWh/t of liquid); total 2.0 MW. Duties come from
`scripts/nm_balance.py` (ideal-gas enthalpies of process/materials.yaml, heats of vaporisation of the thermo package,
frozen in the script). Core's heat of reaction for T-401 (Q13) is the model's; the heater duty Q1 and the reactor heat
Q2 are the script's (the firebox's heat is not written by core: no energy_port set).
Reason: the reactor needs vapour feed above the dew point; US 2,153,065 preheats the propane alone and vaporises the
acid in it.

## D-008 Allocation between the four nitroalkanes: mass
Decision: the LCI is allocated by mass between nitromethane, nitroethane, 2-nitropropane and 1-nitropropane
(share of nitromethane 20.8 %); one kg of any of them carries the same burden. The Atlas entry is
`allocation.nitromethane-1` of lci/mappings.yaml, rule `deviation`.
Reason, in the order of the library's hierarchy (ADR 0007) and of TfS PCF Guideline v3 section 5.2.9: (1)
subdivision is impossible (one reactor, one quench and recovery set, shared columns); (2) no sector rule is known;
(3) substitution is rejected: there is no dominant identifiable substitute route for the three co-products as a
set (the Kolbe route makes nitromethane alone; it is not a substitute for them); (4) the price ratio decides: there
is no open price per kg for the four (the registry records none and UN Comtrade HS 2904.20 lumps all nitro
derivatives), so the ratio is ASSUMED to be 5 or below; the guideline then takes physical allocation, mass being
prioritised in doubt (its footnote 2); the library's own rule (docs/registry.md, Missing prices) is the same
fallback and is the reason for stating mass as a deviation. If the ratio is above 5, economic allocation is
required (I-04).
Sensitivities computed in the study (lca/results.md): energy (LHV) allocation gives nitromethane 12.2 % and 1.88 kg
CO2-eq (41.5 % below mass); allocation of the nitrogen-bearing flows by moles of product, one N per molecule
(TfS 5.2.9.4; applied here to all flows), gives 27.3 % and 4.22 kg CO2-eq (31 % above mass). Economic allocation: not
computed.
A property of the rule: the burden per kg does not move when the product mix changes, only the absolute size does.
Rejected: system expansion; allocation by carbon content (not a rule of the hierarchy).

## D-009 LCI, backgrounds and what the result is
Cradle-to-gate, 1 kg nitromethane, foreground from the flowsheet (lca/lca.yaml). Backgrounds: nitric acid from
nitric-acid-1 kg for kg of 60 wt% solution; propane as the NGL of natural-gas-processing-1 (PROXY: an ethane-
propane mix, mass allocated with sales gas; the fractionation of propane itself is not in the dataset); steam as heat
from steam; process water and cooling water through the shared entries; electricity from US EPA eGRID2023 (subregion
SRMV, at generation, direct emissions only: no upstream and no losses). Wastewater: the cited commercial practice is
deep-well injection (WO2009129099A1: biotreatment is not practical with the commercial waste stream), for which no open
dataset exists; the base case states that route, links no wastewater plant of the Atlas, and the build falls back to
the shared average wastewater treatment as a PROXY that does not represent the organics (about 90 g O2/kg). A
biological treatment would be an optimistic variant against the source's statement.
Result of the stand-alone study: 3.2 kg CO2-eq per kg nitromethane (mass allocated), a partial screening carbon
footprint: N2O 2.09 (65 %), CO2 0.90 (28 %), electricity 0.22 (7 %); the gaps (nitric acid, propane, process water, LP
steam, wastewater, cooling water) are listed in lca/gaps.csv. The N2O dominates and rests on the ASSUMED share
(D-004). Sensitivity of the same result to the N2O share of the acid nitrogen: 0.15 %: 1.4; 1 % (base): 3.2; 3 %: 7.3;
7.7 % (the liquid-phase analogue, not this regime): 16.8; 90 % abatement of the base: 1.3; no N2O: 1.1 kg CO2-eq per
kg. The Atlas build links the nitric acid and propane proxy; its total is higher (adds nitric-acid-1 with its own N2O).
Climate method: GWP100 (the eGRID and packaged factor sets differ in AR5/AR6: flagged by core as a method mix).
Consistency with the TfS PCF Guideline v3 (checked against its main rules, not certified): cradle-to-gate boundary,
declared unit 1 kg, GWP100, fossil carbon only (no biogenic carbon here), allocation by the hierarchy with mass as the
stated fallback when prices are missing, no primary data (all values concept estimates, so the result is a
screening value, not a PCF to be reported), capital goods excluded (cut off).

## D-010 Reactor-hazard screen and safety
`cheme process reactor-hazards`: the reactor R-101 has an adiabatic temperature rise of several hundred K for the
feed mixture from 440 K; the cooling of the tubular reactor and the large propane excess are the safeguards that the
design relies on, not yet analysed. No MTT and no TD24, so no Stoessel class is assigned (a recorded data gap). The
open source for the thermal stability of the nitroalkanes (DSC decomposition energies above 500 J/g and TD24) is
Maule, Razzetti, Restelli, Palmieri, Colombo, Ballini, Org. Process Res. Dev. 2021, 25, 781-788,
doi:10.1021/acs.oprd.0c00433 (CC BY 4.0); it could not be opened here and is the first open item (I-11): its onset,
energy and TD24 for nitromethane, nitroethane, 1- and 2-nitropropane replace this paragraph, and the Stoessel classes
of the columns follow.
Design consequences taken: (a) a fired coil never carries a premixed propane and acid or NOx mixture: only the
propane (with recycle inerts, no oxidant) is fired and the acid is injected at the reactor inlet (US 2,153,065);
(b) all nitroalkane reboilers use LP steam (421 K saturation) instead of MP steam, to keep the wall temperature near
the bottoms temperature (390-400 K), and a maximum wall temperature is to be set from the TD24 (I-11); (c) no alkaline
wash and no isolated dry nitronate salts are modelled (I-08). Statements on hazards that rest on open sources: nitromethane
may explode if heated or strongly shocked, especially if mixed with acids or bases, and reacts violently with strong
bases and amines (CAMEO Chemicals record via PubChem CID 6375; ICSC). A hazard study of the NO oxidation with air next
to propane, of the vapour-phase feed (flammability, minimum oxygen concentration) and of the columns is open (I-02).

## D-011 Variants not modelled
(a) The Kolbe-type chloroacetate/nitrite route (RU2258062C1: 101-110 C, 50-55 % yield) and the dimethyl sulfate route
(CN103553924B, RU2109728C1): sourced in outline only; single-product; the by-products NaCl, CO2 and glycolate are a
stoichiometric inference, not named by the patent. (b) Nitration of an ethane/propane mix or of methane (US
4,421,940: catalytic, Sr nitrate on alumina at 7 psig, methane to nitromethane at about 35-41 % selectivity and 8-9 %
conversion, 380-425 C): a product mix richer in nitromethane. (c) The high-pressure liquid-phase route
(WO2009129099A1, 215-325 C, at least about 6.9 MPa): 2-nitropropane selective, at most 3 wt% nitromethane.

## Open items
- I-01 Product split and yield on nitric acid and propane for the vapour-phase process: US 2,418,241 gives the acid
  split; look for Nakahara et al. 1979 and Albright 1966 (not accessed).
- I-02 Hazard analysis of the NO oxidation with air, of the vapour-phase feed (flammability) and of the columns.
- I-03 NOx and N2O abatement of the vent (95 % NO recovery is ASSUMED, N2O not abated, no SCR); read the Louisiana Title V
  permit of the producer (AI 1556) for limits.
- I-04 Prices of the four products for the economic allocation and the WBCSD ratio (USITC DataWeb HTS 10-digit unit
  values for 2904.20 subheadings as a lead).
- I-05 Heater and oxidiser NOx, CO and unburnt organics (AP-42 factors).
- I-06 Fugitive emissions (component counts).
- I-07 Dissolved gases and vent streams of the columns.
- I-08 Acid removal wash of the organic layer (acetic acid), its waste and the hazard of alkaline salts.
- I-09 The concentrator C-501 is lumped: entrainer, its losses and the real duty.
- I-10 Propane as a pure fractionated product instead of the NGL proxy; the US Gulf Coast background.
- I-11 TD24, MTT and Stoessel class from calorimetry: read Maule et al. 2021; set the maximum wall temperature.
- I-12 Equipment list, sizing, P&IDs: not started (concept stage only); lean-oil solvent of the propane recovery.
- I-13 A dataset for deep-well injection (or an incineration variant of the aqueous stream) instead of the wastewater proxy.
- I-14 The Kolbe/chloroacetate variant for China (single output) is not built; a follow-up of the entry's issue.
