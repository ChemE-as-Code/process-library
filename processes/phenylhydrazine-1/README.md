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
4.1 to 4.4 t of sodium chloride and sodium sulfate per t of product by our own stoichiometry, and catalytic
hydrogenation of the diazosulfonate — the variant that halves the sulfate — stays a named variant.

The sulfur and neutralisation figures are given as a **range, not a single balance**. No source read says
how much of the product the mother liquor carries off, and that unknown moves them: the brief reports a
limiting case L (every mole of sulfite above the isolated product vented as sulfur dioxide) beside a
dissolved-product case R (the tenth of the product that stays dissolved counted as having consumed its
sulfite), and bounds the other end with a full-conversion case F, which R does not: R is an estimate between
L and F, not the far bound. Closing the range needs a solubility measurement nobody has published
(DESIGN.md sections 5, 7 and 9). The product that leaves with the liquor is 111 kg per t of isolated product
as the dissolved **hydrochloride** and 83 kg/t as the **free base** once the liquor is neutralised; the two
are the same stream before and after neutralisation, and only one of them may be counted, because the
chloride of the difference is already in the brine's sodium chloride.

The diazotisation is bounded on both sides — the diazonium salt decomposes if it is warm and the nitrosating
agent accumulates if it is cold — and the 3-5 °C of the brief is provisional until a thermal screening fixes
both limits (DESIGN.md section 8).
