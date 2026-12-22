# Notice

The files of this folder that cite node P11 or SRC-1 use individual values of, or per-kg
figures calculated from, the dataset below: `process/flowsheet.yaml` (the fresh butane S1, the
hydrogen S7, the isobutane product's and the C5 drag's conditions, and the comparison with the
fuel gas's temperature), `process/design-basis.yaml`, `process/reactions.yaml` (the cracking
sized to the node's propane and ethane), `scripts/balance.py` (the cross-check values of node
P11), `equipment/equipment-list.yaml` (the node's steam, C5+ and hydrogen conditions),
`lca/lca.yaml`, `lca/mappings.yaml` and the generated `lca/dataset.yaml` (the feed's composition,
the hydrogen grade, the capacity), `DESIGN.md` (source SRC-1, decisions D-002 to D-011),
`plant.yaml`, `process.yaml`, `README.md` and `PROGRESS.md`. So do the library's shared rows for
this entry: `benchmarks/refining.yaml` (the references `rotterdam-p11-steam-heat` and
`rotterdam-p11-electricity`), `coverage.yaml` (capacity and grade) and `markets/isobutane.yaml`
(the producer's description). All of them use values of the dataset

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez, "Representative model of the Port of
> Rotterdam input data", 4TU.ResearchData, version 1 (2024),
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). It accompanies the paper

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez, "Understanding the Level of
> Integration in Existing Chemical Clusters: Case Study in the Port of Rotterdam", Circular
> Economy and Sustainability 5(1) (2025) 125-146, https://doi.org/10.1007/s43615-024-00410-5

The values are taken from node P11 ("Isobutane") of `node_data.json` and its links in
`material_links.json`: the feed FS-C4 (flow, mass fractions, temperature, pressure), the auxiliary
hydrogen FS-H2-1, the product to node P1, the C5+ stream WS-C5+, the fuel gas WS-FUEL and the purge
WS-PRG1, and the node's energy use by steam level, electricity, cooling and chilled water. The
per-kg figures are our own calculation; the design itself (arrangement, reactions, columns,
chloride and caustic systems, duties) is ours and deviates from the node where DESIGN.md D-011
says so. None of the dataset's files are redistributed here. The dataset is the output of an
Aspen Plus V12 model built at TU Delft, not plant data.
