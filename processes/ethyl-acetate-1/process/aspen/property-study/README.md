# Property study: ester/water, ethanol/water, ethanol/ester (issue #1944, DESIGN.md D-014)

Inputs and scripts behind D-014. None of them is the plant's model (that is `../ethyl-acetate-1.inp`
and `.bkp`). The Aspen inputs were run in the batch engine of Aspen Plus V14 (`aspen <name>.inp`, one
folder per run); their reports are not committed. Every parameter typed here is one fact of one pair
with its source (`nrtl_sets.py` names them); no table or databank is copied, and only the three pairs of
the question are given (the acid pairs stay ideal, as in the plant's Aspen model).

| file | what it is |
|---|---|
| `nrtl_sets.py` | the three sets (Aspen's databanks VLE-IG and LLE-ASPEN, DWSIM 9.0.5's own package, Lai et al. 2007 Table 1) for the three pairs, and an NRTL expression (checked against DWSIM's bubble points to 0.15 K and 0.002 in y, and against Aspen's `FLASH3`) |
| `screen.py` | ln gamma-infinity, the three binary azeotropes at 101.325 kPa, the ester/water liquid-liquid equilibrium and the stripper feed S8 against it, for the three sets; against the experimental azeotropes (Horsley 1973, in Lai et al. Table 2) and the ester's solubility in water (PubChem/HSDB) |
| `dwsim_probe.py` | DWSIM's own interaction parameters and enthalpies, as `cheme process simulate` runs it (in the `cheme-dwsim` image) |
| `make_inputs.py` | writes the Aspen inputs below from `../ethyl-acetate-1.inp`: same flowsheet, specs and feeds, one set of pairs in `PROP-DATA` (and RADFRAC `ALGORITHM=NEWTON` on C-103: the Lai set stops with dried-up stages on the default algorithm, the other two do not need it and give the same result with it) |
| `ea-set-aspen.inp` | the plant's model with Aspen's own ester/water pair (LLE-ASPEN, valid 273 to 343.55 K) added to the retrieved ethanol pairs |
| `ea-set-dwsim.inp` | DWSIM's three pairs (cal/mol divided by R = 1.98721 cal/(mol K)) |
| `ea-set-lai.inp` | Lai et al.'s three pairs; this is the cross-check model of D-014 |
| `lle-probe-<set>.inp` | `FLASH3` of the stripper feed S8 at 313.15 K and of ester/water 1:1 at 298.15 K |
| `enthalpy-probe.inp` | `FLASH2` of each pure liquid, the reactor feed and product compositions, and acetic acid at its boiling point: the enthalpies behind Q1 and the heat of reaction |
| `enthalpy.py` | the hand checks of E-101, R-101's outlet and C-103's reboiler from `thermo` (liquid heat capacities, liquid formation enthalpies, heats of vaporisation) |

## Results (the numbers of D-014)

The plant's Aspen model as recorded until 2026-12-20 holds ethanol/ester and ethanol/water from VLE-IG
and **no ester/water pair** (the databank has none: the ester/water liquid was ideal).

Mutual solubility of ethyl acetate in water, x(EAC) in the water-rich phase (experiment: about 8 wt%,
x = 0.016 at 25 C):

| set | 25 C | 40 C | 70 C | ln gamma-inf EAC in water at 343 K |
|---|---|---|---|---|
| plant's Aspen model (ideal) | no gap | no gap | no gap | 0 |
| Aspen LLE-ASPEN pair | 0.0161 (7.4 wt%) | 0.0140 | 0.0113 | 4.52 |
| DWSIM's own | 0.0765 (28.8 wt%) | 0.0961 | 0.1520 | 3.18 |
| Lai et al. Table 1 | 0.0104 (4.9 wt%) | 0.0106 | 0.0111 | 4.69 |

Binary azeotropes at 101.325 kPa (experiment, Horsley 1973 via Lai et al. Table 2: EtOH/EtAc 71.81 C,
x(EtOH) 0.462; EtOH/H2O 78.174 C, 0.9037; EtAc/H2O heteroazeotrope 70.38 C, vapour x(EtAc) 0.6885):

| set | EtOH/EtAc | EtOH/H2O | EtAc/H2O (vapour) |
|---|---|---|---|
| Aspen VLE-IG + LLE-ASPEN | 0.441 at 71.80 C | 0.891 at 78.25 C | 0.675 at 71.51 C |
| DWSIM's own | 0.449 at 71.90 C | 0.876 at 78.18 C | 0.703 at 70.61 C |
| Lai et al. Table 1 | 0.451 at 72.07 C | 0.904 at 78.30 C | 0.688 at 70.51 C |

The plant's flowsheet with the three sets in Aspen (design case; DWSIM as recorded in the last column):

| value | plant's Aspen model (ideal ester/water) | Aspen databank set | DWSIM's pairs typed into Aspen | Lai set | DWSIM |
|---|---|---|---|---|---|
| S13 kg/h; x(EAC), x(H2O), x(EtOH) | 115; 0.049, 0.831, 0.120 | 306; 0.637, 0.258, 0.105 | 302; 0.637, 0.287, 0.076 | 300; 0.637, 0.302, 0.061 | 302; 0.637, 0.282, 0.081 |
| S13 K | 359.0 | 344.8 | 344.6 | 344.5 | 344.6 |
| S14 x(EAC) | 0.0189 | 4e-11 | 4.5e-06 | 9e-10 | 3.0e-06 |
| S10 x(EAC), x(H2O), x(EtOH) | 0.9913, 2e-7, 0.0087 | 0.9869, 0.0044, 0.0087 | 0.9847, 0.0068, 0.0085 | 0.9861, 0.0067, 0.0072 | 0.9849, 0.0068, 0.0083 |
| S11 (product) ester wt% / water mole fraction | 99.92 / 6.2e-4 | 99.93 / 2.2e-4 | 99.94 / 8e-8 | 99.93 / 1.0e-5 | 99.94 / 8e-8 |
| S6 K (vapour fraction) | 402.7 (0.23) | 383.2 (0.25) | 382.2 (0.30) | 382.6 (0.27) | 382.06 |
| Q1 kW | 543.7 | 543.8 | 542.9 | 546.4 | 748.1 |
| Q3 / Q4 / Q6 / Q7 kW (C-102 reboiler, C-103 reboiler, C-102 condenser, C-103 condenser) | 562 / 295 / 517 / 80 | 562 / 282 / 518 / 65 | 565 / 274 / 521 / 68 | 562 / 276 / 518 / 66 | 556 / 311 / 514 / 67 |

Heat capacity and enthalpy checks (`enthalpy.py`, `thermo`): E-101 646 kW (liquid sensible heat of
the feed, 305.2 to 363.15 K), against 748 (DWSIM) and 544 (Aspen); C-103's reboiler 272 kW against 311
and 274 to 282; the liquid heat of reaction -4.5 kJ/mol at 298 K (-5.0 at 363 K) against -18.7
(DWSIM, ideal-gas formation enthalpies) and -23.7 (Aspen at 363 K); the adiabatic outlet of R-101
380.5 K, liquid, 2 K below the bubble point of its product mixture at 350 kPa (382.5 K).

Stripper feed S8 (ethanol 0.00387, ester 0.019835, water 0.976295 at 313.15 K) in the liquid-liquid
gap: two liquids with Aspen's and with Lai's pair (aqueous phase ester 0.0144 and 0.0113, 1.37 and
1.76 times less than S8 holds; Aspen `FLASH3` and `screen.py` agree to the fourth decimal), one liquid
with DWSIM's pair (it would hold 0.10 of ester in the water).
