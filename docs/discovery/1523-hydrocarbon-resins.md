# Hydrocarbon resins · defined brief for #1523

**Recommendation: take the C9 aromatic resin first, made from the C9+ cut of naphtha-cracker
pyrolysis gasoline with a boron trifluoride-phenol initiator.** It is the only family with both a
possible feed stream in the library and an open example that gives a full feed analysis, a resin
yield and a softening point. Hydrogenated water-white grades are a separate second step. Next: a
block flow diagram with a stream table. This P3 proposal (parents #306 and #174) reserves no
process ID and claims no maturity, review or design approval.

Numbers marked [n] come from the source register at the end. ASSUMED marks our own choices.
"Calculated" values come from the script below.

## Which resin family first

| | C5 aliphatic | C9 aromatic | Dicyclopentadiene (DCPD) |
|---|---|---|---|
| Reactive feed | piperylene and C5 olefins | vinyltoluenes, indene, styrenes | DCPD, often with a comonomer |
| Pretreatment | heat soak to dimerise cyclopentadiene, then distil [4] | distil to the wanted boiling range | recover a DCPD concentrate |
| Polymerisation | AlCl3, 0.5–2 wt%, −10 to 35 °C [4] | BF3-phenol complex, 0.5 wt%, 35 °C, 2 h [1] | thermal, about 260 °C, 16 h, no initiator [5] |
| Resin yield on feed | 62–70 wt% [4] | 38 wt% [1] | 66 wt%, with a terpene comonomer [5] |
| Softening point | 77–84 °C [4] | 134 °C [1] | 102–185 °C, set by the comonomer share [5] |
| Initiator waste | aluminium and chloride | fluoride, boron and phenol | none |
| Feed in the library | none: C5 dienes lumped or hydrogenated | C9+ cut exists, but its analysis is too coarse | 12.5 wt% of the C9+ cut, not a concentrate |
| Depends on | [#1057](https://github.com/ChemE-as-Code/process-library/issues/1057), [#1321](https://github.com/ChemE-as-Code/process-library/issues/1321) | a finer C9+ analysis | #1321 |
| **Decision** | later variant | **first reference case** | second candidate |

The yields are not a ranking, because the feeds hold different shares of reactive monomer. DCPD has
the cleaner water balance and leads naturally to hydrogenated grades. It should move to first
place if #1321 delivers a DCPD concentrate before the C9+ cut is analysed.

**Why BF3-phenol and not AlCl3?** Only because of the evidence. The AlCl3 example read for a C9
feed gives conditions and softening point but no yield, and blends in cyclopentadiene oligomers
[6]. The same patent puts a purely aromatic feed with AlCl3 at a softening point of about
125–130 °C. AlCl3 avoids fluoride and stays the main alternative.

## Library feeds: can they make resin?

| Stream | What is recorded | Usable? |
|---|---|---|
| [`ethylene-naphtha-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-naphtha-1), raw pyrolysis gasoline S608, 58.9 t/h | five lumps up to C8; isoprene stands for all C5 non-aromatics, 25.5 wt% | No. No C9 fraction, styrene, piperylene or cyclopentadiene |
| [`pygas-hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pygas-hydrotreating-1), C9+ cut S5, 12.6 t/h | 67.9 wt% trimethylbenzene, 19.5 % naphthalene, 12.5 % DCPD, under 0.1 % styrene | Right stream, analysis not detailed enough |
| `pygas-hydrotreating-1`, C5 cut, 22.7 t/h | mostly isopentane and n-pentane | No. Already hydrogenated, so not reactive |
| [`btx-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/btx-1), C9+ aromatics, 28.0 t/h | trimethylbenzene lump from reformate | No. Recorded without any polymerisable monomer |

Weight percentages are converted from the recorded mole fractions.

In the C9+ cut, trimethylbenzene stands for *all* C9 aromatics (its DESIGN.md D-003). Vinyltoluenes
and indene are therefore hidden, not shown to be absent. Three things are missing:

- an analysis by component: vinyltoluenes, indene, methylindenes, methylstyrenes, DCPD;
- the losses to thermal polymerisation and DCPD cracking in the 467 K column bottoms, which
  `pygas-hydrotreating-1` does not model;
- sulfur, nitrogen compounds, water and diolefins, which affect the initiator dose and colour.

Until then, the brief uses the feed of the patent example, not the library stream.

## Overlap with the library

- **[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml):** no
  entry for hydrocarbon resins. The entry `hydrotreated-pyrolysis-gasoline` covers the upstream unit.
- **[LCI estimate](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml)
  `hydrocarbon-resin-c9-cationic-polymerisation`:** a screening entry with an ASSUMED yield of 45 %,
  1.5 kWh/kg of steam heat and 0.15 kWh/kg of electricity. It takes its feed from the `btx-1`
  reformate C9, which stands in for the burden but could not polymerise as recorded. It leaves out
  the initiator and its waste. A later process entry should replace it. It is not evidence here.
- **`chemicals.yaml`:** `pyrolysis-c9-plus-cut` already names resin as a use. There is no slug for
  the resin itself.

| Issue | Relation | Owner of the shared step |
|---|---|---|
| [#1057](https://github.com/ChemE-as-Code/process-library/issues/1057) isoprene | its proposed reference is synthesis from isobutene; C5 recovery is kept as a separate record | piperylene from C5 recovery: no owner yet |
| [#1321](https://github.com/ChemE-as-Code/process-library/issues/1321) cyclopentadiene and DCPD | supplies the DCPD resin feed; its notes also mention the resins | concentrate there, resin here |
| [#1215](https://github.com/ChemE-as-Code/process-library/issues/1215) polybutenes | similar chemistry, C4 feed, different product | #1215 |
| [#968](https://github.com/ChemE-as-Code/process-library/issues/968) and [#1172](https://github.com/ChemE-as-Code/process-library/issues/1172) adhesives | buy the resin as tackifier | formulation there |
| [#1229](https://github.com/ChemE-as-Code/process-library/issues/1229) natural resins | competing tackifier, no shared step | #1229 |

**Reusable:** `pygas-hydrotreating-1` (feed), `chlor-alkali-1` (caustic), `acetone-1` (phenol),
`utility-steam-ng-boiler`, and `hydrogen-1` for the second step. For the AlCl3 variant,
`aluminium-chloride-anhydrous-1`. BF3 has no library entry.

## Proposed basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of solid C9 resin, flaked and packed, at the plant gate | proposed |
| Capacity | 20 kt/a, 8000 h/a, so 2.5 t/h of resin | ASSUMED; no reliable plant capacity found |
| Geography | north-west Europe, next to a naphtha cracker | proposed, matches the feed dataset |
| Feed | cracked-naphtha fraction, 140–240 °C, 49.3 wt% polymerisable [1] | patent example |
| Softening point | 134 °C [1] | patent result, not a sales specification |
| Colour | Gardner 11.5, measured on molten resin [1] | dark; light grades need pretreatment or hydrogenation |
| Molecular mass | about 740 g/mol number average, from another BF3-phenol C9 resin with softening point 117.5 °C [3] | indicative; open for this case |
| Residual oil, ash, fluoride, volatile content | open | need a product specification |

At this scale the plant needs 6.6 t/h of prepared feed. That equals 52 % of the C9+ cut of
`pygas-hydrotreating-1`, before any loss in feed distillation.

**Inside:** feed distillation and drying, initiator handling, polymerisation, caustic quench, water
wash, vacuum stripping, flaking and packing, vent treatment, fluoride removal from wash water.
**Outside:** cracker, C9+ predistillation, initiator manufacture, adhesive formulation.
**Unreacted oil** leaves as a co-product to the fuel-oil pool. Returning it to the cracker is a
variant, since its aromatics crack poorly (engineering judgement, no source read). It needs a
check for fluorine and phenol first.
**Wash water** is pretreated on site, then goes to biological treatment outside the boundary.

## How the process works

1. **Prepare the feed.** Distil the C9+ cut to about 140–240 °C and dry it. Water breaks down BF3 [11].
2. **Polymerise.** Add 0.5 wt% BF3-phenol complex and hold 35 °C for 2 h [1]. Cooling sets the pace.
3. **Quench.** Break down the initiator with 2 wt% caustic soda solution, then wash with water [1].
4. **Strip.** Flash at 210–220 °C and 20 mmHg (2.7 kPa) to remove oil and low oligomers [1].
   Another run in the same patent uses 30 mmHg.
5. **Finish.** Cool the melt on a belt, flake and pack.

```text
n C9H10 (vinyltoluene) -> (C9H10)n        n C9H8 (indene) -> (C9H8)n
BF3 + 4 NaOH -> 3 NaF + NaB(OH)4          C6H5OH + NaOH -> C6H5ONa + H2O
2 NaF + Ca(OH)2 -> CaF2 + 2 NaOH          (fluoride removal)
```

Side reactions form low oligomers, which leave with the oil, and coloured species. Phenol also ends
chains, and some was detected in resins made with it [3].

## Balance per tonne of resin

Basis: Comparative Example 4 of US 4,105,843 [1]. It uses the plain fraction without the patent's
maleic anhydride treatment, so it is the closest to a simple plant. Yield is 38 wt% of the feed.

| Stream | kg/t resin | Status |
|---|---|---|
| **Feed fraction** | **2631.6** | calculated from the 38 wt% yield [1] |
| of which polymerisable | 1297.4 | 49.3 wt% [1] |
| of which not polymerisable | 1334.2 | the rest |
| **Resin** | **1000.0** | basis |
| **Unreacted oil** | **1631.6** | by difference |
| of which unconverted monomer and low oligomers | 297.4 | by difference; split unknown |
| BF3-phenol complex | 13.2 | 0.5 wt% of feed [1] |
| as BF3 / as phenol | 3.5 / 9.7 | complex ASSUMED to be BF3·2 C6H5OH, the form used in [2] |
| Caustic soda, as NaOH | 14.8 | stoichiometric need 12.3, plus 20 % excess ASSUMED |
| 2 wt% caustic solution | 740 | from the dose above and the strength in [1] |
| Wash water | 1316 | 0.5 kg per kg of feed, ASSUMED |
| **Aqueous effluent** | **2069** | caustic, wash water and all initiator |

**Closure.** Hydrocarbons in: 2631.6 kg. Out: 1000.0 + 1631.6 = 2631.6 kg, so the error is 0 %. This is
not an independent check, because the patent does not report the oil and it is set by difference.
Losses to vents and wash water, and phenol bound in the resin, are ASSUMED zero.

**Conversion.** Resin equals 77 % of the polymerisable feed. True monomer conversion is higher by the
unknown oligomer share.

**Feed detail.** The largest reactive components are vinyltoluenes (22.8 wt%) and indene (14.9 wt%) [1].
The analysis in [1] adds up to 100.0 wt%, but 21.8 wt% are unidentified aromatics.

**Does the yield hold elsewhere?**

| Example | Polymerisable, wt% | Yield, wt% | Yield / polymerisable | Softening point |
|---|---|---|---|---|
| Reference [1] | 49.3 | 38 | 0.77 | 134 °C |
| Same patent, 100 °C heat soak only [1] | 49.3 before soak | 39 | about 0.79 | 135 °C |
| Cracked fraction, 1 wt% extra phenol, 40 °C, 3 h [7] | 49.2 | 47.0 | 0.96 | 101 °C |
| Low-indene cut, 0.5 wt% extra phenol, 30 °C, 3 h [7] | 46.5 | 42.3 | 0.91 | 98 °C |
| Full-range pygas, 1.13 wt% AlCl3, 20 °C, 86 min [8] | 22 (olefins) | 22.5 | about 1.0 | 152 °C |

Resin yield should therefore be a specified input with a range of 38–47 wt%, not a prediction.
Stripping depth moves material between resin and oil, and softening point changes with it. The
last row is a fitted optimum on a different feed and shows only the order of magnitude.

## Heat, reactor and utilities

**Heat of polymerisation.** No value was found for indene or vinyltoluene. Two measured relatives set a
bracket: alpha-methylstyrene at 8.83–10.13 kcal/mol [9] and styrene at 69.79 kJ/mol [10]. That is
313–670 kJ per kg polymerised.

| Calculated, per t of resin | Low | High |
|---|---|---|
| Heat released, resin only | 313 MJ | 670 MJ |
| Temperature rise without cooling, resin only | 63 K | 134 K |
| Temperature rise without cooling, all monomer reacted | 81 K | 174 K |
| Cooling duty at 2.5 t/h | 0.22 MW | 0.47 MW |

The heat capacity of the feed is ASSUMED at 1.9 kJ/(kg K), and the heat of oligomer formation is left
out of the first, second and fourth rows.

| Quantity | Value | Status |
|---|---|---|
| Polymerisation temperature and time | 35 °C, 2 h [1] | sourced, batch laboratory |
| Continuous residence time | 0.3–2 h with AlCl3 [6]; 350 s in a tube with BF3-phenol on an indene feed [2] | sourced, other feeds |
| Reactor liquid volume at 2 h | about 14 m³ | calculated, density 0.92 t/m³ ASSUMED |
| Stripping heat | about 1.5 GJ/t (430 kWh/t) | screening: 180 K heating at 2.1 kJ/(kg K), oil evaporation at 0.33 MJ/kg, all ASSUMED, no heat recovery |
| Vacuum, pumping, flaking power | gap | no open figure found |
| Feed distillation and drying duty | gap | depends on the C9+ analysis |
| Steam sparging | gap | used for other resins [5, 6]; not stated in [1] |
| Kinetics | gap | none found for this mixture |

The stripping estimate is less than a third of the 1.5 kWh/kg ASSUMED in the LCI entry. That
figure also covers warm-up and quench, and neither value is measured.

## Hazards, emissions and waste water

Statements without a source number here are engineering judgement, for the HAZOP to test.

- **Boron trifluoride** is toxic by inhalation. It fumes in moist air and forms hydrofluoric acid with
  water [11]. The liquid complex avoids gas cylinders but still releases both HF and phenol hazards.
  Keep feed and nitrogen dry, contain the dosing area and provide a caustic scrubber.
- **Runaway.** Uncooled, the batch could heat from 35 °C to between 98 and 209 °C (calculated). The
  upper end is above the 140 °C start of the feed's boiling range. Dose the initiator or feed
  gradually, interlock dosing to cooling and stirring, and size relief for a boiling two-phase
  mixture. Reaction calorimetry is needed before any reactor sizing.
- **Peroxides and gums.** Styrenes, indene and DCPD can polymerise or oxidise in storage. Keep them cool
  and under nitrogen.
- **Air emissions.** Expected sources are the vacuum system, quench and wash vents, oil tanks and
  flaking fumes. No measured emission factor was found. The EU BAT conclusions for chemical-sector
  waste gas give at most 1 mg/Nm³ for gaseous fluorides (as HF) and below 1 to 20 mg C/Nm³ for total
  volatile organic carbon in channelled emissions, with exceptions for minor flows [12].
- **Waste water.** Calculated load per tonne of resin: 2.9 kg fluoride, 0.56 kg boron and up to 9.7 kg
  phenol in 2.07 m³. That is about 1.4 g/L fluoride and up to 4.7 g/L phenol. Lime would bind the
  fluoride as about 6.0 kg of CaF2 (dry, complete precipitation). Boron stays largely dissolved, and
  any fluoroborate would resist lime. The phenol needs recovery or acclimatised biological
  treatment.
- **AlCl3 variant.** At 1 wt% of the same feed, 26 kg AlCl3 per tonne would give about 15 kg of dry
  Al(OH)3 and 21 kg of chloride, assuming the same yield. No fluoride, but more sludge and salt.
- **Steam quench.** Source [2] breaks down the initiator with steam and distils off boric acid and HF. That
  saves caustic but moves HF into a hot overhead system.
- **Materials.** Wet fluoride and chloride both limit steel choice. No corrosion data were collected.

## Second step: hydrogenated grades

Keep this as its own process or variant, fed with resin from step one.

- A resin in cyclohexane over nickel on diatomaceous earth at 250 °C and 100 kg/cm² (9.8 MPa) went
  from Gardner 7 to below 1 once 28 % of the aromatic rings were hydrogenated [7].
- Another patent reached 94 % ring hydrogenation at 270 °C and 200 kg/cm² (19.6 MPa) in 5 h [3].
- Full ring saturation of a vinyltoluene unit needs 3 H2, or 51 kg H2 per tonne of resin (calculated,
  upper bound without olefins and losses).
- Source [3] links poorer heat stability after hydrogenation to phenol in the resin and prefers
  BF3 gas or its ether complex. The initiator must be reconsidered if this grade becomes the goal.
- Hydrogen source, catalyst life, fluoride tolerance and solvent losses are open.

## Simulation basis and gaps

**Components:** vinyltoluenes, indene, methylindenes, styrene, methylstyrenes, DCPD, trimethylbenzenes,
ethyltoluenes, indane, naphthalene, an unidentified C9–C10 lump, resin and oligomer
pseudocomponents, BF3, phenol, water, NaOH, NaF, NaB(OH)4.
**Methods:** Peng-Robinson for the hydrocarbon columns; NRTL for the quench and wash, with phenol data to
be sourced; resin as a non-volatile pseudocomponent. The reactor is a specified-yield step.
Softening point, colour and molecular mass stay specifications, since a conversion model cannot
predict them.

| Missing benchmark | Why it matters |
|---|---|
| Component analysis of a cracker C9+ cut | decides whether the library stream can feed the plant |
| Measured oil yield and analysis | the balance now closes only by difference |
| Plant utility use, power and vacuum load | no measured energy benchmark |
| Heat of polymerisation and kinetics of the mixture | cooling, relief and reactor choice |
| Wash-water volume and fluoride analysis | sizes treatment; our wash ratio is ASSUMED |
| Commercial specification with test methods | fixes the functional unit |
| Plant capacity from an operator or permit | 20 kt/a is ASSUMED |

A pilot-scale and techno-economic study of C9 resin by Rahmatpour (2021) [13] could fill several of
these gaps. Only its abstract was read; the article is paywalled.

## Next deliverable

A block flow diagram with a stream table for 2.5 t/h of C9 resin on the patent feed, run at resin yields
of 38 and 47 wt%, closing hydrocarbons, fluoride, boron, sodium and heat. It should include the AlCl3
variant as a second case for waste. Before that, a maintainer should confirm the C9 family, the
initiator, the capacity and the use of the unreacted oil. Linking to `pygas-hydrotreating-1` waits
for a finer C9+ analysis. Acceptance of this brief by a person is open. No 3D work is proposed.

<details>
<summary>Script for the calculated numbers</summary>

```python
# python3 resin.py, no packages needed; per tonne of resin unless stated
Y, MONO = 0.38, 0.493                       # yield and polymerisable share [1]
feed = 1000 / Y
oil = feed - 1000                           # by difference
print("feed", feed, "monomer", feed * MONO, "inert", feed * (1 - MONO))
print("oil", oil, "monomer and oligomer in oil", feed * MONO - 1000, "resin/monomer", Y / MONO)

BF3, PHOH = 67.81, 94.11
complex_ = 0.005 * feed                     # [1]
bf3 = complex_ * BF3 / (BF3 + 2 * PHOH)     # BF3.2PhOH ASSUMED
n, phenol = bf3 / BF3, complex_ - bf3
naoh = 1.2 * n * 6 * 40.00                  # 4 for BF3, 2 for phenol, 20 % excess ASSUMED
liquor, wash = naoh / 0.02, 0.5 * feed      # wash ratio ASSUMED
water = liquor + wash + complex_
print("complex", complex_, "BF3", bf3, "phenol", phenol, "NaOH", naoh)
print("liquor", liquor, "wash", wash, "effluent", water)
print("F", n * 3 * 18.998, "B", n * 10.81, "CaF2", n * 1.5 * 78.07)
print("g/kg F", n * 3 * 18.998 / water * 1000, "phenol", phenol / water * 1000)
al = 0.01 * feed / 133.34                   # AlCl3 variant, 1 wt%
print("AlCl3", 0.01 * feed, "Al(OH)3", al * 78.0, "Cl", al * 3 * 35.45)

low = 8.83 * 4.184 / 118.18 * 1000          # alpha-methylstyrene, kJ/kg [9]
high = 69.79 / 104.15 * 1000                # styrene, kJ/kg [10]
for q in (low, high):                       # cp 1.9 kJ/(kg K) ASSUMED
    print("MJ/t", q, "K", q * Y / 1.9, q * MONO / 1.9, "MW", 2.5 * q / 3600)
strip = feed * 2.1 * 180 / 1000 + oil * 0.33
print("strip MJ/t", strip, "kWh/t", strip / 3.6)
print("feed t/h", 2.5 / Y, "of C9+ cut", 2.5 / Y / 12.5837, "m3 at 2 h", 2.5 / Y * 2 / 0.92)
print("H2 kg/t", 3 * 2.016 / 118.18 * 1000)

def wt(x):
    s = sum(a * m for a, m in x.values())
    return {k: round(100 * a * m / s, 1) for k, (a, m) in x.items()}
# mole fractions recorded in the two flowsheets
print(wt({"TMB": (.695681, 120.192), "DCPD": (.116325, 132.202), "naphthalene": (.187232, 128.171),
          "styrene": (.000451, 104.149), "o-xylene": (.00031, 106.165)}))
print(wt({"C5": (.304518, 68.117), "benzene": (.384161, 78.112), "toluene": (.138565, 92.138),
          "C8": (.109443, 106.165), "MCH": (.0633127, 98.186)}))
```

</details>

## Source register

Read on 2026-12-27. Facts are restated in our own words and calculations; no text, tables or figures
are copied. No open licence was confirmed for the patents. Patent examples are laboratory results,
not plant data.

1. [US 4,105,843 A](https://patents.google.com/patent/US4105843A/en) (1978), hydrocarbon resins with
   improved colour and thermal stability. **Main source.** Description read in part; columns 7–10
   (examples, Tables 1 and 2) checked against the page scan. Example 1 conditions and Comparative
   Examples 3 and 4 used.
2. [US 4,113,931 A](https://patents.google.com/patent/US4113931A/en), continuous production of indene
   resins. Process description and Examples 1–4 (columns 5–7) read as machine text.
3. [US 6,458,902 B1](https://patents.google.com/patent/US6458902B1/en), hydrogenated C9 resin. Examples 1–5,
   Comparative Examples 1–5 and Table 1 read as machine text.
4. [US 2,753,325 A](https://patents.google.com/patent/US2753325A/en) (1956), resins from selected
   distillates. Example 3 with Table III (column 4), Examples 4 and 5 and the claims (columns 5–6)
   checked against the page scan. The range quoted here is Table III.
5. [US 4,577,006 A](https://patents.google.com/patent/US4577006A/en) (1986), dicyclopentadiene resins.
   Examples 1–7 and their table read as machine text. The comonomer is a terpene polyene, so this is not
   a pure DCPD resin. Yield is an overall figure for the series.
6. [US 4,558,107 A](https://patents.google.com/patent/US4558107A/en) (1985), aromatic resins with high
   softening point. Description and Examples 1–2 read as machine text. No resin yield given.
7. [US 4,297,450 A](https://patents.google.com/patent/US4297450A/en), traffic paint compositions.
   Experiments I and II with Tables 2 and 3 (columns 7–9) read as machine text.
8. Rostami et al. (2026), *Scientific Reports* 16, 6481, petroleum resin from pyrolysis gasoline,
   [doi:10.1038/s41598-026-36409-1](https://doi.org/10.1038/s41598-026-36409-1). Abstract, methods and
   Tables 1–4 read. **CC BY-NC-ND 4.0:** cite facts only, do not adapt tables or figures.
9. Roberts, Jessup (1951), *J. Res. Natl. Bur. Stand.* 46(1), RP2169,
   [PDF](https://nvlpubs.nist.gov/nistpubs/jres/46/jresv46n1p11_a1b.pdf). Abstract and results read;
   values are for four polymer fractions at 25 °C.
10. Roberts, Walton, Jessup (1947), *J. Res. Natl. Bur. Stand.* 38, RP1801,
    [PDF](https://nvlpubs.nist.gov/nistpubs/jres/38/jresv38n6p627_A1b.pdf). Abstract, p. 627, read; liquid
    styrene to solid polymer at 25 °C.
11. NOAA CAMEO Chemicals, [boron trifluoride](https://cameochemicals.noaa.gov/chemical/255). Hazard and
    reactivity sections read.
12. Commission Implementing Decision [(EU) 2022/2427](https://eur-lex.europa.eu/eli/dec_impl/2022/2427/oj),
    waste gas in the chemical sector. Emission tables for organic compounds and Table 1.6 read, with
    footnotes. Whether every limit applies to this plant is for its permit.
13. Rahmatpour (2021), *Org. Process Res. Dev.* 25, 120–135,
    [doi:10.1021/acs.oprd.0c00474](https://doi.org/10.1021/acs.oprd.0c00474). **Abstract only.** No numbers
    taken.
14. [Ullmann's, Resins, Synthetic](https://doi.org/10.1002/14356007.a23_089.pub2). **Not read** in this run;
    a pointer known from the issue. No numbers taken.
15. Library issues #1057, #1321, #1215, #968, #1172 and #1229 (links above). Public pages read in part, for
    scope only.
