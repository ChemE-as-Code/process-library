# Hazard register (concept screening) for chlorine-dioxide-1

Status: a first register for the concept design. It is not a HAZOP and rates nothing against a risk
matrix (`risk-matrix.yaml` is the template's example). The safeguards are proposals for a team to
assess, not designed or accepted. Sources: `DESIGN.md` (SRC numbers).

| Substance or step | Hazard | Proposed safeguard (not yet designed) |
|---|---|---|
| Chlorine dioxide gas (R-201, E-301, C-301, K-301) | Decomposes explosively. Screening value 76 mmHg (10.13 kPa) partial pressure; the 10 vol% in air of the same source is an atmospheric figure and is exceeded under vacuum (52 vol% behind E-301), as in other vacuum plants (D-011). Design point 8.5 kPa behind E-301. No safety margin is claimed. | Dilution by water vapour and air, held by the trips of the table below. Explosion relief on every gas space, whatever the partial pressure. |
| Sodium chlorate with organics | Strong oxidiser. Mixtures of chlorate with methanol, wood dust, pulp, paper, grease or clothing burn violently or explode, above all when a solution has dried. | Chlorate unloading and T-101 apart from the methanol system and from combustible material. Wet housekeeping, no drying of spills, no wood or organic seals and lubricants. |
| Methanol and chlorate outside the generator | A mixing error upstream (a wrong transfer or back-flow) joins oxidiser and fuel. | Separate lines and unloading points, no common pump or tank, back-flow protection at both injection points. |
| Sodium chlorate with acid | Releases chlorine dioxide and chlorine wherever the two meet outside R-201. | No acid in T-101 or in its bund; separate drains. |
| Methanol storage and dilution | Flammable, toxic. | Outside the boundary, or in a classified area. |
| Chlorine dioxide water | Toxic gas is released from the solution on warming; the equilibrium pressure over 10 g/kg at 7.6 °C is already 7.2 kPa. | Cold storage with limited inventory, vented to a scrubber (the mill's side, D-009). |
| Sulfuric acid 98.5 wt% | Corrosive; heat of dilution at the injection point. | Injection into full circulation flow only, interlocked with it. |
| Salt cake | Acidic (0.25 wt% free acid and the hydrogen sulfate), with 0.07 wt% chlorate. An acidic salt releases hydrogen sulfide in sulfide-bearing black liquor (US 4,938,943 A). | Controlled dosing and ventilation at the mill's mix tank. |
| Vacuum pump condensate (K-301) | Holds dissolved chlorine dioxide, about 1.2 g/kg at equilibrium, and a little chlorine; both are released again in an open drain (D-012). | Closed drain, vented to C-302; no mixing with acid or sulfide-bearing effluent. |
| Tail gas | Chlorine dioxide and chlorine at the vent. | Scrubber C-302; caustic polishing is open (DESIGN.md I-03). |

## Loss of dilution of the chlorine dioxide gas

Values from `scripts/balance.py` at the design flows (D-011). "Common action": stop chlorate,
methanol and acid feed, and admit oil-free purge air to R-201, upstream of E-301. The feed stop
alone is not enough: it also ends the evaporation, and with it the water vapour, while ClO2 is still
in the gas spaces. Steam is no substitute for the air, because it condenses in E-301 and C-301.

| Deviation | Effect on the ClO2 | Proposed safeguard (not yet designed) |
|---|---|---|
| Excessive cooling in E-301 (cooling water below 16.7 °C, too much of it, low gas load) | Water vapour condenses and no longer dilutes: 8.5 kPa at 30 °C, 9.25 at 25 °C, 10.13 at 16.7 °C, up to 11.45 when dry. | Tempered cooling water with a lower temperature limit. Alarm and trip on low gas temperature behind E-301, set above 16.7 °C: common action, and cooling water to E-301 shut. |
| Cold absorption water at the foot of C-301 (5 °C, normal operation) | The gas is dried while it is absorbed; without absorption 10.7 to 10.8 kPa. Poor liquid distribution or low water flow brings it nearer to that. | Open: a larger air bleed (0.23 kg per kg ClO2) keeps even dry gas at the screening value. Trip on low water flow (next row). The temperature trip behind E-301 does not see this case. |
| Loss of absorption water flow to C-301 | ClO2 is not absorbed and reaches K-301, which compresses it to about 105 kPa(a): far above both criteria. | Trip on low water flow: common action. Whether K-301 stops or runs on is open. |
| Loss of cold at E-302, water still flowing | Warmer water absorbs less; ClO2 slips to K-301. | Alarm and trip on high water temperature: common action. |
| Loss of air bleed | 11.2 kPa at 30 °C. | Trip on low air flow or low ratio of air to chlorate: common action, with purge air from an independent supply. |
| Loss of vacuum, or K-301 overloaded | At 30 °C the screening value is reached at 18.9 kPa(a) behind E-301. | Trip on high pressure there: common action. The purge itself raises the pressure; its rate and the vacuum capacity have to be checked together. |
| Loss of steam to E-201 or of circulation | Evaporation, the main dilution in R-201, stops while the reaction goes on. | Trip on low steam or low circulation flow: common action. |
| High gas temperature | Not a loss of dilution: at the same total pressure warmer gas holds more water vapour. It indicates a decomposition, or lost cooling in E-301 that overloads K-301. | Trip on high gas temperature: common action, but cooling is kept. It gives no protection against excessive cooling. |

Shutting the cooling water is right on low gas temperature only. On loss of vacuum or high gas
temperature it would add steam to a system that is already overloaded.

## Open items

1. A HAZOP once P&IDs exist, with a risk matrix accepted by the owner.
2. The decomposition limit at the design's own temperature, total pressure and gas composition
   (DESIGN.md I-07). The values used are statements in patents and guidance, not measurements read
   at their source, and they disagree.
3. Trip settings, with sensor error and response time. The 1.6 kPa between the design point and the
   screening value is not a safety margin.
4. The foot of C-301 and the size of the air bleed (DESIGN.md I-08).
