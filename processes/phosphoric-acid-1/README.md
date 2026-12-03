# Phosphoric acid by the wet dihydrate process

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Concept-stage engineering project (Tier 2): merchant-grade phosphoric acid (54 % P2O5) from
phosphate rock and sulfuric acid by the dihydrate process, 1000 t/d P2O5. The flowsheet's balance
is solved by cheme-as-code; the LCI is generated from it. Issue #612 upgraded the former
manifest-only entry in place (DESIGN.md D-012).

## The process

1. **Rock** (D-003): Moroccan (Khouribga) rock as five minerals fitted to the LVIC-AAF BREF's
   analysis: fluorapatite, fluorite, calcite, quartz and an inert gangue (33.4 % P2O5, 4.0 % F,
   4.5 % CO2). Ground dry in a ball mill.
2. **Attack** (D-004 to D-006): with 98.5 % sulfuric acid from `sulfuric-acid-1` and the return
   acid at 75 C and 28 % P2O5; the calcium sulfate crystallises as the dihydrate. A vacuum flash
   cooler removes the reaction heat. The off-gas (the carbonate's CO2, 5 % of the fluorine) is
   scrubbed with water to 40 g F per t P2O5.
3. **Filtration** (D-004, D-005): a vacuum filter with two counter-current washes; part of the
   first filtrate and the first wash filtrate return to the attack. P2O5 efficiency 96.0 %.
4. **Phosphogypsum** (D-010): 5.0 t dry per t P2O5, with 25 % moisture, to a lined stack with a
   closed water loop; the condensates and the scrubber liquor go to the stack's pond water.
5. **Concentration** (D-007, D-008): a forced-circulation vacuum evaporator on 300 kPa(a) steam
   takes the 28 % filter acid to 54 % P2O5; the fluorine it drives off is scrubbed to 20 %
   fluosilicic acid, a co-product.

Per t of P2O5: 3.12 t rock, 2.66 t H2SO4 (as 100 %), 5.4 t wash water, 180 kWh, 1.84 t steam,
1.79 MWh to cooling water, 140 kg CO2 from the rock, 46.6 kg H2SiF6. The LCI is per kg of
merchant acid (0.54 kg P2O5).

## Files

| file | what |
|---|---|
| `process/design-basis.yaml` | capacity, feeds, products, utilities, assumptions |
| `process/materials.yaml`, `process/reactions.yaml` | the 14 components, the rock template, the seven reactions with their sourced conversions and heats |
| `process/flowsheet.yaml` | 4 blocks, 24 steps, 40 streams, 6 design specifications, 2 tears; `cheme process build` draws the BFD and PFD |
| `scripts/balance.py` | the energy balance: the flash cooler's evaporation, the steam, the condensers, the power (`cheme run scripts/balance.py`) |
| `lca/lca.yaml`, `lca/mappings.yaml` | goal and scope of the LCI and its links; `cheme assess lca --write` writes `lca/dataset.yaml` and the rest |
| `DESIGN.md` | sources, decisions D-001 to D-014, core limits L-1 to L-6, open inputs |

## What is weak

- **The rock is a model** (D-003): sedimentary francolite written as fluorapatite, calcite and
  fluorite; 51.2 % CaO against 50.6 %; the SO3, Al, Fe and Mg are inert. The losses and the
  fluorine split are ASSUMED shares chosen to match the sources' ranges and distribution (D-005,
  D-006).
- **No property package** for the acid slurry (L-2): the filter and the separators are specified;
  the energy balance leaves out the heats of solution and of concentration, so the steam (1.84 t
  per t P2O5) is a lower estimate.
- **Fluosilicic acid** 46.6 kg per t P2O5 is above EFMA's normal 20-30 kg (D-013): the sources'
  distribution and scrubber recovery together give more than its yield range.
- **Gaps** (D-010, D-011): the phosphate rock and the phosphogypsum stack with its pond water
  have no background; the rock's cadmium and radionuclides are not modelled.

## Linking

`feed:ACID` links `sulfuric-acid-1`. No library plant consumes merchant phosphoric acid yet
(D-014): `npk-fertilizers-1` is the nitrophosphate route; `ethanol-1`'s catalyst acid is kept
unlinked on purpose.
