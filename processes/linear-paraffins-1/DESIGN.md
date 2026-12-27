# Normal paraffin recovery — issue #1484

## D-001 Scope and evidence

Concept, unreviewed, generic site. ASSUMED 30 t/h slipstream for 8,000 h/a
(about 89.7 kt/a product), 25 years. No DWSIM run. The design represents
a continuous separation. No reaction, catalyst, conversion or reaction heat applies.

* The local refinery-distillation-1 flowsheet S13 supplies the liquid at 45 °C
  and 500 kPa absolute. Normalize its four nonzero mole fractions, then convert
  to mass using formula weights (C 12.011, H 1.008, S 32.06). All normal chains
  use the C12 proxy of linear-alkylbenzene-1. The registry threshold is 98 wt%
  normal material. Product and raffinate leave as liquids at ASSUMED 40 °C,
  150 kPa absolute. Actual C10–13 endpoints and LAB contaminant limits are unknown.
* [CN119823782B](https://patents.google.com/patent/CN119823782B/en),
  English machine translation, Example 1 paragraph 0119 read for the operating
  point, solvent and solvent-free purity. [Application CN119823782A](https://patentimages.storage.googleapis.com/9f/6c/1c/0d7a0d06cd2a8b/CN119823782A.pdf),
  PDF p. 15, description 12/12, paragraph 0156, Table 3, first experiment,
  nC12 column read for recovery. Accessed 2026-12-26. These are pilot results
  on a broader C10–25 cut. Transfer to this assay and scale is ASSUMED.
  Facts only. No rights to practice a patent inferred.
* Discovery pointers from the issue only, full chapters not consulted here:
  Ullmann, [Hydrocarbons](https://doi.org/10.1002/14356007.a13_227.pub3)
  pub3 §§1.3.1 and 2.1.2.1 pp. 5–6, 20 and
  [Adsorption](https://doi.org/10.1002/14356007.b03_09.pub2) pub2
  §§2.2, 8.10, 9.3 pp. 559–561, 611–613, 615. No design inputs or
  licensed content taken from them.

Coverage and supplied tracker scopes put this operation between crude separation
and #1417. #1351 concerns olefins. #1102 shares port switching but separates
different molecules. No new children. A cyclic liquid displacement bed could
share the two solvent columns but needs breakthrough data. Continuous liquid
operation fits the pilot evidence. Gasoline isomerisation consumes the target.
Superfractionation would need much better relative volatility data on overlapping
isomers, and urea adduction adds solids handling. Neither is included.

**Sulfur hold.** The refinery stream is straight-run. The library hydrotreater
is for gas oil. ASSUMED perfect exclusion of benzothiophene from extract and
no poisoning or retention. All sulfur leaves in RAF, with no free removal or
hydrogen credit. This bypass is optimistic. Before scale-up measure sulfur
tolerance and water content, then size pretreatment and include hydrogen,
acid gas and energy if required. No claim of hydrotreated quality.

## D-002 Balance and heat screen

Run scripts/paraffin_balance.py. The liquid 5A simulated moving bed at 235 °C
and 2.5 MPa uses an 80/20 vol% n-heptane/toluene displacer at 1734/1158
volumes per feed volume (Example 1). The equivalent steady split sends 98.2%
of NC12 to extract. Set the combined decalin and tetralin leakage to give
99.6 wt% solvent-free normal content, ASSUMED proportional leakage. This
does not reproduce the patent aromatic assay. After solvent slip the product
is about 99.59 wt% normal. The four-zone cycle (150 s steps in the example)
is averaged. No zone inventories or switching transients are resolved.

All remaining numerical choices are ASSUMED. Use reference densities 820,
685 and 865 kg/m³ for feed, heptane and toluene. Route 35% of each solvent
to extract recovery, the rest to raffinate recovery. Each column returns
99.99% of both lights overhead to M and retains all heavy lumps. Thus makeup
is 3.95 kg/h with no separate purge. The script checks fresh inputs against
both bottoms per lump to 1e-8 kg/h. Flowsheet values are marked assumed
because they come from this external model.

For each column lump the two solvents as light key and everything else
as heavy key. Assume pure distillate, constant molar overflow and
effective relative volatility 4. At the pinch, the liquid and vapour light
mole fractions satisfy y = 4x/(1+3x), giving Rmin = (1-y)/(y-x) = 1/(3x).
For feed light mole fraction z, scripts/check_reflux.py checks both limits.
A saturated liquid feed (x = z) gives minima of 0.489 for extract and 0.509
for raffinate. This screen is not conservative because the 235 °C feeds
largely flash at column pressure. For saturated vapour (y = z), x = z/(4-3z)
and the minima rise to 0.957 and 1.038, respectively. Use reflux 2 in both.

Estimate gross reboil as (1+R) times overhead mass times
330 kJ/kg. Count all feed sensible heat and reboil in the combined column
cooling loads down to 40 °C. No heat recovery. Pump work uses volume times
pressure rise to bed pressure at 70% efficiency, credited as liquid heating.
Use 2.2 kJ/kg/K for all liquids. Fired heat covers remaining sensible duty
and reboil. Cooling water rises from 25 to 35 °C. Internal bed circulation,
valve losses and pressure drops are unresolved.

Next deliverable is a checked separation model. Verify liquid stability,
feed flashing and multicomponent VLE with Peng–Robinson against measured
solvent and cut data before sizing stages. Obtain competitive isotherms,
breakthrough curves, zone flows, guard demand and sieve lifetime. Review
flammable hot liquids, solvent exposure, depressurisation and blocked outlets,
metallurgy and seals. Spent sieve disposal and fugitive losses are unquantified.

## D-003 Inventory comparison

The unallocated demands per kg extract are 2.674 kg kerosene, 1.691 kWh
absorbed heat, 0.00714 kWh pumping and 1.706 kWh cooling. With mass allocation
these become 0.99987 kg, 0.6323, 0.00267 and 0.638 kWh. The local Tier 0
activity n-paraffins-c10-c13-from-kerosene-adsorption in
lci/open/chemicals-feeds-c2.yaml assumes 2.776 kg gross and 1 kg allocated,
1 kWh steam and 0.1 kWh electricity. Higher recovery lowers gross feed.
The allocated heat uses a different carrier. The large power gap warrants
a circulation estimate. These are comparisons with assumptions, not validation.
See lca/README.md for the allocation sensitivity. No impact claim.

**Downstream check.** In the built lci/datapackage.json, the LAB product
activity of linear-alkylbenzene-1 has feed:PAR with atlas_alternative
`market:n-paraffins-c10-c13:GLO` and atlas_plant
`linear-paraffins-1:normal-paraffin-extraction:product:PAR`. With
prefer_atlas enabled the market supplies the input from that sole plant.
Physical use is 9795.54/12500 = 0.78364 kg/kg LAB. The allocated database
amount is 0.69033 because the LAB study assigns 88.093% to LAB.
