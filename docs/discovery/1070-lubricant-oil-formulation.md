---
stage: design-brief/v1
issue: 1070
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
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
