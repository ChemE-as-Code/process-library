# 1-Naphthol from tetralin by air oxidation and dehydrogenation (design brief)

**This is a design brief only**: no flowsheet, no BFD or PFD, no simulation, no inventory and no coverage
tier. [DESIGN.md](DESIGN.md) checks the overlap with the rest of the library, registers the sources, compares
the oxidation and dehydrogenation variants, selects a boundary and a basis and lists the open points for
[#1497](https://github.com/ChemE-as-Code/process-library/issues/1497). It is an unreviewed concept; a person
has yet to accept it.

Proposed route: naphthalene selectively hydrogenated to tetralin, tetralin oxidised in the liquid phase with
air through tetralin hydroperoxide to 1-tetralone (with 1-tetralol beside it), the ketone dehydrogenated in
the vapour phase over a sodium-promoted platinum catalyst, and 1-naphthol recovered by crystallisation
because it forms a maximum-boiling azeotrope with the tetralone. The co-product is a hydrogen-rich off-gas.

The route carries **no nitration, no aromatic amine and no alkali fusion**: neither 2-naphthylamine nor
2-naphthol can arise from this chemistry (DESIGN.md section 8). The older route through 1-naphthylamine is a
known alternative that this brief does not cover, because no open source for it was available to this work.
