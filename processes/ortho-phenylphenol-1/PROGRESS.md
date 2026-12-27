# Progress

One entry per change, newest last. What changed, on which sheet or file, and why.

## 2026-12-24 Concept entry created (issue ChemE-as-Code/process-library#1502)

New Tier 2 concept entry `ortho-phenylphenol-1`: 2-phenylphenol from cyclohexanone by
acid-catalysed self-condensation and vapour-phase dehydrogenation, 5 kt/a.

- `process/materials.yaml`: 12 components, every property with its source or marked ESTIMATED;
  the condensation heavies carried as one lumped C18H26O.
- `process/reactions.yaml`: the two main reactions, four by-product reactions and four combustion
  reactions, with their heats of reaction from the formation enthalpies of `materials.yaml`.
- `process/flowsheet.yaml`: 3 blocks, 21 steps, 33 process streams and 19 energy streams, two
  tears (cyclohexanone recycle, carrier gas) and two design specifications (5 kt/a, 3 mol% O2).
  (The dehydration section was reworked later the same day; see the entry below.)
- `scripts/balance.py`: the duties, temperatures, the Raoult flash of V-301, the Fenske-Underwood
  check of the four vacuum columns, the heater's energy balance, and the mass and element closure.
- `process/BFD.xml`, `process/PFD.xml`: built by `cheme process build`.
- `equipment/equipment-list.yaml`, `process/narrative.md`, `process/design-basis.yaml`,
  `DESIGN.md` (12 decisions, 9 open items, 4 limits), `README.md`, `process.yaml`.
- `lca/`: preliminary cradle-to-gate LCI, cyclohexanone linked to `cyclohexanone-1`, energy (LHV)
  allocation between the product (90.9 %) and the hydrogen-rich gas (9.1 %), with the ADR 0070
  allocation note.

No P&ID, no line list, no instrument list, no layout and no DWSIM run: concept stage.

## 2026-12-24 Dehydration energy balance corrected (review of the #1502 pull request)

The condensation section's water removal carried no energy at all: the reactor's effluent lost
140 K on its way to the decanter with no duty anywhere, and neither the vaporisation of the water
of reaction nor its condensation in E-102 was modelled. `process/flowsheet.yaml` now splits that
section into the take-off D102 on R-101 (HP steam, Q17 = 67 kW), the condenser E102 (cooling
water, Q18 = 99 kW), the decanter V102 and the junction M102 where the decanted organic phase
rejoins the reactor's liquid draw (S34 to S37; the material balance and every downstream stream
are unchanged, S8 now arrives at C-201 at 432 K instead of 453 K).

- `scripts/balance.py`: the two new duties, the mixing temperature of S8, and two printed
  cross-checks -- the Raoult flash of the reactor effluent at the reactor's own conditions, which
  is the basis of the take-off's ASSUMED split, and the 434 K bubble point that says the reactor
  boils there.
- Utilities per kg of product: HP steam 0.895 -> 1.003 kWh, cooling water 1.186 -> 1.344 kWh;
  `lca/` rewritten by `cheme assess lca --write`, and `process.yaml`, `README.md` and
  `tests/test_ortho_phenylphenol_1.py` follow.
- `equipment/equipment-list.yaml`: E-102 added; the R-101 and V-102 notes corrected (the reactor
  is a net heat consumer, not a heat source).
- `DESIGN.md`: D-004 rewritten with the loop and its bracket, D-009 and D-010 corrected (the HP
  steam total was quoted as 895 kW instead of 560 kW, and core's R-301 duty as 363.4 kW instead of
  the 362.6 kW it writes), new open item O-9 (the take-off is not sized), and the source table now
  carries the example, table and claim locators of every adopted patent figure -- which also
  corrected what US 4,052,458 A, US 4,080,390 A and DE 2 102 476 C3 are cited for.
- The library's four issue forms (`.github/ISSUE_TEMPLATE/1` to `4`) list the process.

## 2026-12-25 Flash temperature and crystalliser duties corrected (second review of #1502)

Two findings of the pull-request review:

1. **V-301 flashed a frozen crude.** The separator and its condenser E-302 ran at 313 K, but the
   crude they drop out is 89.7 mol% 2-phenylphenol (melting point 331.2 K) and starts to
   crystallise at about 327 K in an ideal solution. V-301, E-302 and the crude line to C-401 now
   run at **353 K**, 26 K above that, and `scripts/balance.py` prints the freezing point and the
   margin as a check. The whole gas loop moves with it: the flash shares were recomputed at 353 K
   (28 % of the cyclohexanone and 68 % of the water now leave with the gas), the fuel split was
   retuned to 46.1 % so that the heater's casing loss stays near the ASSUMED 1.5 %, E-302 falls
   from 255 to 234 kW, C-401's reboiler from 30 to 24 kW, K-301 rises to 1.9 kW, and the plant's
   CO2 emission rises from 0.0002 to 0.0015 kg/kg because the fired gas carries more organics.
2. **X-401 netted its freezing and its melting heat into one 38 kW duty.** The crystalliser now
   carries two: **Q14, 66 kW of crystallisation cooling** (the feed cooled to 318 K plus the
   21 kW heat of fusion of the product that freezes) and the new **Q19, 28 kW of HP steam** to
   remelt the crystallizate at 343 K. They are not netted and no heat recovery between them is
   claimed -- Q14 leaves at 318 K, below the 331 K melting point (new open item O-10).

- `scripts/balance.py`: the flash temperature, a Rachford-Rice form of the gas-share flash (the
  old successive-substitution loop lost the water above 340 K), the ideal-solution freezing point
  of the crude, and the two crystalliser duties.
- `process/flowsheet.yaml`: V-301's recovery and the temperatures of S17 to S23, the SP302 split,
  the new energy stream Q19 (HPS.x401 to X401.melt) and the updated duties; BFD and PFD rebuilt.
- Utilities per kg of product: HP steam 1.003 -> 1.038 kWh, cooling water 1.344 -> 1.358 kWh,
  electricity 0.0029 -> 0.0033 kWh; residue 0.228 -> 0.226 kg, co-product gas 0.029 -> 0.031 kg
  at 99.6 mol% H2. `lca/` rewritten by `cheme assess lca --write` (energy allocation 90.7/9.3,
  climate result 0.00139 kg CO2-eq/kg), the allocation note by `scripts/lca_allocation_notes.py`.
- `chemicals/chemicals.yaml`: the co-product gas grade and the residue's carbon content (0.844)
  follow the new balance.
- `DESIGN.md`: D-006 and D-007 rewritten with the two corrections, D-008 to D-012 and the ASSUMED
  summary updated, new open items O-10 (the crystalliser's cycle, its heat source and the
  remelt/reflake loop) and O-11 (the estimated freezing point behind the 353 K).
- `tests/test_ortho_phenylphenol_1.py`: two new tests -- the flash and the crude line stay above
  the crude's freezing point, and the crystalliser's two duties each carry at least the heat of
  fusion and are not netted -- and the quoted utilities follow.

## 2026-12-26 Dimer pumped and fully vaporised ahead of the reactor (third review of #1502)

1. **S11 had no pressure lift.** It went from C-202's 2.5 kPa(a) straight into the vaporiser of a
   loop at 150 kPa(a). The new pump **P-301** (step P301, stream S38, power P4 = 0.07 kW) lifts the
   liquid to 200 kPa(a).
2. **S13 and S15 were not vapour.** At 513 K and 150 kPa(a) the entry's Raoult model leaves the
   dimer liquid, and at 505 K and 140 kPa(a) the reactor feed 76.6 % vapour, while the balance took
   both as gases. E-301 now superheats to **573 K** (dew point 558.7 K), which puts the reactor
   feed at 562 K (dew point 521.2 K).

- Duties: E-301 (Q7) 105 -> 132 kW, reactor tubes (Q8) 361 -> 334 kW; their sum, the fuel, the
  flue gas and the material balance are unchanged.
- `scripts/balance.py`: S38, P4, dew points and superheat printed, and an error if S13, S15 or S16
  is not entirely vapour.
- Inventory: electricity 0.0033 -> 0.0034 kWh/kg, the only exchange that moves; `lca/` rewritten.
  BFD and PFD rebuilt; P-301 in the equipment list.
- `DESIGN.md`: D-006, D-008 to D-010 and the ASSUMED summary follow; new open items O-12 (the
  dimer's thermal stability at 573 K) and O-13 (the residue and product liquids that still leave
  the vacuum columns without a modelled pump). `process.yaml` quoted 21 steps; there are 26.
- `tests/test_ortho_phenylphenol_1.py`: the vapour fractions of S13 and S15 from an independent
  Raoult flash, the same flash on the former conditions (0 and 76.6 %), the pressure profile from
  C-202 to the reactor, and the split of the heater's duty.

## 2026-12-27 Column feeds at their own enthalpy (fourth review of #1502)

The four columns' reboiler duties took every feed at its bubble point at the mean column pressure,
although no heater or cooler stands on any of them. They now start from the enthalpy of the feed
stream as delivered (S8 432 K, S10 484 K, S19 353 K, S27 476 K), and Underwood's q follows from the
same state (D-009).

| duty, kW | before | now |
|---|---|---|
| C-201 reboiler Q3 / condenser Q4 | 97.4 / 65.3 | 74.0 / 67.1 |
| C-202 reboiler Q5 / condenser Q6 | 92.5 / 94.9 | 59.2 / 95.7 |
| C-401 reboiler Q10 / condenser Q11 | 24.3 / 12.0 | 59.3 / 12.0 |
| C-402 reboiler Q12 / condenser Q13 | 234.8 / 237.6 | 226.1 / 238.0 |

- Utilities per kg of product: HP steam 1.038 -> 0.989 kWh, cooling water 1.358 -> 1.363 kWh; no
  stream changes. `lca/` rewritten by `cheme assess lca --write`; BFD and PFD rebuilt.
- `scripts/balance.py`: the feed's adiabatic flash and q, an error if a column feed is not liquid at
  its line pressure, and an energy balance of the whole plant that stops the script when more than
  1 kW is unexplained. It found two differences outside the columns, recorded and not corrected
  (new open item O-14: 17 kW on R-101's core duty, 1 kW on E-302); O-15 is C-401's cold feed.
- `tests/test_ortho_phenylphenol_1.py`: each column's energy balance closed on its own stream
  enthalpies, calculated without the script or thermo, and the former duties refused by it.


## 2026-12-27 C-402 sends the dibenzofuran overhead with the product (fifth review of #1502)

C-402's `recovery:` took 98 % of the dibenzofuran overhead against 99.5 % of the 2-phenylphenol,
although the entry's own vapour pressures make dibenzofuran the **more** volatile of the two
everywhere in that column (1.69 times at the 446 K top, 1.16 at the 470 K bottom). It boils 4 K
higher at 1 atm, which is what the first version of the split read, and that reversal is
physically impossible for a column. Its overhead share is now the Fenske distribution on the two
keys at the bottoms volatilities, the least favourable end: **0.9995** (D-007).

- `scripts/balance.py`: `split_check` stops on any `recovery:` that sends a smaller share of a
  component overhead than of one less volatile at the top, the bottom and their mean, and prints
  every non-key's flowsheet share beside its Fenske distribution (`nonkey_top_share`). It refuses
  the former 0.98 split.
- X-401's dibenzofuran share follows, 0.0263 -> 0.0258, so the melt stays 99.9 wt%: 1.3 % more
  dibenzofuran goes to the mother liquor (0.06 t/h, 41 wt% dibenzofuran) and the residue rises by
  0.5 kg/h within the quoted 0.226 kg/kg. C-402's bottoms loses nearly all its dibenzofuran
  (2.4 -> 0.06 mol%) and runs 0.5 K hotter at 470 K; its reboiler falls 226 -> 225 kW and its
  condenser 238 -> 237 kW, and the minimum reflux with them (1.62 -> 1.61).
- Utilities per kg of product: HP steam 0.989 -> 0.987 kWh (617 kW), cooling water 1.363 -> 1.361
  kWh (850 kW); the product grade, the cyclohexanone use, the co-product gas and the climate
  result are unchanged. `lca/` rewritten by `cheme assess lca --write`; BFD and PFD rebuilt.
- `tests/test_ortho_phenylphenol_1.py`: no column split reverses the volatility order (all four
  columns, on a Clausius-Clapeyron vapour pressure from the boiling points and critical constants
  of `process/materials.yaml`, so independent of the script's thermo correlations), and
  dibenzofuran leaves C-402 with the product while the crystalliser is what removes it.
