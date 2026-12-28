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
Coordinate the hydrogenation boundary with the [sorbitol brief](702-sorbitol.md). The open LCI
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
| Recovery | Evaporate, cool, centrifuge and dry. **ASSUMED** 75% of incoming mannitol reaches crystals and all sorbitol stays in liquor at 70 wt% total solids. Combine evaporation and drying water. No external seed or wash. |
| Liquor | Export all liquor at the gate for possible sale or further work-up. No recycle in this case. Chromatographic enrichment and recycle would require a separate balance. |

## Screening balance

Both hexoses follow C₆H₁₂O₆ + H₂ → C₆H₁₄O₆. With nominal formula
masses of 180, 2 and 182 kg/kmol, each 182 kg of polyols consumes
180 kg of sugar and 2 kg of hydrogen. Use **25:75 mannitol to sorbitol**
by dry mass, the normal invert hydrogenate split in [5]. This is consistent
with approximately equal fructose conversion to each polyol [1] and
**ASSUMED** glucose conversion entirely to sorbitol.

For dry mannitol fraction x and recovery R to finished crystals, dry
hydrogenate is 1,000 / (x × R) kg. Use **R = 0.75** as a screening
approximation to crude cake recovery [4], assuming no further loss.
This gives 1,333.33 kg mannitol and 4,000 kg sorbitol.

| Gate stream | In (kg) | Out (kg) |
| --- | ---: | ---: |
| Invert syrup (2,637.36 kg of each sugar plus 5,274.73 kg water) | 10,549.45 | |
| Hydrogen | 58.61 | |
| Crystals | | 1,000.00 |
| Mother liquor (333.33 kg mannitol, 4,000 kg sorbitol, 1,857.14 kg water) | | 6,190.48 |
| Removed water | | 3,417.58 |
| Total | 10,608.06 | 10,608.06 |

Closure residual (in − out) = **0.00 kg** at displayed stream precision.
The **6.19 t wet liquor/t crystals** contains 64.6 wt% sorbitol and
**4.33 t dry solids/t crystals**. Components are rounded independently.

Invert hydrogenate can reach 30% mannitol [5]. Example 4 in [4] gives
29.5:70.5 mannitol to sorbitol. At fixed R = 0.75, raising x from 25%
to 29.5% or 30% reduces liquor solids to 3.52 or 3.44 t/t respectively.
For comparison, high-fructose syrup in [1] Example 5 gives 21.3% mannitol
and 73.8% sorbitol. At 21.3%, liquor solids rise to 5.26 t/t if all
remaining solids, including the other 4.9%, leave in liquor.

## Recovery evidence and allocation

Example 3 in [4] cools a pilot-scale slurry from 53 °C to about 18 °C
in six strikes, returning filtrate between withdrawals. The initial
270 lb charge contains 24.11% water and 30.92% mannitol on dry solids,
or 63.36 lb mannitol including crystals already present. Two calculations
for this single cooling pass use total charged mannitol as denominator.

- Assuming pure crystals and all other solids retained in solution, the
  final filtrate assay of 7.03% mannitol on dry solids implies recovery
  (0.3092 − 0.0703) / (0.3092 × (1 − 0.0703)) = **83%**.
- Wet cakes weigh 11, 12, 11.5, 11.2, 11 and 11 lb. Multiplying each
  assayed cake mass by its dry fraction and dry mannitol fraction gives
  30.50 lb mannitol across strikes 3–6. Applying the same weighted wet
  cake composition to strikes 1–2 gives 30.50 × 67.7 / 44.7 ≈ 46.2 lb
  in total, or **73%** of charged mannitol.

The unwashed crude cakes assay only about 75–79% mannitol on dry solids
and include adhering liquor. Example 4 confirms use of hydrogenated invert
sugar in a similar run. **OPEN** — Measure purification and recrystallisation
losses to finished crystals, accounting for seed and wash streams.
Example 5 in [1] reports crystal dry mass relative to total feed solids
after chromatography and repeated recycle, so it cannot establish R.
Utility duties also remain **OPEN**.

**OPEN** — No coproduct credit assigned. Confirm recovery, an outlet and
the required upgrading first. If sold, decide between mass or economic
allocation across crystals and saleable syrup, or substitution against
a demonstrated displaced grade. If discarded, include treatment.

## Source register

1. [US 2015/0307424 A1, published application](https://patentimages.storage.googleapis.com/70/cb/36/e28b526447951b/US20150307424A1.pdf).
   Public patent disclosure, factual use only. No licence to practise implied.
   Count lines from the first text line of each column, excluding headers.
   Printed p. 1, left column lines 10–33 covers fructose selectivity,
   invert feed and direct crystallisation [4]. P. 3, right column lines 13–29
   (Example 3, ¶0050) describes industrial syrup hydrogenation and polishing.
   P. 4, right column lines 16–26 and p. 5, left column lines 1–42
   (Example 5) give the hydrogenate assay (p. 4, lines 17–20) and identify the separation sequence and yield basis.
2. [Kirk-Othmer, Sugar Alcohols](https://doi.org/10.1002/0471238961.1921070112012319.a01.pub2).
   Wiley commercial reference, public bibliographic record only, product identity.
3. [Ullmann, Sugar Alcohols](https://doi.org/10.1002/14356007.a25_413.pub3),
   §4, pp. 15–17. Wiley commercial reference, identity only.
   No licensed numerical data used from either encyclopedia.
4. [US 3,632,656](https://patentimages.storage.googleapis.com/ce/9b/71/b1e785a9f42663/US3632656.pdf).
   Example 3, col. 4 lines 62–75 and col. 5 lines 1–28, gives the charge,
   cooling procedure and strike table. Example 4, col. 5 lines 29–55,
   identifies the invert feed, composition and cooling sequence.
5. [US 3,864,406](https://patentimages.storage.googleapis.com/35/14/68/c8497fed5ca1a6/US3864406.pdf).
   Col. 1 lines 34–39 gives normal and upper mannitol contents for invert
   hydrogenate. Both [4] and [5] are public patent disclosures used for
   facts only. No licence to practise implied.
