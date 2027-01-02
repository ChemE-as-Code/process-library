# Polyurethane foam scrap to recovered polyol | design brief for #1518

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a
balance of a plant or an inventory. Abbreviations: PUR polyurethane, DEG diethylene glycol, MDI and TDI the
diisocyanates, MDA methylenedianiline and TDA toluenediamine (the amines they come from), OHN hydroxyl number in
mg KOH/g. ASSUMED marks a choice or estimate without a source; * marks a figure derived in section 7.

## 1. Overlap check (2026-12-27)

No entry of `coverage.yaml`, no process folder and no registry chemical covered polyurethane, its scrap or a
polyether polyol.

| Library entry | Overlap | Consequence |
|---|---|---|
| bhet-pet-glycolysis-1 | Batch glycolysis of a waste polymer: stirred reactor with an overhead condenser (R-101, E-101), hot filter (F-101), column that takes water from recycled glycol (C-301) | Reuse the batch recipe, the reactor with stepwise solids feed and the filter. **Not reusable:** its column is atmospheric and takes water overhead; here DEG itself goes overhead under vacuum. Its crystallisation has no counterpart, and it has no liquid-liquid split |
| ethylene-glycol-1 | Makes DEG as a co-product, 0.0834 kg/kg of 50 t/h ethylene glycol, or 33 kt/a*. Its DEG column runs at 3-5 kPa(a) | Supplier of DEG and pattern for the glycol stripping |
| polyester-polyols-1 | The only polyol in the library: an adipate **polyester** diol, OHN 55 | Not the material recovered here, so not a comparison case. The library has **no polyether polyol**; propylene-oxide-1 supplies its main monomer. The virgin comparison waits for #1147 |
| mdi-1 | Makes MDI and polymeric MDI, with MDA as an internal intermediate | Origin of the scrap's isocyanate part. Possible user of recovered MDA, not studied |
| tdi-1 | Makes TDI from TDA; distils TDA at 2 kPa | The same for TDI-based slabstock |
| waste-incineration-1 | Burns mixed municipal waste, 20 t/h | Pattern for energy recovery of foam. Not designed for a liquid residue rich in aromatic amines |
| plastic-pyrolysis-1 | Polyolefin waste | None: other polymer and chemistry |

The issues that #1518 names (#174, #306, #516, #647, #1145, #1147, #1149, #1358) were **not checked**: this work had
no access to GitHub issues.

## 2. Source register

All read 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no
patent clearance is implied. Patents were read as Google Patents text, which is machine-read; only S1 and S4 were
checked on the scan.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | [US 5 691 389](https://patents.google.com/patent/US5691389A/en), Parrinello et al. (ICI), 1997 | Description, Examples 1-6; cols. 7-10 on the scan | Split-phase glycolysis, **mass balance** (Example 1, col. 9) |
| S2 | [EP 1 693 409 A1](https://patents.google.com/patent/EP1693409A1/en), Molero Cerezo et al. (Repsol), 2006, withdrawn | Description, the example, Tables 1-3 | Split-phase glycolysis of TDI foam, water wash, DEG recovery |
| S3 | [US 12 410 276 B2](https://patents.google.com/patent/US12410276B2/en), Vanbergen et al. (Carpenter), 2025 | In part: general procedure, Table 4 | Fate of TDA between the phases, polyol yield |
| S4 | [US 5 556 889](https://patents.google.com/patent/US5556889A/en), Naber and Lezius (BASF Schwarzheide), 1996 | In full; table on the scan | Single-phase glycolysis of rigid foam, amine removal |
| S5 | Donadini et al. (2023) ACS Omega 8(5) 4655, [doi:10.1021/acsomega.2c06297](https://doi.org/10.1021/acsomega.2c06297) | In part: methods, Tables 1 and 3. CC BY-NC-ND: facts only | Single-phase glycolysis, MDA formed, laboratory energy |
| S6 | [EP 0 835 901 A2](https://patents.google.com/patent/EP0835901A2/en), Jeon et al. (Samsung), 1998 | In part: Examples 1-10 | Single-phase glycolysis with little glycol |
| S7 | [US 11 124 623 B2](https://patents.google.com/patent/US11124623B2/en), Fulev et al. (H&S Anlagentechnik), 2021 | In part: background, Examples 1-3 | Acidolysis of mattress foam, then glycol |
| S8 | [DE 195 12 778 C1](https://patents.google.com/patent/DE19512778C1/en), Bauer, 1996 | In part: description, Examples 1-3 | Acidolysis of flexible foam, free amine |
| S9 | [DE 10 2013 106 364 A1](https://patents.google.com/patent/DE102013106364A1/en), Hohenhorst et al. (H-J Keil Anlagenbau), 2014 | In part: Examples 1-3 | Acidolysis polyol in slabstock, steel grade |
| S10 | Liu et al. (2024) ACS Sustainable Chem. Eng. 12(11) 4435, [doi:10.1021/acssuschemeng.3c07040](https://doi.org/10.1021/acssuschemeng.3c07040) | In part: results, methods. CC BY 4.0 | Acidolysis with maleic acid |
| S11 | [US 4 316 992](https://patents.google.com/patent/US4316992A/en), Gerlock et al. (Ford), 1982 | In part: description, Examples 1-4 | Glycolysis with steam hydrolysis |
| S12 | [US 4 196 148](https://patents.google.com/patent/US4196148A/en), Mahoney (Ford), 1980 | In part: description, Example I conditions | Steam hydrolysis |
| S13 | del Amo et al. (2024) ACS Sustainable Chem. Eng. 12(48) 17479, [doi:10.1021/acssuschemeng.4c05482](https://doi.org/10.1021/acssuschemeng.4c05482) | In part: sections 2.1, 2.2, 3.1. CC BY 4.0 | Hydrolysis of the lower phase to TDA and DEG |
| S14 | Wieczorek et al. (2024) Materials 17(18) 4617, [doi:10.3390/ma17184617](https://doi.org/10.3390/ma17184617) | In part: sections 4-6, patents. CC BY 4.0, a review | Status, scale-up study |
| S15 | Velasco et al. (2026) ACS Sustainable Chem. Eng. 14(8) 3758, [doi:10.1021/acssuschemeng.5c12134](https://doi.org/10.1021/acssuschemeng.5c12134) | In part: section 7, Table 3. Licence not checked: facts only, a review | Industrial projects |
| S16 | Kemona and Piotrowska (2020) Polymers 12(8) 1752, [doi:10.3390/polym12081752](https://doi.org/10.3390/polym12081752) | In part: recycling sections, tables. CC BY 4.0, a review | Status, physical recycling, incineration |
| S17 | Kiss et al. (2020) Polymers 12(7) 1533, [doi:10.3390/polym12071533](https://doi.org/10.3390/polym12071533) | In part: introduction, results. CC BY 4.0 | Status; replacement tests |
| S18 | ILO/WHO International Chemical Safety Cards [1111](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=1111&p_version=2) (4,4'-MDA) and [0582](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0582&p_version=2) (2,4-TDA) | In part: hazard and property fields | Hazards |
| S19 | WO 2025/075820 A2 (Dow), 2025, [text](https://patents.google.com/patent/WO2025075820A2/en) | In part: background | Batch cycle time of S7's process |
| - | Vanbergen et al. (2020) ChemSusChem 13, 3835, doi:10.1002/cssc.202000949 | **Abstract-level search extract only** | Nothing; S3 is used instead |
| - | Scale-up study of split-phase glycolysis (270 t/a design) | **Not read**; seen only through S14 | Capacity discussion |
| - | Ullmann's, Polyurethanes, doi:10.1002/14356007.a21_665.pub3 | **Not read here** (licensed); the issue's locators only | Nothing: no value is taken from it |

## 3. Route comparison

Ratios are by mass.

| | A. Single-phase glycolysis | B. Split-phase glycolysis | C. Acidolysis | D. Hydrolysis |
|---|---|---|---|---|
| Scrap | Rigid foam: refrigerators (S4, S6), own MDI foam (S5) | Flexible foam on a polyether polyol: MDI (S1), TDI (S2, S3) | Flexible foam: unsorted mattresses (S7), TDI and MDI foam (S8), TDI foam (S10) | Flexible foam |
| Reagent per foam | DEG 1.0 (S4, 7 of 8 examples), 0.67* (S5); ethylene glycol 0.25* (S6 Example 8) | DEG 1.06* (S1), 1.5 (S2), 0.5 with 0.1 2-pyrrolidone (S3) | Phthalic plus maleic acid 0.50* and **virgin polyether triol 0.88*** (S7 Example 1); succinic anhydride 0.15 and triol 0.60 (S8 Example 1); maleic acid 0.5, no polyol (S10) | Steam; or DEG 1.0 and steam (S11) |
| Catalyst | None stated (S4); potassium acetate, tin octoate (S5); sodium acetate and others (S6) | Tetrabutyl titanate 0.07 %* of foam (S1); potassium naphthenate (S2); bismuth neodecanoate 1 % (S3) | Peroxide as a radical source (S7, S8); none (S10) | None, or ammonia (S12); NaOH 1.3 %* of foam (S11 Example 2) |
| Temperature | 190-200 °C after dissolving at 200-235 °C (S4); 200 °C (S5) | 200 °C (S1, S3); 189 °C (S2) | 180-190, then 210 °C (S7); 200 °C (S8); 175 °C (S10) | 220-275 °C preferred (S12); 200 °C (S11) |
| Time | 40-90 min dissolving and 130-200 min (S4); 4 h (S5) | 2.5 h and 2 x 15 min distillation (S1); 5 h (S2); 3 h after dissolving (S3) | 2 h, then 1 h with glycol (S7); batch cycles of 12 h or more (S19); 15 min on ground foam (S10) | 8 h, or 2 h with NaOH (S11) |
| Product | One liquid that holds all glycol: OHN 520-604, 1.5-3.4 Pa s (S4 Examples 1-7) | Polyether polyol: OHN 33 after washing (S1). Unwashed: OHN 171 with 83 % polyol (S2), OHN 207 with 80 % polyol (S3) | Dispersion in virgin polyol: OHN 200, 2.4 Pa s (S7); OHN 30, 16 Pa s (S8). Isolated polyol OHN 54 (S10) | Polyol 0.53-0.55 kg/kg foam* (S11) |
| By-products | Amines and carbamates **stay in the product** | Lower phase with glycol, amines, carbamates | Amides and ureas stay in the product (S7); separate TDA fraction after caustic hydrolysis (S10) | Diamine and CO2 |
| Free amine | MDA 0.84 % untreated, 0.015-0.038 % with 2.5-5 % epoxidised soybean or linseed oil (S4); 1.3-2.5 % with metal salts or 0.4-1.0 % with ethanolamine (S5, conventional heating) | TDA 2.0 % in the upper and 4.5 % in the lower phase (S3) | Primary aromatic amines below 0.05 % (S7); TDA 0.5 %, MDA 0.2 % (S8) | TDA 5 % in the upper layer before vacuum purification (S11) |
| Use shown | Up to 30 % of the polyol in rigid foam without loss of properties (S5) | S1 claims up to 100 % in new flexible foam; it shows prepolymer foams | 10-40 % of the polyol in rigid panels (S7); 10-30 parts per 100 in slabstock from a duplex steel reactor (S9) | 5-8 % in flexible foam, poorer foam above (S11) |

**Commercial status: the sources conflict.**

- S16 lists glycolysis as the only chemical route in large-scale use that returns raw material, and hydrolysis as
  not commercial because of its energy need. S17 (the same year) finds no glycolysis reported in industrial
  operation, for cost and quality reasons.
- S14 names H&S Anlagentechnik as the only company that has industrialised a degradation process. The
  H&S patent read here (S7) is **acidolysis** with a finishing step with glycol.
- S15 lists three plants or projects for 200 000 mattresses a year each (Semoy, Lelystad, Puertollano), at least two of them
  by combined acidolysis and glycolysis. Its technology readiness level for them is 8.
- For split-phase glycolysis only a pilot and a design for 270 t/a were found (S14). **No operating plant was found.**

**Comparison routes, briefly.** *Physical recycling:* shredded foam is bonded again or ground to filler. S10 calls
rebinding the only polyurethane recycling at commercial scale in the United States, where 390 of 2000 kt of waste were
recycled in 2016. It keeps the polymer and needs a binder, but gives a lower-value product. *Energy recovery:*
S16 notes that nothing material is recovered and that flue gas can hold carbon monoxide, hydrogen cyanide and
nitrogen oxides. No open heating value of foam was read, so none is given.

### D-001 Reference route: split-phase glycolysis with DEG (B)

Selected for the model, **not because it is the established route**. Reasons:

- It separates the scrap's own polyol by settling, without an added solvent. **It is not the only route that isolates this polyol:**
  S10 (C) does so after acidolysis with maleic acid and no virgin polyol, and S11 (D) after glycolysis with steam, by phase
  split and vacuum distillation (Examples 1 and 2). In A about half of the charge, and so of the product, is purchased DEG (S4). The
  acidolysis examples of S7 and S8 add virgin polyol (0.88* and 0.60 kg/kg scrap) and give blends whose recovered share is hard to
  define; that is a choice of these recipes, not a requirement of acidolysis.
- S1 gives the foam recipe, weighs the condensed streams of the reaction and phase split at 57 kg of foam, and closes. S10 also reports a
  yield (polyol 66-68 % of the foam mass) and a 98 % mass balance, but on 3 g of foam, without itemising all products in the text
  read, and its work-up uses ethyl acetate or toluene and excess caustic soda. S11 weighs the polyol but not the other
  streams. The examples of A, S7 and S8 read here state no product mass.
- It uses the unit operations #1518 asks about: reactor, phase split, glycol stripping, with the amines in a stream
  of their own.

Price: a large glycol recycle, a residue with aromatic amines (section 5), a washing step without a good basis
(D-003) and no operating plant. **Alternatives to revisit:** A, with S4 Example 3 as the basis, if the reviewer prefers a route
in commercial use for rigid foam; C, if an open mass balance of a mattress plant appears, or S10's route without virgin polyol
if it is shown at larger scale; D as in S11, if its other streams become known.

### D-002 Scrap: clean MDI-based flexible production scrap

It is the foam of S1, so recipe and balance belong together. TDI slabstock is probably the larger stream (judgement), but the TDI
examples (S2, S3) state no phase masses. Contaminated, post-consumer and mixed foam are excluded: no removal data were read.

### D-003 Washing agent: open

S1 washes with DEG ten times. After the first seven washes the weighed product corresponds to an **apparent recovery of at most
49 %** of the polyol in the scrap* (section 5). This bound comes from an incomplete balance: most washings were not weighed, and samples
or transfers are not accounted for. It is **not an established washing loss**. S2 washes once with acidified water (pH 5, 1:1, room
temperature) and raises the polyol content from 83 to 90 %, on TDI foam. S14 reports above 96 % after washing with
water in a pilot, with glycerol as the agent. None gives the polyol lost to water. The BFD should show "wash" without
an agent until one source gives purity **and** loss.

## 4. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 5000 t/a clean scrap, 8000 h/a | ASSUMED: the order of bhet-pet-glycolysis-1 and polyester-polyols-1 (5000 t/a product). The only open design size seen is 270 t/a (S14) |
| Mode | Batch, 1000 batches/a of 5 t scrap, one every 8 h | ASSUMED. S1's steps after charging add up to 4.5 h* |
| Geography | Generic site, Europe, beside a foam moulder or converter | ASSUMED |
| Scrap | Water-blown flexible foam from MDI and a glycerol-based polyether triol of 6000 g/mol; 69 wt% polyol, 33 wt% MDI-derived before CO2 loss* | S1 Example 1 |
| Scrap state | Pieces up to 10 x 10 x 50 cm, about 26 kg/m3, ambient | Size S1; density of similar foams, S1 Example 5 |
| Scrap limits | No textile, metal, other plastics or filler; no polyester or rigid foam; moisture below 1 wt% | **ASSUMED**, no source gives limits. Moisture makes amine (S4) |
| Glycol | DEG, 1.06 kg/kg scrap; ethylene-glycol-1 grade | S1 |
| Catalyst | Tetrabutyl titanate, 0.73 g/kg scrap | S1 |
| Reaction | Foam into DEG at 180 °C, then 200 °C, 15 min distillation, 2.5 h, 15 min distillation, nitrogen blanket, ambient pressure | S1 |
| Phase split | Cooling to 105 °C in 45 min, draining in 45 min | S1 |
| Product state | Liquid polyol, washed, stripped and filtered | The upper liquid phase of S1 after the steps inside the boundary. Delivery temperature open |
| Product OHN | 33 mg KOH/g | S1, final product. The virgin triol has 28*; 0.4 wt% DEG explains 4 of the difference* |
| Product DEG | At most 0.4 wt% | S1; 0.01-0.1 wt% after a wiped-film evaporator (S1 Example 2) |
| Product MDA | Below 0.1 wt% | Target ASSUMED, taken from the limit S4 aims at for its rigid-foam product. **S1 reports no amine content** |
| Product viscosity, acid number, water | **Unknown**: S1 gives none. S2's unwashed polyol of another foam had 509 cP at 25 °C | Open, to be agreed with a foam producer |

**Boundary**, gate to gate. Inside: unloading and compaction of clean scrap, glycolysis, phase split, washing, stripping and
filtration of the polyol, recovery of DEG from the lower phase and the washings, vent condensation. Outside: collection, sorting
and cleaning of the scrap, making DEG and utilities, treatment of the amine-rich residue, wastewater treatment,
foaming with the product.

**Outline.** (1) Compact and feed the scrap stepwise: 5 t fill about 190 m3* loose, against a liquid charge of about
10 t. (2) React, condensing the distillate. (3) Cool, settle and drain. (4) Wash the upper phase. (5) Strip it under vacuum and filter. (6) Distil DEG from
the lower phase and washings and recycle it; S2 distils at 100 mbar with 170-180 °C at the top.

Chemistry, with R the polyol and Ar the aromatic part:

- Urethane: Ar-NH-CO-O-R + HO-G-OH → Ar-NH-CO-O-G-OH + R-OH (the polyol is released)
- Urea: Ar-NH-CO-NH-Ar + HO-G-OH → Ar-NH-CO-O-G-OH + Ar-NH2 (**amine is formed without any water**)
- With water: Ar-NH-CO-O-G-OH + H2O → Ar-NH2 + CO2 + HO-G-OH

## 5. Mass balance per t of clean scrap

**Reaction and phase split, S1 Example 1 only.** Each stream is kg / 56.9 kg foam x 1000.

| In | kg weighed | kg/t scrap | Out | kg weighed | kg/t scrap |
|---|---|---|---|---|---|
| Scrap | 56.9 | 1000.0 | Upper phase (crude recovered polyol) | 47.9 | 841.8 |
| DEG | 60.1 | 1056.2 | Lower phase (amine-rich, with DEG) | 61.7 | 1084.4 |
| Tetrabutyl titanate | 0.0415 | 0.7 | Interface layer (residue) | 2.9 | 51.0 |
| | | | Distillate (condensed) | 4.5 | 79.1 |
| | | | Vent gas | not measured | - |
| **Sum** | **117.0415** | **2057.0** | **Sum** | **117.0** | **2056.2** |

Gap: 0.0415 kg of 117.04 kg, 0.7 kg/t scrap or **0.04 %**. The masses are given to 0.1 kg, so the gap is below their
precision, and it leaves no room for a measurable vent. The patent does not say how the masses were obtained; one may be a
difference. The distillate's composition is not given.

**What the balance does not say.** The scrap holds 694 kg/t polyol*, so the upper phase is at most 82 % polyol*; the rest is DEG
and reaction products. It is **not** 842 kg of product. The compositions of the phases are not reported.

**Washing in the same example.** 70 kg of upper phase (from more than one batch) took 168.4 kg of DEG in seven washes and
left 28.2 kg after distillation: 0.403 kg/kg. Applied to the table this is 339 kg/t scrap, an **apparent recovery of at most 49 % of the polyol in the scrap***.
Of the later washings only the first drained layer (75.5 kg) was weighed, so this step cannot be closed. Where the
rest of the polyol went is unknown: washings, samples and transfers are all possible, so the figure is no measured washing loss. Three more washes with 74.5 kg on 24.5 kg followed; the final mass is not given. All
washes together would need about 3.1 t DEG per t scrap*, three times the reaction charge.

| Per t of scrap | S1 basis | For comparison, not combined with S1 |
|---|---|---|
| Crude polyol phase | 842 kg | - |
| Washed polyol | Apparent, incomplete balance: at most 339 kg after seven washes (three washes and a filtration follow) | S10: 660-680 kg, acidolysis of TDI foam. S3, DEG: 64 % of the polyol in TDI foam reached the upper phase. S11: 533-550 kg* |
| DEG consumed by reaction | About 154 kg*, if each urethane and urea group reacts once | S13: 60 kg/t, for TDI foam |
| DEG to recover | About 0.9 t* from the reaction, plus the washes | S2: 80 % of its lower phase distilled over as DEG |
| Amine potential | 253 kg MDA-equivalents*, as free amine and carbamates | - |

At 5000 t/a the reaction alone needs 5.3 kt/a DEG in circulation, 16 % of ethylene-glycol-1's DEG output*. Without
recovery the route would use more glycol than it recovers polyol.

**Alternative A for comparison, S4 Example 3 only:** 1000 kg rigid foam + 1000 kg DEG + 100 kg epoxidised soybean oil* (5 % of foam and DEG) give at most
2100 kg of a liquid with OHN 579, 2.49 Pa s, acid number below 0.01 and 0.030 % MDA. The product mass is not stated, so vent and
filter losses are an open gap. There is no amine-rich phase: the amine is bound in the product.

## 6. Aromatic amines, links and wastes

**Hazard.** S18: both 4,4'-MDA and 2,4-TDA may cause cancer (GHS) and are absorbed through the skin. MDA: suspected of
genetic defects, liver damage, occupational limit EU 0.08 mg/m3 (S18; check current law). Amines also disturb foaming, because they react
fast with isocyanate (S2). Consequences: closed charging, sampling and draining, no manual handling of the interface layer,
amine analysis of every product batch, containment of the lower phase.

**Fate.** They form from urea groups and from moisture (section 4). S3 measured, for DEG and TDI foam, TDA at 2.0 % in the upper
and 4.5 % in the lower phase, a distribution coefficient of 0.44, so a single split does **not** give a clean polyol. In S3 3 %
of the TDA potential was in the upper phase and 14 % in the lower; the lower phase also held carbamates that hydrolysis turns into TDA. For MDA no
distribution was read.

| Step | Evidence | Use here |
|---|---|---|
| Washing the polyol with glycol or water | S1 states that it lowers the amine content, without a figure; S2 | Main step, D-003 |
| Epoxidised oil at 150 °C, 30 min | S4: 0.84 to 0.015-0.55 % MDA, depending on the oil | Single-phase route; adds oil to the product |
| Propylene oxide on the lower phase | S1 Example 3, S2: polyols for rigid foam (S2: OHN 315) | Possible outlet for the residue; adds a hazardous reactant |
| Hydrolysis of the lower phase | S13: water at pH above 12, 1:1, 200 °C, about 16 bar, 3 h; then DEG at 55 mbar and TDA at 10 mbar; recovery 95 % and 84 %. S3: TDA yield 82-85 % with DEG | Shown for TDA only. **No source read for MDA** |

| Stream | Link or treatment | State of knowledge |
|---|---|---|
| Lower phase after DEG recovery, interface layer | Hazardous-waste incineration as the default (ASSUMED); outlets above as options | Quantity after DEG recovery unknown |
| Distillate | Water and DEG expected (judgement): glycol recovery | 79 kg/t, composition unknown |
| Vent | Condenser, then treatment | No amount; residual blowing agent, amine catalyst, CO2 possible |
| Wash water, if water is chosen | Wastewater treatment | Load of DEG and amine unknown |

**Utilities.** Heat for the reactor, the DEG still and the polyol stripper, cooling water, vacuum, nitrogen, power. **No plant figure was
found.** S5's 0.31 kWh/kg is the energy delivered in a 100 mL laboratory flask for the reaction only and is no design value.

**Materials.** S9 links discoloured foam cores to unalloyed and ordinary stainless steel (1.4571) and avoids them with duplex steel 1.4462, for
acidolysis. For glycolysis nothing was read.

### System model (docs/system-model.md)

- **Scrap input.** The database is attributional with cut-off. Scrap that leaves the foam plant for recycling carries no
  burden, and the foam producer gets no credit. The recycler carries what follows: transport, compaction and
  cleaning belong to this process's supply chain. Scrap reused inside the same foam plant is an internal loop, not a cut-off input.
- **Recovered polyol.** It carries the burdens of the whole recycling process, with DEG, energy and residue treatment. No credit is
  given for virgin polyol, in the default build. A substitution variant would need a virgin polyether polyol and a replacement
  ratio. **This brief claims none:** the shares in section 3 are tests of particular foams, not a one-for-one replacement.
- **Residue.** Incineration without energy recovery stays inside as treatment; with recovery it leaves without burden (section 3 there).
  If a propoxylated polyol, MDA or DEG were sold, it would be a co-product or a recovered material, to be decided then.
- **DEG** is fossil and partly ends in the product and residue, so its make-up is an input that must not be cut off.

## 7. Derived numbers

Atomic weights IUPAC 2021. Molar masses (g/mol): 4,4'-MDI 250.257, MDA 198.269, DEG 106.121, CO2 44.009, KOH 56.106, NCO 42.017.

- **Foam of S1**, parts by weight: 9.6 polymeric MDI (30.7 % NCO), 22.5 MDI, 67.5 triol (6000 g/mol), 0.4 triol (4000 g/mol), 1.96 water,
  0.65 dimethylimidazole; sum 102.61. NCO = 9.6 x 0.307 / 42.017 + 2 x 22.5 / 250.257 = 0.2500 mol. OH = 3 x 67.5 / 6000 + 3 x 0.4 / 4000
  = 0.0341 mol. The other 0.2159 mol NCO react with water: 0.1080 mol urea and as much CO2, 4.75 parts. Foam 102.61 − 4.75 = 97.86. Polyol
  67.9 / 97.86 = 69.4 %; MDI 32.1 / 97.86 = 32.8 % (more than 100 % together because the CO2 has left). Full reaction and no loss of
  the amine catalyst are assumed; the index is 99 %.
- **Purity limit**: 694 / 841.8 = 82 %.
- **Amine potential**: 0.2500 / 2 x 198.269 / 97.86 = 0.253 kg MDA-equivalents per kg, all isocyanate counted as two-ring MDA.
- **DEG consumed**: one per urethane (0.0341) and one per urea (0.1080): 0.1420 x 106.121 / 97.86 = 0.154 kg/kg. Remaining 1.056 − 0.154 = 0.90 kg/kg.
- **Washing**: 49.8 + 39.9 + 23.4 + 11.6 + 11.5 + 21.5 + 10.7 = 168.4 kg, 2.41 kg/kg upper phase; 841.8 x 28.2 / 70 = 339 kg/t; 339 / 694 = 49 %, an upper limit of the
  apparent recovery since the 28.2 kg still holds DEG; not a loss, as the washings and any samples are not all weighed. DEG: 841.8 x 2.41 = 2.03 t, then 339 x 74.5 / 24.5 = 1.03 t, together 3.06 t/t. As the washes are successive, the DEG could be reused
  counter-currently.
- **OHN**: triol 3 x 56 106 / 6000 = 28; DEG 2 x 56 106 / 106.121 = 1057, times 0.004 = 4.
- **Cycle time**: 0.25 + 2.5 + 0.25 + 0.75 + 0.75 = 4.5 h, without charging, heating and cleaning. **Volume**: 5000 / 26 = 192 m3.
- **DEG supply**: 0.0834 x 50 t/h x 8000 h = 33.4 kt/a; 5000 x 1.056 = 5.28 kt/a, 16 %.
- **Ratios of section 3**: S1 60.1 / 56.9 = 1.06 and 0.0415 / 56.9 = 0.07 %. S5 PUR/DEG 1.5, so 0.67. S6 Example 8 80 / 320 = 0.25. S7 Example 1, in % of the charge:
  40 waste, 35 triol, 15 + 5 acids, so 0.88 and 0.50. S11: 320 and 330 g from 600 g foam = 0.53 and 0.55; 8 / 600 = 1.3 % NaOH.

## 8. Property and model gaps

- **Liquid-liquid equilibrium** of polyether triol, DEG, MDA and carbamates against temperature: the central gap, no data read. A first model needs stated splits.
- **Pseudo-components**: the triol as a molecule of 6000 g/mol; mono- and dicarbamates of MDI with DEG; higher rings lumped. None is in a common databank.
- **Kinetics**: only dissolving and reaction times. Foam dissolution, not chemistry, may set the time (judgement).
- **Glycol stripping**: DEG vapour pressure is known (ethylene-glycol-1); its activity in the polyol is not. **Method proposal:** NRTL with an ideal gas
  (ASSUMED, unqualified) and fixed splits for the phase separation.
- **Heat of reaction**: none read; bhet-pet-glycolysis-1 assumed zero for its glycolysis.

**Benchmarks.** S2 (polyol content 83 %, DEG distilled) and S3 (phase compositions) can check a model of the split, for another foam. S1 is the basis and so no
independent validation. No open LCI dataset or plant balance was found.

## 9. Next bounded deliverable

Recommended: a **BFD with the balance of section 5** for reaction and phase split, with the wash and DEG recovery as open blocks (Milestone 3). A Tier 2 entry needs in addition:

1. one source that gives purity **and** polyol loss of the wash, first the scale-up study behind S14;
2. composition of both phases for MDI foam, with the MDA content, and of the distillate;
3. the DEG recovered and its quality after repeated use, and the amount and treatment of the residue;
4. liquid-liquid data or a justified split, viscosities, and steam, vacuum and power from a simulation;
5. limits for the product (amine, viscosity, acid number, water) and for the scrap from a foam producer;
6. a virgin polyether polyol entry (#1147) for comparison.

## 10. Status against #1518

| Acceptance item | Status |
|---|---|
| Check entries and issues, select the boundary | Entries checked, boundary proposed (sections 1, 4). Related issues **not checked** |
| Review references | Done for the sources of section 2; the licensed chapter was not read |
| Compare routes, find reusable operations | Sections 1 and 3 |
| Capacity, feeds, product, geography, boundary | Section 4, with unknowns listed |
| Select the next deliverable, benchmarks, gaps | Sections 8 and 9 |
| Review and accept the brief, update Project fields | **Open: needs a person** |
