# Volatility study of the C-201 pairs and the heavies stand-in (issue #1946, DESIGN.md D-014)

Inputs and scripts behind the decision of D-014; none of them is the plant's model (that is
`../oxo-butanols-1.inp` and `.bkp`). The Aspen inputs were run in the batch engine of Aspen
Plus V14 (`aspen <name>.inp`, one folder per run); their reports are not committed.

| file | what it is |
|---|---|
| `alpha-nrtl.inp`, `alpha-ideal.inp` | `FLASH2` at 350, 365, 385 and 397 K and a vapour fraction of 0.05 on four liquids from the rectifying section to the bottom (n-butanal 0.6 to 2e-5 mole fraction): the relative volatilities from the K values of the report, with Aspen's NRTL pairs (the plant's `PROP-DATA`) and with an ideal liquid |
| `antoine_alpha.py` | the same ratios from the Antoine fits that NIST's WebBook lists (n-butanal: Seprakova et al., 1959, 304 to 347 K, extrapolated above; n-butanol and isobutanol: Biddiscombe et al., 1963, 362 to 399 K and 353 to 389 K) and from `thermo`'s vapour pressures |
| `dwsim_alpha.py` | the bubble-point K values of DWSIM 9.0.5's NRTL package (run in the `cheme-dwsim` image with its own worker as a module) |
| `c201-scan-nrtl.inp`, `c201-scan-ideal.inp` | C-201 as RADFRAC (the plant's feed and bottoms flow 186.52 kmol/h) at other reflux ratios and stage counts, on Aspen's NRTL pairs and on an ideal liquid; the heavies as n-hexyl acetate |

The scripts print to the terminal; their results are in the tables of D-014.
