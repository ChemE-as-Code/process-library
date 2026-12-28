# Salicylate esters

Sourcing brief for [#1692](https://github.com/ChemE-as-Code/process-library/issues/1692)
under #306 and #174. No process ID reserved. Calculation maturity and review
are both **not assessed**.

Start with **methyl salicylate from salicylic acid and methanol**. Both
feeds have library suppliers, a published batch example gives a charge and
work-up, and the light alcohol can be recovered. The ester could also
supply two of the variants below. The main uncertainty is the cost in
steam and wastewater of handling the large methanol and acid charges.

## Coverage and feed interfaces

The salicylate isomerisation in `coverage.yaml` concerns dipotassium
salicylate. No matching ester production entry was found in the coverage
list or local catalogue. The issue descriptions available for this check
were limited to #1692 and its cross-references. Recheck the live issue
list, especially the ester (#973) and fragrance (#998, #1037) scopes,
before opening children. None are proposed here.

Supplier assays below come from the main-product records in
`processes/<id>/process.yaml`.

- `salicylic-acid-1` (#507) supplies dried solid at 99.7 wt% acid,
  including 0.2 wt% water and 0.08 wt% sodium sulfate in the product.
  It meets the **ASSUMED** minimum of 99.7 wt% for this screen. Correct
  the charge for assay and include incoming moisture and salt before
  modelling equilibrium and residue. `acetylsalicylic-acid-1` is a sibling
  consumer of this acid.
- `methanol-1` supplies liquid Grade AA methanol. Confirm water in the
  blended fresh and recovered feed. Check concentrated liquid acid from
  `sulfuric-acid-1` against the required assay once established.
- For benzyl ester, `benzyl-alcohol-1` (#154) models 99.98 wt% alcohol
  and `benzyl-chloride-1` (#590) models 99.86 wt% chloride. Check ether
  and chlorinated impurities against the fragrance specification. The
  chloride option also needs a defined sodium salicylate supply. The
  upstream acid plant's finished product cannot directly fill that role.

## Route evidence

Ratios are calculated moles of alcohol per mole of acid. Catalyst
percentages are mass of concentrated sulfuric acid charged relative to
salicylic acid. Neither reflux example establishes reaction pressure,
continuous water removal or equilibrium conversion.

| Product and evidence | Reaction and reported conditions | Separation and decision |
| --- | --- | --- |
| Methyl, M example 1, steps 1–3 | Salicylic acid with methanol, about 10 equivalents (900% excess), 29% sulfuric acid charge, reflux near 93 °C for 5.5 h | Separate aqueous phase after cooling, wash with 5% sodium carbonate then water, collect the 115–117 °C vacuum cut (reported 18–20 mmHg). Verify pressure convention and reflux temperature before sizing. |
| Methyl alternative, R background and examples 5–6 | Example 5 used a 5.86 g resin bed at 120 °C with about 17 methanol equivalents and 10 min residence time. Reported analytical ester yield was 87.3% | Compare bed life, pressure drop, regeneration and extra alcohol recovery against the salt burden below. |
| Isoamyl, I example 1, steps 1–3 | U gives no route. I uses salicylic acid and isoamyl alcohol, about 9.7 equivalents (870% excess), 34% sulfuric acid charge, 98–105 °C reflux for 5 h | Post-reaction water split, carbonate and water washes, vacuum fractionation. About 80% reported yield applies only to this variant. Verify alcohol isomer composition. |
| Benzyl, U §6 | Transesterify methyl salicylate with benzyl alcohol or react sodium salicylate with benzyl chloride | Screen alcohol exchange first for shared methanol recovery. Chloride substitution produces a separate NaCl load. |
| Phenyl, U §6 | Acid-catalysed condensation with phenol or exchange of methyl salicylate with sodium phenoxide | Compare water removal with management of sodium species and phenol recovery. Check phenol supply from `acetone-1` (#1142). |

For the benzyl and phenyl routes, catalyst details, excess, temperature,
water management and conversion remain open. No industrial market share
is inferred from patent examples.

For methyl esterification the equilibrium constant is
`K(T) = a(ester) a(water) / [a(acid) a(methanol)]`, using liquid activities.
Increasing methanol activity or removing water favours ester formation.
Total reflux alone returns condensed water. A downstream decant cannot
raise conversion in the preceding batch. A verified K(T), activity
coefficients and conversion versus time at the stated charge are missing.

## Reference boundary and tonne balance

**ASSUMED** generic site with no regional utility mix, 1,000 t/year
contained ester for scaling only. Target washed, vacuum-distilled liquid
for fragrance blending at **ASSUMED** ≥99 wt% methyl salicylate.
Odour, colour, free acid, water and residual methanol limits are open.
No pharmaceutical or food qualification is implied.

Include stirred liquid-phase batch reaction with initial solids dissolution,
reflux condenser, methanol stripping and rectification with water rejection,
internal alcohol return, cooling and decanting, carbonate wash, rinse,
vacuum finishing and product cooling. Alcohol recovery before washing is
a proposed addition to M. Include neutralisation of the separated spent
acid as well as the wash. Send combined aqueous effluent to site treatment,
vent gas to collection and still residue to disposal. Exclude final
treatment, upstream manufacture, packaging and formulation.

On 1,000 kg contained ester, the two reactions are

- `C7H6O3 + CH3OH ⇌ C8H8O3 + H2O`
- `H2SO4 + Na2CO3 → Na2SO4 + CO2 + H2O`

**ASSUMED limiting case** for bookkeeping only. Use pure equivalents,
complete acid conversion and ester selectivity and recovery, no hydrolysis
or heavy ends, and no catalyst reuse. Round M to ten methanol equivalents
and count its 20/69 mass ratio of concentrated acid to salicylic acid as
pure H2SO4. Recover **ASSUMED** 95% of unused methanol dry. Assign all
unrecovered alcohol to wastewater. Use **ASSUMED** stoichiometric 10 wt%
aqueous carbonate across both neutralisation steps and 500 kg rinse water.
This combined allowance differs from M's wash concentration.

Using rounded formula masses of 152.145 kg/kmol for ester and 98.075
for sulfuric acid gives 6.573 kmol ester and 2.683 kmol catalyst per
tonne. Of 2,105.89 kg methanol charged, 210.59 kg reacts and 1,800.53 kg
returns internally at steady operation. Fresh makeup covers reaction and
loss. Reaction water is 118.41 kg and neutralisation adds 48.33 kg.

| External stream or component | In (kg/t) | Out (kg/t) |
| --- | ---: | ---: |
| Salicylic acid | 907.82 | |
| Fresh methanol | 305.35 | |
| Sulfuric acid | 263.14 | |
| Sodium carbonate solution including 284.37 kg solute | 2,843.72 | |
| Rinse water | 500.00 | |
| Methyl salicylate | | 1,000.00 |
| Water including carbonate carrier and rinse | | 3,226.09 |
| Sodium sulfate in effluent | | 381.09 |
| Methanol in effluent | | 94.76 |
| Carbon dioxide | | 118.08 |
| **Total before row rounding** | **4,820.02** | **4,820.02** |

External mass closes within 0.01 kg/t at displayed precision with recycle
excluded. The salt figure covers catalyst only. Unconverted acid would
consume additional carbonate and produce sodium salicylate. No co-product
credit is taken.

## Weakest numbers and next decision

The largest unsupported flows are recycle and wash liquor. Each percentage
point lost in methanol recovery adds about 19 kg/t to makeup at fixed
conversion. Obtain measured methanol and water splits, acid partition,
wash demand and isolated yield. M benchmarks a charge and cut only. R’s batch comparison immediately before example 5
reported just 39.2% analytical ester yield after 4 h at reflux with about
8.8 methanol equivalents and 7.1% concentrated acid on feed acid. The
115 °C figure is a jacket temperature. Neither this result nor the resin
yield establishes an equilibrium limit or isolated recovery for M.
Actual per-pass and overall conversion, hydrolysis losses, selectivity,
batch cycle time and plant utility consumption are unknown.

Next deliverable after review is a **block flow diagram** comparing
methanol recovery before and after the aqueous split. Reuse reflux,
rectification, decanting and vacuum finishing operations. Screen NRTL for
methanol/water/ester/acid vapour–liquid and liquid–liquid equilibria and
an electrolyte treatment for the wash. Obtain open binary data, acid
solubility and reversible kinetics before fitting. Check steam for reflux
and reboilers, condenser cooling, agitation and vacuum power. Direct fuel
demand and all duties remain open.

Review methanol vapour containment, acid dilution heat, carbonate foaming
and CO2 venting, vacuum protection and corrosion compatibility of wetted
materials before equipment selection. Confirm grade, scale and region
with a reviewer. No balanced PFD, inventory or 3D work is authorised by
this brief.

## Source register and reuse

- **M** [CN102267911A](https://patents.google.com/patent/CN102267911A/zh),
  example 1. Public patent description read in translation, charge checked
  against Chinese text.
- **I** [CN102249926A](https://patents.google.com/patent/CN102249926A/en),
  example 1. Public English machine translation read.
- **R** [US20250179001A1](https://patents.google.com/patent/US20250179001A1/en),
  background and selected experimental excerpts read. Verify resin
  operation and durability before comparing costs.
- **U** [Ullmann's, Salicylic Acid](https://doi.org/10.1002/14356007.a23_477),
  original edition, §6, pp. 131–132. Route leads from the issue author's
  reading only. Full chapter not independently consulted. The aromatic
  salicylates discussion in *Flavors and Fragrances* and *Benzyl Alcohol*
  §8.4 remain unread, with editions, pages and DOIs to verify.

Patent references use publication identifiers and example numbers in
place of HTML pagination. Only independently phrased factual notes and
original calculations are included under the library data licence.
No licensed database values, encyclopedia data tables, figures or source
text are reproduced. Patent access does not establish freedom to operate.
