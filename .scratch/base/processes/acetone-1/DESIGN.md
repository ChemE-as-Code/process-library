# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Issue: ChemE-as-Code/process-library#132. Run of 2026-10-28 (concept: design basis to
balanced PFD and a preliminary gate-to-gate LCI). Starting library commit 11d50ef,
cheme-as-code 0.8.0 (pyDEXPI 2.1.0, Python 3.15). Designed independently from open sources;
no published flowsheet or stream table was copied.

## Route and boundary memo

**Route.** Cumene hydroperoxide (Hock) process: cumene + O2 -> cumene hydroperoxide (CHP);
CHP -> phenol + acetone over an acid. It is the route most used worldwide and the one
predominant in Europe (LVOC BREF 8.2.1); acetone is a fixed co-product (about 0.62 t per t
phenol). Rejected for this case: acetone from isopropanol dehydrogenation (issue #132 proposes
it as a separate case; it has no phenol co-product and needs its own boundary) and the
phenol routes without acetone (toluene via benzoic acid, benzene direct oxidation, coal tar;
LVOC BREF 8.2.1: not, or no longer, commercial in Europe).

**Boundary.** From fresh cumene, air, hydrogen, sulfuric acid, caustic soda and wash water at
the battery limit to acetone, phenol, tar, aqueous effluent and vents at the battery limit.
Outside: cumene production (benzene alkylation; a boundary feed, D-001), hydrogen production
(library `hydrogen-1` could supply it), caustic (`chlor-alkali-1`), sulfuric acid
(`sulfuric-acid-1`), storage, the site boilers, cooling tower, waste water treatment and the
furnace that burns the tar. Utilities cross the boundary as energy streams.

```
 cumene ─┐   ┌────────── recycle cumene (CONC, A101, HYD) ─────────────┐
 air ────┴─> OXI: compressor, oxidisers, spent-air recovery ─> vent    │
              │ oxidate 25 % CHP                                       │
              v                                                        │
            CONC: vacuum flash to 80 % CHP ─> cumene ──────────────────┤
              │                                                        │
 H2SO4, NaOH, water ─> CLV: cleavage, neutraliser, decanter ─> brine   │
              │ organic                                                │
              v                                                        │
            FRAC: crude acetone, acetone, cumene/AMS, phenol columns   │
              ├─> acetone   ├─> phenol   ├─> tar   ├─> water           │
              └─> cumene/AMS ─> HYD: Pd hydrogenation (+H2) ─> cumene ─┘
```

## Source register

| # | source | locator | read | reuse | used for |
|---|---|---|---|---|---|
| S1 | EU JRC (2017) LVOC BREF, EUR 28882 EN, [PDF](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/JRC109279_LVOC_Bref.pdf) | ch. 8 Phenol, pp. 395-411: 8.2.2.1 (oxidation 80-120 C, atmospheric to ~700 kPa, 4-20 h, DMBA/ACP/methanol side products, dry oxidation), 8.2.2.2 (CHP 17-30 % to 65-85 %, vacuum), 8.2.2.3 (sulfuric acid, two-step cleavage, neutralisation), 8.2.2.4 (fixed-bed AMS hydrogenation, excess H2 recycled), 8.3.1.1 (spent air 1 000-1 500 Nm3/t, 35 mg C/Nm3 after adsorbers, methane 100-400 mg/Nm3), 8.3.1.3-4 (vents 10-15 Nm3/t; H2 vent 0.8-1.2 Nm3/t), 8.3.1.6 (fugitive 0.02-0.06 kg/t), 8.3.2.2 (phenol 1-2 % in neutralisation effluent), 8.3.3 (cumene 1.31-1.38 t/t), Table 8.5 (steam 1.9 t/t at 18 bar plus 0.4-0.9 t/t at 5 bar, 190 kWh/t; second data set 6.32 t/t, 326 kWh/t), 8.3.5 (total water use 1-4 t/t, including cooling-water make-up; not a waste water volume), 8.3.6 (tar 20-200 kg/t, burned or cracked) | full chapter read | EU Commission reuse policy (Decision 2011/833/EU): reuse with attribution; facts only used, nothing copied | conditions, ranges, utilities, emissions |
| S2 | Speight (2002) Chemical Process and Design Handbook, Part 2, via skill `tech-petchem-styrene-and-phenol` | table "Phenol: 1.31 t cumene per t phenol, 0.616 t acetone" | skill summary only | fact | cross-check of yields |
| S3 | US 5,245,090 A (1993-09-14; DeCaria and Schutz, Aristech Chemical), Two-stage cleavage of cumene hydroperoxide, [Google Patents](https://patents.google.com/patent/US5245090A/en) | description and claims: cleavage feed from cumene oxidation about 83-89 % CHP; first stage 150-190 F (about 66-88 C; conventional single-stage cleavage 170-190 F at 20-40 meq H+ per litre) with about 25-250 ppm sulfuric acid (claim 12: about 30-50 ppm); "the unreacted CHP quickly decomposes"; a second stage (Pd hydrogenation on an acidic support) gives "essentially complete decomposition of the residual CHP" and hydrogenates AMS to cumene. No oxidation conditions | full page text via fetch (audit 2026-11-19), no column numbers | patent text: facts only | D-005 support; D-007 pointer |
| S4 | The `chemicals` 1.5.2 package of core's environment (open-source, MIT; the version core pins), through `cheme chemistry thermo`: ideal-gas formation enthalpies by its default method per component, that is its packaged CRC Handbook table `heat_capacity.CRC_standard_data` (cumene 4.0, cumene hydroperoxide -78.4, phenol -96.4 kJ/mol; from the CRC Handbook of Chemistry and Physics, 2014 edition as chemicals cites it; a licensed book, not read here), its Active Thermochemical Tables 1.112 data (`ATCT_G`: acetone -216.07, CO2 -393.47, water -241.82 kJ/mol) and its NIST WebBook data (`WEBBOOK`: alpha-methylstyrene 118.3 kJ/mol) | per component: process/reactions.yaml, scripts/balance.py, D-014 and the LHVs in lca/lca.yaml (allocation comment) | package queried; the underlying works not read | open-source package queried; single values, facts only; not open data (library ADR 0037) | reaction heats, LHV |
| S6 | US 8,975,444 B2, Cumene oxidation, [Google Patents](https://patents.google.com/patent/US8975444) | Description of Related Art (typical total oxidation selectivity 92-94 %); Detailed Description (CHP at the last oxidiser outlet 22-32 %, preferred 24-28 %; 90-115 C, preferred 95-110 C; 0-10 barg) | page text via fetch, sections located, no column numbers | patent text: facts only | D-003, D-004 |
| S5 | Ullmann's: Acetone (Weber, Pompetzki, Bonmann, Weber 2014, doi 10.1002/14356007.a01_079.pub4), Phenol (Weber, Weber, Kleine-Boymann 2004) | not opened (licensed); cited by S1 | not read | - | lead only |

## D-001 Cumene is a boundary feed (2026-10-28)
Decision: no cumene unit in the boundary; pure cumene at 400 kPa(a), 313 K.
Reason: the case notes say so; the library may later model cumene from benzene and propylene.
Assumptions: pure cumene (the real feed carries up to 0.001 wt% benzene, S1 8.3.1.1).

## D-002 Capacity 200 kt/a phenol, 8000 h/a (2026-10-28)
Decision: 25 000 kg/h phenol; acetone (15 718 kg/h) follows. ASSUMED.
Reason: within the 185-680 kt/a of the EU plants listed in S1 Table 8.1; a mid-size train. No
client figure. The LCI is per kg and nearly independent of scale at this stage.

## D-003 Dry oxidation with air, 500 kPa(a), spent air 5 mol% O2 (2026-10-28)
Decision: oxidisers lumped as R101 (bubble columns in series); air compressed to 600 kPa(a);
dry air (Ar counted as N2, humidity ignored); spent air 5 mol% O2 on a dry, organics-free basis
and 2 mol% cumene vapour before recovery. ASSUMED within S1 8.2.2.1 (80-120 C, up to about
700 kPa; O2 kept low for safety, monitored, S1 8.2.2.1/8.3.1.1).
Check: air 37 279 Nm3/h, spent air 1 240 Nm3/t phenol, inside S1's 1 000-1 500 Nm3/t.

## D-004 Oxidation model: conversion with selectivities (2026-10-28)
Decision: conversion reactor; per kmol cumene converted 0.94 CHP, 0.05 DMBA, 0.01 acetophenone
(+ methanol); conversion per pass 0.2174, which gives 25 wt% CHP in the oxidate. ASSUMED.
Reason: no open kinetic data were read. The total CHP selectivity 0.94 is at the top of the
typical 92-94 % (molar, CHP against acetophenone, DMBA and dicumyl peroxide) stated in S6, and
the 25 wt% CHP outlet is inside S6's 22-32 % (preferred 24-28 %); the 0.05/0.01 split of the
rest between DMBA and acetophenone is ASSUMED. The selectivities are chosen so that the overall
cumene use (1.330 t/t phenol) and tar (47 kg/t) fall inside S1's ranges (1.31-1.38 t/t;
20-200 kg/t). The CHP level is inside S1's 17-30 %. A sourced range check,
not a predictive model; organic acids, formic acid and methyl hydroperoxide are not modelled.

## D-005 Cleavage model (2026-10-28)
Decision: CHP fully cleaved (S3: CHP quickly decomposes, and decomposition is essentially complete after its second stage); DMBA 75 % dehydrated to AMS,
25 % reacting with phenol to cumylphenol, the surrogate of all heavies (AMS dimers,
cumylphenols). Two-step cleavage lumped into R301. Acetone recycle for dilution and the water
added in the second step (S1 8.3.2.2) are not modelled. ASSUMED split.

## D-006 CHP concentration to 80 wt% (2026-10-28)
Decision: one lumped vacuum step E201 (pre-flash drum, flash column, vaporisers; S1 8.2.2.2)
concentrating to 80 wt% CHP (S1: 65-85 %). The recycled cumene is pure; methanol stays with
the concentrate. ASSUMED. Vacuum by liquid-ring/dry pumps (power), not steam ejectors (which
would add effluent, S1 8.3.2.2).

## D-007 Acid, caustic and wash water (2026-10-28)
Decision: 102 kg/h 98 wt% H2SO4 (about 0.2 wt% of the concentrate), ASSUMED: S1 8.2.2.3
supports a sulfuric acid catalyst but gives no loading. S3 is a pointer only, not the basis
of the value: it puts conventional single-stage cleavage at 20-40 meq H+ per litre of reaction
volume (about 0.1-0.2 wt% H2SO4 at about 1 kg/L, own conversion) and its own first stage at
about 25-250 ppm sulfuric acid. (An earlier "0.01-5 wt%" attributed to S3 is not in the
patent; audit 2026-11-19.) The acid is neutralised with stoichiometric 50 wt% NaOH; 1 000 kg/h wash water keeps
Na2SO4 near 11 wt% in the brine. ASSUMED. Neutralisation with sodium phenate or ion exchange
resins (S1 8.2.2.3) not modelled; caustic washing of the recycled cumene not modelled.

## D-008 Decanter, hydrogenation (2026-10-28)
Decision: the decanter brine carries all the salt, the acid/caustic/neutralisation/wash water,
1.5 wt% phenol (S1 8.3.2.2: 1-2 %) and 1.0 wt% acetone (ASSUMED). No phenol recovery unit in
the boundary (the effluent goes to site treatment with its phenol). AMS fully hydrogenated on
Pd (S1 8.2.2.4) with a hydrogen vent of 1 Nm3/t phenol (S1 8.3.1.4); excess hydrogen recycle
internal to R501, not drawn.

## D-009 Fractionation and products (2026-10-28)
Decision: four columns: C401 crude acetone (acetone, water, methanol overhead), C402 acetone
finishing (99.7 wt% acetone, 0.3 wt% water; bottoms water and methanol with 0.5 wt%
acetone), C403 cumene/AMS cut, C404 phenol (crude phenol and finishing lumped; phenol 100 %
in the model; tar with 5 wt% phenol). Sharp splits otherwise. ASSUMED. Aldehyde caustic
treatment, mesityl oxide, 2-methylbenzofuran and the phenol purification resins are not
modelled. Result: product acetone 0.629 t/t phenol, or 0.627 t pure acetone per t, against
S2's 0.616. This is **above the stoichiometric ratio of 0.617 t/t** (58.08/94.11), because
phenol carries losses (cumylphenol, tar, brine) while acetone loses only 15 kg/h (brine and
C402 bottoms). Real plants also lose acetone to mesityl oxide, diacetone alcohol,
hydroxyacetone and the vents, and none of these is modelled. The functional unit is 1 kg
acetone, so the per-kg burdens are understated by about 1-2 %. This stays open with I-05,
where the acetone side reactions should come with a sourced loss.

## D-010 Spent-air recovery (2026-10-28)
Decision: A101 lumps the condensers and activated carbon adsorbers; cumene recovered to the
oxidiser feed; residual VOC 35 mg C/Nm3 counted as cumene (S1 8.3.1.1, adsorber outlet
without a thermal oxidiser). No RTO modelled (open item I-04).

## D-011 Utilities from the BREF plant data (2026-10-28)
Decision: steam and power totals from S1 Table 8.5 (first data set): MP steam 1.9 t/t at 18
bar (25 228 kW at 1 912 kJ/kg latent heat), LP steam 0.65 t/t at 5 bar (midpoint of 0.4-0.9;
9 515 kW at 2 108 kJ/kg), power 190 kWh/t (4 750 kW). Air compressor 2 716 kW (isothermal
101.3 to 600 kPa(a), isothermal efficiency 0.75, ASSUMED); the rest of the power split
ASSUMED between the concentration (1 000 kW) and fractionation (1 034 kW) vacuum systems. Steam
split between the four columns ASSUMED. Cooling water: each condenser rejects its reboiler
duty (ASSUMED). The oxidation, cleavage and hydrogenation heats are calculated from ideal-gas
formation enthalpies (S4; gas basis, screening), and the compression heat goes into the
oxidiser coolers. Neutralisation is about 57 kJ per mol water (ASSUMED). The spent-air
condensers Q10 (1 260 kW) are a hand estimate, recorded on the stream: gas sensible heat plus
cumene condensing. The first value, 330 kW, counted only the condensing (review
2026-10-28#3).
Known bias of the reaction heats: CHP formation uses the gas-basis -82.4 kJ/mol, while
liquid-phase heats of cumene oxidation in the literature are about -115 to -120 kJ/mol (from
the review; not yet sourced here). OX_DMBA and OX_ACP carry no heat: they are omitted, not
zero. Q09 (oxidiser cooling) is therefore probably understated by about 30 %. The heats keep
`provenance: given` in reactions.yaml because the schema allows only given or assumed; their
`source` says they were calculated from formation enthalpies.
Total to cooling water 62 833 kW against 63 607 kW in (steam, power, reaction heats). This
is a consistency check, not an independent closure. The condensers are set equal to their
own steam input, so most of the agreement holds by construction. Only the reaction heats,
the compression and Q10 are compared, and the bias above sits inside them.
Rejected: S1's second data set (6.32 t/t steam, 326 kWh/t), which is a less integrated plant;
the spread is the main uncertainty of the utility inventory.
Gated: an enthalpy balance by cheme needs a property package for the polar
cumene/CHP/phenol/acetone/water system (no package covers it, D-012; the fractionation is
simulated with Peng-Robinson as a substitute since D-017, with the weak spots stated there).

## D-012 Property method: none qualified (2026-10-28; fractionation simulated with Peng-Robinson since D-017)
`property_method` stays a placeholder. The benchmarked packages (air-pr-chemsep,
syngas-pr-vapor) do not cover these components; a polar activity-coefficient benchmark is
open work under core's property-package qualification (issue #132 comment). No `props --fill`, no `simulate`: temperatures
and pressures on the streams are assumed, the separators are specified. Phenol-water,
acetone-water and the cumene/phenol/AMS azeotropes need NRTL/UNIQUAC with sourced binary
parameters before any column is designed.

## D-013 Lists at concept (2026-10-28)
One equipment tag per PFD step; trains, spares, reboilers and condensers are not split out.
No line list yet (no P&IDs). The template DEXPI sheet was not created; no P&ID in scope.

## D-014 LCI: foreground only, mass allocation (2026-10-28)
Decision: functional unit 1 kg acetone (S20, 99.7 wt%) at the gate; mass allocation between
acetone and phenol (acetone share 0.386), energy (LHV, gas basis: acetone 29.0, phenol 31.8
MJ/kg) as a comparison. The tar is a production residue burned with heat recovery outside the
boundary: a waste under cut-off, not a co-product. Every background `missing:` with the
activity it should connect to (lca/lca.yaml); no factor, no licensed value. Proposal for the
LCA practitioner to confirm; economic allocation needs prices (acetone's are volatile, S1 8.1).

## D-015 LCI exclusions (2026-10-28)
Fugitive VOC (S1: 0.02-0.06 kg/t phenol) not estimated until the P&ID component counts exist;
storage outside the boundary; tar combustion belongs to its treatment; vacuum/fractionation
vents and the oxidiser off-gas methane not in the flowsheet (I-04). Construction, catalysts
(Pd, activated carbon replacement) and transport not included.

## D-016 Aqueous effluent is a lower bound (2026-10-28)
The modelled aqueous effluent product:WW (brine S16 plus C402 bottoms S21) is 1 603 kg/h,
which is 64 kg/t phenol or 0.039 kg per kg acetone. Process water in is 40 kg/t. The S1
register gives 1-4 t/t phenol from 8.3.5, but S1 states it as "total water usage ...
including cooling water make-up": a water use, not a waste water volume, and S1 gives no waste
water volume per tonne of phenol (8.3.2). It is therefore no like-for-like check on WW (the
cooling-tower make-up belongs to the utility backgrounds, below) and at most a loose upper
bracket; it is not used as a value. The missing process water is known by stream:
- the water and acetone recycle to cleavage (D-005, S1 8.3.2.2);
- the cumene caustic wash (D-007);
- the phenol recovery extraction and the aldehyde treatment (I-05);
- the vacuum systems, which add effluent only if steam ejectors are used (D-006 chose
  pumps);
- cooling-tower blowdown and steam condensate losses, which belong to the utility
  backgrounds and not to WW.
Decision: no effluent allowance is added. A number without a source would only look
precise. Instead, the WW quantity is flagged as a lower bound in the `product:WW` source
in lca/lca.yaml. Once a WW background is mapped, its burden will be understated until
I-05 adds these streams or a sourced allowance replaces them (I-11). (Audit 2026-11-19: the
water-use reading of 8.3.5 replaces this entry's earlier "15 to 60 times more", which compared
unlike quantities.)

## D-017 DWSIM as the primary simulator for the fractionation (2026-12-16)
Decision: `cheme process simulate` (DWSIM 9.0.5, ADR 0110/0113) runs the fractionation block FRAC
from its feed S17 on; its stream values and the reboiler/condenser duties of C401 and C403 are
`calculated`, `validation.status` stays `unreviewed`. Files: process/simulation.yaml,
process/simulation-run.json.
Package: Peng-Robinson (a recorded substitution, `method_selection.substitution`). The
selection for this mixture (polar, water with hydrocarbons so a second liquid is possible, no
sourced binary parameters) points to an activity-coefficient model. NRTL is refused by cheme
for this component set: acetophenone and 2-phenyl-2-propanol are not in DWSIM's compound
database and run only as user-defined compounds (constants from `chemicals`, Joback heat
capacity for acetophenone: estimated, not data), which core allows with cubic equations of
state only. Cumene hydroperoxide, 4-cumylphenol and alpha-methylstyrene are in the database.
Known weak spots (ADR 0113: Peng-Robinson is not qualified for this system): (1) acetone/water/
methanol: the shortcut column gave a negative minimum reflux ratio and negative stages, and
a rigorous trial column left the water in the distillate, so the package does not describe
this system; (2) phenol/acetophenone: the shortcut gives a minimum reflux ratio of 7.8 and 127
stages at 1.3 times that for 0.05 mol% acetophenone in the phenol, and a reboiler duty of 41 MW
against 6.2 MW in the BREF allocation; a result of the package and the estimated acetophenone
vapour pressure, not evidence about the plant; (3) cumene/AMS/phenol azeotropes and water-
hydrocarbon liquid-liquid splits are not represented (VLE only).
Scope: C401 (crude acetone, keys water/cumene, reflux 0.5 as a practical floor above the
Underwood minimum of 0.06) and C403 (cumene/AMS cut, keys AMS/phenol at 100 ppm mole each,
reflux 6.3 = 1.3 times the minimum of 4.81, 59 stages) are shortcut columns at ASSUMED
pressures (150/180 kPa(a); 20/30 kPa(a)). C402 and C404 are specified splits in DWSIM
(component separators with the recoveries of the earlier balance, `basis: specified`), so
their duties Q06, Q08, Q14 and Q16 stay the BREF-anchored shares of D-011. Excluded from the
simulation and kept on `cheme process propagate` or the hand split: oxidation OXI (air, bubble
columns, spent air; cumene recycle drum at vacuum and pressure levels need pumps the flowsheet
does not have), CONC (vacuum flash of a thermally labile peroxide), the cleavage and
neutralisation CLV (sulfuric acid, caustic and sodium sulfate: electrolytes, refused by the
route), HYD (conversion and flash with a hydrogen feed at 2000 kPa(a); nothing to
simulate) and VP404 (power only). The feed S17 and its T/P (333.15 K, 250 kPa(a), both
ASSUMED) is the boundary of the simulated part; S17 itself is still the hand split of
scripts/balance.py (D-008), so the neutralised organic is not connected to the CONC/CLV
calculation. To keep column keys single the phenol column's vacuum power Q03 now sits on a
power-only step VP404 (no material stream) instead of on C404.
Product conditions and purity: see D-018.
Differences against the earlier balance (the nine streams S18-S25 and Q05, Q07, Q13, Q15 were
`assumed` values of scripts/balance.py and are now calculated): acetone product 15 717 kg/h
(99.7 wt%, was 15 718; water 0.30 wt%), phenol 24 999.7 kg/h (was 25 000, the capacity; it is
now a result), tar 1 166 kg/h (same), cumene/AMS cut S22 9 149 kg/h (was 9 155), effluent product:WW 1 606 kg/h (was 1 603, D-016). The
differences are small because the keys and the C402/C404 recoveries restate the earlier
split. New in the result: the product phenol carries 100 ppm mole AMS and the cumene/AMS cut
100 ppm mole phenol (the trace specs above).
Duties: C401 reboiler 8.5 MW, condenser 3.5 MW (balance allocation 8.0 MW); C403 reboiler
4.9 MW, condenser 6.3 MW (5.0 MW). MP steam over the four columns is 25.65 MW (1.93 t/t
phenol) against 25.2 MW from the BREF Table 8.5 data of D-011 (+1.7 %); cooling water return
60.9 MW against 62.8 MW. The LCI per kg acetone: MP steam 0.630 against 0.620 kWh, cooling
water 1.496 against 1.543 kWh.
Why the new LCI values are not just different: C401 and C403 duties now come from a column
calculation on the feed S17 (heat and material balance of the shortcut model, with ASSUMED
pressures and reflux ratios), where the old values were shares of one plant's BREF total
allocated by hand, and the cooling water now follows the calculated condenser duties instead of
being set equal to the reboilers. That is better grounded in the sense of traceable to a
calculation, not in the sense of more accurate: C402 and C404 (about half of the steam) keep the
BREF-anchored shares, and the calculation rests on Peng-Robinson (below). The 1.7 % agreement
of the MP steam total with BREF is a plausibility check on the allocation, not a validation:
the reflux ratios are ASSUMED, a different but equally defensible reflux (for example 0.8
instead of 0.5 for C401) moves the total by several percent, and one BREF data set (the
other has 6.32 t/t) is the only reference. DWSIM reports the energy balance of the simulated part closed; the specified
splits carry a stated residual of 1.2 MW (C402 -2.4 MW, C404 +3.6 MW).
Differences, by source (ADR 0113; there is no second simulator for this plant, so the
comparison is simulation against the earlier hand balance and against the BREF data):
- Model choice, C401 (critical: sets the steam and the column size): reboiler 8.5 MW calculated
  (shortcut, reflux 0.5 ASSUMED) against 8.0 MW hand allocation (+6 %). Settled by a rigorous
  column with a sourced reflux; open.
- Model choice, C403 (critical): reboiler 4.9 MW at 59 stages (shortcut, 1.3 times Rmin) against
  5.0 MW hand allocation; the stage count has no earlier value. Open; a rigorous column is the
  next step.
- Property data, C402 (critical, open): shortcut gives a negative minimum reflux ratio, the
  rigorous trial leaves water in the distillate; no usable value, duty kept at the hand 6.0 MW.
  Needs fitted acetone/water/methanol binary parameters (NRTL or UNIQUAC with data) or a
  package that DWSIM can run with acetophenone.
- Property data, C404 (critical, open): 41 MW reboiler, Rmin 7.8, 127 stages calculated against
  6.2 MW hand allocation (factor 6.6); acetophenone vapour pressure is a Landolt-Bornstein
  Antoine fit by `chemicals` and its heat capacity a Joback estimate, kij are 0. Duty kept at
  the hand value; the plant is therefore not final while this is open.
- Model choice, S17 (not critical for the simulated units): the neutralised organic is the
  hand split of D-008, not connected to the CONC/CLV calculation.
- Convention: the component separator's outlet state (the inlet T/P) is not a physical
  result; replaced by the cooler and pump above, recorded once. The 0.1 K excess over 333.15 K
  is the pump heat.
Critical units judged for this plant: C401, C402, C403, C404 (steam and CW duties, column
sizes), E201 (not simulated), R101 (not simulated).
Not claimed: any column design (stage counts of the shortcut are minimum-stage estimates with
Peng-Robinson), the oxidation/concentration/cleavage energy balances (Q09, Q11, Q12 stay the
D-011 estimates), the liquid-liquid decanter behaviour.

## D-018 Product coolers and pumps; what the product purity means (2026-12-16)
Decision 1, coolers and pumps. A specified split (component separator) returns its inlet
temperature and pressure, which would have published the phenol at 416 K and 30 kPa(a) and the
acetone at 341 K and 150 kPa(a). The design basis (process/design-basis.yaml) delivers acetone
at 313.15 K and 300 kPa(a) and phenol at 333.15 K and 300 kPa(a), and the columns run at 150
and 30 kPa(a) (C402, C404 condenser pressures, D-017): a column at 30 kPa discharging to storage
at 300 kPa needs a pump, and a hot product needs a cooler, so the design basis supports both.
The flowsheet has a cooler and a pump behind each column (E406/P406 acetone, E405/P405
phenol; streams S31-S34), outlet specs `given` from the design basis, cooler first so the pump
sees a liquid. Products: S20 313.2 K / 300 kPa(a), S24 333.3 K / 300 kPa(a); the 0.1 K above the
target is pump heat. Pump powers (Q22 1.3 kW, Q21 2.8 kW, calculated) are booked on the POWER terminal; they also lie inside the BREF power total (Q01-Q03), so the 4 kW is a negligible double count.
Decision 2, the phenol cooler duty (4.7 MW, DWSIM). The column outlet S33 (C404.top) carries
the state of C404's inlet, which is C403's bottoms at its bubble point (416 K, 30 kPa(a)), and is a
vapour in the package, so
the duty is latent plus sensible heat. Latent: 526.5 kJ/kg (`chemicals`, phenol at 416 K) x
25 000 kg/h = 3 657 kW; this is condensing the product, which the column condenser does. The
remaining 1 063 kW is sensible heat, 416 K to 333.15 K (mean 1.84 kJ/kg K, as the package
has it; a liquid phenol heat capacity of 2.2 to 2.4 kJ/kg K, the literature range the
reviewer quoted and which I did not look up myself, would give 1.3 to 1.4 MW, 0.2 to 0.3 MW
more, under 0.5 % of the 61 MW of cooling water; the figure stands on the package's
own value, which is also the one the 4 720 kW duty is made of, and the difference is
open and recorded in the design basis). The condenser Q16 was equal to the reboiler (6 228 kW, D-011), so it already held the
product's condensing heat. The flowsheet now books the whole 4 720 kW in Q19 (calculated) and
reduces Q16 to 2 571 kW (6 228 - 3 657, assumed: reflux only). Net effect on cooling water:
+1.06 MW (4 720 + 2 571 - 6 228). Assumes S33 is all vapour; if part were liquid the latent share
would be smaller and the sensible share (and the net addition) larger, so +1.06 MW is a lower
bound.
Decision 3, purity. The simulated product compositions are NOT predictions of a separation and
must not be read as a product specification or as evidence that the design meets one. C402 and
C404 are specified splits and C401/C403 are shortcut columns with ASSUMED trace specs (D-017).
In S24 the only impurity of size is the 100 ppm mole AMS from the C403 trace spec; the other
components (cumene 3e-12, methanol, acetone, water 1e-45 to 1e-53 mole fraction) are numerical
floor values of the splits, not trace analyses. Values below about 1e-6 mole fraction
in any simulated stream of this plant are numerical noise (1 ppm is below what the
unfitted Peng-Robinson model and the ASSUMED splits resolve) and carry no information. A real
phenol product is sold against a specification of roughly 99.9 to 99.99 wt% with measurable
cumene, AMS, water and carbonyl impurities (mesityl oxide, hydroxyacetone, 2-methylbenzofuran
are named in D-009 as not modelled); that specification was not read for this study (D-009: S1 gives none), and
this entry does not demonstrate it. About the specs: the C403 AMS trace was set to 100 ppm
mole at first, tightened to 10 ppm in a correction round, and put back to 100 ppm after review,
because the tighter value had no source either and raised C403's minimum reflux and the
published Q07; the final values are the first-choice ASSUMED traces, none of them sourced, and
none was chosen to improve a figure.
Decision 4, asymmetry with C402. C404's residual (-3.56 MW) was fixed by moving the
product's condensing heat to Q19 because the artefact there was physical: a vapour product
whose heat nobody had booked. C402's residual (+2.38 MW, enthalpy out minus in of its specified
split) stays unbooked: the acetone leaves C402 as a liquid at its bubble point, so E406 carries
only 0.27 MW of sensible cooling, and C402's reboiler and condenser (Q06, Q14, 6 MW each) are the
hand allocation of D-011, not a calculation; the residual is a bookkeeping number of the split,
not a duty (cheme says the same, `sim-energy-stated`).
Decision 5, what the LCI pedigree means. lca/dataset.yaml is generated (`cheme assess lca
--write`, header: do not edit); the `purity` of product:PHENOL (0.999897 mole basis) and the
pedigree rule "simulated, design maturity concept" (reliability 3, was 4 with "assumed") are
core's automatic consequences of the stream values being calculated by a simulation. They are
not a claim of better data quality: D-017 states that Peng-Robinson does not describe two of
the four columns, and the product composition is an artefact of the splits (Decision 3).
Do not read the dataset's purity or its pedigree score as evidence about the product.
Composition sums: the shortcut columns return mole fractions that do not sum to 1 within
the 1e-6 tolerance of the PFD export (S18 0.99997835, S19 1.00001787, S23 1.00002300; at most
2.3e-5 off, kept as returned, never normalised), which gives `pydexpi_composition_fractions`
warnings in `cheme validate` (3, on the PFD); the mass balances close within 1 kg/h.

## D-019 The Aspen Plus cross-check (2026-12-18)
An Aspen Plus V14 model of the simulated part (`process/aspen/acetone-1.inp`, `.bkp`, mapping
`process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with
the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR
0110, 0113). C401 and C403 are DSTWU shortcut columns with the same keys, pressures and
reflux ratios as in DWSIM (design specs on the recoveries restate the 100 ppm mole key
specs), C402 and C404 are component separators with the D-009 recoveries, plus the two
pumps and two coolers; OXI, CONC, CLV, HYD and VP404 stay outside, as in D-017. Peng-Robinson
(PENG-ROB) on both sides.
Hand edits to the draft: acetone's alias `C3H6O-1` (bare `C3H6O` is not in the databank;
checked by its normal boiling point, 330 K), `H2SO4` instead of the drafted `H2O4S`, `NAOH`
instead of `HNAO`, the databank `APV140 VLE-IG` added, and the feed S17 written as mass
fractions as the case gives them (the draft converts them to mole fractions, which the
cross-check rejects: core#579). The aliases of cumene (`C9H12-2`), alpha-methylstyrene,
acetophenone, phenol, cumylphenol, cumene hydroperoxide and methanol were checked by boiling
point and are the intended compounds. 2-Phenyl-2-propanol (DMBA, `C9H12O`) resolves to a
compound that boils at 458 K against 475 K for the real one: wrong or an isomer, but DMBA is
not in S17 or in any simulated stream, so it affects no value. The model ends with no error
and 4 warnings, all for compounds that carry no flow (sodium sulfate is not in a databank, no
molecular weight; the vapour pressure of NaOH at its normal boiling point looks unreasonable).
Property data compared: standard Peng-Robinson on both sides; Aspen's pure-component
constants and binary parameters from its databank, DWSIM's from its own. Neither is qualified
for this mixture (D-012, D-017).
Listed differences (ADR 0113). None is a **convention** except where stated; the unit models
and specifications are the same.
- Q05 (C401 reboiler): 6201 against 8515 kW (-27.2 %), **property data** or DWSIM's shortcut
  duty definition, cause not established. The condensers agree (Q13 +4.1 %) and the products
  and feed are the same within 1.5 %, so the difference is in the reboiler. A hand balance
  (feed 51.3 t/h from 333 K, bottoms 35.5 t/h at 458 K, liquid heat capacity about 2.2 kJ/kg/K)
  gives reboiler minus condenser of about 2.8 MW: Aspen's is 2.56 MW, DWSIM's 5.0 MW. Critical
  (reboiler and steam sizing, D-011's 8.0 MW); sizing keeps DWSIM's 8.5 MW, the more
  demanding.
- Q07, Q15 (C403 reboiler and condenser): +8.3 % and +6.4 % (5314 against 4905 kW, 6657
  against 6257 kW), **property data**; follow from the different relative volatility of the
  cumene/AMS/phenol keys (Aspen's minimum reflux ratio is 3.22 against DWSIM's 4.81 at the same
  specified 6.3, its minimum stages 17.6, 23.7 actual). Not listed, but also critical for the
  height of C403, whose 59 stages (D-017) stay as the more demanding value.
- S22 (C403 distillate, cumene/AMS cut): 354.0 against 372.4 K (-18.4 K), 4.9 mol% acetone
  against about 0, cumene 0.816 against 0.859, AMS 0.134 against 0.141, flow +2.5 %; and S19
  carries 1.1 mol% acetone in Aspen. **Model choice** (the shortcut column's distribution of
  the non-key acetone: DWSIM sends all of it to the distillate, Aspen's DSTWU leaves about
  0.2 t/h in the bottoms) with **property data** (acetone/water relative volatility, which
  D-017 already finds unreliable under Peng-Robinson). S18 and S20 are 1.4 and 1.5 % lighter
  for the same reason. Not critical: no product specification changes, S20's water stays
  within 0.014 mol%; the acetone in the cumene recycle is to be watched (I-12).
- S18, S21, S31, S32, S19 temperatures and the other streams agree within 6 K (S19: 457.8
  against 463.5 K) and 3 % in flow; Q13 +4.1 %, Q19-Q22 within 1.4 %.
Open: I-12 (issue #1948, `needs:human`). The tracker is #1942.

Update (2026-12-19, D-020): C-401 is a rigorous column now; its reboiler difference above (Q05 -27 %) and the C-403 differences that came with the shortcut C-401's feed are gone (rigorous Aspen and DWSIM within 0.6 %); C-403 is still a shortcut (DWSIM's rigorous column does not meet its purities).

## D-020 C-401 as a rigorous column; C-403 stays a shortcut column in DWSIM, rigorous in Aspen (D-021) (2026-12-19)

ADR 0118: the shortcut columns C-401 and C-403 of D-017 seeded rigorous ones (`cheme process rigorous-spec`).

**C-401 (crude acetone column), converted.** Seed: 18 stages (1.1 x Gilliland's 14.62, plus the condenser), feed stage 12 (Kirkbride), reflux ratio 0.5 (the shortcut's, above DWSIM's minimum 0.058 and Aspen's 0.119) and the bottoms 349.077 kmol/h (distillate 287.07 kmol/h). DWSIM's `DistillationColumn` does not converge for the seed (18/12 at 0.5, 1; 22/15 at 1.5; 14/9 at 0.8; 10/5 at 0.3). It converges at 40/25 with reflux 3 and at **30 stages, feed stage 19, reflux ratio 2** (24/15 at 1.5, 26/17 and 30/19 at 1 and 0.7 do not). Final: 30 stages (1.7 x the seed), feed stage 19, reflux ratio 2, bottoms 349.077 kmol/h. The key fractions are met by a wide margin: water in the bottoms (S19) 3.9e-14 against 1e-4, cumene in the distillate (S18) 8.0e-18 against 1e-4 (the product split is sharp between the water-acetone-methanol cut and cumene; the bottoms flow fixes it). Duties against the shortcut run: condenser (Q13) 7 038 against 3 500 kW, reboiler (Q05) 9 704 against 8 515 kW (+14 %). The condenser is twice the shortcut's because the shortcut's duty leaves out the distillate's own condensation (core#586); the reboiler is above the shortcut's because the reflux is 2, 4 x the design value of the shortcut and 17 x the minimum. Neither minimum is confirmed as limiting: the rigorous column needs a reflux far above both (0.058 and 0.119) to converge, a property of DWSIM's solver for this feed (acetone/water/methanol over cumene, Peng-Robinson, D-017), not of the separation. The reboiler duty is above the 8.0 MW of D-011's BREF allocation.

**C-403 (cumene/AMS column), stays a shortcut column (ADR 0118's exception).** Seed: 66 stages (1.1 x 58.78 + 1), feed stage 49, reflux ratio 6.3 (1.3 x DWSIM's minimum 4.81; Aspen's is 3.22), bottoms 272.741 kmol/h (distillate 76.34 kmol/h). The purities cannot be met in a rigorous run that converges. Behind the shortcut C-401: 66/49 at 6.3 and 7, 72/53 at 6.3, 50/37 at 7, 66/40 at 12 and 80/58 at 7 do not converge; 66/49 and 80/58 at 7.5 and 8 do. Behind the rigorous C-401 (the feed changes slightly): 66/49 does not converge at 7.5 and does at 8, but phenol is then 5.7e-4 in the distillate (S22; limit 1e-4, D-009) and AMS in the bottoms 1.2e-10; more reflux does not help (10: 6.6e-4; 80/58 at 10: 4.5e-4). A larger bottoms flow moves the phenol back (80/58, reflux 8, bottoms 272.78 kmol/h: 2.6e-4) but the column stops converging at 272.80 kmol/h and beyond (the cumene balance misses its 0.1 % tolerance by 0.12 to 0.20 %), also with 90 and 100 stages. The two keys are 100 ppm each on both ends of a cut whose flow is a fixed specification; the solver does not hold that. Not relaxing the purity, C-403 stays the shortcut column of D-017 (reflux 6.3, minimum 4.81 DWSIM, 3.22 Aspen: the design reflux is above both), unchanged; its feed is C-401's rigorous bottoms and its reboiler and condenser are 4 894 and 6 241 kW (4 905 and 6 257 before).

**Aspen Plus.** C-401 is a RADFRAC with the same 30 stages, feed stage 19, reflux ratio 2 and bottoms flow (`process/aspen/acetone-1.inp`: the DSTWU block and its two design specifications replaced by the drafted RADFRAC block; `.bkp` rebuilt; the mapping `process/simulation.aspen-plus.yaml` unchanged, the duty paths are the same); C-403 stays the DSTWU of D-019, as in DWSIM. The model runs with the 4 warnings of D-019 (compounds that carry no flow) and no error. Aspen and DWSIM agree on the column: reboiler (Q05) 9 746 against 9 704 kW (+0.4 %), condenser (Q13) 7 079 against 7 038 kW (+0.6 %), top 340.5 against 339.8 K, bottom 463.6 against 463.5 K; the keys are met in both (S19 water 1.1e-08 against 3.9e-14, S18 cumene 2.4e-22 against 8.0e-18; limit 1e-4). The -27 % reboiler difference of D-019 (Q05, the issue #1948) was DWSIM's and Aspen's shortcut methods: the rigorous columns in the two simulators agree within 0.6 %, and the property data of the acetone/cumene/phenol system do not separate them. The reboiler is the rigorous value (9.7 MW, above D-011's 8.0 MW allocation), so sizing takes 9.7 MW. Downstream of C-401, C-403 (shortcut in both) agrees as well now: reboiler (Q07) 4 877 against 4 894 kW (-0.3 %), condenser (Q15) 6 239 against 6 241 kW; D-019's +8.3 % and +6.4 % for it came with the feed of the shortcut C-401 (acetone and water passing into S19 and S22 in Aspen). The largest listed difference left is Q20 (+4.9 %, below the 5 % listing threshold), and temperatures agree within 0.73 K (S18). What remains of D-019 is the Aspen model of the shortcut C-403's minimum reflux (3.22 against DWSIM's 4.81 at the specified 6.3, **model choice**: neither is the design driver, which would need the rigorous C-403 that did not converge in DWSIM above) and the property-data items unrelated to the columns.

## D-021 C-403 rigorous in Aspen RADFRAC; DWSIM keeps the shortcut (2026-12-19)

ADR 0118 and 0119: C-403 takes its rigorous design from Aspen RADFRAC, because DWSIM's `DistillationColumn` cannot hold both 100 ppm keys (D-020: 66/49 to 100/72 at reflux 6.3 to 10, more than a dozen attempts; phenol in the distillate 2.6e-4 to 6.6e-4 against 1e-4, and no convergence at the larger bottoms flows). The DWSIM model keeps the shortcut column of D-017 and fills the plant's streams unchanged; sizing takes the more demanding value (ADR 0113).

**Aspen RADFRAC design** (`process/aspen/acetone-1.inp`: the DSTWU block and its two design specifications replaced by RADFRAC; the mapping `process/simulation.aspen-plus.yaml` unchanged): **120 stages, feed stage 86, reflux ratio 7**, total condenser, 20 / 30 kPa(a). Seed of `cheme process rigorous-spec`: 66 stages, feed 49, reflux 6.3, bottoms 272.748 kmol/h. In Aspen the seed misses both keys (run on C-403's feed alone, bottoms fixed at the shortcut's 272.748 kmol/h: AMS in the bottoms 3.3e-4, phenol in the distillate 8.5e-4; reflux 8: 2.5e-4 and 5.7e-4). The two 100 ppm keys sit on both ends of one cut, so the bottoms flow is an internal specification (AMS in the bottoms 9.9e-5, varying the bottoms between 270 and 276 kmol/h), not a pinned flow; the stages then carry the phenol: 90 stages (reflux 9) leave phenol at 1.3e-4, 100 stages at reflux 8 at 1.0e-4, 100 at reflux 10 at 6.4e-5, 110 / 79 at reflux 8 at 6.2e-5 and 120 / 86 at reflux 6.3 at 8.1e-5. The design is 120 / 86 at reflux 7 (a margin on the keys at the shortcut's duty). Keys in the plant run: AMS in the bottoms (S23) 9.9e-5 (limit 1e-4), phenol in the distillate (S22) 5.7e-5 (limit 1e-4); the purities were not relaxed.

**Duties against the shortcut (DWSIM).** Reboiler (Q07) 5 468 kW (shortcut 4 894 kW, +11.7 %), condenser (Q15) 6 830 kW (6 241 kW, +9.4 %). The difference is **model choice** (a shortcut at reflux 6.3 against a stage-by-stage column of 120 stages at reflux 7): it is not a property-data difference, because Aspen's own shortcut (D-019) agreed with DWSIM's within 0.3 % on the same feed. Sizing and costing take Aspen's duties (the more demanding) and the stages and feed stage of the RADFRAC design. The rigorous design needs an AspenTech licence to rerun; the DWSIM model alone reproduces the shortcut.

## Results (generated values are in the files)

- Balances: `cheme process streams`: every block and step closes within 1 kg/h; the oxidiser,
  cleavage, neutraliser and hydrogenation outlets are calculated by `cheme process propagate`
  from the reactions; `cheme validate` 0 errors, 0 warnings (element balances included).
- Overall per t phenol: cumene 1.330 t, air 1.92 t, H2 0.96 kg, H2SO4 (98 %) 4.1 kg, NaOH
  (50 %) 6.5 kg, wash water 40 kg; acetone 0.629 t, tar 46.6 kg, effluent 64 kg, spent air 1.56 t.
- LCI per kg acetone (mass allocated, lca/inventory.csv): inputs 2.0264 kg (cumene 0.8163, air
  1.1785, H2 0.00059, acid 0.0025, caustic 0.0040, water 0.0246) = outputs 2.0264 kg (acetone
  1, tar 0.0286, effluent 0.0394, vent 0.9584); power 0.117 kWh, LP steam 0.234 kWh, MP steam
  0.620 kWh, cooling water 1.543 kWh (1.520 before Q10 was re-estimated, D-011). `cheme assess lca --coverage`: mass, element and carbon
  balances closed; 13 gaps; result class "partial screening", no impact claimed.

## Open items

- I-01 Selectivities and conversion (D-004, D-005) are assumed: find an open source with
  measured CHP selectivity versus conversion and DMBA/AMS yields in cleavage.
- I-02 Property package for the polar system (D-017: Peng-Robinson fails for acetone/water/
  methanol and phenol/acetophenone; NRTL needs acetophenone and DMBA in the database or core to
  run user-defined compounds with it), then simulate the concentration, C402 and C404 rigorously;
  replace the remaining literature utilities with calculated duties.
- I-03 Heat integration (oxidation heat to the pre-flash, S1 8.2.2.2) not modelled.
- I-04 Vacuum/fractionation vents, RTO, methane in the off-gas, fugitive emissions.
- I-05 Phenol recovery unit, acetone recycle to cleavage, cumene washing, aldehyde treatment.
- I-06 Activated carbon, Pd catalyst and resin consumption (S1 8.3.3 g, 8.3.6).
- I-07 Choose the backgrounds (lca/lca.yaml `missing:` texts) and allocation with the LCA
  practitioner.
- I-08 Benchmark: the LCI reproduces no published inventory by design; compare once reviewed.
- I-09 Registry entries still missing in `chemicals/chemicals.yaml` (consolidated library
  PR): alpha-methylstyrene, acetophenone, cumene-hydroperoxide and a tar/heavy-residue entry
  (cumene, acetone, phenol, sulfuric-acid, sodium-hydroxide, sodium-sulfate and methanol exist,
  issue #251); LCI vocabulary entry for heavy-residue thermal treatment (product:TAR). feed:CUM
  and feed:NAOH50 no longer need vocabulary entries: lca/mappings.yaml links them to cumene-1
  and chlor-alkali-1.
- I-10 Library build finding: `scripts/build_lci.py --strict` reports 5 gaps for acetone-1 (as
  intended) and the warning "study allocation 'mass' differs from the dataset's default None":
  core leaves the default `method: mass` out of `lca/dataset.yaml`, and build_lci.py (line
  ~863) compares it as None. Fix in the library (read a missing method as `mass`); acetone-1
  is the first mass-allocated process. The other warning (cut-off criteria need core) is the
  same for every process in an environment without core. Worked around in the folder (lca/lca.yaml
  leaves the default method unset); the library fix is still due.
- I-11 Aqueous effluent (D-016): the water-use question is closed (audit 2026-11-19): S1
  8.3.5's 1-4 t/t is total water use including cooling-water make-up, not a waste water
  volume. Adding the missing effluent streams or a sourced allowance stays with I-05.
- I-12 Aspen Plus cross-check (D-019, issue #1948): C401 reboiler duty 6.2 MW (Aspen) against 8.5 MW (DWSIM), and the minimum reflux of the shortcut columns differ; a hand balance sides with Aspen. Sizing keeps DWSIM's values until the cause is found.
