# Polyaluminium chloride solution

**Unreviewed discovery brief for [#842](https://github.com/ChemE-as-Code/process-library/issues/842) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Library priority P3. Candidate ID: **not committed**. Calculation maturity and review are **not assessed**.

**Recommendation: from the broad "aluminium compounds" title, take polyaluminium chloride (PAC) as an 18 wt% Al₂O₃ solution of about 40% basicity, made from aluminium hydroxide and 32 wt% hydrochloric acid in a pressure reactor.** No process in the library makes it, and an operator has published a per-tonne material balance for this strength [1].

Numbers in brackets point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks missing data.

Four results shape the model:

- **The published feeds imply the grade.** They give a basicity of 40.1% (*calculated*), the same as the 40% grade a US patent describes as a commercial product [2].
- **There is no room for dilution water.** With 32% acid, the feeds already make a solution of 18% Al₂O₃.
- **Pressure sets the limit.** At ambient pressure the route reaches 5–10% basicity. At up to 7 atm it reaches 40–45% [2].
- **Steam and power are design allowances, not meter readings.** Measured energy use is the main gap.

## Coverage check

Checked against `processes/`, `coverage.yaml`, `lci/open/` and `docs/discovery/`.

| Library entry | What it makes | Overlap with PAC |
| --- | --- | --- |
| `alumina-1` | Smelter-grade alumina. Its hydroxide is all calcined and none is sold. | None. Possible source of the feed |
| `activated-alumina-1` | Activated alumina balls from hydroxide | None |
| `aluminium-1` | Primary metal | None. Metal feeds the high-basicity variant |
| `aluminium-sulfate-1` | Solid and liquid alum from hydroxide and sulfuric acid | Same hydroxide and a competing use, but a different acid, product and pressure |
| `aluminium-chloride-anhydrous-1` | Dry AlCl₃ from metal and chlorine | Different feed, product and phase |
| `triethylaluminium-1` | Aluminium alkyl | None |
| `lci/open/`, `polyaluminium-chloride-aluminium-hydroxide-hydrochloric-acid` | Tier-0 screening estimate, 50% basicity, counted as dry solid | **Same product**, but stoichiometry with assumed energy only. A process would replace it. |

**Result: no process overlaps.** The other compounds suggested for #842 are weaker choices:

| Compound | Why not here |
| --- | --- |
| Sodium aluminate | Has its own issue, #1277 |
| Aluminium fluoride | Has its own issue, #1105 |
| Aluminium hydroxide | An internal stream of `alumina-1`. Better handled as an added outlet there |
| Aluminium chlorohydrate, about 83% basicity | Usually made from aluminium metal, with hydrogen as a hazard [2]. Keep as a variant |

**#925 (coagulants and flocculants) also names PAC.** One process should serve both issues. A maintainer should decide which issue owns it before a folder is opened.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of PAC solution at the storage tank outlet | **ASSUMED** |
| Strength | 18 wt% Al₂O₃ | [1, p. 48] |
| Basicity, OH/(3 Al) | 40%, average formula Al(OH)₁.₂Cl₁.₈ | *Calculated* below from [1]. Close to the grade in [2] |
| Aluminium feed | Bayer aluminium hydroxide, nearly dry | [1, p. 48]. Moisture is **OPEN** |
| Acid feed | 32 wt% hydrochloric acid | [1, p. 48] |
| Capacity | 90 t/d and 330 d/a, so 29,700 t/a | [1, consent annexes and p. 44] |
| Geography | India | [1] |

**Inside:** feed storage, hydroxide charging, pressure reaction, let-down and cooling, filtration, strength adjustment, storage, and the water scrubber on the HCl vents.

**Outside:** making the hydroxide and acid, drying to powder, packaging, transport, use, and landfill of the filter residue. The residue leaves as a named waste.

The process has one product, so no allocation is needed. Scrubber water returned to the acid feed is an internal recycle (**ASSUMED**). The filing sends 3.4 kg/t to the scrubber but does not say where the scrubber liquor goes.

## Demonstrated scale by route

| Route | Evidence | Scale | Decision |
| --- | --- | --- | --- |
| **Hydroxide and HCl under pressure, low to mid basicity** | Grasim, Renukoot, India: consented capacity [3, p. 2]. Raw materials reported as consumed in 2022–24 [3, p. 4] | 72,000 t/a | **Reference** |
| Same operator, route described | Grasim, Balabhadrapuram, India [1] | 29,700 t/a consented, 82,500 t/a proposed | **Reference balance** |
| Same operator, same feeds | Grasim, Nagda, India [4, pp. 1 and 17] | 27,720 t/a, expansion to 165,000 t/a cleared | Supporting |
| Second company, same feeds | Shree Shyam Alkalies, Alwar, India [10] | 100 t/d proposed. Whether it was built is **OPEN** | Cross-check |
| Low-basicity PAC or AlCl₃ neutralised with a base | Described as commercial [2, 5]. Reaching 66% basicity makes about 1.15 kg of CaCl₂ per kg of PAC [2] | Plant scale **OPEN** | Variant |
| Reaction with aluminium metal, up to about 83% basicity | Described as the usual route to chlorohydrate [2, 5] | Plant scale **OPEN** | Variant |
| Hydroxide with HCl and H₂SO₄, then CaCO₃, with gypsum by-product | Pilot, product of 12% Al₂O₃ [6] | 500 kg per batch | Not selected |

The US made about 66,000 t of PAC in 2019, at 12 sites as counted in 2015 [5]. That covers all routes and grades.

## Process outline

1. Charge hydroxide and 30–32% hydrochloric acid to a glass-lined reactor [1, p. 27].
2. Heat and hold under pressure. The filing withholds the conditions, so patents supply them (next table).
3. Drop the batch to a dilution tank, then remove unreacted hydroxide in a filter press [1, p. 27].
4. Adjust the strength and store. The filing adds water and unnamed chemicals here [1, p. 27].

| Source | Feed | Temperature | Time | Pressure | Result |
| --- | --- | --- | --- | --- | --- |
| [7], range | AlCl₃ solution or HCl, with hydroxide in the exact ratio | 120–170 °C | 1.5–5 h | 1–7 atm absolute | OH/Al 0.5–1.5 |
| [7], example 1 | AlCl₃ solution and hydroxide | 150 °C | 5 h | Not given | OH/Al 1.2, 12.9% Al, 98% yield |
| [8], example 1 | Dry hydroxide and 33% HCl, 160 l enamelled reactor | 180 °C | 4 h, after 30 min of heating | 8 kg/cm² at the end | 19.5% Al₂O₃, 1% of the hydroxide left |
| [9], prior art | Hydroxide with HCl or AlCl₃ | 130–170 °C | 2–4 h | Not given | – |

**Reference conditions: 160 °C, 4 h, about 7 atm absolute (ASSUMED).** They lie inside [7] and need a check against vapour pressure. The product contains 9.5% Al (*calculated*), near the upper end of the 5–10% normally made in [7].

[8] checks the chemistry. Its charge of 50 kg of hydroxide and 110 kg of 33% acid gives a Cl/Al ratio of 1.55, or 48% basicity. Its product analysis also gives 48% (both *calculated*). So 180 °C reaches a higher basicity with little excess hydroxide.

## Screening balance

Overall reaction for the reference grade:

    Al(OH)3 + 1.8 HCl → Al(OH)1.2Cl1.8 + 1.8 H2O

The product is a mixture of hydrolysed species, so this formula is an average. Molar masses used: Al(OH)₃ 78.003, HCl 36.458, Al₂O₃ 101.961, H₂O 18.015 and Al(OH)₁.₂Cl₁.₈ 111.200 kg/kmol.

### Stoichiometric minimum per 1,000 kg of solution (*calculated*)

| Item | Arithmetic | Result |
| --- | --- | ---: |
| Aluminium | 180 / 101.961 × 2 | 3.531 kmol |
| Dry hydroxide | 3.531 × 78.003 | 275.4 kg |
| HCl, pure | 3.531 × 1.8 × 36.458 | 231.7 kg |
| As 32% acid | 231.7 / 0.32 | 724.1 kg |
| **Feeds in** | 275.4 + 724.1 | **999.5 kg** |
| Dissolved PAC | 3.531 × 111.200 | 392.6 kg |
| Water in the product | 1,000 − 392.6 | 607.4 kg |

The feeds fall 0.5 kg short of 1,000 kg, which is all the dilution water this grade can take. The water is 492.4 kg from the acid, 114.5 kg from the reaction and 0.5 kg added. A model must therefore not add free dilution water. Weaker acid, wet hydroxide or steam injected into the reactor would each lower the strength.

### Published balance, as filed [1, p. 48]

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Aluminium hydroxide | 288 | PAC solution, 18% | 1,000 |
| Hydrochloric acid, 32% | 723 | To scrubber | 3.4 |
| | | Filter residue | 8 |
| **Total** | **1,011** | **Total** | **1,011.4** |

| Check | Arithmetic | Finding |
| --- | --- | --- |
| Mass | 1,011 − 1,011.4 = −0.4 kg | Closes within 0.04%. The filing prints both totals as 1.011. |
| Basicity | HCl: 723 × 0.32 / 36.458 = 6.346 kmol. Cl/Al: 6.346 / 3.531 = 1.797. Basicity: 1 − 1.797 / 3 | **40.1%**, if no chloride is lost |
| Hydroxide excess | 288 / 275.4 − 1 | 4.6% over the minimum, as received |
| Hydroxide not explained | 288 − 275.4 − 8 | 4.6 kg, or 1.6% of the feed. Moisture is the likely reason (**ASSUMED**). |
| Annual quantities | 8,553.6 t/a / 0.288 and 59,647.5 t/a / 0.723 [1, p. 44] | 29,700 and 82,500 t/a, matching 90 and 250 t/d over 330 days |

**Hydroxide conversion is OPEN.** The filing gives no feed moisture or residue analysis. Two different ratios follow from its figures, and neither is a measured conversion:

| Ratio | Arithmetic | Result |
| --- | --- | ---: |
| As-received mass ratio: dry hydroxide in the product per kg of feed as received | 275.4 / 288 | 95.6% |
| Dry-basis conversion, *calculated* under the assumptions below | 275.4 / (288 − 4.6) = 275.4 / 283.4 | 97.2% |

The 95.6% counts any moisture in the feed as unreacted hydroxide, so it is not a conversion. The 97.2% holds only if the 4.6 kg gap is all feed moisture (1.6%), the 8 kg residue is all dry, unreacted Al(OH)₃, and no other aluminium is lost (all **ASSUMED**). Under those assumptions the residue is 2.8% of the dry hydroxide fed (8 / 283.4). The actual conversion needs a feed and residue analysis.

**The feed must be nearly dry.** `aluminium-sulfate-1` uses hydroxide with 12% moisture. At that moisture, 288 kg holds only 253 kg of Al(OH)₃, too little for 18% Al₂O₃.

### Cross-check with a second company

The Alwar proposal feeds 30 t/d of hydroxide and 70 t/d of 32% acid for 100 t/d of 18% solution [10, pp. 23 and 27].

| Per t of 18% solution | Alwar [10] | Balabhadrapuram [1] |
| --- | ---: | ---: |
| Hydroxide, kg | 300 | 288 |
| 32% acid, kg | 700 | 723 |
| Basicity, *calculated* the same way | 42% | 40% |
| Hydroxide above the minimum, *calculated* | 8.9% | 4.6% |
| Steam, t | 1 t/h × 24 / 100 = 0.24 [10, p. 32] | 0.27 |

The two designs agree within about 5% on feeds. The Alwar figures are round design numbers and name no residue. Its text returns the filter cake to the process [10, p. 22].

### Operating cross-check

Renukoot reports consumption per tonne "on a 10% basis" [3, p. 4]. We read this as 10% Al₂O₃, with HCl counted pure (both **ASSUMED**), and scale it by 1.8.

| Per t of 18% solution | 2022–23 | 2023–24 | Filing [1] |
| --- | ---: | ---: | ---: |
| Hydroxide, wet, kg | 0.15 × 1,800 = 270 | 0.16 × 1,800 = 288 | 288 |
| HCl, pure, kg | 0.15 × 1,800 = 270 | 0.13 × 1,800 = 234 | 231 |

The 2023–24 figures support the filed balance. The match is only as good as the rounding: one unit in the last digit is 18 kg. The 2022–23 acid figure is 17% higher and unexplained. Renukoot and Balabhadrapuram belong to the same operator, so this is not independent evidence.

## Utilities

The filing lists steam and power by plant [1, pp. 56–57]. We divide each by the PAC output. These are requirements for sizing, so treat them as upper estimates (**ASSUMED**).

| Case | PAC, t/d | Steam, t/h | Steam, t/t | Power, MW | Power, kWh/t |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Existing consent, reference** | 90 | 1 | **0.27** | 0.46 | **123** |
| Proposed addition | 160 | 2 | 0.30 | 0.46 | 69 |
| Total | 250 | 3 | 0.29 | 0.92 | 88 |

*Calculated* as t/h × 24 / (t/d) and MW × 24,000 / (t/d). The proposed addition also dries part of the solution to powder. Hydrogen heats that dryer [1, p. 27], so its heat is not in the steam figure, but its power may be.

**Steam check.** Heating 1,011 kg from 30 to 160 °C at 3.0 kJ/(kg K) takes 394 MJ, or 0.19 t of steam at 2.08 MJ/kg (heat capacity, temperatures and latent heat **ASSUMED**). This ignores heat losses and the heat of reaction, so 0.27 t/t is plausible.

**Water** is **OPEN**. The filing gives 378 m³/d for the whole addition and none for the existing plant [1, p. 53]. Alwar plans 124 m³/d for 100 t/d, or 1.24 m³/t [10, p. 30]. The balance above leaves no room for it in the product, so it may be cooling, washing or scrubbing water.

## By-products, waste and emissions

| Stream | Amount | Status |
| --- | ---: | --- |
| Filter residue, from the balance | 8 kg/t | [1, p. 48] |
| Filter residue, from the waste table | 2 t/d / 90 t/d = 22 kg/t | *Calculated* from [1, p. 58]. Nearly three times the balance. It may be wet cake or a permit allowance. |
| Residue at Renukoot | 119 t in 2023–24 [3, p. 11] | PAC output that year is not stated, so kg/t is **OPEN** |
| Vent to water scrubber | 3.4 kg/t | [1, p. 48]. Composition and stack emission **OPEN** |
| Liquid effluent | **OPEN** | Filter washing and scrubber purge |

The operator classes the residue as hazardous waste and sends it to a secure landfill [1, p. 58; 3, p. 12]. Recycling unreacted hydroxide to the reactor is possible in principle [8] and would be a useful variant.

No direct process CO₂ arises on this route. Neutralising with a carbonate would add it.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `hydrogen-chloride-1` | Makes 33 wt% acid. Dilute it to 32%, or keep 33% and allow a little free water |
| By-product acid from chlorination processes | Possible feed. Organic contamination must be checked, above all for drinking-water grades |
| Aluminium hydroxide | No library producer. `lci/open/` uses a proxy based on `alumina-1`, which counts calcination energy the feed does not need |
| Tier-0 PAC entry in `lci/open/` | Has 50% basicity and a dry-solid basis. Compare per kg of Al₂O₃, never per kg of product |
| `aluminium-sulfate-1`, `ferric-chloride-1` | Competing coagulants. Compare by dose and treated water quality, not by mass |

**Consumers.** The main US uses are drinking water and wastewater treatment, then paper, textiles and antiperspirants [5]. No process in the library links to PAC today. Likely first users are drinking water treatment (#1117), `utility-wwtp` and the `wwtp-*` plants if chemical phosphorus removal is added, and a future papermaking process. `kraft-pulp-1` stops at pulp.

## Hazards

- **Hot acid under pressure.** Glass-lined or similar equipment is needed, with relief to a scrubber. Lining failure exposes steel to hot hydrochloric acid.
- **HCl vapour** at acid unloading, charging, let-down and filtration.
- **Corrosive product.** The solution in [8] had a pH of 0.9.
- **Gelling.** [7] warns that concentrated solutions can gel at OH/Al above 1.2. This product sits at that limit. Storage life and temperature limits need data.
- **Hydrogen** arises only in the metal variant, where it is an explosion hazard [2].

## Open points

1. Measured steam, power and water for one PAC plant, with its production in the same period.
2. Reactor temperature, pressure, hold and cycle time at plant scale.
3. Hydroxide moisture, particle size and residue analysis, and whether the residue is wet or dry. The actual hydroxide conversion depends on these.
4. Dissolution rate against temperature and particle size. This sets reactor volume.
5. Vapour pressure and activity of the Al–OH–Cl solution. Its hydrolysed species are outside a standard electrolyte model.
6. Heat of reaction.
7. Iron, sulfate and heavy-metal limits for a drinking-water grade. EN 883 covers PAC for drinking water and was not read.
8. HCl emission at the scrubber outlet.
9. Operating data from a second company. The Alwar figures are a proposal.

**Next bounded deliverable:** a batch block flow diagram and mass balance for 90 t/d of 18% solution at 40% basicity, with hydroxide moisture and residue as explicit inputs. It should reproduce 288 kg of hydroxide and 723 kg of acid per tonne within 2% (**ASSUMED** target). Settle ownership with #925 first.

## Source register

Sources were accessed on 2026-12-29. Facts are restated in our own form. No text, tables or figures are reused.

| # | Source | Read | Licence and reuse |
| --- | --- | --- | --- |
| 1 | [Grasim Industries, Pre-Feasibility Report, Balabhadrapuram expansion](https://environmentclearance.nic.in/writereaddata/Online/TOR/21_Aug_2022_22520995098406755PFR_BBPuram.pdf), undated, file name August 2022. Printed page numbers; the consent annexes are PDF pp. 75 and 97 | PAC parts only | Company filing on an Indian government portal, no open licence found, facts only |
| 2 | [US 7,846,318 B2](https://patents.google.com/patent/US7846318B2/en), polyaluminium chloride and chlorohydrate by electrodialysis | Background section | US patent, facts only |
| 3 | [Grasim Industries, Renukoot, Environmental Statement 2023–24](https://www.grasim.com/Upload/PDF/renukoot-environmental-statement-chemical-division-2023-24.pdf), printed page numbers | Parts A, B, D and E for PAC | Company copyright, single facts only |
| 4 | [Grasim Industries, Nagda, compliance report April–September 2023](https://www.grasim.com/Upload/PDF/nagda-environmental-clearance-compliance-apr-sep-2023.pdf), printed page numbers | Product and raw material lists | Company copyright, single facts only |
| 5 | [US EPA, Polyaluminum Chloride Supply Chain Profile](https://epa.gov/system/files/documents/2023-03/Polyaluminum%20Chloride%20Supply%20Chain%20Profile.pdf), EPA 817-F-22-037, December 2022 | Whole profile | US government work, generally public domain in the US, facts only |
| 6 | [Mamby et al. (2021), IOP Conf. Ser.: Earth Environ. Sci. 882, 012014](https://doi.org/10.1088/1755-1315/882/1/012014) | Abstract only | CC BY 3.0, facts only |
| 7 | [US 5,182,094 A](https://patents.google.com/patent/US5182094A/en) | Description, examples 1–3, claims | US patent, facts only |
| 8 | [US 4,082,685 A](https://patents.google.com/patent/US4082685A/en) | Description, examples 1–2 | US patent, facts only |
| 9 | [EP 2 158 160 A1](https://patents.google.com/patent/EP2158160A1/en) | Background section | European patent application, facts only |
| 10 | [Shree Shyam Alkalies & Chemicals, Pre-Feasibility Report, Alwar](https://environmentclearance.nic.in/DownloadPfdFile.aspx?FileName=g+VjXK0WXXlrMdhts03e06zn%2FNl3A4qKnkFfSH8mCP27I7yMq9ys5fkU0Q7lPA4VB6tGmbwQ0vJk5QaNbB238A%3D%3D&FilePath=93ZZBm8LWEXfg+HAlQix2fE2t8z%2FpgnoBhDlYdZCxzUlDadBGu7t8v4JoQvNU6UBlSmL0YQ7WQYaxkvlQvexKQ%3D%3D), undated, printed page numbers | PAC parts only | Company filing on an Indian government portal, no open licence found, facts only |

**Not used.** The [CDC table linked in #842](https://stacks.cdc.gov/view/cdc/204937/cdc_204937_DS1.pdf#page=30) could not be downloaded. The [EU reference document on solid inorganic chemicals](https://aida.ineris.fr/sites/default/files/documents-bref/lvic-s_bref_1006.pdf) (final draft, October 2006) was searched, and no mention of PAC was found. The Ullmann article [Aluminum Compounds, Inorganic](https://doi.org/10.1002/14356007.a01_527.pub2) is a discovery pointer only, taken from the issue.
