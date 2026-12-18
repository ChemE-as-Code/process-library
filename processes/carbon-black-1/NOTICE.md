# Notice

The capacity basis and some stream values of this design (the feed oil, natural gas and their
temperatures, the product's carbon fraction, the boiler flue temperature, the steam level, as
cited value by value in `process/flowsheet.yaml`, `process/design-basis.yaml`,
`scripts/balance.py` and `DESIGN.md`) are taken from, or calculated from, the dataset

> M. Tan, P. Ibarra-Gonzalez, I. Nikolic, A. Ramirez Ramirez, "Representative model of the Port
> of Rotterdam input data", 4TU.ResearchData (2024),
> https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545

licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); the nodes used are CB1
(carbon black) and U8-PL (tail-gas boiler). The model is described in the paper
https://doi.org/10.1007/s43615-024-00410-5. Changes: single values were read from the dataset,
divided by an assumed 8000 h/a and used as design inputs; where the dataset does not close a
balance the design departs from it, and each departure is stated in `DESIGN.md` (D-014). The
dataset's node table is not reproduced, and none of its files are redistributed here.

All other values come from the open sources listed in `process.yaml` (`references:`), restated
in our own words with their source.
