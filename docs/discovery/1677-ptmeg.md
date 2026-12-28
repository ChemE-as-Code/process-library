# Polytetramethylene ether glycol (PTMEG 1000)

Discovery brief for [#1677](https://github.com/ChemE-as-Code/process-library/issues/1677)
under #306 and #174. Propose one linear, hydroxyl-terminated polytetrahydrofuran
grade. No process ID reserved. Maturity and review remain unassessed.

## Routes and overlap

**Direct diol route.** Choose dodecatungstophosphoric acid and water because
reference 1 demonstrates the target grade and separates the liquid acid phase
for retention in the reactor. Acid activation of tetrahydrofuran (THF) gives
an oxonium chain end. Successive THF additions open rings, and water supplies
the terminating hydroxyl functionality. Water also controls chain length
during growth, so recovered monomer moisture counts against the water dose.

In example 1 of reference 1, vigorous mixing under argon at 60 °C for
4 h preceded 100 h of continuous feeding at 250 g THF/h. Water addition held
acid-phase conductivity at 8.3 mS/cm. THF conversion was 8%, hydroxyl-based
molar mass was 1000 g/mol and dispersity was 1.8. The initial hold gives
no continuous residence time. Example 2 changed water inventory and conductivity
and obtained 20% conversion at 1800 g/mol. Using that conversion for grade
1000 would understate the monomer recovery load.

**Diacetate alternative.** Montmorillonite and acetic anhydride give an
ester-ended intermediate (2). Solid catalyst separation avoids the liquid
acid loop, but reaching the same diol boundary requires ester cleavage,
by-product recovery and verification of residual ester ends. Defer that train.

**Library check.** No dedicated PTMEG route appears in `coverage.yaml` or
the process folders. Follow `1-4-butanediol-1` through `thf-1` (#126) to the
THF gate. Reuse its THF/water pressure-swing separation concept subject to
a new feed assay. `polyester-polyols-1` makes an adipate diol by condensation.
Keep this THF homopolymer distinct from broader polyether scope (#1147).
Potential consumers include elastane (#992), thermoplastic polyurethane
(#1164) and prepolymers (#1516). Foam (#1149) needs separate qualification.
`polyurethane-recycling-1` concerns scrap recovery.

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t dry PTMEG 1000, nominal number average 1000 g/mol, two OH ends, packed warm as liquid, packaging mass excluded | Grade (1), **ASSUMED** ideal functionality and delivery state |
| Scale and location | Continuous operation, annual capacity, operating hours and country open. Use site-neutral utility streams | **ASSUMED** scope |
| Feed | Liquid THF from storage, pure for accounting. Specify water, inhibitor, peroxide and colour precursor limits before accepting fresh and recycled feeds | **ASSUMED**, purity sensitivity (2) |
| Other inputs | Metered liquid water, liquid acid-rich catalyst phase, argon, aqueous alkali for trace acid | (1), **ASSUMED** alkali work-up selection |
| Included | Stirred two-liquid reactor and settling zone, retained acid, organic phase neutralisation, vacuum THF/water stripping, salt filtration, final drying, heated storage and filling | (1) example 1 and work-up discussion, **ASSUMED** finishing sequence |
| Recovery | Condense overhead, separate water, return conditioned THF, allow purge. Collect vents, aqueous rejects, spent acid and filter cake at gate | **ASSUMED** |
| Excluded | Feed manufacture, off-site waste treatment, distribution, downstream polymer manufacture and grade transitions | **ASSUMED** |

## Ideal balance per tonne

Use the net end-group balance **n THF + H₂O → HO–(C₄H₈O)ₙ–H**.
With rounded formula masses (**ASSUMED** calculation constants, kg/kmol),
one tonne contains 1 kmol of chains and 2 kmol of OH groups.
The number-average repeat count is (1000 − 18.015) / 72.107 = 13.6184.
Thus 981.985 kg THF and 18.015 kg water enter the chains.
Fresh mass residual = 981.985 + 18.015 − 1000 = **0.000 kg**.
Net water uptake excludes circulating water and neutralisation liquor.

For fractional single-pass conversion X, reactor THF feed is 981.985/X kg
and recycle is 981.985(1 − X)/X kg at **ASSUMED** complete recovery,
unit selectivity and zero purge (100% overall THF utilisation).
If the pass reaches equilibrium, substitute the measured equilibrium conversion
at the reactor composition and temperature. As a sensitivity only, treating
the 8% result (1) as a pass gives 12,274.8125 kg entering and 11,292.8275 kg
returning per tonne. The stripper must therefore handle about 11.3 t of
unreacted THF even before accounting for water. Neither equilibrium nor
plant yield follows from this experiment.

## Evidence needed before simulation

- Measure equilibrium conversion versus temperature and water activity,
  ceiling temperature, pressure range, phase holdup, kinetics and residence
  time. Quantify cyclic oligomers, short chains and losses to the acid phase.
- Calibrate conductivity against hydration and molecular mass. Agree release
  limits for OH number, dispersity, colour, residual THF, water and tungsten.
  Establish catalyst life, makeup, entrainment, base demand and filtration yield.
- **ASSUMED** starting model: fit NRTL to THF/water vapour–liquid data at
  recovery pressures. Check liquid partition independently against acid/polymer
  tie lines and measure THF desorption from viscous PTMEG. Obtain condenser
  recovery, purge composition, vacuum level and stripping duty before estimating
  steam, cooling, agitation and vacuum power per tonne. Direct fuel use is open.
- Verify corrosion compatibility, inerting, flammable vapour containment and
  peroxide management. Investigate overheating and leaks into porous insulation
  for accelerated decomposition releasing THF and CO (3). Establish safe
  storage temperatures and relief loads independently.

**Next deliverable after review:** a block flow diagram with separate acid,
water and THF loops and measured split requirements. The patent provides a
grade benchmark only. Balanced PFD, inventory and 3D work remain deferred.

## Source register

1. [US5395959A](https://patents.google.com/patent/US5395959A/en),
   description of proton donors and upper-phase work-up, examples 1–2 and
   preceding analytical methods. Open patent text read for chemistry, control
   and experimental benchmarks.
2. [US7148318B2](https://patents.google.com/patent/US7148318B2/en),
   polymerisation comparisons following examples 1–3 (discussion of Table 4).
   Open patent excerpt reviewed for the alternative and feed quality only.
3. [Polyoxyalkylenes, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a21_579),
   original edition, §2 pp. 355–358, §3 pp. 359–361, §5 pp. 361–362,
   §§6–7 pp. 362–363. Issue author's reading notes only, no independent
   full-text review. Scope and hazard pointer only.

Patent facts and original calculations only. No reproduction of source text,
tables or figures, no encyclopedia design values and no patent clearance implied.
