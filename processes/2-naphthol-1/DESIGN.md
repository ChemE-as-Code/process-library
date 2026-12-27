# 2-Naphthol by sulfonation and caustic fusion | design brief for #1496

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a
balance of a plant or an inventory. Abbreviations: NSA naphthalene-2-sulfonic acid, NSS its sodium salt, 2-IPN
2-isopropylnaphthalene, HP its hydroperoxide, BON acid 3-hydroxy-2-naphthoic acid. ASSUMED marks a choice or
estimate without a source. Figures marked * are calculated in section 7.

## 1. Overlap check (2026-12-27)

No entry of `coverage.yaml`, no process folder and no registry chemical covered 2-naphthol, BON acid or naphthalene.
Rates are the committed ones of each folder; needs are the stoichiometric minimum of section 5 at 10 kt/a 2-naphthol.

| Library entry | Role | Rate in its files | Need or supply here |
|---|---|---|---|
| sulfuric-acid-1 | Supplier, 98.5 wt% acid | 1000 t/d | 6.8 kt/a, 2.0 % |
| oleum-1 | Not needed: the sources sulfonate with 96-98 % acid | 100 kt/a oleum | None |
| chlor-alkali-1 | Supplier, 50 wt% caustic soda | 14 104 kg/h NaOH, 113 kt/a at 8000 h/a | 5.5 kt/a NaOH, 4.9 % |
| (sodium sulfate) | Anhydrous salt added in the sulfonation, D-004 | No library process sells it; kraft-pulp-1 only buys it | 1.9 kt/a*, not a stoichiometric need: **a gap** |
| sodium-sulfite-1 | Makes the same salt from soda ash and sulfur | 8 kt/a, anhydrous | Co-product of 8.7 kt/a, 1.1 times that plant. Not the same grade: ours holds organics and sulfate |
| propylene-pdh-1 | Propene for the hydroperoxide variant | 480 kt/a | 2.9 kt/a, 0.6 %, variant only |
| acetone-1 | Same chemistry on cumene; also makes acetone | 126 kt/a acetone | 4.0 kt/a acetone, 3.2 % of it, variant only |
| acetone-ipa-1 | Also makes acetone | 50 kt/a | 8.1 % of it, variant only |
| coke-oven-1 | Makes crude coal tar, the raw material of naphthalene | 36.7 kg/t coke at 160 t/h: 5.9 t/h tar | No tar distillation in the library, so no link: **naphthalene is a gap** (#1098) |
| salicylic-acid-1 | Benzene-series Kolbe-Schmitt analogue of the BON acid step | 1000 t/a, batch | None, see D-002 |

**What carries over from salicylic-acid-1** to BON acid: neutralising with 50 wt% caustic, drying the salt almost free
of water before CO2 is let in, CO2 from carbon-capture-1, acidification with sulfuric acid, recovery of the free phenol, and a sodium
sulfate liquor. **What does not**: its one-stage 463 K carboxylation of a dry powder and its 88 % yield. With sodium 2-naphtholate the
sources need 523-543 K, and half of the naphthol comes back unreacted (section 3).

The issues #174, #306, #507, #853, #863, #1142 and #1209 named by #1496 were **not checked**: this work had no access to GitHub issues.

## 2. Source register

All read 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no
patent clearance is implied. Patents were read as Google Patents text, which is machine-read; the Chinese and
Romanian ones through machine translation. No figure was checked on a scan.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | OECD/UNEP SIDS report on 2-naphthol (2006), [PDF](https://hpvchemicals.oecd.org/ui/handler.axd?id=ae4e0d32-f651-4637-906c-47605d3671e5) | In part: identity, exposure, quantity (pp. 5-9, 31 of the file) | World volume, plant sizes, purity, releases, route in use |
| S2 | [CN 1557807 A](https://patents.google.com/patent/CN1557807A/en) | In part: description, results of the examples | Sulfonation with and without added sodium sulfate, naphthalene consumption, mother liquor |
| S3 | [US 2 760 992](https://patents.google.com/patent/US2760992A/en), Schoeffel and Barton (Sterling Drug), 1956 | In part: description, example | Isomer split, aqueous fusion, SO2 acidification |
| S4 | [CN 104193593 A](https://patents.google.com/patent/CN104193593A/en) | In part: description, Examples 1-2 | The **aqueous** (liquid-phase) fusion alternative; problems of the present dry fusion. Not a basis for the selected fusion |
| S5 | [RO 121263 B1](https://patents.google.com/patent/RO121263B1/en) | In part: description, Examples 1-3 | Fusion in mineral oil without isolating NSS |
| S6 | [CN 111573943 A](https://patents.google.com/patent/CN111573943A/en) | In part: background, first steps | Wastewater strength, salt recovery |
| S7 | [US 1 191 880](https://patents.google.com/patent/US1191880A/en), 1916 | In part: description | Reuse of the salt liquors between the steps |
| S8 | [US 6 107 527](https://patents.google.com/patent/US6107527A/en), Machowska et al., 2000 | In part: description, Example I | 2-IPN oxidation and cleavage |
| S9 | [US 4 288 646](https://patents.google.com/patent/US4288646A/en) | In part: description, two examples | Isomer split of the naphthalene alkylation |
| S10 | [US 2 850 548](https://patents.google.com/patent/US2850548A/en), 1958 | In part: opening, Examples 1-3 | 2-IPN purification by crystallisation |
| S11 | [US 4 239 913](https://patents.google.com/patent/US4239913A/en) | In part: description, Examples 1-4 | BON acid from the sodium salt |
| S12 | [EP 0 066 205 B1](https://patents.google.com/patent/EP0066205B1/en) | In part: background, example results | BON acid from the potassium salt; the older process |
| S13 | [US 1 648 839](https://patents.google.com/patent/US1648839A/en) | In full | BON acid under high CO2 pressure |
| S14 | ILO/WHO [ICSC 0719](https://inchem.org/documents/icsc/icsc/eics0719.htm), 2005 | In full | Properties and hazards of 2-naphthol |
| S15 | [CN 101781172 B](https://patents.google.com/patent/CN101781172B/zh) | In part: description, Examples 1-3 (Chinese text) | Molten-caustic fusion: temperature, time, vessel |
| S16 | [CN 104016835 B](https://patents.google.com/patent/CN104016835B/zh) | In part: description, Examples 1-3 (Chinese text) | Molten-caustic fusion: temperature, time |
| - | Ullmann's, Naphthalene Derivatives, [doi:10.1002/14356007.a17_009](https://doi.org/10.1002/14356007.a17_009) | **Not read here** (licensed); #1496 gives the locators: pp. 674-675, 677, 678-684 | Nothing: no value is taken from it |
| - | BREFs | None opened. No BREF chapter on 2-naphthol is known to us; not searched systematically | Nothing |

## 3. Route comparison

### 2-Naphthol

| | A. Sulfonation and caustic fusion | B. 2-IPN hydroperoxide (Hock type) |
|---|---|---|
| Steps | Sulfonation, steam hydrolysis of the 1-acid, neutralisation, fusion, acidification, distillation | Alkylation with isomerisation, purification of 2-IPN, oxidation, acid cleavage, separation of acetone and 2-naphthol |
| Conditions | Sulfonation 160-165 °C, 2.5-3 h, or about 5 h with sodium sulfate added (S2). Fusion **in molten caustic** at 320 °C, about 3 h (S15), or 320-340 °C, 2 h (S16); **in aqueous alkali** at about 320 °C, 2 h, in 32 % NaOH (S4), or 360 °C, 1 h, at up to about 2400 psi (S3) | Alkylation 150-250 °C over a solid superacid (S9). Oxidation 90 °C, 13 h, oxygen, aqueous emulsion; cleavage in boiling acetone with 1 % sulfuric acid (S8) |
| Selectivity | About 85 % 2-acid and 15 % 1-acid before steaming, which returns the 1-acid to naphthalene (S3) | 90 to 98 % 2-isomer in the isopropylnaphthalenes (S9); at 37-54 % yield in the two examples read, which use cumene and 2-chloropropane, not propene |
| Yield | 80 %* on naphthalene consumed (S2 Example 1, with sodium sulfate added); over 85 % claimed (S15, whose sulfonation is not steamed); 90-95 % claimed on naphthalene (S3, laboratory and pilot plant); 57 %* on naphthalene charged, 63 % as stated (S5 Example 1) | 51 %* on 2-IPN charged, 58 %* after a second oxidation with hydrogen peroxide (S8 Example I, 3 g scale). S8 also quotes 86 % after cleavage |
| Salt per t product | 874 kg Na2SO3*, more with excess acid or caustic, plus the 192 kg* of sodium sulfate added (D-004) | None in the main reactions |
| Organic co-product | None | 403 kg acetone* |
| Consumed reagents per t* | 680 kg H2SO4, 555 kg NaOH | 292 kg propene, 222 kg O2 |
| Industrial evidence | The route S1 describes; S2 and S4 describe it as present industrial practice | S8 (background) says low conversion, at most 30 % HP, kept the older version from industrial use. **No open source read confirms a running plant** |
| Main hazard | Molten caustic at 320 °C, SO2 | Organic hydroperoxide |

### BON acid (Kolbe-Schmitt)

| Variant | Conditions | Yield |
|---|---|---|
| Sodium salt, solid with gas (older) | More than 30 h, repeated carboxylation and naphthol removal (S12) | At most 36 % on the salt (S12) |
| Sodium salt, high pressure | 225-235 °C, at least 500 psi CO2 (S13) | No figure stated |
| Sodium salt in light oil with free 2-naphthol | 260 °C, 3 h, 3 kg/cm² gauge (S11 Example 1); continuous at 270 °C, 4.5 h (Example 3) | 43-45 % on the salt; 85 % on 2-naphthol consumed; 95 % of the rest recovered |
| Potassium salt with free 2-naphthol | At least 180 °C (S12) | 70-86 % on the salt |

Water in the salt lowers the yield (S11). With sodium the yield on the salt stays below 50 % (S12): the product takes up a second sodium and
frees one 2-naphthol for each acid formed (K2 in section 5).

### D-001 Route: A, sulfonation and caustic fusion

- It is the route in use according to S1, and the only one for which a kilogram-scale balance with naphthalene and acid use was read (S2, a patent example in
  industrial equipment, not plant statistics).
- B has only gram-scale oxidation data here, needs a 2-IPN free of the 1-isomer (S8: 10 % 1-isomer limits the HP to about 20 %) and no
  open source read gives its alkylation and purification balance.
- Price of A: the sulfite and sulfate liquor. B avoids it and earns an acetone credit, so B stays a named variant in `coverage.yaml`.

Revisit B if an open pilot or plant balance is found.

### D-002 BON acid is deferred

The boundary ends at 2-naphthol. BON acid is a **deferred variant**, to become a separate entry with 2-naphthol as its feed:
it has its own pressure reactor, solvent and naphthol recycle; its reactor data do not depend on how 2-naphthol was made;
and 2-naphthol is itself sold. Naphthol AS arylamides are outside both.
Section 5 gives its minimum demand so that the later entry can be sized.

### D-003 The sulfur dioxide loop

NSA is neutralised with the plant's own sulfite liquor, and the SO2 set free acidifies the diluted melt (S2, S3). By stoichiometry
the loop closes: neutralisation releases half a mole of SO2 per mole and acidification takes half a mole (section 5). It saves
one mole of NaOH and half a mole of H2SO4 per mole of product against neutralising with caustic and acidifying with sulfuric acid.

### D-004 Sulfonation with added sodium sulfate, as in S2 Example 1

The design yield comes from S2 Example 1, and that example adds **201 kg of anhydrous sodium sulfate** to 1211 kg of naphthalene: 0.15 mol/mol,
192 kg per t of product*. S2 says the salt turns sulfonic acid back into free sulfuric acid, so that more naphthalene is sulfonated with less acid.
The yield may not be used without it, so the addition is **part of the selected basis**.

- **Source: purchased**, 1.9 kt/a at 10 kt/a 2-naphthol. S2 does not say where its salt comes from. No library process sells it, so it is a gap.
- **No recycle is credited.** The plant does make sulfate from its free acid, but it leaves dissolved in the mother liquor with NSS and sulfite. To return it,
  the salt would have to be crystallised, freed of organics and dried to the anhydrous form, which is outside the boundary. No source read shows the yield with recycled salt (open point 11).
- **Fate:** it is not consumed. All 192 kg/t leaves in the neutralisation mother liquor, on top of the sulfate from free acid (section 5).
- **Without the salt**, S2's older practice needs 1.08 instead of 0.93 mol of acid per mol naphthalene and loses 13.5 % instead of 9.9 % of the NSS. Naphthalene
  is then about 1.15 kg/kg and the yield about 77 %*. This is the fallback if the added salt is rejected.
- **ASSUMED:** that the 80 % also holds for our plant. S2 gives its fusion only by name, without conditions, and ours are taken from S15 (D-005).
  It is one patent example, not a plant average.

### D-005 Fusion in molten caustic at atmospheric pressure

| | Selected: molten caustic | Alternative: aqueous alkali |
|---|---|---|
| Medium | 50 wt% NaOH dehydrated at 300 °C, then NSS added (S15); NSS with about 15 % water added to molten NaOH (S16) | NSS in 32 % NaOH (S4) or in about 35 % NaOH before the acid mass is added* (S3) |
| Temperature and time | 320 °C, about 3 h (S15 Example 1); 320-340 °C, 2 h (S16) | About 320 °C, 2 h (S4); 360 °C, 1 h (S3) |
| Pressure | Not stated in S15 or S16; the water boils off, so atmospheric is **ASSUMED** | Up to about 2400 psi (S3). S4 does not state it; keeping dilute caustic liquid at 320 °C takes a pressure vessel (judgement) |
| Known drawback | Coking of the melt, water boiled off | High-pressure caustic vessel |

S4 itself contrasts its aqueous fusion with the dry fusion of the traditional process. Its temperature and time therefore **do not transfer** and are not used here.
The basis is S15 Example 1: 320 °C and about 3 h, the longer of the two molten-caustic times. S15 feeds an NSS from an unsteamed sulfonation that still holds the 1-isomer; that the same
time suits our steamed and washed NSS is **ASSUMED**. S15 and S16 state no caustic charge, so the caustic excess of the melt is **unknown**.

## 4. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 10 kt/a 2-naphthol, 8000 h/a: 1.25 t/h | ASSUMED. S1: one Italian plant of 20 kt/a; 7 Indian plants of 10 kt/a together; world production 60 kt/a (2001) |
| Operation | Batch sulfonation and fusion, continuous distillation | ASSUMED; S2 describes a 2 m³ sulfonation vessel for a plant of about 1 kt/a, so 10 kt/a needs several or larger ones |
| Geography | Generic site, Europe | ASSUMED |
| Naphthalene | Refined, molten, 115-120 °C, 100 kPa(a) | State S2; pressure ASSUMED. Limits for sulfur and methylnaphthalenes **unknown** |
| Sulfuric acid | 98 wt%, liquid, ambient. 0.93 mol per mol naphthalene charged* | S2 Example 1. sulfuric-acid-1 sells 98.5 wt% |
| Sodium sulfate | Anhydrous solid, preheated to 165 °C; 0.15 mol per mol naphthalene charged, 192 kg/t* | S2 Example 1. Purchased, D-004 |
| Caustic soda | 50 wt%, liquid, ambient; dehydrated on site at 300 °C to the melt. Excess **unknown** | chlor-alkali-1; S15 |
| Sulfonation | 163 °C, atmospheric. Acid added in 45 min, 2 h hold, sodium sulfate added over 1.5 h, 45 min hold: 5 h together. Then steam hydrolysis and naphthalene stripping with recycle | S2 Example 1 |
| Neutralisation | Sodium sulfite solution, at least 14 wt%, 85-95 °C, slight vacuum | S2 |
| Fusion | Molten caustic, 320 °C, about 3 h, atmospheric | S15 Example 1; transfer to our NSS and pressure ASSUMED (D-005) |
| Acidification | SO2 to about pH 7, product melted at 90-97 °C and separated | S3 |
| Finishing | Vacuum distillation at 12-13 mmHg (1.6-1.7 kPa(a)), then flaking | S5; flaking S4 |
| Product | At least 99 wt% 2-naphthol, melting point 121-122 °C, flakes, ambient | S1, S14. Limits for 1-naphthol, water and ash **unknown** |
| Design yield | 80 % on naphthalene consumed | **ASSUMED** to carry over from S2 Example 1*, only with the sodium sulfate addition (D-004) |

**Effluents at the boundary**: sulfite and sulfate liquor; neutralisation mother liquor; naphthalene and SO2 vents; distillation residue (tar); water vapour
from drying the salt and the melt; flue gas of the fusion heater.

**Boundary**, gate to gate. Inside: melting naphthalene, all reactions, naphthalene recycle, the SO2 and sulfite loop, filtration and drying of
NSS, caustic concentration, dilution, 2-naphthol separation, distillation, flaking, vent scrubbing. Outside:
making the feeds and utilities, refining naphthalene, working up the liquors to saleable salts, wastewater treatment, burning the tar,
storage beyond the day tank, transport, BON acid.

## 5. Process outline and theoretical minimum

1. **Sulfonation.** Acid is added to molten naphthalene; mostly the 2-acid forms. Anhydrous sodium sulfate is then added to use the acid further (D-004).
2. **Hydrolysis and stripping.** Steam splits the 1-acid back to naphthalene, which is blown out and recycled.
3. **Neutralisation.** Sulfite liquor turns NSA into NSS. SO2 leaves as gas. NSS crystallises on cooling and is filtered and washed;
   the added sodium sulfate leaves with the mother liquor.
4. **Fusion.** Caustic soda is dehydrated to a melt; NSS is added and gives sodium 2-naphtholate and sodium sulfite.
5. **Dilution and acidification.** The melt is taken up in water; the SO2 of step 3 frees 2-naphthol and forms more sulfite.
6. **Separation and finishing.** Molten crude is separated, washed, dried, distilled under vacuum and flaked. Part of the sulfite liquor
   returns to step 3, the rest leaves.

Main reactions of route A:

- R1: C10H8 + H2SO4 → C10H7SO3H + H2O
- R2: C10H7SO3H + ½ Na2SO3 → C10H7SO3Na + ½ SO2 + ½ H2O
- R3: C10H7SO3Na + 2 NaOH → C10H7ONa + Na2SO3 + H2O
- R4: C10H7ONa + ½ SO2 + ½ H2O → C10H7OH + ½ Na2SO3
- **Net A**: C10H8 + H2SO4 + 2 NaOH → C10H7OH + Na2SO3 + 2 H2O (C 10, H 12, O 6, S 1, Na 2 on each side)
- Free acid: H2SO4 + Na2SO3 → Na2SO4 + SO2 + H2O. This is where the sulfate comes from.
- Added sodium sulfate: C10H7SO3H + Na2SO4 → C10H7SO3Na + NaHSO4, which sets acid free for R1. After neutralisation (2 NaHSO4 + Na2SO3 → 2 Na2SO4 + SO2 + H2O) it is
  sulfate again, so it cancels in Net A and is not in the table below.
- Net A without the SO2 loop (NaOH for R2, H2SO4 for R4): C10H8 + 1½ H2SO4 + 3 NaOH → C10H7OH + Na2SO3 + ½ Na2SO4 + 3 H2O

Route B: C10H8 + C3H6 → C13H14 (2-IPN); C13H14 + O2 → C13H14O2 (HP); C13H14O2 → C10H7OH + C3H6O. **Net B**: C10H8 + C3H6 + O2 → C10H7OH + C3H6O
(C 13, H 14, O 2 on each side).

BON acid from 2-naphthol:

- K1: C10H7OH + NaOH → C10H7ONa + H2O
- K2: 2 C10H7ONa + CO2 → C11H6O3Na2 + C10H7OH
- K3: C11H6O3Na2 + H2SO4 → C11H8O3 + Na2SO4
- **Net, all freed naphthol recycled**: C10H7OH + 2 NaOH + CO2 + H2SO4 → C11H8O3 + Na2SO4 + 2 H2O

**Theoretical minimum per t 2-naphthol, not a plant consumption.** Complete conversion, no side reactions, no losses, no excess. Molar masses
from the IUPAC 2021 atomic weights (g/mol): 2-naphthol 144.173, naphthalene 128.174, H2SO4 98.072, NaOH 39.997, Na2SO3
126.037, Na2SO4 142.036, H2O 18.015, propene 42.081, O2 31.998, acetone 58.080. Each mass is mol × M / 144.173 × 1000, for example
naphthalene 128.174 / 144.173 = 0.8890.

| kg/t | **A, selected, SO2 loop** | A without the loop | B |
|---|---|---|---|
| **In:** naphthalene | 1 mol: 889.0 | 1 mol: 889.0 | 1 mol: 889.0 |
| H2SO4 (100 %) | 1 mol: 680.2 | 1.5 mol: 1020.4 | - |
| NaOH (100 %) | 2 mol: 554.8 | 3 mol: 832.3 | - |
| Propene | - | - | 1 mol: 291.9 |
| O2 | - | - | 1 mol: 221.9 |
| **Sum in** | **2124.1** | **2741.7** | **1402.8** |
| **Out:** 2-naphthol | 1000.0 | 1000.0 | 1000.0 |
| Na2SO3 | 1 mol: 874.2 | 1 mol: 874.2 | - |
| Na2SO4 | - | 0.5 mol: 492.6 | - |
| H2O | 2 mol: 249.9 | 3 mol: 374.9 | - |
| Acetone | - | - | 1 mol: 402.8 |
| **Sum out** | **2124.1** | **2741.7** | **1402.8** |

At 10 kt/a, route A needs at least 8.9 kt/a naphthalene, 6.8 kt/a H2SO4 and 5.5 kt/a NaOH, and gives 8.7 kt/a Na2SO3 (1.1 t/h).

**Effect of free acid.** With 0.2 mol of unreacted H2SO4 per mol of product (ASSUMED, for illustration), 0.2 mol of sulfite turns into sulfate: Na2SO3 falls to 699 kg/t,
Na2SO4 rises to 197 kg/t, and 89 kg/t of SO2 is left over and must be absorbed or scrubbed.

**Effect of the added sodium sulfate** (D-004). 192 kg/t enters and 192 kg/t leaves, 1.9 kt/a. With the free acid above, the liquors then carry 197 + 192 = 389 kg/t Na2SO4.

**Against the sources**, per t 2-naphthol:

| | Minimum | S2 Example 1* | S4 Example 1 | S3 example* |
|---|---|---|---|---|
| Naphthalene | 889 | 1100 net, 1158 charged | Not usable, see section 7 | Starts from NSA |
| H2SO4 (100 %) | 680 | 823 | Not stated | - |
| NaOH (100 %) | 555 | Not stated in the part read | 793, aqueous fusion only | 1180, neutralisation with caustic; acidified with 320 kg SO2 |
| Na2SO4 added | 0 | 192 | Not stated | 0 |

**BON acid, per t:** 766 kg 2-naphthol, 425 kg NaOH, 234 kg CO2, 521 kg H2SO4; 755 kg Na2SO4 and 191 kg water out (sum 1946 kg on each side; BON acid 188.182
g/mol, CO2 44.009). At the 85 % of S11 the 2-naphthol demand is 901 kg.

## 6. Links, utilities and wastes

| Stream | Link or treatment | State of knowledge |
|---|---|---|
| Naphthalene | **None in the library** (#1098) | 11.0 kt/a at the design yield |
| Sulfuric acid | sulfuric-acid-1 | At least 6.8 kt/a; 8.2 kt/a on the selected basis (S2 Example 1) |
| Sodium sulfate | **None in the library**, purchased | 1.9 kt/a, D-004 |
| Caustic soda | chlor-alkali-1 | At least 5.5 kt/a NaOH; the excess of the melt is unknown |
| Sulfite liquor | Candidates: pulping or other users of sulfite, oxidation to sulfate, recovery as solid salt | S4 warns that the organics in it cause pollution where it is reused. No open specification or price was read |
| Neutralisation mother liquor | Evaporation and salt recovery, or treatment | S2: about 3 t per t of NSS in the older practice, 1.5-2.0 t with sodium sulfate added in the sulfonation. It carries most of the lost NSS: 13.5 % lost, 8-11 % improved. On our basis (Example 1) 1.78 t/t and 9.9 %, with all the added sulfate |
| Wastewater | utility-wwtp only after pretreatment | S6: COD 30-40 g/L, pH 6 or lower, with NSS, sulfate and sulfite. NSS resists ordinary treatment (judgement) |
| 2-Naphthol releases | - | S1: 400 t/a to the treatment plant and 1.7 t/a to air at one Italian site that makes and processes it |
| Tar and coke | Incineration | S4: coking in dry fusion goes to waste disposal. Amount **unknown** |

Reusable operations: SO2 absorption in sodium sulfite liquor (sodium-sulfite-1), caustic evaporation (chlor-alkali-1), batch recipe format (salicylic-acid-1).

Utilities needed: heat at 320 °C for the fusion and at 300 °C to dehydrate the caustic (fired or molten salt, steam is too cold), steam for the sulfonation, hydrolysis, drying and
distillation, cooling water, vacuum, power, nitrogen. **No open figure for any consumption was found**, so none is given.

Materials: S15 uses a stirred vessel of cast iron or zinc steel for the fusion. No other material is named in the sources read. Hot concentrated caustic and dilute sulfuric acid need separate choices.

## 7. Derived numbers

- **S2, older practice**: acid 972 × 0.98 / 98.072 = 9.71 kmol on 1153 / 128.174 = 9.00 kmol naphthalene: 1.08. Mother liquor 4948 kg per
  2185 × 0.75 = 1639 kg dry NSS: 3.0 t/t.
- **S2 Example 1**: 1211 kg naphthalene in, 60 kg recovered, 1046 kg of 99 % product. Naphthalene net 1151 / 1046 = 1.100, charged 1211 / 1046 = 1.158 kg/kg.
  Yield (1046 × 0.99 / 144.173) / (1151 / 128.174) = 80.0 %. Acid 878 × 0.98 / 1046 = 0.823 kg/kg; 8.77 / 9.45 = 0.93 mol/mol.
  Sodium sulfate 201 / 142.036 = 1.415 kmol: 0.15 mol/mol naphthalene charged; 201 / 1046 = 0.192 kg/kg. Time 0.75 + 2 + 1.5 + 0.75 = 5 h.
- **S2 without the salt**: the older practice gives NSS only, 1639 / 230.213 = 7.12 kmol from (1153 − 155) / 128.174 = 7.79 kmol naphthalene. The later steps
  are taken from Example 2 (its water content is legible): 1020 × 0.99 / 144.173 = 7.00 kmol from 2582 × 0.75 × 0.995 / 230.213 = 8.37 kmol NSS, 83.7 %. Product 5.96 kmol, 867 kg of 99 %:
  998 / 867 = 1.15 kg/kg, yield 5.96 / 7.79 = 77 %. S2 also states a saving of more than 50 kg/t to below 1.1, which agrees.
- **S3 example**: 261 g of sulfonation mass with 63 % NSA hold 0.790 mol. 100 g product is 0.694 mol: **87.8 %, not the 91.5 % the patent states**.
  The reason is not known. NaOH 236 × 0.5 = 118 g, 2.95 mol. After neutralising NSA and 0.205 mol H2SO4, 1.75 mol are left, 2.2 mol per mol NSS. SO2 for R4 and
  the leftover caustic: about (0.79 + 0.17) / 2 = 0.48 mol against 0.50 mol used, which agrees.
  **The salts do not close**: 1.49 mol of sulfur go in, but the reported 76 g Na2SO3, 36 g Na2SO4 and 3.2 g NSS hold only 0.87 mol. Its sulfite figure is not used.
- **S3 caustic strength**: 118 g NaOH in 236 + 101 = 337 g: 35 %, before the sulfonation mass is added.
- **S4 Example 1** (aqueous fusion): 3000 kg of 32 % caustic for 1210 kg product: 0.793 kg/kg. Its yield of 91.18 % would need 1180 kg naphthalene, but 1420 "parts" are
  charged. If parts are kg, the yield on the charge is 75.8 %; recovered naphthalene may explain it. Not used for the yield.
- **S5 Example 1**: 51.1 kg distillate from 80 kg naphthalene: 0.354 / 0.624 kmol = 56.8 %. The patent states about 63 %, without its basis.
- **S8 Example I**: 3 g with 90.2 % 2-IPN is 15.9 mmol; 1.18 g product is 8.18 mmol: 51 %. With the further 0.16 g: 58 %.
- **S11 Example 1**: 81.2 g BON acid is 0.431 mol on 0.999 mol salt: 43.2 %. On 2-naphthol consumed, 0.431 / (1.998 − 1.490) = 85 %. Both agree with the patent.
- **Supplier shares** at 8000 h/a: acid 6.80 / 333.3 kt/a; NaOH 5.55 / 112.8; propene 2.92 / 480; acetone 4.03 / 126 and 4.03 / 50.

## 8. Hazards to carry forward

| Hazard | Evidence | Consequence for the design |
|---|---|---|
| **Molten caustic soda** at 320 °C | S15, S16 | Water added to it flashes and spatters: control moisture in NSS and the dilution step (judgement). Splash protection |
| **Foaming and coking** of the melt | S5, S4 | Slow dosing, agitation, uniform heating |
| **Sulfur dioxide** | Formed in R2, used in R4; S4 names it as the main danger of the present process | Closed transfer, caustic scrubber, detection. The two steps must run in step or need a buffer |
| **Exothermic sulfonation** | No heat of reaction read | Dose acid slowly (S2: 40-50 min); calorimetry needed |
| **Naphthalene** | Solidifies at about 80 °C (NIST WebBook: 353 K); sublimes | Traced lines, vents that can block |
| **2-Naphthol dust** | Dust explosion possible; flash point 153 °C, autoignition 550 °C (S14) | Closed flaking and bagging, no ignition sources |
| **2-Naphthol toxicity** | Severely irritates eyes, may sensitise skin, very toxic to aquatic life (S14) | Closed handling, no release to drains |
| **Hydroperoxide** (route B only) | S8 makes a layer with 54 % HP | Reason for a separate hazard study if B is taken up |

## 9. Property and model gaps

Components: naphthalene, NSA, NSS, naphthalene-1-sulfonic acid, 2-naphthol, sodium 2-naphtholate, H2SO4, NaOH, Na2SO3, Na2SO4, SO2, water.
Missing from open sources so far:

- rate and equilibrium of the sulfonation and of the isomerisation and hydrolysis of the 1-acid;
- fusion kinetics, melt viscosity and the solubility of NSS in caustic;
- heats of R1 to R4;
- solubility of NSS in sulfite and sulfate solutions, which sets the mother liquor loss;
- vapour pressure of 2-naphthol with 1-naphthol at 1-2 kPa.

Method proposal (ASSUMED, unqualified): specified conversions and splits for the reactors and filters, ideal or NRTL for the organic distillation.

**Benchmarks**: naphthalene consumption of S2 (1.10-1.16 kg/kg) and the mother liquor ratio. Used as a design basis they are not independent validation.
No open plant balance, energy figure or LCI dataset was found.

## 10. Open points

1. Accept or change capacity, geography, route, the sodium sulfate addition (D-004) and the deferral of BON acid.
2. A naphthalene supplier (#1098) and its sulfur limit.
3. An outlet for 8.7 kt/a of sulfite with organics, or its oxidation and disposal.
4. A second open source for the overall yield, which ranges from 57 to 95 %, and the caustic charge and excess of the molten fusion.
5. The missing sulfur in the S3 example and the units of S4 Example 1, on the original documents.
6. Fuel, steam and power use, amount of tar.
7. Heat of reaction and fusion kinetics.
8. Product limits for 1-naphthol, ash and water from a buyer.
9. Whether a hydroperoxide plant runs or ran, from an open source.
10. The related issues listed in section 1.
11. Whether sodium sulfate recovered from the plant's own mother liquor can replace the purchased salt, and at what purity.
12. The fusion pressure, and the fusion conditions behind the S2 yield.

**Next bounded deliverable (recommended):** a BFD with a balanced component material balance of route A with the SO2 loop, without energy figures. Points 1, 3 and 4 come first.

## 11. Status against #1496

| Acceptance item | Status |
|---|---|
| Check entries and issues, select the boundary | Entries checked, boundary proposed (sections 1, 4). Related issues **not checked** |
| Review references | Done for section 2; the licensed article was not read |
| Compare routes, find reusable operations | Sections 3 and 6 |
| Capacity, feeds, product, geography, boundary | Section 4, unknowns listed |
| Select the next deliverable, benchmarks, gaps | Sections 9 and 10 |
| Simulation basis | Partly: feeds, reactions, conditions and wastes. Energy, kinetics, key splits and materials are open |
| Review and accept the brief, update Project fields | **Open: needs a person** |
