---
stage: design-brief/v1
issue: 1249
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: industrial-gases
family_note: merchant liquid SO2 from sulfur burning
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
# Sulfur dioxide supply: merchant liquid from sulfur burning

**Unreviewed discovery brief for [#1249](https://github.com/ChemE-as-Code/process-library/issues/1249) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Decision: the reference product is liquefied merchant sulfur dioxide, not a gas stream.** Sulfur is burned in dried air. Part of the gas is cooled to −65 °C so that SO₂ condenses. The rest of the gas goes back to a sulfuric acid plant next to it.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data.

**Main results, per tonne of liquid SO₂:**

- **Sulfur:** 500 kg ends up in the liquid (*calculated*).
- **Electricity for liquefaction:** 285 kWh, from a published design for 100 t/d [1]. The library's current estimate assumes 150 kWh.
- **Acid made alongside:** 4.02 t in the reference plant, a real plant's design split [1].
- **SO₂ in the tail gas:** 7.9 kg by balance, a theoretical value. Actual emissions are **OPEN**.
- **Direct fuel:** none in steady operation. Burning sulfur gives more heat than the process needs.
- **Main gap:** the power figure is a design value. No measured plant data were found.

## Which product

| | Liquefied merchant SO₂ | Integrated gas stream |
| --- | --- | --- |
| What is sold | Nearly pure liquid in tanks, rail cars or trucks | Nothing. A gas with nitrogen and oxygen goes to the next unit |
| Who uses it | Plants that buy SO₂, such as [`thionyl-chloride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/thionyl-chloride-1) | The acid, sulfite or pulp plant on the same site |
| Already in the library? | Only as a screening estimate | Yes, as the burner gas inside [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) |
| Decision | **Selected** | **Out of boundary** as a product |

## Route comparison

| Route | How pure SO₂ is obtained | Evidence of use | Decision |
| --- | --- | --- | --- |
| **A. Sulfur in air, partial condensation at −65 °C** | Refrigeration. Uncondensed gas goes to an acid plant | One plant in the DR Congo, on stream since mid-2012, 90 t/d. Site not named [1, pp. 608–609] | **Selected** |
| B. Sulfur in pure oxygen | The gas is almost pure SO₂, so it only needs cooling and compression [2, p. I-10] | Port Neches (Texas) and Timmins (Ontario): about 172,000 t/a together [3, p. 2] | First variant |
| C. Sulfur in air, then absorption in a solvent | Heating the solvent releases pure SO₂ [2, p. I-10] | US practice in 2005 [2, p. I-10]. Scale OPEN | Not selected: no open heat or solvent data |
| D. Oleum and sulfur | SO₃ reacts with sulfur: S + 2 SO₃ → 3 SO₂ | US acid plants in 2005 [2, p. I-10]. Scale OPEN | Not selected: needs oleum on site |
| E. Smelter gas | Absorption, then release with acid or heat | Most Canadian producers in 2005 [2, pp. I-10 to I-11 and VII-2]. Scale OPEN | Leave to the metal briefs |
| F. Spent-acid gas | Furnace gas from acid splitting, then any method above | OPEN | Leave to [#1687](1687-spent-sulfuric-acid-regeneration.md) |

**Why A.** It is the only route here with openly licensed figures for power, cooling, temperature, pressure and gas strength from one source.

**Why B matters.** It has the stronger deployment evidence and no acid co-product, which makes its life cycle assessment simpler. It needs 500 kg of oxygen per tonne of SO₂. At the 0.65 kWh/Nm³ of [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1), which delivers at 30 bar, the oxygen alone takes about 227 kWh/t (*calculated*). Power for condensing, the inert purge and the sulfur vapour removal are **OPEN**. If a reviewer values named sites more than open data, B should become the reference.

**Deployment stays unverified for the selected route.** The paper describes a built plant, but does not name the site, and its authors sold the plant.

## Product and functional unit

**1 t of SO₂ contained in liquid product, delivered at the plant gate.**

| Item | Value | Status |
| --- | --- | --- |
| Purity | At least 99.9 wt% | ASSUMED, to suit `thionyl-chloride-1`. US merchant grades were at least 99.98% [2, p. I-9]. Whether one condensation step reaches either is **OPEN** |
| Delivery state | Liquid, 25 °C, 500 kPa(a) | ASSUMED. SO₂ boils at 392 kPa at 25 °C [4], so it stays liquid |
| Storage | 1,000 t in total [1, Table II], about 11 days of output | Kept at about −10 °C and 1 atm: ASSUMED. SO₂ boils at −10.0 °C at 1 atm [4] |
| Capacity | 90 t/d of SO₂ with 362 t/d of acid as 100% H₂SO₄ | [1, Table II] |
| Operating time | 8,000 h/a, giving 30,000 t/a of SO₂ | ASSUMED, as in `sulfuric-acid-1` |

## Boundary

| Item | Place |
| --- | --- |
| Liquid sulfur at 140 °C | Purchased from [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1) |
| Air drying, sulfur furnace, waste heat boiler | **Inside** |
| Gas washing with 98.5% acid, blower, condenser, refrigeration | **Inside** |
| Liquid storage, loading, vent return | **Inside** |
| Converter and absorbers that take the return gas | **Inside**, as in `sulfuric-acid-1` |
| Sulfuric acid, 98.5% | Leaves as a co-product |
| Boiler feedwater at 105 °C, and the steam made from it | **Inside** the whole-plant balance. Steam leaves as a co-product, counted once |
| Electricity, cooling water, process water | Purchased. Cooling water touches no process stream, so it is left out of the mass balance |
| Transport and use of SO₂ | Outside |

**How it differs from its neighbours:**

| Entry | Its job | Hand-over |
| --- | --- | --- |
| `sulfur-recovery-1` | Makes sulfur from hydrogen sulfide | Its liquid sulfur is our feed |
| [Frasch sulfur, #1533](1533-frasch-sulfur.md) | Mines sulfur | Another possible feed. It ends at the mine gate |
| `sulfuric-acid-1` | Makes only acid | We reuse its converter and absorber model. We add the gas cut, the condenser and storage |
| [Spent acid, #1687](1687-spent-sulfuric-acid-regeneration.md) | Turns spent acid back into acid | Its furnace gas stays inside that plant |

A user must not count the acid made here and also buy the same acid from `sulfuric-acid-1`.

## Process

1. **Dry the air** with strong sulfuric acid. The water ends up in the acid product.
2. **Burn liquid sulfur:** S + O₂ → SO₂. The gas holds 13% SO₂ and 8% O₂ by volume.
3. **Cool the gas** in a boiler that makes steam.
4. **Split the gas.** 38% goes to the SO₂ unit and the rest to the converter.
5. **Wash out traces of SO₃** with 98.5% acid. This also cools the gas.
6. **Condense.** A blower pushes the gas through a cold exchanger to the condenser at −65 °C. We ASSUME 0.3 bar gauge there, [see below](#condenser-pressure). Two refrigerants work in series, ammonia and R23 [1, p. 606].
7. **Return** the remaining gas, with 4% SO₂, to the converter through the exchangers.
8. **Make acid:** SO₂ + ½ O₂ → SO₃, then SO₃ + H₂O → H₂SO₄.

<a id="condenser-pressure"></a>**Which condenser pressure?** Source [1] gives two values, and they belong to different cases:

| Case | Condenser | Capacity | Used here for |
| --- | --- | --- | --- |
| Design study [1, Table I and p. 606] | −65 °C, about 0.3 bar gauge | 100 t/d SO₂, 900 t/d acid | Condenser pressure and electricity |
| Commissioned plant in the DR Congo [1, Table II] | −65 °C, **atmospheric pressure** | 90 t/d SO₂, 362 t/d acid | Product split, conversion and steam |

Our concept therefore combines the split of the commissioned plant with the condenser of the design study. The 0.3 bar gauge is an ASSUMED design value, not a condition of the commissioned plant. The paper gives neither the power use nor the return gas strength of that plant, so both are **OPEN**.

**Why 13%?** The paper asks for 12–13% SO₂ after the furnace. For the converter it asks for an SO₂ to O₂ ratio of 1.15–1.20 and 8–9% O₂ [1, p. 608]. We read the last two as values after the SO₂ has been removed. At the plant's product split, a 13% furnace gas gives a ratio of 1.19 and 8.2% O₂, so it fits. A 12% gas gives 0.97 and 9.3%.

## Balance per tonne of liquid SO₂

**Basis:**

- Atomic masses in g/mol: S 32.065, O 15.9994, H 1.00794, N 14.0067 [6]. So SO₂ is 64.0638 and H₂SO₄ is 98.0785. The amounts below are calculated with these unrounded values.
- Acid: 362 / 90 = 4.0222 t per tonne of SO₂, counted as 100% H₂SO₄ [1, Table II].
- 99.7% of the SO₂ entering the converter becomes acid [1, Table II]. The other 0.3% is taken to leave in the tail gas (ASSUMED).
- Steam: 26.3 t/h × 24 h/d / 90 t/d = 7.013 t per tonne of SO₂ [1, Table II]. All of it is exported, and the feedwater has the same mass (ASSUMED). Blowdown and steam used inside the plant, for example to deaerate the feedwater, are **OPEN**.
- All sulfur burns to SO₂. Dry air is 20.95% O₂, and the rest is counted as N₂ (ASSUMED).
- Air at 25 °C and 60% humidity (ASSUMED) brings 0.0191 mol of water per mol of dry air [4].
- No SO₂ is lost from storage: displaced vapour returns to the process (ASSUMED).

```text
SO2 as liquid      1000 / 64.0638                = 15.609 kmol
Acid               4022.2 / 98.0785              = 41.010 kmol
SO2 to converter   41.010 / 0.997                = 41.134 kmol
Sulfur burned      15.609 + 41.134               = 56.743 kmol = 1819.5 kg
Dry air            56.743 / 0.13                 = 436.49 kmol
```

### Whole plant

| kg per tonne of liquid SO₂ | In | Out |
| --- | ---: | ---: |
| Sulfur | 1,819.5 | |
| Oxygen in air | 2,926.1 | |
| Nitrogen in air | 9,665.8 | |
| Moisture in air, removed in drying | 150.4 | |
| Process water, *by difference* | 649.6 | |
| **Liquid SO₂** | | **1,000.0** |
| Sulfuric acid, as 100% H₂SO₄ | | 4,022.2 |
| Water in the 98.5% acid | | 61.3 |
| Tail gas: nitrogen | | 9,665.8 |
| Tail gas: oxygen, *by difference* | | 454.2 |
| Tail gas: SO₂ not converted, *theoretical* | | 7.9 |
| **Subtotal, process streams** | **15,211.4** | **15,211.4** |
| Boiler feedwater | 7,013.3 | |
| Steam exported, 25 bar gauge and 250 °C | | 7,013.3 |
| **Total, whole plant** | **22,224.7** | **22,224.7** |

The boiler water never mixes with the process streams. It adds 784.8 kg of hydrogen and 6,228.6 kg of oxygen to each side. The element check below covers the process streams only.

| Element in process streams, kg | In | Out | Residual |
| --- | ---: | ---: | ---: |
| Sulfur | 1,819.47 | 1,819.47 | 0.00 |
| Oxygen | 3,636.62 | 3,636.62 | 0.00 |
| Hydrogen | 89.53 | 89.53 | 0.00 |
| Nitrogen | 9,665.79 | 9,665.79 | 0.00 |

**The total residual is 0.0 kg.** This shows that the arithmetic is consistent. It does not test the assumptions, because process water and oxygen close by difference and the feedwater is set equal to the steam.

### SO₂ unit only

Condensing from 13% to 4% SO₂ takes (0.13 − 0.04) / (1 − 0.04) = 0.09375 mol per mol of gas. So 166.5 kmol of gas is needed, and **72% of its SO₂** becomes liquid.

| kg per tonne of liquid SO₂ | Gas in | Liquid out | Gas returned |
| --- | ---: | ---: | ---: |
| SO₂ | 1,386.7 | 1,000.0 | 386.7 |
| Oxygen | 423.6 | – | 423.6 |
| Nitrogen | 3,687.1 | – | 3,687.1 |
| **Total** | **5,497.3** | **1,000.0** | **4,497.3** |

The residual is 0.0 kg. Rounded lines may differ from the totals by 0.1 kg. The liquid is treated as pure SO₂. Dissolved gases, traces of SO₃ and the acid they form are **OPEN**.

### Checks

- **Sulfur use.** The plant can also make 500 t/d of acid and no SO₂ [1, Table II]. That needs 164.0 t/d of sulfur, against 163.8 t/d with SO₂ production (*calculated*). The furnace load is therefore the same, and **each tonne of liquid SO₂ replaces 1.53 t of acid**.
- **Condenser.** Pure SO₂ has a vapour pressure of 3.95 kPa at −65 °C [4]. At the ASSUMED 0.3 bar gauge this leaves at least 3.0% SO₂ in the gas. At atmospheric pressure (101.3 kPa), as in the commissioned plant, it leaves at least 3.9%. The 4% used by the paper is therefore possible in both cases, but with almost no margin at atmospheric pressure.

## Heat

Heats of formation come from [5]: burning sulfur gives 296.8 MJ/kmol, or 9.26 MJ per kg of sulfur. Oxidising SO₂ to SO₃ gives 98.9 MJ/kmol.

| Per tonne of liquid SO₂, whole plant | GJ | Status |
| --- | ---: | --- |
| Burning 1,819 kg of sulfur | 16.8 | *Calculated* |
| of which for the sulfur in the liquid SO₂ | 4.6 | *Calculated* |
| Oxidising 41.0 kmol of SO₂ | 4.1 | *Calculated* |
| **Steam exported, 7.0 t** | **17.1** | *Calculated* from 26.3 t/h at 25 bar gauge and 250 °C [1, Table II]. Feedwater at 105 °C and full export are ASSUMED |

- **The steam is credited once, for the whole plant.** How to share it between SO₂ and acid is **OPEN**.
- **Liquid SO₂ costs some steam.** The plant makes 28.4 t/h of steam with acid only, and 26.3 t/h with SO₂. That is 0.56 t, or 1.4 GJ, less per tonne of SO₂. The oxidation heat no longer released is 1.5 GJ, so the two agree.
- **No heat demand remains**, so no fuel and no fuel CO₂ are counted in steady operation. Start-up fuel is **OPEN**. Carbon in the sulfur would give a little CO₂; its amount is **OPEN**.
- **Furnace temperature:** about 1,160 °C with air at 25 °C and no heat loss (*calculated*, [5]).

## Utilities

The figures come from a design for **100 t/d of SO₂ and 900 t/d of acid**, with 10–12% SO₂ in the furnace gas [1, Table I and p. 607]. They are not data from the commissioned plant, whose condenser runs at atmospheric pressure [1, Table II]. We ASSUME that they hold for our concept at 90 t/d, 13% and 0.3 bar gauge. A stronger gas needs less gas flow, so this is probably slightly high. They describe continuous running at 24 h/d; the 8,000 h/a only sets the yearly output.

| SO₂ unit, per tonne of liquid SO₂ | −65 °C, 0.3 bar gauge | −45 °C, 3.2 bar gauge |
| --- | ---: | ---: |
| Refrigeration compressors | 246 kWh | 147 kWh |
| Gas blower or compressor | 38 kWh | 468 kWh |
| **Electricity** | **285 kWh** | **615 kWh** |
| Heat to cooling water | 477 kWh | 820 kWh |

All are *calculated* from the printed kW and kcal/h values, divided by 4.167 t/h. Rounded lines may differ from the total by 1 kWh.

The colder option saves more than half of the power, because the gas needs almost no compression.

**Not included:** power and cooling for the furnace and acid plant. The paper does not give them. `sulfuric-acid-1` assumes 54.5 kWh per tonne of 98.5% acid. For 4.08 t of acid that would be about 223 kWh, but its gas flow differs. Cooling water flow, water treatment and refrigerant losses are **OPEN**.

## What changes the result

| Furnace gas | SO₂ recovered in the condenser | Gas to the SO₂ unit | Share of the furnace gas |
| --- | ---: | ---: | ---: |
| 10% SO₂ | 63% | 249.8 kmol | 44% |
| 12% SO₂ | 69% | 187.3 kmol | 40% |
| **13% SO₂** | **72%** | **166.5 kmol** | **38%** |

Per tonne of liquid SO₂, with 4% SO₂ in the return gas. A weaker gas means more gas to blow and cool. The effect on power has not been calculated.

## Emissions and hazards

| Release | Per tonne of liquid SO₂ | Status |
| --- | ---: | --- |
| SO₂ in tail gas, actual | **OPEN** | No measured or permitted value was found. Source [1] gives none |
| SO₂ not converted, theoretical | 7.9 kg | *Calculated*: 0.3% of the SO₂ entering the converter, from the stated 99.7% conversion [1, Table II]. This is 1.97 kg per tonne of acid. It closes the balance and is **not an emission factor** |
| Acid mist, nitrogen oxides | **OPEN** | The paper warns that very strong furnace gas can raise nitrogen oxides [1, p. 605] |
| Storage and loading losses | **OPEN** | Set to zero in the balance |
| Scrubber reagent | **OPEN** | No tail gas or emergency scrubber is described |
| R23 refrigerant leaks | **OPEN** | R23 is a strong greenhouse gas, so even small leaks may matter |

These numbers do not show that any emission level is permitted, typical or safe.

**Hazards are not assessed.** The main one is a leak of toxic SO₂ from a store of up to 1,000 t. A later study must also cover ammonia leaks, freezing at −75.5 °C [1, p. 606], corrosion by moist SO₂ and loss of refrigeration.

## Comparison with the existing estimate

`sulfur-dioxide-liquid-from-sulfur-burning` in `lci/open/chemicals-feeds-w7.yaml` is a screening estimate. This brief does not change it.

| Per kg of SO₂ | Existing estimate | This brief |
| --- | ---: | ---: |
| Sulfur | 0.500 kg | 0.500 kg in the liquid |
| Electricity | 0.15 kWh, ASSUMED | 0.285 kWh for the SO₂ unit alone |

**Suggested follow-up:** replace the assumed 0.15 kWh with the value from [1], after review and in a separate change.

## Decision and next steps

**Keep P3.** Product, boundary and a first balance are ready for a concept model. The next deliverable is a block flow diagram of route A with the streams above.

Before a process folder is started, obtain in this order:

1. A reviewer's choice between route A (open data) and route B (named sites).
2. Measured power, sulfur use and output from one plant.
3. Purity of the condensed liquid: dissolved gases, water and SO₃.
4. A rule for sharing sulfur, steam and power between SO₂ and acid.
5. Storage temperature and pressure, vent handling and emergency scrubbing.
6. Refrigerant charge and yearly loss.
7. Measured SO₂ in the tail gas, and any scrubber behind the acid plant.
8. For route B: power, cooling, inert purge and removal of sulfur vapour.

## Source register

All sources were read on 30 December 2026. Facts are restated in our own words and units; no text, table or figure is copied.

1. M. Verri and A. Baldelli (Desmet Ballestra), [*Integrated production of liquid sulphur dioxide and sulphuric acid via a low-temperature cryogenic process*](https://www.saimm.co.za/Journal/v113n08p605.pdf), Journal of the Southern African Institute of Mining and Metallurgy 113 (2013) 605–609. [CC BY 4.0 on its SciELO page](https://www.scielo.org.za/j/jsaimm/a/tkcrwbKkpLR6QCVKdr5Ds6H/?lang=en); the PDF itself prints a copyright line of the institute. Changes: converted to values per tonne. The authors work for the plant's supplier.
2. US International Trade Commission, [*Liquid Sulfur Dioxide from Canada*](https://www.usitc.gov/publications/701_731/pub3826.pdf), Publication 3826, 2005. US government work. It describes the industry of 2005, and some of its text rests on company statements and an encyclopedia. Used for route descriptions and the purity grade.
3. US Environmental Protection Agency, [*Sulfur Dioxide Supply Chain Profile*](https://www.epa.gov/system/files/documents/2023-03/Sulfur%20Dioxide%20Supply%20Chain%20Profile.pdf), EPA 817-F-22-051, December 2022. US government work. The capacity is the operator's own figure. The operator, INEOS Calabrian, has since been [sold to Ecovyst](https://www.ineos.com/news/shared-news/ineos-enterprises-completes-sale-of-ineos-calabrian-to-ecovyst/) (company news, used only for this fact).
4. I. Bell and contributors, [CoolProp](https://github.com/CoolProp/CoolProp): vapour pressures of SO₂ and water, and steam enthalpies. MIT licence.
5. [Cantera](https://cantera.org), file `nasa_gas.yaml`: gas enthalpies from NASA polynomials. BSD 3-clause licence. Heat of liquid sulfur at 140 °C: about 5 MJ/kmol above solid sulfur at 25 °C, ASSUMED, used only for the furnace temperature.
6. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) version 1.5.2, file [`chemicals/elements.py`](https://github.com/CalebBell/chemicals/blob/v1.5.2/chemicals/elements.py): atomic masses of H, N, O and S, used exactly as given there. [MIT licence](https://pypi.org/project/chemicals/1.5.2/).

**Could not be read:** the European reference document on non-ferrous metals, because its site returned an outage page, and a Boliden product sheet on smelter SO₂ (not found at its address). European smelter production is therefore **OPEN**.

**Classification only, not opened:** *Sulfur Dioxide* and *Sulfur* in Ullmann's Encyclopedia. Scope notes come from the issue comments.
