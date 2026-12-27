# Hard coal preparation: design brief (#1569)

This brief selects a product, a route and a boundary for coal preparation, and checks them with a
hand balance. It is an unreviewed concept: there is no flowsheet, simulation or inventory.
Sources are cited as S1 to S9 (section 10). "ASSUMED" marks a value chosen here without a source.

**Basis of coal figures.** "Dry" means free of all moisture, "as received" includes the total
moisture, and "ash-free" means dry and without ash. S1 does not state the moisture basis of its
washability data; they are read as dry (ASSUMED).

## 1. Decisions for review

| Question | Decision | Reason |
|---|---|---|
| Hard coal or brown coal plant | A hard coal washery | The library's coal consumers use hard coal, and open sources give enough for a balance |
| Brown coal drying and briquetting | A separate later entry | It shares no unit with a washery: it is a thermal drying and pressing plant. No open source was read for it here |
| Product grade | Washed steam coal | See below |
| Separation route | Dense medium for coal above 0.6 mm, flotation below | Closest to the ideal yield at a given ash (section 3) |
| Drying | Mechanical dewatering only | No fuel use and no dryer stack |
| Deeper cleaning for pyritic sulfur | Outside | It needs sulfur by size and density for the chosen coal |

**Why steam coal.** Its main specifications (ash, moisture, heating value) follow from an ash and
water balance. Coking coal is also bought on its coking behaviour, which such a balance cannot
predict. The open washability data found here are also for a steam coal.

**Consumers in the library.**

- Likely users of steam coal: `cement-clinker-1` (kiln fuel), the coal boiler activity
  `steam-boiler-coal`, and `activated-carbon-1`.
- Hard coal with tighter limits: `iron-steel-1` (injection coal) and `silicon-metal-1` (low-ash
  coal). The grade below is not shown to suit them.
- Coking coal: `coke-oven-1` charges a blend with 7.9 wt% ash (dry). It needs a second grade or a
  separate entry, not this product.

No consumer link changes with this brief.

## 2. Boundary

Inside: raw coal reception, crushing and screening, dense-medium separation with the magnetite
circuit, fines flotation, dewatering, water clarification, blending to the ash specification, and
delivery of refuse to its disposal area.

Outside:

- **Mining and mine methane.** Gas released by ventilation, drainage and coal breakage at the mine
  belongs to the mining activity that supplies the raw coal.
- **Transport of washed coal** and its combustion, which belong to the user.
- **Long-term behaviour of the refuse heap.** It needs its own disposal activity (section 7).

**Methane still in the coal** is a separate item. S9 calls the gas released after mining
"post-mining" emissions and gives a global average of 2.5 m3 per tonne of coal from underground
mines (range 0.9 to 4.0; Equation 4.1.4), about 1.7 kg per tonne at its density of 0.67 kg/m3. It
does not say how much escapes in the washery. A later inventory must give this gas to one activity
only: the washery if a measured share exists, otherwise the mining activity.

## 3. Route comparison

Sharpness is the probable error Ep, half the density difference between the 25 % and 75 % points
of the partition curve. A lower value is a sharper cut.

| Separator | Size range (S1, Table 4) | Ep (S1, Table 4) | Assessment |
|---|---|---|---|
| Dense-medium vessel | 100 to 6 mm | 0.025 | Selected for coarse coal; needs a magnetite circuit |
| Dense-medium cyclone | 6 to 0.6 mm | 0.033 | Selected for small coal |
| Jigs | 100 to 0.15 mm, by type | 0.091 | Water only, no magnetite; suits coal that is easy to clean |
| Water-only cyclone | 9 to 0.15 mm | 0.14 to 0.20 | Less sharp; a pre-cleaning option |
| Spirals | 4 to 0.15 mm | 0.15 | Alternative to coarse flotation |
| Flotation | below 0.6 mm | not applicable | Selected for fines; separates by surface, not density |

S6 (section 3.1) gives 0.01 to 0.05 for wet and 0.07 to 0.25 for dry methods. Dry separation saves
the water circuit but is less sharp, so it stays a variant for dry regions.

**What sharpness is worth.** The partition curve was applied to the density fractions of S1,
Table 2 (raw ash 27.8 %). The curve is logistic with the stated Ep, and density is taken as uniform
within each fraction (both ASSUMED). At a clean coal ash of 10.8 %:

| Case | Yield, % of dry raw coal |
|---|---|
| Ideal cut (upper limit) | 71.1 |
| Dense-medium cyclone, Ep 0.033 | 70.9 |
| Jig, Ep 0.091 | 68.0 |

So the jig loses about 3 points of yield on this coal. A model that adds the cost of magnetite may
still favour it for an easier coal.

**Fines.** The conventional flotation cells of the plant in S2 took a feed of 25 to 36 % ash and
gave a product of 6.4 to 9.2 % ash, with an energy recovery that varied from 46 to 91 % (Table 16).
Fines are therefore the least certain part of the yield.

**Order of units.** Crush and screen at the size limits above; separate coarse and small coal in
their dense-medium units; drain and rinse all products; centrifuge the small clean coal; float the
fines and filter the froth; thicken the tailings and return the overflow; blend the clean streams.

**Where the consumables go.**

- *Magnetite* leaves on the surface of the rinsed coal and refuse and in the effluent of the
  magnetic separators. S1 (Figure 1) recycles 45 to 50 short tons per hour at 300 short tons per
  hour of raw coal. S7 reports a plant target of 1.20 kg lost per tonne of plant feed, and says the
  plant was still above it. That target would be 1.7 kg per tonne of washed coal here.
- *Flotation reagents* are a collector (fuel oil) and a frother. Most of the oil should leave with
  the froth coal and part of the frother with the water; no open split was found. Bench tests in S2
  (Table 10) used 0.40 to 0.56 kg of fuel oil and 0.17 to 0.23 kg of frother per tonne of flotation
  feed. With 17 % of the raw coal below 0.6 mm (S1, Table 5), that is 0.10 to 0.14 kg and 0.04 to
  0.06 kg per tonne of dry washed coal.
- *Flocculant* leaves with the thickened tailings. Its dose is open.

## 4. Design basis

| Item | Value | Source or status |
|---|---|---|
| Raw coal feed | 272 t/h dry | 300 short tons per hour, the default plant of S1; taken as dry, ASSUMED |
| Operating time | 6667 h/a | From S1: 2 million short tons per year at that rate |
| Washed coal | 191 t/h dry, 1.27 Mt/a | Calculated from the yield |
| Raw coal ash | 27.8 wt% dry | S1, Table 2 |
| Raw coal moisture | 6 wt% as received | ASSUMED |
| Raw coal top size | 150 mm | S1, Figure 1 |
| Washed coal ash | 10.8 wt% dry (9.9 wt% as received) | S1, Table 3; see the check below |
| Washed coal moisture | 8.5 wt% as received | ASSUMED, at the upper limit of the product specification in S2, Table 58 |
| Yield | 70 % of dry raw coal | S1, default recovery |
| Geography | Generic site at the mine | Open |

**The coal is a stand-in.** The example in S1 also carries about 6 % sulfur raw and 5 % clean
(Tables 2 and 3). That is far too high for many users. Only its ash and density data are used here;
sulfur, heating value and volatile matter of the design coal are open.

**Check on the yield.** S1, Table 3 lists 72.5 % yield at 10.8 % ash for dense-medium vessels. The
ideal cut on the coal of its Table 2 gives only 71.1 %, so the two do not fit together. The 70 %
used here is below the limit, but at 98.5 % of it. That is optimistic, because the fines are not
modelled apart. The flotation row of the same table (80 % yield at 10 % ash) would need refuse of
99 % ash from this raw coal, so it must describe another feed and is not used.

## 5. Mass, ash and water balance

Per tonne of dry washed coal. The refuse ash is calculated by difference:
(27.8 - 0.70 x 10.8) / 0.30 = 67.5 % dry.

| Stream | Dry solids, t | Ash, wt% dry | Ash, t | Ash-free coal, t |
|---|---|---|---|---|
| Raw coal | 1.4286 | 27.8 | 0.3971 | 1.0314 |
| Washed coal | 1.0000 | 10.8 | 0.1080 | 0.8920 |
| Refuse | 0.4286 | 67.5 | 0.2891 | 0.1394 |
| Raw coal minus outlets | 0.0000 | | 0.0000 | 0.0000 |

- Because the refuse ash is a difference, closure is by construction, not evidence.
- The washed coal holds 86.5 % of the ash-free coal. The other 13.5 % goes to the refuse.
- Magnetite and reagents, below 2 kg per tonne, are left out.
- S4 lists 0.436 t of waste per tonne of cleaned coal, close to the 0.429 t here. It rests on the
  same USGS chapter, so it is not an independent check.
- S6 (section 3.1.2) gives a case with three products from raw coal of 42 % ash: yields of 59, 22
  and 19 % at 27, 55 and 73 % ash. They return 41.9 %, which supports the method, not this coal.

**Water.** S4 splits the waste into 0.364 t coarse and 0.0718 t fine, so 16.5 % of the refuse is
taken as fine. Moistures of 10 wt% for coarse refuse and 30 wt% for a filter cake of fine refuse
are ASSUMED.

| Water, t per t of dry washed coal | In | Out |
|---|---|---|
| With raw coal | 0.091 | |
| With washed coal | | 0.093 |
| With coarse refuse (0.358 t dry) | | 0.040 |
| With fine refuse cake (0.071 t dry) | | 0.030 |
| Make-up, by difference | 0.072 | |

If the fine refuse went to a pond as a slurry of 30 wt% solids (ASSUMED) and no water came back,
the make-up would be 0.21 t. Evaporation, seepage, dust control and the purge are not counted. For
comparison, S6 (section 5.1.1) cites an Indian guideline limit of 1.5 m3 per tonne of raw coal.
The method of dewatering the fines therefore sets the water demand.

## 6. Energy and utilities

| Utility | Library id | Amount |
|---|---|---|
| Electricity | `electricity` | Open |
| Make-up water | `water` | 0.07 t per t of dry washed coal, before the losses named above |
| Compressed air for instruments | `utility-instrument-air` | Open |
| Treatment of purge water | `utility-wwtp` | Open; that entry must first be shown to suit mineral solids and salts |
| Steam, cooling water | none | Not needed without thermal drying |

**The electricity figures disagree**, so none is adopted:

- S6 (Table 18) uses 3.0 to 4.0 kWh per tonne of raw coal in a model study, for raw coal of 36 to
  47 % ash. At the yield here that would be 4.3 to 5.7 kWh per tonne of dry washed coal.
- S3 (Table 2-7) estimates 94,500 Btu per short ton, about 30 kWh per tonne. Of this, 93,200 Btu is
  a grinding mill, which this route does not have. The rest is about 0.4 kWh per tonne and covers
  only a centrifuge, flotation, screens and magnetic separators, without pumps.
- S4 lists 1.04 kWh per tonne of cleaned coal and cites S3. This brief could not reproduce it.

An equipment list with pump duties is needed.

**Thermal drying** stays outside. In S5 (Tables 11.10-1 and 11.10-2) a fluidised-bed dryer emits
about 15 kg of CO2 and, uncontrolled, 13 kg of filterable dust per tonne of coal fed.

## 7. Refuse, tailings, dust and self-heating

- **Refuse and tailings.** Coarse refuse goes to a heap and fine tailings to a cake or a pond. S8
  reports thickening of coal flotation tailings to 40 to 50 % solids before ponding, and more
  dewatering before placement on a heap, for stability. A pond adds the risk of a dam failure.
- **Acid drainage.** S3 (section 2.6) states that pyrite often concentrates in the refuse and that
  most coal refuse forms acid to some extent. The heap needs runoff collection and treatment. S7
  shows the feedback on the plant: acidic return water treated with limestone formed gypsum scale,
  which blocked the rinse sprays and raised the magnetite loss.
- **Methane from refuse.** S8 names extractive waste of coal as a possible source of methane. The
  13.5 % of the ash-free coal in the refuse can hold gas. The amount is open.
- **Self-heating.** S8 describes how oxidation of coal and sulfides can ignite a heap. S9 counts
  low-temperature oxidation and uncontrolled combustion in waste dumps as sources of CO2. Heaps and
  stockpiles need compaction, limited storage time and temperature checks.
- **Dust.** S5 names roads, stockpiles, refuse areas, conveyors, crushers and screens as the main
  sources, with wetting or enclosure and fabric filters as controls. It rates emissions of the wet
  separation itself as very low. Coal dust in enclosed handling is also an explosion hazard, which
  needs a specialist review.

## 8. Overlap with the library

**Open activity `hard-coal`** ([lci/open/steel-feeds.yaml](../../lci/open/steel-feeds.yaml)). Its
figure, 0.418 kg CO2e per kg, is a supply chain value that already includes mining, processing and
transport. A later inventory of this process must therefore:

- not buy its raw coal from `hard-coal`, because washing would be counted twice, and so would the
  mass lost to refuse;
- have its own activity for raw coal at the mine, with mine methane stated;
- not be added on top of `hard-coal` at a consumer: a consumer uses one or the other.

Until raw coal has such an activity, the feed of an inventory would be a gap.

**Registry and coverage.** This change edits neither. Proposed for the change that adds a dataset:

- `chemicals/chemicals.yaml`: entries for raw coal, washery refuse and magnetite. The manifest uses
  `hard-coal` for both feed and product, which cannot tell them apart in the graph.
- `coverage.yaml`: an entry for hard coal preparation that feeds `iron-steel` and `cement-clinker`, with
  variants for steam coal and coking coal, and a separate entry for brown coal briquettes.
- `taxonomy/families.yaml`: a mining and minerals family. `fuels` is the nearest one today.

**Reusable operations.** The density partition calculation, the medium circuit and the thickener
with water return also suit ore beneficiation (#783, #780) and the separation operations of #823.

## 9. Open items and next step

- [ ] A person accepts the boundary, the grade and the stand-in coal.
- [ ] Washability of one real coal by size and density, with ash, sulfur and moisture basis.
- [ ] Specification of the washed coal: sulfur, heating value, volatile matter, size.
- [ ] Partition data for each separator and a grade and recovery curve for the fines.
- [ ] Electricity from an equipment list; magnetite, reagent and flocculant use of an operating plant.
- [ ] Refuse moisture, tailings route, water losses and purge quality.
- [ ] Methane released in the washery and from refuse; an activity for raw coal at the mine.
- [ ] Site, geography and refuse disposal rules.

**Benchmark gap.** No independent range was found for yield, electricity or magnetite use. S4 is
not independent of S1 and S3.

**Model gap.** The model needs solids by size and density fraction with ash per fraction, a
partition unit, a medium loop and moisture on solids. Whether core can represent these is not
checked. No reaction, vapour-liquid equilibrium or property package is needed at this stage.

**Next bounded deliverable:** a block flow diagram with a balance by size class (above 12 mm, 12 to
0.6 mm, below 0.6 mm) for one real coal. It replaces the single yield of section 5. An inventory
should wait for the raw coal activity.

## 10. Sources

All were read on 2026-12-27, in the parts named. Only single facts and own calculations are used;
no table, figure or text is reproduced.

| Id | Title, year and link | Read | Access and reuse |
|---|---|---|---|
| S1 | Bhagwat, [Estimation of Coal-Cleaning Costs](https://pubs.usgs.gov/pp/1625f/downloads/ChapterG.pdf), USGS Professional Paper 1625-F, chapter G, 2009 | In full | Open; states that it is in the public domain except third-party material. Table 2 is credited to Symonds (1991), so it is not reproduced |
| S2 | Hadley, Mishra, Placha, [Optimal Fine Coal Cleaning Circuit](https://www.osti.gov/servlets/purl/774961), DOE contract DE-AC22-94PC94154, 1999 | Abstract; Tables 10, 16, 58, 59 and 61 | Open report; facts cited |
| S3 | US DOE and National Mining Association, [Energy and Environmental Profile of the U.S. Mining Industry, chapter 2](https://www.energy.gov/sites/default/files/2013/11/f4/coal.pdf), 2002 | Sections 2.3 to 2.6 in part, Table 2-7 | Open report; facts cited |
| S4 | NETL, [Unit Process: Coal Cleaning, version 02](https://edx.netl.doe.gov/resource/561dd89c-dae7-48af-b31b-ffdfb9e5065f/download), 2013 | In full; not its data sheet | Open report; facts cited |
| S5 | US EPA, [AP-42 section 11.10 Coal Cleaning](https://www.epa.gov/sites/default/files/2020-10/documents/c11s10.pdf), 1995 | In full | Open report; facts cited. Emission factors rated D or E |
| S6 | TERI for NITI Aayog, [Economic and Environmental Impact of Coal Washing in India](https://www.niti.gov.in/sites/default/files/2021-08/CoalWasheryReport.pdf), 2020 | Sections 3.1 and 5.1, Table 18 | Free to read, licence not found; facts cited. The three-product case is credited there to the IEA Clean Coal Centre |
| S7 | Pillay, Mgweba, Venkatesan, [Optimization of magnetite recovery circuits](https://doi.org/10.1051/matecconf/202541607001), MATEC Web Conf. 416, 07001, 2025 | Abstract, sections 1 to 5 | CC BY 4.0 |
| S8 | European Commission JRC, [BREF on Management of Waste from Extractive Industries](https://doi.org/10.2760/35297), EUR 28963 EN, 2018 | Coal passages only: printed pages 32, 38, 312 and Annex 4 | Reuse allowed with acknowledgement (Decision 2011/833/EU); the copy hosted by pacni.gov.uk was read |
| S9 | IPCC, [2006 Guidelines, Volume 2, chapter 4](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_4_Ch4_Fugitive_Emissions.pdf), 2006 | Section 4.1 in part, Equation 4.1.4 on page 4.12 | Free to read; facts cited. The Internet Archive copy was read |
| Pointer | [Coal](https://doi.org/10.1002/14356007.a07_153.pub4), Ullmann's Encyclopedia of Industrial Chemistry | Not read here | Licensed; no content or value used |
