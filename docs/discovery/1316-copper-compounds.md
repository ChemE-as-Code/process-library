# Copper compounds: cupric oxide from scrap copper, oxygen and ammonia

**Unreviewed discovery brief** for [#1316](https://github.com/ChemE-as-Code/process-library/issues/1316) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).
Calculation maturity and review: not assessed. No process ID is reserved.

**Proposal: model technical cupric oxide (copper(II) oxide, CuO), made by oxidising scrap copper with oxygen in hot
ammonia solution in one closed, stirred vessel, then filtered and dried.** Ammonia dissolves the copper, oxygen turns
it into solid oxide, and the liquor returns to the next batch. A Hickson Corporation patent gives a manufacturing recipe
up to the filter cake [1, Example 5]; the dryer is our addition. **A plant that runs this route is OPEN.**

One tonne of saleable dry product takes **804 kg of scrap at 99% copper and 198 kg of oxygen** (*calculated* below, with
1% of the copper **ASSUMED** to stay unreacted). Three results shape a model:

- **The product must be dried.** Undried cake holds only about 84% CuO. The reference grade is 98.6% of the product as
  shipped, and the balance meets it only with at most 0.27% moisture.
- **The filter cake sets the reagent use.** Ammonia and sulfate leave with the liquor held in the cake, about 3.5 kg of
  ammonia per tonne of product at the recipe's ammonia ratio. Most of that ammonia then leaves in the dryer vapour.
- **The scrap grade sets the product grade.** Scrap at 99% copper just meets the 98.6% grade. Scrap at 97% meets it only
  if about two thirds of the impurities are removed.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
our arithmetic, and **OPEN** what we could not source. Tonnes are metric.

## Which compound?

Copper sulfate ([brief #1114](1114-copper-sulfate.md)) and copper(I) chloride (`copper-i-chloride-1`) are already
covered and were left out.

| Candidate | What the sources show | Decision |
| --- | --- | --- |
| **Cupric oxide, CuO** | Wood preservatives are named as one of its largest uses [1, col. 1]. Technical grades from two makers are registered in the USA [2, 3]. The recipe gives reagent ratios, temperature, pressure and slurry strength [1, col. 10] | **Selected.** One reaction step, a closed liquor loop, and the most complete open recipe found |
| Cuprous oxide, Cu₂O | Used in antifouling paint and as a fungicide. Industry mostly used furnaces or electrolysis [4, col. 1]. An ammonia route has a worked example of 1.6 tons of copper per day [5, col. 7–10] | Second choice. The product must be protected from further oxidation, for example by drying under inert gas [4, col. 2] |
| Copper hydroxide, Cu(OH)₂ | Mainly a fungicide ingredient [6, col. 1]. Can be made from scrap at 0–40 °C with little ammonia; examples run 6–20 h on a small scale [6, col. 1–4] | Later variant. It can turn into CuO unless stabilised [7, col. 1], so product stability adds a second problem |
| Copper oxychloride, 3Cu(OH)₂·CuCl₂·xH₂O | Seen here only as a feed for copper hydroxide [7, col. 1–2]. No open recipe with a yield was read | Rejected for now. Yield, scale and chloride waste are **OPEN** |

## Product and functional unit

**Functional unit: 1,000 kg of saleable technical cupric oxide, dried, at least 98.6 wt% CuO as shipped, bagged at the
plant gate.**

| Item | Value | Source |
| --- | --- | --- |
| Identity | Cupric oxide, CuO, CAS 1317-38-0 | [2, PDF p. 3] |
| Copper in pure CuO | 79.9 wt% | *Calculated* |
| **Reference grade** | 98.6 wt% CuO, stated as 78.8 wt% copper | American Chemet label [2, PDF p. 3] |
| Second grade | 98.9 wt% CuO, stated as 79.0 wt% copper | ADCHEM label [3, PDF p. 3] |
| Product modelled here | 98.7 wt% CuO, 78.8 wt% copper, 0.2 wt% moisture | *Calculated*; moisture **ASSUMED** |
| Mean particle size | Preferably 10–20 µm, which filters well and makes little dust | [1, col. 9] |

**The assay applies to the product as shipped.** Each label lists cupric oxide and other ingredients that add up to
100.0% of the product [2, PDF p. 3; 3, PDF p. 3]. Neither states a dry basis, so we count moisture among the other
ingredients. Both copper contents agree with the assays (*calculated*: 78.8% and 79.0%).

**Why the filter cake is not the product.** The patent bags its oxide after filtration and mentions no dryer
[1, col. 10]. At 15% water that cake holds 83.8% CuO (*calculated*), far below either grade. We found no published grade
for wet cake. It is therefore an intermediate here, and selling it is **OPEN**.

The labels do not say how the oxide was made. Limits for lead, iron, nickel, zinc and moisture are **OPEN**.

## Route decision

| Route | Evidence of scale | Decision |
| --- | --- | --- |
| **A. One-vessel oxidation in ammonia with ammonium sulfate** | Bench tests, a 10 US gal pilot autoclave and a batch manufacturing recipe [1, Examples 2, 4 and 5]. Operating plant, output and dates **OPEN** | **Selected** |
| B. Leach with ammonia and ammonium carbonate, then decompose the liquor with hot gas | A worked example at 1.6 tons of copper per day, for cuprous oxide [5, col. 7–10]. Cupric oxide is named as another possible product [5, col. 7]. Operation **OPEN** | Rejected as reference: it evaporates all the liquor, not only the cake water |
| C. Heat copper powder in air, or spray molten copper into oxygen-bearing gas | Named as commercial methods [1, col. 1]. Furnaces were the usual industrial basis in 1969 [4, col. 1] | Best proven in kind, but no open yield, energy or dust data found. **Keep as the comparison case** |
| D. Decompose copper hydroxide, carbonate or sulfate by heat | Named as commercial methods [1, col. 1] | Rejected. A copper salt must be made first |

**Why A beats B on energy.** The example of route B sends 1,460 lb/h of liquor to the hot reactor and returns
1,140 lb/h of water from the absorber, for 180 lb/h of solids with 88.3% copper [5, col. 8–10]. That is 7.2 kg of
water per kg of copper, or **5.7 t per tonne of CuO** at the same copper content. Evaporating it takes about 13 GJ
(*calculated*; 2.26 GJ/t of water **ASSUMED**). Route A precipitates the oxide in the liquor and filters it off. Its dryer
evaporates only the cake water, 0.17 t per tonne of product.

**What supports A as a business.** Koppers states that its plant in Hubbell, Michigan, turns scrap copper into basic
copper carbonate for wood preservatives [8]. This shows scrap feeding a related product. It is not evidence for route A.
A Montana air permit for American Chemet, an oxide maker, may show how that company works, but the server did not
respond: **OPEN**.

## Boundary

| Zone | Content |
| --- | --- |
| **Purchased** | Scrap copper, oxygen, aqueous ammonia, sulfuric acid, make-up water, steam, dryer heat, power, cooling water, bags |
| **Inside** | Charging, oxidation, cooling, vent scrubbing, screening, vacuum filtration, filtrate tank and recycle, drying, dryer vapour and dust treatment, bagging |
| **Outside** | Scrap collection and chopping, oxygen and reagent manufacture, wood preservative manufacture and use |
| **Co-product** | None. Screen oversize returns to the scrap trade without credit |
| **Wastes** | Dryer vapour with ammonia, scrubber liquor, any liquor purge or cake wash, floor wash, dust, spent filter cloth |

**Copper source.** The base feed is bought No. 1 scrap, about 99% copper [1, col. 4]. The library has no scrap entry
yet, so its supply data are **OPEN**. Pure metallic copper also works [1, col. 4], so cathode from `copper-sx-ew-1`
is a clean alternative: about 803 kg per tonne of product at the same 1% loss (*calculated*, as 100% copper). It would
bring the burden of primary metal.

**Other links.** Oxygen can come from `asu-1` and acid from `sulfuric-acid-1`. `ammonium-hydroxide-1` makes 25%
aqueous ammonia, while the recipe uses 29%. Both work if the make-up water is adjusted. Brief #1114 uses
the same scrap to make copper sulfate. The two are parallel users of copper; neither feeds the other here.

## Process outline

1. **Charge.** Copper pieces, typically ⅛–½ inch (3–13 mm) [1, col. 5], then recycled filtrate, ammonia and acid.
2. **Start.** Steam heats the batch to 95 °C, then oxygen is fed [1, col. 10].
3. **Oxidise.** The vessel is held at 100–125 °C until oxygen uptake stops, then cooled to 50 °C [1, col. 10].
4. **Vent and screen.** Gas goes to a scrubber. A vibrating screen removes unreacted pieces [1, col. 10].
5. **Filter.** A rotary vacuum filter separates the oxide. Filtrate goes back to step 1 [1, col. 10].
6. **Dry and bag.** Our addition, **ASSUMED**: an indirectly heated dryer takes the cake from 15% to 0.2% water. Its vapour
   goes to the scrubber and its dust to a filter. Dryer type, temperature and performance are **OPEN**.

| Condition | Value | Source |
| --- | --- | --- |
| Pressure | 20–50 psig (1.4–3.4 bar gauge) | [1, Table 5] |
| Ammonia to copper | 0.25 mol/mol | [1, Table 5] |
| Sulfuric acid to copper | 0.03 mol/mol; forms ammonium sulfate in the liquor | [1, Table 5; col. 8] |
| Slurry at the end | About 26% CuO | [1, col. 10] |
| Reaction time | 90–145 min in the pilot vessel, with ammonium acetate instead of sulfate | [1, Table 4] |

**Why ammonium sulfate.** In bench tests it raised the rate 2.7 to 5.5 times over ammonia alone; ammonium carbonate
gave only 1.5 times [1, Tables 2 and 3]. It also dissolved less lead than the acetate [1, Table 1].

**The ammonia ratio is not settled.** The recipe uses 0.25 mol per mol of copper, but the patent also mentions a
production embodiment at about 3 [1, col. 5]. The bench rates above were measured at about 2.2 (*calculated* from
[1, col. 6]). Whether the same gain holds at 0.25 is **OPEN**.

## Reaction

**Cu + ½ O₂ → CuO** [1, col. 5]

Ammonia first forms a soluble copper complex. Heat breaks it, releasing the oxide and the ammonia [1, col. 5]. Water
and ammonia are therefore not consumed.

**Reading the oxygen figure.** Table 5 lists oxygen as 1.0 mol per mol of copper. We read this as oxygen *atoms*,
since the patent elsewhere calls 48 g of oxygen "3 moles" [1, col. 6]. Read as O₂, it would mean twice the oxygen
the reaction needs.

## Screening balance per 1,000 kg of product

### Case 1: stoichiometry only, 1,000 kg of pure CuO

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Copper | 798.9 | CuO | 1,000.0 |
| Oxygen | 201.1 | | |
| **Total** | **1,000.0** | **Total** | **1,000.0** |

Copper in and out: 798.9 kg. All values are *calculated*, with pure feeds and full conversion.

### Case 2: patent recipe with losses and drying, 1,000 kg of saleable product

**No source gives a measured yield.** The patent only implies full conversion, by listing 1.0 mol of CuO per mol of
copper [1, Table 5]. The losses here are our assumptions.

| Choice | Value | Status |
| --- | --- | --- |
| Scrap | 99% copper | [1, col. 4] |
| Copper left on the screen | 1.0% of the charge | **ASSUMED** |
| Scrap impurities | All end in the product as metal, without oxygen uptake | **ASSUMED** |
| Ammonia and acid charged | 0.25 and 0.03 mol per mol of copper charged, recycle included | [1, col. 10]; ammonia counted as total ammonia, **ASSUMED** |
| Make-up reagents | 29% ammonia, 93.2% sulfuric acid | [1, col. 10] |
| Slurry | 26 wt% CuO, counting all solids and liquor | [1, col. 10]; basis **ASSUMED** |
| Cake | 15 wt% water, the patent's upper limit; no washing | [1, col. 9]; value **ASSUMED** |
| Product moisture | 0.2 wt% | **ASSUMED**; must stay at or below 0.27% to reach 98.6% (*calculated*) |
| Drying | Sulfate stays in the product as ammonium sulfate; all other ammonia leaves with the vapour, not recovered | **ASSUMED** |
| Vent, purge, leaks and dust, including dryer dust | Zero in the table, amounts **OPEN** | **ASSUMED** |

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Scrap copper, 99% | 804.3 | **Saleable product** | **1,000.0** |
| Oxygen | 198.5 | – CuO | 986.7 |
| Aqueous ammonia, 29% | 12.0 | – scrap impurities | 8.0 |
| Sulfuric acid, 93.2% | 2.6 | – ammonium sulfate | 3.2 |
| Make-up water | 167.9 | – moisture | 2.0 |
| | | Water in the dryer vapour | 174.6 |
| | | Ammonia in the dryer vapour | 2.6 |
| | | Unreacted copper on the screen | 8.0 |
| **Total** | **1,185.2** | **Total** | **1,185.2** |

All values are *calculated*. The four rows marked "–" make up the product and are not added again in the total. Rows are
rounded, so sums can differ by 0.1 kg. Dryer air, if any, is left out on both sides.

| Check, kg | In | Out |
| --- | ---: | ---: |
| Total mass | 1,185.2 | 1,185.2 |
| Copper | 796.2 | 788.2 in CuO + 8.0 on the screen |
| Ammonia | 3.5 | 2.6 in vapour + 0.8 in ammonium sulfate |
| Sulfuric acid | 2.4 | 2.4 in ammonium sulfate |
| Water | 167.9 + 8.5 in ammonia + 0.2 in acid | 174.6 in vapour + 2.0 in product |

**The product holds 98.7% CuO as shipped**, just above the reference grade. It would miss the 98.9% second grade even
with no moisture, because the impurities and sulfate alone bring it to 98.87%.

**The dryer receives 1,177 kg of cake.** Copper dissolved in its liquor is counted as CuO, because no source gives the
concentration.

### The liquor loop

| *Calculated*, kg | In the vessel | Leaves with the cake | Returns as filtrate |
| --- | ---: | ---: | ---: |
| Water | 2,702.1 | 176.6 | 2,525.5 |
| Ammonia | 53.4 | 3.5 | 49.9 |
| Sulfate, as H₂SO₄ | 36.9 | 2.4 | 34.5 |

The cake removes 6.5% of the liquor per batch. This also acts as the only purge for soluble impurities such as zinc and
nickel. **Drier cake saves reagents**: at 10% water, make-up falls to 2.2 kg of ammonia and 1.5 kg of acid.
**More ammonia raises the loss steeply**: at 3 mol per mol of copper, the cake would carry off about 56 kg of ammonia
per tonne of product instead of 3.5 kg, with all other choices unchanged. The assay would then fall to 98.56%, just below
the grade.

Washing the cake lowers its ammonia but adds water to the loop [1, col. 5]. Beyond about 168 kg per tonne, the make-up
water in the table, wash water creates an effluent. Condensing the dryer vapour and returning it to the loop could
recover ammonia and most of the make-up water. It is not credited here.

### Grade and sensitivity

The assay below is for the product as shipped, with 0.2% moisture and the retained ammonium sulfate included.

| Scrap | Scrap needed, kg | Assay as shipped, all impurities kept | Meets 98.6%? |
| --- | ---: | ---: | --- |
| No. 1, 99% copper | 804.3 | 98.7% | Yes, narrowly |
| No. 2, 97% copper [1, col. 4] | 807.4 | 97.1% | Only if at least 65% of the impurities are removed |

All results are *calculated*. Impurities that pick up oxygen make both assays worse. Lead shows how much the liquor
matters: No. 2 scrap gave oxide with 440 to 14,600 ppm of lead, depending on the salt and the ammonia [1, Table 1].

If 3% of the copper stays unreacted instead of 1%, No. 1 scrap rises to 820.6 kg. Returning the oversize to the next
batch would recover most of it, but would also build up insoluble metals.

## Energy

**Measured steam, power and cooling are OPEN.** Three *calculated* figures give the direction:

- **Reaction heat: 1.9 GJ per tonne of product released**, from a formation enthalpy of −156.1 kJ/mol at 25 °C
  [9, p. 16].
- **Start-up heat: about 0.5 GJ per tonne** to warm 2.8 t of liquor from 50 to 95 °C (4.18 kJ/kg·K **ASSUMED**, metal
  and vessel left out).
- **Drying: about 0.4 GJ per tonne** to evaporate 175 kg of water (2.26 GJ/t **ASSUMED**). Heating the solids and dryer
  losses come on top and are **OPEN**.

Reaction heat exceeds start-up heat, so the reactor needs cooling overall and steam only to start each batch. The dryer
needs heat all the time. Whether reactor heat at 100–125 °C can supply it is **OPEN**. Stirring, the vacuum pump and
oxygen supply are probably the main power users.

## Emissions and wastes

| Stream | What it holds | Amount |
| --- | --- | --- |
| Reactor vent and scrubber | Ammonia, unused oxygen | **OPEN** |
| Dryer vapour | Water, ammonia, some copper oxide dust | 174.6 kg of water and 2.6 kg of ammonia before treatment (*calculated*, Case 2); dust **OPEN** |
| Copper-bearing water | Scrubber liquor, dryer condensate, floor wash, cake wash and any purge; copper ammonia complexes, sulfate | **OPEN**. Case 2 has no liquid effluent only because the dryer vapour is counted as vapour and the cake is not washed |
| Dust | CuO from drying, conveying and bagging | **OPEN**. The patent calls 10–20 µm particles large enough not to dust [1, col. 9], but does not test dried product |
| Screen oversize | Unreacted copper, insoluble metal | 8.0 kg of copper (**ASSUMED** loss), sent for recycling [1, col. 10] |
| Lead-bearing scale | Reported with ammonium acetate, and called hazardous waste [1, col. 7] | **OPEN** for the sulfate recipe |

The patent claims that one embodiment releases no waste [1, col. 3]. We treat that as a design aim, not as data.
Which US effluent limits apply is **OPEN**: the eCFR site refused automated access.

## Hazards to carry forward

**Not assessed.** An entry must cover at least:

- **Aquatic toxicity.** All three registered cupric oxide labels read here call the product toxic to fish and aquatic
  invertebrates [2, PDF p. 4; 3, PDF p. 3; 10]. Copper liquor, dust and wash water need containment. The EU
  classification is **OPEN**.
- **Ammonia with oxygen.** The vapour space must stay outside ammonia's flammable range [1, col. 5]. Limits in
  oxygen-rich gas are wider than in air, so this needs its own study.
- **Oxygen service.** Scrap may carry cutting grease [1, col. 4], which is a fire hazard under oxygen.
- **Hot, pressurised ammonia liquor**, including toxic releases during venting.
- **Runaway heating** if oxygen feed continues when cooling fails.
- **Copper oxide dust**, from the dryer and dry bagging. Labels warn of harm by inhalation and of eye irritation
  [2, PDF p. 3; 3, PDF p. 3].
- **Corrosion.** Ammonia with oxygen attacks copper alloys, which this process uses as its chemistry. Keep them out of
  valves and fittings.

## Data needed before a process entry

1. **Deployment:** a named plant using route A, with capacity and years of operation.
2. **Yield:** measured copper recovery and the split of impurities between screen, cake and liquor.
3. **Dissolved copper** in the filtrate at 50 °C, and the liquor purge.
4. **Losses** of ammonia at the vent, dryer and scrubber.
5. **Utilities:** steam, power, cooling and oxygen excess.
6. **Ammonia ratio and batch time with ammonium sulfate** at plant scale, for reagent use and vessel size.
7. **Product limits** for trace metals and moisture, and any grade sold as wet cake.
8. **Furnace route data**, so that route C can be compared fairly.
9. **Scrap supply data** in the library.
10. **Dryer data:** type, temperature, heat use, dust, final moisture and what happens to the ammonium sulfate.

## Recommendation

**Keep P3.** If an entry is built, use route A at concept level, with No. 1 scrap and a dryer. Treat ammonia ratio, cake
and product moisture, and copper loss as variables. Do not present it as proven industrial practice until item 1 is
closed. If a furnace plant with open data turns up first, choose route C instead.

## Source register

Read on 2026-12-31. Only facts and numbers are used, in our own words and tables.

| # | Source | What was read | Used for | Reuse terms |
| ---: | --- | --- | --- | --- |
| 1 | E. A. Pasek and C. R. McIntyre (Hickson Corporation), [US 5,492,681](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5492681), *Method for producing copper oxide*, 1996 | All text columns, from page images | Route, recipe, scrap grades | Patent; facts only |
| 2 | US EPA, [accepted label, Reg. No. 26883-23](https://www3.epa.gov/pesticides/chem_search/ppls/026883-00023-20181220.pdf), American Chemet, 20 December 2018 | Whole document | Reference grade, hazards | No licence stated; facts only |
| 3 | US EPA, [accepted label, Reg. No. 56248-1](https://www3.epa.gov/pesticides/chem_search/ppls/056248-00001-20191216.pdf), ADCHEM (Australia), 16 December 2019 | Whole document | Second grade, hazards | As 2 |
| 4 | J. E. Barker (Tennessee Corporation), [US 3,457,035](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3457035), 1969 | Columns 1–2 | Cuprous oxide, furnace practice | Patent; facts only |
| 5 | F. Acoveno, [US 3,647,423](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3647423), *Production of copper, nickel oxide and zinc oxide*, 1972 | Columns 5–10 | Route B | Patent; facts only |
| 6 | [US 4,944,935](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4944935), *Process for producing copper hydroxide*, 1990 | Columns 1–4 | Copper hydroxide | Patent; facts only |
| 7 | H. Ploss and J. Lehne (Norddeutsche Affinerie), [US 4,404,169](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4404169), *Process for producing cupric hydroxide*, 1983 | Columns 1–2 | Copper hydroxide and oxychloride | Patent; facts only |
| 8 | Koppers, [Hubbell plant page](https://www.koppers.com/company/locations/hubbell-plant) | Plant description | Scrap used for copper carbonate | No open licence found; facts only |
| 9 | R. A. Robie and B. S. Hemingway, [US Geological Survey Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf), 1995, printed p. 16 | Tenorite row | Reaction heat | US federal work, public domain in the USA |
| 10 | US EPA, [accepted label, Reg. No. 3008-117](https://www3.epa.gov/pesticides/chem_search/ppls/003008-00117-20120601.pdf), 1 June 2012 | Environmental hazards statement | Aquatic toxicity | As 2 |

**Leads not read, no value used:** Kirk-Othmer, *Copper Compounds*
([encyclopedia](https://doi.org/10.1002/0471238961)), and Ullmann's,
[*Copper Compounds*](https://doi.org/10.1002/14356007.a07_567.pub2). Both are named in the issue.

**Could not be reached, left OPEN:**

- Google Patents and FreePatentsOnline refused access; patents were read at the US Patent and Trademark Office.
- The ECHA documents on copper(II) oxide returned an error page with status 403.
- The eCFR asked for a captcha.
- The [Montana air permit 1993-24](https://deq.mt.gov/files/Air/AirQuality/Documents/ARMpermits/1993-24.pdf) timed out
  twice.

**Library data:** `copper-sx-ew-1`, `copper-i-chloride-1`, `asu-1`, `sulfuric-acid-1`, `ammonium-hydroxide-1` and brief
#1114, CC BY 4.0, ChemE-as-Code process-library.
