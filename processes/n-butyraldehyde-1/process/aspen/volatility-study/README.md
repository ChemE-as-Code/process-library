# Volatility study of n-butanal / isobutanal (issue #1945, DESIGN.md D-013)

Inputs and scripts behind the decision of D-013; none of them is the plant's model (that is
`../n-butyraldehyde-1.inp` and `.bkp`). The Aspen inputs were run in the batch engine of Aspen
Plus V14 (`aspen <name>.inp`, one folder per run); their reports are not committed.

| file | what it is |
|---|---|
| `alpha-nrtl.inp`, `alpha-ideal.inp` | `FLASH2` at 337.35, 345, 355 and 366.25 K and a vapour fraction of 0.05, at isobutanal mole fractions 0.05, 0.5 and 0.95: the relative volatility from the K values of the report, with Aspen's NRTL pair (the plant's `PROP-DATA`) and with an ideal liquid |
| `c102-ideal-r110.inp`, `c102-ideal-r100.inp` | the plant's RADFRAC C-102 (94 stages, feed stage 78) on an ideal liquid, at reflux 110 (the design) and 100 |
| `c102-nrtl-liquid-feed-r110.inp`, `c102-ideal-liquid-feed-r100.inp` | the same column with the feed as the liquid the stripper delivers (373.4 K at 5 MPa, let down to the feed stage by the column), instead of 200 kPa(a), where it is a vapour; the source of C-102's design duties since D-014 |
| `feed_flash.py` | the let-down of that liquid to 200 kPa(a) on an ideal liquid with `thermo` (bubble and dew point, temperature and vapour fraction after the valve): the check of DWSIM's S17 in D-014 |
| `thermo_alpha.py` | the ratio of the two vapour pressures of `thermo` (Wagner-McGarry for both) |
| `antoine_alpha.py` | the same ratio from the Antoine fits that NIST's WebBook lists for the two butanals (their basis: Seprakova et al., 1959; 304 to 347 K and 286 to 336 K) |
| `dwsim_alpha.py` | the bubble-point K values of DWSIM 9.0.5's NRTL package (run in the `cheme-dwsim` image with its own worker as a module) |

The scripts print to the terminal; their results are in the table of D-013, `feed_flash.py`'s
in D-014.
