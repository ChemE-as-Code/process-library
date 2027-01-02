---
stage: design-brief/v1
issue: 1149
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: plastics processing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1149-polyurethane-foam.md
    issue: 1149
    author: codex
  sha256: 2216caec4f3a4381fd248922f3f0451315e328df4abf7ff884db8893487bc446
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Rigid product and gate sets 1 t of accepted foam core, equal to 37.84 m³ at 26.43 kg/m³,
          with a factor for 1 m³. No plant capacity is stated.
      feeds:
        state: present
        evidence: Laboratory recipe lists, per tonne of core, 240.67 kg of two polyols, 689.67 kg polymeric
          MDI, 60.41 kg pentanes, 0.96 kg water, 40.91 kg DEHMP and the surfactant and catalysts, 1,061.03
          kg in all.
      product_grade_state:
        state: present
        evidence: Rigid product and gate specifies cured polyisocyanurate wall board core, 25.4 mm thick
          at 26.43 kg/m³, with reinforced aluminium foil on both faces. Facer mass is counted separately
          and is OPEN.
      route:
        state: present
        evidence: 'Rigid product and gate selects continuous pentane-blown board lamination; rigid blocks
          and spray foam are set aside, and flexible slabstock is left to the #1007 brief as a separate
          entry.'
      boundary:
        state: present
        evidence: The gate runs from receipt of ingredients through metering, mixing, lamination, trimming
          and crosscutting to accepted board before wrapping, with off-gas treatment inside. Feed manufacture,
          installation and later gas diffusion are outside.
      assumptions:
        state: present
        evidence: 'Marked as scenarios: all water reacts, all CO₂ escapes, 10% of pentane is lost before
          trimming, 5% trim, no other loss, and transfer of a small laboratory core to a faced board.'
      comparison:
        state: present
        evidence: 'Comparison and data needed sets the recipe against the library''s rigid-foam screening
          activity: 240.67 against 411.80 kg polyol, 689.67 against 535.34 kg MDI and 60.41 against 61.77
          kg blowing agent per tonne.'
      target:
        state: absent
        evidence: No next output is named. The brief ends with a list of data to obtain before building
          an entry (grade assays, trial measurements, metered energy, emissions), which is a list of gaps.
    consistency:
      confirmed: true
      evidence: Recomputed the density, 37.84 m³/t, the 440.86-part recipe sum, the factor 2.406718, every
        feed row, 52.63 kg trim, 2.353 kg CO₂, 6.041 kg pentane loss, retained pentane, zero residual
        and the per-m³ flows. All agree. The screening figures match the library record. Product, recipe,
        route and gate all describe the same foam core.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] 1,860,000, 96,000 and 570,000 t of rigid panels, slabstock and spray foam
        in 2017; [2] 36 facilities in the United States and Canada, the laminated route, heated laminator,
        trimming and crosscutting, reinforced foil facers and optional oxidation; [4] in the library,
        all recipe, energy and CO₂ values quoted. Unread: [3], the patent behind the core recipe, density,
        thickness, index and DEHMP (host rate limit); [5] and [6], the EU regulations, returned no text.
        [2] lists TCPP as the industry flame retardant, so the DEHMP recipe is not that of the surveyed
        plants; the brief leaves its commercial use open.'
    open:
    - 'The brief says to obtain its OPEN data before building an entry: matched polyol and MDI grades,
      a continuous board trial, separate line electricity and heat, and pentane and isocyanate emissions.
      Needed: those records, or a person''s decision to start from the laboratory recipe.'
    - 'Sources not confirmed. [3] (US20200095390A1, host rate limit) carries the whole recipe, the isocyanate
      index of 325, density and thickness, which define product and feeds. [5] (EU 2024/573) and [6] (REACH
      consolidation) returned empty responses and carry the use screen. Needed: a reading of [3] paragraphs
      0018 and 0049 to 0052 first, then of the cited provisions.'
    deferred:
    - Which issue owns the flexible slabstock entry does not affect the rigid board scope.
    - Facer mass, trim recovery and composite density can be added once a board is chosen.
    - Substance registration, supplier checks and residual cell gas belong to procurement and emission
      work.
---
# Polyurethane foam (flexible and rigid)

[Issue #1149](https://github.com/ChemE-as-Code/process-library/issues/1149) · P3 · **Unreviewed. Calculation maturity is not assessed.** No ID reserved.

Propose separate entries for flexible slabstock and rigid insulation board. The
[flexible brief](1007-foams.md#product-and-outlet) selects water-blown polyether foam
on a continuous conveyor, sold as cured, trimmed blocks. It has a machine trial and a
[TDI supply](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tdi-1)
but lacks a polyether triol process. A maintainer can assign that entry to #1007 or #1149.
[Extruded polystyrene board](1006-foamed-plastics.md) is a separate route.

## Rigid product and gate

Choose **continuous pentane-blown polyisocyanurate (PIR) wall board**. UNEP [1, Table 1.1]
estimates global rigid PU production in 2017 at 1,860,000 t for panels, against
96,000 t for slabstock and 570,000 t for spray foam. These are product families,
not plant capacities or a PIR split. Blocks would need a separate cutting yield and
spray foam an installation boundary. PIMA [2, manufacturing and data collection]
documents the board route across 36 North American facilities. Commercial use of
the specific laboratory formulation below remains **OPEN**.

Take the small-batch core of [3, ¶¶0051–0052] at 1.65 lb/ft³ and one inch thick.
Using exact unit conversions, *calculated* density is
1.65 × 0.45359237 / 0.3048³ = 26.43 kg/m³ and thickness is 25.4 mm.
**ASSUMED** transfer to glass-reinforced aluminium foil on both faces as in [2, product description].
Confirm core density separately from composite density on trial boards.

Start at receipt of ingredients. Meter pentane into the polyol blend, mix with
polymeric MDI, lay between moving facers, expand and cure in a heated laminator,
trim edges and crosscut [2, module A3, Fig. 2]. End at accepted, cured board before
wrapping. Include extraction and any off-gas treatment. Exclude manufacture of
polyols, MDI, pentanes and additives, installation and subsequent gas diffusion.
Account for facers and facing waste separately at the line, both **OPEN**.
Neither enters the foam mass or volume.

The functional unit is **1 t accepted foam core** or *calculated* 1000 / 26.43 =
37.84 m³. For **1 m³** multiply every per-tonne flow by 0.02643.

## Laboratory recipe and conditional balance

All parts are mass per 100 parts combined polyols from [3, ¶0051, Example 1,
Tables 1–2], including the reported **isocyanate index of 325**. Use the parts
column throughout. The index includes demand beyond urethane formation, with
excess NCO available for trimerisation. Verify active hydrogen equivalents
including reactive flame retardant and water before scaling.

| Feed and function | Parts | kg/t, *calculated* |
| --- | ---: | ---: |
| Polyols HT5503 and HT5349 | 50 each | 120.34 each |
| PM-700 polymeric MDI | 286.56 | 689.67 |
| Equal parts isopentane and n-pentane, physical blowing | 25.1 total | 60.41 total |
| Water, chemical blowing | 0.40 | 0.96 |
| Diethyl hydroxymethyl phosphonate (DEHMP), flame retardant | 17 | 40.91 |
| Vorasurf 504, surfactant | 3 | 7.22 |
| TMR 20 catalyst | 1.8 | 4.33 |
| Potassium catalysts OMG 977 and OMG 1123 | 5.8 and 0.6 | 13.96 and 1.44 |
| Zinc additive KKAT XK-614 | 0.6 | 1.44 |
| Sum before rounding | 440.86 | 1061.03 |

**ASSUMED** all water reacts, all generated CO₂ escapes by the gate, 10% of
pentane escapes before trimming, 5% of remaining foam becomes trim of uniform
composition and no other mass leaves. These are bookkeeping scenarios.
Closed cells may still retain CO₂. The net urea reaction consumes two NCO groups
per water and yields one CO₂ [4, water and CO₂ calculation, for gas basis].
Using rounded molar masses from [4], the following are *calculated*.

- CO₂ = 0.40 × 44 / 18 parts. Pentane loss = 25.1 × 0.10 = 2.51 parts.
- Multiply parts by k = 1000 / ((440.86 − 0.40 × 44 / 18 − 2.51) × 0.95)
  = 2.406718 kg/t per part.
- Trim = 1000 × 0.05 / 0.95 = 52.63 kg/t, leaving the gate without credit.
  Retained pentane = 22.59k = 54.37 kg/t including trim, of which
  54.37 × 0.95 = 51.65 kg/t is in accepted core.
- Closure before abatement, in kg/t, is 1061.026 in and
  1000 accepted + 52.632 trim + 2.353 CO₂ + 6.041 pentanes out.
  Residual is zero before rounding. Per m³ this gives 28.04 kg in,
  26.43 kg accepted, 1.39 kg trim, 0.062 kg CO₂ and 0.160 kg pentanes out.

## EU use screen

The hydrocarbon blend falls outside the fluorinated gas foam prohibitions
[5, Art. 11 and Annex IV point 17]. REACH Annex XVII entry 40 on flammable
consumer novelty aerosols does not cover industrial board lamination [6].
For DEHMP [3, ¶0049], no matching name was found in the authorisation or
restriction lists checked [6, Annexes XIV and XVII]. Entry 4 concerns a
different brominated phosphate in skin-contact textiles. These provisions
identify no ban on the proposed uses. **OPEN** before procurement is a check
against subsequent amendments by substance identifier, supplier registration,
impurities and covered uses. This dated screen does not establish product approval.

## Comparison and data needed

The unchanged screening activity [4] assumes 100 parts polyether polyol,
130 polymeric MDI, 15 pentane (butane supply proxy) and 1.5 water.
Its kg/kg amounts × 1000 give *calculated* 411.80 kg polyol, 535.34 kg MDI,
61.77 kg blowing agent and 15.09 kg emitted CO₂ per tonne. The PIR case uses
240.67 kg polyol (100k), more MDI and less water. Similar pentane charge
alone cannot validate either retention or the screening yield.

Before building an entry, obtain the following **OPEN** data.

- Match [mdi-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mdi-1)
  to PM-700 by NCO assay and functionality [3, ¶0018]. Obtain both HT grade
  specifications and supply routes. Do not assume the adipate diol from
  [polyester-polyols-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyester-polyols-1)
  matches the board polyester system. Qualify pentane blend and additive supplies.
- Measure reaction heat or peak core temperature, residence time, throughput,
  accepted density, startup rejects, trim and facer mass on a continuous trial.
- Meter line electricity and laminator/process heat separately. The screening
  split of 1.09089 kWh/kg electricity and 2.61814 MJ/kg heat [4] derives from
  sector energy and an assumed split. Both line duties remain unknown.
- Measure residual cell gas, fugitive and stack pentanes and isocyanate
  emissions, capture and destruction efficiencies. PIMA shows optional
  oxidation [2, Fig. 2]. The mass leaving foam is upstream of that control.

## Source register

External references supply facts only, summarised independently. No rights
to reproduce source material or practise a patent are assumed.

1. [UNEP TEAP assessment](https://ozone.unep.org/system/files/documents/TEAP_2018_Assessment_Report.pdf#page=59), foam production Table 1.1. UNEP publication, facts only.
2. [PIMA wall board EPD10466](https://cdn.craft.cloud/b8b2b91d-8a12-48ab-8ee6-5ab619544bca/assets/resources/PIMA-EPD_Polyiso_Wall_Insulation_Boards.pdf), product description, A3, Fig. 2 and facility sample. Historical industry publication, manufacturing evidence only, no database or impact results.
3. [US20200095390A1](https://patents.google.com/patent/US20200095390A1/en), ¶¶0018, 0049, 0051–0052. Public patent disclosure, factual inputs only.
4. [Library polymers screening file](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml), `polyurethane-rigid-foam` inputs and emissions. Repository data, CC BY 4.0.
5. [EU Regulation 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/oj/eng), Art. 11 and Annex IV point 17. EU legal text, provisions summarised.
6. [REACH consolidation of 22 June 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02006R1907-20260622), Annexes XIV and XVII, especially entries 4 and 40. EU legal text, provisions summarised.
