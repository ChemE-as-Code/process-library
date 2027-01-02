---
stage: design-brief/v1
issue: 1241
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: inorganic-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Sodium metal by molten salt electrolysis

[Issue #1241](https://github.com/ChemE-as-Code/process-library/issues/1241) · P3 · Unreviewed discovery brief. Qualification pending.

Select **MSSA S grade sodium metal in drums** at the factory gate.
MSSA withdrew the original sheet. The [archived sodium sheet](https://web.archive.org/web/20260219072444/https://www.metauxspeciaux.fr/wp-content/uploads/2020/08/Sodium-M%C3%A9tal.pdf#page=2)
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
The plan (p. 7) lists annual capacities of **28,000 t/yr of sodium** and
**43,000 t/yr of chlorine**.
**ASSUMED** for screening is the pairing of S grade with the documented drum
line. **OPEN** are actual throughput for each product and grade-specific operating records.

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
   The plan (p. 8) also describes sodium residue hydrolysis and absorption of
   non-condensable chlorine gases in caustic soda to produce bleach.
   Include these treatment steps. End at dispatch for both streams. Exclude onward freight and conversion
   of saleable chlorine to bleach or other derivatives.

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

L’Élémentarium (p. 1, Fabrication industrielle) reports consumption of
about **2,600 kg NaCl, 25 kg CaCl₂ and 6 kg BaCl₂ per tonne of sodium**.
The same section gives two ways to estimate current efficiency from
generic operating data. Both estimates are **derived**.

- At 50 kA, one cell produces 800 kg Na per day. The ideal charge for
  that output divided by the charge supplied gives
  0.8 × 1,166,000 Ah / (50,000 A × 24 h) ≈ **78%**.
- At 7 V, the ideal charge requires about 8,160 kWh per tonne. Assuming
  the reported 10,000 kWh/t represents cell electricity at that voltage,
  the implied efficiency is 8,160 / 10,000 ≈ **82%**.

The estimates disagree by about four percentage points. Neither establishes
site performance. The 7 V calculation uses operating voltage and does
not give a thermodynamic minimum. **OPEN** are site current efficiency,
meter boundary, assay basis, rectifier losses, metal recovery and
auxiliary loads. Reconcile these before adding drying, cooling,
filtration and chlorine finishing utilities to a plant total.

## Inventory decisions still open

- Close the salt and metal balances with delivered moisture and purity,
  measured site bath makeup and purge rates, graphite wear, sodium retained in calcium-rich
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
