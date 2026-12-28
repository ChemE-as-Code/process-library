# Alkali-metal alkyl xanthates (flotation collectors)

**First model proposed for [#1710](https://github.com/ChemE-as-Code/process-library/issues/1710):** sodium isopropyl xanthate, made batchwise and without solvent. Isopropanol, solid sodium hydroxide and carbon disulfide react in a cooled kneader, and the same vessel then dries the product under vacuum.

The candidate name is `xanthates-1`; no process ID is reserved. This is an unreviewed brief, and its maturity is not assessed. Numbers in parentheses such as (1) point to the [source register](#source-register). Numerical inputs come only from US patents, US government sources and an MIT-licensed package. Everything else is **ASSUMED** or open. *Calculated* marks a value derived here.

## Grade and route

**Reference grade: sodium isopropyl xanthate**, C4H7OS2Na. The library makes its alcohol (`isopropanol-1`), and a US patent gives worked examples for this salt (1). Ethyl, isobutyl and amyl grades and the potassium salts stay as variants. They follow the same main reaction, but each needs its own yield, assay and drying data.

| Route | Evidence | Decision |
| --- | --- | --- |
| **Solvent-free kneader** | A patent of 2024 calls it the main industrial method. Its comparison runs use brine cooling, slow addition of powdered hydroxide and 4 h at 20–35 °C (2) | **Reference.** No solvent loop, and the product is technical grade |
| Excess isopropanol | 5 mol of alcohol per mol of hydroxide; 98–99.5% purity at a stated yield of 90% (1, examples 1 and 2) | First alternative. About 4 mol of alcohol per mol of product must be evaporated and separated from water, or 1.5 t/t (calculated) |
| Inert solvent, filtered | In toluene: 97.5% purity, 88% stated yield (1, example 3) | Variant. Adds filtration, solvent drying and mother-liquor recycle |
| Dichloromethane slurry | Reaction heat removed by boiling the solvent under vacuum; 91.2% purity and 95.7% yield for the isobutyl salt (2, embodiment 2) | Comparison only. It adds a chlorinated solvent, and the patent record shows expiry in 2041 |
| Aqueous hydroxide | Potassium salts crystallise from about 50% hydroxide; the sodium isopropyl salt takes up five molecules of water (3) | Variant for solution product. The hydrate makes a dry sodium grade harder |
| Vapour-phase reagents over solid hydroxide | 50–120 °C in nitrogen; the examples reach 50–81% yield (4) | Not selected |

**The main weakness of this choice:** the kneader yields are for isobutyl (91.74%) and ethyl (90.65%) xanthate, not isopropyl. Secondary alcohols react more slowly than primary ones (4), so the transfer is **ASSUMED** and may be optimistic.

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of technical solid product at the plant gate, as composed below | Choice made here |
| Capacity | 5,000 t/a over 8,000 h/a | **ASSUMED**; no open plant size was found |
| Geography | Europe, site unspecified | **ASSUMED** |
| Isopropanol | Liquid, 25 °C, dry | **ASSUMED**; water limit open |
| Sodium hydroxide | Powder, 25 °C, dry | **ASSUMED**; see the feed gap below |
| Carbon disulfide | Liquid, 25 °C | **ASSUMED**; purity limit open |
| Product form | Powder, then extruded granules | Extrusion of a xanthate is shown in (2) |
| Included | Hydroxide milling and charging, kneader, brine cooling, vacuum drying, granulation, dust filter, condenser, vent treatment, on-site carbon disulfide storage | Choice made here |
| Excluded | Making the three feeds, off-site waste treatment, packaging, transport, use in flotation | Choice made here |

The kneader route has no mother liquor. The recycle belongs to the solvent and aqueous variants, where water and dissolved sulfur salts build up and force a purge. Its size is open.

## Overlap with the library

No entry in `coverage.yaml` makes a xanthate as a product.

| Entry or issue | Relation |
| --- | --- |
| `carbon-disulfide-1` ([#891](https://github.com/ChemE-as-Code/process-library/issues/891)) | Feed. This plant would take about 2.6 kt/a, 4% of its output (calculated) |
| `isopropanol-1` | Feed. About 1.9 kt/a, 2% of its output (calculated) |
| `chlor-alkali-1` | Sells 50 wt% caustic soda, but this route needs dry solid. **Concentration to solid is a feed gap** |
| `potassium-hydroxide-1` | Feed of the potassium variants |
| `oxo-butanols-1` | Isobutanol for the isobutyl grade |
| `viscose-staple-1`, [#1574](https://github.com/ChemE-as-Code/process-library/issues/1574) | Cellulose xanthate forms and is consumed inside the fibre process. It stays there |
| [#957](https://github.com/ChemE-as-Code/process-library/issues/957), [#1527](https://github.com/ChemE-as-Code/process-library/issues/1527) | Dithiocarbamates and rubber chemicals: related carbon disulfide chemistry, other products |
| [#1659](https://github.com/ChemE-as-Code/process-library/issues/1659) | Dithiophosphates: another collector family, no shared reaction |
| [#1615](https://github.com/ChemE-as-Code/process-library/issues/1615) | A flotation user, outside this boundary |

No child issue is proposed. The grades fit as variants of one process.

## Process sequence

1. Purge the kneader with nitrogen (**ASSUMED**), then charge isopropanol and carbon disulfide and cool below 20 °C with brine (2).
2. Add powdered hydroxide slowly, keeping the mass below 35 °C, and knead for 4 h at 20–35 °C (2).
3. Warm the jacket and draw vacuum to remove water, alcohol and surplus carbon disulfide. The slurry process uses 50–80 °C water at 0.04–0.05 MPa below atmospheric for 1 h (2). Using this for a kneaded mass is **ASSUMED**.
4. Extrude and cool the granules, then pack them dry.
5. Filter dust from the vapour and condense it. Return the carbon disulfide layer to the next batch, and treat the remaining vent gas.

## Mass balance

Main reaction: C3H7OH + NaOH + CS2 → C3H7OCS2Na + H2O

### Ideal case, per tonne of pure salt

With atomic masses from (5), 1000 / 158.218 = 6.3204 kmol:

| Component | In, kg | Out, kg |
| --- | ---: | ---: |
| Isopropanol | 379.8 | |
| Sodium hydroxide | 252.8 | |
| Carbon disulfide | 481.2 | |
| Sodium isopropyl xanthate | | 1000.0 |
| Water | | 113.9 |
| Total | 1113.8 | 1113.9 |

The 0.1 kg difference is rounding. Sulfur is 405.3 kg in and out.

### Technical case, per tonne of dried product

| Input | Value | Basis |
| --- | --- | --- |
| Alcohol : hydroxide : carbon disulfide | 1 : 1.003 : 1.050 mol | Calculated from the isobutyl kneader run (2, comparison 1) |
| Yield on alcohol | 91.74% | Same run; transfer to isopropyl **ASSUMED** |
| Free hydroxide in product | 0.46 wt% | Same run; "free base" taken as NaOH, **ASSUMED** |
| Water in product | 2.9 wt% | Rounded from the dried granules of (2, embodiment 2); transfer **ASSUMED** |
| Isopropanol in product | 0.5 wt% | **ASSUMED** |
| Carbon disulfide in product | 0 | **ASSUMED**; real residue open, and relevant to safety |
| Hydroxide lost to side reactions | 6.8% of feed | Calculated: what remains after xanthate and free hydroxide |
| Split of that hydroxide | 70% trithiocarbonate, 10% each to sulfide, thiosulfate and sulfate | **ASSUMED**; no measured split with open reuse terms was found |

Side reactions, balanced here. The carbonate co-product and the oxygen source (air leaking in) are **ASSUMED**:

- 3 CS2 + 6 NaOH → 2 Na2CS3 + Na2CO3 + 3 H2O
- CS2 + 6 NaOH → 2 Na2S + Na2CO3 + 3 H2O
- CS2 + 4 NaOH + 2 O2 → Na2S2O3 + Na2CO3 + 2 H2O
- CS2 + 6 NaOH + 4 O2 → 2 Na2SO4 + Na2CO3 + 3 H2O

| Component | In, kg | Product, kg | Vapour, kg | Sulfur, kg |
| --- | ---: | ---: | ---: | ---: |
| Isopropanol | 386.2 | 5.0 | 26.9 | |
| Sodium hydroxide | 257.8 | 4.6 | | |
| Carbon disulfide | 513.8 | | 51.3 | 432.7 in; 43.2 in vapour |
| Oxygen | 1.6 | | | |
| Sodium isopropyl xanthate | | 932.7 | | 378.1 |
| Sodium trithiocarbonate | | 15.7 | | 9.8 |
| Sodium sulfide | | 1.1 | | 0.5 |
| Sodium thiosulfate | | 1.7 | | 0.7 |
| Sodium sulfate | | 2.1 | | 0.5 |
| Sodium carbonate | | 8.1 | | |
| Water | | 29.0 | 81.1 | |
| Total | 1159.4 | 1000.0 | 159.4 | 432.7 in, 432.8 out |

Mass, sulfur, sodium, carbon, hydrogen and oxygen all close; the 0.1 kg in sulfur is rounding. The feeds are gross, before any return of condensate.

**What the balance shows:**

- **The 93.3% assay is a result of the assumptions, not a specification.** The patent measures 91.2% for dried isobutyl granules and 84.1% for the kneaded powder (2). Some impurity is therefore missing here, or the drying is flattering.
- **Drying decides the grade.** The isobutyl kneader run fed 670 parts and forms about 62 parts of water, while its yield and purity imply 642 parts of product (calculated). Most of the water stayed in the powder.
- **About 10% of the sulfur fed leaves as carbon disulfide vapour.** Without recovery it would be the largest sulfur loss, so the condenser and vent treatment belong inside the boundary.
- **The by-product split hardly moves the assay.** All trithiocarbonate gives 93.1%, and an equal four-way split 93.5%. Yields of 90% and 95% give 92.5% and 94.7%.

**A check on the isopropyl data:** examples 1 and 2 of (1) state a 90% yield. Recalculated on carbon disulfide and corrected for purity, they give 88.9% and 93.9%. Use 90–94% as a range for the excess-alcohol variant, not as a precise figure.

## Utilities and carbon disulfide supply

- **Reaction cooling.** The reaction is strongly exothermic and needs refrigerated brine (2). No reaction enthalpy with open reuse terms was found. Each 100 kJ/mol would mean 0.59 GJ per tonne of product (calculated). The patent describes controlling temperature by slow hydroxide addition, so the peak duty sets the dosing time.
- **Drying.** Evaporating the 81 kg of water takes about 0.2 GJ/t at 2.4 MJ/kg (**ASSUMED** rounded latent heat). Alcohol, carbon disulfide, vessel heating and losses come on top.
- **Power.** Kneading a stiff paste, milling, vacuum and refrigeration are the main loads. No figure was found.
- **Carbon disulfide interface.** Liquid delivery at about 0.51 t/t before condensate return. Storage under water or nitrogen, unloading and the stock held on site need a design decision.

## Hazards

- **Carbon disulfide** boils at 116 °F (47 °C), has a flash point of −22 °F (−30 °C) and is flammable in air from 1 to 50 vol%. Its autoignition temperature is so low that steam pipes can ignite the vapour (6). Keep heating surfaces to warm water and exclude air. It is regulated for transport as a flammable liquid with a toxic subsidiary hazard, UN 1131, packing group I (7). Exposure limits still have to be added.
- **Runaway and side reactions.** An older patent reports that thiocarbonates and sulfides form alongside xanthate above 35 °C when water is present (8). Water also promotes these impurities and lowers product stability (9). Loss of cooling or stirring during hydroxide addition is the case to study first.
- **Solid product.** Xanthates are transported as substances liable to spontaneous combustion, Division 4.2, UN 3342, packing group II or III (7). Moist, warm product can decompose, release carbon disulfide and self-ignite (#1710). Dry and cool it before packing. No onset temperature with open reuse terms was found.
- **Dust.** Milled hydroxide is corrosive. Explosion data for xanthate dust are open.
- **Wastes.** Wet isopropanol condensate, wash water and off-grade product carry sulfur. Do not acidify xanthate streams: acid releases carbon disulfide.
- **Materials of construction.** Not sourced. Sulfide, hot caustic and moisture all bear on the choice.

## Open questions

1. Measured yield, assay and by-product analysis for kneaded sodium isopropyl xanthate.
2. A product specification with open reuse terms: assay, free alkali, moisture.
3. Reaction enthalpy, kinetics and decomposition onset. A 2026 study of potassium butyl xanthate models the main and side reactions and finds that water lowers selectivity (10). Its licence is CC BY-NC-ND, so its parameters are not used.
4. Source of solid sodium hydroxide, or a switch to the excess-alcohol route, which accepts molten hydroxide with 25 wt% water (1).
5. Reuse of the wet isopropanol, which forms an azeotrope with water. `isopropanol-1` has a dehydration section that could serve as a model.
6. Vent treatment for carbon disulfide, and its residual emission.
7. Property method. NRTL with a vapour–liquid–liquid flash for isopropanol, water and carbon disulfide, and the salts as solids, is an **ASSUMED** starting point. Binary data are not collected.

## Next deliverable

A block flow diagram and a batch balance for one kneader line, with the carbon disulfide return closed and the 4 h reaction and drying time setting the vessel count. Before that, agree the grade, the capacity and whether solid hydroxide may be bought in. Check the balance against comparison 1 of (2). No 3D work is proposed.

## Source register

**Numerical sources**

1. McCool, B.F. Goodrich, [US 2,678,939 A, Method of preparing alkali metal xanthates](https://patents.google.com/patent/US2678939A/en), 1954. Description and examples 1–8 read; the examples were checked on the page scan. Expired. Patent note below.
2. [US 12,054,452 B2, Method and system for preparing xanthate by slurry method](https://patents.google.com/patent/US12054452B2/en), 2024. Description, embodiments 1–8 and comparisons 1–2 read. In force according to its record; cited for facts only. Patent note below.
3. Rosenstein, American Cyanamid, [US 2,037,437 A, Xanthates](https://patents.google.com/patent/US2037437A/en), 1936. Description read. Expired. Patent note below.
4. Chia, Currah and Lusby, Canadian Industries, [US 3,864,374 A, Manufacture of alkali metal xanthates](https://patents.google.com/patent/US3864374A/en), 1975. Description and examples 1–3 read. Expired. Patent note below.
5. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, atomic masses of C, H, O, S and Na. [MIT licence](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt).
6. NOAA, [CAMEO Chemicals, Carbon disulfide](https://cameochemicals.noaa.gov/chemical/2813). Datasheet read in part. Only values it attributes to US EPA (1998) are used. US government work, not subject to copyright in the United States (17 U.S.C. 105).
7. US DOT, [49 CFR 172.101, Hazardous Materials Table](https://www.ecfr.gov/current/title-49/section-172.101), entries "Xanthates" and "Carbon disulfide", read 2026-12-28. US federal regulation, public domain.
8. Hirschkind et al., Great Western Electro-Chemical, [US 2,024,923 A, Process of making xanthates](https://patents.google.com/patent/US2024923A/en), 1935. Description read in part. Expired. Patent note below.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright, unless it carries a notice under 37 CFR 1.71(d). No such notice was found in the texts used. Facts are restated here in our own form.

**Qualitative sources (no numerical values used)**

9. Rosenstein, Shell Development, [US 2,011,302 A, Preparation of xanthates](https://patents.google.com/patent/US2011302A/en), 1935. Description read in part. Expired; same patent note.
10. Dolgachev et al., In Situ FTIR Spectroscopy as a Kinetic Study Tool for Potassium Butyl Xanthate Industrial Production, [ACS Omega 2026, 11 (44), 68198–68206](https://doi.org/10.1021/acsomega.6c02797). Read in part. CC BY-NC-ND 4.0.
11. [Xanthates, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a28_423) and [Flotation](https://doi.org/10.1002/14356007.b02_23.pub2). Scope pointers from #1710; not accessed for this brief. All rights reserved.
12. Library records at the time of writing: `coverage.yaml` and the process folders named above. Data under CC BY 4.0.
