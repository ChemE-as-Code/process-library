# Thin-film deposition: aluminium-metallised polypropylene film

[Issue #1367](https://github.com/ChemE-as-Code/process-library/issues/1367) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity is not assessed.

Thin-film deposition is a technique, not a product. **Recommendation: model one product made with it, 20 µm biaxially oriented polypropylene (BOPP) packaging film with 45 nm of aluminium, coated roll to roll by thermal evaporation in vacuum.** The plant buys plain film and aluminium wire and sells metallised rolls.

Results per 1,000 m² of accepted film (*calculated*):

- **The coating weighs 121.5 g**, on 18.1 kg of film.
- **It takes about 248 g of aluminium wire.** Roughly half the vapour misses the film. The 50% collection used here is ASSUMED from trade papers, and 30–65% gives 413–191 g.
- **Electricity is about 2.4–6.9 kWh**, from machine brochure data. No metered plant value is used.
- **The route is commercial**, but no operating plant has been found that publishes its material balance.

**ASSUMED** marks our own choices, *calculated* marks results of the [script](#calculation-script), and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register).

## Product and functional unit

| Item | Reference | Basis |
| --- | --- | --- |
| Substrate | Coextruded BOPP, 20 µm, one side heat-sealable | [3, p. 1–2] |
| Mass of finished film | 18.2 g/m² | [3, p. 2] |
| Deposited material | Aluminium, one side | [3, p. 1] |
| Optical density | 2.0, so about 1% of light passes | [3, p. 2] |
| Aluminium thickness | **45 nm** | Middle of the 40–50 nm that a research project gives for optical density 2.0 [4, p. 14]. Measured on polyester film |
| Coating evenness | Within ±5% in optical density | Machine maker's figure [1, p. 7] |
| Oxygen transmission | 80 cm³/m² per day at 23 °C, dry | [3, p. 2]. The machine maker quotes below 40 for 20 µm film [1, p. 7] |
| Water vapour transmission | 0.50 g/m² per day at 38 °C, 90% humidity | [3, p. 2] |

These are typical values, not acceptance limits. Limits for pinholes and adhesion are **OPEN**.

**Functional unit: 1,000 m² of accepted metallised film, coated on one side, on the mill roll at the plant gate.**

- **Inside:** loading, pump-down, evaporation, film cooling, winding, venting, shield cleaning, inspection, rejects, and collection of stray aluminium.
- **Outside, upstream:** making the plain film, including its surface treatment, and making the wire. The [polymer film brief](996-polymer-film.md) covers a similar film and leaves metallising out.
- **Outside, downstream:** slitting, printing, lamination and end of life.

## Why this product

| Product | Decision | Reason |
| --- | --- | --- |
| **Aluminium on BOPP film, evaporated** | **Selected** | One metal, one substrate, sold by area. Machine power, speed and output are published |
| Low-emissivity silver stack on glass, sputtered | Second case | The [vapour deposition brief](1302-chemical-vapor-deposition.md) points here for it. It has several layers and materials, and our short search found no line inventory |
| Fluorine-doped tin oxide on glass | Not selected | Covered by the same brief |
| Solar cell layers | Not selected | See [thin-film PV](1660-thin-film-pv-modules.md) |
| Electroplated and electroless films | Not selected | Wet baths, tracked in [#1335](https://github.com/ChemE-as-Code/process-library/issues/1335) and [#1334](https://github.com/ChemE-as-Code/process-library/issues/1334) |

## Deployment evidence

| Evidence | What it shows | Limit |
| --- | --- | --- |
| An Indian film maker started its fourth metalliser, 2.85 m wide, taking metallised capacity from 15,000 to 22,500 t/a [5] | Commercial scale | Trade press, 2018. Its other new line makes cast film, so the BOPP share is **OPEN** |
| Another Indian maker has run three metallisers for three years and ordered a fourth [6] | Commercial use by a BOPP producer | Supplier's news page. Tonnage **OPEN** |
| Metallised BOPP is on sale with a data sheet [3] | The product exists as specified | Says nothing about the plant |
| Brochures for machines up to 3.65 m wide [1], [2] | Rated speed, power and output | Supplier ratings, not operating data |

This verifies that vacuum metallising is deployed. It does not verify that any of these plants runs at the conditions below.

### Route options

| Route | Collection on the film | Decision |
| --- | --- | --- |
| **Resistance-heated ceramic boats, film on a cooled drum** | More than 50% claimed for a good design in 1991 [7, p. 124]; "often < 50%" in 2004 [8, p. 616]; at most 65% with a 500 mm drum [9, p. 480] | **Selected** |
| Electron beam | Less than 30% [7, p. 124] | Variant for other materials |
| Boats, film spanning freely without a drum | 75% claimed [9, p. 480] | Not selected: poorly suited to thin film [9, p. 480] |

## Process steps

The base machine is 2.6 m wide [1, p. 7].

| Step | Condition | Source |
| --- | --- | --- |
| 1. Load roll and wire, close the chamber | Roll 1.0 m in diameter on a 152 mm core | [1, p. 7], [3, p. 2] |
| 2. Pump down | Screw pumps and diffusion pumps. Time **OPEN** | [1, p. 5] |
| 3. Heat boats and feed wire | Boats of titanium diboride and boron nitride, about 100 mm apart; hot spot 1,715–1,781 °C in one test | [10, col. 5], [1, p. 4] |
| 4. Coat the moving film on a cooled drum | 860 m/min at optical density 2.2, 1–5 × 10⁻⁴ torr, drum down to −20 °C | [1, p. 5], [11, pp. 4–5] |
| 5. Measure optical density, adjust each wire feed | In line | [7, pp. 124–126] |
| 6. Rewind, vent, unload | Time **OPEN** | |
| 7. Clean shields and shutter | Every 300,000 ft (91 km) of film | [7, p. 128] |
| 8. Replace boats | Every 1,800,000 ft (549 km) | [7, p. 128] |

A plasma treatment of the film before or after coating is offered as an option [1, p. 8]. It is left out of the reference, and its gas and power are **OPEN**.

**Why the drum is cooled.** The condensing metal releases about 1.6 kJ/m². Without cooling this would warm the film by about 47 K (*calculated*, film heat capacity of 1.9 kJ/(kg K) ASSUMED). Radiation from the boats adds to that.

## Deposited mass and wire use

**Deposited mass.** 45 × 10⁻⁹ m × 2,700 kg/m³ × 1,000 m² = 0.1215 kg = **121.5 g**. NIST lists 2.699 g/cm³ for bulk aluminium [15], rounded here to 2,700 kg/m³. That the thin film has the bulk density is ASSUMED.

*Check.* A 1991 industry paper says 1 kg of aluminium covers 9,200 m² [12, p. 86]. That is 109 g per 1,000 m², or 40 nm (*calculated*). It agrees with the thickness range, so it appears to count metal on the film and not wire bought.

**Gross use.** Two ASSUMED values are needed: 50% of the vapour is collected, and 2% of coated film is rejected.

- Coated area: 1,000 / 0.98 = 1,020.4 m².
- Aluminium on it: 121.5 × 1.0204 = 124.0 g.
- Wire: 124.0 / 0.50 = **248.0 g**.

So 49% of the wire leaves on accepted film. Collection counts every loss inside the chamber. Uncoated film edges are ignored, and their width is **OPEN**.

| Wire, g per 1,000 m² (*calculated*) | 30% collected | 50% | 65% |
| --- | ---: | ---: | ---: |
| 40 nm (108 g on the film) | 367 | 220 | 170 |
| **45 nm (121.5 g)** | 413 | **248** | 191 |
| 50 nm (135 g) | 459 | 276 | 212 |

A machine maker claims up to 16% better collection from a larger drum [2, p. 4]. It gives no starting value, so the claim cannot be used here.

## Material balance

Each roll holds 38.4 km of film (*calculated* from its diameter). Of this, 400 m is ASSUMED to pass uncoated: another machine of the same maker claims less than that per roll [2, p. 5].

| Per 1,000 m² accepted, *calculated* | Film, kg | Aluminium, g |
| --- | ---: | ---: |
| **In: plain film (1,031.2 m²) and wire** | **18.642** | **248.0** |
| Out: **accepted product** | **18.078** | **121.5** |
| Out: rejected coated film | 0.369 | 2.5 |
| Out: uncoated film at start and stop | 0.194 | 0 |
| Out: stray aluminium on shields and walls | 0 | 124.0 |
| **Total out** | **18.641** | **248.0** |

The outputs close by construction; the 1 g film difference is rounding. The balance checks the arithmetic, not a plant.

| Other flow | Amount | Status |
| --- | --- | --- |
| Boats | About 18 pieces per million m² coated | *Calculated* for 26 boats (ASSUMED from the spacing) replaced every 549 km. Mass per boat **OPEN** |
| Process or carrier gas | None in the reference | Evaporation needs none. Gas for film cooling [11, p. 4] is **OPEN** |
| Cooling water, circulating | 1.4 m³ | *Calculated* from 107 m³/h [1, p. 7]. Make-up water **OPEN** |
| Pump oil, cleaning agents, compressed air | **OPEN** | |

**Exhaust.** No reaction gas is formed. Our judgement is that the pump exhaust needs an oil-mist filter and the cleaning area needs dust extraction.

**Recovery.** Stray aluminium has to be cleaned off the shields [7, p. 126]. We assume it is sold as scrap, about 12 kg per roll. Its oxide content and real fate are **OPEN**. Rejected and uncoated film is also ASSUMED sold for recycling. Under the [system model, section 3](../system-model.md#3-wastes-recyclables-and-energy-recovery), both leave without burden and earn no credit.

## Energy

The brochure gives an average power of 308 kW for the 2.6 m machine, an output of 6,500 t/a and a separate speed claim [1, pp. 5 and 7]. It does not say what the average covers.

| Reading of the data | kWh per 1,000 m² | Basis |
| --- | ---: | --- |
| Coating time only | **2.4** | 44.6 min per roll at 860 m/min |
| With 30 min between rolls | **4.0** | 30 min ASSUMED. 15 min gives 3.2 and 60 min gives 5.5 |
| From annual output | **6.9** | 8,000 h/a and 18.2 g/m² film ASSUMED; 6,000 h/a gives 5.2 |
| Physical minimum: heat and evaporate the wire | 0.92 | *Calculated* at 1,500 °C from NIST data [13]: 3.7 kWh/kg |
| Industry average, 1991 | 25.6 | 92 kJ/m² [12, p. 86]. Its boundary is not given, and the 9 nm film stated there does not fit the 30–40 nm on its p. 83 |

**Use 4.0 kWh for screening, with 2.4–6.9 as the range.** The 1991 value is not used, because it may include upstream energy.

*Check.* At full speed the machine would evaporate 32.6 kg/h of aluminium, which needs 121 kW (*calculated*). That fits within 308 kW and leaves the rest for boat radiation, pumps, chillers and drives.

*Warning.* The same case needs about 21 g/min from each boat. The only measured rate we found is 9 g/min, in a short plume test [11, p. 6]. So the speed, thickness and 50% collection may not hold together. Ask for a run sheet before fixing them.

A 2026 life cycle study covers this same process with mostly industrial data [14]. We could only read its abstract, which says the machine is the largest energy user, while raw materials and transport cause half of the climate impact. **It is the best lead for replacing our energy and wire estimates.**

## Links to the library

| Item | Entry | Fit |
| --- | --- | --- |
| Plain film | `polypropylene-film-biaxially-oriented` in `lci/open/plastics-conversion.yaml` | Usable for screening. The [film brief](996-polymer-film.md) suggests its energy is too high |
| Wire | `aluminium` in `lci/mappings.yaml` | Primary ingot. Wire drawing is a **gap** |
| Electricity, cooling water | `electricity`, `cooling-water` | Direct. The library counts cooling water as heat rejected, in kWh, not as a flow |
| Boats | [Titanium diboride](1467-titanium-diboride.md) and [boron nitride](747-boron-nitride.md) briefs | Powders only. Boat making is a **gap** |
| Scrap film and metal | `material-recovery` exclusion | Direct |

By mass, film outweighs wire 75 to 1. The film data and the reject rate therefore matter as much as the coating step.

## Hazards to design for

Our judgement, to be checked in a design: fine aluminium dust during shield cleaning can burn or explode and gives off hydrogen with water. Other hazards are molten aluminium, high electrical currents, vacuum implosion, entry into the chamber, and heavy rolls.

## Open data, in order of effect

1. Metered electricity per roll, split into pump-down, coating and standby.
2. Wire bought and film area sold over the same period, which gives the true utilisation.
3. Reject rate, edge width and time between rolls.
4. Aluminium thickness on BOPP at optical density 2.0, and the film's real density.
5. Boat mass and life, and the fate of stray aluminium.
6. Cooling-water make-up, film-cooling gas and pump oil.

**Next step:** ask a metalliser operator for items 1 and 2, or ask the authors of [14] for their inventory. Without them, an entry would remain a screening estimate.

## Source register

All sources were read on 2026-12-31. Only facts are used; no text, table or figure is copied. Page numbers for [7], [8], [9] and [12] are the printed ones; for the others they are PDF pages.

| No. | Source | What was read |
| --- | --- | --- |
| 1 | Bobst 2023, [VISION K5 HS metalliser brochure](https://www.hellopro.fr//documentation/pdf_prod/7/6/4/2404518_feee448628586b4ff2815ad9dff7313a_15395467.pdf) | Whole text. Supplier data, marked not binding |
| 2 | Bobst 2022, [EXPERT K5 metalliser brochure](https://www.hellopro.fr//documentation/pdf_prod/8/6/4/2404518_4858b5aa6c356003cbd73da9cb72f876_15395468.pdf) | Whole text. Supplier data, marked not binding |
| 3 | Superfilm 2025, [SUPMET 6031 data sheet](https://superfilm.com/media/npzpsj2w/supmet6031-rev-03.pdf) | Whole text |
| 4 | Fraunhofer IVV and partners, [vacuum coating of polymer films](https://cordis.europa.eu/docs/projects/files/BRRT/BRRT985091/57197581-6_en.pdf), public report of EU project BRRT-CT98-5091 | Test sequences 1 and 4 to 6, in part |
| 5 | Packaging Gateway 2018, [Cosmo Films starts new line and metalliser](https://www.packaging-gateway.com/news/cosmo-films-starts-new-cpp-line-metaliser-indian-facility) | Article |
| 6 | Bobst, [Surya Global Flexifilms orders a fourth metalliser](https://www.bobst.com/eu/en/news/surya-global-flexifilms-invests-in-fourth-bobst-metallizer-to-accelerate-production-of-sustainable-bopp-film) | Article |
| 7 | Casey and Broomfield 1991, Society of Vacuum Coaters, [resistive evaporation web coaters](https://www.svc.org/clientuploads/directory/resource_library/91_124.pdf) | Pages 124–128 |
| 8 | Society of Vacuum Coaters 2004, [paper starting on p. 615](https://www.svc.org/clientuploads/directory/resource_library/04_615.pdf), on future web coaters | Pages 616–619, in part |
| 9 | Casey, Ahmed and Ellis 1999, Society of Vacuum Coaters, [free-span vacuum metallising](https://idvac.co.uk/wp-content/uploads/2026/03/Free-Span-Vacuum-Metallising.pdf) | Page 480 |
| 10 | [US 7,319,079 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7319079), container for evaporation of metal | Columns 5–6 |
| 11 | Ahmed, Idvac, [advances in vacuum web metallising](https://idvac.co.uk/wp-content/uploads/2026/03/Advances-in-R2R-vacuum-Metallising.pdf), undated | Pages 1–6, in part |
| 12 | Djubek and Ainscough 1991, Society of Vacuum Coaters, [energy conservation and vacuum metallising](https://www.svc.org/clientuploads/directory/resource_library/91_083.pdf) | Whole text. Written by a metalliser |
| 13 | NIST Chemistry WebBook, [aluminium](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7429905&Mask=7) | Liquid and gas heat data, molar mass |
| 14 | Spence et al. 2026, *Sustainability* 18(14), 7240, [doi:10.3390/su18147240](https://doi.org/10.3390/su18147240) | **Abstract only**, from the Crossref record |
| 15 | NIST, X-Ray Mass Attenuation Coefficients, [Table 1](https://physics.nist.gov/PhysRefData/XrayMassCoef/tab1.html) | Density of aluminium and the table note |

**Not reached or not used:**

- The publisher of [14] refused our identified crawler (HTTP 403). A separate web-reading tool, started at the same time, did return the page. We treat the refusal as the answer, so no value from the full text is used here.
- A thesis on metallised film ([RIT](https://repository.rit.edu/cgi/viewcontent.cgi?article=10034&context=theses)) and a paper comparing thickness methods ([TU Munich](https://mediatum.ub.tum.de/doc/1524484/1524484.pdf)) also refused our requests.
- The Ullmann and Kirk-Othmer chapters named in the issue were not read. No value here comes from them.

## Calculation script

Python 3, standard library only. It prints the balance, sensitivities and energy cases.

```python
from math import pi
t, rho = 45e-9, 2700.0          # m, kg/m3 (bulk [15], ASSUMED for the film)
eta, rej = 0.50, 0.02           # collection, rejected coated film; both ASSUMED
W, v, P, cw = 2.6, 860.0, 308.0, 107.0   # m, m/min, kW, m3/h [1]
D, d, tf, bare = 1.000, 0.152, 20e-6, 400.0  # m; roll [1], core and film [3], bare film [2]
gross, idle = 18.2, 30.0        # g/m2 finished film [3]; min between runs, ASSUMED
L = pi/4*(D**2-d**2)/tf; run = L/v
A = L*W; good = (L-bare)*(1-rej)*W      # m2 per roll in, accepted
dep = t*rho*1e6                         # g per 1,000 m2
coat = 1000/(1-rej); feed = coat*L/(L-bare)
on = dep*coat/1000; wire = on/eta
print(f"roll {L/1000:.1f} km, run {run:.1f} min, area {A:.0f}, accepted {good:.0f} m2, bare {100*bare/L:.2f} %")
print(f"Al on product {dep:.1f} g, coated area {coat:.1f}, on reject {on-dep:.1f}, stray {wire-on:.1f}, wire {wire:.1f} g; overall {100*dep/wire:.1f} %")
sub = gross-dep/1000
print(f"film {sub:.2f} g/m2; in {feed*sub/1000:.3f} kg area {feed:.1f}; good {sub:.3f}; reject {(coat-1000)*sub/1000:.3f}; bare {(feed-coat)*sub/1000:.3f}; Al share {dep/gross/10:.2f} %")
for tt in (40,45,50):
    for c in (.3,.5,.65): print(tt, c, round(tt*2.7,1), round(tt*2.7*coat/1000/c))
print("9200 m2/kg:", round(1e6/9200,1), "g ->", round(1e9/9200/2700,1), "nm")
e = lambda m: P*m/60/good*1000
print(f"kWh/1000 m2: run only {e(run):.2f}; with {idle:.0f} min {e(run+idle):.2f}; at 15 {e(run+15):.2f}; at 60 {e(run+60):.2f}")
ann = 6500e6/gross; print(f"annual {ann/1e6:.0f} Mm2; 8000 h {P*8000/ann*1000:.2f}, 6000 h {P*6000/ann*1000:.2f}; run h {ann/(W*v*60):.0f}")
print("EMA 92 kJ/m2 =", round(92/3.6,1), "kWh/1000 m2")
print(f"circulating water {cw*(run+idle)/60/good*1000:.2f} m3; rise if all power {P*3600/(cw*1000*4.186):.1f} K")
T=1773.15; sh=lambda x,a,b,c,dd,ee,f,h:a*x+b*x*x/2+c*x**3/3+dd*x**4/4-ee/x+f-h
M=26.98154; liq=10.56201+sh(T/1000,31.75104,0,0,0,0,-.945684,10.56201)
gas=329.70+5/2*8.314462e-3*(T-298.15)
print(f"liquid {liq:.1f}, gas {gas:.1f} kJ/mol; {gas/M:.2f} MJ/kg {gas/M/3.6:.2f} kWh/kg; {gas/M/3.6*wire/1000:.2f} kWh/1000 m2")
rate=W*v*dep/eta/1000; print(f"wire at speed {rate:.0f} g/min {rate*.06:.1f} kg/h; vapour power {rate*.06*gas/M/3.6:.0f} kW; per boat at 100 mm {rate/26:.1f} g/min")
q=gas/M*dep/1000; print(f"condensing heat {q:.2f} kJ/m2; film rise {q*1000/(gross*1.9):.0f} K")
b=1.8e6*.3048*W; print(f"boats {26/b*1e6:.1f} per million m2 coated; life {1.8e6/2000/60:.0f} h at 2000 ft/min, {1.8e6*.3048/v/60:.1f} h at 860")
print("stray aluminium per roll, kg:", round((wire-on)/1000*good/1000,1))
```
