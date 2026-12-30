# Dermatotherapeutic agents — hydrous benzoyl peroxide

[Issue #947](https://github.com/ChemE-as-Code/process-library/issues/947) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3 · Unreviewed discovery brief

This brief covers active ingredient synthesis. [#946 covers formulation](946-dermatologicals.md)
using zinc oxide ointment as its example.

## Evidence and selection

| Candidate | Demonstration or existing coverage | Decision |
| --- | --- | --- |
| Benzoyl peroxide from benzoyl chloride and alkaline hydrogen peroxide | [US7053161B2, Example 9](https://patents.google.com/patent/US7053161B2/en) reports a bench dispersion with 16.34 g benzoyl chloride. The larger reactor mentioned consumes initiator downstream. | Select for matching library feeds, including the dispersant. Recovery from the polymer dispersion remains **OPEN**. |
| Same chemistry in continuous stirred vessels with sodium dodecyl sulfate | [CN102199115A, Embodiment 2, steps A–B](https://patents.google.com/patent/CN102199115A/en) describes 500 L and 200 L reactors, continuous washing and vacuum filtration. | Evidence for wet isolation only. Reported rates fail the check below. |
| Benzoyl peroxide from benzoic anhydride and sodium perborate | [US3674858A, Example 2](https://patents.google.com/patent/US3674858A/en) uses 1.08 g anhydride at bench scale. | Reject for lack of matching upstream entries for both reagents. |
| Salicylic acid | Existing `salicylic-acid-1` | Avoid duplicate coverage. |
| 4-Aminophenol | Existing `4-aminophenol-1` | Avoid duplicate coverage. |

The continuous example reports 34.6 kg/h benzoyl chloride. Even at full conversion
that supplies at most 29.8 kg/h active (*calculated* from the reaction below).
Reading the reported 76.52% as active in 76.5 kg/h cake would imply 58.5 kg/h
(*calculated*). The translated moisture wording is ambiguous. The actual wet
assay and throughput remain **OPEN**. The selected bench route would need its
own filtration trial because its polymer can keep fines suspended.

## Saleable grade and boundary

**Functional unit** — 1 kg net hydrous benzoyl peroxide at the factory gate, nominally
75 wt% active and 25 wt% water. [WO2012037000A1, paragraph 0142](https://patents.google.com/patent/WO2012037000A1/en)
uses this assay in a formulation study. [NOAA CHRIS, sections 4, 5 and 7](https://m.cameochemicals.noaa.gov/chris/DPO.pdf)
lists commercial wet grades spanning 70–78% and describes sensitivity to heat, shock and friction.
Water serves as a phlegmatiser to reduce sensitivity. Loss of moisture removes that protection.
Self-heating from peroxide decomposition can accelerate if cooling fails. Contamination adds risk.
Thermal tests on the actual dispersion and wet cake, cooling failure analysis and package-specific
stability data are **OPEN**. Commercial deployment of this synthesis for the target grade is unverified.

| Inside (proposed) | Outside |
| --- | --- |
| Feed receipt, aqueous dispersion, cooled reaction | Feed production and utility generation |
| Filtration, water washing, moisture adjustment and bulk wet cake release | Drying, packaging, distribution and topical formulation |
| Collection of mother liquor and washings | Treatment of peroxide-bearing waste and final discharge |

## Screening balance

Net reaction derived from US7053161B2 Example 9, including neutralisation

`2 C7H5ClO + H2O2 + 2 NaOH → C14H10O4 + 2 NaCl + 2 H2O`

**ASSUMED** isolated yield of 90%, represented entirely as recovery loss after complete
selective conversion. This isolates the filtration uncertainty. Hydrolysis and residual
oxidant are **OPEN**. *Calculated* gross peroxide is 0.750 / 0.90 = 0.8333 kg.
For example, the benzoyl chloride requirement is *calculated* as
0.8333 × 2 × 140.56 / 242.22 kg. Feed impurities are neglected (**ASSUMED**).
Rounded atomic weights for this estimate (**ASSUMED**, g/mol) are C 12.01, H 1.008,
O 16.00, Cl 35.45 and Na 22.99.

| Stream | kg per functional unit | Basis |
| --- | ---: | --- |
| Benzoyl chloride | 0.967 | *Calculated*, neat equivalent |
| Hydrogen peroxide solution | 0.234 | *Calculated*, 0.117 active |
| Sodium hydroxide solution | 0.550 | *Calculated*, 0.275 active |
| Additional process water | 3.000 | **ASSUMED** dispersion and dilution allowance |
| Polyvinyl alcohol dispersant | 0.020 | **ASSUMED** dry equivalent |
| Filter wash water | 2.000 | **ASSUMED** single pass |
| Wet cake out | 1.000 | *Calculated*, 0.750 active plus 0.250 retained water |
| Combined aqueous waste out | 5.772 | *Calculated* by difference before rounding, including suspended losses |

Both solutions enter at 50 wt% per the hydrogen peroxide design and chlor-alkali process.yaml title.
These are purchase strengths. The balance gives no operating concentrations.
*Calculated* waste includes 0.402 kg sodium chloride, 0.083 kg peroxide fines,
0.020 kg polymer and about 5.266 kg water including 0.124 kg reaction water.
Complete removal of salt and polymer in washing and zero evaporation are **ASSUMED**.
Filterability, wash demand, residual impurities and pharmaceutical release criteria are **OPEN**.
Cooling duty and circulating flow per kg are **OPEN** pending calorimetry and coolant
temperature rise. **ASSUMED** indirect cooling contributes no water to the filtrate.

## Library crosswalk

`coverage.yaml` has no benzoyl peroxide target and `chemicals/chemicals.yaml` has no
active slug (also checked dibenzoyl peroxide and CAS 94-36-0). Existing registry
slugs and potential suppliers follow. The corresponding coverage targets are
`benzoyl-chloride`, `hydrogen-peroxide`, `chlor-alkali` and `polyvinyl-alcohol`.
Caustic comes from the chlorine process as a coproduct. Supplier references are to `processes/<id>/DESIGN.md`.

| Registry slug | Existing process or supply basis |
| --- | --- |
| `benzoyl-chloride` | `benzoyl-chloride-1`, distilled product |
| `hydrogen-peroxide` | `hydrogen-peroxide-1`, anthraquinone route |
| `sodium-hydroxide` | `chlor-alkali-1`, caustic coproduct |
| `polyvinyl-alcohol` | `polyvinyl-alcohol-1`, match to the patent hydrolysis grade **OPEN** |
| `water` | Site supply, quality **OPEN** |

Before advancing, demonstrate isolation of a washable cake and measure polymer carryover,
active recovery and thermal stability at the intended moisture content.
