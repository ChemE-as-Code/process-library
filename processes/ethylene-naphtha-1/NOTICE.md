# Notice: third-party data used in this folder

## Port of Rotterdam cluster model, node O1 (CC BY 4.0)

Some values of this entry are taken from:

> Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024). *Representative model
> of the Port of Rotterdam input data* [dataset]. 4TU.ResearchData.
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

which accompanies the paper Tan et al. (2024), *Circular Economy and Sustainability*,
https://doi.org/10.1007/s43615-024-00410-5. The dataset is licensed under the Creative Commons
Attribution 4.0 International licence (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/).

**What is used.** Individual values of node O1 (the naphtha cracker with its C4 and aromatics
units), each cited where it is used as "Tan et al. 2024, 4TU dataset DOI
10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node O1, <stream or field>":

- the naphtha feed rate (FS-NAP, 3000 kt/a), its temperature and pressure, and the mass fractions
  of its pseudo-cuts, grouped by carbon number into the surrogate feed (`process/design-basis.yaml`,
  `scripts/balance.py`, DESIGN.md D-002, D-003);
- the dilution steam rate (FS-STEAM, 1500 kt/a) and its pressure (D-004, D-007);
- the caustic soda supply from the chlor-alkali node CL1 (PS-NAOH, 17.79 kt/a at 50 wt%, D-009);
- the annual basis of the model (8000 h/a, D-002);
- the node's benzene, toluene and C8 aromatics outputs, from which the split of the BREF
  aromatics yield is derived (D-005);
- the node's ethylene (FS-ETHY, FS-ETHYL, PS-C2) and propylene (PS-C3) outputs, used only as
  comparison values in DESIGN.md D-021 and as benchmark references in
  `benchmarks/olefins.yaml` of the library;
- as comparison or derivation values only: the carbon content of the naphtha feed (FS-NAP,
  carbon_content, D-003, D-021); the node's electricity supply (about 47 MW at 8000 h/a, D-015);
  its flue gas (WS-FLUE) CO2, about 1840 kt/a (D-021); the Na2S in its spent caustic outputs
  (WS-EFF, WS-WW2), from which the implied feed sulfur of about 0.084 wt% is derived (D-009); and
  its C3 purge to fuel (WS-FG, D-005).

**Changes.** The values are regrouped, converted (kt/a to kg/h) and combined with other sources
in our own model; no table, figure or file of the dataset is copied, and the node's flowsheet is
not reproduced. Where this entry departs from the node (yields, separations, drives, products),
DESIGN.md D-021 says so. The dataset's authors do not endorse this entry.
