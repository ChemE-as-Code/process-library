# Sodium metal by molten salt electrolysis

[Issue #1241](https://github.com/ChemE-as-Code/process-library/issues/1241) · P3 · Unreviewed discovery brief. Qualification pending.

Select **MSSA S grade sodium metal in drums** at the factory gate.
The [producer's sodium sheet](https://www.metauxspeciaux.fr/wp-content/uploads/2020/08/Sodium-M%C3%A9tal.pdf#page=2)
(p. 2, S grade column) lists 99.80% Na and calcium below 550 ppm.
Use **1,000 kg of elemental Na contained in released metal**. At the listed
mass fraction this means 1,000 / 0.998 = 1,002.0 kg net metal, excluding drums.
Use the lot assay when available. Adding potassium to manufacture NaK or
making other alloys requires a separate downstream balance.

## Deployment and gate-to-gate scope

The [Savoie MSSA risk prevention plan](https://www.pombliere-saint-marcel.fr/wp-content/uploads/2022/05/1.-Note-pre%CC%81sentation.pdf#page=7)
(approved 6 February 2014, presentation note, pp. 7–8, Table 1 and sodium
and chlorine activities) documents industrial operation at Saint-Marcel.
It connects salt electrolysis to both product lines across two works.
**ASSUMED** for screening is the pairing of S grade with the documented drum
line. **OPEN** are current throughput and grade-specific operating records.

1. Receive refined salt, dry it with propane, treat dryer exhaust and store
   the dry feed. Link salt refining to #1157 upstream. If starting from crude
   brine instead, include impurity precipitation, filtration, evaporation,
   crystallisation and dewatering and remove the purchased refined salt input.
2. Feed NaCl to a molten NaCl–CaCl₂–BaCl₂ bath near 600 °C. In the Downs
   configuration, a steel mesh separates the steel cathode and graphite
   anode regions. Collect liquid sodium and gaseous chlorine separately.
   Include rectification and cell heat removal. Track recombination of
   sodium and chlorine within the current efficiency balance.
3. Cool the metal to precipitate calcium, filter, check assay and fill drums.
   The generic filtration temperature near 100 °C and cell construction come
   from [L’Élémentarium, Sodium 2023](https://lelementarium.fr/wp-content/uploads/2025/01/Sodium-2023.pdf#page=1)
   (Fabrication industrielle, cell description and paragraph following the
   operating data). These are design leads pending site confirmation.
4. Include chlorine water washing, sulfuric acid drying, compression,
   intersite pipeline transfer, liquefaction, purification and loading.
   End at dispatch for both streams. Exclude onward freight and conversion
   of chlorine to bleach or other derivatives.

## Ideal balance and operating evidence

For **2 NaCl → 2 Na + Cl₂**, each Na⁺ accepts one electron and two
chloride ions release two electrons per Cl₂. Using rounded
CIAAW atomic weights for [sodium](https://ciaaw.org/sodium.htm) and [chlorine](https://ciaaw.org/abridged-atomic-weights.htm)
(Na 22.98977 and Cl 35.45) and the
[NIST Faraday constant](https://physics.nist.gov/cgi-bin/cuu/Value?f)
(96,485.33 C/mol), the lossless reference gives:

- Sodium amount = 1,000 / 22.98977 = 43.498 kmol.
- Pure NaCl required = 1,000 × (22.98977 + 35.45) / 22.98977 = **2,542 kg**.
- Chlorine formed = 1,000 × 35.45 / 22.98977 = **1,542 kg Cl₂**.
- Charge = (1,000,000 / 22.98977) × 96,485.33 = **4.197 × 10⁹ C**
  or **1.166 million Ah** at unity current efficiency.

L’Élémentarium (same section, cell operating characteristics) reports
**10,000 kWh per tonne of sodium** for industrial electrolysis at 7 V and
50 kA. For comparison, applying 7 V to the ideal charge gives about
8,160 kWh. This comparison uses operating voltage and cannot establish
a thermodynamic minimum or a site efficiency. **OPEN** are the meter
boundary, assay basis, rectifier losses, current efficiency, metal recovery
and auxiliary loads. Reconcile these before adding drying, cooling,
filtration and chlorine finishing utilities to a plant total.

## Inventory decisions still open

- Close the salt and metal balances with delivered moisture and purity,
  bath makeup and purge, graphite wear, sodium retained in calcium-rich
  filter cake, recycle and residue treatment. Measure dryer fuel, dust,
  scrubber water and discharge, cooling duty and packaging per shipment.
- Reconcile gross chlorine with internal use, vent treatment, losses and
  merchant output. Obtain acid consumption, spent acid destination,
  wastewater, compression power and refrigeration demand.
- **OPEN LCI decision** (#1487). Assign dedicated finishing burdens to each
  product first. Retain both outputs for joint electrolysis until allocation
  or system expansion is justified. For substitution, verify equivalent
  delivered chlorine quality and displaced supply against `chlor-alkali-1`.
  Never combine an avoided production credit with allocation of the same
  coproduct or credit the theoretical gas yield as dispatched liquid.
