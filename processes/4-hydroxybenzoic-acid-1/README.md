# 4-Hydroxybenzoic acid

A [design brief](DESIGN.md) for
[#1597](https://github.com/ChemE-as-Code/process-library/issues/1597): 4-hydroxybenzoic acid by
Kolbe-Schmitt carboxylation of dry potassium phenolate with carbon dioxide, water take-up, phenol
extraction, acidification with hydrochloric acid and crystallisation. The basis is 10 kt/a at a
generic site (ASSUMED, for sizing arithmetic only).

Potassium, not sodium, is what makes the para acid; the counterpart with sodium is
[`salicylic-acid-1`](../salicylic-acid-1/). Because the carboxylation gives the dipotassium salt,
one phenol comes back per molecule made and only about 60 to 65 % of the phenolate converts per
pass, so the released phenol is condensed out of the circulating gas and recycled.

Per tonne of isolated acid, the computed balance needs 706 kg of fresh phenol, 687 kg of KOH,
329 kg of CO2 and 469 kg of HCl, and sends out 913 kg of potassium chloride in the mother liquor.
The theoretical minimum is 681 kg of phenol and 319 kg of CO2.

This is an unreviewed concept. It has no flowsheet, simulation, inventory or coverage tier, and a
person has not accepted it yet. Kinetics, heats of reaction, utilities, the solubility curve and
the fate of the potassium brine are open. The parabens (the methyl, ethyl, propyl, butyl and
benzyl esters) are described as a downstream variant, not designed.

The numbers come from one script without dependencies:

```sh
python3 scripts/stoichiometry.py
```
