---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - id: ADD
    title: Cyanoethylation and dimethylamine recovery
    equipment: [M-101, P-101, R-101, C-101, E-102, K-101, A-101, P-102]
    blocks: [ADD]
    cases: [design]
  - id: HYD
    title: Hydrogenation over Raney nickel
    equipment: [P-201, R-201, F-201, P-202, V-201, E-202]
    blocks: [HYD]
    cases: [design]
  - id: PUR
    title: Evaporation, caustic decanter and DMAPA column
    equipment: [E-301, V-302, C-301, V-303, E-303, P-301]
    blocks: [PUR]
    cases: [design]
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; it has had no review (`reviews/`). No control loops, sequences
> or trips are designed yet.

Values are not repeated here: the operating case is in `process/flowsheet.yaml`, the decisions
behind it in `DESIGN.md`.

## ADD Cyanoethylation and dimethylamine recovery

Acrylonitrile, fresh liquid dimethylamine and the recycled solution of dimethylamine in
aminonitrile are combined in the static mixer M-101. The fresh dimethylamine is set so that the
reactor feed holds a fixed excess of dimethylamine over acrylonitrile. In the tubular reactor
R-101 the two add in the liquid without a catalyst; cooling water takes the reaction heat, and
the recycled aminonitrile dilutes the feed. C-101 strips the excess dimethylamine from the
effluent under vacuum. Its knock-back condenser returns a condensate of mostly aminonitrile, and the vacuum
pump K-101 sends the dimethylamine gas to the absorber A-101. The bottoms are cooled in E-102;
half of them absorb the dimethylamine in A-101, which chilled water holds cold, and return to M-101 with P-102, the other half is
the feed of the hydrogenation.

## HYD Hydrogenation over Raney nickel

P-201 feeds the aminonitrile with a little water and caustic soda to the stirred slurry reactor
R-201, where hydrogen reacts over Raney nickel. The reactor stays full of product, so the
aminonitrile is always dilute. Cooling water takes the reaction heat. P-202 circulates the slurry
over the tangential filter F-201; the filtrate leaves, the catalyst stays. A small gas purge
keeps the inerts out; it leaves with the let-down gas of V-201. That gas is saturated with
amines and water; E-202 condenses most of them with chilled water and returns them to E-301, and the
hydrogen goes to the flare.

## PUR Evaporation, caustic decanter and DMAPA column

E-301 evaporates the crude at atmospheric pressure and keeps the caustic soda and part of the
secondary amine in a small liquid stream. V-302 washes that stream with a little water: the
aqueous caustic soda is discharged, the organic layer goes on to C-301. C-301 takes the crude
vapour, sends water and the light amines overhead through V-303, and gives DMAPA as a liquid side
draw below the feed and the secondary amine at the bottom. E-303 cools the product, P-301 pumps
it to storage.
