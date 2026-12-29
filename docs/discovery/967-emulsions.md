# Emulsions: cationic bitumen road emulsion

[Issue #967](https://github.com/ChemE-as-Code/process-library/issues/967) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a rapid-setting cationic bitumen emulsion with about 65 % bitumen, made in a colloid mill.**
Hot bitumen and an acidic soap solution meet in the mill, and the emulsion is cooled and stored. Nothing is
polymerised. One tonne takes 663 kg of bitumen, 332 kg of water and 5 kg of chemicals. If the bitumen arrives hot,
heating the soap takes 49 MJ. If it arrives cold, it needs another 147 MJ, so **the state in which bitumen is
delivered decides the energy use**. The route runs today at named French plants. Measured mill power, cleaning water
and heat losses are the main gaps.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Why this product

"Emulsions" names a state of matter, not a product. Bitumen emulsion fits the issue best because emulsification is
the whole process, and plant documents are public.

| Candidate | Decision |
| --- | --- |
| **Cationic bitumen emulsion** | **Selected** |
| Emulsion polymers (PVC, latexes) | Rejected. The droplets are a reaction medium and the product is a polymer. `coverage.yaml` lists emulsion polymerisation as an uncovered variant of `pvc-1`; see also the [paste PVC brief](1666-paste-pvc.md) |
| Food emulsions | Rejected here. See [margarine](804-margarine-shortening.md), [dairy spreads](766-dairy-spreads-desserts.md) and [processed cheese](749-processed-cheese.md) |
| Creams and ointments | Rejected here. See [dermatologicals](946-dermatologicals.md) |
| Microemulsions | Belong to #1093. They are thermodynamically stable, while this product is not [1, section 3.5] |
| Spray emulsions, the vendor plant linked in the issue | Rejected. No composition or balance could be taken from the page, and no value from it is used |

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Bitumen droplets in water, positively charged, rapid-setting | Use: road surface dressing [2, p. 11] |
| Grade | Nominal 65 % bitumen, 35 % water phase. US type CRS (cationic rapid-setting) | [2, p. 11]; [3, col. 5 l. 19–21] |
| Specification | European cationic grades follow EN 13808 [4, section 2.1]. Class and limits **OPEN** | Standard not read |
| Mean droplet size | Design target 5 µm, ASSUMED | 4.4–5.8 µm measured in a similar 60 % emulsion [5, col. 6, Table 1]. A review gives 5–10 µm for colloid mills [1, section 4] |
| **Functional unit** | **1 t of emulsion with 66.3 % bitumen**, at 80 °C, in the storage tank | Recipe [3, col. 5 l. 3–8] |

- **Inside:** bitumen day tank and any reheating, soap preparation, milling, cooling, storage, loading, and cleaning.
- **Outside:** making bitumen, emulsifier, acid and salt; the import depot; transport; road laying; polymer or latex
  modification; cold asphalt mixing.

## Routes and demonstrated scale

| Route | Evidence | Decision |
| --- | --- | --- |
| **Colloid mill, continuous, with soap made in batches** | Commercial. Collonges-au-Mont-d'Or (France): 25–30 t/h, at most 400 t/day [6, p. 26]. More plants below | **Reference** |
| Same mill under pressure, above 100 °C | Patent run at 150 kg/h with 80 % binder at about 125 °C [7, col. 14 l. 12–33] | Variant for stiff or polymer-modified binder. Commercial scale **OPEN** |
| High internal phase ratio: slow mixing at 70–95 % bitumen, then dilution | Described in a review, with droplets near 1 µm [1, section 4]. Scale **OPEN** | Variant for very fine droplets |

**Plants found for the reference route**

| Plant | Output | What it shows |
| --- | --- | --- |
| Périgueux | 46,369 t of binders in 2018 [8, p. 17] | Makes emulsions and modified bitumen, on this site since 1929; inspected in July 2025 [9, p. 2] |
| Dax | 8,863 t of binders in 2018 [8, p. 17] | Same company. Share of emulsion **OPEN** |
| Bressols | 5,465 t of binders in 2018 [8, p. 17] | Small site, electrically heated [8, pp. 21–22] |
| Martigues | About 30,000 t/a and at most 200 t/day, planned [2, pp. 11, 24] | Authorisation dossier of 2018. Actual output **OPEN** |
| Five Repsol plants in Spain and Portugal | Producing in 2018, tonnage not given [4, section 3.6] | Same process steps |

A four-plant group that includes Périgueux makes more than 60,000 t of emulsion a year [9, p. 2]. In 1974, EPA counted
about 50 emulsion plants in the United States [10, Table 1, p. 2 of the text]. The deployment evidence for this route can
therefore be recorded as **verified, commercial**.

**Proposed size:** 30,000 t/a on one 25 t/h line, or 1,200 h/a at full rate (ASSUMED, from [2] and [6]).

## Process steps

| Step | Reference case | Sources and range |
| --- | --- | --- |
| 1. Bitumen feed | 130 °C, ASSUMED within the range | 116–127 °C [3, col. 2 l. 55–57]; 130–140 °C [4, section 4.1]; 150–160 °C [6, p. 27] |
| 2. Soap | Weigh emulsifier, acid and salt; mix into water at 50 °C; pH 3–5 | 45 °C, 13 m³ batch tanks [6, p. 26]; 50 °C [2, p. 25]; pH [3, col. 2 l. 47–50] |
| 3. Milling | Rotor and stator, continuous, 3 kWh/t ASSUMED | Rotor 1,000–6,000 rpm, gap 0.25–0.5 mm [1, section 4] |
| 4. Mill outlet | 93 °C, *calculated* below | 80–90 °C [4, section 4.1]; 80–110 °C [6, p. 27] |
| 5. Cooling | Water-cooled exchanger to 80 °C | 80 °C [2, p. 25]. At Collonges the mill discharges into the exchanger at 1–3 bar [6, p. 26] |
| 6. Storage | Insulated, heated tank | 30–85 °C [6, p. 26] |

The acid turns the water-insoluble amine into a soluble salt, which stabilises the droplets [2, p. 25].

## Balance per tonne

The recipe is a typical formulation printed in a patent [3, col. 5 l. 3–8], for tests at 10–20 US gal/h
[3, col. 2 l. 64–66]. It is a laboratory recipe, not a plant record.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Bitumen | 663.0 | Emulsion, before losses | 1,000.0 |
| Water | 332.0 | | |
| Emulsifier, commercial diamine type | 3.5 | | |
| Concentrated hydrochloric acid | 0.7 | | |
| Calcium chloride | 0.8 | | |
| **Total** | **1,000.0** | **Total** | **1,000.0** |

**Closure residual: 0.0 kg.** The printed percentages add up to 100.00. The product line is set equal to the feed, so
this does not test plant losses.

- **Losses:** 0.1–0.2 kg/t of coarse particles on a 640 µm sieve, *calculated* from 0.01–0.02 % for unmodified bitumen
  [11, Table 2, col. 13–14]. Water vapour, tank residues and off-spec batches are **OPEN**.
- **Acid:** at 37 wt% (ASSUMED), 0.7 kg holds 0.26 kg of HCl. That equals 0.78 kg of the 33 wt% acid from
  `hydrogen-chloride-1` (*calculated*).
- **Plant check:** the Martigues dossier plans 10,500 m³ of water for 30,000 t [2, p. 31], or 350 kg/t. That is its
  35 % water phase counted as water.

**The chemicals vary more than the main phases.** The recipe must be fixed with the chosen emulsifier:

| Source | Bitumen, % | Emulsifier, kg/t | Acid solution, kg/t | Soap pH |
| --- | ---: | ---: | ---: | --- |
| **Reference** [3, col. 5 l. 3–8] | 66.3 | 3.5 | 0.7, "concentrated" | 3–5, general range |
| [5, col. 4 l. 53–65 and Table 1] | 60 | 1.5 | 2.2, at 22° Baumé | 1.8, given for the emulsion |
| [11, col. 12 l. 33–44, col. 13 l. 4–6] | 70 | 1.5 (*calculated*) | 1.2 at 37 % (*calculated*) | 2.1 |
| [12, col. 8 l. 61–66, col. 9 l. 1–9] | 65 | 4.3 (*calculated*) | Set by pH | 2 |

## Heat and power

**Method.** The heat capacity of bitumen follows the US Bureau of Standards equation at a specific gravity of 1.0:
*c* = 4.1868 × (0.388 + 0.00045 *T*), in kJ/(kg K) with *T* in °F [13, p. 26, eq. 5]. Its tests on one asphalt agreed
within 2 % [13, p. 30]. The water phase is treated as water at 4.18 kJ/(kg K) [1, section 5].

**Mill outlet temperature** (*calculated*, no heat loss):

- Mixing 663 kg of bitumen at 130 °C (mean 2.06 kJ/(kg K)) with 337 kg of soap at 50 °C gives 89.3 °C.
- Mill work of 3 kWh/t adds 4.0 K, giving **93.3 °C**.
- With bitumen at 155 °C and the same soap, the result is 106 °C. The mill then has to run under pressure. This fits
  the 80–110 °C and 1–3 bar reported at Collonges [6, pp. 26–27].
- Check: for 70 % bitumen at 145 °C and soap at 45 °C the method gives 99 °C, against about 90 °C reported in a small
  test [11, col. 13 l. 1–8]. Heat loss may explain the gap, but the patent does not say.

| Duty, per tonne of emulsion | MJ | kWh | Status |
| --- | ---: | ---: | --- |
| Water phase, 337 kg from 15 to 50 °C | 49.3 | 13.7 | *Calculated*, 15 °C ASSUMED |
| Bitumen delivered at 130 °C or hotter | 0 | 0 | Hot-delivery case, ASSUMED |
| Bitumen heated from 15 to 130 °C | 147.2 | 40.9 | Cold case, *calculated* |
| Emulsion cooled from 93.3 to 80 °C | −36.2 | −10.1 | *Calculated* |
| Mill electricity | 10.8 | 3.0 | ASSUMED |
| Tank and pipe heat losses, pumps, stirrers | – | – | **OPEN** |

**Heat recovery.** The cooling duty could cover up to 73 % of the water heating (36.2 / 49.3, *calculated*, ideal).
Périgueux already returns part of its warmed cooling water to the soap [9, p. 4]. The recovered share is **OPEN**.

**Mill power is not settled.** One patent describes two mills for other bitumen emulsions:

| Mill | Data | *Calculated*, kWh per m³ |
| --- | --- | ---: |
| Blunt-blade mill, ordinary bitumen | 10 hp, 90–120 US gal/min [14, col. 2 l. 7–11] | 0.27–0.36 |
| Fine-gap mill, oxidised bitumen and clay slurry | 50–150 hp, 25–30 US gal/min [14, col. 8 l. 19–25] | 5.5–20 |

These are rated powers for different products, so they do not bound the reference case. At 10 kWh/t the calculated outlet
would already pass 100 °C, so such a mill would need cooler feeds or pressure.

**Two plant figures not used as design values.** The Martigues dossier expects 500 MWh/a of electricity for the whole site
[2, p. 31]. Charged entirely to emulsion that is 16.7 kWh/t, but it also covers other activities. The same dossier rates
the emulsion cooler at 1,500 kW [2, p. 29]. The mill passes 10 m³/h [2, p. 25], so this would remove about 540 MJ/t at a
density of 1 t/m³ (ASSUMED), far above our 36 MJ/t. The rating basis is **OPEN**.

## Water and cleaning

- **Process effluent:** the Martigues dossier expects none, because all process water leaves in the product [2, p. 58].
- **Cooling water:** about 55 m³ in 2024 at Périgueux, 0.6 % of the site's water [9, p. 4].
- **Other water:** 65 % of the 9,263 m³ taken there in 2024 went into emulsion [9, p. 5]. The other 35 %, about 3,240 m³
  (*calculated*), is not a cleaning figure: a road contractor shares the meter [9, p. 7].
- **Cleaning between products:** volume, frequency and treatment are **OPEN**. Running similar grades in sequence and
  returning rinse water to the soap are options to test, not sourced practice.

## Library overlap

Checked on 29 December 2026.

| Entry | Relation |
| --- | --- |
| `bitumen-emulsion` in `lci/open/building-products.yaml` | A screening dataset for the same product, all inputs ASSUMED: 60 % bitumen, 39 % water, 10 kWh/t of electricity, emulsifier not counted. A process from this brief could replace it |
| `bitumen-supply` in `lci/open/fuels-supply.yaml` | Open proxy for bitumen, based on residual fuel oil |
| `refinery-distillation-1` | Supplies vacuum residue. It is a cut above 560 °C, not a tested paving grade, so using it as bitumen is a proxy |
| [Oxidised bitumen, #856](856-oxidised-bitumen.md) | Makes roofing bitumen and places emulsions outside its boundary. No duplication |
| `fatty-amines-1` | Makes dodecylamine (C12). The emulsifier in [5] is a C16–C18 propylene diamine, so there is **no direct supplier** |
| `fatty-alcohol-ethoxylates-1` | Nonionic surfactant, design brief only. Not a substitute for a cationic emulsifier |
| `hydrogen-chloride-1` | Supplies the acid at 33 wt% |
| [Calcium chloride, #741](741-calcium-chloride.md) | Supplies the salt; a brief, not a process |
| `biodiesel-1` | Possible flux: Martigues lists a vegetable oil methyl ester [2, p. 28]. Not in the reference recipe |
| `epoxidized-soybean-oil-1` | No link found |
| `lubricants-1` | Similar tank farm and blending, but one oil phase and no emulsion |
| [Flocculants, #925](925-coagulants-flocculants.md) | Its emulsion variant is a water-in-oil polymer. No overlap |
| Dispersants, #955 | No brief in the library on this date. Overlap to be checked when one exists |

No process folder or other brief covers bitumen emulsion.

## Hazards

**Not assessed.** Points a later design must study:

- **Water meeting hot bitumen.** Water trapped in an exchanger flashed in a refinery residue tank and tore the roof seam
  [6, annex 1, p. 146]. Reverse flow, exchanger leaks and wet tanks need a hazard study.
- **Mill outlet close to boiling.** The margin is about 7 K at 1 atm in the reference case and gone at 155 °C feed.
- **Chemicals.** The acid is corrosive [2, p. 27]. OSHA sets a ceiling of 5 ppm for hydrogen chloride in air
  [15, Table Z-1]. Some emulsifiers are very toxic to aquatic life [6, p. 9].
- **Bitumen fumes, hydrogen sulfide and burns.** Exposure data for this plant type are **OPEN**.

## Open points

1. Commercial recipe with a named emulsifier, its composition and the EN 13808 class.
2. Measured mill power at the target droplet size. This decides both electricity and outlet temperature.
3. Bitumen delivery temperature, storage time and tank heat losses.
4. Cleaning water, off-spec rate and how they are reworked.
5. A paving-grade bitumen source in the library, and a source for the C16–C18 diamine.
6. **For a maintainer:** whether to build this as one process, or first as a reusable emulsification step for other
   issues, as suggested on #967.

**Priority: keep P3.** The route is simple, commercial and has good plant documents, but most of the footprint will sit in
the purchased bitumen, and no library process was found that uses the product. Points 1 to 3 come first.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Al-Mohammedawi and Mollenhauer, "Current Research and Challenges in Bitumen Emulsion Manufacturing and Its Properties", *Materials* 15(6), 2026 (2022), [doi:10.3390/ma15062026](https://doi.org/10.3390/ma15062026) | Mill, droplets, variants, heat capacity of water | CC BY 4.0 |
| 2 | Asphaltex, [environmental authorisation dossier, Martigues](https://www.bouches-du-rhone.gouv.fr/content/download/30267/177566/file/Dossier.pdf), version 2, December 2018 | Planned plant | Published by the prefecture; site under Licence Ouverte 2.0 unless stated otherwise. Applicant's document, facts only |
| 3 | [US 4,370,170](https://patents.google.com/patent/US4370170A/en) | Reference recipe, temperatures, pH | US patent, facts only |
| 4 | Repsol Lubricantes y Especialidades, [environmental product declaration GlobalEPD EN15804-014](https://www.aenor.com/documents/d/guest/GlobalEPD%20EN15804-014%20emulsiones_en), bituminous emulsions, 2018 data | Process steps and temperatures | No open licence found, facts only. No impact results used |
| 5 | [US 4,007,127](https://patents.google.com/patent/US4007127A/en) | Droplet size, second recipe | US patent, facts only |
| 6 | Burgeap for Appia Liants Émulsions, [hazard study, Collonges-au-Mont-d'Or](https://www.rhone.gouv.fr/index.php/contenu/telechargement/52669/289623/file/Annexe8.pdf), 1 September 2022. PDF page numbers | Operating plant, accident record | Published by the prefecture; Licence Ouverte 2.0 except third-party content. Facts only |
| 7 | [US 5,374,672](https://patents.google.com/patent/US5374672A/en) | Pressurised variant | US patent, facts only |
| 8 | Eurovia Liants Sud-Ouest, [authorisation dossier, Bressols, part 1](https://www.tarn-et-garonne.gouv.fr/contenu/telechargement/22496/136283/file/EUROVIA%20LSO%20-%20Partie%201%20-%20Dossier%20administratif%20(2020-07-09).pdf), July 2020 | Output of three plants | As source 2 |
| 9 | DREAL Nouvelle-Aquitaine, [inspection report, Eurovia Liants Sud-Ouest, Périgueux](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/ai5gl0xMa0wI9i8zWI7laAUgyKoaqUvh), 20 August 2025 | Current operation, water | State document; Géorisques applies the Licence Ouverte |
| 10 | US EPA, [development document EPA-440/1-75/049-a](https://www.epa.gov/sites/default/files/2020-03/documents/paving-roofing-tars-asphalt_dd_1975.pdf), paving and roofing materials, 1975 | Number of US plants | In-house US government study. Its daily tonnages and water flows are not used: those plants also blow asphalt |
| 11 | [US 9,115,296 B2](https://patents.google.com/patent/US9115296B2/en) | Third recipe, sieve residue, heat check | US patent, facts only |
| 12 | [US 5,045,576](https://patents.google.com/patent/US5045576A/en) | Fourth recipe | US patent, facts only |
| 13 | US Bureau of Standards, [Miscellaneous Publication 97](https://nvlpubs.nist.gov/nistpubs/Legacy/MP/nbsmiscellaneouspub97.pdf), *Thermal Properties of Petroleum Products*, 1929 | Heat capacity of bitumen | US government work |
| 14 | [US 5,981,632](https://patents.google.com/patent/US5981632A/en) | Mill power | US patent, facts only |
| 15 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Exposure limit | US regulation |

**Not used:** the Ullmann and Kirk-Othmer chapters were not read, and only their topic is noted on the issue. A
Eurobitume conference paper (2012) gives emulsion inventory results per tonne of bitumen, but as primary fuels, from which
plant electricity cannot be recovered.
