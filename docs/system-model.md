# System model of the Atlas LCI database

Methodology version: **1.1.0** (the version `build_lci.py` records as `METHODOLOGY_VERSION` in
every `datapackage.json` and activity comment; versioning rules in
[governance.md](governance.md)). 1.1.0 adds the market layer and the compatibility check of
Atlas-to-Atlas links ([markets.md](markets.md), #49), a MINOR change: the plant activities are
unchanged.

> **Status: draft for decision.** An agent drafted this document from the coordinator's decisions
> of 2026-10-25 (process-library#52). The owner and an LCA expert decide on it. Until they have,
> treat the rules as the working basis of the build, not as a reviewed methodology.

This page says how the Atlas turns the LCI datasets of its processes into one consistent
database: which system model it follows, how multi-output processes are allocated, what is cut
off, and how the build checks it. The process's own study (`lca/lca.yaml`) may answer its own
question with other choices. The database does not inherit them silently: it applies the rules
below and records, per dataset, which rule was used and why.

## 1. System model

- **Attributional, cut-off.** The default build is an attributional database with the cut-off
  approach to recycling and waste, which is consistent with linking it to an ecoinvent cut-off
  background (the default background named in the build, `ecoinvent-3.11-cutoff`).
- **One model per build.** `lci/mappings.yaml` declares `system_model: cutoff`. Every activity
  comment and `datapackage.json` (`system_model`) state the model and the methodology version.
- **Variants are separate databases.** A substitution build (`build_lci.py --system-model
  substitution`) is a labelled variant named `cheme-as-code-atlas-<version>-substitution`. It
  adds avoided-burden credits (today: the end-of-life recycling credits of ASU-1) and nothing
  else. It is never mixed into the default build. An APOS variant is not built yet (#51).
- **The open background variant** (`build_lci.py --background open`, ADR 0052) is a separate
  database too, `cheme-as-code-atlas-<version>-open`, with the same cut-off rules: every input
  links inside it, to the `open:` target of its technosphere entry (an Atlas market or product, a
  proxy, or an open background activity of `lci/open/`), at build time; an entry without one is
  a gap of link `open`. It is installed without a background database
  ([background data](background.md), [LCI export](lci.md)).

## 2. Multi-functionality

ISO 14044 (4.3.4.2) sets the order: avoid allocation where possible, by dividing the process or
by expanding the system; where it cannot be avoided, partition the inputs and outputs by an
underlying physical relationship; where that cannot be established either, by another
relationship such as economic value. The TfS PCF Guideline (v3) applies the same order to
chemical products, and the WBCSD *Life Cycle Metrics for Chemical Products* (2014) adds a
practical rule for choosing between mass and economic allocation. The Atlas hierarchy follows
them:

1. **Subdivision** where the data allow. A dataset that is subdivided has one product and needs
   no allocation (`rule: single-output`).
2. **A physical relationship, where one is clear:**
   - **exergy** for products of one separation that leave it in different thermodynamic states,
     and for exported steam beside material products (`rule: physical-exergy`, ADR 0056);
   - **energy content (LHV)** for co-produced fuels and hydrogen (`rule: physical-energy`),
     unless one of the co-products has no energy content; then step 3 applies.
3. **Otherwise the WBCSD rule:** economic allocation when the ratio of the highest to the
   lowest price per kg of the co-products is above 5, mass allocation otherwise (`rule:
   economic` or `mass`). Co-products below 1 % of the output mass do not enter this decision;
   when only one co-product is left, there is nothing to compare and the rule gives mass. Under
   economic allocation, such a minor co-product without a price gets an economic weight of 0.
   The rule needs every co-product in kg: prices per MJ and per kg do not compare, so a dataset
   with a co-product counted in another unit needs a curated rule (step 2 or 5).
4. **CO2 as a co-product** (e.g. from ammonia synthesis): the cut is placed before conditioning,
   as TfS does. The CO2 carries only the burden of its own purification, drying and compression
   (`rule: co2-cutoff`). In the build this is `method: shares` with a share of **0** for the CO2
   co-product (named by `product:`): it takes nothing of the main process. Its conditioning is
   a separate, subdivided dataset (step 1). The mappings refuse any other method for this rule,
   and the build refuses a non-zero CO2 share.
5. **A published sector rule** (product category rules or sector recommendations, e.g. Euro
   Chlor for chlor-alkali, PlasticsEurope for steam crackers, ISOPA for isocyanates) overrides
   the rules above (steps 1 to 4) for its process, as a documented deviation (`rule: pcr`).

Exported steam, heat and fuels are co-products: in the cut-off build they are allocated by
energy or exergy (documented per process), never credited. Credits for them belong to the
substitution variant. **Exported steam is allocated by exergy** from ADR 0056 on (ethylene-1,
ethylene-naphtha-1, mto-olefins-1, acrylonitrile-1, formaldehyde-1); the earlier curated rules that allocate a small
steam export by energy (fcc-1 1.6 %, propylene-pdh-1 2.1 %) stand until those processes are
revised
([ADR 0056](adr/0056-exported-steam-by-exergy-and-outputs-that-are-not-products.md),
`rule: physical-exergy`): the steam's exergy per kWh is the Carnot factor of its carrier
(core computes it; for steam with a pressure at the mean temperature dh/ds of raising it from
feed water, the utility's `return_temperature` or else 105 C, ASSUMED, core ADR 0105), each material product's is its standard chemical exergy from its stream
composition (`allocation.properties` in the study, with its source). Energy content would weigh a
kWh of steam like a kWh of chemical energy. The steam carries no `inventory_key`, so it never
becomes an Atlas supplier of `steam`. No credit for it is curated yet, so the substitution
variant allocates it too.

### How the build applies it

The build cannot tell from the numbers whether a separation or a fuel co-production is the
underlying physical relationship, so steps 1, 2, 4 and 5 are **curated decisions**. Step 3 is
**computed** when prices are known.

| situation | what the export uses | recorded as |
|---|---|---|
| one product | nothing to allocate | `single-output` |
| a curated entry in `lci/mappings.yaml` `allocation:` (by process or process/dataset) | its method; the rule must allow the method (exergy for `physical-exergy`, energy for `physical-energy`, ...) or the mappings fail to load | `source: mappings`, the rule and its reason |
| prices of every major co-product known (all co-products in kg), method equals the WBCSD choice | that method | `economic` or `mass`, with the price ratio |
| prices known, method differs | the WBCSD choice, with a **finding** | `source: hierarchy`, `follows_hierarchy: false` |
| no rule, and no price ratio (a price missing, or a co-product not in kg) | the study's method, with a **finding** | `unresolved`, `follows_hierarchy: false` |

A deviation from the hierarchy is recorded in `allocation.deviation` of the study
(`lca/lca.yaml`) or of the dataset, which core's dataset contract v2 allows in both (the study's
first), and gives rule `deviation` with that text as the reason and no finding. A curated entry
with `rule: deviation` in the mappings does the same for the library and wins over the study's.

A finding is a build warning: `--strict` (CI, releases) fails on it. `datapackage.json` lists
the findings (`system_model.allocation_findings`) and, per dataset, `allocation: {method,
source, rule, reason, follows_hierarchy, shares}`. The rule also checks itself where it can: a
curated `economic` or `mass` rule that contradicts the price ratio, or an energy rule for a
product with zero energy content, is a finding.

**ASU-1** keeps exergy in the database (`lci/mappings.yaml`, `allocation.asu-1`): GOX, GAN, LOX
and LIN come from one cryogenic separation and leave it in different states, which is step 2a.
This is the study's method too (asu-1 DESIGN.md D-056), so the study and the database agree.
Economic allocation is not used: it would need prices of the four products (#46), and step 2
comes first.

**Estimate proxies with co-products** ([ADR 0050](adr/0050-an-estimate-proxy-may-state-co-products-and-allocate.md)):
a proxy that stands for a substance by a route with co-products (hydroquinone by the Hock route
makes acetone) states the whole route and its `coproducts`; the build gives the proxy its share of
the route's inputs by step 3 (economic above a price ratio of 5 when the proxy states the prices,
else mass) and refuses another method without a stated `deviation`. No credit is given for the
co-product, in either build.

## 3. Wastes, recyclables and energy recovery

- **Cut-off at the point of recycling or energy recovery.** Material sent to recycling and waste
  sent to incineration with energy recovery leave the producer's system without burden. The
  recycler, or the user of the recovered energy, carries the treatment. The producer gets no
  credit for the avoided primary material or energy.
- **Waste treatment without recovery** (landfill, incineration without recovery, wastewater
  treatment) stays in the producer's system as a technosphere exchange to the treatment
  activity.
- **Direction** ([ADR 0042](adr/0042-an-output-never-links-to-a-supply.md)): a technosphere
  exchange is a consumption, so an output never links to a supply. An override or
  `link.factor` that names a supply for an output is a build error; an output whose inventory
  key's chemical maps to a supply is a reported gap until it is resolved, by its kind:
  - a **waste or vent** links to an entry marked `treatment: true` in `lci/mappings.yaml`
    (wastewater treatment, heat rejected to cooling water, landfill), goes to a cut-off
    exclusion (recycling, energy recovery), or is modelled as its emissions;
  - an **exported utility or fuel** (steam, heat, electricity, a fuel gas) is a co-product
    (section 2): allocated by energy or exergy in the cut-off build, credited only in the
    substitution variant. It is never a treatment and never a cut-off exclusion.
- **In the build:** `lci/mappings.yaml` `cutoff_exclusions:` lists the technosphere ids the
  cut-off model leaves out, each with its decision. An exchange that resolves to one of them is
  not exported, and the decision is written into the activity comment ("Excluded by the cut-off
  system model") and `datapackage.json` (`system_model.excluded`). Independently of the
  mappings, a cut-off build refuses any negative technosphere amount (an avoided burden), and
  `lci/mappings.yaml` refuses a proxy with a negative input outside `substitution:`.
- **The library's wastes** ([ADR 0054](adr/0054-wastes-link-by-their-route-to-treatment-or-recovery.md))
  link by the route their dataset states first: energy and material recovery to the exclusions
  `energy-recovery` and `material-recovery` (no credit in either build yet), thermal treatment
  without recovery to `incineration-cNN` or `thermal-oxidation-cNN` at the level of the waste's
  fossil carbon, a flare to the `flare-gas` utility, landfill to `inert-waste-landfill` or
  `hazardous-waste-landfill`, effluents to `wastewater`.
- **Outputs that are not products** ([ADR 0056](adr/0056-exported-steam-by-exergy-and-outputs-that-are-not-products.md)):
  an output released to air as the very substance the plant took in (purge nitrogen) is a
  pass-through (`pass_through: N2` in the process's override, checked against `pass_through:` of
  `lci/mappings.yaml`); a flow between two parts of one plant whose burden the dataset counts
  elsewhere (its own boiler's heat, a vent to its own adsorber) is `internal` with the exchanges
  that count it (`counted_by`). Neither is exported, and the activity comment says why. A
  combustion a dataset books as a technosphere exchange (surplus biogas flared) links to an
  emission proxy, a proxy of elementary flows only. A by-product sold for use is
  `material-recovery`.
- **ASU-1:** its dataset carries end-of-life steel and aluminium recycling credits (90 %
  recovery, avoided primary metal), as its study models them. The database excludes them under
  cut-off (`cutoff_exclusions.steel-recycling`, `aluminium-recycling`); the substitution variant
  keeps them through the credit proxies. The dataset itself is unchanged. In the CI round trip
  the cut-off GOX result is higher than the study's by exactly those credits.

## 4. Cut-off criteria for minor flows

ISO 14044 (4.2.3.3) lets a study leave out flows of little significance, provided the criteria
(mass, energy, environmental relevance) are stated. The Atlas criteria:

- a flow may be cut when it is below 1 % of the process's total input mass, **and** the cut
  flows together stay below 1 % of that mass (cooling water is not part of the mass basis),
  **and** the flow is not environmentally relevant;
- never cut: catalysts containing precious or critical metals, and flows with high
  characterisation factors (N2O, SF6, HFCs, heavy metals), whatever their mass;
- every cut flow is named in the dataset with the reason.

A dataset records its cut flows in `cutoff:` (key, direction, amount and unit in the
dataset's basis, reason, and `cas`, `catalyst`, `contains` for the never-cut rule). `cheme assess
lca` checks them where the dataset is made, and the build (`scripts/build_lci.py`) checks them
again with the same core code (`lca.cutoff`) and records the result per dataset in
`datapackage.json` (`cutoff`). A cut flow at or above 1 % of the input mass, the cut flows together
at or above 1 %, or a never-cut flow is a warning, so `--strict` fails. A cut flow without an
amount in kg cannot be checked against the mass rule: it is recorded, not warned. Whether a flow
is "environmentally relevant" beyond the never-cut list stays a reviewer's judgement, and is on
the review checklist ([governance.md](governance.md)).

## 5. Infrastructure, capital goods and catalysts

- **Infrastructure** is included when the design provides it: construction materials from the
  take-off, spread over the plant's life (as core's dataset does for ASU-1). Otherwise the
  dataset states that infrastructure is excluded. The two are never mixed silently within one
  dataset.
- **Catalysts and adsorbents** are consumables: their make-up per unit of product is an input,
  and their end of life follows section 3. Precious or critical metal catalysts are never cut.
- **Maintenance** (spares, replaced equipment) is an input per unit of product, like
  construction.

## 6. Other conventions

- **Electricity:** industrial power links to the medium-voltage market of the site's country
  by default (`install(location=...)`). A process whose design states a supply above 24 kV links
  to the high-voltage market instead, through an `exchanges` override in the process's `lca/mappings.yaml`
  (ASU-1: 33 kV, D-036; ADR 0022).
- **Crops and land-use change:** the open crop activities (`lci/open/crops.yaml`) include **direct land-use change over
  20 years** from country statistics ([ADR 0075](adr/0075-open-crops-carry-direct-land-use-change-as-a-component-of-its-own.md)):
  two emission rows marked `LUC`, biomass carbon and soil carbon, which stay apart from every other emission, so that a
  result is stated with and without them. The name says that it is included; the note gives the component, the method, the
  period and the sensitivity (statistical land-use change, the same carbon spread over all crops of the country). The CO2
  of a lost carbon stock counts as fossil CO2 does; biogenic CO2 of the crop itself stays at 0 (ADR 0060). Indirect
  land-use change is never in a result. Land occupation (m2 for a year) and transformation (m2, by the previous use) are resource flows; there is no characterisation
  of land use until the methods are decided (#1790). An activity that takes its farm figure from a source without
  land-use change says "excluding land-use change" in its name and gives the sensitivity in its note (soybean oil: #1804).
- **Data freshness:** primary data at most 5 years old and secondary data at most 10 years old
  at the reference year. A dataset records a `valid_until` year (reference year + 5 by
  default); `datapackage.json` carries it (null for a dataset that states none).
- **Formats:** every build writes the allocated activities (bw2io workbook) and the unallocated
  multi-output datasets (openLCA JSON-LD with allocation factors, Brightway `multifunctional`
  with allocation properties) from the same datasets and rules; the default allocation in each
  is the method of section 2, and the allocated workbook stays the default download
  ([LCI export](lci.md), Other formats).
- **Atmospheric pass-through** (components taken in with the air and returned unchanged) is not
  exported, as decided in `lci/mappings.yaml` `pass_through:`. The same holds for an
  atmospheric gas a market loses on the way (oxygen, nitrogen or argon boil-off).
- **Markets and chaining:** an input that another Atlas process makes links, with
  `prefer_atlas`, to the market of its grade (distribution and losses included), or to a plant
  only when pinned; a producer of another grade is refused, and every Atlas-to-Atlas link
  records its compatibility (grade, unit, system model, allocation, boundary).
  [markets.md](markets.md) has the layers, the rules and the first markets.
- **Data quality and nomenclature:** the export carries each exchange's pedigree and its
  lognormal (ecoinvent pedigree matrix, factors of Ciroth et al. 2016), each dataset's
  data quality rating from `lca/manifest.json` (TfS DQR, PEF-style indicators, primary data share),
  and elementary flows by their biosphere3 UUID (in the open variant by their FEDEFL UUID, with
  the biosphere3 UUID beside it; ADR 0060). Units follow core's table; gas
  volumes at a reference state keep `Nm3` or `Sm3` (bw2io's normal and standard cubic meter). EF 3.1 UUIDs
  are not recorded by core yet. The biogenic carbon rules are part of this
  methodology once core implements them; they will raise the methodology version.

### Data quality over the supply chain

Every activity has two data quality ratings ([ADR 0076](adr/0076-a-data-quality-rating-over-the-supply-chain.md)):

- **own process:** how well the data of the process itself represent it (above);
- **supply chain:** the ratings of everything behind its footprint, weighted as the TfS PCF Guideline (v3)
  does: each direct input's rating by the input's share of the GWP100, and the own-process rating by
  the share of the process's direct emissions. Shares are of absolute values per exchange,
  so a credit counts too, also beside a purchase from the same supplier.

An input enters with its own supply-chain rating, so the rating reaches back through the whole chain.
Loops (a plant that uses a product made with its own) are solved together, not walked. An estimate
(a proxy, an input-output estimate, a `screening` open activity) never rates better than itself, however
good its inputs are. What states no rating gets an ASSUMED default, listed in the ADR. A mapping gap has no
known burden, so it has no weight; `incomplete` names it.

Example: hydrogen from PEM electrolysis rates 1.67 by its own process and 3.66 over its supply chain,
because 97 % of its GWP100 comes from a screening dataset for wind power.

The weights come from the library's own solve. The default and substitution variants only name their
background, so their weights and the ratings of background inputs are those of the open background linked
in its place. They do not rate ecoinvent data.

## 7. How other chemical LCI databases document their methodology

Two published chemical LCI databases show what users expect from the documentation of one.

- **ecoinvent** documents its methodology in a data-quality guideline (Weidema et al. 2013) and
  publishes each release in several system models: an attributional cut-off model (recyclable
  material is cut off at the producer, secondary material enters burden-free apart from its
  recycling), an attributional model that allocates at the point of substitution (APOS), and a
  consequential model. Each system model is a separate database built from the same unit
  processes. Datasets carry pedigree scores and uncertainty; every version comes with change
  reports per dataset.
- **Carbon Minds, cm.chemicals** (methodology document V2.03, 2026) describes one methodology
  for every dataset in a public document. It is versioned with each release, a change report
  accompanies each release, and the methodology has had an external critical review. Their
  technology datasets are checked by mass and elemental balances, with gaps closed by
  thermodynamic models or literature and the deviations documented. The model is layered: plant,
  integrated site, national production and consumption mixes, and an extension layer of
  simplified (stoichiometric) models at a lower data-quality rating. Biogenic carbon is traced
  through the supply chain and its content always reported. Several data-quality schemes are
  reported side by side, with a primary data share. Each dataset has ILCD documentation with use
  advice, a statement of included and excluded life-cycle stages and their GHG Protocol scopes.
  Waste incineration is modelled from the waste's composition (following Doka 2003).

**What the Atlas adopts:**

| practice | Atlas |
|---|---|
| one public, versioned methodology document | this page, methodology version in every build |
| one system model per database, variants as separate databases | cut-off default; substitution variant and open background variant with their own names (section 1) |
| change report per release | `build_lci.py --previous`: exchanges, and a GWP100 delta on the Atlas foreground without background (`lci/README.md`, Change reports; [governance.md](governance.md)) |
| external critical review of the methodology | planned: the review procedure in [governance.md](governance.md) |
| mass and elemental balances per technology dataset | from the flowsheet for engineered processes; to be checked by the build (follow-up) |
| layered model: plant, site, production and consumption mixes, simplified extension layer | markets (technology, production mix, consumption mix) in [markets.md](markets.md); the site layer is documented there and built with a second process; tiered generation planned |
| biogenic carbon content always reported | planned |
| several data-quality schemes and a primary data share | pedigree per exchange in the export; TfS DQR, PEF-style indicators and PDS per dataset, and a contribution-weighted DQR per activity over its supply chain, in `datapackage.json` |
| per-dataset documentation of included and excluded stages | activity comments, `datapackage.json` and the openLCA process descriptions today; ILCD export planned (#51; needs EF 3.1 UUIDs) |

**Where results differ by method, not by data.** When an Atlas result is put beside a result from
cm.chemicals, some of the difference comes from choices the two methodologies make differently.
These are read from the public methodology document (V2.03); they explain a difference, they are
never a reason to change an Atlas value (no Atlas dataset is derived from or calibrated against a
licensed result, [background.md](background.md)).

| topic | cm.chemicals (V2.03) | Atlas cut-off database | effect on a comparison |
|---|---|---|---|
| fuels and steam a process exports | credited as the natural-gas heat they replace (system expansion), also in the attributional datasets; a result can turn negative | co-products, allocated by energy or exergy (section 2); credits only in the substitution variant | processes that export steam or fuel gas come out lower in cm.chemicals |
| capital goods and infrastructure | excluded from every dataset | included where the design provides them (section 5) | Atlas results are somewhat higher where infrastructure is counted |
| transport | imports only, by sea or road (the cheaper of the two); transport to the customer only in consumption mixes; transport within a country left out | freight as the markets and datasets state it ([markets.md](markets.md)) | small, but not zero for heavy, widely traded products |
| electricity of a plant | medium voltage for every plant | medium voltage of the site's country by default, high voltage where the design states a supply above 24 kV (section 6) | small |
| flows that are cut | the same mass rules; precious-metal catalysts never cut | the same mass rules, plus a never-cut list for high-impact flows such as N2O, SF6 and HFCs (section 4) | a cut flow with a high factor stays in the Atlas |
| biogenic carbon | three climate methods: ISO 14067 (uptake -1, emission +1), the same with the TfS biogenic correction, and a PEF-style method (0/0, biogenic methane 27) | the open method counts biogenic CO2 as 0 and non-fossil methane as 27 ([background.md](background.md)) | compare with their PEF-style method; their ISO 14067 totals differ for bio-based products |
| data quality rating | TfS DQR of the last process taken as the dataset's (stated as a simplification); no parameter uncertainty | pedigree and lognormal uncertainty per exchange; TfS DQR per dataset, and one weighted by GWP100 over the supply chain (section 6) | compare their rating with the own-process one; still not one to one |

## References

- ISO 14044:2006, *Environmental management - Life cycle assessment - Requirements and
  guidelines*, clauses 4.2.3.3 (cut-off criteria) and 4.3.4 (allocation).
- Together for Sustainability (TfS), *The Product Carbon Footprint Guideline for the Chemical
  Industry*, version 3.
- WBCSD Chemicals, *Life Cycle Metrics for Chemical Products: A guideline by the chemical sector
  to assess and report on the environmental footprint of products, based on life cycle
  assessment*, World Business Council for Sustainable Development, 2014.
- Weidema, B. P., Bauer, C., Hischier, R., Mutel, C., Nemecek, T., Reinhard, J., Vadenbo, C. O.,
  Wernet, G. (2013). *Overview and methodology. Data quality guideline for the ecoinvent database
  version 3*. Ecoinvent Report 1 (v3). St. Gallen: The ecoinvent Centre.
- Carbon Minds GmbH, *cm.chemicals database methodology*, version 2.03, 2026 (cited for its
  approach only; no content reproduced).
- Doka, G. (2003). *Life cycle inventories of waste treatment services*. ecoinvent report No. 13.
  Swiss Centre for Life Cycle Inventories, Dübendorf.
