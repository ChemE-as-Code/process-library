---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: OXI, title: Oxidation, blocks: [OXI], cases: [design], modes: [normal]}
  - {id: CWS, title: Concentration and wash, blocks: [CWS], cases: [design], modes: [normal]}
  - {id: EPX, title: Epoxidation and propylene recycle, blocks: [EPX], cases: [design], modes: [normal]}
  - {id: POR, title: Propylene oxide purification, blocks: [POR], cases: [design], modes: [normal]}
  - {id: EBR, title: Ethylbenzene recovery, blocks: [EBR], cases: [design], modes: [normal]}
  - {id: DHY, title: Dehydration and styrene, blocks: [DHY], cases: [design], modes: [normal]}
  - {id: HYD, title: Acetophenone hydrogenation, blocks: [HYD], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## OXI Oxidation

**Purpose.** Make ethylbenzene hydroperoxide with air at a low conversion per pass (D-003).

**Normal operation.**
1. Fresh and recycled ethylbenzene enter R-101. K-101 blows air through its zones, whose
   temperature falls along the reactor.
2. The off-gas is cooled against the feed, on cooling water and on chilled water. The condensed
   ethylbenzene returns and the water is decanted.
3. An adsorber takes the last ethylbenzene. X-101 burns the rest over a catalyst.

**Open points.** Oxygen in the off-gas and the hold-up of hydroperoxide are hazards (D-013).

## CWS Concentration and wash

**Purpose.** Raise the hydroperoxide from about 12 to 35 wt% and take out the acids (D-004).

**Normal operation.**
1. The hot peroxidate flashes into C-201 under vacuum. The ethylbenzene overhead is recycled.
2. The bottoms are cooled, mixed with caustic and water, and settled in V-201.
3. The aqueous phase goes to waste water treatment.

## EPX Epoxidation and propylene recycle

**Purpose.** Turn propylene and hydroperoxide into propylene oxide and 1-phenylethanol (D-005).

**Normal operation.**
1. The concentrate is pumped to 4.2 MPa(a) with 11 mol of propylene per mol of hydroperoxide.
2. It passes the cooled catalyst beds of R-301.
3. C-301 and C-302 take off the propylene. K-301 compresses the low-pressure part and E-301
   condenses both on cooling water.
4. The oxygen formed gathers in E-301's drum. E-302 cools the drum vapour to 300 K on chilled water
   and returns its condensate; the oxygen leaves as a small vent with some propylene (D-006).

## POR Propylene oxide purification

**Purpose.** Separate the propylene oxide from the ethylbenzene and purify it (D-007).

**Normal operation.**
1. C-303 takes the propylene oxide and the water overhead.
2. C-304, which stands for a train of extractive columns, gives the product and an aqueous cut.
3. The product is cooled on cooling water and then, in E-303, on chilled water to 298 K.

## EBR Ethylbenzene recovery

**Purpose.** Return the ethylbenzene and prepare the dehydration feed (D-008).

**Normal operation.**
1. C-401 takes the ethylbenzene overhead under vacuum; it returns to R-101.
2. C-402 distils 1-phenylethanol and acetophenone off the heavies, which go to fuel.

## DHY Dehydration and styrene

**Purpose.** Make and purify styrene (D-008).

**Normal operation.**
1. The feed is heated by the reactor effluent, then vaporised in the fired heater H-501.
2. R-501 dehydrates the 1-phenylethanol over alumina at 300 °C.
3. The effluent is condensed and the water decanted.
4. C-501 takes the styrene overhead under vacuum. C-502 recovers the acetophenone.

**Open points.** Styrene polymerises when hot; the inhibitor is not modelled (L-4).

## HYD Acetophenone hydrogenation

**Purpose.** Turn the acetophenone back into 1-phenylethanol (D-009).

**Normal operation.**
1. The acetophenone passes R-601 with hydrogen from hydrogen-1.
2. V-601 separates the excess hydrogen, which goes to fuel gas. The liquid returns to C-401.
