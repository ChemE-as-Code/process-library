---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: RXN
    title: Reaction and neutralisation
    equipment: [R-101, V-102]
    blocks: [RXN]
    cases: [design]
  - id: FRC
    title: Dealdehyding and formaldehyde recovery
    equipment: [C-201, C-202]
    blocks: [FRC]
    cases: [design]
  - id: EVA
    title: Evaporation
    equipment: [E-301]
    blocks: [EVA]
    cases: [design]
  - id: CRY
    title: Crystallisation, purification and drying of pentaerythritol
    equipment: [CR-401, Z-401, E-402, F-402, CR-403, Z-403, D-404]
    blocks: [CRY]
    cases: [design]
  - id: SFR
    title: Sodium formate recovery and purge
    equipment: [E-501, Z-501, D-504]
    blocks: [SFR]
    cases: [design]
---

## RXN Reaction and neutralisation

Formalin 50 wt%, the recycled dilute formaldehyde (about 8 wt%) and process water are mixed with
caustic soda 50 wt% and acetaldehyde to a feed of 15 wt% formaldehyde, 6.0 mol formaldehyde and
1.20 mol NaOH per mol acetaldehyde (24.8 t/h). In the plant the acetaldehyde and the caustic are
dosed in parts to the first tanks of the cooled cascade R-101 A-D, so that little acetaldehyde is
ever unreacted (US 3,410,915 A); the model mixes them at the inlet. The liquor warms from 312 K to
323 K; cooling water takes 1.33 MW. The acetaldehyde is consumed completely: 91 % to
pentaerythritol, 4 % to dipentaerythritol, 5 % to formals and other by-products, with 0.17 mol of
methanol per mol from the Cannizzaro reaction of formaldehyde. Formic acid 85 wt% in V-102
neutralises the remaining hydroxide to pH about 6 and stops the reaction.

The thermal screen fails at accumulation 1: a loss of cooling or stirring with a full charge of
unreacted feed would heat the liquor by about 58 K, to 370 to 381 K, far above the 335 K at which
acetaldehyde boils at the ASSUMED relief set pressure of 400 kPa(a), and near or above the
boiling point of water. The flowsheet premixes the feed, which is that case; the design depends on
dosing the acetaldehyde and the caustic in parts and on interlocks not modelled yet, and
calorimetry is a hold on basic engineering (DESIGN.md D-009, O-5; safety/README.md).

## FRC Dealdehyding and formaldehyde recovery

The dealdehyding column C-201 strips 95 % of the excess formaldehyde and all the methanol with 55 %
of the water at 250 kPa(a) (11.6 t/h of vapour at about 400 K, 9.0 MW of LP steam). The vapour
gives about half its latent heat to the first effect of the evaporator E-301 (liquor at 381 K)
and is partly condensed there; the methanol column C-202, at atmospheric pressure, takes off a
methanol-rich distillate (0.2 t/h, to incineration or boiler co-fuel) and returns the dilute
formaldehyde (11.4 t/h, 8 wt%) to the reactors.

## EVA Evaporation

The dealdehyded liquor and the two recycled mother liquors (23.4 t/h) are concentrated in the
two-effect evaporator E-301 (backward feed) to about 70 wt% dry matter; its 10.9 t/h of condensate (0.4 wt%
formaldehyde) goes to wastewater treatment.

## CRY Crystallisation, purification and drying of pentaerythritol

The concentrate is cooled to 308 K in CR-401; 78 % of the pentaerythritol crystallises and is
centrifuged (Z-401). The crude cake is dissolved in water to 45 wt% dry matter, heated to 368 K in
E-402, treated with activated carbon and filtered (F-402), and recrystallised at 343 K in CR-403.
The cake from Z-403 is dried in D-404 to 2.5 t/h of technical pentaerythritol (96 wt%
monopentaerythritol, 3.6 wt% dipentaerythritol); the recrystallisation mother liquor returns to
the evaporator.

## SFR Sodium formate recovery and purge

The crude mother liquor (7.8 t/h) is evaporated hot in E-501, where sodium formate crystallises
while the polyols stay dissolved; the formate is centrifuged (Z-501) and dried (D-504) to 1.74 t/h
of sodium formate (95 wt%). Of the remaining liquor 90 % returns to the evaporator and 10 %
(0.33 t/h) is purged to incineration, taking the formals and the heavy polyols out of the loop.
