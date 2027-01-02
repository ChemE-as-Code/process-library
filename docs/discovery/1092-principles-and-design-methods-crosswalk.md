---
stage: design-brief/v1
issue: 1092
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: reference crosswalk
items:
  capacity_basis: absent
  feeds: absent
  product_grade_state: absent
  route: absent
  boundary: absent
  assumptions: present
  comparison: absent
  target: absent
acceptance:
  brief:
    document: 1092-principles-and-design-methods-crosswalk.md
    issue: 1092
    author: claude
  sha256: 401342c5f5d31f15ae5396a8c37f0e023866f53df4b616677f2fa95a3cdcc984
  findings:
    agent: codex
    items:
      capacity_basis:
        state: absent
        evidence: Checked the whole page. It sorts 34 encyclopedia titles and sets no throughput, rate
          or functional unit. Capacities appear only as evidence for leads.
      feeds:
        state: absent
        evidence: Checked the Crosswalk and the leads. No feed stream is defined for any process.
      product_grade_state:
        state: absent
        evidence: Checked the Dispositions. Four records point to products, but none is selected or given
          a grade or state.
      route:
        state: absent
        evidence: Checked Leads worth a candidate issue. Four unranked options are described and no process
          route is chosen.
      boundary:
        state: absent
        evidence: Checked the whole page. It limits its literature to titles only, but sets no battery
          limits for a process.
      assumptions:
        state: present
        evidence: 'Source and limits of use states the working assumptions: dispositions are read from
          titles alone, actual chapter scope is open, and a failed text search does not prove absence.'
      comparison:
        state: absent
        evidence: Checked the tables and leads. Records are matched to library entries, but no reference
          is paired with a comparable quantity.
      target:
        state: absent
        evidence: Checked the leads and Not proposed. Candidate issues are suggested but none is filed,
          and no next output is named.
    consistency:
      confirmed: false
      evidence: Cannot reconcile the full scope without capacity/basis, feeds, product grade/state, route,
        boundary, comparison, target.
    sources:
      confirmed: false
      evidence: 'Source review stopped at the missing checklist items. Earlier source notes follow. The
        library links were checked in the working tree and hold: the urea prilling decision, the MTBE
        note that core has no reactive-distillation model, the named analyser, weigh and batch-weight
        tags, the thiamine micro-reactor remark and the UN 3109 comparison, and every brief the table
        cites exists. Source 2 confirms the 10 t/d rotating-bed pilot as constructed with a commercial
        solvent; source 4 confirms scale-ups reported up to 50 kg/d; the CORDIS legal notice confirms
        CC BY 4.0. Unreachable: source 1 (403), which carries the nanotube output above 116 kg/h and the
        3,000 t/a line. Source 3 and the encyclopedia chapters are declared unread and carry no claim.'
    open:
    - Capacity/basis — Checked the whole page. It sorts 34 encyclopedia titles and sets no throughput,
      rate or functional unit. Capacities appear only as evidence for leads.
    - Feeds — Checked the Crosswalk and the leads. No feed stream is defined for any process.
    - Product grade/state — Checked the Dispositions. Four records point to products, but none is selected
      or given a grade or state.
    - Route — Checked Leads worth a candidate issue. Four unranked options are described and no process
      route is chosen.
    - Boundary — Checked the whole page. It limits its literature to titles only, but sets no battery
      limits for a process.
    - Comparison — Checked the tables and leads. Records are matched to library entries, but no reference
      is paired with a comparable quantity.
    - Target — Checked the leads and Not proposed. Candidate issues are suggested but none is filed, and
      no next output is named.
    - The nanotube lead's scale evidence could not be read, so the 116 kg/h and 3,000 t/a figures are
      unverified; they would need a readable source before that lead is filed as a candidate.
    deferred:
    - 'Artur Schweidtmann — The page describes no process and waits on #306 and #174. A maintainer must
      decide whether it stays a reference page outside this gate or a lead is taken up as its own brief.'
    - The four leads (nanotubes, rotating packed beds, urea granulation, reactive distillation model)
      need their own issues and briefs.
    - Whether core already tracks a reactive-distillation model was not checked and matters only if that
      lead is pursued.
---
# Principles and design methods: crosswalk of 34 encyclopedia records

[Issue #1092](https://github.com/ChemE-as-Code/process-library/issues/1092) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Unreviewed, awaiting #306 and #174.** This page sorts a list of encyclopedia titles against the library. It adds no
process, no data and no coverage entry, and it proposes no ADR or rule change.

**Result:** all 34 records have a disposition. They are 32 different chapters, because two are listed twice. Most
describe principles or methods, not plants: 13 are methods that the library already applies, 8 have no library
counterpart, 4 point to a product, and 7 are out of scope. Four leads are worth a candidate issue.

**OPEN** marks what we could not establish. A disposition says nothing about industrial use or maturity.

## Source and limits of use

- The records are chapter titles from [Ullmann's Encyclopedia](https://doi.org/10.1002/14356007) and the
  [Kirk-Othmer Encyclopedia](https://doi.org/10.1002/0471238961), as listed in the issue.
- **Titles only.** No chapter was opened, quoted or used as a source. Each disposition is our reading of the title, and
  the chapters' actual scope is **OPEN**.
- "Not found" means that a text search of `processes/`, `docs/` and `coverage.yaml` on 2026-12-31 gave no match. It does not
  prove absence.

**Malformed titles.** Rows 4 and 5 carry a double comma ("Micro Process Technology,, 2." and ",, 3."). They repeat rows 2
and 3 and are not separate records. The plan in the issue speaks of three malformed titles, but the list holds only these two.

## Dispositions

| Disposition | Meaning | Records | Rows |
| --- | --- | ---: | --- |
| method, demonstrated | The library already applies it, at least in part. The row names where | 13 | 8, 11, 13, 14, 15, 16, 17, 22, 23, 24, 25, 27, 34 |
| module backlog | An operation or method without a library counterpart. No coverage entry is proposed | 8 | 1, 2, 3, 9, 10, 12, 26, 29 |
| product lead | A concrete product or material stands behind the title | 4 | 7, 19, 28, 33 |
| out of scope | No product or plant operation that the library could model | 7 | 6, 18, 20, 21, 30, 31, 32 |
| duplicate | The same chapter listed twice | 2 | 4, 5 |
| **Total** | | **34** | |

## Crosswalk

| No. | Source | Record | Disposition | Reason and library counterpart |
| ---: | --- | --- | --- | --- |
| 1 | Ullmann | Micro Process Technology, 1. Introduction | module backlog | No flowsheet models microstructured equipment. [`thiamine-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/thiamine-1/safety/hazards.md) names micro-reactors only as a way to limit chlorine inventory, from a patent. [`hydrogen-methanol-reforming-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-methanol-reforming-1/DESIGN.md) cites a microreactor study and says that it does not establish commercial performance (D-002) |
| 2 | Ullmann | Micro Process Technology, 2. Processing | module backlog | As row 1. Continuous-flow nitration was checked as a possible lead, see [Not proposed](#not-proposed) |
| 3 | Ullmann | Micro Process Technology, 3. Applications | module backlog | As row 1. An application becomes a candidate only as a named product with a demonstrated scale |
| 4 | Ullmann | Micro Process Technology,, 2. Processing | duplicate | Same chapter as row 2 |
| 5 | Ullmann | Micro Process Technology,, 3. Applications | duplicate | Same chapter as row 3 |
| 6 | Ullmann | Nuclear Magnetic Resonance Imaging | out of scope | An imaging method, with no chemical product. Superconducting wire, a material, has its own [brief](1251-superconducting-materials.md) |
| 7 | Ullmann | Photoelectricity | product lead | The effect is physics; the products that use it are photovoltaic modules. Briefs exist for [crystalline silicon](1152-crystalline-silicon-pv-modules.md) and [cadmium telluride](1660-thin-film-pv-modules.md). No coverage entry |
| 8 | Ullmann | Principles of Chemical Reaction Engineering | method, demonstrated | Reactions are specified in each folder's `process/reactions.yaml`. [`4-aminophenol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/4-aminophenol-1/process/reactions.yaml) uses rate laws, which are ASSUMED; [`hda-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hda-1/process/reactions.yaml) has none and does not predict the reactor volume |
| 9 | Ullmann | Process Intensification, 1. Fundamentals and Molecular Level | module backlog | No general method in the library. [`cocarboxylase-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cocarboxylase-1/process.yaml) lists one paper on microwave heating among its references |
| 10 | Ullmann | Process Intensification, 2. Phase Level | module backlog | No library counterpart for contactors in a centrifugal field. See the [rotating packed bed lead](#2-carbon-dioxide-capture-in-rotating-packed-beds) |
| 11 | Ullmann | Process Intensification, 3. Process Unit Level | method, demonstrated | Reactive distillation is the route of [`ethyl-acetate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethyl-acetate-1/README.md) and [`mtbe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/mtbe-1/README.md), but both represent the column by specified conversions and splits. See the [model lead](#4-a-reactive-distillation-column-model) |
| 12 | Kirk-Othmer | Process Intensification | module backlog | Covers the subject of rows 9–11 as a whole. No ADR or `docs/` page records a library position on it |
| 13 | Ullmann | Raw Materials and Energy | method, demonstrated | [Background data](../background.md) covers feeds and energy, and [regionalisation](../regionalisation.md) covers their location. [ADR 0058](../adr/0058-steam-and-heat-follow-the-site-in-the-open-profile.md) sets how steam and heat follow the site |
| 14 | Ullmann | Sampling | method, demonstrated | Sampled analysers are in the control files: AIA-3103 in [`asu-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/control/instrument-list.yaml) takes its sample from the liquid-oxygen sump. Representative sampling of bulk solids was not found; **OPEN** |
| 15 | Ullmann | Solids Process Technology | method, demonstrated | Prilling in [`urea-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/urea-1/DESIGN.md) (D-003). [`iron-ore-pellets-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/iron-ore-pellets-1/README.md) covers disc balling and firing, as a design brief without a flowsheet |
| 16 | Ullmann | Solids Technology, Introduction | method, demonstrated | As row 15. Finish grinding is described in the [`cement-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cement-1/README.md) brief |
| 17 | Ullmann | Weighing | method, demonstrated | WIC-1032 controls the quicklime feed rate in [`lactic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lactic-acid-1/control/instrument-list.yaml). WIC-1006 controls a batch weight in [`penicillin-g-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/penicillin-g-1/control/loops.yaml), which notes that the loop schema has no weight variable |
| 18 | Kirk-Othmer | Combinatorial Chemistry | out of scope | A research method. The [brief for #1312](1312-combinatorial-chemistry.md) already recommends closing the candidate |
| 19 | Kirk-Othmer | Coordination Compounds | product lead | A class of substances. One product, sodium iron(III) EDTA, has a [brief](1315-coordination-compounds.md). No coverage entry |
| 20 | Kirk-Othmer | Forensic Chemistry | out of scope | Analysis of evidence. It has no product and no plant |
| 21 | Kirk-Othmer | Supramolecular Chemistry | out of scope | A field of chemistry, not a product. The related product beta-cyclodextrin has a [brief](1040-inclusion-compounds.md) |
| 22 | Kirk-Othmer | Sustainable Development and Chemistry | method, demonstrated | The library's part is life cycle inventory: [methodology](../methodology.md) and [system model](../system-model.md). The wider policy subject is outside |
| 23 | Kirk-Othmer | Transportation | method, demonstrated | [Freight transport](../background.md#36-freight-transport-1761) has open activities by road, rail, water and air, and [markets](../markets.md) add transport legs |
| 24 | Kirk-Othmer | Weighing and Proportioning | method, demonstrated | As row 17. [`hydrated-lime-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrated-lime-1/process/narrative.md) doses its premixer from a weigh feeder |
| 25 | Kirk-Othmer | Sampling Techniques | method, demonstrated | As row 14 |
| 26 | Kirk-Othmer | Modular Chemical Process Intensification (MCPI) | module backlog | [`co2-electrolysis-bpm-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/co2-electrolysis-bpm-1/README.md) designs two pilot skids, but the library has no general method for modular plants. No ADR or `docs/` page records a position on modular construction |
| 27 | Kirk-Othmer | Plastics Properties: Physical, Mechanical, and Degradation Aspects | method, demonstrated | The [registry](../registry.md#polymers) describes a polymer by its repeat unit. [`polypropylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polypropylene-1/DESIGN.md) uses sourced heat data and does not calculate melt flow rate. [ADR 0037](../adr/0037-package-property-values-are-single-facts.md) governs property values taken from packages. Mechanical and degradation properties are not modelled |
| 28 | Kirk-Othmer | Rheology of Polymer-Carbon Nanotube Composites | product lead | The material is a filled polymer compound. The [blends and composites brief](1212-polymer-blends-composites.md) covers glass fibre only. No coverage entry; see the [nanotube lead](#1-multiwall-carbon-nanotubes-by-fluidised-bed) |
| 29 | Kirk-Othmer | Hazardous Materials Transportation | module backlog | No ADR or `docs/` page records a position. Freight activities count fuel and emissions, not hazard class. Single folders note a class: [`peracetic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/peracetic-acid-1/DESIGN.md) compares its product with the UN 3109 limits and leaves classification to a test |
| 30 | Kirk-Othmer | LC-NMR: An Overview of A Hyphenated Technique | out of scope | A laboratory analysis method, with no product or plant operation |
| 31 | Kirk-Othmer | Soil Chemistry | out of scope | A natural science. Related services and products have briefs: [soil washing](1242-soil-remediation.md) and [soil conditioners](984-synthetic-soil-conditioners.md) |
| 32 | Kirk-Othmer | Total Synthesis | out of scope | A laboratory strategy for complex molecules. Each industrial product needs its own route and issue |
| 33 | Kirk-Othmer | Flame Retardants: Overview | product lead | The [brief for #997](997-flame-retardants.md) maps the families and recommends ammonium polyphosphate, phase II. No coverage entry for flame retardants as a class; the ground aluminium hydroxide grade has a screening activity |
| 34 | Kirk-Othmer | Water Chemistry | method, demonstrated | Applied in [`water-softening-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/water-softening-1/README.md) and [`demineralised-water-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/demineralised-water-1/README.md). Drinking water has a [brief](1117-drinking-water-treatment.md) |

## Cross-cutting concerns

| Concern | Rows | Recorded position |
| --- | --- | --- |
| Process intensification | 9–12 | None found in the ADRs or `docs/`. Folders choose intensified units case by case |
| Modular intensification | 26 | None found |
| Hazardous-materials transport | 29 | None found. [Freight transport](../background.md#36-freight-transport-1761) covers inventory only |

## Leads worth a candidate issue

No issue has been filed, and the order is not a ranking.

### 1. Multiwall carbon nanotubes by fluidised bed

- **From:** row 28. The nanotubes come before the compound, because the library has neither.
- **Evidence:** a review reports nanotube output rates above 116 kg/h and a production line for aligned nanotubes with
  3,000 t/a [1, section 3].
- **Library state:** the [nanostructured materials brief](1097-nanostructured-materials.md) keeps nanotubes as a separate
  candidate. No coverage entry.
- **OPEN:** a matched record of feed, yield, purification and energy.

### 2. Carbon dioxide capture in rotating packed beds

- **From:** rows 10 and 12, as a variant to compare with [`carbon-capture-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/carbon-capture-1/README.md), which uses a conventional absorber
  and stripper with monoethanolamine.
- **Evidence:** the EU project HiRECORD reports that its 10 t/d pilot plant, with rotating beds for absorption and
  desorption, has been constructed [2]. That is pilot scale, not commercial use.
- **OPEN:** measured heat and motor power. The pilot uses a proprietary solvent, so the solvent's effect must be kept apart
  from the equipment's.

### 3. Fluid-bed granulation of urea

- **From:** rows 15 and 16, as a finishing variant of [`urea-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/urea-1/DESIGN.md).
- **Evidence:** decision D-003 of that folder chose prilling. It calls granulation the usual choice for new plants and the
  first alternative to study, with larger, harder granules, less raw dust and more fan power, citing [3].
- **OPEN:** the granulation additive and its supply, and the fan power for the same capacity.

### 4. A reactive-distillation column model

- **From:** rows 8 and 11. This is a modelling issue, not a new product, and would belong in the core repository.
- **Evidence:** [`mtbe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/mtbe-1/README.md) states that core has no reactive-distillation model. [`ethyl-acetate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethyl-acetate-1/README.md)
  also uses a specified split for its reactive column. Both are the library's own files.
- **OPEN:** whether core already tracks this. That was not checked.

### Not proposed

- **Continuous-flow nitration** (rows 1–3). A review lists scale-ups of up to 50 kg/d among the results it gives by mass
  [4, Table 4]. It gave us no plant with a stated capacity in tonnes per year, so commercial scale stays **OPEN**.
  [`nitrobenzene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/nitrobenzene-1/README.md) and [`chloronitrobenzenes-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chloronitrobenzenes-1/README.md) remain the library's nitration entries.
- **Flame retardants** (row 33), **photovoltaic modules** (row 7) and **coordination compounds** (row 19). They already have
  briefs and issues, so a new issue would duplicate them.

## Source register

All were read on 2026-12-31, except [3], which was not opened for this page.

| No. | Source | Used for | Licence |
| ---: | --- | --- | --- |
| 1 | *Fluidization and Application of Carbon Nano Agglomerations*, Advanced Science 11 (2024) 2306355, [doi:10.1002/advs.202306355](https://doi.org/10.1002/advs.202306355), full text through Europe PMC (PMC10885674) | Nanotube output | CC BY 4.0 |
| 2 | European Commission, CORDIS, [HiRECORD, project 101075727, reporting page](https://cordis.europa.eu/project/id/101075727/reporting) | Pilot size and status | CC BY 4.0 unless noted, by the [CORDIS legal notice](https://cordis.europa.eu/about/legal) |
| 3 | European Commission JRC (2007), BREF Large Volume Inorganic Chemicals: Ammonia, Acids and Fertilisers, Table 8.10, as cited in the source register of `urea-1` | Prilling against granulation | EU reuse policy, Commission Decision 2011/833/EU, as recorded there |
| 4 | Zhou et al., *Continuous-flow-enabled intensification in nitration processes*, Beilstein J. Org. Chem. 21 (2025) 1678–1699, [doi:10.3762/bjoc.21.132](https://doi.org/10.3762/bjoc.21.132), full text through Europe PMC (PMC12415922) | Nitration scale | CC BY 4.0 |
