# Synthetic mullite grain (#1694)

**Proposed reference case for review.** Sinter kaolin and aluminium hydroxide
briquettes in a rotary kiln. This gives a continuous solids route with a
checkable dehydration balance and keeps melting and casting outside the first
study. The choice implies no cost or energy advantage. `synthetic-mullite`
remains a P3 candidate under #306 and #174. Capacity, geography and acceptance
are OPEN. Calculation maturity and validation are unassessed.

## Gate and variants

Use **one tonne of dry, cooled, graded refractory grain** at the bulk bin.
ASSUMED screening specification on dry mass: 71–73% Al₂O₃, total Fe as
Fe₂O₃ ≤0.5%, Na₂O + K₂O ≤0.3%. These are proposed purchasing criteria.
Agree sieve cuts, moisture, other heavy metals, density, residual glass and
minimum mullite phase fraction with a refractory user. Bulk chemistry alone
cannot establish phase purity.

1. Receive dry beneficiated kaolin and powdered gibbsite. Check moisture,
   oxide assays and ignition loss before proportioning. Limit incoming alkalis
   and iron since magnetic separation only addresses susceptible particles.
2. Mix with binder water, press briquettes, dry, dehydroxylate and sinter in
   the fuel-fired rotary kiln. Cool before crushing. Include combustion air,
   exhaust handling, dust collection and cooler air.
3. Crush, screen, return oversize to crushing and remove tramp iron
   magnetically before releasing each cut. Record fines, filter dust and
   magnetic rejects separately. Reuse of fines depends on contamination
   and briquette strength.
4. Exclude mining, beneficiation, Bayer refining, upstream utility generation,
   transport and downstream brick forming and firing for steel or glass plants.

A tunnel kiln would change setting, handling and thermal history. The patent
below instead separates preliminary calcination and milling from final firing.
For **fused mullite**, switch to calcined alumina and kaolin, melt in a
Higgins or tilt-pour arc furnace, solidify and cool before the same finishing
train. Fused zirconia-mullite requires a separate Zr-bearing feed assay and
phase specification. Beneficiated and calcined andalusite, kyanite or
sillimanite can supply mullite with a silica-rich glass phase. Treat those
as substitute aggregates with their own mineral recovery and firing boundary.

## Coverage and handoffs

No synthetic mullite entry was found in `coverage.yaml`, the process tree or
`chemicals/chemicals.yaml`. The issue descriptions available here identify
#1154 as the downstream refractory family and #1158 as sodium silicate,
a different product. No child proposed. A live issue duplicate check remains
open before any split.

- `alumina-1` supplies a possible calcined feed subject to impurity checks.
  Its gibbsite is internal, so procure hydroxide independently for sintering.
- Reuse the kiln heat accounting approach of `cement-clinker-1` and compare
  electric furnace boundaries with `silicon-carbide-1`. Its Acheson resistance
  furnace cannot establish arc consumption.
- Compare feed preparation with `quartz-sand-1` and kiln dust handling and
  classification with [diatomite #1528](1528-diatomite.md). Neither supplies
  the required kaolin assay or establishes a saleable fines credit.
- Whiteware shares clay preparation and firing but ends in shaped ceramics.
  No whiteware brief was present in this checkout to verify that distinction.

## Independent mass check

ASSUMED pure kaolinite and gibbsite, full reaction to ideal 3Al₂O₃·2SiO₂,
no side phases. The net solids reaction needs no catalyst.

    Al₂Si₂O₅(OH)₄ + 4 Al(OH)₃ → Al₆Si₂O₁₃ + 8 H₂O

Divide each stoichiometric mass by the formula mass of mullite and multiply
by 1,000. Using the atomic masses below gives 71.795% Al₂O₃ equivalent.
Results in kg per tonne before handling losses, rounded independently:

| Stream | Mass | Al | Si | O | H |
|---|---:|---:|---:|---:|---:|
| Kaolinite in | 605.936 | 126.658 | 131.841 | 337.974 | 9.463 |
| Gibbsite in | 732.338 | 253.317 | 0 | 450.632 | 28.389 |
| Total in | 1338.273 | 379.975 | 131.841 | 788.606 | 37.852 |
| Grain out | 1000.000 | 379.975 | 131.841 | 488.185 | 0 |
| Structural water out | 338.273 | 0 | 0 | 300.421 | 37.852 |
| Total out | 1338.273 | 379.975 | 131.841 | 788.606 | 37.852 |

Kaolinite contributes two water equivalents (84.568 kg), gibbsite six
(253.705 kg). ASSUMED dry loss on ignition (LOI) consists solely of this
structural water, 25.28% of dry charge. Extra volatile loss is ASSUMED zero.
Replace this estimate with measured LOI without counting structural water twice.

**Illustrative delivered tonne.** ASSUMED 10 kg of unrecovered fired dust of
grain composition per tonne sold, 30 kg of added liquid water fully evaporated
and no other net rejection. Scale the reaction by 1.01. Inputs are 611.995 kg
kaolinite, 739.661 kg gibbsite and 30 kg water. Outputs are 1,000 kg grain,
10 kg dust and 371.656 kg vapour (341.656 kg structural plus 30 kg free).
Dust carries the same elemental fractions as grain and free water passes
through unchanged in composition. Combustion gases are outside this material
check. Actual graded yield requires measured screen splits and dust assays.

## Evidence needed for the next decision

Next propose a **block flow diagram with a stream inventory** after review of
the grade and feed assays. Seek paired kiln feed and graded output records
with fuel per saleable tonne. The theoretical oxide fraction and LOI provide
chemical checks only. No matched plant benchmark was verified.

- Kiln fuel, fans, presses, crushing and screening power, cooling demand,
  heat recovery, steam requirement and alternative arc electricity are OPEN.
- Obtain firing temperature profile, pressure, residence time, per-pass and
  overall conversion, glass and residual oxide fractions, recycle splits and
  measured kinetics. Start with solid enthalpies and ideal exhaust gas.
  Validate Al₂O₃–SiO₂ phase data including flux impurities before predicting
  melt formation. No liquid separation equilibrium is required here.
- Review respirable mineral dust at transfers, hot solids, rotating equipment
  and molten splash for fusion. Confirm lining compatibility, wear metals,
  exhaust controls and reject disposal before equipment selection.

## Source register

- [Ullmann’s, Silicates](https://doi.org/10.1002/14356007.a23_661),
  original edition, §§2.5–2.7 pp. 538–544 and §2.8 pp. 544–546.
  Wiley proprietary. [Issue #1694](https://github.com/ChemE-as-Code/process-library/issues/1694)
  records the production-section read. Only its qualitative route notes were
  available here. No chapter data or illustrations reused.
- [US3758318A, Production of mullite refractory](https://patents.google.com/patent/US3758318A/en),
  1973 grant, abstract and summary of invention reviewed online. Public US
  patent disclosure, no general reuse licence assumed. Feed pairing and
  staged processing only. No direct kiln performance inferred.
- [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/), MIT,
  installed `chemicals.elements.periodic_table` queried for atomic masses
  in u (Al 26.981538, Si 28.0855, O 15.9994, H 1.00794). All balances
  above are original calculations.
