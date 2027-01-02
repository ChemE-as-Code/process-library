---
stage: design-brief/v1
issue: 1031
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: industrial formulation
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
    document: 1031-hydraulic-fluids.md
    issue: 1031
    author: codex
  sha256: e42e69eb0b8d277df6d2b88a97014b8fa6a6c95eb7b8f982608a935a8d3c8992
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: ASSUMED functional unit of one tonne (1,000 kg) of released bulk fluid at the blending
          plant outlet; no capacity is claimed and demonstrated manufacturing throughput is stated OPEN
          for every family in the route table.
      feeds:
        state: present
        evidence: 'Recipe table gives the full charge per tonne: 360 kg deionized water, 488 kg diethylene
          glycol, 120 kg UCON 75H 380,000 thickener, 8 kg morpholine, 10 kg isopropylaminoethanol, 13
          kg decanoic acid, 1 kg tolyltriazole, plus benzoic acid below 0.1 kg/t deducted from the water.'
      product_grade_state:
        state: present
        evidence: Reference product is an HFC water-glycol fire-resistant fluid, ISO VG 46, for forging
          hydraulics, released as bulk liquid; the brief states that the viscosity at 40 C, the VG 46
          classification and the fire-resistance qualification of the selected formulation are all OPEN.
      route:
        state: present
        evidence: Five fluid families (mineral anti-wear, HFA, HFB, HFC, water-free HFD) are screened
          with service evidence and a manufacturing distinction each, and HFC is selected; a separate
          entry from lubricants-1 is recommended because of polymer dissolution and water control.
      boundary:
        state: present
        evidence: 'Proposed boundary and batch: start at receipt of purchased ingredients; exclude upstream
          synthesis and water treatment, packaging, transport, customer flushing, service replenishment
          and spent-fluid management; vessel rinsing, line flushing, filtration and waste collection through
          handoff are included.'
      assumptions:
        state: present
        evidence: 'ASSUMED throughout: the HFC ISO VG 46 selection, the functional unit, the blending
          sequence, deduction of the benzoic acid from the water, demineralised-water-1 as the deionized
          water supply, and the screening agitation and heating case.'
      comparison:
        state: absent
        evidence: Header agrees. Castrol Anvol WG 46 is named, but only for the commercial class, application
          and viscosity grade, and the selected formulation's own viscosity and VG classification are
          OPEN, so no comparable quantity is put against it; the family table records throughput as OPEN
          in every row and the 12 mg/100 h vane-pump wear has no comparator.
      target:
        state: present
        evidence: 'Closing section names the next deliverable: a reviewed batch record with supplier grades,
          measured utilities and losses, rinse analyses and release results including fire resistance,
          pump wear and corrosion.'
    consistency:
      confirmed: false
      evidence: 'The arithmetic is right: the mass percentages sum to 100.0 and x10 gives the kg/t column
        summing to 1,000; the benzoic-acid substitution leaves a 0 kg residual as written; 1 kW/m3 for
        1.25 h at 1,000 kg/m3 is 1.25 kWh/t and 1,000x3.5x10 = 35 MJ/t, and processes/lubricants-1/DESIGN.md
        D-006 does specify 1 kW/m3 of agitation for 1.25 h per batch, so the borrowed basis checks out.
        The mismatch is between product_grade_state and feeds/route: the product is defined as HFC ISO
        VG 46 with fire resistance, while the selected recipe (G, Table 1, formulation 1) has no viscosity,
        no VG classification and no fire-resistance result, and the one example that measures 46 mm2/s
        at 40 C (A) leaves the thickener and additive package unspecified. The recipe therefore does not
        support the grade the product item states.'
    sources:
      confirmed: false
      evidence: 'Confirmed: G (formulation 1: every charge, benzoic acid below 0.01%, polymer composition,
        12 mg/100 h as the mean of six pump runs); it gives only a general 10-200 cSt range at 40 °C and
        does not mention fire. A (46 mm²/s at 40 °C, 100 g test portion); C (HFA for longwall shields
        and rolling, HFDu polyol esters for casting and forging; phosphate esters appear only as an alternative,
        not as fire-resistant); D (mining loaders, water-in-oil); H (formaldehyde-releasing bactericide
        for HFA); I (below 50 ppm PCB); J (tri-ortho-cresyl phosphate neuropathy); F (fluid types). L:
        the named library folders and the DEG co-product exist. Unread: B (host not reachable).'
    open:
    - The product is stated as ISO VG 46 fire-resistant HFC but the selected formulation's viscosity,
      VG classification and fire-resistance qualification are all OPEN; either a formulation with evidenced
      grade and fire resistance, or the product restated as the patent formulation without the grade claim,
      is needed before the scope is defined.
    - No supply is identified for UCON 75H 380,000, isopropylaminoethanol, decanoic acid or tolyltriazole,
      and the exact benzoic-acid dose is unknown; supplier grades and carrier corrections are needed because
      they change the water charge and the closure as written.
    - 'Source B, the Castrol Anvol WG 46 sheet, could not be read (host not reachable). It alone carries
      the commercial HFC class, the forging application and ISO VG 46 viscosity of the reference product,
      and the statement that water loss affects viscosity and fire protection. Needed: a person opens
      the sheet and confirms these, or another readable supplier sheet replaces it.'
    deferred:
    - Charge order, blend temperature, residence time, shear limits, filter rating and release tolerances
      are later process-development work.
    - Measured heating duty, mixing electricity and actual losses (rinses, filters, retained blend) belong
      to a later inventory.
    - Waste classification, treatment acceptance and discharge limits, and the supplier safety review
      of DEG and amine exposure, are deferred.
---
# Fire-resistant water-glycol hydraulic fluid

[Issue #1031](https://github.com/ChemE-as-Code/process-library/issues/1031) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Proposed, unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are unassessed.
**ASSUMED** identifies design choices, *calculated* denotes arithmetic here and **OPEN** identifies missing evidence.

## Routes and demonstrated scale

The comparison covers industrial hydraulic power transmission. Commercial offerings establish a market for each family below. **Demonstrated manufacturing throughput is OPEN for every row.** A design capacity, a catalogue listing and a sample test each answer different questions.

| Family | Service and evidence | Manufacturing distinction |
| --- | --- | --- |
| Mineral anti-wear oil | Conventional hydraulic drives (C, L). The library already covers ISO VG 46 in `lubricants-1` (L), a concept design. | Blend additives into mineral base oil. |
| HFA | Longwall roof supports and rolling mills (C) | High-water formulation. Specify whether the plant ships concentrate or working fluid. |
| HFB | Mining loaders (D) | Disperse water in a continuous oil phase. |
| HFC | Forging machinery and other equipment exposed to ignition sources (B). A patent reports blending and testing with a 100 g test portion (A, ¶¶0038–0039, 0055). Batch size **OPEN**. | Thicken an aqueous glycol solution. |
| Water-free HFD | Polyol ester products for casting and forging (C). Phosphate esters are another fire-resistant option (C). | Separate ester supply from finishing. Leave phosphate ester base fluids to [#1658](https://github.com/ChemE-as-Code/process-library/issues/1658). |

## Reference product

**ASSUMED** select HFC ISO VG 46 for forging hydraulics. Castrol Anvol WG 46 establishes the commercial class, application and viscosity (B, p. 1). Use US 4,855,070 A, Table 1, formulation 1 (G) as the reference because it names the thickener and inhibitors and reports a passing vane pump test (mean wear 12 mg/100 h). Its viscosity at 40 °C, ISO VG 46 classification and fire resistance qualification remain **OPEN**. A separate example (A, ¶0039) measures 46 mm²/s at 40 °C but leaves the thickener and additive package unspecified. Neither example establishes Castrol’s recipe.

**Recommend a separate entry.** The aqueous phase requires polymer dissolution and control of water content through release. Water loss affects both viscosity and fire protection (B, p. 2). A mineral oil additive variant would miss those controls and the aqueous cleaning waste.

## Proposed boundary and batch

**ASSUMED** functional unit is one tonne (1,000 kg) of released bulk fluid at the blending plant outlet. Start at receipt of purchased ingredients. Exclude upstream synthesis and water treatment, downstream packaging, transport, flushing the customer’s hydraulic system, service replenishment and spent fluid management.

**ASSUMED** proposed sequence for trials:

- Weigh water and diethylene glycol into a covered stirred vessel. Introduce the polymer gradually and check for undissolved material.
- Incorporate the amines, decanoic acid, tolyltriazole and trace benzoic acid under controlled agitation. Check compatibility and temperature rise during neutralisation.
- Sample the homogeneous batch for water, viscosity and pH. Verify filterability and recheck viscosity after filtration before bulk transfer. Hold off-spec material for review.

Charge order, blend temperature, residence time, shear limits, filter rating and release tolerances are **OPEN**. Include vessel rinsing, plant line flushing, filtration and waste collection through handoff. Exclude external treatment.

## Recipe and mass balance

G, Table 1, formulation 1 gives the following nominal charges. Each kg/t value is *calculated* as mass % × 10.

| Charge | Mass % | kg per tonne |
| --- | ---: | ---: |
| Deionized water | 36.0 | 360 |
| Diethylene glycol (DEG) | 48.8 | 488 |
| UCON 75H 380,000 thickener | 12.0 | 120 |
| Morpholine | 0.8 | 8 |
| Isopropylaminoethanol | 1.0 | 10 |
| Decanoic acid | 1.3 | 13 |
| Tolyltriazole | 0.1 | 1 |
| **Nominal total** | **100.0** | **1,000** |

Footnote 4 identifies a linear polymer with 75 mass % oxyethylene and 25 mass % oxypropylene. The grade number describes polymer viscosity at 37.8 °C. Claim 9 identifies the two amine corrosion inhibitors.

Footnote 1 additionally reports benzoic acid below 0.01 mass % (*calculated* below 0.1 kg/t). Exact dose **OPEN**. **ASSUMED** for a fixed tonne, deduct its mass b in kg from water. With ideal transfer, *calculated* residual = (360 − b) + 488 + 120 + 8 + 10 + 13 + 1 + b − 1,000 = 0 kg. Measure evaporation, samples, retained blend, filter media, rinse and flush water and collected waste separately. Actual quantities and corrections to net yield are **OPEN**.

### Library supply

Candidate supplies (L) include `demineralised-water-1` (**ASSUMED** suitable for deionized water), [ethylene-glycol-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethylene-glycol-1/process.yaml) (DEG co-product, `product:DEG`), [morpholine-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/morpholine-1) and `benzoic-acid-1`. No matching supply identified for UCON 75H 380,000, isopropylaminoethanol, decanoic acid or tolyltriazole. Current grade availability, assays and carrier corrections are **OPEN**.

## Energy

**ASSUMED** screening case following `lubricants-1` DESIGN D-006 (L). At 1,000 kg/m³, 1 kW/m³ for 1.25 h gives *calculated* agitation electricity of 1.25 kWh/t. Heating all feeds from 20 to 30 °C at constant mixture heat capacity 3.5 kJ/(kg·K) gives *calculated* sensible heat of 1,000 × 3.5 × 10 = 35 MJ/t. These trial assumptions exclude vessel heat capacity, losses and neutralisation heat. Actual heating need and utilities are **OPEN**. Meter agitation, transfer, filtration and cleaning separately.

## Health and effluent

**ASSUMED** use enclosed dosing and splash protection pending supplier safety review of DEG ingestion, amine vapour, mist and skin contact. Distinguish three hazards across fluid families (F, H–J).

- High-water HFA systems may use formaldehyde-releasing biocides (H). G lists none. Reassess formaldehyde exposure if preservation is added to this HFC.
- Former fire-resistant PCB-based hydraulic fluids are no longer permitted in US hydraulic systems (I, use threshold below 50 ppm PCBs). G contains no listed PCB. Check legacy systems for contamination before conversion.
- Some aryl phosphate isomers, including tri-ortho-cresyl phosphate, can cause delayed neuropathy (J). G lists no phosphate ester. See [#1658](https://github.com/ChemE-as-Code/process-library/issues/1658).

**ASSUMED** segregate glycol spills, vessel rinses and plant line flushes for pH, oxygen demand and aquatic toxicity testing before treatment. Collect wet filters separately and account for entrained blend. Waste classification, treatment acceptance and discharge limits are **OPEN**.

## Sources

- A. [WO2021198478A1](https://patents.google.com/patent/WO2021198478A1/en), example 1, ¶¶0038–0039 and test ¶0055. Public patent disclosure, facts only. No rights to practise the invention assumed.
- B. [Castrol Anvol WG 46](https://msdspds.castrol.com/bpglis/FusionPDS.nsf/Files/BC479D08E5F29995802582660056FAEB/%24File/Anvol%20WG%2046.pdf), p. 1 description, applications and typical characteristics, p. 2 Fluid maintenance (10 January 2018, indexed text). Proprietary sheet, facts only.
- C. [Quaker Houghton guide](https://store.quakerhoughton.com/blog/your-guide-to-hydraulic-fluids), opening fire-risk discussion, HFA and HFDu application lists and FAQ on alternatives. Copyrighted vendor guidance, facts only.
- D. [Servosystem HFB 68](https://www.hindustanlubes.com/upload/product/imageb60b70af284023b75ba5d8f4897c297d.pdf), p. 1 description and applications. Proprietary sheet, facts only.
- F. [ATSDR hydraulic fluids](https://wwwn.cdc.gov/tsp/ToxFAQs/ToxFAQsDetails.aspx?faqid=756&toxid=141), fluid types and exposure sections. US federal agency facts only, public domain in the US.
- G. [US 4,855,070 A](https://patents.google.com/patent/US4855070A/en), Table 1, column headed 1 after C1 and C2, notes 1 and 4, preceding ASTM D 2882-83 test procedure and claim 9. Public patent disclosure, facts only.
- H. [Hydraulic fluids catalogue](https://www.hakanakbulut.com.tr/uploads/yuklemeler/eng_hydraulikfluessigkeiten_en.pdf#page=8), p. 8, Bactericide 1, vendor facts only.
- I. [US EPA PCB Inspection Manual](https://www.epa.gov/sites/default/files/2013-09/documents/pcbinspectmanual.pdf#page=68), hydraulic systems, US federal facts.
- J. [WHO Environmental Health Criteria 110](https://www.inchem.org/documents/ehc/ehc/ehc110.htm), tricresyl phosphate, delayed neurotoxicity discussion, facts only.
- L. Repository process records, named folders under `processes/`, README introductions and `process.yaml` titles. Library design data under CC BY 4.0.

## Open points and next deliverable

Keep **P3** pending evidence of production scale and confirmation of supplier grades and the trace dose. Next deliverable should be a reviewed batch record with supplier grades, measured utilities and losses, rinse analyses and release results including fire resistance, pump wear and corrosion. Confirm deployment separately before claiming an industrial reference.
