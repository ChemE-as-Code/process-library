# Benzonitrile design brief

## Decision and overlap

For #1591 (trackers #306 and #174), select vapour-phase toluene ammoxidation
with ammonia and air. Use a fixed bed provisionally because Example 7 is
the only worked example in patent A with air and links the feed to a yield
and condensation step. A cooled multitubular bed is ASSUMED for heat-removal
studies. The choice between fixed and fluidised beds remains open because
the examples vary catalyst and operating conditions alongside bed type.
Bed geometry and industrial viability also remain open.

* Benzoic acid plus ammonia via amide formation and dehydration has the net
  balance C7H6O2 + NH3 → C7H5N + 2 H2O. It could use the flaked acid from
  [benzoic-acid-1](../benzoic-acid-1/process.yaml) (#870), adding upstream
  oxidation and acid isolation on a common toluene basis. Patent F uses liquid benzonitrile
  under reflux with a dehydration catalyst. This avoids mixing the organic
  feed with air at this step but requires a starting stock of product and
  separation of reaction water. Compare net yields from toluene before
  considering a switch.
* Liquid-phase ammoxidation (B) offers stirred heat transfer but adds gas
  dispersion, dissolved catalyst retention and bromide corrosion questions.
  Example 1 starts with benzonitrile in the charge and returns organic
  condensate. A comparison needs net product after correcting for initial
  and final holdup. Defer this variant pending comparable isolated
  yields and catalyst losses.

No dedicated entry in [coverage.yaml](../../coverage.yaml) or competing
production folder was found. The related issues supplied with #1591 distinguish
benzylamine by hydrogenation (#738) and benzoguanamine with dicyandiamide
(#1080) as downstream uses. Both and solvent use are outside the gate.
No child issue proposed.

Proposed unranked coverage entry (ADR 0073) for maintainer review —
id and chemical `benzonitrile`, title “Benzonitrile by toluene ammoxidation”,
family `nitrogen-organics`, feeds toluene, ammonia and air, source A,
candidate `benzonitrile-1` (brief only). Volume, relevance and tier open.

## Reference basis and benchmark

ASSUMED accounting basis is 1 kg of pure benzonitrile equivalent in distilled
liquid at the plant gate. Assay, water, colour and residual toluene limits
await a purchaser specification. Capacity, annual operating hours, site,
country, grid mix and storage conditions are open. No annualisation.

ASSUMED receipts are liquid toluene from [btx-1](../btx-1/process.yaml),
anhydrous liquid ammonia from [ammonia-1](../ammonia-1/process.yaml) and
ambient gaseous air. Vaporisation and air compression are inside. Check
supplier impurities, moisture, delivery pressures and catalyst poisons.
For screening take dry air as 21 mol% O2 and 79 mol% N2 (ASSUMED).

Patent A recommends a molar toluene/NH3/air ratio of 1:5:40 at about
400–420 °C and a space velocity of 0.25 h⁻¹. This supplies about
40 × 0.21 = 8.4 mol O2 per mol toluene. The worked cases differ.

* Example 1 uses O2 at 420 °C with the preferred V:Cr:Sb:Bi ratio of
  1:3:3.5:2 on alumina in a “flüssig” bed (apparently fluidised). Toluene
  conversion is 100% and benzonitrile yield is 95.4 mol%.
* Example 6 uses O2 in a fixed bed at 380 °C. Toluene conversion is 87%
  and benzonitrile yield is 80.9 mol%.

Example 7 reports the lowest yield among the fixed-bed examples. It uses
a non-preferred catalyst of silica-supported V/Cr/Sb/Bi
oxides at 480 °C with molar toluene/NH3/air of 1/5/25, complete toluene
conversion and 55 mol% benzonitrile yield on feed. The reported space
velocity of 0.25 h⁻¹ and productivity of 132 g benzonitrile per litre of
catalyst per hour are consistent with a liquid toluene volume basis.
Assuming 867 g/L for liquid toluene and using source C molar masses,
0.25 × 867 × 0.55 × 103.1213/92.1384 ≈ 133 g/(L catalyst·h).

For Example 7 the apparent
selectivity is 0.55/1 = 55% if isolation is quantitative. Per mole fed,
7 × 0.55 = 3.85 mol C appears in product and 7 − 3.85 = 3.15 mol C
(45%) remains unresolved, including potential recovery losses. Use this
as a benchmark through isolation. For a screening oxygen check,
25 × 0.21 = 5.25 mol O2 enters per mole of toluene. Formation of the
isolated product and complete combustion of all remaining toluene would
consume 1.5 × 0.55 + 9 × 0.45 = 4.875 mol O2. That hypothesis leaves
only 0.375 mol O2 for ammonia oxidation and residual oxygen. Measure
outlet O2, CO, CO2, HCN and condensate carbon to test it. The data cannot
establish combustion losses or distillation recovery. Pressure, kinetics,
catalyst life and overall plant yield remain open.

## Element accounting

Main reaction and balanced screening paths (our balances). The side paths
are limiting allocations for future reconciliation, without measured extents.

- C7H8 + NH3 + 1.5 O2 → C7H5N + 3 H2O
- C7H8 + 9 O2 → 7 CO2 + 4 H2O
- 2 C7H8 + 11 O2 → 14 CO + 8 H2O
- C7H8 + NH3 + 8.5 O2 → HCN + 6 CO2 + 5 H2O
- 4 NH3 + 3 O2 → 2 N2 + 6 H2O

Ideal main reaction only, using molecular weights from source C in g/mol, with complete
recovery. Calculated kg per kg of benzonitrile are 92.1384/103.1213 =
0.8935 toluene, 17.0305/103.1213 = 0.1652 ammonia and
1.5 × 31.9988/103.1213 = 0.4655 oxygen. These exclude excess and
recycle. The registry uses abridged atomic weights, which account for the
small difference in product molar mass.

Heat of reaction and adiabatic rise remain open pending consistent
gas-phase formation enthalpies, heat capacities and side-product analysis.

## Proposed gate and review questions

All treatment choices below are ASSUMED. Include effluent cooling and
condensation (A), aqueous quench, phase separation, light-end stripping
and finishing distillation. Hold lights for analysis before allowing
toluene return. Send heavy residues to controlled destruction. Verify
phase split, dissolved organics, azeotropes, thermal stability, column
pressure and product losses before specifying cuts.

* Test ammonia capture and stripping with vapour recycle and an aqueous
  purge. [Phthalonitrile-1](../phthalonitrile-1/DESIGN.md) (#1506) offers
  phosphate recovery and tail-gas treatment concepts. Its fluidised
  o-xylene reactor, intermediate recycle and solid filtration do not
  transfer. [Acrylonitrile-1](../acrylonitrile-1/) (#460) also offers
  quench experience. Check cyanide carryover before closing any recycle.
* Include thermal oxidation of residual gas containing hydrogen cyanide
  (`hydrogen-cyanide`), CO and organics. No HCN credit. Revisit chilled
  absorption and rectification as in [hydrogen-cyanide-1](../hydrogen-cyanide-1/process.yaml)
  only with measured loading and a buyer. Verify destruction, NOx and
  stack limits. Segregate cyanide-bearing condensate and purge for enclosed
  treatment, verify cyanide destruction and remove ammonia and organics
  before site wastewater handoff. Discharge criteria and sludge fate open.
* Screen NRTL for organic/water VLE and LLE against measured binary and
  ternary data. Require aqueous electrolyte speciation for NH3, HCN,
  CO2 and absorber salts. Interaction parameters and solubilities are
  unverified. Quantify steam for stripping and columns, cooling water,
  blower and pump electricity and oxidiser fuel per kg later. Steam
  generation from reactor cooling is possible but receives no credit.
* Hazard review must establish the mixed toluene/ammonia/air flammability
  envelope including startup and loss of dilution. The patent ratio is
  no safe operating limit. Assess hot spots, cooling failure, trips and
  relief, HCN containment and detection (E), acidification of cyanide
  liquor, ammonium salt plugging in cold lines and spent catalyst disposal.
  Materials selection awaits corrosion and deposition studies.

**Acceptance remains open for a human reviewer.** Next deliverable after
acceptance is a BFD only, showing the gas and aqueous purge destinations
and the provisional ammonia loop. No balance, inventory or 3D release.

## Evidence register

Accessed 2026-12-27. Open records below support individual facts and
original calculations only. No rights to republish source material assumed.

- A. [DE2632628A1, production of benzonitrile](https://patents.google.com/patent/DE2632628A1/en),
  German description and Examples 1, 6 and 7 via Google Patents. Recommended
  air conditions, reactor comparisons, productivity and condensation.
  Check the scan before using ambiguous OCR for catalyst proportions.
- B. [US3246028A, preparation of carbocyclic aromatic nitriles](https://patents.google.com/patent/US3246028A/en),
  Example 1 apparatus and charge read for the manganese/bromide alternative.
- C. NIST Chemistry WebBook, SRD 69, identity and molecular weight headers
  read for [benzonitrile](https://webbook.nist.gov/cgi/cbook.cgi?ID=C100470)
  (also CAS and InChIKey), [toluene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108883),
  [ammonia](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664417) and
  [oxygen](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782447).
- D. [Fisher Scientific, TCI B008225G](https://www.fishersci.com/shop/products/benzonitrile-tci-america-2/B008225G),
  indexed specifications excerpt read for the PubChem CID.
  [ChEBI 27991](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:27991),
  entity header and structure identifiers read for the ChEBI ID and InChIKey.
- E. [CDC/NIOSH, Hydrogen Cyanide (AC)](https://www.cdc.gov/niosh/ershdb/EmergencyResponseCard_29750038.html),
  indexed warning properties excerpt read for unreliable odour warning.
- F. [US2770641A, Preparation of benzonitrile](https://patents.google.com/patent/US2770641A/en),
  description of reactant addition and reflux read in the indexed excerpt
  for the benzoic acid alternative.
- Pointer from #1591 only, not accessed or used for values —
  [Ullmann, Benzoic Acid and Derivatives](https://doi.org/10.1002/14356007.a03_555),
  original edition, §8.4 p. 335 and §9/Table 8 pp. 339–341. Licensed
  material excluded. Downstream uses follow the issue.
