# Tetrafluoroethylene by pyrolysis of chlorodifluoromethane (design brief)

**This is a design brief only**: no flowsheet, no BFD or PFD, no simulation, no inventory and no coverage tier.
[DESIGN.md](DESIGN.md) compares the routes, selects one and proposes a basis for
[#1594](https://github.com/ChemE-as-Code/process-library/issues/1594). It is an unreviewed concept; a person has yet to accept it.

Proposed route: purchased chlorodifluoromethane (HCFC-22) is cracked in superheated steam to tetrafluoroethylene (TFE) and
hydrogen chloride, the gas is quenched, washed and dried, and TFE is distilled out; the unreacted HCFC-22 returns to the
reactor. By stoichiometry 1 kg of TFE needs 1.729 kg of HCFC-22 and gives 0.729 kg of hydrogen chloride.

Hexafluoropropene (HFP) is counted only as the small by-product of this reactor. Making it on purpose from TFE is deferred.
No library process makes HCFC-22 yet, and the by-products HFC-23 and octafluorocyclobutane are strong greenhouse gases
whose real losses are not known from any plant source read.
