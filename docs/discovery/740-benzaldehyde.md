# Benzaldehyde by hydrolysis of benzal chloride

[Issue #740](https://github.com/ChemE-as-Code/process-library/issues/740) asks for a benzaldehyde process (C6H5CHO, CAS 100-52-7) and for a clear line between dedicated manufacture and recovery as a co-product of aromatic oxidation.
This is an unreviewed discovery brief under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID is reserved and maturity is unassessed.
**ASSUMED** marks our choices, **OPEN** marks what no usable source has settled. Numbers in brackets refer to the source register.

## Dedicated manufacture or co-product?

Both are industrial, and they need different models.

- **Dedicated: hydrolysis of benzal chloride.** Benzaldehyde is the only organic product, and the plant exists to make it. Source 1 describes catalysed hydrolysis as the known industrial practice (col. 1, l. 22–30).
- **Co-product: liquid-phase air oxidation of toluene.** Source 3 calls this a widely used industrial process for benzoic acid *and* benzaldehyde, which distillation separates (col. 1, l. 14–27). Output is tied to the acid, so burdens must be allocated.

A producer's brochure [8] names both routes for its benzyl products: side-chain chlorination of toluene at two sites and chlorine-free oxidation at two others. It does not say which site makes how much benzaldehyde, so the market split is **OPEN**.

**First model: continuous hydrolysis of benzal chloride with aqueous hydrochloric acid, without a metal catalyst** (**ASSUMED** choice). It has one organic product, an expired patent gives a continuous example with flows, and the library already makes a crude benzal chloride. The choice does not claim that this route has the larger market share.

## Routes

| Route | Evidence | Use here |
| --- | --- | --- |
| Hydrolysis in excess aqueous HCl | [1], Example 4 (col. 4, l. 21–49): three stirred vessels in series, 105–107 °C, 97.5% yield, acid recycled | **Reference case** |
| Hydrolysis with a little aqueous zinc or iron salt | [2]: 100–140 °C preferred, 2–3 vessels, 40–80 min in each (col. 3, l. 36–63); above 95% yield (col. 3, l. 5–8). Its worked examples use ring-halogenated feeds | Variant. Needs less water but leaves metal in the effluent |
| Alkaline hydrolysis with soda in a countercurrent column | [7], claims 1, 3 and 7. `benzyl-alcohol-1` already uses this equipment for benzyl chloride. Source 2 objects to its salty wastewater (col. 2, l. 1–9) | Variant. Turns the chlorine into brine |
| Vapour-phase hydrolysis | Described as prior art in [2] (col. 1, l. 64–69) | Not selected |
| Toluene oxidation aimed at benzaldehyde, liquid phase | [5], Examples 1–3 (col. 5, l. 56 – col. 6, l. 34): bromide-promoted cobalt in acetic acid, 13–20% conversion, 41–63% selectivity, laboratory autoclave | Variant. Benzoic acid remains a major product |
| Toluene oxidation, vapour phase | Route identity from [10] only; conversion and selectivity **OPEN** | Not selected |
| Recovery in a benzoic acid plant | [4], described below | **First co-product variant**, inside `benzoic-acid-1` |
| Recovery from a propylene oxide–styrene plant | [6] (col. 1, l. 55–66): by-product of the ethylbenzene hydroperoxide chain; distillation is incomplete and leaves styrene traces. Quantity **OPEN** | Later variant. It does not apply to styrene by ethylbenzene dehydrogenation (`styrene-1`) |

### How much a benzoic acid plant could supply

The two cases in [4] make different amounts of acid, so each needs its own denominator:

| Parts by weight | Conventional case | Improved case |
| --- | ---: | ---: |
| Benzaldehyde in the oxidiser product | 11.7 | 10.5 |
| Benzaldehyde in streams 9 and 11 | 0.26 + 2.0 | 0.27 + 0.75 |
| Benzaldehyde left for the recovery section | 9.44 | 9.48 |
| Total benzoic acid product | 100 | 100 + 20.83 = 120.83 |
| **Upper limit, kg benzaldehyde per t of total acid** | **94.4** | **78.5** |
| Place in [4] | Table, col. 4, l. 62 – col. 5, l. 17 | B.1, col. 5, l. 28–44; B.2, col. 6, l. 3–5 |

In the conventional case, streams 9 and 11 return to the oxidiser. In the improved case they go to crystallisation, which recovers the extra 20.83 parts of acid.

Both limits are derived by us. The patent does not list the benzaldehyde product stream, and some may leave with the recycled toluene. For scale, 75 kt/a of acid, the capacity of `benzoic-acid-1`, would correspond to about 7.1 kt/a of benzaldehyde **in the conventional case only** (94.4 kg/t).

## Product specification

This is separate from benzyl alcohol ([#154](https://github.com/ChemE-as-Code/process-library/issues/154)). The limits of `benzyl-alcohol-1` (at least 99.8 wt%, at most 0.003 wt% chlorine, at most 0.01 wt% dibenzyl ether) do not carry over.

| Property | Technical grade | Flavouring grade |
| --- | --- | --- |
| Assay | 98.0% [11] | At least 98.0% [9] |
| Acidity | **OPEN** | Acid value at most 5 [9], equal to about 1.1 wt% benzoic acid (our conversion, taking mg KOH per g) |
| Chlorine | **OPEN** | Must pass a test for chlorinated compounds [9]; numerical limit **OPEN** |
| Water, colour, benzyl alcohol | **OPEN** | **OPEN** |

Two consequences for the design:

- **Chlorine decides the purification.** The crude in [1], Example 4, holds up to 0.2% benzal chloride, equal to about 880 ppm of organic chlorine. Source 1 says many uses need no distillation (col. 1, l. 60–65). We still include a vacuum column, because a low-chlorine grade cannot be shown without one (**ASSUMED**).
- **Air must be kept out.** Oxygen turns the product into benzoic acid. Source 1 proposes nitrogen or carbon dioxide during hydrolysis (col. 3, l. 6–10). We extend the blanket to distillation and storage (**ASSUMED**).

## Library overlap

| Entry | Relation |
| --- | --- |
| `benzyl-chloride-1` | **Supplier.** Its crude benzal chloride co-product (stream S13, 453 kg/h) is the intended feed |
| `benzoic-acid-1` | **Host of the co-product variant.** It now recycles benzaldehyde to extinction. Its decision D-003 rejected a co-product draw because no plant selectivity had been read; the conventional case in [4] now offers a figure to test |
| `benzyl-alcohol-1` | Sister product from benzyl chloride. Its column is a model for the alkaline variant. No benzaldehyde is exchanged |
| `btx-1` | Toluene for `benzyl-chloride-1` and `benzoic-acid-1`. No direct link to the hydrolysis |
| `chlor-alkali-1` | Chlorine for `benzyl-chloride-1`; caustic for a product wash |
| `benzoyl-chloride-1` | Competes for the benzotrichloride in the crude feed. Not a consumer |
| `propylene-oxide-sm-1` | Possible host of the styrene-side variant |

`coverage.yaml` has no benzaldehyde entry and **no existing consumer**. Cinnamic acid ([#922](https://github.com/ChemE-as-Code/process-library/issues/922)) is a candidate.

**The library feed is small and impure.** From the mole fractions of S13 we calculate 83.3 wt% benzal chloride, 8.35 wt% benzyl chloride and 8.35 wt% benzotrichloride. At 97.5% yield, 8,000 h/a gives **about 1.9 kt/a of benzaldehyde**. A larger plant needs a chlorination run deeper than that of `benzyl-chloride-1`.

## Basis and battery limits

| Item | Proposed basis | Status |
| --- | --- | --- |
| Functional unit | 1 t benzaldehyde, counted as pure, liquid under nitrogen at the plant gate | **ASSUMED** |
| Capacity | About 1.9 kt/a, set by the library feed | **ASSUMED**; commercial scale **OPEN** |
| Feed | Pure benzal chloride for the balance below, then the S13 composition | **ASSUMED** |
| Hydrolysis | Three stirred vessels in series at reflux, 105–107 °C; 338 g of 25% acid per 189 g of benzal chloride | [1], col. 4, l. 21–33 |
| Water excess | 12.0 times stoichiometric at the inlet, within the preferred 10–25 times | Calculated from Example 4; range in [1], col. 2, l. 29–34 |
| Residence time | About 7.3 h in total, from 3 × 1.1 l and 0.45 l/h of feed | Calculated, **ASSUMED** constant volume |
| HCl outlet | Gas, absorbed to 30 wt% acid | [1], col. 3, l. 1–5 |
| Inside | Hydrolysis, reflux condensers, scrubbing of HCl gas with benzal chloride, phase separation, acid recycle and purge, wash, vacuum distillation, HCl absorber, vent scrubber | Reaction section from [1]; wash, purge and distillation arrangement **ASSUMED** |
| Outside | Chlorination of toluene, sale of the acid, incineration, wastewater treatment, packaging | **ASSUMED** |
| Materials | An enamelled autoclave was used in [1], Example 2 (col. 3, l. 58–61). Plant materials | **OPEN** |

## Balance per tonne

C6H5CHCl2 + H2O → C6H5CHO + 2 HCl

Molar masses in kg/kmol: benzal chloride 161.025, water 18.015, benzaldehyde 106.124, HCl 36.458. One tonne of product is 9.4229 kmol.

| Stream, kg | Ideal | 97.5% yield |
| --- | ---: | ---: |
| Benzal chloride in | 1,517.3 | 1,556.2 |
| Reaction water in | 169.8 | 174.1 |
| **Total in** | **1,687.1** | **1,730.3** |
| Benzaldehyde out | 1,000.0 | 1,000.0 |
| HCl out | 687.1 | 704.7 |
| Organics not recovered, counted as benzaldehyde | 0.0 | 25.6 |
| **Total out** | **1,687.1** | **1,730.3** |
| **Closure residual** | **0.0** | **0.0** |

The second column **ASSUMES** complete hydrolysis, with the 2.5% shortfall lost as benzaldehyde to the acid, vent and residue. Source 1 reports a yield, not where the rest goes, so zero residual follows from that assumption and does not validate the plant.

Absorbing 704.7 kg of HCl gives 2,349 kg of 30 wt% acid with 1,644 kg of absorber water. That is an upper limit, because part of the HCl can leave in the acid purge.

**By-products.** Pure benzal chloride gives no benzyl chloride or benzoic acid by this equation. Benzoic acid from autoxidation is **OPEN**. The S13 feed brings the following, per tonne of benzaldehyde at 97.5% yield:

- 156 kg of benzotrichloride, which could form up to 98 kg of benzoic acid. Source 2 hydrolysed the ring-chlorinated analogue completely and washed the acid out with soda (col. 5, l. 10–30), so an alkaline wash is needed.
- 156 kg of benzyl chloride. Source 2 says small amounts of the monochloro compound do not disturb the reaction (col. 2, l. 62–66), but its conversion is **OPEN**. Full hydrolysis would give at most 133 kg of benzyl alcohol. Unconverted, it goes straight against the chlorine limit.

**Upstream chlorine.** Making the ideal quantity of benzal chloride from toluene (C7H8 + 2 Cl2 → C7H6Cl2 + 2 HCl) takes 868 kg of toluene and 1,336 kg of chlorine and releases another 687 kg of HCl. All the chlorine ends as HCl. This belongs to `benzyl-chloride-1`, not to this boundary.

## To source before an inventory

1. **Conversion and rate on the real feed.** Example 4 is a laboratory run on benzal chloride of unstated purity. Data are needed for 8 wt% each of benzyl chloride and benzotrichloride.
2. **Fate of the missing 2.5%.** Source 1 reports 0.08% undistillable residue in the product and benzaldehyde in the recovered acid (col. 3, l. 49; col. 4, l. 47–49). The amount dissolved in the acid is **OPEN**.
3. **Acid quality and use.** Organic content of the 30 wt% acid, purge rate and outlet. Check whether it can be combined with the acid from `benzyl-chloride-1`.
4. **Caustic or soda use.** Set by benzoic acid, dissolved HCl and wash losses. For the alkaline variant, pure feed needs at least 999 kg of Na2CO3 and gives 1,101 kg of NaCl and 415 kg of CO2 per tonne (stoichiometric, ideal yield).
5. **Vent and wastewater.** Benzaldehyde, benzyl chloride and HCl after the scrubber; wash water volume, salt and organic load.
6. **Separation data.** Vapour–liquid data under vacuum for benzaldehyde, benzyl alcohol, benzyl chloride, benzal chloride and benzoic acid; liquid–liquid data with hydrochloric acid.
7. **Energy.** Heat of reaction, reflux and column duties, power, refrigeration.
8. **Specification and capacity.** Chlorine, acid and water limits from a producer, plus an openly licensed plant size.
9. **For the co-product variant.** A measured benzaldehyde product stream from a benzoic acid plant and a sourced price ratio for the allocation. Source 12 also reports that oxidation-derived product discolours unless treated with an oxidant and distilled.

**Hazards.** Source 2 warns that batch hydrolysis can start late and then run away (col. 1, l. 28–32), which favours the continuous cascade with limited unreacted feed. HCl gas, the chlorinated toluenes and the easily oxidised product call for closed handling, scrubbing and inerting (**ASSUMED** safeguards, not a hazard review).

**Next step:** a block flow diagram and component balance with the S13 composition as feed. In parallel, test the conventional-case limit of 94.4 kg/t as a co-product case in `benzoic-acid-1`; with crystallisation of the secondary streams the limit is 78.5 kg/t of total acid.

## Source register

Patents 1–6 were read as page scans; column and line numbers follow the printed margin and may be off by a line or two. "Expired" means more than 20 years since filing or grant; legal status was not looked up. Facts only are used, in our own form.

1. [US 4,229,379](https://patents.google.com/patent/US4229379A/en), Bayer, filed 1978, granted 1980, expired. Hydrolysis in aqueous hydrochloric acid.
2. [US 5,382,694](https://patents.google.com/patent/US5382694A/en), Hoechst, filed 1993, granted 1995, expired. Continuous hydrolysis with metal salt solutions.
3. [US 4,281,178](https://patents.google.com/patent/US4281178A/en), granted 1981, expired. Benzoic acid from residues; background on toluene oxidation.
4. [US 4,578,511](https://patents.google.com/patent/US4578511A/en), granted 1986, expired. Pure benzoic acid, with stream tables.
5. [US 6,495,726 B1](https://patents.google.com/patent/US6495726B1/en), CSIR, filed 1999, granted 2002, expired. Liquid-phase oxidation of toluene to benzaldehyde.
6. [US 4,933,499](https://patents.google.com/patent/US4933499A/en), Shell, filed 1989, granted 1990, expired. Removal of benzaldehyde from styrene.
7. [EP 0 064 486 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0064486NWA1/document.html), Eka, filed 1982. Claims and paragraph 53 read; its benzaldehyde results (Table 7) were not available in the text version and are not used.
8. LANXESS, [High-quality Intermediates](https://lanxess.com/-/media/project/lanxess/corporate-internet/products-and-solutions/events/ecs-2025/lanxess-intermediates.pdf), pp. 2–4. Pointer to products and routes only.
9. FAO/JECFA, [Specifications for Flavourings, benzaldehyde, No. 22](https://www.fao.org/food/food-safety-quality/scientific-advice/jecfa/jecfa-flav/details/en/c/321/). Assay, acid value and chlorine test, cited as facts from an intergovernmental body; no open licence was found.
10. [Benzaldehyde, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a03_463.pub2). Route identity through the issue's cross-reference; the article was not accessed and no value is taken from it.
11. US Coast Guard CHRIS, [benzaldehyde sheet](https://cameochemicals.noaa.gov/chris/BZD.pdf), item 7.1, hosted by NOAA.
12. [EP 0 001 660 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0001660NWB1/document.html), Stamicarbon, priority 1977, paragraphs 2–6. Purification of benzaldehyde from toluene oxidation.
