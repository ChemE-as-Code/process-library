# n-Propanol dehydration by heteroazeotropic distillation with n-propyl acetate

[Issue #2036](https://github.com/ChemE-as-Code/process-library/issues/2036) ·
[Tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**P3 · Defined brief for review.** Candidate ID `propanol-water-heteroazeotropic` is uncommitted.
Calculation maturity and review are both **not assessed**. This reusable separation operation
has no implementation or plant approval.

## Operation boundary

Adopt the two-column case in [Wyczesany, §5 and Fig. 1](https://journals.pan.pl/Content/105871/PDF/12-paper-Wyczesany.pdf).
Take 100 kmol/h of equimolar water and n-propanol at a vapour fraction of 0.5.
Use atmospheric pressure throughout (**ASSUMED**) to stay near the equilibrium measurements.
Feed conditioning is upstream. The only other material input during steady operation is
pure n-propyl acetate make-up (**ASSUMED** purity).

1. Include preconcentration in the water recovery column. It takes fresh feed and the
   aqueous decanter return together, draws water as liquid bottoms and sends near-azeotropic
   vapour to the dehydration column.
2. Draw dry n-propanol as liquid bottoms from the dehydration column. Totally condense
   its overhead and decant at **354.27 K**, the common outlet temperature in Wyczesany,
   Table 6 (fitted NRTL ester case). This gives a hot recycle with a published phase-split
   check against tie lines in Fig. 2. Return the organic layer as reflux with make-up
   and route the aqueous layer back to water recovery. Neither layer is a net draw.

Set each bottoms target at least **99.9 mol%** of its main component (Wyczesany, §5).
For screening, require at most **0.02 wt% water** in dry product (**ASSUMED** to
reserve part of the impurity allowance for ester). Water treatment and product polishing
are outside the boundary.

## Equilibrium and route choice

Use near-atmospheric experimental points as checks, from Wyczesany, Table 5, system 5.
The binary minimum boils at **360.90 K** with n-propanol mole fraction **0.432**.
The ternary heteroazeotrope boils at **355.36 K** with vapour mole fractions **0.081**
n-propanol and **0.394** n-propyl acetate, balance water (credited there to Pla-Franco).
This lower boiling point favours overhead water removal. Use a liquid equilibrium
calculation for the two returns, since the azeotropic vapour composition describes
neither layer.

Keep the ester as the reference case because measured ternary equilibrium and a
two-column simulation with a decanter check are available for this exact operation.
Pla-Franco proposes three columns. **Calculated check** using Wyczesany (2017),
Table 6, explains why two suffice in the published case. Fresh feed alone is
alcohol-rich, but aqueous stream 6 returns 62.65 kmol/h with mole fractions
0.9730 water and 0.0189 n-propanol. The combined n-propanol mole fraction is
(50 + 62.65 × 0.0189) / (100 + 62.65) ≈ **0.315**, below the binary azeotrope
at 0.432. This water-rich feed lets the water recovery column also preconcentrate
the alcohol, eliminating a separate tower.

Pressure swing remains separate under [#2034](https://github.com/ChemE-as-Code/process-library/issues/2034).

## Overall balance — calculated

Basis is one tonne of dry-grade bottoms including impurities. Use rounded molar
masses of 60.10 and 18.02 kg/kmol for alcohol and water (**ASSUMED** screening
approximations). The feed supplies 50 kmol/h of each, or 3,005 and 901 kg/h.
Assume 3,005 kg/h of product for normalization (**ASSUMED**, equivalent to
balancing lost alcohol by the mass of impurities). Thus each tonne takes
1,000 kg alcohol and 1,000 × 901 / 3,005 ≈ 299.83 kg water.

**ASSUMED** splits per tonne are 0.20 kg water and 0.10 kg ester in product,
0.10 kg ester in water bottoms, no hydrolysis and no other losses.

- Dry product contains 999.70 kg alcohol by difference.
- Ester make-up equals both losses, 0.10 + 0.10 = **0.20 kg**.
- Water draw contains 299.63 kg water, 0.30 kg alcohol and 0.10 kg ester,
  giving **300.03 kg**. Total input and output each equal 1,300.03 kg rounded.

## Reboiler duty

Wyczesany (2017), Tables 6–7, gives a **published screening value** for n-propyl
acetate on the same 100 kmol/h equimolar feed. The simulation uses 99.9 mol%
bottoms purities and 10 stages in column 1 and 28 in column 2. Reboiler duties
are 3,149.5 and 5,972.9 MJ/h respectively, totalling **9,122.4 MJ/h**.
On the assumed product basis, the **calculated** specific duty is
9.1224 GJ/h ÷ 3.005 t/h ≈ **3.04 GJ/t** of dry-grade bottoms.

Table 7 reports lower total duties for di-n-propyl ether (first solution,
**7,292.1 MJ/h**) and isooctane (**7,412.5 MJ/h**). Duty at this brief’s
individual impurity limits remains **OPEN** pending recycle closure in the library model.

## Reading and reuse

- [Janakey Devi et al. (2017)](https://doi.org/10.1016/j.fluid.2017.05.012),
  publisher abstract and Introduction excerpts only via indexed preview. These identify
  the ester study and binary azeotrope. Full text unavailable here.
- [Pla-Franco et al. (2014)](https://doi.org/10.1021/je500191j), ACS Abstract only.
  It reports atmospheric vapour–liquid–liquid measurements and the three-column proposal.
  Full article requires access. The ternary point above was checked in Wyczesany only.
- [Wyczesany (2017)](https://doi.org/10.1515/cpe-2017-0013), open journal PDF read
  in full via text extraction. Table 5 supplies equilibrium checks and §5, Figs. 1–2
  and Tables 6–7 support the flow scheme, phase split and comparison.

For all three sources use only individually cited facts and original summaries.
Access conveys no assumed redistribution rights for text, graphics, tables or parameter sets.

## Library overlap and next decision

`coverage.yaml` has no dedicated n-propanol dehydration entry. It records
n-propyl acetate in `terephthalic-acid-1` for acid dehydration and cyclohexane
in `isopropanol-1` for the other propanol isomer. The `acetic-acid-recovery-1`
brief ([#1459](https://github.com/ChemE-as-Code/process-library/issues/1459)) shares
the column and decanter pattern. `ethanol-1` covers ethylene hydration and
`ethyl-acetate-1` couples esterification to decanting and aqueous stripping.
None supplies this alcohol separation.

Next deliver a **balanced PFD**. Confirm the customer water specification and
allowable ester carryover, quantify ester hydrolysis and entrainer losses, and
validate one parameter set against both vapour–liquid and liquid–liquid equilibrium
including the hot decanter tie line. After closing the library model’s recycles, recheck
both bottoms and confirm that the combined feed remains water-rich.
