# Mannitol from invert syrup

[Issue #703](https://github.com/ChemE-as-Code/process-library/issues/703) · P2 recommendation · trackers #306 and #174.
Discovery brief only, **unreviewed**, maturity not assessed, no ID reserved.

## Route and library overlap

Use purchased invert syrup, catalytic hydrogenation and direct cooling
crystallisation [1]. Keep seaweed extraction and fermentation as separate
variants with different feed and purification balances. The key distinction
from glucose hydrogenation is that both the reactor split and the recovery
of dissolved mannitol determine how much syrup leaves with the sorbitol.

Neither mannitol nor sorbitol has a process entry in `coverage.yaml`.
No current process consumes mannitol. The upstream starch and glucose
backgrounds (`starch-maize-wet-milling`, `glucose-corn-wet-milling`) could
support a glucose isomerisation alternative via high-fructose syrup #729.
Crystalline fructose #730 would add an unnecessary isolation step.
Coordinate the hydrogenation boundary with sorbitol #702. The open LCI
`sorbitol-glucose-hydrogenation` assumes selective glucose reduction and
feeds `ascorbic-acid-sorbitol-two-step-fermentation`. Neither that use nor
the [toothpaste brief](1638-toothpaste.md) establishes acceptance of mixed
liquor. `cellulosic-ethanol-1/DESIGN.md` also discusses sorbitol in its
source comparison.

## Basis and battery limits

| Item | Boundary per tonne of finished crystals |
| --- | --- |
| Product | **ASSUMED** 1,000 kg dry crystalline mannitol at 100 wt% assay for bookkeeping. Grade and actual impurities **OPEN**. |
| Feed | **ASSUMED** 50 wt% dry solids in water, equal masses of glucose and fructose on dry basis, no residual sucrose. Inversion upstream. |
| Hydrogenation | Purchased hydrogen at net consumption. **ASSUMED** complete conversion with no purge or side products. Filter and retain supported ruthenium catalyst, adapting [1] Example 3 to invert feed. |
| Ion exchange | Anion then cation polishing [1]. **ASSUMED** no bulk loss. Catalyst replacement, resin regeneration, rinse water and effluent **OPEN**, excluded from this balance. |
| Recovery | Evaporate, cool, centrifuge and dry. **ASSUMED** half the incoming mannitol reaches crystals and all sorbitol stays in liquor at 70 wt% total solids. Combine evaporation and drying water. No external seed or wash. |
| Liquor | Export all liquor at the gate for possible sale or further work-up. No recycle in this case. Chromatographic enrichment and recycle would require a separate balance. |

## Screening balance

Both hexoses follow C₆H₁₂O₆ + H₂ → C₆H₁₄O₆. With nominal formula
masses of 180, 2 and 182 kg/kmol, each 182 kg of polyols consumes
180 kg of sugar and 2 kg of hydrogen. Fructose gives equal parts of
the two polyols in the approximation in [1]. Assign glucose entirely to
sorbitol (**ASSUMED**). Thus the dry hydrogenate is **25:75 mannitol
to sorbitol** by mass. The isomers have equal molar masses.

The recovery assumption is a sensitivity case, **not a measured yield**.
For fractional recovery R, dry hydrogenate is 1,000 / (0.25 × R) kg.
At R = 0.50 this gives 2,000 kg mannitol and 6,000 kg sorbitol.

| Gate stream | In (kg) | Out (kg) |
| --- | ---: | ---: |
| Invert syrup (3,956.044 kg of each sugar plus 7,912.088 kg water) | 15,824.176 | |
| Hydrogen | 87.912 | |
| Crystals | | 1,000.000 |
| Mother liquor (1,000 kg mannitol, 6,000 kg sorbitol, 3,000 kg water) | | 10,000.000 |
| Removed water | | 4,912.088 |
| Total | 15,912.088 | 15,912.088 |

Closure residual (in − out) = **0.000 kg** at displayed precision.
The **10 t wet liquor/t crystals** contains only 60 wt% sorbitol.
Its dry solids are seven times the crystal mass.

## Recovery evidence and allocation

**OPEN** — No openly reusable single-pass crystallisation yield was
identified for this feed and boundary. Example 5 in [1] reports crystal
dry mass relative to feed solids after chromatography and repeated
recycle. That denominator includes sorbitol. It cannot establish R.
Seek a matched crystalliser feed assay and mass, isolated dry crystal
mass and purity, and mother liquor and wash analyses with seed accounted
for. Utility duties also remain **OPEN**.

**OPEN** — No coproduct credit assigned. Confirm recovery, an outlet and
the required upgrading first. If sold, decide between mass or economic
allocation across crystals and saleable syrup, or substitution against
a demonstrated displaced grade. If discarded, include treatment.

## Source register

1. [US 2015/0307424 A1, published application](https://patentimages.storage.googleapis.com/70/cb/36/e28b526447951b/US20150307424A1.pdf).
   Public patent disclosure, factual use only. No licence to practise implied.
   Count lines from the first text line of each column, excluding headers.
   Printed p. 1, left column lines 10–31 covers fructose selectivity,
   invert feed and direct crystallisation. P. 3, right column lines 13–29
   (Example 3, ¶0050) describes industrial syrup hydrogenation and polishing.
   P. 4, right column lines 16–26 and p. 5, left column lines 1–42
   (Example 5) identify the separation sequence and yield basis.
2. [Kirk-Othmer, Sugar Alcohols](https://doi.org/10.1002/0471238961.1921070112012319.a01.pub2).
   Wiley commercial reference, public bibliographic record only, product identity.
3. [Ullmann, Sugar Alcohols](https://doi.org/10.1002/14356007.a25_413.pub3),
   §4, pp. 15–17. Wiley commercial reference, identity only.
   No licensed numerical data used from either encyclopedia.
