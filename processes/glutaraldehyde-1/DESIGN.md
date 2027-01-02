# Glutaraldehyde (50 wt% in water)

## Decision and overlap

Propose the acrolein and methyl vinyl ether route through aqueous product storage.
Stop at the solution sold by mass. Anhydrous glutaraldehyde is unstable (#1427),
so drying would change both the product and the recovery problem.

Checked [coverage](../../coverage.yaml) and process directories before addition.
Neither route nor a dedicated dialdehyde plant was present. Glyoxal (#1021)
is OHC–CHO, whereas this product is OHC–(CH2)3–CHO. The class issue #835
and trackers #306 and #174 are broader. Formaldehyde-1 and acetaldehyde-1
make smaller monoaldehydes. Their separation designs cannot establish this
product's aqueous equilibrium. Cyclopentanone-1 makes a ketone from adipic acid.
Only [acrolein-1](../acrolein-1/DESIGN.md) (#826) is a direct supply candidate.
Issue comparison uses the descriptions in #1427. No child proposed yet.

## Evidence register

Open records consulted for facts only. Patent examples are benchmarks for
individual operations, with no inference of plant performance or patent clearance.

- [JP2000072707A](https://patents.google.com/patent/JP2000072707A/en),
  English translation, description and Example 1 read selectively. The stirred
  autoclave example uses hydroquinone, 180 °C and 8 h residence for cycloaddition.
  The description discusses colour at 50% concentration. Neither establishes
  the proposed sales specification.
- [US7709686B2](https://patents.google.com/patent/US7709686B2/en),
  description excerpt on crude hydrolysate distillation read. Supports methanol
  overhead and aqueous bottoms. No extraction split established.
- [DE2261657A1](https://patents.google.com/patent/DE2261657A1/en),
  translated title and description excerpt screened for gas oxidation only.
  No verified yield or comparative economics.
- Identity records screened by CAS in NIST Chemistry WebBook SRD 69 for
  [cyclopentene](https://webbook.nist.gov/cgi/cbook.cgi?ID=142-29-0) and
  [methyl vinyl ether](https://webbook.nist.gov/cgi/cbook.cgi?ID=107-25-5),
  and [PubChem CID 3485](https://pubchem.ncbi.nlm.nih.gov/compound/3485)
  for glutaraldehyde. Identifiers only.
- Ullmann, Aldehydes, Aliphatic, [pub3](https://doi.org/10.1002/14356007.a01_321.pub3),
  §5.3.2, pp. 22–23. Discovery pointer from #1427 only, not consulted for design.

## Route screen and proposed gate

Ideal reactions derived by atom conservation.

- Gas oxidation opens cyclopentene directly, C5H8 + O2 → C5H8O2.
  Fewer reaction steps, but vapour handling, heat removal, selectivity against
  combustion (C5H8 + 7 O2 → 5 CO2 + 4 H2O) and capture from off-gas need evidence.
- Cycloaddition gives methoxydihydropyran, C3H4O + C3H6O → C6H10O2.
  Hydrolysis gives C6H10O2 + H2O → C5H8O2 + CH4O. Select this longer route
  because the upstream grade, intermediate preparation and alcohol removal
  each have a checkable reference. Market share remains unknown.

Compare the two routes per tonne of 50 wt% solution at the tank. Track fresh
organic feed, methanol or combustion products leaving the gate and water removed
or added. Exclude manufacture of cyclopentene, acrolein and the ether.

ASSUMED generic site, 8,000 operating h/a and 8,000 t/a of liquid
50 wt% aqueous glutaraldehyde for a simple 1 t/h comparison. ASSUMED
pressurised pure liquid methyl vinyl ether, demineralised liquid water
and liquid acrolein at the upstream assay. ASSUMED inhibited cycloaddition,
light reactant recovery for possible recycle, intermediate distillation,
acid hydrolysis, aqueous extraction with water alone if an organic layer
persists, methanol stripping, water adjustment and closed storage.
Confirm phase separation before specifying an extractor. Count wash water
toward dilution. ASSUMED mildly acidic dispatch without added product
stabiliser pending shelf-life tests. Feed inhibitor is distinct from product additives.

Include feed conditioning, vent capture, residue collection and utilities to tank.
Send light purge and vents to treatment, heavy oligomers to disposal, acidic
washings to wastewater treatment and methanol-rich distillate to separate
recovery without credit. Exclude upstream manufacture, external treatment,
shipping and use. Screen the acrolein plant's condenser and vent oxidation
concepts for reuse. Allow steam for columns, cooling water for condensers
and reactors, electricity for pumps and agitation, and possible oxidiser fuel.

## Hand check per tonne of 50 wt% solution

[CIAAW abridged weights](https://www.ciaaw.org/abridged-atomic-weights.htm), H, C and O entries read, rounded to C 12.011, H 1.008, O 15.999.
Formula sums in kg/kmol give the following ideal limit with complete
conversion, selectivity and recovery, ignoring trace additives.

- Active equivalent = 1,000 × 0.50 = 500 kg. Water retained = 500 kg.
  n = 500 / 100.117 = 4.9942 kmol.
- Acrolein = n × 56.064 = 279.99 kg. Ether = n × 58.080 = 290.06 kg.
- Hydrolysis consumes n × 18.015 = 89.97 kg water. Methanol out =
  n × 32.042 = 160.02 kg. Pure-feed water demand = 500 + 89.97 = 589.97 kg.
- [Committed ACRP](../acrolein-1/lca/inventory.csv) is 7,500.01 kg/h commercial
  liquid at [97.1 wt% with 2.85 wt% water](../acrolein-1/DESIGN.md). Demand = 279.9924 / 0.971 =
  288.35 kg/h or 100 × 288.35 / 7,500.01 = 3.84% of upstream output. Existing methionine demand precludes
  assuming spare supply. ASSUMED all feed water reaches hydrolysis or product,
  leaving 589.97 − 288.35 × 0.0285 = 581.75 kg fresh water. Reject the
  remaining 288.35 × 0.0005 ≈ 0.14 kg impurities in this idealisation.
  Rounded closure in kg is 288.35 + 290.06 + 581.75 = 1,000 + 160.02 + 0.14.
  Removing feed water upstream increases makeup by 8.22 kg.

## Open points before a BFD

1. Obtain reviewer agreement on grade, geography, scale, tier and supplier
   allocation. Confirm pH range, inhibitor carryover, colour, residual methanol,
   assay method and storage life with a supplier.
2. Source pressure, phase, heat release, hydrolysis temperature and residence,
   acid identity, dose and replacement, polymerisation losses, per-pass and
   overall conversion and selectivity. Check feed water compatibility.
3. Test reactive NRTL against measured hydration, oligomerisation, VLE and
   LLE data. Establish recycle purges, water losses and alcohol purity.
4. Quantify utilities per tonne, effluent loads and treatment. Review materials,
   corrosion, flammable vapours, aldehyde exposure and runaway protection.
5. Seek an independent plant benchmark. Request a BFD only after brief review.
   Calculation maturity unassessed. No balance, inventory or 3D release.
