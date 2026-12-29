# Ferroalloys — regular ferrosilicon for steelmaking

Discovery brief for #982 · **Unreviewed. Calculation maturity is not assessed.**

| Existing scope (library register below) | Boundary for this issue |
|---|---|
| [Ferrochromium](775-chromite-ferrochromium.md) #775, [ferroniobium](785-ferroniobium.md) #785, [ferrovanadium](799-vanadium.md) #799 | Separate ore and alloy systems |
| [Ferrotitanium](840-aluminothermic-ferrotitanium.md) #840, [ferroboron](1592-ferroboron-boron-master-alloys.md) #1592, [ferronickel](1623-ferronickel.md) #1623 | Retain their own discovery scopes |
| `ferromolybdenum-1`, `silicon-metal-1` | Separate products. The silicon furnace offers a process analogue but lacks the deliberate iron charge. |
| `lci/open/ferroalloys.yaml` — chromite, ferrochrome, ferronickel, nickel pig iron, high-carbon ferromanganese, silicomanganese and ferrosilicon | Background estimates only. Leave manganese alloys to #1077. Ferrosilicon still lacks a foreground process. |

## Commercial choice and demonstrated scale

USITC describes regular FeSi75 (nominal 75 mass % Si) and FeSi50 as traded grades for steel and foundry use. Compare like-grade submerged-arc furnaces before choosing a basis.

| Case | Demonstration and furnace power consumption |
|---|---|
| FeSi50 | Commercial (USITC). Matched furnace throughput and electricity OPEN. |
| FeSi75, 12 MVA | Industrial operation at 21.276 t/day and 8.843 MWh/t with 77.15% Si yield (Furnaces, Table 1). |
| FeSi75, 20 MVA | Industrial operation at 49.519 t/day and 8.079 MWh/t with 94.24% Si yield (same source). |

Select **regular FeSi75, 20 MVA** for the paired charge and recovery data and higher demonstrated output. The 2017 paper compares selected operating days. Electrical settings also differed, so these observations cannot isolate a size effect. Propose **14,856 t/year** (calculated from 49.519 × ASSUMED 300 equivalent days, rounded). Sustained yield, operating year of the selected sample and availability remain OPEN.

## Gate and outlets

Functional unit (ASSUMED) is **one tonne of cooled, crushed and screened FeSi75** at the works gate for alloying or deoxidation in `iron-steel-1`. Confirm buyer size and impurity limits before claiming conformity. Assume full metal retention through finishing with internal fines return.

Follow USITC for quartz, steel scrap and carbonaceous charge (coal or petroleum coke with wood chips). Include electrode consumption, electricity and air. Charge and smelt in a submerged-arc furnace, tap to ladle, skim slag, optionally oxidise impurities for tighter specifications, cast, cool, crush and screen. Include hood combustion, gas cooling and bag filtration by analogy with `silicon-metal-1` (ASSUMED semi-closed hood, actual enclosure OPEN). Export alloy, captured microsilica, slag and cleaned stack gas. Exclude mining, feed manufacture, generation of purchased power, delivery and steelmaking. Refining losses and auxiliary power are OPEN. The furnace figure alone carries through to the gate under the retention assumption.

## Calculated elemental check

All masses below are kg per functional unit. Use ASSUMED rounded relative masses Si 28, O 16 and C 12. Model binary Fe–Si, pure iron scrap and dry silica equivalent. Assign all unrecovered Si to SiO that oxidises and is completely captured as SiO₂. Assume zero Si and Fe in slag and no oxidative refining in this base case. These simplifications give a fume ceiling for the specified silicon loss.

- **Si** — 1,000 × 0.75 = 750 in product. Feed is 750 / 0.9424 = 795.84 Si or 795.84 × 60 / 28 = 1,705.37 SiO₂. Loss is 795.84 − 750 = 45.84 Si or 98.23 dry microsilica. The reported 1,731.4 quartzite (Furnaces, Table 1) implies 1,705.37 / 1,731.4 = 98.50% silica on this basis. The remaining 26.03 is uncharacterised, with its split among slag, metal and dust OPEN.
- **Fe** — 1,000 − 750 = 250 in scrap = 250 in alloy. Scrap assay and actual losses OPEN.
- **C** — use SiO₂ + 2 C → Si + 2 CO for alloy and SiO₂ + C → SiO + CO for fume precursor. Required C = (2 × 750 + 45.84) × 12 / 28 = 662.50. Represent mixed reductants as fossil coke equivalent at ASSUMED 82.34% C (LCI), hence 804.59 coke using unrounded quantities. Add ASSUMED 75 electrode at 98% C (mass from LCI, assay assumed here), all oxidised separately. With no retained carbon and complete CO combustion, 662.50 + 73.50 = 736.00 C exits as **2,698.68 process CO₂** (unrounded C × 44 / 12). Electricity emissions excluded.

Si, Fe and C residuals are zero before rounding by construction. Non-carbon fractions, air, slag and residual stack species need a plant balance. Actual fixed carbon, excess reductant, biogenic share and carbon retained in metal or dust could change fossil emissions substantially.

## Reconciliation with the open background

Calculated from LCI structured exchanges multiplied by 1,000. Masses are kg/t except electricity.

| Exchange | LCI | Proposed case | Reason |
|---|---:|---:|---|
| Silica | 1,887.6 | 1,705.37 equivalent | LCI assumes 85% recovery. Compare on silica content before gangue. |
| Scrap | 260 | 250 | LCI adds a loss allowance. |
| Coke equivalent | 916.5 | 804.59 | Higher recovery and only one C per escaping SiO here. The LCI summary differs from its coke exchange. |
| Electrode | 75 | 75 | Same provisional mass. |
| Furnace MWh/t | 8.55 | 8.079 | LCI scales silicon metal electricity by silicon fraction. Here the grade was measured directly. |
| Fossil process CO₂ | 3,027.2 | 2,698.68 | Lower reductant demand dominates despite LCI retaining 2 kg C/t in alloy. Compare reported exchanges without refitting their rounded inputs. |

Keep all burdens on alloy for screening as in LCI. Test captured powder for silica content and residual carbon and verify a buyer and saleable fraction before treating it as a co-product. If sold, test economic allocation with contemporaneous gate prices and quantities. Otherwise include dust disposal. Avoid simultaneous allocation and displacement credit.

## Hazards and decision

Review CO exposure during hood upset, respirable crystalline silica at quartz handling, fine fume at filter discharge and molten splash or steam explosions at tapping (Silicon, D-012, by analogy). Assess extraction, CO alarms, dry ladles and exclusion zones. Moist alloy can release flammable hydrogen (NOAA), so include dry storage and ventilation in the review.

**Retain P3.** Commercial operation is demonstrated. Seek a campaign tying saleable tonnes and assays to metered power, electrode and reductant analyses, slag weights, filter catch and stack measurements before promoting the candidate.

## Source register

- **Library** — linked discovery briefs above, #982 scope and #1077 routing, process directories named above, **Silicon** (`processes/silicon-metal-1/DESIGN.md`, SRC-1 and D-012) for furnace and hazard analogies, and **LCI** (`lci/open/ferroalloys.yaml`, activity IDs and `ferrosilicon` inputs, emissions and source notes) for screening assumptions and comparison. Repository designs and data under CC BY 4.0.
- **USITC** — [Ferrosilicon from Venezuela, publication 4490](https://www.usitc.gov/publications/701_731/pub4490.pdf#page=41), Part I, The product, description and manufacturing process. Grades, uses, feed and finishing. US federal report, factual references only, third-party material excluded.
- **Furnaces** — [Archives of Metallurgy and Materials, 2017](https://rp.czasopisma.pan.pl/Content/105348/PDF/10172-Volume62_Issue4-54_paper.pdf#page=3), Table 1 and accompanying operating-day discussion. FeSi75 furnace observations and yield. Published article, cited facts only, no redistribution rights assumed.
- **NOAA** — [CAMEO Chemicals, Ferrosilicon](https://cameochemicals.noaa.gov/chemical/17269), Air & Water Reactions. Moisture hazard only. Federal compilation with third-party contributions, cited fact only.
