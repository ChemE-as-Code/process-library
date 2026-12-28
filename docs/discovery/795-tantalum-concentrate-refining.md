# Tantalum concentrate refining to potassium fluorotantalate

[Issue #795](https://github.com/ChemE-as-Code/process-library/issues/795) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P2**.
Unreviewed discovery brief. No process ID reserved. Maturity not assessed.

Labels: **ASSUMED** is a screening choice, *calculated* follows from the stated inputs, **OPEN**
is missing. Numbers in brackets refer to the [source register](#source-register).

## Two boundaries, one first model

| | A. Ore to concentrate | B. Concentrate to salt or oxide |
|---|---|---|
| Work done | Gravity and magnetic separation, no chemical change | Fluoride digestion, solvent extraction, precipitation |
| Named example | Pilgangoora, Australia: spirals and wet tables beside a spodumene circuit [12] | Boyertown, Pennsylvania (Cabot, later Global Advanced Metals) [1, 2, 19] |
| Outlet | Tantalite concentrate | K₂TaF₇ or Ta₂O₅, with Nb₂O₅ |
| Main difficulty | Recovery depends on the ore, and mining is shared with lithium or tin | Fluoride, radioactive residue and two products |

**Select B, starting at the drum of purchased concentrate.** Boundary B has a named plant with
published feed rate, assays and residue rates, and a patent example with matched acid charges and
yields. For A no measured plant recovery was found. A laboratory study of Abu Dabbab ore shows how
far a single stage is from a saleable grade: 85.70% Ta₂O₅ recovery at only 2.00% Ta₂O₅ [13, abstract].
A needs its own model, with the burden shared between tantalite and the host mineral.

| Basis of the first model | Value |
|---|---|
| Feed assay, dry | 33.9% Ta₂O₅, 39.3% Nb₂O₅, 0.9% TiO₂, rest other impurities [4, col. 3 ll. 14–16] |
| Outlet | Dry K₂TaF₇ crystals, taken as pure for the balance (**ASSUMED**) |
| Functional unit | 1 t Ta contained in K₂TaF₇, which is 2,167 kg of salt (*calculated*) |
| Co-product | Calcined Nb₂O₅ |
| Scale | 111 t/year contained Ta (**ASSUMED**), about 425 t/year of concentrate (*calculated*) |
| Product grade | Impurity limits **OPEN** |

The feed is richer in Nb than a typical tantalite, for which a patent gives 1–10% Nb
[6, col. 4 ll. 23–25]. It is used because its acid charge and yields
belong together. Its 73.2% combined oxides lie within the 20–80% range (45% average) reported for
Boyertown [1, p. 3].

**Fit with the metal brief.** [The tantalum metal brief (#1708)](1708-tantalum-metal-powder.md)
starts with purchased dry K₂TaF₇ and uses 2,403.978 kg per tonne of powder. At 1.11 t contained Ta,
this outlet delivers 2,405 kg (*calculated*). The 0.1% difference comes from that brief's rounded
atomic masses. The outlet and the scale therefore match. The impurity specification does not yet:
#1708 leaves its Nb, Fe and oxygen limits open too. This brief stops before sodium reduction, powder
and metal.

## Route choice

| Route | Evidence | Decision |
|---|---|---|
| HF with H₂SO₄, MIBK extraction | Boyertown [1, pp. 4–5]; three US plants with digestion and extraction in EPA's survey [3, p. 4358] | **Select** |
| HF-only digestion, MIBK extraction, H₂SO₄ wash of the loaded organic | Mixer-settler example with about five stages; the sulfuric-acid-free raffinate still contains 215 g/L fluorine and goes to HF recovery [5, col. 2 l. 63–col. 3 l. 33] | First variant, keeps sulfate out of the raffinate |
| HF with H₂SO₄ digestion, pyrohydrolysis of strip liquors and raffinate | Patent example returns HF for the next charge [4, col. 3 l. 40–col. 5 l. 35] | Later variant, furnace energy **OPEN** |
| NH₄HF₂ with H₂SO₄ | Beaker tests: 97% Ta dissolution from a synthetic concentrate [8, col. 3 ll. 53–66] | Reject for now, no plant data |
| Pressure alkali decomposition, low-acid leach, sec-octanol | Laboratory work on tantalum slag, K₂TaF₇ above 99.99% [10, §§3.3–4] | Reject for now, different feed |
| Chlorination and distillation | EPA reported no commercial use because the chlorides were hard to separate [3, p. 4352] | Reject for this feed |

**The HF-only variant is not free of sulfuric acid.** "HF-only" describes the digestion. The loaded
MIBK is still washed with dilute H₂SO₄ (12 N in the example), and the spent wash acid is kept apart
from the raffinate and needs its own recovery or gypsum outlet [5]. The net sulfate saving is **OPEN**.

**Extractant: MIBK.** MIBK, tributyl phosphate, cyclohexanone and 2-octanol are all in industrial
use [11, §1]. MIBK is chosen because it is the one documented at the named plant and in the patents
used here. Its cost is known: about 2 wt% solubility in water and a 14 °C flash point, so
mixer-settlers must suit an explosive atmosphere. Tributyl phosphate is safer in both respects but
is viscous and extracts Ta and Nb less well [11, §1]. 2-Octanol is the first alternative to test
once distribution data are in hand.

## Flowsheet

1. **Mill and digest.** Boyertown grinds in a closed circuit and dissolves the feed in heated
   digesters with a packed-bed scrubber on the vapours [1, p. 4]. A patent on the same practice
   gives 40–50 wt% HF at 70–75 °C or above and 95 to over 99% dissolution [6, col. 3 l. 53–col. 4 l. 2].
2. **Filter.** U and Th stay in the cake as insoluble UF₄ and ThF₄ [1, p. 4].
3. **Extract.** Load Ta and Nb together into MIBK and leave Fe, Mn and Ti in the raffinate. The
   organic phase typically carries 150–200 g/L combined oxides [5, col. 1 ll. 34–37].
4. **Strip Nb, then Ta.** In one test a seven-stage strip at 1.0 : 0.7 : 0.7 feed, fresh MIBK and
   water left 0.45% tantalum in the Nb liquor and 0.03% Nb in the organic phase [9, col. 3 ll. 23–36].
   Return the MIBK to step 3.
5. **Crystallise K₂TaF₇.** Add KCl to the hot Ta liquor, cool, filter, wash and dry. A laboratory
   recipe uses 1.8 mol/L acidity, above 95 °C, and KCl at 0.85 times the Ta₂O₅ mass [10, §3.3].
   Some plants use KF instead [3, p. 4369].
6. **Precipitate Nb** with ammonia, then filter, wash and calcine to Nb₂O₅ [1, p. 4].
7. **Treat effluents** with lime. Strip and return ammonia from the Nb filtrate.

For a Ta₂O₅ outlet, replace step 5 by ammonia precipitation and calcination. Steps 1–4 stay the same.

## Screening balance

Equations (written for the pentoxides; the mineral's FeO and MnO also consume HF):

- Digestion: Ta₂O₅ + 14 HF → 2 H₂TaF₇ + 5 H₂O
- Digestion: Nb₂O₅ + 10 HF → 2 H₂NbOF₅ + 3 H₂O
- Tantalum salt: H₂TaF₇ + 2 KCl → K₂TaF₇ + 2 HCl
- Niobium oxide, overall: 2 H₂NbOF₅ + 10 NH₃ + 3 H₂O → Nb₂O₅ + 10 NH₄F
- Lime: 2 NH₄F + Ca(OH)₂ → CaF₂ + 2 NH₃ + 2 H₂O, and 2 HF + Ca(OH)₂ → CaF₂ + 2 H₂O

The Nb complex may also be written H₂NbF₇ [1, p. 4]. The choice changes the stoichiometric minimum,
not the fluoride charge used below.

**Yields.** Ore to strip liquor: 96% Ta and 97% Nb [4, col. 3 ll. 28–33]. Recomputed from the
patent's volumes and grades: 96.4% and 96.7%. **ASSUMED** 98% crystallisation yield for Ta and 99%
precipitation yield for Nb, with no recycle of mother liquor. Atomic masses are from [14].

### Tantalum and niobium

*Calculated*, kg of element per tonne Ta in product. Concentrate feed is
1,000 / (0.98 × 0.96 × 0.339 × 0.81897) = 3,829 kg dry.

| Stream | Ta | Nb |
|---|---:|---:|
| **In: concentrate** | **1,062.9** | **1,051.8** |
| K₂TaF₇ product | 1,000.0 | 0 (**ASSUMED**) |
| Nb₂O₅ product (1,445 kg) | 0 (**ASSUMED**) | 1,010.0 |
| Digestion residue and raffinate together | 42.5 | 31.6 |
| Salt mother liquor | 20.4 | 0 |
| Nb filtrate | 0 | 10.2 |
| **Out** | **1,062.9** | **1,051.8** |

The split between residue and raffinate is **OPEN**. Putting all of it in the residue would give
5.8% Ta and 4.3% Nb in the dry cake. A patent reports at most about 3.6% and 3.0%
[6, col. 4 ll. 38–41], so part of the loss probably leaves elsewhere or the residue is larger.

### Reagents

| Input | kg per t Ta | Basis |
|---|---:|---|
| HF, as 100% | 3,626 | 1,100 L of 70% acid per t ore [4, col. 3 l. 17], density 1.23 kg/L **ASSUMED** |
| H₂SO₄, as 100% | 4,833 | 700 L concentrated acid per t ore [4, col. 3 ll. 17–18], 98 wt% and 1.84 kg/L **ASSUMED** |
| Water to digestion | 7,657 | 2,000 L per t ore [4, col. 3 l. 18], 1 kg/L **ASSUMED** |
| KCl | 1,059 | 0.85 × Ta₂O₅ in strip liquor [10, §3.3], 1.26 times stoichiometric (*calculated*) |
| NH₃, gross | 1,534 | 1 mol per mol F in the Nb liquor (**ASSUMED**), before recovery |
| Ca(OH)₂, as 100% | 9,341 | Stoichiometric for fluoride 5,281, sulfate 3,651 and HCl 409 (**ASSUMED** full treatment, no HF recovery) |
| MIBK make-up | **OPEN** | Circulation about 25 m³, scaled per kg of oxides from [5, col. 2 l. 67–col. 3 l. 2] |

The HF charge is 1.85 times the minimum of the two digestion equations (*calculated*). It can be
checked against another patent with a similar ore (36.4% Ta₂O₅, 35.6% Nb₂O₅): 1.25 kg of 70% HF per kg
of ore [7, col. 16 ll. 35–39] gives 875 kg HF per tonne, 8% below the 947 kg used here.

### Fluoride

*Calculated*, kg F per tonne Ta in product.

| Stream | F | Basis |
|---|---:|---|
| **In: HF** | **3,443** | Reagent table |
| K₂TaF₇ product | 735 | 7 F per Ta |
| Salt mother liquor | 15 | Dissolved salt only. Free HF here is **OPEN** |
| Nb filtrate as NH₄F | 1,711 | F/Nb = 8.2 mol/mol in an Nb strip liquor [15, col. 3 l. 65–col. 4 l. 3] |
| Residue, raffinate and scrubber liquor | 982 | **By difference**, so this line hides any error |
| **Out** | **3,443** | |

Only 21% of the fluoride leaves in the product. At the reported range of 7.5–10 F/Nb
[15, col. 4, Table I] the Nb filtrate holds 1,569–2,086 kg and the last line moves the opposite way.

### Residue and effluent

- **Digestion residue.** Boyertown produced 2,000 kg/day from 7,250 kg/day of feed at about 30% water
  [1, pp. 3–4, 18]. Scaled, that is 1,056 kg wet or 739 kg dry (*calculated*).
- **Uranium and thorium.** The assay of the model feed is **OPEN**. With Boyertown's 2001 averages,
  0.19% U₃O₈ and 0.06% ThO₂ [1, p. 4], the feed carries 6.2 kg U and 2.0 kg Th. If all of it stays in the
  residue (**ASSUMED**), the dry cake holds 1.1% U + Th (*calculated*). The plant reported about
  1% [1, p. 18].
- **Lime sludge.** 5,565 kg CaF₂ and 8,483 kg gypsum, together 3.7 t dry per tonne of feed
  (*calculated*). A patent reports 9–10 t per tonne of raw material [5, col. 1 ll. 64–66]. Boyertown
  reported 47,000 kg/day of sludge, 6.5 times its feed [1, p. 18]. The present estimate is thus a lower
  bound: moisture, excess lime and other plant effluents are missing.
- **Wastewater.** EPA's allowances per tonne of concentrate are 9,155 L raffinate [3, p. 4461],
  13,689 L precipitation filtrate [3, p. 4462] and 6,219 L digestion scrubber liquor [3, p. 4460]. Scaled,
  these give 35, 52 and 24 m³ per tonne Ta (*calculated*). They date from the 1980s.

Total mass is not closed. Wash and strip water, dissolved gangue, scrubber chemicals and MIBK losses
must be known first. **Utilities are OPEN**: electricity, steam for digestion, ammonia stripping and
MIBK recovery, drying heat and calcination fuel. No source with a usable meter boundary was found.

## Co-products and allocation

Follow [system model section 2](../system-model.md#2-multi-functionality).

1. **Subdivide first.** KCl, crystallisation and salt drying belong to K₂TaF₇. Ammonia, Nb
   precipitation, calcination and their share of lime belong to Nb₂O₅. Milling, digestion, filtration,
   co-extraction and residue disposal are shared.
2. **Physical relationship.** None is clear for the shared part. The products are not fuels and do not
   differ by thermodynamic state.
3. **Price rule for the shared part.** Mass allocation gives 60% to K₂TaF₇ and 40% to Nb₂O₅
   (*calculated* from 2,167 and 1,445 kg). If the price ratio per kg exceeds 5, economic
   allocation applies. At exactly 5 it would give K₂TaF₇ 88% (*calculated*).

**Prices needed:** K₂TaF₇ and Nb₂O₅ per kg, same year, region and grade. Both are **OPEN**, so the
allocation is too. USGS gives an estimated 2025 tantalite price of 180 US dollars per kg of contained Ta₂O₅
[16, p. 1]. That is a feed price and cannot stand in for the salt. Ferroniobium is outside this brief
and belongs to [#785](https://github.com/ChemE-as-Code/process-library/issues/785). Niobium compounds
([#1196](https://github.com/ChemE-as-Code/process-library/issues/1196)) should share this extraction train.

## Library interfaces

| Need | Entry checked | Fit |
|---|---|---|
| HF | `hydrogen-fluoride-1` | Anhydrous product. Dilution to 70% and its heat are extra |
| H₂SO₄ | `sulfuric-acid-1` | 98.5 wt%, usable |
| NH₃ | `ammonia-1` | Liquid ammonia, usable |
| Lime | `hydrated-lime-1` | 96.9 wt% Ca(OH)₂, so divide the pure demand by 0.969 |
| KCl | `potassium-chloride-1` | Muriate of potash. Purity for tantalum salt **OPEN** |
| MIBK | None found | Purchased, gap |
| Tantalite concentrate | None found | Purchased, gap (boundary A) |

## Safety and residue outlets

**Not assessed.** Points for the hazard review:

- HF is a listed process-safety chemical in the US with a 1,000 lb threshold [17]. One tonne of contained Ta
  needs eight times that amount (*calculated*).
- MIBK is flammable, and it is handled next to HF and sulfuric acid.
- Residue with more than 0.05% U + Th counts as source material in the US [18]. Boyertown held an NRC
  licence, stored the cake in covered bins and shipped it to a uranium mill [2, p. 13]. The outlet
  for another site is **OPEN**.
- Lime sludge went to landfill under a U and Th activity limit [2, pp. 12–13]. Fluoride leaching is **OPEN**.

## Open points

1. Measured digestion charge, time, temperature and residue assay for one tantalite feed, including U and Th.
2. Distribution of Ta, Nb, Fe, Ti and HF between the acid liquor and MIBK, with stage numbers and phase ratios.
3. Crystallisation yield of K₂TaF₇ at plant scale, free HF in the Ta liquor and treatment of the mother liquor.
4. HF recovery from raffinate, and ammonia recovery from the Nb filtrate.
5. MIBK losses to raffinate, products and air. One plant's Nb strip liquors carried 0.08–0.17 kg MIBK
   per kg Nb [15, col. 4, Table I], which needs recovery.
6. Metered electricity, steam and fuel, plus water by user.
7. Impurity limits of K₂TaF₇ agreed with #1708, and prices of both products.
8. Whether Boyertown still runs this flowsheet. The process data date from 2002–2004. USGS reports a 2025
   contract there for tantalum processed directly from ore [16, p. 2].

**Next bounded deliverable:** a block flow diagram with a stream table for digestion, filtration and
the extraction train only, using sourced MIBK distribution data. It should close Ta, Nb, F and
sulfate, and replace the "by difference" fluoride line with a raffinate estimate. No process folder
before that has been reviewed.

## Source register

Only facts and numbers are restated here. No text, tables or figures were copied. For US patents, the
USPTO states that text is typically free of copyright unless a notice says otherwise.

| No. | Source | Read | Reuse terms |
|---:|---|---|---|
| 1 | US NRC, [Safety Evaluation Report, Licence SMB-920, Cabot Performance Materials](https://www.nrc.gov/docs/ML0229/ML022910443.pdf), 17 October 2002 | pp. 2–8, 15, 18, from the [Internet Archive copy](https://web.archive.org/web/2020id_/https://www.nrc.gov/docs/ML0229/ML022910443.pdf) because nrc.gov refused the download | US Government work |
| 2 | US NRC, [Renewal of Licence SMB-920, Cabot Boyertown](https://www.nrc.gov/docs/ML0415/ML041530313.pdf), 26 May 2004 | pp. 3, 12–13, [Internet Archive copy](https://web.archive.org/web/2020id_/https://www.nrc.gov/docs/ML0415/ML041530313.pdf) | US Government work |
| 3 | US EPA, [Development Document, Nonferrous Metals Manufacturing, Vol. VIII](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100NDC4.TXT), 1989 | pp. 4351–4371, 4378, 4460–4462 | US Government work |
| 4 | [US 4,309,389](https://patents.google.com/patent/US4309389A/en), HF recovery from Ta/Nb processing, 1982 | Description, example | US patent |
| 5 | [US 5,209,910](https://patents.google.com/patent/US5209910A/en), Ta/Nb recovery and separation (H.C. Starck), 1993 | In full | US patent |
| 6 | [US 5,023,059](https://patents.google.com/patent/US5023059A/en), metal and HF recovery from Ta/Nb sludge, 1991 | cols. 1–6 | US patent |
| 7 | [US 3,117,833](https://patents.google.com/patent/US3117833A/en), Ta/Nb extraction, 1964 | Feed preparation in col. 16 | US patent |
| 8 | [US 7,182,925](https://patents.google.com/patent/US7182925B2/en), NH₄HF₂ dissolution, 2007 | In full | US patent |
| 9 | [US 2,962,372](https://patents.google.com/patent/US2962372A/en), Ta/Nb co-extraction (Union Carbide), 1960 | cols. 1–3 | US patent |
| 10 | [Potassium fluorotantalate from tantalum waste slag](https://doi.org/10.3390/met12040648), Metals 12 (2022) 648 | §§3.3 and 4 | CC BY 4.0 |
| 11 | [Tantalum and niobium extraction by alkyl-acetophenone](https://doi.org/10.3390/met8090654), Metals 8 (2018) 654 | §1 and part of results | CC BY 4.0 |
| 12 | Pilbara Minerals, [Pilgangoora feasibility study announcement](https://announcements.asx.com.au/asxpdf/20160920/pdf/43b9hfcnxw18g6.pdf), 20 September 2016 | pp. 7–9 | No open licence. Route only, no numbers used |
| 13 | [Abu Dabbab ore, Falcon and magnetic separation](https://doi.org/10.1038/s41598-025-92819-7), Scientific Reports (2025) | Abstract | CC BY 4.0 |
| 14 | [`chemicals` package](https://github.com/CalebBell/chemicals), periodic table module | Values used | MIT |
| 15 | [US 4,164,417](https://patents.google.com/patent/US4164417A/en), Nb recovery from HF strip liquor (Kawecki Berylco), 1979 | cols. 1–4 | US patent |
| 16 | USGS, [Mineral Commodity Summaries 2026, Tantalum](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tantalum.pdf) | Both pages | US public domain |
| 17 | [29 CFR 1910.119, Appendix A](https://www.ecfr.gov/current/title-29/section-1910.119) | HF entry | US Government work |
| 18 | [10 CFR 40.13(a)](https://www.ecfr.gov/current/title-10/section-40.13) | Paragraph (a) | US Government work |
| 19 | US EPA, [Global Advanced Metals, Boyertown](https://19january2021snapshot.epa.gov/hwcorrectiveactionsites/hazardous-waste-cleanup-global-advanced-metals-boyertown-pennsylvania_.html), archived page of 2021 | Site description | US Government work |
| 20 | Ullmann's, [Tantalum and Tantalum Compounds](https://doi.org/10.1002/14356007.a26_071.pub2) and [Niobium and Niobium Compounds](https://doi.org/10.1002/14356007.a17_251.pub2) | Not read here, scope notes in #795 only | Licensed. Discovery pointer, no data used |
