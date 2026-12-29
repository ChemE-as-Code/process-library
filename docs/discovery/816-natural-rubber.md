# Natural rubber: collection station to 60% latex concentrate

[Issue #816](https://github.com/ChemE-as-Code/process-library/issues/816) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model centrifuged latex concentrate at 60% dry rubber content (DRC), low-ammonia grade, with skim crepe rubber as co-product.** The boundary starts at the collection station. The factory inventory comes from three audited factories in Sri Lanka [1]; the station's ammonia dose and the split of water from non-rubber solids come from other sources and are marked. The scale reference is Thailand, where Sri Trang runs nine latex concentrate plants [2].

**ASSUMED** marks our own choices, *Calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register).

**Why concentrate first.** One open-licence study gives rubber, chemicals, water, power, by-product and waste for the same three factories, and its rubber balance closes [1]. For smoked sheet and block rubber we found single figures but no such set.

## Basis and boundary

- **Functional unit:** 1 t of dry rubber contained in latex concentrate. It is sold as 1,652 kg of liquid, so 652 kg of water, non-rubber solids and ammonia are carried along and never counted as product.
- **Two bases, never mixed.** "Per t DRC" means per tonne of dry rubber in the concentrate. "As sold" means per tonne of liquid at about 60% DRC. Sources that report as sold are divided by 0.60 here (ASSUMED DRC).
- **Inside, at the collection station:** reception of fresh latex and its first ammonia dose.
- **Inside, on the road:** bowser transport from station to factory, 227 t·km per t DRC [1, Table 1], a mean of 62 km (*Calculated*). The source counts transport "to the factory"; that it starts at a station is ASSUMED. The fuel is **OPEN**.
- **Inside, at the factory:** reception and bulking of field latex, preservation, magnesium removal and settling, centrifuging, final ammonia adjustment and storage; skim coagulation, milling and air drying; washing.
- **Outside:** the plantation, tapping, any anticoagulant put in the tapping cup, and transport from tree to station. The gate is **fresh latex, without ammonia, as received at the collection station**. Rubber trees need their own agricultural entry, with land use and biogenic carbon.
- **Two latex streams, two names.** *Fresh latex* enters the station. *Field latex* is the same latex with the station's ammonia in it, as weighed at the factory.
- **Station power, wash water and latex loss** were not found (**OPEN**). They are set to zero (ASSUMED), so the station adds only ammonia.
- **Wastewater treatment** is a linked process. The balance stops at raw wastewater.

**Sequence** [1, pp. 2–3]. Dose ammonia when the latex is collected, before transport. At the factory, bulk the latex with TMTD, zinc oxide, lauric soap and diammonium phosphate (DAP). The DAP precipitates magnesium as a sludge. Centrifuge into concentrate at about 60% DRC and skim latex at 3–6% DRC. Set the ammonia to about 0.2% (low) or 0.7% (high grade). Coagulate the skim with sulfuric acid, press, dry in air and mill to crepe.

## Balance per tonne of DRC

The next two tables are the factory step: the mean of factories A, B and C [1, Table 1] unless marked. The collection station follows under [Ammonia](#ammonia-from-the-collection-station-to-the-product). Table 1 of [1] is headed "1 tonne of concentrated latex", but its product line is 1,000 kg dry, and the text gives 1 t of rubber in concentrate as the unit [1, p. 3]. It is therefore already on our basis.

### Dry rubber

| Stream | Total mass, kg | DRC | Dry rubber, kg |
| --- | ---: | ---: | ---: |
| **In: field latex** | 3,648 | 31.0% | **1,132.2** |
| Out: concentrate | 1,652 | 60.5% | 1,000.0 |
| Out: skim crepe rubber | 103 | 100% (ASSUMED) | 103.1 |
| Out: rubber lost to wastewater | in wastewater | – | 29.2 |
| **Residual, in − out** | | | **0.0 (0.0%)** |

So 88.3% of the rubber reaches the concentrate, 9.1% the skim crepe and 2.6% the wastewater (*Calculated*). Each factory also closes to within 0.01 kg. Such a close match suggests that one term was found by difference (our reading), so **this is not independent proof of the loss**.

### Total mass, factory step

| In | kg/t DRC | Range over factories |
| --- | ---: | --- |
| Field latex, wet, with the station's ammonia | 3,648.2 | 3,415–3,974 |
| Process and wash water | 6,977.3 | 5,763–8,523 |
| Sulfuric acid, for skim only | 20.2 | 16.0–24.7 |
| Ammonia dosed at the factory | 6.3 | 2.1 and 10.5; factory C gave no figure |
| DAP | 5.1 | 3.1–6.9 |
| Lauric acid | 0.9 | 0.3–1.2 |
| TMTD | 0.4 | 0.2–0.7 |
| Zinc oxide | 0.4 | 0.2–0.7 |
| **Total** | **10,658.6** | |

| Out | kg/t DRC | Range over factories |
| --- | ---: | --- |
| Concentrate, wet | 1,652.5 | 1,646–1,658 |
| Skim crepe rubber | 103.1 | 78–118 |
| Wastewater, with the 29.2 kg of lost rubber | 8,834.9 | 7,893–10,268 |
| Sludge of non-rubber solids | 11.8 | 10.6–12.7 |
| Water vapour | 63.0 | 22–101 |
| **Total** | **10,665.2** | |
| **Residual, in − out** | **−6.6** | **−0.06% of the input** |

- **Lost rubber sits inside the wastewater** (ASSUMED). Counted on top, it would make the residual −35.8 kg, or −0.34%.
- **Acid** is counted as 100% H₂SO₄ (ASSUMED).
- **No other coagulant is used.** Formic acid belongs to the sheet route below.

### Ammonia from the collection station to the product

Source [1] says ammonia is added at collection but gives no dose, and does not say whether its ammonia line covers it [1, pp. 2, 5]. The boundary there is the factory plus transport [1, p. 3]. We therefore keep two lines.

| Ammonia, as 100% NH₃ (ASSUMED) | kg/t DRC | Basis |
| --- | ---: | --- |
| Dosed at the collection station | **7.3** | 0.2% of field latex: ASSUMED, the middle of the 0.1–0.3% customary at field stations [11] |
| Dosed at the factory | **6.3** | [1, Table 1], read as factory dosing only (ASSUMED) |
| **Total into the boundary** | **13.6** | *Calculated* |
| Out in concentrate | 3.3 | 0.2% of 1,652 kg, low-ammonia grade |
| Out in wastewater, sludge salts and air | 10.3 | By difference; the split is **OPEN** |

**Three rules prevent double counting:**

1. **Mass.** The 3,648.2 kg weighed at the factory already contain the station's ammonia. Fresh latex at the gate is therefore 3,648.2 − 7.3 = **3,640.9 kg**, and the factory table does not list the 7.3 kg again.
2. **Purchase.** Each kilogram is bought once: 7.3 kg at the station and 6.3 kg at the factory. A model that starts from field latex with an ammonia burden must drop the station line.
3. **Reported dose.** If a plant's figure turns out to include collection, use that figure as the total and do not add the station line.

**Is the reported dose factory-only?** The evidence is mixed. Factory A's 2.1 kg is 0.06% of its field latex. That is below the customary station dose and below the 3.3 kg in its own concentrate, so it can hardly include collection. Factory B's 10.5 kg is 0.31%, close to the 0.30% that one trial reached with field and factory dosing together [12, Example II], so it may include it.

| Case (*Calculated*) | Station | Factory | Total, kg/t DRC |
| --- | ---: | ---: | ---: |
| Reported dose already includes collection | within the total | within the total | 6.3 |
| Station dose 0.1% | 3.6 | 6.3 | 9.9 |
| **Base: station dose 0.2%** | **7.3** | **6.3** | **13.6** |
| Station dose 0.3% | 10.9 | 6.3 | 17.2 |

A review gives a much lower short-term field dose of 0.01–0.05% [16, p. 215]. At 0.05% the total is 8.1 kg, inside this range. If the station doses a solution, its water is also part of the 3,648.2 kg, and fresh latex falls by the same amount.

### Water balance, separate from non-rubber solids

| Composition used | Value | Basis |
| --- | ---: | --- |
| Non-rubber solids in fresh latex | 3.54% | Total solids less DRC, mean of four Thai clones, range 2.65–4.42% [13, Table 3]. Using it for Sri Lankan latex of 31% DRC is ASSUMED; the clones had 24–42% |
| Non-rubber solids in concentrate | 1.45% | ASSUMED, the middle of the typical 1.2–1.7% for the low-ammonia grade [14] |
| Skim crepe and sludge | no water | ASSUMED; the moisture of both is **OPEN** |
| Water | the rest | By difference |

"Non-rubber solids" below also holds the added chemicals: 20.2 kg of acid and 6.7 kg of DAP, lauric acid, TMTD and zinc oxide. "Dry rubber" is what DRC measures, so it keeps the proteins that coagulate with the rubber.

| Stream, kg/t DRC (*Calculated*) | Dry rubber | Water | Non-rubber solids | Ammonia | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| In: fresh latex at the station | 1,132.2 | 2,379.8 | 128.9 | 0 | 3,640.9 |
| In: ammonia at the station | 0 | 0 | 0 | 7.3 | 7.3 |
| In: ammonia at the factory | 0 | 0 | 0 | 6.3 | 6.3 |
| In: other chemicals | 0 | 0 | 26.9 | 0 | 26.9 |
| In: process and wash water | 0 | 6,977.3 | 0 | 0 | 6,977.3 |
| **Total in** | **1,132.2** | **9,357.0** | **155.8** | **13.6** | **10,658.6** |
| Out: concentrate | 1,000.0 | 625.2 | 24.0 | 3.3 | 1,652.5 |
| Out: skim crepe rubber | 103.1 | 0 | 0 | 0 | 103.1 |
| Out: sludge | 0 | 0 | 11.8 | 0 | 11.8 |
| Out: water vapour | 0 | 63.0 | 0 | 0 | 63.0 |
| Out: wastewater | 29.2 | 8,675.4 | 120.0 | 10.3 | 8,834.9 |
| **Total out** | **1,132.2** | **9,363.6** | **155.8** | **13.6** | **10,665.2** |
| **Residual, in − out** | **0.0** | **−6.6** | **0** | **0** | **−6.6** |

- **Water closes to −6.6 kg, or −0.07% of the water input.** The factories give −11.1 (A), −8.8 (B) and −6.1 kg (C, without its missing ammonia dose).
- **This is not an independent check of the split.** Solids and ammonia in the wastewater are found by difference, so all of the total residual falls on water. How [1] obtained its wastewater mass is not stated.
- **Where the water goes.** Of the 2,380 kg in fresh latex, 625 kg leave in the concentrate and 1,755 kg in the skim latex. After 63 kg of vapour (ASSUMED to come from the crepe), 1,692 kg stay in the serum. With 6,977 kg of process water this predicts 8,669 kg of water in the wastewater, against 8,675 kg from the reported stream.
- **Effect of the range.** With 2.65% or 4.42% solids in fresh latex, its water is 2,412 or 2,348 kg. The water total moves by only 0.35% and the residual does not move.
- **Independent test: serum solids.** The split puts 120 kg of solids into about 1.9 m³ of serum, or 63 g/L. Measured serum has 41–50 g/L [15, Table 2.1]. The low case gives 46 g/L and the high case 80 g/L. The true solids content is thus probably near the low end; a paired measurement of field latex should replace the mean.

**Volumes for the effluent section** (*Calculated*). Skim latex is field latex less concentrate and sludge: 1,984 kg. Serum is skim latex less crepe, plus acid: 1,901 kg. These neglect 13 kg of other additives and the 63 kg of vapour. The remaining wastewater, mainly from washing, is 6,934 kg.

The skim latex then holds 5.2% rubber if only the recovered crepe is counted, and 6.7% if all lost rubber is added. The factories report 3–6% [1, p. 3]. This supports their statement that the loss arises mainly in washing [1, p. 7].

### Checks against other sources

| Per t DRC | This balance [1] | Three Thai factories [3], ÷ 0.60 | Literature model [4], ÷ 0.60 |
| --- | ---: | ---: | ---: |
| Field latex, kg | 3,648 | 3,476 | 3,617 at 35% DRC |
| Ammonia, kg | 6.3 factory; 13.6 with the station | 25.7 | 7.2 |
| TMTD, kg | 0.39 | 0.98 | 0.47 |
| DAP, kg | 5.1 | 3.0 | 3.6 |
| Sulfuric acid, kg | 20.2 | not listed | 7.2 |
| Water, kg | 6,977 | 5,538 | 8,483 |
| Electricity, kWh | 104 | 92 | 156 |

- **Ammonia depends on the grade.** Low-ammonia concentrate holds 3.3 kg of NH₃ and high-ammonia concentrate 11.6 kg (*Calculated*). The Thai set includes high-ammonia latex [3, pp. 1650–1651], so do not average the two.
- **Whether [3] and [4] include the station dose is OPEN**, so neither tests our total. Start the first model at 13.6 kg and test 6.3–17.2 kg.
- **The literature model does not close.** It takes in 760 kg of rubber per tonne as sold and lets out 656 kg, a gap of 14% (*Calculated*). Use it as a check, not as a base.
- **The Thai field latex** would need 32.6% DRC to supply the same rubber, inside the 30–35% range that source gives [3, p. 1644].

## Energy

| Use | Per t DRC | Basis |
| --- | ---: | --- |
| Electricity, centrifuges and mills | **104 kWh (374 MJ)** | [1, Table 1]; factories range from 48 to 190 kWh |
| – of which centrifuges | 62 kWh | About 60% [1, p. 7] |
| Fuel for skim drying | **0** | Air-dried in Sri Lanka [1, p. 7] |
| Variant: LPG for skim drying | 261 MJ | 157 MJ per t as sold [4, Table 4], ÷ 0.60 |
| Fuelwood or smoke | 0 | Not used for concentrate |

**Check on the centrifuge.** A latex separator has an 11 kW motor and runs near 500 L/h [5]. The field latex is 3.72 m³ at 0.98 t/m³ (ASSUMED), so full motor load would take 82 kWh. The 62 kWh above is 76% of that, which is plausible.

## Effluent

**Skim serum carries the load.** It is about 1.9 m³ of the 8.8 m³ of wastewater. No source measured flow and strength at the same factory, so we multiplied the serum volume by two published analyses. Loads are *Calculated*, before treatment, with a serum density of 1 t/m³ (ASSUMED).

| Raw load | Serum in Thailand [6, Table 2], mg/L | Serum in India [7, Table 1], mg/L | Load, kg/t DRC |
| --- | ---: | ---: | ---: |
| COD | 22,917 | 36,400 | **44–69** |
| BOD | 11,430 | 27,300 | **22–52** |
| Nitrogen (TKN) | 5,000 | 7,000 | **10–13** |
| Sulfate | 11,367 | – | 22 |

- **Sulfate check.** The acid alone supplies 19.8 kg of sulfate, or 10,400 mg/L in the serum. The Thai analysis gives 11,367 mg/L. Dose, volume and analysis agree within 10%. That analysis is of laboratory-coagulated skim, not a plant sample [6, p. 69].
- **Wash water is not included.** The 29 kg of lost rubber would add up to 96 kg of COD if fully oxidised (*Calculated*). Traps recover much of it for a lower crepe grade [1, p. 7]; the fraction is **OPEN**.
- **Do not use the 1.28 kg of COD in [1, Table 2] as the raw load.** It belongs to an emission inventory that includes background processes.
- **Nitrogen now nearly closes.** Ammonia from both dosing points and DAP bring in 12.3 kg of N, and low-ammonia concentrate takes out 2.7 kg. The remaining 9.5 kg compares with 10–13 kg in the serum. Latex protein must supply the rest, and more if ammonia is lost to air; both are **OPEN**.
- **Treatment duty.** Thai limits quoted in [6, Table 2] are 120 mg/L COD, 20 mg/L BOD and 100 mg/L TKN. Met in 8.8 m³, they allow 1.1, 0.18 and 0.88 kg per t DRC. Even the lower raw loads then need removals of 98%, 99% and 91%. Check the limits in force before design.
- **Treatment sludge.** Activated sludge plants at Thai factories make 28 kg of dewatered sludge per tonne of concentrate [8, p. 55], about 47 kg per t DRC. It averages 88.5% moisture and 3% zinc in dry matter [8, pp. 51, 55].

## Reference scale

- **Company:** Sri Trang lists nine latex concentrate facilities with 0.61 Mt/a of engineering capacity in 2024 [2, slide 8], a mean of 68,000 t/a each. Whether this is wet or dry mass is not stated (**OPEN**). Its product page confirms high, medium and low ammonia grades at about 60% DRC [9].
- **Country:** southern Thailand had 68 concentrate factories in 2014 [8, p. 53].
- **Typical factory:** three Thai factories make 13,000–18,000 t/a each [3, p. 1650].

**Proposed model plant (ASSUMED):** 20,000 t/a of concentrate as sold, equal to 12,100 t/a DRC, over 300 days and 6,000 centrifuge hours a year.

| *Calculated* for the model plant | Value |
| --- | ---: |
| Field latex | 44,200 t/a, or 147 t/d |
| Separators at 500 L/h | 15 running, plus spares for cleaning |
| Ammonia, station and factory | 164 t/a |
| Skim crepe rubber | 1,250 t/a |
| Electricity | 1,260 MWh/a |
| Raw wastewater | 356 m³/d |
| Raw COD from serum | 530–840 t/a |

The wastewater flow agrees with the Thai survey, where 55% of the surveyed factories with activated sludge plants exceed 300 m³/d [8, p. 54].

## Variants

| Route | Product basis | What we found | Status |
| --- | --- | --- | --- |
| High-ammonia concentrate | 1 t DRC in concentrate | Thai inventory [3, Table 5]; about 0.7% NH₃ | Parameter change to the first model |
| Double-centrifuged concentrate | 1 t DRC in concentrate | Sold commercially [9] | Rubber split of the second pass **OPEN** |
| **Ribbed smoked sheet** | 1 t of dry sheet | Formic acid 3.0–6.7 kg, water 5.5–12.7 m³, fuelwood 0.55–1.51 t [10] | Second model |
| Technically specified block rubber | 1 t of dry rubber | Largest group at Sri Trang: 24 plants, 2.97 Mt/a [2, slide 8] | Dryer fuel, power and wash water **OPEN** |

- **Smoked sheet energy.** At 15 MJ/kg of wood (ASSUMED), the fuelwood is **8–23 GJ per tonne of sheet** (*Calculated*). The spread comes from two smokehouse designs [10]. Concentrate avoids this heat because it removes water by centrifuge, not by evaporation.
- **Smoked sheet rubber yield** is 94.8–100% of the raw material [10]. We treat sheet as fully dry (ASSUMED).
- **Do not add routes together.** A tonne of sheet and a tonne of DRC in concentrate are close in rubber but differ in water, preservatives and use.

## Allocation

Skim is made in the centrifuge, together with the concentrate. Its later steps can be separated.

| Step | Proposal |
| --- | --- |
| Collection station and its ammonia, transport, reception, preservation, centrifuging | Mass of **dry rubber**: 90.7% concentrate, 9.3% skim crepe |
| Skim coagulation, milling, drying; acid; serum treatment | Subdivide and give to skim crepe where data allow |
| Final ammonia dose and storage | Concentrate only |

**Why mass.** The [system model](../system-model.md#2-multi-functionality) asks for economic allocation only when prices per kg differ by more than five. The Malaysian averages of 2014–2016 were 4.24 MYR/kg for concentrate and 5.29 MYR/kg for skim block [4, Table 4], a ratio of 1.2. On these prices economic allocation gives the concentrate 92.8% (*Calculated*), so the choice matters little. Mass as sold would give 94.1% and would credit water as product.

**The subdivision matters more.** All sulfuric acid and most of the COD come from skim. The source allocates nothing to skim [1, p. 5] and charges everything to the concentrate. A person should decide whether serum treatment follows skim crepe or is shared, because skim is recovered partly to clean the effluent.

## Library interfaces

| Flow | Entry | Note |
| --- | --- | --- |
| Ammonia | `ammonia-1`, or `ammonium-hydroxide-1` | Two separate inputs, station and factory. Check whether each doses gas or solution |
| Sulfuric acid | `sulfuric-acid-1` | Skim coagulation |
| DAP | `diammonium-phosphate-1`, `diammonium-hydrogen-phosphate` | Fertiliser grade; purity need **OPEN** |
| Lauric acid | `lauric-acid` | Registry entry only |
| LPG | `liquefied-petroleum-gas` | Drying variant only |
| Formic acid | `formic-acid-1` | Smoked sheet variant only |
| Wastewater | `utility-wwtp`, `high-cod-wastewater` | High sulfate can give hydrogen sulfide in anaerobic stages |

The registry has no TMTD, zinc oxide or natural rubber. Proposed slugs are `tetramethylthiuram-disulfide`, `zinc-oxide`, `natural-rubber-field-latex` (fresh, without ammonia), `natural-rubber-latex-concentrate` (grades `la` and `ha`) and `skim-crepe-rubber`. This brief adds none.

**Related issues:** #1345 (industrial latex), #1381 (synthetic polyisoprene), #1231 (rubber compounding), #809 (synthetic rubbers).

## Hazards

**Not assessed.** Points for the later study:

- **Ammonia** is handled at the collection station as well as the factory, and is released from field latex, storage tanks and skim before coagulation. No measured emission was found (**OPEN**).
- **Hydrogen sulfide** can form where sulfate-rich serum turns anaerobic. Anaerobic treatment raised sulfide from 14 to 235 mg/L in one study [7, Table 1].
- **TMTD** can form nitrosamines that stay in rubber products [4, p. 967]. TMTD-free preservation is a grade variant.
- **Centrifuges** run at 7,300 rpm [5] and are opened by hand for cleaning.
- **Acid** is added to skim that still contains ammonia, so heat and fume need a check.

## Open points

| Missing | Why it matters |
| --- | --- |
| Metered wastewater flow and strength at one factory | The COD, BOD and nitrogen loads combine three sources |
| Measured ammonia dose at the station, and whether the reported factory dose includes it | The total ranges from 6.3 to 17.2 kg per t DRC |
| Ammonia lost to air | 10.3 kg per t DRC leave by an unknown split |
| Power, wash water and latex loss at the station; bowser fuel | Set to zero or left out here |
| Total solids and DRC of the same field latex, skim and sludge | The water split rests on Thai clones and on ASSUMED values |
| Independent measurement of lost rubber | The balance closes too well to test it |
| Rubber recovered in the traps | Up to 96 kg of COD per t DRC depends on it |
| Why power differs fourfold between factories | It dominates several impact categories [1, p. 7] |
| ISO 2004 limits | The current text was not read |
| Plant energy data for block rubber | Needed before comparing concentrate with dry rubber |

**Next deliverable:** a block flow diagram and a stream table that carries the four columns above through each step. A person should first confirm the low-ammonia grade and the treatment of skim serum.

<details>
<summary>Script for the calculated values</summary>

```python
# All kg per 1,000 kg dry rubber in concentrate. Factories A, B, C from [1, Table 1]
D = dict(field_dry=(1136.38, 1107.70, 1152.55), field_wet=(3554.93, 3415.23, 3974.32), dahp=(5.32, 3.05, 6.89),
         lauric=(1.07, 1.23, 0.28), tmtd=(0.30, 0.16, 0.70), zno=(0.30, 0.16, 0.70), nh3=(2.08, 10.50, None),
         acid=(19.89, 15.95, 24.73), water=(8522.82, 6646.21, 5762.76), kwh=(73.07, 48.14, 190.41),
         cl_wet=(1658.36, 1646.10, 1652.90), skim=(113.56, 77.78, 117.80), loss=(22.82, 29.91, 34.75),
         ww=(10267.58, 8344.53, 7892.56), sludge=(12.74, 10.61, 12.15), vapour=(65.58, 22.26, 101.08))
def mean(k):
    v = [x for x in D[k] if x is not None]
    return sum(v)/len(v)
m = {k: mean(k) for k in D}
INS = ("field_wet", "dahp", "lauric", "tmtd", "zno", "nh3", "acid", "water")
OUTS = ("cl_wet", "skim", "ww", "sludge", "vapour")          # dissolved rubber counted inside wastewater
def bal(g):
    r = g("field_dry") - 1000 - g("skim") - g("loss")
    i, o = sum(g(k) for k in INS), sum(g(k) for k in OUTS)
    return dict(rubber_res=round(r, 2), total_in=round(i, 1), total_out=round(o, 1), res=round(i - o, 1), pct=round(100*(i - o)/i, 3))
for n in range(3):
    print("ABC"[n], bal(lambda k: D[k][n] or 0), "DRC", 100*D["field_dry"][n]/D["field_wet"][n], "recovery", 1e5/D["field_dry"][n])
print("mean", bal(m.get), {k: round(v, 2) for k, v in m.items()})
print("DRC field, conc", 100*m["field_dry"]/m["field_wet"], 1e5/m["cl_wet"], "to CL, skim, loss %", [100*x/m["field_dry"] for x in (1000, m["skim"], m["loss"])])
# Water and non-rubber, by step
skim_in = m["field_wet"] - m["cl_wet"] - m["sludge"]
serum = (skim_in - m["skim"] + m["acid"])/1000
print("nonrubber+water field, CL", m["field_wet"] - m["field_dry"], m["cl_wet"] - 1000, "skim latex", skim_in, "DRC skim %", 100*m["skim"]/skim_in, 100*(m["skim"] + m["loss"])/skim_in, "serum m3", serum, "rest of ww", m["ww"]/1000 - serum)
# Effluent
for k, lo, hi in (("COD", 22917, 36400), ("BOD", 11430, 27300), ("TKN", 5000, 7000)):
    print(k, "kg", serum*lo/1000, serum*hi/1000, "mixed g/L", serum*lo/m["ww"], serum*hi/m["ww"])
so4 = m["acid"]*96.06/98.08
print("SO4 from acid", so4, "mg/L", so4/serum*1000, "measured", serum*11.367)
for k, lim, lo in (("COD", 120, 22.917), ("BOD", 20, 11.43), ("TKN", 100, 5.0)):
    out = lim*m["ww"]/1e6; print(k, "at limit", out, "removal %", 100*(1 - out/(serum*lo)))
print("COD of lost rubber", m["loss"]*7*32/68.12, "g/g", 7*32/68.12)
nin = m["nh3"]*14.007/17.031 + m["dahp"]*2*14.007/132.06
print("N in", m["nh3"]*14.007/17.031, nin - m["nh3"]*14.007/17.031, nin, "N in CL at 0.2, 0.7% NH3", [m["cl_wet"]*x*14.007/17.031 for x in (.002, .007)], "NH3 in CL", [m["cl_wet"]*x for x in (.002, .007)], "A CL", 1658.36*.002)
# Energy
vol = m["field_wet"]/1000/0.98
print("MJ el", m["kwh"]*3.6, "centrifuge kWh", 0.6*m["kwh"], "m3 field", vol, "11 kW at 500 L/h", vol/0.5*11)
print("LPG MJ", 156.66/0.6, "kWh Malaysia", 93.44/0.6)
T = dict(fresh=2085.47, kwh=55.30, water=3322.56, nh3=15.39, tmtd=.59, zno=.59, dap=1.82, lauric=.59)
print("Thai /0.6", {k: round(v/0.6, 2) for k, v in T.items()}, "DRC needed for the same rubber", 100*m["field_dry"]/(2085.47/.6))
print("Birnbach rubber", 2170*.35, 600 + 56, 2170*.35 - 656, (2170*.35 - 656)/759.5, "per t DRC", {k: round(v/.6, 2) for k, v in dict(fresh=2170, water=5090, nh3=4.33, tmtd=.28, dap=2.17, acid=4.33, ww=6200).items()})
# Scale: 20,000 t/a concentrate as sold, 6,000 h/a
dry = 20000/m["cl_wet"]*1000; f = dry*vol
print("dry t/a", dry, "field t/a", dry*m["field_wet"]/1000, "field t/d /300", dry*m["field_wet"]/3e5, "machines", f/6000/0.5, "skim t/a", dry*m["skim"]/1000, "ww m3/d /300", dry*m["ww"]/3e5, "COD t/a", dry*serum*22.917/1e3, dry*serum*36.4/1e3, "MWh", dry*m["kwh"]/1e3, "fleet mean kt", 610/9)
# Allocation, smoked sheet
print("mass share dry, as sold", 1000/(1000 + m["skim"]), m["cl_wet"]/(m["cl_wet"] + m["skim"]), "price ratio as sold, dry", 5.29/4.24, 4.24/0.6/5.29, "economic", m["cl_wet"]*4.24/(m["cl_wet"]*4.24 + m["skim"]*5.29))
print("firewood GJ/t", .55*15, 1.51*15)
# Collection station, ammonia ledger and water split
LATEX_NRS = (2.65, 3.54, 4.42)      # % total solids less dry rubber: low, mean, high of four clones [13]
def split(g, nrs=3.54, dose=0.2, inclusive=False):
    field, cl = g("field_wet"), g("cl_wet")
    nh3_c = field*dose/100                                   # already inside the field latex weighed at the factory
    nh3_f = g("nh3") - (nh3_c if inclusive else 0)           # inclusive: reported dose covers collection too
    fresh = field - nh3_c
    solids = fresh*nrs/100
    w_field = fresh - g("field_dry") - solids
    chem = sum(g(k) for k in ("dahp", "lauric", "tmtd", "zno", "acid"))
    cl_nrs, cl_nh3 = cl*0.0145, cl*0.002
    w_cl = cl - 1000 - cl_nrs - cl_nh3
    ww_nrs = solids + chem - cl_nrs - g("sludge")
    ww_nh3 = nh3_c + nh3_f - cl_nh3
    w_ww = g("ww") - g("loss") - ww_nrs - ww_nh3             # water in the reported wastewater
    w_in = w_field + g("water")
    w_skim = w_field - w_cl
    serum = field - cl - g("sludge") - g("skim") + g("acid")
    return dict(fresh=fresh, nh3_c=nh3_c, nh3_f=nh3_f, nh3=nh3_c + nh3_f, solids=solids, w_field=w_field, chem=chem, cl_nrs=cl_nrs,
                cl_nh3=cl_nh3, w_cl=w_cl, ww_nrs=ww_nrs, ww_nh3=ww_nh3, w_ww=w_ww, w_in=w_in, w_out=w_cl + g("vapour") + w_ww,
                w_res=w_in - w_cl - g("vapour") - w_ww, w_skim=w_skim, w_serum=w_skim - g("vapour"), serum_TS=ww_nrs/serum*1000)
for x in LATEX_NRS:
    print("latex solids %", x, {k: round(v, 1) for k, v in split(m.get, x).items()})
for n in range(3):
    s = split(lambda k: D[k][n] or 0); print("ABC"[n], "water in, out, residual", round(s["w_in"], 1), round(s["w_out"], 1), round(s["w_res"], 1), "NH3 % of field latex", 100*(D["nh3"][n] or 0)/D["field_wet"][n])
for d in (0.05, 0.1, 0.2, 0.3):
    s = split(m.get, dose=d); print("dose %", d, "collection", round(s["nh3_c"], 2), "total", round(s["nh3"], 2))
s = split(m.get); n_nh3 = s["nh3"]*14.007/17.031; n_dap = m["dahp"]*2*14.007/132.06
print("N in with collection", n_nh3 + n_dap, "less concentrate", n_nh3 + n_dap - s["cl_nh3"]*14.007/17.031, "NH3 t/a", dry*s["nh3"]/1000, "km", 226.97/m["field_wet"]*1000)
```

</details>

## Source register

Sources 1–10 were read on 2026-12-28 and 11–16 on 2026-12-29, in the parts named. Facts are restated in our own words; no figure or text is copied.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | Dunuwila, Rodrigo, Daigo and Goto, [Concentrated latex manufacturing in Sri Lanka](https://doi.org/10.3390/resources13010005), Resources 13 (2024) 5 | Pages 2–5, 7–8; Tables 1 and 2 | CC BY 4.0. Data rearranged, with means and ratios recalculated by us |
| 2 | Sri Trang Agro-Industry, [Presentation 4Q 2024](https://links.sgx.com/1.0.0/corporate-announcements/4E8S6Y3H8P5MVIE5/833860_STA%20Presentation%204Q%202024_Upload.pdf) | Slide 8: plants and capacity | Company document, no open licence found; facts only |
| 3 | Usubharatana and Phungrassami, [Carbon footprint of rubber products](https://doi.org/10.15666/aeer/1602_16391657), Appl. Ecol. Environ. Res. 16 (2018) 1639–1657 | Pages 1644, 1650–1651; Table 5, weighted average | No open licence found in the PDF; facts only |
| 4 | Birnbach, Lehmann, Naranjo and Finkbeiner, [A condom's footprint](https://doi.org/10.1007/s11367-019-01701-y), Int. J. Life Cycle Assess. 25 (2020) 964–979 | Pages 967–971; Tables 4 and 5. Built from literature, not from a plant | CC BY 4.0 |
| 5 | Alfa Laval, [LRB 810 latex separator](https://www.alfalaval.co.uk/globalassets/images/industries/food-and-water/food-dairy-and-beverage/agriculture/latex/separator-for-concentration-of-field-latex.pdf) | Both pages: flow, motor, bowl speed. Vendor data | Copyright; facts only |
| 6 | Nitayapat, Loykulnant and Varanusupakul, [Wastewater from creaming of skim latex](https://ph01.tci-thaijo.org/index.php/aer/article/download/9686/8733/20244), J. Environ. Res. 31 (2009) 67–74 | Page 69; Table 2, sulfuric acid column and limits | No open licence found; facts only |
| 7 | Abraham, Madhu, Nair and Britto, [Radiation treatment of skim serum wastewater](https://doi.org/10.5755/j01.erem.73.3.13985), Environ. Res. Eng. Manag. 73 (2017) 54–68 | Table 1 | No open licence found in the PDF; facts only |
| 8 | Wanseng, Danteravanich and Chevakidagarn, [Excess sludge of concentrated latex factories](https://doi.org/10.14456/ennrj.2017.12), Environ. Nat. Resour. J. 15 (2017) 51–61 | Pages 51, 53–55 | No open licence found in the PDF; facts only |
| 9 | Sri Trang, [Latex product page](https://www.sritranggroup.com/en/business/natural-rubber/latex) | Grades and DRC | Copyright; facts only |
| 10 | Sangkarat (2005), [Resource management of smoked sheet cooperatives](https://kb.psu.ac.th/psukb/bitstream/2553/3439/12/275660_ab.pdf), thesis, Prince of Songkla University | English abstract, PDF pages 3–4; full thesis not read | No open licence found; facts only |
| 11 | Ten Broeck (Goodyear), [US patent 2,888,505](https://patents.google.com/patent/US2888505A/en) (1959) | Description: customary ammonia dose at field collection stations. Old, but the only station figure found | Patent text; facts only |
| 12 | Sekaran and Morris, [US patent 2,932,678](https://patents.google.com/patent/US2932678A/en) (1960) | Example II: field latex dosed in field and factory | Patent text; facts only |
| 13 | Lehman et al., [Influence of non-rubber components](https://doi.org/10.3390/polym14091759), Polymers 14 (2022) 1759 | Table 3: total solids and DRC of four clones | CC BY 4.0. Differences and mean calculated by us |
| 14 | Interlabshop, [LATZ data sheet](https://www.labshop.nl/wp-content/uploads/2019/06/O7720-Latex-Melk-TDS.pdf), version 08 (2020) | Page 1: non-rubber solids. Distributor data | Copyright; facts only |
| 15 | Sama (2015), [Two-stage co-digestion of skim latex serum](https://www.oas.psu.ac.th/book/048/files/basic-html/page26.html), thesis, Prince of Songkla University | Table 2.1, total solids, which it takes from two 2014 papers | No open licence found; facts only |
| 16 | Adhikari et al., [Preservatives for natural rubber latex](https://ikm.org.my/publications/malaysian-journal-of-chemistry/xcesfile.php?abs=J0044-14b361a), Malays. J. Chem. 25(3) (2023) 212–220 | Short-term field dose | No open licence found in the PDF; facts only |

**Not read.** [Ullmann, Rubber, 2. Natural](https://doi.org/10.1002/14356007.a23_225) is a licensed pointer only; no value comes from it. ISO 2004, the supplementary tables of [1], and FAO production statistics were not read. US patent 2,626,969, listed in #816, was not used.
