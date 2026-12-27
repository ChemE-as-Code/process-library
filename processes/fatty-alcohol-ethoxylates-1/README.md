# Fatty alcohol ethoxylate, C12-14 with 7 EO (design brief only)

> **AI-generated research output, not engineering advice.** This brief was written by an AI coding
> agent (Claude Code) under human direction and has had no independent human review. Do not use it
> for construction, operation, procurement or safety decisions. It comes with no warranty.

**This folder holds a design brief, not a process.** It has no mass or energy balance of a plant, no
flowsheet, no life cycle dataset and no reviewed design. Calculation maturity and review are not
assessed, and the library does not count the product as covered.

The product is a nonionic surfactant for detergents: a linear C12-14 fatty alcohol with 7 mol of
ethylene oxide (EO) per mol on average. The proposed route is the common one. The alcohol is charged
to a reactor and dried with a little potassium hydroxide as catalyst. EO is dosed under nitrogen at
about 433 K, and the batch is held until the EO has reacted, stripped and neutralised with acetic
acid.

By stoichiometry alone, 1 kg takes 0.386 kg of alcohol and 0.614 kg of EO. The proposed basis is
20 000 t/a on one dedicated batch train.

**EO sets the safety boundary.** It is toxic, its vapour can explode without air, and unreacted EO
that builds up in the reactor can run away. The brief lists the screenings a later design must run.
It gives no safe operating limits.

[DESIGN.md](DESIGN.md) has the sources, the decisions with their assumptions, the alternatives and the
open gaps. The largest gaps are reaction kinetics, EO solubility, energy use and vent treatment.

**Next step:** a person reviews and accepts the brief
([issue #1534](https://github.com/ChemE-as-Code/process-library/issues/1534)). A block flow diagram with
a batch recipe would follow, then a balanced process flow diagram.
