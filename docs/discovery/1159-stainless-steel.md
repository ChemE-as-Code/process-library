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

Basis **1,000 kg refined liquid steel**. All charge quantities, assays, partition
choices and yields below are **ASSUMED** for a reproducible screening case.
Plant-specific rates remain **OPEN**. Treat unlisted metallic constituents as Fe
and ignore moisture, refractories, carrier air and cooling circuits.

| Charge | kg | Assumed composition by mass |
|---|---:|---|
| Stainless scrap | 600 | 18% Cr, 8% Ni, 0.05% C |
| Carbon steel scrap | 260 | Low carbon, approximated as Fe |
| Ferrochromium | 120 | 60% Cr, 6% C |
| Nickel | 32 | Pure Ni |
| Ferrosilicon reductant | 12 | 75% Si |
| Lime | 40 | CaO |
| Fluorspar | 2 | CaF₂ retained in slag |
| Electrode consumption | 2 | Graphite, fully oxidised |

*Calculated* scrap fraction including the reductant in the metallic denominator
is (600 + 260)/1,024 = **84.0%**. Replacing 100 kg stainless scrap with carbon
scrap removes 18 kg Cr and 8 kg Ni. Restoring those units takes 30 kg of this
ferrochromium and 8 kg Ni before rebalancing Fe, carbon and oxygen. The gas
demand and emissions therefore depend on scrap mix as well as scrap share.

*Calculated* liquid check in kg, assuming complete net Cr and Ni recovery,
7 kg C blown to CO, 7 kg Si ending in silica and 10 kg Fe oxidised to FeO:

- Cr = 600 × 0.18 + 120 × 0.60 = 180. Ni = 600 × 0.08 + 32 = 80.
- C = 0.30 + 7.20 − 7 = 0.50. Si = 12 × 0.75 − 7 = 2.
- Fe = 443.7 + 260 + 40.8 + 3 − 10 = 737.5.
  Total = 1,024 − 7 − 7 − 10 = 1,000. Trace-element compliance is **OPEN**.

### Gas, energy and direct carbon

**ASSUMED** use a cumulative AOD O₂:Ar molar ratio of 1:1 for the blow,
with no separate stirring allowance. Stage ratios and actual oxygen utilisation
are **OPEN**. Use rounded atomic masses and assign all net metal oxidation to
the blow. Oxygen transferred through chromium oxide to Si counts only once.

- *Calculated* AOD O₂ = 7 × 16/12 + 7 × 32/28 + 10 × 16/56 =
  20.190 kg. Ar = 20.190 × 40/32 ≈ 25.238 kg using unrounded oxygen.
- *Calculated* bath CO = 7 × 28/12 = 16.333 kg. Complete afterburning adds
  7 × 16/12 kg oxygen and gives 7 × 44/12 = **25.667 kg CO₂**.
  Electrodes consume 2 × 32/12 kg oxygen and give 2 × 44/12 =
  **7.333 kg CO₂**. Total oxygen including combustion = 34.857 kg on an
  O₂-only basis. Direct CO₂ = 33 kg, excluding upstream power and materials.
- **ASSUMED** EAF electricity 550 kWh/t refined liquid, a round screening
  point within the generic EAF range cited in the library's steel routes (F).
  *Calculated* 550/0.98 = 561.2 kWh/t slab. Auxiliary electricity is **OPEN**.
  No rolling furnace fuel enters the slab balance.

### Outlet check

| Outlet | Calculated kg per tonne liquid | Derivation |
|---|---:|---|
| Slab | 980 | 1,000 × 0.98 |
| Casting returns | 20 | Crop and skulls leave separately, no recycle credit |
| Slag | 66 | 40 + 2 + 7 × 60/28 silica + 7 × 72/56 FeO |
| Captured dust | 3.857 | Remaining 3 kg Fe × 72/56 as FeO equivalent |
| Dry off-gas | 58.238 | 33 CO₂ + 25.238 Ar |

*Calculated* inputs = 1,024 + 42 + 2 + 34.857 + 25.238 = **1,128.095 kg**,
equal to 980 + 20 + 66 + 3.857 + 58.238. Divide every flow by 0.98 for the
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
| `lci/open/metals-alloys.yaml` | Check individual alloy backgrounds against purchased grades. |
| `lci/open/steel-routes.yaml` | Generic EAF comparison. Avoid adding its bundled ferroalloys and steelmaking burdens to this explicit charge. |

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
- D. V.-V. Visuri, University of Oulu, [2022 converter lectures, slides 26–29](https://cc.oulu.fi/~kamahei/m/477427A/KLTP-Konvertterit-Fe-ruostumaton.pdf),
  FeSi reduction and fluorspar role. No open licence assumed, facts only.
- E. European Commission JRC, [Ferrous Metals Processing BREF](https://publications.jrc.ec.europa.eu/repository/handle/JRC131649),
  hot rolling scope. EU copyright, scope fact only, no third-party material reused.
- F. Library `lci/open/steel-routes.yaml`, generic electric furnace electricity
  provenance citing the Iron and Steel BREF. CC BY 4.0, context only.

USLCI, BAFU, LC-Inventories.ch and HiQLCD were discovery leads only, unopened.
No licensed database values or third-party tables, figures or passages were used.
