# Pressure-sensitive adhesive formulation

[Issue #968](https://github.com/ChemE-as-Code/process-library/issues/968) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
Industrial deployment. No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation.** Model a solvent-free hot-melt pressure-sensitive adhesive (PSA)
sold in wrapped blocks to packaging-tape coaters. Patent [A] describes continuous
twin-screw mixing as normal commercial practice. Use batch mixing for the
reference case because [A, Example 13] links a complete recipe to melt viscosity and tests on
oriented polypropylene tape. The main scale-up question is how much mixing
power and cooling the formulator needs per tonne of saleable blocks.

**ASSUMED** marks design choices, *calculated* denotes arithmetic and **OPEN**
marks missing evidence. Letters refer to the [source register](#source-register).

## Routes and demonstrated scale

| Route | Demonstration | Decision |
| --- | --- | --- |
| Hot melt from styrene–isoprene–styrene (SIS), styrene–butadiene–styrene (SBS), tackifiers, oil and antioxidant | Laboratory blend in a 4 L blender [A, Examples 11–13]. Patent [A] describes continuous twin-screw mixing as normal commercial practice. Henkel identifies an industrial plant in Guadalupe, Mexico designed for both pressure-sensitive and other hot melts [S]. | Select the batch trial because it reports both formulation and performance. The plant announcement establishes industrial scale only. Its recipe, mixer and PSA capacity remain **OPEN**. |
| Solvent-borne acrylic | Bench samples of acrylic solution with acid and/or aluminium cross-linker [B, Example 1, A.4]. The 1 L flask in A.1 is for polymer synthesis. | Separate case buying polymer solution. Account for solvent shipped and establish when to add cross-linker. |
| Waterborne acrylic emulsion | Laboratory premix with 100 g of N-580 plus wetting agent, stabiliser and defoamer [C, Example 1, Premix 2]. [D, Example 2] identifies the emulsion and tests tackified blends. | Separate case buying latex. Track water and dry solids separately. Industrial blend throughput for both acrylic cases is **OPEN**. |

## Basis and boundary

**ASSUMED** basis is one tonne of net adhesive at the formulator's gate.
Receive, store and weigh purchased ingredients, melt blend, filter, cast,
cool, wrap and pack. Block finishing and filtration are **ASSUMED** because
[A] takes the melt directly to a coating trial. Count wrapping separately
from adhesive. Track filter residue, off-grade blocks and captured or vented
fumes as potential outputs. Ingredient manufacture is upstream.

The [tape line](1685-pressure-sensitive-tapes.md) buys the solid. Both entries
would share a product identifier, composition, delivery state and mass basis
(kg of net solid PSA). Link the coater's purchased mass to this output once.
Remelting, coating, drying, laminating, chilling the web, winding, slitting
and packing tape all belong downstream. Confirm viscosity compatibility before
substituting this grade for the tape brief's generic adhesive.

## Recipe and balance

**ASSUMED** full retention for the initial balance. For each ingredient,
divide its mass parts in [A, Table 2, Example 13] by their *calculated* sum
of 221 and multiply by the net product mass. Grade identities follow the
materials list preceding Examples 1–10 in [A].

| Purchased ingredient | Mass % (*calculated*) | kg/t (*calculated*) |
| --- | ---: | ---: |
| SIS, Vector 4111 | 31.674 | 316.74 |
| SBS, Vector 8508 | 13.575 | 135.75 |
| Petroleum tackifier, ECR 373 | 13.575 | 135.75 |
| Hydrocarbon tackifier, Escorez 2203 | 36.199 | 361.99 |
| Paraffinic extender oil, Flexon 876 | 4.525 | 45.25 |
| Phenolic antioxidant, Irganox 1076 | 0.452 | 4.52 |
| **Total** | **100.000** | **1,000.00** |

**Mixing.** The reference batch uses a 4 L blender at 145 °C for 45 min
[A, Examples 11–13]. The patent gives a general mixing range of 130–180 °C.
For batch mixing, charge both polymers with 20% of the tackifier, gradually
add the remaining tackifier, then add the oil and antioxidant [A, mixing
description immediately before the Examples].

In the same passage, [A] reports that most commercial manufacturers use a
continuous twin-screw extruder with a typical total mixing time (residence
time) of 1.5–2.0 min. They melt the elastomers first, normally blending in
the antioxidant at this stage, then add the tackifiers followed by the oil.
This is the patent's account of commercial practice, not Henkel plant data.
Industrial mixer geometry, batch cycle time, inert blanketing and specific
electricity, heating and cooling demands are **OPEN**.

**Grade targets (ASSUMED adoption of trial results).** Aim for melt viscosity
of 60,000 mPa·s at 175 °C after 2 h [A, Table 2, Example 13, viscosity row
and ASTM D-3236 method]. The table abbreviates the unit as mPa, interpreted
here as dynamic viscosity. For qualification on coated film, compare initial
steel peel of 5.53 N/cm and room-temperature steel loop tack of 22.1 N per
25 mm [A, same column, initial peel and loop tack rows]. These depend on
the coating trial. Commercial acceptance limits remain **OPEN**.

## Life-cycle inventory gaps

- `styrene-1` and `butadiene-1` supply upstream monomers. `polystyrene-1`
  produces homopolymer and cannot supply either triblock. Both purchased
  triblock grades need inventories, including the isoprene supply for SIS.
- `lube-base-oils-1` supplies base oils. Equivalence to the extender grade
  needs verification before using it as a proxy.
- The [hydrocarbon resins](1523-hydrocarbon-resins.md) and
  [antioxidant 1076](853-antioxidant-1076.md) briefs identify future
  suppliers. Both tackifier grades and the antioxidant still need inventories.

## Source register

- [A] [US6384138B1, Hot melt pressure sensitive adhesive composition](https://patents.google.com/patent/US6384138B1/en), materials and test methods, Examples 11–13 and Table 2.
- [B] [EP0629639A1, Self-crosslinking solvent borne pressure sensitive adhesives](https://patents.google.com/patent/EP0629639A1/en), Example 1, equipment and testing.
- [C] [US20020004551A1, Premixes and method of preparing adhesives and caulks from premixes](https://patents.google.com/patent/US20020004551A1/en), Example 1.
- [D] [US5656698A, Aromatic tackifier resin](https://patents.google.com/patent/US5656698A/en), Example 2 and Table IV.
- [S] [Henkel opens new adhesives plant in Mexico](https://www.henkel.com/press-and-media/press-releases-and-kits/2022-06-24-henkel-opens-new-adhesives-plant-in-mexico-1686990), opening paragraph, scale only.

## Open points

Obtain a formulator's batch record and utility readings covering mixing
through packing. Measure saleable yield, rework, purge losses and emissions
over grade changes. Confirm block size, wrapping material and whether the
coater removes the wrap before melting.
