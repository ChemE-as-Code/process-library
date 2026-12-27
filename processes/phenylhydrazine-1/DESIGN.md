# Phenylhydrazine hydrochloride by diazotisation and bisulfite reduction | design brief for #1582

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a
balance of a plant or an inventory. Abbreviations: PHZ phenylhydrazine (free base), PHH phenylhydrazine
hydrochloride, S(IV) sulfur in the +IV state (sulfite and bisulfite together), ASSUMED a choice or estimate
without a source. Figures marked * are calculated in section 7 from the sources' own charges.

**Two cases, not one set of numbers.** No source read says what becomes of the 13.3 % of aniline that leaves
no isolated crystal, and that unknown moves every sulfur and neutralisation figure here. The figures carried
through the brief are **L**, the limiting case that charges the whole sulfite excess to the sulfur-dioxide
vent and nothing to the product dissolved in the mother liquor, and **R**, which counts the ~10 % of formed
product that stays dissolved (S4, S13/S14) as having consumed its sulfite. **L and R are not a bracket on the
plant**: both lie on one side of it. The sulfate and the neutralisation caustic rise, and the SO2 falls,
monotonically with the share of the charged aniline that passes the reduction, so L (isolated product only) is
the extreme at one end and **F**, the full-conversion case in which the whole 13.3 % also passed the reduction,
is the extreme at the other; R sits between them. Only L and F bound the conversion axis, and not even F bounds
the vent, because the stripping of the remaining S(IV) is incomplete (S14). Section 5 states the cases,
section 7 derives them.

No value, table, figure or sentence of a licensed source is reproduced here. The Ullmann's chapters named in
#1582 were **not read** for this brief: the route is built from open patents, open-access papers and public
agency documents only (section 2).

## 1. Overlap check (2026-12-27)

No entry of `coverage.yaml`, no process folder and no registry chemical covered phenylhydrazine, phenylhydrazine
hydrochloride or any other arylhydrazine. `hydrazine-1` makes inorganic hydrazine hydrate by the ketazine route;
it shares no step with this one. Needs below are on the design basis of section 4 (3 kt/a PHH, section 7),
against each supplier's committed rate.

| Library entry | Role | Rate in its files | Need or supply here |
|---|---|---|---|
| aniline-1 | Supplier, aniline from nitrobenzene hydrogenation | 25 t/h, 210 kt/a at 8400 h/a | 2228 t/a*, **1.1 %** |
| sodium-nitrite-1 | Supplier, dried NaNO2 99.0 wt% | 20 kt/a | 1662 t/a*, **8.3 %**. It sells the dry salt; the 40 wt% solution the route needs is made on site |
| hydrogen-chloride-1 | Supplier, hydrochloric acid | 26.4 kt/a HCl (100 %), as 33 wt% acid | 3247 t/a* HCl, **12.3 %**. The sources dose 30 wt%; 33 wt% would have to be diluted or the charges restated |
| chlor-alkali-1 | Supplier, 50 wt% caustic soda | 113 kt/a NaOH at 8000 h/a | 1050 t/a* into the reducing liquor and 1843 t/a* (case L) to 2351 t/a* (case F) to neutralise the mother liquor, 2212 t/a* in case R: **2.6 % to 3.0 %** together |
| sodium-sulfite-1 | Nearest supplier of the reductant | 8 kt/a anhydrous Na2SO3 | The route buys **sodium bisulfite** (5710 t/a*); as Na2SO3 the same S(IV) is 6917 t/a*, **86 %** of that plant. Not the same product: **a gap** |
| (sodium chloride) | Salted into the crystalliser, D-004 | chlor-alkali-1 consumes salt, no process sells it | 2387 t/a*, purchased: **a gap** |
| hydrazine-1 | Different chemistry (ketazine), different product | 16 kt/a hydrazine hydrate | None |
| 2-naphthol-1 | Another dye-intermediate design brief; shares SO2 handling and a salt-laden mother liquor | design brief | None |

**What carries over**: the sulfur dioxide absorption of `sodium-sulfite-1` (the hydrolysis sets SO2 free,
section 5); the mother-liquor and salt-recovery thinking of `2-naphthol-1`; the batch-recipe form of
`4-aminophenol-1` and `salicylic-acid-1` if this entry ever becomes a flowsheet. **What does not**: nothing in
the library handles a diazonium salt, so the thermal screening of section 8 has no precedent here.

The issues #306, #174, #1192, #863 and #1209 named by #1582 were **not checked**: this work had no access to
GitHub issues.

## 2. Source register

All read 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no
patent clearance is implied. Patents were read on Google Patents, whose text is machine-read; DE 1 237 130 B was
read in its German original, CS 242 615 B1 and the Chinese applications through machine translation.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | [DE 1 237 130 B](https://patents.google.com/patent/DE1237130B/en), Berthold (Farbwerke Hoechst), 1967 | In part: description and Examples 1-5, in German | **The design basis**: reagent ratios, temperatures and the 87 % yield (Example 1); continuous diazotisation in a 2 s mixing tube (Example 5) |
| S2 | [US 3 203 989 A](https://patents.google.com/patent/US3203989A/en), Hupfer (Hoechst), 1965 | In part: description, the example, claims | Continuous plant operation, the pH window of the reduction, hourly feeds |
| S3 | [US 3 410 900 A](https://patents.google.com/patent/US3410900A/en), Kindler and Schuler (BASF), 1968 | In part: description, Examples 1-4 | High bisulfite excess and short residence time; the yields it attributes to the older variants |
| S4 | [CS 242 615 B1](https://patents.google.com/patent/CS242615B1/en), Truchlik et al., 1986 | In part: description, Examples 1-3 | A conventional batch with zinc dust (Example 3, 90.8 %*); the 10 % of product it says stays in the mother liquor; extraction as an alternative isolation |
| S5 | [US 4 352 941 A](https://patents.google.com/patent/US4352941A/en), Hasegawa et al. (Sumitomo), 1982 | In part: description, Examples 1-4 and both comparative examples | The **free-base variant**: neutralisation, toluene extraction, vacuum distillation with a glycol added |
| S6 | [US 4 504 424 A](https://patents.google.com/patent/US4504424A/en), Berthold (Hoechst), 1985 | In part: description, Examples 1-5 and the yield table | The **catalytic-hydrogenation variant**: it hydrogenates the diazosulfonate, not the diazonium salt |
| S7 | [US 6 057 478 A](https://patents.google.com/patent/US6057478A/en), Schach et al. (Clariant), 2000 | In part: description, Examples 1-5, Comparative Examples 1-3 | How narrow the hydrolysis is without a solvent, and the acid load as a wastewater argument |
| S8 | [US 11 040 938 B2](https://patents.google.com/patent/US11040938B2/en), Ma and Pan (Shanghai Hybrid-Chem), 2021 | In part: description and the example tables; the claims were not reached | The **continuous flow variant**: four temperature zones, 2-20 min total, reagent ratios |
| S9 | [US 6 852 890 B1](https://patents.google.com/patent/US6852890B1/en), Tanaka and Oda (Sumitomo), 2005 | In part: ranges and Examples 1-4 | Modern process windows. Its examples use a substituted aniline, **not aniline**, so none of its numbers is taken as a value for this route |
| S10 | [US 6 087 534 A](https://patents.google.com/patent/US6087534A/en), Mas and Rochin (Rhodia), 2000 | In part: description, Example 1 | Ammonia as the buffer base, destruction of excess nitrite with sulphamic acid, thin-film distillation of a substituted hydrazine |
| S11 | WHO/IPCS [CICAD 19](https://www.inchem.org/documents/cicads/cicads/cicad_19.htm), Phenylhydrazine, 2000 | In part: production and use, properties, releases, aquatic toxicity | The only open production figures; properties of the free base; plant releases |
| S12 | ILO/WHO [ICSC 0938](https://www.inchem.org/documents/icsc/icsc/eics0938.htm), 2005 | In full | Properties and hazards of the free base |
| S13 | Liu, Zhou and Zhang, Water 10 (2018) 438, [doi:10.3390/w10040438](https://doi.org/10.3390/w10040438), CC BY 4.0 | In full | Pilot charges, effluent quantity and composition of a running PHH plant, and recovery of the product dissolved in it |
| S14 | Zhou, Liu and Chen, Water 11 (2019) 608, [doi:10.3390/w11030608](https://doi.org/10.3390/w11030608), CC BY 4.0 | In full | The same plant's effluent composition and its treatment train |
| S15 | Lu et al., Emerg. Manage. Sci. Technol. 5 (2025) e012, [doi:10.48130/emst-0025-0010](https://doi.org/10.48130/emst-0025-0010), open access | In full | DSC and ARC data and the safe-temperature argument for **a** diazonium salt, and the figures it cites for others |
| S16 | Partington and Waldram, [IChemE Symposium Series 148](https://www.icheme.org/media/10152/xvi-paper-07.pdf) (2001) | In full | A plant runaway of a diazotisation with adiabatic calorimetry |
| S17 | NOAA/CAMEO [reactive group 25](https://cameochemicals.noaa.gov/react/25), diazonium salts; [CHRIS sheet PHH](https://cameochemicals.noaa.gov/chris/PHH.pdf) | In full | Handling rules for diazonium salts; properties of the hydrochloride |
| S18 | US NIOSH [Pocket Guide 0499](https://www.cdc.gov/niosh/npg/npgd0499.html) and [IDLH documentation](https://www.cdc.gov/niosh/idlh/100630.html) | In full | Occupational limits and acute toxicity of the free base |
| S19 | California OEHHA, [NSRL for phenylhydrazine and its hydrochloride](https://oehha.ca.gov/sites/default/files/media/downloads/crnr/phenylhydrazinehydrochloridensrlsfinal.pdf), 2001 | In part: the summary and the potency values | Carcinogenicity listing of the free base **and its salts** |
| S20 | [CN 106316879 A](https://patents.google.com/patent/CN106316879A/en), 2017 (withdrawn) | In part: machine translation, Examples 1-4 | Micro-channel diazotisation conditions only; its yields (74-89 %) are for the diazotisation step |
| - | Ullmann's, Diazo Compounds and Diazo Reactions, [doi:10.1002/14356007.a08_505.pub2](https://doi.org/10.1002/14356007.a08_505.pub2); Pyrazolone Derivatives, [doi:10.1002/14356007.a22_389](https://doi.org/10.1002/14356007.a22_389) | **Not read here** (licensed); #1582 gives the locators | Nothing: no value is taken from them |
| - | ECHA registration dossier, IARC, NTP | ECHA refused automated access; phenylhydrazine is in no IARC classification list and no NTP profile was found | Nothing. The tonnage band is an open point (10) |
| - | BREFs | None opened. No BREF chapter on arylhydrazines is known to us; not searched systematically | Nothing |

## 3. Route comparison

Every industrial route begins the same way — aniline is diazotised — and differs in how the diazonium salt is
reduced and how the hydrazine is isolated. Tin(II) chloride reduction is a laboratory method (#1582) and is not
compared.

| | A. Sulfite/bisulfite reduction, product as the hydrochloride | B. Same reduction, product as the free base | C. Catalytic hydrogenation of the diazosulfonate |
|---|---|---|---|
| Steps | Diazotisation, reduction in sulfite/bisulfite, acid hydrolysis, salting out, filtration, drying | A, then neutralisation with caustic, extraction with toluene, vacuum distillation | Diazotisation, sulfite addition to the diazosulfonate, hydrogenation over Pt/C or Raney nickel, hydrolysis, isolation |
| Conditions | Diazotisation 3-5 °C (S1), or 70 °C for 2 s in a flow tube (S1 Example 5); reduction at 80 °C, 30 min, mixing in 30 min (S1), or 80-85 °C at pH 5.5-5.8 (S2), or 25 °C then 80 °C for 5 min (S3); hydrolysis 100-104 °C, 30 min (S1) | As A; distillation at 10-30 mmHg and 125-135 °C over at least 5 theoretical plates, with 0.1-5 wt% of a glycol added (S5) | 20-60 bar H2, 30-80 °C, about 10 min, 0.5-2.5 wt% Pt on carbon (S6) |
| S(IV) per mol aniline | 2.29 (S1), 2.19 (S2), 3.99 (S3), 2.14 with zinc dust (S4)* | 2.50 (S5)* | 1 in principle (only the sulfonate group); S6 states no charge for its in-situ example |
| Yield on aniline | 87 % (S1 Ex 1), 88 % (S1 Ex 2), 85 % continuous (S1 Ex 5), 90.8 %* (S4 Ex 3, with zinc dust), 93-94 % (S3), 72.8 %* in the one plant-scale balance read (S13/S14) | 94.4 %* (S5 Ex 3), at laboratory scale | 89 % to PHH (S6 Ex 2), on the diazosulfonate, not on aniline |
| Salt per t of product* | 4091 kg (2126 NaCl + 1965 Na2SO4) in case L to 4392 kg (2126 + 2266) in case F on the design basis, 4309 kg in case R; 3295 to 3596 kg without the salting-out salt (section 5) | 4248 kg per t of free base at the stoichiometric minimum | 3109 kg (L) to 3259 kg (F) per t of PHH on the design basis: the sulfate halves, to 982-1133 kg |
| Other burden | 150 kg/t (F) to 286 kg/t (L) SO2, 187 kg/t in R, from the sulfite excess*; an acidic mother liquor at about pH 0.5 (S14) carrying about a tenth of the product | The same, plus a vacuum still and a solvent loop on a carcinogen | 14 kg/t hydrogen*, a precious-metal catalyst, a 40 bar hydrogen system next to a diazonium plant |
| Industrial evidence | S1, S2, S3, S4, S13 and S14 all describe it as the running process; S13/S14 give plant-scale charges and effluent | S5 is a process patent; no plant balance was read | S6 is a process patent only. **No open source read shows a plant** |

Two further variants were read and are not selected: **continuous flow in a four-zone reactor** (S8:
2-20 min total, aniline : nitrite : reductant : acid about 1 : 1.04 : 3.5 : 4.0, 94-99 % claimed) and
**hydrolysis in the presence of an organic solvent** (S7: n-butanol lets the acid charge fall; without it S7's
own comparative runs at 60 and 70 °C gave no isolable product at all).

### D-001 The product is **phenylhydrazine hydrochloride**, not the free base

- **Safety decides it.** The free base is classified Carc. 1B, Muta. 2, Skin Sens. 1 and STOT RE 1 in the EU
  harmonised classification, and California lists phenylhydrazine *and its salts* as a carcinogen (S19). It is an
  oily liquid that melts at 19.5 °C, darkens in air and light and decomposes (S12), and the only open route to it
  is a vacuum distillation at 125-135 °C (S5). Isolating it means distilling a sensitising carcinogen hot and
  under vacuum, then shipping it as a liquid that freezes at ambient temperature. The salt is a dry solid that
  the same hazard classification follows but that is handled closed, in drums.
- **The market takes the salt or a solution.** The downstream uses of arylhydrazines in this library's scope
  (pyrazolone couplers for dyes, pyrazoles and indoles for pharmaceuticals and agrochemicals, #863, #1209) react
  the hydrazine in water or in acid; the pyrazolone chain telescopes it without isolating anything (#1582).
- **The evidence is better.** Three independent patents give complete, arithmetically checkable charges and
  yields for the salt (S1, S3, S4), and the only plant-scale balance and effluent analysis found in the open
  literature is of a hydrochloride plant (S13, S14).
- **Price:** more chloride. Neutralising the salt would free the base at the cost of one more mole of caustic and
  one more of sodium chloride per mole (section 5). Route B therefore stays a **named variant** in
  `coverage.yaml` and should be revisited if a buyer of the free base is identified (open point 1).

### D-002 Reduction with sodium sulfite/bisulfite, not catalytic hydrogenation

Route C is the one that reduces the salt load, and by our arithmetic it does so by 982 kg (case L) to 1133 kg
(case F) of sodium sulfate per tonne of product, 1091 kg in case R (section 5): one of the two S(IV) moles is
replaced by 14 kg of hydrogen. It is not selected
because

- S6 is the only open source read for it, and its examples start from an **isolated** sodium phenyldiazosulfonate
  of stated purity, not from a plant's diazotisation liquor. Its one in-situ example (Example 5) is a
  disulfonic acid, not aniline;
- it needs 20-60 bar of hydrogen, a platinum or Raney-nickel catalyst and its filtration, and a catalyst life
  that no source read states, in a plant that otherwise runs at atmospheric pressure;
- hydrogenating in the presence of a residual diazonium salt is a hazard that no source read has screened.

It stays a **named variant**. The next deliverable should keep its 982-1133 kg/t saving in view when the brine
outlet is priced (open point 3).

### D-003 Continuous diazotisation, batch reduction and isolation

S1 Example 5 diazotises in a flow mixing tube with a residence time of **2 seconds**, at which the diazo solution
is allowed to reach 70 °C, and still gives 85 % after a batch work-up; S2 and S8 run the whole train
continuously. Against this, the open thermal data (section 8) say a benzenediazonium salt is the most dangerous
thing in the plant. A flow tube holds grams of it; a stirred diazotiser holds tonnes.

**Selected: the diazotisation is continuous and immediately consumed; the reduction, hydrolysis, crystallisation,
filtration and drying are batch**, as in S1 Example 5. Fully continuous operation (S2, S8) stays a variant whose
advantage is smaller inventory still and whose cost is a continuous crystalliser and a control system that no
source read describes in enough detail to design. The 2 s at 70 °C of S1 Example 5 is **not** adopted as the
design condition: section 4 keeps the 3-5 °C of S1 Example 1 until a thermal screening of this specific
diazonium chloride exists (open point 4). Note that this choice buys distance from the decomposition onset at
the price of accumulating un-reacted nitrosating agent (section 8): the continuous tube, not the temperature,
is what keeps the accumulated energy small, so **a loss of flow in the tube is a safety event, not a
production one**.

### D-004 Crystallisation by salting out, as in S1 Example 1

S1 Example 1 adds 150 parts of sodium chloride per 140 parts of aniline at about 50 °C and then cools to 20 °C.
That is **796 kg of purchased salt per tonne of product***, and all of it leaves in the mother liquor: about a
fifth of the brine. The alternatives read are

- **more hydrochloric acid instead** (S3, S13): the product is thrown out by the acid excess, which S3 puts at
  1-5 equivalents per mole of hydrazine. This trades sodium chloride for an acid that must then be neutralised,
  so the sodium arrives as caustic instead of as salt and the brine mass hardly changes;
- **extraction** (S4, S13, S14): neutralise, extract the free base into xylene, ethylbenzene or toluene and
  re-extract into dilute acid. S4 reports 98-99 % recovery against the 10 % of product it says the conventional
  salting-out leaves dissolved; S13 and S14 use the same idea to recover the product from the effluent of a
  running plant, at 90-93 %.

The salting-out basis is kept because it belongs to the example the design yield comes from. **An extraction
step is the first thing the next deliverable should price** (open point 2): it attacks the 10 % product loss and
the purchased salt at once.

### D-005 The reducing liquor is made from purchased bisulfite and caustic

S1 Example 1 makes its sulfite/bisulfite mixture from 39 wt% sodium bisulfite solution and 33 wt% caustic;
by our arithmetic that mixture is 1.10 mol of Na2SO3 per 1.20 mol of NaHSO3 left over, per mole of aniline*.
S13 and S14's plant uses **ammonium** bisulfite and ammonia instead, so its by-product is ammonium sulfate and
chloride. Sodium is kept here because `chlor-alkali-1` supplies the caustic and because the ammonium variant
makes the effluent an ammonia problem as well as a salt problem. **ASSUMED**: that bisulfite can be bought at
39 wt%; no library process makes it (section 1).

## 4. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 3 kt/a phenylhydrazine hydrochloride (100 % basis), 8000 h/a: 375 kg/h | **ASSUMED**, of the order of the only open production figure: 3000-4000 t/a of phenylhydrazine in Germany in 1990-1992, against 6650 t of West-European use in 1988 (S11). No current world figure and no plant capacity is in any open source read |
| Operation | Continuous diazotisation in a mixing tube; batch reduction, hydrolysis, crystallisation, centrifuge and dryer (D-003). Number of trains not set | ASSUMED |
| Geography | Generic site, Europe | ASSUMED |
| Aniline | Liquid, ambient, from aniline-1 (99.95 wt%). Limits for nitrobenzene and for chloroanilines **unknown** | S1 Ex 1 charges aniline without a grade |
| Sodium nitrite | 40 wt% solution; 1.007 mol per mol aniline | S1 Ex 1 |
| Hydrochloric acid | 30 wt%; 2.00 mol per mol aniline to the diazotisation and 1.72 mol to the hydrolysis | S1 Ex 1 |
| Reducing liquor | 39 wt% sodium bisulfite with 33 wt% caustic: 2.29 mol S(IV) and 1.10 mol NaOH per mol aniline | S1 Ex 1, D-005 |
| Sodium chloride | Solid, 1.71 mol per mol aniline, into the crystalliser at about 50 °C | S1 Ex 1, D-004 |
| Diazotisation | 3-5 °C, continuous, the liquor consumed at once | S1 Ex 1 and Ex 5. The low temperature answers the decomposition limit but sits inside the accumulation region of S16; it is tenable only because the tube holds grams and is consumed at once, and it is **provisional until the screening of open point 4 fixes both limits** (section 8) |
| Reduction | Diazo liquor run under the surface of the reducing liquor at **80 °C over about 30 min**, then 30 min at 80 °C | S1 Ex 1. S2 holds pH 5.5-5.8 at this point; S1 states no pH, so the **pH control is ASSUMED** from S2 |
| Hydrolysis | The batch run into the second acid charge at 80-85 °C, then 100-104 °C for about 30 min | S1 Ex 1 |
| Crystallisation | Sodium chloride added at about 50 °C, cooled to about 20 °C, filtered sharply and dried | S1 Ex 1 |
| Product | Phenylhydrazine hydrochloride, dried crystals, at least 98 wt% | **ASSUMED**. S1 reports its yield on a 100 % basis without a purity; the one plant figure read is 91.6 wt% (S14), and S13 calls 88.0 wt% the industrial-grade standard |
| Design yield | **87 % on aniline** | S1 Example 1, arithmetic checked in section 7. S1 Ex 5, the continuous diazotisation selected in D-003, gives 85 % |

**Effluents at the boundary**: the neutralised mother liquor (sodium chloride and sulfate brine with the lost
product and tarry organics); sulfur dioxide from the hot hydrolysis; nitrogen oxides from the diazotisation vent;
wash water; dryer vent with product dust. **The quantities of the sulfur dioxide, of the sulfate in the brine and
of the caustic that neutralises the liquor are a range, not single values** (cases L, R and F of section 5),
because the dissolved product that leaves with the liquor also consumed sulfite.

**Boundary**, gate to gate. Inside: making the nitrite solution, diazotisation, reduction, hydrolysis,
crystallisation, centrifuge, drying, packing, vent scrubbing and neutralisation of the mother liquor. Outside:
making the feeds and utilities, the bisulfite plant, working the brine up into saleable salts, wastewater
treatment, recovering the product dissolved in the liquor (D-004), storage beyond the day tank, transport, and
every downstream pyrazolone, pyrazole and indole step.

## 5. Process outline, reactions and the theoretical minimum

1. **Diazotisation.** Aniline dissolved in hydrochloric acid meets sodium nitrite solution in a cooled mixing
   tube; benzenediazonium chloride leaves it and is consumed at once.
2. **Reduction.** The diazo liquor is run under the surface of a hot sulfite/bisulfite liquor. Sulfite first adds
   to the diazonium nitrogen (the diazosulfonate), then a second sulfite reduces that to the
   phenylhydrazine-N-sulfonate and is itself oxidised to sulfate.
3. **Hydrolysis.** More hydrochloric acid, at 100-104 °C, splits the N-sulfonate and leaves phenylhydrazine as
   its hydrochloride; the sulfonate sulfur leaves as bisulfate and the S(IV) excess as sulfur dioxide — not all
   of it, since S14's plant still has sulfite in its liquor to oxidise with air downstream (section 6).
4. **Isolation.** Sodium chloride is added hot, the batch is cooled, and the hydrochloride is filtered and dried.
5. **Mother liquor.** The acidic liquor is neutralised; it carries the whole salt load and about a tenth of the
   product (S4).

Main reactions, each balanced on C, H, N, O, S, Cl and Na:

- R1: C6H5NH2 + NaNO2 + 2 HCl → C6H5N2Cl + NaCl + 2 H2O
- R2: C6H5N2Cl + Na2SO3 → C6H5N=N-SO3Na + NaCl
- R3: C6H5N=N-SO3Na + Na2SO3 + H2O → C6H5NH-NH-SO3Na + Na2SO4
- R4: C6H5NH-NH-SO3Na + HCl + H2O → C6H5NHNH2·HCl + NaHSO4
- **Net A**: C6H5NH2 + NaNO2 + 3 HCl + 2 Na2SO3 → C6H5NHNH2·HCl + 2 NaCl + Na2SO4 + NaHSO4
  (C 6, H 10, N 2, O 8, S 2, Cl 3, Na 5 on each side)
- With the reductant charged as bisulfite and caustic, Na2SO3 = NaHSO3 + NaOH − H2O, so
  **Net A'**: C6H5NH2 + NaNO2 + 3 HCl + 2 NaHSO3 + 2 NaOH → C6H5NHNH2·HCl + 2 NaCl + Na2SO4 + NaHSO4 + 2 H2O
- Neutralising the bisulfate: NaHSO4 + NaOH → Na2SO4 + H2O
- Freeing the base (route B): C6H5NHNH2·HCl + NaOH → C6H5NHNH2 + NaCl + H2O
- Hydrogenation (route C) replaces R3 by R3': C6H5N=N-SO3Na + H2 → C6H5NH-NH-SO3Na, so
  **Net C**: C6H5NH2 + NaNO2 + 3 HCl + Na2SO3 + H2 → C6H5NHNH2·HCl + 2 NaCl + NaHSO4 + H2O
  (C 6, H 12, N 2, O 5, S 1, Cl 3, Na 3 on each side)

Note that **both** sulfite moles end as sulfate: the one that reduces (R3) and the one bound to nitrogen (R2),
whose sulfur is already at +VI in the N-sulfonate and leaves as bisulfate in R4. Routes that go through the
*disulfonate* (S4 names sodium phenylhydrazine disulfonate as the intermediate) need a third mole.

**Theoretical minimum per t of product, not a plant consumption.** Complete conversion, no side reactions, no
losses, no excess. Molar masses from the IUPAC 2021 atomic weights (g/mol): PHH 144.602, PHZ 108.144, aniline
93.129, NaNO2 68.995, HCl 36.458, Na2SO3 126.037, NaHSO3 104.055, NaOH 39.997, NaCl 58.440, Na2SO4 142.036,
NaHSO4 120.054, H2O 18.015, H2 2.016, SO2 64.058. Each mass is mol × M / 144.602 × 1000 for the salt and
÷ 108.144 for the free base.

| kg/t | **A, selected (PHH)** | C, hydrogenation (PHH) | B, free base (PHZ) |
|---|---|---|---|
| **In:** aniline | 1 mol: 644.0 | 644.0 | 1 mol: 861.2 |
| NaNO2 | 1 mol: 477.1 | 477.1 | 1 mol: 638.0 |
| HCl (100 %) | 3 mol: 756.4 | 756.4 | 3 mol: 1011.4 |
| Na2SO3 | 2 mol: 1743.2 | 1 mol: 871.6 | 2 mol: 2330.9 |
| NaOH (100 %) | - | - | 2 mol: 739.7 |
| H2 | - | 1 mol: 13.9 | - |
| **Sum in** | **3620.8** | **2763.0** | **5581.2** |
| **Out:** product | 1000.0 | 1000.0 | 1000.0 |
| NaCl | 2 mol: 808.3 | 2 mol: 808.3 | 3 mol: 1621.2 |
| Na2SO4 | 1 mol: 982.3 | - | 2 mol: 2626.8 |
| NaHSO4 | 1 mol: 830.2 | 1 mol: 830.2 | - |
| H2O | - | 1 mol: 124.6 | 2 mol: 333.2 |
| **Sum out** | **3620.8** | **2763.1** | **5581.2** |
| Salt after the bisulfate is neutralised with caustic | **2772.8** | **1790.5** | **4248.0** |

**On the design basis** (S1 Example 1 at 87 %, section 7), per tonne of product. The charges are fixed by the
example; the **sulfur and neutralisation figures are not**, because they depend on what becomes of the 13.3 %
of aniline that leaves no isolated crystal, and S1 does not say. The figures are therefore a range: two cases
are carried side by side through the brief, with a third, **F**, bounding it at the far end. Section 7 derives
all three.

- **L, the limiting case** (what this brief originally reported): every mole of S(IV) above the 2 mol per mole
  of *isolated* product is assumed to leave as sulfur dioxide. On the conversion axis it is the **upper bound on
  SO2** and the **lower bound on sulfate and on neutralisation caustic**. It is a limiting case, not an
  estimate: it implies the 13.3 % of aniline that is not isolated consumed no sulfite at all, which the
  chemistry contradicts for the part of it that is dissolved product — that product reached the liquor
  *through* R2 to R4. It also assumes that all of the remaining S(IV) is stripped, while S14's plant still has
  sulfite in its liquor to oxidise downstream, so the true vent is lower than L even at L's own conversion.
- **R, the dissolved-product case**: the ~10 % of formed product that salting out leaves dissolved (S4; S13/S14
  measure about 1.2 wt% in 10.3 kg of liquor per kg of product, 0.12 kg/kg, the same order) is counted as
  having consumed its 2 mol of S(IV) like any other. The remaining ~3.6 % of aniline (tar, nitrogen gas,
  unconverted aniline) is still assumed to consume none, so **R is an estimate inside the range, not its other
  end**.

**L and R do not bracket the plant.** Sulfate and neutralisation caustic rise, and SO2 falls, monotonically
with the share of the charged aniline that passed the reduction, and R assumes a share the plant may exceed:
of the 13.3 % that is not isolated, R counts only the dissolved product and charges the remaining 3.6 % no
sulfite. The other end of that axis is **F, the full-conversion case**, in which the whole 13.3 % also passed
R2 to R4: sulfate 2265.5 kg/t, SO2 150.1 kg/t, neutralisation caustic 783.7 kg/t (section 7). **L and F bound
the sulfur and neutralisation figures; R lies between them**, and R is the case this brief considers most
likely, because the tar and the nitrogen gas in the residue plainly did not all pass the reduction. Even F is
only an upper bound on the vent, since incomplete stripping (S14) lowers the SO2 at any conversion. Where one
figure must be chosen, take L for the SO2 absorber and F for the brine outlet and the neutralisation.

| Per t of PHH | kg, case L | kg, case R | Note (case F, the far bound, in the note) |
|---|---|---|---|
| Aniline | 742.7 | 742.7 | 1.15 times the minimum: the 13 % that does not become isolated product |
| Sodium nitrite (100 %) | 553.8 | 553.8 | 1.007 mol per mol aniline |
| Hydrochloric acid as HCl (100 %) | 1082.2 | 1082.2 | 580.9 to the diazotisation, 501.3 to the hydrolysis |
| Sodium bisulfite (100 %) | 1903.4 | 1903.4 | 2.29 mol S(IV) per mol aniline, 15 % above the 2 mol the chemistry needs |
| Caustic soda (100 %), into the reducing liquor | 350.1 | 350.1 | 1.10 mol per mol aniline |
| Sodium chloride, salted into the crystalliser | 795.8 | 795.8 | D-004 |
| Caustic soda (100 %), to neutralise the mother liquor | 614.2 | **737.2** | From the sodium shortfall of section 7, not from a source; 783.7 in F. The later cases need more because more of the sulfur ends as sulfate |
| **Out: sodium chloride in the brine** | **2126.4** | **2126.4** | 36.4 kmol of chloride per t. **Case-independent**, and it **already contains the chloride of the dissolved product**: that product is dissolved as the hydrochloride, and the neutralising caustic frees the base and leaves its chloride here as sodium chloride (section 7) |
| **Out: sodium sulfate in the brine** | **1964.5** | **2182.8** | 13.83 kmol/t in L, 15.37 in R; 15.95 kmol/t (2265.5 kg) in F |
| **Brine salts together** | **4090.9** | **4309.1** | 3295.1 and 3513.3 without the salting-out salt; 4391.9 (3596.1) in F |
| Out: sulfur dioxide | 285.8 | **187.4** | The S(IV) charged above 2 mol per mole of isolated (L) or of formed (R) product; 150.1 in F |
| Out: phenylhydrazine **as free base** in the neutralised liquor | (83.1) | **83.1** | 0.77 kmol/t, equal to 111.1 kg/t of the dissolved **hydrochloride** before the liquor is neutralised (11.1 % of the isolated product) less the 28.0 kg/t of HCl that the neutralisation strips from it. **Only one of the two figures may be counted**: the chloride of that 111.1 kg/t is in the 2126.4 kg/t of sodium chloride above, so the organic leaving the boundary is the 83.1 kg/t of free base, not 111.1 kg/t of salt. It leaves the plant in both cases — L simply charges it no sulfite, which is why L is a bound. Recovery is outside the boundary (D-004, open point 2) |

At 3 kt/a that is 2228 t/a of aniline, 1662 t/a of sodium nitrite, 3247 t/a of HCl, 5710 t/a of bisulfite,
**2893 t/a of caustic in L, 3262 t/a in R and 3401 t/a in F**, and **12.3 kt/a (L) to 13.2 kt/a (F) of brine
salts**, 12.9 kt/a in R — four tonnes of salt per tonne of product in every case. The product leaving in the
liquor, 249 t/a of free base in R (333 t/a if counted as the hydrochloride before neutralisation, which would
count its chloride twice), is not an effluent the brief prices: it is the recovery duty of open point 2.

**Against the one plant-scale balance** (S13, S14; an ammonium-bisulfite plant, so its salts are ammonium): by
our arithmetic its effluent carries 3.28 kg of salt per kg of product as weighed, which is 3.82 kg/kg if each
ammonium salt is replaced by its sodium analogue (section 7). Our figures straddle it: 4.09 (L) to 4.39 (F)
kg/kg with the salting-out salt and 3.30 to 3.60 without it, so that plant's 3.82 falls between the two of
ours rather than inside either. It is agreement in order of magnitude only:
the two plants differ in base, in crystallisation and in yield.

## 6. Links, utilities and wastes

| Stream | Link or treatment | State of knowledge |
|---|---|---|
| Aniline | aniline-1 | 2228 t/a, 1.1 % of it |
| Sodium nitrite | sodium-nitrite-1 (dry salt; dissolved on site) | 1662 t/a, 8.3 % |
| Hydrochloric acid | hydrogen-chloride-1 (33 wt%, to be diluted) | 3247 t/a HCl, 12.3 % |
| Caustic soda | chlor-alkali-1 | 2893 t/a NaOH (L) to 3401 t/a (F), 3262 t/a in R: 2.6-3.0 % |
| Sodium bisulfite | **None in the library**, purchased | 5710 t/a: a gap. As sulfite it would take 86 % of sodium-sulfite-1 |
| Sodium chloride | **None in the library**, purchased | 2387 t/a: a gap (D-004) |
| Sulfur dioxide | Absorption in caustic or soda, back into the reducing liquor, or a scrubber | 450 t/a* (F) to 858 t/a* (L), 562 t/a* in R; the absorber must be sized on L, which bounds the vent from above. No source read states how the running plants handle it |
| Mother liquor | Neutralisation, then an outlet for 12.3 kt/a (L) to 13.2 kt/a (F) of mixed brine, 12.9 kt/a in R. No chlor-alkali plant can take a sulfate-laden brine without purification | S14: the raw liquor is about pH 0.5 and carries about 1.2 wt% of dissolved product; S13 puts the loss at about 10 t of liquor per t of product |
| Dissolved product | Recovery by neutralisation and extraction (S4, S13, S14) at 90-99 % | 111 kg/t as the dissolved hydrochloride in the raw liquor, 83 kg/t (249 t/a in case R) as free base once the liquor is neutralised — the chloride of the difference is already counted in the brine's sodium chloride (section 5); not in the boundary; D-004 and open point 2. It is this stream that makes case L a bound rather than a balance |
| Wastewater | utility-wwtp only after the product is recovered and the sulfite oxidised | S14 oxidises sulfite with air at 60-75 °C and neutralises with lime to pH 9-9.5, making gypsum. **No COD figure is given in either paper** |
| Vent gases | Nitrogen oxides from the diazotisation, SO2 from the hydrolysis, dust from the dryer | No open figure read |

Reusable operations: SO2 absorption in a sodium liquor (`sodium-sulfite-1`), caustic dilution and acid handling
(`chlor-alkali-1`, `hydrogen-chloride-1`), batch crystallise-centrifuge-dry train (`4-aminophenol-1`,
`sodium-azide-1`).

Utilities needed: brine or chilled water for the diazotisation, steam for the reduction, hydrolysis and drying,
cooling water for the crystalliser, vacuum, power, nitrogen for inerting. **No open figure for any consumption
was found**, so none is given.

Materials: nothing in the sources read names a material of construction. Hot hydrochloric acid at 100-104 °C with
sulfate and a reducing liquor rules out ordinary stainless steel; glass-lined or rubber-lined steel is the
obvious candidate (judgement, open point 8). The reactor of the runaway in S16 was glass-lined.

## 7. Derived numbers

All from the sources' own charges, recomputed here. "Parts" in S1 and S5 are parts by weight.

- **S1 Example 1** (the design basis), charges as 100 % reagent: aniline 140 g = 1.5033 mol; HCl 365 × 0.30 =
  109.5 g = 3.0035 mol (1.998/aniline); NaNO2 261 × 0.40 = 104.4 g = 1.5132 mol (1.007); NaHSO3 920 × 0.39 =
  358.8 g = 3.4482 mol (2.294); NaOH 200 × 0.33 = 66.0 g = 1.6501 mol (1.098); hydrolysis HCl 315 × 0.30 =
  94.5 g = 2.5920 mol (1.724); NaCl 150 g = 2.5667 mol (1.707). Product 188.5 g on a 100 % basis =
  1.3036 mol: **86.7 % on aniline**, which is the 87 % the patent states. Total HCl 3.722 mol/aniline. The
  caustic turns 1.650 mol of the bisulfite into sulfite, leaving 1.798 mol of bisulfite: a sulfite : bisulfite
  ratio of 0.92 : 1.
- **Per tonne of product** the factor is 1000 / 188.5 = 5.3050 kg per gram of the example, which gives the
  table of section 5.
- **Brine of the design basis, case L (limiting).** Sodium in: nitrite 8.03 + caustic 8.75 + bisulfite 18.29 +
  salt 13.62 = 48.69 kmol/t. Chlorine in: 15.93 + 13.75 + 13.62 = 43.30 kmol/t, of which the isolated product
  takes 6.92, leaving **36.39 kmol/t** of chloride. Sulfur: 18.29 kmol/t of S(IV) charged, of which 2 per mole
  of isolated product = **13.83 kmol/t** are *assumed* fixed as sulfate and the remaining 4.46 kmol/t
  (285.8 kg as SO2) *assumed* to leave as sulfur dioxide. Neutralising the liquor to sodium salts takes
  36.39 + 2 × 13.83 = 64.05 kmol/t of sodium against the 48.69 charged: a shortfall of 15.36 kmol/t,
  **614.2 kg/t of caustic**. The brine is then 36.39 × 58.440 = 2126.4 kg of NaCl and 13.83 × 142.036 =
  1964.5 kg of Na2SO4, **4090.9 kg/t**. This is a bound, not a balance: it charges the whole sulfite excess to
  the vent and none of it to the aniline that never reaches a crystal.
- **Brine of the design basis, case R (dissolved product).** S4 says the conventional salting-out leaves about
  10 % of the product in the mother liquor, and S13/S14's liquor at 1.2 wt% over 10.33 kg/kg carries 0.124 kg
  of product per kg isolated, the same order. Take 10 % of *formed* product as dissolved: formed =
  6.9155 / 0.9 = **7.684 kmol/t**, of which 6.916 is isolated and **0.768 kmol/t stays dissolved — 111.1 kg/t
  as the hydrochloride in the acidic liquor (11.1 % of the isolated product) and 83.1 kg/t as the free base
  after the liquor is neutralised**, the difference being the 0.768 kmol/t (28.0 kg/t) of HCl that the
  neutralisation takes off it and that appears in the brine's sodium chloride. The two figures are the same
  stream in two states, so an inventory may carry one or the other and **never both**; the balance of the
  aniline, 7.975 − 7.684 = 0.291 kmol/t (3.6 %), is
  tar, nitrogen gas and unconverted aniline and is still charged no sulfite. Then the sulfate is
  2 × 7.684 = **15.37 kmol/t = 2182.8 kg/t**, the sulfur dioxide 18.29 − 15.37 = 2.92 kmol/t = **187.4 kg/t**,
  and the neutralisation takes 36.39 + 2 × 15.37 = 67.13 kmol/t of sodium, a shortfall of 18.44 kmol/t =
  **737.2 kg/t of caustic**. **The chloride is unchanged at 36.39 kmol/t**: the dissolved product holds
  0.768 kmol/t of it as the hydrazinium salt before neutralisation, and the caustic that frees the base
  (C6H5NHNH2·HCl + NaOH → C6H5NHNH2 + NaCl + H2O) is already inside the 18.44 kmol/t shortfall, so the same
  2126.4 kg of NaCl leaves either way. Brine **4309.1 kg/t**.
- **Brine of the design basis, case F (full conversion), the other end of the range.** R is **not** the far
  bound: sulfate and neutralisation caustic grow, and SO2 falls, with every further kmol of aniline that passed
  R2 to R4, and R still charges the 0.291 kmol/t residue no sulfite. Charging it too — all 7.975 kmol/t of
  aniline through the reduction — gives sulfate 2 × 7.975 = 15.95 kmol/t = **2265.5 kg/t**, sulfur dioxide
  18.29 − 15.95 = 2.34 kmol/t = **150.1 kg/t**, sodium demand 36.39 + 2 × 15.95 = 68.29 kmol/t against 48.69
  charged, a shortfall of 19.60 kmol/t = **783.7 kg/t of caustic**, and a brine of 2126.4 + 2265.5 =
  **4391.9 kg/t**. **L and F are the two bounds; R lies between them**, nearer F than L. F is physically a
  limiting case too, since the tar and the nitrogen gas in the residue did not all pass the reduction, and even
  F's 150.1 kg/t overstates the vent, because the remaining S(IV) is not fully stripped (S14).
- **Why no single figure is given.** Closing the gap needs one number no source read provides: the solubility
  of the hydrochloride in the mother liquor (section 9), and with it the split of the 13.3 % between dissolved
  product and tar. Until it exists, L and R are reported side by side with F as the far bound, and **every
  sulfur, neutralisation-caustic and brine figure in this brief is a range, not a value**.
- **Nitrogen closure of the design basis:** 7.98 kmol/t of aniline and 8.03 of nitrite go in, 13.83 kmol/t of
  nitrogen leaves in the isolated product; 2.17 kmol/t is unaccounted for in case L. In case R the dissolved
  product takes a further 1.54 kmol/t, leaving **0.63 kmol/t** for unconverted aniline, nitrogen gas and tar —
  0.3 kmol/t of nitrogen gas alone if each lost aniline loses both nitrogens. No source read splits it.
- **S4 Example 3** (conventional batch with zinc dust): aniline 57.8 g at 98.9 % = 57.16 g = 0.6138 mol;
  product 80.6 g = 0.5574 mol: **90.8 %**, as stated. S(IV) 2.14/aniline, HCl 4.63/aniline.
- **S5 Example 3** (free base): aniline 93 parts = 0.9986 mol; theoretical free base 108.0 parts, crude 107,
  distilled 102 parts = 0.9432 mol: **94.4 % on aniline**. S(IV) 2.50/aniline, HCl 4.51, NaOH 4.01.
- **S2's example**: aniline 40.1 kg = 0.4306 kmol/h; NaNO2 1.033, HCl 3.77, S(IV) 2.19, NaOH 1.01 per mol
  aniline — the same recipe as S1 within a few per cent. Its listed diazo-solution mass does not agree with the
  sum of its own components (about 261 kg against a stated figure an order of magnitude larger), and it states
  **no yield**, so no number of it is used as a basis.
- **S3 Example 1**: HCl 5.24 and S(IV) 3.99 per mol aniline — twice the stoichiometric sulfite — for the
  94.2 % it claims. Its product is a 4-6 wt% solution, not a solid, so its yield is not comparable with S1's
  isolated crystals without an isolation step.
- **S13/S14's pilot**, our arithmetic: 300 kg of aniline is 3.2213 kmol, which would give **465.8 kg** of
  product, not the 415 kg both papers call the theoretical amount; their 370 kg at the 91.6 wt% of S14 is
  338.9 kg = 2.3438 kmol, **72.8 % on aniline**, so their "89.4 %" is not a yield on aniline. Per mol aniline
  they charge NaNO2 1.044, HCl 4.355 and ammonium bisulfite 2.456 — close to S1's sodium recipe. Their effluent
  is 3500 kg per 370 kg of product, **10.33 kg per kg of 100 % product**; at 27.6 wt% ammonium salts and
  4.2 wt% sodium chloride that is 3.28 kg of salt per kg of product, or **3.82 kg/kg** when each ammonium salt
  is replaced mole for mole by its sodium analogue (NH4HSO4 → Na2SO4, NH4Cl → NaCl, NH4HSO3 → Na2SO3).
- **Route C's hydrogen**: 1 mol per mol of product = 6.916 kmol/t × 2.016 = **13.9 kg/t**, and the sulfate falls
  from 2 to 1 mol per mol: 1964.5 → 982.3 kg/t in case L, 2182.8 → 1091.4 kg/t in case R and
  2265.5 → 1132.8 kg/t in case F. The saving is half
  the sulfate in either case, so the choice of case does not change the argument of D-002, only its size.
- **S1 Example 5**, the continuous diazotisation: 420 parts/h of aniline = 4.510 mol/h against 562 parts/h of
  product = 3.887 mol/h: **86.2 %**, against the 85 % stated. Its reducing liquor is given as "1120 parts" —
  exactly the amount Example 1 uses for 140 parts of aniline, a third of the aniline fed here. Either the figure
  is per third of an hour or it is a misprint for 3360; **the example does not say**, so only its yield,
  residence time and temperatures are used (open point 6).
- **Supplier shares** at 3 kt/a: aniline 2228 / 210 000; nitrite 1662 / 20 000; HCl 3247 / 26 400; caustic
  2893 / 113 000 in case L, 3262 / 113 000 in case R and 3401 / 113 000 in case F; sulfite-equivalent
  6917 / 8000 t/a.

## 8. Hazards to carry forward

| Hazard | Evidence | Consequence for the design |
|---|---|---|
| **Thermal decomposition of the diazonium salt** | S15 measures, for a different aromatic diazonium salt, a DSC exotherm at 73 °C with 137 J/g and an ARC onset at 62 °C, and derives a 24 h self-heat limit of 53.6 °C, recommending the salt be kept below about 47 °C; it cites a published figure of an initial decomposition temperature of about 27 °C for the aniline-derived salt and reports that 23 of 58 arenediazonium tetrafluoroborates have a 24 h limit below 25 °C. S17 says diazonium salts are never to be heated above 40 °C and that copper, tin, base and light lower the onset | Diazotise at 3-5 °C (section 4), hold no inventory (D-003), exclude copper and tin from the wetted parts, keep the liquor dark and consume it at once. **A DSC/ARC screening of this plant's own benzenediazonium chloride liquor is a prerequisite of any flowsheet** (open point 4) |
| **Accumulation of un-reacted nitrosating agent at low temperature** | S16: a 2.3 m³ glass-lined diazotiser over-cooled below its normal 30-40 °C band accumulated un-reacted nitrosating agent; the batch ran away from about 43 °C, decomposed from 56 °C and reached 301 °C and 16.6 bar adiabatically, destroying the vessel. Its isothermal work shows about 80 % of the heat still unreacted at the end of feed at 30 °C against 17 % at 50 °C | Running cold is **not** by itself safe: it stores the exotherm instead of releasing it. Nitrite feed must be interlocked to the measured temperature *and* to a nitrite end-point check, the feed rate limited to what the cooling can remove, and the reactor given relief sized on a decomposition, not on a boil-off |
| **Exotherm of the diazotisation** | S15 quotes a literature range of 65-150 kJ/mol and measures 86-175 kJ/mol | Cooling duty and the mixing-tube design follow from it; no value for aniline itself was read. With 80 % of this heat still stored at 30 °C (S16), the accumulated energy and not the steady duty sets the worst case |
| **Phenylhydrazine toxicity** | S12, S18, S19: acutely toxic by all three routes, a skin sensitiser, haemolytic with delayed symptoms, EU Carc. 1B and Muta. 2, ACGIH TLV 0.1 ppm with a skin notation, NIOSH ceiling 0.14 ppm and IDLH 15 ppm, oral LD50 80-250 mg/kg in four species. California lists the free base **and its salts** as carcinogens (S19) | Closed handling from the hydrolyser to the drum, no manual sampling of the hot liquor, local extraction at the centrifuge and dryer, no dusting. The decision not to isolate the free base (D-001) is part of the answer |
| **Phenylhydrazine as a fire and decomposition risk** | S12: flash point 88 °C closed cup, autoignition 174 °C, lower explosive limit 1.1 vol%, decomposition at 243.5 °C, reacts violently with lead dioxide and with strong oxidants; S17: the hydrochloride can sublime in a fire and burns to NOx and HCl | The hydrolyser runs at 100-104 °C, above the flash point of any free base present: inert the vapour space. Keep oxidants out of the building |
| **Aquatic toxicity** | S11: 96 h LC50 of 0.16-0.25 mg/L for zebrafish, an early-life-stage no-effect value of 0.49 µg/L, and a derived no-effect concentration of 0.049 µg/L; it reports a plant whose own discharge monitoring could not detect the substance at 500 µg/L, which is four orders of magnitude above that value | The brine may not go to a receiving water on a salt specification alone. Product recovery (D-004) is an environmental control, not only a yield measure |
| **Sulfur dioxide** | Set free in the hydrolysis, 150 kg/t* (F) to 286 kg/t* (L), 187 kg/t* in R | Closed transfer to an absorber, sized on L, the upper bound; the hydrolyser and the absorber must run in step |
| **Nitrous fumes** | Excess nitrite at the diazotisation | A scrubber, and destruction of the excess nitrite — S10 uses sulphamic acid for exactly this |

### The diazotisation window is bounded on both sides

The first two rows are not alternatives and neither one may be dropped: **the diazotisation has an upper and a
lower temperature limit, and they are set by different mechanisms.**

- **Above**, the diazonium salt itself decomposes. S15's salt has an ARC onset at 62 °C and a 24 h self-heat
  limit of 53.6 °C; the figure S15 cites for the aniline-derived salt is an initial decomposition temperature
  of about 27 °C, and S17 refuses any heating above 40 °C. The decomposition is gas-generating and, once it
  starts, is what carried S16's vessel to 301 °C and 16.6 bar.
- **Below**, the nitrosating agent does not react away as it is fed, and the batch stores its 65-175 kJ/mol
  (S15) as unreacted potential: about 80 % of it at 30 °C against 17 % at 50 °C (S16). A later disturbance —
  a cooling failure, a restart, a warm wash — then releases it all at once, which is precisely how S16's
  over-cooled batch ran away from 43 °C and decomposed from 56 °C.

Our selected condition, 3-5 °C (D-003, section 4), is **deep in the accumulation region**, and this brief
should not pretend otherwise. It is chosen because the decomposition limit for *this* salt may be as low as
about 27 °C, which leaves no isothermal window in which both mechanisms are comfortable, and because the
accumulation hazard is attacked by inventory rather than by temperature: the diazotisation is continuous in a
mixing tube holding grams, with the liquor consumed at once (D-003), so there is no batch in which hours of
nitrosating agent can build up. That substitution is a design argument, **not a measurement**, and it is only
valid while the tube stays in flow: a stopped or a backed-up mixing tube is a cold accumulated batch with no
relief, and must trip the aniline and nitrite feeds together.

What follows for the next deliverable: the screening of open point 4 must deliver **both** limits — the
decomposition onset and 24 h self-heat limit of this plant's own liquor, *and* the temperature at which its
nitrosation is fast enough to leave no accumulation at the design feed rate — plus the hold-up and hold time
at which the continuous tube stops being safer than a stirred vessel. If the two limits do not overlap, the
answer is less inventory still (S8's flow reactor), not a compromise temperature.

## 9. Property and model gaps

Components: aniline, benzenediazonium chloride, sodium phenyldiazosulfonate, sodium
phenylhydrazine-N-sulfonate (and the disulfonate), phenylhydrazine, its hydrochloride, HCl, NaNO2, NaHSO3,
Na2SO3, Na2SO4, NaHSO4, NaCl, SO2, water. Missing from the open sources read:

- heats of reaction of R1 to R4, and the heat of crystallisation of the hydrochloride; with them the adiabatic
  temperature rise of an accumulated diazotisation charge, which section 8 can at present only bound from
  S15's 65-175 kJ/mol for other salts;
- the solubility of phenylhydrazine hydrochloride in the mother liquor as a function of temperature and of
  sodium chloride content — the number that decides the yield, the 10 % loss S4 reports and, through it, the
  split between cases L, R and F of section 5: it is the one missing measurement that would collapse the sulfur
  and neutralisation ranges of this brief to single values. **No open quantitative solubility for the
  hydrochloride was found at all**: NOAA's sheet says only "very soluble" (S17);
- rates of the reduction and of the hydrolysis, and the side reaction that makes the tar S7's solvent-free runs
  end in;
- the acid-base behaviour that fixes the pH window S2 controls to 5.5-5.8, in a sulfite-buffered brine;
- activity coefficients of the mixed chloride/sulfate/sulfite brine. No ChemE-as-Code property method covers
  aqueous electrolytes of this strength (the same gap `sodium-nitrite-1` and `chlor-alkali-1` record).

Method proposal (ASSUMED, unqualified): specified conversions for the reactors, a specified split for the
crystalliser and the centrifuge, and an electrolyte model only when core offers one.

**Benchmarks**: the 87 % of S1 Example 1 and the 90.8 % of S4 Example 3 are design inputs, not independent
validation. The only independent plant data are the effluent analyses of S13 and S14 — and they are of an
ammonium-based plant. No open energy figure and no LCI dataset for phenylhydrazine was found.

## 10. Open points

1. Accept or change the product form (D-001), the capacity, the geography and the route; decide whether a free-base
   variant is also wanted.
2. Price an extraction step against the 10 % of product the salting-out leaves in the liquor (D-004), and decide
   whether product recovery is inside the boundary. The same work closes the L-to-F range of section 5: measure
   or estimate the dissolved product and the tar, and the sulfate, the sulfur dioxide and the neutralisation
   caustic become single numbers instead of bounds.
3. Find an outlet for 12.3-13.2 kt/a of mixed sodium chloride and sulfate brine, or a separation that makes two
   saleable salts; this is the number that decides whether the hydrogenation variant (D-002) is worth its 40 bar.
4. A DSC and ARC screening of this plant's own benzenediazonium chloride liquor, and from it **both** bounds of
   the diazotiser's safe window — the decomposition onset and 24 h self-heat limit above, and the temperature
   that leaves no accumulated nitrosating agent at the design feed rate below (section 8) — with the relief
   case, the maximum hold-up and the maximum hold time. If the two bounds do not overlap, the condition of
   section 4 changes.
5. How the sulfur dioxide of the hydrolysis is handled in a running plant, and whether it can be returned to the
   reducing liquor.
6. The reducing-liquor charge of S1 Example 5, on the original document (section 7).
7. A second open source for the yield of the selected route at plant scale; the range read is 72.8 % (S13/S14,
   our arithmetic) to 94 % (S3).
8. Materials of construction for the hydrolyser and the crystalliser, and the aniline grade limits.
9. Fuel, steam, power and cooling consumption; none was found in any open source.
10. The ECHA registered tonnage band and any current production figure: the only open figures read are from
    1988-1992 (S11).
11. Whether the ammonium variant of S13/S14 should be a variant of its own, given that it moves the burden from
    salt to ammonia.
12. The related issues listed in section 1.

**Next bounded deliverable (recommended):** a BFD with a balanced component material balance of route A on the
S1 Example 1 basis, including the mother liquor and the SO2, without energy figures. That balance must close
the sulfur on a single assumption about the dissolved product rather than carry the L-to-F range of this brief
(point 2). Points 1, 3 and 4 come first; point 4 is a prerequisite for any design of the diazotiser.

## 11. Status against #1582

| Acceptance item | Status |
|---|---|
| Check entries and issues, select a canonical product and route boundary | Entries checked, product form decided (D-001) and boundary proposed (sections 1, 4). Related issues **not checked** |
| Review design references, record edition/DOI/pages, access and reuse limits | Section 2; the licensed Ullmann's chapters were not read and nothing is taken from them |
| Compare industrial route alternatives, reusable operations and utilities | Sections 3 and 6 |
| Capacity, basis, feeds, product specification, geography, boundary | Section 4, unknowns marked |
| Next bounded deliverable, benchmarks and model gaps | Sections 9 and 10 |
| Simulation basis | Partly: feeds, reactions, conditions, wastes and hazards, with the sulfur, neutralisation and brine figures as a range bounded by cases L and F, with R between them (section 5), and not as a closed balance. Energy, kinetics, solubility, materials and the property method are open |
| Review and accept the brief, update Project fields | **Open: needs a person** |
