# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Anhydrous fuel ethanol from sugarcane juice in an autonomous distillery, issue
ChemE-as-Code/process-library#1478, the library's entry for the variant `sugarcane` of the coverage
item `bioethanol` (rank 32; the variant `corn-dry-mill` is `bioethanol-1`). Concept stage: design
basis, balanced BFD/PFD with converged recycles, equipment list and a preliminary gate-to-gate LCI.
Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets, a process simulation.

Starting point (2026-12-24): library `main` at 45a0ffee with the core pin b20bbcc (cheme-as-code
1.17.0). Neighbours: `bioethanol-1` (corn dry grind, whose scrubber and molecular-sieve figures are
reused), `ethanol-1` (ethylene hydration), `bio-ethylene-1` (a consumer of bio-ethanol).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read in
this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Macrelli, S.; Mogensen, J.; Zacchi, G. (2012) Techno-economic evaluation of 2nd generation bioethanol production from sugar cane bagasse and leaves integrated with the sugar-based ethanol process. Biotechnology for Biofuels 5:22, https://doi.org/10.1186/1754-6834-5-22 | Process description, sections on the autonomous distillery (540 t/h of cane, data of the Centro de Tecnologia Canavieira) and the CHP plant: must concentrated to 19 wt%, two evaporators of 3500 m2 on 2.5 bar steam, fermentation cycle of 8.2 h, distillation to 92.8 wt%, 99.5 % ethanol recovery per column, strippers of 34 and rectifiers of 56 trays, boiler 65 bar and 500 C at 0.80 of the LHV, turbines at 0.80 isentropic, condenser at 0.11 bar | open access, CC BY 2.0; read | D-007, D-010, D-011 |
| SRC-2 | Marques, J. C.; Gasi, F.; Lourenço, S. R. (2024) Biofuel in the Automotive Sector: Viability of Sugarcane Ethanol. Sustainability 16:2674, https://doi.org/10.3390/su16072674 | sections 5.2 to 5.2.5, Tables 6 and 7: autonomous distillery of 500 t/h and 4000 h/a; filter cake 30 to 40 kg/t; must heated to 130 C and cooled to 32 C; hydrous ethanol 92.6 to 93.8 wt%; steam per user at 6 and 2.5 bar; 28 kWh/t of own power, 16 of them for preparation and extraction; steam losses 4 to 5 %; yields 80.4 L/t anhydrous and 85.47 L/t hydrous; surplus 57.9 kWh/t; losses of reducing sugars 15.56 % (anhydrous) | open access, CC BY 4.0; read | D-002, D-004, D-006, D-007, D-010, D-011, checks |
| SRC-3 | Guerra, J. P.; Cardoso, F. H.; Nogueira, A.; Kulay, L. (2018) Thermodynamic and Environmental Analysis of Scaling up Cogeneration Units Driven by Sugarcane Biomass to Enhance Power Exports. Energies 11:73, https://doi.org/10.3390/en11010073 | Table 1: bagasse 280 kg/t at 50 % moisture, LHV 7565 kJ/kg, anhydrous ethanol 65 kg/t, distillery 30 kWh/t and 400 kg of steam per t, generator 95 %, feed water 110 C; section 5.1: total power 144 kWh/t at 100 bar, exports of the 20 bar and the 100 bar scenario a factor 2.02 apart | open access, CC BY 4.0; read | D-011, checks, benchmark |
| SRC-4 | Basso, L. C.; Basso, T. O.; Rocha, S. N. (2011) Ethanol Production in Brazil: The Industrial Process and Its Impact on Yeast Fermentation. In: Biofuel Production - Recent Developments and Prospects, InTech, pp. 85-100, https://www.intechopen.com/books/biofuel-production-recent-developments-and-prospects | sections 3.1 to 3.3 and 4.1.1: cane with 12 to 17 % sugars (90 % sucrose) and 68 to 72 % moisture, extraction 95 to 97 %, must of 18 to 22 % sugars, 90 to 95 % of the yeast recycled, 10 to 14 % wet cells in the fermentor, growth 5 to 10 % a cycle, 32 to 35 C, 6 to 10 h, wine of 8 to 12 vol%, cream of 60 to 70 % wet cells diluted 1:1 and acidified, 5 to 8 % of the sugars to glycerol, vinasse 10 to 15 L per L of ethanol; most Brazilian mills ferment juice and molasses mixed, only a few plants make ethanol alone | open access; facts only; read | D-001, D-004, D-005, D-007, D-008, D-010 |
| SRC-5 | US EPA, AP-42 (fifth edition), Section 1.8 Bagasse Combustion in Sugar Mills, https://www.epa.gov/air-emissions-factors-and-quantification/ap-42-compilation-air-emissions-factors ; Appendix B.1 (particle sizes) | Table 1.8-1, per short ton of wet bagasse: filterable PM after a wet scrubber 1.4 lb (rating A), NOx 1.2 lb uncontrolled (rating C), CO2 1560 lb; Appendix B.1 p. B.1-7: 46.3 % of the dust after a wet scrubber below 2.5 um (rating D) | US government; read | D-011 |
| SRC-6 | Lopes, M. L. et al. (2016) Ethanol production in Brazil: a bridge between science and industry. Brazilian Journal of Microbiology 47(S1):64-76, https://doi.org/10.1016/j.bjm.2016.10.003 | Table 1: fermentation yield 90 to 92 %, 200 to 240 days of operation; Table 2: fed-batch 88.9 to 90.5 %, continuous 87.0 to 89.5 % of the theoretical yield, sulfuric acid 6 to 7 g (fed-batch) and 8 to 14 g (continuous) per L of ethanol, antibiotics and antifoam in mg per L; fed-batch in about 83 % of the distilleries; acid treatment at pH 2.0 to 2.5 for 1 to 2 h | open access, CC BY-NC-ND 4.0: single facts only, nothing adapted; read | D-001, D-008, D-013 |
| SRC-7 | Furlan, F. F. et al. (2013) Bioelectricity versus bioethanol from sugarcane bagasse: is it worth being flexible? Biotechnology for Biofuels 6:142, https://doi.org/10.1186/1754-6834-6-142 | Table 9 (500 t/h of cane with 15.86 % total reducing sugars): 96 % sugar recovery, bagasse at 50 % moisture, water 30 % on cane, 2 kg of CaO per t of juice, juice heated to 105 C, filter cake at 70 % moisture, 8000 m2 of evaporators, 91.6 L/t, vinasse and phlegmasse 10.1 kg per L | open access, CC BY 2.0; read | D-005, D-006, checks |
| SRC-8 | The `chemicals` 1.5.2, `thermo` and `CoolProp` packages (core's environment) | formation enthalpies at 298.15 K by each package default (process/reactions.yaml lists them); ethanol-water activity coefficients by thermo's packaged ChemSep NRTL parameters; water by IAPWS-95 and ethanol by the reference equation of state in CoolProp | open-source packages, queried 2026-12-24; single values with their method, the underlying works not read here (library ADR 0037) | D-008, D-009, D-010, D-011 |
| SRC-9 | US Code of Federal Regulations, 40 CFR Part 98, Subpart C, Table C-2, version of 2024-01-01, https://www.ecfr.gov/on/2024-01-01/title-40/part-98/appendix-Table%20C-2%20to%20Subpart%20C%20of%20Part%2098 | solid biomass fuels except wood: 3.2e-2 kg CH4 and 4.2e-3 kg N2O per million Btu (HHV) | US government; read | D-011 |
| SRC-10 | Liu, X.; Kwon, H.; Wang, M.; O'Connor, D. (2023) Life Cycle Greenhouse Gas Emissions of Brazilian Sugar Cane Ethanol Evaluated with the GREET Model Using Data Submitted to RenovaBio. Environmental Science & Technology 57(32):11814-11822, https://doi.org/10.1021/acs.est.2c08488 | Table 2, distributions over the mills that report to RenovaBio, 10th to 90th percentile: 18.110 to 23.520 US gal of anhydrous-equivalent ethanol per t of cane (production-weighted average 20.847), surplus electricity about 0 to 46.0 kWh/t (average 29.3) | open access, CC BY 4.0; read | checks, benchmark |
| SRC-11 | processes/bioethanol-1 (this library), its SRC-2 (NREL/TP-5100-47764) | scrubber recovering 99 % of the vented ethanol; molecular sieve adsorbing 95 % of the water, regenerate of about 72 wt% ethanol | library, internal | D-009, D-010 |

The issue points to the article Ethanol of Ullmann's Encyclopedia. It was not opened in this work and
nothing here comes from it.

## D-001 Route (2026-12-24)

Decision: an **autonomous distillery** that ferments **cane juice only**, of the Brazilian type:
shredding and milling with imbibition, liming and clarification, evaporation, sterilisation,
**fed-batch fermentation with yeast recycle** (Melle-Boinot), beer column and rectifier,
**dehydration on molecular sieves**, and a boiler that burns all the bagasse for steam and power.

Reason: this is the issue's agreed scope. SRC-1, SRC-2 and SRC-7 describe the whole plant, so a
balance can rest on open numbers. Fed-batch is the usual and better-yielding mode (SRC-6).

Rejected:
- **Molasses, and a distillery annexed to a sugar mill**: out of scope. This matters for the use of
  the entry: SRC-4 says most Brazilian mills ferment juice and molasses mixed and only a few make
  ethanol alone. The market entry states this limit (D-013).
- **Hydrous ethanol as the product**: it leaves C-402 at 93 wt% (S29) and needs no sieve; the
  anhydrous grade is what the library's other ethanol entries supply (D-003).
- **Continuous fermentation**: lower yield and more acid in SRC-6's survey.
- **Extractive distillation with ethylene glycol**, which SRC-2 describes, or azeotropic distillation
  with cyclohexane: an entrainer to buy and to lose; the sieve needs none.
- **Second-generation ethanol** and **cane straw as fuel**: out of scope.
- **Back-pressure turbine** with bagasse left over: D-011.

## D-002 Capacity and operating time (2026-12-24)

Decision: 500 t/h of clean cane (S1, given) for 4000 h/a, 2 million t of cane a year (SRC-2). The
product follows: 33.10 t/h, 132 400 t/a of anhydrous ethanol. All flows are averages over the
harvest. SRC-7 has the same rate; SRC-6's 200 to 240 days of operation bracket longer seasons.
Storage of juice or syrup for the time between harvests is not considered.

## D-003 Product and boundary (2026-12-24)

Decision: the product is **anhydrous ethanol**, 99.56 wt% with water as the rest, undenatured, at
the plant gate to storage (S33), registry slug `ethanol`. SRC-2's anhydrous ethanol is 99.4 %. No
fuel-ethanol standard was read; denaturing and blending are outside.

The gate starts at the cleaned cane at the mill and ends at the ethanol storage, the grid connection,
the stack and the load-out of vinasse, filter cake and ash. **Outside the gate: cane farming, harvest
and transport, field emissions (N2O of fertiliser, vinasse and filter cake included), land-use change,
cane cleaning, the spreading of the residues.** They are not in any number of this entry.

## D-004 Cane composition and components (2026-12-24)

Decision, wt% of the cane, ASSUMED inside sourced ranges: water 70 (SRC-4: 68 to 72), sugars 14.5
(SRC-4: 12 to 17), 90 % of them sucrose (SRC-4), fibre 13.5 with 4 % of it minerals (SRC-2: 135 kg/t;
the mineral share ASSUMED), soluble non-sugars 2.0 by difference, a quarter of them salts (ASSUMED).
As total reducing sugars this is 151.9 kg/t (SRC-7: 158.6).

Real substances are water, sucrose, ethanol, glycerol, acetic acid, lime, sulfuric acid and the
gases. HEX (glucose and fructose), FIB, NSO, SALT, ASH and YST are **lumps with a nominal formula**,
so that the elements balance (`process/materials.yaml`). The formula of FIB and NSO, C6H10O5, holds
44.4 % carbon, a few per cent less than real fibre with its lignin (L-2).

## D-005 Cane preparation and milling (2026-12-24)

Decision: 96 % of the sugars go to the juice (SRC-4: 95 to 97 %; SRC-7: 96 %) with 30 % imbibition
water on cane (SRC-7), the other solutes alike and 2 % of the fibre as fines (ASSUMED). The water
split gives bagasse of 50 wt% moisture (SRC-3, SRC-7): 277.8 kg/t, against SRC-3's 280.

The evaporator's condensate is the first imbibition water (135.0 of 150.0 t/h, S2). A design
specification solves the make-up, 15.0 t/h (S3).

The condensate returns hot. It leaves the evaporator at 105 C (D-007) and carries 10.4 MW above the
cane's 30 C into the mill; with the make-up water at 25 C the imbibition water has 97 C (S4). Cane and
water mixed without loss, at one heat capacity of 3.7 kJ/(kg K) (ASSUMED, as in D-007), give **45.5 C
for the mixed juice (S6) and the bagasse (S5)**. The juice keeps 8.1 MW of it, which the juice heaters
save; the bagasse takes 2.2 MW, which are not credited to the boiler (0.8 % of its fuel).

The mills' drives (8.0 MW, D-011) also end as heat. They are taken as lost to the surroundings from the
open mills and gears (ASSUMED). At most, all of it in the cane, juice and bagasse would leave 12 K
warmer, the juice would need 6.3 MW less heating and the cooling water would take 6.3 MW more.

## D-006 Juice treatment (2026-12-24)

Decision: 2 kg of CaO per t of juice (SRC-7), heating to 105 C, clarifier and mud filter. All
insolubles, the lime, a fifth of the organic non-sugars, 5 % of the salts and 1 % of the sugars leave
with the cake (ASSUMED), at 75 wt% moisture (SRC-7: 70 %). The cake is 37.0 kg per t of cane, inside
SRC-2's 30 to 40. The lime is counted as CaO in the cake; its reaction to phosphate and other
precipitates, the flocculant and the slaking water are not modelled (L-4). Sulfitation belongs to
sugar making and is left out.

## D-007 Evaporation and sterilisation (2026-12-24)

Decision: the evaporator takes 32.4 % of the juice's water, for a must of 19.2 wt% sugars (SRC-1: 19;
SRC-4: 18 to 22). The must is sterilised at 130 C and cooled to 32 C (SRC-2).

Check (`scripts/balance.py`): 270 kg of water per t of cane is evaporated by SRC-2's 164.2 kg/t of
steam, 1.66 effects, which two effects can give. SRC-2 does not state its evaporation rate, so the
pairing is ours.

Heat balance of the evaporator's vapour, in MW:

| heat | in | out |
|---|---|---|
| steam to the first effect (Q2), which leaves it as first-effect vapour | 49.7 | |
| flash vapour of the must, which cools from 105 to 90 C | 5.6 | |
| juice heating from 45.5 C (D-005) to 105 C | | 31.3 |
| vapour condenser, to cooling water (Q19) | | 24.1 |

The second effect makes 32.8 MW of vapour, 5.6 of it by the flash, so it condenses only 27.1 of the
first effect's 49.7 MW. The other 22.6 MW (16.9 without the flash) are free, and with the last
effect's vapour they are the 55.4 MW above. The juice takes 31.3; nothing else in this design uses the
rest, so it is condensed. The 90 C follow from the steriliser: its steam (Q3, 14.9 MW) heats the must
from there to 130 C. The must cooler then removes all of 130 to 32 C, 36.1 MW (Q13).

The condensate leaves at the clarified juice's 105 C, the level at which this latent balance is drawn,
and goes hot to the mill, where its heat comes back with the juice (D-005). Over mill and juice section
together, with the condensate inside the boundary, the 64.6 MW of steam (Q2, Q3) leave as 60.2 MW to
cooling water (Q13, Q19) and 4.4 MW of sensible heat: 0.7 in the must, 1.3 in the filter cake, 2.2 in
the bagasse and 0.1 to warm the make-up water. One heat capacity of 3.7 kJ/(kg K) and one latent heat
of 2200 kJ/kg are used throughout (ASSUMED). The effects' pressures, and which vapour heats which part of the juice, are not designed;
the total to cooling water does not depend on them. The 24.1 MW are heat that a better integrated plant
would use, for example by a third effect or in the distillation (I-1).

## D-008 Fermentation with yeast recycle (2026-12-24)

Decision: two conversion steps for the one fermentor bank R-301, since a conversion is a fraction of
the key component at the inlet.
- **Inversion** SUC + H2O -> 2 HEX, complete (ASSUMED). The water it takes, 3.26 t/h, is in the
  balance.
- **Fermentation**: 88 % of the hexoses to ethanol and CO2, 8 % to glycerol, acetate, ethanol and CO2
  by a redox-balanced net reaction (SRC-4: 5 to 8 % of the sugars to glycerol), 1.5 % to yeast, 2.5 %
  unfermented (ASSUMED).

The ethanol made is 0.90 of the theoretical 0.511 g per g of hexose, 0.460 g/g: inside SRC-6's 88.9
to 90.5 % for fed-batch plants.

Yeast: the centrifuges return 92.5 % (SRC-4: 90 to 95 %) in a cream of 16.1 wt% dry matter, 64 % as
wet cells of 25 wt% dry matter (that figure ASSUMED; SRC-4: 60 to 70 %). The cream is diluted 1:1 with
water (by mass, ASSUMED) and acidified with 6.5 g of H2SO4 per L of ethanol (SRC-6: 6 to 7),
271.3 kg/h. The converged wine holds 7.94 wt% ethanol (SRC-2: 7 to 10) and 11.0 % wet cells (SRC-4:
10 to 14); the growth of 1.5 % of the hexoses replaces the 7.5 % of the yeast lost, a growth of 8 % a
cycle (SRC-4: 5 to 10).

Heat: 7.7 MW of fermentation (Q14) and 1.0 MW of inversion (Q18) as averages, from formation
enthalpies of the crystalline sugars, fructose standing for all hexoses (SRC-8); heats of solution
and of growth are left out. A batch's peak is higher (I-3).

Rejected: a batch recipe (`process/recipe.yaml`): the staggered tanks give a steady wine through a
buffer tank, and SRC-1's cycle time only sizes the tanks. Kinetics: no open rate law for this yeast
at these conditions was read.

## D-009 Off-gas and CO2 scrubber (2026-12-24)

Decision: all the CO2 leaves the wine, saturated with ethanol and water at 306 K: 2.05 % of the
ethanol and 0.185 % of the water. The equilibrium in `scripts/balance.py` (NRTL, SRC-8) gives 2.18 %
and 0.17 %. The scrubber takes 20 t/h of water (ASSUMED) and recovers 99 % of that ethanol (SRC-11);
its liquor goes to the beer column. The vent is 32.5 t/h of biogenic CO2 with 7.9 kg/h of ethanol. The
CO2 is not sold. Acetaldehyde and other traces are not estimated.

## D-010 Distillation and dehydration (2026-12-24)

Decision, as specified recoveries (no rigorous column; L-1):
- **C-401 beer column**: 99.5 % of the ethanol (SRC-1) to a phlegm vapour of 40.6 wt%.
- **C-402 rectifier**: 99.5 % (SRC-1) to hydrous ethanol of 93.2 wt% (SRC-2: 92.6 to 93.8); the
  phlegmasse joins the vinasse.
- **D-401 molecular sieves**: 95 % of the water adsorbed, 18.4 % of the ethanol to a regenerate of
  73 wt% that returns to C-402 (SRC-11: 95 %, about 72 wt%).

Vinasse with the phlegmasse: 387 t/h, 9.3 kg per L of ethanol. SRC-7 has 10.1 kg/L; SRC-4's 10 to 15
L/L is above it, since cleaning water, condensates and direct steam are not in this vinasse.

Steam: SRC-2's consumptions, 147.0 and 71.9 kg/t for the two columns. Check by the ethanol-water
equilibrium at constant molar overflow (`scripts/balance.py`):

| column | least heat, kW | heat supplied, kW |
|---|---|---|
| C-401 | 32 600 (vapour in equilibrium with the feed), 38 600 (the design's vapour) | 44 500 |
| C-402 | 12 300 (least reflux 3.34) | 21 800 (reflux 4.1, 1.24 times the least) |

Both margins are positive, so the sourced steam is feasible for these splits. This is a bound, not a
column design: stages, pressures and the heat integration of the columns are open (I-1).

The sieve's 33.4 kg/t of 6 bar steam is the consumption of SRC-2's glycol dehydration, taken over for
superheating and regeneration (ASSUMED); a sieve usually needs less, so it is on the safe side for
steam.

## D-011 Bagasse boiler, steam and power (2026-12-24)

Decision: **all bagasse is burnt**, 138.9 t/h at 7565 kJ/kg LHV (SRC-3), 291.9 MW. The boiler (65 bar,
500 C, 80 % of the LHV, SRC-1) raises 285 t/h. An extraction-condensing turbine (80 % isentropic,
SRC-1; generator 95 %, SRC-3) gives the process its steam at 6 and 2.5 bar and condenses the rest at
0.11 bar. Water and steam by IAPWS-95.

| per t of cane | value |
|---|---|
| live steam | 570 kg |
| extracted at 6 bar and at 2.5 bar | 79 kg and 371 kg |
| steam lost (5 % of the process steam, SRC-2), made up as water | 22.5 kg |
| to the condenser | 98 kg |
| power generated | 97.5 kWh |
| own use (SRC-2: 16 for the mills, 12 for the rest) | 28.0 kWh |
| **surplus to the grid** | **69.5 kWh** (34.7 MW) |

The bagasse covers the plant's steam demand (82.8 % of the
live steam goes to the users or is lost, 235.9 of 284.8 t/h; the other 17.2 % goes to the condenser)
and its power demand 3.5 times over: no steam, fuel or power is bought during the harvest. Start-up
fuel is not counted.

The surplus against open values: SRC-2 has 57.9 kWh/t with a back-pressure turbine and bagasse left
over; SRC-3's bagasse-only scenarios export about 56 to 114 kWh/t from 20 to 100 bar. The mills of
SRC-10 export 29.3 kWh/t on average, 0 to 46 between the 10th and 90th percentile: many have older
boilers, and some sell bagasse instead. **This entry is a modern plant, not the average mill.**

Emissions: dust 0.7 and NOx 0.6 kg per t of wet bagasse (SRC-5, converted from lb per short ton),
97.2 and 83.3 kg/h, after a wet scrubber. The NOx is written as NO2 from the air's nitrogen, since
the fuel's nitrogen is not represented. CH4 and N2O by SRC-9's defaults for solid biomass, 39.8 and
5.2 kg/h, on the higher heating value of 9.44 MJ/kg. CO, SO2 and VOC are not estimated: SRC-5 gives
no CO factor. The boiler ash, 2.65 t/h dry, goes to the fields (ASSUMED).

The fibre's heat of combustion is set so that the wet bagasse has SRC-3's LHV. Air: 30 % excess
oxygen (ASSUMED). Cooling water: 175.1 MW in all (Q13 to Q19).

## D-012 How the balance is made and checked (2026-12-24)

Core propagates every material stream from the cane, three recycles converged at tears (evaporator
condensate, yeast cream, sieve regenerate) and two design specifications (imbibition, dilution water).
`scripts/balance.py` supplies the duties, the lime, the acid, the air and the boiler make-up
(balance-output contract, library ADR 0027). It also solves the whole material balance a second time
by itself; the two agree within 3e-6 of each stream's flow (tests/test_bioethanol_sugarcane_1.py).
That checks the arithmetic, not the assumptions, which the two share.

**No process simulation was made.** DWSIM is not installed in the environment of this run, so there is
no `process/simulation.yaml` and no run record, and nothing here is claimed as simulated.

Results against values not used as inputs:

| quantity | this design | open value |
|---|---|---|
| ethanol, L (100 %, 20 C) per t of cane | 83.5 | 80.4 (SRC-2), 82 (SRC-3's 65 kg/t), 91.6 (SRC-7, richer cane); 68.6 to 89.0 over the mills of SRC-10 |
| ethanol, share of the theoretical yield of the cane's sugars | 84.9 % | 84.4 % (SRC-2: 15.56 % lost) |
| bagasse at 50 % moisture, kg/t | 277.8 | 280 (SRC-3) |
| biogenic CO2 of the boiler, kg per t of bagasse | 780 to 800 | 780 (SRC-5) |

## D-013 LCI, allocation, biogenic carbon (2026-12-24)

Decision: a preliminary gate-to-gate dataset per kg of anhydrous ethanol (`lca/lca.yaml`).
- **Allocation by energy**: ethanol 87.6 %, surplus electricity 12.4 % (26.69 MJ/kg against 3.6
  MJ/kWh). The ethanol is a fuel and exported electricity is a co-product that the cut-off model
  allocates by energy or exergy and never credits (docs/system-model.md section 2). The shared
  `lci/mappings.yaml` holds the rule. No avoided grid electricity is counted.
- **The cane is a recorded gap**: no library entry makes sugarcane. The shared `sucrose` entry is cane
  sugar at retail and must not stand in for cane.
- Lime and sulfuric acid link to `lime-1` and `sulfuric-acid-1` at their contents, the water to the
  shared deionised water (conservative for process water), the cooling to the cooling tower.
- **All carbon is biogenic**, since the cane is the only carbon source: the component CO2B carries
  the fermentation's and the bagasse's CO2. CH4 and N2O of the boiler count.
- Vinasse, filter cake and ash leave burden-free at the point of recovery, without a fertiliser
  credit; their field emissions belong to the farming that uses them.
- Flocculant, antibiotics, antifoam, nutrients and cleaning caustic are cut off: the amounts SRC-6 and
  SRC-7 give come to about 2 kg/h.

Because the cane is missing, a total of this dataset is **not a carbon footprint of sugarcane
ethanol**.

Markets: the process supplies the sugarcane route of `markets/ethanol.yaml` where the route fits.
Thailand's cane-juice route is linked to it directly. Two shares count more than juice, so there the
process is a marked stand-in (`proxy:`) with the reason: Brazil's counts juice and molasses, hydrous
and anhydrous ethanol together, India's juice, sugar and syrup. Argentina's share does not divide juice from molasses either and nothing read says
which prevails, so it stays a gap.

## D-014 Hazards (2026-12-24)

Reasoned at concept level, no HAZOP: ethanol liquid and vapour (flammable) in fermentation,
distillation, sieves and storage; CO2 in and around the fermentors (asphyxiation, no smell); bagasse
dust and stored bagasse (fire, dust explosion); the 65 bar boiler and its steam mains; sulfuric acid
handling; hot vinasse. The fermentation is not a runaway hazard: its adiabatic potential is small in
80 % water and the yeast stops when it warms.

## Limits

- **L-1** No property method covers juice, wine or ethanol-water in this flowsheet: the separations are
  specified recoveries, and the 99.56 wt% product is a specified split.
- **L-2** Fibre, non-sugars, salts and minerals are lumps; the composition of vinasse and ash is only
  as good as D-004's assumptions.
- **L-3** Yeast is C6H10O5 without its nitrogen; nutrients are not counted.
- **L-4** Not modelled: flocculant, antibiotics, antifoam, cleaning, fusel oil draw, scrubber water
  circuit, boiler blowdown, cane washing.

## Open items

- **I-1** Simulate the columns with a checked ethanol-water package and decide their pressures and
  heat integration, with the evaporator's 24.1 MW of surplus vapour (D-007); replace SRC-2's steam
  by the result.
- **I-2** A sugarcane farming inventory with field emissions and land use; without it the LCI has no
  footprint.
- **I-3** Peak fermentation heat of the staggered tanks, for the coolers.
- **I-4** Vinasse: concentration or biogas instead of spreading it as it is (`biogas-1`).
- **I-5** A nitrogen and potassium balance over the fields and the distillery.
