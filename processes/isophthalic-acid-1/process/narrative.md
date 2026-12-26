---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: OXR, title: Oxidation, blocks: [OXR], cases: [design], modes: [normal]}
  - {id: CRY, title: Crude acid recovery, blocks: [CRY], cases: [design], modes: [normal]}
  - {id: SOL, title: Solvent recovery, blocks: [SOL], cases: [design], modes: [normal]}
  - {id: OGT, title: Off-gas treatment, blocks: [OGT], cases: [design], modes: [normal]}
  - {id: PUR, title: Purification, blocks: [PUR], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## OXR Oxidation

**Purpose.** Oxidise m-xylene with air to isophthalic acid in acetic acid (DESIGN.md D-004).

**Normal operation.**
1. The m-xylene, the acetic acid and hydrobromic acid make-ups, the recycled mother liquor with the
   catalyst and the recovered acetic acid are mixed and pumped to R-101.
2. K-101 compresses the air in three stages, helped by the off-gas expander on its shaft; E-104 and
   E-105 cool the air between the stages with cooling water. The air rate holds the oxygen in the
   off-gas (D-010).
3. The reaction heat boils the solvent. The overhead condensers raise LP steam and return most of
   the condensate; a water-rich part is drawn to the solvent recovery to hold the water in the
   reactor.

## CRY Crude acid recovery

**Purpose.** Crystallise, filter and dry the crude acid and return the catalyst (D-005).

**Normal operation.**
1. The slurry is flashed in three crystallisers. The last runs under vacuum, because isophthalic
   acid stays dissolved in warm acetic acid to a far larger extent than terephthalic acid.
2. A vacuum filter separates the cake, which a steam-tube dryer dries.
3. Most of the mother liquor returns to the reactor; a purge goes to the residue still.
   E-202 boils off nearly all of its solvent on LP steam, and the finisher E-203 the rest on hot oil,
   because the residue boils above the steam's temperature. The residue carries the by-products, the
   dissolved acid and the catalyst metals.

## SOL Solvent recovery

**Purpose.** Recover the acetic acid from the off-gas and take out the reaction water (D-005).

**Normal operation.**
1. The off-gas leaves the trim condensers saturated with water and acetic acid. The absorber A-101
   washes it with water under pressure; it leaves saturated with water, about 2 K colder.
2. C-301 dehydrates the condensate draw, the dryer and still vapours and the absorber liquor with
   n-propyl acetate as entrainer. The water leaves from the decanter; the acid returns to the
   reactor.

## OGT Off-gas treatment

**Purpose.** Destroy CO, methyl acetate and methyl bromide and recover the off-gas's pressure energy
(D-007).

**Normal operation.** The gas is preheated, passes the catalytic oxidiser R-102, drives the expander
X-101, is cooled from 385 to 323 K on cooling water in E-106 and is scrubbed with caustic in S-101
before the stack.

## PUR Purification

**Purpose.** Bring the 3-carboxybenzaldehyde below the comonomer grade's limit (D-006).

**Normal operation.**
1. The crude acid is slurried in water and recycled mother liquor, then heated by the crystallisers'
   flash vapour and by hot oil until all of it is dissolved.
2. R-401 hydrogenates the 3-carboxybenzaldehyde to m-toluic acid, which stays in the water when the
   acid crystallises.
3. Three flash crystallisers cool the solution; the product is filtered and dried.
4. A quarter of the mother liquor returns to the slurry drum. The rest heats the fresh water and
   goes to wastewater treatment.

**Open points.** The solubility of m-toluic acid in the mother liquor limits its recycle; no data
were read (D-006). Isophthalic acid crystallises in E-402 as the mother liquor cools.
