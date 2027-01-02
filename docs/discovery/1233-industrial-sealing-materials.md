---
stage: design-brief/v1
issue: 1233
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: industrial formulation
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
---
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

The table regroups the ten as-supplied weights transcribed from Example 1 [P]. The surfactant concentration comes from its row and the average latex nonvolatile content from the emulsion note. The weight parts total 100, so each part corresponds to one percentage point and 10 kg per functional unit under the loss assumptions below. Grouping by function preserves the supplied dispersions.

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

**Mixing electricity** is approximately **30 kWh per functional unit**, calculated from 15 kW average electrical draw (ASSUMED) over the approximately 2 h combined charging and mixing period in the stationary-finger paddle mixer [P] for one functional unit per batch (ASSUMED). Ventilation, transfer and cleaning energy remain OPEN.

## Library connections

- [Adhesives](1172-adhesives.md) includes vinyl acetate polymerisation for wood bonding. This gate buys acrylic latex to fill joint gaps. [Rubber compounding #1231](https://github.com/ChemE-as-Code/process-library/issues/1231) concerns rubber mixes upstream of formed articles.
- For the 322 kg of [ground calcium carbonate](1123-ground-calcium-carbonate.md), use [`calcium-carbonate-ground-limestone-filler`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml#L2124) for screening. Check particle size against the typical 1–20 µm range and 5 µm average in [P]. Confirm surface treatment and compatibility with the latex.
- For the 308 kg of acrylic latex, use [`acrylic-polymer-dispersion-ba-mma`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml#L2331) for screening. Match the 55% nonvolatiles in [P] to the supplier’s 50 wt% solids by scaling the upstream inventory to 308 × 0.55 / 0.50 = **338.8 kg** of dispersion. The proxy includes 30.8 kg of extra water. Keep the recipe charge at 308 kg. The monomer split is ASSUMED and grade equivalence is unconfirmed.
- For the 184.8 kg of silica flour, use [`silica-quartz-quarrying-crushing`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-feeds-c2.yaml#L453) for upstream quartz. The inventory excludes fine grinding to 300 mesh.
- For the 4.6 kg of pigment, [`titanium-dioxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/titanium-dioxide-1) supplies raw rutile TiO₂. Follow the [`titanium-dioxide-atlas` precedent](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml#L1115) for upstream supply. Pigment finishing falls outside the process boundary. Confirm the grade and account for finishing inputs and yield before converting finished pigment demand to raw rutile demand.
- No matching library supplier was found for polybutene, dipropylene glycol dibenzoate, mineral spirits, phosphate wetting agent, aqueous surfactant or bacteriostat.
- [Polysulfide rubber](1550-polysulfide-rubber.md) and [dimethylsiloxane intermediates](1706-dimethylsiloxane-intermediates.md) concern alternative binder chains.

## Source register

Public sources consulted 2026-12-30. No open reuse licence assumed for any source. Only factual inputs and original calculations are used.

- **[P]** [US3749692A, Aqueous latex caulking composition](https://patents.google.com/patent/US3749692A/en), Example 1. The recipe, 55% latex nonvolatiles, 70% surfactant concentration, mixer and mixing time were checked against the Google Patents page and match. Verification against the patent scan remains **OPEN**. Access to the additional patent US4340524 was **OPEN** (page unavailable), no inputs taken.
- **[G]** [A.W. Chesterton, Flange Sealing Guide](https://cdn2.hubspot.net/hubfs/2535282/Flange%20Sealing%20Guide_EN.pdf#page=16), section on manufacturing compressed fibre sheets. Manufacturer publication.
- **[D]** [DAP Global, ALEX Painter’s Acrylic Latex Caulk](https://www.dap.com/products/caulks-sealants/alex-painter-s-acrylic-latex-caulk), product overview. Manufacturer listing.

## Data needed before starting a folder

Confirm a current production recipe and supplier specifications, especially preservative and surfactant acceptability. Obtain measured wet density, viscosity and joint qualification criteria. Verify batch size, mixer load profile, auxiliary utilities, recovered heel, reject rate, dust collection, solvent and water vent measurements, retained volatiles and cleaning frequency with effluent composition.
