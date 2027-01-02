---
stage: design-brief/v1
issue: 1208
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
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
# Red iron oxide pigment from copperas (inorganic pigments)

**Unreviewed discovery brief for [#1208](https://github.com/ChemE-as-Code/process-library/issues/1208)** under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306). Priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Reference case: 1 t of finished, dry, milled red iron oxide pigment (C.I. Pigment Red 101), made by dehydrating and calcining copperas, the iron sulfate by-product of sulfate-route titanium dioxide.**

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value without a usable source. Tonnes are metric.

Main findings:

1. **The route is industrial but now a minority one.** One European plant is documented [1]. A competitor stated in 2018 that the route no longer matters on the market [9].
2. **About 4.3 t of damp copperas makes 1 t of pigment** (*calculated*). The library's Tier-0 entry uses 3.48 t of pure salt, which allows for no losses.
3. **The plant makes more sulfuric acid than pigment.** The kiln gas holds sulfur for about 1.33 t of acid per tonne of pigment (*calculated*), so it needs an acid plant next door.
4. **Reported energy is 28 GJ/t [1, Table 7.34], about three times the ideal heat demand of 9.7 GJ/t** (*calculated*). The split by step and fuel is **OPEN**.

## Which pigment

The classes and examples follow [2, pp. 137–138], except where the last column cites the library.

| Class | Named chemistries | Library position |
| --- | --- | --- |
| White | Titanium dioxide | Covered by `titanium-dioxide-1`; out of scope here |
| White | Zinc oxide | Tier-0 entry `zinc-oxide-zinc-metal-indirect-process`; bought in by [#946](946-dermatologicals.md) |
| White | Zinc sulfide, lithopone, barium sulfate | No pigment brief. [Barite (#769)](769-barite.md) covers the ore only |
| Coloured | **Red iron oxide** | Tier-0 entry only. **Selected** |
| Coloured | Yellow, orange and brown iron oxides | Gap |
| Coloured | Chromium(III) oxide | Named as a variant in [#1113](1113-chromium-chemicals.md) |
| Coloured | Complex oxide and zircon pigments | Zircon yellow in [#901](901-ceramic-colorants.md) |
| Coloured | Cadmium sulfide, chrome yellow, bismuth vanadate, cobalt blue | Gap. [#773](773-cadmium-recovery.md) stops at cadmium metal |
| Coloured | Iron blue, ultramarine [2, Table 6.3] | Gap. [#1446](1446-hexacyanoferrates.md) excludes iron blue |
| Black | Black iron oxide, iron chromium black | Gap. Carbon black is `carbon-black-1` |
| Magnetic | Iron oxides, chromium dioxide, metallic iron, barium ferrite | Powder making is a gap. [#1045](1045-information-storage-materials.md) buys the powder; [#1075](1075-magnetic-materials.md) makes sintered magnets |
| Anticorrosive | Phosphates, borates, chromates | Gap. [#1064](1064-lead-compounds.md) covers battery oxide, not red lead |
| Lustre | Titanium dioxide on mica | Gap. [#756](756-mica.md) covers ground mica only |
| Transparent | Very fine iron oxide, cobalt blue | Gap |

**Why iron oxide.** Iron oxides, natural and synthetic together, were about 720 kt in 1995, second only to titanium dioxide [2, Table 6.3]. The feed also closes a loop with two existing library subjects: titanium dioxide and sulfuric acid.

## Product and functional unit

| Item | Value | Basis |
| --- | --- | --- |
| Name | C.I. Pigment Red 101, C.I. 77491 | [3] |
| Substance | α-Fe₂O₃ (hematite), CAS 1309-37-1 | [3] |
| Reference grade | General-purpose dry-milled red powder, similar to FEPREN TP200 | [3]; matching it with this process is **ASSUMED** |
| Uses | Paint, concrete, plaster, rubber, plastics | [3] |
| Fe₂O₃ content | 96–97 wt% | Commercial and test pigments [4, Tables 1–2] |
| Moisture | 0.5 wt% | **ASSUMED**; another red producer dries to below 1% [8, p. 4] |
| Manganese | Below 0.1 wt% | Above this the shade suffers [5, description] |

**Functional unit: 1,000 kg of finished pigment including 5 kg of moisture, at the packing machine.** Packaging mass is excluded. The FEPREN data sheet gives no assay limit, so the saleable purity is **OPEN**.

## Which route

| Route | Chemistry and by-product | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Copperas calcination** | Iron sulfate decomposes to oxide and sulfur oxides | One Czech site, 12,000 t/a of pigment [1, Table 7.33] | **Selected** |
| Precipitation | Iron sulfate, caustic soda and air [2, p. 152]. Leaves about 1.8 t of sodium sulfate per tonne of Fe₂O₃ (*calculated* from equation P) | In industrial use in Europe [2, p. 151]; tonnage **OPEN** | Not selected: more salt, and it uses up caustic soda |
| Penniman, sulfate or nitrate | Scrap iron rusts in an iron salt solution with air [2, pp. 152–153]. The nitrate version can emit nitrous oxide [10] | 25,000 t/a red plant at Ningbo [7, p. 3]; also Turin [8, p. 4] | Best second case. No open plant balance was found |
| Laux | Nitrobenzene oxidises iron. Black oxide is then calcined to red [2, pp. 155–157]. Makes about 0.52 t of aniline per tonne of Fe₂O₃ (*calculated* from equation L) | Krefeld-Uerdingen, called the world's largest site [7, p. 3]. The draft BREF gives 300,000 t/a for the largest maker, in Germany [2, p. 142] | Not selected: one operator, and aniline dominates the system |

Equations P and L, from [2, pp. 152 and 156], with the drying and oxidation steps to red added here:

- P: 2 FeSO₄ + 4 NaOH + ½ O₂ → 2 FeOOH + 2 Na₂SO₄ + H₂O, then 2 FeOOH → Fe₂O₃ + H₂O
- L: 4 C₆H₅NO₂ + 9 Fe + 4 H₂O → 3 Fe₃O₄ + 4 C₆H₅NH₂, then 2 Fe₃O₄ + ½ O₂ → 3 Fe₂O₃

**Reason for the choice.** Copperas calcination is the only route here with open plant figures for energy, water, emissions and solid waste [1]. Its main feed and its acid also link to the library. It is **not** the choice by market share: a producer's article says Laux and Penniman together meet over 90% of world demand for synthetic red [10].

If Laux is modelled later, the burden must be shared between aniline and pigment. The library makes aniline by hydrogenation (`aniline-1`), so mass, value and substitution would give different answers. That choice is left to a reviewer.

## Deployment evidence

- **Plant:** PRECHEZA, Přerov, Czech Republic. The BREF names it as the example for both the pigment process and the recovery of its gas as acid [1, pp. 402–403].
- **Still active:** the company says it makes FEPREN pigments from ferrous sulfate [3]. The press reported a capacity of 11,500 t/a for all its iron oxide pigments, and red output at 60% of pre-war capacity in 2024 [11].
- **Contrary evidence:** LANXESS, which uses Laux, said in 2018 that the copperas process was no longer used at a scale that matters to the market [9].
- **OPEN:** the red share of the capacity, and whether today's kilns still run the flowsheet of the 2007 BREF.

At 12,000 t/a the reference case would need about 51 kt/a of damp copperas (*calculated*).

## Process boundary

| Position | Operations and streams |
| --- | --- |
| Bought in | Damp copperas, fuel, electricity, water, caustic soda for neutralising, compressed air and cooling water if not made on site, packaging. Suppliers are in the [crosswalk](#purchased-inputs) |
| **Inside, synthesis** | Dehydration, screening, calcination, and hot-gas dust removal |
| **Inside, finishing** | Washing, wet classification, filtration, drying, milling, blending, packing |
| Leaves as product | Pigment |
| Leaves as co-products | Kiln gas rich in SO₂ and SO₃, sent to an acid plant; fine monohydrate, if sold |
| Leaves as waste | Coarse oxide to landfill, salty wash water to neutralisation, stack gases |
| Outside | Titanium dioxide plant, copperas crystallisation, sulfuric acid plant, wastewater neutralisation, use of the pigment |

Calcination counts as synthesis here because it forms the oxide. In some processes a second calcination only adjusts crystal size [4]; that would be finishing.

**Two allocation questions stay open.** The first is the credit for sulfur in the kiln gas. The second is the fine monohydrate: the plant calcines the coarse granules and sells the fines [1, p. 400]. The sold share is **OPEN**. Each tonne of fines needs another 1.64 t of pure heptahydrate (*calculated*), and it is unclear whether the 28 GJ/t includes drying it.

## Steps and conditions

The step order is from [1, p. 400]. The conditions are from patents, so they show what works, not what the plant runs.

| Step | Condition | Source |
| --- | --- | --- |
| *Synthesis* | | |
| 1. Dehydrate | Heptahydrate to monohydrate. It melts below 100 °C and can form crusts, so it must not enter the calciner directly | [4, description] |
| | Kiln temperature | **OPEN** |
| 2. Granulate and screen | Granules of 0.5–3 mm; fines leave | [4, description]; [1, p. 400] |
| 3. Calcine | Reference: 732 °C for about 4 h | "Normal commercial operation" in [6, Example 1] |
| | Wider range: 718–871 °C. Hotter gives darker red | [6, description] |
| | Sulfate left undecomposed: 5–20 wt% of the calciner output | [6, description] |
| *Finishing* | | |
| 4. Wash | Water, then caustic soda to pH 9, then water | Laboratory [5, Example 1] |
| | About 34 m³ per tonne of Fe₂O₃ | *Calculated* from [5, Example 1] at full conversion |
| 5. Classify | Coarse oxide removed from the slurry | [1, p. 400] |
| 6. Filter | Cake at 60 wt% solids | **ASSUMED** |
| 7. Dry | To 0.5% moisture; belt or rotary dryer. Temperature **OPEN** | **ASSUMED**; dryer types [5, description] |
| 8. Mill, blend, pack | 25 kg bags or 1,000 kg big bags. Ball mill, then optional fine jet milling | [1, p. 400]; [4, Examples 1 and 3] |

**Manganese drives the design.** It is washed out as sulfate if the kiln stays cool enough, but then more iron is lost too. Two patents offer ways round this:

- **Double calcination:** roast at 670 °C with 5% sulfur, wash, then calcine at 820 °C [4, Example 1]. About 10% of the iron is still lost in the wash [5, description].
- **Potassium salt in the feed:** one hour at 790 °C, with 1.1% of the iron lost [5, Example 1].

Neither is in the BREF flowsheet, so neither is in the reference case.

## Reactions

1. Dehydration: FeSO₄·7H₂O → FeSO₄·H₂O + 6 H₂O
2. Calcination: 2 FeSO₄·H₂O → Fe₂O₃ + SO₂ + SO₃ + 2 H₂O [4, equation 1]
3. Calcination with enough air: 2 FeSO₄·H₂O + ½ O₂ → Fe₂O₃ + 2 SO₃ + 2 H₂O [12, claim 1]

Both calcination equations release two sulfur atoms per Fe₂O₃. Only the split between SO₂ and SO₃ changes, and it is **OPEN** for the plant. The balance uses equation 2. The BREF prints a one-line scheme that ends in SO₃ only; it does not balance, so it is not used.

## Mass balance per tonne of pigment

**Basis**

- **Molar masses** and the **copperas composition** are derived in the next two subsections.
- **Conversion to oxide:** 90%, **ASSUMED** from the range in [6] and the 90 ± 5% in [4]. The rest leaves as dissolved FeSO₄ (**ASSUMED**; the BREF also names ferric sulfate).
- **Solid waste:** 55 kg/t [1, Table 7.37]. The table does not name it. Reading it as the landfilled coarse oxide, dry, with the pigment's composition, is **ASSUMED**.
- **Dust from dehydration:** 1.3 kg/t as monohydrate [1, Table 7.35].
- **Water:** 27 m³/t for the whole plant [1, Table 7.34], all taken as wash water (**ASSUMED**), at 1,000 kg/m³.

### Molar masses

Sums of the IUPAC abridged standard atomic weights [16], in g/mol: H 1.0080, O 15.999, Na 22.990, Mg 24.305, S 32.06, Ti 47.867, Mn 54.938, Fe 55.845, Co 58.933, Zn 65.38. Equation L also uses C 12.011 and N 14.007. All values below are *calculated*.

| Species | Sum | g/mol |
| --- | --- | ---: |
| H₂O | 2 H + O | 18.015 |
| SO₂ | S + 2 O | 64.058 |
| SO₃ | S + 3 O | 80.057 |
| SO₄ | S + 4 O | 96.056 |
| H₂SO₄ | 2 H + SO₄ | 98.072 |
| FeSO₄ | Fe + SO₄ | 151.901 |
| FeSO₄·H₂O | FeSO₄ + H₂O | 169.916 |
| FeSO₄·7H₂O | FeSO₄ + 7 H₂O | 278.006 |
| Fe₂O₃ | 2 Fe + 3 O | 159.687 |
| TiO₂ | Ti + 2 O | 79.865 |
| MnSO₄, MgSO₄ | Metal + SO₄ | 150.994, 120.361 |
| ZnSO₄, CoSO₄ | Metal + SO₄ | 161.436, 154.989 |

### Copperas composition

The patent reports 94% FeSO₄·7H₂O, 19% Fe, 34.75% SO₄, 0.18% Mn, 0.20% Mg, 0.02% Zn, 0.003% Co and 0.13% Ti [4, Comparative Example A]. It does **not** report free acid, free water or the form of the impurities. Those are inferred here, per 100 kg of damp copperas:

- each impurity metal is present as its sulfate, counted without crystal water (**ASSUMED**);
- titanium is counted as TiO₂ and holds no sulfate (**ASSUMED**);
- sulfate not bound to a metal is free H₂SO₄ (**ASSUMED**);
- whatever is left to reach 100 kg is free water (**ASSUMED**).

A sulfate's mass is the metal assay × M(sulfate) / M(metal). The SO₄ it holds is the metal assay × 96.056 / M(metal).

| Species | Calculation | Mass, kg | SO₄ held, kg |
| --- | --- | ---: | ---: |
| FeSO₄·7H₂O | Reported; SO₄ = 94 × 96.056 / 278.006 | 94.000 | 32.479 |
| MnSO₄ | 0.18 × 150.994 / 54.938 | 0.495 | 0.315 |
| MgSO₄ | 0.20 × 120.361 / 24.305 | 0.990 | 0.790 |
| ZnSO₄ | 0.02 × 161.436 / 65.38 | 0.049 | 0.029 |
| CoSO₄ | 0.003 × 154.989 / 58.933 | 0.008 | 0.005 |
| TiO₂ | 0.13 × 79.865 / 47.867 | 0.217 | 0 |
| *Sulfate bound to metals* | Sum of the rows above | | *33.618* |
| Free H₂SO₄ | SO₄ = 34.75 − 33.618 = 1.132; × 98.072 / 96.056 | 1.156 | 1.132 |
| Free water | 100 − 94.000 − 1.542 − 0.217 − 1.156 | 3.085 | 0 |
| **Total** | | **100.000** | **34.750** |

The four impurity sulfates sum to 1.542 kg. The SO₄ total matches the assay because free acid closes it, so it is not an independent check. **Iron is one:** 94 × 55.845 / 278.006 = 18.88%, against 19% reported.

**The acid and water figures are uncertain.** They are small differences between large numbers:

| Changed assumption | Free H₂SO₄, % | Free water, % |
| --- | ---: | ---: |
| Reference | 1.16 | 3.09 |
| Titanium as TiOSO₄ instead of TiO₂ | 0.89 | 3.13 |
| Heptahydrate 93.5% (rounding of 94%) | 1.33 | 3.41 |
| Heptahydrate 94.5% | 0.98 | 2.76 |

Impurity sulfates that carry crystal water would lower the free water further. The titanium and water assumptions hardly change the copperas demand, which depends on the reported 94%. A measured free-acid and moisture analysis is **OPEN**.

### Feed demand and stream table

**Feed demand.** The oxide needed is 995 kg dry pigment plus 55 kg waste, 1,050 kg in all. Each kilogram of copperas gives 0.90 × 0.94 / 278.006 × 159.687 / 2 = 0.24297 kg Fe₂O₃ and 0.00217 kg TiO₂. The dust costs 0.55 kg of Fe₂O₃. So the feed is (1,050 + 0.55) / 0.24514 = **4,285.5 kg**.

| Stream | Step | In, kg | Out, kg |
| --- | --- | ---: | ---: |
| Damp copperas (4,028.4 kg pure heptahydrate) | 1 | 4,285.5 | |
| Process water | 4 | 27,000.0 | |
| *Synthesis* | | | |
| Water vapour from dehydration | 1 | | 1,698.5 |
| Monohydrate dust | 1 | | 1.3 |
| SO₂ in kiln gas | 3 | | 417.5 |
| SO₃ in kiln gas, from iron sulfate | 3 | | 521.7 |
| SO₃ in kiln gas, from free acid | 3 | | 40.4 |
| Water vapour in kiln gas | 3 | | 270.0 |
| *Finishing* | | | |
| Dissolved FeSO₄ | 4 | | 220.0 |
| Dissolved Mn, Mg, Zn and Co sulfates | 4 | | 66.1 |
| Coarse oxide to landfill | 5 | | 55.0 |
| Water in the effluent | 4–6 | | 26,336.7 |
| Water vapour from drying | 7 | | 658.3 |
| **Finished pigment** | 8 | | **1,000.0** |
| **Total** | | **31,285.5** | **31,285.5** |

**The residual is 0.0 kg** at the precision shown. Fuel, combustion air, caustic soda, packaging and the 0.006 kg/t of dust from drying [1, Table 7.37] are left out.

Checks, all *calculated*:

- **Between the stages:** 2,585.7 kg of feed enter the calciner and 1,336.1 kg leave it for finishing.
- **Iron:** 809.2 kg in; 689.8 in pigment, 80.9 in wash water, 38.1 in coarse oxide, 0.4 in dust. **The yield to pigment is 85%.**
- **Sulfur:** 497.0 kg in; 434.1 in kiln gas, 62.7 in wash water, 0.2 in dust.
- **Purity:** the model pigment is 98.6% Fe₂O₃ against 96–97% measured [4]. It assumes a perfect wash and no other solids; the remaining 1.6–2.6% is **OPEN**.
- **Water:** the plant's 27 m³/t and the laboratory's 34 m³/t are of the same order.

**Sensitivity.** Conversion matters most:

| Conversion | 80% | 85% | 90% | 95% |
| --- | ---: | ---: | ---: | ---: |
| Damp copperas, kg/t | 4,816 | 4,535 | 4,286 | 4,062 |

## Energy and utilities

The plant uses **28 GJ per tonne of product** [1, Table 7.34]. The split between fuel and electricity is **OPEN**. The ideal heat demand at 25 °C, *calculated*:

| Duty | Method | GJ/t |
| --- | --- | ---: |
| Dehydration, reaction 1 | 319.9 kJ/mol × 14.49 kmol: six times the gap between bound water (−295.15 kJ/mol [13]) and vapour (−241.83 [14]) | 4.64 |
| Evaporating the feed's free water | 132.2 kg × 2.442 MJ/kg | 0.32 |
| Calcination, reaction 2 | 485.6 kJ/mol × 6.517 kmol, from FeSO₄·H₂O −1,243.69 [13], Fe₂O₃ −825.50, SO₂ −296.84, SO₃ −395.77 [14] | 3.16 |
| Drying the filter cake | 658.3 kg × 2.442 MJ/kg | 1.61 |
| **Sum** | | **9.7** |

The latent heat of 2.442 MJ/kg at 25 °C is **ASSUMED** as a standard value. The sum leaves out hot solids and gases, wall and stack losses, milling power and any recovery. **Dehydration is nearly half of it**, so removing water at low temperature is the first place to look for savings.

If all 28 GJ came from natural gas (**ASSUMED**), fuel CO₂ would be 1.57 t/t at 56.1 kg/GJ, the IPCC factor already used in `lci/open/heat.yaml`. The main reaction releases no CO₂.

**OPEN:** electricity, compressed air, cooling water and caustic soda per tonne.

## Emissions, effluent and waste

| Source | Amount per tonne of pigment | Basis |
| --- | --- | --- |
| Dehydration stack | 2.6 kg SOₓ, 2.6 kg NOₓ, 1.3 kg dust | [1, Table 7.35] |
| Calcination stack | 32 kg SOₓ, 1.6 kg NOₓ | [1, Table 7.36] |
| Dryer stack | 0.04 kg SOₓ, 0.26 kg NOₓ, 0.006 kg dust | [1, Table 7.37] |
| Sulfur sent to the acid plant | Up to 1,328 kg as H₂SO₄ | *Calculated*, full recovery |
| Dissolved sulfate in wash water | 188 kg as SO₄ | *Calculated* |
| Solid waste | 55 kg | [1, Table 7.37] |

- **Recovery of kiln gas is essential.** The 32 kg of SOₓ, counted as SO₂, is 3.7% of the sulfur in the kiln gas (*calculated*). It must not be added to the balance: it is part of that gas.
- **The SOₓ figure may be out of date.** At 12,000 t/a it would give 384 t/a (*calculated*), but the whole site reported 330 t of SO₂ in 2019 [15, p. 5 of the PDF].
- **The dehydration SOₓ is not in the balance.** Whether it comes from the fuel or the feed is **OPEN**.
- **Wash water** goes to a neutralisation plant shared with titanium dioxide and acid [1, p. 400]. Lime demand and sludge are **OPEN**.

## Hazards

This is a first list by engineering judgement, not a hazard study:

- toxic and corrosive SO₂, SO₃ and acid mist, above all if the acid plant stops while the kiln is hot;
- corrosion where kiln gas cools below its acid dew point;
- hot kilns and blockages from melting heptahydrate;
- iron sulfate, which is harmful and irritating, and acidic wash water;
- fine oxide dust in milling and packing;
- caustic soda handling.

The producer states that its pigments are not classified as dangerous [3].

## Library crosswalk

### Purchased inputs

Entries in `code` are library processes, or activities under `lci/open/`. An entry here is a possible supplier; nothing has been linked.

| Input | Demand per tonne | Supplier in the library | Gap or limit |
| --- | --- | --- | --- |
| Damp copperas | 4,285.5 kg at 94% crystals | [Copperas brief (#1053)](1053-iron-compounds.md); Tier-0 `ferrous-sulfate-heptahydrate-copperas-processing` | **No process folder.** The brief's cake holds 91.5% crystals, so 4.40 t would be needed (*calculated*). Correct the water; do not count it twice. The Tier-0 entry leaves out the titanium dioxide plant |
| Caustic soda | **OPEN** | **`chlor-alkali-1`**: 50 wt% solution from membrane cells, a co-product of chlorine | 1 kg of NaOH takes 2 kg of solution. The test used a 10% solution [5, Example 1], so dilution water is needed. That entry shares its burdens between chlorine, caustic soda and hydrogen |
| Process water | 27 m³ | Tier-0 `water-surface-pumped` for untreated river water, or `water-tap` | Water grade is **OPEN**. If the last rinse needs purer water, `water-softening-1` or `demineralised-water-1` could supply it |
| Fuel | Share of 28 GJ **OPEN** | If natural gas (**ASSUMED**): Tier-0 `natural-gas-supply` for the gas, or `heat-natural-gas-kiln` for the gas with its combustion; `natural-gas-processing-1` treats raw gas | The plant's actual fuel is not stated. Use one of these entries, not several |
| Electricity | Share of 28 GJ **OPEN** | Tier-0 grid mix `electricity-mv` for the site's country | `power-generation-1` is one gas-fired plant and not a grid mix |
| Compressed air | **OPEN** | `utility-instrument-air` | Drier than filters and bagging need, so a high estimate. **Gap:** no plain plant air |
| Cooling water | **OPEN** | `utility-cooling-tower` | The BREF does not list a cooling demand |
| Paper bags, 25 kg | 40 bags, if all is bagged; mass **OPEN** | Tier-0 `paper-kraft-sack` for the paper | **Gap:** making the bag. The paper entry uses bleached pulp as a stand-in |
| Big bags, 1,000 kg | 1 bag, if all is in big bags; mass **OPEN** | `polypropylene-1` for the resin, if the bag is woven polypropylene (**ASSUMED**) | **Gap:** weaving and sewing. `nonwoven-polypropylene` is a different product |
| Pallets and wrap | **OPEN**; not named in the BREF | Tier-0 `sawnwood` and `polyethylene-film` for the materials | **Gap:** a finished pallet |

Air for combustion and calcination is drawn from outside and has no supplier. The sulfur and potassium salt of the two patent variants are not bought in the reference case.

### Receivers and related entries

| Entry | Relation |
| --- | --- |
| `titanium-dioxide-1` | Uses the chloride route, so it makes no copperas. A sulfate-route model is a **gap** |
| `sulfuric-acid-1` | Burns sulfur. It cannot take this kiln gas without a new variant |
| [Spent acid regeneration (#1687)](1687-spent-sulfuric-acid-regeneration.md) | Closest brief for turning SO₂-rich gas into acid |
| `hydrated-lime-1` | Possible lime supplier for the neutralisation plant, which is outside the boundary. Demand **OPEN** |
| [Pickling acid regeneration (#1599)](1599-pickling-acid-regeneration.md) | Makes iron oxide from chloride liquor. Not shown to be pigment grade |
| [Iron pentacarbonyl (#1598)](1598-iron-pentacarbonyl.md) | Another way to red oxide, by burning the carbonyl |
| `aniline-1` | Uses hydrogen, not iron. No link unless Laux is modelled |

### Comparison with the Tier-0 entry

`iron-oxide-pigment-red-from-copperas` in `lci/open/inorganics-gases-fertilisers.yaml` was read, not changed.

| Item | Tier-0 entry | This brief |
| --- | --- | --- |
| Copperas per kg | 3.48 kg, pure and with no losses | 4.03 kg pure (4.29 kg damp), **16% more** |
| Product | Pure Fe₂O₃ | Pigment with 0.5% moisture and 0.9% TiO₂ |
| Energy | 28 GJ/t, all as natural gas (**ASSUMED** there) | Same source and total; fuel split **OPEN** |
| Sulfur oxides | Named, not counted, no credit | 434 kg of sulfur per tonne sent to acid; credit undecided |
| Water, effluent, solid waste | Not listed among its inputs | 27 m³, 188 kg sulfate, 55 kg waste |
| Sold fines | Not mentioned | Flagged as an allocation question |

A later update could raise the copperas input and add the missing streams. That needs its own issue.

## Open points

1. Is the calcination line at Přerov still running, and with what share of red pigment?
2. Fuel, electricity and steam by step, and whether 28 GJ/t includes the fines.
3. Share and sale of the fine monohydrate.
4. Real kiln temperature, residence time, conversion and SO₂/SO₃ split.
5. Identity, moisture and composition of the 55 kg/t of waste.
6. Caustic soda, lime and sludge per tonne, and the packaging masses.
7. Measured free acid, moisture and titanium form of the copperas.
8. Saleable limits for soluble salts, manganese and colour.
9. Credit rule for the acid.

**Decision for a reviewer:** build this case as a link between titanium dioxide and acid, or wait for a Penniman plant balance. Penniman has clearer evidence of current scale; copperas has the better open data. **We suggest copperas first**, once points 1 and 2 are answered.

## Source register

All sources were read on 2026-12-30. Facts and single numbers are cited in our own form; no text, table or figure is copied. "Read in part" means the sections named.

| No. | Source | Read | Used for |
| --- | --- | --- | --- |
| 1 | European Commission (2007), [LVIC-S BREF](https://eipie.eu/wp-content/uploads/2025/06/lvic-s_bref_0907.pdf), §7.5.6, printed pp. 399–403. Reuse under Decision 2011/833/EU with acknowledgement | Section in full | Route, plant, energy, water, emissions, waste |
| 2 | European Commission (October 2006), [SIC BREF, final draft](https://aida.ineris.fr/sites/aida/files/documents-bref/sic_bref_1006.pdf), printed pp. 137–142 and 151–157. The adopted version of August 2007 could not be downloaded, so check page numbers and values against it | In part | Pigment classes, volumes, other routes |
| 3 | PRECHEZA, [FEPREN TP200 data sheet](https://www.precheza.cz/getmedia/1a5a3d68-aa70-4823-beae-113560dca59e/TDS-FEPREN-TP200.pdf.aspx?ext=.pdf) (ed. 2.0, 2021) and [FEPREN page](https://www.precheza.cz/en/fepren-iron-oxide-pigments). Company copyright, facts only | In full | Product identity, uses, feed |
| 4 | [US 4,261,966](https://patents.google.com/patent/US4261966A/en) (1981) | Description, examples, claims | Feed analysis, reaction, granules, double calcination, purity |
| 5 | [US 4,702,776](https://patents.google.com/patent/US4702776A/en) (1987) | Most of the description, Examples 1–5 | Manganese, washing, potassium option |
| 6 | [US 4,221,607](https://patents.google.com/patent/US4221607A/en) (1980) | Most of the description, Examples 1–2 | Calcination conditions, undecomposed sulfate |
| 7 | US Geological Survey, [Minerals Yearbook 2019, Iron Oxide Pigments](https://pubs.usgs.gov/myb/vol1/2019/myb1-2019-feoxi.pdf), PDF p. 3. Public domain | In part | Ningbo and Krefeld plants |
| 8 | Oxerra, [EPD for red iron oxide, Turin](https://australasia.oxerra.com/wp-content/uploads/2025/09/Oxerra-EPD-Turin-Red-Iron-Oxide-Exp-04-12-29-v2.pdf), p. 4 | In part | Penniman deployment, final moisture |
| 9 | chemeurope.com (29 October 2018), [LANXESS news release](https://www.chemeurope.com/en/news/1158125/lanxess-increases-production-volume-of-micronized-iron-oxide-red-pigments.html). A competitor's statement | In full | Status of the copperas route |
| 10 | Spiegelhauer (1 April 2016), [PCI Magazine](https://www.pcimag.com/articles/101827-minimal-eco-impact-maximal-color-effect). Presents LANXESS's own process | In part | Market share, nitrous oxide |
| 11 | [Seznam Zprávy](https://www.seznamzpravy.cz/clanek/ekonomika-firmy-precheza-loni-ztrojnasobila-zisk-na-479-milionu-korun-277749), in Czech, on PRECHEZA's annual report for 2024. The report itself was not read | In part | Recent capacity and output |
| 12 | [US 2,394,579](https://patents.google.com/patent/US2394579A/en) (1946). Machine-read text with errors | In part | Reaction with air |
| 13 | Hemingway, Seal and Chou (2002), [USGS Open-File Report 02-161](https://pubs.usgs.gov/of/2002/of02-161/OF02-161.htm), enthalpy section and Table 2. Public domain | In part | Enthalpies of iron sulfate hydrates |
| 14 | NIST: [JANAF table for Fe₂O₃](https://janaf.nist.gov/tables/Fe-030.html); Chemistry WebBook for [SO₂](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7446095&Mask=1), [SO₃](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7446119&Mask=1) and [water](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=1), Chase (1998) values. Single facts only | Entries used | Enthalpies of formation |
| 15 | PRECHEZA, [environmental report for 2019](https://www.precheza.cz/getmedia/7451b0fc-7393-49ed-b1d4-794ecbf9ad3c/STATE-OF-ENVIROMENTAL-REPORT-FOR-2019_EN.pdf) | In part | Site SO₂ |
| 16 | IUPAC Commission on Isotopic Abundances and Atomic Weights, [Abridged standard atomic weights 2024](https://www.ciaaw.org/abridged-atomic-weights.htm). Single facts only | Table entries used | Atomic weights behind all molar masses |

**Not read, titles only:** Ullmann's *Pigments, Inorganic* (parts 1–7) and Kirk-Othmer *Pigments, Inorganic*, as listed in the issue. No value comes from them. No licensed database was used.
