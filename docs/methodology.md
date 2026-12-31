# Atlas LCI methodology for review

**Methodology 1.1.0 · draft review dossier · screening level · unreviewed.**
Atlas claims no conformity with ISO or TfS. This snapshot describes
[4176947ac](https://github.com/ChemE-as-Code/process-library/tree/4176947ac2ad138f405740eafab492cffd3722f2).
The [system model](system-model.md) (#52) and [governance](governance.md)
(#50) await decisions. The [builder](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/scripts/build_lci.py)
records the methodology version. The appendix indexes review questions by clause.

## 1. Goal and scope

Engineers can screen process designs, LCA practitioners can investigate upstream
hotspots and PCF compilers can assess potential secondary inputs. Compare designs
only after matching product function, purity, pressure, location, year, boundary
and allocation. A kilogram of solution and a kilogram of active ingredient
provide different services. Check the [activity unit and product](lci.md)
against the study's functional unit before scaling demand.

The unit of review is a versioned database build. A linked plant inventory
alone establishes neither a site footprint nor equivalence for a public
comparison. Downstream use, disposal of the sold product and interpretation
for a specific decision remain with the study author.

## 2. System model and boundaries

Under the [draft model §§1, 3–4](system-model.md), start at the plant gate.
Trace purchased inputs upstream for a cradle-to-gate estimate. Keep treatment
without recovery with the producer. At material or energy recovery the next
user takes treatment and the producer receives no credit. Inspect
`system_model.excluded` for the actual exclusions. The separate substitution
build retains specified avoided burdens such as ASU metal recycling. Switching
to the open background retains cut-off.

For minor omissions both individual and combined masses must stay below 1%
of input mass excluding cooling water. Record amount, direction and rationale.
Retain environmentally important flows including N2O, fluorinated gases,
heavy metals and precious or critical metal catalysts. Strict checks flag
threshold and protected-flow violations. Review non-kg omissions manually
and test energy and impact significance even when the mass check passes.

## 3. Inventory

Use these evidence tiers for this review. They describe provenance independently
of design maturity. The [extension plan](open-coverage.md) and
[background sourcing order](background.md) distinguish estimates from sourced data.

- **0** — stoichiometric requirements plus estimated energy. Check yield,
  losses and missing separations against the proposed route.
- **1** — sourced inventory or statistical model. Check the underlying publication,
  period, geographic coverage and conversions, for example in [steam mixes](regionalisation.md).
- **2** — flowsheet. Follow the [export](lci.md) from balanced material and
  utility streams through the case, product and boundary in `lca/lca.yaml`.
  `cheme assess lca --write` generates an unallocated `lca/dataset.yaml`.
  Reconcile its operating basis to product rates, then inspect allocated
  exchanges, mappings and gaps in the build. See the [ammonia example](#sample).

[Estimate proxies](adr/0050-an-estimate-proxy-may-state-co-products-and-allocate.md)
represent simplified routes. Inspect co-products before assigning the route's
inputs to the proxy. A missing supplier is an unresolved inventory item.
Under [draft §§5–6](system-model.md), check site medium-voltage electricity
(high voltage for declared supplies above 24 kV), steam level and
[refrigeration temperature](adr/0049-cold-levels-link-the-closest-serving-refrigeration-utility.md).
Spread available construction inventories over lifetime output and disclose
exclusions. Account for replacements and catalyst or adsorbent make-up per unit,
then follow the [spent material route](adr/0054-wastes-link-by-their-route-to-treatment-or-recovery.md).

## 4. Multi-functionality

[ADR 0007](adr/0007-cut-off-system-model-and-allocation-hierarchy.md) and
[draft §2](system-model.md) give the decision order. Subdivide where possible.
For shared operations use physical causation, including exergy for separation
products in different states and [exported steam](adr/0056-exported-steam-by-exergy-and-outputs-that-are-not-products.md),
or lower heating value for fuels with energy content. Otherwise compare
prices per kg for outputs contributing at least 1% of product mass. Above
a highest-to-lowest ratio of five use economic shares, otherwise mass.
Do not infer a ratio from missing prices. For the special CO2 rule assign
zero upstream share before conditioning and inventory conditioning separately.

A documented sector prescription can override the hierarchy. Check
[choose_allocation](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/scripts/build_lci.py#L1214)
and [curated entries](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/lci/mappings.yaml)
before using a study split. Recombine allocated exchanges to check conservation.
Euro Chlor, PlasticsEurope and ISOPA are candidates in the draft. The
[sample](#sample) shows contained-mass shares for chlor-alkali, exergy for
the naphtha cracker and mass for MDI and TDI. Compare the latter with the
ISOPA elemental split described in their deviations. Do not infer formal
sector adoption from a matching method.

## 5. Markets and regionalisation

[Markets](markets.md) distinguish a technology from regional production
weighted by output or route statistics. Consumption adjusts production for
exports and imports and includes import freight. Check the justification
when production stands for consumption. Verify grade compatibility before
accepting an internal supplier. [Regionalisation](regionalisation.md)
propagates the installation location through supply chains, including grid,
gas and available heat mixes. Read the installation report for parent-region
and ultimately global fallbacks. Recalculate with an alternative supplier
where a fallback dominates.

## 6. Background data

Follow the [linking guide](background.md) and [ADR 0052](adr/0052-open-background-profile-as-a-build-variant.md).
The default profile targets ecoinvent 3.11 cut-off through mappings resolved
against the user's licensed installation. Atlas distributes references.
With `--background open` the builder resolves `open:` targets within the
package to products, markets, proxies or open activities. Inspect missing
targets and [input-output estimates](adr/0062-an-input-output-backstop-for-the-open-background.md)
before comparing profiles. Record profile, version and installation location
alongside any result.

## 7. Elementary flows and impact assessment

Check substance, CAS and compartment against the
[flow mapping](adr/0053-elementary-flows-by-compartment-and-cas-and-per-exchange.md).
The [open method](adr/0060-an-open-elementary-flow-list-and-method-for-the-open-background.md)
uses a FEDEFL crosswalk. For climate screening multiply linked inventory
amounts by matching IPCC AR6 GWP100 factors and sum in kg CO2 equivalent
per reference unit. Keep GWP20 separate. Investigate unmatched flows before
interpreting totals. [Background §5](background.md) tracks climate delivery
and deferred EF 3.1 rights and mapping work (#1790).

## 8. Biogenic carbon and land use

[Draft §6 and method comparison](system-model.md) describe zero weighting
of biogenic CO2 and separate non-fossil methane characterisation in the open
method. A zero contribution cannot establish a carbon balance. Request uptake,
release and carbon retained in product separately. Check occupation and land
transformation independently of climate factors. Open crops normally exclude
land-use change. Inspect the crop note and rerun its sensitivity. Complete
carbon and land reporting remain open for review (#1855, #1816).

## 9. Data quality and uncertainty

[Draft §6](system-model.md) describes exchange pedigree and lognormal
uncertainty and dataset TfS DQR, PEF-style indicators and primary data share
from `lca/manifest.json`. Check availability in the exported dataset before
using a score. The [builder's proxy adjustment](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/scripts/build_lci.py#L2893)
penalises technological correlation for estimated supplies. It recalculates
a reproducible unweighted DQR from technology, geography and time. Check
`proxy_penalty.recomputed` before assuming the aggregate includes the penalty.
Compare source dates to the draft five-year primary and
ten-year secondary windows. Inspect geography, technology and representativeness
separately. For interpretation rank contributors, vary uncertain yields,
energy and allocation, and report whether the ranking changes. Exchange
distributions alone cannot quantify model choice. Check coverage and
propagation under #1854, #1827 and #1791.

## 10. Review, versioning and release

[Draft governance §§1–4](governance.md) separates release, dataset and
method versions. Boundary or allocation changes warrant major revisions,
added coverage or revised estimates generally minor revisions and corrections
patches. Inspect the change report, draft metadata, exclusions and checksums
before owner release. Read the review record for the exact version, scope,
reviewer, date and findings. The proposed sequence distinguishes unreviewed,
internal plausibility checking, independent external assessment and panel
review. Major or minor dataset revisions need reviewer reconfirmation.
Track approval and review evidence under #50 and #1828.

## 11. Limitations

The draft steam rule has legacy energy exceptions including FCC. Sector
examples in the draft differ from the implemented choices in §4. Also,
[markets](markets.md) describes integrated sites as conditional while
[regionalisation](regionalisation.md) describes location-dependent sourcing.
A regional match cannot demonstrate on-site supply. Keep these distinctions
visible when scoping review. Exclusions, provisional duties and generic
backgrounds can change rankings. No sample establishes database-wide validity.

<a id="sample"></a>

## 12. Proposed review sample

For a person to confirm. Prioritise bulk routes by design scale and supply-chain role.
This is a purposive selection without a global sales ranking. At the snapshot above run
`scripts/build_lci.py --library . --out audit --version audit` with the validation
workflow's pinned core. Group `audit/lci/datapackage.json` by
`processes[].datasets[].allocation.rule`. The table covers every observed plant
rule. No standalone economic, mass, PCR or CO2-cutoff rule appeared there.
Mass occurs within deviations. Each ID links to DESIGN.md and each method
to the study for the sibling `lca/dataset.yaml`. NR means calculation
maturity unrecorded in [REFERENCE.md](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/REFERENCE.md).
All designs are concept except ASU (screening). Obtain evidence for the
ASSUMED inputs below, rerun balances and inventory and record calculation
maturity and independent findings before seeking promotion.

| Process | Selection | Tier / calculation | Export rule and study method | ASSUMED basis and proposed check |
|---|---|---|---|---|
| [urea-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/urea-1/DESIGN.md) | Bulk fertiliser | 2 / NR | [single-output](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/urea-1/lca/lca.yaml) | 2,000 t/d and 98.5% CO2 feed. Confirm feed analysis and condensate reuse boundary (D-011). |
| [ammonia-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/ammonia-1/DESIGN.md) | Bulk nitrogen feedstock | 2 / NR | [deviation, exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/ammonia-1/lca/lca.yaml) | 8,000 h/y. Obtain operating history and meter MP steam against gas consumption (D-021). |
| [methanol-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/methanol-1/DESIGN.md) | Bulk C1 intermediate | 2 / NR | [deviation, exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/methanol-1/lca/lca.yaml) | 50 kPa pressure-drop estimate and 25-year life. Reconcile compressor power, heat and gas shares and excluded construction. |
| [ethylene-naphtha-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/ethylene-naphtha-1/DESIGN.md) | Large cracker (3,000 kt/y feed, D-002) | 2 / NR | [physical-exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/ethylene-naphtha-1/lca/lca.yaml) | 0.05 mol% ethane in ethylene. Validate separation duty, steam export and sensitivity to the PlasticsEurope alternative. |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/chlor-alkali-1/DESIGN.md) | Electrolysis and wet products | 2 / NR | [deviation, shares](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/chlor-alkali-1/lca/lca.yaml) | 96.5% current efficiency. Meter DC use and verify dry H2 and NaOH assays before testing Euro Chlor applicability. |
| [mdi-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/mdi-1/DESIGN.md) | Two grades plus HCl | 2 / NR | [deviation, mass](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/mdi-1/lca/lca.yaml) | 700 kPa final cascade and 25-year life. Check phase and duty and recalculate D-012 with chlorine assigned to HCl. |
| [tdi-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/tdi-1/DESIGN.md) | Independent ISOPA comparison | 2 / NR | [deviation, mass](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/tdi-1/lca/lca.yaml) | Wash recoveries and duties Q1–Q23. Obtain solvent losses and test D-011 against elemental partition. |
| [asu-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/asu-1/DESIGN.md) | Cryogenic separation | 2 / balanced | [physical-exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/asu-1/lca/lca.yaml) | 94% oxygen recovery. Reconcile measured power to gas and liquid rates and isolate recycling credits. |
| [fcc-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/fcc-1/DESIGN.md) | Large refinery unit and steam exception | 2 / NR | [physical-energy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/fcc-1/lca/lca.yaml) | 250 t/h fresh feed and 25-year life. Check fuel yields and compare steam exergy to current energy share. |
| [nitromethane-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/nitromethane-1/DESIGN.md) | Fixed product slate | 2 / NR | [deviation, mass](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/nitromethane-1/lca/lca.yaml) | 440 K feed and 8,000 h/y. Verify vaporisation and source prices for all four nitroalkanes. |
| [waste-incineration-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/waste-incineration-1/DESIGN.md) | Treatment and useful energy | 2 / NR | [deviation, exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/waste-incineration-1/lca/lca.yaml) | 20 t/h and 30-year life. Check waste composition and meter net energy after internal use. |

## Appendix A. Compliance matrix for human verification

Use each row as a separate review question. Section numbers refer to this
page. **Partly** indicates relevant evidence with an outstanding check.
**Gap** indicates missing demonstration. No row is rated met. Issue links
identify proposed follow-up, with #1966 retaining unmatched items.

Clause locators use public contents for [ISO 14040:2006 + A1](https://webstore.ansi.org/preview-pages/BSI/preview_30379352.pdf),
[ISO 14044:2006 through A2](https://webstore.ansi.org/preview-pages/BSI/preview_30379355.pdf)
and [ISO 14067:2018](https://www.iso.org/standard/71206.html).
For **each ISO row marked †** the qualification is **clause to be verified by a person with the standard**.
Confirm amendments, applicability and individual obligations within each
clause before sign-off. The open evidence cannot establish exhaustive coverage.

[TfS PCF Guideline, English v3.0](https://www.tfs-initiative.com/pcf-guideline)
(accessed 2026-12-31) uses the [indexed chapter 5 contents](https://www.tfs-initiative.com/app/uploads/2024/12/TfS-PCF-Guidelines-2024.pdf#page=7).
Full PDF retrieval was unavailable. Check detailed conditions and reporting
fields against the original. The scope here is secondary inputs to a product
calculation. Study-level gaps remain visible for downstream users.

| Standard | Clause | Evidence or decision to check | § | Status | Follow-up |
|---|---|---|---|---|---|
| ISO 14040 † | 4.1 | Trace the life cycle beyond the gate | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14040 † | 4.1 | Explain the basis for normalising comparisons | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14040 † | 4.1 | Show revisions after interpretation | 9 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14040 † | 4.1 | Justify estimates with physical evidence | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14040 † | 4.1 | Examine environmental trade-offs beyond climate | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14040 † | 4.1 | Make assumptions accessible to reviewers | 10 | partly | [#50](https://github.com/ChemE-as-Code/process-library/issues/50) |
| ISO 14040 † | 4.4 | Identify linked unit processes | 5 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14040 † | 5.2 | Identify intended users | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14040 † | 5.2 | Bound permissible uses | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14040 † | 5.3 | Trace inventory compilation | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14040 † | 5.4 | Relate inventory to indicators | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14040 † | 5.5 | Document interpretation of a complete application | 9 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14040 † | 6 | Establish reporting responsibilities | 10 | partly | [#50](https://github.com/ChemE-as-Code/process-library/issues/50) |
| ISO 14040 † | 7 | Establish independent review scope | 10 | gap | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| ISO 14044 † | 4.2 | Explain the decision motivating a study | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.2 | Identify comparison and disclosure intent | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.2 | Specify service delivered | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.2 | Convert demand to reference quantities | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.2.3.3 | Define included upstream stages | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.2.3.3 | Check cumulative mass omissions | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.2.3.3 | Quantify energy omitted | 2 | gap | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.2.3.3 | Evaluate significance of trace releases | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.2 | Specify minimum evidence quality | 9 | partly | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| ISO 14044 † | 4.2 | Justify selected impact coverage | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.2 | Specify review arrangements | 10 | partly | [#50](https://github.com/ChemE-as-Code/process-library/issues/50) |
| ISO 14044 † | 4.3 | Record collection sources | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.3 | Validate mass balances | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.3 | Validate energy balances | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.3 | Scale exchanges to process output | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.3 | Reconcile supplier and consumer units | 5 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.3 | Reassess exclusions after inventory completion | 2 | gap | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4.2 | Assess feasible subdivision | 4 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4.2 | Evaluate system expansion separately | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4.2 | Demonstrate physical causation | 4 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4.2 | Support price-based partition | 4 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4 | Check partition totals | 4 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.3.4 | Quantify sensitivity to competing splits | 4 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.3.4 | Trace responsibility at recycling | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.4 | Define indicator and model | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.4 | Assign releases to impact categories | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.4 | Calculate characterised contributions | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.4 | Evaluate missing characterisation | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.5 | Identify dominant contributors | 9 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.5 | Test completeness | 9 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.5 | Demonstrate sensitivity of conclusions | 9 | gap | [#1791](https://github.com/ChemE-as-Code/process-library/issues/1791) |
| ISO 14044 † | 4.5 | Check consistency across scenarios | 11 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 4.5 | Relate recommendations to study limitations | 11 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 5.2 | Prepare a third-party study report | 10 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 5.3 | Supply evidence for public comparisons | 1 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14044 † | 6 | Record independent expert findings | 10 | gap | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| ISO 14044 † | 6 | Record panel responses | 10 | gap | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| ISO 14067 † | 5 | Explain partial life-cycle coverage | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14067 † | 5 | Test consistency of carbon accounting | 9 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14067 † | 6.2 | Confirm applicable product rules | 4 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14067 † | 6.3 | Define footprint purpose | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14067 † | 6.3 | Define declared quantity and grade | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14067 † | 6.3 | Delimit the partial footprint | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14067 † | 6.3 | Check temporal representativeness | 9 | partly | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| ISO 14067 † | 6.3 | Check geographic fit | 5 | partly | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| ISO 14067 † | 6.3 | Check technology match | 3 | partly | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| ISO 14067 † | 6.4 | Trace activity measurements | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14067 † | 6.4 | Justify co-product treatment | 4 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14067 † | 6.4 | Establish electricity supply basis | 6 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14067 † | 6.4 | Separate fossil releases | 8 | partly | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.4 | Separate biological removals | 8 | partly | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.4 | Reconcile stored product carbon | 8 | gap | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.4 | Quantify land occupation effects | 8 | gap | [#1816](https://github.com/ChemE-as-Code/process-library/issues/1816) |
| ISO 14067 † | 6.4 | Quantify conversion emissions | 8 | gap | [#1816](https://github.com/ChemE-as-Code/process-library/issues/1816) |
| ISO 14067 † | 6.4 | Account for timing of releases | 8 | gap | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.5 | Establish climate factors and horizon | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14067 † | 6.5.2 | Reconcile biogenic characterisation convention | 8 | partly | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.6 | Interpret uncertainty in the partial footprint | 9 | gap | [#1791](https://github.com/ChemE-as-Code/process-library/issues/1791) |
| ISO 14067 † | 7.2 | Provide disaggregated greenhouse gas totals | 8 | gap | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 7.3 | Complete a footprint study report | 10 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| ISO 14067 † | 8 | Document critical review | 10 | gap | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| TfS | 5.1.1 | Define secondary-data use | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| TfS | 5.1.2 | Verify gate boundary | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| TfS | 5.1.3 | Match declared product unit | 1 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| TfS | 5.2.1 | Trace the calculation sequence | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| TfS | 5.2.2 | Verify reporting period | 9 | partly | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| TfS | 5.2.3 | Compare exclusions with guideline criteria | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| TfS | 5.2.4 | Check precedence of sector guidance | 4 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| TfS | 5.2.5 | Classify estimated and observed inputs | 3 | partly | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| TfS | 5.2.6 | Establish factor provenance | 6 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| TfS | 5.2.6 | Verify factor coverage | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| TfS | 5.2.7 | Reproduce climate aggregation | 7 | partly | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| TfS | 5.2.8 | Confirm raw-material quantities | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| TfS | 5.2.8 | Verify purchased energy | 3 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| TfS | 5.2.8 | Check inbound freight | 5 | partly | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| TfS | 5.2.8 | Verify treatment routes | 2 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| TfS | 5.2.9 | Verify allocation hierarchy | 4 | partly | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| TfS | 5.2.9 | Resolve sector deviations | 4 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
| TfS | 5.2.10 | Check special carbon conventions | 8 | partly | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| TfS | 5.2.10 | Check crop-specific exclusions | 8 | gap | [#1816](https://github.com/ChemE-as-Code/process-library/issues/1816) |
| TfS | 5.2.11 | Validate dataset quality rating | 9 | partly | [#1827](https://github.com/ChemE-as-Code/process-library/issues/1827) |
| TfS | 5.2.11 | Validate primary contribution through suppliers | 9 | partly | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| TfS | 5.3.1 | Establish verification status | 10 | gap | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| TfS | 5.3.2 | Retain quality checks | 10 | partly | [#50](https://github.com/ChemE-as-Code/process-library/issues/50) |
| TfS | 5.3.3 | Map exchange fields to the reporting record | 10 | gap | [#1966](https://github.com/ChemE-as-Code/process-library/issues/1966) |
