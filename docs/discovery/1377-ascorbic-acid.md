# Ascorbic acid from purchased 2-keto-L-gulonic acid

[P3 candidate #1377](https://github.com/ChemE-as-Code/process-library/issues/1377) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief.** Select the chemical finishing plant supplied by
the sorbitol fermentation route. The main gap is recovery of food-grade crystals
from crude acid. Commercial deployment of this particular finishing train is **OPEN**.

## Route evidence

The [public abstract of Kuellmer's Kirk-Othmer chapter, Ascorbic Acid](https://www.researchgate.net/publication/408202796_Ascorbic_Acid)
(June 2026 revision, [chapter DOI](https://doi.org/10.1002/0471238961.0119031511210512.a01.pub3))
describes a shift from Reichstein synthesis to fermentation followed by chemical
conversion. **OPEN** — confirm the encyclopedia edition and inspect the manufacturing
and purification sections. Only the abstract informs route selection. No chapter
design values are used.

The [independent Nutrients review, production discussion](https://doi.org/10.3390/nu13020615)
describes both industrial routes. They share the conversion of D-sorbitol to
L-sorbose and converge again at 2-keto-L-gulonic acid (2-KGA).

- **Reichstein** uses chemical oxidation downstream of sorbose. This is the
  historical commercial comparator.
- **Selected** — a second bioconversion takes sorbose to 2-KGA. The later chapter
  abstract favors this route. The older review still describes both, so no market
  share or universal phase-out is assumed.

The [antiaging agents brief](1279-antiaging-agents.md) covers the integrated
sorbitol route. Here the **ASSUMED** purchase point is isolated free acid.
Exclude glucose hydrogenation, fermentation, broth clarification and precursor
isolation from site operations. For a cradle-to-gate study attach those burdens
once through delivered 2-KGA, including supplier biomass and wastewater treatment.
**OPEN** — verify merchant supply, route provenance, hydration, assay and freight.
A salt feed would require a separate acidification and salt balance.

## Product and gate

**ASSUMED functional unit** — 1 kg net of released, uncoated crystalline
L-ascorbic acid as shipped in bulk packaging at the factory gate. Count packaging
inputs separately. Exclude distribution, formulation and conversion to ascorbate salts.

Target food additive E 300 under the [EU specification, Annex entry E 300](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02012R0231-20261108#page=83).
The minimum assay is 99% by mass after the specified drying procedure.
Require the full identity and purity checks plus a documented residual-solvent
release test. **OPEN** — confirm solvent acceptability and limits for the target
market and obtain a lot analysis including as-packed moisture.

## From purchased acid to released crystals

[Merck US5744618A, Example 1](https://patents.google.com/patent/US5744618A/en)
provides laboratory evidence for acid-catalysed lactonisation. The example uses
toluene, acetone, aqueous hydrochloric acid and acetyl chloride, distils off
hydrochloric acid, then filters, washes with toluene and dries the crude solid.

For that example alone, treating reported purities as mass fractions (**ASSUMED**):

- Active feed = 100 g wet charge × 0.977 = 97.7 g 2-KGA.
- Active output = 85.9 g crude solid × 0.946 = 81.26 g L-ascorbic acid (rounded).
- Calculated precursor intensity = 97.7 / 81.26 ≈ 1.20 kg pure 2-KGA per kg
  active acid in crude solid.

The reported 94.6% purity does not demonstrate E 300 compliance. For the same
batch performance, multiply the unrounded intensity by the as-packed active mass
fraction and divide by both the purchased feed assay and the fraction of crude
active recovered in released lots. All three factors are **OPEN** on a plant basis.

**ASSUMED finishing sequence** — redissolve crude solid in purified water,
decolourise with activated carbon, filter, concentrate under vacuum, cool to
crystallise, centrifuge, wash, dry, sieve and pack. Measure degradation and
mother-liquor losses through this sequence before scaling the laboratory result.

## Site inventory to obtain

The following utility and stream dispositions are **ASSUMED** pending plant records.

| Area | Purchased inputs and utilities | Recovery and exits to quantify |
| --- | --- | --- |
| Reaction and isolation | Delivered 2-KGA and the reagents and solvents above, steam, cooling water, electricity | Collect acid distillate separately. Separate solvent-rich filtrate and washings for distillation. Return only qualified solvents. Track organic still bottoms to waste treatment and acid vapour and VOCs through scrubbing and condensation to stack and fugitive releases. |
| Crystal finishing | Purified water, carbon, filter media, steam, electricity for vacuum, cooling and solids handling | Test condensate for reuse. Track spent carbon, filter cake, dryer exhaust and dust. Record reworked fines and off-spec lots separately from discarded solids. Measure dissolved acid in mother liquor and wash purge. |
| Cleaning, treatment and packing | Cleaning water, neutralising alkali, scrubber makeup, liners and containers | Route aqueous purges and scrubber blowdown to treatment. Measure flow, chloride, organic load, sludge, treated discharge and packaging scrap. Segregate solvent waste. |

**No saleable co-product assumed.** Give no export credit for recovered acid,
solvents or condensate. Obtain batch logs for gross charges, recycle quality,
fresh makeup and purge destinations, metered heat and power, cooling duty,
waste manifests and released mass over the same campaign. Reconcile opening
and closing stocks before normalising. A named operating site linking this
chemistry to saleable grade and a closed campaign balance remain **OPEN**.
