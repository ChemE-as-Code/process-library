# Catalytic reforming of naphtha (CCR)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage reformer with continuous catalyst regeneration (CCR): 200 t/h of hydrotreated
heavy naphtha to 176 t/h of C5+ reformate (75.8 wt% aromatics, RON about 100 by its aromatics),
with hydrogen-rich net gas, LPG and off-gas as co-products. The material balance is solved by
cheme-as-code; a balance script gives the reactor temperatures and the duties core does not
calculate; the LCI is written from the flowsheet. Issue #637; decisions in `DESIGN.md`.

## Route

The naphtha is carried as twelve lumps, the C6 to C9+ paraffins, naphthenes and aromatics of an
industrial CCR feed (Atarianshandiz et al. 2023, open access), each represented by one real
compound. It joins the recycle gas, is vaporised against the reactor effluent and heated to 515 degC;
four adiabatic radial-flow reactors stacked on one another hold 12, 18, 25 and 45 % of the Pt-Sn
catalyst (Hameed 2017), each fed by its own fired heater. The catalyst moves down the stack and
through a regenerator that burns its coke and restores its chloride with tetrachloroethylene; the
regenerator vent is water-scrubbed. The cooled effluent is separated: part of the gas is recycled,
the rest (net gas) compressed and recontacted with the separator liquid, which is stabilised to
reformate, LPG and off-gas.

The reactions are lumped per carbon number: naphthenes to aromatics, paraffins to aromatics, and
paraffins cracked to C1 to C5. Their conversions are assumed and scaled to two open figures: the
aromatics of a patent's standard CCR run at RON 100 (US 8,668,824 B2) and the C3 + C4 a second
patent's examples make at 8 bar (US 11,834,615 B2).

## Key numbers (per t of naphtha)

| | |
|---|---|
| C5+ reformate | 881 kg, 75.8 wt% aromatics (benzene 0.9, toluene 23.1, C8 23.9, C9+ 27.9 wt%) |
| net gas | 78 kg at 90.7 mol% H2: 28.8 kg H2, 320 Nm3 |
| LPG / off-gas | 35 kg / 5 kg |
| coke burnt | 0.275 kg, about 1.0 kg of CO2 |
| reactor outlets | 425, 444, 459, 483 degC (inlets 515 degC) |
| fired heat absorbed | 1348 MJ (reactor heaters 1114, stabiliser 234) |
| electricity | 52.6 kWh (compressors 49.8) |
| cooling | 161 kWh (every cooler on cooling water) |

## Benchmarks (`benchmarks/refining.yaml`)

- Hydrogen 28.8 kg/t: inside UOP's 300 to 600 Nm3/t (27 to 54 kg/t), near its low end.
- C5+ yield 0.881: above UOP's 0.82 to 0.86 and the patent's simulated 0.874 at 1300 kPa; between
  the second patent's 0.8909 and 0.872 at 8 bar. The feed is rich in naphthenes and aromatics.
- Electricity 52.6 kWh/t: just above the REF BREF's 25 to 50 kWh/t, because both compressors are
  counted with electric drives.
- Fuel: 1348 MJ/t of heat absorbed against the REF BREF's 1400 to 2900 MJ/t of fuel fired; with a
  heater efficiency of 0.85 to 0.90 it would be about 1500 to 1590 MJ/t.

## What is weak

- **The conversions are assumed.** Only two figures (aromatics and C3 + C4) are fitted to open
  sources; the shape over carbon number and the split over the four reactors are assumed. The
  reactor outlets come out 5 to 11 K below the industrial ones of Hameed 2017, whose inlet
  temperatures are not given.
- **The lumps are single compounds.** Iso paraffins are counted as normal ones and cyclopentanes as
  cyclohexanes (core cannot carry petroleum pseudo-components in a flowsheet, core#44).
- **Energy outside the model.** The heaters' convection-section steam and their efficiency, the air
  coolers' fans and any steam-turbine drives are not counted; the cooling water is far above the
  REF BREF's range for that reason. Each is in the LCI's `system_boundary.excluded`.
- **Chlorination is a placeholder.** The chloriding agent's dose is an assumed order of magnitude,
  and the regenerator vent's dioxins, chlorine and CO are not estimated.

## Linking

The main product has the registry slug `reformate` (key `product:reformate`); the co-products are
`hydrogen/reformer-net-gas`, `liquefied-petroleum-gas` and `refinery-fuel-gas`, allocated by energy
(LHVs from the flowsheet compositions). `btx-1` links the reformate. It still links the superseded
Tier 1 dataset `lca/datasets/catalytic-reforming-ccr.yaml`, which stays in the folder until btx-1
links `lca/dataset.yaml` (same product key). The fired heat links the shared natural-gas heat entry.
The naphtha (no producer of hydrotreated heavy naphtha), tetrachloroethylene and the catalyst are
reported gaps. Hydrotreaters and hydrocrackers in the library take `hydrogen-1`'s purified hydrogen,
not this net gas.

## Not counted yet (TODO)

Convection-section steam, air coolers, the catalyst transfer gas, chloride treaters and dryer
adsorbents, platinum recovery, regeneration vent traces (Cl2, CO, SO2, PCDD/F), fugitive losses. The
full list is in `lca/lca.yaml` (`system_boundary.excluded`, `cutoff`, `emission_exclusions`).
