---
stage: design-brief/v1
issue: 1172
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
  comparison: present
  target: absent
---
# Water-borne poly(vinyl acetate) wood adhesive

[Issue #1172](https://github.com/ChemE-as-Code/process-library/issues/1172) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

## Product and boundary

Select **1 t of ready-to-use white dispersion adhesive at the bulk tank** for interior
wood joints. Target the Titebond All Purpose White Glue grade class [1] at **46 wt% solids**
and nominal viscosity **8,500 cP**. These are comparison targets. The screening recipe
below has no demonstrated viscosity or bond performance.

Combine emulsion polymerisation and formulation at one site. Buying finished latex
would move monomer conversion, reaction cooling and vent handling upstream.
The patent [2] supports the polymer chemistry for a paper adhesive. Its application
tests cannot qualify a wood joint. For scale, WACKER announced **60,000 metric t/year**
of dispersion capacity at Burghausen [3]. That project uses vinyl acetate **and ethylene**.
Capacity and deployment of the selected homopolymer wood-glue route remain **unverified**.

The following plant arrangement is **ASSUMED**.

1. Dissolve purchased poly(vinyl alcohol) (PVOH) in hot demineralised water as protective
   colloid. Meter purchased vinyl acetate monomer (VAM) and aqueous potassium persulfate
   into the stirred, cooled reactor. Hold to finish conversion and condense overheads
   for internal return. Route the remaining vent to external abatement.
2. Cool the poly(vinyl acetate) (PVAc) dispersion. Blend in purchased plasticiser and
   fine calcium carbonate filler, then adjust with water and screen into bulk storage.
   Check solids and viscosity before release.
3. Send rejected dispersion to waste treatment and equipment rinses to wastewater
   treatment. No saleable co-product leaves. Exclude feed manufacture, utility supply,
   external treatment, packaging, distribution, tape coating and use at the wood joint.

## Material balance

All quantities are kg per tonne sold. **ASSUMED** dry or neat feeds, complete retention
of initiator-derived mass in solids, nonvolatile plasticiser, no side reactions or
evaporation of water, and a homogeneous 10 kg reject after blending. Count solutions
on an active basis with their carrier water in process water. The vent counts only
net VAM loss. The rinse is a separate water allowance with negligible entrainment.

| Purchased input | kg | Basis |
| --- | ---: | --- |
| VAM | 431.605 | *Calculated* as 430.6 polymer + 0.505 residual + 0.5 vent |
| PVOH | 20 | **ASSUMED** using the proxy allowance [4] |
| Potassium persulfate | 1 | **ASSUMED** |
| Plasticiser | 8 | **ASSUMED** |
| Calcium carbonate | 5 | **ASSUMED** |
| Process water | 544.895 | *Calculated* as 1,010 − 464.6 − 0.505 |
| Wash water | 20 | **ASSUMED** |

The gross batch is 1,000 + 10 = **1,010 kg** (*calculated*). At the target solids
fraction it needs 1,010 × 0.46 = **464.6 kg** nonvolatiles, including
464.6 − 20 − 1 − 8 − 5 = **430.6 kg PVAc** (*calculated*). Addition polymerisation
produces no stoichiometric water. **ASSUMED** residual VAM is 500 mg/kg of wet glue
and vent loss is 0.5 kg. Residual VAM therefore totals 1,010 × 0.0005 = **0.505 kg**
(*calculated*). Extra decimal places preserve closure only.

| Destination | Solids | Water | Free VAM | Total |
| --- | ---: | ---: | ---: | ---: |
| Bulk glue | 460 | 539.5 | 0.5 | 1,000 |
| Off-spec treatment | 4.6 | 5.395 | 0.005 | 10 |
| Vent abatement | 0 | 0 | 0.5 | 0.5 |
| Wastewater treatment | 0 | 20 | 0 | 20 |
| Total | 464.6 | 564.895 | 1.005 | 1,030.5 |

*Calculated* by splitting the batch in the mass ratio 100:1 and adding the assumed
vent and rinse streams. Inputs and outputs both total **1,030.5 kg**. Water closes
at 544.895 + 20 = 539.5 + 5.395 + 20 kg.

## Library links

| Record | Relationship |
| --- | --- |
| `vinyl-acetate-1` | Upstream VAM supply. Correct the neat basis for assay before linking. |
| `polyvinyl-alcohol-1` | Upstream protective colloid. Confirm hydrolysis and viscosity grade. |
| `polyvinyl-acetate-emulsion-vam` [4] | Tier-0 proxy for unformulated dispersion. Replace its inputs when modelling the reactor to avoid double counting. |
| [#954](954-hot-melt-adhesive.md) | EVA hot melt sets on cooling. This aqueous grade sets as water leaves. |
| [#968](968-pressure-sensitive-adhesive.md) and [#1685](1685-pressure-sensitive-tapes.md) | Permanent tack formulation and coated tape are separate products. |
| [#972](972-epoxy-resins.md) and [#1143](1143-phenolic-resins.md) | Separate resin production routes outside this thermoplastic binder case. |

## Open points

- **OPEN** reaction heat and peak cooling duty. Obtain VAM polymerisation calorimetry,
  conversion versus feed time and condenser load before sizing heat removal.
- Verify a plant rate, batch cycle, residual monomer limit, vent composition, rinse
  solids and scope for rework. Measure actual losses before estimating emissions.
- Select a compatible plasticiser and filler loading. Confirm viscosity at specified
  temperature, spindle and speed, storage stability and dry wood bond strength.

## Source register

1. [Franklin International, Titebond All Purpose White Glue, physical properties](https://www.titebond.com/downloads/literature/glues/FF1099_TB_All_Purpose_WhiteGlue.pdf#page=2).
   Proprietary product sheet, no open licence identified. Grade facts only.
2. [GB2089355A, Process for producing polyvinyl acetate adhesive](https://patents.google.com/patent/GB2089355A/en).
   Public patent disclosure, no open content licence assumed. Chemistry and ingredient roles only.
3. [WACKER, Worldwide 1/2017, news, p. 5](https://www.wacker.com/h/en-hr/medias/7899-EN.pdf#page=5).
   Corporate magazine, no open licence identified. Announced project and capacity facts only.
4. Repository data, `lci/open/chemicals-organics-b3.yaml`, entry `polyvinyl-acetate-emulsion-vam`.
   ChemE-as-Code, CC BY 4.0. Colloid assumption scaled to a tonne, no utility factors adopted.
