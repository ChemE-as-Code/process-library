# Granulated ammonium nitrate by rotary drum granulation

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous plant for 500 kt/a of fertiliser-grade ammonium nitrate (AN) granules,
34.5 % N, from gaseous ammonia and 60 wt% nitric acid. It is the granulated counterpart of the
prills of [`ammonium-nitrate-1`](../ammonium-nitrate-1/) and **reuses that entry's** neutraliser,
evaporation, condensate treatment and scrubber liquor recycle. Needs cheme-as-code 1.18.0.

## The process

- **Neutralisation and evaporation (R-101, E-201), as ammonium-nitrate-1.** The heat of reaction
  concentrates the solution to 95 wt%. There is no final concentrator and no imported steam.
- **Granulation (G-401).** The solution is sprayed on dry recycled solids in a rotary drum at
  115 degC, with magnesium sulfate as granulation aid and stabiliser. A drum was chosen over a pan
  or a fluidised bed because, after one source, it takes the 95 wt% solution as it is, while those
  need a 98 to 99.5 % melt. Another source contradicts this for drums (see Limitations).
- **Drying, screening, recycle (DR-401, SCR-401, CR-401).** The cooler's warm air dries the
  granules. Crushed oversize, fines and some on-size granules return: 1.75 kg per kg of product.
- **Cooling and coating (CL-401, CO-401).** A fluidised bed cools the product to 40 degC; clay is
  the coating.
- **Off-gas (CY-401, S-301).** Cyclones return 95 % of the dust. A scrubber acidified with nitric
  acid cleans the gas; its liquor goes back to the evaporator.

## Key numbers (per t of granules, 98.5 wt% NH4NO3)

| | |
|---|---|
| ammonia | 210 kg (213.0 kg per t NH4NO3; BREF, new plants: 213) |
| nitric acid 60 wt% | 1292 kg (787 kg HNO3 per t NH4NO3; BREF: 789) |
| magnesium sulfate monohydrate | 11.5 kg (ASSUMED) |
| coating clay | 2.0 kg (ASSUMED) |
| steam | none (EFMA: 0 to 50 kg/t) |
| electricity | 35.8 kWh, of which 17.3 are ASSUMED solids drives (EFMA, new solid AN plant: 25 to 60) |
| cooling water | 205 kWh |
| effluent to treatment | 0.37 t, 1.6 g N (EFMA, new plants: at most 0.2 kg N/t) |
| dust to air | 97 g, 30 mg/Nm3 (EFMA: at most 0.5 kg/t in total) |
| ammonia to air | 162 g, 50 mg/Nm3 (EFMA: at most 0.2 kg/t in total) |

## Limitations

**The sources disagree on the drum's feed.** A licensor's paper (Uhde, 2002) puts drums among the
processes on 94 to 96.5 % solution; US EPA's AP-42 background report says they spray a 99.0 to
99.8 % melt. This design ASSUMES the former. If the latter holds, it needs a final concentrator and
imported steam, and the reason for choosing the drum is gone (DESIGN.md D-001).

**Transferred from other plants, ASSUMED**: the dust before the cyclones, 146 kg/t, is EPA's factor
for melt-fed drums. The cyclone return (95 %), the temperature guides for solution and granulation
and the use of the cooler's air for drying come from Uhde's pugmill plant for calcium ammonium
nitrate (CAN), not from an AN drum. Autothermal drying is claimed in the sources for nearly all CAN
grades; for straight AN it rests on this entry's own heat balance.

**ASSUMED**: the capacity and operating hours; the amounts of magnesium sulfate and clay; the
granules' moisture; the temperatures of the dryer and the cooler; the fans' pressure drop and the
power of the drums, conveyors, screens and crushers; the strength of the scrubber liquor; that a
drum on 95 % solution falls under EFMA's 30 and 50 mg/Nm3, not its stricter levels for molten AN.

**From the literature, not plant data**: the recycle ratio (a licensor's range of 1.5 to 2), the
oversize share (one patent) and the dust factors (old US tests).

**OPEN**: the drum's feed strength; data of a real AN drum granulation loop; whether this composition passes the detonation
test and the caking requirements of a fertiliser grade; a background for magnesium sulfate (a gap in
the LCI); N2O from decomposition. AP-42 section 8.3 itself and the JRC's English BREF could not be
reached; the AP-42 background report and the BREF's Spanish edition were read.

**Not modelled**: particle sizes (the screens are a splitter) and the stability of the recycle loop.

## Hazards

AN is an oxidiser that decomposes above its melting point and can explode when confined or
contaminated. The recycle loop adds its own risks: contaminants accumulate, and crusher, elevators
and deposits can heat AN locally. DESIGN.md D-009 lists the safeguards; no HAZOP has been done.

## Where to look

- `DESIGN.md`: sources, decisions D-001 to D-010, limits L-1 to L-4, open inputs.
- `process/flowsheet.yaml`; the BFD and PFD are generated from it (`cheme process build`).
- `scripts/balance.py` (`cheme run scripts/balance.py`): the duties and heat balances.
- `lca/`: the generated inventory and dataset.
