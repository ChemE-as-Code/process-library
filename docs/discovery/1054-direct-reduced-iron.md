---
stage: design-brief/v1
issue: 1054
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: iron-steel
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1054-direct-reduced-iron.md
    issue: 1054
    author: codex
  sha256: 271b58f23abed396fcfa2a663eb8c52a440e6ed91f8acb5b65d976b964f25d74
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and boundary sets the basis at 1 t of dry cold direct reduced iron at discharge.
          The 0.4 million tons/year Qatar module is evidence of scale only.
      feeds:
        state: present
        evidence: Product and boundary and Iron balance give 1,380 kg of dry oxide pellets at 67.51 wt%
          Fe, 10.5 GJ of natural gas and 110 kWh of electricity per tonne, with make-up water and combustion
          air.
      product_grade_state:
        state: present
        evidence: Product and boundary gives dry cold DRI for arc furnace charging with 92 wt% total Fe,
          94% metallisation and 2 wt% carbon, all ASSUMED.
      route:
        state: present
        evidence: Route selection chooses the natural gas shaft furnace with external reforming and cold
          discharge over the coal kiln, fluidised bed and hydrogen shaft.
      boundary:
        state: present
        evidence: The limits table holds reduction, cooling, gas heating, reforming, compression and top-gas
          scrubbing inside. Mining, pelletising, upstream gas supply, briquetting, transport and melting
          are outside, with no CO2 capture.
      assumptions:
        state: present
        evidence: Iron balance, Dry solids check and Energy and carbon mark the assays, 11.6 kg/t Fe loss
          as closing term, oxide forms, carbon-free pellets and methane at 50 MJ/kg as ASSUMED or state
          them as premises.
      comparison:
        state: present
        evidence: Energy and carbon per tonne compares the library case of 10.5 GJ/t and 110 kWh/t with
          the IEA Clean Coal Centre report at 109 to 135 kWh/t without oxygen and with NEDO at 9.8 to
          10.5 GJ/t and 95 to 125 kWh/t.
      target:
        state: present
        evidence: 'Before building the process asks to close full solids, gas, water and heat balances
          for one cold-discharge plant. Thin: the other entries are data gaps.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: 920 kg product Fe with 864.8 kg metallic, 11.6 kg
        Fe loss, solids and oxygen closing at 1,400 kg, 210 kg methane, 137.5 kg carbon to stack and 504
        kg CO2/t, and 134 kWh and 281 m³ per tonne from the quoted model inputs. The 94% metallisation,
        10.5 GJ/t, 110 kWh/t and gas convention match lci/open/steel-routes.yaml, and rank 11 matches
        coverage.yaml.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] Qatar module 1 at 0.4 million tons/year of cold DRI. [3] 9.6 GJ/t, below
        99 kWh/t, Table 11 electricity rows and the 2 Mt/year Finmet plant. [4] over 5,000 t from the
        pilot. [6] total Fe 90 to 94%, C 1.0 to 2.5%, 2.35 to 2.50 Gcal/t and 95 to 125 kWh/t. [8] and
        [9] in the local files. Unreachable: [2] excluded by a robots rule, [5] and [7] HTTP 404, [10]
        HTTP 403 at the publisher and only a download placeholder from PMC. No figure mismatched, but
        [6] also lists 9.6 GJ/t of gas for Midrex itself, while the 2.35 to 2.50 Gcal/t is its column
        for DR technology other than Energiron.'
    open:
    - 'Source [5] (Midrex NG brochure, HTTP 404) could not be read. It carries the scope-defining gas
      circuit: top gas split between fuel and reformer, and CO2 reuse that justifies leaving out a separate
      CO2 separator. Needed: a reachable copy or another source for this flowsheet.'
    - 'Source [10] (Azimi and van der Spek, HTTP 403 and an empty PMC response) could not be read. It
      carries 146.34 kWh, 306.55 m³ and 1,090.8 kg, the basis of the 134 kWh/t scenario. Needed: a read
      copy of Table 4 or removal of the scenario.'
    - 'Source [7] (Direct From Midrex 2021, HTTP 404) could not be read. It carries the 67% Fe pellet
      example used to place the 67.51% feed assay. Needed: a reachable copy or another source for a DR-grade
      pellet assay.'
    - 'Source [2] (Tata Sponge Iron annual report, excluded by a robots rule) could not be read. It carries
      the 1,248 t/day over three kilns for the rejected coal route. Needed: a permitted source or removal
      of the figure.'
    deferred:
    - Library links does not mention dri-eaf-steel-1, which already models the same reformer and shaft
      at 9.5 GJ/t and 110 kWh/t and covers the dri-gas-eaf variant. Settle reuse or a separate unit before
      modelling so the shaft is counted once.
    - The iron-ore-pellets-1 product is about 65.5 wt% Fe against the 67.51 wt% assumed here, so the feed
      link needs an assay check as the brief itself asks.
    - Shaft conditions, recycle split, reformer duty, water balance and measured fines losses belong to
      the later balance.
---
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

**Select the natural gas shaft with cold discharge.** It has commercial-scale production [1], a documented
gas circuit [5] and separate gas and electricity benchmarks [3]. Cold discharge lets the balance
end before steelmaking without a credit for hot transfer. The reference case combines sources.
The capacities above do not establish annual output or site-specific energy use.

## Product and boundary

Basis **1 t dry cold direct reduced iron (CDRI)** at discharge for use as electric arc furnace
(EAF) charge. Proposed nominal specification **ASSUMED** at 92 wt% total Fe, 94% metallisation
(metallic Fe divided by total Fe) and 2 wt% carbon. The first and last targets fall within
NEDO's MIDREX ranges [6]. Metallisation matches the library case [8]. Contract tolerances and merchant sales from Qatar Steel Module 1 are **OPEN**.

| Limit | Treatment |
|---|---|
| Purchased | Dry DR-grade oxide pellets [3,7], natural gas for reforming and fuel, electricity and make-up water. Use air for firing. No purchased oxygen injection in this case (**ASSUMED**, compare the pellet case in [3]). |
| Inside | Charge pellets, reduce in the shaft with hot H₂ and CO, cool and discharge CDRI. Include gas heating, fired catalytic reforming, compression and top-gas scrubbing. Split cleaned gas between fuel and reformer recycle [5]. |
| CO₂ removal | Reuse recycled CO₂ and steam in reforming [5]. No separate top-gas CO₂ separator or capture plant in this configuration. Include stack gas, scrubber bleed and collected solids at the gate. |
| Outside | Mining, [beneficiation (#1615)](1615-iron-ore-beneficiation.md), pellet manufacture (`iron-ore-pellets-1`), gas supply upstream of delivery, briquetting, transport and EAF melting. |

## Iron balance per tonne

Use **ASSUMED** 1,380 kg dry pellets containing 931.6 kg Fe, a richer feed than the 67% example
in [7]. Count all unrecovered iron in net fines and sludge after internal returns.

- Pellet grade = 931.6 / 1,380 ≈ 67.51 wt% Fe (*calculated*).
- Product Fe = 1,000 × 0.92 = 920 kg, including 920 × 0.94 = 864.8 kg metallic Fe
  and 920 − 864.8 = 55.2 kg Fe still in oxides (*calculated*).
- Implied Fe loss = 931.6 − 920 = 11.6 kg. Residual = 931.6 − 920 − 11.6 = **0 kg Fe**
  (*calculated*). Loss is a closing term. Independent dust and sludge assays are **OPEN**.

### Dry solids check

Assume Fe₂O₃ in pellets and lost fines, FeO for residual product oxide, and inert gangue
(**ASSUMED**, Fe = 55.845, O = 16). Per tonne of CDRI (*calculated*):

- Pellets contain 931.6 × 24/55.845 ≈ 400.4 kg bound O and 1,380 − 931.6 − 400.4 = 48.0 kg gangue.
- CDRI contains 55.2 × 16/55.845 ≈ 15.8 kg bound O and 1,000 − 920 − 15.8 − 20 = 44.2 kg gangue.
- Lost solids carry 11.6 kg Fe, 11.6 × 24/55.845 ≈ 5.0 kg O and 48.0 − 44.2 = 3.8 kg gangue.
- Oxygen removed to gas = 400.4 − 15.8 − 5.0 = 379.6 kg. Including deposited carbon,
  1,380 + 20 = 1,000 + 20.4 + 379.6 = 1,400 kg at displayed precision.

## Energy and carbon per tonne

**Retain both library assumptions** for `direct-reduced-iron` [8].

- **Gas — 10.5 GJ/t supported.** Carpenter's 9.6 GJ/t net natural gas [3] is a
  best-case floor. NEDO [6], Table 1-1.7, “Other DR technology”, gives 2.35–2.50 Gcal/t
  (× 4.184 ≈ 9.8–10.5 GJ/t, *calculated*), supporting the library's upper end at rounded precision.
- **Electricity — 110 kWh/t supported, with higher cases.** NEDO's same column gives
  95–125 kWh/t. Carpenter [3], Table 11, gives 135, 120 and 109 kWh/t without oxygen.
  The 99 kWh/t row uses 17.5 m³ O₂/t. The separate below-99 benchmark lacks a matched
  no-injection boundary. The comparable rows support about 110 kWh/t or higher.

Azimi and van der Spek [10], Table 4, report inputs per tonne of hot-rolled coil.
Dividing DRI-NG inputs by the EAF charge of 1,090.8 kg sponge iron gives
146.34 / 1.0908 ≈ **134 kWh/t DRI** and 306.55 / 1.0908 ≈ **281 m³ natural gas/t DRI**
(*calculated*). This model supports a higher electricity scenario. Converting its gas volume
to comparable energy requires a matched volume basis and heating value (**OPEN**).

Use 10.5 GJ/t for combined reductant and firing gas.
Use the library methane proxy at 50 MJ/kg [8] and **ASSUMED** rounded atomic masses
C = 12, H = 1 and O = 16. All quantities below are *calculated* per tonne of CDRI.

- Fresh methane equivalent = 10.5 × 1,000 / 50 = 210 kg. Input carbon = 210 × 12/16 = 157.5 kg.
- Retained carbon = 1,000 × 0.02 = 20 kg. Carbon to stack = 157.5 − 20 = 137.5 kg.
- **Direct CO₂ = 137.5 × 44/12 ≈ 504 kg/t CDRI**. Carbon residual = 157.5 − 20 − 137.5 = 0 kg.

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
   Table ①-1.5, MIDREX product composition, total Fe and C. [PDF p. 66](https://www.nedo.go.jp/content/100964724.pdf#page=66), Table 1-1.7, “Other DR technology” energy inputs.
7. [Midrex, Direct From Midrex, first quarter 2021](https://www.midrex.com/wp-content/uploads/Midrex-DFM-1stQtr2021-Final.pdf#page=4),
   p. 4, worked example of gangue concentration during pellet reduction.
8. [Open steel routes](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-routes.yaml),
   activity names and inputs for `direct-reduced-iron` and `crude-steel-dri-eaf`, including gas convention.
9. [Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml),
   `iron-steel` variants, steel route mapping.
10. [Azimi and van der Spek (2025)](https://doi.org/10.1021/acs.iecr.4c03321),
    [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11843611/pdf/#page=7), DRI-NG energy inputs
    and EAF sponge iron charge, CC BY 4.0.
