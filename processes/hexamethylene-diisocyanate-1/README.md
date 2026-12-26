# Hexamethylene diisocyanate (HDI)

This public Tier 2 concept estimates the materials and electricity required for
one tonne of liquid HDI monomer per hour at a generic integrated site. It is
unreviewed. The [design record](DESIGN.md) explains the patent basis and
ASSUMED recovery and duty estimates.

Per tonne of HDI, the plant takes 701.43 kg molten hexamethylenediamine,
1200.01 kg liquid phosgene and 2.71 kg chlorobenzene. It exports 880.24 kg
dry hydrogen chloride. The [inventory](lca/README.md) shares burdens between
these two products.

**Phosgene inventory is a major toxic release hazard.** Fresh supply and the
recycle both contribute. The 5.97 kg/h purge goes to dedicated destruction
outside the balance. Destruction efficiency and residual emissions are unknown.
This study provides no safe operating limits, containment design or relief sizing.

Run `cheme run scripts/balance.py` to check mass and atoms, `cheme process build`
to regenerate the BFD and PFD, and `cheme assess lca --check` to check the inventory.
