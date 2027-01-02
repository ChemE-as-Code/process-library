# Pivalic acid by Koch carbonylation

Issue [#1581](https://github.com/ChemE-as-Code/process-library/issues/1581), reference collection and proposed brief only. Human acceptance of the route, basis and limitations is open. Calculation maturity is unassessed.

## Product and overlap

Choose pivalic acid. A single C5 structure [I] and two existing olefin suppliers allow a defined component list. Even if neodecanoic acid has the larger market as suggested in #1581, comparative volumes remain unverified. That variant needs a propene-trimer nonene supply, feed isomer distribution and C10 acid pseudo-component properties. Neononanoic acid also stays separate.

[Coverage](../../coverage.yaml) mentions pivalic acid as a ketonization feed for pinacolone. No matching neo-acid production entry was found. In the supplied issue context, #1351 concerns upstream higher olefins and #1539 downstream vinyl esters. Neither step belongs here. No live issue search or child creation. Check remaining cross-links (#895, #1490, #1201) before splitting work.

Use [MTBE cleavage](../isobutene-1/) or [alcohol dehydration](../isobutene-tba-1/) for purified isobutene. Exclude mixed C4 feed to avoid assigning other olefins the same selectivity. Direct [tert-butanol](../tert-butanol-1/) could bypass dehydration but shifts water addition into the acid phase and changes injection kinetics [B]. Compare it separately.

[Hydrogen-1](../hydrogen-1/) exports hydrogen from reforming and PSA. Its internal syngas cannot serve as a purified CO export. The two pilot skids in [co2-electrolysis-bpm-1](../co2-electrolysis-bpm-1/) (coverage ID `carbon-monoxide-co2-electrolysis`) each produce 0.1 kg/h of CO, far below the stoichiometric demand of 1,250 kg acid/h × 0.27425 kg CO/kg acid ≈ 343 kg CO/h. External CO supply and impurity limits remain gaps.

## Proposed basis

All following site and grade choices are **ASSUMED** for comparison.

- Generic industrial site in the Netherlands, 10,000 t/y of finished acid over 8,000 operating h/y, hence 1,250 kg/h average.
- Pressurised liquid isobutene and compressed gaseous CO treated as pure for stoichiometry, liquid demineralised water and aqueous sulfuric acid from [sulfuric-acid-1](../sulfuric-acid-1/) after strength adjustment. Delivery pressures, temperatures, actual assays and tolerable moisture, inerts and oxygenates remain open.
- Distilled liquid at 50 °C near atmospheric pressure in heated storage, at least 99 wt% pivalic acid. Confirm freezing margin, colour, water, sulfate and higher-acid limits before defining a registry grade.

Compare direct tert-butanol feed with purified isobutene per tonne of finished
acid at the proposed grade. Track water entering the acid loop and the need
for reconcentration, excluding manufacture of either purchased feed.

## Chemistry and evidence

Select aqueous sulfuric acid for the measured mixing sensitivity [B], local supply option and potential recovery by settling and reconcentration. Dilution creates a corrosion and evaporation burden. BF3 with water [P] requires tracking volatile catalyst and fluoride losses. A phosphoric acid carrier would add another acid to the recovery balance. HF would require dedicated vapour recovery and fluoride-compatible containment [H]. No comparable recycle efficiencies or corrosion rates established.

[B], experimental section and Table 1 (p. 321), give a useful **alcohol-route benchmark**. At 293 K and 40 bar CO partial pressure with 96 wt% aqueous sulfuric acid, the low injection series at 0.0009 mol/s and 1800 rpm reports 83% total molar acid yield by titration and 71% C5 carbon yield by GC. The former counts higher acids too. Neither measures isolated product recovery. Use the same temperature, CO partial pressure and acid strength as an **ASSUMED** screening point for isobutene. Verify against the olefin series in Fig. 3 before assigning any yield. Mixing and CO transfer compete with oligomer formation, so stirrer speed alone cannot establish scale-up.

Atom balances derived from the formulas, with simplified competing pathways motivated by [B, P]:

- C4H8 + CO + H2O → C5H10O2
- C4H10O + CO → C5H10O2 (net alcohol variant)
- 2 C4H8 → C8H16, then C8H16 + CO + H2O → C9H18O2
- 3 C4H8 → C12H24 (representative heavier oligomer)

For 1 kg pure acid at complete selective reaction, use the [registry atomic weights](../../scripts/registry.py) (IUPAC 2021 abridged, C 12.011, H 1.008, O 15.999). Product molar mass = 5×12.011 + 10×1.008 + 2×15.999 = 102.133 g/mol. Ideal inputs in kg are isobutene 56.108/102.133 = 0.54936, CO 28.010/102.133 = 0.27425 and water 18.015/102.133 = 0.17639. These exclude wash water and losses. Reaction enthalpy remains open pending phase-specific formation enthalpies and separate acid dilution heat.

## Battery limits and unresolved design work

Proposed operations are **ASSUMED**. Include feed conditioning and CO compression, cooled stirred gas–liquid carbonylation with metered olefin, controlled water addition for hydrolysis, gas disengagement and pressure letdown. Recover CO for recompression subject to purity and send an inert-control bleed and residual flash gas to closed treatment. Settle the liquids, purge contaminated acid for treatment, reconcentrate and cool the recovered aqueous phase and restore strength with make-up. Demonstrate phase separation and acid stability before crediting recycle.

Wash crude organic acid, remove water and light hydrocarbons, then fractionate under vacuum to heated product storage. Route separated oligomers and higher-acid bottoms to residue handling without co-product credit. Send acidic wash water and contaminated condensate to neutralisation and wastewater treatment. Exclude upstream manufacture, central waste disposal and ester production. Reuse site compression, cooling, decanting and distillation services where compatible. Electricity for drives and vacuum, cooling duty, steam for evaporation, reboilers and tracing, and any treatment fuel per tonne remain open.

Pressure containment failure can release toxic, flammable CO [C]. Review gas detection, isolation, ventilation and closed relief disposal. Acid mist, burns and heat release on dilution [S] require containment and review of heat removal and loss of agitation. Qualify metallurgy, seals and linings separately for concentrated, diluted and hot recovery service. No material selection or safety approval.

Screen electrolyte NRTL for aqueous acid speciation and an equation of state for compressed gas with CO solubility data. Require measured water/acid/organic LLE, acid association in VLE, oligomer properties, wash losses and column recoveries. Obtain kinetics and gas transfer data, residence time, per-pass and overall conversion and selectivity, catalyst life, purge and make-up rates. Laboratory extraction [B] does not validate the proposed settler.

After human review the next bounded deliverable is a BFD identifying recycle paths, treatment interfaces and sampling points for acid strength and C5 recovery. No automatic progression to modelling or 3D.

## Source register

Accessed 2026-12-27 unless noted. Only the indicated portions were reviewed. Use identifiers and individually cited facts in original wording. No redistribution of source text, figures, tables or datasets. Patent examples imply no permission to practise a process.

- **I** [PubChem CID 6417, Pivalic acid](https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/6417/JSON), names and identifiers, CAS, InChIKey and ChEBI cross-reference for the registry.
- **B** Brilman et al., *Catalysis Today* 66 (2001), 317–324, [DOI](https://doi.org/10.1016/S0920-5861(00)00618-0), [accessible text](https://www.academia.edu/31929079/Mass_transfer_effects_in_the_H2SO4_catalyzed_pivalic_acid_synthesis), sections 2–4, Fig. 3 caption and discussion and Table 1. Mechanism, analytical basis and mixing benchmark.
- **P** [US5227521A](https://patents.google.com/patent/US5227521A/en), Examples preamble and Examples 1–3. BF3/water alternative and competing oligomers only.
- **C**, **S**, **H** NIOSH Pocket Guide entries for [CO](https://www.cdc.gov/niosh/npg/npgd0105.html), [sulfuric acid](https://www.cdc.gov/niosh/npg/npgd0577.html) and [HF](https://www.cdc.gov/niosh/npg/npgd0334.html), physical hazards, incompatibilities and symptoms for hazard screening.
- **Pointer only**, not accessed here. Ullmann, [Carboxylic Acids, Aliphatic, pub2](https://doi.org/10.1002/14356007.a05_235.pub2), §§4.2.2 pp. 6–7 and 7.7 p. 11 per #1581. No design inputs taken.

## Proposed coverage for review under ADR 0073

```yaml
- id: pivalic-acid
  title: Pivalic acid
  chemical: pivalic-acid
  family: oxygenates
  volume: {band: "n/a"}
  relevance: {ghg: n/a}
  feeds: []
  open_sources: []
  tier: 1
  covered_by: []
  note: "pivalic-acid-1 is a proposed brief for production from isobutene, carbon monoxide and water. No achieved tier."
```
