# Used oil re-refining to base oil

[Issue #805](https://github.com/ChemE-as-Code/process-library/issues/805) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation: model dehydration, vacuum and thin-film distillation, then catalytic hydrofinishing of collected used engine oil.** One tonne of collected oil gives about 707 kg of base oil, 81 kg of asphalt extender, 55 kg of diesel cut, 23 kg of light fuel and 115 kg of water; 19 kg stay unaccounted for. The yields join two patents: a pilot run for the front end [2] and a run at 3,000 kg/h for the back end [3]. The volume yield matches that of US plants in 2018 [1, p. 57].

**ASSUMED** marks our own choices, *calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register). Patents are cited by column and line.

## Routes and products

| Route | Main product | Evidence | Role here |
| --- | --- | --- | --- |
| **Distillation, thin-film evaporation, hydrofinishing** | Base oil | Thin-film evaporation plus polishing is the typical modern US scheme [1, pp. 43, 124]; hydrotreating is one of three polishing options | **Base case** |
| Distillation, solvent extraction | Base oil, API Group I | Lower yield than hydrotreating, sulfur stays too high for Group II [1, p. 127] | Comparison |
| Distillation, clay polishing | Base oil, API Group I | Described as suited to smaller plants [1, p. 127] | Variant, adds spent clay |
| Acid and clay | Base oil | Once dominant, now rare because of its hazardous waste [1, p. 126] | Rejected |
| Distillation only | Vacuum gas oil or marine fuel | About 180 million US gal of feed in 2017 [1, p. 59] | Not re-refining to base oil |

**Commercial scale.** The United States had 13 plants making base stock from used oil in 2019. The two largest, both in Indiana, held about half of the capacity [1, p. 44]. The plants took in 294 million US gal in 2018 and made 215 million [1, p. 57].

## Basis and boundary

- **Feed:** 1 t of mixed used engine oil as collected, at the re-refinery's unloading point.
- **Functional unit (proposed):** 1 t of re-refined base oil in bulk, without additives.
- **Inside:** receipt and filtering, dehydration, gas oil stripping, thin-film distillation, heat soak, alumina guard bed, hydrofinishing, product fractionation, and the fired heaters. The heaters burn the recovered light fuel and natural gas.
- **Outside:** lubricant use, collection, transport to the plant, supply of hydrogen, natural gas and electricity, wastewater and sour-gas treatment, asphalt blending and additive blending.

The light fuel is made and burned inside the gate, so it is **not an output of the plant**. The balance therefore has two accounts: one around the process units, where the light fuel leaves for the heaters, and one at the gate, where its flue gas leaves instead.

### Collection is a separate account

No collection loss, fuel or distance is included in any figure below. The yield counts from oil delivered to the plant, not from oil sold or drained.

| US account, 2018 | Million US gal | Share |
| --- | ---: | ---: |
| Collected | 949 | 69% of used oil generated (*calculated*) |
| Not accounted for at source | 429 | 31% |
| Re-refined to base stock | 294 | 31% of the oil collected |
| Base stock made | 215 | 73% of the re-refinery feed (*calculated*) |

The volumes are from [1, p. 57]. Multiplying the shares gives 16% of generated used oil returned as base stock. That figure describes the national system, so do not use it as a plant yield.

For transport, add a separate module: each 100 km of haul is 141 t·km per tonne of base oil (*calculated*, loaded leg only). The distance, vehicle and transfer losses are **OPEN**.

## Feed specification

The assay is feedstock B, a Canadian motor oil recovered in 1982 [2, Table 1, col. 3 ll. 46–67].

| Property | Feedstock B | Used in the balance |
| --- | ---: | --- |
| Water | 12 vol% | 11.5 wt%, from the pilot run on the same oil |
| Fuel fractions | 15 vol% | 2.3 wt% light fuel; the heavier part goes to the diesel cut |
| Lubricant distillate, SAE 10 cut | 57 vol% | Low case only |
| Residue | 16 vol% | Low case only |
| Density at 15 °C | 0.8996 kg/L | Volume checks only |
| Sulfur | 0.39 wt% | Sulfur account |
| Nitrogen | 550 ppm | – |
| Chlorine / bromine | 2,500 / 340 ppm | Acceptance limit |
| Pb, Zn, Ca, Mg, P | 2,221, 1,025, 1,010, 166, 980 ppm | Contaminant account |
| Sediment | not reported | **OPEN** |

**This oil is dated.** Its lead comes from the era of leaded petrol. A model of a current plant needs a current assay, with sediment, glycol, zinc, calcium, phosphorus and halogens.

## Screening balance

### Input data

- **Dehydration:** the overhead is 13.8 wt% of feedstock B, of which 83% is water and 17% fuels [2, Table 3, col. 5 ll. 34–45].
- **Distillation and hydrotreating:** Example II feeds 3,000 kg/h of dry oil. It gives 120 gas oil, 2,560 condensate and 280 residue, and after hydrotreating 190 diesel and 2,460 base oil [3, table in col. 5 ll. 21–45]. The gas oil is hydrotreated together with the condensate [3, col. 2 ll. 40–51].
- **Product quality:** hydrofinishing lowers sulfur from 0.23 to 0.09–0.10 wt% and nitrogen from 160 to 43–47 ppm, at 284–290 °C and 3.5–5.6 MPa hydrogen [2, Table 13, col. 12 ll. 4–36] over nickel-molybdenum [2, col. 11 ll. 48–50]. The balance uses the midpoints. The product density is 0.8682 kg/L at 15 °C [2, Table 13, col. 12 l. 14].

**ASSUMED:**

- The dehydrated oil of [2] behaves like the dry feed of [3]. That feed was also freed of sludge formers and petrol [3, col. 2 l. 65 to col. 3 l. 3], so any sludge removed first is missing here.
- Sulfur and nitrogen contents of [2] hold for the whole hydrotreater feed and for both of its products.
- Hydrogen enters at the chemical minimum for the sulfur and nitrogen removed. **This is not a make-up rate.** Both patents leave consumption unreported.

The two patents place the heat soak differently: before the thin-film distillation in [2], after it in [3]. We follow [3] for the yields; the position is a design choice still to make.

We chose Example II because its two evaporators leave more residue than Example I, which fits the assays better.

### Account 1: process units

All flows are *calculated* and in kg.

1. Dehydration takes off 114.5 water and 23.5 light fuel. It leaves 862 of dry oil.
2. Distillation leaves 80.5 of extender and sends 770.1 to the hydrotreater. The gap is 11.5.
3. Hydrotreating and fractionation give 706.8 base oil and 54.6 diesel cut. The gap is 8.6.
4. Dividing by 0.7068 gives the flows per tonne of base oil.

| Flow | Per t of oil collected | Per t of base oil |
| --- | ---: | ---: |
| **In:** used oil | 1,000.0 | 1,414.7 |
| **In:** hydrogen, chemical minimum | 0.2 | 0.2 |
| **In:** pretreatment chemicals, alumina, catalyst | **OPEN** | **OPEN** |
| **Total in** | **1,000.2** | **1,415.0** |
| **Out:** re-refined base oil | 706.8 | 1,000.0 |
| **Out:** diesel cut | 54.6 | 77.2 |
| **Out:** asphalt extender (vacuum residue) | 80.5 | 113.8 |
| **Out:** water | 114.5 | 162.0 |
| **Out:** light fuel, to the heaters | 23.5 | 33.2 |
| **Out:** H₂S, to sour-gas treatment | 1.1 | 1.6 |
| **Total out** | **981.0** | **1,387.9** |
| **Residual, in minus out** | **19.2** | **27.1** |

**The residual is real and we leave it open.** It is the gap in the source run, plus the hydrogen, less the H₂S that we could name. It probably holds light ends, vent losses and rounding. We do not spread it over the products.

### Account 2: plant gate

Here the light fuel is internal. Natural gas and the oxygen it takes to burn both fuels come in, and flue gas goes out. The natural gas covers the rest of the heat demand in [Energy](#energy).

| Flow | Per t of oil collected | Per t of base oil |
| --- | ---: | ---: |
| **In:** used oil and hydrogen | 1,000.2 | 1,415.0 |
| **In:** natural gas | 43.2 | 61.1 |
| **In:** oxygen from air | 252.2 | 356.8 |
| **Total in** | **1,295.6** | **1,832.9** |
| **Out:** base oil, diesel cut, extender | 841.9 | 1,191.0 |
| **Out:** water from the process | 114.5 | 162.0 |
| **Out:** H₂S, to sour-gas treatment | 1.1 | 1.6 |
| **Out:** CO₂ in flue gas | 192.5 | 272.3 |
| **Out:** water vapour in flue gas | 126.4 | 178.8 |
| **Total out** | **1,276.4** | **1,805.8** |
| **Residual, in minus out** | **19.2** | **27.1** |

The residual is the same in both accounts, as it must be: combustion is balanced on carbon, hydrogen and oxygen. ASSUMED: complete combustion, light fuel with 86% carbon and 14% hydrogen, natural gas as pure methane. Nitrogen and excess air pass through and are left out.

### Sulfur, metals and hydrogen

- **Sulfur:** 3.90 kg enters. The hydrotreater receives 1.77 and passes 0.72 to its products. The 1.05 removed makes 1.11 kg of H₂S. The remaining 2.13 kg, or 55%, must leave in the extender, the light fuel and the gaps.
- **Metals and phosphorus:** 5.4 kg enters. If all of it stays in the extender, as [2, col. 6 ll. 34–37] says most does, the extender holds 6.7 wt%. The residue measured in [2, Table 8, col. 8 l. 63 to col. 9 l. 11] holds 2.2%. **Our extender flow is probably too low.**
- **Hydrogen:** the chemical minimum is 0.17 kg. The treat gas of the pilot run, 7.5 kmol/m³ [2, Table 13, col. 12 l. 11], would be 13 kg if it passed once without recycle. The real make-up lies between the two and is **OPEN**.
- **Spent solids:** spent alumina and spent catalyst are **OPEN**. The base route makes no spent clay.

### Checks and range

| Case | Base oil, kg/t | Extender, kg/t | Volume yield |
| --- | ---: | ---: | ---: |
| **Base case, Example II of [3]** | **707** | **81** | **73%** |
| Example I of [3] | 693 | 53 | 72% |
| Assay of feedstock B [2] | 545 | 187 | 56% |
| US plants, 2018 [1, p. 57] | – | – | 73% |

- **The assay case is the low end.** It takes the 57 vol% of SAE 10 distillate at 0.8703 kg/L [2, Table 12, col. 11 l. 9], with the residue by difference and the defueling yield of 12.4% [2, Table 3, col. 5 l. 42] read on raw oil (ASSUMED). It uses the hydrotreating yield of [3]. The cut targets one light grade [2, col. 3 ll. 42–45], so heavier base oil stays in the residue.
- **The match with US plants is only a plausibility check.** The water content of the US feed is not stated.
- **The source runs do not close either.** Example I misses 3.0% of its feed and Example II 2.3%. In both, 1.0% goes missing in hydrotreating and fractionation. Hydrogen fed is not reported, so the true gaps are slightly larger.
- **The metals point to a large residue.** The residue of feedstock A holds 9,000 ppm Pb and 4,700 ppm Ca [2, Table 8, col. 9 ll. 6–8], against 2,921 and 1,346 ppm in the oil [2, Table 1, col. 3 ll. 62–65]. Lead, calcium, zinc and phosphorus then imply a residue of 28–32% of the feed by mass, but the assay gives 15 vol%.

**Working range for the base oil yield: 545–707 kg/t.** The base case sits at the top of it.

## Energy

A US government report lists five re-refining techniques without naming them [1, Table 14, p. 76]. We use the medians, 3.2 MJ of heat and 0.24 MJ of electricity per kg of used oil. The source does not say whether the oil is dry; we ASSUME as collected.

| Use | Per t collected | Range in [1] | Per t base oil |
| --- | ---: | ---: | ---: |
| Heat, taken as fuel energy (ASSUMED) | 3,200 MJ | 2,100–4,900 MJ | 4,527 MJ |
| of which light fuel, internal | 1,039 MJ | – | 1,470 MJ |
| of which natural gas, by difference | 2,161 MJ | 1,061–3,861 MJ | 3,057 MJ |
| Electricity | 67 kWh | 36–258 kWh | 94 kWh |
| Hydrogen make-up | **OPEN**, 0.2–13 kg | – | **OPEN**, 0.2–19 kg |
| Steam, separate from heat | **OPEN** | – | **OPEN** |

- **Internal fuel:** US plants may burn the recovered light distillate in their own heaters or sell it [1, p. 125]. We ASSUME that all of it is burned.
- **Heating values:** light fuel 44.3 MJ/kg, the IPCC default for motor gasoline held in `chemicals/chemicals.yaml`, and natural gas 50.0 MJ/kg as methane (ASSUMED).
- **Plausibility:** warming the oil to 320 °C, boiling the water and evaporating the distillates takes about 1.1 GJ/t without heat recovery (*calculated*, ASSUMED properties). The median is three times that, so heat recovery and vacuum steam need a real design.
- **Direct CO₂:** about 192 kg/t collected, or 272 kg/t base oil, as in account 2. The light fuel gives 74 kg and natural gas 119 kg. Any light ends hidden in the residual would add to it if burned. Electricity and hydrogen supply are not in it.

## Allocation

- **Used oil enters free of burden.** Under the [cut-off rule](../system-model.md#3-wastes-recyclables-and-energy-recovery), the recycler carries the treatment. Collection therefore belongs to the re-refined oil's life cycle, as its own module outside this gate.
- **Light fuel burned on site** is internal and gets no burden. Its flue gas belongs to the products.
- **Base oil, diesel cut and asphalt extender** share the burden. `lube-base-oils-1` allocates by energy, so do the same for a like-for-like comparison.

| Product | By energy | By mass |
| --- | ---: | ---: |
| Base oil | 83.5% | 84.0% |
| Diesel cut | 6.9% | 6.5% |
| Asphalt extender | 9.6% | 9.6% |

Heating values are the registry defaults: base oil 40.2, diesel cut 43.0 and extender 40.4 MJ/kg, the last as vacuum residue (ASSUMED). Energy and mass agree within a point. Extender is not a fuel, so the [price test](../system-model.md#2-multi-functionality) may apply instead. Prices for the extender are **OPEN**. If no buyer takes it, it becomes a waste.

## Library interfaces

### Against virgin base oil

| | This brief | [`lube-base-oils-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lube-base-oils-1) |
| --- | --- | --- |
| Feed | Collected used oil, free of burden | Vacuum gas oil, linked to `refinery-distillation-1` |
| Chemistry | Separation and mild hydrofinishing | Hydrocracking, isodewaxing, hydrofinishing |
| Base oil per t of feed | 707 kg | 499 kg |
| Co-products | Diesel cut, asphalt extender | Middle distillate, naphtha, LPG, off-gas |
| Fuel, power and hydrogen per t base oil, before allocation | 4.5 GJ, 94 kWh, hydrogen **OPEN** | 2.1 GJ, 120 kWh, 52 kg |
| Grade | **Not shown to be Group II** | API Group II |

The energy rows are not a ranking. Allocation, steam and the crude oil chain are left out of both columns.

**The grades differ.** The patent product has 0.09–0.10 wt% sulfur and 83% saturates [2, Table 13, col. 12 ll. 19 and 26]. The slug `lubricant-base-oil` requires at most 0.03% and at least 90%. Do not give this product that slug without a Group II assay. US plants are reported to make mainly Groups I and II [1, p. 124].

### Links

| Flow | Existing entry | What a Tier 1 or 2 entry would do |
| --- | --- | --- |
| Used oil | `waste-oil`; `lubricants-1` sends 2.0 kg/t to re-refining | Give that waste a real destination. It stays a cut-off, with no credit |
| Hydrogen | `hydrogen-1` | Link the make-up once it is measured |
| Hydrofinishing | `hydrotreating-1` | Reuse the structure only. That unit treats gas oil at 6.5 MPa, not lubricant distillate with phosphorus and halogens |
| Sour gas | `sulfur-recovery-1` | Likely too large for 1 kg/t of H₂S; local scrubbing is the first option |
| Rejected oil or residue | `waste-incineration-1` | **Not a direct fit:** it burns municipal waste. The open activity `incineration-c90` already covers used oil |
| Lubricant supply | `lube-oil` in `lci/mappings.yaml`, linked to `lube-base-oils-1` | Keep it. Re-refined oil would be an alternative supply, not a replacement |
| Screening proxy | `lube-oil` in `lci/open/fuels-waste.yaml` | Already superseded; keep for comparison |
| Coverage gap | `waste-oil-used-regeneration`, uncovered | A Tier 1 entry would close it |

Proposed new slugs are `re-refined-base-oil` and `asphalt-extender`. This brief adds none.

## Hazards and emissions

- **Halogens.** US rules presume that used oil above 1,000 ppm total halogens was mixed with hazardous waste, unless shown otherwise [4, §279.10(b)(1)(ii)]. Feedstock B exceeds this. Test every load before unloading (our judgement).
- **Acid and salts.** Halides form HCl and HBr in the hydrotreater [2, col. 10 ll. 28–32]. The guard bed must remove them first. Ammonium salts can then foul the cold end (our judgement).
- **Fouling.** Without a heat soak before the thin-film distillation, the adsorbent bed plugged after about 200 hours [2, col. 12 ll. 49–53].
- **Hot oil under vacuum.** Air leaking into equipment at 320–345 °C [3, col. 5 ll. 24–30] can ignite the oil (our judgement).
- **Asphalt extender.** It concentrates the metals. A blend with about 8 vol% residue still met a paving asphalt specification [2, col. 8 ll. 54–59]. US used oil rules exempt it only when it is a feedstock for asphalt products [4, §279.10(e)(4)].
- **PCBs.** They need separate acceptance limits and tests; feedstock B held 0.4 ppm [2, Table 1, col. 3 l. 61].
- **Air and water.** The H₂S goes to treatment outside the gate; burned untreated, it would give 2.1 kg SO₂ per tonne collected (*calculated*). Sulfur in the light fuel is not known, so its SO₂ is **OPEN**. Other stack emissions and the load of the process water, with possible glycol, are **OPEN**.

## Open points

| Missing | Why it matters |
| --- | --- |
| Feed, product and residue assays from one current campaign | Replaces yields and an assay from different sources |
| Metered hydrogen make-up and purge | Neither patent reports it; we only have bounds |
| Extender yield: 5% to 19% of the oil collected | Largest open mass split, and it carries the metals |
| The 2% that the source run does not account for | Light ends would be fuel and CO₂, oil losses would be yield |
| Energy by carrier, with steam and vacuum system | The source gives only heat and electricity |
| Pretreatment chemicals, alumina, catalyst life | Consumables and hazardous waste are absent |
| Saturates, sulfur and viscosity index of the product | Decides the grade, and what it can replace |
| Extender price and outlet | Decides co-product or waste |
| Collection distance and losses | Needed for the separate collection module |

**Next deliverable:** a block flow diagram with stream table for one plant with a current assay. A person should first settle the priority: the issue says P1, a later comment P3.

<details>
<summary>Script for the calculated values</summary>

```python
# kg per tonne of used oil as collected; source numbers as in the register
feed = 1000.0
# front end: US 4,512,878, Table 3, col. 5 ll. 34-45
ovh = 0.138*feed
water, light = 0.83*ovh, 0.17*ovh
dry = feed - ovh
# back end: US 4,941,967, table in col. 5 ll. 21-45 (kg/h): feed, gas oil, condensate, residue, diesel, base oil
runs = {"I": (5000, 410, 4180, 310, 520, 4020), "II": (3000, 120, 2560, 280, 190, 2460)}
for n, (f, g, c, r, d, b) in runs.items():
    print(f"Ex. {n}: base {dry*b/f:.1f} diesel {dry*d/f:.1f} extender {dry*r/f:.1f}; gap distillation {(f-g-c-r)/f:.1%} hydrotreating {(g+c-d-b)/f:.1%} all {(f-r-d-b)/f:.1%}")
f, g, c, r, d, b = runs["II"]
base, diesel, ext, htin = (dry*x/f for x in (b, d, r, g + c))
gap1, gap2 = dry*(f - g - c - r)/f, dry*(g + c - d - b)/f
# sulfur, nitrogen, metals: US 4,512,878, Table 1 (col. 3) and Table 13 (col. 12)
s_in, s_out, dens = 0.0023*htin, 0.00095*(base + diesel), 0.8682
s_rem = s_in - s_out
n_rem = 160e-6*htin - 45e-6*(base + diesel)
h2s = s_rem*34.08/32.06
h2 = s_rem/32.06*2*2.016 + n_rem/14.007*3*2.016                  # chemical minimum, not a make-up
metals = (2221 + 1025 + 1010 + 166 + 980)*1e-3
print(f"S to HT {s_in:.2f} out {s_out:.2f} removed {s_rem:.2f} H2S {h2s:.2f} rest {3.9-s_in:.2f} = {(3.9-s_in)/3.9:.0%}")
print(f"H2 minimum {h2:.2f}; treat gas once through {htin/870.3*7.5*2.016:.1f}; metals+P {metals:.2f} = {metals/ext:.1%} of extender, measured {(9000+1100+4700+4100+3544)/1e4:.1f}%")
print("residue implied by feed A", [round(x/y, 3) for x, y in ((2921, 9000), (1346, 4700), (1229, 4100), (1125, 3544))])
# account 1, process streams
def show(name, ins, outs):
    print(name)
    for k, v in [*ins.items(), ("SUM IN", sum(ins.values())), *outs.items(), ("SUM OUT", sum(outs.values())), ("RESIDUAL", sum(ins.values()) - sum(outs.values()))]:
        print(f"  {k:16s}{v:8.1f}{v/base*1000:9.1f}")
prod = {"base oil": base, "diesel": diesel, "extender": ext, "process water": water}
show("process", {"used oil": feed, "hydrogen": h2}, {**prod, "light fuel": light, "H2S": h2s})
print(f"  gaps: distillation {gap1:.1f} hydrotreating {gap2:.1f}")
# energy, MJ, and account 2, gate with combustion (light fuel 86% C, 14% H; natural gas as CH4 at 50.0 MJ/kg; all ASSUMED)
heat, el = 3200, 240
own = light*44.3
gas = (heat - own)/50.0
C, H = 0.86*light + gas*12.011/16.043, 0.14*light + gas*4.032/16.043
co2, h2o = C*44.01/12.011, H*18.015/2.016
o2 = co2 + h2o - light - gas
show("gate", {"used oil": feed, "hydrogen": h2, "natural gas": gas, "oxygen": o2}, {**prod, "H2S": h2s, "CO2": co2, "H2O flue": h2o})
print(f"oxygen check {C/12.011*31.998 + H/4.032*31.998:.1f}")
own_co2 = 0.86*light*44.01/12.011
print(f"own fuel {own:.0f} gas {heat-own:.0f} MJ ({(2100-own):.0f}-{4900-own:.0f}); el {el/3.6:.0f} kWh; CO2 own {own_co2:.0f} gas {co2-own_co2:.0f}")
print(f"per t base: heat {heat/base*1e3:.0f} own {own/base*1e3:.0f} gas {(heat-own)/base*1e3:.0f} el {el/3.6/base*1e3:.0f} CO2 {co2/base*1e3:.0f} haul {100/base*1e3:.0f} t.km")
print(f"heat floor {water*(4.19*85+2257)/1000 + dry*2.4*305/1000 + htin*0.2:.0f}")
# checks
print(f"volume yield {base/dens/(feed/0.8996):.1%} (I {dry*4020/5000/dens/(feed/0.8996):.1%}), US 2018 {215/294:.1%}")
dist = 0.57*0.8703/0.8996*feed
print(f"assay case: distillate {dist:.0f} residue {dry-124-dist:.0f} base {dist*(b+d)/(g+c):.0f} vol {dist*(b+d)/(g+c)/dens/(feed/0.8996):.0%}")
print("collection 2018", 949/(949+429), 294/949, 215/(949+429))
print("virgin per t base", [round(x/0.499, 1) for x in (1057, 60, 25.8)])
# allocation, MJ/kg from chemicals/chemicals.yaml
e, m = {"base": base*40.2, "diesel": diesel*43.0, "extender": ext*40.4}, {"base": base, "diesel": diesel, "extender": ext}
print({k: (round(100*e[k]/sum(e.values()), 1), round(100*m[k]/sum(m.values()), 1)) for k in e})
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words; no table, figure or text is copied. Page numbers are the printed ones. Column and line numbers were read from the page images of the patents; lines inside tables are counted against the printed margin numbers, to within about a line.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | US Department of Energy (2020), [Used Oil Management and Beneficial Reuse Options](https://www.energy.gov/sites/default/files/2020/12/f81/Used%20Oil%20Management%20and%20Beneficial%20Reuse%20Options%20to%20Address%20Section%201.%20E....pdf) | Pages 43–44, 57, 59, 76 and 124–127 | Report of a US federal department to Congress, public domain in the US (17 U.S.C. 105); third-party data inside it (market data, Table 14) used as facts only |
| 2 | [US 4,512,878 A](https://patents.google.com/patent/US4512878A/en), Used oil re-refining (1985) | Tables 1, 3, 8, 12 and 13; cols. 3, 5, 6 and 8–12, lines as cited | Published US patent, expired, no copyright notice seen; facts only |
| 3 | [US 4,941,967 A](https://patents.google.com/patent/US4941967A/en), Process for re-refining spent lubeoils (1990) | Col. 2 ll. 40–51 and 65–68, col. 3 ll. 1–3, table in col. 5 ll. 21–45 | As 2 |
| 4 | [40 CFR Part 279](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-I/part-279), Standards for the management of used oil | §279.10(b)(1)(ii) and (e)(4), version of 2026-12-22 | US federal regulation, public domain |

**Not used.** ORNL/TM-2009/093, a laboratory report by the contractor UT-Battelle, states no open licence or public-domain status. An earlier draft built its yields and hydrogen on it; no value from it remains. The [Turkish re-refinery analysis](https://www.tandfonline.com/doi/abs/10.1080/15567036.2018.1550537) named in the issue was not read. Ullmann, *Lubricants, 10. Disposal, Recycling, and Safety Aspects*, is a licensed pointer only; it was not accessed. Published life cycle studies by IFEU and by ERM for API hold input and output data per technique, but we found no open licence and use no value from them directly. Table 14 of [1] is a third party's compilation that draws on them.
