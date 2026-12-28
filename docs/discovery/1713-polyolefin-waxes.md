# Polyolefin waxes

[Issue #1713](https://github.com/ChemE-as-Code/process-library/issues/1713) under
#306 and #174. Proposed scope for review. No process identifier or approval is implied.

## Reference grade and gate

Choose **nonpolar, branched polyethylene homopolymer wax in solid pastilles** made
continuously by high-pressure radical polymerisation in a tube. A wax-specific
patent supports this combination of reactor and chain-length control [1]. It lets
us compare the monomer loop directly with the library's LDPE line while avoiding
uncertainty about the composition of incoming scrap.

Use 1 t of saleable pastilles at the plant gate, steady state, generic global site
(ASSUMED). Annual capacity, operating hours and local utility supply are OPEN.
Specify wax by low molar mass and melt viscosity at a stated test temperature,
with limits on softening point, penetration hardness, residual volatiles and
pastille size. Methods and numerical acceptance bands are OPEN pending a public
grade sheet. Shape alone cannot distinguish wax from moulding resin.

Proposed boundary (ASSUMED, based on [1–3]):

1. Receive polymer-grade gaseous ethylene, liquid propanal as candidate chain-transfer
   agent and radical initiator solution. Purity, inerts, solvent and supply conditions
   are OPEN. Exclude upstream production and downstream packaging and use.
2. Compress fresh and recovered ethylene, meter regulator and initiator, and remove
   reaction heat from the tubular reactor. Separate the melt in successive high-
   and low-pressure flashes. Cool and demist both gas streams, returning each to
   the appropriate compressor stage. Route a controlled purge and degassing vents
   to site gas treatment. Quantify entrained wax and regulator partition before
   deciding which condensates can return.
3. Degas the melt, form drops on a cooled belt and screen the solid pastilles.
   Remelt clean fines internally and send contaminated rejects to waste treatment.
   Granulation or milling with classification for micronised powder changes the
   finishing duty and dust collection.

Allow for compressor and belt power, cooling water, melt tracing, inert gas and
possible steam recovery from hot recycle. Check decomposition relief, flammable
vents, wax plugging and combustible fines before equipment selection. Materials,
treatment efficiencies, wastewater and all utility rates remain OPEN.

## Variants and overlap

Route distinctions follow the discovery map [2]. Keep these as comparisons:

- A stirred autoclave changes mixing and heat removal. Vinyl acetate or acrylic
  acid copolymer grades require a second monomer balance and measured incorporation.
- Low-pressure Ziegler or metallocene PE or PP wax uses ethylene or propene
  in solution or bulk. Add catalyst handling, residue removal where needed and
  solvent recovery for solution operation.
- Hot-tube scission starts with PE or PP resin from `polyethylene-1` or
  `polypropylene-1` and separates lighter products and gas from wax. Keep clean
  resin degradation as a wax variant. Waste sorting and mixed-plastic cracking
  belong with #1145, #339 and #647 (`plastic-pyrolysis-1`).
- Keep polar derivatives as optional branches before shaping because they share
  the base melt and finishing gate. Air oxidation of melt or dispersion adds
  oxygen uptake, off-gas treatment and potentially drying. Maleic anhydride
  grafting adds a graft balance and residual reagent removal. Both need separate
  functionalisation specifications and are excluded from the check below.

The local `coverage.yaml` polyethylene and polypropylene families and
`chemicals/chemicals.yaml` slugs `polyethylene` and `polypropylene` cover resin
neighbours. Neither names a dedicated polyolefin wax grade. The process folders
include slurry HDPE, gas-phase `lldpe-1` and bulk-loop PP. Closest is
`ldpe-1` (#1513) [3], from ethylene through compression, tubular reaction and
two gas returns to extruded underwater-cut pellets and exported steam. It removes
wax from recycle. Here chain transfer targets wax as the main melt product and
the belt replaces extrusion and pelletising. Recheck separator carryover and
heat recovery before reusing that design.

No dedicated sibling appeared in `docs/discovery/` or `processes/`. In the issue
map supplied with #1713, #1267 is the wax family, #884 concerns candles and
#993 concerns fibres. No child proposed.

### Existing screening benchmark

Both local records use `polyethylene-wax`:

- `lci/open/polymers.yaml` assumes direct solution or high-pressure production,
  1.02 kg ethylene per kg wax (2% allowance on product), and an HDPE energy
  proxy split equally by energy between steam heat (1.26 MJ/kg) and electricity
  (0.35 kWh/kg). It excludes degradation, oxidation, additives and infrastructure.
  Finishing could be underestimated.
- `lci/open/coverage/candidates.yaml`, rank 761, points to that activity.
  Its ASSUMED 2022 volume of 0.8 Mt/a and intensity of 2.2 kg CO₂e/kg serve
  prioritisation only. The separate `paraffin-wax` candidate is outside scope.

## Ethylene loop — calculated

ASSUMED illustrative case independent of the screening proxy. Take pure ethylene,
25% conversion per pass, complete selectivity to recovered repeat units and a
1% purge of separated monomer. Ignore chain ends, additives, gas retained in
wax and net fines loss. On the addition basis n C₂H₄ → (C₂H₄)ₙ, all flows
below are kg per tonne of finished wax.

| Stream | Calculation | kg/t |
|---|---|---:|
| Reactor ethylene inlet | 1000 / 0.25 | 4000 |
| Unreacted ethylene | 4000 − 1000 | 3000 |
| Purge to treatment | 3000 × 0.01 | 30 |
| Combined recycle | 3000 − 30 | 2970 |
| Fresh ethylene | 4000 − 2970 | 1030 |

External closure is 1030 = 1000 + 30, also closing carbon since both streams
have the same empirical composition. Overall conversion is 1000 / 1030 ≈ 97.1%.
The 10 kg/t excess over screening comes from the chosen loss assumption.
This check cannot predict grade or total plant consumption.

## Evidence and next decision

1. [DE2034534A1](https://patents.google.com/patent/DE2034534A1/en),
   A1 publication, abstract and description paragraph beginning the invention
   definition (unpaginated HTML, German text and English translation consulted).
   Public patent disclosure, qualitative route evidence only. No operating recipe reused.
2. [Ullmann’s Encyclopedia of Industrial Chemistry, Waxes](https://doi.org/10.1002/14356007.a28_103.pub2),
   pub2, 63 pp. Section 6.1.1 pp. 46–49 (high pressure), 6.1.2 p. 50
   (copolymers), 6.1.3 pp. 50–52 (catalytic), 6.1.4 pp. 52–54 (scission),
   6.1.5 pp. 54–55 (polar), 6.2–6.3 pp. 55–57 (uses and industry).
   Issue author reports reading production sections. Only issue notes reviewed
   here. Licensed chapter, citation and scope pointers only.
3. Repository records read directly, especially `processes/ldpe-1/DESIGN.md`
   (2026-12-24, D-006) and both screening records above, CC BY 4.0.
   The latter's energy analogue traces to JRC POL BREF (August 2007),
   Table 3.11 via the activity record only. Original table not independently read.

Next deliverable after grade review is a **block flow diagram** with separate
gas returns and a regulator balance. Obtain wax-specific data for chain transfer,
branching, side products and molar-mass distribution. Track propanal (C₃H₆O)
as free, reacted and purged material with explicit chain ends. Test an ethylene
equation of state against high-pressure data and validate gas solubility in wax
before assigning flash splits. Reactor phase behaviour, pressure, temperature,
residence time, initiator and regulator doses, and compression energy remain
**OPEN**. No wax plant balance is established by these references.
