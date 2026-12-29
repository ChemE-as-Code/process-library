# Oil sands extraction and upgrading

[Issue #817](https://github.com/ChemE-as-Code/process-library/issues/817) is an
unreviewed discovery brief under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review are not assessed.
Numbers in brackets refer to the source register. Page numbers are PDF pages.

## Recommendation

Model first: **mined ore to diluted bitumen, by water-based extraction and
paraffinic froth treatment**, with Imperial's Kearl mine in Alberta as the
reference operation.

The issue covers three plants. They stay separate:

| Boundary | In | Out | Status |
| --- | --- | --- | --- |
| **A. Mine and extraction** | Mined ore | Dry bitumen, shipped as dilbit | **This brief** |
| B. In situ recovery by steam-assisted gravity drainage (SAGD) | Bitumen in the reservoir, steam | Dry bitumen, shipped as dilbit | Follow-up |
| C. Upgrading | Bitumen from A or B | Synthetic crude oil (SCO), coke, sulphur | Follow-up |

Boundary A at Kearl comes first for three reasons:

- **The public data are for one site.** Regulator statistics [1], the
  operator's water balance [2] and federal emission reports [3, 4] all cover
  Kearl alone.
- **There is no upgrading in the figures.** Kearl reports no SCO production
  and no bitumen sent to further processing [1, p. 31]. At an integrated site
  such as Horizon, fuel and power for mining and upgrading are reported
  together [1, pp. 9–13].
- **It gives boundary C a defined feed.**

## Products and functional unit

Three products must not be mixed up:

| Name here | Meaning |
| --- | --- |
| **Bitumen** | Dry and free of solvent and diluent |
| **Dilbit** | Bitumen plus pipeline diluent, as shipped |
| **SCO** | Product of an upgrader. Not made in boundary A |

**Functional unit: 1 m³ of dry bitumen at 15 °C, delivered in dilbit at the
mine gate.** At Kearl in 2025 it leaves as **1.392 m³ of dilbit**, with 0.392 m³
of diluent (28.2 vol%). The pool specification allows at most 0.5 vol% sediment
and water and a density of 904–940 kg/m³, typically 925 [5]. All "per m³"
values below refer to bitumen, never to dilbit.

Volumes are used because the regulator reports volumes. For masses, bitumen is
taken as 1,002 kg/m³. A patent gives this for ore bitumen at 20 °C
[6, p. 7]. Using it at 15 °C, and for bitumen that has lost some asphaltenes,
is **ASSUMED**.

**The diluent is reported under "Synthetic Crude Oil".** In [1, p. 31] Kearl
receives and delivers 6.46 million m³ under that heading. A blend at 925 kg/m³
implies a density of about 729 kg/m³ for this stream, so this brief reads it as
light pipeline diluent (**ASSUMED**). Its composition is **OPEN**.

| Step | Boundary A |
| --- | --- |
| Mining, haulage, crushing | Inside |
| Slurry preparation, separation and flotation | Inside |
| Froth treatment, solvent recovery from bitumen and tailings | Inside |
| Tailings thickening, ponds and water recycle | Inside |
| On-site heat and power | Inside |
| Diluent production, and its recovery at the destination | Outside |
| Purchased electricity and gas supply | Outside, linked datasets |
| Pipeline, upgrading, refining, final reclamation | Outside |

## Scale and stability

| Kearl | 2023 | 2024 | 2025 |
| --- | ---: | ---: | ---: |
| Bitumen produced, million m³ | 16.73 | 17.43 | 17.28 |
| Bitumen delivered, million m³ | 15.85 | 16.58 | 16.47 |
| Ore processed, million t | 164.6 | 166.0 | 161.9 |
| Bitumen in processed ore, wt% | 11.27 | 11.62 | 11.93 |
| Ore, t per m³ delivered | 10.39 | 10.01 | 9.83 |
| Bitumen produced, % of bitumen in ore | 90.3 | 90.6 | 89.7 |
| Gas used as fuel, m³ per m³ | 75.8 | 67.8 | 66.9 |
| Electricity used, kWh per m³ | 105 | 100 | 98 |
| Solvent flared or wasted, volumes per 1,000 produced | 1.32 | 1.43 | 1.41 |

The first four rows are from the annual editions of [1]. The others are
calculated from them. Production in 2025 equals about 298,000 barrels per day.

## Process outline

Ore is crushed and slurried with warm water. Bitumen floats off as froth, and
sand and fines leave as tailings. A paraffinic solvent is mixed into the froth
to separate bitumen from water and solids. The water and solids go to a
tailings solvent recovery unit [7, p. 22]. Paraffinic solvent also
precipitates part of the asphaltenes, so some hydrocarbon is rejected.
Diluent is then added for the pipeline.

Kearl runs two plants. Thickeners treat the fine tailings, and tailings from
solvent recovery go to a separate in-pit area [2].

An approval annexed to a 2018 decision set two annual limits [7, p. 44]. Later
amendments were not read.

| Item | Limit in that approval | Kearl 2025, calculated from [1] |
| --- | --- | --- |
| Solvent loss, whole site | 4 volumes per 1,000 of bitumen produced | 1.41 |
| Asphaltene rejection | 10 mass% of bitumen produced | 4.7 vol% of produced bitumen reported as "flared/wasted" |

The two columns are not measured the same way, so this is a check of scale and
not a statement on compliance. Reading "flared/wasted" bitumen as material
rejected in froth treatment is **ASSUMED**.

## Mass balance per m³ of bitumen

Year 2025, divided by 16,472,116 m³ delivered. Three balances are given,
because they answer different questions:

| Balance | Boundary | In minus out | Share of input |
| --- | --- | ---: | ---: |
| 1. Extraction only, as reported | Extraction and froth treatment. Process water comes in, tailings water goes out | −0.7 kg | −0.004% |
| 2. Full site, as reported | Boundary A: mine, plants, tailings ponds and water recycle | **+552 kg** | **+4.8%** |
| 3. **Reference balance** | Boundary A, at steady state, with the reconciliation assumptions R1–R4 | **0** | **0** |

**Use balance 3 for a model of boundary A.** It closes because of its
assumptions, not because the Kearl data do. Balance 2 keeps the reported
discrepancy, all of it water, and balance 3 shows it again as an adjustment.

**ASSUMED inputs, all balances.**

- Ore holds 11.93 wt% bitumen [1] and 4.07 wt% water [2, p. 30]. Solids are the
  rest, 84.00 wt%. The operator's own three values add up to 100.99%.
- Water has a density of 1,000 kg/m³, the froth solvent 630 kg/m³ and the
  pipeline diluent 729 kg/m³ (derived above).
- Bitumen that is in the ore but not in production leaves with the tailings.
- Water and solids in the dilbit are left out. The limit in [5] would be about
  7 litres.
- Totals are formed before rounding.

**Left out.** Natural gas, fleet diesel, oxygen and combustion products are
not in balances 1 and 2. Balance 3 adds them. Flocculant and other chemicals are
in none, because [1] and [2] do not report them. Overburden stays on the site,
so it would enter both sides equally. Its tonnage is **OPEN**.

### Balance 1: extraction only

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Ore processed | 9,826.5 | Dilbit | 1,288.0 |
| *of which bitumen* | *1,172.3* | *of which bitumen* | *1,002.0* |
| *of which water* | *399.9* | *of which diluent* | *285.8* |
| *of which solids* | *8,254.3* | *of which froth solvent* | *0.1* |
| Warm process water | 9,695.2 | Solids to tailings | 8,254.3 |
| Pipeline diluent received | 285.8 | Water to tailings | 10,095.8 |
| Pipeline diluent drawn from stock | 0.3 | Bitumen left in tailings | 121.1 |
| Froth solvent received | 1.3 | Bitumen flared or wasted | 49.2 |
| | | Froth solvent flared or wasted | 0.9 |
| | | Froth solvent burned | 0.2 |
| | | Pipeline diluent burned | 0.2 |
| **Total** | **19,809.1** | **Total** | **19,809.8** |

Stock changes of bitumen (0.01 kg drawn) and froth solvent (0.02 kg added) are
in the totals but too small to list. The −0.7 kg is the rounding of ore water
to 6.6 million m³ in [2].

This closes **by construction**. Solids and bitumen in tailings are found by
difference, the diluent density is fitted to the blend, and the operator's
water to tailings is the sum of the two water inputs. The independent checks
are weaker:

- The regulator reports 161.9 Mt of ore at 11.93% [1, p. 30], the operator
  163.9 Mt at 11.98% [2, p. 30]. The second pair gives **1.7% more bitumen**
  in the ore and lowers recovery from 89.7% to 88.2%. The ore tonnage alone
  differs by 124 kg per m³.
- With the operator's 84.94 wt% solids in place of the difference, solids would
  be 92 kg higher.
- Directive 082 uses a plant recovery factor of 90 wt% for ore at or above
  11 wt% bitumen [8, p. 3]. Both recoveries are close to it. The directive
  applies the factor with other criteria, so this is not a compliance check.
- Of the bitumen in the ore, **85.5% is delivered**, 4.2% is flared or wasted
  and 10.3% stays in tailings.

### Balance 2: full Kearl site, as reported

Recycled water is now internal. Tailings, and the water stored in them, stay on
the site and count as outputs. The water flows are those of [2, p. 28].

| In | kg | Out or stored | kg |
| --- | ---: | --- | ---: |
| Ore processed, with its water | 9,826.5 | Dilbit | 1,288.0 |
| River water | 267.1 | Solids in tailings | 8,254.3 |
| Groundwater | 285.3 | Water stored in tailings | 1,329.5 |
| Net rain and snow | 928.8 | Bitumen left in tailings | 121.1 |
| Pipeline diluent received | 285.8 | Bitumen flared or wasted | 49.2 |
| Pipeline diluent drawn from stock | 0.3 | Froth solvent flared or wasted | 0.9 |
| Froth solvent received | 1.3 | Froth solvent and diluent burned | 0.5 |
| **Total** | **11,595.2** | **Total** | **11,043.5** |
| | | **Residual, not accounted for** | **551.7** |

**The residual is +551.7 kg, or 4.8% of the input.** It is the 9.1 million m³ of
water in the next section (552.4 kg), less the 0.7 kg of rounding from
balance 1. In this balance it is not assigned to any stream. Rounding in the
published water flows can explain about ±12 kg of it. The ore and solids
differences listed under balance 1 come on top and are hidden here too, because
solids are found by difference.

The mine dug 160.6 Mt and the plants processed 161.9 Mt [1, p. 30]. The 1.2 Mt
between them (75 kg per m³) is read as ore drawn from stockpiles (**ASSUMED**).
It enters both ways as ore and does not change the residual.

### Balance 3: closed reference balance for boundary A

Four reconciliation assumptions turn balance 2 into a steady-state balance.
**All four are ASSUMED.** R1 is the only large one.

| | Assumption | Change, kg | Why |
| --- | --- | ---: | --- |
| **R1** | All water that enters the site and has no reported outlet stays in the tailings | +551.7 stored | See below |
| **R2** | Stocks do not change. Diluent and froth solvent bought equal their use | diluent +0.3 and solvent −0.02 bought; stock draw removed | A steady plant cannot draw on stock |
| **R3** | Solids are 100% less bitumen and water. Bitumen in tailings is ore bitumen less production | 0 | Already used in balances 1 and 2. The operator's composition adds up to 100.99% |
| **R4** | All gas, diesel, burned solvent and burned diluent burn completely | see fuel table | Stack gas is not reported by mass |

| In | kg | Out or stored | Reported, kg | Adjustment, kg | Reference, kg |
| --- | ---: | --- | ---: | ---: | ---: |
| Bitumen in ore | 1,172.3 | Bitumen delivered | 1,002.0 | 0 | 1,002.0 |
| Water in ore | 399.9 | Diluent delivered | 285.9 | 0 | 285.9 |
| Solids in ore | 8,254.3 | Froth solvent delivered | 0.1 | 0 | 0.1 |
| River water | 267.1 | Solids in tailings | 8,254.3 | 0 | 8,254.3 |
| Groundwater | 285.3 | **Water stored in tailings** | **1,329.5** | **+551.7 (R1)** | **1,881.2** |
| Net rain and snow | 928.8 | Bitumen left in tailings | 121.1 | 0 | 121.1 |
| Pipeline diluent bought | 286.2 | Bitumen flared or wasted | 49.2 | 0 | 49.2 |
| Froth solvent bought | 1.3 | Froth solvent flared or wasted | 0.9 | 0 | 0.9 |
| | | Froth solvent and diluent to fuel | 0.5 | 0 | 0.5 |
| **Total** | **11,595.2** | **Total** | **11,043.5** | **+551.7** | **11,595.2** |

**In minus out is 0.0 kg.** Each component also closes on its own:

| Component | In, kg | Out or stored, kg |
| --- | ---: | --- |
| Bitumen | 1,172.3 | 1,002.0 + 121.1 + 49.2 |
| Water | 1,881.2 | 1,881.2 stored |
| Solids | 8,254.3 | 8,254.3 stored |
| Pipeline diluent | 286.16 | 285.92 delivered + 0.24 burned |
| Froth solvent | 1.25 | 0.93 flared or wasted + 0.22 burned + 0.11 delivered |

The last digit of a sum can differ by one from rounding.

**Why R1 changes the stored water.** Among the operator's flows, storage is the
one with the weakest basis: the report calculates it as tailings inflow minus
the return to the recycle pond [2, p. 28]. R1 keeps every reported inflow and
the reported extraction demand. It changes four internal flows and the storage:

| Million m³ in 2025 | Reported | Reference |
| --- | ---: | ---: |
| River water to utilities | 4.5 | 4.4 |
| River water to the recycle pond | 1.0 | 0.0 |
| Tailings return to the recycle pond | 164.4 | 155.3 |
| Recycle pond to utilities | 155.2 | 155.3 |
| **Stored in tailings** | **21.9** | **31.0** |

With these values every part of the site closes: 4.4 + 155.3 = 159.7 to
extraction, and 166.3 + 4.7 + 15.3 − 155.3 = 31.0 stored.

*Plausibility.* The change raises water from 13.9 to 18.6 wt% of water plus
solids in the tailings. At an ASSUMED grain density of 2,650 kg/m³ and full
saturation, water fills 30% of the volume before and 38% after. Neither value is
impossible for settled sand and fines, so this does not prove R1.

**The alternative puts the error in the weather term.** If the reported storage
is right, net rain and snow must fall from 928.8 to 377.1 kg, and the balance
closes at 11,043.5 kg. The regulator's surface runoff, 425.9 kg [9], is near
that value, but the two terms may be defined differently. So stored water is
**1,330–1,881 kg**, and net rain and snow **377–929 kg**. River water and
groundwater do not depend on the choice. A third option, more water in the
ponds, is not supported: free water on them fell by 2.1 million m³ between the
surveys [2, p. 28].

**Fuel and combustion.** This closes separately and adds the same mass to both
sides:

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Natural gas, burned and flared (68.0 m³) | 46.3 | Carbon dioxide | 154.7 |
| Froth solvent and diluent, from the table above | 0.5 | Water vapour | 114.6 |
| Fleet diesel, estimated | 8.3 | | |
| Oxygen from air | 214.3 | | |
| **Total** | **269.4** | **Total** | **269.4** |

Gas is taken as pure methane at 0.68 kg/m³, both liquids as pentane and diesel as
86.5 wt% carbon and 13.5 wt% hydrogen (all **ASSUMED**). The diesel comes from
the 2024 fleet CO₂. Nitrogen and excess air pass through and are left out.
**Do not use this CO₂ as the emission figure.** The reported total for 2024 is
180.8 kg, and the difference is discussed under emissions.

Counting the 0.5 kg only once, boundary A takes in and gives out
**11,864.1 kg**.

## Froth solvent circuit

**Reported flows.** This is the stream listed as "Diluent Naphtha"
[1, p. 32], read here as the froth treatment solvent (**ASSUMED**).

| 2025 | m³ | Litres per m³ of bitumen | kg per m³ |
| --- | ---: | ---: | ---: |
| Received (reported make-up) | 33,323.5 | 2.023 | 1.27 |
| Added to stock | 556.8 | 0.034 | 0.02 |
| Flared or wasted | 24,356.2 | 1.479 | 0.93 |
| Burned as fuel | 5,643.2 | 0.343 | 0.22 |
| Delivered with the product | 2,767.2 | 0.168 | 0.11 |
| **Used, equal to steady-state make-up** | **32,766.6** | **1.989** | **1.25** |

**Circulation is not reported for Kearl, so it is estimated.** The mine's
approval process describes a high-temperature paraffinic process with solvent
recovery from the tailings [14, pp. 50–51]. Two patents from the owners describe
such a plant with two settling stages:

- The solvent-to-bitumen ratio in the first stage is 1.4 to 2.2, or about 1.6.
  Imperial's patent gives it **by weight** [15], ExxonMobil's gives the same
  numbers **by volume** [16].
- An example froth holds 60 wt% bitumen, 30 wt% water and 10 wt% solids [16].

Another operator's patent aims for about 1.8 by mass in the diluted bitumen
leaving the first stage [17].

**ASSUMED for the reference case:**

- Kearl runs at 1.6 kg of solvent per kg of bitumen in the froth, and all of it
  is supplied from solvent storage. Bitumen in the froth is what is delivered plus
  what is flared or wasted: 1,002.0 + 49.2 = 1,051.2 kg.
- Solvent is 10 wt% of the tailings that enter solvent recovery. No plant value
  was found. Bench tests with pentane left 0.3 to 2.9 wt% in the tailings [18],
  but there most of the asphaltenes were first removed as a separate stream.
- All solvent reported as flared or wasted leaves with the treated tailings.
- Burned solvent is recovered first and then taken as fuel.

| Reference case | kg per m³ of bitumen |
| --- | ---: |
| **Solvent supplied to froth treatment (circulation)** | **1,682.0** (2.67 m³) |
| *to solvent recovery from diluted bitumen* | *1,598.6* |
| *to solvent recovery from tailings* | *83.3* |
| Recovered from diluted bitumen | 1,598.5 |
| Recovered from tailings | 82.4 |
| Taken from recovered solvent as fuel | −0.2 |
| **Returned to froth treatment** | **1,680.7** |
| Make-up | 1.25 |
| **Returned plus make-up** | **1,682.0** |

| Recovery, reference case | Share |
| --- | ---: |
| **Whole circuit: returned, divided by supplied** | **99.93%** |
| From diluted bitumen (0.11 kg stays in the product) | 99.99% |
| From tailings (0.93 kg lost) | 98.9% |

The losses are reported, the circulation is not. The recovery therefore follows
from the ratio chosen:

| Case | Ratio, kg/kg | Circulation, kg | Circulation, m³ | Whole-circuit recovery |
| --- | ---: | ---: | ---: | ---: |
| Low: 1.4 by volume | 0.88 | 925 | 1.47 | 99.86% |
| **Reference: 1.6 by weight** | **1.60** | **1,682** | **2.67** | **99.93%** |
| High: 2.2 by weight | 2.20 | 2,313 | 3.67 | 99.95% |

- **The tailings split is the weakest number.** At 2.9 wt% solvent the tailings
  carry 22 kg and recovery there is 95.8%. At 20 wt% they carry 188 kg and it is
  99.5%. The whole-circuit recovery does not change.
- **Circulation does not affect balance 3.** The circuit is inside boundary A,
  and only make-up and losses cross it. It does set the size of the plant and much
  of its heat demand.
- Solvent that goes round between the two settling stages is not counted.
- Where the 1.48 litres really goes (tailings, flare or vents) is **OPEN**, as
  is Kearl's solvent. Imperial's patents name pentanes [15], which fits the
  assumed density of 630 kg/m³.

## Pipeline diluent

All flows are from [1, p. 31], under "Synthetic Crude
Oil":

| 2025 | m³ | Litres per m³ of bitumen |
| --- | ---: | ---: |
| Received | 6,459,663.1 | 392.157 |
| Drawn from stock (18,032.5 at the start, 11,687.4 at the end) | 6,345.1 | 0.385 |
| **Available** | **6,466,008.2** | **392.542** |
| Delivered in dilbit | 6,460,548.1 | 392.211 |
| Burned as fuel | 5,459.8 | 0.331 |
| **Used** | **6,466,007.9** | **392.542** |

The two sides agree to 0.3 m³, which is rounding in the report. Losses,
metering differences and inventory adjustments are reported as zero. Three
points follow:

- Deliveries exceed receipts by 885 m³. That is stock drawdown less fuel, not
  diluent made on site.
- **A steady-state model should buy 0.3925 m³ of diluent**: 0.3922 delivered
  plus 0.0003 burned, with no stock change.
- Fuel and stock vary by year. Fuel was 10,667 m³ in 2023 and 5,702 in 2024.
  Stock rose by 127 m³ in 2023 and fell by 2,907 in 2024 [1].

Apart from this fuel, all diluent leaves with the product. Boundary A recovers
none. A model that ends at dry bitumen after diluent return would need a
diluent recovery unit and its energy.

## Water balance per m³ of bitumen

The operator publishes an estimated balance for 2025 [2, p. 28].

| Flow | Million m³ | m³ per m³ |
| --- | ---: | ---: |
| Athabasca River withdrawal | 4.4 | 0.27 |
| Groundwater to tailings | 4.7 | 0.29 |
| Net rain and snow to tailings | 15.3 | 0.93 |
| Water in the ore | 6.6 | 0.40 |
| **Water entering the site** | **31.0** | **1.88** |
| Utilities to extraction | 159.7 | 9.70 |
| *of which recycled* | *155.2* | *9.42* |
| *of which river water* | *4.5* | *0.27* |
| Extraction to tailings | 166.3 | 10.10 |
| Tailings back to the recycle pond | 164.4 | 9.98 |
| **Stored in tailings** | **21.9** | **1.33** |

**Residual: 31.0 − 21.9 = 9.1 million m³, or 0.55 m³ per m³. That is 29% of the
water entering and about 5% of the water circulating.** Checking each part of
the operator's balance shows where it arises:

| Part of the site | In | Out or stored | In minus out, million m³ | kg per m³ |
| --- | --- | --- | ---: | ---: |
| River intake | 4.4 withdrawn | 4.5 to utilities, 1.0 to recycle pond | −1.1 | −67 |
| Utilities | 4.5 + 155.2 | 159.7 | 0.0 | 0 |
| Extraction | 159.7 + 6.6 | 166.3 | 0.0 | 0 |
| Tailings | 166.3 + 4.7 + 15.3 | 164.4 returned, 21.9 stored | 0.0 | 0 |
| Recycle pond | 164.4 + 1.0 | 155.2 | +10.2 | +619 |
| **Whole site** | | | **+9.1** | **+552** |

So two flows are unresolved: 10.2 million m³ that reach the recycle pond with no
stated use, and 1.1 million m³ of river water used beyond the withdrawal. They
partly cancel, so the net figure understates the gap. The report explains
neither. Pond stock changes and other water users are possible causes, so both
are **OPEN**. The reference balance closes the net 552 kg by assumption R1. That
is a modelling choice and does not explain the discrepancy.

The zero for tailings is not a check, because storage is found by difference.
For the same reason, an error in rain, snow or groundwater would change the
stored water and not the residual.

"Stored in tailings" is itself a difference in the report. It is mostly not
free water on the ponds, which fell from 21.1 to 19.0 million m³ between the
two yearly surveys.

**The regulator's data differ.** Its 2025 workbook [9] gives, per m³:

| | Regulator [9] | Operator [2] |
| --- | ---: | ---: |
| River | 0.26 | 0.27 |
| Groundwater | 0.29 | 0.29 |
| Surface runoff | 0.43 | 0.93 (net rain and snow) |
| **Make-up, total** | **0.98** | **1.48** |
| Recycled | 7.94 | 9.42 |

River and groundwater agree. Runoff and recycle do not, probably because the
definitions differ. Use **0.98 m³** as reported make-up. River withdrawal also
varies: the same workbook shows 23.7 million m³ in 2023, 9.1 in 2024 and 4.4
in 2025. A single year is not a typical value.

## Energy per m³ of bitumen

| Item, 2025 | Amount | GJ | Source |
| --- | ---: | ---: | --- |
| Natural gas burned | 66.9 m³ | 2.49 | [1, p. 32] |
| Natural gas flared or wasted | 1.2 m³ | 0.04 | [1, p. 32] |
| Pipeline diluent burned | 0.33 L | 0.01 | [1, p. 31] |
| Froth solvent burned | 0.34 L | 0.01 | [1, p. 32] |
| Electricity used | 98.3 kWh | 0.35 | [1, p. 30] |
| *of which purchased* | *65.9 kWh* | *0.24* | [1, p. 30] |
| *of which generated on site* | *32.4 kWh* | *0.12* | [1, p. 30] |
| Electricity exported | 0 | 0 | [1, p. 30] |
| Mine fleet fuel | not reported | about 0.38 | Estimate below |

- Gas is converted at 37.3 MJ/m³, an approximate general value [10], taken
  here as a higher heating value (**ASSUMED**). Both liquid fuels use
  35.17 GJ/m³, which [10] gives for pentanes plus and for naphtha. That fits
  the reading of the diluent as a light stream.
- Gas used for on-site power is already in the gas row. Do not count it twice.
- **Fleet fuel** is estimated from 26.4 kg of CO₂ (2024, next section), with
  diesel at 86.5 wt% carbon, 840 kg/m³ (both **ASSUMED**) and 38.68 GJ/m³
  [10].
- **Heat check.** At 85% efficiency (**ASSUMED**) the burned gas could warm the
  9.7 m³ of process water by about 52 °C. Power generation and froth treatment
  also need heat, so the real rise is lower. Process temperatures are
  **OPEN**.
- **Steam-to-oil ratio does not apply** to boundary A.

**Cogeneration is a site choice.** Fort Hills, another mine that reports no SCO
production, used 81.1 m³ of gas in 2025, made 145 kWh and exported 54 kWh, all
per m³ of delivered bitumen [1, pp. 24–26]. Model Kearl with no export and keep
export as a variant.

## Emissions per m³ of bitumen

Reported for Kearl in **2024**, the latest year in the federal files [3, 4],
and divided by 2024 deliveries of 16,580,128 m³.

| Source category | CO₂, kg | CH₄, kg | CO₂e, kg |
| --- | ---: | ---: | ---: |
| Stationary combustion | 150.0 | 0.003 | 150.3 |
| On-site transport | 26.4 | 0.001 | 26.7 |
| Flaring | 2.4 | 0.009 | 2.7 |
| Fugitive | 2.0 | 0.038 | 3.0 |
| Other | 0.0 | 0.000 | 0.1 |
| **Total** | **180.8** | **0.051** | **182.8** |

The CO₂e values are those in the files, which weight CH₄ by 28 and N₂O by 265.
The total for 2023 is 195.9 kg. Emissions from making purchased electricity
have no category in the files and must come from a linked dataset. The files
list CO₂ from biomass separately and leave it out of the total.

- **Tailings pond CH₄ alone is OPEN.** The files give one fugitive figure and
  do not split ponds from mine faces or other leaks. The method recorded for
  2024 is emission factors, not measurement.
- **Reported CH₄ may be low.** Aircraft measurements in 2013 found hourly CH₄
  from five other oil sands facilities 48 ± 8% above the rate derived from
  federal reports. Kearl was not one of the five [11]. No correction is
  applied here.
- **Fuel and CO₂ do not match fully.** The 67.8 m³ of gas burned in 2024 would
  give 126 kg of CO₂ if it were pure methane, against 150 kg reported for
  stationary combustion. Heavier gas components and the liquid fuels explain
  part of the 24 kg. The rest is **OPEN**.
- Volatile organics, sulphur compounds, dust, land use and seepage are
  **not assessed**.

## Follow-up boundaries

Only the starting points are given here.

**B. In situ (SAGD).** The commercial SAGD schemes in Alberta injected
218.7 million m³ of steam, as reported, for 82.7 million m³ of bitumen in 2025.
That is a **steam-to-oil ratio of 2.64**, calculated from daily rates in [12].
Nonsaline water use for all in situ operations was 0.14 barrels per barrel of
oil equivalent [13]. Choose one scheme, then source its gas, power, water
treatment, diluent and CH₄. There is no ore and no tailings pond, so nothing
from the mass or water balance above can be reused.

**C. Upgrading.** Horizon processed 18.40 million m³ of bitumen in 2025. Per m³
it reports 0.892 m³ of SCO, 209 kg of coke, 40.6 kg of sulphur and 43.7 m³ of
purchased gas to further processing [1, pp. 10–13]. That gas is probably
hydrogen feed (**ASSUMED**). Hydrogen demand, SCO density and sulphur, and
the split of fuel between mine and upgrader are **OPEN**. The feed must be
stated as dry bitumen, after any diluent is removed. Bitumen treated with
paraffinic solvent has lost asphaltenes, so coke yields from another feed do
not transfer.

## Links to the library

| Entry | Use |
| --- | --- |
| `utility-steam-ng-boiler` | Heat for process water. Kearl also generates power on site, which this entry would not cover |
| `delayed-coking-1`, `hydrogen-1`, `sulfur-recovery-1` | Boundary C only. The coking entry models refinery vacuum residue, not bitumen |
| `bitumen-supply` in `lci/open/fuels-supply.yaml` | Stands for road bitumen through a fuel oil proxy. **Do not replace it with this product**: mined bitumen in dilbit is a crude feedstock |
| Pipeline diluent, paraffinic froth solvent | No suitable entry identified |

The briefs on [visbreaking](1630-visbreaking.md),
[solvent deasphalting](1631-solvent-deasphalting.md) and
[residue hydroprocessing](1632-residue-hydroprocessing.md) are relevant to
boundary C.

## What a Tier 1 entry still needs

1. Plant data for the solvent circuit, to replace the patent ratio and the
   assumed 10 wt% in tailings: froth composition, solvent identity,
   solvent-to-bitumen ratio and temperatures.
2. Slurry and separation temperatures, to replace the heat check with a heat
   balance.
3. The two unresolved water flows (10.2 and 1.1 million m³, net 552 kg per m³
   of bitumen), to confirm or replace R1, and one definition of runoff and
   recycle.
4. Composition of the material reported as flared or wasted bitumen.
5. Fleet fuel and overburden tonnage.
6. Tailings pond CH₄ separate from other fugitive emissions, and the solvent
   share that reaches the ponds.
7. Measured density of the delivered bitumen, and the diluent composition.
8. The source of the purchased electricity, and the missing stationary fuel.
9. Flocculant and other chemical use in extraction and tailings treatment.

## Source register

All sources were accessed on 28 December 2026. Facts are restated in our own
form. No table or figure is copied. Sources 1, 2, 9 and 10 were read again on
29 December 2026, and sources 14 to 18 were first read on that day.

| No. | Source | Read | Access and reuse |
| --- | --- | --- | --- |
| 1 | Alberta Energy Regulator (AER), ST39 mineable oil sands plant statistics: [2023](https://static.aer.ca/prd/documents/sts/ST39-2023.pdf), [2024](https://static.aer.ca/prd/documents/sts/ST39-2024.pdf), [2025](https://static.aer.ca/prd/documents/sts/ST39-2025.pdf) | Kearl and Fort Hills, all years. Horizon, 2025. Page numbers are for 2025 | AER copyright. Free [non-commercial reproduction](https://www.aer.ca/copyright-disclaimer) with the source named; commercial redistribution needs permission. Operator-reported. |
| 2 | Imperial, [Kearl annual tailings management report 2025](https://static.aer.ca/prd/documents/data/tailings/Imperial-Kearl-Tailings-Management-Report-2025.pdf) | Pages 27–31 and parts of the text | Operator filing published by the AER. No open licence found. |
| 3 | Environment and Climate Change Canada, [facility emissions by gas, 2004 to present](https://data-donnees.az.ec.gc.ca/api/file?path=%2Fsubstances%2Fmonitor%2Fgreenhouse-gas-reporting-program-ghgrp-facility-greenhouse-gas-ghg-data%2FPDGES-GHGRP-GHGEmissionsGES-2004-Present.csv) | Kearl, facility G10750, 2019–2024 | [Open Government Licence – Canada](https://catalogue.ec.gc.ca/geonetwork/srv/api/records/a8ba14b7-7f23-462a-bdbb-83b0ef629823). Contains information licensed under that licence. |
| 4 | Same programme, [facility emissions by source, 2022 to present](https://data-donnees.az.ec.gc.ca/api/file?path=%2Fsubstances%2Fmonitor%2Fgreenhouse-gas-reporting-program-ghgrp-facility-greenhouse-gas-ghg-data%2FPDGES-GHGRP-GHGEmissionsSourcesGES-2022-Present.csv) | Kearl, 2022–2024 | As source 3 |
| 5 | [Kearl Heavy Dilbit pool specification](https://www.crudemonitor.ca/files/specifications/KDB.pdf), as of 25 November 2026 | In full | Enbridge document, no open licence found. |
| 6 | [US 8,114,274 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8114274) | The density statement on page 7 | US patent. The USPTO describes patent text as typically free of copyright. |
| 7 | AER, [decision 20180716A](https://static.aer.ca/prd/documents/decisions/2018/20180716A.pdf) on the Kearl tailings plan, 2018 | Pages 22 and 44 | As source 1 |
| 8 | AER, [Directive 082](https://static.aer.ca/prd/documents/directives/Directive082.pdf), 2016 | Pages 1–5 | As source 1 |
| 9 | AER, [2025 water use data](https://static.aer.ca/prd/documents/reports/2025WaterUseData.xlsx) | Oil sands mining sheet, Kearl | As source 1 |
| 10 | Canada Energy Regulator, [conversion tables](https://apps.cer-rec.gc.ca/Conversion/conversion-tables.aspx) | Energy contents of natural gas, pentanes plus, naphtha and diesel | [CER terms and conditions](https://www.cer-rec.gc.ca/en/terms-conditions.html), dated 7 July 2022 and read on 29 December 2026. **Not an open licence.** Free non-commercial reproduction if accuracy is checked, title and author are named, and the copy is marked as unofficial and not endorsed; commercial redistribution needs written permission. Only three factors are used, as cited facts. The page calls its factors general information without warranty. |
| 11 | Baray et al., [Atmos. Chem. Phys. 18, 7361 (2018)](https://doi.org/10.5194/acp-18-7361-2018) | Abstract and sections 3.2–3.3, in part | CC BY 4.0 |
| 12 | AER, [ST53 in situ production summary 2025](https://static.aer.ca/prd/documents/sts/ST53/ST53_2025.xls) | Bitumen and steam sheets, rows marked commercial SAGD | As source 1 |
| 13 | AER, [water use performance](https://www.aer.ca/node/68), 2025 highlights | In full | As source 1 |
| 14 | Joint review panel, [decision 2007-013](https://static.aer.ca/prd/documents/decisions/2007/2007-013.pdf) on the Kearl project, 2007 | Sections 10.4 and 10.5 | As source 1 |
| 15 | Imperial Oil Resources, [CA 2738560 C](https://patents.google.com/patent/CA2738560C/en) | Description of the two-stage process, in part | Patent text, no open licence found. Facts only |
| 16 | ExxonMobil Upstream Research, [US 8,252,170 B2](https://patents.google.com/patent/US8252170B2/en) | Description of figures 1 and 2A | As source 6 |
| 17 | Canadian Natural Resources, [US 10,954,448 B2](https://patents.google.com/patent/US10954448B2/en) | Description of the separation and solvent recovery units | As source 6 |
| 18 | [US 8,709,237 B2](https://patents.google.com/patent/US8709237B2/en) | Examples A to C | As source 6 |

**Set aside, no values used.** The
[Suncor mining page](https://www.suncor.com/en-ca/what-we-do/oil-sands/mining)
named in the issue refused access. A 2019 life-cycle report on Kearl, Horizon
and two in situ projects is on a public funder's website, but its pages are
marked confidential and not for citation. The Alberta open data portal, which
holds a study of tailings pond emissions, also refused access. No encyclopedia
or licensed inventory values are used.
