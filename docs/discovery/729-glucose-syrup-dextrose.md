# Glucose syrup and crystalline dextrose from starch

**First model proposed for [#729](https://github.com/ChemE-as-Code/process-library/issues/729)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): refined maize starch slurry is liquefied with alpha-amylase in a jet cooker, saccharified with glucoamylase, clarified, decolourised, demineralised and evaporated. The reference product is **concentrated high-dextrose glucose syrup**. **Dried syrup solids** and **crystalline dextrose monohydrate** are finishing variants of the same entry and share everything up to the refined liquor. Candidate name `glucose-syrup-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and capacity, starch supply and the mother-liquor route await agreement. Numbers in parentheses such as (1) point to the source register, which also states the reuse terms. Every design value without a source is **ASSUMED** or left **OPEN**.

## Products and specification

Dry substance (DS) is everything except water. Dextrose equivalent (DE) counts all reducing sugars as D-glucose, in percent of DS. The dextrose content (DX) counts only D-glucose, also in percent of DS. The two are not interchangeable: maltose adds to DE but not to DX.

| | Concentrated syrup (reference) | Dried syrup solids (variant) | Dextrose monohydrate (variant) |
| --- | --- | --- | --- |
| Legal DS, EU | At least 70% (8) | At least 93% (8) | At least 90% (8) |
| Legal DS, US | At least 70% (9) | At least 90% from DE 88, otherwise 93% (9) | At least 90% (9) |
| Legal DE or dextrose, dry basis | DE at least 20 (8, 9) | DE at least 20 (8, 9) | Dextrose at least 99.5% (8); DE at least 99.5 (9) |
| Sulphated ash, dry basis | At most 1% (8, 9) | At most 1% (8, 9) | At most 0.25% (8, 9) |
| **Design value** | **71% DS, DX 95.5** | 97% DS, DX 95.5 | 100% monohydrate crystals |
| Basis of the design value | DX from 1; DS **ASSUMED**, see below | **ASSUMED** | **ASSUMED**; moisture and residual liquor left out |

Anhydrous dextrose (at least 98% DS in 8 and 9) is out of scope. So are syrups of low and medium DE: they stop the hydrolysis early and need their own sugar profile. Maltodextrin is [#728](https://github.com/ChemE-as-Code/process-library/issues/728).

**Why 71% DS.** A pure dextrose solution is saturated at 70.91% at 50 °C (4, col. 1 l. 26–31). At DX 95.5 and 71% DS the syrup holds 70.0 parts of dextrose per 100 parts of dextrose plus water, just below that limit, if the other sugars do not change the solubility (**ASSUMED**). The syrup must therefore be stored and shipped at about 50 °C or warmer. Dextrose syrups do tend to crystallise at ambient temperature, and brown when kept warm for long (6, col. 1 l. 29–35). The storage limit is **OPEN**.

## Route choice

| Route | What the sources show | Decision |
| --- | --- | --- |
| Enzyme–enzyme | Preferred to acid–enzyme for a high-dextrose hydrolysate (5, col. 4 l. 59–68). About 95 to 96% dextrose (3, col. 1 l. 14–19) | **Selected** |
| Acid–enzyme | A mild acid treatment liquefies the starch, then an enzyme converts it (5, col. 4 l. 60–63) | Variant; no open yield data collected |
| Acid only | Named as a possible hydrolysis route (10, p. 9.9.7-4) | Out of scope |

## Boundary, consumers and overlap

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of dry substance in syrup at 71% DS and DX 95.5, at the plant gate | **ASSUMED** |
| Starch feed | Refined, washed maize starch as a slurry at 35% DS, over the fence from a wet mill | 30–35% DS slurry of washed wet-milled starch (5, col. 4 l. 49–53); 35% in 1 (col. 8 l. 10–11). Co-location **ASSUMED** |
| Also bought in | Alpha-amylase, glucoamylase (with pullulanase), calcium salt, acid and base, activated carbon, ion-exchange resin and its regenerants, filter aid, seed only at the first start | Duties from 1, 3, 10; quantities mostly **OPEN** |
| Included | Slurry adjustment, jet cooking, liquefaction, saccharification, clarification, carbon, ion exchange, evaporation, syrup storage; for the variants, solidification or crystallisation, centrifuge, dryer and dust filter | **ASSUMED** split |
| Excluded | Maize steeping and milling, enzyme manufacture, wastewater treatment after the gate, packing, distribution | **ASSUMED** |
| Capacity, operating time, site | **OPEN** | |

**Native starch ([#725](https://github.com/ChemE-as-Code/process-library/issues/725)) should be a separate entry.** The wet mill makes germ, gluten and fibre as well, so it carries an allocation problem that the hydrolysis does not have. Its starch also goes to other users. #725 should offer two outputs, slurry and dry starch. A syrup plant beside the mill takes the slurry and needs no starch dryer; charging it with dry starch would count drying that does not happen.

**Library processes that would take the syrup today:**

| Process | Glucose feed stated there | Fit |
| --- | --- | --- |
| `lactic-acid-1` ([#517](https://github.com/ChemE-as-Code/process-library/issues/517)) | 70 wt% glucose, 1.768 kg syrup per kg product | Recorded LCA gap |
| `propane-1-3-diol-fermentation-1` ([#2064](https://github.com/ChemE-as-Code/process-library/issues/2064)) | 70 wt% glucose, 3.193 kg syrup per kg product | Recorded LCA gap |
| `l-lysine-1` ([#1442](https://github.com/ChemE-as-Code/process-library/issues/1442)) | 60 wt% glucose | No LCA yet |
| `penicillin-g-1` | 50 wt% glucose | No LCA yet |
| `cellulosic-ethanol-1` | 85 wt% syrup, for its enzyme production | Uses the open estimate below |

The reference syrup contains 67.8 wt% glucose, not 70. Reaching 70 wt% at DX 95.5 needs 73.3% DS, which is above the 50 °C saturation used here. The two 70 wt% consumers are therefore best linked **per kg of glucose**, with their dilution water adjusted, not per kg of syrup. The other sugars (up to 4.5% of DS) are not counted in any of the five feeds. `bioethanol-1` is no consumer: it liquefies and saccharifies its own maize.

Issues that could take it later: [#730](https://github.com/ChemE-as-Code/process-library/issues/730) high-fructose syrup and [#702](https://github.com/ChemE-as-Code/process-library/issues/702) sorbitol. [#705](https://github.com/ChemE-as-Code/process-library/issues/705) maltitol needs a high-maltose syrup instead.

**Existing estimate.** `glucose-corn-wet-milling` in `lci/open/chemicals-feeds-c1.yaml` is a Tier-0 activity from maize grain, with 2.0 kWh of steam heat and 0.25 kWh of electricity per kg glucose, both ASSUMED there. It assumes full conversion and credits no co-products. A process entry would replace it. `starch-maize-wet-milling` in `lci/open/chemicals-organics-b3.yaml` can stand in for #725, but it is dry starch with 1.3 kWh/kg of steam heat, partly for the dryer.

## First flowsheet

Slurry tank (pH, calcium, alpha-amylase) → jet cooker → holding coil and flash → liquefaction tanks → cooler and pH change → saccharification tanks → filter → carbon → ion exchange → multiple-effect or vapour-recompression evaporator → warm syrup storage.

A plant description from a US fructose syrup refinery has the same sequence: jet cookers, coils, flash, enzyme liquefaction, second flash, a series of saccharification reactors, filtration, ion exchange, and evaporation to about 45% solids before isomerisation (11, p. 2-4).

| Step | Reported conditions | Source |
| --- | --- | --- |
| Slurry | 35% DS, 40 ppm calcium from calcium chloride; pH 5.8 in this test, 6.0–6.5 usual for *B. licheniformis* enzyme | 1, col. 8 l. 10–16 and Table I; col. 3 l. 35–37 |
| Alpha-amylase | 40–80 NU per g DS (activity units) | 1, col. 6 l. 50–54 |
| Primary liquefaction | Jet cooker to 105 °C, about 5 min | 1, col. 4 l. 32–36 |
| | Hotter jet cooking in another process: 121–163 °C, 1–10 min | 2, col. 2 l. 17–24 |
| Secondary liquefaction | 90–100 °C, 30–180 min | 1, col. 4 l. 41–44 |
| Saccharification | 60 °C, pH 4.3, 48 h, 30–31% DS; 1.2 L of a glucoamylase–pullulanase product per ton DS | 1, col. 8 l. 32–36 and Table I |
| | 55–60 °C, 48–96 h | 3, col. 1 l. 14–19 |
| | 54–62 °C, pH 4.0–5.0, 30–80 h | 5, col. 7 l. 59 to col. 8 l. 2 |
| Result | DX 95.4–95.7 after 48 h in the laboratory; about 95.3 to over 96 in a plant trial | 1, Table III; col. 7 l. 32–35 |
| Clarification | Centrifuge or precoat filter, removing fat, protein and starch traces | 3, col. 1 l. 19–22 |
| Decolourising | Powdered or granular carbon, or resins; optional second carbon step at 50–55% solids | 3, col. 1 l. 22–27 |
| Demineralising | Ion exchange after carbon | 10, p. 9.9.7-4 |

The design DX of 95.5 lies inside the measured 95.4–95.7. Longer times are no free gain: glucoamylase also recombines glucose into oligosaccharides (5, col. 7 l. 55–58).

### Finishing variants

**Dried syrup solids.** One described route evaporates refined syrup to high DS, solidifies it by rapid cooling and mills it (10, p. 9.9.7-4). For liquor of DE 93 to 100, a patent evaporates below 400 mm Hg to over 95% solids, best 98–99%. It then shears the melt and lets it set on a belt within minutes (6, col. 3 l. 35–47; col. 5 l. 27–34). This crystallises in part, so the product is closer to "total sugar" than to an amorphous powder. Spray-dried solids are commonly made from a lower DE, for example 40, and are hygroscopic (6, col. 1 l. 56–64). **Proposed:** the belt route, because it uses the reference liquor unchanged. A spray-dried product of lower DE would need its own hydrolysis case.

**Crystalline dextrose monohydrate.** The conventional batch process (3, col. 1 l. 27–47):

- evaporate to 70–78% solids under vacuum and cool to about 46 °C;
- mix with a seed bed of 20–25% of the previous batch, giving about 43 °C;
- cool to 20–30 °C over days; the whole crystallisation takes 48–80 h;
- about 60% of the dextrose crystallises; separate and wash in basket centrifuges, then dry.

US EPA independently gives 70–75% solids and about 60% (10, p. 9.9.7-4). Another patent gives 40–120 h (4, col. 2 l. 29–31). The monohydrate forms below about 50–55 °C in starch hydrolysates; above that the anhydrous forms appear (4, col. 1 l. 20–36). The heat of crystallisation is about 25 kcal/kg, or 105 kJ/kg (7, col. 3 l. 51–54).

## Mass balance

Starch is counted as anhydroglucose, C6H10O5. The 4.5% of DS that is not glucose is counted as maltose (**ASSUMED**; higher sugars bind slightly less water):

C6H10O5 + H2O → C6H12O6

2 C6H10O5 + H2O → C12H22O11

Molar masses are 162.141, 18.015, 180.156 and 342.297 kg/kmol.

| Per tonne of DS, no losses | kg |
| --- | ---: |
| *In:* dry starch | 902.1 |
| *In:* water bound by hydrolysis | 97.9 |
| **Total in** | **1000.0** |
| *Out:* glucose | 955.0 |
| *Out:* maltose equivalent | 45.0 |
| **Total out** | **1000.0** |

Closure residual: 0.0 kg at the displayed precision. This checks the stoichiometry only. The calculated DE is about 98, so a DE target alone would hide the difference to DX 95.5. Each percent of DS lost in filter cake, carbon and resin sweet water adds about 9 kg of starch per tonne. The loss is **OPEN**.

**Water and evaporation per tonne of DS:**

| Case | Liquor to the evaporator, kg | Water evaporated to 71% DS, kg |
| --- | ---: | ---: |
| 35% starch slurry, no other water | 2,578 (38.8% DS after hydrolysis) | 1,169 |
| Saccharified at 30% DS | 3,333 | 1,925 |

Heating the slurry from an **ASSUMED** 40 °C to 105 °C by direct steam takes about 530 MJ, or roughly 225 kg of steam per tonne DS (**ASSUMED**: starch 1.25 and water 4.19 kJ/(kg K), 2.35 MJ released per kg steam). Without flash, the condensate brings the liquor to 35.7% DS, so about 530 kg of further water is needed for 30% DS. Carbon and resin sweet water could supply it. Saccharification solids are thus the main lever on evaporation. The refinery study names the same lever and puts most refinery energy in evaporation (11, pp. 5-4 and 5-8).

**Dried solids:** taking 1 t of product at 97% DS from 71% syrup evaporates a further 366 kg of water, and uses 875 kg of starch.

**Monohydrate:** 1 t of crystals contains 909 kg of glucose and 91 kg of water. The cases below assume 60% of the dextrose crystallises per pass, and pure crystals.

| Mother-liquor DS recycled | Fresh DS, kg | Purge DS, kg | DX at the crystalliser | Starch, kg |
| ---: | ---: | ---: | ---: | ---: |
| 0% | 1,587 | 677 | 95.5 | 1,431 |
| 50% | 1,269 | 360 | 93.0 | 1,145 |
| 80% | 1,079 | 170 | 86.2 | 973 |

The other sugars leave only with the purge, so recycle dilutes the dextrose. Holding 60% at DX 86 is optimistic: the 80% row is a limit, not a design. **Proposed first case:** no recycle, with the mother liquor (DX 89.5) as a co-product syrup. High-purity hydrolysate can leave a mother liquor sold as high-dextrose syrup (4, col. 7 l. 35–39), and it can also go to fermentation (7, col. 6 l. 15–16). This makes two products, so the LCA needs an allocation; DS is a natural key because both are sugars. Second case: partial recycle or a second crop (7, col. 3 l. 58–75).

## Energy, water and effluent

**No open measurement for the syrup refinery alone was found.** EU best-available-techniques levels cover the whole maize or wheat plant that makes native starch with modified or hydrolysed starch: 0.65–1.25 MWh of heat and electricity per tonne of raw material (12, Table 25). The existing Tier-0 estimate equals 1.42 MWh per tonne of maize (2.25 kWh over 1.579 kg), above that range. The product mixes differ, so this is a prompt to recheck the estimate, not a correction. The US energy guide tabulates energy for the wet mill but not for syrup refining (13, Table 5).

| Stream | Origin | Status |
| --- | --- | --- |
| Evaporator condensate | 1.2–1.9 t per tonne DS (calculated above) | Reuse as slurry or wash water **ASSUMED**; quality **OPEN** |
| Filter cake or retentate | Protein, fat, residual starch, filter aid | Amount **OPEN**. Membranes avoid the filter aid (13, p. 55) |
| Spent carbon | Decolourising | Amount and regeneration **OPEN** |
| Resin regeneration effluent | Salts from pH changes, calcium, feed ash; acid and alkali | **OPEN**. Raising the pH for liquefaction adds ash that ion exchange must remove (1, col. 3 l. 35–40). The 40 ppm calcium is 0.10 kg per tonne DS |
| Sweet water | Displacement and rinsing of filters, carbon and resin | Returned to dilution, **ASSUMED** |
| Mother liquor | Crystallisation variant only | Co-product, see above |
| Dryer exhaust | Dextrose dust | US EPA lists the source without data (10, pp. 9.9.7-7 and 9.9.7-8) |

For the whole maize or wheat plant, the EU level for waste water is 1.1–3.9 m³ per tonne of raw material (12, Table 26). It must not be charged to the refinery alone.

## Open points

- **Refining loads.** Carbon dose, resin capacity, regenerant use and DS losses. Start from an ash balance: feed ash up to 0.2% of DS (5, col. 4 l. 53–55) plus the pH chemicals.
- **Enzyme mass.** Sources give activity units or litres of trade products. A mass per tonne needs a supplier density and activity.
- **Kinetics.** A fixed conversion to DX 95.5 is enough for a first model; residence times come from the table above.
- **Properties.** Boiling-point rise, viscosity and heat capacity of the syrup, and dextrose solubility with other sugars present, from open data.
- **EU reference document.** Chapter 14 of the BREF (14) could not be read: the copies obtained showed blank pages and the official site was unavailable. Read section 14.2.4 on sweeteners before setting the design basis.
- **Hazards. Not assessed.** Points to resolve: combustible starch and dextrose dust, scalding by steam and hot syrup, acid and alkali for regeneration, enzyme aerosols, and microbial growth in dilute warm liquor and entry into tanks.

## Next deliverable

A block flow diagram and a component balance (starch, glucose, other sugars, ash, water) for the reference syrup, with the evaporator duty at 30 and 35% DS. Check DX against Table III of 1. Then add the monohydrate branch without recycle. First agree on the capacity, the starch slurry over the fence, 71% DS at DX 95.5, and the mother-liquor route. No 3D work is proposed.

## Source register

**Numerical sources**

1. Carroll, Swanson and Trackman (Novo Industri), [US 4,933,279, Starch liquefaction with alpha amylase mixtures](https://patents.google.com/patent/US4933279A/en), 1990. Columns 3 to 8 read in the scan, with Tables I to III as far as printed there. Reuse: see the patent note.
2. Harvey and Witt (Grain Processing), [US 4,622,299, Production of high D.E. syrups](https://patents.google.com/patent/US4622299A/en), 1986. Columns 1 and 2 read in the scan. Reuse: see the patent note.
3. Ahrens and Osthaus (Fried Krupp), [US 4,816,079, Process for continuous crystallization of dextrose monohydrate](https://patents.google.com/patent/US4816079A/en), 1989. Columns 1 and 2 read in the scan; only the description of the conventional process is used. Reuse: see the patent note.
4. Edwards (CPC International), [US 4,357,172, Process for continuous crystallization of alpha monohydrate dextrose utilizing high agitation](https://patents.google.com/patent/US4357172A/en), 1982. Columns 1 to 4, 7 and 8 read in the scan. Reuse: see the patent note.
5. Hurst and Lloyd (Nabisco Brands), [US 4,376,824, Process for producing glucose/fructose syrups from unrefined starch hydrolysates](https://patents.google.com/patent/US4376824A/en), 1983. Columns 3 to 8 read in the scan. Reuse: see the patent note.
6. Daniels (Tate & Lyle), [US 4,342,603, Crystalline glucose and process for its production](https://patents.google.com/patent/US4342603A/en), 1982. Columns 1 to 6 read in the scan. Reuse: see the patent note.
7. Kingma, [US 3,709,731, Production of crystalline dextrose monohydrate](https://patents.google.com/patent/US3709731A/en), 1973. Columns 3 to 6 read in the scan. Reuse: see the patent note.
8. Council of the European Union, [Directive 2001/111/EC](https://eur-lex.europa.eu/eli/dir/2001/111/oj) relating to certain sugars, Annex, part A, points 7 to 10. Read in an Internet Archive copy of EUR-Lex and, for the values, in the [UK archive of EU law](https://www.legislation.gov.uk/eudr/2001/111/annex). Later amendments were not checked. Reuse with acknowledgement under the [EUR-Lex legal notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html).
9. US Food and Drug Administration, [21 CFR 168.110, 168.111, 168.120 and 168.121](https://www.ecfr.gov/current/title-21/part-168), 2023 edition read. US federal regulation, public domain.
10. US Environmental Protection Agency, [AP-42, section 9.9.7, Corn wet milling](https://www.epa.gov/sites/default/files/2020-10/documents/c9s09-7.pdf), January 1995. Process description and emission factor tables read. US government work, public domain.
11. Linnhoff March for the US Department of Energy, [New industrial heat pump applications to fructose production, DOE/ID/12790-2](https://www.osti.gov/servlets/purl/5697718), 1990. Process description and process-modification sections read. Contractor report released by DOE through OSTI; no open licence is stated, so only facts are used, in our own words.
12. European Commission, [Implementing Decision (EU) 2019/2031](https://eur-lex.europa.eu/eli/dec_impl/2019/2031/oj), BAT conclusions for the food, drink and milk industries, section 12 with Tables 25 and 26. Read in an Internet Archive copy. The levels are indicative and exclude polyol production. Reuse: as 8.
13. Galitsky, Worrell and Ruth, [Energy efficiency improvement and cost saving opportunities for the corn wet milling industry, LBNL-52307](https://www.osti.gov/servlets/purl/816536), 2003. Process description, Table 5 and sections 5.6.3 and 5.6.4 read. DOE-funded laboratory report; no open licence is stated, so only facts are used, in our own words.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. By their dates, all patents listed here are past their term.

**Not read, or scope pointers only: no values used**

14. European Commission, Joint Research Centre, [Best available techniques reference document for the food, drink and milk industries](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2020-01/JRC118627_FDM_Bref_2019_published.pdf), 2019, chapter 14. Only the table of contents was legible.
15. The Ullmann articles [Starch](https://doi.org/10.1002/14356007.a25_001.pub4) and [Glucose and Glucose-Containing Syrups](https://doi.org/10.1002/14356007.a12_457.pub2), listed in #729. All rights reserved; not accessed for this brief.
16. Library records at the time of writing: the process folders and `lci/open/` files named above. Data under CC BY 4.0. Feed strengths and the existing estimates are quoted from these.
