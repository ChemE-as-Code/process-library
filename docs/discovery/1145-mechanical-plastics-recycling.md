---
stage: design-brief/v1
issue: 1145
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: mechanical recycling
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
    document: 1145-mechanical-plastics-recycling.md
    issue: 1145
    author: codex
  sha256: 145bf1c20bddf4f4a1ba1712f871b4b63eeafe3445dd94d9c819c4df2364ba6c
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Reference product sets 1,000 kg of melt-filtered recycled PET pellets at the silo as
          the rate basis. No plant capacity is given.
      feeds:
        state: present
        evidence: Sorted PET bottle bales, 1,250 kg per tonne, ASSUMED as APR Grade A with 2-10% thermoforms
          and at least 94% PET fraction, plus 23.8 kg of caustic, small wash chemicals, 0.395 m³ of water,
          939 kWh and 75.4 m³ of gas.
      product_grade_state:
        state: present
        evidence: Recycled PET pellets for non-food fibre extrusion, without virgin blending or solid-state
          treatment, at the pellet silo. Viscosity, moisture, colour and PVC limits are left OPEN for
          a buyer.
      route:
        state: present
        evidence: Bale opening, metal and colour sorting, shredding, hot caustic wash, float separation,
          rinse and dry, then extrusion with venting, melt filtration and pelletising; HDPE and PP are
          separate variants.
      boundary:
        state: present
        evidence: Starts at receipt of sorted bales and ends at the pellet silo; collection, baling, inbound
          freight, off-site waste treatment and fibre spinning are excluded.
      assumptions:
        state: present
        evidence: 'ASSUMED: one tonne of flake gives one tonne of pellets, the survey''s mixed intake
          stands for the bale grade, its utilities are 98% PET shares, and finishing needs no extra gas.'
      comparison:
        state: present
        evidence: 'Screening balance tests the survey against itself: coproducts of 12.5 kg from the intake
          share against about 20 kg from the 98% output share, and landfill of 220 kg against 228.75 kg
          of contaminants.'
      target:
        state: present
        evidence: 'Next deliverable names a permit and operating records of one plant for a common period,
          to close the stage balances. Thin: these are records to obtain.'
    consistency:
      confirmed: true
      evidence: Recomputed the 80% recovery, 12.5 and 228.75 kg with 8.75 kg left over, 224.5 kg of gate
        landfill and the 25.5 kg remainder, the 20 kg cross-check, 0.395 m³ of water, 75.4 m³ of gas,
        459, 481 and 939 kWh, and 468 kWh after the 98% correction. All agree within rounding. Feed, product,
        route and boundary describe one PET line, and the unresolved allocation is stated.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] four reclaimers, 1,250 lb of intake, every chemical, water, effluent,
        landfill and energy figure, 80% recovery, 18.3% contaminants, just over 1% coproducts, the 98%
        allocation, 218 kWh for pelletising and sale as food or non-food resin; bale breaking, sorting,
        flaking and caustic washing are also described there. [2] Grade A at 94% or above, 2-10% thermoforms,
        caps and labels counted in the PET fraction, and PVC not allowed. Not read: [3], whose host returned
        only a temporary unavailability notice; the brief uses it for the process sequence.'
    open:
    - 'Source [3] could not be read (the host returned only a temporary unavailability notice). With [1]
      it carries the flake-to-pellet sequence, and [1] does not describe float separation, venting or
      melt filtration. Needed: a reading of its section 2.1.7.2, or another source for these steps.'
    deferred:
    - Buyer limits for viscosity, moisture, colour and foreign polymers.
    - Stage yields for sorting, washing and melt filtration, and weighed rejects.
    - Allocation of collection and sorting burdens and of coproducts at the inventory stage.
---
# Mechanical recycling of post-consumer PET bottles

**Unreviewed discovery brief for [#1145](https://github.com/ChemE-as-Code/process-library/issues/1145)** under #306 and #174. Priority P3. No process ID reserved. Calculation maturity unassessed.

## Reference product and battery limits

Deliver **1,000 kg of melt-filtered recycled PET pellets from washed and dried flake** at the pellet silo. Target non-food fibre extrusion without virgin blending or solid-state post-condensation (ASSUMED). The silo moisture limit is **OPEN**. Assume the fibre spinner dries the pellets before extrusion outside the gate. Release requires a buyer's limits for intrinsic viscosity, moisture, colour, PVC and other foreign polymers (**OPEN**). No bottle-grade or food-contact claim.

Choose PET because a US survey of four reclaimers [1] distinguishes washed flake production from the extra power for pellets. This supports an industrial route, though deployment of this exact feed and product combination remains **OPEN**. Washed HDPE rigid-packaging regranulate and washed PP rigid-packaging regranulate remain separate variants. Their recovery and utility requirements need independent balances.

Start at receipt of sorted bales. Exclude collection, primary materials recovery and baling (#1133), inbound freight, off-site waste treatment and fibre spinning. ASSUMED procurement grade is APR Grade A bottles with some PET thermoforms [2]. More than 2% and at most 10% of bale mass is thermoforms. At least 94% counts toward the PET fraction, including attached caps and labels. Thus at most 6% falls outside that fraction (*calculated*), with PVC prohibited. This grade gives no pure-polymer assay. Check incoming moisture, residues, labels, HDPE and PP closures, metals and misplaced PVC separately. The survey includes some flake feed and does not identify this grade [1].

Inside the gate, adopt the following sequence from [1, 3] with separation and finishing details ASSUMED.

1. Open bales, remove metals and sort bottles by resin and colour. Shred accepted packaging into flake.
2. Hot-wash with caustic and surfactant, float off polyolefins, rinse the sinking PET and dry it. Recirculate clarified water and discharge purge and sludge at the site boundary.
3. Extrude dry flake, vent, filter the melt, pelletise, cool and screen. Collect filter residue and off-spec pellets separately.

## Screening balance per tonne of pellets

ASSUMED one tonne of clean flake gives one tonne of pellets for screening. The survey gives finishing electricity alone [1]. Treat its mixed intake as a bale proxy. The resulting yield is optimistic if filtration or start-up removes PET.

- *Calculated* intake is 1,250 kg from [1], table 2-9. Recovery is 1,000 / 1,250 = 80%. The 250 kg difference (20%) includes recoverable material as well as waste.
- Book about 13 kg of useful coproducts (closures and metals among them) from just over 1% of intake [1, p. 2-14]. Use 1% × 1,250 = 12.5 kg as a screening approximation. Unusable contaminants are 18.3% × 1,250 = 228.75 kg, or about 229 kg. This leaves 1,250 − 1,000 − 12.5 − 228.75 = 8.75 kg (about 9 kg) of intake **OPEN**.
- Table 2-9 reports 220 kg landfilled, likely PET’s 98% share [1, p. 2-14]. The apparent 228.75 − 220 = 8.75 kg gap may partly reflect allocation. On that assumption, gate landfill is 220 / 0.98 ≈ 224.5 kg, leaving about 4.3 kg of contaminants with destination **OPEN**. The apparent 30 kg remainder (1,250 − 1,000 − 220) falls to about 25.5 kg at the gate, comprising 12.5 kg of coproducts, 8.75 kg of unclassified intake and that 4.3 kg residual, subject to rounding.
- As a cross-check, PET accounts for 98% of recovered output [1, p. 2-14], implying 1,000 × (1/0.98 − 1) ≈ 20 kg of coproducts instead. This alternative nearly closes the intake balance. Reconcile the two estimates against weighed streams before assigning losses.
- For a measured pellet yield fraction y, multiply intake and flake-stage quantities by 1/y and book 1,000 × (1/y − 1) kg of net finishing loss (*calculated*). Stage yields for sorting, washing and filtration remain **OPEN**.

All survey-based quantities here come from one US study revised in 2011 [1]. The following estimates use table 2-9 per 1,000 kg of flake and the reported pelletising power [1, pp. 2-15–2-16]. Mass ratios carry over directly. For utilities multiply quantities per thousand pounds by 1,000 / 453.59237. Exclude transport.

Franklin [1, p. 2-14] allocates 98% of reclaimer operating burdens to PET. Treat table 2-9 utilities, chemicals, water and effluent as likely PET shares. Estimate plant totals per tonne by dividing those values by 0.98 (about 2% higher). For example, flake electricity rises from about 459 to 468 kWh. The separate pelletising estimate has **OPEN** allocation and equipment coverage, so total gate electricity remains **OPEN**.

| Item | *Calculated* per tonne on survey basis | Interpretation |
| --- | ---: | --- |
| Water | 0.395 m³ | 47.3 US gal × 3.7854 L/gal scaled to a tonne. ASSUMED wash make-up proxy from net site consumption. Gross circulation and purge **OPEN**. |
| Wash chemicals | 23.8 kg active NaOH, 0.76 kg surfactant, 2.87 kg citrus extract, 2.23 kg defoamer and 0.87 kg wetting agent | Doses per output, independent of bath concentration. |
| Wash-water load | 7.26 kg BOD, 20.2 kg COD and 2.98 kg suspended solids | Oxygen demands and solids are separate indicators. Do not sum them as mass losses. |
| Grid power | 939 kWh | (208 + 218) / 0.45359237, about 459 for flake and 481 for pelletising before rounding the total |
| Natural gas | 75.4 m³ | 1,207 ft³ × 0.028317 m³/ft³ scaled to a tonne. Reference conditions **OPEN**. ASSUMED no additional gas for finishing. |

These estimates exclude a small LPG input from the utility summary. A plant balance must include it, other additives and the water leaving with wastes and dryer exhaust.

## Library interfaces

Coordinate with [#339](https://github.com/ChemE-as-Code/process-library/issues/339) on the recycling boundary to avoid counting the same recovered plastic twice. Mechanical processing retains the polymer. Chemical routes take separately assigned feed for molecular conversion.

| Process | Boundary |
| --- | --- |
| `plastic-pyrolysis-1` | Alternative cracking route for qualifying plastic fractions. No automatic transfer of PET rejects. |
| `bhet-pet-glycolysis-1` | Divert eligible PET before extrusion for depolymerisation to BHET. |
| `pet-1` | Virgin PET comparator subject to equivalent grade and use. |
| `polyethylene-1` | Virgin resin comparator for the HDPE variant. |
| `polypropylene-1` | Virgin resin comparator for the PP variant. |
| `waste-incineration-1` | Possible destination for combustible rejects if confirmed. Keep the survey landfill case separate. |

**OPEN allocation decision.** Under [system model §3](../system-model.md#3-wastes-recyclables-and-energy-recovery), where does incoming waste pass the cut-off, and which collection, sorting and baling burdens reach the recycler? Confirm and reverse any survey allocation to recover gate totals before applying the library’s chosen allocation to PET and saleable coproducts. Avoid double allocation and assume no virgin displacement credit.

## Next deliverable

Retain **P3** until one named plant can tie bale assays to saleable pellet quality. Next obtain a permit and operating records for a common period, reconcile weighed rejects and water discharges against intake, and pair utility meters with accepted pellet tonnage. Use those records to close the stage balances and test the buyer's specification.

## Sources and reuse

1. Franklin Associates, [recycled HDPE and PET resin study](https://petresin.org/wp-content/uploads/2023/03/Franklin-LCI-Recycled-HDPE-and-PET-Resin-2010-rev-2011.pdf#page=33), revised 2011, ch. 2, PET reclamation, pp. 2-14–2-16, table 2-9 and following pellet discussion. Public report, no open licence assumed. Selected published primary survey facts and independent conversions only.
2. Association of Plastic Recyclers, [PET bottle bales including thermoforms](https://plasticsrecycling.org/wp-content/uploads/2024/09/APR-BaleSpec-PETBottle-WithThermoforms.pdf), September 2022, p. 1, material definition, grade and contamination limits. Industry guidance, no open licence assumed. Factual acceptance thresholds only.
3. European Commission Joint Research Centre, [JRC132067](https://publications.jrc.ec.europa.eu/repository/bitstream/JRC132067/JRC132067_01.pdf), §2.1.7.2, discussion of flake conversion before §2.1.7.3. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) except where indicated. Boundary paraphrased here. The pelletising loss comes from a licensed GaBi dataset and is excluded.
