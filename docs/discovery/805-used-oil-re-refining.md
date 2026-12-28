# Used oil re-refining to base oil

[Issue #805](https://github.com/ChemE-as-Code/process-library/issues/805) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation: model dehydration, vacuum and thin-film distillation, then catalytic hydrofinishing of collected used engine oil.** One tonne of collected oil gives about 650 kg of base oil, 140 kg of asphalt extender, 65 kg of diesel cut, 45 kg of light fuel and 100 kg of water. The yields come from the original Mohawk process, which ran in three North American plants by 1991 [1, p. 24].

**ASSUMED** marks our own choices, *calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register).

## Routes and products

| Route | Main product | Evidence | Role here |
| --- | --- | --- | --- |
| **Distillation, thin-film evaporation, hydrofinishing** | Base oil | Mohawk process in three plants making nearly 100,000 t/yr together in 1991 [1, p. 24] | **Base case** |
| Distillation, solvent extraction, hydrotreating of the extract | Two base oil grades | Planned 1,500 bbl/d plant, tested at pilot scale [1, pp. 27–30] | Energy and hydrogen comparison |
| Distillation, clay polishing | Base oil, API Group I | Described as suited to smaller plants [2, p. 127] | Variant, adds spent clay |
| Acid and clay | Base oil | Once dominant, now rare because of its hazardous waste [2, p. 126] | Rejected |
| Distillation only | Vacuum gas oil or marine fuel | About 180 million US gal of feed in 2017 [2, p. 59] | Not re-refining to base oil |

**Commercial scale.** The United States had 13 plants making base stock from used oil. They took in 294 million US gal in 2018 and made 215 million [2, pp. 5–6, 57]. The largest plant listed in 2009 was Safety-Kleen's in East Chicago, at 70 million US gal/yr of base oil [1, Table 3.6].

## Basis and boundary

- **Feed:** 1 t of mixed used engine oil as collected, at the re-refinery's unloading point.
- **Functional unit (proposed):** 1 t of re-refined base oil in bulk, without additives.
- **Inside:** receipt and filtering, dehydration, fuel stripping, heat soak, thin-film distillation, alumina guard bed, hydrofinishing, product fractionation, and burning of the light ends on site.
- **Outside:** lubricant use, collection, transport to the plant, hydrogen production, wastewater and sour-gas treatment, asphalt blending and additive blending.

### Collection is a separate account

No collection loss, fuel or distance is included in any figure below. The yield counts from oil delivered to the plant, not from oil sold or drained.

| US account, 2018 | Million US gal | Share |
| --- | ---: | ---: |
| Collected | 949 | 69% of used oil generated (*calculated*) |
| Not accounted for at source | 429 | 31% |
| Re-refined to base stock | 294 | 31% of the oil collected |
| Base stock made | 215 | 73% of the re-refinery feed (*calculated*) |

The volumes are from [2, p. 57]. Multiplying the shares gives 16% of generated used oil returned as base stock. That figure describes the national system, so do not use it as a plant yield.

For transport, add a separate module: each 100 km of haul is 154 t·km per tonne of base oil (*calculated*, loaded leg only). The distance, vehicle and transfer losses are **OPEN**.

## Feed specification

The assay is feedstock B, a Canadian motor oil recovered in 1982 [3, Table 1, col. 3 ll. 46–66].

| Property | Feedstock B | Used in the balance |
| --- | ---: | --- |
| Water | 12 vol% | 10%, from the yield source [1] |
| Fuel fractions | 15 vol% | 10% petrol and diesel cuts, from [1] |
| Lubricant distillate, SAE 10 cut | 57 vol% | – |
| Residue | 16 vol% | 14% asphalt extender, from [1] |
| Density at 15 °C | 0.8996 kg/L | Volume checks only |
| Sulfur | 0.39 wt% | Sulfur account |
| Nitrogen | 550 ppm | – |
| Chlorine / bromine | 2,500 / 340 ppm | Acceptance limit |
| Pb, Zn, Ca, Mg, P | 2,221, 1,025, 1,010, 166, 980 ppm | Contaminant account |
| Sediment | not reported | **OPEN** |

**This oil is dated.** Its lead comes from the era of leaded petrol. A model of a current plant needs a current assay, with sediment, glycol, zinc, calcium, phosphorus and halogens.

## Screening balance

### Input data

- **Yields:** water 10, petrol 4, diesel 6, asphalt 14, fuel gas 0.5, second diesel cut 0.5 and base oil 65, in percent of the feedstock [1, Table 3.7]. The report calls them approximate and adapts them from a book we did not read.
- **Hydrofinishing:** sulfur falls from 0.23 to 0.09–0.10 wt% and nitrogen from 160 to 43–47 ppm, at 284–290 °C and 3.5–5.6 MPa hydrogen over nickel-molybdenum [3, Table 13, col. 12]. The balance uses the midpoints.

**ASSUMED:**

- The percentages in [1] are by mass; the source does not say.
- The assay of [3] applies to the feed behind the yields of [1].
- Hydrogen make-up is 3.4 kg per tonne collected. This transfers the hydrogen energy planned for a different route [1, Table 5.2], read at 120 MJ/kg and with dry oil at 0.88 kg/L. Read at the higher heating value it is 2.8 kg.

### Arithmetic

All flows are *calculated* and in kg.

1. Dehydration and stripping remove 100 water, 40 petrol cut and 60 diesel cut. They leave 800 of stripped oil.
2. Thin-film distillation leaves 140 of extender. The distillate is 660.
3. Hydrofinishing and fractionation turn 660 of distillate into 650 base oil, 5 diesel cut and 5 fuel gas.
4. Dividing by 0.65 gives the flows per tonne of base oil.

| Flow | Per t of oil collected | Per t of base oil |
| --- | ---: | ---: |
| **In:** used oil | 1,000.0 | 1,538.5 |
| **In:** hydrogen (ASSUMED) | 3.4 | 5.2 |
| **In:** pretreatment chemicals, alumina, catalyst | **OPEN** | **OPEN** |
| **Total in** | **1,003.4** | **1,543.6** |
| **Out:** re-refined base oil | 650.0 | 1,000.0 |
| **Out:** diesel cut | 65.0 | 100.0 |
| **Out:** asphalt extender (vacuum residue) | 140.0 | 215.4 |
| **Out:** petrol cut, burned on site | 40.0 | 61.5 |
| **Out:** fuel gas with H₂S, burned on site | 5.0 | 7.7 |
| **Out:** water | 100.0 | 153.8 |
| **Total out** | **1,000.0** | **1,538.5** |
| **Residual, in minus out** | **3.4** | **5.2** |

**The small residual is not evidence of a good balance.** The published percentages are rounded and already add up to 100, without hydrogen or chemicals. The residual is simply the hydrogen we added. We leave it open and do not spread it over the products.

### Sulfur, metals and hydrogen

- **Sulfur:** 3.90 kg enters. The hydrofinisher receives 1.52 and passes 0.62 to the base oil. The 0.90 removed makes 0.96 kg of H₂S. The remaining 2.38 kg, or 61%, must leave in the extender and light cuts. The extraction route puts 40.8% of its sulfur in the extender alone [1, p. 29].
- **Metals and phosphorus:** 5.4 kg enters. If all of it stays in the extender, as [3, col. 6] says most does, the extender holds 3.9 wt%.
- **Hydrogen floor:** removing that sulfur and nitrogen takes only 0.15 kg of hydrogen. The other 3.2 kg would cover saturation, dissolved gas and purge. No measured consumption was found.
- **Spent solids:** spent alumina and spent catalyst are **OPEN**. The base route makes no spent clay.

### Checks against plant and patent data

| Quantity | This balance | Other data | Reading |
| --- | ---: | ---: | --- |
| Base oil, volume yield on feed | 67% | 73%, US plants in 2018 [2, p. 57] | We are lower. The water content of the US feed is not stated |
| Base oil, mass yield on dry, petrol-free oil | 75.6% | 80.4% and 82.0% [4, col. 5 table] | We are lower. That feed was also freed of sludge formers |
| Base oil, mass yield on dry oil | 72.2% | 74.2%, planned extraction plant [1, pp. 29–30] | Close, but a different route |
| Extender on dry, petrol-free oil | 16.3% | 6.2% and 9.3% [4] | **Unresolved.** Feed and cut point differ |
| Lubricant distillate on dry oil | 73.3 wt% | 65 vol% [3, Table 1] | That cut targets one light grade |

**The independent patent runs do not close either.** They report whole flow rates, so their gaps are real:

| US 4,941,967 [4] | Example I | Example II |
| --- | ---: | ---: |
| Feed, kg/h | 5,000 | 3,000 |
| Base oil + diesel + residue, kg/h | 4,020 + 520 + 310 | 2,460 + 190 + 280 |
| **Missing, share of feed** | **3.0%** | **2.3%** |
| of which in distillation | 2.0% | 1.3% |
| of which in hydrotreating and fractionation | 1.0% | 1.0% |

Hydrogen fed is not reported, so the true gaps are slightly larger.

**The assay source has its own mismatch.** Its residue holds 9,000 ppm Pb and 4,700 ppm Ca, against 2,921 and 1,346 ppm in feedstock A [3, Tables 1 and 8]. Lead, calcium, zinc and phosphorus then imply a residue of 28–32% of the feed by mass, but the assay gives 15 vol%. The residue and assay may not come from one closed run.

**Working range for the base oil yield: 650–705 kg/t.** The top end applies Example II of [4] to our 860 kg of dry, petrol-free oil.

## Energy

A US government report lists five re-refining techniques without naming them [2, Table 14, p. 76]. We use the medians, 3.2 MJ of heat and 0.24 MJ of electricity per kg of used oil. The source does not say whether the oil is dry; we ASSUME as collected.

| Use | Per t collected | Range in [2] | Per t base oil |
| --- | ---: | ---: | ---: |
| Heat, taken as fuel energy (ASSUMED) | 3,200 MJ | 2,100–4,900 MJ | 4,923 MJ |
| of which petrol cut and fuel gas | 2,020 MJ | – | 3,107 MJ |
| of which natural gas, by difference | 1,180 MJ | 80–2,880 MJ | 1,816 MJ |
| Electricity | 67 kWh | 36–258 kWh | 103 kWh |
| Hydrogen (ASSUMED) | 3.4 kg | – | 5.2 kg |
| Steam, separate from heat | **OPEN** | – | **OPEN** |

- **Heating values:** petrol cut 44.3 and fuel gas 49.5 MJ/kg, the IPCC defaults held in `chemicals/chemicals.yaml`.
- **Plausibility:** warming the oil to 320 °C, boiling the water and evaporating the distillates takes about 1.1 GJ/t without heat recovery (*calculated*, ASSUMED properties). The median is three times that, so heat recovery and vacuum steam need a real design.
- **Second source:** the planned extraction plant needs 2.0 GJ per tonne of dry oil in its two heaters and covers 1.5 GJ with its own light gas (*calculated* from [1, Table 5.2]). It hydrotreats only part of the oil.
- **Direct CO₂:** about 207 kg/t collected, or 318 kg/t base oil. Own fuel gives 140 kg and natural gas 66 kg (*calculated*). Factors: petrol cut 86% carbon (ASSUMED), gas 57.6 and 56.1 kg/GJ, the IPCC defaults cited in `refinery-distillation-1` and `lci/open/heat.yaml`. Electricity and hydrogen supply are not in it.

## Allocation

- **Used oil enters free of burden.** Under the [cut-off rule](../system-model.md#3-wastes-recyclables-and-energy-recovery), the recycler carries the treatment. Collection therefore belongs to the re-refined oil's life cycle, as its own module outside this gate.
- **Light cuts burned on site** are internal fuel, not products.
- **Base oil, diesel cut and asphalt extender** share the burden. `lube-base-oils-1` allocates by energy, so do the same for a like-for-like comparison.

| Product | By energy | By mass |
| --- | ---: | ---: |
| Base oil | 75.6% | 76.0% |
| Diesel cut | 8.1% | 7.6% |
| Asphalt extender | 16.4% | 16.4% |

The extender is counted at 40.4 MJ/kg, the registry value for vacuum residue (ASSUMED). Energy and mass agree within a point. Extender is not a fuel, so the [price test](../system-model.md#2-multi-functionality) may apply instead. Prices for the extender are **OPEN**. If no buyer takes it, it becomes a waste.

## Library interfaces

### Against virgin base oil

| | This brief | [`lube-base-oils-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lube-base-oils-1) |
| --- | --- | --- |
| Feed | Collected used oil, free of burden | Vacuum gas oil, linked to `refinery-distillation-1` |
| Chemistry | Separation and mild hydrofinishing | Hydrocracking, isodewaxing, hydrofinishing |
| Base oil per t of feed | 650 kg | 499 kg |
| Co-products | Diesel cut, asphalt extender | Middle distillate, naphtha, LPG, off-gas |
| Fuel, power and hydrogen per t base oil, before allocation | 4.9 GJ, 103 kWh, 5.2 kg | 2.1 GJ, 120 kWh, 52 kg |
| Grade | **Not shown to be Group II** | API Group II |

The energy rows are not a ranking. Allocation, steam and the crude oil chain are left out of both columns.

**The grades differ.** The patent product has 0.09–0.10 wt% sulfur and 83% saturates [3, Table 13]. The slug `lubricant-base-oil` requires at most 0.03% and at least 90%. Do not give this product that slug without a Group II assay. US plants are reported to make mainly Groups I and II [2, p. 124].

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

- **Halogens.** US rules presume that used oil above 1,000 ppm total halogens was mixed with hazardous waste, unless shown otherwise [5, §279.10(b)(1)(ii)]. Feedstock B exceeds this. Test every load before unloading (our judgement).
- **Acid and salts.** Halides form HCl and HBr in the hydrotreater [3, col. 10]. The guard bed must remove them first. Ammonium salts can then foul the cold end (our judgement).
- **Fouling.** Without heat soak, the adsorbent bed plugged after about 200 hours [3, col. 12].
- **Hot oil under vacuum.** Air leaking into equipment at 300–345 °C can ignite the oil (our judgement).
- **Asphalt extender.** It concentrates the metals. US used oil rules exempt it only when it is a feedstock for asphalt products [5, §279.10(e)(4)].
- **PCBs.** They need separate acceptance limits and tests; feedstock B held 0.4 ppm [3, Table 1].
- **Air and water.** Burning the H₂S untreated gives 1.8 kg SO₂ per tonne collected (*calculated*). Other stack emissions and the load of the process water, with possible glycol, are **OPEN**.

## Open points

| Missing | Why it matters |
| --- | --- |
| Feed, product and residue assays from one current campaign | Replaces yields and an assay from different sources |
| Metered hydrogen make-up and purge | Our figure comes from another route |
| Extender yield: 6% or 16% | Largest open mass split, and it carries the metals |
| Energy by carrier, with steam and vacuum system | The source gives only heat and electricity |
| Pretreatment chemicals, alumina, catalyst life | Consumables and hazardous waste are absent |
| Saturates, sulfur and viscosity index of the product | Decides the grade, and what it can replace |
| Extender price and outlet | Decides co-product or waste |
| Collection distance and losses | Needed for the separate collection module |

**Next deliverable:** a block flow diagram with stream table for one plant with a current assay. A person should first settle the priority: the issue says P1, a later comment P3.

<details>
<summary>Script for the calculated values</summary>

```python
# kg per tonne of used oil as collected; sources in the text
feed = 1000.0
out = {"Re-refined base oil": 650, "Diesel cut": 60 + 5, "Asphalt extender": 140, "Petrol cut": 40, "Fuel gas": 5, "Water": 100}
base = out["Re-refined base oil"]
# hydrogen: energy per year [2, Table 5.2] over 23 million US gal/yr of dry oil
dry_t = 23e6*3.785412*0.88/1000                                  # t/yr, density ASSUMED
h2 = 3.25e10*1055.056e-6/120.0/dry_t*(1 - out["Water"]/feed)  # Btu to MJ, LHV; kg per t collected
total = sum(out.values())
print(f"H2 {h2:.2f} (HHV {h2*120/141.8:.2f})  out {total}  residual {feed + h2 - total:.2f}")
for n, v in [("used oil", feed), ("hydrogen", h2)] + list(out.items()) + [("sum out", total), ("residual", feed + h2 - total)]:
    print(f"  {n:22s}{v:8.1f}{v/base*1000:9.1f}")
# contaminants, feedstock B of [3]
htin = base + 5 + 5                                              # hydrotreater feed
s_in, s_out = htin*0.0023, base*0.00095
s_rem = s_in - s_out
n_rem = htin*160e-6 - base*45e-6
h2min = s_rem/32.06*2*2.016 + n_rem/14.007*3*2.016
metals = (2221 + 1025 + 1010 + 166 + 980)*1e-3
print(f"S feed 3.90 to HT {s_in:.2f} base {s_out:.2f} removed {s_rem:.2f} H2S {s_rem*34.08/32.06:.2f} rest {3.9 - s_in:.2f} = {(3.9 - s_in)/3.9:.0%}  SO2 {s_rem*64.06/32.06:.2f}")
print(f"H2 floor {h2min:.3f}; metals+P {metals:.2f} kg = {metals/140:.1%} of extender")
print("residue implied by feed A tie elements", [round(a/b, 3) for a, b in ((2921, 9000), (1346, 4700), (1229, 4100), (1125, 3544))])
# checks
print("feed B density closure: residue density", (0.8996 - 0.12*0.999 - 0.15*0.82 - 0.57*0.8703)/0.16)
print("water in B wt%", 12*0.999/0.8996, "dewatering overhead", 13.8*0.83)
for n, f, g, c, r, d, b in (("I", 5000, 410, 4180, 310, 520, 4020), ("II", 3000, 120, 2560, 280, 190, 2460)):
    print("US 4,941,967", n, "distillation gap", (f - g - c - r)/f, "hydro gap", (g + c - d - b)/f, "overall", (f - r - d - b)/f, "base", b/f, "residue", r/f, "diesel", d/f)
print("this case, dry and petrol-free: base", base/860, "extender", 140/860, "diesel", 65/860, " dry", base/900)
print("vol yield", base/0.868/(feed/0.8996), "DOE", 215/294, "ReGen", 50.1 + 24.1, "patent B dry LV", 57/88)
# energy, MJ per t collected
el, heat = 240, 3200
own = 40*44.3 + 5*49.5
gas = heat - own
co2 = 40*0.86*44.01/12.011 + 5*49.5*0.0576 + gas*0.0561
print(f"own {own:.0f} gas {gas:.0f} kWh {el/3.6:.0f} range {130/3.6:.0f}-{930/3.6:.0f}; co2 {co2:.0f} (own {co2 - gas*0.0561:.0f} gas {gas*0.0561:.0f}); per t base heat {heat/.65:.0f} gas {gas/.65:.0f} kWh {el/3.6/.65:.0f} co2 {co2/.65:.0f}")
print("low/high gas", max(0, 2100 - own), 4900 - own)
print("floor", 100*(4.19*85 + 2257)/1000, 900*2.4*305/1000, 765*0.2)
print("ReGen MJ/t dry", (1.28e11 + 1.74e10)*1055.056e-6/dry_t, "own light gas", 1.06e11*1055.056e-6/dry_t, "h/yr", 1.454e11/18.4e6, "dry t", dry_t)
print("virgin per t base", [round(x/0.499, 1) for x in (1057, 60, 25.8)])
# allocation
lhv = {"Re-refined base oil": 40.2, "Diesel cut": 43.0, "Asphalt extender": 40.4}
e = {k: out[k]*v for k, v in lhv.items()}; m = {k: out[k] for k in lhv}
print({k: (round(100*e[k]/sum(e.values()), 1), round(100*m[k]/sum(m.values()), 1)) for k in lhv})
print("collection 2018", 949/(949 + 429), 294/949, 215/(949+429), "tkm/100km", 100/0.65)
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words; no table, figure or text is copied. Page numbers are the printed ones.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | Compere, Griffith (2009), [Third-Party Evaluation of PetroTex Hydrocarbons, LLC., ReGen Lubricating Oil Re-Refining Process](https://info.ornl.gov/sites/publications/files/Pub14923.pdf), ORNL/TM-2009/093 | Pages 24, 27–30 and 37; Tables 3.6, 3.7 and 5.2 | US government-sponsored laboratory report; no open licence found, facts only. Table 3.7 is itself adapted from Audibert (2006), not read |
| 2 | US Department of Energy (2020), [Used Oil Management and Beneficial Reuse Options](https://www.energy.gov/sites/default/files/2020/12/f81/Used%20Oil%20Management%20and%20Beneficial%20Reuse%20Options%20to%20Address%20Section%201.%20E....pdf) | Pages 5–6, 57, 59, 76 and 124–127 | US federal work, public domain; third-party data inside it (market data, Table 14) used as facts only |
| 3 | [US 4,512,878 A](https://patents.google.com/patent/US4512878A/en), Used oil re-refining | Tables 1, 8, 12 and 13; cols. 3, 6, 9–12 | US patent, facts only |
| 4 | [US 4,941,967 A](https://patents.google.com/patent/US4941967A/en), Process for re-refining spent lubeoils | Table, col. 5 ll. 21–45 | US patent, facts only |
| 5 | [40 CFR Part 279](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-I/part-279), Standards for the management of used oil | §279.10(b)(1)(ii) and (e)(4), version of 2026-12-22 | US federal regulation, public domain |

**Not used.** The [Turkish re-refinery analysis](https://www.tandfonline.com/doi/abs/10.1080/15567036.2018.1550537) named in the issue was not read. Ullmann, *Lubricants, 10. Disposal, Recycling, and Safety Aspects*, is a licensed pointer only; it was not accessed. Published life cycle studies by IFEU and by ERM for API hold input and output data per technique, but we found no open licence and use no value from them directly. Table 14 of [2] is a third party's compilation that draws on them.
