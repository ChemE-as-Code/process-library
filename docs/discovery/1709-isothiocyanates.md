# Methyl and allyl isothiocyanates

Defined brief for [#1709](https://github.com/ChemE-as-Code/process-library/issues/1709) under #306 and #174. P3 candidate, pending review. Calculation maturity is unassessed. No process ID reserved.

## Route decision

Select aqueous peroxide oxidation of purchased sodium methyldithiocarbamate (metam sodium) for methyl isothiocyanate (MITC). The issue identifies industrial use and US3787472A Example 1 connects reaction heat to overhead recovery and identifies dissolved product losses. This gives a benchmark for testing recovery, although sulfur disposal and water demand may dominate route selection at a real site.

Retain catalytic thermal rearrangement of purchased liquid methyl thiocyanate (CH3SCN → CH3NCS) as a separate feed boundary. A continuous liquid salt-catalysed reactor with overhead fractionation returns unconverted feed and purges sulfurous heavies. A supported catalyst bed would instead require vaporisation and catalyst life data. Both avoid the peroxide and aqueous salt load. Reconsider if feed availability, isomer separation and purge losses can be demonstrated.

Allyl isothiocyanate is a product variant with its own allyl chloride (#1428) and alkali thiocyanate feeds, aqueous and chlorinated organic phases, solvent recovery and salt effluent. Only phase separation and containment concepts transfer directly. Exclude vinyl types, organic thiocyanate biocide esters and in-situ methoxycarbonyl isothiocyanate.

## Coverage check

No dedicated MITC or allyl isothiocyanate producer found in `coverage.yaml` or local process records. Issue comparisons use the supplied summaries. **No child proposed** for production or applications (#1190, #1173, #1176).

- `carbon-disulfide-1` (#891) and `methylamines-1` can supply CS2 and monomethylamine to upstream salt synthesis (#957). Purchase the resulting salt solution here. Agricultural formulations require separate impurity qualification.
- [#1691](1691-inorganic-thiocyanates.md) stops at aqueous ammonium thiocyanate. Alkali salt conversion or direct sodium thiocyanate production from `sodium-cyanide-1` and sulfur remains upstream. The allyl variant buys alkali salt. The rearrangement variant buys the organic ester after upstream methylation, potentially using methyl chloride from `chloromethane-1`. No inorganic salt production enters this brief and there is no overlap with #1691.

## Reference boundary

**ASSUMED** generic site, per tonne of purified neat MITC solid at room temperature, 100 wt% for accounting only. Geography, annual capacity, sale assay, residual water and impurity limits are OPEN. Exclude solvent formulation, ampoule filling, transport and downstream use.

1. Receive aqueous metam sodium and aqueous hydrogen peroxide separately. Concentrations, contaminants and any pH adjustment demand remain OPEN.
2. Include a stirred liquid reactor (ASSUMED) with water–MITC co-distillation, startup heating and heat removal. Condense and decant overhead, recover dissolved MITC from the water by fractionation and return recovered organics to purification.
3. Finish by distillation, remove residual water and cool to solid in dry containment. Check crystallisation as an alternative once impurity partitioning is known.
4. Separate elemental sulfur from bottoms for offsite assessment. Send thiosulfate liquor, aqueous purge and spent scrubber liquid to wastewater acceptance testing. Include closed vent collection and scrubbing, with residual gas destruction feasibility OPEN. Exclude final external treatment and assign no credits.
5. Meter steam for startup and columns, cooling for reaction and condensation, power for mixing and transfers, scrubber reagents and wastewater flow. Specific duties and any incinerator fuel remain OPEN.

## Stoichiometric check

**ASSUMED** complete selective conversion and recovery to isolate the elemental constraint. Assign half the non-product sulfur atoms to elemental sulfur and half to thiosulfate as a sensitivity case. Express remaining sodium as NaOH equivalents for bookkeeping. Actual alkalinity, counterions and neutralisation salts require measured liquor composition.

4 C₂H₄NNaS₂ + 6 H₂O₂ → 4 C₂H₃NS + 2 S + Na₂S₂O₃ + 2 NaOH + 7 H₂O

Calculated kg per tonne from formula masses scaled by the MITC coefficient and molar mass. Feed solvent water cancels across this reaction check. Water shown is net formation.

| Direction and component | Mass (kg) | N (kg) | S (kg) |
| --- | ---: | ---: | ---: |
| In, dry salt equivalent | 1766.75 | 191.57 | 877.09 |
| In, active peroxide | 697.81 | 0 | 0 |
| **Total in** | **2464.57** | **191.57** | **877.09** |
| Out, MITC | 1000.00 | 191.57 | 438.54 |
| Out, sulfur | 219.27 | 0 | 219.27 |
| Out, sodium thiosulfate (anhydrous basis) | 540.60 | 0 | 219.27 |
| Out, NaOH equivalent | 273.51 | 0 | 0 |
| Out, water | 431.18 | 0 | 0 |
| **Total out** | **2464.57** | **191.57** | **877.09** |

Totals precede rounding. Actual per-pass and overall conversion, selectivity and recovery are OPEN because isolated yield combines reaction and separation losses. Peroxide decomposition and other sulfur oxidation states could change oxidant demand.

## Hazards and next deliverable

PubChem reports acute inhalation toxicity, lachrymatory effects and flammable vapour. The patent describes strongly exothermic oxidation. Separately, exothermic peroxide decomposition can evolve oxygen (NASA). Require calorimetry, compatibility, relief, exposure and vent treatment review including loss of cooling and blocked condensers. **This brief does not establish safe handling conditions.**

After review, prepare a block flow diagram with a sulfur and water inventory. US3787472A Example 1 reports 75–87.5% isolated yield relative to the upstream carbon disulfide charge. The example includes salt synthesis outside our gate. Obtain a measured salt assay at the reactor inlet before comparing yields across boundaries. Obtain feed assays, sulfur speciation, aqueous losses, kinetics, operating window, residence time and waste acceptance limits. Test an electrolyte activity model for reactor liquor and NRTL for condensate against measured vapour–liquid and liquid–liquid equilibria before estimating utilities. No plant performance benchmark or 3D work is approved.

## Source register

### Qualitative use only

- [Ullmann’s, Thiocyanates and Isothiocyanates, Organic](https://doi.org/10.1002/14356007.a26_749), original edition, §2.4 pp. 613–615, §§2.5–2.6 p. 615, §§2.8–2.11 pp. 615–617. Wiley copyright. Production sections read by issue author, accessed here through #1709 notes only. Route families, forms and sulfur species.
- [PubChem CID 11167](https://pubchem.ncbi.nlm.nih.gov/compound/Methyl-isothiocyanate), hazard excerpts reviewed. Mixed contributor rights, no blanket reuse assumed.
- [NASA NTRS 19690014038](https://ntrs.nasa.gov/citations/19690014038), oxygen generator discussion, PDF p. 49, equation 6 excerpt reviewed. Contractor rights unverified, qualitative facts only.

### Numerical use

- [US3787472A](https://patents.google.com/patent/US3787472A/en), Example 1 reviewed online. US patent disclosure, public-domain technical facts only. Integrated yield benchmark and qualitative oxidation and recovery sequence. No patent values enter the balance.

- [Caleb Bell and contributors, chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/), MIT licence. Queried `chemicals.elements.periodic_table` for C, H, N, Na, O and S atomic masses. All stream quantities are original calculations under the stated assumptions.
