# Hollow-fibre membranes: polyethersulfone ultrafiltration fibre

[Issue #1349](https://github.com/ChemE-as-Code/process-library/issues/1349) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a polyethersulfone (PES) ultrafiltration fibre for drinking water, 0.8 mm inside and 1.3 mm
outside, spun from N-methyl-2-pyrrolidone (NMP) into water.** One square metre of membrane holds about **0.10 kg of
polymer** but takes about **0.32 kg of NMP** and, on the best line data we found, **47 kg of coagulation and rinse
water**.

**Solvent recovery decides the design.** All that NMP leaves in the water at only about 0.7%. Boiling off the water would
take roughly 107 MJ/m², so plain distillation makes sense only after the water use has been cut several-fold. We found no
recovery figure from a hollow-fibre plant.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Percentages are by mass unless stated.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Use | Ultrafiltration of surface water, flow from inside to outside | [1, para. 44]; [2, p. 6] |
| Inner / outer diameter | 0.8 / 1.3 mm | Patent fibre [1, para. 42]. A commercial PES fibre has the same size [2, p. 6] |
| Composition, dry | 90% PES, 5% polyvinylpyrrolidone (PVP), 5% sulfonated PES | [1, para. 43] |
| Porosity | 77.5% | Midpoint (**ASSUMED**) of 75–80% for PES fibres [3, Table 3, p. 8]. **OPEN** for this fibre |
| Water permeability | 300 L/(m² h) at 1 kgf/cm², or 306 L/(m² h bar) (*calculated*) | [1, para. 42] |
| Virus removal | 99.99% of MS2 | [1, para. 44] |

**A US EPA verification supports the product.** It tested a Hydranautics PES module with 10,000 fibres of this size and a
nominal cut-off of 150,000–180,000 Da [2, pp. VS-ii and 6]. During the two virus tests the fibre gave 360 and
400 L/(m² h bar) and removed 3.4–4.7 log of MS2 [2, p. VS-iv]. The patent comes from the same company group, but we found
no statement that the commercial fibre uses the patent recipe.

### Functional unit and conversion

**The functional unit is 1 m² of inner membrane surface, as finished dry fibre at the spinning-plant gate.** Good fibre
only; scrap is extra. Everything here is *calculated*:

| Quantity per m² | Arithmetic | Result |
| --- | --- | ---: |
| Fibre length | 1 / (π × 0.0008 m) | 397.9 m |
| Wall volume | (1.3² − 0.8²) / (4 × 0.8) = 0.3281 mm | 328.1 cm³ |
| Lumen volume | 0.8 / 4 = 0.200 mm | 200.0 cm³ |
| **Dry polymer** | 328.1 × (1 − 0.775) × 1.37 g/cm³ | **101.1 g** |

So **1 kg of polymer in the fibre is 9.89 m²**, and 1 m of fibre holds 0.254 g. The density is that of PES
[3, Table 2, p. 7], used for all three polymers (**ASSUMED**). At 75% and 80% porosity the mass is 112.4 and 89.9 g.

**Check the area basis when comparing fibres.** The outer surface is 1.3 / 0.8 = 1.625 times the inner one. The patent's
25 m² per 10,000 fibres of 1 m [1, para. 44] is the inner surface: 10,000 × π × 0.0008 × 1 = 25.1 m².

## Routes and demonstrated scale

In non-solvent induced phase separation (**NIPS**), water draws the solvent out of the polymer solution, or dope. In
thermally induced phase separation (**TIPS**), a hot solution separates as it cools and the solvent is extracted later.

| | NIPS, PES in NMP | TIPS, PVDF in a poor solvent |
| --- | --- | --- |
| Dope | 20% PES, 62% NMP, mixed and spun at 50 °C [1, para. 42] | 40% polyvinylidene fluoride (PVDF) in cyclohexanone, dissolved at 160 °C [4, Table 1, example 3] |
| Forming | Into water at 85 °C [1, para. 42] | Spinneret at 130 °C into 80% cyclohexanone at 20 °C [4, Table 1, example 3] |
| Solvent removal | Water washing [1, paras. 38 and 42] | Extraction solvent or drying [4, para. 39] |
| Porosity | 75–80% [3, Table 3, p. 8] | 60–70% [3, Table 3, p. 8] |
| Permeability | 300 L/(m² h) at 1 kgf/cm² [1, para. 42] | 1,210 L/(m² h) at 1 bar [4, Table 1, example 3] |
| Commercial use | PES/PVP fibre modules are sold by Pentair [5]. PES module verified by the US EPA [2] | A PVDF module is sold as TIPS by Hydranautics [6] |
| Named plant output | **OPEN** for PES | **OPEN** |

The porosity and PES–PVDF comparisons in [3] come from a PES supplier. They need an independent check.

**Nearest plant scale.** Bangmo in China reports 10 lines and more than 3.5 million m² of hollow-fibre ultrafiltration
membrane a year [7, PDF p. 3]. It makes PVC and PVDF fibre and calls its PVDF fibre NIPS [7, PDF p. 3]. The split is not
given, so this shows the scale of the industry, not of our route.

**Why NIPS with PES:**

- **It has the best evidence.** One patent example gives the recipe, spinning conditions, geometry and a one-month trial,
  and an independent test covers a commercial fibre of the same size.
- **It needs one washing liquid.** NMP, PVP and glycerol all leave in water. This TIPS example works with 80%
  cyclohexanone in the bath and may need a separate extraction solvent.
- **It suits virus removal.** The pores are 0.02 µm or smaller, against 0.015–0.2 µm for PVDF [3, Table 3, p. 8].

**TIPS does not clearly save solvent.** In our geometry, a PVDF fibre at 65% porosity (midpoint, **ASSUMED**) and
1.79 g/cm³ [3, Table 2, p. 7] weighs 328.1 × 0.35 × 1.79 = 206 g/m². At 40% polymer it needs 308 g/m² of solvent, against
284 g/m² of NMP in our dope before scrap (*calculated*). TIPS should be reconsidered if strength matters more than pore
size, or if a plant shows good diluent recovery.

## Boundary and process steps

**In:** purchased PES, sulfonated PES, PVP, NMP, glycerol, water, electricity and heat.
**Out:** dry fibre, fibre scrap, wastewater, water vapour and exhaust air.

**Outside, as separate steps:**

1. **Module assembly:** bundling, potting in resin, cutting, housing and module testing.
2. **Membrane use:** filtration, backwashing, cleaning and disposal.
3. Polymer and solvent production, and the wastewater treatment plant.

| Step | What happens | Condition |
| --- | --- | --- |
| Dope preparation | 20% PES, 7% PVP, 10% glycerol, 1% sulfonated PES and 62% NMP are stirred | 50 °C, 6 h [1, para. 42] |
| Degassing, filtration | Gas and gels are removed | 19 h and two filtrations on a cellulose triacetate line [8, Table 4]; **OPEN** for PES |
| Spinning | Dope leaves a ring nozzle, 1.7 mm outside and 0.5 mm inside. Bore fluid of 10% NMP, 5% PVP and 85% water flows inside | Dope 50 °C, bore fluid 40 °C, take-up 20 m/min [1, para. 42] |
| Air gap | Fibre crosses 10 cm of moist air | 50 °C, 90% relative humidity [1, para. 42] |
| Coagulation | Water turns the dope into a porous solid | 85 °C [1, para. 42] |
| Washing | At least three washes are typical | [1, para. 38]. Time and temperature **OPEN** |
| Post-treatment | Fibre takes up 10% glycerol in water | [1, para. 42]. Time **OPEN** |
| Optional wet heat | Helps the fibre keep its permeability after drying | 130 ± 5 °C, 60–120 min [1, para. 39]. Not in the example |
| Drying | Water evaporates, glycerol stays | 120 °C, 1 h [1, para. 42] |

**Output per fibre line** is 20 × 60 × π × 0.0008 = 3.02 m²/h, or 24,100 m²/a over 8,000 h (**ASSUMED**). A plant for
1 million m²/a of good fibre would run about 44 fibres at once with 5% scrap (*calculated*).

## Material balance

Per m² of good fibre. The recipe is the patent's; the water flows come from a different, industrial NIPS line.

### Choices behind the numbers

| Item | Value | Basis |
| --- | --- | --- |
| Polymer in the fibre | 95% PES plus sulfonated PES, 5% PVP | [1, para. 43]. PES and sulfonated PES stay in the dope ratio, 20:1 (**ASSUMED**), and none is lost |
| Dope | 101.1 × 0.95 / 0.21 = 457.6 g | *Calculated* |
| Bore fluid | Lumen volume, 200 cm³ at 1.01 g/cm³ = 202 g | **ASSUMED**. The industrial line fits: 97.0 kg for 415 m² [8, Table 12] is 0.234 kg/m², and its lumen holds 0.233 L/m² |
| Coagulation water | 25.1 kg per m² spun | 10,418 kg for 415 m² [8, Table 12] |
| Rinse water | 19.7 kg per m² spun | 8,179 kg for 415 m² [8, Table 12] |
| Glycerol left in the fibre | 25.9 g | Pores (254 cm³) full of 10% solution at 1.02 g/cm³, lumen drained, no glycerol lost on drying (**ASSUMED**) |
| Glycerol bath feed | 5 × what the fibre carries out | Ratio from [8, Table 7]. The rest is purged |
| Scrap | 5% of the fibre spun, as dry fibre | **ASSUMED**. Spinning scrap is **OPEN** |
| NMP outlet | All to water | **ASSUMED**, an upper limit. Residue in the fibre and loss to air are **OPEN** |

The industrial line spins cellulose triacetate from 78% NMP into a 0.93 / 1.67 mm fibre [8, Table 1]. Its data combine a
week of plant measurements with a model [8, p. 2 and Section 1.5]. Moving its water use to PES is **ASSUMED**.

### Whole process

Flows are divided by 0.95 to cover the scrap.

| g per m² | In | Good fibre | Scrap | Wastewater | Vapour |
| --- | ---: | ---: | ---: | ---: | ---: |
| PES | 96.3 | 91.5 | 4.8 | – | – |
| Sulfonated PES | 4.8 | 4.6 | 0.2 | – | – |
| PVP, pore former: 33.7 dope + 10.6 bore | 44.3 | 5.1 | 0.3 | 39.0 | – |
| NMP, solvent: 298.6 dope + 21.3 bore | 319.9 | – | – | 319.9 | – |
| Glycerol: 48.2 dope + 136.5 bath | 184.7 | 25.9 | 1.4 | 157.4 | – |
| Water: 180.7 bore + 47,157.9 baths + 1,228.7 glycerol bath | 48,567.3 | – | – | 48,321.6 | 245.7 |
| **Total** | **49,217.3** | **127.1** | **6.7** | **48,837.8** | **245.7** |

Totals come from unrounded values, so rows can differ by 0.1 g. **The residual is zero, by construction:** wastewater is
found by difference. Only about 12% of the PVP stays in the fibre.

### Checks

- **Porosity: consistent.** If the wall kept the volume of the dope, at 1.1 g/cm³ (**ASSUMED**), porosity would be
  1 − 1.1 × 0.21 / (0.95 × 1.37) = 82%. The 75–80% range therefore implies modest shrinkage.
- **NMP: right order.** The industrial line uses 181.1 / 415 = 0.44 kg per m² spun [8, Table 12]. Ours is 0.30 kg, with a
  thinner wall and less NMP in the dope.

### Sensitivity

The results are *calculated*; the changed input has the basis shown.

| Case | Basis of the case | PES types, g/m² | NMP, g/m² | NMP in coagulation and rinse water |
| --- | --- | ---: | ---: | ---: |
| **Reference** | As above | **101** | **320** | **0.67%** |
| Porosity 75% | Low end of [3, Table 3, p. 8] | 112 | 353 | 0.74% |
| Porosity 80% | High end of [3, Table 3, p. 8] | 90 | 287 | 0.60% |
| No scrap | **ASSUMED**, ideal limit | 96 | 304 | 0.67% |
| 20% scrap | **ASSUMED**, high case | 120 | 380 | 0.67% |
| 10 kg water per m² spun | **ASSUMED**, strong water saving | 101 | 320 | 2.9% |
| 300 kg water per m² spun | Assumption of the polysulfone study [9, pp. 6–7] | 101 | 320 | 0.10% |

**Cutting for modules wastes more than spinning does here.** The industrial line loses 78 of 415 m², or 19%, when bundles
are cut [8, Table 12]. That belongs to module assembly, but it raises the fibre needed per m² of module.

## Solvent in the wash water

**About 320 g of NMP per m² leaves in 47.7 kg of coagulation and rinse effluent**, or 3.2 kg per kg of polymer in the
fibre. The effluent also holds PVP and glycerol. The industrial line gives a similar picture: 177.0 of its 181.1 kg of NMP
(98%) leaves in the coagulation and rinse water [8, Table 12], at about 0.95% (*calculated*).

**Recovery in fibre plants is OPEN.** A life cycle study of polysulfone fibres says industrial practice points to recycling
under certain conditions, but gives no plant or rate [9, pp. 22–23]. In a polymer-resin plant study, two-step distillation
recovered 95% of the NMP at 99.97% purity [10, abstract]. We use that only as the top of an **ASSUMED** range:

| NMP recovered (**ASSUMED**) | Fresh NMP, g/m² | NMP to treatment, g/m² |
| ---: | ---: | ---: |
| 0% (reference) | 320 | 320 |
| 50% | 160 | 160 |
| 80% | 64 | 64 |
| 95% | 16 | 16 |

**The heat depends almost only on dilution.** Water boils well below NMP, so distillation must evaporate it. The table
counts only its latent heat at 100 °C, 2,675.5 − 419.1 = 2,256 kJ/kg or 2.26 MJ/kg [14], with no reflux and no heat reuse
(**ASSUMED**). The feeds of 3%, 5% and 10% are **ASSUMED** test points:

| NMP in the feed | Water per kg of NMP | Heat, MJ per kg of NMP (*calculated*) |
| ---: | ---: | ---: |
| 0.67% (reference) | 148 kg | 334 |
| 3% | 32 kg | 73 |
| 5% | 19 kg | 43 |
| 10% | 9 kg | 20 |

At the reference strength this is 107 MJ/m², or 30 kWh/m². That is about nine times the 3.35 kWh/m² of electricity reported
for making a whole module [11, Table 5, p. 18]. The life cycle study agrees in direction: recycling lowered its climate
result only below about 36 L of water per m² [9, p. 23]. **So test counter-current washing and pre-concentration before
adding a distillation column.** Vapour recompression would lower the heat; its effect is not assessed. PVP and glycerol
would collect with the NMP and need their own outlet.

## Energy, water and wastewater

**Energy per m² of PES fibre is OPEN.** The nearest data are modelled for the cellulose triacetate line
[8, Table 13], divided here by the 415 m² spun:

| Use on the cellulose triacetate line | kWh per m² spun (*calculated*) |
| --- | ---: |
| Heating dope solvent, bore fluid, baths and glycerol | 1.22 |
| Heating and air conditioning, gas | 0.68 |
| Lighting, heating and air conditioning, electricity | 0.76 |
| Stirring and pumping | 0.26 |
| Cooling and degassing | 0.18 |

- **Our bath would need more heat.** The line coagulates at 35 °C [8, Table 5]; the patent uses 85 °C. Heating 25.1 kg from
  10 °C (**ASSUMED**) takes 25.1 × 4.18 × 75 / 3,600 = **2.2 kWh per m² spun**, without heat recovery. The 4.18 kJ/(kg K)
  is the heat capacity of liquid water at 25 °C and 1 atm [14]. The mean from 10 to 85 °C, (356.05 − 42.12) / 75 = 4.19 [14], gives
  the same 2.2 kWh.
- **Drying is small.** Heating 0.246 kg of water from 20 °C (**ASSUMED**) and evaporating it at 100 °C takes
  0.246 × (2,675.5 − 84.0) / 3,600 = 0.18 kWh/m² (*calculated*, enthalpies from [14]). Dryer losses are
  **OPEN**.
- **The published electricity totals cannot be compared directly.** The 3.35 kWh/m² in [11] covers the module as well, and we
  could not rebuild it from [8].

**Wash water demand varies widely.** The industrial line gives 44.8 kg per m² spun. The polysulfone study assumes 300 kg/m²
[9, pp. 6–7]. A module inventory reports 144 kg/m², including module testing [11, Table 5, p. 18]. The PES figure
is **OPEN**.

**Wastewater needs biological treatment or better.** Without recovery, the load is about 0.89 kg of chemical oxygen demand
(COD) per m², or roughly 18 g per litre over the 48.8 kg of wastewater, taken as 1 kg/L (**ASSUMED**). The oxygen factors
are *calculated* for full oxidation to CO₂ and water, with nitrogen left as ammonia. PVP is counted per repeat unit:

- NMP: C₅H₉NO + 6 O₂ → 5 CO₂ + 3 H₂O + NH₃
- PVP: C₆H₉NO + 7 O₂ → 6 CO₂ + 3 H₂O + NH₃
- Glycerol: C₃H₈O₃ + 3.5 O₂ → 3 CO₂ + 4 H₂O

| Substance | Oxygen factor, g O₂ per g | In wastewater, g/m² | COD, g/m² |
| --- | --- | ---: | ---: |
| NMP | 6 × 31.998 / 99.13 = 1.94 | 319.9 | 619.5 |
| PVP | 7 × 31.998 / 111.14 = 2.02 | 39.0 | 78.6 |
| Glycerol | 3.5 × 31.998 / 92.09 = 1.22 | 157.4 | 191.4 |
| **Total** | | | **889.5** |

COD uses unrounded factors. Nitrogen is 319.9 × 14.007 / 99.13 + 39.0 × 14.007 / 111.14 = 50 g/m² (*calculated*).

PVP may degrade slowly; that and the treatment performance are **OPEN**. A survey cited in [12, p. 2] found that up to 69%
of membrane makers' wastewater went untreated. We could not open the survey itself.

## Library interfaces

This brief changes none of these files.

| Entry | Link |
| --- | --- |
| [Organic vapour membranes, #1081](1081-organic-vapor-membranes.md) | Uses a composite membrane to recover propylene. No overlap |
| [On-site nitrogen, #1646](1646-on-site-nitrogen-generation.md) | Uses hollow fibres to separate air. Those need a dense gas-separating skin, so this fibre does not supply it |
| [`n-methyl-2-pyrrolidone-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/n-methyl-2-pyrrolidone-1) | Supplies NMP. It makes NMP from gamma-butyrolactone and does not cover recovery from water |
| [Aromatic polysulfones, #1680](1680-aromatic-polysulfones.md) | Proposes polysulfone and lists PES as a variant. PES and sulfonated PES are **supply gaps** |
| [Polyvinylpyrrolidone, #1681](1681-polyvinylpyrrolidone.md) | Possible PVP supply. The patent gives no PVP grade |
| `glycerol-1` | Supplies glycerol |

Dry fibre is the only product. Recovered NMP would be an internal recycle, not a co-product.

## Hazards

- **NMP can harm the unborn child.** In the EU, mixtures with 0.3% or more are classified as toxic for reproduction,
  category 1B. Use at that level requires worker exposure below 14.4 mg/m³ by inhalation and 4.8 mg/kg per day through the
  skin [13, recital 3 and Annex]. Our untreated effluent, at 0.67%, is above 0.3%.
- **Hot open baths** at 85 °C can release steam and NMP vapour. Amounts and extraction air flow are **OPEN**.
- **Drying at 120 °C** can release NMP left in the fibre. The residue also matters for drinking-water approval. Both are
  **OPEN**.
- **PES and PVP powders** may form explosive dust clouds. **Not assessed.**

## Data needed before opening a folder

1. Coagulation and wash water per m² on a PES line, with the number of stages and counter-current flow.
2. Whether PES fibre plants recover NMP, at what strength, rate and heat use.
3. Measured porosity, or grams per metre, of the reference fibre.
4. Dope and bore flow rates, and scrap from start-up, breaks and quality control.
5. NMP and glycerol left in the dry fibre, and NMP lost to air.
6. Metered electricity and heat for spinning, separate from module assembly.
7. Output of a named PES fibre plant.
8. A supply route for PES and sulfonated PES, or an equally good recipe without sulfonated PES. The patent's version
   without it reached 600 L/(m² h) at 1 kgf/cm², but fouled and removed only 98% of MS2 [1, paras. 46–47].

**Priority: keep P3.** The product is commercial, its recipe is public and the balance closes. But water use and solvent
recovery decide the result, and both rest on another polymer's line or on assumptions. The main polymer has no process in
the library yet. Raise the priority once items 1 and 2 have plant data.

## Source register

Read on 31 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Nitto Denko, [EP 1 080 777 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP1080777NWA1/document.xml), Ultrafiltration membrane and method for producing the same, 7 March 2001. Example 1, unless stated. Legal status not checked | Recipe, conditions, fibre | Patent text, facts only |
| 2 | NSF International for US EPA, [Verification report on the Hydranautics HYDRAcap system](https://archive.epa.gov/research/nrmrl/archive-etv/web/pdf/nsf0004epadw395.pdf), 00/04/EPADW395, September 2000 | Commercial fibre and its performance | US EPA programme report, facts only |
| 3 | BASF, [Ultrason: High-Performance Thermoplastics for Membranes](https://download.basf.com/p1/8a8082587fd4b608017fd64812563ab8/en/Ultrason%253Csup%253E%25C2%25AE%253Csup%253E_High-Performance_Thermoplastics_for_Membranes). Supplier brochure | Porosity, density, route comparison | Company copyright, facts only |
| 4 | Toray, [EP 1 435 261 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP1435261NWB1/document.xml), hollow-fibre PVDF membrane and its production | TIPS example | Patent text, facts only |
| 5 | Pentair, [X-Flow XF75](https://xflow.pentair.com/en/products/xf75) | Commercial PES/PVP fibre | Company copyright, facts only |
| 6 | Hydranautics, [HYDRAcap MAX 60 data sheet](https://www.carbotecnia.info/PDF/osmosis/UF-membrana-ultrafiltracion-HYDRAcap-MAX-60.pdf), distributor copy | Commercial TIPS fibre | Company copyright, facts only |
| 7 | Bangmo, [company brochure](https://www.aquaenergyexpo.com/storage/images/companies/pdfs/20230708062412_301a364cce416a16883bed34013403fb.pdf), trade-fair copy | Plant scale | Company copyright, facts only |
| 8 | Prézélus et al., [Data in Brief 33, 106363](https://doi.org/10.1016/j.dib.2020.106363), 2020, read through [HAL](https://hal.inrae.fr/hal-03109807v2/document) | Industrial NIPS line: water, NMP, energy, cutting loss | CC BY 4.0 |
| 9 | Aigaje-Espinosa, Carbrello and Shi, [Life Cycle Sustainability Assessment of Fossil- and Bio-Based Membrane Manufacturing](https://arxiv.org/pdf/2611.04117). Preprint, not peer reviewed as far as we know | Water demand, solvent recycling | Licence not checked, facts only |
| 10 | Pastore, [Sustainable P2 design for batch-based specialty chemical manufacture](https://rdw.rowan.edu/etd/578), MSc thesis, Rowan University, 2016. Abstract only | NMP recovery in a resin plant | Facts only |
| 11 | Prézélus et al., [J. Cleaner Production 337, 130476](https://doi.org/10.1016/j.jclepro.2022.130476), 2022, read as the [accepted manuscript](https://hal.inrae.fr/hal-03652805/document), with its page numbers | Module electricity and water | Publisher copyright, facts only. Its ecoinvent-based data were not used |
| 12 | Hackett et al., [Separation and Purification Technology 332, 125752](https://par.nsf.gov/servlets/purl/10517909), 2024 | Untreated wastewater | CC BY-NC-ND 4.0, facts only |
| 13 | [Regulation (EU) 2018/588](https://www.legislation.gov.uk/eur/2018/588) | NMP limits | EU law, reuse under Decision 2011/833/EU |
| 14 | NIST Chemistry WebBook, SRD 69, [Thermophysical properties of water](https://webbook.nist.gov/cgi/fluid.cgi?Action=Data&Wide=on&ID=C7732185&Type=IsoBar&Digits=5&P=1.01325&THigh=105&TLow=10&TInc=5&RefState=DEF&TUnit=C&PUnit=bar&DUnit=kg%2Fm3&HUnit=kJ%2Fkg), isobar at 1.01325 bar | Heat capacity and enthalpies of water | NIST reference data, facts only |

**Could not be read, no values used:**

- Razali et al., [Green Chemistry 17, 5196](https://doi.org/10.1039/C5GC01937K), 2015, the wastewater survey behind [12]. The
  publisher's site refused our request.
- Yadav et al., [life cycle assessment of hollow-fibre membranes](https://pub.epsilon.slu.se/22742/), 2021. The repository
  refused the file.
- Google Patents refused our requests, so we read patents at the European Patent Office.
- *Membranes, Hollow-Fiber*, [Kirk-Othmer Encyclopedia](https://doi.org/10.1002/0471238961), was not read and is a discovery
  pointer only.
