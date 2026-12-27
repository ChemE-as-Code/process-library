# Dimer fatty acids and isostearic acid

[Issue #1579](https://github.com/ChemE-as-Code/process-library/issues/1579) · P3 ·
Defined discovery brief for review under #306 and #174. No process ID reserved.
Owner, approval and calculation maturity remain open.

## Recommended scope

Use one joint process for distilled tall oil fatty acids (TOFA) through
distilled, unsaturated C36-rich acid and liquid isostearic acid. Keep the
C54-rich heavy residue and solid straight-chain-rich acids as separate
potential co-products. Record physical flows before allocation. Confirm
grades, markets and disposal routes before assigning credits or burdens.

The coverage registry and local chemical records show no matching route.
Biodiesel-1 converts oil to methyl esters and glycerol-1 refines its glycerol.
Neither produces these cuts. From the issue links, keep tall oil recovery
(#810) and fatty acid preparation (#978, alternate oleic/linoleic feed)
upstream. Share hydrogenation design with #1452. Azelaic acid (#1571)
requires a different carbon split. The scope of #950 and any additional
issue overlap need confirmation before opening children. This check uses
the supplied issue descriptions, without a live issue inventory.

Choose acid-activated montmorillonite for a mixed monoene/diene feed.
It allows oleic acid participation and forms rearranged monomer for
finishing. Older uncatalysed thermal coupling needs polyunsaturates and
avoids clay filtration, but feed enrichment and the resulting branch yield
would need separate evidence. A modified-clay first pass preserves more
reactive linear monomer for further polymerisation, competing with the
isostearic acid objective. Compare these routes at equal feed assay.

## Feed and untreated fractions

[US3632822A](https://patents.google.com/patent/US3632822A/en),
description of the wiped-film still and GC method, Examples 1–4 and 6 and claim 7
(read in the open patent text). Use 1,000 kg dry free acids as the comparison
denominator. **ASSUMED** the charged TOFA is liquid and dry and the filtered acid mass
equals the dry charge for converting GC percentages to indicative kilograms.
No measured cake retention or distillate recoveries support this shortcut.

- Examples 1–2 identify the feed by iodine value 129 and acid number 198.
  The actual component assay is missing. For context only, claim 7 for the
  staged route spans 250–600 kg nonconjugated linoleic and 220–600 kg oleic
  per tonne. These independent limits cannot both be maximised. Other acids
  and impurities require an assay by difference and identification.
- Reference Example 2 follows Example 1 with unmodified acid-activated clay.
  Charge 40 kg clay and 20 kg added water outside the tonne. Agitate the
  liquid slurry in a batch autoclave at 240 °C for four hours under
  self-generated pressure, cool and filter. The analysis implies approximately
  356 kg monomer, 402 kg dimer and 200 kg trimer plus higher material.
  That gives 958 kg and leaves about 42 kg unexplained. Preserve the
  discrepancy pending analytical reconciliation. The method groups higher
  polymers by difference, so the approximate reported figures cannot
  establish a separate physical loss or pure trimer yield.
- In Example 1 the modified catalyst gives 430 kg monomer and 570 kg
  polymer, totalling 1,000 kg. Treating all that monomer again at the
  reported 44% polymer yield adds 189.2 kg, leaving nominally 240.8 kg
  monomer and 759.2 kg combined polymer. The second-stage 5:1 ratio
  applies only to its polymer.
- Example 4’s first pass closes at
  490 + 430 + 80 = 1,000 kg monomer, dimer and heavy material under
  different clay and water conditions. With complete monomer recovery
  (**ASSUMED**), the second pass adds 490 × (0.371 + 0.067) = 214.62 kg
  polymer. The combined 724.62 kg falls 32.38 kg short of the reported
  overall 757 kg equivalent. Verify the denominator and original analyses
  before using that overall yield. Neither case resolves Example 2.
- Example 6 omits the catalyst under Example 1 conditions and finds
  less than about 50 kg polymer equivalent. This control does not measure
  the performance of a dedicated thermal process on enriched feed.

## Separation and product gates

1. Recover monomer overhead in a short-residence vacuum film evaporator
   (Example 1 reports 190 °C and 1 mmHg for this split). Test a second
   film stage to distil dimer from heavier bottoms. Reuse fatty acid
   vacuum and condensation operations. Specify residual monomer and
   trimer limits with the buyer before choosing the second cut point.
   Export both streams as heated liquids **ASSUMED**. Optional dimer
   saturation is a separate grade outside the reference gate.
2. Send the mixed branched and linear monomer overhead to slurry
   hydrogenation, separate gas and catalyst, then cool and press the
   crystals. Deliver branched-rich liquid and a solid cake. For each
   hydrogenation branch add net incorporated hydrogen to recovered
   untreated acid mass and subtract subsequent losses before splitting
   products. Neither the 356 kg monomer equivalent nor the 402 kg dimer
   equivalent gives a hydrogenated product rate.
3. [US7514576B2](https://patents.google.com/patent/US7514576B2/en),
   description of optional hydrogenation and dry fractionation, Example I
   (read online), supports cooling 25 kg of monomer-derived feed from
   60 to 5 °C over seven hours and pressing at 5 °C up to 12 bar.
   Branched C18 accounts for 74.3 wt% of filtrate. Summing the listed
   species gives 89.3 wt% branched and 6.7 wt% linear acids, leaving
   4.0 wt% unassigned on the filtrate basis. This assay gives
   neither liquid recovery nor proof of prior hydrogenation in that run.
   Confirm branching, iodine value, cold-flow target and solid entrainment
   on matched material before setting a sale specification.

## Decision before modelling

Next deliver a block flow diagram with a stream register after scope review.
Capacity, operating calendar, geography, delivery temperatures and grades
are undecided. Exclude upstream acid and hydrogen production, transport and
downstream resin or ester manufacture. No reference monomer recycle.
Determine hydrogen recycle and purge from gas quality and uptake.

- Track oleic (C18H34O2), linoleic (C18H32O2) and saturated straight and
  branched C18H36O2 separately. For ideal addition, two linoleic molecules
  give C36H64O4 and three give C54H96O6. Each reduced double bond consumes
  one H2. Fit dimer and heavier pseudo-components to measured unsaturation
  and molecular mass. Quantify rearrangement, cyclisation, aromatisation,
  light ends, conversion, selectivity and catalyst life before closing balances.
- Test an associating vapour model with activity coefficients against
  vacuum data. Obtain heavy-cut volatility, solid–liquid equilibria,
  kinetics, pressure history and filter yields. Check hot acid corrosion,
  pressure relief, hydrogen isolation and spent catalyst handling.
- Meter heat or fuel, steam, electric drives, vacuum, cooling and
  refrigeration per dry tonne. Account for oily clay, hydrogenation
  catalyst, condensate, vents and off-spec residue. Specific utilities,
  waste rates and integrated plant benchmarks remain unavailable.

## Reference limits

The issue reports reading Ullmann’s [Fatty Acids](https://doi.org/10.1002/14356007.a10_245.pub2)
(pub2, §3.4.4 pp. 101–102, Fig. 35 and §8 p. 110) and
[Dicarboxylic Acids, Aliphatic](https://doi.org/10.1002/14356007.a08_523.pub3)
(pub3, §3.4.2 pp. 14–15 and §4 p. 15). These are qualitative pointers
from the issue, not independently accessed here. Use only citations and
original scope notes for the chapters. Patent facts and derived arithmetic
above are example benchmarks only. No rights to reproduce source material
or clearance to practise patented processes are inferred.
