# Dimethyl sulfate from dimethyl ether and sulfur trioxide

**Unreviewed discovery brief for [#949](https://github.com/ChemE-as-Code/process-library/issues/949) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

- **Product:** technical dimethyl sulfate (DMS, (CH3O)2SO2, CAS 77-78-1), a bulk liquid methylating agent. The Chinese industry standard HG/T 4001-2018 is the grade a 2023 plant proposal is designed to: at least 98.5 wt% DMS and at most 0.60 wt% acid as 1/2 H2SO4 for first grade (2, table 2.1-2).
- **Reference route:** methanol is dehydrated to dimethyl ether, sulfur trioxide is absorbed in circulating dimethyl sulfate, and the ether reacts with the dissolved SO3 at atmospheric pressure. The crude ester is washed with caustic and rectified under vacuum.
- **Main result:** 1 t of product needs at least **503 kg of methanol and 628 kg of SO3** (*calculated* from the stoichiometry). The one open consumption quota found is **550 kg of methanol and 3,000 kg of 25% oleum per tonne** (6). The reaction releases about **241 kWh/t** with liquid SO3 (*calculated*).
- **Deployment:** the *product* is in current production; that a named plant makes it *by this route* today is **OPEN**. A 2023 Chinese permit report describes the route for a **proposed 20,000 t/a** unit, with process steps, conditions, product grade and predicted stack loads (2); whether it was built was not checked. An undated reference work calls the ether route the industrial one (6). Two producers publish **32,000 t/a** and **16,000 t/a** of dimethyl sulfate, but the pages read do not name their route (8, 9). US national production was reported to the EPA as **10 to under 50 million pounds a year (4,540 to 22,680 t/a) for each of 2020 to 2023** (5), also without a route.
- **Recommendation:** worth a small process entry on the supply side, but it closes **no** feed gap today: no library process buys dimethyl sulfate. Both feeds exist in the library (`dimethyl-ether-1`, `oleum-1`), which makes it a cheap addition and a methylating-agent counterpart to `chloromethane-1`.

**Why this product.** The issue covers the dialkyl sulfates and the alkylsulfuric acids together. Dimethyl sulfate is the only member for which open evidence at plant scale (a design and producers' capacities) was found in this work. Diethyl sulfate is a variant: open sources describe it from ethanol and sulfuric acid, from ethylene absorbed in sulfuric acid, and from diethyl ether and oleum (5, CID 6163), but no plant capacity for it was read. The alkylsulfuric acids (monoesters) are handled as salts and belong with the surfactant sulfates, which this brief does not cover.

## Boundary and product

| Decision | Reference case |
| --- | --- |
| Product | Liquid dimethyl sulfate in bulk. HG/T 4001-2018: at least 98.5 wt% (first grade) or 98.0 wt% (qualified), acid as 1/2 H2SO4 at most 0.60 or 0.80 wt%, colourless to pale yellow oily liquid (2, table 2.1-2). The plant proposed in (2) would sell 99%. |
| Known impurities | Sulfuric acid and dimethyl ether in technical grade (5); sulfur dioxide from a few tens of ppm to about 1,000 ppm in commercial material (4, col. 1–2), which matters to downstream quaternisation. |
| Feeds | Methanol, sulfur trioxide (as liquid SO3, as oleum, or made on site from sulfur), caustic for the wash |
| Other inputs | Cooling water, chilled water, steam, electricity, vacuum |
| Out | Product, spent sulfuric acid, etherification water, caustic-wash liquor, distillation residue, scrubbed vent gas |
| Inside | Methanol vaporisation and etherification, SO3 absorption in product, synthesis, caustic wash and demisting, condensation, methanol recovery, vacuum rectification, vent scrubbing |
| Outside | Methanol manufacture, sulfur burning and SO2 oxidation where SO3 is bought, oleum manufacture, all downstream methylation |
| Basis | 1 t of product as sold, steady state |
| Capacity and site | 20,000 t/a in 7,200 h/a (300 days), the design basis of the plant proposed in (2) |

```text
                                       vent: SO2, SO3, H2SO4 mist, methanol, DME
                                                        |
                                                        v
 methanol --> [vaporiser] --> [etherifier] --+   [two-stage caustic scrubber] <-- 10% NaOH
                70-80 C       130-150 C      |          |            |
                                 |           |      clean gas    wash liquor
                           water + methanol  |                       |
                                 |           v                       v
                                 |      [synthesis tower] <--- SO3 in DMS   [evaporator]
                                 |        90-120 C                 ^            |
                                 v                                 |       sodium sulfate
                        [methanol recovery]            [SO3 absorption in DMS]   (reused)
                            100-120 C                   70-85 C / 30-60 C
                                                                   ^
                                                     SO3 (liquid, oleum, or on-site)
                                 crude ester
                                      |
                                      v
                        [caustic wash and demisting, 70 C]
                                      |
                                      v
                        [vacuum rectification, 145-160 C]
                             |                    |
                             v                    v
                   DIMETHYL SULFATE          distillation residue
                   at least 98.5 wt%          (hazardous waste)
```

The arrangement and every temperature in the sketch are from the step table of (2) (table 7.1-17, printed p. 288). The drawing is ours.

## Routes and demonstrated scale

| Route | Evidence of scale | Use here |
| --- | --- | --- |
| **Methanol to dimethyl ether, then DME into SO3 dissolved in product DMS, caustic wash, vacuum rectification** | **Design, not operation:** one proposed unit of **20,000 t/a** nameplate at Yumen, Gansu, described step by step with its conditions in a 2023 permit report (2, tables 2.1-1 and 7.1-17). The report classes the project as new construction (section 2.1.1) and says its site was still empty land (section 4.3.4, printed p. 125). An undated reference work says industry mainly uses this route, without naming a plant (6). **Capacity with no route stated:** a comparison project with **35,000 t/a** in Xinjiang (2, printed p. 208), a producer's **32,000 t** a year at Jinghe, Xinjiang (8), and **16,000 t/a** at Chongqing (9). | **Reference** |
| **Dimethyl ether bubbled into an aluminium tower with liquid SO3 at the top, product withdrawn continuously and vacuum-distilled over sodium sulfate** | Described as the continuous industrial process, giving 96–97% dimethyl sulfate with sulfuric acid and monomethyl sulfate (1, section 3.2.2; the same description in 5). No plant or rate named. | Same chemistry, different contacting; the sodium sulfate step is the variant the library would need for an anhydrous product |
| **SO3 taken straight from contact-process gas (air, SO2, SO3) into dimethyl ether and a DMS solvent** | Laboratory: more than 200 g of crude a day in small apparatus, from a 50 g charge of DMS as the medium (3, p. 2, lines 20–30). Claimed as continuous and scalable, but no plant. | Historical origin of the reference route; it avoids distilling oleum |
| **Methanol and oleum, or methanol and chlorosulfuric acid, distilled** | Listed as preparation methods without scale (5). A reference work calls the other routes low-yield, raw-material-hungry and corrosive next to the ether route (6). | Rejected as reference: no open plant evidence |
| **Methyl hydrogen sulfate (the monoester) distilled to the diester** | The monoester appears in (2) only as a trace in the vent, not as an isolated intermediate. No open plant data read. | Variant, not costed here |
| **Diethyl sulfate from ethanol and sulfuric acid, from ethylene in sulfuric acid, or from diethyl ether and oleum** | Routes named in (5) (CID 6163). No capacity, plant or year found. | Variant of the issue's title, **OPEN** |

**On the US figures.** The EPA Chemical Data Reporting aggregate for dimethyl sulfate is 10 to under 50 million pounds a year for 2020, 2021, 2022 and 2023 (5, from the CDR). That is a reported band of national production volume, not a plant capacity, and the band is too wide to size a plant. Older figures in (1, section 3.2.1) point the same way: about 22,000 t/a of US production around 1983, and at least 31,000 t/a of western European capacity at the start of 1983, 24,000 t/a in three countries a year later. Dimethyl sulfate is consumed essentially 100% as a chemical intermediate (5).

The two producer figures (8, 9) are self-published and undated as to the year they describe; (8) says "annual output" and (9) says "annual production capacity". Neither was cross-checked, and neither page says how the ester is made. Together with the US band they show that dimethyl sulfate is still produced, not that the reference route is what produces it. An operating plant tied to the route, for example by a completion-acceptance report, is **OPEN**.

## Design conditions of the reference route

These are the conditions of a proposed plant, not operating records. From the step table of (2) (table 7.1-17), all at atmospheric pressure unless stated:

1. **Make the SO3 on site.** Sulfur melting at 120–130 °C, burning at 900 °C, conversion and absorption at 420–480 °C. The unit therefore contains a small contact plant; its spent vanadium catalyst is listed among the project's hazardous wastes (2, section 6.2.5).
2. **Make the ether.** Methanol vaporisation at 70–80 °C and etherification at 130–150 °C, which the report classes as an alkylation step.
3. **Absorb the SO3 in dimethyl sulfate.** First stage 70–85 °C, second stage 30–60 °C.
4. **React.** Synthesis at 90–120 °C, classed as a sulfonation step.
5. **Clean up.** Caustic wash and demisting at 70 °C, condensation and chilling at 40 °C, methanol recovery by distillation at 100–120 °C.
6. **Rectify.** Vacuum rectification at 145–160 °C. The report prints the vacuum as "-0.09Pa", which is a unit slip for about -0.09 MPa gauge; read as such, it is roughly 10 kPa absolute. A refining yield above 95% is claimed for this step (2, section 2.7).
7. **Recover the acid.** A 93% sulfuric acid absorption step at 180 °C; the design sells 2,000 t/a of 93% acid (2, table 2.1-1).

Two features of the chemistry set the hazards. Dimethyl sulfate hydrolyses to methanol and sulfuric acid, slowly in cold water and fast when warm or acidic, with a half-life of 4.5 h in pH 7 water (1, section 1.1.3); the report of (2) uses exactly this to justify caustic scrubbing of the vent (section 6.2.1). And it is a potential human carcinogen: IARC classed it probably carcinogenic to humans in 1982, rats grew nasal and airway tumours at inhalation levels down to 3 mg/m³, and 500 mg/m³ for ten minutes may kill (1, sections 1.1.3 and 1.1.4).

## Balance per tonne of product

**Sourced:** the consumption quota of 550 kg methanol and 3,000 kg of 25 wt% oleum per tonne (6); the product grade of (2), 99 wt% DMS with the first-grade acid limit of 0.60 wt% as 1/2 H2SO4; the stoichiometry Me2O + SO3 -> Me2SO4 (3, p. 1) and 2 CH3OH -> Me2O + H2O.

**ASSUMED:** complete methanol dehydration to the ether; all the free SO3 of the oleum reaches the reactor; the product carries acid at the 0.60 wt% limit, and that acid comes from the oleum; the other 4 kg/t of the product is an unspecified impurity with **no** origin assumed; molar masses from the registry (methanol 32.042, DME 46.068, SO3 80.063, DMS 126.132, H2O 18.015, H2SO4 98.079 g/mol).

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Methanol | 550.0 | Product: dimethyl sulfate | 990.0 |
| Oleum, 25 wt% free SO3 | 3,000.0 | Product: acid as H2SO4, at the limit | 6.0 |
| | | Product: unspecified impurities, origin **OPEN** | 4.0 |
| | | Etherification water | 154.6 |
| | | Spent acid (H2SO4 with unreacted SO3) | 2,365.6 |
| | | Surplus dimethyl ether | 33.8 |
| **Total** | **3,550.0** | **Total** | **3,554.0** |

**Closure residual: in minus out = -4.0 kg, or -0.11% of the input.** Every output is computed on its own, not by difference. The residual equals the 4.0 kg/t of product that the grade leaves unspecified (1,000 kg of product less 990 kg of DMS less the 6 kg acid limit): it is counted as an output, but no feed or other output has been reduced to supply it. **The identity and origin of these 4 kg are OPEN.** They could be dissolved ether, methanol, methyl hydrogen sulfate, water, acid or something else, and so could draw on the methanol, the oleum or the wash; no source read gives the split. The balance is therefore left open by that amount instead of being closed by an assumption.

All flows are *calculated*. What they rest on:

- **Methanol:** 503.0 kg/t is the stoichiometric floor for 990 kg of DMS. The quota of 550 kg/t is 9.3% above it. The permit report of (2) lists 10,055.23 t/a of 99% methanol (table 2.3-1) against 20,000 t/a of 99% product, which is 502.8 kg/t as bought or 497.7 kg/t contained (*calculated*). That is the stoichiometric figure to about 1%, with no allowance for loss, so it is read as a design number, not a measured consumption. Actual plant consumption is **OPEN**: stoichiometry sets the lower limit, and nothing read here shows whether a plant runs below, at or above the quota.
- **SO3:** 628.4 kg/t is the floor; the quota's oleum carries 750 kg, 19.3% more. Made from sulfur on site, the floor is **251.6 kg of sulfur per tonne** (*calculated*).
- **Spent acid:** 2,250 kg of H2SO4 enters with the oleum and leaves with the unreacted SO3. Whether a plant sells, re-fortifies or returns it is **OPEN**, and it dominates the mass balance. The design of (2) does not buy oleum at all: it burns sulfur, and would sell only 100 kg of 93% acid per tonne of product (2,000 t/a against 20,000 t/a). The acid-handling burden of the two configurations differs by a factor of more than twenty.
- **Surplus dimethyl ether:** 33.8 kg/t on the quota. The vent data below account for only 0.35 kg/t, so the surplus is recycled, consumed in side reactions, or the quota covers losses the vent table does not show. **OPEN.**
- **Etherification water:** 154.6 kg/t leaves with the methanol-recovery bottoms. In the design of (2) this water and the caustic-wash liquor go to a four-effect evaporator that recovers sodium sulfate for reuse, and no process wastewater is to be discharged (2, section 2.7).

### Vent and waste

Per tonne, from the stack table of (2) (table 3.2.2-12, printed p. 230) at the unit's 20,000 t/a and 7,200 h/a. These are predictions for the proposed plant, not measurements. "Generated" is before abatement, "emitted" after two-stage caustic scrubbing. The table covers the whole dimethyl sulfate plot, which includes the sulfur burning and contact section, so it is not the synthesis vent alone.

| Species | Generated, kg/t | Emitted, kg/t |
| --- | ---: | ---: |
| Sulfur dioxide | 0.88 | 0.09 |
| Sulfur trioxide | 1.69 | 0.17 |
| Methanol | 2.24 | 1.12 |
| Sulfuric acid | 1.61 | 0.16 |
| Dimethyl ether | 0.35 | 0.24 |
| Methyl hydrogen sulfate | 0.04 | 0.01 |
| Particulates | 1.12 | 1.01 |
| Total VOC | 2.62 | 1.31 |

Dimethyl sulfate itself does not appear in the stack table, although the report names it among the species the scrubber is sized for (2, section 6.2.1). Its absence from the emission list is **not** evidence that none leaves.

Solid waste: the plot would produce melting-sulfur dross, incineration residue, spent catalyst and distillation residue, all hazardous (2, section 6.2.4). The whole site, four units together, would generate 1,331.24 t/a of hazardous waste, so no per-tonne figure for the ester plant can be taken from it. The report's spent-vanadium-catalyst figure (about 6,000 t every three years) is implausible for a unit of this size and is read as an error; the catalyst inventory is **OPEN**.

### Heat of reaction

Formation enthalpies at 25 °C from the open `chemicals` package (7): DMS liquid -735.5, dimethyl ether gas -184.02, SO3 liquid -441.0, SO3 gas -395.7, methanol liquid -238.4 and water liquid -285.83 kJ/mol.

| Step | Enthalpy | Per tonne of product |
| --- | ---: | ---: |
| Me2O(g) + SO3(l) -> Me2SO4(l) | -110.5 kJ/mol | -867 MJ (241 kWh) |
| Me2O(g) + SO3(g) -> Me2SO4(l) | -155.8 kJ/mol | -1,223 MJ (340 kWh) |
| 2 CH3OH(l) -> Me2O(g) + H2O(l) | +7.0 kJ/mol | +55 MJ |
| Overall, methanol + liquid SO3 | -103.5 kJ/mol | -813 MJ (226 kWh) |

These are *calculated* for the main reactions only; sensible heat, the absorption of SO3 into the ester, dilution of the acid and losses are not included. At 90–120 °C the heat is low-grade: with an **ASSUMED** 10 K rise it is about 21 t of cooling water per tonne of product for the liquid-SO3 case. Steam, electricity and chilled water of the unit are **OPEN**: the report of (2) gives 7.6 GWh/a of electricity, 12,580 t/a of steam and 138,073 t/a of fresh water for the whole four-unit site, with no split.

## Library overlap

Checked against `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/mappings.yaml` on 29 December 2026.

**No library process makes or buys dimethyl sulfate, `coverage.yaml` has no entry for it, and it is not in the chemical registry or in `lci/mappings.yaml`.** An entry would be a new supply, not the closing of a live feed gap.

| Library item | Role | What it means here |
| --- | --- | --- |
| [`dimethyl-ether-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/dimethyl-ether-1/DESIGN.md) | Feed | 50 kt/a of at least 99.99 wt% DME. At 362 kg/t that would carry about 138,000 t/a of dimethyl sulfate, far more than any capacity found here. The ether route needs no separate etherifier if the DME is bought. |
| [`oleum-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/oleum-1/DESIGN.md) | Feed | 100 kt/a of 32 wt% oleum and 20 kt/a of liquid SO3. The liquid SO3 alone would carry about 31,800 t/a of product at the stoichiometric 628 kg/t, but `hydrogen-fluoride-1` also draws on it. Liquid SO3 avoids the 2.4 t/t spent-acid stream of the oleum quota. |
| [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sulfuric-acid-1/DESIGN.md) | Upstream, and the by-product outlet | 1,000 t/d at 98.5 wt%. Its SO3 reaches this process only through `oleum-1`. The 93% acid the reference design sells has no library market. |
| [`methanol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/methanol-1/DESIGN.md) | Upstream | Grade AA methanol, 2,500 t/d. It already feeds `dimethyl-ether-1`. |
| [`chloromethane-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chloromethane-1/DESIGN.md) | Competing agent | (1, section 3.2.3) says methyl chloride could replace dimethyl sulfate in most uses except making quaternary ammonium methosulfates, at the cost of gas-handling equipment. A library comparison of the two methylating agents would need this entry. |
| [`adiponitrile-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/adiponitrile-1/DESIGN.md) | Nearest consumer, of the ethyl ester | Its quaternary ammonium electrolyte salt (130 t/a) is a declared LCI gap whose note names quaternisation with diethyl sulfate. A dimethyl sulfate entry would not close it; a diethyl sulfate entry might. |
| [`iodomethane-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/iodomethane-1/DESIGN.md), [`nitromethane-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/nitromethane-1/DESIGN.md) | Rejected consumers | Both record a dimethyl sulfate route they rejected, `iodomethane-1` explicitly on its toxicity. They are not latent demand. |
| [`thiamine-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/thiamine-1/safety/hazards.md) | Hazard precedent | Its hazard register already treats diethyl sulfate formed in situ from ethanol and sulfuric acid as an alkylating hazard. |
| [Sodium sulfate and sodium sulfide (#1364)](1364-sodium-sulfate-sodium-sulfide.md) | Neighbour | The reference design evaporates its caustic-wash liquor to sodium sulfate, reduces that to sodium sulfide and turns the sulfide plus its own dimethyl sulfate into dimethyl disulfide (2, section 2.7 and table 2.1-1). That is the chain of brief #1364, closed on itself. |
| Dimethyl carbonate ([#894](https://github.com/ChemE-as-Code/process-library/issues/894)) | Alternative agent | Not in the library and not in `coverage.yaml`. If both are added, the library could compare the toxic and the non-toxic methylating agent on the same functional unit. |

No chemical registry entry exists for dimethyl sulfate, methyl hydrogen sulfate or diethyl sulfate; `sulfur-trioxide`, `oleum`, `dimethyl-ether`, `methanol`, `sulfuric-acid` and `sodium-sulfate` all exist.

## Open points

- **OPEN:** current operation of the reference route at a named plant. The evidence is a proposal (2), an undated statement of industrial use (6) and capacities with no route (8, 9).
- **OPEN:** the identity and origin of the 4 kg/t of unspecified product impurities, which is the whole closure residual of the balance.
- **OPEN:** a measured consumption figure. The only quota found (6) is a reference-work figure with no plant behind it, and the permit figure of (2) is a near-stoichiometric design number. Whether actual methanol use lies above or below the quota is unknown. Yield, SO3 utilisation and ether recycle are all unmeasured here.
- **OPEN:** the fate of the spent acid of the oleum variant, 2.4 t per tonne of product, and whether a plant buying liquid SO3 avoids it entirely.
- **OPEN:** the distillation residue quantity and its composition; the plant-wide hazardous-waste figure of (2) cannot be allocated.
- **OPEN:** dimethyl sulfate in the vent and in the scrubber liquor. The abatement chemistry (caustic hydrolysis to methanol and sulfuric acid) is known, the loads are not.
- **OPEN:** steam, electricity, chilled water and vacuum duty of the unit.
- **OPEN:** the sodium sulfate variant. Both (1) and the encyclopedia pointer of the issue describe vacuum distillation over anhydrous sodium sulfate to bind the free acid; the design of (2) uses a caustic wash instead. Which gives the HG/T first grade is unresolved.
- **OPEN:** property model. No open vapour-liquid data for DMS with SO3, sulfuric acid and dimethyl ether were found, and DMS decomposes at its 188 °C boiling point (1, Table 1), so the rectification must be modelled under vacuum.
- **OPEN:** anything plant-scale for diethyl sulfate and the alkylsulfuric acids, the other members of the issue's title.
- **OPEN:** current world and Chinese volumes. The figures here are a US reporting band (5) and figures from 1983 and 1984 (1).
- **Not assessed:** this is not a safety assessment. Dimethyl sulfate is almost odourless, absorbs through skin, gives delayed pulmonary oedema, and IARC classed it probably carcinogenic to humans in 1982 (1, sections 1.1.3 and 1.1.4). Any entry needs the exposure limits of (1, section 2.3, 0.05 to 5.0 mg/m³ across countries), a containment layer, and the disposal routes of (1, section 3.3): dilution below 1% with neutralisation by caustic soda, soda ash or lime, or incineration with sulfur-oxide scrubbing. Concentrated aqueous ammonia reacts explosively with it (1, section 2.2), which rules out one decontamination agent sometimes named.

**Next deliverable:** a completion-acceptance report or technical paper from an operating plant that names the route and gives measured feed consumption, the acid balance and the vent load of one synthesis train. With it, a process entry could replace the reference-work quota and the assumed complete etherification.

## Source register

Chinese reports were read in Chinese; US patents were read as page scans. Facts are restated in our own words. Unless noted, no open licence was established, and nothing is copied.

1. [Environmental Health Criteria 48, Dimethyl Sulfate](https://www.inchem.org/documents/ehc/ehc/ehc48.htm), IPCS / WHO, Geneva 1985. Sections 1.1, 2.1–2.3, 3.2.1–3.2.3 and 3.3, Table 1. Route description, properties, hydrolysis, old capacity figures, disposal, toxicology.
2. [Environmental impact report, Yumen Haotai Chemical, 71,000 t/a pesticides and pesticide intermediates](http://gshpxx.com/ueditor/php/upload/file/20230410/1681130233550997.pdf), Gansu Institute of Chemical Industry, published March 2023, in Chinese. A pre-construction assessment of a proposed plant. Section 2.1.1 (new construction), section 4.3.4 (site still empty, printed p. 125), table 2.1-1 (product slate), table 2.1-2 (dimethyl sulfate grade to HG/T 4001-2018), table 2.3-1 (raw materials), table 3.2.2-12 (stack, printed p. 230), table 7.1-17 (process steps and conditions, printed p. 288), sections 2.7, 6.2.1, 6.2.4 and 6.2.5, and the comparison projects on printed p. 208. Basis of the reference case.
3. [US 1,401,693](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/1401693), W. N. Haworth and J. C. Irvine, filed 1918, granted 1921. Both pages: dimethyl ether and SO3 combined in dimethyl sulfate as the solvent, contact gas used directly, iron filings to destroy residual SO3, rectification under reduced pressure, more than 200 g of crude a day in laboratory apparatus. The stoichiometry used in the balance.
4. [US 7,777,065 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7777065), Akzo Nobel, granted 2010. Columns 1–2 and example 3: sulfur dioxide in commercial dimethyl sulfate from a few tens of ppm to about 1,000 ppm, and its effect on the odour of quaternised products.
5. PubChem, [dimethyl sulfate (CID 6497)](https://pubchem.ncbi.nlm.nih.gov/compound/6497) and [diethyl sulfate (CID 6163)](https://pubchem.ncbi.nlm.nih.gov/compound/6163). Headings "Methods of Manufacturing", "Impurities", "Consumption" and "U.S. Production"; the production band is the non-confidential [EPA Chemical Data Reporting](https://www.epa.gov/chemical-data-reporting) aggregate, the manufacturing notes come from the Hazardous Substances Data Bank. Open data.
6. [ChemicalBook, CAS 77-78-1](https://www.chemicalbook.com/CAS_77-78-1.htm), in Chinese, section "制备方法" (preparation methods). The two routes with their temperatures, the statement that the ether route is the industrial one, industrial purity at least 98%, and the consumption quota of 550 kg methanol and 3,000 kg of 25% oleum per tonne. A commercial reference aggregator with no primary source named for the quota; used as the only open quota found and flagged as such.
7. `chemicals` 1.5.2 (Caleb Bell and contributors, MIT), Python API, `Hfl` and `Hfg`; the underlying compilations (CRC Handbook, ATcT) were not read. Formation enthalpies for the heat of reaction, as `oleum-1` already uses this package.
8. [Xinjiang HengYiLun Chemical, "About us"](https://www.hengyilun.com/about_en/id/1.html). Self-published annual output of 32,000 t of dimethyl sulfate at Jinghe, Bozhou, Xinjiang; undated except a 2024 footer; no route stated.
9. [Baijin Chemical, ISO audit post on Chongqing Xingfa Jinguan Chemical](https://baijinchemical.com/blog/iso-triple-audit-success-chongqing-xingfa-jinguan-chemical), 15 July 2026. Self-published capacity of 16,000 t/a of dimethyl sulfate; no route stated. The producer group's own blog.
10. The library: `processes/dimethyl-ether-1`, `processes/oleum-1`, `processes/sulfuric-acid-1`, `processes/methanol-1`, `processes/adiponitrile-1`, `processes/iodomethane-1`, `processes/nitromethane-1`, `processes/thiamine-1`, `chemicals/chemicals.yaml`, `coverage.yaml`, `lci/mappings.yaml`.
11. [Ullmann's Dialkyl Sulfates and Alkylsulfuric Acids](https://doi.org/10.1002/14356007.a08_493) and Kirk-Othmer's Sulfuric and Sulfurous Esters, licensed discovery pointers only. Not consulted, and no value taken from them.

Sources that could not be read in this work and may hold better numbers: the drafting notes of the Chinese group standard for industrial dimethyl sulfate at `ttbz.org.cn` (the server timed out repeatedly), the standard HG/T 4001-2018 itself, the patent literature on Google Patents (the site refused every request), and the IARC monograph on diethyl sulfate (behind a browser check).
