# Cobalt refining: battery-grade sulfate from cobalt hydroxide

**Defined brief for [#776](https://github.com/ChemE-as-Code/process-library/issues/776)** (parent tracker #174, priority P2). **Proposal: refine purchased crude cobalt hydroxide from a copper-cobalt circuit into cobalt(II) sulfate heptahydrate, by acid leaching, two solvent-extraction circuits and crystallisation.** Electrowon cobalt metal is a named variant that shares everything up to the strip.

This is an unreviewed brief. It reserves no process ID; maturity and review are not assessed. Numbers in brackets such as [1] point to the source register. **ASSUMED** marks our own choices, *calculated* marks results of the script on this page, and **OPEN** marks what we could not source.

Three findings shape the model:

- **Copper and cobalt part upstream, not in the refinery.** The shared burden is split at the copper solvent extraction of the hydrometallurgical plant. The refinery itself has one main product.
- **Sodium sulfate is the second-largest output.** pH control with caustic makes 2.9 t of it per tonne of cobalt (*calculated*).
- **Making metal instead of sulfate saves strip acid, not caustic.** The sodium sulfate stays.

## Feed, product and basis

| Item | Proposal | Status |
| --- | --- | --- |
| Functional unit | 1 t cobalt contained in dry product at the plant gate, before packing, equal to 4.770 t of pure CoSO4·7H2O | Choice; *calculated* |
| Upstream intermediate | Crude cobalt hydroxide, precipitated with magnesia after copper removal, 30% Co | Grade from [1]; dry basis **ASSUMED** |
| Outlet | Cobalt sulfate heptahydrate crystals, at least 20.5% Co [1] | Reference |
| Impurity targets | At most 80 ppm Ni; 10 ppm each Mg and Na; 3 ppm each Fe, Cu, Zn, Mn and Pb | Secondary: [2] Table 1, which adapts a 2020 review we did not read |
| Capacity | 5,000 t/a contained cobalt, 8,000 h/a | **ASSUMED**; [1] plans 5,096 t/a |
| Geography | Generic European site, imported hydroxide | **ASSUMED** |

**Do not specify "more than 21% Co".** Source [2] gives that figure, but the pure heptahydrate holds only 20.97% (*calculated*). A higher assay, such as the 21.4% of one test product [1], means that some lower hydrate is present. The specification must therefore state the hydrate and the free moisture.

**The sector is industrial.** World refined cobalt output was 180,000 t in 2023, 82% of it from China [3]. Congo (Kinshasa) supplied an estimated 73% of mined cobalt in 2025 [4].

### Feed composition

One patent assays a cobalt hydroxide dried at 120 °C: 40.2% Co, 4.6% Mg, 1.2% Si, 0.7% Cu and 0.1% Ni [5]. It also says that such precipitates typically carry 50% or more free moisture. It lists no manganese. The balance below uses 30% Co, 5% Mg, 3% Mn, 0.7% Cu, 0.5% Ni and 0.5% Fe on dry feed. All values except cobalt are **ASSUMED**, with magnesium and copper set near the patent's. A tenth of the cobalt is taken as trivalent (**ASSUMED**).

### Named variants

| Variant | What changes |
| --- | --- |
| **Cobalt metal, cut cathode** | Electrowinning replaces crystallisation. Grade target 99.9% Co, **ASSUMED** |
| Other sulfate hydrates | Smaller or simpler crystalliser. Some buyers accept monohydrate if the cobalt content is known [1] |
| Mixed nickel-cobalt hydroxide or sulfide feed | Nickel becomes a main product and allocation moves inside the refinery. Belongs with #786 |
| Briquettes or powder by hydrogen reduction | Ammoniacal route, different plant. Not developed here |

## Flowsheet

The sequence follows the design described for a Canadian refinery [1]. Its feed grade, product and capacity match this brief.

1. **Repulp and leach** in sulfuric acid at atmospheric pressure [1]. Trivalent cobalt needs a reductant. A large Chinese refinery is reported to use sodium metabisulfite [6].
2. **Neutralise** with limestone to precipitate iron. Cool to 30–35 °C so that gypsum drops out here and not in the settlers, then thicken and filter [1].
3. **Impurity extraction.** Reheat, then load manganese, copper, zinc, calcium and remaining iron onto the organic. Cobalt, nickel and magnesium stay in the raffinate [1]. Proposed extractant: D2EHPA, a phosphoric acid. A laboratory study ran three countercurrent stages at pH 2.7–3.0 [7].
4. **Cobalt extraction.** Load cobalt and leave nickel and magnesium behind. Scrub the organic, then strip with sulfuric acid [1]. Proposed extractant: Cyanex 272, a phosphinic acid. The same study used two stages at pH 4.5 and 5.3 and extracted 97% of the cobalt fed to them [7].
5. **Crystallise.** Filter entrained organic from the strip liquor. Evaporate in a forced-circulation crystalliser with mechanical vapour recompression [1].
6. **Finish.** Thicken and centrifuge to below 3% free moisture, then dry in a fluid bed to below 0.2% [1].
7. **Treat effluent.** Precipitate metals from the impurity strip, raffinate and bleed with hydrated lime (**ASSUMED**). Evaporate the rest to crystalline sodium sulfate [1].

**Watch the first extraction.** In [7], 20% of the cobalt went with the impurities in the D2EHPA step. A plant must scrub it back. This is the main lever on recovery.

**Inside the boundary:** feed receipt to dry crystals, including effluent treatment and the sodium sulfate crystalliser. **Outside:** mining, copper recovery, hydroxide precipitation, ocean freight, residue disposal and packing.

### Metal variant

Cobalt is plated from the strip liquor and the spent electrolyte returns as strip acid. One patent feeds the cells with 40–80 g/L Co, adjusts pH to 2.7–3.6, bags lead-alloy anodes and plates onto stainless steel. Its test ran at 350 A/m² and 60 °C [8].

## Reactions

```text
Leach         Co(OH)2 + H2SO4 -> CoSO4 + 2 H2O
Reduction     4 CoOOH + Na2S2O5 + 3 H2SO4 -> 4 CoSO4 + Na2SO4 + 5 H2O
Extraction    CoSO4 + 2 RH(org) + 2 NaOH -> R2Co(org) + Na2SO4 + 2 H2O
Strip         R2Co(org) + H2SO4 -> 2 RH(org) + CoSO4
Crystals      CoSO4 + 7 H2O -> CoSO4·7H2O
Metal variant CoSO4 + H2O -> Co + H2SO4 + 1/2 O2
```

RH is the acidic extractant. Adding the leach, extraction and strip shows why the reagents are large. Each mole of cobalt takes two moles of acid and two of caustic, and leaves one mole of sodium sulfate. That alone is 3.33 t H2SO4, 1.36 t NaOH and 2.41 t Na2SO4 per tonne of cobalt (*calculated*).

## Screening balance

**Cobalt recovery is 93%**, the design value of [1]; its feed and product tonnages imply 92.5% (*calculated*). The source does not split the loss, so the split is **ASSUMED**:

| Step | Loss, % of feed Co | kg Co per t product Co |
| --- | ---: | ---: |
| Feed | – | 1,075.3 |
| Leach residue | 2.0 | 21.5 |
| Impurity strip | 2.5 | 26.9 |
| Cobalt raffinate | 1.5 | 16.1 |
| Crystalliser bleed | 1.0 | 10.8 |
| **Product** | **93.0 recovered** | **1,000.0** |

The rows sum to the feed. Other **ASSUMED** inputs: complete dissolution of Mg, Mn, Cu, Ni and Fe; 5% excess leach acid, removed with limestone; complete loading of Mn and Cu in the impurity circuit; lime precipitation of all remaining metals.

| In, kg per t Co | | Out, kg per t Co | |
| --- | ---: | --- | ---: |
| Cobalt hydroxide, dry | 3,584.2 | CoSO4·7H2O | 4,769.7 |
| H2SO4, leach | 2,876.8 | Na2SO4 | 2,899.7 |
| H2SO4, strips | 1,957.4 | Leach residue with gypsum | 1,576.5 |
| NaOH, 100% | 1,596.6 | Metal hydroxides with gypsum | 2,639.7 |
| Ca(OH)2 | 810.8 | CO2 from limestone | 82.7 |
| Limestone as CaCO3 | 188.0 | | |
| Na2S2O5 | 86.7 | | |
| Net water bound | 867.8 | | |
| **Total** | **11,968.4** | **Total** | **11,968.4** |

Net water comes from a separate hydrogen balance, so the mass closure is a real check. Sulfur closes at 1,609.6 kg and sodium at 938.7 kg. Solids are dry. Circulating, wash and evaporated water are left out.

How to read it:

- **Acid** totals 4.83 t, or 4.91 t at the 98.5% strength of `sulfuric-acid-1`.
- **Caustic** at 50% strength is 3.19 t. The impurity circuit takes 14% of it, mostly for manganese.
- **Leach residue** depends on the feed's undissolved remainder, 1,185 kg here. It stands for silica, gypsum, bound water and basic sulfate that nobody has assayed for this brief.
- **Extractant and diluent losses are OPEN.** No open plant figure was found.

**Plausibility.** Source [1] puts sodium removal at 31% of operating cost, which fits a sodium sulfate stream this large. It gives no reagent tonnages, so the figures above remain unvalidated against a plant.

## Energy

**Crystalliser.** Water evaporated depends on the strip strength. The table takes 1 t of water per m³ of liquor, latent heat of 2.256 GJ/t [9] and 30 kWh per tonne of water for vapour recompression, the first and last **ASSUMED**.

| Strip liquor, g/L Co | Water evaporated, t/t Co | Single-effect heat, GJ/t Co | With recompression, kWh/t Co |
| ---: | ---: | ---: | ---: |
| 40 | 22.9 | 51.6 | 690 |
| 70 | 12.1 | 27.4 | 360 |
| 100 | 7.9 | 17.7 | 240 |

Boiling-point rise, bleed and the sodium sulfate evaporator are excluded. The last one may need more energy than the product crystalliser, because the raffinate is dilute. Its duty is **OPEN**.

**Electrowinning (metal variant).** The USGS estimates below are for sulfate cells fed from cobalt hydroxide [11, Table 12].

| Plant | kWh/t Co | Cell voltage / current efficiency, V (*calculated*) |
| --- | ---: | ---: |
| Port Colborne, Canada | 3,600 | 4.0 |
| Luilu, Congo (Kinshasa) | 5,000–6,000 | 5.5–6.6 |
| Shituru, Congo (Kinshasa) | 5,300 | 5.8 |

Faraday's law gives 909.6 kWh/t per volt. **Use 3,600 kWh/t as the first design value** (choice). The source says the African plants were being renovated and would probably need less. Electrowinning also returns 1.66 t H2SO4 and releases 0.27 t O2 per tonne of cobalt (*calculated*), so fresh acid falls by about a third.

## Allocation at the separation step

The rules are those of [section 2 of the system model](../system-model.md#2-multi-functionality): subdivide first, use a physical relationship where one is clear, then choose mass or economic allocation by the price ratio.

| Separation | Where | Leaves as | Proposed treatment |
| --- | --- | --- | --- |
| **Copper from cobalt** | Upstream: copper solvent extraction | Copper to its strip, cobalt in the raffinate | Allocate everything before this point between both metals. After it, subdivide |
| Manganese, residual copper | Refinery: impurity strip | Hydroxide sludge | Waste, no share |
| Nickel, magnesium | Refinery: cobalt raffinate | Hydroxide sludge | Waste, no share |
| Sodium | Refinery: sulfate crystalliser | Sodium sulfate | Waste, as in [1], unless a sale is shown |

**Upstream, copper and cobalt.** Mining and leaching serve both metals. Copper stripping and electrowinning belong to copper only. Iron and manganese removal, magnesia precipitation and drying belong to cobalt only. Hence the hydroxide enters the refinery **with** its share of the joint burden, and the refinery must not allocate to copper again.

**The price test picks mass allocation, but the basis matters.** *Calculated* from annual average London Metal Exchange prices [4, 12]:

| Year | Cobalt metal / copper metal, per kg | Dearer / cheaper product, hydroxide and copper cathode, per kg |
| --- | ---: | ---: |
| 2021 | 5.5 | 1.2 |
| 2022 | 7.2 | 1.5 |
| 2023 | 4.0 | 1.2 |
| 2024 | 2.9 | 1.7 |
| 2025 (estimated) | 3.4 | 1.4 |

The right column values the hydroxide at 30% Co and 70% payability, the study assumption in [1]. The products that actually leave the plant are cathode and hydroxide, so their ratio decides. It stays below 5 in every year, and the rule gives **mass**. Comparing pure metals instead would flip the rule to economic in 2021 and 2022.

Two choices remain for a reviewer:

- **Which mass.** With 10 kg copper per kg cobalt (**ASSUMED**), cobalt carries 9% of the joint burden on contained metal but 25% on dry hydroxide. The library rule compares products per kg; contained metal avoids rewarding a dirtier precipitate. We propose contained metal, recorded as a deviation.
- **Published studies disagree.** One allocates by product mass [6], another by economic value [2]. Run both as sensitivities.

**Inside the refinery.** Nickel (18 kg) and copper (25 kg) per tonne of cobalt are each about 0.5% or less of the product mass. If sold, they fall under the rule's 1% limit for minor co-products. Residue sent to a metal recycler is cut off without credit ([section 3](../system-model.md#3-wastes-recyclables-and-energy-recovery)). Sodium sulfate is different. It would be 38% of the output mass if sold, so a sale needs a price and a new decision at the crystalliser.

A nickel-rich feed breaks this logic. There, cobalt and nickel separate at the cobalt extraction, and that step becomes the allocation point.

## Library interfaces

| Flow | Entry | Fit |
| --- | --- | --- |
| Cobalt hydroxide | [`copper-sx-ew-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/copper-sx-ew-1) | **Not a supplier yet.** It heap-leaches cobalt-free oxide ore and returns all raffinate. A copper-cobalt variant needs a reducing leach, a raffinate bleed and magnesia precipitation. Its extraction and electrowinning basis can be reused |
| Sulfuric acid | [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) | 73 t/d at our capacity, about 7% of its 1,000 t/d |
| Hydrated lime | [`hydrated-lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrated-lime-1), fed by `lime-1` | Effluent treatment. The leach uses limestone, not lime |
| Caustic soda | [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | 50% solution, a large input |
| Electricity | [`power-generation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-1) or a grid market | Decides the metal variant's footprint |

**Registry.** `sulfuric-acid`, `sodium-hydroxide`, `calcium-hydroxide`, `limestone`, `sodium-sulfate`, `gypsum` and `electricity` exist in `chemicals/chemicals.yaml`; `kerosene` can stand in for the diluent. These slugs would be needed: `cobalt-hydroxide` with a crude grade, `cobalt-sulfate` with a heptahydrate grade, `cobalt`, `sodium-metabisulfite`, and one entry per extractant. This brief adds none.

**Open background.** The activity `cobalt-sulfate` in `lci/open/metals-alloys.yaml` is a screening estimate for the anhydrous salt made from cobalt *metal*. This route never makes metal. A future dataset should replace that link, not add to it, and must convert between anhydrous salt and heptahydrate.

**Related issues.** #777 (copper) and #786 (nickel) own the upstream plants. #1112 (cathode materials) consumes the sulfate. #1108 (battery recycling) could feed the same extraction circuits. The [cemented carbides brief](1609-cemented-carbides.md) consumes cobalt powder, which neither outlet here supplies directly.

## Hazards and emissions

- **Cobalt exposure.** Feed handling, crystal drying and bagging need containment. The EU limits are recorded in the [cemented carbides brief](1609-cemented-carbides.md).
- **Water.** EU best-practice levels for direct discharge from nickel or cobalt production are 0.1–0.5 mg/L cobalt and at most 2 mg/L nickel, as daily averages [13, Table 2].
- **Solvent.** Kerosene-type diluent is a fire load and a source of organic vapour. EU conclusions list covered or sealed mixer-settlers [13, BAT 168].
- **Leach gas.** Metabisulfite in acid can release sulfur dioxide. Reactors need closed tops and a scrubber (our judgement).
- **Cells (metal variant).** Oxygen evolution carries acid mist. Foam or floating beads cover the cells [13, BAT 169].
- **Silica.** Dissolved silica can form gels and stable emulsions in extraction [7]. The feed specification needs a silicon limit.

## Open points

| Missing | Why it matters |
| --- | --- |
| Commercial hydroxide assay with Mn, Mg, Ni, Zn, Si, sulfate, moisture and Co(III) | Sets acid, caustic, reductant and residue |
| Plant reagent consumption per tonne | The balance is stoichiometry plus **ASSUMED** excess |
| Recovery per step | Only the overall 93% is sourced, from batch tests and a design model [1] |
| Extractant and diluent losses | Needed for the inventory |
| Sodium sulfate evaporator duty | Possibly the largest heat user |
| Current electrowinning data | The USGS table dates from 2011 |
| Classification of the two residues | Decides disposal route and cost |
| Copper-to-cobalt ratio of a reference mine | Sets the upstream shares |
| Caustic alternatives such as magnesia or ammonia | Would change or remove the sodium sulfate |

**Next deliverable:** a block flow diagram and stream table at 625 kg/h of cobalt, with water balance, once a feed assay is found. A person should first confirm the sulfate outlet, the 30% feed basis and the mass basis for the upstream allocation.

<details>
<summary>Script for the calculated values</summary>

```python
H, C, O, S, Na, Ca = 1.008, 12.011, 15.999, 32.06, 22.990, 40.078   # [10]
M = dict(Co=58.933, Mg=24.305, Mn=54.938, Cu=63.546, Ni=58.693, Fe=55.845)
W = 2*H + O; OH = O + H
acid = 2*H + S + 4*O; naoh = Na + OH; na2so4 = 2*Na + S + 4*O; meta = 2*Na + 2*S + 5*O
stone = Ca + C + 3*O; lime = Ca + 2*OH; gyp = Ca + S + 6*O + 4*H; co2 = C + 2*O
co = 1000/0.93; feed = co/0.30                        # kg per t Co in product, dry feed at 30 % Co
n = {"Co": co/M["Co"]}                                # kmol
for m, w in dict(Mg=.05, Mn=.03, Cu=.007, Ni=.005, Fe=.005).items(): n[m] = feed*w/M[m]
c3 = 0.10*n["Co"]                                     # CoOOH part
leach, isx, raf, bleed = (x*n["Co"] for x in (.02, .025, .015, .01))
hyd = (n["Co"]-c3)*(M["Co"]+2*OH) + c3*(M["Co"]+2*O+H) + n["Fe"]*(M["Fe"]+3*OH) \
    + sum(n[m]*(M[m]+2*OH) for m in ("Mg", "Mn", "Cu", "Ni"))
inert = feed - hyd
s2 = c3/4                                             # 4 CoOOH + Na2S2O5 + 3 H2SO4
a_leach = (n["Co"]-c3-leach) + 0.75*c3 + 1.5*n["Fe"] + sum(n[m] for m in ("Mg", "Mn", "Cu", "Ni"))
free = 0.05*a_leach                                   # excess acid, neutralised with limestone
st = free + 1.5*n["Fe"]
x1 = isx + n["Mn"] + n["Cu"]; x2 = n["Co"] - leach - isx - raf
a_strip = x1 + x2; base = 2*(x1 + x2); sod = x1 + x2 + s2
lm = x1 + raf + bleed + n["Mg"] + n["Ni"]             # lime precipitation of the three liquors
prod = x2 - bleed
hept = M["Co"] + S + 4*O + 7*W
fe = n["Fe"]*(M["Fe"]+3*OH)
r1 = inert + leach*(M["Co"]+2*OH) + fe + st*gyp
r2 = (isx+raf+bleed)*(M["Co"]+2*OH) + sum(n[m]*(M[m]+2*OH) for m in ("Mg", "Mn", "Cu", "Ni")) + lm*gyp
I = {"feed": feed, "acid leach": (a_leach+free)*acid, "acid strip": a_strip*acid, "NaOH": base*naoh,
     "Na2S2O5": s2*meta, "limestone": st*stone, "lime": lm*lime}
P = {"heptahydrate": prod*hept, "Na2SO4": sod*na2so4, "leach residue": r1, "hydroxide sludge": r2, "CO2": st*co2}
# net water bound (in) from the hydrogen balance, independent of the mass balance
hin = 2*(n["Co"]-c3) + c3 + 3*n["Fe"] + 2*sum(n[m] for m in ("Mg","Mn","Cu","Ni")) \
    + 2*(a_leach+free+a_strip) + base + 2*lm
hout = 14*prod + 2*(leach+isx+raf+bleed) + 3*n["Fe"] + 2*sum(n[m] for m in ("Mg","Mn","Cu","Ni")) + 4*(st+lm)
water = (hout-hin)/2*W
for d in (I, P): print({k: round(v,1) for k, v in d.items()}, round(sum(d.values()),1))
print("net water in", round(water,1), "closure", sum(I.values())+water-sum(P.values()))
sin = (a_leach+free+a_strip) + 2*s2; sout = prod + sod + st + lm
print("S in/out kg", sin*S, sout*S, "split", [round(v*S,1) for v in (a_leach+free, a_strip, 2*s2, prod, sod, st+lm)], "inert", inert)
print("Na in/out", (base+2*s2)*Na, 2*sod*Na)
print("Co", [round(v*M["Co"],1) for v in (n["Co"], prod, leach, isx, raf, bleed)])
print("acid total", (a_leach+free+a_strip)*acid, "98.5%", (a_leach+free+a_strip)*acid/.985, "NaOH50", 2*base*naoh)
print("cobalt only: acid", 2*1000/M["Co"]*acid, "NaOH", 2*1000/M["Co"]*naoh, "Na2SO4", 1000/M["Co"]*na2so4)
print("Ni,Cu,Mn,Mg kg", {m: round(n[m]*M[m],1) for m in ("Ni","Cu","Mn","Mg")}, "NaOH share x1", x1/(x1+x2))
print("Ni,Cu % of (hept+Ni+Cu)", 100*n["Ni"]*M["Ni"]/(prod*hept), 100*n["Cu"]*M["Cu"]/(prod*hept), "Na2SO4 share", sod*na2so4/(sod*na2so4+prod*hept))
far = 2*96485.33/3600/M["Co"]*1000                    # kWh per t Co and volt
print("Faraday", far, [round(e/far,2) for e in (3600, 5000, 5300, 6000)], "acid returned", 1000/M["Co"]*acid, "O2", 500/M["Co"]*2*O)
for c in (40, 70, 100):
    ev = 1e6/c/1000*1000 - 7*1000/M["Co"]*W
    print(c, "evap kg", ev, "GJ", ev*2.256e-3, "MVR kWh", ev*.03)
print("5000 t/a: acid t/d over 8000h", (a_leach+free+a_strip)*acid*5000/1000/(8000/24))
for y, a, b in ((2021,23.17,4.225),(2022,28.83,3.998),(2023,15.48,3.848),(2024,11.84,4.147),(2025,15,4.40)):
    print(y, "metal", round(a/b,2), "hydroxide kg", round(max(a*.21/b, b/(a*.21)),2))
print("FC", 5096/(18369*.3), 5096/24857, .12*2204.6, [.12*2204.6/p for p in (50e-3,.1)])
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words; no table, figure or text is copied. Sources without an open licence were used for single facts only.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | First Cobalt Corp. (now Electra Battery Materials), [feasibility study results for the refinery expansion](https://electrabmc.com/news-releases/news/first-cobalt-announces-positive-feasibility-study-results-for-canadian-cobalt-refinery-expansion), 4 May 2020 | Full release; the study itself not read | No licence found; facts only. Design figures, not plant data |
| 2 | Nazneen (2025), [Decoding Cobalt's Influence](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/2b92b512-0714-41f8-9b34-2ad55d22e2dc/content), master thesis, TU Darmstadt | Table 1, allocation and discussion sections | CC BY 4.0 |
| 3 | USGS, [2023 Minerals Yearbook, Cobalt](https://pubs.usgs.gov/myb/vol1/2023/myb1-2023-cobalt.pdf), advance release | Part: world production | US public domain |
| 4 | USGS, [Mineral Commodity Summaries 2026, Cobalt](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf) | Full | US public domain |
| 5 | [US 12,060,625 B2](https://patents.google.com/patent/US12060625B2/en), metals from cobalt-bearing materials | Example, Table 1 | Patent; facts only |
| 6 | Das et al. (2024), *Sustainability* 16, 1910, [doi:10.3390/su16051910](https://doi.org/10.3390/su16051910) | Supplement, sections 2 and 3 | CC BY 4.0 |
| 7 | Abo Atia et al., [solvent extraction of cobalt and nickel from a bulk hydroxide precipitate](https://lirias.kuleuven.be/retrieve/743366), author manuscript, KU Leuven | Part: extraction sections and conclusions. Laboratory data on a low-grade feed | No licence found; facts only |
| 8 | [US 8,906,220 B2](https://patents.google.com/patent/US8906220B2/en), metallic cobalt from nickel raffinate | Part: electrowinning description and test | Patent; facts only |
| 9 | NIST Chemistry WebBook, SRD 69, [water, saturation properties](https://webbook.nist.gov/chemistry/fluid/) at 373.15 K | Value taken from the [manganese sulfate brief](1629-manganese-sulfate.md), not looked up again | One derived value |
| 10 | IUPAC, [abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | Not looked up again; standard values used in the script | Facts only |
| 11 | Bleiwas (2011), [USGS Open-File Report 2011-1253](https://pubs.usgs.gov/of/2011/1253/report/OF11-1253.pdf) | Table 12 and its notes | US public domain |
| 12 | USGS, [Mineral Commodity Summaries 2026, Copper](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf) | Price rows | US public domain |
| 13 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj), conclusions for non-ferrous metals | Table 2, BAT 167–176, in the [legislation.gov.uk copy](https://www.legislation.gov.uk/eudn/2016/1032/annex) | Official text; facts only |

**Not read.** The full EU reference document for non-ferrous metals (2017) did not download. The Argonne cobalt inventory behind [6] was blocked; it probably holds per-tonne reagent data and is the first source to try next. The Ullmann chapters named in #776 gave no value used here.
