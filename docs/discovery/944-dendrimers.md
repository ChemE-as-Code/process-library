# Dendrimers — generation 0 poly(amidoamine) in methanol

**Unreviewed discovery brief for [#944](https://github.com/ChemE-as-Code/process-library/issues/944) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

**Defer a process entry and retain P3.** Aldrich sells an ethylenediamine (EDA) core PAMAM generation 0.0 solution at 20 wt% in methanol (1). Kilogram production is reported for the PAMAM family (2). For this generation the evidence connects feeds to a laboratory product (3), but leaves the scale and recovery of material meeting the sale specification unresolved. No plant-scale production of this grade by the selected route was verified.

## Boundary and product

The functional unit is **1 kg of saleable solution** at the formulation outlet, before filling. A kilogram is a convenient normalization for a small-volume reagent offered in gram quantities (1). It implies no particular batch size.

Start with purchased EDA, methyl acrylate and methanol. Include ester formation, amidation, removal of excess reagents and solvent, purification and adjustment to the labelled concentration. Count recovered liquids leaving the boundary, vents and residues separately. Exclude feed manufacture, packaging and downstream derivatization. The target solute has four terminal primary amines and formula C22H48N10O4 (1). Higher generations and luminescent derivatives are outside the boundary.

## Routes and demonstrated scale

| Route | What the open record establishes |
| --- | --- |
| Divergent PAMAM, conventional batch | Andreitchenko (2006, 2) reports kilogram production and commercial distribution across PAMAM. The batch comparison in (3, 2012) gives no corresponding kilogram run for EDA-core G0. Aldrich lists 1 g of 412368 in kit 664138 (1, accessed 2026). Pack size cannot establish reactor scale. |
| Divergent PAMAM, continuous micromixing | Laboratory demonstration (3, 2012). Syringe pumps feed methanolic solutions. The authors report 99% yield of the tetraester and 98% for its conversion to G0. Isolated saleable mass per campaign and pilot or plant throughput are **OPEN**. |
| Poly(propylene imine) (PPI) | Van Hest (1996, 4) describes DSM's multikilogram capability for repeated acrylonitrile addition and cobalt-catalysed hydrogenation starting from 1,4-diaminobutane. The account gives no measured plant rate. This makes a different backbone and cannot supply the specified PAMAM. |

Select the micromixer demonstration for the reaction basis because it identifies both steps through G0. The supplier's manufacturing method is **OPEN**. The reported reaction yields alone cannot determine losses through finishing.

## Balance per functional unit

One EDA core adds four methyl acrylates. Four more EDA molecules each replace one ester methoxy group, releasing four methanols (3). The ideal net reaction is

```text
5 C2H8N2 + 4 C4H6O2 → C22H48N10O4 + 4 CH4O
```

**ASSUMED** complete selective reaction and recovery, with reaction methanol removed separately before formulation. For reproducibility the calculation uses rounded atomic masses C 12.011, H 1.008, N 14.007 and O 15.999 (5). The resulting 516.692 g/mol gives 200 / 516.692 mol of G0 per functional unit.

| Flow | kg per kg solution | Basis |
| --- | ---: | --- |
| In, EDA core | 0.023263 | *calculated* |
| In, EDA incorporated by amidation | 0.093054 | *calculated* |
| In, methyl acrylate | 0.133294 | *calculated* |
| In, formulation methanol | 0.800000 | *calculated* |
| Out, solution including 0.200000 kg G0 and 0.800000 kg methanol | 1.000000 | *calculated* from (1) |
| Out, reaction methanol | 0.049611 | *calculated* |
| In and recovered, reaction solvent and excess EDA or acrylate | OPEN | Gross charges, recycle purity and purge unknown |
| In and out, purification washes, solvent losses, off-spec oligomers and residues | OPEN | No finishing balance for this grade |

**Ideal closure residual (in − out) = 1.049611 − 1.049611 = 0.000000 kg/kg solution.** Actual closure is **OPEN**. The table gives net reactant consumption. In particular, excess EDA used to limit side reactions (3) must be separated even if it is recycled.

## Library overlap

Repository check on 2026-12-29. Entries below identify producers and mapping keys.

| Material | `processes/` | `coverage.yaml` | `chemicals/chemicals.yaml` | `lci/mappings.yaml` |
| --- | --- | --- | --- | --- |
| PAMAM G0 solution | None | None | None | None |
| EDA | `ethyleneamines-1` | `ethyleneamines` | `ethylenediamine` | `ethyleneamines-atlas` |
| Methyl acrylate | `acrylate-esters-1`, methyl case | `methyl-acrylate` | `methyl-acrylate` | No dedicated mapping found |
| Acrylonitrile (PPI only) | `acrylonitrile-1` | `acrylonitrile` | `acrylonitrile` | `acrylonitrile-atlas`, `acrylonitrile-monomer` |

## Open points

- Obtain a G0 campaign record with feed rates, run length, isolated mass and release tests for residual EDA, ester and oligomers.
- Establish solvent and amine recovery duties, wash volumes, product loss and waste treatment per accepted kilogram before estimating utilities or environmental burdens.

## Source register

1. Aldrich [412368 product specification](https://www.sigmaaldrich.com/US/en/product/aldrich/412368) and [664138 kit contents](https://www.sigmaaldrich.com/US/en/product/aldrich/664138), accessed 2026-12-29.
2. E. V. Andreitchenko, [Mainz dissertation](https://pure.mpg.de/rest/items/item_1424985_2/component/file_1424984/content#page=11), 2006, chapter 1, discussion of PAMAM synthesis and scale.
3. [US20120298037A1, Microchemical nanofactories](https://patents.google.com/patent/US20120298037A1/en), 2012, PAMAM experiments with microreactor system 1500.
4. J. C. M. van Hest, [New molecular architectures based on dendrimers](https://pure.tue.nl/ws/files/1428735/456133.pdf#page=12), 1996, §1.3.
5. CIAAW, [abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), calculation constants.

Licensed pointers only from #944 — [Ullmann](https://doi.org/10.1002/14356007), *Dendrimers*, and [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Dendrimers* and *Dendrimers, Luminescent*. No data taken from these entries.
