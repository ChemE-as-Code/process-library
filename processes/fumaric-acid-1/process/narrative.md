---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: RXN, title: Hydrolysis and isomerisation, equipment: [R-101, R-102], blocks: [RXN], cases: [design], modes: [normal]}
  - {id: CRY, title: Crystallisation and centrifuge, equipment: [CR-201, F-201], blocks: [CRY], cases: [design], modes: [normal]}
  - {id: DRY, title: Drying and cooling, equipment: [D-301], blocks: [DRY], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## RXN Hydrolysis and isomerisation

Molten maleic anhydride from the neighbouring maleic-anhydride-1 plant and process water are fed
to the agitated, steam-jacketed hydrolyser R-101 in the ratio that gives about 40 wt% maleic acid.
The anhydride dissolves and hydrolyses completely; the reaction releases heat, and the jacket
steam holds the solution at about 363 K. The hot solution overflows into the isomeriser R-102,
where thiourea is dosed as the catalyst (about 1.75 % of the maleic acid). In about three hours
almost all the maleic acid turns into fumaric acid, which is much less soluble and starts to
crystallise in the reactor: most of it (about 1120 kg/h) is already solid at 363 K. The heat of
isomerisation and of this crystallisation, about 150 kW together, is removed by cooling water in
the reactor's coils (DESIGN.md D-005).

## CRY Crystallisation and centrifuge

The slurry is cooled slowly in the crystallizer CR-201 to 308 K with cooling water, so that most
of the fumaric acid comes out as coarse crystals and the mother liquor is left saturated. The
continuous centrifuge F-201 separates the crystals and washes the cake with clean water to
displace the mother liquor and with it the maleic acid and the catalyst. The mother liquor and
the wash filtrate leave together for the site's biological wastewater treatment; they are not
recycled in this design.

## DRY Drying and cooling

The washed cake (about 9 wt% water) goes to the steam-heated dryer D-301, which brings it to
0.2 wt% water at about 363 K. Its cooling zone cools the crystals to 313 K before they go to
bagging or silo storage outside the battery limit. The drying air passes a bag filter before it is
released.
