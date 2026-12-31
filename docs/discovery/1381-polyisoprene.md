# Synthetic polyisoprene (SKI-3 Group 1)

[Issue #1381](https://github.com/ChemE-as-Code/process-library/issues/1381) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Discovery priority pending. Maturity and validation unassessed.

## Shipped grade

Select **SKI-3 Group 1**, solid, uncured synthetic cis-1,4-polyisoprene (IR).
The [Nizhnekamskneftekhim specification, 19 October 2018, p. 1](https://globusrubchem.com/wp-content/uploads/2021/06/ski_3en-ISOPRENE-RUBBER-GLOBUS-RUBCHEM-With-Watermark.pdf)
links SKI-3 to titanium-catalysed solution polymerisation and specifies
30 ± 1 kg bales. Group 1 requires a Mooney viscosity of 75–85 MU
(ML 1+4 at 100 °C). Group 2 falls below that interval. The specification
supports a commercial grade and route family. Current deployment at a
named plant, throughput and the exact catalyst recipe remain **OPEN**.

[Natural rubber #816](816-natural-rubber.md) starts with field latex
containing polymer made by the tree. Here the plant builds the chains from
isoprene monomer. Shared cis linkage chemistry does not establish equivalent
processing properties or justify using a latex concentrate inventory.
Lithium-initiated IR, trans grades and liquid rubber are outside this case.

## Proposed factory boundary (ASSUMED)

Use **1 t net rubber as shipped** at the baler. Include retained antioxidant,
stearic acid and residual volatiles in that mass. Track wrapping separately.
The specification limits drying loss to 0.60%, equivalent to at most 6 kg
per tonne. This limit supplies neither actual moisture nor a solvent split.

1. Receive polymer-grade [isoprene #1057](1057-isoprene.md). Assign bulk
   purification to the monomer supplier. Include final drying and removal
   of catalyst poisons from fresh and recycled feeds in the rubber plant.
2. Prepare the titanium catalyst under cooling and feed a cooled stirred
   reactor series with isoprene and hydrocarbon solvent. Stop polymerisation
   and stabilise the polymer solution (cement).
3. Adapt the [wet finishing train #1524](1524-rubber-finishing.md) once.
   Steam strip into water, condense overheads, separate water and recover
   solvent and unreacted monomer for reuse. Count fresh makeup across the
   gate and report purge, vents and wastewater separately.
4. Screen, dewater and dry the crumb, then press and wrap bales. Account
   for fines and off-grade rubber. Exclude downstream compounding, curing
   and external effluent treatment.

## Evidence needed for a balance

[US3502636A, example 1(a)](https://patents.google.com/patent/US3502636A/en)
provides a bench precedent for the titanium tetrachloride / aluminium
trialkyl route. Its charge of 240 g isoprene per 1.5 L n-hexane gives
160 g monomer per litre of solvent (calculated). The example uses
additional activators. Its yield and cis fraction cannot establish SKI-3
reactor conversion or grade compliance.

Addition polymerisation conserves monomer mass in the repeat units.
At steady state, reconcile fresh isoprene with polymer in saleable bales,
polymer losses and unrecovered monomer, allowing separately for side
products. **OPEN** inputs include feed impurity limits, solvent identity,
catalyst and quench doses, temperature, residence time, conversion,
cement solids and recovery fractions. Obtain grade-specific crumb moisture,
steam, power and drying data before transferring any duties from
polybutadiene. Confirm viscosity and drying loss on the same production basis.
