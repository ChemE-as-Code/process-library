# Sodium hypochlorite solution from chlorine and caustic soda | design brief for #1568

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a
simulated balance or an inventory. ASSUMED marks a choice or estimate without a source. Figures marked * are
calculated in section 5 or 6. "Available chlorine" is the oxidising power stated as Cl2 (S2, section 1.2).

## 1. Selected case and overlap (checked 2026-12-27)

### D-001 Canonical case: a bleach-liquor absorber next to chlor-alkali-1

Chlorine gas is absorbed in circulating, cooled, dilute caustic soda and sold as sodium hypochlorite solution.

- Both feeds are products of one library plant, `chlor-alkali-1`, delivered as gas and as 50 wt% solution.
- It is the common industrial form: most European producers are chlor-alkali manufacturers (S2, section 2.1.1).
- The chemistry, temperature limit, emission level and failure modes are in open sources that were read (S1 to S4).
- Its product is the one the open Tier-0 activity already estimates, so a later dataset can replace that estimate.

On-site electrochlorination and solid calcium hypochlorite stay **variants**, each for a later entry (section 3): they
share neither the reactor nor the product form.

### D-002 The saleable-bleach unit is not the emergency absorber

A chlor-alkali plant's chlorine absorption unit takes up dilute waste gas in normal operation and the whole cell-room
output in an emergency. Its liquor is usually too weak to sell, but can feed the commercial hypochlorite unit (S1, 2.6.12).
The canonical case is that **commercial unit**. The two duties conflict: absorption works best above about 8 % caustic, while
the product must leave with a few tenths of a percent (S4, p. 16). Using one vessel for both was part of the 2003 Glendale
release (section 7). The emergency unit stays outside the boundary.

### Overlap

| Library item | What it holds | Relation |
|---|---|---|
| `chlor-alkali-1` | 100 kt/a chlorine as dry gas, 50 wt% caustic soda | Supplier of both feeds. Its boundary (DESIGN.md section 1, D-001) leaves the absorption unit out, so nothing is counted twice |
| Open Tier-0 activity `sodium-hypochlorite-chlorine-caustic-soda` in `lci/open/inorganics-gases-fertilisers.yaml` | Chlorine and caustic at stoichiometry, 0.05 kWh/kg ASSUMED, per kg NaOCl | Same product and reaction, a screening estimate. It stays as it is; this brief adds no dataset |
| `sodium-chlorate-1` | Undivided cells and reaction tanks | Start for the electrochlorination variant. There the chlorate reaction is wanted; here it is a loss |
| Tail-gas scrubbers of other entries, e.g. `aluminium-chloride-anhydrous-1` | Weak hypochlorite liquors as wastewater | Not a product, no overlap |
| `coverage.yaml` | No hypochlorite entry | Proposal in section 9 |

No library process was found that buys hypochlorite through a linked exchange. `utility-cooling-tower` names it as a biocide in an omitted
input. The issues named in #1568 (#909, #1157, #1287, #1385, #952, #1324, #1117, #1447, #174, #306) were **not checked**: this work
had no access to GitHub issues.

## 2. Source register

All accessed 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no patent
clearance is implied. Patents were read as Google Patents text, not checked on a scan.

| Id | Source and year | Locator | Access and read status | Used for | Reuse limits |
|---|---|---|---|---|---|
| S1 | European Commission JRC, BAT Reference Document for the Production of Chlor-alkali, 2014, [doi:10.2791/13138](https://doi.org/10.2791/13138), [PDF](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/CAK_BREF_102014.pdf) | 2.6.12 (pp. 45-48); 4.3.5.1-4.3.5.2 (pp. 200-206); 4.3.6.3.4 (pp. 220-223); BAT 8 (p. 258) | Open. Those sections read, in the Internet Archive's copy of the PDF because the site returned no PDF to us | Reactions, 55 °C limit, salt limit, absorber types, emission level, bleach destruction | Facts with citation. Its figures belong to third parties: not reused |
| S2 | EU Risk Assessment Report, Sodium hypochlorite, final report, November 2007, rapporteur Italy, [ECHA](https://echa.europa.eu/documents/10162/330fee6d-3220-4db1-add3-3df9bbc2e5e5) | 1.2-1.4 (pp. 7-9); 2.1 (p. 11); 2.2 (p. 13); 2.4 (pp. 20-22) | Open. Those sections read, in the Internet Archive's copy because the site blocked the download | Strengths, residual alkali, impurities, volume, stability, catalysts | Facts with citation |
| S3 | [US 4 780 303](https://patents.google.com/patent/US4780303A/en), Dugua (Ugine Kuhlmann), 1988 | Description, example, claim | Open. Read | Column liquor limits, 20-30 °C operation, cooler on the circulation loop, example composition | Facts only |
| S4 | US Chemical Safety Board, DPC Enterprises Glendale, investigation report, February 2007, [PDF](https://www.csb.gov/assets/1/20/DPC2-_Final.pdf) | pp. 6, 16-18, 22; Appendix B (pp. 49-52) | Open. Those pages read | Batch absorber practice, redox alarms, over-chlorination | US government report; facts only |
| S5 | US Chemical Safety Board, MGPI Processing case study, published January 2018, [PDF](https://www.csb.gov/assets/1/20/mgpi_case_study.pdf) | pp. 5, 9, 10 | Open. Those pages read | Acid mixing accident | As S4 |
| S6 | [US 4 330 521](https://patents.google.com/patent/US4330521A/en), Glineur (Solvay), 1982 | Description | Open. Read | Redox and pH control with a varying chlorine flow | Facts only |
| S7 | US EPA and NSF, ETV verification statement, ClorTec T-12, January 2001, [PDF](https://archive.epa.gov/nrmrl/archive-etv/web/pdf/02_vs_exceltec.pdf) | pp. VS-i to VS-iii and the consumption paragraph | Open. Read | Electrochlorination: strength, salt, power, water | Facts with citation; one small unit |
| S8 | [US 3 954 948](https://patents.google.com/patent/US3954948A/en), Sakowski (Olin), 1976 | Description, equations 1-3, first example | Open. Read in part | High-strength calcium hypochlorite | Facts only |
| S9 | [US 4 849 201](https://patents.google.com/patent/US4849201A/en), Smith et al. (US Army), 1989 | Description | Open. Read in part | Chlorinated lime from a lime slurry | Facts only |
| S10 | Wagman et al., NBS Tables of Chemical Thermodynamic Properties, J. Phys. Chem. Ref. Data 11, Suppl. 2, 1982, [PDF](https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf) | pp. 2-38, 2-47, 2-299, 2-300 | Open. Values read on the scanned pages | Enthalpies in section 6 | Single values with citation |
| S11 | ILO/WHO [ICSC 1119](https://inchem.org/documents/icsc/icsc/eics1119.htm), Sodium hypochlorite solution, 2017 | Whole card | Open. Read | Density, hazards | Facts with citation |
| - | Ullmann's, Chlorine Oxides and Chlorine Oxygen Acids, [doi:10.1002/14356007.a06_483.pub3](https://doi.org/10.1002/14356007.a06_483.pub3) | #1568 gives Sec. 2-4, pp. 4-15 | Licensed, **not read here** | Nothing: a pointer only | No value, text or figure taken |

## 3. Route comparison

| | A. Chlorine into caustic soda (selected) | B. On-site electrochlorination (variant) | C. Solid calcium hypochlorite (variant) |
|---|---|---|---|
| Reaction | R1, section 5 | NaCl + H2O -> NaOCl + H2 (undivided cell) | 2 Ca(OH)2 + 2 Cl2 -> Ca(OCl)2 + CaCl2 + 2 H2O |
| Product | Solution, 12-14 wt% available chlorine as generally made (S2) | Solution, 0.8 % as chlorine (S7) | High-strength: about 74 % Ca(OCl)2 after drying in S8's example, 73 %* available chlorine. Chlorinated lime: 30-50 % available chlorine (S9) |
| Reactor | Packed column or ejector, circulation, cooler (S1) | Cell with softener and brine make-up (S7) | Stirred slurry chlorinator, filter, dryer (S8, S9) |
| Conditions | 20-30 °C in S3; below 55 °C at all times (S1) | Not stated in the part read | Chlorination preferably 20-30 °C, product 40-95 °C in the dryer (S8); below 40 °C against chlorate (S9) |
| Feeds per kg available chlorine | 1 kg Cl2, 1.13 kg* NaOH plus the residual | 4.11 kg salt, 5.0 times* stoichiometry; 7.7 kWh* AC (S7: 3.5 kWh/lb) | Chlorine and lime; S8 also uses caustic soda. No balance made |
| By-product | Salt, stays in the solution | Hydrogen, 0.028 kg*, vented and to be diluted with air; unused salt stays in the solution | Salt or calcium chloride liquor |
| Scale and use | Merchant product | At the point of use, no chlorine handling | Merchant solid, transported and stored |
| Library reuse | `chlor-alkali-1` feeds, an absorber with a cooled loop | Cell model of `sodium-chlorate-1` | `hydrated-lime-1`; no model for the chlorinator and dryer |

Not covered by an open source read here: the dry chlorination of hydrated lime in a drum (bleaching powder, tropical grade), and
hypochlorous acid from chlorine water with limestone. Both are named by #1568 and stay **open**. High-strength sodium
hypochlorite, about 25 wt% NaOCl with crystallised salt (S3), is a possible later case of route A; it needs a second, crystallising stage.

## 4. Design basis (proposed)

| Item | Proposal | Basis |
|---|---|---|
| Capacity | 5000 t/a chlorine absorbed, 8000 h/a: 625 kg/h Cl2, 4.81 t/h* or 38.5 kt/a* solution | ASSUMED: 5 % of `chlor-alkali-1`'s 100 kt/a. For scale, Western Europe made 288 kt/a as chlorine in 1995 (S2) |
| Functional unit | 1 kg NaOCl contained in the solution, with the solution's strength stated | Same as the open Tier-0 activity |
| Operation | Continuous | ASSUMED. S4's plant is batch; S1 and S6 describe both |
| Chlorine feed | `chlor-alkali-1` stream S42: dry gas, 400 kPa(a), 40 °C, 99.19 wt% Cl2 and 0.81 wt% O2; let down before the absorber | That folder's `process/flowsheet.yaml`. Its hydrogen, carbon dioxide and nitrogen content is not modelled: **open** |
| Caustic feed | `chlor-alkali-1`, 50 wt% NaOH, diluted on site | Its D-002. Trace nickel, copper and iron: **open** |
| Dilution water | `demineralised-water-1` | ASSUMED, to keep out metals that catalyse decomposition (S2) |
| Absorption caustic | 17.4 wt%* after dilution | Follows from the product strength. Practice: about 21 % (S2, S4), 18-22 % (S1) |
| Product strength | **13.0 wt% available chlorine = 13.65 wt%* NaOCl** | Middle of 12-14 wt% available chlorine (S2) |
| Residual alkali | 0.5 wt% NaOH | ASSUMED within 2-6 g/kg typical, 10 g/kg maximum (S2); 0.2-0.5 % commercial (S4) |
| Chlorate in fresh product | Design value **open**; typical 0.4-1.5 g/kg (S2) | Costs 0.6-2.3 %* more chlorine than R1 |
| Product temperature | 30 °C or below | ASSUMED, upper end of S3's 20-30 °C |
| Product density | About 1.2 g/ml | S11: 1.20-1.25 g/ml, and 1.21 relative for a 14 % solution; the value at 13 % is **open** |
| Geography | Generic, with European emission levels | ASSUMED |
| Product specification | Metals, bromate, chlorate and salt limits for drinking-water use | **Open**: no product standard was read |

### Proposed boundary

**Inside:** chlorine let-down, caustic dilution with its cooler, main absorber with circulation pump and cooler, tail absorber fed with fresh
dilute caustic, vent fan, product filter, product storage and loading.

**Outside:** chlorine and caustic production, chlorine liquefaction and evaporation, the emergency absorption unit (D-002), packaging,
dilution to household strength, transport, use.

**D-003 Two absorbers in series.** The product leaves the main loop with only 0.5 wt% NaOH, where absorption is weakest (S4). The tail
column therefore sees the fresh dilute caustic, which then feeds the main loop. S1 shows two-column layouts and lists a second
scrubber in series among the backup options. Packed columns are proposed for both; S1's alternative is an ejector, which uses more power and
gives one stage. Column sizes, liquid rates and pressure drops are **open**.

- **Vent.** The oxygen in the feed, 5.1 kg/h* or 3.6 Nm³/h*, is not absorbed and leaves saturated with water, with any dilution air.
  Target: 0.2-1.0 mg/m³ chlorine and chlorine dioxide together as Cl2, the BAT level for the absorption unit of a chlor-alkali
  plant (S1, BAT 8); that it applies to this unit is ASSUMED. Air flow is **open**: it depends on the hydrogen in the feed.
- **Effluent.** None from the main reaction: salt and reaction water leave in the product. Off-specification bleach, wash water
  and filter residue need a route. Options in S1 are return to the brine system, chemical reduction and catalytic decomposition to salt and oxygen.
  Amounts are **open**. Hypochlorite must be destroyed before `utility-wwtp` (judgement: it is a biocide).

## 5. Reactions and stoichiometry

| Id | Reaction | Role |
|---|---|---|
| R1 | Cl2 + 2 NaOH -> NaOCl + NaCl + H2O | Absorption |
| R2 | 3 NaOCl -> NaClO3 + 2 NaCl | Chlorate loss, through chlorite: 2 NaOCl -> NaClO2 + NaCl (slow), then NaOCl + NaClO2 -> NaClO3 + NaCl (fast) |
| R3 | 2 NaOCl -> 2 NaCl + O2 | Oxygen loss, catalysed by cobalt, nickel and copper, more weakly by iron and manganese (S2) |
| R4 | CO2 + 2 NaOH -> Na2CO3 + H2O | Alkali loss to carbon dioxide in the feed or air; carbonate can precipitate (S1) |
| R5 | NaOCl + 2 HCl -> Cl2 + NaCl + H2O | Chlorine release on contact with acid |

R1 to R4 are in S1 or S2; R5 is our sum of their steps. All are balanced in Na, Cl, O, H and C.

**Per kg NaOCl, R1 only**, with the registry's molar masses (Cl2 70.900, NaOH 39.997, NaOCl 74.439, NaCl 58.440, H2O 18.015 g/mol):

| In | kg | Out | kg |
|---|---|---|---|
| Cl2: 70.900 / 74.439 | 0.95246 | NaOCl | 1.00000 |
| NaOH: 2 x 39.997 / 74.439 | 1.07462 | NaCl: 58.440 / 74.439 | 0.78507 |
| | | H2O: 18.015 / 74.439 | 0.24201 |
| **Sum** | **2.02708** | **Sum** | **2.02708** |

These equal the amounts of the open Tier-0 activity. The residual alkali adds 0.037 kg NaOH per kg NaOCl, which that activity does not count.

**Per kg of solution** at 13.0 wt% available chlorine and 0.5 wt% NaOH, without chlorate, carbonate or losses (n = 0.130 / 70.900 = 1.8336 mol):

| In | g | Out | g |
|---|---|---|---|
| Cl2 | 130.0 | NaOCl | 136.5 |
| 50 wt% caustic: 2 x (2 n x 39.997 + 5.0) | 303.3 | NaCl | 107.2 |
| Dilution water | 566.7 | NaOH | 5.0 |
| | | H2O | 751.4 |
| **Sum** | **1000.0** | **Sum** | **1000.0** (rounded) |

- The diluted caustic is 151.7 g NaOH in 870 g, 17.4 wt%. Starting from 21 wt% instead gives about 15.3 wt% available chlorine.
- The salt, 10.7 wt%, lies in S2's 100-140 g/kg and well below S1's limit of 22 wt% for 18-22 wt% caustic, so no salt should
  crystallise. S3's column limits, 15 wt% NaOCl and 4.5 wt% NaOH, are also met by the product.
- At 625 kg/h Cl2: 630 kg/h chlorine gas, 1458 kg/h of 50 wt% caustic (729 kg/h NaOH, 5.2 % of `chlor-alkali-1`'s 14 104 kg/h) and
  2724 kg/h water.
- Chlorate: each mole takes three of chlorine. 0.4-1.5 g/kg NaClO3 therefore needs 0.6-2.3 % more chlorine for the same strength.

## 6. Heat removal

From S10, in kJ/mol at 25 °C and infinite dilution: OH⁻ -229.994, ClO⁻ -107.1, Cl⁻ -167.159, ClO3⁻ -103.97, H2O(l) -285.830, Cl2(g) 0.

| Step | Heat released | At 625 kg/h Cl2 |
|---|---|---|
| R1 | 100.1 kJ/mol Cl2 (1.41 MJ/kg) | 245 kW |
| Dilution of 50 wt% caustic to 17.4 wt% | About 20 kJ/mol NaOH: interpolated between NaOH with 2 and 2.5 H2O, and with 10 and 12 H2O (S10) | About 102 kW |
| R2 | 39.0 kJ/mol NaOCl | Only if decomposition occurs |
| R3 | 60.1 kJ/mol NaOCl | Only if decomposition occurs |

Real ionic strength, chlorine's sensible heat and evaporation into the vent are neglected.

- **Without cooling, R1 alone would heat the liquor by about 50 K** (heat capacity 3.4-3.8 kJ/(kg K), ASSUMED). From 25 °C that passes the 55 °C limit.
- **Limits.** 55 °C must never be reached in the absorber (S1) or in the product (S2, sudden decomposition). Above 35 °C decomposition is already
  very rapid (S2). The proposed 30 °C leaves a margin to both.
- **D-004 Two coolers.** The caustic is diluted and cooled before it meets chlorine, on cooling water (`utility-cooling-tower`, 25 °C
  supply, 35 °C return). The loop at 30 °C has only 5 K to that supply, so chilled water (`utility-chiller`, 6 °C supply) is proposed there. Whether
  cooling water alone can hold an acceptable loop temperature is **open**; it decides most of the electricity.
- Decomposition feeds itself: full conversion of the product by R2 would add about 20 K* more (at 3.6 kJ/(kg K)).

## 7. Control and hazards

**Over-chlorination.** Once the alkali is used up, chlorine is no longer absorbed and the pH falls. The bleach then decomposes quickly with heat, and
hypochlorous acid and chlorine are given off (S1, S4). In Glendale, Arizona, on 17 November 2003 a batch absorber was
over-chlorinated; up to 1920 lb (871 kg) of chlorine may have been released, emissions lasted about six hours, and they ended when workers added caustic (S4).
S4 blames reliance on a single procedural safeguard. It also reports that stopping the chlorine does not stop a decomposition that has begun.

Proposed safeguards, for a later hazard study to confirm:

- Caustic-to-chlorine ratio control, trimmed by redox potential and checked by laboratory titration. S4's plant had alarms at about 1.5 to 0.66 % NaOH;
  the readings drift with temperature, fouling and caustic strength, so set points are plant-specific. S6 keeps the pH at 12 or above, preferably 12.2-12.6.
- An independent high-redox trip that closes the chlorine valve automatically, and automatic or remote injection of caustic.
- The tail absorber always holding fresh caustic, on backup power, with a chlorine analyser on the vent.
- High-temperature trip on the loop, low-circulation trip, no liquid chlorine into the absorber and no backflow into the chlorine line (S1).
- Chlorine dioxide can form where alkali is locally short; S1 treats it with hydrogen peroxide.

**Acid contact.** By R5 the product can release all its available chlorine: 130 kg* per t of solution. In Atchison, Kansas, on 21 October 2016 sulfuric acid was unloaded into a
hypochlorite tank; over 140 people sought medical attention (S5). Acid and bleach therefore need separate unloading points, bunds, drains and
vents, with different connections. This matters next to a chlor-alkali plant, which handles both hydrochloric and sulfuric acid.

**Storage decomposition.** R2 and R3 continue in the tank.

- The rate doubles about every 5.5 K, and at constant temperature the reciprocal of the concentration rises linearly with time (S2).
- A solution of 150 g/l available chlorine kept dark at 15 °C loses a sixth in just under three months (S2). With the doubling rule the same loss takes
  about 26 days at 25 °C and 14 days at 30 °C* (extrapolated from one point, so an indication only).
- Handles: lower strength, cool and dark storage, short residence time, filtration, and no copper, nickel or cobalt in contact with the product.
- R3 makes oxygen, so tanks, pipes and closed valve bodies must be vented (judgement).
- Storage time and the loss to design for are **open**. The open Tier-0 activity leaves storage losses out too.

**Other.** The solution is corrosive, very toxic to aquatic life and a strong oxidant (S11). S1 only says that the materials must withstand the liquor;
S4's vessels were fibre-reinforced plastic. Material selection is **open**.

## 8. Library links, model and benchmark gaps

| Need | Library process | Status |
|---|---|---|
| Chlorine, caustic soda | `chlor-alkali-1` | Available, one allocated co-product system |
| Dilution water | `demineralised-water-1` | Available |
| Cooling water, chilled water | `utility-cooling-tower`, `utility-chiller` | Available |
| Hydrogen peroxide for chlorine dioxide or bleach destruction | `hydrogen-peroxide-1` | Available, if needed |
| Sulfite for bleach destruction | `sodium-sulfite-1` | Available, if needed |
| Wastewater after destruction | `utility-wwtp` | Available |
| Electricity for pumps, fan and chiller | Background | Consumption **unknown**: no open plant figure was found |
| Variant feeds | `hydrated-lime-1`, `lime-1`; salt | No library process for the salt was identified (#1157 is named for it) |

**Model gaps**

- Components for a later model: Cl2, O2, N2, CO2, H2, H2O, NaOH, NaOCl, NaCl, NaClO3, Na2CO3.
- No electrolyte property package: `chlor-alkali-1` states the same gap for brine and caustic (its D-006). A first balance would use
  a conversion reactor with specified heats; NRTL-type electrolyte parameters for NaOCl were not searched for.
- Absorption with fast reaction: column height needs mass-transfer data that were not collected.
- Kinetics of R2 and R3: only the doubling rule and one storage point are used. S2 gives 113.3 kJ/mol as the activation energy of R3, without a
  rate constant. The kinetics of `sodium-chlorate-1` are for pH 6.4 and do not transfer.

**Benchmark gaps.** No plant value for electricity, cooling or chlorine use per t of bleach was found in the sources read, and `benchmarks/` has no
hypochlorite entry. Usable checks are the stoichiometric floor (0.95246 kg Cl2 per kg NaOCl), S2's composition ranges, S3's example
(14.5 wt% NaOCl and 3.2 wt% NaOH leaving the column at 20-22 °C) and the BAT emission level.

## 9. Next deliverable and open decisions

**Next bounded deliverable: a BFD and a balanced PFD of route A at the section 4 basis**, with R1, a stated chlorate make, both coolers,
the tail absorber and the vent. No P&ID, layout or 3D follows automatically.

Proposed `coverage.yaml` entry, **not made here**: id `sodium-hypochlorite`, family `inorganic-chemicals`, unranked, variants
`chlorine-caustic-absorption`, `on-site-electrochlorination` and `calcium-hypochlorite`. No world volume was sourced; S2's 288 kt/a is Western
Europe in 1995 only.

Open points for the reviewer:

1. **Acceptance of this brief by a person.** It is unreviewed.
2. Capacity: 5 kt/a chlorine is an assumption, not a market size.
3. Strength: 13 wt% available chlorine, or 15 wt% from 21 wt% caustic, which decomposes faster.
4. Composition of the chlorine feed: hydrogen, carbon dioxide, nitrogen; use of liquefaction tail gas instead of product gas.
5. Trace metals in the caustic, and the grade (industrial or drinking water) with its product standard.
6. Loop temperature and chilled water or cooling water only.
7. Design chlorate make, storage time and storage loss.
8. Electricity, vent air flow, off-specification bleach and its destruction route.
9. Whether the emergency absorber's weak liquor is returned to this unit, as S1 describes.
