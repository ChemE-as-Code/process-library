# Toluidines: o-toluidine from toluene, with the para isomer as co-product

[Issue #1261](https://github.com/ChemE-as-Code/process-library/issues/1261) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · maturity and review *not assessed*.

**Recommendation: model one plant that nitrates toluene, distils the nitrotoluene isomers and hydrogenates the two
isolated cuts, ortho and para, separately in the vapour phase. The meta isomer is not hydrogenated: it leaves in the mixed
nitrotoluene cut. Use o-toluidine as the reference product.**

**Main findings**

- **All three isomers have a named producer.** Lanxess says it supplies o-, m- and p-toluidine from its own nitrotoluenes,
  made at Leverkusen [1]. It does not publish its reactor type, so **deployment of the configuration selected here stays
  unverified**.
- **The isomers cannot be made independently.** One tonne of o-toluidine comes with about 0.50 t of p-toluidine, 0.34 t of a
  mixed nitrotoluene cut, which holds all the meta isomer in this balance, 19 kg of dinitrocresols (as free acid) in the
  wash water and 5 kg of DNT in the column bottoms.
- **Feed demand is about 1.60 t of toluene and 1.08 t of nitric acid** (as 100% HNO₃) per tonne of o-toluidine, before
  allocation.
- **Nitration temperature barely moves the split.** The ortho share stays between 58% and 60% from 25 to 110 °C.
- **Isomer distillation is the largest heat demand estimated here**, about 7.6 GJ per tonne; final amine distillation is
  still **OPEN**. It is also the step where a real plant exploded [7].
- **Of the three, only o-toluidine is classified as a known human carcinogen** [8, 9]. Classifications differ between isomers
  and must not be transferred.

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Numbers in brackets
refer to the [source register](#source-register). Patent locations are column:line. MNT means mononitrotoluene (all
isomers), DNT dinitrotoluene.

## The three isomers

| | o-Toluidine | m-Toluidine | p-Toluidine |
| --- | --- | --- | --- |
| CAS number | 95-53-4 | 108-44-1 | 106-49-0 |
| Made from | 2-Nitrotoluene, 88-72-2 | 3-Nitrotoluene, 99-08-1 | 4-Nitrotoluene, 99-99-0 |
| Main uses | Herbicide intermediate 6-ethyl-o-toluidine, rubber chemicals, dyes [8, pp. 7–9] | Agrochemicals, dyes, pigments, octane additive [1, m-toluidine page] | Dyes and pigments [2; 10, industrial use file] |
| Named producer | Lanxess, Leverkusen [1]; Aarti, India, by hydrogenation [2] | Lanxess [1] | Lanxess [1]; Aarti, by hydrogenation [2] |
| US manufacture plus imports, 2023 [10] | 55–70 million lb (24.9–31.8 kt) | 0.55–1.0 million lb (0.25–0.45 kt) | 1.0–8.5 million lb (0.45–3.9 kt) |
| Share of nitration product [3, 8:15–18] | 58.3% | 6.0% | 35.7% |
| Melting point of the amine [11] | −20 °C | −30 °C | 44 °C |

- **The US volumes are not US production.** The field adds manufacture and imports [10, dictionary, p. 2]. The US National
  Toxicology Program found no US producer of o-toluidine in 2014 [8, p. 7].
- **Meta is scarce for a chemical reason.** Nitration gives only 4–6% of it [3, 7:14–16]. A plant that wants m-toluidine as its main
  product needs another route, see [amination of cresols](#other-routes).
- **Aarti's chain** runs from toluene through all three nitrotoluenes to o-, m- and p-toluidine. A 2018 company presentation
  gives a design capacity of 30,000 t/a of nitrotoluenes and shows some of the chain as still under construction
  [12, slides 18–19]. Which toluidines ran then is **OPEN**.

## Product and functional unit

**Functional unit: 1,000 kg of liquid o-toluidine at 99.5% (995 kg of o-toluidine), at the plant gate before packing.**

- **Purity:** a supplier sells o-toluidine at 99.5% minimum assay [13]. Reading this as mass per cent is **ASSUMED**. The
  producer's own specification, including the limits for the other isomers, is **OPEN**.
- **Co-product:** p-toluidine, also taken as 99.5% (**ASSUMED**).
- **Mixed cut:** nitrotoluenes that leave the isomer columns as neither pure ortho nor pure para. It is not hydrogenated in
  the reference case.

**Why ortho is the reference:** it is the largest isomer in the nitration and has the largest US volume.

## Boundary and process chain

- **In:** toluene, nitric acid, sulfuric acid make-up, hydrogen, caustic, water, utilities.
- **Out:** o-toluidine, p-toluidine, mixed nitrotoluene cut, a DNT-rich column-bottoms residue, wash water carrying the
  dinitrocresols as their sodium salts, other wastewater, vents, spent catalyst.
- **Outside:** feed production, final wastewater treatment, burning of residues, derivatives, packing.

| Step inside the gate | What happens | Known conditions |
| --- | --- | --- |
| 1. Nitration | Toluene in excess reacts with mixed acid, without cooling | Feed at 85 °C, end at 110.5 °C after 105 s; 1.1 mol toluene per mol HNO₃ [3, 7:65–8:10] |
| 2. Acid loop | Spent acid is concentrated under vacuum and returned | Flash at 40–60 mbar in the patent's typical cases [3, 6:1–7]; returned acid at 66.5–70% H₂SO₄ [4, 6:37–39] |
| 3. Washing | Acid traces are washed out with water, then the dinitrocresols with dilute sodium hydroxide or sodium carbonate | They pass virtually fully into the water as sodium nitrocresolates, and are taken out before the isomer separation [14, 1:28–52]. A sodium wash is the reference case (**ASSUMED**); [14] also allows ammonia, which gives ammonium salts |
| 4. Toluene stripping | Unreacted toluene goes back to step 1 | A stripper before three isomer columns is described at Pascagoula [7, p. 16] |
| 5. First isomer column | Ortho product drawn as a cooled **liquid** from the internal condenser at the top; toluene and non-condensables leave separately as the overhead vapour, to the vacuum system | 70 trays, feed to tray 37, 21 mmHg at the top, 207 mmHg and 188 °C at the bottom [5, 3:66–75 and 4:3–13] |
| 6. Second isomer column | Mixed isomers overhead, pure para as a side stream, DNT in the bottoms | Same pressures, 194 °C at the bottom [5, 4:30–35] |
| 7. Hydrogenation of the ortho and the para cut, one campaign or reactor per cut | Vapour phase over palladium, vanadium and lead on alumina | 260–280 °C, 6 mol H₂ per mol nitro compound, 0.6 kg/h per litre of catalyst [6, 9:14–25] |
| 8. Work-up | Condensing, water separation, drying, vacuum distillation | **OPEN**; `aniline-1` is the template |

Pressure in step 7 is **OPEN**. The loading and hydrogen ratio were measured with nitrobenzene; the patent then fed
each nitrotoluene in its place, at a rate it does not give as a number [6, 9:62–64].

**The ortho cut is not toluene-free.** In the patent's run the liquid draw is 97.6% o-nitrotoluene and 2.4% toluene; its
purity is given as about 100% *with respect to the other isomers, excluding water and toluene* [5, 5:11–14]. The vapour
vented from the top is mostly toluene, 75.6% against 24.4% o-nitrotoluene, and is small: 41 lb/h against 1,521 lb/h of
product on a 2,550 lb/h feed [5, 4:10–20 and first table]. The patent treats 2–3% toluene in the ortho product as harmless
when that product goes to hydrogenation, because toluene is added there anyway for stripping and decanting [5, 3:45–74].
The ortho recovery used below, 97.7%, is the recovery into that liquid draw [5, 5:4–6].

**Why vapour-phase hydrogenation?** The US National Toxicology Program calls it the most common method for o-toluidine
today [8, p. 10], and one patent ran all three isomers under the same conditions:

| Isomer hydrogenated [6] | Hours until conversion fell to 99.5% | After regeneration with ammonia | Location |
| --- | ---: | ---: | --- |
| Ortho | 520 | 795 | 9:59–10:2 |
| Meta | 605 | 940 | 10:36–47 |
| Para | 730 | 1,045 | 10:13–24 |

The meta row is evidence that the same catalyst and conditions would serve a third line. **No meta is hydrogenated in the
reference case**, because no pure 3-nitrotoluene is isolated: it leaves with the mixed cut.

**The weak point is the nitration.** The balance uses an adiabatic laboratory run because it reports every main component.
The same patent says industry nitrates toluene isothermally, at 20–60 °C [3, 1:17–18]. Whether any plant now runs the
adiabatic version is **OPEN**.

## Reactions

| | Reaction | Heat at 298 K, *calculated* |
| --- | --- | --- |
| R1 | C₇H₈ + HNO₃ → C₇H₇NO₂ + H₂O | −134 (ortho), −156 (meta), −172 kJ/mol (para, solid product) |
| R2 | C₇H₇NO₂ + 3 H₂ → C₇H₉N + 2 H₂O | −568 (ortho), −548 (meta), −547 kJ/mol (para, solid to solid) |

- **Basis:** pure compounds, liquid unless stated, liquid water. Formation enthalpies in kJ/mol are the CRC set in
  `chemicals` [11]: toluene 12.4, nitric acid −174.1, water −285.8; nitrotoluenes −9.7 (o), −31.5 (m), −48.1 (p, solid);
  toluidines −6.3 (o), −8.1 (m), −23.5 (p, solid).
- **In real mixed acid, R1 releases less.** The temperature rise of the patent run gives about 112 kJ/mol: 1,100.9 g heated
  by 25.5 K for 0.5 mol of HNO₃, with an **ASSUMED** heat capacity of 2.0 kJ/(kg K). `nitrobenzene-1` uses 117 kJ/mol for
  benzene.
- **Side reactions:** second nitration to DNT, and oxidation to nitrocresols and benzoic acids [4, 5:1–8].

**Theoretical demand per 1,000 kg of pure o-toluidine,** as if only ortho formed (*calculated*): toluene 859.9 kg, nitric
acid 588.1 kg, hydrogen 56.4 kg; 1,279.8 kg of 2-nitrotoluene as intermediate and 504.4 kg of water.

## Material balance

### Basis

| Input | Value | Source |
| --- | ---: | --- |
| Isomer split, o / m / p | 58.28 / 6.02 / 35.70% | Example 1 [3, 8:15–18]: mixed acid with 3.0% HNO₃, 65.5% H₂SO₄ and 31.5% water, 85 to 110.5 °C |
| MNT yield on nitric acid | 97.2 mol% | The same example [3, 8:23–24], recalculated from its masses |
| MNT yield on toluene consumed | 96.6 mol% | *Calculated* from the same example: 0.55 mol charged, 4.30 g recovered |
| Ortho recovered in distillation | 97.7% | [5, 5:4–6] |
| Para recovered in distillation | 79% | End of the run; 70% at its start [5, 5:6–9] |
| Selectivity of hydrogenation, ortho and para | 99.5% | Lower end of the 99.5–100% stated for fresh catalyst [6, 9:27–28 and 9:64–66; 10:17–20] |
| Amine recovered in final purification | 98% | **ASSUMED**; no yield found |
| Unreacted toluene | All recycled, including the 2.4% that leaves with the ortho cut [5, first table] and returns from the hydrogenation work-up | **ASSUMED** |
| DNT and dinitrocresols formed | 2,043 and 8,280 ppm on MNT, the cresols as free acid | *Calculated* from the analysis of Example 1 [3, 8:19–22], taken in the organic phase before the wash |
| MNT lost in washing | None | **ASSUMED**; real loss **OPEN** |

Molar masses in g/mol, from `chemicals` [11]: toluene 92.138, nitric acid 63.013, MNT 137.136, toluidine 107.153, hydrogen
2.016, water 18.015.

### Arithmetic

1. o-Toluidine in the product: 995 / 107.153 = 9.286 kmol.
2. 2-Nitrotoluene to hydrogenation: 9.286 / (0.995 × 0.98) = 9.523 kmol. Before distillation: 9.523 / 0.977 = 9.747 kmol.
3. All MNT: 9.747 / 0.5828 = 16.725 kmol = 2,293.6 kg, with 1.007 kmol of meta and 5.971 kmol of para.
4. Toluene consumed: 16.725 / 0.9661 = 17.312 kmol. Nitric acid: 16.725 / 0.9725 = 17.198 kmol.
5. 4-Nitrotoluene to hydrogenation: 0.79 × 5.971 = 4.717 kmol, giving 4.717 × 0.995 × 0.98 = 4.599 kmol of p-toluidine.
6. Hydrogen: 3 × (9.523 + 4.717) = 42.72 kmol.

Unrounded values are carried through.

### Reference case, per 1,000 kg of o-toluidine product

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Toluene consumed | 1,595.1 | **o-Toluidine** (in 1,000 kg of product) | **995.0** |
| Nitric acid, as 100% | 1,083.7 | p-Toluidine (in 495.3 kg of product) | 492.8 |
| Hydrogen reacted | 86.1 | Mixed nitrotoluene cut, MNT isomers only | 340.8 |
| | | DNT, to the bottoms of the second isomer column | 4.7 |
| | | Dinitrocresols, to the alkaline wash water, as free acid | 19.0 |
| | | Water from nitration, from MNT only | 301.3 |
| | | Water from hydrogenation | 513.1 |
| | | Amine lost, including product impurities | 38.0 |
| **Total** | **2,764.9** | **Total** | **2,704.7** |
| | | **Residual, in − out** | **60.2** |

**The mixed cut** holds 138.1 kg of meta, 171.9 kg of para and 30.7 kg of ortho (rounded separately). It is MNT only. If all
the meta were isolated and hydrogenated like the others, it would give at most 105 kg of m-toluidine. The yield of that extra
separation is **OPEN**.

**The two dinitro by-products leave by different doors**, 4.7 kg of DNT and 19.0 kg of dinitrocresols, both scaled from the
analysis of Example 1 [3, 8:19–22], which measures them in the organic phase before any wash:

- **The dinitrocresols go out with the alkaline wash, in step 3.** They are acidic, so a dilute alkali converts them
  virtually fully into the aqueous phase as their salts, and taking them out before the isomer separation is called
  necessary [14, 1:28–52]. That wash water is the subject of the whole of [14]. **The reference case washes with sodium
  hydroxide or sodium carbonate** (**ASSUMED**), which is what makes them *sodium* nitrocresolates. [14] offers ammonia as
  a third option; that would give ammonium nitrocresolates instead, and a wastewater carrying a nitrogen load rather than a
  sodium one, which is a design choice with consequences downstream. Either salt suits the recovery in [14], which
  re-acidifies the water to pH 3 or below before extracting.
- **The DNT is not acidic and stays in the organic phase.** It reaches the columns, where it concentrates in the bottoms; the
  patent dilutes those bottoms with para isomer to keep DNT near 10% [5, 2:51–60], and its first-pass bottoms are 0.9% DNT
  [5, first table].

**How much nitrocresol survives the wash is OPEN**, and the two sources disagree in emphasis: [14] says virtually all of it
goes into the water, while [5, 5:27–32] warns that crude from a direct nitration plant often still carries small amounts of
nitrophenols, which act as explosive sensitizers in the column. The base case above sends all of the dinitrocresols to the
wash water. The mass balance is unaffected either way, since both doors are inside the gate; **the hazard review is not**,
because any surviving share ends up in the hot column base. Each kilogram is counted once, in the table above, and none of it
appears again in the residual below.

**The 19.0 kg is free dinitrocresol, not salt.** It is what the nitration made, which is what the gap in the feeds has to
pay for; the neutralising reagent is not in it, and neither is the sodium it brings. Counting the wash would add 3.8 kg of
NaOH to the inputs and take out 21.1 kg of sodium nitrocresolate plus 1.7 kg of water, which balances in its own right
(*calculated*, 1 mol of NaOH per mol; 5.1 kg of soda ash would do the same job and release 2.1 kg of CO₂). The balance
leaves out both sides of that, as it does the rest of the wash: the caustic needed for the residual mineral acid, which is
the larger demand, is **OPEN**, so a partial figure would mislead more than it informs.

### What the residual holds

The nitration consumes 0.587 kmol of toluene (54.1 kg) and 0.473 kmol of nitric acid (29.8 kg) that do not leave as isolated
MNT. Of that gap, 23.7 kg leaves as the two dinitro by-products already listed, so the closure line of the table is 60.2 kg.

**The gap has to be shared out element by element, and nitric acid is what runs out first.** Every candidate fate takes one
mole of toluene, but a different number of moles of nitric acid, so the acid column decides how much of each can have formed:

| Fate | kmol | HNO₃ per mol | HNO₃, kmol | Toluene, kmol |
| --- | ---: | ---: | ---: | ---: |
| Dinitrotoluene, 2,043 ppm on MNT, 4.7 kg | 0.026 | 2 | 0.051 | 0.026 |
| Dinitrocresols, 8,280 ppm on MNT, 19.0 kg of free acid | 0.096 | 3 (**ASSUMED**) | 0.288 | 0.096 |
| MNT dissolved in the spent acid, **what the remaining acid allows** | 0.134 | 1 | 0.134 | 0.134 |
| **Assigned** | | | **0.473** | **0.256** |
| **In the gap** | | | **0.473** | **0.587** |
| **Toluene with no fate** | | | — | **0.331 (30.5 kg)** |

- **The acid, not the total mass, is the binding constraint.** Taking the patent's full "up to 2%" for the dissolved MNT
  [3, 8:24–26] would need 0.344 kmol of nitric acid on its own, and only 0.134 kmol is left after the dinitro by-products are
  paid for. The dissolved share this balance can support is **0.8%** of theory, 18.4 kg, and 1.3% (31.6 kg) if the cresols
  take 2 mol of acid rather than 3. The patent's 2% is an upper bound, and nothing here reaches it.
- **Agreeing on total mass would prove nothing here.** Fates can be chosen that add up to the 83.9 kg of the gap while
  calling for 13 kg more nitric acid than the nitration had left: the two sums match and the chemistry does not. Each element
  has to balance on its own. Here the acid column does, by construction, and the toluene column does not.
- **22 to 31 kg of toluene per tonne has no fate, and that is OPEN.** No acid remains to nitrate or oxidise it, so it is not
  a by-product of the kind analysed. The likelier reading is that the toluene input is wrong: "toluene consumed" rests on one
  recovered-toluene mass in a single laboratory run, and toluene also leaves dissolved in the spent acid and with the wash
  water, which this balance **ASSUMES** is recycled in full. A toluene balance around a real nitration would settle it.
- **Stoichiometry used** (*calculated*): 2 mol HNO₃ per mol of DNT; 3 per mol of dinitrocresol, two for the nitro groups and
  one as the oxidant, with nitrous acid as its product (**ASSUMED**; the patent gives no equation); 1 per mol of MNT.
- **The residual closes on this split, by construction.** 18.4 kg of dissolved MNT, 11.3 kg of water and nitrous acid
  released, and 30.5 kg of unplaced toluene come to the 60.2 kg of the table above. That is bookkeeping, not evidence.
- **The dissolved MNT may come back.** The patent says the portion held in the inorganic phase is recoverable by extraction
  or distillation [3, 8:24–26]. If the acid loop returns it, the yield rises and this part of the residual disappears.

**What closes and what does not:** hydrogenation and distillation close by construction, because losses are taken by
difference. The nitration gap is the one independent result, from measured masses, and it does **not** close: its acid side
is fully spoken for, its toluene side is 22–31 kg short of an explanation.

### Acid and water

| Per 1,000 kg of product, *calculated* | kg |
| --- | ---: |
| Nitric acid as 60% solution, the grade of `nitric-acid-1` | 1,806 |
| Water brought in with it | 722 |
| Water to evaporate from the spent acid (722 + 301) | 1,024 |
| Sulfuric acid circulating, as H₂SO₄ | 23,700 |
| Spent acid strength after reaction | 67.0% H₂SO₄ |
| Sulfuric acid make-up, total caustic, wash water | **OPEN**; of the caustic, 3.8 kg of NaOH is the dinitrocresol duty |

These lines scale Example 1: 688.2 g of H₂SO₄, 330.5 g of water and 31.5 g of HNO₃ gave 66.7 g of MNT [3, 7:65–8:18], so 1 g
there is 34.40 kg here.

**The loop needs a trace of unreacted nitric acid.** A second patent repeated the conditions of [3] with acid recycle. The acid
turned black after 2–3 hours, foamed and formed tar [4, 8:50–60 and column 9]. Stable runs kept 0.003–0.100% HNO₃ in the
spent acid, with 1.14–1.71 mol of toluene per mol of HNO₃ [4, 6:37–46]. A design should therefore take the yield and split
from [3] and the operating window from [4].

### Checks

- **Isomer split against a plant crude.** The distillation patent feeds MNT with 59.6% ortho, 4.1% meta and 33.3% para
  [5, 4:5–8], or 61.4 / 4.2 / 34.3% without toluene and DNT. The ortho share agrees within about 3 points. Its nitration
  conditions are not stated.
- **By-products against the recycle tests.** Example 1 gives about 2,040 ppm of DNT and 8,280 ppm of dinitrocresols on MNT.
  The twelve stable runs of [4, Table 1] give 687–2,776 ppm and 6,217–10,247 ppm of oxidation products.
- **First isomer column.** Its printed streams close for every component within 2 lb/h on a feed of 2,550 lb/h
  [5, 4:3–25 and first table]. The three outlets are the vented vapour, 41 lb/h; the ortho product liquid from the condenser,
  1,521 lb/h at 97.6% o-MNT; and 988 lb/h of bottoms at 86.1% para, 10.5% meta, 2.5% ortho and 0.9% DNT. *Calculated* from
  those, the ortho leaving in the vapour is 10 lb/h and the ortho in the product 1,485 lb/h, which is the 97.7% recovery the
  patent states.
- **Second isomer column.** Total mass closes, but components do not: ortho is 40.5 lb/h in and 173 out, meta 170 in and
  141 out, para 1,395 in and 1,292 out. The bottoms analysis is stated for the end of the run only [5, 4:73–5:4]. **This is
  why only the stated recoveries are used**, and why the split of the mixed cut between overhead and bottoms is **OPEN**.

## Sensitivity

Each row repeats the whole balance. Values are kg per 1,000 kg of o-toluidine product.

| Case | Toluene | HNO₃ | Hydrogen | p-Toluidine product | Mixed cut | Dinitro by-products | Residual | Nitration gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **1,595** | **1,084** | **86.1** | **495** | **341** | **23.7** | **60** | **84** |
| Nitration from 50 to 64 °C [3, Example 5] | 1,575 | 1,073 | 84.5 | 466 | 304 | 26.3 | 111 | 137 |
| Nitration from 25 to 52 °C [3, Example 9] | 1,580 | 1,084 | 86.3 | 498 | 302 | 13.1 | 96 | 109 |
| Plant crude split [5], reference yields | 1,513 | 1,028 | 83.6 | 452 | 280 | 22.5 | 58 | 80 |
| Para recovery 70% [5, 5:6–9] | 1,595 | 1,084 | 82.9 | 439 | 415 | 23.7 | 60 | 84 |
| Ortho recovery 90% (**ASSUMED**) | 1,732 | 1,176 | 88.6 | 538 | 482 | 25.7 | 65 | 91 |
| Hydrogenation selectivity 98% (**ASSUMED**) | 1,620 | 1,100 | 87.4 | 495 | 346 | 24.0 | 61 | 85 |
| Purification 95% (**ASSUMED**) | 1,646 | 1,118 | 88.8 | 495 | 352 | 24.4 | 63 | 87 |

**The last three columns are one quantity split in two.** The nitration gap is all the toluene and nitric acid that does not
leave as isolated MNT; the dinitro by-products are the identified part of it, now two output streams, and the residual is the
rest, which on the reference case is dissolved MNT, water and the unplaced toluene above. The mixed cut is MNT only in every row. The two nitration cases
carry the DNT and dinitrocresol ratios of their own example, 109 and 11,763 ppm for Example 5 and 414 and 5,386 ppm for
Example 9 (*calculated*); the other rows keep those of Example 1.

**Isomer split against temperature,** normalised to 100% MNT (*calculated* from the analyses in [3]):

| Example | Start to end, °C | Ortho | Meta | Para |
| --- | --- | ---: | ---: | ---: |
| 9 | 25 to 52 | 59.2 | 4.3 | 36.5 |
| 5 | 50 to 64 | 60.2 | 5.0 | 34.8 |
| 8 | 50 to 75 | 60.0 | 5.1 | 34.9 |
| 7 | 50 to 85 | 58.8 | 5.1 | 36.2 |
| 6 | 70 to 84 | 59.1 | 5.5 | 35.4 |
| 2 | 85 to 110.5 | 58.1 | 6.1 | 35.8 |
| 1 | 85 to 110.5 | 58.3 | 6.0 | 35.7 |

Lower temperature mainly reduces the meta isomer, which the patent also says [3, 7:21–24]. Acid strength and toluene ratio
change between the runs too, so this is not a pure temperature effect.

## Co-products and allocation

| Output | Per 1,000 kg of product | Question it raises |
| --- | ---: | --- |
| p-Toluidine, 99.5% | 495 kg | Co-product |
| Mixed nitrotoluene cut, MNT isomers | 341 kg | Source of m-toluidine, feed for DNT, or waste. Outlet **OPEN** |
| DNT in the column bottoms | 5 kg | Waste, not a product. Taken here as burnt outside the gate |
| Dinitrocresols in the wash water | 19 kg as free acid, 21 kg as the sodium salts | Waste. [14] recovers them as a DNT feedstock, which would make them a product |
| Water from R1 and R2 | 814 kg | Waste, with dissolved nitro compounds and amines |

**No allocation decision is made here.** The options under [the system model](../system-model.md), section 2, are:

1. **Subdivision** for the last steps. The ortho and the para cut each have their own hydrogenation and purification, so
   these can be separate datasets with one product each.
2. **Mass or economic allocation** for nitration and isomer distillation, which are joint. The rule is economic above a price
   ratio of 5 per kg, and mass otherwise. Prices are **OPEN**.

By mass over the whole plant, o-toluidine would carry 66.9% if the mixed cut is a waste, and 54.5% if it is a product
(*calculated*: 1,000 / 1,495 and 1,000 / 1,836). **That choice changes the result more than any
single yield case in the table above.** No credit is given for the mixed cut or for heat.

## Other routes

| Route | What is known | Decision |
| --- | --- | --- |
| **Nitration, distillation, vapour-phase hydrogenation** | All three isomers in one patent [6] | **Reference** |
| Purchased 2-nitrotoluene | About 1,306 kg at 100% per tonne of product (*calculated*, 9.523 kmol). One product, so no allocation at this plant | Useful second case. It moves the co-product question into the purchased feed |
| Liquid-phase hydrogenation, nickel | Continuous example for ortho at 185 °C, with toluidine and water distilling off; repeated for molten para [15, 4:66–5:22]. No yield stated | Alternative for step 7. Yield **OPEN** |
| Isomer separation with crystallisation | The conventional sequence is distillation, crystallisation, centrifugation and drying [5, 1:8–16] | Compare in design. High-purity para yields above 75% are said to be hard to reach that way [5, 1:20–23] |
| Amination of cresols with ammonia | 430 °C, 190 bar, 15 mol NH₃ per mol cresol over alumina. The condensate holds 98.5% *m*-, 96.7% *o*- or 94.6% *p*-toluidine from the matching cresol [16, 6:26–47 and 6:64–7:40] | Best candidate if m-toluidine is the target. Mass yield **OPEN** |
| Iron reduction | At full yield, 1,173 kg of iron in and 1,621 kg of Fe₃O₄ out per tonne of toluidine (*calculated*) | Not selected, because of the iron oxide |

Iron reaction used: 4 C₇H₇NO₂ + 9 Fe + 4 H₂O → 4 C₇H₉N + 3 Fe₃O₄. The oxide formed is **ASSUMED** to be Fe₃O₄.

## Energy

| Item | GJ per 1,000 kg of product | Status |
| --- | ---: | --- |
| Heat released by nitration | 1.9 | *Calculated* with 112 kJ/mol HNO₃ |
| Heat to evaporate 1,024 kg of water from the spent acid | 2.3 | *Calculated* with 2,256.5 kJ/kg, pure water at 101.325 kPa [11]. Binding to the acid is not counted |
| Heat released by hydrogenation, ortho and para | 8.0 | *Calculated* from R2, liquid water |
| Condenser duty of the two isomer columns | 7.6 | *Calculated* below; about equal to the reboiler duty |
| Final amine distillation, vacuum, compression, cooling water | **OPEN** | No plant value found |

- **Nitration heat probably does not cover the acid concentration** when 60% nitric acid is bought. `nitrobenzene-1` finds the
  same and adds steam.
- **Isomer distillation needs a lot of heat.** The patent returns 139,500 + 12,060 lb/h of cooled liquid in the first pass, and
  110,000 + 13,750 in the second [5, 4:16–21 and 4:35–40]. With the product drawn, cooled over 40 and 49 °F at an **ASSUMED**
  1.5 kJ/(kg K), this gives 3.2 GJ per tonne of crude. The reference needs 2,365 kg of crude (2,293.6 kg of MNT at 97%).
- **Hydrogenation could in principle heat the columns.** It runs at 260–280 °C, above their 188–194 °C. Feed evaporation and
  heat recovery losses are not counted, so this is a design question, not a saving.

## Hazards

**Not assessed.** No hazard study was made. These points must go into one:

| Hazard | Evidence | Consequence |
| --- | --- | --- |
| Nitration out of control | Adding the acid slowly over 30 minutes instead of 1–2 seconds gave a black, foaming mass [3, 8:54–9:9], about double the reaction heat and strong gas release [3, 7:42–61] | Fast mixing, dosing interlocks, relief. Kinetics **OPEN** |
| DNT formation | Excess nitric acid gave 43,127 ppm DNT on MNT, against 687–2,776 ppm in the stable runs [4, Comparative Example 3 and Table 1] | Keep toluene in excess |
| Decomposition of MNT in distillation | A column at Pascagoula exploded in 2002 after its base passed 450 °F (232 °C) [7, p. 23] | Temperature limits, alarms and automatic heat cut-off |
| DNT concentrating in the column base | The patent keeps para isomer in the bottoms so that DNT stays near 10% [5, 2:51–60] | Limits para recovery |
| Hydrogen and hot organic vapour | Step 7 | Inerting, leak detection |
| Dissolved dinitrocresols | Leave with the alkaline wash water as sodium salts [14, 1:28–52], but crude from a direct nitration plant still carries nitrophenols into the column, where they sensitise the bottoms [5, 5:27–32] | Separate treatment, and a wash specification the column can live with |

**The column conditions in the balance need a safety review first.** The bottoms run at 370 and 381 °F (188 and 194 °C)
[5, 4:12–13 and 4:33–34]. The US Chemical Safety Board cites a warning that MNT may decompose explosively above 190 °C
[7, p. 35]. It also reports that the same company set a limit of 370 °F for a batch still [7, p. 36]. Lower pressure would
reduce the temperature; by how much is **OPEN**.

### Toxicity, by isomer

| | o-Toluidine | m-Toluidine | p-Toluidine |
| --- | --- | --- | --- |
| Cancer, EU harmonised entry [17] | May cause cancer (H350) | No cancer statement | Suspected of causing cancer (H351) |
| Cancer, IARC [9] | Group 1, carcinogenic to humans | Not listed | Not listed |
| Cancer, US NTP [8] | Known human carcinogen | Not covered | Not covered |
| Acute, EU harmonised entry [17] | Toxic if swallowed or inhaled | Toxic if swallowed, inhaled or on skin | Toxic if swallowed, inhaled or on skin |
| US workplace limit, 8 h [18] | 5 ppm, 22 mg/m³, skin | No entry | No entry |

- **"Not listed" is not evidence of safety.** It means no evaluation was found in the edition read.
- **2-Nitrotoluene** is IARC Group 2A, probably carcinogenic [9]. The group entry for nitrotoluenes is Group 3 [9]. The US limit
  for all nitrotoluenes is 5 ppm, 30 mg/m³, skin [18].
- **Consequence:** closed handling of the ortho line from distillation to loading, and a stated ortho limit in the para product.

## Library links and scope

| Entry | What it does | Difference from this case |
| --- | --- | --- |
| `tdi-1` | Nitrates toluene twice, then hydrogenates and phosgenates | Goes through MNT without separating it, and lumps the isomers. Toluidine there is a 0.35% by-product, not a product |
| `nitrobenzene-1` | Adiabatic nitration of benzene with acid recycle | Template for steps 1–3. Benzene gives one mononitro product; toluene gives three isomers, more oxidation and black acid |
| `aniline-1` | Vapour-phase hydrogenation of nitrobenzene over palladium | Template for steps 7–8. It uses 60 mol H₂ per mol at the reactor inlet in an adiabatic bed; the run here used 6 in a cooled tube |
| `xylidines-1` | Proposed 2,4-xylidine from m-xylene, liquid-phase hydrogenation | Two methyl groups, another isomer split, one target isomer |
| `chloronitrobenzenes-1` | Separates chloronitrobenzene isomers by crystallisation and distillation | Closest library example for steps 5–6 |
| `btx-1`, `nitric-acid-1`, `sulfuric-acid-1`, `hydrogen-1` | Toluene, 60% nitric acid, sulfuric acid, hydrogen | Possible suppliers |
| [Quinacridone pigments #1661](1661-quinacridone-pigments.md) | Uses p-toluidine for Pigment Red 122 | Consumer |
| [Diazo compounds #1192](1192-diazo-compounds.md) | Uses 4-chloro-o-toluidine | A different substance; its classification does not apply here |

The chemicals registry has toluene, but no toluidine or nitrotoluene.

## Data needed before a folder is started

1. **Nitration mode of a real plant,** isothermal or adiabatic, with isomer split and acid strength.
2. **A closed toluene balance for one nitration run**, including the toluene held in the spent acid and the wash water:
   22–31 kg per tonne of product has no fate in the balance above.
3. **A closed stream table for the para column,** at a base temperature a safety review accepts.
4. **Outlet of the mixed cut,** and the yield of 3-nitrotoluene from it.
5. **Hydrogenation at plant scale:** pressure, hydrogen purge, by-products per cut, and catalyst consumption.
6. **Purification:** yield, and removal of water and toluene from o-toluidine.
7. **Product specifications** for all three isomers, with limits for the other isomers.
8. **Wastewater and acid purge:** nitrocresols, amines, sulfuric acid make-up and caustic, and how much nitrocresol the
   wash leaves in the crude.
9. **Prices** of o- and p-toluidine, to fix the allocation rule.
10. **Steam, power and cooling** of one named plant.

**Priority: keep P3.** The case gets stronger if a chloroacetanilide herbicide or Pigment Red 122 is modelled.

## Source register

Read on 2026-12-30. Facts only, in our own words; no text, table or figure is copied. "Facts only" means that no open licence
was established.

| # | Source | Read and used for | Reuse |
| ---: | --- | --- | --- |
| 1 | Lanxess, product pages [o-Toluidine](https://lanxess.com/en/Products-and-Brands/Products/o/o-Toluidine) and [m-Toluidine](https://lanxess.com/en/products/products/m/m-toluidine), undated | Product description and applications: producer, site, feed, uses | Facts only |
| 2 | Aarti Industries, product pages [Ortho Toluidine](https://www.aarti-industries.com/products/ortho-toluidine) and [Para Toluidine](https://www.aarti-industries.com/products/para-toluidine), undated | Chemistry and applications lines | Facts only |
| 3 | König et al. (Bayer), [US 5,648,565](https://patents.google.com/patent/US5648565), *Process for the adiabatic preparation of mononitrotoluenes*, 1997 | Columns 1 and 6–11: isomer split, yields, conditions | US patent text; facts only |
| 4 | Noram, [US 8,907,144 B2](https://patents.google.com/patent/US8907144), *Process for adiabatic production of mononitrotoluene*, 2014 | Columns 5–11 and Table 1: acid recycle, by-products. Column 9 has no line numbers in the scan's text layer, so it is cited by example | As [3] |
| 5 | Badger Co., [US 3,620,928](https://patents.google.com/patent/US3620928A/en), *Method of separating isomers of mononitrotoluene*, 1971 | Columns 1–5 with both tables, from the page images | As [3] |
| 6 | Bayer, [US 4,714,689](https://patentimages.storage.googleapis.com/pdfs/US4714689.pdf), *Process for the regeneration of catalysts for the gas-phase reduction of aromatic nitro compounds*, 1987 | Examples 12–19, columns 9–10 | As [3] |
| 7 | US Chemical Safety and Hazard Investigation Board, [Explosion and Fire, First Chemical Corporation](https://www.csb.gov/assets/1/20/First_Report.pdf), Report 2003-01-I-MS, 2003 | Pages 16–37 in part: process, temperatures, decomposition | US Government work |
| 8 | US National Toxicology Program, [Report on Carcinogens Monograph on ortho-Toluidine](https://ntp.niehs.nih.gov/ntp/roc/thirteenth/monographs_final/otoluidine_508.pdf), 2014, pp. 7–10; and [o-Toluidine profile](https://ntp.niehs.nih.gov/sites/default/files/ntp/roc/content/profiles/toluidine.pdf), p. 1 | Route, uses, producers, classification | US Government work |
| 9 | IARC, [List of Classifications](https://monographs.iarc.who.int/wp-content/uploads/2019/02/List_of_Classifications.pdf), entries 95-53-4 and 88-72-2 (p. 3) and 99-99-0 (p. 4) | Cancer groups. The file sits in a 2019 folder; later changes **OPEN** | All rights reserved; classification cited as a fact |
| 10 | US EPA, [2024 Chemical Data Reporting public database](https://www.epa.gov/chemical-data-reporting/access-cdr-data), national volume and industrial use files, with dictionary | US volumes and uses | US Government work |
| 11 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2: `MW`, `Tm`, `Hfl` and `Hfs` (method CRC), `iapws` | Molar masses, melting points, formation enthalpies, water. The CRC Handbook was not read | MIT |
| 12 | Aarti Industries, [Plant Visit at Jhagadia](https://d9bnjb3uan3b2.cloudfront.net/1538824211_Plant_Visit_at_Jhagadia_e0a5336bd0.pdf), presentation; date taken from the file name (October 2018) | Slides 14, 18 and 19: value chain, design capacity | Facts only |
| 13 | Parchem, [O-Toluidine Pure](https://parchem.com/api/get-pdf/o-toluidine-pure-003281.pdf), undated | Assay line | Facts only |
| 14 | [US 7,449,610 B2](https://patents.google.com/patent/US7449610B2/en), *Method for extracting nitrocresols from waste water produced in the manufacture of mononitrotoluene and use of said extract*, 2008 | Column 1: the wash sequence, where the nitrocresols end up, and their recovery as a DNT feedstock | As [3] |
| 15 | [US 3,270,057](https://patents.google.com/patent/US3270057A/en), *Catalytic hydrogenation of nitro aromatic compounds to produce the corresponding amino compounds*, 1966 | Examples 5 and 6 | As [3] |
| 16 | Bayer, [US 4,496,763](https://patents.google.com/patent/US4496763), *Process for the preparation of alkyl-substituted anilines*, 1985 | Examples 9, 11 and 13 | As [3] |
| 17 | [Regulation (EC) No 1272/2008](https://eur-lex.europa.eu/eli/reg/2008/1272/oj), Annex VI entries, read through PubChem: [o](https://pubchem.ncbi.nlm.nih.gov/compound/7242), [m](https://pubchem.ncbi.nlm.nih.gov/compound/7934), [p](https://pubchem.ncbi.nlm.nih.gov/compound/7813) | Hazard statements | EU law, Decision 2011/833/EU |
| 18 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Workplace limits | US Government work |

**Not reached on 2026-12-30:**

- EUR-Lex returned an empty page, so the regulation's own table was not read. The hazard categories (1A or 1B) are **OPEN**.
- The OECD screening reports on the three toluidines returned an error page.
- The two Ullmann chapters named in the issue were not read. No value comes from them.
