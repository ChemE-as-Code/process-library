---
stage: design-brief/v1
issue: 1013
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
    document: 1013-furan.md
    issue: 1013
    author: claude
  sha256: e15e87737f4f8133b1a19064ade6b71fe3eadae8382b2fb0c9932d37f03d91cc
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product table assumes 2,000 t/a, or 250 kg/h over 8,000 h/a, with 1,000 kg of furan
          as functional unit.
      feeds:
        state: present
        evidence: Feed table gives furfural bought at 98.5% and distilled on site, 2.0 mol hydrogen per
          mol, and caesium-promoted 0.5% palladium on alumina.
      product_grade_state:
        state: present
        evidence: Product is liquid furan of at least 99%, boiling at 31.4 °C. Impurity and inhibitor
          limits are OPEN.
      route:
        state: present
        evidence: Routes takes gas-phase decarbonylation over palladium as the reference, with the liquid
          phase as main alternative.
      boundary:
        state: present
        evidence: Boundary runs from feed distillation to furan, off-gas and regeneration gas. Furfural
          and hydrogen production and THF are outside.
      assumptions:
        state: present
        evidence: Material balance assumes full furfural recycle, full furan recovery and once-through
          hydrogen. Off-gas is assumed burned on site.
      comparison:
        state: present
        evidence: Checks and Sensitivity compare 96.8% selectivity with 95 to 100% and 90% in two other
          patents, and 1,458 kg furfural per tonne with 1,426 for the liquid phase.
      target:
        state: present
        evidence: Energy and utilities asks the first process model to calculate vaporisation, distillation
          and compression duties and compare them with 11.6 GJ/t in the off-gas.
    consistency:
      confirmed: true
      evidence: Recomputed the minimum feed (1,411.5 kg/t), the whole balance (1,521.1 kg in and out),
        412.7 kg CO, the off-gas heat (11.6 GJ), 648 kg CO2, the sensitivity rows and 250 kg/h. All agree
        with the reference case. The furfural brief now offers 99.0%, which meets the 98.5% bought here.
    sources:
      confirmed: false
      evidence: 'Confirmed: [3] (389.2 h row: 290 °C, 97.1% conversion, 96.8% selectivity and by-products;
        2.0 hydrogen ratio, 98.5% furfural, regeneration, 99.42 kg/g Pd); [6] (gas phase over palladium
        in the former USSR and US, above 80%); [14] (furan losses of 2.2% and 0.4 ppm); [1], [2], [4],
        [7], [9], [10], [12], [13], [16] for the figures checked. [12] also reports 68% yield without
        hydrogen in another example, which the brief omits. [5]: 90% and 420-425 °C located; the lower
        85% is lost in the scanned text. [8] gives 1-5 million lb in each year from 2020 to 2023. Unread:
        [11] (JavaScript notice), [17] (captcha), [18] (robots.txt excludes it), the PennAKem permit (title
        only). [15]: molar masses and gas-phase formation enthalpies reproduced by running that package
        version.'
    open:
    - The brief makes the process folder wait for phase, catalyst and yield at a named operating plant,
      and would revisit the route if Memphis runs in the liquid phase. Obtain the permit or an operator
      statement, or decide to start on the gas phase without it.
    - 'Sources that could not be read: [11] AIChE abstract (page needs JavaScript), the furfural feed
      and pilot plant at Qidong; [17] PubChem (captcha) and [18] 49 CFR 172.101 (excluded by robots.txt),
      the hazard and transport classes; and the lower 85% yield in [5], illegible in the scanned text.
      Needed: a person opens these and confirms the cited values, [8] first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - One shared furfural specification with the furfural and furfuryl alcohol briefs.
    - Vapour-liquid data, column duties, hydrogen recycle and utilities.
    - Catalyst life, palladium loss and hazard review for furan and carbon monoxide.
---
# Furan by gas-phase decarbonylation of furfural

[Issue #1013](https://github.com/ChemE-as-Code/process-library/issues/1013) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model the gas-phase decarbonylation of furfural over alkali-promoted palladium on alumina.** One
tonne of furan needs about **1,458 kg of furfural** and gives about **413 kg of carbon monoxide**. The minimum set by
the reaction is 1,411 kg of furfural.

**Two gaps matter most.** The yield comes from a laboratory tube with 2 g of catalyst; for industry we found only "above
80%" [6, section 1]. And the phase used at the present US plant is unconfirmed. A Chinese research institute wrote in
2009 that advanced processes abroad, including in the US, use the gas phase over palladium [6, section 1]. That supports
our choice, but it is second-hand and names no plant.

Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line. **ASSUMED**
marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Furan, C₄H₄O, CAS 110-00-9, a liquid that boils at 31.4 °C | [1, p. 1] |
| Grade | At least 99% furan | Purity of the commercial product [1, p. 1]. Limits for water, furfural, CO and peroxide inhibitor are **OPEN** |
| Use | Intermediate for tetrahydrofuran (THF), pyrrole and thiophene | [1, p. 1] |
| **Functional unit** | **1,000 kg of furan at the plant gate** | Counted as pure furan. Impurities in the 99% grade are left out (**ASSUMED**) |
| Capacity | 2,000 t/a, or 250 kg/h over 8,000 h/a | **ASSUMED**, near the top of the US volume band below |

**It is sold, not only used on site.** PennAKem in Memphis, Tennessee reported for 2025 that it produces furan, sells or
distributes it, and also uses it as a reactant [2].

## Routes and demonstrated scale

| Route | Conditions and yield | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Furfural, gas phase, palladium or platinum** | 270–330 °C, with hydrogen. Furan selectivity 92.5–98.7% over 1,128 h [3, Table 4, cols. 9–10] | Industrial use in the former USSR and the US, reported second-hand in 2009 without plant or tonnage [6, section 1]. Laboratory in the patents. A 50,000 t/a plant is a possible but unconfirmed case, see below | **Reference** |
| Furfural, liquid phase, palladium with a mild base | About 215 °C and 67 psig (4.6 bar gauge) [4, 3:73–4:1]. About 99% yield or better [4, 4:31–33] | Laboratory in the patents. Commercial use **OPEN** | Main alternative |
| Furfural and steam over zinc–iron or zinc–manganese chromite | 420–425 °C. 85–90% of the furfural fed becomes furan [5, p. 2, left 15–36 and right 3–32] | Described in 2009 as the process then used in China, without tonnage [6, section 1] | Not selected: lower yield, chromium waste and wastewater [6, section 1] |
| Butadiene, partial oxidation | Molybdenum–bismuth catalyst named [7, p. 13 of the PDF] | **OPEN**. We found no plant | Not selected |

### What is known about commercial scale

- **United States, past.** Production was 10–50 million lb/a from 1986 to 1998 [1, p. 1], or 4,500–22,700 t/a
  (*calculated*). The same page says commercial production uses palladium on charcoal. It does not give the phase.
- **Phase used abroad, as seen from China in 2009.** The Institute of Coal Chemistry states that advanced processes
  abroad, naming the former USSR and the US, all decarbonylate furfural in the gas phase over palladium. It says the
  catalyst can be regenerated and the yield is above 80% [6, section 1]. **Limits:** the statement is second-hand, comes
  from a page offering the institute's own process, and names no plant or tonnage. It does not confirm what the Memphis
  plant does today.
- **United States, now.** Production plus imports was 1–5 million lb in each year from 2020 to 2023 [8], or 450–2,270 t
  (*calculated*). PennAKem is the only site named as a manufacturer. Its own volume is withheld, and the data set does
  not report the route.
- **China, new.** Covation Biomaterials has a first phase of 50,000 t/a for bio-based THF and its polymer in Qidong
  [9]. The first on-specification commercial batches were made in August 2026 [10]. The process starts from furfural and
  has two main catalytic steps, tested in a 100 kg/h pilot plant [11]. Decarbonylation to furan followed by
  hydrogenation would fit, but the sources **do not name furan**. This is our inference, not evidence of scale.

### Why the gas phase

- **Reported industrial use.** It is the only palladium route for which we found a statement of industrial use that names
  the phase [6, section 1], with the limits given above.
- **Matched data.** One published run gives temperature, conversion and a full product split for each sample
  [3, Table 4, cols. 9–10].
- **Regeneration in place.** Carbon is burned off inside the reactor [3, 10:33–43; 12, 5:25–40].
- **Continuous operation** in a fixed bed, with no slurry to filter.

**The liquid phase is a serious competitor.** It needs about 2% less furfural, uses no hydrogen, and gives nearly pure
CO [4, 3:16–18; 13, 3:70–4:2]. Its weak point is the catalyst: a batch lasted about 60 h before the rate fell to 10%
[4, 4:15–18 and 4:33–35]. A slurry must then be pumped out and its palladium recovered. The 2009 statement [6, section 1]
points to the gas phase in the US. If the Memphis plant's permit or operator shows that it runs in the liquid phase
instead, **revisit this choice**.

## Feed

| Feed | Specification | Basis |
| --- | --- | --- |
| Furfural | 98.5% as bought, then distilled on site | The patent used furfural of this purity, freshly distilled with little contact with air [3, 6:50–53] |
| Hydrogen | 2.0 mol per mol of furfural | Reference run [3, 9:38–40]. [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) could supply it; CO and sulfur limits are **OPEN** |
| Catalyst | 0.5% palladium on gamma-alumina, 3 mm pellets, treated with caesium carbonate | [3, 6:46–47 and 7:50–61] |

**Furfural is an upstream gap.** No process in the library makes it. It is bought in at the boundary until
[#1014](https://github.com/ChemE-as-Code/process-library/issues/1014) provides one. Agree one furfural specification with
the [furfuryl alcohol brief](../processes/1603-furfuryl-alcohol.md), which uses the same feed.

**Hydrogen is a co-feed, not a reactant.** It extends catalyst life. In one test without it, the catalyst made almost no
furan [12, 6:14–19]. Too much is also harmful: at 11 mol per mol, much THF formed and the furan yield was only about 70%
[12, 3:60–66].

## Boundary and process chain

**In:** furfural, hydrogen, catalyst, nitrogen and air for regeneration, heat, cooling and power.
**Out:** furan, off-gas, furfuryl alcohol and heavy residue, small light by-products, regeneration gas, spent catalyst.
**Outside:** furfural and hydrogen production, hydrogenation to THF, palladium refining, packing and transport.

| Step | What happens | Reference value |
| --- | --- | --- |
| Feed distillation | Removes acids and heavy oxidation products | Losses and duty **OPEN** |
| Vaporisation | Furfural evaporates and mixes with hydrogen | Furfural must be heated to about 180 °C [3, 3:64–66] |
| Reaction | Fixed bed | 290 °C at the reference point. About 3 psig (0.2 bar gauge) [3, 9:33–38] |
| Compression and cooling | Part of the furan condenses with the leftover furfural | 15 bar absolute and 50 °C, from a process model [14, 7:44–47] |
| Absorption | Liquid furfural washes the remaining furan out of the gas | 100 kmol/h of furfural for 98 kmol/h of furan [14, 7:33–34 and 7:47–50] |
| Distillation | Furan goes overhead; furfural returns to the reactor | [14, 5:35–57]. Pressure, stages and duty **OPEN** |
| CO removal | Hydrogen strips dissolved CO, if the furan goes to hydrogenation | [14, 6:29–49]. Not needed for merchant furan (**ASSUMED**) |
| Regeneration | Air in nitrogen burns off carbon, then hydrogen reduces the palladium | 350 °C for 23 h, then 250 °C for 67 h [3, 10:33–39] |

**Recovery decides the flowsheet.** Furan boils at 31 °C and leaves the reactor diluted with CO and hydrogen. In the
process model, compression to 40 bar with cooling to 10 °C still lost 2.2% of the furan [14, 7:31–40]. Washing with
furfural at 15 bar cut the loss to 0.4 ppm [14, 7:44–8:3]. The wash needs about as much furfural as the plant feeds
anyway, so fresh feed can do this job (*our observation*).

That model has only 18 kmol/h of hydrogen for 98 kmol/h of CO, about a tenth of the reference case. More hydrogen
dilutes the gas, so compression and washing must be recalculated for our case.

## Stoichiometry

| Reaction | Role |
| --- | --- |
| C₅H₄O₂ → C₄H₄O + CO | Main reaction |
| C₄H₄O + 2 H₂ → C₄H₈O | THF from furan |
| C₅H₄O₂ + H₂ → C₅H₆O₂ | Furfuryl alcohol |
| C₅H₄O₂ + 2 H₂ → C₅H₆O + H₂O | 2-Methylfuran |

Molar masses in g/mol [15]: furfural 96.084, furan 68.074, CO 28.010, hydrogen 2.016, THF 72.106, furfuryl alcohol
98.100, 2-methylfuran 82.101, water 18.015.

- Mass check: 68.074 + 28.010 = 96.084.
- Least furfural: 1,000 × 96.084 / 68.074 = **1,411.5 kg/t**.
- CO at that yield: 1,000 × 28.010 / 68.074 = **411.5 kg/t**.

**The reaction needs almost no heat.** With gas-phase formation enthalpies of −150.2 kJ/mol for furfural, −27.8 for
furan and −110.5 for CO [15], the reaction takes up −27.8 − 110.5 + 150.2 = **+12 kJ/mol**. That is about 0.17 GJ per
tonne of furan. Published values for furan differ by several kJ/mol, so this is a screening figure. Side
hydrogenations release heat. Vaporising and heating the feed will need more energy than the reaction itself.

## Material balance

### Reference point

We use the sample at 389.2 h and 290 °C [3, Table 4, cols. 9–10], from the middle of the catalyst cycle:

| Quantity | Value |
| --- | ---: |
| Furfural converted per pass | 97.1% |
| Selectivity to furan | 96.8% |
| Selectivity to furfuryl alcohol | 2.1% |
| Selectivity to THF | 0.3% |
| Selectivity to 2-methylfuran | 0.2% |
| Selectivity to other products | 0.6% |

The selectivities add up to 100.0%. We read them as moles per mole of furfural converted, which the patent states for
furan [3, 7:20–22].

### Steps

1. Furan made: 1,000 / 68.074 = 14.690 kmol.
2. Furfural converted: 14.690 / 0.968 = 15.176 kmol, or **1,458.1 kg**.
3. Furfural to the reactor: 1,458.1 / 0.971 = 1,501.7 kg, so 43.5 kg returns unconverted.
4. CO: 15.176 × (0.968 + 0.003) = 14.735 kmol, or **412.7 kg**. THF counts because it forms from furan.
5. Hydrogen fed: 2.0 × 15.176 / 0.971 = 31.26 kmol, or 63.0 kg.
6. Hydrogen used: 15.176 × (2 × 0.003 + 0.021 + 2 × 0.002) = 0.47 kmol, or 0.95 kg.

### Whole process

| In | kg/t furan | Out | kg/t furan |
| --- | ---: | --- | ---: |
| Furfural | 1,458.1 | **Furan** | **1,000.0** |
| Hydrogen | 63.0 | Carbon monoxide | 412.7 |
| | | Hydrogen in off-gas | 62.1 |
| | | Furfuryl alcohol | 31.3 |
| | | Other products, counted as furfural | 8.7 |
| | | THF | 3.3 |
| | | 2-Methylfuran | 2.5 |
| | | Water | 0.5 |
| **Total** | **1,521.1** | **Total** | **1,521.1** |

The balance **closes by construction**, because the other products take the mass of the furfural they came from.

**ASSUMED simplifications:** all unconverted furfural returns to the reactor, all furan is recovered, and hydrogen passes
through once. Bought furfural at 98.5% purity would be 1,458.1 / 0.985 = 1,480 kg, with 22 kg of impurities to dispose
of. Carbon on the catalyst is not counted.

### Checks

- **Same run, another way.** From the patent's own feed rate, conversions and selectivities up to 389 h, we calculate
  28.9 kg of furan per gram of palladium. The patent reports 27.86 [3, Table 4], so they agree within 4%. This uses a
  furfural density of 1.16 g/mL (**ASSUMED**) and straight lines between samples.
- **Other gas-phase work.** Quaker Oats reports 95–100% yield with 1 mol of hydrogen per mol at 300 °C
  [12, 3:47–58]. BASF reports a mean selectivity of 90% on platinum [16, 4:20–22], rising to 95% with caesium
  [16, 4:38–39]. Our 96.8% is inside this range but near its upper end.
- **Industrial yield: a lower bound only.** Advanced processes abroad are said to give a yield "above 80%"
  [6, section 1], against our laboratory selectivity of 96.8%. The two do not conflict, but **industrial yield may be
  lower than ours**. A yield of exactly 80% would need 1,411.5 / 0.80 = 1,764 kg of furfural per tonne, so the statement
  only says that demand is below that. The page does not say whether the yield counts recycled furfural.
- **Another bound, not a value.** Another Quaker example gives conversion only as "more than 99%" [12, 4:26–29]. We do not
  use it as an input.

### Sensitivity

Each row changes one input. Selectivity rows use 1,411.5 kg divided by the selectivity.

| Case | Furfural, kg/t furan |
| --- | ---: |
| **Reference: 96.8% selectivity** | **1,458** |
| 92.5%, the lowest in the run [3, Table 4, at 169 h] | 1,526 |
| 98.7%, the highest in the run [3, Table 4, at 842.5 h] | 1,430 |
| 90%, platinum catalyst [16, 4:20–22] | 1,568 |
| 2.2% of the furan lost in the off-gas [14, 7:39–40] | 1,491 |
| Liquid phase, 99% yield [4, 4:31–33] | 1,426 |
| Chromite route, 85–90% yield without recycle [5, p. 2, right 15–18] | 1,568–1,661 |

Selectivity moves the result more than recovery does. Conversion hardly matters as long as leftover furfural is recycled.

## Off-gas

**Reference fate: burned as fuel on site (ASSUMED).** Shell's patent lists recycling, fuel use or another reaction such
as water–gas shift as options [14, 5:29–34]. The Chinese institute also names fuel gas as a use
of the tail gas [6, section 3]. What a real plant does is **OPEN**. Venting is not proposed, because the gas is toxic
and flammable.

| Per tonne of furan | 2 mol H₂ per mol (reference) | 1 mol H₂ per mol |
| --- | ---: | ---: |
| Carbon monoxide | 14.7 kmol | 14.7 kmol |
| Hydrogen | 30.8 kmol | 15.2 kmol |
| Heating value (lower) | 11.6 GJ | 7.8 GJ |
| of which from bought hydrogen | 7.4 GJ | 3.7 GJ |
| CO₂ when burned | 648 kg | 648 kg |

*Calculated* with 283.0 MJ/kmol for CO and 241.8 MJ/kmol for hydrogen, from formation enthalpies [15].

- **Hydrogen is the cost to cut.** At the reference ratio, 98% of it leaves unused. Quaker Oats prefers about 1 mol per
  mol [12, 2:5–8]. Catalyst life at that ratio with the caesium catalyst is **OPEN**.
- **Recycling the gas** would save hydrogen, but CO would build up and need a purge or separation. **OPEN**.
- **The carbon is biogenic** if the furfural comes from crop residues. Report this CO₂ separately from fossil CO₂.
- **Allocation.** Furan is the only main product. Treat the fuel gas as the [system model](../system-model.md) requires.

## Catalyst

The run made 75.6 kg of furan per gram of palladium before regeneration, while the temperature was raised in steps to
330 °C. After one regeneration the total reached 99.4 kg [3, Tables 4 and 5, col. 10].

If the catalyst were replaced at that point, one tonne of furan would use 1,000 / 99.42 = **10 g of palladium**, held in
about 2 kg of catalyst (*calculated*). This is an illustration only. The run used 2 g of catalyst and distilled feed.
The number of regenerations in a plant, and the palladium lost in refining, are **OPEN**.

## Energy and utilities

**OPEN.** No source we read gives steam, power, cooling or fuel per tonne of furan. The heat of reaction is small, so
the likely main users are feed vaporisation, furfural distillation and off-gas compression. The first process model
should calculate all three, and compare them with the 11.6 GJ/t in the off-gas.

## Library interfaces

This brief changes none of these files.

| Interface | Relation |
| --- | --- |
| [#1014 Furfural](https://github.com/ChemE-as-Code/process-library/issues/1014) | Supplies the main feed; not modelled yet |
| [`thf-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/thf-1) | Makes THF from bought 1,4-butanediol. It lists furan hydrogenation as a route it did not design. **No overlap** |
| Furan to THF | Outside this boundary. One tonne of THF would need at least 944 kg of furan (68.074 / 72.106), *calculated* |
| `hydrogen-1` | Possible hydrogen supply |
| [Thiophene brief](1683-thiophene.md) | Did not choose the route from furan |
| [Furfuryl alcohol brief](../processes/1603-furfuryl-alcohol.md) | Same feed. Our 31 kg/t of furfuryl alcohol is a by-product with no assumed credit |

## Hazards and emissions

- **Fire.** Furan is an extremely flammable liquid and vapour [17] and ships as UN 2389, packing group I [18]. It can
  form explosive peroxides when no inhibitor is present [1, p. 1].
- **Health.** The EU classes it as a substance that may cause cancer and is suspected of causing genetic defects [17]. The US National
  Toxicology Program lists it as reasonably anticipated to be a human carcinogen [1, p. 1]. Design for closed handling.
- **Carbon monoxide.** About 413 kg per tonne of furan passes through compressors and a scrubber. Leak detection and
  ventilation are **not assessed**.
- **Regeneration.** Burning carbon off can overheat the bed; Quaker Oats kept it below 500 °C [12, 5:27–34]. Hydrogen and
  air must be kept apart by a nitrogen purge.
- **Reported furan releases to air** at PennAKem [2]:

| Year | Fugitive, lb | Stack, lb | Total, t (*calculated*) |
| --- | ---: | ---: | ---: |
| 2023 | 2,433 | 16,371 | 8.5 |
| 2024 | 1,177 | 25,600 | 12.1 |
| 2025 | 3,457 | 26,856 | 13.7 |

These cover the whole site, including furan used there as a reactant. The site's output is withheld, so **no emission
per tonne can be derived**. They do show that vent losses are a real design issue.

## Open points

1. Confirmation of phase, catalyst and yield at a named operating plant. Source [6] reports the gas phase over palladium
   for the US, but second-hand, in 2009 and without a plant. PennAKem's air permit
   ([no. 00274-01TV](https://permitsearch.epa.gov/oms-permit-hub/permit/18670367-1cbc-ef11-b8e8-001dd8001877)) is the
   best lead for Memphis. We could not open its text.
2. Whether the Qidong plant makes furan as an intermediate.
3. Steam, power, cooling and fuel per tonne.
4. Lowest hydrogen ratio that keeps the catalyst alive, and whether the off-gas is recycled.
5. Catalyst life, regenerations and palladium loss with commercial furfural.
6. Furan sales specification, inhibitor and storage conditions.
7. Vapour–liquid data for furan, furfural, CO and hydrogen, needed for the absorber and column.

**Priority: keep P3.** The product is sold and the material balance can be modelled now. Start a process folder once
point 1 is answered and #1014 has fixed the furfural specification.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied. US patent
text is typically free of copyright, according to the US patent office (USPTO).

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | US National Toxicology Program, [Report on Carcinogens, 15th edition: Furan](https://ntp.niehs.nih.gov/sites/default/files/ntp/roc/content/profiles/furan.pdf). PDF page numbers | Product, purity, uses, past US volume, hazards | US government publication |
| 2 | US EPA, Toxics Release Inventory, PennAKem LLC, facility 38108QCHMC3324C: [furan reports](https://data.epa.gov/efservice/tri_reporting_form/tri_facility_id/38108QCHMC3324C/tri_chem_id/0000110009/JSON), releases for [2023](https://data.epa.gov/efservice/tri_release_qty/doc_ctrl_num/1323222350302/JSON), [2024](https://data.epa.gov/efservice/tri_release_qty/doc_ctrl_num/1324223182799/JSON) and [2025](https://data.epa.gov/efservice/tri_release_qty/doc_ctrl_num/1325223896162/JSON), [activity in 2025](https://data.epa.gov/efservice/tri_chem_activity/doc_ctrl_num/1325223896162/JSON) | Named producer, sale, air releases | US government data |
| 3 | Li and Ozer, DuPont, [US 8,404,871 B2](https://patents.google.com/patent/US8404871B2/en), Vapor-phase decarbonylation process, 26 March 2013 | Reference reaction, catalyst, regeneration | US patent text |
| 4 | Dunlop and Huffman, Quaker Oats, [US 3,257,417](https://patents.google.com/patent/US3257417A/en), Process for producing furan by decarbonylating furfural, June 1966 | Liquid phase | US patent text |
| 5 | Whitman, [US 2,374,149](https://patents.google.com/patent/US2374149A/en), Method of preparing furan, April 1945. Page, column side and line | Chromite route | US patent text |
| 6 | Institute of Coal Chemistry, Chinese Academy of Sciences, [Furfural to furan and THF](http://www.sxicc.cas.cn/kycg/cgzh/huagong/200908/t20090811_2363480.html), 11 August 2009, in Chinese | Chinese practice in 2009; second-hand statement on gas-phase palladium processes in the former USSR and the US, with catalyst regeneration and yield above 80% (section 1); tail gas as fuel (section 3) | All rights reserved, facts only |
| 7 | US National Toxicology Program, [Technical Report 402](https://ntp.niehs.nih.gov/sites/default/files/ntp/htdocs/lt_rpts/tr402.pdf), Toxicology and Carcinogenesis Studies of Furan | Butadiene route | US government publication |
| 8 | US EPA, [2024 Chemical Data Reporting, public data](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), CAS 110-00-9, nationally aggregated volume and site tables | Present US volume, named site | US government data |
| 9 | Covation Biomaterials, [First commercial plant for bioTHF and bioPTMEG reaches mechanical completion](https://www.prnewswire.com/news-releases/covation-biomaterials-first-commercial-plant-for-biothf-and-bioptmeg-reaches-mechanical-completion-xatryxbrand-unveiled-for-new-non-food-bioptmeg-302747124.html), 20 April 2026 | Capacity in Qidong | Company copyright, facts only |
| 10 | Covation Biomaterials, [Xatryx mass production on spec](https://www.prnewswire.com/news-releases/covationbios-xatryx-mass-production-on-spec-to-debut-first-nonfood-biobased-athletic-insole-at-nw-materials-show-in-the-us-302867464.html), 2 September 2026 | Start of production | Company copyright, facts only |
| 11 | AIChE Annual Meeting 2026, paper 44b, [Process Development, Scale-up, and Commercialization of a Sustainable BioTHF Process](https://aiche.confex.com/aiche/2026/meetingapp.cgi/Paper/733260). Abstract only | Furfural feed, two catalytic steps, pilot plant | No open licence found, facts only |
| 12 | Manly and O'Halloran, Quaker Oats, [US 3,223,714](https://patents.google.com/patent/US3223714A/en), Process of producing furan, 14 December 1965 | Hydrogen ratio, yield, regeneration | US patent text |
| 13 | Copelin and Garnett, DuPont, [US 3,007,941](https://patents.google.com/patent/US3007941A/en), Decarbonylation of furfural, 7 November 1961 | Liquid phase, CO purity | US patent text |
| 14 | Wadman and Lange, Shell, [US 9,914,715 B2](https://patents.google.com/patent/US9914715B2/en), Process for the production of furan and its derivatives, 13 March 2018. Its examples are process models, not plant data | Furan recovery, off-gas uses | US patent text |
| 15 | `chemicals` 1.5.2, [Python package](https://github.com/CalebBell/chemicals), Caleb Bell and contributors. `MW`; `Hfg` with method `WEBBOOK` (NIST) for the reaction, `ATCT_G` (Active Thermochemical Tables) for the fuel gas. Underlying works not read here | Molar masses, formation enthalpies | Package under MIT |
| 16 | Wambach, Irgang and Fischer, BASF, [US 4,780,552](https://patents.google.com/patent/US4780552A/en), Preparation of furan by decarbonylation of furfural, 25 October 1988 | Platinum catalyst | US patent text |
| 17 | Regulation (EC) No 1272/2008, entry for furan, read through [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/8029#section=GHS-Classification) | Hazard classes | EU law, reuse under Decision 2011/833/EU |
| 18 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table | Transport class | US regulation |

**Set aside, no values used:**

- [Furan platform chemicals beyond fuels and plastics](https://doi.org/10.1039/d1gc02402g), *Green Chemistry* 23,
  7458–7487, 2021, named in the issue. It is under the publisher's terms and was not read.
- Ullmann's *Furan and Derivatives* and *Furfural and Derivatives*, and Kirk-Othmer's *Furan Derivatives*. Discovery
  pointers only, not read.
