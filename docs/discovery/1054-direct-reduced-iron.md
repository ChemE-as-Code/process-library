# Direct reduced iron from a natural gas shaft furnace

[Issue #1054](https://github.com/ChemE-as-Code/process-library/issues/1054) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** **ASSUMED** marks a value chosen here, *calculated* our own
arithmetic and **OPEN** a value not found. Bracketed numbers refer to the source register.

## Route selection

| Route | Demonstrated scale and outlet |
|---|---|
| Natural gas shaft, MIDREX | Qatar Steel 1, Mesaieed, produces cold DRI commercially. Module 1 is rated at 0.4 million tons/year [1]. |
| Coal rotary kiln | Tata Sponge Iron reported 1,248 t/day across three kilns producing sponge iron for sale [2]. |
| Fluidised bed, FINMET | Puerto Ordaz, Venezuela, was operating at the time of the report, with rated capacity of 2 Mt/year of hot briquetted iron (HBI) from fines [3]. |
| Hydrogen direct reduction | HYBRIT's Luleå pilot had produced over 5,000 t cumulatively by SSAB's third-quarter 2024 report [4]. |

**Select the natural gas shaft with cold discharge.** It has a commercial outlet [1], a documented
gas circuit [5] and separate gas and electricity benchmarks [3]. Cold discharge lets the balance
end before steelmaking without a credit for hot transfer. The reference case combines sources.
The capacities above do not establish annual output or site-specific energy use.

## Product and boundary

Basis **1 t dry cold direct reduced iron (CDRI)** at discharge for sale as electric arc furnace
(EAF) charge. Proposed nominal specification **ASSUMED** at 92 wt% total Fe, 94% metallisation
(metallic Fe divided by total Fe) and 2 wt% carbon. The first and last targets fall within
NEDO's MIDREX ranges [6]. Metallisation matches the library case [8]. Contract tolerances are **OPEN**.

| Limit | Treatment |
|---|---|
| Purchased | Dry DR-grade oxide pellets [3,7], natural gas for reforming and fuel, electricity and make-up water. Use air for firing. No purchased oxygen injection in this case (**ASSUMED**, compare the pellet case in [3]). |
| Inside | Charge pellets, reduce in the shaft with hot H₂ and CO, cool and discharge CDRI. Include gas heating, fired catalytic reforming, compression and top-gas scrubbing. Split cleaned gas between fuel and reformer recycle [5]. |
| CO₂ removal | Reuse recycled CO₂ and steam in reforming [5]. No separate top-gas CO₂ separator or capture plant in this configuration. Include stack gas, scrubber bleed and collected solids at the gate. |
| Outside | Mining, [beneficiation (#1615)](1615-iron-ore-beneficiation.md), pellet manufacture (`iron-ore-pellets-1`), gas supply upstream of delivery, briquetting, transport and EAF melting. |

## Iron balance per tonne

Use **ASSUMED** 1,370 kg dry pellets at 68 wt% Fe, a richer feed than the 67% example
in [7]. Count all unrecovered iron in net fines and sludge after internal returns.

- Pellet Fe = 1,370 × 0.68 = 931.6 kg (*calculated*).
- Product Fe = 1,000 × 0.92 = 920 kg, including 920 × 0.94 = 864.8 kg metallic Fe
  and 920 − 864.8 = 55.2 kg Fe still in oxides (*calculated*).
- Implied Fe loss = 931.6 − 920 = 11.6 kg. Residual = 931.6 − 920 − 11.6 = **0 kg Fe**
  (*calculated*). Loss is a closing term. Independent dust and sludge assays are **OPEN**.

## Energy and carbon per tonne

Carpenter [3] reports efficient MIDREX operation down to **9.6 GJ net natural gas/t** and
**below 99 kWh/t** electricity. Both lower the corresponding **ASSUMED** 10.5 GJ/t and
110 kWh/t in `lci/open/steel-routes.yaml`, activity `direct-reduced-iron` [8], by
10.5 − 9.6 = 0.9 GJ/t and more than 110 − 99 = 11 kWh/t (*calculated*).
The older all-pellet case in Table 11 [3] uses 135 kWh/t, above the library value.
The efficient figures are benchmarks. Their plant and discharge mode are **OPEN**.

Use the efficient gas figure as an **ASSUMED** scenario for combined reductant and firing gas.
Use the library methane proxy at 50 MJ/kg [8] and **ASSUMED** rounded atomic masses
C = 12, H = 1 and O = 16. All quantities below are *calculated* per tonne of CDRI.

- Fresh methane equivalent = 9.6 × 1,000 / 50 = 192 kg. Input carbon = 192 × 12/16 = 144 kg.
- Retained carbon = 1,000 × 0.02 = 20 kg. Carbon to stack = 144 − 20 = 124 kg.
- **Direct CO₂ = 124 × 44/12 ≈ 455 kg/t CDRI**. Carbon residual = 144 − 20 − 124 = 0 kg.

This assumes carbon-free pellets, no net carbon in waste or exported gas and complete oxidation
of all unretained carbon. Internal H₂/CO circulation adds no fresh carbon. Any later oxidation
of product carbon belongs downstream. Electricity generation is outside this direct total.

## Library links and overlap

Keep `iron-steel-1` as the existing steelmaking reference. Check the delivered assay from
`iron-ore-pellets-1` before connecting it. The open `direct-reduced-iron` activity feeds
`crude-steel-dri-eaf` [8]. Count shaft inputs once when mapping that chain to
`coverage.yaml` rank 11, variant `dri-gas-eaf` [9].

## Before building the process

- **OPEN** — Obtain matched pellet and CDRI assays, size limits, gangue, moisture and measured Fe losses.
- **OPEN** — Establish shaft temperatures, pressure, gas flow and composition, recycle split,
  reformer duty, carbon deposition and the split of fresh gas between process and burners.
- **OPEN** — Reconcile metered fuel, heating value, electricity, cooling water, bleed and stack
  composition for one cold-discharge plant. Close full solids, gas, water and heat balances.

## Source register

Sources [1]–[7] retain publisher copyright. Each is used for individual facts only.
Links [8]–[9] identify repository data under CC BY 4.0.

1. [Midrex, plant anniversaries](https://www.midrex.com/news/midrex-plants-with-3rd-quarter-anniversaries/),
   “Qatar Steel 1”, module capacities, product forms and commercial operation.
2. [Tata Sponge Iron, annual report](https://staging.tatasteel.com/media/1906/20-tata-sponge-iron-limited.pdf#page=45),
   “Industry Structure and Developments” and “Segment-wise / Product-wise Performance”, coal route, kiln count, market and daily production.
3. [A. Carpenter, IEA Clean Coal Centre, CCC/193](https://pulse.vgbe.energy/storedFile/cdc5c71b-e1dd-4e0d-aab2-27057c3d5666#page=52),
   Table 11 and paragraph beginning “State-of-the-art plants” following it, pellet operation,
   oxygen and specific energy. Section 5.5.2, FINMET feed, plant and capacity.
4. [SSAB, Q3 2024 interim report](https://www.ssab.com/fi-fi/uutiset/2024/10/interim-report-q3-2024-special-steels-stable-in-a-weak-market-transformation-on-plan),
   “Comments by the CEO”, HYBRIT pilot output.
5. [Midrex, MIDREX NG](https://www.midrex.com/wp-content/uploads/MIDREX_NG_Brochure_4-12-18.pdf#page=4),
   “The MIDREX Reformer”, process schematic and accompanying discussion of recycle and reduction.
6. [NEDO, comparison of reduction technologies](https://www.nedo.go.jp/content/100964724.pdf#page=65),
   Table ①-1.5, MIDREX product composition, total Fe and C.
7. [Midrex, Direct From Midrex, first quarter 2021](https://www.midrex.com/wp-content/uploads/Midrex-DFM-1stQtr2021-Final.pdf#page=4),
   p. 4, worked example of gangue concentration during pellet reduction.
8. [Open steel routes](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-routes.yaml),
   activity names and inputs for `direct-reduced-iron` and `crude-steel-dri-eaf`, including gas convention.
9. [Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml),
   `iron-steel` variants, steel route mapping.
