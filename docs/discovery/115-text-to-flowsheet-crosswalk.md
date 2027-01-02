---
stage: design-brief/v1
issue: 115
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
  target: present
acceptance:
  brief:
    document: 115-text-to-flowsheet-crosswalk.md
    issue: 115
    author: claude
  sha256: 6e664f95717fb6640894b2c9ce1f5479793c563182c74d683b7c809f5c4aacbe
  findings:
    agent: codex
    items:
      capacity_basis:
        state: absent
        evidence: Checked the whole page. It sorts 30 published process names and sets no throughput or
          functional unit. The 250,000 t/a hexene plant is only evidence of relevance.
      feeds:
        state: absent
        evidence: Checked the Crosswalk and Candidates. Feeds are named per list entry, but no feed stream
          is defined for a selected process.
      product_grade_state:
        state: absent
        evidence: Checked the Crosswalk and Issues ready to file. Many products are listed and none is
          selected with a grade and state.
      route:
        state: absent
        evidence: Checked Candidates. Four processes are proposed for new issues, with 1-hexene first,
          but the page chooses no single route for design.
      boundary:
        state: absent
        evidence: Checked Issues ready to file. Each draft scope lists sections to include, but the page
          sets no battery limits for one process.
      assumptions:
        state: present
        evidence: 'Source and limits of use and Crosswalk state the working rules: names only, status
          definitions, no issue search. Core support is called a judgement without a model run.'
      comparison:
        state: absent
        evidence: Checked the tables. List names are matched to library entries, but no reference is paired
          with a comparable quantity.
      target:
        state: present
        evidence: 'Issues ready to file drafts four candidate issues as the next output. Thin: it is a
          filing step, not a process deliverable.'
    consistency:
      confirmed: false
      evidence: Cannot reconcile the full scope without capacity/basis, feeds, product grade/state, route,
        boundary, comparison.
    sources:
      confirmed: false
      evidence: 'Source review stopped at the missing checklist items. Earlier source notes follow. Confirmed:
        all 30 names and routes in the supplement''s Table SI 3, and the high-pressure acetic acid example;
        the non-commercial licence; the 250,000 t/a hexene plant and its named peers; the phenol-to-aniline
        survey; the thesis record with three routes; the Houdry years and stop reason. Coverage entries
        and variants match our files, with one mismatch: row 27 lists `cumene-1` for phenol, but the coverage
        file says it does not cover that entry and credits `acetone-1` only. Not read: the article text
        (request timed out; publisher HTTP 403), which carries the 101 drawings and the origin of the
        descriptions; the heliyon paper (redirect page only); all US patents cited as leads (rate limit).'
    open:
    - Capacity/basis — Checked the whole page. It sorts 30 published process names and sets no throughput
      or functional unit. The 250,000 t/a hexene plant is only evidence of relevance.
    - Feeds — Checked the Crosswalk and Candidates. Feeds are named per list entry, but no feed stream
      is defined for a selected process.
    - Product grade/state — Checked the Crosswalk and Issues ready to file. Many products are listed and
      none is selected with a grade and state.
    - Route — Checked Candidates. Four processes are proposed for new issues, with 1-hexene first, but
      the page chooses no single route for design.
    - Boundary — Checked Issues ready to file. Each draft scope lists sections to include, but the page
      sets no battery limits for one process.
    - Comparison — Checked the tables. List names are matched to library entries, but no reference is
      paired with a comparable quantity.
    - 'Sources not read: the article text (timeout and HTTP 403) for the 101 drawings and the source of
      the descriptions; the heliyon design study (redirect page only) as aniline benchmark; the US patents
      cited as leads (rate limit), which carry catalyst, separation and use statements. Needed: a reading
      before a candidate brief relies on them.'
    deferred:
    - 'Artur Schweidtmann — The page is a crosswalk and describes no single process. Needed: a maintainer''s
      decision whether it stays a reference page outside this gate, or which of the four candidates is
      taken up in its own brief.'
    - Catalyst, equilibrium and recycle data for each candidate.
    - Oxidative or non-oxidative operation for acetaldehyde from ethanol.
    - Coverage entries, which the page leaves to separate pull requests.
---
# Text-to-flowsheet: crosswalk of process names

[Issue #115](https://github.com/ChemE-as-Code/process-library/issues/115) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[coverage plan #47](https://github.com/ChemE-as-Code/process-library/issues/47)

**Unreviewed.** This page uses a published list of process names as suggestions for the library. It adds no process,
no data and no coverage entry.

**Result:** all 30 process names were read. 16 are covered (2 of them with the route still OPEN), 5 are covered by another
route, 6 are planned and 3 are new. We propose **four new issues**: 1-hexene by ethylene
trimerisation, aniline from phenol, acetaldehyde from ethanol, and methyl isobutyl carbinol.

**OPEN** marks what we could not establish. A process on this list is not thereby mature, validated or in current use.

## Source and limits of use

Laub, Bosetti and Bardow, *Text-to-flowsheet*, Digital Discovery (2026),
[doi:10.1039/d6dd00060f](https://doi.org/10.1039/d6dd00060f). All access dates are 2026-12-31.

| Item | Access | Used for |
| --- | --- | --- |
| Article text, PMC13251679 | Read through the [Europe PMC REST service](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13251679/fullTextXML) | Number of processes, origin of the descriptions |
| Supplementary Information, 58 pages | Read from the [PMC open-access bucket](https://pmc-oa-opendata.s3.amazonaws.com/PMC13251679.1/DD-005-D6DD00060F-s001.pdf). Its second file (`s002`) has the same extracted text | **All 30 names: section SI 10, Table SI 3, p. 23** |
| Europe PMC supplement download | Broke off after 523 kB on one retry | Not used |
| Publisher page | HTTP 403 on an earlier automated request, not retried | Not used |
| ChemRxiv preprint, 10.26434/chemrxiv.15001581 | DOI not found | Not used |
| [ETH Research Collection](https://doi.org/10.3929/ethz-c-000801526) | Landing page read. It lists the article PDF but no supplement | Licence check |
| [Zenodo record 19910216](https://zenodo.org/records/19910216) | Landing page only. It holds the authors' code, which was not downloaded | Not used |

- **Licence shown:** CC BY-NC 3.0 for the article. The library cannot republish material under a non-commercial licence, so
  only names, feeds and process types are used here, in our own short form.
- **Not used:** descriptions, figures, drawings, graphs, code, logs, simulation files, stream data and operating
  conditions. The article says its descriptions come from Ullmann's Encyclopedia and the IHS PEP Yearbook
  (article section 3.1). No downloaded file is in the repository.
- **Counting:** the 101 expert drawings cover **30 processes** (article, introduction). Drawings are not processes. The 30 processes make
  25 different products, because acetaldehyde, formaldehyde, aniline, acetic acid and butadiene each appear twice.

## Crosswalk

"No." is the process ID in **Table SI 3, p. 23** of the supplement, which is the source location of every row. For rows 7, 8, 11 and
19 the article also names the process, in sections 3.1 and 3.2.

- **Covered:** a process folder is credited in `coverage.yaml` and its route matches, as far as the table names one.
- **Covered, other route:** the product is covered, but by a different route.
- **Planned:** a discovery brief or design brief includes the product or step, and nothing is credited yet.
- **New candidate:** none of these.

| No. | Product | Feed and route | Status | Coverage id | Folder or brief | Note |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | Acetaldehyde | ethanol, VEBA-Chemie process | covered, other route | `acetaldehyde` | [`acetaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetaldehyde-1) | The folder is the Wacker route; its D-001 rejected the ethanol route and kept it for a later comparison |
| 2 | Acetaldehyde | ethylene, Wacker process | covered | `acetaldehyde` | [`acetaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetaldehyde-1) | One-stage variant in the folder. The table does not say one or two stages |
| 3 | Formaldehyde | methanol, Formox process | covered | `formaldehyde` | [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-1) | Metal-oxide variant |
| 4 | Phosgene | carbon monoxide and chlorine | covered | `phosgene` | [`phosgene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phosgene-1) | Same route |
| 5 | Dimethylamine | methanol and ammonia | covered | `methylamines` | [`methylamines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methylamines-1) | One of three co-products of the folder |
| 6 | Propionaldehyde | ethylene, oxo synthesis | planned | none | [#1222](1222-propanal.md), [#835](835-propionaldehyde.md) | The process belongs in #1222. The table names no catalyst |
| 7 | Aniline | nitrobenzene, Bayer process | covered | `aniline` | [`aniline-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aniline-1) | Gas-phase hydrogenation in both |
| 8 | Aniline | phenol | covered, other route | `aniline` | [`aniline-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aniline-1) | The folder starts from nitrobenzene. See [candidates](#aniline-from-phenol) |
| 9 | Diisopropyl ether | propylene | new candidate | none | none | Only a by-product of `isopropanol-1` today. [Brief #974](974-ethers.md) left it with isopropanol (#1129) |
| 10 | Dimethyl malonate | methyl chloroacetate | planned | none | [#1076](1076-malonic-acid-malonates.md) | The brief models diethyl malonate first and keeps the dimethyl ester as a separate product |
| 11 | Acetic acid | methanol, BASF process | covered, other route | `acetic-acid` | [`acetic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-1) | High-pressure carbonylation (SI 13.3, pp. 28–29). The folder is the low-water iridium process |
| 12 | 2-Nitrotoluene | toluene | planned | none | [#1261](1261-toluidines.md) | Intermediate inside the toluidines brief, not its product |
| 13 | Catechol | phenol, Rhône-Poulenc process | planned | none | [#1036](1036-hydroquinone.md) | Co-product of the phenol and hydrogen peroxide case, the second case of the hydroquinone brief. The oxidant is not in the table |
| 14 | Formaldehyde | methanol, partial oxidation | covered | `formaldehyde` | [`formaldehyde-silver-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-silver-1), [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-1) | The table names no catalyst. Both library variants are partial oxidations |
| 15 | Nitrobenzene | benzene, continuous process | covered | `nitrobenzene` | [`nitrobenzene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nitrobenzene-1) | Continuous mixed-acid nitration in the folder |
| 16 | 1,4-Butanediol | 2-butyne-1,4-diol | covered | `1-4-butanediol` | [`1-4-butanediol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/1-4-butanediol-1) | The hydrogenation step inside the folder's Reppe route |
| 17 | Monoethylene glycol | ethylene oxide | covered | `ethylene-oxide` | [`ethylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-glycol-1) | The folder starts one step earlier, at ethylene |
| 18 | Methyl chloride | methanol | covered | `chloromethane` | [`chloromethane-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chloromethane-1) | Methanol hydrochlorination in the folder |
| 19 | Dichloromethane | methanol, Hoechst process | planned | none | [#907](907-chlorinated-hydrocarbons.md), [#915](915-chloromethanes.md) | Both briefs describe one plant that chlorinates methyl chloride |
| 20 | HCFC-141b | methyl chloroform | new candidate | none | none | Named only as a user of the feed in [brief #1545](1545-methyl-chloroform.md) |
| 21 | Butadiene | n-butane | covered, other route | `butadiene` | [`butadiene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-1) | The folder extracts butadiene from cracker C4. `butadiene-dehydrogenation-1` (#1565) screened n-butane and did not select it |
| 22 | Butadiene | butenes | planned | `butadiene` | [`butadiene-dehydrogenation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-dehydrogenation-1) | Design brief only (#1565), not credited in `coverage.yaml`. It selects oxidative dehydrogenation; the table does not say which kind |
| 23 | 1-Hexene | ethylene, AlphaHexol process | covered, other route | `linear-alpha-olefins` | [`linear-alpha-olefins-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/linear-alpha-olefins-1) | The folder is the full-range nickel route. The on-purpose variant `cr-on-purpose` is listed without a covering process |
| 24 | Hydrogen cyanide | methane, Andrussow process | covered | `hydrogen-cyanide` | [`hydrogen-cyanide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-cyanide-1) | Same route |
| 25 | Maleic anhydride | n-butane | covered | `maleic-anhydride` | [`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1) | Same feed |
| 26 | Methyl isobutyl carbinol | methyl isobutyl ketone | new candidate | none | none | In the chemicals registry, with a screening estimate for the open LCI background only. Its feed has [brief #1350](1350-methyl-isobutyl-ketone.md) |
| 27 | Phenol | benzene | covered | `cumene-phenol` | [`cumene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cumene-1), [`acetone-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetone-1) | **Route OPEN:** the table names no intermediate. The folders go through cumene; [brief #1142](1142-phenol.md) lists direct oxidation as a variant |
| 28 | Acetic acid | methanol, low pressure | covered | `acetic-acid` | [`acetic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-acid-1) | The table names no catalyst |
| 29 | Ethylene | **OPEN** | covered | `ethylene` | [`ethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-1), [`ethylene-naphtha-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-naphtha-1), [`ethylene-odh-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-odh-1), [`bio-ethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bio-ethylene-1) | **Route OPEN:** the table gives ethene, the product itself, as the feed. We do not guess the intended feed |
| 30 | Acrylic acid | propylene, Nippon Shokubai process | covered | `acrylic-acid` | [`acrylic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylic-acid-1) | Two-stage oxidation in the folder |

| Status | Rows | Nos. |
| --- | ---: | --- |
| covered | 16 | 2, 3, 4, 5, 7, 14, 15, 16, 17, 18, 24, 25, 27, 28, 29, 30 |
| covered, other route | 5 | 1, 8, 11, 21, 23 |
| planned | 6 | 6, 10, 12, 13, 19, 22 |
| new candidate | 3 | 9, 20, 26 |
| **Total** | **30** | |

Two of the covered rows (27 and 29) are matched by product only, because the table does not settle their route.
GitHub issues were not searched: this check used the repository's files. Look for an existing issue before filing a new one.

## Candidates

| Process | Decision | Main reason |
| --- | --- | --- |
| 1-Hexene by ethylene trimerisation (23) | **Propose, first** | A listed variant without a process, with a user in the library |
| Aniline from phenol (8) | **Propose** | Open design study, both feeds in the library |
| Acetaldehyde from ethanol (1) | **Propose** | Links the ethanol folders to two acetaldehyde users |
| Methyl isobutyl carbinol (26) | **Propose, after #1350** | Small step that needs the ketone first |
| Butadiene from n-butane (21) | Keep in #1565 | Already screened there as an alternative |
| Diisopropyl ether (9) | Do not propose now | No user in the library |
| HCFC-141b (20) | Do not propose now | Depends on a feed that is itself undecided |
| Acetic acid, high pressure (11) | Do not propose now | Same feeds and product as `acetic-acid-1`, no open lead searched |

"Core support" below is a judgement from similar library folders. No model was run. The leads were opened on 2026-12-31, but not
assessed as design bases. Text-to-flowsheet is not a design or benchmark source for any of them.

### 1-Hexene by ethylene trimerisation

- **Industrial relevance:** high. A 250,000 t/a on-purpose plant started up in Texas in 2014, and the same trade report names earlier
  users in Qatar and Saudi Arabia ([Oil & Gas Journal](https://www.ogj.com/refining-processing/gas-processing/new-plants/article/17271325/chevron-phillips-chemical-starts-up-1hexene-plant)).
  The report does not name the chemistry. Commercial use of AlphaHexol itself is **OPEN**.
- **Downstream reach:** `lldpe-1` uses 1-hexene and `ethylene-1` supplies the feed.
- **Physical diversity:** one selective product instead of a chain-length distribution, plus catalyst deactivation and removal of
  polymer from the reactor effluent.
- **Core support:** likely. `linear-alpha-olefins-1` has the same reactor, flash, recycle and column pattern. Polymer by-product
  handling needs a simple split.
- **Open leads:** [US 8,658,750 B2](https://patents.google.com/patent/US8658750B2/en) (effluent flash, polymer separation and
  product columns), [US 8,049,052 B2](https://patents.google.com/patent/US8049052B2/en) (catalyst deactivation) and
  [US 6,521,806 B1](https://patents.google.com/patent/US6521806B1/en) (chromium catalyst examples).
- **Benchmark lead:** **OPEN**. No independent plant balance was found.

### Aniline from phenol

- **Industrial relevance:** demonstrated, current use **OPEN**. A
  [1985 NIOSH survey](https://stacks.cdc.gov/view/cdc/179725) of a U.S. Steel site records aniline made from phenol and ammonia
  at high pressure.
- **Downstream reach:** five folders use aniline, among them `mdi-1`. `acetone-1` supplies phenol and `ammonia-1` ammonia.
- **Physical diversity:** gas-phase amination with a large ammonia recycle, and a maximum-boiling phenol and aniline azeotrope.
  It avoids nitration and hydrogen, so it is a useful comparison with `aniline-1`.
- **Core support:** the recycle pattern exists in `methylamines-1`. The azeotrope needs sourced activity-coefficient
  parameters, which are **OPEN**.
- **Open leads:** [US 3,578,714 A](https://patents.google.com/patent/US3578714A/en) (amination examples),
  [US 3,682,782 A](https://patents.google.com/patent/US3682782A/en) (vacuum separation and azeotrope) and
  [US 4,404,399 A](https://patents.google.com/patent/US4404399A/en) (whole flowsheet with diphenylamine).
- **Benchmark lead:** Bugosen et al. (2020), [doi:10.1016/j.heliyon.2020.e05778](https://doi.org/10.1016/j.heliyon.2020.e05778),
  a simulated design with mass and energy balances. It uses a milder palladium route, so it is not a like-for-like check of the
  classic process. Licence CC BY-NC-ND: cite facts only.

### Acetaldehyde from ethanol

- **Industrial relevance:** plausible, current plants **OPEN**. The case rests on renewable feed.
- **Downstream reach:** `acetic-acid-oxidation-1` and `pentaerythritol-1` use acetaldehyde. `bioethanol-1`,
  `bioethanol-sugarcane-1`, `cellulosic-ethanol-1` and `ethanol-1` make the feed.
- **Physical diversity:** an endothermic, equilibrium-limited gas-phase step with hydrogen as co-product, against the exothermic
  aqueous Wacker oxidation.
- **Core support:** likely. `acetone-ipa-1` is the closest template: alcohol dehydrogenation with hydrogen as co-product.
- **Open lead:** [US 4,220,803 A](https://patents.google.com/patent/US4220803A/en) (copper and chromium catalyst; it covers
  dehydrogenation with oxygen, which also makes acetic acid).
- **Benchmark lead:** a Chulalongkorn University thesis (2025),
  [doi:10.58837/CHULA.THE.2025.162](https://doi.org/10.58837/CHULA.THE.2025.162), compares three simulated routes. Only its
  [record page](https://digital.car.chula.ac.th/chulaetd/75491) was read. Licence CC BY-NC-ND: cite facts only.
- **To decide first:** oxidative or non-oxidative operation. The table does not say which one the VEBA-Chemie process uses.

### Methyl isobutyl carbinol

- **Industrial relevance:** small specialty product, volume **OPEN**. A patent names lubricant additives and mineral flotation as
  its uses, and hydrogenation of the ketone as the usual route
  ([US 8,302,778 B2](https://patents.google.com/patent/US8302778B2/en), description).
- **Downstream reach:** low. No folder lists it as an input. `cocarboxylase-1` has some in an extractant make-up.
- **Physical diversity:** low, a single ketone hydrogenation and distillation.
- **Core support:** likely, as an add-on to the plant of [brief #1350](1350-methyl-isobutyl-ketone.md).
- **Open lead:** [US 8,222,460 B2](https://patents.google.com/patent/US8222460B2/en) (copper catalyst, co-produces heavier
  ketone and alcohol).
- **Benchmark lead:** **OPEN**.

### Butadiene from n-butane

- **Industrial relevance:** historical in the US. One Texas plant ran the Houdry process from 1957 to 1977 and stopped it
  because of energy cost ([CDC survey report](https://stacks.cdc.gov/view/cdc/179706/cdc_179706_DS1.pdf), PDF p. 7). Current use is **OPEN**.
- **Downstream reach:** `polybutadiene-1` uses butadiene. No folder makes n-butane.
- **Physical diversity:** high. Endothermic dehydrogenation with catalyst regeneration or two dehydrogenation steps.
- **Core support:** partial. `propylene-pdh-1` offers heater and regeneration patterns; cyclic fixed beds are not shown there.
- **Open leads:** [US 7,034,195 B2](https://patents.google.com/patent/US7034195B2/en) and
  [US 7,417,173 B2](https://patents.google.com/patent/US7417173B2/en) (non-oxidative step, then oxidative step).
- **Decision:** add these leads to #1565 rather than open another issue.

### Not proposed now

**Diisopropyl ether.** *Relevance:* brief #974 records a US supply of 18–25 kt in 2023. *Reach:* none in the library.
*Diversity:* low, close to `isopropanol-1`. *Core support:* likely, from the same folder. *Lead:*
[US 10,392,331 B2](https://patents.google.com/patent/US10392331B2/en) (single stage over acidic resin) and
[US 5,504,258 A](https://patents.google.com/patent/US5504258A/en) (two stages with catalytic distillation). If it is wanted,
make it a variant of the isopropanol work.

**HCFC-141b.** *Relevance:* an ozone-depleting substance, so any entry would need a feedstock-only scope; current volume **OPEN**.
*Reach:* none in the library. *Diversity:* high, liquid-phase fluorination with hydrogen fluoride phase separation. *Core support:*
**OPEN**, hydrogen fluoride mixtures are strongly non-ideal. *Lead:*
[US 4,996,378 A](https://patents.google.com/patent/US4996378A/en) (from methyl chloroform). Wait for the decision on
[#1545](1545-methyl-chloroform.md).

**Acetic acid, high pressure.** *Relevance:* current use **OPEN**. *Reach:* none beyond `acetic-acid-1`. *Diversity:* low against that
folder. *Core support:* likely, from the same folder. *Lead:* **OPEN**, none was searched for.

## Issues ready to file

A maintainer still has to file these. Each should be a `type:process` issue linked to #306, and should cite the open leads above.

1. **Title:** `[candidate] 1-Hexene by selective ethylene trimerisation`
   **Scope:** comonomer-grade 1-hexene from polymer-grade ethylene over a homogeneous chromium catalyst. Include reaction,
   catalyst deactivation, polymer removal, ethylene and solvent recycle, and product columns. Compare with
   `linear-alpha-olefins-1`. Exclude tetramerisation to 1-octene.
2. **Title:** `[candidate] Aniline from phenol and ammonia`
   **Scope:** gas-phase amination over a solid acid catalyst. Include ammonia recycle, water removal, vacuum separation of aniline and
   azeotrope recycle, with diphenylamine as a by-product. Source the phenol and aniline equilibrium data first. Compare with
   `aniline-1`.
3. **Title:** `[candidate] Acetaldehyde by dehydrogenation of ethanol`
   **Scope:** decide between oxidative and non-oxidative operation, then model reaction, product recovery from the gas, ethanol
   recycle and the hydrogen outlet. Compare with `acetaldehyde-1`.
4. **Title:** `[candidate] Methyl isobutyl carbinol by hydrogenation of methyl isobutyl ketone`
   **Scope:** hydrogenation and purification as an add-on to #1350. Start only when that process has a maintained basis.

## Proposed coverage changes

None is made here. Each needs its own reviewed pull request, after the issue is accepted.

- `linear-alpha-olefins`: credit the existing variant `cr-on-purpose` once a process covers it.
- `aniline`: the entry has no variants. Add nitrobenzene hydrogenation and phenol amination, and widen the title.
- `acetaldehyde`: the entry has no variants. Add Wacker oxidation and ethanol dehydrogenation, and widen the title.
- Methyl isobutyl carbinol: decide on an entry together with methyl isobutyl ketone.
