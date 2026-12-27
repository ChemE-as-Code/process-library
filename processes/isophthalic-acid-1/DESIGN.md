# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Purified isophthalic acid (the meta isomer of terephthalic acid) by air oxidation of m-xylene and
hydropurification, issue ChemE-as-Code/process-library#733, a new Tier 2 entry. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope: P&IDs, layout, HAZOP, TEA, datasheets.

Model entries: `terephthalic-acid-1` (the same process family; its flowsheet structure and script
are the starting point, its values are taken over only where this file says why) and
`pygas-hydrotreating-1` (file set). Neither Aspen Plus nor DWSIM was run (L-2).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means that the passage named was
read in this work (2026-12-23). Patents: facts only.

| id | source | what it gives here | read status |
|---|---|---|---|
| SRC-1 | CN 109251139 A (2019), purified isophthalic acid by deep oxidation, https://patents.google.com/patent/CN109251139A/en | an **existing 50 kt/a plant** with oxidation and hydropurification, per t: m-xylene 690 kg, acetic acid 55 kg, demineralised water 2.5 t, cobalt 0.02 kg, steam 0.70 t, power 5 kWh, wastewater 2.7 t with 20 kg COD; elsewhere more than 4 t water and up to 28.6 kg COD; vacuum filtration 20 kWh/t; 20 to 40 % of the mother liquor to treatment; oxidation at 170 to 200 degC, 0.8 to 1.5 MPa gauge; m-toluic acid stays dissolved. The patent's own process without hydropurification (100 kt/a): 675 kg m-xylene, 60 kg acetic acid, 0.5 t water | read: machine translation, the figures checked in the Chinese original |
| SRC-2 | CN 101575284 B, https://patents.google.com/patent/CN101575284B/en | conventional plants oxidise at 180 to 220 degC; product usually below 25 ppm 3-carboxybenzaldehyde and 150 ppm m-toluic acid; purification takes more than half of the energy | read: machine translation |
| SRC-3 | US 5 110 984 A, Amoco (1992), https://patents.google.com/patent/US5110984A/en | oxidation 120 to 240 degC, typically 10 to 30 kg/cm2 gauge, exhaust O2 0.5 to 8 vol%; crude acid up to about 10 000 ppm 3-carboxybenzaldehyde; hydrogenation usually at 350 to 450 psig, about 0.5 wt% metal on carbon; crystallisation to 35 to 120 degC; dryer 100 to 180 degC; **20 to 60 % of the purification's mother liquor can be recycled**, typically 25 %, unlike in terephthalic acid plants; examples: 29.1 to 38.5 wt% slurry, 220.5 to 222.2 degC, 440 psig; with 25 % recycle 455 to 637 ppm down to 21 to 24 ppm | read |
| SRC-4 | US 4 937 378 A and US 4 933 492 A, Amoco (1990) | hydropurification of crude isophthalic acid over supported palladium: 3-carboxybenzaldehyde to m-toluic acid | read |
| SRC-5 | US 5 132 450 A, Mitsubishi Gas Chemical (1992), https://patents.google.com/patent/US5132450A/en | m-xylene in acetic acid with 3 to 15 wt% water, 3 to 12 times the m-xylene preferred; 180 to 210 degC, 10 to 25 kg/cm2; off-gas O2 3 to 6 vol% preferred; products 10 to 35 wt% in the reactor; crude 3-carboxybenzaldehyde 500 to 10 000 ppm; cooling to 110 to 80 degC before the filter; **isophthalic acid about ten times as soluble as terephthalic acid in acetic acid near its boiling point**, so a larger residue; about 5 % acetic acid left in the residue in good cases; example: 93.0 mol% isolated yield, about 585 ppm HBr on the solvent, cobalt to manganese acetate 0.561 to 1.656 by mass | read |
| SRC-6 | US 5 189 209 A; US 5 723 656 A (Amoco) | hydrogenation in hydrous acetic acid as a variant; p-xylene conditions stated usable for m-xylene | read |
| SRC-7 | Lopes (2008), Purification of Isophthalic Acid, MSc thesis, IST Lisbon with CEPSA | oxidation 175 to 225 degC, 1500 to 3000 kPa; CEPSA's purification: 224 degC, 34 bar, 5.7 kg acid per kg of catalyst and hour, 35 % acid in solution, 30 kt/a | read; its property tables come from an encyclopedia and are not used |
| SRC-8 | US EPA AP-42, 5th ed., section 6.11 Terephthalic Acid | the arrangement of the acetic acid recovery (absorber, residue still, azeotropic still with n-propyl acetate) | read by terephthalic-acid-1, not re-read |
| SRC-9 | US 5 961 942 A (1999), effluent gas treatment | for the oxidation of aromatic polycarboxylic acids in general: typical gas 3.0 % O2, 0.45 % CO, 1.35 % CO2, about 50 ppm methyl bromide at about 40 degC; Pt/Pd oxidiser, 5000 to 20 000 1/h, outlet about 400 degC or more; expander after it to about 1.2 bara; bromine scrubbed below 4 ppm v/v | read |
| SRC-10 | Feng, Wang, Li (2008) J. Chem. Eng. Data 53:2501-2504, doi 10.1021/je800353s | measured solubility of isophthalic acid in acetic acid and water at 363.2 K: 0.0150, 0.0135 and 0.0117 kg per kg of solvent at an acetic acid mole fraction of 0.544, 0.727 and 1 | the data in NIST's open ThermoML file; the paper itself not read |
| SRC-11 | Indorama Ventures, PIA technical data sheet (June 2017) | solubility in water 0.32 g per 100 g at 100 degC and 25 g at 200 degC; heat capacity 1.2 to 1.6 J/(g K) between 30 and 190 degC | read; single facts |
| SRC-12 | Osterberg et al. (2015) Org. Process Res. Dev. 19:1537-1543, doi 10.1021/op500328f | limiting oxygen concentration of acetic acid at 200 degC: 10.6 vol% at 1 bara, 9.6 vol% at 20 bara | figures from the abstract page and a search summary; the paper not read |
| SRC-13 | Flint Hills Resources, PIA sales specification (October 2015) | at least 99.9 wt% acid, at most 25 ppm 3-carboxybenzaldehyde, 150 ppm m-toluic acid, 0.1 wt% moisture | read |
| SRC-14 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | formation enthalpies, heat capacities, vapour pressures, heats of vaporisation | queried; the works behind them not read |
| SRC-15 | This library: terephthalic-acid-1, pet-1, acetic-acid-1, hydrogen-bromide-1, hydrogen-1, chlor-alkali-1, btx-1, p-xylene-1 | the p-isomer's design, the consumer, the producers linked | internal |
| SRC-16 | Ullmann's Encyclopedia; Han et al. (1999) doi 10.1016/S1383-5866(99)00005-2 (solubility in water) | - | not read, not used (licensed or closed) |

## D-001 Route, boundary and what differs from terephthalic acid (2026-12-23)

Decided: liquid-phase air oxidation of m-xylene in acetic acid with cobalt, manganese and bromide,
crystallisation and drying of the crude acid, and **hydropurification** in hot water over palladium on
carbon, with the solvent recovery and the off-gas treatment inside the boundary. m-Xylene is
bought; its separation from mixed xylenes is outside.

| point | terephthalic acid (terephthalic-acid-1) | isophthalic acid (here) |
|---|---|---|
| solubility in acetic acid | almost none; the filter at 383 K loses 0.15 % (ASSUMED) | about ten times higher near the boiling point (SRC-5); 1.35 kg per 100 kg solvent at 363 K (SRC-10) |
| crude crystallisation | to 383 K near atmospheric pressure | to 363 K, last stage under vacuum, vacuum filter; the mother liquor saturated (D-005) |
| mother-liquor purge | 5 % (ASSUMED) | 20 %, the low end of SRC-1's 20 to 40 % |
| hydrogenation temperature | 558 K, 8000 kPa(a), because the acid hardly dissolves in water | 495 K, 3135 kPa(a) (SRC-3): water dissolves far more isophthalic acid |
| final crystallisation | five stages to 423 K under pressure | three stages to 373 K: m-toluic acid stays dissolved at lower temperature |
| purification mother liquor | all to treatment (p-toluic acid limits its recycle) | 25 % recycled (SRC-3) |
| purified grade | below 25 ppm 4-carboxybenzaldehyde | below 25 ppm 3-carboxybenzaldehyde and 150 ppm m-toluic acid (SRC-13) |

Rejected:
- **Deep oxidation without hydropurification** (SRC-1's own process): only the patent's claim, no
  independent figures; existing plants purify by hydrogenation (SRC-1, SRC-2, SRC-7).
- **Hydrogenation in hydrous acetic acid** (SRC-6): a variant without plant figures.
- **m-Xylene made inside the boundary**: another entry; none exists (D-011).

## D-002 Capacity, hours and grade (2026-12-23)

50 kt/a in 8000 h, 6.25 t/h, ASSUMED. The capacity is that of the plant whose unit consumptions are
the only complete open set found (SRC-1). The grade is the polyester comonomer grade: at least
99.9 wt% acid, at most 25 ppm 3-carboxybenzaldehyde and 150 ppm m-toluic acid (SRC-13; SRC-2 gives
the same two limits). The balance gives 99.99 wt%, 22 ppm and 74 ppm; the last two rest on ASSUMED
splits (D-006). Moisture, metals and colour are not modelled.

## D-003 Feeds (2026-12-23)

- m-Xylene as pure m-xylene; other C8 aromatics and the acids they give are not modelled.
- Acetic acid glacial; the promoter as hydrobromic acid 48 wt%, the form SRC-5 uses; hydrogen of
  hydrogen-1 as pure; caustic soda 50 wt%; dry air with argon as nitrogen.
- The cobalt and manganese acetates are consumables (D-011), not flowsheet components.

## D-004 Oxidation: reaction model and yield (2026-12-23)

R101 is one conversion step at 473 K and 2000 kPa(a), ASSUMED inside the ranges of SRC-2, SRC-3 and
SRC-5. The conversions are ASSUMED and tuned to the plant consumptions of SRC-1:

| reaction | key, conversion | result | check |
|---|---|---|---|
| OX1 to isophthalic acid | MX 0.93261 | 690 kg m-xylene per t | SRC-1: 690 kg/t |
| OX2 to 3-carboxybenzaldehyde | MX 0.00099 | 601 ppm in the crude acid | SRC-3, example 2: 455 to 637 ppm |
| OX3 to m-toluic acid | MX 0.0045 (terephthalic-acid-1's value, no figure read) | 603 ppm in the crude acid | - |
| OX4 m-xylene burnt | MX 0.0604 | 41.7 kg/t burnt | the balance to 690 kg/t, see below |
| OX5, OX6 recycled intermediates | MT 0.70, CBA 0.50 | - | - |
| AC1, AC2 acetic acid to CO2, CO | HAC 0.0109, 0.0060 | make-up 55.0 kg/t; 0.47 mol% CO after the absorber | SRC-1: 55 kg/t; SRC-9: 0.45 % CO |
| AC3 methyl acetate | HAC 0.0021 (terephthalic-acid-1's value: the same solvent, catalyst and temperature) | 3.6 kg/t formed | no figure read |
| AC4 methyl bromide | HBR 0.214 | 50 ppm after the absorber | SRC-9: about 50 ppm |

**Yield.** Stoichiometry needs 0.639 kg m-xylene per kg. The model uses 0.690, an implied molar yield
of 92.6 % over the whole plant. It is SRC-1's plant figure, not a prediction; SRC-5's example,
independent of it, isolates 93.0 mol%.

**Where the rest goes is not known.** Of the 7.4 % lost, the model locates about 1.4 % (residue,
mother liquors, intermediates) and burns the other 6 % (OX4). That puts 3.6 mol% CO2 in the off-gas,
above the typical 1.35 % of SRC-9, so part of the loss probably leaves as heavy by-products with the
residue. The CO2 and the air are therefore upper values. If only 2 % of the m-xylene burnt (about what
terephthalic-acid-1 assumes, 1.7 %) and nothing else were lost, the plant would use 661 kg m-xylene
per t, and the fossil CO2 to air would fall from 215 to about 118 g per kg. Choosing the plant figure
for the feed is the safer error for the consumer pet-1.

3-Carboxybenzaldehyde has no formation enthalpy in the packages; -504.8 kJ/mol (solid) is
ESTIMATED from isophthalic acid and the benzaldehyde/benzoic acid pair. Solvent ratio 4.0 kg/kg and
600 ppm HBr are ASSUMED specifications near SRC-5's values.

**Elements over R101.** Carbon, hydrogen and oxygen in and out agree within 0.001 %, counting CO,
CO2, water, methyl acetate and methyl bromide (tests/test_isophthalic_acid_1.py).

## D-005 Crude acid and solvent recovery (2026-12-23)

- **Overhead (V101).** Off-gas at 313 K with 0.12 % of the acetic acid and 1.26 % of the water. The
  condensate draw (50 % of the water, 7.5 % of the acetic acid, ASSUMED) holds the reactor liquid at
  8.6 wt% water, inside SRC-5's 5 to 12 wt%.
  - *Off-gas vapour, corrected 2026-12-24.* The first version took terephthalic-acid-1's shares, 1.2 %
    and 3 %. At 313.15 K and 1950 kPa(a) that is 1.8 times the vapour pressure of pure water and 1.9
    times that of pure acetic acid: a supersaturated gas (S8). The shares now follow from Raoult's law:
    the gas is in equilibrium with a condensate of the draw's composition (80 mol% water, 20 mol%
    acetic acid), with the room m-xylene and methyl acetate take deducted. It holds 0.29 mol% water and
    0.05 mol% acetic acid, 99.9 % of saturation. Acetic acid and water are not ideal, so the split
    between the two is approximate; each stays below its pure component's limit (0.38 and 0.24 mol%).
  - *Effect.* The condensers return what the gas no longer carries. The draw rises from 48.5 to 50 %
    of the water, which keeps the reactor's water; 0.9 kg/t less acetic acid is burnt in the
    oxidiser, and AC1 is raised from 0.0106 to 0.0109 to keep SRC-1's 55 kg/t (D-004).
- **Crystallisers and filter (CR201).** The slurry is cooled to 363 K, inside SRC-5's 110 to 80 degC;
  the solvent boils there only below atmospheric pressure, so the last stage runs under vacuum. The
  recovery of 96.90 % makes the mother liquor saturated: 1.336 kg per 100 kg solvent against 1.327
  interpolated from SRC-10 (scripts/balance.py prints both). The cake carries 12 % of the liquor, half
  of the 3-carboxybenzaldehyde and 12 % of the m-toluic acid (ASSUMED).
- **Mother liquor (X201).** 80 % to the reactor, 20 % to the residue still (SRC-1's low end). The
  purge carries 6.4 kg isophthalic acid per t of product to the residue, a loss the para plant does not
  have. Washing or cooling the purge would recover part; not modelled.
- **Residue still (E202).** Keeps 0.2 % of the purge's acetic acid, 10 wt% of the residue (SRC-5: about
  5 % in good cases). Residue 8.7 kg/t. The cobalt make-up of 0.02 kg/t (SRC-1) implies that the
  catalyst is recovered from it; the recovery is not modelled.
  - *Heating, corrected 2026-12-24.* The residue leaves at 453 K, 28 K above the LP steam (425.0 K), so
    LP steam alone cannot heat the still as the first version had it. The residue's temperature is not a
    free choice: with 22 mol% acetic acid it boils at 447 K at atmospheric pressure (Raoult, every heavy
    component dissolved, which gives the highest boiling point). The still therefore has two bodies.
    **E-202** on LP steam boils the liquor up to 415 K, 10 K below the steam (ASSUMED approach); there
    it still holds 50 mol% or 19 kg/h of acetic acid. The finisher **E-203** on hot oil boils 14 kg/h
    of that off and heats the residue to 453 K.
  - *Duties.* 574.3 kW of LP steam (Q6) and 2.7 kW of hot oil (Q18). The hot-oil duty is small because
    99.5 % of the vapour forms below 415 K; it is an ideal duty without the finisher's heat losses, its
    wiper drive or any crystallisation. The overhead now leaves at 415 K instead of 393 K, because the
    liquor it leaves is that hot; the extra superheat returns in C-301, whose reboiler falls by 45 kW.
  - *Rejected:* the whole still on hot oil (577 kW of bought heat where own steam suffices); a vacuum
    still on LP steam alone (it would need about 45 kPa(a) at 415 K, and its overhead could no longer
    enter the atmospheric C-301 as vapour); a wetter residue at 415 K (it would lose 14 kg/h more acetic
    acid, 2 kg per t of product).
- **Absorber (A101) and dehydration column (C301).** The arrangement of SRC-8. The
  scrub water is 0.18 kg per kg m-xylene, terephthalic-acid-1's water per kmol of gas, and the absorber
  returns 97 % of the off-gas's acetic acid as there (ASSUMED). The column's water holds 0.3 wt% acetic
  acid (ASSUMED).
  - *Gas outlet, corrected 2026-12-24.* The first version took that entry's water share too (7.4 % of the
    water fed) at 313 K, 1.25 times the vapour pressure of water (S20). The absorber is adiabatic: the
    colder scrub water (303 K) and the water it evaporates cool the gas to 311.3 K, and there it can
    hold 5.5 % of the water fed, 0.34 mol%. S20 now leaves at that temperature at 99 % of saturation.
    SRC-9's typical 40 degC is 2 K above it.
  - With the drier off-gas the absorber recovers 20 kg/h of acetic acid (3 g per kg of product), a
    tenth of the first version's; whether it is still worth its scrub water (0.12 kg per kg, which
    C-301 must boil off again) is open. It also keeps methyl acetate and xylene off the oxidiser.

Acetic acid balance per kg of product: 55.0 g in; 52.8 g oxidised or converted in the reactor (3.6 g
of methyl acetate form there), 0.9 g with the residue, 1.2 g with the wastewater, 0.1 g burnt in the
oxidiser. Methyl acetate: 2.8 g burnt in the oxidiser, 0.8 g to the
wastewater, 0.03 g to air.

## D-006 Purification (2026-12-23)

- **Slurry (M401).** 30 wt% isophthalic acid (SRC-3: 29.1 to 38.5; SRC-7: 35 %). Van 't Hoff through
  SRC-11's two solubilities (64 kJ/mol) extrapolates to 50.7 g per 100 g water at 494.65 K; the slurry
  holds 42.9, so all of it dissolves.
- **Preheat.** E-401 on the flash vapour, then a separate hot-oil heater E-403. Unlike
  terephthalic-acid-1, the script counts the heat of solution, because it is about a quarter of the
  heat the slurry takes up between drum and reactor.
- **Reactor (R401).** 494.65 K and 3135 kPa(a), the examples of SRC-3. 96 % of the
  3-carboxybenzaldehyde hydrogenated (ASSUMED), hydrogen about 3 times the need (ASSUMED).
- **Crystallisation (CR401).** Three flash stages to 373 K; the recovery of 99.29 % makes the mother
  liquor saturated (0.320 g per 100 g water, SRC-11). Splits of the impurities ASSUMED: 90 % of the
  remaining 3-carboxybenzaldehyde and 5 % of the m-toluic acid go with the cake.
- **Mother liquor (X401).** 25 % recycled (SRC-3's typical share). Product 21.8 ppm
  3-carboxybenzaldehyde against 21 to 24 ppm in SRC-3's example 2; the conversion was chosen with that
  example in view, so this is no independent test.

## D-007 Off-gas treatment (2026-12-23)

The line of SRC-9, which covers aromatic polycarboxylic acid oxidation in general, so
terephthalic-acid-1's arrangement applies: preheat to 613 K, adiabatic Pt/Pd oxidiser to 673 K (99 %
destruction, ASSUMED), expander to 120 kPa(a) on the air compressor's shaft, gas cooler, caustic
scrubber. Efficiencies 0.80 (compressor) and 0.82 (expander), ASSUMED, below the 0.82 and 0.85 of the
20 times larger para plant. The preheat is 3 K hotter than in the first version, because less acetic
acid reaches the oxidiser as fuel (D-005).

**Scrubber cooling, added 2026-12-24.** The expanded gas enters the scrubber step R103 at 385 K and
leaves at 323 K (ASSUMED), but the first version gave no duty for it and called the step adiabatic. The
cooler **E-106** now takes this heat to cooling water: 371.5 kW (Q19), of which the gas gives 369.7 kW,
the neutralisation of the HBr 1.4 kW (-142 kJ/mol, SRC-14) and the little water that condenses with
the blowdown 0.4 kW.

- *Arrangement.* An indirect gas cooler ahead of S-101. The gas is far above its dew point (S30 is at
  4 % of saturation), so nothing condenses in it.
- *What stays out (L-5).* The scrubber's liquor is aqueous and would evaporate into so dry a gas. Up to
  256 kg/h of water (0.04 kg per kg of product), if the gas leaves saturated, and the gas would then
  leave at about 294 K instead of 323 K. That water is not in the balance.
- *Rejected:* no cooler, the gas quenched by the liquor alone. It would save the 0.059 kWh of cooling
  water per kg but evaporate up to 683 kg/h of make-up water (0.11 kg per kg) and leave a wet plume at
  308 K. This is a real alternative for the next stage.
- *Not taken, open:* the same heat could warm the absorber's off-gas S20 from 311 to about 373 K, 12 K
  below the expanded gas, and free about 370 kW of the LP steam in E-103. It needs a large gas/gas
  exchanger; the concept rejects the heat, the higher figure for the cooling water.

## D-008 Comparison with the plant source and with terephthalic-acid-1 (2026-12-23)

Per t of product:

| | here | SRC-1, 50 kt/a plant | terephthalic-acid-1 (1000 kt/a) | why different from the p-isomer |
|---|---|---|---|---|
| xylene | 690 kg | 690 kg (tuned to it) | 655 kg | higher solubility loss, larger purge, burn (D-004) |
| acetic acid | 55.0 kg | 55 kg (tuned to it) | 39.0 kg | the plant source; more solvent per xylene, longer liquor inventory |
| hydrobromic acid 48 wt% | 1.71 kg | - | 0.91 kg | 20 % purge instead of 5 % |
| air | 3.90 t | - | 3.13 t | more burn, 4.0 instead of 3.0 mol% O2 left |
| demineralised water | 1.91 t | 2.5 t | 2.70 t | 25 % of the mother liquor recycled |
| wastewater | 2.085 t | 2.7 t | 2.79 t | as the water |
| organic load of the wastewater (as COD) | about 12.5 kg | 20 kg | - | computed from the dissolved acids and methyl acetate; washes and by-products not modelled |
| hydrogen | 0.047 kg | - | 0.265 kg | 600 instead of 3300 ppm carboxybenzaldehyde |
| electricity | 219 kWh | 5 kWh | 136 kWh | vacuum filter, more air, smaller machines |
| hot oil | 444 kWh | 0.70 t steam bought | 272 kWh | no pressure to preheat as far; the heat of solution is counted here |
| LP steam used | 3.17 GJ | - | 2.6 GJ | larger dehydration duty per t (more solvent through the still and dryer) |
| LP steam made | 9.28 GJ | - | 8.0 GJ | more burn |
| LP steam exported | 6.11 GJ | - | 5.4 GJ | |
| cooling water | 1699 kWh | - | 980 kWh | deeper cooling, larger column; 252 kWh are the air compressor's intercoolers and 59 kWh the scrubber's gas cooler, which the para entry leaves out (its intercoolers about 200 kWh/t by the same calculation) |
| fossil CO2 to air | 215 kg | - | 87.6 kg | 6 % instead of 1.7 % of the xylene burnt, an upper value (D-004) |
| residue | 8.7 kg | - | 3.1 kg | saturated mother liquor purged |

SRC-1's plant buys almost no power because, as is usual, a steam turbine on the reactor's steam can
drive the air compressor (our reading; the source does not say so). Here the steam is exported and the
motor bought: 6.1 GJ/t of LP steam would cover the motor's 140 kWh/t at 8 % conversion to shaft work.
Our water use is lower than the source's: a quarter of the mother liquor is recycled and no washing is
counted.

## D-009 Heat and power: every energy flow (2026-12-23)

Core's conversion-step duty of R101 on the condensed basis is 16.1 MW, 9.28 GJ/t. The plant's own LP
users take 5.5 MW (Q4, Q6, Q7, Q8, Q14); core writes the rest on Q1. Scripts/balance.py gives
everything else on constant condensed heat capacities and thermo's heats of vaporisation. C-301
boils up 1.3 times the n-propyl acetate/water heteroazeotrope's minimum (354.2 K, ASSUMED factor).
Drives beside pumps: 40 kWh/t in the oxidation, half of it SRC-1's vacuum filtration, and 30 kWh/t in
the purification, ASSUMED.

**Air compressor (K-101).** Three stages of equal pressure ratio with two intercoolers to 313 K. The
shaft power (W1 + P1, 2658 kW) leaves as the intercoolers' heat, 666.4 kW (Q16, E-104) and 910.1 kW
(Q17, E-105), and as the 1081 kW by which the air enters the reactor hotter than it was drawn in; there
is no aftercooler. The first version left the two duties out of the cooling water (added 2026-12-24).
The second is larger because its stage starts at 313 K, the first at 288 K. The air is dry in the
balance; the heat of condensing the intake's moisture is not counted.

**Temperature check of the LP steam users** (saturation 425.0 K): C-301's bottoms 391 K, the residue
still's evaporator 415 K, the two dryers 393 K, the off-gas preheat 413 K. What must be hotter is on hot
oil (623 K): Q9, Q12 and Q18.

| stream | kW | MJ/t | what |
|---|---|---|---|
| Q1 | 10600.5 | 6106 | LP steam exported (core, R101 net) |
| Q2 | 1048.9 | 604 | trim condensers (cooling water) |
| Q3 | 1692.3 | 975 | crude acid crystallisers' flash (cooling water) |
| Q4 | 3487.3 | 2009 | C-301 reboiler (own LP steam) |
| Q5 | 4591.9 | 2645 | C-301 condenser (cooling water) |
| Q6 | 574.3 | 331 | residue still, evaporator E-202 to 415 K (own LP steam) |
| Q18 | 2.7 | 2 | residue still, finisher E-203 to 453 K (hot oil) |
| Q7 | 435.3 | 251 | crude acid dryer (own LP steam) |
| Q8 | 611.5 | 352 | off-gas preheat to 413 K (own LP steam) |
| Q9 | 1227.6 | 707 | off-gas preheat to 613 K (hot oil) |
| W1 | 1779.1 | 1025 | expander to the air compressor |
| P1 | 878.7 | 506 | air compressor motor (2658 kW less W1) |
| Q16 | 666.4 | 384 | air compressor intercooler E-104 (cooling water) |
| Q17 | 910.1 | 524 | air compressor intercooler E-105 (cooling water) |
| Q19 | 371.5 | 214 | expanded off-gas cooler E-106 (cooling water) |
| P2 | 270.6 | 156 | pumps and drives, oxidation |
| P3 | 218.9 | 126 | pumps and drives, purification |
| Q11 | 1757.3 | 1012 | purification flash vapour to the slurry preheaters |
| Q12 | 1547.8 | 892 | final slurry heater (hot oil) |
| Q13 | 1337.2 | 770 | purification flash to cooling water |
| Q14 | 397.8 | 229 | product dryer (own LP steam) |
| Q15 | 750.3 | 432 | mother liquor to demineralised water (E-402) |

## D-010 Hazards and operability (2026-12-23)

- **Oxygen in the off-gas.** 4.0 mol% after the absorber, where the condensable fuel and the diluting
  vapour are gone and the oxygen is highest. The limiting oxygen concentration of acetic acid is
  9.6 vol% at 200 degC and 20 bara (SRC-12): a margin of 2.4 times. No value for m-xylene was read, and
  the figure for acetic acid comes from an abstract, so the margin must be confirmed with measured
  data for the mixture. The gas stays below the oxygen limit rather than below a fuel limit: with
  0.47 mol% CO, 0.03 % methyl acetate and traces of acetic acid it is also lean there (lower
  flammability limits in air 12.5, 3.1 and 4.0 vol%, PubChem's safety sections).
- **Air stoppage or m-xylene accumulation** and an oxygen trip on the off-gas analyser are the first
  safeguards to design; nothing is drawn yet.
- **Thermal.** 1349 kJ per mol of m-xylene, taken by boiling solvent; the air feed limits the rate.
- **Corrosion.** Hot acetic acid with bromide usually needs titanium, to be confirmed.
- **Toxic.** Methyl bromide and CO in the off-gas, destroyed in R-102; HBr scrubbed.
- **Dust** of the product in dryers and silos.

## D-011 Preliminary gate-to-gate LCI (2026-12-23)

`cheme assess lca --write` from the flowsheet; no values from licensed databases.

- **Linked** (lca/mappings.yaml): acetic acid, hydrobromic acid, hydrogen and caustic to their library
  producers; water, hot-oil heat, residue incineration, cobalt and manganese acetates and both
  catalysts to shared entries; electricity, cooling water and wastewater by the shared vocabulary.
- **Gap: m-xylene.** The largest input. btx-1 sells mixed xylenes and p-xylene-1 isomerises the
  m-xylene away; mapping either would be a guess, so it stays a reported gap. Any total for this
  product, and the isophthalic acid part of pet-1, is therefore incomplete.
- **m-Xylene to air** (1 mg/kg) is counted as the isomer-group flow Xylene, the shared entry `PX`;
  a shared entry for biosphere3's own m-Xylene flow is a follow-up.
- **Allocation:** exergy between the acid (20.43 MJ/kg) and the exported steam, 91.9 % and 8.1 %: the
  library's rule (ADR 0056). The acid's standard entropy is ESTIMATED from benzoic acid's.
  terephthalic-acid-1 still gives its steam nothing; only the unallocated figures of D-008 compare.
- **Emissions to air per kg, unallocated:** 215 g fossil CO2, 0.15 g CO, 5.5 mg methyl bromide, 28 mg
  methyl acetate, 1 mg acetic acid, 1 mg m-xylene, 31 mg hydrogen.
- **Catalysts:** cobalt from SRC-1; manganese by SRC-5's salt ratio (ASSUMED); Pd/C from SRC-7's
  space velocity with an ASSUMED life of one year; the oxidiser's monolith ASSUMED.

Consumer: `pet-1`, whose `feed:IPA` links `lca/dataset.yaml`, `product:PIA`, kg for kg.

Follow-ups, outside this change:
- a curated `physical-exergy` rule for this process in `lci/mappings.yaml`;
- the shared `isophthalic-acid` entry and its open-profile proxy (`isophthalic-acid-pta-proxy`, equal
  to terephthalic acid per kg) can be replaced by this dataset;
- a library producer of m-xylene;
- terephthalic-acid-1's steam allocation by ADR 0056;
- the same corrections in terephthalic-acid-1: its residue still also leaves at 453 K on LP steam
  (its Q6), its three-stage air compressor's intercoolers and its caustic scrubber's cooling (372 to
  323 K) are not in its cooling water, and its off-gas streams S8 and S20 hold 2.1 and 1.3 times the
  water that saturates them.

## D-012 Gates and maturity (2026-12-23)

The concept gate `layout-plot-plan` is marked `applies: false`: layout is out of scope of this case
(D-001), so no plot plan is planned, as in ethylene-glycol-1. The basic and detail gates stay open.
`maturity: concept` is the lowest value of the manifest and `validation.status: unreviewed`: no person
has reviewed this design.

## Limits

- **L-1: component splits.** Condensers, absorber, dehydration column, filters and dryers are splits
  with ASSUMED shares (the off-gas's water and acetic acid follow Raoult's law, D-005); core has no
  azeotropic column model. C-301 has no stage count or reflux. The library's minimum-reflux screen
  (`scripts/audit/minimum_reflux_screen.py`, Raoult) raises no below-minimum flag; it gives 2.69 for
  water over acetic acid **without** an entrainer, credibility low. C-301 returns
  the organic layer as reflux instead, so that number does not apply to it, and nothing here proves
  that its boil-up is enough.
- **L-2: no property package** of core or DWSIM covers the oxidation liquor or hot aqueous isophthalic
  acid. Neither DWSIM nor Aspen Plus was run.
- **L-3: no solid phase on a stream.** Solids are counted as liquid with their solid heat capacity; the
  heat of solution is counted in the purification only.
- **L-4: core passes no stream through a turbine step**; S27 is the script's copy of S26.
- **L-5: bromine** leaves the oxidiser as HBr only; the scrubber's circulation and the water it
  evaporates into the gas are not modelled (up to 0.04 kg per kg of product, D-007).
- **L-6: by-products** (benzoic and trimellitic acid, coloured fluorenones) and the catalyst metals are
  not components.

## Open inputs

- Where the 6 % of m-xylene goes that no source locates (off-gas or residue analysis of a plant).
- The limiting oxygen concentration of the reactor's vapour mixture at 473 K and 2000 kPa.
- The solubility of m-toluic acid with isophthalic acid in water, which sets the mother-liquor recycle.
- The catalyst's life and the recovery of cobalt and manganese from the residue.
- A quoted m-xylene grade and its impurities.
