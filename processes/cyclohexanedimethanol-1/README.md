# 1,4-Cyclohexanedimethanol (CHDM)

This unreviewed Tier 2 concept makes **1,385 kg/h molten CHDM** on an assumed
10 kmol/h purified terephthalic acid basis. Methanol released during ester
reduction returns to acid esterification. The model tracks CHDM as one species.
C-101 recovers methanol at 40 kPa using 543 K steam. C-102 purges light esters
overhead at 5.3 kPa and delivers CHDM bottoms. Heavy impurities would accumulate
in the product. The estimated 1.335 kWh/kg heat demand depends on DMT volatility.
The 30/70 cis/trans target needs experimental verification.

See [decisions and limitations](DESIGN.md), [balance](scripts/balance.py),
[block diagram](process/BFD.xml), [process diagram](process/PFD.xml) and
[preliminary inventory](lca/inventory.csv). Run `python3 scripts/balance.py`
for the two column bounds and the stream data. Utilities are partial estimates.
The inventory has unresolved treatment and catalyst burdens.
