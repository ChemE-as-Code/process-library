---
stage: design-brief/v1
issue: 1242
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: waste-treatment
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
---
# Soil remediation by washing metals from sandy soil

**P3 discovery · #1242 · trackers #174 and #306.** Select ex-situ washing
for metal-contaminated soil, tracking elemental chromium across the separator.
The [Federal Remediation Technologies Roundtable case study][case] documents
full-scale operation at King of Prussia Technical Corporation in Winslow
Township, New Jersey, in 1993. It reports 19,200 tons treated (case summary
and operating timeline). This establishes deployment at one sandy site.

The [case study][case] lists in-situ stabilization/solidification as
alternative 5 (report page 4). Mixing amendments in place would leave
the metal inventory underground. It could reduce leaching while leaving
total chromium above a concentration limit. Ex-situ washing excavates the
soil but can still operate on site. Here it separated reusable sand from
metal-rich fines, allowing direct testing before backfill. Fines-rich soil
could yield much less reusable material. Lagoon 4 material contained more
than 90% fines and was unsuitable for washing, so the operator disposed
of it off site ([report page 13][results]).

## What counts as treated soil

Count **one metric tonne of dry solids in verified washed sand returned as
site backfill**. Require compliance with all 11 metal criteria in the site's
1990 US Superfund Record of Decision, component 1, as summarized in
[case tables 5 and 6][results]. The chromium ceiling was **483 mg/kg**.
This historical site decision applies to the lagoon area, swale sediments
and lagoon sludge. It supplies neither a general New Jersey reuse standard
nor a chromium(VI)-specific criterion. **OPEN** for another project are
local land-use requirements, speciation and the approved sampling plan.

The operator screened excavated material by X-ray fluorescence (XRF).
The blended feed averaged 660 mg Cr/kg. For washed sand, daily splits
formed composites for off-site analysis, generally weekly but covering
two weeks for some later samples. The 12 composites in appendix C,
table C-2 range from 37 to 94 mg Cr/kg and have an arithmetic mean of
60 mg Cr/kg (720 / 12). [Table 6][results] identifies C-2 as its source
but reports an average of 73 mg Cr/kg. The discrepancy remains **OPEN**.

The report found both sand and separately tested oversize compliant across
the metal panel. See [treatment performance and quality assurance][results].
Count only accepted sand and include any reprocessing in its burden.

## Screening balance per tonne of accepted sand

**ASSUMED** interpret the reported approximately 85% sand return as dry
sand yield on washer feed, approximately 15% feed moisture as water per
wet mass, and all chromium concentrations as mg per kg dry solids. Treat the
averages as representative of the same campaign. Use the arithmetic
mean from table C-2 for washed sand. **OPEN** confirm these
bases and obtain paired stream weights and assays. The [process description
and operating parameters][plant] give approximate fractions.

| Quantity | Calculation | Result |
| --- | --- | ---: |
| Dry feed | 1,000 / 0.85 | 1,176.47 kg |
| Wet feed | 1,176.47 / (1 − 0.15) | 1,384.08 kg |
| Feed water | 1,384.08 − 1,176.47 | 207.61 kg |
| Incoming Cr | 1,176.47 × 660 / 1,000,000 | 0.77647 kg |
| Cr remaining in sand | 1,000 × 60 / 1,000,000 | 0.0600 kg |
| Cr diverted from sand | 0.77647 − 0.0600 | 0.7165 kg |

About 92.3% of incoming chromium goes elsewhere. **Destruction is zero**
for elemental Cr. The 91% concentration decrease alone ignores sand yield.
Wet backfill mass is 1,000 kg divided by the measured sand solids fraction
(**OPEN**).

**Transfer to residues** depends on the dry split. With dry cake mass
C and dry process oversize mass O in kg, table 6 means give
0.004700 × C kg Cr in cake and 0.000172 × O kg Cr in separately reused
oversize. Assigning all 176.47 kg of other solids to cake would imply
0.829 kg Cr in cake alone, exceeding the feed inventory. **OPEN** measure
C, O, net water losses, dust and inventory changes before allocating the
0.7165 kg difference. Recycled water stays inside the balance.

## Treatment boundary and missing inventory

Follow the [case study process stages][plant] from selective excavation
through backfill and off-site residue disposal. Exclude groundwater
remediation and equipment construction from this screening calculation.
**ASSUMED** charge all shared operations to sand with no oversize credit.

- Include excavation, sorting, on-site haulage, blending, feeding and
  backfill placement. **OPEN** equipment fuel, haul distances, exhaust,
  fugitive dust and excavation confirmation results.
- Wet-screen the feed, classify at a 40 µm cyclone cut, float impurities
  from sand with surfactant and dewater the sand. Include pump, screen
  and flotation electricity. **OPEN** metered power, makeup water,
  reagent identities and doses, and any aerosol losses.
- Clarify fines with polymer, thicken and press to 50–60% solids. Return
  water to screening. Include cake testing, trucking and disposal
  (reported as nonhazardous for this site). **OPEN** leach-test results,
  disposal distance, facility treatment, wastewater purge and discharge
  monitoring. Confirm waste classification for each new application.
- Include XRF calibration, laboratory confirmation and separate tracking
  of accepted lots. **OPEN** monitoring after backfill and its duration.

[case]: https://www.frtr.gov/matrix-2019/documents/Solidification-and-Stabilization/1995-Remediation-Case-Studies-Thermal-Desorption-Soil-Washing-%26-In-Situ-Vitrification.PDF#page=37
[plant]: https://www.frtr.gov/matrix-2019/documents/Solidification-and-Stabilization/1995-Remediation-Case-Studies-Thermal-Desorption-Soil-Washing-%26-In-Situ-Vitrification.PDF#page=43
[results]: https://www.frtr.gov/matrix-2019/documents/Solidification-and-Stabilization/1995-Remediation-Case-Studies-Thermal-Desorption-Soil-Washing-%26-In-Situ-Vitrification.PDF#page=47
