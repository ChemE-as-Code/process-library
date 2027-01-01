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

The [library tiers](coverage.md#tiers) describe the inventory basis.
The coverage register distinguishes the planned entry tier (`tier`) from
the tier each process reaches (`covered_by`).
Design maturity, calculation maturity and review status are separate.

- **Tier 0** uses stoichiometry and Hischier et al. (2005) screening defaults.
- **Tier 1** uses sourced conceptual data such as BREF ranges or published balances.
- **Tier 2** uses a ChemE-as-Code flowsheet design. The [export](lci.md)
  reads the case, product and boundary from `lca/lca.yaml`.
  `cheme assess lca --write` generates an unallocated `lca/dataset.yaml`.
  The builder applies allocation and supplier mappings and reports gaps.

[Estimate proxies](adr/0050-an-estimate-proxy-may-state-co-products-and-allocate.md)
can declare co-products. A missing supplier remains an unresolved inventory item.
The [draft model §§5–6](system-model.md) specifies site medium-voltage electricity
(high voltage for declared supplies above 24 kV), steam level and
[refrigeration temperature](adr/0049-cold-levels-link-the-closest-serving-refrigeration-utility.md).
The draft spreads construction over lifetime output and accounts for replacements,
catalyst and adsorbent make-up and [spent material routes](adr/0054-wastes-link-by-their-route-to-treatment-or-recovery.md).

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
exports and imports and includes import freight. Where consumption data are absent, production serves
as a proxy. [Regionalisation §§1–3](regionalisation.md) applies the site
location to grid electricity and natural gas in both variants. Steam and heat
follow the site only with `--background open`. The default build keeps steam
at `RER` and furnace heat at its fixed location. The installation report
records regional and global fallbacks.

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
transformation independently of climate factors. The open crops of
`lci/open/crops.yaml` include direct land-use change over 20 years as rows
marked `LUC` (ADR 0075): report that component separately. Open activities
named "excluding land-use change" need the sensitivity of their note. Complete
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

Only the open variant regionalises steam and heat by site. The default
build keeps `RER` steam even when the plant is elsewhere
([regionalisation §§1–3](regionalisation.md)). Separately, FCC still allocates
exported steam by energy. Sector examples in the draft differ from the
implemented choices in §4. A regional market match does not establish
on-site supply. Exclusions, provisional duties and generic
backgrounds can change rankings. No sample establishes database-wide validity.

<a id="sample"></a>

## 12. Proposed review sample

The proposed sample prioritises design scale and supply-chain role.
It uses no global sales ranking. At the pinned snapshot,
`scripts/build_lci.py --library . --out audit --version audit` produced
`audit/lci/datapackage.json`. The sample groups plants by
`processes[].datasets[].allocation.rule`. The table covers every observed plant
rule. No standalone economic, mass, PCR or CO2-cutoff rule appeared there.
Mass occurs within deviations. Each ID links to DESIGN.md and each method
to the study for the sibling `lca/dataset.yaml`. NR means calculation
maturity unrecorded in [REFERENCE.md](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/REFERENCE.md).
All designs are concept except ASU (screening). The final column pairs each
assumption with a proposed independent check.

| Process | Selection | Tier / calculation | Export rule and study method | ASSUMED basis and proposed check |
|---|---|---|---|---|
| [urea-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/urea-1/DESIGN.md) | Bulk fertiliser | 2 / NR | [single-output](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/urea-1/lca/lca.yaml) | 2,000 t/d and 98.5 mol% CO2 feed. Confirm feed analysis and condensate reuse boundary (D-011). |
| [ammonia-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/ammonia-1/DESIGN.md) | Bulk nitrogen feedstock | 2 / NR | [deviation, exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/ammonia-1/lca/lca.yaml) | 8,000 h/y. Obtain operating history and meter MP steam against gas consumption (D-021). |
| [methanol-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/methanol-1/DESIGN.md) | Bulk C1 intermediate | 2 / NR | [deviation, exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/methanol-1/lca/lca.yaml) | 50 kPa pressure drop per exchanger side and 25-year life. Reconcile compressor power, heat and gas shares and excluded construction. |
| [ethylene-naphtha-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/ethylene-naphtha-1/DESIGN.md) | Large cracker (3,000 kt/y feed, D-002) | 2 / NR | [physical-exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/ethylene-naphtha-1/lca/lca.yaml) | 0.05 mol% ethane in ethylene. Validate separation duty, steam export and sensitivity to the PlasticsEurope alternative. |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/chlor-alkali-1/DESIGN.md) | Electrolysis and wet products | 2 / NR | [deviation, shares](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/chlor-alkali-1/lca/lca.yaml) | 96.5% current efficiency. Meter DC use and verify dry H2 and NaOH assays before testing Euro Chlor applicability. |
| [mdi-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/mdi-1/DESIGN.md) | Two grades plus HCl | 2 / NR | [deviation, mass](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/mdi-1/lca/lca.yaml) | 700 kPa(a) final cascade and 25-year life. Check phase and duty and recalculate D-012 with chlorine assigned to HCl. |
| [tdi-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/tdi-1/DESIGN.md) | Independent ISOPA comparison | 2 / NR | [deviation, mass](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/tdi-1/lca/lca.yaml) | Wash recoveries and duties Q1–Q23. Obtain solvent losses and test D-011 against elemental partition. |
| [asu-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/asu-1/DESIGN.md) | Cryogenic separation | 2 / balanced | [physical-exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/asu-1/lca/lca.yaml) | Approximately 83% oxygen recovery (ASSUMED, D-066 and §3). The 94% seed is historical. The proposed review compares measured power with gas and liquid rates and isolates recycling credits. |
| [fcc-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/fcc-1/DESIGN.md) | Large refinery unit and steam exception | 2 / NR | [physical-energy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/fcc-1/lca/lca.yaml) | 250 t/h fresh feed and 25-year life. Check fuel yields and compare steam exergy to current energy share. |
| [nitromethane-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/nitromethane-1/DESIGN.md) | Fixed product slate | 2 / NR | [deviation, mass](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/nitromethane-1/lca/lca.yaml) | 440 K feed and 8,000 h/y. Verify vaporisation and source prices for all four nitroalkanes. |
| [waste-incineration-1](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/waste-incineration-1/DESIGN.md) | Treatment and useful energy | 2 / NR | [deviation, exergy](https://github.com/ChemE-as-Code/process-library/blob/4176947ac2ad138f405740eafab492cffd3722f2/processes/waste-incineration-1/lca/lca.yaml) | 20 t/h and 30-year life. Check waste composition and meter net energy after internal use. |

## Appendix A. Compliance matrix for human verification

Each row covers one review question. Section numbers refer to this
page. **Partly** indicates relevant evidence with an outstanding check.
**Gap** indicates missing demonstration. No row is rated met. Issue links
identify proposed follow-up. For rows marked **no issue yet**, the text
after the dash is a proposed issue title for a person to open. Process file
names refer to the examples linked in [§12](#sample).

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

| Standard | Clause | Evidence or decision to check | § | Status | Evidence and missing demonstration | Follow-up |
|---|---|---|---|---|---|---|
| ISO 14040 † | 4.1 | Trace the life cycle beyond the gate | 2 | partly | system-model.md defines cut-off. Missing use and end-of-life inventories. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14040 † | 4.1 | Explain the basis for normalising comparisons | 1 | partly | §1 distinguishes solution from active mass. Missing equivalent service calculation. | no issue yet — Explain the basis for normalising comparisons |
| ISO 14040 † | 4.1 | Show revisions after interpretation | 9 | partly | §9 describes sensitivity analysis. Missing resulting revision log. | no issue yet — Show revisions after interpretation |
| ISO 14040 † | 4.1 | Justify estimates with physical evidence | 3 | partly | asu-1 DESIGN.md D-066 reports simulated recovery. Missing plant measurements. | no issue yet — Justify estimates with physical evidence |
| ISO 14040 † | 4.1 | Examine environmental trade-offs beyond climate | 7 | partly | background.md §5 documents climate coverage. Missing multi-category assessment. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14040 † | 4.1 | Make assumptions accessible to reviewers | 10 | partly | DESIGN.md records assumptions. Missing complete versioned review package. | [#50](https://github.com/ChemE-as-Code/process-library/issues/50) |
| ISO 14040 † | 4.4 | Identify linked unit processes | 5 | partly | markets.md describes supplier links. Missing resolved study network. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14040 † | 5.2 | Identify intended users | 1 | partly | §1 names practitioner groups. Missing study recipients. | no issue yet — Identify intended users |
| ISO 14040 † | 5.2 | Bound permissible uses | 1 | partly | §1 limits screening claims. Missing study-specific use restrictions. | no issue yet — Bound permissible uses |
| ISO 14040 † | 5.3 | Trace inventory compilation | 3 | partly | lci.md describes export. Missing end-to-end study audit trail. | no issue yet — Trace inventory compilation |
| ISO 14040 † | 5.4 | Relate inventory to indicators | 7 | partly | ADR 0060 describes climate factors. Missing full indicator mapping. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14040 † | 5.5 | Document interpretation of a complete application | 9 | gap | — | no issue yet — Publish a worked interpretation of a cradle-to-gate study |
| ISO 14040 † | 6 | Establish reporting responsibilities | 10 | partly | governance.md proposes release roles. Missing named study reporter. | [#50](https://github.com/ChemE-as-Code/process-library/issues/50) |
| ISO 14040 † | 7 | Establish independent review scope | 10 | gap | — | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| ISO 14044 † | 4.2 | Explain the decision motivating a study | 1 | partly | §1 lists screening uses. Missing specific decision. | no issue yet — Explain the decision motivating a study |
| ISO 14044 † | 4.2 | Identify comparison and disclosure intent | 1 | partly | §1 warns about public comparisons. Missing disclosure plan. | no issue yet — Identify comparison and disclosure intent |
| ISO 14044 † | 4.2 | Specify service delivered | 1 | partly | lci.md identifies product units. Missing quantified service. | no issue yet — Specify service delivered |
| ISO 14044 † | 4.2 | Convert demand to reference quantities | 1 | partly | §1 identifies grade differences. Missing demand conversion. | no issue yet — Convert demand to reference quantities |
| ISO 14044 † | 4.2.3.3 | Define included upstream stages | 2 | partly | system-model.md defines upstream cut-off. Missing stage list for a linked build. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.2.3.3 | Check cumulative mass omissions | 2 | partly | system-model.md sets a combined mass limit. Missing study-wide omission total. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.2.3.3 | Quantify energy omitted | 2 | gap | — | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.2.3.3 | Evaluate significance of trace releases | 2 | partly | system-model.md protects named flows. Missing impact test for other traces. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.2 | Specify minimum evidence quality | 9 | partly | system-model.md gives age windows. Missing study acceptance thresholds. | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| ISO 14044 † | 4.2 | Justify selected impact coverage | 7 | partly | background.md §5 describes available methods. Missing study relevance rationale. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.2 | Specify review arrangements | 10 | partly | governance.md proposes review levels. Missing agreed panel and scope. | [#50](https://github.com/ChemE-as-Code/process-library/issues/50) |
| ISO 14044 † | 4.3 | Record collection sources | 3 | partly | DESIGN.md cites design inputs. Missing complete measurement records. | no issue yet — Record collection sources |
| ISO 14044 † | 4.3 | Validate mass balances | 3 | partly | urea-1 DESIGN.md documents balances. Missing validation across all suppliers. | no issue yet — Validate mass balances |
| ISO 14044 † | 4.3 | Validate energy balances | 3 | partly | tdi-1 DESIGN.md lists estimated duties. Missing metered heat balance. | no issue yet — Validate energy balances |
| ISO 14044 † | 4.3 | Scale exchanges to process output | 3 | partly | lca/lca.yaml defines the product basis. Missing independent scaling reconciliation. | no issue yet — Scale exchanges to process output |
| ISO 14044 † | 4.3 | Reconcile supplier and consumer units | 5 | partly | lci/mappings.yaml identifies providers. Missing unit reconciliation across links. | no issue yet — Reconcile supplier and consumer units |
| ISO 14044 † | 4.3 | Reassess exclusions after inventory completion | 2 | gap | — | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4.2 | Assess feasible subdivision | 4 | partly | ADR 0007 prioritises subdivision. Missing route feasibility analysis. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4.2 | Evaluate system expansion separately | 2 | partly | system-model.md describes substitution. Missing alternative system results. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4.2 | Demonstrate physical causation | 4 | partly | asu-1 lca/lca.yaml uses exergy. Missing measured response to output changes. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4.2 | Support price-based partition | 4 | partly | system-model.md sets a price test. Missing comparable price series. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.3.4 | Check partition totals | 4 | partly | chlor-alkali-1 lca/lca.yaml gives shares. Missing recombined exchange totals. | no issue yet — Check partition totals |
| ISO 14044 † | 4.3.4 | Quantify sensitivity to competing splits | 4 | gap | — | no issue yet — Compare allocation sensitivity for the FCC steam export |
| ISO 14044 † | 4.3.4 | Trace responsibility at recycling | 2 | partly | system-model.md assigns recovery burdens. Missing verified recycler handoff. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14044 † | 4.4 | Define indicator and model | 7 | partly | ADR 0060 specifies climate treatment. Missing other category models. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.4 | Assign releases to impact categories | 7 | partly | ADR 0053 identifies flows and compartments. Missing complete category assignment. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.4 | Calculate characterised contributions | 7 | partly | §7 gives the GWP calculation. Missing study contribution ledger. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.4 | Evaluate missing characterisation | 7 | partly | background.md §5 records mapping limits. Missing impact estimate for unmatched flows. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14044 † | 4.5 | Identify dominant contributors | 9 | partly | §9 describes ranking. Missing ranked study results. | no issue yet — Identify dominant contributors |
| ISO 14044 † | 4.5 | Test completeness | 9 | partly | §9 identifies coverage limits. Missing study completeness assessment. | no issue yet — Test completeness |
| ISO 14044 † | 4.5 | Demonstrate sensitivity of conclusions | 9 | gap | — | [#1791](https://github.com/ChemE-as-Code/process-library/issues/1791) |
| ISO 14044 † | 4.5 | Check consistency across scenarios | 11 | partly | §11 identifies regional differences. Missing matched scenario inventories. | no issue yet — Check consistency across scenarios |
| ISO 14044 † | 4.5 | Relate recommendations to study limitations | 11 | gap | — | no issue yet — Document how inventory limitations affect study recommendations |
| ISO 14044 † | 5.2 | Prepare a third-party study report | 10 | gap | — | no issue yet — Publish a third-party LCA report for a linked example |
| ISO 14044 † | 5.3 | Supply evidence for public comparisons | 1 | gap | — | no issue yet — Document evidence and review requirements for public comparisons |
| ISO 14044 † | 6 | Record independent expert findings | 10 | gap | — | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| ISO 14044 † | 6 | Record panel responses | 10 | gap | — | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| ISO 14067 † | 5 | Explain partial life-cycle coverage | 2 | partly | system-model.md defines cut-off. Missing justification for excluded life stages. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14067 † | 5 | Test consistency of carbon accounting | 9 | partly | §9 describes quality metrics. Missing reconciled carbon balances. | no issue yet — Test consistency of carbon accounting |
| ISO 14067 † | 6.2 | Confirm applicable product rules | 4 | gap | — | no issue yet — Record the product category rule search for a sample footprint |
| ISO 14067 † | 6.3 | Define footprint purpose | 1 | partly | §1 describes secondary inputs. Missing intended footprint application. | no issue yet — Define footprint purpose |
| ISO 14067 † | 6.3 | Define declared quantity and grade | 1 | partly | lci.md identifies reference products. Missing declared study grade and amount. | no issue yet — Define declared quantity and grade |
| ISO 14067 † | 6.3 | Delimit the partial footprint | 2 | partly | system-model.md describes the gate. Missing footprint-specific exclusions. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14067 † | 6.3 | Check temporal representativeness | 9 | partly | system-model.md proposes age limits. Missing source-year assessment. | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| ISO 14067 † | 6.3 | Check geographic fit | 5 | partly | regionalisation.md describes fallbacks. Missing site representativeness evidence. | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| ISO 14067 † | 6.3 | Check technology match | 3 | partly | coverage.md identifies routes. Missing plant technology comparison. | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| ISO 14067 † | 6.4 | Trace activity measurements | 3 | partly | DESIGN.md distinguishes assumptions. Missing primary meter records. | no issue yet — Trace activity measurements |
| ISO 14067 † | 6.4 | Justify co-product treatment | 4 | partly | lca/lca.yaml records allocation. Missing product-specific justification across suppliers. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| ISO 14067 † | 6.4 | Establish electricity supply basis | 3 | partly | regionalisation.md describes site grids. Missing verified site supply records. | no issue yet — Establish electricity supply basis |
| ISO 14067 † | 6.4 | Separate fossil releases | 8 | partly | waste-incineration-1 DESIGN.md separates fossil carbon. Missing linked fossil emissions total. | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.4 | Separate biological removals | 8 | partly | system-model.md discusses biogenic CO2. Missing separate uptake inventory. | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.4 | Reconcile stored product carbon | 8 | gap | — | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.4 | Quantify land occupation effects | 8 | partly | ADR 0075 gives occupation and transformation of open crops. Missing forestry, mining and characterisation. | [#1816](https://github.com/ChemE-as-Code/process-library/issues/1816) |
| ISO 14067 † | 6.4 | Quantify conversion emissions | 8 | partly | ADR 0075 gives direct land-use change of open crops. Missing wood, perennial crops and field data. | [#1816](https://github.com/ChemE-as-Code/process-library/issues/1816) |
| ISO 14067 † | 6.4 | Account for timing of releases | 8 | gap | — | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.5 | Establish climate factors and horizon | 7 | partly | ADR 0060 describes GWP100. Missing study factor audit. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| ISO 14067 † | 6.5.2 | Reconcile biogenic characterisation convention | 8 | partly | system-model.md describes zero weighting. Missing uptake and release reconciliation. | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 6.6 | Interpret uncertainty in the partial footprint | 9 | gap | — | [#1791](https://github.com/ChemE-as-Code/process-library/issues/1791) |
| ISO 14067 † | 7.2 | Provide disaggregated greenhouse gas totals | 8 | gap | — | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| ISO 14067 † | 7.3 | Complete a footprint study report | 10 | gap | — | no issue yet — Publish a worked partial carbon footprint report |
| ISO 14067 † | 8 | Document critical review | 10 | gap | — | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| TfS | 5.1.1 | Define secondary-data use | 1 | partly | §1 describes screening inputs. Missing study selection criteria. | no issue yet — Define secondary-data use |
| TfS | 5.1.2 | Verify gate boundary | 2 | partly | system-model.md defines cut-off. Missing verified supplier boundaries. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| TfS | 5.1.3 | Match declared product unit | 1 | partly | lci.md records product units. Missing conversion to declared grade. | no issue yet — Match declared product unit |
| TfS | 5.2.1 | Trace the calculation sequence | 3 | partly | lci.md describes export. Missing reproducible footprint run. | no issue yet — Trace the calculation sequence |
| TfS | 5.2.2 | Verify reporting period | 9 | partly | system-model.md proposes age windows. Missing confirmed reporting year. | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| TfS | 5.2.3 | Compare exclusions with guideline criteria | 2 | partly | system-model.md sets mass limits. Missing TfS exclusion assessment. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| TfS | 5.2.4 | Check precedence of sector guidance | 4 | gap | — | no issue yet — Document when sector guidance takes precedence under TfS |
| TfS | 5.2.5 | Classify estimated and observed inputs | 3 | partly | DESIGN.md labels assumptions. Missing complete measured-input classification. | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| TfS | 5.2.6 | Establish factor provenance | 6 | partly | background.md identifies profiles. Missing factor-by-factor source record. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| TfS | 5.2.6 | Verify factor coverage | 7 | partly | ADR 0060 describes the crosswalk. Missing unmatched exchange totals. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| TfS | 5.2.7 | Reproduce climate aggregation | 7 | partly | §7 specifies aggregation. Missing independently reproduced total. | [#1790](https://github.com/ChemE-as-Code/process-library/issues/1790) |
| TfS | 5.2.8 | Confirm raw-material quantities | 3 | partly | lca/dataset.yaml records inputs. Missing procurement reconciliation. | no issue yet — Confirm raw-material quantities |
| TfS | 5.2.8 | Verify purchased energy | 3 | partly | lca/dataset.yaml records utilities. Missing matched energy invoices. | no issue yet — Verify purchased energy |
| TfS | 5.2.8 | Check inbound freight | 5 | partly | markets.md includes import freight. Missing shipment distances for the site. | no issue yet — Check inbound freight |
| TfS | 5.2.8 | Verify treatment routes | 2 | partly | ADR 0054 links waste routes. Missing actual operator records. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| TfS | 5.2.9 | Verify allocation hierarchy | 4 | partly | ADR 0007 sets the hierarchy. Missing TfS comparison for each split. | [#52](https://github.com/ChemE-as-Code/process-library/issues/52) |
| TfS | 5.2.9 | Resolve sector deviations | 4 | gap | — | no issue yet — Record the rationale for sector allocation deviations under TfS |
| TfS | 5.2.10 | Check special carbon conventions | 8 | partly | system-model.md describes biogenic weighting. Missing complete special-carbon accounting. | [#1855](https://github.com/ChemE-as-Code/process-library/issues/1855) |
| TfS | 5.2.10 | Check crop-specific exclusions | 8 | gap | — | [#1816](https://github.com/ChemE-as-Code/process-library/issues/1816) |
| TfS | 5.2.11 | Validate dataset quality rating | 9 | partly | §9 describes DQR recalculation. Missing independent score validation. | [#1827](https://github.com/ChemE-as-Code/process-library/issues/1827) |
| TfS | 5.2.11 | Validate primary contribution through suppliers | 9 | partly | system-model.md describes primary data share. Missing supplier attestations. | [#1854](https://github.com/ChemE-as-Code/process-library/issues/1854) |
| TfS | 5.3.1 | Establish verification status | 10 | gap | — | [#1828](https://github.com/ChemE-as-Code/process-library/issues/1828) |
| TfS | 5.3.2 | Retain quality checks | 10 | partly | governance.md proposes review records. Missing archived study checks. | [#50](https://github.com/ChemE-as-Code/process-library/issues/50) |
| TfS | 5.3.3 | Map exchange fields to the reporting record | 10 | gap | — | no issue yet — Map Atlas exchange fields to the TfS reporting record |
