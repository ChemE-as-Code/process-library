# Synthetic pine oil via isolated terpin hydrate

[Issue #1712](https://github.com/ChemE-as-Code/process-library/issues/1712) · P3 · defined brief for review. Calculation maturity and review remain unassessed. `pine-oil-1` is provisional.

## Product and gate

**ASSUMED** southern Brazil site making 5,000 t/y of bulk liquid synthetic pine oil. Specify at least 90 wt% total terpineol isomers by calibrated mass assay, balance principally monoterpene hydrocarbons. This lets a mixed alcohol cut qualify without demonstrating separation of closely boiling isomers or optical purity. Purified α-terpineol would require its own assay, recovery and finishing trials. Natural wood-distillation oil has a different feed and separation boundary.

Start with liquid α-pinene from fractionated gum turpentine. [FAO, Gum naval stores, Appendix on specifications, discussion following Table 7](https://www.fao.org/4/v6460e/v6460e.pdf) reports roughly 60% α- and 30% β-pinene for *P. elliottii*. **ASSUMED** pure α cut for accounting. At 60 wt% and **ASSUMED** perfect recovery the upstream requirement is at least 1.81 t gum turpentine per tonne of oil. Keep resin tapping, recovery and pinene fractionation in the upstream chain (#1264 interface). End at bulk blend, separated side streams and neutralised effluent. Exclude packaging, use, utility generation and final waste treatment.

## Route evidence and selection

[Open experimental paper, Molecules 28 (2023), article 3202, DOI 10.3390/molecules28073202](https://www.mdpi.com/1420-3049/28/7/3202) was read for the abstract, introduction and two-stage experiments. It describes industrial hydration with 30% sulfuric acid and discusses controlling aqueous acid at 0.1% during dehydration. Acid carried by wet crystals can undermine that control.

- **Selected** cooled, stirred aqueous sulfuric acid hydration, crystallisation and filtration. Decant mother liquor to recover organic lights, wash and neutralise cake carryover, then partially dehydrate the solid in fresh weak acid. **ASSUMED** mass percentages, atmospheric batches, hydration at 20 °C for 48 h without solvent or emulsifier, dehydration at reflux near 100 °C for 2 h. These are screening conditions pending mixing, calorimetry and residence-time evidence.
- **Two-stage benchmark** in the paper, tartaric and boric acids at 20–25 °C for 50 h gave reported hydrate yield of 88 mol% and the authors report 85% terpineol yield on dehydration with residual catalyst. The reported 110 wt% hydrate yield implies about 79 mol% for monohydrate (110 × 136/190). Resolve hydration state and denominator before transferring either figure.
- **Direct alternative** in the same paper, tartaric and boric acids with acetic acid at 60 °C for 24 h gave 96.1% conversion and 58.7% terpineol selectivity. This avoids cake handling but leaves a substantial non-target fraction and solvent recovery. Prefer the isolated intermediate for the high-alcohol brief because it allows rejection of hydrocarbons before dehydration and independent acid control. Refrigeration, corrosion and wash demand could reverse that choice. No comparable isolated sulfuric-route yield was verified.

Condense overhead, decant water, neutralise residual acid and separate wash liquor. Vacuum-fractionate the organic phase into lights, alcohol heart and heavy purge. Blend controlled lights back to specification. Collect acidic liquors for cooled neutralisation. Recycle of mother liquor awaits acid assay and impurity buildup data.

## Screening inventory per tonne shipped

All scenario inputs and splits below are **ASSUMED**. Calculations use rounded formula masses in kg/kmol (C 12, H 1, O 16, S 32, Na 23). Include crystal water explicitly.

- C10H16 + 3 H2O → C10H20O2·H2O → C10H18O + 2 H2O.
- Rearrangement conserves C10H16. Model heavy addition as 2 C10H16 → C20H32.
- H2SO4 + 2 NaOH → Na2SO4 + 2 H2O.

Charge 8 kmol pinene. Set 6 kmol through isolated hydrate (1,140 kg) to recovered mixed alcohol with complete dehydration to alcohol for simplicity. Reserve 1 kmol unchanged and split the remaining 1 kmol equally by feed mass between rearrangement and oligomerisation as a loss sensitivity. Thus single-pass and overall conversion are 87.5%, alcohol selectivity 6/7 and yield 75%. No recycle or catalyst life credit.

Charge and discard 1 kmol acid per batch basis to expose the salt burden. Allocate 97 kg acid to 30 wt% liquor and 1 kg to 0.1 wt% liquor at initial charge. Of 1,800 kg fresh water, 226.33 and 999 kg go to these solutions and 574.67 kg remain for hydration makeup, washing and caustic dilution. Of this remainder, meter 324 kg into hydration to replace water taken up by the crystals and leave 250.67 kg for washing and dilution. Ignore entrainment after washing. Acid is catalytic in hydration but entirely consumed in neutralisation.

| Stream | kg/t | Accounting basis |
| --- | ---: | --- |
| In, liquid α-pinene | 1,088 | Bicyclic feed |
| In, water | 1,800 | Includes reagent carrier water |
| In, sulfuric acid | 98 | Pure equivalent |
| In, sodium hydroxide | 80 | Pure equivalent |
| Out, pine oil | 1,000 | 924 mixed alcohols and 76 pinene |
| Out, excess lights | 128 | 60 pinene, 34 bicyclic camphene and 34 limonene/terpinolene lump |
| Out, bottoms | 68 | Dimer surrogate |
| Out, brine | 1,870 | 142 sodium sulfate and 1,728 water |

Both sides total **3,066 kg**. Water out is 1,800 − 108 bound net + 36 from neutralisation. In kmol of atoms, inlet C/H/O = 80/332/106. Outlet organics contribute 80/140/6, water 0/192/96 and sulfate 0/0/4. Sodium and sulfur also close at 2 and 1. The light split is an equal-mass placeholder for bicyclic and monocyclic rearrangement products. Cineoles share the alcohol formula and would lower the alcohol assay even with perfect elemental closure. No separate cineole, vent or dissolved organic loss is included.

## Interfaces and review gates

No matching route in `coverage.yaml`. Under #306 and #174, distinguish natural isolates (#1254), [camphene conversion](1536-pinene-terpene-chemicals.md) (#1536), tall oil (#810) and [rosin ester](1676-rosin-derivatives.md). Share the pinene supply interface without crediting purified camphene or rosin. Crude sulfate turpentine is an alternative kraft co-product. `kraft-pulp-1` excludes its recovery (D-001). Recovery, sulfur removal, allocation and cut assays remain gaps. Issue mapping uses the supplied scope and local briefs.

Use `sulfuric-acid-1` and caustic from `chlor-alkali-1` on active basis. Switching to `hydrated-lime-1` requires a calcium sulfate solids balance and filtration. Reuse cooling, filtration, decanting, neutralisation and vacuum distillation operations. Meter refrigeration, agitator and vacuum power, condenser cooling and indirect steam per tonne. Direct stripping steam would change the water balance. Fuel, duties and condensate return are unresolved.

[NOAA CAMEO, α-pinene, physical properties](https://cameochemicals.noaa.gov/report?key=CH1343) gives a 91 °F flash point and flags vapour flashback. Review inerting, ignition control and vacuum air ingress. [Autoxidation study, abstract, DOI 10.1021/jf901442q](https://pubmed.ncbi.nlm.nih.gov/19817425/) supports hydroperoxide screening before heating aged stock or concentrating bottoms. No peroxide acceptance limit established here. Hot dilute acid presents burn, corrosion and mist risks. [NIOSH Pocket Guide, sulfuric acid](https://www.cdc.gov/NIOSH/NPG/npgd0577.html) gives a US time-weighted REL of 1 mg/m³. Check local requirements, dilution heat and materials compatibility before equipment selection.

**Next deliverable** after human review is a block flow diagram with sampled stream definitions. Prioritise actual acid-to-oil ratio, crystal recovery, dehydration selectivity, residue and wash demand. Test electrolyte NRTL for acid/brine partition and NRTL for organic fractionation against measured liquid splits and vacuum VLE. Kinetics, peroxide limits, effluent COD and utility benchmarks remain open. No balanced PFD or 3D release.

[Ullmann’s Turpentines, pub2, §12 pp. 9–10 and §16 pp. 12–13](https://doi.org/10.1002/14356007.a27_267.pub2) is an issue-provided discovery pointer only, not independently accessed. Open references above were consulted for the indicated facts only. No third-party exhibits or licensed design data are reused.
