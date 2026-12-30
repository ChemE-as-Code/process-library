# Polyphenylene ether: 2,6-xylenol to dried base resin

**Unreviewed discovery brief** for
[#807](https://github.com/ChemE-as-Code/process-library/issues/807) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID is reserved.
Calculation maturity and review: **not assessed**.

**Recommendation.** Model poly(2,6-dimethyl-1,4-phenylene ether) (PPE, also sold as PPO) made in
toluene with a copper-amine catalyst and oxygen, then precipitated with methanol. The polymer
chemistry is simple. The two solvent loops and the oxygen in contact with toluene vapour decide the
design.

**ASSUMED** marks our own choices. *Calculated* values follow from the arithmetic shown here.
Numbers in brackets point to the [sources](#sources).

## Boundary and functional unit

**Functional unit: 1 t of dried, unfilled PPE homopolymer powder at the plant gate.** The grade is
a general-purpose resin for later blending, intrinsic viscosity 0.40 dl/g in chloroform at 25 °C
(ASSUMED; a BASF patent covers 0.4 to 1.0 dl/g [4]). The balance counts the powder as pure polymer.

| Inside | Outside |
|---|---|
| Catalyst preparation, oxidative coupling, copper removal | 2,6-xylenol production |
| Concentration, precipitation, washing, drying | Oxygen, nitrogen, toluene and methanol production |
| Toluene and methanol recovery; vent and copper-bearing water up to treatment | Waste treatment itself |
| Powder discharge from the dryer | **Compounding into PPE/polystyrene and PPE/polyamide blends**, and PPE oligomers |

Powder at the dryer is the gate because the reference recipe ends there. A pelletised base resin
would add an extruder to this boundary. Blending is a separate process with its own functional
unit, even when it runs on the same site. A tonne of commercial "modified PPE" is therefore not a
tonne of this product.

## Industrial evidence

| Site | What the source shows | Limit |
|---|---|---|
| Bergen op Zoom, NL (SABIC) | A 2019 release announces the restart of a plant for PPE, the base resin of the NORYL line, with a ramp-up during 2020 [9]. The site page describes chemical plants that supply separate compounding plants, and lists NORYL among the products [10]. | Neither gives PPE tonnage, solvent or flowsheet. Completion of the restart was not verified. |
| Ruicheng and Nantong, CN (Bluestar) | The company reports 20,000 t/a and 30,000 t/a of PPE, 50,000 t/a in total [11]. | Company statement; no process details. |

These sources prove that base resin is made commercially. They do **not** show that either plant
uses the reference recipe below.

## Routes

All rows use the same reaction: oxidative coupling of 2,6-xylenol (2,6-dimethylphenol) with oxygen
over a copper-amine complex.

| Option | Solvent and recovery | Evidence | Use here |
|---|---|---|---|
| **A. Toluene, concentrate, then methanol** | Good solvent toluene. Flash to 38 wt% polymer, then add 2 kg methanol per kg solution | General Electric pilot recipe; the same patent runs comparison batches in a 19,000 l manufacturing-scale reactor [1] | **Reference case** |
| B. Toluene, methanol without a stated concentration step | 6.5 kg toluene per kg monomer, then 1.5 kg methanol per kg toluene. Water splits the filtrate; methanol is distilled from the aqueous phase | Mitsubishi Gas Chemical, 200 kg monomer batch [2] | Source for the recovery loop; dilute comparison case |
| C. Toluene, wet acetone | Acetone and toluene are separated by distillation, without added water | General Electric estimates about 40% of the energy per kg of antisolvent compared with methanol [3] | Energy variant; no plant evidence found |
| D. Ethylbenzene or toluene, staged reactors | Jet reactor followed by a stirred reactor, batch or continuous | BASF patent [4] | Reactor variant |
| E. Pressurised reactor, dilute oxygen | Gas below about 12 vol% oxygen, sparged at raised pressure | Asahi Kasei and Mitsubishi Gas Chemical patent [5] | Safety variant |
| F. Chloroform and methanol (9:1 by volume) | Laboratory solvent for catalyst screening | Open-access paper [8] | Excluded: chlorinated solvent, laboratory only |

**Why A.** It gives masses for the reactor, catalyst, chelant and precipitation in one recipe, and
its concentration step cuts the methanol duty. Its limits are clear: it describes a batch of about
190 kg for a **copolymer** with 18 wt% 2,3,6-trimethylphenol. The patent's 190 l pilot batches use a
similar procedure. Applying these mass ratios to the homopolymer is ASSUMED.

### Reference sequence

1. **Couple.** Dissolve copper(I) oxide in hydrobromic acid and add the amines
   (N,N′-di-tert-butylethylenediamine, di-n-butylamine and dimethyl-n-butylamine). Feed most of the
   monomer gradually. The pilot batch warmed from 29 to 55 °C [1]. The reaction is exothermic and
   needs cooling.
2. **Stop and remove copper.** Cut the oxygen. Contact the solution with aqueous nitrilotriacetic
   acid (NTA) and separate the water phase in a centrifuge [1].
3. **Concentrate.** Flash toluene at atmospheric pressure to 38 wt% polymer [1].
4. **Precipitate.** Mix the hot solution with cool methanol, the poor solvent [1].
5. **Wash and dry.** Filter, reslurry in methanol, centrifuge and dry [1].
6. **Recover solvents.** Add water to the mother liquor. Toluene separates as its own phase.
   Distil methanol from the water, drawing the amines off at mid-column and returning them to the
   phase split [2]. Distil the recycled toluene to keep monomer-derived odour compounds out of the
   resin [6].

## Stoichiometry and monomer demand

    n C8H10O + (n/2) O2 → (C8H8O)n + n H2O        C–O coupling, end groups neglected
    2 C8H10O + O2 → C16H16O2 + 2 H2O              C–C coupling to the diphenoquinone by-product

| Species | Formula | g/mol |
|---|---|---:|
| 2,6-Xylenol | C₈H₁₀O | 122.167 |
| Repeat unit | C₈H₈O | 120.151 |
| Oxygen | O₂ | 31.998 |
| Water | H₂O | 18.015 |
| 3,3′,5,5′-Tetramethyl-4,4′-diphenoquinone | C₁₆H₁₆O₂ | 240.302 |

Mass check per repeat unit: 122.167 + 15.999 = 120.151 + 18.015 = 138.166 g.

**Theoretical demand, per kg of polymer** (*Calculated*):

- monomer: 122.167 / 120.151 = **1.0168 kg**
- oxygen: 15.999 / 120.151 = 0.1332 kg
- water formed: 18.015 / 120.151 = 0.1499 kg

**Yield basis**

- Monomer conversion: 99.5%, ASSUMED.
- Monomer lost to diphenoquinone: 0.7%. The BASF patent claims less than this, based on phenol fed
  [4]; we use the limit.
- Isolated yield: **97.0% of theory, ASSUMED**. A Nan Ya patent reports 98.3% for a 15 g homopolymer
  run in toluene [7]. We take a lower figure for losses in filtration, washing and drying.

| Isolated yield | 2,6-Xylenol, kg/t |
|---|---:|
| 100% (theory) | 1,016.8 |
| 98.3% (laboratory [7]) | 1,034.4 |
| **97.0% (base)** | **1,048.2** |
| 95.0% | 1,070.3 |

## Screening balance per tonne of dried resin

Monomer fed is 1,000 / 120.151 / 0.970 = 8.5803 kmol, or 1,048.2 kg.

| In | kg | Out | kg |
|---|---:|---|---:|
| 2,6-Xylenol | 1,048.2 | **PPE powder** | **1,000.0** |
| Oxygen | 143.8 | Polymer lost as fines and dissolved chains | 18.6 |
| Nitrogen | 167.0 | Diphenoquinone | 7.2 |
| Toluene make-up | 16.8 | Unreacted 2,6-xylenol | 5.2 |
| Methanol make-up | 26.8 | Water of reaction | 153.8 |
| Catalyst, amine and chelant make-up | 56.7 | Oxygen in vent | 7.2 |
| | | Nitrogen in vent | 167.0 |
| | | Toluene lost | 16.8 |
| | | Methanol lost | 26.8 |
| | | Spent catalyst, amines and chelant | 56.7 |
| **Total** | **1,459.3** | **Total** | **1,459.3** |

**Closure: 0.0 kg, inside the 1% target.** Inert and make-up streams leave as they enter, so they
close by construction. The real test is the reaction part: 1,048.2 + 136.6 = 1,184.8 kg in, and
1,000.0 + 18.6 + 7.2 + 5.2 + 153.8 = 1,184.8 kg out. A closed balance does not validate the ASSUMED
yield or losses.

**Arithmetic**

- *Polymer formed:* 8.5803 × (0.995 − 0.007) × 120.151 = 1,018.6 kg, so 18.6 kg is lost.
- *Diphenoquinone:* 8.5803 × 0.007 / 2 × 240.302 = 7.2 kg. All of it is sent to waste here. Some can
  instead end up in the polymer; the GE patent describes 0.3 to 2.0 wt% [1].
- *Unreacted monomer:* 8.5803 × 0.005 × 122.167 = 5.2 kg.
- *Water:* 8.5803 × 0.995 × 18.015 = 153.8 kg. Both reactions form one water per monomer.
- *Oxygen reacted:* 8.5803 × 0.995 / 2 × 31.998 = 136.6 kg. *Fed:* 136.6 / 0.95 = 143.8 kg. The BASF
  patent aims for more than 95% uptake [4].
- *Nitrogen:* 61.3 l/min for 46.2 l/min of oxygen in the pilot [1]. Applied to our oxygen feed:
  143.8 / 31.998 × 61.3 / 46.2 × 28.014 = 167.0 kg.

### Solvent loops

| Quantity, kg/t resin | Arithmetic | Case A | Case B recipe [2] |
|---|---|---:|---:|
| Toluene in the reactor | A: 1,048.2 × 140.06 / 43.583. B: 1,048.2 × 6.5 | 3,369 | 6,813 |
| Toluene flashed before precipitation | 3,369 − 0.62 × 2,680 | 1,707 | none stated |
| Methanol for precipitation | A: 2 × 1,018.6 / 0.38. B: 6,813 × 1.5 | 5,361 | 10,220 |

The make-up assumes a **0.5% loss per pass, ASSUMED**, for each solvent: 0.005 × 3,369 = 16.8 kg and
0.005 × 5,361 = 26.8 kg. No open plant figure was found. Each extra 0.5 percentage point adds the
same amounts again. Methanol for the wash and water for the phase split are not quantified in the
sources used, so they are missing from the table.

**Energy signal.** Evaporating the methanol of case A once takes 5,361 kg × 1.10 MJ/kg = 5.9 GJ/t
resin. Case B needs 11.2 GJ/t on the same basis. The latent heat is 35.21 kJ/mol at the boiling
point [12]. These figures cover one evaporation only, without reflux, wash methanol, heat recovery
or toluene. They are not a steam demand, but they show why polymer concentration before
precipitation is the first design variable.

### Catalyst and chelant

Pilot charges [1] scaled by 1,048.2 / 43.583 kg monomer:

| Material | Pilot charge, kg | Charge, kg/t | Make-up, kg/t | Basis for make-up |
|---|---:|---:|---:|---|
| Copper(I) oxide | 0.027 | 0.65 | 0.65 | Once through, ASSUMED |
| Hydrobromic acid, 48% | 0.423 | 10.17 | 10.17 | Once through, ASSUMED |
| N,N′-Di-tert-butylethylenediamine | 0.119 | 2.86 | 2.86 | Once through, ASSUMED |
| Di-n-butylamine | 1.616 | 38.87 | 7.77 | 80% recycled, ASSUMED |
| Dimethyl-n-butylamine | 2.675 | 64.34 | 12.87 | 80% recycled, ASSUMED |
| Quaternary ammonium surfactant | 0.059 | 1.42 | 1.42 | Once through, ASSUMED |
| NTA solution, 60% | 0.871 | 20.95 | 20.95 | Once through, ASSUMED |
| **Total make-up** | | | **56.7** | |

The copper amounts to 0.58 kg/t resin. Nearly all of it leaves in the aqueous chelate: a SABIC patent
reports 0.5 to 5 ppm copper in one isolated resin [13], or at most 0.005 kg/t. Copper recovery from
this water is an open question. Some amine also binds to the polymer, which the balance ignores.

## Oxygen and solvent flammability

Oxygen meets a flammable solvent in the same vessel, so the headspace can become explosive. This is
the main hazard of the process. The patents use different answers:

- Keep oxygen below the limiting concentration for the solvent. One patent uses 9.9% for toluene and
  labels it w/w, so check the basis before using it [7].
- Feed gas with at most 11.6 vol% oxygen, or purge the headspace with nitrogen above that [5].
- Measure oxygen in the vent and add nitrogen, or cut oxygen, before the limit is reached [4].

At 95% uptake, our balance gives about 3.6 vol% oxygen in the dry vent, before solvent vapour. That
is an average at steady uptake, **not a safety case**. If the reaction stalls, oxygen breaks through
unreacted: the same feeds would then give 43 vol%. The nitrogen also carries toluene out, so a lower
oxygen limit raises the vent-treatment load. A design needs measured flammability data at process
conditions, an independent oxygen trip, static-electricity control and a study of loss of cooling.
Methanol handling and dust from the dried powder need their own review.

## Links to the library

| Input | Status |
|---|---|
| **2,6-Xylenol** | **Gap.** No library process makes it, so no link is drawn. #933 (cresols and xylenols) is the place to resolve it. |
| Oxygen, nitrogen | [asu-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/DESIGN.md) is a possible source; pressure and purity are not matched yet. |
| Methanol | [methanol-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/methanol-1/DESIGN.md) is a possible source for make-up. |
| Toluene, amines, NTA, hydrobromic acid, copper(I) oxide | No link is proposed here. |

The monomer dominates the feed, so a cradle-to-gate result is not possible until the gap closes. Do
not replace it with phenol, cresol or a mixed xylenol dataset. Cresol content also matters: BASF
prefers less than 0.05 wt% o-cresol and less than 0.01 wt% p-cresol in the monomer [4].

Downstream, [high-impact-polystyrene-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/high-impact-polystyrene-1/DESIGN.md)
could supply a later blending process. It is not an input here.

## Sources

Read on 2026-12-28. Facts are restated in our own words, and nothing is reproduced. Patents were read
as machine-read text on Google Patents: free to read, no open licence assumed. Citing a patent says
nothing about freedom to operate.

1. General Electric, [US 6,437,084 B1](https://patents.google.com/patent/US6437084B1/en), Example 1,
   Example 27 and comparative examples, by-product passage. Pilot recipe for the copolymer.
2. Mitsubishi Gas Chemical, [EP 1 207 175 A1](https://patents.google.com/patent/EP1207175A1/en),
   description and Example 1. The distillation tables were not available in the text read.
3. General Electric, [US 4,088,634 A](https://patents.google.com/patent/US4088634A/en), background,
   summary and selected examples. The energy figure is the patent's own estimate.
4. BASF, [US 4,696,996 A](https://patents.google.com/patent/US4696996A/en), description.
5. Asahi Kasei and Mitsubishi Gas Chemical,
   [US 6,489,439 B2](https://patents.google.com/patent/US6489439B2/en), oxygen and pressure passages.
6. General Electric, [US 4,906,700 A](https://patents.google.com/patent/US4906700A/en), toluene
   recycle passages.
7. Nan Ya Plastics, [US 9,156,944 B2](https://patents.google.com/patent/US9156944B2/en), safety
   passages and results table. Laboratory scale.
8. Kim et al., Polymers (2018),
   [PMC6415001](https://pmc.ncbi.nlm.nih.gov/articles/PMC6415001), abstract, introduction and
   materials. Open access, CC BY 4.0.
9. SABIC, [press release of 14 February 2019](https://www.pressreleasefinder.com/SABIC/SABICPR381/en/).
   Public web page, all rights reserved.
10. SABIC, [Bergen op Zoom site profile](https://www.sabic-bergenopzoom.nl/nl/sabic-bergen-op-zoom/profiel-site-bergen-op-zoom)
    (Dutch). Public web page, all rights reserved.
11. ChemChina, [Nantong Xingchen PPE plant](https://www.chemchina.com/zghgen/news/ases/2024/10/I1294347092247969792.html).
    Public web page, all rights reserved.
12. NIST Chemistry WebBook, [methanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67561&Mask=4),
    enthalpy of vaporisation at the boiling point (Majer and Svoboda, 1985). Free to read; one value
    used.
13. SABIC, [US 8,507,636 B2](https://patents.google.com/patent/US8507636B2/en), copper content of the
    isolated resin. A high-molar-mass grade, not our reference grade.

Leads not read for this brief: Ullmann,
[Poly(Phenylene Oxides)](https://doi.org/10.1002/14356007.a21_605) and
[Cresols and Xylenols](https://doi.org/10.1002/14356007.a08_025), both subscription. The issue
records their scope. No value from them or from a licensed database is used here.

## What a Tier 1 entry still needs

1. **Agreement on scope:** homopolymer grade, plant capacity, site, and powder or pellets at the gate.
2. **A monomer source:** a 2,6-xylenol process or an openly licensed dataset, with its cresol limits.
3. **A homopolymer recipe at pilot scale or larger**, with isolated yield, to replace the copolymer
   ratios and the 97% assumption.
4. **Solvent data:** measured toluene and methanol losses, wash ratio, split water, and residual
   solvent in the resin.
5. **Phase equilibrium** for toluene, methanol, water and the amines, then a converged recovery
   section with steam, power and cooling. The 5.9 GJ/t above must not stand in for it.
6. **Heat of reaction.** No value was found in the sources read. It sets reactor cooling.
7. **Waste and emissions:** fate of copper, bromide, NTA, amines and diphenoquinone; vent treatment.
8. **A reviewed oxygen safety concept** with sourced flammability limits.
