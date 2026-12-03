# Crude oil atmospheric and vacuum distillation

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

The first separation of a refinery, as a continuous concept-stage design: 1000 t/h (8 Mt/a) of
Johan Sverdrup crude is desalted, heated and split in an atmospheric column into LPG, naphtha,
kerosene, gas oil and atmospheric residue, and the residue in a vacuum column into vacuum gas oil
and vacuum residue. Every crude passes through such a unit; this is the route, and the only one.

## How it is built

- `process/flowsheet.yaml`, four blocks: desalting and cold preheat (charge pump, cold preheat
  train, desalter at 145 degC with 8.5 % v/v wash water, booster pump); atmospheric distillation
  (hot preheat train to 280 degC, crude heater to 350 degC, column at 1 barg with kerosene and gas
  oil side strippers, three pumparounds, overhead condensers and product coolers); overhead and
  stabiliser (three-phase reflux drum, off-gas compressor, debutaniser); vacuum distillation
  (residue pump, vacuum heater to 400 degC, wet column at 70 mbar with two pumparounds, steam
  ejectors with condensers). BFD and PFD are generated from it (`cheme process build`).
- The crude is 32 defined surrogate lumps (`process/materials.yaml`), a few per cut, fitted to the
  TotalEnergies assay's yields, type analyses, sulfur and nitrogen; the gas oil lumps are
  hydrotreating-1's. Core takes no pseudocomponents in a flowsheet (DESIGN.md D-003, L-1).
- `cheme process propagate` solves the material balance: every column and drum is a component split
  (each lump leaves in its own cut, at the REF BREF's cut points of 180, 240 and 360 degC and 560
  degC for the vacuum gas oil), and two design specifications set the heaters' air.
- `scripts/balance.py` gives the crude composition, wash water and steam, the temperatures, the
  heat recovery, every duty and power and the heater fuels (balance-output contract, checked by
  `scripts/check_balance_scripts.py`).
- `lca/lca.yaml` and `cheme assess lca --write` give the preliminary LCI, `lca/dataset.yaml`, per
  kg of gas oil, the six cuts allocated by energy.

## Key numbers (per t of crude as received)

| | Tier 2 | source or basis |
|---|---|---|
| LPG / naphtha / kerosene | 21 / 144 / 82 kg | assay TBP yields (LPG with the crude's ethane) |
| gas oil / vacuum gas oil / vacuum residue | 227 / 316 / 209 kg | assay TBP yields |
| sulfur of gas oil / vacuum gas oil / residue | 0.49 / 1.00 / 1.84 wt-% | assay |
| preheat temperature | 280 degC | heat recovery with 30 K approach |
| heater fuel (LHV) | 333 MJ crude heater, 159 MJ vacuum heater (303 MJ/t residue) | energy balance; REF BREF 400-680 and 400-800 MJ/t |
| electricity | 4.2 kWh | drives modelled; crude unit below the REF BREF's 4-6 kWh/t |
| steam | 38 kg | PRELIM stripping ratios, ejectors ASSUMED |
| CO2 | 27 kg | natural gas burnt completely |
| brine / sour water | 95 / 41 kg | desalter, reflux drum, ejectors |
| cooling water / air coolers | 38 / 70 kWh | heat not recovered |

## What is weak

- **One crude, sharp cuts.** Johan Sverdrup is a medium, slightly sour North Sea crude; every cut
  moves with the crude. The assay's TBP yields are taken as the plant's yields, without overlap
  between cuts and without thermal cracking (no fuel gas, no H2S, no non-condensables).
- **Surrogates.** The lumps carry each cut's mass, hydrogen, sulfur and nitrogen, not its volatility
  or density, so the vaporised share at each heater outlet is a design choice (distillates plus 3 %
  overflash; the vacuum gas oil), not a flash result. The hydrogen of the kerosene, vacuum gas oil
  and residue is ASSUMED (inside PRELIM's ranges).
- **Energy below the REF BREF.** A clean design case without heat losses or fouling: the heater fuel
  (492 MJ/t in all), the crude unit's electricity (3.1 kWh/t) and steam (19 kg/t) lie below the
  REF BREF's ranges, whose data are from 1999 to 2001. `lca/lca.yaml` records each gap as a cut-off
  with its size (DESIGN.md D-013); the benchmarks against the one plant of REF BREF Table 3.78 are
  explained there.
- **Assumed design values**: pumparound shares and temperatures, draw and rundown temperatures,
  reflux ratios, the stabiliser split, the ejector steam, the 30 K approach (DESIGN.md D-006 to
  D-010).
- **Heater fuel** is natural gas, taken as methane, as in hydrotreating-1; refinery fuel gas in
  practice, which the library does not produce.
- Not counted: overhead corrosion chemicals and caustic (no amount in the sources), fugitive
  hydrocarbons (no P&ID count; the REF BREF's range is in the exclusion), the clean-out sludges'
  treatment (cut off with amounts), decoking and relief.

## Linking

Products carry the registry slugs `liquefied-petroleum-gas`, `naphtha`, `kerosene`, `gas-oil`,
`vacuum-gas-oil`, `vacuum-residue`, and the feed `crude-oil`; their keys in `lca/dataset.yaml`
(`product:gas-oil`, `product:vacuum-gas-oil`, ...) are those of the Tier 1 datasets. The Tier 1
datasets in `lca/datasets/` are superseded and kept only while `hydrotreating-1` (gas oil) and
`fcc-1` and `hydrocracking-1` (vacuum gas oil) link them by path; each needs its path changed to
`lca/dataset.yaml` (DESIGN.md D-014). `catalytic-reforming-1` does not take this naphtha: it needs
hydrotreated heavy naphtha, another grade. Crude oil is a reported gap.

See `DESIGN.md` for every decision and source.
