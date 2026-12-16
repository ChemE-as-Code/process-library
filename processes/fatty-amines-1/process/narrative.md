---
# Process narrative. Schema of this front matter: `cheme schema narrative`.
schema: cheme/narrative/v1
sections:
  - {id: NIT, title: "Nitrile formation", blocks: [NIT], cases: [design]}
  - {id: NPUR, title: "Nitrile purification", blocks: [NPUR], cases: [design]}
  - {id: HYD, title: "Hydrogenation", blocks: [HYD, SEP], cases: [design]}
  - {id: AMN, title: "Amine distillation", blocks: [AMN], cases: [design]}
unresolved: []
---

# Process narrative

> PROPOSED. This
> narrative describes the intended operation at concept level. It is not approved; no review is
> recorded. Values are in the operating case of `process/flowsheet.yaml`; assumptions in `DESIGN.md`.

## NIT Nitrile formation

**Purpose.** Convert the fatty acid with ammonia to the nitrile and water.
**Normal operation.** Fresh and recycled acid, fresh and recycled ammonia are mixed, heated with hot oil and reacted in the liquid phase near atmospheric pressure at 280 C. The effluent is cooled; ammonia gas is recycled, the water leaves with a little ammonia, the organic phase goes to distillation.
**Assumptions and open points.** Conversion, ammonia ratio and the split of ammonia into the water are assumed (D-004, D-005). Amide intermediates and heavy by-products are not modelled (O-03).

## NPUR Nitrile purification

**Purpose.** Remove unconverted acid from the nitrile and return it.
**Normal operation.** A vacuum column takes the nitrile overhead; the acid-rich bottoms are pumped back to the reactor feed.
**Assumptions and open points.** Sharp splits, no VLE (D-006, O-02).

## HYD Hydrogenation and gas recycle

**Purpose.** Hydrogenate the nitrile to the primary amine; keep secondary amine low with ammonia.
**Normal operation.** Nitrile, fresh hydrogen, make-up ammonia and recycle gas are mixed, preheated with MP steam and reacted at 120 C and 3.2 MPa; the effluent is cooled and separated; 5 % of the gas is purged, the rest recompressed. The liquid is let down to the amine column.
**Assumptions and open points.** Complete nitrile conversion and a 95 % primary amine selectivity are assumed (D-007).

## AMN Amine distillation

**Purpose.** Obtain the primary amine, remove the secondary amine.
**Normal operation.** The let-down liquid is flashed at 50 kPa(a) (flash gas to fuel gas or ammonia recovery); a vacuum column then takes the primary amine with a little ammonia overhead and the secondary amine as bottoms.
**Assumptions and open points.** Key splits and reflux are assumed (D-008, D-011). The real product is a chain-length mixture, which needs pseudo-components (O-04).
