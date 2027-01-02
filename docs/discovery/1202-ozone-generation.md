---
stage: design-brief/v1
issue: 1202
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: industrial-gases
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
# On-site ozone generation

[Issue #1202](https://github.com/ChemE-as-Code/process-library/issues/1202) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

**The boundary ends at the gas delivery header.** Ozone is generated and consumed on site
without storage or shipment (1). The generator supplies a metered oxidant utility.
[Drinking water treatment (#1117)](1117-drinking-water-treatment.md) is a potential
consumer. Its selected route uses sodium hypochlorite in a contact tank and does
not use ozone.

## Source register

| Reference | Use and reuse status |
| --- | --- |
| (1) US EPA, [Emerging Technologies for the Control of Hazardous Wastes](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91004PWB.TXT), “Ozone Generation”, especially the operating cost discussion | Public government report. Historical generator and total electricity ranges and on-site supply rationale only. No redistribution licence assumed for contributor material. |
| (2) US EPA, [Wastewater Technology Fact Sheet: Ozone Disinfection](https://www.epa.gov/sites/production/files/2015-06/documents/ozon.pdf), EPA 832-F-99-063, pp. 1–2 | Public federal fact sheet. Route, feed preparation, concentration guidance and off-gas handling only. No rights assumed for third-party illustrations. |
| [Ullmann, Ozone](https://doi.org/10.1002/14356007.a18_349.pub2) and [Kirk-Othmer](https://doi.org/10.1002/0471238961), Ozone and Ozone Applications | Licensed records, titles only. No engineering inputs. |

## Product specification

A cooled corona-discharge generator converts part of the feed oxygen to ozone (2).
Specify delivery by **kg of contained O₃**. The weight fraction uses the entire dry
outlet gas as denominator. Delivery pressure is **ASSUMED 1.0 bar absolute** for both
cases pending confirmation of the consumer's suction conditions.

| Feed | O₃ at delivery (**ASSUMED**) | Generator electricity, kWh/kg contained O₃ (calculated from 1) |
| --- | --- | --- |
| Purchased dry oxygen | 5 wt% in O₂ | 6.61–8.82 |
| Dry air | 2 wt% in oxygen-depleted air | 13.23–17.64 |

The air case lies within the 0.5–3 wt% interval in (2). The oxygen case uses
2.5 times the air concentration, within the multiplier of two to four in (2).
Divide the oxygen and air ranges in (1), respectively 3–4 and 6–8 kWh/lb O₃,
by 0.45359237 kg/lb. These are historical ranges for the generator alone.
Performance at the selected concentrations and pressure remains **OPEN**.

For context, (1, p. 120) reports total electricity consumption of 10–13 kWh/lb O₃
for air, including air handling and preparation, and 7–12 kWh/lb O₃ for oxygen.
These totals extend beyond the generator boundary and are excluded from the balance.

## Functional unit and boundary

The functional unit is **1,000 kg of contained O₃ delivered** in the specified gas.

| Interface | Accounting per functional unit |
| --- | --- |
| Feed supply | Buy dry gaseous oxygen at the inlet. Using `asu-1` would require pressure reduction from 30 barg. [VPSA #1640](1640-oxygen-vpsa.md) supplies 94 vol% O₂, so its inerts would change the pure oxygen balance. For air, take compressed, dried air downstream of regeneration gas withdrawal. |
| Feed preparation | Upstream air compression and drying are excluded. The dryer regeneration purge carries moisture out of that upstream system. Both feeds require a dew point of −60 °C or lower (2, p. 2). Purge rate and drying duty remain **OPEN**. |
| Generator | Include discharge electricity and cooling. Cooling water returns to the utility system carrying rejected heat. Duty and circulation rate are **OPEN** for both feeds. |
| Delivery | All unconverted O₂ leaves with the O₃. There is no separate generator oxygen vent or recycle in this once-through case. |
| Consumer | The contactor sends oxygen-bearing off-gas with residual O₃ to destruction before venting (2). The destruct unit vent and its emissions belong to the consumer. |

## Balance per tonne of contained O₃

For 3 O₂ → 2 O₃, each kilogram of O₃ consumes one kilogram of O₂.
**ASSUMED** pure oxygen or dry air with 23 wt% O₂ and inert remainder,
no side reactions, leakage or decay before delivery. Dry feed mass equals
1,000 kg divided by the outlet O₃ mass fraction.

- **Oxygen.** Feed = 1,000 / 0.05 = 20,000 kg O₂. Delivery = 1,000 kg O₃
  + (20,000 − 1,000) kg O₂ = **20,000 kg**.
- **Air.** Feed = 1,000 / 0.02 = 50,000 kg. Oxygen in = 0.23 × 50,000
  = 11,500 kg. Delivery = 1,000 kg O₃ + 10,500 kg O₂ + 38,500 kg inerts
  = **50,000 kg**.

Both dry gas balances close exactly. Multiplying the displayed specific electricity
ranges by 1,000 gives approximately 6,610–8,820 kWh for oxygen and
13,230–17,640 kWh for air. Upstream feed preparation and downstream treatment
would require separate utility inventories.

## Open points

Deployment at either operating point remains **unverified**. Obtain measured gas
flow, composition, pressure, electrical input and cooling duty at the same load.
Check air-feed by-products and quantify dryer losses before extending the balance
to ambient air.

No library entry yet covers the ozone contactor or the off-gas destruct unit.
If #1117 adopts ozone, define both units and confirm header pressure, ozone decay
in the delivery line and transfer efficiency before sizing the generator for the
required water dose.
