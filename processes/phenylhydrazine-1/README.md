# Phenylhydrazine hydrochloride from aniline by diazotisation and bisulfite reduction (design brief)

**This is a design brief only**: no flowsheet, no BFD or PFD, no simulation, no inventory and no coverage tier.
[DESIGN.md](DESIGN.md) compares the routes, selects one and proposes a basis for
[#1582](https://github.com/ChemE-as-Code/process-library/issues/1582). It is an unreviewed concept; a person has
yet to accept it.

Proposed route: aniline is diazotised continuously with sodium nitrite in hydrochloric acid, the benzenediazonium
chloride is run into a hot sodium sulfite/bisulfite liquor and reduced through the phenylhydrazine-N-sulfonate,
the sulfonate is hydrolysed with more hydrochloric acid, and phenylhydrazine **hydrochloride** is salted out,
filtered and dried. The free base is never isolated: it is a carcinogen (EU Carc. 1B) and a skin sensitiser that
decomposes on heating, so the salt is the product form (DESIGN.md D-001). The brine is the main effluent,
4.1 t of sodium chloride and sodium sulfate per t of product by our own stoichiometry, and catalytic
hydrogenation of the diazosulfonate — the variant that halves the sulfate — stays a named variant.
