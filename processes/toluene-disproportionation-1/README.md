# Toluene disproportionation

This concept consumes 9.21 t/h of reformate toluene and makes **3.93 t/h of
benzene and 5.23 t/h of mixed xylenes**. A fixed bed transfers methyl groups
between toluene molecules. Hydrogen circulates to limit catalyst fouling.
The plant boundary ends before xylene isomer separation.

[Design decisions](DESIGN.md) explain the equilibrium check, sharp separations,
utility estimates and allocation. [Process description](process/narrative.md)
follows the streams on the generated [PFD](process/PFD.xml).

Run `cheme run scripts/balance.py` in this folder for the design case and
`cheme assess lca --check` to verify the inventory. This unreviewed concept
does not establish product specifications or plant performance.
