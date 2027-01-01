# Comparison: IDAES HDA tutorial vs cheme IDAES backend

- **Reference:** `source.yaml` (examples-pse `b9606ee`, base case, reported test assertions).
- **Tolerances:** `tolerances.yaml`, frozen in commit 1979740 before this run.
- **Run:** `case/`, `cheme process simulate --fill`, cheme-as-code 1.3.0 from core#104 worktree
  commit 00f519a, idaes-pse 2.13.0, IPOPT 3.13.2, property package `IDAES ideal VLE`, 2026-11-01;
  converged in 66 IPOPT iterations (`case/process/simulation-run.json`). Its `dirty` list is
  there because the run preceded the case commit. The specification inputs are unchanged since
  then, but the recorded `flowsheet.yaml` fingerprint is the pre-fill one: `--fill` rewrote that
  file with the solved stream values afterwards, so the committed `flowsheet.yaml` no longer
  matches it.
- **Order:** the repository holds one run record, `case/process/simulation-run.json`. It is pinned
  to commit 1979740 (`inputs.commit`), and its `run_at` (2026-11-01T10:31:38Z) is 70 s after
  that commit (10:30:28Z). No earlier run is recorded in the repository. The record cannot show
  that no uncommitted run happened before the freeze; the claim rests on this order.
- **Released core (2026-11-02):** the case was run again with core **v1.4.0** (704d1c4, the
  release with the IDAES backend; idaes-pse 2.13.0, IPOPT 3.13.2) from empty streams: the
  committed `flowsheet.yaml` with every `origin: simulated` value removed, in a scratch copy.
  Same model fingerprint (`59bf0c23c6278299`), converged in 66 iterations, and every stream and
  unit value in the run record identical (largest relative difference 0). That run's record is
  `reruns/2026-11-02-core-v1.4.0-simulation-run.json`. The committed record above is therefore
  kept; the result below holds for the released backend.
- **core v1.4.1 (2026-11-02):** core#124 fixed two faults of the backend's ideal package (phase
  equilibrium of near-pure liquids; `BT_ideal` liquid heat capacities a thousandth of their
  value). Run again from empty streams with v1.4.1: converged, same model fingerprint, 66
  iterations (`reruns/2026-11-02-core-v1.4.1-simulation-run.json`). Purity is unchanged
  (0.81722, -0.00707: fail); the F102 duty is 7.753 kW, +5.45 % (fail; +6.40 % with v1.4.0); the
  operating cost is 408,510 $/a, -2.53 % (pass; -1.87 % with v1.4.0); pressure and mass closure
  pass. The verdict under the frozen rule is unchanged: FAIL, 3 of 5 checks pass. The result
  section below reports the v1.4.0 run.

## Result: FAIL under the frozen rule (3 of 5 checks pass; 1 of 3 against reference results)

Of the five checks, two are not comparisons with reference results: the F102 vapour pressure is
a specification that both models fix, and the overall mass closure is an internal check of the
cheme run. Against reference results (purity, F102 duty, operating cost), 1 of 3 passes.

| Check | Reference | cheme (IDAES backend) | Deviation | Tolerance | Status |
| --- | --- | --- | --- | --- | --- |
| Benzene purity, F102 vapour (BZ/(BZ+TOL)) | 0.82429 | 0.81722 | -0.00707 | abs 0.005 | **fail** |
| F102 heat duty | 7352.48 W | 7822.99 W | +6.40 % | rel 5 % | **fail** |
| F102 vapour pressure | 150000 Pa | 150000 Pa | 0 | abs 100 Pa | pass |
| Operating cost (reference formula on cheme duties) | 419122 $/a | 411265 $/a | -1.87 % | rel 5 % | pass |
| Overall mass closure | - | 102.84408 in, 102.84410 kg/h out | 1.9e-7 | rel 1e-4 | pass |

Operating cost uses the reference's cost coefficients (`source.yaml` derived_quantities) on
cheme's duties: H1 47.259 kW, E1 + F1 -54.610 kW (F101), R1 0 kW, F2 7.823 kW.

cheme values with no reported counterpart (not compared): R1 outlet 671.06 K, reaction extent
0.8438 kmol/h, F102 vapour 53.83 kg/h, purge 24.61 kg/h.

## Deviations and explanations

1. **Light gases in the liquid: not a cause (corrected 2027-01-01).** This entry first named
   dissolved hydrogen and methane as the most likely main cause of both failures, not yet
   quantified. The reference run below refutes that. The tutorial's module lists both gases in
   vapour-liquid equilibrium, but sets their liquid mole fraction to a constant 1e-6
   (`source.yaml` light_gas_equilibrium). Taking them out of the liquid changes the purity by
   less than 1e-8 and the F102 duty by +0.09 W.
2. **Different pure-component data: the cause of both failures (quantified 2027-01-01).** The
   reference uses the tutorial module's own vapour-pressure and heat data; cheme builds its
   package from IDAES's generic `BT_ideal` and `HC_PR` data. The vapour pressures alone explain
   the purity gap and most of the F102 duty gap (see the reference run below).
3. **Isothermal compressor C101 omitted.** It runs at pressure ratio 1 (F101 at 350 kPa with no
   pressure drop, outlet fixed at 350 kPa), so it changes no state; the cheme IDAES backend
   refuses compressors with ideal VLE in any case. cheme's loop settles at 349.983 kPa rather
   than 350 kPa (mixer at lowest inlet pressure around the tear); effect negligible.
4. **F101 as cooler E1 + flash F1.** Equivalent to a flash with heat transfer at 325 K and no
   pressure drop; F1's own duty is ~0 W.
5. **Trace feeds omitted.** The reference fixes 1e-5 mol/s for every absent phase-component
   (about 1e-4 of the feed); cheme feeds are pure. Negligible.
6. **Different heat of reaction (found 2027-01-01).** The reference sets it; cheme's follows from
   formation enthalpies and is about a third of it. This moves the R101 outlet by 101 K and the
   F101 duty by 22 %, which no frozen check covers (see the reference run below).

## Gaps found (reported, not fixed here)

- core#104: no option to use the tutorial's pure-component data and heat of reaction, so an exact
  reproduction of the tutorial is not possible with the backend as it is. (Corrected 2027-01-01:
  this item first also asked for dissolved H2/CH4, which the tutorial does not need.)
- core#104: no isothermal compressor and no compressor with ideal VLE (not needed here, ratio 1).
- core#104: **re-running `cheme process simulate --fill` (and `--check`) on the filled case did
  not converge** (still so with core v1.4.0) ("IPOPT did not converge: other"), while the first run from empty streams
  converged. The filled values are used as the tear-stream first guess, so a warm start from
  the converged solution fails. Reproducible with `case/` as committed.
- The optimised case of the tutorial (`source.yaml` optimised_case) is out of scope: cheme has
  no optimisation.
- Library CI validates only `processes/*/plant.yaml`, so this folder is not validated by CI.
  With core v1.4.0, which knows `simulator: idaes`, `cheme validate` in `case/` passes.

## Other simulators

A DWSIM run of the hda-1 design now exists (library PR #312). It is not comparable with this
case: it differs in scale, pressures, property basis and separation train, so it cannot serve
as a third leg here. The real third leg would be a DWSIM run of the tutorial case itself, with
the specification in `source.yaml`.

Tolerances were not changed after the run. A follow-up that changes the backend's property data
should re-run against the same `tolerances.yaml`.

## Reference run with stream tables (2027-01-01): a diagnosis, no verdict

`reference_run.py` builds the base case from `source.yaml` with the tutorial's own property and
reaction modules (examples-pse `b9606ee`) and solves it with idaes-pse 2.13.0, Pyomo 6.11.0 and
IPOPT 3.13.2; its results are in `reference-results.json`. This comparison was made after the
results of the frozen checks were known. It explains them and has no pass/fail verdict; the frozen
verdict stays FAIL, 3 of 5. Everything here is numerical agreement between models.

### The run reproduces the reported base case

| Quantity | Reported | Rerun | Relative deviation |
| --- | --- | --- | --- |
| Purity, F102 vapour | 0.82429 | 0.824296 | +7.6e-6 |
| F102 heat duty | 7352.4828 W | 7352.4828 W | +3.0e-9 |
| F102 vapour pressure | 150000 Pa | 149999.999 Pa | -5.4e-9 |
| Operating cost | 419122.3387 $/a | 419122.3388 $/a | +1.6e-10 |

All are far below 0.1 %. The component balances close to 1.8e-7 relative and the total mass to
1.1e-6 (mostly the rounding of the module's molar masses); no flow is negative.

### What causes the gaps

Each row below changes one thing in the reference model and keeps the changes of the rows above
it, except `no_light_gas`, which changes only the base. The substituted values are the ones that
cheme's backend takes from the `BT_ideal` and `HC_PR` examples of idaes-pse 2.13.0.

| Model | Purity | F102 duty, W | H101 duty, W | F101 duty, W | R101 outlet, K |
| --- | --- | --- | --- | --- | --- |
| base | 0.824296 | 7352.48 | 47282.0 | -70343.1 | 771.85 |
| no_light_gas | 0.824296 | 7352.58 | 47282.1 | -70343.2 | 771.85 |
| psat | 0.817223 | 7763.33 | 47294.3 | -70353.9 | 771.79 |
| psat_hvap | 0.817223 | 7762.39 | 47245.7 | -70304.9 | 771.53 |
| psat_hvap_hrxn | 0.817223 | 7762.39 | 47245.7 | -53803.2 | 671.26 |
| psat_hvap_hrxn_cpg | 0.817223 | 7762.39 | 47037.5 | -53595.1 | 671.05 |
| psat_hvap_hrxn_cpg_cpl | 0.817223 | 7832.71 | 47275.2 | -54626.0 | 671.05 |
| cheme v1.4.0 | 0.817223 | 7822.99 | 47259.3 | -54609.6 | 671.06 |
| cheme v1.4.1 | 0.817222 | 7753.21 | 47021.8 | -53578.6 | 671.06 |

- **base**: the reference as specified.
- **no_light_gas**: the constant that sets the liquid mole fraction of H2 and of CH4 lowered from
  1e-6 to 1e-11 in every state block (not zero, because the module bounds flows at 1e-12 mol/s).
- **psat**: vapour pressures of benzene and toluene. The Antoine A and B are refitted so that the
  curve passes through the `BT_ideal` values at 325 K and 375 K, the two flash temperatures.
- **hvap**: heats of vaporisation, 33.90 and 38.10 kJ/mol (reference 33.87 and 38.262).
- **hrxn**: heat of reaction, -37.6 kJ/mol instead of -108 kJ/mol, both on the reference's basis
  (liquid benzene and toluene, gaseous H2 and CH4, 298.15 K).
- **cpg**: gas heat capacities of H2 and CH4. Only one coefficient differs: the cubic-term one of
  the H2 enthalpy, -1.981e-5 in `HC_PR` and -1.381e-5 J/(mol K^3) in the tutorial's module. Which
  one is right was not checked.
- **cpl**: liquid heat capacities of benzene and toluene a thousandth of their value, the fault
  that core v1.4.1 fixed. So `..._cpg` is the counterpart of v1.4.1 and `..._cpl` of v1.4.0.

**Dissolved gas.** The F101 liquid phase holds 2.67e-7 mol/s each of H2 and CH4 in 0.267 mol/s
(the stream table adds the 1e-8 mol/s that IDAES writes for the absent vapour phase). Without
them the purity changes by 1.5e-12 and the F102 duty by +0.09 W (+0.001 %). This explains none of
the -0.00707 purity gap and none of the +6.40 % duty gap.

**Purity gap, -0.00707.** The vapour pressures explain all of it: the `psat` row and cheme agree
to 1e-6. The data differ by only 0.8 % (benzene) and 0.9 % (toluene) at 375 K. F102 works
between close bubble and dew points, so this small difference vaporises 7.6 % more of its feed.

**F102 duty gap, +6.40 % (+470.5 W, core v1.4.0).**

| Contribution | W | Percentage points |
| --- | --- | --- |
| Vapour pressures (psat) | +410.9 | +5.59 |
| Heats of vaporisation (hvap) | -0.9 | -0.01 |
| Liquid heat capacities, fault of v1.4.0 (cpl) | +70.3 | +0.96 |
| Not explained | -9.7 | -0.13 |

With v1.4.1 the gap is +5.45 % (+400.7 W): vapour pressures +410.9 W, heats of vaporisation
-0.9 W, not explained -9.2 W. The unexplained part was not traced; the trace feeds, the 349.983 kPa
loop pressure and the smoothing of the phase equilibrium are the differences that remain.

**F101 duty and R101 outlet: a larger difference that the frozen checks do not see.** The
reference's reactor outlet is 771.85 K, cheme's is 671.06 K, and the F101 duty is -70.3 kW against
-54.6 kW. The heat of reaction explains it. The operating cost hides it: the 15.7 kW less cooling
saves 10,519 $/a, while the F102 duty adds 2,819 $/a and H101 saves 157 $/a, in total the
-7,857 $/a (-1.87 %) of the frozen check. Its pass is therefore no evidence that the F101 duties
agree. With the same F101 duty the deviation would be +0.64 %.

### Streams

Reference against the committed case (`case/process/simulation-run.json`, the v1.4.0 result).
Component flows are the sum over both phases; flows by phase are in `reference-results.json`.
cheme's mass flows are converted with the molar masses in `case/process/materials.yaml`. The
M101 outlet temperature differs partly through the liquid heat capacities (cheme gives 324.57 K
with v1.4.1). The reference's mixer keeps the liquid and vapour as they enter, without phase
equilibrium; whether that explains the rest was not checked. H101 fixes 600 K after it.

| Stream | Quantity | Reference | cheme v1.4.0 | Difference |
| --- | --- | --- | --- | --- |
| M101_out | T, K | 314.09 | 329.82 | +15.74 |
| | P, kPa | 350.000 | 349.983 | -0.017 |
| | total, mol/s | 2.03217 | 2.03212 | +0.00 % |
| | benzene, mol/s (mol %) | 0.11936 (5.87) | 0.11963 (5.89) | +0.23 % |
| | toluene, mol/s (mol %) | 0.31252 (15.38) | 0.31250 (15.38) | +0.00 % |
| | hydrogen, mol/s (mol %) | 0.56260 (27.68) | 0.56249 (27.68) | -0.02 % |
| | methane, mol/s (mol %) | 1.03770 (51.06) | 1.03751 (51.06) | -0.02 % |
| H101_out | T, K | 600.00 | 600.00 | +0.00 |
| | P, kPa | 350.000 | 349.983 | -0.017 |
| | total, mol/s | 2.03217 | 2.03212 | +0.00 % |
| | benzene, mol/s (mol %) | 0.11936 (5.87) | 0.11963 (5.89) | +0.23 % |
| | toluene, mol/s (mol %) | 0.31252 (15.38) | 0.31250 (15.38) | +0.00 % |
| | hydrogen, mol/s (mol %) | 0.56260 (27.68) | 0.56249 (27.68) | -0.02 % |
| | methane, mol/s (mol %) | 1.03770 (51.06) | 1.03751 (51.06) | -0.02 % |
| R101_out | T, K | 771.85 | 671.06 | -100.78 |
| | P, kPa | 350.000 | 349.983 | -0.017 |
| | total, mol/s | 2.03217 | 2.03214 | +0.00 % |
| | benzene, mol/s (mol %) | 0.35374 (17.41) | 0.35400 (17.42) | +0.07 % |
| | toluene, mol/s (mol %) | 0.07813 (3.84) | 0.07813 (3.84) | -0.01 % |
| | hydrogen, mol/s (mol %) | 0.32821 (16.15) | 0.32812 (16.15) | -0.03 % |
| | methane, mol/s (mol %) | 1.27209 (62.60) | 1.27189 (62.59) | -0.02 % |
| F101_vapour | T, K | 325.00 | 325.00 | +0.00 |
| | P, kPa | 350.000 | 349.983 | -0.017 |
| | total, mol/s | 1.76505 | 1.76516 | +0.01 % |
| | benzene, mol/s (mol %) | 0.14915 (8.45) | 0.14953 (8.47) | +0.26 % |
| | toluene, mol/s (mol %) | 0.01561 (0.88) | 0.01563 (0.89) | +0.12 % |
| | hydrogen, mol/s (mol %) | 0.32821 (18.59) | 0.32812 (18.59) | -0.03 % |
| | methane, mol/s (mol %) | 1.27209 (72.07) | 1.27189 (72.05) | -0.02 % |
| F101_liquid | T, K | 325.00 | 325.00 | +0.00 |
| | P, kPa | 350.000 | 349.983 | -0.017 |
| | total, mol/s | 0.26712 | 0.26697 | -0.06 % |
| | benzene, mol/s (mol %) | 0.20460 (76.59) | 0.20447 (76.59) | -0.06 % |
| | toluene, mol/s (mol %) | 0.06252 (23.41) | 0.06250 (23.41) | -0.04 % |
| | hydrogen, mol/s (mol %) | 2.8e-07 (0.00) | 0.0e+00 (0.00) | - |
| | methane, mol/s (mol %) | 2.8e-07 (0.00) | 0.0e+00 (0.00) | - |
| F102_vapour | T, K | 375.00 | 375.00 | +0.00 |
| | P, kPa | 150.000 | 150.000 | +0.000 |
| | total, mol/s | 0.17224 | 0.18536 | +7.61 % |
| | benzene, mol/s (mol %) | 0.14198 (82.43) | 0.15148 (81.72) | +6.69 % |
| | toluene, mol/s (mol %) | 0.03026 (17.57) | 0.03388 (18.28) | +11.95 % |
| | hydrogen, mol/s (mol %) | 1.9e-07 (0.00) | 2.7e-09 (0.00) | - |
| | methane, mol/s (mol %) | 1.9e-07 (0.00) | 2.7e-09 (0.00) | - |
| F102_liquid | T, K | 375.00 | 375.00 | +0.00 |
| | P, kPa | 150.000 | 150.000 | +0.000 |
| | total, mol/s | 0.09488 | 0.08161 | -13.98 % |
| | benzene, mol/s (mol %) | 0.06262 (66.00) | 0.05299 (64.93) | -15.37 % |
| | toluene, mol/s (mol %) | 0.03226 (34.00) | 0.02862 (35.07) | -11.28 % |
| | hydrogen, mol/s (mol %) | 1.0e-07 (0.00) | 0.0e+00 (0.00) | - |
| | methane, mol/s (mol %) | 1.0e-07 (0.00) | 0.0e+00 (0.00) | - |
| purge | T, K | 325.00 | 325.00 | +0.00 |
| | P, kPa | 350.000 | 349.983 | -0.017 |
| | total, mol/s | 0.35301 | 0.35303 | +0.01 % |
| | benzene, mol/s (mol %) | 0.02983 (8.45) | 0.02991 (8.47) | +0.26 % |
| | toluene, mol/s (mol %) | 0.00312 (0.88) | 0.00313 (0.89) | +0.12 % |
| | hydrogen, mol/s (mol %) | 0.06564 (18.59) | 0.06562 (18.59) | -0.03 % |
| | methane, mol/s (mol %) | 0.25442 (72.07) | 0.25438 (72.05) | -0.02 % |
| recycle | T, K | 325.00 | 325.00 | +0.00 |
| | P, kPa | 350.000 | 349.983 | -0.017 |
| | total, mol/s | 1.41204 | 1.41213 | +0.01 % |
| | benzene, mol/s (mol %) | 0.11932 (8.45) | 0.11963 (8.47) | +0.26 % |
| | toluene, mol/s (mol %) | 0.01249 (0.88) | 0.01250 (0.89) | +0.12 % |
| | hydrogen, mol/s (mol %) | 0.26257 (18.59) | 0.26249 (18.59) | -0.03 % |
| | methane, mol/s (mol %) | 1.01767 (72.07) | 1.01751 (72.05) | -0.02 % |

### Conversion, flash splits and duties

| Quantity | Reference | cheme v1.4.0 | Difference | cheme v1.4.1 | Difference |
| --- | --- | --- | --- | --- | --- |
| R101 toluene conversion | 0.75000 | 0.75000 | +0.00 % | 0.75000 | +0.00 % |
| F101 benzene to vapour, fraction | 0.42162 | 0.42240 | +0.19 % | 0.42239 | +0.18 % |
| F101 toluene to vapour, fraction | 0.19979 | 0.20005 | +0.13 % | 0.20004 | +0.12 % |
| F102 benzene to vapour, fraction | 0.69394 | 0.74083 | +6.76 % | 0.74083 | +6.76 % |
| F102 toluene to vapour, fraction | 0.48406 | 0.54209 | +11.99 % | 0.54209 | +11.99 % |
| H101 duty, W | 47282.0 | 47259.3 | -0.05 % | 47021.8 | -0.55 % |
| R101 duty, W | 0.0 | 0.0 | - | 0.0 | - |
| F101 duty, W | -70343.1 | -54609.6 | -22.37 % | -53578.6 | -23.83 % |
| F102 duty, W | 7352.5 | 7823.0 | +6.40 % | 7753.2 | +5.45 % |
