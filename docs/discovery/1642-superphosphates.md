# Superphosphates (single, triple, double, partially acidulated) · defined brief for #1642

**Recommend run-of-pile single superphosphate (SSP): ground phosphate rock and
sulfuric acid, a continuous den, then pile curing.** Granulation follows as a
separate module. The other products are variants of the same line.

This brief answers issue
[#1642](https://github.com/ChemE-as-Code/process-library/issues/1642) under the
parent trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306)
and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). The
candidate ID is not reserved, no maturity is claimed, and acceptance by a person
is still open. Numbers in brackets refer to the source register.

The weakest number is the fluorine released to gas. Open sources differ by about
a factor of ten, and that figure sizes the scrubber.

## Overlap and interfaces

`coverage.yaml` has no superphosphate entry. The open background has two Tier-0
estimates in `lci/open/inorganics-gases-fertilisers.yaml`:
`single-superphosphate-rock-sulfuric-acid` and
`triple-superphosphate-rock-phosphoric-acid`. They count rock and acid at
fluorapatite stoichiometry. They leave out the acid used by carbonate, the
evaporated water and the fluorine released.

| Entry | Relation |
| --- | --- |
| [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) | Candidate acid supplier |
| [`phosphoric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phosphoric-acid-1) | Source of the rock model used here; acid supplier for the triple and double variants |
| [`npk-fertilizers-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/npk-fertilizers-1) | Uses the nitrophosphate route, so it does not buy superphosphate. Its granulation, drying and screening operations could be reused |

Dicalcium phosphate (#1116) is a separate product. Rock for direct application
and basic slag have no acidulation step and stay outside.

## Route comparison

| Route | Feed acid and conditions | Product | Decision |
| --- | --- | --- | --- |
| **SSP, den, run-of-pile** | 65–75 % H2SO4; 90–100 °C in the mixer; 10–40 min in the den; 1–6 weeks of curing [1, 10.2.1] | 16–24 % P2O5; calcium sulfate stays in the product [1, Table 10.1] | **Reference** |
| SSP, granulated | As above, then steam, water or acid in a drum, with drying, cooling and screening [2] | Same grade, as granules | Second module; adds fuel and steam |
| Triple superphosphate (TSP), den | Phosphoric acid at 50–55 % P2O5, cone mixer, 3–5 weeks of curing [3] | 38–48 % P2O5 [1, Table 10.1] | Variant; needs `phosphoric-acid-1` |
| TSP, slurry granulation | Acid at about 40 % P2O5, 1–2 h in one or two stirred reactors, slurry sprayed onto recycled fines, 3–5 days of curing [3] | Granules | Variant; different reactor and a large solids recycle |
| Double (concentrated) superphosphate | Sulfuric and phosphoric acid mixed | 25–37 % P2O5 [1, Table 10.1] | Variant, set by the acid mix |
| Partially acidulated rock (PAPR) | Less acid than SSP or TSP needs, same plant [1, 10.2.1] | Superphosphate plus unreacted rock | Variant, set by the acid ratio |

The names overlap: EPA also calls TSP "double" superphosphate [3]. Here
"double" means only the mixed-acid product.

**Why SSP first.** It needs one purchased acid and gives no separate
phosphogypsum. Its balance can be written from the rock analysis alone, and its
mixer, den, curing store and scrubber carry over to the den variants.

**Direct or cured granulation.** Granulating straight from the den avoids the
curing store and its diffuse emissions. It needs a reactive rock and may lose
available P2O5 [1, 10.4.1]. The choice stays open until a rock is chosen.

**What changes with the acid.** In the ideal reactions, 7 mol of phosphoric acid
replace 3.5 mol of sulfuric acid per mole of Ca5(PO4)3F, so two replace one. For
the reference rock at full conversion this is 0.639 t H2SO4 per t of rock for
SSP, or 0.924 t P2O5 as phosphoric acid for TSP (our calculation). UNIDO's TSP
recipe, 1.5–1.6 t of acid at 47–54 % P2O5 per t of rock [4, TSP section], gives
0.71–0.86 t.

**PAPR on real rock.** In IFDC pilot tests on carbonate-rich Mussoorie rock,
one-step granulation needed about 7 t of recycle per t of product. IFDC therefore
advised a two-step scheme: cure in a pile for about 15 days, then granulate with
steam [5, pp. 11–14].

## Basis and boundary

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of cured run-of-pile SSP at 19.5 % total P2O5, 8 % free moisture | Grade calculated; moisture ASSUMED |
| Capacity | 400 t/d, 16.7 t/h, 133 kt/a (26 kt/a P2O5) | ASSUMED; UNIDO costs a 400 t/d plant [4], and EU plants listed in 2006 ranged from 9 to 211 kt/a P2O5 [1, Table 10.2] |
| Operating hours | 8000 h/a | ASSUMED |
| Geography | Coastal Europe, imported rock | ASSUMED |
| Rock | Khouribga, Morocco: 33.4 % P2O5, 50.6 % CaO, 4 % F, 4.5 % CO2, 1.9 % SiO2 | Sourced [1, Table 5.2]; dry basis ASSUMED |
| Rock fineness | Ground to 100–150 mesh | Sourced [4, SSP section] |
| Acid | 70 % H2SO4, diluted on site from concentrated acid | Usual strength per [4]; dilution on site ASSUMED |
| Apatite conversion after curing | 96 % | ASSUMED; [1, 10.2.1] says more than 96 % yield, and [6] gives 95–98 % of P2O5 citrate-soluble after about two weeks |
| Fluorine released | 25 % of the fluorine in the rock | Sourced for the mixing step [6]; its use for the whole line is ASSUMED |
| Product limits | At least 12 % total P2O5 where phosphorus is the only declared nutrient, and at most 60 mg Cd per kg P2O5 | Sourced [7, Annex I, PFC 1(C)(I)] |

**Inside:** rock unloading and grinding, acid dilution, mixer, den, cutter,
conveyors, curing store, gas scrubbing and dust filters. The granulation loop is
an optional module.

**Outside:** mining and beneficiation, acid production, use of the fertiliser,
packaging and distribution. Scrubber liquor crosses the boundary in the base
case. Returning it to the mixer is common practice [1, Table 10.3; 8] and is the
first loop to close later.

At 16.7 t/h the den holds 3–11 t for 10–40 min, and the curing store holds
2.8–17 kt for 1–6 weeks. The store therefore dominates the footprint and most of
the solids inventory.

## Mass balance per tonne of product

**Rock model.** `phosphoric-acid-1` writes the Khouribga analysis as five
minerals: 79.11 % fluorapatite, 2.10 % fluorite, 10.23 % calcite, 1.90 %
reactive silica and 6.66 % inert. The same model is used here.

**Reactions** (1 and 2 follow [1, 10.2.1] with CaSO4 anhydrous):

1. `2 Ca5(PO4)3F + 7 H2SO4 + 3 H2O -> 3 Ca(H2PO4)2·H2O + 7 CaSO4 + 2 HF`
2. For TSP: `Ca5(PO4)3F + 7 H3PO4 + 5 H2O -> 5 Ca(H2PO4)2·H2O + HF`
3. `CaCO3 + H2SO4 -> CaSO4 + CO2 + H2O`
4. `4 HF + SiO2 -> SiF4 + 2 H2O`
5. In the scrubber: `3 SiF4 + 2 H2O -> 2 H2SiF6 + SiO2`

**Acid demand per 100 kg of rock:**

- Apatite: 79.11 / 504.298 = 0.15687 kmol. At 96 % conversion it takes
  0.15060 × 3.5 × 98.072 = 51.69 kg H2SO4.
- Calcite: 10.23 / 100.086 = 0.10221 kmol, which takes 10.02 kg.
- Total: 61.72 kg H2SO4, or 88.17 kg of 70 % acid with 26.45 kg of water.

**Yield.** The dry solids come to 157.6 kg. At 8 % free moisture this is
171.3 kg of product per 100 kg of rock, so 1 t of product takes 583.7 kg of rock.

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Rock | 583.7 | Product | 1000.0 |
| H2SO4 | 360.3 | Water evaporated | 64.2 |
| Water with the acid | 154.4 | CO2 | 26.3 |
| | | SiF4 | 8.0 |
| **Total** | **1098.4** | **Total** | **1098.5** |

The table closes within 0.01 %; the 0.1 kg gap is rounding.

| Product component | kg/t |
| --- | ---: |
| Monocalcium phosphate monohydrate | 332.4 |
| Calcium sulfate, as CaSO4 | 500.1 |
| Unreacted fluorapatite | 18.5 |
| Fluorite, unattacked | 12.3 |
| Fluorine held in the solid, counted as HF | 11.4 |
| Silica left | 6.5 |
| Inert | 38.9 |
| Free water | 80.0 |

The rows add to 1000.1 kg through rounding.

- **P2O5:** 195.0 kg in the rock and in the product (19.5 %), of which 187.2 kg
  is monocalcium phosphate (18.7 %). BREF consumption data refer to SSP with 18 %.
- **Calcium sulfate:** all 117.8 kg of sulfur from the acid ends as 500.1 kg
  CaSO4 in the product. Of this, 419 kg comes from apatite and 81 kg from
  calcite. The 50 % content is at the top of the BREF range, 38–50 %
  [1, Table 10.1]. How far it hydrates is not known, and any hydration would take
  up free water.
- **Fluorine:** 23.4 kg enters with the rock. 5.8 kg leaves as gas, 10.9 kg is
  held in the solid after reaction, 6.0 kg stays in fluorite and 0.7 kg in
  unreacted apatite.
- **Water:** 154.4 kg enters with the acid. Reactions 3 and 4 release 10.7 and
  2.8 kg, reaction 1 binds 23.8 kg, 80.0 kg stays in the product and 64.2 kg
  evaporates.

**Sensitivity**, one change at a time:

| Change | Total P2O5, % | Rock, kg/t | H2SO4, kg/t | Water evaporated, kg/t |
| --- | ---: | ---: | ---: | ---: |
| Base | 19.5 | 584 | 360 | 64 |
| Conversion 90 % | 19.9 | 597 | 349 | 61 |
| Conversion 100 % | 19.2 | 575 | 367 | 66 |
| Moisture 4 % | 20.3 | 609 | 376 | 110 |
| Moisture 12 % | 18.7 | 558 | 345 | 18 |
| 65 % acid | 19.5 | 584 | 360 | 104 |
| 75 % acid | 19.5 | 584 | 360 | 30 |

**Check on the acid ratio.** The balance uses 0.617 t H2SO4 per t of rock.
A 1950 patent's recipe of 1200 parts of rock to 1000 parts of 71 % acid gives
0.59 [6], and an example in another patent uses about 0.55 [9]. UNIDO states
about 0.38 [4]. That is below the 0.54 that the apatite in this rock needs at
full conversion, so it was not used. The balance leaves no free acid, whereas
fresh superphosphate contains some.

## Utilities

These are BREF values, not calculated here [1, Table 10.3].

| Per t of product | Run-of-pile SSP | Granulated SSP |
| --- | ---: | ---: |
| Power, kWh | 19 | 34 |
| Steam, kg | 0 | 55 |
| Fuel for air heating, GJ | 0 | 0.75 |
| Water, m3 | 0.1 | 2.0 |

- Grinding takes 15–18 kWh per t of rock, or 9–11 kWh per t of this product. The
  table does not say whether the 19 kWh includes it.
- Three-stage scrubbing with venturis is listed at 20 kWh/t, more than the whole
  run-of-pile figure. The two values come from different plants and should not be
  added without checking.
- Direct TSP granulation is listed at 36 kWh and 50–60 kg of steam per t
  [1, Table 10.4].

## Points that matter for the LCA

### Fluoride to air

| Source | Case | Released before scrubbing |
| --- | --- | --- |
| [2, Table 8.5.1-1] | SSP: mixer and den 0.10 kg F per t P2O5 after 97 % control, curing 1.90 uncontrolled | About 5.2 kg F per t P2O5 (our back-calculation), 4 % of the fluorine in this rock |
| [8, Table 2] | SSP from Moroccan rock, laboratory scale | 21 % of the fluorine in the rock |
| [6] | SSP, conventional mixing | About 25 % |
| [8, Table 3] | SSP from Israeli rock, laboratory scale | 45 % |
| [10, p. 2] | TSP, conventional | About 10 % |
| [11, pp. 5-10 to 5-11] | TSP, run-of-pile | 35–55 % of the fluorine in rock and acid |

EPA rates its SSP factors "E", its lowest grade, because no source tests support
them. The base case is 5.84 kg F per t of product, or 30.0 kg per t P2O5. The
4–45 % range spans 0.9–10.6 kg F per t of product and moves the P2O5 grade by
only 0.2 points either way.

**Scrubbing.** An Austrian plant used three scrubbers in series on 25 000 Nm3/h,
with more than 99 % HF removal and 4.9 mg/Nm3 at the outlet [1, Table 10.5]. The
BREF level is 0.5–5 mg/Nm3 as HF [1, 10.5]. At 99 % removal this case emits
58 g F per t of product.

That may not be enough. At 16.7 t/h the line releases 97 kg/h F, or about
4.1 g/Nm3 as HF in the same air flow. Reaching 5 mg/Nm3 would take about 99.9 %
removal. The Austrian plant's throughput is not given, so the air flow is
ASSUMED.

**Curing store.** EPA describes it as normally uncontrolled [2]. The BREF offers
an indoor store vented to a scrubber [1, 10.4.1]. An LCI should list the store as
a separate emission source.

**Scrubber products.** At 99 % capture they are 7.3 kg H2SiF6 and 1.5 kg silica
per t of product. The silica is gelatinous and plugs packed towers [2]. The BREF
does not consider recovery of saleable fluosilicic acid viable for these plants
[1, 10.4.3]. No co-product credit is proposed.

### Cadmium and uranium

SSP has no phosphogypsum outlet, so all trace elements in the rock go to the
product [12, section 6.1]. The rock carries 15 ppm Cd and 185 ppm U3O8
[1, Table 5.3].

| Element | In the rock | Per t of product | Per kg P2O5 | Reference value |
| --- | ---: | ---: | ---: | --- |
| Cadmium | 15 mg/kg | 8.8 g | 45 mg | EU limit 60 mg; "low cadmium" label at 20 mg or less [7] |
| Uranium | 157 mg/kg (from U3O8) | 92 g | 470 mg | No limit found; [13] reports a German proposal of 50 mg |

- **The margin on cadmium is thin.** Rock of this grade passes the EU limit only
  up to 20 mg Cd/kg. Sedimentary rocks average 20.6 ppm with a range of
  0.5–150 ppm; igneous deposits average below 2.5 ppm [12, section 4].
- **Uranium is far above the German proposal**, as [13] also found for fertilisers
  made from young sedimentary rock. Radium has no other outlet in SSP either; the
  phosphoric acid route moves part of it to phosphogypsum [13].
- **For TSP the split differs.** Part of its P2O5 comes from acid that has already
  left some impurities in gypsum. It needs its own balance.

Uptake in soil and crops is outside the gate-to-gate boundary, but the content
per kg P2O5 must travel with the dataset.

### Other flows

- The 26 kg of CO2 per t comes from carbonate in the rock and is fossil
  (geogenic).
- Dust from grinding: the BREF level is 2.5–10 mg/Nm3 with fabric or ceramic
  filters [1, 10.5].
- Organic matter in the rock can release odorous mercaptans [1, 10.2.1].

## Hazards

- **Hydrogen fluoride and silicon tetrafluoride** are released in the mixer, den,
  conveyors and curing store. HF is toxic and corrosive. People and front loaders
  work in the store.
- **Sulfuric acid** at 70 % is hot after dilution and corrosive. The materials for
  dilution, mixer and den are open.
- **Hot reacting mass** at 90–100 °C continues to react in the pile.
- **Dust** from ground rock carries uranium-series radionuclides.
- **Plugging** by silica gel can stop a scrubber while the den is still releasing
  gas. A trip of rock and acid feed on loss of scrubbing is a first safeguard to
  study.
- **Erosion-corrosion** wore the stainless steel paddles of the IFDC pug mill
  measurably in about 36 h [5, pp. 12–13].

## Open questions and gaps

1. Fluorine released from the chosen rock, and its split between den and store.
   This needs plant data or a test.
2. Rock choice. Cadmium, reactivity and iron plus aluminium all depend on it. EPA
   reports sticky product when the iron and aluminium oxides exceed 5 % [2].
3. Product moisture, free acid and the hydration state of calcium sulfate.
4. Curing kinetics and reversion to less soluble phosphate. No open rate data were
   found, so curing should start as a unit with a specified conversion and time.
5. Energy balance. Whether the reaction heat evaporates 64 kg of water per t was
   not checked.
6. Ventilation rates of den and store, and the number of scrubbing stages.
7. Closing the water and fluorine loop when scrubber liquor returns to the mixer.
8. Property model. A solids and electrolyte model for CaO, P2O5, SO3, HF, SiO2 and
   H2O is needed for the liquid phase; no parameters were looked up.
9. Capacity, site, product form and hours, for the owner to decide.

## Next deliverable

A **block flow diagram with a stream register** for run-of-pile SSP, on 1 t of
product, with the scrubber liquor returned to the mixer. Carry fluorine release
as a range of 4–45 %, and use the 18 % P2O5 BREF product as the first benchmark.
Move to a balanced PFD only when points 1, 3 and 6 have a sourced or owner-given
basis. Granulation, TSP and PAPR follow as variants.

## Source register

All were read on 2026-12-27. Facts are restated in our own words; no text, table
or figure is copied.

| No. | Source | Read for this brief |
| ---: | --- | --- |
| 1 | [European Commission, BREF Large Volume Inorganic Chemicals: Ammonia, Acids and Fertilisers, final text of December 2006](https://aida.ineris.fr/sites/aida/files/documents-bref/lvic_bref_1206.pdf) | Chapter 10, pp. 387–398 (overview, consumption, emissions, best available techniques); Tables 5.2 and 5.3, pp. 217–218 (rock analysis, trace elements) |
| 2 | [US EPA, AP-42, section 8.5.1, Normal Superphosphates](https://epa.gov/sites/production/files/2020-09/documents/8.5.1_normal_superphosphates.pdf) | Whole section: process, controls, Table 8.5.1-1 |
| 3 | [US EPA, AP-42, section 8.5.2, Triple Superphosphates](https://www.epa.gov/sites/default/files/2020-09/documents/8.5.2_triple_superphosphates.pdf) | Whole section: run-of-pile and slurry granulation |
| 4 | [UNIDO (1978), Process Technologies for Phosphate Fertilizers](https://downloads.unido.org/ot/46/90/4690481/00001-10000_08431.pdf) | Printed pp. 20–22: single and triple superphosphate |
| 5 | [IFDC for UNIDO, Mussoorie rock study no. 2, pilot-scale partially acidulated rock](https://downloads.unido.org/ot/48/10/4810188/15001-20000_15553.pdf) | Printed pp. 1–4 and 11–15; machine-read text with errors |
| 6 | [US 2,504,546 A](https://patents.google.com/patent/US2504546A/en), superphosphate manufacture (1950) | Description of conventional practice; machine-read text with errors |
| 7 | [Regulation (EU) 2019/1009, consolidated text of 2025-12-30](https://eur-lex.europa.eu/eli/reg/2019/1009/2025-12-30/eng) | Annex I, PFC 1(C)(I) limits and minimum contents; Annex III, low-cadmium statement |
| 8 | [Hoffmann, Skut and Rybarski (2013), Ecol. Chem. Eng. A 20(12), 1451–1459](https://bibliotekanauki.pl/articles/388821.pdf) | Introduction, Tables 1 to 5, conclusions. Laboratory data scaled by the authors to 800 t/d |
| 9 | [US 2,709,649 A](https://patentimages.storage.googleapis.com/e1/ef/a9/b693ee33164090/US2709649.pdf), phosphate recovery with sulfuric acid (1955) | Description, start of examples I and II |
| 10 | [US 3,074,792 A](https://patentimages.storage.googleapis.com/59/17/6c/f57a721a43c172/US3074792.pdf), concentrated superphosphate | Description of conventional practice, example I |
| 11 | [US EPA (1977), Control of Fluoride Emissions from Existing Phosphate Fertilizer Plants, EPA-450/2-77-005](https://gaftp.epa.gov/ap42/ch08/s052/reference/ref_06c08s052_jan1995.pdf) | Section 4.5.1 (start) and section 5.2.4; machine-read text with errors |
| 12 | [Van Kauwenbergh (2002), Cadmium Content of Phosphate Rocks and Fertilizers, IFA](https://www.fertilizer.org/wp-content/uploads/2023/01/2002_tech_kauwenbergh.pdf) | Section 4 (rock averages), section 6.1 (transfer to SSP) |
| 13 | [Hill et al. (2025), J. Hazard. Mater. 499, 140033](https://doi.org/10.1016/j.jhazmat.2025.140033) | Abstract, introduction, section 3.1 (part) and sections 3.2–3.3, in the author's copy; all rights reserved, single facts only |
| Index | [Phosphate Fertilizers, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a19_421.pub2), pub2, sections 8 and 12 | Known through issue #1642 only; not read for this brief, no number taken |

Molar masses use the abridged standard atomic weights of
[CIAAW](https://ciaaw.org/abridged-atomic-weights.htm). Patent status was not
checked. Nothing here authorises plant design, procurement or 3D work.
