# Titanium sponge by the Kroll process

[Issue #1163](https://github.com/ChemE-as-Code/process-library/issues/1163) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity is not assessed.

**Recommendation: worth an entry, as one integrated plant.** It should run from titania slag to crushed sponge, with the magnesium chloride electrolysis inside the boundary. Per 1,000 kg of sponge, the screening balance needs about 2,050 kg of slag, 330 kg of coke, 580 kg of make-up chlorine and 100 kg of make-up magnesium.

The reduction step has good open data: four batch records from two patents agree within 1%. The weak points are **energy**, where the step data date from 1971, and the **losses of the magnesium loop**.

**ASSUMED** marks our own choices, *calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the source register.

## Product

The functional unit is **1,000 kg of crushed, vacuum-distilled titanium sponge** at the plant gate, before packing. It is melting stock for ingot.

The reference grade is the US government purchase specification of 1951–1952, the only complete open limit set we found [1, p. 1046]:

| Property | Limit in the specification [1, p. 1046] | Modern sponge from the same route |
| --- | --- | --- |
| Titanium | 99.3% or more | **OPEN**; 99.7% **ASSUMED** in the balance |
| Iron | 0.25% or less | **OPEN** |
| Chlorine | 0.15% or less | 0.020% in the best part of an 8 t block [2, ¶0093 and Table 1] |
| Magnesium | 0.10% or less | 0.009% in the same sample [2, ¶0093 and Table 1] |
| Nitrogen | 0.03% or less | **OPEN** |
| Oxygen | None stated, **OPEN** | **OPEN** |
| Vickers hardness | 250 or less | **OPEN** |

This specification is historical. Buyers today use ASTM B299, whose limits are copyrighted and were not read. A later entry needs its iron and oxygen limits.

## Boundary

| Step | In the boundary? | Why |
| --- | --- | --- |
| Slag smelting, coke calcining | No | Purchased feeds |
| Chlorination of slag with coke in a fluidised bed | **Yes** | Uses the chlorine that the cells return |
| TiCl₄ condensation, vanadium removal, distillation | **Yes** | Metal grade needs a cleaner TiCl₄ than pigment [3, PDF p. 8] |
| Magnesium reduction and vacuum distillation | **Yes** | The core of the process |
| **MgCl₂ electrolysis, with the Mg and Cl₂ loops** | **Yes** | See below |
| Crushing, sieving, sorting | **Yes** | Sets the grade |
| Off-gas and iron chloride treatment | **Yes**, reagents **OPEN** | Same duty as in `titanium-dioxide-1` |
| Melting to ingot, alloying | No | A different product |

**Electrolysis belongs inside.** Each tonne of sponge makes about 4 t of MgCl₂ (*calculated*). The cells turn it back into nearly all the magnesium and 82% of the chlorine the plant needs. Leaving them out would show a large false demand for both.

### Relation to titanium-dioxide-1

`titanium-dioxide-1` already chlorinates an 88% TiO₂ feedstock and distils TiCl₄, but it burns all the TiCl₄ to pigment and sells none. **Reuse its chlorination and purification section as the design template, not as a supplier.** Three things change:

- **Chlorine source.** It comes back from electrolysis, not from TiCl₄ oxidation.
- **Purity.** Crude TiCl₄ holds 200–4,000 ppm of vanadium. Pigment already needs less than 10 ppm, preferably less than 5 [4, col. 2:7–12]. Metal needs a purer TiCl₄, above all in oxygen and carbon [3, PDF p. 8]. Its limits are **OPEN**.
- **Size.** 10,000 t/a of sponge needs about 40,000 t/a of TiCl₄ (*calculated*).

**Should an entry start from purchased TiCl₄? Only as a variant.** ATI's plant at Rowley, Utah, worked that way. It bought TiCl₄ and magnesium by rail and could not recycle magnesium [5, p. 59142]. It was idled in 2016; the US government names the cost of shipping TiCl₄ as one factor [5, p. 59126, note 50]. If the variant keeps its own cells, it must also find an outlet for about 2,700 kg of chlorine per tonne of sponge (*calculated*).

## Route and scale

All makers of sponge for aerospace and other industrial uses run the Kroll process [5, p. 59124].

1. **Chlorinate.** TiO₂ + 2 Cl₂ + C → TiCl₄ + CO₂, with some CO. The bed runs at 800–1,000 °C [6, col. 7:45–50].
2. **Purify.** Cool, separate the metal chlorides, condense, remove vanadium and distil.
3. **Reduce.** TiCl₄ + 2 Mg → Ti + 2 MgCl₂. Liquid TiCl₄ is fed onto molten magnesium under argon at about 800 °C [7, col. 10:1–6]. MgCl₂ is tapped as a liquid.
4. **Distil under vacuum.** Leftover magnesium and MgCl₂ evaporate at about 1,000–1,050 °C [2, ¶0090; 7, col. 10:16–19].
5. **Electrolyse.** MgCl₂ → Mg + Cl₂ in a molten salt bath at about 670 °C [8, col. 4:36–41].
6. **Crush, sieve and sort.**

**Alternatives not chosen.** Acid leaching instead of distillation loses the unused magnesium and adds oxygen; it is no longer used for Kroll sponge [9, PDF p. 12]. Sodium reduction (Hunter) survives only for small electronic-grade output.

| Scale | Value | Source |
| --- | ---: | --- |
| World sponge output, 2025, estimate | 370,000 t, without the USA | [10, p. 2] |
| China | 260,000 t | [10, p. 2] |
| Japan | 53,000 t | [10, p. 2] |
| USA | None; the last plant closed in 2024 | [10, p. 1] |
| Osaka Titanium, capacity in 2022 | 40,000 t/a | [11, p. 79.4] |
| Toho Titanium, capacity in 2022 | 25,000 t/a | [11, p. 79.4] |

Deployment of the route is therefore confirmed. No single plant with a full open inventory was found.

## Do the source records agree with the chemistry?

Stoichiometry needs 3.962 kg of TiCl₄ and 1.015 kg of magnesium per kg of titanium, and gives 3.978 kg of MgCl₂ (*calculated*).

### Reduction batches

| Record | Mg charged | TiCl₄ fed | Sponge | Sponge ÷ titanium fed | Mg excess |
| --- | ---: | ---: | ---: | ---: | ---: |
| Toho, 8 t retort [2, ¶0088–0091] | 10 t | 32 t | 8.0 t | 99.1% | 22% |
| Toho, 6 t retort [2, ¶0097–0098] | 7.5 t | 24 t | 6.0 t | 99.1% | 22% |
| Ishizuka, example 1 [7, col. 9:14–21 and 47] | 9 t | 25 t | 6.2 t | 98.3% | 40% |
| Ishizuka, example 2 [7, col. 10:1–6 and 26–27] | 7 t | 20 t | 5 t | 99.1% | 37% |

The last two columns are *calculated*. Toho gives 8.0 t and 6.0 t as the *standard* output of its retorts, not as weighed results. Ishizuka reports recovered metal, but rounded.

A 1974 panel report on a US plant was set aside. Its TiCl₄ charge holds only about 84% of the titanium in the sponge it states (*calculated* from [12, pp. 19–20]).

### Chlorinator

One patent gives rates for a 4 m fluidised bed that ran for 200 hours [6, cols. 12:31–13:7]. The feed was 8,350 kg/h of a mix of 86% slag and 14% coke, with 12,110 kg/h of chlorine. It made about 15,020 kg/h of TiCl₄.

- **Titanium.** 15,020 kg/h equals full conversion of the TiO₂ (15,007 kg/h, *calculated*). It looks computed, not measured. The same patent says "more than 95%" [6, col. 5:59–60], so **we use 95%**.
- **Chlorine.** The stated feed matches the need within 0.2% if iron leaves as FeCl₂ (12,092 kg/h, *calculated*). With FeCl₃ the need would be 12,354 kg/h. We therefore count FeCl₂.
- **Second example.** With a slag of 80.1% TiO₂ the patent states the same chlorine feed for less TiCl₄ [6, col. 13:11–59]. That leaves about 600 kg/h of chlorine unexplained (*calculated*), so we use the first example only.

### Magnesium cells

A patent on bipolar cells reports 1.4 t of magnesium and 4.1 t of chlorine in 24 hours at 10.29 kWh/kg Mg [8, col. 4:42–49]. The ratio of 2.93 fits the theoretical 2.917. The stated 30 V and 5,000 A give the same energy, and a current efficiency of 92% (*calculated*).

## Screening balance

**Basis: 1,000 kg of sponge from an 8 t Toho batch.** All values are *calculated* from these inputs:

| Input | Value | Basis |
| --- | --- | --- |
| Purified TiCl₄ | 4,000 kg | 32 t per 8 t [2, ¶0088–0089] |
| Magnesium charge | 1,250 kg | 10 t per 8 t [2, ¶0088–0089] |
| Slag | 88.0% TiO₂, 8.2% Fe₂O₃, 1.9% MgO, 1.1% CaO, 0.8% other | [6, col. 12:36–41] |
| Coke | 14 kg per 86 kg of slag, counted as pure carbon | Ratio [6, col. 12:32–33]; purity **ASSUMED** |
| TiO₂ converted | 95% | Lower end of the patent's statement [6, col. 5:59–60] |
| TiCl₄ kept in purification | 98.5% | **ASSUMED**: cyclone, condenser and still losses of `titanium-dioxide-1` (its DESIGN.md D-006) |
| Magnesium lost from the loop | 100 kg, all as MgCl₂ | Lower end of 0.1–0.2 t/t, a 1971 figure [13, Table 12, p. 39]; loss as MgCl₂ is **ASSUMED** |
| Titanium in sponge | 99.7% | **ASSUMED** |

| In, kg | | Out, kg | |
| --- | ---: | --- | ---: |
| Titania slag | 2,045 | **Titanium sponge** | **1,000** |
| Coke | 333 | CO₂ and CO from the chlorinator | 863 + 227 |
| Chlorine make-up | 583 | FeCl₂, MgCl₂ and CaCl₂ from slag | 403 |
| Magnesium make-up | 100 | MgCl₂ lost from the loop | 392 |
| | | Unreacted TiO₂ | 90 |
| | | Slag inerts | 16 |
| | | TiCl₄ lost in purification | 61 |
| | | Titanium not accounted for | 13 |
| | | Residual | −3 |
| **Total** | **3,061** | **Total** | **3,061** |

Column sums may differ by 1 kg from rounding. The residual is the 3 kg of iron, oxygen and other impurities in the sponge: they come from the retort wall, air and magnesium, which the inputs do not list. Burning the CO raises the CO₂ to 1,220 kg.

**Internal loops**

| Stream | kg per 1,000 kg sponge |
| --- | ---: |
| Chlorine to the chlorinator | 3,282 |
| – of which returned by the cells | 2,699 |
| Crude TiCl₄ | 4,061 |
| Magnesium consumed in reduction | 1,025 |
| Unused magnesium, distilled over into the vessel of the next batch, as in [7, col. 10:28–32] | 225 |
| MgCl₂ formed | 4,016 |
| MgCl₂ to the cells | 3,624 |
| Magnesium made in the cells | 925 |

**Element accounts, kg**

| Element | In | Out |
| --- | ---: | --- |
| Titanium | 1,079 | 997 sponge, 54 unreacted, 15 lost TiCl₄, 13 not accounted for |
| Chlorine, make-up | 583 | 246 slag salts, 292 lost MgCl₂, 45 lost TiCl₄ |
| Magnesium, make-up | 100 | 100 lost MgCl₂ |

The chlorine and magnesium accounts close **by construction**, because the make-up is found by difference. They do not prove the loss figures. The magnesium account excludes the 23 kg that enters as MgO in the slag and leaves in the slag salts.

Overall titanium recovery is 92% (*calculated*). An independent report puts it at about 90% from rutile [12, p. 22].

### What moves the result

| Case | Slag | Coke | Cl₂ make-up | Mg make-up | Cell power, kWh |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **2,045** | **333** | **583** | **100** | **9,520** |
| All TiO₂ converted | 1,943 | 316 | 571 | 100 | 9,520 |
| No magnesium loss | 2,045 | 333 | 291 | 0 | 10,549 |
| Magnesium loss 200 kg | 2,045 | 333 | 875 | 200 | 8,491 |
| TiCl₄ recovery 95% (**ASSUMED**) | 2,121 | 345 | 704 | 100 | 9,520 |

**Magnesium loss controls the chlorine make-up.** If the 100 kg left as metal or oxide and not as MgCl₂, the chlorine make-up would fall to 291 kg. The fall in cell power with higher loss is no saving, since the replacement magnesium must be made elsewhere. Unreacted chlorine in the off-gas is left out; the patent only says that more than 95% is converted [6, col. 7:49–50].

## Batch size and cycle

| Item | Value | Source |
| --- | --- | --- |
| Retort size | 6–8 t of sponge per batch | [2, ¶0088, ¶0097] |
| TiCl₄ feeding, 8 t batch | About 65 h | *Calculated* from 3.3 kg/(min·m²) on 2.5 m² [2, ¶0088–0089]. The source gives this rate for the first half only; using it throughout is **ASSUMED** |
| Vacuum heating, 8 t batch | 73 h at 1,050 °C | *Calculated* from the formula in [2, ¶0090] with a 750 mm radius |
| Older 5 t batch | About 50 h of feeding, 80 h of distillation | [7, col. 10:4–6 and 22–24] |
| Whole cycle with heating and cooling | About 10 days for a 10 t reactor | Review article [14, p. 5] |

A plant of 10,000 t/a (**ASSUMED** size) runs 1,250 batches of 8 t a year. At 10 days per cycle and 90% availability (**ASSUMED**) it needs about 38 retort positions (*calculated*). An entry needs a batch recipe for these and a steady model for the rest.

## Sponge grades

No open source gives a plant's split between ingot-grade and off-grade sponge. It stays **OPEN**, and the balance counts the whole block as product.

- Sponge near the retort wall picks up iron or nickel and must be downgraded [9, PDF p. 10].
- In Toho's example the bottom 5% of the block (0.4 t) is removed as low quality. The next 45% (3.6 t) is collected as low-chlorine sponge [2, ¶0091]. The upper half holds more chlorine, but the source does not call it off-grade.

If a share *x* of the block is scrapped, divide every figure per tonne by (1 − *x*).

## Energy

**kWh per 1,000 kg of sponge**

| Step | Electricity | Basis |
| --- | ---: | --- |
| Chlorination | 1,100 | 1971 estimate, 1,000 kWh per short ton of Ti [13, Table 13, p. 44] |
| TiCl₄ purification | 2,430 | 1971 estimate from cost data, 2,200 [13, Table 13, p. 44; p. 70] |
| Vacuum distillation | 7,170 | 1971 estimate, 6,500 [13, Table 13, p. 44] |
| MgCl₂ electrolysis | 9,520 | *Calculated*: 925 kg Mg at 10.29 kWh/kg [8, col. 4:48–49] |
| **Sum** | **20,200** | *Calculated* |
| Retort heating, crushing, argon, vacuum auxiliaries, rectifier loss | **OPEN** | |

The 1971 figures were converted from short tons (*calculated*), with one tonne of sponge counted as one tonne of titanium.

**Cell power varies by type.** The same patent gives 9.94 and 11.73 kWh/kg for two other baths [8, cols. 4:62–63 and 5:4–5]. That is 9,200–10,850 kWh per tonne of sponge (*calculated*). Cells of 1971 took 8.25 kWh/lb [13, p. 70], or 16,800 kWh per tonne.

**Check against a newer estimate.** A US DOE study gives 26,300 kWh/t for sponge production and 6,400 kWh/t for TiCl₄ (*calculated* from Btu/lb [15, p. 9]). Its grid-loss figures imply that about 90% and 9% of these are electricity (*calculated*). That makes about 24,200 kWh/t of electricity in total, 20% above our sum. DOE took the step values from a 2004 paper and assumed that they include magnesium recovery [15, p. 23].

The two totals are of the same size, but they split it differently: 3,500 against 600 kWh/t for making TiCl₄. **Do not use the step split as design data.**

The 1971 study also lists 9,200 kWh of propane per short ton for the reduction furnaces and 11,500 kWh of fuel for a dry room [13, Table 13, p. 44]. We left both out. They belong to retorts that were opened before distillation.

## Emissions, waste and hazards

- **CO₂.** 1,220 kg per tonne from coke, once CO is burnt. Upstream power will matter more: at 20,200 kWh/t, each 0.1 kg CO₂/kWh of grid intensity adds 2.0 t (*calculated*).
- **Solids.** Iron, magnesium and calcium chlorides, unreacted slag and lost MgCl₂. The neutralising lime and the cake are **OPEN**.
- **Scrubber water.** US discharge allowances from the 1980s per tonne of titanium: 41,303 L for the reduction area, 21,254 L for the MgCl₂ melt cell and 297,559 L for chlorine liquefaction [16, p. 4963]. They apply only to plants with these scrubbers. Vacuum distillation makes no wastewater [16, p. 4843].
- **Regulated substances.** The US risk management rule lists chlorine and TiCl₄ at 2,500 lb each (40 CFR 68.130). The process safety rule lists chlorine at 1,500 lb (29 CFR 1910.119, Appendix A). Whether a plant exceeds them depends on its inventory: **OPEN**.
- **Not assessed:** molten magnesium, reaction of TiCl₄ and MgCl₂ smut with water, sponge fires, and argon in closed rooms.

## Library links

| Entry | Link |
| --- | --- |
| `titanium-dioxide-1` | Template for chlorination, purification, off-gas and waste treatment |
| `chlor-alkali-1` | Make-up chlorine |
| `asu-1` | Argon; consumption **OPEN** |
| `lci/open/chemicals-feeds-c2.yaml` | `titanium-slag-from-ilmenite-electric-smelting` for the slag |
| `lci/open/metals-alloys.yaml` | `titanium-sponge`, one published carbon footprint of 45.1 kg CO₂e/kg. Compare an entry with it; do not feed it into the plant |
| `lci/open/inorganics-gases-fertilisers.yaml` | `titanium-tetrachloride-chlorination-of-titanium-slag`, for the purchased-TiCl₄ variant |
| [Primary magnesium, #787](787-primary-magnesium.md) | Make-up magnesium. That brief models the Pidgeon route, not electrolysis |
| [Ferrotitanium, #840](840-aluminothermic-ferrotitanium.md) | Neighbouring product; it does not use sponge |

## Open points

| Missing | Why it matters |
| --- | --- |
| Metered electricity per step at a plant of today | Decides the carbon footprint |
| Magnesium and MgCl₂ losses, and the form in which they leave | Sets the chlorine make-up |
| Split between ingot-grade and off-grade sponge | Scales every figure per tonne |
| Iron and oxygen limits of a current specification | The reference grade dates from 1951–1952 |
| Weighed TiCl₄ yield of a chlorinator, and purification losses | The 95% and 98.5% are a bound and an assumption |
| Argon, retort steel, lime and cooling water | Not in any source read |
| Heat recovered from the reduction | The reaction gives off heat; no source quantifies its use |

<details>
<summary>Script for the calculated values</summary>

```python
Ti, Cl, Mg, O, C, Fe, Ca = 47.867, 35.45, 24.305, 15.999, 12.011, 55.845, 40.078
TiCl4, MgCl2, TiO2, Cl2 = Ti + 4*Cl, Mg + 2*Cl, Ti + 2*O, 2*Cl

print("per kg Ti: TiCl4", round(TiCl4/Ti, 3), "Mg", round(2*Mg/Ti, 3), "MgCl2", round(2*MgCl2/Ti, 3))
# Batches: Mg, TiCl4, sponge (last row: 1974 report, midpoints in 1,000 lb)
for mg, tic, sp in ((10, 32, 8), (7.5, 24, 6), (9, 25, 6.2), (7, 20, 5), (16.5, 46.5, 14)):
    t = tic*Ti/TiCl4
    print("sponge/Ti", round(sp/t, 3), "Ti/sponge", round(t/sp, 3), "Mg excess", round(mg/(tic*2*Mg/TiCl4) - 1, 3))
# Chlorinator, kg/h: full conversion and chlorine need with FeCl2 and FeCl3
slag = 8350*0.86
for ti, fe, mg, ca, made in ((.88, .082, .019, .011, 15020), (.801, .098, .037, .022, 13670)):
    base = made/TiCl4*2*Cl2 + slag*(mg/(Mg + O) + ca/(Ca + O))*Cl2
    n = slag*fe/(2*Fe + 3*O)*2
    print("TiCl4 at full conversion", round(slag*ti/TiO2*TiCl4), "Cl2", round(base + n*Cl2), round(base + 1.5*n*Cl2))
# Cell: 4 electrode pairs, 7 cells in series each, 5,000 A, 30 V, 24 h
print("current efficiency", round(1400/(4*7*5000*24*Mg/2/26801.5), 3), "kWh/kg", round(4*30*5*24/1400, 2))

def balance(conv=0.95, rec=0.985, mgloss=100.0, kwh=10.29):   # kg per 1,000 kg sponge
    tic = 4000.0
    crude = tic/rec
    slag = crude/TiCl4/conv*TiO2/0.88
    coke = slag*14/86
    fe, mg, ca = slag*.082/(2*Fe + 3*O)*2, slag*.019/(Mg + O), slag*.011/(Ca + O)
    cl = crude/TiCl4*2*Cl2 + (fe + mg + ca)*Cl2
    formed = tic/TiCl4*2*MgCl2
    lost = mgloss/Mg*MgCl2
    cells = formed - lost
    oxy, c = crude/TiCl4*2 + 1.5*fe + mg + ca, coke/C         # kmol O removed, kmol C
    return {"slag": slag, "coke": coke, "Cl2 make-up": cl - cells*Cl2/MgCl2,
            "Mg make-up": tic/TiCl4*2*Mg - cells*Mg/MgCl2, "cell kWh": cells*Mg/MgCl2*kwh,
            "crude": crude, "Cl2 to chlorinator": cl, "Cl2 returned": cells*Cl2/MgCl2,
            "MgCl2 formed": formed, "MgCl2 to cells": cells, "Mg from cells": cells*Mg/MgCl2,
            "CO2": (oxy - c)*(C + 2*O), "CO": (2*c - oxy)*(C + O), "CO2 burnt": c*(C + 2*O),
            "slag salts": fe*(Fe + Cl2) + mg*MgCl2 + ca*(Ca + Cl2), "MgCl2 lost": lost,
            "TiO2 unreacted": slag*.88*(1 - conv), "inerts": slag*.008, "TiCl4 lost": crude - tic,
            "Ti not accounted": tic*Ti/TiCl4 - 997}

b = balance()
print({k: round(v, 1) for k, v in b.items()})
total_in = sum(b[k] for k in ("slag", "coke", "Cl2 make-up", "Mg make-up"))
total_out = 1000 + sum(b[k] for k in ("CO2", "CO", "slag salts", "MgCl2 lost", "TiO2 unreacted", "inerts", "TiCl4 lost", "Ti not accounted"))
print("in", round(total_in, 1), "out", round(total_out, 1), "Ti recovery", round(997/(b["slag"]*.88*Ti/TiO2), 3))
for kw in ({"conv": 1}, {"mgloss": 0}, {"mgloss": 200}, {"rec": .95}, {"kwh": 9.94}, {"kwh": 11.73}, {"kwh": 8.25/.45359237}):
    print(kw, [round(v) for v in list(balance(**kw).values())[:5]])

per_t = 1/0.90718474                                          # short ton to tonne
steps = [1000*per_t, 2200*per_t, 6500*per_t, b["cell kWh"]]
print("electricity", [round(s) for s in steps], round(sum(steps)))
grid = 10553/3412.14 - 1                                      # DOE: Btu lost per Btu of electricity
for btu, site, off in ((40767, .67, 1.26), (9962, .16, .03)):
    print("DOE kWh/t", round(btu*2.326/3.6), "electric", round(off/site/grid, 2), round(btu*2.326/3.6*off/site/grid))
print("feed h", round(32000/(3.3*2.5*60), 1), "vacuum h", 0.26*750 - 122, "positions", round(1250/(365*.9/10), 1))
```

</details>

## Sources and reuse

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. Atomic masses in the script are standard values.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | US Bureau of Mines, [Minerals Yearbook 1952](https://archive.org/details/pub_usgov-minerals-yearbook_1952_1), vol. 1, Titanium | Page 1046, read as an image | US government work, public domain |
| 2 | [US 2021/0108287 A1](https://patents.google.com/patent/US20210108287A1/en), Toho Titanium, sponge titanium, 2021 | Paragraphs 0088–0098, Table 1 | US patent text; facts only |
| 3 | US EPA, [Titanium and Titanium Dioxide](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-ti.pdf), mineral processing sector report, undated | PDF page 8 | US EPA publication; facts only |
| 4 | [US 3,533,733](https://patents.google.com/patent/US3533733A/en), purifying crude TiCl₄ vapour, 1970 | Vanadium in crude and pigment-grade TiCl₄, column 2 | US patent text; facts only |
| 5 | US Department of Commerce, [report on imports of titanium sponge](https://www.govinfo.gov/content/pkg/FR-2021-10-26/pdf/2021-23301.pdf), 86 FR 59115, 2021 | Pages 59124, 59126, 59142 | US government work, public domain |
| 6 | [US 10,421,054 B2](https://patents.google.com/patent/US10421054B2/en), fluidised bed for TiCl₄, 2019 | Columns 5, 7, 12 and 13 | US patent text; facts only |
| 7 | [US 4,565,354](https://patents.google.com/patent/US4565354A/en), Ishizuka, purified refractory metal, 1986 | Columns 9 and 10 | US patent text; facts only |
| 8 | [US 4,495,037](https://patents.google.com/patent/US4495037A/en), Ishizuka, electrolytic magnesium, 1985 | Columns 4 and 5 | US patent text; facts only |
| 9 | Gambogi and Gerdemann, [Titanium Metal: Extraction to Application](https://www.osti.gov/servlets/purl/900531), DOE/ARC-1999-060 | PDF pages 10 and 12 | Written by US government staff; facts only |
| 10 | USGS, [Mineral Commodity Summaries 2026, Titanium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-titanium.pdf) | Pages 1–2 of the PDF | US public domain |
| 11 | USGS, [Minerals Yearbook 2022, Titanium](https://pubs.usgs.gov/myb/vol1/2022/myb1-2022-titanium.pdf) | Page 79.4 | US public domain, except credited third-party material |
| 12 | National Materials Advisory Board, [Direct Reduction Processes for the Production of Titanium Metal](https://apps.dtic.mil/sti/tr/pdf/ADA374031.pdf), 1974 | Pages 19–20 and 22, only as checks | Reproduction needs permission. Facts only; no value enters the balance |
| 13 | Bravard and Portal, [Energy Expenditures Associated with the Production and Recycle of Metals](https://www.osti.gov/servlets/purl/7351678), ORNL-MIT-132, 1971 | Pages 39, 44 and 70 | US national laboratory report by a contractor; no licence stated. Facts only |
| 14 | [Research Progress of Titanium Sponge Production: A Review](https://doi.org/10.3390/met13020408), *Metals* 13, 408, 2023 | Page 5 | CC BY 4.0 |
| 15 | US DOE, [Bandwidth Study, Titanium Manufacturing](https://www.energy.gov/sites/prod/files/2017/12/f46/Titanium_bandwidth_study_2017.pdf), 2017 | Pages 9 and 23 | US DOE publication; facts only |
| 16 | US EPA, [Development Document, Nonferrous Metals Manufacturing, vol. IX](https://www.epa.gov/sites/production/files/2015-10/documents/nfmm_dd_1989_vol_9.pdf), 1989 | Pages 4843 and 4963 | US EPA publication; facts only |

The two US rules were read at [eCFR](https://www.ecfr.gov/) in the version of 1 December 2026.

**Not used.** The Ullmann chapter named in the issue was not read; only the scope note there was. No value comes from it or from ProBas, BAFU, KBOB, HiQLCD or ecoinvent.
