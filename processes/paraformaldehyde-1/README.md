# Paraformaldehyde flakes

This unreviewed Tier 2 concept makes 1 t/h of 95 wt% flakes from 50 wt%
formalin. The plant returns both condensates and the scrubber liquor to
the formalin supplier. This choice makes gross feed demand particularly
sensitive to formaldehyde in the second vapour.

See [design decisions and evidence](DESIGN.md), [flowsheet](process/flowsheet.yaml)
and [inventory](lca/dataset.yaml). Run `cheme run scripts/balance.py` for the
component closure test. Heat covers water evaporation only. Neither product
reactivity nor safe dryer operation has been demonstrated.
