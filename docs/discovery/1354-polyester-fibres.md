# Polyester fibres from purchased PET chips

[Issue #1354](https://github.com/ChemE-as-Code/process-library/issues/1354) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed. No process ID is reserved.

**Start with purchased fibre-grade polyethylene terephthalate (PET) chips and end at wound fully drawn yarn (FDY).**
This keeps drying and remelting visible for comparison with the open inventory [3]. Polymerisation, chip manufacture,
packaging materials, texturing and fabric production are outside the gate.

## Product and route choice

The **ASSUMED** reference grade is bright, undyed PET FDY, 150 dtex across 80 continuous filaments,
with 0.9% retained dry spin finish and 0.1% water by mass of conditioned yarn. The functional unit is **1 t
(1,000 kg) of saleable yarn** on packages at the winding plant gate, excluding cores. These are screening choices.
The dull slub yarn example in [2] motivates the count and finish target, but its modified chips and uneven filament
profile differ from the reference. Its oil application rate alone cannot establish retained solids.

| Feed route [1] | Operations inside the gate | Demonstrated scale |
| --- | --- | --- |
| Purchased chips, reference | Dry, remelt and meter to spinning packs | **OPEN**. The patent gives thread speeds without verified plant output for this grade. |
| Direct melt | Accept hot fibre-grade melt at the polymer plant transfer line, filter and meter to the same packs | **OPEN**. EPA describes the route but a site and sustained grade-specific throughput remain unverified. |

Direct spinning avoids chip handling and remelting. Compare it only after accounting for the enthalpy of incoming
melt and the upstream operations avoided. Neither route includes making PET.

## From chips to packages

EPA [1] supplies the route outline. The following operating windows come from the preferred method in [2],
steps A–D. Transferring them to bright FDY is **ASSUMED**.

- **Drying (A).** Precrystallise at 165–170 °C for 16–30 min, then dry at 170–175 °C for 5–8 h.
  Check residual moisture before melting to limit hydrolysis. The acceptance limit is **OPEN**.
- **Extrusion and spinning (B–C).** Bring the screw extruder melt to 290–295 °C. Filter and meter it
  to packs operating at 18–20 MPa. Extrude through spinneret holes. Hole geometry for bright yarn is **OPEN**.
- **Quench and finish (D).** Cool with annular air at 20–25 °C and 70–80% humidity. Apply finish by nozzle
  before drawing. The reported oil application range is 0.8–1%.
- **Draw, heat set and wind (D).** Run the first heated roll at 65–80 °C and 1,400–1,600 m/min,
  the second at 108–118 °C and 2,800–3,200 m/min. The midpoint speed ratio is 3,000 / 1,500 = 2
  (*calculated*). Assume the hotter roll provides thermal setting (**ASSUMED**). Residence time and
  resulting shrinkage are **OPEN**. Wind at 2,800–3,200 m/min.

**Staple variant [1].** Gather quenched, finished filaments into tow in cans. Combine and draw the tow,
heat set, crimp for bulk, cut to length and bale. Crimper settings, cut length, bale moisture and yield are
**OPEN**. A bale of short fibres requires its own inventory. Partially oriented yarn for later draw texturing
also leaves at a different stage from FDY.

## Screening balance

All quantities below are kg per functional unit, *calculated* from the grade above and these **ASSUMED**
conditions. Reject 1% of conditioned yarn with the same composition as saleable yarn. Receive 2 kg of water
with the chips, remove it all in drying and supply finish as a 10% solids emulsion. Retain all finish solids
on good and rejected yarn. Ignore purge, dust, oil mist and internal recycling. Air and recirculating utilities
are excluded except for net water transfer.

| Stream | Calculation | kg |
| --- | --- | ---: |
| Gross yarn | 1,000 / 0.99 | 1,010.101 |
| Dry PET in chips | 0.990 × gross yarn | 1,000.000 |
| As-received chips | Dry PET + 2 | 1,002.000 |
| Dry finish | 0.009 × gross yarn | 9.091 |
| Finish emulsion | Dry finish / 0.10 | 90.909 |
| Water retained across both yarn streams | 0.001 × gross yarn | 1.010 |
| Water leaving with air | 2 + 0.90 × emulsion − retained water | 82.808 |
| Waste fibre | Gross yarn − 1,000 | 10.101 |

Saleable yarn contains 990 kg PET, 9 kg finish and 1 kg water (*calculated*).
**Closure** (*calculated*) is 1,002.000 + 90.909 = 1,000 + 10.101 + 82.808 = 1,092.909 kg.
Dry PET matches the saleable mass only because assumed losses offset finish and moisture.

## Inventory and overlap

The pooled `polyester-fibre` activity [3] assumes 1.0 kg chips and 1.0 kWh electricity per kg fibre.
Here chips are 1.002 kg/kg as received or 1.000 dry (*calculated* by dividing by 1,000).
Electricity for drives, extrusion, drying and air conditioning is **OPEN**. Purchased heat for drying,
melt distribution and heated rolls is also **OPEN**. The temperatures give no utility split or specific demand.
The inventory's electricity assumption remains unverified and omitted heat cannot be taken as zero.

For a future revision, distinguish chip FDY, direct FDY and staple. Specify chip moisture, add finish and
waste flows, and meter utilities by route before changing the factors. No inventory change is proposed from
the assumed yield alone.

- `pet-1` [4] finishes with solid-state polycondensation for bottle grade. Its product is unsuitable as a
  confirmed fibre feed without viscosity and additive qualification. Check a melt take-off before chip cutting
  for direct spinning and qualify separately purchased fibre chips for the reference.
- [#991](991-polyamide-fibre.md) shares drawing and winding equipment. PA6 moisture uptake cannot set PET composition.
- [#993](993-polyolefin-fibre.md) shares tow finishing with the staple variant but uses polypropylene.
- [#1198](1198-nonwoven-fabrics.md) forms a bonded web directly, outside either product gate.
- [#1029](1029-high-performance-fibres.md) uses para-aramid solution spinning with acid recovery.

**Keep P3.** Before opening a folder, obtain a producer specification for chips and conditioned FDY,
a named operating line with sustained throughput, validated draw and setting conditions, measured finish pickup,
dryer and quench water balances, scrap disposition and separate electricity and heat records per saleable tonne.
The route is documented but deployment and the largest utility assumptions remain unresolved.

## Source register

1. US EPA, [AP-42, Synthetic Fibers](https://www.epa.gov/sites/default/files/2020-10/documents/c06s09.pdf#page=11),
   §6.9.5, polyester discussion and process diagram.
2. [CN104831375A](https://patents.google.com/patent/CN104831375A/en), English translation, description,
   preferred conditions for steps A–D and the 150 dtex slub yarn embodiment. Indexed excerpts only.
3. Repository `lci/open/fibres-textiles.yaml`, `polyester-fibre` inputs and source notes.
4. Repository `processes/pet-1/DESIGN.md`, opening scope and D-001.
