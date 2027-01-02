# Propylene glycol from refined glycerol

This unreviewed Tier 2 concept (#1519, coverage rank 151) makes 679 kg/h
of industrial MPG on an assumed continuous basis. It connects
[glycerol refining](../glycerol-1/) to an alternative to
[oxide hydration](../propylene-glycol-1/). Crude feed cleanup and USP
qualification are outside the study.

See [design decisions](DESIGN.md), [inventory limits](lca/README.md)
and the generated [BFD](process/BFD.xml) and [PFD](process/PFD.xml).
Run `python3 scripts/balance.py` for separation limits and utility targets.
No plant performance or safety certification is implied.

At design rate E101 preheats hydrogen and E102 supplies 231 kW of
LP steam to MPG finishing. Purchased steam is 5.26 GJ/t MPG and
cooling water removes 7.29 GJ/t (ASSUMED concept, D-005).
