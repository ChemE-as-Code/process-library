---
stage: design-brief/v1
issue: 1159
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: iron-steel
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
# Stainless steel by electric arc melting and argon–oxygen decarburisation

**Unreviewed discovery brief** for [#1159](https://github.com/ChemE-as-Code/process-library/issues/1159)
under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
Priority P3. No process ID reserved. Calculation maturity and review **not assessed**.

## Reference case

The functional unit is **1 t of continuously cast austenitic 304 (1.4301) slab** at the
caster exit. Target nominal 18% Cr and 8% Ni by mass (source A). Outokumpu reported
900 kt of stainless melting capacity at Calvert, Alabama (B). **ASSUMED** annualise
that scale as 900,000 t of refined liquid steel per year, all 304 for sizing.
At 98% casting yield this gives *calculated* 882,000 t/a slab. Deployment of this
specific charge and route at Calvert remains **OPEN**.

Melt sorted scrap, high-carbon ferrochromium and nickel in an electric arc furnace
(EAF). Transfer to an argon–oxygen decarburisation (AOD) converter. Argon lowers CO
partial pressure to favour carbon removal while limiting chromium oxidation (C).
Reduce chromium oxide with ferrosilicon, separate the lime-based slag and send
trimmed liquid steel to continuous casting (D). Include dust capture and CO
post-combustion. Slab reheating, rolling and finishing (E) are downstream.

## Mass balance

Basis **1,000 kg refined liquid steel**. Visuri (D, slide 14), citing
Patil, Chan and Choulet (1998), reports typical practice for an 80 t AOD making
AISI 304. Per tonne, oxygen consumption spans 25–32 Nm³ alongside 12 Nm³ of
argon and 9–11 Nm³ of nitrogen. Fluxes include 50–60 kg lime and 3 kg
fluorspar, with 8–9 kg Si for reduction. Total chromium yield reaches 96–97%
and total metallic yield is 95%.

**ASSUMED** apply those yields across melting and refining before casting,
using 96% Cr recovery and rounding the metallic charge to the nearest 0.5 kg.
Use midpoint lime and the reported fluorspar rate. Supply 9 kg Si via FeSi,
allowing 2 kg residual Si in steel. Charge assays, scrap mix, electrode use
and oxide partition are screening assumptions. Treat unlisted metallic constituents as Fe
and ignore moisture, refractories, carrier air and cooling circuits.

| Charge | kg | Assumed composition by mass |
|---|---:|---|
| Stainless scrap | 600 | 18% Cr, 8% Ni, 0.05% C |
| Carbon steel scrap | 276 | Low carbon, approximated as Fe |
| Ferrochromium | 132.5 | 60% Cr, 6% C |
| Nickel | 32 | Pure Ni |
| Ferrosilicon reductant | 12 | 75% Si |
| Lime | 55 | CaO |
| Fluorspar | 3 | CaF₂ retained in slag |
| Electrode consumption | 2 | Graphite, fully oxidised |

*Calculated* metallic yield = 1,000/1,052.5 ≈ **95.0%** including FeSi.
Scrap supplies (600 + 276)/1,052.5 = **83.2%** of that charge.

*Calculated* liquid check in kg, assuming full Ni retention and assigning
the remaining metallic loss to FeO after fixing C, Si and Cr:

- Cr charged = 108 + 132.5 × 0.60 = 187.5. Retain 180 and lose 7.5 as
  7.5 × 152/104 = 10.962 kg Cr₂O₃ in slag. Ni = 48 + 32 = 80.
- C = 0.30 + 7.95 − 7.75 = 0.50. Si = 9 − 7 = 2.
- Fe oxidised = 52.5 − 7.75 − 7 − 7.5 = 30.25.
  Fe retained = 443.7 + 276 + 45.05 + 3 − 30.25 = 737.5.
  Total = 180 + 80 + 0.5 + 2 + 737.5 = 1,000. Trace compliance is **OPEN**.

**Scrap substitution.** Remove 100 kg stainless scrap and restore its 18 kg
charged Cr and 8 kg Ni with 30 kg extra FeCr and 8 kg Ni. At fixed metallic
yield this leaves room for 62 kg extra carbon scrap. Scrap falls to
(500 + 338)/1,052.5 = **79.6%**. Cr loss stays at 7.5 kg. Extra carbon
of 1.8 − 0.05 = 1.75 kg displaces equal Fe, so blow off 9.5 kg C and
oxidise 28.5 kg Fe for the same liquid composition. Total oxygen rises by
1.75 × (32/12 − 16/56) = 4.167 kg and direct CO₂ reaches 42.167 kg.

### Gas, energy and direct carbon

**ASSUMED** use the low end of D's oxygen range given the modest carbon
load, its argon rate and midpoint nitrogen rate. At 22.4 Nm³/kmol (0 °C,
1 atm), the blow per tonne liquid is **25 Nm³ O₂** (35.714 kg),
**12 Nm³ Ar** (21.429 kg) and **10 Nm³ N₂** (12.500 kg). Assume both
diluents exit unchanged. Stage ratios and nitrogen pickup remain **OPEN**.

- *Calculated* bath O₂ for C to CO, Si to silica, Fe to FeO and net Cr
  loss = 7.75 × 16/12 + 7 × 32/28 + 30.25 × 16/56 + 7.5 × 48/104
  = 30.438 kg (21.306 Nm³). Count oxygen transferred through reduced
  chromium oxide only in the final oxide.
- **ASSUMED** the remaining 5.277 kg blow oxygen partially burns the
  7.75 × 28/12 = 18.083 kg bath CO. Complete afterburning needs
  10.333 kg O₂ in all, leaving 5.057 kg supplemental O₂. Electrodes
  require another 2 × 32/12 = 5.333 kg. *Calculated* total oxygen
  including combustion = 46.104 kg on an O₂-only basis. Direct CO₂
  = (7.75 + 2) × 44/12 = **35.750 kg**, excluding upstream burdens.
- **ASSUMED** EAF electricity 550 kWh/t refined liquid, a round screening
  point within the generic EAF range cited in the library's steel routes (F).
  *Calculated* 550/0.98 = 561.2 kWh/t slab. Auxiliary electricity is **OPEN**.
  No rolling furnace fuel enters the slab balance.

### Outlet check

| Outlet | Calculated kg per tonne liquid | Derivation |
|---|---:|---|
| Slab | 980 | 1,000 × 0.98 |
| Casting returns | 20 | Crop and skulls leave separately, no recycle credit |
| Slag | 118.997 | 55 + 3 + 15 silica + 27.25 × 72/56 FeO + 7.5 × 152/104 Cr₂O₃ |
| Captured dust | 3.857 | Remaining 3 kg Fe × 72/56 as FeO equivalent |
| Dry off-gas | 69.679 | 35.750 CO₂ + 21.429 Ar + 12.500 N₂ |

*Calculated* inputs = 1,052.5 + 58 + 2 + 46.104 + 21.429 + 12.500 =
**1,192.533 kg**, equal to 980 + 20 + 118.997 + 3.857 + 69.679.
Divide every flow by 0.98 for the
functional unit. For downstream comparison only, **ASSUMED** 97% slab-to-coil
yield gives *calculated* 950.6 kg hot band and 29.4 kg scale and trim on a
steel-equivalent basis from those 980 kg of slab.

## Library links

| Entry | Boundary or use |
|---|---|
| `iron-steel-1` | Shares scrap handling, oxygen, lime and steel casting concepts. Its integrated sinter, blast furnace and basic oxygen route stays outside. The EAF, AOD and Cr recovery require a separate design. |
| `ferromolybdenum-1` | Upstream alloy manufacture. No intentional Mo addition for this grade. |
| `asu-1` | Oxygen supply candidate. It lacks an argon column, so procure Ar separately. |
| `lime-1` | Purchased quicklime supply. |
| `silicon-metal-1` | Silicon production comparator. FeSi needs its own supply basis. |
| `lci/open/ferroalloys.yaml` | Use `ferrochrome` (60% Cr) and `ferrosilicon` (75% Si). Alternative `ferronickel` is per kg contained Ni and requires rebalancing carrier Fe. |
| `lci/open/consumables-w7.yaml` | Use `nickel` for the pure Ni purchase. |
| `lci/open/metals-minerals.yaml` | Existing `stainless-steel` models 18/8 with primary steel and elemental Cr and Ni. Compare with this explicit scrap and FeCr route at matched boundaries. |
| `lci/open/steel-routes.yaml` | `stainless-steel-ferritic` already includes AOD oxygen and argon. Compare its scrap and FeCr route separately from this Ni-bearing austenitic grade. Avoid double counting bundled EAF or AOD inputs. |

**Buy in all FeCr, FeSi and nickel.** Their production stays upstream.
The generic `ferroalloys` mix in `lci/open` cannot establish the stainless
charge chemistry. Leave recycled-content accounting **OPEN** pending a choice
of scrap cut-off, collection and sorting burdens, treatment of internal returns
and any end-of-life credit. The physical scrap fraction decides none of these.

## Open points

**Retain P3.** Before promotion obtain a matched 304 heat log and caster record
with scrap assays, slag and dust analyses, Cr and Ni recoveries, staged gas
flows, electrode wear, power and casting losses. Check the heat balance and
fluoride fate. A works capacity and a closed hypothetical charge alone cannot
validate production rates.

## Source register

- A. Outokumpu, [Core range](https://www.outokumpu.com/en/products/product-ranges/core),
  304/4301 grade identity and nominal chemistry. Corporate copyright, facts only.
- B. Outokumpu, [May 2021 investor presentation, p. 56](https://www.outokumpu.com/-/media/files/investors/presentations/outokumpu-ir-presentation-may-2021.pdf?modified=20210526133342&revision=c7f8787d-90b0-42c7-a6f3-42a98bae6b42#page=56),
  Calvert capacity. Corporate copyright, single historical fact.
- C. [Metals 15 (2025), 1129](https://doi.org/10.3390/met15101129),
  introduction on EAF and secondary decarburisation. CC BY 4.0, mechanism only.
- D. V.-V. Visuri, University of Oulu, [2022 converter lectures, slides 14 and 26–29](https://cc.oulu.fi/~kamahei/m/477427A/KLTP-Konvertterit-Fe-ruostumaton.pdf),
  304 consumption and yield benchmarks, FeSi reduction and fluorspar role. No open licence assumed, facts only.
- E. European Commission JRC, [Ferrous Metals Processing BREF](https://publications.jrc.ec.europa.eu/repository/handle/JRC131649),
  hot rolling scope. EU copyright, scope fact only, no third-party material reused.
- F. Library `lci/open/steel-routes.yaml`, generic electric furnace electricity
  provenance citing the Iron and Steel BREF. CC BY 4.0, context only.

USLCI, BAFU, LC-Inventories.ch and HiQLCD were discovery leads only, unopened.
No licensed database values or third-party tables, figures or passages were used.
