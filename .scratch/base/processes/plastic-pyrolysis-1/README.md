# Plastic waste pyrolysis to raw pyrolysis oil

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of one line that turns sorted mixed polyolefin packaging waste into raw
(not upgraded) pyrolysis oil: 5 t/h of bales, a balanced flowsheet solved by
[cheme-as-code](https://github.com/ChemE-as-Code/core) 1.13, an energy balance from a balance
script, and a preliminary life cycle inventory per kg of oil. After upgrading, the oil is a
naphtha substitute in steam crackers, which is how this entry feeds `ethylene` in
`coverage.yaml`. Decisions and sources: [DESIGN.md](DESIGN.md).

## The process

1. **Feed.** Bales of the DKR 323-2 fraction (flexible and rigid PE/PP packaging): 63.5 wt% PE,
   25.5 % PP, 3 % PET, 1 % PVC, 2 % inerts, 5 % water. The polyolefins are 93.7 % of the dry
   matter, inside the specification's 90 % purity.
2. **Pretreatment.** A bale breaker and shredder, then a belt dryer heated by the furnace's flue
   gas, down to 0.5 % water.
3. **Extruder.** It melts the flakes to 573 K. Its degassing zone draws off the remaining water
   and the HCl that 90 % of the PVC gives off, and sends them to the scrubber.
4. **Rotary kiln at 475 degC.** The kiln is indirectly fired. The char and the inerts leave
   through a water-cooled screw under nitrogen.
5. **Condensers.** A hot condenser at 573 K sends the wax back to the kiln until it cracks. A
   water-cooled condenser then gives the raw oil at 313 K.
6. **Gas.** A pH-controlled caustic scrubber washes the gas and the extruder vent. A third of the
   clean gas fires the kiln, with air preheated to 573 K. The rest is exported.

## Key numbers (per kg of raw oil)

| | value | open reference |
|---|---|---|
| raw oil per kg of dry feed | 0.690 kg | JRC 2026: 67-71 % (69 %), the design value |
| raw oil per kg of bales as received | 0.656 kg | US survey 0.60-0.80 (after upgrading): inside |
| gas, without the nitrogen, per kg of dry feed | 0.275 kg | Petrik et al. 2024 (DKR-350, fluidised bed): 0.254 unwashed, 0.283 washed |
| char per kg of dry feed | 0.029 kg | Petrik et al. 2024: solids 0.066 (DKR-350 with PET and paper) |
| gas exported | 0.277 kg (LHV 46.4 MJ/kg) | |
| fuel fired in the kiln furnace | 10.4 % of the feed's LHV (12.5 % with the extruder's melt heat) | JRC 2026: about 10 % in real reactors; Petrik et al. 2024 assumed 15 % |
| the plastic's physical heat demand (model) | 5.5 % of the feed's LHV (4.9 % without the wax reflux) | JRC 2026 / Netsch et al. 2024: 4-6 % |
| electricity | 0.525 kWh | US survey 0.429 (with upgrading) |
| fossil CO2 from the furnace | 0.379 kg (unallocated) | |
| chlorine in the oil | 173 mg/kg (ASSUMED 2 % of the feed's Cl) | Genuino et al. 2022: above 150 ppm (washed DKR-350) |
| caustic 50 wt% / nitrogen / water | 19.5 / 15 / 139 g | |

The LCI allocates by energy (LHV) between the oil and the exported gas: 76.6 % goes to the oil.
The screening carbon footprint is 0.291 kg CO2-eq per kg of oil. It counts the furnace's CO2 only
and leaves every purchased input as a gap (`lca/results.md`). The Atlas build links the caustic
to chlor-alkali-1 and the nitrogen to asu-1.

## Convention: the waste is burden-free

The library's cut-off model (docs/system-model.md section 3) lets the sorted bales enter without
burden, as waste-incineration-1 takes its waste. The cut-off point is the sorted bale at the
plant gate: collection and sorting stay with the waste system. Whether sorting should instead be
carried by the recycled material is an open maintainer decision (DESIGN.md D-002).

## What is weak

- **The yield is one consolidated value.** The split of the rest into gas, wax and char comes
  from other feeds and reactors. The gas composition comes from DKR-350, a mixed waste. PE and
  PP take the same product slate (D-005).
- **The oil is one lump, C16H27.** The condensers are sharp splits, and their duties use
  surrogate compounds (core cannot flash the lumps).
- **The kiln's heat reads JRC's "close to 10 %" of the feed's LHV.** Against the model's own
  physical demand, this leaves 2.8 MW of kiln losses as the closing term (D-008).
- **The feed has no paper, other plastics, additives or real metals.** Real bales give more char
  and CO, and oxygen and nitrogen in the oil (D-003).
- **Not counted.** Washing, NOx and CO of the burners, start-up gas, dust and odour of the dryer,
  fugitives, and the char's fate (a gap). The full list is in `lca/lca.yaml` (D-011).
- **Concept stage only.** There are no P&IDs, layout, HAZOP or cost. The hazards are listed in
  DESIGN.md D-010: flammable gas, HCl, char self-heating and dust, and two more:
  - The hot wax (573 K) and the kiln vapour (748 K) are above their auto-ignition temperatures.
    A leak there ignites without an ignition source, so the hot section relies on leak-tight
    design and fire protection.
  - The extruder's degassing vent runs under suction and joins the fuel gas in the scrubber,
    so air can get into the fuel-gas system. The concept answer is a nitrogen sweep at the
    vent and an O2 analyser with a trip to the flare. A separate vent scrubber is the
    alternative to compare.

## Files

- `process/`: the design basis, materials, reactions and flowsheet. `BFD.xml` and `PFD.xml` are
  built from them.
- `scripts/balance.py`: the cracking stoichiometry and the energy side. Run it with `cheme run
  scripts/balance.py`.
- `lca/`: the goal and scope and the Atlas mappings. `cheme assess lca --write` writes the
  dataset and the results.
- `DESIGN.md`: sources, decisions D-001 to D-014, core limits L-1 to L-4 and open inputs.
