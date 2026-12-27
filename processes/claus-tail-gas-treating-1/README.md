# Claus tail gas treating by hydrogenation and amine absorption (SCOT type)

A [design brief](DESIGN.md) for the reduction-absorption tail gas unit behind a Claus plant
([#1532](https://github.com/ChemE-as-Code/process-library/issues/1532)): route comparison, boundary,
design basis and a hand sulfur balance on the Claus tail gas of
[sulfur-recovery-1](../sulfur-recovery-1/). Balance case: 99.95 % overall sulfur recovery and
1.1 kg SO2 per t of sulfur after incineration, on partly ASSUMED conversions.

This is an unreviewed concept. It has no flowsheet, simulation, inventory or coverage tier.

The numbers come from one script without dependencies:

```sh
python3 scripts/sulfur_balance.py
```
