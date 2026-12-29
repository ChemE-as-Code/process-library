# Propionic acid by oxidation of propionaldehyde

[Issue #895](https://github.com/ChemE-as-Code/process-library/issues/895) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use propionic acid, made by liquid-phase oxidation of propionaldehyde with air, as the reference case for this class.** "Carboxylic acids" is a family, not a product. Of the acids screened below that have no library process, propionic acid has the largest reported US volume. It also has a published food grade, and a patent describes a plant that makes it.

The product has its own issue, [#1224](https://github.com/ChemE-as-Code/process-library/issues/1224). Any process should be built there, with this brief as its input, so that #895 does not create a duplicate.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne.

## Which acid

US volumes are the national bands for 2023 in EPA's Chemical Data Reporting (CDR) database (6), converted from pounds (*calculated*).

| Acid | US volume 2023, kt | Library status | Decision |
| --- | ---: | --- | --- |
| **Propionic (C3)** | 181–249 | No producer. Impurity in `acetic-acid-1` | **Selected** |
| n-Butyric, isobutyric (C4) | 45–113 each | No producer. Aldehyde feeds in `n-butyraldehyde-1` and the [butanals brief](876-butanals.md) | Later variant: same type of oxidation |
| n-Valeric (C5) | 11–18 | No producer of the acid or of n-valeraldehyde | Later variant. (2) gives plant-size data for it (Example 1, col. 10, l. 10 to col. 11, l. 30) |
| Neodecanoic (C10, mixed isomers) | 23–45 | No producer | **Not selected, remains open** (see below) |
| Neononanoic (C9, mixed isomers) | Not found under CAS 59354-78-8 | No producer | **Not selected, remains open** (see below) |
| Pivalic (C5) | 0.5–1.1 | `pivalic-acid-1` (design brief) | Covered |
| 2-Ethylhexanoic (C8) | 45–113 | `2-ethylhexanoic-acid-1` (design brief) | Covered |
| Pelargonic (C9) | 11–18 | Co-product in `azelaic-acid-1` (design brief) | Covered |
| Formic, acetic, acrylic | Not looked up | `formic-acid-1`, `acetic-acid-1`, `acetic-acid-oxidation-1`, `acrylic-acid-1` | Covered |

**Neo-acids.** The [vinyl ester brief](1539-higher-vinyl-esters.md) assigns neodecanoic and neononanoic acid to #895. This brief does not close that gap. Both are isomer mixtures made by a different chemistry (Koch carbonylation), and `pivalic-acid-1` lists what a neodecanoic case would still need: a nonene feed, its isomer distribution and properties for the C10 acid mixture. They need an issue of their own; none was opened here.

## Product and grade

Propionic acid is C3H6O2, CAS 79-09-4.

- **Reference grade: food additive E 280.** Regulation (EU) No 231/2012 asks for at least 99.5% assay, a distillation range of 138.5–142.5 °C, at most 0.1% aldehydes (as formaldehyde), at most 0.01% non-volatile residue, and limits on arsenic, lead and mercury (8). The original 2012 text was read; later amendments were not checked.
- **It is sold and used.** US reporters in (6) list it as an intermediate, a food preservative and a pH regulator. US food rules allow it as an antimicrobial and flavouring agent, and state that it is made by chemical synthesis or by bacterial fermentation (9).
- **The route can reach the assay.** Batch distillation of plant crude gave 99.8 wt% acid, and the patent reports the same acid content from the plant's own column (1, [0079]–[0080]). Aldehydes, residue and metals were not reported, so compliance with E 280 is **OPEN**.

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Propionaldehyde oxidation with air** | Plant with a capacity of about 4 t/h of propionaldehyde (1, [0077]). At full rate this is about 40 kt/a of acid over 8,000 h/a (*calculated*; hours **ASSUMED**) | Reactor train, temperature, pressure, air ratio, conversion, crude and product assay (1, [0077]–[0080]) | **Selected** |
| Same, with oxygen of over 99% | Example with 1,125 kg/h of propionaldehyde in one 940 mm reactor (2, col. 12, ll. 28–48; reactor col. 10, ll. 14–18). The patent does not call it a commercial plant | Feeds, conversion after each stage, by-product names | Variant |
| Ethylene, carbon monoxide and water over nickel carbonyl (Reppe) | Commercial. A Dow patent of 2018 names BASF as the only producer using it (3, col. 1, ll. 21–28). Plant capacity **OPEN** | 250–320 °C and 100–300 bar (3, col. 1, ll. 26–29). No open balance found | Main alternative |
| Ethylene, carbon monoxide and water over rhodium and iodide | Laboratory: stirred vessel fed with 1 mol/h of ethylene (4, col. 6, ll. 17–30) | 96% of the ethylene became propionic acid (4, col. 6, ll. 28–29) | Variant |
| Ethylene, carbon monoxide and steam over solid cobalt sulfide | Laboratory: 0.25–0.5 mL of catalyst (3, col. 6, ll. 32–36) | 15.9% conversion and 88.1% selectivity, both on carbon, at 290 °C and 50 bar gauge (3, Example 4A, Tables 1 and 2, col. 6) | Not selected |
| By-product of acetic acid | US site of INEOS Acetyls, Texas City: 123 t in 2023 and 436 t in 2020, all declared as by-product (6; *calculated* from pounds). CDR does not name the process | None for recovery | Not selected: volume is tied to acetic acid |
| By-product of naphtha oxidation to acetic acid | Named as a source of propionic acid (3, col. 1, ll. 41–46). Scale **OPEN** | None collected | Not selected |
| Sugar fermentation | Laboratory data only. No commercial plant found | 0.54 g/g of glucose at 97 g/L (7, Table 1, first row) | Not selected |

**Why oxidation rather than the Reppe route.** Oxidation is the only route found with open data from a running plant. It works at 75 °C and 2.2 MPa (1, [0077]), without nickel carbonyl, and its feed already has a [brief](835-propionaldehyde.md). Both routes need the same ethylene by stoichiometry; oxidation also needs hydrogen, to make its feed. Which route uses more ethylene in operation is **OPEN**, because no Reppe operating yield was found ([below](#ethylene-use-of-the-two-main-routes)).

**Sources disagree about which route leads.** A review of 2017 calls the Reppe process predominant and propionaldehyde oxidation less common (5, section 1). A BASF patent calls aldehyde oxidation widely used and important for C3 to C5 acids (1, [0003]), and an Eastman patent calls hydroformylation followed by air oxidation the traditional process (10, "Background of the invention"). The split of world capacity between routes is **OPEN**.

**World supply.** The same review estimates about 450 kt/a and gives four producers 90% of it: BASF 31%, Dow 25%, Eastman 20%, Perstorp 14% (5, section 1). It names no plant capacities. In (6), Union Carbide (Dow) at Texas City and BASF at Freeport report manufacture; their volumes are confidential and their routes are not reported.

**By-product recovery cannot supply this market.** `acetic-acid-1` sends 1.35 kg of heavy ends per t of acid to incineration, 33 wt% of it propionic acid (its DESIGN.md, product table, line HEAVY). That is 0.45 kg per t, or about 220 t/a at its 504 kt/a (*calculated*), well below 1% of the plant in (1). The content behind it is itself an assumption of that design.

**Fermentation** has no commercial-scale evidence here, and its yield depends on the pathway. With acetic acid as co-product, 3 C6H12O6 → 4 C3H6O2 + 2 C2H4O2 + 2 CO2 + 2 H2O gives 0.55 g/g of glucose (*calculated*). That limit holds for this stoichiometry only. The review in (5, section 2) puts the theoretical maximum higher, at 0.7 g/g (1.71 mol/mol), if another pathway, such as the pentose phosphate pathway, supplies extra reducing power. At 0.54 g/g and 97 g/L, 1 t of acid needs 1.85 t of glucose and leaves about 10 m³ of broth to separate (*calculated*, no recovery losses).

### The report linked in the issue

The [report on I.G. Farben at Leuna](https://www.fischer-tropsch.org/primary_documents/gvt_reports/MofFP/ig_farb_at_leuna/ig_carboxylic.htm) (section XXVII) describes **alkali fusion of alcohols**: alcohol vapour reacts with molten sodium hydroxide to the sodium salt and hydrogen, and the salt is then acidified. It was a production plant, running at less than half its stated capacity.

**It is not relevant to propionic acid.** It names n-butyl, isobutyl, hexyl and heptyl alcohols and mostly C8 to C12 alcohols, not propanol. The route also uses one mole of alkali and one of acidifying agent per mole of acid group, and so makes a salt by-product. `2-ethylhexanoic-acid-1` is the closer match: `coverage.yaml` already lists alkali fusion as a variant there.

## Overlap with the library

Checked against `coverage.yaml`, `processes/`, `lci/open/` and `docs/discovery/`. None has a producer of propionic acid or a dataset for it.

| Entry | Relation |
| --- | --- |
| [Propionaldehyde brief](835-propionaldehyde.md) (#835, #1222) | Upstream. Supplies the feed |
| `acetic-acid-oxidation-1` | Closest template: acetaldehyde with air, vent scrubber, distillation train. Different acid; uses a Mn/Cu catalyst |
| `acetic-acid-1` | Makes propionic acid as an impurity and burns it |
| `acrylic-acid-1` | Different acid. Its DESIGN.md names propionic acid among the by-products left out of the model |
| `formic-acid-1` | Different acid, from methanol and carbon monoxide |
| `2-ethylhexanoic-acid-1`, `pivalic-acid-1`, `azelaic-acid-1` | Different acids. The first also ends in an aldehyde oxidation |
| `asu-1` | Oxygen for the oxygen variant |
| [Chloropropionic acids brief](1667-chloropropionic-acids.md) (#1667) | **Consumer**: 683 kg per t of 2-chloropropionic acid |
| `thiamine-1` | Possible indirect **consumer**: it buys 3-pentanone, which its `lca/gaps.csv` suggests making from propionic acid. 2 C3H6O2 → C5H10O + CO2 + H2O needs at least 1.72 kg per kg (*calculated*) |
| [Vinyl ester brief](1539-higher-vinyl-esters.md) (#1539) | Possible consumer: vinyl propionate is a variant there |

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of contained propionic acid, in product at 99.8 wt% | Assay from (1, [0079]–[0080]) |
| Capacity | 40 kt/a, about the size of the plant in (1) | **ASSUMED** |
| Feed | Liquid propionaldehyde, taken as pure | **ASSUMED**. Its brief uses 99.0 wt% |
| Oxidant | Dry air, 21 mol% oxygen and 79 mol% nitrogen | **ASSUMED** composition |

**Inside:** aldehyde feed pumping, air compression, reactors with cooling circuits, gas–liquid separation, off-gas scrubbing, peroxide decomposition, distillation, product storage under nitrogen.

**Outside:** propionaldehyde production, steam and cooling-water supply, final treatment of off-gas, residues and wastewater, and conversion to salts, esters or anhydride.

```text
propionaldehyde ─►[1 Oxidation: two cooled loop     ]─ gas ─►[2 Vent condenser ]─► off-gas to
air ─────────────►[  reactors, then adiabatic tower ]        [  and scrubber   ]   treatment
                          ▲           │ crude acid               │ recovered liquid
                          │           ▼                          │
                          │   [3 Peroxide decomposition] ◄───────┘
                          │           │
                          │           ▼
                          │   [4 Light-ends column]── overhead ─┬─► purge: acetic acid, water, esters
                          │           │                         │
                          └───────────┼── aldehyde recycle ─────┘  (optional)
                                      ▼
                              [5 Product column]── overhead ─► propionic acid 99.8 wt% ─► storage
                                      │
                                      └─► heavy ends to treatment
```

This outline is our own arrangement. The step contents come from the sources below; the scrubber, the recycle and the return of the scrubber liquid are **ASSUMED**.

1. **Oxidation.** C2H5CHO + ½ O2 → C2H5COOH. In (1, [0077]) two back-mixed loop reactors and an adiabatic sieve-plate tower run in series at 75 °C and 2.2 MPa absolute. All aldehyde enters the first reactor. About 90% of the air goes to the first reactor and 10% to the second. Conversion after the tower is above 99%. The example names no catalyst.
2. **Off-gas.** Nitrogen, leftover oxygen and carbon oxides leave with organic vapour. In the oxygen-fed example the gas also holds hydrogen, ethane and propionic acid (2, col. 12, ll. 46–48). Composition and flow are **OPEN**.
3. **Peroxide decomposition.** The crude holds 650 ppm by weight of active oxygen (1, [0078]). If all of it were perpropionic acid this would be 0.37 wt% (*calculated* with the factor 5.625 in (1, [0042])). Holding plant crude at 105 °C for 6 h lowered it to 89 ppm in the laboratory (1, [0081]). For a continuous plant the patent describes a tubular reactor at 100–180 °C for 0.25–2 h (1, [0071]).
4. **Light ends.** Unconverted aldehyde, acetic acid, water, ethanol and ethyl formate go overhead. (1, [0061]) allows one column with a side draw or two columns. A recycle needs a purge, because ethyl formate boils close to propionaldehyde: 54 °C against 48 °C (13).
5. **Product column.** Acid overhead, heavies at the bottom. (1, [0065]) prefers steam of 1.6 MPa, evaporation below 180 °C and condensation above 40 °C. Reflux and stages are **OPEN**.

**Wastewater.** The main reaction makes no water. Water comes from side reactions, the scrubber and cleaning. Only the first is estimated below; the rest is **OPEN**.

## Mass balance per tonne of contained acid

### Stoichiometric minimum

Molar masses are 58.080 (propionaldehyde), 31.998 (oxygen) and 74.079 g/mol (propionic acid), from the atomic masses C 12.011, H 1.008 and O 15.999 (12). 1,000 / 74.079 = 13.499 kmol.

| Stream | Calculation | kg | C, kg | H, kg | O, kg |
| --- | --- | ---: | ---: | ---: | ---: |
| Propionaldehyde in | 13.499 × 58.080 | 784.0 | 486.4 | 81.6 | 216.0 |
| Oxygen in | 13.499 × 0.5 × 31.998 | 216.0 | 0.0 | 0.0 | 216.0 |
| Propionic acid out | 13.499 × 74.079 | 1,000.0 | 486.4 | 81.6 | 431.9 |

This is a limit, not a consumption figure. The oxygen column differs by 0.1 kg only through rounding.

### Screening case

**No open source states the yield of propionic acid.** (2) gives 98.7% selectivity for valeric acid (col. 11, ll. 19–21) but only the conversion for propionic acid, so that figure is not transferred. A Chinese patent does state a selectivity; its text has no open licence, so the number is left out. The case below instead derives a yield from the plant crude in (1).

| Input | Value | Status |
| --- | --- | --- |
| Acid in crude | 98.4 wt% | (1, [0078]) |
| Unconverted propionaldehyde | 1.0% of feed, all of it in the crude | Limit of "> 99%" conversion in (1, [0077]), used as if exact: **ASSUMED** |
| Rest of the crude | Acetic acid and water, from C3H6O + 2 O2 → C2H4O2 + CO2 + H2O | **ASSUMED** proxy. Acetic acid is the by-product (10, "Background of the invention") calls most notable. (2, col. 12, ll. 44–46) also names ethyl formate and ethanol |
| Oxygen supplied | 107.5% of the main-reaction demand | Midpoint of 105–110% in (1, [0077]): **ASSUMED** |
| Acid recovered in distillation | 99.0% | **ASSUMED** |
| Impurity in product | 0.2 wt%, all acetic acid | **ASSUMED** identity |
| Organics lost with the off-gas | None | **ASSUMED**, optimistic |

Steps, all *calculated*:

- Acid in crude: 13.499 / 0.990 = 13.635 kmol = 1,010.1 kg
- Crude: 1,010.1 / 0.984 = 1,026.5 kg, so 16.4 kg is not propionic acid
- With F kmol of feed and x kmol going to acetic acid: F = 13.635 + x + 0.01 F, and 58.080 × 0.01 F + (60.052 + 18.015) x = 16.4 kg. This gives **x = 0.107 and F = 13.881 kmol**
- Oxygen in: 1.075 × 0.5 × 13.881 = 7.461 kmol. Used: 0.5 × 13.635 + 2 × 0.107 = 7.032 kmol. Left: 0.429 kmol
- Nitrogen: 7.461 × 79 / 21 = 28.068 kmol

| Per t of contained acid | kg | C, kg | H, kg | O, kg |
| --- | ---: | ---: | ---: | ---: |
| Propionaldehyde | 806.2 | 500.2 | 84.0 | 222.1 |
| Oxygen in air | 238.7 | 0.0 | 0.0 | 238.7 |
| Nitrogen in air | 786.3 | 0.0 | 0.0 | 0.0 |
| **In** | **1,831.3** | **500.2** | **84.0** | **460.8** |
| Product: propionic acid | 1,000.0 | 486.4 | 81.6 | 431.9 |
| Product: acetic acid | 2.0 | 0.8 | 0.1 | 1.1 |
| Light and heavy ends: propionic acid | 10.1 | 4.9 | 0.8 | 4.4 |
| Light ends: acetic acid | 4.4 | 1.8 | 0.3 | 2.4 |
| Light ends: water | 1.9 | 0.0 | 0.2 | 1.7 |
| Light ends: propionaldehyde | 8.1 | 5.0 | 0.8 | 2.2 |
| Off-gas: oxygen | 13.7 | 0.0 | 0.0 | 13.7 |
| Off-gas: carbon dioxide | 4.7 | 1.3 | 0.0 | 3.4 |
| Off-gas: nitrogen | 786.3 | 0.0 | 0.0 | 0.0 |
| **Out** | **1,831.3** | **500.2** | **84.0** | **460.8** |

**Residual: 0.0 kg in total and for C, H and O** before rounding; printed rows can differ from the totals by up to 0.2 kg. The balance closes because the by-products are written as balanced reactions. It shows that the arithmetic is consistent, not that a plant performs this way.

**Result.** Yield to crude acid is 13.635 / 13.881 = 98.2 mol% of the aldehyde fed, and 97.2 mol% after distillation. The first figure is an upper estimate: acid and aldehyde carried off with the gas are not in the crude and were not reported.

**Feed use: 806 kg against a minimum of 784 kg**, or 2.8% more. No reported plant consumption was found to compare it with.

### Sensitivity

One input is changed at a time.

| Case | Propionaldehyde, kg | Oxygen, kg | Yield to crude, mol% | Oxygen in dry off-gas, mol% |
| --- | ---: | ---: | ---: | ---: |
| Base | 806.2 | 238.7 | 98.2 | 1.5 |
| No unconverted aldehyde | 804.2 | 238.1 | 98.5 | 0.7 |
| Air at 105% (1, [0077]) | 806.2 | 233.2 | 98.2 | 0.9 |
| Air at 110% (1, [0077]) | 806.2 | 244.3 | 98.2 | 2.1 |
| Distillation recovery 98% (**ASSUMED**) | 814.5 | 241.2 | 98.2 | 1.5 |

The yield to crude stays within 0.3 points in all cases. If all 16.4 kg were ethyl formate, an isomer of the acid, it would be 13.635 / (13.635 + 16.4 / 74.079) = 98.4 mol% (*calculated*). The losses in distillation and in the off-gas are the larger uncertainty, and neither is sourced.

**Independent check of the oxygen ratio.** (2, col. 12, ll. 31–33) feeds 326 kg/h of oxygen to 1,125 kg/h of aldehyde: 10.19 / 19.37 = 0.526 mol/mol, or 105% of the main-reaction demand (*calculated*). That lies within the 105–110% of the air-fed plant in (1). Its conversion of 99.8% (col. 12, ll. 43–44) belongs to that example and is not used in the base case.

### Ethylene use of the two main routes

| Per t of contained acid | Oxidation route | Reppe route |
| --- | ---: | ---: |
| Net reaction | C2H4 + CO + H2 + ½ O2 → C3H6O2 | C2H4 + CO + H2O → C3H6O2 |
| Ethylene, stoichiometric, kg | 379 | 379 |
| Ethylene, screening case, kg | 417 | **OPEN** |
| Carbon monoxide, screening case, kg | 437 | **OPEN** |
| Hydrogen, screening case, kg | 31 | None |

The oxidation column multiplies 806.2 kg by the base case of the [propionaldehyde brief](835-propionaldehyde.md) (511.5 g of ethylene, 536.2 g of carbon monoxide and 38.6 g of hydrogen per 990 g of contained aldehyde). All values are *calculated*. A comparison of the routes needs a Reppe yield, which no open source gave.

## Energy

**Reaction heat.** With liquid formation enthalpies at 298.15 K of −215.6 kJ/mol for propionaldehyde and −510.7 kJ/mol for propionic acid (CRC Handbook values in (12)), the main reaction releases 295.1 kJ/mol. That is 13.635 × 295.1 = 4.0 GJ per t of contained acid. The acetic acid side reaction adds 0.1 GJ. In total, about 5.7 MW must be removed at 4 t/h of aldehyde (*calculated*).

The reactors run at 75 °C, so this heat is of low grade. Whether it can preheat feeds or serve another plant was not studied.

Steam for the two columns, power for compressing air to 2.2 MPa, and cooling water are **OPEN**.

## Hazards to address in a design

**Not assessed.** The points below are a starting list.

- **Peroxides.** The reaction runs through a peroxy acid. Peroxides tend to explode at higher concentrations (1, [0005]), and an oxidation that breaks down at low temperature can build them up together with unreacted aldehyde and oxygen (1, [0006]). Start-up, loss of cooling and loss of temperature control need their own study.
- **Gas space.** (2, col. 7, ll. 8–18) fills the gas space with packing and chooses a reactor pressure rating that survives an ignition. The oxygen contents calculated above are averages for the whole plant. They do not show that any gas space is outside the flammable range.
- **Feed.** Propionaldehyde is highly flammable; see [its brief](835-propionaldehyde.md#hazards-to-address-in-a-design).
- **Product.** Flash point 130 °F (about 54 °C) and flammable range 2.9–14.8 vol%, both credited to the US National Toxicology Program, 1992 (11). At 90% acid or more it ships as UN 3463, class 8 with subsidiary hazard class 3 (14).
- **Corrosion.** Wet acid is much more corrosive than dry acid (1, [0008]). Materials are **OPEN**.

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. Confirmation by the owner of #1224 of the acid, the route and the capacity.
2. A sourced yield, or by-product amounts, for propionaldehyde oxidation. Today the yield rests on one crude assay and an assumed by-product.
3. Off-gas composition and flow, including propionic acid and aldehyde lost with it.
4. Steam, power and cooling demand.
5. A plant benchmark for feed or energy use.

**For Tier 2** (flowsheet and simulation):

1. Kinetics and oxygen transfer, or a fixed conversion for each reactor at the air-fed conditions.
2. Vapour–liquid equilibrium for propionic acid with water, acetic acid, ethyl formate and propionaldehyde, using a model with acid association in the vapour. Azeotropes with water must be checked before the light-ends column is drawn.
3. Column stages, reflux and pressures, and the split of light ends between recycle and purge.
4. Residence time and by-products of the peroxide decomposition step.
5. Scrubber duty and liquid, wastewater flow and treatment, materials and a hazard study.
6. Capacity and yield of the Reppe route, for a fair comparison.
7. Patent status, which was not analysed. (1), (2) and (10) are recent enough to need a check.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Paragraph numbers of (1) were read from the page images. Columns and lines of (2) to (4) were read from the scans and can be off by a line or two.

**Reuse of US patents.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that the text and drawings of a patent are typically not subject to copyright restrictions, apart from material under a copyright notice as allowed by 37 CFR 1.71(d)–(e) and 1.84(s). No such notice was found in the patents listed here. This concerns reuse of the text, not the right to practise the invention.

### Sources of numbers

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | BASF, [US 2023/0047974 A1, Process for the preparation of C3-5 saturated aliphatic carboxylic acids](https://patents.google.com/patent/US20230047974A1/en), 16 February 2023 | Paragraphs [0001]–[0008], [0042]–[0084] | US patent publication, see above |
| 2 | BASF, [US 8,575,379 B2, Process and device for the oxidation of organic compounds](https://patents.google.com/patent/US8575379B2/en), 5 November 2013 | Gas space, col. 7; Examples 1–5, cols. 10–12 | US patent, see above |
| 3 | Dow Global Technologies, [US 10,144,693 B2, Catalyst for the gas phase production of carboxylic acids](https://patents.google.com/patent/US10144693B2/en), 4 December 2018 | Background, col. 1; Tables 1 and 2, cols. 6–7 | US patent, see above |
| 4 | Monsanto, [US 4,111,982 A, Coproduction of acetic and propionic acids](https://patents.google.com/patent/US4111982A/en), 5 September 1978 | Examples 1–4 | US patent, see above |
| 5 | Gonzalez-Garcia and others, [Microbial Propionic Acid Production](https://doi.org/10.3390/fermentation3020021), Fermentation 3 (2017) 21 | Section 1; theoretical fermentation yield in section 2. One author worked for a Dow company | CC BY 4.0 |
| 6 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data) | National volumes, manufacture and import, and industrial use files, by CAS number | US government data |
| 7 | Ranaei and others, [Propionic Acid: Method of Production, Current State and Perspectives](https://doi.org/10.17113/ftb.58.02.20.6356), Food Technology and Biotechnology 58 (2020) | Table 1, first row | CC BY 4.0 |
| 8 | [Commission Regulation (EU) No 231/2012](https://eur-lex.europa.eu/eli/reg/2012/231/oj/eng), 9 March 2012 | Annex, entry E 280 | EU law, reusable with acknowledgement (Decision 2011/833/EU) |
| 11 | NOAA, [CAMEO Chemicals, Propionic acid](https://cameochemicals.noaa.gov/chemical/7573) | Only values credited there to NTP, 1992 | US government data. Its [terms](https://cameochemicals.noaa.gov/help/reference/terms_and_conditions.htm) reserve data of named third parties, none of which is used |
| 12 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Atomic masses; `Hfl` with method `CRC`: −215.6 (propionaldehyde), −510.7 (propionic acid), −484.3 (acetic acid), −285.8 kJ/mol (water); `Hfg` with method `CRC`: −393.5 kJ/mol (carbon dioxide) | MIT licence |
| 13 | Same package, function `Tb` | 321.15 K (propionaldehyde) and 327.24 K (ethyl formate) | MIT licence |
| 14 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), hazardous materials table | Entry for propionic acid with not less than 90% acid | US federal regulation |
| 15 | This library: `coverage.yaml`, `chemicals.yaml`, the process folders and briefs named above | December 2026 | CC BY 4.0 |

### Sources of qualitative statements only

| No. | Source | Used for |
| --- | --- | --- |
| 9 | [21 CFR 184.1081, Propionic acid](https://www.ecfr.gov/current/title-21/section-184.1081) | Permitted food use and the two ways of making it |
| 10 | Eastman, [US 12,595,223 B2, Propionic acid process](https://patents.google.com/patent/US12595223B2/en), 7 April 2026 | Background: traditional route and main by-product |
| 16 | UK Ministry of Fuel and Power, Report on Investigations by Fuels and Lubricants Teams at the I. G. Farbenindustrie A. G. Works at Leuna, [section XXVII](https://www.fischer-tropsch.org/primary_documents/gvt_reports/MofFP/ig_farb_at_leuna/ig_carboxylic.htm) | Relevance check. The site states no reuse terms, so its figures are not repeated |
| 17 | Ullmann's Encyclopedia, [Carboxylic Acids, Aliphatic](https://doi.org/10.1002/14356007.a05_235.pub2), and Kirk-Othmer, Carboxylic Acids | Leads only: scope notes in #895. Not accessed |
