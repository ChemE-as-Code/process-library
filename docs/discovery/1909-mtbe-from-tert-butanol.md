# MTBE from tert-butanol (PO/TBA chain)

[Issue #1909](https://github.com/ChemE-as-Code/process-library/issues/1909) ·
[Rotterdam tracker #1887](https://github.com/ChemE-as-Code/process-library/issues/1887) ·
[PO/TBA route #1520](https://github.com/ChemE-as-Code/process-library/issues/1520) · priority P1

**Accepted 2027-01-01, with the entry `mtbe-tba-1` at the proposed process ID and 150 kt/a**
(PR #3068), by the overnight agent session to which the owner delegated such decisions that
night, after an independent review of the entry; the owner may revert it. The entry stays
`concept`, `unreviewed`. #1909 asks for isobutene *and* MTBE
from tert-butanol. The isobutene half is the entry
[isobutene-tba-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isobutene-tba-1);
this brief covers the MTBE half, which that entry leaves open. It proposes two steps: isobutene
from `isobutene-tba-1`, then etherification with methanol in a plant of its own, now the unreviewed
concept entry `mtbe-tba-1`. No capacity or plant design is approved.

Letters in brackets refer to the source register at the end.

## Proposed basis

| Item | Proposal | Status |
| --- | --- | --- |
| Reference product | MTBE, quantities per tonne of contained MTBE | Sales specification open; node M6 makes 99.6 wt% [A] |
| Capacity | 150 kt/a, 18.75 t/h in 8000 h/a | ASSUMED: about what the 100 kt/a of `isobutene-tba-1` can feed (155 kt/a) |
| Isobutene feed | From `isobutene-tba-1`, no inert C4 | Library link |
| Methanol feed | From `methanol-1`, dry | Library link |
| Isobutene conversion | 99 % | [B], after the refining BREF's "over 99 %" [C, p. 73] |
| Selectivity to MTBE | 99.5 mol% | [B], citing a licensor data sheet that was not read here |
| Reactor | Two fixed beds of acidic resin in series, 45–90 °C, 14 bar(g) | [B] |
| Geography | Generic European site beside a PO/TBA plant | ASSUMED |

## Route comparison

| Configuration | Evidence | Decision |
| --- | --- | --- |
| Dehydration, then etherification of the isobutene | How the Botlek site is described [B]; one variant of [D] | **Reference.** The water leaves before the ether is made, and the first step exists in the library. |
| Direct, tert-butanol and methanol in one resin reactor | About 70 % conversion and 88 % selectivity to MTBE, calculated below from [E] | Alternative. One reactor, but water stays in the mixture and isobutene, tert-butanol and methanol must all be recovered. |
| Direct, in a reactive column | Laboratory column: 95 % conversion, 71 % selectivity [F] | Alternative. Too little isobutene goes to MTBE without a second step. |
| C4 raffinate and methanol | [mtbe-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mtbe-1) | Already in the library. A different feed, with inert C4 to wash and return. |

**Direct route, worked out from [E].** The patent's illustrative product at 100 °C and about 2 mol
of methanol per mole of tert-butanol holds, by weight, 34.5 % MTBE, 14.1 % tert-butanol, 3.0 %
isobutene, 27.6 % methanol and 14.0 % water. That is 0.391, 0.190 and 0.053 kmol of tert-butyl
groups per 100 kg, so 70 % of the tert-butanol has reacted and 88 % of that is MTBE. The methanol
and MTBE add up to 1.97 mol per mole of tert-butyl groups, which agrees with the stated feed. The
patent gives this as a typical composition, not as a numbered experiment. In [F], a batch reactor
with the same catalyst as the column reached 71 % conversion at 72 % selectivity.

**Which dehydration?** Three are described in open sources, and they are not the same process:

- fixed resin bed at 120 °C with the water distilled out: `isobutene-tba-1`;
- dissolved p-toluenesulfonic acid at 160 °C and about 14 bar, with isobutanol or 2-butanol to
  split off the water [G]. The patent's example gives 98 % isobutene yield on tert-butanol
  (calculated) and a vapour of 96.4 wt% isobutene. [B] describes Botlek with this patent, so it
  is an inference about the site, not plant data;
- vapour phase over alumina at 390 °C and 200 psig, in the integration example of [D].

The library's resin process therefore stands in for the site's step and does not model it.

## What the Rotterdam sources say, and where they disagree

Node M6 of the TU Delft model [A] makes both products from the tert-butanol of node P1. Its flows
close: 661.4 kt/a in and out.

| Node M6 | Value | Basis |
| --- | ---: | --- |
| Wet tert-butanol in | 503.6 kt/a (489.9 contained) | [A] |
| Methanol in | 152.3 kt/a | [A] |
| MTBE out | 400.0 kt/a (398.4 contained) | [A] |
| Isobutene out | 97.1 kt/a (96.9 contained) | [A] |
| Isobutene leaving as MTBE | 72 % | Calculated |
| tert-Butanol to the two products | 94.5 mol% | Calculated |
| Methanol to MTBE | 94.8 mol% | Calculated, with the 0.7 kt/a in the tert-butanol |
| MTBE lost in the stack gas | 7.5 kt/a | Calculated from [A] |
| Steam in, and net of the low-pressure export | 3.06 and 2.16 GJ per t of isobutene equivalent (1070.6 TJ/a of LP, MP and HP steam in, 312.5 TJ/a of LLP steam out) | Calculated from the UNRAVEL workbook of the node (Zenodo 10.5281/zenodo.14825922); corrected 2027-01-01 from 3.95 and 3.13, which the workbook does not reproduce |
| Electricity | 42.2 TJ/a, 11.7 GWh/a | [A] |

The site report [B] lists the same capacities, 400 kt/a of MTBE and ETBE together and 100 kt/a of
isobutene, but a different supply:

| | Node M6 [A] | Site report [B] |
| --- | --- | --- |
| Isobutene made from tert-butanol | 350 kt/a, as product and in the MTBE | 100 kt/a capacity |
| tert-Butanol dehydrated | 490 kt/a | about 140 kt/a, an estimate |
| Isobutene needed for the ethers | all from tert-butanol | about 260 kt/a, the balance expected from outside suppliers |
| tert-Butanol sold as gasoline grade | not part of M6 | 589 kt/a capacity |

This changes the inventory, not just a number. If [B] is right, only part of the site's MTBE
belongs to the PO/TBA chain, and the rest carries the burden of bought isobutene. [B] says that
its split is an expectation. The site's real supply is **open**; a future entry should describe the
chain, not claim to describe the site.

## Balance per tonne of contained MTBE

- Dehydration: (CH₃)₃COH ⇌ C₄H₈ + H₂O
- Etherification: C₄H₈ + CH₃OH ⇌ (CH₃)₃COCH₃

Molar masses: tert-butanol 74.122, isobutene 56.106, methanol 32.042, MTBE 88.148 kg/kmol. One
tonne of MTBE is 11.345 kmol, so it holds 636.5 kg of isobutene and 363.5 kg of methanol.

1. Isobutene reacted: 636.5 / 0.995 = 639.7 kg. Isobutene fed: 639.7 / 0.99 = 646.2 kg.
2. The 3.2 kg that react to something else are booked as diisobutene (ASSUMED).
3. The 6.5 kg of unconverted isobutene are booked as a purge (ASSUMED). With no inert C4 in the
   feed most of it could be recycled.
4. Dry tert-butanol: 646.2 × 1.3237 = 855.4 kg, with the wastewater and C8 purge of
   `isobutene-tba-1` per kg of isobutene (0.3215 and 0.0023 kg).
5. Methanol recovery is ASSUMED complete. Node M6 loses 5 %.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| tert-Butanol, dry | 855.4 | MTBE | 1000.0 |
| Methanol | 363.5 | Diisobutene | 3.2 |
| | | Unconverted isobutene | 6.5 |
| | | C8 purge of the dehydration | 1.5 |
| | | Wastewater of the dehydration | 207.7 |
| **Total** | **1218.9** | **Total** | **1218.9** |

The tert-butanol is 1.7 % above the stoichiometric 840.9 kg. As a check, [D] plans 440 kt/a of
tert-butanol, 330 kt/a of isobutene and 185 kt/a of methanol for about 500 kt/a of MTBE, or 880
and 370 kg/t. The wash-water loop, product impurities and vents are left out.

## Utilities

| Step | Steam, GJ/t MTBE | Source |
| --- | ---: | --- |
| Dehydration | 4.7 | 7.32 GJ/t isobutene of `isobutene-tba-1` × 0.646; no heat integration |
| Etherification | 2.9–5.7 | [B], converted from the 1–2 t of steam per tonne in [C, p. 190] |
| Sum | 7.6–10.4 | Calculated |
| Node M6, net, all of it charged to the MTBE | 1.90 | Calculated from the node's UNRAVEL workbook (758 TJ/a net over 400.0 kt/a); corrected 2027-01-01 from 2.75 |

- The sum is an upper estimate. The BREF range is for units on C4 streams with inert C4 to
  distil, which this feed does not have. `isobutene-tba-1` has no heat integration, and node M6
  does.
- The first term could also be too low. The dehydration entry's conversion per pass is probably
  optimistic; at 22 % instead of 26.8 % its steam rises to 8.66 GJ/t isobutene, or 5.6 GJ/t MTBE
  (DESIGN.md D-013 of the entry).
- [B] uses 14.21 GJ of steam per tonne of isobutene, from a study of another catalyst. The
  open values for this one step therefore spread by a factor of two. Resolve that before any
  footprint is quoted.
- Etherification releases about 0.42 GJ/t MTBE, at the 37.3 kJ/mol of [B].
- Electricity: 12–20 kWh/t [C, p. 190]. Node M6 uses 29 kWh/t MTBE, isobutene included.

## Boundary and dependencies

**Inside a future entry:** isobutene and methanol feed pumps, two resin beds with cooling, MTBE
column, methanol wash or azeotrope handling, methanol column and recycle, product cooling.

**Outside:** tert-butanol dehydration (linked), methanol production, propylene oxide, gasoline
blending, wastewater treatment, steam and power supply.

- **A separate entry, not a second product of `isobutene-tba-1`.** The two steps share only the
  isobutene stream, and a joint entry would need an allocation that the split avoids.
- **Purity.** Etherification does not need 99.997 wt% isobutene. Taking the decanter's organic
  phase would skip the drying column, but that saves only 0.35 of 25.4 MW of steam. The recovery
  column's 12.9 MW stays, because it removes the water of reaction.
- **Water** left in the isobutene forms tert-butanol again over the resin, so it ends up in the
  product or the recycle.
- **Azeotrope.** Atmospheric distillation of a mixture took 14 wt% methanol overhead with the MTBE
  [F]. Excess methanol therefore leaves with the ether and has to be washed out. `mtbe-1` washes
  it out of a C4 overhead, so its splits do not carry over.
- **Upstream allocation.** With the PO/TBA route (#1520), tert-butanol is a co-product of propylene
  oxide. `isobutene-tba-1` links today to `tert-butanol-1`, made from isobutene. MTBE from it goes
  in a circle: isobutene to tert-butanol to isobutene. **This chain has a sensible footprint only
  with PO/TBA tert-butanol.** Since 2027-01-01 the library has that route as a concept entry,
  [propylene-oxide-tba-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-oxide-tba-1);
  no consumer is linked to it yet.
- **Peroxides.** Node P1's tert-butanol holds 0.2 wt% tert-butyl hydroperoxide [A]. [E] decomposes
  peroxides at 100–200 °C ahead of the resin. `tert-butanol-1` contains none, so the step appears
  only with a PO/TBA feed.

## Gaps and next deliverable

The next bounded deliverable was a **Tier 2 concept entry for the etherification of
`isobutene-tba-1`'s isobutene**, compared with node M6's yields. Since 2027-01-01 the library has
it, unreviewed:
[mtbe-tba-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mtbe-tba-1).
It was made for the tracker #1887 before this brief was accepted. It differs from the brief in
two points:

- a recycle replaces the 99 % conversion, which is above the equilibrium it calculates for one pass;
- a column at 7 bar returns the methanol to the reactor, with no wash.

Still open (the entry has calculated answers, not sourced ones, for the column splits, the duties
and the azeotrope):

- how the Botlek ethers are supplied with isobutene, and which dehydration the site runs;
- column splits and duties for a feed without inert C4;
- the methanol excess, and whether a wash or a pressure change breaks the azeotrope;
- equilibrium data for the direct route, to say whether it beats two steps on energy;
- a measured steam figure for either step;
- the product specification, with its limits on tert-butanol, methanol and water;
- a sourced view of MTBE against ETBE at the site, which share one capacity figure in [B].

A person decides on acceptance and the project fields. No automatic progression to 3D.

## Source register

Facts and own calculations only. No text, table or figure is reproduced, and no patent clearance
is implied.

- **A** — Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024). *Representative
  model of the Port of Rotterdam input data.* 4TU.ResearchData,
  [doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545](https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Read: node M6 in the material,
  steam, electricity and node files. Changes: single values, rounded, restated per tonne and as
  yields. It is an Aspen Plus model, not plant data. Paper:
  [doi:10.1007/s43615-024-00410-5](https://doi.org/10.1007/s43615-024-00410-5). Attribution for
  the entry is in its
  [NOTICE.md](https://github.com/ChemE-as-Code/process-library/blob/main/processes/isobutene-tba-1/NOTICE.md).
- **B** — Yong, C., Keys, A. (2021).
  [Decarbonisation options for large volume organic chemicals production, LyondellBasell Rotterdam](https://publications.tno.nl/publication/34638347/XNBvJD/yong-2021-decarbonisation.pdf).
  PBL and TNO, MIDDEN project. Read: Table 4, Sections 2.2.1.4 and 2.2.1.5 (pp. 29–32) and
  Table 17 (p. 35). Free to read, reuse licence not checked, facts only.
- **C** — European Commission, JRC,
  [Best Available Techniques Reference Document for the Refining of Mineral Oil and Gas](https://publications.jrc.ec.europa.eu/repository/handle/JRC94879)
  (2015), Sections 2.11 and 3.11, printed pp. 73–74 and 190. Read in the
  [INERIS copy](https://aida.ineris.fr/sites/default/files/documents-bref/REF_BREF_2015.pdf).
- **D** — ARCO Chemical Technology,
  [EP 0 671 394 A1](https://patents.google.com/patent/EP0671394A1/en) (1995), propylene oxide
  integrated with an MTBE unit: description and example. Planned capacities, not plant results. It
  allows dehydration first or the direct reaction.
- **E** — [US 5 243 091 A](https://patents.google.com/patent/US5243091A/en) (1993), manufacture and
  recovery of MTBE from tert-butanol and methanol: feed pretreatment, reaction conditions and the
  illustrative etherification product.
- **F** — [US 4 918 244 A](https://patents.google.com/patent/US4918244A/en) (1990), MTBE from
  tert-butanol and methanol in a column with a catalyst bed: comparison with a batch reactor, and
  the distillation of an MTBE mixture.
- **G** — ARCO Chemical Technology,
  [EP 0 712 824 A1](https://patents.google.com/patent/EP0712824A1/en) (1996), liquid-phase
  dehydration of tert-butanol: description and example.
