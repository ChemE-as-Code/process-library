---
stage: design-brief/v1
issue: 1150
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: polymers
family_note: ''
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
    document: 1150-polyphthalamide.md
    issue: 1150
    author: codex
  sha256: d9b59c6626dba85c7036488f4f01688bf0b2c52ec489a270638130b2c3891885
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Gate and proposed sequence sets 1 t of dry, neat PA 6T/6I pellets at silo entry. No
          plant capacity is given.
      feeds:
        state: present
        evidence: Screening balance scales a laboratory charge to 469.7 kg terephthalic acid, 201.3 kg
          isophthalic acid, 473.9 kg hexamethylenediamine, 2.8 kg acetic acid, 0.4 kg catalyst and 379.1
          kg water.
      product_grade_state:
        state: present
        evidence: The opening and Gate and proposed sequence fix neat, dry PA 6T/6I pellets at a 70/30
          molar repeat ratio; final viscosity and residual moisture are OPEN.
      route:
        state: present
        evidence: Gate and proposed sequence takes aqueous salt and prepolymer at up to 243 °C and 23
          bar, pressure spray discharge, solid-state finishing at 250 °C and a short remelt at 330 °C.
          The finishing steps are ASSUMED.
      boundary:
        state: present
        evidence: Gate and proposed sequence includes vapour collection, effluent handling, pelletising
          and drying. Monomer production, packaging, compounding and moulding are outside.
      assumptions:
        state: present
        evidence: 'Marked: full conversion of acid groups, retained catalyst, zero polymer waste, 0.081
          mol diamine loss as closure, and the finishing and remelt conditions.'
      comparison:
        state: present
        evidence: Which resin? sets the 320 °C melting point of the reference beside Grivory HT 1 at 325
          °C, HT 2 at 310 °C and Genestar G1302F at 306 °C.
      target:
        state: absent
        evidence: Read the whole file. Evidence needed for a process entry lists missing utility, emission
          and pilot data, and no section names a next output such as a diagram or a model.
    consistency:
      confirmed: true
      evidence: 'The items present agree. Recomputed: 21.307 mol diacid, 42.864 mol water, 5,275.39 g
        dry polymer, every stream per tonne, totals of 1,527.280 kg in and out, the nitrogen line 114.241
        = 113.811 + 0.430, the 70.0/30.0 acid ratio, and the 70 and 10 °C margins to the 320 °C melting
        point. The four named monomer processes exist, and polyamide-66-1 is a batch salt process as described.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [K] PA9T with 30% glass fibre and a melting point of 306 °C; the library entries.
        Unreachable: patent [P], HTTP 429, and the review [R], HTTP 405. [P] is the only source for the
        charge, conditions, viscosity and 320 °C melting point, so the scope-defining numbers are not
        confirmed. No mismatch found in what was read.'
    open:
    - 'Sources not read: patent [P] (HTTP 429), which alone carries the 70/30 charge, the 180 and 243
      °C steps, the spray discharge, the viscosity and the 320 °C melting point; review [R] (HTTP 405),
      which carries the commercial grades, their melting points and the degradation limit near 340 °C.
      Needed: a check of paragraphs 0042, 0045 and 0081 of [P], then of [R].'
    deferred:
    - 'A validated finishing cycle: bed time, sticking, final viscosity and degradation in the 10 °C remelt
      window.'
    - Heat, electricity, nitrogen sweep and diamine in vapour and wastewater.
    - Commercial use of the combined route and composition is unverified.
---
# Polyphthalamide from aromatic diacids · [#1150](https://github.com/ChemE-as-Code/process-library/issues/1150)

**P3 candidate, unreviewed. Calculation maturity is not assessed.** Study PA 6T/6I
at 70/30 molar repeat ratio. A laboratory charge links this composition to a measured
prepolymer endpoint [P, paragraph 0081]. Commercial deployment of the combined route
remains unverified.

## Which resin?

Commercial examples establish market presence only. Melting points belong to the
indicated grades, and annual output by composition and route is OPEN.

- **PA 6T/66** couples hexamethylenediamine (HMDA) with terephthalic and adipic
  acids. Grivory HT 2 melts at 310 °C [R, Table 3]. This is the closest bridge
  to the library's adipate chemistry.
- **PA 6T/6I** substitutes isophthalic acid for adipic acid. Grivory HT 1 melts
  at 325 °C [R, Table 3]. Its exact formulation is OPEN. The separate laboratory
  reference above melts at 320 °C [P, paragraph 0081].
- **PA 9T** uses terephthalic acid and C9 diamines (nonanediamine with optional branched
  isomer). Kuraray industrialised the family [R, industrial history and PA9T
  discussion]. Its glass-filled Genestar G1302F melts at 306 °C [K, thermal
  properties], a compound comparison only.
- **PA 10T** pairs terephthalic acid with decanediamine. Kingfa markets the
  family as Vicnyl, with 316 °C reported for series 700 [R, PA10T discussion
  and Table 6].

The repository has `hexamethylenediamine-1` and `terephthalic-acid-1` plus both
`isophthalic-acid-1` and `adipic-acid-1` under `processes/`. Both HMDA options
therefore have upstream candidates without qualifying a longer-chain diamine.
Prefer the all-aromatic acid mixture to isolate the effect of acid geometry
at constant repeat mass. P also reports replicate batches for this composition.
Verify feed purity and water content before linking any upstream stream.

## Gate and proposed sequence

The functional unit is **1 t dry, neat PA 6T/6I pellets** at silo entry (issue
basis). Start with delivered monomers, regulator, catalyst, water and utilities.
Include vapour collection, effluent handling, pelletising and drying. Exclude
monomer production, packaging, glass fibre and flame retardant compounding, and
moulding. Final viscosity or molar mass and acceptable residual moisture are OPEN.

1. **Laboratory evidence** [P, paragraph 0081, examples 9.1–9.3]. In a 20 L
   batch system form the aqueous HMDA salts at 180 °C and 6 bar for 150 min.
   Start the transition there, then allow 120 min for reaction ending at
   243 °C and 23 bar. Hold there for 30 min and discharge at those conditions.
   Transition and discharge durations and pressure reference are OPEN.
   Relative viscosity in 0.5% m-cresol spans 1.085–1.092 for the prepolymer.
2. **Patent process option** [P, paragraphs 0042 and 0045]. Maintain steam
   pressure through discharge and spray into an inert cyclone. Flash evaporation
   removes part of the water and leaves crystalline particles. Collect fines
   and dry the particles before further condensation.
3. **ASSUMED trial**. Screen solid-state finishing under flowing dry nitrogen
   at 250 °C, 1 bar absolute for 6 h. This keeps the bed near the demonstrated
   reaction temperature while allowing hours for water diffusion. Measure
   sticking, end groups and viscosity versus time. Sweep out condensation water.
   For pelletising test a brief remelt at 330 °C with under 1 min molten and
   atmospheric strand discharge (ASSUMED), then cool, cut and dry. Die pressure
   and drying cycle are OPEN.

R (discussion of Figure 19) flags degradation from around 340 °C for polyamides
generally. The proposed bed runs 70 °C below the reference melting point and the
remelt only 10 °C above it (calculated by subtraction). This narrow window needs
grade-specific degradation tests including shear heating and residence-time tails.
A long molten hold risks chain damage.

## Screening balance

Use P paragraph 0081 charge masses in grams and amounts in moles. Each HMDA
plus diacid repeat eliminates two waters. ASSUMED limiting conversion consumes
all acid groups, including one per acetic acid cap, with both ends of each
chain capped. Retain the entire sodium hypophosphite monohydrate charge as
catalyst equivalent. Ignore hydrate release, side reactions and polymer rejects
(ASSUMED zero waste to isolate stoichiometry). Use ASSUMED rounded molecular
masses in g/mol of 18.015 for water, 116.2 for HMDA and 28.014 for its nitrogen pair.

- Calculated diacid = 14.915 + 6.392 = 21.307 mol. Water = 2 × 21.307 +
  0.250 = 42.864 mol. HMDA excess over diacid = 21.513 − 21.307 = 0.206 mol.
  Caps account for 0.125 mol of this. Assign the remaining 0.081 mol to
  unrecovered HMDA (ASSUMED closure, actual loss OPEN).
- Calculated dry grams = 6057 − 42.864 × 18.015 − 0.081 × 116.2 =
  5275.39284. Multiply charge grams by 1000 / 5275.39284 for kg per functional unit.

| Stream | Batch basis, g [P or arithmetic above] | Calculated kg/t in | Calculated kg/t out |
|---|---:|---:|---:|
| Terephthalic acid | 2478 | 469.728 | |
| Isophthalic acid | 1062 | 201.312 | |
| HMDA | 2500 | 473.898 | |
| Acetic acid | 15 | 2.843 | |
| Catalyst | 2 | 0.379 | |
| Charge water, all removed | 2000 | 379.119 | 379.119 |
| Reaction water | 772.19496 | | 146.377 |
| HMDA loss | 9.4122 | | 1.784 |
| Dry pellets | 5275.39284 | | 1000 |
| Total | | 1527.280 | 1527.280 |

Calculated nitrogen in kg/t uses the same multiplier times 28.014 times
21.513 mol in, 21.432 retained and 0.081 lost. Thus 114.241 = 113.811 +
0.430. Both balances close before display rounding. Discharge steam is an
additional OPEN equal water input and output. Nitrogen sweep is likewise
excluded on a pass-through basis. Neither utility is sized here.

## Evidence needed for a process entry

Compared with `processes/polyamide-66-1/DESIGN.md` (opening scope and batch
recipe), retain batch salt preparation but replace the AH salt melt finish
with pressure spray discharge, solids handling and a separate finishing bed.
No PA 66 utility or yield factors are carried over.

- Heat for pressurisation, evaporation, bed heating, remelting and drying,
  cooling duty and electricity for agitation, gas circulation and extrusion
  are OPEN. Obtain steam flow, vent history, calorimetry and metered cycle loads.
- HMDA in vapour, condensate, wastewater and final exhaust is OPEN. Sample
  before and after condensation to avoid counting the same loss twice.
  Off-gas treatment is OPEN. Evaluate condensation followed by acid scrubbing,
  including scrubber liquor in wastewater nitrogen.
- Obtain pilot throughput, solids recovery, fines recycle, off-spec fraction,
  pellet quality and a validated finishing cycle before scaling the laboratory
  charge. Confirm commercial use independently.

## Source register

Public reading only for the external sources below. Use isolated facts with
attribution and original calculations. No third-party reproduction rights or
patent practice rights assumed. No licensed inventory or encyclopedia values used.

- **P** [EP0693515A1](https://patents.google.com/patent/EP0693515A1/en),
  description paragraphs 0042, 0045 and 0081 including the viscosity results.
- **R** [Progress in semicrystalline heat-resistant polyamides](https://doi.org/10.1515/epoly-2018-0094),
  industrial history, PA6T, PA9T and PA10T discussions, Tables 3 and 6 and
  text accompanying Figure 19. Review evidence for family comparisons.
- **K** [Kuraray Genestar G1302F](https://genestar.kuraray.com/en/grades/g1302f/),
  grade description and melting point. Manufacturer property information.
- **Library**. Process directories and PA 66 design scope identified above,
  repository data and designs under CC BY 4.0.
