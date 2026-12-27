# Sodium and potassium cyanate | design brief for #1589

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a simulated
balance or an inventory. ASSUMED marks a choice or estimate without a source. Figures marked * are our own calculations;
sections 4 and 5 show the main ones.

## 1. Selected case and overlap (checked 2026-12-27)

### D-001 One entry for both cyanates, sodium as the reference

Both salts come from the same reaction of an alkali carbonate with urea, so one entry `alkali-cyanates-1` holds them. The
reference product is **technical sodium cyanate**, because the library already makes both of its feeds. Potassium cyanate
and the purer sodium grade are variants (section 3). If a consumer needs its own dataset for potassium cyanate, it gets a
separate entry then.

### D-002 Reference route: urea on solid soda ash, below the melting point of the cyanate

Urea melts at about 135 °C (S1), while the sodium cyanate reaction mass needs more than 550 °C to fuse (S6). Well below that,
liquid urea reacts on solid soda ash and the product stays a powder. This route is selected because:

- S1 gives a run in a commercial mixer (771 kg* of soda ash), the largest sodium batch found.
- It reports no detectable cyanide, while the sodium melts of S4 contained 0.5-1.4 wt% sodium cyanide.
- It needs heat at about 150 °C, not at 550-650 °C, and no melt handling.

Its weak point is the coating: solid cyanate covers the soda ash and stops the reaction. S1 breaks the coating with water
between two urea additions. Whether producers do the same is unknown.

### Overlap

| Library item | Relation |
|---|---|
| `coverage.yaml` | Had no cyanate entry. This brief adds the unranked entry `alkali-cyanates` |
| `urea-1` | Supplier of urea; could also take back ammonia and carbon dioxide (D-004) |
| `soda-ash-1`, `soda-ash-trona-1` | Two suppliers of soda ash. The choice is left to the LCI background |
| `sodium-cyanide-1` | Different product. Oxidising cyanide to cyanate is an older route and is not selected |
| `cyanide-detoxification-1` | Forms cyanate in dilute wastewater as a step of destruction, not as a product |
| `potassium-hydroxide-1` | Design brief. Possible alkali for the potassium variant, directly or through potassium carbonate |

Potassium carbonate has no library process. No library process was found that buys a cyanate. The issues named in #1589
(#937, #1320, #936, #174, #306) were **not checked**: this work had no access to GitHub issues.

## 2. Source register

All accessed 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no
patent clearance is implied. Patents were read as Google Patents text, not checked on a scan.

| Id | Source | Read status | Used for |
|---|---|---|---|
| S1 | [US 4 000 249](https://patents.google.com/patent/US4000249A/en), 1976 | Description, Examples 1-3, claims | Reference route: ratios, temperature, water step, purity; urea melting point |
| S2 | [US 3 197 275](https://patents.google.com/patent/US3197275A/en), 1965 | Description and kettle example; text partly garbled | Preheated soda ash route, side products, urea losses |
| S3 | [CS 202 893 B1](https://patents.google.com/patent/CS202893B1/cs), 1979 | Czech text and machine translation | Continuous melt for both salts, dust and off-gas handling |
| S4 | [US 2 690 956](https://patents.google.com/patent/US2690956A/en), 1954 | Description, Examples I, II, IV; the table of Example III is garbled and not used | Sodium melt: residence time, cyanide, materials |
| S5 | [US 2 690 957](https://patents.google.com/patent/US2690957A/en), 1954 | Description, in part | Lowest melt temperature for potassium |
| S6 | [US 2 770 525](https://patents.google.com/patent/US2770525A/en), 1956 | Description, Examples 1-3 | Titanium vessel, low cyanide; fusion temperature of the sodium mass |
| S7 | [US 5 453 109](https://patents.google.com/patent/US5453109A/en), 1995 | Description, Examples 1-3 | Potassium melt at plant scale, ammonia recovery |
| S8 | [US 3 935 300](https://patents.google.com/patent/US3935300A/en), 1976 | Description, Tables 1-2 | Potassium hydroxide route |
| S9 | [US 4 495 107](https://patents.google.com/patent/US4495107A/en), 1985 | Description, in part | Overall equation R1, solvent route |
| S10 | [US 4 006 043](https://patents.google.com/patent/US4006043A/en), 1977 | Description, in part | Cyanide formation in cyanate melts, salt-bath use |
| S11 | Wagman et al., [NBS tables](https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf), J. Phys. Chem. Ref. Data 11, Suppl. 2, 1982 | Single values read on the scan | Formation enthalpies and heat capacities (section 5) |
| S12 | Johnson, [The Enthalpies of Combustion and Formation of Acetanilide and Urea](https://nvlpubs.nist.gov/nistpubs/jres/79A/jresv79An3p487_A1b.pdf), J. Res. Natl. Bur. Stand. 79A (3), 487-491, 1975 | Read in full, open PDF | Urea formation enthalpy (p. 487 and Table 4) |
| S13 | Molekula, sodium cyanate, product 90037223: [specification sheet](https://molekula.com/specification/90037223.pdf), v1, 6 October 2026, and [product page](https://molekula.com/product/sodium-cyanate) | Sheet read in full, page in part | One supplier's limits |
| - | Schalke, Cyanates, Inorganic Salts, Ullmann's Encyclopedia of Industrial Chemistry, 2006, [doi:10.1002/14356007.a08_157.pub2](https://doi.org/10.1002/14356007.a08_157.pub2) | Licensed, **not read here**; #1589 points to Sections 2-4, pp. 669-671 | Pointer only. No value, text or figure taken |

### Inconsistencies found in the sources

- **S2, kettle example.** It states 100 kg of urea, but the three feed rates and times add up to 90.2 kg*. Its yield is not used.
- **S3, Example 1.** 1.95 kg/h of potassium cyanate cannot come from 3.3 kg/h of the stated mixture, which could give at
  most 1.69 kg/h*. The numbers fit if 3.3 kg/h is the paste after the screw, which has already lost gas from about
  3.7 kg/h* of solids. This reading is ours.
- **S10, cyanide equation.** As printed it lacks one carbon and one oxygen. R5 below is our balanced form, with carbon monoxide.

## 3. Route comparison

| | A. Sodium, solid product (selected) | B. Sodium, melt (purer grade) | C. Potassium, melt |
|---|---|---|---|
| Temperature | 135-150 °C (S1); 150-350 °C with preheated soda ash (S2) | 525-575 °C preferred (S4); 620 °C (S3) | 370 °C (S7); 520 °C (S3); 650 °C (S6) |
| Urea per carbonate, mol/mol | 2.0-2.2 (S1); 1.7-1.8 (S2) | 2.3 (S4); 2.96* (S3) | 2.24* (S7); 2.97* (S3) |
| Time | Two urea additions of 4 h each (S1); 150 min of urea feed (S2) | About 3 min in the melt at 550 °C (S4) | 7 min at 650 °C (S6) |
| Cyanate in product | 84 % without, 91-92 % with the water step (S1, Example 3) | 92-96 % (S4); at least 90 % (S3) | 90 % or 98 % by urea ratio (S7); 99.5 % (S6) |
| Cyanide | Not detectable (S1) | 0.5-1.4 % in nickel (S4); traces in S3 | Traces to 20-40 ppm (S7); below 10 ppm (S6) |
| Vessel | Jacketed double-arm mixer (S1); iron kettle (S2) | Nickel; iron speeds up decomposition (S4). Titanium (S3; S6, with dicyandiamide instead of urea) | Fired stirred tank (S7); titanium (S3, S6) |
| Product form | Powder | Melt, to be solidified | Melt, flaked on a cooled roll and milled (S7) |

**Purer sodium grade.** #1589 describes a second, hotter melt step with more urea on the technical product. No open source for
that two-step sequence was found. Column B is the one-step melt, the closest open evidence. A second water and urea
treatment without melting reached 94.7-95.8 % (S1, Example 2).

**Potassium cyanate.** S7 is the best plant-scale evidence: 270 kg/h of urea and 278 kg/h of potassium carbonate at 370 °C give
about 321 kg/h* of product with 90 % cyanate. The urea use of 79 %* agrees with the 80 % stated. A higher urea ratio gives
98 % cyanate, but urea use falls to 68 % and cyanuric acid and other by-products appear.

**Not selected.** Potassium hydroxide with 1.9 mol of urea gave close to full yield on a laboratory scale (S8), but takes nearly twice the
urea per mole of cyanate. Reaction in dichlorobenzene (S9) adds a chlorinated solvent.

## 4. Chemistry and material balance

| Id | Reaction | Basis |
|---|---|---|
| R1 | Na2CO3 + 2 CO(NH2)2 -> 2 NaOCN + 2 NH3 + CO2 + H2O | S9, overall |
| R2a | Na2CO3 + 2 CO(NH2)2 -> NaO2C-NH-CO-NH2 + NaOCN + NH3 + H2O | Allophanate named in #1589; balanced by us |
| R2b | NaO2C-NH-CO-NH2 -> NaOCN + NH3 + CO2 | As R2a. R2a + R2b = R1 |
| R3 | CO(NH2)2 + H2O -> 2 NH3 + CO2 | Loss of excess urea |
| R4 | NaOCN + 2 H2O -> NaHCO3 + NH3 | Hydrolysis, a loss in the water step |
| R5 | 4 NaOCN -> Na2CO3 + 2 NaCN + CO + N2 | Cyanide formation at melt temperature, after S10 |

**Water leaves too.** #1589 names ammonia and carbon dioxide as off-gas. R1 also gives one mole of water per mole of
soda ash, which matters for the scrubber and for R4. R1 and R3 with one extra mole of urea add up to
Na2CO3 + 3 CO(NH2)2 -> 2 NaOCN + 4 NH3 + 2 CO2, without water. S3 works at almost this ratio (2.96*).
That the extra urea serves to remove the water is our inference.

**The allophanate step is not confirmed.** No open source for it was read. R2a and R2b show only that it can be balanced; they
carry no rate or yield. Urea also forms biuret, cyanuric acid and cyamelide when it is in excess (S2).

### D-003 Basis: 1 t of technical product, 90 wt% sodium cyanate

ASSUMED: 90 wt% cyanate, the rest counted as sodium carbonate; urea ratio 2.1 (preferred value of S1); all excess urea
follows R3; no cyanide, dust, R4 or moisture. Molar masses are those of `chemicals/chemicals.yaml`.

| kg per t of product | R1 only, pure product* | Proposed basis* |
|---|---|---|
| Soda ash in | 815.2 | 833.7 |
| Urea in | 923.8 | 992.0 |
| **Total in** | **1739.0** | **1825.7** |
| Product out | 1000.0 | 1000.0 (900 NaOCN + 100 Na2CO3) |
| Ammonia out | 262.0 | 326.9 |
| Carbon dioxide out | 338.5 | 422.3 |
| Water out | 138.6 | 76.5 |
| **Total out** | **1739.0** | **1825.7** |

Worked for the proposed basis: 900 / 65.007 = 13.845 kmol NaOCN needs 6.922 kmol of soda ash; 100 / 105.988 = 0.944 kmol
stays, so 7.866 kmol is fed (conversion 88.0 %). Urea is 2.1 x 7.866 = 16.518 kmol, of which 13.845 kmol reacts by R1
(83.8 %) and 2.674 kmol by R3. Ammonia is 13.845 + 2 x 2.674 = 19.19 kmol.

Check against S1, Example 3: with the water step 93.9 %* of the sodium found is cyanate, without it 88.0 %*, at a ratio of 2.13*. The
basis is therefore cautious on conversion. The analyses of S1 add up to only 93-96 %; the rest is not named, so the
10 % carbonate is a simplification. The water step adds about 0.19 kg* of water per kg of product to the off-gas, not in the table.

Proposed specification: sodium cyanate at least 90 wt% (ASSUMED); cyanide limit open. One supplier offers at least
97.0 %, with at most 3.0 % carbonate and 0.5 % moisture (S13), which this case does not meet.

**Capacity**: 2.5 kt/a in 8000 h, 312.5 kg/h (ASSUMED), close to the 321 kg/h* of S7. World demand was not read in an open
source. Location: generic, EU. S1's batch gives about 0.98 t* of product, and its urea additions alone take 8 h, so this rate would need at
least three* such mixers.

## 5. Heat requirement

Method: Hess's law with formation enthalpies at 298.15 K, all gases as ideal gas and water as vapour. Values in kJ/mol: NaOCN
-405.39, Na2CO3 -1130.68, KOCN -418.65, K2CO3 -1151.02, NH3 -46.11, CO2 -393.509, H2O(g) -241.818 (S11, pp. 2-317, 2-313, 2-342,
2-340, 2-64, 2-83, 2-38); urea(s) -333.39 ± 0.17 (S12).

| Item | Result* |
|---|---|
| R1, sodium | +259.1 kJ per mol Na2CO3, or 1.99 GJ/t NaOCN |
| R1, potassium | +253.0 kJ per mol K2CO3, or 1.56 GJ/t KOCN |
| R3 | +89.5 kJ per mol urea |
| Proposed basis, R1 + R3 at 298 K | 1.79 + 0.24 = 2.03 GJ/t product |
| Products and gases heated from 298 to 423 K | 0.31 GJ/t (constant 298 K heat capacities of S11) |
| **Reactor heat, proposed basis** | **about 2.3 GJ/t, 0.65 kWh/kg** |
| Evaporating the water of the S1 step | about 0.47 GJ/t more (2.44 MJ/kg, S11) |

This is a theoretical minimum, not a consumption: heat losses, the efficiency of the heat source, mixing power and any
reheating are missing. For the melts (B, C) the heat of fusion and the liquid heat capacity of the cyanates were not
found, so no total is given.

## 6. Boundary and off-gas

Inside: soda ash and urea receipt and dosing, reactor with heating, dust and off-gas treatment, cooling, milling if needed, packing.
Outside: production of soda ash and urea, uses of cyanate, further work-up of recovered ammonia.

### D-004 Off-gas: main open point

The off-gas carries 0.33 kg of ammonia per kg of product, about 102 kg/h* at the proposed capacity. It cannot be vented. The options:

| Option | Evidence | Consequence for a later inventory |
|---|---|---|
| Recover as an ammonium salt | Nitric acid (S3) or sulfuric acid (S4) | Fertiliser co-product; needs acid and an allocation rule |
| Recover with formaldehyde as hexamethylenetetramine | Operated in S7 after a hot dust scrubber | Second product and formaldehyde feed; urea carry-over spoils it |
| Return to a urea plant | Proposed in S4 | Only beside a plant such as `urea-1`; closes much of the nitrogen loop |
| Burn | S7 names it for gas too dirty to recover | No co-product; NOx control and support fuel needed |

**Provisional choice (ASSUMED): remove dust, then absorb the ammonia in sulfuric acid**, because it needs no neighbouring plant and the salt
has a market. A person has to confirm this. It decides the co-products, so no dataset should start before it is settled.
Absorption by R1 + R3 needs 0.94 t* of pure sulfuric acid and gives 1.27 t* of ammonium sulfate per t of cyanate: by mass, more by-product than product.

Dust comes first in every option. S1 warns of carbonate carried over when urea meets very hot soda ash, and S3 collects a
solid of cyanate and urea from the cooled gas. Carbon dioxide leaves the scrubber; it stems from soda ash and urea.

## 7. Unit outline

1. **Dosing**: soda ash and part of the urea (about 0.5 mol/mol, S1) charged cold, the rest by a metering screw.
2. **Reactor**: heated, stirred mixer with solids and gas outlet; urea to 1.5-1.7 mol/mol, water at 10-30 % of the mass,
   reheating, then the remaining urea (S1). For B and C: heated paste screw and melt reactor with overflow (S3).
3. **Off-gas**: dust separator or hot scrubber, then ammonia absorber (D-004). Lines must stay warm: ammonia and carbon dioxide form
   solid carbamate when cold, and urea sublimes.
4. **Finishing**: product cooler, sieve and mill, dry packing. For B and C: cooled roll or belt, flaking, milling.

Dry packing matters because moisture feeds R4. Reusable elsewhere: solids dosing, the ammonia absorber and the flaker.

**Hazards to review**: ammonia in the off-gas; cyanide in the melt grades, with hydrogen cyanide if such material meets acid;
isocyanic acid from overheated urea; hot melts in contact with water. Classification and exposure limits were not read.

## 8. Gaps

- **Residence time**: only the batch and small-scale values of section 3. No rate law for R1 or R5 was found.
- **Rheology**: the mixture melts, turns to paste and sets hard (S2, S4). No torque, viscosity or heat-transfer coefficient.
- **Specific energy**: no measured fuel, steam or power figure.
- **Property data**: a measured melting point of pure sodium cyanate (S6 gives only a lower limit for the reaction mass; S4
  reports a clear melt of urea and soda ash at about 525 °C); heat of fusion and liquid heat capacity of the cyanates;
  the cyanate-carbonate phase diagram.
- **Off-gas**: composition over the batch, isocyanic acid, dust load.
- **Product**: a cyanide limit from a buyer; the unnamed 4-7 % in S1.
- **Market**: open production figure and producer list.

## 9. Decisions and next deliverable

| Id | Decision | Status |
|---|---|---|
| D-001 | One entry for both cyanates; sodium is the reference | Proposed |
| D-002 | Urea on solid soda ash at 135-150 °C with a water step | Proposed |
| D-003 | 1 t of product at 90 wt%, urea ratio 2.1, 2.5 kt/a | Proposed, ASSUMED values |
| D-004 | Ammonia absorbed in sulfuric acid | **Open**, provisional |

**Next**, after a person accepts D-001 to D-004: a block flow diagram with this balance, including the water step and the absorber.
Then a Tier 1 inventory with ASSUMED utilities could follow. A balanced PFD needs the reactor data listed in section 8.
