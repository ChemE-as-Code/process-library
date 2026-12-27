# Metal reclamation from spent hydroprocessing catalysts

[Issue #1495](https://github.com/ChemE-as-Code/process-library/issues/1495) · P3 · Defined brief for review under #306 and #174. No process ID, plant capacity, geography or approval assigned. Calculation maturity and independent review remain unassessed.

## Which service belongs here?

Accept a spent catalyst lot for joint recovery of four metals. The competing destinations are regeneration for reuse (#960) and landfill where permitted. The coverage register shows catalyst users but no matching integrated reclamation route. Comparing the related scopes supplied in #1495, leave broader vanadium feed selection to #799, downstream compound manufacture to #1265 and #1095, primary nickel to #786 and cobalt refining to #776. Keep the shared roast and leach together so that separate metal inventories cannot each claim the same waste treatment.

A future dataset could take change-out masses and assays from the CoMo beds of `hydrotreating-1` and the NiMo pretreatment section of `hydrocracking-1`. Exclude the cracking zeolite. Neither oil throughput establishes a discard rate. Report recovered Mo content for a possible supply chain to `ferromolybdenum-1`, which expects technical MoO3. Conversion from calcium molybdate, losses and impurity qualification would need a separate link before crediting substitution.

## Proposed gate-to-gate route

Prefer separate air oxidation and soda-ash roasting for the first model. This lets us measure burnout and sulfur removal before adding sodium, then test metal dissolution independently of combustion. Water leaching and cake washing give a clear sampling point for each metal. The penalty is two heated solids stages plus dust and acid-gas control. The issue describes this route as dominant. The evidence below establishes neither prevalence nor an economic or environmental ranking.

1. Receive drained spent CoMo/NiMo on alumina as solids. Oxidise deposits and sulfides in air, collect dust and scrub sulfur oxides. Include treated off-gas, captured fines and scrubber purge in the inventory.
2. Roast with soda ash, leach with water and filter. Ideal oxide accounting gives MoO3 + Na2CO3 → Na2MoO4 + CO2 and V2O5 + Na2CO3 → 2 NaVO3 + CO2. Check residual sulfate demand and aluminium dissolution before estimating soda consumption.
3. Condition clarified liquor with sulfuric acid as needed. Add ammonium sulfate and filter ammonium metavanadate, then add hydrated lime to the filtrate and isolate calcium molybdate. Track sodium sulfate liquor, excess ammonium and possible gypsum separately from scrubber waste.
4. Leach the washed Ni/Co-bearing cake with dilute sulfuric acid and filter again. Target a mixed aqueous nickel–cobalt sulfate intermediate and an alumina-rich solid residue. Test acid selectivity against support dissolution and refractory metal phases. Caustic digestion instead targets the support and would require an aluminate outlet.

Include water, acids, air, soda ash, ammonium salt, lime, kiln fuel, blower and pump power, leach heating and cooling. Test wash-water return against salt accumulation. Exclude upstream catalyst use, transport, final refining and off-site disposal. All product grades, cake moisture, liquor concentrations, discharge criteria and utility rates remain open.

**Pressure alternative.** Wet-air oxidation of a finely divided aqueous soda-ash slurry combines oxidation and dissolution ahead of filtration. Sulfur reporting as sulfate shifts duty to alkali supply and liquor management. Compare compression, slurry pumping, heat removal and pressure-vessel corrosion against kiln and scrubber duties on the same assay.

## Choosing the dissolved-metal split

- **Sequential precipitation** gives two weighable solids using the proposed reagents. Test pH, temperature, ammonium excess, Mo entrainment in the V cake and calcium competition from sulfate. Ideal ionic steps are NH4+ + VO3− → NH4VO3(s) and Ca²⁺ + MoO4²⁻ → CaMoO4(s).
- **Mo sulfide first** requires strong acid, sulfide addition, enclosed gas handling for H2S and a sulfide filter. Recover V subsequently as hydrated oxide or red cake after liquor conditioning. This changes both product specifications.
- **Sequential solvent extraction** would need a quaternary ammonium salt and a secondary amine in separate circuits, with pH control, phase separation, stripping and solvent recovery. Require distribution and entrainment measurements before assigning stages or claiming better purity.

## Screening balance per tonne

**ASSUMED synthetic dry blend**, drained and oil-free for arithmetic only. Treat coke as carbon and report metals and sulfur on an elemental basis. This is a closed mass allocation without mineral speciation. Each wt% gives 10 kg in 1,000 kg.

| Constituent | wt% | kg |
| --- | ---: | ---: |
| Mo | 6 | 60 |
| V | 5 | 50 |
| Ni | 3 | 30 |
| Co | 1 | 10 |
| S | 8 | 80 |
| Coke | 12 | 120 |
| Al2O3 | 65 | 650 |
| Total | 100 | 1,000 |

**ASSUMED overall recoveries** for sensitivity testing only. Assign the unrecovered amounts to a combined residue, dust and liquor account pending assays. Carry all 650 kg of support to residue in this limiting case.

| Metal | kg in target outlet | kg elsewhere |
| --- | --- | ---: |
| Mo | 60 × 0.90 = 54 in calcium molybdate | 6 |
| V | 50 × 0.80 = 40 in ammonium metavanadate | 10 |
| Ni | 30 × 0.80 = 24 in mixed liquor | 6 |
| Co | 10 × 0.80 = 8 in mixed liquor | 2 |

Thus 150 kg of metals enter and 126 + 24 kg leave. Stoichiometry converts recovered content to pure dry equivalents using rounded formula masses. CaMoO4 gives 54 × 200/96 = 112.5 kg and NH4VO3 gives 40 × 117/51 ≈ 91.8 kg. The liquor contains 32 kg of combined metals. Neither solution mass nor actual wet cake yield follows from these equivalents.

### Oxidising roast treatment load

ASSUMED complete burnout and all feed sulfur released as SO2 before capture. Using rounded mass ratios per tonne of feed gives

- S + O2 → SO2 on an elemental basis. The scrubber inlet sees 80 × 64/32 = **160 kg SO2**, including 80 kg of oxygen.
- C + O2 → CO2. Burning **120 kg coke** requires 120 × 32/12 = **320 kg O2** and adds 120 × 44/12 = **440 kg CO2** to the gas train.

These contributions close at 200 + 400 = 600 kg. Add metal oxidation, residual oil, fuel, excess air and second-roast carbonate release separately. Sulfur retained as sulfate reduces the SO2 load and must be subtracted before allocating sulfur to liquor. Gas flow, peak release, heat duty, capture efficiency and stack emissions remain unknown.

## Open evidence and next decision

- [US 2026/0337050 A1](https://patents.google.com/patent/US20260337050A1/en), description, worked residue-catalyst run with primary oxidation at 550 °C for five hours through water leaching. Read the indexed passage only. It supports the two-roast sequence through mixed liquor. Its electrolyte endpoint differs from this proposal.
- [US 4,495,157 A](https://patents.google.com/patent/US4495157A/en), description § I, Wet-Air-Oxidation and Experimental Procedure, read selectively. The reported 300–320 °C and 2,500 psi provide a pressure-route comparison point from batch apparatus. Scale-up remains open.
- [Journal of MMIJ 128 (2012), DOI 10.2473/journalofmmij.128.633](https://www.jstage.jst.go.jp/article/journalofmmij/128/12/128_633/_article), abstract read only. The synthetic-liquor tertiary-amine study illustrates extraction testing. It does not validate the proposed two-extractant option.

Only factual pointers and original calculations are used. No licence to reproduce source material or determination of patent clearance is implied. Separation alternatives are hypotheses from the issue scope. No integrated plant benchmark or licensed design inputs were used.

**Next deliverable after review** is a block flow diagram with a sampling plan. Obtain paired feed, gas, cake and liquor assays, including moisture, oil and arsenic. Review self-heating, sulfides, potential arsine formation, nickel dust, waste classification and materials compatibility for the selected jurisdiction. Require measured per-pass conversions, residence times, wash splits, purge rates and energy per tonne before a balanced flowsheet. Test an aqueous electrolyte model against solubility and speciation data and obtain separate roast kinetics. No fresh reaction catalyst is proposed. Service life upstream remains a feed-rate gap. Project acceptance and field updates remain with maintainers. No 3D work is proposed.
