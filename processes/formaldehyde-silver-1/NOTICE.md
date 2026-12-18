# Notice

Individual values in `process/design-basis.yaml`, `process/flowsheet.yaml`,
`scripts/silver_balance.py`, `lca/lca.yaml`, `DESIGN.md` and the library's
`benchmarks/oxygenates.yaml` (an electricity cross-check) (each cited where it is used, as
"Tan et al. 2024, 4TU dataset DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node M7,
<stream or field>") are taken from, or checked against, the dataset

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez, "Representative model of the Port
> of Rotterdam input data", 4TU.ResearchData (2024),
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The values used are
those of node M7 (formaldehyde): operating hours, the formaldehyde production rate, the
temperature of the process and combustion air and the humidity of the process air (the node's
combustion air is dry; its humidity here is this study's assumption), the methanol purity and
the oxygen content and temperature of the flue gas. Others of its values (methanol and air rates, steam and
electricity figures) are used only as cross-checks in DESIGN.md. The node's table is not
reproduced and none of the dataset's files are redistributed here; the design itself (route,
flowsheet, balance) is this library's own and deviates from the node where DESIGN.md says so.
The dataset underlies the paper

> M. Tan et al. (2024), https://doi.org/10.1007/s43615-024-00410-5

Changes: values were converted to this design's units and basis (t/a to kg/h at 8000 h/a, mass to
mole fractions); the product rate was restated as 100 % formaldehyde.
