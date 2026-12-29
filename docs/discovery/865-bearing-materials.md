# Bearing materials: steel-backed CuSn10Bi3 bushes

**Unreviewed discovery brief for [#865](https://github.com/ChemE-as-Code/process-library/issues/865) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model wrapped plain-bearing bushes with a lead-free CuSn10Bi3 lining, sintered from powder onto steel strip.** The next step is one block flow diagram, from metal ingots and steel coil to packed bushes.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data. Everything is per tonne of finished bushes unless stated otherwise.

**Main results:**

- **Fresh metal: 1,202 kg** (*calculated*), as 936 kg of steel strip and 266 kg of copper, tin and bismuth. The yield is 83%.
- **The losses behind that yield are all ASSUMED.** No source read gives a scrap rate.
- **Electricity: roughly 6 to 9 MWh** (*calculated*). This scales the published use of one Indian manufacturer in 2000/01 [1]. It is a whole-company average, not a measurement of this bush.
- **The feeds already have open library datasets.** Bronze powder, strip sintering and bush making do not.

## Route choice

| Route | Scale found | Decision |
| --- | --- | --- |
| **Bronze powder sintered on steel strip** | Bimetal Bearings Ltd, India, 2001: installed for 1,200 t/a of alloy powder, 4.5 million ft/a of strip (1,370 km, *calculated*) and 28.1 million bearings, bushings and washers per year; 15.6 million pieces made that year [1, p. 27] | **Selected** |
| Molten bronze cast on steel strip | An established practice by 1940, followed by milling and rolling [2]. Capacity **OPEN** | Variant for the same bush |
| Aluminium-tin alloy bonded to steel | The same Indian company had taken up the technology by 2001 [1, p. 11]. Capacity **OPEN** | Separate alloy family |
| Tin or lead white metal cast on a shell | A Sulzer workshop in Southampton pours bearings to order, up to 1,450 mm in diameter [3]. Annual tonnage **OPEN** | Custom work, a poor basis for a bulk case |
| Solid continuously cast bronze | Contibronzes states 3,000 t/a, covering bars, bushings and squares [4] | Foundry and machining case |
| Porous, oil-filled sintered bearings | Porite states a record of 8 billion pieces per year [5] | Leave to powder metallurgy (#1220) |
| Steel with bronze and a PTFE or acetal layer | Sold commercially [6]. Capacity **OPEN** | Later variant that could reuse the strip line |

The scale figures for [1], [3], [4] and [5] are the companies' own statements. The figures in [1] cover several products, and the report does not split its strip or finished pieces by alloy or route.

**Why the sintered route:**

- It is the only route here with scale, material use and energy published by one manufacturer.
- Patents give the layer thickness, temperature and step order [7, 8, 9, 10].
- The bush is a standard series product, so one tonne means something. White-metal bearings vary too much in size.

**Rolling bearings are outside this brief.** Balls, rings and cages are a steel and heat-treatment case.

## Product and basis

| Item | Value | Status |
| --- | --- | --- |
| Lining alloy | CuSn10Bi3: 87% Cu, 10% Sn, 3% Bi by mass | Nominal grade [11]; copper by difference. Phosphorus and impurities are ignored |
| Market evidence | A supplier lists CuSn10Bi3 with CuSn8Ni1 as lead-free bimetal bearing alloys | [6] |
| Backing | Low-carbon steel, SAE 1010 type | Used in [7] and in a CuSn10Bi7 study [12] |
| Bush | 40 mm bore, 44 mm outside diameter, 40 mm long | **ASSUMED** |
| Wall | 1.6 mm steel and 0.4 mm lining | **ASSUMED**; one maker offers 0.8–2.0 mm steel and 0.25–0.50 mm lining [13] |
| Density | Steel 7.85, lining 8.70 g/cm³ | **ASSUMED**, near full density |
| Mass per bush | **84.6 g**: 66.9 g steel and 17.7 g lining | *Calculated*, without holes, grooves or chamfers |
| Functional unit | **1 t of finished, uncoated, packed bushes = 11,822 pieces** | *Calculated* |
| Plant size | 10 million bushes per year, about 846 t/a | **ASSUMED**; about a third of the pieces installed at [1] |

CuSn10Bi3 was developed to replace the leaded bronze CuSn10Pb10. It suits poorly lubricated or fast connecting-rod and transmission bushings [11].

## Boundary

| | Included or excluded |
| --- | --- |
| Start | Copper cathode, tin and bismuth ingot, and cold-rolled steel strip at receipt |
| Inside | Alloy melting and atomising; powder drying and screening; strip cleaning; powder spreading; first sintering; rolling; second sintering; finish rolling; slitting and blanking; wrapping; sizing and boring; washing; inspection; oiling and packing |
| Returns | Off-size powder and cleaned boring swarf to the alloy furnace |
| End | Packed bushes at the factory gate |
| Leaving | Mixed steel-bronze scrap, dross, metal dust, dirty swarf, furnace off-gas, wash water and spent oil |
| Outside | Primary metals and steel, bush housings, assembly into machines, use and end of life |

Overlay plating is excluded. It would add a wet chemical line, and this bush is sold on its sintered lining.

Powder making is inside because [1] runs it as part of the same business. If #1220 later models bronze powder, the case can start at bought powder without changing the strip line.

## Process conditions

| Step | Published information | Applies to this alloy? |
| --- | --- | --- |
| Atomising | A melt of a Cu-Sn-Bi alloy was atomised to powder with 10.18% Sn, 3.25% Bi and 0.09% O; apparent density 5.65 g/cm³ [8] | **Yes**, very close |
| Spreading | A loose layer of 0.51–1.78 mm gives a dense lining of 0.25–0.89 mm [7] | Leaded alloys |
| Sintering temperature | 805 °C [8]; 800–900 °C for CuSn10Bi7 [12] | **Yes** for [8], which adds hard particles to the powder; near for [12] |
| Sintering time | 3–5 min [7]; 10–12 min at 802 °C [9] | Leaded alloys. **OPEN** for this one |
| Furnace gas | Hydrogen [2], or burnt natural gas with about 12% H2, 10% CO and 5% CO2 in nitrogen [7] | Leaded alloys. Flow **OPEN** |
| Rolling and second sintering | Sinter, roll, then sinter again to more than 99% of full density [10] | **Yes** |

The assumed lining fits these data. It needs about 0.48 mm of dense layer on the flat strip, or about 0.73 mm of loose powder at 5.65 g/cm³ (*calculated*).

## Mass balance per tonne

### Assumptions

| Loss or return | Value | Status |
| --- | --- | --- |
| Rejected finished bushes | 2% of bushes made | **ASSUMED** |
| Facing and chamfering | 2% of the wrapped blank after boring | **ASSUMED** |
| Boring allowance | 0.10 mm on a 0.40 mm finished lining | **ASSUMED** |
| Edge trim, coil ends and blanking | 12% of the sintered strip | **ASSUMED** |
| Powder lost as dust | 1% | **ASSUMED** |
| Metal lost in dross | 1% of the melt | **ASSUMED** |
| Boring swarf returned to the melt | 90% | **ASSUMED**; needs separate collection and oil removal |
| Oxygen in the powder | 0.09%, all removed by hydrogen | Assay from [8]; full removal **ASSUMED** |

Boring removes lining only, so its swarf can be remelted. All other scrap carries steel and bronze together. It is sold and gets no credit here.

### Solids, worked back from the product

| Stream (kg) | Bronze | Steel | Total |
| --- | ---: | ---: | ---: |
| **Finished bushes** | **208.9** | **791.1** | **1,000.0** |
| + rejected bushes | 4.3 | 16.1 | 20.4 |
| + facing and chamfering | 4.3 | 16.5 | 20.8 |
| + boring swarf | 54.4 | 0 | 54.4 |
| + trim, ends and blanking | 37.1 | 112.3 | 149.4 |
| **Sintered strip** | **308.9** | **936.1** | **1,245.0** |
| + powder dust | 3.1 | 0 | 3.1 |
| + dross, as metal | 3.2 | 0 | 3.2 |
| − swarf returned | 48.9 | 0 | 48.9 |
| **Fresh metal** | **266.3** | **936.1** | **1,202.3** |

The fresh bronze is **231.6 kg of copper, 26.6 kg of tin and 8.0 kg of bismuth**.

### Hydrogen reaction

The powder carries 0.28 kg of oxygen into the furnace. Removing it takes 0.035 kg or **0.39 Nm³ of hydrogen** and forms 0.32 kg of water (*calculated*). This is only the chemical minimum. The furnace gas supply will be far larger and is **OPEN**.

### Closure

| In (kg) | | Out (kg) | |
| --- | ---: | --- | ---: |
| Steel strip | 936.09 | Finished bushes | 1,000.00 |
| Copper, tin and bismuth | 266.25 | Mixed steel-bronze scrap | 190.63 |
| Oxygen picked up in atomising | 0.28 | Swarf not returned | 5.44 |
| Hydrogen reacted | 0.04 | Powder dust | 3.12 |
| | | Dross, as metal | 3.15 |
| | | Water from the furnace | 0.32 |
| **Total** | **1,202.66** | **Total** | **1,202.66** |

- **Total residual: 0.00 kg.**
- **Steel residual: 0.00 kg.** 936.09 in; 791.14 in product and 144.95 in scrap out.
- **Copper residual: 0.00 kg.** 231.64 in; 181.71 in product and 49.93 in scrap, swarf, dust and dross out.

The closure proves the arithmetic only. It does not test the assumed losses. Unreacted furnace gas, wash water, oil and packaging are left out.

### What moves the result

| Change one assumption | Fresh bronze (kg) | Steel (kg) | Total (kg) |
| --- | ---: | ---: | ---: |
| Base case | 266 | 936 | 1,202 |
| Trim and blanking 6% | 246 | 876 | 1,123 |
| Trim and blanking 25% | 321 | 1,098 | 1,419 |
| Boring allowance 0.05 mm | 259 | 936 | 1,195 |
| Boring allowance 0.20 mm | 280 | 936 | 1,216 |
| No swarf returned | 315 | 936 | 1,251 |
| Rejects 5% | 275 | 966 | 1,240 |

**Blanking loss is the number to get first.** Swarf return matters next, mostly because it saves tin and copper.

## Energy

The 2000/01 report of Bimetal Bearings gives electricity per unit made [1, p. 10]:

| Product | 2000/01 | 1999/2000 |
| --- | ---: | ---: |
| Bearings, bushings and washers | 0.733 kWh per piece | 0.625 kWh per piece |
| Alloy powder for sale | 1,013 kWh/t | 907 kWh/t |
| Bimetal strip for sale | 1,670 kWh per 1,000 ft | 1,507 kWh per 1,000 ft |

**These figures are consistent with the company's total.** Multiplying each by its output gives 12.29 GWh for 2000/01. The company bought 8.01 GWh and generated 4.48 GWh from diesel, 12.49 GWh in all. The gap is 1.6% (*calculated*). For the year before it is 1.5%. The figure per piece therefore seems to include the powder and strip the company used itself.

There are two ways to apply this to our bush, both *calculated*:

- **By piece:** 0.733 kWh × 11,822 pieces = **8.7 MWh/t**. The 1999/2000 value gives 7.4 MWh/t.
- **By metal:** the company used 12.49 GWh for 2,622 t of steel, bought-in strip and copper [1, p. 28], or 4.8 MWh per tonne. For 1,202 kg of fresh metal that is **5.7 MWh/t**. Tin, lead and other metals are reported by value only, so the true figure per tonne of metal is lower.

**Use this range for screening only.** The company also makes engine half-shells and washers, and these may be plated. Its data are 25 years old.

Parts of the total can be checked:

- **Powder:** 312 kg at 1,013 kWh/t is about 316 kWh.
- **Heating the strip to 805 °C:** about 160 kWh per pass, or 320 kWh for two. This is an ideal minimum, with **ASSUMED** mean heat capacities of 0.65 kJ/(kg K) for steel and 0.42 for bronze. Furnace losses and gas heating come on top.
- **Everything else** (rolling, pressing, boring, washing, compressed air, buildings) is not itemised. It appears to be the largest share, so a model of the furnace alone would miss most of the electricity.

## Links to the library

| Need | Library source | Gap |
| --- | --- | --- |
| Steel strip | `steel-cold-rolled-coil` in `lci/open/`. [`iron-steel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-steel-1) stops at cast slab | The dataset is for generic strip; confirm the carbon grade |
| Copper | `copper` in `lci/open/`; [primary copper brief](777-primary-copper-smelting.md) | [`copper-sx-ew-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/copper-sx-ew-1) has no inventory yet |
| Tin and bismuth | `tin` and `bismuth` in `lci/open/`; [tin](801-primary-tin.md) and [bismuth](771-bismuth-refining.md) briefs | None for screening |
| Bronze powder | `bronze` in `lci/open/` is cast 88/12 bronze | **LCI gap:** no atomising, no bismuth |
| Atomising and hydrogen furnace | [Iron powder brief](1672-iron-and-steel-powder.md) | Different metal and temperature |
| Furnace gas | [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) and [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | **Demand gap:** no flow found |
| Oils | [`lubricants-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lubricants-1) makes hydraulic oil | **LCI gap:** cutting fluid and rust-preventive oil |
| Mixed scrap | None | **LCI gap:** separating copper alloy from steel |

[`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1) and [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1) would matter only for an aluminium-lined variant.

## Hazards to design for

These are our own flags, not a safety review.

- **Furnace gas.** Hydrogen or carbon monoxide can burn, explode or poison. Strip entry and exit need seals, purging and safe shutdown.
- **Molten bronze.** Water trapped under the melt can cause a steam explosion.
- **Metal dust.** Fine copper-alloy powder needs enclosed handling, extraction and a dust explosion test.
- **Lead.** A line that also runs leaded bronze can contaminate the lead-free product and exposes workers to lead.
- **Mixed scrap.** Copper is unwanted in steelmaking scrap, so do not assume that a steelworks will take it.

## Open questions

**Before Tier 0**

- What are the real trim, blanking, boring and reject rates?
- Is boring swarf remelted on site, and how clean must it be?
- Should bronze powder be made here or taken from #1220?

**Before Tier 1**

- What are the furnace gas composition and flow, and is the gas burnt or recycled?
- What are the time, temperature and line speed for both sintering passes with this alloy?
- How is electricity split between powder, strip line and bush making?
- What strip width does the 1,000 ft basis in [1] refer to?

**Before Tier 2**

- Get a metered plant balance with metal, gas, water and oil.
- Set limits for bond strength, porosity, lining thickness and lead.
- Confirm the bush dimensions and tolerances against the current ISO standard for wrapped bushes.

## Next deliverable

**One block flow diagram of the selected case,** with the swarf return and every stream above numbered. Draw it after a reviewer accepts the route and boundary. An inventory is a separate later decision.

## Source register

Web sources were read on 2026-12-29. Only facts are used; no text, table or figure is copied. A public patent does not give a licence or freedom to operate.

1. Bimetal Bearings Ltd, [annual report for the year to 31 March 2001](https://www.bseindia.com/HIS_ANN_RPT/HISTANNR/2001/BIMETAL_BEARINGS_LTD-505681-MARCH-2001.PDF), printed pp. 10–11 and 27–28 (PDF pp. 11–12 and 28–29): energy, technology, capacity, production and materials. Read as machine-extracted text; the energy cross-check above supports the reading. The [2025/26 report](https://www.bimite.co.in/data/static/pdf/Annual-Report-2025-26.pdf), PDF p. 57, confirms that the company still makes bushings, alloy powder and bimetal strip. Company copyright.
2. [US 2,226,263 A](https://patents.google.com/patent/US2226263A/en), description: casting as the earlier usual method, and sintering in hydrogen. Read in part.
3. Sulzer article in [Automotive Industries, October 2020](https://www.ai-online.com/2020/10/custom-white-metal-bearings). Company statement.
4. Contibronzes, [home page](https://www.contibronzes.com/en/). Company statement, undated.
5. Porite, [oil-impregnated bearing page](https://www.porite.com/oil-impregnated_bearing/feature/). Company statement, undated.
6. Glary, [materials page](https://glarybushing.com/materials/) and [technical data page](https://glarybushing.com/technical-data/). Supplier statements; relevant entries read.
7. [US 4,002,472 A](https://patents.google.com/patent/US4002472A/en), description and claims 1, 2 and 10: SAE 1010 or 1020 backing, layer thickness, furnace gas and time. Read in part. Its own process uses one sintering pass and hot rolling, for leaded alloys.
8. [US 9,657,777 B2](https://patents.google.com/patent/US9657777B2/en), Tables 2 and 3 and the sample descriptions. The sintered samples also contained hard iron phosphide or molybdenum silicide particles. Read in part.
9. [US 2,986,464 A](https://patents.google.com/patent/US2986464A/en), worked example with leaded bronze. Read in part.
10. [US 6,854,183 B2](https://patents.google.com/patent/US6854183B2/en), description and claim 1: Cu-Sn-Bi lining, sintered, rolled and sintered again. Read in part.
11. Saxton, D. M. (2006), [SAE paper 2006-01-1097](https://saemobilus.sae.org/papers/lead-free-replacements-sae-792-bushing-applications-2006-01-1097). **Abstract only.**
12. Song et al. (2022), [Metals 12, 1806](https://doi.org/10.3390/met12111806), section 2. Open-access article, read in part.
13. JBM, [steel-backed bronze bushings](https://jiaxingbushingmfg.com/steel-backed-bronze-bushings/). Supplier statement for its general range, not for CuSn10Bi3.

The Ullmann and Kirk-Othmer chapters named in the issue were not opened, and no values from them are used. No licensed inventory data was consulted.
