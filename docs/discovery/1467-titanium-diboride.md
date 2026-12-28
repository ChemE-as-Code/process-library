# Titanium diboride powder

[Candidate #1467](https://github.com/ChemE-as-Code/process-library/issues/1467)
under #306 and #174. P3, reference collection, proposed brief awaiting review.
No process ID reserved. Calculation maturity and plant feasibility remain unassessed.

## Route decision

Use **purchased boron carbide, titania and carbon** for the first powder study.
Source [1] connects a specific electric furnace and feed mixture to observations
of residual oxygen in the powder. This gives a test for incomplete reduction.
Buying B₄C also separates furnace development from boron carbide manufacture
(#746). Revisit the choice when that upstream inventory is available.

The direct carbothermic alternative consumes boria instead of B₄C.
The ideal balance is TiO₂ + B₂O₃ + 5 C → TiB₂ + 5 CO (*calculated*).
It avoids buying a reduced boron feed but produces five moles of CO per mole
of TiB₂ at this gate versus two below. Boron lost to the gas train and the
required excess boria are **OPEN**. The gas comparison alone cannot establish
a lifecycle advantage because B₄C production also consumes resources.

- Self-propagating synthesis from Ti and B would require elemental feeds and control of the reaction front. Keep it as a comparator.
- Molten-salt electrolysis would require a cell, bath management and salt removal from the recovered solids. Exclude it from furnace sizing.

## Coverage and variants

The local coverage.yaml and chemicals/chemicals.yaml contain no TiB₂ route
or matching boron feed entry. No boron production folder was found.
Use the issue links in [3] to check #746 for B₄C and #772 for the oxide
supply before modelling either. Recheck #747 and #887 for overlap before
opening children. Live issue contents were outside this checkout.

- `processes/titanium-dioxide-1` supplies a possible raw chloride-route TiO₂ basis. Check assay, coatings and size against the furnace feed.
- `processes/silicon-carbide-1` offers an Acheson furnace electricity accounting pattern and solids split example. Its energy intensity and ingot recovery are specific to SiC.
- `aluminium-1` is a downstream interface only. Exclude consolidation, evaporation boats with BN, cathodes, crucibles and armour.

Zirconium diboride needs a zirconia-specific reduction and impurity study.
Calcium hexaboride needs a source identifying the calcium precursor and route.
Lanthanum hexaboride needs evidence for the lanthanum feed and purification
sequence. For europium hexaboride the B₄C example flagged in [3] still needs
an independent source for conversion and grade. None shares the tonne basis.

## Proposed gate-to-gate basis

| Item | Working definition |
| --- | --- |
| Output | 1 t dry, classified powder at the plant gate. **ASSUMED** minimum 99 wt% TiB₂ and volume median diameter D50 of 5 µm for screening. Achieved purity and size, test methods and customer limits **OPEN**. |
| Scale and location | Geography neutral. Site, grid mix, batch size, cycle time, annual tonnes and utilisation **OPEN**. |
| Receipt and preparation | Purchased dry TiO₂, B₄C and carbon black powders. Assays, moisture, ash and particle distributions **OPEN**. Include aqueous mixing, drying and screening as in [1]. Exclude upstream feed manufacture. |
| Reduction | **ASSUMED** batch graphite resistance furnace under argon based on [1]. Include charging and cooling. No catalyst proposed. Operating temperature, pressure, gas rate and hold time at scale **OPEN**. |
| Purification | **ASSUMED** separate partial-vacuum reheat with added TiO₂ to consume residual B₄C and free C. Test oxide dosage against both residual carbon and oxygen. Include vacuum exhaust and condensate. Conditions and removal efficiencies **OPEN**. |
| Finishing | Cool, crush, mill and classify. Capture dust at transfers and mills. Weigh oversize, fines and filter catch separately pending assay. No recycle credit. |
| Gas and utilities | Include enclosed CO collection, particulate capture, controlled oxidation and stack discharge. Track air, residual CO, CO₂ and boron-bearing residues. Include electricity for both heats, vacuum, fans and mills, drying heat, water, cooling and argon. Furnace kWh/t and other specific duties **OPEN**. |

## Ideal reduction balance

**2 TiO₂(s) + B₄C(s) + 3 C(s) → 2 TiB₂(s) + 4 CO(g)** [1]

*Calculated* at the assumed grade floor, with pure reactants, complete
conversion and full recovery of the 990 kg TiB₂ fraction. Use rounded
atomic masses Ti 47.867, B 10.81, C 12.011 and O 15.999 [2].
Multiply each coefficient by 990 / (2 × 69.487) kmol and its molar mass.

| Stream | kg per tonne of powder, calculated |
| --- | ---: |
| TiO₂ in | 1,137.86 |
| B₄C in | 393.59 |
| Free C in | 256.69 |
| TiB₂ out | 990.00 |
| CO out before oxidation | 798.13 |

Both sides total 1,788.13 kg before individual rounding. Carbon entering
in B₄C (85.56 kg) plus free C (256.69 kg) leaves in CO (342.25 kg).
The other 10 kg of powder is an unresolved impurity allowance outside
this reaction balance. Actual charges require its composition, reheat
additions, unreacted solids and losses. No excess boria is fed on this route.

## Open questions and next deliverable

Prepare a **block flow diagram** for review with separate gas and solids
streams for each heat. Use the theoretical mass split and the residual
oxide observation in [1] as checks. Per-pass conversion, side reactions,
selectivity, overall saleable yield and achieved assay are **OPEN**.
Request paired feed and product assays, dust weights, CO flow and metered
power over a full batch before attempting a balanced PFD or inventory.

Start with solid-phase enthalpies and an ideal gas mixture. Obtain
high-temperature formation data, heat capacities, boron vapour equilibria
and rate measurements. Check graphite wear, milling contamination, CO
exposure, air ingress under vacuum and combustible dust risks. Review the
grade and boundary with maintainers before changing Project fields or
advancing the model. No 3D work proposed.

## Source register

1. [Ceramics 9 (2026), issue 8, article 83](https://doi.org/10.3390/ceramics9080083), open HTML read, §2.1, equation (1), and §3.1, discussion of Figure 1. Laboratory powder preparation and oxide observations only. Diffraction alone cannot certify the proposed mass assay. Exclude the subsequent sintering study.
2. [CIAAW abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), 2024 online table consulted, B, C, O and Ti entries. Rounded calculation inputs only.
3. [Issue #1467 and related candidates](https://github.com/ChemE-as-Code/process-library/issues/1467), supplied description read. It reports reading [Ullmann’s, Boron Carbide, Boron Nitride, and Metal Borides](https://doi.org/10.1002/14356007.a04_295.pub2), pub2, §3.2 p. 232 and §3.3 p. 233. Chapter not independently accessed. Discovery pointer only. No chapter data used.

Use cited facts and original calculations only. No source text, tables or figures are reproduced.
