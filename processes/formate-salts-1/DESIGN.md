# Formate salts · design brief for #1612

Unreviewed concept. No flowsheet, inventory or tier claim. Every figure is cited, computed here from stated
inputs, or marked ASSUMED. Source codes are listed at the end.

**Proposal in short:** potassium formate, 50 wt% in water, from carbon monoxide and 50 wt% caustic potash. In
this case the caustic brings less water than the product needs, so the plant has no evaporator, crystalliser or
dryer. Those units belong to the second case, dried calcium formate.

## D-001 · What the library already has

| Entry | Formate in it | Consequence |
| --- | --- | --- |
| [pentaerythritol-1](../pentaerythritol-1/DESIGN.md) | dried sodium formate co-product, 0.697 kg/kg product (D-012), 41.1 % of the burden by mass (D-011) | the polyol route to sodium formate exists; not repeated here |
| [trimethylolpropane-1](../trimethylolpropane-1/DESIGN.md) | dried sodium formate co-product, 0.604 kg/kg product (D-009), 37.7 % of the burden by mass (D-011) | as above |
| [neopentyl-glycol-1](../neopentyl-glycol-1/DESIGN.md) | hydrogenation variant; the formate-forming Cannizzaro variant is its open item O-1 | possible later source |
| [formic-acid-1](../formic-acid-1/DESIGN.md) | makes 85 wt% acid from methyl formate; sodium formate only as spent catalyst | supplies acid for neutralisation; acidolysis (#185) is its route variant |
| [dmf-1](../dmf-1/DESIGN.md) | spent-catalyst sodium formate cake, incinerated | not a product source |
| [potassium-hydroxide-1](../potassium-hydroxide-1/DESIGN.md) | none; design brief for 50 wt% caustic potash | intended feed supplier, no dataset yet |

`coverage.yaml` had no entry for a formate salt as a main product. Related issues are those named in #1612
(#185, #1420, #1422, #174, #306); their current state on GitHub was not checked. No child issue is proposed.

## D-002 · Routes compared

| Route | Overall reaction | Evidence read | Judgement |
| --- | --- | --- | --- |
| A. CO and caustic | CO + KOH → HCOOK | SRC-1 gives a worked continuous process for the sodium salt | **reference case** |
| B. CO, potassium sulfate and lime | K2SO4 + Ca(OH)2 + 2 CO → 2 HCOOK + CaSO4 | SRC-2: 199-235 °C, 41-46 bar total, 95-99 % potassium conversion with at least 10 min residence | avoids electrolytic KOH, but adds slurry handling, calcium removal and a sulfate solid; later variant |
| C. Formaldehyde and caustic | 2 HCHO + KOH → HCOOK + CH3OH | SRC-3: atmospheric column, 40-60 °C preferred, 30-40 wt% formate leaves the column | mild, but uses two formaldehyde per formate and ties the plant to a formaldehyde unit |
| D. Polyol by-product | one formate per crossed Cannizzaro step | SRC-4: potassium formate beside neopentyl glycol, 97.5 wt% (dry) after phase separation, 99.6 wt% after a 180 °C vacuum melt step and carbon filtration | industrially important (Perstorp, SRC-13), but its burden depends on allocation (D-007) |
| E. Formic acid and base | HCOOH + KOH → HCOOK + H2O; 2 HCOOH + Ca(OH)2 → Ca(HCOO)2 + 2 H2O | thermochemistry only (D-005) | simplest chemistry; carries the energy use of the acid |
| F. Methyl formate and lime | 2 HCOOCH3 + Ca(OH)2 → Ca(HCOO)2 + 2 CH3OH | SRC-7: 50-80 °C preferred, almost instantaneous; Example 1 isolated 85 % per pass before mother-liquor recycle | strong candidate for the calcium case; not in the issue's list |
| G. CO and lime | 2 CO + Ca(OH)2 → Ca(HCOO)2 | SRC-5: 180 °C, 35 atm, 2 h, 95 % conversion with sodium formate as promoter | the promoter salt has to be washed out of the product (SRC-7) |
| H. Acidolysis | 2 HCOONa + H2SO4 → 2 HCOOH + Na2SO4 | SRC-8 | **not a salt route**: consumes the salt, belongs to formic-acid-1 (D-006) |

Why A is chosen:

- It is the only dedicated salt route read with a set of continuous operating data at product strength.
- Route E needs 321.9 kg of 85 wt% acid per tonne of 50 wt% solution (5.944 kmol × 46.025 / 0.85). At the
  4.45 kWh LP steam per kg acid of formic-acid-1 (D-011 there, itself an uncertain shortcut), that is about
  1.4 MWh of steam before any salt is made. Route A needs no acid purification.
- Its burden needs no allocation against a polyol.

Its weakness is stated openly: SRC-1 is a **sodium** process. SRC-3 names high temperature, high pressure and
low rate as drawbacks of the potassium version. No open source with worked potassium data was found, so the
transfer to potassium is ASSUMED.

## D-003 · Reference basis (proposed)

| Item | Proposal | Status |
| --- | --- | --- |
| Product | potassium formate 50 wt% in water, clear solution, ambient, in storage | strength as SRC-10 (at least 50 % active material) |
| Why 50 wt% | freezes near −60 °C, against about −22 °C at 65 wt% | SRC-9 |
| Density, pH | 1.33-1.35 g/cm3 at 20 °C, pH 10.5-11.5 | SRC-10, typical values of a formulated de-icer |
| Free KOH, carbonate, chloride, metals | open; 0.1 wt% KOH before pH trim used as design value | ASSUMED, from the bound SRC-1 claims for NaOH |
| Corrosion inhibitors | outside the boundary (formulator) | decision |
| Capacity | 25 kt/a of solution (12.5 kt/a salt), 8000 h/a, 3.125 t/h | ASSUMED |
| Capacity check | 15 kt/a of 75 % solution = 11.3 kt/a salt (SRC-14); 55 kt/a over two converted polyol sites (SRC-13) | announcements, not measured output |
| Caustic potash | 50 wt% solution, 25 °C; carbonate and chloride open | potassium-hydroxide-1 proposal |
| Carbon monoxide | 98 mol% CO, 2 mol% N2, free of CO2 and sulfur | ASSUMED (SRC-1 Example 1 used 98 % CO) |
| Geography | generic EU site | ASSUMED |

**Battery limits.** In: CO gas at the fence, 50 wt% KOH, demineralised water, a little formic acid for pH trim,
utilities. Out: product in storage and the purge gas after its oxidiser. CO production and KOH electrolysis are
outside. [co2-electrolysis-bpm-1](../co2-electrolysis-bpm-1/) makes CO only at pilot scale, so the merchant CO
source is a gap.

**Proposed units.** CO compression; feed mixing with recycled product liquor; co-current bubble tower;
gas-liquid separation; CO recycle blower with purge; product cooling with heat recovery; pH trim, dilution,
filtration; storage; purge oxidiser.

**Operating window from SRC-1 (sodium).** Empty or perforated-plate tower, 15-20 kg/cm2 preferred, tower
temperatures of 168-200 °C in the examples, CO fed at 1.5-2.3 times theory. The feeds held 9.6-40 wt% NaOH, in
most runs mixed with sodium formate. The products held 50.5-56.8 wt% sodium formate with at most 0.07 wt% NaOH.
SRC-1 warns of corrosion above 220 °C and slow reaction below 150 °C. SRC-2 keeps its potassium reactor at or
below 235 °C to limit oxalate from formate decomposition.

## D-004 · Mass balance per tonne of 50 wt% solution

Molar masses (g/mol): HCOOK 84.115, KOH 56.105, CO 28.010, HCOOH 46.025, H2O 18.015, N2 28.014.
ASSUMED: no side reaction, no liquid loss, water vapour in the purge neglected, purge gas with 75 mol% CO.
The balance is taken before pH trim.

- Salt: 500 / 84.115 = 5.944 kmol, holding 232.4 kg K.
- KOH: 5.944 × 56.105 = 333.5 kg reacted + 1.0 kg left (0.1 wt%) = 334.5 kg, as 669.0 kg of 50 wt% solution.
- CO reacted: 5.944 × 28.010 = 166.5 kg.
- Fresh gas F: N2 leaves only in the purge P, so 0.02 F = 0.25 P. For CO, 0.98 F = 5.944 + 0.75 P. Hence
  F = 5.944 / 0.92 = 6.461 kmol and P = 0.517 kmol. Overall CO use is 93.9 %.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| 50 wt% KOH solution | 669.0 | product solution | 1000.0 |
| CO in fresh gas | 177.4 | CO in purge | 10.9 |
| N2 in fresh gas | 3.6 | N2 in purge | 3.6 |
| dilution water | 164.5 | | |
| **total** | **1014.5** | **total** | **1014.5** |

Burning the purge CO gives 0.06 × 6.461 × 44.009 = 17.1 kg CO2 per tonne of product, an effluent to count.

**Water balance, the main finding.** Before dilution the liquor would hold 500 / (669.0 + 166.5) = 59.8 wt%
formate.

- 50 wt% product from 50 wt% KOH: **add** 164.5 kg water, no evaporation.
- 50 wt% product from 32 wt% cell liquor (the cell strength in potassium-hydroxide-1): 334.5 / 0.32 + 166.5
  − 1000 = 211.8 kg to evaporate. This only moves the evaporator from the caustic plant to this one.
- 75 wt% product from 50 wt% KOH, per tonne of that product and without residual KOH: 1000.5 + 249.7 − 1000
  = 250.3 kg to evaporate. This is the drilling-brine option.

**Liquor recycle.** SRC-1 dilutes strong caustic with product liquor to protect the tower. For a feed at
12 wt% KOH (ASSUMED, as SRC-1 Example 1 for NaOH) the recycle R solves
(334.5 + 0.001 R) / (833.5 + R) = 0.12, so R = 1970 kg per tonne of product and the reactor feed is 2804 kg
(all dilution water added upstream).

**Tower size, order of magnitude.** 2804 kg/t × 3.125 t/h = 8.76 t/h, about 7.0 m3/h at 1250 kg/m3 (ASSUMED).
At 0.79-1.26 L/h per L of effective volume (SRC-1, sodium) this is 8.9 down to 5.6 m3.

**pH trim.** 1.0 kg of free KOH per tonne is about 0.024 mol/L, an ideal pH near 12.4 and above the 10.5-11.5
of D-003. Neutralising all of it takes 1.0 / 56.105 × 46.025 = 0.82 kg HCOOH per tonne, an upper value.

## D-005 · Energy and the calcium case

**Heat of reaction.** Enthalpies of formation at 298 K (SRC-12, kJ/mol): CO(g) −110.525, OH−(aq) −229.994,
HCOO−(aq) −425.55. CO + OH− → HCOO− therefore releases 85.0 kJ/mol, or 505 MJ (140 kWh) per tonne of 50 wt%
solution. This is an infinite-dilution value; the real liquors are concentrated, and their heat of mixing is
open. With a heat capacity of 2.6 kJ/(kg K) (ASSUMED) it equals a rise of about 194 K for 1000 kg of liquor.
The reactor can heat its own cold feed, so net heat export looks possible. Steam is needed for start-up.

**Compression.** The ideal isothermal work to take 6.461 kmol CO gas from 1 to 20 bar at 298 K is 13.3 kWh per
tonne. This is a lower bound, not a power estimate. Recycle blower, pumps, cooling water and heat recovery are
open.

**Second case: dried calcium formate**, at least 98 wt% Ca(HCOO)2, the EU feed-additive composition (SRC-11).
Stoichiometric needs per tonne of pure salt (130.112 g/mol, 7.686 kmol):

| Route | Needs, kg | By-product, kg | Heat released, MJ |
| --- | --- | ---: | ---: |
| E. formic acid and lime | HCOOH 707.5 (832.3 as 85 wt%); Ca(OH)2 569.4 | water 276.9 | 943 |
| F. methyl formate and lime | HCOOCH3 923.1; Ca(OH)2 569.4 | methanol 492.5 | not computed |
| G. CO and lime | CO 430.6; Ca(OH)2 569.4 | none | 1379 |

Heats use SRC-12: Ca(HCOO)2(cr) −1386.6, Ca(OH)2(cr) −986.09, HCOOH(l) −424.72, H2O(l) −285.830 kJ/mol.

Cooling crystallisation does little here. The solubility is 16.6 g per 100 g water at 20 °C and 18.4 at 100 °C
(SRC-6), so solids form by reaction and by evaporation. In route E, 276.9 + 124.8 = 401.8 kg of water enters
with the acid or forms per tonne even with dry lime. All of it must leave as dryer vapour, evaporator
condensate or purge, and each 100 kg purged at 20 °C as liquor water carries 16.6 kg of product. That balance,
the wash and the dryer duty are the core of the calcium case. Route choice between E and F stays open.

## D-006 · Boundary to formic acid

Acidolysis stays a variant of formic-acid-1 (#185). This entry supplies the salt; that variant owns the sulfate
or phosphate. Stoichiometry per tonne of pure HCOOH:

| Salt and acid | Salt, kg | Acid, kg | Co-product, kg |
| --- | ---: | ---: | ---: |
| 2 HCOONa + H2SO4 → 2 HCOOH + Na2SO4 | 1478 | 1065 | 1543 sodium sulfate |
| HCOONa + H3PO4 → HCOOH + NaH2PO4 | 1478 | 2129 | 2607 monosodium phosphate |
| Ca(HCOO)2 + H2SO4 → 2 HCOOH + CaSO4 | 1413 | 1065 | 1479 calcium sulfate (anhydrous) |

The co-product outweighs the acid in every case, so it must be an explicit output, never a hidden waste.
SRC-8 adds the formate to stirred sulfuric acid of up to 88 % strength, keeps the first stage at or below
50 °C because hot spots decompose formic acid, then distils, under vacuum if preferred. It gives no filtration,
wash or residual-acid data.

## D-007 · Allocation of polyol-derived formate: open

The polyol and its formate come from one reaction in a fixed ratio (stoichiometric 0.500 kg sodium formate per
kg pentaerythritol, 0.507 per kg trimethylolpropane), so subdivision is not possible. The
[system model](../../docs/system-model.md) then asks for economic allocation if the highest price per kg is more
than 5 times the lowest, and mass allocation otherwise. Both polyol entries use mass, without sourced prices.

This brief decides nothing new. It asks that:

- the polyol side (#1420, #1422) and the salt side use **one** rule, so no burden is lost or counted twice;
- recovered formate is never taken as burden-free;
- purification after the split (melt step, carbon filtration, drying) is charged to the formate alone;
- a person settles the rule once dated prices are sourced.

The reference case does not depend on the answer.

## D-008 · Hazards, materials and effluents

- **Carbon monoxide**: extremely flammable, toxic by inhalation, odourless; explosive at 12.5-74.2 vol% in air;
  EU limit 20 ppm (8 h) and 100 ppm (short term) (SRC-15). Needs gas detection, isolation of the CO inventory
  and an open-air or ventilated structure. Loss of caustic feed or level can pass CO to the liquid system.
- **Caustic potash**: causes severe burns (SRC-16). At reaction temperature it attacks materials: SRC-1 used a
  carbon-steel tower with diluted caustic; SRC-2 prefers Monel 400 for its sulfate slurry. Alloy selection,
  caustic cracking and metal carbonyl formation need a specialist check.
- **Runaway**: the adiabatic rise in D-005 is large. Screen loss of cooling, and formate decomposition with gas
  release, before fixing the relief basis.
- **CO2 in the feed gas** consumes KOH to carbonate; set a limit with the CO supplier.
- **Calcium formate dust**: mildly irritant to eyes, respiratory irritant with a sensitisation potential
  (SRC-11). The dryer needs a dust filter and a dust-explosion check.
- **Effluents of the reference case**: oxidised purge gas (17.1 kg CO2/t), filter solids, wash-down water,
  storage vents. Only the CO2 is quantified.

## D-009 · Property model for a later flowsheet

Components: CO, N2, H2O, KOH, HCOOK, K2CO3, HCOOH. An electrolyte activity model (e-NRTL type) is suggested for
the liquid, with Henry constants for CO in concentrated formate and an equation of state for the gas. Missing:
CO solubility and absorption rate in KOH/HCOOK liquor, density, heat capacity, boiling-point elevation and heat
of mixing up to 75 wt% salt. An early version may use a fixed-conversion reactor and ideal gas, and must say so.

## D-010 · Decisions for a reviewer

| No. | Question | Proposal |
| --- | --- | --- |
| 1 | Reference product | 50 wt% potassium formate; 75 wt% brine as an option |
| 2 | Route | A, CO and 50 wt% KOH |
| 3 | Second case | dried calcium formate, at least 98 wt%; route E or F to be chosen |
| 4 | Sodium formate | stays with the polyol entries |
| 5 | Capacity and site | 25 kt/a, 8000 h/a, generic EU |
| 6 | CO source and purity | open; decides the purge and much of the footprint |
| 7 | Allocation rule for polyol formate | open (D-007) |

## Next deliverable

After a person accepts this basis: a block flow diagram and a balanced PFD of the reference case only, with the
CO loop, the liquor recycle and the heat recovery. Needed first:

1. worked potassium carbonylation data (conversion against residence time, temperature and CO pressure);
2. a sales specification with limits for free alkali, carbonate, chloride and metals;
3. a CO source with composition and pressure;
4. liquor properties (D-009).

Benchmarks available: consumption can only be checked against stoichiometry and SRC-1's conversion. No open
plant value for steam or power was found. No automatic progression to detailed design or 3D.

## Sources and reuse

Facts and single values only, in our own words; no text, table or figure is copied. Patents were read on Google
Patents, SRC-1, SRC-5 and SRC-17 as machine-read text with garbled passages: check their figures against the
page images before design use. Links and read status are in [process.yaml](process.yaml).

| Code | Source | Used for |
| --- | --- | --- |
| SRC-1 | US 3 928 435 (1975) | tower type, conditions, purity (sodium) |
| SRC-2 | US 5 057 294 (1991) | potassium sulfate and lime route, oxalate limit |
| SRC-3 | US 6 849 764 B2 (2005) | formaldehyde route, drawbacks of the CO route |
| SRC-4 | US 8 158 822 B2 (2012) | recovery beside neopentyl glycol |
| SRC-5 | US 1 920 851 (1933) | CO and lime with promoter |
| SRC-6 | Ashton et al. (1933), RP587, Table 3 | calcium formate solubility |
| SRC-7 | CA 2 037 873 A1 | methyl formate and lime; drawback of the promoted CO route |
| SRC-8 | US 960 927 (1910) | acidolysis conditions |
| SRC-9 | US 9 434 868 B2 (2016) | freezing points |
| SRC-10 | Eastman data sheet Clearway F1 (2018) | product strength, density, pH |
| SRC-11 | Regulation (EU) 2022/415 | calcium formate composition and hazards |
| SRC-12 | NBS Tables, NIST data file | enthalpies of formation |
| SRC-13 | News item on Perstorp | 55 kt/a, start-up planned for 2006 |
| SRC-14 | News item on Clearwater (2000) | 15 kt/a of 75 % solution |
| SRC-15 | ICSC 0023 (2024) | carbon monoxide hazards |
| SRC-16 | ICSC 0357 (2010) | potassium hydroxide hazards |
| SRC-17 | US 1 995 607 (1935) | confirms the alkali-formate promoter; no value used |

Ullmann's *Formic Acid* (doi:10.1002/14356007.a12_013.pub3) is the discovery pointer of #1612. It was not read
for this brief and no value comes from it.
