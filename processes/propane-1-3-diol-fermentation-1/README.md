# 1,3-Propanediol by aerobic fermentation of glucose

This unreviewed Tier 2 concept makes 2500 kg/h of 99.7 wt% 1,3-propanediol
(20 kt/a product, 19.95 kt/a contained) from 5.6 t/h of glucose in a 70 wt%
syrup. An engineered *E. coli* takes the glucose to 135 g/L of the diol; the
cells are washed off by microfiltration, a three-effect evaporator and a
dehydration column take the water out, and a vacuum column distils the product
away from the glycerol and the medium salts.

Two numbers carry the entry. The route's ceiling is 1.5 kmol of the diol per
kmol of glucose (0.634 kg/kg), which is our own redox balance; the design point
of 0.460 kg/kg is 72.6 % of it and sits inside the yield band the patent family
claims. Everything else - every recovery, every duty, the medium, the batch
time and the capacity - is ASSUMED.

See [design decisions and evidence](DESIGN.md), [flowsheet](process/flowsheet.yaml)
and [inventory](lca/dataset.yaml). Run `cheme run scripts/balance.py` for the
duties. Neither column split is computed from a vapour-liquid equilibrium, the
off-gas carries no water vapour, and the product's colour and conductivity -
what the fibre grades are bought on - are not demonstrated.
