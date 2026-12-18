# Notice: openly licensed data used in this process

This process uses individual values of an openly licensed dataset. Its licence and attribution:

- **Dataset:** Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024).
  Representative model of the Port of Rotterdam input data. 4TU.ResearchData. DOI
  [10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545](https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545).
  Paper: Understanding the Level of Integration in Existing Chemical Clusters: Case Study in the
  Port of Rotterdam. Circular Economy and Sustainability (2024), DOI
  [10.1007/s43615-024-00410-5](https://doi.org/10.1007/s43615-024-00410-5).
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0),
  https://creativecommons.org/licenses/by/4.0/.
- **What is used:** individual values of node CL8 (Chlorine recovery): the rates, states and
  compositions of the residue streams WS-HE and WS-LE, the composition of the air stream FS-AIR-1,
  the annual operating basis of 8000 h, and (for comparison only, DESIGN.md D-002) the node's
  products, energy use and off-gas oxygen, its 50 % caustic soda import, its effluent with that
  effluent's NaCl and NaOCl fractions, its external tar feed FS-TAROT (rate and components) and its
  import of 20 % hydrochloric acid FS-DLHCL. Each value is cited where it is used as "Tan et al.
  2024, 4TU dataset DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node CL8, <stream or
  field>".
- **Changes:** the residue compositions are normalised to a sum of 1, the light-ends stream WS-LE
  after its water and CO2 (0.18 wt% in all) are left out; MECL is read as
  chloromethane (an assumption of this library); the node is not copied as a table: this design
  takes only the EDC/VCM residues, leaves out the node's external tar and dilute-acid import, and
  computes its own balance (DESIGN.md D-002). The dataset's authors have not reviewed this design.

The rest of this folder is the ChemE-as-Code process library's own work under CC BY 4.0 (data and
designs) and AGPL-3.0-or-later (scripts), see the repository's LICENSE files.
