---
stage: design-brief/v1
issue: 1140
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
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
  comparison: absent
  target: present
acceptance:
  brief:
    document: 1140-polyethylene-naphthalate.md
    issue: 1140
    author: codex
  sha256: b63a3f35362febf65ce590c558a731bb7665d34a6e3b584bac70e736fb28758e
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and functional unit sets 1,000 kg of dry chip at the plant gate. No plant capacity
          is chosen, which a functional unit permits.
      feeds:
        state: present
        evidence: 'Mass balance per tonne: 1,007.5 kg of dimethyl naphthalenedicarboxylate, 537.6 kg gross
          and 256.0 kg fresh ethylene glycol, plus 0.40 kg manganese acetate, 0.25 kg phosphoric acid
          and 0.20 kg germanium dioxide.'
      product_grade_state:
        state: present
        evidence: Dry, amorphous polyethylene 2,6-naphthalate chip for film with intrinsic viscosity 0.50-0.675
          dL/g on the PEN scale.
      route:
        state: present
        evidence: Routes and industrial evidence selects ester interchange of the dimethyl ester with
          glycol, then melt polycondensation under vacuum; direct esterification of the acid is set aside
          for lack of a film recipe.
      boundary:
        state: present
        evidence: Process boundary buys ester, glycol and additives and ends at pelletised, surface-dried
          chip; film making, crystallisation and solid-state polycondensation are excluded, as is monomer
          supply.
      assumptions:
        state: present
        evidence: 'Marked ASSUMED: amorphous quench, full retention of additives on a dry chip basis,
          complete glycol recovery and the split into prepolymer and finishing stages.'
      comparison:
        state: absent
        evidence: Header agrees. pet-1 is named as closest analogue and the acid route is mentioned, but
          no quantity for this process is set against a reference; energy is OPEN.
      target:
        state: present
        evidence: 'Thin. Open points puts first a site-specific batch record with viscosity method and
          cycle profile, matched overhead assays, recycle flow and metered utilities: a record to obtain.'
    consistency:
      confirmed: true
      evidence: 'Recomputed from 999.150 / 242.230 kmol of repeat units: 1,007.47 kg ester, 256.02 kg
        net and 537.64 kg gross glycol, 281.62 kg returned and 264.33 kg methanol, which equals net feed
        less chip. A charge of 2.1 mol/mol is 110% over net use and 5% over two moles, as stated. pet-1
        does use terephthalic acid and solid-state polycondensation. The items present agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: 2 (Teonex sold as PEN resin), 3 (277,000 t/a of film capacity, eight sites,
        PET and PEN), 4 (Decatur site making the ester). Unreachable: 1 (HTTP 429) and 5 (robots rule).
        Source 1 is the only one that supports the selected route, the 2.1 molar glycol charge, the catalyst
        doses and the viscosity target; source 5 carries the 27,000 ton figure for the historical Amoco
        plant.'
    open:
    - 'Unreachable sources: US20040247916A1 [1] (HTTP 429) carries the route, glycol charge, catalyst
      sequence and doses, and the viscosity target; the USGS soda ash chapter for 1997 [5] (robots rule)
      the 27,000 tons per year design capacity of the Amoco plant. Needed: a reading of Example 3 in paragraph
      [0108] and of PDF page 5, or another source for the recipe.'
    deferred:
    - Reactor temperatures, pressures, vacuum levels and residence times, and heat and electricity use.
    - Glycol recovery, side products and chain ends, to reconcile the ideal balance with a plant yield.
    - Supply process for the naphthalene diester, which has no library producer.
---
# Polyethylene naphthalate (PEN) for film

Issue #1140 · Coverage tracker #174 · **Proposed, unreviewed · P3**

No process ID is reserved. Calculation maturity and review have not been assessed.
**ASSUMED** identifies screening choices and **OPEN** identifies missing evidence.
Numbers in brackets refer to the [source register](#source-register).

## Product and functional unit

**1,000 kg of dry, amorphous polyethylene 2,6-naphthalate chip at the plant gate.**
Target a true PEN intrinsic viscosity (IV) of 0.50–0.675 dL/g for conversion to
biaxially oriented film [1]. Use the PEN scale throughout. The patent also gives
a different PET-equivalent range. Quenching to amorphous chip is **ASSUMED** to
separate resin manufacture from film conversion.

## Routes and industrial evidence

Select ester interchange of dimethyl 2,6-naphthalenedicarboxylate (NDC) with
ethylene glycol (EG). Example 3 [1] connects a specific charge and catalyst
sequence to film made from the resulting batch polymer. Direct esterification
of 2,6-naphthalenedicarboxylic acid (NDA) would release two moles of water
instead of two of methanol per ideal repeat. An equivalent film recipe for
that alternative remains **OPEN**.

Teijin markets Teonex PEN resin [2]. In 2017 DuPont Teijin Films had 277,000 t/y
across eight sites for PET and PEN films combined [3]. Neither reference establishes
a PEN chip plant using Example 3. Its deployment, site and dedicated capacity
remain **OPEN**.

Upstream, Indorama identifies Decatur, Alabama, as an NDC production site [4].
USGS reports 27,000 tons/year design capacity for Amoco's historical US NDC
plant [5]. USGS calls the material acid, so the figure should not be used as a
verified current ester capacity or converted to PEN output.

## Process boundary

Buy NDC, EG and additives. Neither NDC nor NDA has a library production process.
The [refined naphthalene brief](1098-naphthalene.md) ends at the
unsubstituted aromatic. Obtaining the 2,6-substitution pattern, producing
purified NDA and converting it to the dimethyl ester are separate supply gaps.

1. Interchange the ester with EG over manganese acetate. Condense and separate
   methanol for export. Add phosphoric acid after interchange, then germanium
   dioxide [1].
2. Build prepolymer and finish the melt under vacuum to the IV target. Recover
   EG from overheads, purify and return it to the charge. Include vacuum vents,
   liquid purge and oligomer residues at the gate.
3. Filter, quench, pelletise and remove surface water. Exclude film extrusion,
   stretching and heat treatment. Crystallisation and solid-state polycondensation
   (SSP) would extend the boundary for higher IV grades and require a separate target.

The closest analogue, `pet-1`, uses purified terephthalic acid, removes water
and includes SSP for bottles. Retain its melt finishing and glycol recovery
concepts only. The naphthalene diester requires methanol handling and a different
reaction sequence. The split into prepolymer and finishing stages is **ASSUMED**
for equipment scoping within the batch operation [1].

## Basis and mass balance

Example 3 [1] charges 2.1 mol EG/mol NDC, 110% excess over net consumption
(or 5% over the two EG needed for complete conversion to bis-hydroxyethyl ester).
Use 400 ppm manganese acetate, 250 ppm phosphoric acid and 200 ppm germanium
dioxide by mass. **ASSUMED** dry chip basis and complete additive retention
for bookkeeping give 0.400, 0.250 and 0.200 kg respectively. Confirm the dose
denominator, hydration and retained species before design.

Calculated for 999.150 kg of repeat units, neglecting chain ends and side reactions.
The ideal net equation is C₁₄H₁₂O₄ + C₂H₆O₂ → C₁₄H₁₀O₄ + 2 CH₄O.
Using rounded formula masses in kg/kmol gives
244.246 + 62.068 = 242.230 + 2 × 32.042.

| Stream | kg per tonne of chip | Basis |
| --- | ---: | --- |
| NDC feed | 1,007.466 | One equivalent |
| Gross EG charge | 537.638 | Fresh plus return |
| Fresh EG | 256.018 | One equivalent at ideal recovery |
| EG recovered and recycled | 281.620 | 1.1 equivalents, ideal ceiling |
| Methanol condensate | 264.334 | Two equivalents, pure component |
| Chip including additives | 1,000.000 | Gate product |

The repeat count is 999.150 / 242.230 kmol. Twice this amount of methanol
weighs 264.334 kg, matching the net feed less chip
(1,007.466 + 256.018 + 0.850 − 1,000.000). The ideal mass residual is
0.000 kg at displayed precision. Gross condensables also include the EG return.

**ASSUMED** complete recovery sets a lower bound on EG makeup. Actual recovery,
diethylene glycol formation and incorporation, acetaldehyde in vents and
condensate, purge, fines and other losses are **OPEN**. Measure these and
chain ends to reconcile the plant residual before assigning a yield or methanol credit.

## Operating conditions and utilities

Interchange temperature, pressure and time, prepolymer and finisher temperatures,
absolute vacuum levels and residence times are **OPEN**. Example 3 [1] specifies
an IV endpoint. Its film processing conditions cannot size the polymer reactors.
Heat (GJ/t chip) and electricity (kWh/t chip) are both **OPEN**, including
glycol purification, vacuum generation and pelletising.

## Open points

Prioritise a site-specific batch record with IV test method and cycle profile,
paired overhead assays and recycle flow, and metered utility totals per saleable
tonne. Confirm polymer-grade NDC supply and a separate upstream boundary before
connecting the route to a supply inventory.

## Source register

1. [US20040247916A1](https://patents.google.com/patent/US20040247916A1/en),
   Example 3, paragraph [0108], batch formulation, IV and film use.
2. [Teijin, Teonex](https://www.teijin-resin.com/products/teonex),
   opening product overview, commercial PEN resin.
3. [C&EN, Indorama will acquire](https://cen.acs.org/articles/95/i41/Indorama-acquire.html),
   16 October 2017, opening paragraph on the film business.
4. [Indorama Ventures, IVL’s NDC Site](https://www.indoramaventures.com/en/updates/naphthalates/1396/ivls-ndc-site),
   25 March 2020, opening paragraph on IVXP at Decatur.
5. [USGS, Soda Ash in 1997](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/soda-ash/610497.pdf#page=5),
   PDF page 5, paragraph on Amoco's NDC start-up.

The Carbon Minds listing in #1140 was a discovery lead only. No licensed database
or encyclopedia values were used.
