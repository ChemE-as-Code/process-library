# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2027-01-01 | process.yaml, lca/, DESIGN.md D-018 | Document Atlas links for CO2 feed and urea dust. | #308 distinguishes these links from core study gaps. |
| 2026-12-25 | scripts/energy_balance.py, DESIGN.md D-017 | Check utility stream membership, rates and per-kg exchanges against the regenerated LCI. | Refs #120. Distinguish the D-016 enthalpy residual from core carrier accounting. |
| 2026-12-24 | DESIGN.md D-016, scripts, BFD/PFD, equipment, basis and LCA | Split desorber LP, add condensate work and book HP and residual heat to CW. Pinned core b20bbccdba024e847b2f903ddc02fb7f1d056707 reports closed mass (+1.51 kg/h) and C/H/N/O. Enthalpy residual −1.35 kW. | Refs #120. O-4 still needs cooling locations and minor loads. No gate sign-off. |
| 2026-12-11 | DESIGN.md (source register ZEC, basis table, D-010 note, D-015), process.yaml (references, validation.notes), design-basis.yaml (MP steam, electric power notes) | electricity boundary stated: 96 kWh/t includes the electric CO2 compressor K-101 (82.3 kWh/t), 13.8 kWh/t without it (7.6 kWh/t without the prilling fan too); Zecca et al. 2025 (Energy & Fuels, CC BY 4.0) added as an open source for the 0.8 t/t MP steam and as the literature figure (20 kWh/t) that leaves the compressor drive out. No values changed | #120: literature comparisons mixed boundaries |
| 2026-11-19 | equipment list, DESIGN.md D-007/D-009/D-011/D-012/O-6, flowsheet.yaml, lca/, scripts/urea_balance.py (comment), REFERENCE.md | audit fixes: E-101/E-302/R-401 design temperature 250 C (over 221.8 C MP steam; E-101 was 215 C), MP steam "about 23 barg"; WATER terminal `by_product` (was `wastewater`) and its effluent exclusion dropped, LCA regenerated; carbon balance residual stated (0.002 %); scrubber liquor 45 wt% urea on an NH3-free basis (S52 43.5 wt%); O-6 narrowed to the urea grade and biuret; REFERENCE.md row says LCI dataset | library audit findings (medium 1, low 5) |
| 2026-11-01 | .gitignore, lca/dataset.yaml, lca/lca.yaml, DESIGN.md D-014 | LCI dataset committed and in the Atlas build, feed:CO2 and emission:UREA listed as gaps; supersedes D-013 | #308: an unmapped exchange is now a listed gap, not an error (ADR 0022, ADR 0026) |
| 2026-10-27 | DESIGN.md, lca/, process.yaml, design-basis.yaml, reactions.yaml | responses to review 2026-10-27-pfd-lci-review (below) | independent review, medium and low findings |
| 2026-10-27 | .gitignore, lca/dataset.yaml (untracked), DESIGN.md D-013 | LCI dataset no longer committed until lci/mappings.yaml maps its exchanges | PR #193 CI: `build_lci.py --strict` and two library tests refused 5 unmapped exchanges (8d94172) |
| 2026-10-27 | DESIGN.md, process.yaml, design-basis.yaml, equipment list | route/boundary memo, source register, basis table, decisions D-001..D-012, manifest (internal, concept, unreviewed), 18 PFD items | issue #120 concept scope |
| 2026-10-27 | lca/ | preliminary gate-to-gate LCI per kg prilled urea; every background declared missing with its target activity; balance closed | issue #120 LCI scope (D-011) |
| 2026-10-27 | process/, BFD, PFD | materials, reactions (conversion model), balanced flowsheet (5 blocks, 22 steps, 50 streams) from scripts/urea_balance.py and propagate; BFD/PFD built | issue #120 balanced PFD (D-005, D-006) |
| 2026-10-27 | all | scaffold from cheme init and the process manifest template | start of urea-1 |

## Responses to review 2026-10-27-pfd-lci-review

The review had no critical or high findings. All in commit 8d94172.

- **#1 (R-01, medium): closed.** D-010 no longer claims that the dehydration takes up E-102's
  surplus heat. It now gives the 24.2 MW left after the dehydration and the feed-preheat terms
  the script does not count (about 10 + 4 MW, ASSUMED). The remaining 10-24 MW is an open
  energy item under O-4, with its possible LCI effect. The script is unchanged.
- **#2 (R-02, medium): closed.** In `lca/lca.yaml`, the sources of feed:POWER and product:CW
  now say they are known underestimates (13 % and 25 % against BREF Tables 8.6/8.4) and what
  is missing. The CW source also names the R101/C401 heat not assigned. `inventory.csv` and
  `gaps.csv` were regenerated.
- **#3 (R-03, medium): closed.** D-004 and `design-basis.yaml` name the H2/O2 vent-gas
  hazard. New open input O-8 (H2 content, H2 removal, vent safeguards) for basic engineering
  and the HAZOP. O-1 points to it.
- **#4 (R-04, low): closed.** The fugitive NH3 cut-off now cites 0.27 g/kg NH3 and states its
  amount (about 2e-5 kg/kg, 0.002 % of the reference flow). The info
  `lca-cutoff-unchecked` remains: an emission exclusion has no amount field in the schema.
- **#5 (R-05, low): partly closed.** D-007 now says 1.6-1.8 times the BREF exhaust flow
  (6650 Nm3/t) and that the BREF capacity basis has not been checked. Still open under O-5:
  the S54 temperature against the assumed scrubber evaporation share needs the balance
  script to be re-run.
- **#6 (R-06, low): closed.** feed:CO2 is described as feed gas (98.5 mol%), and its
  `missing:` text explains the 0.86 % mass difference to the contained CO2.
- **#7 (R-07, low): closed.** Ullmann removed from the `sources` of UREA_SYN, with a comment
  saying it is added back after the O-3 audit.
- **#8 (R-08, low): closed.** `validation.notes` says that `cheme maturity` reaches no level,
  so `concept` is the schema's lowest value. It also mentions D-013 and the agent-only review.
