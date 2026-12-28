# Primary magnesium metal: ingot from dolomite at the Kar Mineral plant, Türkiye

**Defined brief for [#787](https://github.com/ChemE-as-Code/process-library/issues/787)** (parent tracker #174). **Proposal: model the 15,000 t/a Pidgeon plant of Kar Mineral near Çifteler and Emirdağ in central Türkiye.** It makes unalloyed magnesium ingot of nominal grade 99.80% Mg from its own dolomite and purchased ferrosilicon. The fuel is natural gas.

**Priority: P1, settled.** The maintainer raised it from the P2 of the issue text in a [comment of 2026-12-08](https://github.com/ChemE-as-Code/process-library/issues/787#issuecomment-7525073351).

This is an unreviewed brief. It reserves no process ID; maturity and review are not assessed. Numbers in brackets such as [1] point to the source register.

Every value carries one of these evidence classes:

| Class | Meaning |
| --- | --- |
| **Site, plan** | Reported for this plant, from its planning data of 2014–2015 |
| **Site, owner** | Published by the plant's owner once it was running |
| **Class** | Typical for horizontal-retort Pidgeon plants, not stated for this one |
| **Region** | Average of Chinese producers; comparison only |
| **ASSUMED** | Our own choice |

*Calculated* marks results of the script on this page. **OPEN** marks what we could not source.

Three findings shape the model:

- **The site inventory is a plan, not a measurement.** It closes within 0.4%, but no operating balance was found.
- **Direct CO2 has two parts of similar size.** Calcining dolomite releases up to 4.9 t per tonne of ingot, and burning natural gas adds 5.5 t (*calculated*).
- **Most of the electricity is used upstream.** The plant takes 1.92 MWh/t; its ferrosilicon takes 8.9 MWh/t [9].

## Reference site

| Fact | Value | Class | Source |
| --- | --- | --- | --- |
| Plant | First primary magnesium plant in Türkiye. Built by Esan Eczacıbaşı, now Kar Mineral Madencilik | Site, owner | [10, slides 5, 9], [18] |
| Location | Tepeköy, Emirdağ district, Afyonkarahisar Province. Its owners also call it the Çifteler or Eskişehir plant | Site | [18], [12, slides 1, 5], [14, p. 47.17] |
| Process | Pidgeon, in horizontal retorts | Site | [10, slide 13], [11, slide 10] |
| Capacity | 15,000 t/a, first phase | Site, owner | [10, slide 9] |
| Dolomite | Own mine, 300 m from the plant | Site, plan | [9, p. 4] |
| Energy carrier | Natural gas from a dedicated 40 km pipeline | Site, owner | [10, slides 8, 24] |
| Electricity | Grid, gas-fired cogeneration and solar | Site, owner | [10, slides 25–27] |
| Calciner | Rotary kiln, 300 t/d of calcined dolomite | Site, owner | [10, slide 15] |
| Reduction | 16 furnaces, 10 of them running in 2017 | Site, owner | [10, slide 18] |
| Nominal grades | 99.80, 99.90 and 99.95% Mg | Site, owner | [10, slide 21] |

**Same plant, two owners.** The site study is titled for Kar Mineral in the copy we read [9]. Esan's 2017 slides quote a result of that study as their own plant's [10, slide 28]. A smelter in Türkiye restarted in May 2019 under new ownership after a year's closure [15]; we take it to be this one.

**Actual output is disputed.** The USGS estimates 14,000 t for 2017, 4,000 t for 2018 [14, p. 47.8] and 15,000 t for 2025 [4]. A market report of 2026 estimates only 5,000–8,000 t/a [16]. The model uses design capacity.

**Why this site.** It is the only Pidgeon plant for which we found a named owner, an open mass and energy inventory and a product data sheet together. The process is also the dominant one: China makes about 950,000 t of the world's 1.1 million t [4], almost only by this route [2].

## Scope

**In scope:** magnesium as the metal. **Out of scope:** magnesia, magnesium hydroxide, chloride, sulfate and other compounds. They are covered by #1074. Calcined dolomite occurs here only as an intermediate.

**Primary, secondary and alloy metal are kept apart:**

| Activity | Purchased feed | Saleable product |
| --- | --- | --- |
| **Primary metal (this brief)** | Ferrosilicon; dolomite comes from the own mine | Unalloyed ingot |
| Remelting | Magnesium scrap | Secondary alloy or ingot |
| Alloying | Primary or secondary metal plus aluminium, zinc or manganese | Alloy ingot, heavier than its magnesium content |

Record scrap, primary metal, alloying elements and saleable alloy as four separate masses. Remelting has none of the reduction burden and must not be averaged into this process. The site also offers alloys [10, slide 21]; they are left out here.

## Feed, product and basis

| Item | Proposal | Class |
| --- | --- | --- |
| Functional unit | 1 t unalloyed magnesium ingot at the plant gate, before packing | Choice |
| Nominal grade | 99.80% Mg [13]; a grade name, not a guaranteed minimum | Site, owner |
| Informational averages for this grade | 0.040% Fe, 0.030% Al, 0.050% Mn, 0.050% Ca and 0.0005% Ni [13]; not guaranteed maximum limits | Site, owner |
| Model purity target | At least 99.80% Mg, set equal to the nominal grade | **ASSUMED**; the guaranteed specification is **OPEN** |
| Dolomite | Pure dolomite with 5.7% inert rock, chosen to match the site's 45% calcination loss | **ASSUMED**; the site assay is **OPEN** |
| Ferrosilicon | 75% Si | Class [11, slide 9]; bought from Russia and Asia (Site, plan [9, p. 4]) |
| Fuel | Natural gas, 36.6 MJ/m³ | *Calculated* from two site figures, see Energy |
| Operation | 15,000 t/a in 8,000 h/a | Capacity: Site. Hours: **ASSUMED** |

**Why the grade is not a specification.** The data sheet labels its magnesium value as a minimum and its impurity values as maxima. Its footnote, however, calls all of them average analysis results, given for general information only [13]. We follow the footnote. The model sets no impurity limits until a guaranteed specification is found.

### Route variants

| Variant | Scale evidence | What it still needs |
| --- | --- | --- |
| Pidgeon with semi-coke oven gas | 64% of surveyed Chinese output in 2019 [2] | A named plant. The open data are a regional average |
| Carnallite electrolysis | Dead Sea Magnesium: capacity 24,000 t/a, about 21,000 t made in 2019 [6] | Split of heat and power, coke use, co-product allocation |
| Brine electrolysis, Qinghai | First stage announced at 100,000 t/a [7]; still ramping up in 2020 [2] | Evidence of actual output; dehydration energy |
| Modified Bolzano, silicothermic | One plant in Brazil [2]; the USGS lists 20,000 t for the country [4] | Any open inventory |

## Flowsheet

The sequence is the site's own [9, p. 4]. Operating conditions are not published for the site, so they come from the other classes.

| Step | Site evidence | Conditions from elsewhere |
| --- | --- | --- |
| 1. Calcine dolomite | Rotary kiln, natural gas | 1,000–1,200 °C (Region [2]) |
| 2. Grind and mix | Ferrosilicon and fluorspar are added | – |
| 3. Briquette | Yes | – |
| 4. Reduce under vacuum | Gas-fired furnaces; retorts last 90 days [9, Fig. 3] | 1,250 °C, below 15 Pa, 10–12 h per cycle, 27–32 kg per crown (Class [11, slides 12, 29]) |
| 5. Refine the crowns | Remelting with flux, SO2 as cover gas, 98% yield | – |
| 6. Cast | Ingots of 8 and 12 kg [13] | – |

Steps 1, 5 and 6 can be modelled as steady. Step 4 is a batch step across many retorts, so it needs a cycle schedule. Retorts are a consumable; the site casts its own and remelts worn ones [12, slides 13–14].

**Inside the boundary:** dolomite receipt to ingot, including slag discharge, gas cleaning and the cogeneration unit. **Outside:** quarrying, ferrosilicon production, slag use, alloying and packing.

## Reactions

```text
Calcination   CaMg(CO3)2 -> CaO·MgO + 2 CO2
Reduction     2 CaO·MgO + Si(Fe) -> 2 Mg(g) + Ca2SiO4 + (Fe)
Fuel          CH4 + 2 O2 -> CO2 + 2 H2O
```

Stoichiometry sets a floor per tonne of magnesium: 7.59 t of pure dolomite, 0.58 t of silicon and 3.62 t of CO2 (*calculated*). Practice needs clearly more.

## Screening balance

All masses are **Site, plan** values [9, Fig. 3], scaled to 1 t of ingot. The CO2 row and the residual are *calculated*.

| In, kg per t ingot | | Out, kg per t ingot | |
| --- | ---: | --- | ---: |
| Dolomite | 10,800 | Magnesium ingot | 1,000 |
| Ferrosilicon | 1,050 | Calcination loss, counted as CO2 | 4,860 |
| Fluorspar | 150 | Reduction slag | 6,080 |
| Refining flux | 33 | Refining waste | 50 |
| | | Unexplained residual | 43 |
| **Total** | **12,033** | **Total** | **12,033** |

Intermediates: 5,940 kg of calcined dolomite, 7,100 kg of briquettes and 1,020 kg of crowns. Fuel, combustion air, cover gas and flue gas are left out.

**What the balance shows.** The residual is 0.4% of the feed. Mixing accounts for 40 kg of it and refining for 3 kg; reduction closes exactly. That is expected of planning data and does not prove the plant runs this way. Kiln dust is not listed, so any dust is hidden in the calcination loss and the CO2 figure is an upper limit.

**Magnesium balance** (*calculated*, with the assumed dolomite; crowns counted as pure magnesium):

| Where the magnesium goes | kg per t ingot | % of feed |
| --- | ---: | ---: |
| Ingot | 1,000 | 74.5 |
| Unreacted MgO in slag | 322 | 24.0 |
| Refining waste | 20 | 1.5 |
| **Dolomite feed** | **1,342** | **100.0** |

With pure dolomite the feed would hold 1,424 kg and overall recovery would fall to 70%. Silicon utilisation is 75% (*calculated*).

**Check against the site's slag.** Esan published an analysis of its reduction by-product: 62.0% CaO, 27.0% SiO2 and at most 6% MgO [12, slide 17]. It does not fit the plan:

- **Slag mass.** Even pure dolomite brings too little calcium for 6,080 kg of such slag. The limit is about 5,480 kg (*calculated*). The class figure is 5,450 kg [11, slide 9].
- **MgO.** The plan leaves 534 kg MgO in the slag, or 8.8% (*calculated*), above the analysed limit.

The running plant may therefore recover more magnesium than planned. The two sources differ in date, and the sampling is unknown, so this stays **OPEN**.

**Plant size** (*calculated* at 15,000 t/a): 1.9 t/h of ingot, 162,000 t/a of dolomite and 91,200 t/a of slag. The kiln would run 297 days a year at its rated 300 t/d, which fits the capacity. With the class values for crown mass and an 11–12 h cycle, the plant needs about 660–850 retorts, or 41–53 in each of the 16 furnaces.

## Site data against class and region

These columns must not be mixed. Only the first one feeds the reference case.

| Per t ingot | **Site, plan** [9] | Class [11, slides 9, 12] | Region, semi-coke gas [1, 2] |
| --- | ---: | ---: | ---: |
| Dolomite, t | 10.8 | 10.8–11.5 | 10.8 |
| Ferrosilicon, t | 1.05 | 1.08 | 1.08 |
| Fluorspar, t | 0.15 | 0.15–0.19 | 0.13 |
| Refining flux, t | 0.033 | 0.14 | 0.098 |
| Reduction slag, t | 6.08 | 5.45 | 5.6 |
| Fuel | Natural gas, 2,660 m³ | Natural gas, 2,200 m³ | Semi-coke oven gas, 13,250 m³ |
| Fuel heat, GJ (*calculated*) | 97 | 81 | 108 |
| Electricity, MWh | 1.92 | 2.2 | 1.23 |
| Retort life, days | 90 | – | 60 |

- **Class** values come from a 2023 talk by İlhan Göknel, who directed this plant in 2016 [17]. The talk names the plant but presents the figures as typical of the process, so we do not credit them to the site. The heat uses the site's heating value.
- **Region** values are survey averages of Chinese producers. We scaled the materials from raw metal to ingot with the 97.5% melting yield in [1] (*calculated*).
- A review quotes Chinese performance limits: dolomite below 10.5 t, ferrosilicon below 1.05 t, magnesium recovery above 80% and silicon utilisation above 75% [8]. The site plan sits at or outside all four.

## Energy

All inputs are **Site, plan** [9, Fig. 3].

| Step | Natural gas, m³/t | Heat, GJ/t (*calculated*) | Electricity, kWh/t |
| --- | ---: | ---: | ---: |
| Calcination | 1,280 | 46.9 | 470 |
| Grinding, mixing and briquetting | – | – | 450 |
| Reduction | 1,380 | 50.6 | 204 |
| Refining | – | – | 800 |
| **Total** | **2,660** | **97.4** | **1,924** |

- **Cross-check.** A later DLR report lists this plant's energy per step for 2014, 104.4 GJ/t in all [2, Table 4]. Subtracting the electricity gives the same heating value, 36.6 MJ/m³, for both gas-fired steps (*calculated*). The two reports appear to share their data, so this confirms our reading, not the plant.
- **Against the region.** Chinese natural-gas plants reported 79.2 GJ/t for 2019 [2, Table 4]. They burn coal powder in the calciner [2], so they are not like for like.
- **Calcination looks wasteful.** It uses 7.9 GJ per tonne of calcined dolomite (*calculated*). [`lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) needs 3.6 GJ per tonne of quicklime in a regenerative shaft kiln. The products differ, but the gap marks heat recovery as the first design option.
- **Power supply.** The plan was 55% grid, 30% cogeneration and 15% solar [9, p. 5]. Esan's chart for March 2017 shows 25%, 56% and 19% [10, slide 27]. Gas burned in the cogeneration unit is not listed in the inventory and is **OPEN**.

## Carbon dioxide, kept in separate accounts

Do not merge these rows into one number. They have different causes and different certainty.

| Account | t CO2 per t ingot | Class and basis |
| --- | ---: | --- |
| **Process:** dolomite | up to 4.9 | Site, plan: calcination loss |
| **Fuel:** natural gas in kiln and furnaces | 5.5 | Site, plan: gas use, with the IPCC default of 56.1 kg/GJ (*calculated*) |
| **Fuel:** gas for cogeneration | **OPEN** | Not in the inventory |
| **Electricity:** grid share | **OPEN** | Each 0.1 t/MWh of grid intensity adds 0.11 t at the planned 55% share (*calculated*) |
| **Upstream:** ferrosilicon furnace | 0.3 to 4.2 | Not site data, see below |

- **Regional comparison.** Semi-coke oven gas would give 6.7 to 9.3 t of fuel CO2, depending on gas composition and reference temperature (*calculated* from [1, 2]). This range does not apply to the site.
- **Ferrosilicon.** The site study models the furnace at 0.34 t of direct CO2 [9, Fig. 4]. A later DLR estimate of up to 4 kg per kg of alloy [2] gives 4.2 t (*calculated*). Our own open `ferrosilicon` activity, at 3.0 kg/kg, gives 3.2 t. The low value does not fit the carbon balance.

We do not quote the published cradle-to-gate footprints of the site. They rest partly on licensed background data, and they mix the accounts above.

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

At the Israeli plant chlorine goes to bromine production, and chlorine demand can limit magnesium output [6]. The metal therefore cannot be modelled without a co-product allocation. Pidgeon has no such problem, which is one reason to model it first. The others are its share of world output and the open inventory of a named plant.

## Library interfaces

| Flow | Entry | Fit |
| --- | --- | --- |
| Dolomite | Open background use `dolomite` | Proxy from crushed limestone. The chemical has no recorded composition |
| Ferrosilicon | `ferrosilicon` in `lci/open/ferroalloys.yaml` | 75% Si, a screening estimate. The right feed link |
| Natural gas | `heat-natural-gas-kiln` in `lci/open/heat.yaml` | Fits kiln and furnaces: 36.1 MJ/m³, against 36.6 here |
| Silicon metal | [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1) | **Not the feed.** Its furnace is a template for a ferrosilicon plant |
| Calcination | [`lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) | Method only: it burns limestone in a different kiln |
| Hydrated lime | [`hydrated-lime-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrated-lime-1) | Possible reagent for SO2 removal, not needed in the core balance |
| Electricity | [`power-generation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-1) or a grid market | 3.6 MW at design capacity (*calculated*) |
| Slag | [`cement-clinker-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cement-clinker-1) | Possible outlet; MgO and fluoride limits **OPEN** |
| Chlorine (electrolytic variant) | [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Reference for the co-product, not an input |

**Registry.** `magnesium`, `dolomite`, `ferrosilicon`, `calcium-fluoride`, `sulfur-dioxide` and `carbon-dioxide` exist. Needed later: calcined dolomite, magnesium reduction slag and refining flux. This brief adds none.

**Existing estimate to replace.** `magnesium-pidgeon-process` in `lci/open/chemicals-feeds-b.yaml` already supplies two processes with magnesium. It differs from the site plan:

| Per kg Mg | Existing estimate | Site, plan |
| --- | ---: | ---: |
| Dolomite, kg | 7.59 (stoichiometric) | 10.8 |
| Heat, MJ | 120, from coal | 97, from natural gas |
| Electricity, kWh | 4.0 | 1.92 |
| Reductant | 0.58 kg silicon metal | 1.05 kg ferrosilicon |
| Direct CO2, kg | 15.8 | up to 10.3, without cogeneration |

A future dataset should replace that activity. One Turkish plant does not represent the Chinese supply that dominates the market, so a market dataset needs the regional data. This brief does not change it.

**Related issues.** #1074 (magnesium compounds), #1163 (titanium by the Kroll process, which consumes magnesium and returns its chloride) and #841 (aluminium alloys, a main user).

## Hazards and emissions

These points are our engineering judgement unless a source is given.

- **Metal fire.** Molten magnesium burns in air, and water makes it worse by releasing hydrogen. Refining needs a cover, dry tools and dry moulds.
- **Retort opening.** Fine condensed magnesium can ignite when air enters a hot retort.
- **Cover agent.** The site uses SO2 [9, p. 4], which is toxic. Its mass is **OPEN**. Some electrolytic and casting plants have used SF6 or R134a, which are strong greenhouse gases [1]. Any such gas must be its own elementary flow.
- **Stack gas.** The site study could not assess real SO2 and NOx emissions, because the plant was not yet running [9, p. 10].
- **Dust.** Calciner, grinding and slag handling need filters. Cooling slag falls to powder as its calcium silicate changes phase [3].

## Open points

| Missing | Why it matters |
| --- | --- |
| Measured operating balance of the plant | The inventory is a plan from before start-up |
| Guaranteed product specification: minimum Mg, maximum impurities | The data sheet gives informational averages only, so the purity target is ASSUMED |
| Site assay of the dolomite; kiln dust | Sets magnesium recovery and process CO2 |
| Slag mass and MgO in operation | The published analysis contradicts the plan |
| Gas use and efficiency of the cogeneration unit | A missing part of site fuel CO2 |
| Site temperature, vacuum, cycle time and crown mass | Class values stand in for them |
| Actual output since 2019 | Estimates range from 5,000 to 15,000 t/a |
| Flux, cover gas and refining waste | The figure in [9] merges the first two labels; we read 33 kg/t as flux. It gives 50 kg/t of waste, its Table 1 gives 100 kg/t |
| Grid intensity and ferrosilicon furnace emissions | Two of the main CO2 accounts |

**Next deliverable:** a block flow diagram and stream table for the Kar Mineral plant at 1,875 kg/h of ingot, with a retort cycle schedule. A person should first confirm the site and the use of planning data.

<details>
<summary>Script for the calculated values</summary>

```python
Mg, Ca, O, Si, C, Cl, K, H = 24.305, 40.078, 15.999, 28.085, 12.011, 35.45, 39.098, 1.008
MGO, CAO, SIO2, CO2 = Mg+O, Ca+O, Si+2*O, C+2*O
DOL = CAO+MGO+2*CO2
# site planning inventory, kg per t ingot [9, Fig. 3]
dol, dolime, fesi, caf2, mix, crown, slag, flux, waste = 10800, 5940, 1050, 150, 7100, 1020, 6080, 33, 50
co2 = dol-dolime                                     # all calcination loss counted as CO2
I, P = dol+fesi+caf2+flux, 1000+co2+slag+waste
print("in", I, "out", P, "gap", I-P, 100*(I-P)/I, "| mixing", dolime+fesi+caf2-mix, "reduction", mix-crown-slag, "refining", crown+flux-1000-waste)
# magnesium: ASSUMED stoichiometric dolomite plus inert rock; silicon: ASSUMED 75% Si alloy
n = co2/CO2/2                                        # kmol dolomite
print("purity %", 100*n*DOL/dol, "loss %", 100*co2/dol, "pure loss %", 200*CO2/DOL)
for name, m in (("from loss", n*Mg), ("pure rock", dol/DOL*Mg)):
    print(name, "Mg in", m, "ingot %", 1e5/m, "crown %", 100*crown/m, "slag Mg", m-crown, "MgO", (m-crown)*MGO/Mg, "% of slag", 100*(m-crown)*MGO/Mg/slag)
r = crown/Mg/2                                       # kmol Si used = kmol Ca2SiO4
print("Si util %", 100*r*Si/(.75*fesi))
sp = dict(Ca2SiO4=r*(2*CAO+SIO2), CaO=(n-2*r)*CAO, MgO=(n*Mg-crown)/Mg*MGO, FeSi=fesi-r*Si, CaF2=caf2, inert=dol-n*DOL)
print({a: round(b) for a, b in sp.items()}, "sum", sum(sp.values()))
# site slag analysis [12]: 61.95% CaO; most slag the calcium feed can make
cao_max = dol/DOL*CAO + caf2/78.074*CAO
print("max slag at 61.95% CaO", cao_max/.6195, "CaO needed", slag*.6195, "available", cao_max)
# energy [9, Fig. 3; 2, Table 4]
gas = dict(calcination=1280, reduction=1380); kwh = dict(calcination=470, briquetting=450, reduction=204, refining=800)
hv = [(48581-470*3.6)/1280, (51287-204*3.6)/1380]; print("MJ/m3", hv)
E = {a: v*hv[0]/1000 for a, v in gas.items()}; el = sum(kwh.values())
print(E, sum(E.values()), "kWh", el, el*.0036, "GJ total", sum(E.values())+el*.0036, "tce", (sum(E.values())+el*.0036)/29.3076, "GJ/t dolime", E["calcination"]/dolime*1e3)
fuel = {a: v*.0561 for a, v in E.items()}; print("fuel CO2", fuel, sum(fuel.values()), "direct", sum(fuel.values())+co2/1000, "stoich CO2 of pure rock", dol*2*CO2/DOL)
print("FeSi MWh", 8.92, "FeSi CO2 t", .34, fesi*3.0272/1000, fesi*4/1000)
# plant size
t = 15000
print("dolomite", dol*t/1e3, "slag", slag*t/1e3, "FeSi", fesi*t/1e3, "kiln days", dolime*t/1e3/300, "gas m3/h", 2660*1.875, "MWe", el*1.875/1000, "t/h", t/8000)
print("retorts", [crown*t/m/(8000/c) for m, c in ((32, 11), (27, 12))], "per furnace", [crown*t/m/(8000/c)/16 for m, c in ((32, 11), (27, 12))])
# regional average, semi-coke oven gas [1, 2]: consumption per kg raw Mg, melting yield 97.5%
cr = 1000/.975; print("China dol", cr*10.5, "FeSi", cr*1.05, "CaF2", cr*.13, "flux", cr*.096, "heat", 13250*8.14e-3, "total GJ", 13250*8.14e-3+1.23*3.6)
print("China rock CO2", cr*10.5*.4704, "recovery %", 1e5/(cr*10.5*.2213*Mg/MGO), "Si %", 100*cr/Mg/2*Si/(cr*1.05*.761))
for x in (.026+.106+.142+2*.004, .075+.160+.104+2*.010): print("gas CO2 t", [13.25*x*CO2/v for v in (24.465, 22.414)])
print("Goknel gas GJ", 2200*hv[0]/1000)
print("stoich per kg: dolomite", DOL/Mg, "Si", Si/2/Mg, "CO2", 2*CO2/Mg)
far = 2*96485.33/3600/Mg; carn = K+3*Cl+Mg+6*(2*H+O)
print("kWh/kg/V", far, 14/far, "carnallite", carn/Mg, "Cl2", 2*Cl/Mg)
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words; no table, figure or text is copied. Sources without an open licence were used for single facts only.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Ehrenberger (2013), [Life Cycle Assessment of Magnesium Components in Vehicle Construction](https://elib.dlr.de/87332/1/2013-12_IMA_LCA-Study_Report_Part-I-and-II_incl-summary.pdf), DLR | Chapter 3, pp. 24–37: Tables 2–9. Data for 2011 | No licence found; facts only. Survey values used, no background-database values |
| 2 | Ehrenberger (2020), [Carbon Footprint of Magnesium Production and its Use in Transport Applications](https://elib.dlr.de/140926/1/2020-10-30_IMA_LCA-Study_Report_Update.pdf), DLR | pp. 10–23 and 35: Tables 1, 2 and 4. Data for 2019; Table 4 also lists the site for 2014 | As [1] |
| 3 | Chen et al. (2022), *Materials* 15, 6009, [doi:10.3390/ma15176009](https://doi.org/10.3390/ma15176009) | Sections 1–3, Table 1. Laboratory study | CC BY 4.0 |
| 4 | USGS, [Mineral Commodity Summaries 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026_ver.1.2.pdf#page=126), Magnesium Metal, pp. 122–123 | Full chapter | US public domain |
| 5 | SCRREEN2, [Magnesium factsheet](https://scrreen.eu/wp-content/uploads/2023/03/SCRREEN2_factsheets_MAGNESIUM.pdf) | pp. 19–24 | No licence checked; facts only |
| 6 | Israel Chemicals Ltd., [annual report on Form 20-F for 2019](https://www.sec.gov/Archives/edgar/data/941221/000117891320000718/zk2024107.htm) | Magnesium statements in the business overview, through an automated page extract | Company filing; facts only |
| 7 | Magontec, [Qinghai brochure](https://magontec.com/wp-content/uploads/2018/02/Magontec-Brochure_FINAL_Web2_SinglePages.pdf) | Part: p. 5, project scale | Company brochure; facts only |
| 8 | Xu, Zhang and Li (2023), *Materials* 16, 3340, [doi:10.3390/ma16093340](https://doi.org/10.3390/ma16093340) | Part: performance limits and Pidgeon comparison | CC BY 4.0. A review, so second-hand |
| 9 | Ehrenberger and Brost (2015), Life Cycle Assessment of a New Pidgeon Process – Kar Mineral, Summary of Results, DLR, [archived copy](http://web.archive.org/web/20190921045558/https://karmadencilik.com.tr/Download/pdf/LCA_Study_Summary.pdf) | All 12 pages. **Main site source**, planning data | No licence found; facts only. Results from background databases not used |
| 10 | Esan Eczacıbaşı (2017), [company presentation at Dokuz Eylül University](https://mme.deu.edu.tr/wp-content/uploads/2017/08/1030_Esan.pdf), in Turkish | All 30 slides | As [9] |
| 11 | Göknel (2023), [Comparison and Development of Processes for Primary Magnesium Production](https://cdn.ymaws.com/www.intlmag.org/resource/resmgr/webinars/IMA-October-2023-Ilhan-Gokne.pdf), International Magnesium Association | Slides 8–17 and 29 | As [9] |
| 12 | Yarar, Esan (2017), [retort casting presentation](https://akademi.tudoksad.org.tr/site/file?u=20181115133059_congress_file_66.pdf), in Turkish | All 18 slides | As [9] |
| 13 | Kar Mineral, 99.80 ingot data sheet, in Turkish, [archived copy](http://web.archive.org/web/20190921051116/https://karmadencilik.com.tr/Download/pdf/Magnezyum_99,80-TDS-TR.pdf) | The one page. Labels its values as minimum and maximum, but its footnote calls them average results for general information; used as averages, not as limits | As [9] |
| 14 | USGS, [Minerals Yearbook 2017–2018, Turkey](https://pubs.usgs.gov/myb/vol3/2017-18/myb3-2017-18-turkey.pdf) | Magnesium entries, pp. 47.8 and 47.17 | US public domain |
| 15 | USGS, [Mineral Commodity Summaries 2020, Magnesium Metal](https://pubs.usgs.gov/periodicals/mcs2020/mcs2020-magnesium-metal.pdf) | Full chapter | US public domain |
| 16 | Shanghai Metals Market (2026), [global magnesium supply](https://news.metal.com/newscontent/104128212-global-magnesium-supply-and-trade-patterns-reshaped-by-strategic-demand-and-new-projects) | Paragraph on producers outside China | Web article; facts only |
| 17 | Ferro-Alloys.com (2016), [Esan at 25% of capacity](https://www.ferro-alloys.com/en/News/Details/221426) | Full article | Web article; facts only |
| 18 | Evrensel (2026), [article on the Emirdağ plant](https://www.evrensel.net/haber/6014197/magnezyum-tesisi-siyanurlu-altin-ussune-donusuyor), in Turkish | Ownership and location only | Newspaper; facts only |

Atomic weights in the script are the IUPAC abridged values, not looked up again. The 56.1 kg/GJ for natural gas is the IPCC 2006 default already cited in `lci/open/heat.yaml`.

**Not read.**

- Huang et al. (2023), [doi:10.1016/j.crcon.2023.10.002](https://doi.org/10.1016/j.crcon.2023.10.002), models magnesium made in Fugu County, China, from local data. The download was blocked. It could anchor a semi-coke-gas variant.
- An [Argonne report of 2014](https://publications.anl.gov/anlpubs/2014/09/107574.pdf) with a Pidgeon input table was blocked too.
- ASTM B92/B92M was not read.
- Ullmann's [Magnesium](https://doi.org/10.1002/14356007.a15_559) and [Magnesium Alloys](https://doi.org/10.1002/14356007.a15_581) are licensed. They are pointers only and gave no value here.
