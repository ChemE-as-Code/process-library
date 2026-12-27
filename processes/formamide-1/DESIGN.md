# Formamide from methyl formate and ammonia | design brief for #1593

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a
simulated balance or an inventory. ASSUMED marks a choice or estimate without a source. Figures marked * are our own
calculations; section 5 or 6 shows the main ones.

## 1. Selected case and overlap (checked 2026-12-27)

### D-001 Canonical case: the two-step route

Methyl formate reacts with ammonia in the liquid phase, without a catalyst, to formamide and methanol. The methanol goes back to
the methyl formate synthesis.

- An open patent gives an example at plant scale, 4.5 t/h of product (S1), and two more give a full distillation sequence (S3, S4).
- No catalyst or salt enters the formamide section, so the product column does not have to separate them.
- The methyl formate section has a sourced design in this library: `formic-acid-1` (its D-005 and D-007).

The direct synthesis and the reaction column stay **variants** (section 3).

### D-002 Boundary: carbon monoxide, ammonia and make-up methanol in

The issue leaves two boundaries open. This brief selects the wider one, with the methyl formate section **inside**.

- **The methanol loop closes inside.** With methyl formate as the feed, the plant would export 0.711 kg* of methanol per kg of formamide.
  A later inventory would then have to allocate between product and methanol, although the same methanol only circulates.
  Inside the wider boundary methanol appears only as make-up.
- **No library process sells methyl formate.** In `formic-acid-1` it is an internal stream. The only supply is an open Tier-0 estimate.
- **The cost** is a second description of the same carbonylation section. A later flowsheet should take over the basis of
  `formic-acid-1` with a reference, not search for a new one.

**Not counted twice.** This plant has its own carbonylation section, sized for its own ester. It takes no ester from `formic-acid-1`, and
the methanol released here returns only to its own carbonylation. If one shared ester plant is modelled later, its carbon monoxide,
catalyst and steam must leave both entries. A merchant variant (methyl formate in, methanol out) can cut at the two streams between the sections:
ester to the aminolysis, methanol back.

### Overlap

| Library item | What it holds | Relation |
|---|---|---|
| `formic-acid-1` | Methanol carbonylation (80 °C, 45 bar(a), 30 % methanol conversion, 92 % CO yield), then hydrolysis | Same first section; different second section and product. It makes 6.93 t/h* of fresh ester, this case needs 6.06 t/h* |
| `dmf-1` | Direct carbonylation of dimethylamine with methoxide catalyst | The amine analogue of route B in section 3. Different product, no shared stream |
| `ammonia-1` | Refrigerated liquid ammonia, at least 99.5 wt%, 240 K | Supplier |
| `methanol-1` | Grade AA methanol | Supplier of the make-up |
| `sodium-methoxide-1` | 30 wt% solution in methanol | Supplier of the carbonylation catalyst |
| `hydrogen-cyanide-1` | Andrussow process from methane and ammonia | No formamide used. Dehydration of formamide is another route to the same product; `coverage.yaml` lists no such variant |
| Open Tier-0 activity `methyl-formate-methanol-carbonylation` in `lci/open/chemicals-feeds-c1.yaml` | Methyl formate at stoichiometry, ASSUMED energy | Would serve the merchant variant only. Unchanged by this brief |
| `coverage.yaml` | No formamide and no methyl formate entry | Proposal in section 9 |

No process in this library was found that buys formamide. The issues named in #1593 (#1445, #1521, #127, #174, #306) were **not checked**:
this work had no access to GitHub issues.

## 2. Source register

All accessed 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no patent
clearance is implied. Patents were read as Google Patents text, not checked on a scan.

| Id | Source and year | Locator | Access and read status | Used for | Reuse limits |
|---|---|---|---|---|---|
| S1 | [US 4 134 915](https://patents.google.com/patent/US4134915A/en), Hohenschutz et al. (BASF), 1979 | Description, example, claims 1-5 | Open. Read | Loop reactor: conditions, size, flows, yield; heat load only through an ASSUMED correction (below) | Facts only |
| S2 | [US 4 659 866](https://patents.google.com/patent/US4659866A/en), Bott et al. (BASF), 1987 | Description, example, claims 1-2 | Open. Read | Reaction column; bottom temperature limits; nitrogen in the methanol; back-reaction | Facts only |
| S3 | [JP H11-124359 A](https://patents.google.com/patent/JPH11124359A/en), Mitsubishi Rayon, 1999 | Paragraphs 0001-0023: examples 1-3, comparative examples 1-3 | Open. Machine translation read | Ammonia excess, diformamide, three-column work-up | Facts only |
| S4 | [JP 2002-003458 A](https://patents.google.com/patent/JP2002003458A/en), Mitsubishi Gas Chemical, 2002 | Paragraphs 0001-0016: example 1, comparative example 1 | Open. Machine translation read; its table 1 is an image and was not read | Methanol column, treatment of the heavy recycle, fouling | Facts only |
| S5 | [US 2 106 579](https://patents.google.com/patent/US2106579A/en), Tanner (Du Pont), 1938 | Description | Open. Read; the run table is garbled in the text and not used | Speed and equilibrium of the reaction | Facts only |
| S6 | [DE 199 01 744 A1](https://patents.google.com/patent/DE19901744A1/en), Dahlhaus et al. (BASF), 2000 | Description, examples 1-3 | Open. Read in German and machine translation | Direct route; decomposition products | Facts only |
| S7 | [US 1 567 312](https://patents.google.com/patent/US1567312A/en), Wietzel (BASF), 1925 | Description, first part | Open. Read in part | Liquid ammonia as a feed that absorbs heat | Facts only |
| S8 | NIST Chemistry WebBook, SRD 69, [formamide](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75127&Units=SI&Mask=7) | Condensed phase and phase change data | Open to read. Read | Antoine coefficients, heat of vaporisation, heat capacity, a second formation enthalpy | Copyright US Secretary of Commerce: single values with citation |
| S9 | `chemicals` 1.5.2 (Caleb Bell, MIT licence), queried in Python | `Hfl` and `Hfg`, method CRC (CRC Handbook) | Package queried; the handbook was not read | Formation enthalpies in section 6 | Single facts with their source (ADR 0037) |
| S10 | ILO/WHO [ICSC 0891](https://inchem.org/documents/icsc/icsc/eics0891.htm), Formamide, April 2013 | Whole card | Open. Read | Decomposition, corrosion, health and fire data | Facts with citation |
| S11 | Syracuse Research Corporation for the US National Toxicology Program, draft executive summary on formamide, November 1988, revised February 1989, [PDF](https://ntp.niehs.nih.gov/ntp/htdocs/chem_background/exsumpdf/formamide_508.pdf) | pp. 1-10 | Open. Those pages read | Routes, uses, commercial grades, one vapour pressure | Facts with citation; a draft, partly citing an encyclopedia |
| S12 | Eastman Chemical, sales specification T51385-2, 1 February 2018, [PDF](https://www.eastman.com/supplemental/salespecs/71104437.pdf) | Whole sheet | Open. Read | Product limits of one supplier | Facts with citation |
| S13 | BASF, [formamide product page](https://products.basf.com/global/en/ci/formamide) | Product table | Open. Read in part | Assay of a second supplier | Facts with citation |
| S14 | Aspects of the hydrolysis of formamide, Can. J. Chem., [doi:10.1139/v02-166](https://doi.org/10.1139/v02-166) | Abstract, from the Crossref record | **Abstract only** | Rate constants of hydrolysis at 120 °C | Facts with citation |
| S15 | `processes/formic-acid-1/DESIGN.md` | D-003, D-005 to D-007, D-011, D-015 | Library, read | Basis of the methyl formate section; methanol heat of vaporisation and heat capacity | Own work, CC BY 4.0 |
| - | Ullmann's, Formamides, [doi:10.1002/14356007.a12_001.pub2](https://doi.org/10.1002/14356007.a12_001.pub2) | #1593 gives Sec. 2.1-2.8 and Ch. 5 | Licensed, **not read here** | Nothing: a pointer only | No value, text or figure taken |

The ECHA support document on formamide could not be opened: the site refused the download.

### Inconsistencies found in the sources

- **S1, heat load.** The patent states about 5·10⁶ J/h for 4.5 t/h. That would warm its 110 m³/h of cooling water by only 0.01 K*, while 5·10⁹ J/h
  would warm it by 11 K*. A correction to **5·10⁹ J/h is ASSUMED**: it is our inference from the water flow, not a value in the patent, and no
  scan or other family member was checked for it.
- **S1, ammonia.** 1.7 t/h matches the product, but the 2150 m³/h (S.T.P.) beside it is only 1.63 t/h* and would mean 103 %* yield. We use the mass.
- **S2, feed.** The example names 1100 g of formamide as the feed. Its mole ratio of 1:1 with 312 g of ammonia only fits methyl formate, so we read that.
- **S3, product.** Product plus purged column bottoms come to about 104 %* of the theoretical formamide. Its distillation flows are not used for a balance.

## 3. Route comparison

| | A. Two-step, loop reactor (selected) | A2. Two-step, reaction column (variant) | B. Direct synthesis (variant) |
|---|---|---|---|
| Reaction | R1, then R2 (section 5) | R1, then R2 | CO + NH3 -> HCONH2 in methanol |
| Catalyst | Methoxide in R1 only | Methoxide in R1 only | Sodium methoxide, which turns into sodium diformylamide (S6) |
| Conditions of the formamide step | 55 °C, about 2.7 bar at the reactor inlet (S1 example) | 15-30 plates, atmospheric to about 2 bar, bottom 110-130 °C (S2) | 100 °C and 40 bar with pure CO; 120 bar with a gas of CO:H2 45:55 (S6) |
| Feed ratio | About stoichiometric (S1); NH3 to ester 1.03 mol/mol (S3) | 1:1 (S2) | NH3:CO:methanol 1:1.25:1 mol (S6) |
| Yield | About 99 % (S1); 93 % for the worked-up product in S3 | Reaction near complete; 97 %* product in the example, the rest in the last overhead (S2) | 96 % on ammonia (S6) |
| Separation | Low boilers, methanol, vacuum finishing | Pure methanol as a side product of the column, vacuum stripping | CO let-down, methanol off, formamide distilled at about 23 mbar from the catalyst; 10 % of the bottoms purged (S6) |
| Methanol returned | Needs its own column; 300-500 ppm bound nitrogen in earlier processes (S2) | Below 100 ppm nitrogen (S2) | Stays in one loop with the reactor |
| Main drawback | Two sections; methanol evaporated in both | Long liquid hold-up on hot trays; one small example (1.1 kg/h ester) | High pressure for all of the feed; salt and catalyst in the formamide column |
| Evidence | Plant-scale example | Laboratory example | 230 ml autoclave |
| Library reuse | `formic-acid-1`, first section | The same | `dmf-1`, reaction and catalyst handling |

Net consumption is the same for all three: one mole each of carbon monoxide and ammonia. A is selected for the strength of its evidence, not because a
cost or energy comparison was made. **A2 deserves a second look** at the PFD stage: it returns cleaner methanol and may save a column.
B is attractive where cheap CO-containing gas is available, since it does not need pure CO (S6).

Dehydration of ammonium formate and synthesis from carbon dioxide were not compared: no source on them was read.

## 4. Design basis (proposed)

| Item | Proposal | Basis |
|---|---|---|
| Capacity | 4500 kg/h formamide, 36 kt/a* | ASSUMED: the scale of S1's example, so that it can serve as a benchmark. **Not a market figure**: no current volume was found. S11 reports 1-10 million lb/a for one US producer in 1977 |
| Operating time | 8000 h/a, continuous | ASSUMED, library practice |
| Functional unit | 1 kg formamide at the stated grade | ASSUMED |
| Carbon monoxide | 99 mol%, rest as nitrogen, dry, 303 K, 200 kPa(a) | ASSUMED, as `formic-acid-1` (D-003) |
| Ammonia | Liquid from `ammonia-1`, at least 99.5 wt%, 240 K, 110 kPa(a); vaporised before the reactor | That folder's basis. S1 feeds gas near atmospheric pressure |
| Methanol make-up | `methanol-1`, Grade AA | Amount **open** (section 5) |
| Methyl formate to the aminolysis | 96 wt%, rest methanol | `formic-acid-1` D-007; S1 used 97 % |
| Product | Liquid, at least 99.5 wt% | S13: 99.5 % minimum. S11 reports 75-99.5 % for commercial grades |
| Impurity limits | Methanol 0.10 %, water 0.10 %, ammonium 0.10 %, iron 1 ppm, colour 30 APHA, all as maxima | S12, one supplier's 99.7 % grade, taken as a target. No product standard was read |
| Product state | About 40 °C, atmospheric, dry and under nitrogen | ASSUMED. It melts at about 2.5 °C and is hygroscopic (S10), so lines may need heating |
| Geography | Generic | ASSUMED |

### Aminolysis reactor

| Item | Proposal | Basis |
|---|---|---|
| Type | Vertical vessel kept full of liquid, pumped external loop with a water cooler; ammonia drawn in by a jet nozzle in the loop | S1 |
| Temperature | 55 °C in the reactor, 35 °C after the cooler | S1 example; claimed range 30-90 °C |
| Pressure | About 2.7 bar at the inlet | S1 example |
| Circulation | About 10 volumes returned per volume withdrawn | S1: preferably 8-12; the example has 82 to 8 m³/h |
| Volume and residence time | 7.1 m³*, 0.89 h* on the withdrawn stream | S1 example dimensions, 1.1 m by 7.5 m |
| Ammonia to ester | 1.03 mol/mol | S3 example 1. At 0.97 S3 found 2500 ppm diformamide, against less than about 10 ppm at 1.03. S1 says that no excess is needed |
| Conversion per pass | 99 % of the ester | S3: 99.0 % at 40-45 °C and atmospheric pressure. **ASSUMED** to hold at 55 °C |

S5 found the first 97 % of the reaction almost instantaneous at ordinary temperature, the last 3 % to take hours, and an equilibrium of about 99 % formamide and
methanol at 20 °C that changes little between 10 and 60 °C. **No rate law was found**, so the volume is a scale-over from S1, not a design.

### Proposed boundary

**Inside:** CO compression, carbonylation of methanol, ester column, catalyst purge, ammonia vaporiser, aminolysis loop, low-boiler column, methanol
column, vacuum stripper and product column with their vacuum system, off-gas wash and oxidiser, product storage and loading.

**Outside:** production of carbon monoxide, ammonia, methanol and sodium methoxide; combustion or disposal of the purges; wastewater treatment; use of the product.

## 5. Reactions, loops and stoichiometry

| Id | Reaction | Role |
|---|---|---|
| R1 | CO + CH3OH -> HCOOCH3 | Methyl formate synthesis, methoxide catalyst (S15) |
| R2 | HCOOCH3 + NH3 <-> HCONH2 + CH3OH | Aminolysis, no catalyst. The reverse is quicker when ammonia is present (S2) |
| R3 | CO + NH3 -> HCONH2 | Sum of R1 and R2 |
| R4 | HCONH2 -> NH3 + CO; HCONH2 -> HCN + H2O | Thermal decomposition: products from S6, equations ours |
| R5 | HCONH2 + H2O -> HCOONH4 | Hydrolysis: S3 names formic acid and ammonia; written as the salt |
| R6 | 2 HCONH2 -> (HCO)2NH + NH3 | Diformamide. The equation is ours, consistent with S3's finding that ammonia suppresses it |
| R7 | (HCO)2NH + CH3OH -> HCONH2 + HCOOCH3 | Removal of diformamide with methanol, without a catalyst (S4) |

All are balanced in C, H, N and O.

**Per kg formamide by stoichiometry**, with molar masses CO 28.010, NH3 17.031, HCOOCH3 60.052, CH3OH 32.042 and HCONH2 45.041 g/mol:

| R2, in | kg | R2, out | kg |
|---|---|---|---|
| Methyl formate: 60.052 / 45.041 | 1.33327 | Formamide | 1.00000 |
| Ammonia: 17.031 / 45.041 | 0.37812 | Methanol: 32.042 / 45.041 | 0.71140 |
| **Sum** | **1.71140** (rounded) | **Sum** | **1.71140** |

| R3, in | kg | R3, out | kg |
|---|---|---|---|
| Carbon monoxide: 28.010 / 45.041 | 0.62188 | Formamide | 1.00000 |
| Ammonia | 0.37812 | | |
| **Sum** | **1.00000** | **Sum** | **1.00000** |

**Estimate with losses**: formamide yield 99 % on ester and on net ammonia (S1), CO yield 92 % (S15, once through).

| | Per kg formamide | At 4500 kg/h |
|---|---|---|
| Methyl formate: 1.33327 / 0.99 | 1.347 kg | 6.06 t/h |
| Ammonia, net: 0.37812 / 0.99 | 0.382 kg | 1.72 t/h |
| Carbon monoxide: 0.62188 / (0.99 x 0.92) | 0.683 kg | 3.07 t/h |
| CO in the carbonylation vent: 8 % of that | 0.055 kg | 0.25 t/h |
| CO2 if that vent is burnt: x 44.009 / 28.010 | 0.086 kg | 0.39 t/h |

S1's example supports the 99 %: 6.2 t/h of 97 % ester gives 4.5 t/h of 99 % formamide, 98.8 %* on ester and 99.1 %* on the stated 1.7 t/h of ammonia.
S3 reaches 93 % for the worked-up product, or 88 % without returning the column bottoms. The 99 % is therefore the **upper end**, and purges must be added.

### Loops

- **Ammonia and ester.** About 1 % of the ester and the excess ammonia leave the reactor unreacted (S3: 0.8 and 0.9 wt%). They go overhead
  with the methanol. In a methanol column they leave at the top (S4 describes this for the ester) and return to the reactor suction. Inerts leave by a small vent through the
  ammonia wash. If the excess were not recycled, ammonia use would rise by 3 %.
- **Methanol, main loop.** Each mole of ester consumed releases one mole of methanol, which returns to R1: 0.711 kg/kg. At 30 % conversion per pass, about
  10.8 t/h* of methanol enters the carbonylation in total, most of it recycled inside that section.
- **Methanol, make-up.** It replaces methanol lost in vents, the product, the catalyst purge and the ester lost to by-products, less the methanol that comes with the
  catalyst solution. Amount **open**. `formic-acid-1` needs 12.5 g per kg of its product, but with other losses, so it is not carried over.
- **Quality of the returned methanol.** Water destroys the methoxide; `formic-acid-1` limits it to 100 ppm. Ammonia and formamide in the methanol are the new risk:
  they revert to ester and leave 300-500 ppm of bound nitrogen in earlier processes, which then needed costly purification (S2). S2 reached less than 100 ppm.
  What the methoxide catalyst tolerates is **open**.
- **Heavies.** The product column bottoms go back to the low-boiler column, with a purge. S4's line was blocked by a black deposit after
  one week without added methanol, and ran for two weeks with it. S3 and S4 purge about a quarter* of the bottoms; the purge for this case is **open**.

## 6. Heat and pressure limits

Formation enthalpies at 25 °C in kJ/mol, S9: liquid methyl formate -386.1, methanol -239.2, formamide -254.0; gaseous ammonia -45.9 and carbon monoxide -110.5.

| Step | Heat of reaction | At 4500 kg/h |
|---|---|---|
| R1 | -386.1 + 110.5 + 239.2 = -36.4 kJ/mol | `formic-acid-1` uses -37.7 from other data |
| R2, gaseous ammonia | -254.0 - 239.2 + 386.1 + 45.9 = **-61.2 kJ/mol** | 1.72 MW, at 99 % yield |
| R3 | -97.6 kJ/mol | Sum |

- **Calculated enthalpy.** R2 is -61.2 kJ/mol from S9 alone. With S8's -251 kJ/mol for formamide instead, it is -58.2 kJ/mol*. Neither value uses S1.
- **Estimates from S1, kept separate.** They are cooling duties, not reaction enthalpies:
  - With the **ASSUMED** correction of S1's printed 5·10⁶ to 5·10⁹ J/h (section 2), the duty would be about 1.39 MW*, or 50 kJ/mol* of formamide. The patent
    states neither figure.
  - The example's loop flow and temperatures give about 1.1 MW* (82 m³/h, 20 K, density 980 kg/m³ ASSUMED), without that correction.
- Both estimates are below the calculated 1.72 MW. Cold feeds and evaporation may explain part of the gap; the rest is **open**. The cooler should be sized
  on the calculated 61.2 kJ/mol until a measured value is found.
- **Cooling cannot fail safely by itself.** The heat would warm the product mixture by about 320 K* if nothing evaporated (heat capacity 2.45 kJ/(kg K)*
  from 107.6 (S8) and 81.1 J/(mol K) (S15)). The loop flow is what limits the rise to about 20 K.
- **Cooling water is enough** for the reactor (`utility-cooling-tower`, 25 °C supply).

**Decomposition and pressure.** Formamide decomposes from about 180 °C and gives off ammonia and hydrogen cyanide (S10); S6 adds carbon monoxide and water. S2 keeps its column
bottom at 110-130 °C because hotter operation frees ammonia. Vapour pressure from S8's coefficients (70-210 °C):

| Temperature, °C | 110 | 120 | 130 | 180 |
|---|---|---|---|---|
| Pressure, mbar* | 14 | 23 | 38 | 330 |

- **D-003 Process-side limit 130 °C** wherever formamide is concentrated. Formamide must then boil below about 38 mbar, so finishing is under vacuum.
- The table agrees with S3 (13 mbar and 110 °C at the column top), S6 (about 23 mbar) and S11 (29.7 mmHg, or 39.6 mbar, at 129.4 °C against 37 mbar* here).
- **Steam must be let down.** Steam at 11 bar(a) from `utility-steam-ng-boiler` condenses at about 184 °C, above the decomposition temperature. About 4.5 bar(a), 148 °C, is proposed.
- **Hydrolysis.** In pure water at 120 °C S14's rate constant, 1.09·10⁻⁶ per second, gives a half-life of about 7 days*; acids and especially bases speed it up. Water is therefore the
  limit: 0.1 wt% can destroy at most 0.25 wt%* of the formamide. Dry feeds, short hold-up and no wash water returned to the columns are the handles.

**Proposed work-up** (conditions from example 1 of S3 and S4):

| Unit | Pressure | Top / bottom | Duty |
|---|---|---|---|
| Low-boiler column | Atmospheric | 56 / 110 °C | Methanol, ammonia and ester overhead |
| Methanol column | **Open** | **Open** | Ester and ammonia to the reactor, dry methanol to R1 |
| Vacuum stripper | 107 mbar | 13 / 110 °C | Last methanol. The 13 °C top needs `utility-chiller` |
| Product column | 13 mbar | 110 / 120 °C | Formamide overhead, 99.9 % in S3 and S4; heavies at the bottom |

S2 obtains more than 99 % formamide as the bottom product of a 30 mbar stripper. Whether the product column is needed for the 99.5 % grade is **open**; it is kept
because iron, salts and diformamide stay in the bottoms.

**Lower bound of the work-up heat.** Evaporating the methanol of R2 once (35.3 kJ/mol, S15) and the formamide once (64.0 kJ/mol, S8) takes
0.78 + 1.42 = 2.2 MJ/kg* (0.61 kWh/kg, 2.8 MW). Reflux, the methanol column and the whole ester section come on top. No plant value was found.

## 7. Off-gas, effluents and hazards

- **Carbonylation vent.** Carbon monoxide, nitrogen and ester vapour: thermal oxidiser, as in `formic-acid-1`. Recycling the gas would cut the 8 % loss: **open**.
- **Aminolysis and column vents, vacuum pump discharge.** Ammonia, ester, methanol and traces of formamide: water wash, then the oxidiser. Burning
  ammonia forms NOx, so the wash comes first (judgement). Wash duty and NOx are **open**, and no emission limit was read.
- **Wash water and vacuum condensate.** Ammonia, methanol, formamide: biological treatment (`utility-wwtp`). S11 reports slow degradation in short activated-sludge tests, more than 30 % of
  the oxygen demand in two weeks, so the load needs a check.
- **Purges.** Column heavies and the methoxide and formate purge: incineration. Amounts **open**.

| Hazard | Facts | Consequence |
|---|---|---|
| **Formamide, reproductive toxicity** | May damage fertility or the unborn child; absorbed through the skin, by inhalation and by swallowing; limit 1 ppm as an 8 h average with a skin note, animal carcinogen of unknown relevance to humans (S10) | Closed handling: sealless pumps, closed sampling and loading, vented drains, no skin contact (judgement). Legal classification by region is to be checked |
| **Decomposition** | Hydrogen cyanide, ammonia and carbon monoxide (S6, S10) | High-temperature trips on the reboilers, let-down steam, HCN and CO detection at the vacuum section |
| **Carbon monoxide** | Compressed to about 45 bar in the ester section | Gas detection, as in `formic-acid-1` |
| **Ammonia** | Toxic; liquid storage and vaporiser | Backflow of loop liquid into the ammonia line must be prevented: the jet nozzle sucks only while the pump runs |
| **Loss of cooling or circulation** | Fast and strongly exothermic reaction (section 6); ammonia dissolves less well when hot (S1) | Low-flow and high-temperature trips close both feeds; relief for boiling ester and ammonia |
| **Accumulated feed** | Ester without ammonia, or the reverse, reacts later | Ratio control with a feed trip |
| **Fire** | Methyl formate boils near 32 °C and is flammable, methanol is flammable; formamide is combustible, flash point 120 °C (S10) | Nitrogen blanketing, closed ester storage |

**Materials.** S1 used chromium-nickel steel for the reactor, cooler, pump and nozzle. Formamide attacks aluminium, brass, copper, iron and lead (S10), and the product limit is 1 ppm iron, so
carbon steel is excluded for wetted parts. The grade is **open**.

## 8. Library links, model and benchmark gaps

| Need | Library process | Status |
|---|---|---|
| Ammonia, methanol make-up, sodium methoxide | `ammonia-1`, `methanol-1`, `sodium-methoxide-1` | Available |
| Carbon monoxide | None as a product. `lci/mappings.yaml` has `carbon-monoxide` with an open Tier-0 estimate | **Gap**: the largest feed by mass |
| Steam, cooling water, chilled water | `utility-steam-ng-boiler`, `utility-cooling-tower`, `utility-chiller` | Available |
| Wastewater | `utility-wwtp` | Available; formamide load to check |
| Electricity | Background | S1: about 30 kW for the loop pump. CO compressor from `formic-acid-1`, 470 kW for its size |

**Model gaps**

- Components: CO, N2, NH3, HCOOCH3, CH3OH, HCONH2, H2O, HCOONH4, (HCO)2NH, NaOCH3, HCOONa.
- **No phase equilibrium data were found** for methanol, methyl formate or ammonia with formamide. One search was made. A first balance needs specified splits, as in `formic-acid-1` (D-006);
  an activity model (NRTL or similar) with ammonia as a dissolved gas would follow. S2's 0.3-1 wt% formamide in the methanol vapour is a check point.
- **No rate law** for R2, R4 or R6. S14 gives R5 in dilute water only, not in formamide.
- Heat of mixing of the product liquid is not known; it affects section 6.

**Possible benchmark.** S1's example, held to our stated reading: 6.2 t/h of 97 % ester and 1.7 t/h of ammonia to 4.5 t/h of 99 % product, loop 55 to 35 °C. A flowsheet
that takes its basis from S1 cannot also be validated by it, so independent checks are S3's reactor outlet (57.4 % formamide, 40.9 % methanol, 0.9 % ammonia, 0.8 % ester) and the
column temperatures of S3 and S4. `benchmarks/` has no formamide entry. No open plant value for steam, power or carbon monoxide per t was found.

## 9. Next deliverable and open decisions

**Next bounded deliverable: a BFD and a balanced PFD of route A at the section 4 basis**, with the methyl formate section taken from `formic-acid-1`, both methanol loops closed,
the ammonia and ester recycle, the purges and the vents. No inventory, P&ID, layout or 3D follows automatically.

Proposed `coverage.yaml` entry, **not made here**: id `formamide`, chemical `formamide`, family `nitrogen-organics`, unranked (ADR 0073), volume band n/a, variants
`methyl-formate-aminolysis` and `direct-carbonylation`.

Open points for the reviewer:

1. **Acceptance of this brief by a person.** It is unreviewed.
2. Boundary D-002: ester section inside, or merchant methyl formate with a methanol credit.
3. Capacity: 36 kt/a is S1's scale, not a market size.
4. Loop reactor with separate columns, or S2's reaction column.
5. Grade: 99.5 or 99.7 wt%, and whether the product column is needed.
6. Source and purity of the carbon monoxide.
7. Nitrogen and water limits of the methanol returned to the methoxide catalyst.
8. Heat of reaction R2: calculated as -61.2 kJ/mol (S9), or -58.2 with S8's formamide value; no measured value was found. Separately, whether the ASSUMED
   correction of S1's printed heat load holds; the 1.39 MW and 50 kJ/mol derived from it are cooling-duty estimates, not a bound on the enthalpy.
9. Purge rates, methanol make-up, and the real overall yield between 93 and 99 %.
10. Vapour-liquid equilibrium and kinetic data; a literature search beyond the one made here.
11. Emission limits for the wash and oxidiser, and the legal classification of formamide.
