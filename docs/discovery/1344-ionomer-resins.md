# Ionomer resins from ethylene and methacrylic acid

[Issue #1344](https://github.com/ChemE-as-Code/process-library/issues/1344) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

| Route | Evidence of commercial scale | Decision |
| --- | --- | --- |
| High-pressure radical copolymerisation of ethylene with methacrylic acid (MAA) or acrylic acid, then partial Na or Zn neutralisation | [US5306760A, description of commercial hard ionomers](https://patents.google.com/patent/US5306760A/en) identifies sodium 8940 and zinc 9910 grades. Plant throughput and deployment of the sequence below **OPEN**. | Select sodium E/MAA for its reported acid and salt fractions. Acrylic acid and zinc require separate recipes. |
| Perfluorosulfonic acid membrane ionomers | Commercial output for the precursor-to-membrane route **OPEN**. | Exclude. Fluorinated monomer supply, film formation and hydrolysis belong with [fluoropolymers](1004-fluoropolymers.md). |
| Sulfonated polystyrene | Commercial tonnage for a specified partially sulfonated thermoplastic **OPEN**. | Exclude. Sulfonation adds a separate reaction and acid recovery step. Crosslinked beads belong with [ion-exchange resins](1051-ion-exchange-resins.md). |

[Ullmann, Specialty Plastics](https://doi.org/10.1002/14356007.a24_529),
§§5.2 and 5.3.4–5, as indexed in #1344, distinguishes the free-acid
precursor from its partially neutralised product and the membrane route.
[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Ionomers*, remains a
title lead. Chapter DOI, edition and sections **OPEN**. No encyclopedia
design values enter the screen.

## Product and gate

Count **one tonne of dry sodium E/MAA pellets** at the resin plant gate.
Use the approximate Surlyn 8940 composition in [US5306760A, description,
paragraph on 8940 and 9910](https://patents.google.com/patent/US5306760A/en)
as a target. Take 15 wt% MAA on the free-acid polymer basis and neutralise
29% of its acid sites. The MAA repeat fraction is
(15/86.09)/(15/86.09 + 85/28.05) = **5.44 mol%**. Pellet form and
additive-free formulation are **ASSUMED**.

Purchase ethylene from `ethylene-1`, MAA and aqueous NaOH from external
suppliers, with `chlor-alkali-1` the library match for NaOH. MAA supply
is a gap ([#1090](https://github.com/ChemE-as-Code/process-library/issues/1090)).
`methyl-methacrylate-1` supplies the ester, which cannot supply the free
acid groups directly. Zinc oxide supply for a Zn variant is **OPEN**.

Compress feed and recycle, copolymerise in a high-pressure radical
autoclave, separate unreacted monomers and return recovered material.
Inject caustic into the separated melt, compound in a vented extruder,
condense vent water for wastewater treatment, cool, pelletise and dry.
[US6518365B1, discussion of Table 2 examples](https://patents.google.com/patent/US6518365B1/en)
supports melt injection. Complete monomer removal before neutralisation
is **ASSUMED** to avoid consuming base on residual MAA. Exclude upstream
feed manufacture and [film or part conversion](1211-plastics-processing.md).

## Screening balance

Use rounded formula masses (**ASSUMED**, kg/kmol) of 28.05 for ethylene,
86.09 for MAA, 40.00 for NaOH and 18.02 for water. Each converted COOH
takes one NaOH and releases one water. For P kg of precursor the converted
sites are n = 0.15 × 0.29 × P / 86.09 kmol. Solving
P + (40.00 − 18.02)n = 1,000 gives P = 989.016 kg and n = 0.499735 kmol.
At **ASSUMED** 50 wt% caustic, buy 39.979 kg solution including 19.989 kg
NaOH. Carrier water plus reaction water gives 28.995 kg condensate.

[US20110089075A1, preparation of copolymer A2.1](https://patents.google.com/patent/US20110089075A1/en)
reports 18% ethylene conversion for a 27.2 wt% MAA copolymer. Applying
18% per pass here is **ASSUMED**. Also **ASSUMED** are 90% MAA conversion,
1% purge of each unreacted monomer and quantitative polymer recovery.
For incorporated mass I and conversion X, reactor feed F = I/X,
recycle R = 0.99(F − I) and purchases = F − R.

| kg per tonne | Incorporated | Reactor feed | Recycle | Purge | Purchased |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ethylene | 840.663 | 4670.353 | 3791.392 | 38.297 | 878.960 |
| MAA | 148.352 | 164.836 | 16.319 | 0.165 | 148.517 |

At the gate, purchases total **1,067.456 kg** per tonne. The outlets
are **1,000 kg pellets** and **67.456 kg waste** (purges plus condensate,
summed before rounding). Send ethylene purge to off-gas
treatment and MAA purge to organic waste treatment. No saleable co-product
or recovery credit. Initiator, regulator, cooling water makeup and fines
are **OPEN** and omitted from this main-component balance.

## Priority and open items

Retain **P3** pending producer evidence tying the grade to a plant,
paired monomer conversions, separator recoveries and pellet yield.
Compression electricity and extrusion electricity (each in kWh per tonne)
are **OPEN**. Obtain recycle pressures and compressor duties, then
measure extruder power at the specified neutralisation and throughput.
