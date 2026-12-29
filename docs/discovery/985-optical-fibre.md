# Optical fibre manufacture

[Issue #985](https://github.com/ChemE-as-Code/process-library/issues/985) · Discovery brief · **Unreviewed. Calculation maturity is not assessed.**

## Product and route choice

Use proof-tested single-mode silica fibre wound on reels. The commercial dimensional benchmark is Corning SMF-28 Ultra with **125 µm glass and 242 µm coated diameter** (S1, p. 2, nominal dimensions). The calculation covers **1,000 accepted fibre-km** across reels (ASSUMED reporting basis). Reel tare is excluded. The recipe below is a screening case. Its optical performance and deployment for this particular grade are OPEN.

| Preform option | Evidence of scale | Consequence for the boundary |
| --- | --- | --- |
| Outside vapour deposition (OVD) | YOFC reports mass production (S2). Corning describes its production sequence (S3). | Build successive soot layers on a rotating target. Both core and cladding can enter the balance as vapours (S4, Fig. 3-1). |
| Vapour axial deposition (VAD) | Mass production (S2) | Grow soot axially. For the core rod described by YOFC, specify the subsequent overcladding separately. |
| Modified chemical vapour deposition (MCVD) | Commercial manufacture by AT&T and licensees (S4, pp. 3-2 to 3-4) | Deposit inside a tube and collapse it. Include substrate glass. |
| Plasma chemical vapour deposition (PCVD) | Mass production (S2) | Microwave deposition inside quartz tubing requires tube supply and plasma power. |
| Rod-in-tube with purchased cladding | Demonstrated scale OPEN in this review | ASSUMED alternative assembly step. Count purchased tube mass and reduce the oxide made on site accordingly. |

UNIDO reports historical production deposition rates of 1–4 g/min for both OVD and VAD, 0.5–1 g/min for MCVD and 0.5 g/min for PCVD (S11, Table 4.1, production entries only). These rates measure glass deposition, not accepted fibre output. Route-specific annual throughput is OPEN. Select **OVD** because S4 identifies the chloride feeds and S3 follows the same deposition method through drawing. This permits a common silicon balance without an unknown purchased cladding fraction.

## Factory boundary

- Receive purified fibre-grade SiCl4 and GeCl4, vaporise and meter with oxygen. Use an oxyhydrogen flame (S5) to deposit Ge-doped core soot and then silica cladding on a removable mandrel. Remove the mandrel, dehydrate in helium with chlorine and oxygen, sinter and close the bore. The clear preform stays inside the boundary.
- Draw in a furnace under diameter feedback, apply acrylate resin, UV cure, wind, proof-test and rewind accepted lengths (S1, S3, S4 pp. 3-6 to 3-7). Separate glass ends and coated rejects.
- Include gas collection and wet scrubbing (ASSUMED). Route HCl, entrained oxide, any residual chlorides and dryer exhaust to treatment. Water and alkali enter. Treated vent gas, chloride liquor and oxide sludge leave. Scrubber chemistry, removal fractions and germanium recovery are OPEN. No recovery credit.
- Exclude upstream chemical purification and production, reel manufacture, buffering, cabling and installation.

## Calculated mass balance

All scenario inputs below are **ASSUMED** unless sourced. They illustrate sensitivity to yield and do not estimate a particular factory. Use bulk densities of 2,200 kg/m³ for glass and 1,100 kg/m³ for cured coating. Treat the cross-section as concentric cylinders of constant diameter.

- Calculated glass mass G = π/4 × (125 × 10⁻⁶ m)² × 10⁶ m × 2,200 kg/m³ = **26.998062 kg**, or **37.0397 fibre-km/kg glass**.
- Calculated coating/glass ratio r = ((242/125)² − 1) × 1,100/2,200 = 1.374048. Thus a fibre-km carries 0.026998 kg glass and 0.037097 kg coating (calculated). The related candidate `glass-optical-fibre` in `lci/open/coverage/candidates.yaml` uses kg. Confirm whether its mass includes coating before mapping.
- ASSUMED proof acceptance p = 0.99 by length, draw yield d = 0.95 by glass mass before coating, and oxide collection e = 0.50 for both elements. S11, Table 4.1 gives this historical OVD efficiency for silica. Applying it to germania and to this grade is ASSUMED. Assume complete conversion, no consolidation loss and no coating loss except rejected fibre. For accepted glass G, draw G/p into coated fibre from G/(pd) preform. Form F = G/(pde) oxide. Missed soot is F(1 − e), bare scrap G(1 − d)/(pd), proof rejects G(1/p − 1) glass plus r times that much resin. Feed rG/p resin.
- ASSUMED average GeO2 mass fraction w = 0.001 across the glass, concentrated in the core. For M = Si or Ge, the calculated net flame reaction is `MCl4 + 2 H2 + O2 → MO2 + 4 HCl` (water formed by combustion cancels against hydrolysis). Excess combustion and carrier flows are excluded.
- Use S6 atomic masses numerically in kg/kmol, Si 28.0855, Ge 72.64, Cl 35.453, O 15.9994 and H 1.00794. Calculated kmol a = F(1 − w)/60.0843 for Si and b = Fw/104.6388 for Ge. Multiply a and b by 169.8975 and 214.452 respectively for chloride kg. Multiply (a + b) by 4.03176, 31.9988 and 145.84376 for H2, O2 and HCl kg respectively.

Calculated kg, rounded independently. The balance stops at the scrubber inlet for waste gas. The gas rows represent reaction requirements only.

| Stream | Per 1,000 fibre-km | Per kg accepted glass |
| --- | ---: | ---: |
| In · SiCl4 | 162.179238 | 6.007070 |
| In · GeCl4 | 0.117663 | 0.004358 |
| In · H2 | 3.850814 | 0.142633 |
| In · O2 | 30.562685 | 1.132033 |
| In · resin | 37.471346 | 1.387927 |
| Out · HCl to treatment | 139.298254 | 5.159565 |
| Out · missed soot | 28.706073 | 1.063264 |
| Out · draw scrap | 1.435304 | 0.053163 |
| Out · proof scrap, glass | 0.272708 | 0.010101 |
| Out · proof scrap, coating | 0.374713 | 0.013879 |
| Sold · SiO2 | 26.971064 | 0.999000 |
| Sold · GeO2 | 0.026998 | 0.001000 |
| Sold · coating | 37.096633 | 1.374048 |
| Total each way before rounding | 234.181746 | 8.674021 |

Calculated residual is zero before rounding for these streams. The whole-site residual is OPEN. At fixed saleable length, halving collection doubles both chloride demand and acid generation while leaving coating demand unchanged.

**Precursor check.** The [silicon tetrachloride brief](1695-silicon-tetrachloride.md#balance-per-tonne-of-sicl4) reports 165.308 kg Si and 834.692 kg Cl per tonne of product. Calculated from S6, 1,000 × 28.0855/169.8975 and its complement agree to the displayed precision. Here the SiCl4 delivers 26.809606 kg Si and 135.369632 kg Cl per 1,000 fibre-km (calculated). Upstream impurity chlorination is excluded. GeCl4 adds separate chlorine to HCl, and dryer chlorine is additional. Optical purity at the upstream gate remains OPEN.

## Utilities, hazards and priority

S5, Example 1, dehydration table for preform 4, reports helium at 15 L/min, chlorine at 0.2 L/min and oxygen at 0.4 L/min. These are patent test flows. Accepted length per run and plant gas recovery are OPEN. S12 gives a conventional draw furnace estimate of 0.5 kWh per gross fibre-km at 2,700 m/min with a 150 mm preform. Applying that vendor example to the coated length gives 0.5 × 1,000/p = 505 kWh (calculated, excluding start-up and scrap before coating). Site electricity for consolidation, draw and UV cure, actual burner H2 and O2, auxiliary fuel, helium makeup and dryer Cl2 per fibre-km are OPEN.

Keep chlorosilanes dry to prevent heat and corrosive HCl release on contact with moisture (S7). Assess toxic chlorine leaks and isolate chlorine from hydrogen (S8). Hydrogen leaks can ignite readily (S9). Include leak detection, ventilation and flame safeguards in design review. Prevent skin contact with sensitising uncured acrylates (S10) and shield the UV source.

**Retain P3.** First obtain paired chloride feeds and consolidated glass weights by layer, including Ge losses. Then match preform weights to accepted lengths, coating purchases, metered utilities and scrubber discharges over the same runs. Those measurements would replace the assumptions driving acid load and distinguish saleable output from gross draw.

## Source register

Reuse terms apply to each entry. Vendor and patent publications are cited for factual observations only, with no redistribution rights assumed. US agency sources are used for facts only, excluding any third-party material. All arithmetic and wording here are original.

| ID | Source and locator | Use and reuse |
| --- | --- | --- |
| S1 | [Corning SMF-28 Ultra, PI-1424-AEN](https://aselcom.com/Anexos%20PS/Folletos/PI-1424-AEN.pdf), p. 2 | Dimensions and proof testing, vendor |
| S2 | [YOFC, Optical Fibre Preform](https://en.yofc.com/list/456.html), introduction and PCVD, VAD and OVD sections | Deployment and process variants, vendor |
| S3 | [Corning, Manufacturing Excellence](https://www.corning.com/optical-communications/emea/en/home/products/fiber/manufacturing-excellence.html), laydown through draw | Industrial sequence, vendor |
| S4 | [USITC publication 2054](https://www.usitc.gov/publications/332/pub2054.pdf), chapter 3, Figs. 3-1 and 3-2 and drawing discussion | Feed, commercial routes and coating, US agency |
| S5 | [US4664690A](https://patents.google.com/patent/US4664690A/en), abstract and Example 1 | Flame hydrolysis and dehydration, patent |
| S6 | [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/), elements.periodic_table, MW fields | Atomic masses, MIT package, facts only |
| S7 | [NOAA CAMEO, chlorosilanes](https://cameochemicals.noaa.gov/report?key=RG55), reactivity | Moisture hazards, US agency |
| S8 | [NIOSH, chlorine](https://www.cdc.gov/niosh/ershdb/emergencyresponsecard_29750024.html), chemical dangers and exposure | Toxicity and incompatibility, US agency |
| S9 | [DOE, Is hydrogen safe?](https://www.energy.gov/cmei/fuels/hydrogen-safe), fuel properties | Ignition, US agency |
| S10 | [NIOSH HETA-92-0357-2404](https://www.cdc.gov/niosh/hhe/reports/pdfs/1992-0357-2404.pdf), PDF p. 5 | Acrylate hazard by analogy to UV inks, US agency |
| S11 | [UNIDO, Optical Fibre Production](https://downloads.unido.org/ot/47/94/4794394/10001-15000_13937.pdf#page=105), Table 4.1 and note 1 | Production rates and silica capture, factual use only, no redistribution rights assumed |
| S12 | [Rosendahl Nextrom, draw furnace energy](https://rosendahlnextrom.com/fiber/news/how-a-fiber-draw-furnace-can-cut-your-energy-costs-in-half/), conventional furnace example at 2,700 m/min | Draw electricity benchmark, vendor |

Internal references are the linked precursor balance and candidate record (repository data, CC BY 4.0). Neither encyclopedia chapter supplied data.
