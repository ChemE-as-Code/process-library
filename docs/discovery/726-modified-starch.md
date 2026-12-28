# Modified starch: acetylated distarch adipate

Discovery brief for [#726](https://github.com/ChemE-as-Code/process-library/issues/726),
tracked under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
Hand balance for scoping, unreviewed. No process ID is reserved and maturity is
not assessed. Letters in brackets point to the source register. A number without
a source is marked **ASSUMED** or **OPEN**, or is calculated here.

## Route choice

"Modified starch" is a family of products with different reagents and effluents, so
the first flowsheet needs one grade. Take **acetylated distarch adipate (E 1422)**,
made in a granular aqueous slurry with acetic anhydride and a little adipic acid.

- An open document gives reagent charge, solids, pH, temperature and a *measured*
  degree of substitution (DS) for the same samples [W]. A reagent efficiency can
  therefore be calculated instead of assumed.
- Identity and substitution limits are fixed by law [E, F], which bounds the product.
- Every reagent already has a library producer (see [Library context](#library-context)).
- One reactor does cross-linking and stabilisation, followed by the washing and drying
  train that the other slurry grades also need.

This differs from the etherification suggested in the issue. Hydroxypropyl and cationic
grades remain good second variants once the shared finishing train exists.

| Other route | Treatment |
| --- | --- |
| Acetylated starch, E 1420 | Variant: same plant without adipic acid |
| Acetylated distarch phosphate, E 1414 | Variant: phosphorus oxychloride cross-linking before acetylation, conditions in [U] |
| Hydroxypropyl starch and its distarch phosphate, E 1440 and E 1442 | Variant: propylene oxide, different hazards and by-product glycols |
| Hypochlorite-oxidised starch | Variant: chloride effluent and soluble starch loss instead of acetate |
| Cationic starch for paper | Separate entry: non-food grade, different reagent and customer |
| Graft copolymers, thermoplastic starch | Separate entries: polymer processes |
| Dextrins | [#727](https://github.com/ChemE-as-Code/process-library/issues/727) |

**Physical modification** (pregelatinising by drum or extruder, annealing, heat-moisture
treatment) and **enzymatic modification** are **out of scope**. They share neither the
reactor nor the salt-bearing effluent. Pregelatinised E 1422 is a finishing variant.

## Product identity

E 1422 is starch cross-linked with adipic anhydride and esterified with acetic anhydride.

| Property | EU limit [E] | Reference case, calculated below |
| --- | ---: | ---: |
| Acetyl groups, dry basis | ≤ 2.5 % | 1.49 % |
| Adipate groups, dry basis | ≤ 0.135 % | ≤ 0.121 % (all adipic acid bound) |
| Loss on drying, cereal starch | ≤ 15.0 % | 12 % (**ASSUMED**) |
| Loss on drying, potato / other starch | ≤ 21.0 % / ≤ 18.0 % | not used |
| Sulphur dioxide, modified cereal starch, dry basis | ≤ 50 mg/kg | **OPEN**, set by the feed |

The adopted 2012 text also limits arsenic, lead and mercury. The current EU consolidated
text could not be opened in this pass: **check later amendments before using any limit.**

The US rule [F] allows up to 0.12 % adipic anhydride together with acetic anhydride, and
up to 2.5 % acetyl groups in the product. The reference charge of 0.125 % adipic *acid*
equals 0.125 × 128.13 / 146.14 = 0.110 % as anhydride. The 0.25 % and 0.375 % charges
also tested in [W] equal 0.219 % and 0.329 %, above that figure.

## Boundary

**Feed: washed native starch slurry, before the native starch dryer.** The brief for
[#725](725-native-starch-extraction.md) offers slurry or dry powder. The reaction runs in
water, so a dry feed would be dried, wetted and dried again. That suits an integrated
site. A stand-alone modifier buys powder: keep that as a variant, with a slurrying step
and the burden of the first dryer.

| Item | In or out |
| --- | --- |
| Maize wet milling, starch refining | Out, upstream in #725 |
| Slurry receipt, solids and temperature adjustment | In |
| Reagent mixing, semi-batch reaction with caustic dosing | In |
| Neutralisation, dewatering, washing, drying, milling and sieving | In |
| Dust collection on dryer and mill | In |
| Wastewater treatment | Out: raw effluent crosses the gate. Decide before any LCA use |
| Packaging, distribution, reagent manufacture | Out |

Functional unit: **1 t of dry modified starch, bound groups included**, at the mill outlet.
Saleable powder is 1 / (1 − w) t at moisture fraction w. The feed grade is regular maize
as in #725. Waxy maize is the preferred base in [B] and would need its own feed specification.

## Reported conditions

| Quantity | Value | Source |
| --- | --- | --- |
| Slurry solids | 40 % w/w, range 35–40 % | [W] p. 10 l. 11, p. 8 l. 20 |
| Slurry density, second source | 20–22 °Bé | [B] p. 3 l. 10 |
| Reaction pH | 8–8.5 by caustic addition | [W] p. 10 l. 12–15, [B] p. 3 l. 11–13 |
| Temperature | 25–30 °C, or 20–40 °C | [W] p. 10 l. 13, [B] p. 3 l. 10–13 |
| Time | 15 min after reagent addition (addition time not given), or 45–60 min overall | [W] p. 10 l. 14–15, [B] p. 3 l. 12 |
| Acetic anhydride, on dry starch | 5.04 % (sample 8). Preferred 3–7.5 % | [W] p. 11, Table 1; [B] p. 2 l. 44–45 |
| Adipic acid, on dry starch | 0.125 % (sample 8). Generally up to 0.12 % | [W] p. 11, Table 1; [B] p. 2 l. 43–44 |
| Acetyl DS reached | 0.057 (sample 8) | [W] p. 12, Table 2 |
| Final pH | 6.0, or 5.5 with hydrochloric acid | [W] p. 10 l. 15–16, [B] p. 3 l. 14–15 |
| Caustic strength | 3 % solution, dosed with the anhydride | [U] col. 2 l. 20–24 |
| Separation and drying | Centrifuge, wash, flash dry | [B] p. 3 l. 15 |
| Commercial wash train | Three centrifuges in series, then a filter wheel | [U] col. 2 l. 36–42, col. 4 l. 48–50 |
| Ash after washing | Below 0.20 %, preferably below 0.15 % | [U] col. 2 l. 33–36 |

Limits of this evidence:

- [W] uses **tapioca**. Applying its efficiency to maize is **ASSUMED**.
- Its DS was measured by saponification *after* a further oil, hypochlorite and heat
  treatment that is not part of this route (p. 11 l. 3–24). Any acetyl lost there would make
  the calculated efficiency low. The titration also counts adipate esters, at most
  2 × 8.55 = 17 mol against 351 mol acetyl per 1,000 kg starch, which makes it up to 5 % high.
- [U] is a commercial-scale example for the phosphate-cross-linked relative. Its
  acetylation and washing are transferred by analogy (**ASSUMED**). There the anhydride
  is added over about 4 h, far longer than in [W] and [B].
- [U] recommends slurry pH 7–9 before drying to avoid acetic off-odour, against 5.5–6
  in the other two. The final pH is **OPEN**.

## Reagent efficiency

Efficiency = bound acetyl / anhydride charged, with one acetyl available per anhydride.
Molar masses in g/mol: anhydroglucose unit 162.14, acetic anhydride 102.09, adipic acid 146.14.

- Charge = 0.0504 × 162.14 / 102.09 = 0.0800 mol per mol anhydroglucose.
- Efficiency = 0.057 / 0.0800 = **71 %** for sample 8.

| Anhydride charge [W] | Actual DS, three samples [W] | Efficiency, calculated | Acetyl on dry product, calculated |
| ---: | ---: | ---: | ---: |
| 2.52 % | 0.027–0.028 | 67–70 % | 0.71–0.74 % |
| 5.04 % | 0.055–0.058 | 69–72 % | 1.44–1.52 % |
| 7.56 % | 0.080–0.083 | 67–69 % | 2.08–2.16 % |

Efficiency is nearly flat over the range, so a fixed value is adequate for a first model.

## Balance per tonne

Basis: 1 t dry product, sample 8 charges. **ASSUMED**: no starch loss, pure feeds, all adipic
acid bound as the cross-link, acetic acid p*K*a 4.76, HCl supplied at 33 %, and caustic counted
only for the acid released. The balance omits caustic for the first rise to pH 8 and any
native ash.

**Reaction.** Per 1,000 kg dry starch:

- Anhydride 50.4 kg = 493.7 mol. Bound acetyl 0.057 × 1,000,000 / 162.14 = 351.5 mol.
- Free acetate = 2 × 493.7 − 351.5 = 635.8 mol, matched by 635.8 mol NaOH = 25.43 kg.
- Dry product = 1,000 + 351.5 × 0.04204 + 8.55 × 0.11011 = 1,015.72 kg. All figures below
  are divided by 1.01572.
- HCl from pH 8 to 6.0 protonates 1 / (1 + 10^(6.0 − 4.76)) = 5.4 % of the acetate.

| Reactor, kg per t dry product | In | Out |
| --- | ---: | ---: |
| Dry starch | 984.52 | |
| Acetic anhydride | 49.62 | |
| Adipic acid | 1.23 | |
| Sodium hydroxide, 100 % | 25.04 | |
| Hydrogen chloride, 100 % | 1.24 | |
| Slurry water at 40 % solids, 984.52 × 60 / 40 | 1,476.78 | |
| Water with 3 % caustic, 25.04 × 97 / 3 | 809.59 | |
| Water with acid | 2.48 | |
| Dry modified starch | | 1,000.00 |
| Sodium acetate | | 48.55 |
| Acetic acid | | 2.05 |
| Sodium chloride | | 1.99 |
| Water, including 9.06 net from reaction | | 2,297.93 |
| **Total** | **3,350.50** | **3,350.52** |

The 0.02 kg difference is rounding.

**Washing and drying.** No source gives a wash ratio. **ASSUMED**: cake at 40 % moisture (the
value assumed for the library's native starch), reslurry to 40 % solids with fresh water,
ideal mixing, no counter-current reuse.

- Cake holds 1,000 × 40 / 60 = 666.7 kg liquor. The first filtrate is 2,350.5 − 666.7 = 1,683.8 kg.
- Each wash adds 1,500 − 666.7 = 833.3 kg water and dilutes the liquor by 666.7 / 1,500 = 0.444.
- Residual sodium, expressed as sodium carbonate ash on dry product, falls from 0.94 % to 0.42 %,
  0.19 % and 0.08 % after one, two and three washes. The 0.15 % target in [U] needs **three washes,
  2,500 kg water**.
- Dryer evaporation to 12 % moisture = 666.7 − 1.3 residual solutes − 136.4 = **529 kg**.

| Whole boundary, kg per t dry product | In | Out |
| --- | ---: | ---: |
| Reactor feeds, from above | 3,350.5 | |
| Wash water | 2,500.0 | |
| Powder: 1,000 dry starch, 136.4 water, 1.3 residual solutes | | 1,137.7 |
| Dryer vapour | | 529.0 |
| Effluent: 4,132.6 water, 51.3 solutes | | 4,183.8 |
| **Total** | **5,850.5** | **5,850.5** |

**Effluent load, calculated.** Acetate is the main organic: 626.0 mol × 0.064 kg O₂/mol ×
0.975 washed out = **39 kg theoretical oxygen demand per t**, with about 14.0 kg sodium and
1.2 kg chloride. Dissolved starch would add to it and is **OPEN**.

What moves the result:

- **Caustic strength.** At 8 % the caustic brings 288 kg water instead of 810, but risks local
  gelatinisation. This is as important for effluent volume as one wash.
- **Counter-current washing** cuts fresh water. The single-pass figure is an upper estimate.
- **Adipic acid not bound** leaves as sodium adipate, at most 1.6 kg/t, and takes 0.67 kg/t more NaOH.

A European industry eco-profile published in 2001 [P] reports 20 g sodium plus potassium and 9 g
chloride per kg of modified starch, cumulative and averaged over all grades. The sodium load here
has the same order of magnitude. The chloride differs because other grades use chlorinated
reagents or different acids (our inference). The figures are not a validation.

## What the sources do not give

- **Steam and fuel** for the dryer, and any slurry heating or cooling. The library's native starch
  entry has an ASSUMED dryer heat that may serve as a placeholder.
- **Electricity** for agitation, centrifuges, vacuum, dryer fan and mill.
- **Starch losses**: solubles in the filtrate, fines in the wash water and dust to the filters.
- **Wash ratio**, cake moisture, number of counter-current stages and water reuse.
- **Heat of reaction**, dosing profile and batch cycle time at plant scale.
- **Adipate uptake** in sample 8, and the DS before the extra treatment in [W].
- **Effluent treatment**, measured oxygen demand and sludge.

## Library context

A search of `coverage.yaml`, `processes/`, `chemicals/` and `lci/` for modified, oxidised, cationic
and acetylated starch finds **no producer and no background activity**.

| Item | Relation |
| --- | --- |
| Native starch [#725](725-native-starch-extraction.md) | Feed, handed over once, as slurry |
| `starch-maize-wet-milling` in `lci/open/chemicals-organics-b3.yaml` | Nearest proxy. It is dry **native** starch, a screening estimate with ASSUMED energy. It includes the first dryer, so it overstates a slurry feed, and it leaves out all modification |
| `thermoplastic-starch` in `lci/open/polymers.yaml` | Different product, not a proxy |
| Dextrins [#727](https://github.com/ChemE-as-Code/process-library/issues/727) | Sibling product by dry heat and acid, no exchange |
| [Maltodextrin](728-maltodextrin.md), [glucose syrup](729-glucose-syrup-dextrose.md) | Siblings competing for the same slurry |
| `acetic-anhydride-1`, `adipic-acid-1`, `chlor-alkali-1`, `hydrogen-chloride-1` | Reagent suppliers |
| `phosphorus-oxychloride-1`, `propylene-oxide-1`, `sodium-hypochlorite-1` | Reagents of the variants |

## Hazards

- **Dust explosion** in drying, milling and powder handling: **Not assessed**. Obtain powder-specific
  test data before choosing protection.
- **Acetic anhydride** is a flammable, corrosive liquid. The harmonised EU classification rates it
  harmful by inhalation, and some companies notify it as toxic or fatal by inhalation [H]. It also
  hydrolyses in the slurry. Loss of agitation or pH control with accumulated reagent is a scenario
  to study: **Not assessed**.
- **Caustic and hydrochloric acid** handling, and gelatinisation of the batch on local overdosing:
  **Not assessed**.

## Next deliverable

A Tier 2 concept process with a semi-batch reactor at fixed efficiency (0.71, range 0.67–0.72), then
a counter-current wash train and a flash dryer. Before balancing it:

1. Agree the slurry handover (solids, SO₂, protein) with the #725 process.
2. Find a measured wash ratio, cake moisture and starch loss for a slurry-modified starch.
3. Find open dryer heat and electricity data, or carry them as marked assumptions.
4. Confirm the current EU specification and choose the final pH.

## Source register

Facts are restated in our own form. No text, table or figure is reproduced from any source.
"No open licence identified" means that we looked for one in the document and on the publisher's
pages and found none. From such a source we take only single facts, restated independently.

**Patent expiry is not a copyright licence.** Expiry ends the right to exclude others from using the
invention. It says nothing about who may copy the text or drawings. Reuse terms and patent
status are therefore recorded separately for [W], [B] and [U]. Neither is a freedom-to-operate opinion.

| Source | Reuse terms | What we take |
| --- | --- | --- |
| [W] | **No open licence identified.** The [WIPO terms](https://www.wipo.int/en/web/patentscope/data/terms_patentscope) provide PATENTSCOPE data for public information and bar its sale or sublicensing without permission. We read the Google Patents copy, not PATENTSCOPE | Restated facts only |
| [B] | **No open licence identified** for the specification. The [EPO website terms](https://www.epo.org/en/terms-and-conditions-use-website-european-patent-office-0) (6.1, 6.6) exempt official publications from their copyright claim without licensing them, and require written consent for third-party content | Restated facts only |
| [U] | [USPTO terms](https://www.uspto.gov/terms-use-uspto-websites): patent text and drawings are typically not subject to copyright restrictions, except under a notice allowed by 37 CFR 1.71(d) and (e) and 1.84(s). No such notice was found in the machine-read text | Restated facts only |
| [E] | © European Union. Reuse allowed, commercial or not, under [Commission Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj) and the [EUR-Lex copyright notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html). We acknowledge the source and keep its meaning. legislation.gov.uk states that its EUR-Lex content is reused under the same Decision | Limits, restated |
| [F] | US federal regulation: no copyright under [17 U.S.C. § 105](https://www.law.cornell.edu/uscode/text/17/105). The [publisher's own additions](https://www.law.cornell.edu/lii/terms/documentation) are CC BY-NC-SA 2.5 and are not used | Limits, restated |
| [P] | **No open licence identified.** The PDF has no licence statement and the publisher's website says "All Rights Reserved" | Two restated figures, for comparison only |
| [H] | No single licence. PubChem's operator [NCBI](https://www.ncbi.nlm.nih.gov/home/about/policies/) places no restriction of its own on the data, but cannot grant rights held by contributors. Terms therefore follow the contributor, see below | Hazard classes, restated |
| Repository files named under Library context | CC BY 4.0 | Context |

The two contributors used for [H]:

- **Harmonised EU classification**, Regulation (EC) No 1272/2008: EU legal text, reusable on the same
  terms as [E]. It supports flammable, corrosive and harmful by inhalation.
- **Notified classifications**, European Chemicals Agency (ECHA). The
  [ECHA legal notice](https://echa.europa.eu/legal-notice), read in an archived copy of 1 January 2026,
  allows commercial and non-commercial reuse if ECHA is acknowledged and the meaning is kept. It excludes
  third-party material and substantial parts of databases. The older notice attached to the PubChem
  record allows non-commercial use only. We therefore do not rely on it as an open licence: only the
  fact that some notifiers classify inhalation more severely is restated.
  Source: European Chemicals Agency, http://echa.europa.eu/.

Documents read:

- **[W]** [WO 2021/086273 A2](https://patents.google.com/patent/WO2021086273A2/en), printed pp. 7–12,
  Experiments 1 and 2, Tables 1 and 2. Patent status: published application, national status
  not checked.
- **[B]** [EP 0 143 643 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0143643NWB1/document.pdf),
  pp. 2–3. Patent status: filed 1984, so beyond the 20-year term. A later B2 text exists and was
  not compared.
- **[U]** [US 4,238,604](https://patents.google.com/patent/US4238604A/en), cols. 2–4, Example III.
  Patent status: expired.
- **[E]** European Commission,
  [Regulation (EU) No 231/2012](https://www.legislation.gov.uk/eur/2012/231/pdfs/eur_20120231_adopted_en.pdf),
  Annex, E 1422, OJ L 83, 22.3.2012, p. 287, as adopted. Read on legislation.gov.uk, whose UK version
  was revoked on 1 April 2025. For EU law use [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2012/231/oj).
- **[F]** [21 CFR 172.892(d)](https://www.law.cornell.edu/cfr/text/21/172.892), food starch-modified,
  esterification.
- **[P]** Association des Amidonneries de Céréales,
  [Eco-profile of starch and related products, summary report](https://starch.eu/wp-content/uploads/2008/12/Summary-report-eco-profile-2000.pdf),
  January 2001, p. 5, Table 4. Not used in the balance.
- **[H]** [PubChem, acetic anhydride, CID 7918](https://pubchem.ncbi.nlm.nih.gov/compound/7918), GHS
  classification section: the entries from Regulation (EC) No 1272/2008 and from ECHA.

Scope pointers, no values used. No open licence was identified for any of them:

- [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.koe00055), named in the issue. Proprietary,
  not accessed.
- [Ullmann's, Starch](https://doi.org/10.1002/14356007.a25_001.pub4), section 9. Proprietary, not
  accessed. Only the issue's own scope notes were read, to list the routes.
- [Starch Europe introduction, 2021](https://starchinfood.eu/wp-content/uploads/2021/01/Starch-Europe-Basic-Introduction-2021.pdf),
  slide 7. Confirms that modified starches are commercial food ingredients in the EU. The PDF has no
  licence statement. Only this one fact is restated.
