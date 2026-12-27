# Notice

`DESIGN.md` (decision D-015 and the source SRC-RDAM), `benchmarks/aromatics.yaml` (the
references `rotterdam-a2-benzene-consumption` and `rotterdam-a2-hydrogen-consumption`),
`process.yaml` and `README.md` quote per-kg figures calculated from the dataset

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez, "Representative model of the Port of
> Rotterdam input data", 4TU.ResearchData, version 1 (2024),
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). It accompanies the paper

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez, "Understanding the Level of
> Integration in Existing Chemical Clusters: Case Study in the Port of Rotterdam", Circular
> Economy and Sustainability 5(1) (2025) 125-146, https://doi.org/10.1007/s43615-024-00410-5

The figures are our calculation from node A2 ("Cyclohexane") of `node_data.json` (energy use in
TJ/y, hydrogen supply) and its links in `material_links.json` (benzene feed, product and purge
streams in kt/y), each divided by the node's product of 273.4 kt/y; they are not a copy of the
dataset. None of the dataset's files are redistributed here. The dataset is the output of an
Aspen Plus V12 model built at TU Delft, not plant data.
