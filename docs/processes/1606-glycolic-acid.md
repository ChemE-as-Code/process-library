# Glycolic acid (#1606)

P3 discovery brief for review under #306 and #174, child of #1037. `glycolic-acid-1` stays a candidate ID: this page is no
process folder, flowsheet or inventory. Calculation maturity and review are not assessed.

**Proposed decision (provisional).** Take the hydrolysis of monochloroacetic acid (MCA) with caustic soda as the
reference route, desalted with acetone and sold as a 70 wt% solution. It is chosen because open sources
give enough to balance it from MCA to desalted solution, because the desalting step has independent support, and
because the library already makes both feeds. It is **not** chosen as the largest route: S1 calls formaldehyde carbonylation the dominant one worldwide. n-Butyl glycolate is a
separate downstream step.

All amounts below are per t of **100 % glycolic acid** (GA) unless a solution is named.

## Coverage and overlap

Checked on 2026-12-27 in `coverage.yaml`, the process folders, the chemicals registry and the public text of the issues.

| Item | What it covers | Consequence |
|---|---|---|
| `coverage.yaml`, chemicals registry | No glycolic acid, glycolonitrile or butyl glycolate | New entry, no duplicate |
| #911 (closed), `chloroacetic-acid-1` | MCA as a 75 wt% solution, 30 kt/a as 100 % acid | Feed of the reference route. It carries dichloroacetic and acetic acid |
| `chlor-alkali-1` | Caustic soda, 50 wt% | Second feed |
| `glycine-1` (coverage entry `glycine`) | MCA ammonolysis | Competing use of MCA. Glycolic acid is only an unmodelled by-product there |
| `formaldehyde-1`, `formaldehyde-silver-1` | Aqueous formaldehyde | Feed of the carbonylation and nitrile routes |
| #1445 (closed), `hydrogen-cyanide-1` | Liquid hydrogen cyanide | Feed of the nitrile route |
| `oxalic-acid-1` | Oxalic acid dihydrate | Feed of the historical route |
| `ethylene-glycol-syngas-1` | Methyl glycolate as a trace intermediate | No product overlap |
| #1037 (open) | Hydroxycarboxylic acids in general | Umbrella issue; this brief covers one product of it |
| #1414 (closed) | Acetic acid by oxidation | Two steps upstream, no overlap |

## Product and boundary

The product is a solution because the acid decomposes on distillation (S2, S3) and esterifies with itself as water is
removed. Every concentrated solution therefore holds free acid and oligomers. **Total acid** counts both as GA; **free
acid** counts the monomer only. A yield or strength is meaningless until it says which one it uses.

| Solution | Total acid | Other limits | Source |
|---|---|---|---|
| Salt-laden, from MCA and caustic | about 57 wt% | 12-14 wt% NaCl, the rest water | S3, commercial product in 1978 |
| Technical, from carbonylation | 70-72 wt% | free acid at least 62.4, formic acid at most 0.45, ash at most 0.30 wt%; chloride at most 10 mg/kg | S4, typical product |
| Technical, sold today | 70-72 wt% | formic acid below 1 wt%, sulfate at most 600 ppm, chloride not detected | S5, one supplier |

| Basis | Proposal | Status |
|---|---|---|
| Reporting unit | 1 t of GA (total acid) in 70 wt% solution, at the plant gate; 1.429 t of solution | ASSUMED |
| Product | Total and free acid as in S4, chloride at most 10 mg/kg | ASSUMED: a carbonylation specification applied to the MCA route |
| Residual MCA and dichloroacetic acid | none proposed | Unknown. Examples in S2 end between below 10 and 1300 ppm |
| Capacity | 10 kt/a of GA; needs about 14 kt/a of MCA, under half of `chloroacetic-acid-1` | ASSUMED for screening |
| Feeds | 75 wt% MCA and 50 wt% caustic soda, from the library processes | ASSUMED; MCA grade to be agreed |
| Region, operating hours, product temperature | none proposed | Unknown. The 70 % solution freezes at about 10 °C (S5), so storage needs heating |

**In:** hydrolysis, acidification, salt removal, evaporation, solvent recovery, ion exchange and regeneration, dilution,
vent and wastewater pretreatment. **Out:** GA solution, wet salt, regenerant and process wastewater, solvent losses.
**Outside:** MCA and caustic production, salt disposal or purification, crystalline and cosmetic grades, packaging, the butyl
ester, and cellulose ethers (where MCA is used directly).

The 57 % salt-laden solution is an earlier cut of the same process. Keep it as a scenario, not as the reference: its salt
raises corrosion in the cleaning uses (S3), and it is not equivalent to a chloride-free solution.

## Chemistry and theoretical ratios

1. Caustic: ClCH₂COOH + NaOH → HOCH₂COOH + NaCl
2. Acidic: ClCH₂COOH + H₂O → HOCH₂COOH + HCl
3. Carbonylation: CH₂O + CO + H₂O → HOCH₂COOH
4. Nitrile: CH₂O + HCN → HOCH₂CN, then HOCH₂CN + 2 H₂O → HOCH₂COOH + NH₃ (as glycolate or sulfate)
5. Oxalic: (COOH)₂ + 4 H⁺ + 4 e⁻ → HOCH₂COOH + H₂O
6. Self-esterification, all routes: 2 HOCH₂COOH ⇌ HOCH₂COOCH₂COOH + H₂O, and higher oligomers

Calculated here from formula masses; these are limits, not plant figures. Each row closes to rounding.

| Route | Feeds, t/t GA | Coproduct, t/t GA |
|---|---|---|
| 1 Caustic | MCA 1.243, NaOH 0.526 | NaCl 0.768 |
| 2 Acidic | MCA 1.243, H₂O 0.237 | HCl 0.479 |
| 3 Carbonylation | CH₂O 0.395, CO 0.368, H₂O 0.237 | none |
| 4 Nitrile, enzymatic | CH₂O 0.395, HCN 0.355, H₂O 0.474 | NH₃ 0.224, recovered or lost as a salt |
| 4 Nitrile, sulfuric acid | the same plus H₂SO₄ 0.645 | (NH₄)₂SO₄ 0.869 |
| 5 Oxalic | anhydrous oxalic acid 1.184, H₂ equivalent 0.053 | H₂O 0.237; 1 410 kAh/t at 100 % current efficiency |

## Routes

| | Conditions reported | Yield reported (basis) | What decides the route |
|---|---|---|---|
| Caustic MCA | 90 °C, 9 h, 1.2 mol NaOH/mol (S6); 115 °C, 70 h or 145 °C, 1.8 bar, 20 h, 1.03-1.075 mol/mol (S2) | 90 % total acid, 86 % free acid, on MCA, to desalted solution (S6) | Salt removal and disposal |
| Acidic MCA | 150 °C, 12 h, 20 wt% MCA in water, enamelled autoclave (S7) | 95 % on MCA, calculated from Example 1 | Water evaporated; weak hydrochloric acid; corrosion |
| Carbonylation | 220 °C, about 410-690 bar, H₂SO₄, about 90 s, silver-lined tubes, GA recycled as solvent (S4) | about 75 % on formaldehyde (S4) | Very high pressure CO loop; removal of H₂SO₄ and formic acid |
| Nitrile, H₂SO₄ | boiling to 137 °C, about 4.5 h (S8) | 98 % on glycolonitrile (S8) | HCN; ammonium sulfate |
| Nitrile, enzymatic | 40 °C, pH 7 (S9) | 99 % on glycolonitrile, laboratory (S9) | HCN; dilute ammonium glycolate must be turned into acid |
| Oxalic acid reduction | not collected | not collected | Unreacted oxalic and glyoxylic acid are hard to remove (S2) |

**How the routes are used.** S3 (1978) calls caustic hydrolysis the main large-scale route. S1 (2018) lists three commercial
routes: carbonylation as the dominant one, MCA conversion as small batch production, and enzymatic nitrile hydrolysis. S1 is
a recommendation on a petition and gives no tonnages, so today's shares stay unverified. No current plant for the acidic
or oxalic routes was found; S7 was withdrawn as an application.

**Why the others are not the reference.**

- *Carbonylation* should be the first comparison case, and the base case if the reviewer wants the dominant technology.
  At 75 % yield it needs 0.53 t formaldehyde per t GA. S4 *estimates* ten points more if water is removed from the recycle.
  CO consumption, compression power and vent losses were not found. Purification is documented: carbon, weak anion resin,
  stripping with 1.5 t steam per t GA, cation resin (S10).
- *Acidic hydrolysis* avoids the salt, but S7's example distils 7.3 t of water and acid per t GA. The HCl leaves at about 7 wt% on
  average. That is below the 20.2 wt% azeotrope noted in `chlorine-from-hcl-1`, so it is no saleable acid without more work.
- *Nitrile routes* add HCN and give 0.87 t of ammonium sulfate, or a salt-splitting step.
- *Oxalic reduction* is described as historical in #1606, and no operating data were collected; keep it as history only.

## Reference route

1. **Hydrolysis.** MCA solution and caustic at 90 °C (S6); atmospheric pressure is ASSUMED. A hotter reactor under slight pressure is the alternative (S2).
2. **Acidification.** Hydrochloric acid turns the glycolate left by the caustic excess into free acid.
3. **First salt separation.** Centrifuge, with a wash to recover GA from the cake.
4. **Evaporation.** Vacuum, 60 °C, removing 85-95 % of the water. Oligomers form here.
5. **Acetone precipitation.** Acetone at 3-5 times the mass of concentrate; second centrifuge (S6).
6. **Acetone recovery.** Distil, dry if needed and recycle; strip acetone from the salt cake too.
7. **Dilution and polishing.** Water to about 75 wt%, then strong cation and weak anion resin.
8. **Strength adjustment** to 70 wt% total acid. Time or heat is needed for oligomers to hydrolyse back to the free-acid limit.

S11 supports steps 4 to 6 independently: from a 57 % solution with 12 % NaCl, evaporation and 3 kg acetone per kg gave a 71 %
solution with under 0.5 % NaCl and under 0.1 % acetone.

### Reported amounts on the common basis

Calculated here from S6's single example (14.3 mol MCA, 90 % yield as total acid) and compared with theory.

| Per t GA (total acid) | From S6 | Theory | Comment |
|---|---|---|---|
| MCA, 100 % | 1.38 t | 1.243 t | 90 % yield |
| NaOH, 100 % | 0.70 t | 0.526 t | 1.2 mol/mol, and the yield |
| HCl, 100 % | 0.11 t | 0 | Neutralises the caustic excess |
| NaCl removed in both centrifuges | 1.02 t | 0.768 t | 99 % of the 1.03 t formed by all the sodium |
| Water evaporated | 1.12 t | | From 80 % MCA and 50 % caustic |
| Acetone circulated | 7.9 t | | 4.5 kg per kg concentrate |

On free acid (86 %) the MCA figure is 1.44 t. Quoting 1.38 and 1.44 without the basis would look like a disagreement
between sources. These are laboratory results, not an industrial yield; no plant consumption was found. The example's
oligomer content is misprinted in the text read and is not used.

**Checks.**

- *Salt left in the 57 % solution.* 12-14 % NaCl is 0.21-0.25 t/t GA, or 27-32 % of the theoretical salt. S2's
  Example 2, with 1 t of MCA, gives 0.23 t/t. Filtration alone thus removes only about 70 % of the salt.
- *S2 Example 2.* 89 % of the theoretical GA is in the filtrate. Salt found is 104 % of theory and total mass closes to 0.6 %, so
  the missing GA is probably in the wet cake, in by-products or in the analysis.
- *Minimum evaporation.* 75 % MCA and 50 % caustic bring 0.94 t water per t GA at 100 % yield and no excess. A 70 % solution holds
  0.43 t, so at least 0.51 t must go.
- *Latent heat, screening only.* With ASSUMED 2.4 MJ/kg for water and 0.5 MJ/kg for acetone: about 2.7 GJ/t for the water and
  3.9 GJ/t for the acetone, without reflux, heat recovery or washing. Acidic hydrolysis on the same basis needs about 18 GJ/t.
  Acetone circulation is therefore the first item to optimise.

### Desalting alternatives

| Option | Evidence | Open point |
|---|---|---|
| Electrodialysis after the first filtration | 0.004-0.02 % NaCl in the 70 % product (S2) | In the four examples 19-36 % of the GA passes to the salt concentrate. S2 recycles it to hydrolysis, which adds water to evaporate |
| Boiling off the water with methyl isobutyl ketone or diethyl ketone | 98-99 % of the salt precipitates (S3) | GA stays in the ketone and must be crystallised or extracted with water |
| Solvent extraction of GA | Tributyl phosphate and diisopropyl ether, nine stages, 11.6 t solvent per t GA (S8) | Shown for ammonium sulfate liquor, not for NaCl liquor. The stated water ratio does not fit the stated 18-20 % extract, so do not size on it |

## Recycles, wastes and utilities

- **Acetone loop:** the main recycle. Track water build-up, acetone in salt, vents and product. Make-up is unknown.
- **Wash liquor and resin rinses:** return to evaporation. A purge is needed for dichloroacetic, acetic and diglycolic acid; its size
  is unknown. Diglycolic acid from MCA and glycolate is expected here but was not quantified in the sources.
- **Salt:** about 1.0 t/t GA, wet, with GA, chloroacetates and acetone. ASSUMED a waste without credit. Return to `chlor-alkali-1`
  would need proof that the organics are low enough for membrane cells.
- **Wastewater:** evaporator condensate, regenerants and washes. The organic load, regenerant use and biological
  treatability of the chloroacetates are unknown.
- **Utilities:** vacuum steam, acetone reboiler, cooling and chilled water, power for centrifuges and vacuum. No sourced specific
  consumption. The main reaction releases no CO₂.

**To reuse:** the MCA storage and dilution interface of `chloroacetic-acid-1`; the solvent column, vacuum evaporative
crystalliser and salt centrifuge approach of `glycine-1`; acetone from `acetone-1`. **New:** oligomer equilibrium and ion exchange
with regeneration.

**Property model.** Components: water, GA (C₂H₄O₃), GA dimer (C₄H₆O₅), MCA, dichloroacetic, acetic and diglycolic acid, NaOH,
NaCl, HCl, acetone. Suggested: NRTL for water-acetone-GA, with fixed splits for salt until solubilities in water-GA-acetone
are found. S12 reports NRTL parameters for GA with water, butanol and butyl glycolate. Missing: hydrolysis kinetics of
MCA in strong solution, oligomer equilibrium against strength and temperature, and GA-acetone data.

**Hazards and materials.** MCA is toxic by skin contact and corrosive; take its handling basis from
`chloroacetic-acid-1`. Acetone is highly flammable and sits next to hot evaporators. GA solutions of 57-70 % are corrosive to skin and eyes (S1). Chloride with hot acid restricts stainless steel:
lined or enamelled reactors are precedents (S7), not a selection. The comparison routes add HCN, or CO at several hundred bar.

## n-Butyl glycolate

A downstream derivative with its own basis (1 t of ester), not a coproduct of the acid plant. Esterification,
HOCH₂COOH + C₄H₉OH ⇌ HOCH₂COOC₄H₉ + H₂O, needs in theory 0.575 t GA and 0.561 t n-butanol per t ester and gives 0.136 t water.

- From 70 % GA, with acidic resin and 4.3 mol butanol per mol: 89 and 92 % distilled yield, 99 % purity, laboratory (S13).
- Directly from dry potassium chloroacetate and butanol: 85-90 % (S14). This bypasses the acid, and gives KCl.
- S12 gives equilibrium, kinetics and a reactive distillation model, a starting point for simulation.

n-Butanol can come from `oxo-butanols-1`. Decide on a separate issue after the acid is agreed. The varnish use is taken
from #1606 and was not checked.

## Unknown, needed before a balance

1. The market: whether the reviewer wants the sourced route or the dominant one, and an annual volume.
2. Limits for MCA, dichloroacetic acid and acetone in the product.
3. Plant yields and utilities for any route. All yields above are examples in patents or papers.
4. Kinetics, oligomer equilibrium and salt solubility as listed under the property model.
5. GA and acetone held by the salt cake, wash ratio, and the outlet for the salt.
6. Resin capacity and regenerant use per t, purge size and wastewater load.
7. For the carbonylation case: CO consumption, compression power, and a carbon monoxide supplier in the library.

## Sources and reuse limits

Read on 2026-12-27. Only facts are used, in our own form; no text, table or figure is reproduced. Patents show what was claimed,
not plant performance, and citing them gives no right to practise them.

| ID | Source | Sections used | Read status and reuse |
|---|---|---|---|
| S1 | US National Organic Standards Board (2018), [Glycolic acid, formal recommendation](https://www.ams.usda.gov/sites/default/files/media/LSGlycolicAcid.pdf) | Manufacture; category 1, question 2; health questions | Those parts read, free PDF; facts only. Partly based on a petition |
| S2 | [US5723662A](https://patents.google.com/patent/US5723662A/en) | Description, Examples 1-4 | Text read; expired |
| S3 | [DE2812683A1](https://patents.google.com/patent/DE2812683A1/en) | Description, Examples 1-3 | Text read, German with machine translation; withdrawn application |
| S4 | [US4431486A](https://patents.google.com/patent/US4431486A/en) | Background, product table, detailed description | Those parts read; expired |
| S5 | [ChemPoint, Glycolic Acid Tech 70%](https://chempoint.com/products/puretech-scientific/puretech-scientific-glycolic-acid/glycolic-acid/glycolic-acid-technical-grade-70-solution) | Typical properties | Page read; copyright, facts only, may change |
| S6 | [JPS6277349A](https://patents.google.com/patent/JPS6277349A/en) | Description, the example | Text read, scanned Japanese with machine translation; masses checked against the moles given. Application lapsed |
| S7 | [DE2810975A1](https://patents.google.com/patent/DE2810975A1/en) | Description, Example 1 | Those parts read, German with machine translation; withdrawn application |
| S8 | [US4054601A](https://patents.google.com/patent/US4054601A/en) | Description, the example | Text read; expired |
| S9 | [EP1894910A1](https://patents.google.com/patent/EP1894910A1/en) | Second and third step, Example 1 | Those parts read |
| S10 | [US3859349A](https://patents.google.com/patent/US3859349A/en) | Description, the example | Text read, scan with errors; expired |
| S11 | [DE2812682A1](https://patents.google.com/patent/DE2812682A1/en) | Examples 1-3 | Those parts read, German with machine translation; withdrawn application |
| S12 | Mutschler et al. (2022), *Front. Chem.* 10, 909380, [doi:10.3389/fchem.2022.909380](https://doi.org/10.3389/fchem.2022.909380) | Thermodynamic, kinetic and simulation sections | Skimmed for scope, supplement with the parameters not opened; CC BY |
| S13 | [CN105130801A](https://patents.google.com/patent/CN105130801A/en) | Description, Embodiments 1-2 | Those parts read, machine translation; shown as in force |
| S14 | [DE522786C](https://patents.google.com/patent/DE522786C/en) | Description, first example | Those parts read, German with machine translation; expired |
| S15 | *Hydroxycarboxylic Acids, Aliphatic*, Ullmann's Encyclopedia, original edition, [doi:10.1002/14356007.a13_507](https://doi.org/10.1002/14356007.a13_507) | §5.1, pp. 486-488 | As reported in #1606, not opened for this brief; pointer only, no values taken |

No EU reference document or open plant data for glycolic acid was found in this search.

## Next deliverable

After review of route and boundary: a block flow diagram with a stream register for the reference route, closing GA (free and
bound), sodium, chloride, water and acetone. S6 is the benchmark for yield and salt, S11 for the acetone step and S2 for the
salt split. Start it once unknowns 2 and 5 have a source or an agreed assumption. No progression to a balanced PFD, inventory
or 3D follows from this brief.
