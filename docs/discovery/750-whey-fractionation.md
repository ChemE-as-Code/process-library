# Whey fractionation: protein concentrate and lactose-rich permeate

Discovery brief for [#750](https://github.com/ChemE-as-Code/process-library/issues/750), tracked under #174. This is a hand balance for scoping. No simulator calculation or engineering review took place. Numbers in square brackets refer to the source register.

## Decisions proposed

- **Reference feed: sweet whey**, already skimmed and pasteurised, with the analysis measured in [1]. Acid whey is a separate feed case, not a tolerance on this one.
- **Reference product: WPC80**, a powder with 80 wt% crude protein (N × 6.38) in dry matter and 4 wt% moisture (ASSUMED; [2] dried to below 5%).
- **Second product: the lactose-rich ultrafiltration permeate**, tracked as a liquid at the plant gate. Its dried form is a finishing variant.
- **Isolate (WPI) is a variant** that adds a fat-removal or ion-exchange step. The issue discussion ranks this branch first, and FrieslandCampina reports doubled isolate capacity in Borculo [6]. WPC80 comes first here because its route has an open pilot balance to check against, and the isolate route shares its membrane and drying steps.

## Inlet: sweet and acid whey

Sweet whey leaves rennet-coagulated cheese at about pH 5.9–6.6. Acid whey leaves acid-coagulated products at about pH 4.3–4.6 [3].

| Quantity | Sweet, typical [3] | Acid, typical [3] | Sweet, measured [1], **reference** | Acid, measured [4] |
| --- | ---: | ---: | ---: | ---: |
| Total solids | 6.0 wt% | 6.4 wt% | 5.49 wt% | 62.7 g/L |
| Protein | 0.60 wt% (true) | 0.60 wt% (true) | 0.853 wt% (crude) | 7.0 g/L (crude) |
| Lactose | 4.5 wt% | 4.6 wt% | 4.01 wt% | not reported |
| Ash | 0.5 wt% | 0.8 wt% | 0.463 wt% | not reported |
| Fat | 0.05 wt% | 0.05 wt% | 0.147 wt% | not reported |

The wet-basis values for [1] are calculated from its dry-basis analysis. True and crude protein are different assays, because crude protein also counts non-protein nitrogen. Do not compare them across columns.

Acid whey carries more ash and calcium. One review gives 7.2–13.1 g/L lactic acid for acid whey [5]. The acid makes the whey and its permeate hard to dry and hinders lactose recovery [5]. The two feeds therefore differ mainly in the permeate branch, and an acid-whey entry would need its own demineralisation or deacidification step.

## Route

1. **Clarification and fat separation.** Remove curd fines, then cream. The reference feed is downstream of this step, so the amounts of fines and whey cream are OPEN.
2. **Pasteurisation.** The pilot in [2] held 70 °C for 5 min and cooled to 50 °C. An industrial continuous hold is OPEN.
3. **Ultrafiltration** on a polymeric spiral-wound membrane (10 kDa in [1], 25 kDa in [2]). Protein stays in the retentate. Lactose, salts and non-protein nitrogen pass.
4. **Diafiltration.** Add water to the retentate and filter it out again to wash out lactose and ash. Ultrafiltration alone reached only 58% protein in powder at 97.5% volume reduction, and two washes brought it to 81% [2].
5. **Evaporation** of the retentate under vacuum. The pilot reached 35 wt% solids at 54–56 °C [2].
6. **Spray drying.** The pilot used air at 180 °C inlet and 80 °C outlet [2].

**Isolate variants.** Microfiltration of the retentate removes the fat that caps the protein content. Alternatively, a cation exchanger binds the protein from acidified whey, and the eluate is ultrafiltered and spray dried. One patent found that at most 68–70% of the protein in its cheese-whey retentate could be adsorbed [7], so the unbound protein needs a destination. Regenerant and buffer loads are OPEN.

**Finishing variants for the permeate.** Concentrated liquid, permeate powder, or crystalline lactose, which belongs to [#1059](https://github.com/ChemE-as-Code/process-library/issues/1059).

## Overlap with the library

| Item | Interface |
| --- | --- |
| [Maltodextrin brief](728-maltodextrin.md) (#728) | **The spray-drying step is the shared part.** Same method: dry solids fixed, water removed between two stated solids contents, latent heat of 2.3 MJ/kg for evaporation. The dryer needs its own data, because whey protein is heat-sensitive. |
| Spray drying (#337) | Supply concentrate composition and powder endpoint from here. |
| [Lactulose](1602-lactulose.md) and [lactitol](706-lactitol.md) briefs | Both buy lactose, so they sit downstream of #1059. |
| [Plant protein brief](1668-plant-protein-concentrates.md) | Its "whey" is a soy extract, not dairy whey. No material exchange. |
| `whey-protein` in `lci/open/coverage/candidates.yaml` | Listed as uncovered. This brief does not change that status. |

## Balance per tonne of WPC80 powder

**Basis.** 1,000 kg powder with 960 kg dry matter. Battery limits run from skimmed, pasteurised sweet whey to powder and liquid permeate.

**Membrane model.** Each component i has a constant apparent rejection R. With volume concentration factor CF, and n washes that each add x volumes of water per volume of retentate, the fraction retained is

```text
CF^(R - 1) * (1 + x)^(-n * (1 - R))
```

| Input | Value | Status |
| --- | --- | --- |
| Protein rejection | 0.939 | Cited, 93.9 ± 2.8% [1]. Taken as constant across all steps: ASSUMED |
| Lactose and other solubles | 0.25 | ASSUMED, near the middle of the 18–33% range in [1] |
| Fat | 0.883 | ASSUMED, fitted to the overall pilot recovery in [1] |
| Ash | 0.582 | ASSUMED, fitted in the same way. It lumps free and protein-bound salts |
| CF | 20 | ASSUMED, the lower end of the 20–30 stated in [8] |
| Washes n | 2 | As in [2] |
| Water per wash x | 3.88 | Calculated to reach 80% protein in dry matter |
| Retentate after evaporation | 35 wt% solids | [2] |

ASSUMED also: volume equals mass, no protein denaturation, and no loss in cleaning, start-up or dryer fines.

**Components, kg per tonne of powder**

| Component | Whey feed | UF permeate | DF permeate | Powder | Share of powder dry matter |
| --- | ---: | ---: | ---: | ---: | ---: |
| Protein | 1,118.7 | 186.8 | 163.8 | 768.0 | 80.0% |
| Lactose | 5,259.2 | 4,703.1 | 504.5 | 51.6 | 5.4% |
| Fat | 193.0 | 57.0 | 42.1 | 93.9 | 9.8% |
| Ash | 607.2 | 433.4 | 127.6 | 46.3 | 4.8% |
| Other (by difference) | 25.2 | 22.5 | 2.4 | 0.2 | 0.0% |
| **Dry matter** | **7,203.3** | **5,402.9** | **840.4** | **960.0** | **100%** |

Protein recovery to the powder is 68.7%. Of the lactose, 89.4% goes to the UF permeate, 9.6% to the diafiltration permeate and 1.0% to the powder.

**Total mass, kg per tonne of powder**

| Stream | In | Out |
| --- | ---: | ---: |
| Whey | 131,208.3 | |
| Diafiltration water | 50,901.4 | |
| UF permeate, 4.3 wt% solids | | 124,647.9 |
| Diafiltration permeate, 1.7 wt% solids | | 50,901.4 |
| Water evaporated, 14.6 to 35 wt% solids | | 3,817.6 |
| Water removed in the dryer, 35 to 96 wt% solids | | 1,742.9 |
| WPC80 powder | | 1,000.0 |
| **Total** | **182,109.7** | **182,109.8** |

**Mass residual: −0.1 kg from rounding, zero before rounding.** Component rows close to within 0.1 kg. Closure follows from the model and does not validate the rejections.

**Evaporation duty.** 3,817.6 kg × 2.3 MJ/kg = **8.8 GJ per tonne of powder** (latent heat ASSUMED, single effect, feed at its boiling point, no heat recovery). The water removed in the dryer carries at least 4.0 GJ on the same basis. Real dryer fuel is higher and OPEN.

**Permeate finishing, not in the balance above.** Reverse osmosis to 23 wt% solids, the feed-trade strength in [9], would remove 101.2 t of water from the UF permeate and leave 23.5 t of concentrate, if no solids pass (ASSUMED). Dried to 96 wt% solids (ASSUMED), this gives about 5.6 t of permeate powder per tonne of WPC80. The permeate outweighs the protein product in every form.

### Checks against the sources

- **Protein recovery.** Applied to the pilot in [1] (100 L reduced to 12 L, then three washes of 100 L), the model gives 58%. The authors report 60%.
- **Whey demand.** The result is 131 kg of whey per kg of powder at 0.853% protein. The trial in [2] needed 125 L/kg at 0.80% and 145 L/kg at 0.70%. The model is therefore about 10% more pessimistic than that trial.
- **Powder.** The two-wash powder in [2] had 80.6% protein, 4.6% lactose and 2.8% ash. Lactose agrees, but ash here is higher at 4.8%.
- **UF permeate.** The model gives 87% lactose and 3.5% protein in dry matter. The pilot measured 80% and 5.9% [1], so the lactose purity is probably optimistic.

### Sensitivity

One input changes at a time. Wash water is recalculated to hold 80% protein.

| Case | Protein recovery | Whey, t | Diafiltration water, t | Evaporated, t |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **68.7%** | **131.2** | **50.9** | **3.8** |
| Protein rejection 0.911 | 54.3% | 165.9 | 98.2 | 5.6 |
| Protein rejection 0.967 | 82.9% | 108.6 | 30.4 | 2.7 |
| Protein rejection 0.99 (ASSUMED) | 94.8% | 95.0 | 21.2 | 2.0 |
| CF 10 | 68.7% | 131.2 | 154.8 | 10.4 |
| CF 30 | 68.7% | 131.2 | 26.1 | 1.6 |
| Lactose rejection 0.18 | 70.1% | 128.4 | 39.8 | 3.7 |
| Lactose rejection 0.33 | 66.5% | 135.4 | 71.7 | 4.0 |
| Fat fully retained | not reachable | – | – | – |

- **Protein rejection governs the yield.** The first two cases span the uncertainty reported in [1]. A supplier value for the chosen membrane matters more than any other input.
- **Concentrate before washing.** A higher CF cuts wash water sharply without changing recovery in this model.
- **Fat limits the grade.** If the membrane held back all fat, no amount of washing would reach 80% protein with this feed. The upstream separator therefore belongs in the entry.

**Acid whey.** At 7.0 g/L crude protein [4] and the same 68.7% recovery (ASSUMED), one tonne of powder needs about 160 t of whey. A full balance is OPEN, because [4] reports no lactose or ash. That study concentrated acid whey about 31-fold without washing and reached 70% protein in dry matter. Its data give 59% protein recovery (calculated), on a more open membrane chosen for lactoferrin.

## Co-products and allocation

This is a multi-output process. The membrane splits one feed into two saleable streams, so a later entry **needs an allocation decision** under the hierarchy in [`docs/system-model.md`](../system-model.md). None is made here.

- **Subdivide first.** Evaporation and drying of the retentate serve only the WPC80. Concentration and drying of the permeate serve only the permeate product. Clarification, pasteurisation and ultrafiltration are shared, as is the burden of the whey.
- **The method will matter.** On dry mass, WPC80 would take only 15% of the shared burden (960 of 6,363 kg, calculated). If the price ratio per kg exceeds 5, the hierarchy requires economic allocation instead. Prices from one source and year are OPEN.
- **The permeate's status decides the rest.** It is a co-product if sold as feed, powder or lactose, and a waste if sent to treatment. Assign no credit until its destination is known.
- **Whey itself is a co-product of cheese.** Its upstream burden needs a rule consistent with a future cheese entry.

## Open points

- **Membrane flux and area.** Published pilot whey fluxes of about 8–21 L/(m² h) are quoted in [1]. They are not a design basis, because temperature, pressure and fouling differ by plant.
- **Cleaning (CIP).** Chemical, water and heat loads per tonne. Laboratory practice in [4] was 0.2% alkaline and acid cleaners at 50 °C for at least 30 min each, which gives no plant consumption.
- **Permeate use or disposal**, for both the UF permeate and the dilute diafiltration permeate. Reuse of wash water by reverse osmosis was shown at pilot scale [1].
- **Electricity** for pumping, cooling, separation and the dryer.
- **Dryer air** flow, fuel, fines recovery and stack dust. Treat milk-protein and lactose dust as potentially explosive until tested.
- **Evaporator** effects, vapour recompression and the solids limit set by viscosity and heat damage.
- **Feed** variability, raw-whey fat and fines, and capacity.
- **Isolate branch**: choice between microfiltration and ion exchange, with protein yield, salt load and an open plant or pilot balance.

## Next deliverable

Recommend a Tier 2 concept process for sweet whey to WPC80 with liquid permeate. First obtain a supplier or plant value for protein rejection and flux, and settle the permeate destination. Then draw the block flow diagram and add the isolate branch as a variant.

## Source register

All links were accessed on 2026-12-28. Only facts are used, in our own form.

1. V. B. Brião et al., *Integrating Whey Processing: Ultrafiltration, Nanofiltration, and Water Reuse from Diafiltration*, [Membranes 14 (2024) 191](https://doi.org/10.3390/membranes14090191), **CC BY 4.0**. Sections 2.1, 2.3, 3.1, Tables 2 and 3. Pilot scale at about 5 °C, whey from mozzarella.
2. H. M. Jayaprakasha and Y. C. Yoon, *Production of Functional Whey Protein Concentrate by Monitoring the Process of Ultrafiltration*, [Asian-Aust. J. Anim. Sci. 18 (2005) 433–438](https://koreascience.kr/article/JAKO200510103483294.pdf). Pilot scale at 50 °C, cheddar whey. Free to read, licence not stated in the file: facts only.
3. *Valorisation of Whey and Buttermilk for Production of Functional Beverages*, [Food Technol. Biotechnol. 57 (2019)](https://doi.org/10.17113/ftb.57.04.19.6460), **CC BY 4.0**. Table 1 and the section on whey. A review, so the values are secondary.
4. *Enrichment of Lactoferrin and Immunoglobulin G from Acid Whey by Cross-Flow Filtration*, [Foods 12 (2023) 2163](https://doi.org/10.3390/foods12112163), **CC BY 4.0**. Sections 2.1 and 3.3, Table 2. Pilot scale.
5. B. Mutaliyeva et al., *Acid whey valorization*, [Front. Nutr. (2025) 1630925](https://doi.org/10.3389/fnut.2025.1630925), **CC BY**. Section 1 and Table 1. A review that mixes units, so only the lactic acid range is used.
6. FrieslandCampina Ingredients, [news release of 19 March 2026](https://www.frieslandcampina.com/news/frieslandcampina-ingredients-completes-production-expansion-for-whey-protein-isolate-and-milk-fat-globule-membrane/). All rights reserved: fact of operation only. It gives no tonnage or process data.
7. [US 6,592,905 B1](https://patents.google.com/patent/US6592905B1/en), immunoglobulin-enriched fraction and isolate by cation exchange. Patent text, facts only. Listed as expired.
8. [US 2017/0119015 A1](https://patents.google.com/patent/US20170119015A1/en), background on conventional WPC80 (20–30-fold concentration to about 25% solids). Patent application, facts only. Legal status not checked.
9. REFRESH project, [D6.10 annexes](https://eu-refresh.org/sites/default/files/D6.10%20REFRESH%20_FORKLIFT_Annexes%20.pdf), Annex 5, Table 37. Reproduction allowed for **non-commercial purposes only**, so one fact is cited and nothing is reproduced.

**Found but not used.** Bacenetti et al., [*Whey protein concentrate (WPC) production: Environmental impact assessment*](https://www.sciencedirect.com/science/article/abs/pii/S0260877417305459), could not be opened. It is a lead for electricity and cleaning loads.

**Scope pointers, no values used.** Ullmann's Encyclopedia of Industrial Chemistry, [Cheese, Processed Cheese, and Whey](https://doi.org/10.1002/14356007.a06_163.pub2) and [Milk](https://doi.org/10.1002/14356007.a16_589.pub4), as identified by the issue. Proprietary, not accessed for this brief.

**Library records.** The files named above. Data under CC BY 4.0.
