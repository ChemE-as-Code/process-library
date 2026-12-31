# LED manufacture from sapphire wafers to blue dies

[Issue #1346](https://github.com/ChemE-as-Code/process-library/issues/1346) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

| Route | Commercial evidence | Decision |
| --- | --- | --- |
| GaN on sapphire by metal-organic chemical vapour deposition (MOCVD) | [Toshiba, opening paragraphs](https://www.global.toshiba/ww/news/corporate/2012/12/pr1401.html) describes routine sapphire use on smaller wafers. [Sumitomo, p. 1](https://www.smm.co.jp/en/news/release/uploaded_files/111212_e.pdf) reports large substrate capability for blue and white LEDs. Matching blue wafer starts **OPEN**. | Select because film area and accepted die count connect reactor demand to sales. |
| GaN on silicon | Toshiba's release above announced mass production of packages using silicon-grown chips. Actual starts **OPEN**. | Separate the silicon buffer and substrate removal balance. |
| AlGaInP on GaAs | Route-specific shipments **OPEN**. | Defer red dies with different group V feeds and exhaust chemistry. |
| Phosphor-converted white packages | Toshiba announced white package sales. Conversion-specific volume **OPEN**. | Stop before conversion, which requires a package flux specification. |

The Kirk-Othmer *Light Emitting Diodes* edition, chapter DOI and sections remain
**OPEN**. Use the [issue's section pointers](https://github.com/ChemE-as-Code/process-library/issues/1346)
to distinguish historical chloride growth and finishing
([Electroluminescent Materials and Devices](https://doi.org/10.1002/14356007.a09_255), §§3, 4.1)
from [Crystal Growth](https://doi.org/10.1002/14356007.a08_099.pub2) §8.3 on organometallic deposition
and [Lamps](https://doi.org/10.1002/14356007.a15_115.pub3) §§3, 5.4 on packaging.
No encyclopedia design values enter the screen.

## Product and gate

Count **1,000 tested, singulated blue InGaN/GaN dies** sold to a packager.
Assume a 1.00 mm square die retaining thinned sapphire and a 150 mm incoming wafer
(**ASSUMED**). Wavelength, radiant power and forward voltage acceptance limits are **OPEN**.

Follow [US DOE, LED LCA Part 2, Fig. 5-1 and §5, especially Table 5-4](https://www1.eere.energy.gov/buildings/publications/pdfs/ssl/2012_led_lca-pt2.pdf)
for the stage split and layer sequence. Buy polished sapphire ready for growth.
Include gas delivery, nucleation, n-GaN growth, InGaN/GaN quantum wells and
p-side growth with AlGaN confinement. Purchase trimethylgallium (TMGa),
trimethylindium (TMIn), trimethylaluminium (TMAl), ammonia, hydrogen and
nitrogen carrier and purge gases, and silicon and magnesium dopant sources.

Include lithography, mesa etching, contact deposition and annealing, probing,
back grinding, dicing and sorting. Buy photoresist, developer, acetone and
contact metal targets (DOE Table 5-5). Purchase sulfur hexafluoride (SF₆)
for dielectric etching in GaN patterning (DOE Table 5-5, 0.10 L per 3-inch
wafer). Additional stripper and chlorine-based etch gas are **ASSUMED**.
Meter electricity, cooling and [ultrapure water #815](815-ultrapure-water-semiconductor.md)
at point of use. Exclude water purification, sapphire crystal growth and
precursor manufacture. [Gallium compounds #1016](1016-gallium-compounds.md)
covers GaAs wafers. Count the device steps here only once where they overlap
[semiconductor fabrication #1235](1235-semiconductor-fabrication.md).
Exclude packaging, [phosphor production #1073](1073-luminescent-materials.md)
and [lamp #1060](1060-lamps.md) and luminaire assembly.

Include precursor destruction and solids capture followed by ammonia scrubbing
(**ASSUMED** treatment sequence). Count treatment reagents and water, treated
vent, captured metal residues, spent media and ammonium-bearing blowdown.
Removal fractions for each precursor and ammonia are **OPEN**. Track SF₆ and
chlorine-based etch exhaust separately from MOCVD exhaust. Account for SF₆
destruction and residual releases in etch exhaust treatment.
Send spent solvents, rinse and etch wastewater,
grinding slurry, kerf, edge scrap and rejected dies to waste management.
No co-product credit pending evidence of saleable recovery.

## Screening balance per 1,000 good dies

- **ASSUMED** radial exclusion 3 mm, street width 0.05 mm and combined
  fabrication and test yield 80%. Area approximation gives
  π × (75 − 3)² / 1.05² ≈ 14,772 sites per wafer, ignoring partial boundary
  cells and flats. Expect about 11,818 good dies per start, hence 0.08462
  wafer starts per unit averaged over lots.
- Charge deposition over the full face including scrap. Use only the 3.84 µm
  buffer and n-layer thickness (DOE Table 5-4, buffer plus N row), treated
  as dense GaN. With rounded **ASSUMED** density 6.15 g/cm³ and molar masses
  Ga 69.72 and N 14.01 g/mol, π × 7.5² × 0.000384 × 0.08462 × 6.15 =
  0.0353 g GaN. Dividing by 83.73 g/mol gives 0.422 mmol each of Ga and N,
  or **29.4 mg Ga and 5.91 mg N** minimum for this layer group.
  Alloy compositions for the other layers remain **OPEN**.
- DOE Tables 5-4 to 5-6 give Yole Développement and System Plus Consulting
  estimates per 3-inch (76.2 mm) wafer. **ASSUMED** scaling by full wafer
  area gives (150 / 76.2)² ≈ 3.875 times each input per 150 mm wafer.
  Multiply again by 0.08462 starts for 1,000 good dies.
- On the 3-inch wafer, the same 3.84 µm film contains
  π × 3.81² × 0.000384 × 6.15 / 83.73 ≈ 0.001286 mol each of Ga and N.
  DOE Table 5-4 (buffer + N layer) gives 1.38 g TMGa and 0.42 kg NH₃.
  Each molecule supplies one corresponding atom. Using molar masses in g/mol,
  Ga incorporation is 0.001286 / (1.38 / 114.82) ≈ **11%** and N incorporation
  is 0.001286 / (420 / 17.03) ≈ **0.0052%**.
- Scaling those feeds gives **0.453 g TMGa and 138 g NH₃ per 1,000 good dies**
  for the buffer and n-layer alone. Nearly all ammonia goes to exhaust and
  abatement. Reactions and capture before discharge prevent inferring stack
  emissions from feed losses alone. Current 150 mm production utilisation
  remains **OPEN**.
- The epitaxy steps in DOE Table 5-4 sum to 32.74 kWh per 3-inch wafer,
  or about 127 kWh per 150 mm wafer and **10.7 kWh per 1,000 good dies**.
- DOE Table 5-6 gives **42.57 kWh and 240 L ultrapure water per 3-inch wafer**
  for the whole die fabrication stage, including epitaxy. Use the scaled
  total of **14.0 kWh and 78.7 L per 1,000 good dies** once. The post-epitaxy
  steps (DOE Table 5-5) account for the difference of 42.57 − 32.74 =
  9.83 kWh per 3-inch wafer, or 3.22 kWh per 1,000 good dies. Coverage of
  idle time, cooling and treatment electricity remains **OPEN**.

## Recommendation

Keep **P3** and leave discovery priority pending. Before opening a folder,
obtain a producer's dated run log linking wafer starts and loading to layer
recipes, precursor draw, gas flows, tool meters, wafer maps, accepted bins
and shipped counts. Reconcile chamber cleanout and scrap with measured
abatement inlet and outlet loads and waste transfers over the same campaign.
