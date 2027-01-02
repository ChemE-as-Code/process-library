---
stage: design-brief/v1
issue: 1044
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: nitrogen-organics
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: present
acceptance:
  brief:
    document: 1044-indole.md
    issue: 1044
    author: codex
  sha256: 92b1c4111ac9471e7fa2407fc3b7ff3f28d04d6e447fea2342831660e2590a9b
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1 t of contained indole at the plant gate, equal to 1,007 kg of the 99.3
          wt% cut. No annual rate is given.
      feeds:
        state: present
        evidence: Boundary takes aniline from aniline-1, aqueous glycol and hydrogen. The charge table
          gives 14,590 kg gross aniline, 988 kg glycol and 7,482 m³ hydrogen per tonne.
      product_grade_state:
        state: present
        evidence: Product selects a 99.3 wt% indole distillate with no detectable aniline. Food and odour
          limits are open.
      route:
        state: present
        evidence: Routes recommends gas-phase aniline and ethylene glycol over silver on silica, at 350
          °C and 800 kPa.
      boundary:
        state: present
        evidence: Boundary runs from vaporisation through reaction, decanting and aniline recovery to
          rectified product. Feed making, packaging and later synthesis are out.
      assumptions:
        state: present
        evidence: Reactor and material balance assumes the organic phase flow equals the aniline charge
          (234 g/h) and all its indole reaches the bottoms. Energy assumes 0.45 MJ/kg latent heat.
      comparison:
        state: absent
        evidence: Routes lists two other laboratory routes by titre and cut purity, but sets no reference
          and no quantity on a common basis against the selected case.
      target:
        state: present
        evidence: 'Thin: only a record to obtain. Wastes and open points asks for a continuous run record
          with phase flows, vent analysis, aniline assays and catalyst activity.'
    consistency:
      confirmed: true
      evidence: Recomputed the finishing balance (76.2% recovery, 1,966 kg bottoms, 313 kg indole lost),
        the 62,350 h charge scaling and 12.4 GJ/t fuel; all agree. The implied molar yield on glycol is
        about 70%, so the assumed organic flow is physically possible.
    sources:
      confirmed: false
      evidence: 'No external source could be read. [1], the patent behind the selected route, all charges,
        assays, reflux ratios and the 99.3 wt% cut, returned HTTP 429 (host rate limit), as did [3], the
        coal-tar example with 4.81 % feed and the 95.4 % cut. [2], the microbial titres of 0.2 and 5.7
        g/L, returned only a cookie notice. Nothing in the brief that rests on these sources is confirmed.
        Checked in our own files: the named aniline process exists.'
    open:
    - 'No cited source could be read: [1] (HTTP 429, host rate limit) carries the route, the operating
      conditions, every charge and the finishing balance; [3] (HTTP 429) carries the coal-tar comparison;
      [2] (cookie notice only) carries the microbial titres. Needed: a person reads Examples 1 and 4 of
      [1] against the balance, then [2] and [3].'
    deferred:
    - Actual organic phase flow, single-pass conversion, selectivity and catalyst life.
    - Aniline recycle purge, net aniline demand and impurity build-up.
    - Odour or food qualification and buyer limits.
---
# Indole from aniline and ethylene glycol

[Issue #1044](https://github.com/ChemE-as-Code/process-library/issues/1044) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

## Product

| Item | Basis |
| --- | --- |
| Intermediate for perfume or chemical synthesis | Select the 99.3 wt% indole distillate with aniline below detection [1, Description of the Invention ¶1 and Example 4, final paragraph]. Detection limit and buyer acceptance are **OPEN**. |
| Flavour and fragrance | Potential service [2, Abstract]. Use 99.3 wt% as an **ASSUMED** screening target only. Food qualification, odour specification and residual impurity limits are **OPEN**. |
| Functional unit | One metric tonne of contained indole at the plant gate, *calculated* as 1,000 / 0.993 = 1,007 kg of the selected fraction. |

## Routes and demonstrated scale

| Route | Evidence |
| --- | --- |
| Gas-phase aniline and ethylene glycol | Bench tubular reactor with 500 mL of catalyst and batch purification of 2,030 g of aniline-column bottoms [1, Example 4, reactor and evaporation paragraphs]. |
| Coal-tar wash oil | Laboratory recovery from spent wash oil containing 4.81% indole in a 2 L flask with a packed column. Fractionation, extraction and rectification give a 95.4% cut in one example [3, Specific implementation, apparatus paragraph and rectification paragraph following three-stage cross-flow extraction]. Scale for a separate crude-naphtha feed is **OPEN**. |
| Microbial conversion | Laboratory *Corynebacterium glutamicum* with supplied L-tryptophan. The authors report 0.2 g/L in bioreactor cultivation and 5.7 g/L with extractive production [2, Abstract, Results]. Titre gives no isolated saleable tonnage. |

**Recommendation.** Carry forward the silver-catalysed gas-phase example because it connects a metered feed to an assayed intermediate and reports enough masses to check finishing losses. Industrial deployment remains unverified for all three cases.

## Boundary

Take aniline from `aniline-1`, aqueous glycol and hydrogen at the gate. Vaporise, react,
depressurise, cool and decant. Recover aniline overhead, evaporate the indole-rich bottoms
away from heavy residue and rectify the condensate to the product cut [1, Example 4
following Example 1]. Return recovered aniline subject to a purge (**ASSUMED**).
Exclude upstream manufacture, packaging and downstream synthesis.

The arylhydrazine entry in `coverage.yaml` flags both indole and pyrazolone synthesis as
uncovered. As discussed in [aryl pyrazolones](1679-aryl-pyrazolones.md), that gap concerns
arylhydrazine consumers. This direct aniline route leaves the Fischer indole step uncovered.

## Reactor and material balance

[1, Example 4, opening paragraph] uses 13 wt% Ag on silica. Example 4 adopts the
procedure in [1, Example 1, reactor and feed paragraphs] at 350 °C and 800 kPa
(pressure reference **OPEN**), with hydrogen at 2 L/min (volume reference **OPEN**).
No separate inert or steam feed is specified. Water enters with the glycol.
Catalyst lifetime and gas contact time are **OPEN**. Bed volume alone does not give gas residence time.

All quantities below are *calculated* per functional unit. Treat the reported assays as
mass fractions. The finishing balance uses [1, Example 4, aniline recovery through final
distillation paragraphs]. Crystallisation is outside this case.

| Stream or measure | Arithmetic | Result |
| --- | --- | ---: |
| Indole recovery after aniline stripping | 1,040 × 0.993 / (2,030 × 0.668) | 76.2% |
| Stripper bottoms | 1,007.05 × 2,030 / 1,040 | 1,966 kg |
| Aniline still in bottoms | 1,965.7 × 0.295 | 580 kg |
| Evaporator condensate | 1,007.05 × 1,890 / 1,040 | 1,830 kg |
| Evaporator residue and losses | 1,966 − 1,830 | 136 kg |
| Other rectifier cuts and holdup | 1,830 − 1,007 | 823 kg |
| Indole outside product after stripping | 1,965.7 × 0.668 − 1,000 | 313 kg |

**ASSUMED** for screening only, all organic-phase indole reaches stripper bottoms
and organic liquid leaves the decanter at 234 g/h, equal in mass rate to aniline charged.
The patent gives the organic assay but omits its flow. With feed rates from [1, Example 1,
feed paragraph] and assay from [1, Example 4, opening paragraph], the resulting
charges are *calculated* as follows.

| Quantity | Arithmetic | Result |
| --- | --- | ---: |
| Organic phase | 1,965.7 × 0.668 / 0.090 | 14,590 kg |
| Equivalent bench hours | 14,590 / 0.234 | 62,350 h |
| Gross aniline | 62,350 × 0.234 | 14,590 kg |
| Ethylene glycol | 62,350 × 0.048 × 0.33 | 988 kg |
| Diluent water | 62,350 × 0.048 × 0.67 | 2,005 kg |
| Hydrogen passed at reported conditions | 62,350 × 60 × 2 / 1,000 | 7,482 m³ |
| Stripper overhead by difference | 14,590 − 1,966 | 12,624 kg |

The charges scale inversely with the actual organic flow at fixed assay. Overhead purity,
purge and net fresh aniline are **OPEN**. Single-pass aniline conversion requires unreacted
aniline in all reactor outlets. Molar selectivity requires indole formed per mole of
aniline consumed. Both remain **OPEN** because the organic assay alone supplies neither balance.

## Energy

Use reflux ratios of 0.2 for stripping and 4 for rectification [1, Example 1,
aniline recovery and final distillation paragraphs, adopted in Example 4].
**ASSUMED** constant latent heat of 0.45 MJ/kg across cuts, total condensation,
no heat integration, negligible sensible duty and 80% boiler efficiency.
Count only the product cut in the final column, so other cut duties are omitted.

*Calculated* vapour load = 12,624 × 1.2 + 1,830 + 1,007 × 5 = 22,014 kg.
Separation heat delivered = 22,014 × 0.45 / 1,000 = 9.91 GJ.
Boiler fuel heat input = 9.91 / 0.80 = **12.4 GJ per tonne of contained indole**.
Feed vaporisation, reactor duty, vacuum power and cooling are **OPEN**.

## Wastes and open points

Account separately for aqueous condensate, hydrogen-bearing vent, aniline purge,
heavy evaporator residue, rejected cuts and spent silver catalyst. Methylindole formation,
tar content and waste treatment loads are **OPEN**. The residue estimate includes losses
and cannot serve as a measured tar yield.

Before scale-up, obtain a continuous run with phase flows, vent analysis, aniline assays
and catalyst activity over time. Check recycle impurity accumulation and measure actual
batch boil-up before using the heat estimate for utility sizing.

## Source register

1. [US 4,732,654, Preparation process of indole](https://patents.google.com/patent/US4732654A/en).
   Paragraphs identified above by example and operation. Example 1 supplies the procedure,
   Example 4 the catalyst and separation results.
2. [Production of indole by Corynebacterium glutamicum microbial cell factories for flavor and fragrance applications](https://pubmed.ncbi.nlm.nih.gov/35331232/).
   Abstract, Background, Results and Conclusions.
3. [CN 101245044 B, recovery of biphenyl and indole from coal-tar wash oil](https://patents.google.com/patent/CN101245044B/en).
   Specific implementation, apparatus description and indole rectification example (machine translation).
