---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - id: CON
    title: Cyclohexanone condensation, water removal and dimer recovery
    blocks: [CON]
    equipment: [V-101, P-101, E-101, R-101, E-102, V-102, C-201, P-102, C-202]
    cases: [design]
    modes: [normal]
  - id: DHY
    title: Dimer vaporisation, dehydrogenation, fired heater and the gas loop
    blocks: [DHY]
    equipment: [P-301, E-301, R-301, H-301, E-302, V-301, K-301]
    cases: [design]
    modes: [normal]
  - id: PUR
    title: Vacuum distillation, melt crystallisation and flaking
    blocks: [PUR]
    equipment: [C-401, C-402, X-401, FL-401, V-501]
    cases: [design]
    modes: [normal]
unresolved: []
---

# Process narrative

> PROPOSED. Concept level, not approved; its review status is `unreviewed`. Values are in
> `process/flowsheet.yaml` and `process/design-basis.yaml`, not repeated here; decisions in
> `DESIGN.md`.

## CON Cyclohexanone condensation, water removal and dimer recovery

**Purpose.** Join two molecules of cyclohexanone into 2-(1-cyclohexenyl)cyclohexanone over a solid
acid catalyst, take the water of reaction out of the system and return the unconverted ketone.

**Boundaries.** Fresh cyclohexanone (S1) in; reaction water to treatment (S7), condensation heavies
to the residue header (S12) and the dimer to the dehydrogenation section (S11) out.

**Normal operation.** Fresh feed joins the recycle in the feed drum, is pumped and preheated with
HP steam to the reaction temperature, and passes over the catalyst. The reactor liquid boils at its
temperature and pressure: the water of reaction leaves it as vapour with cyclohexanone over a short
rectifying section on the pot, which costs more HP steam than the mildly exothermic condensation
gives back, so the reactor is a net heat consumer. E-102 condenses that vapour with cooling water
and V-102 decants it; the aqueous phase goes to treatment and the organic phase joins the reactor's
liquid draw ahead of the columns. The dry product is distilled under vacuum: C-201 returns the
unconverted cyclohexanone to the feed drum and C-202 takes the dimer overhead, leaving the
condensation heavies for the residue header.

**Assumptions and open points.** Conversion and selectivity are conversion specifications from one
patent, not a kinetic model; the catalyst, its volume, life and regeneration are not chosen. The
by-product of the condensation is a single lumped C18H26O heavy whose properties are all estimated,
so C-202's bottoms temperature and duty are the least certain figures in the section. The
dehydration take-off is not sized: how much cyclohexanone leaves with the water is an ASSUMED
vapour composition, taken from a Raoult flash of the effluent at the reactor's conditions, and the
take-off's 67 kW of steam and E-102's 99 kW of cooling move with it (D-004, D-005, open items O-1,
O-9 in DESIGN.md).

## DHY Dimer vaporisation, dehydrogenation, fired heater and the gas loop

**Purpose.** Aromatise the dimer to 2-phenylphenol over a supported noble-metal catalyst, supplying
the strongly endothermic heat from a fired heater, and close the carrier-gas loop.

**Boundaries.** Dimer (S11) and combustion air (S24) in; crude product (S19), the hydrogen-rich
co-product gas (S23) and flue gas (S25) out.

**Normal operation.** The liquid dimer is pumped from the vacuum of C-202 to the pressure of the
reactor loop, vaporised and superheated above its dew point in the heater's convection coil, mixed
with the recycle hydrogen that acts as carrier gas, and passes through catalyst-filled tubes in the
radiant section. The effluent is condensed with cooling water to 353 K and flashed there: the crude
it drops out is nearly all 2-phenylphenol and freezes about 27 K lower, so the separator and the
crude line are kept warm rather than cooled to cooling-water temperature. Part of the gas is
compressed back to the reactor as carrier, the rest is split between the heater's burners and the
co-product header. The burners run on the plant's own gas, so the section imports no fuel; the
combustion air is trimmed to the flue-gas oxygen and the flue gas leaves above its water dew point.

**Assumptions and open points.** The by-product split between dibenzofuran, 2-cyclohexylphenol and
the biphenyl-lumped light cut is taken from the analysis of a crude of another origin and is
ASSUMED. The flash split is a Raoult equilibrium with the hydrogen's solubility in the crude
neglected, and its 353 K rests on an ideal-solution freezing point of the crude, not on measured
solid-liquid data (open item O-11); the warmer the flash, the more cyclohexanone and water leave
with the gas and burn in the heater. The catalyst volume, its noble-metal loading and the make-up that loading needs are open
items; the balance counts no catalyst make-up, which is a reported gap in the LCI (D-006, D-008,
D-012).

## PUR Vacuum distillation, melt crystallisation and flaking

**Purpose.** Take the crude to 99.9 wt% 2-phenylphenol and deliver it as flakes.

**Boundaries.** Crude (S19) in; product flakes (S32) and the combined residue (S33) out.

**Normal operation.** C-401 takes the water, the cyclohexanone and the light aromatic cut overhead
under vacuum; C-402 takes 2-phenylphenol overhead and leaves the 2-cyclohexylphenol cut in its
bottoms. The distillate carries nearly all of the dibenzofuran, which is the more volatile of the
two at this column's temperatures and cannot be rejected by it, and goes to a three-stage melt
crystalliser whose drawn crystallizate is remelted and whose last mother liquor joins the
residue. Freezing and remelting are two services and are counted as two: cooling water takes the sensible heat of the
feed and the heat of fusion of the product that crystallises, and HP steam puts that heat of fusion
back to lift the crystallizate into a melt; the cooling side leaves below the melting point, so it
cannot serve the remelt and no recovery between them is claimed. Outside the crystalliser the
product stays above its melting point until it reaches the flaker belt, where it solidifies and is
broken into flakes for bagging.

**Assumptions and open points.** Both columns are component splits with ASSUMED recoveries; their
duties and their minimum stages and minimum reflux come from a Fenske-Underwood check in
scripts/balance.py, not from a rigorous column model, and C-402 separates two close boilers
(relative volatility 1.61), which makes it by far the largest duty in the plant. The crystalliser's
recovery and stage temperatures are ASSUMED, and it is modelled as a steady split with two steady
duties, not as the cyclic unit it really is (open item O-10). The residue goes to a hazardous-waste incinerator and is
counted as a burden in the LCI (D-007, D-012).
