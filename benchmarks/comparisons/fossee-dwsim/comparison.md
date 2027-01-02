# Fresh feed per kg of product

Plant rates before allocation, kg/kg. Difference is relative to FOSSEE. See [pairs](pairs.yaml) for feed bases, stream tags and sources and [screening](README.md) for exclusions. These are model comparisons.

| No. | Process | Library expression | Library | FOSSEE | Difference | Band |
|---:|---|---|---:|---:|---:|---|
| 187 | 1-4-butanediol-1 | feed:ACET / product:BDOP | 0.3073 | 0.7427 | -58.6% | large |
| 52 | acetone-ipa-1 | feed:IPA / product:ACEP | 1.038 | 1.965 | -47.2% | large |
| 63 | acetone-ipa-1 | feed:IPA / product:ACEP | 1.038 | 1.194 | -13.1% | differs |
| 35 | asu-1 | feed:AIR / product:GOXP | 5.433 | 5.549 | -2.1% | agrees |
| 41 | cyclohexane-1 | feed:BZF / product:CYHP | 0.9308 | 1.228 | -24.2% | differs |
| 201 | cyclohexane-1 | feed:BZF / product:CYHP | 0.9308 | 0.9364 | -0.6% | agrees |
| 98 | dimethyl-ether-1 | feed:MEOHF / product:DMEP | 1.392 | 1.4 | -0.5% | agrees |
| 203 | dimethyl-ether-1 | feed:MEOHF / product:DMEP | 1.392 | 1.412 | -1.5% | agrees |
| 43 | ethylbenzene-1 | feed:benzene / product:ethylbenzene | 0.7374 | 0.7358 | +0.2% | agrees |
| 182 | ethylbenzene-1 | feed:benzene / product:ethylbenzene | 0.7374 | 0.7409 | -0.5% | agrees |
| 32 | hda-1 | feed:TOLF / product:BENZENE | 1.234 | 1.212 | +1.8% | agrees |
| 45 | methanol-1 | feed:SYNGAS / product:MEOH | 1.261 | 1.215 | +3.8% | agrees |

## Large differences

- **187** FOSSEE exports propargyl alcohol at S-38 and unhydrogenated butynediol at S-34 and S-32. Those streams consume acetylene but contribute nothing to S-29. The library sends most acetylene into butynediol and carries it through hydrogenation to the diol (1-4-butanediol-1 DESIGN.md D-004 and D-005). The difference reflects selectivity and recovery.
- **52** The FOSSEE outlets named side product and Hydrogen both carry substantial acetone outside the ACETONE denominator. The "side product" stream also carries away about 57 t/h of the 519 t/h of isopropanol fed. The library chills the effluent and washes the flash gas to recover acetone before purification (acetone-ipa-1 DESIGN.md D-006). Counting only the isolated product makes the FOSSEE feed intensity much higher.
