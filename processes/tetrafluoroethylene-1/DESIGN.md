# Tetrafluoroethylene by pyrolysis of chlorodifluoromethane | design brief for #1594

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a balance of a
plant or an inventory. Abbreviations: TFE tetrafluoroethylene, HFP hexafluoropropene, HCFC-22 chlorodifluoromethane,
HFC-23 trifluoromethane, PFC-318 octafluorocyclobutane (c-C4F8), PFIB perfluoroisobutene. ASSUMED marks a choice or
estimate without a source. Figures marked * are calculated here, with the arithmetic in section 5 or 8.

## 1. Overlap check (2026-12-27)

No entry of `coverage.yaml`, no process folder, no registry chemical and no activity in `lci/` covered TFE, HFP or
HCFC-22. Needs are for 10 kt/a TFE.

| Library entry | Role | What it means here |
|---|---|---|
| hydrogen-fluoride-1 | HF for HCFC-22, only if that is made on site | 18.4 kt/a. HCFC-22 for 10 kt/a TFE needs 8.0 kt/a HF by stoichiometry*, 43 % of that plant |
| chloroform-chloromethane-chlorination (`lci/open`) | Chloroform, the carbon source of HCFC-22 | A Tier 0 estimate for the open background, not a process. 23.9 kt/a needed by stoichiometry* |
| chloromethane-1, chlor-alkali-1 | Feeds of that chloroform estimate | No direct link; chlor-alkali-1 also supplies the caustic soda of the wash |
| `pfsa-membrane` proxy (`lci/mappings.yaml`) | Counts a fluoropolymer membrane by its fluorine, as HF | The proxy says itself that the TFE step is missing and that it is low. A later TFE dataset could replace part of it; this brief changes nothing there |
| hydrogen-chloride-1 | Makes the same co-product, 33 wt% acid | 26.4 kt/a HCl; ours is 7.7 kt/a*, weaker and with traces of HF |
| chlorine-from-hcl-1 | Turns HCl back into chlorine | Takes dry HCl. Ours is aqueous and carries fluoride, so there is no direct link |
| chlorinated-residue-incineration-1 | Burns chlorinated residues and recovers acid | Designed for residues without fluorine; not shown to fit |
| utility-chiller | Chilled water at 6 °C | Too warm for the TFE columns, which need low-temperature refrigeration |

The issues #174, #306, #986, #1003, #1004, #1122, #1128 and #1343 named by #1594 were **not checked**: this work had no
access to GitHub issues.

## 2. Source register

All read 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no patent
clearance is implied. Patents were read as Google Patents text; no figure was checked on a scan. **Every performance value
below is a patent or laboratory example, not plant performance.**

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | [US 6 924 402 B2](https://patents.google.com/patent/US6924402B2/en), 2005 | Description, Examples 1-2, claims | Steam-diluted pyrolysis: conditions, conversion, selectivity, order of the units |
| S2 | [US 4 849 554 A](https://patents.google.com/patent/US4849554A/en), ICI, 1989 | Description, Table 1 | Older practice with and without steam; what limits it; a short-residence reactor |
| S3 | [US 2 551 573 A](https://patents.google.com/patent/US2551573A/en), Du Pont, 1951 | Description, examples (poor machine-read text) | Undiluted pyrolysis, tube materials, HF split-off |
| S4 | [US 5 672 784 A](https://patents.google.com/patent/US5672784A/en), 1997 | In part: description, Examples 1-3 | Undiluted pyrolysis in turbulent flow, PFC-318 formation |
| S5 | [US 3 221 070 A](https://patents.google.com/patent/US3221070A/en), 1965 | Description (poor machine-read text) | Separation train, HFP and HCFC-22 azeotrope, light ends |
| S6 | [CN 104016304 B](https://patents.google.com/patent/CN104016304B/en), 2015 | Machine translation: description, Embodiment 1 | Strength of the recovered acid |
| S7 | [US 3 446 858 A](https://patents.google.com/patent/US3446858A/en), Daikin, 1969 | In part: description | HFP from TFE in steam |
| S8 | [US 6 403 848 B1](https://patents.google.com/patent/US6403848B1/en), 2002 | In part: description | HFP from HFC-23 and TFE; heat effects |
| S9 | [US 3 009 966 A](https://patents.google.com/patent/US3009966A/en), Pennsalt, 1961 | In part: description | HFC-23 pyrolysis |
| S10 | [US 5 334 783 A](https://patents.google.com/patent/US5334783A/en), 1994 | In part: description | By-products of HCFC-22 pyrolysis; HFP routes |
| S11 | [Mühle et al., preprint acp-2021-857](https://doi.org/10.5194/acp-2021-857), 2021, CC BY 4.0 | In part: introduction, Table 1, results. The final paper was not read | PFC-318 emission factor, use of HCFC-22 as feedstock |
| S12 | [UNEP TEAP, September 2026, Volume 3](https://ozone.unep.org/system/files/documents/TEAP-reponse-to-decision-XXXVII-2.pdf) | In part: pp. 1-2, 12-13, 37-40 | HFC-23 from HCFC-22 manufacture and from its pyrolysis |
| S13 | [GHG Protocol, IPCC GWP values](https://ghgprotocol.org/sites/default/files/2024-08/Global-Warming-Potential-Values%20%28August%202024%29.pdf), August 2024 | Rows of three gases | AR6 GWP100 |
| S14 | [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/) | Gas-phase enthalpies of formation of six species | Heats of reaction |
| S15 | ILO/WHO safety cards [1779](https://inchem.org/documents/icsc/icsc/eics1779.htm) (TFE), [0049](https://inchem.org/documents/icsc/icsc/eics0049.htm) (HCFC-22), [1216](https://inchem.org/documents/icsc/icsc/eics1216.htm) (PFIB) | In full | Properties and hazards |
| S16 | [US 5 345 013 A](https://patents.google.com/patent/US5345013A/en), Du Pont, 1994 | In part: description | Explosive decomposition of TFE |
| S17 | [US 2 407 405 A](https://patents.google.com/patent/US2407405A/en), Du Pont, 1946 | In part: description | Oxygen limit |
| S18 | [US 2 737 533 A](https://patents.google.com/patent/US2737533A/en), Du Pont, 1956 | In part: description | Inhibitor classes |
| - | Ullmann's, Fluorine Compounds, Organic, [doi:10.1002/14356007.a11_349.pub3](https://doi.org/10.1002/14356007.a11_349.pub3) | **Not read here** (licensed); #1594 gives the locators: Sec. 4.1-4.2, pp. 18-20 | Nothing: no value is taken from it |
| - | An open process and life-cycle study of TFE (ChemEngineering 3 (2019) 77, [doi:10.3390/chemengineering3030077](https://doi.org/10.3390/chemengineering3030077)) | **Not read**: the servers gave no file. Worth a person's try, it may hold energy figures | Nothing |
| - | BREFs | None opened | Nothing |

**Doubts about the sources.** S1: its Tables 1 and 3 give different conversions for the same temperature and steam ratio (738 °C: 70 and
79 %), and its selectivities of 98 % are above what S2 says steam dilution reaches in practice. S6: its cracked-gas range has TFE at 15-25 and
HCl at 10-15 vol%, but the reaction makes two HCl per TFE, so the range is not used for a balance.

## 3. Route comparison

Balanced equations; the heats are for gases at 298 K, from S14*.

- **A, B**: 2 CHClF2 → C2F4 + 2 HCl, +120 kJ/mol TFE
- **C**: 2 CHF3 → C2F4 + 2 HF, +190 kJ/mol TFE
- **D1**: 3 C2F4 → 2 C3F6, -164 kJ/mol HFP
- **D2**: 3 CHClF2 → C3F6 + 3 HCl, +16 kJ/mol HFP
- **D3**: CHF3 + C2F4 → C3F6 + HF

| | A. HCFC-22 in steam | B. HCFC-22 undiluted | C. HFC-23 |
|---|---|---|---|
| Conditions | 730-760 °C, 0.01-0.2 s, 5-10 mol steam per mol, about atmospheric (S1) | About 700 °C in silver or platinum-lined tubes (S3); 768-786 °C at the tube wall (S4) | 700-1500 °C, best 900-1200 °C, 0.001-0.5 s, below atmospheric pressure (S9) |
| Conversion per pass | 65-81 % at 730-756 °C (S1). S2, on practice at about 80 mol% steam: 35-78 % | 28 %, and 50 % at half the pressure (S3); 28-38 % (S4) | Not recorded here |
| Selectivity | 95-99 % to TFE at 730-756 °C, 81 % at 780 °C (S1). S2, on practice: 75-95 % | 83 and 89 % to TFE (S3); 92-97 % to TFE and HFP together, HFP about 1 % (S4) | Mixture of TFE and HFP, set by the conditions (S9) |
| Heat supply | Superheated steam at 900-1000 °C carries it (S1) | Through the tube wall | Through the tube wall, hotter |
| Drawback | About 4 kg of steam per kg TFE*, dilute acid, some CO and HF from steam (S2) | Large recycle; carbon deposits, up to 20 % of the feed in S2's comparison tube | Carbon formation, hard temperature control (S8); HF instead of HCl |
| Co-product | Aqueous HCl | HCl, can be recovered less dilute | HF free of HCl (S9) |
| Feed | Bulk chemical; almost all feedstock HCFC-22 goes to TFE and HFP (S11) | Same | A by-product of HCFC-22 at 1-3 wt% (S12), too little to feed a TFE industry (judgement) |

S2 also shows an isothermal reactor with 1-50 ms residence time, undiluted: at 850 °C and 4.5 ms, 38 % conversion with 85 % to TFE and
8 % to HFP. It is an induction-heated laboratory element, so it stays a variant.

**HFP.** D1 in 60-95 mol% steam at 800-850 °C is described by S7. It is strongly exothermic, and undiluted it is often dangerous (S7). D2 needs a high HCFC-22
conversion, where by-products and carbon rise sharply (S2). D3 balances the endothermic cracking of HFC-23 against the heat released by TFE (S8).

### D-001 Route: A, HCFC-22 pyrolysis in superheated steam

- S1 is a worked example at 3.8 kg/h HCFC-22 with conversion, selectivity and the whole order of units. It is the best open example read.
- Steam gives high conversion and high selectivity together, supplies the heat without a hot wall, and S7 finds that it suppresses PFIB in the related TFE pyrolysis.
- Both A and B are in commercial use according to S2. **B is the named alternative**: it avoids the steam and the dilute acid but recycles about four times as much HCFC-22*.
- C is rejected as the basis: its feed is scarce and it needs the highest temperature.

Revisit if a plant energy balance of B or a source for steam use at scale is found.

### D-002 HFP: a minor by-product here, on-purpose HFP deferred

Under the selected conditions HFP is 1-2 % of the converted HCFC-22 (S1). It is counted as formed, not sold as a pure product.
Making HFP from TFE (D1) needs its own reactor, heat removal and distillation, and takes 1.0 kg TFE per kg HFP*. It is a **separate operation, deferred** to a later entry with TFE as its feed.

The small amount still matters: HFP and HCFC-22 form an azeotrope with 13 mol% HFP (S5; S4 gives about 0.15 mol per mol HCFC-22, the same), so taking the HFP out as that
azeotrope would drag 0.08 kg HCFC-22 per kg TFE* with it. S5 breaks it by absorbing the HCFC-22 in methanol. Letting HFP build up in the recycle is no free way out:
S1 finds that a feed with 4-5 mol% HFP lowers the TFE selectivity to 78-80 % and raises that to HFP to 15-18 %. A choice is open (section 10).

### D-003 Boundary: HCFC-22 is purchased

- Making it (CHCl3 + 2 HF → CHClF2 + 2 HCl) is a plant of its own, with its own HCl and an HFC-23 by-product of 1-3 wt% (S12). It belongs to the refrigerant family #1128.
- **The library has no HCFC-22 producer.** A later inventory of this process therefore starts with a gap for its main feed and stays preliminary.
- A way to bridge it later, in its own PR: an estimate proxy from the Tier 0 chloroform activity (1.381 kg/kg HCFC-22*) and hydrogen-fluoride-1 (0.463 kg/kg*). It would have to count the HFC-23,
  which can outweigh everything else (section 7).

### D-004 Reactor basis: S1 Example 1 for the conditions, a lower ASSUMED performance for the balance

Conditions: 745 °C, 7.55 mol steam per mol HCFC-22, 0.08 s. S1 reports 74.8 % conversion there, with 98.1 % to TFE, 1.3 % to HFP, 0.04 % to HFC-23 and 0.6 % to others.
For planning, **70 % conversion and 95 % selectivity to TFE are ASSUMED**: worse than S1 and at the upper end of the 75-95 % that S2 gives for practice. S1 lists no PFC-318, although S4 and S11 name it as the typical
by-product, so its share is ASSUMED too (section 5).

## 4. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 10 kt/a TFE, 8000 h/a: 1.25 t/h | ASSUMED. No plant size was read in an open source |
| Operation, geography | Continuous; generic site, next to the user of the TFE | ASSUMED, because TFE should be neither stored long nor shipped far |
| Product | TFE more than 99 % | S5. Polymer grades are purer; limits per impurity **unknown** |
| Product state | Liquefied, refrigerated, with inhibitor. Critical temperature about 33 °C (S16, S17) | Pressure, temperature, inhibitor and dose **open** |
| HCFC-22 | Liquefied gas, 99.9 % as in S1. Boils at -41 °C, 908 kPa at 20 °C (S15) | Specification of a supplier **unknown** |
| Steam | 530 °C, then superheated to 900-1000 °C, made from oxygen-free water | S1. Site steam pressure **open** |
| Reactor | 745 °C, 0.08 s, 7.55 mol/mol steam, about 100 kPa(a); HCFC-22 preheated to 200 °C | S1; pressure ASSUMED |
| Quench | With aqueous HCl, within 0.1 s | S1 claim 4 |
| Conversion, selectivity | 70 %; TFE 95, HFP 2, PFC-318 1.5, chlorotetrafluoroethane 1.2, CO 0.2, HFC-23 0.1 % of the carbon converted | ASSUMED (D-004) |
| HCFC-22 purge | 1 % of the unreacted HCFC-22 | ASSUMED |
| TFE loss in the light ends | 1 % of the TFE formed | ASSUMED |
| Utilities | Fuel or power for the superheater, steam, cooling water, low-temperature refrigeration, power for compression, nitrogen | Amounts **unknown** except the two lower bounds in section 5 |

**Boundary**, gate to gate. Inside: feed vaporising, steam superheating, pyrolysis, quench, acid recovery, caustic wash, drying, compression, distillation, HCFC-22 recycle, inhibitor dosing,
collection and destruction of vents and residues. Outside: making HCFC-22 and utilities, upgrading the acid, on-purpose HFP, polymerisation, storage beyond a small buffer, transport.

### D-005 Fluorinated vents and residues are destroyed inside the boundary

Light ends, purge and heavy residue go to a thermal oxidiser with a scrubber for HF and HCl. The gases have a GWP100 of 2000 to 14 600 (section 7) and the residue may hold PFIB, so neither can leave as an ordinary waste.
The destruction efficiency, the fuel and the scrubber effluent are **unknown**. chlorinated-residue-incineration-1 is not taken over, because it has no fluorine in its feed.

## 5. Quantities

Molar masses from the IUPAC 2021 abridged atomic weights (C 12.011, H 1.008, F 18.998, Cl 35.45, O 15.999), in g/mol: HCFC-22 86.465, TFE 100.014, HFP 150.021, HCl 36.458, HF 20.006,
HFC-23 70.013, PFC-318 200.028, C2HClF4 136.472, CO 28.010, H2O 18.015, chloroform 119.369.

**Stoichiometric minimum**, complete conversion, no by-products:

| kg per kg product | A, B: TFE from HCFC-22 | C: TFE from HFC-23 | D1: HFP from TFE | D2: HFP from HCFC-22 | HCFC-22 from chloroform |
|---|---|---|---|---|---|
| In | HCFC-22 2 × 86.465 / 100.014 = 1.7291 | HFC-23 1.4001 | TFE 1.0000 | HCFC-22 1.7291 | CHCl3 1.3805 + HF 0.4628 |
| **Sum in** | **1.7291** | **1.4001** | **1.0000** | **1.7291** | **1.8433** |
| Out | product 1 + HCl 2 × 36.458 / 100.014 = 0.7291 | product 1 + HF 0.4001 | product 1 | product 1 + HCl 0.7291 | product 1 + HCl 0.8433 |
| **Sum out** | **1.7291** | **1.4001** | **1.0000** | **1.7291** | **1.8433** |

**Planning estimate with ASSUMED selectivity, recycle and losses** (section 4). Per 100 mol HCFC-22 converted, the products are written as:

- 95 mol to TFE: 47.5 mol. 2 mol to HFP: 0.667 mol. 1.5 mol to PFC-318: 0.375 mol. All with one HCl per HCFC-22.
- 1.2 mol to C2HClF4 (2 CHClF2 → C2HClF4 + HCl): 0.6 mol. It stands for all chlorinated heavy ends, H(CF2)nCl; S10 names it as the main by-product.
- 0.2 mol to CO (CHClF2 + H2O → CO + HCl + 2 HF): 0.4 mol HF. 0.1 mol to HFC-23 (CHClF2 + HF → CHF3 + HCl): takes 0.1 mol of that HF, 0.3 mol is left.
- HCl: 100 - 0.6 = 99.4 mol. Water consumed: 0.2 mol.
- Reactor feed 100 / 0.70 = 142.86 mol; unreacted 42.86 mol, of which 1 % (0.429 mol) is purged and the rest returns. Fresh HCFC-22: 100.429 mol.
- TFE sold: 47.5 × 0.99 = 47.025 mol = 4703.2 g. Dividing by this gives the table.

| In, kg per kg TFE sold | | Out, kg per kg TFE sold | |
|---|---|---|---|
| Fresh HCFC-22 | 1.8463 | TFE sold | 1.0000 |
| Water reacted | 0.0008 | TFE lost with the light ends | 0.0101 |
| | | HCl | 0.7705 |
| | | HFP | 0.0213 |
| | | C2HClF4 (heavy ends) | 0.0174 |
| | | PFC-318 | 0.0159 |
| | | HCFC-22 purge | 0.0079 |
| | | HFC-23 | 0.0015 |
| | | HF | 0.0013 |
| | | CO | 0.0012 |
| **Sum** | **1.8471** | **Sum** | **1.8471** |

Element check in mol per 100 mol converted, in = out: C 100.429; F 200.857; Cl 100.429; H 100.829 (100.429 from the feed and 0.4 from water; out HCl 99.4, HCFC-22 0.429,
C2HClF4 0.6, HFC-23 0.1, HF 0.3). Oxygen 0.2 in as water and out as CO.

- **Recycle**: HCFC-22 to the reactor 1.8463 / 100.429 × 142.857 = 2.63 kg/kg, of which 0.78 kg/kg is recycle. At B's 38 % conversion and equal selectivity the unreacted part is (0.62/0.38) / (0.30/0.70) = 3.8 times as large.
- **Steam**: 7.55 × 142.857 × 18.015 / 4703.2 = 4.13 kg/kg.
- **Acid**: if all steam condenses with all HCl, the acid has 0.7705 / (0.7705 + 4.13) = 15.7 wt%. S6 reports about 15 % for Chinese plants, which agrees. Condensing part of the water first gives 31-32 wt% (S6): 2.41 kg of 32 % acid per kg TFE, with about 2.5 kg of slightly acid condensate left over.
- **Heat of reaction**: 2 × 481.58 - 658.56 - 2 × 92.31 = 119.98 kJ/mol, 1.20 MJ/kg TFE, 0.42 MW at 1.25 t/h. This is a lower bound: heating the feed and the steam is not in it.
- **Caustic**: 1 % HCl slip past the absorber (ASSUMED) takes 0.0085 kg NaOH/kg TFE; neutralising all HF would take 0.0026 more.

**Sensitivity of the HCFC-22 use**, without purge and loss: 1.763 kg/kg at S1's 98.1 %, 1.820 at 95 %, 2.083 at S3 Example I's 83 %, 2.305 at the 75 % that S2 gives as the low end.

At 10 kt/a: fresh HCFC-22 18.5 kt/a (2.31 t/h), HCl 7.7 kt/a, dilution steam 5.2 t/h.

## 6. Process outline

1. **Feed.** HCFC-22 is vaporised, mixed with the recycle and preheated. Steam is superheated separately and mixed in at the reactor inlet.
2. **Pyrolysis.** Short tubular reactor, nearly adiabatic. S1 uses Inconel; S3 uses silver, platinum lining, gold or carbon, and finds that iron, copper and a nickel alloy split off more HF.
3. **Quench.** Weak acid cools the gas at once, to stop TFE from forming PFC-318 and heavier compounds. S1 names carbon for the column.
4. **HCl recovery.** Partial condensation of the water, then absorption to about 31 wt% acid (S6). HF goes with the acid. S1 names rubber lining, S6 graphite or PTFE lining.
5. **Caustic wash**, about 4 % NaOH (S1), then **drying** over a solid or liquid drying agent (choice open; S5 uses a packed drying tower).
6. **Compression** in stages with cooling, kept oxygen-free; limits on pressure and temperature follow from section 8.
7. **Light ends column** (14-16 kgf/cm² gauge in S5): HFC-23 and other lights go overhead with part of the TFE. S5 recovers this TFE by washing the lights out with cold methanol.
8. **TFE column** (7.5-9 kgf/cm² gauge in S5): TFE overhead at more than 99 %, inhibitor added.
9. **Recovery columns** (4-5 kgf/cm² gauge in S5): heavy residue out at the bottom; HCFC-22 with some HFP overhead, then split into HCFC-22 and the azeotrope.
10. **Recycle and purge.** HCFC-22 returns to step 1. The purge, light ends and residue go to destruction (D-005).

Reusable operations: acid absorption (hydrogen-chloride-1), quench and acid recovery after combustion (chlorinated-residue-incineration-1), caustic supply (chlor-alkali-1).

## 7. Emissions and wastes a later inventory must count

GWP100 are IPCC AR6 values as listed by S13: HCFC-22 1960, HFC-23 14 600, PFC-318 10 200. The amounts are per kg TFE at 1.846 kg HCFC-22.

| Flow | Known | kg CO2-eq per kg TFE |
|---|---|---|
| PFC-318 to air | S11: 0.0031 kg emitted per kg feedstock HCFC-22, a world average inferred from the atmosphere, so abatement at some sites is in it. 5.7 g/kg TFE* | 58* |
| PFC-318 formed | 15.9 g/kg TFE (ASSUMED, section 5). S4 measured 16-19 g/kg TFE without steam and with almost no PFC-318 in the feed | 163 if all were vented* |
| HFC-23 formed in the pyrolysis | S12: about 1 kg per t HCFC-22, before abatement; data are poor. 1.8 g/kg TFE* | 27 if all were vented* |
| HCFC-22 losses | No source. Purge 7.9 g/kg TFE (ASSUMED) before destruction | 15 if all were vented*; 36 for each 1 % of the feed lost* |
| HFC-23 from making the HCFC-22 (upstream) | S12: typically 1-3 wt% of the HCFC-22, before abatement | 270 to 810 if all were vented*; belongs to the HCFC-22 entry |
| Other gases | S5 finds chlorotrifluoromethane and hexafluoroethane in the light ends; CO from steam (S2) | Not quantified |
| TFE losses | 10 g/kg to destruction (ASSUMED). S15: probably carcinogenic to humans | Not quantified |
| Aqueous HCl | 0.77 kg/kg as HCl; HF, dissolved organics and grade open. An acid nobody buys must be neutralised | - |
| Acid condensate, spent caustic | About 2.5 kg/kg condensate if 32 % acid is made*; sodium chloride and fluoride solution | - |
| Spent drying agent, methanol losses | **Unknown** | - |
| Heavy residue | 17 g/kg TFE as C2HClF4 (ASSUMED); H(CF2)nCl and PFIB in it. Destroyed | - |
| Oxidiser flue gas | CO2, HF and HCl after the scrubber, undestroyed fluorocarbons | **Unknown** |

**Consequence**: fluorocarbon losses of a few grams per kilogram decide the climate result, so a dataset without measured or permitted emission values would be little more than its assumptions.

## 8. Hazards to carry forward

| Hazard | Evidence | Consequence for the design |
|---|---|---|
| **Explosive decomposition of TFE** to carbon and CF4, also without air | S16: saturated vapour can explode at -16 °C and above when at 1.03 MPa or more, unsaturated vapour at 25 °C and 0.79 MPa. Sparks, hot surfaces or polymerisation can start it | **The light ends column of S5 runs above 1.03 MPa.** Its pressure, the compressors and the TFE hold-up need a decomposition study before any PFD; small inventory, separation distances, flame arrest |
| **Spontaneous polymerisation**, started by oxygen | S16, S17: at most 40 ppm oxygen for storage at room temperature. TFE that has met oxygen can also form peroxides (named by #1594; no open source read here) | Oxygen-free feed water, nitrogen inerting, oxygen analysers, no dead legs |
| **Inhibitor** | S18: terpenes work best among the older ones but form gums; thiols are toxic | Choose inhibitor and dose; remove it before polymerisation; keep it in reboilers where TFE boils out |
| **Fire and health, TFE** | S15: extremely flammable, explosive limits 10.5-59 vol% (calculated), autoignition 188 °C, probably carcinogenic, limit 2 ppm | Closed plant, gas detection |
| **PFIB**, an unwanted by-product | S15: exposure limit 0.01 ppm (short term), lung oedema may appear hours later, death possible | Minimise by dilution, short residence and fast quench; keep the heavy ends closed and at low hold-up, detect at the limit, destroy on site. It is never isolated or stored |
| **Hot HCl and HF** | S1, S3, S6 | Lined or carbon equipment in the wet acid section, corrosion-resistant alloy when hot; HF first aid and detection |
| **HCFC-22** | S15: suffocation; decomposes on hot surfaces to HCl, HF, phosgene and carbonyl fluoride | Leak detection at floor level |
| **HFP reaction heat** | -164 kJ/mol* (D1) | No long residence of hot TFE, no dead zones after the reactor |

Heats from S14, in kJ/mol of formation: HCFC-22 -481.58, TFE -658.56, HFC-23 -697.05, HFP -1151.7, HCl -92.31, HF -272.55. C: 2 × 697.05 - 658.56 - 2 × 272.55 = 190.4. D1 per mol HFP:
-1151.7 + 1.5 × 658.56 = -163.9. D2: -1151.7 - 3 × 92.31 + 3 × 481.58 = 16.1.

## 9. Property and model gaps

Components: HCFC-22, TFE, HFP, HFC-23, PFC-318, C2HClF4, PFIB, HCl, HF, CO, water, NaOH, methanol, nitrogen, inhibitor. Missing from the open sources read:

- a rate model with parameters: S8 only mentions a computer simulation. Equilibrium is not enough, since TFE reacts on to PFC-318 and HFP;
- VLE of TFE with HFC-23, HCFC-22 with HFP (only the azeotrope point of S5), HCFC-22 with PFC-318, and all of them with methanol;
- energy use, refrigeration load, stage counts, reactor size at scale;
- HCl and HF with water at the quench, including where the HF goes.

Method proposal (ASSUMED, unqualified): specified conversion and selectivity in the reactor, a cubic equation of state with fitted interaction parameters for the columns, an electrolyte model for the acid section.

**Benchmarks**: acid strength of S6 (used above); the pyrolysis tables of S2 and S4, which are not used as the basis; the PFC-318 factor of S11. No plant balance, energy figure or LCI dataset was found.

## 10. Open points for a person

1. Accept or change route, capacity, site and the ASSUMED performance (D-001, D-004).
2. Who makes the HCFC-22 (#1128), and whether its feedstock use fits the library's scope. It is an ozone-depleting substance under the Montreal Protocol; S11 notes that feedstock use is not restricted.
3. HFP: recycle it, recover it with methanol, or destroy it; and whether the on-purpose route gets its own entry (D-002).
4. An outlet for the acid with traces of HF: 7.7 kt/a HCl.
5. A plant permit or emission report for HFC-23, PFC-318 and HCFC-22 losses. S12 cites an environmental permit of a TFE plant (EPR/BU5453IY/V004), not read here.
6. Steam, fuel, power and refrigeration use.
7. TFE purity limits, storage state, inhibitor and dose.
8. Decomposition limits of TFE at the column and compressor pressures.
9. A taxonomy family for fluorinated organics. `chlorinated-organics` is used, for the feed.

## 11. Status against #1594

| Item of the issue | State |
|---|---|
| Existing entries checked, product and route boundary selected | Done for the repository (sections 1 and 3); related GitHub issues not checked |
| Design references with edition, access and read status | Done (section 2); Ullmann not read here |
| Industrial routes compared, reusable operations | Done (sections 3 and 6) |
| Capacity, feeds, product, geography, boundary | Proposed (section 4), partly ASSUMED |
| Next deliverable, benchmarks, model gaps | Proposed: a BFD with the balance of section 5, after open points 1, 3 and 8. Gaps in section 9 |
| Brief reviewed and accepted | **Open**, needs a person |
| Simulation basis: feeds, products, rates | Partly (sections 4 and 5) |
| Simulation basis: reactions, conversion, selectivity | Laboratory and patent examples only; no catalyst is used |
| Simulation basis: reactor | Type and window from S1 |
| Simulation basis: separation train | Order and pressures from S5; no splits |
| Simulation basis: utilities and energy | **Missing**, except dilution steam and heat of reaction |
| Simulation basis: property model | Proposed only |
| Simulation basis: wastes, materials, hazards | Listed (sections 6 to 8), mostly without amounts |
