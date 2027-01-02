---
stage: design-brief/v1
issue: 1098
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
    document: 1098-naphthalene.md
    issue: 1098
    author: claude
  sha256: 996e98e945008250e3774c5cf9492464abd8b1be28f7773554e6054746518f97
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and functional unit gives one tonne of refined naphthalene, 99.5 wt%, molten
          at the plant gate, with an ASSUMED planning basis of 10,000 t/a drawn from the plant capacities
          in the scale table.
      feeds:
        state: present
        evidence: 'Screening balance per tonne: 1,365.2 kg of naphthalene oil at 82.5% naphthalene and
          2.1% benzothiophene, plus 101.0 kg of 10 wt% caustic carrying 10.1 kg of NaOH.'
      product_grade_state:
        state: present
        evidence: Refined grade set at 99.5% naphthalene, molten, with an ASSUMED solidification point
          of at least 79.8 C read against the patent's 79.8 C at 99.2% and 80.1 C at 99.6%; colour, water
          and sulfur limits are OPEN and the product carries about 1,200 ppm of sulfur.
      route:
        state: present
        evidence: Route and boundary select caustic washing, redistillation to a 95% cut and staged static
          melt crystallisation over acid washing and hydrotreating, because it needs no solvent, acid
          or hydrogen and is the only route with yield, residue assay and output for one unit.
      boundary:
        state: present
        evidence: Start at naphthalene oil from the tar distillation plant, end at molten refined naphthalene,
          separated oils for creosote blending, spent caustic and treated vent gas; coke ovens, primary
          tar distillation, phenol recovery, creosote blending, flaking and derivative plants are outside.
      assumptions:
        state: present
        evidence: Screening balance marks as ASSUMED the 2.0% phenols counted as cresol, 97% naphthalene
          recovery in the cut, 0.5% product impurity all as benzothiophene, 1.0 kg of naphthalene to vents
          and the 10 wt% caustic strength with no excess.
      comparison:
        state: present
        evidence: 'Two independent checks: the balance''s 91.1% crystallisation yield against the 91-92%
          the patent reports (and about 89% against a reported 86-87% for the older operation), and 14.3%
          benzothiophene in the residue against the patent''s 11-14% in the liquid to the last concentration
          step.'
      target:
        state: present
        evidence: '''Next deliverable'': a stream table for the seven crystallisation steps with compositions
          from the patent, tested against a solid-liquid equilibrium for naphthalene and benzothiophene
          rather than a simple eutectic model.'
    consistency:
      confirmed: true
      evidence: Recomputed the crystallisation balance (0.95F = 995 + 0.65(F - 1,000) gives F = 1,150.0
        and 150.0 kg of residue), the oil demand 1,092.5/0.97/0.825 = 1,365.2 kg, the caustic 27.3 x 40.00/108.14
        = 10.1 kg, and every cell of the component table, which closes at 1,466.2 kg on both sides once
        the 1.0 kg vent is taken off the naphthalene to the light ends (33.8 - 1.0 = 32.8). Also the 91.1%
        and 89% yields, 14.3% benzothiophene, 88.3% overall recovery with 74% of the loss in the residue,
        1.2 kg of sulfur, the tar and coke chain (12,514 kg of tar, 10.9% oil share, 341 t of coke, 79.5%
        recovery, 0.47 t/h and 4,100 t/a from coke-oven-1, 2.4 batteries), the melting heat 148.6 kJ/kg
        over 9,753 kg of crystals = 1.45 GJ, the redistillation 2,037 + 377 MJ, the 3.9 GJ total, the
        0.85 GJ upstream burden and the vent vapour 24 g/m3 and 42 m3/kg.
    sources:
      confirmed: false
      evidence: '[B] confirmed for 7,000-11,000 t/a, 80-85% feed and the four grades; [D] for 7,000 t/a
        up to 99.9%; [S] for the 12,000 and 10,000 t/a plants; [I] for the 50 mg/Nm3 VOC and 20 ug/L limits
        and creosote blending; [L] for 0.025 kg of natural gas per 2 kg of tar; [N] for 19.05 and 45.4
        kJ/mol; [O] for 80-83% single-stage and 90% achievable; [E] for the health effects and Group C.
        Unreachable: [C] (robots rule), which carries the grade definitions, the roughly 10% naphthalene
        in tar and the 10-12% oil share, and [P], [M], [H], [T] and [V] (host rate limit), which carry
        the 95% cut, the 64-66% residue, the 91-92% yield, the crystalliser outputs, the 82.5% oil analysis
        and the melting points.'
    open:
    - The balance's defining numbers - the 95% cut with its benzothiophene, the 64-66% residue assay,
      the 91-92% yield and the 82.5% oil analysis - all sit in patents that could not be read, and the
      grade definitions come from a report excluded by a robots rule; readable sources for the cut, the
      residue and the refined-grade definition are needed.
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A paired assay of naphthalene oil and redistilled cut with phenols, bases and benzothiophene, and
      the reflux ratio and column pressure for the 95% cut (sizing data behind the stream table).
    - Metered steam, power and cooling per tonne from a crystallisation plant, which the brief marks OPEN
      with only calculated heats (LCI work).
    - Buyers' sulfur limits, which decide whether hydrotreating has to be added, and prices if the separated
      oils are to be treated as co-products.
---
# Naphthalene: refined grade from coal-tar naphthalene oil

[Issue #1098](https://github.com/ChemE-as-Code/process-library/issues/1098) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P2**

No process ID is reserved. **ASSUMED** marks a screening choice, **OPEN** a number for which no
open source was found, and *calculated* a result derived here. Letters in brackets refer to the
[source register](#source-register).

**Recommendation.** Model refined naphthalene, 99.5 wt%, made from coal-tar naphthalene oil by
caustic washing, redistillation and staged static melt crystallisation. Tetralin and decalin are
separate plants that buy naphthalene and are out of scope here. The balance rests on one patent
that reports yield, residue assay and annual output for an industrial-size crystalliser. Its
yield and residue assay agree with each other. Energy is only calculated, not measured.

## Product and functional unit

**One tonne of refined naphthalene, 99.5 wt%, molten, at the plant gate.** The trade grades
naphthalene by its melting or solidification point.

| Grade | Naphthalene | Solidification or melting point | Role here |
| --- | --- | --- | --- |
| Technical, also called 95% industrial | 95–98% [C, p. 34] | 78–79 °C [C, p. 34] | Intermediate, sold to phthalic anhydride plants [M, description] |
| **Refined** | Above 98.7% [C, p. 34] | Above 79.6 °C [C, p. 34] | **Product, set at 99.5%** |
| Pure | 99.96% in one example [H, Table 2] | Above 80.2 °C [H, Table 2] | Variant, needs hydrotreatment |

A specification of **at least 79.8 °C** is **ASSUMED** for the product. One patent table gives
79.8 °C at 99.2% and 80.1 °C at 99.6% [M, comparison table], so 99.5% should pass with a small
margin. Colour, water and sulfur limits are OPEN.

## Recovered naphthalene and the plants downstream of it

| Plant | Feed | Relation to this brief |
| --- | --- | --- |
| **Recovery from coal tar** | Naphthalene oil, a tar distillation cut | **Selected** |
| Hydrodealkylation of petroleum methylnaphthalenes | Aromatic refinery oils, hydrogen | Alternative route to the same product, a reactor plant with nothing in common but the final purification |
| **Hydronaphthalenes** (tetralin, decalin) | Purchased naphthalene, hydrogen | Named variant, **out of scope** |
| Sulfonates, naphthols, phthalic anhydride | Purchased naphthalene | Consumers, out of scope |

Two facts keep the hydrogenation plant separate:

- **Hydrogen.** Stoichiometric demand is 2 mol for tetralin and 5 mol for decalin, or 31.5 and
  78.6 kg per tonne of naphthalene (*calculated*). Recovery by crystallisation uses none.
- **Sulfur.** The nickel-catalysed route asks for naphthalene with a few ppm of sulfur, for example
  up to 30 ppm [T, p. 2]. The product below may hold about 1,200 ppm (*calculated*). A tetralin
  plant must therefore desulfurise this feed first, or buy another grade.

## Evidence of scale

| Plant | Capacity | What it proves |
| --- | --- | --- |
| Bilbaína de Alquitranes, Spain | 7,000–11,000 t/a, depending on product [B] | Naphthalene oil at 80–85% is crystallised to grades of 96.5, 98, 99.5 and 99.8%. Undated page, present status OPEN |
| Baoshan Iron and Steel, China | Raised from a 5,300 t/a design to over 7,200 t/a with two crystallisers and over 10,350 t/a with three [P, paras. 0107, 0126] | Staged static crystallisation of 95% feed. Patent statement by the applicant, not audited |
| Cindu Chemicals, Netherlands, and a plant at Jining, China | 12,000 and 10,000 t/a [S, p. 13] | Falling-film alternative. Undated vendor brochure |
| PT. Dongsuh Indonesia, Serang | 7,000 t/a, up to 99.9% [D] | Falling-film unit on order when announced, start-up not checked |

**ASSUMED planning basis:** 10,000 t/a.

## Route and boundary

Start at naphthalene oil delivered by the tar distillation plant
([#1253](https://github.com/ChemE-as-Code/process-library/issues/1253)). End at molten refined
naphthalene, separated oils for creosote blending, spent caustic and treated vent gas.

1. **Caustic wash.** Extract phenols from the warm oil with sodium hydroxide solution.
2. **Redistillation.** Take light ends overhead and a heavy oil below, and draw a 95% naphthalene
   cut. Benzothiophene boils so close to naphthalene that it stays in the cut: the industrial
   product still holds 2.1–2.5% of it [P, para. 0004].
3. **Crystallisation.** In a static box, freeze the melt on cooled surfaces, drain the liquid, warm
   the crystals so that impure melt runs off, then melt and collect the rest. The patent uses
   five purification steps, with the drained liquid going back one step each time, and two
   concentration steps that recover naphthalene from the liquid [P, Example 1].
4. **Storage** under heating, with vapours led to a condenser and scrubber.

Outside: coke ovens, primary tar distillation, phenol recovery from the spent caustic, creosote
blending, flaking and all derivative plants.

**Why static crystallisation.** The route needs no solvent, acid or hydrogen, and it is the only
one found with yield, residue assay and output for one unit. Acid washing leaves a waste stream.
Hydrotreating followed by crystallisation reaches 97% naphthalene yield and 10 ppm sulfur
[H, Tables 2 and 3], but only as a patent example. It is the fallback if buyers need low sulfur.

## Screening balance per tonne of product

| Input | Value | Status |
| --- | --- | --- |
| Naphthalene oil | 82.5% naphthalene, 2.1% benzothiophene | One analysed coal-tar oil [M, comparison table, Example 1]. Falls in the 80–85% plant feed range [B] |
| Phenols in the oil | 2.0%, counted as cresol | ASSUMED, assay OPEN |
| Industrial cut | 95.0% naphthalene, 2.3% benzothiophene | [P, para. 0004], middle of the range for benzothiophene |
| Naphthalene recovered in the cut | 97% | ASSUMED, column design OPEN |
| Residual oil from crystallisation | 65% naphthalene | Middle of 64–66% [P, para. 0099] |
| Product impurity | 0.5%, all benzothiophene | ASSUMED. After two purification steps almost nothing else is left [P, Example 2] |
| Naphthalene to vents | 1.0 kg | ASSUMED, before treatment |

**Crystallisation.** For feed F and residue F − 1,000 kg, the naphthalene balance is
0.95 F = 995 + 0.65 (F − 1,000). This gives F = 345 / 0.30 = **1,150.0 kg** and 150.0 kg of residue.

**Redistillation.** Naphthalene in the cut is 0.95 × 1,150 = 1,092.5 kg. The oil must hold
1,092.5 / 0.97 = 1,126.3 kg, so 1,126.3 / 0.825 = **1,365.2 kg of oil** is needed.

**Caustic.** Phenols are 0.02 × 1,365.2 = 27.3 kg. As cresol (108.14 g/mol) they need
27.3 × 40.00 / 108.14 = 10.1 kg NaOH, fed as 101.0 kg of 10 wt% solution (ASSUMED strength, no
excess).

| kg per tonne of product | Naphthalene | Benzothiophene | Other, incl. phenols and aqueous caustic | Total |
| --- | ---: | ---: | ---: | ---: |
| **In:** naphthalene oil | 1,126.3 | 28.7 | 210.2 | 1,365.2 |
| Caustic solution | | | 101.0 | 101.0 |
| **Inlet total** | **1,126.3** | **28.7** | **311.2** | **1,466.2** |
| **Out:** refined naphthalene | 995.0 | 5.0 | 0.0 | 1,000.0 |
| Crystallisation residual oil | 97.5 | 21.5 | 31.1 | 150.0 |
| Light ends and heavy oil from redistillation | 32.8 | 2.2 | 151.9 | 186.9 |
| Spent caustic with phenols | | | 128.3 | 128.3 |
| Vent, before treatment | 1.0 | | | 1.0 |
| **Outlet total** | **1,126.3** | **28.7** | **311.2** | **1,466.2** |
| **Residual** | **0.0** | **0.0** | **0.0** | **0.0** |

Rows and columns may differ by 0.1 kg from rounding. The light ends and heavy oil are found by
difference, so closure checks the arithmetic and not the separation.

**Two independent checks on the crystallisation step:**

- **Yield.** The balance gives 995 / 1,092.5 = 91.1%. The patent reports 91–92% [P, para. 0106].
  The yield was not used as an input. For its older operation, with 68–70% in the residue, the
  same balance gives about 89% against a reported 86–87%, so other losses existed there.
- **Benzothiophene.** The balance puts 14.3% in the residue. The patent finds 11–14% in the
  liquid fed to the last concentration step [P, Example 1], which the residue should exceed
  slightly.

**Losses.** Overall recovery from the oil is 995 / 1,126.3 = 88.3%. Of the 131.3 kg lost, 74% is in
the crystallisation residue. That oil can go to creosote blending
[I, p. 29]. The sulfur in the product follows from 5.0 kg of benzothiophene:
5.0 × 32.06 / 134.20 = 1.2 kg, or about 1,200 ppm.

### Back to tar and coke

This step lies outside the boundary, but it limits plant size.

| Step | Calculation | Result |
| --- | --- | ---: |
| Naphthalene in crude tar | About 10% [C, pp. 19 and 34] | 100 kg/t tar |
| Share of it recovered in the naphthalene oil | 90% for two-stage evaporation, 80–83% for single-stage [O, abstract] | 90% taken |
| Tar per tonne of product | 1,126.3 / (0.10 × 0.90) | 12,514 kg |
| Check: oil as a share of tar | 1,365.2 / 12,514. Reported 10–12% [C, p. 19] | 10.9% |
| Coke per tonne of product | 12,514 / 36.7 kg tar per tonne of coke in `coke-oven-1` | 341 t |
| Recovery from tar to product | 995 / 1,251.4 | 79.5% |

`coke-oven-1` makes 160 t/h of coke and so 5.87 t/h of tar. That supports 0.47 t/h, or about
4,100 t/a of refined naphthalene over 8,760 h. A 10,000 t/a unit needs the tar of roughly 2.4 such
batteries, about 125,000 t/a. It belongs beside a central tar distillery.

## Energy

No metered consumption for a naphthalene crystalliser was found, so plant steam, power and cooling
are **OPEN**. Three figures bound the problem.

| Item, per tonne of product | Basis | Heat |
| --- | --- | ---: |
| Melting the crystals once | 19.05 kJ/mol [N] / 128.174 g/mol = 148.6 kJ/kg | 0.15 GJ |
| **Melting in all seven steps** | 9.75 t of crystals (below) × 148.6 kJ/kg | **1.45 GJ** |
| **Redistillation** | See below | **2.4 GJ** |

- **Crystals melted.** Each step is **ASSUMED** to freeze 65% of its charge, from the 60–70% that
  the patent gives for a concentration step [P, para. 0102]. Drained liquid goes back one step,
  and recycled sweating liquid is ignored. Solving from the product backwards gives crystals of
  1,000, 1,538, 1,828, 1,985 and 2,069 kg in the purification steps and 964 and 369 kg in the
  concentration steps, 9,753 kg in total. Freezing 60% or 70% gives 12.3 or 8.1 t, though the last
  step then has to freeze 86% or 40% of its charge. The same heat must be removed by cooling.
  Heating and cooling the steel and the water circuit in every batch is not included.
- **Redistillation.** Heat of vaporisation is 45.4 kJ/mol at 475 K [N], or 354 kJ/kg. With a reflux
  ratio of 4 (**ASSUMED**), 1,150 × 5 × 0.354 = 2,037 MJ. Heating 1,365 kg of oil from 80 to 218 °C
  at 2.0 kJ/(kg K) (**ASSUMED**) adds 377 MJ. No heat recovery is credited.
- **Upstream tar distillation, for scale only.** A US national laboratory report uses 0.025 kg of
  natural gas per 2 kg of tar [L, Table 7]. At 50 MJ/kg (**ASSUMED** LHV) that is 0.6 GJ/t of tar.
  Multiplied by 12.5 t of tar and the 10.9% mass share of the oil, it adds about 0.85 GJ per tonne
  of product. This burden belongs to #1253.

Purification heat is thus about 3.9 GJ/t before furnace losses, more than half of it in the column.
Measure the reflux ratio and the batch heat losses first.

## Place in the library

| Entry | Link |
| --- | --- |
| [`coke-oven-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/coke-oven-1/DESIGN.md) | **Tar source, one step removed.** Its crude tar is modelled as pure naphthalene. Do not read that as an assay: real tar holds about a tenth. No library process distils tar yet (#1253) |
| [`phthalic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/phthalic-anhydride-1/DESIGN.md) | **Not a consumer today**, since it oxidises o-xylene. A naphthalene variant would take the 95% cut before crystallisation, not this product |
| [Naphthalenesulfonate-formaldehyde condensates, #1499](1499-naphthalenesulfonate-formaldehyde-condensates.md) | **Consumer.** Its balance uses 502 kg of pure naphthalene per tonne of dry blend. Whether the 95% cut is good enough is OPEN |
| [`2-naphthol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/2-naphthol-1/DESIGN.md) | **Consumer.** Asks for refined molten naphthalene and names #1098 as the gap |
| [`1-naphthol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/1-naphthol-1/DESIGN.md) | **Consumer with a condition.** It hydrogenates naphthalene and asks for low sulfur, which this grade does not provide |
| [Anthracene, #743](743-anthracene.md) and [carbazole, #886](886-carbazole.md) | Siblings from a heavier cut of the same tar |

The registry already has `naphthalene` and `coal-tar`. Benzothiophene would be needed.

**Allocation.** Treat the separated oils as co-products only when a sale is confirmed. If so, follow
the [system model](../system-model.md): first subdivide, then use the price ratio between refined
naphthalene and creosote oil. Prices are OPEN.

## Emissions and hazards

- **Vapour.** Naphthalene exerts about 4 mmHg at 70 °C [V, col. 17]. Vent gas saturated at that
  temperature holds about 24 g/m³ (*calculated* as an ideal gas), so 1 kg leaves with about 42 m³.
  The IFC guideline for tar distillation is 50 mg/Nm³ of volatile organics [I, p. 16], which calls
  for over 99% removal. Cold vent lines block with solid naphthalene and need heating.
- **Water.** The same guideline allows 20 µg/L of naphthalene as a monthly average [I, p. 16].
- **Health.** The US EPA links exposure to haemolytic anaemia and cataracts and classed naphthalene
  as a possible human carcinogen in the fact sheet read here [E]. Tar oils bring further hazards.
  Fire, dust and occupational limits are **not assessed**.

## Open points and next deliverable

1. A paired assay of naphthalene oil and redistilled cut, with phenols, bases and benzothiophene.
2. Reflux ratio and column pressure for the 95% cut.
3. Metered steam, power and cooling per tonne from a crystallisation plant.
4. The definition of "yield" in [P], and an operating record that confirms it.
5. Buyers' sulfur limits, which decide whether hydrotreating must be added.

**Next deliverable:** a stream table for the seven crystallisation steps with compositions from [P],
tested against a solid-liquid equilibrium for naphthalene and benzothiophene. The two form mixed
crystals, so a simple eutectic model would overstate the purity per step.

## Source register

All sources are public and used for facts only. No table, figure or text is reproduced. Patents
are cited as public disclosures, not as proof of operation or freedom to operate.

- [B] [Bilbaína de Alquitranes, Crystallization of Naphthalene](https://www.bilbaina.com/en/instalaciones/cnaftalina.html), whole page. Producer website, all rights reserved.
- [C] [IEA Clean Coal Centre, Premium carbon products and organic chemicals from coal, CCC/98](https://www.sustainable-carbon.org/wp-content/uploads/dlm_uploads/reports/coalproperties/premium-carbon-products-and-organic-chemicals-from-coal-ccc-98.pdf), pp. 19 and 34. Copyright report, free to read.
- [D] [Sulzer news, crystallisation technology for DSI](https://www.sulzer.com/en/shared/news/221027-sulzer-chemtechs-crystallization-technology-helps-drive-dsis-growth), date 27 October 2022 inferred from the URL. Vendor news, all rights reserved.
- [E] [US EPA, Naphthalene hazard summary](https://www.epa.gov/sites/default/files/2016-09/documents/naphthalene.pdf), p. 1. US government work.
- [H] [US 6,217,750 B1](https://patents.google.com/patent/US6217750B1/en), Tables 1 to 3 and Example 1, cols. 4 to 6. Patent.
- [I] [IFC/World Bank EHS Guidelines, Large Volume Inorganic Compounds Manufacturing and Coal Tar Distillation, 2007](https://www.ifc.org/content/dam/ifc/doc/2000/2007-large-vol-inorganic-compounds-coaltar-ehs-guidelines-en.pdf), pp. 16 (Tables 1 and 2) and 29. Copyright report, free to read.
- [L] [Oak Ridge National Laboratory, Pub151996](https://info.ornl.gov/sites/publications/Files/Pub151996.pdf), section 2.5, Table 7, p. 16. US government-funded report.
- [M] [CN 1003643 B](https://patents.google.com/patent/CN1003643B/en), description and comparison table of Examples 1 to 3, machine translation. Patent. Decimal points in the table are garbled online and were read by sense.
- [N] [NIST Chemistry WebBook, naphthalene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C91203&Units=SI&Mask=4), phase change data: Andon and Connett 1980 (melting), Back et al. 1996 (vaporisation). NIST standard reference data, individual values cited.
- [O] [OSTI 6773136, Influence of coal tar evaporation conditions on product quality and yields, 1976](https://www.osti.gov/biblio/6773136), abstract only.
- [P] [CN 101311150 B, Baoshan Iron and Steel](https://patents.google.com/patent/CN101311150B/en), paras. 0004, 0099, 0102, 0106, 0107 and 0126, Examples 1 and 2, machine translation. Patent.
- [S] [Sulzer, Fractional Crystallization brochure](https://rcprocess.se/wp-content/uploads/2024/02/Sulzer-Fractional-Crystallization-1.pdf), PDF p. 13, captions of the naphthalene plants. Vendor brochure, all rights reserved.
- [T] [EP 0 087 597 B1](https://patents.google.com/patent/EP0087597B1/en), p. 2, feed sulfur. Patent, in German.
- [V] [US 2,673,833](https://patents.google.com/patent/US2673833A/en), col. 17, vapour pressure of naphthalene. Patent.

**Not read for this brief:** the Ullmann and Kirk-Othmer articles named in the issue. No value from
them is used. The qualitative remark on mixed crystals comes from the maintainer's notes on the
issue. Project filings of Indian tar distillers could not be opened, so nothing is taken from them.
