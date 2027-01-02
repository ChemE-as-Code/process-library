---
stage: design-brief/v1
issue: 1005
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: inorganic-chemicals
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
    document: 1005-fluorosulfuric-acid.md
    issue: 1005
    author: codex
  sha256: fcbd975aeea4a3fae401f1804b35a96d20b6e5824b8315f2a991111e31463e64
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1 t net at filling as 20 x 50 kg drums, tare excluded; national CDR
          volumes (1-5 million lb in 2020, 0 lb reported for 2021-2023) are given as context, not as a
          plant capacity.
      feeds:
        state: present
        evidence: Purchased anhydrous HF and separate liquid SO3, normalised from the patent example to
          198.90 kg HF and 801.10 kg SO3 per tonne of draw, plus cooling service, electricity, scrubber
          liquid and empty drums.
      product_grade_state:
        state: present
        evidence: A 99 wt% HSO3F liquid in 50 kg drums, read as a mass basis (ASSUMED); at 99 % a tonne
          holds 990 kg HSO3F and 10 kg unspecified material, with free HF left OPEN.
      route:
        state: present
        evidence: Two rows are screened and the first, HF plus SO3 into circulating product acid, is selected
          for merchant production; the oleum-derived SO3 route is rejected because it would bring sulfuric
          acid across the boundary without assay evidence.
      boundary:
        state: present
        evidence: 'In/Out/Outside list: purchased HF and SO3 in, filled drums, treated vent and scrubber
          blowdown out, feed manufacture (hydrogen-fluoride-1, oleum-1, sulfuric-acid-1), wastewater treatment,
          distribution and use outside; captive alkylation and spent-acid regeneration are excluded with
          a reason.'
      assumptions:
        state: present
        evidence: 'ASSUMED: the listed 99 % read as mass percent, 1.0 kJ/(kg K) for the circulating acid
          in the cooling estimate, and assay, filling and vent collection as downstream steps not described
          by the patent.'
      comparison:
        state: present
        evidence: The 99 % listing is set against Kaiser's technical grade of at least 98.0 % HSO3F with
          H2SO4 at most 2.0 % and SO3 at most 0.2 %, and the patent's 0.35 and 0.90 wt% excess SO3 are
          compared with that 0.2 % (2 kg/t) limit.
      target:
        state: absent
        evidence: Header agrees. The closing paragraph and the five open points only list what must be
          confirmed (Claymont route, assay basis, finishing losses, heat capacity, local rules); no next
          work output such as a diagram, balance or run record is named.
    consistency:
      confirmed: false
      evidence: 'The arithmetic reproduces: 72/362 and 290/362 give 198.90 and 801.10 kg/t summing to
        1,000.00; stoichiometric SO3 is (72/362)x1,000x80.06/20.006 = 795.94 kg/t, so the 5.17 kg/t (0.65
        %) excess and the 994.83 kg/t ideal acid are right, as are the 1.67 kg/t gap against the patent''s
        0.35 wt% and the cooler load (13,972/362 = 38.60 t/t, x1.0x15 K = 579 MJ/t). The mismatch is between
        items: the capacity/basis is one tonne net at filling, while every feed figure is per tonne of
        patent draw at 19 C, and the brief itself concludes the example cannot establish a tonne of conforming
        filled product because its 3.5-9.0 kg/t residual SO3 exceeds the 2 kg/t implied by the stated
        grade, with finishing yield and vent losses OPEN. Feeds per functional unit therefore do not follow
        from the route as written.'
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: [2] the Hefei TNJ listing at 99% in 50 kg drums; [5] the atomic
        weights behind the molar masses; [6] hydrogen fluoride and sulfur trioxide as listed toxic substances;
        [7] the bar on corrosive discharges; [8] UN 1777, class 8, packing group I. Not read: [1] returned
        a browser check; [3] and [9] are scanned patents without a text layer; [4] the repository could
        not be reached; [10] the page describes the data files but holds no record for this acid. The
        patent feed rates, cooler temperatures, excess SO3, the technical grade limits and the US volumes
        are therefore unverified.'
    open:
    - The feed figures are stated per tonne of patent draw while the functional unit is a tonne of filled
      99 % product; either the functional unit is restated as the draw or the finishing step (yield, vent
      and assay losses) has to be quantified before a balance can be started.
    - The selected route's only quantitative basis leaves 3.5-9.0 kg/t of excess SO3 against the 2 kg/t
      implied by the assumed grade; a reconciliation, or an explicit decision that the grade is not the
      patent's product, is needed.
    - 'The sources that define the scope could not be read: [3] the patent example with 290 g/s SO3, 72
      g/s HF, the 19 and 34 °C cooler temperatures and the excess SO3 (scan without text); [9] the oleum
      route (scan without text); [4] the technical grade limits and the reaction (repository not reachable);
      [10] the US volumes and the single reporting site (the page holds no record for this acid); [1]
      identity (browser check). Needed: a readable copy of both patents and of the grade table, and the
      data rows for CAS 7789-21-1.'
    deferred:
    - Reaction enthalpy, measured cooling duty, electricity and scrubber consumption are later sizing
      and utility work.
    - Site selection, local permit limits, vent and effluent data and transport qualification of the 50
      kg drum belong to later phases.
---
# Fluorosulfuric acid · merchant grade

**#1005 · Coverage #174 · Keep P3.** A seller offers fluorosulfuric acid
(fluorosulfonic acid, CAS 7789-21-1, HSO₃F) at 99% in 50 kg drums [1, 2].
The 2024 US EPA Chemical Data Reporting (CDR) release lists national volumes of
**1,000,000 to <5,000,000 lb** in 2020 and **0 lb** in each of 2021, 2022
and 2023 [10]. These figures include imports. A reported 0 does not prove
that production ceased because sites below the reporting threshold do not report.

## Route evidence

| Feed and route | Demonstrated scale | Producer and site | Capacity and year | Evidence |
| --- | --- | --- | --- | --- |
| HF + SO₃ in circulating product acid | Patent example, 362 g/s (1.303 t/h) | No site linked to this route | Capacity and operating year OPEN | US 3,957,959 [3, 4:37–65] |
| Oleum-derived SO₃ + HF | Patent disclosure, commercial scale OPEN | Unknown | OPEN | US 2,430,963 [9] distills SO₃ from oleum and absorbs it in product acid. Direct oleum feed remains unverified. |

The 2024 CDR Manufacture-Import file lists one reporting site for this acid,
Honeywell International’s Honeywell Delaware Plant in Claymont, DE. Its NAICS
activity is “Manufacture” and its 2020 site volume is confidential (CBI).
The 2020 CDR lists the same site [10]. Its route and capacity remain OPEN.
Neither filing shows that the plant used the patent route.

Select the first route for **merchant production**. It has a documented
reaction and cooling arrangement. Feeding oleum directly would also bring
sulfuric acid across the boundary and require evidence of how the product
meets assay. The Hefei TNJ listing [2] does not establish a factory location,
production method or throughput.

**Functional unit** — 1 t net at filling, 20 × 50 kg drums, excluding tare.
Interpret the listed purity as 99 wt% HSO₃F (ASSUMED mass basis).
At exactly 99%, a tonne contains 990 kg HSO₃F and 10 kg of unspecified
material. Kaiser [4, Table 3] gives a technical grade requiring at least
98.0% HSO₃F and limiting H₂SO₄ to 2.0% and SO₃ to 0.2% by mass.
The listing clears the acid minimum but gives no evidence that either
impurity limit is met. If both specifications apply, at most 2 kg of
the 10 kg could be SO₃. Free HF remains OPEN.
The package size is a commercial observation,
with transport qualification still OPEN.

## Process boundary

- **In** — Purchased anhydrous HF and separate SO₃, cooling service,
  electricity, scrubber liquid and empty drums.
- **Out** — Filled drums from a net liquid draw, treated vent gas,
  scrubber blowdown and rejected heat.
- **Outside** — Feed production including `hydrogen-fluoride-1`, `oleum-1`
  and `sulfuric-acid-1`, final wastewater treatment, distribution and use.
  Captive alkylation and spent-acid regeneration are excluded because this
  case sells fresh acid and accepts no returns.

In the patent example [3, 4:37–59], liquid SO₃ enters circulating acid
at 19 °C. Adding anhydrous liquid HF raises the temperature to 34 °C.
The cooler returns the stream to 19 °C before the product and recycle
split. Assay, filling and vent collection in a scrubber are ASSUMED
downstream steps.

## Balance per tonne of patent draw

The example feeds 290 g/s SO₃ and 72 g/s HF and withdraws 362 g/s
of product [3, 4:40–59]. Internal circulation cancels at steady state.
Normalizing by the draw gives the following mass balance.

- HF = 1,000 × 72 / 362 = 198.90 kg/t.
- SO₃ = 1,000 × 290 / 362 = 801.10 kg/t.
- Total residual = 198.90 + 801.10 − 1,000 = **0.00 kg/t**.

For HF + SO₃ → HSO₃F [4], use 20.006 kg/kmol HF and 80.06 kg/kmol
SO₃ [5]. Assuming pure feeds and complete HF conversion, stoichiometric
SO₃ demand is (72 / 362) × 1,000 × 80.06 / 20.006 = 795.94 kg/t.
Using unrounded values, the feed excess is **5.17 kg/t**, or **0.65%**
of demand, leaving an ideal 994.83 kg/t HSO₃F.

The patent reports 0.35 wt% excess SO₃ in product [3, 4:59–65], or
3.50 kg/t. The component discrepancy is **5.17 − 3.50 = 1.67 kg/t**.
Rounded rates or feed impurities could contribute. Adjusted feeds gave
0.90 wt% [3, 5:2–4]. Both results exceed the technical limit of 2 kg/t.
The example therefore cannot establish a tonne of conforming filled
product. Finishing yield, vent losses and the overall residual including
scrubber inputs, treated gas and blowdown remain OPEN.

## Cooling estimate

Line 5 carries 13,900 g/s of circulating acid solution after SO₃ addition
[3, 4:37–47]. Including the 72 g/s HF added before cooling [3, 4:47–59]
gives (13,900 + 72) / 362 = 38.60 t through the cooler per tonne drawn.
With constant heat capacity **ASSUMED** at 1.0 kJ/(kg·K) for screening,
sensible heat removed is 38,600 × 1.0 × (34 − 19) / 1,000 ≈ **579 MJ/t**.
The estimate scales directly with heat capacity. Reaction enthalpy,
measured duty, cooling water (t/t), electricity (kWh/t) and scrubber
consumption (kg/t) remain OPEN.

## Regulatory screening

US regulations provide a screening basis pending site selection.
HF and SO₃ appear in the toxic substance list in [6]. Its inventory
thresholds give no emission factors. Track each at scrubber inlet and
stack in kg/t, both OPEN. For discharge to a publicly owned treatment
works, [7] restricts corrosive discharges. Blowdown quantity, pH, fluoride
and sulfate loads and permitted disposition are OPEN. The transport entry
[8] assigns UN 1777, corrosive class 8, packing group I.

## Open points

1. Confirm the Claymont plant’s route, capacity, operating years and
   demonstrated output.
2. Verify the seller’s assay basis, impurity limits, free HF and packaging documentation.
3. Reconcile feed precision and purity with the SO₃ discrepancy and quantify finishing losses.
4. Verify solution heat capacity, reaction enthalpy and measured utility duties.
5. Establish applicable local rules, vent data and effluent treatment records.

Keep P3. The patent quantifies throughput and the EPA records identify
a reporting site and a 2020 national volume band [10]. They do not establish
current production or link the patent route to Claymont or the listed grade.
Reconsider when site data close the balance through filling and confirm
the product assay.

## Source register and reuse

1. [PubChem CID 24603](https://pubchem.ncbi.nlm.nih.gov/compound/24603).
   Identity only, subject to [contributor-specific terms](https://pubchem.ncbi.nlm.nih.gov/docs/downloads).
2. [ChemicalBook, Hefei TNJ entry for CAS 7789-21-1](https://www.chemicalbook.com/ProdSupplierGNCB7728488.htm).
   Supplier claim only. Commercial listing, rights retained.
3. [US 3,957,959, USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3957959).
   Patent example, printed column:line references. Process facts only.
4. [A. Kaiser, glass polishing, Table 3 and equations 14–15](https://oa.tib.eu/renate/bitstreams/2123ab90-622e-4d5f-a44f-3d09a2df6def/download#page=2).
   Open repository copy, grade and reaction facts only, no redistribution assumed.
5. [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm).
   Rounded elemental facts only, calculations original.
6. [40 CFR 68.130, Table 1](https://www.law.cornell.edu/cfr/text/40/68.130).
7. [40 CFR 403.5(b)(2)](https://www.law.cornell.edu/cfr/text/40/403.5).
8. [49 CFR 172.101, Fluorosulfonic acid](https://www.law.cornell.edu/cfr/text/49/172.101).
   Entries 6–8 use US federal regulatory facts only, public domain in the US.
   No publisher annotations reused.
9. [US 2,430,963, USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2430963).
   Patent process facts only.
10. [US EPA CDR public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data).
    2024 CDR Nationally Aggregated Production Volumes CSV, CAS 7789-21-1,
    2020–2023 columns. Manufacture-Import files for the 2024 and 2020 CDR
    cycles, same CAS, Honeywell Delaware Plant. US federal data.
