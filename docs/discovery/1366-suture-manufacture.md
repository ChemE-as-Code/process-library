# Suture manufacture: polypropylene monofilament, size 2-0, with needle

[Issue #1366](https://github.com/ChemE-as-Code/process-library/issues/1366) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity is not assessed.

**Recommendation: do not build an entry yet.** The filament route is well documented, but the filament is a small part of the product. Packaging and sterilization matter more, and their data are missing.

- **Product:** a blue, nonabsorbable polypropylene monofilament, 75 cm long, with one steel needle, sterile in its packet.
- **Filament:** 55 mg per suture, or **5.5 kg per 100,000 sutures** (*calculated*). With ASSUMED losses, this takes about 7.1 kg of resin.
- **Foil:** about 1.8 g per suture in one hospital's recycling count [7]. That is some 32 times the filament.
- **Sterilant:** a 1985 plant visit gives the gas charge per run, but not the number of sutures per run [5]. The use per suture is therefore **OPEN**.

**ASSUMED** marks our own choices, *calculated* marks results of the [script](#calculation-script), and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register).

## Product

| Property | Reference | Basis |
| --- | --- | --- |
| Filament | Isotactic polypropylene homopolymer, one solid strand | Monofilament [1]; polymer type [2], [3] |
| Absorbability | **Nonabsorbable** | US device class 21 CFR 878.5010 [4] |
| Color | Copper phthalocyanine blue, below 0.1 wt% | [1] |
| Size | **USP 2-0**, metric 3 | Within the range offered, 6-0 to 2 [1]. One maker labels it "2/0 (3)" [8] |
| Diameter | **0.322 mm** (12.68 mil) | Measured on a sterilized 2-0 sample [3, Tables 1 and 3] |
| Length | 75 cm | [1] |
| Needle | **Supplied and attached**: one, stainless steel | Option in [1]. Shape and size **OPEN** |
| Sterilization | Ethylene oxide | [1] |
| Package | Sealed foil packet in a paper and plastic overwrap | Practice at one plant in 1985 [5]. The packet of the product in [1] is **OPEN** |

The product follows a US clearance from 2023 [1]. That device is limited to 10 days in the body. Other polypropylene sutures are cleared for wider use, so the limit belongs to that device and not to the material.

**Why this product?** It avoids polymer synthesis and moisture-sensitive handling, and both patents give full conditions for size 2-0. Absorbable sutures such as polydioxanone need a different polymer, drying and dry sealing. They need their own brief.

## Functional unit and boundary

**Functional unit: 100,000 accepted, sterile, packed sutures at the plant gate**, each 75 cm of 2-0 filament with one needle.

- **Inside:** extrusion, drawing, annealing, winding, cutting, needle attachment, packing, sterilization, aeration, testing, and treatment of gas, water and waste.
- **Purchased:** blue polypropylene resin, finished needles, foil, overwrap, cartons, ethylene oxide, electricity, steam and water.
- **Outside:** resin and needle production (linked as supplies), distribution, surgery and disposal after use.

Buying the needle is our choice. The plant visited in 1985 received steel wire and made needles itself [5, p. 2].

## Evidence: product and route are separate

| Evidence | What it shows | What it does not show |
| --- | --- | --- |
| US clearance K230746, 2023 [1] | The product may be marketed: material, color, sizes, length, needle, sterilant | How the filament is made, or any sales |
| US device record, B. Braun Premilene 2/0, 90 cm, one needle [8] | A maker listed this product type, packed sterile, 36 to a box. US distribution ended in May 2024 | The route or the sterilization method |
| US government visit to Ethicon, San Angelo, Texas, 1985 [5] | **Commercial packing and sterilization**, with polypropylene (Prolene) named as a product | Filament extrusion, output, or current practice |
| Patents of US Surgical, 1993 [2], and Ethicon, 1996 [3] | Working conditions for size 2-0 | That a plant runs at these conditions |

**Commercial use of the exact filament route is OPEN.** Ethicon's patent does call annealing on racks the conventional manufacturing method [3, col. 6], which supports our choice below. Plant output and market size are also **OPEN**.

## Routes

| Route | Evidence | Decision |
| --- | --- | --- |
| **Extrude, draw, rest, anneal on a rack** | Size 2-0 example [2, Table 1, example 4]; rack annealing called conventional [3] | **Selected** |
| Extrude, draw and anneal in one line | Size 2-0 example [3, Table 1, sample 3]. Commercial use **OPEN** | Variant. No rest period or rack handling |
| Buy finished filament, then assemble | No supplier data sought | Variant. Removes the extrusion step |

## Process steps

| Step | Condition for size 2-0 | Source |
| --- | --- | --- |
| 1. Melt and filter the resin | Barrel 205–215 °C, 20 µm screen | [2] |
| 2. Extrude and quench | Four holes of 1.25 mm (unit ASSUMED), 0.34 lb/h (0.154 kg/h) each. Water bath at 75 °C | [2] |
| 3. Draw | 6.3 to 42.0 m/min, a ratio of 6.6, in hot water at 97 °C | [2] |
| 4. Rest on the spool | 4 days at room temperature | [2] |
| 5. Anneal on a rack | 150 °C for 10 min. The filament shrinks to 90% of its length | [2] |
| 6. Inspect and cut to 75 cm | Rate and rejects **OPEN** | |
| 7. Attach the needle | Crimp the needle's hollow end onto the filament. Rate **OPEN** | ASSUMED; [3, col. 4] describes automatic cutting and swaging |
| 8. Wind and pack in foil, one side open | Packing machine data **OPEN** | [5, p. 2] |
| 9. First sterilization | 8 h at 130 °F (54 °C), 50 kg of gas mixture, about five air washes | [5, p. 2 and Table I] |
| 10. Stand, then seal and cut out the packets | At least 6 h | [5, pp. 2–3] |
| 11. Overwrap and box | Gas-permeable paper and plastic wrap, cardboard box | [5, p. 3] |
| 12. Second sterilization | 6 h at 130 °F (54 °C), 57 kg of gas mixture | [5, p. 3 and Table I] |
| 13. Aerate, test and release | At least 4 h, 7 h on average | [5, p. 3] |

The in-line variant draws 7.0 times and then 1.14 times, and lets the filament shrink to 83%. The overall ratio is 6.6 (*calculated* from the roll speeds of sample 3 in [3]).

**Steps 9–13 are 40 years old.** The gas was 12% ethylene oxide in dichlorodifluoromethane, an ozone-depleting carrier. A new entry must not copy it. Whether plants today sterilize once or twice, and with which gas, is **OPEN**.

## Filament mass

Mass = π/4 × diameter² × length × density

= π/4 × (0.03221 cm)² × 75 cm × 0.90 g/cm³ = **0.0550 g per suture**.

The linear density is 0.0733 g/m, or 733 dtex. **100,000 sutures hold 75 km of filament weighing 5.50 kg.** The density is that of a commercial resin, Pro-fax 6523 [6], which is one of the grades named in [2]. The density of the drawn, annealed filament is **OPEN**.

| Change | Filament per 100,000 sutures |
| --- | ---: |
| **Reference, 0.322 mm** | **5.50 kg** |
| Lower size limit, 0.300 mm | 4.77 kg |
| Upper size limit, 0.349 mm | 6.46 kg |
| 95% of the stated length, the shortest allowed [1] | 5.22 kg |

The size limits were read in a secondary copy of the US pharmacopeia [9] and serve only as a sensitivity.

**Independent check.** The patent example gives 0.34 lb/h per filament at 42.0 m/min. After shrinking to 90% this is 0.068 g/m, or 7% below our value. It corresponds to a diameter of 0.310 mm, which is still inside the size limits (*calculated*).

## Material balance

**All yields are ASSUMED.** No source gives the losses of a suture plant.

| Filament, kg per 100,000 sutures (*calculated*) | Yield | Amount |
| --- | ---: | ---: |
| **In: blue resin** | | **7.06** |
| Out: start-up waste, purges and drawing scrap | 90% | 0.71 |
| Out: winding ends, cutting and filament rejects | 92% | 0.51 |
| Out: failed needle attachment | 97% | 0.18 |
| Out: packing rejects, test samples and sterility failures | 97% | 0.17 |
| **Out: filament in accepted sutures** | **77.9%** | **5.50** |

The residual is zero by construction, because the resin feed is set from the outputs. The rounded rows add to 7.07. At overall yields of 60%, 70% and 90%, the feed is 9.17, 7.86 and 6.11 kg.

The last two losses also cost needles and packets. The plant must start **106,281 needles and 103,093 packets** (*calculated*). At below 0.1 wt%, the color is under 7.1 g.

### What the finished product weighs

| Part | Per suture | Per 100,000 sutures | Basis |
| --- | ---: | ---: | --- |
| Filament | 55 mg | 5.5 kg | *Calculated* above |
| Needle | About 70 mg | About 7 kg | ASSUMED: solid steel wire, 0.66 mm × 26 mm, 7.9 g/cm³ |
| Foil | About 1.8 g | About 179 kg | 3.6 kg for 2,016 units returned by one hospital [7] |
| Winding card or tray, overwrap, label, box | **OPEN** | **OPEN** | |

**The needle is an estimate only.** Wire of 0.5 mm × 20 mm gives 31 mg, and 0.8 mm × 36 mm gives 143 mg.

**The foil figure is a screening value.** The hospital's count mixes suture types. The article does not say whether a unit is a complete empty packet or what plastic layers it includes. Foil cut away at the plant comes on top and is **OPEN**.

## Sterilization

| Per run | First | Second |
| --- | ---: | ---: |
| Gas mixture [5] | 50 kg | 57 kg |
| Ethylene oxide at 12% (*calculated*) | 6.0 kg | 6.8 kg |
| Chamber volume [5] | 213 ft³ (6.0 m³) | 213 or 232 ft³ (6.0 or 6.6 m³) |
| Sutures per run | **OPEN** | **OPEN** |

**Why it matters.** Suppose each run held 20,000 sutures (ASSUMED, only to show the scale). Both runs together would then use 64 kg of ethylene oxide per 100,000 sutures, nine times the resin. At 5,000 or 50,000 per run it would be 257 or 26 kg. None of these is an inventory value.

**A check on the charge.** In 1984 the plant made 421 first and 640 second runs [5, Table I]. At the charges above this needs 57.5 t of mixture, and the plant bought 72.4 t (*calculated* from 159,540 lb). The size is right, and 26% of extra purchase is unexplained. The unequal run counts also show that the two runs do not hold the same number of sutures.

**Where the gas goes.** For another sterilizer, the State of Georgia assumed that 95% leaves with the chamber vacuum, 4% during aeration and 1% through back vents, with a further 0.5% lost to the workspace. All but the workspace share went to an oxidizer credited with 99% destruction [10, p. 3]. These are permit assumptions for general medical goods. The split for sutures, and the reaction of ethylene oxide with water or packaging, are **OPEN**.

## Utilities

**No metered energy for a suture plant was found. All plant use is OPEN.**

- **Extrusion and drawing:** the [polyolefin fibre brief](993-polyolefin-fibre.md) reports 1.4–1.8 kWh/kg for three large fibre plants. On 7.1 kg of resin that is only 10–13 kWh. Suture lines run at well under 1 kg/h, so their use per kilogram may be many times higher.
- **Clean rooms, sterilizers and aeration:** these run for hours per batch and probably dominate (our judgement). They need chamber power, steam, vacuum, air changes and the number of sutures per batch.
- **Water:** the quench and drawing baths, plus humidity control. Amounts **OPEN**.

## Rejects and waste

| Stream | Amount per 100,000 sutures | Proposed treatment (ASSUMED) |
| --- | --- | --- |
| Clean polypropylene scrap | Up to 1.2 kg | Recycling outside the plant. Reuse in sutures is not assumed |
| Rejected assemblies with needles | 6,281 needles and 0.35 kg of filament | Sharps container, then incineration |
| Rejected packets and foil cuttings | 3,093 packets; cuttings **OPEN** | Metal recycling if clean, otherwise incineration |
| Chamber and aeration gas | **OPEN** | Thermal oxidation |
| Bath water | **OPEN** | Wastewater treatment |

## Links to the library

| Item | Entry | Fit |
| --- | --- | --- |
| Resin | `polypropylene-granulate`, from `polypropylene-1` | Direct for mass. Medical grade and color are not covered |
| Ethylene oxide | `ethylene-oxide-1` | Direct for the pure gas. Cylinder filling and any carrier gas are gaps |
| Needle steel | `stainless-steel` | Screening for the metal only. Wire drawing, forming and polishing are a **gap** |
| Foil | `aluminium` | Primary ingot only. Rolling, plastic layers and lamination are a **gap** |
| Box | `paperboard-containerboard` | Screening. Amount **OPEN** |
| Polypropylene waste, incinerated | `incineration-c90` | Nearest level to its 86 wt% carbon |
| Clean scrap sent to recycling | `material-recovery` exclusion | No burden and no credit, under the [system model](../system-model.md#3-wastes-recyclables-and-energy-recovery) |

One published figure exists for the whole item: a study of surgery used 0.018 kg CO₂e for a 3-0 *absorbable* suture [11]. It is another product, and we did not trace the figure's origin. Do not use it to calibrate an entry.

## Hazards to design for

Our judgement, to be checked in a design: ethylene oxide is toxic, carcinogenic and explosive in air. It continues to leave the product after sterilization, so transfer and storage rooms need ventilation as well. Needles are a sharps hazard, and hot filament lines have moving rolls.

## Open data, in order of effect

1. Sutures per sterilization run, today's gas and cycle, and residual gas.
2. Mass and layers of the foil packet, tray, overwrap and box, with cutting losses.
3. Electricity and steam for clean rooms, sterilizers and aeration.
4. Needle mass and its manufacturing burden.
5. Yield at each step, from resin to released suture.
6. Diameter and density of a finished commercial filament.

**Next step:** weigh one commercial 2-0 packet part by part, which closes items 2 and 6 and gives the needle mass. Then ask a maker or contract sterilizer for item 1. With both, a screening entry becomes worthwhile.

## Source register

All sources were read on 2026-12-31. Patents were read as scans with text recognition, and the tables used here were checked by eye.

| No. | Source | What was read |
| --- | --- | --- |
| 1 | US FDA, [K230746](https://www.accessdata.fda.gov/cdrh_docs/pdf23/K230746.pdf), polypropylene suture, Shandong Haidike, 2023 | Clearance letter and summary |
| 2 | [US 5,217,485](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5217485), US Surgical, 1993 | Description and Table 1 |
| 3 | [US 5,587,122](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5587122), Ethicon, 1996 | Whole text, Tables 1 and 3 |
| 4 | [21 CFR 878.5010](https://www.ecfr.gov/current/title-21/section-878.5010), polypropylene surgical suture | Whole section |
| 5 | NIOSH, [walk-through survey of Ethicon, San Angelo](https://stacks.cdc.gov/view/cdc/180379/cdc_180379_DS1.pdf), report 67.19, 1986 | Process description, pp. 2–6, and Table I. Page numbers are those printed in the report |
| 6 | LyondellBasell, [Pro-fax 6523](https://www.lyondellbasell.com/en/polymers/p/Pro-fax-6523/cca46629-99c9-4596-8390-83b67fd362ff) | Density on the product page |
| 7 | Mass General Brigham, [suture foil recycling](https://news.massgeneralbrigham.org/en/from-waste-to-resource-a-simple-recycling-idea) | Whole article |
| 8 | US device database, [Premilene C2095958](https://accessgudid.nlm.nih.gov/devices/04046964610400) | Whole record |
| 9 | [Secondary web copy](https://trungtamthuoc.com/usp-en/nonabsorbable-surgical-suture) of the US pharmacopeia monograph on nonabsorbable sutures | Average diameter limits for size 2-0 only |
| 10 | Georgia Environmental Protection Division, [BD Madison permit narrative](https://epd.georgia.gov/document/document/bd-madison-final-narrative/download), 2022 | Pages 1–4 |
| 11 | *Frontiers in Surgery* 2023, [doi:10.3389/fsurg.2023.1260301](https://doi.org/10.3389/fsurg.2023.1260301) | Passages on sutures |

**Not reached or not read:** a maker's suture catalogue refused our request (HTTP 403). The official pharmacopeia and the two Kirk-Othmer chapters named in the issue were not read. No value here comes from those chapters.

## Calculation script

Python 3, standard library only. It prints the filament mass, balance, part masses and sterilant figures.

```python
from math import pi
N, L, rho = 100_000, 75.0, 0.90               # sutures; cm [1]; g/cm3 [6]
mass = lambda d: pi/4*(d/10)**2*L*rho         # g per suture, d in mm
d = 12.68*0.0254; f = mass(d)                 # mm [3]
print(f"d {d:.4f} mm, {f*1000:.1f} mg, {f/L*100:.4f} g/m, {f/L*1e6:.0f} dtex")
for x in (.300, d, .349): print(f"{x:.3f} mm: {mass(x)*N/1000:.2f} kg")
print(f"95 % length: {.95*f*N/1000:.2f} kg")
g = 0.34*453.592/(42.0*60)/0.90               # g/m after shrinking [2]
print(f"spinning check {g:.4f} g/m, {100*(g/(f/L*100)-1):.0f} %, {(g/(rho*1e6)*4/pi)**.5*1000:.3f} mm")
print("in-line draw, draw, shrink, overall:", [round(a/b, 2) for a, b in ((103,14.7),(117,103),(97,117),(97,14.7))])
# yields, all ASSUMED
steps = [("extrude, draw", .90), ("wind, cut", .92), ("needle", .97), ("pack, test", .97)]
Y = 1
for _, y in steps: Y *= y
q = resin = f*N/1000/Y
print(f"yield {100*Y:.1f} %, resin {resin:.2f} kg, color < {resin:.1f} g")
for n, y in steps: print(f"  {n}: loss {q*(1-y):.2f} kg"); q *= y
print(f"  product {q:.2f} kg")
for y in (.6, .7, .9): print(f"  at {y}: {f*N/1000/y:.2f} kg")
print(f"needles {N/.97**2:.0f}, packets {N/.97:.0f}")
for D, l in ((.5,20), (.66,26), (.8,36)): print(f"needle {D} x {l} mm: {pi/4*D*D*l*7.9:.0f} mg")
foil = 3600/2016                              # g [7]
print(f"foil {foil:.2f} g, {foil*N/1000:.0f} kg, {foil/f:.0f} x filament")
eo = (50+57)*.12                              # kg per pair of runs [5]
for n in (5000, 20000, 50000): print(f"{n} per run: {eo*N/n:.0f} kg EO, {eo*N/n/resin:.1f} x resin")
need, bought = (421*50+640*57)/1000, 159540*.453592/1000
print(f"1984: need {need:.1f} t, bought {bought:.1f} t, +{100*(bought/need-1):.0f} %")
```
