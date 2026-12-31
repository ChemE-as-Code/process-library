# Dyes, environmental chemistry — indigo carmine

[Issue #1331](https://github.com/ChemE-as-Code/process-library/issues/1331) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).
P3, unreviewed discovery candidate. Priority pending qualification.
Industrial deployment and plant capacity for this route are **OPEN**.

## Product and scope

Select **indigo carmine** (Acid Blue 74, C.I. 73015, CAS 860-22-0),
the disodium salt of indigo-5,5′-disulfonic acid. [Sigma 131164](https://www.sigmaaldrich.com/MH/en/product/sial/131164)
identifies the commercial dye. Target a dry analytical dye meeting the
[Merck 1.04724 specification](https://www.sigmaaldrich.com/specification-sheets/125/099/000000001047240000.pdf),
including at least 80% dye by spectrophotometry. The balance of moisture,
salts and other impurities is **OPEN**. No deliberate dilution is **ASSUMED**.
Release requires testing against the full specification. Neither the supplier's
route nor compliance of the patent solids with this grade is established.

A. Reife, [Dyes, Environmental Chemistry](https://doi.org/10.1002/0471238961.0425051918050906.a01),
*Kirk-Othmer Encyclopedia of Chemical Technology*, online 4 December 2000,
frames the effluent question. Edition and section review remain **OPEN**.
Only public bibliographic and abstract information informs scope.

## From purchased indigo to isolated dye

Use [EP 3 383 956 B1, examples 2 and 4, pp. 7–8](https://data.epo.org/publication-server/rest/v1.2/patents/EP3383956NWB1/document.pdf#page=7).
These are separate laboratory preparations. Linking their intermediate lots
is **ASSUMED**. Purchase all named reagents, solvents and process water.

1. Sulfonate 100 g of [indigo](1042-indigo-dyes.md) with 380 g concentrated
   sulfuric acid at 95–105 °C for two hours. Cool, suspend in 1.5 L acetic
   acid and filter. Wash with 0.1 L acetic acid and 0.8 L ethyl acetate,
   then slurry hot in another 0.45 L ethyl acetate. The authors report
   145 g disulfonic acid solid with at least 90% HPLC area.
2. Dissolve 100 g intermediate in 400 mL water. Neutralise with 19 g NaOH
   in 300 mL water to pH 6.5–9. Add 500 mL acetone to precipitate the
   disodium salt, filter and wash with acetone. Reported isolation gives
   90 g solid with at least 97% HPLC area. Wash volume is **OPEN**.
3. **ASSUMED** finish by drying under vacuum, sieving and releasing bulk
   powder after assay. Drying conditions, residual solvents, dust capture,
   final mass and rejection rate are **OPEN**. Evaluate the additional
   purification in example 5 separately if release fails.

## What the batch data support

The reported solid yields give 1.45 kg intermediate per kg indigo and
0.90 kg isolated salt solid per kg intermediate charged. **ASSUMED** linear
scaling of step 1 to supply step 2 gives 130.5 g isolated solid per 100 g
indigo. At the patent's nominal 0.24 mol acid charge and Merck's 466.36 g/mol
salt formula mass, the step 2 theoretical output is 111.93 g. The apparent
yield is 90/111.93 = 80.4% **ASSUMED** for pure dry materials and one mole
salt per mole acid. HPLC area cannot correct these masses for water or salts.
Assay-corrected yield per batch and consumption per kg released remain **OPEN**.

The following calculated gross charges use **1 kg step 2 isolated solid**
as denominator. They screen streams for sampling. No discharge was measured
in these examples.

| Stream to track | Gross charge on linked basis (ASSUMED) | Boundary disposition |
|---|---:|---|
| Acidic filtrate and washes | 0.380/0.1305 = 2.91 kg concentrated sulfuric acid/kg solid, 1.60/0.1305 = 12.26 L acetic acid/kg solid and 1.25/0.1305 = 9.58 L ethyl acetate/kg solid | Segregate for solvent recovery and residue treatment. Some sulfur enters product. |
| Salt isolation liquor | 0.700/0.090 = 7.78 L water/kg solid and at least 0.500/0.090 = 5.56 L acetone/kg solid | Recover solvent before routing aqueous residue to wastewater treatment. Include washings and cleaning water in sampling. |

**ASSUMED** recovery and treatment occur outside the gate. No co-product
credit or solvent return. Collect dryer condensate with spent solvent,
track uncondensed vapour to air and send discarded filters, captured fines
and rejected solids to waste management. Both intended filter cakes stay
in production. Waste masses, solvent partition, sulfate, colour and chemical
oxygen demand are **OPEN**. Weigh each liquor and cake and assay dissolved
dye and residual solvent before estimating loads. Water charge alone cannot
give wastewater volume.

Upstream indigo synthesis, packaging, dye application and effluent treatment
are excluded. [#958](958-textile-dye-wastewater.md) addresses dyehouse water.
Its treatment performance cannot establish removal from solvent-bearing
manufacturing liquor. [#1193](1193-dyes-general-survey.md) follows formulation
salts in Reactive Black 5 and [#1332](1332-reactive-dyes.md) considers salting
out Reactive Blue 19. Here acetone precipitation makes the solvent split
a priority for closing the manufacturing balance.
