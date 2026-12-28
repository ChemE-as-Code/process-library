# Tellurium recovery and refining

**Unreviewed discovery brief for [#797](https://github.com/ChemE-as-Code/process-library/issues/797) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P2. No process ID is reserved. Maturity is **not assessed**.

Numbers in parentheses point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic.

**Reference route:** copper telluride from copper refinery slimes, oxidative caustic leach, tellurium dioxide precipitation, caustic redissolution, electrowinning, melting and casting.

Three findings matter most:

1. **Tellurium held in the copper residue sets the yield.** The screen loses 119 kg Te there per tonne sold, out of 186 kg in total (*calculated*).
2. **Excess caustic sets the reagent demand.** All of it must be neutralised before the dioxide precipitates. Published leach conditions need about four times the stoichiometric caustic (*calculated*).
3. **The 99.99% grade is not yet supported by the open data.** One laboratory run reached it; the other powders in the same two sources ranged from 99.3% to 99.95% (4, 5).

## Boundary

| Decision | Reference case |
| --- | --- |
| Feed | Copper telluride filter cake from cementation on copper, at the refiner's gate. Dry assay 44 wt% Te and 40 wt% Cu, from one patent example (6, Example 1). The other 16 wt% is unresolved. Se is **ASSUMED** at 1 wt% of dry feed. Moisture, As, Sb, Pb and Ag are OPEN. |
| Inside | Leach, filtration, dioxide precipitation, redissolution, sulfide purification, electrowinning, washing, drying, melting, casting, treatment of the sulfate filtrate, bleed and fume. |
| Product | Tellurium ingot, at least 99.99 wt% Te. This is a traded grade (1, p. 2, note 4). Limits for single impurities are OPEN. |
| Functional unit | **1,000 kg of contained Te in ingot**, or 1,000 / 0.9999 = 1,000.1 kg of ingot at the grade limit (*calculated*). |
| Other outlets | Copper oxide residue, treated sulfate effluent or salt, solids from filtrate treatment, sulfide cake, fume dust, anode oxygen. |
| Outside | Copper smelting and electrorefining, slimes decopperising and cementation, selenium refining, precious metals, and purification above 99.99%. |

## Plants and engineering sources

- **Feed: Kennecott refinery, Utah.** Its circuit treats refinery slimes with copper chips under heat and agitation, and is designed for about 20 t/a Te as copper telluride (2). 5N Plus refines the material in North America (3). No refining flowsheet was found for 5N Plus.
- **Route: US EPA sector report on tellurium** (7, PDF pp. 2, 4 and 7). It names the ASARCO refinery in Amarillo, Texas, as the US producer of commercial-grade tellurium and dioxide in the mid-1990s. Its general process description covers every main step of the reference route: caustic leach of the cement, neutralisation with sulfuric acid, redissolution, sulfide purification, and electrolysis between stainless steel electrodes. It calls electrolysis the preferred purification method. It does not say which steps Amarillo used.
- **Today** neither US copper refinery refines tellurium; both export copper telluride (1, p. 1). Amarillo is therefore historical evidence for refining.

No yield, reagent or utility data from a named plant were found.

## Route selection

| Route from copper telluride | Evidence | Decision |
| --- | --- | --- |
| Caustic leach, dioxide precipitation, electrowinning | Described as general practice (7). Leach and precipitation tested on copper telluride (8, 9) | **Reference.** Precipitation allows a purification step before the cells. How much selenium it removes is OPEN: no source read here gives a split, and one reports that dissolved selenium is hard to separate from the dioxide (6, background) |
| Caustic leach, direct electrowinning | Laboratory tests on slimes (4, 5) | Variant. It saves acid, but selenium builds up in the liquor (4, Table 3) |
| Dioxide dissolved in acid, reduced with sulfur dioxide | Described as an alternative purification (7, PDF pp. 4 and 7) | Variant. No cell power, but it consumes acid and sulfur dioxide |
| Hydrochloric acid and hydrogen peroxide leach, oxychloride precipitation, bisulfite reduction | Patent example: 93% of feed Te recovered at 99.9% purity (6, Examples 1–3) | Variant. Better filtration and yield, but a chloride system without plant evidence |

The feed is copper telluride because it is a traded, plant-documented stream. Decopperised slimes also carry tellurium, but their treatment is shared with selenium and precious metals.

## Reactions

| Step | Balanced equation |
| --- | --- |
| Leach (4, Eq. 1) | Cu₂Te + 2 NaOH + 2 O₂ → Na₂TeO₃ + 2 CuO + H₂O |
| Precipitation | Na₂TeO₃ + H₂SO₄ → TeO₂ + Na₂SO₄ + H₂O |
| Redissolution | TeO₂ + 2 NaOH → Na₂TeO₃ + H₂O |
| Electrowinning | Na₂TeO₃ + H₂O → Te + 2 NaOH + O₂ |
| **Net** | Cu₂Te + 2 NaOH + O₂ + H₂SO₄ → Te + 2 CuO + Na₂SO₄ + 2 H₂O |

The feed assay gives Cu/Te = (40 / 63.55) / (44 / 127.60) = 1.825 mol/mol, slightly below Cu₂Te. For CuₓTe the leach takes 1 + x/2 = 1.913 mol O₂ per mol Te (*calculated*).

Over-oxidation to sodium tellurate must be avoided, because it is nearly insoluble in caustic and stays in the residue (6, background).

## Tellurium balance

### Splits

| Step | Value used | Basis |
| --- | --- | --- |
| Leach and filtration | 90% of feed Te to liquor | **ASSUMED.** Laboratory dissolution is over 95% under oxygen pressure at 150 °C (8) and about 91% with peroxide at atmospheric pressure (9). A patent says more than 10% of the Te stays with the copper residue in conventional practice (6, effects of the invention) |
| Precipitation | 95% of liquor Te to dioxide | Lower limit of the laboratory result at pH 4.5 (8). Reference 7 gives pH 6–6.2 for impure liquor |
| Redissolution and purification | 1% of dioxide Te to sulfide cake | **ASSUMED** |
| Electrowinning, per pass | 80% deposited | **ASSUMED** 25 g/L Te in and 5 g/L out. The upper limit of 5 g/L for spent electrolyte follows (4, §3.1.5) |
| Spent electrolyte | 90% to redissolution, 10% bled to the leach | **ASSUMED** |
| Melting and casting | 1% dross to redissolution, 0.2% fume | **ASSUMED** |

The bleed goes back to the leach so that its caustic is reused. This also gives its selenium another chance to leave with the sulfate filtrate, but how much does so is OPEN. Its Te is **ASSUMED** to stay in solution in the leach.

### Result

kg Te per 1,000 kg Te in ingot, *calculated*:

| Node | In | Out |
| --- | --- | --- |
| Leach | 1,185.6 feed + 25.3 bleed | 1,092.3 liquor + 118.6 copper residue |
| Precipitation | 1,092.3 liquor | 1,037.7 dioxide + 54.6 filtrate |
| Redissolution | 1,037.7 dioxide + 227.7 spent electrolyte + 10.1 dross | 1,265.2 electrolyte + 10.4 sulfide cake |
| Electrowinning | 1,265.2 electrolyte | 1,012.1 cathode + 253.0 spent electrolyte |
| Melting | 1,012.1 cathode | 1,000.0 ingot + 10.1 dross + 2.0 fume |
| **Overall** | **1,185.6 feed** | **1,000.0 ingot + 118.6 residue + 54.6 filtrate + 10.4 cake + 2.0 fume = 1,185.6** |

Recovery is 1,000 / 1,185.6 = **84.3%**. The feed is 1,185.6 / 0.44 = 2,694 kg dry telluride. With the other splits unchanged, 80% leach recovery gives 75.0% overall, and 95% gives 89.0%.

The filtrate line is Te sent to filtrate treatment inside the boundary. Any recovery there is OPEN, so all of it is counted as lost.

Te in the copper residue returns to the smelter. Whether it comes back in later slimes is outside this balance, so no credit is taken.

**Scale:** a 20 t/a Te feed, matching the Kennecott design (2), is 45.5 t/a dry telluride and gives 16.9 t/a refined Te (*calculated*).

## Copper and selenium

| Element | In (kg) | Out |
| --- | ---: | --- |
| Cu | 2,694 × 0.40 = 1,078 | All to residue (**ASSUMED**). Laboratory copper recovery is about 98% (8). This is **1,349 kg as CuO equivalent** (*calculated*: 1,078 × 79.55 / 63.55), which already counts all feed copper, including any left in undissolved telluride. The actual residue mass is OPEN, because the split of copper between oxide and telluride, the other solids and the moisture are unknown |
| Se | 2,694 × 0.01 = 26.9 | About 0.07 kg may stay in the ingot if it matches the best laboratory powder, 0.0071% Se (4, Table 5). To match that powder, the other 99.7% would have to leave in the residue, the filtrate or other purges. No source read here shows this for the reference route |

**The selenium split is OPEN and the sources disagree.** One reports that selenium stays in the residue during a mild caustic leach (5). Another measured 1.1–2.2 g/L Se in the leach liquor (4, Table 3), and a third says dissolved selenium is hard to separate from the dioxide even with repeated washing (6, background). Selenium was the largest impurity in most of the powders analysed (4, Tables 5 and 7).

## Reagents per tonne of refined Te

At steady state all sodium bought leaves as sodium sulfate, so the acid and salt follow from the caustic. Sodium lost with the residue and cake is neglected. The published charges are applied to the 2,694 kg feed and include the caustic in the bleed.

| Case (*calculated*) | NaOH, 100% | H₂SO₄, 100% | Na₂SO₄ |
| --- | ---: | ---: | ---: |
| Stoichiometric minimum: 1,092.3 / 127.60 × 2 × 40.00 | 685 kg | 840 kg | 1,216 kg |
| 1 mol/L at 10 L/kg, the solids loading and strength tested on slimes (4, 5) | 1,078 kg | 1,321 kg | 1,914 kg |
| 5 mol/L at 5 L/kg, the optimum for copper telluride (8, 9) | 2,694 kg | 3,303 kg | 4,784 kg |

- **Use the 5 mol/L case for the first model.** It is the only one tested on copper telluride. Recycling free caustic before neutralisation is the first improvement to study.
- **Salt load:** in that case 4,784 kg of sodium sulfate sits in about 13.5 m³ of liquor, or 355 g/L (*calculated*, no water added or removed). Check whether it crystallises with the dioxide.
- **Oxygen:** 0.90 × 1,185.6 / 127.60 × 1.913 × 32.00 = **512 kg**, for dissolved Te only and at full use. The excess is OPEN.
- **Sodium sulfide, filter aid, wash water and water make-up:** OPEN.

## Utilities

**Electrowinning (*calculated*).** Four electrons reduce Te(IV) to Te:

- Demand per volt: 4 × 96,485 / (3,600 × 127.60) = 0.840 kWh/kg.
- At 2.2 V and 84.3% current efficiency, measured at 150 A/m² and 15 g/L Te (4, Table 4): 0.840 × 2.2 / 0.843 = **2.19 kWh/kg** deposited. The source reports the same value, and patent tests report about 2.0 kWh/kg (5).
- Per tonne of refined Te: 2.19 × 1,012.1 = **2,219 kWh DC**.

The 15 g/L test matches the mean of the assumed inlet and outlet concentrations. Rectifier losses and pumping are excluded and OPEN.

**Cell size (*calculated*).** At 16.9 t/a and 8,000 h/y (**ASSUMED**) the cells need about 2,130 A, or 14 m² of cathode at 150 A/m². This is a small batch plant, so labour, holding heat and ventilation may outweigh cell power.

**Other loads.** Leach heating, oxygen compression, drying, melting, off-gas cleaning and filtrate treatment are OPEN.

## Co-products and allocation

Follow [system model §2](../system-model.md#2-multi-functionality).

1. **Subdivide first.** Electrolyte purification, electrowinning and casting serve tellurium only. The leach and residue filtration are the shared steps.
2. **Residue without a price:** if the smelter takes the copper residue without payment, tellurium is the only product and carries all burdens. Give no copper credit.
3. **Residue sold:** the price ratio decides. Annual prices for 2025 are estimated at $150/kg for 99.99% Te in Europe (1, p. 1) and 490 US cents/lb, or $10.80/kg, for US copper cathode (10). The ratio is 13.9, above the limit of 5, so the rule gives **economic allocation**. With 2024 prices it is 8.6, so the choice holds.

At full cathode price the copper is worth 1,078 × 10.80 = $11,643 against $150,000 for tellurium. Tellurium then carries 92.8% of the shared burdens (*calculated*). The residue is worth less than cathode, so the true share is higher. By contained metal mass the share would be 48.1%, a sensitivity case only.

The sulfate filtrate is a waste treated inside this boundary. Its treatment burden goes to tellurium, because the filtrate arises after the shared leach. Selenium in it gets no credit. Revisit this only if a recovery route and a receiving process are established.

The telluride enters with its own upstream burden, which is OPEN. Its price terms and the source of its copper also matter: part of the copper is metal added by the copper refinery for cementation, so returning it closes a loop with that refinery.

## Library interfaces

| Item | Relation |
| --- | --- |
| [Primary copper brief](777-primary-copper-smelting.md) | Ends at anode slimes and leaves slime refining outside. This brief starts at copper telluride. **Decopperising and cementation between the two are not covered by either brief.** The Te content of those slimes is OPEN |
| [Thin-film PV brief](1660-thin-film-pv-modules.md) | Possible user. At its 68 t Te/GW, 16.9 t/a supports about 0.25 GW/y (*calculated*). It lists semiconductor-grade CdTe as a gap, so further purification and CdTe synthesis lie between the two |
| [#796](https://github.com/ChemE-as-Code/process-library/issues/796) selenium | **No current link for the filtrate.** The [selenium brief](796-selenium-recovery.md) accepts decopperised anode slimes and defines no inlet for this liquor. Selenium recovery from the filtrate is a possible future integration. It needs a filtrate assay, a recovery route and an agreed inlet in #796. Until then the filtrate, with about 4 g/L Te in the 5 mol/L case (*calculated*), is treated within #797 |
| `chlor-alkali-1` | Caustic soda at 50 wt%. The first model needs 5,389 kg of solution per tonne of Te (*calculated*). Check chloride against the cell electrodes |
| `sulfuric-acid-1` | Acid at 98.5 wt%, 3,354 kg per tonne of Te (*calculated*) |
| `asu-1` | Gaseous oxygen. The pipeline scale is far larger than this demand, so delivered oxygen is more likely |
| [Sodium sulfate and sulfide brief](1364-sodium-sulfate-sodium-sulfide.md) | Possible sulfide supplier. The sulfate here carries Se and Te, so it is not a saleable salt without cleaning |
| `copper-sx-ew-1` | Not a source of telluride, because it has no anode slimes |
| `tellurium` in `lci/open/metals-alloys.yaml` | Screening estimate for climate change. Compare with it later; do not use it as an input |

Site grid power is the default.

## Hazards and emissions

- Oxygen under pressure with hot caustic at 150 °C needs its own hazard study.
- Tellurium dioxide fume from melting, and acid contact with tellurides or sulfides, need enclosure and gas treatment. Hydrogen telluride and hydrogen sulfide are the concern (our engineering judgement).
- The EPA report expects selenium toxicity in residues and wastewater, and lead and selenium in waste electrolyte (7, PDF pp. 7–8). It published no measured rates.
- Air and water limits are OPEN. The EU non-ferrous metals BREF could not be reached for this brief.

## Open points

1. Yields, reagents and metered utilities from an operating telluride refinery.
2. A full telluride assay with moisture, Se, As, Sb, Pb and Ag.
3. Selenium split across leach, precipitation and electrowinning, and proof of 99.99% ingot over repeated batches.
4. Free caustic recycle, bleed rate and sodium sulfate outlet, with a treatment method for Se and Te in the filtrate.
5. Commercial terms for the telluride and the copper residue.
6. Which entry owns slimes decopperising and cementation.

## Next deliverable

**One block flow diagram with a stream table per tonne of refined Te**, for the 5 mol/L leach. It should include filtrate treatment, close Te, Cu, Se, Na, S and water, and compare the case with and without caustic recycle. Settle points 2 and 6 first. Process ID, acceptance and further stages remain with the maintainers.

## Source register

Read on 2026-12-28. Facts are restated with their source; no text, table or figure is copied.

| No. | Source | Read status and terms |
| --- | --- | --- |
| 1 | [USGS, Mineral Commodity Summaries 2026, Tellurium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tellurium.pdf) | Both pages read. US government public domain |
| 2 | [Rio Tinto, Turning slime into solar panels](https://www.riotinto.com/en/news/stories/slime-into-solar) | Read. Company page, all rights assumed reserved. Facts only |
| 3 | [Rio Tinto, release on the start of tellurium production, 2022](https://www.riotinto.com/en/news/releases/2022/rio-tinto-starts-tellurium-production-at-kennecott) | Read. As 2 |
| 4 | [Sarangi et al., Sustainability 15, 11919 (2023)](https://doi.org/10.3390/su151511919) | Main text and Tables 1–7 read. Laboratory work on slimes with 24.7% Te. CC BY 4.0 |
| 5 | [US 9,630,844 B2 (2017)](https://patents.google.com/patent/US9630844B2/en) | Description and examples read in part. 1 kg slimes samples. Public patent, facts only |
| 6 | [JP 5843069 B2, Mitsubishi Materials (2016)](https://patents.google.com/patent/JP5843069B2/en) | Background and Examples 1–4 read in machine translation. Its remarks on conventional practice come from a competing applicant. Public patent, facts only |
| 7 | [US EPA, Identification and Description of Mineral Processing Sectors and Waste Streams, Tellurium](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-tel.pdf) | Text read in full; the flow diagrams are missing from the file. Federal report that cites a licensed encyclopedia, so only process facts are used |
| 8 | [Xu et al., Hydrometallurgy 196, 105436 (2020)](https://repository.tudelft.nl/record/uuid:5eb1351d-1f58-431f-abe0-dda543c94c1d) | **Abstract only.** Laboratory work on copper telluride. Copyrighted, facts only |
| 9 | [Xu et al., Journal of Cleaner Production 272, 122723 (2020)](https://repository.tudelft.nl/record/uuid:22bce056-7ce0-461c-9beb-9448baedd0aa) | **Abstract only**; the caustic strength and solids loading come from a search extract and need checking. Copyrighted, facts only |
| 10 | [USGS, Mineral Commodity Summaries 2026, Copper](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf) | Price table read. US government public domain |
| – | [Ullmann's, Tellurium and Tellurium Compounds](https://doi.org/10.1002/14356007.a26_177.pub2) | Discovery pointer from the issue. Not read here, no value used |

Patent status and freedom to operate were not checked.
