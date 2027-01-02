---
stage: design-brief/v1
issue: 1123
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: mineral products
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
    document: 1123-ground-calcium-carbonate.md
    issue: 1123
    author: codex
  sha256: 02806f0b95fb75ace8feec1c98785fae37e1691797dee41f2a9cd360e0957bdd
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The opening sets 1,000 kg of dry mineral in saleable powder at the bulk silo outlet;
          Route and scale adds a single line at 5.7 t/h.
      feeds:
        state: present
        evidence: Screening balance takes 1,005 kg dry limestone with 2 kg water per functional unit (ASSUMED),
          bought crushed, washed and dry; no water, dispersant or grinding aid is used.
      product_grade_state:
        state: present
        evidence: 'Uncoated powder to the EAMC-05 sheet: d97 20 ± 2 µm, d50 at most 4.5 µm, brightness
          at least 96%, moisture at most 0.20%; the 98.98% CaCO3 minimum applies to the stone.'
      route:
        state: present
        evidence: Dry ball milling with air classification is chosen as the screening case. A table roller
          mill remains a candidate for the final selection after trials, and wet milling is set aside
          for this grade.
      boundary:
        state: present
        evidence: Purchased stone to silo runs from receiving screen to silo with mill, classifier, filter
          and fan; quarrying, crushing, washing, supplier drying, coating, packing and delivery are excluded.
      assumptions:
        state: present
        evidence: Screening balance marks all streams except the functional unit as ASSUMED (4.9 kg discard,
          0.1 kg dust, 1 kg vapour); external drying heat is ASSUMED zero.
      comparison:
        state: present
        evidence: Utilities and releases compares 95-100 kWh/t from the vendor curve with 80 kWh/t in
          the library's ground limestone activity and about 73 kWh/t from the drive ratings of a roller
          mill.
      target:
        state: absent
        evidence: 'Evidence needed lists plant data and trials in two tiers, without choosing one as the
          next output. Close call: the second tier mentions closing the fan, filter and humidity balances.'
    consistency:
      confirmed: true
      evidence: 'Recomputed: solids 1,005 - 1,000 - 4.9 - 0.1 = 0 and water 2 - 1 - 1 = 0; moisture 0.10%,
        within the 0.20% limit; 315 + 132 + 355 = 802 kW over 11 t/h gives 73 kWh/t; 80 kWh/t is 16-20%
        below 95-100. The limestone and ground limestone activities exist in the library with the stated
        0.08 kWh/kg. Leaving the final choice between two dry mills open does not conflict with the ball
        mill screening case. The items present agree.'
    sources:
      confirmed: true
      evidence: 'Both linked sources were read. EAMC sheet: all EAMC-05 limits, the 98.98% minimum listed
        for the raw material, and Alpine equipment named in the grade text. Hosokawa Alpine brochure:
        5.7 t/h at 20 µm for the stated mill and classifier, the 8-40 µm range, drive ratings, 11 t/h
        and up to 25% saving claimed for the roller mill. The energy chart on page 3 was checked as an
        image: the ball mill curve ends just below 100 kWh/t at 20 µm and the wet mill curve stops at
        5 µm. The two library activities cited match. The Ullmann chapters are declared unread and carry
        no value.'
    open: []
    deferred:
    - Trials on one stone to choose between the ball mill and the roller mill at both size limits.
    - Metered site electricity, its split among mill, classifier and fan, and measured dust and reject
      rates.
    - Air humidity balance and dryer need, silica exposure and noise.
---
# Ground calcium carbonate for fillers

Discovery brief for [#1123](https://github.com/ChemE-as-Code/process-library/issues/1123), under [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and #306. Priority P3. Unreviewed, calculation maturity not assessed, no process ID reserved.

**Use dry ball milling and air classification as the screening case** for an uncoated limestone powder. The functional unit is **1,000 kg of dry mineral in saleable powder at the bulk silo outlet**. The design target is East Asia Mineral Joint Stock Company's [EAMC-05 technical sheet](https://www.eamcvina.vn/cdn/eamc/BaiViet/TaiLieu/EAMC_Products_Introduction-English.pdf) (Product Specification and Chemical Analysis of Raw Material). The top cut d97 is 20 ± 2 µm, d50 at most 4.5 µm, brightness at least 96% and dispatch moisture at most 0.20%. The minimum 98.98% CaCO₃ applies to the stone. Air classification alone cannot guarantee brightness or correct a poor feed assay.

## Route and scale

- **Dry ball mill.** Use a single line at **5.7 t/h** of powder for screening, from the 20 µm d97 column for SO-CL-SF 270/400 with 800 TTD in [Hosokawa Alpine's GCC brochure](https://www.hosokawa-alpine.com/fileadmin/mechanische-verfahrenstechnik/Brosch%C3%BCren/Industrien/metall/GCC/0198-EN-2020-03_GCC.pdf), Super Orion technical specifications. EAMC identifies Alpine equipment in its grade description. The actual circuit and sustained output at EAMC are **OPEN**. The vendor rating does not establish simultaneous compliance with the median and brightness limits.
- **Dry table roller mill.** The AWM-F has an integrated classifier and a rated d97 range of 8–40 µm (Alpine, p. 12), which includes 20 µm. The issue's *Air Classifying* comment also identifies this option. Final selection between the two dry mills remains **OPEN** pending trials on the same stone at both product size limits with comparable electricity measurements.
- **Wet.** Alpine's ANR-CL + Cell Mill curve ends at d97 = 5 µm (p. 3), well below the 20 µm target. An agitated media mill can produce slurry for direct use or subsequent drying (same brochure, ANR-CL and Cell Mill sections). For comparison, assume hydraulic classification with coarse underflow recycled and fine overflow sent to slurry storage. Named plant throughput with that arrangement is **OPEN**. Slurry could suit a nearby aqueous user. For this powder grade it introduces water removal and potential dispersant carryover without a demonstrated need for finer grinding.

## Purchased stone to silo

Start with purchased crushed, washed, sufficiently dry limestone. The library's open `limestone` activity in `lci/open/metals-minerals.yaml` supplies the upstream quarry proxy. Leave extraction, haulage, crushing, washing and any supplier drying upstream. Verify moisture and purity before using that proxy.

Screen out unsuitable feed, meter accepted stone to the mill and convey ground solids in air to the classifier. Return coarse particles to the mill. Collect fines in a fabric filter feeding the silo, with an induced-draft fan downstream. Exclude coating, packing, delivery and use. The neighbouring `lime-1` makes quicklime in a kiln. This circuit retains carbonate and has **no calcination CO₂**. Precipitated calcium carbonate requires chemical formation of new crystals and belongs in a separate process.

## Screening balance

All stream amounts below except the functional unit are **ASSUMED** in kg per functional unit. This deliberately tests a dry feed with small handling losses. The reject is a receiving discard, separate from internal classifier recycle.

| Stream | Dry mineral | Water |
|---|---:|---:|
| Purchased rock in | 1,005 | 2 |
| Silo powder out | 1,000 | 1 |
| Screen discard out | 4.9 | 0 |
| Escaped dust out | 0.1 | 0 |
| Vent vapour out | 0 | 1 |

Calculated closure in kg is 1,005 − 1,000 − 4.9 − 0.1 = 0 for solids and 2 − 1 − 1 = 0 for water. Powder moisture is 100 × 1 / (1,000 + 1) ≈ 0.10% wet basis. No process water, dispersant, grinding aid or saleable by-product is assumed. Filter catch goes into product. The dust allowance is unverified and unsuitable for emissions reporting.

## Utilities and releases

At d97 = 20 µm, use **approximately 95–100 kWh/t of dry product** for ball milling and air classification. This is an unmetered vendor estimate read from Alpine's SO + TTD specific energy curve (p. 3). The library's ASSUMED proxy for unspecified fineness in `calcium-carbonate-ground-limestone-filler` (`lci/open/inorganics-gases-fertilisers.yaml`) converts to 0.08 kWh/kg × 1,000 kg/t = 80 kWh/t. Relative to the curve, the proxy looks **roughly 20% low** for this ball-mill case (1 − 80/95 ≈ 16% to 1 − 80/100 = 20%). Metered site demand and the ball-mill circuit's power split among mill, classifier and fan remain **OPEN**.

For the AWM-F 1500 at the same cut, Alpine lists 315 + 132 + 355 = 802 kW of drive power and 11 t/h of output (p. 12). Dividing 802 kW by 11 t/h gives **about 73 kWh/t** at listed power. Actual drive loads can differ. Alpine claims up to 25% energy savings versus ball grinding.

External drying heat is **ASSUMED zero** with evaporation into ventilation air using mill waste heat. Check the air humidity balance and seasonal feed moisture before omitting a dryer.

Enclose transfers and extract dust at the screen and silo. Check filter exhaust and fugitive losses separately. Test the rock for quartz and monitor respirable crystalline silica during handling and filter maintenance. Assess mill and fan noise at operator positions and evaluate acoustic enclosures. The dry case has no routine process effluent. A wet alternative needs a water balance covering recycle, slurry export, washdown and purge treatment for suspended fines and residual dispersant.

## Evidence needed

- **Tier 1.** Obtain a named site's matched feed and dispatch assays, size distributions and measurement methods, moisture range, throughput, reject weights and fate, dust measurements and metered electricity and fuel per dry tonne. Confirm supplier conditioning to avoid missing or double counting drying.
- **Tier 2.** Measure feed grindability, mill power and discharge size distribution, classifier partition curve and circulating load. Close fan flow and pressure drop, filter recovery and the heat and humidity balance. Validate predicted yield, both size limits and energy against a separate operating run.

The linked producer and equipment documents were read for this brief. The Ullmann chapters *Lime and Limestone* and *Air Classifying* remain unread leads. No external inventory database records were used.
