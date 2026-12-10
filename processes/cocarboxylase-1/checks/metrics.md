# Green metrics, case design

Per kg of PROD (component THDP4W): 0.252526 kg/h.

| metric | kg/kg |
|---|---|
| PMI | 1079 |
| PMI reagents | 43.71 |
| PMI solvents | 1.223 |
| PMI water | 1034 |
| PMI consumables | 0.2834 |
| PMI unclassified | 0 |
| complete E-factor (cEF = PMI - 1) | 1078 |
| simple E-factor (sEF, no solvents or water) | 43 |
| solvent intensity | 1.223 |
| water intensity | 1034 |

Solvents leaving the plant (kg/kg): other waste 1.218, in product 0.005008

Classes: H2O water (formula H2O); H3PO4 reagents (reactant of PPA_FORM); P2O5 reagents (reactant of PPA_FORM); THIA reagents (reactant of E_TMP); TOA reagents (declared pmi_class reagent); MIBC solvents (declared pmi_class solvent); NAOH reagents (reactant of NEUT_P); HCL reagents (reactant of NEUT_HCL); MEOH solvents (declared pmi_class solvent)

Consumables (kg/kg): strong-acid-resin 0.2551, weak-base-resin 0.02837

Left out (utilities): POWER, MPS, LPS.

| step | PMI (kg/kg final product) | reagents | solvents | water | consumables | unclassified | upstream | cumulative PMI |
|---|---|---|---|---|---|---|---|---|
| MELT | 9.118 | 8.453 | 0 | 0.6648 | 0 | 0 | CONC, EXT, HYD, IEX | 1002 |
| HYD | 22.21 | 0 | 0 | 22.21 | 0 | 0 | CONC, EXT, IEX, MELT | 1002 |
| EXT | 63.42 | 6.385 | 0.01648 | 57.02 | 0 | 0 | CONC, HYD, IEX, MELT | 1002 |
| IEX | 906.8 | 13.61 | 0 | 893.2 | 0 | 0 | CONC, EXT, HYD, MELT | 1002 |
| CONC | 0 | 0 | 0 | 0 | 0 | 0 | EXT, HYD, IEX, MELT | 1002 |
| CRYS | 1.206 | 0 | 1.206 | 0 | 0 | 0 | CONC, EXT, HYD, IEX, MELT, RECOV | 1003 |
| RECOV | 0 | 0 | 0 | 0 | 0 | 0 | CONC, CRYS, EXT, HYD, IEX, MELT | 1003 |
| EFFL | 76.32 | 15.26 | 0 | 61.06 | 0 | 0 | CONC, CRYS, EXT, HYD, IEX, MELT, RECOV | 1079 |

Atom economy (Trost 1991):
- PPA_FORM: PPA 1 (desired)
- E_TMP: TMP 0.6683, HCL 0.1415, H3PO4 0.1902
- E_THDP: THDP 0.8235, HCL 0.1415, H2O 0.03496
- E_TTP: TTP 0.7275, HCL 0.1052, H3PO4 0.1414, H2O 0.02599
- E_TETP: TETP 0.8428, HCL 0.1052, H2O 0.05198
- T_THDP: THDP 0.8124, H3PO4 0.1876
- T_TTP: TTP 0.7201, H3PO4 0.2799
- T_TETP: TETP 0.6653, H3PO4 0.3347
- H_TETP: TTP 0.8373, H3PO4 0.1627
- H_TTP: THDP 0.8124, H3PO4 0.1876
- H_THDP: TMP 0.7785, H3PO4 0.2215
- H_PPA: H3PO4 1 (desired)
- NEUT_P: NA2HPO4 0.7976, H2O 0.2024
- NEUT_HCL: NACL 0.7644, H2O 0.2356
