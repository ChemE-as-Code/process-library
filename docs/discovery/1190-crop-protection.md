---
stage: design-brief/v1
issue: 1190
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: agrochemicals
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Crop protection: technical glyphosate acid by oxidation of PMIDA

[Issue #1190](https://github.com/ChemE-as-Code/process-library/issues/1190) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not assessed*

**Recommendation.** The Ullmann chapter named on this issue is an agronomic overview with no
synthesis route, so this issue cannot define a process by itself. Take **one active ingredient** as
the reference product and make it **technical glyphosate acid**, N-(phosphonomethyl)glycine,
CAS 1071-83-6, to FAO specification 284/TC of February 2016 (not less than 950 g/kg) [1], made by
the **iminodiacetic acid route**: diethanolamine is dehydrogenated over copper in caustic soda to
disodium iminodiacetate, that solution is acidified and phosphonomethylated with phosphorus
trichloride and formaldehyde to N-(phosphonomethyl)iminodiacetic acid (PMIDA), and the PMIDA is
oxidised with oxygen over a carbon-supported catalyst to glyphosate, carbon dioxide and
formaldehyde. The boundary ends at the **technical acid as a dry powder or a wet cake at the plant
gate**; the amine and potassium salts, the soluble concentrates and the granules are formulation
and belong to [#1173](1173-agrochemical-products.md).

Four things decide it, and each is sourced below:

- **It is the largest crop-protection active with no brief in the library, by a factor of four.** US agricultural use
  in 2012 was **128.6 to 129.9 kt** of glyphosate against 31.5 to 32.0 kt of atrazine and 16.2 to
  18.6 kt of 2,4-D (*calculated*, our own sums of the published county estimates [6]). EPA ranks it
  first among agricultural actives in 2012, at 270 to 290 million lb, and says it has been first
  since 2001 [7, Table 3.4 and narrative, pp. 13-14].
- **The route is identified by an intergovernmental source**, which names exactly two commercial
  families: the alkyl-ester (glycine) pathways, predominant in China, and the iminodiacetic acid
  pathways [3, §1.2.1(a), p. 2].
- **The IDA route's own intermediates are openly reported at commercial scale, by name and site.**
  PMIDA is a TSCA chemical substance and glyphosate is not, so EPA's Chemical Data Reporting
  carries the intermediate: **1.0 to 2.5 billion lb/a for 2021-2023** nationally, manufactured at
  *Bayer CropScience LP, Luling, Louisiana*, declared 100 % an **intermediate**, "processing as a
  reactant", as a **wet solid at 60 to under 90 %** [4]. Disodium iminodiacetate is reported at the
  same site as a **liquid at 30 to under 60 %** [4]. This closes the issue's "deployment evidence:
  unverified" line for the route, though not for any particular design.
- **Its feeds are in the library already.** `ethanolamines-1` makes DEA, `formaldehyde-1` and
  `paraformaldehyde-1` the formaldehyde, `chlor-alkali-1` the caustic soda and chlorine,
  `phosphorus-oxychloride-1` already makes phosphorus trichloride inside its own boundary, and
  `asu-1` the oxygen.

Numbers in square brackets point to the [source register](#source-register). *Calculated* marks our
arithmetic, **ASSUMED** our own choice and **OPEN** data we could not source. Nothing here reserves
a process id, claims maturity or review, or authorises a plant design.

## 1. Which active ingredient, and why not the others

The issue's chapter covers markets, agronomy and formulation types, not manufacture, and the
companion class chapters recorded on it are compound catalogues. A reference process therefore has
to be chosen, not read off. The table ranks the candidates on open use volume and records what the
library already holds.

| Candidate active | US agricultural use 2012, t (EPest-low to EPest-high) [6] | EPA rank and range 2012, million lb [7] | FAO/WHO specification | Library status |
|---|---:|---|---|---|
| **Glyphosate** (herbicide) | **128 588 to 129 870** | 1st, 270-290 | 284/TC, Feb 2016 [1] | **nothing: no brief, no entry** → selected |
| Atrazine (herbicide) | 31 493 to 32 011 | 2nd, 64-74 | old procedure, 1975 | feed only: cyanuric chloride is [#937](937-cyanuric-acid-cyanuric-chloride.md) |
| S-metolachlor (herbicide) | 17 882 to 19 719 | 3rd, 34-44 | racemic only, 1992 | named as a chiral candidate in [#1186](1186-chiral-compounds.md), no source found there |
| 2,4-D (herbicide) | 16 222 to 18 592 | 5th, 30-40 | 2020 | **brief exists**, [#917](917-chlorophenoxyalkanoic-acids.md) |
| Acetochlor (herbicide) | 15 126 to 17 206 | 7th, 28-38 | none | none |
| Chlorothalonil (fungicide) | 5 012 to 5 205 | 10th, 6-16 | 2020 | named as a candidate in [#1546](1546-mancozeb.md), not taken up |
| Mancozeb (fungicide) | 3 201 to 3 363 | 13th, 5-9 | 2021 | **brief exists**, [#1546](1546-mancozeb.md) |
| Paraquat (herbicide) | 2 069 to 3 632 | 23rd, 2-6 | 2021 | none |
| Dicamba (herbicide) | 2 329 to 2 938 | 18th, 3-7 | 2016 | none |
| Carbaryl (insecticide) | 336 to 882 | not in the agricultural top 25 | 2007 | **brief exists**, [#885](885-carbamates.md) |
| Cypermethrin (insecticide) | 39 to 109 | not in the agricultural top 25 | 1995 and later isomers | **brief exists**, [#1047](1047-insect-control.md) |

Three notes on the volume evidence, because the method matters more than the ranking.

1. **EPA's Chemical Data Reporting cannot rank pesticide actives, and the reason is statutory.**
   TSCA excludes "any pesticide … when manufactured, processed, or distributed in commerce for use
   as a pesticide" from the definition of a chemical substance [5b, §2602(2)(B)(ii)], and EPA says
   so in its own words on the CDR reporting overview, adding that the portion made for TSCA uses
   stays reportable [5a]. Searching the 2024, 2020 and 2016 cycles returns **no glyphosate record
   at all** for CAS 1071-83-6 or any of its salts [4]. 2,4-D and diuron do appear, which is why the
   2,4-D brief could use a CDR band [see #917, source 12]; the planning note for this issue
   expected the same here, and it is not available.
2. **The USGS county estimates are the usable US series, and the national figures above are our own
   column sums**, not a USGS-printed number: USGS publishes county rows and a map, not a national
   total [6]. The 2012 file is the last one in the public county series on the programme page; the
   2019 preliminary release (69 compounds, 107 742 county rows), which we summed as well, gives
   123.0 to 124.8 kt of glyphosate on the same method [6b]. The 2012 sum for 2,4-D reproduces the
   figure already published in brief #917 exactly, which is the only cross-check we have on the
   method.
3. **No government or intergovernmental body publishes a world production figure.** IARC reports
   about 600 kt in 2008, 650 kt in 2011 and 720 kt in 2012 and at least 91 producers in 20
   countries, 53 of them in China [3, §1.2.1(b), p. 3], but its own citations are market-research
   reports whose data may not be reproduced here; IARC is the citable venue, not an independent
   measurement. An open-access paper puts world *use* at about 826 kt in 2014 on the same kind of
   industry data [21, Table 4]. The coverage entry therefore carries the band `<1` Mt/a on the IARC
   sentence and nothing finer.

**Explicitly out of scope.** Formulation, which is where a technical active is turned into a
suspension concentrate, a soluble concentrate or a water-soluble granule, stays with
[#1173](1173-agrochemical-products.md); this brief stops at the technical acid. The actives that
already have briefs (mancozeb, 2,4-D, carbaryl, cypermethrin) are not revisited.

## 2. The saleable product

| Item | Value | Status |
|---|---|---|
| Product | technical glyphosate acid, N-(phosphonomethyl)glycine, C3H8NO5P, molecular mass 169.1, CAS 1071-83-6, CIPAC 284 [1, Information, p. 3] | sourced |
| Grade | FAO specification 284/TC (February 2016): glyphosate acid content declared, **not less than 950 g/kg**, and the mean measured content not lower than the declared minimum; a **white dry powder** free from visible extraneous matter and added modifying agents [1, 284/TC clauses 1 and 2.2, p. 4] | sourced |
| Relevant impurities | **formaldehyde at most 1.3 g/kg**; **N-nitrosoglyphosate (NNG) at most 1 mg/kg** [1, clauses 3.1 and 3.2, p. 4] | sourced |
| Wet-cake grade | 284/TK (February 2016): a **white to greyish wet cake**, not less than 950 g/kg on a dry weight basis with a tolerance of ±25 g/kg, loss on drying declared and at most 200 g/kg [1, 284/TK clauses 1, 2.2 and 3.3, p. 5] | sourced |
| Functional unit | **1 t of technical acid (TC) at the plant gate**, 950 g/kg | proposed |
| Capacity | **OPEN**. The only site-level figure we found is claimed confidential [4] | open |
| Geography | not fixed. Named manufacturing evidence is US [4]; most producers are in China [3] | open |

The impurity limits are not decoration: they are route constraints.

- **Formaldehyde is a reagent of this route and a specified impurity of the product.** The 1.3 g/kg
  limit was set on the glyphosate-acid basis by the FAO rules and is close to a US OSHA limit set
  on an as-is basis [2, evaluation 284/2001, p. 29].
- **NNG is formed in the oxidation step.** FAO records that nitrites in the process water, or
  NOx in the air or oxygen used in the oxidation, are the main causes of NNG; the same 1 mg/kg
  limit applies to the acid, the salt concentrates and the formulations because the nitrosation can
  also happen during neutralisation and formulation [2, evaluation 284/2001, pp. 28-29]. An
  air-blown oxidation therefore needs its oxidant specified for NOx, and the process water for
  nitrite.
- **The route is not interchangeable at the specification level.** When one supplier offered
  technical material from **three different manufacturing processes in three different plants**, a
  new impurity appeared, an existing one rose, "its synthetic pathways are clearly different" from
  the reference profile, and equivalence had to be decided on Tier-2 with a full toxicology package
  rather than Tier-1 [1, evaluation 284/2012.2, p. 18]. A change of route is a change of product
  dossier.

Properties of the pure active, from the FAO evaluation (method and substance purity as stated
there) [2, pp. 18-19]: melting point 189.5 ± 0.5 °C and decomposition at 199 ± 1 °C (OECD 102,
999 g/kg), solubility in water 10.5 g/L at 20 °C (OECD 105, 995 g/kg), vapour pressure
1.3 × 10⁻⁵ Pa at 25 °C (EEC A4, 986 g/kg), log Kow below −3.2 at 25 °C and the same at pH 5, 7 and
9 (OECD 107, 974 g/kg), hydrolytically stable at pH 3 to 9 and stable to sunlight for 24 h. The
acid is of medium water solubility and the salts are highly soluble, which is why the sold forms
are salts [2, appraisal, p. 28]. Five-batch analyses of one producer's salt concentrates declared
minimum contents of **439 g/kg** for the isopropylammonium salt and **456 g/kg** for the potassium
salt [1, evaluation 284/2012.1, p. 32] — a useful anchor for the downstream entry, not for this
one.

## 3. Routes, and which to take

| Route | Steps | Demonstrated commercial scale | Open process evidence | Verdict |
|---|---|---|---|---|
| **A. Iminodiacetic acid (IDA) / PMIDA, via diethanolamine** | DEA + 2 NaOH over Cu → disodium IDA + 4 H2; acidify with HCl; + H3PO3 (from PCl3 + water) + CH2O → PMIDA; + ½ O2 over carbon or Pt/C → glyphosate + CO2 + CH2O | **named site and reported volume**: PMIDA 1.0-2.5 billion lb/a nationally, made at Bayer CropScience Luling as a 100 % intermediate; disodium IDA 0.7-1.0 billion lb/a, also made there [4] | phosphonomethylation with full charges and 87.9 / 89.6 % isolated yields [8, Ex. 1 and 2, col. 5 l. 5 - col. 6 l. 14]; oxidation catalysts, conditions, glyphosate concentration and quantified by-products [9, Ex. 5 and Table 2, cols. 25-26], and an oxygen-over-carbon yield series [11b, Table II, cols. 7-8]; DEA dehydrogenation at about 95 % to IDA [12a, col. 4 ll. 1-21] and 77-88 % to disodium IDA [12b, Table 2, col. 21]; waste-stream composition [14] | **selected** |
| A′. Same, with IDA from iminodiacetonitrile (HCN route) | HCN + CH2O + NH3 (as hexamine) → IDAN; alkaline hydrolysis → disodium IDA | named by IARC as one of the three IDA sub-routes [3] | continuous IDAN reactor with residence time, temperature and yields to 91 % IDA on HCN charged [13, Ex. 1, col. 6 l. 60 - col. 7 l. 20 and Table I, col. 8]; the hydrolysate strength and the 2.5 NaOH/IDAN ratio are stated in [8, col. 3 ll. 20-26 and col. 4 ll. 60-68] | variant; needs `hydrogen-cyanide-1` and ammonia, and shifts the hazard profile |
| A″. Same, with IDA from chloroacetic acid | chloroacetic acid + ammonia → IDA | named by IARC [3] | none read; `glycine-1` already makes iminodiacetic acid as its 5 % by-product from the same chemistry | variant; the cheapest library link, the weakest evidence |
| **B. Alkyl ester (glycine) route** | glycine + paraformaldehyde + dimethyl phosphite in methanol with triethylamine or an alkali → the cyclic/ester intermediate; HCl hydrolysis → glyphosate + CH3Cl | **predominant in China** [3, §1.2.1(a)]; no site-level open volume. US dimethyl phosphite is reported at only 1-5 million lb/a and its reported US uses are lubricant and catalyst sectors, not pesticide manufacture [4] | plant-scale and bench examples with charges, times and two yields (56.7 % on dimethyl phosphite, 68.1 % on glycine) [15, Ex. 4, col. 4 l. 53 - col. 5 l. 18; Ex. 8, col. 6 ll. 9-40]; the route, its methyl chloride and triethylamine recovery described by a Monsanto patent [14, col. 2 l. 8-33]; dimethyl phosphite from PCl3 and methanol at 70.2 % on PCl3 [16, Ex. 5, col. 4 ll. 38-53] | strong second; see below |
| C. Chloromethylphosphonic acid route | glycine + ClCH2PO3H2 in caustic soda, 20 h reflux, acidify | historical | described by WHO/IPCS from a 1991 secondary source [19, §3.1.1] | historical, not taken |

**Why route A and not B.** On world tonnage B is the larger route, and an honest brief has to say
so. A is selected anyway, for reasons that are about evidence rather than about market share:

1. **Only A has an open, government-published, per-site production record.** CDR names the plant,
   the activity, the physical form, the concentration band and the function for both IDA
   intermediates [4]. For B, the openly reported US volume of its phosphorus feed is three orders of
   magnitude smaller and is attributed to other sectors [4].
2. **A's per-step numbers come from patents whose examples carry full charges and isolated
   yields** [8, 9, 11b, 12a, 12b], all read from the printed documents and cited by column and line
   in section 5.4, so the balance in section 5 can be built on stated quantities rather
   than on our own ratios. For B, the examples we read combine triethylamine with *diethyl*
   phosphite, or dimethyl phosphite with an alkali; no worked example we read combines triethylamine
   and dimethyl phosphite with hydrochloric-acid hydrolysis and states a yield [15].
3. **A's product is the FAO reference profile.** The specification rests on the two original
   suppliers' material [2, p. 17], and the FAO text about the oxidation step [2, p. 29] only makes
   sense for an oxidative route.
4. **B is the better second entry, not a worse one.** It consumes `glycine-1` and
   `paraformaldehyde-1` directly, and its by-product methyl chloride is a library product
   (`chloromethane-1`) that a patent says is recovered for organosilane manufacture [14, col. 2
   l. 21-24]. A pair of entries, one per route, would be the honest way to carry the world mix.
   Its stoichiometry is worked out in section 6 so that the comparison is not lost.

## 4. Boundary

**Inside:** DEA dehydrogenation with its hydrogen off-gas, the acidification and phosphonomethylation
with PCl3 hydrolysis on site, PMIDA filtration and washing, the oxidation reactor with its catalyst
filtration and recycle, glyphosate crystallisation, filtration and washing, drying and milling to
the dry powder, the vent and the HCl scrubber, and the mother-liquor handling up to the battery
limit.

Every rate in this brief is **per tonne of technical acid (TC, 950 g/kg) at the plant gate**, the
functional unit of section 2; section 5 states the basis in full and closes on it.

| Crossing the boundary | Stream | State of knowledge |
|---|---|---|
| In | diethanolamine (`ethanolamines-1`, 99.5 wt%) | rate below |
| In | caustic soda 50 wt% (`chlor-alkali-1`) | rate below; the free caustic in the hydrolysate is a sourced excess [8] |
| In | phosphorus trichloride, or white phosphorus and chlorine to make it on site | rate below; **no library producer sells PCl3** — `phosphorus-oxychloride-1` makes it only as its own intermediate |
| In | formaldehyde as 44 wt% formalin (`formaldehyde-1`) or paraformaldehyde | rate below, 1.2 mol per mol IDA [8, col. 3 ll. 49-51] |
| In | oxygen (`asu-1`), specified for NOx [2] | rate below |
| In | process water specified for nitrite [2], wash water, catalyst make-up (carbon, platinum), electricity, steam, cooling | utilities **OPEN** |
| Out | technical glyphosate acid, 950 g/kg | the product |
| Out | hydrogen from the dehydrogenation | 55 kg/t *calculated*; a fuel or a co-product, allocation **OPEN** |
| Out | sodium chloride in the mother liquor | 844 to 1037 kg/t *calculated*, section 5 |
| Out | carbon dioxide from the oxidation vent | 406 to 442 kg/t *calculated*, section 5 |
| Out | formaldehyde and formic acid in the liquor | 13.9 to 31.3 and 34.1 to 44.6 kg/t, from the sourced by-product pattern [9, Table 2, cols. 25-26] |
| Out | surplus hydrogen chloride from the PCl3 hydrolysis | 299 kg/t *calculated*, after neutralising the surplus caustic; scrubbed in the patent example [8, Ex. 2, col. 5 ll. 43-45] |
| Out | mother liquor carrying up to about 2 wt% glyphosate and up to about 10 wt% sodium chloride, with phosphonic acids and other impurities, holding 5 to 10 % of the glyphosate produced | sourced [14, col. 6 l. 34-45 and col. 3 l. 57-61], **unverified** in this pass, see the register |
| Out | spent catalyst and filter carbon | **OPEN** |

**Outside:** the manufacture of every feed, salt formation and formulation ([#1173](1173-agrochemical-products.md)),
field application, and any effluent treatment beyond the battery limit. US effluent limits for this
product exist: glyphosate manufacture is named in the organic pesticide active ingredient
subcategory of 40 CFR part 455, with the BOD5 and TSS limitations applying but not the COD
limitation [17, §455.20(a)].

## 5. Mass balance of the selected route, per tonne of technical product

**The basis, used by every table in this section.** One tonne of **technical glyphosate acid (TC)
at 950 g/kg**, the functional unit of section 2, which is **950 kg of glyphosate acid**
(**5.6189 kmol**) plus **50 kg of residual moisture and impurities**, taken here as water
(**ASSUMED**: the specification sets a minimum acid content and limits two named impurities, and
says nothing about what makes up the rest [1, 284/TC clauses 1-3, p. 4]). Rates on a 100 % acid
basis are these divided by 0.95. Molar masses are our own sums of the CIAAW abridged standard
atomic weights [20]: glyphosate 169.073, PMIDA 227.109, iminodiacetic acid 133.103, disodium
iminodiacetate 177.067, diethanolamine 105.137, phosphorous acid 81.995, PCl3 137.324,
formaldehyde 30.026, NaOH 39.997, HCl 36.458, NaCl 58.440, CO2 44.009, formic acid 46.025,
water 18.015, H2 2.016, O2 31.998.

### 5.1 The four reactions

```
(1)  HN(C2H4OH)2 + 2 NaOH            ->  NaOOC-CH2-N(H)-CH2-COONa + 4 H2
(2)  Na2(IDA) + 2 HCl                ->  HN(CH2COOH)2 + 2 NaCl
(3)  HN(CH2COOH)2 + H3PO3 + CH2O     ->  PMIDA + H2O
(4)  PMIDA + 1/2 O2                  ->  glyphosate + CO2 + CH2O
```

with the phosphorous acid made in the same pot from `PCl3 + 3 H2O -> H3PO3 + 3 HCl`, as the
phosphonomethylation patent states and does [8, col. 1 l. 60 - col. 2 l. 2 and col. 2 ll. 62-68].
Summing (1) to (4), the formaldehyde of (3) and (4) cancels:

```
DEA + 2 NaOH + 2 HCl + H3PO3 + 1/2 O2 -> glyphosate + 4 H2 + 2 NaCl + CO2 + H2O
```

**The route needs no net formaldehyde if the oxidation's formaldehyde is recovered and returned to
the phosphonomethylation.** Whether it can be is the single most consequential open question on
this page; section 5.3 shows what the one sourced by-product measurement implies.

### 5.2 Stoichiometric minima, per tonne of technical acid

| | Stream | kmol/t TC | kg/t TC |
|---|---|---:|---:|
| In | diethanolamine | 5.6189 | 590.75 |
| In | caustic soda (as NaOH) | 11.2377 | 449.48 |
| In | hydrogen chloride | 11.2377 | 409.71 |
| In | phosphorous acid | 5.6189 | 460.72 |
| In | oxygen (cleavage only) | 2.8094 | 89.90 |
| | **total in** | | **2000.55** |
| Out | technical acid at 950 g/kg (950.00 kg of acid + 50.00 kg of moisture) | — | 1000.00 |
| Out | hydrogen | 22.4755 | 45.31 |
| Out | sodium chloride | 11.2377 | 656.73 |
| Out | carbon dioxide | 5.6189 | 247.28 |
| Out | free reaction water (after the 50.00 kg retained in the product) | 2.8434 | 51.22 |
| | **total out** | | **2000.55** |

The balance closes exactly, as it must. Two substitutions change it:

- **Sulfuric instead of hydrochloric acidification** replaces 409.71 kg of HCl by **551.05 kg of
  H2SO4** and 656.73 kg of NaCl by **798.08 kg of Na2SO4** (*calculated*). The patent route uses
  the chloride and says it is preferred because it is most economical when the PCl3 is converted in
  situ, sulfuric acid being preferred only where phosphorous acid is bought [8, col. 2 ll. 48-56],
  and the Monsanto waste patent reports sodium chloride in the mother liquor of commercial
  PMIDA-route plants [14, col. 6 ll. 34-45, **unverified**, see the register], so the chloride case
  is the base case here; the sulfate variant is the older IDA-recovery practice the same patent's
  background describes [8, col. 1 ll. 35-40].
- **Making the phosphorous acid on site** adds **771.61 kg of PCl3 and 303.67 kg of water** per
  tonne and releases **614.56 kg of HCl** (*calculated*), of which 409.71 kg is consumed in (2);
  the plant is then **hydrochloric-acid-long by 204.85 kg/t TC** at the stoichiometric minimum, and
  more at the real reagent ratios below.

### 5.3 What the one sourced by-product measurement does to the carbon and oxygen

A Monsanto catalyst patent reports, for its standard PMIDA oxidation (11.48 g PMIDA, 0.5 % catalyst
on a dry basis, total reaction mass 140 g, 90 °C, 50 psig, 900 rpm, oxygen at 100 mL/min [9, Ex. 5,
col. 25 ll. 20-24], the reaction time being the point at which at least 98 % of the PMIDA has been
consumed [9, Table 1 footnote 1, col. 24]), the product and the by-products **per gram of
glyphosate product** for 5 % Pt on activated carbon as received and after reduction in 20 %
hydrogen at 640 °C [9, Table 2, cols. 25-26]. Restated on 1 t of technical acid (the table's own
figures times 0.95, since 1 t TC carries 950 kg of acid) and converted to moles with the masses
above:

| By-product | As-received Pt/C | H2-reduced Pt/C |
|---|---:|---:|
| Formic acid, kg/t TC (reported as 46.99 and 35.87 mg/g of product) | 44.64 | 34.08 |
| Formaldehyde, kg/t TC (32.96 and 14.60 mg/g) | 31.31 | 13.87 |
| N-methylglyphosate (NMG), kg/t TC (3.58 and 1.32 mg/g) | 3.40 | 1.25 |
| AMPA, kg/t TC (172.5 and 182.0 ppm) | 0.164 | 0.173 |
| Platinum in solution, g/t TC (32.26 and 10.50 µg/g) | 30.6 | 10.0 |

Reaction (4) makes 5.6189 kmol, or 168.71 kg, of formaldehyde per tonne of technical acid. Of that,
1.0428 kmol survives as formaldehyde and 0.9699 kmol as formic acid on the as-received catalyst,
so **3.6062 kmol, 64.2 %, has gone to CO2**; on the reduced catalyst the figures are 0.4619 and
0.7404 kmol, so **4.4166 kmol, 78.6 %, has gone to CO2** (*calculated*, charging the whole
difference to complete oxidation and neglecting the small carbon in NMG and AMPA; the percentages
do not depend on the basis). The patent states the chemistry that makes this expected: the carbon
converts PMIDA to glyphosate and formaldehyde, and the noble metal oxidises the formaldehyde to
carbon dioxide and water, while formaldehyde left in the liquor reacts with glyphosate to give NMG
[9, col. 1 ll. 45-51 and col. 2 ll. 1-30].

| Per tonne of technical acid | Stoichiometric minimum | As-received Pt/C | H2-reduced Pt/C |
|---|---:|---:|---:|
| Oxygen, kg/t TC | 89.90 | 220.81 | 243.06 |
| Carbon dioxide, kg/t TC | 247.28 | 405.99 | 441.65 |
| Formaldehyde recoverable for recycle, kg/t TC | 168.71 | 31.31 | 13.87 |

So **the formaldehyde credit is largely burnt on a noble-metal catalyst**, the oxygen demand is
2.5 times the cleavage stoichiometry, and the vent carries about 0.41 to 0.44 t of CO2 per tonne of
technical acid from the oxidation alone. A carbon-only catalyst is the other end of the trade: the
same patent's background says carbon-only processes tend to produce greater concentrations of
formaldehyde by-product [9, col. 2 ll. 3-8], and the earlier carbon-catalysed patent reports
glyphosate yields of 83.59 to 100 % across its catalyst-reuse experiments [11b, Table II, cols. 7-8].
Which end a plant sits on decides both the formaldehyde purchase and the CO2 vent, and no open
source we read measures it at plant scale.

### 5.4 The step yields, read correctly from the patents

Every per-step figure below was read from the printed patent, with the column and line given. The
oxidation line is the one that decides the balance, and it is also the one most easily misread: a
**selectivity is not a yield**.

| Step | Figure as printed | Yield on the species charged | Source |
|---|---|---|---|
| DEA → iminodiacetic acid over Raney copper in caustic | "in all cases the yield of iminodiacetic acid was about 95 %", first cycle 4.0 h, 62.5 g (0.59 mol) DEA, 50 g (1.25 mol) NaOH, 12.4 g catalyst, 160 °C, 9.5 kg/cm² | **about 95 %** | [12a, Ex. 1 and Table 1, col. 4 ll. 1-21] |
| DEA → disodium iminodiacetate over Cu on nickel sponge | disodium iminodiacetic acid yield **77.1 %** then **88.3 %** over two 4.4 h cycles, with 4.3 % and 4.2 % sodium glycinate beside it; 150 °C, 135 psig, run until H2 evolution fell to 5 sccm | **77.1 / 88.3 %** | [12b, Ex. 2, col. 20 ll. 39-67 and Table 2, col. 21] |
| disodium IDA → PMIDA | **87.9 %** isolated at 99.75 % assay (Ex. 1) and **89.6 %** at 98.4 % assay (Ex. 2); PCl3 added at 110-117 °C, formalin at 108-110 °C over about an hour with a 90 min hold | **87.9 / 89.6 %** | [8, Ex. 1, col. 5 ll. 5-30; Ex. 2, col. 5 l. 31 - col. 6 l. 14] |
| PMIDA → glyphosate, peroxide with sodium tungstate, then vanadyl sulfate | **96.7 % conversion at 91.4 % selectivity** (Ex. 1) and **91.8 % at 96.3 %** (Ex. 2, tungsten plus molybdenum); conversion and selectivity are defined in the patent itself, selectivity on the PMIDA *converted* | **88.4 %** in both examples (*calculated*, conversion × selectivity) | [10, Ex. 1, col. 5 ll. 26-53; Ex. 2, col. 5 l. 54 - col. 6 l. 14; definitions col. 5 ll. 18-25] |
| PMIDA → glyphosate, oxygen over 5 % Pt on carbon | glyphosate **5.58 wt%** on an 11.48 g PMIDA charge in a 140 g reaction mass (as received), **5.54 wt%** (H2-reduced) | **91.4 / 90.8 %** of theory (*calculated*, 169.073/227.109 g of glyphosate per g of PMIDA, and **ASSUMED**: the 140 g is the *charge* the example states, not a weighed final liquor, so the yield takes the liquor to still weigh 140 g when the concentration is read) | [9, Ex. 5, col. 25 ll. 20-24 and Table 2, cols. 25-26] |
| PMIDA → glyphosate, oxygen over activated carbon alone | glyphosate yields **83.59 to 100 %** over 17 catalyst-reuse experiments (7 to 23), **93.11, 94.24, 93.21 and 93.11 %** in the four runs on 0.5 g of fresh catalyst with 4.0 g of PMIDA in 100 g of water, 2.0 h at 3.1 kg/cm² and 86-95 °C | **83.6 to 100 %**, about **93 %** on fresh catalyst | [11b, Ex. 2, col. 6 l. 56 - col. 7 l. 2 and Table II, cols. 7-8] |
| reagent ratios | **1.1 mol PCl3 and 1.2 mol CH2O per mol of IDA** preferred (0.8 to 1.4 allowed), disodium IDA fed at 38-44 wt%, excess HCl kept at 5 wt% or more to suppress N-methyl-IDA | — | [8, col. 3 ll. 20-26 and ll. 45-52, col. 3 l. 66 - col. 4 l. 20] |

**What the base case takes, and why.** Step (1) **95 %** [12a], step (3) **89.6 %** [8, Ex. 2] and
step (4) **91.4 %** [9] — an **overall 77.8 % on diethanolamine** (*calculated*) — with the patent's
own 1.1 and 1.2 reagent ratios. The step (4) figure is a *yield*: it is calculated from the
glyphosate concentration the catalyst patent reports for the oxygen oxidation whose by-products
section 5.3 already uses, so the yield and the by-product pattern come from the same example on the
same charge. It rests on one **ASSUMED** step: the example states a 140 g reaction mass as charged
and never reports a final liquor mass, so turning its 5.58 wt% into a yield takes the liquor to
still weigh 140 g at the end. The oxidation absorbs oxygen and vents carbon dioxide, so the true
final mass is not 140 g, and the yield moves with it by whatever that drift is; nothing in the
patent bounds it. **The earlier reading of this brief used 91.4 % as if it were the yield of [10]; it is
not.** In [10] the 91.4 % is a selectivity at 96.7 % conversion, which on PMIDA charged is a yield
of **88.4 %**, and that example is a peroxide oxidation with a tungsten catalyst, not the oxygen
oxidation of the selected route. The three sourced readings of the step therefore sit at **88.4 %**
(peroxide, once through), **90.8 to 91.4 %** (oxygen over Pt/C) and **83.6 to 100 %, about 93 % on
fresh catalyst** (oxygen over carbon alone). At 88.4 % instead of 91.4 % the PMIDA charge and every
input that scales with it — diethanolamine, caustic soda, PCl3, formaldehyde and the hydrolysis
water — rise by **3.4 %**, while the oxygen and the carbon dioxide, which are tied to the product
and to the by-product pattern, do not; that is the sensitivity to carry forward. All of them are laboratory or bench charges; none is a plant figure.

**The closing balance, per tonne of technical acid.** One route (A, chloride case, PCl3 hydrolysed
on site), one basis (1 t TC at 950 g/kg), once-through with no PMIDA or formaldehyde recycle, the
as-received Pt/C by-product pattern of section 5.3, and hydrogen taken as 4 mol per mol of DEA that
reaches IDA (**ASSUMED**: the patents report hydrogen evolution as the end-point signal, not a
rate). Reagent water — the water in 50 wt% caustic, 44 wt% formalin and the 38-44 wt% hydrolysate —
is **excluded**; the only water in is what the PCl3 hydrolysis consumes.

| | Stream | kmol/t TC | kg/t TC |
|---|---|---:|---:|
| In | diethanolamine (100 %) | 7.2222 | 759.32 |
| In | caustic soda (as NaOH), 2 per DEA | 14.4445 | 577.74 |
| In | phosphorus trichloride, 1.1 per IDA | 7.5472 | 1036.48 |
| In | formaldehyde (as CH2O), 1.2 per IDA | 8.2333 | 247.21 |
| In | oxygen (cleavage, plus the formaldehyde burnt, section 5.3) | 6.9006 | 220.81 |
| In | process water for the PCl3 hydrolysis | 22.6417 | 407.89 |
| | **total in** | | **3249.45** |
| Out | **technical glyphosate acid, 950 g/kg** (950.00 kg of acid + 50.00 kg of moisture) | — | **1000.00** |
| Out | hydrogen from the dehydrogenation | 27.4445 | 55.33 |
| Out | sodium chloride in the mother liquor (all of the sodium charged: 13.7222 kmol carried by the disodium IDA, 0.7223 kmol from the caustic left surplus by the DEA that does not convert) | 14.4445 | 844.18 |
| Out | carbon dioxide, oxidation vent | 9.2251 | 405.99 |
| Out | surplus hydrogen chloride (825.54 liberated, less 500.33 consumed on the disodium IDA and 26.33 neutralising the surplus caustic) | 8.1972 | 298.88 |
| Out | formaldehyde in the liquor, from the oxidation | 1.0428 | 31.31 |
| Out | formic acid in the liquor | 0.9699 | 44.64 |
| Out | PMIDA not converted to glyphosate, carried as PMIDA (8.6 % of the charge; it leaves as residual PMIDA and as by-products, among which the measured NMG and AMPA are 3.40 and 0.16 kg/t TC) | — | 120.07 |
| Out | phosphorous acid unreacted in the liquor (the 1.1 excess) | 1.3997 | 114.77 |
| Out | formaldehyde unreacted in the phosphonomethylation (the 1.2 excess) | 2.0858 | 62.63 |
| Out | IDA not phosphonomethylated, as IDA | 0.7136 | 94.98 |
| Out | DEA not converted to IDA, as DEA | 0.3611 | 37.97 |
| Out | free reaction water, including the 0.7223 kmol from neutralising the surplus caustic (after the 50.00 kg retained in the product) | 7.7005 | 138.73 |
| | **total out** | | **3249.45** |

**There is no by-difference line, because the sodium is now accounted.** The caustic is charged at
2 mol per mol of diethanolamine, but only the 95 % of the DEA that reaches iminodiacetic acid
carries its two sodium atoms into the disodium salt and so into the chloride at acidification. The
other 0.7223 kmol/t TC of sodium — 28.89 kg as NaOH — stays as free caustic in the hydrolysate and
is neutralised at the acidification by part of the surplus hydrochloric acid: 26.33 kg of HCl,
giving 42.21 kg more sodium chloride and 13.01 kg more water. That is exactly the 28.89 kg an
earlier version of this table left as an unidentified residue. With it written out, carbon,
hydrogen, nitrogen, oxygen, sodium, chlorine and phosphorus each balance, and the lumped loss
streams are still written as the species charged (unconverted DEA as DEA, unphosphonomethylated IDA
as IDA, unoxidised PMIDA as PMIDA), so the real by-products they stand for — sodium glycinate from
the dehydrogenation, NMG and AMPA from the oxidation — are named by the species they came from
rather than hidden in a residue; what is not known is how those lumps are distributed among them.
Every figure is rounded to 10 g, so a printed column can sum a few hundredths of a kilogram away
from its total. The PMIDA charged to the
oxidation is **1396.17 kg/t TC** (6.1476 kmol), the iminodiacetic acid **913.24 kg** as IDA
(1214.88 kg as the disodium salt) and the phosphorous acid formed **618.84 kg**.

**Cross-check on the salt, and it does not agree.** The phosphonomethylation example states its own
reactor contents at the end of the PCl3 addition — 66.9 g of IDA hydrochloride, 57.93 g of NaCl,
6.86 g of HCl, 84.55 g of water and 38.17 g of phosphorous acid — and isolates 78.21 g of dry
solids at 99.75 % assay [8, Ex. 1, col. 5 ll. 13-30], which is **0.743 kg of NaCl per kg of PMIDA**
(*calculated*) and hence **1037 kg of NaCl per tonne of technical acid** at the PMIDA charge above,
against the 844 kg of all the sodium charged above. The difference, 23 %, is free caustic in the
hydrolysate *beyond* the 2 mol per mol of DEA charged here (4.37 wt% NaOH beside 37.96 wt% disodium
IDA in that example [8, col. 5 ll. 6-8]) and the excess hydrochloric acid the process keeps to
suppress N-methyl-IDA, both of which leave as salt. **The salt load is
therefore 0.84 to 1.04 t per tonne of technical acid**, and which end depends on the hydrolysate
specification, which is a purchase or an upstream design decision, not a stoichiometric one. The
balance above takes the lower end; the upper end adds 193 kg/t TC of sodium chloride and the
caustic and hydrochloric acid that go with it.

**Energy is OPEN.** No open source we read gives a steam, power, cooling or refrigeration figure
for any step of this route, and we have not estimated one. What is known qualitatively: the
dehydrogenation runs at 150-160 °C and about 9 bar (9.5 kg/cm² in one patent [12a, col. 4 ll. 10-12],
135 psig in the other [12b, col. 20 ll. 59-62]) and *releases* hydrogen; the hydrolysis and
phosphonomethylation are refluxed at 108-120 °C [8, col. 3 ll. 5-7 and ll. 44-46]; the oxidation is
run at 70-100 °C under 3.1 kg/cm² to 50 psig of oxygen [9, col. 25 ll. 20-24; 11b, col. 6 ll. 65-67;
11c, col. 8 ll. 58-62]; and the product has to be crystallised, filtered, washed and dried below its
199 °C decomposition point [2].

## 6. The glycine route, for comparison

Per mole of glyphosate the alkyl-ester route is

```
glycine + CH2O + (CH3O)2P(O)H + 2 HCl -> glyphosate + 2 CH3Cl + H2O
```

which **on the same basis as section 5, 1 t of technical acid at 950 g/kg**, is **421.79 kg glycine,
168.71 kg formaldehyde, 618.35 kg dimethyl phosphite and 409.71 kg HCl in, against 1000.00 kg of
technical acid (950.00 kg of acid and 50.00 kg of moisture), 567.37 kg of methyl chloride and
51.22 kg of free water out** (*calculated*; mass closes at 1618.56 kg each way, at 100 % yield). If
the dimethyl phosphite is made on site from `3 CH3OH + PCl3 -> (CH3O)2P(O)H + CH3Cl + 2 HCl`, that
adds **540.12 kg of methanol and 771.61 kg of PCl3** per tonne and releases a further **283.69 kg of
methyl chloride and 409.71 kg of HCl** — exactly the hydrogen chloride the hydrolysis needs
(*calculated*). The integrated route therefore produces about **0.85 t of methyl chloride per tonne
of technical acid** and buys no hydrochloric acid, which is why a patent describes the methyl
chloride as recovered for organosilane manufacture [14, col. 2 l. 21-24]. This is stoichiometry at
100 % yield, not a balance: the published plant-scale example runs in methanol with potassium
hydroxide and recovers **43 kg of product of 97.5 % purity** from a charge of 43.3 kg (0.58 kmol) of
glycine, 42.3 kg of dimethyl phosphite and 17.3 kg of paraformaldehyde, with 19 kg (0.25 kmol) of
glycine recovered for reuse — about **75 % on the glycine consumed** and 43 % on the glycine charged
(*calculated*) [15, Ex. 8, col. 6 ll. 9-40]; the bench example of the same patent that states yields
gives **56.7 % on dimethyl phosphite and 68.1 % on glycine** at 98.2 % purity [15, Ex. 4, col. 4
l. 53 - col. 5 l. 18]. Its waste stream is reported as similar to the IDA route's in glyphosate and
sodium chloride content, with glyphosine, glycine, phosphorous acid, phosphoric acid and
hydroxymethylphosphonic acid besides [14, col. 6 l. 34-45], and the product typically carries
0.3 to 1 wt% glyphosine on a glyphosate acid-equivalent basis [14, col. 4].

## 7. What the library already has

| Library item | What it would give this process | What it does not give |
|---|---|---|
| `ethanolamines-1` | DEA at 99.5 wt%, 33.9 wt% of its product split | nothing about the dehydrogenation |
| `chlor-alkali-1` | 50 wt% caustic soda and dry chlorine | — |
| `formaldehyde-1`, `paraformaldehyde-1` | 50 wt% formalin, and 95 wt% flakes | the 44 wt% formalin the patent example uses [8, col. 3 ll. 32-36]: dilution or a different absorber strength |
| `phosphorus-oxychloride-1` | the PCl3 chemistry and its reactor-still, from white phosphorus and chlorine, inside its own boundary | PCl3 is not one of its products: a PCl3 entry or an estimate proxy would be needed |
| `asu-1` | oxygen at 99.7 mol% | its NOx content, which the NNG limit makes relevant [2] |
| `hydrogen-cyanide-1`, `ammonia-1` | the IDAN variant's feeds | — |
| `glycine-1` | glycine for route B, and iminodiacetic acid as its own 5 % by-product | — |
| `chloromethane-1`, `methylchlorosilanes-1` | the consumer of route B's methyl chloride | — |
| `hydrogen-chloride-1`, `chlorine-from-hcl-1` | an outlet for the surplus HCl | — |
| `sodium-tripolyphosphate-1`, `phosphoric-acid-purified-1` | the library's other phosphorus chemistry, for comparison | no phosphorous acid anywhere |

Nothing in the library consumes glyphosate, so this would be a terminal product, as mancozeb is.
`viscose-staple-1` and `chloroacetic-acid-1` are the closest precedents for a chloride-salt-laden
aqueous effluent.

## 8. Open points

1. **O-1 Formaldehyde recovery.** Whether the oxidation's formaldehyde is recovered and recycled to
   the phosphonomethylation, and at what efficiency. This swings the purchased formaldehyde between
   0 and 247 kg/t TC and the vent CO2 between 247 and 442 kg/t TC (section 5.3). The only
   measurement we have is a 200 mL laboratory reactor [9, Ex. 5, col. 25 ll. 20-24].
2. **O-2 The oxidation catalyst and its yield at scale.** The carbon-only and the noble-metal cases
   are different plants: different oxygen demand, different formaldehyde, different NMG and AMPA in
   the product, different catalyst loss. The three sourced readings of the step yield span 88.4 to
   about 93 % and come from three different oxidants and catalysts (section 5.4); the platinum lost
   to solution in [9, Table 2, cols. 25-26] is 10.50 to 32.26 µg/g of product, that is 10 to 31 g/t
   TC, which is a cost and an effluent item. No plant figure was found for either. One internal
   inconsistency should be noted against this source: the residual PMIDA of 0.4619 and 0.4430 wt%
   of the 140 g reaction mass is 5.6 and 5.4 % of the 11.48 g charged, which does not sit with the
   footnote defining the end point as at least 98 % of the PMIDA consumed; the yield used here
   rests on the glyphosate concentration, not on the residual.
3. **O-3 The hydrolysate specification.** Free caustic and excess HCl set the salt load between 844
   and 1037 kg/t TC (section 5.4). A purchase specification or an integrated design decision is needed
   before either figure can be called the plant's.
4. **O-4 Phosphorus trichloride.** No library process sells it, and the brief assumes it is made on
   site or bought. Its own route (white phosphorus and chlorine) is inside
   `phosphorus-oxychloride-1`; whether to extend that entry or write a PCl3 entry is a library
   decision, not an engineering one.
5. **O-5 Energy.** Entirely OPEN (section 5.4). Also the hydrogen from the dehydrogenation: rate
   55 kg/t TC *calculated* on 4 mol per mol of DEA reaching IDA (ASSUMED), but its purity, pressure and whether it is burnt or exported decide both
   the utility balance and the allocation.
6. **O-6 The mother liquor.** Composition is sourced only as "up to" figures [14]; the volume per
   tonne, the fate of the 5 to 10 % of the glyphosate it carries, and the treatment (the patent
   family exists precisely because that liquor is hard to treat) are OPEN. A patent on recovering
   chloride from PMIDA brine was identified but could not be read, so nothing from it is used here.
7. **O-7 NOx and nitrite control**, which the 1 mg/kg NNG limit forces onto the oxidant and the
   process water [2]. No open specification for either was found.
8. **O-8 Capacity, operating hours and site.** All OPEN; the only site-level production figures are
   claimed confidential [4].
9. **O-9 The world route mix.** IARC says the alkyl-ester route predominates in China and that
   China makes more than 40 % of world supply [3], but no openly citable numeric split between the
   two route families was found; the figure that circulates traces to a paywalled paper that was
   not read.
10. **O-10 Property model.** An electrolyte system (Na, Cl, H3PO3, PMIDA, glyphosate, formaldehyde,
    formic acid in water) with two crystallisations and a gas-liquid oxidation. No solubility data
    for PMIDA or glyphosate beyond the 10.5 g/L of the pure acid at 20 °C [2] were found, and no
    electrolyte parameters were looked up.
11. **O-11 Whether the library wants this product**, and in which geography, given the regulatory
    history of the substance. This brief takes no position and records none: the FAO specification
    and the EPA and USGS use data are the only status facts used.
12. **O-12 A second entry for route B**, so that the world mix is represented. Section 6 is a
    stoichiometric sketch, not a design.

## 9. Next deliverable

A **block flow diagram with a stream register on 1 t of technical acid**, carrying the four
reactions of section 5.1, the sourced excesses (1.1 PCl3 and 1.2 CH2O per IDA) as specified inputs,
and the two oxidation cases of section 5.3 as two cases rather than one blended set. O-1, O-2 and
O-3 should have a sourced or owner-given basis before anything on it is called a balance, and the
energy line should stay visibly empty until a source exists. Nothing on this page authorises a
process folder, a chemicals-registry entry or 3D work; the coverage entry added with it is
unranked and tier 0, which is a planning placeholder.

## Source register

All sources read on 2026-12-30 unless stated. Every number above is restated or recalculated from
these in our own form; no table, figure or passage is reproduced. US patents are publications of
the United States government's patent examination and carry no copyright notice.

**How the patents were verified.** Sources 8, 9, 10, 11a, 11b, 11c, 12a, 12b, 13, 15 and 16 were
re-read for this revision from the **printed patent facsimiles** (the granted-document PDFs, not a
summary or a reformatted web text), and every number taken from them was checked against the
printed page. The **column and line numbers cited are the printed ones**, read from the marginal
line numbers of the facsimile; where a quantity straddles a line break the cited range covers it,
and single-line references may be out by one line because the marginal numbers are printed every
fifth line. Source 14 could **not** be retrieved in this pass (see its row); its references are
retained from the earlier reading and are marked **unverified**, and no number in section 5 depends
on it.

| ID | Source | What was read | Reuse |
|---|---|---|---|
| 1 | FAO/WHO, [FAO Specifications and Evaluations for Glyphosate, February 2016](https://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Glyphosate_2016_02_10.pdf) | Information (p. 3: formula, molecular mass, CAS, CIPAC, salt CAS numbers); 284/TC (p. 4: description, 950 g/kg, formaldehyde and NNG limits); 284/TK (p. 5: wet cake, ±25 g/kg, loss on drying); evaluation 284/2012.1 (p. 32: the salt-concentrate minimum contents, the manufacturing-process change and the mass balances) and 284/2012.2 (p. 18: three manufacturing processes in three plants, the new impurity, Tier-2) | FAO document, freely downloadable, no licence statement: facts restated in our own words with the citation |
| 2 | FAO, [FAO Specifications and Evaluations for Plant Protection Products: Glyphosate, 2000/2001](https://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/glypho01.pdf) | 284/TC and 284/TK (pp. 6-8); evaluation 284/2000 (pp. 17-19: the submitters, the uses, the pure-substance properties with method and purity, the confidential manufacturing process, the 950 g/kg purity, the batch mass balances); evaluation 284/2001 (pp. 28-29: the appraisal, the NNG formation routes including NOx in the oxidation air or oxygen, the formaldehyde limit and its OSHA comparison) | as 1 |
| 3 | IARC/WHO, [IARC Monographs Volume 112, Glyphosate](https://publications.iarc.who.int/download/mono112-C04-Glyphosate.pdf) (2017), landing page [publications.iarc.who.int/549](https://publications.iarc.who.int/549) | §1.2.1(a) Manufacturing processes (p. 2 of the chapter: the two dominant commercial families and the three IDA sub-routes) and §1.2.1(b) Production volume (p. 3: 91 producers in 20 countries, 53 in China; about 600/650/720 kt in 2008/2011/2012; China more than 40 % of supply) | © WHO/IARC: cited, nothing reproduced. Its own volume citations are market-research reports and are **not** used |
| 4 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), from [Access CDR data](https://www.epa.gov/chemical-data-reporting/access-cdr-data) | the nationally aggregated production volume table and the manufacture-import and industrial processing tables for PMIDA (5994-61-6), disodium iminodiacetate (928-72-3), iminodiacetic acid (142-73-4), dimethyl phosphite (868-85-9), phosphorous acid (10294-56-1), diethanolamine (111-42-2) and glycine (56-40-6), and the absence of 1071-83-6; the data dictionary's statement that volumes are in pounds | work of the US government, public domain |
| 5 | (a) US EPA, [Overview of CDR reporting](https://www.epa.gov/chemical-data-reporting/overview-cdr-reporting), "What chemicals are not required to be reported?"; (b) [15 U.S.C. §2602(2)(B)(ii)](https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap53-subchapI-sec2602.htm) | the pesticide exclusion and the proviso that TSCA-use portions stay reportable | as 4 |
| 6 | (a) US Geological Survey, [county-level pesticide use estimates](https://water.usgs.gov/nawqa/pnsp/usage/maps/county-level/), file `PesticideUseEstimates/EPest.county.estimates.2012.txt`, method N. T. Baker and W. W. Stone, [Data Series 907](https://doi.org/10.3133/ds907); (b) C. M. Wieben (2021), [preliminary estimates for 2019](https://doi.org/10.5066/P9EDTHQL) | all county rows for the compounds in the selection table, 2012, summed by us (389 compounds in the file); the 2019 release (file `EPest_county_estimates_2019.txt`, 107 742 rows, 69 compounds) summed by us for glyphosate and the other herbicides named. The national figures are **our sums of published county values**, not USGS-printed figures | as 4 |
| 7 | D. Atwood and C. Paisley-Jones, [Pesticides Industry Sales and Usage: 2008-2012 Market Estimates](https://www.epa.gov/sites/default/files/2017-01/documents/pesticides-industry-sales-usage-2016_0.pdf), US EPA Office of Pesticide Programs, 2017 | Table 3.4 (p. 14: the 2012 agricultural ranking and ranges, from proprietary market research, in millions of pounds) and the narrative on p. 13; Table 3.1 (p. 10) for the world and US totals | as 4. The table's underlying data is proprietary; only the published ranges are cited |
| 8 | [US 4,775,498](https://patents.google.com/patent/US4775498A/en), Process for preparing N,N-diacetic acid aminomethylenephosphonic acid, M. J. Gentilcore, Monsanto, granted 4 Oct 1988 | the reaction sequence (PCl3 hydrolysis, Na2IDA acidification, phosphonomethylation), col. 1 l. 60 - col. 2 l. 2 and col. 2 l. 62 - col. 3 l. 20; reflux at 110-120 °C for the acidification (col. 3 ll. 5-7) and 108-120 °C for the phosphonomethylation (col. 3 ll. 44-46); the preferred ratios of 1.1 mol PCl3 and 1.2 mol CH2O per mol IDA, with 0.8 to 1.4 allowed (col. 3 ll. 45-52), the 38-44 wt% Na2IDA hydrolysate (col. 3 ll. 20-26) and the 5 wt% HCl floor against N-methyl-IDA, range 0 to 20 % (col. 3 l. 66 - col. 4 l. 20); hydrochloric acid preferred with PCl3 converted in situ, sulfuric where phosphorous acid is bought (col. 2 ll. 48-56); Example 1 (col. 5 ll. 5-30: 184.0 g of hydrolysate at 37.96 % Na2IDA and 4.37 % NaOH, 64 g PCl3 at 110-112 °C, calculated contents 66.9 g IDA.HCl / 57.93 g NaCl / 6.86 g HCl / 84.55 g H2O / 38.17 g H3PO3, 32.0 g of 44 % formalin at 108-110 °C over 1 h with a 90 min hold, 78.21 g of dry solids at 99.75 % assay, 87.9 % isolated) and Example 2 (col. 5 l. 31 - col. 6 l. 14: 73.13 g PCl3, 3.5 g of HCl scrubbed, 97.88 g at 98.4 % assay, 89.6 % isolated); the background's description of IDA recovery by sulfuric or hydrochloric acid (col. 1 ll. 35-40) and of the IDAN hydrolysate at about 2.5 NaOH per IDAN under vacuum (col. 4 ll. 60-68) | US patent, public domain in the US; facts cited, no text reproduced |
| 9 | [US 6,603,039 B1](https://patents.google.com/patent/US6603039B1/en), Deeply reduced oxidation catalyst and its use for catalyzing liquid phase oxidation reactions, Ebner et al., Monsanto Technology, granted 5 Aug 2003 | Example 5's standard PMIDA oxidation (col. 25 ll. 20-24: 200 mL reactor, 11.48 g PMIDA, 0.5 % catalyst dry basis, 140 g reaction mass, 90 °C, 50 psig, 900 rpm, oxygen 100 mL/min) and Table 2 (cols. 25-26) for the as-received and the 640 °C hydrogen-reduced 5 % Pt/C: glyphosate 5.58 and 5.54 %, residual PMIDA 0.4619 and 0.4430 %, formic acid 46.99 and 35.87, formaldehyde 32.96 and 14.60, NMG 3.58 and 1.32 mg per g of product, AMPA 172.5 and 182.0 ppm, platinum in solution 32.26 and 10.50 µg/g, end point 64.67 and 44.17 min, the end point being defined in the Table 1 footnote (col. 24) as at least 98 % of the PMIDA consumed; the background's statement of the formic acid and AMPA by-products (col. 1 ll. 45-51), of the carbon and noble-metal roles and of NMG from formaldehyde and glyphosate (col. 2 ll. 1-30), that carbon-only processes tend to produce greater concentrations of formaldehyde (col. 2 ll. 3-8), and the commercial carbon-only context (col. 20 ll. 1-10) | as 8 |
| 10 | [US 5,023,369](https://patents.google.com/patent/US5023369A/en), Process for producing N-phosphonomethylglycine, D. L. Fields Jr., Monsanto, granted 11 Jun 1991 | the patent's own definitions of conversion and selectivity, selectivity being on the PMIDA converted (col. 5 ll. 18-25); Example 1 (col. 5 ll. 26-53: 20 g PMIDA in 25 mL water, 7.1 g of 47 % hydrogen peroxide, 0.05 g sodium tungstate, 65 °C to the N-oxide in about 58 min, cooled to 55 °C, then vanadyl sulfate, exotherm to 65 °C; conversion 96.7 %, selectivity 91.4 %) and Example 2 (col. 5 l. 54 - col. 6 l. 14: tungsten plus molybdenum, conversion 91.8 %, selectivity 96.3 %). Both examples therefore give a yield of 88.4 % on the PMIDA charged (*our product of the two*) | as 8 |
| 11 | (a) [US 3,950,402](https://patents.google.com/patent/US3950402A/en), J. E. Franz, Monsanto, granted 13 Apr 1976; (b) [US 3,969,398](https://patents.google.com/patent/US3969398A/en), A. Hershman, Monsanto, granted 13 Jul 1976; (c) [US 4,696,772](https://patents.google.com/patent/US4696772A/en), S. K. Chou, Monsanto, granted 29 Sep 1987 | (a) claim 1's noble-metal list, platinum to osmium (col. 7 ll. 13-22); (b) the activated-carbon-only oxidation, Example 2's catalyst-reuse series (col. 6 l. 56 - col. 7 l. 2: 0.5 g of carbon with make-up, 4.0 to 5.0 g of PMIDA in about 100 g of water, 2.0 h at 3.1 kg/cm2, 86-99 °C) and Table II (cols. 7-8: glyphosate yields of 83.59 to 100.00 % over experiments 7 to 23, 93.11 / 94.24 / 93.21 / 93.11 % on fresh catalyst); (c) Example 4 (col. 8 ll. 49-65: 3.55 g of Norit W-20 pyrolysed at 930 °C in ammonia and steam, 54 % weight loss, then 7.3 g of PMIDA with 1.2 g of that catalyst in 92 mL of water oxidised at 70 °C and 3.44 x 10^5 N/m2, 11.4 times faster than the untreated catalyst). **(a) and (b) had been read only through a summarising reader for the first version of this brief; both have now been read as the printed facsimile**, and (b)'s yield table is quoted from the printed page | as 8 |
| 12 | (a) [US 5,292,936](https://patents.google.com/patent/US5292936A/en), Process to prepare amino carboxylic acid salts, T. S. Franczyk, Monsanto, granted 8 Mar 1994; (b) [US 6,376,708 B1](https://patents.google.com/patent/US6376708B1/en), Process and catalyst for dehydrogenating primary alcohols, Morgenstern et al., Monsanto Technology, granted 23 Apr 2002 | (a) Example 1 (col. 4 ll. 1-21: 300 mL nickel autoclave, 62.5 g / 0.59 mol DEA, 60 mL water, 50 g / 1.25 mol NaOH as 50 % solution, 12.4 g Raney copper, 160 °C, 9.5 kg/cm2, hydrogen evolution as the end point, "in all cases the yield of iminodiacetic acid was about 95 %", Table 1's first cycle at 4.0 h) and the chromium- and molybdenum-promoted cycles of Examples 2, 3 and 6 (col. 4 l. 34 - col. 6 l. 45); (b) Example 2 (col. 20 ll. 39-67: the copper-on-nickel-sponge catalyst of Example 1, 150 °C, 135 psig, run until H2 evolution fell to 5 sccm) and Table 2 (col. 21: disodium iminodiacetic acid yields 77.1 % and 88.3 % over two 4.4 h cycles, with sodium glycinate at 4.3 % and 4.2 %), and the background's citation of Goto et al., US 4,782,183, reporting selectivities of at least 94.8 % (col. 2 ll. 2-8) | as 8 |
| 13 | [US 3,988,360](https://patents.google.com/patent/US3988360A/en), Process for preparing iminodiacetonitrile, Gaudette et al., W. R. Grace, granted 26 Oct 1976 | Example 1 (col. 6 l. 60 - col. 7 l. 20: hexamine-formaldehyde solution at 14.2 % HMTA with HMTA:HCHO of 1:1.95 and HMTA:HCN of 1:7.78 pumped into a continuous tubular reactor of ten jacketed and three unjacketed sections, 140 °C, 200-250 psig) and Table I (col. 8: residence times 0.2 to 4.0 min, HCN consumed 94 to 99 %, hydrolysed product 63 to 90 % IDA with 33 to 7 % glycine and 3 % NTA, yield of IDA on HCN charged 49 to 91 %, pH 6.9 by footnote 1); the background's citation of the earlier about-65 % ammonia route (col. 1 ll. 28-33) and the alkaline hydrolysis of IDAN to the alkali iminodiacetate, with the ammonia recovered (col. 5 ll. 20-31 and ll. 58-62) | as 8 |
| 14 | [US 9,394,173 B2](https://patents.google.com/patent/US9394173B2/en), Recovery of phosphorus values and salt impurities from aqueous waste streams, Monsanto Technology, granted 19 Jul 2016 | col. 2 l. 8-33 (the alkyl-phosphite process, the HCl addition giving glyphosate and methyl chloride, methyl chloride recovery for organosilanes, the named liquor components and the triethylamine recovery); col. 3 l. 57-61 and col. 6 l. 55-58 (the mother liquor holding 5 to 10 % of the glyphosate produced); col. 4 (the 0.3-1 wt% glyphosine of the glycine route); col. 6 l. 34-45 (the PMIDA-route mother liquor at up to about 2 wt% glyphosate and up to about 10 wt% sodium chloride, and the glycine route's equivalent). **Not re-read in this verification pass and therefore marked unverified**: the patent-facsimile store answered 403 for this number, the USPTO print service 429 twice, and the patent database that had served the first reading returns an automated-query block to our crawler, which we do not work around (see the fetching rules). Nothing in the mass balance rests on it; the claims it carries are descriptive | as 8 |
| 15 | [US 4,486,359](https://patents.google.com/patent/US4486359A/en), Process for the preparation of N-phosphonomethyl-glycine, Alkaloida Vegyészeti Gyár, granted 4 Dec 1984 | claim 1's ratios; Example 4 (col. 4 l. 53 - col. 5 l. 18: 35 g / 0.875 mol NaOH in 1000 mL anhydrous methanol, 33.0 g / 1.10 mol paraformaldehyde, 82.5 g / 1.1 mol glycine, 110 g / 1.00 mol dimethyl phosphite at 60 °C, 60 min reflux, 20 g of glycine recovered, 330 mL / 4 mol concentrated HCl, 113-115 °C for 2 h, 97.6 g of product at 98.2 % purity, yield 56.7 % on dimethyl phosphite and 68.1 % on glycine); Example 8 (col. 6 ll. 9-40: 19.5 kg KOH, 500 L of methanol, 17.3 kg paraformaldehyde, 43.3 kg / 0.58 kmol glycine, 42.3 kg dimethyl phosphite, 19 kg / 0.25 kmol of glycine recovered, hydrolysis with 154 kg of concentrated hydrochloric acid for 2.5 h at 110-120 °C, 43 kg of product of 97.5 % purity) | as 8 |
| 16 | [US 2,692,890](https://patents.google.com/patent/US2692890A/en), Process for producing dialkyl phosphites, Gann and Heider, Monsanto Chemical, granted 26 Oct 1954 | Example 5 (col. 4 ll. 38-53: 148.2 g / 1.7 mol n-hexane and 141.4 g / 1.0 mol PCl3, 98.8 g / 3.1 mol methanol added at gentle reflux, about half an hour of reflux, hexane distilled off and the product distilled at 15-25 mm Hg, 70.2 % yield on phosphorus trichloride and 46.8 % on methanol) and the background's note that the hydrogen chloride and alkyl chloride are stripped | as 8 |
| 17 | [40 CFR part 455](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-455/subpart-A/section-455.20), Pesticide Chemicals, §455.20(a) | the organic pesticide active ingredient subcategory's applicability and the proviso naming glyphosate among the products to which the BOD5 and TSS limitations apply but not the COD limitation | as 4 |
| 18 | ATSDR, [Toxicological Profile for Glyphosate](https://www.atsdr.cdc.gov/toxprofiles/tp214-c5.pdf) (2020), chapter 5 | §5.2: technical-grade purity in the US stated as at least 80 % and usually over 90 %, the registrant counts, and the absence of US import and export data. No synthesis chemistry; glyphosate is not a TRI-listed chemical | as 4 |
| 19 | WHO/IPCS, [Environmental Health Criteria 159, Glyphosate](https://www.inchem.org/documents/ehc/ehc/ehc159.htm) (1994), §3.1.1 | the historical chloromethylphosphonic acid route and the statement that no world production data were available. Read through a summarising reader | WHO/IPCS, free to read; facts restated |
| 20 | [CIAAW, abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | H, C, N, O, Na, P, S and Cl, used for every molar mass summed on this page | values used, the sums are our own |
| 21 | C. M. Benbrook (2016), [Trends in glyphosate herbicide use in the United States and globally](https://doi.org/10.1186/s12302-016-0070-0), *Environmental Sciences Europe* 28:3 | Table 4's world use series (about 826 kt in 2014) and Table 1's US total, used only as a cross-check on IARC's order of magnitude. Its own 2011-2014 global series rests on industry production data | CC BY 4.0; the figures are cited, no text or table reproduced |
| — | The Pesticide Properties Database of the University of Hertfordshire was **not used**: its terms of use reserve copying and redistribution to licence holders, which is incompatible with publishing this library (see the same note in [#1546](1546-mancozeb.md)) | — | reproduction prohibited |
| — | Ullmann's *Crop Protection*, *Fungicides*, *Insect Control* and *Nematicides*, indexed through issue #1190 only | not read for this brief; no number taken from any of them | licensed encyclopedia, pointer only |

Documents sought and not obtained: EPA's 1993 Reregistration Eligibility Decision for glyphosate is
a scanned image without a text layer, so nothing is claimed about its contents; the EFSA 2023 peer
review and the EU renewal report were not retrieved, and the renewal report states that it rests
partly on confidential information; FAO holds the manufacturing process and the batch analyses
behind the specification as commercially confidential [1, 2], and so does the one named site's
production volume [4]. Patent examples report what an applicant claims, usually at laboratory
scale, and are not a licence to operate. Issue review and acceptance remain pending, calculation
maturity is not assessed, and nothing here authorises plant design or 3D work.
