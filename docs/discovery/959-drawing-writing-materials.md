# Drawing and writing materials — HB graphite refill leads

Unreviewed P3 discovery brief for [#959](https://github.com/ChemE-as-Code/process-library/issues/959), under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID reserved. Discovery priority remains open pending qualification.

## Route evidence and selection

| Route | Demonstrated scale |
| --- | --- |
| Fired graphite and clay cores | STAEDTLER describes commercial pencil production through oven hardening and impregnation [1]. A separate account describes conventional high-temperature firing [2]. Throughput and deployment of this precise sequence for the HB refill in [3] are **OPEN**. |
| Wood-cased pencils | Commercial assembly downstream of core production [1]. Output **OPEN**. |
| Polymer-bound fine leads, unfired coloured leads | Scale **OPEN** for each. |
| Writing and drawing inks (dispersion or dissolution), crayons (casting or extrusion), chalks (pressing or casting) | Scope variants [4]. Scale **OPEN** for each route. |

Select **HB, nominal 2 mm diameter, 130 mm long**, a saleable lead-holder refill [3]. This gives a measurable outlet and isolates the drying and firing steps. Casing would add slat procurement and woodworking yield without helping qualify the core. The catalogue establishes dimensions and grade only. The proposed recipe still needs hardness, writing and breakage tests against that target.

Start with purchased graphite, clay binder and water. Mix and knead, extrude, cut with allowance for shrinkage, dry, fire, cool and impregnate with wax and oil [1, 2]. Drain, cool and inspect. End at accepted loose leads before packing. **Wood casing is outside**, as are holders, tubes and upstream feed production. Artists' paint belongs to [#854](854-artists-colors.md) and printing ink to [#1221](https://github.com/ChemE-as-Code/process-library/issues/1221).

## Screening balance

Basis **1,000 kg accepted leads**. All recipe and loss inputs below are **ASSUMED** for calculation. No manufacturer formulation is inferred.

| Operation | ASSUMED flows in kg | Calculated forward mass in kg |
| --- | --- | ---: |
| Mix, form and cut | 700 dry natural graphite, 300 dry kaolin and 250 added water, with all wet trim returned | 1,250 |
| Dry | Evaporate all 250 added water | 1,000 |
| Fire | Lose 30 as structural water from clay, with graphite conserved under oxygen exclusion | 970 |
| Impregnate | Retain 40 paraffin wax and 10 oil after draining excess back to bath | 1,020 |
| Inspect | Discard 20 broken or off-grade leads without recovery | 1,000 |

Calculated material residual = 1,300 − (1,000 + 250 + 30 + 20) = **0 kg/t**. This excludes utility streams and assumes no other dust, bath or gas losses. Actual clay ignition loss and carbon oxidation could change both yield and off-gas composition.

## Heat per tonne

**ASSUMED** feed at 25 °C, dryer discharge and evaporation at 100 °C, mean heat capacities of 1.0 for dry solids and 4.2 for liquid water in kJ/(kg K), evaporation heat 2,260 kJ/kg. Use the approximate conventional firing temperature of 1,000 °C [2] with direct hot transfer from drying (**ASSUMED**).

- Calculated dryer load = (1,000 × 1.0 + 250 × 4.2) × 75 + 250 × 2,260 = **718,750 kJ/t**.
- Calculated kiln sensible load on incoming dry mass = 1,000 × 1.0 × 900 = **900,000 kJ/t**. This lumps the mass into one heat capacity and omits dehydroxylation heat and separate vapour heating.

These are material loads. Kiln fuel type and consumption, dryer supply, furniture and exhaust losses, heat recovery, bath heating and mixing, milling and extrusion electricity are **OPEN**.

## Library interfaces

Checked process directories and `coverage.yaml` for direct suppliers. No matching pencil-grade supply route was identified. The following `lci/open/` entries are screening candidates only.

- [Natural graphite](779-natural-graphite.md) and `graphite-natural-flake-mined-floated` end at concentrate. Verify purity and fine grinding.
- [Industrial clay](780-industrial-clay.md) and `kaolin-mined-processed` address washed clay. Confirm plasticity and mineralogy before use.
- `paraffin-wax-slack-wax-hydrofinishing` fits the assumed wax family. Confirm bath composition and oil grade. [Polyolefin waxes](1713-polyolefin-waxes.md) cover different materials.
- `sawnwood` lacks pencil slat preparation. [Dissolving wood pulp](898-dissolving-wood-pulp.md) and the kraft pulp process cannot supply solid slats. No wood burden enters this balance.

## Hazards and qualification gaps

Assess inhalation of graphite during charging [5] and respirable crystalline silica if quartz is present in clay [6]. Check enclosure, local extraction and exposure measurements. Review hot bath burns and fire risk. Sample kiln exhaust for particulates and possible CO and CO₂ from oxidation or combustion before specifying ventilation, monitoring and abatement.

- **Tier 1** needs confirmation of the refill route at a producer, throughput, an HB-qualified recipe, measured moisture, firing loss, bath makeup, rejects and destinations, metered utilities and emissions per accepted tonne.
- **Tier 2** also needs particle sizes, paste rheology, die pressure, shrinkage, drying kinetics, kiln atmosphere and time–temperature profile, clay transformation heat, carbon loss, porosity and bath uptake, equipment loads and validation against line measurements.

## Source register

Reuse position for [1–3] and [5–6] is factual attribution in original wording only. [4] is a bibliographic scope pointer only. No licensed numerical data enter the estimates.

1. [STAEDTLER production sheet](https://e.staedtlercdn.com/fileadmin/user_upload/Company/Newsroom/Press_Release_2020/STAEDTLER_Factsheet_pencil_production_A4_EN.1596184770.pdf), p. 1, sequence from mixing through insertion between slats. Feed identities and factory operations.
2. [WO2018184037A1](https://patents.google.com/patent/WO2018184037A1/en), Description, prior-art paragraph on firing natural graphite and clay before oil dipping. Temperature context only.
3. [STAEDTLER Mars carbon 200](https://www.staedtler.com/us/en/products/pencils-and-accessories/pencil-leads/mars-carbon-200-drawing-lead-200hb-bk12/), product information and article 200HB-BK12. Commercial specification.
4. [Ullmann, Drawing and Writing Materials](https://doi.org/10.1002/14356007.a09_037.pub2), sections 2–4 as indexed in the issue cross-reference. Product families only.
5. [NIOSH Pocket Guide, natural graphite](https://www.cdc.gov/niosh/npg/npgd0306.html), exposure routes and symptoms.
6. [OSHA, crystalline silica](https://www.osha.gov/silica-crystalline), overview, ceramic processing exposures and health effects.
