# Manganese metal · defined brief for #1649

**Recommendation: model electrolytic manganese flake from oxide ore, without selenium.** The route is
reduction roast, sulfuric acid leach, liquor purification and a diaphragm cell with sulfur dioxide
as the additive. **The reduction roast is inside the boundary.** Electrolysis is the route that
reaches 99.7 % Mn, and its cell can be checked with Faraday's law against published cell data. The
thermal routes give 95 to 98 % metal [1, 2] and overlap with ferroalloys (#1077).

This P3 proposal (parents #306 and #174) reserves no process ID and claims no maturity, review or
design approval. Numbers marked [n] come from the source register at the end. ASSUMED marks our own
choices. Numbers without either mark are calculated on this page.

## Route comparison

| Route | Grade | What defines the grade | Decision |
|---|---|---|---|
| **Electrolytic**, from sulfate solution | 99.7 or 99.8 % Mn [1] | sulfur up to 0.10 or 0.03 %, carbon, phosphorus [1]; selenium at 0.02 to 0.05 % if it is the additive [2]; oxygen | **reference** |
| **Electrothermal (silicothermic)**, ore or slag reduced by silicon in silicomanganese | 95 or 96.5 % Mn [1] | silicon up to 1.8 or 0.8 %, carbon up to 0.20 or 0.10 %, phosphorus [1]; iron from the ore | alternative for alloying grades |
| **Aluminothermic**, MnO reduced by aluminium | not above 95 to 98 % Mn for thermal metal [2] | leftover aluminium, plus silicon and iron reduced from the ore | alternative; depends on `aluminium-1` |

The grades in [1] are from a 1990 standard whose stated validity ended in 1996. They show what
separates the products; a buyer's current specification is still needed.

**Silicothermic.** `2 MnO + Si -> 2 Mn + SiO2` needs 256 kg Si per tonne of Mn. The heat of reaction
does not cover the process heat, so the slag is reduced in an electric furnace [3]. Low silicon in
the metal needs a slag that is still rich in MnO [4], which then has to be used in making
silicomanganese. The model would therefore include a silicomanganese furnace that belongs to #1077.

**Aluminothermic.** `3 MnO + 2 Al -> 3 Mn + Al2O3` needs 327 kg Al per tonne of Mn. One published
balance uses about 33 % at an assumed 98 % recovery [5]. MnO2 must first be reduced to a lower oxide,
because it reacts violently with aluminium [3]. Starting from ordinary ore gives an alloy, not the
metal: one reported process made 70 to 84 % Mn with 13 to 16 % Fe, at 58 to 64 % metal yield [3].

**Additive in the electrolytic cell.** This is the choice that sets the environmental profile.

| | Sulfur dioxide (**reference**) | Selenium dioxide |
|---|---|---|
| Current efficiency | 65 % [6]; 65.0 to 66.6 % in tests [7]; at most 60 % without selenium according to [2] | 70 to 75 % [2]; 68 to 73 % in tests, with SO2 also present [7] |
| Dose | 0.1 to 1.0 g SO2 per litre of feed [7] | 1 to 2 kg of additive per tonne of Mn [2] |
| Consequence | more electricity; sulfur in the metal | selenium in metal, sludge and effluent |

South African production roasts pyrolusite in a rotary kiln and uses SO2. Chinese production mainly
leaches carbonate ore, which needs no roast [8].

## Basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of manganese flake at 99.7 % Mn, washed and dried, at the plant gate | grade Mn997 in [1] |
| Other 0.3 % of the flake | counted as oxygen | ASSUMED; it also holds S, C and H |
| Capacity | 10 kt/a | ASSUMED; same as #1629 |
| Operating hours | 8000 h/a, so 1.25 t/h | ASSUMED |
| Geography | European Union, imported oxide ore | ASSUMED; site and ore origin open |
| Ore, dry | 78 % MnO2 (49.3 % Mn), 2 % CaO, 20 % other solids | ASSUMED; MnO2 as in #1629 |
| Ore comparison | 50 to 52 % Mn, 6 to 12 % Fe, 5 to 9 % SiO2, 1 to 4 % Al2O3 | two ores in [9] |
| Reductant | solid carbon at the stoichiometric amount | ASSUMED; as in #1629 |
| Cell voltage | 5.5 V | [6] |
| Current efficiency | 65 % on deposited Mn | [6] |
| Cathode current density | 45 A/ft², or 484 A/m² | [6] |
| Cell feed | 35 g/L Mn, 130 g/L (NH4)2SO4 | within 34–36 and 125–145 [6] |
| Spent anolyte | 11 g/L Mn | within 10–12 [6] |
| Cell temperature | 35 °C | [7]; commercial range 35 to 45 °C [10] |
| SO2 in cell feed | 0.5 g/L | ASSUMED, within the range in [7] |

**Inside:** ore drying and grinding; reduction roast and oxygen-free cooling; leach with returned
anolyte; iron and heavy-metal removal; residue filtration and washing; diaphragm cells and
rectifier; cathode stripping, washing and drying; anode sludge collection; gas and mist treatment.

**Outside:** mining, making of acid, ammonium sulfate and SO2, residue landfill, further refining,
use. **Variants after the gate:** milling to powder and heating to drive out hydrogen. Neither is in
the reference, because no matched data were found and fine powder adds a dust hazard.

## Mass balance per tonne

```text
Roast     2 MnO2 + C             -> 2 MnO + CO2
Leach     MnO + H2SO4            -> MnSO4 + H2O
Gangue    CaO + H2SO4 + H2O      -> CaSO4·2H2O
Cathode   Mn2+ + 2 e-            -> Mn
          2 H+ + 2 e-            -> H2                   (side reaction)
Anode     2 H2O                  -> O2 + 4 H+ + 4 e-
          Mn2+ + 2 H2O           -> MnO2 + 4 H+ + 2 e-   (sludge)
          SO2 + 2 H2O            -> H2SO4 + 2 H+ + 2 e-
Net cell  2 MnSO4 + 2 H2O        -> 2 Mn + 2 H2SO4 + O2
```

Recoveries, all ASSUMED: 97 % reduction and 98 % leach extraction, as in #1629; 99 % of the deposit
reaches the product; MnO2 sludge takes manganese equal to 3 % of the deposit; filter cake holds 25 %
water; washing halves the strength of the liquor in the cake. Reported moisture of this residue
is 20 to 30 % [11]. Atomic weights are those of [12].

**Arithmetic, step by step:**

1. Product: 997 / 54.938 = 18.148 kmol Mn. Deposit: 18.148 / 0.99 = 18.331 kmol, or 1007.07 kg.
2. Sludge: 0.03 × 18.331 = 0.550 kmol Mn, or 47.8 kg MnO2.
3. Cell feed: (1007.07 + 30.21) kg Mn / (35 − 11) kg/m³ = **43.2 m³/t**.
4. Mn leached: 18.331 + 0.550 + 0.070 (lost in cake liquor) = 18.951 kmol.
5. Ore: 18.951 / (0.97 × 0.98) = 19.936 kmol MnO2; × 86.936 / 0.78 = **2222 kg/t**.
6. Charge: 2 × 18.331 / 0.65 = 56.403 kmol of electrons.
7. Hydrogen: (56.403 − 36.662) / 2 = 9.871 kmol, or 19.9 kg.
8. Oxygen: (56.403 − 1.100 − 0.675) / 4 = 13.657 kmol, or 437.0 kg; less 3 kg counted in the flake.

| In | kg/t | Out | kg/t |
|---|---:|---|---:|
| Dry ore | 2222.0 | Flake, 99.7 % Mn | 1000.0 |
| Carbon | 116.1 | CO2 from the roast | 425.5 |
| Sulfuric acid make-up, as 100 % | 51.5 | Cathode hydrogen | 19.9 |
| Sulfur dioxide | 21.6 | Anode oxygen | 434.0 |
| Ammonium sulfate make-up | 14.3 | Leach residue, dry solids | 660.3 |
| Net make-up water | 417.0 | Water in the cake | 220.1 |
| | | MnSO4 and (NH4)2SO4 in the cake | 24.9 |
| | | Anode sludge as MnO2 | 47.8 |
| | | Stripping and handling losses | 10.1 |
| **Total** | **2842.5** | **Total** | **2842.6** |

**Residual: 0.1 kg, below 0.01 %, from rounding the rows.** The unrounded script below closes to
0.00 kg. Make-up water comes from a hydrogen balance and oxygen from the charge balance, so the
total is a real check. Evaporation, wash water and combustion air are not in the table.

| Manganese | kg Mn/t |
|---|---:|
| In, ore | 1095.24 |
| Out, product | 997.00 |
| Out, stripping and handling losses | 10.07 |
| Out, anode sludge | 30.21 |
| Out, unreduced MnO2 in residue | 32.86 |
| Out, undissolved MnO in residue | 21.25 |
| Out, liquor in the cake | 3.85 |
| **Residual** | **0.00** |

Overall manganese recovery is 91.0 %.

### Spent-electrolyte recycle

The cell gives back almost all the acid that the leach uses.

- **Leach demand:** 1936 kg H2SO4/t, of which 1859 kg dissolves MnO and 78 kg goes to CaO.
- **Returned by the cell:** 1885 kg H2SO4/t. In 43.2 m³ that is 43.6 g/L, inside the 39 to 46 g/L
  measured in [6]. This is an independent check of the cell balance.
- **Also circulating:** 475 kg Mn and 5.6 t ammonium sulfate per tonne of flake.
- **Make-up of 52 kg acid is a floor.** Reported plants on carbonate ore use 0.8 to 2.2 t/t [13].
  Iron, magnesium and alumina that dissolve would all raise our figure.

The flow is set by the drop from 35 to 11 g/L Mn. Constant liquor volume through the loop is ASSUMED.
Magnesium, potassium and sodium build up and need a bleed that we cannot size without an ore assay.

### Ammonium sulfate make-up

Ammonium sulfate buffers the catholyte and keeps manganese in solution [7]. The cell reactions do not
consume it, so make-up equals losses. Only cake liquor is counted: 0.220 m³ × 0.5 × 130 kg/m³ =
**14.3 kg/t**, which equals 3.7 kg NH3. Reported ammonia use is 60 to 110 kg/t [13], or 233 to 427 kg
as ammonium sulfate. The gap has three likely causes: carbonate-ore plants make far more residue,
ammonia is also used to raise pH, and some is lost to air and bleed. **Treat 14 kg as a lower bound.**

### Leach residue

Our residue is 660 kg dry, or **905 kg wet, per tonne**: 444 kg gangue, 136 kg gypsum, 52 kg MnO2 and
27 kg MnO. A review gives 7 to 9 t/t for Chinese practice [11]. Carbonate ore at 16 to 19 % Mn needs
7.8 to 8.7 t of ore per tonne of metal [13], against 2.2 t here, which explains most of the
difference. Iron hydroxide and metal sulfide cakes are not resolved separately.

## Electricity

One tonne of deposited manganese at 100 % efficiency needs
2 × 96,485 × 10⁶ / (54.938 × 3600) = 975.7 kAh [14].

- **Per tonne deposited:** 975.7 × 5.5 / 0.65 = 8256 kWh DC.
- **Per tonne of flake:** 8256 × 1.00707 = **8314 kWh DC**.
- **At the rectifier inlet:** 8314 / 0.96 = **8661 kWh AC**, with 96 % rectifier efficiency ASSUMED.

| Case or source | kWh/t |
|---|---:|
| **This brief, DC, selenium-free** | **8314** |
| Same voltage at 70 % efficiency | 7720 |
| Same voltage at 60 % efficiency | 9007 |
| 5.0 V at 65 % efficiency | 7558 |
| Three published inventories, carbonate ore with SeO2, 99.7 % Mn [13] | 6800 to 7385 |
| Existing high-purity production, as described in a 2013 patent application [2] | about 10,000 |
| Laboratory cells [15] | 8670 and 9240 |

Our value is 13 to 22 % above the inventories with SeO2 and 17 % below the high-purity figure. That
order is what the lower current efficiency without selenium should give. The meter boundaries of the
published values are not stated, so the comparison is loose. Grinding, pumping, filters, cooling,
fans and dryer are not included, and neither is kiln fuel.

At 1.25 t/h the cells carry 1890 kA in total and need about 3900 m² of cathode area. Most of the
power leaves as heat, so cell cooling will be a main utility. We have not calculated it.

## Emissions

- **Anode oxygen:** 434 kg/t, carrying acid mist with Mn and ammonium sulfate.
- **Cathode hydrogen:** 19.9 kg/t, about 220 m³ at 0 °C and 1 atm. Vented and diluted in the
  reference (ASSUMED); no credit is taken.
- **Ammonia:** tests ran the catholyte at pH 8.8 to 9.0 and 35 °C [7], where part of the ammonium is
  free ammonia. No emission factor was found.
- **Selenium:** none in the reference. In the SeO2 variant, 1 to 2 kg of additive enters per tonne and
  0.02 to 0.05 % Se ends in the metal [2]. The rest goes to sludge, residue and effluent.
- **Sulfur dioxide:** up to 21.6 kg/t is dosed. We assume full oxidation at the anode; real cells will
  release some.
- **Roast:** 426 kg CO2/t from the reductant only, plus dust and fuel emissions not yet estimated.
- **Residue:** soluble manganese and ammonium can leach to water [11].

## Overlap with the library

- **Coverage.** [coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
  has no manganese metal entry. Its manganese use is limited to the potassium permanganate chain.
- **[Manganese sulfate brief (#1629)](1629-manganese-sulfate.md)** has the same ore, roast, leach and
  purification. Build that train once and hand over purified solution before evaporation. The metal
  needs two additions: ammonium sulfate in the loop and tighter removal of Ni, Co, Cu and Zn. The two
  liquors are therefore not interchangeable. Do not count the roast twice when the entries are linked.
- **[Battery-grade manganese dioxide brief (#1628)](1628-battery-grade-manganese-dioxide.md)** uses the
  same solution but deposits MnO2 at the anode and its balance has no ammonium sulfate.
- **[Chromium metal brief (#1472)](1472-chromium-metal.md)** has the same pair of routes and chose
  aluminothermy. Here the common product grade is electrolytic, so the choice differs.
- **[ferromolybdenum-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ferromolybdenum-1)**
  is the library's pattern for silicon and aluminium reduction in a crucible, for the thermal variants.
- **[silicon-metal-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1)**
  is the pattern for an electric furnace with tapping, casting and crushing.
- **[copper-sx-ew-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/copper-sx-ew-1)**
  is the nearest electrowinning entry, but has no diaphragm.
- **Feeds:** [sulfuric-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1)
  for acid make-up and
  [ammonium-sulfate-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonium-sulfate-1)
  for the electrolyte salt.
- **Issues not opened for this brief:** #783 (ore), #1077 (alloys) and #1112 (battery cathode
  materials). The splits above follow their descriptions in #1649; a maintainer should confirm them.

## Hazards

- **Hydrogen at the cathode, oxygen at the anode.** The diaphragm keeps the liquors apart. Open cells
  need ventilation that stays effective during a power or fan failure.
- **Manganese dust.** The EU indicative limits are 0.2 mg/m³ inhalable and 0.05 mg/m³ respirable, as
  Mn [16]. Stripping, crushing and packing are the exposure points. Fine metal powder can also ignite
  and explode, and releases hydrogen from acid.
- **Selenium.** Selenium compounds are toxic. The SeO2 variant needs closed handling, monitoring and
  selenium removal from effluent.
- **Purification.** Sulfide reagents release hydrogen sulfide if they meet acid. Keep them apart from
  the anolyte return.
- **Roast.** Carbon monoxide at the kiln seals; hot MnO burns back in air (see #1629).
- **Lead.** Anodes are lead with 1 % silver [6], so the sludge carries lead.
- **Hot metal, in the thermal variants.** Molten metal and slag must stay away from water. A charge
  with MnO2 and aluminium can react violently [3].

## Weakest numbers

1. **Cell voltage and efficiency.** Both come from one 48-hour example of 1953–56 with four cathodes.
   Its reported metal of 31 lb per cathode matches 65 % only if about 80 % of the plate area is wetted.
   No modern plant data were found.
2. **Acid and ammonium sulfate make-up.** Both are floors, far below reported use.
3. **Anode sludge at 3 % of the deposit.** ASSUMED without a source. It costs 30 kg Mn/t.
4. **Ore.** Iron, alumina, magnesium and heavy metals are not resolved.
5. **Roast energy.** No fuel figure was found, as in #1629.

## Open questions

- Which customer and grade: steel, aluminium alloying or chemicals? What limits apply to S, Se, O and H?
- Is there matched voltage, efficiency and electricity data from a selenium-free plant?
- What are the ore assay and the size of the magnesium and potassium bleed?
- How is hydrogen removed from the deposit, and at what temperature and energy use? A 1945 AIME paper
  on this topic was found but not read [17].
- Can the anode sludge return to the roast, or does its lead content rule that out?
- Is 10 kt/a a sensible size? No size benchmark was read in full.

## Simulation basis and next step

**Components:** MnO2, MnO, Mn, C, CO, CO2, CaO, CaSO4·2H2O, Fe2O3, Fe(OH)3, SiO2, H2SO4, MnSO4,
(NH4)2SO4, MgSO4, NH3, SO2, H2, O2, H2O. **Methods:** specified conversion for roast and leach;
Faraday's law with a stated efficiency for the cell; ideal gas for off-gas. An electrolyte model for
Mn–NH4–SO4–H2O is needed later for pH, ammonia release and double-salt solubility.

**Next deliverable:** a block flow diagram with a stream table at 1.25 t/h that closes Mn, S, N and
water. Use current efficiency and liquor bleed as the two sensitivities. A balanced PFD should wait
for an ore assay and one matched cell data set.

A person still has to accept this brief and confirm the grade, the selenium-free choice, the capacity
and the split with #1629. Project fields and child issues stay with the maintainers. No 3D work is
proposed.

<details>
<summary>Script for the balance and electricity</summary>

```python
Mn, O, H, S, C, N, Ca = 54.938, 15.999, 1.008, 32.06, 12.011, 14.007, 40.078
F = 96485
mno2, mno, h2o, so2 = Mn+2*O, Mn+O, 2*H+O, S+2*O
acid, mnso4 = 2*H+S+4*O, Mn+S+4*O
ams, cao = 2*N+8*H+S+4*O, Ca+O
gyp = cao+S+3*O+2*h2o
prod = 997/Mn                      # kmol Mn in 1 t flake
dep = prod/0.99                    # stripping and handling 99 %
slime = 0.03*dep                   # anode MnO2
V = (dep+slime)*Mn/(35-11)         # m3 cell feed
liq = 0.                           # m3 liquor held in cake
for _ in range(50):
    lost = liq*0.5*35/Mn           # Mn in cake liquor
    leached = dep+slime+lost
    ore = leached/(0.97*0.98)      # kmol MnO2
    tot = ore*mno2/0.78
    r_mno2, r_mno = ore*0.03, ore*0.97*0.02
    lime = tot*0.02/cao
    dry = tot*0.20+r_mno2*mno2+r_mno*mno+lime*gyp
    liq = dry/3/1000               # 25 % water in wet cake
c = ore*0.97/2                     # carbon and CO2
s2 = V*0.5/so2                     # SO2 dosed
al = liq*0.5*130/ams               # ammonium sulfate lost
need = leached+lime
back = dep+slime+s2                # acid formed in cell
make = need-back
Q = 2*dep/0.65                     # kmol electrons
h2 = (Q-2*dep)/2
o2 = (Q-2*slime-2*s2)/4
o2net = o2-3/(2*O)                 # 3 kg of flake counted as O
# hydrogen balance gives make-up water
wat = h2+lime*2+liq*1000/h2o-make  # kmol, H only (ammonium cancels)
IN = dict(ore=tot, carbon=c*C, acid=make*acid, SO2=s2*so2, AS=al*ams, water=wat*h2o)
OUT = dict(flake=1000, CO2=c*(C+2*O), H2=h2*2*H, O2=o2net*2*O, dry=dry,
  cakewater=liq*1000, cakeMnSO4=lost*mnso4, cakeAS=al*ams, slime=slime*mno2, fines=(dep-prod)*Mn)
for k in (IN, OUT):
    for a,b in k.items(): print(f"{a:10}{b:10.2f}")
    print("sum", round(sum(k.values()),2), "rounded", sum(round(x) for x in k.values()))
print("V",V,"dep",dep*Mn,"need",need*acid,"back",back*acid,back*acid/V,"g/L")
print("Mn in",ore*Mn,[x*Mn for x in (prod,dep-prod,slime,r_mno2,r_mno,lost)],"rec",prod/ore)
k=2*F/3600/Mn
print("kWh/V/t",k*1000,"ideal per t Mn",k*1000*5.5/.65,"dc/t flake",Q*F*5.5/3600,"ac",Q*F*5.5/3600/.96)
for v,e in((5.0,.65),(5.5,.60),(5.5,.70)): print(v, e, k*dep*Mn*v/e)
print("kA",1.25*Q*F/3600,"m2",1.25*Q*F/3.6/484)
print("current eq SO2 share",2*s2/Q,"slime",2*slime/Q)
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words. "Part" means the named sections only.
Patents show what was described or claimed, not current plant performance; no reuse licence was found
for their text, so nothing is copied.

| No. | Source | Read | Reuse |
|---|---|---|---|
| 1 | [GOST 6008-90](https://meganorm.ru/Data2/1/4294823/4294823259.htm), metallic and nitrided manganese, section 1.2 and Table 1, in Russian | part | no reuse licence found; grade limits as facts only |
| 2 | [CN 103451674 A](https://patents.google.com/patent/CN103451674A/en), selenium-free additive, Description: background and the comparison after the process steps; Chinese with machine translation | part | facts only |
| 3 | Coetsee and De Bruin (2025), *Reactions* 6, 40, [doi:10.3390/reactions6030040](https://doi.org/10.3390/reactions6030040), Introduction, pp. 1–2 | part | CC BY 4.0 |
| 4 | [US 1,480,267](https://patents.google.com/patent/US1480267A/en), manganese low in carbon and silicon, Description; machine-read text with errors | part | facts only |
| 5 | Safarian (2022), *Processes* 10, 27, [doi:10.3390/pr10010027](https://doi.org/10.3390/pr10010027), section 4.2.1. A calculated balance for a proposed process | part | CC BY 4.0 |
| 6 | [US 2,739,116](https://patents.google.com/patent/US2739116A/en), electrolytic manganese cell, col. 3, operating example, read from the scan | part | facts only |
| 7 | [US 4,149,944](https://patents.google.com/patent/US4149944A/en), manganese deposition, Description, Example and Table I | full | facts only |
| 8 | Larbi et al. (2024), *Waste* 2(3), [doi:10.3390/waste2030020](https://doi.org/10.3390/waste2030020), opening section on production | part | CC BY 4.0 |
| 9 | [US 5,932,086](https://patents.google.com/patent/US5932086A/en), process for making manganese, Description, Examples 1 and 6 | part | facts only |
| 10 | Li et al. (2025), *Recycling* 10, 26, [doi:10.3390/recycling10010026](https://doi.org/10.3390/recycling10010026), text on operating temperature | part | CC BY 4.0 |
| 11 | Yu et al. (2025), *Separations* 12, 180, [doi:10.3390/separations12070180](https://doi.org/10.3390/separations12070180), Introduction and residue description | part | CC BY 4.0 |
| 12 | IUPAC CIAAW, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), values for H, C, O, S and Mn as in #1629; N 14.007 and Ca 40.078 from general knowledge | not reopened | facts only |
| 13 | Winjobi and Kelly (2021), [Update of the Manganese pathway in GREET 2021](https://greet.anl.gov/files/mn_update_2021), Argonne National Laboratory, section 2.2, Table 1, pp. 5–6; Internet Archive copy. It restates three papers that we did not open | part | no licence statement seen; single values as facts |
| 14 | NIST, [CODATA Faraday constant](https://physics.nist.gov/cgi-bin/cuu/Value?f), rounded value as in #1628 | not reopened | facts only |
| 15 | Rodríguez Vigueras et al. (2025), *Metals* 15, 562, [article page](https://www.mdpi.com/2075-4701/15/5/562), text on Table 4 and conclusions | part | CC BY 4.0 |
| 16 | [Commission Directive (EU) 2017/164](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32017L0164), Annex, manganese entry, value as read for #1629 | not reopened | official text; facts only |
| 17 | Potter, Hayes and Lukens (1945), [Hydrogen content of electrolytic manganese and its removal](https://onemine.org/documents/hydrogen-content-of-electrolytic-manganese-and-its-removal), AIME | not read | pointer only; no value used |
| – | *Manganese and Manganese Alloys*, Ullmann's Encyclopedia of Industrial Chemistry, original edition, [doi:10.1002/14356007.a16_077](https://doi.org/10.1002/14356007.a16_077), Section 7, as given in #1649 | not read | pointer only; no value used |

**Tried without success:** a trade-press article on the South African producer and an RSC paper on
ammonia in this industry. Both returned a browser check instead of the text.
