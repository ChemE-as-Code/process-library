---
stage: design-brief/v1
issue: 1221
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: paints and inks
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
# Printing inks — black mineral-oil news ink

**Unreviewed discovery brief** for [#1221](https://github.com/ChemE-as-Code/process-library/issues/1221), tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), parent [#306](https://github.com/ChemE-as-Code/process-library/issues/306). Library priority **P3**. No process ID reserved. Calculation maturity not assessed. Discovery priority pending qualification. Deployment of this route is unverified.

## Product and evidence

Select the untoned black news ink in [US 2,785,079 A, *Dye toned printing inks*, Example 2](https://patents.google.com/patent/US2785079A/en), before any dye treatment. On a mass-parts basis the ink contains **12 wt% carbon black** (channel and furnace grades combined, *calculated*) and **87 wt% mineral oil** as liquid carrier. The balance is asphalt pitch. No water or separate volatile thinner is charged. The oil fraction is not a VOC emission factor.

The indexed example supports the composition only. No copyright notice appeared in the available excerpt. **OPEN** — full notice and scan check. Google Patents declined automated access, FreePatentsOnline denied access and USPTO limited requests. Confirm the original before design use. A [University of Cincinnati literature review](https://semspub.epa.gov/work/05/514513.pdf#page=30) by Bingham, Trosset and Warshawsky, hosted in EPA records, independently describes carbon black in mineral oil for news ink. Neither record establishes current commercial production of this particular blend.

## Batch boundary

The following equipment sequence is **ASSUMED**. Use the wetting and dispersion principles in [wall paint](1135-paints-coatings.md), which flags the finer milling needed for printing inks, and the roll milling described for [artists’ colours](854-artists-colors.md). This case adds a two-grade black blend, an oil split for final viscosity adjustment and a separate oily wash balance.

1. Receive finished ink-grade powders and a vehicle made from the specified pitch and part of the oil. Wet both blacks in the vehicle in a batch mixer. Hold back the remaining oil for let-down (**OPEN** split pending a mill-feed viscosity trial).
2. Pass the paste through a three-roll mill. Return coarse material until a grind gauge and colour drawdown meet the agreed reference. Mix in the reserved oil, filter, check viscosity and colour strength, then fill by mass. **OPEN** — customer limits, test temperature and shear rate, filter aperture and pass count.
3. Drain the equipment, scrape out residual ink and wash the mixer, mill, filter and filling line. Collect oily rinsate separately. Waste treatment, packaging manufacture and all industrial printing, including press cleaning, drying and exhaust treatment, are outside the gate.

Buy pigment ready for dispersion. Surface treatment is **OPEN** pending grade certificates. The library's [carbon-black-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-black-1) produces pelletised furnace black. It cannot supply the channel fraction and its dispersibility requires qualification even for the furnace fraction. [Copper phthalocyanine blue](1209-copper-phthalocyanine-blue.md) and [titanium-dioxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/titanium-dioxide-1) concern other colours and contribute no mass here.

## Balance per tonne of filled ink

All masses below are *calculated* in kg from Example 2 on the selected basis. **ASSUMED** losses are 3 kg drained or scraped heel and 2 kg ink remaining for the rinse, both at final composition. Include filter hold-up in the heel and assume negligible evaporation, dust loss and selective pigment rejection. Count pitch and oil separately even when supplied together.

| Ingredient and function | Gross charge | In filled ink | In heel and wash combined |
| --- | ---: | ---: | ---: |
| Channel black, pigment | 90.45 | 90 | 0.45 |
| Furnace black, pigment | 30.15 | 30 | 0.15 |
| Asphalt pitch, binder component | 10.05 | 10 | 0.05 |
| Mineral oil, carrier including let-down | 874.35 | 870 | 4.35 |
| Additional additives, including toner | 0 | 0 | 0 |
| Total ink | 1005 | 1000 | 5 |

**ASSUMED** single-use wash with 20 kg fresh mineral oil, fully collected. Rinsate is *calculated* as 22 kg including the retained ink. The *calculated* plant residual is **1005 + 20 − 1000 − 3 − 22 = 0 kg**. Verify by weighing charges, net fills, filter residue, heel and wash collections over a complete colour change. Sample the wastes for pigment enrichment.

**OPEN** — mixer and mill electricity in kWh/t. Submeter the mixer during wetting and let-down and the roll drive across all passes, recording cleaning separately. Divide each integrated reading by accepted filled tonnes from the same batches. Record grind and viscosity alongside the readings so that energy comparisons use equivalent ink quality.
