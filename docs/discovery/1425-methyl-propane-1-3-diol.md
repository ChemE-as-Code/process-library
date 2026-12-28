# 2-Methyl-1,3-propanediol from allyl alcohol

[Issue #1425](https://github.com/ChemE-as-Code/process-library/issues/1425) · P3 · trackers #306 and #174.
Discovery brief only. Calculation maturity and review **not assessed**.
No process ID or tier assigned.

## Where the product belongs

Model 2-methyl-1,3-propanediol (MPD) as a **co-product line of a future
allyl alcohol route to 1,4-butanediol (BDO)**. One reactor sets both
carbon skeletons. A separate MPD plant model would risk counting the same
feed and catalyst loop twice. The split below also makes BDO offtake a
constraint on MPD capacity.

The check of `coverage.yaml` (BDO, issue #579), `chemicals/chemicals.yaml`
and `processes/` found BDO and propylene oxide (PO), but no dedicated MPD
entry. The manifests and design notes distinguish four neighbours.

- `1-4-butanediol-1` (closed #579) follows Reppe chemistry. Acetylene and
  formaldehyde give linear butynediol. Hydrogenation preserves that chain,
  so the model produces no MPD. Its dewatering and vacuum finishing operations
  are precedents only.
- `propylene-oxide-1` can supply PO from its hydrogen peroxide route.
- `allyl-chloride-1` chlorinates propylene. Its chloride would require a
  separate conversion to allyl alcohol and chloride waste handling.
- `n-butyraldehyde-1` illustrates syngas handling and aqueous Rh recovery.
  Its propylene feed gives butanals without the hydroxyl group. Neither its
  catalyst partition nor its isomer split transfers directly.

[Butanediols #877](https://github.com/ChemE-as-Code/process-library/issues/877)
and [#834](https://github.com/ChemE-as-Code/process-library/issues/834)
are related and outside this brief. Cross-check their live scope before
opening children.

## Route evidence

1. Isomerise PO to allyl alcohol (both C3H6O).
   [US 5,292,974 A](https://patents.google.com/patent/US5292974A/en),
   description and Example 2, gives a catalyst candidate, lithium phosphate
   on sodium Y zeolite. The example concerns preparation.
2. Hydroformylate allyl alcohol with CO and H2. Linear addition gives
   4-hydroxybutanal and branched addition gives 3-hydroxy-2-methylpropanal.
   [US 11,613,510 B2](https://patents.google.com/patent/US11613510B2/en),
   sole unnumbered Example, Table 1, methylcyclohexane run, reports
   **9.57 linear per branched aldehyde** at 65 °C and 200 psig in batch
   with Rh and cyclobutane diphosphine ligand A (1 mol Rh per 2 mol ligand).
   The patent projects diol production from aldehydes.
3. **ASSUMED** train for screening follows water extraction and return of the
   organic Rh phase with aqueous hydrogenation over supported nickel.
   The linear aldehyde gives BDO and the branched aldehyde gives MPD.
   **ASSUMED** finishing removes water and lights before vacuum fractionation
   of the two diols. Column order, recoveries and achievable grades remain open.

Both public patents were read in relevant part. Only factual observations
and original calculations are used. The licensed discovery pointer is
[Ullmann’s, Alcohols, Polyhydric](https://doi.org/10.1002/14356007.a01_305.pub2),
pub2, §2.3.6, p. 270. The issue reports a production-section read.
No independent full-text access here and no licensed design inputs or exhibits reused.

## Ideal joint balance per tonne of MPD

For either branch, hydroformylation consumes one hydrogen molecule and
aldehyde reduction consumes another.

- C3H6O + CO + H2 → C4H8O2
- C4H8O2 + H2 → C4H10O2
- Overall from PO, C3H6O + CO + 2 H2 → C4H10O2

Using rounded atomic masses C 12.011, H 1.008 and O 15.999, the mass
check in kg/kmol is 58.080 + 28.010 + 2 × 2.016 = 90.122.
**ASSUMED** pure feeds, complete conversion to the two target branches,
equal quantitative reduction and recovery, and no purge losses.
The branched fraction among these aldehydes is 1/10.57 (9.46%).
Both products have the same molar mass, so **1.000 t MPD accompanies
9.570 t BDO**. Total throughput is 10,570/90.122 = 117.285 kmol of diols.

Multiplying by the reactant coefficients and molar masses gives
6,811.94 kg PO, 3,285.17 kg CO and 472.89 kg H2 (half at each reaction
using hydrogen), totalling 10,570.00 kg. These are joint net requirements.
Allocation of shared inputs and emissions between BDO and MPD remains open.

## Next decision

Seek review of this boundary before a **two-product block flow diagram**
with separate loss and recycle streams. Use the batch ratio as a selectivity
benchmark only. No plant inventory, balanced PFD or 3D work is authorised
by this brief.

- **ASSUMED** gate runs from liquid PO and gaseous CO and H2 to separate
  liquid diols, excluding feed manufacture and downstream use. Geography,
  annual capacity, existence of a standalone MPD plant, feed impurities,
  delivery conditions and product purity and water limits are unknown.
- Obtain continuous per-pass and overall yields, C3 side products, kinetics,
  residence times, operating windows, catalyst life and Rh loss to aqueous
  streams and purge. Test NRTL (ASSUMED) against measured extraction LLE
  and water/diol and diol/diol vacuum VLE before selecting the column sequence.
- Quantify compression and vacuum power, steam, cooling and fuel per joint
  basis. Include vent gas, wastewater, heavy ends and spent catalyst.
  Review CO exposure, PO reactivity, flammable gas containment and materials
  compatibility before equipment selection.
