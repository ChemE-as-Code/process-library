# Native starch extraction

[Issue #725](https://github.com/ChemE-as-Code/process-library/issues/725) proposes
maize wet milling as the reference process for saleable native starch, with
cassava extraction as the first comparison. This is an unreviewed discovery
brief under [#306](https://github.com/ChemE-as-Code/process-library/issues/306)
and [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity is unassessed. The issue recommends P1
for an established commercial process.

## Route choice

Maize has both an industrial process description [1] and a conventional
dry yield breakdown [2]. Steeping transfers soluble grain matter into water.
Recovering that liquor with fibre changes both feed production and the water
load on the evaporator. Cassava brings water in the fresh root itself.
Measure root moisture and juice removal before comparing freshwater demand.

The following are **ASSUMED** first flowsheet boundaries based on the route
identities in [3]. Keep each variant separate. All wet stream rates, assays
and outlets for recovered materials are **OPEN**.

| Feed and operations before starch dewatering and drying | Wet fractions to track for recovery | Separate effluent candidates after reuse |
| --- | --- | --- |
| Clean maize kernels, sulfurous steep, coarse milling, germ cyclones, fine milling, fibre screens, starch–protein centrifuges and starch washing [1] | Germ, fibre, gluten and soluble solids in steepwater | Wash circuit bleed and rejected liquor |
| Fresh cassava roots, washing, rasping, screening and centrifugal starch washing | Peel, fibrous pulp and expressed juice | Dirty root wash and unrecovered juice including cyanogenic compounds |
| Wheat flour, batter preparation and three-phase decanting, with hydrocyclone separation as an alternative | Gluten, B-starch and pentosan-rich fibre alongside A-starch | Soluble material in wash purge |
| Whole potatoes, washing, rasping, juice separation, screening and centrifugal refining | Pulp and protein-bearing potato juice | Soil wash and residual liquor after protein recovery |
| Milled rice, alkaline steep, wet grinding, protein separation and washing | Protein-rich extract and screened fibre | Spent alkaline liquor and rinse water |

For cassava, close the root water, added wash water, wet pulp, cake,
evaporated water and discharge together. Credit juice recovery only where
a destination is verified. Potato slicing water would require a separate
feed specification and upstream boundary.

## Library overlap

No entry in `coverage.yaml` produces native starch. `bioethanol-1` dry-grinds
grain and ferments the hydrolysate. `cellulosic-ethanol-1` processes corn
stover. `lactic-acid-1` takes glucose syrup, requiring conversion after
starch isolation.

Washed slurry could leave before drying for
[modification #726](https://github.com/ChemE-as-Code/process-library/issues/726),
[maltodextrin #728](https://github.com/ChemE-as-Code/process-library/issues/728)
or [glucose syrup and dextrose #729](https://github.com/ChemE-as-Code/process-library/issues/729).
Check the dry feed requirement for
[dextrins #727](https://github.com/ChemE-as-Code/process-library/issues/727).
[Fructose syrup #730](https://github.com/ChemE-as-Code/process-library/issues/730)
and [sorbitol #702](https://github.com/ChemE-as-Code/process-library/issues/702)
are further downstream. Count each starch stream at only one handoff.

## Maize basis and battery limits

| Item | Proposed treatment (**ASSUMED**) | Specification still **OPEN** |
| --- | --- | --- |
| Functional unit | 1 t dry starch product solids at the mill gate, excluding all water | Dry starch assay for conversion to pure polymer mass |
| Feed in | Clean whole maize after removal of broken grain and foreign matter [2]. Farming and cleaning outside | Receipt moisture, starch, protein, oil, fibre and soluble solids |
| Steep inputs | SO₂ and fresh process water enter. Include steep tanks and liquor withdrawal | SO₂ dose, uptake, losses and water makeup |
| Water circuit | Recycled wash water enters upstream operations internally. Count only external makeup as intake | Recycle flows, condensate return and bleed |
| Product out | Include dewatering and flash drying to unmodified native maize starch powder. Exclude packaging and conversion | Contract moisture, protein, ash, residual sulfite and viscosity limits |
| Germ and gluten out | Export separate wet germ and dewatered gluten. Exclude oil extraction and meal drying | Cake solids and entrained starch |
| Fibre and steepwater | Include fibre pressing and steepwater evaporation. Both fractions leave together as wet gluten feed. Exclude feed drying | Fibre moisture, liquor concentration and solids split |
| Other outputs | Dryer exhaust, vent losses and wastewater cross the gate. Treatment outside | Dust, vapour, sulfur and aqueous losses |

Use wet-basis moisture throughout. For water mass fraction `w` in the powder,
saleable tonnes per functional unit equal `1 / (1 − w)`. The slurry alternative
needs its own solids measurement and excludes the powder dryer.

## Dry maize closure check

On 1,000 kg cleaned maize dry matter, apply the conventional model fractions
in [2], Table 3 and its footnote. These are model yields. Mapping them to
wet exports uses **ASSUMED** conservation of dry matter during finishing.

| Destination | Calculation | kg dry matter |
| --- | ---: | ---: |
| Native starch product | 1,000 × 0.667 | 667 |
| Fibre plus recovered steep solubles | 1,000 × 0.194 | 194 |
| Germ | 1,000 × 0.077 | 77 |
| Gluten fraction | 1,000 × 0.062 | 62 |
| Total out | 667 + 194 + 77 + 62 | 1,000 |

**Closure residual** = 1,000 − (667 + 194 + 77 + 62) = **0 kg dry matter**
at reported precision. Divide each mass, including feed, by 0.667 for
kg per tonne of dry starch product. Adding steepwater solids again would
overstate recovery. The dry split cannot establish actual losses or close
water and sulfur balances. No maize factors transfer to cassava.

## Before a balanced inventory

- **OPEN — heat and power.** Obtain steep water flow, inlet and holding
  temperatures and heat losses. Measure evaporator feed and concentrate
  solids, steam economy and condensate reuse. For each dryer obtain cake
  and product moisture, air humidity and temperatures, fuel and exhaust
  losses. Meter milling, pumping and centrifugal separation electricity.
- **OPEN — effluent.** For each feed measure intake, recycle, water in
  coproducts, vapour and discharge over the same operating period. Sample
  individual purges for suspended solids, COD, nitrogen and pH. Include
  sulfur species for maize and cyanide for cassava. Verify treatment
  destinations before assigning any stream to recovery.
- **OPEN — allocation.** Establish saleable coproduct grades and destinations
  before choosing how to distribute burdens among starch and coproducts.

## Source register

1. US EPA, [AP-42, Corn Wet Milling](https://www.epa.gov/sites/default/files/2020-10/documents/c9s09-7.pdf),
   §9.9.7.2, pp. 9.9.7-1 to 9.9.7-3. Process description read in excerpts.
   US federal government work, public domain in the US. Process facts only.
2. Ramírez et al., [Enzymatic corn wet milling: engineering process and cost model](https://pmc.ncbi.nlm.nih.gov/articles/PMC2633287/),
   Table 3, conventional column and basis footnote, and Results and discussion,
   Process model, Grain handling. Read these excerpts. [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/).
   Conventional comparator converted to masses here. Enzymatic yields excluded.
3. [Ullmann’s, Starch](https://doi.org/10.1002/14356007.a25_001.pub4),
   §§8.1–8.5, pp. 124–126. Proprietary Wiley publication. Only the
   [issue cross-reference](https://github.com/ChemE-as-Code/process-library/issues/725)
   was read. Route identification only, no numerical data.
