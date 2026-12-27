# Potassium hydroxide by membrane electrolysis of potassium chloride | design brief for #1575

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a plant
balance or an inventory. "t KOH" always means KOH counted as 100 %. ASSUMED marks a choice or estimate without a
source for potassium; * marks a figure derived in section 5 or 6.

**Result.** Membrane cells, 32 wt% KOH evaporated to 50 wt%, 50 kt/a KOH. Two points decide whether this can become a
flowsheet: the sodium in the library's own potassium chloride is too high for a published product limit unless
part of it is purged (D-004), and no open plant figure for the power or steam of a potash plant was found.

## 1. Overlap check (2026-12-27)

No process folder and no entry of `coverage.yaml` made KOH. The chemical `potassium-hydroxide` was already registered.

| Library entry | Relation | Consequence |
|---|---|---|
| [chlor-alkali-1](../chlor-alkali-1/DESIGN.md) | The sodium analogue: same cell type, brine loop, chlorine and hydrogen handling | Template for the later flowsheet. Its brine circuit cannot be shared: S1 (section 2.9) reports that plants making both keep the circuits apart |
| [potassium-chloride-1](../potassium-chloride-1/DESIGN.md) | Makes the feed: 99.07 wt% KCl, 0.83 wt% NaCl, 0.1 wt% water | Supplier; this brief takes 5.5 %* of it. Sodium is an issue (D-004), bromide is not stated there |
| `potassium-hydroxide-kcl-electrolysis` in `lci/open/chemicals-tier0.yaml` | Tier-0 estimate that supplies KOH to the open background: stoichiometry, plus power and steam scaled from chlor-alkali-1 | Stays as it is. A later dataset of this folder could replace it. Differences are listed in section 7 |
| `potassium-hydroxide` in `lci/mappings.yaml` | Shared supply entry for KOH 100 %, with unit proxies for 1 M, 5 M and 50 wt% solutions | Unchanged |

Library processes that buy KOH:

| Consumer | Strength used or counted | Need, kt/a KOH* |
|---|---|---|
| [direct-air-capture-1](../direct-air-capture-1/DESIGN.md) | Counted as 100 % | 15.9 |
| [potassium-permanganate-1](../potassium-permanganate-1/DESIGN.md) | 50 wt% solution | 4.6 |
| [dl-methionine-1](../dl-methionine-1/DESIGN.md) | 50 wt% solution, counted as 100 % | 4.0 |
| [isophorone-1](../isophorone-1/DESIGN.md) | Counted as 100 %, dissolved in recycled water | 0.15 |
| [co2-electrolysis-bpm-1](../co2-electrolysis-bpm-1/DESIGN.md) | 1 M fill, 5 M dosing | Pilot scale |
| [tris-1](../tris-1/DESIGN.md) | Base in methanol, small batch amounts | 3.4 g per kg of product |

Together about 24.6 kt/a. All can start from a 50 wt% solution as far as their entries state; none asks for flakes.
Some shared proxies (potassium acetate, phosphate, borate, carbonate) also draw on the same KOH entry.

Issues #306, #174, #121, #514 and #1487 are named by #1575. They were **not checked**: this work had no access to
GitHub issues.

## 2. Source register

All read 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no
patent clearance is implied. Patents were read as machine-read text on Google Patents, not on the scans.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | European Commission JRC (2014), BREF Production of Chlor-alkali, doi:10.2791/13138, [PDF copy](https://en.prtr-es.miteco.gob.es/Data/images/BREF_Chlor_alkali_2014.pdf) | In part: sections 1.2-1.4.4, **2.9 (caustic potash, pp. 52-53)**, Table 2.4 (p. 37), 2.6.11.5, 3.3.1, 3.3.4.3 (pp. 67-70, with **3.3.4.3.6 on caustic potash**), 3.3.4.4, p. 136, BAT 1 (p. 252) | Techniques, salt and product purity, energy. Section 2.9 and 3.3.4.3.6 cite an encyclopedia among their sources; what is used here is the BREF's own statement |
| S2 | Commission Implementing Decision [2013/732/EU](https://www.legislation.gov.uk/eudn/2013/732/adopted), 9 December 2013 | In part: scope, BAT 1 | Regulatory status |
| S3 | Regulation (EU) 2017/852 on mercury, [Annex III](https://www.legislation.gov.uk/eur/2017/852/annex/III) | In part: Annex III only, in the UK copy; the EUR-Lex text could not be opened | Regulatory status |
| S4 | [US 4 253 923](https://patents.google.com/patent/US4253923A/en), Lynch et al. (Olin), 1981 | In part: background, Example 1, Table I | KCl cell data |
| S5 | [US 4 434 041](https://patents.google.com/patent/US4434041A/en), Kelly and Justice (Olin), 1984 | In full | KCl cell data, start-up limit, diaphragm liquor |
| S6 | [US 4 586 992](https://patents.google.com/patent/US4586992A/en), Miyake et al. (Asahi Glass), 1986 | In part: description, Examples 1 and 2 | KCl cell data, brine strengths |
| S7 | [US 5 716 504](https://patents.google.com/patent/US5716504A/en), Saito et al. (Asahi Glass), 1998 | In part: description, examples | KCl cell data at 32 wt% KOH, high purity |
| S8 | [US 4 065 366](https://patents.google.com/patent/US4065366A/en), Oda et al. (Asahi Glass), 1977 | In part: Examples 6 and 13, the two with KCl | KCl cell data at 40 % KOH |
| S9 | [US 4 233 122](https://patents.google.com/patent/US4233122A/en), Lynch et al. (Olin), 1980 | In part: operating ranges, Example 1 | KCl cell data at high strength |
| S10 | [CN 113249742 A](https://patents.google.com/patent/CN113249742A/en), Jiangsu Aoxie Chemical, 2021 | Description, machine translation | Diaphragm route only |
| S11 | [US EPA 817-F-22-039](https://www.epa.gov/system/files/documents/2023-03/Potassium%20Hydroxide%20Supply%20Chain%20Profile.pdf) (Dec. 2022) | In part: executive summary and pp. 1-4 | US market. US government report |
| S12 | US EPA ENERGY STAR (Jan. 2025), [Energy guide for the chlor-alkali industry](https://www.energystar.gov/sites/default/files/2025-01/EPA_ES_Chlor-Alkali_Guide_20250114.pdf) | In part: p. 158, searched for potassium | Conversion of a KOH plant. US government report |
| S13 | ERCO Worldwide, [sales specification PE 1231](https://www.ercoworldwide.com/wp-content/uploads/2024/01/1231-KOH-Spec-PE.pdf), reissued April 2022, membrane grade | In full, one page | Product limits. Vendor document: facts only |
| S14 | ILO/WHO International Chemical Safety Cards [0357](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0357&p_version=2) (KOH), [0126](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0126&p_version=2) (chlorine), [0001](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0001&p_version=2) (hydrogen) | In part: hazard and limit fields | Hazards |
| - | Ullmann's, Chlorine, doi:10.1002/14356007.a06_399.pub3 | **Not read here** (licensed). According to #1575 it only names the potassium variant and does not describe it | Nothing |
| - | Ullmann's and Kirk-Othmer chapters on potassium compounds | **Not read** (licensed) | Nothing |
| - | OxyChem Caustic Potash Handbook; Olin Potassium Hydroxide Manual | **Not read**: the links returned "not found" | Nothing |

## 3. Route comparison

| | Membrane cells | Mercury cells | Diaphragm cells |
|---|---|---|---|
| KOH leaving the cell | 30-36 wt% in the KCl examples of S5-S7; S8 and S9 reach 40 % and 500-603 g/l | 50 wt% directly from the decomposer (S1, 3.3.4.4) | 10-15 % KOH with about 10 % KCl (S5, background); 10-11 % (S10) |
| Evaporation to 50 wt% | Yes, 1.125 t water/t KOH* from 32 wt% | None | Large, with KCl crystallising out; about 1 % KCl stays in a 45 % product (S5) |
| Chloride in 50 wt% KOH | About 20 mg KCl/kg (S1, 2.9); at most 5 ppm with a special membrane (S7) | Below 3 mg KCl/kg (S1, 2.9) | Above 5000 ppm chloride (S10) |
| Electricity, AC for electrolysis, all plants of S1, mostly NaCl | 2300-3000 kWh/t Cl2, median 2600 | 3000-4400, median 3400 | 2600-3100, median 2800 |
| Brine purity | Hardness in the ppb range (section 4) | More sensitive than with NaCl to vanadium, molybdenum and sodium (S1, 2.9) | No figure read |
| EU status | BAT; monopolar cells not for new plants above 20 kt/a chlorine (S1, BAT 1) | Not BAT under any circumstances (S2); chlor-alkali with mercury electrodes prohibited from 11 December 2017 (S3) | BAT only without asbestos (S2) |

S1 (3.3.4.3.6) states that caustic potash needs about the same specific electricity as caustic soda. In the mercury cell the
voltage at zero current is about 0.1 V higher, offset by the roughly 30 % better conductivity of KCl brine at 70 °C.

**Industrial use.** In 2012 most EU caustic potash still came from mercury cells; the two membrane plants had
capacities of at most 40 kt/a, while larger ones ran outside Europe (S1, 1.3). About 3-4 % of the EU-27 and EFTA chlorine
capacity was coupled to KOH (S1, 1.2). In the US, the Ashtabula KOH plant replaced mercury by membrane cells in 2020 (S12, p. 158).

**What mercury still does.** S3 lets sodium and potassium methylate and ethylate be made with mercury until 1 January 2028,
under conditions and without new plants. That exemption is for alcoholates, not for KOH.

**Speciality grades.** #1575 names mercury cells for these. S1 (p. 136) records concern of some producers about the
chloride of membrane KOH in batteries, solar cells and photography, and the opposite view of others that it can serve
every such market. S7 reaches 4 ppm KCl at 32 wt% KOH in the laboratory.

### D-001 Reference route: membrane cells with brine recirculation

Reasons: the only one of the three that is BAT, free of mercury and asbestos, and gives a low-chloride product
without salt crystallisation; the KCl-specific cell data found are all for it; chlor-alkali-1 supplies a tested model
structure. Price: an evaporator and very pure brine. Mercury and diaphragm cells stay in the coverage entry as variants
for comparison only.

## 4. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 50 kt/a KOH, 8000 h/a: 6.25 t/h, or 12.5 t/h of solution. Chlorine 31.6 kt/a* | ASSUMED: about twice the library's demand (section 1); its chlorine lies within the up to 40 kt/a of the EU membrane plants of 2012 (S1) |
| Geography | Generic industrial site in Europe, chlorine consumer next door | ASSUMED |
| Product | 50 wt% KOH in water | D-002 |
| Product limits | At most 50 mg/kg KCl, 1500 mg/kg Na, 2 mg/kg Fe, 0.3 mg/kg Ni | S13, one vendor's limits for the solution, taken as the target |
| Salt | potassium-chloride-1 product, or a purer grade | D-004. Salt used in cells: 98.5-99.5 % KCl, 0.2-0.6 % Na, 0.04-0.2 % Br (S1, Table 2.6) |
| Brine to the cells | About 260 g/l KCl, leaving at about 170 g/l* | S6 Example 1 (3.5 N fed, 2.3 N in the anode compartment). S4 and S9 use 280 g/l and deplete only 4-12 % |
| Brine purity | Ca + Mg at most 20 ppb; Sr 0.1-4 ppm; Ba 0.05-0.5 ppm; SiO2 10 ppm; iodine 0.1-0.2 ppm | S1 Table 2.4, typical membrane-cell limits, not specific to KCl: **ASSUMED to hold for KCl**. S6 and S7 only say to minimise Ca and Mg |
| Cell | Bipolar, 90 °C, 32 wt% KOH | S7 Example 1 (90 °C, 32 wt%), S5 (90 °C, 30-36 %) |
| Current density | Open: 3 kA/m² in S6 and S7, 6 kA/m² in chlor-alkali-1 | To be set with a supplier |
| Cell voltage | 3.0 V | **ASSUMED**: value of chlor-alkali-1 for NaCl at 6 kA/m². S6 Example 2 reached 3.00 V with KCl, but at 3 kA/m² |
| Current efficiency | 0.965 | ASSUMED as in chlor-alkali-1; within the KCl data of section 6 (94.4-97.5 % at 30-36 wt% KOH) |
| Evaporation | Two effects, 32 to 50 wt%, 0.625 t steam/t KOH* | **ASSUMED**: steam economy 1.8 of chlor-alkali-1 for NaOH (its D-010) |
| Chlorine | Cooled, dried with sulfuric acid, compressed gas at 400 kPa(a) | ASSUMED as in chlor-alkali-1; bromine see D-004 |
| Hydrogen | Cooled, wet, 140 kPa(a) | ASSUMED as in chlor-alkali-1 |

**Boundary**, gate to gate. Inside: salt dissolving, primary and secondary (ion exchange) brine purification,
rectifiers, cells, brine dechlorination and return, brine purge, KOH evaporation and cooling, chlorine cooling, drying
and compression, hydrogen cooling and compression. Outside: making the salt and utilities, chlorine liquefaction,
the chlorine absorption unit for upsets, use of chlorine and hydrogen, effluent treatment, storage beyond the day tank,
transport, flakes and potassium carbonate.

### D-002 Product: 50 wt% solution, no solid

S1 (1.4.4) names a 45-50 wt% solution as the most common form. 50 wt% is what the library's consumers of a solution use
(section 1). 45 wt% would save 0.22 t of evaporated water per t KOH* and is a variant; which one a site stores also
depends on its crystallisation temperature, for which no source was read. Rejected: flakes, because no library
consumer needs them and no open energy figure for the final concentration was found.

### D-003 Downstream options stay outside

- **Flakes or other solid**: evaporation of the 50 wt% solution in a further concentrator. S11 confirms the solid is made by
  heating and evaporating the solution.
- **Potassium carbonate**: 2 KOH + CO2 → K2CO3 + H2O, 0.812 t KOH per t K2CO3*. S11 calls it the most common product made
  from KOH. It deserves its own entry.

### D-004 Salt quality: sodium and bromide

**Sodium.** The 0.83 wt% NaCl of potassium-chloride-1 is 4.4 kg Na per t KOH*. With no way out except the product, a
50 wt% solution would hold about 2200 mg/kg Na*, above the 1500 mg/kg of S13. Either about a third of the sodium leaves with the
brine purge, or the salt holds at most about 0.57 kg NaCl per 100 kg KCl*. S1 (2.9) confirms for mercury cells that sodium in
the brine ends up in the KOH; how a membrane shares K and Na was not found. The purge costs KCl, so a recrystallised salt
is the likely answer (judgement). **To decide before a flowsheet.**

**Bromide.** S1 (2.9) gives about 0.2 % bromide in KCl salt against 0.002 % in NaCl. If all of it left as bromine, the
chlorine would carry 0.8-4.2 kg Br per t Cl2* for 0.04-0.2 % in the salt. S1 reports more corrosion and extra chlorine
purification as the result, and as remedies a salt limit, stripping bromine out of the brine, or distilling liquefied chlorine
(2.6.11.5). chlor-alkali-1 has none of these, so its chlorine section cannot be copied unchanged. The chlorine
consumer's bromine limit is **unknown**.

## 5. Process outline and theoretical balance

1. **Brine.** Salt is dissolved in dechlorinated return brine. Calcium and magnesium are precipitated, with potassium
   carbonate and KOH instead of the sodium chemicals (S10 names both for KCl brine), filtered, and polished by ion exchange.
2. **Electrolysis.** Chlorine forms at the anode; K⁺ and water pass the membrane; hydrogen and KOH form at the cathode.
3. **Depleted brine** is acidified, freed of chlorine and returned; a purge limits sulfate, chlorate and sodium.
4. **KOH** is evaporated from 32 to 50 wt% and cooled. The condensate returns to the process.
5. **Chlorine** is cooled, dried and compressed. **Hydrogen** is cooled and compressed.

Reactions:

- Anode: 2 Cl⁻ → Cl2 + 2 e⁻. Cathode: 2 H2O + 2 e⁻ → H2 + 2 OH⁻
- Overall: 2 KCl + 2 H2O → 2 KOH + Cl2 + H2
- Side reactions: OH⁻ that migrates back through the membrane forms oxygen at the anode, or hypochlorite and chlorate
  in the brine. S8 measured 2.0 vol% oxygen in the chlorine at 40 % KOH.

**Theoretical balance per t KOH, not a plant consumption.** Molar masses from the IUPAC 2021 abridged atomic weights (g/mol):
KCl 74.548, H2O 18.015, KOH 56.105, Cl2 70.90, H2 2.016. No losses, no side reactions.

| | mol/mol KOH | Arithmetic | t/t KOH | kt/a at 50 kt/a KOH |
|---|---|---|---|---|
| **In:** KCl | 1 | 74.548 / 56.105 | 1.3287 | 66.4 |
| H2O | 1 | 18.015 / 56.105 | 0.3211 | 16.1 |
| **Sum in** | | | **1.6498** | **82.5** |
| **Out:** KOH | 1 | | 1.0000 | 50.0 |
| Cl2 | 0.5 | 35.45 / 56.105 | 0.6319 | 31.6 |
| H2 | 0.5 | 1.008 / 56.105 | 0.0180 | 0.9 |
| **Sum out** | | | **1.6498** | **82.5** |

Per t Cl2 this is 2.10 t KCl, the stoichiometric figure S1 (3.3.1) gives.

**Charge.** One electron per KOH: 1000 / 56.105 = 17.824 kmol/t; × 96 485 C/mol / 3600 s/h = 26.801 kAh/kmol gives **477.7 kAh/t
KOH** (756 kAh/t Cl2).

**Other derived figures**

- Salt: 1.3287 / 0.9907 = 1.341 t/t KOH, 67.1 kt/a, 5.5 % of the 1217 kt/a (152.08 t/h, 8000 h/a) of potassium-chloride-1.
- Brine: 3.5 and 2.3 mol/l × 74.548 = 261 and 171 g/l. Ignoring the volume change, 17.824 / 1.2 = 14.9 m³ of feed brine per t KOH.
- Evaporation: 1/0.32 − 1/0.50 = 1.125 t water/t KOH; to 45 wt%, 1/0.32 − 1/0.45 = 0.903. Steam 1.125 / 1.8 = 0.625 t/t.
- Sodium: 1328.7 × 0.0083 / 0.9907 = 11.13 kg NaCl, × 22.990 / 58.440 = 4.38 kg Na per t KOH, in 2 t of solution 2190 mg/kg. The limit of
  1500 mg/kg allows 3.0 kg, so 1.38 / 4.38 = 31 % must leave otherwise, or the salt holds 7.63 kg NaCl per 1328.7 kg KCl = 0.57 %.
- Bromide: 2.103 t KCl/t Cl2 × 0.04 to 0.2 % = 0.8 to 4.2 kg/t (salt taken as KCl).
- Carbonate: 2 × 56.105 / 138.204 = 0.812.
- Consumers (section 1): 2010.45 kg/h × 7884 h; 1149.6 × 0.5 × 8000; 502.63 × 8000; 18.66 × 8000, from each entry's
  `lca/dataset.yaml`.

## 6. Energy

**Cells with KCl brine, measured in laboratory cells of patents.** DC = 477.7 kAh × voltage / current efficiency.

| Source | KOH | kA/m² | Voltage | Current efficiency | DC, kWh/t KOH* |
|---|---|---|---|---|---|
| S6 Example 2 (230 days) | 35 wt% | 3 | 3.00 V | 97.0 % | 1477 |
| S6 Example 1 (10 days) | 35 wt% | 3 | 3.15 V | 97.5 % | 1543 |
| S5 Example 4 (about 90 days) | 29-37 wt% | 2 | 3.12 V | 96.79 % | 1540 |
| S7 Example 1 (30 days) | 32 wt% | 3 | 3.35 V | 97.0 % | 1650 |
| S5 Examples 1-3 | 29.5-33.7 wt% | 2 | 3.65-3.79 V | 94.4-96.5 % | 1807-1918 |
| S4 Table I, Examples 2-6 | 305-476 g/l | 2 | 3.52-4.14 V | 97.5-87.2 % | 1725-2268 |
| S8 Example 13 | 40 % | 2 | 4.3 V | 94.3 % | 2178 |

The older cells have plain cathodes. Efficiency falls at high KOH strength in S4, a reason to stay at 32 wt% and evaporate.
S5 also warns that new composite membranes delaminate if they start above about 34 % KOH.

**Proposed figures for the later balance**

| Use | Per t KOH | Basis |
|---|---|---|
| Cells, DC | 477.7 × 3.0 / 0.965 = 1485 kWh | ASSUMED (section 4), close to the best KCl cell above |
| Cells, AC | 1485 / 0.97 = 1531 kWh, or 2423 kWh/t Cl2 | Rectifier efficiency 0.97 of chlor-alkali-1, ASSUMED. Inside S1's 2300-3000 |
| Auxiliaries | 177 × 0.6319 = 112 kWh | chlor-alkali-1's figure per t Cl2, ASSUMED; bromine removal not counted |
| Evaporation steam | 0.625 t | NaOH economy, ASSUMED. S1 (3.3.4.4) reports 0.4-1.5, median 0.7 t per t caustic for membrane plants |
| Brine heating, cooling | Not estimated | Needs KCl brine heat capacities |

At equal strengths, KOH and NaOH need the same water evaporated per tonne, so the steam figure carries over to first
order. The boiling-point rise and heat of dilution of KOH differ and are not accounted for.

At 3.35 V (S7) the DC demand would be 11 % higher than at 3.0 V: the voltage is the main energy uncertainty.

## 7. Allocation question

One reaction gives three products in fixed proportion, so the process cannot be subdivided at the cell. What
`docs/system-model.md` (section 2) says, step by step:

1. **Subdivision** works only outside the cell: evaporation belongs to KOH, drying and compression to chlorine, hydrogen cooling to
   hydrogen.
2. **Physical relationship by energy** does not apply, since KOH and chlorine are not fuels.
3. **Price rule**: economic allocation if the price ratio per kg is above 5, else mass. Hydrogen is 0.0180 / 1.6498 = 1.09 % of the
   output, just above the 1 % below which a co-product is left out, so its price would count. **No price was sourced.**
4. Not relevant (no CO2 co-product).
5. **A sector rule overrides steps 1-4.** The page names Euro Chlor's for chlor-alkali. It was not read here, and whether
   it covers KOH is **open**.

| | KOH | Cl2 | H2 |
|---|---|---|---|
| Mass shares of the contained products* | 60.6 % | 38.3 % | 1.1 % |

Mass must be that of the contained products, not of the 50 wt% solution, as chlor-alkali-1 (D-013) already decides.

**The salt is a separate question.** The Tier-0 estimate gives all KCl and reaction water to KOH, because the potassium is the reason
to buy it, and shares only power and steam by mass. chlor-alkali-1 shares everything by mass. By mass, KOH would carry 60.6 % of
the salt instead of 100 %, or 0.81 instead of 1.33 t/t KOH. The two entries must follow one rule before a dataset of
this folder replaces the estimate. **Proposal, for a person to decide**: keep the salt with KOH, share cell power by the rule of step 5
or 3, and subdivide the steam to KOH. The estimate also omits brine purification, the purge, auxiliary changes for bromine and
the sodium issue of D-004.

## 8. Hazards to carry forward

| Hazard | Evidence | Consequence for the design |
|---|---|---|
| **Chlorine** | Fatal if inhaled, strong oxidiser, heavier than air, very toxic to aquatic life (S14) | Slight vacuum or low pressure at the cells, detection, an absorption unit for upsets |
| **Hydrogen** | Explosive at 4-75 vol% in air, reacts violently with halogens (S14) | Keep the cathode gas above anode pressure as in chlor-alkali-1, hydrogen-in-chlorine analyser, area classification |
| **KOH solution** | Severe burns; ceiling limit 2 mg/m³; attacks aluminium, tin, lead and zinc with release of hydrogen; heats up with water (S14) | No such metals in contact, controlled dilution, eyewash and showers |
| **Bromine in chlorine** | More corrosion with KCl salt (S1, 2.6.11.5, 2.9) | Salt limit, material check of the wet and dry chlorine train |
| **Nitrogen trichloride** | Forms from nitrogen compounds in the brine, explosive (S1, 2.5.3.4) | Limit on nitrogen compounds; check any anti-caking agent in the salt (judgement) |
| **Chlorate** | Builds up in the brine and passes into KOH (S1, 2.9). The solubility of potassium chlorate in KCl brine was **not sourced** | Purge or chlorate destruction; check against crystallisation in cold brine |
| **Electricity** | Total cell current (current per cell × number of cells) of about 3.1 MA* at this capacity (477.7 / 0.965 × 6.25 t/h) | Isolation, stray-current protection |
| **Mercury** | Only when an old mercury plant is converted | Out of scope: new plant |

## 9. Open points and data needed for a Tier 2 entry

**Decisions for a person**

1. Accept the route, the capacity and the 50 wt% product.
2. Salt: purge the sodium or buy a purer salt (D-004). This may change potassium-chloride-1 or need a refining step.
3. Allocation rule, together with chlor-alkali-1 and the Tier-0 estimate (section 7).

**Data still missing**

1. Voltage, current density and efficiency of an industrial KCl membrane cell. A supplier's data sheet would settle the
   largest uncertainty.
2. Water carried through the membrane per K⁺. S1 (2.4.1) gives only the sodium value.
3. K/Na selectivity of the membrane and the fate of sodium, chlorate and sulfate, to size the purge.
4. Brine limits stated for KCl operation, in particular for iodine, sulfate and chlorate.
5. KCl solubility, density and heat capacity of KCl brine between 20 and 90 °C, and with NaCl present.
6. Vapour pressure, enthalpy and density of KOH solutions at 30-50 wt%, for the evaporator. Without them the duty is an estimate.
7. Bromide of the salt from potassium-chloride-1, and the limit of a chlorine consumer.
8. An open plant figure for power and steam per t KOH, kept apart from the design inputs, as a benchmark. **None was found.**
9. Prices of KOH, chlorine and hydrogen, or the sector rule.

**Property method** (proposal, ASSUMED, unqualified): Pitzer or electrolyte NRTL for K-Na-Cl-OH-water, ideal gas for the gases.
Core's cell model uses a specified voltage and efficiency, as in chlor-alkali-1; whether it accepts KCl has not been tested.

**World volume: not established.** S11 gives only the United States: about 270 kt made in 2015, understated because some makers
withheld their figures, and 217 kt used.

**Partial checks available**: S1's 2.10 t KCl/t Cl2 and its 2300-3000 kWh AC/t Cl2 for membrane plants. The latter covers mostly
sodium plants and is a plausibility range, not a validation.

## 10. Next bounded deliverable

Recommended: a **BFD with a balanced component material balance** (Milestone 3), adapted from chlor-alkali-1 with K, Na, Br and
sulfate as tracked components. Sections 4 to 6 are enough to start once the salt question is decided. The energy
balance should wait for data items 1, 2 and 6.

## 11. Status against #1575

| Acceptance item | Status |
|---|---|
| Check entries and issues, select the boundary | Entries checked, boundary proposed (sections 1, 4). Related issues **not checked** |
| Review references | Done for the sources of section 2; the licensed chapters were not read |
| Compare routes, find reusable operations | Sections 1 and 3 |
| Capacity, feeds, product, geography, boundary | Section 4, with unknowns listed |
| Select the next deliverable, benchmarks, gaps | Sections 9 and 10 |
| Review and accept the brief, update Project fields | **Open: needs a person** |
