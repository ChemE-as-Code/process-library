# Third-party data used in this process folder

## TU Delft representative model of the Port of Rotterdam (CC BY 4.0)

Individual values of the node **M4 (Dimethyl ether)** and of its feed link from node **M1
(Methanol)** are used in this folder as a reference and cross-check: the product purity and the
methanol in it, the methanol in the process water, the product and water temperatures, the
methanol per kg of DME, and the node's steam, electricity, cooling-water and chilled-water use.
Each use is cited where it is made (`process/simulation.yaml`, `process/design-basis.yaml`,
`DESIGN.md` D-010, `benchmarks/oxygenates.yaml`). No table of the dataset is reproduced; the
values are restated in our own form, some converted to per-kg figures (the conversion is given
where it is used).

- Data: Tan, M.; Ibarra-Gonzalez, P.; Nikolic, I.; Ramirez Ramirez, A. (2024). *Data from:
  Understanding the Level of Integration in Existing Chemical Clusters: Case Study in the Port of
  Rotterdam* (Representative model of the Port of Rotterdam input data). 4TU.ResearchData.
  DOI [10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545](https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545).
- Paper: Tan, M. et al. (2024). Understanding the Level of Integration in Existing Chemical
  Clusters: Case Study in the Port of Rotterdam. *Circular Economy and Sustainability*. DOI
  [10.1007/s43615-024-00410-5](https://doi.org/10.1007/s43615-024-00410-5).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- Changes: values selected from the node data and the material links, converted to per-kg-of-DME
  figures; the model's values are Aspen Plus V12 results of the authors, not plant measurements.

The dataset is compatible with this library's data licence (CC BY 4.0). Library tracker:
ChemE-as-Code/process-library#1887.
