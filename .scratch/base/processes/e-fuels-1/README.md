# Fischer-Tropsch e-fuels from CO2 and electrolytic hydrogen

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage engineering project (Tier 2): e-kerosene, with e-diesel and naphtha as
co-products, from captured CO2 and electrolytic hydrogen by a fired reverse water-gas shift (RWGS)
reformer, cobalt low-temperature Fischer-Tropsch (FT) synthesis and wax hydrocracking. It follows
the DLR power-to-liquid concept of König et al. (2015) at its capacity, 100 MW (LHV) of hydrogen.
The electrolyser and the CO2 capture are outside the boundary. Every decision is in
[DESIGN.md](DESIGN.md).

## The process

- **Syngas.** CO2 from carbon-capture-1's 15.3 MPa pipeline is let down and heated with FT steam.
  With the hydrogen, the external tail-gas recycle, the hydrocracker off-gas and 5 mol% steam it
  is preheated to 873 K. In nickel tubes in a furnace fired with the plant's own fuel gas, the
  reverse water-gas shift and methane reforming reach equilibrium at 1173 K. The reaction water
  is knocked out at 303 K.
- **Fischer-Tropsch.** A cobalt slurry bubble column runs at 498 K and 2.5 MPa. The internal
  recycle holds 50 mol% H2 + CO in its feed, at H2/CO = 2.1. 40 % of the CO reacts per pass to
  an Anderson-Schulz-Flory product with alpha 0.85 and 12 wt% methane. The FT parameters are
  from Albrecht et al. (2017), the same DLR group.
- **Upgrading.** The wax is hydrocracked to extinction at 550 K and 5.0 MPa, with the yields of
  Rojas Michaga et al. (2022). A fractionator splits the oils into naphtha (C5-C7), kerosene
  (C8-C16) and diesel (C17-C20).
- **Fuel gas.** 3.2 % of the tail gas and the light ends fire the reformer furnace.

Core solves the material balance: five design specifications, four recycles, the reformer
equilibrium, the FT selectivity step, the hydrocracker and the furnace. `scripts/balance.py`
gives the flash splits, the duties, the temperatures and the key figures (36 values, checked by
`scripts/check_balance_scripts.py`).

## Key numbers

| | |
|---|---|
| feeds | 3017 kg/h hydrogen (100 MW LHV to the synthesis), 23.0 t/h CO2, 2.31 t/h demineralised water |
| products | 3060 kg/h kerosene, 911 kg/h diesel, 1017 kg/h naphtha: 4.99 t/h, 61.8 MW (LHV), 39.9 kt/a in 8000 h |
| carbon in the fuels | 67.0 % of the CO2's carbon (König et al.: 73.7 %); the rest leaves as fossil CO2 in the flue gas |
| fuel LHV / hydrogen LHV | 61.5 % (König et al.: 66.8 %) |
| PtL efficiency | 40.8 % with König et al.'s electrolyser (150.1 MW AC for 3.01 t/h; theirs 43.3 %): our figure, not a source's |
| electricity | 1.12 MW, 0.224 kWh per kg of fuels (mainly the recycle compressor; no CO2 compressor) |
| heat | reformer 15.3 MW radiant, FT 22.9 MW to steam; 48.4 MW rejected to cooling water (no steam user at the generic site) |

The fuel output is 9 % below König et al.'s. A fired reformer must leave its flue gas hotter than
the tubes (here 1283 K against 1173 K), and that costs purge gas and so carbon (DESIGN.md D-008,
D-010).

## LCA

The functional unit is 1 kg of kerosene. The three cuts share the burdens by energy (LHV):
kerosene 61 %, diesel 18 %, naphtha 21 %. This is the library's rule for co-produced fuels
(`lci/mappings.yaml`, `allocation.e-fuels-1`).

- **Hydrogen.** Not in core's screening; the Atlas build links both hydrogen feeds to the
  library's hydrogen-pem-electrolysis-1 (PEM water electrolysis on onshore wind, 30 bar). hydrogen-1
  (steam methane reforming) is the wrong supply for an e-fuel.
- **Linked in the Atlas build.** The CO2 to carbon-capture-1, whose dense-phase product's carbon
  is fossil. The demineralised water to demineralised-water-1. Electricity and wastewater to the
  shared entries.
- **Screening footprint.** 1.57 kg CO2-eq per kg of kerosene: the furnace's CO2 and the plant's
  electricity only. It is not a footprint of e-kerosene, because the hydrogen is missing.
- **Open inputs.** The catalysts (cobalt FT, nickel reformer, hydrocracking): no open rate read.
  Cobalt is never cut off.

## Limits

- The separators are component splits fed by an ideal flash in the script.
- The FT product is one n-alkane per cut (no pseudo-components in core, core#44), with no olefins
  or oxygenates.
- The furnace and the fractionator are concept balances.
- One steady load point.

See DESIGN.md "Core limits".
