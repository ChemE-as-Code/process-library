# Sodium tripolyphosphate

This unreviewed concept produces about 3.68 t/h of anhydrous technical STPP
from purified acid and 50% caustic soda. The plant dries the neutralised salts
in a spray tower, condenses them in a rotary kiln and returns filtered fines
before cooling and milling.

[Design decisions](DESIGN.md) explain the phase target, utility budget and
missing purification burden. The [PFD](process/PFD.xml) and [inventory](lca/dataset.yaml)
use the same [specified balance](scripts/balance.py). Run
`cheme run scripts/balance.py` to print the design case. No simulator or
plant performance validation is claimed.
