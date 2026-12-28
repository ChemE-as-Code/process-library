# Sodium alginate from Laminaria hyperborea stipes

**Defined brief for [#709](https://github.com/ChemE-as-Code/process-library/issues/709)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): air-dried stipes of the brown seaweed *Laminaria hyperborea* are washed with acid, extracted with sodium carbonate, and the alginate is recovered through calcium alginate and alginic acid as dry sodium alginate powder. This is an unreviewed brief: maturity is unassessed and no process ID is reserved. Numbers in parentheses such as (1) point to the source register. Design values without a source are **ASSUMED** or left **OPEN**.

## Feed and product

| Item | Basis | Evidence |
| --- | --- | --- |
| Feed | Stipes of *L. hyperborea*, air-dried, delivered to the gate | **ASSUMED** choice. The species is commercially harvested for alginate, in Norway with purpose-built trawlers (1). Its stipes are rich in guluronic acid (2), which gives strong gels (3) |
| Feed moisture | 35% of the air-dried mass | About 35% (1) |
| Alginate in feed | 27.5% of dry matter, counted as alginic acid | **ASSUMED** midpoint of the 25–30% reported for Norwegian stipes over the seasons (2). Fronds range wider, 17–33% (2), and are left out |
| Product | Sodium alginate powder, food grade (INS 401), high in guluronic acid | **ASSUMED** grade. Food limits from (4): assay 90.8–106.0% on dried basis, at most 2% water-insoluble matter on dried basis, at most 15% loss on drying |
| Product moisture | 10% | Usual dryer end point (1), inside the limit of (4) |
| Viscosity grade | **OPEN** | Set by extraction temperature and time, by residual calcium (1) and by the choice of seaweed (3) |
| Functional unit | 1,000 kg of sodium alginate, dry basis, which is 1,111 kg as sold | Calculated |

Wet landed weight is not used as the basis: no moisture for freshly cut stipes was sourced (**OPEN**). A yield from another source is comparable only if it states the species, the plant part, the moisture and whether alginate is counted as acid or as sodium salt. The sodium salt weighs 1.125 times the acid.

## Route

The selected route is the **calcium alginate process** (1, 3). Conditions are those reported in (1) unless marked otherwise.

1. **Rehydrate and mill** to pieces of about 5–10 mm.
2. **Acid wash** with 0.1 M hydrochloric or sulfuric acid for 30 minutes. This exchanges calcium for hydrogen and removes acid-soluble phenolics, which would colour the product and lower its viscosity. Hydrochloric acid is **ASSUMED**, so that no calcium sulfate forms. A formaldehyde wash against colour is optional and left out (**ASSUMED**).
3. **Alkaline extraction** with about 1.5% sodium carbonate at 50–95 °C for 1–2 h. After an acid wash, 2 h at 50 °C is generally enough.
4. **Residue separation.** Dilute the thick extract with 4–6 volumes of water, float off most of the residue with air and flocculant, then filter on a perlite precoat drum. Food grade needs the filtration.
5. **Precipitation** of fibrous calcium alginate by feeding the extract into calcium chloride solution of about 10%. Separate on a screen and wash. Hypochlorite bleaching, if needed, fits here.
6. **Conversion to alginic acid** in three countercurrent stages with 0.5 M hydrochloric acid, followed by a water wash and a screw press to at least 25% solids.
7. **Neutralisation** of the pressed fibre with solid sodium carbonate to a paste, then pelletising, drying to about 10% moisture and milling.

**Rejected alternative: direct precipitation as alginic acid.** It saves the calcium step, but the acid forms a gel of only 1–2% solids that cannot be filtered. Dewatering is hard, alginic acid losses are generally higher, and the wet gel usually needs an alcohol for the last conversion, with solvent recovery (1, 3). It stays a comparison case, because it avoids the calcium chloride demand below.

Potassium, ammonium and calcium alginates and the propylene glycol ester branch off from the same intermediates (3) and are outside the first model.

## Battery limits

| Inside | Outside |
| --- | --- |
| Feed store at the gate, rehydration and milling | Harvesting, landing, air drying and transport of the seaweed |
| Acid wash, extraction, dilution, flotation, precoat filtration | Manufacture of acid, soda ash, calcium chloride, flocculant and perlite |
| Calcium precipitation, washing, acid conversion, pressing | Fronds, and recovery of mannitol, laminaran or iodine |
| Neutralisation, pelletising, drying, milling, dust collection | Blending to a customer's viscosity, formulation, packing and use |
| Water treatment and collection of residue and effluents to the gate | Treatment, discharge or use of residue and effluents past the gate |

The split is **ASSUMED**. Capacity, site and operating hours are **OPEN**.

## Balance per tonne of dry sodium alginate

This is our own stoichiometric calculation, not plant data. Per uronate unit, alginic acid (HAlg) is C6H8O6, 176.124 kg/kmol, and sodium alginate (NaAlg) is C6H7NaO6, 198.106 kg/kmol. One tonne of product is 5.0478 kmol of units, or 889.0 kg as alginic acid.

**ASSUMED** for the balance:

- 80% of the alginate in the feed reaches the product. The rest leaves with the residue as alginic acid.
- All alginate in the feed is the calcium salt. The source says mainly calcium, with some magnesium, potassium and sodium (1).
- Reagents are used exactly at stoichiometry, conversions are complete, and the product is pure.

| Step | Reaction | Units converted, kmol |
| --- | --- | ---: |
| Acid wash | Ca(Alg)2 + 2 HCl → 2 HAlg + CaCl2 | 6.3098 |
| Extraction | 2 HAlg + Na2CO3 → 2 NaAlg + CO2 + H2O | 5.0478 |
| Precipitation | 2 NaAlg + CaCl2 → Ca(Alg)2 + 2 NaCl | 5.0478 |
| Conversion | Ca(Alg)2 + 2 HCl → 2 HAlg + CaCl2 | 5.0478 |
| Neutralisation | 2 HAlg + Na2CO3 → 2 NaAlg + CO2 + H2O | 5.0478 |

The feed must hold 1,111.3 kg of alginate counted as acid. That is 4,041.1 kg of dry stipes, or **6,217 kg air-dried** with 2,176 kg of moisture.

| Component, water-free feed | In, kg | Out, kg |
| --- | ---: | ---: |
| Calcium alginate in the stipes | 1,231.4 | 0.0 |
| Other dry matter of the stipes | 2,809.7 | 2,809.7 |
| HCl, acid wash | 230.0 | 0.0 |
| HCl, conversion | 184.0 | 0.0 |
| Na2CO3, extraction | 267.5 | 0.0 |
| Na2CO3, neutralisation | 267.5 | 0.0 |
| CaCl2, precipitation | 280.1 | 0.0 |
| Sodium alginate, dry | 0.0 | 1,000.0 |
| Alginic acid lost with the residue | 0.0 | 222.3 |
| CaCl2 in the acid wash liquor and spent acid | 0.0 | 630.2 |
| NaCl in the precipitation liquor | 0.0 | 295.0 |
| CO2 | 0.0 | 222.1 |
| Water formed | 0.0 | 90.9 |
| **Total** | **5,270.2** | **5,270.2** |

**Mass residual (in − out): 0.0 kg**, from unrounded values. It checks the stoichiometry only.

**Residual biomass.** At most 3,032 kg of dry matter per tonne leaves the process: the other dry matter plus the lost alginic acid. Salts and soluble organics go to the wash liquors, and the rest leaves as wet cellulosic residue with spent perlite. That split is **OPEN**, so the solid residue is smaller than this figure.

**Plausibility.** The balance gives 161 kg of sodium alginate per tonne of air-dried stipes. For other air-dried brown seaweeds, (1) expects 120 to 240 kg. Varying the content over 25–30% and the recovery over 70–90% (**ASSUMED**) gives 128 to 197 kg, or 7.8 to 5.1 t of air-dried stipes per tonne.

### Reagents above stoichiometry

The table gives a floor. The reported practice needs much more in two places:

- **Sodium carbonate for extraction.** The extract holds about 1% alginate (2), which is roughly 100 t of liquor per tonne of product. Made up at 1.5% (1), it would carry about 1,500 kg of sodium carbonate, against 268 kg by stoichiometry.
- **Calcium chloride.** Pilot trials with *Macrocystis pyrifera* found 2.2 kg per kg of alginate best for screening the precipitate (5). That is about 2,200 kg per tonne, against 280 kg. Carbonate left in the extract would also consume calcium, so the two excesses are linked.

For the neutralisation, a pilot study found 0.25 kg of sodium carbonate per kg of alginate in the dry seaweed (6), close to the 0.27 kg per kg of product calculated here. The two bases differ, so this is only a rough agreement.

### Water and heat

| Item, per tonne of dry product | Estimate | Basis |
| --- | ---: | --- |
| Extract before dilution | 100 t | About 1% alginate (2) |
| Dilution water | 500 t | 5 volumes, **ASSUMED** inside the 4–6 of (1, 2) |
| Extract to flotation and filtration | 600 t | Sum. The 0.17% alginate is slightly below the 0.2–0.3% of (2) |
| Total water demand, reported | 1,000–1,500 m³ | Industry range (1), dated 1987 |
| Water in the pressed alginic acid | 2.67 t | 25% solids (1) |
| Water evaporated in the dryer | 2.60 t | Pressed water, plus 45 kg formed in neutralisation, less 111 kg kept in the product |
| Drying duty | 6.2 GJ | Latent heat only at 2.4 MJ/kg, **ASSUMED**; dryer losses and air heating excluded |
| Heating the extract | 17 GJ | 100 t by 40 K at 4.18 kJ/(kg K), **ASSUMED**, without heat recovery |

Water handling dominates the plant. The process water passes through and leaves as effluent, so it is not in the mass table. The difference between the 600 t and the reported range would be washing, acid make-up and utilities (**ASSUMED**). Extraction may need more heat than drying, so heat recovery from the extract belongs in the first flowsheet.

## Overlap with the library

`coverage.yaml` and `lci/open/coverage/candidates.yaml` have no alginate or seaweed entry, and no process in the library extracts a seaweed hydrocolloid. Hydrochloric acid can come from `hydrogen-chloride-1`, soda ash from `soda-ash-1` or `soda-ash-trona-1`, and bleach from `sodium-hypochlorite-1`. Calcium chloride has the Tier-0 activity `calcium-chloride-limestone-hydrochloric-acid` in `lci/open/chemicals-feeds-c1.yaml` and a [discovery brief](741-calcium-chloride.md). A dataset for harvested, air-dried seaweed is missing.

## OPEN items

- **Extraction yield.** The 80% is a placeholder. A measured recovery for *L. hyperborea* stipes, with the loss split between residue, screens and wash liquors, is the first number to find.
- **Acid and alkali consumption.** Actual excess of acid, sodium carbonate and calcium chloride, and the acid used by other minerals in the stipes.
- **Residue disposal or use.** Amount, moisture and composition of the residue, flocculant and perlite demand, and whether spent perlite rules out a use as feed or fertiliser.
- **Water recycle.** How much filtrate, wash water and spent acid can be reused before calcium or colour builds up. Calcium and magnesium in the supply water also interfere (1). The effluent carries at least 925 kg of dissolved chloride salts per tonne, plus the excess reagents and soluble organics.
- **Viscosity grade.** Target viscosity and its method, the residual calcium, and the matching extraction conditions.
- **Plant data.** No open mass or energy balance of an operating plant was found. (3) notes that producers keep reagent amounts, times and temperatures confidential.
- **Safety and environment.** Not assessed. Start with carbon dioxide release on neutralisation, hypochlorite meeting acid (chlorine), combustible alginate dust, and formaldehyde if that wash is used.

## Next deliverable

Find a measured recovery for the chosen stipes. Then draw a block flow diagram with the water, calcium and chloride loops, and close a component balance on alginate, sodium, calcium, chloride and water with the reported excesses. The four pilot-plant papers on *Macrocystis* (two of them are 5 and 6) are the best lead for operating data.

## Source register

Only facts and figures are used, in our own words. No text, table or figure is reproduced.

| No. | Source | Used for | Licence status |
| --- | --- | --- | --- |
| 1 | McHugh, [Production, properties and uses of alginates](https://www.fao.org/4/x5822e/x5822e04.htm), chapter 2 of *Production and utilization of products from commercial seaweeds*, FAO Fisheries Technical Paper 288, 1987 | Route, conditions, feed moisture, yields of other species, water demand | © FAO 1987, all rights reserved. Read online |
| 2 | FAO, [Training manual on *Gracilaria* culture and seaweed processing in China](https://www.fao.org/4/AB730E/AB730E04.htm), chapter III, section on algin | Alginic acid content of stipes and fronds, guluronic acid content, extract concentrations | FAO publication; licence terms not checked, treated as all rights reserved. Read online |
| 3 | McHugh, [A guide to the seaweed industry](https://www.fao.org/4/y4765e/y4765e08.htm), chapter 5, FAO Fisheries Technical Paper 441, 2003 | Industrial route, comparison of the two precipitation routes, gel strength | © FAO 2003; reproduction for non-commercial purposes only. Read online |
| 4 | JECFA, [Sodium alginate](https://www.fao.org/4/W6355E/w6355e0x.htm), specification of the 49th meeting, 1997 | Product specification | FAO publication; licence terms not checked, treated as all rights reserved. Read online; later revisions not checked |
| 5 | McHugh et al., Pilot plant scale extraction of alginates from *Macrocystis pyrifera*, part 3, *J. Appl. Phycol.* 13 (2001) 471–479, [doi:10.1023/A:1012532706235](https://doi.org/10.1023/A:1012532706235) | Calcium chloride ratio | All rights reserved. Only the [abstract in the IPN repository](https://www.repositoriodigital.ipn.mx/bitstream/123456789/13106/1/McHugh_Dennis_J._2001_Journal_of_Applied_Phycology_825.pdf) was read |
| 6 | Hernández-Carmona et al., the same series, part 4, *J. Appl. Phycol.* 14 (2002) 445–451, [doi:10.1023/A:1022372807813](https://doi.org/10.1023/A:1022372807813) | Sodium carbonate ratio in neutralisation | All rights reserved. Only the [abstract in the IPN repository](https://www.repositoriodigital.ipn.mx/bitstream/123456789/13270/1/Hernandez_Carmona_Gustavo_2002_Journal_of_Applied_Phycology_607.pdf) was read |

**Scope pointers, no value taken and not read for this brief:** the [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2) and [Polysaccharides, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a21_a25.pub2), both all rights reserved and listed in #709.
