# Design decisions

Acetic acid by liquid-phase acetaldehyde oxidation, candidate issue
ChemE-as-Code/process-library#1414. Concept level, built from the sourced concept draft of 2026-12-10.
One entry per decision. Numbers live in `process/*.yaml`; this file keeps the reasons. Built on
2026-12-10 with cheme-as-code 1.14.0; ported into the public library on 2026-12-16 with 1.17.0 (Ullmann
values re-checked against the article, see the source register).

## Source register

Facts are restated in our own words; no table, figure or text is copied.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, Acetic Acid, DOI 10.1002/14356007.a01_045.pub3 | Sec. 4.3 pp. 16-18, Fig. 7; Sec. 4.2 pp. 13-16, Fig. 6, Table 5 | full text of the sections read | route, conditions (60-80 C, 0.3-1.0 MPa), catalysts, by-product names, unit sequence, yield above 90 %, purity above 99 % |

## D-001 Route (2026-12-10)
Decision: acetaldehyde oxidation with air is the base case. Why: the article gives, for this
route only, an overall yield (above 90 %), reactor conditions (60-80 C, 0.3-1.0 MPa), purity of
the product (above 99 %) and the complete unit sequence (reactor, vent scrubber, aldehyde column,
methyl acetate column, finishing column with entrainer loop). The library has acetaldehyde-1 as
the feed source.
Not modelled: the liquid-phase oxidation of n-butane or light naphtha (Sec. 4.2; 150-200 C, up to
5.6 MPa for butane). The article gives no conversion, yield, air ratio or product distribution
for it, only a mechanism and the reaction-section layout: a balance would be an invention. It
needs the Huels and Celanese patents or an older Ullmann edition (open item I-01). Also not
modelled: methanol carbonylation (library acetic-acid-1), ethylene, ethane and other routes of
the article.

## D-002 Capacity (2026-12-10)
Decision: 50 kt/a acetic acid at 8000 h/a (6250 kg/h). ASSUMED: the article gives plant sizes
only for butane oxidation (75-250 kt/a, Table 5), none for the aldehyde route; 50 kt/a is a
chosen mid-size basis.

## D-003 Feed and boundary (2026-12-10)
Decision: pure acetaldehyde (ASSUMED, from outside the boundary; acetaldehyde-1 makes it), air,
scrub water in; acetic acid out, with the vent gas, methyl acetate cut, aqueous overhead and heavy
ends as the other boundary streams. The catalyst (Mn/Cu acetate, cobalt) and the finishing
column's azeotropic entrainer are make-up quantities that are not in the balance (cutoff; no
amounts in the article).

## D-004 Reaction model (2026-12-10)
Decision: four conversion reactions in R-101, all ASSUMED around the article's overall yield above
90 %: per-pass aldehyde conversion 0.95; of the converted aldehyde 92 % to acetic acid, 3.5 % to
formic acid + CO2 + water (lumped over-oxidation), 3 % to methyl acetate (lumped, atom-balanced
as 3 CH3CHO + 1/2 O2 -> 2 CH3COOCH3) and 1.5 % to ethylidene diacetate (heavy ends; crotonic and
succinic acid lumped into it). The article names these by-products and the peracid mechanism but
gives no amounts and no kinetics; the 92 % is a value inside "generally above 90 %".
Unconverted aldehyde is recycled (the aldehyde column). 0.92 is the REACTOR selectivity, not the overall
yield: the finishing column (D-007) discards about 2.5 % of the acid in the heavy ends and the aqueous
overhead (64 kg/h acetic acid in the overhead, 2.2 kmol/h in the heavy ends) and never recovers it, so
the model's overall molar yield is 89.7 % (104.08 kmol/h acid in the product from 116.06 kmol/h fresh
aldehyde), just below the article's 'above 90 %'. It is not retuned: the splits are all assumed, and a
higher acid recovery in D-007 would close the gap.

## D-005 Air rate and conditions (2026-12-10)
Decision: air is solved by a design specification (`oxygen`): 5 mol % oxygen in the scrubbed
vent. ASSUMED limit; the article only says air or oxygen-enriched air, and warns of explosive
peroxy species in uncatalysed operation. Reactor 343 K and 800 kPa(a): ASSUMED inside the
article's 60-80 C and 0.3-1.0 MPa. Compressor outlet 900 kPa(a) ASSUMED.
Fresh feed flow is solved by the design specification `rate` for 50 kt/a acetic acid in the
product; the aldehyde recycle S20 is a torn stream.

## D-006 Gas-liquid separation and scrubber (2026-12-10)
Decision: the reactor effluent splits in V-101 by an ASSUMED component split (gases fully to the
gas; 8 % of the aldehyde, 5 % of the methyl acetate, 1 % of the water, 0.5 % of formic and acetic
acid to the gas). The scrubber A-201 returns 99 % of the vent aldehyde and 98 % of the methyl
acetate to the liquid with 500 kg/h scrub water (ASSUMED). No vapour-liquid equilibrium was
calculated. The article's two-stage scrubbing (recirculated crude product to the reactor, then
water to the aldehyde column) is lumped into one water-wash step; the liquid goes to the
aldehyde column.

## D-007 Distillation (2026-12-10)
Decision: three columns with specified splits (`recovery:`), all ASSUMED:
aldehyde column 99.5 % of the aldehyde and 2 % of the methyl acetate overhead (recycle);
methyl acetate column 99 % of the methyl acetate overhead; finishing column: water overhead
(99.8 % of the water, 96.5 % of the formic acid, 1 % of the acetic acid), acid side draw (97.5 %
of the acetic acid, 3 % of the formic acid), heavies bottoms. Result: product 99.89 wt% acetic acid
with 0.09 wt% formic acid (the article states purity above 99 %). No stages, reflux or
entrainer chosen: the article shows the columns as figure items only.

## D-008 Energy and utilities (2026-12-10)
Decision: energy streams for the compressor, the reactor loop cooler and the three column
reboilers and condensers are declared to utility terminals (power, steam, cooling water) so
that the utility inventory is visible, but they carry no duty: the article gives none and the
concept has no property data. Steam level (MP, 1000 kPa(a)) and cooling water (25/35 C) are ASSUMED.
The article states that the reaction is strongly exothermic and the heat is removed by an external
loop cooler.

## D-009 A separate route entry, not a variant of acetic-acid-1 (2026-12-16)
Decision: keep this folder as its own entry. `acetic-acid-1` is the low-water iridium methanol
carbonylation (CO and methanol feed, methyl iodide promoter, light-ends/drying/heavy-ends
columns); this entry is the air oxidation of acetaldehyde (Mn/Cu acetate, aldehyde and
methyl acetate columns, azeotropic finishing). They share only the product and part of the
acid/water refining logic; feeds, reactor, catalyst, by-products and utilities differ, and
`coverage.yaml` already names acetic acid as a product with carbonylation as the covered route.
The reason is issue ChemE-as-Code/process-library#1414, which asks explicitly to keep the air-oxidation routes apart from carbonylation (the library's acetic-acid-1). The entry is
registered in `coverage.yaml` under the `acetic-acid` product as a second route (tier 2, with the note
that the butane/naphtha oxidation of the same issue stays open). It should not be merged into
acetic-acid-1 and it is not a duplicate.

Single-source caveat: the route, the conditions and the yield statement come from one encyclopedia
article (Ullmann's, Acetic Acid, DOI 10.1002/14356007.a01_045.pub3, Sec. 4.3) and no independent open
source was found (I-06). Every flow, conversion and split is ASSUMED around it. This entry is weaker than
its siblings that cite patents or open papers.

## D-010 Simulator: cheme process propagate, no DWSIM (2026-12-16)
Decision: the entry stays on `cheme process propagate` (specified conversions and splits, two
design specifications, one tear). DWSIM was not run. Why: the article gives no stream table, column
stages, reflux or entrainer, so a rigorous column model would only add invented specifications;
the acid-water-aldehyde-methyl acetate system with acetic acid association in the vapour needs a
property package with a dimerisation (association) correction that is not validated here (ADR 0113).
A DWSIM model is the next step once column designs and VLE data from patents are available (I-02).

## ASSUMED values (list)
1. Capacity 50 kt/a, 8000 h/a (D-002).
2. Feed purity: pure acetaldehyde, pure scrub water (D-003).
3. Per-pass conversion 0.95 (D-004).
4. Selectivities 0.92 / 0.035 / 0.03 / 0.015 (D-004).
5. Vent oxygen 5 mol % (D-005).
6. Reactor 343 K, 800 kPa(a), feed and air conditions, compressor outlet (D-005).
7. Gas-liquid split of V-101 (D-006).
8. Scrubber split and scrub water rate 500 kg/h (D-006).
9. Splits of the aldehyde, methyl acetate and finishing columns (D-007).
10. Steam level and cooling-water temperatures (D-008).

## Open items needing sources beyond the article
- I-01 Butane/naphtha liquid-phase oxidation: conversion, yield, product distribution, air ratio
  (Huels and Celanese patents, older Ullmann edition, BP naphtha references).
- I-02 Aldehyde-route flows, air ratio, catalyst dosing, by-product amounts and column designs
  (Hoechst and Celanese references); VLE/LLE of acid, water, aldehyde, methyl acetate and the
  entrainer.
- I-03 Heat of reaction and duties (property data for liquid-phase formation enthalpies).
- I-04 (closed 2026-12-16) Methyl acetate and ethylidene diacetate are in the chemicals registry
  (commit 1e0c3a51); all five material products are declared in `process.yaml` chemistry.outputs (a
  catalyst entry is still absent).
- I-07 No lca/lca.yaml (`lca: source: none`): `cheme assess lca --check` reports no scope. The vent CO2
  (179 kg/h), the heavy ends and the 64 kg/h of acid in the aqueous overhead are the first LCI flows
  to assign.
- I-05 The product specification of the article (Table 6) is garbled in the text extraction; the
  purity above 99 % is taken from the text of Sec. 4.3.
- I-06 An open (patent or paper) source for the aldehyde-route yield, conditions and by-products
  is still to be added next to the Ullmann citation (candidate: patents on liquid-phase
  acetaldehyde oxidation with Mn catalyst).
- Library link: coverage.yaml entry for acetic acid now lists this entry as a second route (D-009).
