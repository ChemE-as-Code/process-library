---
stage: design-brief/v1
issue: 1146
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
  target: present
acceptance:
  brief:
    document: 1146-polyacrylamide.md
    issue: 1146
    author: codex
  sha256: 98dbe2262e475d9f2f6036e0e1c53f3621d91db658be93b1aa079a6f161fe441
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and evidence uses 120,000 t/y of packed powder from two 60,000 t/y lines; the
          balance is per 1,000 kg. It notes that the same permit file also lists 100,000 t/y.
      feeds:
        state: present
        evidence: Balance gives 443.82 kg acrylonitrile, 234.45 kg acrylic acid, 130.25 kg sodium hydroxide,
          2,035.77 kg water, 2.52 kg initiators and 3.78 kg lubricant per tonne of powder.
      product_grade_state:
        state: present
        evidence: Product and evidence selects soluble, linear anionic acrylamide and sodium acrylate
          powder with 10% moisture, 0.1 to 1.5 mm particles and about 28 mol% charge; molar mass, viscosity
          and residual monomer are OPEN.
      route:
        state: present
        evidence: Battery limits selects enzymatic hydration of acrylonitrile to 50% acrylamide, then
          batch gel copolymerisation, granulation, gas drying and milling; copper hydration, a belt line
          and inverse emulsion are variants.
      boundary:
        state: present
        evidence: Battery limits runs from receipt of acrylonitrile and catalyst to packed powder, with
          vent and dust collection inside; feed and catalyst manufacture, utilities, final waste treatment
          and dilution are outside.
      assumptions:
        state: present
        evidence: 'Marked in place: the masked permit feeds read as acrylonitrile and acrylic acid, full
          conversion, 30% gel solids, no evaporation before drying, continuous full gas draw and a Dutch
          gas heating value.'
      comparison:
        state: present
        evidence: Balance compares the stoichiometric 443.82 kg nitrile with 445.57 kg from the permit
          feed; Utility basis compares 11.45 GJ/t with about 8.3 GJ/t from a later review opinion.
      target:
        state: present
        evidence: 'Recommendation names one reconciled operating campaign to deliver with #925, covering
          solution transfer, product assay, wash and waste flows, metered dryer fuel and heat removal.'
    consistency:
      confirmed: false
      evidence: 'Recomputed 1.189 t solution per tonne, 71.34% allocation, 8.364 kmol hydration, the 28
        mol% and 3.61 meq/g charge, neutralisation, 1,290.59 kg dilution and 2,035.77 kg total water,
        the +6.89 and +0.119 kg/t residuals, 666 MJ/t and 11.45 and 8.3 GJ/t; all reproduce. Mismatch:
        capacity, product, boundary and balance describe packed powder, but Recommendation gives the powder
        model to #925 and uses #1146 for a separate process supplying 50% acrylamide solution. The basis
        and product would then change.'
    sources:
      confirmed: false
      evidence: 'Confirmed: (1) lines, 200,000 t/y monomer capacity, hydration at 12 to 25 °C in four
        stages and two finishers, 79.6 kJ/mol, gel and powder data, all annual feeds, the 100,000 t/y
        entry, gas rates and residues; (2) both hydration methods and 53 million kg; (5) the general solvent
        and heat-removal point on p. 29; (7) 31.65 MJ/Nm³ on p. 40. Unread: (3) (robots.txt) and (4) (pages
        without extractable text). For (6) only the package page was seen, not the weights. The 3,600
        Nm³/h review opinion, cited through #925, was not followed.'
    open:
    - 'Ownership and process boundary are explicitly left to maintainers: whether #925 owns the powder
      model and #1146 becomes an acrylamide solution process. Needed: that decision, and then capacity,
      product and balance restated for the chosen #1146 scope.'
    - 'The brief asks for evidence of commissioning and a grade-specific residual monomer test before
      a process entry is proposed. Needed: both, or a person''s decision to start without them.'
    - 'The permit file supports two outputs, 120,000 t/y as line capacity and 100,000 t/y in its product
      list, and the brief divides annual feeds by 120,000. Needed: which output the feeds belong to, since
      every per-tonne value scales with it.'
    - 'Sources not confirmed. (3) (EP 3153582, robots.txt) supports the nitrile identity by a hydration
      assay; (4) (US 10647823, no extractable text) the cationic belt variant; the review opinion behind
      3,600 Nm³/h is cited only through #925 and was not followed; the weights in (6) were not seen. Needed:
      a reading of (3) paragraph 102 and of the opinion, p. 9.'
    deferred:
    - Gel chilling, refrigeration and dryer design follow once the process boundary is set.
    - Molar mass, solution viscosity and a drinking-water specification are grade work.
    - The open mass residuals, catalyst balance and wash water need operating data.
---
# Polyacrylamide from acrylonitrile

[Issue #1146](https://github.com/ChemE-as-Code/process-library/issues/1146) · P3 · Unreviewed discovery brief

**Use one powder line design with two possible monomer boundaries.** The
[flocculant brief (#925)](925-coagulants-flocculants.md) starts with purchased
acrylamide solution. Here the plant makes that solution on site. Keeping a
metering point between the two units lets both briefs share a polymer model.

## Product and evidence

Select soluble, linear anionic acrylamide–sodium acrylate flocculant powder.
SNF's Gravelines application (1, pp. 7–8, 14–16) supports two 60,000 t/y lines,
10 wt% moisture (90 wt% solids, *calculated*) and 0.1–1.5 mm particles.
Use **120,000 t/y as packed** for the pair. The file also lists 100,000 t/y
on p. 18. The discrepancy is **OPEN**. These are projections. Operation of
the integrated route at this scale remains **unverified**.

The annual mix implies about 28 mol% anionic units, or 3.61 meq/g dry
copolymer (*calculated* below assuming full ionisation). Actual grade charge
density, molar mass distribution, solution viscosity and residual acrylamide
release specification are **OPEN**. The mix cannot qualify a drinking-water grade.

Gel processing gives both a plant feed estimate and a measurable drying load.
An [inverse-emulsion liquid (#984)](984-synthetic-soil-conditioners.md) would
ship carrier oil, water and surfactants and bypass powder finishing. Compare
such products per tonne of active polymer after matching charge and viscosity.

## Battery limits

- Receive acrylonitrile, treated water and purchased nitrile hydratase catalyst.
  Hydrate at atmospheric pressure and 12–25 °C in four stages with two
  finishing vessels, then filter out catalyst and transfer 50 wt% acrylamide
  to storage (1, pp. 9–11). The permit masks the nitrile name. Its identity
  as acrylonitrile is **ASSUMED**, supported by the *Rhodococcus* nitrile
  hydratase named on p. 10, the chemistry (2, 3) and the feed check below.
  Copper hydration (2) is a separate variant requiring catalyst recovery and a
  copper carryover specification. The enzyme route has site-specific evidence.
- Neutralise acrylic acid with caustic, blend with acrylamide and water,
  chill, strip oxygen with nitrogen and initiate batch gel polymerisation
  in tubes. Break up the gel, granulate, gas-dry, mill, screen, recycle
  fines and pack (1, pp. 14–16). Direct copolymerisation avoids a separate
  alkaline hydrolysis step and its ammonia stream. A continuous cationic
  belt example (4) cannot establish residence time for this grade.
- Include vent and dust collection. Export filter cake, wastewater and
  exhaust at the fence. Exclude upstream feed manufacture, catalyst
  production, utility generation, final waste treatment and customer dilution.

## Balance for 1,000 kg of packed powder

All rates below are *calculated* in kg/t. Divide annual polymer feeds in
(1, p. 18) by 120,000 and multiply by 1,000. **ASSUMED** full conversion,
pure reactants on an active basis and no evaporation before drying.
Molar masses in kg/kmol use rounded formula weights (6).

**On-site monomer.** The polymer lines take 142,680 / 120,000 = 1.189 t
of solution per tonne, leaving 57,320 t/y of the 200,000 t/y solution
for export (1, pp. 9, 18). Allocate only 142,680 / 200,000 = 71.34%
of proportional monomer inputs to powder.

C₃H₃N + H₂O → C₃H₅NO consumes one kmol of water per kmol of nitrile.
The issue's 0.418 kg/kg conflicts with **18.015 / 53.064 = 0.3395 kg
water/kg acrylonitrile**. Thus 594.50 / 71.079 = 8.364 kmol requires
443.82 kg nitrile and 150.68 kg reaction water. Another 594.50 kg water
stays in solution. As a check, the masked feed gives
74,948 × 0.7134 / 120 = 445.57 kg/t. The 1.74 kg/t difference
(before rounding) could include purity or losses. Its fate is **OPEN**.

**Polymer feeds.** Interpret the masked 90% feed as acrylic acid
(**ASSUMED**, sodium acrylate preparation on p. 8 and near-equimolar
caustic on p. 18). Each solution contributes 31,260 / 120 = 260.50 kg/t.

| Stream | Active material or supplied additive | Water carried or formed |
| --- | ---: | ---: |
| Internal acrylamide solution | 594.50 | 594.50 |
| Acrylic acid | 234.45 | 26.05 |
| Sodium hydroxide | 130.25 | 130.25 |
| Neutralisation products | 305.97 sodium acrylate and 0.12 excess NaOH | 58.61 |
| Initiators, as supplied (AZDN, TBHP, sodium persulfate) | 300 / 120 = 2.50, 0.5 / 120 = 0.0042, 1.5 / 120 = 0.0125 | Formulation **OPEN** |
| Lubricant | 454 / 120 = 3.78 as supplied | **OPEN** |

Acid supplies 234.45 / 72.063 = 3.253 kmol against 130.25 / 39.997 =
3.257 kmol base. Neutralisation forms 3.253 × 18.015 kg water.
Addition polymerisation gives 594.50 + 305.97 = 900.47 kg theoretical
copolymer without further water release. Charge follows from
3.253 / (8.364 + 3.253) and 3,253 / 900.47 equivalents/kg.

**Water ledger.** At **ASSUMED** 30% gel solids within the permit range
(1, p. 15), use the packed solids target for a first estimate. Gel water
is 900 × 0.70 / 0.30 = 2,100 kg. Add 2,100 − 594.50 − 26.05 − 130.25
− 58.61 = **1,290.59 kg dilution water**. Drying removes 2,100 − 100 =
**2,000 kg water**. Total separate water supply including hydration and
solution make-up is 150.68 + 594.50 + 1,290.59 = 2,035.77 kg/t before
washing. Wash water and its return to treatment are **OPEN**. The site
estimate includes cooling and water purification (1, pp. 19–21).

**Open residual.** On stoichiometric nitrile feed, inputs minus powder
and dryer water are 443.82 + 2,035.77 + 521.00 + 2.517 + 3.78 − 3,000
= **+6.89 kg/t**. Reconcile additive retention, initiator gases, dust,
organic vapour and annual rounding before assigning a yield.

**Filter aid.** The site lists 120 t/y of diatomite feed (1, p. 18) and
100 t/y of residue (1, p. 24). Allocating 71.34% to powder gives
0.713 and 0.595 kg/t respectively (*calculated*). The apparent difference
of **+0.119 kg/t** before rounding remains **OPEN** pending confirmation
of residue composition and moisture. Keep it separate from the +6.89 kg/t
above. Catalyst, stabilisers, purge gas and washes also need separate balances.

## Utility basis

Hydration releases 79.6 kJ/mol (1, p. 10). The reaction heat to remove
is 79.6 MJ/kmol × 8.364 kmol/t = **about 666 MJ/t powder** (*calculated*).
The refrigeration load, its electricity demand and gel feed chilling
duty remain **OPEN**.

The polymer allocation is 4,956 of 5,415 Nm³/h gas (1, pp. 8, 19).
At **ASSUMED** continuous full draw, 4,956 × 8,760 / 120,000 =
361.8 Nm³/t. Applying the **ASSUMED** Dutch gas proxy from (7) gives
361.8 × 31.65 / 1,000 = **11.45 GJ/t fuel input** on a lower heating
value basis, or 5.73 GJ/t water removed (*calculated*). Treat 11.45 GJ/t
as an **upper value**. Ae opinion 2020-45, p. 9 (via
[#925, source 9](925-coagulants-flocculants.md)), reports 3,600 instead
of 5,415 Nm³/h for the whole first phase. Even assigning all that gas to
powder gives at most **about 8.3 GJ/t** (*calculated* as
3,600 × 8,760 × 31.65 / 120,000 / 1,000). Resolve the conflicting rates
before estimating delivered heat. The site's kVA estimates need load profiles
and power factors before conversion to kWh/t.

## Library interfaces

| Entry | Connection to qualify |
| --- | --- |
| [acrylonitrile-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylonitrile-1) | Nitrile purity and inhibitor limits for hydration |
| [acrylic-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylic-acid-1), [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Adjust acid and caustic concentrations against dilution water |
| [polyacrylic-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyacrylic-acid-1) | Compare neutralisation only. Dispersant performance differs |
| [Superabsorbent polymers (#814)](814-superabsorbent-polymers.md) | Compare gel handling and drying. Exclude crosslinking |
| [wwtp-*](https://github.com/ChemE-as-Code/process-library/tree/main/processes/wwtp-a2o) | Screen clarification applications separately from cationic sludge conditioning |
| [kraft-pulp-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/kraft-pulp-1), [iron-ore beneficiation](1615-iron-ore-beneficiation.md) | Candidate effluent clarification and tailings thickening users. Grade and dose **OPEN** |

## Recommendation

**Ownership and process boundary remain OPEN** for maintainers. Recommend
that [#925](925-coagulants-flocculants.md) own the shared anionic powder
model and [#999](999-polymer-flocculants.md) retain its proposed polyDADMAC
solution. Use #1146 for a separate acrylamide process supplying 50 wt%
solution. The 57,320 t/y available for export justifies tracking monomer
production separately and lets the powder model accept purchased solution.

Keep **P3**. US 2019 CDR reports about 53 million kg acrylamide with
confidential omissions (2). This supports monomer demand only. Neither
that total nor generic polymer guidance (5) verifies the selected line.
Next deliver one reconciled operating campaign with #925 covering solution
transfer, product assay, wash and waste flows, metered dryer fuel and
heat removal during polymerisation. Require evidence of commissioning
and a grade-specific residual monomer test before proposing a process entry.

## Sources and reuse

1. Bertin Technologies for SNF, [Gravelines permit file, part 3](https://www.eib.org/attachments/registers/87921888.pdf),
   009441-101-DE003-A, printed pp. 7–11, 14–16, 18–21 and 24. EIB public
   register. Company rights reserved, factual inputs only.
2. US EPA, [Acrylamide supply chain profile](https://www.epa.gov/system/files/documents/2023-03/Acrylamide%20Supply%20Chain%20Profile.pdf),
   manufacturing description and 2020 CDR summary, pp. 2–3. US federal
   work, public domain in the US for agency material.
3. [EP 3153582 A1](https://patentimages.storage.googleapis.com/a9/85/87/892999a06b749a/EP3153582A1.pdf),
   p. 15, single column, lines 31–34, paragraph 0102. Acrylonitrile
   hydration assay only. Public patent disclosure, facts only, no licence inferred.
4. [US 10647823 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10647823),
   col. 7, lines 41–58, belt example via [#925](925-coagulants-flocculants.md).
   Public patent disclosure, facts only, no licence inferred.
5. European Commission, [Polymers BREF, October 2006 final draft](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf),
   printed p. 29 on solvent and heat removal. Commission copyright,
   factual context only.
6. [Chemicals](https://github.com/CalebBell/chemicals) 1.5.2, molecular
   weights via [#925](925-coagulants-flocculants.md), MIT, arithmetic here.
7. Kortes and van Dril, [PBL/TNO Dutch aluminium study](https://pbl.nl/downloads/pbl-2019-decarbonisation-options-for-the-dutch-aluminium-industry-3479pdf),
   p. 35 and p. 40 n. 32 via [#925](925-coagulants-flocculants.md).
   Reuse with attribution. Gas property only.
