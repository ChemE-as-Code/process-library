# Natural dyes: annatto norbixin powder from bought seed

[Issue #1375](https://github.com/ChemE-as-Code/process-library/issues/1375) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity and review *not assessed*

**Proposal: model norbixin food colour powder, 40% norbixin, made from dried annatto seed (*Bixa orellana*) with
aqueous potassium hydroxide and sulphuric acid.** The seed is bought. No organic solvent is used.

Per kilogram of powder, *calculated* below from sourced and ASSUMED inputs:

- **About 16 kg of seed** is needed, and nearly all of it leaves again as wet spent seed.
- **About 1.6 kg of KOH and 1.5 kg of sulphuric acid** are used. They end up as about 2.5 kg of potassium sulphate in
  the wastewater, more salt than product. This holds only if the alkali solution is reused between extraction stages
  (ASSUMED). Three washes with fresh solution would triple the KOH.
- **Yield is the main uncertainty.** A laboratory study recovered about 65% of the pigment, against 86% in the reference
  case. That would raise the seed demand to about 21 kg.
- **Energy is a placeholder.** No open plant record of heat or electricity was found (**OPEN**).

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
our arithmetic, and **OPEN** what we could not source. Tonnes are metric.

## Route screen

| Colourant | Commercial evidence found | Decision |
| --- | --- | --- |
| **Annatto: norbixin powder** | An FAO assessment calls acid-precipitated norbixin an article of commerce that is replacing direct seed extracts [1, § 3.2.1b]. New Max Industrial, Brazil, sells norbixin powder and states 1,200 t/a of annatto [5] | **Keep.** Open sources describe every main step, and one gives a plant effluent analysis |
| Cochineal: carmine | Chr. Hansen reported in 2013 that it makes carmine and carminic acid products in Peru [8] | Defer. The best alternative, but no open plant balance was found |
| Black carrot: anthocyanin concentrate | Döhler reported in 2012 its own processing plant in Akkent, Turkey [9] | Defer. Closer to juice concentration than to dye manufacture |
| Turmeric: curcumin | Sami Labs opened a second curcumin extraction plant near Bangalore in 2017. The report gives 25 tons of capacity without a time basis [10] | Defer. The product named is a supplement ingredient, and the route is solvent extraction |
| Plant indigo | Stony Creek Colors, Tennessee, grows indigo for commercial denim [11] | Defer. The dye molecule belongs to brief 1042, which already lists a plant-based variant |

These are company or trade press statements, not audited data. Whether each plant still runs is **OPEN**.

**Deployment of the selected route is only partly verified.** The grade is traded and the route is described as
industrial practice, but no named plant was found that publicly states it runs exactly this sequence (**OPEN**).

### Overlap with the library

- **Synthetic indigo is out of scope.** It belongs to [1042](1042-indigo-dyes.md).
- [1193](1193-dyes-general-survey.md) covers a synthetic reactive textile dye, C.I. Reactive Black 5.
- [854](854-artists-colors.md) covers titanium white paint made from bought pigment.
- No folder in `processes/` makes a natural colourant.

This brief therefore owns one distinct product: **acid-precipitated annatto norbixin**.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Name | Annatto norbixin, E 160b(ii), alkali-processed and acid-precipitated, also called Annatto F | [2], [3, Annex II] |
| Norbixin content | **40%** by mass. The legal minimum is 35% | Target and minimum [1, Table 3], EU minimum [3, Annex II] |
| Check on strength | A sample tested for JECFA held 41.5% | [4] |
| Form | Dark red-brown to red-purple milled powder | [3, Annex II] |
| Moisture | 5% **ASSUMED** | A sales limit is **OPEN** |
| Use | Colour for water-based foods such as cheese | [1, § 3.2.1b] |
| Metals limits | As 2, Pb 1, Hg 1 and Cd 0.5 mg/kg at most | [3, Annex II] |

The rest of the powder is co-extracted seed solids, pigment breakdown products, moisture and residual salt. Its split is
**OPEN**. Textile use of this grade was not studied.

**Functional unit: 1 kg of powder at 40% norbixin, unformulated, at the plant gate.** Multiply by 2.5 for 1 kg of
contained norbixin. State which basis is used, because sellers also offer liquids and weaker powders.

## Boundary

| | Items |
| --- | --- |
| Bought in | Dried, threshed annatto seed, KOH, sulphuric acid, process water, electricity, fuel or steam, packaging |
| **Inside** | Seed receipt and cleaning, alkaline extraction, seed removal, clarification, hydrolysis, acid precipitation, filtration and washing, drying, milling, packing |
| Outside | Growing, harvesting, threshing and drying of seed, blending with carriers, making liquid colours, dyeing of textiles, use in food, **neutralisation and all further treatment of wastewater** |
| Leaving | Powder, wet spent seed, clarification sludge, **untreated acidic wastewater**, dryer vapour |

**Spent seed carries no credit.** No sale was sourced, so treat it as waste in the first model. Its outlet and price are
**OPEN**.

## Process steps

1. **Extract.** Stir whole seed with about 5% (m/v) KOH, one part seed to two parts solution. Return the seed for further
   extraction until more than 90% of the pigment is removed [6]. Reference: three stages in countercurrent (ASSUMED), see
   [Liquor and alkali](#liquor-and-alkali-over-repeated-extraction). The FAO assessment describes this abrasion as cold [1, Table 3].
2. **Separate.** Screen out the seed, then centrifuge off co-extracted impurities [6].
3. **Hydrolyse.** Heat to about 70 °C, which converts bixin into the dissolved norbixin salt [6]. Cool and filter.
4. **Precipitate.** Add sulphuric acid to below pH 4. Norbixin becomes insoluble [6].
5. **Filter and wash.** Wash water is an ASSUMED quantity.
6. **Dry and mill.** Use tray dryers at 70 °C or below [6], because the pigment degrades with heat.

Overall reaction, with bixin written as C₂₅H₃₀O₄:

- Hydrolysis: C₂₅H₃₀O₄ + 2 KOH → C₂₄H₂₆K₂O₄ + CH₃OH + H₂O
- Precipitation: C₂₄H₂₆K₂O₄ + H₂SO₄ → C₂₄H₂₈O₄ + K₂SO₄

Molar masses are 394.51 for bixin and 380.48 for norbixin, so 1 kg of bixin gives at most 0.964 kg of norbixin
(*calculated*). NaOH also works. KOH is chosen because the best data use it.

## Mass balance

### Inputs to the calculation

| Quantity | Value | Basis |
| --- | --- | --- |
| Bixin in seed | 3.0% as received | Minimum that most Brazilian buyers require. Some accept 2.5% [7]. Applying it to wet mass is **ASSUMED** |
| Seed moisture | 10% | Upper end of the 8–10% trade range [7] |
| Extraction recovery | 90% | Industrial description, "more than 90%" [6] |
| Recovery after extraction | 95% | **ASSUMED**, all losses to wastewater |
| Fresh alkali solution, total over all stages | 2 m³ per t of seed | **ASSUMED** countercurrent use. The source gives 1:2 for one contact, not a total [6] |
| Alkali, total over all stages | 100 kg KOH per t of seed | *Calculated*: 2 m³/t at 5% (m/v), so it carries the same assumption |
| Solution density | 1.04 t/m³ | **ASSUMED** |
| Acid | 5% above the KOH equivalent, bought at 98% | **ASSUMED** |
| Wash water | 0.5 m³ per t of seed | **ASSUMED** |
| Liquor held by spent seed | 0.25 t per t of seed | **ASSUMED**. Its alkali is ignored when sizing the acid |
| Clarification sludge | 40 kg wet, 10 kg dry, per t of seed | **ASSUMED** |
| Dissolved seed solids in wastewater | 30 kg per t of seed | **ASSUMED** |
| Filter cake | 25% solids | **ASSUMED** |

### Liquor and alkali over repeated extraction

The source gives one part seed to two parts solution, and says the seed goes back for more extraction [6]. It does not
give the number of stages or the total solution used. For the sister bixin process, which it calls similar at this step,
it names a countercurrent system [6]. The total therefore depends on how the solution moves:

| Arrangement, three stages (ASSUMED) | Fresh solution, m³ per t of seed | KOH, kg per t of seed | KOH, kg per kg of powder |
| --- | ---: | ---: | ---: |
| **Countercurrent, reference** | **2** | **100** | **1.62** |
| Fresh solution at every stage | 6 | 300 | 4.85 |

Totals are *calculated*. Both rows assume the same 90% extraction.

- **Countercurrent (ASSUMED):** fresh solution enters only at the last stage and meets nearly spent seed. The same
  solution then passes to the earlier stages. Each contact sees about 2 m³/t, but only 2 m³/t is bought in total.
  No KOH top-up between stages is included (ASSUMED).
- **Fresh solution each time:** the total is 2 m³/t times the number of stages. Acid rises in the same ratio, from 1.51 to
  4.54 kg of 98% acid per kg of powder (*calculated*).
- **Why countercurrent:** the source's limit of 2.5 m³ of effluent per t of seed [6] leaves no room for 6 m³ of solution.
  This is our inference, since the limit is quoted for the sister process. Stage count, carry-over and actual KOH use
  are **OPEN**.

### Pigment

| Step, per t of seed | kg (*calculated*) |
| --- | ---: |
| Bixin in seed | 30.0 |
| Bixin extracted | 27.0 |
| Norbixin formed, full conversion ASSUMED | 26.0 |
| Norbixin in powder | 24.7 |
| **Powder at 40%** | **61.8** |

Overall pigment recovery is 85.5%.

### Overall balance

| Stream | kg per t of seed | kg per kg of powder |
| --- | ---: | ---: |
| *In* | | |
| Annatto seed | 1,000 | 16.2 |
| KOH, 100% basis | 100 | 1.62 |
| Sulphuric acid, 98% | 94 | 1.51 |
| Water in the alkali solution | 1,980 | 32.0 |
| Wash water | 500 | 8.1 |
| **Total in** | **3,674** | **59.4** |
| *Out* | | |
| **Norbixin powder** | **62** | **1.00** |
| Wet spent seed | 1,149 | 18.6 |
| Clarification sludge | 40 | 0.6 |
| Water evaporated in the dryer | 173 | 2.8 |
| Untreated acidic wastewater, by difference | 2,250 | 36.4 |
| **Total out** | **3,674** | **59.4** |

All values are *calculated*. The wastewater closes the balance, so closure does not test the assumptions. Its potassium
sulphate is about 155 kg per t of seed, or 2.5 kg per kg of powder. Methanol from the hydrolysis is about 2.2 kg per t of
seed, counted in the wastewater here. Its split to air is **OPEN**.

**The balance stops before neutralisation.** The wastewater row is the stream as it leaves precipitation and washing, with
its excess acid. No neutralising agent, and no salt or sludge from it, is counted in any row.

### How sensitive is it?

| Case | Change | Seed, kg/kg powder | KOH, kg/kg powder |
| --- | --- | ---: | ---: |
| Reference | | 16.2 | 1.62 |
| Poorer seed | 2.5% bixin | 19.4 | 1.94 |
| Richer seed | 4.0% bixin | 12.1 | 1.21 |
| Laboratory recovery | 65.7% overall | 21.0 | 2.10 |
| No reuse of solution | Fresh solution in three stages | 16.2 | 4.85 |
| Laboratory alkali ratio | 38.5 kg KOH per t of seed | 16.2 | 0.62 |

All results are *calculated*. The two laboratory cases come from a thesis that extracted 200 g batches at about 26 °C and
precipitated with hydrochloric acid [12]:

- **Recovery.** Seed with 5.78% bixin gave 5.89% of its mass as colour solids holding 64.47% pigment, counted as bixin
  [12, Tables 4.2, 4.11 and 4.12]. That is 65.7% recovery (*calculated*). It was one pass in one rig, so it is a low case
  and not a forecast for repeated extraction.
- **Alkali.** Another run used 0.5% KOH at 7.7 mL per g of seed [12, Table 4.10], or 38.5 kg per t (*calculated*). It saves
  alkali but needs 7.7 m³ of solution per t of seed, almost four times the reference.

### Check against real wastewater

- **Volume agrees.** The industrial description gives up to 2.5 m³ of effluent per t of seed [6]. It says this about the
  sister process that recovers bixin without heating. The balance gives about 2.2 m³.
- **Salt does not settle the alkali demand.** Raw effluent from an annatto dye plant held 10.8 g/L of sulphate and
  15.3 g/L of chloride at pH 1.9. After filtering, chloride was only 0.45 g/L [13, §§ 2.2 and 3.1]. At 2.5 m³/t, these
  correspond to 92 kg of KOH per t of seed unfiltered and 31 kg filtered (*calculated*). The reference is 100 kg/t, so it
  probably sits at the high end. Three stages with fresh solution, at 300 kg/t, fit these figures even less.
- **Pigment loss may be far larger than assumed.** The same effluent held 31.9 g/L of norbixin equivalent, and 4.7 g/L
  after filtering [13, § 3.1]. At our volume, the filtered value alone is about 11 kg per t of seed, against the 1.3 kg
  assumed (*calculated*). The sample point and that plant's product mix are not known.

Total organic carbon was 4.8 g/L [13, § 3.1]. Measured flow, salt and pigment from one plant are the most valuable missing
data.

## Energy

| Demand | Per t of seed | Per kg of powder | Basis |
| --- | ---: | ---: | --- |
| Heating extract from 25 to 70 °C | 344 MJ | 5.6 MJ | *Calculated*: 1.83 t at 4.18 kJ/(kg K), no heat recovery (ASSUMED) |
| Drying the cake | 875 MJ | 14.1 MJ | *Calculated*: 437 MJ for evaporation and warming, 50% dryer efficiency (ASSUMED) |
| **Heat, total** | **1,219 MJ** | **19.7 MJ** | Boiler losses excluded |
| Electricity | 60 kWh | 1.0 kWh | **ASSUMED** placeholder for stirring, centrifuge, pumps, fans and mill |

Drying uses 2.36 MJ/kg for evaporation and 3.5 kJ/(kg K) to warm the cake from 25 to 60 °C (**ASSUMED**). Cooling after
hydrolysis and measured utilities are **OPEN**. Wastewater treatment energy is outside the boundary. Do not use the electricity value for a design.

## Emissions and waste

- **Wastewater** is acidic, coloured, salty and organic. It leaves the boundary untreated, and it is not fit for discharge
  in that state. A later life cycle model must add its treatment as a separate downstream process.
- **Neutralisation is outside.** The 5% acid excess alone is 4.4 kg of H₂SO₄ per t of seed. It would need about 5.0 kg of
  KOH, or 0.08 kg per kg of powder (*calculated*, for scale only). Real demand may be higher, because alkali carried out
  with the spent seed is ignored when sizing the acid. Reagent, salt, sludge and discharge quality are **OPEN**.
- **Sulphate removal is outside** too. The industrial description names chemical precipitation as the main method and
  calls it costly [6].
- **Spent seed** is wet and alkaline. Feed, compost or fuel use needs evidence (**OPEN**).
- **Dust** from seed and powder handling needs collection. Quantity and explosion data are **OPEN**.

## Plant size

Proposed: **1,200 t/a of seed, giving about 74 t/a of powder** (*calculated*). The seed figure borrows the annatto output
that New Max states [5]. Using it all for this product is **ASSUMED**. New Max does not say so, and also sells bixin.
For scale, the FAO assessment estimated in 2006 that food colour uses about 7,500 t/a of seed worldwide [1, § 2].

## Open items before a process folder

1. A producer's yield from seed to powder, with the seed assay and its moisture basis.
2. Number of extraction stages, total fresh solution, alkali reuse between stages, and actual acid use.
3. Wastewater volume, acidity, salt and pigment at a known sample point, and its treatment.
4. Metered heat and electricity.
5. A product specification with moisture, ash and residual salt.
6. A named plant that confirms this route.
7. Kirk-Othmer "Dyes, Natural": edition, DOI and sections were not checked. No value here comes from it.

## Source register

Accessed 31 December 2026. Only facts are used, restated in our own words. No table, figure or text was copied.

| Key | Source and URL | Part consulted | Reuse terms applied |
| --- | --- | --- | --- |
| 1 | [FAO/JECFA, Annatto extracts, Chemical and Technical Assessment, 2006](https://www.fao.org/3/a-at973e.pdf) | § 2, §§ 3.2.1–3.2.2, Table 3 | FAO copyright, facts only |
| 2 | [FAO JECFA Monographs, alkali-processed norbixin, acid-precipitated](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/monograph4/additive-036-m4.pdf) | Synonyms, definition | FAO copyright, facts only |
| 3 | [Commission Regulation (EU) 2020/771](https://www.legislation.gov.uk/eur/2020/771/data.html) | Annex II, acid-precipitated norbixin | Public legislation, facts only |
| 4 | [WHO Food Additives Series 52, Annatto extracts](https://www.inchem.org/documents/jecfa/jecmono/v52je03.htm) | List of tested materials | WHO copyright, facts only |
| 5 | [New Max Industrial, Natural colorants](https://newmaxindustrial.com.br/en/produto/corantes-naturais/) | Company and product text | Company copyright, own claims, facts only |
| 6 | [O Urucum, Extração de pigmentos](https://www.ourucum.com.br/extracao-de-pigmentos) (Portuguese) | Alkaline extraction and norbixin powder sections | Copyright, facts only. Specialist website, not a plant record |
| 7 | [Nazaré and Martins, 1999, Embrapa](https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/976944/1/Norbixina.pdf) (Portuguese) | Introduction, p. 68 | Copyright, facts only |
| 8 | [Food Ingredients First, Chr. Hansen in Peru, 2013](https://www.foodingredientsfirst.com/news/chr-hansen-celebrates-10-years-in-peru.html) | Article text | Copyright, facts only |
| 9 | [Food Ingredients First, Döhler black carrot colours, 2012](https://www.foodingredientsfirst.com/news/doehler-expands-color-portfolio-with-100-natural-red-hues.html) | Article text | Copyright, facts only |
| 10 | [NutraIngredients, Sami Labs curcumin plant, 2017](https://www.nutraingredients-usa.com/Article/2017/10/12/Sabinsa-parent-company-opens-new-curcumin-extraction-facility) | Article text | Copyright, facts only |
| 11 | [Trellis, Stony Creek Colors](https://trellis.net/article/feeling-blue-how-entrepreneur-revitalized-natural-dye-industry/) | Article text | Copyright, facts only |
| 12 | [M. L. A. da Silva, master's thesis, UFPA, 2006](https://ppgcta.propesp.ufpa.br/ARQUIVOS/dissertacoes/2006/Manoel%20da%20Silva.pdf) (Portuguese) | § 3.2, Tables 4.2 and 4.10–4.12 | Copyright, facts and our own arithmetic only |
| 13 | [Rosa et al., Global NEST Journal 26(10), 06047, 2024](https://journal.gnest.org/system/files/2024-11/gnest_06047_final.pdf) | §§ 2.2 and 3.1 | Copyright, facts only |

**Not reached:** a [study of ozone treatment of annatto wastewater](https://www.mdpi.com/2227-9717/13/3/824) and an
[annatto biorefinery life cycle assessment](https://mdpi.com/2071-1050/15/4/3079) refused our crawler. A
[Peruvian carmine plant thesis](https://tesis.pucp.edu.pe/server/api/core/bitstreams/a3c3dfac-b7c0-4427-a71c-45474d4253b4/content)
did the same. Their data remain **OPEN**, and nothing here relies on them.
