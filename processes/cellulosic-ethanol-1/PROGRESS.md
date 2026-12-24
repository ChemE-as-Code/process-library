# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | `scripts/boiler_balance.py`, `process/flowsheet.yaml`, `lca/`, `benchmarks/bioethanol.yaml` (library), `tests/` | the steam cycle is solved on the modelled fuel and supplies the flowsheet: a flue-gas balance over the boiler (Q21 161.9 MW), extractions sized by the pretreatment injection and the reboilers, 32 950 kW generated, Q9 4423 kW exported (was the source's 12 797) and Q20 52 812 kW to the condenser; allocation now 97/3, benchmark and tests follow, and the script fails on insufficient steam or power | review: the 12 % extraction could not supply S5 and the declared export was not supported by the modelled fuel (D-012, L-7, I-1) |
| 2026-12-24 | `process.yaml`, `lca/`, library registries (`coverage.yaml`, `chemicals/`, `REFERENCE.md`, `lci/mappings.yaml`, issue forms) | registration of the entry: coverage row, the `corn-stover` slug, the reference table, the declared-zero components curated in `lci/mappings.yaml`, the allocation note in `lca/README.md`; the two internally raised utilities no longer claim an inventory key | the library builds (catalog, LCI) and their tests pass with the entry in |
| 2026-12-24 | `lca/`, `benchmarks/bioethanol.yaml` (library) | preliminary gate-to-gate LCI per kg of ethanol, energy allocation between the ethanol and the exported electricity, all CO2 biogenic; two KPIs (stover per kg of ethanol, exported electricity) | the entry's inventory and its benchmark against the source (issue #1477) |
| 2026-12-24 | `scripts/boiler_balance.py` | check script: the combustor fuel's heating value, the steam it raises and the power it makes, against the source's figures | to test the plant's own power balance instead of restating it (D-012, I-1) |
| 2026-12-24 | `process/`, `equipment/`, `process.yaml`, `DESIGN.md` | first concept model: 24 lumped components, 35 reactions, 8 blocks and 29 steps, three tears and one design specification; BFD and PFD generated; equipment list, design basis and decisions | the library's lignocellulosic bioethanol entry (issue #1477) |
