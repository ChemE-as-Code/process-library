---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - {id: FEED, title: "Feed preparation", blocks: [PREP], cases: [design]}
  - {id: REACT, title: "Hydrogenation", blocks: [REACT], cases: [design]}
  - {id: LOOP, title: "Separation and gas recycle", blocks: [LOOP], cases: [design]}
  - {id: DIST, title: "Distillation", blocks: [DIST], cases: [design]}
unresolved: []
---

# Process narrative

> PROPOSED. This
> narrative describes the intended operation at concept level. It is not approved; no review is
> recorded.

Values are in the operating case of `process/flowsheet.yaml`; assumptions in `DESIGN.md`.

## FEED Feed preparation

**Purpose.** Bring aniline (fresh and recycled) and hydrogen (fresh and recycled) to the loop
pressure and the reaction temperature.
**Boundaries.** From the battery limits (aniline, hydrogen) and the recycle streams to the
reactor inlet.
**Normal operation.** The liquid is pumped, hydrogen compressed, both mixed with the recycle
gas and preheated with HP steam.
**Assumptions and open points.** Temperatures, pressure drops and duties are assumed or open
(DESIGN.md O-05).

## REACT Hydrogenation

**Purpose.** Hydrogenate aniline to cyclohexylamine over a cobalt catalyst; some of the aniline ends as dicyclohexylamine and ammonia.
**Normal operation.** One conversion reactor at 230 C and 6 MPa (the article's example), followed by a water-cooled effluent cooler.
**Assumptions and open points.** Conversion and selectivity are assumed; no rate law, no heat of reaction (O-03).

## LOOP Separation and gas recycle

**Purpose.** Split hydrogen and ammonia from the liquid amines; recycle the hydrogen.
**Normal operation.** A high-pressure separator; 10 % of its gas is purged to keep inerts and ammonia from building up, the rest is recompressed to the reactor. The liquid is let down to near-atmospheric pressure and flashed; the flash gas (dissolved hydrogen and ammonia) goes to fuel gas or ammonia recovery, the liquid to the columns.
**Assumptions and open points.** The gas-liquid split is a DWSIM result (Peng-Robinson, no interaction parameters, D-011); the purge share is assumed (D-006).

## DIST Distillation

**Purpose.** Obtain cyclohexylamine, return unconverted aniline, remove dicyclohexylamine.
**Normal operation.** A first column takes cyclohexylamine and the dissolved ammonia overhead; a second takes aniline overhead (recycled) and dicyclohexylamine as bottoms.
**Assumptions and open points.** Two shortcut columns with assumed key splits and reflux ratios (D-007, D-011); the cyclohexylamine-water azeotrope matters only if water enters (not modelled, O-04).
