---
stage: design-brief/v1
issue: 1070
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
  target: absent
acceptance:
  brief:
    document: 1070-lubricant-oil-formulation.md
    issue: 1070
    author: codex
  sha256: b4ba01c822cfbf4cc7aa5a39afab55fb04ccec933483c3ad63798820cb7e2c77
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: All quantities are per 1,000 kg of finished oil and per 1,000 kg shipped; the two candidate
          blenders are given as 30 t per batch and 85 m3/h, with sustained output and demonstrated lot
          size OPEN for both.
      feeds:
        state: present
        evidence: 'Purchased feeds table gives the full charge per tonne: base stock 807.4 kg (Group II
          260.9, III 100, IV 374.6, V 71.9), viscosity modifier 61.2 as concentrate, detergent 35.2, dispersant
          61, antiwear 8.5, friction control 7.7 and 19 kg of remaining functions combined, with concentrate
          strengths OPEN.'
      product_grade_state:
        state: present
        evidence: Bulk SAE 5W-30 for API SP gasoline service, released after viscosity, cold cranking
          and pumping, shear retention, foam and additive-fingerprint checks; the brief states the patent
          blend establishes a viscosity grade only and that its API SP qualification is OPEN.
      route:
        state: present
        evidence: Two commissioned routes at one named site are screened and batch blending is selected
          (ASSUMED) to allow sampling and correction of the polymer blend before transfer; in-line metering
          is rejected pending low-flow dosing and transition-cut evidence.
      boundary:
        state: present
        evidence: 'Batch boundary: receive oils and additives, warm the base charge, meter concentrates,
          recirculate, sample, filter and transfer to bulk storage; additive production and packaging
          excluded, used-oil collection and processing outside.'
      assumptions:
        state: present
        evidence: 'ASSUMED: batch blending, the blending sequence, 1 kg vessel heel and 1 kg filter retention
          at blend composition, 2 kg of separate base oil to displace the line, and whole-charge heating
          from 20 to 50 C at 2 kJ/(kg K).'
      comparison:
        state: absent
        evidence: Header agrees. Mobil 1 Advanced Clean is named only to demonstrate the market, and the
          two blending routes are quoted in incomparable units (30 t per batch against 85 m3/h); no comparable
          quantity is put against the selected recipe or its duty.
      target:
        state: absent
        evidence: Header agrees. The brief closes with 'Keep P3 until a qualified formula, supplier dilutions,
          measured mixing duty and grade-specific loss records are available', which is a list of what
          is missing; no next work output is named.
    consistency:
      confirmed: true
      evidence: 'Recomputed: the base stocks sum to 807.4 kg, the additive lines to 192.6 kg and the recipe
        to exactly 1,000 kg with no unassigned mass; the loss case gives a charge of each mass x 1.002,
        inlet 1,002+2 = 1,004 kg and outlet 1,000+1+1+2 = 1,004 kg, residual 0; sensible heat 1,002x2x30
        = 60,120 kJ. The cited library decision checks out: processes/lubricants-1/DESIGN.md D-001 does
        select ISO VG 46 hydraulic oil and reject an engine oil for want of an open detergent and viscosity-modifier
        formulation. The eight items agree; the API SP service claim and the 19 kg of combined ''remaining
        functions'' are declared as unsupported and unallocated rather than asserted.'
    sources:
      confirmed: false
      evidence: No source could be read. (M) is excluded by a robots rule and carries the API SP market
        claim; (P) and (D) returned a host rate limit and carry the entire formulation - every mass percentage
        of comparative example 6 and the active-matter convention; (A) returned a site error page instead
        of the case study and carries the 30 t batch and 85 m3/h ratings that the route choice is screened
        on. Nothing in the recipe, the route comparison or the product class is therefore verified here;
        the library decisions under (L) were checked in the working tree and do say what the brief reports.
    open:
    - The product is defined as API SP service oil but no source supports that qualification for the selected
      blend; either an evidenced formulation or a product restated as a 5W-30 viscosity grade without
      the API SP claim is needed.
    - 19 kg/t is booked as 'remaining functions combined' (antioxidant, pour-point depressant, antifoam,
      seal swell agent) with individual shares OPEN, and the brief notes the disclosure prevents independent
      dosing; the split has to be settled before the recipe can be built against.
    - None of the external sources could be read, so the formulation taken from the patent disclosure,
      the two blender ratings behind the route choice and the API SP claim all stand unverified; readable
      copies of the patent tables and the blending case study are needed.
    deferred:
    - Supplier concentrate strengths and the oil deduction per active mass are procurement work for a
      later phase.
    - Measured mixing electricity, heating duty and grade-specific drain and changeover losses belong
      to a later inventory.
    - Engine performance qualification, release limits and waste classification are deferred.
---
# Lubricant oil formulation for gasoline engines

[Issue #1070](https://github.com/ChemE-as-Code/process-library/issues/1070) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Unreviewed discovery brief.** No process ID is reserved. ASSUMED denotes design choices, calculated quantities show their arithmetic and OPEN denotes missing evidence.

## Product and route choice

Target bulk SAE 5W-30 for API SP gasoline service. Mobil 1 Advanced Clean demonstrates this market (M). The public comparison blend (P) establishes a viscosity grade only. Its API SP qualification, commercial production and relationship to any marketed formula are **OPEN**.

ABB reports both routes commissioned at Pertamina Pelumas (A). The automatic batch vessel holds 30 t per batch and the in-line blender is rated at 85 m³/h. Actual sustained output and demonstrated lot size for this grade are **OPEN** for both. In-line metering suits long runs but would require evidence on low-flow dosing accuracy and transition cuts. **ASSUMED** select batch blending to allow sampling and correction of the polymer blend before transfer.

Recommend a **new process** sharing the transfer and filtering design of `lubricants-1`. Its DESIGN.md D-001 selected ISO VG 46 hydraulic oil and rejected engine oil for lack of an open detergent and viscosity modifier recipe (L). Here the polymer carrier affects the base stock balance and shear stability requires a separate release plan. [Hydraulic fluids](1031-hydraulic-fluids.md) instead addresses water-glycol service.

## Purchased feeds and formulation

Calculated kg in 1,000 kg finished oil from P, Table 2, comparative example 6. Multiply each reported mass percentage by 1,000/100 = 10. Use active matter for additives following the parent disclosure (D), with polymer solids explicit in P. Commercial concentrate strengths are **OPEN**. For an active mass a supplied at mass fraction x, charge a/x and deduct a/x − a from matching oil after confirming compatibility.

| Function | Calculated kg and basis | Library connection or supply gap (L) |
| --- | --- | --- |
| Base stock | Group II 260.9 + III 100 + IV 374.6 + V 71.9 = 807.4 | Screen the Group II cut against `lube-base-oils-1`. Grade match and other stock sources OPEN. |
| Viscosity modifier | Styrene-isoprene 1.2 + hydrogenated polyisoprene 5.4 active + Group I carrier 54.6 = 61.2 as oil concentrate | Polymer grades and carrier allocation between them OPEN |
| Detergent | Calcium salicylate 35.2 active | Finished detergent source and alkalinity OPEN |
| Dispersant | Borated 13 + unborated 48 = 61 active | `ethyleneamines-1` is a possible precursor only. Dispersant manufacture OPEN. |
| Antiwear | Secondary zinc dialkyldithiophosphate 8.5 active | [Dithiophosphate brief](1659-dialkyl-dithiophosphates.md) proposes a different alcohol feed. Secondary alkyl match OPEN. |
| Friction control | Organomolybdenum 2.2 + ashless organic 5.5 = 7.7 active | Both molecular identities and supply routes OPEN |
| Remaining functions | 19 combined active, individual shares OPEN | Antioxidant (amine and phenol), pour-point depressant, antifoam and seal swell agent each lack a matched library feed |

Calculated closure = 807.4 + 61.2 + 35.2 + 61 + 8.5 + 7.7 + 19 = 1,000 kg. No unassigned mass remains. The combined fraction prevents independent dosing from this disclosure alone. [Used oil re-refining](805-used-oil-re-refining.md) could supply alternative base stock after qualification. Used oil collection and processing are outside this boundary.

## Batch boundary and screening balance

**ASSUMED** receive oils and additives, warm the base charge, meter concentrates under agitation, recirculate to uniformity, sample, filter and transfer to bulk storage. Exclude additive production and packaging. Hold for viscosity, cold cranking and pumping, shear retention, foam and additive fingerprint checks. Release limits and evidence of engine performance qualification are **OPEN**.

**ASSUMED** per 1,000 kg shipped, lose 1 kg as vessel heel and 1 kg as filter retention, both at blend composition. Displace the drained transfer line with 2 kg separate base oil, all collected as flush. These are screening allowances pending measured drain and changeover records.

- Calculated recipe charge = each mass above × (1,000 + 1 + 1)/1,000 = each mass × 1.002.
- Calculated inlet = 1,002 blend + 2 flush = 1,004 kg.
- Calculated outlet = 1,000 product + 1 blending loss + 1 filter loss + 2 spent flush = 1,004 kg.
- Calculated residual = 1,004 − 1,004 = 0 kg. Dry filter media excluded on both sides.

**ASSUMED** equivalent whole-charge heating from 20 to 50 °C with mean heat capacity 2 kJ/(kg K). Calculated sensible heat = 1,002 × 2 × (50 − 20) = 60,120 kJ. Utility losses and mixing electricity (loaded shaft power × agitation time / drive efficiency) are **OPEN**.

Flag hot oil contact, spills, combustible mist and additive exposure for review against actual feed safety sheets. Segregate oily filters, heel and flush from drains. Check compatibility before rework and determine waste classification locally. Off-spec rework rate and emissions are **OPEN**.

**Keep P3** until a qualified formula, supplier dilutions, measured mixing duty and grade-specific loss records are available.

## Source register and reuse

- **M** [ExxonMobil, Advanced Clean](https://www.mobil.com/en/lubricants/for-personal-vehicles/our-products/products/mobil-1-advanced-clean-5w-30), applications and API SP row under specifications. Copyrighted product page, market facts only.
- **A** [ABB, Pertamina Lubricants](https://new.stage.abb.com/oil-and-gas/case-studies/refining-and-chemicals/pertamina-lubricants-cellier-activity), equipment delivery and commissioning paragraphs. Copyrighted case study, installation facts only.
- **P** [US20150111797A1](https://patents.google.com/patent/US20150111797A1/en), formulation discussion immediately before Table 2 and example 6 therein. **D** [US20130005622A1](https://patents.google.com/patent/US20130005622A1/en), active ingredient convention accompanying Table 1. Public patent disclosures, factual inputs and own calculations only. No rights to practise inferred.
- **L** Repository process directory names, `processes/lube-base-oils-1/DESIGN.md` D-001, `processes/lubricants-1/DESIGN.md` D-001 and the linked briefs, CC BY 4.0 design material. No external standards or encyclopedia content reproduced.
