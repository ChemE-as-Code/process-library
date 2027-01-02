---
stage: design-brief/v1
issue: 1162
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: pharmaceuticals
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Tetracycline hydrochloride

[Issue #1162](https://github.com/ChemE-as-Code/process-library/issues/1162) · P3 · Unreviewed discovery brief · [Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

Maturity and review are unassessed. No process ID is reserved. Deployment
of the combined route is **unverified**.

## Product and boundary

Select **1,000 kg of dried technical-grade tetracycline hydrochloride**
at **900 g tetracycline base equivalent per kg as delivered** (both
**ASSUMED** for screening). Release assay and pharmacopoeial compliance
are **OPEN**. The patents separately demonstrate tank production of
tetracycline and isolation of its hydrochloride. Chlortetracycline would
reverse the first example's aim of limiting chloride in the medium, and
the USLCI listing establishes no grade. Neither example establishes an
oxytetracycline balance.

Start with purchased ingredients, including dechlorinated corn steep
liquor. Exclude manufacture of sucrose, treated steep liquor, cottonseed
flour, mineral supplements and processing chemicals. Include medium
preparation and sterilisation, seed train and aerobic fed-batch
*Streptomyces aureofaciens* culture. Fed-batch is **ASSUMED**.
Source 1 gives no feed schedule.

Acidify and filter the broth, remove mycelium cake, then precipitate
crude antibiotic from the filtrate and separate spent liquor. Recover
the antibiotic from the solids with aqueous methanol, isolate a urea
adduct, regenerate the base and crystallise the hydrochloride from
organic solvent. Include centrifugation, washing and vacuum drying
(source 2). Include solvent recovery (**ASSUMED**) with recovered solvent
returned internally. Track purge, still bottoms, spent broth, mother
liquors, cake, spent adsorbent and off-gas separately. End at bulk powder
and waste handoff, before formulation and off-site treatment.

The library's `monoclonal-antibody-1` also separates culture from
purification. Its CHO cells produce an IgG captured by Protein A and
subjected to viral clearance (source 3). Here the product is a small
molecule recovered through changes in solubility. Antibody purification
yields and utility loads cannot fill these gaps.

## Fermentation evidence

Source 1, PDF p. 3, example VII, second run, gives the following
*calculated* conversions of the reported tank size, elapsed time and
titre. Nominal capacity was about **113.6 m³** (US gallons **ASSUMED**),
culture time **70 h** (2.92 days) and titre **1.023 g/L**.
Use the stated tetracycline titre directly (**ASSUMED** specific to
tetracycline). The differential assay describes the antibiotic mix,
not the purity of dried salt.

Actual working fill is **OPEN**. For one **ASSUMED** 100 t medium batch,
the *calculated* charges from source 1 (weight basis, PDF pp. 2–3)
are 4,000 kg sucrose, 2,500 kg treated corn steep liquor, 1,000 kg
cottonseed endosperm flour, 750 kg calcium carbonate, 200 kg ammonium
sulfate, 3 kg zinc sulfate heptahydrate and 20 kg iron chelator.
The remaining 91,527 kg is unallocated medium mass (*calculated*).
Seed and feed splits, turnaround, air flow, oxygen uptake, agitator
power, sterilisation and aeration energy and cooling duty are **OPEN**.

## Recovery and balance

Source 2, PDF p. 3, example I, reports inconsistent yields. The step
fractions below are *calculated* from its percentages. Applying them
to source 1 broth on a common activity basis is **ASSUMED**. Work
backwards from 900 kg base equivalent in the powder (*calculated*).

| Stage | Fraction retained | kg base equivalent leaving (*calculated*) |
| --- | ---: | ---: |
| Harvest | — | 1,578.39 |
| Clarification, precipitation and solvent recovery of active | 0.78 | 1,231.15 |
| Urea adduct | 0.81 | 997.23 |
| Regenerated base | 0.95 | 947.37 |
| Hydrochloride isolation through drying | 0.95 | 900.00 |

The product of the fractions gives **60.02%** to base and **57.02%**
to dry salt (*calculated*), versus 0.67 and 0.64 respectively
(*calculated* conversions of the patent's aggregate percentages).
The discrepancy is **OPEN**. Keep the step calculation for traceability.
Separate filter, wash and dryer efficiencies are **OPEN**.

At the selected titre this requires **1,542.91 m³** harvest and leaves
**678.39 kg** base equivalent unrecovered (*calculated*). Its distribution
between solids, liquids and degradation is **OPEN**. The powder contains
100 kg beyond base equivalent (*calculated*), including the hydrochloride
contribution. Only the active balance closes. Total mass closure needs
harvest per batch, water, gas exchange, reagents, solvent makeup and
measured wet waste and vent masses (**OPEN**).

## Sources and reuse

1. [US 2,763,591](https://patents.google.com/patent/US2763591A/en),
   PDF p. 2 (medium basis) and p. 3, example VII (paired tank trials).
2. [US 3,037,973](https://patents.google.com/patent/US3037973A/en),
   PDF pp. 2–3 (activity convention and example I through salt drying).
   Both public patent disclosures are used for individual facts and
   independent calculations only. No licence to reproduce their text
   or figures is assumed.
3. [Library antibody design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/monoclonal-antibody-1/README.md),
   opening paragraph, repository design material under CC BY 4.0.

No inventory values or encyclopedia data were used.
