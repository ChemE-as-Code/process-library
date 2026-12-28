# Higher vinyl esters — vinyl laurate

Defined discovery brief for [#1539](https://github.com/ChemE-as-Code/process-library/issues/1539)
under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).
Calculation maturity and review are **not assessed**. Tier is open.
`higher-vinyl-esters-1` remains an uncommitted candidate ID. No process or dataset is proposed for publication at this stage.

## Route decision and overlap

Select **liquid-phase acetylene addition to lauric acid over zinc laurate**.
A single straight-chain acid avoids fitting a neo-acid isomer distribution.
US3646077A, Example 1, gives a product-specific benchmark. At 220 °C in a
zinc laurate and acid melt with humidified acetylene, the authors collected
46 g/h ester and 8 g/h acid for 50 g/h acid fed. This short experiment
supports testing gas stripping and condensation. The acid in the condensate
makes the reported yield unsuitable as a once-through conversion.

Palladium-catalysed transvinylation avoids an acetylene loop and can use
library vinyl acetate. It introduces equilibrium constraints, palladium
retention, donor recovery and a separate acetic acid outlet. Direct addition
wins for this brief on experimental evidence and ideal atom economy.
Site acetylene availability and a use for recovered acetic acid could reverse the choice.

The coverage.yaml and process.yaml checks found no matching higher ester route.
Using the tracker scopes supplied in #1539, the interfaces are as follows.

- `acetylene-1` supplies gas from natural gas partial oxidation and NMP recovery. Verify solvent carryover before connecting.
- `vinyl-acetate-1` (#479) makes the alternative donor by ethylene acetoxylation. Its gas recycle and distillation are useful operation types. #1165 covers vinyl ester resins, outside monomer production.
- `pivalic-acid-1` covers isobutene Koch chemistry only. Neodecanoic and neononanoic acids remain upstream gaps under #895. For a vinyl neodecanoate variant represent the acid isomer mixture as C10H20O pending an assay.
- `2-ethylhexanoic-acid-1` starts from n-butanal and supplies the conceptual acid route for vinyl 2-ethylhexanoate. `2-ethylhexanol-1` is an alcohol neighbour. Vinyl neononanoate, pivalate and propionate also remain variants.

## ASSUMED basis and battery limits

Screen a European site at 10,000 t/year contained ester. Receive molten
pure lauric acid and gaseous acetylene counted on a dry pure-component basis.
Actual water, other fatty acids, gas impurities and delivery conditions are open.
Deliver distilled liquid vinyl laurate at least 99 wt% ester, with hydroquinone
as a provisional inhibitor. Dose, compatibility, residual acid, water and
zinc limits need customer and stability data.

Include gas dilution and humidification, melt reaction and stripping,
condensation, gas disengagement, gas purge and recirculation. Route condensate
through water removal and vacuum fractionation, return recovered acid,
bleed heavies and stabilise product for storage. Include catalyst makeup
and residue withdrawal. Stop at product handoff and waste and vent treatment
headers. Exclude upstream feed production, central utilities, final waste
treatment and copolymerisation.

## Calculated balance per tonne of contained ester

Direct addition is C12H24O2 + C2H2 → C14H26O2.
Use ASSUMED rounded atomic masses C = 12, H = 1 and O = 16.
The ideal acid and gas requirements in kg are 1000 × 200/226 and
1000 × 26/226. All mass entries below are calculated in kg.

**ASSUMED recycle case.** Convert half of each reactor feed component
per pass. Recover 95% of reacted acid equivalents as saleable monomer.
Assign the rest to addition polymer with repeat unit C14H26O2 and purge
all of it. This proxy conserves atoms without predicting residue chemistry.
Return all unreacted acid and purge 5% of unreacted gas before recycle.
Thus each reacted mass equals its ideal requirement divided by 0.95,
each reactor inlet is twice the reacted mass and fresh gas replaces both
reaction and purge. Overall fresh acid conversion is 100% and fresh gas
conversion is 1/1.05 or 95.24%. Selectivity on consumed reactants remains 95%.

| Stream or external check | Ideal complete addition | Recycle case |
|---|---:|---:|
| Fresh acid | 884.956 | 931.532 |
| Fresh acetylene | 115.044 | 127.154 |
| Internal acid return | 0 | 931.532 |
| Internal acetylene return | 0 | 115.044 |
| Ester out | 1000 | 1000 |
| Acetylene in purge | 0 | 6.055 |
| Heavy organic purge | 0 | 52.632 |
| Mass in = out | 1000 | 1058.687 |
| Carbon in = out | 743.363 | 788.076 |
| Oxygen in = out | 141.593 | 149.045 |

Before rounding, mass, C and O residuals are zero in both cases.
For example carbon enters as 144/200 of fresh acid plus 24/26 of fresh gas
and leaves as 168/226 of ester plus polymer combined and 24/26 of purged gas.
All acid oxygen follows ester and polymer. This check covers reacting components
only. Diluent, water, catalyst, inhibitor and trace impurities require separate balances.

For transvinylation, C12H24O2 + C4H6O2 ⇌ C14H26O2 + C2H4O2.
At ideal recovery the same 884.956 kg acid takes 380.531 kg vinyl acetate
and releases **265.487 kg acetic acid** (1000 × 60/226) per tonne of ester.

## Risks and simulation gaps

Acetylene can decompose without oxygen. Require a validated dilution strategy
and pressure limits for feed, recycle and credible upsets before equipment
selection. No safe envelope follows from the patent. Assess decomposition
isolation, materials compatibility and purge disposal. Ester polymerisation
could foul hot surfaces or cause runaway during vacuum finishing or storage.
Obtain calorimetry and inhibition tests. Characterise zinc-bearing bottoms
for metal recovery or controlled disposal.

The weakest numbers are gas conversion, purge fraction and polymer loss.
Measure gas uptake and off-gas composition, acid entrainment, residue assay
and catalyst lifetime over sustained recycle. Establish kinetics, residence
time and a reviewed temperature and pressure range. Screen NRTL for liquid
nonideality with acid vapour association and Henry's law for acetylene.
Obtain solubility, water phase split and vacuum VLE data before setting
column cuts. Quantify steam or hot oil for melting and reboiling, cooling
for reaction and condensation, power for circulation and vacuum, and any
fuel for vent treatment. Specific duties remain unknown.

## Evidence and disposition

Public passages read for this brief, used for facts only.

- [US3646077A](https://patents.google.com/patent/US3646077A/en), summary and Examples 1–2, continuous melt experiments and condensate benchmark.
- [US20140343310A1](https://patents.google.com/patent/US20140343310A1/en), description of palladium ligands, donor choice, lauric acid scope and reactant recycle. No laurate performance assumed from this source.
- [US2066075A](https://patents.google.com/patent/US2066075A/en), Example 2, nitrogen dilution precedent with palmitic acid.
- [HSE HSG139](https://books.hse.gov.uk/gempdf/hsg139.pdf), hazard discussion on acetylene decomposition, general compressed-gas context only.

Ullmann leads from #1539 and its comment, **not independently accessed**.
[Vinyl Esters](https://doi.org/10.1002/14356007.a27_419.pub2), pub2,
§2.1.2 p. 2 and §3 pp. 13–14 covers route context.
[Carboxylic Acids, Aliphatic](https://doi.org/10.1002/14356007.a05_235.pub2),
pub2, §4.2.2 pp. 6–7, §7.7 p. 11 and §8.4 p. 14 concerns upstream neo acids.
Citations only. No encyclopedia values or third-party text, tables or figures reused.

**Next deliverable — one block flow diagram** for the selected route showing
the gas and acid loops, water outlet and residue bleed. Tracker reconciliation,
brief acceptance and Project updates remain open for maintainers. No automatic progression to 3D.
