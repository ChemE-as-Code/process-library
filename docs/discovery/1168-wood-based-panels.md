---
stage: design-brief/v1
issue: 1168
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: wood products
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Wood-based panels · raw particleboard (#1168)

**P3 · discovery only.** Choose **1 m³ of uncoated, sanded particleboard**
for dry interior furniture, ASSUMED 18 mm thick and 650 kg/m³ as shipped
(density midpoint from [1], Table 1.1). One kilogram represents 1/650 m³.
Particleboard has both an existing screening activity and separate survey
data for indirect dryers [1]. Qualification to P2 and deployment of this
specific configuration remain **OPEN**.

Keep dry-process MDF as a fibre-refining variant with different power and
resin application needs. Plywood would require veneer peeling, sheet drying,
gluing and lay-up in place of particle preparation and mat forming [4].
Neither inherits this balance.

## Mill boundary

Receive debarked roundwood or chips, chip logs, flake and screen the furnish,
dry indirectly, then blend with aqueous urea-formaldehyde (UF), hardener and
wax. Form a mat, hot press, cool, sand and trim, then package at the mill
gate [2]. Include the heat plant. Packaging materials are **OPEN** and
excluded from net board weight. Exclude forestry, inbound freight, upstream
adhesive manufacture, laminating, installation and preservative treatment
(both the optional blender addition flagged in #1168 and subsequent treatment).

Use [amino resins](846-amino-resins.md) for the future UF supply interface,
adjusting solution mass to actual solids. MUF or PF substitution requires a
new cure and water balance. The [phenolic resins](1143-phenolic-resins.md)
brief covers solid novolac and cannot directly supply a liquid PF recipe.

## Screening balance

ASSUMED net recipe from [1], Table 3.1, with 7% UF solids, 1% wax and
6% water by finished mass. Allow only the specific hardener from [3]
in place of the survey's broader additive package. Assign the remainder
to oven-dry wood. Transfer the experimental binder proportions from [3]
as an assumption, without fillers. All flows below are kg.

| Stream | Per m³ | Per kg board |
|---|---:|---:|
| Wet wood received | 1117.818 | 1.71972 |
| Of which dry wood | 558.909 | 0.85986 |
| UF solution | 70 | 0.107692 |
| Of which UF solids | 45.5 | 0.070 |
| Ammonium sulfate solution | 0.910 | 0.0014 |
| Of which dry hardener | 0.091 | 0.00014 |
| Wax, ASSUMED neat | 6.5 | 0.010 |
| Dryer evaporation | 533.758095 | 0.8211663 |
| Press evaporation | 11.469905 | 0.0176460 |
| Board including retained water | 650 | 1 |
| Of which water | 39 | 0.060 |

- Adopt the library's ASSUMED 50% wet-basis feed (water/wet wood),
  equivalent to 100% dry basis (water/dry wood). ASSUMED dryer exit
  4.5% dry basis, near the layer moistures in [3]. This leaves
  558.909 × 0.045 = 25.150905 kg water/m³.
- UF at 65% solids brings 24.5 kg water. Dry hardener is
  45.5 × 0.002 = 0.091 kg, bringing 0.819 kg water at 10% strength [3].
  Press loss = 25.150905 + 24.5 + 0.819 − 39. Dry solids total 611 kg.
- ASSUMED steady state with all sanding dust and reground trim returned
  to forming, bypassing drying. Gross recycle rates **OPEN**. No purge,
  combustion or fresh binder allowance for recycle in this limit.
  Net residual = 1117.818 + 70 + 0.910 + 6.5 − 650 − 533.758095
  − 11.469905 = **0 kg/m³**. This bookkeeping omits cure chemistry,
  trace releases and handling losses. Verify recycle suitability and yield.

## Utilities and air

Use [1], Table 3.2, PB column, specific consumption rows and notes 1–2.
ASSUMED midpoints are scenarios across installations. Interpret the heat
figures as loads delivered by an indirect steam system for this calculation.
The survey reports gross consumption, so confirm metering boundaries before
applying a boiler correction to plant data.

ASSUMED natural gas boiler at 80% efficiency on lower heating value (LHV),
with distribution losses included. Efficiency is a sensitivity assumption,
**OPEN** for verification. Fuel input equals delivered heat divided by efficiency.

| Operation | Delivered kWh/m³ | Boiler input kWh LHV/m³ | Input MJ LHV/kg |
|---|---:|---:|---:|
| Indirect dryer | (460 + 600)/2 = 530 | 530/0.80 = 662.5 | 3.6692 |
| Press | (50 + 140)/2 = 95 | 95/0.80 = 118.75 | 0.6577 |

Together 781.25 × 3.6 = 2812.5 MJ LHV/m³. Count boiler CO₂ as
fossil throughout. No own bark or biogenic fuel is fired.

Site electricity = (70 + 240)/2 = **155 kWh/m³** (0.23846 kWh/kg).
Allow 10 for indirect drying and (20 + 60)/2 = 40 for pressing in
kWh/m³. The remaining 105 covers particle preparation, sanding and other
auxiliaries together. Separate flaker and sander readings are **OPEN**.
There is no MDF fibre refiner on this line.

**OPEN** for both formaldehyde and VOCs from each of dryer and press [2].
Obtain separate controlled exhaust flows and concentrations with oxygen
reference, wet/dry basis, moisture, normal temperature and pressure,
VOC reporting convention and corresponding production rate.

## Reconciliation with the library

The global climate screening activity `particleboard` in
`lci/open/wood-products.yaml` uses 1.71 kg wet chips and 0.07 kg UF
solids per kg with the same site power. The smaller additive allowance
here raises wet wood by 0.00972 kg/kg. The activity omits explicit wax,
hardener, water removal and recycle. Its site heat midpoint of 955 kWh/m³
is split 80% biomass steam and 20% market heat. Our 625 kWh/m³ delivered
covers two operations only. The difference between survey midpoints cannot
establish an auxiliary duty. A future entry needs matched mill meters,
fuel mix, solids-corrected adhesive supply, measured losses and stack data
before replacing the screen. Avoid charging both site and unit utilities.

## Source register

1. European Commission JRC, [Wood-based Panels BREF, 2016](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/WBPbref2016_0.pdf#page=88),
   Table 1.1, Tables 3.1–3.2 (printed pp. 67–68), §3.1.4.
   EU reuse with acknowledgement subject to third-party rights.
   Only factual inputs and original calculations used here.
2. US EPA, [AP-42 particleboard background report](https://gaftp.epa.gov/ap42/ch10/s062/bgdocs/b10s06-2.pdf#page=15),
   §§2.2–2.3, process description and emission sources.
   Public agency report. Contractor rights reserved where applicable,
   factual route summary only.
3. [Materials 15 (2022), 4430](https://www.mdpi.com/1996-1944/15/13/4430),
   §2, particle moisture and adhesive preparation paragraphs adjacent to
   Table 1. CC BY 4.0, experimental facts only. Low-density laboratory
   boards provide a formulation proxy, leaving industrial dosing **OPEN**.
4. US EPA, [AP-42 plywood manufacturing](https://gaftp.epa.gov/ap42/ch10/s05/final/c10s05_sept1997.pdf),
   §10.5.2, opening paragraph. US federal works are public domain in
   the US. Only process facts used, excluding third-party material.
