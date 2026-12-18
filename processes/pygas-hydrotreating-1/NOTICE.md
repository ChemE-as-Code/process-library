# Notice

The raw pyrolysis gasoline of this design (stream S1 of `process/flowsheet.yaml`: its lump mass
fractions, temperature and pressure) and the ratio of make-up hydrogen to pygas (stream S7) are
taken from node A1 of the dataset

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez (2024), dataset of the Rotterdam
> industrial-cluster model, 4TU.ResearchData,
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

which is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The dataset
belongs to the publication

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez (2024), Circular Economy and
> Sustainability, https://doi.org/10.1007/s43615-024-00410-5

Changes made:
- the fractions are renormalised after a sulfur lump (thiophene) is added;
- each named lump is represented by an ASSUMED pure component;
- the hydrogen ratio is applied to a different scale.

All three are recorded in DESIGN.md (D-003, D-004, D-006). Each value cites the node and the
stream or field it comes from. The node's table is not redistributed, and no other part of the
dataset is used.

The component properties in `process/materials.yaml` come from the `chemicals` 1.5.2 and `thermo`
0.6.1 packages (MIT licence), used as single facts with the package and method named.
