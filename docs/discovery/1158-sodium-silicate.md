---
stage: design-brief/v1
issue: 1158
gate: unaccepted
reviewed: false
process_id_reserved: false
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
  target: present
---
# Sodium silicate (water glass) by fusion and dissolution

[Issue #1158](https://github.com/ChemE-as-Code/process-library/issues/1158) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

**Select the IQE-scale furnace case.** IQE describes carbonate fusion followed by pressure dissolution [1],
and furnace supplier HORN identifies a 150 t/day sodium silicate glass rebuild for Industrias Químicas
del Ebro in Spain [2]. This gives a scale for the glass step. The hydrothermal example in [3, §7.8.3.6]
uses caustic and makes a lower-ratio liquor (2.0 by weight). Its utility data would describe a different product and route.

## Product and boundary

The functional unit is **1 t of clarified liquid water glass at the bulk product tank**.
Select PQ grade N as the composition reference [4]. Its nominal SiO₂:Na₂O **weight ratio is 3.22**.
The typical oxide assays give 28.7 + 8.9 = **37.6 wt% solids** (*calculated*).
Use the assays for closure, so the ratio before rounding is 287/89.
At full glass output, 150/0.376 = **399 t/day of solution** (*calculated*, rounded).
Sending all glass to this grade with sufficient dissolver capacity is **ASSUMED**.
The rebuild announcement does not verify operation at this rate or production of this grade at IQE.

**This case governs the single process under #1158.** The [#1046 starting brief](1046-inorganic-polymers.md)
uses German 37/40 (WR 3.30, 34.8% solids). Use PQ N here because [4] gives both oxide assays
directly for a named grade. This raises glass demand from about 348 to 376 kg/t liquor.
Use HORN's explicit 150 t/day glass rating in preference to the 91 t/day inferred in #1046
from a Georgia audit whose reported tonnage could also mean solution.

Receive dry sand and soda ash, mix, melt in a gas-fired tank furnace, cool and break the glass,
then dissolve under steam pressure, filter and adjust with water. Cullet stays inside the boundary.
Reaction gas leaves with furnace exhaust and filter cake goes to external treatment.
Exclude feed manufacture, utility generation, packaging, distribution and subsequent precipitation
of silica (#1236), zeolite synthesis or percarbonate production.

## Material balance

Use oxide equivalents for the dissolved solids. The fusion reaction is

**Na₂CO₃ + n SiO₂ → Na₂O·nSiO₂ + CO₂**, where *n* = (287/60.08)/(89/61.98) ≈ 3.33.

One mole of carbonate supplies one mole of Na₂O equivalent and releases one mole of CO₂.
Thus 89 × 44.01/61.98 = **63.20 kg reaction CO₂** and 89 + 63.20 = **152.20 kg Na₂CO₃**
per tonne of liquor (*calculated*, rounded). Combustion air and fuel products are outside this process-material balance.

| Stream | kg per t liquor | Basis |
| --- | ---: | --- |
| Sand in | 287.00 | *calculated* as pure SiO₂ |
| Soda ash in | 152.20 | *calculated* as pure Na₂CO₃ |
| Liquid water in | 524.00 | *calculated* as 624 less steam |
| Direct steam in | 100.00 | **ASSUMED** at the tank-route upper limit [3, §7.8.3.1], all retained |
| Glass between stages | 376.00 | *calculated* as 439.20 less reaction gas |
| Liquor out | 1,000.00 | 376 solids plus 624 water |
| Reaction CO₂ out | 63.20 | *calculated* above |
| Filter residue out | 0.00 | **ASSUMED** ideal clear solution |

External inputs and outputs each total **1,063.20 kg**. Complete conversion, pure feeds and zero
dust, evaporation and liquor losses are **ASSUMED**. For sand of silica mass fraction *p* with
all impurities insoluble, replace 287 by 287/*p* and add 287(1/*p* − 1) kg dry residue.
Actual cake moisture and entrained silicate remain **OPEN**.

## Energy balance

Use the gross solid-glass energy input of 6.053 GJ/t glass [3, Table 7.55] as an **ASSUMED**
natural gas furnace duty. The source describes heat recovery and identifies natural gas as a furnace
fuel option [3, §7.8.4]. The fuel split and gross duty at IQE are **OPEN**.

- Furnace input is 0.376 × 6.053 = **2.276 GJ/t liquor** (*calculated*).
- Direct steam contributes **0.280 GJ/t liquor** on the BREF utility basis [3, p. 445].
- Preheat all 524 kg of liquid water from 25 to 85 °C (**ASSUMED**, within the 80–90 °C
  range in [3, p. 445]). An exchanger supplied by imported boiler heat delivers
  524 × (356.4 − 105.4) kJ = **0.132 GJ/t liquor** using the water enthalpies in #1046 [12].
- With imported steam and preheat, no recovery credit and negligible transfer losses (**ASSUMED**),
  purchased thermal inputs total **2.687 GJ/t liquor** (*calculated* before rounding).
  The earlier 2.556 GJ/t omitted water preheat.

**Dissolver check.** Using #1046's enthalpies and assumptions, 100 kg of saturated steam at
160 °C condensing and cooling to 150 °C delivers 100 × (2,757 − 632) kJ = 212.5 MJ.
Heating the water from 85 to 150 °C takes 524 × (632 − 356.4) kJ ≈ 144 MJ.
Heating 376 kg of glass from 25 to 150 °C at 1 kJ/(kg·K) takes 47 MJ. This leaves about
21 MJ for losses, ignoring heat of dissolution. Ambient water alone would require 276 MJ.

**Comparison with #1046.** Its 2.30 GJ/t is fuel for a more dilute grade with heat recovery
and a 90% efficient boiler. Applying those assumptions here, furnace off-gas supplies
0.376 × 0.708 = 0.266 GJ/t [3, Table 7.55]. Allocate 0.132 GJ/t to the water exchanger
and the remaining 0.135 GJ/t to steam generation if temperature permits. The boiler still
needs to deliver **0.145 GJ/t** of steam heat, giving 2.276 + 0.145/0.90 ≈ **2.44 GJ/t fuel**
(*calculated* using unrounded duties). Confirm usable exhaust temperatures before crediting recovery.

**Electricity (ASSUMED).** Following #1046, treat the 1995 Georgia whole-site output
([DOE assessment GT0570](https://iac.university/assessment/GT0570)) as glass.
Then 1,068,875 kWh / 33,112 t × 0.376 = **12.1 kWh/t liquor**, versus about 11 for 37/40.
If output meant liquor, the audit implies 32.3 kWh/t liquor directly. Dissolver coverage,
equipment split and actual IQE demand remain **OPEN**. For electricity *E* in kWh/t liquor,
purchased energy without recovery is **2.687 + 0.0036 × E GJ/t liquor**, about **2.73 GJ/t**
with the proxy. Exhaust and cooling duties remain **OPEN**.

## Library links

| Library entry | Connection |
| --- | --- |
| [Inorganic polymers, #1046](1046-inorganic-polymers.md) | Same furnace and dissolution route. Retain 37/40 as a sensitivity within #1158. |
| `quartz-sand-1` | Check dry silica assay and iron before assigning sand. |
| `soda-ash-1` / `soda-ash-trona-1` | Alternative suppliers on a contained Na₂CO₃ basis. |
| `sodium-percarbonate-1` | Uses `sodium-silicate-solution` as stabiliser. Confirm grade and dose before linking. |
| `lci/open/inorganics-gases-fertilisers.yaml` → `sodium-silicate-solid-glass-furnace` | Tier-0 solid proxy at about 3.4 by weight. A solids-only approximation takes 0.376 kg glass/kg liquor and misses dissolution. Replace the proxy when modelling fusion explicitly. |

## Open points

**Keep P3** until a producer confirms the operating grade, throughput, furnace fuel and electricity
on a common basis. Obtain filter yields and a water balance including flash steam, then check whether
the percarbonate consumer can accept this ratio and concentration.

## Source register

1. Grupo IQE, [NASIL production routes](https://www.iqe.es/en/product/nasil-metasilicate/). Producer copyright, process facts only.
2. HORN Glass Industries, [April 2025 newsletter](https://www.hornglass.com/fileadmin/user_upload/company/info_downloads/horn_newsletter/2025_04/web_HORN_0004_NEWS_Fruehjahr_Sommer_2025_EN.pdf), IQE rebuild listing. Supplier copyright, capacity fact only.
3. European Commission, [LVIC-S BREF, August 2007](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic-s_bref_0907.pdf), §7.8. EU reuse with acknowledgement under Decision 2011/833/EU, subject to third-party rights. Individual engineering facts only.
4. [US 7,137,459 B1](https://patents.google.com/patent/US7137459B1/en), Table B, PQ Corporation sodium silicates, N row. Typical composition facts only.

Discovery leads left unopened are ProBas (UBA, high-purity sodium silicate) and ELCD (JRC,
sodium silicate, listing unverified). No licensed inventory or encyclopedia values were used.
All calculations and prose are original. No third-party tables, figures or passages are reproduced.
