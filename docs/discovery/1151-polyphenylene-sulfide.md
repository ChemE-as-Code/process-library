---
stage: design-brief/v1
issue: 1151
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
---
# Polyphenylene sulfide (PPS)

[Issue #1151](https://github.com/ChemE-as-Code/process-library/issues/1151) · P3 · Unreviewed. Calculation maturity is not assessed. Deployment of the selected route remains unverified.

Proposed functional unit and gate (ASSUMED) are **1 t dry, neat linear PPS powder at dryer discharge**. Include sulfide preparation, solvent and monomer recovery and collection of wastes. Exclude upstream feed manufacture, off-site treatment, oxidative curing, pelletising and glass fibre compounding. Linear architecture is a target inferred from bifunctional feeds. Verify branching and particle size. The laboratory product had melt viscosity 125 Pa·s at 300 °C and 1000 s⁻¹ (A, paragraphs 109 and 120). Melt flow and molar mass are OPEN.

## Route and evidence

Make sodium sulfide from purchased sodium hydrosulfide (NaSH) and caustic in N-methyl-2-pyrrolidone (NMP). Buying flake Na₂S instead changes the water load. B, paragraphs 0054–0056, demonstrates that alternative in a 400 L autoclave with peak reaction pressure 11.02 kgf/cm² gauge and separately tests oxidative curing of the resulting PPS at 230 °C for 15 h (cure charge OPEN). Neither establishes plant throughput.

For solvent-free melt polymerisation, C (paragraph 0079) used a 5 L reactor with an initial charge of 5.13 kg p-diiodobenzene and 450 g sulfur, adding more sulfur under reduced pressure. For thermal ring-opening polymerisation, D (pp. 22–23) heated 100 mg of prepolymer containing about 90 wt% cyclic PPS in a nitrogen-filled glass ampoule at 300 °C for 1 h. Plant throughput is OPEN for both.

We select NaSH/NaOH/NMP because A reports dehydration losses and isolated yield for the same batch starting from purchased feeds, while the melt route requires a different dihalide and the ring-opening step requires a separately prepared cyclic feed.

The following sequence is **laboratory evidence** from A, Example 1, in a 1 L stirred autoclave. Paragraph numbers refer to the HTML description.

- **Prepare sulfide** (111–116). Combine aqueous NaSH and NaOH with sodium acetate and NMP. Under atmospheric nitrogen, heat to 205 °C over 1.5 h and then to 260 °C over another 1.5 h, removing water and NMP by rectification. Water falls from 12.7 to 0.28 mol per mol S. H₂S loss is 0.003 mol per mol NaSH.
- **Polymerise** (117–118). Cool to about 160 °C and add para-dichlorobenzene (p-DCB) and more NMP. Seal under nitrogen at autogenous reaction pressure (profile and peak OPEN). Ramp from 200 to 230 °C over 30 min and hold 120 min. Inject water during the 10 min rise to 240 °C to reach 1.33 mol water per mol S. Heat to 270 °C over 30 min and hold 60 min. Cool to 200 °C over 70 min then rapidly to near ambient.
- **Isolate** (119–120). Dilute the slurry with NMP, stir at 85 °C for 30 min, screen through 80 mesh and wash with more NMP. Filter between successive 70 °C water washes, with acetic acid in the penultimate wash. Dry in hot air at 130 °C.

## Screening balance

Ideal repeat chemistry, neglecting chain ends and using NaSH for NaHS:

    NaSH + NaOH → Na₂S + H₂O
    C₆H₄Cl₂ + Na₂S → [C₆H₄S] + 2 NaCl

Calculated from A (108, 111–120), using rounded molar charges in preference to rounded masses. ASSUMED atomic masses in kg/kmol are C 12, H 1, S 32, Na 23, O 16 and Cl 35.5. Thus the repeat weighs 108 kg/kmol and theoretical NaCl is 117/108 = 1.083 t/t of repeats.

Isolated yield is 82% on sulfide entering polymerisation. With 0.003 of charged sulfur lost, calculated yields on fresh NaSH and gross p-DCB are respectively 0.997 × 0.82 = 81.75% and 0.997 × 0.82 / 1.02 = 80.15%. Neither measures conversion. Charge F = 1000/(108 × 0.997 × 0.82) = 11.32576 kmol NaSH per tonne.

For closure only, ASSUMED all remaining S forms repeats, including an oligomer/fines lump for all unisolated repeats. Actual oligomer production and residual sulfide are OPEN. Represent H₂S evolution by Na₂S + 2 H₂O → H₂S + 2 NaOH. The following are calculated kg/t before recovery, rounded independently.

| Input | Calculation | Output | Calculation |
| --- | ---: | --- | ---: |
| NaSH | 56 F = 634.24 | Dry PPS | 1000 |
| NaOH | 40 × 1.05 F = 475.68 | Oligomers/fines | 108 × 0.997 × 0.18 F = 219.51 |
| p-DCB | 147 × 1.02 F = 1698.18 | Residual p-DCB | 147 × 0.023 F = 38.29 |
| Feed water | 18 × (12.7 − 1) F = 2385.20 | NaCl | 117 × 0.997 F = 1321.14 |
| Injected water | 18 × 1.05 F = 214.06 | H₂S | 34 × 0.003 F = 1.16 |
| | | Excess NaOH equivalent | 40 × (0.05 + 2 × 0.003) F = 25.37 |
| | | Combined water | 18 × (12.7 + 1.05 − 0.006) F = 2801.90 |

Excess NaOH equivalent and residual p-DCB are stoichiometric remainders calculated without measured residual concentrations. Total mass residual is zero before rounding. Per F, sulfur closes as 0.997 + 0.003 = 1, chlorine as 2 × (0.997 + 0.023) = 2.04 and sodium as 2 × 0.997 + 0.056 = 2.05. Additional streams below cancel at equal gross input and output mass (ASSUMED unchanged equivalents, including acetate sodium, ignoring acid neutralisation and solvent degradation).

- From A (111, 117, 119), sodium acetate and acetic acid charges are 21.3 F and 0.52 F kg/t. Wash water is (3 + 1 + 1) × 1000 F L/t. These laboratory wash volumes need scale-up trials.
- NMP charge including washes is G = (99.1 + 170.1) F + (0.5 + 0.5) × 1000 F ρ kg/t with wash density ρ in kg/L OPEN. Steady make-up is G × (1 − recovered fraction), OPEN. Fresh p-DCB is 1698.18 less reusable recovery from the calculated 38.29 kg/t residual. Recovery fractions are OPEN.

## Recovery and entry conditions

Proposed routing (ASSUMED). Condense dehydration overheads and dryer vapours. Send noncondensables including H₂S to a caustic scrubber and spent liquor to sulfide treatment. Separate fines from mother liquor and NMP washes. Distil off water and p-DCB, separate the organic condensate for purification and recycle, then vacuum-distil NMP for reuse after water and purity checks. Send oligomer-rich bottoms and solvent purges to controlled disposal. Strip residual organics from aqueous condensates and salt washes for return to recovery. Route NaCl brine with acetate and residual NMP to external saline wastewater treatment without salt credit. Actual destinations, scrubber inputs, vent losses, effluent assays and treatment acceptance are OPEN.

Steam and electricity per tonne are both OPEN. Obtain batch heat and pressure histories, wash optimisation, dryer moisture loads, distillation splits and reflux, heat integration, agitation power and cycle times. Verify end groups, ionic residues, sulfur speciation, corrosion and recycle impurity build-up before sizing equipment.

Check [NMP supply](https://github.com/ChemE-as-Code/process-library/tree/main/processes/n-methyl-2-pyrrolidone-1) and caustic from `chlor-alkali-1` against feed specifications. Missing dedicated feeds are purified [p-DCB](906-chlorobenzenes.md) and [aqueous NaSH](1707-sodium-hydrosulfide-polysulfides.md). For the alternative [sodium sulfide](1364-sodium-sulfate-sodium-sulfide.md) supply, qualify hydration and impurities independently.

## Source register

- A. [US7115704B2](https://patents.google.com/patent/US7115704B2/en), description HTML paragraph IDs p-0108 through p-0120, yield definition, rheometry and Example 1.
- B. [JP3598510B2](https://patents.google.com/patent/JP3598510B2/en), English machine translation, polymerisation comparative examples in paragraphs 0054–0056.
- C. [EP3381968B1](https://patents.google.com/patent/EP3381968B1/en#p0079), paragraph 0079, melt charge and polymerisation sequence.
- D. [JP2009270118A](https://patents.google.com/patent/JP2009270118A/en), English machine translation, Reference Example 1 and Example 1, prepolymer composition and thermal polymerisation (Japanese PDF pp. 21–23).

All four are publicly readable patent disclosures. Use individual experimental facts with attribution only. No licence to reproduce patent material or practise claims is assumed. The balance and proposed recovery scheme are original screening work. No licensed inventory data are used.
