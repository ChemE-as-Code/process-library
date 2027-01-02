---
stage: design-brief/v1
issue: 1239
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: feed processing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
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

This pairing is selected because it is the only SCP family for which both an open product definition
and an independent regulator's published specification could be found: the EU feed-material catalogue
(1) and a US FDA Center for Veterinary Medicine GRAS response letter (2) describe the same product
family, from different jurisdictions and without relying on either party's commercial literature. The
evidence that a plant was *built* for it rests on trade press instead, which is why deployment stays
unverified below.

**One specification governs this brief: the notified specification in (2).** The product is defined
by the table below throughout, and the EU catalogue's own minimum is treated as a *lower regulatory
floor that this specification satisfies*, not as a second, competing value. Where the two differ —
crude protein at least 68 % in (2) against at least 65 % in (1) 12.1.2 — the brief uses **68 %**, and
a later entry that sells into the EU need only show it clears the 65 % floor. No figure in this brief
is derived from a 65–68 % range.

| Item | Value | Source |
| --- | --- | --- |
| Functional unit proposed | 1 t of dried product as sold, **not** 1 t of pure protein | Choice |
| Organism | *Methylococcus capsulatus* (Bath), grown with accompanying heterotrophs that consume fermentation by-products | (1) 12.1.2, (2) |
| Carbon and energy source | Natural gas; the catalogue entry specifies approximately 91 % methane, 5 % ethane, 2 % propane, 0.5 % isobutane and 0.5 % *n*-butane | (1) 12.1.2 |
| Nitrogen source and minerals | Ammonia and mineral salts | (1) 12.1.2 |
| **Crude protein (governing)** | **at least 68 %** | (2) |
| Crude protein, EU floor to clear | at least 65 % | (1) 12.1.2 |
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

**The specification bounds the sold product; it does not state what the product actually contains**
(2). Crude protein at least 68 % is a floor and moisture at most 10.5 % is a **ceiling**: the true
values lie somewhere on the permitted side of each, and no open source read here gives a typical or
guaranteed analysis. A later process entry must therefore do two things. First, report the product
**as sold at its own moisture**, not as bone-dry biomass and not as contained protein — the published
LCA cited on the issue is reported there to use 1 kg of contained protein, a different functional unit
that is not adopted here. Second, state the moisture it assumes and mark it: taking the sold product
at exactly 10.5 % moisture is **ASSUMED** (the limiting case, which maximises the water carried per
tonne and minimises the dry matter), and any other basis needs its own source. The same holds for
protein: 68 % is the floor to design against, not a measured content.

**Nucleic acid is a product constraint, not a nicety.** Microbial biomass carries more nucleic acid
than a food protein may contain; fungal biomass is reported at 7–10 % (3, "SCP from fungi"), above what human
consumption tolerates, so a reduction step is part of any food-grade route. An alkali treatment, or a
hold at 65 °C and pH 7.5–8.5 that activates the cells' own ribonuclease, has been reported to bring
RNA below 2 % while protein stayed near 50 % for one fungal product (3, "Nucleic acid removal in
single cell protein products"). For the feed reference case
above, neither (1) nor (2) imposes a nucleic-acid limit, which is consistent with feed rather than
food use. A food-grade variant must carry its own limit, and that limit is **OPEN**.

## Route comparison and demonstrated scale

Scale is stated only where an **openly licensed or primary** source gives it. Figures that could be
found exclusively in all-rights-reserved trade press are **not reproduced here**: they are marked
OPEN and the place to read them is named in the [source register](#source-register), so a later
author can verify them at the originator rather than inherit them from this brief. A blank is not a
claim of zero.

| Route | Substrate | Product and status | Demonstrated scale found | Source |
| --- | --- | --- | --- | --- |
| **Methanotrophic bacteria (reference)** | Natural gas or biomethane | Feed-grade dried biomass; EU catalogue definition and US feed GRAS no-objection in place | Two separate facts, not linked here. (i) An openly licensed source records a facility of up to 20,000 t/a *planned in the USA* for this technology as of 2017 (3, "Update on industrial production of SCP—players and capacities"); whether it was ever built is **OPEN**. (ii) A plant in China is reported **suspended** (4, 5); its design and as-built capacity, its achieved output, and the capacity of the other licensee's operating plant are all **OPEN**. No open source read here connects the 2017 figure to the Chinese plant, so this brief does not — see register note on restricted figures | (1), (2), (3), (4), (5) |
| Methylotrophic bacteria on methanol | Methanol | *Methylophilus methylotrophus* biomass, up to 70 % protein, sold for pig feed as Pruteen; **production discontinued** at the end of the 1970s because it could not compete with cheaper feeds | Industrial; plant tonnage not found in any open source, **OPEN** | (3) "SCP from bacteria"; (1) 12.1.1 for the surviving catalogue entry at ≥68 % crude protein and reflectance index ≥50 |
| Filamentous fungus (mycoprotein) | Glucose from starch | *Fusarium venenatum* biomass, sold as a retail **food** since the 1980s and the one large-scale mycoprotein business | Commercial and continuous for decades; capacity **OPEN**. The producer's annual reports disclose no tonnage and the secondary figures found disagree by a factor of several, so none is repeated here | (3) "SCP from fungi"; (6) |
| Yeast on sugars, molasses, whey or hydrolysates | Sugar and starch streams, cheese whey, spent sulfite liquor, lignocellulosic hydrolysate | Fodder and food yeasts, yeast extract; long-established commerce. Protein contents of about 29–56 % of biomass are reported for the yeast entries, on substrates from molasses to whey and starch-industry waste | One producer's yeast feed powder is reported at 15,000 t/a **per production line** — the only per-plant capacity for any SCP route found in an openly licensed source | (3) Table 2 for protein contents, "Update on industrial production…" for the line capacity; (1) 12.1.5 and 12.1.12 |
| Fungus on lignocellulosic sugars (Pekilo type) | Spent sulfite liquor sugars | *Paecilomyces variotii* biomass, sold as animal feed and investigated for meat products; the strain survives in a public culture collection | Historic industrial operation; capacity **OPEN** | (3) "SCP from fungi", "Nucleic acid removal in single cell protein products" |
| Hydrogen-oxidising bacteria on CO₂ + H₂ | Carbon dioxide, hydrogen, oxygen | Food protein powder; a positive EFSA novel-food opinion is reported, with the Commission decision outstanding | First-of-a-kind scale; capacity and cost **OPEN** (the cost comparison found rests on restricted secondary sources and is not reproduced) | (7) |
| Yeast on *n*-alkanes | Petroleum distillates | **Prohibited** as a feed material in the EU | Historic only: a pilot plant of up to 100 kt/a annual capacity was built on refinery *n*-paraffins in the 1970s | (1) note c; (3) "SCP from fungi" |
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

- Receipt and pressure control of natural gas; receipt of ammonia and mineral salts.
- **Air intake, filtration and compression** for the aeration duty under option (a); under option (b)
  the receipt and letdown of purchased oxygen, plus whatever gas handling that option still needs. See
  the aeration note below: the two are alternative battery limits, and the choice is OPEN.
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
| Ambient air | in | Reference choice. Drawn at the fence and compressed inside; no upstream burden |
| Purchased oxygen, under option (b) | in | An **oxygen supplier** then carries the air separation, outside the fence; the choice between (a) and (b) is a modelling choice and is **OPEN** |
| Process and cooling water | in | |
| Electricity, steam, cooling medium | in | Quantities **OPEN** (see below) |
| Dried product, packed | out | The saleable product |
| Fermenter off-gas | out | Contains unconverted methane; abatement **OPEN** |
| Spent broth and centrate | out | To effluent treatment |
| Evaporator and dryer condensate, vents | out | |
| Cleaning effluent | out | |

**Outside:** gas production and transmission, ammonia manufacture, power generation, effluent
treatment beyond the fence, and the compound feed in which the product is used (#980).

**Aeration, stated once so the two lists cannot disagree.** The oxygen for the fermentation may be
supplied in either of two ways, and which one a later entry models is a **modelling choice that is
OPEN**:

- *(a) Air, the reference case.* Ambient air crosses the fence carrying no upstream burden, and the
  **air compression sits inside** the battery limits.
- *(b) Purchased oxygen.* Oxygen is a purchased input and the **air separation sits outside**,
  supplied by an entry such as `processes/asu-1`.

These are alternative battery limits, not a physical dichotomy: air compression and air separation are
**distinct services**, and a plant on option (b) may still compress, blend or recirculate gas. The
requirement is only that the entry **state which option it models** and take its purchased inputs and
in-fence duties from that one consistently, so a reader can tell what the aeration figures cover. The
oxygen-transfer requirement and the compression duty themselves are OPEN under the scope note.

**Stand-alone or attached.** The reference case buys pipeline gas, so the entry is a stand-alone
plant. The biomethane variant in the issue's literature comment instead attaches the fermentation to
an anaerobic digester and upgrading step and brings a digestate co-product with it; that is a
different boundary and a multi-output entry, and it should not be mixed into the reference case.

## Deployment evidence

**Unverified.** The reference configuration — a dedicated plant converting pipeline natural gas to
feed-grade biomass — has **no** authorisation to sell on record in any jurisdiction examined here.
An earlier draft of this brief called it "authorised in two jurisdictions"; that was wrong. What the
sources actually establish is weaker, and of three different kinds: a *product definition* in EU feed
law, a *no-objection letter* on a US feed GRAS self-conclusion, and a *company-announced* Chinese feed
approval. See [Regulatory and food/feed status](#regulatory-and-foodfeed-status) for
what each instrument does and does not permit. None of them evidences a running plant.

- The plant built for this route is reported as **suspended** while technical upgrades are completed
  and further financing is sought, with one partner declining to renew a shareholder loan (4, 5).
  Product did reach the market: the same reporting describes shipments to local buyers after the
  ingredient's 2024 market entry (5).
- Another licensee is reported to operate a commercial-scale plant on the same chemistry (5). Its
  capacity, and the announced capacity of a much larger plant said to be due in 2028, are **OPEN**:
  both figures appear only in restricted secondary reporting and are not reproduced here.
- The size of the SCP market relative to fishmeal, the venture's revenue and losses, and the cost per
  tonne of SCP against fishmeal and soybean meal are all **OPEN** for the same reason. The trade
  article (5) restates them from an industry body, a stock-exchange announcement and World Bank data;
  each should be read at its originator before any of it is used.
- The earlier methanol route reached industrial operation and was then **shut down** on economics
  (3, "SCP from bacteria").
- The only openly licensed price anchor found for any SCP product is a yeast feed powder offered at
  roughly US$1,100–1,250 per ton, with a line capacity of 15,000 t/a (3, "Update on industrial
  production of SCP—players and capacities"). It is a different route and of 2017 vintage, so it
  bounds nothing about the methane case.

Taken together: the chemistry and the product are commercially real, the plants are few, recent and
unreliable, and at least two of the historically largest SCP ventures have been discontinued or
suspended. A process entry must state operating hours and capacity as **ASSUMED** and must not
present the route as steady commercial practice.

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
- **China, feed.** Approval for use in fish and shrimp feeds is **claimed by the producer** in its own
  announcement (8) and restated in trade press (5). No ministry document was read, so this brief
  records it as a company claim, not as verified authorisation.
- **Prohibition to carry forward:** cultivation on *n*-alkanes (1).

**No single instrument above authorises sale of the reference product.** A catalogue listing defines
what the material may be called and declared; a GRAS no-objection records that the agency has no
questions about someone else's safety conclusion, for one species at one inclusion rate; a company
announcement is not a regulatory record at all. Any later entry that needs saleability must obtain the
authorising act itself.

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
| `processes/asu-1` | Oxygen supplier under option (b) of the aeration note. Under the reference option (a) the entry draws ambient air instead and this link does not apply |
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
7. Primary sources for the figures this brief moved to OPEN rather than take from restricted trade
   press: plant capacities and output, SCP market size against fishmeal, and production cost and
   price per tonne. The originators named in register entry 5 are where to start.

## Recommendation

The narrowed brief answers the issue's question: the commercial feedstock is natural gas, the saleable
product is dried inactivated methanotroph biomass at **at least 68 % crude protein and at most 10.5 %
moisture** (2) sold into aquaculture feed, and the boundary runs from gas receipt to packed powder.
**Deployment of that configuration remains unverified**, and the deployment evidence found is the main
argument against opening a process folder now: the plant built for this route is suspended, the route's
predecessor was shut down on economics, and no instrument found authorises sale outright. Reviewers should decide between (a) holding SCP at discovery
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
   [doi:10.3389/fmicb.2017.02009](https://doi.org/10.3389/fmicb.2017.02009), CC BY 4.0. The only
   openly licensed source used for numbers here. Sections read, by their own headings, with what each
   supplied:
   - *"SCP from fungi"*, including **Table 2** ("Recent reports of fungal protein content produced
     from specific substrates"): the yeast protein contents of about 29–56 %, the fungal nucleic-acid
     content of 7–10 %, and the 1970s *Yarrowia lipolytica* pilot plant of up to 100 kt/a on refinery
     *n*-paraffins.
   - *"SCP from bacteria"*, with **Table 3** ("Recent reports of bacterial protein content on specific
     substrates…"): the Pruteen history, its methanol substrate and its protein content of up to 70 %.
   - *"Nucleic acid removal in single cell protein products"*: the alkali treatment and the hold at
     65 °C and pH 7.5–8.5 that brought RNA below 2 % while protein stayed near 50 %, for the
     Pekilo-process organism.
   - *"Update on industrial production of SCP—players and capacities"*, with **Table 4** ("Industrial
     establishments involved…", which lists company, organism, substrate and references but **no**
     capacity column): the facility of up to 20,000 t/a planned in the USA in 2017 for the
     methanotroph technology (the article does not say it was built, and does not refer to the plant
     later built in China), the yeast line capacity of 15,000 t/a and the yeast powder price of
     US$1,100–1,250 per ton.

   Not used: the patent tables (Tables 5–8) and the algae sections.
4. Protein Production Technology International, "Adisseo declines to renew Calysseo shareholder loan
   as FeedKind plant remains suspended", 30 June 2026,
   [proteinproductiontechnology.com](https://www.proteinproductiontechnology.com/post/adisseo-declines-to-renew-calysseo-shareholder-loan-as-feedkind-plant-remains-suspended).
   Trade press, all rights reserved. Used only for the qualitative facts that the plant is suspended
   pending technical upgrades and that the shareholder loan was not renewed. It restates a Shanghai
   Stock Exchange announcement, which is the primary document and **was not read**; the loan amount and
   the venture's reported revenue and loss are therefore **OPEN** and are not reproduced here.
5. International Aquafeed, "Single-cell protein struggles to scale despite soaring fishmeal prices",
   [aquafeed.co.uk](https://www.aquafeed.co.uk/single-cell-protein-aquafeed-fishmeal-prices/).
   Trade press, all rights reserved. Used here **only for qualitative facts** — that one plant is
   suspended, that another licensee operates at commercial scale, that a larger plant is announced,
   and that SCP remains a small share of the fishmeal market.

   **Restricted figures, deliberately not reproduced (all OPEN above).** This article is where a later
   author will find, and must verify at the originator, each of: the operating licensee's plant
   capacity and the announced capacity and date of the Saudi plant (attributed to a company
   statement); world SCP output for aquafeed in 2025 and the fishmeal supply forecast it is compared
   with (attributed to the Centre for Feed Innovation and IFFO); production-cost ranges per tonne for
   methane-fed and off-gas systems and the energy and capital shares within them (Centre for Feed
   Innovation); fishmeal and soybean-meal prices and the Peruvian quota landed (World Bank data and
   Peru's Ministry of Production); minimum selling prices from two techno-economic analyses; and a
   rainbow-trout feeding trial's inclusion rates and digestibility. None of these numbers is carried
   into this brief, because none was traceable to an openly licensed or primary document from here.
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
this brief leaves OPEN. It was **not read here**; the issue comment reports its inventory as being per
kilogram of contained protein rather than per tonne of product, and its own table and section
locators should be recorded by whoever reads it.

**Locator convention used above.** Legislation is cited by entry number and note letter, the FDA letter
by page, and the one journal article by its printed subsection heading plus table number. Where a
source was not opened, that is stated instead of a locator; no locator in this brief refers to a page
that was not read.
