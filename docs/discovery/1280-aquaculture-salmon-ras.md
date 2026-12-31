# Aquaculture: land-based Atlantic salmon in a recirculating system

[Issue #1280](https://github.com/ChemE-as-Code/process-library/issues/1280) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Recommendation: treat this as an open LCI activity for one species and one system, not as a process folder.**
The reference case is Atlantic salmon (*Salmo salar*) grown to about 4.5 kg in an indoor recirculating aquaculture system (RAS).

Per 1,000 kg of live salmon at the farm gate:

- **Feed:** about 1,010 kg (*calculated* from a feed conversion ratio of 1.10 [1]).
- **Electricity:** 7,509 kWh, reported for one farm in China [2]. Other figures run from 2,100 to 5,000 kWh, so this is the widest gap.
- **Oxygen demand:** about 750 kg (*calculated*). How much of it is bought is **OPEN**.
- **Released before treatment:** 42 kg of nitrogen and 8 kg of phosphorus (*calculated*).
- **Main obstacle:** no open record gives feed, oxygen, electricity and nutrient flows for the same farm.

This is a proposed, unreviewed brief, not a design. Calculation maturity is **not assessed** and no process ID is reserved.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choice, **OPEN** a gap and *calculated* a result of
the [script](#calculation). N is nitrogen, P phosphorus and t a metric tonne.

## Route choice

| System | Demonstrated scale | New water | Decision |
| --- | --- | --- | --- |
| **Salmon, indoor RAS** | Atlantic Sapphire, Homestead, Florida: 5,096 t head-on gutted harvested in 2025, stated capacity about 7,500–8,500 t/a [5] | About 0.3 m³ per kg of fish [4, p. 1] | **Selected.** Inputs and wastes cross a defined boundary |
| Salmon, open sea pens | 1.02 Mt in Norway in 2009 [3, p. 272] | Not metered | Deferred. Far larger today, but the wastes go straight to the sea and cannot be measured at an outlet |
| Rainbow trout, simple indoor RAS | FREA Solutions, Denmark: 25 million fish a year of 4–400 g [4, p. 98] | OPEN for this farm | Deferred. Smaller fish, partly sold for further growing |
| Finfish in earthen ponds | The most widely used method in inland farming, which gave 59.1 Mt of aquatic animals in 2022 [6] | OPEN | Deferred. Pond algae and soil take part in the balance, and species and practice vary widely |

RAS is chosen because it can be balanced, not because it is typical. Most farmed fish comes from other systems.

**Commercial operator:** Atlantic Sapphire [5]. Its average harvest weight in the fourth quarter of 2025 was 2.9 kg gutted, below the size
assumed here. No source read for this brief gives its feed, oxygen or electricity use.

## Product and boundary

**Functional unit:** 1,000 kg of live-weight Atlantic salmon at the farm gate, harvested at a mean of 4.5 kg (**ASSUMED**, within the 4.1–4.9 kg
reached in three trials [1]).

The farm buys young salmon and grows them in fresh water. The hatchery is a purchased input.

| Step | What happens |
| --- | --- |
| Stock | Young salmon of 0.545 kg, the midpoint of the 0.34–0.75 kg in [1] (**ASSUMED**) |
| Grow | Tanks with feeding, oxygen addition and continuous water turnover |
| Remove solids | Drum or similar filter takes out faeces and uneaten feed |
| Nitrify | Biofilter turns ammonia into nitrate, using oxygen and alkalinity |
| Degas and disinfect | Air strips carbon dioxide. Ultraviolet light or ozone where used |
| Treat wastes | Sludge is thickened. Overflow and reject water are treated and discharged |

| Purchased | Leaves the farm |
| --- | --- |
| Young salmon, compound feed, oxygen, new water, electricity | Live salmon (product) |
| Sodium bicarbonate, slaked lime or caustic soda against acidity | Dead and culled fish, to biogas or rendering |
| Hydrogen peroxide, salt, disinfectants, cleaning agents | Sludge, to farmland or biogas |
| Coagulant and a carbon source, if P and nitrate are removed | Treated water; carbon dioxide, nitrous oxide and nitrogen to air |

**Outside:** feed production, hatchery, slaughter, gutting, filleting and delivery. By-product processing is covered by the
[fish and seafood processing brief](1156-fish-seafood-processing.md). Its yields are for wild menhaden and do not apply to salmon trimmings.

## Inventory per 1,000 kg of live salmon

| Flow | Amount | Status and basis |
| --- | ---: | --- |
| Young salmon | 240 fish, 131 kg | *Calculated* with 7.5% losses by number, culls included [1] |
| Dead and culled fish | 18 fish, 45 kg | *Calculated*; mean weight 2.52 kg **ASSUMED** |
| Feed, as fed | 1,006 kg | *Calculated*: 1.10 × weight gain of 915 kg |
| Oxygen taken up | 749 kg | *Calculated*: 612 kg by the fish, 137 kg by nitrification |
| Oxygen purchased | OPEN | Depends on transfer losses and on how much air supplies |
| New water | 302 m³ | *Calculated* from 300 L per kg of feed [4, p. 17] |
| Electricity | 7,509 kWh | Sourced, one farm [2, abstract] |
| Alkalinity, as calcium carbonate | up to 210 kg | *Calculated* from 7 kg per kg of ammonia N [4, p. 26]. Alkalinity in the new water lowers it |
| Disinfectants, salt, coagulant, carbon source | OPEN | Uses are sourced, amounts are not |
| Sludge, wet and dry mass | OPEN | N and P content only, below |
| Carbon dioxide from the fish | 842 kg | *Calculated*. Biogenic only as far as the feed carbon is |

**Which feed conversion ratio?** The abstract of [1] gives 1.07–1.10 without saying how it was defined. We read it as the **biological** ratio, feed per
kg of weight gained including fish that later died (**ASSUMED**). The matching **economic** ratio, feed per kg of net fish sold, is 1.16 (*calculated*). It
happens to equal the 2009 mean economic ratio for Norwegian sea farms [3, p. 272].

**Early maturity:** 17–38.5% of the fish in [1] matured early, and males were taken out at 2–3 kg. These fish are not modelled separately. Whether
they are sold or discarded changes feed per kg of product and stays **OPEN**.

**Oxygen:** the fish part is respired carbon × 32/12, with one mole of oxygen per mole of carbon dioxide (**ASSUMED**). The [coefficients](#nitrogen-and-phosphorus-balance) are listed below. Burning fat needs more: at 0.7
moles of carbon dioxide per mole of oxygen (**ASSUMED**) the total is 1,012 kg. Nitrification takes 4.57 kg of oxygen per kg of N [7]. Bacteria that break down solids add to both. An
independent estimate that oxidises all feed carbon and N not kept in the fish gives about 1.25 kg per kg of feed [7], against 0.74 here.

## Nitrogen and phosphorus balance

Coefficients come from a salmon waste model for sea farms [3]. Using them in a RAS is **ASSUMED**. The carbon values feed the oxygen and carbon dioxide rows above.

| Coefficient | Carbon | N | P | Source |
| --- | ---: | ---: | ---: | --- |
| Content of feed dry matter | 51% | 7.2% | 1.2% | [3, Table 1, p. 270] |
| Content of live fish | 16.75% | 3% | 0.40% | [3, Table 1, p. 270]. Carbon is *calculated*: 33.5% dry matter × 50% carbon |
| Digested share of feed eaten | 80% | 85% | 50% | [3, Table 1, p. 270] |
| Share of solids that dissolves | not used | 15% | 15% | [3, Table 1, p. 270; text p. 270, equation 8 p. 271], measured on faeces and applied there to uneaten feed too |
| Feed left uneaten | 3% | 3% | 3% | [3, Table 1 and text, p. 270], itself an assumption of that model |
| Water in feed, relative to dry matter | 4% | 4% | 4% | [3, Table 1, p. 270] |
| Capture of particles by the filter | not used | 75% | 75% | **ASSUMED**, see below |

Carbon respired is carbon digested minus carbon kept in weight gain, 230 kg (*calculated*). One mole of oxygen per mole of carbon dioxide is **ASSUMED**.

| kg per functional unit | N | P |
| --- | ---: | ---: |
| In: feed | 69.64 | 11.61 |
| In: young salmon | 3.93 | 0.52 |
| **Total in** | **73.57** | **12.13** |
| Out: salmon sold | 30.00 | 4.00 |
| Out: dead and culled fish | 1.36 | 0.18 |
| Out: sludge (captured particles) | 7.79 | 3.81 |
| Out: water to treatment | 34.42 | 4.14 |
| *of which particles that pass the filter* | *2.60* | *1.27* |
| *of which dissolved* | *31.82* | *2.87* |
| **Total out** | **73.57** | **12.13** |

**From particles to sludge.** Uneaten feed and faeces, less the 15% that dissolves, leave 10.39 kg N and 5.08 kg P as particles. The filter catches 75% of them
(**ASSUMED**, near the middle of the 60–91% reported for suspended solids with a self-cleaning tank and a 40 µm filter [4, Table 6.1, p. 76]). N and P are
**ASSUMED** to follow the solids. Sludge can therefore never hold more than the particles, in any case below.
The water line is what remains **before** denitrification, P removal and gas losses. It is not a discharge figure.

**Independent estimate, not used in the balance.** The same table also reports removal of total N and total P directly. We read these as shares of the load released (**ASSUMED**).

| Share of released load that ends in sludge | N | P |
| --- | ---: | ---: |
| This balance, 75% capture | 18.5% | 47.9% |
| This balance, if every particle were caught | 24.6% | 63.9% |
| Reported for the filter [4, Table 6.1, p. 76] | 25–32% | 65–84% |

The reported removals exceed what this balance can give even at full capture. Either less N and P dissolves than assumed, or the
data describe fish and feed with more waste in the solids. The two estimates are not merged. Sludge measurements must settle it (**OPEN**).

**Closure.** The table closes to zero because excretion is found by difference, so that proves nothing. Two tests use independent data:

| Test | N missing | P missing |
| --- | ---: | ---: |
| Salmon composition measured at a Norwegian farm, 2.7% N and 0.23% P of live weight [8, p. 151 and Table 3, p. 153], same releases | 4.2% | 13.0% |
| Danish release shares of feed N and P [4, Fig. 6.1, p. 75], same feed and fish | −1.8% | 12.9% |

Nitrogen is usable for screening. **Phosphorus is not settled to better than about 13%**, and its content in the fish is the first value to measure.

## Sensitivity

One input changes at a time.

| Case | Feed, kg | N: particles / sludge / water, kg | P: particles / sludge / water, kg | Oxygen, kg |
| --- | ---: | ---: | ---: | ---: |
| Feed conversion 1.00 | 915 | 9.4 / 7.1 / 28.8 | 4.6 / 3.5 / 3.4 | 633 |
| **Reference: 1.10, 75% capture** | **1,006** | **10.4 / 7.8 / 34.4** | **5.1 / 3.8 / 4.1** | **749** |
| Feed conversion 1.20 | 1,097 | 11.3 / 8.5 / 40.0 | 5.5 / 4.2 / 4.8 | 866 |
| Feed conversion 1.30 | 1,189 | 12.3 / 9.2 / 45.7 | 6.0 / 4.5 / 5.6 | 983 |
| Particle capture 60% | 1,006 | 10.4 / 6.2 / 36.0 | 5.1 / 3.0 / 4.9 | 749 |
| Particle capture 91% | 1,006 | 10.4 / 9.5 / 32.8 | 5.1 / 4.6 / 3.3 | 749 |

"Water" is the load to treatment: dissolved matter plus the particles the filter misses. Sludge and water add up to the load released.
Raising the feed ratio from 1.10 to 1.20 adds 9% feed but 16% N to the water, because the extra N is not kept in the fish. Better capture moves P far more than N, since most N is dissolved.

| Electricity case | kWh per functional unit | Change |
| --- | ---: | ---: |
| Salmon farm in China, reported [2] | 7,509 | reference |
| Large-smolt RAS in Norway, current [4, p. 96] | 4,000–5,000 | −33 to −47% |
| Same farm, expected at full load [4, p. 96] | 3,000 | −60% |
| Danish industry claim for RAS [9, p. 11] | 2,100–2,500 | −67 to −72% |

The boundaries behind these figures differ or are not stated. Cooling, pumping head, fish size and load may explain part of the spread. None is a design value.

**Water exchange:** RAS with denitrification can run on about 30–40 L of new water per kg of feed [4, p. 81]. At 35 L the farm needs 35 m³ instead of 302 m³.
Without N removal the outgoing water would then hold about 980 mg N/L instead of 114 mg/L (*calculated*). Low water use therefore requires denitrification, with its carbon source and its nitrous oxide.

## Direct emissions

| Emission | Per functional unit | Basis |
| --- | ---: | --- |
| Nitrous oxide | 2.7 kg | *Calculated* from 1.69 g N₂O-N per kg of fish [10, methods]. A global average for all aquaculture, not measured in salmon RAS. The source itself urges caution |
| Methane | OPEN | Can form in stored sludge and other oxygen-free zones. No open factor for salmon RAS was found |
| Ammonia to air | OPEN | No factor found |
| N and P to water | OPEN | Needs the performance of a real treatment plant |

The nitrous oxide holds 1.7 kg of N, about 5% of the N sent to water treatment. A salmon RAS factor should replace it before use in an inventory.

## Hazards and controls

This is a scoping list, not a hazard study.

| Hazard | Control to define |
| --- | --- |
| **Hydrogen sulfide** forms in oxygen-free sludge and has killed fish in RAS. Seawater carries far more sulfate than fresh water. Suggested limits are 2 µg/L in fresh water and 5 µg/L in seawater [11, p. 2] | No dead zones, frequent sludge removal, monitoring in water |
| **Hydrogen sulfide in air** at sludge tanks and pits. The US guideline level for life-threatening effects is 76 ppm for 10 minutes [12] | Ventilation, gas detection, confined-space entry permit |
| **Oxygen enrichment:** air with only 24% oxygen already makes fires start and spread more easily [13, p. 1] | Leak checks, ventilation, no ignition sources, oxygen-clean parts |
| **Loss of oxygen supply or pumping** kills the stock quickly | Backup oxygen, emergency generator, alarms [4, p. 32] |
| **Lime and caustic soda** burn eyes and skin [4, pp. 25–26] | Closed dosing, goggles, gloves, eyewash |
| **Formalin and hydrogen peroxide** treat parasites, and formalin can slow the biofilter [4, pp. 88–90] | Veterinary control, exposure limits, dose records, withdrawal periods, separate storage |
| **Carbon dioxide** stripped from the water collects in closed rooms | Extraction and room monitoring |
| **Disease and escape** | Treated intake water, screens, quarantine, daily removal of dead fish |

## Library links

Checked on main on 30 December 2026.

| Flow or topic | Library item | Status |
| --- | --- | --- |
| Farmed fish | Row `fish-farmed-aquaculture` in `lci/open/coverage/candidates.yaml` | Uncovered. It covers all farmed fish and seafood, so this case cannot fill it alone |
| Oxygen | `processes/asu-1`, [oxygen by adsorption brief](1640-oxygen-vpsa.md) | Candidate suppliers. Delivery form and purity need matching |
| Ozone, if used | [Ozone generation brief](1202-ozone-generation.md) | Brief only |
| Wastewater | `processes/utility-wwtp`, `processes/wwtp-mle`, `lci/open/wastewater-treatment.yaml` | Built for municipal-type influent. Not valid for fish-farm water without a new balance |
| Sludge and dead fish | `processes/biogas-1`, [organic waste brief](1266-organic-waste-treatment.md) | Outlets only. Neither has fish sludge as a feed |
| Alkalinity | `processes/sodium-bicarbonate-1`, `processes/hydrated-lime-1` | Available as concepts |
| Treatment | `processes/hydrogen-peroxide-1` | Available as a concept; strength needs matching |
| Fish feed | [Compound feed brief](980-compound-feed.md) | **Gap.** It covers broiler pellets, not extruded salmon feed |
| Feed ingredients | Rows `fish-meal`, `soybean-meal`, `wheat` and `rapeseed-oil` in `candidates.yaml` | **Gaps**, all uncovered. The fish processing brief covers meal and oil from menhaden |
| Feed amino acids | `processes/l-lysine-1`, `processes/dl-methionine-1` | Available as concepts; use in this feed OPEN |
| Young salmon | None | **Gap** |

## Recommendation

**Add it later as an open LCI activity, named for the species and the system.** The farm is mainly a set of purchased inputs, a biological yield and a
waste balance. A process folder would add little, because growth cannot be derived from reaction and separation models. The water treatment loop could become a
process of its own if design data appear.

Feed comes first. In the published studies feed and electricity dominate most impacts [2, abstract], and the library has no salmon feed.

**Needed before a Tier 1 entry:**

1. Feed, harvest, deaths, oxygen, electricity and water for one farm over a full production cycle.
2. The definition behind the feed conversion ratio and the fate of early-maturing fish.
3. N and P in that farm's feed, fish, sludge and discharge.
4. Purchased oxygen and chemicals, with strengths.
5. Nitrous oxide and methane measured in a salmon RAS and its sludge store.
6. A salmon feed recipe and a dataset for young salmon.
7. A person's decision on whether one RAS case is wanted, given that sea pens and ponds supply most of the market.

## Open points

- **Papers not read in full.** Only abstracts were read for [1] and [2]: the publisher refused automated access to [1], and the repository holding [2] could not be reached. Both need a full reading. The full text of [1] is listed as CC BY and should hold more farm data.
- **Other sources not read.** The State of Maine's site refused access to the discharge files of two planned farms. A Swedish study of warm-water RAS ([PMC7745531](https://pmc.ncbi.nlm.nih.gov/articles/PMC7745531/)) sat behind a browser check. It may hold a complete inventory.
- Amounts of purchased oxygen, chemicals, coagulant, carbon source and sludge.
- Discharge after treatment, methane, ammonia and a RAS-specific nitrous oxide factor.
- Current scale of sea-pen production and of RAS salmon worldwide. The Norwegian figure is from 2009.
- Kirk-Othmer, [*Aquaculture*](https://doi.org/10.1002/0471238961.0117210119200903.a01.pub2) (2001 edition): only the title and edition were checked. No value comes from it.
- Actual product, route and data qualification under #306.

## Calculation

Python 3.9 or newer, standard library only. It gives every *calculated* value above.

```python
def farm(fcr=1.10, smolt=0.545, harvest=4.5, loss=0.075, dead=None, fish_n=0.03, fish_p=0.004,
         feed_n=0.072, feed_p=0.012, water=300, kwh=7.509, capture=0.75):
    dead = dead or (smolt + harvest) / 2          # kg per lost fish
    out = 1000 / harvest                          # fish harvested
    stocked = out / (1 - loss)
    juv, mort = stocked * smolt, (stocked - out) * dead
    gain = 1000 + mort - juv
    feed = fcr * gain
    dm = feed / 1.04                              # feed water, [3, Table 1]
    r = dict(stocked=stocked, juveniles=juv, mortalities=mort, gain=gain, feed=feed,
             economic_fcr=feed / (1000 - juv))
    # digested shares, 3% uneaten and 15% dissolving: [3, Table 1]; capture: ASSUMED within [4, Table 6.1]
    for e, w, digest, fish in (("N", feed_n, 0.85, fish_n), ("P", feed_p, 0.50, fish_p)):
        fed = dm * w
        solid = fed * (0.03 + 0.97 * (1 - digest))   # uneaten feed and faeces
        excreted = fed * 0.97 * digest - gain * fish
        lost = solid + excreted
        particles = solid * 0.85                     # 15% of solids dissolves
        sludge = capture * particles                 # so sludge never exceeds particles
        r |= {e+"_feed": fed, e+"_juv": juv*fish, e+"_fish": 1000*fish, e+"_mort": mort*fish,
              e+"_released": lost, e+"_particles": particles, e+"_dissolved": lost - particles,
              e+"_sludge": sludge, e+"_effluent": lost - sludge, e+"_excreted": excreted}
    c = dm*0.51*0.97*0.80 - gain*0.335*0.50          # carbon respired [3, Table 1]
    r |= dict(CO2=c*44/12, O2_fish=c*32/12, O2_nitrif=r["N_excreted"]*4.57,
              O2_total=c*32/12 + r["N_excreted"]*4.57, O2_low_RQ=c*32/12/0.7 + r["N_excreted"]*4.57,
              alkalinity=r["N_excreted"]*7, water_m3=feed*water/1000, kWh=1000*kwh,
              N2O=1.69*44/28)
    return r

b = farm()
for k, v in b.items(): print(f"{k:13}{v:10.2f}")
# Closure tests: measured fish composition [8], then independent release shares [4]
for e, fish, share in (("N", 0.36*0.074, 4.50/7.2), ("P", 0.36*0.0064, 0.55/1.0)):
    inn = b[e+"_feed"] + b[e+"_juv"]
    base = 0.03 if e == "N" else 0.004
    t1 = (b["gain"]*(base - fish)) / (b[e+"_feed"] + b["juveniles"]*fish) * 100
    t2 = (inn - b[e+"_fish"] - b[e+"_mort"] - share*b[e+"_feed"]) / inn * 100
    print(e, f"missing: {t1:.1f}% with measured fish, {t2:.1f}% with Danish release shares")
for name, kw in {"FCR 1.00": dict(fcr=1.0), "FCR 1.20": dict(fcr=1.2), "FCR 1.30": dict(fcr=1.3),
                 "smolt 0.34 kg": dict(smolt=0.34), "smolt 0.75 kg": dict(smolt=0.75),
                 "loss 9.5%": dict(loss=0.095), "water 35 L/kg": dict(water=35),
                 "capture 60%": dict(capture=0.60), "capture 91%": dict(capture=0.91),
                 "capture 100%": dict(capture=1.0)}.items():
    x = farm(**kw)
    print(f"{name:14}", *(f"{k}={x[k]:.1f}" for k in ("feed","N_particles","N_sludge","N_effluent","P_particles","P_sludge","P_effluent",
                                                 "O2_total","CO2","water_m3")), f"mgN/L={1000*x['N_effluent']/x['water_m3']:.0f}",
          f"sludge share N={100*x['N_sludge']/x['N_released']:.1f}% P={100*x['P_sludge']/x['P_released']:.1f}%")
```

Amounts are in kg per 1,000 kg of live salmon unless the name says otherwise.

## Source register

Read on 30 December 2026, in the parts cited. Facts are restated in our own words; no text, table or figure is copied. Page numbers are the printed ones.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | J. Davidson et al., [*Production of market-size North American strain Atlantic salmon … using freshwater*](https://doi.org/10.1016/j.aquaeng.2016.04.007), Aquacultural Engineering 74 (2016); **abstract only** | Feed conversion, weights, losses, maturity | CC BY according to OpenAlex |
| 2 | X. Song et al., [*Life cycle assessment of recirculating aquaculture systems: A case of Atlantic salmon farming in China*](https://doi.org/10.1111/jiec.12845), J. Industrial Ecology 23 (2019) 1077–1086; **abstract only**, [RePEc copy](https://ideas.repec.org/a/bla/inecol/v23y2019i5p1077-1086.html) | Electricity, main contributors | Copyright of the publisher; facts cited |
| 3 | X. Wang et al., [*Discharge of nutrient wastes from salmon farms*](https://www.int-res.com/articles/aei2012/2/q002p267.pdf), Aquaculture Environment Interactions 2 (2012) 267–283 | Balance coefficients, economic feed ratio, Norwegian output | Republication needs consent; facts cited |
| 4 | J. Bregnballe, [*A guide to recirculation aquaculture*](https://www.fao.org/3/cc2390en/cc2390en.pdf), 3rd ed., FAO and Eurofish, 2022 | Water, filters, releases, energy, hazards | CC BY-NC-SA 3.0 IGO; facts cited, nothing adapted |
| 5 | Atlantic Sapphire, [*Q4 2025 trading update*](https://www.inderes.dk/en/releases/atlantic-sapphire-q4-2025-trading-update), 15 January 2026 | Operator, harvest, capacity | Company release; facts cited |
| 6 | FAO, [*The State of World Fisheries and Aquaculture 2024*](https://www.fao.org/3/cd0683en/online/sofia/2024/aquaculture-production.html), aquaculture production, inland section | Pond farming | FAO terms; facts cited |
| 7 | C. E. Boyd, Global Seafood Alliance, [*Oxygen demand of aquaculture feed*](https://www.globalseafood.org/advocate/oxygen-demand-aquaculture-feed/) | Oxygen factors and cross-check | Website terms; facts cited |
| 8 | X. Wang et al., [*Chemical composition and release rate of waste discharge from an Atlantic salmon farm*](https://www.int-res.com/articles/aei2013/4/q004p147.pdf), Aquaculture Environment Interactions 4 (2013) 147–162 | Measured fish composition | Publisher terms; facts cited |
| 9 | J. Heldbo and P. Klee (eds.), [*Rethinking aquaculture to boost resource and production efficiency*](https://www.cityofbelfast.org/DocumentCenter/View/2125), Rethink Water, 2014 | Low electricity case | Terms not stated; facts cited |
| 10 | M. MacLeod et al., [*Quantifying greenhouse gas emissions from global aquaculture*](https://doi.org/10.1038/s41598-020-68231-8), Scientific Reports 10 (2020), section on aquatic N₂O | Nitrous oxide factor | CC BY 4.0 |
| 11 | E. Lien et al., [*The SeaRAS AquaSense System*](https://doi.org/10.3389/fmars.2022.894414), Frontiers in Marine Science 9 (2022) | Hydrogen sulfide in RAS | CC BY 4.0 |
| 12 | US EPA, [*Hydrogen sulfide, acute exposure guideline levels*](https://www.epa.gov/aegl/hydrogen-sulfide-results-aegl-program), AEGL-3 | Danger to people | US government page |
| 13 | UK Health and Safety Executive, [*Oxygen use in the workplace*](https://www.hse.gov.uk/pubns/indg459.pdf), INDG459 | Oxygen hazard | UK Crown copyright; facts cited |
