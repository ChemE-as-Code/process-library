# Hazard register (concept screening) for chlorine-dioxide-1

Status: a first register for the concept design. It is not a HAZOP and rates nothing against a risk
matrix (`risk-matrix.yaml` is the template's example). The safeguards are proposals for a team to
assess, not designed or accepted. Sources: `DESIGN.md` (SRC numbers).

| Substance or step | Hazard | Proposed safeguard (not yet designed) |
|---|---|---|
| Chlorine dioxide gas (R-201, E-301, C-301) | Decomposes explosively above about 76 mmHg (10.1 kPa) partial pressure (SRC-6). Highest value here: 8.5 kPa behind E-301 (D-006). | Vacuum and air bleed. Trips of chlorate, methanol and acid feed on loss of vacuum, high gas temperature, loss of air bleed or loss of chilled water. Explosion relief on every gas space. |
| Loss of steam to E-201 | Water vapour, the main diluent in R-201, is lost while the reaction goes on. | Feed trip on low steam or low circulation flow; air purge on trip. |
| Sodium chlorate with organics | Strong oxidiser. Mixtures of chlorate with methanol, wood dust, pulp, paper, grease or clothing burn violently or explode, above all when a solution has dried. | Chlorate unloading and T-101 apart from the methanol system and from combustible material. Wet housekeeping, no drying of spills, no wood or organic seals and lubricants. |
| Methanol and chlorate outside the generator | A mixing error upstream (a wrong transfer or back-flow) joins oxidiser and fuel. | Separate lines and unloading points, no common pump or tank, back-flow protection at both injection points. |
| Sodium chlorate with acid | Releases chlorine dioxide and chlorine wherever the two meet outside R-201. | No acid in T-101 or in its bund; separate drains. |
| Methanol storage and dilution | Flammable, toxic. | Outside the boundary, or in a classified area. |
| Chlorine dioxide water | Toxic gas is released from the solution on warming; the equilibrium pressure over 10 g/kg at 7.6 °C is already 7.2 kPa. | Cold storage with limited inventory, vented to a scrubber (the mill's side, D-009). |
| Sulfuric acid 98.5 wt% | Corrosive; heat of dilution at the injection point. | Injection into full circulation flow only, interlocked with it. |
| Salt cake | Acidic (0.25 wt% free acid and the hydrogen sulfate), with 0.07 wt% chlorate. An acidic salt releases hydrogen sulfide in sulfide-bearing black liquor (US 4,938,943 A). | Controlled dosing and ventilation at the mill's mix tank. |
| Tail gas | Chlorine dioxide and chlorine at the vent. | Scrubber C-302; caustic polishing is open (DESIGN.md I-03). |

## Open items

1. A HAZOP once P&IDs exist, with a risk matrix accepted by the owner.
2. The decomposition limit at the design's own temperature and gas composition. The two values used
   are statements in patents, not measurements read at their source.
3. Trip settings for the 16 % margin between 8.5 and 10.1 kPa.
