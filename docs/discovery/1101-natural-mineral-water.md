---
stage: design-brief/v1
issue: 1101
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1101-natural-mineral-water.md
    issue: 1101
    author: claude
  sha256: 6b26ab5c584cd9b325fb0776c97331805f72c8e9cc8e02f223082f082d54743d
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1 L of water in one 1 L bottle at the labeller exit. Evidence of
          scale assumes one line at 20,000 bottles/h.
      feeds:
        state: present
        evidence: Route and boundary takes groundwater from a protected borehole, 1.379 L per litre, with
          purchased PET preforms, HDPE caps and labels. Source analysis is deferred.
      product_grade_state:
        state: present
        evidence: Product is still natural mineral water under Directive 2009/54/EC in a 22.8 g PET bottle
          with a 1.0 g cap.
      route:
        state: present
        evidence: Route is abstraction, particle filtration without disinfection, buffer storage and a
          blow, fill, cap and label line.
      boundary:
        state: present
        evidence: Boundary includes cleaning in place, compressed air and effluent collection. Preform
          making, secondary packing and wastewater treatment are outside.
      assumptions:
        state: present
        evidence: ASSUMED items include a filter of 0.8 µm or coarser, backwash, rinse and filling losses,
          three cooling tower cycles and pumping lift.
      comparison:
        state: present
        evidence: Range between plants sets 1.38 L/L beside 1.25 for North American bottlers and 2.85
          for Saint-Amand.
      target:
        state: present
        evidence: Next deliverable is a stream table for one still water line with a daily cleaning schedule.
    consistency:
      confirmed: true
      evidence: Recomputed 1.379 L/L, the water table (residual -0.1 mL), the effluent check (81.4 mL
        gap), the 1.23 future ratio, 24.2 g package, and 27.6 m³/h, 456 kg/h and 280 kW for the line.
        All agree. The effluent gap is reported openly. Electricity covers blow moulding, which matches
        purchased preforms.
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 6 (no regulatory pore size, 0.8 µm accepted after an agency opinion,
        finer filters now common) and 9 (spring water at 1.25 L/L in the latest year; 0.21 energy ratio
        for small packs). The soft drink brief does cover blowing, filling and capping. Unreachable: 1,
        8 and 10 (the site shows a holiday closure notice), 2 (robots rule), 3, 4, 5 and 11 (empty responses)
        and 7 (host not reachable). The water split, bottle mass, electricity and permitted treatments
        are therefore unverified.'
    open:
    - 'Sources not reached: 1 (Volvic report, site closed for the holidays; carries the 72.5, 19.5 and
      6.5% water split), 2 (robots rule; carries bottle mass and 14 Wh per bottle), 3, 4 and 5 (EU texts,
      empty responses; carry the permitted treatments), 7 (host not reachable; carries the abstraction
      permit), 8 and 10 (site closed for the holidays; carry the 2.85 and 3.06 ratios) and 11 (empty response;
      named only to say its ranges are not used). Needed: read 1, 2 and 3 first, since they define the
      balance, the package and the process.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Metered electricity and heat, since 1.4 kWh/hL is about a quarter of the North American site figure.
    - Cleaning recipe, measured rinse and filling losses, and preform scrap.
    - Raw water analysis, filter design and the cut-off allowed by the site permit.
---
# Natural mineral water: still, bottled at source in PET

[Issue #1101](https://github.com/ChemE-as-Code/process-library/issues/1101) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Discovery brief, unreviewed · P3**

No process ID is reserved. Calculation maturity and review are **not assessed**. **ASSUMED** marks a
screening choice, **OPEN** a number for which no usable source was found, and *calculated* a result
derived here. Numbers in brackets refer to the [source register](#source-register).

**Recommendation.** Model still natural mineral water, pumped from a protected borehole, filtered
without disinfection and bottled at the source in 1 L PET bottles. Two public records carry the
case: a French inspection report that splits the water use of the Volvic site [1], and an openly
licensed study with bottle mass and bottling electricity from an Italian mineral water company [2].
About 1.38 L of water is abstracted per litre sold. Process heat is OPEN, and the electricity
figure needs a second plant to confirm it.

## Product and functional unit

**1 L of still natural mineral water in one filled, capped and labelled 1 L single-use PET bottle,
at the labeller exit.**

| Part | Mass per litre | Status |
| --- | ---: | --- |
| Water | 1,000 g | Density of 1.000 kg/L ASSUMED |
| PET bottle | 22.8 g | Company data [2, Table 2] |
| HDPE cap | 1.0 g | [2, Table 2] |
| PE label and glue | 0.395 g | 0.37 + 0.025 [2, Table 2] |
| **Primary package** | **24.2 g** | *calculated*, **a separate input, never counted as water** |

Shrink film, handle, stretch film and cardboard add 5.64 g per litre (*calculated* from
[2, Table 2]). They are applied after the labeller and are outside the functional unit, as is the
reusable pallet.

## Permitted treatment

The product is defined by law, and the law limits the process. Directive 2009/54/EC [3] sets the
rules in the EU:

| Step | Allowed? | Provision |
| --- | --- | --- |
| Filtration or decanting to remove unstable iron and sulfur compounds, with oxygenation before it if needed | **Yes. Selected**, without oxygenation | Art. 4(1)(a) |
| Ozone-enriched air to remove iron, manganese, sulfur compounds and arsenic | Only under set conditions, notified and controlled by the authority | Art. 4(1)(b), and Art. 5 of Directive 2003/40/EC [4] |
| Removal of other undesirable constituents, such as fluoride on activated alumina | Same | Art. 4(1)(c), and Regulation (EU) No 115/2010, Arts. 1 and 3 [5] |
| Removal of free CO₂ by physical methods | Yes | Art. 4(1)(d) |
| Adding or returning CO₂ | Yes, and it changes the sales name | Art. 4(2), Annex I, Section III |
| **Any disinfection**, or anything likely to change the viable colony count | **No** | Art. 4(3) |
| Tanker transport from spring to bottling hall | No, apart from operations authorised in a Member State on 17 July 1980 | Annex II, point 2(d) |

All treatments must leave the essential constituents of the water unchanged. Ozone treatment also has
residue limits at bottling: 50 µg/L dissolved ozone, 3 µg/L bromates and 1 µg/L bromoforms
[4, Annex III].

**Filter cut-off.** The Directive gives no pore size. A French Senate report found no regulatory
threshold in France either. Authorities had accepted 0.8 µm since an agency opinion of 2001 on one
operator's case, and finer filters had become common by 2022 [6, PDF pp. 11, 25 and 44]. That report
dates from October 2024. The position since then is **OPEN**. Use a particle filter of 0.8 µm or
coarser (**ASSUMED**), so that filtration does not act as disinfection.

Spring water and treated drinking water follow other rules and are separate cases. Drinking water
treatment belongs to [#1117](https://github.com/ChemE-as-Code/process-library/issues/1117).

## Difference from the carbonated soft-drink line

The [orange soda brief, #872](872-beverages.md) describes blowing, filling, capping and labelling of
PET bottles. That description is not repeated here. What differs:

| Point | Orange soda, #872 | This brief |
| --- | --- | --- |
| Water source | Any intake, treated as needed | One recognised source, bottled where it emerges |
| Treatment | Free choice | Only the steps in the table above |
| Units removed | | Syrup room, blending, carbonation, deaeration and the chilling that carbonation needs |
| Units added | | Borehole, protected pipeline and particle filter |
| Hygiene | Recipe and carbonation help preserve the drink | No preservative and no disinfection, so clean equipment and bottles carry the burden |
| Water balance | Round test values | Based on a reported site split |

Natural mineral water may be used to make soft drinks [3, Art. 4(1)], but the result is then a soft
drink and belongs to #872.

## Evidence of scale

| Site | What is documented |
| --- | --- |
| **Société des Eaux de Volvic, Volvic, France** (Danone group) | **Permitted abstraction for bottling: 2,514,996 m³/a** from boreholes F1 to F5, with an annual mean of at most 287.1 m³/h and an instantaneous total of at most 460 m³/h. The annual limit falls to 2,235,552 m³ once a planned water reuse project starts [7, Art. 7]. Eight automated PET lines fill still and sparkling mineral water [1, section 2.5] |
| **Eaux minérales de Saint-Amand, Thermal site, France** (Alma group) | 96,979 m³ bottled from 276,727 m³ abstracted in 2024. The site also bottles spring water and flavoured drinks [8, pp. 2 and 9 to 10] |

This confirms industrial deployment of the route. The order for Volvic is dated 10 April 2024. Whether
the reuse project has started is OPEN.

**ASSUMED planning basis:** one line at 20,000 bottles/h, which is 20 m³/h of product. It needs
27.6 m³/h of water, 456 kg/h of PET and 280 kW of electricity (*calculated* from the figures below).

## Route and boundary

1. **Abstraction.** Pump from a borehole in a protected zone, through a closed pipeline to the hall.
2. **Filtration.** Remove particles and any precipitated iron on a sand or cartridge filter.
   Volvic reports washing of filter sand [1, section 3.2.2]. The filter design is OPEN.
3. **Buffer storage** in a closed tank under filtered air (**ASSUMED**).
4. **Packaging line.** Blow purchased preforms, rinse, fill, cap and label.
5. **Support.** Cleaning in place (CIP), compressed air, cooling water and effluent collection.

**Inside:** steps 1 to 5. **Outside:** production of PET, preforms, caps and labels, secondary packing,
distribution, wastewater treatment and the end of life of the package. Preforms are counted on
receipt. Volvic makes its preforms on site [1, section 2.5], so its electricity would not match this
boundary.

## Screening water balance

### Reported site split

Volvic abstracts about 2,500,000 m³/a. About 72.5% is bottled as mineral water or flavoured drinks,
19.5% is process water for cleaning and for rinsing between flavours, and 6.5% is service water for
cooling towers and boilers [1, section 3.2.1]. The shares add up to 98.5%. The other 1.5% is not
explained there.

Abstraction per litre bottled is 1 / 0.725 = **1.379 L** (*calculated*). The other rows below scale the
same way.

| mL per litre of product | In | Out | Status |
| --- | ---: | ---: | --- |
| Water abstracted | 1,379.3 | | *calculated* from [1] |
| Water in the bottle | | 1,000.0 | Functional unit |
| Filter backwash | | 10.0 | ASSUMED |
| Bottle and machine rinse | | 40.0 | ASSUMED |
| Filling losses | | 5.0 | ASSUMED, 0.5% of product |
| CIP, flushing and other cleaning | | 214.0 | By difference from the 269.0 of process water [1] |
| Cooling tower and boiler blowdown | | 29.9 | One third of the 89.7 of service water, from three cycles of concentration (ASSUMED) |
| Evaporation | | 59.8 | The other two thirds |
| Unexplained share | | 20.7 | 1.5% in [1], probably water run off to keep the boreholes flowing |
| **Total** | **1,379.3** | **1,379.4** | |
| **Residual** | | **−0.1** | Rounding only |

CO₂ added is zero for the still product. Because one row is found by difference and another holds the
unexplained share, closure checks the arithmetic and not the plant. Volvic already recovers bottle
rinse and filter wash water as service and process water [1, section 3.2.2], so the site figure
includes that saving. Do not subtract it again.

### Check against effluent data

The same report gives about 500,000 m³/a of industrial effluent sent to the town sewer and proposes a
limit of 70,000 m³/a for a stream discharge. The stream takes water from borehole pumps that must keep
running at 60 m³/h or more when lines stop [1, section 3.2.2]. The site also uses town water equal to
about 1.2% of its mineral water [1, section 3.2.1].

| mL per litre of product, *calculated* | In | Out |
| --- | ---: | ---: |
| Mineral water and town water | 1,379.3 + 16.6 | |
| Product | | 1,000.0 |
| Sewer | | 275.9 |
| Stream, taken at its limit | | 38.6 |
| **Total** | **1,395.9** | **1,314.5** |
| **Residual** | | **81.4, or 5.8% of the intake** |

This residual is a real gap. Evaporation of 59.8 mL, as assumed above, would explain most of it. The
drains in the first table, without the unexplained share, sum to 298.9 mL, 8% above the reported
sewer flow. The assumed split is therefore plausible in total, but the individual rows are not
confirmed.

### Range between plants

| Plant or group | Litres abstracted or used per litre bottled |
| --- | ---: |
| North American spring water bottlers, 2022 average [9, Table 1] | 1.25 |
| **Volvic, used here** | **1.38** |
| Saint-Amand, Thermal site, 2024 [8, pp. 9 to 10] | 2.85 |
| Limit set for the Nestlé Waters Supply Sud site in Gard, for 2026 [10, p. 10] | 3.06 |

- Saint-Amand explains its high ratio by weekend stops, frequent format changes and several sources
  per line, each of which means more cleaning [8, p. 9]. **Cleaning frequency matters more than
  treatment.**
- The Volvic split covers its flavoured drinks plant as well. A line for still water alone should need
  less rinsing, so 1.38 is probably high for a large single-product line.
- If Volvic bottled the same volume within its future limit, the ratio would be 1.23 (*calculated*
  from 2,235,552 / 1,812,500).
- **Minimum pump flow.** The assumed line needs 27.6 m³/h, less than half of the 60 m³/h that Volvic
  must keep flowing in a borehole. A small plant on a similar borehole would spill more than it
  bottles unless its pump and well are sized for the line.

## Energy

| Item | Value per hL | Status |
| --- | ---: | --- |
| **Electricity in the bottling plant, including blow moulding** | **1.4 kWh** | About 14 Wh per 1 L PET bottle, primary data from one company [2, section 2.3] |
| Borehole pumping | 0.06 kWh | *calculated* for 100 m total lift and 60% efficiency (both ASSUMED). Not in the figure above, since the study leaves out water extraction [2, section 2.2] |
| Heat for CIP and hall heating | **OPEN** | No measurement found |

**The electricity figure looks low.** North American plants with small packs report 0.21 MJ of total
site energy per litre [9, Table 3], or 5.8 kWh/hL (*calculated*), about four times as much. That
number includes fuels and all site services, and some of the plants blow bottles on site while others do
not. The Italian study does not say whether compressed air, cooling and lighting are fully included.
Use 1.4 kWh/hL as the base case and 5.8 kWh/hL of total energy as the upper case until a plant record
settles it.

**Where the power goes.** At Volvic, compressed air and chilled water take 44% of the electricity, and
blow moulders and packaging machines another 37% [1, section 3.4]. The report gives no kWh. Its heat
goes mainly to aseptic processing of juice drinks and to space heating, neither of which belongs to
a still water line. This supports low process heat but does not give a number.

**EU benchmark not used.** The ranges quoted in #872 come from the section of the EU food and drink
conclusions on soft drinks and juices [11, section 11]. That section does not name bottled water.

## Variants

| Variant | Change to the base case |
| --- | --- |
| Sparkling, with added CO₂ | 6.0 g/L in the bottle and 0.6 g/L lost (both **ASSUMED**), from [carbon dioxide, #890](890-carbon-dioxide.md). Bottle 25.7 g and cap 1.5 g [2, Table 2]. Needs carbonation and cooling |
| Naturally carbonated | Gas is separated, then returned from the same source [3, Annex I, Section III] |
| Iron, manganese or arsenic removal | Adds an ozone generator ([#1202](https://github.com/ChemE-as-Code/process-library/issues/1202)), contact tank, filter and sludge. Only if the raw water needs it |
| Reusable glass | 450 g bottle used seven times. Washing takes 0.25 L of water, 7.4 Wh and 8.12 mL of 50% caustic soda per bottle, and the rest of the plant 3.4 Wh [2, Tables 1 and 3, section 2.3] |
| Recycled PET | Changes the package input only. Recycled share and food-contact approval are OPEN |

## Place in the library

| Entry | Link |
| --- | --- |
| [`pet-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/pet-1/DESIGN.md) | **Resin source.** Makes bottle-grade PET. Preform moulding lies between the two and is not modelled |
| [`polyethylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyethylene-1/DESIGN.md) | Possible source for caps and labels. Grade match not checked |
| [`utility-instrument-air`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-instrument-air/DESIGN.md) | Supplies air at 8 bar(a) for valves and machines. Blow moulding needs a separate high-pressure stage, whose pressure is OPEN |

The package and the water should stay separate in any inventory. PET is 94% of the primary package mass
(*calculated*), so bottle mass is the first number to confirm for another format.

## Open points and next deliverable

1. A metered energy record for a still water line, with compressed air, blow moulding and heat split.
2. CIP recipe: volumes, temperature, chemicals and frequency.
3. Measured backwash, rinse and filling losses to replace the three assumed rows.
4. Raw water analysis and filter design for one source, and the filter cut-off its permit allows.
5. Preform and bottle scrap, set to zero here.

**Next deliverable:** a stream table for one still water line with a daily cleaning schedule, tested
against the range of 1.25 to 2.85 L/L above.

## Source register

All sources were read for facts only. No text, table or figure is reproduced.

1. DREAL Auvergne-Rhône-Alpes, [inspection report on the permit review for Société des Eaux de Volvic](https://www.georisques.gouv.fr/webappReport/ws/installations/document/OlYN0mW4CtcNM40aFw5Ha5eccoZimOk9), 6 September 2024, in French. Section 2.5 (p. 9), 3.2.1 (p. 10), 3.2.2 (pp. 10 to 11), 3.4 (p. 12). Published on Géorisques, whose [legal notice](https://www.georisques.gouv.fr/mentions-legales) applies the French Open Licence (Etalab 2.0).
2. Ferrara, De Feo and Picone, [LCA of Glass Versus PET Mineral Water Bottles: An Italian Case Study](https://doi.org/10.3390/recycling6030050), *Recycling* 2021, 6, 50. Sections 2.2 and 2.3 (pp. 3 to 6), Tables 1 to 3. CC BY 4.0. Background data from a licensed database are not used here.
3. [Directive 2009/54/EC](https://eur-lex.europa.eu/eli/dir/2009/54/oj), Art. 4, Annex I Section III, Annex II point 2. EU law, reuse permitted under the [EUR-Lex legal notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html).
4. [Commission Directive 2003/40/EC](https://eur-lex.europa.eu/eli/dir/2003/40/oj), Art. 5 and Annex III, read as adopted. Same terms as [3].
5. [Commission Regulation (EU) No 115/2010](https://eur-lex.europa.eu/eli/reg/2010/115/oj), Arts. 1 and 3. Same terms as [3].
6. French Senate, [information report No 42 (2024-2025)](https://www.senat.fr/rap/r24-042/r24-0421.pdf) on the control of bottled water treatment, PDF pp. 11, 25 and 44, in French. Public report, reuse terms not checked, treated as copyright.
7. Prefect of Puy-de-Dôme, [order of 10 April 2024 on abstraction by Société des Eaux de Volvic](https://www.puy-de-dome.gouv.fr/contenu/telechargement/25546/211662/file/AP%20autorisation%20pr%C3%A9l%C3%A8vement%20SEV%2010%2004%202024.pdf), Art. 7, pp. 7 to 8, in French. The prefecture site states Etalab 2.0 unless marked otherwise.
8. DREAL Hauts-de-France, [inspection report on Eaux minérales de Saint-Amand, Source de Thermal](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/aax52g0jmOL7XJyUP0zCAAAAgNaPNwJb), 10 December 2025, pp. 2 and 9 to 10, in French. Same terms as [1].
9. Antea Group for the International Bottled Water Association, [North American benchmarking study, executive summary](https://bottledwater.org/wp-content/uploads/2024/08/IBWA-Benchmarking-Executive-Summary_May-2024.pdf), May 2024, Tables 1 (p. 3) and 3 (p. 4). Trade association report, all rights reserved. Covers spring and other waters in North America, not EU natural mineral water.
10. DREAL Occitanie, [inspection report on Nestlé Waters Supply Sud](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/LR9BLtXfkbZ9lUe7HJObVwquqybduSXo), 31 July 2024, item 10, p. 10, in French. Same terms as [1].
11. [Commission Implementing Decision (EU) 2019/2031](https://eur-lex.europa.eu/eli/dec_impl/2019/2031/oj), Annex, section 11. Same terms as [3].

**Not read for this brief:** the Ullmann article named in the issue. No value from it is used. The
French food safety agency's page on bottled water could not be opened, so nothing is taken from it.
