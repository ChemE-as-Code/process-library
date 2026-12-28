# Rosin derivatives · defined brief for #1676

**Recommendation: take the pentaerythritol ester of tall-oil rosin as the reference case, made
batchwise in the melt at 275 °C and finished in a short-path evaporator.** An open patent gives an
industrial-size batch of exactly this product, and the library already makes the polyol. All other
rosin derivatives stay variants. Next: a block flow diagram with a stream table. This P3 proposal
([#1676](https://github.com/ChemE-as-Code/process-library/issues/1676), parents #306 and #174)
reserves no process ID and claims no maturity, review or design approval.

Numbers marked [n] come from the source register at the end. ASSUMED marks our own choices, OPEN
marks what no source read here gives. "Calculated" values come from the script below.

## Which derivative first

| | Pentaerythritol ester | Glycerol ester |
|---|---|---|
| Open data at industrial size | 9.5 t rosin batch with evaporator rate and yield [1] | none found; laboratory only |
| Softening point after evaporation | 100 °C (industrial), 107 °C (laboratory) [1] | 89 °C (laboratory) [1] |
| Polyol loss with the reaction water | not reported in the sources read | up to 7.4 % of the charge, stripped with the water [6] |
| Reactor condenser | plain in the example [1] | held near 120 °C to return glycerol [1] |
| Open kinetics | stepwise ester model with decarboxylation, 260–290 °C [5] | thermal and catalysed models, 260–280 °C [6] |
| Library polyol | `pentaerythritol-1` | `glycerol-1` |
| **Decision** | **reference case** | first variant, same equipment |

The other derivatives, and why they are not the reference:

- **Maleic and fumaric adducts:** a Diels-Alder step that "reinforces" the rosin before
  esterification [1]; it adds a second reagent and changes the acid balance, so it builds on the ester case.
- **Hydrogenated rosin:** needs hydrogen, pressure and a solid catalyst to recover. The product can
  then feed the same ester step [3].
- **Disproportionated rosin:** a pretreatment over palladium, iodine or sulfur compounds [7]; it can
  also feed the same ester step [3]. Some disproportionation happens anyway above 250 °C [7].
- **Polymerised (dimerised) rosin:** acid-catalysed, with catalyst removal; no open balance was read.
- **Rosin soaps and metal rosinates:** neutralisation, with no high-temperature reactor or stripping.
  Large in volume according to the issue, but a different and simpler plant.
- **Rosin-modified phenolic resins:** need phenol and formaldehyde chemistry; settle the boundary with #1143 first.
- **Rosin alcohols and amines:** minor products by hydrogenation or through the nitrile, according to the issue.

## Process and boundary

**Inside:** rosin melting, polyol dosing, esterification, water removal, short-path evaporation,
flaking or drumming, vent treatment.

**Outside:** harvesting, tapping, tall-oil distillation and rosin refining belong to
[#1229](https://github.com/ChemE-as-Code/process-library/issues/1229). Rosin enters as a purchased,
refined feed. Adhesive and ink formulation is downstream.

1. **Melt** the rosin under nitrogen.
2. **Dose** catalyst, then solid pentaerythritol in steps, keeping the melt above 195 °C [1].
3. **Esterify** at 275 °C with a nitrogen purge until the acid number falls by less than 3 units per hour [1].
4. **Strip** neutrals, fatty acids and unreacted rosin in a short-path evaporator at about 1 mbar [1].
5. **Solidify** and pack.

| Output | Where it goes |
|---|---|
| Finished resin | product |
| Reaction water | condensed with entrained organics, to wastewater treatment; organic load OPEN |
| Off-gas | nitrogen, CO2 from decarboxylation, odorous light ends; to thermal oxidation (ASSUMED) |
| Evaporator distillate | rosin acids, fatty acids and neutrals; fuel or rosin by-product, OPEN. No recycle, because neutrals would build up (ASSUMED) |
| Spent catalyst | **none as a separate stream**: the catalyst is soluble and its residue is ASSUMED to stay in the resin |

**Colour.** There is no separate bleaching unit. Colour is held by the rosin grade, by excluding air
and by the additive. Phosphinic acid with a phenol sulfide gives a lighter ester than the starting
rosin in one patent [2]. The evaporator removes odour, not colour: it left the laboratory glycerol
ester slightly darker [1].

**Main alternative: steam stripping in the reactor.** It needs no evaporator and avoids the large
distillate loss, but takes longer. Industrial batches typically run 20–30 h including stripping [1].
A plant-scale phosphinic acid batch (100 parts rosin, 12.2 parts pentaerythritol) took 17.5 h at up to
280 °C and reached acid number 8.9 and 96 °C [3]. Compare both at the same product specification.

## Proposed basis

| Item | Value | Status |
|---|---|---|
| Basis | 1 t packed ester | choice |
| Product | softening point 100 °C, acid number 5.5 mg KOH/g | [1], Example 3 |
| Rosin | tall-oil rosin, softening point 65 °C | [1], Example 3 |
| Rosin acid number | 175 mg KOH/g | **ASSUMED**; Example 3 gives none, Examples 1 and 2 used 172.0 and 177.5 [1] |
| Rosin model | 94.3 % abietic acid equivalent (C20H30O2), 5.7 % inert neutrals | **ASSUMED**, calculated from the acid number |
| Pentaerythritol | 1,050 kg per 9,500 kg rosin | [1]; OH/COOH = 1.04, calculated |
| Catalyst | Irganox B551, 35 kg per batch, 0.37 % of the rosin | [1] |
| Reaction | 275 °C, near atmospheric pressure (ASSUMED) | [1] |
| Time | 13 h from charging to emptying | [1] |
| Acid number at reactor outlet | 23.9 mg KOH/g | [1] |
| Evaporator | 2,200 kg/h, 240 °C jacket, about 1 mbar, 85.8 % to product | [1] |
| Nitrogen rate, steam, power, cooling | OPEN | not reported |
| Location | Nordic site near tall-oil distillation | ASSUMED |
| Scale | one reactor, one batch a day, 330 days: about 2.9 kt/a | ASSUMED cycle, calculated |

## Screening balance

Main reaction, with abietic acid standing for all resin acids (ASSUMED):

C5H12O4 + 4 C20H30O2 → C85H124O8 + 4 H2O

At full conversion this releases 4 × 18.015 / 1,273.9 = **56.6 kg water per tonne of pure
tetraester**. The real batch differs because conversion is incomplete and distillate is removed:

Acid groups in kmol are kg × (mg KOH/g) / (56.106 g/mol × 1,000 mol/kmol):

- acid groups charged: 9,500 × 175 / (56.106 × 1,000) = 29.63 kmol
- acid groups left in the crude ester: 10,129 × 23.9 / (56.106 × 1,000) = 4.31 kmol
- esterified: 29.63 − 4.31 = 25.32 kmol, or 85.4 %, releasing 25.32 × 18.015 = 456 kg water

| Per tonne of packed ester, calculated | In, kg | Out, kg |
|---|---:|---:|
| Refined rosin | 1,093.1 | |
| Pentaerythritol | 120.8 | |
| Catalyst | 4.0 | |
| Packed ester | | 1,000.0 |
| Reaction water | | 52.5 |
| Evaporator distillate | | 165.5 |
| **Total** | **1,218.0** | **1,218.0** |

The sum closes by construction: crude ester is the charge less water. With a rosin acid number of 160
to 180, water ranges from 47 to 54 kg/t and OH/COOH from 1.14 to 1.01. CO2, nitrogen, light ends in the
vent and handling losses are left out.

### Two checks on the source data

**The acid balance does not close.** Product at 5.5 and distillate at 102 mg KOH/g account for only 80 %
of the acid entering the evaporator at 23.9. The two laboratory examples in the same patent close to
81 % and 88 %. Further reaction in the hot film, acid lost to the vacuum system, or analysis error could
explain this; the patent does not say. Treat the distillate flow as sourced and its composition as
uncertain.

**The kinetics are usable for screening.** We integrated the published uncatalysed model [5] for its
five four-hour runs. It gives rosin conversions within 5.1 percentage points of the reported ones (largest gap: 71.6
against 76.7 % at 270 °C). For our charge at 275 °C it reaches acid number 23.9 after 3.7 h. The
industrial batch took 13 h, but that includes charging, heating and cooling. The model also assumes
that water leaves instantly. The same run gives 0.027 mol CO2 per mol rosin acid, about
4 kg/t. The 0.03–0.05 mol/mol quoted in [5] for glycerol at 285–290 °C is of the same order.

Catalyst claims conflict. One patent needs 43 h without catalyst and 9.5 h with calcium formate for acid
number 15 [2]. Another reports 24 h both with calcium hydroxide and without catalyst, ending at acid
numbers 5 and 10 [3]. Do not transfer a rate factor to the industrial case.

<details markdown="1">
<summary>Script for the calculated values (Python, standard library)</summary>

```python
import math
KOH, W, PE, AB, GLY = 56.106, 18.015, 136.15, 302.46, 92.094
print("ideal water kg/t", 4 * W / (4 * AB + PE - 4 * W) * 1000)

def batch(rosin, polyol, cat, an, an_crude, y, an_prod, an_dist, m=PE, f=4):
    cooh = rosin * an / KOH                       # mol if kg
    crude = (rosin + polyol + cat - W * cooh / 1000) / (1 - W * an_crude / KOH / 1000)
    est = cooh - crude * an_crude / KOH
    prod, water = crude * y, est * W / 1000
    print(an, "abietic share", an * AB / KOH / 1000, "OH/COOH", polyol / m * 1000 * f / cooh,
          "conversion", est / cooh, "crude", crude, "product", prod, "acid closure",
          (y * an_prod + (1 - y) * an_dist) / an_crude,
          "per t", [round(x / prod * 1000, 1) for x in (rosin, polyol, cat, water, crude - prod)])

for an in (160, 175, 180):
    batch(9500, 1050, 35, an, 23.9, .858, 5.5, 102)                 # [1] Example 3
batch(200, 24, 1.2, 177.5, 18.4, .885, 2.0, 126)                    # [1] Example 2
batch(200, 18, .8, 172, 20.9, .85, .8, 108.3, GLY, 3)               # [1] Example 1

def kinetics(T, ratio, an=190, hours=4, target=0):                  # model and constants of [5]
    A = [5.16e18, 7.07e4, 1.82e8, 4.41e9, 5.49e10]
    E = [233.0, 65.81, 107.97, 119.88, 129.13]
    k = [a * math.exp(-e * 1000 / 8.314 / (T + 273.15)) for a, e in zip(A, E)]
    c = an / KOH
    s = 1 / (1 + c * ratio / 4 * PE / 1000)
    y = [c * ratio / 4 * s, c * s, 0, 0, 0, 0, 0]                   # PE, acid, E1..E4, CO2
    c0, t, dt = y[1], 0, .25
    def f(y):
        r = [k[0] * y[1], k[1] * y[1] * y[0]] + [k[i] * y[1] * y[i] for i in (2, 3, 4)]
        return [-r[1], -sum(r), r[1] - r[2], r[2] - r[3], r[3] - r[4], r[4], r[0]]
    while t < hours * 60 and y[1] * KOH > target:
        a = f(y)
        b = f([u + dt / 2 * v for u, v in zip(y, a)])
        d = f([u + dt / 2 * v for u, v in zip(y, b)])
        e = f([u + dt * v for u, v in zip(y, d)])
        y = [u + dt / 6 * (p + 2 * q + 2 * r + z) for u, p, q, r, z in zip(y, a, b, d, e)]
        t += dt
    print(T, ratio, "conversion", 1 - y[1] / c0, "CO2 mol/mol", y[6] / c0, "h", t / 60)

for T, ratio in ((260, .8), (270, .8), (270, 1.2), (280, .8), (290, .8)):
    kinetics(T, ratio)
kinetics(275, 1.041, 175, 60, 23.9)
```

</details>

## Overlap and library links

`coverage.yaml` and `chemicals/chemicals.yaml` have no entry for rosin or a rosin derivative, and no
process folder makes one. This check covers the repository only; the live issue list was not searched.

- [`pentaerythritol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pentaerythritol-1)
  can supply the polyol: the scale above needs about 0.35 kt/a, or 1.73 % of its 20 kt/a. Its grade has 3.6 wt% dipentaerythritol. The technical
  grade in [4] had about 12 %, which raises the share of heavier esters, so the effect on softening
  point is OPEN. The balance above treats the polyol as pure pentaerythritol.
- [`glycerol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/glycerol-1) feeds the glycerol variant.
- [`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1)
  and [`fumaric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fumaric-acid-1)
  feed the adduct variants, not the reference case.
- [Hydrocarbon resins, #1523](1523-hydrocarbon-resins.md) compete in the same tackifier market but share
  no feed or reaction.
- [Dimer fatty acids, #1579](../processes/1579-dimer-fatty-acids.md) uses the fatty acid cut of tall oil;
  this brief uses the rosin cut. Tall-oil recovery is #810.
- Alkyd resins (#742) share the polyol and melt esterification, but use fatty acids and a dibasic acid.
- Refined rosin and the catalyst have no library supply yet.

## Hazards to carry forward

These are our screening points, not a hazard study. The melt runs far above the boiling point of water,
so wet polyol or a leaking coil can cause violent foaming. Hot organics under vacuum can ignite if air
leaks in. Tall-oil rosin carries about 1,000 ppm sulfur [1], so the vent will smell and may need sulfur
control. Flaking and handling solid rosin or pentaerythritol creates combustible dust. Check
the current classification of rosin as a skin sensitiser. Acid melts at 275 °C need a corrosion review
before a reactor material is chosen.

## Open questions

1. Is a 100 °C, acid number 5.5 tackifier the grade reviewers want, or a conventional steam-stripped one?
2. What does the evaporator distillate contain, and does it have a buyer? It is 14 % of the crude ester
   and decides the rosin yield.
3. What rosin acid number and neutrals content will #1229 deliver?
4. Which catalyst has open supply and food-contact data? Ester uses near food need this.
5. What are the heat of esterification, melt viscosity, heat capacity and vapour pressures? None were
   found here, so heating, vacuum and evaporator duties are OPEN.
6. How should the model represent the ester? Proposal: abietic acid, mono- to tetraester and an inert
   neutrals lump, with measured acid number as the check.

**Next deliverable after review:** a batch block flow diagram and stream table for the reference case,
with the steam-stripped route beside it. No balanced PFD or 3D release follows from this brief.

## Source register

Read on 2026-12-28. Facts are restated in our own words and calculations; no text, tables or figures are
copied. Patent examples are the applicant's own reports, not audited plant data. Patents were read as page
scans.

1. [US 5,969,092 A](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5969092), low-odour
   tall oil rosin ester. **Main source.** Prior art, sulfur, typical times and ratios: col. 1 l. 9–50.
   Adducts and dimerisation: col. 2 l. 58–62. Example 1 (glycerol): col. 4 l. 13–43. Example 2
   (pentaerythritol): col. 4 l. 45–64. Example 3 (industrial batch): col. 5 l. 1–27.
2. [US 4,650,607 A](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4650607), phosphinic
   acid with phenol sulfide. Colour: col. 3 l. 64 to col. 4 l. 2. Examples 1 and 2: col. 4 l. 29–51.
   Examples 6 and 7: col. 5 l. 23–44.
3. [US 4,548,746 A](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4548746), phosphinic
   acid catalyst. Examples 4 and 5: col. 4 l. 41–59. Example 6 (plant scale): col. 4 l. 60–68.
   Examples 7–9 (hydrogenated and disproportionated rosin): col. 5 l. 1–24.
4. [US 4,758,379 A](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4758379), esters with
   excess rosin. Col. 3–4, Tables 1 and 2 with the footnote on technical pentaerythritol.
5. Hardhianti, Rochmadi, Azis (2022), *Processes* 10, 39,
   [doi:10.3390/pr10010039](https://doi.org/10.3390/pr10010039), CC BY 4.0. Sections 2.2–3.3 and Tables 1
   and 2 read. The CO2 figure for glycerol is quoted there from Hind et al. (1970), which was not read.
6. Montalvo et al. (2025), *Processes* 13, 1096,
   [doi:10.3390/pr13041096](https://doi.org/10.3390/pr13041096), CC BY 4.0. Sections 1–3.1.2 and Table 5
   read; the fitted parameters were not used.
7. Rosin disproportionation kinetics (2024), *Catalysts* 14, 235,
   [doi:10.3390/catal14040235](https://doi.org/10.3390/catal14040235). Abstract, introduction and
   part of the results read.
8. [Ullmann's, Resins, Natural](https://doi.org/10.1002/14356007.a23_073). **Not read** in this run; route
   pointers come from the issue text. No numbers taken.
