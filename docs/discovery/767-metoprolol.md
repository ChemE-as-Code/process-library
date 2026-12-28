# Metoprolol succinate, released bulk API

[Issue #767](https://github.com/ChemE-as-Code/process-library/issues/767) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**P2** · No process ID reserved. Maturity and review unassessed.

Dr. Reddy’s portfolio [5] indicates commercial availability. The manufacturing route,
batch size and capacity of any producer remain **OPEN**. This candidate combines
two patent examples. Their compatibility at the free-base handoff needs confirmation.

## Boundary and batch sequence

**ASSUMED** scope runs from purchased reagents and solvents through succinate
formation, isolation, drying, testing and release of bulk drug substance. Waste
leaves for treatment. Formulation, fill-finish and packaging are outside.

1. **Glycidyl ether [1].** One mole each of 4-(2-methoxyethyl)phenol,
   epichlorohydrin and NaOH gives one mole each of glycidyl ether, NaCl and water.
   The example starts with about 6.6 mol phenol in water and 1.45 equivalents
   epichlorohydrin. Dose 1.4 equivalents NaOH as 50 wt% solution over three hours
   while warming from about 50 to 60 °C. Hold an hour, separate and wash the
   organic phase, strip excess epichlorohydrin and vacuum-distil the ether.
2. **Free base [1].** One mole isopropylamine opens one mole of epoxide to give
   one mole metoprolol. Reflux with 3–6 equivalents amine in isopropanol for
   2–5 hours. Concentrate, strip with water under vacuum and partition between
   methyl isobutyl ketone and water. Sulfuric acid transfers protonated base
   to water at pH 4–6. Add fresh ketone and NaOH to pH 13, separate the
   organic phase and concentrate under vacuum.
3. **Succinate [2, 3].** Dissolve the base in acetone, treat with carbon and
   add succinic acid in acetone. Cool, filter and recrystallise from methanol.
   The salt composition [3] requires two moles of base per mole of diacid,
   with no water eliminated. Final filtration and drying are **ASSUMED**.

Under proposed [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md),
a future entry would specify one dedicated train, a batch size and a timed
recipe covering operations and cleaning to derive cycle time and annual flows.
The kilogram basis below sets no production schedule.

## Tier 0 screen per kg of dry API

*Calculated* using rounded formula masses (g/mol, **ASSUMED** atomic weights
C 12.01, H 1.008, O 16.00, N 14.01, Cl 35.45, Na 22.99, S 32.06).
One kilogram at 652.8 g/mol [3] contains 1.532 mol salt or 3.064 mol base.

**ASSUMED** isolated yields for screening are 80% for distilled ether (as in
[1]), 90% for extracted base (allowing extra transfer losses against the
roughly 95% assay yield in [1]). Step 3A [2] reports **72–75% of theoretical**
after methanol crystallisation. Use 72% to screen the higher charge requirement.
No separate purity correction. *Calculated* overall phenol yield is
0.80 × 0.90 × 0.72 = 51.84%. Working backwards requires 3.064 / 0.72 =
4.255 mol base, 4.255 / 0.90 = 4.728 mol ether and 4.728 / 0.80 = 5.910 mol phenol.
Calculations retain unrounded values throughout.

*Calculated* masses equal moles × formula mass / 1000. Theory uses quantitative
yield and no excess. Gross charges use [1] ratios, choosing the low amine
charge (**ASSUMED**). All masses are on a pure component basis.

| Input | g/mol | Theory kg | Gross mol | Gross kg |
|---|---:|---:|---:|---:|
| Methoxyethylphenol | 152.19 | 0.466 | 5.910 | 0.899 |
| Epichlorohydrin | 92.52 | 0.283 | 1.45 × 5.910 | 0.793 |
| Reaction NaOH | 40.00 | 0.123 | 1.4 × 5.910 | 0.331 |
| Isopropylamine | 59.11 | 0.181 | 3 × 4.728 | 0.838 |
| Succinic acid | 118.09 | 0.181 | 4.255 / 2 | 0.251 |
| Workup sulfuric acid | 98.08 | 0 | 4.255 / 2 | 0.209 |
| Workup NaOH | 40.00 | 0 | 4.255 | 0.170 |

**ASSUMED** workup neutralises one proton per recovered base molecule
using both acid protons. Actual pH adjustment and residual amine demand are **OPEN**.

### Solvent and water

*Calculated* ether charge is 4.728 × 208.26 / 1000 = 0.985 kg. Scaling [1]
gives 0.985 × 0.9 = 0.886 kg isopropanol and 0.985 × (0.6 + 1.0) =
1.575 kg ketone.

Step 3A [2] specifies 7 volumes of acetone for the base, 20 volumes of
acetone for the succinic acid and 3 volumes of methanol for crystallisation.
**ASSUMED** one volume means 1 L/kg of the respective solute and both
solvent densities are 0.79 kg/L. *Calculated* charges are

- Acetone = (7 × 1.138 + 20 × 0.251) × 0.79 = 10.261 kg, counting the
  4.255 × 267.36 / 1000 = 1.138 kg base charge and its solvent once.
- Methanol = 3 × (1 / 0.72) × 0.79 = 3.292 kg. Since [2] gives no crude
  mass, **ASSUMED** all salt loss occurs during recrystallisation, giving
  1.389 kg theoretical dry salt as the crude charge.

*Calculated* total solvent charge is 16.014 kg. At **ASSUMED** 90% recovery
of each solvent for reuse, 14.413 kg returns and 1.601 kg leaves as spent
solvent requiring equal fresh makeup at steady state. At 80% recovery
that waste doubles to 3.203 kg. No recovery credit for excess reactants.

*Calculated* partial aqueous effluent uses **ASSUMED** complete phenol
conversion with isolation losses, all inorganic salts and excess reaction
caustic in water, 50% workup caustic and negligible acid carrier water.

- Charged water = 5.910 × 2 / 6.6 + 0.331 + 0.985 × 2.2 + 0.170 =
  4.458 kg using the reaction and extraction water ratios in [1].
- Reaction brine adds 5.910 × (58.44 + 18.02 + 0.4 × 40) / 1000 =
  0.546 kg as NaCl, formed water and unused NaOH.
- Workup adds 2.128 × (142.04 + 2 × 18.02) / 1000 = 0.379 kg
  as sodium sulfate and formed water.

The subtotal is **5.384 kg aqueous waste/kg API** before wash water,
stripping condensate, cleaning and dissolved organics. This partial inventory
also leaves carbon, distillation cuts, excess reagents and product losses
unallocated. It cannot establish discharge loads.

## Open points

- **OPEN** Obtain industrial batch size, campaign length, cleaning frequency,
  industrial ether and free-base yields and recycle purities.
- **OPEN** Verify salt isolation by measuring crude salt mass, solubility, mother liquor losses,
  solid form and drying duty. Resolve the reflux temperature and pressure in
  [2] before sizing. Establish release limits for residual solvents,
  epichlorohydrin and epoxide.
- **OPEN** Establish effluent treatment independently. Following the general
  framework in [4], **ASSUMED** segregate potentially chlorinated and phenolic
  washes from amine-bearing liquors. Measure salinity, organic load, API
  carryover and biological inhibition before selecting pretreatment and
  testing biological treatment of compatible streams. No plant treatment
  sequence or removal efficiency is established.

## Source register

1. [US6252113B1](https://patents.google.com/patent/US6252113B1/en), claim 1
   and example, glycidyl ether and Metoprolol Base portions. Public patent,
   facts only, no reproduction licence assumed.
2. [WO2005046568A2](https://patents.google.com/patent/WO2005046568A2/en),
   Step 3 A and claim 15, salt isolation only. Public patent, facts only,
   no reproduction licence assumed.
3. [DailyMed prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=c2eb2a77-761a-49c0-9eca-8eb57d8532d2),
   §11 Description, salt identity and molecular weight. Public label,
   facts only, no reproduction licence assumed.
4. [EU Decision 2016/902](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016D0902),
   Annex, BAT 8 and 10–12, wastewater segregation and treatment options.
   Public legal text, principles paraphrased only.
5. [Dr. Reddy’s January 2026 API list](https://apibackend-prod.drreddys.com/sites/default/files/2026-01/API%20Product%20List%20-%202026%20Jan_1.pdf#page=6),
   p. 6, cardiovascular listing. Proprietary pointer for market status only,
   no content reproduced.
6. [Ullmann’s beta-blockers chapter](https://doi.org/10.1002/14356007.a22_665).
   Licensed background pointer, no section consulted or content reused.
