---
stage: design-brief/v1
issue: 1203
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: industrial formulation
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
# Paint removal (benzyl alcohol / formic acid stripper for aluminium)

[Issue #1203](https://github.com/ChemE-as-Code/process-library/issues/1203) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

Numbers in parentheses point to the [source register](#source-register). A figure is either cited,
*calculated* from cited figures, **ASSUMED** (our choice) or **OPEN** (not available to us).

## Answer

- **Gate:** making a paint remover. The stripping service that uses it is outside the boundary.
- **Product:** a thickened, chlorine-free stripper that clings to vertical surfaces. It is specified against
  **white polyurethane and grey epoxy paint on aluminium**.
- **Recipe:** 35 wt% benzyl alcohol, 11 wt% formic acid, 47.5 wt% water and 6.5 wt% additives, from one US patent (1).
- **Route:** batch blending. The acid and alcohol partly react in the tank to benzyl formate: about 125 kg per
  tonne at equilibrium (1).
- **Main result:** 1 t of product takes 354 kg of benzyl alcohol and 111 kg of formic acid (*calculated*, with an
  **ASSUMED** 1% loss).
- **Main gap in the library:** the wastes of the use phase have no fitting treatment process. The sludge needs a
  hazardous-waste incinerator. The rinse water is far too strong for `utility-wwtp`.
- **Deployment:** a formic acid stripper of this type was on sale in the 1990s (2), and benzyl alcohol
  strippers are reported as the main type for aircraft (13). **No plant that makes it was identified**, so
  the issue's "unverified" line stands.
- **Recommendation:** keep **P3** and do not open a process folder yet.

## Product or service

| | Making a remover | Stripping service |
| --- | --- | --- |
| Decision | **Selected** | **Outside**; described only to size the wastes |
| Output | 1 t of stripper | 1 m² of stripped surface |
| Open data | A complete recipe with strip times (1) | No open figure for stripper use or rinse water per m² that we could read |
| Fit with the library | Two main feeds are already library products | Would need a stated part, paint thickness and dwell time |
| Overlap | None | Blasting with plastic media, lasers and similar methods compete with it (3) and use no remover |

A service process would buy this product as a feed, so the two gates can be joined later without double counting.

## Which remover

| Type | Decision |
| --- | --- |
| **Benzyl alcohol with formic acid** | **Selected.** Full recipe, tested on aluminium (1) |
| Benzyl alcohol with amine or ammonia | Variant. The US Navy found it the better general choice for its aircraft, but it needed about 24 h and three coats in the laboratory (3) |
| Benzyl alcohol with hydrogen peroxide | Variant, near neutral. One patent claims 10–60% benzyl alcohol with 8–20% peroxide (2). The Navy report names corrosion as an obstacle (3) |
| Methylene chloride | Rejected as reference: restricted in the EU and the US, see [below](#methylene-chloride-rules) |

**Limit of use.** In the Navy tests, acid-activated remover corroded magnesium and embrittled high-strength steel (3).
The product is therefore specified for aluminium only. Suitability for any real part is **not assessed**.

### Product specification

| Property | Value | Basis |
| --- | --- | --- |
| Paint | White polyurethane; grey epoxy | (1, col. 3) |
| Substrate | Aluminium-clad test panels | (1, col. 3) |
| Time to strip | 135 min polyurethane, 109 min epoxy | (1, col. 3, Table I). Laboratory test |
| Paint thickness in that test | **OPEN** | Not given in the patent |
| Viscosity, density, pH, shelf life | **OPEN** | Not given in the patent |

## Methylene chloride rules

These are the reasons for choosing a chlorine-free product. They are facts from the legal texts, not legal advice.

| Place | Rule | Instrument |
| --- | --- | --- |
| EU | Paint strippers with 0.1 wt% or more may not be placed on the market for the public or professionals after 6 December 2011, nor used by professionals after 6 June 2012. Member States may exempt specially trained professionals | REACH Annex XVII, entry 59, paragraphs 1–2 (4) |
| EU | Use inside an industrial installation stays allowed under set conditions, such as ventilation and covered tanks | Same entry, paragraph 4 (4) |
| US | Making, processing or distributing it for consumer paint removal is prohibited after 22 November 2019 | 40 CFR 751.105 (5) |
| US | Most other industrial and commercial use is prohibited after 28 April 2026. Refinishing wooden pieces of artistic, cultural or historic value may continue until 8 May 2029 | 40 CFR 751.107(b)(6) and (8) (5) |
| US | Stripping safety-critical, corrosion-sensitive aircraft and spacecraft parts stays allowed under a workplace protection programme | 40 CFR 751.109(a)(8) (5) |
| US | Aircraft depainting sites under the aerospace rule may emit no organic hazardous air pollutants from chemical strippers, with exceptions such as limited spot stripping | 40 CFR 63.746(b) (6) |

Later amendments were not searched for. Check the current text before relying on a date.

## Functional unit and boundary

**1,000 kg of stripper, net, filled in containers at the plant gate.**

```text
benzyl alcohol, formic acid
        |
        v
 [1: premix, ester forms] <--- glycol, thickener, corrosion inhibitor
        |
        v
 [2: dilute and thicken] <--- water, dispersant, rinse water of the last batch
        |
        v
 [3: filter and fill] ---> waste product ---> hazardous-waste incineration
        |
        v
   stripper, 1,000 kg
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - (gate)
 [use: apply, dwell, scrape, rinse] ---> sludge, paint solids, rinse water
```

| Item | Decision | Library link |
| --- | --- | --- |
| Benzyl alcohol | Purchased | `benzyl-alcohol-1` |
| Formic acid | Purchased at 85 wt% (**ASSUMED**) | `formic-acid-1`, which sells that strength |
| Propylene glycol | Purchased | `propylene-glycol-1` |
| Deionised water | Purchased utility | `demineralised-water-1` |
| Thickener: hydroxypropyl methylcellulose | Purchased | Covered in the [#720 brief](720-methylcellulose-ethers.md); no process folder |
| Corrosion inhibitor: 2-mercaptobenzothiazole | Purchased | An intermediate in the [#1527 brief](1527-rubber-chemicals.md); no process folder |
| Dispersant: sodium polymethacrylate | Purchased | `polyacrylic-acid-1` makes a related polymer, not the same one |
| Containers | Outside; mass and material **OPEN** | None. Acid resistance must be checked |
| Application, dwell, rinsing | Outside | See [waste handling](#waste-handling) |

## Recipe and reaction

C₇H₈O + CH₂O₂ ⇌ C₈H₈O₂ + H₂O (benzyl alcohol + formic acid ⇌ benzyl formate + water)

The patent gives Example 1 both as charged and at equilibrium (1, col. 2). Its parts add up to 100, so they read
directly as wt%.

| Component | Charged, kg/t | At equilibrium, kg/t |
| --- | ---: | ---: |
| Benzyl alcohol | 350 | 250 |
| Formic acid | 110 | 70 |
| Benzyl formate | 0 | 125 |
| Water | 475 | 490 |
| Propylene glycol | 30 | 30 |
| Dispersant | 20 | 20 |
| Thickener | 8 | 8 |
| Corrosion inhibitor | 7 | 7 |
| **Total** | **1,000** | **1,000** |

**Check** (*calculated*). The four changes should all be the same number of moles. They give 0.92 kmol/t of alcohol
used, 0.87 of acid used, 0.92 of ester formed and 0.83 of water formed. The spread fits rounding to half a part.

- **Order of addition matters.** The patent prefers to mix everything except water first and let it reach equilibrium
  (1, col. 1–2). Its water-free Example 3 holds 26.2 parts of ester against 12.5 in Example 1, so adding water shifts
  the mixture back towards acid and alcohol.
- **Water is not only a filler.** Example 3 took nearly twice as long as Example 1 on epoxy (1, col. 3).
- Time to equilibrium, heat of mixing and how long the ester level lasts in storage are **OPEN**.
- The patent does not state the strength of the formic acid in Example 1. We read it as 100%. If it was 90%, as stated for
  Example 3, the product holds 11 kg/t less acid.
- The dispersant is a trade product. Its solids content is **OPEN**.

## Mass balance

| In, kg per t of stripper | Reference | With no loss |
| --- | ---: | ---: |
| Benzyl alcohol | 353.5 | 350.0 |
| Formic acid, 85 wt% solution | 130.7 | 129.4 |
| of which pure acid | 111.1 | 110.0 |
| Deionised water | 460.2 | 455.6 |
| Propylene glycol | 30.3 | 30.0 |
| Dispersant | 20.2 | 20.0 |
| Thickener | 8.1 | 8.0 |
| Corrosion inhibitor | 7.1 | 7.0 |
| **Total in** (without the "of which" row) | **1,010.1** | **1,000.0** |

| Out, kg per t of stripper | Reference | With no loss |
| --- | ---: | ---: |
| **Stripper in containers** | **1,000.0** | **1,000.0** |
| Waste product: filter residue, heels, rejects | 10.1 | 0 |
| **Total out** | **1,010.1** | **1,000.0** |

All values are *calculated*. The 1% loss is **ASSUMED**, and the waste is found by difference, so **the balance closes by
construction**; the residual is zero apart from rounding. The 85% acid brings 19.4 kg of the water per tonne.
Vapour from the tanks is **OPEN** and sits inside the 1%.

**Tank rinsing.** The same product is made every time, and the next batch needs 460 kg of water per tonne. The rinse water can
therefore go into it (**ASSUMED**). Its volume is **OPEN**. For scale, the [paint brief](1135-paints-coatings.md) uses
68 L per tonne of paint.

## Energy

No source gives the energy use of a stripper plant. US audits of other plants that blend and pack
chemicals give a range (7):

| Record | Product, year | Output, lb/a | Electricity, kWh/t | Natural gas, MJ/t |
| --- | --- | ---: | ---: | ---: |
| AM0628 | Petrochemical blending and packaging, 2013 | 150,000,000 | 18 | 523 |
| UD0921 | Cleaning chemicals, 2015 | 99,372,260 | 50 | 377 |
| UD1154 | Metalworking fluids, cleaners, water treatment chemicals, 2027 | 112,000,000 | 101 | 2,045 |

The per-tonne values are *calculated*. **Placeholder: 50 kWh/t, range 18–101.** Using these plants as a
stand-in is **ASSUMED**. The recipe names no heated step, so the need for the gas is **OPEN**.

## Waste handling

### At the plant

| Stream | kg/t | Route |
| --- | ---: | --- |
| Waste product and filter residue | 10.1 | Hazardous-waste incineration (**ASSUMED**) |
| Tank rinse | **OPEN** | Back into the next batch (**ASSUMED**) |

### After use (outside the boundary)

A stripper patent describes the usual practice for aircraft: spray on, wait, rinse with a water jet, settle the paint flakes in
a pit, burn the sludge and distil the liquid (8, col. 1). A US Air Force report describes debris filtered out and
drummed, while the spent stripper went to the site's industrial wastewater plant (9, printed p. 9).

| Waste | EU waste code (10) | Named route | Fit with the library |
| --- | --- | --- | --- |
| Spent remover, unused remover | 08 01 21*, hazardous | Hazardous-waste incineration | **None.** `waste-incineration-1` burns mixed municipal waste and its design notes exclude hazardous waste. `chlorinated-residue-incineration-1` is built for chlorinated residues |
| Paint sludge from stripping | 08 01 17* if it holds solvents or other hazardous substances, otherwise 08 01 18 | Hazardous-waste incineration | **None**, as above. Chromate or other metals from old primers would stay in the ash: **OPEN** |
| Rinse water with paint | 08 01 19* or 08 01 20, on the same test | Settling, then distillation or industrial pretreatment, then a wastewater plant | `utility-wwtp` **only after pretreatment** |

The choice of code for each stream is our reading and needs a waste specialist.

**US.** Stripped paint waste is a listed solvent waste when the stripper held 10% or more by volume of
solvents listed under F001–F005 before use (11). Benzyl alcohol and formic acid are not named in those five lists
(12). The waste can still be hazardous through its own properties or through what is in the paint (11).

### Size of the use-phase wastes

**An illustration, not data.** Per 1 t of stripper, all **ASSUMED** except where cited: 1 kg of stripper per m²; paint 147 µm thick,
the 5.8 mil of a test panel in (2), at 1.4 kg/L; 10 L of rinse water per m²; half the stripper leaves with the
sludge and half with the water; nothing evaporates.

| Quantity | Value (*calculated*) |
| --- | ---: |
| Area stripped | 1,000 m² |
| Dry paint removed | 206 kg |
| Sludge: paint plus half the stripper | 706 kg |
| Rinse water plus half the stripper | 10,500 kg |
| Oxygen demand of the whole stripper | 969 kg O₂ |
| Oxygen demand of the rinse water | 46 g/L |

The oxygen demand counts complete oxidation of benzyl alcohol (8.5 mol O₂ per mol), formic acid (0.5) and glycol (4), as
charged: 880 + 38 + 50 kg O₂. It leaves out the thickener, inhibitor,
dispersant and paint, so it is a low estimate.

| Changed assumption | Rinse water, g O₂/L | Times the `utility-wwtp` influent |
| --- | ---: | ---: |
| Reference | 46 | 121 |
| 5 L/m² of rinse water | 88 | 231 |
| 50 L/m² of rinse water | 9.6 | 25 |
| 95% of the stripper scraped off first | 4.8 | 13 |

`utility-wwtp` is designed for 381 g/m³ of chemical oxygen demand. **Even the mildest case is 13 times stronger**, so a direct
link would be wrong. Scraping before rinsing lowers the load far more than extra water, which only dilutes it.

Burning the same three organics would release 1,154 kg of CO₂ per tonne of stripper (*calculated*). Whether that carbon is fossil
depends on the feeds.

## Overlap check

| Repository item | Relation |
| --- | --- |
| [#1135 paints and coatings](1135-paints-coatings.md) | Makes a waterborne wall paint. This stripper is specified for epoxy and polyurethane, so it does not remove that brief's product by default. Both are blending plants, and a shared batch template is possible |
| [#924 cleansing agents](924-cleansing-agents.md) | A pressed dishwasher tablet. No shared product |
| `benzyl-alcohol-1`, `formic-acid-1`, `propylene-glycol-1` | Feeds |
| `waste-incineration-1`, `chlorinated-residue-incineration-1`, `utility-wwtp` | Not valid direct outlets, see above |

## Hazards

**Not assessed.** Points to resolve before any design:

- handling 85% formic acid, and choice of tank, pump and container materials;
- pressure in closed containers: whether the acid slowly releases gas in storage is **OPEN**;
- heat released during the premix;
- skin, eye and breathing exposure to the acid and benzyl alcohol;
- hydrogen embrittlement of high-strength steel and attack on magnesium in use (3);
- chromate in old primers, which moves into the sludge and rinse water.

## Open points

1. **A named producer** with a site, a permit and a tonnage. This decides the deployment line.
2. **Stripper and rinse water per m²**, measured on a real job. Two public documents that may hold such figures refused
   automated access, so nothing from them is used.
3. **A hazardous-waste incinerator** in the library for solvent-bearing, chlorine-free waste. Other processes would use it too.
4. **Pretreatment of the rinse water**, with a measured oxygen demand.
5. **Product data:** density, viscosity, pH, shelf life and acid strength.
6. **Batch time:** time to equilibrium and thickening time.
7. **Plant loss and energy**, to replace the 1% and the 50 kWh/t.
8. **Freedom to operate** was not checked.

**Next step:** if points 1 and 7 are answered, a small blending process with the recipe above. The waste gap (point 3) is
worth its own issue first.

## Source register

Read on 30 December 2026, in the parts cited. Facts are restated in our own words; no text, table or figure is
copied. For patents, *col.* is the printed column.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [US 5,405,548](https://patents.google.com/patent/US5405548A/en), *Methylbenzyl formate paint strippers*, 11 April 1995. Description and Examples 1–4, col. 1–3. The claims cover the methylbenzyl analogue; the examples use benzyl alcohol | Recipe, equilibrium, strip times | US patent text: typically not under copyright, apart from marked notices |
| 2 | [US 5,721,204](https://patents.google.com/patent/US5721204A/en), *Paint stripping composition*, 1998. Comparative composition G, third test series, claim 1 | A commercial formic acid stripper on sale; paint thickness; peroxide variant | As 1 |
| 3 | J. Kozol and others, *Aircraft Depainting Technology*, NAWCADPAX-98-236-TR, Naval Air Warfare Center, 18 March 1999, [ADA362188](https://archive.org/details/DTIC_ADA362188). Section on non-HAP chemical strippers | Acid and alkaline types in Navy trials, material limits | US government report, approved for public release. Facts only |
| 4 | [Commission Regulation (EU) No 276/2010](https://www.legislation.gov.uk/eur/2010/276/pdfs/eur_20100276_adopted_en.pdf), OJ L 86, 1 April 2010, Annex, entry 59 ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2010/276/oj)). Read in the copy kept by legislation.gov.uk | EU restriction | EU legal text, reuse under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj) |
| 5 | [40 CFR part 751, subpart B](https://www.govinfo.gov/content/pkg/CFR-2025-title40-vol34/xml/CFR-2025-title40-vol34-part751.xml), 2025 edition; final rule at [89 FR 39254](https://www.govinfo.gov/content/pkg/FR-2024-05-08/html/2024-09606.htm), 8 May 2024 | US restriction | US government work |
| 6 | [40 CFR 63.746](https://www.law.cornell.edu/cfr/text/40/63.746), paragraph (b) | Aerospace depainting rule | US government work |
| 7 | US DOE, [Industrial Assessment Centers database](https://itac.university/storage/ITAC_Database.zip), file of 30 December 2026. Records [AM0628](https://itac.university/assessment/AM0628), [UD0921](https://itac.university/assessment/UD0921), [UD1154](https://itac.university/assessment/UD1154) | Energy of blending plants | Terms as recorded in the [#1135 brief](1135-paints-coatings.md#source-register), source 7 |
| 8 | [US 5,980,626](https://patents.google.com/patent/US5980626A/en), *Aqueous compositions for stripping paints and primers with a high degree of crosslinking*, 1999. Background | Rinse, sludge and liquid practice | As 1 |
| 9 | *Alternative Solvents/Technologies for Paint Stripping: Phase I*, US Air Force, [ADA279918](https://archive.org/details/DTIC_ADA279918). Background, spray/brush method | Waste practice | US government report. Facts only |
| 10 | [Decision 2000/532/EC](https://www.legislation.gov.uk/eudn/2000/532/annex), List of Waste, group 08 01, in the version kept by legislation.gov.uk | Waste codes | As 4 |
| 11 | US EPA, [letter of 14 April 1988 to the US Navy](https://rcrapublic.epa.gov/files/11340.pdf), RCRA Online 11340, pp. 1–3 | When stripping waste is a listed waste | US government work |
| 12 | [40 CFR 261.31](https://www.govinfo.gov/content/pkg/CFR-2018-title40-vol28/xml/CFR-2018-title40-vol28-sec261-31.xml), 2018 edition, F001–F005 | Solvent lists | US government work |
| 13 | Conestoga-Rovers & Associates, study on alternatives to methylene chloride, chapter 5, [annex to Canada's submission](https://ozone.unep.org/sites/default/files/additional-reported-information/decisionXXXVI4/Annex_Canada.pdf) hosted by the UNEP Ozone Secretariat, printed pp. 57–58. Undated in the copy read; it uses 2005–2007 prices | Use on aircraft | No open licence found, so single facts only |

Atomic masses for the *calculated* values are standard values.

**Encyclopedia records, titles only, no values used:** Ullmann, *Paints and Coatings, 5. Paint Removal*; Kirk-Othmer, *Paint
and Finish Removers*.
