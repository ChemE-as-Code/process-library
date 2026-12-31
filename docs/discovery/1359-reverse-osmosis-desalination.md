# Reverse osmosis desalination: drinking water from open-ocean seawater

[Issue #1359](https://github.com/ChemE-as-Code/process-library/issues/1359) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Maturity is not assessed. No process ID is reserved. Sources were read on 2026-12-31.

**Recommendation: model single-pass seawater reverse osmosis (SWRO) with an open-ocean intake, media filtration and
pressure exchangers.** The brine is diluted with screened seawater and returned to the ocean. The anchor plant is Carlsbad,
California, which has a public discharge permit [1] and a US Department of Energy (DOE) energy study [2].

| Question in the issue | Selected value | Basis |
| --- | --- | --- |
| **Feed** | Seawater, 35 g salt per kg | The study's standard seawater, 35,000 ppm [2, PDF p. 41] |
| **Product salinity** | 400 mg/kg in the permeate | **ASSUMED**, middle of the 300–500 mg/L range for single-pass plants [3] |
| **Water recovery** | 50% across the membranes, by volume | [2, PDF p. 43] |
| **Recovery of the whole plant** | 47.2% | *Calculated*, after filter backwash |
| **Brine management** | Ocean discharge after dilution to 42 g/kg | Route and limit from [1, PDF pp. 110 and 151] |

**Main results, per 1 m³ of permeate** (*calculated* below):

- **Seawater treated:** 2.12 m³. Another 3.67 m³ is taken in only to dilute the brine.
- **Concentrate:** 1,050 kg at 67.9 g/kg.
- **Electricity:** about 3.0 kWh, or 3.15 kWh with dilution pumping. A review gives 3.5–4.5 kWh for the technology [3].

**The main gaps** are metered electricity for a whole plant, chemical doses from an operating plant, and boron.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. MGD means million US gallons per day.

## Difference from neighbouring briefs

| Entry | What it covers | Why #1359 is separate |
| --- | --- | --- |
| [Drinking water treatment, #1117](1117-drinking-water-treatment.md) | Lake water, coagulation, filters and disinfection | It keeps the dissolved minerals and defers RO. Here salt removal is the duty |
| [Ultrapure water, #815](815-ultrapure-water-semiconductor.md) | City water, two RO passes, electrodeionisation, polishing | Low-salt feed, 75% first-pass recovery, and a far purer product |
| `demineralised-water-1` | Fresh surface water, RO at 75% recovery and 12.5 bar(a), mixed beds | Boiler-feed quality. No seawater, no energy recovery and no ocean discharge |
| `water-softening-1` | Hard water, sodium-cycle ion exchange | Swaps hardness for sodium. It does not lower total salt |
| Open activity `water-desalinated-ro` | One line in the background data: 4.0 kWh per m³ | Electricity only. This brief adds water, salt, brine and chemicals |

## Route screen

| Route | Evidence | Decision |
| --- | --- | --- |
| **SWRO, single pass, pressure exchangers** | All US seawater desalination plants use RO [2, PDF p. 29]. Carlsbad runs this route [1] | **Selected** |
| SWRO with a second pass | One review gives 4–4.6 kWh/m³ for a partial second pass, and 3.6–3.8 for a split partial second pass, which re-treats only the saltier permeate from the rear membranes [3] | Variant if boron or chloride limits require it |
| Brackish-water RO | Widely used in the US [2, PDF p. 29] | Not selected. Inland brine disposal depends on the site, and the library already has low-salt RO |
| Thermal distillation | 11 kWh/m³ electricity-equivalent for the best case [2, PDF p. 40] | Not selected. Open activity `water-desalinated-thermal` exists |

**Deployment is confirmed for the selected route.** The permit adopted on 9 December 2026 describes ferric sulfate and
polymer dosing, granular media filters, RO and product stabilisation. It allows up to 60 MGD of drinking water, or
227,000 m³/d (*calculated*) [1, PDF pp. 109–110].

## Functional unit and boundary

**1 m³ of RO permeate at the plant gate**, at 25 °C and 400 mg/kg of salt, then stabilised and disinfected. The small volume
added by the treatment chemicals is ignored.

| Group | Items |
| --- | --- |
| **Inside** | Intake and screens, dosing, media and cartridge filters, high-pressure pumps, RO, pressure exchangers, stabilisation, disinfection, brine dilution and discharge |
| **Purchased** | Electricity, ferric coagulant, polymer, antiscalant, bisulfite, lime, carbon dioxide, hypochlorite, replacement membranes and cartridges |
| **From nature** | Seawater for the process and for dilution |
| **Leaving** | Product water, diluted brine with clarified backwash, filter sludge to landfill |
| **Outside** | Product pumping to the network, sludge landfill, membrane disposal, plant construction |

## Process steps

1. **Take in** seawater through fine screens. Carlsbad uses a 1 mm mesh [1, PDF p. 110].
2. **Coagulate** with a ferric salt and polymer, then filter through granular media [1, PDF p. 109].
3. **Settle** the filter backwash. The solids go to landfill and the clear water to the ocean [1, PDF p. 109].
4. **Protect the membranes** with antiscalant, cartridge filters, and bisulfite when chlorine has been dosed.
5. **Pressurise** the feed to 55–70 bar [3]. The high-pressure pump handles about the permeate flow. The rest is pressurised in the
   exchanger by the leaving concentrate, and a booster pump makes up the losses [4, PDF pp. 111–112].
6. **Stabilise** the permeate with lime and CO₂, then disinfect it.
7. **Dilute** the concentrate and backwash with bypassed, screened seawater, and discharge.

## Water and salt balance

**Basis: 1 m³ of permeate.** Assumptions:

- **Densities** at 25 °C are 997.0 kg/m³ for permeate and 1,023.3 kg/m³ for seawater (**ASSUMED**, rounded).
- **Membrane feed** is 1 / 0.50 = 2.000 m³.
- **Backwash** is 7 MGD per 60 MGD of product, the permit maxima [1, PDF p. 110]. That gives 0.117 m³ at feed salinity.
  Recycling it is also allowed.
- **Chemicals and suspended solids** are left out. The coagulant sulfate adds about 0.02% to the salt.

| Stream | Volume, m³ | Mass, kg | Salt, g/kg | Salt, kg |
| --- | ---: | ---: | ---: | ---: |
| **In: seawater to treatment** | **2.117** | **2,166.0** | **35.0** | **75.81** |
| Out: permeate | 1.000 | 997.0 | 0.40 | 0.40 |
| Out: concentrate | about 1.00 | 1,049.6 | 67.9 | 71.23 |
| Out: filter backwash | 0.117 | 119.4 | 35.0 | 4.18 |
| **Total out** | | **2,166.0** | | **75.81** |

The arithmetic:

- **Membrane feed:** 2.000 × 1,023.3 = 2,046.6 kg, with 2,046.6 × 0.035 = 71.63 kg of salt.
- **Permeate salt:** 997.0 × 0.0004 = 0.40 kg.
- **Concentrate:** 2,046.6 − 997.0 = 1,049.6 kg. Its salt is 71.63 − 0.40 = 71.23 kg, or 67.9 g/kg.
- **Backwash:** 0.1167 × 1,023.3 = 119.4 kg, with 4.18 kg of salt.
- **Water alone:** 2,090.2 kg in. Out: 996.6 + 978.4 + 115.2 = 2,090.2 kg.

**The concentrate is found by difference, so closure is by construction.** As a check, DOE uses 70,000 ppm for concentrate at 50%
recovery [2, PDF p. 30], against our 67.9 g/kg. Dividing by volume gives about 71 g/L.

### Effect of recovery

| Membrane recovery | Seawater treated, m³ | Concentrate, kg | Concentrate salinity, g/kg |
| ---: | ---: | ---: | ---: |
| 50% (base) | 2.12 | 1,050 | 67.9 |
| 45% | 2.34 | 1,277 | 62.0 |
| 40% | 2.62 | 1,561 | 57.1 |

A Texas feasibility study chose 45% for a Gulf coast plant [4, PDF p. 76].

## Brine management

**Selected: dilute with screened seawater, then discharge to the ocean.** This is the permitted practice at Carlsbad. Its effluent limit
is 42.0 ppt, and the sea may be at most 2 ppt above natural salinity at the edge of the mixing zone [1, PDF pp. 150–151].

The dilution seawater, D, follows from the salt balance at 42 g/kg:

- Undiluted effluent is 1,049.6 + 119.4 = 1,169.0 kg with 75.41 kg of salt.
- (75.41 + 0.035 D) / (1,169.0 + D) = 0.042, so **D = 3,759 kg, or 3.67 m³**.
- The discharge is 4,928 kg with 206.98 kg of salt.

**Total seawater intake is then 5.79 m³ per m³ of permeate.** The permit allows up to 196 MGD of dilution water for 60 MGD of
product [1, PDF p. 110], or 3.27 m³ per m³ (*calculated*). Our figure is higher because our seawater is saltier. At the
33.4 ppt that the permit uses as background, the same sum gives 2.60 m³.

- **The limit is tight in practice.** The highest daily salinity from July 2019 to July 2025 was 41.92 ppt [1, PDF p. 113].
- **A multiport diffuser is the main variant.** It avoids the extra intake. California treats dilution with
  wastewater, or a diffuser, as the reference technologies [1, PDF p. 166]. Dilution by extra intake needs a site-specific case.
- **Sea life drawn into the intake** is an impact that a carbon footprint does not show.

## Electricity

| Item | kWh per m³ permeate | Basis |
| --- | ---: | --- |
| Intake pumping | 0.08 | 2.117 m³ × 0.0036 kWh/m³ per m of head [2, PDF p. 43] × 10 m head (**ASSUMED**) |
| Flocculation, sand and cartridge filters | 0.16 | [2, PDF p. 45] |
| **RO with energy recovery** | **2.70** | Carlsbad, at 50% recovery [2, PDF p. 43]. A personal communication from plant staff to the authors |
| Stabilisation and disinfection | 0.08 | [2, PDF p. 44] |
| **Treatment total** | **3.02** | *Calculated* |
| Dilution pumping | 0.13 | 3.673 m³ × 0.0036 × 10 m (**ASSUMED**) |
| **Total with brine dilution** | **3.15** | *Calculated* |

**Use 3.15 kWh/m³ as the base and 4.5 as the high case.** The high case is the top of the usual range in [3]. That review also
reports 3–6.7 kWh/m³ across plants, and counts pumping to the network, which we leave out. The library's `water-desalinated-ro` uses 4.0.
DOE describes 2.70 as state of the art, so older plants will need more.

**Check of the pump and pressure-exchanger assumption.** Assume 60 bar membrane feed, 2 bar supply, 1.5 bar pressure drop,
1 bar concentrate outlet, 88% pump and 96% motor efficiency, and equal exchanger flows without leakage (all **ASSUMED**).
Exchanger efficiency is 96%, inside the 95–97% range in [3], which defines it as feed pressure gained over concentrate pressure lost.

- **Exchanger outlet:** 2 + 0.96 × (58.5 − 1) = 57.2 bar.
- **High-pressure pump, 1 m³:** (60 − 2) / 36 / (0.88 × 0.96) = 1.91 kWh.
- **Booster, 1 m³:** (60 − 57.2) / 36 / 0.845 = 0.09 kWh.
- **Supply pump, 2 m³:** 2 × 2 / 36 / 0.845 = 0.13 kWh.
- **Total: 2.13 kWh**, or 2.47 at 70 bar. Without energy recovery it would be 3.95 kWh at 60 bar.

The 2.70 reported for Carlsbad is higher, as expected with leakage, mixing, fouling and part load. The type of recovery device
behind that value, and whether it includes the supply pumps, are **OPEN**.

## Chemicals

**The Carlsbad doses are OPEN.** The permit names ferric sulfate and polymer but gives no doses. The values below come from
a pilot plant and a simulated design, so they are placeholders.

| Chemical | Dose | Per m³ permeate, *calculated* | Basis |
| --- | --- | ---: | --- |
| Ferric coagulant, as FeCl₃ | 10 mg/L of intake | 21.2 g | South African pilot [5]. Texas jar tests found 30 ppm best [4, PDF p. 125], or 63.5 g |
| The same iron as Fe₂(SO₄)₃ | 12.3 mg/L | 26.1 g | By iron content: 199.94 / 162.2 × 21.2 |
| Antiscalant | 3.0 mg/L of RO feed | 6.0 g | From 213 kg/d for 2,966 m³/h of feed in a design study [6, PDF p. 82] |
| Lime, as Ca(OH)₂ | 29.2 mg/L of product | 29.2 g | [6, PDF pp. 50 and 82] |
| Carbon dioxide | 35 mg/L of product | 35 g | [6, PDF pp. 50 and 82] |
| Hypochlorite, as NaOCl | 0.5 mg/L of product | 0.5 g | From 173 kg/d of 10% solution for 34,560 m³/d [6, PDF p. 82] |
| Sodium metabisulfite | **OPEN** | | Used with shock chlorination only. The design study doses 30 mg/L for 0.67 h/d [6, PDF p. 82] |
| Polymer, cleaning chemicals | **OPEN** | | |

- **Lime and CO₂ agree with each other.** Ca(OH)₂ + 2 CO₂ → Ca(HCO₃)₂ needs 34.7 mg/L of CO₂ for 29.2 mg/L of lime.
- **Final salinity is about 463 mg/L:** 399 mg/L from the permeate and 64 mg/L of calcium bicarbonate. This is
  below the US secondary level of 500 mg/L [7]. A permeate at 500 mg/L would fail it after stabilisation.
- **Filter sludge** contains at least 13.9 g of dry Fe(OH)₃: 21.2 × 106.87 / 162.2. The solids removed from the seawater come on top
  and are **OPEN**. The iron is assumed to precipitate completely (**ASSUMED**).

## Library interfaces

Checked against `processes/`, `lci/mappings.yaml` and `lci/open/`.

| Flow | Library item | Fit |
| --- | --- | --- |
| Electricity | Mapping `electricity` | Good. Medium-voltage grid of the site |
| Ferric coagulant | `ferric-chloride-1`, mapping `ferric-chloride` | Good for the chloride. The mapping counts FeCl₃ without water, so enter 21.2 g; it converts to the 40% solution itself. Enter 52.9 g of solution only if the product of `ferric-chloride-1` is linked directly, without that conversion. No ferric sulfate process was found |
| Lime | `hydrated-lime-1`, mapping `calcium-hydroxide` | Good. The mapping counts Ca(OH)₂ by mass, so enter 29.2 g. The process makes dry hydrate with 96.9% Ca(OH)₂, so a direct link takes 30.1 g (29.2 / 0.969) |
| Carbon dioxide | Mapping `carbon-dioxide-liquid` | Usable |
| Hypochlorite | `sodium-hypochlorite-1` | Usable |
| Brine | None | **Do not send it to `utility-wwtp`.** It is an ocean discharge with its own salt and water flows |
| Product | Open activity `water-desalinated-ro` | A finished process could replace this one-line estimate |

## Recommendation

**Keep priority P3.** The route is proven and the balance is simple. The library already has an electricity-only estimate, and the
missing data are plant data that change the result more than a flowsheet would.

**Before a process folder is opened, source these:**

1. **Metered electricity** for one plant, split by intake, pretreatment, RO, post-treatment and product pumping.
2. **Chemical deliveries and product volume** for the same plant and year.
3. **Boron in feed and permeate**, and the limit at the site. It decides whether a second pass is needed.
4. **Seawater temperature and salinity over a year**, with feed pressure and permeate salinity.
5. **Average flows in place of the permit maxima**, including how much backwash is recycled.
6. **Membrane and cartridge replacement rates**, and dry sludge mass.
7. **The site's brine rule**, to choose between dilution and a diffuser.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse and limits |
| --- | --- | --- | --- |
| 1 | San Diego Regional Water Quality Control Board (2026), [Order R9-2026-0007, NPDES CA0109223](https://www.waterboards.ca.gov/sandiego/board_decisions/adopted_orders/2026/r9_2026_0007.pdf), Carlsbad Desalination Plant | Cover, PDF pp. 19, 109–113, 123, 150–151, 160 and 166 | Public permit, single facts only. In force from 1 February 2027. Flows are permitted maxima, not averages |
| 2 | US DOE (2017), [Bandwidth Study on Energy Use and Potential Energy Savings Opportunities in U.S. Seawater Desalination Systems](https://www.energy.gov/sites/prod/files/2017/12/f46/Seawater_desalination_bandwidth_study_2017.pdf) | PDF pp. 29–31, 40–41 and 43–46 | US Government report, single facts only. Its capacity statistics come from a commercial database and are not used. Its RO feed is given as 35,000 ppm in one place and 34,500 in another |
| 3 | Schunke et al. (2020), [Energy Recovery in SWRO Desalination](https://doi.org/10.3389/frsc.2020.00009), Frontiers in Sustainable Cities 2:9 | Full text searched for energy, recovery and pressure; those passages read | CC BY. A review, so its values come from other papers |
| 4 | NRS Consulting Engineers for Laguna Madre Water District (August 2010), [South Padre Island Seawater Desalination Project](https://www.twdb.texas.gov/innovativewater/desal/projects/lagunamadre/doc/final_report.pdf), feasibility and pilot study, hosted by the Texas Water Development Board | PDF pp. 65–66, 76–77, 89, 111–112, 125 and 127 | Reuse terms not checked, single facts only. Pilot and design data |
| 5 | Draper, Goga and Friedrich (2024), [Comparative life cycle assessment of pre-treatment technologies for desalination in South Africa](https://doi.org/10.17159/wsa/2024.v50.i3.4051), Water SA 50(3), 268–281 | Inventory and discussion passages on dosing and energy | CC BY 4.0. Pilot scale. No database result is used |
| 6 | Contreras (2025), [Performance analysis of pretreatment technologies for seawater desalination](https://lutpub.lut.fi/bitstream/handle/10024/169257/Mastersthesis_Contreras_Catherine.pdf?sequence=1), Master's thesis, LUT University | PDF pp. 2, 29, 50 and 82–83 | Reuse terms not checked, single facts only. A simulated plant with Gulf seawater |
| 7 | US [40 CFR 143.3](https://www.ecfr.gov/current/title-40/section-143.3), secondary drinking water levels | The section, through the eCFR interface | US regulation. A non-mandatory goal |

**Not used or not reached:**

- *Reverse Osmosis*, Kirk-Othmer Encyclopedia ([collection DOI](https://doi.org/10.1002/0471238961)). Only the title was used.
  Edition, chapter DOI and sections are **OPEN**.
- San Diego County Water Authority, supplemental environmental report on Carlsbad (2016). The server refused access (403). It may
  hold plant electricity data.
- An MDPI paper on a Chilean SWRO plant. The server refused access (403).
- A CC BY paper on a full-scale plant in the Canary Islands, at PubMed Central. The site returned a captcha page.
- A California Coastal Commission exhibit. The connection timed out.
