# 0084. A family names only NACE classes its members are in; pulp, coal preparation, natural gas processing, LNG terminals and biodiesel get families of their own

- **Status:** Proposed, 2027-01-02
- **Deciders:** the owner, on the pull request
- **Scope:** `taxonomy/families.yaml`, `schemas/process.schema.json` (the family enum), the
  `families` of six processes, `coverage.yaml`, `benchmarks/`

## Context

Each family of `taxonomy/families.yaml` names ISIC Rev.4 and NACE Rev. 2 classes (ADR 0005), and
they reach further than labels. The catalog copies them into `catalog.json` `families`, the Atlas
maps a process's NACE classes to the Hotmaps industrial subsectors of its sites section
(ChemE-as-Code/website `apps/atlas/src/lib/hotmaps.ts`, ChemE-as-Code/website#183), and the LCI datapackage
takes the ISIC classes of a process's families when a dataset gives no classification of its own
(`scripts/lci_activities.py`). A family's classes apply to every member.

The real-library build of the Atlas showed two families reaching classes their members are not
in (ChemE-as-Code/website#187):

- kraft-pulp-1 and mechanical-pulp-1 were in `bio-based-chemicals` (20.14) as a placeholder,
  because no pulp family existed, so the Atlas listed them under Chemical industry. They are
  pulp mills, NACE 17.11.
- `fuels` (19.20, 20.14) held hard-coal-preparation-1, lng-terminal-1, natural-gas-processing-1
  and biodiesel-1, and put all four under Refineries and Chemical industry. None is a refinery,
  and only biodiesel is made by a chemical plant.

The options were one wider family per case (for example a fossil fuel supply family with 05.10,
06.20 and 52.x) or a family per activity. A wider family would give the coal washery the gas
classes and the terminal the mining ones: the Atlas would be unaffected, since none of those
classes maps to a Hotmaps subsector, but the LCI datapackage would publish wrong ISIC classes for
lng-terminal-1 and mechanical-pulp-1, which have no classification of their own.

## Decision

- **A product or sector family names only classes that every member's activity is in.** A
  process that fits no family gets a family of its own instead of the nearest one. Technology
  families (`cryogenic-separation`, `electrolysis`, `syngas`, ...) keep their rule from the
  taxonomy header (the classes of the products they mostly make).
- **Classes come from the explanatory notes** of NACE Rev. 2 (Eurostat 2008, KS-RA-07-015) and
  ISIC Rev.4 (UN 2008). The family's `note` says which notes decide, and the taxonomy header
  cites both publications.
- New families, each with its reason in its `note`:

  | family | group | ISIC | NACE | what the notes say |
  |---|---|---|---|---|
  | `pulp` | `pulp-and-paper` (new) | 1701 | 17.11 | mechanical, chemical or semi-chemical pulp, and de-inked pulp from waste paper |
  | `coal-preparation` | fuels-and-refining | 0510 | 05.10 | cleaning, sizing, grading of hard coal to improve quality |
  | `natural-gas-processing` | fuels-and-refining | 0620 | 06.20 | separation of liquid hydrocarbon fractions, gas desulphurisation |
  | `lng-terminals` | fuels-and-refining | 5210, 5222 | 52.10, 52.22 | storage tanks; harbour and pier terminal facilities |
  | `biodiesel` | bio-based | 2029 | 20.59 | other chemical products n.e.c., including chemically modified oils and fats |

- `fuels` is removed: it has no member left, and its classes fit none of the processes it held.
- Moves: kraft-pulp-1 and mechanical-pulp-1 `bio-based-chemicals` -> `pulp`;
  hard-coal-preparation-1 `fuels` -> `coal-preparation`; lng-terminal-1 `fuels` ->
  `lng-terminals`; natural-gas-processing-1 `fuels` -> `natural-gas-processing`; biodiesel-1
  `fuels, bio-based-chemicals` -> `biodiesel`. Each process's decision is in its `DESIGN.md`
  (kraft-pulp-1 D-015, lng-terminal-1 D-043, natural-gas-processing-1 D-018, biodiesel-1 D-015,
  mechanical-pulp-1 "Family"). hard-coal-preparation-1's `DESIGN.md` is not edited, because its
  brief acceptance record holds that file's hash (ADR 0082); its `process.yaml` says why.
- kraft-pulp-1 does not keep `bio-based-chemicals` for tall oil and turpentine: the primary
  product decides the class, and the design recovers neither (its D-001).
- `pulp` does not include 17.12 (paper and paperboard): neither mill has a paper machine. A paper
  process adds a paper family in the same group; an integrated mill lists both.
- `coverage.yaml` entries follow their processes, and `docs/coverage.md` is regenerated. The KPIs
  bound to the moved processes move unchanged to `benchmarks/pulp.yaml` and
  `benchmarks/biodiesel.yaml`, so no binding sits under a family the process does not list.

## Consequences

- In the Atlas, kraft-pulp-1 and mechanical-pulp-1 move from Chemical industry to Paper and
  printing (NACE 17), biodiesel-1 loses its Refineries match and keeps Chemical industry (20.59),
  and hard-coal-preparation-1, lng-terminal-1 and natural-gas-processing-1 get no sites section,
  because Hotmaps has no mining or transport subsector.
- The LCI datapackage classifies mechanical-pulp-1 as ISIC 1701 and lng-terminal-1 as 5210 and
  5222 where it gave 2011 and 1920 before. Datasets with their own classification are unchanged:
  natural-gas-processing-1's `lca/lca.yaml` says 0910, not the family's 0620, with no reason
  recorded; its D-018 records this as open.
- More families with one member each. That is the price of classes that hold for every member;
  a later process of the same activity joins the family instead of adding one.
- Other families may still reach classes some members are not in (for example
  epoxidized-soybean-oil-1, a chemically modified oil, 20.59, is in `bio-based-chemicals`,
  20.14). This decision does not audit them; each is fixed when found, the same way.
- The Atlas reads NACE Rev. 2, as Hotmaps does. NACE Rev. 2.1 (in force since 2025) changes some
  classes; the taxonomy stays on Rev. 2 until the Atlas's subsector table moves.

## Evidence

- ChemE-as-Code/website#187 (the finding), ChemE-as-Code/website#183 and
  ChemE-as-Code/website#184 (the sites section).
- Eurostat (2008) *NACE Rev. 2 - Statistical classification of economic activities in the
  European Community*, KS-RA-07-015, explanatory notes of 05.10, 06.20, 09.10, 17.11, 17.12,
  19.20, 20.14, 20.59, 52.10, 52.21 and 52.22,
  <https://ec.europa.eu/eurostat/documents/3859598/5902521/KS-RA-07-015-EN.PDF>.
- UN (2008) *International Standard Industrial Classification of All Economic Activities, Rev.4*,
  ST/ESA/STAT/SER.M/4/Rev.4, <https://unstats.un.org/unsd/publication/seriesM/seriesm_4rev4e.pdf>.
- `taxonomy/families.yaml`, `schemas/process.schema.json`, `tests/test_registry.py` (taxonomy and
  enum equal), `benchmarks/pulp.yaml`, `benchmarks/biodiesel.yaml`.
