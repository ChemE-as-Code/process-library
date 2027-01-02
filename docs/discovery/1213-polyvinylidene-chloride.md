---
stage: design-brief/v1
issue: 1213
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
  target: absent
---
# Polyvinylidene chloride · dry methyl acrylate copolymer for film extrusion

[Issue #1213](https://github.com/ChemE-as-Code/process-library/issues/1213) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not assessed*.

## Which PVDC leaves the plant?

**ASSUMED reference grade** — dry vinylidene chloride (VDC) / methyl acrylate (MA)
base resin for blown barrier film. Select the MA option in (1), claim 3, with
**4.2–6.5 mol% MA** in the polymer. For a binary copolymer the VDC balance is
*calculated* as 100 − 6.5 to 100 − 4.2 = 93.5–95.8 mol%. This band comes from
a film claim. It does not establish a supplier specification or demonstrate
that a particular batch meets all the film performance criteria.

The homopolymer contains only VDC units. Stiffness, cracking and crystallisation
behaviour limit its usefulness in flexible film (1). Commercial PVDC includes
VDC/vinyl chloride and VDC/MA copolymers (2, 1). Acrylonitrile is another
possible comonomer (2). Neither vinyl chloride nor acrylonitrile belongs in
the selected recipe. An aqueous coating latex would also require a different
product basis because water would leave with the saleable dispersion.

## Suspension route and gate

Use the batch example in (1), paragraph 00094, as the route precedent.
Its initial MA mass fraction among monomers is *calculated* as
36.8 / (731 + 36.8) × 100 = 4.79 wt%. This is a feed ratio. Verify incorporated
mol% independently because conversion is incomplete and the two monomers
need not react in their charge ratio.

**ASSUMED** functional unit and capacity are 1 t of dry base resin including
retained additives at the plant gate and 10,000 t/year of that product.
This scale is a modelling choice. Industrial deployment of this specific
route and grade remains **OPEN**.

| Stage | Inside the proposed boundary (ASSUMED) | Outside |
| --- | --- | --- |
| Supply | Receive and meter VDC, MA, water and auxiliaries | Monomer and auxiliary production |
| Reaction | Agitate the aqueous suspension, initiate radical copolymerisation and control batch temperature | Emulsion polymerisation and latex finishing |
| Recovery | Withdraw unreacted vapour, vacuum-strip the heated slurry, separate water and air-dry resin (1) | Further blending with plasticisers and heat stabilisers, pelletising and film extrusion |
| Releases | Collect vapours, condense recoverable material and treat remaining gas and water on site (ASSUMED) | Off-site waste treatment and product use or disposal |

Account for the peroxide initiator tert-butyl peroxy-2-ethylhexanoate,
hydroxypropyl methylcellulose as suspension stabiliser, tetrasodium
pyrophosphate as acid scavenger, the hindered phenol BHT and epoxidised
soybean oil (1). The example lists no separate emulsifying surfactant.
**ASSUMED** no additional surfactant or finishing stabiliser at this gate.
Keep the subsequent formulation in paragraph 00095 separate.

## Inventory questions before modelling

At roughly 93 wt% conversion (1), the example leaves *calculated*
(731 + 36.8) × (1 − 0.93) ≈ 54 kg of unconverted monomers per batch
before recovery. This quantity cannot be booked as an air emission.

**ASSUMED inventory plan** — close separate VDC and MA balances across
reactor venting, vacuum exhaust, condensate, separated water, dryer exhaust
and residual monomer in released resin. Track chlorinated tank vents and
transfer leaks separately. Measure captured VDC returned to feed, purge sent
for destruction and post-treatment stack releases before assigning any
recycle credit. Include resin fines, wash water, cooling, vacuum power,
agitation and drying heat. **OPEN** items include recovery efficiencies,
residual limits and assays, additive retention, dry yield, cycle time and
utility duties.

## Library fit

The repository's `vinylidene-chloride` coverage entry lists three monomer
variants. The `vinylidene-chloride-1` design brief covers upstream VDC
production. The closest polymer entries are `pvc-1` and `polyvinyl-alcohol-1`.
The distinct feed pair and dry copolymer output warrant a separate process
if qualified later. Suggested ID only — `polyvinylidene-chloride-1`.
No open production statistic was established for this grade, so volume
and coverage remain **OPEN**.

## Source register

The Ullmann and Kirk-Othmer chapters in #1213 are reading pointers only.
No design values or content were taken from either chapter.

1. WIPO, [WO 2006/044113 A1](https://patents.google.com/patent/WO2006044113A1/en),
   paragraphs 0004 (film behaviour), 00075–00076 (additives), 00094–00095
   (batch and subsequent blend) and claim 3 (composition). Reuse basis —
   factual inputs from a public patent application, independently summarised
   with original calculations.
2. US Patent and Trademark Office, [US 4501848 A](https://patents.google.com/patent/US4501848A/en),
   description, base-resin selection paragraph and discussion of commercial
   Saran resins. Reuse basis — chemical identities and historical commercial
   availability from a public patent, paraphrased.
