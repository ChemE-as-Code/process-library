# Dyes, general survey — C.I. Reactive Black 5

**Unreviewed** discovery brief for [#1193](https://github.com/ChemE-as-Code/process-library/issues/1193)
under coverage tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)
and parent [#306](https://github.com/ChemE-as-Code/process-library/issues/306).
P3. Calculation maturity and review are **not assessed**. No ID reserved.
Deployment of the selected route is **OPEN**.

## Selection

Choose the vinyl sulfone reactive class and **C.I. Reactive Black 5**
(Black KN-B, C.I. 20505, CAS 17095-24-8), the tetrasodium dye with two
sulfatoethylsulfone groups [1, 2]. The survey title [5] supplies the scope.
Reactive describes how the dye fixes to fibre. Its two azo bonds also put
it in a structural class already sampled here. The distinction matters
for purchasing because this synthesis introduces both reactive arms via
para-ester.

The following checks cover manufacture, excluding downstream colour removal.

| Briefs checked in this directory | Scope already represented |
|---|---|
| `863-azo-dyes.md`, `953-disperse-dyes.md`, `897-cationic-dyes.md` | Acid Orange 7, Disperse Red 1 and Basic Blue 41. None couples two para-ester charges onto H acid to make KN-B. |
| `1250-sulfur-dyes.md`, `861-azine-dyes.md`, `1042-indigo-dyes.md`, `1084-metal-complex-dyes.md` | Reduced sulfur black, nigrosine, indigo and Acid Black 172 use different colour bodies. |
| `1091-methine-polymethine-dyes.md`, `1099-naphthalimide-dyes.md`, `1662-nitro-nitroso-dyes.md`, `1262-triarylmethane-diarylmethane-dyes.md`, `1001-fluorescent-dyes-pigments.md` | Basic Yellow 28, Pigment Violet 29, Disperse Yellow 42, malachite green and fluorescent pigment leave reactive powder manufacture uncovered. |

## Route decision

| Candidate | Demonstrated scale and endpoint | Verdict |
|---|---|---|
| Stage both diazotizations and couplings in one batch [3] | Bench preparation in a 500 mL beaker gives 61.1 g spray-dried KN-B | Select for its isolated powder mass. Plant throughput and batch reproducibility are **OPEN**. |
| Diazotize with surplus para-ester, couple H acid then acetyl-J acid [4] | Bench example includes a 0.1 mol acetyl-J acid slurry. The endpoint is aqueous mixed black containing Reactive Orange 78. | Reject for single-dye sale. Isolated RB5 yield is **OPEN**. |

In [3] the first cold diazotization precedes acidic coupling with H acid.
After eight hours the operator adds fresh para-ester, cools again for
diazotization at 0–5 °C and completes coupling at pH 3–5.5. Filter out
insolubles and spray dry the filtrate. Standardisation by blending follows
drying here (**ASSUMED**).

## Plant gate and purchases

Functional unit (**ASSUMED**) is **1 t standardised dried powder** at the
plant gate containing exactly 50 wt% active tetrasodium dye, with anhydrous
sodium sulfate as added diluent. The commercial comparator [2] specifies
a minimum of 50% dye. Its actual formulation, moisture and colour strength
are **OPEN**. Exclude packaging, upstream synthesis, textile application
and downstream waste treatment.

| Operation | Purchased or supplied at boundary | Outlets and disposition |
|---|---|---|
| Slurry and reaction [3] | Sulfatoethylsulfonyl aniline (para-ester) and H acid (4-amino-5-hydroxy-2,7-naphthalenedisulfonic acid). No direct producer found for either. Water and ice supplied on site. | Coupled liquor stays inside. Any vent or scrubber discharge is **OPEN**. |
| Diazotization and pH control | Sodium nitrite (`sodium-nitrite-1`), hydrochloric acid (`hydrogen-chloride-1`, dilute from 33% to 30%), **ASSUMED** caustic (`chlor-alkali-1`). These are potential library links only. | Dissolved salts follow the liquor. No separate salt recovery or co-product credit. |
| Clarification and drying [3] | Filter medium and drying utilities, quantities **OPEN** | Wet insoluble cake to disposal, evaporated water to exhaust, entrained solids **OPEN**. Filtrate feeds dryer, so no bulk mother liquor purge. |
| Blending and cleaning | Sodium sulfate and wash water | Saleable powder including retained salt. Coloured saline wash effluent to treatment, quantity **OPEN**. |

## Batch balance

Starting facts from [3], in grams, are two para-ester additions of 14.77
and 13.36, H acid 16.37, 30 wt% HCl solution 6.39 and nitrite additions
of 3.63 and 3.28 on a solute basis, each delivered at 30 wt%.
Feed purities and H acid counterion are **OPEN**.

**ASSUMED** crude powder assay is 80 wt% for screening, with lossless
blending. All quantities below are *calculated* kg per functional unit
unless marked **OPEN**. Required crude is 500 / 0.80 = 625 kg, giving
a multiplier of 625 / 61.1 kg per example gram. For measured assay
fraction a, replace 625 with 500 / a. Below 50% the target cannot be
met by dilution.

| Batch stream | kg/t | Accounting |
|---|---:|---|
| Para-ester | 287.75 | Both additions |
| H acid | 167.45 | As charged |
| Hydrochloric acid solution | 65.36 | Includes 19.61 HCl |
| Nitrite solution | 235.61 | Includes 70.68 sodium nitrite |
| Additional water, ice and pH reagent solution | W | **OPEN**, total mass |
| Sodium sulfate | 375.00 | Added after drying |
| Finished powder | 1,000.00 | 500 dye + 125 other crude solids + 375 diluent |
| Combined cake, exhaust and other batch losses | 131.17 + W | By difference, split **OPEN** |

**Salt load.** With all charged HCl chloride retained as sodium chloride
(**ASSUMED**), 19.61 × 58.44 / 36.46 = 31.43 kg NaCl equivalent
(using rounded formula masses in kg/kmol). This sits inside the 125 kg
non-active fraction. Including sulfate gives 406.43 kg/t identified
formulation salts. The remaining 93.57 kg/t is uncharacterised.
Salt to wastewater is **OPEN** and requires cake moisture, chloride
partition and wash analyses.

**Closure.** Inputs 756.17 + W + 375 equal outputs 1,000 + 131.17 + W
to displayed precision, excluding separate cleaning and utility circuits.
This checks bookkeeping only. The residual includes water from the two
solutions and cannot establish measured evaporation or chemical yield.
Obtain a full charge sheet, powder assay and weighed waste streams before
advancing beyond discovery.

## Source register

Only factual identifiers, conditions and quantities are used in original
wording and calculations. Bracketed numbers identify the evidence.

1. [Colorkem product listing](https://www.colorkem.com/reactive-black-5-12225-25-1-17095-24-8-product/), heading, Other Name and colour index number fields. Commercial synonym and index cross-check. Use the CAS selected by [2] since this listing gives two.
2. [Sigma-Aldrich 306452](https://www.sigmaaldrich.com/US/en/product/sial/306452), product heading, CAS, form, InChI and general description. Public powder specification and molecular identity only.
3. [CN102516808A](https://patents.google.com/patent/CN102516808A/en), indexed English description, preparation beginning with 14.77 g para-ester and ending with 61.1 g KN-B. Batch facts from the search extract. Google Patents declined automated access. Full text, example numbering and translation check **OPEN**.
4. [US10669425B2](https://patents.google.com/patent/US10669425B2/en), indexed method steps (a)–(f) and example passage referring to the 135 g slurry from step 1. Route and scale facts only. Full-page verification **OPEN**.
5. [Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007), *Dyes, General Survey*, title from issue #1193 only. Chapter edition, DOI and sections **OPEN**. No design data taken.
