# Green metrics, case design

Per kg of THCL (component THCL): 250 kg/h.

| metric | kg/kg |
|---|---|
| PMI | 25.47 |
| PMI reagents | 6.879 |
| PMI solvents | 3.233 |
| PMI water | 15.36 |
| PMI consumables | 0 |
| PMI unclassified | 0 |
| complete E-factor (cEF = PMI - 1) | 24.47 |
| simple E-factor (sEF, no solvents or water) | 5.879 |
| solvent intensity | 3.233 |
| water intensity | 15.36 |

Solvents leaving the plant (kg/kg): recovered 2.767, incinerated 0.4826, other waste 0.8374, in product 0.002674

Classes: ACN reagents (reactant of APN); NH3 reagents (reactant of APN); MF reagents (reactant of FORM); MEOH solvents (declared pmi_class solvent); NAOME reagents (reactant of FORM); OCA reagents (reactant of ENAM); HCL reagents (reactant of NEUT1); H2O water (formula H2O); AMDHCL reagents (reactant of LIB); DEK solvents (declared pmi_class solvent); NAOH reagents (reactant of HYD); NBUOH solvents (declared pmi_class solvent); ABL reagents (reactant of CHL); CL2 reagents (reactant of CHL); HOAC reagents (reactant of OPEN); EA solvents (declared pmi_class solvent); CS2 reagents (reactant of DTC); H2O2 reagents (reactant of OX); ETOH solvents (declared pmi_class solvent)

Left out (utilities): POWER, MPS.

| step | PMI (kg/kg final product) | reagents | solvents | water | consumables | unclassified | upstream | cumulative PMI |
|---|---|---|---|---|---|---|---|---|
| APN | 0.526 | 0.526 | 0 | 0 | 0 | 0 | - | 0.526 |
| FORM | 1.76 | 0.9923 | 0.7675 | 0 | 0 | 0 | APN | 2.286 |
| ENAM | 9.51 | 0.3235 | 0 | 9.186 | 0 | 0 | APN, CK, FORM, PYR | 17.01 |
| PYR | 2.956 | 1.475 | 1.481 | 0 | 0 | 0 | APN, CK, ENAM, FORM | 17.01 |
| GDA | 1.475 | 0.2667 | 0.1415 | 1.067 | 0 | 0 | APN, CK, ENAM, FORM, PYR | 18.49 |
| CK | 2.264 | 1.569 | 0.1117 | 0.5836 | 0 | 0 | - | 2.264 |
| THIA | 5.149 | 1.024 | 0 | 4.125 | 0 | 0 | APN, CK, ENAM, FORM, GDA, OXID, PYR, SALT, SOLV | 25.47 |
| OXID | 0.7986 | 0.3993 | 0 | 0.3993 | 0 | 0 | APN, CK, ENAM, FORM, GDA, PYR, SALT, SOLV, THIA | 25.47 |
| SALT | 0.3047 | 0.3047 | 0 | 0 | 0 | 0 | APN, CK, ENAM, FORM, GDA, OXID, PYR, SOLV, THIA | 25.47 |
| SOLV | 0.731 | 0 | 0.731 | 0 | 0 | 0 | APN, CK, ENAM, FORM, GDA, OXID, PYR, SALT, THIA | 25.47 |

Atom economy (Trost 1991):
- APN: APN 1 (desired)
- BIS: BIS 1 (desired)
- FORM: FNA 0.6064, MEOH 0.3936
- NEUT1: NACL 0.6459, MEOH 0.3541
- ENAM: EN 0.7551, NACL 0.1872, H2O 0.05772
- PYR: FAMP 0.5657, OCA 0.4343
- LIB: AMD 0.391, NACL 0.3934, MEOH 0.2157
- HYD: GDA 0.6702, HCOONA 0.3298
- CHL: CLABL 0.8168, HCL 0.1832
- OPEN: CK 0.8023, CO2 0.1977
- DTC: DTC 1 (desired)
- CYC: TT 0.7544, HOAC 0.1528, HCL 0.09279
- NEUT_HCL: NACL 0.7644, H2O 0.2356
- NEUT_AC: NAOAC 0.8199, H2O 0.1801
- OX: TSUL 0.9096, H2O 0.09043
- SALT: THCL 0.7747 (desired), H2SO4 0.2253
- NEUT_Q: NAOAC 0.8199, H2O 0.1801
- NEUT_QH: NACL 0.7644, H2O 0.2356
- NEUT_F: NACL 0.7644, H2O 0.2356

Reaction mass efficiency (Constable et al. 2002):
- RT1: DTC 0.8442 (412.938 kg/h formed from 489.159 kg/h of CK, CS2, GDA)
- RS: THCL 0.6197 (251.256 kg/h formed from 405.447 kg/h of HCL, TSUL)
