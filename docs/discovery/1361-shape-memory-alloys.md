# Shape-memory alloys: superelastic nickel-titanium wire, 0.5 mm

[Issue #1361](https://github.com/ChemE-as-Code/process-library/issues/1361) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity is not assessed.

**Recommendation: worth an entry, as one plant from purchased nickel and titanium to etched wire on spools.** Melt by vacuum induction, remelt in a vacuum arc, forge, hot-roll and cold-draw.

- **The route is commercial.** A 2001 review by a producer says 1,000 kg ingots were made routinely this way [2, p. 2]. Wire of the chosen size and alloy was bought from such ingots for a 2025 study [1].
- **Yield decides the metal demand, and no yield was found.** Our ASSUMED steps give 71% overall, so 1,000 kg of wire takes about 1,411 kg of metal. A range of 60–90% gives 1,667–1,111 kg.
- **The titanium grade matters.** Sponge at the limits of the grade in our titanium brief could use up nearly the whole oxygen allowance and exceed the iron limit of one wire maker (*calculated* below).
- **Energy is weak.** Arc remelting data exist for titanium, not for this alloy. Plant electricity is **OPEN**.

**ASSUMED** marks our own choices, *calculated* marks results of the [script](#calculation-script), and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register).

## Product

| Property | Reference | Basis |
| --- | --- | --- |
| Alloy | Binary Ni-Ti, 50.8 at% Ni, balance Ti | Wire A in [1, Materials and Methods] |
| Same in mass | **55.87 wt% Ni, 44.13 wt% Ti** | *Calculated*. A patent rounds it to 55.8 wt% [4, col. 9] |
| Form | Round wire, 0.5 mm, straightened, on spools | Size from [1]; about 784 km per tonne (*calculated*) |
| Surface | Oxide removed by etching | An offered finish [5, PDF p. 3]; our choice |
| Ingot transformation temperature | Austenite start (A<sub>s</sub>) about −25 °C | [1, Results] |
| Finished wire | Superelastic at room temperature, austenite finish (A<sub>f</sub>) +10 to +18 °C | ASSUMED: the range of one maker's grade whose ingot range, −35 to −10 °C, includes −25 °C [5, PDF p. 2] |

This is the *superelastic* class. Actuator wire, which changes shape on heating, uses less nickel: one maker lists 54.5 and 55.0 wt% [6]. It needs its own composition and finish, but the plant steps are similar.

### Impurities

| Element | One maker's limit for binary wire [5, PDF p. 2] | Upper limits in a fatigue patent [3, col. 2] | Measured in one commercial heat [7, p. 3] |
| --- | ---: | ---: | ---: |
| Carbon, ppm | 500 | 350 | 30 |
| Oxygen, ppm | 500, with nitrogen | 500 | 210 |
| Hydrogen, ppm | 50 | 30 | below 10 |
| Iron, ppm | 500 | 3,000 | **OPEN** |

The maker's sheet quotes its limits as those of ASTM F2063. We did not read the standard, so its current limits are **OPEN**. The measured heat was finished by arc remelting. Its nickel was 56.0–56.1 wt%, slightly above our reference.

### Two consequences for the model

**Composition must be held to hundredths of a percent.** Above 55.0 wt% Ni, one percentage point of nickel moves the transformation temperatures by about 100 °C [2, pp. 1–2]. A window of ±5 °C is then ±0.05 wt%, or 0.5 kg of nickel in a 1,000 kg charge (*calculated*).

**Carbon shifts the alloy too.** It binds titanium as carbide and leaves the rest richer in nickel [8, p. 263]. If 400 ppm of carbon all forms TiC, it takes 0.16 wt% Ti and raises the matrix from 50.8 to 50.89 at% Ni (*calculated*). At the slope above, that is about 11 °C.

## Functional unit and boundary

**Functional unit: 1,000 kg of accepted 0.5 mm wire at the plant gate.** Spools and packing are not counted.

- **Inside:** charge make-up, both melts, ingot conditioning, homogenisation, forging, hot rolling, drawing, annealing, straightening, etching, rinsing, inspection, vacuum pumps, cooling water, fume and acid treatment.
- **Outside, upstream:** nickel and titanium production.
- **Outside, downstream:** all device making. Laser cutting, shape-setting into a part, electropolishing, stents, guidewires, springs and sterilisation are not included.

## Routes and demonstrated scale

| Route | Demonstrated scale | Carbon and oxygen | Decision |
| --- | --- | --- | --- |
| **Vacuum induction melting (VIM), then vacuum arc remelting (VAR)** | **Commercial.** Ingots of 1,000 kg and 355 mm, made routinely [2, p. 2]. Tonnage **OPEN** | The induction melt sets the carbon | **Selected** |
| VAR only, several melts | **Commercial.** Up to five or six melts [9, col. 2]. One maker planned over 800,000 lb/a (363 t/a) of melting by the end of 2026, VAR and plasma together [7, p. 4] | Under 100 ppm C, 200–400 ppm O [4, col. 6] | Main variant |
| Plasma arc melting | **Commercial.** Two heats validated for heart-valve tube [7, p. 3]. Separate tonnage **OPEN** | 35 ppm C, 200 ppm O on average [7, p. 3] | Variant for high-purity wire |
| VIM only, cast and worked | Used for small ingots [9, col. 2]. A 6 mm rod was bought for one study [10]. Tonnage **OPEN** | 200–800 ppm C, 200–400 ppm O [4, col. 6] | Not selected: carbides stay in the final ingot |
| Electron beam melting | **Laboratory.** 2.2 kg ingot [8, p. 265] | 130 ppm C, 640 ppm O [8, Table 1] | Not selected: scale |
| Gas-atomised powder, hot isostatic pressing, rolling | **Experimental** in the 2001 review, which reports 95% density for one case [2, p. 5]. A later patent hot-rolled pressed powder to thin sheet [4, cols. 17–20]. Commercial wire **OPEN** | The patent's powder heats held up to 720 ppm O [4, col. 18] | Not selected: no commercial wire evidence |

**Why VIM and VAR together?** An induction furnace holds the whole charge liquid, so the composition is more uniform from the start. An arc furnace melts only a small pool at a time and needs several melts to become uniform [2, p. 2]. The arc remelt then joins several induction ingots into one large ingot [11]. This route also has the clearest link to our product: the wire in [1] was made this way.

**Its weak point is carbon** from the graphite crucible. Keeping the melt below 1,450 °C holds it to 200–500 ppm [2, p. 2]. The arc-only variant is cleaner and avoids the crucible, but it repeats the remelting energy.

**Market size.** One US maker shipped about 124,000 lb (56 t) of its own melt in 2023 [12]. World output is **OPEN**.

## Process steps

| Step | Condition | Source |
| --- | --- | --- |
| 1. Weigh the charge | Cathode nickel and titanium sponge | Both named as inputs in [4, col. 9] |
| 2. Induction melt in vacuum, cast electrodes | Graphite crucible, below 1,450 °C. Pressure and time **OPEN** | [2, p. 2] |
| 3. Arc remelt into a cooled copper mould | One remelt, 355 mm ingot. Current and melt rate **OPEN** | Size [2, p. 2]; one remelt ASSUMED |
| 4. Turn and crop the ingot | 5 mm off the radius, 5% cropped | ASSUMED |
| 5. Homogenise | **OPEN** for ingots. A laboratory solution anneal used 1,000 °C for 30 min [10]; it is not an ingot cycle | |
| 6. Forge and hot-roll to 6.35 mm | Best near 800 °C. A trade article gives 800–1,000 °C | [2, p. 2], [11]; rod size [1] |
| 7. Cold-draw to 0.5 mm | Anneal after each 30–60% of area reduction. Last pass about 45% | [1] |
| 8. Anneal between passes | 600–800 °C. Time and gas **OPEN** | [2, p. 2], [3, col. 4] |
| 9. Straighten under tension | 500 °C for minutes, then water quench. The study covered 350–550 °C and 3–120 min | 500 °C ASSUMED within [1]; [2, p. 3] also gives about 500 °C |
| 10. Etch and rinse | Hydrofluoric and nitric acid, then water. Bath strength and time **OPEN** | Acid pair ASSUMED |
| 11. Inspect and spool | Transformation temperature, tensile test, surface, diameter | ASSUMED |

**How many anneals?** Drawing from 6.35 to 0.5 mm is a true strain of 5.08, of which 4.49 comes before the last anneal. At 30–60% per cycle this needs 5 to 13 anneals (*calculated*). The model uses **8**, at 43% each. That fits the 40–50% steps described as typical in [3, col. 4].

**Drawing keeps the oxide.** Wire can be drawn with its oxide on, using soap, molybdenum disulfide, graphite or oil as lubricant [2, p. 2]. The model therefore etches only once, at the end. Lubricant use is **OPEN**.

## Metal balance

All step yields are **ASSUMED**. Two follow from geometry: turning 5 mm off the radius of a 355 mm ingot, and etching 2.5 µm off the radius of the wire. Every loss is taken at the nominal alloy composition. Oxygen and carbon pick-up are not counted.

Charge = 1,000 / (0.970 × 0.980 × 0.8972 × 0.920 × 0.970 × 0.9801 × 0.950) = 1,000 / 0.7087 = **1,411.1 kg**.

| kg per 1,000 kg wire, *calculated* | Yield | Ni | Ti | Total |
| --- | ---: | ---: | ---: | ---: |
| **In: nickel and titanium** | | **788.4** | **622.7** | **1,411.1** |
| Out: skull, spatter and crucible residue, VIM | 97.0% | 23.7 | 18.7 | 42.4 |
| Out: electrode stubs and splash, VAR | 98.0% | 15.3 | 12.1 | 27.4 |
| Out: ingot turnings and crops | 89.7% | 77.0 | 60.8 | 137.8 |
| Out: scale, crops and rod shavings, hot work | 92.0% | 53.8 | 42.5 | 96.3 |
| Out: wire ends, breaks and samples | 97.0% | 18.6 | 14.7 | 33.3 |
| Out: dissolved in etching acid | 98.0% | 11.9 | 9.4 | 21.3 |
| Out: rejected wire | 95.0% | 29.4 | 23.2 | 52.6 |
| Out: **accepted wire** | | **558.7** | **441.3** | **1,000.0** |
| **Total out** | **70.9%** | **788.4** | **622.7** | **1,411.1** |

**Residual: 0.0 kg for each element, by construction.** The charge is set from the outputs, so this checks the arithmetic and not a plant. Totals are the sums of the rounded element columns. Real scale is an oxide and may not have the alloy's Ni:Ti ratio, and nickel may evaporate under vacuum. Both are **OPEN**.

### Sensitivity: overall yield

| Overall yield | Metal in, kg | Ni, kg | Ti, kg | Losses, kg |
| ---: | ---: | ---: | ---: | ---: |
| 60% | 1,667 | 931 | 735 | 667 |
| 65% | 1,538 | 860 | 679 | 538 |
| **70.9%, reference** | **1,411** | **788** | **623** | **411** |
| 80% | 1,250 | 698 | 552 | 250 |
| 90% | 1,111 | 621 | 490 | 111 |

The library has one comparison. The [Nb-Ti wire brief](1251-superconducting-materials.md) reports 64–69% of purchased alloy ending up in wire. That is another alloy in a copper matrix, so it supports the order of magnitude only.

**Etching depth matters because the wire is thin.** Removing 1, 2.5, 5 or 10 µm from the radius costs 0.8, 2.0, 4.0 or 7.8% of the wire (*calculated*).

### Scrap

Solid pieces and rejects are 197 kg. Skulls, stubs, turnings and shavings are 180 kg. Scale is 12 kg and dissolved metal 21 kg.

- **Reference:** all metal scrap is sold. Under the [system model, section 3](../system-model.md#3-wastes-recyclables-and-energy-recovery), it leaves without burden and earns no credit.
- **Variant:** clean solid pieces go back to the induction furnace. This stays inside the boundary and lowers the purchase from 1,411 to 1,312 kg at half return, or 1,214 kg at full return (*calculated*).
- **Practice is OPEN.** A 1981 patent allows scrap alloy as feed for its own remelting method [13, col. 2]. Remelting in graphite may add carbon each time.

### Is ordinary titanium sponge pure enough?

The [titanium sponge brief](1163-titanium-sponge.md) uses grade MD 120, with limits of 0.100% oxygen and 0.120% iron. If sponge at those limits supplies all the titanium, it alone brings (*calculated*):

- **441 ppm of oxygen** to the alloy. The wire maker's limit is 500 ppm for oxygen and nitrogen together.
- **530 ppm of iron.** The same maker's limit is 500 ppm.

The commercial heat with 210 ppm of oxygen would need sponge at or below about 480 ppm. So the entry should buy a purer grade than MD 120 at its limits. Which grade melters buy, and at what energy and cost, is **OPEN**.

## Etching acid

ASSUMED reactions, with nitric acid as the oxidant and NO as its only product:

- 3 Ni + 8 HNO₃ → 3 Ni(NO₃)₂ + 2 NO + 4 H₂O
- 3 Ti + 4 HNO₃ + 18 HF → 3 H₂TiF₆ + 4 NO + 8 H₂O

For 21.4 kg of dissolved alloy this takes **51 kg of HNO₃ and 24 kg of HF** (100% basis) and forms 12 kg of NO, 37 kg of nickel nitrate and 32 kg of fluorotitanic acid (*calculated*). These are reaction needs only. Free acid in the spent bath, rinse water and neutralising agent are **OPEN**, and the free acid may be the larger flow.

The spent bath holds dissolved nickel and fluoride. It needs its own treatment and must not be sent to an ordinary wastewater link.

## Energy

**No metered energy for a nickel-titanium melt shop or wire mill was found. Plant use is OPEN.** The table separates calculated minimums from data for titanium.

| Item | kWh per 1,000 kg wire | Basis |
| --- | ---: | --- |
| Induction melt, ideal heat | **454** | *Calculated*, see below |
| Arc remelt, titanium figure 1 | **1,506** | About 1.1 kWh/kg per melt [14], on 1,369 kg |
| Arc remelt, titanium figure 2 | **4,106** | 4,643 Btu/lb (3.0 kWh/kg) for ingot from scrap by arc melting [15, Table A1-1 and p. 24] |
| One reheat to 800 °C for hot work, ideal heat | 146 | *Calculated* |
| Drawing, ideal work | 289 | *Calculated*, mean flow stress of 1,200 MPa ASSUMED |
| Eight anneals at 700 °C, ideal heat | 927 | *Calculated*. Five to 13 anneals give 579–1,506 |

**Melting minimum.** Heating the two elements from 25 °C to liquid at 1,450 °C takes 1,159 kJ/kg, or 0.322 kWh/kg, using NIST heat-content equations [16], [17]. Times 1,411 kg, this is 454 kWh. Both metals melt above 1,450 °C, so the liquid equations are extrapolated below their range.

The figure leaves out the heat released when nickel and titanium combine. That heat is real and useful: a laboratory study found that a charge of pure metals takes significantly less time than ready-made alloy for this reason [18]. So 454 kWh is an upper value for the ideal case. The arc remelt gets no such help. Its minimum needs the alloy's heat of formation, which we did not source (**OPEN**).

**Why the two arc figures differ by 2.7 times.** The first is per melt. The second is an engineering judgement for an ingot step whose number of melts is not stated. Neither includes the induction melt. Use them as a range and not as a plant value.

**What is missing:** vacuum pumps, furnace losses, holding time, cooling water, homogenisation, straightening, ventilation and acid treatment. In our judgement, pumps and small annealing furnaces could exceed the ideal figures.

For scale, the same US study uses 8,036 Btu/lb (5.2 kWh/kg) for turning titanium ingot into mill shapes [15, Table A1-1]. That is a different metal in larger sections. It is not used here.

## Links to the library

| Item | Entry | Fit |
| --- | --- | --- |
| Nickel | `nickel` in `lci/mappings.yaml`; open entry in `lci/open/consumables-w7.yaml` | Usable for screening. Carbon dioxide only, 6.5 kg per kg |
| Titanium | `titanium` in the same two files | Usable for screening. Carbon dioxide only, 8.1 kg per kg. Purity and sponge form are not stated |
| Nickel cathode | [Brief #1194](1194-nickel-metal-and-alloys.md) | Right supplier for the charge. It leaves alloy melting to a separate entry such as this one |
| Titanium sponge | [Brief #1163](1163-titanium-sponge.md) | Right supplier, but see the purity check above |
| Electricity | `electricity` | Direct |
| Etching acids | `hydrogen-fluoride`, `nitric-acid` | Direct. Convert to the stated acid strength |
| Sold scrap | `material-recovery` exclusion | Direct |
| Graphite crucible, copper mould wear, dies, lubricant | No matching entry selected | **Gap**. Amounts **OPEN** |

**The metals probably dominate the climate result, and their figures are uncertain.** With the library's open entries, the charge carries 10.2 t of CO₂ (*calculated*). A 2026 conference abstract quotes up to 16.1 kg of CO₂-equivalent per kg for nickel and 35.7 for titanium [18]. Those would give 34.9 t. The library figures describe a mix of primary and recycled metal, which may explain part of the gap. Settle this before refining the furnace energy.

## Hazards to design for

Our judgement, to be checked in a design: hydrofluoric acid exposure, nitrogen oxides from etching, nickel dust and fume, fires in fine titanium-bearing turnings and grinding dust, and water leaking from a cooled mould onto liquid metal.

## Open data, in order of effect

1. Yield from charge to wire, by step, and what happens to the scrap.
2. Titanium grade bought by melters, and its footprint.
3. Metered electricity for induction melting, arc remelting and annealing.
4. Homogenisation temperature and time for a 355 mm ingot.
5. Depth removed in etching, bath life and spent-acid treatment.
6. Crucible life, vacuum levels, annealing gas and lubricant.
7. Current ASTM F2063 limits, read from the standard.

**Next step:** ask a melter or wire mill for items 1 and 3. Without them, an entry would remain a screening estimate.

## Source register

All sources were read on 2026-12-31. Patents were read as scans from the US patent office with text recognition, so column numbers are given and line numbers are not.

| No. | Source | What was read |
| --- | --- | --- |
| 1 | Robertson et al. 2025, *Shape Memory and Superelasticity* 11, 669, [doi:10.1007/s40830-025-00541-0](https://doi.org/10.1007/s40830-025-00541-0), CC BY 4.0 | Methods and results text |
| 2 | Wu (Memry Corporation) 2001, *Fabrication of Nitinol Materials and Components*, conference paper, [PDF](https://assets.website-files.com/59fcbaf103e295000131288b/5a318e6e4a2f7d0001966c9b_Fabrication_Effects_Nitinol_SMST01.pdf) | Pages 1–5. It is a review; the works it cites were not read |
| 3 | [US 7,455,738 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7455738), long fatigue life nitinol | Columns 1–7, in part |
| 4 | [US 8,475,711 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8475711), processing of nickel-titanium alloys | Columns 5–10 and 14, in part; examples searched for composition and rolling |
| 5 | Fort Wayne Metals, medical grade Nitinol wire, [catalogue sheet](https://cdn.thomasnet.com/ccp/00956637/229312.pdf), undated | Grade, composition and finish lists |
| 6 | Nitinol Devices & Components, [data sheet SM495 and SM500](https://www.spacematdb.com/spacemat/manudatasheets/nitinol.pdf), undated | Whole page. Also the source of the density, 6.5 g/cm³ |
| 7 | Fort Wayne Metals 2026, [technical article](https://fwmetals.com/media/4azckoze/2026-fort-wayne-metals-nitinol-technical-article.pdf) | Whole text. Company statements |
| 8 | Otubo et al. 2004, *Materials Research* 7(2), 263–267, [PDF](https://www.scielo.br/j/mr/a/HXyJY89vBsDL7xw9ZC8XBVr/?format=pdf&lang=en) | Whole text |
| 9 | [US 8,518,144 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8518144), electroslag remelting of Ni-Ti | Columns 1–4 |
| 10 | Rowolt et al. 2021, *Shape Memory and Superelasticity* 7, 541, [doi:10.1007/s40830-021-00356-9](https://doi.org/10.1007/s40830-021-00356-9), CC BY 4.0 | Materials section |
| 11 | Medical Design & Outsourcing 2023, [Nitinol melting](https://www.medicaldesignandoutsourcing.com/medical-nitinol-manufacturing-devices-raw-niti-nickel-titanium-alloy/) | Whole article. Trade press |
| 12 | Medical Design & Outsourcing, [Fort Wayne Metals expands capacity](https://www.medicaldesignandoutsourcing.com/fort-wayne-metals-nitinol-melt-capacity-expands/) | Whole article. Quotes the company |
| 13 | [US 4,282,033](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4282033), melting method for nickel-titanium alloys | Columns 1–3, in part |
| 14 | *Advanced Materials & Processes*, February/March 2018, [p. 25](https://static.asminternational.org/amp/201802/25), titanium ingot melting | That page only |
| 15 | US Department of Energy 2017, [titanium bandwidth study](https://www.energy.gov/sites/prod/files/2017/12/f46/Titanium_bandwidth_study_2017.pdf) | Current-typical energy table and its notes in Appendix A1 |
| 16 | NIST Chemistry WebBook, [nickel](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7440020&Mask=2) | Solid and liquid heat-content equations, molar mass |
| 17 | NIST Chemistry WebBook, [titanium](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7440326&Mask=2) | Solid and liquid heat-content equations, molar mass |
| 18 | Ruhr University Bochum, conference abstract, May 2026, [recycling Ni-Ti by induction melting](https://asm.confex.com/asm/smst26/webprogram/Paper65064.html) | Abstract only |

**Not reached or not read:**

- The full paper behind [18] ([doi:10.1002/adem.202503197](https://doi.org/10.1002/adem.202503197)) refused our request. It reports measured melting energy and is the best lead for item 3.
- A 2026 paper on Ni-Ti powder reuse ([doi:10.3390/su18041843](https://doi.org/10.3390/su18041843)) also refused our request.
- Google Patents returned errors, so patents came from the US patent office instead.
- ASTM F2063 and the Kirk-Othmer chapter named in the issue were not read. No value here comes from them.

## Calculation script

Python 3, standard library only. It prints the balance, sensitivities, acid demand and ideal energies.

```python
from math import log
MN, MT = 58.6934, 47.867                    # g/mol [16], [17]
x = 0.508                                   # Ni atom fraction
w = x*MN/(x*MN + (1-x)*MT)                  # Ni mass fraction
# yields, all ASSUMED; turning and etching by geometry
steps = [("VIM", .97), ("VAR", .98),
         ("condition", (345/355)**2*.95), ("hot work", .92),
         ("draw", .97), ("straighten, etch", (1-2*2.5/500)**2), ("inspect", .95)]
Y = 1
for _, y in steps: Y *= y
print(f"Ni {100*w:.2f} wt%, yield {100*Y:.2f} %, charge {1000/Y:.1f}")
m = 1000/Y; loss = {}; into = {}
for n, y in steps:
    into[n] = m; loss[n] = m*(1-y); m *= y
    print(f"{n:17s} {100*y:6.2f} % in {into[n]:7.1f} loss {loss[n]:6.1f} out {m:7.1f} Ni {loss[n]*w:6.1f} Ti {loss[n]*(1-w):6.1f}")
C = 1000/Y
print(f"Ni in {C*w:.1f} Ti in {C*(1-w):.1f} product {1000*w:.1f} {1000*(1-w):.1f} losses {sum(loss.values()):.1f}")
c = into["condition"]; turn = c*(1-(345/355)**2); crop = loss["condition"]-turn
h = into["hot work"]; scale, hcrop, shave = .01*h, .04*h, .03*h
print(f"turnings {turn:.1f} ingot crops {crop:.1f} scale {scale:.1f} rod crops {hcrop:.1f} shavings {shave:.1f}")
solid = crop + hcrop + loss["draw"] + loss["inspect"]
other = loss["VIM"] + loss["VAR"] + turn + shave
print(f"solid scrap {solid:.1f} other scrap {other:.1f} oxide {scale:.1f} dissolved {loss['straighten, etch']:.1f}")
for f in (.5, 1): print(f"return {f}: bought {C-f*solid:.0f}")
for y in (.6, .65, .708, .8, .9): print(f"yield {y}: {1000/y:.0f} Ni {1000/y*w:.0f} Ti {1000/y*(1-w):.0f} scrap {1000/y-1000:.0f}")
# etching: 3 Ni + 8 HNO3 -> 3 Ni(NO3)2 + 2 NO + 4 H2O; 3 Ti + 4 HNO3 + 18 HF -> 3 H2TiF6 + 4 NO + 8 H2O
d = loss["straighten, etch"]; n = d*w/MN; t = d*(1-w)/MT
print(f"HNO3 {(8/3*n+4/3*t)*63.012:.1f} HF {6*t*20.006:.1f} NO {(2/3*n+4/3*t)*30.006:.1f} Ni(NO3)2 {n*182.70:.1f} H2TiF6 {t*163.87:.1f} H2O {(4/3*n+8/3*t)*18.015:.1f}")
for u in (1, 5, 10): print(f"etch {u} um: {100*(1-(1-2*u/500)**2):.1f} %")
# drawing 6.35 -> 0.5 mm, last pass 45 % of area
e = 2*log(6.35/.5); r = e + log(.55)
print(f"strain {e:.3f} before last anneal {r:.3f}; anneals at 30/40/50/60 %:", [round(r/-log(1-q), 1) for q in (.3,.4,.5,.6)])
print(f"8 anneals: {100*(1-2.718281828**(-r/8)):.1f} % each; ideal work {1200*e/6.5/3600*1000/1000:.3f} kWh/kg; km/t {1000/(6500*3.14159265/4*.0005**2)/1000:.0f}")
print(f"ingot length {1000/6500/(3.14159265/4*.355**2):.2f} m")
# heat, kJ/mol above 25 C (NIST Shomate)
liqN = lambda T: 38.91103*T/1000 - 2.722630
liqT = lambda T: 47.23694*T/1000 - 22.05273
def sh(t,A,B,C,D,E,F,H): return A*t+B*t*t/2+C*t**3/3+D*t**4/4-E/t+F-H
solN = lambda T: sh(T/1000,16.49839,18.74913,-6.639841,1.717278,1.872051,-.467675,0)
solT = lambda T: sh(T/1000,44.37174,-44.09225,31.70602,.052209,.036168,-12.72011,0)
M = x*MN+(1-x)*MT
q = lambda a, b, T: (x*a(T)+(1-x)*b(T))/M*1000
qm = q(liqN, liqT, 1723.15); qa = q(solN, solT, 973.15); qh = q(solN, solT, 1073.15)
print(f"melt {qm:.0f} kJ/kg {qm/3600:.3f} kWh/kg, per FU {qm/3600*C:.0f} kWh; anneal {qa:.0f} kJ/kg; hot work {qh:.0f} kJ/kg")
a = into["draw"]; print(f"8 anneals {8*a*qa/1e6:.2f} GJ {8*a*qa/3600:.0f} kWh; 5: {5*a*qa/3600:.0f} 13: {13*a*qa/3600:.0f}; one hot-work heat {h*qh/3600:.0f} kWh; drawing {a*1200*e/6500/3.6:.0f} kWh")
v = into["VAR"]; print(f"VAR at 1.1 kWh/kg {1.1*v:.0f}; at 4643 Btu/lb {4643*2.326e-3/3.6*v:.0f} kWh")
tc = .04/12.011                             # mol C per 100 g alloy at 400 ppm
print(f"matrix with TiC {100*x*100/M/(100/M-tc):.2f} at% Ni; from sponge: O {1000*(1-w):.0f} ppm, Fe {1200*(1-w):.0f} ppm; sponge O for 210 ppm {210/(1-w):.0f}")
print(f"charge CO2, t: {(6.5*C*w+8.1*C*(1-w))/1000:.1f} (library), {(16.1*C*w+35.7*C*(1-w))/1000:.1f} [18]")
```
