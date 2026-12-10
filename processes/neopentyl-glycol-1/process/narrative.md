---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: ALD, title: Aldol addition and stripping, equipment: [R-101, C-101], blocks: [ALD], cases: [design]}
  - {id: HYD, title: Hydrogenation, equipment: [P-201, R-201, V-201, K-201], blocks: [HYD], cases: [design]}
  - {id: PUR, title: Caustic treatment and purification, equipment: [R-301, C-301, C-302, E-303, C-304], blocks: [PUR], cases: [design]}
#  - id: FEED
#    title: Feed and flash
#    equipment: [D-101]
#    blocks: [FL]                # blocks and steps of process/flowsheet.yaml
#    cases: [design]
#    modes: [normal, startup, shutdown]
#    loops: [FIC-101]
#    sequences: [SEQ-START]
#    interlocks: [I-01]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`, the
setpoints in `control/loops.yaml` and the trips in `control/cause-effect.yaml`.

## ALD Aldol addition and stripping

**Purpose.** Adds isobutyraldehyde to formaldehyde over triethylamine to hydroxypivaldehyde and
returns the unreacted aldehyde and free amine.
**Boundaries.** Fresh isobutyraldehyde, formalin and amine make-up, the stripper's recycle and
the recovered amine in; the crude hydroxypivaldehyde to the hydrogenation feed pump out.
**Normal operation.** Two loop reactors in series, each circulating through a cooler, hold the
design case's temperature; the feeds are ratioed to the formaldehyde (isobutyraldehyde 1.1 mol,
amine 0.04 mol per mol, DESIGN.md D-004). The stripper runs under vacuum so that its bottoms
stay cool and little ester forms; its reboiler takes LP steam raised in the hydrogenation.
**Modes.** Not defined at this stage.
**Assumptions and open points.** Per-pass conversions fitted to the patent's overall yields; a
cooling failure boils the isobutyraldehyde (D-008).

## HYD Hydrogenation

**Purpose.** Hydrogenates hydroxypivaldehyde to neopentyl glycol.
**Boundaries.** The crude and fresh hydrogen in; the hydrogenated crude and the hydrogen purge out.
**Normal operation.** The crude is pumped to the reactor pressure and fed with the cycle hydrogen
to two copper chromite trickle beds; product recycled around the first bed limits its
temperature rise, the bed's heat raises LP steam. The effluent is cooled and separated, the gas
recompressed and a small purge taken (D-005).
**Modes.** Not defined at this stage.
**Assumptions and open points.** Hydrogen ratio and purge ASSUMED; catalyst life open (D-010).

## PUR Caustic treatment and purification

**Purpose.** Frees the amine, splits the ester, removes water and light alcohols, recovers the
amine, separates the salts and distils the product.
**Boundaries.** The hydrogenated crude and caustic soda in; the recovered amine (to ALD), the
methanol-isobutanol cut, the effluent, the salt residue, the heavies and the product out.
**Normal operation.** Caustic is dosed into a stirred vessel ahead of the dewatering column on a
measured alkalinity, so that it is spent there and no free caustic reaches the hot columns; the
dewatering column's overhead goes to the amine column; the bottoms are evaporated off the salts and the glycol
is distilled under vacuum and leaves molten (D-006, D-007).
**Modes.** Not defined at this stage.
**Assumptions and open points.** All splits ASSUMED; NPG decomposes in strong base above about
120 C, so the caustic vessel stays below that and the caustic is spent before the hot columns
(D-006, O-8).
