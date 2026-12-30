# Phosphorus trichloride by direct chlorination

**Unreviewed discovery brief** for [#1138](https://github.com/ChemE-as-Code/process-library/issues/1138), coverage tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. Calculation maturity not assessed. No process ID reserved.

## Product and route choice

Deliver **1,000 kg of contained PCl₃** in liquid product at the storage tank. Target the PF grade assay of at least **99.50 wt%** ([PCC specification](https://www.products.pcc.eu/wp-content/uploads/import/api/f7aef669-283e-4fb1-a8d4-e0175bf69754/trojchlorek-fosforu-pf_tds_en.pdf), p. 1, technical requirements). At that limit the gross shipment would be 1,000 / 0.995 = 1,005.03 kg (calculated). Impurity composition and compliance with the other PF limits remain OPEN.

Select continuous gas–liquid chlorination. The European Commission's [Speciality Inorganic Chemicals BREF](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/sic_bref_0907.pdf#page=218) documents both European production routes (pp. 187–189). The boiling liquid process couples reaction and purification and reports over 99.9% yield on chlorine. The gas-phase alternative uses a combustion chamber followed by separate distillation stages and by-product recovery. The integrated still is the better starting point for testing purchased heat demand.

**ASSUMED model capacity of 50,000 t/year** takes its scale from [CN115259114B, Example 1, paragraph 0034](https://patents.google.com/patent/CN115259114B/en). That example uses a microchannel reactor and flash separation. A named operating site or permit tying this capacity to the boiling process remains OPEN.

## Battery limits and hazards

- Receive solid white phosphorus under water and melt it under the water cover (ASSUMED delivery arrangement). Separate sludge and exclude entrained water before transfer. Receive dry gaseous chlorine at the gate. Upstream furnace production and chlorine generation are outside.
- Feed molten phosphorus and chlorine continuously into boiling PCl₃. Maintain a small phosphorus excess to suppress PCl₅ and a nitrogen blanket to limit oxygen ingress and POCl₃ formation. Fractionate vapour under reflux, condense overhead and send net liquid to nitrogen-blanketed storage.
- Include separate phosphorus-handling and condenser vent scrubbing, aqueous caustic supply, treated gas discharge and liquor transfer to wastewater treatment. Periodically recover volatile material from the still and send heavy organic residues to waste treatment. End at waste handoff and product storage. See BREF Fig. 6.10, §§6.2.2.2.1.1, 6.2.2.4 and 6.2.3.

[NIOSH on white phosphorus](https://www.cdc.gov/niosh/npg/npgd0507.html) (reactivities) flags spontaneous ignition in moist air. [Chlorine exposure](https://www.cdc.gov/niosh/npg/npgd0115.html) (symptoms) can cause pulmonary oedema. PCl₃ reacts violently with water (PCC, p. 1, solubility). Isolation of water-covered feed handling and wet scrubbers from dry chloride equipment, chlorine containment and loss of condenser cooling need hazard review.

## Calculated elemental balance and Tier-0 comparison

Use P₄ + 6 Cl₂ → 4 PCl₃ (BREF p. 187, equation 1). The reference is `phosphorus-trichloride-from-phosphorus-chlorine` in `lci/open/chemicals-feeds-b.yaml`, inputs and source notes. Its atomic masses give 30.974 + 3 × 35.453 = 137.333 kg/kmol. ASSUMED steady inventory and complete selective conversion give the following net requirements on a pure-component basis.

| Element | Feed calculation (kg) | In contained product (kg) | In minus out (kg) |
| --- | ---: | ---: | ---: |
| P in white phosphorus | 1,000 × 30.974 / 137.333 = 225.539 | 225.539 | 0 |
| Cl in chlorine | 1,000 × 106.359 / 137.333 = 774.461 | 774.461 | 0 |

Total residual = 225.539 + 774.461 − 1,000 = 0 kg. Dividing by 1,000 supports Tier-0's **0.22554 kg P and 0.77446 kg Cl₂ per kg** after rounding. These are theoretical minima. The reported chlorine yield supports a close approximation but cannot identify slip. The excess phosphorus is circulating inventory until lost or purged.

**OPEN** quantities include excess inventory, PCl₅ and POCl₃ production, chlorine slip, phosphorus sludge, still purge, vent losses, scrubber water and caustic use, and liquor mass and composition. Their contributions are ASSUMED zero in this ideal balance only. Plant residuals require assays and measured flows across a full purge cycle.

## Calculated heat screen

Use the [NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7719122&Mask=1) gas-phase thermochemistry entry for PCl₃ (Chase, standard formation enthalpy). At 298.15 K the elemental reference states white P₄(s) and Cl₂(g) have zero formation enthalpy by definition. Taking **vapour** as the endpoint already charges the reaction for vaporising the net product.

- ΔH° = 4 × (−288.70) − (0 + 6 × 0) = −1,154.80 kJ per mol P₄.
- Per functional unit, (1,000 / 137.333) kmol PCl₃ × (−288.70 MJ/kmol) = **−2,102 MJ** before sensible heat corrections.

Reaction heat can cover normal distillation. BREF p. 188 reports roughly ten vaporisation duties per unit of product from reaction heat and describes operation under reflux. Actual reflux, condenser load, melting and startup duties remain OPEN. The vapour calculation gives no export credit.

Tier-0 assumes **0.03 kWh electricity and 0.3 kWh steam heat per kg**. BREF §6.2.3.1 identifies cooling fans as a power demand but gives no matching intensity. Both utility rates remain OPEN. Continuous reboiler steam lacks support for this route. Check auxiliary steam separately and reconcile Tier-0's chlorine vaporiser with the gaseous feed boundary.

## Library overlap and next tier

`processes/phosphorus-oxychloride-1/DESIGN.md` D-001 makes PCl₃ internally for oxidation. It exports no trichloride. The respective `process.yaml` feedstock records show separate demand for purchased PCl₃:

- `acetyl-chloride-1`, `feed:PCL3` uses 0.629 kg/kg acetyl chloride.
- `oxalyl-chloride-1`, `feed:PCL3F` uses 2.652 kg/kg oxalyl chloride.

A separate merchant entry is justified. Reuse the oxychloride chlorination balance where compatible and exclude downstream oxidation. Link chlorine to `chlor-alkali-1` on contained Cl₂ as in Tier-0. White phosphorus has no library process ([#1167](https://github.com/ChemE-as-Code/process-library/issues/1167)).

Advance to a Tier-1 engineering balance once site evidence resolves product recovery, purge and scrubber losses, and metered utilities. Keep Tier-0 unchanged pending that reconciliation.
