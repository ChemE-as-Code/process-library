---
stage: design-brief/v1
issue: 1033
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
    document: 1033-hydrogen-sulfide.md
    issue: 1033
    author: claude
  sha256: 4910790aca48d704b23c657d49502a2267e131d644e6801e724f0208e66c077a
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product table sets 48 t/d, or 16 kt/a over an assumed 8,000 h/a, with a functional unit
          of 1,000 kg of contained H₂S.
      feeds:
        state: present
        evidence: Balance gives 59.4 kg of hydrogen at 99.9 mol% and 950 kg of molten sulfur per tonne,
          including an assumed 1% purge.
      product_grade_state:
        state: present
        evidence: Product table sets gas of at least 99.5 vol% H₂S, at most 0.1% CO₂ and 0.4% hydrogen,
          at 7 bar and 40 °C by pipe.
      route:
        state: present
        evidence: Routes selects hydrogen with molten sulfur at 10 bar and 430 °C, then a catalyst step.
          Purified acid gas is the main variant.
      boundary:
        state: present
        evidence: Process and boundary covers sulfur pumping, reactor, condenser, polysulfane removal,
          cooling, traps and relief treatment. Feed production, liquefaction, tank cars and use are outside.
      assumptions:
        state: present
        evidence: 'Labelled: operating hours, CO₂ limit, delivery conditions, 1% sulfur purge, reactor
          pressure and temperature, and 90% heat recovery.'
      comparison:
        state: present
        evidence: Balance checks the case against a BASF plant example (480 kg/h stated, 476.7 possible)
          and Unitel's brochure (about 697 against 671 Nm³ hydrogen per tonne). Acid gas is compared on
          purity.
      target:
        state: present
        evidence: Next deliverable names a block flow diagram with solved mass and heat balances at 48
          t/d, including the sulfur loop, plus an acid-gas case to the same grade.
    consistency:
      confirmed: true
      evidence: Recomputed the 1,010.57 kg balance, 99.6% conversion, both external checks, heat release
        of 643 and 742 MJ/t, 254 kg steam, 61 kWh/t compression, CO₂ penalties and the acid-gas example.
        All agree. Feed purity and pressure match hydrogen-1, acid-gas compositions match sulfur-recovery-1
        and acid-gas-removal-1, and 112 t/d follows from the methanethiol-1 rate.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] plant example with 451 and 28.2 kg/h in, 480 kg/h out at 99.5 vol% for
        half a year, 137 °C and sulfur return; [2] over 12 units, 2.5–64 and 368 long tons per day, 99
        % grade; [5] pipe supply at Lacq; [6] tank car rule; [7] pilot plant at 12 bar, 430 °C, 99.86
        % conversion and 99.8 vol%; [9] distillation to 97 %; [12] enthalpies; [14] above 99 wt%; [15],
        [17] to [20] limits and listings. For [10] only mention of carbon disulfide was located. Not read:
        [3] (HTTP 403), [8] (host not reachable), [16] (empty response), [21] (robots.txt). For [4] only
        the download page and for [11] and [13] only the project page were obtained.'
    open:
    - 'Unread sources: [3] (HTTP 403) is the only basis for the 48 t/d size and also carries the 98 %
      conversion, 10 % blowdown and 10 kWh/t; [4] (download page only) carries the US volume and the 291
      t liquid import; [8] (host not reachable) carries the liquefaction permit; [16] (empty response)
      and [21] (excluded by robots.txt) carry a limit and a materials rule. Needed: a person reads them,
      first [3]. The units in [2] already bracket 48 t/d.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Sulfur purge, its reuse and the sulfur circulation at 10 bar are to be settled within the named
      balance. The reference case has assumed or excluded values for them.
    - User confirmation of the assumed purity and CO₂ limits should precede design freeze. The brief asks
      for it before the deliverable.
    - Scale-up of the catalytic step from 11.5 t/d, reactor material, relief and gas inventory belong
      to sizing and HAZOP.
---
# Hydrogen sulfide: concentrated gas from hydrogen and sulfur

[Issue #1033](https://github.com/ChemE-as-Code/process-library/issues/1033) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a 48 t/d plant that makes hydrogen sulfide (H₂S) of at least 99.5 vol% from hydrogen and molten
sulfur, and delivers it by pipe to a neighbouring plant.**

- **Feeds per tonne of H₂S:** 59.4 kg of hydrogen and 950 kg of sulfur (*calculated*, with an **ASSUMED** 1% sulfur purge).
- **Heat:** the plant releases about 0.64 GJ per tonne while the gas cools to 137 °C (*calculated*). It could raise low-pressure steam.
- **Why not refinery acid gas?** It is made in larger amounts, but it carries carbon dioxide (CO₂). The one worked distillation
  example we found stops at 97% H₂S.
- **Main gaps:** the real sulfur purge, metered electricity, and the operating data of a commercial plant at 99.5 vol%.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Patents are cited as column:line.
Pressures are absolute. Reference [7] does not say whether its pressures are absolute or gauge, so we read them
as absolute (**ASSUMED**).

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | H₂S gas, free of condensed sulfur | |
| Purity | At least 99.5 vol% H₂S | Reached over half a year in a plant example [1, 16:20–23] |
| CO₂ | At most 0.1 vol% | **ASSUMED**, see [what the users need](#what-the-users-need) |
| Hydrogen | At most 0.4 vol% | *Calculated* below |
| Delivery | 7 bar, 40 °C, by pipe to a user on the same site | **ASSUMED**. Licensed units run above 100 psi gauge, about 7.9 bar absolute [2, p. 15] |
| Capacity | 48 t/d, or 16 kt/a at 8,000 h/a | Size of a European unit [3, p. 1]. The hours are **ASSUMED** |
| **Functional unit** | **1,000 kg of contained H₂S at the plant outlet** | Hydrogen and inerts are not counted |

**Is it sold?** Yes, but the open evidence is for small amounts. In 2023 Chemtrade reported importing 640,701 lb (291 t) of H₂S to the
USA as a liquid, for repackaging [4]. Pipe supply to a neighbour is documented at Lacq, France, where a gas plant was built partly to supply
H₂S to Arkema [5].

**Variant: liquefied H₂S in tank cars.** US rules list tank car classes for it [6]. Drying, liquefaction and loading would be added
after the boundary below. The reference case avoids this storage.

## Routes and demonstrated scale

| Route | Demonstrated scale | Purity shown | Decision |
| --- | --- | --- | --- |
| **Hydrogen and sulfur, with a catalyst for the last hydrogen** | A BASF patent describes a plant making 480 kg/h (11.5 t/d) for half a year [1, 15:60–16:23]. An Evonik pilot plant took 70 m³/h of hydrogen [7, 13:64–14:2], about 2.6 t/d of H₂S (*calculated*) | 99.5 vol% [1, 16:20–23]. Above 99.8 vol% [7, 10:47–50] | **Reference** |
| Hydrogen and sulfur, licensed tray or tower reactors | Bechtel: more than 12 units licensed, 2.5 to 64 long tons per day each, 368 in total [2, p. 16]. That is 2.5 to 65 t/d and 374 t/d. Unitel: one unit of 48 t/d in Europe and two trains of 60 t/d in Southeast Asia [3, p. 1] | At least 99% [2, p. 15] | Proof of scale for the reference |
| Acid gas, purified and liquefied | A Montana permit allows 82 short tons (74 t) per day through a liquefaction unit [8, p. 33]. The same permit does not list H₂S among the products made now [8, p. 2]. Real output **OPEN** | 97% in a worked example [9, 6:4–6] | Main variant |
| Acid gas, not purified | US manufacture and imports of H₂S: 0.45–1.13 Mt in 2023 [4]. More than half of the reporting sites are refineries | 90% (dry) in `sulfur-recovery-1`, D-003 | Not selected. It is a feed for sulfur plants |
| Methane or other hydrocarbons and sulfur | Industrial scale for H₂S **OPEN** | **OPEN** | Not selected. It also makes carbon disulfide or CO₂ [10, 2:45–57 and 6:5–16] |

- **Licensed scale is a licensor's claim.** The Bechtel total goes back to 1957 and may include units that have closed. On average a unit is at most
  31 t/d (*calculated*: 374 / 12).
- **The US figure covers every H₂S stream that had to be reported.** It is not a figure for purified gas, and the database gives no route.
- **The reference combines two sources of evidence.** Size and pressure come from the licensors. Purity comes from the catalytic patents. No source shows
  48 t/d at 99.5 vol% in one train, so scale-up by a factor of four from [1] stays an open point.

### Why hydrogen and sulfur

1. **Purity.** Without added CO₂ the only main impurity is unconverted hydrogen. One mole of hydrogen gives one mole of H₂S, so the
   purity cannot exceed the hydrogen conversion. A brochure basis of 98% conversion [3, p. 3] gives at most 98 vol%. The catalyst step is what makes
   99.5 vol% possible.
2. **Location.** The plant needs molten sulfur and hydrogen, not a refinery next door.
3. **Library links.** Both feeds exist, and `methanethiol-1` already uses this chemistry.

**The cost of this choice:** the sulfur was usually H₂S before a Claus plant oxidised it. The route then spends 59 kg of new hydrogen per tonne to turn it back.
At a refinery or gas plant the acid gas variant avoids that and should be compared before a site is chosen.

### What the acid gas variant must do

The acid gas of `sulfur-recovery-1` holds 90% H₂S, 9.5% CO₂ and 0.5% hydrocarbons, dry (its D-003). Per tonne of H₂S that is
29.34 × 9.5 / 90 × 44.01 = **136 kg of CO₂** (*calculated*). `acid-gas-removal-1` would give a gas with only 40% H₂S (its D-005, **ASSUMED** there).

US Steel's patent gives a worked example with 300 tons per day of amine acid gas, 85 mol% CO₂ and 15 mol% H₂S [9, 5:46–53]. It is compressed to
about 350 psi (24 bar), dried, liquefied and distilled at about 300 psi (21 bar) over some 53 theoretical plates [9, 5:57–68]. The bottom product is about
37 tons per day of 97% H₂S and 3% CO₂ [9, 6:4–6]. We checked it: the feed holds 36.1 tons of H₂S and the product 35.6 (*calculated*, percentages
read as mol%). The patent does not say that this plant was built.

At 97 mol% the product still carries 40 kg of CO₂ per tonne of H₂S (*calculated*). A richer feed or more plates may do better, but we found no worked
example. Hydrocarbons heavier than CO₂ and mercaptans would need their own removal step. Both points are **OPEN**.

## Process and boundary

| | Content |
| --- | --- |
| **In** | Hydrogen (99.9 mol%, above reactor pressure), molten sulfur, catalyst, activated carbon, nitrogen, electricity, cooling water, boiler feed water |
| **Inside** | Sulfur filter and pump, reactor, sulfur condenser and return, polysulfane removal, gas cooler, sulfur traps, purge handling, flare or scrubber for relief and start-up gas |
| **Out** | H₂S gas, low-pressure steam, sulfur purge, spent catalyst and carbon, flue gas from relief, heat to cooling water |
| **Outside** | Hydrogen and sulfur production, drying and liquefaction, tank cars, all use of the H₂S |

1. Hydrogen bubbles through molten sulfur and carries sulfur vapour with it. **H₂ + S → H₂S.**
2. Most hydrogen reacts in the melt: about 90% in the pilot plant, at 12 bar and 430 °C [7, 14:7–11].
3. The rest reacts over a catalyst cooled by the melt, for example cobalt-molybdenum on alumina [1, 16:5–6]. The pilot plant reached 99.86% in total [7, 14:21–24].
4. The heat of reaction evaporates sulfur. A condenser returns this sulfur to the melt.
5. Hydrogen polysulfides (H₂Sₓ) form mainly while the gas cools through 200–290 °C [1, 6:22–25]. Activated carbon at 114–165 °C turns them back into H₂S and
   sulfur [1, 6:30–44]. If they stay in the gas they can decompose later and leave sulfur deposits [1, 6:26–30]. The Evonik
   patent gives 400 to 600 ppm of them after the condenser [7, 10:50–53].
6. The gas is cooled to 40 °C. The last sulfur freezes out in traps that work in turns (**ASSUMED**; Unitel uses alternating sulfur traps [3, p. 4]).

**Reactor conditions for the first model:** 10 bar and 430 °C in the melt (**ASSUMED**, inside the 7–12 bar and 400–450 °C that [7, 10:40–44] prefers). The delivery
at 7 bar then needs no compressor. A low-pressure reactor such as [1], at 1.2 bar, is the variant.

## Balance per tonne of hydrogen sulfide

Atomic masses are H 1.00794, S 32.065, C 12.0107 and O 15.9994 [11]. H₂S is 34.081 g/mol, so one tonne is 29.342 kmol.

- **Reaction:** 29.342 × 2.0159 = 59.15 kg of hydrogen and 29.342 × 32.065 = 940.85 kg of sulfur.
- **Hydrogen feed.** The gas volume does not change in the reaction, so the product has as many moles as the hydrogen feed: 29.342 / 0.995 = 29.489 kmol. `hydrogen-1`
  supplies 99.9 mol%, so this holds 29.460 kmol (59.39 kg) of hydrogen and 0.029 kmol of inerts, counted as nitrogen (**ASSUMED**), 0.83 kg.
- **Conversion needed for the grade:** 29.342 / 29.460 = **99.6%**. The pilot plant reached 99.86%, which with the same feed would give 99.76 vol%.
- **Sulfur purge:** 1% of the sulfur feed (**ASSUMED**) to remove ash. The feed is then 940.85 / 0.99 = 950.35 kg.

| kg per t H₂S, *calculated* | In | Out |
| --- | ---: | ---: |
| Hydrogen | 59.39 | |
| Inerts in the hydrogen | 0.83 | |
| Molten sulfur | 950.35 | |
| H₂S in the product | | 1,000.00 |
| Unconverted hydrogen in the product (0.4 vol%) | | 0.24 |
| Inerts in the product (0.1 vol%) | | 0.83 |
| Sulfur purge | | 9.50 |
| **Total** | **1,010.57** | **1,010.57** |

**Residual: 0.00 kg, by construction**, because the feeds are set from the outputs. The hydrogen excess is 0.4%, and there is no gas purge: unconverted hydrogen leaves with the product.
Traces of sulfur in the product (10 to 30 ppm [7, 10:50–53]), H₂S dissolved in the purge and relief losses are left out. Their amounts are **OPEN**.

**Check against the BASF example.** Feeds are 451 kg/h of sulfur and 28.2 kg/h of hydrogen, 479.2 kg/h in total, and 480 kg/h of H₂S is formed
[1, 15:60–63 and 16:20]. The hydrogen could give at most 28.2 / 2.0159 × 34.081 = 476.7 kg/h. The stated product is 0.7% above that.
Rounding is the likely cause. The figures show no loss, but cannot prove that there is none.

**Check against Unitel's brochure** [3, p. 3]. At 98% conversion the hydrogen need is 657.7 / 0.98 = 671 Nm³ per tonne. The brochure says 26,000 standard cubic feet, about 697 Nm³ if
these are measured at 60 °F (**ASSUMED**). With 10% sulfur blowdown we get 1,045 kg of sulfur, and the brochure says about 1,100 kg. Both figures are 4–5% above our calculation.

| Sulfur purge | Sulfur feed, kg per t H₂S | Purge, kg per t H₂S | Basis |
| ---: | ---: | ---: | --- |
| 0% | 940.9 | 0 | Limit |
| **1%** | **950.4** | **9.5** | Reference, **ASSUMED** |
| 10% | 1,045.4 | 104.5 | Blowdown stated by Unitel [3, pp. 3–4] |

Whether the purged sulfur is filtered and used again is **OPEN**. The answer decides whether this is a waste of 10 or of 100 kg per tonne.

**Sulfur circulation.** By the patent's own heat balance, the BASF example returns 477 kg/h from the condenser, 0.99 kg per kg of H₂S [1, 16:23–28]. This loop is inside the plant and does not change the balance. At
10 bar the amount will be different and is **OPEN**.

## Heat and electricity

Enthalpies are from US Geological Survey Bulletin 2131 [12]. The basis is hydrogen at 25 °C and molten sulfur at 144 °C, the sulfur feed temperature in [1, 15:60–61].

| Step, *calculated* | kJ per mol H₂S | MJ per t H₂S |
| --- | ---: | ---: |
| Reaction at 25 °C from solid sulfur [12, p. 134] | −20.60 | −604 |
| The sulfur arrives hot and molten [12, p. 104] | −5.20 | −153 |
| H₂S leaves the condenser at 137 °C [1, 16:16–18; 12, p. 134] | +3.90 | +114 |
| **Heat released down to 137 °C** | **−21.90** | **−643** |
| Further cooling of the gas from 137 to 40 °C | −3.39 | −99 |
| **Total down to 40 °C** | **−25.29** | **−742** |

The sensible heat terms start from the tabulated enthalpies at 400 K. Sulfur at 417.15 K: 11.60 × 0.400 = 4.64 kJ/mol, plus 17.15 K × 32.7 J/(mol K) = 0.56. H₂S at 410.15 K:
8.85 × 0.400 = 3.54, plus 10.15 K × 35.6 J/(mol K) = 0.36. H₂S at 40 °C: 15 K × 34.3 J/(mol K) = 0.51. Heat losses, the sulfur purge and the small
amounts of hydrogen and inerts are left out.

- **Steam potential.** The condenser must stay above the melting point of sulfur, 115 °C [12, p. 104]. Saturated steam at 2.5 bar (127 °C) from water at 105 °C takes 2,276 kJ/kg [13].
  If 90% of the 643 MJ were recovered (**ASSUMED**), the plant would raise about **254 kg of steam per tonne**, or 0.5 t/h at 48 t/d. The gas leaves only 10 K above the steam, so this is optimistic.
- **The reactor does not need cooling in the BASF example.** It is even heated: 16 kW go in and 4 kW are lost [1, 15:63–65]. All the reaction heat leaves through the condenser. The 16 kW equal 33 kWh per
  tonne, but that is for a small unit. The need at 48 t/d is **OPEN**.
- **`methanethiol-1` counts −20.6 kJ/mol** and leaves out the heat of the molten sulfur (its D-004). Our figure to 137 °C is 6% higher.
- **Electricity.** Unitel states a connected load of about 10 kWh per tonne [3, p. 3]. Metered use is **OPEN**.
- **Low-pressure variant.** Compressing the product from 1.1 to 7 bar would add about 61 kWh per tonne (*calculated*: RT ln(7/1.1) for 29.5 kmol at 40 °C is 39 kWh, 65% efficiency **ASSUMED**).

## What the users need

| User | What its brief or model asks for | Answer from this brief |
| --- | --- | --- |
| [#1707](1707-sodium-hydrosulfide-polysulfides.md) sodium hydrosulfide | At least 99 vol%, low in CO₂, slightly above 1 bar. 274 kg per tonne of 45% solution | The reference grade fits, after pressure let-down |
| [#1364](1364-sodium-sulfate-sodium-sulfide.md) sodium sulfide, H₂S variant | Concentrated and low in CO₂. 262 kg per tonne of 60% flakes | Same grade |
| [#1634](1634-dimethyl-sulfoxide.md) dimethyl sulfoxide | 548 kg per tonne of dimethyl sulfide, at least 4.5 kt/a. No purity limit | The reference grade is a first choice (**ASSUMED**). The limit is **OPEN**: CO₂ would build up as an inert if unreacted gas is recycled |
| [#1684](1684-thiourea.md) thiourea | 448 kg per tonne. Purity and pressure open | This route also consumes CO₂, one mole per mole of H₂S. CO₂ in the feed is therefore no reason to reject acid gas. The effect of hydrocarbons is **OPEN** |
| `methanethiol-1` | Makes its own H₂S at 6.5 bar | See below. Degussa's example uses H₂S above 99 wt% [14, 6:20–25] |

**Reason for the CO₂ limit.** In caustic soda each mole of CO₂ takes two moles of NaOH and leaves as sodium carbonate. One vol% of CO₂ in the H₂S is 29.342 × 1 / 99 = 0.296 kmol
per tonne of H₂S. It costs 23.7 kg of NaOH and makes 31.4 kg of carbonate (*calculated*). At 0.1 vol% it is 2.4 kg and 3.1 kg. The synthesis route meets 0.1 vol% because the hydrogen brings in only
0.1 mol% of anything else. That is also why the limit is set there. No user has confirmed it.

**Is 48 t/d the right size?** The sodium hydrosulfide and dimethyl sulfoxide cases need 2.7 and 4.5 kt/a, less than half of the 16 kt/a together. The rest has no named user. The capacity
is a plant size with a precedent, not a market estimate.

## Links to the library

| Entry | Relation |
| --- | --- |
| `methanethiol-1` | **Overlap.** Its generator R-101 is the same reaction. It feeds 0.700 kg of sulfur per kg of product at 6,261 kg/h, which gives 112 t/d of H₂S (*calculated*). That is more than the largest licensed unit found, so it would need at least two trains. R-101 is one conversion step with no polysulfane removal, purge or scale basis. This brief would supply them |
| `hydrogen-1` | Hydrogen, 99.9 mol% at 28.5 bar. No feed compressor is needed |
| `sulfur-recovery-1` | Molten sulfur. It also shows the competing use of acid gas |
| `acid-gas-removal-1` | Not a supplier: 40% H₂S, the rest CO₂. A possible feed for the acid gas variant only |
| `natural-gas-processing-1` | Acid gas source for the same variant |

**Question for the maintainers:** should `methanethiol-1` keep its own generator, or later link to a separate H₂S process? We suggest keeping it until the new model exists, then comparing the two.

**Accounting.** H₂S is the only product. If the steam is exported, the [system model](../system-model.md) shares the burden by exergy. In the acid gas variant the library treats the
acid gas as free of burden when it goes to sulfur recovery. Whether that also holds here is undecided, as #1707 already notes. No library data were changed.

## Hazards

**Not assessed.** This is not a safety review, and nothing here says that the design is safe. The rules are US and EU texts, cited as examples.

| Topic | What the source says |
| --- | --- |
| Worker exposure, USA | Ceiling of 20 ppm, with a peak of 50 ppm for 10 minutes once if there is no other measurable exposure [15] |
| Worker exposure, EU | Indicative limits of 5 ppm over 8 hours and 10 ppm for short exposure [16] |
| Process safety | Listed as highly hazardous, with a threshold of 1,500 lb (680 kg) [17] |
| Accidental release | Listed as toxic, with a threshold of 10,000 lb (4,536 kg) [18] |
| Transport | Toxic gas, also flammable, UN1053. Poisonous by inhalation, hazard zone B [19] |
| Waste | Discarded unused H₂S is a listed hazardous waste, U135 [20] |
| Sulfide cracking | US rules for wells on federal leases require metals chosen for H₂S service, to NACE MR0175 [21]. They do not apply to this plant, but show the concern |

What this means for the reference plant:

- **Small amounts matter.** At 2 t/h the plant makes 680 kg in about 20 minutes and 4,536 kg in 2.3 hours (*calculated*). The gas held in the plant and pipe must be calculated before
  anyone decides which rules apply.
- **Hot corrosion.** Stainless steel 1.4571 was severely attacked in about 400 hours at up to 520 °C [7, 13:36–45]. In the pilot plant, with 479 °C as the highest temperature, samples of the same steel showed moderate attack
  [7, 14:13–15 and 14:28–30]. The reactor material is **OPEN**.
- **Wet corrosion.** Sulfide cracking needs water. Dry gas in normal operation does not remove the risk at start-up, washing and shutdown.
- **Relief gas.** Burning one tonne of H₂S gives 1.88 t of sulfur dioxide (*calculated*). Flare, scrubber and return to a sulfur plant must be compared. Amounts are **OPEN**.
- **Molten sulfur** gives off dissolved H₂S and can burn. Purge and pit vents belong inside the boundary.
- **Blocked pipes** from solid sulfur can disable relief devices. Heat tracing is part of the basic design.

## Open points

1. Operating data of a commercial plant: size per train, purity, availability and metered electricity.
2. Sulfur purge, its H₂S content, and whether it can be used again.
3. Scale-up of the catalytic step from 11.5 to 48 t/d, and the life of catalyst and carbon.
4. Sulfur circulation and vapour composition at 10 bar. Sulfur vapour is a mixture of molecules, so a simple vapour model will mislead.
5. Purity and CO₂ limits confirmed by the users.
6. An acid gas case at 99 vol% or better, with energy use and a plant that sells the product.
7. Reactor material, relief system and gas inventory.

## Next deliverable and priority

**Next:** a block flow diagram with a solved mass and heat balance at 48 t/d, including the sulfur loop at 10 bar. A second case should purify the acid gas of `sulfur-recovery-1` by
distillation to the same grade. Points 2, 4 and 5 should be settled first. No 3D work is proposed.

**Keep P3, but do it before #1707 and #1634.** Both wait for a supplier of concentrated H₂S, and `methanethiol-1` would gain a better basis. The mass and heat balances are ready for a
concept-stage model. An inventory should wait for points 1 and 2.

## Source register

Read on 2026-12-29. All facts are restated in our own form. Patent status and freedom to operate were not checked. US patent text is typically free of copyright, and an expired patent is not a
copyright licence. The balances rest on [1], [7], [11], [12] and [13].

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | BASF SE, [US 7,833,509 B2](https://patents.google.com/patent/US7833509B2/en), Method and device for the continuous production of hydrogen sulfide, 2010 | Plant example, polysulfanes | US patent text. Facts only |
| 2 | Bechtel Energy Technologies & Solutions, [Sulfur Processing](https://www.bechtel.com/wp-content/uploads/2025/07/BETS_Sulfur-Brochure.pdf), brochure, posted July 2025 | Licensed process: purity, pressure, number and size of units | No open licence. Single facts, licensor's statements |
| 3 | Unitel Technologies, [Hydrogen Sulfide Production Technology](http://files.engineering.com/download.aspx?folder=734f0fbb-202d-4fb4-a6d2-0b8a36c63c8d&file=Unitel_H2S.pdf), brochure, file dated 2015, PDF page. Copy posted on an engineering forum | Plant sizes, consumption figures used as a check | As [2] |
| 4 | US EPA, [2024 Chemical Data Reporting, public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data), CAS 7783-06-4. Bands and site entries in pounds, including manufacture and imports (dictionary, p. 2) | US volume, trade in liquid H₂S | US government work |
| 5 | Arkema, [Launch of Lacq Cluster Chimie 2030](https://www.arkema.com/global/en/media/newslist/news/global/investorrelations/2012/20120618-launch-lacq-cluster-chimie-2030-exemplary-redevelopment/), press release, 18 June 2012 | H₂S supply between neighbours | No open licence. Single fact |
| 6 | [49 CFR 173.314](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec173-314.xml), table in paragraph (c), 2023 edition | Tank cars | US government work |
| 7 | Evonik Degussa GmbH, [US 9,421,511 B2](https://patents.google.com/patent/US9421511B2/en), Reactor and process for preparing hydrogen sulphide, 2016 | Pilot plant, purity, corrosion | As [1] |
| 8 | Montana Department of Environmental Quality, [Operating Permit OP2611-07](https://deq.mt.gov/files/Air/AirQuality/Documents/ARMpermits/OP2611-07.pdf), Montana Sulphur & Chemical Company, 2023, printed page. Read through the Internet Archive | Liquefaction limit, products | State permit, no licence stated. Single facts |
| 9 | United States Steel Corp., [US 3,643,451](https://patents.google.com/patent/US3643451A/en), Method for the production of high-purity, high-pressure carbon dioxide from a mixture of low-pressure mixed acidic gas, 1972 | Distillation of acid gas | As [1] |
| 10 | Drum, I. et al., [US 4,404,180](https://patents.google.com/patent/US4404180A/en), Manufacture of hydrogen sulfide, 1983 | Hydrocarbon route | As [1] |
| 11 | Bell, C. and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `elements.periodic_table` | Atomic masses | MIT |
| 12 | Robie, R. A. and Hemingway, B. S., [US Geological Survey Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf), 1995, printed pages 104 (sulfur) and 134 (H₂S) | Enthalpies, melting point of sulfur | US government work |
| 13 | `chemicals` 1.5.2, module `iapws`, which implements IAPWS-95 (Wagner and Pruß, 2002, not read here) | Steam and water enthalpies | MIT |
| 14 | Degussa AG, [US 5,866,721](https://patents.google.com/patent/US5866721A/en), Process for separating the product gas mixture from the catalytic synthesis of methyl mercaptan, 1999 | H₂S quality for methanethiol | As [1] |
| 15 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Table Z-2, 2023 edition | Exposure limit | US government work |
| 16 | [Directive 2009/161/EU](https://eur-lex.europa.eu/eli/dir/2009/161/oj), Annex | Exposure limit | EUR-Lex, reuse under Decision 2011/833/EU |
| 17 | [29 CFR 1910.119](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol5/xml/CFR-2023-title29-vol5-sec1910-119.xml), Appendix A, 2023 edition | Threshold quantity | US government work |
| 18 | [40 CFR 68.130](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol17/xml/CFR-2023-title40-vol17-sec68-130.xml), 2023 edition | Threshold quantity | US government work |
| 19 | [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), Hazardous Materials Table, and [172.102](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-102.xml), special provision 2, 2023 edition | Transport class | US government work |
| 20 | [40 CFR 261.33](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol28/xml/CFR-2023-title40-vol28-sec261-33.xml), 2023 edition | Waste code | US government work |
| 21 | [43 CFR 3176.8(d)(3)](https://www.ecfr.gov/current/title-43/subtitle-B/chapter-II/subchapter-C/part-3170/subpart-3176/section-3176.8), text of 1 July 2024 | Materials for H₂S service | US government work |

**Not used for any value:** the Ullmann chapter named in the issue was not read. The issue thread's summary was used only as a pointer to topics.
