# Cyclopentene from dicyclopentadiene, with cyclopentadiene as the intermediate

[Issue #942](https://github.com/ChemE-as-Code/process-library/issues/942) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use liquid cyclopentene of 99 wt% as the reference product. Make it by cracking
purchased dicyclopentadiene (DCPD, about 90 wt%) to cyclopentadiene, hydrogenating that selectively
over palladium, and distilling twice.** One patent example gives the feed assay, every outlet and
the product assay for this route, and its mass balance closes to 1.1% (1).

One tonne of product needs about 1,340 kg of crude DCPD and 32 kg of reacted hydrogen. The largest
gaps are proof of the route at a named plant and the steam demand.

This is an unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID
is reserved.

Numbers in parentheses point to the [sources](#sources); "6:58" means column 6, line 58 of a patent.
**ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* a value from the
[script](#calculation). t is a metric tonne.

## Which product first

| | Cyclopentadiene (CPD), sold as its dimer DCPD | Cyclopentene |
| --- | --- | --- |
| On sale? | Yes: DCPD of at least 82, 92 or 94 wt% (2) | Traded: China imports it from the US and South Korea (7). US output was 23–45 kt/a in each year 2020–2023 (3), but its purity is not reported |
| Feed | Steam-cracker C5 cut | DCPD, or the C5 cut directly |
| Monomer | 0.5–2.3 kt/a in the US in 2023 (3); it dimerises in storage (4) | Not needed as a product |
| Public balance | C5 cut to crude DCPD (5) | DCPD to product, all outlets given (1) |
| Library user | [Hydrocarbon resins, #1523](1523-hydrocarbon-resins.md) | Open routes to cyclopentanone and glutaraldehyde |
| **Decision** | **Leave to #1321** | **Reference product here** |

The US ranges are the EPA's published bands, converted from pounds.

**What is left for cyclopentadiene:** recovery of DCPD from the C5 cut, the DCPD grades, and
monomer as a product. Here, cyclopentadiene exists only inside the plant.

## Product, feed and boundary

| Item | Proposal | Status |
| --- | --- | --- |
| Functional unit | 1 t of liquid cyclopentene (C5H8, CAS 142-29-0) at the plant gate, in a tank under nitrogen | Proposed |
| Product assay | 99.13 wt% cyclopentene, 0.84% cyclopentane, 0.03% C6 hydrocarbons | Example 3 (1, 7:26–29) |
| Sales specification | Cyclopentadiene, peroxide, water, sulfur and inhibitor limits | **OPEN** |
| Feed | 90.18 wt% DCPD, 7.06% codimers, 1.86% tricyclopentadiene, 0.9% C5 hydrocarbons | Example 3 (1, 6:58–67) |
| Capacity | 10 kt/a over 8,000 h/a, 1.25 t/h | **ASSUMED** |
| Location | North-west Europe, next to a cracker site | **ASSUMED** |

The feed lies between the 82% and 92% grades sold by ORLEN Unipetrol (2). At 10 kt/a the plant would
use 13.4 kt/a of it (*calculated*), about half the 26 kt/a capacity of the Litvínov unit (6).

**Inside:** feed storage under nitrogen, DCPD cracking, residue evaporation, hydrogenation, two
product columns, the recycle of the high-boiling fraction, vent treatment and product storage.
**Outside:** cracker, C5 cut, DCPD recovery, hydrogen production, use of the product.
**Outlets:** product; resin residue and purges to fuel (**ASSUMED**, no credit); vent gas.

## Do the library's pyrolysis gasoline models give the feed?

**No.** Neither model resolves the C5 species.

| Model | What it records | Consequence |
| --- | --- | --- |
| [`ethylene-naphtha-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethylene-naphtha-1/DESIGN.md) | Isoprene stands for all C5 non-aromatics; no C9+ or cyclopentadiene product (D-005, D-021) | No CPD, DCPD or cyclopentene to draw on |
| [`pygas-hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/pygas-hydrotreating-1/DESIGN.md) | 90 ppm by weight of CPD is added to isoprene; 1-pentene stands for the C5 olefins (D-003). DCPD leaves in the C9+ cut (D-005) | DCPD is present, but only diluted in C9+; its C5 cut is already hydrogenated |

This brief therefore buys DCPD with the patent's assay (1). For the step before it, an open C5 assay
exists: 14.0 wt% CPD, 2.0% DCPD, 3.0% cyclopentene, 12.0% isoprene and 7.5% piperylene, with
paraffins, olefins and other cuts making up the rest (5, Table 1, columns 9–10). Another
patent puts CPD at about 20 wt% of a naphtha cracker's C5 fraction (1, 1:25–27).

## Overlap with the library

- **`coverage.yaml`:** no entry for cyclopentadiene, DCPD or cyclopentene. The notes of
  `cyclopentanone` and `glutaraldehyde` say that their cyclopentene routes remain open.
- **`chemicals.yaml`:** `cyclopentene` exists. DCPD, cyclopentadiene and cyclopentane have no slug;
  a process would need the first and probably the third.
- **[`cyclopentanone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cyclopentanone-1/DESIGN.md)**
  starts from adipic acid and names the cyclopentene route as the dominant one (D-01).
- **[`glutaraldehyde-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/glutaraldehyde-1/DESIGN.md)**
  starts from acrolein and lists cyclopentene oxidation as a screened alternative.
- **[Hydrocarbon resins, #1523](1523-hydrocarbon-resins.md)** gives the DCPD concentrate to #1321.

**Proposed split.** The public page of
[#1321](https://github.com/ChemE-as-Code/process-library/issues/1321) was read. A comment there calls
#942 the working issue for the shared route, while the resin brief gives DCPD to #1321. The
following split needs a maintainer's confirmation:

| Step | Owner |
| --- | --- |
| C5 cut to DCPD grades and C5 raffinate; cyclopentadiene monomer for sale | #1321 |
| DCPD to cyclopentene, including cracking inside the plant | #942 |
| Isoprene and piperylene from the C5 raffinate | [#1057](https://github.com/ChemE-as-Code/process-library/issues/1057) or a new issue |

`hydrogen-1` can supply the hydrogen. The patent used an 80% gas (1, 7:1–2), so a purer supply changes the vent.

## Routes and demonstrated scale

| Route | Demonstrated scale | Use here |
| --- | --- | --- |
| **A. C5 cut → DCPD** by heat soak and distillation | Litvínov: up to 26 kt/a from pyrolysis gasoline (6). US sites in 2023: Cymetech, Calvert City 23.6 kt; Goodyear, Beaumont 18.9 kt; Nippon Chemical Texas 13.8 kt (3, route not reported) | Upstream, #1321 |
| **B. DCPD → CPD** by thermal cracking | Vapour phase at 350 °C: 720 h runs on 450 g/h of crude DCPD (5, 10:14–43). Cymetech reports 241 t of CPD in 2023 (3), route not reported. Large plant: **OPEN** | First step |
| **C. CPD → cyclopentene** by selective hydrogenation | Integrated with B: 0.9 kg/h of product (1, 7:21). China, 2019: producers of 500–1,000 t/a each, under 3,000 t/a together; the article describes DCPD hydrogenation there as mostly batch (7) | **Selected** |
| **D. Cyclopentene from the C5 cut**, without hydrogenation | Goodyear, Beaumont: 18.9 kt in 2023 and 37.2 kt in 2021 (3). The site refines crude C5 (8) | Not selected |
| **E. Cyclopentanol dehydration** | Called the most useful route before 1970 (4, 1:38–40). Scale **OPEN** | Not selected |

**Be careful with the Goodyear figure.** It proves large cyclopentene production, not route C. The
EPA record does not name the route. It gives a maximum concentration of 30% to under 60%, so the
material may be a C5 mixture. Assigning it to route D is our inference.

**Why C?** It gives a 99% product, has a full public balance and starts from a traded feed. The
Chinese article also judges direct recovery from the C5 cut uneconomic, because the content is low
and the extractive distillation long (7). Its scale evidence is weak: no named plant was found, and
a 10 kt/a design mentioned there is a technology offer, not a plant.

## How the process works

1. **Crack.** Hold liquid DCPD at 180 °C for about 3 h in the base of a column. CPD leaves overhead
   (1, Example 1, 5:15–26).
2. **Remove resin.** An evaporator heated at 200 °C returns unreacted DCPD and rejects resin (1, 5:27–35).
3. **Hydrogenate.** Pass the CPD gas with hydrogen over a palladium-chromium catalyst in a tube
   surrounded by water at 60 °C (1, 5:36–44).
4. **Distil.** Take low boilers off in the first column and cyclopentene off the top of the second
   (1, 5:45–57).
5. **Recycle.** Return most of the high boilers, mainly cyclopentane, to the cracker. They keep
   resin in solution. Yield was 82.7% with the recycle and 63.3% without it (1, 6:7–18 and 6:25–53).

```text
C10H12 ⇌ 2 C5H6            cracking, endothermic
C5H6 + H2 → C5H8           wanted
C5H8 + H2 → C5H10          over-hydrogenation to cyclopentane
n C5H6 → resin             loss
```

The temperatures above belong to Example 1. Example 3 used the same apparatus and does not restate
them (1, 6:58–61), so its operating point is **ASSUMED** equal.

**Alternative hydrogenation.** Nickel treated with ammonia, in the liquid phase at 45 °C and 689 kPa,
gave 98% conversion and 97.2% selectivity. At a lower flow, conversion rose to 99.7% and
selectivity fell to 91.0% (9, Examples 1 and 3, 4:13–38 and 4:48–54). Conversion and selectivity
have to be traded against each other.

## Mass balance per tonne

Basis: Example 3 (1, 6:58–67 and 7:1–34), scaled by 1,000 / 904.9 = 1.1051. Its product flow is
904.9 g/h.

| Stream | kg/t product | Status |
| --- | ---: | --- |
| **Crude DCPD** | **1,338.4** | 1,211.1 g/h × 1.1051 |
| of which DCPD | 1,207.0 | 90.18% |
| of which codimers | 94.5 | 7.06% |
| of which tricyclopentadiene | 24.9 | 1.86% |
| of which C5 hydrocarbons | 12.0 | 0.9% |
| **Hydrogen bound in products** | **31.7** | *Calculated* from cyclopentene and cyclopentane made |
| **Total in** | **1,370.1** | |
| **Product** | **1,000.0** | 991.3 cyclopentene, 8.4 cyclopentane, 0.3 C6 |
| **Heavies**: resin, codimers, tricyclopentadiene | **276.3** | 250.0 g/h × 1.1051 |
| **Low-boiling fraction** | **29.6** | 26.75 g/h × 1.1051; composition **OPEN** |
| **High-boiling purge** | **48.5** | 43.91 g/h × 1.1051 |
| of which cyclopentane | 29.3 | 60.44% |
| of which cyclopentene | 5.3 | 10.83% |
| of which C6 hydrocarbons | 13.9 | The rest, by difference |
| **Total out** | **1,354.4** | |
| **Residual** | **15.7** | **1.1% of the input, not assigned** |

The purge is assumed to have the composition the patent gives for the recycle. The internal recycle
is 1,105 kg/t.

**The closure is a real check:** the patent reports all four outlets separately. Only the
hydrogen is calculated here. The residual may be vented hydrocarbon, but the source does not say.

**Hydrogen.** Per kmol, cyclopentene takes one kmol of H2 and cyclopentane two:
(14.55 + 0.08) + 2 × (0.12 + 0.42) = 15.7 kmol/t, or 31.7 kg/t. The patent fed 467 L/h of 80% gas
(1, 7:1–2). At 0 °C and 101.325 kPa (**ASSUMED**) that is 37.1 kg/t of H2, so 5.4 kg/t leaves in the
vent. The other 20% of the gas also leaves there; its identity is **OPEN**. Both pass straight
through and are outside the table.

**Yield.** 991.3 / 1,207.0 = 82.1%, the patent's own figure by mass. The molar yield is 79.7%, because
1 kg of DCPD could give 1.03 kg of cyclopentene.

**Where the rest goes.** The feed brings 119 kg of codimers and trimer. If all of it ended in the heavies,
the process would still have made 157 kg of resin per tonne. Resin is the main loss, not
cyclopentane, of which only 0.037 kmol forms per kmol of cyclopentene.

### Do the other runs agree?

| Example (1) | DCPD in feed | Feed, kg/t | Heavies, kg/t | Product purity | Yield by mass | Residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **3, reference** | 90.18% | 1,338 | 276 | 99.13% | 82.1% | +1.1% |
| 1, purer feed (5:6–6:18) | 97.94% | 1,187 | 187 | 96.11% | 82.7% | +0.9% |
| 2, no recycle (6:25–53) | 97.94% | 1,595 | 411 | 98.91% | 63.3% | −0.7% |

All are bench runs. For Example 2 the hydrogen in the high boilers is not counted, as their
composition is not given.

### One step upstream

In US 5,321,177, 1,000 parts of C5 cut gave 150 parts of about 90% DCPD: 90 °C for 4 h, then two
columns with bottoms at 120 °C (5, Example 4, 12:3–33). That recovers 135 of 160 parts of CPD and DCPD,
or 84%. One tonne of cyclopentene would then need about 8.9 t of C5 cut and return 7.6 t of raffinate
(*calculated*). **The raffinate must have a user.** This joins two patents with similar but not equal
crude DCPD, so it shows scale only.

## Heat

| Step | MJ/t product | Basis |
| --- | ---: | --- |
| Cracking, heat needed | 685 | 75 kJ/mol DCPD (10, p. 11), all DCPD in the feed cracked |
| Hydrogenation to cyclopentene, heat released | 1,469 | −100.4 kJ/mol, *calculated* from formation enthalpies |
| Over-hydrogenation, heat released | 114 | −211.4 kJ/mol from CPD, *calculated* |

Formation enthalpies at 298 K as ideal gases are 134.3 kJ/mol for cyclopentadiene, 33.9 for
cyclopentene and −77.1 for cyclopentane (11, Table 6, pp. 400–401). These are reaction heats only.
Feed heating, evaporation of the recycle, column reflux and losses are missing. Steam, cooling and power
demand are therefore **OPEN**. The reaction heat is released near 60 °C, too cold to drive the
180 °C cracker.

## Hazards

**Not assessed.** These are the points a hazard study must take up.

| Hazard | What the sources say | OPEN |
| --- | --- | --- |
| Dimerisation of CPD | Releases 75 kJ/mol DCPD; uncontrolled heat can lead to runaway in a storage vessel (10, p. 11). At 38 °C, 12% dimerises in under 20 min (4, 2:44–47) | Rate and heat for our mixture; relief sizing |
| Polymerisation of DCPD | Can start with heat, acids or contamination and rupture a closed vessel (12). In 1992 an overcharged DCPD polymerisation reactor ran away: 3 dead, 11 injured, and the safety valve was wrongly sized (13) | Onset temperature of the crude feed and of the resin residue |
| Peroxides | DCPD can form explosive peroxides in air (12); the Litvínov notice therefore requires handling under nitrogen (15, p. 18). Cyclopentadiene may also form them in storage (14) | Limits, inhibitor and test interval, also for cyclopentene |
| Fire | DCPD flash point 26 °C (15, p. 17) | Cyclopentene and mixed streams |
| Hydrogen | Excess hydrogen leaves with the light ends (1, 5:45–50) | Vent treatment, area classification |

- **Size of the dimerisation risk.** Pure cyclopentadiene that dimerised fully without cooling would heat
  by about 280 K (*calculated*, liquid heat capacity of 2.0 kJ/(kg K) **ASSUMED**). Keep the
  inventory small and send the gas straight to hydrogenation, as the patent does.
- **Storage example.** Litvínov planned three 500 m³ tanks for DCPD of 94% and 80%, under nitrogen and
  held at 40 °C, with vents sent to a catalytic oxidiser (15, pp. 7, 11 and 12).
- **Two hot points.** The cracker base and the resin evaporator hold reactive material at
  180–200 °C. Loss of the recycle would also raise resin formation.

## Open questions

**Tier 1, before a block flow diagram**

1. Does a maintainer accept the split with #1321?
2. Which named plant makes cyclopentene from DCPD, and at what capacity?
3. What is the sales specification, above all for cyclopentadiene and peroxides?
4. Who takes the resin residue (276 kg/t) and the C6-rich purge?
5. What does the 1.1% residual consist of, and what is in the low-boiling fraction?

**Tier 2, before a simulation**

1. Kinetics and equilibrium of cracking, dimerisation and resin formation. The METU thesis reports fitted
   rates and says that its dimerisation values deviate from the literature (10, p. 82).
2. Hydrogenation kinetics, catalyst life, and tolerance to sulfur and dienes.
3. Vapour–liquid data for cyclopentene with cyclopentane, cyclopentadiene and C6 hydrocarbons. The boiling
   points are close, so reflux sets the steam use.
4. Steam, cooling water, power and vent composition from a plant or pilot.
5. Calorimetry of the crude feed, the cracker base and the resin residue.
6. A C5-resolved gasoline stream in `ethylene-naphtha-1`, if the feed is to be linked.

**Next deliverable:** a block flow diagram with a stream table for 1.25 t/h, using Example 3 as the base case
and Examples 1 and 2 as sensitivities.

## Calculation

```python
# python3 cyclopentene.py; no packages needed
C, H = 12.011, 1.008
M = {"DCPD": 10*C + 12*H, "CPD": 5*C + 6*H, "CPE": 5*C + 8*H, "CPA": 5*C + 10*H, "H2": 2*H}
VM = 22.414  # L/mol at 0 degC and 101.325 kPa, ASSUMED reference state

def run(name, feed, dcpd, gas, heavies, light, purge, product, cpe, cpa, p_cpe, p_cpa):
    """Flows in g/h, gas in L/h of 80% H2, the rest mass fractions; prints kg per t of product."""
    k = 1000 / product
    out = heavies + light + purge + product
    ene = (product*cpe + purge*p_cpe) / M["CPE"]
    ane = (product*cpa + purge*p_cpa) / M["CPA"]
    h2 = (ene + 2*ane) * M["H2"]
    print(name, "feed", k*feed, "DCPD", k*feed*dcpd, "heavies", k*heavies, "light", k*light,
          "purge", k*purge, "out", k*out)
    print("  H2 bound", k*h2, "fed", k*gas*0.8/VM*M["H2"], "residual", k*(feed + h2 - out),
          "%", 100*(feed + h2 - out)/(feed + h2))
    print("  yield, mass %", 100*product*cpe/(feed*dcpd),
          "molar %", 100*product*cpe/M["CPE"]/(2*feed*dcpd/M["DCPD"]), "ane/ene", ane/ene)

run("Example 3", 1211.1, .9018, 467, 250.0, 26.75, 43.91, 904.9, .9913, .0084, .1083, .6044)
run("Example 1", 1107.8, .9794, 480, 175.0, 7.8, 10.0, 933.6, .9611, .0389, .096, .888)
run("Example 2", 996.3, .9794, 386.5, 256.4, 45.95, 94.84, 624.52, .9891, .0109, 0, 0)

k = 1000/904.9
feed = k*1211.1
print("resin made", k*250 - feed*(.0706 + .0186))
ene = (991.3 + k*43.91*.1083)/M["CPE"]
ane = (8.4 + k*43.91*.6044)/M["CPA"]
h1, h2 = 33.9 - 134.3, -77.1 - 134.3                       # kJ/mol from source 11
print("heat MJ/t", 75*feed*.9018/M["DCPD"], h1*ene, h2*ane)
print("adiabatic rise K", 75/2/M["CPD"]*1000/2.0)          # 2.0 kJ/(kg K) ASSUMED
print("C5 cut", feed/.15, "raffinate", feed/.15*.85, "recovery", 135/160)
print("DCPD kt/a at 10 kt/a", feed/100)
for lb in (52130349, 41561008, 30415126, 531942, 41685615, 81921642, 5e7, 1e8, 1e6, 5e6):
    print(lb, "lb =", lb*0.45359237/1000, "t")
```

## Sources

Accessed 2026-12-29. Facts are restated in our own words; no text, table or figure is copied. US
patent text is usually free of copyright unless it carries a notice; none was seen on the
pages read. For the sources marked †, no open licence was confirmed or the licence is restrictive,
so only single facts are cited. The Ullmann and Kirk-Othmer chapters were not opened, and
nothing here comes from them.

1. [US 4,048,242](https://patents.google.com/patent/US4048242A/en) (Bayer, 1977), production of cyclopentene
   from dicyclopentadiene. **Main source.** Text read; columns 5–8 checked on the page scan.
2. ORLEN, [Dicyclopentadiene (DCPD)](https://www.orlen.pl/en/for-business/products/petrochemical-products/others/DCPD),
   product page with specifications.†
3. US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data).
   Records for CAS 142-29-0, 77-73-6 and 542-92-7 in the national volume and manufacture-import files.
   US federal data. Volumes are in pounds; 1 lb = 0.45359237 kg.
4. [US 3,598,877](https://patents.google.com/patent/US3598877A/en) (Shell, 1971), cyclodiolefin hydrogenation.
   Columns 1–6 read as machine text.
5. [US 5,321,177](https://patents.google.com/patent/US5321177A/en) (Maruzen Petrochemical, 1994), vapour-phase
   cracking of dicyclopentadiene. Examples 1–4 and Table 1; columns 11, 12, 15 and 16 checked on the page
   scan.
6. Chemical Engineering, 6 October 2022,
   [Orlen Unipetrol commissions dicyclopentadiene production unit](https://www.chemengonline.com/orlen-unipetrol-commissions-dicyclopentadiene-production-unit/).†
7. China Chemical Information Weekly, 30 April 2019,
   [article on cyclopentene markets](https://www.chemnews.com.cn/c/2019-04-30/585251.shtml), in Chinese.†
   Trade press; it promotes one technology supplier.
8. Adhesives & Sealants Industry, 16 July 2019,
   [Goodyear Chemical expands capacity for ultra-high-purity dicyclopentadiene](https://www.adhesivesmag.com/articles/97065-goodyear-chemical-expands-capacity-for-ultra-high-purity-dicyclopentadiene).†
9. [US 4,131,627](https://patents.google.com/patent/US4131627A/en), hydrogenation of cyclopentadiene over
   Raney nickel with ammonia. Columns 3–4 checked on the page scan.
10. Sesli Uysal (2023), [Process development for the production of dicyclopentadiene from pyrolysis gasoline](https://open.metu.edu.tr/handle/11511/105478),
    thesis, Middle East Technical University. CC BY-NC-ND 4.0.† Pages 11 and 82 used.
11. Burcat, Ruscic (2005), [Third Millennium Ideal Gas and Condensed Phase Thermochemical Database](https://publications.anl.gov/anlpubs/2005/07/53802.pdf),
    ANL-05/20, Argonne National Laboratory. Three values used.
12. NOAA CAMEO Chemicals, [dicyclopentadiene](https://cameochemicals.noaa.gov/chemical/3179).
13. French Ministry of the Environment, ARIA database,
    [accident 3727, 8 July 1992](https://www.aria.developpement-durable.gouv.fr/accident/3727_en/?lang=en).†
14. NOAA CAMEO Chemicals, [cyclopentadiene](https://cameochemicals.noaa.gov/chemical/25015).
15. Unipetrol RPA, notice of intent for the DCPD tank farm at Litvínov, Czech EIA record
    [ULK1078](https://portal.cenia.cz/eiasea/detail/EIA_ULK1078), published 16 January 2019, in Czech.†
    Main text only; the confidential drawings in its annexes are not used.
