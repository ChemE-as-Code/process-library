# Design decisions

utility-instrument-air: dry instrument air at 8 bar(a) and a -40 degC pressure dew point, a
library utility (process-library#45), upgraded from a Tier 1 manifest-only entry (a hand-written
dataset with an ASSUMED isothermal efficiency of 0.6 and an ASSUMED 15 % purge) to a
concept-stage Tier 2 entry. Every number here is a concept estimate. Values are sourced (SRC-n)
or marked ASSUMED.

## Source register

| id | source | what is taken |
|---|---|---|
| SRC-1 | US DOE Advanced Manufacturing Office and Compressed Air Challenge (2016) *Improving Compressed Air System Performance: A Sourcebook for Industry*, third edition (https://www.energy.gov/sites/prod/files/2016/03/f30/Improving%20Compressed%20Air%20Sourcebook%20version%203.pdf, read 2026-12-03) | lubricant-free rotary screw compressors, "Operating Efficiency: 17 to 22 kW/100 cfm", from the full-load bhp at 100 psig discharge with a main-drive motor of 92 % (printed p. 47 and its footnote); twin-tower desiccant dryers "typically are rated at a pressure dew point of -40 degF", pressure-swing regenerative purge "can range from 10 to 18 percent of the dryer's rating"; heated-blower dryers 2.0 to 3.0 kW/100 cfm with no purge; heat-of-compression dryers about 0.8 kW/100 cfm (printed p. 48) |
| SRC-2 | Humid air, ASHRAE RP-1485 (Herrmann, Kretzschmar and Gatley 2009), evaluated with CoolProp 8.0.0 (Bell et al. 2014) | humidity ratios and enthalpies of the intake, of the air saturated after the aftercooler and at the -40 degC pressure dew point (scripts/balance.py) |
| SRC-3 | IAPWS-95 (Wagner and Pruss 2002) with CoolProp 8.0.0 | the condensate's enthalpy at 30 degC |
| SRC-4 | `chemicals/chemicals.yaml` `air` (U.S. Standard Atmosphere 1976 for N2, O2, Ar; NOAA 2023 for CO2) | dry air's composition, normalised (D-002) |
| SRC-5 | CODATA 2018 molar gas constant; IUPAC 2021 standard atomic weights | isothermal work, molar masses |

The Tier 1 dataset's ambient state (20 degC, 60 % RH), aftercooler outlet (30 degC), delivery
pressure (8 bar(a)) and dryer type (heatless) are kept as design choices; its isothermal
efficiency 0.6 (ASSUMED) is replaced by SRC-1 (D-003).

## D-001 Technology and boundary (2026-12-03)

**Chosen: an oil-free two-stage rotary screw compressor package (intake filter, intercooler,
water-cooled aftercooler with moisture separator), a coalescing prefilter, a heatless twin-tower
activated-alumina dryer and a particulate afterfilter.** Instrument air must be free of oil and
dry well below the lowest ambient; an oil-free compressor removes the oil question (no oily
condensate, no oil-removal filters), and the -40 degC pressure dew point is the usual rating of
desiccant dryers (SRC-1).

- **Heatless (pressure-swing) dryer, not heated:** the simplest and most common dryer at this size,
  and the Tier 1 dataset's. It pays with its purge (10-18 % of the rating, SRC-1), i.e. with
  compressor power. Rejected and recorded: heated-blower dryers (no purge, but 2.0 to 3.0 kW/100 cfm
  of heater and blower, SRC-1, and a heater on an instrument-air system); heat-of-compression
  dryers (about 0.8 kW/100 cfm and no purge, SRC-1; they need the hot discharge of an oil-free
  compressor, the better choice for a large central plant: a variant); refrigerated dryers (only
  about +2 to +4 degC dew point, not enough for outdoor instrument air); membrane dryers (small
  point-of-use).
- Boundary: from the ambient intake to the instrument-air header at 8 bar(a). The compressor's
  cooling water comes from `utility-cooling-tower`, the condensate goes to `utility-wwtp`, the
  purge to the atmosphere. Air receivers, the distribution network and its leaks are outside
  (the consumer counts kg delivered). Infrastructure is excluded.

## D-002 Capacity and states (2026-12-03)

- **1000 Nm3/h of dry air** (DIN 1343: 0 degC, 1.01325 bar; ideal gas, 1.29235 kg/Nm3 for dry air
  of SRC-4's composition, molar mass 28.9666 kg/kmol), i.e. **1292.36 kg/h** with the residual water
  at the dew point, ASSUMED: one site package; the design specification RATE sets the intake for it.
- Ambient 20 degC, 60 % RH, 1.01325 bar (ASSUMED, as the Tier 1 dataset and
  `utility-cooling-tower`): 0.008773 kg water per kg dry air (SRC-2).
- Product at 8 bar(a) (7 barg, a common header pressure, the Tier 1 dataset's) and 30 degC, -40
  degC pressure dew point: 1.04e-5 kg water per kg dry air (SRC-2, over ice).
- Full load, 8000 h/a (ASSUMED); part load not modelled (L-6).

## D-003 Compressor power (2026-12-03)

The compressor package discharges at 8.5 bar(a): 0.5 bar above the header for the aftercooler,
separator, prefilter (0.1 bar), dryer (0.25 bar) and afterfilter (ASSUMED). Its electric input is
the isothermal work of the humid intake, n R T ln(p2/p1), over a package isothermal efficiency
taken from SRC-1: **19.5 kW/100 cfm at 100 psig, the middle of SRC-1's 17-22 kW/100 cfm for
lubricant-free rotary screws**, reading cfm as free air at the intake (ASSUMED reading; SRC-1 does
not say). For 100 cfm (2.832 m3/min) at 1.01325 bar the isothermal power to 100 psig (7.908 bar(a))
is 9.83 kW, so the efficiency is 0.5039 (electric input, motor included). Applied at 8.5 bar(a)
to the intake of 21.34 m3/min (1533.75 kg/h): **152.12 kW**, 20.2 kW/100 cfm at this pressure,
**0.1177 kWh per kg (0.152 kWh per Nm3) of product**. The Tier 1 dataset had 0.0960 kWh/kg (an
efficiency of 0.6 at 8 bar(a)); the sourced value is 23 % higher. The dryer's purge is in it (the
compressor makes the purged air too).

## D-004 Coolers, condensate and heat (2026-12-03)

- Intercooler and aftercooler on cooling water at 25/35 degC; the air leaves the aftercooler at
  30 degC (5 K approach, ASSUMED) saturated at 8.5 bar(a) (0.003203 kg/kg dry air, SRC-2): the
  water condensed, **8.47 kg/h (6.55 g per kg of product)**, drains through a zero-loss drain to the
  site's wastewater treatment (oil-free: no oil separator). It is counted in V101 (the intercooler's
  drain lumped there; the outlet state alone sets the total).
- Energy: 92 % of the electric input reaches the shaft (SRC-1's motor efficiency); the motor's 8 %
  (12.17 kW) goes to the room air. The shaft work plus the intake's enthalpy less that of the
  saturated air at 30 degC and of the condensate goes to cooling water: **142.05 kW (0.1099 kWh per
  kg of product)** (scripts/balance.py). The Tier 1 dataset sent all of the input to cooling water
  (0.0975 kWh/kg).

## D-005 Dryer and filters (2026-12-03)

- Heatless dryer purge 15 % of the dry air entering it (ASSUMED, inside SRC-1's 10-18 %, in its
  upper half), with all the water above the -40 degC dew point: **232.9 kg/h of purge** (18.0 % of
  the product's mass) to the atmosphere through a silencer. The intake is product / 0.85.
- Desiccant: activated alumina, two towers of about 350 kg, replaced every 4 years (ASSUMED, a
  consumable, D-008); spent, it is an inert mineral waste (oil-free air) to landfill.
- Filters: intake filter (in the package), coalescing prefilter, particulate afterfilter; about 15
  kg/a of elements (ASSUMED), cut off with the amount (D-008).

## D-006 Flowsheet and what core solves (2026-12-03)

Two blocks: CMP (K101 compressor, E101 aftercooler, V101 moisture separator) and DRY (F101
prefilter, D101 dryer, F102 afterfilter). The design specification RATE varies the intake S1 for
1292.36 kg/h at the header; V101 and D101 are component separators with shares from
scripts/balance.py (V101: all gases, 36.50 % of the water to the air; D101: 85 % of each gas and
0.277 % of the water to the product); everything else is propagated. No recycle.

## D-007 Hazards (2026-12-03)

- Stored pressure energy at 8.5 bar(a): relief valves on the compressor discharge and the dryer
  towers; the purge and the towers' depressurisation through silencers (noise).
- Oil-free compressor discharge at about 170 degC before the coolers (ASSUMED): hot surfaces; a
  cooling-water failure trips the compressor on high discharge temperature.
- Desiccant dust: the afterfilter keeps it out of the instruments.
- Instrument air is a safety utility: its loss sends fail-safe valves to their safe positions;
  receivers and a standby compressor (not in this flowsheet) give hold-up. Not screened further at
  concept.

## D-008 Preliminary gate-to-gate LCI and the link to the Tier 1 dataset (2026-12-03)

`cheme assess lca --write` derives `lca/dataset.yaml` from the flowsheet and `lca/lca.yaml`.
- **Same product key, unit and functional unit:** `product:instrument-air`, kg, functional unit
  1 kg (`lca/lca.yaml`). The dataset's `basis` changed: the generated dataset is per "1 h of
  operation" (core's fixed basis, 1292.36 kg of product), not per "1 kg of dry instrument air" as
  the Tier 1 dataset; the build normalises per kg, so the amounts per kg are the dataset's amounts
  over 1292.36. Registry slug `instrument-air` and the state (gas, 8 bar(a),
  30 degC) are kept.
- **Same dataset id and uuid:** the flowsheet's title ("Instrument air, 8bara, dried") makes the
  id `instrument-air-8bara-dried`, and `lca.yaml` keeps the uuid `3be6516b-...`; the Atlas
  activity code `utility-instrument-air:instrument-air-8bara-dried:product:instrument-air` is
  unchanged. The Tier 1 file is removed (same product, superseded).
- Other keys change with the generated dataset: `output:heat-rejected` -> `product:heat-rejected`,
  `output:condensate` -> `product:condensate` (outputs to the cooling-water and wastewater
  services, as before), `feed:moisture` -> `feed:AIR` (the whole humid intake, free), and the
  purge's components (`emission:N2`, `O2`, `AR`, `CO2`, `H2O`) are free pass-through.

Per kg of product (Tier 1 -> Tier 2): electricity 0.0960 -> 0.1177 kWh; heat to cooling water
0.0975 -> 0.1099 kWh; condensate to wastewater treatment 6.32 -> 6.55 g; desiccant 0 -> 0.017 g
(the shared `adsorbent` entry, zeolite powder as the proxy for activated alumina, as asu-1) and
its landfill (`inert-waste-landfill`). Cut off with the amount: filter elements (15 kg/a, about
1e-6 of the input mass). Not counted: infrastructure, air receivers and distribution leaks.

**Consumers.** No library plant has an input of `instrument-air` today (searched every
`processes/*/lca/mappings.yaml`, `lca/dataset.yaml` and the build's links); nothing to relink.

## D-009 Scope (2026-12-03)

Concept stage only: no P&ID, layout, datasheets, HAZOP or control design. The `layout-plot-plan`
concept gate fails as for other concept entries.

## Core limits hit (each a candidate core issue)

- **L-1: no compressor model with a package efficiency.** The power and the heat to cooling water
  come from scripts/balance.py (balance-output contract).
- **L-2: no humid-air condensation in core's benchmarked packages.** The moisture separator and the
  dryer are component separators with shares from the script (CoolProp humid air); the energy
  balances of the steps are not evaluable in core (no enthalpies).
- **L-6: one full-load case.** No load/unload or part-load operation.

## Open inputs

- A vendor rating (CAGI-type data sheet) of an oil-free package at 8.5 bar(a) and a dryer's purge
  at the site's design ambient.
- The site's ambient design state (hot and humid summer conditions raise the condensate and the
  dryer load).
