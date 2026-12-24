# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Grey Portland cement clinker, issue ChemE-as-Code/process-library#626. The folder held a Tier 1
manifest-only entry (README, process.yaml, a hand-written LCI dataset
`cement-clinker-dry-kiln-precalciner` from CLM BREF ranges and BAT-AELs, IPCC default clinker
chemistry and 100 % petroleum coke). This change upgrades it in place to a concept-stage Tier 2
entry: design basis, balanced BFD/PFD solved by core, the kiln system's energy balance, hazards and
a preliminary gate-to-gate LCI written from the flowsheet. The folder id and the coverage rank (10)
are kept. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0. Templates:
`vcm-1` (an in-place upgrade with a balance script iterated against propagate), `alumina-1` and
`soda-ash-1` (solids as `phase: solid` components, a calciner and a lime kiln). Requires
cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Schorcht, F. et al. (2013) Best Available Techniques Reference Document for the Production of Cement, Lime and Magnesium Oxide, JRC EUR 26129 EN, doi:10.2788/12850 | 1.2.1, Table 1.8 (ranges of the chemical analyses of limestone, clay, sand, Fe sources and raw meal); Table 1.5 (typical phases of grey cement); 1.2.5.3.4 (four-stage exhaust gas 300-400 C); 1.2.5.4 (up to 65 % of the fuel in the calciner, calcination well above 90 %, meal leaves the calciner at about 870 C, enters the kiln 75 to 95 % calcined; five stages and a calciner standard for new plants; 3000-5000 t/d typical new units); 1.2.5.6.1 (CO trips of ESPs); 1.2.5.7 (hot clinker at 1 450 C; grate coolers, secondary and tertiary air); 1.3.3.1 (theoretical heat 1 700 to 1 800 MJ/t; Table 1.18, 3 000 to <4 000 MJ/t for multistage preheater and precalciner kilns; practice about 3 000 to more than 3 800 MJ/t as annual averages, spread from shutdowns, start-ups and raw materials); 1.3.4.1.2 (dust size split behind ESPs); Table 1.23 (mercury, CO); 1.4.5.1.7 (SNCR: ammonia water up to 25 % NH3, window 830-1 050 C, 30 to more than 50 % reduction at NH3:NO2 0.5-0.9, slip from about 1.0-1.2); BAT 17 (dust), Tables 4.2 and 4.3 (NOx and NH3 BAT-AELs) | read (PDF from the JRC site, 2026-12-03; section 1.3.4 and the BAT conclusions read for the Tier 1 entry 2026-11-05); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-010 |
| SRC-2 | Anantharaman, R. et al. (2018) CEMCAP framework for comparative techno-economic analysis of CO2 capture from cement plants, D3.2, revision 2, SINTEF Energy Research, doi:10.5281/zenodo.1257112 | chapter 3, the BAT reference kiln: five-stage preheater, in-line calciner with tertiary duct, rotary kiln, grate cooler, 3000 t/d, raw meal/clinker 1.6, 850 kg CO2/t, 97 kWh/t cement (Table 3.1); raw material moisture 6 wt%; raw meal at the preheater inlet SiO2 13.80, Al2O3 3.25, Fe2O3 1.96, CaO 43.22, MgO 0.71, CO2 34.74, H2O 1.00, TOC 0.10 wt% and minor oxides, clinker C3S 64.3, C2S 14.0, C3A 10.0, C4AF 8.6, free CaO 0.7 wt%, LSF 95, alumina ratio 1.8, silica ratio 2.5 (Table 3.2); coal LHV 27,150 kJ/kg, C 69.00, H 4.00, O 9.00, N 0.48, S 0.50, moisture 0.50, ash 16.50 wt% and its ash analysis (Table 3.3); raw gas 314 C and 61 g/Nm3 after the preheater, 18 % calcined into the calciner (Table 3.4); 95 % calcined into the kiln, calciner coal 8,700 kg/h and 65,160 kJ/s (Table 3.5); primary air 8 % of the combustion air (typical), kiln coal 5,290 kg/h and 39,895 kJ/s (Table 3.7); cooling air 1.84, exhaust 1.03, secondary 0.23, tertiary 0.58 Nm3/kg, exhaust 285 C, secondary 1,137 C, tertiary 1,086 C, 125,000 kg/h clinker at 115 C (Table 3.8); kiln, calciner and preheater gases (Table 3.9); ambient 15 C and air composition (2.3, Table 2.1); raw mill drying 6 to 1 wt%, false air 69,903 kg/h in the low-leak case, stack at 130 C (3.8.3, Table 3.11); NOx limited to 0.5 g/Nm3 by SNCR, stack impurities at 10 % O2 (Table 3.12) | read (Zenodo PDF, 2026-12-03); CC BY-SA 4.0; facts only, no table copied | D-001 to D-010 |
| SRC-3 | Kolip, A. (2019) Mathematical modelling of clinker production with serial flow preheater cyclones and precalciner, The Civil Engineering Journal 3-2019, article 29, doi:10.14311/CEJ.2019.03.0029 | eq. 30, the zur Strassen equation for the theoretical reaction enthalpy (3200 CaO + 2715 MgO + 1721 Al2O3 - 247 Fe2O3 - 2142 SiO2, kJ per kg of the oxides, CaO and MgO from their carbonates); Table 4, wall heat losses for five stages (cyclones 140, calciner 50, kiln 200, cooler 30 kJ/kg clinker); Table 7 (meal leaving the fourth of five cyclones at 745.7 to 798.5 C for its three fuels) | read (journal PDF, 2026-12-03); open access; facts only | D-005, D-008 |
| SRC-4 | CSI and ECRA (2017) Development of State of the Art Techniques in Cement Manufacturing: Trying to Look Ahead, WBCSD Cement Sustainability Initiative and European Cement Research Academy | p. 10 (state-of-the-art yearly fuel energy: 3,100 to 3,500 MJ/t for five stages); Paper No. 4, p. 39 (raw gas about 310 C after a five-stage preheater); p. 11 (the plant's electricity: 25 % raw material preparation, 3 % fuel grinding, 25 % clinker production); Annex II, p. 168 (reference plant: 70 kWh/t clinker, 536 kg/t process CO2, 842 kg/t gross CO2, raw meal/clinker 1.55) | read (2026-12-03) | D-008, D-009, D-011 |
| SRC-5 | McBride, B. J., Gordon, S., Reno, M. A. (1993) NASA TM-4513, the NASA Glenn polynomials as Cantera 3.2.0 ships them (nasa_condensed.yaml, nasa_gas.yaml; gri30.yaml for the gases, the same fits) | formation enthalpies and enthalpies of calcite, MgCO3, quartz, corundum, hematite, rutile, lime, periclase, CaSO4, graphite, sulfur, liquid water and the gases | queried; single facts (library ADR 0037) | scripts/balance.py, D-008 |
| SRC-6 | IPCC (2006) Guidelines for National GHG Inventories, Vol. 3, ch. 2, section 2.2 | CaO of clinker generally 60-67 %; default 65 % and CKD factor 1.02 | read for the Tier 1 entry (2026-11-05), not re-read | D-004, D-011 |
| SRC-7 | processes/ammonium-hydroxide-1 (this library) | product AQ, 25.0 wt% NH3 | library | D-007, D-010 |
| SRC-8 | processes/cement-clinker-1 at 265a0d4a (the Tier 1 entry) | its dataset `cement-clinker-dry-kiln-precalciner`: BREF and IPCC parameters, petroleum coke, BAT-AEL emissions | library | D-011 |

## D-001 Route and boundary (2026-12-03)

**Decided.** Keep the Tier 1 entry's route, the dry process with a cyclone preheater, a
precalciner and a grate cooler, the standard for new EU plants (SRC-1 1.2.5.4). Its design is the
open CEMCAP reference kiln (SRC-2 chapter 3): five cyclone stages, an in-line calciner with a
tertiary air duct, a rotary kiln, a grate cooler, coal as the only fuel, SNCR with ammonia water, the
raw mill dried by the preheater gas ("interconnected" operation) and a bag filter that collects the
raw meal with the kiln dust.

Boundary: raw materials (crushed, as quarried) at the raw mill to clinker at the cooler outlet;
the kiln stack and the cooler exhaust are the emission points. Inside: raw mill and bag filter,
preheater, calciner, SNCR, rotary kiln, grate cooler, coal mill. Outside: quarrying and crushing
(in the raw materials' backgrounds), cement grinding, gypsum and mineral additions, the clinker
store, a bypass, waste heat recovery.

**Rejected.** A four-stage preheater (CSI/ECRA: about 350 C raw gas and 3,200-3,600 MJ/t; SRC-4),
a six-stage one (for dry raw materials only; the raw material moisture of 6 wt% needs the gas heat
in the raw mill, SRC-4 Paper No. 4); a long dry or wet kiln, a Lepol kiln (more fuel, SRC-1 Table
1.18); a fuel mix with waste fuels (the reference kiln is 100 % coal; a mix would need sourced
compositions and the biogenic share, open input); a bypass (needed only for high chlorine, sulfur
or alkali inputs, not stated for this raw meal); carbon capture (the coverage variant
`dry-kiln-ccs`, a separate process).

## D-002 Capacity and hours (2026-12-03)

3000 t/d of clinker, 125,000 kg/h (SRC-2 Tables 3.1 and 3.8), inside the BREF's 3000-5000 t/d of
new EU units (SRC-1 1.2.5.4). 8000 h/a ASSUMED (the reference runs more than 330 d/a). The
capacity is a normalisation basis for the inventory, not a plant claim.

## D-003 Raw materials and the raw meal (2026-12-03)

**The stated chemistry is the raw meal of SRC-2 Table 3.2** at the preheater inlet. Four raw
materials make it: limestone, clay/shale, sand and iron ore, each with an ASSUMED dry composition
inside the ranges of SRC-1 Table 1.8 (design basis; flowsheet S1 to S4) and 6 wt% moisture (SRC-2
3.2.1). Core solves their flows by four design specifications: the clinker rate, and the raw meal's
CaCO3/SiO2 (5.5898, CaO 43.22 as CaCO3 per SiO2 13.80), SiO2/Fe2O3 (7.0408) and Al2O3/Fe2O3 (1.6582)
mass ratios at the preheater inlet (S10). The resulting dry proportions are 82.9 % limestone,
14.0 % clay, 2.4 % sand and 0.7 % iron ore.

Carried as: CaCO3 and MgCO3 (the CaO and MgO of the meal, all from carbonates), SiO2, Al2O3, Fe2O3,
organic carbon (C, TOC 0.10 wt%, in the limestone) and MIN, the minor constituents (SO3, K2O, Na2O,
TiO2, P2O5, Mn2O3, Cl) carried as TiO2 (as alumina-1 carries its bauxite's minor oxides). The meal
holds 0.72 wt% MgO equivalent and 1.2 wt% minors against SRC-2's 0.71 and 1.22; it leaves the bag
filter with 0.94 wt% moisture (SRC-2: 1.00).

Not carried (L-2): the combined water of the clay minerals (its dehydration heat is counted, D-008),
sulfides and the clay's mineralogy. Dry raw materials per t of clinker: 1.51 t (D-011).

## D-004 Calcination (2026-12-03)

The calciner converts 95 % of the CaCO3 and all the MgCO3 (SRC-2 Table 3.5: 95 % calcined into the
kiln; SRC-1 1.2.5.4: 75 to 95 %); the kiln calcines the rest. The preheater calcines nothing: SRC-2
counts the bottom cyclone (18 % calcined into the calciner) with the calciner, and so does the
model (CY5 after PC). All the dust returns with the raw meal (D-006), so no cement kiln dust leaves
and the process CO2 is the carbonates' CO2: 530 kg/t, against 536 for the CSI/ECRA reference plant
(SRC-4) and 520 for the IPCC default with its CKD factor (SRC-6).

## D-005 Clinker phases by the Bogue calculation (2026-12-03)

The clinker is carried as its four phases (C3S, C2S, C3A, C4AF by their ideal formulas), free lime,
MgO, CaSO4 and MIN. Core's conversion reactor converts each reaction's share of its key component's
inlet flow at once, so the phases form in three kiln steps in the order of the Bogue calculation:
RK1 the ferrite phase from all the Fe2O3, RK2 the aluminate from the remaining Al2O3 and belite from
all the SiO2, RK3 alite from belite and lime. This is the Bogue partition of the clinker's oxides
(and the real sequence: belite forms first, alite from belite and lime in the burning zone). RK3's
conversion of the lime, 0.9545, is set so that the free lime is SRC-2's 0.7 wt% (L-4).

Result (scripts/balance.py): CaO 66.25, SiO2 21.86, Al2O3 5.48, Fe2O3 3.07, MgO 1.13 wt%; LSF 0.951,
silica ratio 2.56, alumina ratio 1.79 (SRC-2: 95, 2.5, 1.8); phases C3S 59.6, C2S 17.7, C3A 9.3,
C4AF 9.3 wt% (the Bogue formulas on the same oxides give 59.1, 18.1, 9.3, 9.3; the small difference
is the CaSO4 and MIN the formulas do not see). SRC-2's clinker has more alite (64.3) and less belite
(14.0), from its own process model; the Bogue calculation is a potential composition. The CLM BREF's
typical grey cement (65/15/10/10, SRC-1 Table 1.5) is a cement, not a clinker.

## D-006 Gas side, air, dust and combustion (2026-12-03)

- **Coal** (SRC-2 Table 3.3) as its elements, moisture and ash oxides; burnt completely (ASSUMED);
  62.19 % to the calciner (SRC-2: 8,700 of 13,990 kg/h; SRC-1: up to 65 %). Its sulfur is bound in
  the clinker as CaSO4 (ASSUMED: the lime captures the fuel's SO2); its ash joins the clinker (18 kg/t).
- **Air.** Cooling air 1.84 Nm3/kg (SRC-2 Table 3.8, a design specification). The secondary and
  tertiary air are the cooler's split outlets, set by design specifications to SRC-2's O2 in the
  kiln gas (1.5 vol%) and in the calciner gas (2.8 vol%); primary air 8 % of the main burner's air;
  false air into the preheater set to 3.0 vol% O2 after the preheater (SRC-2 Table 3.9); false air
  in the raw mill 69,903 kg/h (SRC-2 low-leak case). The model's air: secondary 0.30, tertiary 0.64,
  exhaust 0.90 Nm3/kg (SRC-2: 0.23, 0.58, 1.03): the model burns 2.6 % more coal and has no kiln-hood
  leak air, so it draws more from the cooler.
- **Gases** against SRC-2 Table 3.9: kiln gas 60.8 t/h (61.4), calciner gas 234 t/h (226.5, ours
  with the ammonia water), preheater gas 242 t/h without dust (236.5), O2 at the three targets.
- **Dust.** 5.16 % of the meal leaves the top cyclone with the gas, 61.8 g/Nm3 (SRC-2: 61); the bag
  filter collects every solid (its 10 mg/Nm3 of stack dust is an LCI estimate, D-010) and returns it
  with the raw meal (tear S10). The kiln's and the bottom stages' internal dust cycles are not
  carried (ASSUMED).
- **Organic carbon** of the meal burns in the preheater, 58.4 % to CO (set so that the stack holds
  SRC-2's 1 g/Nm3 CO at 10 % O2, L-4) and the rest to CO2.
- **Temperatures** are SRC-2's where it gives them (S30 314 C, S18 860 C, S24 1,078 C, S23 285 C,
  S31 115 C, stack 130 C), the CLM BREF's 1,450 C for the hot clinker, else ASSUMED; the secondary
  and tertiary air temperature is the cooler's energy balance (D-008).
- **Operating mode.** Interconnected all year (ASSUMED); direct operation (mill stopped, about 10 %
  of the time, conditioning-tower water) is not modelled.

## D-007 NOx and SNCR (2026-12-03)

NOx is carried as NO2, the basis of emission limits and inventories (the flame's NO is written as
NO2). The main flame forms it (RK1, a lumped conversion of N2, set so that the uncontrolled NOx is
800 mg/Nm3 at 10 % O2, ASSUMED: the lower end of the 800-1,100 mg/Nm3 initial levels of the
BREF's high-efficiency SNCR plants, SRC-1 1.4.5.1.7). The SNCR (in the calciner riser) injects 25 wt%
ammonia water at 0.8 mol NH3 per mol NOx (inside the BREF's 0.5-0.9), reduces half the NOx to 400
mg/Nm3 (inside the BAT-AEL <200-450 for preheater kilns and below SRC-2's 500) and oxidises 15 % of
the NH3; 4 mg/Nm3 NH3 slip remains (BAT-AEL <30-50, Table 4.3). Carried as NO2, the reduction
takes 4/3 mol NH3 per mol NOx (6 NO2 + 8 NH3) instead of NO's 1; the ammonia feed is fixed by the
0.8 ratio, so only the split between reduced and oxidised NH3 is affected. Kiln NOx: 0.81 kg/t.

## D-008 Energy balance of the kiln system (2026-12-03)

**The coal closes the kiln system's energy balance** (preheater, calciner, SNCR, kiln, cooler;
scripts/balance.py), iterated with `cheme process propagate --fill` until the coal no longer
changes (L-3). Enthalpies with formation at 298.15 K from the NASA Glenn data (SRC-5); the coal's
enthalpy is set so that it releases SRC-2's LHV of 27,150 kJ/kg; the clinker phases are their oxides
plus the heat of forming them, the zur Strassen equation's silica and iron terms (SRC-3 eq. 30), and
the clay's dehydration is its alumina term (L-1, L-2). Wall losses: SRC-3 Table 4 for five stages,
420 MJ/t. Sensible heats of solids by Kopp's rule from the oxides (ASSUMED).

| per t clinker | MJ |
|---|---|
| theoretical heat: calcination 2,131 + clay dehydration 85 + phase formation -476 | 1,740 |
| preheater exit gas and dust (587 K) | 604 |
| cooler exhaust air (558 K) | 311 |
| clinker (388 K) | 72 |
| walls | 420 |
| other terms, net (raw meal at 333 K, cold air, moisture evaporation, organic carbon, sulfur, NOx and SNCR) | -28 |
| **coal (LHV)** | **3,119** (114.9 kg) |

- The theoretical heat, 1,740 MJ/t, lies inside the BREF's 1,700 to 1,800 (SRC-1 1.3.3.1); the zur
  Strassen equation on the same clinker gives 1,752.
- 3,119 MJ/t lies inside CSI/ECRA's 3,100 to 3,500 for five stages (SRC-4, yearly averages) and the
  BREF's 3,000 to <4,000, and 3.1 % above SRC-2's 3,026 MJ/t (its energy inputs; its coal flows at
  the stated LHV give 3,039). The difference: SRC-2's VDZ model has its own losses, which it does not
  state, and less combustion air (D-006).
- The cooler: the clinker gives 47.1 MW (1,357 MJ/t) from 1,450 to 115 C; with the exhaust air at
  SRC-2's 285 C and the cooler's wall loss, the secondary and tertiary air leave at 782 C, below
  SRC-2's 1,086-1,137 C. With the model's larger combustion air (D-006) at SRC-2's temperatures the
  cooler would not close; the heat of the melt released in the cooler and the clinker's heat capacity
  above Kopp's rule may explain part (open input). The kiln system's balance does not depend on this
  internal temperature.
- The raw mill: dried by the preheater gas, its adiabatic outlet is 118 C without the mill's 4.1 MW
  (SRC-2: 130 C at the stack), so the gas's heat covers the drying.

## D-009 Electricity (2026-12-03)

70 kWh/t of clinker (SRC-4 Annex II, the GNR-2014 reference plant), split by SRC-4's shares of the
plant's electricity: raw material preparation 25/53 (raw mill P1), fuel grinding 3/53 (coal mill
P5), clinker production 25/53, divided ASSUMED into main fan and filter 30 % (P2), kiln drive,
preheater fan and burner 45 % (P3) and cooler fans 25 % (P4). No independent open figure per t of
clinker was found (benchmarks/cement-lime.yaml).

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

Written by `cheme assess lca --write` from the flowsheet (lca/lca.yaml); per t of clinker:
1,333 kg limestone (as quarried, 6 wt% moisture), 224 kg clay, 39 kg sand, 11 kg iron ore, 114.9 kg
coal, 1.92 kg ammonia water, 70 kWh; air free. Emissions: **530 kg CO2 from calcination
(emission:CO2) and 293 kg from combustion (emission:CO2F: coal 290, organic carbon 2.3), kept apart**
by carrying the same molecule as two components; CO 2.05 kg, NOx 0.81 kg (as NO2), NH3 8 g.
Estimated from concentrations (`emission_estimates`): SO2 200, HCl 5, HF 0.5, organics 50 mg/Nm3 at
10 % O2 (SRC-2 Table 3.12; the SO2 comes from the raw meal's sulfides), stack dust 10 mg/Nm3 (SRC-2)
split 50/40/10 % by size (SRC-1 1.3.4.1.2), mercury 0.02 mg/Nm3 (SRC-1 Table 1.23); the stack gas at
10 % O2 is 2,030 Nm3/t. Cooler exhaust dust at 20 mg/Nm3 (BAT 17 upper end, ASSUMED).

Links (lca/mappings.yaml): limestone to the shared limestone entry, kg for kg as quarried (its
moisture makes this about 6 % high); ammonia water to ammonium-hydroxide-1 (SRC-7); electricity by the
shared mapping. Gaps: clay, sand, iron ore and coal (no shared or Atlas entry); the PM and NMVOC
flows (no CAS, no crosswalk entry); HCl, HF, Hg, CO, NH3 and NOx are uncharacterised in the
climate method. Declared exclusions: PCDD/F and metals other than mercury, diffuse dust;
cut-offs without amounts: refractories, wear parts, conditioning water.

The calcination CO2 is geogenic and reported as fossil (as IPCC does). The kiln gas a carbon capture
unit would treat (coverage variant `dry-kiln-ccs`) carries both CO2 streams, 823 kg/t, at about 31
vol% CO2 wet after the preheater.

## D-011 Tier 1 against Tier 2, and the Tier 1 dataset (2026-12-03)

The Tier 1 dataset is removed (it described the same product; adipic-acid-1, vcm-1 did the same).
Its sources stay: SRC-1, SRC-4, SRC-6 here and in process.yaml.

| per t clinker | Tier 1 (SRC-8) | Tier 2 |
|---|---|---|
| clinker CaO | 65.0 % (IPCC default) | 66.25 % (CEMCAP raw meal and coal ash) |
| raw materials (dry) | 1.54 t (CaCO3 plus oxides) | 1.51 t (limestone, clay, sand, iron ore) |
| fuel | 3,500 MJ petroleum coke (BREF midpoint) | 3,119 MJ coal (energy balance) |
| calcination CO2 | 520 kg (CKD 1.02) | 530 kg (no dust lost, MgCO3 counted) |
| fuel CO2 | 341 kg | 290 kg (+ 2.3 kg organic carbon) |
| NOx, SO2, dust | BAT-AEL midpoints x 2300 Nm3/t | SNCR in the balance (0.81 kg); SO2 and dust from SRC-2 x 2,030 Nm3/t |
| electricity | 70 kWh | 70 kWh |

## D-012 Hazards (2026-12-03)

- **Coal dust**: the coal mill, its filter and the pulverised-coal bins are fire and dust-explosion
  hazards (inerting, explosion venting and CO monitoring at the concept's next stage).
- **CO in the gas cleaning**: CO from the organic carbon or incomplete combustion; an ESP must trip
  below the explosive limit (SRC-1 1.2.5.6.1). The model has a bag filter; CO surges still matter
  for it and for the stack.
- **Hot material**: hot meal from blocked cyclones, kiln and cooler (1,450 C clinker, fluidised fine
  clinker in the cooler, SRC-1 1.2.5.7.2), refractory failure and kiln shell hot spots.
- **Ammonia water** (25 wt%): toxic NH3 vapour from storage and unloading; storage needs safety
  techniques (SRC-1 1.4.5.1.7).
- **Dusts**: alkaline raw meal, clinker and kiln dust (crystalline silica in the raw materials).
- **Confined spaces and burns** in cyclones and silos during cleaning.

## Method and dependency table

| what | how | where |
|---|---|---|
| raw materials for the clinker rate and the raw meal's ratios | design specifications (core ADR 0070) | flowsheet `specs:` rate, meal-* |
| calcination, combustion, sulfur capture, NOx, SNCR, clinker phases | conversion reactors, conversions per step | process/reactions.yaml, PH1, PC, SNC, RK1-RK3 |
| air flows | design specifications on O2 fractions and ratios | flowsheet `specs:` |
| recycles (raw meal with dust, kiln gas, calciner gas) | tears S10, S24, S29 (core ADR 0060) | flowsheet `tears:` |
| coal, cooler heat, recuperation air temperature, power | scripts/balance.py (balance-output contract, ADR 0027), iterated with propagate | S14, Q1, S21, S22, P1-P5 |
| free lime, CO, NOx, meal moisture, dust load | conversions and separator shares set by hand to sourced targets (L-4) | RK3, PH1, RK1, FLT, PH2 |
| inventory | `cheme assess lca --write` | lca/ |

## Core features used (core 1.13.0)

`phase: solid` components; conversion reactors with step conversions; component separators
(`recovery:`); splitters with varied outlets; ten design specifications solved with three tears by
Newton-Broyden; `process/simulation.yaml` marking the fired steps adiabatic; `cheme assess lca` with
emission estimates from concentrations.

## Core limits hit (each a candidate core issue)

- **L-1: no energy model for the kiln.** Core's property packages refuse solids; its furnace model
  (`cheme process furnace`) covers lime calcination only (no silicate formation, no MgCO3, calcite
  data to 1200 K), and conversion steps get duties only from ideal-gas data. The kiln system's
  energy balance is scripts/balance.py with the NASA data and the zur Strassen terms. Commented on
  core#9 (roadmap: solids thermodynamics).
- **L-2: component basis.** Clay minerals, their combined water, solid solutions and the minor
  constituents have no place: MIN stands for the minors (as TiO2), and the clay's dehydration is an
  energy term without its water.
- **L-3: no design specification on an energy target.** The coal is iterated by hand between
  propagate and the script. Commented on core#409 (the same need for a furnace's fuel).
- **L-4: a specification cannot vary a conversion or a separator share.** Five values are set by
  hand to a sourced target: RK3's lime conversion (free lime 0.7 %), RK1's NOx formation (800
  mg/Nm3), PH1's CO share (1 g/Nm3), the bag filter's water share (1 wt% meal moisture) and the top
  cyclone's dust share (61 g/Nm3). Commented on core#401 (the same for a separator's share).
- **L-5: conversions on the inlet flow, all at once.** The Bogue sequence needs three kiln steps,
  and the counter-current kiln needs a bookkeeping separator (KSEP) and two gas tears; no
  temperature profile.

## Open inputs

- A fuel mix with waste fuels and their biogenic share; petroleum coke as an alternative.
- Measured or sourced clay mineralogy (combined water) and raw-meal sulfides.
- The clinker's heat capacity and melt heat above Kopp's rule (the cooler's air temperature, D-008).
- Direct operation and the conditioning tower; a bypass for high chlorine inputs.
- Backgrounds for clay, sand, iron ore and hard coal; CAS-less PM and NMVOC flows in the crosswalk.
- A carbon capture variant (coverage `dry-kiln-ccs`).

## Consumers (2026-12-03)

A grep of `processes/*/lca/mappings.yaml` and `lci/mappings.yaml` finds no library plant that
consumes clinker, so nothing is re-linked. The coverage entry feeds `carbon-capture`, not yet
covered.
