---
stage: design-brief/v1
issue: 1125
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
  comparison: present
  target: absent
---
# Gypsum and plasterboard — kettle stucco to paper-faced board

[Issue #1125](https://github.com/ChemE-as-Code/process-library/issues/1125) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Unreviewed.** Maturity is not assessed. No process ID is reserved. **ASSUMED** denotes
a screening choice and **OPEN** a missing measurement or unresolved question.
Arithmetic below gives *calculated* results, with rounding only for display.

## Product and scale

Use standard paper-faced Gyproc WallBoard at nominal 12.5 mm and its specified minimum
7.7 kg/m² ([British Gypsum data sheet, Dimensions and weights](https://www.british-gypsum.com/documents/product-data-sheet-pds/british-gypsum-pds-gyproc-wallboard-12-5mm.pdf)).
The functional unit is 1,000 kg of unpacked board at the factory gate, or
1,000 / 7.7 = 129.87 m² at that minimum. Actual average weight is **OPEN**.

[Knauf Tanzania, Mkuranga II plant overview](https://knauf.com/en-TZ/knauf-gypsum)
reports over 43 million m²/year. Take 43 million m²/year as **ASSUMED** saleable
capacity, equivalent to 43 million × 7.7 / 1,000 = 331,100 t/year on this single grade.
The plant illustrates scale only. Deployment of this exact feed, kettle and grade together is **OPEN**.

## Feed choice and boundary

Select natural rock so the base case can operate independently of a power station.
[USGS, Mineral Commodity Summaries 2025, Gypsum, Domestic Production and Substitutes](https://pubs.usgs.gov/periodicals/mcs2025/mcs2025.pdf#page=90)
estimates US crude production at 22 million tonnes in 2024. Synthetic sources together
accounted for about 34% of US supply. They include flue-gas desulfurisation (FGD)
gypsum used for wallboard. FGD-only board tonnage is **OPEN**. Local availability
depends on operating scrubbers, cake dewatering and delivery contracts.

Compare **ASSUMED** deliveries with identical dry assays to isolate the drying penalty.
Both contain 918.4 kg dihydrate and 21.6 kg inert minerals per 940 kg dry solids
(918.4 / 940 = 97.70% purity). Actual purity, chlorides and moisture distributions
for both suppliers are **OPEN**.

- Rock carries **ASSUMED** 20 kg free water, or 20 / 960 = 2.08% wet basis.
  Dry during grinding.
- FGD cake at **ASSUMED** 10% free moisture needs 940 / 0.90 = 1,044.44 kg wet feed.
  Bypass crushing and flash dry before the kettle. Remove 104.44 kg free water,
  an extra 104.44 − 20 = 84.44 kg.

Follow [EPA AP-42 §11.16.1–2, pp. 1–3](https://www.epa.gov/sites/default/files/2020-10/documents/c11s16.pdf)
for the main operations. Start at receipt. Exclude quarrying, power generation and
scrubbing, manufacture of liner paper and additives, inbound transport, packaging,
installation and disposal. Include crushing, drying, milling, indirect kettle calcination
to beta-hemihydrate, dust collection and stucco storage. From that intermediate gate,
mix with water and additives, form between paper webs, allow the core to set on the belt,
cut, tunnel dry, trim and inspect.

Include separation of rejected board and return of clean core fines before calcination.
Route rejected paper to external recovery and contaminated fines to waste. Collect dust
at mills, kettle and saws in fabric filters and return suitable solids. Actual stack
particulate, reject rate, recovery yield and purge are **OPEN**. Use **ASSUMED** zero
scrap generation and dust escape for the ideal yield calculation, hence zero return
and waste. Real returns will increase gross throughput and may require recalcination.

## Material balance

[NIST, Bentz et al., p. 5, gypsum thermochemistry](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=101178#page=5)
gives rounded molar masses of 172.2 and 145.2 kg/kmol for dihydrate and hemihydrate.
Water on that basis weighs (172.2 − 145.2) / 1.5 = 18 kg/kmol.
Assume complete conversion in both steps with no anhydrite formation.

- Kettle — CaSO₄·2H₂O → CaSO₄·0.5H₂O + 1.5 H₂O(g)
- Setting — CaSO₄·0.5H₂O + 1.5 H₂O(l) → CaSO₄·2H₂O

Per tonne of board, 918.4 / 172.2 = 16/3 kmol carries (16/3) × 2 × 18 = 192 kg
combined water. Calcination releases (16/3) × 1.5 × 18 = 144 kg and leaves
192 − 144 = 48 kg bound. Stucco weighs (16/3) × 145.2 + 21.6 = 796 kg including inerts.

**Intermediate gate, per tonne of stucco.** Divide by 0.796 to obtain
960 / 0.796 = 1,206.03 kg delivered rock, 20 / 0.796 = 25.13 kg free water
removed and 144 / 0.796 = 180.90 kg crystal water released.

**Board line, kg per functional unit.** Assume 500 kg gauging water, 50 kg dry liners
(both faces together), 5 kg starch and 5 kg other dry additives (set regulator and
foaming agent). Setting binds 144 kg again. At **ASSUMED** zero residual free moisture
the dryer removes 500 − 144 = 356 kg.

- Wet board weighs 796 + 500 + 50 + 5 + 5 = 1,356 kg.
- Saleable board weighs 918.4 + 21.6 + 50 + 5 + 5 = 1,000 kg.
- Across both gates, 960 + 500 + 50 + 5 + 5 = 1,520 kg in and
  1,000 + 20 + 144 + 356 = 1,520 kg out. Combustion gases are outside this solids and water balance.

## Energy and direct emissions

Use **ASSUMED** natural gas inputs on a gross heating value basis and **ASSUMED**
electricity draws. These are scenario inputs pending separate meters.

| Operation | Gas (MJ) | Electricity (kWh) |
| --- | ---: | ---: |
| Preparation and kettle per tonne stucco | 1,200 | 30 |
| Same per tonne board | 1,200 × 0.796 = 955.2 | 30 × 0.796 = 23.88 |
| Board dryer and line per tonne board (gas to dryer only) | 1,500 | 50 |
| Integrated per tonne board | 955.2 + 1,500 = 2,455.2 | 23.88 + 50 = 73.88 |

NIST (above, discussion following the property table) calculates 3.01 MJ per kg
of water released at 150 °C for the first dehydration step. This includes release
as vapour. Use **ASSUMED** 2.4 MJ/kg latent heat for free water at both dryers.

- Rock preparation and kettle require 144 × 3.01 + 20 × 2.4 = 481.44 MJ/t board
  for reaction and evaporation, or 481.44 / 955.2 = 50.4% of fuel.
  FGD adds 84.44 × 2.4 ≈ 203 MJ/t before losses.
- Board evaporation takes 356 × 2.4 = 854.4 MJ/t, or 854.4 / 1,500 = 57.0% of fuel.
  Both allowances leave room for sensible heating, hot exhaust and casing losses.
  No credit is taken for exothermic setting or heat recovery.

Gypsum calcination releases water and no process CO₂. With
[EIA, Carbon Dioxide Emissions Coefficients by Fuel, Natural Gas row](https://www.eia.gov/environment/emissions/co2_vol_mass.php)
at 52.91 kg CO₂ per million Btu and **ASSUMED** rounded conversion of 1,055 MJ
per million Btu, direct fuel CO₂ is 2,455.2 × 52.91 / 1,055 = 123.1 kg/t board.
This excludes grid and upstream emissions.

## Comparison and qualification

In `lci/open/building-products.yaml`, the `plaster-gypsum` inputs per tonne are
1.18616 × 1,000 = 1,186.16 kg pure rock, 1.6 × 1,000 = 1,600 MJ fuel and
0.03 × 1,000 = 30 kWh. Here wet rock includes moisture and gangue, assumed fuel
is lower and electricity matches.

The `plasterboard` activity charges 0.94 × 1,000 = 940 kg stucco, equal here to
the **set mineral mass**. Counting the 144 kg regained during setting reduces
stucco to 796 / 1,000 = 79.6% of board. Screening dryer fuel is 2.2 × 1,000 =
2,200 MJ and integrated fuel is 2,200 + 940 × 1.6 = 3,704 MJ/t. Its evaporation
estimate of 0.5 × 1,000 = 500 kg exceeds the balanced 356 kg. Integrated power is
0.05 × 1,000 + 940 × 0.03 = 78.2 kWh/t. Screening mentions liners but charges
no paper input. This balance counts 50 kg at receipt with paper production outside.

- **Tier 1 gaps.** Confirm a producer recipe, delivered assays, source mix, average
  board weight and moisture, annual output, paper purchases, scrap destinations,
  dust losses and metered utilities on matching boundaries.
- **Tier 2 gaps.** Obtain kettle temperature and residence time versus phase assay,
  mill and fan loads, slurry water demand, set time, belt speed, dryer zone airflows,
  humidity, recirculation and heat losses. Validate against independent operating runs
  including recycle and FGD trials.

The Ullmann chapter and external LCI records named in the issue were unread and unused.
The standalone USGS gypsum PDF was inaccessible. The full volume linked above was read
for the gypsum statistics.
