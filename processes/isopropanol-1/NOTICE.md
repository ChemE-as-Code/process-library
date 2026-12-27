# Notice

This entry cites single values from the dataset

> Tan M, Ibarra-Gonzalez P, Nikolic I, Ramirez Ramirez A (2024). Data from: Understanding the
> Level of Integration in Existing Chemical Clusters: Case Study in the Port of Rotterdam.
> 4TU.ResearchData (record title: "Representative model of the Port of Rotterdam input data"),
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545
> (related article: https://doi.org/10.1007/s43615-024-00410-5)

licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The values are cited in:

- DESIGN.md (SRC-9, D-012);
- `lca/lca.yaml`: the notes of feed:PRC, feed:CYH and feed:LPS and the dataset's
  `system_boundary.excluded`;
- `lca/dataset.yaml`, which is generated from `lca/lca.yaml` and carries the same notes;
- `process.yaml` (references).

The values used are those of node P7 (isopropyl alcohol) in `node_data.json` and its material
links: the cyclohexane make-up, the LP steam, the light ends and their ether content, and the
purge streams. The per-tonne figures (16.9 kg/t, about 12.6 GJ/t, about 6 % ether selectivity)
are our arithmetic on the dataset's annual flows and the isopropanol in the plant's two product
streams (about 156.5 kt/a: the dried product and the aqueous isopropanol sent on to node P8). They
are used for comparison only: no value of the dataset enters the flowsheet or any exchange amount
of the LCI; they appear only as comparison notes, and none of the dataset's tables or files are
copied or redistributed here.
