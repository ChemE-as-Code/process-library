# Liquid ammonia from coal

Tier 2 concept, unreviewed. The [flowsheet](process/flowsheet.yaml) takes
delivered coal through slurry gasification, sour shift, cold methanol cleanup,
liquid nitrogen wash and refrigerated ammonia synthesis. At the ASSUMED
1000 t/d scale each tonne of NH3 requires 0.971 t dry coal and vents
2.59 t fossil CO2. No urea or sulfur credit applies.

[Design basis](DESIGN.md) · [Block diagram](process/BFD.xml) ·
[Process diagram](process/PFD.xml) · [Inventory](lca/inventory.csv)

Run `cheme run scripts/balance.py` to check mass and atoms. The coal assay,
pure ASU feeds, complete conversions, perfect recycle and aggregate electricity
are ASSUMED. OPEN items include plant data, trace contaminants, solvent losses,
purge, wash reject, thermal integration and treatment of slag and acid gas.
The Atlas grade markets link oxygen and liquid nitrogen to [asu-1](../asu-1/README.md).
Direct CO2 and electricity (2.16 GJ/t) both fall below the IEA benchmarks
because the model assumes perfect recovery and buys the ASU gases externally. Sour water is
represented by water alone. The gate inventory excludes upstream burdens and
external treatment. The direct result cannot establish a lifecycle footprint.
