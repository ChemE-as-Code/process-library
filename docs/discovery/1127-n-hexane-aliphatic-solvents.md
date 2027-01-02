---
stage: design-brief/v1
issue: 1127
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
    document: 1127-n-hexane-aliphatic-solvents.md
    issue: 1127
    author: claude
  sha256: 6d9279032033fd591211e0e6dfeb6ff47095753d1f0782d062582af3068e6552
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product decision sets 1 t of extraction-grade hexane at the plant gate before storage.
          Plants of 5,000 to 28,000 t/a are cited as evidence of scale.
      feeds:
        state: present
        evidence: Screening balance uses 2,071 kg raffinate per tonne with 23.4 wt% n-hexane and 7.2 wt%
          benzene, plus 10.8 kg hydrogen reacted.
      product_grade_state:
        state: present
        evidence: Product decision defines a C6 isomer mixture boiling at 64-70 °C with at most 5 mg/kg
          sulfur and 0.05 vol% benzene; the calculated product holds 45.4 wt% n-hexane.
      route:
        state: present
        evidence: Route decision selects raffinate fractionation followed by benzene hydrogenation over
          straight-run feed, sulfolane extraction and an isomerisation side product.
      boundary:
        state: present
        evidence: Boundary and operations holds two columns, guard beds, trickle-bed hydrogenation, separator,
          stripper and rundown inside. Distillation, hydrotreating, reforming, aromatics extraction and
          hydrogen production are outside.
      assumptions:
        state: present
        evidence: 'Marked: 20 minimum stages, the 30% and 95% overhead splits, benzene following n-hexane,
          full conversion, reflux ratios and pump efficiency. A sensitivity table varies the main three.'
      comparison:
        state: present
        evidence: Screening balance sets the product beside a commercial grade (45.4 against 46 wt% n-hexane,
          21.9 against 20 wt% naphthenes). Energy compares 0.71-1.17 with 1.50-2.07 kWh/kg from a patent
          design case.
      target:
        state: present
        evidence: Recommendation and missing evidence calls for a block flow diagram of the selected route.
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: feed 2,071 kg and the three cuts, the Fenske splits
        of both columns, 10.8 kg hydrogen, 150.5 kg cyclohexane, bubble and dew points of 68.1 and 69.3
        °C, the 26.7 Nm³/m³ hydrogen check, 367 MJ/t and about 170 K adiabatic rise, 2.07, 1.50, 0.39
        and 0.28 kWh/kg, and the 705-1,172 kWh/t estimate. Library values match: 0.56 wt% C6 paraffins
        in the reformate non-aromatics, the open LCI inputs and the four solvent make-ups.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [C] production only at Chennai, 25 thousand t/a; [I] 28,000 t/a since 2001,
        20,000 t/a since 2012, straight-run or hydrotreater side stream, 2-3 wt% benzene; [J] 64-70 °C,
        5 mg/kg sulfur, 0.05% benzene; [K] 5,000 t/a; [S] 46% n-hexane, 20% naphthenes, 333 kJ/kg, 2.2
        kJ/(kg K). [T] was used for the recalculation. Unreachable: patents [B], [G], [H] and [X], HTTP
        429; [E], excluded by robots.txt; [P], not fetched because its address contains a space. No mismatch
        found.'
    open:
    - 'Sources not read: [H] (HTTP 429), which carries the raffinate analysis, reactor conditions and
      the matched run; [B] (HTTP 429), the column duties; [G] (HTTP 429), the cut points and the azeotrope
      argument for fractionating first; [X] (HTTP 429), the high-purity variant; [E] (excluded by robots.txt),
      the EU boiling range; [P] (address not fetched), one sales specification. Needed: a check of these
      passages, [H] first.'
    - 'The technology leaflet [I] is marked proprietary and the brief asks for its use to be confirmed.
      It carries two plant capacities, start years and the usual benzene content. Needed: a person''s
      decision to keep these facts or replace the source.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A feed assay from a named plant, and straight-run naphtha from refinery-distillation-1 as later
      library feed.
    - Reactor heat removal at 14 wt% benzene, catalyst life and the vapour-liquid equilibrium of benzene
      in the C6 mixture.
    - Cut prices for allocation, and the basis of the steam figure in the open LCI activity.
---
# n-Hexane and aliphatic solvents — extraction-grade hexane from aromatics-extraction raffinate

[Issue #1127](https://github.com/ChemE-as-Code/process-library/issues/1127) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

Discovery brief only. No process ID is reserved. Letters in square brackets point to the
[source register](#source-register). *Calculated* values are our arithmetic from the printed
inputs, **ASSUMED** values are our choices and **OPEN** means no usable source was found.

## Product decision

**Functional unit: 1 t of extraction-grade hexane at the plant gate, before storage and loading.**
This is a mixture of C6 isomers, not pure n-hexane.

| Property | Extraction-grade hexane (selected) | Source |
| --- | --- | --- |
| Boiling range | 64–70 °C in EU food law; 95 vol% within 64–70 °C in the JECFA specification and in one refiner's sales specification | [E]; [J], [P] |
| n-Hexane content | No limit in [E], [J] or [P]. Typical 46 wt% in one commercial grade; above 40 wt% in a patent | [S], [B, Table 6] |
| Sulfur | At most 5 mg/kg; typically below 0.5 mg/kg in the commercial grade | [J], [P]; [S] |
| Benzene | At most 0.05 vol%; typically below 3 mg/kg in the commercial grade | [J], [P]; [S] |

EU law describes the product as essentially acyclic C6 hydrocarbons [E], yet the commercial grade
holds 20 wt% naphthenes [S]. How much a buyer accepts is **OPEN**.

**High-purity n-hexane is a different product.** Methylcyclopentane boils so close to n-hexane that
ordinary distillation does not remove it well. A patent uses extractive distillation with a solvent
for that step [X, Examples 1–10]. Its specification and plant data are **OPEN**. Other cuts, such as
heptane and the wider special-boiling-point spirits, are possible later variants.

## Route decision

| Option | Assessment |
| --- | --- |
| **Raffinate → fractionation → benzene hydrogenation** | **Selected.** The feed has already been hydrotreated for the reformer. A patent application from an operator gives a full raffinate analysis and a matched hydrogenation run [H], and the operator reports two plants [I] |
| Straight-run light naphtha → hydrotreating → fractionation → hydrogenation | Main variant. The licensor accepts a straight-run cut or a side stream of a naphtha hydrotreater [I]. It needs sulfur removal first, because [H, ¶33] wants less than 50 ppm sulfur and preferably less than 1 ppm. No full feed analysis was found |
| Fractionation → sulfolane extraction of benzene | Needs no hydrogen but circulates much solvent: 1,140 + 480 t/d for a 150 t/d cut [G, cols. 20–21, Example 1] |
| Side product of light naphtha isomerisation | Low benzene and sulfur [B, Table 6], but tied to the [isomerisation unit](1633-light-naphtha-isomerisation.md). Used here only for column duties |

**Fractionate first, then hydrogenate.** Three reasons:

- Toluene leaves with the heavy cut and uses no hydrogen. Hydrogenating the whole feed below would
  take 20.4 kg H₂ per tonne of product instead of 10.8 kg (*calculated*).
- Benzene cannot simply be distilled out. Patent [G, col. 20] reports that an azeotrope concentrates
  aromatics in the 63–69 °C cut: extraction before fractionation left 150–400 ppm.
- Our estimate agrees. At 342 K, dilute benzene has a volatility of 1.04 relative to n-hexane, and
  0.98 at 10 mol% (*calculated*, [T]). It therefore follows n-hexane.

The drawback is that cyclohexane formed from benzene stays in the product.

### Evidence of scale

| Plant | Figure | Limits of the evidence |
| --- | --- | --- |
| IndianOil, Gujarat refinery, India | 28,000 t/a, hydrogenation, running since 2001 [I] | Capacity stated by the licensor, not output |
| HMEL, Bhatinda refinery, India | 20,000 t/a, hydrogenation, running since 2012 [I] | As above |
| CPCL, Chennai, India | 25,000 t/a [C] | Described only as a naphtha cut that is extracted and purified; hydrogenation not mentioned |
| BPCL, Kochi refinery, India | 5,000 t/a, from a special naphtha cut [K] | News report from the launch; hydrogenation not mentioned |

**The company's own documents disagree.** The archived product page says that its food-grade hexane is made
only at Chennai [C], while the undated leaflet calls the Gujarat unit running [I]. The page may be out of date,
or may cover only one grade. Whether the Gujarat unit runs today is therefore **OPEN**. The feed of
the two hydrogenation plants, raffinate or straight-run, is also **OPEN**.

## Boundary and operations

**In:** raffinate, hydrogen, steam, power, cooling, catalyst and guard beds.
**Out:** hexane, light cut, heavy cut, off-gas, spent catalyst and adsorbent.
**Outside:** crude distillation, naphtha hydrotreating, reforming, aromatics extraction, hydrogen
production and use of the by-product cuts.

1. **Lights column.** Takes dimethylbutane and part of the methylpentanes overhead. The cut point
   is 63 °C in [G, col. 20, Example 1].
2. **Hexane column.** Takes the hexane cut overhead, at 63–69 °C in the same example. Heptanes and
   toluene leave at the bottom. Column pressures are **OPEN**.
3. **Guard beds.** Sulfur adsorbent if the feed exceeds 5 ppm S, chloride adsorbent above 1 ppm Cl and a
   molecular sieve dryer above 1 ppm water [H, ¶36–37].
4. **Hydrogenation.** Trickle bed with nickel on alumina at 70–180 °C, preferably 80–150 °C, and
   10–30 bar [H, ¶34–36]. The matched run used 95 °C at the inlet, 18 kg/cm² gauge and a space velocity
   of 1.3 h⁻¹ [H, ¶48].
5. **Separator.** Removes excess hydrogen. The application uses little excess and no gas recycle [H, ¶36].
6. **Stripper.** Removes dissolved gas, as in the polishing unit of [B, col. 10]. Its duty is **OPEN**.
7. **Cooling and rundown** to nitrogen-blanketed storage (**ASSUMED**).

Reaction: C₆H₆ + 3 H₂ → C₆H₁₂.

## Screening balance per tonne of hexane

**Feed:** the raffinate of [H, ¶39], which sums to 100.0 wt%. Its 7.2 wt% benzene is slightly above the
4–7 wt% that the same document calls usual for raffinate [H, ¶28]. "Methyl hexane" is treated as
2-methylhexane (**ASSUMED**). The feed has no C5 and no olefins, so real light ends are missing here.

**Splits (calculated from ASSUMED column specifications).** Each column has 20 minimum stages. The lights column
sends 30% of the 3-methylpentane overhead and the hexane column sends 95% of the n-hexane overhead.
The Fenske equation gives the other splits, with constant relative volatilities at 340 K and 348 K
from vapour pressures [T]. Benzene is given the same split as n-hexane (**ASSUMED**), for the reason above.

| kg per t of product | Feed | Light cut | Hexane cut | Heavy cut | Product |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2,3-Dimethylbutane | 84.9 | 77.4 | 7.5 | 0.0 | 7.5 |
| 2-Methylpentane | 387.3 | 285.1 | 102.2 | 0.0 | 102.2 |
| 3-Methylpentane | 310.7 | 93.2 | 217.0 | 0.4 | 217.0 |
| **n-Hexane** | **484.6** | **6.7** | **454.1** | **23.9** | **454.1** |
| Methylcyclopentane | 93.2 | 0.2 | 68.7 | 24.3 | 68.7 |
| Benzene | 149.1 | 2.1 | 139.7 | 7.4 | 0.0 |
| Cyclohexane | 0.0 | 0.0 | 0.0 | 0.0 | 150.5 |
| Methylhexane | 273.4 | 0.0 | 0.0 | 273.4 | 0.0 |
| n-Heptane | 153.3 | 0.0 | 0.0 | 153.3 | 0.0 |
| Toluene | 134.6 | 0.0 | 0.0 | 134.6 | 0.0 |
| **Total** | **2,071.0** | **464.6** | **989.2** | **617.3** | **1,000.0** |

- **Fractionation:** 2,071.0 − 464.6 − 989.2 − 617.3 = −0.1 kg, from rounding. For n-hexane,
  484.6 − 6.7 − 454.1 − 23.9 = −0.1 kg. Both close by construction, so they do not
  confirm the splits. Losses are **OPEN**.
- **Hydrogenation:** 989.2 kg cut + 10.8 kg H₂ = 1,000.0 kg product, with complete conversion of
  benzene (**ASSUMED**).
- **Product check:** 45.4 wt% n-hexane and 21.9 wt% naphthenes, close to the 46 and 20 wt% in [S]. The
  calculated bubble and dew points at 101.325 kPa are 68.1 and 69.3 °C (ideal mixture, [T]), inside 64–70 °C.

### Hydrogen

Molar masses [T]: benzene 78.112, C₆H₁₂ 84.159, H₂ 2.016.

- **Base case:** 139.7 / 78.112 × 3 × 2.016 = **10.8 kg H₂ per tonne**. With the 7% excess found below,
  the feed is 11.6 kg and 0.8 kg leaves as off-gas. The purity of the hydrogen is **OPEN**.
- **Check against the matched run** [H, ¶48–49]. The cut held 4.02 wt% benzene and 1.85 wt% olefins (treated as C₆H₁₂). Per kg of cut:
  40.2 / 78.112 × 3 + 18.5 / 84.159 = 1.764 mol H₂. At an **ASSUMED** 675 kg/m³ this is
  1.764 × 675 × 22.414 / 1,000 = 26.7 Nm³/m³. The run fed 28.5 Nm³/m³, a 7% excess. The hydrogen
  figures of the application are therefore consistent.
- **Its product analysis is less consistent.** Cyclohexane should rise from 0.29 to about 4.6 wt%, but
  3.54 wt% is reported. Do not fit a reactor model to this table.
- **Sulfur:** 5 mg/kg in the cut is 5 g S per tonne. Its hydrogen demand is negligible, but it matters for the nickel catalyst.

| Case | Feed, kg/t | Benzene in hexane cut, wt% | n-Hexane in product, wt% | H₂ reacted, kg/t |
| --- | ---: | ---: | ---: | ---: |
| **Base** | **2,071** | **14.1** | **45.4** | **10.8** |
| Only 50% of the benzene goes overhead in the hexane column | 2,230 | 8.0 | 48.9 | 6.1 |
| Lights column takes 10% of the 3-methylpentane, not 30% | 1,717 | 11.8 | 38.0 | 9.1 |
| Benzene in the feed cut from 7.2 to 1.0 parts, other components unchanged | 2,232 | 2.2 | 52.2 | 1.7 |

**The base feed holds more benzene than is comfortable.** The licensor names 2–3 wt% as the
usual benzene content of the cut [I], and [H, ¶25] prefers less than 10 wt%. The reaction releases
205 kJ/mol (gas-phase formation enthalpies, [T]). The base case therefore releases
139.7 / 78.112 × 205.3 = 367 MJ/t. With 2.2 kJ/(kg K) [S], the adiabatic rise is about 170 K. The
4.02 wt% cut gives about 48 K from benzene alone. A design on this feed needs liquid recycle or
cooling between beds, or better aromatics extraction upstream.

## Energy

**Sourced duty.** Patent [B, Tables 1–2] gives a design case for two columns that split 67,955 kg/h of
isomerate into 43,262 light cut, 12,700 hexane (39.4 wt% n-hexane) and 11,993 kg/h heavy cut. The total
closes exactly, and n-hexane closes within 3 kg/h of 5,599. It is not stated to be plant data. The reboilers take 13.5 and
9.1 MMkcal/h. The conversion uses 4.184 MJ per 1,000 kcal.

| Basis | Two columns, 22.6 MMkcal/h | Dividing wall column, 16.4 MMkcal/h |
| --- | ---: | ---: |
| All duty on the hexane, kWh/kg | 2.07 | 1.50 |
| Duty shared by mass over all cuts, kWh/kg | 0.39 | 0.28 |

**Estimate for the selected feed.** Condenser duty = (reflux ratio + 1) × overhead × 333 kJ/kg, the
latent heat in [S], used for both overheads (**ASSUMED**). Reboiler duty is taken as equal, which holds roughly for
boiling feeds and liquid products.

| Column | Reflux ratio | Arithmetic | kWh per t of hexane |
| --- | --- | --- | ---: |
| Lights | 6.9 **ASSUMED**: 1.2 × a minimum of 5.76 from the Underwood equation | 7.9 × 464.6 × 0.333 / 3.6 | 339 |
| Hexane, low case | 3 **ASSUMED** | 4 × 989.2 × 0.333 / 3.6 | 366 |
| Hexane, high case | 8.1, implied by the 9.2 MMkcal/h condenser of the hexane column in [B] | 9.1 × 989.2 × 0.333 / 3.6 | 833 |
| **Total** | | | **705–1,172** |

That is 0.71–1.17 kWh per kg if the hexane carries everything. Shared by mass over the 2,082 kg of
cuts and product, it is 0.34–0.56 kWh/kg. Feed preheating, the stripper and heat losses are left out.

**Electricity.** Pumping about 12 t of feed, reflux, overheads and bottoms per tonne of product at 500 kPa, and the
reactor feed at 2,000 kPa, takes about 5 kWh/t (**ASSUMED** 65% efficiency and 675 kg/m³). Air coolers and
hydrogen compression are **OPEN**.

### What this means for the open LCI activity

The activity `n-hexane-from-btx-raffinate` in
[chemicals-feeds-b.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-feeds-b.yaml)
uses 1.0 kg raffinate, **ASSUMED** 1.0 kWh steam heat and 0.03 kWh electricity per kg. This brief does not edit it.

| Input | Finding |
| --- | --- |
| Steam heat, 1.0 kWh/kg | Right order if all column duty falls on the hexane (0.7–2.1). The activity says it shares the burden by mass, and then 0.3–0.6 fits better. **Decide which basis is meant, then change the number or the text** |
| Electricity, 0.03 kWh/kg | Not contradicted. Pumps need about 0.005, which leaves 0.025 for coolers and compression. Keep as **ASSUMED** |
| Raffinate, 1.0 kg/kg | Consistent with sharing by mass. The physical demand is about 2.1 kg/kg |
| Hydrogen, not counted | Add it: 0.002–0.011 kg/kg depending on benzene |
| Feed identity | `btx-1` raffinate contains almost no C6, see below. The activity describes a different raffinate |

## Library fit

**Possible feeds**

- [btx-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/btx-1/DESIGN.md) raffinate
  **does not fit as modelled.** It carries the non-aromatics as one lump. In the upstream reformate (stream S29 of
  [catalytic-reforming-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/catalytic-reforming-1/DESIGN.md))
  C6 paraffins are only 0.56 wt% of the non-aromatics (*calculated*). One tonne of hexane contains 781 kg of
  C6 paraffins, so it would need about 140 t of this raffinate. A reformer fed with more C6 would be needed.
- [refinery-distillation-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/refinery-distillation-1/DESIGN.md)
  is the better library feed. Its stabilised naphtha (143.5 t/h) holds 6.5 wt% n-hexane and 2.9 wt%
  methylcyclopentane (*calculated*), about 9.4 t/h n-hexane. That n-hexane lump stands for all hexanes, and the
  model has no benzene or naphtha sulfur, so an assay is needed first.
- [hydrotreating-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrotreating-1/DESIGN.md)
  treats gas oil, not naphtha. Its flowsheet structure may help, but its yields and hydrogen demand do not apply.
- [hydrocracking-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrocracking-1/DESIGN.md)
  exports a C5–C6 cut. Check its isomers before using it.

**Consumers of hexane as solvent make-up** (from each `lca/results.md`)

| Process | kg hexane per kg product |
| --- | ---: |
| [di-tert-butyl-dicarbonate-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/di-tert-butyl-dicarbonate-1/lca/results.md) | 0.113 |
| [tert-butyldimethylsilyl-chloride-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/tert-butyldimethylsilyl-chloride-1/lca/results.md) | 0.034 |
| [ibuprofen-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ibuprofen-1/lca/results.md) | 0.0059 |
| [polybutadiene-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polybutadiene-1/lca/results.md) | 0.0040 |

All four model the solvent as n-hexane. Whether each accepts the isomer mixture is **OPEN**. Oilseed
extraction, the main use named by [C], is not in the library yet.

**Allocation.** The [system model](../system-model.md#2-multi-functionality) asks for subdivision first.
Hydrogenation and its hydrogen serve only the hexane, so they can be a separate unit. The two columns make
all three cuts and need allocation. The cuts are not all sold as fuels, so the price rule probably applies:
mass if the prices per kg differ by less than a factor of 5. Prices were not found, so the choice is **OPEN**.

## Recommendation and missing evidence

**Keep P3 and proceed to a block flow diagram.** The product and the route are documented, with
plant names and capacities from the licensor. Hydrogen demand is checked against a matched run, and a design case gives column duties. Use
straight-run naphtha from `refinery-distillation-1` as the library feed once an assay with isomers, benzene
and sulfur is available. Until then, use the raffinate of [H] and state that it is not the `btx-1` raffinate.

Still **OPEN**, most important first:

1. A feed analysis from a named plant, with C5, isomers, benzene and sulfur, and proof that the plant runs today.
2. Measured yield and energy use of a hexane unit, including the stripper.
3. Vapour–liquid equilibrium of benzene and methylcyclopentane in the C6 mixture, to replace the assumed benzene split.
4. Reactor heat removal, catalyst life and spent catalyst quantity.
5. Hydrogen purity, off-gas composition and losses to air.
6. Prices of the three cuts for the allocation.
7. Buyer limits on n-hexane and naphthenes, and a specification for high-purity n-hexane.

## Source register

All links were opened on 2026-12-30. Only facts are used, in our own words.

| Key | Source and place used | Reuse terms |
| --- | --- | --- |
| [B] | [US 11,834,405 B2](https://patents.google.com/patent/US11834405B2/en), 2023, *Hexane as a by-product of isomerization unit using a dividing wall column*, col. 10 (polishing unit), Tables 1, 2 and 6 (cols. 9–14) | US patent text, no reuse licence assumed. Facts only |
| [C] | [IndianOil, Food Grade Hexane page](https://web.archive.org/web/20241208104701/https://iocl.com/food-grade-hexane), archived 2024-12-08, production and end-use sections | Company page, no open licence. Facts only |
| [E] | [Directive 2009/32/EC](https://www.legislation.gov.uk/eudr/2009/32/annex/I), Annex I, Part II, note on hexane | EU law, reuse under Decision 2011/833/EU |
| [G] | [US 9,611,196 B2](https://patents.google.com/patent/US9611196B2/en), 2017, *Process for obtaining food grade hexane*, cols. 19–22 | As [B] |
| [H] | [US 2005/0224395 A1](https://patents.google.com/patent/US20050224395A1/en), Indian Oil Corporation, 2005, ¶25, 28, 33–37, 39 (raffinate), 44–49 (Example 2) | As [B] |
| [I] | [IndianOil and Engineers India, hexane technology leaflet](https://iocl.com/download/RND/F_2.pdf), p. 1 | Marked proprietary, not to be copied or used without permission. Cited only for plant names, capacities, feed types and the usual benzene content. **Confirm this use in review** |
| [J] | [JECFA specification *Hexanes*](https://fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-225.pdf), 1998, p. 1, purity | FAO terms, not an open licence. Facts only |
| [K] | [Governance Now, Kochi refinery hexane launch](https://www.governancenow.com/news/psu/bpcls-kochi-refinery-introduces-food-grade-quality-hexane--) | News article, no open licence. Facts only |
| [P] | [BPCL, *Food Grade Hexane* data sheet](https://bharatpetroleum.in/images/files/Hexane-%20Food%20Grade_PDS.pdf), p. 1, items 3, 6 and 8. It states conformity with the Indian standard IS 3470:2017, which was not read here | Producer copyright. Facts only |
| [S] | [Shell, *Hexane Extraction grade*, Q1252 data sheet](https://www.shell.com/content/dam/shell/assets/en/business-functions/chemical/documents/Shell%20TDS-Hexane%20Extraction%20grade.pdf), pp. 1–2, typical properties | Producer copyright. Facts only |
| [T] | Python packages `chemicals` 1.5.2 and `thermo` 0.6.1 (C. Bell, MIT). Atomic weights: `periodic_table`. Vapour pressures: `VaporPressure`, method `WAGNER_MCGARRY` (McGarry, 1983, not read here). Benzene activity: `UNIFAC.from_subgroups`, default parameters. Formation enthalpies: `Hfg`, method `ATCT_G` (Active Thermochemical Tables, not read here), benzene 83.18 and cyclohexane −122.08 kJ/mol | MIT code. Single values used under [ADR 0037](../adr/0037-package-property-values-are-single-facts.md) |
| [X] | [US 10,702,795 B2](https://patents.google.com/patent/US10702795B2/en), 2020, *Process for high purity hexane and production thereof*, Examples 1–10 | As [B] |

Pointers only, not opened and not used for any value:

- The 2005 *Hydrocarbon Processing* case study on a dividing wall column for n-hexane at CEPSA.
- The research annexures of IndianOil's annual reports for 2021-22 and 2022-23, and the current version of
  page [C]. They may settle which hexane units run, but did not load on 2026-12-30.
