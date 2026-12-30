# Industrial sealing materials

[Issue #1233](https://github.com/ChemE-as-Code/process-library/issues/1233) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed · P3 · No process ID reserved · Calculation maturity not assessed**

## Which product leaves the plant?

| Product | Main steps | Purchased inputs | Potential wastes (ASSUMED) |
| --- | --- | --- | --- |
| Engineered flange gasket | Mix rubber solution with fibre and mineral compound, build sheet between hot and cold rolls [G], cut to shape (ASSUMED) | Rubber, solvent, reinforcement, fillers, additives | Solvent vapour, sheet trim, rejected cut parts |
| Joint sealant | Paddle mix [P], inspect and discharge (ASSUMED) | Acrylic dispersion, minerals, plasticizers, solvent and minor additives | Dust, mixer heel, rejected paste, vapour, wash water |

Select **ready-to-apply acrylic latex caulk for frame joints**. Example 1 [P] links a complete charge to a mixer and batch time. The gasket route would need both a sheet recipe and a cutting yield. The joint formulation belongs with [#1360](https://github.com/ChemE-as-Code/process-library/issues/1360). Ullmann’s *Sealing Materials* is a title cross-reference for that branch only. Gasket manufacture needs separate evidence [G]. Mechanical seals are outside both routes.

DAP Global markets ALEX Painter’s Acrylic Latex Caulk [D], establishing commercial availability of the family. Deployment of the example recipe and its suitability for current production remain **OPEN**.

## Reference grade and gate

Functional unit (ASSUMED) is **1,000 kg of wet, single-component paste** at bulk discharge before cartridge filling. Exclude containers, transport, application and drying. Use **1.5 kg/L ASSUMED** for preliminary storage sizing (about **667 L calculated** by division). Measure density after mixing because entrained air affects fill volume. No performance rating is assigned.

| Boundary item | Treatment |
| --- | --- |
| Purchased polymer and filler | Buy aqueous acrylic latex, calcium carbonate and silica flour. Exclude polymerisation and mineral processing. |
| Fibre and crosslinker | Neither charged separately in [P]. |
| Solvent and additives | Buy mineral spirits, plasticizers, pigment, wetting agent, surfactant solution and preservative. Count carrier water within supplied feeds. |
| Inside | Weigh, charge, paddle mix, sample and discharge. Include powder collection, vent handling and equipment cleaning in a future plant inventory (ASSUMED arrangement). |
| Plant outputs | Bulk paste, collected powder, scrap paste, water and solvent vapour, cleaning effluent. Actual flows and treatment OPEN. |

## Wet mass balance

Calculated from the recorded charge and ingredient notes for [P], Example 1. Independent source verification remains OPEN. The weight parts total 100, so each part corresponds to one percentage point and 10 kg per functional unit under the loss assumptions below. Grouping by function preserves the supplied dispersions.

| Charge group | wt% | kg per functional unit |
| --- | ---: | ---: |
| Calcium carbonate | 32.20 | 322.0 |
| Silica flour | 18.48 | 184.8 |
| Acrylic latex | 30.80 | 308.0 |
| Polybutene | 11.10 | 111.0 |
| Dipropylene glycol dibenzoate | 4.63 | 46.3 |
| Mineral spirits | 0.92 | 9.2 |
| Titanium dioxide pigment | 0.46 | 4.6 |
| Phosphate wetting agent | 0.77 | 7.7 |
| Aqueous surfactant | 0.62 | 6.2 |
| Bacteriostat | 0.02 | 0.2 |
| **Total** | **100.00** | **1,000.0** |

**ASSUMED** steady batch cycle with zero net hold-up, zero scrap, dust and vapour losses and no cleaning during the cycle. Thus 1,000 kg charged = 1,000 kg discharged **by construction**. These assumptions cannot establish an emissions inventory.

**In use**, assume film formation by drying with no reaction by-product. At 55% latex nonvolatiles and 70% active surfactant [P], calculated potential drying loss is 308 × 0.45 + 6.2 × 0.30 + 9.2 = **149.66 kg** if all latex volatiles, surfactant water and mineral spirits evaporate and all other ingredients remain (ASSUMED). The calculated residue is **850.34 kg** per functional unit. The drying loss includes **9.2 kg** of mineral spirits. Any measured plant loss must be deducted before estimating release at the joint.

**Mixing electricity** is approximately **30 kWh per functional unit**, calculated from 15 kW average electrical draw (ASSUMED) over about 2 h of charging and mixing [P] for one functional unit per batch (ASSUMED). Ventilation, transfer and cleaning energy remain OPEN.

## Library connections

- [Adhesives](1172-adhesives.md) includes vinyl acetate polymerisation for wood bonding. This gate buys acrylic latex to fill joint gaps. [Rubber compounding #1231](https://github.com/ChemE-as-Code/process-library/issues/1231) concerns rubber mixes upstream of formed articles.
- [Ground calcium carbonate](1123-ground-calcium-carbonate.md) is a possible filler route pending particle size and surface checks. [Polysulfide rubber](1550-polysulfide-rubber.md) and [dimethylsiloxane intermediates](1706-dimethylsiloxane-intermediates.md) concern alternative binder chains.
- In `lci/open/`, `coverage/candidates.yaml` lists `sealant-silicone` as a candidate. The wax mention in `inorganics-gases-fertilisers.yaml` concerns coated fertiliser. Neither supplies this paste. No supplier is assigned here for latex, carbonate, silica flour, polybutene, dibenzoate, mineral spirits, pigment, phosphate, surfactant or bacteriostat.

## Source register

Public sources consulted 2026-12-30. No open reuse licence assumed for any source. Only factual inputs and original calculations are used.

- **[P]** [US3749692A, Aqueous latex caulking composition](https://patents.google.com/patent/US3749692A/en), paragraph preceding the examples and Example 1 with feed specifications. Public patent disclosure. Rechecking the draft against the original remains **OPEN** because Google Patents declined automated access and the USPTO PDF service returned a rate limit. Access to the additional patent US4340524 was **OPEN** (page unavailable), no inputs taken.
- **[G]** [A.W. Chesterton, Flange Sealing Guide](https://cdn2.hubspot.net/hubfs/2535282/Flange%20Sealing%20Guide_EN.pdf#page=16), section on manufacturing compressed fibre sheets. Manufacturer publication.
- **[D]** [DAP Global, ALEX Painter’s Acrylic Latex Caulk](https://www.dap.com/products/caulks-sealants/alex-painter-s-acrylic-latex-caulk), product overview. Manufacturer listing.

## Data needed before starting a folder

Verify the historical charge, feed concentrations and mixing time against Example 1 and the preceding procedure. Confirm a current production recipe and supplier specifications, especially preservative and surfactant acceptability. Obtain measured wet density, viscosity and joint qualification criteria. Verify batch size, mixer load profile, auxiliary utilities, recovered heel, reject rate, dust collection, solvent and water vent measurements, retained volatiles and cleaning frequency with effluent composition.
