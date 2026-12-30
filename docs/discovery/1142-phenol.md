# Phenol from cumene, with acetone as co-product

**Unreviewed discovery brief** for
[#1142](https://github.com/ChemE-as-Code/process-library/issues/1142) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity and review: **not assessed**.

**Recommendation: do not open a separate phenol entry.**
[`acetone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/acetone-1/DESIGN.md) already is the phenol
plant. It makes 200 kt/a of phenol, and four library processes take their phenol from it. The next step is to replace its assumed
yields with the sourced ones below.

What the evidence supports:

- **Route: confirmed.** Seven of the eight European phenol producers listed by the European Commission oxidise cumene [1, Table 8.1].
- **Mass balance: usable for a concept model.** A patent example gives all main streams of a 25 t/h plant [2]. Our balance on it leaves
  2.9 kg/t open, or 0.2% of the feed.
- **`acetone-1` agrees with it.** Its assumed cumene use is 1,329 kg/t; the patent feeds give 1,327 kg/t. Tar is 47 against 44 kg/t.
- **Steam: uncertain by a factor of 2 to 3.** Published totals run from 2.3–2.8 to 6.3 t/t.
- **Purification of the phenol: OPEN.** We found no open stream data for the last columns or the polishing step.

Numbers in brackets point to the [sources](#sources); "10:36" means column 10, line 36 of a patent. *Calculated* values come from
the [script](#calculation), **ASSUMED** marks our own choices, and **OPEN** marks a gap. t is a metric tonne.

| Short name | Compound | Formula |
|---|---|---|
| CHP | Cumene hydroperoxide | C₉H₁₂O₂ |
| DMBA | Dimethylbenzyl alcohol; the patent calls it DMPC | C₉H₁₂O |
| AMS | Alpha-methylstyrene | C₉H₁₀ |
| ACP | Acetophenone | C₈H₈O |
| DCP | Dicumyl peroxide | C₁₈H₂₂O₂ |

## Product

**Functional unit: 1,000 kg of phenol (counted as 100%) in molten product at the plant gate.** Acetone is a co-product.

| Property | Target | Basis |
|---|---|---|
| Phenol | At least 99.6 wt% | AdvanSix high-purity grade, "Product specifications" table [3]. The sheet's small print calls its values typical, not binding |
| Water | At most 0.03 wt% at loading | The same |
| Solidification point | At least 40.6 °C | The same |
| Colour, molten | At most 20 APHA | The same |
| State | Liquid, 60 °C, 300 kPa(a) | As `acetone-1` delivers it (**ASSUMED** there) |
| Limits on carbonyls and 2-methylbenzofuran | **OPEN** | They matter for bisphenol A. The EU document names the second as an impurity [1, p. 407] but gives no limit |

**Reference capacity: 200 kt/a over 8,000 h/a, 25 t/h** (**ASSUMED**, the basis of `acetone-1`). It lies in the range of the European
cumene-route plants, 185 to 680 kt/a [1, Table 8.1]. The patent example makes 25.5 t/h, so no scale-up is needed.

## Routes and industrial evidence

| Route | Status | Decision |
|---|---|---|
| **Cumene oxidation and acid cleavage** | Most used worldwide and predominant in Europe [1, p. 396] | **Reference** |
| Toluene through benzoic acid | No longer commercial, according to the EU document [1, p. 396]. Kalama, Washington, was listed at 32 kt/a in 1993 [4, Table 5-6] | Named variant |
| Direct oxidation of benzene | Not yet used commercially in 2017 [1, p. 396] | Named variant |
| Coal tar | 10 kt/a at Castrop-Rauxel [1, Table 8.1] | Named variant |
| Benzene sulfonation, chlorobenzene hydrolysis | No longer used in Europe [1, p. 396] | Not considered |

**Plants on the cumene route**

| Site | Phenol, kt/a | Note |
|---|---:|---|
| INEOS, Antwerp (Doel), Belgium | 680 | [1, Table 8.1; 5]. **Not running:** INEOS postponed the planned 2027 restart in June 2026 [6] |
| INEOS, Gladbeck, Germany | 650 | [1, Table 8.1; 5] |
| INEOS, Mobile (Theodore), USA | Over 540 | [5]. **It reported making 383 kt in 2023** [12, *Manufacture-Import Information*] |
| AdvanSix, Frankford (Philadelphia), USA | 367 in 1993 | Then Allied-Signal [4, Table 5-6]. It still makes phenol, acetone and AMS from cumene [7]. Present capacity **OPEN** |

**US market:** 1,134 to 1,814 kt/a in each year from 2020 to 2023, manufacture and imports together [12, *Nationally Aggregated Production
Volumes*; converted from 2.5–4.0 billion lb]. This file does not name the route.

## Boundary

**Inside**

1. **Oxidation.** Air and cumene react in bubble columns in series at 80–120 °C and up to about 700 kPa, for 4 to 20 hours [1, p. 397].
   By-products are DMBA, ACP and methanol. Spent air passes condensers, activated carbon and a
   regenerative thermal oxidiser, which the EU conclusions ask for on this gas [9, BAT 57].
2. **Concentration.** Vacuum flashing raises CHP from 17–30% to 65–85% [1, p. 398]. The cumene goes back.
3. **Cleavage in two stages** with a little sulfuric acid. The first splits CHP below 90 °C. The second, at 120–150 °C, turns DMBA and DCP
   into AMS [8, claim 1 and Tables I and II].
4. **Neutralisation** with caustic soda or sodium phenate, and separation of the sodium sulfate brine.
5. **Distillation:** crude and finished acetone, a cumene and AMS cut, phenol, tar.
6. **Hydrogenation of AMS** back to cumene.
7. **Phenol recovery from wastewater** by extraction and stripping. It is a best available technique in the EU [9, BAT 59].

**Entering:** cumene, air, hydrogen, sulfuric acid, caustic soda, process water, utilities.

**Leaving:** molten phenol; acetone; tar with acetophenone; brine and other wastewater; spent air; small vents; spent carbon, resin and catalyst.

**Outside:** cumene production, storage, steam raising, burning of the tar, final wastewater treatment.

### By-products

| By-product | Amount, kg/t phenol | Reference fate | Alternative |
|---|---:|---|---|
| AMS | 63 | Hydrogenated to cumene | Purified and sold, as AdvanSix does [7]. Cumene use then rises by 65 kg/t |
| Acetophenone | 16 in the cleavage feed | Leaves with the tar | Recovered as a product, or burnt [1, p. 411] |
| Tar | 44 | Burnt for heat | Cracked to recover feedstock [1, p. 410] |
| Methanol | 4 (*calculated*) | Leaves with water and vents | |

**The tar fate has a named example.** The Frankford air permit lets Boilers 1 and 2 burn natural gas and "waste phenol residue" [10, condition 2.A].
EU conclusions accept both recovery and use as fuel [9, BAT 60]. The range across plants is wide: 20 to 200 kg/t [1, p. 410].

## Mass balance

**Basis: Example 1 of US 6,225,513** [2, 10:34 to 12:18]. It is the patent's comparison case and stands for conventional practice: 82% CHP to cleavage,
DCP cleavage at 90–100 °C. The later examples describe the improved process.
The boundary above has the hotter second stage, 120–150 °C. Its AMS yield should be higher and its tar lower, as Examples 2 to 4 show, so
**this balance is the conservative case**.

### Stoichiometric minimum

C₉H₁₂ + O₂ → C₉H₁₂O₂ → C₆H₆O + C₃H₆O

- **Cumene: 1 kmol per kmol, or 1,277 kg per tonne of phenol** (120.19 / 94.11).
- **Acetone: 617 kg per tonne of phenol** (58.08 / 94.11). The work plan on the issue says 0.613; the molar masses give 0.617.

### From the minimum to real cumene use

| Step | Factor | Cumene, kg/t phenol |
|---|---|---:|
| 1. Stoichiometric minimum | | 1,277 |
| 2. Only 92.6% of the reacted cumene becomes CHP; the rest becomes DMBA, ACP and DCP | ÷ 0.9256 | 1,380 |
| 3. Phenol lost in cleavage, less a little gained from DCP | ÷ 0.9918 | 1,391 |
| **Gross use, before any AMS is returned** | | **1,391** |
| 4. AMS returned as cumene, 63.4 kg × 120.19 / 118.18 | − 64.5 | |
| **Net use per tonne of contained phenol** | | **1,327** |
| 5. Per tonne of product at the minimum assay of 99.6% | × 0.996 | 1,321 |

- **Overall, 91.8% of the reacted cumene becomes phenol** (mol/mol).
- **Gross and net must not be mixed.** A plant that sells its AMS needs the gross figure. Full hydrogenation of the AMS is **ASSUMED**.
- **The patent states 1,318 kg/t,** 9 kg below our net value. We did not find the reason, so this stays **OPEN**. The EU range is 1,310–1,380 kg/t [1, p. 408].
- **Tar cracking is left out.** With it, the patent states 1,313 kg/t for Example 1 [2, 12:15–18].

### Balance

| In | kg | Out | kg |
|---|---:|---|---:|
| Fresh cumene | 1,326.7 | **Phenol** | **1,000.0** |
| Oxygen reacted | 359.1 | **Acetone** | **623.1** |
| Hydrogen for AMS | 1.1 | Tar, with acetophenone | 44.0 |
| | | Water of reaction | 12.7 |
| | | Methanol | 4.2 |
| | | **Open residual** | **2.9** |
| **Total** | **1,686.9** | **Total** | **1,686.9** |

- **Taken from the patent:** phenol, acetone, AMS, tar and the feed to cleavage. **Calculated by us:** cumene, oxygen, hydrogen, water and methanol.
- **The residual is not forced to zero.** Hydroxyacetone and mesityl oxide, 1,500 and 300 ppm in the cleavage product [2, 11:42–52], are two candidates.
- **Not in the table:** excess air, acid, caustic, wash water, vents, and losses in distillation.
- **Acetone exceeds 617 kg/t** because more phenol than acetone is lost. It is 99.9% of the maximum from the peroxides. The patent figure is for the
  cleavage product; expect less after distillation.

### Checks

| Check | Result |
|---|---|
| AMS yield from DMBA and DCP | 75.9% *calculated*; the patent says 76% |
| Tar from the losses: AMS 20 + ACP 16 + phenol 10 | 46 kg/t *calculated*; the patent says 44 |
| Spent air at 5 vol% oxygen | 1,242 Nm³/t *calculated*, dry; the EU range is 1,000–1,500 [1, p. 402] |

The tar check suggests that **the tar figure includes the acetophenone**.

**Other examples in the patent** [2, 12:20 to 16:60]:

| | Example 1 | Example 2 | Example 3 | Example 4 |
|---|---:|---:|---:|---:|
| CHP to cleavage, wt% | 81.9 | 65.7 | 67.5 | 73.9 |
| Second-stage temperature, °C | 90–100 | 168 | 160 | 151 |
| AMS yield, % | 76 | 90.6 | 90.3 | 88.6 |
| Tar, kg/t | 44 | 24.4 | 25.4 | 28.1 |
| Net cumene, stated, kg/t | 1,318 | 1,300 | 1,301 | 1,303 |
| Net cumene, *calculated*, kg/t | 1,327 | 1,302 | 1,303 | 1,306 |
| Open residual, kg/t | 2.9 | −0.1 | −0.2 | −0.2 |

**Two cautions:**

- Examples 2 to 4 close almost perfectly. Measured plant data rarely do, so **these figures may be partly calculated by the authors**.
- In Example 1 the oxidation product carries 54.9 t/h of CHP but the concentrate only 41.5 t/h. The stated loss does not explain this.
  We use only the concentrate and the oxidation product's composition, not its flow.

### Flows at 200 kt/a

| Stream | Per tonne of phenol | Per year |
|---|---:|---:|
| Fresh cumene | 1,327 kg | 265 kt |
| Acetone | 623 kg | 125 kt |
| Tar | 44 kg | 8.8 kt |
| Hydrogen, reacted | 1.1 kg | 0.22 kt |
| Oxidation product at 26.7% CHP | 6.1 t | |
| Cumene evaporated in concentration | 4.1 t | |

The last two rows are *calculated* and neglect CHP lost in concentration. **The cumene loop is about three times the fresh feed.** It drives much of the steam use.

## Energy

| Source | Steam, t/t phenol | Electricity, kWh/t |
|---|---:|---:|
| EU document, first data set [1, Table 8.5] | 1.9 at 18 bar plus 0.4–0.9 at 5 bar | 190 |
| EU document, second data set [1, Table 8.5] | 6.32 | 326 |
| Patent, Example 1: concentration 1.12, cleavage 0.07, acetone and AMS separation 2.9 [2, 12:10–14] | 4.1, **without phenol purification** | Not given |

- `acetone-1` uses the first data set, the lowest of the three. It rejects the second as a less integrated plant (its decision D-011).
- **The patent case speaks against the low figure:** it needs 4.1 t/t before the phenol is purified. It describes older practice, so it does not
  settle the question. The right figure for a modern plant stays **OPEN**.
- **Reaction heat and heat recovery: OPEN.** Both reactions release heat. `acetone-1` states that its
  cooling duty for the oxidisers is probably about 30% too low.

## What to change in acetone-1

| Item | `acetone-1` now | Evidence here | Action |
|---|---|---|---|
| Cumene, kg/t phenol | 1,329, from **ASSUMED** selectivities | 1,327 *calculated*; 1,318 stated | Cite Example 1 as the basis |
| Tar, kg/t | 47 | 44 | The same |
| Acetone, kg/t | 627 | 623 before distillation | Add the missing acetone losses |
| CHP selectivity | 94% | 92.6% after concentration | Adopt, and recalculate the by-product split |
| Sulfuric acid | 102 kg/h | 11–17 kg/h *calculated* from 200–300 ppm [2, 11:2–4], counted on concentrate plus added acetone | Check; acid, caustic and salt may be several times too high |
| Cleavage | One lumped reactor | Two stages at different temperatures | Split it |
| Thermal oxidiser on the spent air | Not modelled (its open item I-04) | Best available technique [9, BAT 57] | Add it |
| Phenol recovery from wastewater | Not modelled | Best available technique [9, BAT 59] | Add it |
| Phenol purity | About 100% | At least 99.6% | Add a purification step with sourced impurities |

## Library links

| Entry | Relation | Interface |
|---|---|---|
| [`cumene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cumene-1/DESIGN.md) | **Feed** | 99.97 wt% cumene, 272 kt/a. Covers the 265 kt/a needed here. Already linked |
| `acetone-1` | **The phenol plant itself** | Phenol 25.0 t/h, acetone 15.7 t/h. One dataset, shared between the two by mass |
| [`cyclohexanone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cyclohexanone-1/DESIGN.md) | Direct consumer | 86.5 kt/a of molten phenol, taken as pure |
| [`bisphenol-a-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/bisphenol-a-1/DESIGN.md) | Direct consumer of both products | 60.3 kt/a of phenol and 18.5 kt/a of acetone |
| `polycarbonate-1` | Direct consumer | 1.6 kt/a, as chain terminator |
| `salicylic-acid-1` | Direct consumer | 0.7 kt/a |
| `4-hydroxybenzoic-acid-1` | Future consumer | A design brief that names `acetone-1` as its phenol supplier. No dataset yet |
| [`caprolactam-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/caprolactam-1/DESIGN.md) | **Indirect** | Takes cyclohexanone from `cyclohexanone-1`, not phenol |
| [`ortho-phenylphenol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ortho-phenylphenol-1/DESIGN.md) | **Indirect** | Also starts from cyclohexanone |
| `hydroquinone-1` | **Does not exist** | [Brief #1036](1036-hydroquinone.md) selects diisopropylbenzene as feed. Phenol is only its second case |
| `4-aminophenol-1` | **Not a consumer** | Starts from nitrobenzene, although the issue thread lists it |

**The four direct consumers with a dataset need 149 kt/a, or 75% of the output** (*calculated* from their datasets). One 200 kt/a plant is enough for the library.

**Allocation matters for all of them.** `acetone-1` splits its burdens by mass, about 61% to phenol and 39% to acetone. A second phenol entry
would need the same split and would risk counting the plant twice.

## Emissions and hazards

**Hazards are not assessed.** These points must go into a hazard study.

- **CHP can decompose in a runaway.** Vacuum concentration keeps it cool for this reason [1, p. 410]. Loss of cooling and long hold-up need study.
- **Unreacted CHP** must not reach the hot second stage in quantity. The first two steps of one patent bring it to 0.4% or less [8, claim 1].
- **Oxygen in the spent air** has to stay low and is monitored [1, p. 398].
- **Spent air:** the emission levels tied to best available techniques are 5–30 mg/Nm³ of total volatile
  organics and below 1 mg/Nm³ of benzene [9, Table 7.1].
- **Fugitive organics:** 0.02–0.06 kg/t [1, p. 404].
- **Wastewater** from neutralisation holds 1–2% phenol before recovery [1, p. 407]. Peroxides must be destroyed first [9, BAT 58].

## Open points

1. **Phenol purification:** columns, polishing step, impurity limits, steam.
2. **Steam and electricity** of one named plant with known output.
3. **The 9 kg/t gap** between stated and calculated cumene in Example 1.
4. **Measured plant yields.** The patent figures may be partly calculated.
5. **Tar composition and heating value,** and how much acetophenone can be recovered.
6. **Acid and caustic use.** The 200–300 ppm needs a second source.
7. **Wastewater volume** per tonne. The EU figure of 1–4 t/t is total water use, including cooling water make-up [1, p. 410].
8. **Reaction heats** in the liquid phase.
9. **Present capacity** at Frankford.

## Next step and priority

**Next bounded deliverable: a sourced inventory for `acetone-1`,** not a new block diagram. It covers the table
[above](#what-to-change-in-acetone-1): yields from Example 1, two cleavage stages, the acid check, the thermal oxidiser and phenol recovery. The dataset is then rebuilt and the
effect on the four consumers reported.

**Priority: keep P3 and close #1142 against `acetone-1`** once a maintainer agrees. The product is covered and linked, and the main yields hardly move.
The gain is better evidence. Point 1 deserves a higher priority only if bisphenol A quality is to be modelled.

## Calculation

```python
# uv run --no-project --with chemicals==1.5.2 python phenol.py
from chemicals.elements import molecular_weight, simple_formula_parser
M = {k: molecular_weight(simple_formula_parser(f)) for k, f in dict(
    cumene="C9H12", CHP="C9H12O2", DMPC="C9H12O", ACP="C8H8O", DCP="C18H22O2", phenol="C6H6O",
    acetone="C3H6O", AMS="C9H10", water="H2O", O2="O2", H2="H2", methanol="CH4O").items()}
print("stoichiometry, kg/t phenol: cumene", 1e3 * M["cumene"] / M["phenol"], "acetone", 1e3 * M["acetone"] / M["phenol"])
#     CHP, DMPC, ACP, DCP fed to cleavage; phenol, acetone, AMS made, kg/h; tar, stated cumene use, kg/t phenol
EX = {1: (41531.4, 2376.2, 404.4, 151.7, 25470.4, 15869.4, 1616, 44, 1318),
      2: (41378.4, 2217.6, 371.7, 132.3, 25573.6, 15817.5, 1794, 24.4, 1300),
      3: (41368.6, 2262.5, 380.1, 134.9, 25564.5, 15812.2, 1825, 25.4, 1301),
      4: (41359.1, 2287.8, 391.6, 145.3, 25548.26, 15805.8, 1814, 28.1, 1303)}
for n, (chp, dmpc, acp, dcp, ph, ac, ams, tar, stated) in EX.items():
    a, b, c, d = chp / M["CHP"], dmpc / M["DMPC"], acp / M["ACP"], dcp / M["DCP"]     # kmol/h
    k, cu = 1e3 / ph, a + b + c + 2 * d                                              # per t phenol; cumene reacted
    gross, back = cu * M["cumene"] * k, ams / M["AMS"] * M["cumene"] * k
    o2 = (a + b / 2 + c + 1.5 * d) * M["O2"] * k
    h2, meoh = ams / M["AMS"] * M["H2"] * k, c * M["methanol"] * k
    water = (b + d) * M["water"] * k                      # DMPC to AMS or heavies; DCP formation
    print(f"\nExample {n}: selectivity to CHP {a / cu:.4f}, phenol per cumene {ph / M['phenol'] / cu:.4f}")
    print(" share of the maximum: phenol", ph / (a + d) / M["phenol"], "acetone", ac / (a + d) / M["acetone"],
          "AMS", ams / (b + d) / M["AMS"])
    print(" cumene gross", gross, "from AMS", back, "net", gross - back, "stated", stated)
    into, out = gross - back + o2 + h2, 1e3 + ac * k + tar + meoh + water
    print(" O2", o2, "H2", h2, "in", into, "| acetone", ac * k, "AMS", ams * k, "tar", tar, "methanol", meoh, "water", water,
          "residual", into - out)
    print(" not recovered: AMS", (b + d) * M["AMS"] * k - ams * k, "ACP", acp * k, "phenol", (a + d) * M["phenol"] * k - 1e3,
          "acetone", (a + d) * M["acetone"] * k - ac * k)
    if n == 1:
        print(" product at 99.6 %: cumene", .996 * (gross - back), "acetone", .996 * ac * k)
        print(" kt/a at 200 kt/a: cumene", .2 * (gross - back), "acetone", .2 * ac * k, "tar", .2 * tar, "O2", .2 * o2, "H2", .2 * h2)
        ox = chp / .267 * k / 1e3
        print(" t/t: oxidate at 26.7 % CHP", ox, "cumene evaporated", ox * .71536 - 6218.4 * k / 1e3)
        print(" spent air at 5 % O2, Nm3/t:", o2 / M["O2"] / (.21 / .79 - .05 / .95) / .95 * 22.414)
        print(" H2SO4 at 200, 300 ppm of concentrate + acetone, kg/h:", *[(50502 + 6025) * p / 1e6 for p in (200, 300)])
use = {"cyclohexanone-1": 10808.9, "bisphenol-a-1": 7541.95, "polycarbonate-1": 204.345, "salicylic-acid-1": 89.7978}
print("\nlibrary demand, kg/h", sum(use.values()), "share", sum(use.values()) / 25002.7, {k: v * 8 / 1e3 for k, v in use.items()})
print("acetone-1, kg/t phenol: cumene", 33236.8 / 25.0027, "tar", 1165.78 / 25.0027, "acetone", .997 * 15717.4 / 25.0027, "H2", 23.968 / 25.0027,
      "acid", 102 / 25.0027)
```

Consumer demands and `acetone-1` flows are the hourly amounts in the `lca/dataset.yaml` and `lca/inventory.csv` files of those entries.

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US patent text is usually free of copyright
unless it carries a notice; none was seen. Patent expiry and freedom to operate were not checked. **†** marks sources for which no open licence was found:
only single facts are cited from them. One enters the arithmetic: the 99.6% assay in step 5.

| No. | Source | Used for | Reuse terms |
|---:|---|---|---|
| 1 | European Commission, JRC, [*Best Available Techniques Reference Document for the Production of Large Volume Organic Chemicals*](https://eippcb.jrc.ec.europa.eu/sites/default/files/inline-files/JRC109279LvocBref.pdf), EUR 28882 EN, 2017. Chapter 8, printed pp. 395–411. The JRC site was down, so the [Internet Archive copy](https://web.archive.org/web/2023/https://eippcb.jrc.ec.europa.eu/sites/default/files/inline-files/JRC109279LvocBref.pdf) was read | Routes, plants, conditions, ranges, energy | Reuse with source, Commission Decision 2011/833/EU |
| 2 | Illa International and Phenolchemie, [US 6,225,513 B1](https://patents.google.com/patent/US6225513B1/en), *Process for the production of phenol and acetone from cumene*, 2001. Examples 1 to 4 checked on the page images | Mass balance, steam, acid | US patent text |
| 3 | AdvanSix, [*Phenol – High Purity Grade*](https://www.advansix.com/wp-content/uploads/2025/05/Phenol.pdf), data sheet, PDF p. 2, "Product specifications" | Product grade | † Company data sheet |
| 4 | US EPA, [*Locating and Estimating Air Emissions from Sources of Benzene*](https://www.epa.gov/sites/default/files/2020-11/documents/benzene_pt1.pdf), EPA-454/R-98-011, 1998. Section 5.4, Table 5-6, printed pp. 5-37 and 5-38; data of November 1993 | US plants in 1993 | US Government work, public domain |
| 5 | INEOS Phenol, [*Sites*](https://www.ineos.com/businesses/ineos-phenol/sites) | Plant capacities | † Company page |
| 6 | INEOS, [*Restart of INEOS Phenol plant in Antwerp in 2027 postponed*](https://www.ineos.com/news/shared-news/restart-of-ineos-phenol-plant-in-antwerp-in-2027-postponed/), 17 June 2026 | Plant status | † Press release |
| 7 | AdvanSix, [annual report for 2025](https://investors.advansix.com/~/media/Files/A/AdvanSix-IR/Annual%20Reports/asix-2025-annual-report.pdf), business section of the Form 10-K | Frankford products | † Company report |
| 8 | Allied Corporation, [US 4,358,618 A](https://patents.google.com/patent/US4358618A/en), *Decomposition of cumene oxidation product*, 1982. Tables I and II, claim 1 | Two-stage cleavage | US patent text |
| 9 | [Commission Implementing Decision (EU) 2017/2117](https://eur-lex.europa.eu/eli/dec_impl/2017/2117/oj/eng), annex, section 7, "BAT conclusions for phenol production" | EU best available techniques | EUR-Lex; reuse with source, Decision 2011/833/EU |
| 10 | City of Philadelphia, Air Management Services, [RACT Plan Approval IP16-000276](https://www.epa.gov/system/files/documents/2021-12/advansix-resins-_-chemicals-llc-_-frankford-plant.pdf), AdvanSix Frankford Plant, 5 March 2020 | Tar as boiler fuel | † City permit, published by EPA |
| 11 | Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, C. Bell and contributors | Molar masses | MIT |
| 12 | US EPA, [*2024 Chemical Data Reporting, public database*](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), CSV files named in the text, rows for CAS 108-95-2. 1 lb = 0.45359237 kg | US volumes and one plant's output | US Government work, public domain |

**Set aside, no values used.** The ELCD, ProBas and Carbon Minds listings named in the issue are leads, not data, and were not opened. The Ullmann article
was not opened; the issue thread carries a summary, and no number here comes from it.
