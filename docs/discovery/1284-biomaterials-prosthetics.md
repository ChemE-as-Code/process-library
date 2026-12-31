# Biomaterials and prosthetics: machined UHMWPE acetabular liners

[Issue #1284](https://github.com/ChemE-as-Code/process-library/issues/1284) · Coverage #174 · Parent #306 · P3 · Unreviewed discovery brief

Select the **acetabular liner**, the polymer insert sold separately from the metal hip socket shell.
The proposed factory sells an inspected, unpackaged component to the device manufacturer
(**ASSUMED** contract machining gate). The published Marathon route [1] identifies a point
where machining ends and packaging begins. An actual sale at that intermediate gate and
deployment of the proposed line remain **OPEN**. No process ID is reserved.

## Candidate choice

| Candidate | Production route | Decision |
| --- | --- | --- |
| Ultra-high-molecular-weight polyethylene (UHMWPE) liner | Crosslink extruded stock, heat treat and machine [1, 2] | Selected. Published processing sequence and a count for the same product family allow a separate screen of polymer cutting losses. |
| Synthetic hydroxyapatite powder | Precipitate, dry and calcine | Already the runner-up in [#1183](1183-bioceramics.md), which selected a sintered ZTA femoral head. The liner is the opposing polymer component. |
| Dental zirconia blank | Press and partially sinter powder | [#945](945-dental-materials.md) already stops at a machinable blank. Here the factory cuts the final shape. |
| PMMA bone cement | Formulate polymer powder and a separate liquid | Component split and filling losses **OPEN**. [#1182](1182-acid-resistant-cement.md) covers mineral powder for silicate mortar and supplies no basis for this formulation. |

## Scale and route

One hospital department recorded **484 Marathon liners** among 1,120 liners of two families
during 2004–2018 [1, PDF p. 2]. This is a count of units used before study exclusions.
It establishes demand at one centre. Annual plant output, mass per unit and the share
made by any one supplier are **OPEN**. Keep P3 pending a production record.

The reported sequence starts with extruded UHMWPE rod. Irradiation crosslinks the
polymer, followed by remelting, annealing and machining [1, PDF p. 3]. An independent
description of Marathon material identifies ram extrusion, irradiation and remelting [2].
The screen buys treated stock so that uncertainties in irradiation and thermal processing
do not enter the machining yield.

## Factory boundary

**Functional unit — 1 kg of accepted, unpackaged liners at the machining shop exit.**
Gate choices are **ASSUMED**. This is a material accounting model without device specifications.

| Stage | Included or crossing the gate | Outside |
| --- | --- | --- |
| Supply | Buy treated UHMWPE rod, electricity and cutting tools | Resin production, ram extrusion, irradiation, remelting, annealing and tool manufacture |
| Conversion | Cut blanks, machine cavity and exterior, remove chips, inspect | Manufacture of head, shell and other assembly parts |
| Dispatch | Accepted liners leave as the only saleable stream | Final cleaning, packaging, sterilisation and distribution. The published route includes packaging and subsequent plasma sterilisation [1]. |
| Residues | Collect polymer chips, saw kerf, rod ends, rejects and worn tooling separately as waste. No co-product or internal recycle credited. | Recovery or disposal by waste contractors. Coolant use and any spent fluid **OPEN**. |

No direct library feed matches the purchased rod. `polyethylene-1` makes high-density
polyethylene by slurry polymerisation [3]. It does not supply treated UHMWPE stock.
`ethylene-1` could supply monomer upstream of a missing UHMWPE resin process.
The library also lacks a producer of the crosslinked, heat-treated rod.

## Screening balance

Use dry polymer mass only. **ASSUMED** constant density, one cylindrical blank per
part and a hemispherical shell as a volume proxy. Let the cylinder radius and height
both equal R and the cavity radius equal r. Ignore cutting allowance, saw kerf,
rod ends and rejects in this ideal case. Their actual rates are **OPEN**.

- Blank volume = πR³. Shell volume = 2π(R³ − r³)/3.
- For **ASSUMED** r/R = 1/2, retained fraction = (2/3)(1 − 1/8) = 7/12 (*calculated*).
- Blank input = 1 ÷ (7/12) = **1.714 kg**. Exterior turning removes 1/3 of the blank
  or **0.571 kg** and boring removes 1/12 or **0.143 kg** (*calculated*, rounded).
- Closure (*calculated*) — 1.714 kg in = 1.000 kg accepted + **0.714 kg chips** out.
- With **ASSUMED** r/R = 3/4, input rises to 96/37 = **2.595 kg** per kg accepted
  (*calculated*). Neither scenario represents a measured yield.

Before promotion, obtain paired rod and accepted-part weights for the same production
lot, weigh chips, offcuts and rejects separately, and meter machining electricity.
These data would replace the geometry proxy and establish whether chip recovery matters.

## Source register

Only factual observations and original calculations are used. No reproduction rights
are assumed for the external publications.

1. [EBRA comparison of two liner families](https://pmc.ncbi.nlm.nih.gov/articles/PMC8354953/pdf/),
   PDF pp. 2–3, materials and methods. Departmental statistics on p. 2 and Marathon
   processing on p. 3. Open article, facts only from indexed PDF pages.
2. [Directional wear study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2593892/),
   2008, unpaginated HTML, experimental materials paragraph identifying DePuy Marathon.
   Public manuscript, stock history only. Test specimens provide no factory yield.
3. [Library polyethylene process](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyethylene-1),
   README heading and process description. Repository design metadata, CC BY 4.0.
4. [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Biomaterials, Prosthetics, and Biomedical Devices*.
   [Wiley catalogue](https://www.wiley-vch.de/en/areas-interest/natural-sciences/kirk-othmer-encyclopedia-of-chemical-technology-978-0-471-48520-9),
   unpaginated Content tab, fifth edition, volume 3. Bibliographic facts only.
   Chapter DOI, sections and pages **OPEN**.
   No chapter text or design data used.
