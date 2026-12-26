---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - {id: ACYL, title: Acylation and off-gas, equipment: [R-101, E-101, A-101], blocks: [REACT, OFFGAS], cases: [design], modes: [normal]}
  - {id: HYDR, title: Hydrolysis and benzene recovery, equipment: [H-101, E-102, V-101], blocks: [HYDRO], cases: [design], modes: [normal]}
  - {id: ACID, title: "o-Benzoylbenzoic acid isolation", equipment: [F-101, E-103], blocks: [ACIDISO], cases: [design], modes: [normal]}
  - {id: RING, title: Ring closure and precipitation, equipment: [R-201, X-201], blocks: [CLOSURE], cases: [design], modes: [normal]}
  - {id: FINI, title: Washing and drying, equipment: [F-201, E-201, T-201, T-202], blocks: [FINISH], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in `process/flowsheet.yaml`, the step times in `process/recipe.yaml`, reasons in
`DESIGN.md`.

## ACYL Acylation and off-gas

Phthalic anhydride is slurried in dry benzene in R-101 under nitrogen. Aluminium chloride is dosed as
a solid while the jacket holds the temperature. One mole of hydrogen chloride per mole acylated
leaves with a nitrogen sweep through the vent condenser E-101, which returns benzene, to the absorber
A-101. There the acid takes up the hydrogen chloride, and the benzene that the nitrogen alone cannot
carry condenses and is decanted to incineration. The tail gas, the vent of V-101 and the nitrogen of
the other vessels go to thermal oxidation.

## HYDR Hydrolysis and benzene recovery

The reaction mass is run into dilute sulfuric acid in H-101 under cooling, which frees the
o-benzoylbenzoic acid. The excess benzene is then distilled off with water vapour, condensed in E-102
and decanted in V-101. It returns to R-101, and the water to H-101. The stripped slurry is cooled.

## ACID o-Benzoylbenzoic acid isolation

F-101 takes the acidic aluminium liquor off, washes the cake with water and dries it. Water left in the
cake would dilute the acid of the next step.

## RING Ring closure and precipitation

The dry acid is heated in concentrated sulfuric acid in R-201, where it loses water and closes to
anthraquinone. The mass is run into water in X-201, and the anthraquinone precipitates.

## FINI Washing and drying

In F-201 the spent acid is filtered off and the cake washed with water. Dilute caustic from T-201 takes
out unconverted o-benzoylbenzoic acid as its sodium salt and neutralises the acid left. A hot water wash
and drying follow. The alkaline filtrate and the condensates collect in T-202.
