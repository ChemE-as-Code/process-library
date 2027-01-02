---
stage: design-brief/v1
issue: 1185
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: instrumentation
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
# Chemical and biochemical sensors — refillable combination glass pH probe

[Issue #1185](https://github.com/ChemE-as-Code/process-library/issues/1185) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief** · no process ID reserved · calculation maturity and review are not assessed.

**Functional unit** — 100 released reusable probes at the factory gate (ASSUMED reporting lot).
Each combines the glass measuring electrode and a refillable reference in one body with a
passive plug head. Primary packaging is a sealed tip vial containing storage solution and
a labelled protective sleeve per probe (ASSUMED).

## Product choice and neighbours

| Candidate | Decision |
| --- | --- |
| Combination glass pH probe | Select. Glass forming and head assembly are documented at industrial scale [2]. The refill port and wet storage requirement [3] identify separate factory fill and packaging streams. |
| Gel reference probe | Separate variant. Immobilising the electrolyte changes filling and removes the refill operation. |
| Metal-oxide gas sensor | Set aside. A bare sensing die and a packaged heated element would require different gates and fabrication yields. |
| [Glucose strip](1286-biosensors.md) | The disposable enzyme strip belongs to #1286. No second inventory of the glucose strip is written here. |

Endress+Hauser describes automated bulb blowing and head potting at Waldheim, Germany [2].
This establishes a producer and manufacturing site. Deployment of the exact configuration
below is **unverified**. Site throughput and the share of refillable probes are **OPEN**.

## Battery limits

The proposed sequence combines the glass operations in [2] with the product features in [3].
Assembly order, purchased subassemblies and release checks are **ASSUMED**.

| Stage | Purchased | Inside | Outside |
| --- | --- | --- | --- |
| Glass | Inner and outer tubing, formulated pH glass, junction insert | Cut and fuse tubes, form and attach sensitive bulb, fit junction, inspect glass | Glass formulation and stock manufacture |
| Assembly | Electrode leads, reference assembly, refill closure, plug head, formulated potting resin and prepared internal buffer and KCl reference solution | Fill and seal measuring cell, install reference, connect and pot head, cure, fill reference chamber and close port | Component production, chip fabrication, instrument electronics and meter assembly |
| Release | Empty vials with seals, formulated storage solution and labelled sleeves | Check for leaks and continuity, reject failures, fill vials, cap tips, sleeve and count | Calibration, secondary packing, distribution, use, refilling and disposal |

## Screening mass balance

**ASSUMED** assembly scenario per functional unit. Start 105 sets, trim 2 g from
22 g of glass per set and retain all 10 g of fittings and electrodes, 2 g of solvent-free
resin and 8 g of combined cell liquids per set. Reject 5 complete probes before packing.
Allow 6 g of dry packaging and 4 g of storage liquid per pass, with no packaging loss.
These are round test quantities for checking closure. Actual weights and yields are **OPEN**.

| Stream | Our arithmetic (*calculated*) | Mass (g) |
| --- | --- | ---: |
| In, glass | 105 × 22 | 2,310 |
| In, components, resin and fills | 105 × (10 + 2 + 8) | 2,100 |
| In, primary pack and storage liquid | 100 × (6 + 4) | 1,000 |
| Out, packed probes | (105 − 5) × (22 − 2 + 10 + 2 + 8 + 6 + 4) | 5,000 |
| Out, separate glass trim | 105 × 2 | 210 |
| Out, filled rejects | 5 × (20 + 10 + 2 + 8) | 200 |

Our closure (*calculated*) is 2,310 + 2,100 + 1,000 = 5,410 g in and
5,000 + 210 + 200 = 5,410 g out. **ASSUMED** no saleable co-product or recovery credit.
Send trim and filled rejects separately to waste handling. The balance covers direct materials
only. Wash water, spent test solutions, resin residues, evaporation and exhaust losses are
**OPEN** and omitted pending measurements.

**Utilities — OPEN.** The glass shop controls temperature, humidity and dust [2].
Neither source reports electricity per accepted probe, glass heating duty, ventilation or
cleanroom load, or curing and drying energy. Confirm room classification and whether a
separate dryer is required before allocating shared loads.

## Source register

1. [Ullmann, Chemical and Biochemical Sensors](https://doi.org/10.1002/14356007).
   Issue title and encyclopedia DOI only. Chapter DOI, edition and relevant sections **OPEN**.
   Bibliographic identification only, no licensed content used.
2. [Endress+Hauser, glass sensor production](https://www.us.endress.com/en/endress-hauser-group/product-center-competencies/endress-hauser-liquid-analysis/liquid-analysis-production-competence/pH-glass-sensor-production).
   Read the Waldheim site description, glass shop, membrane blowing and head assembly passages.
   Manufacturer copyright, factual summary only.
3. [Metrohm, pH glass and gel electrodes](https://www.metrohm.com/content/dam/metrohm/shared/documents/fact-sheets/81098063EN.pdf).
   Read the component key and sections 1.2.1 and 1.4.1 on reference filling and storage.
   Manufacturer copyright, product facts only.
4. [Hamilton, combination electrode](https://www.hamiltoncompany.com/knowledge-base/article/the-combination-ph-electrode).
   **OPEN** — access challenge (HTTP 403). No article content read or reused.

## Before opening a process folder

**Keep at P3.** The site evidence supports the route family, but the balance still depends
entirely on assumed quantities. Resolve these **OPEN** items before promotion.

- Verify chapter metadata and find accessible independent construction details.
- Confirm a production model, line throughput, junction design, fill sequence and release criteria.
- Weigh components and packs, measure trim, breakage and filled rejects by stage, and trace
  liquid losses, cleaning streams and waste destinations.
- Meter heating, electricity and room conditioning over a run with a recorded released count.
