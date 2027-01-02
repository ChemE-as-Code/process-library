---
stage: design-brief/v1
issue: 1173
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: agrochemicals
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
# Agrochemical products · mancozeb suspension concentrate

[Issue #1173](https://github.com/ChemE-as-Code/process-library/issues/1173) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not assessed*

## Product and scale

Select a dedicated batch line for an aqueous suspension concentrate (SC) fungicide.
The chapter concerns formulated crop-protection goods [1]. The plant buys technical
mancozeb and changes its dispersion and handling properties. **Active-ingredient
synthesis is outside the boundary.**

Use **LESCO 4 Flowable Mancozeb** as the saleable grade reference [2]. The label gives
37.0% active by mass and 4 lb active per US gallon in a 2.5 US gal (9.46 L) pack.
That is approximately **479 g/L** (*calculated*, 4 × 453.592 / 3.78541), or
**370 kg active per tonne** (*calculated*). The label defines the strength and
presentation only. The recipe below is a screening case of our own.

Vantech reports **7,000 kL/year** installed capacity for liquid SC formulations
and lists bead milling and packing equipment [3]. This provides a scale comparison
only. Deployment of the selected mancozeb route at that site or for the labelled
product remains **unverified**.

## Functional unit and boundary

Deliver **1 t of net formulated product** at the filling line after capping.
Receive technical powder, formulation aids, water and empty packs. Premix water
and dispersant, wet in the powder under agitation and recirculate through a wet
bead mill. After milling, blend in the remaining surfactant, glycol, hydrated
thickener, antifoam and balance water. Check assay and suspension quality before
filling. This sequence adapts a wet-milling example for other fungicides [4].
In example 6, the authors melt-emulsify and seed the first active, then add
the second as a solid before bead milling. This single-active SC omits the
melt and seeding steps. The addition order for mancozeb is **ASSUMED**.

Include equipment washing and collection of contaminated rinses. Send them to
external pesticide-waste treatment. There is no co-product. Exclude upstream
manufacture, utility generation, external treatment, distribution, spray-tank
dilution and field use. Purchased containers and closures leave with the goods
and cancel across the net liquid balance. Their inventory is **OPEN**.

## Material balance

All quantities are kg per tonne delivered. **ASSUMED** a uniform 20 kg heel
removed by washing and no other losses or rejects. Gross make-up is therefore
1,020 kg (*calculated*). Use 85% technical assay (**ASSUMED** to match the
working basis of [#1546](1546-mancozeb.md)). Non-active material in the powder
stays in the dispersion.

| Purchased input | kg | Basis |
| --- | ---: | --- |
| Technical mancozeb | 444 | *calculated* as 1,020 × 0.37 / 0.85 |
| Lignosulfonate dispersant | 30 | **ASSUMED** |
| Fatty alcohol ethoxylate wetting agent | 20 | **ASSUMED** |
| Propylene glycol co-solvent | 40 | **ASSUMED** |
| Xanthan gum | 2 | **ASSUMED** |
| Antifoam | 1 | **ASSUMED** |
| Formulation water, including gum hydration | 483 | *calculated* by difference to 1,020 |
| Equipment rinse water | 50 | **ASSUMED** |
| Total | 1,070 | *calculated* |

**Calculated outputs** are 1,000 kg filled SC and 70 kg collected washings
(50 water + 20 heel), closing at 1,070 kg. Active also closes independently.
The 444 × 0.85 = 377.4 kg charged splits into 370 kg sold and 7.4 kg to treatment.
The heel assumption therefore matters for both active consumption and waste loading.

## Library links

The four formulation-aid proxies in `lci/open/chemicals-organics-b3.yaml`
are Tier-0 estimates. Confirm purchased grades and concentrations before use.

| Stream or scope | Library connection |
| --- | --- |
| Technical fungicide | [#1546](1546-mancozeb.md) ends at technical mancozeb. Confirm incoming assay and stabilisers before linking. |
| Sibling formulation plant | [#1093](1093-microemulsions.md) blends a cypermethrin microemulsion (ME) concentrate in a stirred tank. This SC line wet-mills solid mancozeb to control suspended particle size. |
| Other crop-protection actives | [Cypermethrin (#1047)](1047-insect-control.md), [2,4-D (#917)](917-chlorophenoxyalkanoic-acids.md) and [carbaryl (#885)](885-carbamates.md) cover separate active-ingredient routes under the [crop protection topic](https://github.com/ChemE-as-Code/process-library/issues/1190). |
| Dispersant | `lignosulfonate-spent-sulfite-liquor-dried` assumes dried sulfite pulping liquor solids. Confirm dispersant grade. |
| Nonionic surfactant | `fatty-alcohol-ethoxylates-1` is a design brief only (C12–14, 7 EO, no balance or dataset). The proxy `alcohol-ethoxylate-fatty-alcohol-7eo` covers a broader C12–18 range. |
| Thickener | [Xanthan gum (#713)](713-xanthan-gum.md) and `xanthan-gum-fermentation-glucose` assume a fermentation route. Confirm the glucose feedstock for the proxy. |
| Antifoam | [#1008](1008-foam-control-agents.md) covers a silicone antifoam emulsion. `silicone-oil-polydimethylsiloxane` covers only the silicone fluid. Apply it only to the fluid fraction of a confirmed silicone formulation. |
| Co-solvent | `propylene-glycol-1` or `propylene-glycol-glycerol-1` supplies the glycol. Select one supply route. |
| Water | `demineralised-water-1` for formulation and `water-tap` in `lci/open/water.yaml` as an **ASSUMED** rinse supply proxy. |
| Washings | Pesticide-specific waste treatment remains **OPEN**. No generic sewage credit. |

## Open points

- The recipe omits an in-can preservative. Confirm whether one is needed and,
  if so, specify its dose and reduce balance water accordingly.
- **OPEN** for electricity and heat. Measure mill and mixer power over each pass
  and blend period, integrate separately and divide by net tonnes filled. Record
  mill cooling duty, wash-water heating and filling electricity separately.
- Confirm the suspension particle-size target, viscosity, redispersibility and
  storage stability, including ethylenethiourea formation (see #1546). Measure
  heel recovery, rinse demand, powder capture and off-spec rework or disposal.
- Establish dedicated batch size, cycle time and annual utilisation. Multipurpose
  plant campaigning and changeover allocation are outside library scope under
  proposed [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md).

## Source register

| Source | Licence and reuse limit |
| --- | --- |
| [1] [Ullmann, Agrochemical Products](https://doi.org/10.1002/14356007.m01_m01), original edition, §5.4 as identified in #1173 | Wiley copyright. Scope pointer via the issue only. No chapter data used. |
| [2] [LESCO 4 Flowable Mancozeb label](https://michaelgrimmservices.com/wp-content/uploads/2019/03/Flowable-Mancozeb-Label.pdf), front panel | Public label, no open licence identified. Product, assay and pack facts only. |
| [3] [Vantech Chemicals, Technical Capability Profile](https://www.vantech.in/technical_capability_profile.php), manufacturing capabilities | Company site, no open licence identified. Capacity and equipment facts only. |
| [4] [EP 2453739 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP2453739NWB1/document.pdf), example 6 | Published patent, no open reuse licence assumed. Operation sequence summarised independently. No patent rights implied. |
