# Notice

Values of this design are taken from node A1 (the aromatics complex) of the dataset

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez (2024), Representative model of the
> Port of Rotterdam input data (data of "Understanding the Level of Integration in Existing
> Chemical Clusters: Case Study in the Port of Rotterdam"), 4TU.ResearchData,
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

which is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The dataset
belongs to the publication

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez (2024), Understanding the Level of
> Integration in Existing Chemical Clusters: Case Study in the Port of Rotterdam, Circular
> Economy and Sustainability 5(1):125-146, https://doi.org/10.1007/s43615-024-00410-5

What is taken (DESIGN.md D-002, D-003, D-006):
- the composition, temperature and pressure of the pygas feed FS-PYGAS (stream S1 of
  `process/flowsheet.yaml`);
- the FS-PYGAS flow (2220.7 kt/a) and the flow and purity of the first hydrogen feed FS-H2-1,
  which give the ratio of make-up hydrogen to pygas (stream S7); the pygas flow is also quoted
  as scale context;
- the hydrogen in the node's outlets WS-PRG and WS-OFFGA, used only as a cross-check of the
  hydrogen consumption.

Changes made:
- of the 24 components of FS-PYGAS, 18 are kept; thiophene, methylthiophene and dimethyl
  disulfide are lumped as one thiophene component with the same sulfur (218 ppm(wt) S);
  cyclopentadiene is added to the isoprene lump; pyridine and benzoic acid (0.15 wt% together)
  are dropped; the fractions are renormalised to 1;
- each named lump is represented by an ASSUMED pure component;
- the hydrogen ratio is applied to a different scale, and assigning FS-H2-1 to the pygas
  hydrotreating part of the node is ASSUMED.

Each value cites the node and the stream or field it comes from. The node's table is not
redistributed; its product split, its other feeds and its other fields are not used.

The component properties in `process/materials.yaml` come from the `chemicals` 1.5.2 and `thermo`
0.6.1 packages (MIT licence), used as single facts with the package and method named.
