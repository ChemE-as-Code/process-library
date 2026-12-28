# Hafnium recovered alongside zirconium

[Issue #792](https://github.com/ChemE-as-Code/process-library/issues/792) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation: model hafnium as the minor product of a nuclear-grade zirconium plant.** Chlorinate zircon sand, separate hafnium by solvent extraction with methyl isobutyl ketone (MIBK) and thiocyanate, and make magnesium-reduced hafnium sponge. One tonne of hafnium sponge comes with about 61 t of zirconium sponge, so the allocation decides the result more than any operating value does.

**ASSUMED** marks our own choices, *Calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the source register.

## Routes and products

| Stage | Options | Choice here |
| --- | --- | --- |
| Open the zircon | Carbochlorination of sand; carbide furnace, then chlorination; caustic fusion [1, pp. 42–48] | **Carbochlorination of sand**, as at the US plants [3, p. 5090] |
| Separate Hf from Zr | MIBK–thiocyanate extraction; tributyl phosphate–nitrate extraction [1, pp. 49–52]; extractive distillation of the chlorides [7, p. 14] | **MIBK–thiocyanate**, the only route with open column flows |
| Make metal | Magnesium reduction [1, pp. 90–101]; electrolysis of HfCl₄ [7, p. 14] | **Magnesium reduction**, the only route with an open run balance |

**Who runs them.** Hafnium metal is made in the USA by one producer in Oregon and one in Utah [4]. A 2004 US patent calls the MIBK–thiocyanate process the typical commercial practice [6, col. 1, ll. 26–27]. The chlorinator data come from a patent of Teledyne Industries in Albany, Oregon [5]. Framatome's plant at Jarrie, France, distils the chlorides and makes hafnium by electrolysis [7, p. 14]. Jarrie is the best alternative, but its column stages, salt circulation and power use are **OPEN**.

**Saleable product.** Hafnium sponge above 20 mesh, with 1.5% Zr and 0.10–0.12% O [1, Table 3.5, p. 101]. Hafnium oxide is a second possible product at an earlier gate. Crystal bar and melted ingot need further refining and stay outside.

**Zirconium product alongside.** Purified zirconium with less than 100 ppm Hf [2, p. 25], shown here as sponge.

## Basis and boundary

- **Functional unit:** 1 t of clean hafnium sponge, with all its metal counted as hafnium.
- **Joint section:** sand chlorination, condensation, dissolving, iron removal and the extraction columns. Both metals pass through it.
- **Hafnium only:** hydroxide precipitation, calcination, chlorination of the oxide, sublimation, reduction, vacuum distillation and crushing.
- **Zirconium only:** purification of the zirconium liquor and everything after it. This belongs to [#1270](https://github.com/ChemE-as-Code/process-library/issues/1270).
- **Outside:** mining, magnesium production, recycling of MgCl₂, melting.

**Sequence.** Chlorinate zircon and coke in a fluidised bed at about 1,050 °C, slightly above atmospheric pressure [5, col. 14, ll. 14–17]. Condense the mixed tetrachlorides, then SiCl₄. Dissolve the tetrachlorides in water and add ammonium thiocyanate. MIBK takes up hafnium; hydrochloric acid strips zirconium back; sulfuric acid then removes hafnium from the solvent [2, pp. 8–12]. Precipitate hafnium with ammonia, calcine it, and chlorinate the oxide with carbon. Sublime the chloride onto molten magnesium. Distil off magnesium and MgCl₂ at 960 °C for 24 h under vacuum [1, p. 98].

## Screening balance

### Input data

| Quantity | Value | Source |
| --- | --- | --- |
| Hafnium in usual zircon ores | 2.1 kg per 100 kg Zr | [1, p. 42] |
| Hafnium metal actually made | 1.5–1.8 kg per 100 kg Zr; middle value 1.65 used | [1, p. 42] |
| Zirconium yield over the columns | 96% | [2, p. 26] |
| Zircon sand | 65% ZrO₂ | [4, footnote 1] |
| Chlorinator charge | 80% zircon, 20% coke | [5, col. 14, ll. 1–5] |
| Chlorinator residue | 1 kg per 20 kg charge: 75% coke, 15% zircon, 10% salts | [5, col. 14, ll. 29–34] |
| Typical reduction run | 543 lb raw HfCl₄ and 127 lb Mg give 268 lb sponge | [1, Table 3.4, p. 95] |
| Sponge on specification after crushing | 90%; undersize is recycled | [1, p. 101] |

The natural ratio agrees with other sources: about 2% [6, col. 1, ll. 17–19], and 2–2.5% of Hf + Zr at Jarrie [7, p. 17].

**ASSUMED:**

- Zirconium and hafnium lose the same share between oxide and clean sponge.
- 96% of the chlorinated metal is collected as tetrachloride.
- 3% of the hafnium fed to the oxide chlorinator is lost as dust.
- All carbon fed to the HfO₂ chlorinator leaves as CO₂, with no CO and no excess carbon. We have no source for this off-gas. The choice fixes the carbon requirement (72.7 kg) and the CO₂ (266.6 kg) per t Hf sponge; the sensitivity below shows the all-CO case.
- Coke counts as carbon. MIBK weighs 0.80 kg/L.
- Chlorine is the stoichiometric amount. Real use is higher and **OPEN**.

### Arithmetic

1. **Sponge fixes the chloride.** 1,000 / 0.90 = 1,111 kg of raw sponge. Scaling the run by 1,111 / 268 gives 2,251 kg of raw chloride, of which 112 kg is oxide that stays behind and is recycled.
2. **Chloride fixes the oxide.** With the undersize and the residue returned, the chlorinator needs 1,121 kg of new hafnium, or **1,322 kg HfO₂**.
3. **The realised metal ratio fixes the separation yield.** 1.65 / 2.1 × 0.96 = **75%** (69–82% over the source's range).
4. **Feed to separation:** 1,121 / 0.754 = 1,486 kg Hf. At 2.1 kg per 100 kg Zr it carries 70.8 t Zr.
5. **Sand:** 95% of the zircon reaches the separation as chloride, so 70.8 t Zr needs **155 t of zircon sand**.

**Joint section, sand chlorination, t per t Hf sponge** (*Calculated*)

| In | t | Out | t |
| --- | ---: | --- | ---: |
| Zircon sand | 154.6 | (Zr,Hf)Cl₄ to separation | 183.4 |
| Coke, as carbon | 38.7 | (Zr,Hf)Cl₄ not collected | 7.6 |
| Chlorine | 231.6 | SiCl₄ | 138.7 |
| | | CO | 55.0 |
| | | CO₂ | 28.7 |
| | | Unreacted zircon | 1.4 |
| | | Unburnt coke | 7.2 |
| | | Other sand minerals | 2.7 |
| **Total** | **424.9** | **Total** | **424.9** |

**Hafnium only, oxide to clean sponge, kg per t Hf sponge** (*Calculated*)

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| New HfO₂ | 1,321.8 | Clean sponge | 1,000.0 |
| Carbon (**ASSUMED**: all to CO₂) | 72.7 | MgCl₂ | 1,222.5 |
| Chlorine | 947.1 | Unreacted Mg | 214.4 |
| Magnesium | 526.5 | CO₂ (**ASSUMED**: the only carbon gas) | 266.6 |
| | | HfO₂ dust | 46.9 |
| | | HfCl₄ losses | 82.9 |
| | | Hf lost with the distillate | 34.9 |
| **Total** | **2,868.2** | **Total** | **2,868.2** |

These two tables close by construction, because chlorine, carbon and CO₂ are solved from the elements. Closure is no evidence for the assumed losses or for the assumed all-CO₂ off-gas of the HfO₂ chlorinator. Rows are rounded, so they add up to the totals within 0.2 t and 0.1 kg.

**Both metals leave an open residual in the separation.**

**Separation, contained metal, t per t Hf sponge** (*Calculated*)

| Metal | Fed | To its product | In the other product | Residual | Destination of the residual |
| --- | ---: | ---: | ---: | ---: | --- |
| Zirconium | 70.76 | 67.93 | not deducted, see below | **2.83** (4%) | **OPEN** |
| Hafnium | 1.486 | 1.121 | 0.007 | **0.358** (24%) | **OPEN** |

- **Zirconium.** The residual is the feed less the 96% yield of Y-12 [2, p. 26]. Y-12 names no stream for the other 4%. Its hafnium product held about 2% Zr [2, p. 25], which would explain only about 0.02 t. We do not deduct it, because this balance counts all metal in the hafnium line as hafnium.
- **Hafnium.** Zirconium at its 100 ppm limit carries away only 7 kg. The handbook blames losses in the separations [1, p. 42] without naming the stream.

Neither residual is assigned to a waste, a recycle or a product. The water, acid and ammonia of this section are not balanced either.

### Reagents in the extraction section

The Y-12 plant in Oak Ridge (1951) lists its column flows [2, pp. 25–26]. We divide them by its zirconium feed of 50 lb/h and scale to 70.8 t Zr.

| Reagent | Y-12 basis | kg/kg Zr fed | t/t Hf |
| --- | --- | ---: | ---: |
| MIBK make-up | 90 gal/day | 0.50 | 35 |
| HCl for stripping | 19 gal/h at 3.5 M (18–20 listed) | 0.40 | 29 |
| H₂SO₄ for scrubbing | 35 gal/h at 5 N | 1.43 | 101 |
| NH₃ to neutralise that acid | 2 mol per mol H₂SO₄ | 0.50 | 35 |
| NH₄SCN leaving with zirconium | 70 gal/h at 0.1 M | 0.09 | 6 |

**Do not read these as modern consumption.** They describe a plant at start-up that ran its sulfuric acid at only about 3 g Hf per litre (*Calculated* from 1.75% Hf in the feed, the middle of the 1.5–2.0% listed [2, p. 25]; **ASSUMED**: the percentage is relative to zirconium, and all hafnium ends in the acid). Later US plants reuse all of the hafnium filtrate, for instance to precipitate zirconium [3, pp. 5104, 5111]. The Oregon plant reported no thiocyanate bleed in 1994 [8, p. 3]. Current solvent and salt losses are **OPEN**.

The volume ratios do hold up. A later flow diagram uses 2.7 volumes of MIBK and 0.67 of sulfuric acid per volume of feed [1, Fig. 2.3, p. 51]; Y-12 gives 2.8 and 0.70. A 1992 patent still quotes 100–130 g/L zirconium in the feed [9, col. 4, ll. 43–45], against 120 g/L at Y-12.

### Checks against plant data

| Quantity | This balance | Plant | Reading |
| --- | ---: | ---: | --- |
| Hf per 100 kg Zr, as metal | 1.65 | 1.82, Jarrie permit: 40 t/a electrolytic Hf, 2,200 t/a Zr [7, p. 36] | Consistent. Permitted capacity, not output |
| Same | 1.65 | 2.0, planned US capacity in the 1950s [1, p. 49] | At the natural ratio, so losses are ignored |
| Same | 1.65 | 1.07, US output in 1958: 21,400 lb Hf, 2,000,000 lb Zr [1, p. 49] | Less hafnium was made than this balance assumes; the reason is not given |
| Magnesium excess, 127 lb Mg on 509 lb dense HfCl₄ | 64% | 60% at Carborundum [1, p. 96]; 40% stated for the run itself [1, p. 95] | The run's weights do not match its own label |
| Carbon burnt to CO | 75% of carbon gas | Zero in the EPA reaction [8, p. 2] | Patent charge and residue imply mostly CO |

**Host size.** A 40 t/a hafnium line needs about 2,400 t/a of zirconium sponge (*Calculated*). US imports of unwrought hafnium alone, 72 t in 2025 [4], correspond to about 4,400 t of zirconium. On this route, more hafnium needs more nuclear-grade zirconium. World hafnium output is not published [4].

**Sensitivity** (*Calculated*, sand in t per t Hf; base 155)

| Change | Sand | Zr sponge, t |
| --- | ---: | ---: |
| Realised ratio 1.5 / 1.8 | 170 / 142 | 66.7 / 55.6 |
| Collection of chloride 92% (ASSUMED) | 161 | 60.6 |
| Oxide chlorinator dust 10% (ASSUMED) | 169 | 60.6 |

**Off-gas of the HfO₂ chlorinator** (*Calculated*, kg per t Hf sponge; both cases **ASSUMED**). Sand, chlorine and zirconium do not change.

| Carbon leaves as | Carbon needed | CO₂ | CO |
| --- | ---: | ---: | ---: |
| All CO₂ (base) | 72.7 | 266.6 | 0 |
| All CO | 145.5 | 0 | 339.3 |

If that CO is burnt before release, it becomes 533.1 kg CO₂, twice the base value. The sand chlorinator data imply mostly CO, so the base case may understate both carbon and emissions.

## Energy

**No open source gives metered energy for any stage. Electricity and fuel are OPEN**, and we give no estimate. What the model must cover:

| User | What the sources give |
| --- | --- |
| Sand chlorinator | About 1,050 °C [5, col. 14, ll. 14–17]; heat duty and preheating **OPEN** |
| Solvent and ammonia stripping | Steam strippers are in use [3, p. 5096; 8, p. 3]; steam rate **OPEN** |
| Drying and calcining | Gas-fired dryer at Y-12 [2, p. 13]; gas rate **OPEN** |
| Reduction and distillation | Electric furnaces, 24 h at 960 °C under vacuum for a batch of about 1,000 lb of sponge [1, pp. 95–100]; power **OPEN** |

Magnesium comes from outside the gate and carries its own electricity. MgCl₂ leaves as a by-product; Jarrie holds a permit for 5,000 t/a [7, p. 36].

## Allocation

**First subdivide.** The second balance table belongs to hafnium alone. The zirconium purification belongs to zirconium alone. Only the joint section needs a split.

**Then split in two steps:**

1. **SiCl₄ against the mixed tetrachlorides**, at the sand chlorinator. A SiCl₄ price is **OPEN**.
2. **Hafnium against zirconium**, at the outlet of the columns.

The two steps matter. The [system model](../system-model.md#2-multi-functionality) leaves co-products below 1% of the output mass out of the choice of method. Hafnium oxide is 1.4% of the two oxides, but only 0.6% once SiCl₄ is counted with them (*Calculated*). A one-step split would drop hafnium from the decision.

| Basis for step 2 | Share of the joint burden on 1 t Hf | Reading |
| --- | ---: | --- |
| Mass of metal | 1.6% | Treats hafnium like zirconium |
| Economic, 2025 prices | 74% | Hf 3,800 $/kg, Zr sponge 22 $/kg [4] |
| Economic, 2021 prices | 34% | Hf 781 $/kg, Zr sponge 25 $/kg [4] |

**Proposed: economic allocation.** The price ratio per kg is 173, far above the system model's limit of 5. Report the mass result beside it. Hafnium's price rose eightfold from 2021 to 2023 and then fell by 38% by 2025 [4]. Use a multi-year average, and show the range. These are prices of finished metals, used as a stand-in: prices at the column outlet are **OPEN**.

**Agree the rule with #1270.** Both entries must use the same split, or the joint burden is counted twice or lost.

## Library interfaces

| Flow | Entry | Note |
| --- | --- | --- |
| Zircon sand | Open background `zircon-sand` | `quartz-sand-1` makes silica sand and cannot supply it |
| Chlorine | `chlor-alkali-1` | Largest reagent by mass |
| Hydrochloric acid | `hydrogen-chloride-1` | Dissolving the tetrachlorides also frees HCl |
| Sulfuric acid, ammonia | `sulfuric-acid-1`, `ammonium-hydroxide-1` | |
| Petroleum coke, MIBK | `petroleum-coke`, `methyl-isobutyl-ketone` | Registry entries only |
| Magnesium | Registry entry `magnesium` | Producer is candidate [#787](https://github.com/ChemE-as-Code/process-library/issues/787) |
| SiCl₄ by-product | [Brief #1695](1695-silicon-tetrachloride.md) | That brief makes it from silicon; this would be a second source |
| Hafnium product | Open background `hafnium`, `zirconium` | Literature carbon footprints of finished metals; use only to compare |

Ammonium thiocyanate has no entry. Proposed slugs are `hafnium-dioxide`, `hafnium-tetrachloride` and `hafnium-sponge`. This brief changes none of these entries. Related: [#1025](https://github.com/ChemE-as-Code/process-library/issues/1025) covers the same product, and [#1467](1467-titanium-diboride.md) covers borides.

## Hazards and emissions

A hazard study is **not done**. The sources show:

- **Pyrophoric metal.** Fresh sponge can ignite in air. The Albany plant admitted air slowly for about 4 h before opening the retort [1, pp. 94–95]. Dry hafnium powder is classed as spontaneously combustible, UN 2545 [10].
- **Chlorine, CO and tetrachlorides.** The chlorinator gas holds CO, and the tetrachlorides release HCl with water [9, col. 4].
- **Radioactivity.** Leached chlorinator residue contains about 30 pCi/g of radium-226, mostly locked in zircon grains [5, col. 12, ll. 54–59]. The balance makes about 9.7 t of residue with salts per t Hf (*Calculated*). Uranium and thorium flows are **OPEN**.
- **Thiocyanate and MIBK.** US discharge limits for this industry cover cyanide and ammonia [11]. The US workplace limit for MIBK is 100 ppm, and for hafnium 0.5 mg/m³ [12].

**Wastewater** (*Calculated* from the discharge rates of one US plant, production data of 1982 [3, pp. 5087, 5107–5115])

| Section | Rate | m³ per t Hf |
| --- | ---: | ---: |
| Joint: sand drying, chlorination scrubbers, SiCl₄, feed make-up, iron stripper | 66.9 m³/t oxides | 6,230 |
| Hafnium only: calciner, chlorination, reduction and magnesium scrubbers | 9.0 m³/t oxide and 74.3 m³/t metal | 86 |

The second US plant reported 16.5 m³/t for the chlorination off-gas scrubber, where the first reported 43.5. Modern rates are **OPEN**.

## Open points

| Missing | Why it matters |
| --- | --- |
| Where 24% of the hafnium (0.358 t per t Hf sponge) goes in the separation | Sets sand, chlorine and co-product per tonne of hafnium |
| Where 4% of the zirconium (2.83 t per t Hf sponge) goes in the separation | More metal than the hafnium product itself; it is a waste, a recycle or a saleable stream |
| Electricity, steam and gas for every stage | No energy or carbon result is possible without them |
| Current MIBK, thiocyanate, acid and ammonia losses | The 1951 values are too old for an inventory |
| Chlorine use and tetrachloride collection at the sand chlorinator | Stoichiometric chlorine is a lower bound |
| CO/CO₂ split and excess carbon at the hafnium oxide chlorinator | All CO₂ is **ASSUMED**; all CO would double the carbon requirement |
| Yield of the hafnium oxide chlorinator | 3% dust loss is assumed |
| SiCl₄ sales or disposal, with price | Decides the first allocation step |
| Multi-year hafnium and zirconium prices | The hafnium share moves from 34% to 78% with the year |
| Stage data for extractive distillation and HfCl₄ electrolysis | Needed to compare the Jarrie route |

**Next deliverable:** one block flow diagram shared with #1270, with the split drawn at the column outlet. A person should first confirm sponge as the product and the two-step allocation.

<details>
<summary>Script for the calculated values</summary>

```python
Zr, Hf, Si, O, C, Cl, Mg, H, S, N = 91.224, 178.49, 28.085, 15.999, 12.011, 35.45, 24.305, 1.008, 32.06, 14.007
Cl2, CO, CO2 = 2*Cl, C + O, C + 2*O
ZrO2, HfO2, SiO2, SiCl4 = Zr + 2*O, Hf + 2*O, Si + 2*O, Si + 4*Cl
ZrCl4, HfCl4, MgCl2 = Zr + 4*Cl, Hf + 4*Cl, Mg + 2*Cl
GAL, LB = 3.785, 0.4536                       # L, kg

def case(ratio=0.021, realised=0.0165, zr_col=0.96, cond=0.96, clean=0.90, dust=0.03, hf_co=0.0):
    r = {}
    # Hafnium-only part, kg per 1000 kg clean sponge, all contained metal counted as Hf
    k = 1000/clean/268                          # kg per lb of the typical run [1, Table 3.4]
    fines = 1000/clean - 1000                   # undersize, back to the chlorinator
    chlor, residue, lost = 516*k, 27*k, 20*k    # HfCl4, HfO2 left on sublimation, HfCl4 losses
    hf_lost = (496*Hf/HfCl4 - 268)*k            # with the distillate
    mg, mgcl2 = 127*k, 496*k*2*MgCl2/HfCl4
    mg_left = mg - 496*k*2*Mg/HfCl4
    into = (chlor*Hf/HfCl4 + residue*Hf/HfO2)/(1 - dust)
    fresh = into - residue*Hf/HfO2 - fines      # Hf in new oxide
    oxide, dustox = fresh*HfO2/Hf, dust*into*HfO2/Hf
    o_out = (oxide - fresh) - dustox*2*O/HfO2   # oxygen leaving as CO2 and CO
    nc = o_out/O/(2 - hf_co)                    # kmol C; hf_co = share leaving as CO, 0 (all CO2) is ASSUMED
    co2, co, carbon = nc*(1 - hf_co)*CO2, nc*hf_co*CO, nc*C
    r["hin"] = {"New HfO₂": oxide, "Carbon": carbon, "Chlorine": chlor*4*Cl/HfCl4, "Magnesium": mg}
    r["hout"] = {"Clean sponge": 1000, "MgCl₂": mgcl2, "Unreacted Mg": mg_left, "CO₂": co2, "CO": co,
                 "HfO₂ dust": dustox, "HfCl₄ losses": lost, "Hf lost with the distillate": hf_lost}
    # Separation: what the realised metal ratio implies
    sep = realised/ratio*zr_col                 # equal Kroll yields for Zr and Hf (ASSUMED)
    hf, kroll = fresh/sep, 1000/fresh
    zr = hf/ratio
    r["sep"] = dict(sep=sep, kroll=kroll, hf_feed=hf, zr_feed=zr, zr_sponge=zr*zr_col*kroll, zro2=zr*zr_col*ZrO2/Zr,
                    zr_open=zr*(1 - zr_col), hf_in_zr=zr*zr_col*1e-4, hf_open=hf - fresh - zr*zr_col*1e-4)
    # Joint sand chlorination; residue figures from [5]
    unre, burn = 15/1600, 1 - 75/400
    conv = (1 - unre)*cond
    nzr, nhf = zr/conv/Zr, hf/conv/Hf           # kmol in the sand
    n = nzr + nhf
    sand = nzr*ZrO2/0.65
    sil = nzr*(ZrO2 + SiO2) + nhf*(HfO2 + SiO2)
    coke = sand*0.25
    nr = n*(1 - unre)
    cc = coke*burn/C                            # kmol carbon burnt
    x = 4*nr - cc                               # CO2 from the oxygen balance: 2x + y = 4 nr
    y = cc - x
    mcl4 = (nzr*ZrCl4 + nhf*HfCl4)*(1 - unre)
    r["jin"] = {"Zircon sand": sand, "Coke, as carbon": coke, "Chlorine": 4*nr*Cl2}
    r["jout"] = {"(Zr,Hf)Cl₄ to separation": mcl4*cond, "(Zr,Hf)Cl₄ not collected": mcl4*(1 - cond), "SiCl₄": nr*SiCl4,
                 "CO": y*CO, "CO₂": x*CO2, "Unreacted zircon": sil*unre, "Unburnt coke": coke*(1 - burn), "Other sand minerals": sand - sil}
    r["y"] = y/(x + y); r["conv"] = conv
    # Column streams per kg Zr fed [2, pp. 25-26]
    f = 50*LB
    r["col"] = {"MIBK make-up": 90/24*GAL*0.80/f, "HCl": 19*GAL*3.5*(H + Cl)/1000/f, "H₂SO₄": 35*GAL*2.5*(2*H + S + 4*O)/1000/f,
                "NH₃": 35*GAL*2.5*2*(N + 3*H)/1000/f, "NH₄SCN": 70*GAL*0.1*(2*N + 4*H + S + C)/1000/f}
    r["colt"] = {a: b*zr/1000 for a, b in r["col"].items()}
    r["water"] = dict(joint=(568+43470+8524+7498+5683+1184)*(zr*zr_col*ZrO2/Zr + oxide)/1e6, hf=((8997)*oxide/1000 + (38317+3686+20733+11518))/1000)
    return r

# Typical reduction run, lb per run [1, Table 3.4, p. 95]
RAW, DENSE, MG_IN, SPONGE = 543, 509, 127, 268  # raw HfCl4; dense (sublimed) HfCl4 charged to the reduction; Mg; Hf sponge
# Y-12 columns [2, p. 25]
ZR_FEED = 50*LB                                 # kg Zr/h: 50 gal/h of feed at 1 lb Zr/gal
HF_FEED = 0.0175                                # kg Hf/kg Zr: middle of the 1.5-2.0% Hf listed for the raw feed;
                                                # the source gives no basis for the %, relative to Zr is ASSUMED
ACID = 35*GAL                                   # L/h of 5 N sulfuric acid; ASSUMED to take up all the hafnium

if __name__ == "__main__":
    b = case()
    for a, c in (("jin", "jout"), ("hin", "hout")):
        d = 1000 if a == "jin" else 1
        for q in (a, c):
            for n, v in b[q].items(): print(f"{n:28s}{v/d:12,.1f}")
            print(f"{'TOTAL ' + q:28s}{sum(b[q].values())/d:12,.1f}")
    for q in ("sep", "col", "colt", "water"): print(q, {n: round(v, 4) for n, v in b[q].items()})
    print("CO share", b["y"], "Mg excess", MG_IN/(DENSE/HfCl4*2*Mg) - 1, "Kroll", SPONGE/(RAW*Hf/HfCl4), "Hf g/L", ZR_FEED*HF_FEED/ACID*1000)
    for kw in ({"realised": .015}, {"realised": .018}, {"ratio": .0205}, {"ratio": .025}, {"clean": 1.0}, {"cond": .92}, {"dust": .10}):
        q = case(**kw); s = q["sep"]
        print(kw, "sand t", round(q["jin"]["Zircon sand"]/1000), "sep", round(s["sep"], 3), "Zr t", round(s["zr_sponge"]/1000, 1), "HfO2", round(q["hin"]["New HfO₂"]))
    q = case(hf_co=1.0)                         # HfO2 chlorinator off-gas all CO
    print("all CO: C", q["hin"]["Carbon"], "CO", q["hout"]["CO"], "burnt to CO2", q["hout"]["CO"]*CO2/CO,
          "closure", sum(q["hin"].values()) - sum(q["hout"].values()))
    z = b["sep"]["zr_sponge"]/1000
    for y, h, s in ((2021, 781, 25), (2022, 1590, 30), (2023, 6130, 28), (2024, 4560, 24), (2025, 3800, 22)): print(y, h/s, h/(h + s*z))
    print("mass", 1/(1 + z), "1958", 21400/2e6, "capacity", 1e5/5e6, "Jarrie", 40/2200, 2200*2*MgCl2/Zr, "HfO2/ZrO2", b["hin"]["New HfO₂"]/b["sep"]["zro2"],
          "HfO2 of all", b["hin"]["New HfO₂"]/(b["hin"]["New HfO₂"] + b["sep"]["zro2"] + b["jout"]["SiCl₄"]), 3075*LB/(8634*LB*Hf/HfO2), "hosts", 72*z, 40*z)
```

</details>

## Source register

Read on 2026-12-28. Facts are restated in our own words; no table, figure or text is copied. Page numbers are the printed ones.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | Thomas and Hayes (eds.), *The Metallurgy of Hafnium*, Naval Reactors, US Atomic Energy Commission, sold by the US Government Printing Office, about 1960; [scan](https://archive.org/details/the-metallurgy-of-hafnium) | Pages 42–52 and 90–101 | US government publication; chapter authors worked for companies. Facts only |
| 2 | Ramsey and Whitson (1951), [*Production of Zirconium at Y-12*](https://archive.org/details/DTIC_ADA321678), report Y-817 | Pages 7–13, 25–26 | US government contractor report, declassified in 1955. Facts only |
| 3 | US EPA (1989), [Development Document, Nonferrous Metals Manufacturing, Vol. IX](https://19january2021snapshot.epa.gov/sites/static/files/2015-10/documents/nfmm_dd_1989_vol_9.pdf) | Pages 5087–5115 | US government work |
| 4 | USGS, [Mineral Commodity Summaries 2026, Zirconium and Hafnium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-zirconium-hafnium.pdf) | Both pages. Prices for 2025 are estimates; USGS takes them from Argus | US public domain, except credited third-party data |
| 5 | [US 5,160,482](https://patentimages.storage.googleapis.com/pdfs/US5160482.pdf) (1992), zirconium–hafnium separation and purification | Columns 12 and 14 | US patent text; facts only |
| 6 | [US 6,737,030](https://patentimages.storage.googleapis.com/pdfs/US6737030.pdf) (2004), separation from oxychloride feed | Column 1 | US patent text; facts only |
| 7 | Framatome Jarrie (2025), [notice on a back-up chlorine supply](https://www.isere.gouv.fr/index.php/contenu/telechargement/77744/605790/file/PAC%20projet%20Back%20up%20d'alimentation%20Cl2_revB%20VP.pdf), published by the Préfecture de l'Isère, in French | Pages 14–17 and 36 | Site content under Licence Ouverte 2.0, except third-party rights. Facts only |
| 8 | US EPA, [Zirconium and Hafnium](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-zirc.pdf), mineral processing sector report, undated | PDF pages 2 and 3 | US government work |
| 9 | [US 5,112,493](https://patentimages.storage.googleapis.com/pdfs/US5112493.pdf) (1992), zero liquid discharge process | Column 4 | US patent text; facts only |
| 10 | [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), 2023 edition | Entry for hafnium powder, dry | US public domain |
| 11 | [40 CFR 421, subpart AE](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-421/subpart-AE) | Limits for primary zirconium and hafnium | US public domain |
| 12 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), 2023 edition | Table Z-1: hafnium, hexone | US public domain |

**Not read.** The Bureau of Mines report on the Albany plant (RI 5499, 1959), which [6] names as the reference for current practice, was found only [as an abstract](https://www.osti.gov/biblio/4247043). It should be obtained first. [Ullmann, Hafnium](https://doi.org/10.1002/14356007.a12_559.pub2) is a licensed pointer only; it was not accessed and no value comes from it. Of the other sources listed in the issue, ATI's facility page and data sheet and the solvent-extraction papers were not used.
