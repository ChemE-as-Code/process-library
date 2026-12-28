# High-fructose syrup from glucose syrup

**Unreviewed discovery brief for [#730](https://github.com/ChemE-as-Code/process-library/issues/730)**
under #306 and #174. No process ID is reserved. Calculation maturity and review are
*not assessed*. Numbers in square brackets refer to the source register.

## Decision

| Item | Proposal |
| --- | --- |
| Feed | High-dextrose glucose syrup from starch: 95 % glucose and 5 % oligosaccharides on dry solids (d.s.), DE about 97, 50 wt% d.s. (**ASSUMED** strength). It enters at the gate |
| Route | Isomerisation to 42 % fructose over immobilised glucose isomerase, chromatography to 90 % fructose, blending to 55 % |
| Reference product | HFCS-55: 55 % fructose on d.s., 77 wt% d.s. |
| Second product case | HFCS-42: the same plant without chromatography, 71 wt% d.s. |
| Crystalline fructose | **Out.** A separate later boundary, screened [below](#crystalline-fructose-a-separate-boundary) |
| Accounting basis | 1 t of product dry solids; product water is its own line |
| Capacity, site, hours, utilities | **OPEN** |

Starch hydrolysis stays upstream, with native starch (#725) and glucose syrup (#729).
It is not modelled here. The DE is calculated from the reducing ends of the sugars in the
liquor of [1, col. 1 l. 66 to col. 2 l. 1], with the higher saccharides **ASSUMED** to be
tetramers.

The feed is a refinery liquor, not a merchant glucose syrup. EU law sets at least 70 wt%
dry matter for that name [2, Annex A.7], and library processes that buy glucose syrup
take it at 50–85 wt%. #702 sorbitol uses the same 50 wt% as this brief.

## Product boundaries

Fructose is given on dry solids.

| Boundary | Fructose | Dry solids | Colour and ash |
| --- | --- | --- | --- |
| Feed liquor | 0 % | 50 wt%, **ASSUMED** | Conductivity 5–10 micromho for isomerisation feed, cell basis not stated [1, col. 2 l. 17]; colour on a current scale **OPEN** |
| HFCS-42 | 42 %, with 52 % glucose and about 6 % oligosaccharides [1, col. 3 l. 56] | 71 wt% [1, col. 3 l. 16] | **OPEN** |
| Enriched extract, internal | About 90 % [1, col. 4 l. 24] | 25.7 wt%, calculated | Not a product |
| HFCS-55 | 55 %, with 41 % glucose and 4 % higher saccharides [1, col. 1 l. 40] | About 77 wt% [1, col. 1 l. 42] | **OPEN** |
| Crystalline fructose, out of scope | At least 98 %, glucose at most 0.5 % [2, Annex A.11] | Loss on drying at most 0.5 % | Conductivity ash at most 0.1 % [2]; colour **OPEN** |

In the United States the syrup is defined as approximately 42 or 55 % fructose, and its
purity limits are those of the Food Chemicals Codex [3]. That monograph was not read. EU
labels use "glucose-fructose syrup" above 5 % fructose, or "fructose-glucose syrup" when
fructose is the larger part [2, Art. 2].

## Process steps

1. **Conditioning.** Add magnesium, which activates the enzyme and counters calcium, a strong
   inhibitor [1, col. 2]. Set the pH and preheat. Doses are **OPEN**.
2. **Isomerisation.** Parallel packed beds at 55–65 °C, 40–50 wt% d.s. and pH 7.5–8.2
   [1, col. 2 l. 26–32]. Flow through each bed is cut as its enzyme decays, to hold 42 %.
3. **First polish.** Carbon and ion exchange remove colour and the added salts [1, col. 3].
4. **Split.** Part of the isomerate goes to the blend. The rest is evaporated to 60 wt% d.s.
5. **Chromatography.** Simulated moving bed, calcium-form cation resin, water as eluent.
   Fructose leaves in the extract. The glucose-rich raffinate returns to step 2
   [1, col. 4 l. 42–44].
6. **Blend, second polish, evaporation** to 77 wt% d.s. and warm storage.

A CC BY study of 13 US wet mills confirms that some plants make a 90 % stream and dilute it
with HFCS-42, and that other configurations are in use [4, PDF p. 11].

## Isomerisation equilibrium

Glucose ⇌ fructose, both C₆H₁₂O₆, 180.156 g/mol: no mass change and no water.

The NIST evaluation [5] lists Δ*G*° = 0.349 ± 0.05 kJ/mol and Δ*H*° = 2.78 ± 0.20 kJ/mol at
298.15 K, and uses Δ*C*p = 76 J/(mol K). Calculated from these:

| Temperature | *K* | Fructose share of glucose + fructose | Fructose on d.s., 5 % oligosaccharides |
| --- | ---: | ---: | ---: |
| 25 °C | 0.87 | 46.5 % | 44.2 % |
| 55 °C | 1.00 | 50.1 % | 47.6 % |
| 60 °C | 1.03 | 50.8 % | 48.2 % |
| 65 °C | 1.06 | 51.5 % | 49.0 % |

A patent gives an independent *K* of about 1.0 at 60 °C and 47–48 % fructose, and explains why
plants stop near 42 %: the last part of the approach is too slow [1, col. 2 l. 33–40].
So **55 % cannot be reached by isomerisation alone**. The reaction absorbs about 17 MJ per tonne
of product, which is negligible beside evaporation.

## Dry-solids balance, HFCS-55

Calculated for this brief. Sourced inputs are 42, 90 and 55 % fructose, 5 % oligosaccharides in the feed,
and 60 wt% chromatography feed [1]. **ASSUMED** inputs:

- The raffinate holds 5 % fructose. A bench run on a 60 wt% isomerate gave 98.5 % pure glucose
  and 96.3 % pure fructose [6, col. 7 l. 34 to col. 8 l. 12], so 5 % is a looser cut.
- The extract holds 2 % oligosaccharides.
- 1 % of the blended solids is lost in polishing. There is no other loss or purge.

| Stream, kg d.s. per t product d.s. | Total | Fructose | Glucose | Oligosaccharides |
| --- | ---: | ---: | ---: | ---: |
| Fresh feed | 1,010.1 | 0.0 | 959.6 | 50.5 |
| Raffinate recycle | 354.9 | 17.7 | 304.2 | 33.0 |
| **Isomeriser inlet** | **1,365.0** | **17.7** | **1,263.8** | **83.5** |
| **Isomeriser outlet** | **1,365.0** | **573.3** | **708.2** | **83.5** |
| – to chromatography | 628.5 | 264.0 | 326.1 | 38.4 |
| – to blend | 736.5 | 309.3 | 382.1 | 45.0 |
| Extract to blend | 273.6 | 246.2 | 21.9 | 5.5 |
| Loss in polishing | 10.1 | 5.6 | 4.0 | 0.5 |
| **HFCS-55** | **1,000.0** | **550.0** | **400.0** | **50.0** |

| Closure | In | Out | Residual |
| --- | ---: | ---: | ---: |
| Whole plant, d.s. | 1,010.1 | 1,000.0 + 10.1 | 0.0 |
| Chromatography, d.s. | 628.5 | 273.6 + 354.9 | 0.0 |
| Chromatography, fructose | 264.0 | 246.2 + 17.7 | 0.0 (rounding 0.1) |
| Isomeriser, d.s. | 1,365.0 | 628.5 + 736.5 | 0.0 |

These residuals show only that the arithmetic closes. They do not validate the assumptions.

- **Recycle.** The raffinate is 0.35 t/t, 26 % of the isomeriser inlet. Glucose conversion is
  44 % per pass. The chromatography recovers 93 % of its fructose.
- **Oligosaccharides build up.** The enzyme does not convert them, so without a purge they leave only
  in the product [1, col. 14 l. 23–30]. The balance gives 6.1 % in the isomerate, close to the 6 % in [1].
  The product gets 5 %, above the typical 4 %. A cleaner feed or a purge to
  saccharification is needed; its size is **OPEN**.
- **HFCS-42 case.** With the same 1 % loss it needs 1,010.1 kg feed solids, 1,000.0 kg out and
  10.1 kg lost, residual 0.0. There is no recycle.

## Water and evaporation: the dominant energy item

LBNL's industry guide says that syrup evaporation takes much of the energy in a syrup-producing
wet mill [7, p. 11]. The eluent is the reason it is large here.

| Water, kg per t product d.s. | HFCS-55 | HFCS-42 |
| --- | ---: | ---: |
| In with feed, 50 wt% d.s. | 1,010.1 | 1,010.1 |
| In as eluent | 1,402.1 | 0.0 |
| **Evaporated** | **2,094.6** | **591.5** |
| – isomerate, 40 to 60 wt% | 519.6 | – |
| – final syrup | 1,575.0 | 591.5 |
| In product | 298.7 | 408.5 |
| Lost with solids | 18.9 | 10.1 |
| **Residual** | **0.0** | **0.0** |

The eluent uses the ratio of 1.7 to feed from [1, col. 14 l. 13]. The patent does not state the basis;
it is read here as volume, with a feed density of 1.27 kg/L (**ASSUMED**). Extract and raffinate are
**ASSUMED** equally dilute. The mixed isomeriser feed then comes to 40 wt% d.s., the lower end of the
sourced window. Resin rinses and regeneration water are not counted.

| Change from the base case | Water evaporated, kg/t |
| --- | ---: |
| Base | 2,095 |
| Feed at 70 wt% / 30 wt% d.s. | 1,520 / 3,434 |
| Eluent ratio 2.0, the crystalline-grade setting [1] | 2,340 |
| Eluent ratio 0.9, from an invert-sugar example [8, col. 9, Table 5] | 1,440 |
| Eluent ratio 1.7 read as mass, not volume | 2,470 |
| Raffinate fructose 2 % / 10 % | 2,035 / 2,218 |
| Loss 0 % / 3 % | 2,089 / 2,105 |

**Feed strength and eluent ratio matter far more than yield.** The feed strength mainly moves duty across
the boundary to #729, so both briefs must use the same figure.

Steam depends on the evaporator. With the typical economies in [7, Table 11]:

| Evaporator | kg water per kg steam [7] | Steam, t per t product d.s. | Heat at 2.36 MJ/kg, GJ |
| --- | ---: | ---: | ---: |
| Single effect | 0.95 | 2.20 | 5.2 |
| Triple effect | 2.5 | 0.84 | 2.0 |
| Five effects | 4.2 | 0.50 | 1.2 |

This is a range, not a design. 2.36 MJ/kg is the latent heat of water at 60 °C, as in #702. To be sourced before
a design value is set:

- Eluent ratio with its basis, and extract and raffinate strengths from an operating separator.
- Number of effects or vapour recompression, and the temperature limit set by colour formation.
- Boiling-point rise and viscosity at 60–77 wt% d.s.
- Metered steam and power for the refinery section. The study in [4] collected refining data but
  its article text gives no steam figure per tonne for isomerisation or enrichment. Its supplement was not read.

## Enzyme life

All three figures are patent claims from around 1980. They set an order of magnitude, not a design basis.

| Evidence | Value | Source |
| --- | --- | --- |
| Half-life, purified feed | 70–80 days | [9, col. 2 l. 1–2] |
| Half-life, commercial feed | 25–40 days | [9, col. 2 l. 3–4] |
| Bed life at pH 7.0–7.5, below 61 °C | Over 3,000 h, mostly over 4,000 h | [10, col. 9] |
| Productivity | Over 3,500 kg of 42 % syrup per kg enzyme | [10, abstract] |

At that productivity the 1,365 kg isomeriser flow needs at most 0.39 kg enzyme per tonne of product.
Current carrier life, enzyme price and disposal route are **OPEN**. Feed purity sets the life, so #729
should state calcium, conductivity and protein as well as DE. US rules list the permitted source organisms
[3, § 184.1372].

## Crystalline fructose: a separate boundary

The tail would start from an extract with at least 95 % fructose, not the 90 % used for blending
[1, col. 13 l. 37–39]. It adds evaporation to about 89 wt% d.s. [1, col. 20 l. 23–24], slow cooling with seed, centrifuging and drying.

One pilot batch gave a 46 % crystal yield on fructose, from syrup with 95.82 % fructose at
89.60 wt% d.s., in about 40 hours [1, col. 24 to col. 25 l. 16]. Rounded to 95 % and 89 wt%, with wash losses ignored:

| Per t of crystals | kg d.s. |
| --- | ---: |
| Crystalliser feed | 2,288 |
| Mother liquor, 91.1 % fructose, 82 wt% d.s. | 1,288 |
| HFCS-42 needed to blend the liquor down to 55 % | 3,579 |
| **HFCS-55 made alongside** | **4,868** |

The mother liquor matches the 90–92 % fructose and roughly 83 wt% d.s. that [1, col. 14 l. 61–63] reports, which supports
the balance. **One tonne of crystals brings almost five tonnes of HFCS-55.** The
crystalline case is therefore a co-product plant with an allocation problem, not a drier grade of the same product. That is why it is left out.
Sucrose inversion is a different feed (#1160) and inulin another (#1049). Both are out.

## Overlap in the library

| Item | Finding |
| --- | --- |
| `coverage.yaml` | No entry covers this product. This brief adds none |
| `chemicals/chemicals.yaml` | `glucose` exists, with "glucose syrup" as a synonym. There is no fructose entry; a process would add `fructose` (CAS 57-48-7) and an oligosaccharide lump |
| `bioethanol-1` | Liquefies and saccharifies corn starch, but in a whole mash that goes straight to fermentation. It makes no refined syrup and cannot supply this feed |
| #725 starch, #729 glucose syrup | Upstream. #729 must supply the feed defined here |
| #702 sorbitol | Same type of feed, carbon and ion-exchange polish, and evaporation |
| #1175 immobilised biocatalysis, #1051 ion-exchange resins | Shared unit operation and resin supply |

**Existing Tier-0 activity.** `high-fructose-corn-syrup-isomerisation` in
`lci/open/chemicals-organics-b3.yaml` describes HFCS-55 per kg d.s. This brief does not change it. A sourced
process would revisit:

| Input today | What to check |
| --- | --- |
| Glucose 1.0 kg | No loss is counted. This brief uses 1.010 kg feed solids, on an **ASSUMED** loss |
| Steam heat 1.4 kWh, **ASSUMED** | Its note counts about 1.3 kg water per kg, for 40 to 77 % solids. Those strengths give 1.20 kg. With the eluent, this brief finds 2.1 kg, or 0.33–1.45 kWh depending on the evaporator. The total may stand, but its stated basis does not |
| Electricity 0.1 kWh, **ASSUMED** | Replace with pump, separator and evaporator loads |
| Not counted | Enzyme, resin, carbon, regeneration acid and alkali, magnesium salt, wastewater |

## Open points

- **Industrial evidence.** Plant data for the separator, utilities and losses. The EU Food, Drink and Milk BREF
  named in the issue could not be downloaded, so it was not used.
- **Specifications.** Colour, ash, pH and storage temperature of both syrups, from the Food Chemicals Codex or a producer.
- **Oligosaccharides.** Their split in the separator, and the purge that brings the product to 4 %.
- **Separator.** Isotherms, resin loading and resin life. Until then, model fixed splits.
- **Reactor.** Rate data for residence time. A steady-state model needs an average flow over staggered beds.
- **Raffinate.** Calcium leaching from the resin into the recycle could harm the enzyme. Not assessed.
- **Hazards: not assessed.** Expected items are hot concentrated syrup, regeneration acid and alkali, enzyme dust and
  microbial growth in dilute warm streams. Sugar dust applies only to the crystalline tail.

## Next deliverable

After review, agree the feed definition with #729. Then draw a block flow diagram of the HFCS-55 case with the
chromatography loop as a switchable section, reproduce the balance above, and add an oligosaccharide
purge. Do not enter utilities until a plant source supports them.

## Source register

Read for this brief, in the parts named. Column and line numbers are approximate to within two lines.

1. [US 5,350,456](https://patents.google.com/patent/US5350456A/en), A. E. Staley (1994), integrated crystalline fructose and
   high-fructose syrup. Cols. 1–4, 11–20 and 23–26. Expired patent.
2. [Council Directive 2001/111/EC](https://www.legislation.gov.uk/eudr/2001/111/annex), sugars for human consumption, Art. 2 and
   Annex Part A, read in the legislation.gov.uk copy. EU legislation; check later amendments.
3. [21 CFR 184.1866](https://www.ecfr.gov/current/title-21/section-184.1866), high fructose corn syrup, and
   [21 CFR 184.1372](https://www.ecfr.gov/current/title-21/section-184.1372), insoluble glucose isomerase. US federal regulations.
4. Taylor et al. (2023), life cycle assessment of US corn wet milling, *Front. Energy Res.*,
   [doi:10.3389/fenrg.2023.1023561](https://doi.org/10.3389/fenrg.2023.1023561), CC BY. Process, data and energy sections.
   Industry data from 13 plants, published without plant-level figures.
5. Goldberg and Tewari (1989), thermodynamics of carbohydrates and their monophosphates, *J. Phys. Chem. Ref. Data* 18,
   [NIST reprint](https://srd.nist.gov/jpcrdreprint/1.555831.pdf). Glucose–fructose entries of the reaction catalogue. Facts only.
6. [US 4,182,633](https://patents.google.com/patent/US4182633A/en) (1980), operation of a simulated moving bed.
   Example, cols. 7–8. Bench scale. Expired patent.
7. Galitsky, Worrell and Ruth (2003), energy efficiency in corn wet milling, LBNL-52307,
   [OSTI 816536](https://www.osti.gov/servlets/purl/816536). Pp. 10–11 and 49 (Table 11). US government-funded report; the
   evaporator economies are quoted there from Blanchard (1992).
8. [US 4,412,866](https://patents.google.com/patent/US4412866A/en) (1983), simulated moving bed separation. Table 5. Expired patent.
9. [US 4,382,121](https://patents.google.com/patent/US4382121A/en), Rohrbach and Maliarik (1983), glucose feed pretreatment.
   Cols. 1–2. Expired patent.
10. [US 4,310,628](https://patents.google.com/patent/US4310628A/en), Leiser (1982), fructose production. Abstract and col. 9. Expired patent.

Pointers only, not consulted, no numbers used: the Ullmann's chapters on
[starch](https://doi.org/10.1002/14356007.a25_001.pub4), [fructose](https://doi.org/10.1002/14356007.a12_047.pub2) and
[immobilised biocatalysts](https://doi.org/10.1002/14356007.a14_001.pub2), known here through the scope notes on #730.

Molar masses are the library's own (IUPAC 2021). No table, figure or passage from a source is reproduced.
