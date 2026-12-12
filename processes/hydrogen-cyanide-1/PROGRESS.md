# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-12 | `lca/lca.yaml`, `lca/mappings.yaml`, `lca/` (regenerated), `process.yaml`, DESIGN.md D-012, SRC-8, open item 1 | the Pt/Rh gauze charge (a gap) replaced by the metal lost, 3 kg/a (3 % of the ASSUMED charge per campaign, US 6,096,173 A), linked in the Atlas build to the shared pt-rh-gauze proxy; the charge's weaving and refining a recorded cut-off; dataset 0.2.0 | library catalyst proxies |
| 2026-12-12 | `process/BFD.xml`, `process/PFD.xml`, DESIGN.md D-012 | sheets rebuilt with the CI core pin (0168cddc); consumer GWP restated against main at 82ffb72d (dl-methionine-1 0.975 -> 1.471) | CI's generator-version check; main moved (#1771, #1772, #1773) |
| 2026-12-12 | `lca/lca.yaml`, `lca/mappings.yaml`, `lca/` (regenerated), `process.yaml`, DESIGN.md D-012 | product:CHW stays a gap, now for the stated reason: its 2 C supply is below the 6 C range of the new shared chilled-water entry (library ADR 0048, #1771) | merged main after #1771 |
| 2026-12-12 | `lca/`, `DESIGN.md` D-012, D-013 | preliminary gate-to-gate LCI per kg of liquid HCN: shares 1/0 against the exported steam (deviation recorded), ammonia pinned to ammonia-1, the C-101 phosphate make-up and the H3PO4 stabiliser (0.1 wt%, dose order from PubChem) to phosphoric-acid-1 at their H3PO4 content; chilled water, Pt/Rh gauze, phosphate disposal and boiler NOx/CO as gaps; consumers dl-methionine-1 and methyl-methacrylate-1 linked | issue #1445: an HCN dataset for the two consumers |
| 2026-12-12 | `process/*.yaml`, `process/BFD.xml`, `process/PFD.xml`, `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `scripts/hcn_balance.py` | the HCN section of sodium-cyanide-1 with its basis unchanged, cut after C-202, basis 3.45 t/h of HCN; new product cooler E-203 (318 -> 283 K on chilled water); propagated, every block balanced; BFD and PFD built | a process of its own, since a case of sodium-cyanide-1 cannot change the product (D-001, D-002, D-007) |
| 2026-12-12 | folder | created from `templates/process`, `cheme init` and `cheme skills update` | issue #1445 |
