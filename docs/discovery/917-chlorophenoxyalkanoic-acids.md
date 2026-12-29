# 2,4-D technical acid from 2,4-dichlorophenol and chloroacetic acid

**Unreviewed discovery brief · P3** for [#917](https://github.com/ChemE-as-Code/process-library/issues/917)
and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review status: **not assessed**.

**Recommendation.** Model **2,4-D technical acid** (2,4-dichlorophenoxyacetic acid, CAS 94-75-7), made by
alkaline condensation of purchased 2,4-dichlorophenol with chloroacetic acid or its sodium salt — the
Pokorny reaction — followed by acidification and isolation of the solid acid. The dimethylamine (DMA)
salt and the 2-ethylhexyl ester are the two forms that are actually sold, and both are made from this
acid, so they belong in the same battery limit as **finishing steps**, not as separate entries.

- **It is the large phenoxy herbicide.** US production of the acid sits in the 75–150 million lb/a band
  (34–68 kt/a, *calculated*) in every reporting year from 2020 to 2023 [12]. US agricultural use alone was
  16.2–18.6 kt in 2012 (*calculated*, our sum of the county estimates) [13].
- **The DMA salt and the ethylhexyl ester are the market.** Together they are about 90–95 % of global
  2,4-D use [2, §5.2.3, p. 126]. Nine forms are US-registered [7, Table 1, pp. 4–6].
- **One plant-scale balance is open.** A continuous three-reactor train with a dichlorophenol recycle gives
  **748 kg of 2,4-dichlorophenol, 452 kg of chloroacetic acid and 421 kg of NaOH per tonne of 2,4-D**
  (*calculated* from [16, Example 9, col. 4 l. 65 – col. 5 l. 32]).
- **Salt, not product, is the big outlet.** The sodium leaves as 747 kg of sodium sulfate per tonne when the
  liquor is acidified with sulfuric acid, or ~615 kg of sodium chloride on the hydrochloric acid variant
  (*calculated*).
- **Energy is a complete blank.** No steam, power or cooling figure was found in any open source.
- **Dioxins are the defining hazard, and they come in with the feed.** The feed chlorophenol, not the
  etherification, carries most of the PCDD/PCDF burden [5, Part III, p. 321].

Numbers in square brackets point to the [source register](#source-register). *Calculated* marks our
arithmetic, **ASSUMED** our own choices and **OPEN** missing data. Page, column and line numbers are the
printed ones.

## Product choice

The issue names a class: the phenoxy herbicide acids, their salts and their esters. **2,4-D technical acid**
is selected as the reference product, with MCPA, 2,4-DB, MCPB, mecoprop and dichlorprop as named variants
of the same reaction family.

- It is the member with open volume evidence (above, and [6]).
- Every sold form is derived from it: salt and ester making both start from the isolated acid or from its
  sodium salt in the reactor liquor [1, pp. 5–7; 10, §3 p. 3-51].
- It has an FAO/WHO specification, so the grade is a published fact rather than our choice [3].
- The discontinued trichlorophenol-derived acids (2,4,5-T, Silvex) are out: the phenol step formed
  2,3,7,8-TCDD [8, p. 39].

| Item | Proposed basis | Evidence |
| --- | --- | --- |
| Product | 2,4-D technical acid, white to brown crystals/flakes, **≥ 960 g/kg** 2,4-D, free phenols ≤ 3 g/kg as 2,4-dichlorophenol | FAO/WHO specification 1/TC, November 2023 [3, cl. 2.2 and 3.1, p. 7] |
| Functional unit | 1 t of 2,4-D acid, counted as pure in the balance | **ASSUMED**. The 4 % that the specification allows is water, salt and residual phenol |
| Dioxin limit | PCDD/PCDF become a relevant impurity at 10.0 µg/kg TEQ as 2,3,7,8-TCDD | [3, Note 2, p. 8], WHO 2005 TEF model |
| Sold forms in scope | DMA salt (CAS 2008-39-1) and 2-ethylhexyl ester (CAS 1928-43-4), each made from the acid | [7, Table 1, pp. 4–6]; the ester was formerly called the isooctyl ester [7, p. 6 footnote 1] |
| US use | ≈ 46 million lb/a (20.9 kt/a, *calculated*), 66 % agricultural | [6], the primary usage analysis; repeated in [7, p. 9] and [2, p. 128] |
| US producers | Two CDR reporting sites for the acid: Midland, Michigan (Corteva) and Atul USA, Charlotte, North Carolina. Site volumes are confidential | [12], manufacture-import table |

MCPA stays a variant with its own, looser specification: **≥ 930 g/kg**, free phenols ≤ 10 g/kg as
4-chloro-2-methylphenol [4, cl. 2.2 and 3.1]. It is about a tenth of 2,4-D in US agricultural use
(1.12–1.51 kt in 2012, *calculated* from [13]).

## Routes and demonstrated scale

| Route | Demonstrated scale found | Decision |
| --- | --- | --- |
| **Alkaline condensation of 2,4-dichlorophenol with chloroacetic acid (Pokorny), batch or continuous** | **5,670 t/month of phenoxy herbicides (68 kt/a, *calculated*)** permitted at one Indian site [14, p. 2, product row 26]; two US 2,4-D plants sampled by EPA in the 1970s [8, Table V-2, pp. 77–80]; a continuous train at 946 lb/h (3.76 kt/a at 8,760 h, *calculated*) [16, Example 9] | **Reference case** |
| Same condensation at 150–180 °C and 10–15 atm, continuous, with spray drying | Yield 88–92 % reported for a 1954 Soviet certificate, as described in a later patent's prior-art review [29] | Variant. The same review warns that this temperature promotes chlorinated dioxins [29] |
| Chlorination of phenoxyacetic acid (or of tolyloxyacetic acid to MCPA) | Laboratory: 98 % of theory on phenol in one BASF example [21, Example 1, col. 3 ll. 25–45]; 96 % for MCPA [21, Example 5, col. 4]. For MCPA a **plant-scale example** exists: 100 lb of 2-methylphenoxyacetic acid per batch in a glass-lined reactor, 103.5 lb of 98 % MCPA, 81.6 % on o-cresol [25, Example II, col. 3 ll. 18–42] | Variant. Avoids making a chlorophenol at all, which is the stated dioxin argument [22]; the drawback is free chlorophenol in the product |
| Chlorination in acetic acid | Laboratory, 30.4 g of phenoxyacetic acid per run; product stated free of polychlorodibenzodioxins [22, Example 1] | Variant. Scale **OPEN** |
| Chloroacetic **ester** route: phenol + methyl chloroacetate, then ring chlorination, then acidolysis | Laboratory, 98.34 % on phenol [23, Example 1]; assignees are large Chinese producers. Plant scale **OPEN** | Variant, recent (2021). The same patent covers MCPA, MCPB, mecoprop and dichlorprop |
| Acylation of the chlorophenol with γ-butyrolactone → 2,4-DB | 2-litre batch with five recycle passes: 91.5 % on butyrolactone, 82 % overall on charged dichlorophenol [24, Examples 1–2, col. 4–5] | The usual route to the butyric acids. Not the reference case |
| Platinum oxidation of phenoxyethanols | None found | Described as uneconomic in the Ullmann chapter the issue cites [32]; we did not read it |
| Trichlorophenol-derived acids (2,4,5-T, Silvex) | Historical. US plants are in the 1970s EPA survey [8] | **Discontinued.** Dioxin in the phenol step [8, p. 39] |

**What "demonstrated" is worth here.** Only the first row has evidence at plant scale, and even that is a
permitted capacity plus a 1960s patent flow sheet, not a metered plant. Both acid routes were operated
industrially; the 1993 EPA rule basis states both as current US practice [10, §3 p. 3-51].

## Boundary and process outline

**Inside:** phenolate and chloroacetate preparation, condensation, ageing, acidification, phase separation
or crystallisation, washing, dichlorophenol recovery, drying and flaking; and, as finishing steps, salt
neutralisation with dimethylamine or esterification with 2-ethylhexanol with solvent recovery.

**Outside, taken at the battery limit:** the 2,4-dichlorophenol plant — chlorination of phenol is the
subject of the [chlorophenols brief](916-chlorophenols.md) ([#916](https://github.com/ChemE-as-Code/process-library/issues/916))
and its isomer split and chlorination balance are not restated here; chloroacetic acid (library process `chloroacetic-acid-1`); caustic soda; sulfuric or
hydrochloric acid; dimethylamine; 2-ethylhexanol; off-site effluent treatment and incineration; steam,
power and cooling supply. **Formulation and packaging are excluded** — the emulsifiable concentrate and
soluble-liquid blends that reach the farm are a formulation plant, not this one.

```text
2,4-dichlorophenol --+
                     |
caustic soda --------+--> phenolate  --+
                     |                 |
chloroacetic acid ---+--> chloroacetate+--> condensation --> ageing --> acidification --> separation
                                                   (100-110 C)                 ^              |
                                                                                |             +--> wash
  sulfuric or hydrochloric acid --------------------------------------------- -+              |
                                                                                              v
                                            dichlorophenol  <-- stripper <-- crude 2,4-D --> dry, flake
                                                   |                                            |
                                                   +--> back to condensation                    +--> 2,4-D
                                                                                                     technical
   salt liquor (Na2SO4 or NaCl, glycolate, phenolics) --> phenol recovery --> effluent treatment       acid
                                                                                                     |
                      dimethylamine --> neutralisation --> DMA salt solution  <-------------------- -+
                      2-ethylhexanol + solvent --> esterification --> strip --> 2-ethylhexyl ester  <-+
```

The outline restates [8, pp. 37–39], [1, pp. 3–7] and [16, Example 9] in our own words and our own drawing.

| Boundary stream | Proposed basis | Evidence |
| --- | --- | --- |
| 2,4-Dichlorophenol | Molten, fed to the reactor. Grade decides the product: EPA suspects phenol, 2-chlorophenol and 2,4,6-trichlorophenol in it as supplied. The [chlorophenols brief](916-chlorophenols.md) pins a demonstrated 99.114 wt% assay with 3.17 kg/t of 2,4,6-trichlorophenol and 0.07 kg/t of free phenol carried in | [16, Example 9]; impurity slate [10, p. V-13 of the 1985 edition, assumption 1]; grade from [33]. **A contractual purity and the trace dioxin content stay OPEN on both sides of this battery limit** |
| Chloroacetic acid | 80 wt% aqueous solution in the reference case, neutralised with caustic below 50 °C before it meets the phenolate | [16, Example 9]; the temperature limit from [17, Example 5, col. 5]. Dichloroacetic acid content matters: it gives a diaryloxyacetic by-product. Limit **OPEN** |
| Caustic soda | 50 wt% solution. 2.32 mol per mol of product in the reference case against 2 stoichiometric (*calculated*) | [16, Example 9] |
| Acidulant | Sulfuric acid in the reference case, "slight excess over the original alkali equivalent"; hydrochloric acid in the continuous Chinese variant | [16, col. 2]; [30, Example 3]. EPA describes acidification to about pH 1.0 [8, p. 38] |
| 2,4-D technical acid | Flaked from a melt tank held at 150 °C | [16, col. 5 ll. 23–32] |
| Salt liquor | Sodium sulfate or sodium chloride with sodium glycolate and phenolics, acidic | *Calculated* below; liquor composition for the MCPA analogue in [20, col. 2 ll. 1–11] |
| Recovered chlorophenol | One plant recovers **20 kg of phenol per tonne of 2,4-D** from its effluent, in a distillation column with resin towers | [15, 33-page report, p. 3]. Self-reported compliance data |
| Vents | HCl and chlorine scrubbed in dual caustic-plus-water scrubbers; a phenol vent on the reactor | [15, 22-page report, Table 1 p. 15 and Table 2 p. 19] |
| Process wastewater | Six named sources: dust scrubber, centrate, vent scrubber, cleanout, washdown and water of formation | [8, p. 39] |
| DMA salt | Soluble concentrate, 710–725 g acid equivalent per litre; pure DMA at 720 gae/L crystallises at 0 °C, so a co-amine is used | [26, col. 2 and Table 1] |
| 2-Ethylhexyl ester | Technical ester ≥ 920 g/kg; its declared acid equivalent must then be at least 610 g/kg (*calculated* from the FAO rule and the ester's molar mass) | [3, cl. 2.3; the 1994 edition's ester clause]. Free acidity and water limits apply |

**Conditions.** Condensation at 100–110 °C at atmospheric pressure, set by the reflux of water and molten
chlorophenol; 1–2 h typical, up to 8 h acceptable; at least a 100 % stoichiometric excess of caustic and of
molten chlorophenol over the chloroacetic acid; no pH control needed [16, col. 3]. Both reagents and the
caustic are strongly exothermic on mixing and every stage is jacket-cooled [1, pp. 3–4].

## Screening mass balance per tonne of 2,4-D acid

**Reactions** (the second is the acidification; the third is the loss that sets the chloroacetate demand):

- C6H4Cl2O + ClCH2COOH + 2 NaOH → C8H5Cl2O3Na + NaCl + 2 H2O
- 2 C8H5Cl2O3Na + H2SO4 → 2 C8H6Cl2O3 + Na2SO4
- ClCH2COONa + NaOH → HOCH2COONa + NaCl

The third reaction is why the caustic charge is staged and why the chloroacetate must never sit in free
alkali: hydrolysis liberates alkali, which hydrolyses more chloroacetate [17, col. 8 ll. 41–57; 1, p. 4;
29]. One patent therefore adds the excess reagents in three portions in a 5:3:2 ratio [17, col. 5].

The reference case is the continuous train of [16, Example 9]. Its stream flows in lb/h, converted and
divided by the 946 lb/h of product, give the per-tonne column (*calculated*). It is a patent flow sheet,
not a metered plant.

| Stream | Plant, lb/h | kg per t of 2,4-D |
| --- | ---: | ---: |
| **In:** 2,4-dichlorophenol, net consumption | 708 | 748.4 |
| Chloroacetic acid, 100 % basis (fed as an 80 % solution, 535 lb/h) | 428 | 452.4 |
| Sodium hydroxide, 100 % basis (fed as a 50 % solution, 796 lb/h) | 398 | 420.7 |
| Sulfuric acid, 100 % basis, at the alkali equivalent (**ASSUMED**; the patent gives no rate) | — | 515.7 |
| **Total in** | | **2,137.2** |
| **Out:** 2,4-D technical acid, taken as pure | 946 | 1,000.0 |
| Sodium sulfate in the liquor | — | 746.9 |
| Hydrogen chloride in the liquor | — | 174.5 |
| Glycolic acid from chloroacetate hydrolysis | — | 20.0 |
| 2,4-Dichlorophenol unaccounted for (losses, heavies) | — | 10.9 |
| Water of reaction and neutralisation | — | 184.7 |
| **Total out** | | **2,137.0** |

The dichlorophenol circulating through the reactors is 1,806 kg/t, of which 1,057 kg/t is recovered
overhead in the stripper and returned (*calculated* from the 1,708 lb/h feed, the 1,946 lb/h stripper feed
and the 946 lb/h of bottoms). Process water is on top of the table: 421 kg/t with the caustic, 113 kg/t
with the chloroacetate and **1,353 kg/t of acidification and wash water** [16, col. 5 ll. 5–10].

**Element check** in kmol per tonne, all *calculated*, every stream taken as pure:

| Element | In | Out | Out − in |
| --- | ---: | ---: | ---: |
| Carbon | 37.12 | 37.12 | 0.00 |
| Hydrogen | 53.76 | 53.76 | 0.00 |
| Chlorine | 13.97 | 13.97 | 0.00 |
| Sodium | 10.52 | 10.52 | 0.00 |
| Sulfur | 5.26 | 5.26 | 0.00 |

The balance closes exactly because we closed it: the water and the hydrogen chloride are the closure terms,
and the unaccounted dichlorophenol is a residual, not a measurement. What the plant data do constrain:

- **Yield on the chlorophenol consumed: 98.5 %** (4.524 kmol of product from 4.591 kmol consumed).
- **Yield on chloroacetic acid: 94.5 %.** The missing 5.5 % is the hydrolysis to glycolate, 0.26 kmol/t.
- **Caustic: 2.32 mol per mol of product** against 2.00 stoichiometric. About 0.26 of the excess is eaten by
  the hydrolysis; the rest, ~1.2 kmol/t, leaves as neutralised alkali.

### Stoichiometric floor and the acidulant choice

| Case | Chlorophenol | Chloroacetic acid | NaOH | Salt out |
| --- | ---: | ---: | ---: | --- |
| Stoichiometry, no losses | 737.4 | 427.5 | 361.9 | 528.8 kg NaCl (HCl acidulant) |
| Reference case, sulfuric acidulant [16] | 748.4 | 452.4 | 420.7 | 746.9 kg Na2SO4 + 174.5 kg HCl in the liquor |
| Reference case, hydrochloric acidulant | 748.4 | 452.4 | 420.7 | ~615 kg NaCl (*calculated* at the same alkali equivalent) |

All values *calculated* with the library's IUPAC 2021 atomic weights [34]. The acidulant choice is a real
fork: it decides whether the plant makes a sulfate or a chloride liquor, and whether
[`sodium-sulfate`](1364-sodium-sulfate-sodium-sulfide.md) recovery is even conceivable. The reference patent
uses sulfuric acid [16, col. 2]; the continuous Chinese route uses 36.5 % hydrochloric acid [30, Example 3];
EPA's plant description says dilute hydrochloric acid [8, p. 38]. **A person must choose.**

### Yields the sources actually report

| Source | Medium | Conditions | Yield | Product quality |
| --- | --- | --- | ---: | --- |
| [16, Examples 1–8] | Molten dichlorophenol, no solvent | 105 °C, 0.25–6 h, NaOH/MCA 2.2 | 84.0–95.1 % on chloroacetic acid | Chlorophenol efficiency 87.9–98.7 % |
| [17, Example 5] | Water, potassium iodide catalyst | Reflux, staged excess, 7 h total | 84.9 % on chlorophenol | 99.3 % assay |
| [19, Example 1] | Monochlorobenzene, water removed azeotropically | 132 °C, 15 min | 93–94 % | — |
| [29], describing a 1966 Soviet certificate | Ethylene glycol | 110 °C, 4 h, chlorophenol/acid 1.2 | 90.5–96 % | 96–96.5 % assay, 0.9–1 % dichlorophenol, 1.1 % NaCl, 1.9 % water |
| [18, Example IV] | Water, then baked at 130 °C | Boil, pH 10 | — | m.p. 139–141 °C, neutralisation equivalent 219.8 against 221.0 |
| [30, Examples 2, 3 and 6] | Water, continuous cascade | 80–100 °C | 97.1–98.3 % on the acidification step | 98.2–98.6 % assay |

**The free-phenol trade-off is the heart of the recipe.** A deliberate excess of un-neutralised
dichlorophenol speeds the reaction sharply: at 95 °C, 0.25 mol of free phenol per mol of chloroacetate needs
about 4 h and 1 mol needs about 2 h, while at 132 °C with 0.1 mol it is over in minutes [19]. But free phenol
is exactly what the specification limits to 3 g/kg [3], and the plant narrative puts a target of under
0.5 wt% free phenol in the reactor liquor after ageing [1, p. 4]. Ageing with slow caustic addition is the
step that reconciles the two [1, p. 4].

### Finishing: what a tonne of acid equivalent becomes

All *calculated* from the molar masses, with no losses and no excess:

| Form | Reagent per t of acid equivalent | Product | Note |
| --- | --- | --- | --- |
| DMA salt | 204.0 kg dimethylamine | 1,204 kg of salt (dry basis) | Sold as a 710–725 gae/L solution [26]; a solid salt route exists [28] |
| 2-Ethylhexyl ester | 589.2 kg 2-ethylhexanol (618.7 kg at the 1.05 molar ratio one analogous patent uses [27]) | 1,507.7 kg of ester + 81.5 kg of water | Acid-catalysed, azeotropic water removal, then vacuum strip [5, Part II §7d; 27] |

The ester train in the one plant narrative we found uses xylene as the azeotroping solvent and 2-ethylhexanol
in the acidification step itself, so the acid partitions into the organic phase and the glycolate and salt
stay in the water [1, pp. 5–7]. That narrative gives no temperature, ratio, catalyst or yield: **OPEN**.
The catalyst is unnamed there; the closest patent analogue uses zinc stearate, and states that
p-toluenesulfonic acid is unsuitable for its particular (unsaturated) alcohol [27, col. 2 ll. 10–15] — which
does not transfer to 2-ethylhexanol. **The esterification catalyst is OPEN.**

## Liquors, vents and solids

**Raw waste loads, two US 2,4-D plants** sampled for the 1975 effluent guidelines, per tonne of product
[8, Table V-2, pp. 77–80]:

| Item | Plant 1 | Plant 2 |
| --- | ---: | ---: |
| Wastewater | 8,060 L/t | 8,760 L/t |
| BOD | 62.9 kg/t | 62.9 kg/t |
| COD | 113 kg/t | 125 kg/t |
| Total organic carbon | 64.5 kg/t | 41.1 kg/t |
| Suspended solids | 0.19 kg/t | 1.92 kg/t |
| Phenol | 1.61 kg/t | 2.75 kg/t |

A third plant making 2,4-D and MCPA together reported 9,560 L/t [8, Table V-2]. The source register records
why these rows must be cited as "two 2,4-D plants in Table V-2" and not by plant letter.

**These loads are four to five times our identified organics.** The balance above puts 20 kg/t of glycolic
acid and 10.9 kg/t of dichlorophenol in the liquor, worth about 13 and 13 kg/t of COD respectively
(*calculated* from the oxidation stoichiometry) — some 25 kg/t against the 113–125 kg/t measured. Dissolved
product, wash losses and the recovered phenol (20 kg/t at one site [15], ≈ 24 kg/t of COD, *calculated*)
close part of the gap. **The rest is OPEN and it matters: it is the difference between a clean etherification
and a plant that loses a tenth of its carbon.**

Our liquor estimate is about 3.0 t per tonne of product (salt, acid, organics and all the added water,
*calculated*), against 8.1–8.8 t/t measured. Scrubbers, washdown and cleanout make up the difference
[8, p. 39].

**Treatment.** One plant ran its acid wastewater (pH 1.5) through two 18,000 gal carbon beds holding
15,000 lb of carbon, then limed it to pH 6–8; that removed 52 % of BOD and 63 % of COD on the 2,4-D product
[9, p. 112 and Table VII-4, pp. 113–114]. The modern Indian site segregates its high-COD 2,4-D stream,
distils it and sells the products, so none of it is incinerated [15, 33-page report, p. 3].

**The discharge rule is strict and it splits the plant in two** [11, Table 2 to Part 455]:

- 2,4-D acid: 1.97 × 10⁻³ kg/kkg daily maximum, 6.40 × 10⁻⁴ monthly average.
- **2,4-D salts and esters: no discharge of process wastewater pollutants at all.**

EPA lists the salt and ester manufacture of 2,4-D, 2,4-DB, MCPA, dichlorprop and mecoprop as 100 % closed
loop, and records plants making the DMA salt and the isooctyl ester with no process wastewater discharge
[10, Table 7-2, p. 7-7; Table V-34, p. V-123 of the 1985 edition]. **Design the finishing section as
zero-discharge from the start.**

**Vents,** measured against Indian state limits at one 2,4-D plant [15, 22-page report]: chlorine
4.8–6.8 mg/Nm³ and HCl 5.2–7.2 mg/Nm³ on the chlorinator stack (which belongs to the chlorophenol step, not
ours), phenol 0.096–0.204 mg/Nm³ at the 2,4-D reactor, and SO2 0.5–0.8 kg per tonne of product. Treated
effluent held 0.4–1.9 mg/L of phenolics and 212–239 mg/L of COD. All self-reported.

## Dioxins

This is the hazard that defines the product family, and the open evidence says it is a **feed** problem.

- Measured means at one Eastern European producer, 2008–2012: 102.7 pg TEQ/g in exported 2,4-D, 661.1 in
  2,4-D esters, and **116,365 pg TEQ/g in the 2,4-dichlorophenol feedstock** [5, Part III, Table III.4.8.9
  and text, pp. 321–322].
- The [chlorophenols brief](916-chlorophenols.md) assigns no dioxin concentration or formation rate to that
  step and lists the trace analysis as an open point. The measurement above is the number that makes it
  load-bearing: on this evidence the acid plant inherits its dioxin burden rather than creating it.
- EPA states the same causally: the purity of the dichlorophenol intermediate correlates strongly with the
  purity of the acid, and is controlled by temperature, residence time, programmed chlorine addition,
  agitation and optional distillation of the chlorophenol [7, pp. 82–84].
- The process variable on our side of the battery limit is temperature: higher reaction temperatures and
  alkaline conditions during 2,4-D manufacture increase PCDD/PCDF formation [5, Part II §7d, p. 114]. That is
  the argument against the 150–180 °C continuous variant [29].
- Default emission factors for the product, by technology: 5,688 µg TEQ/t for low-end, 170 for mid-range and
  0.1 for high-end production [5, Part II, Table II.7.18, p. 114], rated medium confidence. For scale, 2,4,5-T
  is 7,000 and pentachlorophenol 634,000 µg TEQ/t in the same table.
- The free-phenol limit in the specification exists partly because free phenols are a potential source of
  chlorinated micro-contaminants [3, note under the 1994 specifications] — the clean link between the 3 g/kg
  spec and this section.
- Of eight US technical products tested in 1987, two exceeded the 0.1 ppb limit of quantitation for
  2,3,7,8-TCDD and three exceeded 0.5 ppb for 1,2,3,7,8-PeCDD [7, p. 82].

**A conflict to record, not to resolve.** Two sources state flatly that TCDD has never been a known
contaminant of 2,4-D [1, p. 8; 2, §5.2.3, p. 126], while the measured table above reports up to
6,800 ng/kg of 2,3,7,8-TCDD in 2,4-D samples [5, Part III]. The claims are about different things — TCDD
specifically, under modern practice, versus congener measurements across forty years and many producers —
but the brief should not assert either as settled.

## Library overlap

Checked against the named files. **No library process makes a phenoxy herbicide, or any herbicide
active ingredient.** The closest neighbour is the [mancozeb brief](1546-mancozeb.md), a fungicide.

| Process | Link | Finding |
| --- | --- | --- |
| [`chloroacetic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chloroacetic-acid-1) | Feed producer, 30 kt/a of 100 % acid as a 75 wt% solution | **Almost exactly one plant per 2,4-D plant:** at 452 kg/t it supports 66 kt/a of 2,4-D (*calculated*), against the 68 kt/a of the Indian permit. But `glycine-1` already buys that solution kg for kg, and the reference recipe wants an 80 wt% solution or the solid |
| Dichloroacetic acid in that feed | `chloroacetic-acid-1` sells 0.12 wt% dichloroacetic acid | It is the impurity that forms the diaryloxyacetic by-product, so the grade is load-bearing here. Its fate is **OPEN** |
| [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Caustic soda 50 wt%, 28.0 t/h | Comfortable: a 68 kt/a 2,4-D plant needs 7.2 t/h, about a quarter of it (*calculated*) |
| [`methylamines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methylamines-1) | Anhydrous dimethylamine, 4.4 t/h | Comfortable for the DMA salt: 204 kg per tonne of acid equivalent |
| [`2-ethylhexanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/2-ethylhexanol-1) | 120 kt/a | Comfortable for the ester: 589 kg per tonne of acid equivalent |
| [`anaerobic-wastewater-pretreatment-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/anaerobic-wastewater-pretreatment-1) | Possible effluent route | Chlorinated phenolics and a saline, acidic liquor. Fit **not assessed** |
| [`chlorinated-residue-incineration-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorinated-residue-incineration-1) | Possible residue route | Built for EDC/VCM ends. The reference site distils its high-COD stream instead of burning it [15] |
| [Chlorophenols brief](916-chlorophenols.md) ([#916](https://github.com/ChemE-as-Code/process-library/issues/916)) | The 2,4-dichlorophenol feed | No library process makes a chlorophenol. That brief selects direct chlorination of molten phenol and pins a demonstrated batch assay of 99.114 wt% 2,4-dichlorophenol; its chlorination balance is not restated here. **The two briefs join at the feed grade** (next row) |
| The same brief's open points | Dioxins in the chlorophenol | It assigns no dioxin concentration or formation rate. Source [5] does, for a producer's feedstock, and that number is the reason this product's quality is decided upstream (see [Dioxins](#dioxins)) |
| [#911](https://github.com/ChemE-as-Code/process-library/issues/911) | Chloroacetic acid | Covered by `chloroacetic-acid-1` |

Three feeds would be bought at the battery limit; two of the three have a library producer.

## Open questions

**These block a Tier 1 entry**

1. **Energy. Nothing was found** — no steam, power, cooling or drying figure for any phenoxy herbicide plant
   in any open source. This is the single largest gap.
2. The acidulant: sulfuric (sulfate liquor) or hydrochloric (chloride liquor). A decision for a person.
3. Where the missing organic load goes: 113–125 kg/t of COD measured [8] against ~25 kg/t identified here.
4. The dichlorophenol specification to buy, and how much free phenol the recipe may carry [19] against the
   3 g/kg product limit [3]. The [chlorophenols brief](916-chlorophenols.md) leaves the contractual minimum
   and the buyer's acceptance limits open on its side too, so **this one is a joint decision with #916**:
   whether the 2,4,6-trichlorophenol it carries in must be distilled out before this plant buys it.
5. Water: wash, scrubber and cleanout quantities, and the dissolved product losses in the mother liquor.
6. A second plant balance. The per-tonne table rests on one patent example.
7. Batch or continuous, and the campaign structure — one plant makes 2,4-D, 2,4-DB, MCPA, MCPB and
   bromoxynil octanoate in the same unit [9, p. 112].

**These block a Tier 2 entry**

1. Rate data. **No rate law, reaction order or activation energy was found** for the condensation; the best
   open data are times to completion against free-phenol content [19].
2. The esterification catalyst, its loading, and the alcohol ratio and water removal for 2-ethylhexanol.
3. Phase equilibria: the 2,4-D/xylene/water/2-ethylhexanol system of the ester train, and the solubility of
   2,4-D and its sodium salt in the salt liquor against pH and temperature.
4. Crystallisation and drying: particle size, dust, and the flaker.
5. Buyer specifications beyond FAO for the DMA salt and the 2-ethylhexyl ester.
6. The diaryloxyacetic acid and heavy-ends make, and the fate of the unaccounted 10.9 kg/t of chlorophenol.
7. A dioxin control basis for the acid step itself: the open sources give a direction (keep the temperature
   down) and product measurements, but no in-process model.

## Source register

All sources were read on 2026-12-29 unless noted. Facts are restated in our own form. No text, table or
figure was copied, and the diagram above is our own.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | New Zealand Institute of Chemistry, [The Production of Phenoxy Herbicides](https://www.nzic.org.nz/unsecure_files/book/1J.pdf), *Chemical Processes in New Zealand*, article I-Chemicals-J, 2002 | All 8 pp. | No licence notice found: © NZIC, facts only. Its reaction schemes are drawn figures and were not reproduced |
| 2 | ATSDR, [Toxicological Profile for 2,4-Dichlorophenoxyacetic Acid](https://www.atsdr.cdc.gov/toxprofiles/tp210-c5.pdf), ch. 5 | pp. 122–157 | US Government work, public domain |
| 3 | FAO/WHO Joint Meeting on Pesticide Specifications, [2,4-D specification 1/TC (November 2023) with evaluation reports 1/2020 and 1/2023](https://openknowledge.fao.org/server/api/core/bitstreams/65fc711b-0cb8-4b5c-b37f-abd763a37388/content) | pp. 6–8, 12, 16. The 1994 booklet AGP:CP/310, which carries the ester and salt clauses, was read separately | © FAO, CC BY-NC-SA on OpenKnowledge. Facts only, no clause text |
| 4 | FAO/WHO, [MCPA specification 2/TC (August 2022)](https://openknowledge.fao.org/server/api/core/bitstreams/61b89408-9e8c-4fb2-8a57-40ac61c00dfa/content) | pp. 3, 4, 8, 13 of 42 | As 3 |
| 5 | UNEP, Toolkit for Identification and Quantification of Releases of Dioxins, Furans and Other Unintentional POPs, 2013, [Part II](https://toolkit.pops.int/publish/Downloads/03-UNEP-POPS-TOOLKIT-2012-En.pdf) and [Part III](https://toolkit.pops.int/publish/Downloads/04-UNEP-POPS-TOOLKIT-2012-En.pdf) | Part II §7d, pp. 111–115; Part III pp. 320–322 | © UNEP, published for free use by Parties. Facts only. The primary measurement papers behind its table are paywalled and were not read |
| 6 | US EPA, [Quantitative Usage Analysis — 2,4-D](https://19january2021snapshot.epa.gov/sites/static/files/2013-09/documents/24d-qua.pdf), Case 0073, 2001 | All 3 pp. | US federal, public domain |
| 7 | US EPA, [Reregistration Eligibility Decision for 2,4-D](https://archive.epa.gov/pesticides/reregistration/web/pdf/24d_red.pdf), 2005 | pp. 4–6, 9–10, 82–84 | As 6. The document number EPA 738-R-05-002 is conventional and was not seen printed inside the PDF |
| 8 | US EPA, [Development Document for Interim Final Effluent Limitations Guidelines for the Pesticide Chemical Manufacturing Point Source Category](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000LXPI.TXT), EPA-440/1-75/060d, 1975 | pp. 37–39, 73, 77–81, and Table 1-1 | As 6. **The NEPIS OCR scrambles the columns of Table V-2;** the values were confirmed by recomputing load ÷ flow against the printed mg/L, but the plant letters could not be, so rows are cited by table and not by plant |
| 9 | US EPA, [Development Document … Pesticide Chemicals Manufacturing](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100OWVP.TXT), EPA-440/1-78-060e, 1978 | pp. 27–29, 112–118 | As 8. Only the BOD and COD figures of Table VII-4 are reported here; the other columns of that table are OCR-fragile |
| 10 | US EPA, [Development Document … Pesticide Chemicals Manufacturing](https://www.epa.gov/sites/default/files/2017-04/documents/pesticide-chemicals-mfg_dd_1993.pdf), EPA 821-R-93-016, 1993 | pp. 2-7, 3-51, 3-54, 7-7 | As 6. Table V-34 and p. V-13 are cited from its 1985 predecessor, EPA 440/1-85/079 ([NEPIS](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30005PZP.TXT)) |
| 11 | [40 CFR part 455](https://www.govinfo.gov/content/pkg/CFR-2024-title40-vol32/xml/CFR-2024-title40-vol32-part455.xml), 2024 edition | Tables 1 and 2 to Part 455, §455.22 | US federal regulation, public domain. §455.22's aggregate 0.010 kg/kkg is an industry figure, not a 2,4-D limit |
| 12 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip) | National aggregate and manufacture-import tables for CAS 94-75-7, 120-83-2 and 79-11-8 | As 6. The 2022 band for 2,4-dichlorophenol is an order of magnitude out of line with its neighbours and looks like a reporting artefact; it is not used. MCPA, the DMA salt and the 2-ethylhexyl ester do not appear in this cycle at all |
| 13 | US Geological Survey, [county-level pesticide use estimates](https://water.usgs.gov/nawqa/pnsp/usage/maps/county-level/), file `EPest.county.estimates.2012.txt`; method: N. T. Baker and W. W. Stone, [Data Series 907](https://doi.org/10.3133/ds907), 2015 | All county rows for 2,4-D and MCPA, 2012, summed by us | As 6. The national totals are our sums of published county values, not a USGS-printed figure. The public county files stop at 2012 |
| 14 | India, Ministry of Environment, Forest and Climate Change, environmental clearance F. No. J-11011/108/2015-IA-II(I) of 16 June 2023 for Atul Ltd, Valsad ([company copy](https://www.atul.co.in/pdf/Atul%20environmental%20clearance%20for%20expansion%20(Amendment)%202023.pdf)) | p. 2 of 14 (product capacities), p. 8 of 14 (site water) | Government of India document, facts restated with citation. The 5,670 t/month row may cover MCPA in a merged cell; the site water figures are for the whole complex (dyes, chlor-alkali, pharma, resins) and are **not** attributed to 2,4-D |
| 15 | Atul Ltd, [EC compliance report, December 2016 – May 2017](https://www.atul.co.in/chinese/wp-content/uploads/Atul%20EC%20compliance%20report-July%202017.pdf) | 33-page report p. 3; 22-page report pp. 1, 3–6, 15, 19 | Company document filed under a clearance condition, © Atul Ltd. Facts only, and **self-reported** |
| 16 | R. P. Steinkoenig and C. E. Entemann, Diamond Alkali, [US 3,257,453](https://patentimages.storage.googleapis.com/pdfs/US3257453.pdf), 1966 | Cols. 2–5 on the page images | US patent text, [USPTO terms](https://www.uspto.gov/terms-use-uspto-websites): typically no copyright restriction |
| 17 | H. M. Day and M. H. Bradley, American Cyanamid, [US 2,541,003](https://patentimages.storage.googleapis.com/pdfs/US2541003.pdf), 1951 | Cols. 5 and 8–9 | As 16 |
| 18 | V. C. Fusco, Mathieson Chemical, [US 2,599,250](https://patentimages.storage.googleapis.com/pdfs/US2599250.pdf), 1952 | Col. 4 | As 16 |
| 19 | M. Kulka and J. C. R. Warren, United States Rubber, [US 2,656,382](https://patents.google.com/patent/US2656382A/en), 1953 | Description and Example 1 | As 16. Read as digital full text; this rendering carries no column or line numbers |
| 20 | F. Talbot and R. T. Foster, Imperial Chemical Industries, [US 2,637,639](https://patentimages.storage.googleapis.com/pdfs/US2637639.pdf), 1953 | Cols. 1–2 | As 16. Its liquor composition is for the MCPA analogue, not 2,4-D |
| 21 | G. Husslein, G. Hamprecht and K.-H. Koenig, BASF, [US 4,515,985](https://patentimages.storage.googleapis.com/pdfs/US4515985.pdf), 1985 | Cols. 2–4 | As 16 |
| 22 | L. Abbruzzese, Enichem Agricoltura, [EP 0 509 518 A1](https://patents.google.com/patent/EP0509518A1/en), 1992 | Description and Examples 1–2 | European patent text. Example 1 states "30.4 g (0.1 moles)" where 30.4 g is 0.2 mol: an apparent typographic error in the published document |
| 23 | Shandong Rainbow Biotech / Qingdao KingAgroot, [US 11,040,933 B2](https://patents.google.com/patent/US11040933B2/en), 2021 | Examples 1–7 | As 16 |
| 24 | J. N. Hogsett, Union Carbide, [US 3,076,025](https://patentimages.storage.googleapis.com/pdfs/US3076025.pdf), 1963 | Cols. 3–5 | As 16 |
| 25 | A. Hlynsky and J. W. Jenney, Diamond Alkali, [US 2,774,788](https://patentimages.storage.googleapis.com/pdfs/US2774788.pdf), 1956 | Col. 3 | As 16 |
| 26 | M. R. Linton, Dow AgroSciences, [US 7,683,008 B2](https://patentimages.storage.googleapis.com/pdfs/US7683008.pdf), 2010 | Cols. 2–3 | As 16 |
| 27 | D. W. Young, Sinclair Refining, [US 3,005,016](https://patentimages.storage.googleapis.com/pdfs/US3005016.pdf), 1961 | Cols. 2–3 | As 16. Its alcohol is isooctenyl, an unsaturated C8, **not** 2-ethylhexyl: the procedure is an analogue, the catalyst advice is not transferable |
| 28 | Nufarm Australia, [US 8,962,527 B2](https://patentimages.storage.googleapis.com/pdfs/US8962527.pdf), 2015 | Examples 1–4 | As 16. Gives assays but no yields and no amine charge |
| 29 | B. P. Strunin, [RU 2 757 739 C1](https://patents.google.com/patent/RU2757739C1/en), 2021 | Description and prior-art review | Patent text. Read in machine translation; its yields and conditions are **its characterisation of earlier documents** (a 1954 and a 1966 Soviet certificate, and N. N. Mel'nikov's textbook), not our reading of those originals |
| 30 | Nanjing Huibo Biotechnology, [CN 104529757 B](https://patents.google.com/patent/CN104529757B/en), 2016 | Examples 1–6 and claims | As 29, machine translation |
| 31 | Xiangtan University and Anhui Huaxing Chemical, [CN 108440273 B](https://patents.google.com/patent/CN108440273B/en), 2021 | Description and claims | As 29. Continuous MCPA condensation; ranges only, no worked example, so no number from it is used above |
| 32 | Ullmann's Encyclopedia, [Chlorophenoxyalkanoic Acids](https://doi.org/10.1002/14356007.a07_009) and [Chloroacetic Acids](https://doi.org/10.1002/14356007.a06_537.pub3) | **Not opened.** The route list and the uneconomic-oxidation note reach this brief through the cross-reference comments on issue #917 | Licensed encyclopedia: cited only, nothing read or copied |
| 33 | Library files: `processes/chloroacetic-acid-1`, `chlor-alkali-1`, `methylamines-1`, `2-ethylhexanol-1`, and the [chlorophenols](916-chlorophenols.md) and [mancozeb](1546-mancozeb.md) briefs | `process.yaml`, `README.md` and, for the caustic rate, `process/flowsheet.yaml` stream S46; from the chlorophenols brief only its selected route, its product assay and its open points, not its balance | CC BY 4.0 |
| 34 | `scripts/registry.py`, IUPAC 2021 abridged standard atomic weights | Molar masses: 2,4-D 221.033, 2,4-dichlorophenol 162.997, chloroacetic acid 94.494, NaOH 39.997, NaCl 58.440, Na2SO4 142.036, glycolic acid 76.051, dimethylamine 45.085, 2-ethylhexanol 130.231, the DMA salt 266.118, the 2-ethylhexyl ester 333.249 | CC BY 4.0 |

**Not read, or deliberately not used**

- **No energy source exists in what we searched.** A 10 kt/a Dutch process design of this exact route
  (Visser and others, 2023, with an Aspen Plus model) is posted only on ResearchGate, which refuses
  automated access; it was not read and nothing from it appears above. A Cranfield report on pesticide
  manufacturing energy could not be downloaded either.
- **Licensed data that must stay out.** The convenient inventory for this product is the ecoinvent
  phenoxy-compound pesticide dataset. Under the library's rules it may not be used, and it was not. Market
  reports with production-cost or tonnage claims were likewise excluded as unverifiable and paywalled.
- IARC Monograph 113 §1.2 would give a production figure for China; every download route returned an error
  or a CAPTCHA, so no number from it is used.
- US 4,035,416 reportedly states the chloroacetate hydrolysis loss as about 2 % over five recycles — exactly
  the number this brief lacks. The scanned patent has no text layer and could not be read, so it is recorded
  here as a lead only.
- CN 101941905 (the 2-ethylhexyl ester) and several further Chinese applications with batch balances could
  not be fetched. No snippet-level number from them appears above.
- No Chinese or Latin-American environmental-impact or acceptance report for a 2,4-D plant was reachable;
  the Indian clearance and compliance pair stands in for one.
- EPA's "Locating and Estimating Air Emissions" series has no volume for this family. The nearest document,
  EPA-453/R-97-014 on pesticide active-ingredient plants, is not resolved by product and gives no 2,4-D
  emission factor.
