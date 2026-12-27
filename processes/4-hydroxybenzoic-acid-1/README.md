# 4-Hydroxybenzoic acid

A [design brief](DESIGN.md) for
[#1597](https://github.com/ChemE-as-Code/process-library/issues/1597): 4-hydroxybenzoic acid by
Kolbe-Schmitt carboxylation of dry potassium phenolate with carbon dioxide, water take-up,
acidification with hydrochloric acid, crystallisation and extraction of the phenol from the
acidified mother liquor. The basis is 10 kt/a at a
generic site (ASSUMED, for sizing arithmetic only).

Potassium, not sodium, is what makes the para acid; the counterpart with sodium is
[`salicylic-acid-1`](../salicylic-acid-1/). Because the carboxylation gives the dipotassium salt,
one phenol comes back per molecule made that way, and that phenol is condensed out of the
circulating gas and recycled. Nearly all the phenolate reacts: at least 90 to 96 % by the
potassium balance of the two patent charges, 92 to 98 % once the dissolved acid and the salicylic
acid this brief assumes are counted as reacted as well. What the dipotassium salt limits is the
acid per phenolate charged, 55 to 59 %, and with it the caustic potash. The "65 % conversion" the
patents state counts the phenol their own reaction releases as phenolate that did not react; the
three readings are kept apart in DESIGN.md D-004 and printed separately by the script.

Per tonne of isolated acid, the computed balance needs 706 kg of fresh phenol, 687 kg of KOH,
329 kg of CO2 and 469 kg of HCl (the stoichiometric 447 kg plus an assumed 5 % excess), and sends
out 913 kg of potassium chloride, the 22 kg of unreacted acid and 221 kg of water of
neutralisation in the mother liquor. Both sides of the balance total 2191 kg. The theoretical
minimum is 681 kg of phenol and 319 kg of CO2.

This is an unreviewed concept. It has no flowsheet, simulation, inventory or coverage tier, and a
person has not accepted it yet. Kinetics, heats of reaction, utilities, the solubility curve and
the fate of the potassium brine are open. The parabens (the methyl, ethyl, propyl, butyl and
benzyl esters) are described as a downstream variant, not designed.

The numbers come from one script without dependencies:

```sh
python3 scripts/stoichiometry.py
```
