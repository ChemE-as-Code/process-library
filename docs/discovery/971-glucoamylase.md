# Liquid glucoamylase for starch saccharification

[Issue #971](https://github.com/ChemE-as-Code/process-library/issues/971) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3 discovery candidate. Unreviewed. Maturity and review status unassessed. No process ID reserved.

## Product and gap check

The outlet is packaged liquid glucoamylase for converting starch to glucose.
[Eaton, Amylase AG 300 L, opening product description](https://www.eaton.com/gb/en-gb/catalog/enzymes/amylase-ag-300-l.html)
identifies the production fungus as *Aspergillus niger*.
The [Novozymes product sheet, 14 February 2012, p. 1, Product characteristics/properties](https://www.sinerji-as.com/files/cdb6d4bc-20d4-492d-a92f-bd5b8f9a3fe4.pdf)
gives the liquid grade's declared 300 AGU/mL and approximate density of 1.17 g/mL.

**Functional unit** — one tonne net at release, equivalent to approximately
1,000,000 g ÷ 1.17 g/mL × 300 AGU/mL = **256 million AGU** (*calculated*).
On an activity basis, one million amyloglucosidase units (AGU) requires
3.90 kg of formulation (*calculated*). Assay equivalence to other units is OPEN.

Checking `processes/`, `docs/discovery/` and `coverage.yaml` found no manufacturing
entry for this grade. `bioethanol-1` consumes glucoamylase, as do the starch
conversion cases discussed in [glucose syrups](729-glucose-syrup-dextrose.md).
The overlap with [#969](969-enzyme-production.md) is enzyme manufacture.
That brief selects liquid cellulase. This one selects a different catalyst,
substrate and activity specification.

## Route evidence before selection

| Option | Evidence and demonstrated scale |
| --- | --- |
| Submerged fed-batch | [Pedersen et al., abstract, opening and carbon-source comparison](https://pubmed.ncbi.nlm.nih.gov/10772465/) report extracellular glucoamylase from an industrial *A. niger* strain and compare glucose with other substrates. Fed-batch vessel volume and plant capacity OPEN. |
| Solid-state fermentation with extraction | Comparable grade, bed loading and demonstrated capacity OPEN. |
| Cell removal and polishing | [Food Standards Australia New Zealand application 2021-15535, p. 14, §§A.4.2.3–4](https://www.foodstandards.gov.au/sites/default/files/food-standards-code/applications/Documents/Glucoamylase%20from%20Aspergillus%20niger-V02_Redacted.pdf) describes filtration or centrifugation followed by residual cell removal. Throughput OPEN. |
| Ultrafiltration or evaporation | Same application, pp. 14–15, §§A.4.2.5–6. Membrane separation can enrich enzyme relative to other solids. Capacity OPEN. |
| Stabilisation and liquid formulation | Same application, p. 15, §A.4.2.7 documents preservation of concentrate. Finished formulation rate OPEN. |
| Granulation or spray drying | Alternative dry outlets. Demonstrated capacity and retained activity for this enzyme OPEN. |

Select submerged fed-batch with glucose and membrane concentration for screening
(**ASSUMED**). The extracellular product allows recovery from clarified liquor
and the liquid specification needs no drying. The study, application and saleable
grade are independent evidence. Their correspondence and commercial deployment
of this combined route remain **OPEN**.

## Proposed gate-to-gate boundary

All routing below is **ASSUMED**. Exclude cell-line and strain development,
customer saccharification and off-site waste treatment. Use the shared
[medium and CIP/SIP boundary](1460-bioprocess-medium-cip-sip.md) for service details.

| Stage | Inputs and transfers | External outlets |
| --- | --- | --- |
| Medium make-up and sterilisation | Water, glucose, nutrients and indirect steam to prepared medium | Condensate return |
| Seed train | Supplied culture and medium to inoculum | Vent gas |
| Production fermenter | Inoculum, medium, feed, aeration and cooling to harvest broth | CO₂-bearing off-gas and cooling water return |
| Harvest | Separate cells and polish liquor | Spent biomass and filter solids |
| Ultrafiltration | Retentate to blending | Permeate to wastewater |
| Formulation and packaging | Stabiliser, dilution water and containers to activity-tested fill | Packaged liquid, packaging scrap |
| Cleaning and sterilisation in place | Water, cleaning agents and steam | CIP/SIP effluent to wastewater |

## Screening balance

Track only glucose-derived carbon through harvest and recovery. The following
**ASSUMED** round inputs test closure independently of any supplier yields.
Use 10,000 L harvest, 1,000 kg dry glucose equivalent, 200 kg dry biomass,
50% carbon by mass in both dry biomass and protein.
Pedersen et al. (linked above, abstract, final sentence) report a maximum fed-batch glucoamylase titre of 6.5 g/L. Treat that maximum as enzyme protein concentration for this scenario (**ASSUMED**). Assume complete protein recovery into 2 t net liquid, negligible seed carbon,
no residual glucose or soluble by-products and all remaining carbon in CO₂.
Exclude formulation additives from this carbon ledger.

Protein = 10,000 × 6.5 / 1,000 = 65 kg per batch (*calculated*).
Glucose carbon fraction = 72/180 from C₆H₁₂O₆. Divide batch quantities by two
for one functional unit. All table entries are *calculated*.

| Carbon ledger | kg C/batch | kg C/t formulated |
| --- | ---: | ---: |
| Total in as glucose | 400 | 200 |
| Out in spent biomass | 100 | 50 |
| Out in product protein | 32.5 | 16.25 |
| Out as CO₂ by difference | 267.5 | 133.75 |
| Total out | 400 | 200 |
| Residual, in less out | 0 | 0 |

This implies 267.5 × 44/12 ≈ 981 kg CO₂/batch or 490 kg/t and
256 million AGU / 32,500 g ≈ 7,880 AGU/g recovered protein (*calculated*).
Closure by difference cannot confirm yield. Representative plant titre, specific activity,
recovery, permeate carbon and off-gas carbon are **OPEN**.

## Sterilisation steam check

**ASSUMED** indirect heating of 10,000 kg water-like medium through 100 K,
heat capacity 4.2 kJ/(kg K), saturated plant steam at 4 bar absolute supplying
2,100 kJ/kg by condensation alone. Sensible duty = 10,000 × 4.2 × 100 =
4,200,000 kJ. Steam = 4,200,000 / 2,100 = **2,000 kg/batch or 1,000 kg/t**
(*calculated*). Excludes vessel heating, losses, heat recovery and separate SIP.
