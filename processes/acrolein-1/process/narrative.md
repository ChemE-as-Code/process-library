---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: RXN, title: "Air, recycle gas and propylene oxidation", equipment: [K-101, K-102, R-101], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: QCH, title: Gas cooling and acid quench, equipment: [E-201, C-201], blocks: [QCH], cases: [design], modes: [normal]}
  - {id: ABS, title: Acrolein absorption and off-gas split, equipment: [C-301], blocks: [ABS], cases: [design], modes: [normal]}
  - {id: REC, title: "Desorption, rectification and the lean-water loop", equipment: [E-401, C-401, E-402, C-402], blocks: [REC], cases: [design], modes: [normal]}
  - {id: TOX, title: Thermal oxidation, equipment: [X-501], blocks: [TOX], cases: [design], modes: [normal]}
  - {id: INC, title: Acid-water incineration, equipment: [K-501, X-502], blocks: [INC], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## RXN Air, recycle gas and propylene oxidation

**Purpose.** Oxidises propylene to acrolein over a Bi-Mo mixed oxide.
**Boundaries.** From the propylene (S1), air (S2), process steam (S4) and recycle gas (S12) to
the reaction gas (S7) and the let-down steam to the recovery's reboilers (Q6, Q9).
**Normal operation.** K-101 compresses the air and K-102 the recycle gas to the reactor inlet
pressure; the propylene, steam, air and recycle gas mix to the reactor feed (S6), whose
propylene, oxygen and water contents the recycle split, the air and the steam set. In the
tubes of R-101 the gas is heated by the salt, reacts and is cooled in the after-cooling zone
before it leaves; the salt gives the reaction heat to the HP steam generators E-101, whose steam
is let down through a desuperheater to the reboilers of C-401 and C-402 (D-015).
**Assumptions and open points.** The O2 content of the feed is close to propylene's limiting
oxygen concentration: the mixing order, O2 analysers and trips are basic-engineering work
(DESIGN.md D-013).

## QCH Gas cooling and acid quench

**Purpose.** Cools the reaction gas and removes the acrylic and acetic acid and most of the
water.
**Boundaries.** From the reaction gas (S7) to the quench gas (S9) and the acid water to the
incinerator X-502 (S10).
**Normal operation.** E-201 cools the gas with cooling water; C-201 circulates acid water with
hydroquinone, condenses the acids and water and strips the dissolved acrolein back into the gas
with the hot inlet gas.
**Assumptions and open points.** The recoveries are ASSUMED (D-006); recovering the acrylic acid
from the acid water is an open option.

## ABS Acrolein absorption and off-gas split

**Purpose.** Absorbs the acrolein in cold lean water.
**Boundaries.** From the quench gas (S9) and the lean water (S19) to the rich water (S14), the
recycle gas (S12) and the purge to the oxidiser (S13).
**Normal operation.** C-301 absorbs the acrolein at 30 C with about 150 mol water per mol; the
off-gas is split between the recycle to K-102 and the purge to X-501.
**Assumptions and open points.** Recoveries ASSUMED (D-007).

## REC Desorption, rectification and the lean-water loop

**Purpose.** Recovers the acrolein from the rich water and refines it to the commercial grade.
**Boundaries.** From the rich water (S14) to the product (S23), the lights to the oxidiser
(S22), the lean water back to C-301 (S19) and the purge to wastewater treatment (S20).
**Normal operation.** The rich water is preheated against the lean water in E-401 and stripped in
C-401 with a reboiler on the reactor's let-down steam; the crude acrolein overhead goes to C-402
(its reboiler on the rest of that steam and LP steam from the site as make-up), which sends the
acetaldehyde to its vent, draws the acrolein near its water azeotrope with hydroquinone in the
reflux and returns its water bottoms to C-401. The lean water is cooled in E-401 and E-402.
**Assumptions and open points.** Column splits, reflux ratios and temperatures ASSUMED (D-008);
the inhibitor dosing points and the residence times of the hot acrolein-rich sections are to be
set at basic engineering (D-011, D-013).

## TOX Thermal oxidation

**Purpose.** Destroys the organics of the off-gas purge and the rectifier lights.
**Boundaries.** From the purge (S13) and the lights (S22) to the flue gas (S26).
**Normal operation.** X-501 is a regenerative thermal oxidiser; the off-gas's own propylene, CO
and acrolein keep it running without support fuel in the design case.
**Assumptions and open points.** Destruction efficiencies ASSUMED; NOx and support fuel at start
not estimated (D-009).

## INC Acid-water incineration

**Purpose.** Destroys the acrylic acid, acetic acid and acrolein of the quench's acid water.
**Boundaries.** From the acid water (S10), the natural gas (S28) and the combustion air (S29)
to the flue gas (S32).
**Normal operation.** The fan K-501 delivers the combustion air; X-502 atomises the acid water
into a chamber that a natural-gas burner keeps at 850 C or more for two seconds, with about
6 mol% O2 left in the wet flue gas. The water evaporates and the organics burn; the natural gas
makes up the heat the organics do not give.
**Assumptions and open points.** Temperature and residence time from the Industrial Emissions
Directive, the O2 and the 99.99 % destruction ASSUMED; heat recovery, flue-gas cleaning, NOx and
CO not designed or estimated (D-016).
