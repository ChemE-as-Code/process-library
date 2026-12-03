# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Fluid catalytic cracking (FCC) of vacuum gas oil with a single-stage, full-combustion
regenerator, a continuous Tier 2 entry of the library. Concept stage: design basis, balanced
BFD/PFD solved by core, the reactor-regenerator heat balance and the process energy balance, an
equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA,
datasheets.

Starting point (2026-12-03): library `main` at 3c0dfa80 with the core pin v1.13.0, and the Tier 1
entry of this folder (`process.yaml`, `README.md`, a hand-written dataset `fcc-vgo-full-combustion`
per t of fresh feed from the REF BREF's utility midpoints, the yields of a worked correlation
example and pseudo-formulas closing the C and H balances). This change keeps the entry's id,
coverage rank (31), family and route, and replaces the Tier 1 dataset by the one generated from
the flowsheet (D-013). Issue: process-library#646. Templates: `hydrotreating-1` on PR #645 (surrogate
lumps, balance script, energy allocation of refinery products) and `propylene-pdh-1` (coke burn
in a regenerator step, exported steam as a co-product). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Barthe, P., Chaugny, M., Roudier, S., Delgado Sancho, L. (2015) Best Available Techniques (BAT) Reference Document for the Refining of Mineral Oil and Gas (REF BREF), EUR 27140 EN, doi 10.2791/010758 | section 2.5 (pp. 52-54: 56 FCC units in the EU-27 in 2008; FCC units designed for heavy vacuum gas oil, RCC for long residue; feed preheated to 250 to 425 degC meets catalyst at about 680 to 730 degC; cracking at 500 to 540 degC and 1.5 to 2.0 barg; feed atomised with steam; catalyst steam-stripped; slurry cooled against the feed and by steam generation; overhead receiver with gas, liquid and sour water; flue gas cooled in a waste heat boiler or, in partial combustion, a CO boiler, an expander possible before; full combustion typical for vacuum distillate feeds, CO 35 to 250 mg/Nm3 with more than 2 % excess oxygen, NOx 300 to 700 mg/Nm3 achievable, platinum promoters may raise N2O; regeneration usually at 700 to 750 degC; Conradson carbon up to 2 to 3 % in a standard FCC); section 3.5 (Table 3.33 p. 164, FCC column: fuel 120 to 2000 MJ/t, electricity 8 to 50 kWh/t, steam consumed 30 to 90 kg/t, steam produced 40 to 60 kg/t, cooling water 5 to 20 m3/t at 17 K, catalyst make-up 0.4 to 2.5 kg/t; virtually all the heat generated in the regenerator; Table 3.34 p. 165 emission factors per m3 of fresh feed, SOx 0.19 to 1.50 kg, NOx 0.107 to 0.416 kg, and emission data 320 to 2500 mg/Nm3 SOx, 180 to 700 mg/Nm3 NOx; Table 3.35 p. 165 CO2 160 to 220 kg/t, units of 1314 and 2350 kt/yr with 110 000 and 200 000 Nm3/h and 207 and 212 kg/t; p. 166 CO 50 to 1200 mg/Nm3 in full combustion, Table 3.36 two units 0.43 and 0.08 kg/t; Table 3.37 p. 167 particulates 0.015 to 0.100 kg/t, average 0.040, of 20 EU units; p. 168 almost 90 % of the fines by weight below 10 um, coke on catalyst about 4 to 5 % w/w; p. 169 feed sulfur split between liquid products, H2S and regenerator SO2 in the approximate ratio 50/45/5); section 3.5.2.2 (waste water 60 to 90 l/t); Table 3.54 p. 181 (catalyst coke from FCC as a refinery fuel: 38 to 40 MJ/kg, 0.11 to 0.3 % S) | read (JRC PDF, text extracted, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-012, benchmarks |
| SRC-2 | TotalEnergies, crude oil data sheet Johan Sverdrup (assay of 1 April 2021, sheet July 2021) | vacuum distillate 375-565 degC: yield 30.1 wt% / 28.5 vol%, 931 kg/m3 at 15 degC, 1.00 wt% S, Conradson carbon 0.5 wt%, aniline point 82 degC, Ni 0 and V 0 mg/kg, total nitrogen 0.17 wt%, basic nitrogen 517 mg/kg, UOP K 11.8 | read (PDF, text extracted, 2026-12-03); manufacturer literature without guarantee, facts only | D-003 |
| SRC-3 | Jechura, J. (2019) Fluidized Catalytic Cracking, CBEN 409 course notes, Colorado School of Mines (updated 1 July 2019) | slide 15 (mass liquid yields usually 90 to 93 %); slide 16 (worked example of the Gary et al. zeolite correlations at 72.0 vol% conversion, feed 25.00 degAPI, Watson K 12.00, 0.50 wt% S; product rates in lb/day, used as the yields: light gases 389,994 with 3.90 wt% S, propane 113,468, propylene 264,749, isobutane 275,362, n-butane 100,375, butylenes 400,492, gasoline 3,732,025, LCO 1,630,520, HCO 620,576, coke 387,452, total 7,915,013; feed sulfur recovered in gasoline 5.3, LCO 17.7, HCO 13.4 and coke 25.3 wt%); slide 23 (the capacity to burn carbon, regenerator metallurgy and cyclone velocity are common limits); slide 24 (riser outlet 950 to 1000 degF); slide 25 (regenerators 1200 to 1500 degF; full burn gives very little CO and simpler waste heat recovery); slide 27 (coke normally 5 to 8 %) | read (PDF, text and slide 16 image extracted, 2026-12-03); © Jechura, no open licence; facts only | D-004, D-005, D-006, D-015 |
| SRC-4 | Abella, J.P., Motazedi, K., Bergerson, J.A. (2015) PRELIM v1.0 documentation, University of Calgary | Table 8 p. 53 (hydrogen contents: hydrotreated FCC feed 12.5 wt% at 24 API / 910 kg/m3, FCC LPG 16.1, FCC gasoline 14.5, FCC LGO 9.8, FCC HGO 8.0, FCC coke 5.9 wt%); section 4.2.5.1 (coke burn supplies the heat of reaction and of vaporisation); Table 4 note h p. 32 (after Gary et al. 2007: 6.9 kWh/bbl for the air blower and off-gas compressors; FCC usually generates excess steam of about 30 lb/bbl of feed); Table 5 p. 34 (FCC fuel gas 0.00 to 105 MJ/bbl, electricity 2.70 to 7.67 MJ/bbl, steam 4.70 to 17.3 MJ/bbl) | read (PDF, text extracted, 2026-12-03); open documentation, facts only | D-003, D-004, benchmarks |
| SRC-5 | IPCC (2006) Guidelines for National GHG Inventories, Vol. 2, ch. 1 Tables 1.1 and 1.2, ch. 2 Table 2.2 | catalyst coke counted with petroleum coke; net calorific values motor gasoline 44.3, LPG 47.3, refinery gas 49.5, gas/diesel oil 43.0, residual fuel oil 40.4 TJ/Gg; petroleum coke 3 kg CH4 and 0.6 kg N2O per TJ (energy industries) | as the Tier 1 entry and the library's refining entries cite them; not re-read in this work; facts only | D-010, D-011 |
| SRC-6 | US DOE (2007) Energy and Environmental Profile of the U.S. Petroleum Refining Industry (Energetics), Table 4-9 | FCC electricity 12.5 x 10^3 Btu/bbl | as benchmarks/refining.yaml records it (2026-11-05); not re-read | benchmarks (cross-check only) |
| SRC-7 | ChemE-as-Code core 1.13.0: `cheme process assay`, the `tech-refining-catalytic-cracking` skill | the assay refuses the 375-565 degC cut (normal boiling point 743.1 K outside 299.8 to 616.5 K, molar mass 468.9 outside 70 to 300); the skill: "the heat balance and catalyst circulation are not computed by core"; the skill's references (Parkash 2003, Speight 2011) not read | run 2026-12-03 | D-003, L-1, L-3 |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | normal boiling points, critical constants, ideal-gas heat capacities and formation enthalpies, vapour pressures, heats of vaporisation (Riedel and Watson where thermo has no correlation: the feed's sulfur lump), IAPWS-IF97 steam | open-source packages queried 2026-12-03; single values with their source (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/yields.py, scripts/balance.py |

## D-001 Route and boundary (2026-12-03)

Decided: the FCC unit of SRC-1 section 2.5 for vacuum distillate feed, in full combustion, as the
Tier 1 entry chose: charge pump and feed preheat against the main fractionator's pumparounds;
riser reactor with dispersion steam; disengager with cyclones and a steam stripper; single-stage
regenerator burning the coke completely to CO2, with the main air blower; the CO-free flue gas to
a waste heat boiler and economiser raising HP steam; main fractionator with a light cycle oil (LCO)
side draw, slurry bottoms and a slurry steam generator; overhead condenser and three-phase
receiver; wet gas compressor; gas plant (absorbers, stripper, debutaniser) making dry gas, the C3/C4
cut and stabilised gasoline. Boundary: from the vacuum gas oil at the feed drum to the products at
their rundown, the flue gas at the stack, the sour water to the stripper and the exported steam.

Rejected for this entry: partial combustion with a CO boiler (SRC-1: for feeds of 2 to 5 %
Conradson carbon; this feed has 0.5 %, SRC-2), residue catalytic cracking with catalyst coolers,
two-stage regeneration, propylene-maximising (ZSM-5, high severity) operation, and a feed
hydrotreater (a separate unit; this FCC takes the cut untreated, as the Tier 1 entry and the link
to refinery-distillation-1 assume). Outside the boundary: amine treating of the dry gas and LPG,
LPG and gasoline sweetening, a C3 splitter, the sour water stripper, flue gas cleaning beyond what
the BREF's emission factors include (D-009).

## D-002 Capacity and operating hours (2026-12-03)

250 t/h of fresh feed, 2.0 Mt/a in 8000 h, ASSUMED: between the BREF's two example units of 1314
and 2350 kt/yr (SRC-1 Table 3.35). The LCI is per kg of gasoline, so the capacity only sets the
absolute duties.

## D-003 Feed: Johan Sverdrup vacuum gas oil on five surrogate lumps (2026-12-03)

The feed is the vacuum distillate of the crude that refinery-distillation-1 refines (SRC-2): the
375-565 degC cut, 931 kg/m3, 1.00 wt% S, Conradson carbon 0.5 wt%, no nickel or vanadium, UOP K
11.8. (refinery-distillation-1 cuts its VGO at 360 to 560 degC; the assay's nearest cut is
used.) Core cannot characterise it (SRC-7: the whole cut lies above the
correlations' boiling range) and takes no pseudocomponents in a flowsheet anyway (L-1), so the feed
is five defined surrogates (process/materials.yaml): n-tetracosane (paraffins), perhydrophenanthrene
(naphthenes), n-octadecylbenzene (monoaromatics), 1-n-decylnaphthalene (diaromatics) and
benzo[b]naphtho[2,1-d]thiophene (the sulfur lump, 7.31 wt% for the assay's 1.00 wt% S).

The assay gives no hydrogen content. 12.5 wt% H is ASSUMED, PRELIM's figure for a hydrotreated FCC
feed (SRC-4 Table 8; an untreated cut has somewhat less, so this is an upper view; hydrocracking-1
assumes 12.7 wt% for the same linked cut). The hydrocarbon lumps are split paraffin = naphthene and
monoaromatics : diaromatics = 5 : 3 (ASSUMED) with the saturate share fitted to that hydrogen:
62.4 wt% saturates. scripts/yields.py derives the split. refinery-distillation-1 now carries the
vacuum gas oil on lumps of its own (its DESIGN.md D-003, #656); re-fitting the feed lumps to them is
an open input (the two entries link by mass, so the difference changes no link).

## D-004 Yields: one lumped cracking reaction (2026-12-03)

No open plant yield set for this feed was found. The product slate is the worked example of the
Gary et al. zeolite correlations in SRC-3 (slide 16), as in the Tier 1 entry, now taken from its
lb/day column so that the masses close exactly: per t of feed 49.27 kg dry gas, 145.86 kg C3/C4
(14.35 propane, 33.45 propylene, 34.79 isobutane, 12.68 n-butane, 50.60 butylenes), 471.51 kg
gasoline, 206.00 kg LCO, 78.41 kg HCO and slurry, 48.95 kg coke. The example is for a lighter,
more paraffinic feed (25 degAPI, K 12.0, 0.50 wt% S) than this one (20.5 degAPI, K 11.8, 1.00 wt%
S); a heavier, more aromatic feed gives less conversion and more coke and gas (SRC-4 section
4.2.5.1), so the yields are an optimistic view for this feed.

The riser R101 is one conversion step with one reaction, CRK (process/reactions.yaml): the five
feed lumps in their feed proportions to the product surrogates in the example's proportions,
element-balanced by construction (scripts/yields.py; C, H and S close to 1e-16). Its parts:

- sulfur: the feed's 10 kg S/t splits 45 % to H2S, 50 % to the liquid products and 5 % to the coke,
  the REF BREF's approximate ratio (SRC-1 p. 169). The liquid share is divided as the example's
  sulfur recovery (gasoline 5.3, LCO 17.7, HCO 13.4): 0.73, 2.43 and 1.84 kg S/t, carried by
  thiophene, benzothiophene and dibenzothiophene. Rejected: the example's own split (25.3 % to the
  coke), which for 1.00 wt% S gives about 5 kg SO2/t, 5.4 kg/m3, far above the BREF's 0.19 to
  1.50 kg/m3 (Table 3.34). The 5 % gives 1.02 wt% S in the coke, above the 0.11 to 0.3 % S that
  the BREF's Table 3.54 lists for FCC catalyst coke as a refinery fuel (sources not split by feed;
  at 0.3 % the SO2 would be about 0.3 kg/t); the ratio of p. 169 is kept because it is stated for
  the sulfur of the feed, which this one has at 1.00 wt%;
- dry gas: the example's light gases less its H2S (0.20 wt%), plus this feed's H2S (4.78 kg/t);
  the hydrocarbon part split H2 3, CH4 35, C2H4 30, C2H6 32 wt%, ASSUMED (no open composition
  found; a search on 2026-12-03 found licensor and paywalled figures only);
- LCO and HCO: two surrogates each besides the sulfur species (1-methylnaphthalene and
  n-decylbenzene; pyrene and n-eicosane), split to PRELIM's 9.8 and 8.0 wt% H (SRC-4 Table 8);
- coke: the pseudo-component C4H3 (5.9 wt% H, SRC-4) and its sulfur (SCK);
- gasoline: 1-hexene 30 % of the hydrocarbon gasoline (ASSUMED olefin share), the rest
  2,2,4-trimethylpentane and toluene, their split closing the hydrogen balance: 39.6 %
  iso-paraffin, 29.9 % olefin, 30.1 % aromatic, 0.4 % thiophene, 13.24 wt% H. PRELIM's 14.5 wt% H
  (SRC-4) would need a feed of about 13.1 wt% H, the Tier 1 entry's implied feed.

The conversion is 1.0 on the sulfur lump (the limiting coefficient after rounding; the other lumps
leave less than 1e-8 of their feed). Heat of reaction at 298.15 K on the ideal-gas basis: +368 MJ
per kmol of the paraffin lump, 339 kJ per kg of feed, endothermic. Rejected: a lumped kinetic
model (the 4- or 10-lump schemes): their constants are fitted to other feeds and catalysts, and
core has no FCC riser model (L-2).

## D-005 Coke, sulfur and the regenerator (2026-12-03)

X101 sends all the coke and its sulfur with the spent catalyst to the regenerator; stripping is
taken as complete (no hydrocarbon to the regenerator, ASSUMED). R201 burns the coke (BURN: C4H3 +
4.75 O2 -> 4 CO2 + 1.5 H2O) and its sulfur (SBURN) completely. The coke's formation enthalpy is set
from the BREF's calorific value of FCC coke, 38 to 40 MJ/kg, midpoint 39 MJ/kg read as net (SRC-1
Table 3.54): +55.0 kJ/mol for C4H3. The design specification `air` holds 2.5 mol-% O2 in the wet
flue gas (2.65 % dry), ASSUMED above the more than 2 % excess oxygen with which the BREF says
full-combustion units keep CO at 35 to 250 mg/Nm3 (SRC-1 p. 53): 713 kg air per t of feed.
Regenerator 715 degC and 330 kPa(a), inside the BREF's usual 700 to 750 degC and its 680 to 730
degC for the catalyst entering the riser (SRC-1 pp. 52, 54), and inside SRC-3's 1200 to 1500 degF.

Per t of feed the flue gas carries 167.0 kg CO2 (inside the BREF's 160 to 220 kg/t, Table 3.35,
near its low end) and 1.00 kg SO2, 0.93 kg per m3 of feed, inside Table 3.34's 0.19 to 1.50 kg/m3,
and 1829 mg/Nm3 dry at 3 % O2, inside its 320 to 2500 mg/Nm3. The coke yield, 4.90 wt%, sits just
below SRC-3's "normal 5 to 8 %" (slide 27); with it the flue gas is 546 Nm3/t dry at 3 % O2,
against about 670 to 750 Nm3/t for the BREF's two example units, which emit 207 and 212 kg CO2/t.
NOx, CO, CH4 and N2O are estimates per t of feed (D-011).

## D-006 Reactor-regenerator heat balance (2026-12-03)

The heat balance that core does not compute (L-3, core#419) is closed in scripts/balance.py:

- regenerator: coke and its sulfur at the riser outlet temperature (798 K) and air from the
  blower (468 K) burn to flue gas at 988 K; 1.5 % of the burn heat is lost through the walls
  (ASSUMED); the rest heats the circulating catalyst from 798 to 988 K: Q2 = 99.4 MW;
- riser: the feed (liquid at T3) and the dispersion steam (25 kg/t, 523 K) take Q2 and leave as
  vapour and coke at 525 degC (inside the BREF's 500 to 540 degC and SRC-3's 950 to 1000 degF),
  after the endothermic cracking; 0.5 % of the burn heat is lost (ASSUMED). This fixes the feed
  preheat: T3 = 495.4 K, 222 degC;
- catalyst circulation: Q2 / (1.10 kJ/(kg K) x 190 K) = 1710 t/h, catalyst-to-oil 6.9 (catalyst
  heat capacity ASSUMED). No open range was read for the ratio; core's catalytic cracking skill
  cites a worked case at about 5.4 (Parkash 2003, not read);
- stripper: adiabatic, its steam (20 kg/t) mixed into the vapours (S7, 794 K).

The coke burn releases 1894 MJ/t of feed (38.7 MJ/kg of coke with its sulfur). With the example's
coke yield the riser needs only 222 degC of preheat, 28 K below the BREF's 250 to 425 degC (SRC-1
p. 52), so no fired feed heater is needed and no fuel is burnt. In a real unit the coke make
follows the heat balance (a hotter preheat burns less coke at a lower catalyst-to-oil ratio);
here the coke yield is given by the source and the preheat is the free variable. A riser outlet of
530 degC and a regenerator of 730 degC (still inside the BREF's ranges) give 233 degC (a check, not
the design). Rejected: tuning the coke yield or the temperatures to reach 250 degC.

## D-007 Separations (2026-12-03)

Component splits (`recovery:`) in core: the fractionator C201 cuts sharply on the lumps (LCO lumps to
the side draw, HCO lumps and any unconverted feed to the bottoms, gases, gasoline and steam
overhead), because the source's yields are product cuts; the receiver V201 splits by an ideal
(Raoult) flash at 313 K and 200 kPa(a) printed by scripts/balance.py, rounded (C3 about 0.9, C4
0.7, C5+ surrogates 0.04 to 0.2 to the wet gas), the water all to the sour water; the gas plant
C301 cuts sharply (H2 to C2 and the H2S to dry gas, C3/C4 to LPG, C5+ to gasoline), its recovery
losses being inside the source's yields. The H2S stays in the dry gas to the refinery's amine unit
(outside), as in the Tier 1 entry. Conditions ASSUMED: fractionator top 403 K at 230 kPa(a) (the
overhead's hydrocarbon dew point is 363 K), LCO draw 513 K, bottoms 613 K; gas plant 1600 kPa(a).
Sour water: the 60 kg/t of steam, at the low bound of the BREF's 60 to 90 l/t (SRC-1 3.5.2.2).

## D-008 Energy balance (2026-12-03)

scripts/balance.py on the propagated streams. Enthalpies: ideal gas with formation enthalpies
(thermo 0.6.1); a liquid stream as the ideal gas less each component's heat of vaporisation at the
stream temperature; two-phase streams by the ideal flash; coke and its sulfur from their
materials.yaml data. A screening method for surrogates: concept-stage values. The process energy
balance closes to 0.1 kW.

- Machines (electric drives, ASSUMED, no flue gas expander): main air blower K-101 from 101 to 380
  kPa(a), 8.9 MW (35.8 kWh/t); wet gas compressor K-201, two stages 200 to 1600 kPa(a), 2.9 MW
  (11.5 kWh/t); charge pump 0.06 MW; fans 1 % of the air-cooled duties and 1.5 kWh/t for the
  other pumps (ASSUMED). 80 % isentropic, 70 % pump and 95 % motor efficiency, ASSUMED. Total
  51.0 kWh/t.
- Fractionator: the slurry and HCO pumparounds take the vapour's heat above the bottoms
  temperature (the vapours cooled to 613 K and the HCO condensed), 36.7 MW: 20.9 MW preheats the
  feed (Q1), 15.8 MW raises steam in the slurry steam generator (Q6). The LCO pumparound heats the
  gas plant's reboilers (Q7, 11.7 MW by a rule: two columns each boiling the C3/C4 up twice,
  reflux ratio 1, ASSUMED); the top pumparound and the rest, 20.3 MW, go to air coolers (Q13).
- Waste heat boiler and economiser: flue gas 988 to 473 K (200 degC, ASSUMED above the acid dew
  point), 30.9 MW (Q5).
- Exported steam: HP steam at 4200 kPa(a) and 400 degC from boiler feed water at 105 degC (ASSUMED
  level; 2768 kJ/kg, IAPWS-IF97): 187 kWh, 243 kg per t of feed (WHB 161, slurry 82 kg/t).
- Cooling water 107 kWh/t (5.4 m3/t at 17 K, inside the BREF's 5 to 20 m3/t); air cooling 198
  kWh/t; vessel losses 2 % of the burn heat.

## D-009 Flue gas train (2026-12-03)

Full combustion leaves the flue gas nearly CO-free, so it goes to a waste heat boiler (no CO
boiler, SRC-1 p. 53 and SRC-3 slide 25). A third-stage separator or ESP for the fines precedes it
in practice and is not modelled; the BREF's particulate and emission factors cover units with and
without abatement. No power recovery expander is assumed: it would lower the blower's electricity
(D-012) and the steam raised. Both are open inputs for basic engineering.

## D-010 Functional unit and multi-functionality (2026-12-03)

Functional unit: 1 kg of stabilised FCC gasoline (S24). The C3/C4 cut, the dry gas, the LCO and the
HCO are co-produced fuels and fuel blendstocks, and the steam exported from the waste heat boiler
and the slurry steam generator is an exported utility. An exported utility or fuel is a co-product,
allocated by energy or exergy and never credited in the cut-off build (docs/system-model.md
section 2; ADR 0042), so all six share the burdens by energy content (hierarchy step 2), as the
library's other refining entries and propylene-pdh-1's exported steam: IPCC net calorific values
(SRC-5) for the fuels, as in the Tier 1 entry (gasoline 44.3, LPG 47.3, refinery gas 49.5,
gas/diesel oil 43.0 for the LCO, residual fuel oil 40.4 MJ/kg for the HCO, the matches ASSUMED),
and the steam by the heat it carries (3600 kJ/kWh). The surrogates give 43.5, 45.6, 47.0 (with the
H2S), 41.0 and 39.5 MJ/kg (scripts/balance.py), a check. Shares: gasoline 48.7 %, LCO 20.6 %, LPG
16.1 %, HCO 7.4 %, dry gas 5.7 %, steam 1.6 %. Curated in lci/mappings.yaml `allocation: fcc-1`
(rule physical-energy), whose reason now names the steam.

Rejected: mass allocation (the co-products are fuels, and the steam is counted in kWh); crediting
the steam (substitution variant only); keeping the steam out of the inventory as in the Tier 1
entry (it would leave its burden on the fuels).

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet (lca/lca.yaml). Links in the Atlas LCI: the vacuum gas
oil to refinery-distillation-1 (its Tier 2 `lca/dataset.yaml`, `product:vacuum-gas-oil`, since the
batch 5 integration; the Tier 1 dataset on main before), the steam by mass to the
shared entry, electricity, cooling water and sour water by the shared mappings. Estimates per t of
feed added to the flue gas (`emission_estimates`): NOx 0.281 kg (the midpoint of Table 3.34's
0.107 to 0.416 kg/m3 over 931 kg/m3, about 510 mg/Nm3, inside the BREF's 300 to 700 mg/Nm3
achievable in full combustion), CO 0.255 kg (the midpoint of Table 3.36's two units, read as full
combustion, ASSUMED; about 470 mg/Nm3, inside 50 to 1200; its carbon also in the CO2, an overlap of
0.2 %), CH4 5.7 g and N2O 1.2 g (IPCC petroleum coke defaults over the coke's 1.909 GJ/t, SRC-5;
N2O may be higher with a platinum promoter). The catalyst make-up, 1.45 kg/t (Table 3.33 midpoint,
2900 t/a), is a consumable with its spent catalyst to disposal; both stay reported gaps (no shared
entry). Emission exclusions with their reasons: the fines (0.040 kg/t, Table 3.37 average, no
size split for a flow identity), trace regenerator emissions and metals, fugitives, sour water
contaminants, relief and flaring. The zero template components of the flue gas are listed as
elementary emissions (they would be emissions if not zero) and show as unlinked gaps at 0 kg in
the build; the coke and its sulfur are declared zeros in lci/mappings.yaml `pass_through`.

## D-012 What the energy balance leaves out, against the benchmarks (2026-12-03)

Against SRC-1 Table 3.33 (FCC column) and PRELIM (SRC-4); lca/lca.yaml records each gap that the
model does not count as a cut-off, not only this text:

| utility, per t of feed | model | SRC-1 Table 3.33 | note / cut-off |
|---|---|---|---|
| fuel | 0 MJ | 120 to 2000 MJ | below: the coke closes the heat balance at 222 degC preheat (D-006); cut-off fired-fuel (feed heater, start-up air heater, torch oil) |
| electricity | 51.0 kWh | 8 to 50 kWh | 2 % above: electric blower and wet gas compressor, no expander (D-008); PRELIM's 6.9 kWh/bbl for the two machines is about 46.6 kWh/t |
| steam consumed | 60 kg | 30 to 90 kg | the midpoint, chosen (D-006); cut-off other-steam (tracing, aeration, settler, sour water stripper) |
| steam produced | 243 kg | 40 to 60 kg | above: full heat recovery from 715 to 200 degC without an expander, and the slurry heat the low preheat leaves (D-006, D-008); PRELIM: an excess of about 30 lb/bbl, 92 kg/t, against the model's net 183 kg/t. The steam takes 1.6 % of the burdens (D-010) |
| cooling water | 5.4 m3 | 5 to 20 m3 | at the low end |
| catalyst | 1.45 kg | 0.4 to 2.5 kg | the midpoint, chosen |

Also not counted: amine and gas treating, flue gas cleaning (cut-offs amine-and-gas-treating,
flue-gas-cleaning).

## D-013 Tier 1 to Tier 2 (2026-12-03)

The Tier 1 dataset `fcc-vgo-full-combustion` is removed (the same product; its sources stay in the
source register: SRC-1 Tables 3.33 to 3.37 and 3.54, SRC-3 slides 15, 16 and 27, SRC-4 Table 8,
SRC-5). Per t of feed, Tier 1 to Tier 2: the yields stay the example's (LCO 207.0 and HCO 77.3 kg,
which closed the Tier 1 element balance, become the example's own 206.0 and 78.4 kg); CO2 168.5 to
167.0 kg (coke C4H3 in both; the coke's sulfur is now apart); SO2 0.93 kg/t (Table 3.34 midpoint per
m3) to 1.00 kg from the coke's sulfur; fuel 1060 MJ (the Table 3.33 midpoint) to 0 (heat balance);
electricity 29 to 51.0 kWh; steam 60 kg gross, unchanged, but the 243 kg raised is now an exported
co-product instead of a TODO exclusion; cooling water 12.5 to 5.4 m3; sour water 75 to 60 kg; the
feed's sulfur is balanced (it was not), the H2S still in the dry gas; the particulates move from an
unidentified emission to an emission exclusion with their amount; allocation energy as before,
with the steam as a sixth co-product.

## D-014 Consumers of the FCC products (2026-12-03)

`processes/*/lca/mappings.yaml` were searched for propylene, LPG, gasoline, the cycle oils, fuel gas,
butylenes and isobutane: the propylene consumers (acrylic-acid-1, acrylonitrile-1,
2-ethylhexanol-1, propylene-oxide-1, polypropylene-1) link propylene-pdh-1 at chemical or polymer
grade; cumene-1 leaves its chemical-grade propylene a gap; polyethylene-1 leaves 1-butene and
isobutane gaps. The FCC's C3/C4 cut (22.9 wt% propylene) is none of these grades: a C3 splitter or a
butylene and isobutane separation would have to come first, so nothing is relinked. No library
entry consumes gasoline, LCO, HCO or refinery fuel gas.

## D-015 Hazards and operability (2026-12-03)

For the HAZOP of the next stage, not a safety assessment:

- **Reverse flow between reactor and regenerator**: air into the hydrocarbon side or hydrocarbon
  into the regenerator through the catalyst lines; the slide valves and the reactor-regenerator
  differential pressure guard against it (core skill tech-refining-catalytic-cracking). A
  question for the designer, not certified here.
- **Regenerator temperature**: afterburn of CO in the dilute phase and cyclones overheats the
  internals; the metallurgical limit bounds the coke the unit can burn (SRC-3 slide 23). A feed
  heavier than this one raises the coke and the temperature.
- **Flammable and toxic gases**: the wet gas, dry gas and LPG are flammable at 0.2 to 1.6 MPa; the
  dry gas carries about 5.2 mol% H2S before amine treating and the wet gas 2.4 mol%, and the sour
  water releases H2S on flashing; acutely toxic at far lower concentrations, so these lines go to
  closed systems and relief to the flare, never to atmosphere.
- **Flue gas**: CO and SO2 in the flue gas, and SO3 near the economiser's cold end (corrosion);
  catalyst fines with nickel and vanadium (SRC-1).
- **Hot oil**: the slurry at 340 degC and the feed above its flash point; pumparound and seal
  failures.
- **Steam generators**: tube leaks of water into hot oil (slurry steam generator) and loss of
  boiler feed water to the waste heat boiler.
- **Start-up and loss of air**: loss of the main air blower stops the coke burn and the heat
  supply; the feed must be cut out and the catalyst kept fluidised.

## Method and dependency table

| value | from | depends on |
|---|---|---|
| the feed composition of S1 and the stoichiometry and heat of CRK | scripts/yields.py (printed, copied by hand) | the assay's sulfur, the feed hydrogen, the example's yields, the sulfur split, the surrogates |
| every flow and composition but the feeds' | `cheme process propagate --fill` (one spec, three conversion reactions, four component separators) | the stoichiometry, the splits, the air spec |
| the splits of V201 | rounded from scripts/balance.py's ideal flash check | the propagated inlet |
| S2, S3, S7, S10 temperatures; Q1 to Q13; P1 to P4 | scripts/balance.py | the propagated streams and the assumed temperatures and pressures (rerun the script, write its values; no flow depends on them) |
| the energy shares of lca/lca.yaml | IPCC NCVs, the steam's kWh | the product flows |

## Core features used (core 1.13.0)

A conversion step with one lumped, element-balanced reaction of 27 components, two conversion
reactions on the regenerator with a pseudo-component given by its ideal_gas data, a design
specification on a feed flow with a mole fraction as target (ADR 0070), component separators with
`recovery:` and several outlets, generated BFD and PFD, `emission_estimates` per t of a stream, a
catalyst consumable with its disposal, energy allocation over six co-products with one in kWh, the
assay characterisation (to find its limit).

## Core limits hit (each a candidate core issue)

- **L-1: no petroleum fraction in a flowsheet.** `cheme process assay` refuses the whole vacuum gas
  oil (SRC-7), and pseudocomponents are not accepted by the flowsheet; the feed and products are
  defined surrogates (D-003, D-004). Commented on core#44 with this case.
- **L-2: no FCC riser model.** The riser is one lumped yield reaction, not kinetics; catalyst-to-oil
  ratio, temperature and residence time do not move the yields. A workaround inside the entry, the
  concept-stage choice; no issue.
- **L-3: no reactor-regenerator heat balance.** The catalyst circulation is not a stream, and core
  does not relate the energy stream between the regenerator and the riser to a circulation rate,
  nor solve the coupled balance for the feed preheat (core's own skill says so). Done in
  scripts/balance.py (D-006). New core issue core#419.
- **L-4: no enthalpies for heavy liquids in core.** Core's conversion duty needs ideal-gas data and
  has no heat of vaporisation for a liquid feed; every duty, power and temperature comes from
  scripts/balance.py (the case of core#399; not commented again).
- **L-5: rounded mole fractions.** The propagated composition of S16 and S17 sums to 0.9999987 after
  rounding, so `cheme validate` warns three times on the generated BFD/PFD; commented on core#418.

## Open inputs

- An open FCC yield set for a feed like this one (K 11.8, 1 wt% S), or kinetics; the dry gas
  composition and the gasoline's olefin share.
- The vacuum gas oil's hydrogen content and type split from refinery-distillation-1's upgrade.
- Catalyst heat capacity and circulation data, heat losses, a flue gas expander and steam-driven
  blower case, the third-stage separator or ESP.
- Amine treating of dry gas and LPG and the link of its H2S to sulfur recovery through the cut-off
  `acid-gas-to-sulfur-recovery`, which process-library#630 brought to main while this change was
  made (an amine absorber in the gas plant would split the H2S off the dry gas).
- A C3 splitter for refinery- or chemical-grade propylene, which would let the propylene consumers
  choose this unit.
