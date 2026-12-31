# Agricultural controlled release — sulfur-coated urea

**P3 · unreviewed** discovery brief for [#1314](https://github.com/ChemE-as-Code/process-library/issues/1314)
under #174 and #306. Discovery priority pending qualification.

## Product and demonstration

Sell **one metric tonne of free-flowing, wax-sealed sulfur-coated urea**
as bulk nitrogen fertiliser at loadout, before blending, packaging or field use.
[Penn State Extension, “Coated ureas”](https://extension.psu.edu/enhanced-efficiency-nitrogen-fertilizers-for-turfgrasses)
describes sulfur coating on prills or granules, wax as an optional sealant
for shell defects and faster nitrogen release from imperfect coatings.
**OPEN** verify the typical commercial N range and test whether handling
damages the coating and accelerates release.

[US3991225A, column 11 and Example III, note b](https://patents.google.com/patent/US3991225A/en)
identifies commercial granular urea (98% −6 +10 mesh) as the substrate.
Example III names no other substrate. It reports a large pilot run with flights and a deflector pan at
4,000 lb/h × 0.45359237 kg/lb ÷ 1,000 = **1.81 t/h**. Select the
20.5% coating case. In the patent's seven-day immersion test (50 g product
in 250 mL water at 100 ± 1 °F), 14% of the urea dissolved, compared with
20% at equal loading in the slower-throughput smooth drum. Use 14% as a
performance benchmark. It measures the fraction of core urea released,
not the nitrogen grade or a field lifetime. **OPEN** commercial deployment
of this recipe, sustained saleable throughput, buyer tolerances for release,
size, abrasion and moisture, and a guaranteed N assay.

**ASSUMED** purchased prills and `urea-1` prills can both achieve the
granular benchmark of 14% seven-day dissolution at 20.5% coating by mass.
**OPEN** check each feed’s size distribution and surface suitability for
uniform coating. Run a coating trial on each feed at that loading and
repeat the immersion test before and after bulk handling.

## Mass basis per tonne of accepted product

Read coating percentages as shares of finished mass, including both finishes.
The following are retained masses. **ASSUMED** complete retention and no
rejects only for translating them into preliminary purchases.

- Total coating = 1,000 × 0.205 = **205 kg**, including 1,000 × 0.02 =
  **20 kg each** of microcrystalline wax and diatomaceous earth.
- Elemental sulfur = 205 − 20 − 20 = **165 kg**.
- Fertiliser urea prills = 1,000 − 205 = **795 kg**. Relative to the
  uncoated feed the coating addition is 205 / 795 = **25.8%**.
- At **ASSUMED** 46.5% total N in the prills and no N in the coating,
  795 × 0.465 = **369.7 kg N/t**, nominal **37.0% N**. This nitrogen
  is already in the core mass. The elemental sulfur content is
  165 / 1,000 = **16.5% S** from the shell alone.

For a measured single-pass acceptance fraction *y* by mass, with no
rework and uniform composition (**ASSUMED**), divide each retained input
by *y* and allow 1,000 × (1/*y* − 1) kg of rejects per accepted tonne.
**OPEN** measure component losses separately if fines are enriched in
coating or bare urea.

## Coating plant boundary

Buy finished prills, sulfur, wax and conditioner. Exclude synthesis,
concentration, prilling and manufacture of coating inputs. For integration,
replace purchased prills with the tower discharge from `urea-1`
(`process/design-basis.yaml`, D-003, assumed grade above). Its assumed
343.15 K outlet precedes cooling, screening and storage. Account for these
operations at the interface and check size and actual inlet temperature
before crediting any preheat.

**ASSUMED** plant sequence based on the pilot coating method and the wax
finishing reference below.

1. Screen and preheat prills. Melt sulfur and pump it through hydraulic
   nozzles onto the falling curtain of solids in the rotating drum.
2. Let sulfur solidify, apply molten wax, cool to set the seal and dust
   with diatomaceous earth for flowability. The cure is physical setting.
   [US5219465A, background](https://patents.google.com/patent/US5219465A/en)
   explains why soft wax needs a conditioner.
3. **ASSUMED** finish with screening, lot testing and bulk transfer.
   Include heat for preheating and melt service, electricity for drives,
   pumps and fans, and cooling air. **OPEN** duties per tonne, setting
   time, heat losses and actual utility supply.

**ASSUMED** segregate fines, agglomerates and failed lots for assessment.
Count approved rework internally and send unrecoverable material, collected
dust and melt residues to waste treatment. No saleable co-product identified.
Track cooling and extraction exhaust for entrained fertiliser, sulfur and
conditioner dust, and any wash water for dissolved urea and suspended solids.
**OPEN** capture efficiency, vent composition, cleaning method, waste routes,
reject rates and gross purchases per accepted tonne.

Harvey M. Goertz’s Kirk-Othmer chapter
[Controlled Release Technology, Agricultural](https://doi.org/10.1002/0471238961.0107180907150518.a01)
(first published 4 December 2000) places controlled-release fertiliser
manufacture within scope. Only public metadata and the abstract were used.
**OPEN** edition and detailed section review. No chapter design values used.
