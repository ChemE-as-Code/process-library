# Butyraldehydes from propylene

[Candidate #1291](https://github.com/ChemE-as-Code/process-library/issues/1291) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Use the existing [n-butyraldehyde-1 entry](https://github.com/ChemE-as-Code/process-library/tree/main/processes/n-butyraldehyde-1) for both isomers.**
The aqueous rhodium process makes both aldehydes in the same reactor.
Selling the branched fraction separately requires no second synthesis.
The outstanding question for merchant sales is how much finishing each cut needs.

## Products at the column outlet

- **n-Butyraldehyde (butanal)** leaves as bottoms with higher boilers. The
  [design, D-005 amendment](https://github.com/ChemE-as-Code/process-library/blob/main/processes/n-butyraldehyde-1/DESIGN.md)
  gives 98.7 wt% n-butanal in the integrated feed grade. This falls short of
  the 99.0 wt% minimum in [Eastman's dry butyraldehyde sales specification
  03986-7](https://salespec.eastman.com/supplemental/salespecs/71000216.pdf)
  (p. 1, n-butyraldehyde assay). That limit applies to this particular grade.
  A further column could take butanal overhead and reject heavies, as proposed
  in D-005. Recovery, residue disposal and compliance with all sales limits remain **OPEN**.
- **Isobutyraldehyde (2-methylpropanal)** leaves as the organic overhead
  co-product. [US 4684750 A](https://patents.google.com/patent/US4684750A/en)
  (example, first aldehyde distillation) reports 99.9 wt% isobutanal in that cut.
  [Eastman markets a dry grade](https://www.eastman.com/en/products/product-detail/71000217/isobutyraldehyde-dry).
  Whether the recovered cut meets its moisture and impurity limits is **OPEN**.

These assays describe mass fractions in separated liquids. Reactor selectivity
to the linear isomer would require the moles of n-butanal formed relative to
the total moles of both aldehydes formed before separation. Neither product
assay establishes that ratio.

## Gate-to-gate boundary

The [inventory](https://github.com/ChemE-as-Code/process-library/blob/main/processes/n-butyraldehyde-1/lca/lca.yaml)
and design decisions D-004, D-005 and D-009 place the boundary as follows.

- Purchase propylene and synthesis gas (CO and hydrogen) at the gate.
  Supply demineralised make-up water, electricity and cooling water service.
  Feed manufacture stays upstream. Rhodium and the water-soluble phosphine
  TPPTS circulate in the aqueous catalyst phase. Catalyst replacement rates
  and spent catalyst recovery remain **OPEN**.
- React propylene with CO and hydrogen, decant and return the catalyst
  solution, then strip dissolved propylene from the crude with incoming
  synthesis gas for return to the reactor. Compress and recycle cycle gas
  with a purge to limit inert accumulation. [US 4523036 A](https://patents.google.com/patent/US4523036A/en)
  (process description, stripping and gas circulation) supports this recovery
  scheme. Per-pass conversion, purge fraction and component splits are
  **ASSUMED** in the concept.
- Use reactor heat for the isomer column and stop at the cooled cuts,
  before the aldol and hydrogenation steps of the integrated alcohol process
  in US 4684750 A. Higher boilers remain in the normal product at this gate.
  The gas purge and column vent together leave as fuel co-product S22.
  The overhead decanter sends butanal-bearing water S16 to biological
  treatment outside the gate.

## Deployment and scope of evidence

The public section preview of [*Aqueous phase catalytic hydroformylation
reactions of alkenes*](https://www.sciencedirect.com/science/article/pii/S0920586114006038)
on commercial propylene and butene processing dates Ruhrchemie's commercial
aqueous Rh/TPPTS propylene operation at Oberhausen to 1984. This supports
historical deployment of the Ruhrchemie/Rhône-Poulenc route. The precise
separation train, inventory and sale of both cuts at that site remain **OPEN**.

[US 4148830 A](https://patents.google.com/patent/US4148830A/en) (description,
product vaporisation) documents a homogeneous rhodium alternative with
different catalyst retention. That variant lies outside the aqueous entry.
No distinct synthesis is needed to account for the two products identified here.

**OPEN** — [Kirk-Othmer](https://doi.org/10.1002/0471238961) identifies the
encyclopedia. The supplied title *Butyraldehydes* remains a bibliographic lead.
The chapter DOI, edition, section headings and any additional routes could
not be verified. No chapter data enter this assessment.
