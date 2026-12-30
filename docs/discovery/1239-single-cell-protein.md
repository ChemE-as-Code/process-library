# Single-cell protein: feedstock, product and process boundary

[Issue #1239](https://github.com/ChemE-as-Code/process-library/issues/1239) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **Unreviewed · P3**.
No process ID reserved, no `coverage.yaml` entry, no maturity claimed.

## What this brief covers, and what it deliberately leaves out

The scope was narrowed by a maintainer decision recorded on #1239. **In scope:** the commercial
feedstock, the saleable food or feed product and its specification, route selection among the
demonstrated options with the scale of each, the process boundary and battery limits, links to the
library's existing fermentation entries, and the evidence of commercial deployment. **Out of scope and
recorded as OPEN here:** stoichiometric and yield balances for the fermentation, oxygen-transfer and
heat-removal duties, vessel sizing and scale-up criteria. This brief therefore carries **no mass
balance, no per-tonne utility figures and no reactor sizing**, by decision and not by oversight. See
[Open items](#open-items-for-the-process-tier).

Sources are numbered and listed in the [source register](#source-register). Values without a source
are **ASSUMED** or **OPEN**.

## Reference case: feedstock and saleable product

**Feedstock: pipeline natural gas. Product: dried, inactivated methanotroph biomass sold as a
fish and shrimp feed ingredient.**

This pairing is selected because it is the only SCP family for which an open, legally binding product
definition, an independent regulator's specification and a named commercial plant could all be found
in open sources. Both the EU feed-material catalogue (1) and a US FDA Center for Veterinary Medicine
GRAS response letter (2) describe the same product family, from different jurisdictions and without
either party's commercial literature.

| Item | Value | Source |
| --- | --- | --- |
| Functional unit proposed | 1 t of dried product as sold, **not** 1 t of pure protein | Choice |
| Organism | *Methylococcus capsulatus* (Bath), grown with accompanying heterotrophs that consume fermentation by-products | (1) 12.1.2, (2) |
| Carbon and energy source | Natural gas; the catalogue entry specifies approximately 91 % methane, 5 % ethane, 2 % propane, 0.5 % isobutane and 0.5 % *n*-butane | (1) 12.1.2 |
| Nitrogen source and minerals | Ammonia and mineral salts | (1) 12.1.2 |
| Crude protein | at least 65 % (EU catalogue floor); at least 68 % in the specification filed with FDA | (1) 12.1.2, (2) |
| Crude fat | at least 5 % | (2) |
| Crude fibre | at most 1.0 % | (2) |
| Ash | at most 12 % | (2) |
| Moisture | at most 10.5 % | (2) |
| Nickel, mercury | at most 7 ppm, at most 0.01 ppm | (2) |
| Microbiology | aerobic plate count at most 10,000 CFU/g; moulds and yeasts at most 250 CFU/g each; *Salmonella* and *Listeria* absent in 25 g | (2) |
| Live organisms | none: the production organisms must be inactivated in the finished feed material | (1) note b, (2) |
| Permitted processing aids | up to 0.3 % antifoam, 1.5 % filtration or clarifying agents, 2.9 % propionic acid; propionic acid declared above 0.5 % | (1) note a and the declaration column |
| Compulsory declarations | crude protein, crude ash, crude fat | (1) 12.1.2 |
| Use level assessed | protein source in salmonid diets up to 18 % of the diet | (2) |
| Capacity, site, geography | **OPEN** | |

**A moisture ceiling of 10.5 % and a protein floor of 65–68 % together fix the sold product.** A later
process entry must report the product at that moisture, not as bone-dry biomass and not as contained
protein; the published LCA in the issue's own literature comment uses 1 kg of contained protein
instead, which is a different functional unit and is not adopted here.

**Nucleic acid is a product constraint, not a nicety.** Microbial biomass carries more nucleic acid
than a food protein may contain; fungal biomass is reported at 7–10 % (3), above what human
consumption tolerates, so a reduction step is part of any food-grade route. An alkali treatment, or a
hold at 65 °C and pH 7.5–8.5 that activates the cells' own ribonuclease, has been reported to bring
RNA below 2 % while protein stayed near 50 % for one fungal product (3). For the feed reference case
above, neither (1) nor (2) imposes a nucleic-acid limit, which is consistent with feed rather than
food use. A food-grade variant must carry its own limit, and that limit is **OPEN**.

## Route comparison and demonstrated scale

Scale is stated as it was found in open sources, with the kind of evidence named. Where no figure was
found it is **OPEN** — a blank is not a claim of zero.

| Route | Substrate | Product and status | Demonstrated scale found | Source |
| --- | --- | --- | --- | --- |
| **Methanotrophic bacteria (reference)** | Natural gas or biomethane | Feed-grade dried biomass; EU catalogue entry and US feed GRAS response in place | One plant of 6,000 t/a described as the first commercial-scale unit of its technology; a second plant designed for 20,000 t/a has been built but is **suspended**; a 50,000 t/a first phase is announced for 2028 | (1), (2), (4), (5) |
| Methylotrophic bacteria on methanol | Methanol | *Methylophilus methylotrophus* biomass, up to 70 % protein, sold for pig feed as Pruteen; **production discontinued** at the end of the 1970s because it could not compete with cheaper feeds | Industrial; the plant tonnage was not found in the open sources read, **OPEN** | (3), and (1) 12.1.1 for the surviving catalogue entry at ≥68 % crude protein and reflectance index ≥50 |
| Filamentous fungus (mycoprotein) | Glucose from starch | *Fusarium venenatum* biomass, sold as a retail **food** since the 1980s and the one large-scale mycoprotein business | Commercial and continuous for decades. Capacity figures in trade sources disagree by a factor of several and the owner's annual reports do not disclose a tonnage, so the capacity is **OPEN** | (3), (6) |
| Yeast on sugars, molasses, whey or hydrolysates | Sugar and starch streams, cheese whey, spent sulfite liquor, lignocellulosic hydrolysate | Fodder and food yeasts, yeast extract; long-established commerce. Protein contents of 29–56 % of biomass are reported across organisms and substrates | Commercial, many producers; per-plant capacity **OPEN** | (3), (1) 12.1.5 and 12.1.12 |
| Fungus on lignocellulosic sugars (Pekilo type) | Spent sulfite liquor sugars | *Paecilomyces variotii* biomass, sold as animal feed and investigated for meat products; the strain survives in a public culture collection | Historic industrial operation; capacity **OPEN** | (3) |
| Hydrogen-oxidising bacteria on CO₂ + H₂ | Carbon dioxide, hydrogen, oxygen | Food protein powder; a positive EFSA novel-food opinion is reported, with the Commission decision outstanding | First-of-a-kind plants; cost estimates put them well above the methane routes | (5), (7) |
| Yeast on *n*-alkanes | Petroleum distillates | **Prohibited** as a feed material in the EU | Not available | (1) note c |
| Autotrophic microalgae | CO₂ and light | Protein-rich meal, food and speciality use | Treated as adjacent, not as this issue's route; see #822 and the microalgae note on #1239 | — |

**Why the methane route and not mycoprotein.** Mycoprotein is the better-demonstrated product — it is
sold at retail and has been produced continuously for decades (3, 6) — but its saleable form is a
textured food whose specification could not be obtained from an open source, and its published
capacity is contradictory. The methane route gives a product definition fixed in legislation and a
regulator-reviewed specification, which is what this tier needs. Mycoprotein should be kept as a
named variant and is the stronger candidate if the library later wants a food rather than a feed
product.

**The *n*-alkane route must not be modelled as a current EU product.** The catalogue prohibits
cultivation on *n*-alkanes (1). Ullmann's chapter treats the petroleum-distillate yeast route at
length, including a co-product dewaxed distillate; that is process history, not a saleable route in
this jurisdiction.

## Process boundary and battery limits

The unit sequence below is taken from the regulator's own description of the notified manufacturing
method (2): continuous fermentation of the organism with the accompanying bacteria, with the broth
harvested daily over a fermentation cycle of twelve weeks, followed by centrifugation, evaporation,
heat treatment and spray drying. Nothing is quantified here.

**Inside the battery limits**

- Receipt and pressure control of natural gas; receipt of ammonia and mineral salts; air or oxygen supply.
- Medium make-up with process water, ammonia and mineral salts.
- Continuous aerobic fermentation, with its gas supply, off-gas handling and heat removal.
- Harvest and cell concentration by centrifugation; evaporation of the concentrate.
- Heat treatment, which carries the inactivation duty that the product definition requires (1, 2).
- Spray drying, product handling and packing.
- Cleaning and, where the process is run protected, sterilisation; accounted inside the entry for now,
  per the service brief [bioprocess medium, CIP and SIP](1460-bioprocess-medium-cip-sip.md).

**Crossing the battery limits**

| Stream | Direction | Note |
| --- | --- | --- |
| Natural gas | in | Purchased; composition per (1) 12.1.2 |
| Ammonia, mineral salts, antifoam, filtration aid, propionic acid | in | Processing aids are capped by (1) note a |
| Air or oxygen | in | Route choice between blower air and an oxygen plant is **OPEN** |
| Process and cooling water | in | |
| Electricity, steam, cooling medium | in | Quantities **OPEN** (see below) |
| Dried product, packed | out | The saleable product |
| Fermenter off-gas | out | Contains unconverted methane; abatement **OPEN** |
| Spent broth and centrate | out | To effluent treatment |
| Evaporator and dryer condensate, vents | out | |
| Cleaning effluent | out | |

**Outside:** gas production and transmission, ammonia manufacture, oxygen supply, power generation,
effluent treatment beyond the fence, and the compound feed in which the product is used (#980).

**Stand-alone or attached.** The reference case buys pipeline gas, so the entry is a stand-alone
plant. The biomethane variant in the issue's literature comment instead attaches the fermentation to
an anaerobic digester and upgrading step and brings a digestate co-product with it; that is a
different boundary and a multi-output entry, and it should not be mixed into the reference case.

## Deployment evidence

**Unverified, and weaker than the route's regulatory position suggests.** The reference
configuration — a dedicated plant converting pipeline natural gas to feed-grade biomass — is
authorised in two jurisdictions but is not demonstrably operating at the scale it was built for.

- The 20,000 t/a plant built for this route is reported as **suspended** while technical upgrades are
  completed and further financing is sought, with one partner declining to renew a shareholder loan;
  the venture's unaudited 2025 revenue is reported at about US$0.71 million against a net loss of
  about US$15.5 million (4, 5). Product did reach the market: the same reporting describes shipments
  to local buyers after the ingredient's 2024 market entry (5).
- The route's first commercial-scale plant, on a different technology licence, is described by its
  chief executive as producing about 6,000 t/a (5).
- One industry body's estimate puts total world SCP output for aquafeed at 30,000–40,000 t in 2025,
  against a fishmeal supply forecast of about 5.4 Mt for the same year — under one percent (5).
- The earlier methanol route reached industrial operation and was then **shut down** on economics (3).

Taken together: the chemistry and the product are commercially real, the plants are small, recent and
unreliable, and at least two of the historically largest SCP ventures have been discontinued or
suspended. A process entry should state operating hours and capacity as **ASSUMED** and must not
present the route as steady commercial practice. Cost context, from one industry body via trade
press and not a peer-reviewed source: roughly US$700–1,800 per tonne for the better methane-fed
systems, against Peruvian fishmeal at about US$1,990 per tonne in March 2026 (5).

## Regulatory and food/feed status

- **EU, feed.** The product family is listed in the catalogue of feed materials, Regulation (EU)
  No 68/2013 as amended, Part C, chapter 12: entry 12.1.2 for the natural-gas methanotroph product
  and 12.1.1 for the methanol product (1). Listing in the catalogue is a product definition with
  compulsory declarations; it is **not** by itself a marketing authorisation, and GM-derived material
  additionally falls under Regulation (EC) No 1829/2003 (1).
- **EU, food.** No authorisation for the reference product as a human food was found. A gas-fermented
  food protein from CO₂ and hydrogen is reported to hold a positive EFSA opinion with the Commission
  decision still outstanding (7). **Do not assert saleability as food.**
- **United States, animal food.** FDA CVM responded that it has no questions on the notifier's GRAS
  conclusion for the dried product as a protein source for salmonids up to 18 % of the diet, under the
  common name "Dried Fermentation Biomass" (2). The letter states the agency made no GRAS
  determination of its own, so this is a no-objection, not an approval.
- **China, feed.** Full approval for use in fish and shrimp feeds was reported in 2024 (5, 8).
- **Prohibition to carry forward:** cultivation on *n*-alkanes (1).

The text read for (1) is the UK-retained version published on legislation.gov.uk; the EUR-Lex
consolidated EU text did not return content to this crawler and was **not read**. Confirm the current
EU wording and the 65 % floor against EUR-Lex before any entry relies on them.

## Links to the library's existing entries

| Record | Relation |
| --- | --- |
| `processes/natural-gas-processing-1` | Possible supplier of the pipeline gas; the catalogue composition in (1) must be reconciled with what that entry delivers |
| `processes/biogas-1` | Substrate supplier for the biomethane variant, with upgrading to be added |
| `processes/methanol-1` | Substrate supplier for the methanol route variant |
| `processes/ammonia-1` | Nitrogen source at the battery limit |
| `processes/asu-1` | Only if enriched oxygen is chosen over blower air; that choice is **OPEN** |
| `processes/l-lysine-1` | Nearest existing aerobic feed-ingredient fermentation with evaporation and drying; the closest process analogue in the library |
| `processes/penicillin-g-1`, `processes/lactic-acid-1`, `processes/propane-1-3-diol-fermentation-1`, `processes/bioethanol-1` | Other fermentation entries; share medium, harvest and effluent patterns, not the gas feed |
| `processes/utility-wwtp`, `processes/anaerobic-wastewater-pretreatment-1` | Outlets for spent broth and centrate |
| [Compound feed (#980)](980-compound-feed.md) | The customer: this product is an ingredient, not a finished feed |
| [Plant protein concentrates (#1668)](1668-plant-protein-concentrates.md) | The competing protein ingredient; its brief already points here |
| [Microalgae to fuels (#822)](822-microalgae-fuels.md) | Holds the autotrophic branch |
| [Whey fractionation (#750)](750-whey-fractionation.md), [mechanical and sulfite pulping (#1132)](1132-mechanical-and-sulfite-pulping.md) | Substrate suppliers for the yeast and Pekilo-type variants |
| [Recombinant protein, microbial (#1613)](1613-recombinant-protein-microbial.md), [enzyme production (#969)](969-enzyme-production.md), [beer brewing (#739)](739-beer-brewing.md) | Share the fermenter-plus-recovery train at other product purities |
| [Bioprocess medium, CIP and SIP (#1460)](1460-bioprocess-medium-cip-sip.md) | Owns the medium and cleaning accounting question |
| `fish-meal` and `soybean-meal` in `lci/open/coverage/candidates.yaml` | Both listed as uncovered. They are the products this one displaces; a comparison needs them, and neither exists yet |

No existing library record covers microbial biomass sold as protein.

## Open items for the process tier

Recorded as **OPEN** by the maintainer decision on #1239, to be supplied at the library-process tier
and not here: the fermentation stoichiometry and yield coefficients on substrate carbon or mass; the
oxygen demand and oxygen-transfer basis; the heat of fermentation and the cooling duty; the
evaporator and dryer duties; compression and agitation electricity; vessel sizing and the scale-up
criterion.

Also **OPEN**, and within this tier's remit had the sources existed:

1. A nameplate capacity and annual output for a plant that is actually running, with its operating hours.
2. Mycoprotein's product specification and the current capacity of the one large-scale producer.
3. Pruteen's and Pekilo's plant tonnages, for the historic comparison.
4. A food-grade nucleic-acid limit, should a food variant be pursued.
5. Off-gas composition and whether unconverted methane is abated or vented.
6. The current EU consolidated text of (1).

## Recommendation

The narrowed brief answers the issue's question: the commercial feedstock is natural gas, the saleable
product is dried inactivated methanotroph biomass at 65–68 % crude protein and at most 10.5 % moisture
sold into aquaculture feed, and the boundary runs from gas receipt to packed powder. **Deployment of
that configuration remains unverified**, and the deployment evidence found is the main argument
against opening a process folder now: the largest plant for this route is suspended, and the route's
predecessor was shut down on economics. Reviewers should decide between (a) holding SCP at discovery
until one running plant with a published output can be cited, and (b) proceeding at the process tier
with capacity and hours explicitly ASSUMED. Given the maintainer's instruction not to pad this tier,
option (a) is the honest default, and marking SCP deferred on coverage tracker #174 is a legitimate
outcome.

## Source register

Pages fetched 2026-12-30. Facts and figures only; no third-party text, table or figure is reproduced.

1. Commission Regulation (EU) No 68/2013, catalogue of feed materials, Annex Part C, chapter 12
   ("Products and by-products obtained by fermentation using micro-organisms, inactivated"), entries
   12.1.1, 12.1.2, 12.1.5, 12.1.12 and chapter notes a, b and c. Read as the UK-retained version at
   [legislation.gov.uk](https://www.legislation.gov.uk/eur/2013/68/annex/part/C/division/12)
   (latest revised, carrying the substitution made by Commission Regulation (EU) 2017/1017).
   Legislation; facts only. The EU consolidated text on EUR-Lex returned no content to this crawler
   and was not read.
2. US Food and Drug Administration, Center for Veterinary Medicine, response letter to **Animal GRAS
   Notice No. 60**, Dried Fermentation Biomass (Dried *Methylococcus capsulatus* Product), 13 February
   2023, [fda.gov/media/165472/download](https://www.fda.gov/media/165472/download). Read: identity,
   method of manufacture and specifications on pp. 1–2, and the conclusion on p. 3. US government
   work, public domain. An earlier notice on the same substance (AGRN 40, 2021) drew comments on the
   inactivation step and was not read.
3. M. Ritala, S. T. Häkkinen, M. Toivari and M. G. Wiebe, "Single Cell Protein — State-of-the-Art,
   Industrial Landscape and Patents 2001–2016", *Frontiers in Microbiology* **8** (2017) 2009,
   [doi:10.3389/fmicb.2017.02009](https://doi.org/10.3389/fmicb.2017.02009), CC BY 4.0. Read: the
   bacterial, fungal and yeast substrate sections including the protein-content table, the nucleic-acid
   and safety sections, and the industrial landscape list. Used for the Pruteen and Pekilo history, the
   nucleic-acid figures and the organism and substrate families.
4. Protein Production Technology International, "Adisseo declines to renew Calysseo shareholder loan
   as FeedKind plant remains suspended", 30 June 2026,
   [proteinproductiontechnology.com](https://www.proteinproductiontechnology.com/post/adisseo-declines-to-renew-calysseo-shareholder-loan-as-feedkind-plant-remains-suspended).
   Trade press reporting a stock-exchange announcement. All rights reserved; facts only.
5. International Aquafeed, "Single-cell protein struggles to scale despite soaring fishmeal prices",
   [aquafeed.co.uk](https://www.aquafeed.co.uk/single-cell-protein-aquafeed-fishmeal-prices/).
   Source of the 6,000 t/a and 50,000 t/a figures, the 30,000–40,000 t aquafeed output estimate, the
   cost ranges and the fishmeal comparison, all of which it attributes to the Centre for Feed
   Innovation, IFFO or World Bank data rather than reporting first-hand. Trade press, all rights
   reserved; facts only. **These are secondary figures: confirm each against its originator before use.**
6. Monde Nissin and Quorn capacity: no disclosed tonnage was found. The company's press page
   ([quorn.co.uk/company/press](https://www.quorn.co.uk/company/press)) was read and carries no
   capacity figure; secondary sources disagree by a factor of several. Recorded as OPEN rather than
   given a number.
7. Reported positive EFSA novel-food opinion for a CO₂-and-hydrogen protein, Commission decision
   outstanding; reported by NutraIngredients, 20 November 2026. The EFSA Journal opinion itself
   returned HTTP 403 to this crawler and **was not read**; the primary opinion must be read before any
   authorisation status is relied upon.
8. Calysta, "FeedKind protein receives MARA approval for use in aquaculture feeds",
   [calysta.com](https://calysta.com/calystas-feedkind-protein-receives-mara-approval-for-use-in-aquaculture-feeds/).
   Company announcement, used only for the fact and scope of the Chinese feed approval. All rights
   reserved; facts only.

**Excluded source.** The review at doi:10.1038/s41538-024-00299-2, surfaced while searching, was
**retracted on 20 January 2026** after concerns about its content and cited references. Nothing from
it is used here, and it should not be cited by later work on this issue.

**Scope pointers from the issue, no values used:** Ullmann's *Single Cell Proteins*
([doi:10.1002/14356007.a24_165](https://doi.org/10.1002/14356007.a24_165)) and the microalgae section
of *Proteins* ([doi:10.1002/14356007.a22_289](https://doi.org/10.1002/14356007.a22_289)); neither was
accessed for this brief. The open-access LCA cited on the issue
([doi:10.1021/acssuschemeng.5c02336](https://doi.org/10.1021/acssuschemeng.5c02336), CC BY 4.0)
describes the biomethane variant and is the natural starting point for the quantitative work that
this brief leaves OPEN; its inventory is per kilogram of contained protein, not per tonne of product.
