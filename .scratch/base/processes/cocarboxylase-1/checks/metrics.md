# Green metrics, case design

Per kg of PROD (component THDP4W): 0.252524 kg/h.

| metric | kg/kg |
|---|---|
| PMI | 898.3 |
| PMI reagents | 17.17 |
| PMI solvents | 1.221 |
| PMI water | 861.5 |
| PMI consumables | 18.44 |
| PMI unclassified | 0 |
| complete E-factor (cEF = PMI - 1) | 897.3 |
| simple E-factor (sEF, no solvents or water) | 34.61 |
| solvent intensity | 1.221 |
| water intensity | 861.5 |

Solvents leaving the plant (kg/kg): other waste 1.218, in product 0.002498

Classes: H2O water (formula H2O); H3PO4 reagents (reactant of PPA_FORM); P2O5 reagents (reactant of PPA_FORM); THIA reagents (reactant of E_TMP); TOA reagents (declared pmi_class reagent); MIBC solvents (declared pmi_class solvent); NAOH reagents (reactant of NEUT_P); HCL reagents (reactant of NEUT_HCL); MEOH solvents (declared pmi_class solvent)

Consumables (kg/kg): strong-acid-resin 0.2551, weak-base-resin 0.02837, ferric-chloride 18.16

Left out (utilities): POWER, MPS, LPS.

| step | PMI (kg/kg final product) | reagents | solvents | water | consumables | unclassified | upstream | cumulative PMI |
|---|---|---|---|---|---|---|---|---|
| MELT | 9.12 | 8.455 | 0 | 0.6652 | 0 | 0 | CONC, EXT, HYD, IEX | 872.2 |
| HYD | 22.22 | 0 | 0 | 22.22 | 0 | 0 | CONC, EXT, IEX, MELT | 872.2 |
| EXT | 63.44 | 6.387 | 0.01648 | 57.04 | 0 | 0 | CONC, HYD, IEX, MELT | 872.2 |
| IEX | 777.4 | 0.9152 | 0 | 776.5 | 0 | 0 | CONC, EXT, HYD, MELT | 872.2 |
| CONC | 0 | 0 | 0 | 0 | 0 | 0 | EXT, HYD, IEX, MELT | 872.2 |
| CRYS | 1.204 | 0 | 1.204 | 0 | 0 | 0 | CONC, EXT, HYD, IEX, MELT, RECOV | 873.4 |
| RECOV | 0 | 0 | 0 | 0 | 0 | 0 | CONC, CRYS, EXT, HYD, IEX, MELT | 873.4 |
| EFFL | 6.44 | 1.418 | 0 | 5.022 | 0 | 0 | CONC, CRYS, EXT, HYD, IEX, MELT, RECOV | 879.9 |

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
- NEUT_P1: NAH2PO4 0.8695, H2O 0.1306
