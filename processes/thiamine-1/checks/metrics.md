# Green metrics, case design

Per kg of THCL (component THCL): 250 kg/h.

| metric | kg/kg |
|---|---|
| PMI | 30.8 |
| PMI reagents | 7.887 |
| PMI solvents | 3.09 |
| PMI water | 19.83 |
| PMI consumables | 0 |
| PMI unclassified | 0 |
| complete E-factor (cEF = PMI - 1) | 29.8 |
| simple E-factor (sEF, no solvents or water) | 6.887 |
| solvent intensity | 3.09 |
| water intensity | 19.83 |

Solvents leaving the plant (kg/kg): recovered 3.159, incinerated 0.3993, other waste 0.4936, in product 0.001832

Classes: ACN reagents (reactant of APN); NH3 reagents (reactant of APN); MF reagents (reactant of FORM); MEOH solvents (declared pmi_class solvent); NAOME reagents (reactant of FORM); OCA reagents (reactant of ENAM); HCL reagents (reactant of NEUT1); H2O water (formula H2O); AMDHCL reagents (reactant of LIB); DEK solvents (declared pmi_class solvent); NAOH reagents (reactant of HYD); NBUOH solvents (declared pmi_class solvent); ABL reagents (reactant of CHL); CL2 reagents (reactant of CHL); HOAC reagents (reactant of OPEN); EA solvents (declared pmi_class solvent); CS2 reagents (reactant of DTC); H2O2 reagents (reactant of OX); ETOH solvents (declared pmi_class solvent)

Left out (utilities): POWER, MPS, HWT.

| step | PMI (kg/kg final product) | reagents | solvents | water | consumables | unclassified | upstream | cumulative PMI |
|---|---|---|---|---|---|---|---|---|
| APN | 0.769 | 0.769 | 0 | 0 | 0 | 0 | - | 0.769 |
| FORM | 2.437 | 1.318 | 1.119 | 0 | 0 | 0 | APN | 3.206 |
| ENAM | 10.04 | 0.4298 | 0 | 9.615 | 0 | 0 | APN, CK, FORM, PYR | 18.47 |
| PYR | 3.029 | 1.511 | 1.518 | 0 | 0 | 0 | APN, CK, ENAM, FORM | 18.47 |
| GDA | 0.9103 | 0.1913 | 0.1451 | 0.5739 | 0 | 0 | APN, CK, ENAM, FORM, PYR | 19.38 |
| CK | 2.188 | 1.578 | 0.1124 | 0.4976 | 0 | 0 | - | 2.188 |
| THIA | 5.18 | 1.03 | 0 | 4.15 | 0 | 0 | APN, CK, ENAM, FORM, GDA, OXID, PYR, SALT, SOLV | 30.8 |
| OXID | 4.138 | 0.4017 | 0 | 3.736 | 0 | 0 | APN, CK, ENAM, FORM, GDA, PYR, SALT, SOLV, THIA | 30.8 |
| SALT | 1.195 | 0.3066 | 0 | 0.8889 | 0 | 0 | APN, CK, ENAM, FORM, GDA, OXID, PYR, SOLV, THIA | 30.8 |
| SOLV | 0.9129 | 0.351 | 0.1959 | 0.366 | 0 | 0 | APN, CK, ENAM, FORM, GDA, OXID, PYR, SALT, THIA | 30.8 |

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
- NEUT_W1: NACL 0.7644, H2O 0.2356
- NEUT_W2: NA2SO4 0.7977, H2O 0.2023
- NEUT_F: NACL 0.7644, H2O 0.2356

Reaction mass efficiency (Constable et al. 2002):
- RT1: DTC 0.8442 (415.45 kg/h formed from 492.135 kg/h of CK, CS2, GDA)
- RS: THCL 0.6197 (252.785 kg/h formed from 407.914 kg/h of HCL, TSUL)
