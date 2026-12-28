# Maltitol syrup from high-maltose syrup

**Unreviewed discovery brief for [#705](https://github.com/ChemE-as-Code/process-library/issues/705)** (trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and #306). A purchased maltose-rich starch syrup is hydrogenated over Raney nickel in a continuous fixed bed, polished and evaporated. No process ID is reserved and maturity is not assessed. Numbers in parentheses such as (1) point to the source register. A design value without a source is **ASSUMED** or **OPEN**.

## The two questions of the issue

**Which feed?** A maltose-rich syrup with **67.3% maltose on dry substance (DS)**, not a mixed hydrolysate defined only by its dextrose equivalent (DE).

**Which product?** **Maltitol syrup at 70% DS** is the reference product. Crystalline maltitol is a named variant that adds a purification branch and leaves large co-product streams.

| | Feed (selected) | Maltitol syrup (reference) | Crystalline maltitol (variant) |
| --- | --- | --- | --- |
| Main component, % of DS | Maltose 67.3 (1, col. 9 l. 39–42) | Maltitol 67.2 measured (1, col. 9 l. 47–51); EU at least 50 (7) | EU at least 98 (7) |
| Rest, % of DS | Glucose 1.6, maltotriose 13.2, longer chains 17.9 (1) | Sorbitol 1.8, maltotriitol 13.2, longer polyols 17.8, unreduced 0.03 (1) | At most 2 |
| Water | 50% (1) | EU at most 31% (7); design 30%, **ASSUMED** | EU at most 1% (7) |
| Reducing sugars, as glucose on DS | DE about 44, calculated below | EU at most 0.3% (7) | EU at most 0.1% (7) |
| Nickel | **OPEN** | EU at most 2 mg/kg (7) | EU at most 2 mg/kg on DS (7) |

The EU also requires at least 99% hydrogenated saccharides on DS in the syrup (7). Other markets are **OPEN**.

### Why DE cannot specify the feed

DE counts reducing ends, whichever molecule carries them. If each molecule has one, and the longer chains average ten glucose units (**ASSUMED**), the selected feed has a DE of 43.7. With averages of 4 and 20 units the result is 46.6 and 42.7. A mixture of 36.7% glucose and ten-unit chains would have the same DE and no maltose at all.

Hydrogenation keeps the chain lengths almost unchanged, so **the maltose content of the feed sets the maltitol content of the product**:

| Feed | Maltose in feed, % DS | Maltitol after hydrogenation, % DS | Meets the EU 50% for syrup? |
| --- | ---: | ---: | --- |
| Low-maltose hydrolysate (1, Example 2, col. 12 l. 20–47) | 49.1 | 49.0 | No |
| Mixed starch hydrolysate (2, Example 5, col. 7 l. 11–38) | 53.6 | 53.8 on day 5 | Yes, with little margin |
| **Selected** (1, Example 1) | **67.3** | **67.2** | **Yes** |
| β-Amylase and pullulanase syrup (3, Example 1, col. 6 l. 24–67) | 74.9 | 73.1 | Yes |
| High-maltose syrup (4, Example 1, col. 7 l. 58 to col. 8 l. 3) | 87.7 | 87.4 | Yes |

The high-dextrose syrup of the [glucose syrup brief](729-glucose-syrup-dextrose.md) cannot be used. Its dextrose content of 95.5% leaves at most 4.5% for all other sugars, and its glucose would become sorbitol. The [maltodextrin](728-maltodextrin.md) is stopped at DE 10.5, before extensive saccharification, so it is not a maltose feed either.

## Functional unit and plant gate

| Item | Proposal |
| --- | --- |
| Functional unit | 1 t DS in maltitol syrup at 70% DS and 67.2% maltitol on DS, at the plant gate. **ASSUMED** basis. Report contained maltitol and water as separate lines |
| Bought in | High-maltose syrup at 50% DS, hydrogen, nickel alloy or catalyst, caustic for its activation, activated carbon, ion-exchange resin and regenerants, utilities |
| Included | Feed preheating, hydrogen compression and recycle, fixed-bed reactors, gas separation, carbon and ion exchange, evaporation, syrup storage |
| Added for the variant | Chromatography, further evaporation, crystallisation, centrifuge, dryer, co-product concentration |
| Excluded | Starch milling, liquefaction and saccharification, hydrogen production, wastewater treatment after the gate, packing, distribution |
| Capacity, site, operating hours | **OPEN** |

**The feed is a data gap, not a free input.** No entry supplies it (see the library check). The preferred solution is a high-maltose case of #729, sharing liquefaction and refining but using β-amylase instead of glucoamylase. One example starts from maize starch at 37% DS and liquefies at 107 °C for 6 min to DE 7.5. It then saccharifies with β-amylase and pullulanase at pH 5.7 and 57 °C for 48 h, giving 74.9% maltose (3, col. 6 l. 25–48). A lower-maltose recipe that matches the selected feed is **OPEN**.

## Route choice

| Route | Reported conditions and result | Decision |
| --- | --- | --- |
| Raney nickel, continuous fixed bed | 140 °C, 150 kg/cm² (14.7 MPa), 50% DS. 10 L/h over four 5 L vessels, or 0.5 h⁻¹ on empty vessel volume (calculated). Three days, 0.03% unreduced (1, col. 8 l. 45–47, col. 9 l. 36–51) | **Selected** |
| Same type, purer maltose | 135 °C, 0.6 h⁻¹, 50% feed of 95.2% purity: 94.9% maltitol and 0.07% residue on day 5 (2, col. 6 l. 55–67, col. 7 Table 4). Pressure as in its Example 1, 150 kg/cm² (2, col. 5) | Supports the selection |
| Same type, dilute feed | 140 °C, 1,800 psig (12.4 MPa), 30% feed: at 0.5 h⁻¹ 28.53% maltitol and 0.93% sorbitol in the product, no maltose detected (6, Example 1, Table 1) | Comparison for by-product sorbitol; more water to evaporate |
| Raney nickel, stirred batch | 125 °C, 55 kg/cm² (5.4 MPa), 45% DS, time not given (3, col. 6 l. 52–57) | Fallback |
| Activated nickel, stirred batch | 135 °C, 43 bar, 180 min, 52% DS, catalyst 4% of DS. Feed 96% disaccharides, product 94.8% (disaccharide fraction, as DP2) (5, col. 8 l. 32–57) | Best complete batch recipe; fallback |
| Ruthenium on carbon | Laboratory batch in water and isooctane, 120 °C and 20–40 bar hydrogen: quantitative maltose conversion, over 99% selectivity to maltitol, metal loss below 0.01 wt% (8, abstract) | Alternative |

**Reason for the selection.** Source (1) gives feed analysis, product analysis and full reactor conditions for a feed that passes the EU limit. It also prefers a continuous fixed bed to powder batches at industrial scale (1, col. 5 l. 37–42). The bed avoids filtering catalyst powder from the main stream, but needs about three times the pressure of the batch recipes.

**Supported ruthenium in a fixed bed is not selected.** Patents name ruthenium on carbon as suitable for this step (4, col. 5 l. 28–34; 5, col. 4 l. 27–32), but no open fixed-bed run with maltose was found. Source (8) avoids nickel in the product at a much lower pressure, so the route deserves a second look once bed life and metal recovery are known.

None of these sources reports operating-plant data. The three days in (1) say nothing about catalyst life. Its hydrogen flow of 85 L/h is also unclear. At normal conditions it would be about 3.8 mol/h, while the feed needs roughly 15 mol/h (calculated, solution density **ASSUMED** 1.2 kg/L). It may be a flow at pressure or a vent reading, so hydrogen excess is **OPEN**.

## Reaction and screening balance

C₁₂H₂₂O₁₁ + H₂ → C₁₂H₂₄O₁₁, with 342.297 + 2.016 = 344.313 kg/kmol.
One tonne of pure maltitol needs 994.1 kg maltose and 5.9 kg hydrogen. Every other sugar also takes up one H₂ per molecule.

Two side reactions of different kinds lower the maltitol content:

- **Hydrolysis** splits the glucosidic bond with water and uses no hydrogen. Maltose gives two glucose: C₁₂H₂₂O₁₁ + H₂O → 2 C₆H₁₂O₆. Maltitol gives one glucose and one sorbitol: C₁₂H₂₄O₁₁ + H₂O → C₆H₁₂O₆ + C₆H₁₄O₆.
- **Hydrogenation of the glucose** formed is a separate, later step: C₆H₁₂O₆ + H₂ → C₆H₁₄O₆.

If both steps go to completion, either path ends at two sorbitol per disaccharide and two H₂ per original maltose, instead of one H₂ for maltitol. Glucose that is not hydrogenated remains as reducing sugar.

**ASSUMED** for the balance: complete hydrogenation, no hydrolysis, no losses, no rinse water, longer chains averaging ten units (1,639.4 kg/kmol).

| Per tonne of DS in the syrup | In, kg | Out, kg |
| --- | ---: | ---: |
| Glucose → sorbitol | 15.9 | 16.1 |
| Maltose → maltitol | 669.7 | 673.7 |
| Maltotriose → maltotriitol | 131.4 | 131.9 |
| Longer chains → longer polyols | 178.1 | 178.3 |
| Hydrogen, net | 4.9 | |
| **Dry substance** | **1,000.0** | **1,000.0** |
| Water in feed; in product at 70% DS | 995.1 | 428.6 |
| Water evaporated | | 566.6 |
| **Total** | **1,995.1** | **1,995.2** |

The 0.1 kg difference is rounding. **Check against the measurement:** the balance gives 1.6% sorbitol, 67.4% maltitol, 13.2% maltotriitol and 17.8% longer polyols. The patent reports 1.8, 67.2, 13.2 and 17.8 (1). The small shift from maltitol to sorbitol is consistent with some hydrolysis followed by hydrogenation of the glucose released, but may also be analytical error. Use the measured composition for the product.

With chain averages of 4 or 20 units, net hydrogen is 5.2 or 4.8 kg. Dissolved, purged and leaked hydrogen is **OPEN**.

**Evaporation.** At 2.36 MJ/kg, the latent heat used in the [sorbitol brief](702-sorbitol.md), 566.6 kg takes 1.34 GJ per tonne DS in a single effect. Sensible heat, boiling-point rise, rinse water and multi-effect savings are not included. This figure does not size a steam system.

**Upstream starch.** The feed corresponds to 951.6 kg of dry starch and 43.5 kg of bound water per tonne of product DS, by stoichiometry and without losses.

## Flowsheet

1. **Feed.** Receive refined syrup, adjust pH and preheat. The pH set point and the metal and sulphur limits that protect the catalyst are **OPEN**.
2. **Hydrogenation.** Upflow beds in series, gas separation, hydrogen recycle and purge.
3. **Polishing.** Activated carbon and ion exchange remove colour, salts and dissolved nickel. Leaching can matter: a dilute-feed test found no nickel in the product at 2,000 psig, 4.1 ppm at 1,100 psig and 215 ppm at 100 psig (6, Example 2, Table 2). The second value is above the EU limit, so pressure and resin duty are linked.
4. **Evaporation** to 70% DS. This is the end of the reference case.

Steps 1 to 4 match the [sorbitol](702-sorbitol.md) and [xylitol](707-xylitol.md) briefs in type. The sorbitol brief also selects a Raney nickel fixed bed, so the two can share one template for the hydrogen loop, polishing and evaporation. The xylitol brief uses a stirred slurry, which fits the batch fallback. Feed composition and temperature must stay specific to each product.

### Crystalline variant

Three routes to a liquor pure enough to crystallise:

| Route | Evidence | Consequence |
| --- | --- | --- |
| Hydrogenate, then separate in two chromatography stages | From the selected feed; crystals of 99.7% maltitol (1, Example 1, Tables 1–3) | Same reactor as the reference case. Large co-product and evaporation load |
| Buy 87.7% maltose, one stage after hydrogenation | 85.7% of DS recovered at 95.8% maltitol. Of that, 41.4% crystallises at 99.4% purity (4, col. 8 l. 16–43) | Smaller co-product, dearer feed |
| Separate the maltose before hydrogenation | Fraction of 96% disaccharides (5, col. 7 l. 60 to col. 8 l. 26). Double crystallisation gives over 99.5% purity and a stated recovery of 65%, basis not given (5, col. 8 l. 60 to col. 9 l. 16) | Clean hydrogenation; the rejected sugars stay unhydrogenated |

The first is proposed as the **switchable branch**, since it takes the reference hydrogenate unchanged. Its bench results were converted to yields for this brief:

| Step (1, Example 1) | DS to the main stream | Maltitol to the main stream |
| --- | ---: | ---: |
| First separation: 282.6 of 401.4 kg DS (col. 10, Table 1) | 70.4% | 87.2% |
| Second separation: 168.2 of 263.3 kg DS (col. 11, Table 2) | 63.9% | 75.2% |
| Crystallisation, 78% DS, 55 to 20 °C in 24 h: 83.1 of 150.9 kg DS (col. 11 l. 16–28, Table 3) | 55.1% | 55.9% |
| **Once through** | **24.8%** | **36.6%** |

Without recycle, 1 t of crystals thus needs 4.04 t DS of hydrogenate and leaves 3.04 t DS of other polyols. Reworking the mother liquor (96.3% maltitol) improves this. The bench eluates are also very dilute. Concentrating the second one from 6.9 to 78% DS removes 24 t of water per tonne of crystals, and the first from 29.2 to 60% another 5 t. A simulated moving bed should need less water, but its performance on this feed is **OPEN**.

The variant is therefore a multi-product plant. The LCA needs an allocation between crystals and polyol syrups. Source (1, col. 8 l. 1–9) names hydrogenated starch hydrolysate as an outlet for the side fractions. The EU syrup definition also allows separately hydrogenated components to be blended (7), but any blend must still hold 50% maltitol. No credit is assumed.

## Library check

Search of `lci/`, `chemicals/`, `coverage.yaml` and `processes/` on 28 December 2026, with `grep -rliE 'maltitol|maltose'`:

| Item | Result |
| --- | --- |
| Maltitol | No producer, no coverage entry, no chemical slug and no consumer |
| Maltose or high-maltose syrup | No producer and no activity in `lci/open/`. The word appears only in `cyanocobalamin-1`, where notes mention maltose in fermentation media |
| Glucose syrup | `glucose-corn-wet-milling` in `lci/open/chemicals-feeds-c1.yaml` is a Tier-0 estimate for glucose. **Do not use it as the maltose feed** without saying so: the sugar profile and enzymes differ |
| Starch | `starch-maize-wet-milling` in `lci/open/chemicals-organics-b3.yaml`, for a later upstream case |
| Hydrogen | Available: `hydrogen-1` gives 99.9 mol% at 28.5 bar(a) according to `lci/mappings.yaml`. Compression to about 147 bar belongs inside this boundary. `hydrogen-pem-electrolysis-1` is an alternative |
| Hydrogenation | `sorbitol-glucose-hydrogenation` in `lci/open/chemicals-organics-b3.yaml` assumes a compressor at about 50 bar and 0.25 kWh/kg. Neither transfers to 147 bar |

This brief changes none of these files.

## Open points

- **Industrial evidence.** Reactor type, catalyst life, yield and utilities from an operating plant.
- **Heat of reaction and kinetics.** No open value was collected. Heat removal limits bed size and feed strength.
- **Catalyst.** Bed life, nickel loss, reactivation, caustic use and metal reclamation.
- **Pressure basis.** Sources (1), (2) and (3) do not say gauge or absolute.
- **Polishing.** Carbon dose, resin capacity, regenerants, rinse dilution and DS losses.
- **Physical data.** Density, viscosity and boiling-point rise of the syrup, maltitol solubility with other polyols present, and syrup storage temperature.
- **Hazards. Not assessed.** No open hazard source was read. The inventory includes hydrogen at about 147 bar, activated nickel catalyst, nickel-bearing solids and effluent, caustic for activation with hydrogen release, hot syrup, and polyol dust in the variant. The isooctane system in (8) would add a flammable solvent.

## Next deliverable

A block flow diagram and component balance of the syrup case, with the crystalline branch as a switch. The step to a library entry then needs:

| Level | Still missing |
| --- | --- |
| Tier-1 dataset | A sourced high-maltose syrup activity, DS losses, hydrogen purge, compressor and pump power, steam with a stated number of effects, catalyst and resin make-up, wastewater |
| Tier-2 process | Also capacity and hours, heat of reaction, kinetics or a scale-up basis, catalyst cycle, syrup properties, equipment sizes and a hazard review |

First agree on three things: 67.3% maltose as the feed specification, syrup as the reference product, and who models the high-maltose syrup (#729 or this entry).

## Source register

**Read for this brief. All numbers come from these or from calculation.**

1. Yoneda, Tateno, Magara and Okamoto (Towa Chemical), [US 5,932,015, Process for manufacturing crystalline maltitol](https://patents.google.com/patent/US5932015A/en), 1999. Description and Examples 1 to 5. Reuse: patent note.
2. Shimazu et al. (Towa Chemical, Nikko Rica), [US 6,414,201 B1, Raney catalyst and sugar-alcohol process](https://patents.google.com/patent/US6414201B1/en), 2002. Examples 1, 4 and 5. Its tables call the residue "nonreducing substance"; it is read here as unconverted sugar. Reuse: patent note.
3. Devos and Gouy (Roquette), [US 4,849,023, Product with a high content of maltitol](https://patents.google.com/patent/US4849023A/en), 1989. Description and Example 1. Reuse: patent note.
4. Magara et al. (Towa Chemical), [US 5,873,943, Process for manufacturing crystalline maltitol](https://patents.google.com/patent/US5873943A/en), 1999. Description and Example 1. Reuse: patent note.
5. Stouffs et al., [US 7,935,190 B2, Process for preparing maltitol enriched products](https://patents.google.com/patent/US7935190B2/en), 2011. Description and Example. Reuse: patent note.
6. Bloom, Martin and Ma (Archer Daniels Midland), [US 2019/0345185 A1, Continuous process for hydrogenation of maltose to maltitol](https://patents.google.com/patent/US20190345185A1/en), 2019. Published application, listed as abandoned by Google Patents. Examples 1 and 2 with Tables 1 and 2. Reuse: patent note.
7. European Commission, [Regulation (EU) No 231/2012](https://eur-lex.europa.eu/eli/reg/2012/231/oj), Annex, entries E 965 (i) and E 965 (ii). Consolidated text of 23 April 2024 read; later amendments were not checked. Reuse with acknowledgement under [Commission Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj).
8. Polidoro et al. (2022), [Multiphase hydrogenation of sugars over Ru/C, doi:10.1021/acssuschemeng.1c08540](https://doi.org/10.1021/acssuschemeng.1c08540). **Abstract only**, read through OpenAlex, which lists the article as CC BY. Conditions are laboratory scale.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. Facts are restated in our own words. This is no licence to practise an invention, and legal status was not checked.

**Library sources.** The briefs and files named above, CC BY 4.0. Molar masses are calculated from the values used in the glucose syrup brief.

**Scope pointers only. Not accessed for values, no numbers used**

- [Kirk-Othmer, Sugar Alcohols](https://doi.org/10.1002/0471238961.1921070112012319.a01.pub2). All rights reserved.
- [Ullmann's, Sugar Alcohols](https://doi.org/10.1002/14356007.a25_413.pub3), Section 7, known here only through the scope note on #705. All rights reserved.
