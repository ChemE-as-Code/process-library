---
stage: design-brief/v1
issue: 1199
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: solid fuel processing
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
# Raw shale oil from mined oil shale (solid-heat-carrier retort)

[Issue #1199](https://github.com/ChemE-as-Code/process-library/issues/1199) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

Numbers in parentheses point to the source register. *Calculated* marks our arithmetic on cited
figures, **ASSUMED** marks our own choices, and **OPEN** marks what we could not source or settle.
No value comes from an encyclopedia or a licensed database.

## Summary

- **Subject:** oil shale that is mined, crushed and retorted above ground. Oil from fractured wells is
  a different product and out of scope.
- **Route selected:** the Estonian Galoter retort (UTT-3000, now called Enefit-140), a rotary drum in
  which hot shale ash heats the shale. The feed is kukersite.
- **Functional unit:** 1 t of raw retort oil at the condensation outlet, not upgraded.
- **Main result** (*calculated* from the 1994 operating year): 1 t of oil needs about **7.9 t of
  as-received shale** and leaves about **4.9 t of ash**, 0.36 t of retort gas and 0.19 t of phenol water.
- **CO₂:** the furnace balance burns 433 kg of char organic matter per tonne of oil, which gives about
  **1.55 t** of CO₂ and at most 1.59 t. The term stays **OPEN**, because other estimates of the char
  carbon do not fit this balance. Burning the gas gives 0.89 t. Carbonate decomposition is **OPEN**:
  sources give anything from about 0.03 to 0.31 t.
- **Main gaps:** no complete plant test, the char carbon, the carbonate CO₂, and the oil yield against the Fischer assay.

## Oil shale is not a shale oil well

| | Mined oil shale: **this brief** | Tight oil from shale wells: **out of scope** |
| --- | --- | --- |
| What is in the rock | Kerogen, a solid organic material (1) | Liquid petroleum in rock of low permeability (1) |
| How oil is obtained | Mine the rock, then heat it to about 500 °C so that the kerogen cracks | Drill and fracture the rock hydraulically so that the oil flows (1) |
| Solid residue | Several tonnes of ash or spent shale per tonne of oil | No retorted solid |
| Product | Retort oil: 6.7 wt% oxygen and 0.7 wt% sulfur in the reference plant (2) | Crude oil |

The name "shale oil" is used for both. The US Energy Information Administration treats shale oil as a
subset of tight oil (1), while the Estonian industry uses it for retort oil. This brief therefore writes
**raw retort oil** for its product. Data for tight oil must not be mapped to it, or the reverse.

## Route and deployment

| Retort class | Decision |
| --- | --- |
| **Hot recycled ash, above ground (Galoter family)** | **Selected.** It takes fines, runs commercially, and has published annual feed, oil and gas figures for one plant |
| Hot gas through a vertical shaft (Kiviter) | Variant, not balanced here. It needs lump shale of 25–125 mm, and its semi-coke is dumped with 7–11.5 % carbon unburned (3). The spent-solid boundary would differ |
| In situ retorting | Excluded: no mined feed and no recovered spent solid |

**How it works** (4). Shale below 25 mm is dried in hot flue gas and mixed with 2.8–3 parts of hot ash
per part of dry shale. It stays 14–16 min in a rotary drum, and the products leave at 470–490 °C. The oil
vapour is freed of dust and condensed. The semi-coke, which is the retorted shale with its residual
carbon, burns with too little air at 760–810 °C. Part of the resulting ash returns as heat carrier. The
rest leaves the process.

**Deployment evidence.** The first two UTT-3000 retorts started up at Narva at the end of 1979 (4). A 2019 paper
reports both Enefit-140 units and three similar Petroter units at full capacity, and 149,300 t of oil
from Petroter III in 2017 (5). This supports the route as commercial. Its operating status today was not
checked.

## Feed shale and oil yield basis

| Property | Value | Source |
| --- | --- | --- |
| Moisture, as received | 11.6 wt% | Midpoint of 11.43–11.72 % for shale fed to solid-heat-carrier plants, 1990–2010 (6) |
| Ash, as received | 45.3 wt% | Midpoint of 44.93–45.68 % (6) |
| Mineral CO₂, as received | 17.7 wt% | Midpoint of 17.37–17.96 % (6) |
| Organic matter, as received | 25.4 wt% | *Calculated* by difference. The source prints 26.5–27.5 % (6), so its groups do not add up to 100 % in this simple form |
| Carbon, as received | 19.8 wt% | Midpoint of 19.31–20.27 % (6), taken as organic carbon (**ASSUMED**) |
| **Fischer assay oil** | **18–19 wt% of dry shale**, about **188–198 L/t dry** | Narva feed, 1995–1997 (2). The litres are *calculated* with the plant oil's density of 0.96 t/m³ (2); using it for assay oil is **ASSUMED** |

The Fischer assay is a standard laboratory retort test. Plant yield is usually given as a share of it.

**The yield figures disagree.** The balance below gives 14.3 wt% oil on dry shale, which is 75–79 % of
the assay (*calculated*). The same paper states 85–90 % for the industrial yield (2). The assay and the
operating year are not the same period, and the moisture is an industry average. We keep the annual
tonnages and leave the assay efficiency **OPEN**.

Later figures are lower still: 15 t/h of oil from 130 t/h of raw shale (5), or 8.7 t of shale per
tonne of oil (*calculated*). That paper labels its yield of 0.115 t/t as "dry", but it equals the ratio to
*raw* shale. We read it as raw.

## Functional unit and boundary

The functional unit is **1 t of raw retort oil, all condensed fractions together**, at the outlet of the
condensation section.

| | Contents |
| --- | --- |
| **In** | As-received oil shale, delivered; combustion air; process water; electricity |
| **Inside** | Crushing, drying, mixing, retorting, dust removal, condensation, semi-coke combustion, ash separation, flue gas dedusting |
| **Out** | Raw retort oil; retort gas; phenol water; ash; flue gas with the dryer moisture |
| **Outside** | Mining, shale beneficiation and transport to the plant; combustion of the retort gas; phenol water treatment; the ash disposal area; oil upgrading |

**Oil boundary.** The oil leaves raw. Hydrotreating is `hydrotreating-1`'s business, not this one's. That
entry models a petroleum gas oil, however, so it does not yet cover an oil with 6.7 wt% oxygen. A
shale-oil variant would need its own evidence.

**Spent-solid boundary.** In this route the spent shale is burned inside the process, so the solid
that crosses the gate is **ash, not semi-coke**.

- **Quantity:** about 4.9 t per tonne of oil, dry (*calculated* below).
- **Residual carbon:** organic matter is usually no more than 0.5 wt% of the ash (2).
- **Destination:** the reference plant slurries it with recycled water to the power station's ash
  disposal area (4). It is **landfilled, not returned to the mine**. Slurry water is not in the balance.
- **Carbonate CO₂:** any released in the semi-coke furnace is **inside** the boundary. CO₂ taken up
  again by the ash on the disposal area is outside and **OPEN**.

**Mining is outside.** The shale is purchased at the plant gate. The library has no oil shale mining
entry, so that upstream burden is a gap.

## Material balance per tonne of raw retort oil

**Basis.** One retort in 1994: 564,000 t of shale, 71,300 t of oil and 19.2 million m³ of gas in 5,445 h
(2, 4). This is the only year with a gas figure before tyres and oily wastes were added to the feed in
1995 (2), which would inflate the oil yield. The feed tonnage is read as as-received shale (**ASSUMED**).

### Retort

| Stream | kg per t of oil | Basis |
| --- | ---: | --- |
| **Shale in, as received** | **7,910** | *Calculated*: 564,000 / 71,300 |
| Raw retort oil | 1,000 | Functional unit |
| Retort gas | 360 | *Calculated*: 269 m³ at 1.336 kg/m³. The density follows from the 2009 gas composition (3); its use for 1994 and normal conditions (0 °C, 101.325 kPa) are **ASSUMED** |
| Phenol water | 191 | *Calculated* from the midpoint of 2–3 t/h per retort (4) and 13.1 t/h of oil. The range is 153–229 kg |
| Moisture to the dryer flue gas | 918 | *Calculated*: 11.6 % of the feed |
| Spent shale (semi-coke) to the furnace | 5,441 | *Calculated* **by difference** |
| **Total out** | **7,910** | |

The balance closes because the spent shale is found by difference. It is not a measured closure.

**Independent check.** The feed carries 4,983 kg of mineral matter (ash plus mineral CO₂). That leaves
458 kg of organic residue in the semi-coke, or 8.4 wt% (*calculated*). Published values are up to 9.1 wt% of
carbonaceous residue (5) and 10.6 wt% of carbon (3), so the result is plausible but on the low side.

**Sensitivity.** A retort gas density of 1.165 kg/m³, printed in (2), would give 314 kg of gas and
46 kg more spent shale. If all of that is organic matter that burns, term 1a below rises from about 1,550 to
about 1,710 kg of CO₂ (*calculated*).

### Semi-coke furnace

| Stream | kg per t of oil | Basis |
| --- | ---: | --- |
| **Spent shale in** | **5,441** | From the retort |
| **Ash out** | **4,938** | *Calculated*: mineral matter, less the carbonate CO₂, plus 25 kg of unburned organic matter (0.5 wt% of the ash (2)) |
| Organic matter burned | 433 | *Calculated*: 458 − 25 |
| Carbonate CO₂ released | 70 | Working value at 5 % decomposition (**ASSUMED**); see below |
| **Total out** | **5,441** | Combustion air and the oxygen it adds to the flue gas are left out on both sides. So is sulfur captured by the ash |

## The CO₂ terms

| Term | kg CO₂ per t of oil | Status |
| --- | ---: | --- |
| **1a. Char combustion**, inside the gate | about 1,550, at most 1,588 | **OPEN**. *Calculated* from the furnace balance; other carbon estimates conflict with it |
| **1b. Retort gas combustion**, outside the gate | 887 | *Calculated* from the gas composition (3) |
| **2. Carbonate decomposition**, inside the gate | 28–312 | **OPEN**: the sources disagree about elevenfold |

**Term 1a.** The value follows from the 433 kg of organic matter burned in the furnace table, after
the 25 kg kept in the ash. Source (3) gives 3.69 % carbon in 3.79 % organic content for the solids
leaving the retort, so the organic matter is 97.4 % carbon. That is 421.6 kg of carbon burned, or
421.6 × 44/12 = **1,546 kg of CO₂**. Using this ratio for the 1994 plant is **ASSUMED**. Even pure carbon
would give only 433 × 44/12 = **1,588 kg**, the ceiling for this balance.

Two other estimates give more carbon than the balance burns. We keep them **as diagnostics only**;
neither is a result. Both subtract the 24 kg of carbon that stays in the ash.

| Diagnostic (*calculated*) | Carbon burned, kg per t of oil | CO₂, kg per t of oil | Fits 433 kg burned? |
| --- | ---: | ---: | --- |
| Carbon by difference: 1,566 kg in the shale, less 823 kg in the oil (82.3 wt% carbon (2)), 242 kg in the gas and 24 kg in the ash | 477 | 1,749 | No, at least 44 kg too much |
| 10.62 wt% carbon in the semi-coke (3), on 5,441 kg, less 24 kg in the ash | 554 | 2,030 | No, at least 121 kg too much |

Both point the same way: the organic residue in our balance may be too small. One possible cause is the feed
analysis. We use 25.4 wt% organic matter by difference, but the source prints 26.5–27.5 % (6), which would
be 87–166 kg more per tonne of oil. The first diagnostic also counts all feed carbon in (6) as organic
and leaves out carbon in the phenol water. The cause is not settled, so the term is **OPEN**.

All these figures assume complete oxidation of the carbon burned. In practice the furnace runs short of
air and some carbon leaves as carbon monoxide. Source (3) uses an oxidation factor of about 0.7, which is
not applied here. The real split is **OPEN**.

**Term 1b.** The gas is a co-product, burned in the neighbouring power station (4). Its CO₂ belongs to
whoever burns it, but it must not be lost from a wider study. The figure includes 51 kg of CO₂ already
present in the gas. We calculated carbon from the volume composition. The factor printed in (3) treats
volume percentages as mass percentages, so it is not used.

**Term 2.** The feed holds 1,400 kg of mineral CO₂ per tonne of oil (*calculated*). How much is released
depends on the furnace temperature:

| Extent of decomposition | kg CO₂ per t of oil (*calculated*) | Source |
| --- | ---: | --- |
| 2 % at 760 °C | 28 | (2), calculated there with about 50 % scatter |
| **5 % at 800 °C** | **70** | (2), same; used in the balance as the working value |
| 15 % at 850 °C | 210 | (2), same; above the normal furnace temperature |
| 22.3 % | 312 | (3), an estimate from the CO₂ in the retort gas |

A later life-cycle study puts carbonate at 17 % of the CO₂ from the retorting stage (6), which is
closer to the high end. **This brief does not quantify the carbonate term beyond that range.** It also
does not quantify the CO₂ of mining, electricity or oil upgrading.

## Energy and utilities

| Item | Value | Source |
| --- | --- | --- |
| Process heat | Supplied by burning the carbon left in the spent shale; the process covers its own heat | (6) |
| Electricity | 36 kWh per t of shale, about 285 kWh per t of oil (*calculated* on raw shale, **ASSUMED**) | (5) |
| Water | 0.51–0.53 t per t of dry shale, about 3.6–3.7 t per t of oil (*calculated*) | (5) |
| Oil, higher heating value | 39.6 MJ/kg | (2) |
| Retort gas exported | About 9.4–12.8 GJ per t of oil (*calculated*) | Lower heating values of 35 MJ/m³ (6) and 47.4 MJ/m³ (3), which disagree |

## Library links

| Entry | Connection |
| --- | --- |
| `hydrotreating-1` | Possible downstream step. Its feed is a petroleum gas oil, so it cannot take this oil unchanged |
| `cement-clinker-1`, `cement-1` | Possible users of the ash. No use is credited here |
| [#1187](https://github.com/ChemE-as-Code/process-library/issues/1187), [#1305](https://github.com/ChemE-as-Code/process-library/issues/1305), [#1392](https://github.com/ChemE-as-Code/process-library/issues/1392), [#1253](https://github.com/ChemE-as-Code/process-library/issues/1253) | Coal pyrolysis, gasification, conversion and tar. Related operations, different feed |

## Open points

**Keep P3 and do not open a process folder yet.** Needed first:

1. **A complete plant test.** Source (2) says none had been done by 2001. It should give feed moisture, all
   products and ash for the same period.
2. **Carbonate decomposition**, measured as CO₂ in the feed and in the ash.
3. **Char carbon and its oxidation**, including carbon monoxide in the flue gas. Measured organic
   matter and carbon in the feed, semi-coke and ash would settle term 1a.
4. **Oil yield against the assay**, with both on the same shale and the same dry basis.
5. **Allocation** between the oil and the exported gas. No choice is made here.
6. **Sulfur.** How much ends up in oil, gas, ash and stack gas, and how the hydrogen sulfide in the gas is removed.
7. **Shale mining** as an upstream dataset, and the fate of the ash: leaching, carbon dioxide uptake, and any use.
8. **Hazards. Not assessed.** Points to resolve: hot combustible vapour next to an air-blown furnace,
   carbon monoxide, hydrogen sulfide, phenols in the water, and alkaline ash.

## Source register

Facts and numbers are restated in our own form. No table, figure or passage is reproduced. Sources (2)
to (6) are free to read, but their copyright belongs to the Estonian Academy Publishers, whose
CC BY 4.0 licence covers only articles from January 2022 ([journal
policy](https://kirj.ee/oil-shale-editorial-policy/)). They are therefore used **for facts only**.

1. US Energy Information Administration, *Glossary*, entries
   [tight oil](https://www.eia.gov/tools/glossary/index.php?id=Tight_oil) and
   [oil shale](https://www.eia.gov/tools/glossary/?id=o), read 2026-12-30. US Government publication, public domain.
2. I. Öpik, N. Golubev, A. Kaidalov, J. Kann, A. Elenurm, "Current status of oil shale processing in
   solid heat carrier UTT (Galoter) retorts in Estonia", *Oil Shale* 18(2), 2001, 99–107.
   [PDF](https://kirj.ee/wp-content/plugins/kirj/pub/OS-2-2001-99-107_20220929170629.pdf). Used: Tables 2, 4
   and 7, assay, industrial yield, gas density, ash quality. Facts only.
3. A. Siirde, I. Roos, A. Martins, "Estimation of carbon emission factors for the Estonian shale oil
   industry", *Oil Shale* 28(1S), 2011, 127–139,
   [doi:10.3176/oil.2011.1S.05](https://doi.org/10.3176/oil.2011.1S.05). Used: Table 1 gas composition,
   semi-coke carbon, oxidation factor, carbonate estimate, vertical retort data. Facts only.
4. N. Golubev, "Solid oil shale heat carrier technology for oil shale retorting", *Oil Shale* 20(3S),
   2003, 324–332. [PDF](https://kirj.ee/public/oilshale/6_golubev_2003_3s.pdf). Used: process
   conditions, Table 2, phenol water, ash route. Facts only.
5. D. Neshumayev, T. Pihu, A. Siirde, O. Järvik, A. Konist, "Solid heat carrier oil shale retorting
   technology with integrated CFB technology", *Oil Shale* 36(2S), 2019, 99–113,
   [doi:10.3176/oil.2019.2S.02](https://doi.org/10.3176/oil.2019.2S.02). Used: Table 1, deployment,
   semi-coke residue. Facts only.
6. A. Siirde, M. Eldermann, P. Rohumaa, J. Gusca, "Analysis of greenhouse gas emissions from Estonian
   oil shale based energy production processes. Life cycle energy analysis perspective", *Oil Shale*
   30(2S), 2013, 268–282, [doi:10.3176/oil.2013.2S.07](https://doi.org/10.3176/oil.2013.2S.07). Used:
   Table 1 feed analysis, gas heating value, carbonate share. The paper draws on a licensed inventory
   database for its electricity factor; **that factor and the results built on it are not used**. Facts only.

**Title only, not read here:** Ullmann's Encyclopedia of Industrial Chemistry, *Oil Shale*
([doi:10.1002/14356007.a18_101.pub2](https://doi.org/10.1002/14356007.a18_101.pub2)), and *Direct
Heating with Circulating Heat Carriers*
([doi:10.1002/14356007.b03_18](https://doi.org/10.1002/14356007.b03_18)). No value is taken from either.

All calculations and prose here are original.
