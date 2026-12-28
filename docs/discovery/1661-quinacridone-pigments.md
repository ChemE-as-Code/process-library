# Quinacridone pigments

Discovery proposal for [#1661](https://github.com/ChemE-as-Code/process-library/issues/1661), pending review under #306 and #174.

Choose **unsubstituted linear quinacridone, conditioned to the gamma form**. Aniline gives a direct link to existing feed production and avoids introducing substitution as another variable when comparing finishes. Stop at dried powder because crude mass alone cannot distinguish grades with different crystal structures and particle sizes [1, 4, 5].

| Variant | How the comparison changes |
| --- | --- |
| Crude pigment | Stop at washed oxidation cake, report dry equivalent and entrained liquor separately. This isolates synthesis cost but omits grade development. |
| Pigment Red 122 | Use p-toluidine for the 2,9-dimethyl derivative. Recalculate molecular masses and qualify its finish separately [1]. |

## Route selection

| Route | Evidence and consequence |
| --- | --- |
| Succinosuccinate, alkaline solution oxidation (choice) | Condense the diethyl ester with aniline in a high-boiling liquid, thermally close both rings, isolate dihydroquinacridone and oxidize in alkaline alcoholic liquor with air [1–3]. Model gas transfer and allow precipitation as oxidation proceeds. |
| Same thermal route, solid oxidation | Retain the intermediate as solid in a liquid medium [1, 8]. Use a separate reactor case because surface area and solids contacting replace the solution mass-transfer basis. Oxidant and extent of dissolution are **OPEN**. |
| Diarylaminoterephthalic acid | Oxidize the condensation intermediate before cyclization and hydrolyse the esters. Polyphosphoric acid promotes closure of the diacid [1, 6]. Quenching and phosphate recovery or disposal replace the final oxidation train. |
| Quinone and mixed crystals | A quinone precursor can supply quinacridonequinone [1]. Alternatively, partial oxidation of pigment generates that component in situ [7]. Specify solid-solution composition and phase analysis before balancing. The historical chromate example adds a separate chromium waste problem. |

## Boundary and basis

| Item | Proposed basis |
| --- | --- |
| Functional unit | **Choice** — 1 t dry conditioned pigment at the factory gate, before packaging or formulation. |
| Product release | **Choice** — gamma by powder X-ray diffraction. **ASSUMED** screening target of 0.2–0.8 µm mean particle size from a modified gamma grade [5]. **OPEN** measurement protocol, phase purity, distribution limits, colour strength, moisture and solvent limits. |
| Scale and location | **OPEN** annual capacity, batch size, operating hours, country, utility mix and discharge limits. |
| Reactants | **Choice** — solid diethyl succinosuccinate, liquid aniline and gaseous air. **ASSUMED** pure organic equivalents. **OPEN** assays, excesses and water content. |
| Process liquids | **Choice** — biphenyl/diphenyl ether melt [2], aqueous alcoholic alkali for oxidation [3], then aqueous caustic and a water-immiscible organic solvent for finishing [4]. **OPEN** identities where unspecified, concentrations, charges and carryover. |
| Alternative inputs | **Choice** — zero milling salt and condensing agent in the reference case. **ASSUMED** solid NaCl for salt milling. Polyphosphoric acid for acid closure [6]. Both variant doses **OPEN**. |

Start at purchased feeds. Separate condensation water and cyclization ethanol, recover hot medium from intermediate filtration, then oxidize, filter and wash. Treat crude cake in solvent, strip and condense solvent, decant for reuse, filter, wash and dry. Include recovery, vent capture and wastewater segregation through handoff to treatment. Exclude upstream manufacture, external treatment and pigment dispersion by the customer. This sequence combines separate disclosures. Compatibility of the crude cake with the proposed finish remains **OPEN**.

## Calculated reaction balance

Derived from the structures in [1–3], on a neutral molecular basis. **ASSUMED** complete conversion, selectivity and solids recovery for this limiting calculation only.

1. Condensation — C12H16O6 + 2 C6H7N → C24H26N2O4 + 2 H2O
2. Thermal closure — C24H26N2O4 → C20H14N2O2 + 2 C2H6O
3. Oxidation — C20H14N2O2 + ½ O2 → C20H12N2O2 + H2O

Using rounded atomic masses (C 12.011, H 1.008, N 14.007, O 15.999), the basis is 1000 / 312.328 = 3.202 kmol of pigment. Multiply each stoichiometric coefficient by this unrounded amount and its molar mass.

| Input | kg/t | Output | kg/t |
| --- | ---: | --- | ---: |
| Diethyl succinosuccinate | 820.46 | Conditioned pigment | 1000.00 |
| Aniline | 596.35 | Ethanol generated | 295.00 |
| Oxygen consumed | 51.22 | Reaction water | 173.04 |
| Total before rounding | 1468.04 | Total before rounding | 1468.04 |

Air inerts and unused oxygen leave in the vent. Actual oxygen demand depends on side oxidation. Ethanol generation gives no credit until recovered purity is known. The alternative diacid closure alone gives C20H16N2O4 → C20H12N2O2 + 2 H2O, with water taken up by the acid medium.

Keep these streams outside the reaction subtotal. All quantities below are kg per tonne at steady operation.

| Stream | Accounting rule |
| --- | --- |
| Conditioning solvent | For charge S and reusable fraction r, recycle rS and replace (1 − r)S. Split losses among aqueous purge, vent, residue and powder. S and r **OPEN**. |
| Milling brine | Salt charged less salt recovered and retained leaves in wash liquor. **OPEN** wash water and dissolved load for the variant. |
| Condensing-agent effluent | Track phosphorus charged less recovered phosphorus and cake carryover into acidic liquor. **OPEN** neutralizer, phosphate sludge and dissolved salts. |
| Reference purges | **OPEN** spent alkaline liquor, solvent still bottoms, organic residues, fines and dryer condensate. Measure cake retention at each wash. |

## Overlap with the library

| Check | Finding |
| --- | --- |
| `coverage.yaml` and `processes/` | No organic pigment production covered. `nitrobenzene-1` feeds `aniline-1` upstream. `titanium-dioxide-1` makes inorganic pigment material and `carbon-black-1` makes furnace black. Neither establishes a quinacridone finish. |
| Shared operations | Compare cake washing in `4-hydroxybenzoic-acid-1` and vacuum drying in `4-aminophenol-1`. Recheck filtration resistance and agglomeration for fine pigment. |
| Issue cross-check from #1661 | #1209 covers the organic pigment class, #1207 phthalocyanines and #850 anthraquinone dyes and intermediates. Keep these as related scopes. No child proposed. |

## Next decision

Review the grade and gate before drafting a block flow diagram with separate solvent loops. Obtain a matched crude-to-finish trial with diffraction, particle sizing and isolated yield. Patent examples benchmark individual steps only. No integrated plant inventory has been verified.

- **OPEN** reactor phases, temperature, pressure, residence time, per-pass and overall yields, overoxidation, transfer agent loading and lifetime.
- **OPEN** validate an electrolyte activity model for alkaline liquor, solvent–water vapour and liquid equilibria, solids solubility and crystal growth kinetics.
- **OPEN** meter high-temperature heating, stripping steam, dryer heat, cooling and electrical loads per tonne. Review aniline containment, oxygen in flammable vapour, powder dust, acid quench duty and corrosion before equipment selection.

## Source register

1. [Ullmann’s, Pigments, Organic](https://doi.org/10.1002/14356007.a20_371), original 46-page edition, §2 pp. 380–382 and §8 pp. 406–409. Production sections reported read in #1661. Issue notes consulted here. Licensed pointer only, no numerical inputs or reproduced material.
2. [US3372184A](https://patents.google.com/patent/US3372184A/en), preferred embodiment with diethyl succinylsuccinate. Condensation medium and isolation.
3. [US5093497A](https://patents.google.com/patent/US5093497A/en), abstract and oxidation background. Oxygen transfer in alkali.
4. [US6402829](https://patents.google.com/patent/US6402829), description of gamma conversion in immiscible solvent. Finishing concept.
5. [EP0530143B1](https://patents.google.com/patent/EP0530143B1/en), claim 2. Particle size comparator.
6. [CA2199597C](https://patents.google.com/patent/CA2199597C/en), example charging dianilinoterephthalic acid to polyphosphoric acid. Acid route with additive.
7. [GB1103750A](https://patents.google.com/patent/GB1103750A/en), abstract. Partial oxidation to mixed crystals.
8. [US3007930A](https://patents.google.com/patent/US3007930A/en), description of microscopy during solid-state oxidation. Particle retention.

For entries 2–8, public patent excerpts reviewed at the indicated locations in unpaginated HTML. Only factual observations and original calculations used. Public access implies no licence to reproduce text or drawings and no assessment of freedom to operate.
