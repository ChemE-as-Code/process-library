# Bleaching agents in consumer goods: TAED bleach-activator granules

**Unreviewed discovery brief for [#1385](https://github.com/ChemE-as-Code/process-library/issues/1385) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved. Calculation maturity and review are not assessed.

**Selected product: granules with 92 wt% tetraacetylethylenediamine (TAED), made from
ethylenediamine and acetic anhydride and bound with carboxymethylcellulose (CMC).** TAED is the
member of this family that the library lacks. The common oxidants already have entries or briefs,
but the activator that lets them work in a warm wash does not. In the wash it reacts with hydrogen
peroxide from percarbonate or perborate to form peracetic acid [1, sec. 3.3]. The
[laundry detergent brief](1062-laundry-detergent.md) already lists it as a supply gap. It also has open
evidence of scale: about 80,000 t were made in the EU in 2000 [1, sec. 3.2.2].

TAED production is documented. Whether any plant runs the exact combination of steps below is
**unverified**.

## Where the neighbours meet this process

| Neighbour | Its product | Boundary with this one |
| --- | --- | --- |
| [Bleaching agents #1287](1287-bleaching-agents.md) | Dry granular calcium hypochlorite | Chlorine oxidant. No shared feed or step |
| `processes/sodium-percarbonate-1` | Coated sodium percarbonate | Supplies the peroxide. The two meet only in the detergent blender |
| `processes/sodium-hypochlorite-1` | Hypochlorite solution | Chlorine bleach, used without this activator |
| `processes/peracetic-acid-1` | 15% peracetic acid solution | Makes the acid in a plant. TAED releases it in the wash |
| [Peroxodisulfates #1620](1620-peroxodisulfates.md) | Persulfate salts | Would feed a hair-bleach powder, which is a blend. Not selected, because its production is already briefed |
| [Laundry detergent #1062](1062-laundry-detergent.md), [cleansing agents #924](924-cleansing-agents.md) | Finished detergents | Buy these granules |

## Product

| Item | Value | Evidence |
| --- | --- | --- |
| TAED content | 92 wt% | US label of Mykon AML, a TAED product made in Mostyn, Wales [2, p. 1] |
| Remainder | 7 wt% sodium CMC, 1 wt% water | **ASSUMED** split. The label states only 8% inert ingredients |
| Granule size | 0.5–1.4 mm | Accepted cut in a patent example [3, Ex. 2] |
| Free acetic acid, colour, bulk density, strength | **OPEN** | No buyer specification found |

The label does not say that Mykon AML is a granule or name its binder. The recipe is supported
separately: the patent allows 2–20 parts of binder per 100 of dry TAED and less than 2% water
[3, col. 2]. This grade uses 7 / 92 = 7.6 parts.

**Basis:** 1 t of granules, packed, at the plant gate.

## Route

1. **Diacetylation.** Heat ethylenediamine (EDA) with acetic acid. Distil off the reaction water
   and spare acid to about 150 °C, then strip under vacuum. This leaves diacetylethylenediamine
   (DAED) [4, Ex. 3].
2. **Tetraacetylation.** React DAED with about 7 mol of acetic anhydride per mol at 140–150 °C.
   Distil off acetic acid with some anhydride to drive the equilibrium [4, cols. 2–3].
3. **Crystallisation.** Cool to 30 °C, filter, wash with anhydride and then water, and dry. Reuse
   the mother liquor and anhydride wash in the next batch [4, Ex. 3].
4. **Granulation.** Moisten the powder, mix in dry CMC, granulate and dry in a fluidised bed. Keep the
   granules at or below 100 °C [3, col. 2 and Ex. 2].
5. **Screening and packing.** Return off-size granules (**ASSUMED**; the patent does not say).

| Alternative | Decision |
| --- | --- |
| Acetic anhydride in both steps | Variant. Needs twice the anhydride and exports acetic acid, as shown below |
| Granulation by moistening a dry premix of TAED and CMC | Not selected. It kept 66% of its activity in a storage test, against 83% for the selected order [3, Ex. 1 and comparison] |

An industry assessment names ethylenediamine and acetic anhydride as the raw materials, in two
stages [1, sec. 3.2.1]. That fits either variant, because step 2 makes the acid that step 1 needs.
Which reagent today's plants use in step 1 is **OPEN**.

**Deployment.** The producer's undated profile describes TAED supply from North Wales [5]. A 2012 report
says a plant in Cork, Ireland, had made TAED since 1984 [6]. Current operation and capacity of
both are **OPEN**.

## Battery limit

| Crossing the boundary | Streams |
| --- | --- |
| **Purchased feeds** | Ethylenediamine (`ethyleneamines-1`), acetic anhydride (`acetic-anhydride-1`), sodium CMC ([brief](900-cellulose-ethers.md)), packaging |
| **Utilities** | Steam or hot oil near 150 °C, vacuum, cooling, drying air, electricity, process water, inert gas (**ASSUMED**) |
| **Product** | Packed granules, 92 wt% TAED |
| **Possible co-product** | Surplus acetic acid mixed with anhydride. Saleable only after separation, otherwise waste |
| **Waste** | Spent liquor with partly acetylated amines, reaction water with acetic acid, TAED wash water |
| **To air** | Dryer moisture, TAED and CMC dust, acetic acid and anhydride from vents. Rates **OPEN** |

**Inside:** both reactions, acid and anhydride recovery, crystallisation, drying, granulation.
**Outside:** production of all purchased feeds, detergent blending, and washing. Peracetic acid
formed in the wash is not a product of this plant.

## Mass balance per tonne of granules

### Reactions

- Step 1: EDA + 2 acetic acid → DAED + 2 water
- Step 2: DAED + 2 acetic anhydride → TAED + 2 acetic acid
- **Net:** EDA + 2 acetic anhydride → TAED + 2 water

Molar masses are **calculated** from the abridged standard atomic weights H 1.0080, C 12.011,
N 14.007 and O 15.999 [9]:

| Substance | Formula | kg/kmol |
| --- | --- | ---: |
| Ethylenediamine (EDA) | C₂H₈N₂ | 60.100 |
| Acetic anhydride | C₄H₆O₃ | 102.089 |
| Acetic acid | C₂H₄O₂ | 60.052 |
| DAED | C₆H₁₂N₂O₂ | 144.174 |
| TAED | C₁₀H₁₆N₂O₄ | 228.248 |
| Water | H₂O | 18.015 |

### Assumptions

- **EDA yield 86%.** This is a laboratory result over three linked batches [4, Ex. 1].
- **All lost EDA leaves as DAED (ASSUMED).** The real mix is **OPEN**.
- **All acetic acid and distilled anhydride return to step 1 (ASSUMED).** The patent permits
  anhydride there [4, col. 2] but does not demonstrate this closed loop.
- **Pure feeds, no handling losses (ASSUMED).** The table counts only the 10 kg of water that stays in
  the granules. Wash water and evaporated granulation water are left out of both sides.

### Arithmetic

Amounts carry five decimals and masses two, so that each line can be recomputed and the total closes.
The digits do not express accuracy.

- TAED: 920 / 228.248 = 4.03070 kmol
- EDA fed: 4.03070 / 0.86 = 4.68686 kmol, × 60.100 = 281.68 kg
- EDA lost as DAED: 4.68686 − 4.03070 = 0.65616 kmol, × 144.174 = 94.60 kg
- Anhydride: 2 × 4.03070 + 0.65616 = 8.71756 kmol, × 102.089 = 889.97 kg. TAED takes two moles
  net. DAED holds two acetyl groups and so takes one mole.
- Net reaction water: 8.71756 kmol, × 18.015 = 157.05 kg. In the closed acid loop each mole of
  anhydride ends as two acetyl groups on nitrogen and one mole of water.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Ethylenediamine | 281.68 | **Granules** | **1,000.00** |
| Acetic anhydride | 889.97 | DAED in spent liquor | 94.60 |
| Sodium CMC | 70.00 | Reaction water | 157.05 |
| Water kept in the granules | 10.00 | | |
| **Total** | **1,251.65** | **Total** | **1,251.65** |

Product check: 1,251.65 − 94.60 − 157.05 = **1,000.00 kg**, made up of 920 TAED + 70 CMC + 10 water.

**Water check through the two steps.** Step 1 needs 2 × 4.68686 = 9.37372 kmol of acetic acid and
forms as much water. Step 2 returns 2 × 4.03070 = 8.06140 kmol (484 kg) of acid. The missing
1.31232 kmol comes from 0.65616 kmol of anhydride, which takes up 0.65616 kmol of that water to form
acid. Net water is 9.37372 − 0.65616 = **8.71756 kmol**, the same as above.

### How far this could be wrong

| Case | EDA, kg | Anhydride, kg | DAED out, kg |
| --- | ---: | ---: | ---: |
| No losses | 242 | 823 | 0 |
| **86% yield, laboratory [4, Ex. 1]** | **282** | **890** | **95** |
| 65% yield, industrial example [4, Ex. 6] | 373 | 1,045 | 313 |
| 58% yield, industrial example [4, Ex. 3] | 418 | 1,121 | 421 |

All rows keep the closed-loop assumption. Example 6 reports "above 65%", so 65% is its lower limit.
The industry assessment instead says that the feeds end up almost entirely in the product, without
by-products [1, sec. 3.2.1]. A modern plant may therefore do better than these 1980s examples.

**The acid loop matters more than the yield.** The laboratory example charged 720 g of fresh
anhydride for 402 g of TAED, plus an unstated amount for washing. That scales to at least
920 × 720 / 402 = **1,648 kg per tonne**, 1.9 times the base case. Much of the excess leaves in the
distillate and final liquor, so its recovery decides the real demand.

Using anhydride in both steps gives a similar figure even without losses: 4 × 4.03070 kmol = 1,646 kg
of anhydride, with 968 kg of acetic acid to sell or recycle.

### Granulation water

The patent example uses 2.8 L of water per 14 kg of TAED [3, Ex. 2]. For 920 kg that is 184 kg,
of which 10 kg stays and **174 kg is evaporated**. At an **ASSUMED** 2.4 MJ/kg this takes about
0.42 GJ, without air heating or losses.

In the same example 3.5% of the granules were too coarse and 26% too fine. Only 70.5% passed, so
the granulator and dryer handle 1 / 0.705 = 1.42 t per tonne sold if off-size is returned.
Rewetting it would raise the water load by up to the same factor.

## What is missing

| Gap | Status |
| --- | --- |
| Measured plant yield and anhydride use | **OPEN**. Settle this first |
| Composition of the distillate, and how acid and anhydride are separated | **OPEN** |
| Purge of coloured impurities, and treatment of the spent liquor | **OPEN**. The patent sends final liquors to waste [4, col. 2] |
| Heat for distillation and TAED drying, vacuum, electricity | **OPEN**. No source found |
| Wash water, and TAED lost in it | **OPEN**. TAED dissolves at about 2 g/L at 20 °C [1, p. 29] |
| Vent and dust emissions | **OPEN** |
| Capacity | **OPEN**. The EU total above is not a plant size |

**Before a model:** obtain a permit or plant record for a TAED site, a buyer specification, and a
decision on the reagent for step 1.

**Hazards to carry forward.** Acetic anhydride reacts violently with water and strong bases, is
corrosive, and forms explosive vapour mixtures above 49 °C [7]. Ethylenediamine is corrosive and can
sensitise skin and airways. Separately, it forms explosive vapour mixtures above 34 °C [8]. The water wash follows an anhydride wash, so
residual anhydride on the filter cake needs attention. Dust explosion was not assessed.

## Sources

All links were consulted on 2026-12-31. Only facts are used, in our own words. No text, table or
figure is reproduced.

| Key | Source | What was read |
| --- | --- | --- |
| 1 | HERA (draft, December 2002), [Tetraacetylethylenediamine risk assessment](https://www.heraproject.com/files/2-F-04-HERA%20TAED%20full%20web%20wd.pdf) | Sections 3.2–3.3 and p. 29. Industry-written |
| 2 | US EPA (stamped 3 March 2006), [label of Mykon AML](https://www3.epa.gov/pesticides/chem_search/ppls/059825-00001-20060303.pdf), Warwick International | Full label |
| 3 | Cramer et al., Hoechst (31 March 1992), [US 5,100,576](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5100576) | Full text by text recognition. Example recipes checked on the page image |
| 4 | Warwick Chemical (1982), [US 4,354,042](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4354042) | Description by text recognition. Examples 1–6 checked on the page images |
| 5 | Warwick Chemicals (undated), [company profile](https://w2bchemicals.com/warwick-chemicals-company-profile) | Company claim, not independently verified |
| 6 | CHEManager (10 December 2012), [Warwick Chemicals acquires IDC](https://chemanager-online.com/en/news/warwick-chemicals-acquires-idc-international-detergent-chemicals) | Trade news |
| 7 | ILO/WHO (November 2023), [ICSC 0209, acetic anhydride](https://www.inchem.org/documents/icsc/icsc/eics0209.htm) | Fire, chemical and health dangers |
| 8 | ILO/WHO (May 2018), [ICSC 0269, ethylenediamine](https://www.inchem.org/documents/icsc/icsc/eics0269.htm) | Fire, chemical and health dangers |
| 9 | IUPAC Commission on Isotopic Abundances and Atomic Weights, [abridged standard atomic weights](https://www.ciaaw.org/abridged-atomic-weights.htm) | Values for H, C, N and O |

**Encyclopedia chapter.** The scope record is "Bleaching Agents in Consumer Goods: Fabric, Home, and
Hair Care Applications", *Kirk-Othmer Encyclopedia of Chemical Technology* (16 March 2020),
[doi:10.1002/0471238961.koe00052](https://doi.org/10.1002/0471238961.koe00052). Only its Crossref
metadata was read. Its sections and content are **OPEN**, and no value here comes from it.

**Not found.** One web search for an environmental permit of the Mostyn plant returned only other
operators. The permit register itself was not searched.
