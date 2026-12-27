# Notice: third-party data used in isobutene-tba-1

This process uses individual values from an openly licensed dataset. No table, figure or file of
it is copied into this folder; each value is cited where it is used (`process/flowsheet.yaml`,
`process/design-basis.yaml`, `DESIGN.md`).

## Port of Rotterdam industrial cluster dataset

- **Work:** Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024). *Representative
  model of the Port of Rotterdam input data.* 4TU.ResearchData.
  DOI [10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545](https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545).
  The paper it underlies: DOI [10.1007/s43615-024-00410-5](https://doi.org/10.1007/s43615-024-00410-5).
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0),
  <https://creativecommons.org/licenses/by/4.0/>.
- **What is used:** single values of node M6 (MTBE and isobutene from tert-butanol): the isobutene
  product's flow (the order of the capacity, D-002), its pressure (the product state, D-002), its
  purity, the tert-butanol feed's composition and temperature, the node's steam and electricity
  per year (cross-checks only, D-012); and of node P1 (PO/TBA), the tert-butanol it sends to M6
  (context of the feed, D-003).
- **Changes:** the values are restated in our own words and units, and recalculated per tonne of
  isobutene equivalent where DESIGN.md compares them; the design itself does not take the node's
  configuration (it co-produces MTBE, which this plant does not).
- **Attribution as required by the licence:** "Tan et al. 2024, 4TU.ResearchData, DOI
  10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0", with the node and stream named at each
  value.
