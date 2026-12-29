# Calcium carbide for acetylene from lime and coke

**Unreviewed discovery brief · P3** for [#887](https://github.com/ChemE-as-Code/process-library/issues/887)
and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Calculation maturity and review status are not assessed.

## Product and route screen

Select dry commercial lumps for acetylene generators. IIGAS lists a minimum
average gas yield of 300 L/kg for the 25–50 mm fraction [B]. This gives a
saleable outlet close to the furnace data in [A], which pair 300–320 L/kg
with roughly 80 wt% CaC₂. Use that approximate assay directly. Equivalence
of gas test conditions and yield of the screened fraction remain open.
This carbide has both an operating reference and a library inventory to test.

| Configuration | Evidence of scale | Decision |
| --- | --- | --- |
| Round, three electrodes, Louisville | [A], introduction and Louisville description, reports a working 50 MW furnace. Table 2 models typical operation at 45 MW and 15 t/h. | Select for its operating history and linked charge, grade and power data. |
| Rectangular, six electrodes, closed with dry gas cleaning, Qinghai | [A], introduction and Table 2, gives 90 MW and 30 t/h per unit at design conditions. Construction was underway. No demonstrated rate found for this design in the sources reviewed. | Keep as a scale-up option. |
| Open arc furnace | [C] describes combustion above the bed. No configuration-specific throughput found there. | Would require a flue-gas balance including air. |

## Overlap

Checked the process listings in `coverage.yaml` and `processes/` against
`lci/open/` [D]. No dedicated calcium carbide process folder or coverage
entry was found in the first two.

| Existing work | Interface |
| --- | --- |
| `lime-1`, `coke-oven-1` | Potential upstream suppliers. Check lime assay, coke drying and fixed carbon before linking. |
| `acetylene-1` | Uses natural gas partial oxidation. Hydrolysis of carbide would be a separate downstream route. |
| `silicon-carbide-1`, [boron carbide](746-boron-carbide.md) | Separate SiC and B₄C furnace routes. |
| [Cemented carbides](1609-cemented-carbides.md), [tungsten concentrate](800-tungsten-concentrate.md) | Both leave tungsten carburisation to #887. **WC powder production remains open** under that issue. |
| `calcium-carbide-electric-arc-furnace` | Existing global Tier 0 estimate in [D]. Retain unchanged pending reconciliation below. |

## Battery limits and block outline

Start with purchased dry quicklime, dry metallurgical coke, electrode paste
and electricity. Exclude kilns, coke ovens, packaging and acetylene generation.
Proposed arrangement based on [A, C], with gas recovery **ASSUMED** for the
reference balance. The Louisville cover alone does not establish gas disposition.

- Meter and mix solids → feed the electric furnace → tap continuously →
  cool and solidify → break, crush and screen dry → dispatch sized carbide.
- Collect furnace gas → remove entrained solids → send CO-rich gas to the
  fuel header at the boundary. Give no fuel credit. Flaring would change emissions.
- Collect tap and crusher dust separately from furnace dust. Measure fines,
  rejects and dust at exit before deciding on recycle. No recycle credit.

## Screening balance per tonne dispatched

All masses below are calculated in kg unless marked otherwise. Use **ASSUMED**
rounded atomic masses Ca 40, C 12 and O 16 kg/kmol. Treat the furnace tonne
as a dispatched tonne (**ASSUMED** no sizing loss). For a transparent limiting
case, assign the non-carbide part of the product to 102 kg CaO and all 98 kg
of inerts (**ASSUMED**), consistent with [C] stating that charge impurities
remain in the product. Treat non-CaO lime and non-fixed coke mass as
Ca- and C-free inerts and paste as pure carbon (**ASSUMED**).

- [A], Table 2, gives 1,450 kg combined charge. **ASSUMED** split using
  the Tier 0 lime mass as an anchor gives 950 kg lime and 500 kg coke.
  At 96% CaO and 88% dry fixed C [A, text before Table 2], these supply
  912 kg CaO, 440 kg C and 98 kg inerts. Add 17 kg paste separately
  (**ASSUMED** lower end of [C]'s 17–20 kg/t range).
- CaO + 3 C → CaC₂ + CO [C]. At 80% assay, 1,000 × 0.80 / 64 = 12.5 kmol
  carbide consumes 700 kg CaO and 450 kg C, producing 800 kg CaC₂ and
  350 kg CO.
- Unassigned material is 912 − 700 − 102 = 110 kg CaO equivalent
  and 440 + 17 − 450 = 7 kg C. **Residual before
  assignment is 117 kg/t**. This is a bookkeeping stream, not a measured dust rate.

| Check | Input | Product + gas + unassigned | Difference |
| --- | ---: | ---: | ---: |
| Ca | 912 × 40/56 = 651.43 | 500 + 102 × 40/56 + 0 + 110 × 40/56 = 651.43 | 0 |
| C | 440 + 17 = 457 | 300 + 150 + 7 = 457 | 0 |
| Total | 950 + 500 + 17 = 1,467 | 1,000 + 350 + 117 = 1,467 | 0 |

[A] groups gas and dust at 450 kg/t. Our combined remainder is 467 kg/t
because we add paste outside the reported charge. Confirm electrode accounting
and measure gas composition and solids before assigning the discrepancy.

## Comparison with Tier 0

Tier 0 values are scaled to one tonne from [D]'s per-kg inputs.
EPA [C] reports approximate lime and coke inputs alongside the paste range.
Together they total 1,674 kg/t, 224 kg/t above [A]'s 1,450 kg/t charge.
EPA coke use is about 37% above the 500 kg/t used here. The reason for
the difference remains open. The 950/500 kg split lacks independent support
and leaves only a 7 kg/t carbon surplus even with paste included.

Electricity covers the furnace
only here. Auxiliary loads and grid losses remain open.

| Input | This screen | Tier 0 | EPA [C] | Reason for difference |
| --- | ---: | ---: | ---: | --- |
| Lime, kg | 950 | 950 | 991 | Matched by construction. The estimate targets 94% CaO and substitutes 93.6% quicklime from `lime-1`. At 96% the screen supplies 19 kg more CaO than the target. |
| Coke, kg | 500 | 550 | 683 | Holding lime fixed leaves 50 kg less coke in [A]'s total charge. Tier 0 specifies dry coke with 10% ash but uses an as-fired proxy. Ash alone cannot establish fixed C. |
| Paste, kg | 17 | 20 | 17–20 | Opposite ends of [C]'s range. Actual electrode consumption is unresolved. |
| Electricity, kWh | 3,000 | 3,150 | — | [A], Table 2, typical furnace duty is 150 below the estimate's midpoint of 3,000–3,300. |

## Evidence still needed

**Tier 1.** Obtain a consistent plant inventory per tonne sold including
screen yield, assays, electrode losses, auxiliary power, cooling water, dust
disposal, gas destination and direct emissions. Resolve the residual and
choose geography, electricity supply and treatment of exported fuel.

**Tier 2.** Close species and heat balances across the furnace, gas cleaning
and finishing steps. Quantify impurity reactions, heat rejection, air ingress,
fines recycle and size distribution. Validate against independent operating
rates, power, gas analyses and product tests.

## Source register

External sources are cited for individual facts only. No rights to republish
their wording, illustrations or tables are assumed. No encyclopedia or licensed
database values were extracted.

- **[A]** [McCaffrey et al., furnace scale-up](https://pyro.co.za/InfaconXIV/158-McCaffrey.pdf).
  Introduction and Louisville operating description for deployment, feed,
  tapping and assay. The text calls the balance table Table 2. On printed
  p. 161 it is captioned “Table 9: Mass and Energy Balances”. See that table
  and the preceding discussion for calculated furnace cases, power and feed quality.
- **[B]** [IIGAS, calcium carbide](https://iigas.com/products/calcium-carbide/).
  Gas yield by size for acetylene service. Supplier summary only, no standard consulted.
- **[C]** [US EPA, AP-42 fourth edition, §8.4.1](https://www.epa.gov/system/files/documents/2024-04/ap42_4thed_orig.pdf#page=669).
  General reaction, lime and coke consumption, impurity retention,
  electrode range and open versus closed gas handling.
- **[D]** Repository data under CC BY 4.0. See the named coverage records and
  process folders above, `lci/open/coverage/candidates.yaml` under calcium carbide
  and `lci/open/inorganics-gases-fertilisers.yaml` under the Tier 0 ID, inputs
  and source notes. Comparison only, no independent verification of its underlying references.
