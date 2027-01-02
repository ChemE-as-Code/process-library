---
stage: design-brief/v1
issue: 1057
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1057-isoprene.md
    issue: 1057
    author: claude
  sha256: bca6d3bb7180b73139af9436454f8db4c20f727c11b3f520943c648e9721b6e2
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Boundary table gives an ASSUMED 30 kt/a over 8,000 h/a, 3.75 t/h, at the size of Kuraray's
          first Kashima polyisoprene line; the balance is drawn per tonne of isoprene in the reactor vapour.
      feeds:
        state: present
        evidence: 'Mass balance per tonne: 1,107.6 kg of isobutene consumed and 627.6 kg of formaldehyde
          fed (as 100%), entering as 50% formalin and with 3% phosphoric acid, inhibitor, steam and nitrogen
          named at the fence.'
      product_grade_state:
        state: present
        evidence: 'Product table: 1 t of inhibited liquid polymer-grade isoprene at the gate, at least
          99.5 wt%, carbonyls at most 10 ppm, acetylenes 25 ppm, cyclopentadiene 1 ppm, water 200 ppm,
          with 30-200 ppm tert-butylcatechol; the brief notes the specification comes from the C5 route.'
      route:
        state: present
        evidence: Routes table selects one-stage reaction of isobutene with formaldehyde in hot dilute
          phosphoric acid (Kuraray Kashima from 1987, Nizhnekamsk from 2006) over the two-stage dioxane
          route, C5 extraction and isopentane dehydrogenation.
      boundary:
        state: present
        evidence: Inside runs from formalin and isobutene feed through the acid reactor, stepwise condensation
          with steam raising, isobutene column, purification, recovery of tert-butanol and formaldehyde,
          tar removal and storage; feed manufacture, water treatment, the boiler and polymerisation are
          outside.
      assumptions:
        state: present
        evidence: 'Stated assumptions: isobutene and tert-butanol returned completely, unreacted formaldehyde
          counted as lost, by-products burned without a credit, and the 30 kt/a capacity and north-west
          European site both ASSUMED.'
      comparison:
        state: present
        evidence: '''Yield at larger scale'' sets the reference 70.2% on formaldehyde fed against 67.5,
          70.3 and 69.1% in 120 L and 400 L runs and 71.0-71.9% in a later patent, and the library''s
          screening entry''s assumed 80% against the 66-72% actually reached.'
      target:
        state: present
        evidence: '''Next deliverable'': a block flow diagram with a stream table for 3.75 t/h, using
          Example 1 for the reactor and Example 53 for heat recovery, with 67.5-71.9% formaldehyde yield
          as the sensitivity.'
    consistency:
      confirmed: true
      evidence: 'Ran the brief''s own arithmetic independently: k = 0.038633, 511 mmol of isobutene consumed
        giving 1,107.6 kg/t, 627.6 kg of formaldehyde, 439 mmol of water as 305.5 kg, 11.3 kg of formaldehyde
        left, the five named by-products (70.5, 37.1, 20.4, 17.7, 8.8) from the printed selectivities,
        263.8 kg by difference and both columns at 1,735.2 kg/t; stoichiometric minima 823.7/440.8/264.5;
        recycles 7.4, 1.1 and 4.1 t/t; wastewater 0.93 t; the tert-butanol shortcut 1,463 kg with 356
        kg more water; yields 70.2/67.5/70.3/69.1/65.9% and their kg/t; Example 51''s 331 kg of isoprene
        giving 317 and 25 kg/t with 161 kg/t unnamed against 264 by difference; the heat rows 15.0, 9.4
        and 5.6 GJ/t and 7.6 against 4.3 t of steam; feed draws of 33.2 and 37.7 kt/a, 12.6 kt/a of fuel;
        and the C5 lump of 120 kt/a at 25.5 wt% giving 12-18 kt/a. Everything reproduces; the 78 kg/t
        unexplained organics are named as OPEN by the brief itself.'
    sources:
      confirmed: false
      evidence: 'Confirmed: the producer''s 2006 patent supports the by-product organic layer going to
        fuel and the 71.0-71.9% yields of its table; the company pages support isoprene from isobutene
        since 1972 and the one-stage plant starting early in 1987; the Japanese company history supports
        the 30 kt/a rubber line of December 1972; the Russian sources support one-stage synthesis fully
        adopted in 2006, the 120 kt/a design and the titanium column, and 333 kt/a in 2018; the buyer''s
        page supports the specification (99.5 wt% minimum, 10 ppm carbonyls, 25 ppm acetylenes, 1 ppm
        cyclopentadiene). Unchecked: the main patent and the reported tonnage, neither reachable.'
    open:
    - 'The patent that the brief says carries the mass and heat balances on its own could not be retrieved
      (the host returned a rate-limit response), so Example 1''s molar data, the Examples 49 to 53 yields,
      the steam figures and the corrosion rates are unchecked; the C5 composition patent behind the 12.0%
      isoprene failed the same way. The reporting database (8) was reached only as its download page,
      so the one public tonnage for the extraction route is unchecked, and the hazard classification (16)
      returned no text. Needed: the main patent first, then the tonnage record.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Purification losses, the carbonyl limit this route must meet and whether distillation alone reaches
      it, which the brief puts before a simulation rather than before the diagram.
    - The composition of the 264 kg/t of other organics and how much reaches the wastewater, together
      with acid losses in the tar.
    - Kinetics, phase-equilibrium data for the aqueous formaldehyde system, and whole-plant steam, power
      and cooling with heat integration (later phases).
---
# Isoprene from isobutene and formaldehyde

[Issue #1057](https://github.com/ChemE-as-Code/process-library/issues/1057) · P2 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: model polymer-grade isoprene made in one stage from isobutene and formaldehyde, in
hot dilute phosphoric acid.** Kuraray has made isoprene from isobutene since 1972 (3) and started a
one-stage plant in 1987 (4). Its patent gives measured feeds and outlets for the reactor, plus a
400-litre run that includes purification and steam use (1).

One tonne of isoprene takes about 1,110 kg of isobutene and 628 kg of formaldehyde. It leaves about
420 kg of organic by-products. The largest gaps are the present plant's capacity, the energy for
purification, and proof that the product meets the carbonyl limit.

Recovery of isoprene from a cracker's C5 cut is a different process and should get **its own issue**.

This is a proposed, unreviewed discovery brief, not a design. Maturity is **not assessed** and no
process ID is reserved.

Numbers in parentheses point to the [sources](#sources); "14:13" means column 14, line 13 of a patent.
**ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* a value from the
[script](#calculation). t is a metric tonne.

## Product

| Item | Proposal | Status |
| --- | --- | --- |
| Functional unit | 1 t of liquid isoprene (C5H8, CAS 78-79-5), polymer grade, inhibited, in a tank at the plant gate | Proposed |
| Purity | At least 99.5 wt% | Yeochun NCC's sales specification (5) |
| Carbonyls | At most 10 ppm by weight | (5) |
| Total acetylenes; cyclopentadiene | At most 25 ppm; at most 1 ppm | (5) |
| Water; peroxides | At most 200 ppm; at most 5 ppm | (5) |
| Inhibitor, tert-butylcatechol | 30 to 200 ppm | (5) |
| Specification of a producer using isobutene | Not found | **OPEN** |

**The specification comes from the other route.** Yeochun NCC extracts its isoprene from a C5 cut with
acetonitrile (5). It is used here as the target because a polymer producer sees the same monomer.
The critical impurity changes, though. Cyclopentadiene and acetylenes come with a C5 cut. This route
instead makes ketones and aldehydes (1, 14:34–39), so the **carbonyl limit** is the one to prove.

## Routes and demonstrated scale

| Route | Named plant and scale | Use here |
| --- | --- | --- |
| **A. Isobutene + formaldehyde, one stage** | Kuraray, Kashima: started early 1987 (4), capacity **OPEN**. Nizhnekamskneftekhim: one-stage synthesis fully adopted in 2006 (6), capacity of that unit **OPEN** | **Selected** |
| **B. Isobutene + formaldehyde, two stages** through 4,4-dimethyl-1,3-dioxane | Kuraray, Kashima, from 1972 (3, 4); capacity **OPEN**. Nizhnekamsk: designed for 120 kt/a (7, p. 7), in use from 1981 (6); that it was two-stage is our inference | Not selected |
| **C. Extraction from a steam-cracker C5 cut** | Goodyear, Beaumont: **60.8 kt in 2023**, 47.5 to 72.0 kt/a in 2020–2022 (8). Yeochun NCC, Yeosu (5) and Zeon, Mizushima (9): capacity **OPEN** | Separate issue |
| **D. Dehydrogenation of isopentane** | Nizhnekamsk, from 1970 (7, p. 6); isoprene capacity **OPEN** | Not selected |

Four cautions:

- **"One stage" has two meanings.** Kuraray's patents use one acid reactor and boil the product out of
  it (1, 2). A Russian patent describes a "one-stage" process with two reactors in series and no
  isolation of the intermediates (10, background section). Which of these Nizhnekamsk runs is **OPEN**.
- **The Nizhnekamsk site figure is not a route figure.** The site raised its isoprene capacity to 333 kt/a in 2018 (11),
  but the source does not divide it between routes A, B and D.
- **The 120 kt/a figure** comes from a memoir by the project's chief engineer (7), not from a plant record.
- **Goodyear's route is taken from a second source.** The EPA record gives the tonnage and a
  concentration of at least 90%, but no route (8). A trade article says the site has refined crude C5 into
  high-purity isoprene since the 1970s (12).

## Why isobutene and formaldehyde first?

| | A. One stage from isobutene | C. C5 extraction |
| --- | --- | --- |
| Industrial proof | Two named producers (4, 6) | At least three (5, 8, 9) |
| Public tonnage | None for the one-stage plants | One plant (8) |
| Public balance | Yes, reactor feeds and outlets (1) | Not looked for in this brief |
| Library feeds | All exist | No stream with real C5 components |
| Co-products | Mixed oxygenates and dienes, burned as fuel (2, [0085]) | Piperylene, dicyclopentadiene |

Route A follows the issue text and agrees with the [hydrocarbon resin brief, #1523](1523-hydrocarbon-resins.md),
which expects this choice. **This is not a claim that it is cheaper.** Kuraray itself says that extraction
needs less investment but is limited by the amount of C5 available (4).

## Boundary

- **Inside:** formalin and isobutene feed, acid reactor with its heater, stepwise condensation with steam
  raising, isobutene column, isoprene purification, recovery of tert-butanol and formaldehyde from the
  water, removal of tar from the acid, inhibitor dosing, vent treatment and product storage.
- **Entering:** isobutene, formalin, phosphoric acid make-up, inhibitor, steam, power, cooling water,
  nitrogen. Consumption of the last six is **OPEN**, except for reactor steam (see [Heat](#heat)).
- **Leaving:** isoprene; light organic by-products and tar, to fuel (2, [0085]) without a credit
  (**ASSUMED**); wastewater with formaldehyde and dissolved organics; treated vent gas.
- **Outside:** making isobutene and formalin, biological water treatment, boiler, polymerisation.

| Basis | Value | Status |
| --- | --- | --- |
| Capacity | 30 kt/a over 8,000 h/a, 3.75 t/h | **ASSUMED**; the size of Kuraray's first polyisoprene line at Kashima (13) |
| Location | North-west Europe, next to isobutene and formaldehyde units | **ASSUMED** |

## Do the library processes fit?

| Process | What it delivers | Fit |
| --- | --- | --- |
| [`isobutene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/isobutene-1/DESIGN.md) | 50 kt/a at 99.97 wt%, with 176 ppm MTBE, 58 ppm dimethyl ether and 26 ppm methanol | Purity fits. We need 33.2 kt/a, or 66% of it. MTBE can react to isobutene (1, 6:9–12); where dimethyl ether and methanol go is **OPEN** |
| [`isobutene-tba-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/isobutene-tba-1/DESIGN.md) | 100 kt/a at 99.997 wt% | Fits, 33% of it. But see the shortcut below |
| [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/formaldehyde-1/DESIGN.md) | 160 kt/a of formalin with 50 wt% formaldehyde and 0.28 wt% methanol | Fits. We need 37.7 kt/a, or 24%. The patents ran at 46% (2, [0088]) and 48% (1, 30:4–5) and prefer 25–60% (2, [0027]) |
| [`ethylene-naphtha-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethylene-naphtha-1/DESIGN.md) | Raw pyrolysis gasoline with 25.5 wt% "isoprene" | **Not an isoprene source.** Isoprene stands for all C5 non-aromatics (D-005) |

**A shortcut worth testing.** The reactor also accepts tert-butanol: a laboratory run on tert-butanol alone, with
sulfuric acid, gave a similar isoprene selectivity (1, Table 4, Example 25, column 15). `tert-butanol-1`
could then feed the plant directly and skip `isobutene-tba-1`. That needs 1,463 kg of tert-butanol per tonne
and brings 356 kg more water (*calculated*, same selectivity **ASSUMED**).

**How much isoprene could the library's cracker give?** Its C5 lump is 120 kt/a. Published C5 cuts hold 12.0%
isoprene (14, Table 1) and about 10% or 15% (9, two figures on one page). That would be roughly 12 to 18 kt/a
(*calculated*), before losses. A C5 process therefore needs a resolved C5 stream first.

**Other library entries.** `lci/open/chemicals-organics-b3.yaml` holds a screening entry,
`isoprene-prins-isobutene-formaldehyde`, with an ASSUMED yield of 80%. The patent runs below reach 66 to 72%
on formaldehyde. The entry is not evidence here, and a later process should replace it. There is no isoprene
entry in `coverage.yaml`.

### Who owns what

| Step | Owner |
| --- | --- |
| Isoprene from isobutene and formaldehyde | **#1057, this brief** |
| C5 cut to dicyclopentadiene grades and C5 raffinate | [#1321](https://github.com/ChemE-as-Code/process-library/issues/1321) |
| Dicyclopentadiene to cyclopentene | [#942](942-cyclopentadiene-cyclopentene.md) |
| Isoprene and piperylene from the C5 raffinate | **New issue proposed** |

This agrees with brief #942, which leaves the last step to "#1057 or a new issue". It would also give piperylene the
owner that brief #1523 is missing. A maintainer has to confirm it.

## How the process works

1. **React.** Feed isobutene vapour, formalin and water into 3% phosphoric acid at about 178 °C and 1.6 MPa
   (1, 27:51–28:5). About 8 mol of isobutene per mol of formaldehyde keeps side reactions down.
2. **Boil the product out.** Isoprene leaves at once with water and unreacted feed. Pressure sets how much water
   goes with it.
3. **Condense in steps.** Water condenses first and raises steam; most of it returns to the reactor.
4. **Recycle.** A column returns isobutene. tert-Butanol, formed from isobutene and water, also goes back.
5. **Purify.** Distil isoprene from tert-butanol and the heavier by-products.
6. **Remove tar.** Tar collects in the acid and solidifies when cooled (1, 29:25–29). The light by-products dissolve
   it, so it can be drawn off as a liquid. Tar should stay between 0.5 and 40 wt% of the reactor contents (2, [0019]–[0022]).

```text
C4H8 + CH2O → C5H8 + H2O             wanted
C4H8 + 2 CH2O → C6H10O + H2O         4-methyl-5,6-dihydro-2H-pyran
C4H8 + CH2O → C5H10O                 methyl isopropyl ketone, 2-methylbutanal, butenols
2 C4H8 + CH2O → C9H16 + H2O          2,6-dimethyl-2,5-heptadiene
C4H8 + H2O ⇌ C4H10O                  tert-butanol, recycled
```

## Mass balance per tonne

**Basis:** 1 t of isoprene in the reactor vapour, **before purification losses**, which are **OPEN**. Data: Example 1,
a 750 mL reactor at 178 °C (1, 13:19–35 and 14:13–39). Unreacted isobutene and tert-butanol are returned completely
(**ASSUMED**). Formaldehyde that does not react is counted as lost.

| Stream, kg/t | Stoichiometric minimum | Patent run | Origin of the patent-run value |
| --- | ---: | ---: | --- |
| Isobutene | 823.7 | 1,107.6 | 4,312 − 3,423 − 378 = 511 mmol consumed |
| Formaldehyde, as 100% | 440.8 | 627.6 | 541 mmol fed |
| **Total in** | **1,264.5** | **1,735.2** | |
| Isoprene | 1,000.0 | 1,000.0 | 380 mmol |
| Water formed | 264.5 | 305.5 | 5,950 − 5,889 + 378 = 439 mmol |
| Formaldehyde left | 0 | 11.3 | 9.7 mmol |
| By-products named in the patent | 0 | 154.6 | From selectivities, next table |
| Other organics | 0 | 263.8 | **By difference** |
| **Total out** | **1,264.5** | **1,735.2** | |
| **Residual** | **0.0** | **0 by construction** | |

To get kg/t, multiply mmol by the molar mass in g/mol and by 0.038634, which is 1,000 / (380 × 68.117). The 378 mmol of
tert-butanol is added to the water because it splits back into isobutene and water in the reactor.

**The zero residual proves nothing.** All unmeasured material sits in "other organics": 264 kg, or 15% of the input. The water figure
is also a small difference between large flows. An error of 1% in the outlet water would move 41 kg/t.

| Named by-product | Formaldehyde selectivity (1, 14:33–39) | kg/t, Example 1 | kg/t, Example 51 |
| --- | ---: | ---: | ---: |
| 4-Methyl-5,6-dihydro-2H-pyran | 7.0% | 70.5 | 76.1 |
| Methyl isopropyl ketone | 2.1% | 37.1 | 36.2 |
| 2,6-Dimethyl-2,5-heptadiene | 0.8% | 20.4 | 18.1 |
| 2-Methyl-3-buten-2-ol and 3-methyl-3-buten-1-ol | 0.5% each | 17.7 | 16.2 |
| 2-Methylbutanal | 0.5% | 8.8 | not listed |

### Does an independent run agree?

**Yes for the named by-products, only partly for the rest.** Example 51 ran for 100 h in a 120 L reactor and weighed what was left after
distilling off isobutene, isoprene and tert-butanol: 105 kg of light organics, plus 8.3 kg of tar in the acid
(1, 28:39–29:29). It does not state the isoprene made. With the yield of Example 50 (**ASSUMED**, same equipment type and
conditions) that is 331 kg, so 317 kg/t of light organics and 25 kg/t of tar.

- The named compounds agree within 11% (table above).
- The rest does not. Example 51 has 161 kg/t of unnamed light organics and 25 kg/t of tar, together 186 kg/t against 264 kg/t by
  difference. The missing 78 kg/t may be in the water, the vent or the acid, or may be measurement error. **OPEN.**

### Yield at larger scale

| Run | Reactor | Isoprene per formaldehyde fed | Formaldehyde, kg/t |
| --- | --- | ---: | ---: |
| **Example 1 (1, 14:13–22), reference** | 750 mL | 70.2% | 628 |
| Example 49 (1, 27:31–36) | 120 L | 67.5% | 653 |
| Example 50 (1, 28:25–30) | 120 L | 70.3% | 627 |
| Example 53 (1, 29:59–30:55), after purification | 400 L | 69.1% | 638 |
| Kuraray 2004, Examples 1–8 (2, Table 1, p. 11) | 120 L | 71.0–71.9% | 613–621 |

All values are *calculated* on formaldehyde **fed**, except the last row, which gives the yields printed in the table. Patent 1 prints 71.7%
for Example 50 because it counts only consumed formaldehyde. The yield barely changes from 0.75 to 400 L. These are still
pilot runs, not plant data. Example 48 used boric acid instead and reached 65.9%.

### Recycles and wastewater

| Flow | t/t isoprene | Basis |
| --- | ---: | --- |
| Isobutene recycled | 7.4 | 3,423 mmol |
| tert-Butanol recycled | 1.1 | 378 mmol |
| Water fed to the reactor, including formalin water | 4.1 | 5,889 mmol |
| **Wastewater with 50% formalin** | **0.93** | 0.628 in the formalin + 0.306 formed |

The isobutene loop is over seven times the product, so it sets the size of the reactor, condensers and columns. The wastewater
figure is water only. It assumes no fresh process water; dissolved organics and acid losses are **OPEN**.

## Heat

Example 53 is the only energy evidence found (1, 30:10–55). It made 6.7 kg/h of pure isoprene.

| At the reactor, per tonne of isoprene | GJ/t | Steam, t/t |
| --- | ---: | --- |
| Heat put in by steam at 15 kg/cm² | 15.0 | 7.6 used |
| Recovered as steam at 4 and 2.5 kg/cm² | 9.4 | 4.3 raised |
| Recovered inside, to vaporise isobutene and preheat the column feed | 5.6 | none |

*Calculated* from 24,000, 15,000 and 9,000 kcal/h, with 1 kcal = 4.184 kJ. The patent concludes that almost all reactor heat can be
recovered (1, 30:49–52). **This is not the plant's steam demand:**

- The recovered steam is at a lower pressure and only counts if the columns can use it.
- The duties of the isobutene, isoprene and tert-butanol columns and the wastewater stripper are not given. They are **OPEN**.
- Electricity and cooling water are **OPEN**.

## Corrosion

Hot dilute acid with formaldehyde limits the materials. In a 24 h test at 178 °C, SUS316 stainless steel lost 0.24 mm per
year in 1% phosphoric acid and 0.42 in 4% (1, Table 1, column 8). Adding 20–25% boric acid cut this to 0.07–0.11, but the boric-acid runs
need a separate look at yield. The 120 L reactors were made of Hastelloy G-3 (1, 27:46–47). An earlier plant at Togliatti suffered severe
corrosion with formaldehyde and oxalic acid, and Nizhnekamsk chose a titanium column in response (7, p. 7).
The material for a plant is **OPEN**.

## Hazards

**Not assessed.** These are the points a hazard study must take up.

| Hazard | What the sources say | OPEN |
| --- | --- | --- |
| Fire | Flash point −54 °C, boiling point 34 °C, flammable from 2 to 8.9% in air (15, converted from °F) | Area classification, vent treatment |
| Polymerisation | Exothermic with acids or initiators; a container may explode in a fire (15) | Acid carry-over into the columns; relief sizing |
| Peroxides | Forms explosive peroxides in air (15) | Inhibitor dose, oxygen limit, storage time |
| Health | EU classification: may cause cancer, suspected of causing genetic defects (16) | Exposure controls; formaldehyde and isoprene together |
| Inventory | The recycle holds a large mass of isobutene at 1.6 MPa | Hold-up and isolation |

## Open questions

**Tier 1, before a block flow diagram**

1. Does a maintainer accept a new issue for isoprene and piperylene from C5?
2. What are the capacity and process of Kuraray's present monomer plant? Does it still match patents from 1983 and 2004?
3. Which carbonyl limit does isoprene from isobutene have to meet, and does distillation alone reach it?
4. What are the other 264 kg/t of organics, and how much of them enters the wastewater?
5. Isobutene or tert-butanol as the purchased feed?

**Tier 2, before a simulation**

1. Steam, power and cooling water for the whole plant, with heat integration.
2. Vapour–liquid and liquid–liquid data for isobutene, isoprene, tert-butanol, water, formaldehyde and the ketone. Aqueous formaldehyde
   needs a chemical model; `formaldehyde-1` notes that core has none.
3. Kinetics. The patents give selectivities at fixed conditions, not rate laws.
4. Acid losses with the tar, and the make-up they cause.
5. Heating value and composition of the by-product fuel, about 12.6 kt/a at 30 kt/a of isoprene.
6. Fate of methanol and dimethyl ether from the feeds.

**Priority: keep P2.** The route is industrial, all feeds exist in the library, and the reactor balance is good enough for a concept model.
Polyisoprene (#1381) and butyl rubber (#1110) could use the product.

**Next deliverable:** a block flow diagram with a stream table for 3.75 t/h, using Example 1 for the reactor and
Example 53 for heat recovery, with a formaldehyde yield of 67.5 to 71.9% as the sensitivity.

## Calculation

```python
# python3 isoprene.py; no packages needed
C, H, O = 12.0107, 1.00794, 15.9994                    # chemicals 1.5.2
def M(c, h, o=0): return c*C + h*H + o*O
IB, FA, IP, W, TBA = M(4, 8), M(1, 2, 1), M(5, 8), M(0, 2, 1), M(4, 10, 1)

# Example 1, mmol (1, 14:13-22)
ib_in, fa_in, w_in = 4312, 541, 5889
ib_out, tba_out, fa_out, ip, w_out = 3423, 378, 9.7, 380, 5950
k = 1000/(ip*IP)                                       # kg/t isoprene per mmol
ib, fa = ib_in - ib_out - tba_out, fa_in - fa_out      # consumed, C4 loop closed
w = w_out - w_in + tba_out                             # t-butanol gives its water back
print("selectivity C4 %", 100*ip/ib, "HCHO %", 100*ip/fa, "yield on HCHO fed %", 100*ip/fa_in)
print("stoichiometric: C4H8", 1000*IB/IP, "HCHO", 1000*FA/IP, "water", 1000*W/IP)
print("in: C4H8", k*ib*IB, "HCHO fed", k*fa_in*FA, "total", k*(ib*IB + fa_in*FA))
print("out: water", k*w*W, "HCHO left", k*fa_out*FA)
# identified by-products: HCHO selectivity, HCHO per molecule, C, H, O (1, 14:34-39)
by = {"dihydropyran": (.070, 2, 6, 10, 1), "ketone": (.021, 1, 5, 10, 1),
      "methylbutanal": (.005, 1, 5, 10, 1), "heptadiene": (.008, 1, 9, 16, 0),
      "butenols": (.010, 1, 5, 10, 1)}
known, atoms = 0, [4*ib + fa - 5*ip, 8*ib + 2*fa - 8*ip - 2*w, fa - w]
for name, (s, n, c, h, o) in by.items():
    mol = s*fa/n; m = k*mol*M(c, h, o); known += m
    atoms = [a - mol*b for a, b in zip(atoms, (c, h, o))]
    print("  ", name, m)
rest = k*(ib*IB + fa*FA - w*W) - 1000 - known
print("identified", known, "rest", rest, "organics", known + rest)
print("rest, mol C H O", atoms, "check", k*(atoms[0]*C + atoms[1]*H + atoms[2]*O),
      "share of C fed %", 100*atoms[0]/(4*ib + fa))
print("1 % of outlet water", .01*w_out*W*k)
print("recycle: C4H8", k*ib_out*IB/1000, "t-butanol", k*tba_out*TBA/1000, "water to reactor", k*w_in*W/1000)
for x in (.50, .46): print("formalin", x, k*fa_in*FA/x, "its water", k*fa_in*FA*(1/x - 1),
                           "water out", k*fa_in*FA*(1/x - 1) + k*w*W)
print("t-butanol instead", k*ib*TBA, "extra water", k*ib*W)

# Other runs: yield on HCHO fed and HCHO per tonne
for name, y in (("Ex 48", 140.1/212.6), ("Ex 49", 153.8/228.0), ("Ex 50", 140.9/200.4),
                ("Ex 53", 6.7/IP/(8.9*.48/FA)), ("EP low", .710), ("EP high", .719)):
    print(name, "yield %", 100*y, "HCHO kg/t", 1000*FA/IP/y)
# Example 51: 100 h; isoprene ASSUMED at the Example 50 yield
ip51 = 7.5*.2767*100/FA*140.9/200.4*IP
print("Ex 51 isoprene kg", ip51, "residue kg/t", 105e3/ip51, "tar kg/t", 8.3e3/ip51)
for n, x in (("dihydropyran", .24), ("ketone", .114), ("2,5-heptadiene", .057)): print("  ", n, 105e3/ip51*x)
print("  not named", 105e3/ip51*(1 - .24 - .114 - .057 - .031 - .030 - .021))
# Example 53: energy at the reactor, 1 kcal = 4.184 kJ
g = 4.184/1000/6.7*1000/1000
print("Ex 53 C4/HCHO", (22.0/TBA + 46.6/IB)/(8.9*.48/FA), "feed", 8.9 + 22 + 22.7 + 46.6)
print("heat GJ/t: in", 24e3*g, "to steam", 15e3*g, "used inside", 9e3*g, "net", 9e3*g)
print("steam t/t: used", 51/6.7, "raised", 13/6.7, 16/6.7, 29/6.7)
# Capacity and library links
cap = 30
print("kt/a: isobutene", cap*k*ib*IB/1000, "formalin", cap*k*fa_in*FA/.5/1000, "organics", cap*(known+rest)/1000)
m = {"C5H8": (.304518, IP), "C6H6": (.384161, M(6, 6)), "C7H8": (.138565, M(7, 8)),
     "C8H10": (.109443, M(8, 10)), "MCH": (.0633127, M(7, 14))}
x = .304518*IP/sum(a*b for a, b in m.values()); c5 = 58.8746*x*8
print("C5 lump wt%", 100*x, "kt/a", c5, "isoprene at 10, 12, 15 %", c5*.10, c5*.12, c5*.15)
for lb in (134075767, 154244611, 158783537, 104677246, 250e6, 400e6): print(lb, "lb =", lb*.45359237e-6, "kt")
```

## Sources

Accessed 2026-12-29. Facts are restated in our own words; no text, table or figure is copied. **The mass and heat balances use
only source 1.** For the sources marked †, no open licence was confirmed, so only single facts are cited. The Ullmann chapter
named in the issue was not opened, and nothing here comes from it. Atomic masses are from the Python package `chemicals` 1.5.2 (MIT licence).

1. [US 4,511,751](https://patents.google.com/patent/US4511751A/en) (Kuraray, 1985), process for producing isoprene. **Main source.** Read on
   the page scan; US patent text is usually free of copyright unless it carries a notice, and none was seen.
2. [EP 1 614 671 A1](https://patents.google.com/patent/EP1614671A1/en) (Kuraray, 2006), process for producing isoprene, read as the
   [European Patent Office PDF](https://data.epo.org/publication-server/rest/v1.0/publication-dates/20060111/patents/EP1614671NWA1/document.pdf).†
   Cited by paragraph.
3. Kuraray, [Business Outline, Isoprene Chemicals Division](https://isoprene.kuraray.com/en/about/).† The issue's source: isoprene from
   isobutene since 1972, Kashima plant. It gives no capacity and no process details.
4. Kuraray, [Product First Stories: Isoprene](https://www.kuraray.com/global-en/company/history/isoprene/).†
5. Yeochun NCC, [Isoprene monomer](https://www.yncc.co.kr/en/product/FT07/product.do), product page with process and specification.†
6. RUPEC, 2017, [Nizhnekamskneftekhim starts formaldehyde production](https://rupec.ru/news/36176/), in Russian.†
7. L. Knubovets, 2018, [Nizhnekamskneftekhim: history and prospects](https://russianscientist.org/wp-content/uploads/2026/08/2018_l_knubovets-34.pdf),
   in Russian, pp. 6–7.†
8. US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data), manufacture-import file, CAS 78-79-5.
   US federal data. Domestic manufacture at Goodyear Beaumont: 134,075,767 lb in 2023; site volumes for 2022, 2021 and 2020: 154,244,611, 158,783,537
   and 104,677,246 lb; 1 lb = 0.45359237 kg.
9. Zeon, [business page on C4 and C5 fractions](https://www.zeon.co.jp/en/company/special/business/).†
10. RU 2177469, [process for producing isoprene](https://poleznayamodel.ru/patent/217/2177469.html), in Russian, web copy without page numbers.†
    Background section only.
11. Glavportal, 2018, [Nizhnekamskneftekhim: new production, new capacity](https://glavportal.com/materials/nizhnekamskneftehim-novye-proizvodstva-novye-moshnosti),
    in Russian.†
12. Adhesives & Sealants Industry, 16 July 2019,
    [Goodyear Chemical expands capacity for ultra-high-purity dicyclopentadiene](https://www.adhesivesmag.com/articles/97065-goodyear-chemical-expands-capacity-for-ultra-high-purity-dicyclopentadiene).†
13. The-shashi.com, [Kuraray's decision to make polyisoprene rubber, 1970](https://the-shashi.com/tse/3405/decisions/polyisoprene-rubber-entry-1970/),
    in Japanese, a secondary company history: 30 kt/a of rubber from December 1972.†
14. [US 5,321,177](https://patents.google.com/patent/US5321177A/en) (Maruzen Petrochemical, 1994), Table 1, C5 cut composition.
15. NOAA CAMEO Chemicals, [isoprene, stabilized](https://cameochemicals.noaa.gov/chemical/6834). Property values attributed there to NTP (1992),
    fire behaviour to USCG (1999).
16. Regulation (EC) No 1272/2008, Annex VI entry for isoprene, as reproduced by
    [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/6557#section=GHS-Classification). The regulation itself was not opened.
