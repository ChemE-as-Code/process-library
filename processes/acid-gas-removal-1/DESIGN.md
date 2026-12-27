# Acid gas removal from synthesis gas | design brief for #1482

A brief: it fixes what the operation is, its feed, its product targets and its boundary, and names
what is not known. Nothing here is simulated. Values are **ASSUMED** unless a source or another
library entry is named. All pressures are absolute.

## Sources

Read 2026-12-27 unless stated. Cited facts and our own calculations only; reading a patent is no
statement on the freedom to use it.

| Id | Source | Year | Access and use |
|---|---|---|---|
| S1 | Korens, Simbeck, Wilhelm (SFA Pacific), [Process Screening Analysis of Alternative Gas Treating and Sulfur Removal for Gasification](https://netl.doe.gov/File%20Library/Research/Coal/energy%20systems/gasification/pubs/SFA-Pacific_Process-Screening-Analysis_Dec-2002.pdf), revised final report for US DOE/NETL | 2002 | Free on the NETL site; no licence statement checked. Read: p. 4-1, chapter 6, pp. 7-3 and 7-4. Solvent selection, sulfur targets, Claus feed quality |
| S2 | [US 4,050,909 A](https://patents.google.com/patent/US4050909A/en) (Linde) | 1977 | Open patent text; worked example read. Selective wash with product CO2 |
| S3 | [US 4,324,567 A](https://patents.google.com/patent/US4324567A/en) (Linde) | 1982 | Open patent text; worked example read. The same scheme with better H2S enrichment |
| S4 | [US 4,430,316 A](https://patents.google.com/patent/US4430316A/en) (Linde) | 1984 | Open patent text; background and example read. Gas uses, Claus minimum, inlet methanol injection |
| S5 | [US 7,967,895 B2](https://patents.google.com/patent/US7967895B2/en) | 2011 | Open patent text; description read. Hydrogen cyanide prewash, methanol/water column |
| S6 | Gatti, Marechal, Martelli, Consonni, Chem. Eng. Trans. 35, 211-216, [doi 10.3303/CET1335035](https://doi.org/10.3303/CET1335035) | 2013 | Free full text, copyright AIDIC; read in full. Simulated cold methanol wash on shifted coal gas, property model |
| S7 | [US 7,935,850 B2](https://patents.google.com/patent/US7935850B2/en) (ExxonMobil Chemical) | 2011 | Open patent text; searched for its sulfur limits only |
| S8 | thermo 0.6.1 and chemicals 1.5.2 (MIT licence) | 2026 | Methanol vapour pressure, method WAGNER_POLING (Wagner coefficients of Poling, Prausnitz and O'Connell); single computed values |
| S9 | [syngas-residue-pox-1](../syngas-residue-pox-1/process/flowsheet.yaml), committed streams S14, S17 and S22, and its [DESIGN.md](../syngas-residue-pox-1/DESIGN.md) | 2026 | Library entry; the feed basis |
| P1 | Ullmann, Gas Production, [doi 10.1002/14356007.a12_169.pub2](https://doi.org/10.1002/14356007.a12_169.pub2), sections 5.4.1, 5.4.2, 5.4.4 | | Pointer from the issue; licensed, not read here, nothing taken |
| P2 | Ullmann, Absorption 1. Fundamentals, [doi 10.1002/14356007.b03_08.pub3](https://doi.org/10.1002/14356007.b03_08.pub3) | | Pointer from the issue; licensed, not read here, nothing taken |

## D-001 Scope and overlap

Decision: `acid-gas-removal-1` is a reusable operation between a gas producer and a gas user inside
one site. It has no saleable main product, so the treated gas is its reference flow.

Overlap in the library, checked in `coverage.yaml` and the process manifests:

| Entry | Relation |
|---|---|
| syngas-residue-pox-1 | Has a selective amine as a specified split (its D-009) and rejected cold methanol for lack of open duties. This brief is the alternative for that block; that entry is not changed |
| natural-gas-processing-1 | Outside: natural gas with hydrocarbons that a physical solvent co-absorbs |
| carbon-capture-1 | Outside: flue gas |
| ammonia-1 | Has its own activated MDEA step for sulfur-free gas; not replaced |
| sulfur-recovery-1 | Intended consumer of the H2S-rich fraction (D-005) |

Related issues: #1305 (coal gasification), #1034, #117, #304, #1033; parents #306 and #174. No child
issue is proposed. Amine absorption of hydrogenated Claus tail gas is outside.

## D-002 Reference wash and the solvent principle

Decision: a selective cold methanol wash (Rectisol type), as the issue sets.

The principle, in short: a physical solvent dissolves a gas roughly in proportion to its partial
pressure (Henry's law), so its circulation is set by the gas volume, temperature and pressure and
falls as the pressure rises. It gives most of the gas back on pressure let-down and needs little
heat. A chemical solvent binds the acid gas up to a limit set by its reaction: it still loads well
at low partial pressure, but the bond must be broken with stripping steam (S1, pp. 6-4 and 6-10).
High acid gas partial pressure therefore favours physical solvents, low partial pressure chemical
ones, and mixed solvents stand between.

As a yardstick, S1 (p. 6-7) calls the roughly 54 psi (372 kPa) of CO2 in ammonia plant gas high
enough to consider a physical solvent. Our calculation for this feed (S9):

| Gas at 6000 kPa | CO2 partial pressure | H2S partial pressure |
|---|---|---|
| Unshifted, the design feed (D-003) | 203 kPa | 25 kPa |
| Same gas with all CO shifted (bounding case, dry) | about 2100 kPa | about 17 kPa |

So partial pressure alone does **not** settle the choice for the unshifted gas: its CO2 is below the
yardstick. Cold methanol is justified here by the depth and breadth of sulfur removal (below 0.1
ppmv H2S plus COS, S1 p. 6-15), and it becomes the natural choice once the gas is shifted. A review
should weigh this against an amine with a guard bed.

Variants, compared but **not covered** by this entry:

| Variant | Why not the reference |
|---|---|
| Dimethyl ethers of polyethylene glycol (Selexol type) | Works near ambient or mildly chilled, but needs COS hydrolysis upstream for low total sulfur (S1, pp. 6-4 and 6-20) |
| N-methylpyrrolidone (Purisol type) | Physical solvent offered commercially (S1, p. 6-11); no open balance read |
| Activated or selective MDEA | Least refrigeration. On gas with much more CO2 than H2S, S1 (p. 6-8) finds no straight-through Claus feed together with deep sulfur removal without enriching the acid gas |
| Hot potassium carbonate | Chemical wash mainly for bulk CO2 (our judgement, no source read) |
| Mixed amine and physical solvents (Sulfinol type) | Total sulfur below about 40 ppmv; at CO2/H2S above about 5 unlikely to give a straight-through Claus feed (S1, p. 6-18) |

S1 (pp. 6-15 and 6-20) also names the price of cold methanol: a complex scheme and refrigeration, which
make it the most expensive of the options it compares for power plants.

## D-003 Feed basis

Decision: the committed stream S17 of syngas-residue-pox-1, its cooled gas ahead of the amine wash.

Reason: it is the only one of the candidate entries with a pressurised sour synthesis gas in a
committed flowsheet. methanol-1 starts from an ASSUMED sulfur-free make-up gas, hydrogen-1 takes its
sulfur out of the natural gas before reforming, and coke-oven-1's gas is no gasifier synthesis gas.

| S17 (S9): 313.15 K, 6000 kPa, 56 081 kg/h | kmol/h | mol% |
|---|---|---|
| CO | 1674.1 | 49.51 |
| H2 | 1553.6 | 45.94 |
| CO2 | 114.5 | 3.39 |
| H2S | 14.34 | 0.424 |
| COS | 0.0014 | 0.4 ppmv |
| CH4, N2, Ar | 20.75 | 0.61 |
| H2O | 4.16 | 0.12 |
| Total | 3381.5 | 100 |

These are that entry's concept-stage results, not plant data. Two things to carry along:

- **COS.** S17 has already passed a COS hydrolysis bed. Refrigerated physical washes can do without
  it (S1, p. 6-4). Without the bed (its stream S14) the gas has 0.63 kmol/h of COS, about 190 ppmv
  after cooling. The bed stays in the feed basis; leaving it out is a later case.
- **Traces.** HCN, NH3 and metal carbonyls are not in that entry's model (its O-4), but gasifier
  gas can carry them and cold methanol takes them up (S1, pp. 4-1 and 6-15). Their content is open.

The shifted gas is the second case to define; no library entry has a sour shift on this gas yet.

## D-004 Clean gas and the consumer that sets it

Decision: unshifted gas for hydroformylation; the consumers in the library are n-butyraldehyde-1 and
2-ethylhexanol-1. Partial oxidation gas for oxo synthesis is washed directly, without a shift (S4,
background), and H2/CO 0.93 is near their 1:1 gas. methanol-1 would need the shifted case.

| Property | Target | Basis |
|---|---|---|
| Total sulfur (H2S plus COS) | at most 0.1 ppmv | ASSUMED for the rhodium catalyst: no open synthesis gas limit was found. S7 limits sulfur in the *propylene* to 1 ppm by weight, preferably far less. The value equals the limit S1 (p. 4-1) gives for methanol and Fischer-Tropsch catalysts, and is within cold methanol's reach (S1, p. 6-15; 0.1 ppm H2S in the example of S2) |
| CO2 | at most 0.1 mol% | ASSUMED. The consumers' gas has 1 mol% inerts (their ASSUMED basis); CH4, N2 and Ar already take 0.64 %. S2's example reaches 20 ppm |
| Pressure | 5850 kPa | ASSUMED, as the clean gas S22 of S9; above the 5100 kPa n-butyraldehyde-1 takes |
| Temperature | 313 K | ASSUMED, after giving its cold back to the feed |

Outside the boundary: a sulfur guard bed, and trimming H2/CO to the consumers' 50:49 gas, which takes
about 155 kmol/h of added hydrogen at this CO flow (our calculation) or removal of some CO.

## D-005 Acid gas products

**H2S-rich fraction.** 40 mol% H2S, rest CO2 (ASSUMED), to a Claus unit.
- S4 puts the economic minimum at 20 to 30 mol%; S6 sets at least 20 mol% for an air-fired unit.
  The examples of S2 and S3 reach 42 and 41 mol% from gases with a far worse CO2/H2S ratio.
- At 20 to 50 mol% a Claus unit often runs as split flow, with part of the gas past the furnace
  (S1, p. 7-4).
- sulfur-recovery-1 is the intended consumer in kind, not as built: it is designed for 90 % H2S
  (dry) and 100 t/d of sulfur; this wash gives a lean gas with 11 t/d. Its lean-gas operation is open.

**CO2 stream.** At least 98.5 mol% at 150 to 300 kPa (ASSUMED).
- S2's example gives 98.4 mol% with 2 ppm H2S at 3 bar; S3's 98.7 vol%.
- That purity holds for CO2 released by flashing. CO2 stripped out with nitrogen leaves as a second,
  dilute gas (S2: 68 mol%, 5 ppm H2S; S3: 48 vol%), which is vented. S6 replaces the nitrogen by a
  reboiled column to recover that CO2 too.
- No consumer is chosen. Until there is one the CO2 counts as vented to air. A user such as urea-1
  or storage would add compression, outside this boundary.

## D-006 Boundary, steps and losses

In sequence, in our words, from S2 to S6. This is a list of functions, not a flowsheet:

1. Chill the feed against the cold products. Inject a little methanol so that the water does not
   freeze, and separate the condensate (S4).
2. Wash out H2S and COS with methanol already loaded with CO2, then CO2 with regenerated methanol, in
   one column with side cooling for the heat of absorption (S2, S3, S6). S5 adds a small prewash
   for HCN where the gas has it.
3. Flash both loaded solvents at medium pressure and recompress the gas to the feed; this keeps the
   dissolved H2 and CO (S2, S3).
4. Let down further. The sulfur-free solvent washes H2S back out of the released CO2, which leaves as
   product (S2, S3).
5. Enrich the sulfur-laden solvent in H2S by stripping out CO2 with nitrogen or by reboiling (S2, S3, S6).
6. Regenerate hot; the overhead is the H2S-rich fraction (S2, S3, S6).
7. Split methanol and water from the inlet condensate and a slip of solvent (S5).

Inside: these steps, the refrigeration plant, solvent storage and make-up. Outside: gas production,
COS hydrolysis, shift, Claus unit and its tail gas, CO2 compression, H2/CO trim, wastewater
treatment, steam and cooling water supply.

**Fates of losses**

| Loss | Fate | Status |
|---|---|---|
| Methanol vapour in the clean gas | To the consumer | Ideal lower bound below |
| Methanol vapour in CO2 and stripping gas | To air with the vent, or washed out with water | Open |
| Methanol in the H2S-rich fraction | Burnt in the Claus furnace; S9 and sulfur-recovery-1 do not count it | Open |
| Water of the feed, 75 kg/h, with residual methanol | Wastewater treatment | Methanol content open |
| H2S and COS in the CO2 vent | To air; 2 to 10 ppm H2S in the vents and products of S2 and S4 | Limit to be set by the site's permit |
| HCN | With the acid gas to the Claus unit (S5) | Content open |
| H2 and CO not recovered by the flash | In the CO2 and the vent | Open; taken as zero in D-007 |

Why the methanol must be cold: with the vapour pressure from S8 and an ideal gas and solution, the
clean gas at 5850 kPa would carry 1.4 kg/h of methanol at 223 K (78 Pa) but about 630 kg/h at 313 K
(35.4 kPa). The first figure is a lower bound: at this pressure the real vapour content is higher.

## D-007 Overall split (hand balance)

Basis: S17; the targets of D-004 and D-005; no loss of H2, CO, CH4, N2 or Ar; water to the effluent;
solvent and stripping gas left out. All sulfur beyond the clean gas goes to the H2S-rich fraction.

| kmol/h | Feed | Clean gas | H2S-rich | CO2 stream | Effluent |
|---|---|---|---|---|---|
| CO, H2, CH4, N2, Ar | 3248.4 | 3248.4 | 0 | 0 | 0 |
| CO2 | 114.5 | 3.3 | 21.5 | 89.8 | 0 |
| H2S plus COS | 14.35 | 0.0003 | 14.35 | 0 | 0 |
| H2O | 4.2 | 0 | 0 | 0 | 4.2 |
| Total | 3381.5 | 3251.7 | 35.9 | 89.8 | 4.2 |
| t/h | 56.08 | 50.62 | 1.44 | 3.95 | 0.075 |

What it shows:
- Clean gas: CO 51.5, H2 47.8, CO2 0.1, inerts 0.64 mol%. Sulfur removal must be 99.998 %.
- Removing CO2 and H2S together would give an acid gas with only 11 mol% H2S, below every Claus
  minimum above. The selective layout is needed even on this unshifted gas.
- The CO2/H2S ratio must fall from 8.0 to 1.5, a factor of 5. S3's example manages 31, from 42 to 1.4,
  so 40 mol% is a cautious target.
- At 25 mol% H2S the CO2 stream shrinks to 3.0 t/h; at 60 mol% it grows to 4.5 t/h.

## D-008 What the brief cannot fix

| Open point | What the sources give, and why it is not used |
|---|---|
| O-1 Solvent circulation | S2 and S3 use 100 t/h of regenerated methanol for 100 000 Nm3/h of gas with 27 to 35 % CO2 at 75 to 80 bar. Here CO2 is 3.4 % at 60 bar; no scaling is defensible without an equilibrium model |
| O-2 Absorber temperatures and stages | Lean methanol at 214 K (S2) and 223 K (S3, S6); -33 °C in S4. Start at 223 K (ASSUMED). Stages open |
| O-3 Refrigeration duty and electricity | S6 uses an ethane/ammonia cascade evaporating at 213 and 238 K. The coldest library utility, utility-brine-minus-30, gives brine at 243 K: a refrigeration step of its own is needed. Duty open |
| O-4 Stripping steam and total energy | S6 reports 925 kJ of equivalent exergy per kg of CO2 captured, but on shifted gas and with feed gas and CO2 compression to 150 bar inside. Not transferable |
| O-5 Flash stages and pressures | About 25 to 27 bar, then 3.5 bar and below (S2, S3). To be set with the model |
| O-6 H2 and CO losses, methanol make-up | No open figure read for this gas |
| O-7 Trace components, prewash, corrosion | Depends on measured HCN, NH3 and carbonyls |
| O-8 CO2 consumer and vent limits | A site decision |
| O-9 Sulfur and CO2 limits of the rhodium oxo catalyst | To be sourced or confirmed with a catalyst supplier |

**Property model.** S6 fits PC-SAFT to measured vapour-liquid data for methanol with CO2, H2S, H2 and
CO and for CO2 with H2S, H2 and CO. Its fit of methanol with CO covers only 298 to 323 K, so CO losses at
absorber temperature are an extrapolation. COS, water, CH4, N2 and HCN are not in the fit. Amines and
carbonate would need electrolyte models instead. The parameters are to be regressed or taken from
their source when a model is built; they are not repeated here.

**Hazards to carry forward.** Toxic H2S and CO at 60 bar; methanol, toxic and flammable, in large
inventory; loss of refrigeration, which lets sulfur slip through and raises methanol losses; carbon
steel at 210 to 230 K; gas breakthrough from the absorber to the low-pressure flashes. No HAZOP was held.

## D-009 Next deliverable

After a person has accepted D-003 to D-005: a **balanced block flow diagram** for the unshifted gas,
preceded by a check of a PC-SAFT or equivalent model against measured solubilities of CO2, H2S, H2
and CO in methanol. It closes O-1 to O-6, or shows which stay open. The shifted gas follows as
the second case. A dataset, benchmark, coverage rank and P&IDs wait until then.

Known benchmarks for that model: the balances of S2 and S3 (compositions, solvent rates and
temperatures around the absorber and regeneration), on shifted gas. S6's energy figure is a second
check on the same boundary as its authors chose.

## Review checklist

- Is oxo gas the right consumer, or should the shifted case (methanol, ammonia, hydrogen) lead?
- Is cold methanol right for this unshifted gas, given the partial pressures in D-002?
- Accept 0.1 ppmv sulfur, 0.1 mol% CO2, 40 mol% H2S and 98.5 mol% CO2 as targets?
