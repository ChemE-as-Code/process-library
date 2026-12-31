# Dispersions: aqueous carbon black concentrate

[Issue #1325](https://github.com/ChemE-as-Code/process-library/issues/1325) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Calculation maturity: not assessed. Review: not assessed. No process ID reserved.

**Recommendation: model a water-based carbon black concentrate with about 40% black, made in batches by premixing and
bead milling.** Users such as paint, paper and fibre makers buy it to colour their product without handling black dust.
Nothing reacts. One tonne takes 395 kg of black, 50 kg of dispersant solution, 50 kg of glycerol, 5 kg of thickener
solution and 500 kg of water [1].

- **Recipe and water: usable.** One Chinese permit report gives a full yearly balance for a 1,000 t/a plant [1].
- **Electricity: weak.** The same report implies 411 kWh/t for the whole site. A second plant implies at most 100 kWh/t.
  Milling alone has no usable source.
- **Deployment: partly shown.** The product is on sale [2]. The plant in [1] had only reached trial production before
  it moved, so its figures are design values, not measurements.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks
our arithmetic, and **OPEN** marks what we could not source. Percentages are by mass and tonnes are metric.

## Why this product

"Dispersions" names a state of matter, not a product. Here, dispersing a solid in water is the whole process, and the
main feed is already in the library.

| Candidate | Decision |
| --- | --- |
| **Aqueous carbon black concentrate** | **Selected.** Feed from `carbon-black-1`, subject to the grade check below |
| Aqueous titanium dioxide slurry | Not selected. `titanium-dioxide-1` stops at raw pigment, before the surface treatment and milling that a finished pigment needs. See the [paint brief](1135-paints-coatings.md). A possible later variant |
| Dispersing agents | Covered by [#955](955-dispersants.md) (polycarboxylate ether) and [#1499](1499-naphthalenesulfonate-formaldehyde-condensates.md). Here they are a purchased feed |
| Colloidal silica | Covered by [#927](927-colloids.md). The particles are grown from solution, not ground |
| Bitumen emulsion | Covered by [#967](967-emulsions.md). Liquid droplets, not a solid |
| Polyurethane dispersion | Covered by [#1517](1517-polyurethane-dispersions.md). The polymer forms during the process |
| PVC paste resin | Covered by [#1666](1666-paste-pvc.md). Sold as a dry powder |
| Pigmented paint | Covered by [#1135](1135-paints-coatings.md). It contains a binder and is sold ready to use. This concentrate has no film-forming binder and is a feed for such products |

Two more briefs use carbon black in other carriers: [black masterbatch](1311-colorants-for-plastics.md) in polyethylene
and [news ink](1221-printing-inks.md) in mineral oil.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Carbon black | 39.5% | *Calculated* from [1, p. 9]. The report says "carbon black and other pigments"; all black is **ASSUMED** |
| Non-volatile solids, without glycerol | About 42% | *Calculated*: 395 + 27.5 + 2 = 424.5 kg/t, with dispersant at 55% solids (**ASSUMED**, midpoint of the 40–70% in [1, p. 7]) |
| Density | About 1.24 kg/L | *Calculated* with **ASSUMED** densities in kg/L: black 1.8, glycerol 1.26, dispersant solids 1.5, thickener solids 1.1, water 1.0 |
| pH, viscosity, particle size, grit | **OPEN** | [1] gives no sale specification |
| Storage | At least 12 months at 5–30 °C, protected from frost; stir before use | Supplier statement for a comparable range [2, p. 3] |
| Package | Drums or 1,000 L containers | [2, p. 4] |
| **Functional unit** | **1,000 kg net of filtered dispersion with 395 kg of carbon black, in drums at the plant gate** | Our choice |

**A commercial grade supports this composition.** DERUSSOL 345 lists 45% furnace black, 48% solids, pH 9.5 and 1,270 g/L
[2, p. 4]. The supplier calls these guideline values, not a specification. The 3% that is not black equals 6.7% of the black
(*calculated*). The recipe in [1] gives 7.0% dispersant solids on black (*calculated*, 27.5 / 395), so the two agree.

**State the black content with every figure.** The ten grades in [2, p. 4] run from 20% to 45% black, so a tonne of
product can hold very different amounts of pigment.

## Routes and demonstrated scale

| Route | Evidence | Decision |
| --- | --- | --- |
| **High-speed premix, then bead mill** | Lishui (China): 1,000 t/a design with seven 0.3 m³ mixing tanks and ten horizontal mills [1, p. 6]. Trial production only before the move [1, p. 12]. Hangzhou Hangsen (China): 2,000 t/a of black textile paste planned, on three 5 m³ tanks and mills shared with a white paste [3, pp. 34, 37, 39] | **Reference** |
| High-shear dispersion only (rotor-stator) | A patent offers it as an alternative to the bead mill, with a centrifuge to remove very coarse particles [4, col. 4]. Laboratory scale. Plant scale **OPEN** | Variant for easy blacks. Orion lists the dissolver mainly for premixing [5, p. 6] |
| Phase inversion | This turns a melt or solution of resin into droplets in water. Dry carbon black has no such liquid phase (our judgement) | Not applicable |

**Laboratory support.** A Leeds study milled 100 g batches of black in water without a binder, at 23% and 31% black. Most
of the drop in viscosity came in the first hour, and three hours was enough [6, sections 2.3 and 4.1]. This time does not
transfer to a plant mill.

**Grade check.** `carbon-black-1` makes pelletised furnace black. Orion says beaded black gives less dust but is harder to
disperse than powder, and lists bead mills for powder [5, p. 6]. Whether the pellets suit this route, or need a longer
premix, is **OPEN**.

## Process and boundary

1. Stir water, dispersant, thickener and part of the glycerol in a high-speed mixer for about 2 h [1, p. 10].
2. Add the black in a closed charging room with a bag filter, and disperse it.
3. Pump through the bead mills with water cooling. Add the rest of the additives and mix for 1.5 h [1, pp. 10–11].
4. Filter, check and fill. [1] shows no filter. [3, p. 37] uses filters before filling, and [4, col. 4] a 100 µm sieve,
   which also holds back broken beads.

The report allows 5 h per batch from charging to filling, and two batches a day [1, p. 11]. Seven tanks of 0.3 m³ over
300 days then give 1,260 m³/a (*calculated*). The report calls this 1,260 t, so it takes 1 t/m³ and full tanks. Hangsen
allows 15 h per batch for its black paste [3, p. 39].

| Boundary | Items |
| --- | --- |
| Purchased | Carbon black, dispersant solution, glycerol, thickener solution, water, biocide, electricity, drums, grinding beads |
| **Inside** | Storage, charging and dust collection; premixing; milling and cooling; filtration; filling; cleaning |
| Leaves as product | Filled dispersion. No co-product |
| Leaves as waste or emission | Black dust, empty pigment bags, filter residue, off-spec batches, worn beads, evaporated water |
| Outside | Making the feeds, off-site waste treatment, transport, and use in paint, paper or fibre |

**Biocide.** [1] lists none. One patent adds 25 g of a commercial preservative to 5,000 g of a 10% black dispersion, or
0.5% of the product as supplied [7, para. 0020]. That is an ink-jet recipe at a lower black content. Type and dose here
are **OPEN**.

## Screening balance per tonne of product

*Calculated* from the yearly balance of the 1,000 t/a plant [1, pp. 6, 9], so 1 t/a equals 1 kg/t.

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Carbon black | 395 | Dispersion | 1,000 |
| Dispersant solution, 40–70% solids | 50 | Black dust to air | 0.0145 |
| Glycerol | 50 | Black dust collected as waste | 0.0855 |
| Thickener solution, 40% polyurethane | 5 | | |
| Water, including reused wash water | 500.1 | | |
| **Total** | **1,000.1** | **Total** | **1,000.1** |

- **Dispersant.** The report names a sodium salt of methylene-bridged dinaphthalenesulfonic acid [1, p. 7]. This is the
  same family as the condensates in [#1499](1499-naphthalenesulfonate-formaldehyde-condensates.md).
- **Water in the product.** 365 kg fresh plus 135 kg reused wash water gives 500 kg [1, p. 9]. With the water in the
  dispersant and thickener solutions the product holds about 525 kg (*calculated*).
- **Cleaning.** Tanks are washed daily with 150 kg/t. About 15 kg/t is lost and 135 kg/t goes into later batches, so no
  wash water is discharged [1, pp. 9, 31]. This works for one colour. The solids it carries are not counted in [1].
- **Mill cooling.** 50 kg/t of make-up water [1, p. 9].
- **Bags.** 7,900 contaminated bags a year, or 1.58 kg/t, go to hazardous waste [1, p. 39].
- **Dust.** An emission factor of 0.1 kg/t of product, with 90% capture and 95% removal [1, p. 29]. It is not a
  measurement.

**The balance leaves out rejects.** It has no line for filter residue, off-spec batches or worn beads. Hangsen expects
0.717 t/a of filter residue [3, p. 96]. Spread over its 11,000 t/a of new liquid products, that is 0.07 kg/t
(*calculated*), which looks low for a pigment paste. Off-spec rate and bead wear are **OPEN**. Each 1% of product
scrapped adds about 4 kg/t of black (*calculated*).

## Energy

| Source | Value | What it covers |
| --- | ---: | --- |
| Lishui [1, p. 6] | 411 kWh/t (*calculated*, 410,900 kWh/a) | Site total, not split by unit. Design value |
| Hangsen expansion [3, p. 41] | At most 100 kWh/t (*calculated*) | 400,000 kWh/a serves five new products. The bound puts all of it on the 4,000 t/a of milled pastes |
| Milling alone | **OPEN** | A search extract of US 12,606,710 mentions 100 kWh/t for a 30% modified black in a laboratory bead mill. The patent file did not download completely, so we have not read it and do not use the value |

The two plants differ by a factor of four or more. The difference is not explained, and black content may be one reason.
Use 411 kWh/t as an upper screening value and 100 kWh/t as a sensitivity.

**The mill must be cooled.** 100 kWh/t would heat the paste by about 136 K if no heat were lost (*calculated*, with an
**ASSUMED** heat capacity of 2.64 kJ/(kg K)). A milling patent prefers to stay below 30–40 °C [7, para. 0010]. Cooling therefore
belongs in the first flowsheet.

## Values not used

- **Hangsen's black content.** The report gives 800.08 t/a of carbon black on one page [3, p. 73] and 80.012 t/a on
  another [3, p. 95]. For 2,000 t/a of paste that means 40% or 4% black. The bag count fits the lower figure. The recipe is
  withheld.
- **Lishui's total water.** The energy table lists 1,740 t/a [1, p. 6], the water diagram 865 t/a [1, p. 9]. We use the
  diagram, because its streams add up.
- **Lishui's drums.** 2,475 new drums a year [1, p. 6], plus reused feed drums. At 200 kg each, 1,000 t would need 5,000
  drums (*calculated*). Drum size is **OPEN**.

## Recommendation

**Keep P3 and do not open a folder yet.** The recipe is good enough for a first balance. Energy and losses are not, and
they are most of what this plant adds to its feeds. Carbon black will probably dominate the footprint, so the link to
`carbon-black-1` matters more than the mixing steps (our judgement, not calculated).

Close these gaps first:

1. **Milling energy:** a metered kWh per tonne at a stated black content and fineness, from a mill supplier or producer.
2. **Black grade:** confirm that a pelletised furnace black disperses on this route.
3. **Sale specification:** fineness, viscosity, pH and storage limits for one named grade.
4. **Losses:** filter residue, off-spec batches, bead wear and wash solids from a plant record.
5. **Biocide:** type, active content and dose.
6. **Deployment:** a bead-milling plant with reported output, not only a design figure.

If a folder follows, [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) covers batch plants. The premix,
milling and filling steps could later serve a titanium dioxide variant.

## Source register

Pages are those printed in the document. For [1] and [3] the PDF page is two and three higher. All were read for facts
only; no text, table or figure is copied. Accessed 2026-12-31.

| No. | Source | Used for |
| --- | --- | --- |
| 1 | [Environmental impact report form, relocation of a 1,000 t/a water-based colour paste plant, Lishui Yanye New Material Technology, March 2022](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3710/site/attach/0/1cfd918b8128453e999a00d67b6ca947.pdf) (in Chinese) | Recipe, equipment, water, waste, electricity |
| 2 | [Orion Engineered Carbons, Technical Information 1376, DERUSSOL, December 2021](https://orioncarbons.com/wp-content/uploads/2025/03/14_12_21_ti_1376_derussol_emea_web-1.pdf) | Commercial grades, storage, packaging |
| 3 | [Environmental impact report, expansion with water-based coatings and pastes, Zhejiang Hangsen New Materials, 2026](https://static.ltdcdn.com/uploadfilev3/file/0/634/435/2026-04/17751837084789.pdf) (in Chinese; recipe and process description withheld) | Second plant: equipment, electricity, filter residue |
| 4 | [US 6,171,382 B1, *Aqueous carbon black dispersions*](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6171382) | Bead mill, rotor-stator and sieve sequence. Its 15% recipes are for ink-jet ink and are not used |
| 5 | [Orion Engineered Carbons, Technical Information 1375, dispersion guideline, March 2023](https://orioncarbons.com/wp-content/uploads/2023/04/21_03_23_ti_1375_short_dispersion_guideline_emea_web.pdf) | Equipment choice, powder against beads |
| 6 | [M. Ali and L. Lin, *Progress in Organic Coatings* 119 (2018) 1–7](https://doi.org/10.1016/j.porgcoat.2018.02.007), [accepted manuscript](https://eprints.whiterose.ac.uk/127865/3/Paper%202%20Final%20Unmarked%20Version.pdf), CC BY-NC-ND 4.0, facts only | Laboratory milling time |
| 7 | [EP 2 212 385 B1, *Improved micromedia milling process*](https://data.epo.org/publication-server/rest/v1.1/patents/EP2212385NWB1/document.pdf) | Preservative dose, milling temperature |

The Kirk-Othmer chapter "Dispersions" ([encyclopedia record](https://doi.org/10.1002/0471238961)) is named in the issue. We have
not read it; edition, DOI and sections are **OPEN**. Google Patents and a product database (SpecialChem) refused our
requests, and nothing from them is used.
