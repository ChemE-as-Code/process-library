# Formamide from methyl formate and ammonia (design brief)

**This is a design brief only**: no flowsheet, no BFD or PFD, no simulation, no inventory and no coverage tier.
[DESIGN.md](DESIGN.md) compares the routes, selects one and proposes a basis for
[#1593](https://github.com/ChemE-as-Code/process-library/issues/1593). It is an unreviewed concept; a person has yet
to accept it.

Proposed case: carbon monoxide and recycled methanol form methyl formate (the section already designed in
[`formic-acid-1`](../formic-acid-1/)), which reacts with ammonia from [`ammonia-1`](../ammonia-1/) in a cooled loop reactor
at about 55 °C without a catalyst. Methanol is distilled off and returned; formamide of at least 99.5 wt% is finished under
vacuum. The assumed scale is 4.5 t/h (36 kt/a). By stoichiometry one kg of formamide takes 0.622 kg of carbon monoxide and
0.378 kg of ammonia, while 0.711 kg of methanol circulates.

The direct synthesis from carbon monoxide and ammonia over an alkoxide catalyst, and a reaction column instead of the
loop reactor, are variants for later entries.
