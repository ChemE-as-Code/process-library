# Long-chain chlorinated paraffin by thermal chlorination of paraffin wax

[Issue #908](https://github.com/ChemE-as-Code/process-library/issues/908) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use a liquid long-chain grade as the reference case, made from C20–C30 n-paraffin wax with 44 wt% chlorine, by thermal chlorination without a solvent to remove.** It is the only one of the three chain-length classes with no listing as a persistent organic pollutant, under the Stockholm Convention or in the EU. That does not make it harmless: the Environment Agency (England) considers long-chain grades very persistent and has open concerns about bioaccumulation (1, pp. 11–12).

**The plant in the linked permit does not demonstrate this grade.** Its permit names only short-chain and medium-chain feeds. Products from both are now restricted, within the [definitions below](#regulatory-status).

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne.

## Which grade

### Regulatory status

All legal texts were read on 29 December 2026.

| Class | Stockholm Convention | EU, Regulation 2019/1021, Annex I | Great Britain | Usable as reference? |
| --- | --- | --- | --- | --- |
| Short chain, C10–C13 | Annex A (elimination) with exemptions, decision SC-8/11 of 2017. **Covers only straight chains with more than 48 wt% chlorine** (22) | Banned, with **no chlorine threshold in the entry**. Allowed below 1 wt% in substances or mixtures and 0.15 wt% in articles (3) | Not checked separately | **No** |
| Medium chain, C14–C17 | Annex A with exemptions, decision SC-12/10 of 2025 (4). In force one year after the notice of 16 December 2025 for Parties that did not object or opt out | Banned with time-limited exemptions. General trace limit 0.1 wt% (5) | Banned with exemptions from 16 December 2026. Trace limit 3 wt% in mixtures (6) | **No** |
| Long chain, C18 and above | Not among the listed chlorinated paraffins (2) | No entry of its own found in (3) or (5) | Not in the 2026 amendment (6) | **Yes, with the limit below** |

- **The short-chain definitions differ.** A C10–C13 product with 48 wt% chlorine or less is outside the Stockholm definition, but the EU entry names C10–C13 chloroalkanes without a chlorine limit. A short-chain product at the 44 wt% chosen here would therefore still be restricted in the EU. Falling outside the Stockholm definition does not make it a usable reference.
- **The 1 wt% figures are different rules.** In the EU, material below 1 wt% is exempt from the ban (3). In the Convention, the allowance for unintentional trace contamination does not apply to mixtures with 1 wt% or more (22, note vii).
- **The EU ban covers manufacture**, not only use, unless an exemption applies (5, recital on Article 3).
- **Which Parties objected to SC-12/10 was not checked. OPEN.**
- **Other lists were not checked:** the REACH candidate list (the ECHA page refused access), US TSCA, China and India. **OPEN.**
- **The status can change.** The Environment Agency report is a scientific review, not a formal evaluation. It asks for more data, first on C18–C20 grades (1, pp. 12–13).

### The medium-chain limit decides the feed

A long-chain product is caught by the ban if it carries too much C14–C17 material. The law counts C14 and C15 molecules with 5 or more chlorine atoms, and C16 and C17 molecules with 6 or more (5).

| Feed | C17 and shorter in the feed | Against the limits |
| --- | --- | --- |
| C18–C20 | About 17% C17 (range 10–20%) and under 1% C16 (1, Table 2, p. 18) | Likely above 0.1 wt%, and possibly above 3 wt% |
| **C20–C30** | Under 0.1% below C18 (1, p. 19, statement by the industry consortium) | At or below 0.1 wt%, with **no comfortable margin** in the EU |

Chlorination to the same chlorine content raises the mass of each chain length by the same factor, so the share in the feed is roughly the upper bound for the share in the product (*calculated*). The part that has enough chlorine to count is **OPEN**. EU makers must measure it on representative batches (5, points 7–8).

### Selected product

| Property | Basis | Status |
| --- | --- | --- |
| Identity | Chlorinated paraffin waxes, CAS 63449-39-8 (1, Table 1, p. 15) | Sourced |
| Chain length | C20–C30. One EU registrant with a UK base used this sharp cut (1, p. 18) | Selected |
| Chlorine | 44 wt% | Midpoint of a sold grade, 43–45% (7) |
| Form | Liquid. C20–C30 grades are liquid at about 40–54% chlorine and solid near 70% (8, p. 1) | Sourced |
| Density at 25 °C | 1,160–1,185 kg/m³ (7) | Sourced |
| Stabiliser | Epoxidised soybean oil, 0.05 wt% | Upper end of "below 0.05%" (1, p. 21) |

**It is on sale.** A distributor's leaflet dated November 2026 offers the grade "Cloparin 42 L" and names Caffaro as producer (7). The leaflet gives C18–C30, wider than the feed chosen here, and does not state the C14–C17 content.

**Market size.** EU use of all long-chain grades was 5–10 kt/a in 1998–2004 (8, "Use/Exposure"). Current volumes are **OPEN**.

## Routes and demonstrated scale

All routes replace hydrogen by chlorine in liquid paraffin and release one HCl per chlorine atom added.

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Thermal, continuous, no solvent to remove** | About 0.94–0.98 t/h of product at 58% chlorine, or 7.5–7.9 kt/a over 8,000 h/a (*calculated* from 3.21 US gal/min and the density range in (9)). Described as an operation; whether it was a commercial plant is **OPEN** | Three stages in countercurrent, about 120 °C, no light. **45% chlorine after stage 2** (9, cols. 4–6) | **Selected** |
| Thermal, batch, no solvent | Quantities given only as parts by weight (10). EPA modelled a planned US batch site for a **medium-chain** product of 11.7 kt in its first year, and 45.5 t of a C18 product (11, Table 1 and Appendix E). These are plans, not output, and the start of the reaction is not stated | Wax to 42–43% chlorine at 100–110 °C, then air stripping (10, col. 2) | Main alternative |
| Photochemical, batch | "Plant equipment" is mentioned without a size (12, col. 5) | 2–5 h to 40% and 3–8 h to 50% chlorine. Light is recommended only above about 50% (12, cols. 4–5) | Variant; not needed at 44% |
| Photochemical, continuous | **OPEN**. Chinese patents were found but could not be opened | None used | Not selected |
| Solid 70% grade in carbon tetrachloride | **OPEN** as plant size. Example with 3,000 parts of wax (12, Example I) | Up to about 70 °C under reflux, 20¾ h, then solvent removal | Not selected: ozone-depleting solvent |
| Solid 70% grade in water | 2,500 kg per batch in an 8 m³ enamelled vessel (13, cols. 3–4) | Liquid chlorine, radical initiator, 7.5 h. Makes 29–35% hydrochloric acid in the reactor | Variant for a solid grade |
| Solid 70% grade, neat | Example with 100 parts of wax (13, Example I) | 130–140 °C, 65 h, poorer quality | Not selected |

**Why the continuous thermal route.** It is the only route found with flows, holdups, temperatures and pressures for each stage. It needs no lamps and no solvent that must be removed afterwards. The transfer has two weak points:

- The patent feed is soft wax with 31% hydrocarbon oil and 5% of a hydrocarbon solvent that stays in the product (9, run 12), not a clean C20–C30 cut.
- It runs near 120 °C. An international review gives 80–100 °C as usual, to limit decomposition (14, section 3.2.1). The same patent also ran a four-step batch series at about 105 °C in 10–15 h, to 56–62% chlorine (9, col. 3). The effect on colour and stability is **OPEN**.

**Checks on the patent data** (*calculated*):

- **Continuous:** 2.23 gal/min of feed at about 0.82 kg/L (blend of the API gravities in (9), with the middle of the range for the oil) is about 415 kg/h. At 58% chlorine this gives about 950 kg/h of product, inside the 940–984 kg/h found from the outlet flow.
- **Holdup:** 1,120 and 1,270 gal over outlet flows of 2.57 and 2.75 gal/min give about 7.3 and 7.7 h, so **15 h for two stages**.
- **Water process:** 2,500 kg at 72% chlorine needs 3,600 kg of chlorine; the patent charges 3,570 kg.

### The permit linked in the issue

Annex D of the [INOVYN permit](https://assets.publishing.service.gov.uk/media/5a80044b40f0b62305b88aa5/1_INOVYN_Chlorvinyls_Permit_V006_LCP__2_.pdf#page=65) for Runcorn, England, took effect on 1 January 2016 (15, PDF pp. 6, 65–70). It states:

- **Feeds and grades:** C10–C13 and C14–C17 paraffins, with up to 71 wt% chlorine.
- **HCl:** absorbed in water and purified to 36% hydrochloric acid for sale.
- **Chlorine in the off-gas:** caught in a caustic scrubber.
- **Vents:** one main stack, with a chlorine limit of 10 mg/m³ and an HCl target of 10 mg/m³. Storage tanks vent to air.
- **Effluent:** treated on the plant, then sent to other site units.

It gives **no capacity, temperature, reactor type, consumption or yield**.

**Is it still operating? OPEN.** The company's product page, read on 29 December 2026, says its chlorinated paraffins are made at Runcorn (16). The page is undated, so it does not prove operation after the ban of 16 December 2026.

## Library links

Checked against the process files, `coverage.yaml` and `lci/open/`. No process or coverage entry for chlorinated paraffins was found.

| Entry | Relation |
| --- | --- |
| `linear-paraffins-1` | **Does not fit.** It makes C10–C13, which would give a short-chain product: banned in the EU at any chlorine content, and listed under Stockholm above 48 wt% chlorine |
| `lube-base-oils-1` | **Not a wax source as built.** It converts the wax into oil |
| `lci/open`: paraffin wax from slack wax | Possible Tier 0 feed dataset. Based on vacuum gas oil as a stand-in; chain length not matched |
| `linear-alpha-olefins-1` | Has a C20+ olefin cut. Olefins are also used as feed in the USA (1, p. 18), but chlorine then adds to the double bond, so the balance below does not apply |
| `chlor-alkali-1` | **Chlorine quantity fits, pressure does not.** 12.5 t/h of dry gas at 400 kPa (4.0 bar) absolute; this case needs about 7% of it, but at more than the 5.5 bar absolute of stage 2. See [chlorine supply pressure](#chlorine-supply-pressure). The gas holds 1.8 vol% oxygen. Also supplies caustic soda |
| `chlorine-from-hcl-1` | **Possible HCl outlet, not a drop-in.** It takes 11.0 t/h of anhydrous HCl; this case makes about 4% of that. Chlorine and organics in the gas need checking |
| `hydrogen-chloride-1` | Makes the same product, 33% acid, on purpose. Template for the absorber, not a user |
| `4-hydroxybenzoic-acid-1` | Example of a user of 33% hydrochloric acid |
| `benzyl-chloride-1` | Closest template: continuous liquid chlorination with HCl absorption, but with lamps |
| `epoxidized-soybean-oil-1` | Stabiliser supply |

Recycling all HCl through `chlorine-from-hcl-1` (1.030 kg of HCl per kg of chlorine) would return about 439 kg of chlorine per t of product, or 49% of the demand (*calculated*).

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of chlorinated paraffin at 44 wt% chlorine, before stabiliser | Selected |
| Capacity | 8 kt/a, 8,000 h/a, 1 t/h | **ASSUMED**, close to the operation in (9) |
| Paraffin | C20–C30, at most 1–2% isoparaffins and under 100 ppm aromatics | Typical feed in North America and Western Europe (8, p. 1) |
| C17 and shorter in the feed | Under 0.1 wt% | (1, p. 19); a tighter limit may be needed |
| Chlorine | Dry gas, taken as pure in the balance | Purity limit **OPEN** |
| Chlorine pressure | Above 5.5 bar absolute at the stage 2 inlet; `chlor-alkali-1` delivers 4.0 bar absolute | Mismatch. Compression or another supply pressure is **OPEN** |
| Iron | Keep to trace level: ferric chloride slows the reaction and darkens the product (12, cols. 1 and 5) | Limit **OPEN** |

**Inside:** wax melting, two chlorination stages with external coolers, gas–liquid separation, stripping, stabiliser dosing, product storage, HCl absorption, caustic scrubber.

**Not yet placed:** a chlorine compressor, if one is needed.

**Outside:** wax and chlorine production, final treatment of effluent and spent caustic, users of the acid.

```text
                       ┌──── gas: HCl + unreacted Cl2 ────┐
                       ▼                                  │
paraffin wax ─►[1 Melt]─►[2 Stage 1]── liquid ──►[3 Stage 2]◄── chlorine
                             │ gas                        │ liquid, 44% Cl
                             ▼                            ▼
               [6 Cooler, HCl absorber]◄── gas ──[4 Strip with air or nitrogen]
                 │              │                         │
                 ▼              ▼                         ▼
        hydrochloric acid  [7 Caustic scrubber]  [5 Stabiliser] ─► product storage
                                │
                                ├─► vent
                                └─► spent caustic
```

This outline is our own arrangement. Two stages follow from the 45% reached after stage 2 in (9). Sending the strip gas to the absorber is **ASSUMED**.

1. **Chlorination.** Fresh chlorine enters the last stage and its off-gas feeds the first. The patent runs stages 1 and 2 at 122–123 °C, with reactors at about 45 and 65 psig (4.1 and 5.5 bar absolute, *calculated*). It removes heat in an external exchanger, because the viscous wax transfers heat poorly to a jacket (9, cols. 5 and 7).
2. **HCl outlet.** After three stages the gas is anhydrous HCl with 2–3 vol% chlorine (9, col. 5, ll. 14–18). The value for two stages is **OPEN**. Base case: absorption to 36% acid, as in the permit.
3. **Stripping.** Batch evidence: cool to 85 °C while a little chlorine still flows, then blow air for 90 min. This left 65 ppm acidity, as HCl (10, cols. 2–3).
4. **Stabiliser.** Added after stripping. One patent allows up to about 5% (12, col. 7), so the dose depends on the use.
5. **Vents and effluent.** Main vent after the scrubber, tank vents, spent caustic, cleaning water. Flows are **OPEN** except those below.

### Chlorine supply pressure

**Chlorine from `chlor-alkali-1` cannot flow into the reactor as proposed.** It arrives at 4.0 bar absolute. Fresh chlorine enters stage 2, which runs at about 5.5 bar absolute in the patent (9).

- **Shortfall:** at least 1.5 bar, a pressure ratio of about 1.4 (*calculated*). The pipe, control valve, gas distributor and liquid head above it add to this; their losses are **OPEN**.
- **Stage 1 is no way around it.** At about 4.1 bar absolute it is also above the supply pressure.
- **Backflow:** the reactor is at the higher pressure, so HCl and organics could flow back into the chlorine line.

**How to close the gap is OPEN.** No option is selected:

| Option | What must be settled |
| --- | --- |
| Compress the chlorine at this plant | Compressor type, power, outlet temperature and materials for dry chlorine |
| Take chlorine at a higher pressure | Whether `chlor-alkali-1` can deliver more than its 4.0 bar absolute, or another source such as vaporised liquid chlorine, with its larger inventory hazard |
| Run the reactors at lower pressure | Chlorine uptake, residence time and chlorine slip. The patent data in this brief do not cover it |

## Mass balance per tonne

### Average formula

**C24H42.66Cl7.34, 591.5 g/mol**, made from C24H50 (338.7 g/mol).

- C24 is **ASSUMED** as the average chain. A review also uses C24 for commercial long-chain grades (14, Table 2).
- With x chlorine atoms per molecule, 0.44 = 35.45 x / (338.664 + 34.442 x), so **x = 7.342** (*calculated*).
- Atomic masses: C 12.011, H 1.008, Cl 35.45 (17).

C24H50 + 7.342 Cl2 → C24H42.658Cl7.342 + 7.342 HCl

1,000 / 591.54 = 1.6905 kmol of product, so 12.412 kmol of chlorine react and 12.412 kmol of HCl form.

### Screening case

Unreacted chlorine is 2.5 vol% of the off-gas, the middle of the range in (9). Using it for two stages is **ASSUMED**. The base case also **ASSUMES** no loss of wax or product, no HCl left in the product and no side reactions.

| Per t of product | Calculation, kmol × kg/kmol | kg | C, kg | H, kg | Cl, kg |
| --- | --- | ---: | ---: | ---: | ---: |
| Paraffin | 1.6905 × 338.664 | 572.5 | 487.3 | 85.2 | 0.0 |
| Chlorine | (12.412 + 0.318) × 70.90 | 902.6 | 0.0 | 0.0 | 902.6 |
| **In** | | **1,475.1** | **487.3** | **85.2** | **902.6** |
| Chlorinated paraffin | 1.6905 × 591.541 | 1,000.0 | 487.3 | 72.7 | 440.0 |
| Hydrogen chloride | 12.412 × 36.458 | 452.5 | 0.0 | 12.5 | 440.0 |
| Chlorine to scrubber | 0.318 × 70.90 | 22.6 | 0.0 | 0.0 | 22.6 |
| **Out** | | **1,475.1** | **487.3** | **85.2** | **902.6** |

**Residual: 0.0 kg in total and for C, H and Cl.** This shows that the arithmetic is consistent, not that a plant performs this way.

- **Chlorine demand:** 880.0 kg react. Exactly half ends in the product and half in HCl.
- **Plausibility:** a review reports about half a tonne of hydrochloric acid per tonne of product (14, section 3.2.1).

### Streams outside the table

All *calculated* per t of product:

| Stream | Amount |
| --- | ---: |
| 36% hydrochloric acid, if all HCl is absorbed | 1,257 kg, with 804 kg of water |
| Sodium hydroxide for the scrubber, Cl2 + 2 NaOH → NaCl + NaOCl + H2O | 25.5 kg |
| Stabiliser at 0.05 wt% | 0.5 kg |
| Oxygen entering with chlorine from `chlor-alkali-1` (1.8 vol%) | 7.5 kg |

### Sensitivity

| Case | Paraffin, kg | Chlorine fed, kg | HCl, kg |
| --- | ---: | ---: | ---: |
| Base | 572.5 | 902.6 | 452.5 |
| 43% chlorine | 582.2 | 882.1 | 442.2 |
| 45% chlorine | 562.8 | 923.1 | 462.8 |
| Average chain C22 or C26 | 572.5 | 902.6 | 452.5 |
| 2 or 3 vol% chlorine in off-gas | 572.5 | 898.0 or 907.2 | 452.5 |
| Solid grade, 70% chlorine | 319.9 | 1,435.9 | 719.9 |

**The assumed chain length does not matter to the balance.** To the precision shown, only the chlorine content does.

## Energy

**Reaction heat: about 1.3–1.7 GJ per t of product, or 0.37–0.46 MW at 1 t/h** (*calculated*). No measured value was found, so small molecules stand in for the wax (**ASSUMED**), using gas-phase formation enthalpies at 298 K (17):

| Stand-in reaction | kJ per mol of chlorine |
| --- | ---: |
| Propane → 2-chloropropane | −133 |
| Chloroethane → 1,2-dichloroethane | −107 |

Heating of the wax, stripping, pumping, any chlorine compression and the heat of absorbing HCl are **OPEN**.

## Hazards to address in a design

**Not assessed.** The points below are a starting list.

- **Exotherm.** The reaction is exothermic and heat removal is important (14, section 3.2.1). Loss of cooling or circulation while chlorine flows, and unreacted chlorine building up in the liquid, need their own study. No runaway data were found.
- **Chlorine with organics.** Most combustibles burn in chlorine, flammable gases form explosive mixtures with it, and it can ignite steel at 100 °C when rust or carbon is present (18). The reactor runs hotter than that, so materials and metal temperature are critical. The patent prefers carbon steel, while calling nickel or glass-lined equipment common practice (9, col. 4). **This must not be adopted without independent evidence.**
- **Backflow into the chlorine line.** The reactor pressure is above the proposed supply pressure. Loss of a compressor or of supply pressure needs its own study.
- **Toxic gases.** US workplace ceilings are 1 ppm for chlorine and 5 ppm for hydrogen chloride (19). Levels immediately dangerous to life or health are 10 ppm and 50 ppm (18).
- **Inventory.** US process safety rules start at 1,500 lb (680 kg) of chlorine and 5,000 lb (2,268 kg) of anhydrous HCl (20). At 0.90 t/h, the chlorine threshold equals about 45 min of feed (*calculated*).
- **Decomposition.** Chlorinated paraffins start to lose HCl at about 200 °C (11, p. 8, note b). Hot spots and heater surfaces must stay well below that.
- **Oxygen.** Oxygen from the chlorine, and air used for stripping, can meet organic vapour. Flammable limits are **OPEN**; nitrogen is the safer first choice for stripping.
- **Environment.** Product losses to water and sludge matter because the product is very persistent (1, p. 11).

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. A decision by a person that a long-chain grade should be published as a process, given its persistence and possible later listing.
2. A specification for a C20–C30 wax with measured C14–C17 content, and the same for the product.
3. A supplier or library process for that wax.
4. Evidence of a commercial plant making this grade: mode of operation, capacity and consumption.
5. Yield, wax loss with the off-gas, and chlorine slip after two stages.
6. Steam, power and cooling demand.
7. How chlorine reaches more than 5.5 bar absolute: compression, or a source at another pressure.

**For Tier 2** (flowsheet and simulation):

1. Kinetics and chlorine uptake at 80–125 °C, or a fixed conversion for each stage.
2. Heat of reaction, heat capacity and viscosity of partly chlorinated wax.
3. Solubility of chlorine and HCl in the product, to size the stripper.
4. HCl specification of the chosen outlet, and removal of chlorine and organics.
5. Materials, scrubber and vent design, effluent flow, and a hazard study.
6. A complete check of regulations and patents.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All sources were read on 29 December 2026. Patent texts were read from the scans, partly by text recognition; column and line numbers can be off slightly.

| No. | Source | Read |
| --- | --- | --- |
| 1 | Environment Agency, [PBT properties of Long Chain Chlorinated Paraffins](https://assets.publishing.service.gov.uk/media/62d52af7d3bf7f285d975437/Persistent__Bioaccumulative_and_Toxic__PBT__properties_of_Long_Chain_Chlorinated_Paraffins__LCCPs__-_report.pdf), July 2022 | Summary, sections 1.1–1.6, 8.4 and 9 |
| 2 | Stockholm Convention, [chemicals added since 2009](https://www.pops.int/TheConvention/ThePOPs/TheNewPOPs/tabid/2511/Default.aspx) | Decision list and table |
| 3 | [Regulation (EU) 2019/1021](https://eur-lex.europa.eu/eli/reg/2019/1021/oj/eng), original 2019 text and [consolidated text of 30 September 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02019R1021-20260930) | Annex I, entry for C10–C13, the same in both |
| 4 | UN depositary notification [C.N.672.2025](https://treaties.un.org/doc/Publication/CN/2025/CN.672.2025-Eng.pdf), 16 December 2025, with decision SC-12/10 | Notice, PDF p. 1; decision, from PDF p. 24 |
| 5 | [Delegated Regulation (EU) 2026/2035](https://eur-lex.europa.eu/eli/reg_del/2026/2035/oj/eng), 11 September 2026 | Recitals and annex |
| 6 | [The Persistent Organic Pollutants (Amendment) Regulations 2026](https://www.legislation.gov.uk/uksi/2026/1257/made), UK SI 2026/1257 | Regulations 1–3, entry for medium-chain grades |
| 7 | HARKE Chemicals, [Chlorinated Paraffins product range](https://cdnc.heyzine.com/flip-book/pdf/3589e9938a829ca0ebed5c49a8420a6d34f3f240.pdf), November 2026 | Row "Cloparin 42 L", PDF p. 2. Trade literature |
| 8 | OECD, [SIDS assessment profile, long-chain chlorinated paraffins](https://hpvchemicals.oecd.org/ui/handler.axd?id=1d14d8f0-62af-4ec4-9395-cdbc813e0697), October 2009 | Category definition and use section |
| 9 | National Distillers, [US 2,997,508](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2997508), Chlorination process, 1961 | Cols. 1–8; run 12 in col. 3 |
| 10 | Hercules Powder, [US 2,433,419](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2433419), Method of chlorinating paraffin, 1947 | Cols. 1–4 |
| 11 | US EPA, [risk assessment for P-12-0282 to 0284](https://www.epa.gov/sites/production/files/2015-12/documents/dover_-_standard_review_risk_assessment_p-12-0282-0284_docket_0.pdf) | Table 1, p. 6; p. 8; Appendix E, pp. 129 and 137 |
| 12 | Neville Chemical, [US 3,567,610](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3567610), Production of chlorinated paraffins, 1971 | Cols. 1–8 |
| 13 | [US 6,114,591](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6114591), Process for preparing highly chlorinated paraffins, 2000 | Cols. 1–7 |
| 14 | WHO/IPCS, [Environmental Health Criteria 181](https://www.inchem.org/documents/ehc/ehc/ehc181.htm), 1996 | Section 3.2.1 and Table 2 |
| 15 | Environment Agency, [permit EPR/BS5428IP/V006](https://assets.publishing.service.gov.uk/media/5a80044b40f0b62305b88aa5/1_INOVYN_Chlorvinyls_Permit_V006_LCP__2_.pdf), 17 December 2015 | Introductory note, notice and Annex D |
| 16 | INEOS Inovyn, [CERECLOR product page](https://www.ineos.com/businesses/inovyn/products/chlorchemicals/organic-chlorine-derivatives-ocd/cereclor/) | Whole page |
| 17 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, MIT licence | Atomic masses; `Hfg`, method `CRC`, kJ/mol: propane −103.8, 2-chloropropane −144.9, chloroethane −112.1, 1,2-dichloroethane −126.4, HCl −92.3 |
| 18 | NOAA CAMEO Chemicals, [chlorine](https://cameochemicals.noaa.gov/chemical/2862) and [hydrogen chloride](https://cameochemicals.noaa.gov/chemical/3598) | Fire, reactivity and exposure limits (credited there to EPA and NIOSH) |
| 19 | 29 CFR 1910.1000, [Table Z-1](https://www.law.cornell.edu/cfr/text/29/1910.1000) | Entries for chlorine and hydrogen chloride; Cornell copy |
| 20 | 29 CFR 1910.119, [Appendix A](https://www.law.cornell.edu/cfr/text/29/1910.119) | Entries for chlorine and anhydrous hydrochloric acid; Cornell copy |
| 21 | This library: the process folders, `coverage.yaml` and `lci/open/` files named above | December 2026 |
| 22 | UN depositary notification [C.N.766.2017](https://treaties.un.org/doc/Publication/CN/2017/CN.766.2017-Eng.pdf), 18 December 2017, with decision SC-8/11 | Decision in English, PDF p. 18 |

**Not read:** Ullmann and Kirk-Othmer, both titled Chlorinated Paraffins (leads from the issue, not accessed); the Environment Agency's 2009 risk evaluation, cited only through (1); Chinese patents on continuous chlorination (the site refused access); the permit application, which would describe the Runcorn process.
