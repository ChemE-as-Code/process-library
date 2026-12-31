# Controlled-release pharmaceuticals: extended-release capsules

[Issue #1395](https://github.com/ChemE-as-Code/process-library/issues/1395) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity and review *not assessed*

Select a hard capsule filled with individually coated pellets. The shell opens to
disperse the pellets. The ethylcellulose film on each pellet is intended to slow
drug release. Filling avoids compressing that film. The design is a hypothetical
mass inventory with a placeholder active pharmaceutical ingredient (API).
Release performance is OPEN.

## Route selection

Wet extrusion and spheronisation use the water retention and plasticity of
microcrystalline cellulose [2]. For the release barrier, select fluid-bed
powder coating with separate liquid addition and curing [3]. Recipharm reports
commercial production capability for coated multiparticulates and capsules
at Zwickau, Germany [4]. **Deployment of this exact train is unverified.**

| Alternative excluded | What would change |
| --- | --- |
| Osmotic pump tablet | Compress an osmotic core, apply a semipermeable membrane and form and inspect a delivery port. |
| Matrix tablet | Blend release polymer throughout the core and control compression and matrix hydration instead of pellet film coverage. |
| Depot injectable | Establish a sterile manufacturing and filling route with injectable carrier and particle controls. |
| Transdermal patch | Cast an adhesive drug layer, laminate backing and liner, cut and pouch individual patches. |

## Factory gate and battery limits

Functional unit (ASSUMED) is 1 million quality-released capsules in sealed
blisters of 10 capsules each, or *calculated* 100,000 blisters, at the factory gate.

| Boundary | Inventory or operation |
| --- | --- |
| Purchased | API, microcrystalline cellulose, lactose, micronised ethylcellulose, talc, triethyl citrate plasticiser, hypromellose binder, purified water, empty hard shells, forming web and aluminium lidding foil. |
| Utilities in | Electricity for drives, fans and air handling, heating utility for drying and curing, compressed air for atomisation, cleaning water and detergents. |
| Inside, core | Dispense and blend powders, wet granulate, extrude, round in a spheroniser, fluid-bed dry and screen. |
| Inside, finish | Feed polymer and talc powder separately from plasticiser and aqueous binder in a fluid bed, evaporate water, cure, cool, fill and close capsules. No tablet compression. Blister pack, inspect, test and release lots. |
| Out | Released blisters, humid exhaust, captured dust, rejected pellets, packaging trim and cleaning effluent. Segregate API-bearing waste for controlled disposal or treatment. No saleable co-product or rework credit. |
| Outside | API synthesis, excipient, shell and packaging material manufacture, utility generation, off-site waste treatment, secondary packing, clinical evaluation and distribution. |

## Screening balance

All charges and loss splits below are **ASSUMED** in kg per functional unit.
Totals and derived fractions are *calculated*. Raw solids and shells carry
unchanged background moisture. All added process water evaporates. No organic
solvent or solvent recovery is included.

| Stage | ASSUMED inputs | ASSUMED losses | *Calculated* retained mass |
| --- | --- | --- | ---: |
| Core | 91 API, 273 microcrystalline cellulose, 91 lactose, 250 water | 250 water vapour and 5 homogeneous dry fines | 450 |
| Coat and cure | 40 ethylcellulose, 4 talc, 5 triethyl citrate, 2 hypromellose, 49 water | 49 water vapour and 1 coating powder in filters | 500 |
| Inspect and fill | 90 shells | 10 representative coated pellet rejects before filling | 580 |
| Blister | 75 forming web and 25 foil | 10 combined trim | 670 |

The placeholder API is ASSUMED at 20% of core solids. With proportional
core and pellet losses, *calculated* released API is (91 − 5 × 0.20) ×
490 / 500 = 88.2 kg in 490 kg of fill, or 18% of fill by mass.
The screen assumes no further filling losses or destructive samples.

*Calculated* closure in kg including primary packaging:

- Inbound solids, retained liquids and packaging plus water = 455 + 51 + 90 + 100 + 299 = **995**.
- Outbound packed product, water vapour, dust, rejects and trim = 670 + 299 + 6 + 10 + 10 = **995**.

Utility air, cleaning and test consumables are outside this material subtotal.
Drying energy is **OPEN**. Size the evaporation load from the two water
streams using latent heats at measured drying conditions, then account for
air heating, exhaust losses, fan electricity and cure time.

## Dedicated batch train

Apply [CONTRIBUTING.md, A batch process](https://github.com/ChemE-as-Code/process-library/blob/main/CONTRIBUTING.md#a-batch-process)
and [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md).
Establish batch size, cycle and annual schedule in `process/recipe.yaml`
and reconcile year-average flows with the recipe. For Tier 2, record
clean-in-place (CIP) water, cleaning agents, batch-to-batch rinses and purges
as `per_batch` consumables in `lca/lca.yaml` where absent from the flowsheet.
For modelled streams document amount per batch × annual batches / operating
hours in the source. Exclude product changeovers.

GMP work remains OPEN for lot traceability, line clearance, validated cleaning
and residue limits, contained dispensing and transfer, dust capture and filter
handling based on API exposure limits. Qualify film curing and test assay,
content uniformity, dissolution over time and blister integrity before release.

## Source register

1. [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Controlled-Release Technology: Pharmaceutical*.
   Issue title and collection DOI only. Chapter edition, DOI and sections OPEN.
   No chapter content or design values used.
2. [Self-Emulsifying Granules and Pellets](https://www.mdpi.com/1999-4923/9/4/50),
   discussion of microcrystalline cellulose in extrusion and spheronisation.
   Public review, mechanism only, no formulation reused.
3. [Pearnchob and Bodmeier](https://pubmed.ncbi.nlm.nih.gov/14643971/),
   public abstract on powder feeding, plasticisation, curing and extended release.
   Facts only. Binder solvent and all charge quantities here are assumptions.
4. [Recipharm Zwickau](https://www.recipharm.com/about-us/locations/zwickau),
   overview and site capabilities. Manufacturer statement of scale only.

Public access does not imply redistribution rights. Only bibliographic
metadata and independently worded facts are used from these sources.

## OPEN and priority

Confirm chapter metadata, API compatibility, pellet size and capsule capacity,
coating uniformity and stability, measured yields and sampling losses, waste
routing, cleaning loads and metered utilities. Obtain a dedicated industrial
batch record or equivalent public evidence linking these operations at scale.
**Keep at P3** until release performance and plant data support a reproducible
recipe and utility balance.
