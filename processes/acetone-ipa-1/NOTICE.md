# Notice: third-party data used in acetone-ipa-1

This process uses individual values from an openly licensed dataset, cited where each value is
used (`process/flowsheet.yaml` sources, `DESIGN.md` SRC-1 and the decisions, `benchmarks/oxygenates.yaml`).
No table, figure or file of the dataset is copied; the design, the balance and every text are
the library's own.

## Port of Rotterdam model, node P8 (acetone from isopropanol)

- **Dataset:** Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024).
  *Representative model of the Port of Rotterdam input data.* 4TU.ResearchData.
  DOI [10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545](https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545)
- **Related article:** DOI [10.1007/s43615-024-00410-5](https://doi.org/10.1007/s43615-024-00410-5)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0),
  <https://creativecommons.org/licenses/by/4.0/>
- **What is used:** single values of node P8 (the acetone plant of the model): its acetone,
  hydrogen, flue-gas and isopropanol-feed flows and compositions, its stack temperature (as a
  comparison only: the design's own stack is set by its coils, DESIGN.md D-007), and its LP
  steam (gross use and net of the LP steam it raises) and electricity use, as a cross-check of capacity, product purity and utilities and as
  benchmark reference points. The design deviates from the node where DESIGN.md says so.
- **Changes:** values converted to per-kg and per-hour units by us; nothing else taken.

The dataset's authors do not endorse this process design.
