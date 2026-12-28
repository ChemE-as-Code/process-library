# Cadmium recovery from zinc processing

**Unreviewed discovery brief for [#773](https://github.com/ChemE-as-Code/process-library/issues/773) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation: model the cadmium plant of an electrolytic zinc smelter.** It takes in the cadmium-rich cake from zinc solution purification and makes refined metal by leaching, zinc cementation, electrowinning and casting. The reference plant is Clarksville, Tennessee.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value without a usable source.

Three findings matter most:

1. **The feed is a purification cake, not an ore or a dust.** At Clarksville it held about 12% Cd and 25% Zn [2], so the plant handles twice as much zinc as cadmium.
2. **Most of the material returns to the zinc circuit.** Per tonne of cadmium, 4.4 t of zinc goes back as sulfate solution (*calculated*).
3. **No open source gives a complete plant balance.** The balance below closes, but it combines a named plant's cake assay with general process data, a patent and assumptions.

## Where the boundary lies

Cadmium enters the smelter in zinc concentrate, which typically holds 0.2–0.3% Cd [3]. In an electrolytic plant it then moves as follows [2]:

1. **Roasting.** Part of the calcine leaves with the gas and is caught as dust. Dust and calcine go to the same leach, so the roaster dust is not a separate cadmium outlet.
2. **Leaching.** Cadmium dissolves with the zinc.
3. **Purification.** A first stage removes a copper cake. Zinc dust then precipitates most of the cadmium in the second stage and the remainder in the third.
4. **Filtration.** The precipitate becomes the cadmium cake. **This cake crosses the boundary.**

| Decision | Reference case |
| --- | --- |
| Feed | Cadmium-rich purification cake at the cadmium plant: 12% Cd, 25% Zn [2]. Dry basis is **ASSUMED**; the source does not state it |
| Inside | Cake leach, copper residue filtration, cementation to sponge, sponge dissolution, electrowinning, melting under caustic, casting, fume and mist control |
| Product | Refined cadmium sticks or ball anodes, above 99.99% Cd [2] |
| **Functional unit** | **1,000 kg of refined cadmium, at least 99.99% Cd, at the plant gate** |
| Recycled inside | Melting dross, returned to the cake leach (**ASSUMED**); spent cadmium electrolyte, returned to sponge dissolution [1, p. 79]. Neither is an outlet |
| Returned to the zinc plant | Depleted zinc sulfate liquor, and an electrolyte bleed that removes zinc from the cell loop (destination of the bleed **ASSUMED**) |
| Other outlet | Copper residue to a copper smelter |
| Outside | Mining, roasting, zinc leaching, solution purification, zinc electrowinning, zinc dust production, cadmium compounds, battery recycling |

The upstream zinc plant is outside, so its burdens arrive with the cake. How large they are is the [allocation question](#co-products-and-allocation).

### Three goods, three gates

| Good | Typical content | Place in this brief |
| --- | --- | --- |
| **Recovered intermediate:** purification cake | 12% Cd at Clarksville [2]; 5–10% Cd in Chinese copper-cadmium cake [5] | Feed |
| **Recovered intermediate:** cadmium sponge | About 80% Cd, below 5% Zn [1, p. 77] | Internal stream. It is also sold: Big River Zinc stopped refining in 2000 because selling sponge paid better [2] |
| **Refined cadmium metal** | At least 99.99% Cd | **Reference product** |
| **Cadmium compounds:** oxide, sulfide, pigments, telluride | – | Out of scope. They buy the metal. Clarksville also oxidised some metal to oxide powder [2]; exclude that step |

State tonnes of contained cadmium for any intermediate. "One tonne of cadmium" as cake is about 8 t of material.

## Industrial relevance

- **World:** an estimated 23,000 t refined in 2025. China made about 9,500 t and South Korea 4,300 t [4].
- **Reference plant:** the Tennessee zinc smelter made an estimated 200 t in 2025 [4]. Its zinc capacity is listed at 118,000 t/a [8, Section 2.2]. At the usual 3 kg Cd per tonne of zinc [8, Section 1], that gives 354 t/a at full load (*calculated*).
- **Much cadmium is never refined.** World output is about 1.7 kg per tonne of refined zinc (*calculated* from [4] and 13.8 Mt of zinc [9]). USGS notes that some smelters treat cadmium as waste [4].

## Routes

All routes share the leach and the zinc cementation. They differ in how sponge becomes metal.

| Route from sponge | Evidence | Decision |
| --- | --- | --- |
| **Dissolution, electrowinning, melting and casting** | Described for Clarksville in 2002 [2]; the Tennessee smelter still made cadmium in 2025 [4]. General process data in [1] | **Reference.** It is the only route found with a named plant and a feed assay |
| Briquetting, caustic melting, vacuum distillation | Patent examples: 400–450 °C at 8–20 Pa, 99.995% Cd, under 700 kWh/t [5] | **First variant.** Likely important in China, but the plant-scale data are patent claims |
| Briquetting, caustic melting, continuous distillation at atmospheric pressure | The same patent calls it a usual method in Chinese smelters, at 850–950 °C [5, background] | Variant. No consumption data found |
| Retorting of sponge with coke and lime | 790–910 °C; 94% recovery from leach feed [1, pp. 79–80] | Historical variant |
| Sinter or smelter fume as feed | Sulfuric acid leach with chlorate, or sulfating roast and water leach [1, pp. 74–75] | Separate feed case. It adds lead, arsenic and thallium duties |

**Is Clarksville still electrolytic?** The 2002 yearbook is the latest open description found. It cites an EPA report of 1987 and says final processing is "refining or electrowinning". The present flowsheet is **OPEN**.

## Process sequence

| Step | Conditions | Source |
| --- | --- | --- |
| 1. Cake leach | Oxidise the cake with air or steam. Add the dross from step 6 (**ASSUMED**). Dissolve in sulfuric acid and spent zinc electrolyte (200 g/L acid, 65 g/L Zn), atmospheric, up to 80 °C | [1, p. 75] |
| 2. Copper filtration | Copper stays undissolved. Example residue: 49% Cu, 2% Cd | [1, p. 77]; [5, Example 1] |
| 3. Cementation | Two or three zinc dust stages, ambient to 40 °C. First liquor holds about 0.2 g/L Cd and 30–40 g/L Zn | [1, p. 77] |
| 4. Sponge dissolution | Oxidise with steam, dissolve in spent cadmium electrolyte to about 200 g/L Cd | [1, p. 77] |
| 5. Electrowinning | About 30 °C, 140–360 A/m². Feed 100–200 g/L Cd, 30–80 g/L Zn, 70–80 g/L acid | [1, p. 80] |
| 6. Melting and casting | Wash and dry the cathodes, then melt under caustic or rosin flux. Dross goes back to step 1 | [1, p. 79]; dross return **ASSUMED** |

Remove cobalt and thallium between steps 3 and 5 if the cake contains them [1, p. 77]. Plating of pure cadmium must stop when thallium reaches one tenth of the cadmium in solution [1, p. 79]. The [thallium brief](1690-thallium-recovery.md) covers that outlet.

## Screening balance

### Inputs

| Quantity | Value | Basis |
| --- | ---: | --- |
| Cd and Zn in cake | 12% and 25% | [2]; dry basis **ASSUMED** |
| Cu in cake | 3% | **ASSUMED**, inside the 1.5–5% range of [5, Table 1] |
| Rest of cake | 60% | *Calculated*. Not assayed: moisture, oxygen, sulfate, lead, iron |
| Copper residue | 49% Cu, 2% Cd | [5, Example 1] |
| Cd left in cementation liquor | 0.2 g/L | [1, p. 77] |
| Zn in that liquor | 35 g/L | Middle of the range in [1, p. 77] |
| Sponge | 80% Cd, 5% Zn | [1, p. 77], using the zinc limit |
| Recovery from sponge to **cathode** | 96% | [1, p. 79], stated for the electrolytic step only. It does not cover melting and casting |
| Cadmium in melting dross | 10 kg | **ASSUMED**; taken from the cathodes, so 1.0% of them |
| Cadmium not plated | 4% of the sponge | *Calculated*; all of it in the bleed (**ASSUMED**) |
| Zinc dust | 700 kg | [5, Examples 1–4] give 690–710 kg/t. **ASSUMED** to hold for the electrolytic route |
| Caustic flux | 65 kg | One plant [1, p. 80] |

Zinc and cadmium in the cake count as metal, dissolved with air (**ASSUMED**). All zinc in the cake and all cadmium in the returned dross dissolve (**ASSUMED**). The flux returns with the dross and leaves as sodium sulfate in the liquor (**ASSUMED**).

### Arithmetic

All results are *calculated*, in kg per functional unit. The 0.01% impurity limit is ignored.

1. **Cathode.** 1,000 cast + 10.0 in dross = 1,010.0 Cd.
2. **Sponge.** 1,010.0 / 0.96 = 1,052.1 Cd, with 1,052.1 / 0.80 × 0.05 = 65.8 Zn.
3. **Bleed.** 1,052.1 − 1,010.0 = 42.1 Cd.
4. **Zinc dust check.** Cementation needs 1,052.1 × 65.38 / 112.41 = 611.9 Zn. Adding 65.8 left in the sponge gives 677.6. The remaining 22.4 of the 700 makes hydrogen.
5. **Copper residue.** 0.03 × 8,983 / 0.49 = 550.0, holding 11.0 Cd.
6. **Liquor.** 2,245.8 Zn from cake + 1,481.1 from spent zinc electrolyte + 700 dust − 65.8 in sponge = 4,361.2 Zn. At 35 g/L this is 124.6 m³, holding 24.9 Cd.
7. **Cake.** The leach must supply 1,052.1 + 11.0 + 24.9 = 1,088.0 Cd. The dross brings 10.0 of it, so the cake brings 1,078.0. Dividing by 0.12 gives **8,983**.

**Cadmium across the boundary**

| Cadmium | kg | Share |
| --- | ---: | ---: |
| **In: cake** | **1,078.0** | **100.0%** |
| Refined metal | 1,000.0 | 92.8% |
| Electrolyte bleed, to zinc plant | 42.1 | 3.9% |
| Depleted liquor, to zinc plant | 24.9 | 2.3% |
| Copper residue, to copper smelter | 11.0 | 1.0% |
| **Out** | **1,078.0** | **100.0%** |

**Cadmium inside the boundary**

| Step | In, kg | Out, kg |
| --- | --- | --- |
| Leach and cementation | 1,078.0 cake + 10.0 dross | 1,052.1 sponge + 24.9 liquor + 11.0 residue |
| Sponge dissolution and cells | 1,052.1 sponge | 1,010.0 cathode + 42.1 bleed |
| Melting and casting | 1,010.0 cathode | 1,000.0 metal + 10.0 dross, back to the leach |

**Recovery across the boundary is 92.8%** (1,000 / 1,078.0). The dross recycle is already counted in it. Sponge to cast metal is 1,000 / 1,052.1 = 95.0%; this combined value is **ASSUMED**, because it rests on the assumed dross loss.

The bleed and the liquor return to the zinc plant, outside the boundary. Their cadmium can come back in later cake, so site recovery is higher. No credit is taken here. EPA reports 90–95% from ore to metal for electrolytic recovery [1, p. 79].

**Total mass**

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Purification cake | 8,983.4 | **Refined cadmium** | 1,000.0 |
| Sulfuric acid in spent zinc electrolyte | 4,557.3 | Copper residue | 550.0 |
| Zinc sulfate in spent zinc electrolyte | 3,657.4 | Zinc sulfate to zinc circuit | 10,769.2 |
| Zinc dust | 700.0 | Cadmium sulfate in that liquor | 46.2 |
| Caustic flux | 65.0 | Sodium sulfate in that liquor | 115.4 |
| Oxygen from air | 868.7 | Electrolyte bleed, as sulfates | 240.4 |
| | | Rest of the cake, unassigned | 5,120.5 |
| | | Anode oxygen | 143.7 |
| | | Water formed | 845.6 |
| | | Hydrogen | 0.7 |
| **Total** | **18,831.7** | **Total** | **18,831.7** |

Dross is absent because it never leaves. Water in the solutions passes through and is left out. The rest of the cake is carried through unchanged, so the totals do not test its fate. Where it leaves is **OPEN**.

- **Acid is lent, not used up.** The 4.6 t of acid is 22.8 m³ of spent zinc electrolyte. Nearly all of it returns as zinc sulfate, and zinc electrowinning regenerates it.
- **Sodium builds up.** Returning the dross sends 37 kg of sodium to the zinc circuit, which needs an outlet for it.
- **Zinc dust is a real cost.** The zinc plant must electrowin those 700 kg again.
- **Effluent.** No direct discharge is **ASSUMED**: all liquors go back to the zinc plant. Its water treatment then carries a small cadmium load, which is **OPEN**.
- **Air.** Mist and fume are not quantified.

### Sensitivity

| Change | Cake, kg | Recovery across the boundary |
| --- | ---: | ---: |
| Base case | 8,983 | 92.8% |
| Leaner cake: 9% Cd, 27% Zn | 12,118 | 91.7% |
| Sponge to cathode 92% | 9,376 | 88.9% |
| Sponge to cathode 98% | 8,799 | 94.7% |
| No cadmium in dross | 8,980 | 92.8% |
| 30 kg of cadmium in dross | 8,990 | 92.7% |
| Second cementation to 0.04 g/L Cd | 8,815 | 94.5% |
| Cu in cake 5% | 9,047 | 92.1% |

The cake grade sets the feed mass; the electrolytic step sets the recovery. The assumed dross loss hardly matters while the dross is recycled. The 0.04 g/L case follows [1, p. 77], but leaves out the extra zinc dust.

### Checks against other data

| Check | Result |
| --- | --- |
| Copper residue loss in [5] | 3.25% Cu and 7.5% Cd are the midpoints of its cake. With 49% Cu and 2% Cd in the residue, 1.8% of the cadmium is lost. That fits its claimed 98% recovery |
| Zinc dust in [6], Example 2 | A 30-day run made 12.38 t of cadmium with 7.42 t of zinc powder, or 0.60 t/t. The patent labels consumption "per tonne", but its batch doses add up to the run total. We read it as a total |
| Cadmium balance in [6], Example 2 | **Does not close.** 250 t of cake at 8.34% Cd and 41.5% moisture holds 12.2 t Cd if the assay is dry, less than the product. If it is wet, recovery is only 59%. We take no recovery from this patent |

## Energy

| Use | Value per functional unit | Status |
| --- | ---: | --- |
| Electrowinning, direct current | 1,605 kWh | *Calculated* at 3.0 V and 90% current efficiency, both **ASSUMED** |
| Range for the cells | 1,270–2,270 kWh | 2.5 V and 95%, to 4.0 V and 85%, all **ASSUMED** |
| Vacuum distillation, for comparison | Under 700 kWh | Patent claim [5] |
| Melting, leach heating, pumps, ventilation | **OPEN** | No usable open source |

The cell value follows from 2 × 96,485 / (112.41 × 3,600) = 0.4768 kWh per kg and volt, for the 1,010 kg of cathode that also covers the dross. Distillation looks cheaper in power, but it still needs crude melting first, and the two values have different status.

## Co-products and allocation

**This decision stays open.** The [system model](../system-model.md#2-multi-functionality) sets the order: subdivision, then a clear physical relationship, then the price-ratio rule.

1. **Subdivision** works from the cake onwards. Leach, cementation, electrowinning and casting serve cadmium and belong to it. Whether the copper residue is a waste or a co-product still needs a decision.
2. **Purification is the hard case.** Zinc electrowinning needs a solution free of cadmium, so the smelter must remove it anyway. That argues for giving purification to zinc. Selling the cake argues for sharing it.
3. **No physical relationship is clear** for zinc and cadmium metal.
4. **The price-ratio rule points to mass.** Cadmium cost 3.90 USD/kg in 2025 [4] and North American zinc 149 cents per pound, or 3.28 USD/kg [9]. The ratio is 1.2, far below 5 (*calculated*).
5. **Cadmium is a minor co-product.** At about 3 kg per tonne of zinc it is 0.3% of the metal output, below the 1% limit at which a co-product enters that decision.

Three options remain for a person to choose between: a burden-free cake under cut-off, a mass share of the shared zinc steps, or a published sector rule. A cake without burden would also need a reason why it counts as a waste, since the zinc plant sells or refines it. Sulfuric acid from the roaster gas is a further co-product of the zinc plant and belongs to the same decision.

Returned zinc also needs a rule. The 700 kg of zinc dust enters with its burden and leaves as sulfate that the zinc plant reuses.

## Library interfaces

| Flow | Entry | Note |
| --- | --- | --- |
| Purification cake | None | Needs a primary zinc entry (#1169), or a stated cut-off |
| Zinc dust | Open background activity `zinc` | Metal only; atomising is extra |
| Sulfuric acid | `sulfuric-acid-1` | Only for make-up; the main supply is spent electrolyte |
| Caustic | `chlor-alkali-1` | Check form and concentration |
| Electricity | `power-generation-1` | Or a grid market |
| Refined cadmium | Open background activity `cadmium` | Screening value for the global mix, climate only. Not a check for this route |

Related: [thallium #1690](1690-thallium-recovery.md), [cadmium telluride modules #1660](1660-thin-film-pv-modules.md), primary zinc #1169, lead #1063, cadmium pigments #1208.

## Hazards and emissions

- **Cadmium fume and dust are toxic.** Melting, casting and distillation need enclosure and extraction. The EU levels for these steps are 2–3 mg/Nm³ dust and at most 0.1 mg/Nm³ Cd [7, BAT 132].
- **Water.** Direct discharge from zinc or cadmium production may hold at most 0.1 mg/L Cd as a daily average [7, Table 2].
- **Cells.** The EU conclusions name cell covers and central extraction against diffuse emissions [7, BAT 131].
- **Hydrogen.** Zinc dust in acid makes hydrogen. Ventilate the tanks. Arsine is a further risk if the cake contains arsenic (our judgement).
- **Residues.** EU practice is to refine the cadmium if a market exists, and otherwise to landfill a cadmium-rich precipitate [7, BAT 133]. That disposal case is the alternative to this process.

## Open points

| Missing | Why it matters |
| --- | --- |
| Current Clarksville flowsheet, or another named plant | Confirms the reference route |
| Full cake assay with moisture, Cu, Co, Ni, Pb, As and Tl | Fixes 60% of the feed mass and the purification steps |
| Cell voltage and current efficiency from a plant | Sets the main power use |
| Casting yield and dross assay | Replaces the assumed 10 kg and the 95.0% from sponge to metal |
| Where bleed, dross and wash water really go | Tests the assumed recycle, and turns boundary recovery into site recovery |
| Heat, auxiliary power, water, emissions | Not in this balance |
| Plant data for distillation | Needed for a fair route comparison |
| Allocation decision with #1169 | Sets the burden of the feed |

**Next deliverable:** a block flow diagram with a stream table for one named plant. A person should first confirm the electrolytic route and the cake boundary.

<details>
<summary>Script for the calculated values</summary>

```python
CD, ZN, O2, H2, H2O, ACID = 112.414, 65.38, 31.998, 2.016, 18.015, 98.079
NA2SO4, NAOH = 142.04, 39.997
SO4 = ACID - H2
def case(cd=0.12, zn=0.25, cu=0.03, ew=0.96, dust=700.0, liq_cd=0.2, liq_zn=35.0, dross=10.0, volts=3.0, ce=0.90):
    cathode = 1000 + dross                       # Cd in cathodes, before melting loss
    sponge = cathode/ew                          # Cd in sponge; ew runs from sponge to cathode only
    zn_sp = sponge/0.80*0.05                     # Zn in sponge
    bleed = sponge - cathode                     # Cd in electrolyte bleed
    na = 65/NAOH/2                               # kmol Na2SO4 from the flux, which returns with the dross
    excess = dust - sponge*ZN/CD - zn_sp         # dust that only makes hydrogen
    cake = 9000.0
    for _ in range(200):
        res = cu*cake/0.49                       # copper residue, 49% Cu and 2% Cd
        zc = zn*cake
        # sulfate leaves with Zn and Cd in the liquor and the bleed; acid arrives as spent electrolyte
        zfix = zc + dust - zn_sp                 # Zn to liquor, without electrolyte Zn
        vol = 1.0
        for _ in range(200):                     # liquor volume, m3
            cl = liq_cd*vol
            acid = ACID*((zfix + zn_sp)/ZN + (cl + bleed)/CD + na)
            ze = acid/200*65                     # Zn that comes with the spent electrolyte
            vol = (zfix + ze)/liq_zn
        cake = (sponge + cl + 0.02*res - dross)/cd    # dross returns to the leach
    # oxygen: cake Zn and Cd dissolve with air; sponge Zn and Cd too; cathode releases it again
    dissolved = (zc/ZN + (cd*cake + dross - 0.02*res)/CD + zn_sp/ZN + sponge/CD)
    o2in, o2out = dissolved*O2/2, cathode/CD*O2/2
    h2 = excess/ZN*H2
    water = (dissolved - cathode/CD + 2*na)*H2O
    rest = cake*(1 - cd - zn - cu)
    ins = {"Purification cake": cake, "Sulfuric acid in spent electrolyte": acid, "Zinc sulfate in spent electrolyte": ze*(ZN + SO4)/ZN,
           "Zinc dust": dust, "Caustic flux": 65.0, "Oxygen from air": o2in}
    outs = {"Refined cadmium": 1000.0, "Copper residue": res,
            "Zinc sulfate to zinc circuit": (zfix + ze)*(ZN + SO4)/ZN, "Cadmium sulfate in that liquor": cl*(CD + SO4)/CD,
            "Electrolyte bleed (Zn and Cd sulfates)": zn_sp*(ZN + SO4)/ZN + bleed*(CD + SO4)/CD,
            "Sodium sulfate in that liquor": na*NA2SO4, "Rest of the cake": rest - 0.49*res, "Anode oxygen": o2out,
            "Water formed": water, "Hydrogen": h2}
    info = dict(feed_cd=cd*cake, res_cd=.02*res, liq_cd=cl, bleed=bleed, dross=dross, rec=1000/(cd*cake), once=1000/(cd*cake + dross), sponge=sponge,
                sponge_gross=sponge/.8, zn_cake=zc, ze=ze, dust=dust, zn_sp=zn_sp, zn_liq=zfix+ze, vol=vol, evol=acid/200, excess=excess,
                stoich=sponge*ZN/CD, cu=cu*cake, kwh=cathode*2*96485/CD/3600*volts/ce, bleed_m3=zn_sp/55)
    return ins, outs, info
i, o, r = case()
for t in (i, o):
    for k, v in t.items(): print(f"{k:42s}{v:10,.1f}")
    print("TOTAL", round(sum(t.values()), 2))
print({k: round(v, 3) for k, v in r.items()})
print("Zn", round(r["zn_cake"]+r["ze"]+r["dust"], 1), round(r["zn_liq"]+r["zn_sp"], 1), "Cd", round(r["res_cd"]+r["liq_cd"]+r["bleed"]+1000, 1))
for kw in ({"cd": .09, "zn": .27}, {"ew": .98}, {"ew": .92}, {"dross": 0}, {"dross": 30}, {"liq_cd": .04}, {"liq_zn": 82}, {"cu": .015}, {"cu": .05}, {"volts": 2.5, "ce": .95}, {"volts": 4, "ce": .85}):
    a, b, q = case(**kw); print(kw, round(a["Purification cake"]), round(q["rec"], 4), round(q["kwh"]), round(sum(a.values())-sum(b.values()), 3))
print("30-day", 250*(1-.4153)*.0834, 250*.0834, 7.42/12.38, 5600/12.38, 250/3.25, 250/3.25*.09)
s=.0325/.49; print("CN1", .02*s/.075, "Clarksville", 118*3, "world", 23000/13800, "price", 1.49/0.45359, 3.90/(1.49/0.45359))
```

</details>

## Source register

Checked on 2026-12-28. Facts are restated in our own words; no table, figure or text is copied.

| No. | Source | Access and use | Reuse |
| --- | --- | --- | --- |
| 1 | US EPA (1980), *Industrial Process Profiles for Environmental Use, Chapter 28: Primary Zinc Industry*, EPA-600/2-80-169, [AP-42 reference copy](https://gaftp.epa.gov/ap42/ch12/s07/reference/ref14_c12s07_1995.pdf) | Open. Processes 16–18, report pp. 74–81, read through the scan's text layer. Old data, mostly without plant names | US government report; facts only |
| 2 | USGS, *Minerals Yearbook 2002: Cadmium* (J. Plachy), [ICdA copy](https://www.cadmium.org/wp-content/uploads/2021/11/UP_2010-06-27_11-05-00_cadmmyb02.pdf) | Open. Pages 15.1–15.2: Clarksville route, cake assay, Big River Zinc | US public domain |
| 3 | USGS, [*Minerals Yearbook 2019: Cadmium*](https://pubs.usgs.gov/myb/vol1/2019/myb1-2019-cadmium.pdf) | Open. Production section: concentrate grade, Clarksville as electrolytic refinery with cadmium metal | US public domain |
| 4 | USGS, [*Mineral Commodity Summaries 2026: Cadmium*](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cadmium.pdf) | Open. Production, price, world table | US public domain |
| 5 | CN 103924095 A (2014), [recovery of cadmium from copper-cadmium slag](https://patents.google.com/patent/CN103924095A/en) | Open. Background, Table 1, Examples 1–4, machine translation. Claims, not verified plant data | Facts only |
| 6 | CN 102382980 A (2012), [cadmium from sponge cadmium](https://patents.google.com/patent/CN102382980A/en) | Open. Example 2 and its cake assay. Used as a check only | Facts only |
| 7 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj), non-ferrous metals BAT conclusions | Read in the [legislation.gov.uk copy](https://www.legislation.gov.uk/eudn/2016/1032/annex): BAT 131–133, Tables 2 and 38 | Official text; facts only |
| 8 | International Cadmium Association (2020), [report on cadmium production and trade](https://www.cadmium.org/wp-content/uploads/2021/11/icda-report-on-worldwide-cadmium-production-and-trade-2020.pdf) | Open. Sections 1 and 2.2: cadmium per tonne of zinc, smelter capacities | No open licence found; facts only |
| 9 | USGS, [*Mineral Commodity Summaries 2026: Zinc*](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-zinc.pdf) | Open. Price and world refined output | US public domain |

**Not read.** The [EU reference document for non-ferrous metals (2017)](https://publications.jrc.ec.europa.eu/repository/handle/JRC107041) did not download, so its cadmium consumption data are missing; the legal conclusions [7] were read instead. The ATSDR profile listed in #773 did not download either. Teck's product page was not opened. The two [Ullmann](https://doi.org/10.1002/14356007.a04_499) [chapters](https://doi.org/10.1002/14356007.a26_607) are licensed pointers only, and no value comes from them. No value from a licensed database is used.
