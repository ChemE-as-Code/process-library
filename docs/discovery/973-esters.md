# Esters — n-butyl acetate solvent

Discovery brief for [#973](https://github.com/ChemE-as-Code/process-library/issues/973)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
**Unreviewed.** Calculation maturity and tier are not assessed. No process ID assigned.

## Product and route selection

Target the coatings solvent in [1]. The buyer's limits include at least
99.5% ester by gas chromatography and at most 0.01% acidity expressed as
acetic acid. The functional unit is **1 t of washed, distilled liquid at
the inlet to product storage**, screened at 99.5 wt% ester (**ASSUMED**
mass basis for the assay). Release would require the full specification.

The patent [2] reports continuous experiments. Rates below refer to
product streams before any additional finishing.

| Configuration | Reported scale and result [2] | Decision |
| --- | --- | --- |
| Direct reactive distillation with supplementary alcohol, paragraph 0028 | 32 g/h at 94.5 wt% | Reject for the larger purification load. |
| Resin prereactor followed by reactive distillation, paragraph 0030 | 2.20 kg/h partially reacted feed to column, 1.91 kg/h bottoms at 99.4 wt%, including 0.06 wt% acid | Select because both the origin of the column feed and residual acid are quantified. |
| Mixed feed with organic distillate withdrawal, paragraph 0031 | 1.62 kg/h bottoms at 99.5 wt% | Retain as a separation benchmark. Acid was undetected but the detection limit is unclear. |

These runs establish laboratory throughput. They do not establish commercial
deployment of the selected train or compliance after finishing.

## Battery limits

- Receive acetic acid and n-butanol. Exclude their manufacture, tank farm
  operation, dispatch and solvent use.
- Partially esterify over acidic ion-exchange resin, then feed the packed
  reactive column with acidic resin in its reaction section [2]. Condense
  the water-bearing azeotrope, decant, return organic reflux and draw off
  aqueous condensate [2]. Include resin loading, replacement and spent resin.
- **ASSUMED** finishing for the acidic bottoms in paragraph 0030. Wash
  with dilute caustic, separate aqueous acetate, strip water and light
  organics in a light-ends column, then distil ester overhead in a
  heavy-ends column and cool to storage. Recover alcohol for return to the
  prereactor. The wash targets residual acid. The solid catalyst stays in
  the reaction equipment.
- Track dissolved organics in both water outlets, spent wash salts,
  heavy purge and vent losses across the boundary. External waste
  treatment is excluded.

## Screening balance

Acetic acid + n-butanol ⇌ n-butyl acetate + water [2], equimolar
stoichiometry. For the prereactor, the ester fraction of acid-derived
moles in the reported feed to the column is *calculated* as
(57.32/116.16) / (57.32/116.16 + 14.16/60.055) = 67.7% [2, paragraph 0030].
This estimates acid conversion with **ASSUMED** ester-free initial feeds
and no acid loss. Equilibrium conversion is **OPEN**. Water removal
changes the reaction driving force along the column.

For a reproducible lower bound, use **ASSUMED** rounded molar masses
in kg/kmol below, pure feeds, complete recovery of unreacted alcohol,
no ester loss and all remaining product mass as residual n-butanol.
This impurity assignment is a bookkeeping case only.

| Stream per functional unit | kg | Basis |
| --- | ---: | --- |
| Ester in product | 995.00 | *calculated* from screen |
| Acid consumed | 514.42 | *calculated* 995 × 60.055 / 116.16 |
| Alcohol consumed | 634.89 | *calculated* 995 × 74.12 / 116.16 |
| Water formed and exported | 154.31 | *calculated* 995 × 18.015 / 116.16 |
| Alcohol in product | 5.00 | *calculated* by difference |
| Fresh alcohol | 639.89 | *calculated* consumption plus carryover |
| Alcohol returned internally | 58.49 | *calculated* for **ASSUMED** gross alcohol charge 10% above stoichiometric demand, less consumption and carryover |

*Calculated* external residual at displayed precision =
514.42 + 639.89 − 1000.00 − 154.31 = **0.00 kg**.
Recycle cancels. This closes only the reaction and product screen.
Wash water, caustic, acid lost to salts, solvent losses and catalyst
makeup are **OPEN**, so actual fresh demand remains unresolved.

## Library overlap and rejected products

Checked process manifests in `processes/`, `coverage.yaml` and
`chemicals/chemicals.yaml` [3]. The registry identifies substances
independently of whether a production route exists.

| Candidate | Process and coverage evidence | Registry distinction or disposition |
| --- | --- | --- |
| n-Butyl acetate | Only solvent use and recovery in `penicillin-g-1`, no production entry | `n-butyl-acetate` (CAS 123-86-4) exists. Feed identities `acetic-acid` and `n-butanol` connect to `acetic-acid-1` and `oxo-butanols-1`. |
| Ethyl and vinyl acetates | `ethyl-acetate-1`, `vinyl-acetate-1` already covered | Separate `ethyl-acetate` and `vinyl-acetate` products |
| Acrylates and methyl methacrylate | `acrylate-esters-1`, `methyl-methacrylate-1` already covered | Butyl acrylate shares the alcohol but has a different acid component. |
| Polyester polyols and fuel esters | `polyester-polyols-1`, `biodiesel-1` already covered | Polymeric diol and fatty methyl ester mixture have different product specifications. |
| Higher vinyl esters | [Existing discovery brief](1539-higher-vinyl-esters.md) | Vinyl laurate is a separate candidate. |

## Open points and priority

**Keep P3.** Before promotion, verify sustained throughput and resin life,
measure phase splits and alcohol recovery, and test the wash for ester
hydrolysis. Confirm the finished assay, water and acidity. Reboiler and
condenser duties for all three columns are **OPEN**. Obtain measured
reflux and heat loads or validate a vapour–liquid and liquid–liquid
equilibrium model against column and decanter data before estimating them.

## Sources

1. Solvent Wistol, [n-butyl acetate technical data](https://solventwistol.pl/assets/solvent/media/files/47c1e0ab-68bd-4f77-a292-a6a48dea8878/n-butyl-acetate-tds-2020-01-02.pdf), quality criteria and applications.
2. [US20020183545A1](https://patents.google.com/patent/US20020183545A1/en), apparatus and experimental paragraphs 0028–0031.
3. Repository snapshot for this brief, process manifests, coverage roadmap and chemicals registry as listed above.
