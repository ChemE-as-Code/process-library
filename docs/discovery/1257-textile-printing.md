---
stage: design-brief/v1
issue: 1257
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: textiles
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Textile printing (pigment-printed cotton, rotary screen)

Proposed, unreviewed discovery brief for [#1257](https://github.com/ChemE-as-Code/process-library/issues/1257).
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).
Library priority P3. No process ID reserved. Calculation maturity: not assessed.
Engineering review: not assessed.

**Selected case:** pretreated woven cotton of 116 g/m², printed on a rotary screen
machine with an aqueous acrylate-bound pigment paste at 60% coverage, then dried
and fixed with hot air. No washing-off.

Per tonne of printed fabric the screening balance needs 938 kg of fabric and 693 kg
of fresh paste, evaporates 501 kg of water and leaves 130 kg of paste residue.
Cleaning takes about 34 m³ of water. These figures rest on published typical values
and on ASSUMED run data, not on one measured plant.

Numbers in brackets refer to the [source register](#source-register). Page numbers are
the printed ones. *Calculated* values show their arithmetic, ASSUMED values are ours,
and OPEN means that no usable source was found.

## Route table

| System | Fibre | Fixation | Washing-off | Evidence of industrial use |
| --- | --- | --- | --- | --- |
| **Pigment, rotary screen (selected)** | Almost any, by far the most common technique for some fibres such as cellulose [1, p. 92] | Hot air [1, p. 92] | Not needed [1, p. 92] | Most of the twelve mills surveyed with a cotton knit printing section print pigments [2, p. 165]. Machine type per mill OPEN. |
| Reactive dye, screen | Cotton, viscose, silk [1, pp. 720, 722] | Steam. The two-step process uses overheated steam, 90 s at 125 °C [1, p. 722] | Needed to remove thickener and unfixed dye [1, pp. 103, 722] | Dye printing, mainly reactive and discharge, dominates in ten of twelve surveyed woven cotton and viscose mills [2, p. 181] |
| Reactive dye, digital inkjet | Cotton, viscose, silk, after padding with urea, bicarbonate and thickener [1, p. 711] | Saturated steam, 102 °C [1, p. 711] | Needed [1, p. 711] | Finnish print house with both digital and screen reactive printing [5, pp. 3–6] |
| Disperse dye, direct inkjet | Polyester [1, p. 711] | Superheated steam, 170–180 °C [1, p. 711] | Needed [1, p. 711] | Direct disperse inkjet is described with dye uptakes [1, p. 712]. Named plant for this variant OPEN. |
| Disperse dye, transfer from paper | Synthetic fibres [1, p. 713] | Heat press above 200 °C, about 1 min [1, p. 713] | Not needed [1, p. 713] | Plants DE042 and FR131, and Transfertex in Kleinostheim [1, p. 714]. Most digital printing is transfer printing on polyester [1, p. 712]. |
| Pigment, digital inkjet | T-shirts mainly [1, p. 711] | Not stated there, OPEN | Not needed [1, p. 711] | Reported as marginal in classical textile printing [1, p. 711]. Newer market share OPEN. |

**Rotary screen against digital.** Rotary and flat screen machines reach up to 2,000 m²/h,
commercial inkjet machines 30–480 m²/h [1, pp. 711–712]. Inkjet leaves no
paste residue and suits short runs [1, p. 711]. Screen printing loses a fixed amount of
paste per colour and run, so the run length decides its waste.

**Why this case.** It is the only system for which we found open sources for the paste
recipe, the paste demand, the residues, the cleaning water and the air emissions.
It also needs no steamer and no washing range, which keeps the first model small.
A reactive case would need fixation, washing water and effluent data that match one recipe.

**Deployment** of the exact configuration stays **unverified**. Plant PT108 (Lameirinho, Guimarães, Portugal [1, p. 942]) is
listed both for low-emission pigment printing [1, p. 724] and for paste recovery on
rotary screens [1, p. 718]. The source does not say that both run on the same line or
on this fabric.

## Reference case

| Item | Value | Basis |
| --- | --- | --- |
| Fabric mass per area | 116 g/m² | Average in a US printing survey [4, Table 4.11-1]. That table names no fibre, so cotton is ASSUMED. |
| Fabric width, speed | 1.14 m, 40 m/min | Typical run in [4, Table 4.11-1, note a] |
| Pretreated state | Desized, scoured, bleached, dry | ASSUMED |
| Run length | 800 m | Upper end of the 400–800 m typical of European batches around 2000 [2, p. 362] |
| Colours | 7 | Fashion designs use 7–10 [1, pp. 714–715] |
| Coverage | 60% | ASSUMED |
| Paste on fabric | 0.60 kg/kg fabric | At 60% coverage, 54.0 kg per 90.0 kg of fabric [2, Table 4.33, p. 363] |
| Drying | 150 °C, 1 min | Pilot stenter, pigment on cotton [2, Table 3.41, p. 197] |
| Fixation | 160 °C, 4 min | Same test |
| Paste supply | Ball recovery system | [1, pp. 716–717] |

An independent check on the paste demand: the US survey gives an average of 0.58 kg of paste
consumed per kg of fabric on rotary screens, with a range of 0.10–1.89 [4, Table 4.11-1].
That figure covers all paste types and does not say whether residues are included.

## Functional unit and boundary

The functional unit is **1 t of printed and fixed fabric at the plant gate**.
*Calculated*: each kg of fabric gains 0.066 kg of dry paste solids, so the printed fabric
weighs 116 × 1.066 = 123.7 g/m² and 1 t covers 1,000/0.12366 = **8,087 m²**.

- **Inside:** paste preparation, printing, drying, fixation, cooling and batching,
  cleaning of screens, squeegees, pumps, pipes, printing blanket and dryer belt.
  Final drying is the drying step after printing, because nothing is washed.
- **Purchased:** pretreated fabric, pigment dispersion, binder, thickener, emulsifier,
  cross-linker, softener, engraved screens, blanket adhesive, water, fuel, electricity.
- **Outside:** spinning, weaving or knitting, pretreatment, dye, pigment and binder
  manufacture, screen engraving, functional finishing, garment making, and treatment
  of wastewater and paste waste.

A softener is part of the paste, but separate finishing baths and their drying are not
included.

## Mass balance

### Inputs to the balance

The paste recipe in mass % is pigment dispersion 4, acrylate thickener 3, emulsifier 1,
binder 12, cross-linker 1, softener 1 and water 78 [1, Table 8.53, p. 927].
It sums to 100. The amounts are products as supplied, and their solids contents are not given.
**ASSUMED**: each supplied product holds 50% non-volatile solids and 50% water. The paste
then has 22 × 0.50 = 11% solids. The solids cannot exceed 22%, the full non-water share
of this recipe.

Paste losses per colour, conventional supply: 2.5–4 kg in the squeegee, 2.5 kg in
pipes and pump, 1–2 kg in the screen, in total 6.5–8.5 kg [2, p. 196].
Ball recovery cuts the supply-system loss from 4.3 to 0.6 kg at 162 cm printing
width [1, p. 717]. The case uses 0.6 + 1.5 = 2.1 kg lost and 4.3 − 0.6 = 3.7 kg
returned per colour. Applying this to a 1.14 m wide fabric, the mid value of 1.5 kg for the screen,
and full reuse of the returned paste are ASSUMED.

*Calculated* for one run:

- Fabric: 800 × 1.14 × 0.116 = 105.79 kg
- Paste on fabric: 0.60 × 105.79 = 63.48 kg
- Residue: 7 × 2.1 = 14.70 kg. Returned paste: 7 × 3.7 = 25.90 kg
- Solids retained: 63.48 × 0.11 = 6.98 kg
- Printed fabric: 105.79 + 6.98 = 112.77 kg, so the scale factor is 1,000/112.77 = 8.867 per t

### Balance per tonne of printed fabric

| Stream | In, kg | Out, kg | Status |
| --- | ---: | ---: | --- |
| Pretreated fabric | 938.1 | | *Calculated* |
| Fresh paste | 693.2 | | *Calculated*, 562.9 applied + 130.3 lost |
| Printed fabric | | 1,000.0 | Functional unit, includes 61.9 of paste solids |
| Water and other volatiles evaporated | | 500.9 | By difference on the paste: 562.9 − 61.9 |
| Paste residue | | 130.3 | *Calculated* from the loss per colour |
| **Total** | **1,631.3** | **1,631.2** | **Residual 0.1 from rounding, 0.0 unrounded** |

The unrounded residual is zero **by construction**: the evaporated line is the applied paste minus the
retained solids. The balance therefore checks the arithmetic, not the process. Fabric moisture is
ASSUMED equal at inlet and outlet. The machine also handles 229.7 kg/t of returned
paste, which cancels inside the boundary.

| Paste component, as supplied | Fresh, kg/t | On fabric, kg/t | In residue, kg/t |
| --- | ---: | ---: | ---: |
| Pigment dispersion | 27.7 | 22.5 | 5.2 |
| Acrylate thickener | 20.8 | 16.9 | 3.9 |
| Emulsifier | 6.9 | 5.6 | 1.3 |
| Binder dispersion | 83.2 | 67.5 | 15.6 |
| Cross-linker | 6.9 | 5.6 | 1.3 |
| Softener | 6.9 | 5.6 | 1.3 |
| Water added | 540.7 | 439.0 | 101.7 |
| **Sum** | **693.2** | **562.9** | **130.3** |

Columns may differ from their sums by 0.2 through rounding. The recipe contains no urea
and no alkali.

Not in the balance, all **OPEN**: paste printed onto the blanket beyond the fabric edge,
residues in mixing tubs, test prints and off-cuts, blanket adhesive, and fibre
lint. The US survey estimated 2.5 cm of overprint on each side [4, Table 4.11-2, note d].

### Sensitivity

Each row reruns the whole balance with one change. All rows are illustrations, not bounds.

| Change | Fabric | Fresh paste | Evaporated | Residue | Cleaning water, m³/t |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base case, kg/t | 938.1 | 693.2 | 500.9 | 130.3 | 34.2 |
| No recovery, 7.5 kg lost per colour | 938.1 | 1,028.4 | 500.9 | 465.5 | 34.2 |
| Half of the returned paste is reused | 938.1 | 808.0 | 500.9 | 245.2 | 34.2 |
| Run of 400 m | 938.1 | 823.5 | 500.9 | 260.7 | 63.7 |
| Run of 10,000 m | 938.1 | 573.3 | 500.9 | 10.4 | 7.1 |
| 10 colours | 938.1 | 749.1 | 500.9 | 186.2 | 46.8 |
| Coverage 25%, 0.25 kg/kg | 973.2 | 378.5 | 216.5 | 135.2 | 35.5 |
| Coverage 90%, 0.90 kg/kg | 909.9 | 945.4 | 728.8 | 126.4 | 33.2 |
| All 22% non-water stays on fabric | 883.4 | 652.8 | 413.4 | 122.7 | 32.2 |

The coverage rows use [2, Table 4.33, p. 363]. Reuse rates of 50–75% are reported for mills
with several paste types [1, p. 718].

**Check against plants.** Three German plants report printing residues for 2016–2018 [1, Table 3.20, p. 313].
Plant DE032 sent 76–102 kg/t of treated textile off site and reused another 156–189 kg/t.
DE025 and DE049 sent 10–20 kg/t off site.
The base case (130 kg/t lost, 230 kg/t returned) has the same order as DE032 and lies above the other two.
The plants' printed share, paste types and run lengths are not given there.

## Water and wastewater

Cleaning water at the end of a run is 350 L per pump and pipe set, 35 L per squeegee and 90 L
per screen. The printing blanket takes about 1,200 L/h and the dryer belt about 400 L/h while
they move [2, p. 196].

*Calculated* for one run: 7 × (350 + 35 + 90) = 3,325 L, plus
(1,200 + 400) × 800/(40 × 60) = 533 L, in total 3,858 L. Per tonne this is
3,858 × 8.867/1,000 = **34.2 m³/t**, or 34 L per kg of printed fabric. Counting belt washing only
during printing, and leaving the volumes unchanged by paste recovery, are ASSUMED. The
wastewater volume is set equal to this intake, by construction.

| Quantity | Value | Basis |
| --- | --- | --- |
| Fresh water for printing, plant data | 17–56 m³/t in four plants, 0–12.9 in PRI9, 724–934 in PRI14 | Per t of textile processed, 2016–2018. Printing system not stated [1, Table 3.17, p. 306]. |
| Wastewater, cotton knit mills with a printing section | 0.4–15 L/kg in ten mills | Whole mill, mostly pigment printing [2, Table 3.20, p. 166]. Excludes TFI 3 (pretreats) and TFI 6 (also reactive printing). |
| COD, same ten mills | 0.2–6 g O₂/kg | Same table and basis |
| COD, this case | **OPEN** | Depends on the share of residue that is rinsed away |
| Total nitrogen, this case | **OPEN** | No urea in the recipe. Ammonia is used as a binder additive [1, p. 723]. |

The calculated water use sits inside the four-plant range but above all ten knit mills.
The run length explains part of this: a 10,000 m run would need 7.1 m³/t.

**COD illustration.** The source gives the paste a COD of about 300,000 "g/kg" [1, Table 8.53, p. 927].
That would be 300 kg of oxygen per kg of paste, which is not physically possible, so we read it as mg/kg,
that is 0.30 kg O₂ per kg (ASSUMED).
If all 130.3 kg of residue were rinsed away, the load would be 130.3 × 0.30 = **39 kg O₂/t**.
The ten mills report 0.2–6 kg/t. Collecting residue dry before rinsing is common practice [1, p. 103],
and the balance assigns the residue to waste for that reason. The actual split is **OPEN**.

**Contrast with reactive printing.** Reactive paste can hold up to 150 g of urea per kg
[1, p. 720]. At an ASSUMED 0.60 kg of paste per kg of fabric this is 90 kg of urea or
90 × 28.013/60.055 = 42 kg of nitrogen per tonne of unprinted fabric. This belongs to a different system and is
not part of the balance.

## Heat and electricity

No source gives metered energy for a pigment printing line. The estimate below is a
screening value for drying and fixing in one hot-air stenter, per tonne of printed fabric.

ASSUMED inputs: feed at 25 °C, evaporation at 100 °C, all volatiles counted as water, liquid water 4.19 kJ/(kg K),
fabric 1.3 kJ/(kg K), air 1.006 kJ/(kg K), exhaust at 150 °C, atmospheric pressure, no
wall losses, no heat recovery. The latent heat is 2,256.5 kJ/kg at 99.97 °C [6].

| Term | Calculation | GJ/t |
| --- | --- | ---: |
| Heat and evaporate water | 500.9 × (4.19 × 75 + 2,256.5) | 1.288 |
| Heat fabric to 160 °C | 1,000 × 1.3 × 135 | 0.176 |
| Heat air, 0.10 kg water/kg dry air | 500.9/0.10 × 1.006 × 125 | 0.630 |
| **Sum** | | **2.09** (0.58 MWh/t, 0.58 kWh per kg) |

The humidity decides the air term. At 0.15 kg/kg the sum is 1.88 GJ/t, at 0.05 kg/kg it is
2.72 GJ/t. The recommended range is 0.10–0.15, and 0.05 is not unusual in poorly controlled
stenters [2, p. 373].

| Comparison | Heat | Electricity | Basis |
| --- | --- | --- | --- |
| Four printing plants, 2016–2018 | 1.17–4.68 MWh/t | 0.19–0.86 MWh/t | PRI4, PRI6, PRI10, PRI15, per t of textile processed, printing system not stated [1, Table 3.17, p. 306] |
| Outlier plant PRI14 | 34–39 MWh/t | 2.6–3.0 MWh/t | Same table |
| One stenter drying pass, viscose | 226 kWh gas per 1,000 m, 2.3 kWh/kg | 14 kWh per 1,000 m, 0.14 kWh/kg | Fabric of about 100 g/m, not printed [2, Fig. 3.9, p. 178] |

The screening value is lower than every plant figure. It leaves out losses, idle running,
hot cleaning water and building heat. Do not use it as the plant demand.
The plant heat demand for this case is **OPEN**, and so is its **electricity**: screens, blanket
drive, fans, pumps and exhaust treatment have no matched source. For orientation, the plant range equals
0.19–0.86 kWh of electricity per kg of textile.

## Air emissions from drying and fixation

| Substance | Value per kg of textile | Basis |
| --- | --- | --- |
| Organic carbon, measured in a mill | 0.2 g C drying at 150 °C + 0.1 g C fixing at 160 °C, 5 min | Pigment on cotton, site A [2, Table 3.41, p. 197] |
| Organic carbon, pilot stenter | 0.4–4 g C | Pigment on cotton at the case temperatures, depends on recipe [2, Table 3.41, p. 197] |
| Organic carbon by thickener | 2.37 g C with hydrocarbons, 1.19 with polyethylene glycol, 0.36 as powder | [1, Table 4.84, p. 724] |
| Formaldehyde | Below 0.4 g with the powder recipe | At 20 m³ of air per kg [1, p. 724] |
| Ammonia | Below 0.6 g with optimised paste | At 20 m³ of air per kg [1, p. 724] |
| Burner CO₂ and NOx | **OPEN** | Follow from the fuel demand |

Mineral oil in synthetic thickeners can release up to 10 g C/kg [1, p. 723]. The emissions
of the selected recipe are **OPEN**, because its thickener type is given only as acrylate.
Organic emissions are part of the 500.9 kg/t evaporated and not a separate output.

The EU conclusions of 2022 set levels of 1–5 mg/Nm³ for formaldehyde,
3–40 mg/Nm³ for total volatile organic carbon and 3–10 mg/Nm³ for ammonia, each with
conditions in the footnotes [3, Tables 1.5 and 1.7, pp. 145–147]. Compliance is not assessed.

## Interfaces

- Textile auxiliary formulations ([#1255](https://github.com/ChemE-as-Code/process-library/issues/1255))
  would supply the binder, thickener, cross-linker and softener.
- Textile dyeing and finishing ([#1256](https://github.com/ChemE-as-Code/process-library/issues/1256))
  would supply the pretreated fabric and take any separate finishing step.
- [Disperse dyes](953-disperse-dyes.md) covers the colourant for transfer and polyester printing.
  It does not feed the selected case.
- [Dyehouse wastewater treatment](958-textile-dye-wastewater.md) is based on indigo wastewater.
  Its results do not transfer to rinse water with pigment and acrylate binder.
- [Printing inks](1221-printing-inks.md) covers an oil-based news ink, which is not a
  textile paste.

## Hazards

**Not assessed.** Topics to cover later: formaldehyde, monomer and ammonia release in the
stenter, flammable vapour where a paste contains white spirit or mineral oil, oil and lint
fires in exhaust ducts, dust from powder thickeners, and nip points on the
printing machine.

## Open questions

1. Solids contents of the pigment, binder and thickener products. This sets the retained mass.
2. Metered fuel and electricity of one pigment printing line, with fabric weight and coverage.
3. The share of paste residue that reaches the wastewater, with matched COD and nitrogen.
4. Printed share, paste type and run length behind the plant data in [1].
5. A named plant running this configuration on cotton.
6. Losses in mixing tubs, test prints, overprint and off-cuts.
7. A recipe and emission test for the same thickener.
8. Current shares of pigment, reactive and digital printing from an open source.

US patents with weighed print pastes were searched for as a source for item 1. Google Patents and the
USPTO server refused our automated requests on 30 December 2026, so none was read.

**Next step towards an entry.** Get data sheets or a mill record that settle items 1 and 2 for
one paste and one fabric. Then rerun this balance, and model paste mixing, printing, stenter and equipment
washing as four units with coverage, run length and number of colours as parameters. Add
reactive printing as a second case only when steaming and washing data match one recipe.

## Source register

| No. | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| 1 | Roth et al., [Best Available Techniques Reference Document for the Textiles Industry](https://publications.jrc.ec.europa.eu/repository/handle/JRC131874), Joint Research Centre, 2023, [doi:10.2760/355887](https://doi.org/10.2760/355887). Read as the [archived PDF](https://web.archive.org/web/20250705075130/https://publications.jrc.ec.europa.eu/repository/bitstream/JRC131874/JRC131874_01.pdf). | Routes, recipe, paste recovery, plant water and energy, residues, air emissions | CC BY 4.0, stated in the document. Values restated, no table copied. |
| 2 | European Commission, [Reference Document on Best Available Techniques for the Textiles Industry](https://web.archive.org/web/2022/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/txt_bref_0703.pdf), July 2003, archived copy | Paste demand, losses, cleaning water, mill effluents, air emissions, stenter data | Commission document, reuse with acknowledgement under Decision 2011/833/EU. Facts restated. |
| 3 | [Commission Implementing Decision (EU) 2022/2508](https://eur-lex.europa.eu/eli/dec_impl/2022/2508/oj/eng), OJ L 325, 20 December 2022, pp. 112–161 | Emission levels to air | EUR-Lex reuse under Decision 2011/833/EU, with acknowledgement |
| 4 | US EPA, [AP-42, Section 4.11, Textile Fabric Printing](https://www.epa.gov/sites/default/files/2020-10/documents/c4s11.pdf), August 1982, reformatted January 1995 | Fabric weight, width, speed, paste pickup, overprint | US federal government work, public domain in the US |
| 5 | Kujanpää and Nors, [Environmental performance of future digital textile printing](https://sarjaweb.vtt.fi/julkaisut/muut/2014/VTT-CR-04462-14.pdf), VTT-CR-04462-14, 2014 | Evidence that digital and screen reactive printing run in one print house. No numbers used. | Public report, no open licence found. Cited only. |
| 6 | Bell and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), module `iapws` (IAPWS-95) and `elements` | Latent heat of water, atomic masses for urea | MIT |

The Ullmann chapter named in the issue was a lead only. It was not read and gives no value here.
