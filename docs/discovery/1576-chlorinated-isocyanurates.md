# Chlorinated isocyanurates · defined brief for #1576

**Recommend trichloroisocyanuric acid (TCCA) as the first case**: two-stage chlorination of sodium cyanurate,
filtration, flash drying, compaction to granules and packing. Sodium dichloroisocyanurate (NaDCC) is a later variant.
Halogenated dimethylhydantoins are out of scope.

This is a P3 proposal under #306 and #174: no process ID, no flowsheet, no inventory, no assessed maturity. ASSUMED marks
a choice or estimate without a source. Numbers in brackets refer to the sources at the end. "Available chlorine" is
oxidising power stated as Cl2.

## Decisions for review

| Question | Proposal | Reason |
| --- | --- | --- |
| First product | TCCA, granular | An open source gives a two-month plant run with yields [1]. One precipitation, no neutralisation step |
| NaDCC | Variant | Extra steps or a mixed salt liquor, and a narrow drying window. The dihydrate self-heats in bulk at temperatures close to those used to dry it (see Hazards) |
| Dichloro- and bromochloro-dimethylhydantoin | Out | Different organic feed, bromine for the bromochloro product, and pH 2–8 at 20–80 °C [9]. Only the general scheme is shared. Needs its own issue |
| Tablets | Outside the first case | One producer shipped granules in bulk bags to other sites for tableting [7] |
| Cyanuric acid | Purchased feed | No library process makes it. Upstream work belongs to #937 and #1320 |

**Overlap.** `coverage.yaml` and `chemicals/chemicals.yaml` have no entry for TCCA, NaDCC or cyanuric acid.
[`sodium-hypochlorite-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-hypochlorite-1/DESIGN.md)
is the alternative chlorine donor and stays separate. The related issues (#937, #1320, #952, #1371, #1117) could not
be opened for this work. Check them before creating children.

## Boundary and basis

**Inside:** cyanuric acid slurrying and dissolution in caustic, feed chilling, both chlorination stages, filtration
and washing, drying, compaction, milling and screening, packing, vent scrubbing, brine dechlorination.

**Outside:** cyanuric acid, chlorine and caustic production, tableting, blending, distribution, use, final brine disposal.

| Item | Proposal | Basis |
| --- | --- | --- |
| Reference amount | 1 t contained TCCA in packed product | Report product purity beside it |
| Scale | 360 kg/h, 2.9 kt/a at 8000 h/a | One reactor line of [1]. Hours ASSUMED. Not a market size |
| Operation, place | Continuous, generic European site next to chlor-alkali | ASSUMED |
| Cyanuric acid | Solid. Assay, moisture, ammelide and ammonium limits **open** | Ammelide and ammonium salts harmed yield and crystals [2] |
| Chlorine | `chlor-alkali-1` S42: gas, 400 kPa(a), 40 °C, 99.19 wt% Cl2, rest O2 | That folder's flowsheet |
| Caustic | `chlor-alkali-1`, 50 wt% NaOH, diluted on site | Its D-002 |
| Product | At least 90 wt% available chlorine, at most 0.25 wt% water | [7] for the grade, [3] for water |
| Package | Lined bulk bag, about 1.25 t | [7] reports about 2750 lb. The safe size is **open** |

## Stoichiometry

```text
Overall, TCCA    C3H3N3O3 + 3 Cl2 + 3 NaOH -> C3Cl3N3O3 + 3 NaCl + 3 H2O
Overall, NaDCC   C3H3N3O3 + 2 Cl2 + 3 NaOH -> C3Cl2N3NaO3 + 2 NaCl + 3 H2O
```

Molar masses in g/mol: cyanuric acid 129.075, TCCA 232.401, NaDCC 219.941, NaDCC dihydrate 255.971, Cl2 70.900,
NaOH 39.997, NaCl 58.440, H2O 18.015. They follow from the IUPAC 2021 abridged atomic weights that the chemicals registry
uses (C 12.011, H 1.008, N 14.007, O 15.999, Na 22.990, Cl 35.45).

One tonne of TCCA is 1000 / 232.401 = 4.3029 kmol.

| Per t TCCA, no losses | Arithmetic | kg |
| --- | --- | ---: |
| Cyanuric acid in | 4.3029 × 129.075 | 555.4 |
| Chlorine in | 4.3029 × 3 × 70.900 | 915.2 |
| NaOH in (100 %) | 4.3029 × 3 × 39.997 | 516.3 |
| **Total in** | | **1986.9** |
| TCCA out | | 1000.0 |
| NaCl out | 4.3029 × 3 × 58.440 | 754.4 |
| Water out | 4.3029 × 3 × 18.015 | 232.6 |
| **Total out** | rounded | **1986.9** |

The NaDCC dihydrate variant needs, per tonne, 504.3 kg cyanuric acid, 554.0 kg chlorine and 468.8 kg NaOH, and forms
456.6 kg NaCl.

### Available chlorine as a specification check

Each N–Cl group oxidises like one Cl2, so the content is n × 70.900 / M.

| Product | From the formula | Reported |
| --- | ---: | --- |
| TCCA | 3 × 70.900 / 232.401 = 91.5 % | 90.1 % at 98.4 % purity [1]. The formula gives 90.1 % at that purity |
| NaDCC, anhydrous | 2 × 70.900 / 219.941 = 64.5 % | 63.6 % with 0.41 % moisture [4] |
| NaDCC dihydrate | 2 × 70.900 / 255.971 = 55.4 % | 55.2 % [5], 55.4 % [4] |

A 90 % grade therefore needs at least 98.3 % TCCA if no other chlorine donor is present.

### With the reported yields

[1] states 92 % yield on cyanuric acid and 89 % on chlorine. ASSUMED: both refer to the overall equation, and the feed is
the patent's 3 mol NaOH per mol cyanuric acid at 50 g/L cyanuric acid.

| Per t TCCA | Calculation | Result |
| --- | --- | ---: |
| Cyanuric acid | 555.4 / 0.92 | 604 kg |
| Chlorine | 915.2 / 0.89 | 1028 kg |
| NaOH (100 %) | 516.3 / 0.92 | 561 kg, or 1122 kg of 50 wt% |
| Cyanurate feed | 603.7 / 50 | 12.1 m³ |
| NaCl, if all sodium ends as chloride | 754.4 / 0.92 | up to 820 kg |

**The patent's plant example does not close.** It feeds 6 m³/h at 50 g/L, which is 300 kg/h cyanuric acid and at most
540 kg/h TCCA. The reported 360 kg/h at 99.3 % purity is 66 % of that, not 92 %. A 92 % yield would need only 4.3 m³/h. Downtime
within the average rate is one possible reason, but the text does not say so. Treat the yields as claims to verify. Another
patent reports 84 % on cyanuric acid for a single stirred stage [6].

## Route and process blocks

| Route | For | Against |
| --- | --- | --- |
| **A. Two-stage chlorination of trisodium cyanurate to TCCA (selected)** | Plant-scale example [1]. Second-stage vent chlorine is used in the first stage | Large dilute brine, cold feed |
| B. Single stirred stage to TCCA | One reactor, 84 % yield in a 700 gallon vessel [6] | Lower yield than claimed for A. Mixing must be fast through the hazardous pH range |
| C. NaDCC directly at pH 5–9 | No acid intermediate. The liquor can go on to TCCA [2] | Product and salt share one liquor |
| D. NaDCC through dichloroisocyanuric acid, neutralised at pH 6–7 | Salt leaves before neutralisation, so the dihydrate is nearly salt-free [5] | Two separations |
| E. Hypochlorous acid or hypochlorite as chlorinating agent | Can cut caustic or salt | Named in [8], not evaluated here |

1. **Feed.** Dissolve cyanuric acid in caustic at 1:3 mol/mol and 20–60 g/L, then cool to 5 °C or below. The example used 2 °C [1].
2. **First stage.** Contact the feed with chlorine leaving the second stage. Hold 5–20 °C, preferably 8–15 °C, by adjusting the
   chlorine flow to the second stage [1].
3. **Second stage.** Add fresh chlorine in a gas-lift loop reactor. The example ran at 24–28 °C with 1.8 m³ volume [1].
   Proposed pH 2.5–3.5, the range used in [6].
4. **Separation.** Filter or centrifuge, then wash out salt. The patents describe filtration in outline only, so cake
   moisture (about 4–12 % in laboratory tests [10]), wash ratio and wash loss are **open**.
5. **Drying.** Pneumatic flash dryer with particles at 95–105 °C. Near 130 °C the crystal changes phase and compacts poorly. Below about
   80 °C too much water remains [3]. A cake with 8 % moisture [3] carries 87 kg water per t dry solid.
6. **Granulation.** Compact, mill and screen, returning fines. [3] mentions this sequence after its dryer without rates. Roll
   pressure, particle size and recycle ratio are **open**.
7. **Packing.** Cool, check moisture and gas release, then fill lined bags. Cooling and hold time are **open**.

Tableting data are thin. One patent example presses 228 g tablets of 3 inch diameter with 1 % boric acid at 55 000 lbf [11],
which is 54 MPa on the tablet face. That is a hydraulic-press trial, not a production rate.

## Brine with residual active chlorine

The main effluent is about 12 m³ per t TCCA, near 68 g/L NaCl on the feed volume. Wash water and reaction water add to it.

- **Upper estimate of the dissolved product.** If the 8 % of cyanuric acid not recovered stays in the brine as TCCA, that is 87 kg/t, or 7.2 g/L.
  It holds 80 kg/t available chlorine. TCCA dissolves to 12 g/L in water at 25 °C [12], so solubility alone could
  explain the yield loss. Solubility in cold brine is **open**.
- **Where the chlorine goes: open.** The 89 % yield leaves 113 kg/t chlorine outside the product. The 80 kg/t is an upper estimate only for
  available chlorine in dissolved TCCA, under the assumption above. It does not limit the total chlorine in the brine, which also holds chloride
  and may hold dissolved Cl2, hypochlorous acid or hypochlorite, partly chlorinated cyanurates, chloramines and chlorate. No
  plant brine analysis was found. The split of the 113 kg/t between these species, ring destruction, vent and handling losses stays
  **open** until a brine and vent analysis or a second plant source is found.
- **Treatment.** Acidify with HCl and strip: C3Cl3N3O3 + 3 HCl → C3H3N3O3 + 3 Cl2. This returns chlorine and solid cyanuric acid [13]. For 87 kg/t
  TCCA the reaction takes 41 kg/t HCl. [13] prefers 1 to 1.5 times that amount, then adsorbs the remaining cyanuric acid on
  carbon. An online available-chlorine monitor confirms the result [8].
- **Destination.** `utility-wwtp` is a biological plant, so active chlorine must be gone first. Salt passes through it. Return to
  `chlor-alkali-1` as brine is attractive, but nitrogen compounds can form nitrogen trichloride in the cells (judgement). It
  needs a nitrogen limit and is **open**.

## Hazards

### Nitrogen trichloride governs the design

Nitrogen trichloride (NCl3) is a yellow oily liquid that explodes on impact, on contact with organics or above about 60 °C
[14]. It comes from breakdown of the triazine ring.

| Lever | Evidence | Consequence |
| --- | --- | --- |
| pH | Batch tests at 10–15 °C formed about 0.4 g per mol cyanuric acid above pH 8 and 9.2 g between pH 7 and 5 [14] | Cross pH 9 to 4 quickly. Never hold there |
| Staging | First stage at pH 9.5 and second at pH 4 gave 1.42 g per mol cyanuric acid, with 203.9 g TCCA [14] | About **7 kg NCl3 per t TCCA**: not a trace |
| Temperature | Formation rises with temperature. Stirred tanks were held to 20 °C, the loop reactor to 35 °C [1] | Chilled feed, high-temperature trip |
| Mixing | Fast chlorine dissolution limits formation [1] | Trip on loss of circulation or chlorine |
| Removal | Purge gas carries it to a caustic scrubber, which destroys it. [8] illustrates an alarm at 1 vol% in the vent and a pH limit of 3.2 for TCCA | Keep the purge running on failure. No liquid pockets or cold spots in the vent (judgement) |

These are patent data, not safe operating limits. Sources also **disagree on the first stage**: [14] wants pH above 9 to limit NCl3, while
[2] reports ring destruction at pH 9–11 and works at 5–9 for NaDCC. The model should carry NCl3 as a bounded
side reaction, from zero to at least 7 kg/t before destruction. Ring destruction to N2 and CO2 is a second one.

NCl3 can also form after the reactor: in wet cake mixed with hot dry solid, in dryers and mills, and in drums packed wet [3, 8].

### Oxidiser drying and storage

- **Water.** Small amounts of water make TCCA heat up and release chlorine and possibly NCl3. Rain through a damaged roof started the 2020
  Westlake release [7]. A sprinkler leak started the 2024 Conyers warehouse fire, and media reported about 17 000 people evacuated [15]. A fire,
  by contrast, needs large quantities of water. Store dry and keep fire water out of drains [12]. Pile size and separation are **open**.
- **Incompatible materials.** Keep away from ammonia, ammonium salts, amines, soda ash, reducing agents, strong acids and combustibles [12]. Ammonium
  compounds and urea-type nitrogen should never share equipment (judgement for urea). Use no organic lubricants without a
  compatibility test (judgement).
- **NaDCC dihydrate.** Self-accelerating decomposition is estimated at 45–65 °C in packages, and a runaway began at 82 °C in a closed test. A
  heated batch dryer exploded in 2020 and killed one person [16]. Flash drying at 55–60 °C particle temperature [4] relies on seconds
  of residence. Do not transfer that temperature to a batch dryer or a bag.
- **Materials.** Titanium was used for reactors [6, 14]. Dryer, compactor and seal materials are **open**.

## Library links and comparison with bleach

Both products take chlorine and caustic from `chlor-alkali-1`. At the proposed scale the plant would use 370 kg/h chlorine
and 202 kg/h NaOH, about 3.0 % and 1.4 % of that plant's output.

| Per kg available chlorine, no process losses | TCCA | NaDCC dihydrate | Bleach, 13 wt% |
| --- | ---: | ---: | ---: |
| Product to ship, kg | 1.09 (1.11 at 90 % grade) | 1.81 | 7.69 |
| Chlorine used, kg | 1.00 | 1.00 | 1.00 |
| NaOH used (100 %), kg | 0.56 | 0.85 | 1.17, including 0.04 residual alkali |
| Cyanuric acid used, kg | 0.61 | 0.91 | 0 |
| NaCl formed, kg | 0.82, to effluent | 0.82, to effluent | 0.82, stays in the product |

- **What TCCA gains:** about one seventh of the mass to ship, a storable solid, and half the caustic. `chlor-alkali-1` makes 1.12 kg NaOH per kg
  Cl2, so TCCA leaves surplus caustic, while bleach takes slightly more than is co-produced.
- **What it costs:** cyanuric acid with its upstream energy, chilling, drying, a salt effluent and NCl3 handling. With the yields of [1], chlorine
  use rises to 1.12 kg and cyanuric acid to 0.66 kg.
- **Limit of the comparison:** equal available chlorine is not equal disinfection. Cyanuric acid stays in the water and binds free chlorine.
  Pool dosing belongs to #1371.

## Model, energy and data gaps

- **Cooling.** ASSUMED volumetric heat capacity 4.0 MJ/(m³·K). Chilling 12.1 m³/t from 25 °C (ASSUMED) to 2 °C takes 1.1 GJ/t, or 0.31 MWh/t of cold, before
  the heat of dissolution. `utility-chiller` supplies 6 °C water, so a colder glycol or brine circuit is needed.
- **Heat of reaction.** No measured value was found. If the example's feed took up all the heat between 2 °C and 26 °C,
  that is 1.2 GJ/t, or about 90 kJ per mol Cl2. With the stated 6 m³/h it is about 125. A screening range only: it ignores
  other cooling, evaporation and heat loss.
- **Not found:** electricity, dryer fuel, steam, wash water, purge gas flow, plant brine analysis and any plant-level specific consumption.
- **Components:** Cl2, HOCl, NaOH, NaCl, HCl, NaClO3, H2O, CO2, N2, O2, NCl3, cyanuric acid and its three sodium salts, dichloroisocyanuric
  acid, NaDCC, TCCA.
- **Method:** conversion reactors with stated yields, plus an electrolyte model for acid dissociation, chlorine hydrolysis and solid
  solubility. Parameters are **open**. No chlorination kinetics were collected. No catalyst is used.

## Next deliverable and open points

**Next: a block flow diagram with a stream register** for route A, closing C, N, Na, Cl and water per tonne and carrying
NCl3, dissolved TCCA, other dissolved chlorine species and wash water as explicit ranges. No balanced PFD, inventory or 3D follows automatically.

1. Acceptance of this brief, the TCCA choice and the capacity by a person.
2. A second plant source to settle the yield conflict in [1].
3. First-stage pH, with a specialist review of NCl3 formation, purge rate and scrubber destruction.
4. TCCA and cyanuric acid solubility in cold NaCl brine, and a brine analysis by chlorine species.
5. Heat of reaction by calorimetry or from formation enthalpies.
6. Cyanuric acid grade, and an open inventory for it.
7. Brine outlet: discharge limits, or return to electrolysis.
8. Compaction, sieve cut, recycle, bag size and storage quantity.

## Sources and read status

All accessed 2026-12-27. Patents were read as Google Patents text, which contains scanning errors, and not checked against page
images. Facts are used in our own form. Nothing here implies freedom to operate.

1. [US 5 039 800](https://patents.google.com/patent/US5039800A/en), 1991, two-stage TCCA process. Description, examples 1–2 and claims read.
2. [US 4 395 548](https://patents.google.com/patent/US4395548A/en), FMC, 1983, NaDCC and TCCA in sequence. Description and experiments 1–4 read.
3. [CA 1 048 501](https://patents.google.com/patent/CA1048501A/en), 1979, flash drying of TCCA. Description, examples and claims read.
4. [US 3 951 972](https://patents.google.com/patent/US3951972A/en), Monsanto, 1976, flash drying of NaDCC hydrates. Description and examples 1–3 read.
5. [US 3 803 144](https://patents.google.com/patent/US3803144A/en), FMC, 1974, NaDCC dihydrate. Description, example and claims read. Poor scan.
6. [US 4 260 752](https://patents.google.com/patent/US4260752A/en), 1981, stirred chlorination. Description, examples 1–4 and claims read.
7. US Chemical Safety Board, [Bio-Lab Lake Charles investigation report](https://www.csb.gov/assets/1/6/BioLab_Investigation_Report_2023-4-24.pdf),
   24 April 2023. PDF pp. 6, 13–14 (§1.2) and 46 (§4.3.1.4) read.
8. [US 4 087 607](https://patents.google.com/patent/US4087607A/en), 1978, NCl3 monitoring. Description and claims read.
9. [US 7 999 118](https://patents.google.com/patent/US7999118B2/en), N-halogenated hydantoins. Background and start of the summary read.
10. [US 4 087 608](https://patents.google.com/patent/US4087608A/en), Monsanto, 1978, crystal modifiers. Description and examples 1–3 read.
11. [US 12 325 648](https://patents.google.com/patent/US12325648B2/en), tablet compositions. Tablet preparation passages read only.
12. ILO/WHO [ICSC 1675](https://www.inchem.org/documents/icsc/icsc/eics1675.htm), trichloroisocyanuric acid, April 2007. Read in full.
13. [US 3 835 136](https://patents.google.com/patent/US3835136A/en), Olin, 1974, chlorine and cyanuric acid recovery. Description read in part.
14. [US 3 534 033](https://patents.google.com/patent/US3534033A/en), 1970, two-stage pH control. Background, reference tests 1–4 and
    examples 1, 6 and 7 read. Table digits are damaged in the scan, so only values stated in the text are used.
15. US Chemical Safety Board, [Bio-Lab Conyers final report](https://www.csb.gov/assets/1/6/Bio-Lab_Report__PUBLIC_RECORD_COPY_.pdf) and
    [release of 21 July 2026](https://csb.gov/csb-releases-bio-lab-conyers-final-investigation-report/). Release read. Report PDF pp. 15–19, 28 and 34–35 read.
16. US Chemical Safety Board, [Optima Belle investigation report](https://www.csb.gov/assets/1/6/optima_report_for_publication.pdf), 2023.
    PDF pp. 8, 18 (§1.4–1.5) and 33–34 (§3.1.1) read, others searched for temperatures only.

Pointer only: [Ullmann's, Chloroamines](https://doi.org/10.1002/14356007.a06_553), original edition. #1576 reports §§2, 5.1, 5.2, 6 and 7, pp. 713–717. Licensed and **not
read here**. No value was taken from it. US International Trade Commission reports on these products blocked automated access and were not read.
They are the first place to look for an open description of the US industry.
