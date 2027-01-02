---
stage: design-brief/v1
issue: 1017
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1017-gelatin.md
    issue: 1017
    author: claude
  sha256: a518c978ab0c7007ffa6bb1053572bd90838432096eb92026ab70537e0b8dc3c
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1,000 kg of gelatin at 11 % water; reference capacity 7,000 t/a (ASSUMED),
          supported by a plant reporting 565-631 t per month, and worked through to 132 t of skin per
          day and 12 extractors.
      feeds:
        state: present
        evidence: 'Per tonne of gelatin: 6,867 kg pig skin, 158 kg sulfuric acid at 96 %, 53 kg ammonia
          (as a 1 % solution), 13,734 kg conditioning water and 16,910 kg extraction water, plus resin
          regenerants, filter aid, steam and electricity.'
      product_grade_state:
        state: present
        evidence: Edible acid-processed (type A) gelatin, 250 Bloom ASSUMED against four measured pig-skin
          samples of 256-273 Bloom at 11.5 % moisture, 11 % moisture, belt-dried and blended, with the
          EU food limits (As 1, Pb 5, Cr 10 ppm and so on) listed.
      route:
        state: present
        evidence: Routes table selects pig skin by the acid route (below pH 2 for at least 5 h) with three
          named plants; lime and caustic hide routes, the bone route and fish skin are each given a pretreatment
          time and rejected, with the reasons stated (hours not weeks, no mineral co-product, better data).
      boundary:
        state: present
        evidence: 'In/Out/Outside paragraph: skin, acid, ammonia, regenerants, filter aid, water, steam
          and packaging in; slaughter, skin transport, the boiler house, biological treatment, fat refining
          and peptide or photographic use outside.'
      assumptions:
        state: present
        evidence: 'ASSUMED: 72 % of skin protein recovered read on skin protein, skin at 56 % water /
          25 % fat / 18 % protein from one example batch, 5 % extract, 20 % dryer feed, ammonia dosed
          to neutralise all the acid, skin water leaving with residue and washings, 365 days a year.'
      comparison:
        state: present
        evidence: The brief's ideal 25.1 GJ and 8.3 GJ drying are set against three named plants scaled
          by 6.87 t of skin (Klippan 3,780 kWh and 21.5 GJ, Weishardt 50.2 GJ, Ghent 49.7 GJ per tonne
          of gelatin) and against the EU band of 1,380-2,500 kWh per tonne of skin; the 2019 plant's 19.0
          m3 is shown to imply 1.1 t of skin per tonne and is rejected.
      target:
        state: present
        evidence: 'Next deliverable is named: a block flow diagram with a component balance on protein,
          fat, water, minerals, sulfate and nitrogen, showing fat, residue, spent liquor and rinse water
          as separate outlets, with points 1 to 4 settled before a PFD.'
    consistency:
      confirmed: true
      evidence: 'Recomputed the chain: 890/0.72 = 1,236 kg protein, /0.18 = 6,867 kg skin; acid 6,867x0.023
        = 158 kg (152 kg pure, 1.548 kmol) and 3.096 kmol ammonia = 53 kg giving 204 kg ammonium sulfate;
        extract 890/0.05 = 17,800 kg so 16,910 kg extraction water (2.5 kg per kg skin); dryer feed 4,450
        kg, evaporator 13,350 kg, dryer 3,450 kg. The balance table sums to 42,936 kg in and out (the
        conditioning-water row is about 30 kg below my recomputation, pure rounding of the 1 % ammonia
        solution). Energy reproduces at 3.1+1.9+10.5+1.3+8.3 = 25.1 GJ; the three plants scale exactly
        at 6.87 t of skin; 16.5-27 m3 per tonne of skin gives 113-185 m3; the yield check (650-740 lb
        from 4,000 lb = 5.4-6.2 t skin per tonne against 6.87) and the 4.9 t protein floor are right;
        12 extractors follow from 11 batches of 12.2 t on a 25.9 h cycle. The eight items agree, including
        the link between the assumed 72 % recovery and the sensitivity that makes 88 % cost about 9 t
        more evaporation.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [3] (27,000 lb of skins, 0.8% and 1.5% acid, 9:1 water over eight extractions
        in 16 h, 72/88% and 62.5/75% recovery with no basis defined, 2:1 conditioning water, 4.1-6.7%
        loss); [4] (4,000 lb batches, 680 and 740 lb located, the 650 lb not located); [5] (565-631 t/month,
        1,175 kWh, 22.4 GJ, 19.0 m³ per tonne); [8] (256-273 Bloom corrected to 11.5% moisture); [9] (17
        gal/min at 3-6% gelatin); [10] (cow bone preferred); [12] (285 to 50 Bloom). Heat of evaporation
        [11] reproduced with that package version. Unread: [1] (catalogue page and an archive frame without
        the document), [2] (service-unavailable page), [6] and [7] (empty responses). The Ullmann and
        Kirk-Othmer articles are declared unread.'
    open:
    - 'Four sources could not be read. [1] 2024 EU slaughterhouse reference document (catalogue page and
      empty archive frame only) carries the route conditions, three named pig-skin plants and their energy
      and water points; [2] its 2005 edition (service-unavailable page) carries the skin composition of
      56% water, 25% fat and 18% protein that sets the 6.9 t feed; [6] Decision 2023/2749 (empty response)
      carries the 1,380-2,500 kWh, 16.5-27 m³ and discharge ranges; [7] Regulation 853/2004 (empty response)
      carries the residue limits and storage rules. Needed: a person opens them and confirms these values,
      [2] and [1] first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Fat recovery, fat quality and the split of the single 'fat, residue and waste water' column between
      recovered fat, wet residue and effluent are later flowsheet work.
    - Evaporator effects, dryer air flow and air pre-drying, and a measured raw waste-water load, belong
      to the inventory phase.
    - Process and food safety (concentrated acid and caustic, gelatin dust, Salmonella in warm dilute
      extract) are explicitly not assessed here.
---
# Gelatin: edible gelatin from pig skin

**Unreviewed discovery brief for [#1017](https://github.com/ChemE-as-Code/process-library/issues/1017) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P2. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommendation: model edible 250 Bloom gelatin made from pig skin by the acid route.** Bloom is the standard measure of how firm a gelatin gel is. The plant buys chilled or frozen pig skin and ships dried, ground and blended gelatin. The functional unit is **1,000 kg of gelatin with 11% water**.

**Main results** (*calculated* for the reference case, per 1,000 kg of gelatin):

- **Pig skin: about 6.9 t.** The recovery behind this figure comes from a 1993 patent, not from a running plant.
- **Fat: about 1.7 t arrives with the skin.** That is more than the gelatin itself, so the fat outlet belongs in the first flowsheet.
- **Water to evaporate: about 13.4 t before drying and 3.5 t in the dryer.** The strength of the extract sets the first figure.
- **Plant energy: about 3,800 kWh of electricity and 22 GJ of heat**, scaled from one named Swedish plant. A French and a Belgian plant use less electricity and more than twice the heat.
- **Waste water: about 113 to 185 m³**, from the EU performance range for plants that use only pig skin.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data. Patents are cited as column:line. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Grade | Edible, acid-processed (type A) | Our choice |
| Gel strength | 250 Bloom | **ASSUMED**. Four pig-skin samples measured 256 to 273 Bloom after correction to 11.5% moisture [8, Table 5, 11:12–22] |
| Moisture | 11% by mass | Usual value; the range is 9 to 15% [1, p. 391] |
| Dry solids | 890 kg per functional unit, all counted as protein | *Calculated*. Product ash is **OPEN** and left out |
| Form | Belt-dried, ground, blended from several extracts | [1, p. 391] |
| Limits for food use in the EU | As 1, Pb 5, Cd 0.5, Hg 0.15, Cr 10, Cu 30, Zn 50, SO₂ 50 and H₂O₂ 10 ppm | [7, Annex III, Section XIV, Chapter IV] |

**State moisture with every Bloom value.** The patent that reports the four samples corrects Bloom by 5 g for each 1% of moisture [8, 9:24–31].

**Each extraction gives weaker gelatin than the one before.** In one five-step bone example the gel strength fell from 285 to 50 Bloom [12, 5:47–52]. A plant therefore blends extracts to reach a grade. The share of the output that can be sold at 250 Bloom is **OPEN**.

**Pharmaceutical gelatin is a later variant.** It may share the same process steps, but its monograph and buyer limits were not read here.

## Routes and demonstrated scale

The acid and alkaline routes differ in the pretreatment. Extraction, filtration, ion exchange, evaporation and drying are largely shared [1, p. 386].

| Route | Pretreatment | Named plants [1, pp. 460–479] | Demonstrated scale | Decision |
| --- | --- | --- | --- | --- |
| **Pig skin, acid** | Below pH 2 for at least 5 h [1, p. 393] | GELITA, Klippan (SE); Weishardt, Graulhet (FR); Rousselot, Ghent (BE) | A patent treats 12.2 t of skin per batch [3, 7:16]. Annual tonnage of the named plants **OPEN** | **Selected** |
| Bovine hide splits, lime | 6 to 11 weeks at about pH 12.5 [1, p. 392] | PB Leiner, Nienburg (DE), hide and pig skin | A patent example runs one extractor at about 2.8 to 5.6 t/d of gelatin, *calculated* from its extract flow [9, 8:37–40] at 1 kg/L (**ASSUMED**). Annual tonnage **OPEN** | Variant for type B gelatin |
| Bovine hide splits, caustic soda | At least 10 days at 0.6 to 1.4% NaOH [1, p. 393] | None named by route | **OPEN** | Not selected |
| Bone, acid then lime | Minerals dissolved in acid, then lime for up to 90 days [1, pp. 387–389] | Rousselot, Isle-sur-la-Sorgue (FR), bone; pretreatment not stated | An example unit treats 200 t of degreased bone chips in 4 days [1, p. 388]. Annual tonnage **OPEN** | Not selected |
| Fish skin | **OPEN** | GeLiMa, Liptovský Mikuláš (SK) | **OPEN** | Not selected |

**Why pig skin by acid:**

- **The pretreatment takes hours, not weeks.** The lime route needs large pits and a long stock of material in process.
- **There is no mineral co-product.** Bone brings calcium phosphate, which needs a second product line.
- **The data are better.** Three named plants use only pig skin, and each has electricity, heat and water figures.

**What tips the choice the other way:** a buyer who needs type B gelatin or a non-pork product. The hide route is then the next case to model.

**Sector size.** European producers made about 135,000 t in 2018 at 21 units, including hydrolysed collagen [1, p. 385]. That averages about 6,400 t per unit (*calculated*).

**Reference capacity: 7,000 t/a (ASSUMED).** A plant making pork gelatin reported 565 to 631 t per month in 2019 [5, p. 494], or about 6,800 to 7,600 t/a (*calculated*). Its raw material and pretreatment are not stated.

## Boundary and process chain

**In:** pig skin, sulfuric acid, ammonia, resin regenerants (HCl and NaOH), filter aid, water, steam, electricity and packaging.
**Out:** gelatin, fat, extraction residue, spent filter aid, waste water, water vapour and odorous air.
**Outside:** slaughter, skin transport, the boiler house, biological waste-water treatment, fat refining and any peptide or photographic use.

| Step | What happens | Reference value |
| --- | --- | --- |
| 1 Receiving | Skin is stored chilled or frozen unless it is processed within 24 h | [7, Annex III, Section XIV, Chapter II, point 2] |
| 2 Cutting and washing | Pieces of about 10 × 10 cm; a wash removes loose fat | [1, p. 393] |
| 3 Acid conditioning | Acid is added gradually to hold pH 1.5 to 2.0 for 5 to 10 h, below 60 °F (16 °C). The skin swells | [3, 7:19–36] |
| 4 Neutralising and rinsing | 1% ammonia, then washing until a cooked sample reads pH 3.0 to 3.5 | [3, 7:29–33] |
| 5 Extraction | Hot water in several batches, each hotter than the last. The patent uses eight, from 49 to 100 °C, for 16 h in total | [3, 7:56–8:7] |
| 6 Fat separation | Fat is taken off the extract | [3, 1:38–39]. Equipment and efficiency **OPEN** |
| 7 Filtration | Diatomaceous earth or cellulose at 55 to 60 °C | [1, p. 390] |
| 8 Ion exchange | Cation, then anion bed at 55 to 60 °C; regenerated with about 5% HCl and 5% NaOH | [1, p. 390] |
| 9 Evaporation | Multiple-effect vacuum evaporator to 20 to 30% gelatin. Ultrafiltration can come first and reach up to 10% | [1, p. 390] |
| 10 Heat treatment | 138 to 140 °C for at least 4 s when steam is injected directly | [1, pp. 390–391] |
| 11 Gelling and drying | Cooled below 30 °C, extruded as threads, dried on a belt in air from 25–30 °C up to 70 °C for up to 6 h | [1, p. 391] |
| 12 Finishing | Crushing, grinding, blending and bagging | [1, p. 391] |

**Two points for the flowsheet:**

- **Keep the acid above pH 1.5.** Adding it all at once cost about 1% more yield in the patent's tests [3, 9:27–45].
- **Stir gently.** Strong mixing turns fat and extract into an emulsion [3, 6:9–15].

**Extractor count.** At 7,000 t/a the plant takes 132 t of skin a day, or about 11 batches of 12.2 t. Filling, heating and draining add about 9.9 h to the 16 h of extraction [3, 9:14–24], so one cycle takes 25.9 h. That needs **12 extractors** (*calculated*, for 365 days a year, **ASSUMED**).

## Material balance

All values are *calculated* per 1,000 kg of gelatin.

**Inputs to the calculation**

- **Skin:** 56% water, 25% fat, 18% protein and 1% minerals. This is an example batch, not an average [2, p. 80].
- **Recovery:** 72% of the skin protein ends up in the product. A patent gives 72% for select skin by the standard process, 88% by its improved process, and 62.5% and 75% for lower-grade skin [3, Table 1, 8:12–18]. The patent does not define the basis, so reading it as skin protein is **ASSUMED**. Losses after extraction are set to zero (**ASSUMED**).
- **Sulfuric acid:** 2.3% of the skin mass, from 0.8% and 1.5% added in turn [3, 7:19–24]. The strength is taken as 96% (**ASSUMED**).
- **Conditioning water:** twice the skin mass [3, claim 14, 11:11–14].
- **Ammonia:** enough to neutralise all the acid, dosed as a 1% solution. This is **ASSUMED** and probably high, because the rinsed skin stays acidic.
- **Extract:** 5% gelatin. The usual range is 3 to 8% [1, p. 389].
- **Dryer feed:** 20% gelatin, since the gel holds about 80% water or less [1, p. 391].
- **Skin water** leaves with the residue and washings, not with the extract (**ASSUMED**).

**Steps**

1. Skin protein: 890 / 0.72 = 1,236 kg. Skin: 1,236 / 0.18 = **6,867 kg**.
2. Acid: 6,867 × 0.023 = **158 kg** at 96%, or 152 kg of pure H₂SO₄.
3. Ammonia: 2 mol per mol of acid = **53 kg**. It forms 204 kg of ammonium sulfate.
4. Extract: 890 / 0.05 = 17,800 kg, so the extraction water is **16,910 kg**, or 2.5 kg per kg of skin.
5. Dryer feed: 890 / 0.20 = 4,450 kg. The evaporator removes 17,800 − 4,450 = **13,350 kg**.
6. The dryer removes 4,450 − 1,000 = **3,450 kg**.

| kg | In | Gelatin | Water vapour | Fat, residue and waste water |
| --- | ---: | ---: | ---: | ---: |
| Protein | 1,236 | 890 | 0 | 346 |
| Fat | 1,717 | 0 | 0 | 1,717 |
| Minerals | 69 | 0 | 0 | 69 |
| Water with the skin | 3,846 | 0 | 0 | 3,846 |
| Water for conditioning, with the acid and with the ammonia | 18,954 | 0 | 0 | 18,954 |
| Water for extraction | 16,910 | 110 | 16,800 | 0 |
| Sulfuric acid, pure | 152 | 0 | 0 | 0 |
| Ammonia, pure | 53 | 0 | 0 | 0 |
| Ammonium sulfate | 0 | 0 | 0 | 204 |
| **Total** | **42,936** | **1,000** | **16,800** | **25,136** |

Totals come from unrounded values, so the rows can add up to 1 kg more. **The balance closes by construction**, because the feed and the last column are found from the other streams. It does not test the data.

**What the table leaves out:** the wash before conditioning, the rinses after it, resin regeneration, filter aid, injected steam, cleaning and boiler water. Their amounts are **OPEN**. They dilute the waste water but do not change the gelatin, fat or evaporation figures.

**The last column is not one stream.** The split of protein, fat and water between recovered fat, wet residue and waste water is **OPEN**.

### Check on the yield

A second patent makes gelatin from about 4,000 lb of pig skin per batch. It reports 650 to 740 lb of product [4, 6:15–7:20], which is 16.3 to 18.5% of the skin mass, or 5.4 to 6.2 t of skin per tonne. Our reference gives 14.6%.

The second patent therefore supports a recovery nearer 88% than 72%. It uses finely ground skin and up to four days in acid [4, 6:15–20], which is not the reference process. We keep 72% as the cautious case. **No plant yield was found.**

No recovery can bring the skin below **4.9 t** at this composition, because that is 100% of the protein.

### Sensitivity

| Case | Skin, t | Extraction water, t | Extract strength | Evaporator load, t |
| --- | ---: | ---: | ---: | ---: |
| **Reference: 72% recovery, 5% extract** | **6.87** | **16.9** | **5.0%** | **13.4** |
| 88% recovery | 5.62 | 16.9 | 5.0% | 13.4 |
| 62.5% recovery, lower-grade skin | 7.91 | 16.9 | 5.0% | 13.4 |
| Extract at 8% | 6.87 | 10.2 | 8.0% | 6.7 |
| Extract at 3% | 6.87 | 28.8 | 3.0% | 25.2 |
| Patent's standard process: 72%, 6 kg of water per kg of skin | 6.87 | 41.2 | 2.1% | 37.6 |
| Patent's improved process: 88%, 9 kg of water per kg of skin | 5.62 | 50.6 | 1.7% | 47.0 |

The water ratios are the middle of the 5 to 7 quoted for the standard process [3, 8:36–38] and the total of the improved example [3, 8:3–8]. All the extraction water is taken to reach the extract (**ASSUMED**).

**A better yield can cost much more evaporation.** The improved process saves 1.2 t of skin but adds about 9 t of water to evaporate compared with the standard one. Both patent cases fall below the usual 3 to 8% extract. Choose the yield and the extract strength together, from one source.

## Energy

### Heat the process needs

| Duty | GJ | Basis |
| --- | ---: | --- |
| Heat the extraction water from 15 to 58.5 °C | 3.1 | 58.5 °C is the average of the eight extraction temperatures, weighted by water [3, 7:56–8:7] |
| Heat the skin from 13 to 100 °C | 1.9 | Final extraction at the boil. Heat capacity 4.18 kJ/kg K for its water and 2.0 for the rest |
| Evaporate 13,350 kg in three effects | 10.5 | 2,358 kJ/kg at 60 °C [11], divided by three. One effect would need 31.5 GJ |
| Heat treatment from 60 to 139 °C | 1.3 | 4,450 kg of 20% solution |
| Dry off 3,450 kg | 8.3 | 2,406 kJ/kg at 40 °C [11] |
| **Total** | **25.1** | No losses and no heat recovery |

The start temperatures, heat capacities, evaporation temperatures, number of effects and the equal split between effects are **ASSUMED**. Boiler losses, warm exhaust air, cleaning and space heating are not included. Air for the dryer is pre-dried [1, p. 391], and the power or heat for that is **OPEN**.

### What pig-skin plants use

The 2024 EU reference document plots data per tonne of raw material. We read the 2017 points off the charts [1, Figures 4.59–4.61, pp. 399–400] and multiplied by 6.87 t of skin. Readings are good to about 10 kWh for electricity, 50 kWh for heat and 0.5 m³ for water.

| Plant | Electricity, kWh/t skin | Heat, kWh/t skin | Water, m³/t skin | Electricity, kWh/t gelatin | Heat, GJ/t gelatin | Water, m³/t gelatin |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **GELITA, Klippan** | 550 | 870 | 16.7 | **3,780** | **21.5** | **115** |
| Weishardt, Graulhet | 420 | 2,030 | 22.6 | 2,880 | 50.2 | 155 |
| Rousselot, Ghent | 305 | 2,010 | 36.6 | 2,090 | 49.7 | 251 |

- **Use Klippan as the reference plant.** It uses only pig skin [1, p. 478], and its total of about 1,420 kWh/t sits near the low end of the EU range of 1,380 to 2,500 kWh per tonne of pig skin [6, Table 1.8].
- **The per-tonne-of-gelatin figures carry our yield.** At 88% recovery they fall by 18%. The plants' own yields, and whether they remove fat on site, are not given.
- **Klippan uses less heat than our 25.1 GJ.** More evaporator effects, vapour recompression, ultrafiltration, heat recovery or a better yield could explain it. Its high electricity use fits the electric options, but the source does not say.
- **Drying varies the most.** It takes about 310 kWh/t of skin at Klippan and 1,140 at Ghent [1, Figure 4.60, p. 399]. That is 7.7 and 28 GJ per tonne of gelatin, against our ideal 8.3 GJ. A 30% dryer feed would cut the ideal figure to 4.7 GJ.

### A plant figure we do not use

The pork gelatin plant from 2019 reports 1,175 kWh of electricity, 22.4 GJ of heat and 19.0 m³ of water per tonne of gelatin [5, Table 2, p. 497]. The heat is close to the Klippan figure above. The water is not. Divided by Klippan's 16.7 m³ per tonne of skin, it would mean 1.1 t of skin per tonne of gelatin, which is far below the 4.9 t minimum.

The paper does not state the feed. Bought-in defatted skin or closed water loops are possible reasons. Six European units only remove fat from pig skin for gelatin makers [1, Table 4.14, p. 323]. Its water figure must not be combined with a whole-skin balance.

## Waste water, residues and odour

**Volume.** The EU range for plants that use only pig skin is 16.5 to 27 m³ per tonne of raw material [6, Table 1.9]. That is **113 to 185 m³ per tonne of gelatin**. The water named in our balance is only 36 t, so most of the use lies in washing, regeneration, cleaning and utilities, which are **OPEN**.

**Load before treatment.** No measured value was found. The table shows what the protein could bring. Collagen is taken as 18.2% nitrogen with an oxygen demand of 1.32 kg/kg, *calculated* from the amino acids in [4, Table 1, 4:5–24] with the nitrogen left as ammonia.

| Case | Protein to waste water, kg | Nitrogen from protein, kg | COD from protein, kg |
| --- | ---: | ---: | ---: |
| Conditioning loss only, 4.1 to 6.7% of the skin protein [3, Table 2, 9:27–33] | 51 to 83 | 9 to 15 | 67 to 109 |
| All unrecovered protein | 346 | 63 | 456 |

These are illustrations, not limits. The true load also holds fat. If 5% of the fat were lost to water (**ASSUMED**), it would add 86 kg of fat and about 250 kg of COD, *calculated* with triolein at 2.89 kg/kg.

**Ammonia adds up to 43 kg of nitrogen**, which is more than the protein brings in the first case above. Neutralising with 124 kg of NaOH instead would avoid it and leave 220 kg of sodium sulfate. Compare the two before fixing the flowsheet.

**After treatment.** The EU limits for direct discharge are 25 to 100 mg/l of COD and 2 to 25 mg/l of total nitrogen, with exceptions in the footnotes [6, Table 1.1]. At the volumes above, that is 2.8 to 18.5 kg of COD and 0.2 to 4.6 kg of nitrogen per tonne of gelatin (*calculated*). A plant with its own treatment works needs nitrification and denitrification [1, p. 401].

| Outlet | Character | Route |
| --- | --- | --- |
| Fat | Up to 1,717 kg. Quality and recovery **OPEN** | Food or feed fat, or fuel. Marketable by-product [3, 1:28–29] |
| Extraction residue | Wet solids with protein, fat and water. Amount **OPEN** | Feed, rendering or biogas, subject to the by-product rules |
| Spent filter aid and resin | Amount **OPEN** | Disposal |
| Treatment sludge | Holds nitrogen and phosphorus | Land spreading or biogas [1, pp. 386 and 402] |
| Odour | 70 ou/m³ with a biofilter and 5,990 ou/m³ without treatment, at two release points [1, p. 401] | Extraction to a biofilter |

**Not assessed:** process safety and food safety. A design has to cover concentrated acid, ammonia and caustic, hot extract, gelatin dust explosions, and *Salmonella* and other microbes in warm dilute extract.

## Interfaces

| Neighbour | What it needs | Fit with this brief |
| --- | --- | --- |
| [Protein hydrolysates, #1669](1669-protein-hydrolysates.md) | Dry **bovine hide** gelatin, an assumption of that brief | **Not supplied here.** This product is pig-skin gelatin. The lime-treated hide variant would supply it. Analysis limits are **OPEN** in both briefs |
| [Photographic film, #1616](1616-photographic-film-paper.md) | 18.9 kg of **photographic grade** gelatin per 1,000 m² of film | **Not supplied here.** One film maker's patent names cow bone as the source for its high-quality gelatin [10, 2:35–37]. The photographic specification is **OPEN** |
| [Leather tanning, #755](755-leather-tanning.md) | Outlet for untanned hide splits | Feed for the hide variant. Tanned material is not allowed in food gelatin [7, Annex III, Section XIV, Chapter I, point 2] |
| [Fish processing, #1156](https://github.com/ChemE-as-Code/process-library/issues/1156) | Outlet for fish skin | A separate product |
| [Dicalcium phosphate, #1116](https://github.com/ChemE-as-Code/process-library/issues/1116) | Calcium phosphate liquor | Comes only from the bone route |

**One grade does not serve all three uses.** Edible pig-skin gelatin, bovine gelatin for peptides and photographic gelatin differ in feed, pretreatment and specification. They could share the design of steps 7 to 12.

| Demand | Library process |
| --- | --- |
| Sulfuric acid, ammonia | `sulfuric-acid-1`, `ammonia-1`. Food-grade purity to be checked |
| HCl and NaOH for the resins | `hydrogen-chloride-1`, `chlor-alkali-1` |
| Demineralised rinse water | `demineralised-water-1` |
| Lime, for the hide variant | `hydrated-lime-1` |
| Pig skin, filter aid, resins | **Gap** |
| Fat outlet | `biodiesel-1` is built for soybean oil. Its fit for pig fat is **OPEN** |

## Open points

1. A plant yield, with skin analysis and product moisture on the same basis.
2. Gelatin mass, gel strength and concentration for each extraction.
3. Fat recovery, fat quality, and whether fat is removed on site or before delivery.
4. Water for each wash, and the regenerant used per tonne.
5. Measured COD, nitrogen, fat and salt in the raw waste water.
6. Number of evaporator effects, dryer air flow and air drying.
7. How much ammonia or caustic neutralising needs, given that the skin stays acidic.
8. Ash and salt in the product.
9. Annual tonnage of the named plants and of each route.

**Next deliverable: a block flow diagram with a component balance** on protein, fat, water, minerals, sulfate and nitrogen. Show fat, residue, spent liquor and rinse water as separate outlets. Settle points 1 to 4 before drawing a balanced process flow diagram. No 3D work follows from this brief.

**Priority: keep P2.** The process is proven at scale, and it tests the library on batch extraction, dilute protein solutions and gel drying.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Karlis, P. et al., [Best Available Techniques Reference Document for the Slaughterhouses, Animal By-products and/or Edible Co-products Industries](https://doi.org/10.2760/18199), Publications Office of the European Union, 2024, JRC135916. [Archive copy read](https://web.archive.org/web/20240525215454/https://eippcb.jrc.ec.europa.eu/sites/default/files/2024-02/SA%20BREF.pdf). Section 4.5 read in full | Process steps, named plants, plant energy and water | CC BY 4.0, stated on its imprint page |
| 2 | European Commission, [Reference Document on Best Available Techniques in the Slaughterhouses and Animal By-products Industries](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2020-01/sa_bref_0505.pdf), May 2005. Superseded by source 1. Gelatin sections read | Pig skin composition only | Commission document, reuse allowed with acknowledgement under Decision 2011/833/EU |
| 3 | [US 5,210,182](https://patents.google.com/patent/US5210182A/en), Extraction process for gelatin, 11 May 1993, Kraft General Foods | Batch recipe, acid, water, recovery | US patent text, generally free of copyright under USPTO terms. Facts only |
| 4 | [US 6,863,783](https://patents.google.com/patent/US6863783B2/en), Method of producing electrostatically charged gelatin, 2005, The Meow Mix Company | Yield check, amino acids | As source 3 |
| 5 | Wojdalski, J. et al., [Energy and water efficiency in the gelatine production plant](https://doi.org/10.3934/geosci.2020027), *AIMS Geosciences* 6(4), 2020, pp. 491–503 | Plant scale, energy and water comparison | CC BY 4.0 |
| 6 | [Commission Implementing Decision (EU) 2023/2749](https://eur-lex.europa.eu/eli/dec_impl/2023/2749/oj), conclusions on best available techniques, Annex | Energy, waste water and discharge limits | EU law, reuse allowed with acknowledgement under Decision 2011/833/EU |
| 7 | [Regulation (EC) No 853/2004](https://eur-lex.europa.eu/eli/reg/2004/853/2023-02-15), consolidated text of 15 February 2023. Later changes not checked | Raw materials, storage, residue limits | As source 6 |
| 8 | [US 4,222,741](https://patents.google.com/patent/US4222741A/en), Method of processing mechanically removed porcine skins for ultimate gelatin or leather production, 1980 | Gel strength of pig-skin gelatin | As source 3 |
| 9 | [US 2,743,265](https://patents.google.com/patent/US2743265A/en), Gelatin extraction process, 1956, General Foods | Extractor output on hide splits | As source 3 |
| 10 | [US 6,100,381](https://patents.google.com/patent/US6100381A/en), Enzyme method of manufacturing gelatin, 2000 | Bone as the source of photographic gelatin | As source 3 |
| 11 | Bell, C. et al., [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), module `iapws`, functions `iapws95_Psat` and `iapws95_properties`. Method: IAPWS-95, after Wagner and Pruß (2002), not read here | Heat of evaporation at saturation | MIT licence |
| 12 | [US 2,557,871](https://patents.google.com/patent/US2557871A/en), Comminuted collagen product, 1951, Wilson & Co. | Fall in gel strength between extractions | As source 3 |

**Not used for any value:**

- [Gelatin](https://doi.org/10.1002/14356007.a12_307.pub2) (Ullmann) and [Gelatin](https://doi.org/10.1002/0471238961) (Kirk-Othmer) are pointers only. We read the scope notes in the issue, not the articles.
- The [GELITA page](https://www.gelita.com/index.php/en/career/areas-work/manufacturing) linked in the issue is about careers. It gives no process data.
