# Ethylene dibromide design brief

## D1. Select the standalone addition route

For [#1587](https://github.com/ChemE-as-Code/process-library/issues/1587)
(parents #306 and #174), use purified liquid 1,2-dibromoethane (EDB) as
the gate product. The local coverage and manifest search found no EDB producer.
The dibromoethane route under 1,4-dioxane consumes an intermediate.
The related leads #875 and #136 remain cross-references from discovery.
Live issues have not been independently checked.

Use ethylene-1 (steam cracking) and bromine-1 (brine recovery) as potential
suppliers outside the gate. Benzyl-bromide-1 substitutes bromine into toluene
and produces HBr. Carbon-tetrabromide-1 uses aqueous haloform chemistry.
Hydrogen-bromide-1 burns hydrogen with bromine. Review their bromine handling,
absorption and distillation concepts for reuse without importing their yields
or assuming an acid co-product. Follow benzyl-bromide-1's taxonomy convention.

Route screening (engineering judgements unless cited):

- **Select direct liquid-phase addition.** EPA §E.1.1 documents this route.
  It uses the two available feed types directly and permits cooling in the
  liquid reaction zone.
- **Defer gas-phase contact.** It would require vaporising the assumed liquid
  bromine feed without a demonstrated heat-removal advantage.
- **Defer HBr addition to vinyl bromide or successive addition to acetylene.**
  Both need evidence of selectivity for 1,2- over 1,1-dibromoethane before
  the separation burden can be assessed.
- **Exclude bromine extraction from brine into tetrabromoethane.** US3095459A
  integrates upstream bromine recovery and adds a solvent separation.

## D2. Normalise to one tonne of contained EDB

Generic site, no annual capacity or hourly rate selected. ASSUMED pure gaseous
ethylene and liquid bromine for the stoichiometric calculation only. Specify
feed moisture, inerts and other olefins, delivery states and product assay,
water, colour and residual free bromine limits with suppliers and users.

Uncatalysed addition conserves both bromine atoms in the product.

    C2H4(g) + Br2(l) → C2H4Br2(l)
    M(Br2) by difference = 187.861 − 28.0532 = 159.8078 kg/kmol
    EDB = 1000 / 187.861 = 5.323 kmol
    Ethylene = 1000 × 28.0532 / 187.861 = 149.33 kg
    Bromine = 1000 × 159.8078 / 187.861 = 850.67 kg
    Total = 1000.00 kg, of which 85.07% is bromine

These are ideal incorporation benchmarks. Actual make-up must include losses.

## D3. Prioritise heat removal at the gas-liquid contact

Hess's law at 298.15 K, using standard formation enthalpies in kJ/mol
and zero for elemental bromine in its liquid reference state, gives

    ΔrH° = −80.3 − (52.47 + 0) ≈ −132.8 kJ/mol
    Heat released = 132.8 MJ/kmol × 5.323 kmol/t ≈ 707 MJ/t

This screening estimate excludes mixing, sensible and phase-change duties.
EPA §E.1.1 describes internal cooling coils. The jacket and external loop
below are engineering alternatives proposed here.
Local gas absorption can concentrate heat release. Compare a jacketed contactor
(limited by vessel area) with recirculating EDB through an external cooler
(more area available, additional leak points and dependence on circulation).
Carry the loop forward provisionally. Require calorimetry, gas uptake data
and cooling or circulation failure analysis before sizing or setting feed limits.

## D4. Include purification and containment

Proposed sequence after reaction is residual bromine washing or neutralisation,
aqueous phase separation, drying and distillation to closed product storage.
US3095459A Example 1 describes a soda wash followed by vacuum distillation
to separate EDB from tetrabromoethane. This supports the order of those
operations by analogy only. The full sequence, including phase separation
and drying, is ASSUMED pending impurity and product specifications.

Track wash water and reagent, cooling water for reaction and condensation,
electricity for circulation and gas handling, and reboiler steam. Utility
grades, consumption and waste treatment destinations remain open.

Carcinogenicity and the mutagenicity concern flagged in #1587 warrant closed
transfer and sampling. Collect reactor vent gas (unreacted ethylene, traces
of bromine and possible EDB carryover), tank vents and column noncondensables.
Include bromine scrubbing and separate assessment of residual organics and
flammable gas treatment before discharge. A later inventory must reconcile
bromine in product, spent scrubber liquor, wash effluent, dryer waste,
distillation rejects, treated vents and fugitive losses. Count ethylene slip
and EDB emissions separately. Exclude downstream conversion and use.

## D5. Hold for review

The discovery account supplies no reactor conditions or yields. Temperature,
pressure, residence time, side reactions, per-pass and overall conversion,
selectivity, separation recoveries and recycle rates are unknown. Any interim
values must be marked ASSUMED. Screen Henry's law for ethylene uptake and
NRTL for liquid equilibria against measured solubility, VLE and LLE data.
Kinetics, electrolyte chemistry, corrosion compatibility in wet and dry
service and plant benchmarks still need evidence.

Next deliverable after human review is a block flow diagram identifying
recycle, heat sinks and all loss paths. No tier, inventory or 3D progression.

## Evidence and reuse

- [US EPA, Final Scope of the Risk Evaluation for Ethylene Dibromide](https://www.epa.gov/sites/default/files/2020-09/documents/casrn_106-93-4_ethylene_dibromide_finalscope.pdf)
  Read Appendix E §E.1.1 and Figure_Apx E-1 for liquid-phase addition and internal coils. Factual summary only. No figure or operating limits adopted.
- [US3095459A, Production of ethylene dibromide](https://patents.google.com/patent/US3095459A/en)
  Read Description, Example 1 for solvent extraction, washing and distillation. Qualitative comparison only. No text, conditions or yields reproduced.
- Ullmann's *Bromine Compounds*, pub2, [DOI](https://doi.org/10.1002/14356007.a04_405.pub2),
  §1.4.1 pp. 8–9, exposure discussion p. 18 and §1.6 p. 19. Read status
  reported by #1587 only. Citation and scope pointer only.
- Public records read for individual facts, linked in process.yaml. NIST
  Chemistry WebBook SRD 69 identity headers supply the molecular weights.
  Ethylene gas thermochemistry uses Chase (1998). ATcT v1.122n species 783,
  correlated species section, supplies the condensed entry 106-93-4*500
  for EDB, distinct from the gas entry at the page head.
- [ILO/WHO ICSC 0045](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=0045&p_lang=en&p_version=1),
  June 2012, classification and long-term effects read for cancer hazard.
  Only original calculations and scope notes are included. No source tables,
  illustrations or proprietary design data are redistributed.
