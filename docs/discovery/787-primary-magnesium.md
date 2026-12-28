# Primary magnesium metal: ingot from dolomite by the Pidgeon process

**Defined brief for [#787](https://github.com/ChemE-as-Code/process-library/issues/787)** (parent tracker #174). **Proposal: make unalloyed magnesium ingot, 99.8% Mg, from dolomite by vacuum reduction with purchased ferrosilicon, fired with semi-coke oven gas.** Electrolysis of magnesium chloride is a separate variant with its own evidence needs.

The issue text sets priority P2; a later comment on it says P1. A person should settle that.

This is an unreviewed brief. It reserves no process ID; maturity and review are not assessed. Numbers in brackets such as [1] point to the source register. **ASSUMED** marks our own choices, *calculated* marks results of the script on this page, and **OPEN** marks what we could not source.

Three findings shape the model:

- **Direct CO2 has two parts of similar size.** Dolomite releases 5.1 t per tonne of ingot. The fuel gas adds 6.7 to 9.3 t, depending on its composition (*calculated*). Only the first is well fixed.
- **Most of the electricity is used upstream.** The plant takes 1.23 MWh/t [2]. Its ferrosilicon takes 8.4 to 9.7 MWh/t (*calculated*).
- **No single plant with open data was found.** The inventory is an average of Chinese producers, so the site below is a model site.

## Scope

**In scope:** magnesium as the metal. **Out of scope:** magnesia, magnesium hydroxide, chloride, sulfate and other compounds. They are covered by #1074. Calcined dolomite occurs here only as an intermediate.

**Primary, secondary and alloy metal are kept apart:**

| Activity | Purchased feed | Saleable product |
| --- | --- | --- |
| **Primary metal (this brief)** | Dolomite and ferrosilicon | Unalloyed ingot |
| Remelting | Magnesium scrap | Secondary alloy or ingot |
| Alloying | Primary or secondary metal plus aluminium, zinc or manganese | Alloy ingot, heavier than its magnesium content |

Record scrap, primary metal, alloying elements and saleable alloy as four separate masses. Remelting has none of the reduction burden and must not be averaged into this process.

## Feed, product and basis

| Item | Proposal | Status |
| --- | --- | --- |
| Functional unit | 1 t unalloyed magnesium ingot at the plant gate, before packing | Choice |
| Grade | At least 99.8% Mg, the usual commercial purity [5] | Reference; impurity limits **OPEN** |
| Magnesium feed | Dolomite: 22.13% MgO, 30.12% CaO, 47.04% loss on ignition | One Shanxi sample [3], taken as the design feed |
| Reductant | Ferrosilicon: 76.1% Si, 19.7% Fe | One sample [3] |
| Energy carrier | Semi-coke oven gas, 8.14 MJ/m³ [1] | The fuel behind 64% of surveyed Chinese output in 2019 [2] |
| Capacity | 15,000 t/a, 8,000 h/a | **ASSUMED**; the size of Turkey's smelter capacity [4] |
| Site | One plant in northern China beside a semi-coke works | **ASSUMED** model site |

**Scale evidence.** The USGS estimates world primary output at 1.1 million t in 2025, with 950,000 t from China. Turkey made 15,000 t and Israel 20,000 t [4]. China produces almost only by the Pidgeon process [2]. US primary production stopped in 2022 [4].

### Route variants

| Variant | Scale evidence | What it still needs |
| --- | --- | --- |
| **Pidgeon with other fuels** | Producer gas, coke oven gas and natural gas are all in use [2] | Own gas use and composition. The natural-gas plants burn coal powder in the calciner [2] |
| Carnallite electrolysis | Dead Sea Magnesium: capacity 24,000 t/a, about 21,000 t made in 2019 [6] | Split of heat and power, coke use, co-product allocation |
| Brine electrolysis, Qinghai | First stage announced at 100,000 t/a [7]; still ramping up in 2020 [2] | Evidence of actual output; dehydration energy |
| Modified Bolzano, silicothermic | One plant in Brazil [2]; the USGS lists 20,000 t for the country [4] | Any open inventory |

## Flowsheet

1. **Calcine** dolomite in a rotary kiln at about 1,000–1,200 °C [2].
2. **Grind and mix** the calcined dolomite with ferrosilicon and fluorspar, which acts as a catalyst [2].
3. **Briquette** the mix.
4. **Reduce** in batches in externally heated steel retorts at about 1,200 °C under vacuum [1]. Papers give about 10 Pa [3] and a cycle of 10–14 h [8]. Magnesium vapour condenses as solid crowns at the cold end.
5. **Refine** the crowns by remelting with flux. Sulfur protects the melt from burning [1].
6. **Cast** ingots.

Steps 1, 5 and 6 can be modelled as steady. Step 4 is a batch step across many retorts, so it needs a cycle schedule. Retorts last about 60 days [1] and are a consumable.

**Inside the boundary:** dolomite receipt to ingot, including slag discharge and gas cleaning. **Outside:** quarrying, ferrosilicon and semi-coke production, slag use, alloying and packing.

## Reactions

```text
Calcination   CaMg(CO3)2 -> CaO·MgO + 2 CO2
Reduction     2 CaO·MgO + Si(Fe) -> 2 Mg(g) + Ca2SiO4 + (Fe)
Melt cover    S + O2 -> SO2
```

Stoichiometry sets a floor per tonne of magnesium: 7.59 t of pure dolomite, 0.58 t of silicon and 3.62 t of CO2 (*calculated*). Practice needs clearly more.

## Screening balance

The consumption factors come from a survey average [1]: per kg of magnesium, 10.5 kg dolomite, 1.05 kg ferrosilicon, 0.13 kg fluorspar, 0.096 kg flux and 0.003 kg sulfur. The source ties the first two to *raw* magnesium. We apply that basis to all five (**ASSUMED**). Refining yields 97.5% [1], so 1 t of ingot needs 1,025.6 kg of crowns.

| In, kg per t ingot | | Out, kg per t ingot | |
| --- | ---: | --- | ---: |
| Dolomite | 10,769.2 | Magnesium ingot | 1,000.0 |
| Ferrosilicon | 1,076.9 | CO2 from dolomite | 5,065.8 |
| Fluorspar | 133.3 | Reduction slag [2] | 5,600.0 |
| Refining flux | 98.5 | Kiln and handling dust, by difference | 288.0 |
| Sulfur | 3.1 | Refining dross with flux | 124.1 |
| Oxygen from air | 3.1 | SO2, upper limit | 6.1 |
| **Total** | **12,084.1** | **Total** | **12,084.1** |

Fuel, combustion air and flue gas are left out here. **The dust row closes the balance, so the equal totals prove nothing by themselves.** It equals 5% of the calcined dolomite, which is plausible but unmeasured. The loss on ignition is counted entirely as CO2. Crowns are counted as pure magnesium, and oxygen picked up by the dross is ignored.

**Magnesium balance** (*calculated*):

| Where the magnesium goes | kg per t ingot | % of feed |
| --- | ---: | ---: |
| Ingot | 1,000.0 | 69.6 |
| Unreacted MgO in slag | 339.0 | 23.6 |
| Dust | 72.6 | 5.0 |
| Dross | 25.6 | 1.8 |
| **Dolomite feed** | **1,437.2** | **100.0** |

**Slag** by species, *calculated* from the reaction: 3,634 kg Ca2SiO4, 714 kg CaO, 562 kg MgO, 484 kg residual ferrosilicon, 133 kg CaF2 and 73 kg minor oxides. About half of the slag is reused, for example in cement [2].

**Plausibility.** A review quotes Chinese performance limits [8]. Our balance does not meet all of them:

| Indicator | This balance | Limit in [8] |
| --- | ---: | ---: |
| Dolomite, t per t Mg | 10.8 | below 10.5 |
| Ferrosilicon, t per t Mg | 1.08 | below 1.05 |
| Magnesium recovery | 75% in reduction, 70% overall | above 80% |
| Silicon utilisation | 72% | above 75% |
| Refining recovery | 97.5% | above 96% |

If the 10.5 factor were per tonne of *ingot*, overall recovery would be 71% and dolomite CO2 4.9 t. That does not explain the gap. A dolomite assay and a slag assay from one plant would.

**Plant size.** At 15,000 t/a the plant makes 1.9 t/h of ingot, takes 162,000 t/a of dolomite and leaves 84,000 t/a of slag (*calculated*). The number of retorts is **OPEN**, because no charge per retort was sourced.

## Energy

| Step | Semi-coke oven gas, m³/t [2] | Heat, GJ/t (*calculated*) | Electricity, kWh/t [2] |
| --- | ---: | ---: | ---: |
| Calcination | 5,800 | 47.2 | 300 |
| Briquetting | – | – | 220 |
| Reduction | 6,500 | 52.9 | 580 |
| Refining | 950 | 7.7 | 130 |
| **Total** | **13,250** | **107.9** | **1,230** |

Gas volumes are the 2019 survey; the heating value is from the 2013 study, which the 2020 update keeps. The electricity figures average all fuels.

- **Total site energy** is 112 GJ/t, or 3.8 t of coal equivalent. The review's limit is 4.5 t [8].
- **Calcination looks wasteful.** It uses 8.3 GJ per tonne of calcined dolomite. [`lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) needs 3.6 GJ per tonne of quicklime in a regenerative shaft kiln. The products differ, but the gap marks heat recovery as the first design option.
- **Ferrosilicon** carries another 8.4–9.7 MWh/t, from the 7.8–9.0 kWh/kg that producers report [1]. This belongs to the supplier's dataset, not to the plant.

## Carbon dioxide, kept in separate accounts

Do not merge these rows into one number. They have different causes and different certainty.

| Account | t CO2 per t ingot | Basis |
| --- | ---: | --- |
| **Process:** dolomite | 5.1 | *Calculated* from the assay |
| **Fuel:** semi-coke oven gas | 6.7–7.3 | *Calculated*, standard gas of [1] |
| Same, alternative gas of [1] | 8.6–9.3 | *Calculated* |
| **Electricity:** 1.23 MWh | **OPEN** | Each 0.1 t/MWh of grid intensity adds 0.12 t |
| **Upstream:** ferrosilicon | **OPEN** | See below |

- **Fuel.** Each range reflects the reference temperature of the gas volume, 25 °C or 0 °C. The source uses 25 °C for gas masses but does not state it for the consumption survey. For the alternative gas we kept the same volume, though a richer gas should need less.
- **Ferrosilicon.** The two DLR reports disagree widely on direct furnace emissions: 0.02 kg CO2 per kg alloy as measured [1], and up to 4 kg/kg as a later estimate [2]. That is 0.02 to 4.3 t per tonne of ingot (*calculated*). The higher end fits the carbon balance in our own open `ferrosilicon` activity, 3.0 kg/kg.
- **Burden of the fuel gas.** The gas is a by-product of semi-coke. Whether it arrives with an upstream share or free is a system-model decision. The combustion CO2 counts here in either case.

We do not quote the published cradle-to-gate footprints. They rest partly on licensed background data, and they mix the accounts above.

## Electrolytic comparator

The site-specific inventory for the Israeli carnallite plant [1, Table 9] is the best open starting point for a second model:

| Item | Per kg Mg | Check (*calculated*) |
| --- | ---: | --- |
| Carnallite | 11.4 kg | Equals the stoichiometric 11.43 kg, so it includes no losses |
| Heat and electricity for dehydration and chlorination | 55.4 MJ | Split is confidential |
| Cell electricity | 14 kWh | Implies 6.3 V per unit of current efficiency |
| Casting and other electricity | 4 kWh | – |
| Chlorine co-product | up to 2.5 kg | Stoichiometric maximum 2.92 kg |
| Spent electrolyte, rich in KCl | about 5.5 kg | – |

At this site chlorine goes to bromine production, and chlorine demand can limit magnesium output [6]. The metal therefore cannot be modelled without a co-product allocation. Pidgeon has no such problem, which is one reason to model it first. The others are its share of world output and its open inventory.

## Library interfaces

| Flow | Entry | Fit |
| --- | --- | --- |
| Dolomite | Open background use `dolomite` | Proxy from crushed limestone. The chemical has no recorded composition |
| Ferrosilicon | `ferrosilicon` in `lci/open/ferroalloys.yaml` | 75% Si, a screening estimate. The right feed link |
| Silicon metal | [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1) | **Not the feed.** Its furnace is a template for a ferrosilicon plant |
| Calcination | [`lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) | Method only: it burns limestone in a different kiln |
| Hydrated lime | [`hydrated-lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrated-lime-1) | Possible reagent for SO2 removal, not needed in the core balance |
| Fuel gas | [`coke-oven-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/coke-oven-1) | Not equivalent. Its gas has twice the heating value in [1]; it could feed the coke-oven-gas variant |
| Electricity | [`power-generation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-1) or a grid market | 2.3 MW at the assumed capacity |
| Slag | [`cement-clinker-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cement-clinker-1) | Possible outlet; MgO and fluoride limits **OPEN** |
| Chlorine (electrolytic variant) | [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Reference for the co-product, not an input |

**Registry.** `magnesium`, `dolomite`, `ferrosilicon`, `calcium-fluoride`, `sulfur`, `sulfur-dioxide` and `carbon-dioxide` exist. Needed later: calcined dolomite, semi-coke oven gas, magnesium reduction slag and refining flux. This brief adds none.

**Existing estimate to replace.** `magnesium-pidgeon-process` in `lci/open/chemicals-feeds-b.yaml` already supplies two processes with magnesium. It differs from the sourced values:

| Per kg Mg | Existing estimate | This brief |
| --- | ---: | ---: |
| Dolomite, kg | 7.59 (stoichiometric) | 10.8 |
| Heat, MJ | 120, from coal | 108, from semi-coke oven gas |
| Electricity, kWh | 4.0 | 1.23 |
| Reductant | 0.58 kg silicon metal | 1.08 kg ferrosilicon |
| Direct CO2, kg | 15.8 | 11.8–14.4 |

A future dataset should replace that activity. This brief does not change it.

**Related issues.** #1074 (magnesium compounds), #1163 (titanium by the Kroll process, which consumes magnesium and returns its chloride) and #841 (aluminium alloys, a main user).

## Hazards and emissions

These points are our engineering judgement unless a source is given.

- **Metal fire.** Molten magnesium burns in air, and water makes it worse by releasing hydrogen. Refining needs a cover, dry tools and dry moulds.
- **Retort opening.** Fine condensed magnesium can ignite when air enters a hot retort.
- **Cover agent.** Sulfur gives SO2. Some electrolytic and casting plants have used SF6 or R134a, which are strong greenhouse gases [1]. Any such gas must be its own elementary flow.
- **Fuel gas.** Semi-coke oven gas contains about 11% CO [1] and is toxic. Its sulfur content is **OPEN**, so stack SO2 is too.
- **Dust.** Calciner, grinding and slag handling need filters. Cooling slag falls to powder as its calcium silicate changes phase [3].

## Open points

| Missing | Why it matters |
| --- | --- |
| A named Pidgeon plant with mass and energy data | The issue asks for one site; we have a national average |
| Charge per retort, retort count and plant vacuum | Sets the batch schedule and the pump duty |
| Dolomite, dust and slag assays from one plant | Would explain the low magnesium recovery |
| Reference state and composition of the semi-coke oven gas | Moves fuel CO2 by up to 2.6 t/t |
| Impurity limits of the 99.8% grade | ASTM B92/B92M was not read |
| Flux composition, dross treatment, metal in dross | Refining losses and waste class |
| Grid intensity and ferrosilicon furnace emissions | Two of the main CO2 accounts |
| Retort steel use per tonne of metal | A consumable without a sourced rate |

**Next deliverable:** a block flow diagram and stream table at 1,875 kg/h of ingot, with a retort cycle schedule. A person should first confirm the priority, the Pidgeon route and the use of a national average in place of a named site.

<details>
<summary>Script for the calculated values</summary>

```python
Mg, Ca, O, Si, C, Cl, K, H, S = 24.305, 40.078, 15.999, 28.085, 12.011, 35.45, 39.098, 1.008, 32.06
MGO, CAO, SIO2, CO2 = Mg+O, Ca+O, Si+2*O, C+2*O
crown = 1000/0.975                                   # kg raw Mg per t ingot, melting yield [1]
dol, fesi, caf2, flux, sulf = (crown*x for x in (10.5, 1.05, 0.13, 0.096, 0.003))
wMgO, wCaO, wCO2, wSi, wFe = .2213, .3012, .4704, .7610, .1969   # [3]
rest = 1-wMgO-wCaO-wCO2
slag = 5600.0                                        # [2]
co2 = dol*wCO2; dolime = dol-co2
kept = slag+crown-fesi-caf2; dust = dolime-kept; k = kept/dolime
mg_in = dol*wMgO*Mg/MGO; mg_ch = mg_in*k
print("crown", crown, "dol", dol, "fesi", fesi, "caf2", caf2, "flux", flux, "S", sulf)
print("CO2", co2, "stoich CO2", dol*(wMgO/MGO+wCaO/CAO)*CO2, "dolime", dolime, "dust", dust, 100*dust/dolime)
print("Mg in", mg_in, "to ingot %", 1e5/mg_in, "to crown %", 100*crown/mg_in, "reduction %", 100*crown/mg_ch, "Si util %", 100*crown/Mg/2*Si/(fesi*wSi), "Si/2MgO", (fesi*wSi/Si)/(mg_ch/Mg/2))
o2s = sulf/S*2*O; dross = crown-1000+flux
I = dict(dolomite=dol, FeSi=fesi, CaF2=caf2, flux=flux, S=sulf, O2=o2s)
P = dict(ingot=1000, CO2=co2, slag=slag, dust=dust, dross=dross, SO2=sulf+o2s)
for d in (I, P): print({a: round(b,1) for a, b in d.items()}, round(sum(d.values()),1))
# slag by species, independent of the slag total
n = crown/Mg/2                                       # kmol Si used = kmol Ca2SiO4
sp = dict(Ca2SiO4=n*(2*CAO+SIO2), CaO=dol*k*wCaO-2*n*CAO, MgO=(mg_ch-crown)/Mg*MGO, FeSi=fesi-n*Si, CaF2=caf2, minor=dol*k*rest)
print({a: round(b,1) for a, b in sp.items()}, "sum", sum(sp.values()))
print("Mg split kg: ingot 1000, dross", crown-1000, "slag", mg_ch-crown, "dust", mg_in-mg_ch, "sum", mg_in)
print("charge/crown", (kept+fesi+caf2)/crown, "charge t/t", kept+fesi+caf2)
gas = dict(calcination=5800, reduction=6500, refining=950); E = {a: v*8.14e-3 for a, v in gas.items()}
print({a: round(v,1) for a, v in E.items()}, sum(E.values()), "GJ/t dolomite", E["calcination"]/dol*1e3, "GJ/t dolime", E["calcination"]/dolime*1e3)
for name, x in (("std", .026+.106+.142+2*.004), ("alt", .075+.160+.104+2*.010)):
    for v in (24.465, 22.414):
        f = x*CO2/v; print(name, v, "kg/m3", f, {a: round(g*f/1000,2) for a, g in gas.items()}, 13.25*f)
print("tce", (sum(E.values())+1.23*3.6)/29.3076, "FeSi MWh", [fesi*x/1000 for x in (7.8, 9.0)], "elec GJ", 1.23*3.6)
print("FeSi CO2 t", [fesi*x/1000 for x in (.01856, 3.0272, 4)])
print("per kg stoich dolomite", (2*CO2+CAO+MGO)/Mg, "CO2", 2*CO2/Mg, "Si", Si/2/Mg)
far = 2*96485.33/3600/Mg; carn = K+3*Cl+Mg+6*(2*H+O)
print("Faraday kWh/kg/V", far, 14/far, "carnallite", carn/Mg, "Cl2", 2*Cl/Mg, "KCl", (K+Cl)/Mg)
print("t/h at 15 kt/a", 15000/8000, "dolomite kt/a", dol*15/1000, "slag", slag*15/1000, "FeSi", fesi*15/1000, "gas m3/h", 13250*1.875, "MWe", 1.23*1.875, "CaF2 t/a", caf2*15)
print("per-ingot basis: dol 10500 -> ingot %", 1e5/(10500*wMgO*Mg/MGO), "CO2", 10500*wCO2)
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words; no table, figure or text is copied. Sources without an open licence were used for single facts only.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Ehrenberger (2013), [Life Cycle Assessment of Magnesium Components in Vehicle Construction](https://elib.dlr.de/87332/1/2013-12_IMA_LCA-Study_Report_Part-I-and-II_incl-summary.pdf), DLR | Chapter 3, pp. 24–37: Tables 2–9. Data for 2011 | No licence found; facts only. Survey values used, no background-database values |
| 2 | Ehrenberger (2020), [Carbon Footprint of Magnesium Production and its Use in Transport Applications](https://elib.dlr.de/140926/1/2020-10-30_IMA_LCA-Study_Report_Update.pdf), DLR | pp. 10–23: Tables 1–2. Data for 2019 | As [1] |
| 3 | Chen et al. (2022), *Materials* 15, 6009, [doi:10.3390/ma15176009](https://doi.org/10.3390/ma15176009) | Sections 1–3, Table 1. Laboratory study | CC BY 4.0 |
| 4 | USGS, [Mineral Commodity Summaries 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026_ver.1.2.pdf#page=126), Magnesium Metal, pp. 122–123 | Full chapter | US public domain |
| 5 | SCRREEN2, [Magnesium factsheet](https://scrreen.eu/wp-content/uploads/2023/03/SCRREEN2_factsheets_MAGNESIUM.pdf) | pp. 19–24 | No licence checked; facts only |
| 6 | Israel Chemicals Ltd., [annual report on Form 20-F for 2019](https://www.sec.gov/Archives/edgar/data/941221/000117891320000718/zk2024107.htm) | Magnesium statements in the business overview, through an automated page extract | Company filing; facts only |
| 7 | Magontec, [Qinghai brochure](https://magontec.com/wp-content/uploads/2018/02/Magontec-Brochure_FINAL_Web2_SinglePages.pdf) | Part: p. 5, project scale | Company brochure; facts only |
| 8 | Xu, Zhang and Li (2023), *Materials* 16, 3340, [doi:10.3390/ma16093340](https://doi.org/10.3390/ma16093340) | Part: performance limits and Pidgeon comparison | CC BY 4.0. A review, so second-hand |

Atomic weights in the script are the IUPAC abridged values, not looked up again.

**Not read.**

- Huang et al. (2023), [doi:10.1016/j.crcon.2023.10.002](https://doi.org/10.1016/j.crcon.2023.10.002), models magnesium made in Fugu County, China, from local data. The download was blocked. It is the first source to try for a site-specific inventory.
- An [Argonne report of 2014](https://publications.anl.gov/anlpubs/2014/09/107574.pdf) with a Pidgeon input table was blocked too.
- ASTM B92/B92M was not read.
- Ullmann's [Magnesium](https://doi.org/10.1002/14356007.a15_559) and [Magnesium Alloys](https://doi.org/10.1002/14356007.a15_581) are licensed. They are pointers only and gave no value here.
