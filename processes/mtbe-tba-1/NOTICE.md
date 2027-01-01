# Notice: third-party data used in mtbe-tba-1

This process compares itself with individual values from an openly licensed dataset. No table,
figure or file of it is copied into this folder.

## Port of Rotterdam industrial cluster dataset

- **Work:** Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024). *Representative
  model of the Port of Rotterdam input data.* 4TU.ResearchData.
  DOI [10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545](https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545).
  The paper it underlies: DOI [10.1007/s43615-024-00410-5](https://doi.org/10.1007/s43615-024-00410-5).
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0),
  <https://creativecommons.org/licenses/by/4.0/>.
- **What is used:** single values of node M6 (MTBE and isobutene from tert-butanol): its
  tert-butanol, methanol and MTBE flows, its MTBE purity, its net steam and its electricity. They
  are quoted in `DESIGN.md` D-009 as a comparison only. None enters the balance, the flowsheet or
  the LCI.
- **Changes:** the values are rounded and recalculated per tonne of MTBE, as restated in the
  library's `docs/discovery/1909-mtbe-from-tert-butanol.md`, from which they are taken here; the
  net steam is calculated from the UNRAVEL workbook of the same node (attributed in
  `benchmarks/comparisons/unravel/NOTICE.md`).
