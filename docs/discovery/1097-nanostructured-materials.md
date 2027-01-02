---
stage: design-brief/v1
issue: 1097
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: null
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
    document: 1097-nanostructured-materials.md
    issue: 1097
    author: claude
  sha256: 904ac352ef95f8b80a1413451fd8039ca99ff764b5ddf5773dbba55d6ddb297d
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The recommendation uses 1 t of dry-basis silica, bagged. The screening balance relates
          this to 13,000 t/a and a 161 kg/h burner at 8,864 h/a.
      feeds:
        state: present
        evidence: Screening balance gives 2,844 kg silicon tetrachloride, 94.2 kg burner hydrogen, air
          components and 82.4 kg caustic soda per tonne.
      product_grade_state:
        state: present
        evidence: Product sets hydrophilic fumed silica powder at 150 m²/g BET, above 99.8% SiO2 and below
          0.025% HCl, compacted and bagged.
      route:
        state: present
        evidence: Plants and feed selects silicon tetrachloride burnt in a hydrogen and air flame, with
          methyltrichlorosilane kept as a variant.
      boundary:
        state: present
        evidence: Boundary runs from silane evaporation to bagging and includes HCl recovery and the caustic
          scrubber. Chlorosilane, hydrogen and caustic making are out.
      assumptions:
        state: present
        evidence: Screening balance assumes 8% of chlorine passes through Cl2, dry burner air and exact
          caustic use. Moisture and acid loop water are left out.
      comparison:
        state: present
        evidence: The check table compares 2,844 kg silane and 1,047 m³ hydrogen per tonne with 2,500
          to 2,900 kg and about 1,000 m³ in the EU reference document.
      target:
        state: present
        evidence: Weakest numbers names a heat and water balance of cooler, absorber and stripper with
          these gas flows.
    consistency:
      confirmed: true
      evidence: Recomputed 2.844 t silane, 99.4% of theoretical silica, all table lines, totals of 12,491.0
        and 12,485.0 kg, the 5.9 kg residual and 13.5 GJ flame heat; all agree.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1], in the ministry copy: six EU plants with 72 kt/a, purity, 2,500-2,900
        kg silane, about 1,000 Nm3 hydrogen, 15-18 GJ/t, 6-10% of chlorine as Cl2, 99% conversion with
        10 kg hydrogen and 50 kg nitrogen, 97% HCl recovery, emission limits; [3] 13,000 t/a from tetrachlorosilane;
        [4] V15 data; [5] products and HCl by-product; [6] 5,000 to 15,000 t/a; [7] 1,200 and 2,900 t/a;
        [8] 0.5-50 nm; [10] the closure denial. Unread: [2] and [11] (HTTP 429, host rate limit; scans
        excluded by robots.txt) and [9] (empty response). [12]''s values are unchecked. [2] example 6
        is the basis of the whole balance, so that stays unverified.'
    open:
    - 'Sources not read: [2] US 9,139,444 (HTTP 429, host rate limit; scan excluded by robots.txt) carries
      the burner feed of 1,405 m3/h, the 161 kg/h output and the 150 m2/g product behind the whole balance;
      [11] US 5,855,860 (same reasons) the deacidification conditions; [9] the EU nanomaterial definition
      (empty response) the classification; [12] the atomic weights and formation enthalpies. Needed: a
      person''s reading, first examples 4 and 6 of [2].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - 'The brief leaves ownership against #1236 to a maintainer. The #1236 brief now takes precipitated
      silica and leaves fumed silica here, so no rival scope remains; confirm this when the text is next
      edited.'
    - Silica loss, and the split of 15 to 18 GJ/t into fuel, steam and power.
    - Absorber water make-up and purge, and an HCl credit or allocation.
---
# Nanostructured materials: fumed silica, 150 m²/g

[Issue #1097](https://github.com/ChemE-as-Code/process-library/issues/1097) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

**Recommendation.** Take **hydrophilic fumed (pyrogenic) silica with a BET surface area of 150 m²/g, made
from silicon tetrachloride in a hydrogen–air flame**, as the reference case. It is sold by the tonne, has a
dedicated plant of stated capacity, and one patent example gives matched feed and product rates for it.
The functional unit is **1 t of silica, dry basis, bagged at the plant gate**.

Numbers in square brackets refer to the source register. **ASSUMED** marks our choice, **OPEN** a value for
which no usable open source was found. Everything marked "calculated" is our own arithmetic.

## Why this material

"Nanostructured materials" is a class, not a product. This table compares the two candidates that the library has
already recorded as gaps with the method in the issue's link.

| Candidate | Demonstrated scale | Recorded gap | Decision |
| --- | --- | --- | --- |
| Fumed silica, flame hydrolysis | 13,000 t/a at one plant [3]; six plants in the EU-15 with 72 kt/a in total, 2002 data [1, p. 17] | [Foam control agents (#1008)](1008-foam-control-agents.md): "no own entry" | **Selected** |
| Multiwall carbon nanotubes, fluidised bed | 1,200 t/a plant and 2,900 t/a in total at LG Chem in May 2023 [7] | [Prebaked carbon anode (#889)](889-prebaked-carbon-anode.md): "separate entry" | Not selected here. It stays a separate candidate. No matched open feed, yield and purification record was looked for in this brief |
| Particles of 0.5–50 nm by aerosol methods without chemical precursors | Research method; the page states no output [8] | None | Not selected: no saleable tonnage shown |

**It is nanostructured.** The European Commission recommends counting a powder as a nanomaterial when at least
half of its particles, also inside aggregates, have an external dimension of 1–100 nm [9, point 1]. Wacker gives
primary particles of 5–50 nm, fused into aggregates of 100–500 nm [4, p. 2]. As a check, smooth spheres with
150 m²/g and a density of 2.2 g/cm³ [4, p. 2] have a diameter of 6 / (2.2 × 10⁶ g/m³ × 150 m²/g) = 18 nm
(calculated). This is not a legal classification of any product.

**Overlap.** [#1236](https://github.com/ChemE-as-Code/process-library/issues/1236) asks for a comparison of
precipitated and fumed silica. This brief can serve as its fumed silica half. A maintainer should decide
which issue owns the process, so that it is not built twice.

## Product

| Property | Value | Status |
| --- | --- | --- |
| Commercial match | Wacker HDK® V15: BET 130–170 m²/g, tamped density about 50 g/l, loss on drying below 1.0 % ex works, pH about 4.1 in a 4 % dispersion | [4, p. 3]. Guide values, not a specification |
| Denser versions | V15D about 70 g/l, V15P about 100 g/l, same BET range | [4, p. 3] |
| Patent product used for the balance | BET 150 m²/g, tapped density 40 g/l after bagging, pH 4.1 | [2, 18:58–63] |
| Purity | Above 99.8 % SiO₂, below 0.025 % HCl after drying | Typical values [1, Table 5.1, p. 258] |

That the patent product is sold as V15 is **ASSUMED** from the equal surface area. Whether Charleston makes this
grade is **OPEN**.

## Plants and feed

- **Wacker, Charleston, Tennessee**, on stream since October 2019 with **13,000 t/a**. It takes tetrachlorosilane,
  the main by-product of the polysilicon plant on the same site [3]. This is the reference situation.
  A local newspaper's company profile, read in December 2026, says that Wacker denied a September 2026 report that it might close the
  site [10]. Current output is **OPEN**.
- **Cabot and Bluestar, Jiangxi, China**: an expansion from 5,000 to 15,000 t/a was announced in January 2010 [6]. Its completion was
  not checked.
- **Cabot, Tuscola, Illinois**: a 2011 permit notice names fumed silica and alumina as products and hydrochloric
  acid as the by-product [5, p. 1]. Capacity is **OPEN**.

Two chlorosilanes can feed the same type of burner. Examples 4 and 6 of patent [2] use the same chamber
size and give the same surface area:

| Per tonne of silica, calculated from [2] | Silicon tetrachloride, example 6 (18:43–63) | Methyltrichlorosilane, example 4 (17:46–64) |
| --- | ---: | ---: |
| Feed gas / product | 1,405 m³(STP)/h / 161 kg/h | 1,630 m³(STP)/h / 217 kg/h |
| Silane in feed gas | 4.3 mol% | 4.9 mol% |
| Hydrogen, m³(STP) | 1,047 | 436 |
| HCl formed, t | 2.44 | 1.80 |
| CO₂ from the silane carbon, t | 0 | 0.72 |

Methyltrichlorosilane needs less hydrogen because its methyl group burns, but it makes CO₂. Select silicon
tetrachloride because the named plant uses it. Keep methyltrichlorosilane as the variant for a silicone site.

## Boundary and operations

**Inside:** silane evaporation, burner, cooling, filtration, deacidification, compaction, silo and bagging,
chlorine reduction, HCl absorption, desorption and drying, and the final caustic scrubber.
**Outside:** polysilicon and chlorosilane production, purification of the tetrachloride, production of hydrogen,
nitrogen and caustic soda, treatment of the spent scrubber liquor, surface treatment with silanes (hydrophobic
grades), dispersions, and transport.

1. **Evaporate** the tetrachloride and mix it with air and hydrogen. The patent allows air as it is or dried
   first [2, 7:19–20]. The balance takes dry air (**ASSUMED**).
2. **Burn** the premixed gas from a nozzle at the top of a chamber: SiCl₄ + 2 H₂ + O₂ → SiO₂ + 4 HCl
   [1, p. 264]. The reference document gives 1,200–1,600 °C [1, p. 262], the patent example 1,000–2,000 °C [2, 18:50–51].
   Flame composition and temperature set the surface area [1, p. 264].
3. **Reduce chlorine.** Excess oxygen turns 6–10 % of the chlorine atoms into Cl₂ [1, p. 279]. Hydrogen injected
   with nitrogen at 550–650 °C converts about 99 % of it back to HCl [1, p. 280]. The alternatives are methane
   injection, which can leave chloromethanes and CO, and incineration after the absorber, which needs 300 kg of
   methane per tonne [1, Table 5.18, p. 279].
4. **Cool** below 200 °C with heat recovery, and **filter** the silica from the HCl gas [2, 18:51–54].
5. **Deacidify** in a fluidised bed with hot gas at 400–800 °C [2, 18:56–58]. A bed fed with steam and air works at
   250–400 °C [11, 1:63–2:2]; in its laboratory example chlorine on a 195 m²/g silica fell from 1,162 to 14 ppm at
   300 °C [11, 5:43–57].
6. **Compact and pack.** The patent prefers roll compactors [2, 9:63–64], **ASSUMED** here; 1 t at 50 g/l fills 20 m³ and at 100 g/l 10 m³
   (calculated).
7. **Absorb** the HCl as acid of up to about 32 %, or circulate acid of about 20 % and **strip** it to get dry HCl gas
   [1, p. 284]. Dry gas is selected because it can go back to chlorosilane synthesis on the same site.
8. **Scrub** the remaining chlorine with caustic soda, which gives hypochlorite liquor [1, p. 264].

## Screening balance

**Burner feed from example 6** [2, 18:45–47, 58]: 1,405 m³(STP)/h with 4.3 mol% SiCl₄, 12 % H₂, 16 % O₂ and 68 % N₂,
and 161 kg/h of silica. The percentages add up to 100.3 and are used as printed. With 22.414 m³/kmol (gas at 0 °C and 101.325 kPa,
**ASSUMED** for "STP") and the atomic weights in [12]:

- SiCl₄: 1,405 × 0.043 / 22.414 = 2.6954 kmol/h. × 169.898 / 161 = **2.844 t per t** of silica.
- Theoretical silica: 2.6954 × 60.084 = 161.95 kg/h, so the printed output is **99.4 %** of theory. The rounding of
  "4.3" alone (4.25–4.35) moves this from 98.3 to 100.6 %. **The example therefore does not measure a loss**, and it
  may have been calculated by its authors. The 5.9 kg/t difference is kept as an open residual.
- Hydrogen: 1,405 × 0.12 / 161 = **1,047 m³(STP) per t**. The reaction needs 2 × 4.3 = 8.6 of the 12 %, so 40 % is
  in excess.

Further choices, all **ASSUMED** unless a source is given:

- 8 % of the chlorine passes through Cl₂, the middle of 6–10 % [1, p. 279]. Hydrogen injection takes 10 kg H₂ and
  50 kg N₂ per tonne [1, Table 5.18, p. 279] and converts 99 % of the Cl₂. All unused hydrogen burns.
- 97 % of the HCl is recovered, the practical figure in [1, p. 283]. The other 3 % goes to the caustic scrubber. A real plant can
  return its weak acid to the absorber [1, p. 284] and then needs less caustic soda.
- The scrubber gets exactly the stoichiometric NaOH as a dry equivalent. Cl₂ + 2 NaOH → NaCl + NaOCl + H₂O.
- Moisture on the product, steam to the deacidifier, water in the acid loop and conveying air are left out on both sides.

| kg per t of silica | In | Out |
| --- | ---: | ---: |
| SiCl₄ | 2,844.4 | |
| H₂, burner / injection | 94.2 / 10.0 | |
| O₂ in burner gas | 1,993.4 | |
| N₂, burner gas / injection | 7,416.6 / 50.0 | |
| NaOH, dry equivalent | 82.4 | |
| Silica | | 1,000.0 |
| HCl, dry gas to chlorosilane synthesis | | 2,366.5 |
| O₂ in cleaned gas | | 1,166.1 |
| N₂ in cleaned gas | | 7,466.6 |
| Water formed in flame and chlorine steps | | 328.3 |
| Scrubber salts: NaCl / NaOCl | | 118.9 / 2.0 |
| Water formed in scrubber | | 36.6 |
| **Total** | **12,491.0** | **12,485.0** |
| **Open residual, in − out (as SiO₂)** | | **5.9** |

The table's rounded lines add up to the totals within 0.1 kg.

**Elements, kg/t**

| Element | In | Out | Difference |
| --- | --- | --- | ---: |
| Si | 470.2 in SiCl₄ | 467.4 in silica | 2.8, the open residual |
| Cl | 2,374.2 in SiCl₄ | 2,301.1 in HCl + 73.1 in scrubber salts | 0.0 |
| H | 104.2 in H₂ + 2.1 in NaOH | 65.4 in HCl + 40.8 in water | 0.0 |

Chlorine and hydrogen close **by construction**, because HCl and water are calculated from the reactions. They do not
prove the split. The checks below compare the patent figures with a second
source:

| Check | Calculated here | Reference document [1] |
| --- | ---: | ---: |
| Silane per tonne | 2,844 kg | 2,500–2,900 kg (Table 5.5, p. 273) |
| Hydrogen per tonne, burner | 1,047 m³ | about 1,000 Nm³ (Table 5.5, p. 273) |
| HCl in reactor gas before chlorine forms | 17.4 mol%, 21.5 mass% | 10–20 %, basis not stated (p. 279) |
| O₂ in reactor gas | 10.1 mol% | about 10–12 % (p. 282) |

**HCl is a co-product, not a waste.** The process makes 2.4 t of it per tonne of silica. No credit or allocation is chosen here. If the chlorosilane
plant takes it back, the chlorine loop loses 73 kg Cl per tonne in this case; that figure follows from the
ASSUMED 3 % and is not a bound. The possible emissions are small beside it: below 0.1 kg HCl,
0.05 kg Cl₂ and 0.3 kg dust per tonne [1, Table 5.7, p. 273]. They are not in the balance.

**At 13,000 t/a** this feed rate would take about 37 kt/a of SiCl₄ and 1.4 kt/a of hydrogen, and return 31 kt/a of HCl.
The burner of example 6 at the patent's 8,864 h/a makes 1,427 t/a, so the plant would need the output of about nine of them
(all calculated). The number of burners at Charleston is **OPEN**.

## Energy

- **Sourced figure: 15–18 GJ per tonne of silica** as a typical value [1, Table 5.6, p. 273]. It covers heating of
  hydrogen and air, silane evaporation, deacidification and HCl recovery. It is a European industry figure from 2002.
  The source does not split it into fuel, steam and **electricity**, so electricity in kWh/t is **OPEN**. The source lists
  hydrogen as a raw material and does not say whether its heating value is counted in the 15–18 GJ.
- **Hydrogen as fuel:** 1,047 m³ is 46.7 kmol, or 11.3 GJ/t at 241.8 kJ/mol (lower heating value, calculated with [12]).
  Do not add this to the figure above until the basis is known.
- **Heat released in the flame** (25 °C, gaseous SiCl₄ and water, calculated). Formation enthalpies in kJ/mol [12]: SiCl₄ −662.75, HCl −92.31,
  water −241.83, SiO₂ −910.86. The last is for quartz and is **ASSUMED** for amorphous silica.
  Main reaction: −910.86 − 4 × 92.31 + 662.75 = −617.35 kJ/mol, × 16.742 kmol/t = 10.3 GJ/t.
  Excess hydrogen: 13.24 kmol × 241.83 = 3.2 GJ/t. **Total 13.5 GJ/t.** The reference document reports recovery of up to
  6 GJ/t [1, Table 5.9, p. 274], which is less than half of this heat.
- **Deacidification steam** is **OPEN** at plant scale. The laboratory example used 0.15 Nm³/h of steam for 140 g/h of silica
  [11, 5:44–48], or 0.86 kg/kg (calculated). It shows the order of a small column only.

## Hazards to assess

**Not assessed.** Silicon tetrachloride releases HCl on contact with moisture; hydrogen and premixed burner gas can
flash back; hot HCl, Cl₂ and water vapour corrode the cooler and the filter, most of all below the acid dew point. A
failed filter sends silica into the absorber, where it fouls the equipment [1, p. 284]. The powder is very light, so
bagging needs dust control. Workplace limits, relief cases and materials of construction are **OPEN**.

## Library links

| Entry | Link | To confirm |
| --- | --- | --- |
| [Silicon tetrachloride (#1695)](1695-silicon-tetrachloride.md) | Feed, if no polysilicon plant is near | It is only a brief. Its technical grade is not checked for this use |
| Polysilicon, [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148) | By-product tetrachloride in, HCl back | Allocation between polysilicon and tetrachloride |
| `methylchlorosilanes-1` | Methyltrichlorosilane for the variant | Purity and the available surplus |
| `hydrogen-1`, `chlor-alkali-1` | Hydrogen, caustic soda | Pressure and purity |
| [Foam control agents (#1008)](1008-foam-control-agents.md) | User, after surface treatment | The hydrophobic step is outside this boundary |

## Weakest numbers and open questions

1. **Silica loss.** The patent example cannot show it. A plant record of silane in and silica packed is needed.
2. **Electricity, fuel and steam split** of the 15–18 GJ/t, and whether hydrogen is counted in it.
3. **HCl recovery and caustic use.** The 97 % is sourced; the path of the other 3 % is assumed.
4. **Age of the plant data.** The per-tonne values in [1] were collected in 2002, before the reference plant was built.
5. **Water.** Make-up and purge of the absorption and stripping loop, with 328 kg/t of water formed in the flame, are not calculated.
6. **Current operation** and grade list at Charleston.

**Keep P3** until a producer or permit file gives the metered energy split and the HCl balance of one plant.
**Next deliverable:** a heat and water balance of the cooler, absorber and stripper with the gas flows above.

## Source register

Patents are cited as column:line, located on the page scans.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | European Commission, *Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals – Solids and Others industry*, August 2007, chapter 5, printed pages cited. [Copy of the Spanish environment ministry](https://prtr-es.miteco.gob.es/Data/images//BREF%20Industria%20Qu%C3%ADmica%20Inorg%C3%A1nica%20de%20gran%20volumen%20de%20producci%C3%B3n%20(s%C3%B3lidos%20y%20otros%20productos)-02FDB2732F82B5AE.pdf), of which the cited pages were read. The [official link](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/lvic-s_bref_0907.pdf) led to an outage page | Process, consumption, emissions, energy | Commission document, reuse with acknowledgement under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj), which excludes third-party rights. The tables cited credit the industry association CEFIC-ASASP (2002). Single facts only |
| 2 | [US 9,139,444 B2](https://patents.google.com/patent/US9139444B2/en), *Pyrogenic silicic acid manufactured in a small-scale production plant*, Wacker Chemie AG, 2015. [Scan](https://patentimages.storage.googleapis.com/85/df/87/7e8ad0d669cf24/US9139444.pdf) | Burner feeds, output, operating steps | US patent; facts restated, nothing copied |
| 3 | Wacker Chemie AG, [press release, 2 October 2019](https://www.wacker.com/cms/en-us/press-and-media/press/press-releases/2019/detail-115403.html) | Capacity, start date, feed | Company page, all rights reserved; facts only |
| 4 | Wacker Chemie AG, [HDK® brochure 7491e/08.24](https://wacker.com/h/medias/7491-EN.pdf), pp. 2–3 | Grade values, density, particle size | Company document, all rights reserved; facts only |
| 5 | Illinois EPA, [public notice, NPDES permit IL0004375, Cabot Corporation](https://epa.illinois.gov/content/dam/soi/en/web/epa/documents/public-notices/2011/cabot-corporation.pdf), 2011, p. 1 | Products and by-product at Tuscola | State public record, no open licence stated; facts only |
| 6 | European Rubber Journal, [Cabot increases fumed silica capacity in China](https://www.european-rubber-journal.com/article/2080391/cabot-increases-fumed-silica-capacity-in-china), 20 January 2010 | Announced capacity | All rights reserved; facts only |
| 7 | LG Chem, [news release, 31 May 2023](https://www.lgcorp.com/media/release/26344) | Nanotube capacity | Company page, all rights reserved; facts only |
| 8 | TU Delft, [Nanostructured materials production using aerosol-based methods](https://www.tudelft.nl/en/faculty-of-applied-sciences/about-faculty/departments/chemical-engineering/principal-investigators/retired-andreas-schmidt-ott/research/nanostructured-materials-production-using-aerosol-based-methods) | The issue's link; particle size and scale | University page, no open licence stated; facts only |
| 9 | European Commission, [Recommendation 2022/C 229/01 on the definition of nanomaterial](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022H0614(01)), point 1 | Definition | EUR-Lex, reuse under Decision 2011/833/EU |
| 10 | Chattanooga Times Free Press, [Wacker company profile](https://www.timesfreepress.com/notable/businesses/wacker/) | Status of the site | All rights reserved; facts only |
| 11 | [US 5,855,860 A](https://patents.google.com/patent/US5855860A/en), purification of fine particulate silica, 1999. [Scan](https://patentimages.storage.googleapis.com/30/9d/1e/51dc537ed84046/US5855860.pdf) | Deacidification | US patent; facts restated, nothing copied |
| 12 | [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, C. Bell and contributors: `elements.periodic_table`, `Hfg` and `Hfs` with method `WEBBOOK` (NIST Chemistry WebBook, not read here) | Atomic weights, formation enthalpies | MIT licence |

**Not used:** Ullmann's Encyclopedia, "Nanostructured Materials" ([10.1002/14356007](https://doi.org/10.1002/14356007)), named in the
issue. It is not openly licensed and was not read.
