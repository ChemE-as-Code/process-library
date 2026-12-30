# Isobutylbenzene from toluene and propylene

For [#1736](https://github.com/ChemE-as-Code/process-library/issues/1736), select batch side-chain alkylation of toluene with propylene over sodium on finely milled potassium carbonate. The intended outlet is isolated isobutylbenzene (IBB, CAS 538-93-2, registry key `isobutylbenzene`) for ibuprofen synthesis.

`isobutylbenzene-1` is a candidate only. This public CC BY 4.0 discovery brief is unreviewed. Calculation maturity is unassessed.

## Reaction evidence and comparison

[WO2020240460A1, experiment 4, discussion of Table 5](https://patents.google.com/patent/WO2020240460A1/en) describes a pressure reactor with in situ catalyst preparation and gas chromatographic sampling. It reports 77% toluene conversion and 78% IBB selectivity for sodium on nanoscale potassium carbonate. Use this pair for screening. The later discussion of Figure 1 gives 67–77% conversion and 77% selectivity for modified supports. Check individual runs before fitting a reactor model.

**ASSUMED** selectivity counts moles of IBB per mole of toluene consumed. On 100 mol toluene charged, the selected case gives 77 × 0.78 = 60.06 mol IBB before separation, 23 mol unreacted toluene and 16.94 mol of toluene consumed in other reactions. The same experiment reports about 43% conversion and over 77% selectivity with bulk carbonate. Even perfect selectivity at that conversion would give only about 43 mol IBB. This favours the milled support per batch charge. Compare milling energy, catalyst lifetime and cycle time per kilogram recovered before choosing between supports at plant scale.

The desired reaction is C7H8 + C3H6 → C6H5CH2CH(CH3)2. Each mole of IBB accounts for one mole of propylene. Total propylene demand remains open because the side reactions and residual gas are unresolved. The screening calculation gives neither isolated yield nor a closed material balance.

## Gate-to-gate basis

**ASSUMED** reference flow of 1 kg contained IBB in the purified liquid at the plant gate. Capacity, location, operating schedule, assay and allowable isomer and water contents remain open. The consumer [ibuprofen-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ibuprofen-1/process.yaml) records 0.967 kg of IBB per kg of ibuprofen under `feed:IBBF`. Confirm the feed assay basis and acceptance limits for HF acylation before matching this flow. The consumer establishes demand only.

Include the following operations in the first model. Separation and recycle choices are **ASSUMED**.

1. Receive toluene, propylene, sodium, potassium carbonate and nitrogen. Include support milling, catalyst preparation, inerting and the batch reaction. Record electricity, heating and cooling across the full cycle.
2. Recover residual gas, account for vent losses and separate catalyst solids. Include spent catalyst handling and treatment residues. Leave catalyst reuse and gas recycle fractions open.
3. Distil the liquid to recover toluene for reuse and isolate an IBB cut. Track purge, light ends, heavy residue and off-spec material separately. Verify whether fractionation can meet the isomer limits using measured cut compositions.
4. Count fresh makeup across the gate, with internal returns cancelling. Include utility consumption and releases through product storage. Leave upstream supply, off-site waste treatment, transport and ibuprofen synthesis outside the gate. Assign no by-product credit pending evidence of a saleable stream.

## Evidence needed for an inventory

Obtain matched charge and discharge analyses, batch conditions and repeat-cycle catalyst data. Close carbon and hydrogen across liquid, gas and residues, then compare recovered IBB with the reactor assay. Measure separation recovery and duties on that same feed. Until these data support a net inventory, keep the current ibuprofen background link and leave process coverage unchanged.
