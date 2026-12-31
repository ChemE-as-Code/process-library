# Blood substitutes · perfluorooctyl bromide emulsion

[Issue #1288](https://github.com/ChemE-as-Code/process-library/issues/1288) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · unreviewed discovery brief.** Qualification pending. The proposed saleable unit is
**1,000 L of finished, filled aqueous perfluorooctyl bromide (PFOB) emulsion** at the
plant gate, measured as net contents. This is a calculation basis only. No buyer,
operating plant or commercial batch size has been verified.

## Candidate choice

| Candidate | Purchased starting material | Decision |
|---|---|---|
| Haemoglobin-based oxygen carrier | Isolated bovine haemoglobin | Defer. A separate choice of protein modification and separation route would be needed to define the product. |
| Fluorocarbon oxygen carrier | PFOB and egg yolk phospholipid | Select the single-fluorocarbon reference dispersion in [1]. It gives two measurable material loads and a potential upstream link to fluorine chemistry. |

Neither route belongs to [pooled human plasma fractionation](1178-plasma-fractionation.md),
which recovers albumin and IgG. No plasma enters this balance.

**Deployment.** No product of this class is in general clinical use on the evidence
reviewed [2, p. 267 and Table 1]. The review distinguishes limited or historical national
approvals from broad availability. Its product histories do not establish production of
the particular patent control selected here. Site, throughput in L/year and deployment
of this route remain **OPEN**. This screen makes no medical or product-quality claims.

## Plant boundary

| Stage | Inside the gate | Outside the gate |
|---|---|---|
| Receipt | Meter purchased PFOB, egg yolk phospholipid, salts, buffers and water for injection (WFI) | Fluorochemical synthesis, lipid isolation, WFI production and container manufacture |
| Formulation | Prepare and filter the aqueous vehicle, disperse lipid, add PFOB and emulsify by high-pressure homogenisation [1] | Feed manufacture and utility generation |
| Finish | Fill purchased containers, close and terminally sterilise | Distribution and clinical use |
| Residues | Collect filter hold-up and spent filters separately from fluorocarbon-bearing equipment heels, rejected fills and washings | Off-site treatment and disposal |

Only the formulation concept and homogenisation are sourced in [1]. The sequence,
including filtration **before** lipid addition and terminal treatment after closure,
is **ASSUMED**. Filter selection, emulsion compatibility with heat and the sterilisation
cycle are **OPEN**. No co-product or recovery credit is assigned.

The library has upstream candidates `hydrogen-fluoride-1` and `tetrafluoroethylene-1`
for a future fluorochemical chain and `demineralised-water-1` for water pretreatment.
None directly supplies the required formulation feeds. No library producer was identified
for PFOB, egg yolk phospholipid or WFI. The conversion from fluorine intermediates to
PFOB and the additional water treatment remain **OPEN**, as do salt and buffer identities.

## Screening balance

The reference in [1] gives 90 g PFOB and 4 g egg yolk phospholipid per 100 mL
of final dispersion. Multiplying by ten and converting grams to kilograms gives
0.90 and 0.040 kg/L respectively (*calculated*). These are mass per finished volume,
so subtraction from 1,000 L cannot give the water charge.

Let **B** be the kilograms of filtered aqueous vehicle in the gross batch, including
dissolved salts and buffers. **ASSUMED** for sensitivity only, the filter retains 1%
of incoming vehicle and batch transfer and filling lose 2% of homogeneous emulsion.
Assume no evaporation or further rejects. Actual yields and B are **OPEN**.

| Stream | Arithmetic (*calculated*, rounded) |
|---|---|
| Gross emulsion | 1,000 / 0.98 = 1,020.41 L |
| Batch and filling waste | 1,020.41 − 1,000 = 20.41 L |
| PFOB | 0.90 × 1,000 / 0.98 = 918.37 kg purchased = 900 kg filled + 18.37 kg waste |
| Phospholipid | 0.040 × 1,000 / 0.98 = 40.82 kg purchased = 40 kg filled + 0.82 kg waste |
| Vehicle | B / 0.99 kg purchased in total = (0.01 / 0.99)B kg filter loss + 0.02B kg batch loss + 0.98B kg filled |

The filter sees no PFOB or lipid in this scenario. Closing the remaining mass balance
requires measured gross emulsion density in kg/L (B = gross litres × density minus
both gross ingredient masses) and the vehicle recipe to split WFI from solutes.
Packaging, cleaning water and spent filter media are **OPEN** and excluded from net contents.

## Source register

1. [US 5628930 A](https://patents.google.com/patent/US5628930A/en), reference emulsion
   in Examples 1–2 and control discussed in Example 3, Table I. Public patent search
   extracts for composition and homogenisation facts only. Full-page inspection and
   printed pagination **OPEN**. The [Australian publication](https://patents.google.com/patent/AU5587894A/en)
   was also inaccessible in full. No inference of commercial adoption.
2. [Journal of Pharmaceutical Investigation 54 (2024), 267–282](https://doi.org/10.1007/s40005-024-00665-y),
   p. 267 abstract, Table 1 and discussion of Perftoran. Independent open review used
   for carrier categories and deployment history only. Current country-by-country status **OPEN**.

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Blood Substitutes*, is a reading
pointer only. Edition, chapter DOI and relevant sections remain **OPEN**. No chapter
data, licensed database values or third-party text, tables or figures are reproduced.
