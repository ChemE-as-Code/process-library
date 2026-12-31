# Calcium fluoride from fluorspar flotation

[Issue #1292](https://github.com/ChemE-as-Code/process-library/issues/1292) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3 · Unreviewed discovery brief

## Product and scale

**ASSUMED** functional unit and route — 1,000 kg of dry acid-grade fluorspar concentrate
at the mine site's dryer outlet, made by flotation of mined ore. The acid-grade threshold
is above 97 wt% CaF₂ [1]. The **ASSUMED** 97.5 wt% target matches the dried spar bought
by `processes/hydrogen-fluoride-1` as `feed:SPAR` [3]. This existing demand and the
documented mineral separation route [2] favour concentrate over synthetic CaF₂ from
fluorosilicic acid.

USGS estimated US acid-grade imports for consumption in 2024 at 400,000 metric tonnes
and identified anhydrous HF as the leading domestic acid-grade use [1, PDF p. 1].
That measures market scale. **OPEN** — annual dry output and operating records of a
specific mine using the complete sequence below.

The gate precedes HF manufacture and the [electrolysis of HF](1002-fluorine.md).
[Fluorosilicic acid conversion to sodium fluorosilicate](1003-fluorine-compounds.md)
uses a different feed and product. [Aluminium fluoride and cryolite](1105-aluminium-fluoride-cryolite.md)
extend downstream through HF chemistry. When linking to that brief, count spar drying only once.

## Mine to dry concentrate

USGS describes crushing and grinding, gravity separation or flotation, and slurry
tailings [2]. The Ullmann scope note [5] identifies dense-medium upgrading ahead of
flotation. **ASSUMED** boundary for this screen, including that optional step and
placing drying with the supplier to match [3].

| Stage | Included | Outside or crossing the gate |
| --- | --- | --- |
| Mine | Extract ore and haul to crusher | In-situ ore is a resource. Buy diesel and electricity. Strip rock goes to waste storage. |
| Upgrade | Crush, separate in ferrosilicon suspension, recover medium, grind enriched fraction | Buy medium make-up, water and grinding media. Coarse rejects leave for disposal. |
| Concentrate | Condition pulp, float and clean in stages, thicken, filter and return water | Buy fatty-acid collector and modifiers. Send fine tailings to impoundment and purge to treatment. |
| Finish | Dry cake with purchased gas heat and dispatch dry spar | Water vapour and dryer exhaust leave. Freight, spar preheating and HF production are outside. |

**ASSUMED** no saleable co-product. Barite or base-metal recovery would require separate
assays, yields and a market [5]. Final waste management and upstream manufacture of
purchases are outside. **OPEN** — stripping ratio, reject split, consumables, water
balance, cake and shipment moisture, dust, exhaust and effluent measurements.

## Screening mass balance

**ASSUMED** illustrative dry ore assay 39 wt% CaF₂ and overall CaF₂ recovery 5/6,
both **OPEN** for a real deposit. These round inputs test closure across both
separations. Use the **ASSUMED** 0.1 wt% retained fatty acid in [3]. Count only
ore solids and retained collector here. Excess reagent and water flows remain **OPEN**.

All masses below are *calculated* in kg per functional unit.

- Product contains 1,000 × 0.975 = 975 CaF₂, 1,000 × 0.001 = 1 collector and 1,000 − 975 − 1 = 24 gangue.
- Ore contains 975 ÷ (5/6) = 1,170 CaF₂ in 1,170 ÷ 0.39 = 3,000 dry ore, leaving 1,830 gangue in the feed.
- Combined coarse rejects and fine tailings contain 1,170 − 975 = 195 CaF₂ and 1,830 − 24 = 1,806 gangue.
- Closure is 3,000 + 1 = 1,000 + 195 + 1,806 = 3,001 kg. Waste rock removed before ore processing is outside this solids calculation.

## Tier-0 comparison

The global activity `calcium-fluoride-fluorspar-mining` in
`lci/open/chemicals-feeds-c1.yaml` [4] counts each kilogram of delivered spar once.
The totals are *calculated* by multiplying its **ASSUMED** rates by 1,000. This gives
150 kWh electricity (0.15 kWh/kg), 10 kg diesel (0.01 kg/kg) and 400 MJ drying
heat (0.4 MJ/kg). None can be replaced from [1–2].

**OPEN** — meter mine and mill power against dry output, reconcile fleet fuel with
haul distances and waste movement, and obtain cake moisture and dryer fuel or
useful heat on the same basis. The solids calculation identifies waste omitted
from Tier-0 but cannot establish utility intensities or reagent losses.

## Source register

1. [USGS, Mineral Commodity Summaries 2025, Fluorspar](https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-fluorspar.pdf), PDF p. 1, domestic use, US statistics (acid-grade imports, 2024 estimate) and tariff item 2529.22.0000. US government publication, factual use only.
2. [USGS Professional Paper 1802–G, Fluorine](https://pubs.usgs.gov/pp/1802/g/pp1802g.pdf), p. G3 (wet and dry concentrate), pp. G32–G33 (beneficiation and waste). US government publication, process facts restated.
3. [HF design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-fluoride-1/DESIGN.md), D-004, and [process inventory](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-fluoride-1/process.yaml), feedstock entry `feed:SPAR`. Repository design data, CC BY 4.0.
4. [Open feed inventory](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-feeds-c1.yaml), activity above, inputs and data-quality notes. Repository estimates, CC BY 4.0.
5. [Issue #1292 cross-reference](https://github.com/ChemE-as-Code/process-library/issues/1292) to [Ullmann, Fluorine Compounds, Inorganic](https://doi.org/10.1002/14356007.a11_307), original edition §2.2 p. 407 and §2.5 pp. 409–410. Qualitative issue notes only. **OPEN** — direct chapter review and [Kirk-Othmer](https://doi.org/10.1002/0471238961) Calcium Fluoride edition, chapter DOI and pages. No encyclopedia values used.
6. **OPEN** — [JRC BREF](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf) §6.2.2 returned a service outage and the [BGS factsheet link](https://www.bgs.ac.uk/download/fluorspar-mineral-planning-factsheet/) returned 404. No pages or data used from either.
