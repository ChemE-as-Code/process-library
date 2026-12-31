# Disinfection: chlorination and dechlorination of secondary effluent

[Issue #1324](https://github.com/ChemE-as-Code/process-library/issues/1324) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are not assessed.

**Recommendation: keep at P3, and model disinfection as a service.** The reference case doses purchased sodium
hypochlorite into nitrified secondary effluent, holds it in a contact basin, then removes the residual chlorine with
sodium bisulfite. The Calumet plant in Chicago uses this route. Its average design flow is 270 million US gallons
per day (MGD) [1].

**Treating 1,000 m³ takes about 24 kg of bleach and 4 kg of bisulfite solution** (*calculated* from **ASSUMED** doses).
Plausible doses move the bleach from 15 to 49 kg.

**The main gaps are a year of metered chemical and power use from one plant, and its disinfection by-products.**

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Chlorine doses are in mg/L as Cl₂.

## Service and requirement

**Functional unit: 1,000 m³ of nitrified secondary effluent, disinfected and dechlorinated at the plant outfall.** It is
not a kilogram of active, because the dose needed differs between disinfectants and waters.

| Item | Reference case | Basis |
| --- | --- | --- |
| Bacteria | Fecal coliform: monthly geometric mean of 200 CFU/100 mL, and under 10% of samples above 400 | Calumet design standard [1, PDF p. 29] |
| Season | 1 March to 30 November | [1, PDF p. 29] |
| Residual chlorine at the outfall | At most 0.019 mg/L as a 1-hour average | Limit proposed for fresh water in the San Francisco Bay region [2, PDF p. 19]. Applying it here is **ASSUMED**. Calumet's own limit is **OPEN** |
| Water to be treated | Average 5 mg/L suspended solids and 0.21 mg/L ammonia nitrogen | [1, PDF p. 61] |
| Bacteria before dosing | **OPEN** | Without it, the log reduction cannot be stated |

Other places set other targets, so a result must always name its standard:

- **US recreational waters:** *E. coli* geometric mean of 126 CFU/100 mL with a 90th-percentile-type value of 410, or 100
  with 320 [3, Table 1]. These apply to the water body, not directly to the effluent.
- **EU water reuse for irrigation:** *E. coli* of at most 10, 100, 1,000 or 10,000 per 100 mL for classes A to D
  [4, Annex I, Table 2]. Class A also needs filtration.

## How this differs from existing entries

| Entry | What it covers | Boundary to this brief |
| --- | --- | --- |
| [Disinfectants, #952](952-disinfectants.md) | Making benzalkonium chloride | A product by mass. Not used here |
| [Drinking water, #1117](1117-drinking-water-treatment.md) | A whole works from lake to network | Keeps a residual for distribution. Here the residual is removed before discharge |
| [Ozone generation, #1202](1202-ozone-generation.md) | Ozone gas up to the delivery header | Supplies a rejected option |
| `sodium-hypochlorite-1` | Making bleach with 13 wt% available chlorine | **Supplies this service.** Its product is our purchased feed |
| `chlorine-dioxide-1` | Chlorine dioxide water for pulp bleaching | Rejected option. Made for another use |
| `peracetic-acid-1` | Making 15% peracetic acid | Could supply a rejected option |
| [Chlorinated isocyanurates, #1576](1576-chlorinated-isocyanurates.md) | Making a solid chlorine donor | Not used here |
| `utility-wwtp` | Biological treatment to surface water | **Comes before this service.** Count the treatment there and only the disinfection here |

## Route screen

Scale is for wastewater unless stated. One MGD is 3,785 m³/d.

| Option | Demonstrated scale | Decision |
| --- | --- | --- |
| **Purchased hypochlorite, then bisulfite** | Calumet: 270 MGD average and 430 MGD maximum design flow [1, PDF p. 29], started in July 2015 [5]. Deer Island in Boston also uses both chemicals [6] | **Selected.** Large plants, published doses, and a feed the library already covers |
| UV light | O'Brien plant, Chicago: designed for 240 MGD average and 450 MGD maximum [1, PDF p. 45] | Rejected as reference, **strongest alternative**. No disinfectant chemicals and no residual, but it needs more electricity, and lamps |
| Ozone | Two plants of 125 MGD each in Indianapolis, 1985 [7, p. 4] | Rejected. Needs oxygen, a generator and off-gas destruction. Generation is in #1202 |
| Hypochlorite made on site from salt | 30-day test of a small unit in drinking water service [8]. Large wastewater scale **OPEN** | Rejected. Replaces purchased bleach with salt and power. A supply variant of the same service |
| Peracetic acid in effluent | Frankfort, Kentucky: 9.9 MGD plant, 0.7 ppm target dose [9, PDF pp. 4–5] | Rejected. A small temporary installation, and EPA could not verify all supplier data |
| Peracetic acid for cleaning in place | **OPEN** | Rejected. Disinfects equipment surfaces, so it needs another functional unit |
| Chlorine dioxide made on site | Full scale in drinking water [10, PDF p. 28]. Wastewater scale **OPEN** | Rejected. Unstable gas made from chlorine and sodium chlorite |
| Chlorine gas, then sulfur dioxide | Established, plant scale not sourced here | Rejected. Accident rules for the stored gases led many plants to switch to the liquids [10, PDF pp. 16 and 27] |

**Calumet's disinfection has shown an effect in the river.** Fecal coliform levels downstream were lower in 2016–2017 than
in 2013–2015 [15, PDF p. 11]. New storm water storage came into use in the same period, so the drop is not due to
disinfection alone. Effluent counts are **OPEN**.

Chicago chose differently at its two large plants. Chlorine was the cheapest option at Calumet because a contact basin
from the 1960s already existed [1, PDF p. 61]. **A new site may well favour UV.**

## Process and boundary

1. **Dose and mix.** Bleach is pumped through diffusers into the effluent.
2. **Hold.** The water passes the contact basin. The modified Calumet basin gives 15 minutes [1, PDF p. 73].
3. **Dechlorinate.** Bisulfite is dosed at the basin outlet. At least 30 seconds are required, mixing included
   [1, PDF p. 67].
4. **Check and discharge.** Residual chlorine and bacteria are measured.

| Flow | Treatment in this brief |
| --- | --- |
| Purchased | Sodium hypochlorite solution, sodium bisulfite solution, electricity |
| Treated stream | Secondary effluent in, disinfected effluent out |
| Leaves dissolved in the water | Chloride, sulfate, sodium, chlorinated organics, chlorate from aged bleach |
| Other waste | Basin sediment and tank cleaning residue, both **OPEN** |
| Co-product | None. Water sold for reuse would be a different case |
| Excluded | Sewage treatment, effluent pumping, making and delivering the chemicals, building the basin, fate in the river |

**The basin holds about 17,000 m³** (*calculated*): 430 MGD × 3,785.4 m³ ÷ 96 quarter-hours per day. This assumes that the
15 minutes apply at the maximum flow (**ASSUMED**). At 270 MGD the same basin gives about 24 minutes.

**Hazard:** bleach releases chlorine gas when it meets acid, and bisulfite solution is acidic. Storage, unloading and
drains must be separate. The library's
[bleach design brief](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-hypochlorite-1/DESIGN.md)
describes such an accident with sulfuric acid.

## Dose

| Source | Chlorine dose, mg/L | Residual before dechlorination, mg/L |
| --- | ---: | ---: |
| Deer Island, April–June 2025, **measured** [6, PDF p. 6] | 1.80 | 0.56 |
| Deer Island, August 2017, **measured** [11, PDF p. 3] | 2.50 | 0.42 |
| Ontario guide, nitrified effluent [12, Table 14-1] | 1–6 | At least about 0.5 after 30 min |
| Illinois design rule, nitrified effluent [1, PDF p. 67] | Above 6 | – |
| Chicago study, usual range [10, PDF p. 25] | – | 1–3 |
| **Reference case** | **3.0 (ASSUMED)** | **1.0 (ASSUMED)** |

The Illinois figure sizes the equipment. It is not what a plant uses on an average day. Deer Island discharges to the sea
under different bacteria limits, so its doses are a check and not proof for our standard. **Calumet's operating dose is
OPEN.**

**Bisulfite demand is 1.468 kg NaHSO₃ per kg Cl₂** (*calculated*, 104.06 ÷ 70.90). The Ontario guide gives 1.46
[12, Table 14-2]. We add the 10% excess that both [1] and [12] name.

**Real plants often add more.** In a survey of large Bay Area plants for 2018–2019, stated total doses ran from 2 to
39 mg/L, with 0.5 to 13 mg/L of that in excess [2, Table 3]. Our reference dose is only 1.6 mg/L.

## Screening balance per 1,000 m³

**ASSUMED inputs:** bleach with 13 wt% available chlorine and 0.5 wt% NaOH, as in `sodium-hypochlorite-1`. A 5% loss of
strength in storage. Bisulfite solution of 38 wt%. One mg/L equals 1 kg per 1,000 m³.

The 5% loss fits the week of storage planned at Calumet [1, PDF p. 68]. At the 60-day half-life quoted for strong bleach
[10, PDF p. 16], one week costs 7.8% at most (*calculated*).

| Step | Arithmetic | Result, kg |
| --- | --- | ---: |
| Chlorine dosed | 3.0 mg/L | 3.00 |
| Chlorine purchased | 3.00 ÷ 0.95 | 3.16 |
| **Bleach purchased** | 3.158 ÷ 0.13 | **24.3** |
| Bisulfite for the residual | 1.0 × 1.468 | 1.47 |
| Bisulfite with 10% excess | 1.468 × 1.10 | 1.61 |
| **Bisulfite solution purchased** | 1.614 ÷ 0.38 | **4.2** |

**Salts leaving with the water** (*calculated*). We assume that all chlorine ends as chloride and all bisulfite as sulfate.

| Added to the effluent | Arithmetic | kg |
| --- | --- | ---: |
| Chloride | All chlorine in the purchased bleach, including the salt formed when it was made | 3.16 |
| Sulfate | 1.614 × 96.06 ÷ 104.06 | 1.49 |
| Sodium | 2.05 as hypochlorite and salt, 0.07 as caustic, 0.36 as bisulfite | 2.47 |

The chemicals add about 7 mg/L of dissolved salts and 29 kg of liquid to 1,000 m³ of water. Oxidising the excess
bisulfite takes 0.02 kg of oxygen (0.147 × 16 ÷ 104.06), which is negligible. At 10 mg/L of excess it would take 1.5 mg/L
of dissolved oxygen, which is not.

### Range

| Case | Dose, mg/L | Residual, mg/L | Bleach, kg | Bisulfite solution, kg |
| --- | ---: | ---: | ---: | ---: |
| Low, Deer Island in spring 2025 | 1.80 | 0.56 | 14.6 | 2.4 |
| **Reference** | **3.0** | **1.0** | **24.3** | **4.2** |
| High, Illinois design dose with top residual | 6.0 | 3.0 | 48.6 | 12.7 |

At Calumet's average design flow, the 275-day season treats 281 million m³. The reference case would then need about
6,800 t of bleach a year (*calculated*, not a reported figure).

### Electricity

| Use | Arithmetic, all inputs **ASSUMED** | kWh |
| --- | --- | ---: |
| Mixing, two points | Velocity gradient 500 s⁻¹ for 3 s each, 1 mPa·s, 60% efficiency | 0.7 |
| Head loss through the basin | 0.3 m, 70% pump efficiency | 1.2 |
| Dosing pumps | Less than 0.03 m³ of liquid | Below 0.05 |
| **Total** | | **About 2** |

**Published figures are far higher, and we cannot explain the gap.** A US Department of Energy tip sheet gives 60–250 kWh
per million gallons for chlorine systems, or 16–66 kWh per 1,000 m³ [13, p. 2]. It does not say what this includes.
**Treat electricity as OPEN** until a plant meter settles it.

The same sheet gives 26–66 kWh per 1,000 m³ for low-pressure UV and 122–148 for medium-pressure UV (*converted*).
Making the 3.0 kg of chlorine on site would take about 23 kWh and 12 kg of salt, at the 3.5 kWh and 4.11 lb per lb of
chlorine measured in [8].

## By-products

- **Trihalomethanes and other chlorinated organics: OPEN.** We found no openly readable plant data for this water.
- **Nitrification matters.** Oxidising 0.21 mg/L of ammonia nitrogen to nitrogen gas takes 1.59 mg/L of chlorine in theory
  (*calculated*, 1.5 mol Cl₂ per mol N: 0.21 × 1.5 × 70.90 ÷ 14.007). The reference dose of 3.0 mg/L is 1.41 mg/L higher.
  Free chlorine is therefore possible but not shown, because organics, nitrite and other substances also use chlorine and
  **their demand is OPEN**. The split of the residual between free chlorine and chloramines is **OPEN** too. It matters
  because free chlorine tends to form more trihalomethanes than chloramines do (general chemistry, no plant source read).
  Effluent with more ammonia needs its own case.
- **Chlorate: OPEN.** It forms as bleach ages, and more so in strong solutions [14]. Bisulfite dosing should not be
  credited with removing it.
- **Residual chlorine** is toxic to aquatic life. Failures happen: Bay Area sewage plants had 32 violations in 2014–2019
  [2, Table 1].

## Before opening a folder

**Keep P3.** The chemistry is simple and the route is proven at scale, but the result depends almost entirely on dose. A
folder built now would rest on assumed inputs. It would add a use for `sodium-hypochlorite-1`.

| Needed | Why |
| --- | --- |
| One season of flow, bleach, bisulfite and residual data from one plant, ideally Calumet | Replaces both assumed doses |
| Bacteria counts before and after, for the same days | Proves the service was delivered |
| Separate power meter for mixing, dosing and basin | Settles the gap in electricity |
| Trihalomethanes, haloacetic acids, nitrosamines and chlorate in the final effluent | Needed for toxicity results |
| Bisulfite supply | `sodium-bisulfite` is a registered chemical, but no library process makes it for sale |
| The same data set for a UV plant, ideally O'Brien | Allows a fair comparison on one standard |

## Source register

All were read in part, at the places cited. Numbers are restated in our own form.

1. Metropolitan Water Reclamation District of Greater Chicago (MWRD),
   [Moving Towards Disinfection](https://mwrd.org/sites/default/files/documents/seminar_series-11-22-2013_Moving_Towards_Effluent_Disinfection.pdf),
   seminar slides, 22 November 2013. Design figures from before start-up.
2. San Francisco Bay Regional Water Quality Control Board,
   [draft staff report on chlorine objectives](https://www.waterboards.ca.gov/sanfranciscobay/board_info/agendas/2020/November/6_AttachC.pdf),
   18 November 2020.
3. US EPA, [Recreational Water Quality Criteria](https://www.epa.gov/sites/default/files/2015-10/documents/rwqc2012.pdf), 2012.
4. [Regulation (EU) 2020/741](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32020R0741) on water reuse.
5. MWRD, [press release on the Calumet disinfection facility](https://mwrd.org/sites/default/files/documents/15_0716_Calumet_Disinfection_Ribbon_Cutting_PR_public.pdf),
   17 July 2015. It states an average of 354 MGD, against 270 MGD in [1]. We use [1] because it is the design basis.
6. Massachusetts Water Resources Authority (MWRA),
   [quarterly report, fourth quarter of fiscal year 2025](https://www.mwra.com/media/file/q4fy2025).
7. US EPA, [Ozone Disinfection fact sheet](https://19january2021snapshot.epa.gov/sites/static/files/2015-06/documents/ozon.pdf),
   EPA 832-F-99-063, 1999.
8. US EPA and NSF, [verification statement for the ClorTec T-12](https://archive.epa.gov/nrmrl/archive-etv/web/pdf/02_vs_exceltec.pdf).
   The test ran in 2000.
9. US EPA, [Peracetic Acid fact sheet](https://www.epa.gov/sites/default/files/2019-08/documents/disinfection_-_paa_fact_sheet_-_2012.pdf),
   EPA 832-F-12-030, 2012.
10. MWRD, [disinfection study, technical memorandum TM-1WQ](https://mwrd.org/sites/default/files/documents/Effluent_Disinfection_Report_Technology_and_Probable_Cost.pdf),
    26 August 2005.
11. MWRA, [Deer Island operations report, August 2017](https://www.mwra.com/media/file/201708diyn.pdf).
12. Ontario, [Design Guidelines for Sewage Works, chapter 14](https://ontario.ca/document/design-guidelines-sewage-works/disinfection-and-supplement-treatment-processes).
    Crown copyright, facts only.
13. US Department of Energy, [Wastewater Tipsheet 5](https://industrialapplications.lbl.gov/sites/default/files/2023-08/Tipsheet%205%20-%20UV%20Disinfection%20-%20Final.pdf),
    December 2021. Its energy figures come from a secondary source.
14. Australian Drinking Water Guidelines,
    [Sodium hypochlorite](https://guidelines.nhmrc.gov.au/australian-drinking-water-guidelines/part-5/treatment-chemicals/sodium-hypochlorite.md).
15. Argonne National Laboratory,
    [microbiome report on the Chicago Area Waterway System](https://publications.anl.gov/anlpubs/2018/12/148882.pdf), 2018.

**Not reached, so OPEN:** a US survey of by-products in chlorinated wastewater (Arizona State University page), a study
of the Calumet effluent in *FEMS Microbes*, a NYSERDA report on UV disinfection, and the Tennessee and Rhode Island state
documents on wastewater chlorine. The sites refused or dropped the request. EPA's 1999 chlorine and dechlorination fact
sheets were not found at the addresses tried. A second copy of [2] on another state site was refused. We read the copy the
Water Board publishes itself.

**Encyclopedia records:** [Kirk-Othmer](https://doi.org/10.1002/0471238961), Disinfection, and
[Ullmann, Photochemistry](https://doi.org/10.1002/14356007.a19_573.pub2). Titles and the issue's scope notes only. No
values were taken from them.
