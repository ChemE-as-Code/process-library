---
stage: design-brief/v1
issue: 1193
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: dyes and pigments
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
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

Briefs [1192](1192-diazo-compounds.md), [1498](1498-h-acid.md) and
[1662](1662-nitro-nitroso-dyes.md) identify
[#1332](https://github.com/ChemE-as-Code/process-library/issues/1332)
as the reactive dyes issue. This selection overlaps its scope. Agree
ownership of Reactive Black 5 in #1332 before opening a child issue.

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
| Slurry and reaction [3] | Sulfatoethylsulfonyl aniline (para-ester) and H acid (4-amino-5-hydroxy-2,7-naphthalenedisulfonic acid). The [H acid brief](1498-h-acid.md) proposes `h-acid-1` as a candidate only. Neither feed has a committed producer. Water and ice supplied on site. | Coupled liquor stays inside. Any vent or scrubber discharge is **OPEN**. |
| Diazotization and pH control | Sodium nitrite (`sodium-nitrite-1`), hydrochloric acid (`hydrogen-chloride-1`, dilute from 33% to 30%), **ASSUMED** caustic (`chlor-alkali-1`). These are potential library links only. | Dissolved salts follow the liquor. No separate salt recovery or co-product credit. |
| Clarification and drying [3] | Filter medium and drying utilities, quantities **OPEN** | Wet insoluble cake to disposal, evaporated water to exhaust, entrained solids **OPEN**. Filtrate feeds dryer, so no bulk mother liquor purge. |
| Blending and cleaning | Sodium sulfate and wash water | Saleable powder including retained salt. Coloured saline wash effluent to treatment, quantity **OPEN**. |

## Batch balance

Starting facts from [3], in grams, are two para-ester additions of 14.77
and 13.36, H acid 16.37, 30 wt% HCl solution 6.39 and nitrite additions
of 3.63 and 3.28 on a solute basis, each delivered at 30 wt%.
Feed purities and H acid counterion are **OPEN**.

**Stoichiometry and theoretical yield.** Two diazotizations consume two
mol each of para-ester and sodium nitrite. Both diazonium groups couple
to one mol of H acid to form one mol of dye. For pure anhydrous feeds,
the upper bound in mol is the smallest of the following quantities.

- Para-ester gives (28.13 / 281.3) / 2 = 0.0500 mol.
- Sodium nitrite gives (6.91 / 69.0) / 2 = 0.0501 mol.
- H acid gives 16.37 / 319.3 = 0.0513 mol as free acid or
  16.37 / 341.3 = 0.0480 mol as monosodium salt.

At 991.8 g/mol of tetrasodium dye, the free acid case is limited by
para-ester to 49.59 g or 81.2 wt% of the 61.1 g powder. The monosodium
salt limits dye to 47.57 g or 77.9 wt%. An 80 wt% assay would require
48.88 g, a 98.6% yield with free acid and impossible with monosodium salt.

**Screening basis.** Use the lower ceiling and an **ASSUMED** 90% isolated
yield to allow for reaction and recovery losses. This gives 42.81 g dye
and a crude assay of 70.07 wt%. With lossless blending (**ASSUMED**),
500 kg dye requires 713.56 kg crude. Multiply each example gram by
500 / (0.90 × 16.37 / 341.3 × 991.8) = 11.6786 kg/g.
Figures below are calculated before rounding unless marked **OPEN**.

| Batch stream | kg/t | Accounting |
|---|---:|---|
| Para-ester | 328.52 | Both additions |
| H acid | 191.18 | As charged |
| Hydrochloric acid solution | 74.63 | Includes 22.39 HCl |
| Nitrite solution | 269.00 | Includes 80.70 sodium nitrite |
| Additional water, ice and pH reagent solution | W | **OPEN**, total mass |
| Sodium sulfate | 286.44 | Added after drying |
| Finished powder | 1,000.00 | 500 dye + 213.56 other crude solids + 286.44 diluent |
| Combined cake, exhaust and other batch losses | 149.76 + W | By difference, split **OPEN** |

**Assay sensitivity.** At fixed batch charges and powder recovery, each
reaction feed scales with 500 / (61.1 × a) for crude dye mass fraction a.
Below 50 wt% the target cannot be met by dilution.

| Assumed assay | Crude kg/t | Para-ester kg/t | H acid kg/t | 30% HCl solution kg/t | 30% nitrite solution kg/t |
|---|---:|---:|---:|---:|---:|
| 65 wt% | 769.23 | 354.15 | 206.09 | 80.45 | 289.98 |
| 75 wt% | 666.67 | 306.93 | 178.61 | 69.72 | 251.32 |

**Salt load.** With all charged HCl chloride retained as sodium chloride
(**ASSUMED**), 74.63 × 0.30 × 58.44 / 36.46 gives 35.88 kg NaCl equivalent
(using rounded formula masses in kg/kmol). This sits inside the 213.56 kg
non-active fraction. Including sulfate gives 322.32 kg/t identified
formulation salts. The remaining 177.68 kg/t is uncharacterised.
Salt to wastewater is **OPEN** and requires cake moisture, chloride
partition and wash analyses.

**Closure.** Inputs 863.32 + W + 286.44 equal outputs 1,000 + 149.76 + W
using unrounded feed totals (displayed feeds sum to 863.33 kg/t) and
excluding separate cleaning and utility circuits.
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
