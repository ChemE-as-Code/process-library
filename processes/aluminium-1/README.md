# Primary aluminium by Hall-Heroult electrolysis

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage (Tier 2) design of a primary aluminium smelter: one potline of point-feed prebake
(PFPB) Hall-Heroult cells, a fume treatment centre with dry alumina scrubbing, and a casthouse
casting unalloyed ingot. The material balance is solved by cheme-as-code (core 1.13.0), the cells
by its electrochemical cell model; the LCI is generated from the flowsheet. Issue #658 upgraded the
earlier Tier 1 manifest-only entry in place (DESIGN.md D-011).

## The process

Alumina from alumina-1 is dissolved in a cryolite bath at about 960 C and reduced at the metal pad;
its oxygen burns the prebaked carbon anodes: 2 Al2O3 + 3 C -> 4 Al + 3 CO2. 160 cells in series
at 350 kA and 4.30 V with a current efficiency of 0.95 (US DOE 2007) make 17.85 t/h of metal at
13.49 kWh/kg DC, inside the NFM BREF's 13.2-15.0 kWh/kg for electrolysis. The lost current (the
back reaction of dissolved metal with CO2) and the CF4 and C2F6 of anode effects (IPCC 2006 Tier 2
slope method) are side reactions of the cell.

Under the hoods the rest of the anode carbon burns with air and CO2, the CO burns out, the anode
sulfur leaves as SO2, the alumina's water hydrolyses the bath to HF and its soda takes aluminium
fluoride into cryolite. The hoods capture 98 % of the pot gas; dry scrubbers take the HF onto the
fresh alumina, and bag filters send the fluorinated alumina with the bath fume back to the cells,
a fluoride loop that core converges. The tapped metal is held in gas-fired furnaces, skimmed of its
dross and cast to ingot.

Per t of tapped metal: 1935 kg alumina, 430 kg net anode, 21.5 kg AlF3, 14.08 MWh AC electricity,
250 kWh of furnace heat; 1544 kg CO2, 17.3 kg SO2, 0.054 kg CF4, 0.0065 kg C2F6, 0.67 kg fluoride
and 1.07 kg dust to air; 54 kg of bath withdrawn; 20 kg of dross. One kg of ingot takes 1.0155 kg
of tapped metal.

## Files

- `process/flowsheet.yaml`, `materials.yaml`, `reactions.yaml`: the flowsheet (BFD and PFD built
  from it), two design specifications and one recycle tear.
- `process/cells.yaml`: the Hall-Heroult cells (`cheme process cell`).
- `process/design-basis.yaml`, `equipment/equipment-list.yaml`: what the plant must do, the
  concept equipment.
- `lca/lca.yaml`, `lca/mappings.yaml`: the LCI's goal and scope and its links;
  `lca/dataset.yaml` is generated.
- `DESIGN.md`: every decision with its sources, the hazards and the core limits.

## What is weak

- **Electricity dominates every impact, and its supply is not modelled.** The dataset links
  high-voltage grid power of the (undecided) site country; a smelter's own or contracted supply
  must be linked before a result is used.
- **The anodes and the aluminium fluoride are gaps**: no anode plant or AlF3 entry exists in the
  library. The anode plant's baking fuel and emissions are therefore missing from the inventory.
- **The PFCs are a calculation** (IPCC 2006, high-voltage anode effects only). Core's climate
  method characterises them since core#428 (GWP100 7380 for CF4, 12 400 for C2F6): they add
  0.48 kg CO2-eq per kg to the anode CO2's 1.57, a climate total of 2.05 kg CO2-eq per kg.
- The cell voltage, the hood capture, the rectifier efficiency, the auxiliaries and the casthouse
  figures are ASSUMED inside the sources' ranges. The cell's heat is booked to the pot room as one
  sum; there is no thermal model of the cell.
- The bath is written as neutral compounds and the metal as pure aluminium; impurities, the anode
  ash and nitrogen and the CO that escapes are not modelled. The spent lining's carbon and
  refractory cuts and the lining materials are cut-offs.

## Linking

Its product has the registry slug `aluminium`. The alumina links to `alumina-1`. No library plant
consumes primary aluminium as a material (asu-1's equipment aluminium stays a shared background
entry, DESIGN.md D-010).
