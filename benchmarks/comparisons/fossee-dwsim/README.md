# FOSSEE DWSIM flowsheets: candidates for comparison

**Status: screening, no comparison yet.** The FOSSEE project (IIT Bombay) publishes
[completed DWSIM flowsheets](https://dwsim.fossee.in/flowsheeting-project/completed-flowsheet)
rebuilt by students and practitioners from textbooks, reports and papers: 275 on 2027-01-01,
each with a DWSIM file (`.dwxmz`) and a PDF abstract, under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) as the site states. They are
DWSIM models, the simulator the library's own cross-checks run, so they are a second source of
independent models beside UNRAVEL (ADR 0080).

`candidates.yaml` lists the 75 flowsheets whose title names a product the library designs (45
library processes), with the route as far as the title states it. The other 200 are separation
studies (azeotropic, extractive and pressure-swing distillation of binary and ternary systems)
and thermodynamic cycles (refrigeration, liquefaction, power), which have no library process to
compare with.

## What the pilot showed

One flowsheet was read (2027-01-01): No. 26, mono propylene glycol from propylene oxide, picked
because UNRAVEL and the library differ by a factor of two on its steam. The DWSIM file holds
converged results that are easy to read (material streams with flow, temperature, pressure and
composition; energy streams in kW; the unit operations). But the model is at teaching scale: 1.25
t/h of MPG, about one mole of water per mole of propylene oxide at 1 bar instead of the
industrial large water excess, conversion reactors, no evaporation train, and the same train
drawn twice (shortcut and rigorous column). It confirms the stoichiometry and says nothing about
the utilities.

So the FOSSEE flowsheets cannot be compared as they come. Each needs screening first:

- industrial or teaching scale, and the conditions against the library design's;
- recycles closed (a feed-to-product ratio only means something with them closed);
- utilities present (heaters, coolers, column duties), and which;
- property package appropriate to the system (the pilot uses Raoult's law for water and glycols).

## Open question for the owner: the licence

The library publishes under CC BY 4.0; FOSSEE is CC BY-SA 4.0. The library's rules allow facts
and numbers from a source in our own form with a citation, and forbid openly licensed material
whose licence does not allow publication under the library's (CLAUDE.md). A comparison that
cites a handful of values per flowsheet is facts. Extracting whole stream tables into a
`reference.json`, as the UNRAVEL folder does with a CC BY source, may amount to an adapted
database under the share-alike term. Until that is decided, nothing of the flowsheet files is
stored here: `candidates.yaml` holds titles, years and links only.

## Next steps

1. Decide the licence question above.
2. Screen the candidates (the four points above), starting with the processes UNRAVEL also covers
   or that have several FOSSEE flowsheets (ethylene glycol 3, styrene 4, methanol 4, ammonia 3,
   ethylbenzene 3, HDA 3, DME 3).
3. For the flowsheets that pass, pairs and bands frozen first, as in `../unravel/`.
