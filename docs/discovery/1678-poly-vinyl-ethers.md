# Poly(vinyl ethers)

**Proposed brief for [#1678](https://github.com/ChemE-as-Code/process-library/issues/1678).** Make poly(methyl vinyl ether) as a degassed hot melt by semi-batch bulk cationic polymerisation. Unreviewed, maturity unassessed, no process ID reserved.

## Route choice

Methyl vinyl ether (MVE) boils at 5.5 °C at atmospheric pressure (1). Choose a stirred, jacketed vessel with metered liquid feed and overhead reflux. Feed rate gives an independent way to limit incoming reactive inventory as viscosity rises and jacket heat transfer deteriorates. Accumulated monomer can still react after feed stops. The finish therefore needs a separate heat balance.

Continuous ethyl vinyl ether polymerisation with stirred-tank overflow would avoid batch turnaround. Defer it until residence time, conversion and viscosity at overflow can be linked for one grade. Isobutyl and octadecyl homopolymers need separate volatility and melt-handling checks before crediting reflux or specifying heated transfer. Solution finishing in water, alcohol or aromatic solvent would add a dilution balance and a solids specification. Exclude these finishes and all copolymers.

No matching homopolymer route was found in coverage.yaml or the local discovery briefs. [#1711](1711-vinyl-ethers.md) covers upstream vinyl ethers with isobutyl as its reference and methyl as a variant. The ether survey (#974), acetate (#1369), alcohol and butyral (#1153) and adhesive formulation (#1172) scopes identified in #1678 do not supply this polymerisation. No live issue search or child issue creation.

## Boundary and material balance

**ASSUMED** basis of 1,000 kg dry polymer in hot melt at discharge, independent of site and batch size. Annual capacity, geography, molecular mass distribution, melt viscosity at delivery temperature and limits on residual monomer and initiator remain open.

1. Receive purified, dry MVE as pressurised liquid and a separate initiator solution. Verify water and inhibitor content before release. Boron trifluoride etherate in diethyl ether is a candidate from (2), pending grade trials. Exclude monomer synthesis and initiator manufacture.
2. Meter into the agitated bulk liquid. Condense evaporated MVE and return it within the batch. After feed ends, assess a staged temperature rise against residual reaction heat. Evaluate caustic washing followed by water washes (4) for deactivation and residue removal before degassing. This would add water to the hot-melt route and generate aqueous fluoride-bearing waste. Verify phase separation, polymer recovery, residue levels and drying duty before adopting the wash.
3. Degas to a separate condenser and closed receiver. Hold condensate for assay and possible repurification outside the boundary. Credit no cross-batch recycle. Send uncondensed monomer from both condensers to thermal incineration within the boundary. Include stack emissions and any treatment residues. Discharge melt through heated transfer.

Addition gives n CH₂=CH–OCH₃ → [–CH₂–CH(OCH₃)–]ₙ. **ASSUMED** pure MVE equivalent, negligible end groups, no side products or polymer losses, and all unreacted MVE stripped. At batch conversion X and net capture fraction R of unreacted MVE, the *calculated* MVE balance in kg per tonne is

- fresh feed = 1,000/X
- receiver = R × (1,000/X − 1,000)
- incinerator inlet = (1 − R) × (1,000/X − 1,000).

Thus 1,000 kg is the stoichiometric minimum feed. Internal reflux cancels. Batch and overall conversion coincide without external recycle. Neither X nor R is established. Initiator, carrier, quench, combustion air and fuel remain outside this partial balance.

## Heat removal

The background of (4) reports a heat release of 60 kJ/mol for n-butyl vinyl ether. **ASSUMED** the same heat per mole of MVE. Prefer this analogue for the reference duty because it reflects polymerisation of the same vinyl ether group. At 58.1 kg/kmol (1), the *calculated* heat release is 60 × 1,000 / 58.1 ≈ **1,033 MJ/t**.

Independent cross-check *calculated* with Caleb Bell's [thermo 0.6.1 Joback.Hf](https://thermo.readthedocs.io/thermo.group_contribution.joback.html) (MIT), ideal-gas formation enthalpies at 298.15 K, following [ADR 0037](../adr/0037-package-property-values-are-single-facts.md). Use a methyl-capped chain CH₃–[CH₂–CH(OCH₃)]ₙ–CH₃ so the end groups cancel. Reproduce with group counts in the package's numerical order:

```python
from thermo.group_contribution.joback import Joback

def chain(n):
    return Joback.Hf({1: n + 2, 2: n, 3: n, 22: n})

monomer = Joback.Hf({1: 1, 5: 1, 6: 1, 22: 1})
delta_h = chain(11) - chain(10) - monomer  # J/mol
```

The chain increment is −199.42 kJ/mol and MVE is −112.04 kJ/mol. The difference of −87.38 kJ/mol implies 87.38 × 1,000 / 58.1 ≈ **1,504 MJ/t**, about **45.6% higher** than the reference. Joback omits the stabilising interaction between the vinyl group and ether oxygen in the monomer, likely overstating heat release. Phase corrections, temperature dependence and the change in alkyl group also remain uncertain.

**ASSUMED** no net sensible heat storage, losses or other heat inputs. A 50:50 split of integrated cooling duty gives **516 MJ/t each** for reflux condensation and jacket cooling at the reference heat release, or 752 MJ/t each at the Joback upper screening bound. Without reflux the jacket alone would face **1,033 MJ/t** or 1,504 MJ/t respectively at unchanged conversion. Neither case gives peak power or establishes safe operation. Confirm by reaction calorimetry and measure boil-up, condenser pressure and viscosity-dependent jacket performance before sizing.

## Evidence and next decision

1. [USCG CHRIS, Vinyl methyl ether](https://m.cameochemicals.noaa.gov/chris/VME.pdf), open sheet, §§9.1–9.3 and 9.16 checked. Physical properties only. No heat of polymerisation supplied.
2. [US 2,653,923 A](https://patents.google.com/patent/US2653923A/en), open patent, sole Example, opening paragraph and first two paragraphs after the catalyst table read. The refrigerated solid-grade run used an alkaline stop. *Calculated* isolated mass recovery was 147/290 ≈ 51% after sorting and purification. This cannot establish conversion, a melt temperature window or an industrial quench.
3. [Ullmann’s, Poly(Vinyl Ethers)](https://doi.org/10.1002/14356007.a22_011), original edition per #1678, §§2–3 pp. 481–483 and §§4–5 pp. 483–484. Route pointer from issue author’s reading only, not independently accessed. No design data taken.
4. [US 5,616,812 A](https://patentimages.storage.googleapis.com/b3/2c/17/e6646977f54503/US5616812.pdf), Background of the Invention, col. 2, lines 25–30, citing the *Polymer Handbook*, 3rd ed., p. II/299. In Example 16, col. 22, lines 25–44, the authors fed 47 g MVE over 5 h to a stirred autoclave containing toluene, methanol and BF₃ diethyl etherate and held the mixture near 25 °C. Three washes with 5 wt% NaOH, three water washes and vacuum stripping yielded 42 g polymer. This low-molecular-weight solution-phase analogue gives an indicative reaction temperature for trials. Isolated yield does not establish bulk-melt conversion or a suitable melt operating temperature.

References support original notes and individual facts only.

**Next deliverable after review** is a batch block flow diagram with separate reaction and finishing periods. Reuse generic stirred-vessel, condenser, receiver and oxidiser operations. First obtain a matching melt run with feed history, initiator dose and lifetime, kinetics, selectivity, temperature, pressure, cycle time and residual analysis. Test a polymer activity model against MVE–polymer vapour equilibrium for stripping. Close refrigeration, agitation power, finishing heat and oxidiser fuel demands. Review flammable releases, loss of cooling, relief, corrosion and fluoride fate before selecting materials or vent treatment details. No balanced PFD or 3D work proposed.
