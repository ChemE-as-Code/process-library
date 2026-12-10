# Green metrics, case design

Per kg of B12P (component B12S): 1.12501 kg/h.

| metric | kg/kg |
|---|---|
| PMI | 1.088e+04 |
| PMI reagents | 1847 |
| PMI solvents | 84.4 |
| PMI water | 8892 |
| PMI consumables | 58.46 |
| PMI unclassified | 0 |
| complete E-factor (cEF = PMI - 1) | 1.088e+04 |
| simple E-factor (sEF, no solvents or water) | 1904 |
| solvent intensity | 84.4 |
| water intensity | 8892 |

Solvents leaving the plant (kg/kg): other waste 8.44, in product 0.002865

Classes: H2O water (formula H2O); SUC reagents (declared pmi_class reagent); NSM reagents (reactant of AN_NSM); ASH reagents (declared pmi_class reagent); CSLO reagents (reactant of AN_CSLO); BET reagents (reactant of BETM); DMBI reagents (reactant of PROD); COCL reagents (reactant of PROD); DAP reagents (reactant of PROD); NH3 reagents (reactant of GROWS); NACN reagents (reactant of CNC); NAOH reagents (declared pmi_class reagent); H2O2 reagents (reactant of CD); ACE solvents (declared pmi_class solvent); H2SO4 reagents (reactant of NEUT)

Consumables (kg/kg): surplus-biogas-flared 25.05, effluent-ferric-chloride 30.64, resin-adsorbent 0.5306, alumina-adsorbent 2.238

Left out (utilities): BGS, POWER, AIRF, AIRB.

| step | PMI (kg/kg final product) | reagents | solvents | water | consumables | unclassified | upstream | cumulative PMI |
|---|---|---|---|---|---|---|---|---|
| MED | 8267 | 1788 | 0 | 6479 | 0 | 0 | - | 8267 |
| SEED | 2.494 | 0.6235 | 0 | 1.871 | 0 | 0 | MED | 8269 |
| FERM | 108.1 | 27.02 | 0 | 81.05 | 0 | 0 | MED, SEED | 8377 |
| EXT | 7.11 | 6.968 | 0 | 0.1422 | 0 | 0 | FERM, MED, SEED | 8384 |
| CLAR | 0 | 0 | 0 | 0 | 0 | 0 | EXT, FERM, MED, SEED | 8384 |
| CYAN | 66.67 | 21.38 | 0 | 45.29 | 0 | 0 | CLAR, EXT, FERM, MED, SEED | 8451 |
| RES | 1323 | 3.298 | 19.66 | 1300 | 0 | 0 | CLAR, CRYS, CYAN, EXT, FERM, MED, POL, SEED, SOLV | 1.082e+04 |
| POL | 1015 | 0 | 29.94 | 984.9 | 0 | 0 | CLAR, CRYS, CYAN, EXT, FERM, MED, RES, SEED, SOLV | 1.082e+04 |
| CRYS | 34.81 | 0 | 34.81 | 0 | 0 | 0 | CLAR, CYAN, EXT, FERM, MED, POL, RES, SEED, SOLV | 1.082e+04 |
| SOLV | 0 | 0 | 0 | 0 | 0 | 0 | CLAR, CRYS, CYAN, EXT, FERM, MED, POL, RES, SEED | 1.082e+04 |
| CND | 0.02744 | 0.01372 | 0 | 0.01372 | 0 | 0 | CLAR, CRYS, CYAN, EXT, FERM, MED, POL, RES, SEED, SOLV | 1.082e+04 |
| WWT | 0 | 0 | 0 | 0 | 0 | 0 | CLAR, CND, CRYS, CYAN, EXT, FERM, MED, POL, RES, SEED, SOLV | 1.082e+04 |
| BLR | 0 | 0 | 0 | 0 | 0 | 0 | CLAR, CND, CRYS, CYAN, EXT, FERM, MED, POL, RES, SEED, SOLV, WWT | 1.082e+04 |

Atom economy (Trost 1991):
- GROWS: X 0.3086, CO2 0.4508, H2O 0.2406
- GROW: X 0.3086, CO2 0.4508, H2O 0.2406
- MAINT: CO2 0.7271, H2O 0.2729
- PROD: HOCBL 0.004733, NH4CL 0.000376, CO2 0.722, H2O 0.2729
- BETM: CO2 0.7118, NH3 0.05509, H2O 0.2331
- CNC: B12 0.9713, NAOH 0.02866
- NEUT: NA2SO4 0.7977, H2O 0.2023
- CD: NACNO 0.783, H2O 0.217
- AN_SUC: CH4 0.2672, CO2 0.7328
- AN_BET: CH4 0.3142, CO2 0.5746, NH3 0.1112
- AN_ACE: CH4 0.4217, CO2 0.5783
- AN_X: CH4 0.2573, CO2 0.6386, NH3 0.1041
- AN_NSM: CH4 0.2084, CO2 0.6824, NH3 0.1092
- AN_CSLO: CH4 0.2516, CO2 0.6685, NH3 0.07992
- BOIL: CO2 0.5498, H2O 0.4502
