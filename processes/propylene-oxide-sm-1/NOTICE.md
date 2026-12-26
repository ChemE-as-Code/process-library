# Notice

Values from node P6 (propylene oxide and styrene) of the following dataset are used for comparison:

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez (2024), Representative model of the
> Port of Rotterdam input data (data of "Understanding the Level of Integration in Existing
> Chemical Clusters: Case Study in the Port of Rotterdam"), 4TU.ResearchData,
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

It is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

What is taken (DESIGN.md D-002, D-003, D-006, D-011):
- the yearly flows of propylene oxide (295.558 kt/a), styrene (666.332 kt/a), ethylbenzene (783.75
  kt/a), propylene (250.92 kt/a) and hydrogen (3.6 kt/a);
- the yearly steam (MPS, LPS and LLPS together), electricity and cooling water duties;
- the oxygen content of the oxidation vent (4.97 wt%) and the composition of the propylene and
  oxygen vent (78.7 and 21.3 wt%).

Changes made:
- the yearly flows and duties are divided by the propylene oxide or styrene flow and converted to
  kg/kg, kWh/kg and kWh/t; the three steam levels are added; the oxygen content is also given in mol%;
- the capacity of this design (300 kt/a) is rounded from the node's.

No stream of this design is copied from the dataset; its flows come from this entry's own balance.
The node's table is not redistributed.

The component properties in `process/materials.yaml` and `scripts/balance.py` come from the
`chemicals` 1.5.2 and `thermo` 0.6.1 packages (MIT licence), used as single facts with the package
named.
