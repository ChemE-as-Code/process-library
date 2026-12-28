# Alkali and alkaline-earth metal peroxides and potassium superoxide · defined brief for #1622

**Recommendation: model calcium peroxide as the reference product, precipitated warm (about 60 °C)
from hydrated lime and 50 % hydrogen peroxide, centrifuged and flash dried to a 75 % CaO2 powder.**
Sodium peroxide and potassium superoxide stay as metal-oxidation variants. This P3 proposal (parents
#306 and #174) is unreviewed. It reserves no process ID and claims no maturity or design approval.

Numbers marked [n] come from the source register at the end. ASSUMED marks our own choices.
Numbers without either mark are calculated on this page.

**Why calcium peroxide.** #1622 names current uses for it, while sodium peroxide has lost most of its
volume. We found no open production figure for any of these products, so this rests on the issue, not
on market data. Two reasons are our own. Both feeds already have library processes, while sodium metal
is only a candidate (#1241) and potassium metal has no entry. One patent also gives a worked example
from feed to dry powder [1].

**Why warm.** Cold precipitation gives the octahydrate, CaO2·8H2O, which is two thirds water. Above
about 40 °C the anhydrous peroxide forms directly [2]. That avoids drying off 1.5 t of crystal water
per tonne of product.

**Out of scope:** any pyrotechnic, propellant or breathing-apparatus formulation. End uses are named
only to explain demand.

## Proposed basis

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of dry powder at the plant gate, 75 wt% CaO2 | assay of the dried product in [1] |
| Active oxygen | 16.6 wt% | calculated; pure CaO2 has 22.2 % |
| Rest of the powder | 22.2 % Ca(OH)2, 2.7 % lime impurities, 0.12 % water | water from [1]; the rest calculated |
| Capacity | 5 kt/a over 8000 h/a, so 625 kg/h | ASSUMED; no plant size found |
| Geography | European Union | ASSUMED |
| Lime | dry hydrate, 96.9 % Ca(OH)2, 0.5 % free water | product of `hydrated-lime-1` |
| Hydrogen peroxide | 50 wt% solution | product of `hydrogen-peroxide-1` |

Always state the assay. Per tonne of contained CaO2, every figure below is one third higher.

## Route comparison

| Product and route | Evidence | Main drawback | Decision |
|---|---|---|---|
| CaO2, warm precipitation from Ca(OH)2 | 60 °C batches; 78 % CaO2 in the cake, 75 % after flash drying [1] | peroxide lost to decomposition | **reference** |
| CaO2·8H2O, cold precipitation, then dehydration | crystals form at 30 °C or below with peroxide of at most 2 % [3] | crystal water; breakdown starts before drying is complete [2] | alternative for coarse crystals |
| CaO2 from a calcium salt, a base and peroxide | calcium leached from slag with an amine salt that is regenerated [4] | leaching loop; claims not checked | watch only |
| CaO2 slurry made at a mine from quicklime | 83–96 % of the peroxide oxygen kept in nine small tests [5] | no dry product | separate boundary: no dryer |
| CaO2 on quicklime, sprayed, no liquid phase | 0.4–5.6 % active oxygen [6] | too weak for the 75 % grade | not selected |
| MgO2 from MgO and peroxide | about 40 °C, dried at 90–110 °C under vacuum [7] | no product assay found in the part read | first variant: same equipment |
| SrO2 from the hydroxide hydrate and peroxide | near 88 °C, vacuum dried at 100–110 °C, up to 96 % pure [8] | CO2 must be excluded; repeated peroxide additions | variant |
| ZnO2 from ZnO and peroxide | 20–35 °C with a little sulfuric acid [9]; best commercial grades held about 45 % in 1941 [10] | conversion is never complete [9] | variant |
| BaO2 from BaO and air | 350–700 °C in a granule bed; air needs a controlled trace of water [11] | dry gas–solid process, different plant | separate brief if needed |
| Na2O2 from sodium, two stages | rotating retort: to Na2O at 250 °C or below, then to Na2O2 at 200–350 °C in enriched air [12] | molten sodium; 6.6 MJ/kg released | main metal-oxidation variant |
| Na2O2 from sodium, one stage | 1 mm film on a hot drum in air, 450–575 °C, about 90 % Na2O2 [13] | large drum area; corrosion | alternative to the above |
| KO2 from molten potassium | sprayed into oxygen at 300 °C and 1.2 atm; described as a commercial method [14] | potassium metal; 4.0 MJ/kg released | variant |
| KO2 from KOH and peroxide | K2O2·2H2O2 forms, then breaks down to KO2; one-step spray at 210 °C gave 85 % KO2 [15] | strong peroxide (85 %) and heat-sensitive intermediate | preferred KO2 variant: no metal |

The heats of formation behind the two MJ/kg values are −510.87 kJ/mol for Na2O2 and −284.93 kJ/mol
for KO2 [16], starting from solid metal at 25 °C. #1622 describes potassium sprayed into preheated
air; source [14] says oxygen. Lithium peroxide is left out because #1622 reports it at laboratory
level.

## Boundary and library links

**Inside:** lime slurrying, reaction with cooling, buffer tank, centrifuge, liquor recycle and purge,
flash dryer with dust filter, cooling and packing.
**Outside:** lime and peroxide production, silicate production, granulation, coating and end use.

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no entry
for any product in this brief.

| Library entry | Link | Check |
|---|---|---|
| [hydrogen-peroxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-peroxide-1) | supplies 50 % peroxide | 2.3 kt/a as H2O2, 5 % of its 50 kt/a |
| [hydrated-lime-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrated-lime-1) | supplies Ca(OH)2 | 5.1 kt/a, 6 % of its 80 kt/a. **Check iron**, see driver 2 |
| [lime-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) | supplies quicklime to `hydrated-lime-1` | direct feed only for the mine-site slurry |
| [sodium-percarbonate-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sodium-percarbonate-1) | none; a sister solid peroxide | design brief only. Shares the crystalliser, centrifuge and dryer pattern. Its peroxide is bound as an adduct, ours as the peroxide ion |
| [potassium-hydroxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/potassium-hydroxide-1) | KOH for the KO2 variant | design brief only |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | none | makes NaOH, not KOH |

## Reactions

```text
Precipitate, warm   Ca(OH)2 + H2O2         -> CaO2 + 2 H2O        -47.1 kJ/mol
Precipitate, cold   Ca(OH)2 + H2O2 + 6 H2O -> CaO2·8H2O          -112.7 kJ/mol
Dehydrate           CaO2·8H2O              -> CaO2 + 8 H2O(g)    +417.7 kJ/mol
Lose peroxide       H2O2                   -> H2O + 1/2 O2        -94.7 kJ/mol
Lose product        CaO2 + H2O             -> Ca(OH)2 + 1/2 O2    -47.6 kJ/mol
```

Heats are at 25 °C with liquid water unless marked (g). They use these heats of formation in kJ/mol
[16]: CaO2 −652.7, CaO2·8H2O −3004.9, Ca(OH)2 −986.09, H2O2(aq) −191.17, H2O(l) −285.83,
H2O(g) −241.818. The dehydration heat is 65.6 kJ/mol if the water stays liquid.

## Balance per tonne of 75 % product

**What the example in [1] tells us.** Each batch used 5.4 kg of lime and 5.0 kg of 50 % peroxide, or
1.01 mol of H2O2 per mol of Ca(OH)2. We carry over that ratio, the 78 % CaO2 in the cake solids, the
38.8 % cake moisture and the 75 % CaO2 and 0.12 % water in the dry powder.

**Assumptions.** All ASSUMED: every solid that is not CaO2, water or lime impurity is Ca(OH)2; the
impurities pass through unchanged; no solids leave with the purge; the reactor vents no water; the
silicate stabiliser and the air's CO2 are ignored.

| Step | Arithmetic | Result |
|---|---|---|
| CaO2 in product | 750 / 72.076 | 10.406 kmol |
| Lime that reacts | 10.406 × 74.092 | 771.0 kg Ca(OH)2 |
| Lime fed | (1000 − 750 − 1.2 + 771.0) / 0.995 | 1024.9 kg |
| Calcium fed | 0.969 × 1024.9 / 74.092 | 13.404 kmol |
| Peroxide fed | 13.404 × 1.0085 | 13.517 kmol, 459.8 kg |
| CaO2 in cake, at 78 % | solved from the calcium balance | 10.800 kmol |
| Peroxide lost in the reactor | 13.517 − 10.800 | 2.717 kmol |
| CaO2 lost in the dryer | 10.800 − 10.406 | 0.395 kmol |

| Stream, kg/t | In | Out |
|---|---|---|
| Hydrated lime | 1024.9 | |
| Hydrogen peroxide, 50 % (459.8 kg H2O2) | 919.6 | |
| Product | | 1000.0 |
| Water vapour from the dryer | | 624.4 |
| Liquor purge, as water | | 270.3 |
| Oxygen from the reactor | | 43.5 |
| Oxygen from the dryer | | 6.3 |
| **Total** | **1944.5** | **1944.5** |

| Element, kg/t | In | Out |
|---|---|---|
| Ca, without impurities | 537.2 | 537.2 |
| H | 106.3 | 106.3 |
| O, without impurities | 1274.3 | 1274.3 |
| Lime impurities | 26.6 | 26.6 |

The script closes to rounding, far inside the 0.1 % target. Closure shows consistent arithmetic, not
that the plant data are right.

**Peroxide efficiency is 77 %**: 354 kg is needed in theory and 460 kg is fed. A second reading
gives less. The 82.8 kg of cake in [1] held 75 % of the peroxide charged, which leaves 72 % after the
dryer loss and raises demand to about 492 kg/t. That reading also counts slurry left in the
equipment. Use 72–77 % as the range.

**A gap in the example.** Its reported slurry solids, 28.7 % of the material charged, would weigh
more than the lime could form. Water lost at 60 °C may explain it, but the patent does not say. The
ten batches charge about 203 kg and 179.6 kg is recovered as cake and centrate.

## Drying heat

| Quantity | Warm route | Cold route |
|---|---|---|
| Crystal water to remove | 0 | 1500 kg/t |
| Heat for the crystal water alone | 0 | 4.35 GJ/t |
| Free cake water evaporated | 624 kg/t | not known; adds to the above |
| Heat to water and solids, 50 °C cake to 90 °C outlet | 1.58 GJ/t | – |
| Heat supplied to the dryer air | 2.3 GJ/t | – |

The warm duty uses 2450 kJ/kg to turn water at 50 °C into vapour at 90 °C [17] and an ASSUMED
1.2 kJ/(kg K) for solids. Air enters at 250 °C and leaves at 90 °C [1]. With ASSUMED ambient air at
20 °C, 70 % of its heat is used. Shell losses are not included.

**Check that the example is not the octahydrate.** With 78 % CaO2 in the dry solids, full hydration
alone would make the cake 61 % water. The patent reports 38.8 %. This supports the warm route if the
moisture test drove off crystal water, which the patent does not confirm.

## Design drivers

**1. Peroxide loss sets cost and safety.** About 23 % of the feed becomes oxygen and water: 50 kg of
O2 per tonne, or 31 kg/h. The tank and buffer need open vents, and their vent gas is oxygen-rich.

**2. Iron in the lime.** Iron speeds up peroxide loss [4]. The lime in [1] had at most about 800 ppm
Fe2O3. The hydrate of `hydrated-lime-1` works out at about 630 ppm, but only because that model
ASSUMES half of the iron leaves with the grit. Without that split it would hold about 1250 ppm.

**3. The reactor needs cooling.** Reaction and peroxide loss release 0.77 GJ/t, or 133 kW at our
capacity. The cold route releases almost twice as much and must reject it near ambient temperature,
or below.

**4. The plant makes water.** Peroxide solution and reaction bring in more water than the cake
carries out. No make-up is needed at steady state, and about 270 kg/t of liquor must be purged. Its
lime, silicate and peroxide content is unknown.

**5. The product is an oxidiser.** It breaks down quickly above 200 °C and is an explosion hazard when
mixed with fine organic matter [18]. The 250 °C dryer inlet is above that temperature, so residence
time and dust build-up need a test. Keep fuels, oils and organic dust out of the drying system.

## Gaps

| Missing | Why it matters |
|---|---|
| Rate of precipitation and of peroxide loss against temperature | reactor size and efficiency |
| Temperature at which hydrate gives way to anhydrous CaO2 | [2] is an old secondary source without data |
| Dehydration kinetics; a 1967 paper covers the Ca, Sr and Ba octahydrates ([doi:10.1007/BF00911865](https://doi.org/10.1007/BF00911865), not read) | cold route |
| Purge analysis | waste water |
| Measured steam, fuel and power use | no energy benchmark |
| Current grades, plant sizes and volumes; supplier data sheets could not be opened | grade and capacity |
| Dryer decomposition tests | safe inlet temperature |

**Property model.** Treat CaO2, Ca(OH)2 and impurities as pure solids beside an aqueous phase of water
and H2O2. No vapour–liquid model beyond water is needed at this stage. Specify conversions; do not
predict them.

## Next deliverable

A block flow diagram with stream table at 625 kg/h, closing Ca, H and O with the liquor recycle
drawn. Run two sensitivities: peroxide efficiency at 72 and 77 %, and cake moisture at 35 and 45 %. A
balanced PFD should wait for the precipitation data. Magnesium peroxide is the natural first variant.

A person still has to accept the reference product, assay, capacity and boundary. Project fields and
child issues stay with the maintainers. No 3D work is proposed.

<details>
<summary>Script for the balance and heats</summary>

```python
H, O, Ca = 1.008, 15.999, 40.078                    # atomic weights [19]
cao2, lime, h2o2, w, o2 = Ca+2*O, Ca+2*O+2*H, 2*O+2*H, O+2*H, 2*O
n = 750/cao2                                        # kmol CaO2 in product
L = (1000 - 750 - 1.2 + n*lime)/0.995               # hydrated lime, kg
N, inert = 0.969*L/lime, 0.026*L                    # calcium, impurities
nc = 0.78*(N*lime + inert)/(cao2 + 0.78*(lime - cao2))   # CaO2 in cake
h = N*(2.5/h2o2)/(5.4/lime)                         # H2O2 at the ratio in [1]
solids = nc*cao2 + (N - nc)*lime + inert
cake_water = solids*0.388/0.612
purge = 0.005*L + h*h2o2 + (nc + h)*w - cake_water
vapour = cake_water - (nc - n)*w - 1.2
out = [1000, vapour, purge, (h - nc)/2*o2, (nc - n)/2*o2]
print(L, 2*h*h2o2, L + 2*h*h2o2, out, sum(out))
print("efficiency", n/h, "reactor MJ/t", nc*47.1 + (h - nc)*94.66)
print("crystal water", 8*n*w, "heat MJ/t", n*417.656)
duty = vapour*2.450 + 1000*1.2e-3*40                # MJ/t
print("dryer MJ/t", duty, duty*(250 - 20)/(250 - 90))
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words, and nothing is copied. "Part" means the named
sections only. No reuse licence was found for the patent texts, so we take facts only. Patents show
what was described or claimed, not current plant performance. Older ones were read as machine-read
text with errors.

| No. | Source | Read | Reuse |
|---|---|---|---|
| 1 | [US 4,399,633](https://patents.google.com/patent/US4399633A/en), alkali and alkaline-earth peroxides with a pneumatic dryer, Description and Example | full | facts only |
| 2 | Atomistry, [Calcium peroxide](https://web.archive.org/web/2022/https://calcium.atomistry.com/calcium_peroxide.html), archived copy; old secondary text | full | no licence seen; facts only |
| 3 | [GB 1,108,302](https://patents.google.com/patent/GB1108302A/en), octahydrate crystals, abstract | part | facts only |
| 4 | [US 11,453,587 B2](https://patents.google.com/patent/US11453587B2/en), peroxides through a lixiviant, Background and Description | part | facts only |
| 5 | [EP 0 782 540 B1](https://patents.google.com/patent/EP0782540B1/en), mine-site reactor, Description and Examples 1–9 | full | facts only |
| 6 | [WO 2003/078313](https://patents.google.com/patent/WO2003078313A1/en), lime with active oxygen, Description | part | facts only |
| 7 | [US 5,264,018](https://patents.google.com/patent/US5264018A/en), magnesium peroxide, Example 1 and drying notes | part | facts only |
| 8 | [US 2,415,443](https://patents.google.com/patent/US2415443A/en), strontium peroxide, Description. Temperatures converted from °F | part | facts only |
| 9 | [US 4,394,488](https://patents.google.com/patent/US4394488A/en), zinc peroxide, passages on the reaction | part | facts only |
| 10 | [US 2,266,835](https://patents.google.com/patent/US2266835A/en), zinc peroxide preparations, passage on commercial grades | part | facts only |
| 11 | [US 2,805,128](https://patents.google.com/patent/US2805128A/en), barium peroxide, passages on temperature and moisture | part | facts only |
| 12 | [US 1,796,241](https://patents.google.com/patent/US1796241A/en), sodium peroxide in two stages, Description | part | facts only |
| 13 | [US 2,671,010](https://patents.google.com/patent/US2671010A/en), sodium peroxide on a drum, Description | part | facts only |
| 14 | [US 4,094,758](https://patents.google.com/patent/US4094758A/en), higher oxides, Background only | part | facts only |
| 15 | [US 4,397,833](https://patents.google.com/patent/US4397833A/en), potassium superoxide from aerosols, Description and Example | part | facts only |
| 16 | Wagman et al. (1982), [NBS tables of chemical thermodynamic properties](https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf), *J. Phys. Chem. Ref. Data* 11, Suppl. 2, pp. 2-38, 2-267, 2-299 and 2-328 | part | single values used |
| 17 | IAPWS-IF97 steam properties, calculated with the open `iapws` Python package | – | calculated value |
| 18 | NOAA CAMEO Chemicals, [calcium peroxide](https://cameochemicals.noaa.gov/chemical/313), reactivity notes | part | facts only |
| 19 | IUPAC CIAAW, [abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | part | facts only |
| – | *Peroxo Compounds, Inorganic*, Ullmann's Encyclopedia of Industrial Chemistry, [doi:10.1002/14356007.a19_177.pub2](https://doi.org/10.1002/14356007.a19_177.pub2), Sections 2.1–2.2, pp. 295–298, as given in #1622 | not read here | pointer only; no value used |
