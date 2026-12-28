# 2-Pyrrolidone

Unreviewed discovery brief for [#737](https://github.com/ChemE-as-Code/process-library/issues/737), tracked under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID reserved.

## Product and route

Stop at purified **2-pyrrolidone**, the unsubstituted lactam (CAS 616-45-5). BASF markets this intermediate [1]. Its listing establishes neither plant capacity nor the route used to supply it. Following the discovery lead [2], select continuous liquid-phase reaction of gamma-butyrolactone (GBL) with aqueous ammonia. BASF's patent [3] demonstrates that chemistry in a continuous reactor and describes distillative purification. Commercial stream balances remain OPEN. Exclude succinimide reduction, maleic or succinic anhydride conversion and integrated routes from fermentation-derived succinate.

**N-methylpyrrolidone (NMP) manufacture is outside the boundary.** The existing `n-methyl-2-pyrrolidone-1` remains an independent downstream consumer of GBL. Its monomethylamine supplies the N-methyl group directly. It does not consume this brief's lactam. Its grade, yield and duties do not transfer.

In `coverage.yaml` [4], `1-4-butanediol-1` supplies the diol and `thf-1` consumes it by cyclodehydration. A separate dehydrogenation step could supply GBL from that diol. The index covers both diol and THF production and the NMP route, but has no producer for GBL or 2-pyrrolidone. Take delivered GBL pending [#880](https://github.com/ChemE-as-Code/process-library/issues/880). The direct lactam consumer is [NVP vinylation (#1675)](1675-n-vinyl-2-pyrrolidone.md). [PVP manufacture (#1681)](1681-polyvinylpyrrolidone.md) consumes that NVP indirectly linking polymer demand to the lactam.

## Basis and battery limits

| Item | Basis or boundary |
| --- | --- |
| Functional unit | 1 t of purified 2-pyrrolidone at the plant gate. Adopt the general patent targets of >99.5 GC area % lactam and <0.1 GC area % GBL [3, col. 4, lines 4–16]. Water limit and mass assay OPEN. |
| Feeds | Receive GBL, ammonia and water. Include pumping, preheating and mixing. Exclude upstream synthesis and downstream derivatisation. |
| Reactor | Example 1 [3, col. 4, lines 35–67] uses 285 °C and 160 bar with 2.6 mol ammonia and 1.9 mol water per mol GBL. This gives 160% ammonia excess over stoichiometry. The general disclosure reports >98% GBL conversion [3, col. 3, lines 64–67 through col. 4, lines 1–3]. Example-specific conversion remains OPEN. |
| Recovery | Separate gas, flash excess ammonia for recovery, remove water and distil the lactam under vacuum. Include vents, aqueous discharge and heavy ends up to treatment handoff. |
| Recycles | Evaluate return of recovered ammonia and unconverted GBL. GBL recycle is ASSUMED for the ideal balance. The patent's caustic treatment instead binds residual GBL as a salt [3]. Only GBL separated before that treatment can return unchanged. |
| Water | Count feed water separately from the mole of reaction water formed per mole of lactam. Include condensate recovery and purge. |

## Stoichiometric check per tonne

GBL + ammonia → 2-pyrrolidone + water

C₄H₆O₂ + NH₃ → C₄H₇NO + H₂O

ASSUMED for arithmetic only, the tonne contains 1,000 kg lactam with no impurities. GC area fractions cannot establish mass fractions. For a measured lactam mass fraction w, multiply the reaction quantities below by w and separately balance the remaining 1,000(1 − w) kg of product impurities.

Use ASSUMED rounded atomic masses C 12, H 1, N 14 and O 16. The reaction extent is 1,000 / 85 = 11.76471 kmol. Assume complete selectivity and product recovery, lossless return of unused reactants and full recycle of carrier water at steady state.

| Net stream | Calculation | kg per tonne |
| --- | --- | ---: |
| Fresh GBL in | 86 × 1,000 / 85 | 1,011.765 |
| Fresh ammonia in | 17 × 1,000 / 85 | 200.000 |
| Lactam out | 85 × 1,000 / 85 | 1,000.000 |
| Reaction water out | 18 × 1,000 / 85 | 211.765 |

**Mass residual** = 1,011.765 + 200.000 − 1,000.000 − 211.765 = **0.000 kg/t** (0%). For single-pass GBL conversion X, reactor GBL feed is 1,011.765 / X kg and recycle is 1,011.765(1 / X − 1) kg. At the example ratios, gross ammonia and carrier water are respectively 520 / X and 402.353 / X kg. These internal flows explain why the net balance alone cannot size the recovery train.

## Evidence still needed

- **OPEN — material balance.** Obtain a lactam-specific plant balance with feed assays, by-product yields, GBL recovery versus salt loss, distillation losses and product water by Karl Fischer titration. Confirm moisture tolerance with the NVP consumer.
- **OPEN — ammonia and water.** Quantify flash recovery, ammonia absorption or compression, vent treatment, dissolved ammonia losses, water make-up, purge composition and wastewater treatment.
- **OPEN — energy.** Establish column pressures, splits, reflux and heat integration before estimating reboiler steam, condenser cooling and vacuum power per tonne.

## Source register

1. [BASF product listing](https://products.basf.com/global/en/ci/2-pyrrolidone). Proprietary site. Identity and commercial availability only.
2. [Ullmann’s, 2-Pyrrolidone, section 2](https://doi.org/10.1002/14356007.a22_457.pub2). Copyright Wiley. Discovery via the issue cross-reference only. No numerical data used.
3. [BASF, US 7,164,031 B2, printed patent](https://patentimages.storage.googleapis.com/03/01/32/357c37ad7b4f83/US7164031.pdf) and [searchable description](https://patents.google.com/patent/US7164031B2/en). Public US patent disclosure. Factual process data only, independently summarised and calculated. No rights to practise the invention inferred.
4. [Library coverage index](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml), process manifests and linked discovery briefs. Repository data and designs under CC BY 4.0.
