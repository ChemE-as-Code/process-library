# Selenium recovery from copper refining

**Unreviewed discovery brief for [#796](https://github.com/ChemE-as-Code/process-library/issues/796) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation: model a top-blown rotary converter (TBRC) that treats decopperised anode slimes, with selenium scrubbed from its off-gas and precipitated with sulfur dioxide.** Aurubis describes this route for its own precious metals plant (2), and a Noranda patent gives a metal balance that closes for selenium (4).

USGS estimates 3,800 t of world refinery output in 2025 and attributes more than 80% of selenium production to anode slimes from primary copper refining (1). The case below represents no particular plant.

## Boundary and functional unit

| Decision | Reference case |
| --- | --- |
| Functional unit | 1,000 kg of contained Se in washed, dried powder at the plant gate |
| Grade | At least 99.5% Se, the minimum purity behind the USGS price series (1). That this route reaches it without distillation is **ASSUMED**. |
| Feed | Decopperised copper refinery anode slimes, dry basis |
| Inside | Slime drying and pelletising, TBRC smelting and converting, off-gas scrubbing, liquor clarification, SO₂ reduction, filtration, washing, drying and packing. Include neutralisation of the spent acid liquor. |
| Upstream, outside | Copper smelting, electrorefining and the decopperising leach. Their burdens arrive with the feed. |
| Downstream, outside | Parting of the doré, gold refining ([#791](https://github.com/ChemE-as-Code/process-library/issues/791)), tellurium refining ([#797](https://github.com/ChemE-as-Code/process-library/issues/797)), distillation to high-purity Se and selenium compounds |

## Route selection

| Route | Industrial evidence | Decision |
| --- | --- | --- |
| TBRC with off-gas scrubbing | Aurubis (2). Boliden since 1997 and Glencore CCR since 1998 (3, §§3.7–3.8). | **Reference.** One vessel makes doré and releases the selenium as dioxide. The balance in (4) covers selenium, precious metals and impurities. |
| Separate roast with SeO₂ capture | Outokumpu Pori, and a sulfuric acid roast at Phelps Dodge El Paso (3, §§3.4 and 3.10) | Variant. The roast can be metered apart from doré smelting, which helps allocation. Source 5 gives heater ratings but no selenium assay or yield. |
| Soda ash roast or smelt, then water leach | The two major methods in an older EPA profile (6). Boliden used it until the 1980s (3, §3.7). | Variant. Tellurium is precipitated by neutralising the leach liquor (6). |
| Caustic pressure oxidation | Laboratory and miniplant results only (7) | Not selected. It uses about 1 kg NaOH per kg of slimes and makes selenate, which is harder to reduce. |
| Wet chlorination | Sumitomo, Saganoseki and Kennecott (3, §§3.1–3.3) | Variant. Precious metals are extracted first and selenium late, so it needs its own boundary. |

The review (3) describes the Pori, El Paso and Boliden flowsheets from older publications. Their present status was not checked.

## Process and reactions

Dry the slimes below 10% moisture and pelletise them. Smelt above 950 °C to separate slag from a silver selenide matte, then blow the matte with oxygen to leave doré (4). Selenium leaves mainly in the gas and is scrubbed as selenous acid. Clarify the liquor and reduce it with SO₂.

- Selenide oxidation: Ag₂Se + O₂ → 2 Ag + SeO₂
- Elemental selenium oxidation: Se + O₂ → SeO₂
- Absorption: SeO₂ + H₂O → H₂SeO₃
- Reduction: H₂SeO₃ + 2 SO₂ + H₂O → Se + 2 H₂SO₄

A laboratory example reduced selenium with SO₂ at 85 °C for 60 minutes, followed by 30 minutes of coking to consolidate the solid (8). Its liquor came from an acid leach, so these are starting values only.

## Screening balance

### What the source balance shows

Example 2 of (4) charges 859.7 kg of decopperised slimes at 18.5% Se, plus recycled materials. *Calculated* from its table, 170.3 kg Se enters and 170.2 kg leaves:

| Outlet in the example | Se (kg) | Share |
| --- | ---: | ---: |
| Scrubber solution, 2,500 L at 53 g/L | 132.5 | 77.9% |
| Scrubber mud, 110 kg at 33% | 36.3 | 21.3% |
| All slags | 1.3 | 0.8% |
| Doré, below 0.005% | under 0.02 | under 0.01% |

The furnace therefore releases about 99% of the selenium to the scrubber, but **capture is not recovery**. A fifth of it sits in lead-rich mud. The solution alone holds 132.5 / 159.0 = 83% of the selenium in the fresh slimes. The example returns some mud to the furnace, but gives no route for the rest.

### Selenium per functional unit

The slime assay is that of Example 2. The outlet splits are **ASSUMED**, except that the slag share follows the example. The feed is set so that overall recovery is 1,000 / 1,110 = **90.1%**, in line with a review figure of as much as 90% from slimes (9). An older EPA profile gives 30–80% (6).

| Selenium | kg |
| --- | ---: |
| **In:** 6,000 kg dry slimes × 0.185 | **1,110** |
| Product powder | 1,000 |
| Slags | 9 |
| Net purge of scrubber mud and liquor clarification cake | 91 |
| Spent liquor to treatment | 8 |
| Stack and fugitive releases | 2 |
| **Out** | **1,110** |

Reaching 90% needs selenium to be leached or recycled from the mud. At 53 g/L (4), the 1,008 kg of Se in product and spent liquor corresponds to 19.0 m³ of scrubber solution and to 0.42 g/L Se left after precipitation (*calculated*, no volume change).

### Other metals and the co-product outlets

Inputs are *calculated* from the Example 2 assay (4) on 6,000 kg of dry slimes. Splits are **ASSUMED**, rounded with the example's distribution as a guide. They are net of internal recycles.

| Component | In (kg) | Out (kg) |
| --- | ---: | --- |
| Silver + gold, 32.7% | 1,962 | 1,942 doré + 20 slag |
| Copper, 0.34% | 20.4 | 10.2 doré + 10.2 slag |
| Lead, 13.0% | 780 | 585 slag + 195 mud and cake |
| Tellurium, 0.24% | 14.4 | 3.6 slag + 10.8 mud, cake and spent liquor |
| Silica, 6.2% | 372 | 372 slag |

These components and selenium make up 70.98% of the slimes. The other 1,741 kg is unresolved in the source and may include oxygen, sulfur, arsenic, antimony, bismuth, nickel and platinum-group metals. The gold to silver ratio is **OPEN**.

**Tellurium decides the grade.** The scrubber solution in (4) carries 0.72 g/L Te against 53 g/L Se, or 13.6 kg Te per 1,000 kg Se. A 99.5% product allows about 5 kg of all impurities. Clarification or selective reduction must keep most of the tellurium out. Source 8 cites earlier work in which controlled temperature and acidity precipitate selenium and leave tellurium dissolved. The conditions for this liquor are **OPEN**.

## Reagents and utilities per functional unit

| Item | Quantity | Basis |
| --- | ---: | --- |
| SO₂ | 1,622 kg | *Calculated* stoichiometric minimum for 1,000 kg Se. Excess and losses are **OPEN**. |
| Sulfuric acid formed | 2,484 kg | *Calculated*. About 131 g/L in 19.0 m³. |
| NaOH, if caustic neutralises that acid | 2,026 kg | *Calculated*, giving 3,597 kg Na₂SO₄. Lime or reuse of the acid in decopperising are alternatives. The choice is **OPEN**. |
| Oxygen for selenium oxidation | 446 kg | *Calculated* for 1,101 kg Se to SeO₂. At the roughly 60% oxygen utilisation given for a TBRC (3, Table 1) this is 743 kg. Oxygen for lead, copper and tellurium is **OPEN**. |
| Silica flux and soda ash flux | 174 kg each | *Calculated* by scaling 25 kg each per 859.7 kg slimes (4) |
| Furnace fuel, electricity, drying heat, water | **OPEN** | No metered source found |

For the roasting variant only, a patent example (5) treats about 225 kg/h of dry slimes with four heaters rated at 260 kW and four fans at 8 kW in total. *Calculated*, this is 1.19 kWh/kg dry slimes or about 7,150 kWh per 6,000 kg. It covers drying, roasting and silver sulfation. The example also uses 0.75 kg H₂SO₄ and 45 g O₂ per kg of slimes. It gives no selenium assay, so do not transfer these values to the TBRC.

## Co-products and allocation

| Outlet | Treatment |
| --- | --- |
| Selenium powder | Reference product |
| Doré with silver, gold and some copper | Co-product, sold to a parting plant |
| Slags with lead, copper and residual precious metals | Return to a copper smelter, which (4) considers feasible at low selenium content. Cut off at the point of recycling ([system model §3](../system-model.md#3-wastes-recyclables-and-energy-recovery)). No metal credit. |
| Lead-rich mud and cake, with most of the tellurium | Waste with its treatment burden, unless a sale to lead or tellurium recovery is documented. Hand tellurium to #797 without counting refined metal here. |
| Spent acid liquor, stack gas | Treatment and emissions of this process |

Apply [system model §2](../system-model.md#2-multi-functionality) in order:

1. **Subdivide.** Liquor clarification, SO₂ reduction, product filtration, drying and spent-acid neutralisation serve selenium only. The furnace and the gas scrubber serve both products.
2. **Physical relationship.** None is evident for the shared furnace.
3. **WBCSD rule.** USGS estimates for 2025 are $28/kg for selenium and $38 per troy ounce for silver bullion (1), or about $1,220/kg silver. The ratio of about 44 exceeds 5, so the shared burden takes **economic allocation**.

As an illustration, valuing all 1,942 kg of silver and gold as silver gives selenium 28,000 / (28,000 + 2,372,600) = **1.2%** of revenue. Gold content would lower this further, while a discount on doré would raise it. Use payable doré terms before fixing any share. Aurubis also applies economic allocation between crude selenium, silver, gold and the platinum-group concentrate, on ten-year average prices (2).

The feed slimes are themselves a co-product of copper refining. Their burden must come from the copper model's own allocation.

## Library interfaces

- **[Primary copper brief, #777](777-primary-copper-smelting.md).** It collects raw anode slimes for external treatment and stops there. It carries no selenium tracer, so its assay needs one. At its quoted 5–12 kg slimes per tonne of cathode, 6,000 kg of slimes corresponds to about 500–1,200 t of cathode (*calculated*, ignoring mass lost in decopperising, so the true cathode tonnage is higher).
- **Gap between the two briefs.** Raw slimes in #777 hold 1 kg Cu in 5–12 kg, or 8–20% Cu, against 0.34% in this feed. Neither brief owns the decopperising leach. A person must assign it before the models are linked.
- **`sulfuric-acid-1`** burns sulfur to SO₂ as an internal stream. It is a design reference for on-site SO₂, not a supplier of it. Cleaned smelter gas is another option, provided the acid output of #777 is reduced to match.
- **`soda-ash-1`** or **`soda-ash-trona-1`** can supply flux, **`asu-1`** oxygen, **`chlor-alkali-1`** caustic soda and **`hydrated-lime-1`** lime. Match concentration, pressure and purity before linking.
- `chemicals/chemicals.yaml` already has `sulfur-dioxide`, `sulfuric-acid`, `sodium-hydroxide`, `sodium-carbonate`, `silicon-dioxide` and `oxygen`. Selenium, selenium dioxide, selenous acid, doré and anode slimes need entries when a process folder is started.

## Open points

1. Fate of selenium in scrubber mud, which controls overall recovery.
2. Tellurium, lead, arsenic and mercury in the liquor and product, with a product assay for this route.
3. SO₂ excess, residence time, temperature and acidity in precipitation.
4. A full slime assay, including moisture and the gold to silver ratio.
5. Furnace fuel, oxygen, power and water from a metered campaign.
6. Selenium limits and measured releases for treated water and stack gas.
7. Owner of the decopperising step.

SeO₂ and selenous acid are toxic. Any design needs enclosed gas handling and a scrubber failure case.

**Next bounded deliverable:** a one-page mass balance of the scrubber, mud leach and SO₂ precipitation, built from one plant or pilot dataset that reports selenium and tellurium in liquor, mud, product and filtrate. Start a process folder only once that balance closes and a person has assigned the decopperising step.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own form. No text, tables or figures are reused.

| # | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | [USGS, Mineral Commodity Summaries 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=172), Selenium, pp. 168–169, and Silver, p. 172 (price) | Those pages | US government public domain |
| 2 | [Aurubis, Life Cycle Assessment of RETORTE Selenium Products (2024)](https://www.aurubis.com/dam/jcr:ce42586d-2d77-4cca-b3d2-6a3d37599858/Aurubis_Report%20LCA%20Selenium%202024%20(2).2025-04-29-13-30-41.pdf), pp. 1–3, process description and co-product treatment | Full. Its inventory is withheld as confidential. | Company copyright, facts only |
| 3 | [Moosavi-Khoonsari and Tripathi, Processes 12, 2686 (2024)](https://doi.org/10.3390/pr12122686), §§2.2 and 3.1–3.10, Table 1 | Those sections | CC BY 4.0. Some of its figures belong to third parties and are not used. |
| 4 | [US 4,581,064, Noranda, Treatment of anode slimes in a top blown rotary converter](https://patents.google.com/patent/US4581064A/en), description and Example 2, Table II | Description and examples | Public patent disclosure, facts only |
| 5 | [US 7,670,575 B2, Method and device for treating anode slime](https://patents.google.com/patent/US7670575B2/en), description and Example | Full | Public patent disclosure, facts only |
| 6 | [US EPA archive, Selenium mineral processing profile](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-sel.pdf), sections B.1–B.2 | Full. Its data date from the 1990s and earlier. | Public federal report, facts only |
| 7 | [US 4,163,046, International Nickel, Recovery of selenium](https://patents.google.com/patent/US4163046A/en), preferred embodiment and Example I | Description and examples | Public patent disclosure, facts only |
| 8 | [US 4,299,810, Kennecott, Process for separating selenium and tellurium](https://patents.google.com/patent/US4299810A/en), state of the art and Example | Description and example | Public patent disclosure, facts only |
| 9 | [SCRREEN2 factsheet, Selenium](https://scrreen.eu/wp-content/uploads/2023/08/SCRREEN2-factsheets_SELENIUM.pdf), PDF p. 18, citing Kavlak and Graedel (2013) | That passage. The cited paper was not read. | Reuse terms not checked, facts only |

**Leads not used.** The Umeå University thesis on selenium recovery named in the issue ([record](https://umu.diva-portal.org/smash/get/diva2:703367/FULLTEXT01.pdf)) refused access on that date, so its operating values are left out. The EU [Non-Ferrous Metals BREF](https://publications.jrc.ec.europa.eu/repository/handle/JRC107041) could not be downloaded and remains to be checked for emission and energy data. [Ullmann's, Selenium and Selenium Compounds](https://doi.org/10.1002/14356007.a23_525) is a discovery pointer only and was not read for this brief.
