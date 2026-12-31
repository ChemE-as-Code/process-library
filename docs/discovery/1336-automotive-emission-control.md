# Automotive emission control — bare cordierite substrate

Unreviewed discovery brief for #1336. Maturity is not assessed. No process ID is reserved.

The saleable item is an inspected, fired cordierite cylinder with open square
channels for a catalyst coater. The functional unit is **1,000 kg of accepted
bare substrates** at the factory gate (chosen basis). Target 400 cells/in²
from the extrusion example [A], ASSUMED retained after firing. ASSUMED fired
dimensions are 100 mm diameter by 150 mm long, with 0.15 mm walls and 35%
open porosity within the walls, excluding the channels. These are screening
targets pending a buyer specification.

## Scope and deployment

| Product | Where the work belongs |
| --- | --- |
| Bare flow-through ceramic | This brief ends before washcoating. No channel plugging. |
| Pd–Rh three-way catalyst | [Brief 857](857-automotive-catalytic-converter.md) buys the body and adds both coatings. Replace its substrate purchase with this supply once, scaling by 511.50/1,000 functional units per m³ coated (857 mass balance, including its coating rejects). Verify finished piece mass and volume before linking. |
| Diesel oxidation and coated SCR catalysts | Coating variants in 857. Confirm substrate compatibility separately for each. |
| Extruded SCR | Active material forms the body itself in 857's separate route. No bare-body purchase. |
| Wall-flow particulate filter | Separate product with alternating plugged channels. Exclude plugging, coating and canning here. |

Corning reports commercial ceramic extrusion, starting its automotive plant
network in Erwin, New York in 1973 [B]. This supports industrial production
of the substrate family. Site throughput and deployment of this exact grade
and batch are **OPEN**. In comparison, a silicon carbide wall-flow filter
would require filter-grade powder and plugging operations. Demonstrated
filter scale is **OPEN** here. Crude SiC production alone cannot establish it.

## Factory boundary

Following the sequence in [A], weigh and blend purchased talc, kaolin,
alumina and methylcellulose, knead with purchased water, extrude through a
honeycomb die, cut, dry, burn out organics, fire to form cordierite and cool.
[A] reaches 1,410 °C in its example. The simplified batch below needs its
own firing trials. Inspect dimensions, blocked cells and cracks and sample
for porosity, strength and thermal expansion before release.

ASSUMED utilities are electricity and natural gas with ambient combustion
and ventilation air. Dryer vapour and kiln exhaust leave to air after
treatment. Track CO₂, water, excess air, CO, organics, NOx and dust.
Collect trim, filter fines, rejected bodies and treatment residues as waste
pending recovery evidence. Cleaning effluent goes to treatment. No
co-product or scrap credit. Mining, powder preparation by suppliers,
packing and downstream conversion are outside.

## Calculated batch balance

ASSUMED pure minerals and full conversion simplify [A], which also uses
calcined feeds and other additives. In oxide notation take talc as
3MgO·4SiO₂·H₂O and kaolinite as Al₂O₃·2SiO₂·2H₂O. Combining four moles
of talc, seven of kaolinite and five of Al₂O₃ gives 12 MgO, 12 Al₂O₃
and 30 SiO₂ in mole equivalents plus 18 H₂O. That yields six moles
of cordierite, 2MgO·2Al₂O₃·5SiO₂ [C].
The calculated oxide masses are 144.69, 366.06 and 539.25 kg respectively.
This checks bulk chemistry only. Phase purity remains OPEN.

Use ASSUMED rounded molar masses of 40.30, 101.96, 60.08 and 18.02
kg/kmol for MgO, Al₂O₃, SiO₂ and H₂O respectively. Scale the reaction
to accepted mass plus ASSUMED fired rejects. All entries below are kg
per functional unit, calculated unless labelled.

| Batch input | kg | Batch-derived output | kg |
| --- | ---: | --- | ---: |
| Talc | 453.854 | Accepted bodies | 1,000.00 |
| Kaolinite | 540.665 | Fired rejects (ASSUMED) | 50.00 |
| Alumina | 152.525 | Structural water | 97.044 |
| Water (ASSUMED) | 300.00 | Dryer evaporation | 300.00 |
| Dry binder (ASSUMED) | 30.00 | Binder removed by burnout | 30.00 |
| | | Other firing loss (ASSUMED) | 0.00 |
| **Wet mix** | **1,477.044** | **Total** | **1,477.044** |

Residual = 1,477.044 − 1,477.044 = 0 kg. Dry-to-fired
loss is 127.044 kg including binder. ASSUMED negligible handling losses
and complete binder removal. Burnout counts only mass originating in
the batch. Oxygen uptake, fuel, ventilation and wash streams need a
separate plant balance. Binder CO₂ is **OPEN** pending carbon assay and
oxidation fraction. Dryer and kiln energy are both **OPEN** pending
metered fuel and electricity, inlet moisture, kiln loading and heat recovery.

## Supply interfaces

Checked against process manifests, material keys in `lci/mappings.yaml`
and activities in `lci/open/`. Missing links below concern the required grade.

| Purchase | processes/ | Mapping and open background | Gap |
| --- | --- | --- | --- |
| Kaolin clay | No dedicated route | `clay` uses a quarry proxy in steel-feeds.yaml. Separate `kaolin-mined-processed` in inorganics-gases-fertilisers.yaml | Map beneficiated clay and verify mineral assay |
| Talc | No dedicated route | No dedicated mapping. `talc-mined-milled` in the same inorganics file | Verify purity and particle size |
| Alumina | `alumina-1` Bayer | `alumina-support` links that foreground dataset in the open profile | Qualify smelter grade or add ceramic finishing |
| SiC alternative | `silicon-carbide-1` crude | No filter powder mapping or open supply identified | Purification and classification |
| Kiln fuel | `natural-gas-processing-1` | `natural-gas-m3`, open `natural-gas-supply` and natural-gas-country.yaml | Select site and meter gas. Count combustion once if using `heat-natural-gas-furnace` instead |

Before a process entry obtain the buyer's tolerances, supplier assays and
loss on ignition, actual additive recipe, shrinkage and firing profile,
line capacity, scrap and recycle measurements, inspection yields, utility
and exhaust balances, waste destinations and grade-specific supply links.

## Source register

| Key and location read | Use and reuse limit |
| --- | --- |
| A · [US5021373A](https://patents.google.com/patent/US5021373A/en), examples 1 and 5 | Extrusion geometry, feed families, drying and kiln sequence. Patent facts only. |
| B · [Corning history](https://www.corning.com/worldwide/en/products/environmental-technologies/corning-is-committed-to-cleaner-air/our-history.html), cordierite invention and manufacturing footprint paragraphs | Manufacturer account of extrusion and Erwin. Historical facts only. |
| C · [JP2002321969A](https://patents.google.com/patent/JP2002321969A/en), claim 1 | Cordierite formula only. Dense ceramic properties excluded. |
| [Kirk-Othmer](https://doi.org/10.1002/0471238961), Emission Control, Automotive | Title lead only. Chapter edition, DOI and sections OPEN. No chapter content used. |
| Library sources linked or named above | Brief 857 scope and balance, manifest titles, mapping keys and open activity IDs only. No licensed inventory values. |
