# Azo dyes — Acid Orange 7 from sulfanilic acid and 2-naphthol

[Issue #863](https://github.com/ChemE-as-Code/process-library/issues/863) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Unreviewed discovery brief. Discovery priority pending qualification, maturity unassessed.
Candidate ID `acid-orange-7-1` is **not committed**.

**ASSUMED** identifies modelling choices, *calculated* identifies arithmetic here and
**OPEN** identifies missing evidence. Brackets refer to the [sources](#sources).

## Route selection and scale

| Case | Demonstrated scale and decision |
|---|---|
| Anionic monoazo dye, Orange II sodium salt | Bench batch, 0.050 mol sulfanilic acid, 13–16 g isolated dihydrate [1]. Select this case because the charge, separations and hydration state allow an isolated yield calculation. |
| Continuous diazotisation and coupling | **OPEN** for this dye. No matched throughput and isolated powder assay in the sources below. |
| Direct, cationic, developing and disperse dyes, reactive dyes and azo pigments | Separate product variants. Scale **OPEN** for each in this review. None has a charge and recovery here tied to the same sales specification. |

Target **Aldrich 195235**, Orange II (C.I. Acid Orange 7), a Biological Stain Commission
certified powder with at least 85% dye [2]. The catalogue establishes a market for the
powder. Commercial deployment of the selected batch route and certification of its output
remain **OPEN**. The crude isolate contains about 20% NaCl [1, p. 209], leaving at most
about 80% dye on that basis. This is why the boundary includes purification.

## From purchased intermediates to powder

Include carbonate dissolution of purchased sulfanilic acid, cold diazotisation with sodium
nitrite and hydrochloric acid, then coupling of the suspension with purchased 2-naphthol
in aqueous caustic. Include heating, NaCl addition, cooling, filtration and brine washing.
Redissolve the cake in water, clarify, crystallise from aqueous alcohol, filter and wash
with alcohol [1, pp. 208–209].

**ASSUMED** finish by drying and milling to loose powder at the plant gate. Include
assay and release. Exclude dilution for strength standardisation, packaging and dye use.
Dryer type (including whether spray drying is suitable), milling losses, residual solvent
and stain performance are **OPEN**. Keep coloured saline filtrate and washes, alcoholic
mother liquor, carbonate-derived CO₂ and dryer vapour as separate outputs. Include waste
generation through handoff, exclude effluent treatment
([#958](https://github.com/ChemE-as-Code/process-library/issues/958)) and off-site solvent recovery.

## Screening yield and charge per kilogram

Fieser [1, pp. 208–209] pairs 0.050 mol each of amine and coupler. At one dye molecule
per pair, theoretical anhydrous sodium salt is 0.050 × 350.32 = 17.52 g [2].
Two waters add 36.03 g/mol, so 13–16 g crystals represent 11.79–14.51 g anhydrous
equivalent, or **67.3–82.8% isolated yield** (*calculated*). This includes isolation
losses. Conversion alone is **OPEN**.

**ASSUMED** use the midpoint, 14.5 g dihydrate, and conserve dye through finishing.
The divisor is 14.5 × 350.32 / 386.35 = 13.148 g active (*calculated*).
The basis is **1 kg anhydrous dye equivalent** in powder. For 1 kg powder exactly at
the 85% threshold, multiply charges by 0.85 **ASSUMED** on a mass basis.

| Input | Bench basis [1, pp. 208–209] | Per kg active, *calculated* |
|---|---|---|
| Sulfanilic acid dihydrate | 10.5 g | 0.799 kg as charged |
| Sodium carbonate, anhydrous | 2.65 g | 0.202 kg |
| Sodium nitrite | 3.7 g | 0.281 kg |
| Concentrated hydrochloric acid | 10 mL | 0.761 L solution, 0.333 kg HCl at **ASSUMED** 12 mol/L [3] |
| 2-Naphthol | 7.2 g | 0.548 kg |
| Sodium hydroxide solution | 40 mL at 10% | 3.04 L solution, 0.304 kg NaOH **ASSUMED** 10 g/100 mL |
| NaCl for precipitation | 20 g | 1.52 kg before brine wash |
| Initial water and ice | 100 mL and about 50 g | 7.61 L and about 3.80 kg |
| Alcohol for crystallisation | 200–250 mL | 15.2–19.0 L before final wash or recovery |

## Salt and water closure

**The balance does not close.** On the assumed acid basis, 0.120 mol HCl contributes
0.120 mol chloride. Expressed as NaCl, the known chloride input is
(20 + 0.120 × 58.44) / 13.148 = **2.05 kg NaCl equivalent/kg active** (*calculated*).
This would reach liquid waste if all chloride left in the liquors and wash salt were
ignored (**ASSUMED**). Actual effluent salt load is **OPEN**. Add fresh wash salt,
subtract chloride retained in powder or recovered separately, and measure other dissolved
salts. The crude cake salt moves into purification and must not be counted twice.

The redissolution volume in [1] includes cake liquor. Fresh water, rinses, wash brine,
solvent strength, evaporation and cake moisture cannot be separated from that volume.
**Next deliverable** is a batch stream balance with measured wash additions, filtrate
masses and chloride and dye assays, solvent recovery, cake and powder moisture and
finished powder assay. Verify grade before sizing equipment.

## Overlap check

Feed manufacture is outside the gate. `aniline-1` precedes `sulfanilic-acid-1` upstream.
Reconcile dry technical acid with the hydrate charge by assay before linking.
`2-naphthol-1` supplies the coupling component in principle. `1-naphthol-1` makes the
other isomer. Neither `m-phenylenediamine-1` nor `chloronitrobenzenes-1` supplies a
reactant in [1]. [H acid](1498-h-acid.md) is a different coupling intermediate.
[Quinacridone pigments](1661-quinacridone-pigments.md) and
[Disperse Yellow 42](1662-nitro-nitroso-dyes.md) cover different chromophores and
finishing boundaries. No upstream or parallel process is included twice.

## Sources

1. L. F. Fieser, [Experiments in Organic Chemistry](https://library.sciencemadness.org/library/books/Experiments_in_Organic_Chemistry_by_Fieser_2nd_ed_1941.pdf#page=220),
   second edition, experiment 41, printed pp. 208–210. Public scan, no redistribution
   licence assumed. Experimental facts only, independently normalised here.
2. Aldrich [Orange II sodium salt, 195235](https://www.sigmaaldrich.com/NA/en/product/aldrich/195235).
   Proprietary catalogue. Identity, molar mass, sales form and grade facts only.
3. Sigma-Aldrich [hydrochloric acid solution, 131683](https://www.sigmaaldrich.com/US/en/product/saj/131683).
   Proprietary catalogue. Concentration and molar mass facts only for the acid assumption.
