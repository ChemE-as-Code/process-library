# Sodium hypophosphite (design brief)

> **AI-generated research output, not engineering advice.** This brief was produced by an AI coding
> agent (Claude Code) under human direction from open sources only (patents and one public agency
> page) and is checked by
> automated tools; it has had no independent human review. It is not approved for construction,
> operation, procurement or safety decisions and comes with no warranty. Check the design maturity
> and review status in `process.yaml` before relying on any number.

**This folder is a design brief, not a plant design.** It is the deliverable of library issue
[#1458](https://github.com/ChemE-as-Code/process-library/issues/1458): pick the production route
and the process boundary the library should model for sodium hypophosphite, with the phosphine
co-product, and say what is still missing. There is no flowsheet, no P&ID, no balance model, no
equipment list and no LCI dataset, so this folder has no `plant.yaml`, `process/` or `lca/`.

**Route selected** (`DESIGN.md` D-001): batch alkaline disproportionation of molten white
phosphorus in a stirred slurry of caustic soda and hydrated lime at 95-100 C and atmospheric
pressure; calcium phosphite filtered off, the dissolved calcium precipitated with sodium
bicarbonate and soda ash, the solution concentrated by evaporation; phosphine and hydrogen burnt in
an off-gas incinerator with a scrubber. Recipe and phosphorus split from US 4,552,737 A, Example 1.

**Boundary** (D-003): white phosphorus, caustic soda, hydrated lime, soda ash, sodium bicarbonate
and water at the battery limit → a purified sodium hypophosphite solution of 47.9 wt% monohydrate,
the form `polyacrylic-acid-1` buys. Crystallisation to the solid monohydrate, the phosphorus
furnace (#1167) and phosphine as a saleable product stay outside.

Hand balance (`scripts/p_balance.py`, D-006), per kg of NaH2PO2·H2O contained in the product
solution:

| | per kg of NaH2PO2·H2O |
|---|---|
| white phosphorus | 0.472 kg (stoichiometric minimum 0.292 kg) |
| caustic soda, 100 % basis | 0.370 kg |
| hydrated lime, 100 % basis | 0.403 kg (45 % of it excess, leaves with the cake, ASSUMED) |
| soda ash | 9.6 g |
| water in, including the water of the caustic and the slurry | 2.74 kg |
| product solution, 47.9 wt% monohydrate | 2.09 kg |
| filter cake (calcium phosphite, excess lime, calcium carbonate) | 0.617 kg |
| phosphine to the incinerator | 98.6 g (284 g as H₃PO₄ if burnt and scrubbed) |
| hydrogen with it | 9.5 g |
| water evaporated | 1.19 kg |

Of the phosphorus charged, 61.9 % leaves in the product, 19.0 % in the cake and 19.0 % as
phosphine. Reproduce the table with `cheme run scripts/p_balance.py` from this folder.

**Not covered.** Any utility figure, the reagent use of the calcium-removal step, the treatment of
the cake, crystallisation and drying, phosphine recovery or its acid-disproportionation route, and
every cost or emission. The open items are listed at the end of `DESIGN.md`.

**Hazards (named, not assessed).** White phosphorus ignites in air by itself. Phosphine is very toxic
and may also ignite spontaneously on contact with air (NIOSH Pocket Guide, `DESIGN.md` D-008), and the
hydrogen it leaves with is flammable. No HAZOP, no safety screen: that is part of the next step.

`DESIGN.md` holds the source table with read status, the route comparison, the defined brief, the
balance and the open items.
