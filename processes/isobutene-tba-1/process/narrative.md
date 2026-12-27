---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Dehydration
    equipment: [E-101, R-101]
    blocks: [RXN]
    cases: [design]
    modes: [normal]
  - id: IBR
    title: Isobutene recovery
    equipment: [C-401, V-131, C-1601]
    blocks: [IBR]
    cases: [design]
    modes: [normal]
  - id: WTR
    title: C8 and water removal
    equipment: [C-601, C-901, E-901]
    blocks: [WTR]
    cases: [design]
    modes: [normal]
unresolved:
  - "No control loops, sequences or interlocks are drafted yet (concept stage, no P&ID): startup, shutdown and turndown are not described."
---

# Process narrative

> PROPOSED. This narrative describes the intended operation. It is not approved for
> implementation; its review status comes from the records in `reviews/`.

Do not repeat values here: refer to the operating case in `process/flowsheet.yaml`. No loops,
sequences or trips exist yet at the concept stage.

## RXN Dehydration

**Purpose.** Split tert-butanol into isobutene and water over a fixed bed of strongly acidic
ion-exchange resin.

**Boundaries.** From the fresh tert-butanol (S1) and the wet tert-butanol recycle of the
azeotrope column (S14) to the reactor effluent (S4) let down into the isobutene column.

**Normal operation.** The two liquids are mixed, pumped to the reactor pressure and preheated with
LP steam in E-101. R-101 runs in the liquid phase only, its pressure held above the effluent's
bubble pressure so that no isobutene flashes in the bed; the endothermic reaction is heated with
LP steam so that the bed stays near its inlet temperature. About a quarter of the tert-butanol is
converted per pass; the rest is recycled. A small part of the isobutene dimerises to C8 olefins.

**Modes.** Only normal operation is described. The resin is replaced at intervals (DESIGN.md I-04).

**Assumptions and open points.** The conversion is that of one patent example, which the patent
labels prophetic (DESIGN.md D-004, I-07).
The resin volume and life are not designed (I-04).

## IBR Isobutene recovery

**Purpose.** Take the isobutene out of the reactor effluent and dry it to the product
specification.

**Boundaries.** From the reactor effluent (S4) to the product (S9), the decanter's water phase
(S10) and the isobutene column's bottoms (S11).

**Normal operation.** C-401 takes isobutene with a little water overhead at about 6 bar(a). Its
condensate separates in the decanter V-131: the water phase goes to the wastewater, the
isobutene phase to the drying column C-1601. C-1601 strips the dissolved water overhead as the
water/isobutene azeotrope, which returns to the decanter; the dry isobutene leaves its bottom as
the liquid product.

**Modes.** Only normal operation is described.

**Assumptions and open points.** The splits are component splits with ASSUMED shares; C-401's
reflux follows the patent's prophetic example; C-1601 takes 22 % of its isobutene overhead so that
its overhead stays below the water/isobutene hetero-azeotrope (DESIGN.md D-005, D-006, D-008, I-01).

## WTR C8 and water removal

**Purpose.** Purge the C8 by-products, recover the unconverted tert-butanol for the reactor and
reject the water of reaction.

**Boundaries.** From the isobutene column's bottoms (S11) to the C8 purge (S12), the recycle
(S14) and the wastewater (S17).

**Normal operation.** C-601 takes the C8 olefins overhead with some tert-butanol and water as a
small purge to incineration. C-901 near atmospheric pressure takes wet tert-butanol, near the
tert-butanol/water azeotrope, overhead back to the reactor and leaves the water at its bottom;
that water joins the decanter's water phase and is cooled in E-901 before treatment.

**Modes.** Only normal operation is described.

**Assumptions and open points.** C-901's boil-up is 1.3 times a pinch minimum on modified UNIFAC
(Dortmund), whose behaviour in the water-rich region is uncertain (DESIGN.md D-008, I-02). No heat
integration (I-03).
