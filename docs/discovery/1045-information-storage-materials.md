---
stage: design-brief/v1
issue: 1045
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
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
    document: 1045-information-storage-materials.md
    issue: 1045
    author: claude
  sha256: d626f67692d27330feb0eb1e0de9634d5a460647561c9d6395bbfb60278b1b0f
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1,000 reels of 960 m x 12.65 mm tape (12,144 m2, about 100 kg), with
          a reference coating line of about 2.6 million reels or 265 t a year calculated from 0.66 m x
          2.5 m/s x 6,000 h.
      feeds:
        state: present
        evidence: 'Balance table per 1,000 reels: PEN film 91.75 kg, barium ferrite 2.08, iron oxide 11.25,
          carbon black 2.66, resins and hardener 3.35, other solids 1.30 and solvent make-up 9.93 kg of
          MEK and cyclohexanone.'
      product_grade_state:
        state: present
        evidence: Slit tape on hubs in LTO-7/LTO-8 dimensions, 5.6 um sold (5.57 um in the layer stack
          of magnetic, underlayer, PEN and back coat); the magnetic, electrical and surface specification
          is marked OPEN.
      route:
        state: present
        evidence: Routes table selects particulate tape by solvent coating (dispersion, coating, field
          alignment, drying) over sputtered tape, hard disk and pressed or recordable optical discs, on
          dispersion, coating and solvent recovery being the engineering problem and the better data.
      boundary:
        state: present
        evidence: 'In: PEN film, powders, binders, lubricants, solvents, steam, power and conditioned
          air; out: slit tape, trim, discarded mix, dirty cleaning solvent, vapour and recovery water;
          PEN and powder manufacture, cartridge assembly, servo writing and the boiler house are outside.'
      assumptions:
        state: present
        evidence: 'Balance assumptions: 90% web yield, 5% of each mix discarded, 93% solvent recovery
          taken from the US new-source rule and applied to the mix room too, zero distillation loss and
          no mass change in curing; layer densities assume no pores.'
      comparison:
        state: present
        evidence: The 8.25 g/m2 stack and the three mixes are checked against EPA's tape-coating ranges
          (15-50% solids, 2.8-4.0 g/cm3), and the 0.5-1.4 kWh per reel against a published 4.58 kg CO2e
          per LTO cartridge, about 9 kWh at an assumed 0.5 kg/kWh.
      target:
        state: present
        evidence: '''Next deliverable: a block flow diagram with a component balance'' on film, powders,
          resins, MEK and cyclohexanone, with points 1 to 4 settled before a balanced PFD.'
    consistency:
      confirmed: true
      evidence: Recomputed 12.144 m2 per reel, 13,493 m2 of coated web, film 91.75 kg, solids 20.64 kg,
        mix solvent 85.26 kg, the 4.26/5.67/9.93 kg solvent split and every row and column of the 122.33
        = 100.23 + 11.14 + 5.30 + 5.67 table, plus the layer masses from thickness x density (0.195, 0.30,
        0.956, 6.80 g/m2) and their solvent loads from the recipe ratios. All eight sensitivity rows reproduce,
        as do the EPA scalings (1,069 t of mix, 674 t of solvent, 18.9 g/m2, coating 454 kWh, mix room
        37, carbon beds 16 and 307 kg of steam, ovens 382 kg and 3,240 kg from the small line) and the
        three audit kWh-per-piece figures.
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 1 (12.65 mm, 960 m, 5.6 µm, and the newer formats), 3 (about 10
        billion yen, five times capacity), 4 (second Japanese maker), 7 (output and electricity of all
        six audit records), 8 (recordable discs, second-hand), 13 (15–50% solids, 2.8–4.0 kg/L, 83% and
        95% control) and 18 (200 and 50 ppm). Unreachable: 2, 6, 10 and 12 (host rate limit), 5 and 9
        (the page shows only a viewer title), 11, 14, 16 and 17 (robots rules). For 15 only the abstract
        page opened, without the cartridge figures. Recipe, layer stack and every utility figure therefore
        remain unverified.'
    open:
    - 'The number of coater passes is not chosen: the selected patent coats and dries three times, while
      the reference capacity of 2.6 million reels a year assumes one pass and the brief notes three passes
      would give a third of it, with coating electricity and oven steam differing threefold. A line configuration
      is needed before the capacity basis is single-valued.'
    - 'Sources not reached: 2 (US 9,704,525, rate limit; carries the recipe, layers and process steps),
      9 (EPA 1985, viewer page only; carries the capacity basis and all utilities), 5 (EPA 1994, viewer
      page only; plants, wastes and carbon beds), 6, 10 and 12 (patents, rate limit; sputter speed, slitting
      and film density), 11 (robots rule; ferrite density), 14, 16 and 17 (robots rules; 93% and 95% control
      rules and the status of MEK) and 15 (abstract page only; 4.58 and 2.12 kg per cartridge). Needed:
      read 2 and 9 first, since they define the scope, then the others.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Web yield, trim and reject rate and the mix-discard share of a real tape plant, which the brief
      puts before a balanced PFD.
    - Mill power, clean-room air, calendering, curing, slitting and testing electricity, and an oven air
      and heat balance in place of the EPA steam figure (LCI work).
    - Recipe and layer thickness of a tape on sale, and measured layer density or pore share.
---
# Information storage materials: coated magnetic data tape

**Unreviewed discovery brief for [#1045](https://github.com/ChemE-as-Code/process-library/issues/1045) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommendation: model half-inch magnetic data tape, made by coating a thin plastic film from solvent.** The plant buys polyethylene naphthalate (PEN) film, magnetic and iron oxide powders, binders and solvents. It ships slit tape wound on hubs, ready to go into a cartridge. The functional unit is **1,000 reels of tape, each 960 m long and 12.65 mm wide**.

**Main results** (*calculated* for the reference case, per 1,000 reels):

- **Tape mass: about 100 kg**, or 100 g per reel. The film is 82% of it.
- **Magnetic powder: only 2.1 kg.** The non-magnetic iron oxide in the other two layers takes 11 kg.
- **Solvent: about 85 kg passes through the coating mix**, almost as much as the tape weighs. With 93% recovery, 10 kg must be replaced.
- **Coating-line electricity: about 0.5 to 1.4 MWh**, scaled from a 1985 EPA model line. Clean rooms, calendering, slitting and testing are not included.
- **The largest gaps are plant yield and whole-plant energy.** No open source gave either for data tape.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data. Patents are cited as column:line. Tonnes are metric.

## Product

The issue covers magnetic and optical recording. This brief takes magnetic recording, for the reasons given under [Routes](#routes-and-demonstrated-scale).

| Item | Reference case | Basis |
| --- | --- | --- |
| Article | Data tape in the dimensions of LTO-7 and LTO-8 cartridges (Linear Tape-Open, a shared cartridge format) | [1, table of physical characteristics] |
| Width | 12.65 mm | [1] |
| Length per reel | 960 m | [1] |
| Total thickness | 5.6 µm sold; 5.57 µm in our layer stack | [1]; sum of the layers below |
| Area per reel | 12.14 m² | *Calculated*: 960 × 0.01265 |
| Magnetic, electrical and surface specification | **OPEN** | Not read |

**Newer tape is thinner and longer.** LTO-9 is 5.2 µm and 1,035 m. The 40 TB version of LTO-10 is 4.0 µm and 1,337 m [1].

**The layer stack comes from a Fujifilm patent** [2]. The patent does not say that it describes a commercial grade. Its total thickness matches LTO-7 and LTO-8, which is why we pair the two. The real recipe of a sold cartridge is **OPEN**.

| Layer | Dry thickness | Position in the patent |
| --- | ---: | --- |
| Magnetic layer, barium ferrite in polyurethane | 0.07 µm | 43:7–16 |
| Non-magnetic underlayer, iron oxide and carbon black | 0.10 µm | 43:3–6 |
| PEN film | 5.0 µm | 43:6 |
| Back coat, iron oxide and carbon black | 0.40 µm | 43:21–26 |

## Routes and demonstrated scale

| Route | How it works | Named plants or operators | Demonstrated scale | Decision |
| --- | --- | --- | --- | --- |
| **Particulate tape, solvent coating** | Powder is dispersed in binder and solvent, coated on film, aligned in a magnetic field and dried | Fujifilm, Odawara (JP) makes data storage tape [3]. Sony Storage Media, based in Tagajo (JP), is named as the other major Japanese producer [4]; its plant and route were not confirmed. In 1992 Sony in Dothan, Alabama and 3M in Tucson and Camarillo coated computer tape or disks [5, Table 3-3, p. 3-6] | Coaters 0.15 to 1.07 m wide at 15 to 366 m/min [5, p. 3-17]. Tonnage or reels per year of any named plant: **OPEN** | **Selected** |
| Sputtered tape | Metal layers are deposited on film under vacuum | A Sony patent describes it [6]; no plant named | Preferred speed 1 to 10 m/min [6, column 10, line 8]. Commercial output **OPEN** | Not selected |
| Hard disk | Layers on a rigid disk | None named | One US plant made 1.8 million glass disks a year in 1993 [7, SF0010] | A separate product |
| Pressed optical disc (CD, DVD) | Discs carry the data when they are made; process not studied here | None named | US plants made 37.4 million CDs a year in 2001 [7, MI0020] and 45 million CDs and DVDs in 2004 [7, GT0783] | Later variant |
| Recordable optical disc | A blank disc the user writes on; process not studied here | Sony was reported in 2024 to be phasing out its production [8] | **OPEN** | Not selected |

**Why coated tape:**

- **A main producer is expanding.** Fujifilm announced in October 2026 that it will invest about 10 billion yen at Odawara by fiscal 2028. It aims for about five times its fiscal 2025 capacity, measured as shipped storage capacity [3]. That is not five times the tape area, because newer reels hold more data.
- **It is a chemical engineering problem.** Dispersion, coating, drying and solvent recovery decide the design. The optical disc is mainly injection moulding of polycarbonate.
- **The data are better.** One patent gives the complete recipe, and EPA published utilities for a model coating line.

**What tips the choice the other way:** a wish to use `polycarbonate-1` as a feed. The pressed disc is then the next article to study.

**Reference capacity: one coating line, about 2.6 million reels a year, or 265 t of tape** (*calculated*). It takes the area of the EPA "typical" line: 0.66 m × 2.5 m/s × 6,000 h/a = 35.6 million m² a year [9, Table 6-4, p. 6-14], divided by 13.5 m² of coated web per reel. This assumes one pass through the coater. Three passes on the same line would give a third of that. How many lines a present-day plant runs is **OPEN**.

## Boundary and process chain

**In:** PEN film, barium ferrite powder, iron oxide powder, carbon black, binders, lubricants, solvents, steam, electricity and conditioned air.
**Out:** slit tape on hubs, edge trim and rejected web, discarded coating mix, dirty cleaning solvent, solvent vapour, and water from the solvent recovery.
**Outside:** making the PEN resin and film, making the powders and binders, cartridge moulding and assembly, the memory chip, servo writing, data recording, and the boiler house.

| Step | What happens | Reference value |
| --- | --- | --- |
| 1 Dispersing the magnetic mix | Bead mill with zirconia beads, in stages | Example 9 of the patent uses 10 h with 0.5 mm, 10 h with 0.1 mm and 10 h with 0.05 mm beads [2, Table 4, columns 49–50] |
| 2 Dispersing the other mixes | Underlayer mix in a bead mill for 24 h; back-coat mix in a kneader, then 12 passes through a bead mill | [2, 42:39–49 and 42:54–64] |
| 3 Filtering | Through 0.5 µm for the magnetic and underlayer mixes, 1 µm for the back coat | [2, 42:33, 42:47–49 and 42:65–67] |
| 4 Coating the underlayer | Coated and dried on the film | [2, 43:3–6] |
| 5 Coating the magnetic layer | Coated on the dry underlayer; a 0.3 T field turns the particles while the layer is wet; then dried | [2, 43:6–16] |
| 6 Back coating | Coated and dried on the other side | [2, 43:21–26] |
| 7 Calendering | Metal rolls at 100 °C, 300 kg/cm and 100 m/min | [2, 43:27–30 and 43:40] |
| 8 Curing | 36 h at 70 °C | [2, 43:40–41] |
| 9 Slitting | 1,000 mm web cut to 12.65 mm at 600 m/min, in a second Fujifilm patent | [10, 4:59–63] |
| 10 Testing | Non-destructive test on up to 100% of the product | [5, p. 3-23] |
| 11 Solvent recovery | Carbon beds take solvent from the air; steam strips it; a decanter and columns clean it | [5, pp. 4-5 to 4-7] |

**Two points for the flowsheet:**

- **Decide early how many times the web passes a coater.** The patent coats and dries three times. A plant could do this on one line with three stations or in three runs. The choice changes line count, scrap and oven duty.
- **The mills may need more equipment than the coater.** Each magnetic batch spends 30 h in the mill in Example 9. The coater then applies the mix at metres per second.

## Material balance

All values are *calculated* per 1,000 reels, or 12,144 m² of finished tape.

### Recipe

Parts by mass from the patent, for Example 9 with 6.0 parts of dispersing agent [2, Table 4, columns 49–50].

| Mix | Solids, parts | Solvent, parts | Solids content | Position |
| --- | ---: | ---: | ---: | --- |
| Magnetic | 133.5, of which barium ferrite 100 | 706.4 | 15.9% | 41:10–31 |
| Underlayer | 139, of which iron oxide 100 and carbon black 20 | 600 | 18.8% | 41:41–50 |
| Back coat | 133, of which iron oxide 80 and carbon black 20 | 510 | 20.7% | 41:58–66 and 42:3–4 |

- **The solvents are methyl ethyl ketone (MEK) and cyclohexanone.** The alumina slurry in the magnetic mix also brings a trace of toluene [2, 40:59–61].
- **The alumina slurry is 16% solids**, *calculated* from its own recipe [2, 40:55–66]. Its 6.0 parts add 1.0 part of solids to the magnetic mix.
- **The colloidal silica and the isocyanate hardener count as 100% solids (ASSUMED).**

### Layer mass

Mass per area is thickness times density. The density of each dry layer comes from its recipe, by adding the volumes of the parts and allowing no pores (**ASSUMED**).

Densities used, in g/cm³: barium ferrite 5.28, the theoretical value quoted for a closely related ferrite [11, section "3. Results and Discussion"]. **ASSUMED:** iron oxide 5.24, alumina 3.97, silica 2.2, carbon black 1.8, resins and dispersants 1.2, lubricants 0.9. PEN film is 1.36 (**ASSUMED**), which lies between 1.325 for amorphous and 1.407 for crystalline PEN [12, 7:12–14].

| Layer | Dry density, g/cm³ | Dry mass, g/m² | Solvent, g/m² |
| --- | ---: | ---: | ---: |
| Magnetic | 2.79 | 0.20 | 1.03 |
| Underlayer | 3.00 | 0.30 | 1.30 |
| Back coat | 2.39 | 0.96 | 3.67 |
| PEN film | 1.36 | 6.80 | 0 |
| **Total** | | **8.25** | **6.00** |

**Check against EPA's ranges for tape coatings** [13, Table 4.2.2.13-2]. Solids of 15 to 50% cover all three mixes. A solids density of 2.8 to 4.0 g/cm³ covers the underlayer, and the magnetic layer sits on the lower limit. The back coat is below it, because it holds more carbon and resin. EPA's figures describe much thicker tape from the 1980s.

### Balance

**Assumptions:**

- **Web yield: 90%** of the coated area becomes tape (**ASSUMED**). Trim, start-up and rejects are the rest. At a web width of 1,000 mm, 77 tapes with 13 mm trim on each side would already limit the yield to 97.4%.
- **Mix loss: 5%** of each mix is discarded (**ASSUMED**), solvent included. EPA names left-over mix, off-specification mix and quality samples as waste [5, p. 3-26], but gives no share.
- **Solvent recovery: 93%** of the solvent in the mix that is used. This is the minimum US rule for the coating step of a new line [14, § 60.712(a)]. We apply it to the mix room too (**ASSUMED**). Recovered solvent returns to the mix, and distillation losses are zero (**ASSUMED**).
- **No mass is lost or gained in curing (ASSUMED).**

**Steps**

1. Coated web: 12,144 / 0.90 = **13,493 m²**.
2. Film: 13,493 × 6.80 g = **91.75 kg**.
3. Coating solids charged: 13,493 × 1.453 g / 0.95 = **20.64 kg**.
4. Solvent in the mixes: 13,493 × 6.003 g / 0.95 = **85.26 kg**, or about 32 kg of MEK and 53 kg of cyclohexanone.
5. Solvent discarded with mix: 5% = **4.26 kg**. The other 81.00 kg evaporates.
6. Solvent to air: 7% of 81.00 = **5.67 kg**. Recovered: **75.33 kg**.
7. Solvent make-up: 4.26 + 5.67 = **9.93 kg**.

| kg per 1,000 reels | In | Tape | Trim and rejects | Discarded mix | Air |
| --- | ---: | ---: | ---: | ---: | ---: |
| PEN film | 91.75 | 82.58 | 9.18 | 0 | 0 |
| Barium ferrite | 2.08 | 1.78 | 0.20 | 0.10 | 0 |
| Iron oxide | 11.25 | 9.62 | 1.07 | 0.56 | 0 |
| Carbon black | 2.66 | 2.27 | 0.25 | 0.13 | 0 |
| Resins and hardener | 3.35 | 2.87 | 0.32 | 0.17 | 0 |
| Other solids | 1.30 | 1.11 | 0.12 | 0.07 | 0 |
| Solvent make-up | 9.93 | 0 | 0 | 4.26 | 5.67 |
| **Total** | **122.33** | **100.23** | **11.14** | **5.30** | **5.67** |

**Residual: 0.00 kg before rounding.** The printed columns can differ by 0.01 kg. **The balance closes by construction**, because the losses are set as shares of the feed. It does not test the data.

**Per 1,000 kg of tape**, multiply by 1,000 / 100.23 = 9.98. That gives 1,220 kg of feed, of which 915 kg is film.

**What the table leaves out:** cleaning solvent, hubs and packaging, filters, worn mill beads, stripping steam and spent carbon.

**Cleaning adds a second solvent stream.** EPA puts it at about 6% of all solvent used [9, p. 6-6], and later at 17% of the coating solvent for its model lines [5, Table 6-9, p. 6-24]. At 17% this is 14.5 kg. How much of it is recovered is **OPEN**.

### Sensitivity

| Case | Film, kg | Solids charged, kg | Solvent in mix, kg | Trim and rejects, kg | Solvent make-up, kg | Tape, kg |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **91.8** | **20.6** | **85.3** | **11.1** | **9.9** | **100.2** |
| Web yield 97.4%, trim only | 84.8 | 19.1 | 78.8 | 2.7 | 9.2 | 100.2 |
| Web yield 80% | 103.2 | 23.2 | 95.9 | 25.1 | 11.2 | 100.2 |
| Mix loss 10% | 91.8 | 21.8 | 90.0 | 11.1 | 14.7 | 100.2 |
| Solvent recovery 95% | 91.8 | 20.6 | 85.3 | 11.1 | 8.3 | 100.2 |
| Solvent recovery 83% | 91.8 | 20.6 | 85.3 | 11.1 | 18.0 | 100.2 |
| 20% pores in every coating | 91.8 | 16.5 | 68.2 | 10.7 | 7.9 | 96.7 |
| Film 4.0 µm thick | 73.4 | 20.6 | 85.3 | 9.3 | 9.9 | 83.7 |

All the changed inputs are **ASSUMED**, apart from two. The 95% and 83% are EPA's typical control efficiencies for a total enclosure with an incinerator, and for local ventilation with a carbon bed [13, Table 4.2.2.13-1]. We use them as recovery values only to show the effect; an incinerator recovers nothing.

**Film thickness and web yield move the mass most.** Mix loss and solvent recovery decide the solvent bill.

## Utilities

### What the EPA model line gives

EPA's "typical" model line [9, Table 6-1, pp. 6-10 and 6-11] coats 35.6 million m² a year. Its wet layer is 25 µm thick, at 1,200 kg/m³ and 63% solvent [9, Table 6-4, p. 6-14]. That makes 1,069 t of mix and 674 t of solvent a year (*calculated*). **It is a design estimate from 1985, not a measured plant.** Its formulation holds solvent at 18.9 g/m², three times our total.

| Duty | EPA model line, per year | Scaled by | Per 1,000 reels, one pass | Per 1,000 reels, three passes |
| --- | ---: | --- | ---: | ---: |
| Coating operation, electricity | 1,200,000 kWh | Web area × passes | 454 kWh | 1,363 kWh |
| Mix room, electricity | 370,370 kWh | Mix mass, 105.9 kg | 37 kWh | 37 kWh |
| Carbon beds, electricity | 132,000 kWh | Solvent, 81.0 kg | 16 kWh | 16 kWh |
| **Electricity** | | | **507 kWh** | **1,416 kWh** |
| Carbon beds, steam | 2,550 t | Solvent, 81.0 kg | 307 kg | 307 kg |
| Ovens, steam | 1,010 t | Web area × passes | 382 kg | 1,147 kg |

- **The mix-room figure is probably far too low for data tape.** The model covers ordinary coating mixes. The patent mills its magnetic mix for 30 h with fine beads. Mill power is **OPEN**.
- **The oven steam is doubtful.** The source prints the same 1,010 t for its small line, which coats only 4.2 million m² a year. Scaled from the small line, one pass would need 3,240 kg of steam. Treat 382 kg as a low case.
- **The cooling water does not fit.** EPA lists 1 m³ of cooling water per tonne of stripping steam. That much water cannot condense the steam in a single pass. The cooling duty is **OPEN**.
- **Nitrogen** is needed only if the oven runs under inert gas with a condenser, which EPA lists as an option [9, p. 6-4]. Its use is **OPEN**.

### Check against whole-product figures

**The coating line looks like a small part of the total.** A 2025 paper quotes 4.58 kg of CO₂ equivalent as the manufacturing energy of one LTO cartridge, and 2.12 kg for its materials [15, Table 2, p. 2]. At 0.5 kg per kWh (**ASSUMED**), 4.58 kg means about 9 kWh per cartridge, against 0.5 to 1.4 kWh above. The paper does not break its figure down. Clean-room air, milling, calendering, curing, servo writing, testing and cartridge making could all be in the gap.

**US energy audits** give a rough range, but their process steps are not recorded [7]:

| Record | Product and year | Output per year | Electricity | kWh per piece (*calculated*) |
| --- | --- | ---: | ---: | ---: |
| KG0018 | Blank magnetic recording tape, 1995 | 51.4 million | 1.12 GWh | 0.02 |
| GT0663 | VHS cassettes, 1999 | 74.6 million | 8.04 GWh | 0.11 |
| ME0278 | Cassettes, 1999 | 70.0 million | 13.9 GWh | 0.20 |

Do not use these for data tape. The pieces differ in size, and some plants may only load tape they buy.

## Wastes, emissions and hazards

| Outlet | Amount per 1,000 reels | Route |
| --- | --- | --- |
| Edge trim and rejected web | 11.1 kg, 82% PEN film (*calculated*) | Recycling route **OPEN**. The film carries iron oxide, barium ferrite and carbon |
| Discarded mix | 5.3 kg, 80% solvent (*calculated*) | Solvent is distilled off on site or outside; the residue is usually treated as hazardous waste [5, pp. 3-26 and 3-27] |
| Dirty cleaning solvent | Up to 14.5 kg (*calculated*) | As above |
| Solvent to air | 5.7 kg (*calculated*) | Vent of the carbon beds and leaks |
| Water from solvent recovery | About 0.3 m³ if all the stripping steam condenses (*calculated*) | Stripping column, then drain. Three tape plants reported 5 to 500 ppm of organics after the stripper [5, p. 7-11] |
| Spent carbon | **OPEN** | Carbon lasts 6 months to over 5 years [5, p. 4-7] |

There is no sputtering target in this route, so target utilisation does not apply.

**US rules read:**

- New coating lines must recover or destroy at least 93% of the solvent in the coating applied [14, § 60.712(a)].
- Tape plants at major sources of hazardous air pollutants must control those pollutants by at least 95% [16, § 63.703(c)(1)]. MEK was taken off the list of hazardous air pollutants [17, § 63.61], so the reach of this rule for our recipe has to be checked.
- Workplace limits, as an 8-hour average, are 200 ppm for MEK and 50 ppm for cyclohexanone [18, Table Z-1].

**Hazards the sources point to:**

- **Solvent vapour can ignite.** Ovens are held below 25% of the lower explosive limit [5, p. 3-21].
- **Carbon beds can catch fire.** EPA links bed fires mainly to ketones and fresh carbon. Both of our solvents are ketones. Cyclohexanone also forms solids that plug the bed [5, p. 4-7].
- **Ketones can corrode the recovery plant**, because acids form in the wet steam [5, p. 4-7].

**Not assessed:** process safety as a whole. A design also has to cover isocyanate handling, dust from fine powders, static charge on the moving film, magnetic fields and the calender nips.

## Links to the library

**Overlap check, 29 December 2026:** a text search of `coverage.yaml`, `processes/` and `docs/discovery/` for magnetic tape, magnetic recording, information storage and optical disc found no other entry for a recording medium.

| Demand or neighbour | Library entry | Fit |
| --- | --- | --- |
| MEK | `butanone-1` | Supplies the make-up, about 38% of the solvent in the mixes. Purity limits **OPEN** |
| Cyclohexanone | `cyclohexanone-1`, [#941](941-cyclohexanol-cyclohexanone.md) | Supplies the rest. Purity limits **OPEN** |
| Carbon black | `carbon-black-1` | The recipe asks for 20 nm particles [2, 41:45 and 41:62]. Match to the plant's grade **OPEN** |
| Fine iron oxide | [Pickling acid regeneration, #1599](1599-pickling-acid-regeneration.md) | Makes iron oxide as a co-product. The recipe needs needle-shaped particles 0.15 µm long [2, 41:41–43], so a match is not shown |
| Binder | [Polyurethane prepolymers, #1516](1516-polyurethane-prepolymers.md) | Related chemistry. The tape binder carries sulfonate groups [2, 41:13–15] and is a **gap** |
| Barium ferrite powder | [Ferrites, #1340](https://github.com/ChemE-as-Code/process-library/issues/1340) | **Gap** |
| PEN film | None | **Gap**, and the largest feed. `pet-1` makes a different polyester |
| Solvent coating and recovery | [Pressure-sensitive tapes, #1685](1685-pressure-sensitive-tapes.md) | Its solvent variant could share the oven and carbon-bed design |
| Magnetic materials in general | [#1075](https://github.com/ChemE-as-Code/process-library/issues/1075), [Rare-earth magnets, #1636](1636-rare-earth-magnets.md) | Separate products |
| Polycarbonate | `polycarbonate-1` | Feeds only the optical disc variant |

## Open points

1. Web yield, edge trim and reject rate of a data tape plant.
2. Share of mix discarded, and the solvent balance of a present-day plant.
3. Electricity for milling, clean-room air, calendering, curing, slitting and testing.
4. Oven heat, from an air and heat balance instead of the EPA steam figure.
5. Layer recipe and thickness of a tape that is on sale.
6. Measured density or pore share of each dry layer.
7. Number of coating passes, line width and line speed at Odawara or Tagajo.
8. Reels, area or tonnes per year for any named plant.
9. What happens to coated film scrap.

**Next deliverable: a block flow diagram with a component balance** on film, powders, resins, MEK and cyclohexanone. Settle points 1 to 4 before drawing a balanced process flow diagram.

**Priority: keep P3.** The process is in use, one main producer is expanding, and it would test the library on dispersion, web coating and solvent recovery. The tonnage is small, though: our reference line makes 265 t of tape a year. Its main feeds, PEN film and barium ferrite, have no library entry, and the energy data are too weak for a sound inventory.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | FUJIFILM, [LTO Ultrium Data Cartridge: Specifications](https://www.fujifilm.com/fr/en/business/data-management/datastorage/ltotape/specifications), product page | Tape width, length and thickness | All rights reserved. Dimensions only |
| 2 | [US 9,704,525 B2](https://patents.google.com/patent/US9704525B2/en), Magnetic tape, 11 July 2017, FUJIFILM Corporation | Recipe, layer thickness, process steps | US patent text, generally free of copyright under USPTO terms. Facts only |
| 3 | FUJIFILM, [Fujifilm to Increase Production Capacity for Data Storage Magnetic Tape by Five Times](https://www.fujifilm.com/jp/en/news/hq/14137), news release, 29 October 2026 | Odawara plant and investment | All rights reserved. No model input |
| 4 | The Star (Bernama-Kyodo), [Demand for magnetic tape as data storage medium resurges amid cyberthreats: Japanese firm](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/22/demand-for-magnetic-tape-as-data-storage-medium-resurges-amid-cyberthreats-japanese-firm), 22 November 2026 | Second producer | All rights reserved. No model input |
| 5 | US EPA, [Hazardous Air Pollutants from Magnetic Tape Manufacturing: Background Information for Proposed Standards](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000H43U.TXT), EPA-453/R-93-059, February 1994 | Plants, process, cleaning, waste, carbon beds | EPA publication, no licence stated. Facts only |
| 6 | [US 9,542,967 B2](https://patents.google.com/patent/US9542967B2/en), Magnetic recording medium, 10 January 2017, Sony Corporation | Sputtering line speed | As source 2 |
| 7 | Industrial assessment database, funded by the US Department of Energy, [full download](https://itac.university/storage/ITAC_Database.zip), file of 29 December 2026, sheet ASSESS. Records KG0018, GT0663, ME0278, MI0020, GT0783 and SF0010 | Plant output and electricity | No licence stated. Screening only |
| 8 | Tom's Hardware, [Sony cuts 250 jobs at optical media plant](https://www.tomshardware.com/pc-components/storage/sony-cuts-250-jobs-at-optical-media-plant-recordable-disc-production-to-be-phased-out-says-report), 30 June 2024 | Status of recordable discs, second-hand | All rights reserved. No model input |
| 9 | US EPA, [Magnetic Tape Manufacturing Industry: Background Information for Proposed Standards](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000JERF.TXT), draft, EPA-450/3-85-029a, December 1985 | Model line and its utilities | As source 5. **Over 40 years old** |
| 10 | [US 7,240,595 B2](https://patents.google.com/patent/US7240595B2/en), Process for producing magnetic tape, 10 July 2007, FUJIFILM Corporation | Web width, slitting speed | As source 2 |
| 11 | Jiao, Z. et al., [Crystallographically Textured and Magnetic LaCu-Substituted Ba-Hexaferrite with Excellent Gyromagnetic Properties](https://doi.org/10.3390/ma15248792), *Materials* 15(24), 8792, 2022 | Ferrite density | CC BY 4.0 |
| 12 | [US 4,732,799](https://patents.google.com/patent/US4732799A/en), Polyethylene naphthalate film, 22 March 1988, Diafoil Company | PEN density limits | As source 2 |
| 13 | US EPA, [AP-42, Section 4.2.2.13, Magnetic Tape Manufacturing](https://www.epa.gov/sites/default/files/2020-10/documents/c4s02_2n.pdf), September 1990, reformatted January 1995 | Coating property ranges, control efficiencies | US government work, public domain |
| 14 | [40 CFR Part 60, Subpart SSS](https://www.ecfr.gov/current/title-40/part-60/subpart-SSS), text of 1 December 2026 | Solvent control for new lines | US federal regulation, public domain |
| 15 | Packer, A. and Skipsey, S. C., [Carbon costs of storage: A U.K. perspective](https://doi.org/10.1051/epjconf/202533701157), *EPJ Web of Conferences* 337, 01157, 2025. [Repository copy read](https://eprints.gla.ac.uk/368656/) | Cartridge footprint check | CC BY 4.0. The table quotes another report |
| 16 | [40 CFR Part 63, Subpart EE](https://www.ecfr.gov/current/title-40/part-63/subpart-EE), text of 1 December 2026 | Pollutant control at tape plants | As source 14 |
| 17 | [40 CFR 63.61](https://www.ecfr.gov/current/title-40/section-63.61), text of 1 December 2026 | Status of MEK | As source 14 |
| 18 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), 2023 edition | Workplace limits | As source 14 |

**Not used for any value:** the Ullmann articles named in the issue, *Information Storage Materials* and its parts on magnetic and optical recording. They are pointers only; we did not read them.
