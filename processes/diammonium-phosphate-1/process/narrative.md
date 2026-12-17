---
# Process narrative. Schema of this front matter: `cheme schema narrative`. Skill
# control-narrative. Each section gets a heading "## <id> <title>" below.
schema: cheme/narrative/v1
sections:
  - {id: NEU, title: Pre-neutralisation, blocks: [NEU], cases: [design], modes: [normal]}
  - {id: GRA, title: "Ammoniation-granulation, drying, screening and cooling", blocks: [GRA], cases: [design], modes: [normal]}
  - {id: SCR, title: Off-gas scrubbing, blocks: [SCR], cases: [design], modes: [normal]}
unresolved: []
---

# Process narrative

> PROPOSED. This narrative describes the intended operation at the concept stage. It is not
> approved for implementation; no control loops, trips or sequences are designed yet.

Values are in the design case of `process/flowsheet.yaml`; reasons in `DESIGN.md`.

## NEU Pre-neutralisation

The wet-process acid from phosphoric-acid-1 is split: about half goes to the acid scrubber
A-401, the rest straight to the pre-neutraliser R-101, an agitated tank. R-101 also receives the
scrubber liquor, which carries the other half of the acid already partly ammoniated, and liquid
ammonia through a sparger. The ammonia rate holds the slurry at an NH4/P mole ratio of about 1.45,
where the ammonium phosphate slurry is most soluble and still pumpable. The heat of neutralisation
brings the slurry to its boiling point and boils off water, so that the slurry leaves with about
20 wt% water; the vapour, with a little ammonia and the HF of the fluorosilicate that hydrolyses,
goes to the scrubbers. The acid's sulfuric acid becomes ammonium sulfate and its fluorosilicic
acid ammonium fluorosilicate, both of which stay in the slurry.

## GRA Ammoniation-granulation, drying, screening and cooling

The slurry is distributed over a rolling bed of recycled granules in the rotary
ammoniator-granulator R-201, and liquid ammonia is sparged under the bed to raise the ratio to
about 1.92 (diammonium phosphate). The heat of this second ammoniation and of the salts' solidifying
dries the granules partly, less the heat the liquid ammonia takes to vaporise;
a draught of air carries off the water vapour, the ammonia that is not absorbed and some dust.
The moist granules pass a co-current rotary dryer D-201, heated by natural gas burnt in the air
heater H-201 and diluted with air to about 320 C, and leave it with about 1 wt% water. The screens
S-201 send product-size granules to the rotary cooler E-301, the oversize to the crusher C-201 and
the fines, with as much on-size material as the loop needs, back to R-201; the recycle is about
five times the product. The cooler blows ambient air through the granules and takes them to
about 50 C before coating and storage (outside the boundary).

## SCR Off-gas scrubbing

The pre-neutraliser vapour, the granulator gas, the dryer exhaust and the cooler air (after their
cyclones, which are not drawn) meet in the acid scrubber A-401, a venturi with a packed section in
which the phosphoric acid takes up the ammonia, the dust and most of the fluoride. The gas then
passes the tail-gas scrubber A-402, fed with process water, which takes the remaining fluoride
and dust; its liquor goes to A-401 and A-401's liquor to R-101, so the plant has no liquid effluent.
The fan K-401 sends the scrubbed gas to the stack. The scrubbers run near the gas's adiabatic
saturation temperature; the process water is set by what R-101 needs to keep its slurry fluid.
