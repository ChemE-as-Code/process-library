# Notice

Values from node P1 (propylene oxide and tert-butanol) of the following dataset are used, for
comparison and for two inputs named below:

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez (2024), Representative model of the
> Port of Rotterdam input data (data of "Understanding the Level of Integration in Existing
> Chemical Clusters: Case Study in the Port of Rotterdam"), 4TU.ResearchData,
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

It is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

What is taken (DESIGN.md D-002, D-008, D-010, D-012):
- the yearly flows of propylene oxide (246.77 kt/a), wet tert-butanol (603.33 kt/a), isobutane
  (549.0 kt/a), propylene (189.08 kt/a), oxygen (264.83 kt/a) and octane (1.34 kt/a);
- the yearly steam (the three levels together), electricity, cooling water and chilled water duties;
- the tert-butanol lost with the catalyst residue (9.1 kt/a) and the hydroperoxide left in the
  tert-butanol (0.2 wt%).

Changes made:
- the yearly flows and duties are divided by the propylene oxide flow and converted to kg/kg, GJ/t
  and kWh/t; the three steam levels are added;
- the capacity of this design (250 kt/a) is rounded from the node's;
- the share of tert-butanol left with the catalyst (1.5 %) is rounded from the node's;
- the octane make-up is scaled to this design's capacity (1358 t/a, a cut-off record of the LCI).

No stream of this design is copied from the dataset; its flows come from this entry's own balance.
The node's table is not redistributed.

The component properties in `process/materials.yaml` and `scripts/balance.py` come from the
`chemicals` 1.5.2 and `thermo` 0.6.1 packages. The MIT licence covers their code, not the handbook
data they carry. The values are used as single facts; no coefficients or tables are copied. DESIGN.md
("Property register") names the method or table and the underlying work of each.
