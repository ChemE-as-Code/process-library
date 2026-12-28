# Primary nickel: sulfide concentrate to matte

[Issue #786](https://github.com/ChemE-as-Code/process-library/issues/786) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P1.
No process ID reserved. Maturity and review unassessed.

**Recommendation: model direct flash smelting of nickel sulfide concentrate to granulated matte, with electric-furnace slag cleaning.** The plant makes two mattes: a low-iron one from the flash furnace and an iron-rich one from the slag-cleaning furnace. The reference plant is the nickel line at Harjavalta, Finland. The product is an intermediate for a refinery, not nickel metal.

**ASSUMED** marks our own choices, *Calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the source register.

## Routes and products

"One tonne of nickel" is ambiguous here: the routes end at goods with different nickel contents and different remaining work. Every dataset must state tonnes of product **and** tonnes of contained nickel.

| Feed | Route | Product at the gate | Where it belongs |
| --- | --- | --- | --- |
| **Sulfide concentrate** | Direct flash smelting, slag cleaning | **Low-iron flash-furnace matte (64% Ni) and iron-rich electric-furnace matte (50% Ni, 34% Fe); 62% Ni combined (*Calculated*)** | **This brief, first model** |
| Sulfide concentrate | Flash or electric smelting, then converting | Converter matte | Variant; adds converters and a slag recycle |
| Matte | Leaching, then electrowinning or hydrogen reduction | Refined nickel | Separate entry that buys this matte |
| Prepared metallic granules | Carbonyl refining | Pellets and powder | [Brief #1624](1624-nickel-carbonyl-refining.md) |
| Laterite, saprolite type | Rotary kiln and electric furnace | Crude ferronickel, 25% Ni (ASSUMED there) | [Brief #1623](1623-ferronickel.md) |
| Laterite, limonite type | Pressure acid leaching | Mixed sulfide or hydroxide | Separate entry; no plant data read |

**Why matte first.** One published survey gives feed, matte, slag, coke and furnace power for the same plant [1]. The operator still reports annual feed and output [2]. A refinery entry needs this matte as its feed, so it comes second.

**Why laterite stays apart.** Sulfide concentrate brings its own fuel: burning its iron and sulfur supplies most of the smelting heat [3]. Laterite does not. Its electric furnaces averaged about 502 kWh per tonne of calcine in a 2006 survey [1]. An average over both routes would describe neither.

**Industrial relevance.** World mine output was an estimated 3.9 Mt of contained nickel in 2025 [4]. Harjavalta made 33,551 t of nickel in matte from 306,053 t of nickel concentrate in 2025, and 40,074 t from 307,651 t in 2024 [2].

## Basis and boundary

- **Functional unit:** 1 t of nickel contained in the two mattes, equal to **1.607 t of matte** (*Calculated*). The second column of the balance gives the same case per tonne of matte.
- **Two mattes, not a blend.** The flash-furnace matte is a sulfide and the electric-furnace matte is iron-rich and low in sulfur. They go to separate leaching circuits [1]. Keep them as two flows.
- **Inside:** concentrate receipt, drying, flash smelting, electric slag cleaning, granulation, dust return and gas cleaning.
- **Outside:** mining, concentrating, matte refining, the oxygen plant and the acid plant. Sulfur dioxide crosses the gate to the acid plant.

**Sequence.** Dry the concentrate from about 7% to 0.2% moisture. Smelt it with silica flux and oxygen-enriched gas in the flash furnace. Tap matte, and pass the slag to the electric furnace. Reduce it there with coke, recover a second matte and granulate the discard slag [1]. In a 2023 campaign the furnaces ran at about 1,430 °C and 1,410 °C, with 90 vol% oxygen in the reaction shaft [3].

## Screening balance

### Input data

The assays come from the Harjavalta column of [1, Table III], published in 2007. Tonnages there generally refer to 2004.

| Stream | Ni + Cu + Co, wt% | Fe, wt% | S, wt% | Other |
| --- | ---: | ---: | ---: | --- |
| Dry concentrate | 15.5 (Ni/Cu 19, Ni/Co 39) | 30 | 29 | Rest unassayed |
| Flash-furnace matte | 70 | 4.8 | 22 | |
| Electric-furnace matte | 57.5 | 34.2 | 6.9 | |
| Flash-furnace slag | – | 38 | – | |
| Discard slag | 0.11 Ni, 0.06 Cu, 0.18 Co | 39 | – | 35 SiO₂ |

The ratios give a feed grade of 15.5 / (1 + 1/19 + 1/39) = **14.37% Ni**. The same step on the survey's matte ratios gives 64% Ni in the flash-furnace matte and 50% in the electric-furnace matte.

**ASSUMED:**

- A quarter of the recovered metal leaves in the electric-furnace matte. The survey's daily tonnages and partition ratio, with the collector's nickel, imply 25%.
- All dust returns to the furnace, and all sulfur not in matte leaves as SO₂.
- Slag iron counts as FeO, and unassayed matte content counts as oxygen.
- Flux is 90% SiO₂ [1]; its balance is inert. Coke is 90% carbon and 10% ash.
- The survey's fuel rates are kg of oil per tonne of dry feed including flux. The furnace rate has no clear unit in the source. Oil is 87% C and 13% H.
- Collector concentrate added to the electric furnace, 2% of slag in [1], is part of the concentrate total. It has the same assay and is dried, but bypasses the flash furnace.

### Arithmetic

All values are *Calculated*, in kg per tonne of contained nickel.

1. **Nickel fixes the concentrate.** 1,000 in matte + 0.0011 × 4,832 in slag = 1,005.3. Dividing by 0.1437 gives 6,994 dry concentrate, or 7,520 as received at 7% moisture.
2. **Metals fix the mattes.** Copper adds 50 and cobalt 17, so the mattes carry 1,067 of the three metals. That is 0.75 × 1,067 / 0.70 = 1,143 flash-furnace matte and 0.25 × 1,067 / 0.575 = 464 electric-furnace matte.
3. **Iron fixes the slag.** 2,098 in the feed − 55 − 159 in the mattes = 1,885. Dividing by 0.39 gives 4,832 discard slag.
4. **Sulfur fixes the gas.** 2,028 − 252 − 32 = 1,745 sulfur, or 3,486 SO₂.
5. **Iron around the electric furnace fixes the furnace slag.** Slag and collector bring iron in; discard slag and matte take it out. With the collector at 2% of the slag and 30% Fe, 0.38 × slag + 0.30 × 0.02 × slag = 1,884.5 + 158.7. That gives 2,043.2 / 0.386 = 5,293 flash-furnace slag and 106 collector concentrate. Coke, electrodes and furnace power scale with this slag.
6. **Slag mass fixes the flux.** What iron oxide, gangue, ash and metal oxides leave open is 587 flux.

| In | kg/t Ni | kg/t matte | Out | kg/t Ni | kg/t matte |
| --- | ---: | ---: | --- | ---: | ---: |
| Dry concentrate | 6,993.6 | 4,351.2 | Flash-furnace matte | 1,143.3 | 711.3 |
| Flux | 587.4 | 365.4 | Electric-furnace matte | 464.0 | 288.7 |
| Coke | 158.8 | 98.8 | Discard slag | 4,832.1 | 3,006.4 |
| Electrodes | 4.2 | 2.6 | SO₂ | 3,485.8 | 2,168.8 |
| Fuel oil | 262.8 | 163.5 | CO₂ | 1,377.1 | 856.8 |
| Oxygen | 3,600.8 | 2,240.3 | H₂O | 305.3 | 190.0 |
| **Total** | 11,607.6 | 7,221.9 | **Total** | 11,607.6 | 7,221.9 |

Moisture is left out: 526 kg of water per tonne of nickel enters with the concentrate and leaves the dryer. Nitrogen and excess air cancel. Oxygen is the net amount consumed, including air for the dryer and for coke burn-out.

**Nickel recovery is 99.5%, an upper bound.** It counts only the assayed loss in discard slag. The survey leaves Harjavalta's recovery blank and reports 90–97% for other flash smelters [1]. If the slag carried 1% Ni instead, recovery would fall to 95.2% and concentrate would rise to 7,310 kg.

**Tailings.** The smelter makes none. They arise at the concentrator, outside this boundary. As an indicator, the Kevitsa mine milled 10,155 kt of ore at 0.18% Ni in 2025 for 11,627 t of nickel in concentrate [2]. That is 873 t of ore per tonne of nickel at 64% recovery (*Calculated*), almost all of it becoming tailings. Kevitsa also makes copper concentrate, so this burden needs allocation.

### Checks against plant data

| Quantity | This balance | Plant | Reading |
| --- | ---: | ---: | --- |
| SiO₂ in concentrate, wt% | 16.6 | 15.5 in one Kevitsa sample [5] | Agrees. The balance solves for this value |
| Concentrate, t/t Ni | 7.0 | 9.1 in 2025, 7.7 in 2024 [2] | Today's feed looks leaner; moisture basis unstated |
| Flash-furnace slag, t/t Ni | 5.3 | 4.6 [1] | 15% high |
| Sulfuric acid, t/t Ni | 5.3 | 4.4 [1], with liquid SO₂ converted | 20% high |
| Oxygen to the flash furnace, t/t Ni | 2.9 | At most 2.0 [1] | 47% high; air ingress and fuel basis unresolved |

Slag, acid and oxygen all come out high. The survey is therefore not one closed campaign. Two further signs point the same way:

- Its flash-furnace matte and slag contain 98 t/d of nickel, but annual output implies 115 t/d.
- Its matte ratios imply more copper and cobalt than the feed supplies. We took both from the feed instead.

**The feed has also changed.** Flash-furnace matte held about 12% Cu in 2023 [3], against about 5% implied in [1]. A current model needs a current concentrate assay.

## Energy

| Use | Rate in the source | Per t Ni (*Calculated*) | Measurement point |
| --- | --- | ---: | --- |
| Slag-cleaning furnace | 172 kWh/t slag [1] | 910 kWh | Per tonne of furnace slag treated; meter location not stated |
| Dryer oil | 11.5 kg/t dry feed [1] | 87 kg | Fuel at the dryer |
| Flash-furnace oil | 23.5 per t dry feed, read as kg [1] | 176 kg | Fuel at the furnace |
| Coke | 30 kg/t slag [1] | 159 kg | Reductant, not metered as energy |
| Oxygen supply | 0.65 kWh/Nm³, `asu-1` design value | about 1,330 kWh | Outside the gate; compressed to 30 barg, more than this furnace needs |
| Fans, gas cleaning, granulation, pumps | – | **OPEN** | – |

The oil amounts to about 10.6 GJ/t Ni at 40.4 MJ/kg (ASSUMED). Whether the plant still burns heavy oil is **OPEN**. Waste-heat steam is also **OPEN**, so the balance takes no credit.

Direct CO₂ from oil, coke and electrodes is **1.38 t/t Ni**, or 0.86 t/t matte (*Calculated*). Mining, electricity and oxygen are not in it.

## Allocation

- **Matte and SO₂.** Smelting makes both. Mass allocation would load most of the burden onto the acid. The [system model](../system-model.md#2-multi-functionality) chooses by the price ratio per kg, so a sourced matte price is needed first. Assign the acid plant itself to acid by subdivision.
- **The two mattes.** Allocate on contained nickel (proposed), as neither has an open price.
- **Copper and cobalt** stay in the matte. Split them at the refinery, not here.
- **Discard slag** is waste without credit. EU conclusions list reuse as abrasive or construction material, depending on metal content [6, BAT 176].

## Library interfaces

| Flow | Entry | Note |
| --- | --- | --- |
| Oxygen | `asu-1`, `oxygen` | Needs a low-pressure grade |
| Flux | `quartz-sand-1`, `silicon-dioxide` | Survey flux is only 90% SiO₂ |
| Coke | `coke-oven-1`, `metallurgical-coke` | Check fixed carbon and sulfur |
| Electricity | `power-generation-1`, `electricity` | Or a grid market |
| SO₂ gas | `sulfuric-acid-1`, `sulfur-dioxide` | **Not a direct fit:** that entry burns sulfur. Furnace gas needs a variant without the burner, with wet gas cleaning and drying |
| Fuel, electrodes | `heavy-fuel-oil`, `carbon-electrode` | Registry entries only |

`iron-steel-1` is a precedent for keeping metal, slag and gas accounts apart; it supplies nothing here. Proposed slugs are `nickel-concentrate`, `nickel-matte` (grades `flash-furnace` and `electric-furnace`) and `nickel-smelter-slag`. This brief adds none.

**Do not use the slug `nickel` for matte.** The open background activity `nickel` is a global mix of primary and secondary metal, so it is not a benchmark for this product either.

**Related briefs and issues:** [cobalt #776](776-cobalt-refining.md), copper smelting #777, nickel metal and alloys #1194, nickel compounds #1195, stainless steel #1159.

## Hazards and emissions

- **Molten matte and slag near water.** Granulation carries an explosion risk. It needs its own hazard study.
- **Sulfur dioxide.** The furnace gas holds about 30 vol% SO₂ [1]. An acid-plant trip must stop the feed (our judgement).
- **Nickel dust.** Nickel sulfides are carcinogenic by inhalation. Enclose dry concentrate and returned dust. The EU dust level for smelting sulfidic nickel feed is 2–5 mg/Nm³ [6, BAT 171].

## Open points

| Missing | Why it matters |
| --- | --- |
| Current concentrate assay with moisture, MgO, SiO₂, Cu, Co and As | Sets feed rate, flux, slag and acid |
| Matte split, slag rate and slag nickel from one campaign | Replaces the assumed quarter and the upper-bound recovery |
| Metered oxygen, fuel type, auxiliary power and steam export | Energy is incomplete without them |
| Dust rate, bleed and arsenic outlet | Full dust return is assumed |
| Stack SO₂, dust and nickel | No emissions are quantified here |
| Matte price or payable terms | Decides allocation against acid |
| Heat balance of the flash furnace | Tests the fuel and oxygen rates together |
| Refinery and pressure-leach plant data | Needed for the refined-nickel and mixed-intermediate entries |

**Next deliverable:** a block flow diagram with stream table, built on one current assay set. A person should first confirm matte as the first product.

<details>
<summary>Script for the calculated values</summary>

```python
Fe, S, O, H, C, Ni, Cu, Co = 55.845, 32.06, 15.999, 1.008, 12.011, 58.693, 63.546, 58.933
def split(total, ni_cu, ni_co):                 # Ni, Cu and Co from their sum and two ratios
    ni = total/(1 + 1/ni_cu + 1/ni_co)
    return ni, ni/ni_cu, ni/ni_co
def case(loss=0.0011, share=0.25):              # Ni in discard slag; metal share in EF matte
    ni, cu, co = split(0.155, 19, 39)
    slag = 4700.0
    for _ in range(200):                        # nickel and iron balances
        conc = (1000 + loss*slag)/ni
        metal = 1000 + conc*(cu + co) - (0.0006 + 0.0018)*slag
        f, e = (1 - share)*metal/0.70, share*metal/0.575
        slag = (0.30*conc - 0.048*f - 0.342*e)/0.39
    # iron around the electric furnace: 0.38 fslag + 0.30 coll = 0.39 slag + 0.342 e, coll = 0.02 fslag
    fslag = (0.39*slag + 0.342*e)/(0.38 + 0.30*0.02)
    coll = 0.02*fslag                           # collector concentrate, bypasses the flash furnace
    coke, elec = 0.030*fslag, 0.0008*fslag
    feo = 0.39*slag*(Fe + O)/Fe
    mox = slag*(loss*(Ni + O)/Ni + 0.0006*(Cu + O/2)/Cu + 0.0018*(Co + O)/Co)
    flux = slag - feo - mox - conc*(1 - 0.155 - 0.30 - 0.29) - 0.10*coke
    sio2 = 0.35*slag - 0.90*flux                # silica needed from the concentrate
    sgas = 0.29*conc - 0.22*f - 0.069*e
    so2 = sgas*(S + 2*O)/S
    dry, smelt = 0.0115*(conc + flux), 0.0235*(conc - coll + flux)
    burn = 0.87*2*O/C + 0.13*O/(2*H)            # kg O2 per kg oil
    oxid = (so2 - sgas) + (feo - 0.39*slag) + mox - slag*(loss + 0.0024) + 0.032*f + 0.014*e
    carbon = 0.90*coke + elec
    o2 = oxid + burn*(dry + smelt) + carbon*2*O/C
    co2 = (carbon + 0.87*(dry + smelt))*(C + 2*O)/C
    h2o = 0.13*(dry + smelt)*(2*H + O)/(2*H)
    ins = {"Dry concentrate": conc, "Flux": flux, "Coke": coke, "Electrodes": elec, "Fuel oil": dry + smelt, "Oxygen": o2}
    outs = {"Flash-furnace matte": f, "Electric-furnace matte": e, "Discard slag": slag, "SO₂": so2, "CO₂": co2, "H₂O": h2o}
    info = dict(recovery=1000/(conc*ni), matte=f + e, fslag=fslag, coll=coll, coke=coke, kwh=0.172*fslag, sio2=100*sio2/conc,
                acid=so2*98.07/(S + 2*O), furnace_o2=oxid + burn*smelt, dry=dry, smelt=smelt, wet=conc/0.93)
    return ins, outs, info
ins, outs, info = case()
k = 1000/info["matte"]
ins["**Total**"], outs["**Total**"] = sum(ins.values()), sum(outs.values())
for (a, x), (b, y) in zip(ins.items(), outs.items()):
    print(f"ROW | {a} | {x:,.1f} | {x*k:,.1f} | {b} | {y:,.1f} | {y*k:,.1f} |")
print({n: round(v, 3) for n, v in info.items()})
for kw in ({"loss": 0.005}, {"loss": 0.01}, {"share": 0.20}, {"share": 0.30}):
    i, o, r = case(**kw); print(kw, round(i["Dry concentrate"]), round(o["Discard slag"]), round(r["recovery"], 4))
nif = split(0.70, 13, 93)[0]; nis = nif/14.9; day = 38000/330           # survey tonnages, t/d
col = 0.02*530*split(0.155, 19, 39)[0]       # nickel in the collector, t/d
print("Ni/d", 116*nif + 530*nis, day, "EF share", (530*nis + col)/(116*nif + 530*nis + col), "slag", 530/day)
print("acid", (150000 + 12000*98.07/64.06)/38000, "O2 max", 7380*0.90*1.429*24/1000/day)
print("O2 kWh", info["furnace_o2"]/1.429*0.65, "ore", 10155/11.627, 11627/(10155e3*0.0018))
print("t/t", 306053/33551, 307651/40074)
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words; no table, figure or text is copied.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | Warner et al. (2007), [JOM World Nonferrous Smelter Survey, Part IV: Nickel: Sulfide](https://www.pyrometallurgy.co.za/Mintek/Files/2007NickelSurvey.pdf), *JOM* 59(4), 58–72. The same file holds Part III, Laterite (2006) | Table III, Harjavalta column; Tables II and III for other recoveries; Part III for mean furnace power | No open licence found; facts only |
| 2 | Boliden, [Interim Report Q4 2025](https://investors.boliden.com/sites/boliden-ir/files/pr/202602025006-1.pdf) | Pages 38 (Kevitsa) and 47 (Harjavalta) | Company report, no open licence found; facts only |
| 3 | Astikainen et al. (2024), *JOM* 76, 5445–5458, [doi:10.1007/s11837-024-06739-4](https://doi.org/10.1007/s11837-024-06739-4) | Introduction, experimental section, Table I | CC BY |
| 4 | USGS, [Mineral Commodity Summaries 2026, Nickel](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf) | World mine production | US public domain |
| 5 | Kevitsa concentrate characterisation, MDPI, [2673-4605/15/1/83](https://www.mdpi.com/2673-4605/15/1/83) | Table 1, SiO₂ only, through an automated page summary. Its 4.8% Ni is far below the survey feed | CC BY 4.0 |
| 6 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj) | BAT 171 and 176, through an automated summary of the [legislation.gov.uk copy](https://www.legislation.gov.uk/eudn/2016/1032/annex) | Official text; facts only |

**Not read.** The [EU reference document for non-ferrous metals (2017)](https://publications.jrc.ec.europa.eu/repository/handle/JRC107041) was unavailable. It is © European Union, with reproduction subject to acknowledgement and third-party rights. [Ullmann, Nickel](https://doi.org/10.1002/14356007.a17_157) is a licensed pointer only; it was not accessed and no value comes from it. The other sources listed in #786 were not checked, and none of their values is used.
