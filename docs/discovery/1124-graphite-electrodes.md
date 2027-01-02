---
stage: design-brief/v1
issue: 1124
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: carbon products
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1124-graphite-electrodes.md
    issue: 1124
    author: codex
  sha256: 90837468609420747ff43c7039a86daaa9a9d6aa869bb1eed89a408502c86d05
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Recommended product fixes 1,000 kg of finished electrode bodies. Route and boundary
          quotes 100,000 t/year for the HEG site as scale, not as a design capacity.
      feeds:
        state: present
        evidence: Screening mass balance takes 915 kg of calcined petroleum needle coke, 200 kg of binder
          pitch, 60 kg of retained impregnation pitch and 15 kg of packing coke per tonne.
      product_grade_state:
        state: present
        evidence: Ultra-high-power bodies of 700 mm nominal diameter, machined with sockets, at the factory
          gate. Nipples and packaging are not counted.
      route:
        state: present
        evidence: Lengthwise graphitisation is selected after extrusion, baking, one pitch impregnation
          and rebaking, and is followed by machining. Acheson furnaces are the alternative.
      boundary:
        state: present
        evidence: Boundary table keeps sizing, mixing, baking, impregnation, graphitisation and machining
          inside. Needle coke calcining, pitch production and furnace use are outside.
      assumptions:
        state: present
        evidence: All stage flows are ASSUMED, as are 8 GJ of baking gas, 3,500 kWh for graphitisation,
          1.8 kJ/(kg K) and 80% carbon in the pitch vapour.
      comparison:
        state: present
        evidence: Energy sets 12.6 GJ of graphitisation power inside the 9 to 20 GJ/t quoted from [2],
          and packing makeup of 15 kg inside 12 to 18 kg/t.
      target:
        state: absent
        evidence: 'Library links and qualification lists plant and trial data in two tiers, without choosing
          one as the next output. Close call: the first tier names a grade-specific plant campaign.'
    consistency:
      confirmed: true
      evidence: 'Recomputed every stage mass, the 1,190 kg total on both sides, the 12.6 GJ and 5.81 GJ
        figures and the CO2 rows (440, 381.3 and 55, total 876.3 kg). All agree. The three named library
        entries exist and match their descriptions: the silicon feed accepts prebaked carbon or graphite,
        both steel routes use the generic electrode, and the baked entry has no graphitisation.'
    sources:
      confirmed: false
      evidence: No external source could be read. [1] HEG's plant page and [3] the GrafTech filing were
        excluded by robots rules. The link for [2], the non-ferrous metals BREF, returned a temporary
        unavailability notice instead of the document. The library links were checked in the repository
        and hold.
    open:
    - 'None of the three sources was readable: [1] HEG (robots rule) carries the 700 mm grade, the lengthwise
      furnaces at Mandideep and 100,000 t/year; [2] the JRC reference document (service unavailable) carries
      the baking and graphitisation energy, packing consumption, furnace comparison and abatement; [3]
      GrafTech (robots rule) carries the process sequence. The product grade and route rest on [1]. Needed:
      a reading of the cited passages.'
    deferred:
    - Plant yields, scrap return and stage metering for this grade and diameter.
    - Carbon in the graphitisation off-gas, sulfur split and fume release rates.
    - Coke and pitch assays, pore uptake, repeat impregnation and furnace schedules.
---
# Graphite electrodes for electric arc furnaces

**Unreviewed discovery brief for [#1124](https://github.com/ChemE-as-Code/process-library/issues/1124) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Library priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommended product** — 1,000 kg of finished ultra-high-power (UHP) graphite electrode bodies for electric arc furnaces (EAF), nominal diameter 700 mm, at the factory gate. This is the upper end of HEG's UHP range [1]. Count machined sockets but exclude the connecting nipples, packaging and furnace use. The tonne is a mass basis, independent of piece count.

Synthetic graphite powder needs a particle-size specification and a milling and classification yield. Battery anode material also needs electrochemical qualification and a defined surface treatment. Neither can inherit the yield or performance specification of a machined conductor.

## Route and boundary

HEG reports lengthwise graphitisation (LWG) at Mandideep, India, with **100,000 t/year** electrode capacity across the site [1]. Output by diameter and furnace is **OPEN**. Select LWG because matching cylindrical blanks can conduct current end to end. Coke and graphite around the column insulate it. In an Acheson furnace the resistive bed also carries current, accommodating less uniform shapes [2, §10.1.6]. A named Acheson line and throughput for this electrode class remain **OPEN**.

Follow the electrode sequence in [3] with the following gate choices.

| Operation | Boundary |
| --- | --- |
| Needle coke manufacture and calcining | Outside. Buy calcined petroleum needle coke. Leave the kiln to [#1106](https://github.com/ChemE-as-Code/process-library/issues/1106) and pitch production to upstream suppliers |
| Sizing, hot mixing and extrusion | Inside. Blend graded coke and clean returns with binder pitch and extrude cylinders |
| Baking | Inside. Carbonise the binder in supported blanks and collect fumes |
| Pitch impregnation and rebaking | Inside. Fill pores and carbonise the added pitch |
| LWG and cooling | Inside. Include packing recovery and gas treatment |
| Machining and inspection | Inside. Turn bodies, cut sockets and collect fines |

The [prebaked aluminium anode brief](889-prebaked-carbon-anode.md) shares the calcined-feed boundary. Its product leaves after baking. No smelter butts enter this recipe.

## Screening mass balance

All quantities below are kg per functional unit. **ASSUMED** inputs and losses illustrate a single impregnation pass. **OPEN** means no usable measurement. Italicised results are *calculated*. This is a dry material balance before oxidation, excluding air, fuel and cooling water.

| Stage | ASSUMED flows | *Calculated* forward mass |
| --- | --- | --- |
| Mixing and extrusion | 915 fresh needle coke, 200 binder pitch, 40 clean recycled turnings | *915 + 200 + 40 = 1,155* |
| Bake | 100 pitch volatiles | *1,155 − 100 = 1,055* |
| Impregnate and rebake | 60 retained pitch, 30 volatiles | *1,055 + 60 − 30 = 1,085* |
| LWG | 5 impurity and gas loss | *1,085 − 5 = 1,080* |
| Machine | 40 returned internally, 40 fines exported | *1,080 − 40 − 40 = 1,000* |

Allow **ASSUMED** 15 kg net packing coke makeup, all oxidised, within the generic 12–18 kg/t consumption in [2, p. 968]. Gross circulating packing is **OPEN**. External inputs *915 + 200 + 60 + 15 = 1,190* equal outputs *1,000 + 40 + 100 + 30 + 5 + 15 = 1,190*. Closure follows from choosing fresh coke by difference. Verify that UHP quality permits the recycle before crediting it.

## Energy and direct emissions

[2, p. 968] gives up to 11 GJ/t for baking including abatement and 9–20 GJ/t for graphitisation across products. Meter boundaries and yields for this grade are **OPEN**. Per finished tonne use the following **ASSUMED** cases.

- **Baking fuel** — 6 GJ first bake plus 2 GJ rebake including fume treatment, *8 GJ* of purchased gas on a lower heating value basis.
- **LWG electricity** — 3,500 kWh, *3,500 × 3.6 / 1,000 = 12.6 GJ* by unit conversion. For an independent check assume a mean heat capacity of 1.8 kJ/(kg K) and heating from 25 to 3,000 °C (target within [2, §10.1.6]). The incoming blanks alone need about *1,085 × 1.8 × (3,000 − 25) / 1,000,000 = 5.81 GJ*, leaving *12.6 − 5.81 = 6.79 GJ* for packing, transformation and losses. This tests plausibility only.

For direct CO₂ assume pure methane at 50 MJ/kg, 80% carbon in both pitch vapour streams, pure carbon packing loss and complete combustion. Use **ASSUMED** rounded molar masses of 44, 16 and 12 g/mol for CO₂, methane and carbon respectively.

| Source | *Calculated* kg CO₂ per finished tonne |
| --- | --- |
| Fuel | *8,000 / 50 × 44 / 16 = 440* |
| Pitch volatiles | *(100 + 30) × 0.80 × 44 / 12 ≈ 381.3* |
| Packing | *15 × 44 / 12 = 55* |
| Subtotal | *440 + 381.3 + 55 = 876.3* |

Exclude purchased power emissions and downstream electrode oxidation. Carbon in LWG off-gas is **OPEN**. Reconcile recovered tar and incomplete combustion against the vapour estimate before adding measured releases.

Track pitch fumes through mixing, baking and impregnation. Measure PAH with the compound list stated and report benzo[a]pyrene separately within that list. Check condensable tar capture and thermal oxidation, collect sizing and machining dust in filters, and balance coke and pitch sulfur against retained sulfur, captured material and stack SO₂ [2, pp. 968–970]. Release rates remain **OPEN**.

## Library links and qualification

- `processes/silicon-metal-1/process.yaml` accepts prebaked carbon or graphite for `feed:ELD`. Confirm furnace requirements before substituting UHP bodies.
- Both EAF inputs in `lci/open/steel-routes.yaml` use `carbon-electrode` for graphite and account for use-stage carbon separately.
- `carbon-electrode-baked-coke-pitch` in `lci/open/chemicals-feeds-c1.yaml` represents baked carbon. It omits graphitisation and cannot supply the LWG electricity burden.

**Tier 1 needs** a grade-specific plant campaign with saleable output, nipple allocation, measured feed and scrap flows, utilities by stage and controlled emissions. Confirm resistivity, density, strength and acceptance limits.

**Tier 2 also needs** coke and pitch analyses, coking yields, pore uptake and repeat cycles, furnace loading and time-temperature-power histories, packing turnover, cooling duties and abatement efficiencies. Check predicted mass, carbon, sulfur and energy balances against an independent campaign.

## Source register

1. [HEG, Plant](https://hegltd.com/plant/) — Location, Capacity, Product Range and Facilities / Equipment. Read via indexed page text. Direct access returned a browser challenge.
2. [European Commission JRC, Non-Ferrous Metals Industries BREF](https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf) — chapter 10, printed pages cited above.
3. [GrafTech, annual filing](https://www.sec.gov/Archives/edgar/data/931148/000093114819000009/a201810-k.htm) — Item 1, graphite electrode manufacturing sequence.

Ullmann's *Tar and Pitch* and the Gulas biomass study were unread. No LCI database supplied design data.
