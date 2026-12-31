# Indoor air pollution control — activated-carbon filter cartridge

[Issue #1273](https://github.com/ChemE-as-Code/process-library/issues/1273) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · no process ID reserved · maturity and review not assessed**
Discovery priority pending qualification. Deployment of the proposed assembly route is unverified.

[Kirk-Othmer](https://doi.org/10.1002/0471238961) supplies only the topic
“Air Pollution and Control, Indoor”. Chapter edition, chapter DOI and relevant
sections remain **OPEN**. No design inputs come from the encyclopedia.

## Product and route screen

Sell a replacement cylinder for removing volatile organic compounds (VOCs)
from building supply or recirculation air. The functional unit is **1,000
accepted cartridges** at the assembly gate, net of packaging (chosen basis).

| Candidate | Commercial evidence and scale | Decision |
| --- | --- | --- |
| Loose granular activated carbon in an annular plastic cartridge | [Camfil product sheet](https://www.camfil.com/dam/files/981/1226781/Product-Sheet-CamCarb-CG-ENG.pdf) documents the cylinder and retaining scrims. The [Canadian data sheet](https://www.camfil.com/dam/files/13023/1626954/Data-Sheet---Canada-%28en-US%29---CamCarb-CG.pdf) lists the CG 3500 VOC for commercial ventilation banks. Annual output **OPEN**. | Select. A discrete replacement part has a published mass and airflow duty. |
| Mixed sorbent room-cleaner cartridge | [IQAir V5-Cell](https://www.iqair.com/products/replacement-filters/v5-cell-f2) is sold as a replacement combining carbon with a chemical sorbent. Production volume **OPEN**. | Reject pending a defensible sorbent split and separate feed specifications. |
| Combined particle and gas filter made by incorporating sorbent in fibrous media | [US EPA technical summary](https://www.epa.gov/sites/default/files/2018-07/documents/residential_air_cleaners_-_a_technical_summary_3rd_edition.pdf) describes residential applications. Factory scale **OPEN**. | Reject because media conversion and particle classification would add a separate qualification task. |

Adopt the Canadian sheet's CG 3500 VOC operating point as the screening
target. Each cylinder is 595 mm long and 148 mm in diameter. A bank of
16 cylinders handles 3,400 m³/h at 175 Pa (sheet note 2), or **212.5 m³/h
per cylinder** (calculated as 3,400 / 16 assuming equal flow). The sheet
lists up to 40 °C and 0–70% relative humidity. Pressure drop alone cannot
establish gas removal. As EPA explains, sorbent performance depends on the
pollutant. Base the gas-removal specification on ISO 10121-2:2014, the
test standard cited in the Camfil product sheet. The challenge gas, inlet
concentration, minimum efficiency, capacity and time to breakthrough at
specified humidity remain **OPEN** for this build.

## Assembly gate and waste

Camfil describes fully welded, adhesive-free ABS cylinders, two TPE
gaskets co-molded with the inlet cap and vibratory filling of the media.

**ASSUMED purchases** include molded ABS cylinders, inlet caps with both
gaskets co-molded, retaining scrims, screened granular activated carbon
and electricity. The library's `activated-carbon-1` supplies a possible coal-based feed. Its granule size,
dust release and dynamic VOC capacity need qualification for this bed.
Exclude carbon manufacture, molding, packaging, the mounting bank, fan
operation and installation. This article treats indoor VOCs, distinct from
the emissions duty of `nox-n2o-abatement-1`, CO₂ separation in
`carbon-capture-1` and the [stone-wool building board](1048-insulation.md).

**ASSUMED step order and operating details**. Fit scrims to the concentric
walls, meter carbon into the annulus under vibration and dust extraction,
then weld the inlet cap in place. Check fill mass, leakage and pressure
drop before release. Collect fines, trim and unreworked rejects as waste.
No saleable co-product identified.

The factory boundary ends with unused cartridges. At replacement outside
that gate, segregate spent cartridges for waste characterization based on
adsorbed contaminants and send to an authorized disposal facility. Local
waste classification, final treatment and spent mass including adsorbates
are **OPEN**. Assign no regeneration credit.

## Screening balance and decision

The Canadian sheet gives **3.8 kg nominal per CG 3500 VOC cylinder**.
Calculated net output is 1,000 × 3.8 = **3,800 kg**. This includes hardware.
For a steady batch with no inventory change, let C be retained carbon in kg
and W total material losses in kg, including any uncaptured emissions.

| Flow per functional unit | Screening quantity |
| --- | --- |
| Retained carbon | C kg, **OPEN** pending filled and empty weights |
| Retained ABS cylinders, inlet caps with co-molded gaskets and scrims | 3,800 − C kg, calculated by difference |
| Gross purchased materials | C + (3,800 − C) + W = 3,800 + W kg, calculated |
| Waste and emissions | W kg, **OPEN** pending yield and loss measurements |
| Purchased electricity for vibratory filling, extraction, welding and testing | **OPEN** kWh per batch. Ventilation pressure drop cannot supply assembly energy. |

**Keep P3.** Before opening a folder, obtain a line reference with annual
accepted output, a weighed bill of materials, welding method, measured
rejects and dust losses, and metered utilities per accepted batch. Require
a breakthrough curve from an ISO 10121-2:2014 test and a separate pressure-drop
test, both with the proposed carbon grade. Confirm a disposal route for the intended contaminant load.
