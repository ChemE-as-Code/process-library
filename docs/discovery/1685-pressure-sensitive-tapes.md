# Pressure-sensitive adhesive tapes (hot-melt carton-sealing tape)

Discovery brief for [#1685](https://github.com/ChemE-as-Code/process-library/issues/1685), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate, defined brief for review. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value not yet sourced, and *calculated* our own arithmetic.

## Decision

**Reference case: carton-sealing tape on 30.5 µm biaxially oriented polypropylene (BOPP) film with a 17.8 µm synthetic-rubber hot-melt adhesive.** The film is corona treated, gets a waterborne release coat on its back, is slot-die coated with hot-melt adhesive, chilled, wound and slit. The adhesive is **bought as a compounded solid at 27 °C and melted on site**.

- **Data:** the layer thicknesses are those of a named commercial tape, described as virtually the same as its competitors' [A, para. 0071, CE2].
- **Fit:** the EU reference document (BREF) places hot melts in the lower quality range of packaging and masking tapes and in double-sided tapes [B, p. 261].
- **Simplicity:** the adhesive needs no solvent, drying oven or chemical cure.

Three findings matter most:

1. **The thin release coat, not the adhesive, sets the process heat.** Drying a 5% waterborne release coat takes about 39 MJ per 1,000 m², against 5 MJ to heat the adhesive (*calculated*).
2. **"Hot melt" does not mean solvent-free.** One hot-melt line in the BREF survey applies its release coat from toluene [B, p. 257]. The release system must be stated separately.
3. **Metered energy is the main gap.** The theoretical heat is about 0.012 kWh/m². Whole plants report 0.2–1 kWh/m² [B, p. 254]. No open source read splits the difference by unit.

## Routes compared

| Route | What changes in the line and the balance | Decision |
| --- | --- | --- |
| **Hot melt, synthetic rubber** | On-site melting of solid adhesive, slot die and chill rolls; no adhesive dryer | **Selected** |
| Solvent-borne rubber or acrylic | Multizone oven, solvent-laden air, solvent recovery or oxidation, explosion protection | Variant 1 |
| Waterborne acrylic | Longer drying, moist exhaust air; no solvent recovery | Variant 2 |
| Radiation-cured acrylic hot melt | Same melt coating plus an ultraviolet (UV) or electron-beam station | Variant 3 |

**Other backings,** each a later variant: paper (needs impregnation and a release coat), polyester film, polyethylene film, PVC film, fibre-reinforced film, textile, foam, metal foil and medical backings. PVC is a poor match for this route because of the coating temperature [C, para. 0003].

## Overlap with the library

Checked against `coverage.yaml`, `processes/` and the discovery briefs: **no entry covers tape, adhesive coating, or conversion of polymer to film.**

| Existing work | Relation |
| --- | --- |
| `polypropylene-1` | Makes homopolymer pellets. **The step from pellets to BOPP film is missing**, so the backing is a purchased feed with no library producer |
| `pet-1`, `polyethylene-1` | Resin for polyester and polyethylene backings; the same film gap. `pet-1` is bottle grade |
| `kraft-pulp-1` | Pulp for paper backings and paperboard cores; papermaking is missing |
| `waste-incineration-1` | Possible outlet for trim. It models mixed municipal waste, so a film and rubber stream would need its own heating value |
| `acrylate-esters-1` | Monomers for the acrylic variants |
| `btx-1` | Toluene for the solvent variant |
| Hydrocarbon resins, [#1523](1523-hydrocarbon-resins.md); rosin esters, [#1676](1676-rosin-derivatives.md) | Tackifiers. They reach this process inside the adhesive |
| #968 and #954 | **Adhesive formulation and compounding.** They supply the finished adhesive, here as a solid |
| #1172 | General adhesives scope |

No child issue is proposed until the brief is accepted. BOPP film would be the first candidate.

## Boundary and basis

- **In:** BOPP film rolls, solid compounded adhesive at 27 °C, release coating, cores, packaging, process water, power, heat and cooling.
- **Inside:** unwinding, corona treatment, release coating and drying, adhesive melting and coating, chilling, winding, slitting, packing, exhaust air.
- **Out:** slit and packed rolls, coated trim and start-up waste, water vapour, fumes, cleaning waste.
- **Outside:** making the polymers, film, tackifiers, adhesive and release agent; printing; use and disposal of the tape.

Two bases are used, both for good tape after slitting: **1,000 m²** and **1 t net**, without core or carton. One tonne is 22,064 m² (*calculated*).

| Item | Reference value | Status |
| --- | --- | --- |
| Film thickness | 30.5 µm | A, para. 0071, CE2; packaging tapes often use 25–35 µm [D, col. 8, l. 30–32] |
| Adhesive thickness | 17.8 µm | A, para. 0071, CE2 |
| Film density | 905 kg/m³, so 27.60 g/m² | ASSUMED; mass *calculated* |
| Adhesive density | 950 kg/m³, so 16.91 g/m² | ASSUMED; mass *calculated* |
| Adhesive feed state | Compounded solid at 27 °C, melted on site to 163 °C | Solid delivery ASSUMED; temperatures from E, p. 6-16 |
| Release coat, dry | 0.81 g/m² | E, p. 6-8, a typical silicone coat; its use here is ASSUMED |
| Release coat, solids | 5 wt% in water | Top of the 0.25–5% range in F, col. 9, l. 7–11 |
| Primer | None; the adhesive side is corona treated | ASSUMED. A prefers corona or flame treatment, at 38–45 mN/m [A, para. 0054] |
| Waste | 10% of the input web | E, p. 7-19, an estimate for all raw materials; the BREF says normally below 10% [B, p. 252] |
| Line width, speed | 1.5 m, 160 m/min | Width: E, p. 6-16, large model plant. Speed: G, col. 16, l. 54–56, for another hot-melt tape. The pairing is ASSUMED |
| Running time | 6,000 h/y | E, p. 8-48, a costing assumption |
| Roll | 48 mm × 66 m | ASSUMED |
| Slitting pattern | 30 rolls across the 1,500 mm web: 1,440 mm of tape and 60 mm of edge trim, 30 mm per side | ASSUMED; widths *calculated* below |
| Geography | Europe | ASSUMED; no site chosen |

At these values the line makes 12,960 m²/h of good tape, or 587 kg/h and about 3,500 t/y (*calculated*). This is a screening scale, not a sourced capacity.

**Adhesive as delivered.** A typical carton-tape recipe is 46.7% styrene-isoprene-styrene (SIS) block copolymer, 46.7% solid tackifier, 5.6% oil and 1% antioxidant [A, para. 0072]. It is information for #968, not a feed list here. A plant that compounds on site combines the two scopes; its adhesive may reach the coater already molten, which changes the heat duty (see [Energy](#energy)).

**Product specification.** Peel, tack, shear, unwind force, width and length tolerances are **OPEN**. A buyer or test standard must set them.

## Process

1. **Unwind and corona treat** the film. Dose and power are **OPEN**.
2. **Release coat** the back by gravure roll and dry it. The waterborne example dries at 65 °C and needs no cure, but it took 10 minutes in a laboratory oven [F, col. 9, l. 13–14; col. 13, l. 14–16]. Drying in seconds at line speed is **OPEN**. The usual solvent-free silicone cures at up to 260 °C [E, p. 3-33], far too hot for this film.
3. **Melt and pump** the purchased solid adhesive, heating it from 27 °C to the coating temperature. Published coating windows are 149–177 °C [A, para. 0072] and 170–190 °C [D, col. 8, l. 37–41]. The EPA model plant uses 163 °C [E, p. 6-16], taken here.
4. **Slot-die coat** the treated face.
5. **Chill** the web on cooled rolls. The EPA model takes it from 96 to 38 °C [E, p. 6-16].
6. **Wind** a master roll, then **slit and rewind** onto cores, removing both edges.
7. **Pack.**

**Reactions:** none in the reference. The rubber hardens by cooling, which is reversible [B, p. 248], so there is no conversion, selectivity or catalyst to model.

**Order of coats.** The release coat must be on the web before it is wound against the adhesive. One tape line applied both at the same time at 160 m/min, with a toluene-borne release coat dried at about 74 °C [G, col. 16, l. 54–62].

## Screening mass balance

All values are *calculated* from the basis table and rounded, so a column can miss its total by 0.1. The 10% waste is of the input web, so 1,111 m² is coated per 1,000 m² sold.

| In, kg | Per 1,000 m² | Per t net tape |
| --- | ---: | ---: |
| BOPP film | 30.67 | 676.7 |
| Hot-melt adhesive, solid | 18.79 | 414.6 |
| Release coat, solids | 0.90 | 19.9 |
| Primer | 0 | 0 |
| Water in the release coat | 17.10 | 377.3 |
| **Total** | **67.46** | **1,488.4** |

| Out, kg | Per 1,000 m² | Per t net tape |
| --- | ---: | ---: |
| Tape, net | 45.32 | 1,000.0 |
| Edge trim, 3.75% of the input web | 1.89 | 41.7 |
| Start-up, splice and off-specification web, 6.25% | 3.15 | 69.4 |
| Water vapour | 17.10 | 377.3 |
| **Total** | **67.46** | **1,488.4** |

- **Sensitivity:** at 5% waste, film falls to 641 kg and adhesive to 393 kg per tonne, and waste to 53 kg. With the 4% width loss below, that leaves only 1% for all other waste.
- **Cross-check:** the waste is 0.005 kg/m², the bottom of the 0.005–0.1 kg/m² range for solvent-based plants [B, p. 255]. Those tapes are often heavier, so this supports the order of magnitude only.
- **Adhesive fume and cleaning losses** are left out of the balance and are **OPEN**.

**Where the width goes.** Rolls are cut from the whole web in one pass, with no gap between neighbours (ASSUMED). A 1,500 mm web holds 31.25 widths of 48 mm, so the trim follows from the number of rolls and cannot be chosen freely (*calculated*):

| Rolls across | Tape width, mm | Residual width, mm | Per edge, mm | Width lost | Decision |
| ---: | ---: | ---: | ---: | ---: | --- |
| **30** | **1,440** | **60** | **30** | **4.0%** | **Reference** |
| 31 | 1,488 | 12 | 6 | 0.8% | Possible only if 6 mm per edge is enough for web wander and uneven coating edges; **OPEN** |

- **All 60 mm is counted as coated edge trim.** No narrower roll is sold from it, and the web is taken as coated to both edges.
- **From width to web area:** 90% of the input web is sold and the slitter keeps 96% of what reaches it. So 0.90 / 0.96 = 93.75% of the input reaches the slitter. The trim is 3.75% of the input, and the other 6.25% is lost before slitting.
- **Per 1,000 m² sold:** 1,111.1 m² coated, 69.4 m² lost before slitting, 1,041.7 m² slit, 41.7 m² trimmed.
- **With 31 rolls** and the same 6.25% loss, total waste would be 7.0% instead of 10%.
- The 10% total is sourced; the pattern and so the split are ASSUMED. A second slitting pass would add trim [H, col. 2, l. 28–32].

**Core and packaging,** all ASSUMED and kept out of the net tonne:

| Item | Assumption | kg per 1,000 m² | kg per t net tape |
| --- | --- | ---: | ---: |
| Paperboard core, 25 g each | 76 mm bore, 3 mm wall, 48 mm long, 700 kg/m³ | 7.90 | 174.2 |
| Carton | 0.3 kg per 36 rolls | 2.63 | 58.0 |
| Pallet, stretch film, labels | **OPEN** | – | – |

There are 316 rolls per 1,000 m², each with 144 g of tape. **Core and carton add 23% to the net mass,** so a dataset "per tonne" must say whether they are included.

## Energy

| Duty | Basis | MJ per 1,000 m² | MJ per t | kW at line rate |
| --- | --- | ---: | ---: | ---: |
| Heat and melt the solid adhesive | 27 → 163 °C, 2.0 kJ/(kg K) | 5.1 | 113 | 18 |
| Evaporate the release water | 2,256 kJ/kg at 100 °C [I]; latent heat only | 38.6 | 851 | 139 |
| **Theoretical heat** | Sum of the two | **43.7** | **964** | **157** |
| Chill-roll cooling | Film and adhesive to 38 °C, 2.0 kJ/(kg K) | 4.0 | 89 | 14 |

*Calculated.* Temperatures are from E, p. 6-16. The heat capacity is **ASSUMED** for both layers. With a 27 °C film the web mixes to 79 °C, cooler than the 96 °C in E, because the adhesive layer here is thinner than the film. The adhesive duty is sensible heat only: the blend is taken as amorphous, with no heat of fusion (**ASSUMED**). Heat losses, dryer air and adhesive kept hot in tanks are not included.

**If the adhesive arrived molten** at 163 °C, the 5.1 MJ would move upstream to the compounder and the theoretical heat here would fall to 38.6 MJ per 1,000 m² (*calculated*). The chill-roll duty would not change. This is not the reference case.

**What published totals say, and why they differ**

- Solvent-based plants average 0.5 kWh/m², range 0.25–1.1 [B, p. 255]. The BREF puts hot-melt coating about 33% lower [B, p. 261]. That gives about **0.34 kWh/m²**, or 7.4 MWh/t (*calculated*).
- The EPA puts hot-melt coating 95% below solvent coating [E, p. 3-31]. Its large toluene line (model plant 3) comes to 0.26 kWh/m², as worked out below, so 5% is about **0.013 kWh/m²** (*calculated*).
- **These differ by a factor of 26.** The BREF totals include building heating and ventilation [B, p. 254], while the EPA models a coating line. Neither should be used as the energy of this process until meter data exist.

**EPA solvent-line benchmark, step by step**

| Quantity | Value | Status |
| --- | ---: | --- |
| Web width × line speed | 1.5 m × 1.2 m/s | E, p. 6-12, model plant 3 |
| Area coated | 1.8 m²/s = 6,480 m²/h | *Calculated*. Cross-check: E gives 39 million m²/y for its large low-solvent lines over 6,000 h/y, or 6,500 m²/h [E, p. 8-47, 8-48] |
| Electricity | 387 kW, so 0.060 kWh/m² | E, p. 6-12; ratio *calculated* |
| Natural gas | 0.0354 Nm³/s = 127.4 Nm³/h, so 0.0197 Nm³/m² | E, p. 6-12; ratio *calculated* |
| Heat in the gas | 10 kWh/Nm³, so 0.197 kWh/m² | Heating value ASSUMED; ratio *calculated* |
| **Total** | **0.256 kWh/m²** | *Calculated* |

This is per m² coated at full speed, before any waste, and it adds electricity and fuel without weighting.

**A later dataset must measure,** in this order:

1. Release-dryer fuel, air flow and exhaust humidity.
2. Total electricity of the coating line, split into drives, melting, corona and chiller.
3. Slitting and packing power.
4. Building heating and ventilation, reported apart from the process.

All four are **OPEN**.

## Variants

**1. Solvent-borne adhesive.** Same dry coat, delivered at 66.7% solvent [E, p. 6-8]:

- 37.6 kg of solvent per 1,000 m², or 830 kg/t (*calculated*).
- Oven air dominates the heat: up to 90% goes into warming dilution air [E, p. 3-27]. The BREF gives 50% of the lower explosive limit as the working maximum [B, p. 251].
- **Recovery on activated carbon** takes about 4 kg of steam per kg of solvent [E, p. 6-27]. Recovering 90% needs 135 kg of steam per 1,000 m² (*calculated*). **Thermal oxidation** instead destroys the solvent and can return heat to the oven.
- Some solvent stays in the tape: 1–5% of that applied [J, table 4.2.2.9-1].
- EU limit range for total emissions: below 1 up to 3% of the solvent input, as a yearly average [B, p. 841]. At 3% that is 1.1 kg per 1,000 m² (*calculated*). The US standard for lines using over 45 Mg/y of volatile organics is 0.20 kg per kg of coating solids or a 90% cut [K].

**2. Waterborne acrylic.** The EPA large model line dries 972 kg/h of wet adhesive to about 338 kg/h [E, p. 6-16], or 1.9 kg of water per kg of dry coat. For the reference coat that is 35 kg of water and 80 MJ of latent heat per 1,000 m² (*calculated*), on top of the release coat. A higher-solids dispersion would cut this; current solids contents are **OPEN**. Exhaust-air recirculation and humidity then set the dryer design.

**3. Radiation-cured acrylic hot melt.** Same mass balance as the reference with an acrylic adhesive. UV curing is used especially for newer acrylate hot melts [B, p. 263]. Lamp power, dose, photoinitiator and any nitrogen blanket are **OPEN**.

**4. Toluene-borne release coat.** At 1.25% solids [G, col. 16, l. 34–35], the 0.81 g/m² coat would bring 71 kg of toluene per 1,000 m² (*calculated*), more than the whole solvent-borne adhesive. The real carbamate coat is probably much thinner; its weight is **OPEN**. A plant like this needs solvent control despite its hot-melt adhesive.

## Wastes, hazards and materials

- **Coated trim** is hard to recycle: H calls it impossible once adhesive is on it [H, col. 2, l. 43–46]. Energy recovery is the **ASSUMED** outlet; its heating value is **OPEN**. Uncoated film trim should be kept separate because it can be re-extruded.
- **Hot-adhesive fume.** EPA tests at 160 °C (320 °F) for 1–5.2 hours gave weight losses from 0.1 to 12.6% [E, p. 3-32]. Extraction at the die and tanks is needed, and loss per tonne is **OPEN**.
- **Adhesive ageing.** Hot adhesive changes with time; limit the hold time and blanket it with inert gas [E, p. 3-31].
- **Other hazards:** burns from melt, roll nips and slitting knives, static on film winding, and ozone from corona treatment.
- **Water:** dryer condensate, if any, and wash water from the release coater are **OPEN**.
- **Materials of construction** are **OPEN**; no source read specifies them.

## Model needs and next step

- **Components:** polypropylene, water, and pseudo-components for adhesive and release solids. Only water needs vapour-liquid data in the reference; the solvent variant adds toluene.
- **Units:** a web stream that carries area and width as well as mass, plus coating, chilling and slitting steps. A mass-only model is enough for an inventory.
- **Reusable steps:** release coating, drying and slitting serve labels, films and coated paper too.
- **Benchmarks:** EPA model plants for the coating line; BREF ranges for whole plants. No open plant balance for this product was found.

**Next deliverable:** a gate-to-gate inventory of the reference on both bases, with the solvent-borne line as its comparison. It needs the brief accepted first. A block flow diagram can go with it; a balanced PFD and 3D are deferred.

**Open data, in order**

1. Metered energy, split as listed above.
2. Release coat: chemistry, dry weight, solids and drying time at line speed.
3. Real waste, split into trim, start-up and off-specification web, and its outlet.
4. A dataset for BOPP film.
5. Measured densities, heat capacities and coat weights to replace the ASSUMED ones.
6. Core, carton and pallet masses for a real roll format.
7. Capacity, site and product specification.

## Source register

Facts are used in our own words. No table, figure or passage is reproduced. A to K were read on 2026-12-28 in the parts listed.

| Ref | Source | Read | Reuse |
| --- | --- | --- | --- |
| A | [US 2015/0111017 A1](https://patentimages.storage.googleapis.com/8d/75/78/cb487a08f15e62/US20150111017A1.pdf), *Packaging tape*, 3M, 2015 | Paras. 0001–0028, 0054–0056, 0071–0073 | Patent; facts only |
| B | [Best Available Techniques reference document on Surface Treatment Using Organic Solvents including Preservation of Wood](https://publications.jrc.ec.europa.eu/repository/handle/JRC122816), JRC122816, 2020 ([archive copy](https://web.archive.org/web/2022id_/https://publications.jrc.ec.europa.eu/repository/bitstream/JRC122816/jrc122816_sts_2020_final.pdf) read) | Chapter 7, p. 245–263; p. 841–842 | CC BY 4.0 |
| C | [EP 1 693 428 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP1693428NWB1/document.pdf), *Adhesive tape produced using a hot-melt technique*, Vibac, 2007 | Paras. 0001–0023 | Patent; one qualitative fact |
| D | [US 6,384,138 B1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6384138), *Hot melt pressure sensitive adhesive composition*, 2002 | Column 8; Examples 1–10 | Patent; facts only |
| E | [EPA-450/3-80-003a](https://www.osti.gov/servlets/purl/6704031), *Pressure Sensitive Tape and Label Surface Coating Industry: Background Information for Proposed Standards*, US EPA, 1980 | P. 3-27 to 3-33, 6-4 to 6-19, 6-27, 7-19, 8-47 to 8-50 | US EPA report; facts only. **Data are over 45 years old** |
| F | [US 6,613,859 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6613859), *Silicone and ionically modified urethane oligomer*, 2003 | Columns 9–14 | Patent; facts only |
| G | [US 6,865,765 B2](https://patentimages.storage.googleapis.com/pdfs/US6865765.pdf), contaminant-removal tape, 3M, 2005 | Columns 14–17 | Patent; facts only. A lint-roller tape, not a carton tape |
| H | [US 6,395,348 B1](https://patentimages.storage.googleapis.com/pdfs/US6395348.pdf), *Method for manufacturing adhesive tapes*, 2002 | Columns 1–2 | Patent; qualitative |
| I | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), heat of vaporisation of water at its normal boiling point | Value query | MIT |
| J | [AP-42 section 4.2.2.9](https://www.epa.gov/sites/default/files/2020-10/documents/c4s02_2j.pdf), *Pressure Sensitive Tapes and Labels*, US EPA, 1982, reformatted 1995 | Whole section | US EPA document; facts only |
| K | [40 CFR part 60, subpart RR](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-60/subpart-RR), sections 60.440–60.442 | Text of 1 December 2026 | US federal regulation |
| L | [Tapes, Adhesive, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a26_085). Section 5, p. 619–623; section 6, p. 623–629 | **Not read for this brief** | Licensed; locators from the issue, no values used |
