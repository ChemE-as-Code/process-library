# Arsenic trioxide and arsenic metal

Sourcing brief for [#1584](https://github.com/ChemE-as-Code/process-library/issues/1584), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. No process ID is reserved. Calculation maturity and review are **not assessed**, and no design is approved.

**Recommendation.** Take **refined arsenic trioxide recovered from the arsenic-bearing flue dust of a copper smelter** as the reference product: roasting of the dust, volatilisation of As(III) oxide, condensation and dust collection to a crude oxide, and refining of that crude oxide by sublimation. **Arsenic metal by carbothermic reduction of the refined oxide** is a named variant with its own gate. The smelter itself stays outside the boundary; the dust enters the model as a by-product of the host process, and the allocation choice is the first thing a later LCI has to settle.

Arsenic is not made for its own sake. All of it is a by-product of copper, lead and gold metallurgy or of roasting arsenopyrite (S1, World Resources). World production was about 61 000 t of arsenic trioxide (gross weight) in 2025, with Peru, China and Morocco together above 95 % of it, against a year-end capacity of about 81 000 t; the United States has produced none since 1985 (S1). The quantity is small, but the stream is the dominant arsenic emission path of non-ferrous metallurgy, which is why a dataset is worth having even at this tonnage.

## Route comparison

| Route | What the open source reports | Decision |
| --- | --- | --- |
| **Roast the dust, condense the oxide** (reference) | S2: crude flue dust holds up to 30 % As2O3; it is mixed with a little pyrite or galena and roasted, the gases pass a cooling flue of brick chambers ("kitchens") that fall from 220 °C to 100 °C or below, and the condensate is 90–95 % As2O3. S3 and S4 describe the same conventional route: crude oxide condensed from roaster gas in cooling flues, baghouses or electrostatic precipitators. S5 (review, CC BY) puts the crude product generally at 90–98 wt% As2O3, with S, Sb, Bi, Pb, Fe and Cu as the impurities. | **Reference.** Simple, high throughput, the only route with industrial operating evidence at this scale. |
| **Refine by resublimation** (reference refining step) | S2: the crude oxide is resublimed in a reverberatory furnace, the vapour passing a settling chamber and about 40 further kitchens, to give 99–99.9 % white arsenic; baghouse dust at 90 % As2O3 is reprocessed. S5: Fe and Cu stay in the residue because they are less volatile, while part of the Sb, Bi and Pb follows the arsenic and needs repeated sublimation or fractional condensation; multistage refining reaches 99–99.999 % (2N–5N). | **Reference**, as the finishing step. |
| **Refine by leaching and crystallisation** | S2: the fumes are pressure-leached in an autoclave with water or mother liquor, the oxide recovered by vacuum cooling crystallisation and centrifuged to 99 % white arsenic. S6 crystallises the oxide from the **scrubbing water** of the smelter gas instead (dust collected hot, at or above 250 °C and preferably 300 °C, so that arsenic stays in the gas; scrubbing at about 60 °C where the solubility is about 33 g/L; crystallisation at pH ≤ 2), then washes the crystals in 100 g/L hydrochloric acid below 30 °C to dissolve the co-crystallised gypsum: 97.46 → 99.46 wt% As2O3 in its first example, 300 g in and 280 g out, and 89.47 → 99.36 wt% in its second, 300 g in and 255 g out. | Strong alternative, and the one that fits a smelter with wet gas cleaning. Not the reference because it needs the host's acid-plant water loop to be in the model. |
| **Hydrometallurgical recovery from the dust** | S3 (US Bureau of Mines): slurry the dust, reduce and dissolve the arsenic with SO2, precipitate As2O3 by adding concentrated sulfuric acid to 40–50 % acid and cooling to 25 °C or below. Example 1, on a copper smelter dust of As 25.9, Zn 15.7, Cu 4.06, Fe 1.31 wt%: the SO2 leach dissolved 80 % of the arsenic and 87 % of the zinc, and 82 % of the feed arsenic was recovered as arsenic trioxide crystals; the patent gives 50–80 % as the general range. S5 reports lab results in the same family: 99 % As extraction by ultrasound-assisted alkaline leaching of copper-smelting flue dust (0.4 M NaOH + 0.2 M Na2S, 80 °C, 45 min) and 95.86 % As precipitation during acidic pressure leaching (30 g/L H2SO4, 0.6 MPa O2, 160 °C, 180 min) with 98.95 % copper leached. | Not selected: lower arsenic recovery than the dry route (S3) or still laboratory scale (S5). It is the route to revisit if the by-product metals (Zn, Cu, Bi, In) are to be recovered as well. |
| **Low-temperature reductive roasting** | S5, Table: copper-smelting flue dust at 300–400 °C for 2–3 h with 5 % coal and 0.2–0.3 mL/g H2SO4 volatilised about 98 % of the arsenic, left 0.57 % As in the residue and gave As2O3 of 99.05 % purity. Laboratory scale. | Promising (it would merge roasting and refining), but a single lab result. Keep as a sensitivity, not as the design. |
| **Metal by carbothermic reduction** (variant) | S7 (1922, US Smelting, Refining & Mining): vaporise the oxide — "the trioxide recovered from the bag-house dust of a smelting plant" — and pass the vapour through a column of coke or charcoal above red heat; the elementary arsenic is not re-oxidised by the carbon dioxide formed and is condensed as a solid in a cooling chamber. The patent insists the condensing section be airtight and that a deep bed of hot reductant be kept above the downtake, so that no free oxygen meets the arsenic vapour. No yield, temperature or throughput is given. S5: metallic arsenic is above 90 % after direct recovery and reaches 4N after vacuum refining. | **Named variant.** The usual commercial metal route; conditions are open. |
| **High-purity metal (≥ 5N)** | S5: refined As2O3 → metallic arsenic → deep purification by a chlorination–distillation–reduction route (over the trichloride), repeated sublimation or vacuum distillation, or zone refining. Trace Sb, Bi, Pb, Se, Te and S set the specification. S1: the semiconductor grade is 99.9999 %. | Out of scope here; a later finishing module. |
| **Fix the arsenic and dispose of it** | S5: scorodite crystallisation from a real hydrometallurgical waste acid at pH 1.1, Fe/As = 2, 95 °C, 10 h removed 99.99 % of the arsenic and gave a residue leaching 0.13 mg/L As by TCLP, against the 5.0 mg/L limit of S9; the review warns that scorodite stability depends on crystallinity, pH, redox and Fe/As and should never be reported without its synthesis and exposure conditions. Lime–ferric coprecipitation (Fe/As = 1.05, lime to pH 5.5, 70 °C) took a copper-smelting waste acid from 10 034 to 900 mg/L As, 81.4 % in that stage. | The competing outlet where there is no market. Belongs in the same model as the alternative fate of the arsenic, not as a separate process. |

## Boundary and basis

| Item | Value | Status |
| --- | --- | --- |
| Reference product | Refined arsenic trioxide, 99.0 wt% As2O3, dry powder, drummed | **ASSUMED**; the commercial grade in S2 is 99–99.9 % and S6 reaches 99.4 % |
| Variant product | Arsenic metal, commercial grade, minimum 99 % As (the grade S1 prices) | ASSUMED |
| Capacity | 5 000 t/a of refined As2O3 in 8000 h/a, 625 kg/h | **ASSUMED**. For scale: world capacity is about 81 000 t/a and the single Belgian plant about 1 500 t/a (S1) |
| Geography | Generic site next to a non-ferrous smelter | ASSUMED |
| Feed | Copper smelter flue dust, As 25.9, Zn 15.7, Cu 4.06, Fe 1.31 wt% | Measured composition of S3's Example 1; the remainder of the dust is not stated there and is **ASSUMED** inert below |
| Feed state | Dry collected dust, ambient, pneumatically conveyed in closed systems | ASSUMED |

**Inside the boundary:** closed receipt and storage of the dust, mixing with the pyrite or galena addition, roasting, hot dust removal, the condensation train (cooling flue or kitchens) and the baghouse behind it, resublimation refining with its own condensation train, packing, the arsenic-bearing residues and their stabilisation, and the gas cleaning of every vent.

**Outside:** mining, smelting and converting (the host process), production of the sulfuric acid from the roaster SO2, downstream arsenic acid and wood preservatives ([#1268](https://github.com/ChemE-as-Code/process-library/issues/1268)), semiconductor-grade finishing, and final landfill of the stabilised residue.

**Allocation.** Under the cut-off rules of [`docs/system-model.md`](../system-model.md), the dust is the output of the smelter, and two readings are possible: (a) the dust is a **waste** the smelter sends for treatment, so it arrives here burden-free and this process is a treatment activity; or (b) the dust is a **co-product** of the smelter carrying an allocated share of its burden. The library has no primary copper smelter, so neither can be computed today. The brief records the question and leaves it to the maintainer; reading (a) is the cut-off default and is what the recommendation above assumes. Note that the United States regulator drew its own line in the same place but differently: recovery of the trioxide from smelting is "primary mineral processing", while making arsenic metal and arsenic acid from the trioxide is chemical manufacturing (S2).

## Process concept (reference route)

1. Receive and store the dust in closed silos. Blend in a small pyrite or galena addition, which S2 states prevents arsenites forming during roasting and keeps the residue low in arsenic.
2. Roast. The arsenic leaves as As4O6 vapour (S5 writes the step as 2 As2O3(s) → As4O6(g), with the sulfidic phases oxidised first: 2 As2S3 + 9 O2 → 2 As2O3 + 6 SO2). Temperature, hearth type and residence time are open; the industrial anchor for a dearsenifying roast is S5's El Indio case, a 14-hearth 6.5 m roaster at 500–700 °C with below 0.5 % O2 for about 3 h, which took an enargite concentrate from 7.2 to 0.48 wt% As, about 94.5 % extraction.
3. Remove the entrained solids **hot**, above the arsenic condensation range, so the dust does not carry the product away. S6 does this at or above 250 °C, preferably 300 °C, for exactly this reason.
4. Condense. The classical train is a cooling flue of brick chambers falling from 220 °C to 100 °C or less (S2), followed by a baghouse. S8 warns that slow cooling through **170–245 °C** forms glassy arsenic, which sticks and plugs the train, and proposes a vortex quench with 1–3 s residence to below 150 °C instead; it reports a treated gas at 0.15–0.35 mg/m³ As and 16–20 mg/m³ dust. Whether the quench route or the kitchen route is taken changes the whole cooling duty and the condenser inventory.
5. Send the cleaned, SO2-bearing gas to acid making (`sulfuric-acid-1` in the library) and the calcine back to the smelter.
6. Refine the crude oxide by resublimation (S2) into refined As2O3; the non-volatile residue goes to stabilisation.
7. **Variant:** vaporise refined As2O3 and reduce it over a hot coke or charcoal bed, condensing metallic arsenic in an airtight cooled chamber (S7).

## Balance per tonne of refined As2O3

An idealised feed is needed to close a balance, because S3 states only four elements of its dust. **ASSUMED feed** (arsenic taken entirely as the trioxide, the other metals as their common oxides, the remainder inert):

| Dust | wt% | kg per t product |
| --- | ---: | ---: |
| As2O3 | 34.20 | 1085.19 |
| ZnO | 19.54 | 620.15 |
| CuO | 5.08 | 161.28 |
| Fe2O3 | 1.87 | 59.44 |
| Unspecified non-volatile matter | 39.31 | 1247.35 |
| **Total** | **100.00** | **3173.41** |

**ASSUMED splits:** 95 % of the feed arsenic volatilises in the roaster, between S5's two anchors of 94.5 % (industrial multiple-hearth) and about 98 % (laboratory low-temperature roasting); 99 % of the volatilised arsenic is captured in the condensation train and baghouse; the crude oxide is 95 wt% As2O3, inside S5's 90–98 % band; refining recovers 97 % of the arsenic in the crude oxide into the refined product; 10 kg of impurity per tonne stays in the 99 % product and the rest leaves with the refining residue. None of these four numbers is sourced, and together they set the result.

| kg per t refined As2O3 | In | Out |
| --- | ---: | ---: |
| Flue dust | 3173.41 | |
| Refined As2O3, 99 wt% | | 1000.00 |
| Roasted calcine, back to the smelter | | 2088.75 |
| Refining residue, to stabilisation | | 74.34 |
| As2O3 to the stack | | 10.31 |
| **Total** | **3173.41** | **3173.41** |

Mass closes exactly, by construction. Arsenic, in kg: 821.91 in the dust, against 749.82 in the product, 41.10 in the calcine, 23.19 in the refining residue and 7.81 to the stack — 821.91 out. Oxygen follows the arsenic: every arsenic stream here is the trioxide, in which arsenic is 75.74 wt% and oxygen 24.26 wt% (atomic masses from S10). **Sulfur does not close**, and deliberately so: the idealised feed carries none, while a real dust carries sulfates and sulfides and the roaster gas carries SO2 to the acid plant. Quantifying that sulfur needs a dust analysis the open sources do not give, and it is the first gap to fill.

Intermediates, for sizing: 1030.95 kg of As2O3 vapour leaves the roaster per tonne of product, and 1074.34 kg of crude oxide (1020.62 kg As2O3 plus 53.72 kg of co-condensed impurity) is fed to refining. The calcine holds 1.97 wt% As, well above the 0.57 % of S5's laboratory case; if the roaster reached that figure the dust demand would fall by about 3 %.

**The stack number is the LCI's centre of gravity.** 10.31 kg of As2O3 per tonne of product, 7.81 kg as arsenic, follows from an ASSUMED 99 % capture and nothing else. The measured anchors are: the EPA 1983 tests on the ASARCO-Tacoma arsenic plant fabric filter gave an outlet of 3.17 mg/dscm and 0.15 kg/h of arsenic, an average collection efficiency above 99 % (S4); fugitive emissions of that arsenic trioxide plant were estimated at about 15 Mg/a in 1982 and about 6 Mg/a after the controls of the Tripartite Agreement, both EPA engineering estimates the agency itself calls imprecise (S4). At our ASSUMED 5 000 t/a, 6 Mg/a of fugitives alone would be 1.2 kg As per tonne of product, so the fugitive and the stack paths are of the same order and both have to be in the inventory.

## Arsenic metal variant

As2O3 + 3 C → 2 As + 3 CO, the reaction behind S7. Stoichiometric bound per tonne of arsenic metal: **1320.3 kg** of As2O3 and **240.5 kg** of carbon in, **560.8 kg** of CO out; 1560.8 kg in and 1560.8 kg out. With the 99 % refined oxide of the reference case, 1333.7 kg of product oxide is needed per tonne of metal. Real practice needs excess carbon and loses arsenic to the condenser vent and to the spent bed, and S7 gives no figure for either: the carbon demand and the metal yield are **open**. The carbon monoxide is a fuel and a hazard and has to be burnt; its arsenic content on leaving an imperfect condenser is unknown.

## Supply chain and library links

Checked on this branch: `coverage.yaml` and the process manifests list no arsenic producer. `lci/open/metals-alloys.yaml` already carries an `arsenic-trioxide` proxy activity with a single literature GWP (Nuss and Eckelman 2014, CC BY), and `lci/open/coverage/candidates.yaml` has `arsenic-metal-trioxide` as an open activity. A real process would replace that proxy. None of the fits below is implemented, and all are **unconfirmed**.

| Process | Possible role | To confirm |
| --- | --- | --- |
| *(missing)* primary copper smelter, [#777](https://github.com/ChemE-as-Code/process-library/issues/777) | Supplier of the flue dust and the host for the allocation decision | The library's biggest gap for this brief. [#1063](https://github.com/ChemE-as-Code/process-library/issues/1063) (lead) and [#1023](https://github.com/ChemE-as-Code/process-library/issues/1023) (gold) are alternative hosts |
| `sulfuric-acid-1` | Takes the SO2 of the roaster gas; supplies acid to the wet variants | Gas strength and the arsenic specification an acid plant will accept |
| `hydrated-lime-1` | Lime for neutralisation and for the calcium arsenate or Fe–As stabilisation step | Lime per kg of arsenic fixed, which depends on the chosen fixation route |
| `coke-oven-1` / `iron-steel-1` | Coke or charcoal for the metal variant; S7 allows either | Reactivity, ash and sulfur of the bed material |
| `copper-sx-ew-1` | Not a supplier: it is the hydrometallurgical copper route, which makes no arsenic-bearing flue dust. Named here only so the distinction is on record | — |
| `waste-incineration-1`, `wwtp-*` | Not suitable for arsenic residues; a stabilised-residue landfill activity is missing | — |

Neighbouring candidates whose off-gas or dust carries the same chemistry: [#852](https://github.com/ChemE-as-Code/process-library/issues/852) antimony, [#1169](https://github.com/ChemE-as-Code/process-library/issues/1169) zinc, [#1249](https://github.com/ChemE-as-Code/process-library/issues/1249) sulfur dioxide supply, [#789](https://github.com/ChemE-as-Code/process-library/issues/789) gallium (which consumes high-purity arsenic as GaAs), [#1268](https://github.com/ChemE-as-Code/process-library/issues/1268) wood preservation (the dominant consumer, through arsenic acid). The specialist chapter record is [#836](https://github.com/ChemE-as-Code/process-library/issues/836).

## Hazards

- **Carcinogenicity and the occupational limit.** The United States limit for inorganic arsenic is 10 µg/m³ as an 8-hour average, with an action level of 5 µg/m³ at which monitoring and medical surveillance start; the definition covers every inorganic arsenic compound **except arsine**, measured as As (S11). That limit, three orders of magnitude below ordinary dust limits, is what makes this process a closed-handling design: every transfer, the packing station and the residue handling are containment problems before they are process problems.
- **Arsine.** S11 notes that hydrogen gas can react with inorganic arsenic to form arsine, which has its own and much lower limit, 0.05 ppm (0.2 mg/m³) (S12). Any point where an acid or a reducing gas meets an arsenide — the wet routes, the spent reductant bed of the metal variant, wetted residues — is an arsine point.
- **Glassy arsenic.** Slow cooling through 170–245 °C forms a sticky glassy deposit that plugs the condensation train (S8). A plugged train is both a production loss and an emission event.
- **Waste classification.** In the United States a waste leaching 5.0 mg/L or more of arsenic by TCLP is hazardous waste D004, and discarded arsenic trioxide is listed waste P012 (S9). The stabilisation target is therefore a number, not a judgement.
- **Carbon monoxide** in the metal variant, and **SO2** in the roaster gas.
- The historical record is the warning: the one United States plant closed in 1985 under the cost of air-quality compliance (S2, S4), not for lack of a market.

## Weakest numbers and open questions

1. **The dust.** One four-element analysis from a 1983 patent (S3) stands for the feed. Its sulfur, lead, antimony, bismuth and sulfate content, its particle size and the arsenic speciation are unknown, and every one of them drives the roaster, the condensation train and the residue.
2. **The four split assumptions** of the balance (volatilisation 95 %, capture 99 %, crude purity 95 %, refining recovery 97 %) have no source at this configuration. The result — and especially the stack emission — is only as good as these.
3. **Roaster conditions.** Temperature, atmosphere, residence time and the pyrite or galena addition rate for a *dust* feed are open; the El Indio figures (S5) are for a concentrate.
4. **Energy.** No open figure was found for fuel, power or cooling per tonne, for either the roaster or the resublimation furnace. No property data were collected either: a model needs the vapour pressure of As4O6 and of elemental arsenic, which the sources read here do not give, so they must come from thermochemical tables.
5. **Metal variant:** carbon demand, condenser temperature profile, yield and the arsenic left in the vent are all open (S7 gives none).
6. **Residue fate.** Whether the arsenic that does not become product is stabilised as scorodite, as a Fe–As sludge or as calcium arsenate changes the reagent demand, the residue mass and the long-term release; S5 is explicit that scorodite stability claims are meaningless without their conditions.
7. **Allocation** of the dust between waste treatment and by-product, which no number in this brief can settle.

**Next deliverable:** a block flow diagram of the reference route with a gas-side energy balance over the roaster, the hot dedusting and the condensation train, plus a sourced dust analysis to replace the idealised feed. Accepting this brief and updating the Project fields remain with the maintainer. No automatic progression to 3D.

## Source register

| ID | Source | Licence and use |
| --- | --- | --- |
| S1 | [USGS Mineral Commodity Summaries 2026, Arsenic](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-arsenic.pdf) (E. K. Schnebele), read 2026-12-28 | US government work, public domain. World and capacity tonnages, producing countries, grades and price. |
| S2 | [US EPA, *Technical Background Document, Identification and Description of Mineral Processing Sectors and Waste Streams: Arsenic*](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-ars.pdf), read 2026-12-28 | US government work, public domain. Conventional flowsheet, kitchen temperatures, crude and refined purities, the leaching alternative, the regulatory boundary. Its own figures are quoted from Kirk-Othmer and Bureau of Mines sources; only the EPA text was read, and it is restated here in our own words. |
| S3 | [US 4 401 632 A](https://patents.google.com/patent/US4401632A/en), Madsen et al., US Dept. of the Interior, 1983; full text read from the USPTO scan | US patent. Flue dust analysis (Example 1), the SO2 leach route and its recoveries, and the description of the conventional pyrometallurgical practice. |
| S4 | [51 FR 27956](https://www.epa.gov/sites/default/files/2016-02/documents/51_fr_27956.pdf), National Emission Standards for Inorganic Arsenic, 1986-08-04, pp. 28007–28008 read | US government work, public domain. Fabric filter outlet concentration and mass rate, collection efficiency, fugitive emission estimates, and the status of the ASARCO-Tacoma arsenic plant. |
| S5 | Cui, Wang, Li et al., *Arsenic Separation from Arsenic-Bearing Materials and Preparation of Arsenic Products: Recent Advances*, **Materials** 19 (2026) 4518, [10.3390/ma19214518](https://doi.org/10.3390/ma19214518); full text read through Europe PMC | **CC BY 4.0.** Route survey; crude and refined purity bands; the El Indio roasting case; low-temperature roasting, alkaline and pressure-leaching figures; scorodite and lime–ferric figures; the purification chain to 5N. |
| S6 | [US 4 588 564 A](https://patents.google.com/patent/US4588564A/en), Sumitomo, 1986; description, examples and claims read | US patent. Hot dedusting above 250–300 °C, scrubbing-water crystallisation, the hydrochloric acid wash and its two mass-and-purity examples. |
| S7 | [US 1 433 533 A](https://patents.google.com/patent/US1433533A/en), J. F. Cullen, US Smelting, Refining & Mining, 1922; full text read | US patent. Carbothermic reduction of the oxide vapour over coke or charcoal, condensation of the metal, and the airtightness requirement. No quantitative data. |
| S8 | [US 12 097 461 B2](https://patents.google.com/patent/US12097461B2/en), 2024; description read | US patent. The glassy arsenic window of 170–245 °C, the quench concept, and the treated-gas arsenic and dust concentrations. |
| S9 | [40 CFR 261.24](https://www.ecfr.gov/current/title-40/section-261.24) and [261.33](https://www.ecfr.gov/current/title-40/section-261.33), eCFR, read 2026-12-28 | US law, public domain. D004 toxicity level 5.0 mg/L; P012 listing of arsenic trioxide. |
| S10 | [`chemicals`](https://github.com/CalebBell/chemicals) Python package (MIT) | Atomic masses: As 74.9216, O 15.999, giving As2O3 197.8414 and 75.74 wt% As. All balance arithmetic in this brief is ours. |
| S11 | [29 CFR 1910.1018](https://www.ecfr.gov/current/title-29/section-1910.1018), eCFR, read 2026-12-28 | US law, public domain. Inorganic arsenic PEL 10 µg/m³, action level 5 µg/m³, the arsine exclusion and the hydrogen–arsine warning. |
| S12 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) Table Z-1, read 2026-12-28 | US law, public domain. Arsine 0.05 ppm, 0.2 mg/m³. |
| S13 | [US EPA, *Locating and Estimating Air Emissions from Sources of Arsenic and Arsenic Compounds*, EPA-454/R-98-013](https://19january2021snapshot.epa.gov/sites/static/files/2020-09/documents/arsenic_and_arsenic_compounds.pdf), Sections 3.3.1–3.3.2 read | US government work, public domain. Confirms the kitchen flowsheet and the 90–95 % condensate purity independently of S2; no emission factor for an arsenic plant is given there. |
| S14 | Arsenic and Arsenic Compounds, Ullmann's Encyclopedia, [10.1002/14356007.a03_113.pub2](https://doi.org/10.1002/14356007.a03_113.pub2) | **Not accessed** for this brief, and not openly licensed. Named only because the issue points to it; no value in this brief comes from it. |

**Reuse.** S1, S2, S4, S9, S11, S12 and S13 are United States government works; S3, S6, S7 and S8 are United States patents; S5 is CC BY 4.0 and is cited by title, DOI and authors. Nothing is copied: every figure above is restated in our own words, and the balance tables are calculated here from the stated assumptions. S14 supplies nothing.
