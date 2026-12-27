# E-201 phase study (issue #1959, DESIGN.md D-015)

Not the plant's model (that is `../polybutadiene-1.inp` and `.bkp`). `e201-phases.inp` takes the
plant model's components, Peng-Robinson and feed S13, splits S13 into three equal parts and
condenses each to 313.15 K (10 kPa pressure drop): with a two-phase flash (E201A, as the plant
model), with a three-phase flash (E201B), and after a three-phase flash of the inlet at its own
state (PRE, then E201C). Run in the batch engine of Aspen Plus V14 (`aspen e201-phases.inp`); the
report is not committed. Results (duties times three, for the whole of S13) are in D-015.
