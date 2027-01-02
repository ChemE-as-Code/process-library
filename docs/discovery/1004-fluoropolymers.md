---
stage: design-brief/v1
issue: 1004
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
    document: 1004-fluoropolymers.md
    issue: 1004
    author: codex
  sha256: 7a891f61f781114fdb8cfc359fe363fc770a25de4a67af023e13b419d0fbcebf
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Route evidence sets 1 t of dry PTFE in packed resin as the functional unit. Batch balance
          scales a 10.18 kg batch by 98.232; annual rate and vessel count stay open.
      feeds:
        state: present
        evidence: Boundary buys TFE from tetrafluoroethylene-1, water, initiator, dispersants, acid and
          nitrogen. The batch table gives the charges, led by 1,115.91 kg TFE per tonne.
      product_grade_state:
        state: present
        evidence: Route evidence targets virgin granular moulding powder, unsintered, with specific gravity
          2.16 and 38 µm mean size. Melt flow is open.
      route:
        state: present
        evidence: Route evidence selects aqueous suspension polymerisation over emulsion.
      boundary:
        state: present
        evidence: Boundary runs from purchased TFE to packed powder, including TFE recovery, washing,
          drying and milling. Monomer making, sintering and skiving are out.
      assumptions:
        state: present
        evidence: Batch balance assumes full TFE conversion, deposits that are all dry PTFE and no other
          loss. The finishing sequence and carrier density are also assumed.
      comparison:
        state: present
        evidence: Route evidence names Chemours 7AX as the benchmark, with specific gravity and particle
          size as measurable quantities. The suspension and emulsion routes themselves get no split figures.
      target:
        state: absent
        evidence: Open points lists four data requests (line capacity, dry solids, utilities, permit).
          No next output such as a diagram or stream table is named.
    consistency:
      confirmed: true
      evidence: 'Recomputed the 98.232 scale factor, all charges per tonne, 89.6% recovery, the 108% wet
        ratio and the 17.0471 kg unallocated mass; all agree. The fine powder feed of brief #986 matches
        the exclusion made here.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] gives 16,200 t PTFE capacity, sales of 10,257 and 12,478 t for FY2017
        and FY2018, Dahej set up in 2007, and suspension, fine powder and dispersion products at that
        plant. [4] gives granular 7A X with specific gravity 2.16 and 38 µm mean size, for skived sheet.
        Unread: [3], the patent behind the whole batch balance (robots.txt excludes the page), and [2]
        and [5], the PFOA limit (the EU server returned an empty response). The review, Ullmann and inventory
        pointers supply no values.'
    open:
    - 'The batch recipe doses APFO, a PFOA salt, and the brief states that the EU trace exception cannot
      justify deliberate dosing. Needed: a permitted dispersant system for the granular grade, which the
      brief itself calls a prerequisite for design.'
    - 'Unreachable sources: [3] US 4,189,551 (excluded by robots.txt) carries every charge, the 65 °C
      and 1.722 MPa conditions, the wet resin mass and the deposits; [2] and [5] (EU server returned no
      text) carry the 0.025 mg/kg PFOA limit. Needed: a person reads Example 1 and Annex I, point 1 against
      the brief.'
    deferred:
    - Measured TFE conversion, dry solids, recovery purge and milling yield.
    - Dryer, steam, cooling and power duties, then vessel count and annual schedule.
    - Site limits for TFE vents and fluorinated effluent.
---
# Granular PTFE moulding resin by aqueous suspension

[Issue #1004](https://github.com/ChemE-as-Code/process-library/issues/1004) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Proposed, unreviewed

**Keep P3.** Commercial production is documented for both PTFE routes below.
The historical batch gives a useful check on material demand, but deployment of
that formulation for the target grade is unverified. A current dispersant system
and dry recovery data are prerequisites for a design.

## Route evidence

| Tetrafluoroethylene (TFE) route | Demonstrated scale and outlet | Evidence |
| --- | --- | --- |
| Aqueous suspension | Gujarat Fluorochemicals (GFL), Dahej, India (established 2007). Commercial granular resin. | [1] |
| Aqueous emulsion | Same Dahej plant, commercial fine powder and aqueous dispersion. Emulsion start year OPEN. | [1] |
| Both routes combined | GFL reported 16,200 t of PTFE capacity in 2017–18 and PTFE sales of 10,257 t in FY2017 and 12,478 t in FY2018. | [1] |

GFL’s 2017–18 annual report confirms both routes at Dahej. The sales figures
cover all PTFE grades and do not measure production. The suspension/emulsion
split of capacity and sales remains **OPEN**.

**Select suspension** because the batch example [3] distinguishes discharged
resin from reactor deposits and the granular product has a published moulding
grade benchmark [4]. The functional unit is **1 t dry PTFE in packed virgin
granular resin at the plant gate**, packaging mass excluded. Target typical
properties of Chemours 7AX are standard specific gravity 2.16 and mean particle
size 38 µm [4]. Melt flow is OPEN. This benchmark for moulding stock to be
skived into sheet implies no supplier or patent grade equivalence.

## Boundary

- **In** — Purchased TFE from `tetrafluoroethylene-1`, demineralised water,
  initiator, dispersants, acid and nitrogen [3]. Include feed conditioning,
  stirred pressure polymerisation and discharge. ASSUMED downstream operations
  are residual TFE collection and recovery with a purge, solids separation,
  washing, drying, milling, classification and packing. Return recovered TFE
  internally only after purity verification.
- **Out** — Packed unsintered powder, deposits and rejected solids, aqueous
  filtrate and washings to treatment, treatment residues, purge and dryer
  exhaust to abatement. Account for final discharges separately.
- **Outside** — Monomer synthesis and its by-product control, moulding,
  sintering, skiving and fibre production. [PTFE fibre #986](986-ptfe-fibre.md)
  starts with purchased paste-extrusion fine powder. The emulsion alternative
  could feed that gate after isolation and drying. This granular grade cannot
  be assumed interchangeable.

## Batch balance and limits of the measurements

Example 1 [3, 3:32–52] ran at 65 °C with initial TFE pressure 1.722 MPa,
11.36 kg total TFE feed and 120 minutes agitation. It yielded 12.25 kg wet
resin and 1.18 kg deposits. Dividing wet mass by feed gives 108%, an invalid
conversion. For addition polymerisation let X be batch TFE conversion, D dry
PTFE in deposits and L other dry polymer losses, both in kg/batch.
Dry saleable mass is **M = 11.36 X − D − L**. Conversion and M are **OPEN**.

**ASSUMED sensitivity case only** — X = 1, all deposits dry PTFE and L = 0.
Then M = 11.36 − 1.18 = 10.18 kg, or 89.6% saleable recovery. Multiply each
charge by 1000 / 10.18 = 98.232 batches/t. This tests the effect of fouling
without assigning a measured conversion to the patent.

| Input [3, 3:39–50] | Batch arithmetic | Calculated kg/t dry product |
| --- | ---: | ---: |
| TFE, gross | 11.36 kg | 1115.91 |
| Demineralised water | 19.1 kg | 1876.23 |
| Ammonium persulfate initiator | 0.3 g | 0.02947 |
| Ammonium perfluorooctanoate (APFO), ionic dispersant | 1.8 g | 0.17682 |
| Triton X-100, nonionic dispersant | 0.010 L × 0.226 g/L | 0.000222 |
| Carrier water, ASSUMED solution density 1 kg/L | 10 g − 0.00226 g | 0.98210 |
| Succinic acid, deposit control | 5 g | 0.49116 |
| Chain-transfer agent | None separately charged | 0 |

Calculated TFE residual after product is 115.91 kg/t, entirely assigned to
deposits in this case. Generally unconverted TFE is 11.36(1 − X) kg/batch
before recovery. No measured vent rate follows from this calculation.
The wet cake carries 12.25 − 10.18 = 2.07 kg/batch beyond dry product.
The remaining unallocated mass is 11.36 + 19.1 + 0.010 + 0.0071 − 12.25
− 1.18 = **17.0471 kg/batch** (1674.6 kg/t), principally liquid by inference.
Neither that residual nor the cake moisture establishes an effluent flow.
Nitrogen, wash water and finishing losses remain unquantified.

Annual batches per vessel = operating hours per year / (2 h + other cycle
hours), **OPEN** pending turnaround and availability. At this example scale
a target of Q dry t/y requires 98.232 Q batch equivalents across all vessels.
The commercial site capacity cannot establish the vessel count or schedule.

## Utilities and release limits

Electricity (agitation, recovery, milling and auxiliaries) in kWh/t and cooling
duty in GJ/t are **OPEN**. Steam in GJ/t on a boiler heat basis is **OPEN**.
Sum each consumer's kg/t times steam enthalpy less boiler feedwater enthalpy
in kJ/kg and divide by one million. Supply pressure, temperature, condensate
return and feedwater state are missing. Drying heat in GJ/t is **OPEN**
pending post-wash moisture and exhaust conditions. Count steam drying once
in the steam total. Sintering heat is outside the functional unit.

**Historical surfactant constraint.** APFO is the ammonium salt of PFOA.
Delegated Regulation (EU) 2025/1399 [2] amended the Annex I PFOA entry
after the 28 August 2023 consolidation of the EU POPs Regulation. In the
30 September 2026 consolidation [5], point 1 still applies the Article 4(1)(b)
unintentional trace exception at or below
0.025 mg/kg for PFOA or its salts in substances, mixtures or articles.
This exception cannot justify deliberate dosing. The charge per tonne gives
no residual concentration or compliance assurance. Verify the applicable
text at deployment and test product and waste streams separately.

Site-specific limits for unreacted TFE vents, thermal decomposition products
during overheating and fluorinated residues in effluent are **OPEN**.
No release factors, destruction efficiencies or discharge allowances are
inferred from the product threshold or batch deficit.

## Open points

1. Obtain dated PTFE capacity per production line at Dahej.
2. Measure dry cake and deposit solids, TFE conversion, recovery and purge,
   wash demand, additive partition and milling yield.
3. Obtain cooling and utility measurements, steam states and dryer balance.
4. Source the site permit, species-specific air and water limits, thermal
   upset assessment and abatement monitoring data.

## Source register

1. [GFL annual report 2017–18](https://www.bseindia.com/bseplus/AnnualReport/500173/5001730318.pdf#page=23).
   PDF p. 23 (capacity), pp. 29–31 (site history, routes and grades) and
   p. 34 (printed p. 31, PTFE sales).
2. [Commission Delegated Regulation (EU) 2025/1399](https://eur-lex.europa.eu/eli/reg_del/2025/1399/oj/eng), Annex.
3. [US 4,189,551, Example 1](https://patentimages.storage.googleapis.com/62/f5/12/3ce0820ba3e354/US4189551.pdf#page=3).
   Public patent disclosure, factual charges and observations only. Locators
   are column:line. No rights to practise a process inferred.
4. [Chemours, PTFE resin product information, granular 7AX](https://www.chemours.com/es/-/media/files/teflon/teflon-ptfe-resins-product-info.pdf#page=1).
   Manufacturer copyright, individual typical properties only.
5. [EU Regulation 2019/1021, consolidated 30 September 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02019R1021-20260930), Annex I, PFOA entry, point 1.
   EUR-Lex, EU legal material, threshold paraphrased with attribution.

The issue's Henry et al. review is third-party copyright with no reuse
assumed. It and the Ullmann and inventory pointers supply no values here.
