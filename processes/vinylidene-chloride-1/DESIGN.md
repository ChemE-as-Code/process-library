# Vinylidene chloride via 1,1,2-trichloroethane | design brief for #1543

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a
balance of a plant or an inventory. Abbreviations: VDC vinylidene chloride (1,1-dichloroethylene), TCE
**1,1,2-trichloroethane** (not trichloroethylene), EDC ethylene dichloride, VCM vinyl chloride. ASSUMED marks a
choice or estimate without a source.

## 1. Overlap check (2026-12-27)

No entry of `coverage.yaml`, no process folder and no registry chemical covered VDC or its polymer PVDC.

| Library entry | Overlap | Consequence |
|---|---|---|
| ethylene-dichloride-1 | Makes the EDC feed (400 kt/a). TCE is its heavy by-product: 0.4 mol per 100 mol of chlorine, lumping all heavies (its DESIGN.md, reaction table) | Supplier of EDC. Its TCE is burnt, not sold |
| vcm-1 | TCE is again a by-product, in heavy ends of 16.8 kg/t VCM in all, so at most 5.0 kt/a at 300 kt/a VCM | Too little for this capacity (27.5 kt/a TCE needed, section 5), and incinerated there |
| chlorinated-residue-incineration-1 | Burns heavy ends of 78.4 wt% TCE and 21.6 wt% EDC | 7.0 kt/a of these heavy ends hold 5.5 kt/a TCE (its D-002): again too little, but a possible recovery case |
| chlor-alkali-1 | Chlorine gas and 50 wt% caustic soda from **membrane** cells | Supplies both. It has no diaphragm-cell liquor, see D-003 |
| ethyl-chloride-1 | Another chloroethane, also a brief | None |

Issues #174, #306, #603, #905, #907, #912 and #1213 are named by #1543. They were **not checked**: this work had
no access to GitHub issues.

## 2. Source register

All read 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no
patent clearance is implied. Patents were read as Google Patents text, which is machine-read: values whose digits
were missing or garbled there are used only where the scan was checked.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | US EPA (Sept. 1985), EPA-450/4-84-007k, [PDF](https://www.epa.gov/sites/default/files/2020-11/documents/vinylidene_chloride.pdf) | In part: pp. 5-19 | Process outline (pp. 10-13), properties (Table 1, p. 6), emission factors (Table 2, p. 14). US government report |
| S2 | [US 3 344 197](https://patents.google.com/patent/US3344197A/en), Reiche et al., 1967 | In full; the page with cols. 5-6 checked on the scan | TCE from EDC with ethylene: example (cols. 4-5) |
| S3 | [US 3 919 337](https://patents.google.com/patent/US3919337A/en), Gordon and Theodore, 1975 | In part: description, Example I | TCE from EDC without ethylene |
| S4 | [US 2 174 737](https://patents.google.com/patent/US2174737A/en), Coleman and Moore, 1939 | In full | TCE from EDC under light |
| S5 | [US 1 944 306](https://patents.google.com/patent/US1944306A/en), Still, 1934 | In part: description | TCE from VCM |
| S6 | [US 5 382 727](https://patents.google.com/patent/US5382727A/en), Taylor et al. (PPG), 1995 | In part: background, example headings | TCE from VCM: known chemistry only |
| S7 | [US 3 984 489](https://patents.google.com/patent/US3984489A/en), Mogford (Dow), 1976 | In full; cols. 3-4 checked on the scan | Caustic step: conditions, example (col. 3), inhibitor |
| S8 | [US 3 290 398](https://patents.google.com/patent/US3290398A/en), Richtzenhain and Riegger (Feldmühle), 1966 | In full | Caustic step at lower temperature, Examples 1-4 |
| S9 | [US 4 000 204](https://patents.google.com/patent/US4000204A/en), Walraevens and Devos (Solvay), 1976 | In part: description, Examples 1-3 | Dichloroacetylene limit and removal |
| S10 | [US 3 993 705](https://patents.google.com/patent/US3993705A/en), McColl and Pugh (ICI), 1976 | In part: description, one result | Chloroacetylenes: hazard, removal with hydrosulphide |
| S11 | Milchert et al. (1995) Ind. Eng. Chem. Res. 34(6), doi:10.1021/ie00045a025 | **Abstract only** ([OSTI 178380](https://www.osti.gov/biblio/178380)) | Caustic step: optimum in a laboratory study |
| S12 | [US 4 225 519](https://patents.google.com/patent/US4225519A/en), Reinhardt (PPG), 1980 | In full | Gas-phase catalytic step, Table I |
| S13 | [US 3 870 762](https://patents.google.com/patent/US3870762A/en), Stacey and Tribbeck (ICI), 1975 | In full, on the scan | Gas-phase catalytic step |
| S14 | [US 3 760 015](https://patents.google.com/patent/US3760015A/en), Berkowitz, 1973 | In part: description, Example 1 | Gas-phase step over sodium chloride |
| S15 | [US 9 732 017](https://patents.google.com/patent/US9732017B2/en), Wlassics et al. (Solvay), 2017 | In part: background | Yield and salt burden of the caustic route |
| S16 | ILO/WHO International Chemical Safety Cards [0083](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0083&p_version=2) (VDC), [0080](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0080&p_version=2) (TCE), [1426](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=1426&p_version=2) (dichloroacetylene) | In part: hazard and limit fields | Hazards |
| S17 | NIST Chemistry WebBook, SRD 69, doi:10.18434/T4D303, gas-phase data of [VDC](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75354&Mask=1) and [TCE](https://webbook.nist.gov/cgi/cbook.cgi?ID=C79005&Mask=1) | In part: formation enthalpies | Heat of the gas-phase step |
| S18 | Kováč, Svoboda, Ondruš (1985) Chem. Zvesti / Chem. Papers 39(6) 729-736 | **Abstract only** ([HERO 5439991](https://hero.epa.gov/hero/index.cfm/reference/details/reference_id/5439991)); the journal's site refused access | Where VLE data exist |
| - | Ullmann's, Chloroethanes and Chloroethylenes, doi:10.1002/14356007.o06_o01.pub2 | **Not read here** (licensed); the issue's locators only | Nothing: no value is taken from it |
| - | LVOC BREF (2017), doi:10.2760/77304 | **Not read here**; cited through ethylene-dichloride-1 and vcm-1 | TCE as an EDC by-product |
| - | IARC Monographs vol. 119; ATSDR profile of 1,1-dichloroethene; NIOSH Pocket Guide | **Not read**: the sites refused access | Nothing |

## 3. Route comparison

Derived figures (marked *) are calculated in section 7.

**Step 1, 1,1,2-trichloroethane**

| Route | Conditions | Conversion and selectivity | Chlorine and by-products |
|---|---|---|---|
| A. EDC + Cl2, a little ethylene (S2) | Liquid EDC/TCE, 245 °F (391 K), 35 psig (343 kPa(a)); 0.1-0.3 mol ethylene per mol Cl2 | Chlorine essentially all consumed. TCE recovered: 86 mol%* of the C2 fed. TCE among the products in the reactor liquid: 95 mol%* | One HCl per substitution. Tetra- and pentachloroethane. Oxygen and iron chloride inhibit |
| B. EDC + Cl2, thermal (S3) | 260-300 °F (400-422 K), 50-90 psig (446-722 kPa(a)) | Example I: 93 %* of the chlorine used, 93 mol%* selectivity, 27 %* of the EDC converted. The patent states above 90 % chlorine conversion and above 80 % yield | As A, plus unreacted chlorine in the HCl |
| C. EDC + Cl2 under light (S4) | Liquid, about 70 °C | 62 % yield in a semi-plant run, up to 90 % in the laboratory | As A; lamps in the reactor |
| D. VCM + Cl2 (S5, S6) | Liquid TCE; iron borings, FeCl3 or radical initiation | **No yield read** in an open source | Addition: no HCl in the main reaction. Needs finished VCM |

**Step 2, vinylidene chloride**

| Route | Conditions | Conversion and selectivity | Chlorine and by-products |
|---|---|---|---|
| E. Caustic soda, liquid phase | S1 (p. 11): about 100 °C, 5-10 wt% NaOH, 2-10 % excess. S7: 90-120 °C, 15-35 psig (205-343 kPa(a)). S8: 68-90 °C, 12 wt% NaOH. S11: 70-80 °C, 10 wt% NaOH, NaOH/TCE 1.1 | Sources **disagree on yield**: 85-90 % (S1), about 90 % (S15), 97.5 mol% (S11, laboratory), 98 % (S9 Example 3, batch), 99 %* on fresh TCE (S7 example). Per pass 80 %* (S7) | One chlorine per molecule lost as NaCl. Traces of mono- and dichloroacetylene |
| E'. Milk of lime | 5-20 % Ca(OH)2 suspension (S8) | None read | CaCl2 brine and solids |
| E''. Diaphragm-cell liquor | None read in an open source | None read | Would recycle the salt to the brine system |
| F. Gas phase, catalytic | S12 Table I: 415-450 °C, 41-53 psig, caesium salts on silica gel. S13: 125-275 °C, chlorides of K, Rb or Cs on silica, dilute feed | **Conflict**: S12 34-41 % selectivity at 41-95 % conversion; S13 77-92 wt% VDC in the organic product (Examples 1-10), 99 % conversion at 250 °C (Example 4), in small tubes with diluted feed, one run of 100 h | HCl recovered dry. cis- and trans-1,2-dichloroethylene are the rest |
| G. Gas phase, thermal or over NaCl | S14: 300-500 °C. S13 (background): 425-500 °C | S14: about 50 % VDC at full conversion. S13: not more than 50 wt% of the dichloroethylenes | As F |

S15 names the salt as the drawback of the caustic route. Fate of the chlorine atoms per molecule of VDC, by
stoichiometry only. The rows with A use the ethylene co-feed of the design case in section 5 (0.7179 EDC and 1.2821 Cl2
per VDC); the EDC-only reference case is listed for comparison:

| Combination | Chlorine atoms fed | In VDC | As HCl | As NaCl |
|---|---|---|---|---|
| **A + E, selected, with ethylene co-feed** | 4 (EDC 1.4359, Cl2 2.5641) | 2 | 1 | 1 |
| A + E, reference case, EDC only | 4 (EDC 2, Cl2 2) | 2 | 1 | 1 |
| A + F, with ethylene co-feed | 4 (EDC 1.4359, Cl2 2.5641) | 2 | 2 | 0 |
| D + E | 3 (VCM 1, Cl2 2) | 2 | 0 | 1 |

The co-feed changes where the chlorine comes from, not where it goes: ethylene brings none, so Cl2 supplies the
difference of 0.5641 atoms.

### D-001 Route: A followed by E

Selected: **ethylene-assisted liquid-phase chlorination of EDC, then liquid-phase dehydrochlorination with dilute
caustic soda.**

- S1 (p. 10) describes caustic dehydrochlorination as the route of the US producers, and S15 calls the
  alkaline route the commercial one. No plant was found using F or G.
- F and G lose at least half of the TCE to 1,2-dichloroethylenes in the pressurised data of S12 and in S14. The
  better figures of S13 come from diluted laboratory feeds and conflict with S12.
- A has an example with rates and compositions for all main streams. D has no open yield, and it consumes
  a finished monomer.
- Price: one mole each of NaOH and NaCl per mole of VDC, and a brine to treat.

Revisit F if a second source confirms S13 at industrial partial pressure, and D if an open yield is found.

### D-002 TCE is made inside the boundary

The TCE that the library's EDC and VCM plants make as a by-product is too little (section 1), and no
entry sells TCE. S1 (p. 10) reports that US plants took it from other chlorination units, so bought or
recovered TCE is a variant.

### D-003 Reagent: 50 wt% caustic soda diluted on site to 10 wt%

chlor-alkali-1 has membrane cells and sells 50 wt% caustic, so the cell liquor named in #1543 has no source in
the library. 10 wt% is the upper end of S1's range and the value of S11. S8 prefers not to exceed 26 %.

## 4. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 20 kt/a VDC, 8000 h/a: 2.5 t/h | ASSUMED, a round number; no open plant size was read |
| Geography | Generic site, Europe, beside a chlor-alkali and EDC plant | ASSUMED |
| EDC | ethylene-dichloride-1 product, 99.7 mol% (0.09 mol% chloroethane, 0.02 mol% TCE), liquid, 300 kPa(a), 313 K | Library, process.yaml of that entry |
| Chlorine | chlor-alkali-1 dry gas, 400 kPa(a), 0.81 wt% O2 | Library. **Oxygen inhibits step 1 (S2)**; S3 tolerates minor amounts. The effect is unknown |
| Ethylene | Polymer grade (ethylene-1), 0.22 mol per mol Cl2* (feed balance in section 5) | S2 example |
| Caustic soda | 50 wt% from chlor-alkali-1, diluted to 10 wt%, 3-10 % molar excess | S7* (3 %), S11 (10 %), D-003 |
| Step 1 | 391 K, 343 kPa(a), reactor liquid about 18 wt% TCE and 81 wt% EDC, EDC recycled | S2 example |
| Step 2 | About 373 K, 25 psig (274 kPa(a)), TCE recycled, nitrogen purge | S7 example; purge S1 (p. 11) |
| Product | At least 99.8 wt% VDC, liquid | ASSUMED; the impurities S1 (p. 5) lists for commercial grades add up to about 0.19 wt% |
| Dichloroacetylene | Below 50 ppm by weight | S9 (at most about 70, preferably below 50) |
| Inhibitor | About 200 ppm MEHQ in the product | S1 (p. 5) |
| Product state | Under nitrogen, 300 kPa(a), 278 K | ASSUMED |
| Water, acidity, peroxide and oxygen limits | **Unknown**: to be agreed with a polymer user | Open |

**Boundary**, gate to gate. Inside: both reactions, EDC and TCE recovery and recycle, HCl gas cleaning up to a
dry gas at the gate, caustic dilution, brine stripping, VDC drying, distillation and inhibition, vent collection.
Outside: making the feeds and utilities, use of the HCl, brine and wastewater treatment, incineration of vents
and heavy ends, storage beyond the day tank, transport, polymerisation.

## 5. Process outline and theoretical minimum

1. **Chlorination.** Chlorine, fresh and recycled EDC and a little ethylene enter the bottom of a liquid EDC/TCE
   pool. HCl leaves as gas; its EDC is condensed and absorbed in TCE (S2).
2. **TCE recovery.** A first column returns EDC. A second takes TCE overhead from tetra- and pentachloroethane (S2).
3. **Dehydrochlorination.** TCE and dilute caustic are dispersed in each other; VDC, water and unreacted TCE
   leave as vapour, brine from the bottom (S7).
4. **Brine stripping.** Steam strips the organics from the brine before it leaves (S1, p. 11).
5. **Drying and distillation.** Water is removed, VDC goes overhead and TCE leaves as bottoms, is stripped of
   lights and recycled (S7, col. 3).
6. **Inhibition and storage** under nitrogen.

S1 (p. 13) states the last split the other way round, TCE overhead and VDC as bottoms. That contradicts the boiling
points (VDC 31.6 °C, S1 Table 1; TCE 113.5 °C, S14) and S7, so it is taken as an error of S1.

Main reactions:

- R1: C2H4Cl2 + Cl2 → C2H3Cl3 + HCl
- R2: C2H4 + 2 Cl2 → C2H3Cl3 + HCl (the ethylene feed, overall)
- R3: C2H3Cl3 + NaOH → C2H2Cl2 + NaCl + H2O
- R1 + R3, without ethylene: C2H4Cl2 + Cl2 + NaOH → C2H2Cl2 + HCl + NaCl + H2O

Side reactions: C2H3Cl3 + Cl2 → C2H2Cl4 + HCl; C2H2Cl4 + Cl2 → C2HCl5 + HCl; tetrachloroethanes with caustic,
C2H2Cl4 + NaOH → C2HCl3 + NaCl + H2O; then C2HCl3 + NaOH → C2Cl2 + NaCl + H2O, the origin of dichloroacetylene
according to S9.

**Theoretical minimum per kg VDC, not a plant consumption.** Complete conversion, no side reactions, no losses, NaOH
without excess. Molar masses from the IUPAC 2021 atomic weights (g/mol): VDC 96.938, TCE 133.396, EDC 98.954,
C2H4 28.054, Cl2 70.90, NaOH 39.997, HCl 36.458, NaCl 58.440, H2O 18.015.

*Design case: ethylene co-feed at the section 4 ratio, 0.22 mol C2H4 per mol Cl2.* Of each mole of TCE, x comes from
ethylene by R2 and 1 − x from EDC by R1. The chlorine used is (1 − x) + 2x = 1 + x, so

x / (1 + x) = 0.22, x = 0.22 / 0.78 = 0.2821.

Overall, (1 − x) R1 + x R2 + R3:

0.7179 C2H4Cl2 + 0.2821 C2H4 + 1.2821 Cl2 + NaOH → C2H2Cl2 + HCl + NaCl + H2O

Atoms on each side: C 2, H 5, Cl 4, Na 1, O 1. Each mass is mol × M / 96.938.

| Stream | mol/mol VDC | kg/kg VDC | kt/a at 20 kt/a VDC |
|---|---|---|---|
| **In:** EDC | 0.7179 | 0.7329 | 14.7 |
| Ethylene | 0.2821 | 0.0816 | 1.6 |
| Cl2 | 1.2821 | 0.9377 | 18.8 |
| NaOH (100 %) | 1 | 0.4126 | 8.3 |
| **Sum in** | | **2.1648** | **43.3** |
| **Out:** VDC | 1 | 1.0000 | 20.0 |
| HCl | 1 | 0.3761 | 7.5 |
| NaCl | 1 | 0.6029 | 12.1 |
| H2O | 1 | 0.1858 | 3.7 |
| **Sum out** | | **2.1648** | **43.3** |

The intermediate is 1.3761 kg TCE per kg VDC (27.5 kt/a), 28 % of it from ethylene. All ethylene fed is taken as
reacted to TCE. In the S2 example some leaves with the HCl (section 7): with only the reacted part, 0.195 mol per mol Cl2,
the feeds would be 15.5 kt/a EDC, 1.4 kt/a ethylene and 18.2 kt/a Cl2, plus the 0.2 kt/a of ethylene lost.

*Reference case: EDC only.* All TCE by R1 (x = 0), not the selected feed.

| In | kg/kg | kt/a | Out | kg/kg | kt/a |
|---|---|---|---|---|---|
| EDC | 1.0208 | 20.4 | VDC | 1.0000 | 20.0 |
| Cl2 | 0.7314 | 14.6 | HCl | 0.3761 | 7.5 |
| NaOH (100 %) | 0.4126 | 8.3 | NaCl | 0.6029 | 12.1 |
| | | | H2O | 0.1858 | 3.7 |
| **Sum** | **2.1648** | **43.3** | **Sum** | **2.1648** | **43.3** |

The co-feed replaces 5.8 kt/a of EDC by 1.6 kt/a of ethylene and 4.1 kt/a of chlorine. TCE, NaOH, HCl, NaCl and water
stay the same, so the brine below holds for both cases.

**Brine at 10 wt% NaOH and 10 % excess.** NaOH 0.4126 × 1.1 = 0.4539 kg, in 4.539 kg of solution. Brine =
4.539 + 1.3761 (TCE) − 1.0000 (VDC) = 4.915 kg/kg with 0.6029 / 4.915 = 12.3 wt% NaCl. S11 reports 13 wt% NaCl for the
same concentration and ratio; part of the water leaves with the VDC there. With 5 wt% NaOH the brine is 9.45 kg/kg.

## 6. Links, utilities and wastes

Feed quantities and supplier shares are the theoretical minimum of the design case of section 5 at 20 kt/a VDC; real
consumption will be higher.

| Stream | Link or treatment | State of knowledge |
|---|---|---|
| EDC | ethylene-dichloride-1: 14.7 kt/a, 3.7 % of its 400 kt/a (EDC only: 20.4 kt/a, 5.1 %) | Grade fits; TCE in it is harmless |
| Chlorine | chlor-alkali-1: 18.8 kt/a, 19 % of its 100 kt/a (EDC only: 14.6 kt/a, 15 %) | Oxygen content to be checked against step 1 |
| Ethylene | ethylene-1: 1.6 kt/a, 0.16 % of its 1000 kt/a (EDC only: none) | Polymer grade fits; oxygen limit to be checked against step 1 |
| Caustic soda | chlor-alkali-1, 50 wt%: 8.3 kt/a NaOH, 7.3 % of its 113 kt/a (14 104 kg/h, 8000 h/a); 9.1 kt/a, 8.0 %, at 10 % excess. The same in both cases | Dilution water needed: 4 kg per kg of 50 wt% solution |
| HCl gas | Candidates: oxychlorination as in vcm-1 (which is balanced and buys none today), chlorine-from-hcl-1, absorption to acid | S2 gives 89 mol% HCl, 7 % EDC, 3 % ethylene after its condenser. Organics must be removed for most uses |
| Brine | Steam stripped, then to wastewater treatment, or to a chlor-alkali brine system after removal of organics | S11: 0.07 wt% NaOH left. No open limit for reuse was read |
| Reactor purge and column vents | Incineration with HCl scrubbing; chlorinated-residue-incineration-1 as a pattern | S1 Table 2, uncontrolled: 6.2 and 0.7 kg VDC per t VDC; at least 98 % reduction by incineration |
| Heavy ends of step 1 | Same incinerator, or trichloroethylene/perchloroethylene production | About 5 mol% of the products are tetra- and pentachloroethane* |
| 1,2-Dichloroethylenes, trichloroethylene | With the lights and heavies of step 2 | S8 Example 3: 0.6 and 6.2 % of a crude VDC from a feed with 6 % tetrachloroethanes |

Utilities needed: steam for the EDC, TCE and VDC columns and the brine stripper, cooling water, brine or chilled
water for the VDC condensers and vents, power, nitrogen. **No open figure for any consumption was found**, so none is
given. The EDC recycle, about 8 kg per kg of fresh EDC in S2 (12 600 / 1492), makes the first column the likely
largest steam user (judgement, not a calculation).

Materials: S2 uses a nickel-clad chlorinator and iron downstream if the liquid is free of chlorine. S1 (p. 16) warns that
moisture makes leaking chlorinated streams corrosive.

## 7. Derived numbers

- **S2 example** (lb/h): EDC 1492 / 98.954 = 15.08 lbmol; ethylene 163 / 28.054 = 5.81; chlorine 1844 / 70.90 =
  26.01; TCE about 2400 / 133.396 = 17.99. TCE on C2 fed: 17.99 / (15.08 + 5.81) = 86 %. Ethylene per chlorine:
  5.81 / 26.01 = 0.22. The roughly 2 mol% ethane in the ethylene is neglected.
  Ethylene lost: the gas has 3.16 mol ethylene per 89.11 mol HCl, 0.0355. With s mol of HCl formed, chlorine used is
  s + (5.81 − 0.0355 s) = 26.01, so s = 20.94, and 0.74 of the 5.81 lbmol leave unreacted. Reacted ethylene per chlorine:
  5.07 / 26.01 = 0.195.
  Reactor liquid: 18.0 wt% TCE, 1.06 wt% tetra- and 0.02 wt% pentachloroethane, in mol 0.1349 : 0.0063 : 0.0001,
  so 95 % TCE. **The example does not close**: 15 377 lb/h × 0.18 = 2768 lb/h TCE leave the reactor against 2400
  recovered plus at most about 126 in the EDC recycle. The 86 % is therefore a low estimate.
- **S3 Example I** (lb/h): product 231 with 31.10 % TCE, 2.64 % tetra-, 0.16 % pentachloroethane = 0.539, 0.0363 and 0.0018
  lbmol. Selectivity 0.539 / 0.577 = 93 %. Chlorine used (0.539 + 2 × 0.0363 + 3 × 0.0018) / (47 / 70.90) = 93 %.
  EDC converted 0.577 / (215 / 98.954) = 27 %. Organics in the gas are neglected.
- **S4**: 24 720 / 133.396 over 29 440 / 98.954 = 62 %, as the patent states.
- **S7 example** (mol/h): 108.6 TCE and 112.0 NaOH fed; 107.9 VDC and 26.9 TCE leave. More C2 leaves than 108.6, so
  108.6 is read as the **fresh** feed with 26.9 recycled (our reading). Per pass 107.9 / (108.6 + 26.9) = 80 %; on fresh
  TCE 107.9 / 108.6 = 99 %; NaOH excess 112.0 / 108.6 − 1 = 3 %.
- **Pressures**: (psig + 14.696) × 6.8948 kPa. **Temperatures**: (°F − 32) / 1.8 + 273.15 K.
- **Gas-phase step**, C2H3Cl3 → C2H2Cl2 + HCl at 298 K: 2.0 − 92.31 − (−148.0) = **+58 kJ/mol** (S17, reviewed values;
  HCl −92.31 as in ethyl-chloride-1's DESIGN.md). Uncertainty of the TCE value ± 4 kJ/mol. Endothermic, so F and G
  need fired or steam heat. The heat of R3 in solution is not calculated.

## 8. Hazards to carry forward

| Hazard | Evidence | Consequence for the design |
|---|---|---|
| **Chloroacetylenes** (mono- and di-) | Toxic and explosive (S10). Dichloroacetylene: do not expose to friction or shock (S16, 1426). S8 (Examples 3, 4) found 0.01-0.15 % mono- and 0.01 % dichloroacetylene in crude VDC; S9 (Table I) 0.14 and 0.24 g/kg without an additive | Nitrogen purge of the reactor (S1), low tetrachloroethanes in the TCE (S9), sulfite or hydrosulphide treatment (S9, S10: 89 % less dichloroacetylene). #1543 links them to high caustic strength: **no open source read confirms a limit** |
| **Peroxides** | VDC and air form a violently explosive peroxide, which also starts polymerisation (S1, p. 5; S16) | Exclude air, nitrogen blanket, inhibitor, peroxide test |
| **Polymerisation** | Started by heat, oxygen, sunlight, copper or aluminium (S16). Heat −75.3 kJ/mol (S1, Table 1). Vapour is not inhibited and can block vents (S16) | Inhibitor in reactor and columns: S7 uses 50-1500 ppm of a dialkylamine that survives caustic. Relief lines need review |
| **Copper alloys and aluminium** | Both start polymerisation (S16). Formation of copper acetylides from chloroacetylenes is an **open point**, no source read | No copper, copper alloy or aluminium in contact with VDC |
| **Flammability** | Boils at about 32 °C. Flammable range 5.6-16 vol% (S1 Table 1, S16); S1's text (p. 5) says 7 %. Flash point: −28 °C closed cup and −16 °C open cup (S1 Table 1), −25 °C closed cup (S16), about −15 °C (S1, p. 5) | Use the lower limits. Area classification, vapour detection |
| **Toxicity** | VDC: TLV 5 ppm, not classifiable as a human carcinogen (A4), MAK 2 ppm. TCE: TLV 10 ppm, skin, animal carcinogen (A3) (S16) | Closed sampling, sealed pumps. Check current legal limits |
| **TCE with strong base** | Reacts with fire and explosion hazard (S16, 0080) | This is the wanted reaction: control caustic feed, mixing and heat removal |
| **Chlorine, HCl** | Feed and by-product | Chlorine analyser on the HCl gas (S2), absorber, dry service |

## 9. Property and model gaps

- **VLE of chlorinated C2.** Needed: VDC with TCE, EDC, cis- and trans-1,2-dichloroethylene, trichloroethylene and
  dichloroacetylene; EDC with TCE. S18 measured VDC with trans-1,2-dichloroethylene at 101.3 kPa and the vapour pressure
  of VDC at 100-311 kPa; the paper is still to be read. No data for VDC with TCE were found. S9 notes that dichloroacetylene boils close to
  VDC, so ordinary distillation does not remove it easily.
- **Brine phase.** NaOH/NaCl/water with traces of organics, and LLE of VDC and TCE with it: an electrolyte model and
  salting-out data are missing. S1 (Table 1) gives only solubilities in pure water.
- **Kinetics.** S8 describes a rate limited by dispersion. No rate law, for either step, was read.
- **Method proposal:** Peng-Robinson or NRTL with an ideal gas for the organics (ASSUMED, unqualified) and a stated split
  for the brine until data are found.

**Benchmarks.** No open mass or energy balance of a whole VDC plant and no open LCI dataset was found. Usable for partial checks:
the uncontrolled emission factors of S1 (Table 2), the example streams of S2 and S7, and the 13 wt% NaCl brine of S11. Those
used as a design basis are not independent validation. S1 itself warns against using its factors for one plant.

**World volume: not established.** A figure for 2012 seen in a search extract of IARC volume 119 is attributed there to
"Dreher et al., 2014", which may be the encyclopedia. The monograph could not be opened, so the figure is not used.

## 10. Next bounded deliverable

Recommended: a **BFD with a balanced component material balance** of the route of D-001 (Milestone 3), with no energy
figures. Sections 4, 5 and 7 are enough to start. A sourced inventory or balanced PFD should wait for:

1. a second source for the TCE yield of step 1 and a closed balance of it;
2. the reason for the 85-99 % spread of the step 2 yield, first from the full text of S11;
3. VLE of VDC with TCE and the 1,2-dichloroethylenes, first from S18;
4. a destination for the HCl gas and for the brine;
5. steam and power, which can only come from a simulation as no plant figure was found;
6. the product limits a PVDC producer sets.

## 11. Status against #1543

| Acceptance item | Status |
|---|---|
| Check entries and issues, select the boundary | Entries checked, boundary proposed (sections 1, 4). Related issues **not checked** |
| Review references | Done for the sources of section 2; the licensed chapter was not read |
| Compare routes, find reusable operations | Sections 3 and 6 |
| Capacity, feeds, product, geography, boundary | Section 4, with unknowns listed |
| Select the next deliverable, benchmarks, gaps | Sections 9 and 10 |
| Review and accept the brief, update Project fields | **Open: needs a person** |
