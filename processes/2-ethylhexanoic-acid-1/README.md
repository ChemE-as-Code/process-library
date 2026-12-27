# 2-Ethylhexanoic acid

A [design brief](DESIGN.md) for
[#1580](https://github.com/ChemE-as-Code/process-library/issues/1580): 2-ethylhexanoic acid from
purchased n-butanal by aldol condensation, selective hydrogenation over palladium, oxidation with
oxygen and vacuum distillation. The basis is 30 kt/a at a generic EU site (ASSUMED).

Theoretical minimum per kg of acid: 1.000 kg n-butanal, 0.014 kg hydrogen and 0.111 kg oxygen, with
0.125 kg of water formed. This is stoichiometry, not a plant consumption.

This is an unreviewed concept. It has no flowsheet, simulation, inventory or coverage tier, and a
person has not accepted it yet. Oxidation by-products, column design and utilities are open. The
acid is classified in the EU as toxic to reproduction (Repr. 1B, H360D).

The numbers come from one script without dependencies:

```sh
python3 scripts/stoichiometry.py
```
