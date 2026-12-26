# Technical sodium tripolyphosphate · issue 1456

## Scope and evidence

This is one continuous GLO concept, unreviewed. All operating values, splits,
rates, heats and targets below and in the balance are **ASSUMED** unless
attributed. Precision in the files supports arithmetic checks only.

* [US 3,438,725 A](https://patents.google.com/patent/US3438725A/en),
  opening description, read for the two-stage sequence and approximate 420 °C
  phase transition. The patent itself targets a low Form I fraction in a
  single tower. It provides no validation of this kiln's Form I target.
  [PubChem CID 24455](https://pubchem.ncbi.nlm.nih.gov/compound/24455)
  identifies the anhydrous salt. Only identity and process facts used.
* European Commission, LVIC-S BREF, August 2007, chapter 6, tables 6.6 and
  6.8 and §6.2.3.7, consulted indirectly through the library's
  [open inventory](../../lci/open/inorganics-gases-fertilisers.yaml),
  entry `sodium-tripolyphosphate-phosphoric-acid-caustic-soda`. The PDF was
  unavailable for independent verification. Page numbers unverified.
* [Ullmann, Phosphoric Acid and Phosphates](https://doi.org/10.1002/14356007.a19_465.pub4),
  pub4, 55 pp., §§3.1–3.2, discovery pointer from the issue only. No
  chapter access or reproduction. Route alternatives below are engineering
  judgments on the issue scope.

Coverage and the supplied overlap notes place merchant acid (#612) and
chlor-alkali upstream. No merchant orthophosphate leaves this line, so
neutralisation stays internal. Hydrazine make-up requires disodium phosphate,
a different product. Selling individual hydrates would require selective
crystallisation, centrifugation and drying. Diphosphates, cyclic salts,
glass quenched from a melt, the elemental P route, potassium and ammonium
variants, fertilisers and detergent formulation are outside this entry.
No live umbrella review or child issue creation.

## Route choice and basis

Separate atomisation and kiln residence allow independent powder and phase
control at the cost of a second hot unit and solids transfer. A single tower
couples evaporation and reaction to droplet flight time. Direct rotary
processing avoids a tower but must handle sticky wet feed. Co-current gas
puts peak heat at the wet end, counter-current firing exposes dry product
to the hottest gas and needs tighter discharge temperature control.
Soda ash (#177) would release 2.5 mol carbonate CO2 per mol ideal STPP.
Caustic avoids this emission. All modelled CO2 comes from fuel.

At 8000 h/a, 10 kmol/h nominal formula batches give 29.47 kt/a technical
powder. Feeds at 298 K are purified 75 wt% aqueous H3PO4 and 50 wt%
aqueous NaOH. Require negligible fluoride, metals and sulfate pending
supplier limits. All steps use 101.325 kPa absolute with pressure drops
neglected. R101 neutralises fully to one mole NaH2PO4 and two Na2HPO4
per batch (Na:P = 5:3). The 363 K feed to D101 contains 51 wt% salts.
Spray drying removes all free water. At 723 K K101 converts all disodium
salt to diphosphate, then 97% of pairs react with monosodium salt.
No catalyst, bypass or chemical recycle. The only phosphorus loss is dust.

C101 receives kiln solids and recovered fines. M101 delivers 323 K powder,
96.86 wt% STPP, 2.17% Na4P2O7 and 0.98% NaH2PO4 (rounded).
Target over 50% Form I in the STPP fraction based on hot discharge above
the transition. Cooling kinetics and residence time need pilot diffraction
and hydration tests. No hexahydrate finishing (would add six waters per
STPP). Particle size and storage moisture limits remain open.

## Heat and inventory checks

Per kg of sold powder compared with the cited Tier 0 estimate:

| Input | This balance | Open estimate |
|---|---:|---:|
| H3PO4, kg pure | 0.798 | 0.80704 |
| NaOH, kg pure | 0.543 | 0.5475 |
| Gas heat, kWh LHV | 1.640 | 1.8194 |
| Power, kWh | 0.135 | 0.135 |

Residual salts retain water equivalents and the dry filter loses little
phosphate. P2O5 demand is 0.578 kg/kg blend or 0.597 kg/kg contained
STPP, above the pure stoichiometric 0.579. On the sold basis both
P2O5 and NaOH fall below the inventory's dry-product ranges (0.581–0.588
and 0.545–0.550 kg/kg respectively). The assumed residual salts increase
sold mass at fixed feed, and only 0.18 kg/h escapes the filter. Confirm
the reference assay and actual losses before using those ranges as limits. The solution exchanges count
whole kilograms. Chlor-alkali-1 supplies 50% caustic. Phosphoric-acid-1
supplies only a background proxy (74.56% H3PO4 merchant acid rounded to
75%, one for one). Its impurities are excluded from the foreground.
Purification loss and energy are missing, biasing impacts low.

The fired budget uses 2.7 MJ/kg free and reaction water for warming,
evaporation and superheat, 50 MJ/kmol water liberated for condensation
chemistry and 1 kJ/kg/K for solids heated from 298 to 423 then 723 K.
The resulting 14.14 GJ/h load takes 65% of methane LHV (50 MJ/kg),
with 25% assigned to flue losses and 10% to shell losses. X101 divides
gas by useful loads. Gas temperatures are indicative, without a separate
enthalpy solution. Neutralisation heat covers liquor warming with excess
rejected, no external steam or heat recovery. This omits the open estimate's
0.7 MJ/kg neutralisation allowance. Air cooling rejects roughly 1.47 GJ/h.
Power uses the same BREF midpoint (90–180 kWh/t) lumped at M101 for all
fans, atomiser, pumps and drives. Individual duties remain unknown.

Dryer exhaust VD is ASSUMED dust-free. S101 returns 35.82 of 36 kg/h
of STPP entrained in kiln exhaust VK, leaving 0.18 kg/h stack dust
(lime kiln filter size proxy only).

Burner NOx uses US EPA AP-42 §1.4, Table 1.4-1, via
[utility-steam-ng-boiler](../utility-steam-ng-boiler/DESIGN.md) SRC-5 and SRC-7.
The uncontrolled small gas boiler factor is an ASSUMED proxy for direct firing.
At 1,020 Btu/scf, 100 lb NOx as NO2 per million scf gives
45,359 g / (1,020 × 1.05506 GJ) ≈ 42.15 g/GJ HHV. Methane at
55.49 MJ/kg HHV gives about 1.02 kg/h as NO2, split by heat load.
The balance represents all NOx as NO2 and deducts its nitrogen and oxygen
from combustion air.

Zero fluoride and scrubber water by feed and dry recovery
assumptions. Confirm emissions by stack tests. Check corrosion of wetted
alloys, refractory compatibility, caustic splash protection, neutralisation
heat removal, gas flame safeguards, hot dust containment and mill isolation
before sizing. No safety sign-off.

ADR 0027 specified balance covers electrolytes and solids. The thermo
placeholder makes no equilibrium predictions. Future work needs phosphate
electrolyte activity and solubility data, measured dehydration enthalpies
and phase kinetics. Next deliverable is a reviewed heat and phase balance
with a supplier acid specification. Layout and 3D remain deferred.
