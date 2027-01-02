---
stage: design-brief/v1
issue: 1226
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: nitrogen-organics
family_note: ''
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
# Pyrrole by dehydrogenation of pyrrolidine

[Issue #1226](https://github.com/ChemE-as-Code/process-library/issues/1226) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3.
Unreviewed discovery brief. No process ID reserved; calculation maturity *not assessed*.

**Recommendation: model the gas-phase dehydrogenation of pyrrolidine over palladium on silica, then vacuum distillation to at least 99% pyrrole.** One tonne of pyrrole needs about **1,174 kg of pyrrolidine** and releases about **63 kg of hydrogen** (*calculated*). The minimum set by the reaction is 1,060 kg of pyrrolidine.

Three points decide how far this can be used:

- **The general route is industrial; this version of it is not proven.** BASF wrote in 1985 that pyrroles are made industrially by dehydrogenating pyrrolidines, for example over palladium on alumina [1, 1:14–16]. Our data come from a laboratory tube with palladium on silica [2].
- **The main rival is furan and ammonia.** A US government profile names pyrrole as a use of furan [3, p. 1]. The best open run gives a lower yield, 80%, and needs about 4 t of steam per tonne [4].
- **Pyrrolidine is not made in the library.** Its possible raw materials, 1,4-butanediol and tetrahydrofuran (THF), are.

Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line. **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source.

## Product and where it ends

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Isolated pyrrole, C₄H₅N, CAS 109-97-7, a liquid | Boils at 129.7 °C [5] |
| Pyrrole | At least 99 wt% | Limit **ASSUMED**. Reached in a purification example [6, 3:45–46] |
| Water and pyrrolidine | Below 0.1 wt% each | Limits **ASSUMED**. Reached in the same example [6, 3:46–48] |
| Colour, inhibitor, shelf life | **OPEN** | Fresh pyrrole is colourless and darkens in air [5] |
| Storage | Under nitrogen, cool and dark | **ASSUMED**, because of the darkening |
| **Functional unit** | **1,000 kg of pyrrole contained in the product, at the plant gate** | At exactly 99% this is 1,010 kg of liquid (*calculated*) |
| Capacity | 100 t/a, or 12.5 kg/h over 8,000 h/a | **ASSUMED**. No plant size was found |

The industrial sales grade is **OPEN**. The limits above are our own choice, and the purification example reaches them [6, 3:45–48].

### Monomer or derivative

| Substance | Relation to this brief |
| --- | --- |
| **Pyrrole, distilled and stabilised** | **The product. The boundary ends here** |
| Polypyrrole ([#1313](https://github.com/ChemE-as-Code/process-library/issues/1313)) | Outside. A polymer made from the monomer |
| N-Methylpyrrole and other N-alkylpyrroles | Outside. They carry the alkyl group from their own feed, such as N-methylpyrrolidine, so they are parallel products and not made from this one |
| Ring-substituted pyrroles, dyes, drugs | Outside |
| Pyrrolidine | Outside, **upstream**. It is the saturated ring and the feed of this route. Making it from pyrrole would run the process backwards |
| 2-Pyrrolidone and N-methyl-2-pyrrolidone | Outside. These are lactams from butyrolactone; see [brief #737](737-2-pyrrolidone.md) and `n-methyl-2-pyrrolidone-1` |

Data for N-methylpyrrole must not stand in for pyrrole. Some patents below mix the two, and we say which is which.

## Routes

| Route | Open process evidence | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Pyrrolidine, dehydrogenated over palladium** | Feed, conversion, product mass and purity over 200 h [2, 2:56–71 and 3:12–23]. Matching purification [6] | Named as the industrial method for pyrroles in 1985, without plant or tonnage [1, 1:14–16]. The runs used here are laboratory size | **Reference** |
| Furan and ammonia over gamma-alumina, with steam | Feed, recovered furan and pyrrole for three runs [4, 2:41–56 and 3:2–19] | Pyrrole is a named use of furan [3, p. 1], without route or plant. Runs of 84 to 214 minutes | **Main alternative** |
| Furan and ammonia over molybdenum or vanadium oxide | Conversion per pass only 7–10%, by weight of furan [7, cols. 5–6, table] | **OPEN** | Not selected |
| 2-Butene-1,4-diol and ammonia over silver and palladium | 50% conversion, 35% yield for pyrrole itself [1, Table 2, Example 16] | One laboratory run | Not selected: low yield. The better yields in the patent are for N-methylpyrrole |
| 2,5-Dimethoxytetrahydrofuran and ammonia over zeolites | Full conversion at 400 °C with up to 85.7% selectivity to pyrrole [8, Table 1, Example 1] | Laboratory coil, 6 h runs [8, 8:9–12] | Not selected: at least 1.97 t of a special feed per tonne, and 0.96 t of methanol to recover (*calculated*). See the note on the name below |
| Coal tar or bone oil | Named as past sources [7, 1:8–11]. No content, yield or purity | **OPEN** | Not selected |
| Acetylene and ammonia over bauxite | Named only [7, 1:11–15] | **OPEN** | Not selected |

**Name of the dimethoxy feed.** The headings of Tables 1 and 2 in the patent print "1,4-". That cannot be right, because position 1 of the ring is the oxygen. The patent's formula allows alkoxy groups only on carbons 2 to 5 [8, 1:38–54], and Table 3 names the methyl homologue as 2-methyl-2,5-dimethoxytetrahydrofuran [8, Table 3]. We therefore read the feed as the 2,5-isomer.

### Why pyrrolidine

1. **It has the clearest statement of industrial use.** BASF says so in a patent [1, 1:14–16]. The matching statement for furan names no route [3, p. 1].
2. **It reaches the assumed grade in open sources.** One patent makes the crude [2] and another purifies a dirtier crude from the same reaction [6]. For the furan route we found no purity and no purification step.
3. **The yield is higher and lasts longer.** 95% on feed (*calculated*) with steady activity beyond 200 h [2, 2:66–71]. The furan route reached 80% in its best run, and its longest reported stretch is 18 h [4, 5:31–36].
4. **It is a clean gas-phase step.** Hydrogen is the only co-product of the main reaction, and it can be recycled or burned.

**What would change the choice.** A permit, producer statement or plant record showing furan and ammonia at a named site today would make that route the reference, if it also gave a purity. The furan route needs one step fewer than making pyrrolidine first, a drawback BASF itself points out [1, 1:19–24].

### Scale and producers

- **Pyrrole, United States.** The substance does not appear in the 2024 federal production survey [9]. Sites report from 25,000 lb (11.3 t) in a year, with exceptions [10]. The gap is therefore no proof that nothing is made or imported.
- **Pyrrolidine, United States.** Production plus imports was 550,000 to 1,000,000 lb in 2023 (249–454 t, *calculated*). The only site listed is a BASF import office [9].
- **Producer, plant size and share of each route:** **OPEN**.

**Deployment of the selected configuration remains unverified.** The industrial statement covers the route in general and an alumina catalyst. It does not cover this silica catalyst, and it is 41 years old.

## Boundary and flowsheet

**In:** pyrrolidine, formic acid, start-up hydrogen, nitrogen, regeneration air, heat, cooling, power.
**Out:** pyrrole, net hydrogen, distillation residue, vent, regeneration gas, spent catalyst.
**Outside:** pyrrolidine production, palladium refining, residue disposal, packing and transport, all derivatives.

| Step | What happens | Reference value |
| --- | --- | --- |
| 1. Vaporise and mix | Pyrrolidine vapour joins recycled hydrogen | 680 L of hydrogen per 225 g [2, 2:61–63], or 9.6 mol per mol (*calculated*) |
| 2. React | Tubes in a molten-salt bath, palladium on silica gel | 420 °C, 1 L of catalyst for 225 g/h [2, 2:56–65] |
| 3. Condense | Crude pyrrole drops out; hydrogen goes on | −10 °C [2, 2:64–65] |
| 4. Recycle gas | Hydrogen returns; the amount made leaves | 3 m³/h returned and 633 L/h released, for 1 kg/h of feed [2, 3:12–20] |
| 5. Bind pyrrolidine | Formic acid ties up the remaining base | To pH 7 [6, 3:43–44] |
| 6. Distil under vacuum | Forerun back to step 5, main cut to product | 85 mbar, 65 °C at the top [6, 3:45–47]. Reflux ratio 1:1 [6, 2:61–62] |
| 7. Store | Nitrogen blanket | **ASSUMED** |
| Regeneration | Air at low oxygen content burns off deposits, very exothermic | Reported for palladium on alumina [11, 3:15–18]. Conditions for silica **OPEN** |

**Why step 5 is needed.** Pyrrole, pyrrolidine and water form azeotropes, so plain distillation does not remove the last pyrrolidine well [6, 1:27–30]. Sulfuric acid also works, but the example left 0.6–2% water in the product [6, 3:25–35]. Formic acid gave less than 0.1% [6, 3:46–48].

**Keep pyrroline low.** This half-dehydrogenated ring polymerises and also adds to pyrrole. The resin then blocks the catalyst [2, 1:51–57]. With ordinary silica gel, the yield fell from about 87% to 80% within eight hours [2, 3:2–6]. The silica grade is therefore part of the design, not a detail.

## Reactions

| Reaction | Role |
| --- | --- |
| C₄H₉N → C₄H₅N + 2 H₂ | Main reaction, pyrrolidine to pyrrole |
| C₄H₉N → C₄H₇N + H₂ | Pyrroline, the unstable intermediate |
| C₄H₄O + NH₃ → C₄H₅N + H₂O | Furan route |
| C₄H₈O₂ + NH₃ → C₄H₅N + 2 H₂O + H₂ | Butenediol route |
| C₆H₁₂O₃ + NH₃ → C₄H₅N + H₂O + 2 CH₄O | 2,5-Dimethoxytetrahydrofuran route |

**Least feed per 1,000 kg of pyrrole**, *calculated* with molar masses in g/mol [12]: pyrrole 67.089, pyrrolidine 71.121, hydrogen 2.016, furan 68.074, ammonia 17.031, water 18.015, butenediol 88.105, THF 72.106, dimethoxytetrahydrofuran 132.158, methanol 32.042.

| Route | Least feed, kg | Set free, kg |
| --- | --- | --- |
| **Pyrrolidine** | **1,060.1 pyrrolidine** | 60.1 hydrogen |
| Furan | 1,014.7 furan and 253.8 ammonia | 268.5 water |
| Butenediol | 1,313.3 butenediol and 253.8 ammonia | 537.1 water and 30.0 hydrogen |
| Dimethoxytetrahydrofuran | 1,969.9 dimethoxytetrahydrofuran and 253.8 ammonia | 268.5 water and 955.2 methanol |

## Material balance

### The measured hour

From Example I [2, 2:61–67]: 225 g/h of pyrrolidine gives 208 g/h of condensate with 96–98% pyrrole, at 99.7% conversion. We take 97%, the middle.

| Quantity, *calculated* | At 96% | **At 97%** | At 98% |
| --- | ---: | ---: | ---: |
| Pyrrole contained, g/h | 199.7 | **201.8** | 203.8 |
| Molar yield on pyrrolidine fed | 94.1% | **95.1%** | 96.0% |
| Hydrogen made with it, g/h | 12.0 | **12.1** | 12.2 |
| Mass not accounted for, g/h | 5.0 | **4.9** | 4.8 |
| Share of the feed | 2.2% | **2.2%** | 2.1% |

The patent claims yields of 95% or more [2, 2:4–5], which fits. **The last two rows are a real gap in the data.** The patent does not say where this mass goes. Uncondensed vapour, light gases and deposits on the catalyst are possible, but none was measured.

### Whole process

**ASSUMED:**

- **95% of the pyrrole in the crude reaches the product.** In the sulfuric-acid example, 95% of the pyrrole charged was distilled over, counting all fractions [6, 3:37–39]. The formic-acid example collected a main cut of only 200 g from 500 g and does not report the rest [6, 3:43–47]. Reaching 95% therefore needs the forerun and later cuts to be reworked.
- Formic acid scales with unconverted pyrrolidine. The example used 59 g for 500 g of feed [6, 3:43–44] that held 77.4 g of pyrrolidine (*calculated* from fractions 2 and 3 [6, 3:15–18]). That is 0.76 kg per kg. The acid strength is not stated, so the mass is as supplied.
- Unconverted pyrrolidine is not recovered.
- Product impurities, start-up hydrogen, nitrogen and regeneration air are left out.

| In | kg/t pyrrole | Out | kg/t pyrrole |
| --- | ---: | --- | ---: |
| Pyrrolidine | 1,173.9 | **Pyrrole in product** | **1,000.0** |
| Formic acid, as supplied | 2.7 | Hydrogen, net | 63.3 |
| | | Pyrrole lost in distillation | 52.6 |
| | | Other organics in the crude | 29.0 |
| | | Unconverted pyrrolidine | 3.5 |
| | | Formic acid, now in the residue | 2.7 |
| | | **Residual, not identified** | **25.5** |
| **Total** | **1,176.6** | **Total** | **1,176.6** |

The table closes only because the residual is shown. It is **2.2% of the pyrrolidine**, carried over from the measured hour. It comes from the reactor data, not from rounding.

**Steps:** crude pyrrole 1,000 / 0.95 = 1,052.6 kg. Crude condensate 1,052.6 / 0.97 = 1,085.2 kg. Pyrrolidine 1,085.2 × 225 / 208 = 1,173.9 kg. Hydrogen 2 × 1,052.6 / 67.089 × 2.016 = 63.3 kg. Unconverted pyrrolidine 0.3% of the feed = 3.5 kg. Other organics 1,085.2 − 1,052.6 − 3.5 = 29.0 kg.

- **Residue:** the four organic lines make 87.9 kg/t. Treat it as organic waste for incineration (**ASSUMED**). Its composition is **OPEN**.
- **Hydrogen:** 703 m³ at 0 °C and 1 atm. At a lower heating value of 241.8 MJ/kmol it holds 7.6 GJ (*calculated*). This value is for 25 °C with the water formed leaving as vapour, so it equals the formation enthalpy of water vapour, −241.8 kJ/mol, with the sign reversed [12]. **Reference fate: burned on site (ASSUMED).** It could be sold only after removal of organic traces, whose content is **OPEN**.
- **Circulating hydrogen:** 3,548 m³, or 319 kg. That is five times the net output.

### Checks

- **Hydrogen.** Full conversion of 1 kg of pyrrolidine gives 630 L (*calculated*). The patent releases 633 L [2, 3:17–19]. It calls this the quantity formed by dehydrogenation, so it may be a calculated figure and not an independent measurement.
- **Longer run.** At 1 kg/h over 5 L, the condensate held 97–98% pyrrole after 100 h and 96–97% after 200 h [2, 3:20–22]. No product mass is given, so this supports the purity but not the yield.
- **Other catalysts.** On palladium on alumina, 65% of the pyrrolidine became pyrrole per pass [11, 2:35–37]. Yields with recycle were above 90% "in most cases" across several compounds [11, 2:47–52]. BASF's crude held 72% pyrrole and 14% pyrrolidine [6, 3:4–5], which is about 85% conversion if nothing else formed (*calculated*).

### Sensitivity

Each row reruns the whole balance with one change.

| Case | Pyrrolidine, kg/t | Net hydrogen, kg/t |
| --- | ---: | ---: |
| **Reference** | **1,174** | **63.3** |
| No loss in purification | 1,115 | 60.1 |
| 97% recovery, as with methyl formate [6, 4:7–10] | 1,150 | 62.0 |
| 90% recovery (**ASSUMED**) | 1,239 | 66.8 |
| Crude at 96% or 98% pyrrole | 1,186 or 1,162 | 63.3 |
| Ordinary silica gel, 87% then 80% yield [2, 3:2–6] | 1,283 then 1,395 | 63.3 |

Reactor yield matters most, and it depends on the catalyst staying clean.

## The furan route, for comparison

The same 95% recovery is **ASSUMED** here, although no open source shows a purified product. Feeds come from the measured moles; *calculated* per tonne of pyrrole.

| | Example 1 | Example 2 | Example 3 |
| --- | ---: | ---: | ---: |
| Source | [4, 2:41–56] | [4, 3:2–9] | [4, 3:12–19] |
| Temperature, °C | 380–410 | 485–500 | 480–490 |
| Catalyst | Freshly regenerated | Freshly regenerated | Reused without regeneration |
| Furan converted to pyrrole per pass | 56.0% | 61.9% | 62.9% |
| Yield on furan consumed | 61.2% | 68.4% | 80.4% |
| Furan consumed, kg/t | 1,745 | 1,561 | 1,328 |
| Ammonia fed, kg/t | 1,615 | 794 | 766 |
| of which reacted, kg/t | 267 | 267 | 267 |
| Steam fed, kg/t | 8,636 | 4,244 | 4,095 |

- **Example 3 flatters the route.** The patent found yields 6–12% higher on reused catalyst than on fresh [4, 3:25–32]. Examples 2 and 3 together give 74.4%, or 1,436 kg of furan.
- **Steam cannot simply be dropped.** With nitrogen in its place the yield was 22% and the catalyst fouled badly [4, 3:40–48].
- **Separation is harder than it looks.** Water dissolves about 45 g/L of pyrrole at 25 °C [5]. The 4,378 kg of water in Example 3 could hold about 197 kg, or 19% of the pyrrole made (*calculated*, without the effect of ammonia). The water must be stripped.
- **Where the other furan goes** is reported only as unidentified high-boiling products [4, 2:48–50]. It is 260 kg/t in Example 3.

## Energy

No source gives plant energy for either route. This is a **screening estimate** from the recipe, before any heat recovery.

| Duty per tonne of pyrrole | How calculated | GJ |
| --- | --- | ---: |
| Vaporise pyrrolidine | 16.5 kmol × 37.6 kJ/mol | 0.62 |
| Heat its vapour, 25 to 420 °C | 16.5 kmol × 55.2 kJ/mol | 0.91 |
| Heat circulating hydrogen, 25 to 420 °C | 158.3 kmol × 11.55 kJ/mol | 1.83 |
| Heat of reaction | 15.7 kmol × 111.8 kJ/mol | 1.75 |
| Vacuum distillation | 1,130 kg overhead, reflux 1:1, 42 kJ/mol | 1.41 |
| **Total before heat recovery** | | **6.5** |

- **The reaction takes up heat.** A patent calls it quite endothermic [11, 1:66–69]. Our +111.8 kJ/mol is for 25 °C, not 420 °C. It uses gas formation enthalpies of −3.5 kJ/mol for pyrrolidine and 108.3 for pyrrole [12].
- **One property value was rejected.** The package also lists 137.7 kJ/mol for gaseous pyrrole. With its own liquid value of 63.1, that implies a heat of vaporisation of 74.6 kJ/mol. Its vapour-pressure data give 40–43 (*calculated*). The 108.3 is an estimate by the Joback method, and it implies 45.2.
- **Distillation** counts 1,000 kg of product and 130 kg of forerun, scaled from 60 g per 500 g [6, 3:45]. The rework of later cuts is not counted.
- **Hydrogen could supply much of this heat.** Burning the net hydrogen gives 7.6 GJ on the lower heating value, slightly more than the total above. This is not proof of self-sufficiency: the salt bath needs heat above 420 °C, and furnace losses are **OPEN**.
- **Heat exchange** between reactor outlet and inlet could save part of 2.7 GJ of vapour heating. Its size is **OPEN**.
- **Not estimated:** recycle compressor, cooling to −10 °C, vacuum system and regeneration. All **OPEN**.

## Catalyst

Example I holds 10 g of palladium chloride per litre of silica gel [2, 2:56–59], or 6.0 g of palladium (*calculated*). At 100 t/a the feed is 14.7 kg/h, which needs about 65 L of catalyst at the test loading (*calculated*).

If the charge were thrown away after 200 h, one tonne would use 157 g of palladium (*calculated*). **This is an illustration, not a consumption figure.** Activity was still unchanged at that point [2, 2:67–69]. Real life, number of regenerations and palladium loss are **OPEN**.

## Hazards and emissions

**Not assessed.** What the sources show:

- **Pyrrole** has a flash point of 39 °C, closed cup [5]. Hazard classes, exposure limits and transport entry are **OPEN**.
- **Pyrrolidine** ships as UN 1922, flammable and corrosive, packing group II [13].
- **Hydrogen at 420 °C** circulates through the reactor. Air for regeneration must be kept apart from it.
- **Regeneration** is very exothermic and can destroy the catalyst if it runs too hot [11, 3:18–23].
- **Distillation residue** contains reactive pyrroles. The patent limits the bottom temperature because more impurities form outside its range [6, 1:59–61].
- **US threshold quantities.** They are tested per process, not against everything held on site. Both rules count any use, storage, manufacture, handling or on-site movement of the substance as part of a process. Connected vessels, and separate vessels placed so that they could share in a release, count as one process [14, § 68.3; 15, para. (b)].

| Rule | Listed substances here | When it applies | Limits and exemptions that matter here |
| --- | --- | --- | --- |
| EPA Risk Management Program, 40 CFR part 68 | Furan 5,000 lb and anhydrous ammonia 10,000 lb, both as toxic; hydrogen 10,000 lb, as flammable [14, § 68.130] | A process holds **more than** the threshold [14, §§ 68.10(a) and 68.115(a)] | Mixtures below 1 wt% are not counted. A toxic substance at 1 wt% or more is left out where its partial pressure is shown to be below 10 mm Hg. A flammable mixture at 1 wt% or more counts with its whole weight, unless shown not to have NFPA flammability rating 4. Some uses and laboratory work are exempt [14, § 68.115(b)] |
| OSHA Process Safety Management, 29 CFR 1910.119 | Furan 500 lb and anhydrous ammonia 10,000 lb [15, Appendix A] | A process involves the listed quantity **or more** [15, para. (a)(1)(i)] | Retail facilities, oil or gas well drilling or servicing, and normally unoccupied remote facilities are exempt [15, para. (a)(2)] |
| The same OSHA rule, flammables | Category 1 flammable gases, and liquids with a flash point below 37.8 °C | A process involves 10,000 lb or more on site in one location [15, para. (a)(1)(ii)] | Two exceptions: hydrocarbon fuel used only as workplace fuel, if not part of a process with another covered chemical; and such liquids in atmospheric tanks or transfer, kept below their normal boiling point without chilling [15, para. (a)(1)(ii)(A)–(B)] |

Furan and ammonia matter for the furan route, hydrogen for the selected route. **Whether either rule applies to a given plant is OPEN.** That needs the quantity in each process, the vessel layout and the mixture compositions, and none of these is known.

## Overlap in the library

| Item | Relation |
| --- | --- |
| `coverage.yaml` | Had no pyrrole or pyrrolidine entry. This change adds an unranked `pyrrole` entry without a covering process |
| `chemicals/chemicals.yaml` | Neither pyrrole nor pyrrolidine is registered. A process folder must add both |
| `processes/` | No folder makes pyrrole or pyrrolidine |
| `1-4-butanediol-1`, `thf-1` | Make the raw materials BASF names for pyrrolidine [1, 1:16–18]. One laboratory run turned THF into pyrrolidine at 61.4% yield [4, 4:61–68]. That would mean about 1,940 kg of THF per tonne of pyrrole (*calculated*, outside this balance) |
| [Furan, #1013](1013-furan.md) | Names pyrrole as a use. Supplies the feed if the alternative is chosen |
| `ammonia-1` | Supplies ammonia for pyrrolidine or for the furan route |
| [2-Pyrrolidone, #737](737-2-pyrrolidone.md) | A lactam with a similar name. No shared step |
| [Acridine, #744](744-acridine.md) | Another nitrogen ring compound, but recovered from coal tar. No shared step |
| [Quinoline and isoquinoline, #1227](1227-quinoline-isoquinoline.md) | Other nitrogen ring compounds. That brief recovers quinoline from a coal-tar oil by acid extraction, while this one makes pyrrole from pyrrolidine. No shared feed, step or product. Coal tar is also a past source of pyrrole [7, 1:8–11], but that route is not selected here |
| [Polypyrrole, #1313](https://github.com/ChemE-as-Code/process-library/issues/1313) | Would buy this product |

**Propose a separate candidate for pyrrolidine.** Until then it enters as a bought feed with no upstream data.

## What the next tiers need

**Tier 1, sourced conceptual data:**

1. Dated evidence of a plant and its route. A permit or producer statement would do.
2. An upstream record for pyrrolidine.
3. An industrial sales specification, with colour and inhibitor.
4. An explanation of the 2.2% residual, from an off-gas analysis.

**Tier 2, flowsheet design, in addition:**

1. Vapour–liquid data for pyrrole, pyrrolidine and water, and a check of the azeotropes.
2. Rate and equilibrium data for both dehydrogenation steps, to size the tubes and the hydrogen ratio.
3. Measured product yield for the full formic-acid distillation, including rework.
4. Catalyst life, regeneration conditions and palladium loss.
5. Gas-loop pressure and purge composition, then compressor and refrigeration power.
6. A hazard study of the hydrogen loop and of storing a liquid that turns to resin.

**Priority: keep P3.** The balance can be modelled now. Start a process folder only after a pyrrolidine source and Tier 1 point 1 are settled.

## Source register

Read on 30 December 2026. Facts only, restated in our own words. No text, table or figure is copied. The patents used carry no copyright notice, and US patent text is typically free of copyright, according to the US patent office (USPTO). They were read as page scans from Google's patent image store.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Menig, Fischer and Baer, BASF, [US 4,560,769](https://patentimages.storage.googleapis.com/pdfs/US4560769.pdf), Preparation of pyrroles, 24 December 1985 | Industrial statement, butenediol route | US patent text |
| 2 | Guyer and Fritze, Cilag-Chemie, [US 3,522,269](https://patentimages.storage.googleapis.com/pdfs/US3522269.pdf), Dehydrogenation of pyrrolidine to pyrrole, 28 July 1970 | Reference reaction | US patent text |
| 3 | US National Toxicology Program, [Report on Carcinogens, 15th edition: Furan](https://ntp.niehs.nih.gov/sites/default/files/ntp/roc/content/profiles/furan.pdf). PDF page number | Use of furan for pyrrole | US government publication |
| 4 | Bordner, DuPont, [US 2,600,289](https://patentimages.storage.googleapis.com/pdfs/US2600289.pdf), Production of pyrroles, 10 June 1952 | Furan route, THF to pyrrolidine | US patent text |
| 5 | US National Library of Medicine, [PubChem, pyrrole](https://pubchem.ncbi.nlm.nih.gov/compound/8027), values from its Hazardous Substances Data Bank | Boiling point, flash point, solubility in water, colour | US government database. Underlying works not read |
| 6 | Pfab, Wahl and Franz, BASF, [US 5,502,213](https://patentimages.storage.googleapis.com/pdfs/US5502213.pdf), Purification of crude pyrroles, 26 March 1996 | Purification, product purity | US patent text |
| 7 | Bishop and Denton, Socony-Vacuum, [US 2,478,452](https://patentimages.storage.googleapis.com/pdfs/US2478452.pdf), Production of pyrrole, 9 August 1949 | Oxide catalysts, older sources of pyrrole | US patent text |
| 8 | Hoelderich, Hesse and Siegel, BASF, [US 4,906,758](https://patentimages.storage.googleapis.com/pdfs/US4906758.pdf), Preparation of pyrroles from dialkoxytetrahydrofurans, 6 March 1990 | Dimethoxytetrahydrofuran route | US patent text |
| 9 | US EPA, [2024 Chemical Data Reporting, public data](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), searched for CAS 109-97-7 and 123-75-1 | US volumes and sites | US government data |
| 10 | [40 CFR 711.8](https://www.ecfr.gov/current/title-40/section-711.8), persons who must report | Reporting threshold | US regulation |
| 11 | Zellner, Ansul, [US 3,008,965](https://patentimages.storage.googleapis.com/pdfs/US3008965.pdf), Dehydrogenation of nitrogen heterocyclics, 14 November 1961 | Alumina catalyst, regeneration, heat | US patent text |
| 12 | Bell and contributors, Python packages [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 and [`thermo`](https://github.com/CalebBell/thermo). `MW`; `Hfg` and `Hfl` with method `WEBBOOK`, `JOBACK` for gaseous pyrrole and `ATCT_G` for water vapour; `HeatCapacityGas` with method `TRCIG`; `VaporPressure` with methods `ANTOINE_WEBBOOK` and `LANDOLT`. Underlying works not read | Molar masses, enthalpies, heat of vaporisation, lower heating value of hydrogen | Packages under MIT |
| 13 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table | Pyrrolidine transport class | US regulation |
| 14 | US EPA, 40 CFR part 68: [§ 68.3](https://www.ecfr.gov/current/title-40/section-68.3), definitions; [§ 68.10](https://www.ecfr.gov/current/title-40/section-68.10), applicability; [§ 68.115](https://www.ecfr.gov/current/title-40/section-68.115), threshold determination; [§ 68.130](https://www.ecfr.gov/current/title-40/section-68.130), list of substances | Threshold quantities, how they are counted, exemptions | US regulation |
| 15 | [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), paragraphs (a) application and (b) definitions, and Appendix A | Threshold quantities, what counts as a process, exemptions | US regulation |

**Leads, not accessed and not used:**

- Ullmann's *Pyrrole* ([doi:10.1002/14356007.a22_453](https://doi.org/10.1002/14356007.a22_453)). The issue comment says that it names both the furan and the pyrrolidine route as industrial. Read it there.
- Japanese application JP S58-90548 A, *Production of pyrrole*, from furan and ammonia over silica–alumina. Google Patents refused our request.

**Read, no values used:** European patent EP 0 067 360 B1 (BASF), the palladium catalyst whose crude is purified in [6]. The European Patent Office gives no open licence for its text.
