# ADM1 digester design basis

## D-001. Use the individual BSM2 digester

The constant feed uses the MATLAB column of the BSM2 SS modular sheet
after the ASM-to-ADM interface. The liquid and gas initial states use
the released `DIGESTERINIT` snapshot. The feed is 178.467444 m³/day at
35 °C. The reactor is well mixed, with 3,400 m³ of liquid and 300 m³ of
headspace. Liquid HRT is 19.05 days. The case boundary excludes the upstream
ASM model, sludge thickening and the downstream digestate treatment.

The source is the [IWA BSM2 R2019b release](https://github.com/wwtmodels/Benchmark-Simulation-Models/releases/tag/BSM2_vR2019b).
`inputs/baseline.json` records the release digest and locations of the
inputs. The unit model is QSDsan's ADM1 and AnaerobicCSTR.

## D-002. Preserve the gas and liquid reporting bases

The gas flow uses wet biogas at the modeled temperature and 1.013 bar,
consistent with the release's gas output. Wet and dry methane percentages
differ by whether water vapor contributes to the denominator. The vapor
pressure calculation follows the IWA benchmark. The digestate pH is a
dimensionless value from QSDsan's liquid acid–base calculation.

## D-003. Publish the end of a dynamic run

The default run integrates for 500 days with BDF. The shared run record
describes numerical completion of that interval. The local verification
compares its final instantaneous values with an independently saved direct
QSDsan run using the same inputs and solver settings.
