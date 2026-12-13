# Background data and the open background profile

> **Status: plan, not built.** This page describes how the Atlas LCI database uses background
> data today and how an **open background profile** is to replace the licensed background. It
> was written on 2026-12-12 for the tracker #1755 and its child issues #1756 to #1761. Sections
> marked *today* describe the build on `main`; sections marked *planned* describe the method the
> issues are to implement. A planned rule becomes binding only with its implementation and, where
> it changes the LCI pipeline, an ADR.

A plant dataset of the Atlas is a **foreground** dataset: it records what one plant takes in and
gives out per unit of product. To compute a footprint, its inputs (electricity, steam, steel,
transport, chemicals the Atlas does not make) must link to datasets that model their own supply
chains, down to elementary flows. That second layer is the **background**. Today the user brings
it: the Atlas links by name to a licensed database (ecoinvent 3.11 cut-off conventions,
[ADR 0008](adr/0008-brightway-workbook-linked-by-name.md)). This page explains that interface,
then the method for an open background, so that the whole database can be computed without a
licence, with ecoinvent remaining available as a second profile.

## 1. Today: a narrow, named interface

*Today.* How an exchange finds its background is set out in `lci/mappings.yaml` and in
[LCI export](lci.md). In short:

- **By name only.** A technosphere exchange is linked through an entry of `technosphere:` in
  `lci/mappings.yaml` (or a process's own `lca/mappings.yaml`, ADR 0022) to a background activity
  named by name, reference product, unit and location. No background data is shipped
  ([ADR 0013](adr/0013-licences-and-no-third-party-content.md)). A licence holder checks the
  names with `scripts/check_mappings.py` and records the check in `lci/mapping-checks/`
  ([ADR 0017](adr/0017-recorded-check-of-background-mappings.md)).
- **Unit proxies.** Where the library counts a flow differently from the background (steam by
  mass, the background by heat; coke by mass, the background by energy), a `proxies:` entry
  converts the unit with a stated factor and links to the background entry it `use`s.
- **Site locations.** An entry with `location: site` takes the country passed to
  `install(location=...)`; without one, `default_site_location` (`DE`) is used and the install
  report says so. Today grid electricity (medium and high voltage) and natural gas follow the
  site. Steam does not (see [Regionalisation](regionalisation.md), section 3).
- **Atlas first.** An input that another Atlas process makes links, with `prefer_atlas` (the
  default), to the Atlas market of its grade or to the plant ([Markets](markets.md)). The
  background name stays in the mappings as the link used with `prefer_atlas=False` and as the
  fallback where no Atlas producer exists.
- **Elementary flows** are linked by their biosphere3 UUID (ecoinvent elementary flows 3.9, as
  shipped with bw2io), falling back to name, categories and unit.
- **Impact results** are never part of the build ([ADR 0015](adr/0015-datapackage-documents-every-activity.md)):
  the user computes them with their own background and impact method.

### The background activities the library names

On `main` at 2026-12-11, the shared mappings and the per-process mappings together name **35
distinct background activities**. That is the whole technosphere interface to the licensed
background; the elementary flow list (section 5) is the other dependency.

| group | mapping key | background activity (by name) | location in the mapping | open-profile target (planned) | issue |
|---|---|---|---|---|---|
| chemicals and materials | `ammonia` | market for ammonia, anhydrous, liquid | RER | ammonia-1, `market:ammonia:RER` (exists) | #1756 |
| | `carbon-dioxide-liquid` | market for carbon dioxide, liquid | RER | Atlas CO2 sources plus liquefaction | #1756 |
| | `hydrochloric-acid` | market for hydrochloric acid, without water, in 30% solution state | RER | hydrogen-chloride-1 (33 wt-% acid; concentration converted) | #1756 |
| | `hydrogen` | market for hydrogen, gaseous, low pressure | RER | Atlas hydrogen producers (hydrogen-1, chlor-alkali-1, ...) | #1756 |
| | `nitrogen` | market for nitrogen, liquid | RER | asu-1, `market:nitrogen/lin:RER` (exists) | #1756 |
| | `potassium-hydroxide` | market for potassium hydroxide | GLO | candidate #1575 | #1756 |
| | `1-1-1-2-tetrafluoroethane` | market for refrigerant R134a | GLO | candidate #1128 | #1756 |
| | `sodium-carbonate` | market for soda ash, dense | GLO | soda-ash-1 | #1756 |
| | `sodium-chloride`, `sodium-chloride-brine` | market for sodium chloride, powder / brine solution | GLO | candidate #1157 | #1756 |
| | `sodium-sulfite` | market for sodium sulfite | GLO | candidate #1248 | #1756 |
| | `sulfur` | market for sulfur | GLO | sulfur-recovery-1 | #1756 |
| | `sulfur-trioxide` | market for sulfur trioxide | RER | candidate #1686 | #1756 |
| | `sulfuric-acid` | market for sulfuric acid | RER | sulfuric-acid-1 | #1756 |
| | `toluene` | market for toluene, liquid | GLO | btx-1 | #1756 |
| | `lube-oil` | market for lubricating oil | RER | candidate #1071 | #1756 |
| | `ferric-chloride` | market for iron(III) chloride, without water, in 40% solution state | GLO | candidate #1762 | #1756 |
| | `adsorbent` | market for zeolite, powder | GLO | candidate #759 | #1756 |
| metals and minerals | `aluminium` | market for aluminium, primary, ingot | IAI Area, EU27 & EFTA | aluminium-1 (with alumina-1) | #1757 |
| | `steel-sections` | market for steel, low-alloyed, hot rolled | GLO | iron-steel-1 plus rolling, or an open source | #1757 |
| | `stainless-steel` | market for steel, chromium steel 18/8, hot rolled | GLO | open source | #1757 |
| | `platinum`, `rhodium` | market for platinum / rhodium | GLO | open source | #1757 |
| | `limestone` | market for limestone, crushed, washed | RoW | Tier-0 estimate | #1757 |
| | `concrete` | market for concrete, normal strength | RoW | Tier-0 estimate with cement-clinker-1 | #1757 |
| electricity | `electricity`, `electricity-high-voltage` | market for electricity, medium / high voltage | site | open grid mix per country | #1758 |
| fuels and heat | `natural-gas-m3` | market for natural gas, high pressure | site | open gas supply per country or region | #1759 |
| | `heat-natural-gas-furnace` | market for heat, district or industrial, natural gas | Europe without Switzerland | Atlas gas furnace utility | #1759 |
| | `heat-from-steam` | market for heat, from steam, in chemical industry | RER | site steam market ([Regionalisation](regionalisation.md)) | #1750, #1759 |
| | `coke-mj` | market for coke | GLO | candidate #970 | #1759 |
| water and waste | `water` | market for water, deionised | RoW | demineralised-water-1, `market:water/demineralised:GLO` (exists) | #1760 |
| | `wastewater-treatment` | treatment of wastewater, average, wastewater treatment | RoW | utility-wwtp | #1760 |
| | `inert-waste-landfill` | market for inert waste, for final disposal | RoW | Tier-0 estimate | #1760 |
| transport | `lorry` | market for transport, freight, lorry, unspecified | RER | open road freight factors | #1761 |

The table is a snapshot. The list of names is in `lci/mappings.yaml` `technosphere:` and in each
`processes/<id>/lca/mappings.yaml`; a new name added there is a new background dependency and
needs an open target too.

## 2. Two profiles of one database

*Decided in [ADR 0052](adr/0052-open-background-profile-as-a-build-variant.md), first part built
(#1755).* The foreground stays one set of datasets. What changes between profiles is only the
link target of each mapping key:

| profile | technosphere links | elementary flows | who can compute it |
|---|---|---|---|
| `ecoinvent` (today's behaviour) | background names as in section 1, Atlas first with `prefer_atlas` | biosphere3 UUIDs | users holding a licence |
| `open` | Atlas datasets, Atlas markets and open background datasets only | an open flow list with a crosswalk to biosphere3 (section 5) | anyone |

- **Selection.** Each `technosphere:` entry gets an `open:` target beside its background name (the
  provider profiles of ChemE-as-Code/core#14). The profile is a build variant (`build_lci.py
  --background open`, database `cheme-as-code-atlas-<version>-open`), not an install option; the
  `ecoinvent` profile stays the default build. An entry without an open target is a gap of link
  `open` in the variant (`lci/gaps.json` `open`), never linked to an automatically picked Atlas
  producer; `--strict` fails on it there ([LCI export](lci.md), Open background variant).
- **Same foreground, same rules.** Allocation, cut-off and the system model
  ([System model](system-model.md)) do not depend on the profile. The open background datasets
  follow the same cut-off rules.
- **Open background datasets live in the library**: Atlas processes, utilities and markets where
  they exist (an `atlas:` or `dataset:` target), and otherwise as open background activities in
  `lci/open/*.yaml` (Tier-0 estimates and statistics-based activities such as a grid mix per
  country), each with its sources, licence, reference year, geography and a data-quality status
  (`screening` or `sourced`), published under CC BY 4.0 like the rest.

## 3. Method per group

*Planned.* For each group, the open target is chosen in this order: (1) an Atlas process or
market of the same grade; (2) an Atlas dataset built from open sources for the purpose (Tier 1);
(3) a Tier-0 estimate ([Coverage](coverage.md), Tiers) with its route recorded; (4) an open
third-party dataset whose licence allows republication under CC BY 4.0. A target is never derived
from or calibrated against a licensed dataset or result (section 7); a peer-reviewed result
published under an open licence may be used as published, with its citation, even when its
authors computed it on a licensed database (ADR 0052).

### 3.1 Chemicals and materials (#1756)

Most of the chemical names are products the Atlas makes or plans to make. The method is the one
of [Markets](markets.md): the input links to the market of its grade, and the market's suppliers
are Atlas plants. Two checks apply in addition:

- **Grade and concentration.** A background name for a solution (hydrochloric acid 30 %, iron(III)
  chloride 40 %) is matched to an Atlas grade by the mass of the active substance, with the
  conversion recorded as a unit proxy, as `lci/mappings.yaml` does for the brine and acid
  proxies today.
- **Representativeness.** An Atlas market with a single plant stands for that plant's
  technology, not for the region's production; the market comment says so
  ([Markets](markets.md), The first markets). Production mixes per region come with
  [Regionalisation](regionalisation.md), section 5.

### 3.2 Metals and minerals (#1757)

- **Metals made by the Atlas** (aluminium-1 with alumina-1; iron-steel-1 for crude steel) link as
  chemicals do; the steps the Atlas does not model (hot rolling, alloying) are added as Tier-0
  steps with their energy and yields sourced.
- **Metals the Atlas does not make** (stainless steel, platinum, rhodium) take cradle-to-gate
  values from the open scientific literature, each with its year, geography and system
  boundary, and the reason the boundary matches. The synthesis of Nuss and Eckelman (2014)
  covers 63 metals, the platinum group metals included. Industry association data (worldsteel,
  International Aluminium Institute) are used only where their terms allow republication.
- **Platinum group metals** have a small mass but a large impact per kilogram; a catalyst's
  make-up of them is never cut off ([System model](system-model.md), section 5) and its open
  target is flagged for review.
- **Quarried minerals and concrete** are Tier-0 estimates: diesel and electricity for
  extraction and crushing, explosives where used, and for concrete the cement from
  cement-clinker-1 or a Tier-0 clinker route.

### 3.3 Grid electricity per country (#1758)

The open grid mix of a country *c* and year *y* is computed, per kWh delivered at the voltage
level, as

    I(c, y) = [ sum over technologies t of  s(t, c, y) * f(t) ] / (1 - L(c, y, voltage))

where `s` is the share of technology *t* in the country's generation (Ember, CC BY 4.0), `f` the
life-cycle factor of *t* per kWh generated (open sources: IPCC AR5 WGIII Annex III, NREL life cycle
harmonisation, the UNECE 2021 life cycle assessment of electricity generation options, subject to
its terms; direct combustion factors from the IPCC 2006 guidelines), and `L` the transmission and
distribution losses up to the voltage level (open national statistics).

- **Scope first, breadth later.** Climate change first; other impact categories only where the
  technology factors support them.
- **Imports** are either neglected, with the share of imports stated per country, or handled by a
  first-order trade correction; the choice is recorded with the implementation.
- **Coverage.** The largest chemical-producing countries first, then regions and `GLO`; a
  country without data falls back to its region, and the install report says so
  ([Regionalisation](regionalisation.md), section 4).

### 3.4 Fuels, heat and steam (#1759, #1750)

- **Natural gas delivered at high pressure** per country or region: production, processing and
  transmission energy, and methane emitted along the chain. Open sources: the natural gas life
  cycle analyses of the US National Energy Technology Laboratory (NETL), and methane emissions
  from the national inventory reports submitted to the UNFCCC. Not the IEA Methane Tracker or IEA
  energy balances, which are licensed.
- **Heat from a gas furnace** becomes a library utility with an efficiency and its combustion
  emissions (IPCC 2006 guidelines and 2019 refinement).
- **Steam** comes from the site steam market of [Regionalisation](regionalisation.md),
  section 3, built on the library's boiler utilities; its fuels take the upstream chains of
  this section.
- **Coke** (soda-ash-1's lime kiln fuel) comes from a coke-oven dataset (#970) or a Tier-0
  estimate.

### 3.5 Water and end-of-pipe treatment (#1760)

Demineralised water already has an Atlas plant and market; wastewater links to utility-wwtp
(per m3 and per kg COD); inert landfill becomes a Tier-0 dataset (diesel for placement and
compaction). These follow the utility rules of `lci/README.md` (Library utilities) and #45.

### 3.6 Freight transport (#1761)

Road freight per tonne-kilometre: tank-to-wheel from open emission factors (the UK
government's greenhouse gas conversion factors for company reporting, Open Government Licence;
the EMEP/EEA air pollutant emission inventory guidebook), well-to-tank from the fuel datasets of
section 3.4. Vehicle and road infrastructure are counted or excluded with a stated reason. Rail,
barge, sea tanker and pipeline follow as markets need them.

## 4. Completeness check

*Report only today (ADR 0052; strict planned, #1789).* The library job of CI builds the open
variant and prints the exchanges without an open target per entry; `--strict` fails on them.
Under the open profile, the database must solve on its own. The complete check fails when:

- an exchange is unlinked, or is an `atlas gap` (`lci/gaps.json`);
- a link resolves to a licensed background name;
- a supply chain does not end in elementary flows (the technosphere matrix of the open profile
  must be square and non-singular, as Brightway requires for a calculation).

The check makes the long tail visible: every minor input (catalysts, solvents, make-up
chemicals) needs at least a Tier-0 target before the open profile is complete. Until then the
build reports the share of exchanges, per dataset, that resolve fully under the open profile.

## 5. Elementary flows and impact methods

*Planned.*

- **Flow list.** The open profile names elementary flows from an open list: the US Federal LCA
  Commons Elementary Flow List (FEDEFL), published by the US EPA, or the EF 3.1 reference flows of
  the European Commission's JRC; the choice is made with the implementation, after checking
  each licence. A crosswalk keeps the biosphere3 UUID of every flow, so that installs into an
  ecoinvent project keep linking as today.
- **Impact methods.** The global warming potentials of the IPCC Sixth Assessment Report (AR6,
  GWP100) first, because product carbon footprints are the first use; the EF 3.1
  characterisation factors of the JRC for further categories later. Both are published by their
  authors; the library records each method's version and source, and does not reimplement
  factors without a source.
- **No impact values in the build** still holds ([ADR 0015](adr/0015-datapackage-documents-every-activity.md)).
  Whether results computed entirely from open data may be published, for example in the Atlas
  web pages, is a separate decision.

## 6. Data quality of the open background

Every open background dataset carries the same quality fields as a foreground dataset (pedigree
per exchange, a data quality rating, source, year and geography), plus a **screening** or
**sourced** mark. The install report and `datapackage.json` state, per foreground dataset, the
share of its result-relevant inputs that come from screening targets. A footprint computed with
the open profile is therefore never presented as of the same quality as one with a reviewed
background without that statement.

## 7. Sources and licences

The rules of [ADR 0013](adr/0013-licences-and-no-third-party-content.md) and of the library's
`CLAUDE.md` apply to the open background as to everything else. In addition:

| source kind | use | examples |
|---|---|---|
| open data whose licence allows republication | values used, with source and licence recorded | Ember (CC BY 4.0), UK conversion factors (Open Government Licence), Eurostat |
| public reports and papers | facts and numbers in our own form, with the citation | NETL natural gas LCA, IPCC guidelines and reports, Nuss and Eckelman (2014) |
| terms to check first | used only after the terms are checked and recorded | UNECE 2021 report, worldsteel and IAI data, UN Comtrade |
| licensed databases and their results | **never**, also not for calibration or as a "check value" in the repository | ecoinvent, commercial chemical LCI databases, IEA energy balances, EF secondary datasets (licensed for EF studies) |
| discontinued or derived databases | not used | ELCD (discontinued); databases built partly on ecoinvent |

Open fallback databases for small residual inputs (US Federal LCA Commons / USLCI, ProBas of the
German Environment Agency, the multi-regional input-output tables EXIOBASE and BONSAI) may be
used where their licence allows; an input-output value is marked as such, since it is a sector
average, not a process.

## 8. Comparing the profiles

*Planned.* The same foreground computed with both profiles shows how much the background choice
changes each result. A licence holder runs the comparison; what may be published from it
depends on the ecoinvent licence, and is checked before anything leaves the licence holder's
machine. Inside the repository the comparison is recorded as differences and their causes, not
as licensed values ([ADR 0017](adr/0017-recorded-check-of-background-mappings.md) records the
mapping check the same way).

## 9. Status

| item | issue | state on 2026-12-12 |
|---|---|---|
| tracker: profiles, completeness check, flows, methods, comparison | #1755 | open |
| chemicals and materials | #1756 | open; 8 of the 18 chemical mapping keys have an Atlas producer, a ninth (liquid CO2) needs liquefaction |
| metals and minerals | #1757 | open |
| grid electricity per country | #1758 | open |
| fuels, heat and coke | #1759 | open; depends on #1750 |
| water and waste | #1760 | open |
| freight transport | #1761 | open |

## References

- Nuss, P., Eckelman, M. J. (2014). Life cycle assessment of metals: a scientific synthesis.
  *PLOS ONE* 9(7): e101298.
- IPCC (2006). *2006 IPCC Guidelines for National Greenhouse Gas Inventories*, and its 2019
  Refinement.
- IPCC (2014). *Climate Change 2014: Mitigation of Climate Change*, Working Group III, Annex III
  (technology-specific cost and performance parameters, life-cycle emissions).
- IPCC (2021). *Climate Change 2021: The Physical Science Basis*, Working Group I, chapter 7
  (global warming potentials).
- UNECE (2021). *Life Cycle Assessment of Electricity Generation Options*. Geneva (terms to be
  checked before values are used).
- Ember, electricity data (yearly and monthly generation by source), CC BY 4.0.
- US EPA, Federal LCA Commons Elementary Flow List (FEDEFL).
- European Commission, JRC, Environmental Footprint reference package 3.1.
