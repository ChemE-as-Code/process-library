# Benzofurans: coumarone-indene resin from coke-oven oils

**Unreviewed discovery brief for [#869](https://github.com/ChemE-as-Code/process-library/issues/869) under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and
review are **not assessed**. Numbers in parentheses such as (1) point to the [source register](#source-register). Every value
without a source is **ASSUMED**, *calculated* here, or **OPEN**.

## Answer

- **Product: solid coumarone-indene resin.** Coumarone is the trade name of benzofuran. The resin is the only outlet for
  benzofuran found here with evidence of industrial production.
- **Reference route:** polymerise a coke-oven fraction boiling at about 126–200 °C with sulfuric acid in a continuous
  reactor, neutralise, then strip off the unreacted oil with steam (1).
- **Main result:** 1 t of resin needs about **3.33 t of prepared fraction** and returns about **2.33 t of solvent oil**. The
  yield behind this, 80% of the resin formers, is **ASSUMED** from a different experiment with the same acid (2, Example III).
- **Scale:** production is documented, but no resin-only capacity of an operating plant was found. The best figure is a
  5,000 t/a unit *planned* in Poland around 1981 (3).
- **Recommendation: do not open a process folder yet.** No source read here says how much of this fraction a coke plant
  yields, and that blocks even a Tier 1 inventory.

## Which benzofuran product

The issue names a family. Four products were compared.

| Candidate | What the sources show | Decision |
| --- | --- | --- |
| **Coumarone-indene resin** | Major use of benzofuran (4). Sold today as a product series (5) and covered by a Chinese industry standard (6). | **Selected** |
| Benzofuran, isolated | ATSDR states that it is not isolated for commercial purposes (7, §4.1). The same profile reports US imports of 1,840 t in 1977 and 0.0009 t in 1979 (7, §4.2), without explaining the gap. | Out: no established merchant grade |
| 2,3-Dihydro-2,2-dimethyl-7-benzofuranol ("furan phenol") | Intermediate for the insecticide carbofuran, made from catechol and methallyl chloride (8, description) | Out here, but the best **synthetic** candidate: it shares no feed or step with the resin. Propose a separate issue. |
| 2,3-Dihydrobenzofuran | Synthesis from sodium phenoxide and 2-chloroethanol, in flasks of 250–500 mL (9, examples) | Out: laboratory evidence only |

Dibenzofuran, benzofuran drugs and dyes are outside this brief.

**Proposed grade:** unmodified, non-food, solid resin for rubber and adhesives, with a ring-and-ball softening point of about
90–110 °C (**ASSUMED** target).

| Evidence for the grade | Value |
| --- | --- |
| Reference example | 92 °C, Kramer-Sarnow method (1, Example). This is not the ring-and-ball method, and no conversion is made. |
| Same process patent, range with sulfuric acid | 50–110 °C (1, p. 2) |
| US rule for resin used as a citrus coating | At least 126 °C ring and ball; refractive index 1.63–1.64 at 25 °C; made from a coal-tar solvent naphtha with at most 0.25% tar bases, 95% distilling at 167–184 °C (10) |
| Chinese standard YB/T 5093-2016 | Covers solid resin from heavy benzol, crude indene or dephenolated carbolic oil (6). Its limits were not read: **OPEN**. |

The citrus grade has the only complete open specification, but it is a niche use and the reference example does not reach its
softening point. Colour, ash and residual monomer limits are **OPEN**.

**Functional unit:** 1 t of solid resin at the plant gate.

## Routes and demonstrated scale

| Route to the resin | Demonstrated scale | Use here |
| --- | --- | --- |
| **Sulfuric acid, continuous, steam stripping** | Worked example at **40 kg/h of feed** (1). A later Polish patent says this type of process is used in Poland, without naming a plant or capacity (2, description). | **Reference** |
| Aluminium chloride | Kadiivka coke-chemical plant, named as a producer in an undated Soviet-era handbook, no capacity (11). Experiments with 200 g of feed (2, Examples I and II). | Variant; higher yield, but the handbook reports corrosion by hydrogen chloride |
| Boron trifluoride complex, batch | Experiments with 300 g of feed (12, Example 2) | Variant; open yields on two coal-tar cuts |
| Boron trifluoride complex, tubular reactor | Patent example with 350 s residence time; feed rate not stated (13, Example I) | Variant, scale **OPEN** |

**Industrial evidence that does not name the catalyst:**

- **Duisburg, Germany:** 46,000 t/a of NOVARES resins, both petroleum- and coal-based (14, p. 9). The coal-based
  indene-coumarone series is one part of this range (5). **Its share is OPEN, so 46,000 t/a is not a resin capacity for this brief.**
- **Poland:** 5,000 t/a unit scheduled around 1981; only 43% of the available feedstock was then used for resin (3). Whether
  it was built is **OPEN**.
- **USA:** Neville Chemical, Neville Island, Pennsylvania, listed as producer in 1989 (7, §4.1). Present status is **OPEN**.

Market-report websites give larger world and company tonnages. They conflict and cite no primary source, so they are not used.

**Why sulfuric acid?** It is the only route found with a continuous, metered example *and* a statement of industrial use. It
is not shown to be today's preferred route. **What would change the choice:** a permit or operator document that names the
catalyst and gives a resin yield.

**Scale of the synthetic candidate.** For furan phenol, the patent example uses 12.5 g of starting material (76% yield; 8,
Example 1). The US EPA names FMC as basic manufacturer of carbofuran and estimates domestic use at nearly 1 million pounds a year
of active ingredient (15, PDF pp. 13 and 15). That shows demand for the insecticide at that time. It is not a capacity for
the intermediate, which stays **OPEN**.

## Boundary

| Decision | Reference case |
| --- | --- |
| Feed at the gate | Coumarone-indene fraction from carbolic oil or crude benzole, before washing |
| Inside | Removal of phenols and tar bases, drying with acid, polymerisation, settling, neutralisation, steam stripping, solidification, packing, vent treatment |
| Outside | Coking, primary tar distillation ([#1253](https://github.com/ChemE-as-Code/process-library/issues/1253)), crude benzole refining (#866), acid regeneration, compounding |
| Outlets | Solid resin, solvent oil, spent acid tar, spent adsorbent, salt-bearing waste water, vents |
| Capacity | 5,000 t/a (**ASSUMED**, the size of the planned Polish unit), 8,000 h/a (**ASSUMED**): 2.1 t/h of prepared fraction |
| Site | **OPEN**. It must be a pooled tar or benzole refinery, see [Library interfaces](#library-interfaces). |

```text
 raw fraction -> [alkali wash, acid wash, drying] -> prepared fraction   <- balance starts here
                                                          |
                                    96% sulfuric acid -> [reactor, 30 C, cooled]
                                                          |
                                                      [settler] ------> spent acid tar
                                                          |
                                       adsorbent -> [vacuum filter] --> spent adsorbent
                                                          |
                              5% sodium carbonate -> [mixer-settler] -> waste water, CO2
                                                          |
                                           steam -> [stripping still] -> solvent oil, condensate
                                                          |
                                                   SOLID RESIN
```

The operating data come from (1, Example): 40 kg/h of fraction and 0.8 kg/h of 96% acid enter a 3 L enamelled reactor at
30 ± 0.5 °C. The bulk of the acid settles out. Bleaching earth and then 5% sodium carbonate solution remove the rest, and
steam strips the resin. The example does not state the resin yield, the adsorbent dose or the steam use.

## Reactions

| No. | Reaction |
| --- | --- |
| R1 | n C₈H₆O (benzofuran) → (C₈H₆O)ₙ |
| R2 | n C₉H₈O (methylbenzofurans) → (C₉H₈O)ₙ |
| R3 | n C₉H₈ (indene) → (C₉H₈)ₙ |
| R4 | n C₈H₈ (styrene) → (C₈H₈)ₙ, and likewise n C₁₀H₁₀ (methylindenes) |
| R5 | H₂SO₄ + Na₂CO₃ → Na₂SO₄ + CO₂ + H₂O |

R1 to R4 are additions, so the resin has the mass of the monomers it contains. They run together in one copolymerisation and
are strongly exothermic (1, p. 1). Sulfonation also occurs and stabilises emulsions in the wash (1, p. 1); its extent is **OPEN**.

## Yield

The reference example gives no yield, so one is taken from related experiments. "Resin formers" are the unsaturated compounds
in the feed analysis.

| Experiment | Resin formers, wt% | Resin on feed, wt% | Resin / resin formers, *calculated* | Softening point, ring and ball |
| --- | ---: | ---: | ---: | --- |
| **Sulfuric acid, 20–40 °C** (2, Example III) | 45.7 | 36.4 | **0.80** | 43 °C |
| Aluminium chloride, 60–80 °C (2, Example I) | 45.7 | 40.5 | 0.89 | 110 °C |
| Boron trifluoride etherate, 75–80 °C, low oxygen (12, Example 2-1) | 53.1 | 43.3 | 0.82 | not stated |
| Same, without inert gas (12, Comparative Example 2) | 53.1 | 32.5 | 0.61 | not stated |

The 45.7 wt% comes from the German version of the patent (16, Example 1), because the styrene entry is missing from the online
text of (2).

**The reference uses 0.80 (ASSUMED).** Its weak point is the soft product: that experiment gave resin softening at 43 °C, not
92 °C. Harder stripping would move light polymer into the oil and lower the yield.

## Screening mass balance

**Basis:** 1 t of resin from the prepared fraction. The feed holds 37.5 wt% resin formers (1, Example).

Feed = 1,000 / (0.375 × 0.80) = **3,333 kg**. Every monomer is given the same conversion (**ASSUMED**).

| Component | Feed, wt% | Feed, kg | In resin, kg | In solvent oil, kg |
| --- | ---: | ---: | ---: | ---: |
| Benzofuran | 6.3 | 210.0 | 168.0 | 42.0 |
| Methylbenzofurans | 7.5 | 250.0 | 200.0 | 50.0 |
| Indene | 20.8 | 693.3 | 554.7 | 138.7 |
| Methylindenes | 2.0 | 66.7 | 53.3 | 13.3 |
| Styrene | 0.9 | 30.0 | 24.0 | 6.0 |
| Other, by difference | 62.5 | 2,083.3 | 0 | 2,083.3 |
| **Total** | **100.0** | **3,333.3** | **1,000.0** | **2,333.3** |

Benzofuran and its methyl homologues supply 37% of this resin. The 250 kg of resin formers in the oil may be unreacted monomer
or light polymer; the split is **OPEN**.

**Chemicals.** Acid is 0.8/40 of the feed (1, Example). **ASSUMED:** 75% of the H₂SO₄ settles out with all the acid's water,
and carbonate neutralises the rest without excess.

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Prepared fraction | 3,333.3 | **Resin** | **1,000.0** |
| Sulfuric acid, 96% (64.0 as H₂SO₄) | 66.7 | Solvent oil | 2,333.3 |
| Sodium carbonate solution, 5% (17.3 as Na₂CO₃) | 345.8 | Spent acid, counted free of organics | 50.7 |
| | | Waste water, with 23.2 of Na₂SO₄ | 354.6 |
| | | Carbon dioxide | 7.2 |
| **Total** | **3,745.8** | **Total** | **3,745.8** |

**Closure residual: 0.0 kg/t (0.000%), by construction.** The oil is set by difference, so this checks the arithmetic, not a
plant. The script below prints it.

**Left out of both sides:** adsorbent, stripping steam and its condensate, wash chemicals for the feed, and resin or oil lost to
the acid tar, the filter and vents. Real acid tar holds polymer and sulfonates, so the true resin yield is lower and the waste
is larger.

**Independent check.** In (2, Example I) the resin and the recovered solvent oil were both weighed: 81 g + 119 g from 200 g of
polymerised liquid. The reference has no such measurement.

### Sensitivity

| Case | Prepared fraction, kg/t | Solvent oil, kg/t |
| --- | ---: | ---: |
| **Reference: 37.5% resin formers, yield 0.80** | **3,333** | **2,333** |
| Yield 0.88, as stated for aluminium chloride (2, Example I) | 3,030 | 2,030 |
| Yield 0.61, as without inert gas (12) | 4,357 | 3,357 |
| Feed with 30% resin formers, the usual level named in (1, p. 1) | 4,167 | 3,167 |
| Feed and yield of (12, Example 2-1) | 2,309 | 1,309 |

```python
rf, y = 0.375, 0.80                                  # (1), ASSUMED
H, C, O, S, Na = 1.008, 12.011, 15.999, 32.06, 22.990
feed = 1000 / (rf * y); oil = feed - 1000
acid = feed * 0.8 / 40; h2so4 = 0.96 * acid
n = 0.25 * h2so4 / (2*H + S + 4*O)                   # kmol neutralised, ASSUMED 25 %
soda = n * (2*Na + C + 3*O) / 0.05
spent = 0.75 * h2so4 + 0.04 * acid
water = n * (2*Na + S + 4*O + 2*H + O) + 0.95 * soda
co2 = n * (C + 2*O)
into, out = feed + acid + soda, 1000 + oil + spent + water + co2
print(f"in {into:.1f}  out {out:.1f}  residual {abs(into - out):.3f} kg/t")
# in 3745.8  out 3745.8  residual 0.000 kg/t
```

## Library interfaces

| Item | What is shared, and what is missing |
| --- | --- |
| `coke-oven-1` | Makes both possible parents of the feed: tar, 36.7 kg per t of coke, and crude benzole, 11.15 kg per t of coke (DESIGN.md D-009). They are carried as pure naphthalene and pure benzene, so **neither stream contains benzofuran or indene**. |
| [#866 brief](866-benzene-crude-benzole.md), crude benzole | Same parent stream, neighbouring cut. Its feed boils at about 60–150 °C and leaves the heavy ends out. **Those heavy ends are one possible feed here.** Indene sent to hydrorefining is saturated to indane and lost for resin. |
| [#743 brief](743-anthracene.md), anthracene | Same tar, no shared cut: it uses the oil boiling at 300–350 °C. Both need the primary tar distillation of #1253. |
| [#1523 brief](1523-hydrocarbon-resins.md), hydrocarbon resins | Same chemistry and similar equipment, but a petroleum feed. **A resin flowsheet should be built once and reused.** This brief owns only the coke-oven feed and the benzofuran content. |
| `chemicals/chemicals.yaml` | Has `coal-tar` and `crude-benzole`. It has no entry for benzofuran, indene or the resin. |

**Feed supply is the main question.** The Hazardous Substances Data Bank gives about 0.01% benzofuran in coal tar (17). With
1.4 Mt/a of coke from `coke-oven-1`, that is only 5 t/a of benzofuran in the tar, enough for about 24 t/a of this resin
(*calculated*). A 5,000 t/a unit would need 1,050 t/a.

Another source points the other way: the handbook gives about 6% for indene and benzofuran together in dewatered tar (11). The
two do not fit easily, and neither covers the benzole, whose content is unknown. **Until an analysis settles this, no link from
`coke-oven-1` to a resin plant can be sized.**

## Co-products and allocation

- **Solvent oil** leaves at 2.3 times the resin mass. It is a possible solvent or fuel. Buyer, specification and price are
  **OPEN**.
- **Rule:** the [system model](../system-model.md), section 2, step 3, asks for economic allocation when the highest price per kg
  is more than five times the lowest, and for mass otherwise. Without prices the choice stays **OPEN**.
- **Why it matters:** by mass, the resin carries only 30% of the joint burden (*calculated*). If the oil turned out to be a
  waste, the resin would carry all of it.
- **Acid tar and spent adsorbent** are wastes, not products. Their treatment is **OPEN**.

## Hazards

**Not assessed.** Points for a later study:

- Benzofuran is classed by IARC as possibly carcinogenic to humans, Group 2B (4). Exposure in resin production is named there.
- The polymerisation is fast and strongly exothermic, and overshooting temperature is a stated problem (1, p. 1). Cooling and
  acid dosing need interlocks. No heat of reaction for this mixture was found.
- Concentrated acid, flammable aromatics and acid tar occur together. Sulfur dioxide from the acid tar is a possible emission
  (engineering judgement).

## Open questions

**Tier 1 (screening inventory): these block even a first dataset.**

1. Mass of 126–200 °C fraction per tonne of tar and of crude benzole, with its benzofuran and indene content.
2. Resin yield and softening point measured in the same sulfuric acid run, preferably at plant scale.
3. Steam for stripping and heat for feed distillation. No figure was found.
4. Mass, composition and treatment of acid tar and spent adsorbent.
5. Use and price of the solvent oil, for allocation.

**Tier 2 (flowsheet).**

1. Current producers of the coal-based resin, their catalyst and capacity. What share of the 46,000 t/a at Duisburg is it?
2. Alkali and acid use in feed washing, and the fate of recovered phenols and bases.
3. Heat of polymerisation, kinetics, and the link between temperature, chain length and softening point.
4. Split of the unconverted 20% between monomer and light polymer.

**Tier 3 (engineering and review).**

1. Product limits of YB/T 5093-2016 or a producer's data sheet.
2. Residual benzofuran in the resin, vent emissions and waste-water load.
3. Materials for the acid section, reaction calorimetry and a HAZOP.

**Next deliverable:** one assay of a heavy benzol or carbolic-oil cut with its yield per tonne of coke. If none can be found,
fold this product into #1523 as a feed variant and close the candidate.

## Source register

Only facts were taken from these sources, in our own words. Patents were read as machine text on Google Patents unless noted.

1. [PL 50922 B1](https://patents.google.com/patent/PL50922B1/pl), Instytut Ciężkiej Syntezy Organicznej, published 1966
   ([PDF](https://patentimages.storage.googleapis.com/64/eb/f7/963dea0ad0bd85/PL50922B1.pdf)). P. 1: prior practice, heat
   release, emulsions. P. 2: softening ranges, and the single example.
2. [PL 149686 B1](https://patents.google.com/patent/PL149686B1/pl), Instytut Chemii Przemysłowej, filed 1987. Description:
   sulfuric acid process used in Poland. Examples I to III and Table 1.
3. [ETDEWEB record 5289516](https://www.osti.gov/etdeweb/biblio/5289516), abstract of a paper on coumarone-indene resin
   production in *Przemysł Chemiczny* 60(3), 1981. Only the abstract was read.
4. [IARC summary, Volume 63 (1995), p. 431](https://inchem.org/documents/iarc/vol63/benzofuran.html), sections 5.1 and 5.5. The
   full monograph could not be opened.
5. [Rain Carbon, NOVARES product overview](https://www.novares.de/en/products/), entry for the C series. Read December 2026.
6. [YB/T 5093-2016, public standard record](https://std.samr.gov.cn/hb/search/stdHBDetailed?id=8B1827F24161BB19E05397BE0A0AB44A),
   scope statement and status. The standard itself was not read.
7. [ATSDR, Toxicological Profile for 2,3-Benzofuran](https://www.atsdr.cdc.gov/ToxProfiles/tp25-c4.pdf), chapter 4, pp. 41–42.
   US government report.
8. [US 4,380,654](https://patents.google.com/patent/US4380654A/en), FMC. Description of the catechol route; Example 1.
9. [CN 105693666 A](https://patents.google.com/patent/CN105693666A/en), machine translation. Examples in 500 mL and 250 mL vessels.
10. [21 CFR 172.215](https://www.ecfr.gov/current/title-21/section-172.215), paragraphs (a) and (b). US federal regulation.
11. [Handbook chapter on coumarone-indene polymers](https://bibliotekar.ru/spravochnik-52/12.htm) (in Russian), section 1. Undated
    online copy of a book on polymers in construction; weak source, used for one plant name, the corrosion remark and one tar
    content.
12. [EP 0 323 609 A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP0323609NWA2/document.pdf), Nippon Oil, pp. 3–4,
    Example 2, Comparative Example 2 and Table 2. Checked against the text of the US version,
    [US 4,946,915](https://patents.google.com/patent/US4946915A/en).
13. [PL 100618 B1](https://patents.google.com/patent/PL100618B1/pl), Example I, tubular reactor.
14. [Information for neighbours, Duisburg-Meiderich site](https://raincarbon.com/Upload/PDF/information-for-our-neighbors-at-duisburg.pdf)
    (in German), p. 9. Undated; the file was last changed in March 2024. A company statement of capacity, not of output.
15. [US EPA, carbofuran reregistration document](https://archive.epa.gov/pesticides/reregistration/web/pdf/carbofuran_red.pdf), PDF
    pp. 13 and 15.
16. [DE 3818914 A1](https://patents.google.com/patent/DE3818914A1/de), German version of (2), feed analysis in Example 1.
17. [PubChem, benzofuran, CID 9223](https://pubchem.ncbi.nlm.nih.gov/compound/1-benzofuran), Hazardous Substances Data Bank
    entry, methods of manufacturing. The entry credits Ullmann's Encyclopedia; the figure was taken from the public entry.

Atomic weights in the script are the abridged IUPAC values. [Ullmann's Encyclopedia](https://doi.org/10.1002/14356007) is the
discovery pointer of the issue and was not consulted.
