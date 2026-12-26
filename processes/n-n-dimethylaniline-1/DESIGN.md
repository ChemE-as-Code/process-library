# N,N-Dimethylaniline (DMA) | discovery brief #1537

## D-001 · Select continuous liquid-phase methylation under pressure

Use the stirred sulfuric acid process in A as the reference for feasibility work.
It has a measured DMA-rich draw and an explicit methanol recovery step. Keeping
the acid in the reactor could limit neutralisation to periodic cleanout.
Whether that advantage survives corrosion, entrainment and purge losses is open.

### Evidence and limits

Read means the indicated sections were inspected. Use individual facts with
attribution only. No reproduction rights or freedom to operate inferred.

| Source and locator | Access and use |
|---|---|
| A · [US4062893A](https://patents.google.com/patent/US4062893A/en), description of vapour withdrawal, examples 1 and 3 | Open, read. Continuous reference and ethanol alternative. |
| B · [CN1243119A](https://patents.google.com/patent/CN1243119A/en), background and common crude preparation immediately before the examples | Open, read in machine translation. Batch comparison and impurity problem. Verify original before design. |
| C · [US4801752A](https://patents.google.com/patent/US4801752A/en), background, fixed-bed description and example 2, Table 1 | Open, read. Vapour comparison only. |
| D · [US5371290A](https://patents.google.com/patent/US5371290A/en), examples 1–5 and associated crude analyses | Open, read. Alternative liquid catalyst and ring products. |
| [NIOSH Pocket Guide, DMA](https://www.cdc.gov/niosh/npg/npgd0223.html), exposure routes and symptoms | Open, read for hazard screening. |
| Ullmann, [Aniline](https://doi.org/10.1002/14356007.a02_303.pub2), pub2, Derivatives p. 475 and [Triarylmethane and Diarylmethane Dyes](https://doi.org/10.1002/14356007.a27_179), original, §3 pp. 430–432 and pp. 433–453 | Issue pointers only, neither read here. No data used. |

A, example 1, starts with 500 g DMA and 50 g sulfuric acid in a glass-lined
autoclave. At 200 ± 10 °C and 5 kgf/cm² gauge, the methanol feed was
5.5–6.5 mol per mol aniline (35 g/h aniline). Over 200 h the authors report
100% aniline conversion and 99.0% yield on aniline. Excluding methanol and
water, the draw contained 0.4 wt% N-methylaniline (MMA) and at most
0.01 wt% ring methylates. These are campaign observations. Reconcile startup
DMA and final heel before inferring net production. Neither single-pass
selectivities nor overall recoveries with recycle have been established.

### Alternatives deferred

- B describes conventional acid batches at 200–230 °C and 3–4 MPa
  (pressure reference unclear). Its crude preparation uses 3.2 mol methanol
  per mol aniline and caustic workup. Residual MMA, hot acid corrosion and
  salt liquor make this a less attractive starting point. Ring yield unknown.
- For vapour service C describes a fixed bed at 300–500 °C and 1–5 atm.
  At 420 °C with methanol/aniline 3 mol/mol and WHSV 0.8/h, amorphous
  silica–alumina converted 94.9% of aniline but directed only 28.3 mol%
  to DMA and 18.6 mol% to MMA on the reported selectivity basis.
  Do not assign the remainder entirely to toluidines. ZSM-5 offers another
  way to tune the split. Neither result qualifies activated alumina with
  methanol or dimethyl ether (DME). Conditions, ring selectivity and bed
  life for that option remain unknown. A dry bed avoids bulk acid handling
  and neutralisation salts but needs vaporisation, spent catalyst management
  and treatment of amine-bearing condensate.
- D feeds vapours into a liquid phosphorus acid derivative at 228 °C.
  Its first example reports 1.9% MMA and 0.3% combined ortho/para toluidines
  in the crude phase. Keep separate because the catalyst preparation and
  crude composition differ from A.
- Screen methanol dehydration on both liquid and solid acids. Unmeasured
  DME can move carbon into the vent and raise the water load. Neither
  formation nor subsequent consumption is quantified for the selected case.

## D-002 · Keep ethanol outside this entry

A, example 3, uses ethanol and sulfanilic acid. Require a separate future entry
for N,N-diethylaniline if pursued because the alcohol recovery, monoethyl
impurity and product specification change. No child proposed.

The open trackers [#306][306] and [#174][174] cover the backlog. Keep this
specific N-alkylation distinct from the broad amines candidate [#844][844].
Closed [#148][148] concerns upstream aniline. The dye candidate [#1262][1262]
is a potential consumer. The xylidines in [#1540][1540] share DMA's formula
but carry both methyl groups on the ring. Exclude both ring methylation as
a production target and downstream dye synthesis.

## Proposed gate and basis

All choices in this paragraph are **ASSUMED** for comparison. Target 1,000 t/a
liquid product over 8,000 operating h/a (125 kg/h stream), at least 99.5 wt%
DMA, at 25 °C and 1 bar absolute in the Netherlands. Take aniline and methanol
as neat liquids at the same conditions. Actual moisture, inhibitors, allowable
aniline, MMA, water, colour and ring impurities need supplier and buyer limits.
Fresh rates depend on recovery. Tier 1 is a provisional coverage target only.

Start at receipt of feeds, startup DMA, acid, nitrogen, caustic and utilities.
Include pressurisation, reaction, overhead recovery, finishing, recycle,
heel neutralisation and collection of wastes. End at product storage and
handoff of vent gas, heavy residue, MMA-rich purge and saline wastewater to
treatment. No by-product credit. Exclude feed production, central utilities,
final waste disposal and customer use.

- [Aniline](../aniline-1/process.yaml) supplies distilled hydrogenation product.
  Check carryover from drying and distillation.
- [Methanol](../methanol-1/process.yaml) targets Grade AA. Check its water
  specification against acid dilution and recycle accumulation.
- [DME](../dimethyl-ether-1/process.yaml) illustrates alumina dehydration and
  methanol recovery from water. Reassess both with amines present.

## Element check and ideal mass ratios

Using abridged atomic weights (IUPAC 2021, C 12.011, H 1.008, N 14.007,
O 15.999), the following ratios are kg per kg of the named organic product
of each step. They exclude excess alcohol, losses and recycle.

- C6H7N + CH4O → C7H9N + H2O. Per MMA, aniline 93.129/107.156 = 0.8691,
  methanol 32.042/107.156 = 0.2990 and water 18.015/107.156 = 0.1681.
- C7H9N + CH4O → C8H11N + H2O. Per DMA, MMA 107.156/121.183 = 0.8842,
  methanol 32.042/121.183 = 0.2644 and water 18.015/121.183 = 0.1487.
- Net per DMA, aniline 93.129/121.183 = 0.7685, methanol
  2 × 32.042/121.183 = 0.5288 and water 2 × 18.015/121.183 = 0.2973.
- 2 CH4O → C2H6O + H2O. Per DME, methanol 64.084/46.069 = 1.3910
  and water 18.015/46.069 = 0.3910.

## Recovery hypothesis and review gates

Condense the pressure draw and capture light gas for analysis. Recover methanol
by rectification, checking water carryover before recycle. After alcohol removal,
cool and decant if phase tests confirm a split. Strip dissolved organics from
the water. Trial vacuum fractionation of the oil to return aniline and MMA
as a light cut with a purge for ring products. Take DMA ahead of heavies.
The difficult split is MMA from DMA because of their close volatility.
Check whether the crude already meets buyer limits before assuming a polishing
column. Evaluate selective derivatisation as in B only if needed, accounting
for reagent and residue.

Screen NRTL for neutral liquids against measured methanol/water/amine VLE and
LLE tie lines, especially MMA/DMA relative volatility under vacuum. Obtain
vapour pressures, enthalpies, DME solubility and electrolyte speciation for
the acid heel separately. Interaction parameters, kinetics, residence time,
acid lifetime, purge frequency and thermal data are missing. No independent
plant benchmark for yield, steam, cooling water, electricity, fuel or waste
per tonne. Include feed heating, reboilers, condensers, pumps and vacuum
service in a later utility survey.

Review skin and inhalation exposure to aromatic amines and methemoglobinemia
(NIOSH), flammable methanol/DME releases, blocked vapour withdrawal, hot acid
attack and heat of neutralisation. Verify lining, seals, containment and
relief basis before equipment selection.

**Next deliverable** — a block flow diagram with explicit campaign boundaries,
recycle and purge destinations and sampling points for the difficult split.
Human review remains open on route, scale, grade, geography, tier and evidence.
No simulation or 3D release.

[306]: https://github.com/ChemE-as-Code/process-library/issues/306
[174]: https://github.com/ChemE-as-Code/process-library/issues/174
[844]: https://github.com/ChemE-as-Code/process-library/issues/844
[148]: https://github.com/ChemE-as-Code/process-library/issues/148
[1262]: https://github.com/ChemE-as-Code/process-library/issues/1262
[1540]: https://github.com/ChemE-as-Code/process-library/issues/1540
