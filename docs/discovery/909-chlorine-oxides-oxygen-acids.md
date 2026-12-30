# Chlorine oxides and oxygen acids — sodium chlorite solution

[Candidate #909](https://github.com/ChemE-as-Code/process-library/issues/909) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**P3 · unreviewed · calculation maturity not assessed**. Discovery priority and integrated deployment remain OPEN.

## Which product is missing?

The issue spans hypochlorous acid, bleaching powder and calcium and sodium hypochlorites,
chlorine dioxide, chlorous acid salts, chloric acid and chlorates. The library already
covers bleach liquor in `sodium-hypochlorite-1` (design brief only), dry chlorate in
`sodium-chlorate-1` and aqueous chlorine dioxide in `chlorine-dioxide-1`.

Select bulk aqueous sodium chlorite at **25 wt% NaClO₂** at the product tank.
[OxyChem sales specification, heading and composition](https://www.oxy.com/siteassets/documents/chemicals/products/other-essentials/sodium-chlorite-solution-31_25.pdf)
identifies the active strength separately from the trade designation. This adds a
transportable precursor for water-treatment sites that generate chlorine dioxide locally
([EPA supply profile, Product Description and Manufacturing Process](https://www.epa.gov/system/files/documents/2023-03/Sodium%20Chlorite%20Supply%20Chain%20Profile.pdf)).
Matching active strength alone does not establish compliance with the sales specification.

## Route evidence and boundary

EPA's Manufacturing Process and Figure 1 describe commercial practice for the common
finishing step in both cases below. Gaseous ClO₂ is absorbed in aqueous NaOH with
H₂O₂ as reductant. Absorber capacity, yield and pairing with either generator are OPEN.

- **Peroxide generator.** A paper mill operated a vacuum generator with sodium chlorate,
  sulfuric acid and hydrogen peroxide as reductant
  ([US20200039822A1, SVP paper mill example](https://patents.google.com/patent/US20200039822A1/en)).
  Mill-scale operation is documented. Verified output rate is OPEN.
- **Methanol generator.** [US4473540A, example](https://patents.google.com/patent/US4473540A/en)
  reports operation of a generator rated at 14 tons/day of ClO₂ using methanol to reduce
  acidified chlorate. This is generator capacity only. Carryover of methanol and its
  oxidation products into chlorite liquor would need qualification.

Select peroxide for both reductions to avoid introducing an organic reductant and
to share a feed. Keep generation, gas conditioning, reactive absorption and final
dilution inside the fence. No gaseous ClO₂ shipment or storage is assumed given the
decomposition hazard below. The internal gas transfer replaces the water absorption
and dilute solution outlet of the methanol case in `chlorine-dioxide-1`. Do not add
that process's inventory or feed its finished solution to this balance.

Upstream manufacture stops outside the fence. The respective library DESIGN.md files
identify crystallised and dried NaClO₃ from `sodium-chlorate-1`, aqueous peroxide
from `hydrogen-peroxide-1` (product storage basis) and membrane-cell caustic from
`chlor-alkali-1`. Also import sulfuric acid and water. Keep sulfate salt and any
spent acidic mother liquor separate from product. Route oxygen-rich tail gas with
possible ClO₂ and mist to treatment. Condensate bleed, scrubber purge and wash water
require effluent treatment. Their compositions, rates and residual oxidant loads are OPEN.

## Calculated ideal balance

Basis ASSUMED for screening is one tonne of contained NaClO₂. Both reaction yields
and gas capture are ASSUMED 100%. Assume neutral sulfate equivalent, no acid excess,
no side reactions, losses or purge, and only water accompanying product. Actual
acid salt speciation and free alkali in product are OPEN. These equations are
calculated from the generator and absorber chemistry above.

- Generator — 2 NaClO₃ + H₂SO₄ + H₂O₂ → 2 ClO₂ + Na₂SO₄ + O₂ + 2 H₂O
- Absorber — 2 ClO₂ + 2 NaOH + H₂O₂ → 2 NaClO₂ + O₂ + 2 H₂O

Calculated kg per basis below use ASSUMED rounded atomic masses in kg/kmol
(H 1.008, O 16, Na 22.99, Cl 35.45, S 32.06). Divide 1,000 by 90.44
to obtain kmol of chlorite and multiply by half each equation coefficient.
Water includes all feed solvents and makeup.

| External input | kg | External output | kg |
| --- | ---: | --- | ---: |
| NaClO₃ | 1,176.913 | Product solution | 4,000.000 |
| H₂SO₄ | 542.216 | Na₂SO₄ equivalent | 785.272 |
| H₂O₂, equally split | 376.117 | O₂, both stages | 353.826 |
| NaOH | 442.260 | | |
| Water | 2,601.592 | | |
| **Total** | **5,139.098** | **Total** | **5,139.098** |

Calculated internal ClO₂ transfer is 745.798 kg. Reaction water adds 398.408 kg
to the feed water for 3,000 kg of product water. Calculated elemental closures in kg are as follows.

- Chlorine — 391.973 in chlorate = 391.973 in chlorite.
- Sodium — 254.202 in chlorate + 254.202 in caustic = 254.202 in chlorite + 254.202 in sulfate.

## Safety and evidence gaps

[US6436345B1, background on gaseous instability](https://patents.google.com/patent/US6436345B1/en)
reports explosive decomposition risk above 10 vol% ClO₂ in air or above 76 mmHg
ClO₂ partial pressure. These are hazard flags, not design limits. Confirm conditions,
dilution, interlocks and relief basis independently. [ICSC 1045, Fire and Explosion
and Chemical Dangers](https://www.inchem.org/documents/icsc/icsc/eics1045.htm)
identifies solid sodium chlorite as an oxidiser. Organic contamination can cause
fire or explosion and acids react violently. Segregate acid service and account for
dried residues even though drying is excluded.

- **Before Tier 1** verify integrated throughput, feed strengths, generator acid
  balance, gas composition, absorber selectivity, residual caustic, chloride and
  chlorate limits, and demonstrate water and impurity closure against plant data.
- **Before Tier 2** obtain heat and phase data, absorption and cooling duties,
  recycle and purge measurements, vent treatment performance, materials compatibility
  and independent operating and safety review.

Read the linked EPA manufacturing discussion, patent examples and hazard passage,
sales sheet and safety card in relevant extracts, plus the library design notes.
Only a search extract was available for the peroxide mill example. No integrated
plant operating record was verified. The issue supplied the family scope.
The encyclopedia chapter and licensed inventories were neither consulted nor used.
