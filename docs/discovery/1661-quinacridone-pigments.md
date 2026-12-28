# Quinacridone pigments

Discovery proposal for [#1661](https://github.com/ChemE-as-Code/process-library/issues/1661), pending review under #306 and #174.

Choose **unsubstituted linear quinacridone, oxidized directly to the gamma form**. Aniline gives a direct link to existing feed production and avoids introducing substitution as another variable when comparing finishes. Stop at dried powder because crude mass alone cannot distinguish grades with different crystal structures and particle sizes [1, 4, 5].

| Variant | How the comparison changes |
| --- | --- |
| Crude pigment | Stop at washed oxidation cake, report dry equivalent and entrained liquor separately. This isolates synthesis cost but omits acid washing, drying and release testing. |
| Pigment Red 122 | Use p-toluidine for the 2,9-dimethyl derivative. Recalculate molecular masses and qualify its finish separately [1]. |

## Route selection

| Route | Evidence and consequence |
| --- | --- |
| Succinosuccinate, air oxidation (choice) | Condense with aniline, close both rings thermally [2] and verify beta dihydroquinacridone before oxidation in dilute methanolic NaOH [3]. Model slurry mixing and gas transfer. |
| Solid-phase oxidation | [8] reports particle retention and uses about 0.75–1 part sodium nitrobenzene-m-sulfonate per part dihydroquinacridone by mass. Track spent oxidant separately. |
| Diarylaminoterephthalic acid | Oxidize the condensation intermediate before cyclization and hydrolyse the esters. Polyphosphoric acid promotes closure of the diacid [1, 6]. Quenching and phosphate recovery or disposal replace the final oxidation train. |
| Quinone and mixed crystals | A quinone precursor can supply quinacridonequinone [1]. Alternatively, partial oxidation of pigment generates that component in situ [7]. Specify solid-solution composition and phase analysis before balancing. The historical chromate example adds a separate chromium waste problem. |

## Patent benchmarks

These are patent data, not plant values. Parts are by mass. Intermediate crystal phase and oxidation alkalinity together set the pigment form [3].

- **Thermal synthesis [2], Example I.** Charge 3 mol aniline per mol diethyl ester (50% excess) with 0.043 mol trifluoroacetic acid. Condense at about 90 °C for 15 min under 34–35 mmHg absolute. Distil excess aniline and catalyst, then feed into boiling biphenyl/diphenyl ether over 1.5 h and reflux for 20 min. Isolated dihydroquinacridone yield is 91.4% on ester.
- **Direct gamma [3], claim 7 and Example 1.** The claimed oxidation range is 70–140 °C. For 30 parts beta intermediate use 12 NaOH, 150 methanol and 220 water. Add anthraquinone-2-sulfonate as 0.75 part sulfonic acid and 4 parts of 50% aqueous dodecylbenzyldimethylammonium chloride (2 active). Air oxidation at reflux for 6 h followed by aqueous workup gives pure gamma pigment at 98.6% yield.
- **Beta comparison [3], Example 4.** With 30 parts alpha intermediate and 40 NaOH in 190 methanol and 90 water, oxidation gives violet crude convertible to beta pigment by salt milling.
- **Acid-route finish only [4], claim 6 and Example 1.** Convert alpha quinacridone crude from polyphosphoric acid closure to gamma at 120–170 °C (example 150 °C for 4 h). Per 30 g presscake charge 30 g of 50% NaOH, 30 g mineral spirits, 370 g water and 1.5 g Aerosol OT. Active caustic, solvent and added water are thus 15:30:370 by mass, excluding cake moisture and caustic dilution water. Cool, filter, wash, dry and grind.

**OPEN** whether oxidation in [3] occurs in solution or on solids. Example 1 describes a suspension. Its NaOH charge is 3.2 parts per 100 parts methanol plus water, within the dilute regime of [8] (at most 5% alkali in the liquid). Measure dissolved intermediate during oxidation before assigning a solution mechanism.

## Boundary and basis

| Item | Proposed basis |
| --- | --- |
| Functional unit | **Choice** — 1 t dry gamma pigment at the factory gate, before packaging or formulation. |
| Product release | **Choice** — gamma by powder X-ray diffraction. **ASSUMED** screening target of 0.2–0.8 µm mean particle size from a modified gamma grade [5]. **OPEN** measurement protocol, phase purity, distribution limits, colour strength, moisture and solvent limits. |
| Scale and location | **OPEN** annual capacity, batch size, operating hours, country, utility mix and discharge limits. |
| Reactants | **Choice** — solid diethyl succinosuccinate, liquid aniline and gaseous air. **ASSUMED** pure organic equivalents. **OPEN** assays, excesses and water content. |
| Process liquids | Biphenyl/diphenyl ether and methanol wash [2], aqueous methanolic NaOH and aqueous sulfuric acid workup [3]. Plant charges and carryover **OPEN**. |
| Alternative inputs | No milling salt or polyphosphoric acid in the reference train. **ASSUMED** NaCl for salt milling. Acid closure [6] and mineral spirits finish [4] belong to the diacid variant. |

Start at purchased feeds. Separate condensation water, aniline/catalyst distillate and cyclization ethanol. Cool, filter, methanol-wash and dry the intermediate. Recover the high-boiling medium. Verify beta by diffraction and convert alpha to beta if needed [8]. **OPEN** conversion duty and yield. Example I of [2] does not establish beta phase, and Example 1 of [3] used a different precursor cyclized in polyphosphoric acid.

After air oxidation, hot-filter and wash, reslurry in acidified water at about 80 °C for 30 min, refilter, wash neutral and dry at 60–80 °C [3]. No solvent finish is required by this example. Include methanol recovery, vent capture and wastewater segregation through treatment handoff. Exclude upstream manufacture, external treatment and customer dispersion.

## Calculated reaction balance

Derived from the structures in [1–3], on a neutral molecular basis. **ASSUMED** complete conversion, selectivity and solids recovery for this limiting calculation only.

1. Condensation — C12H16O6 + 2 C6H7N → C24H26N2O4 + 2 H2O
2. Thermal closure — C24H26N2O4 → C20H14N2O2 + 2 C2H6O
3. Oxidation — C20H14N2O2 + ½ O2 → C20H12N2O2 + H2O

Using rounded atomic masses (C 12.011, H 1.008, N 14.007, O 15.999), the basis is 1000 / 312.328 = 3.202 kmol of pigment. Multiply each stoichiometric coefficient by this unrounded amount and its molar mass.

| Input | kg/t | Output | kg/t |
| --- | ---: | --- | ---: |
| Diethyl succinosuccinate | 820.46 | Gamma pigment | 1000.00 |
| Aniline | 596.35 | Ethanol generated | 295.00 |
| Oxygen consumed | 51.22 | Reaction water | 173.04 |
| Total before rounding | 1468.04 | Total before rounding | 1468.04 |

Air inerts and unused oxygen leave in the vent. Actual oxygen demand depends on side oxidation. Ethanol generation gives no credit until recovered purity is known. The alternative diacid closure alone gives C20H16N2O4 → C20H12N2O2 + 2 H2O, with water taken up by the acid medium.

### Calculated patent-yield case

**ASSUMED** combine [2] Example I and [3] Example 1 with lossless beta preparation. Overall yield is 0.914 × 0.986 = 0.901204. Divide the unrounded limiting organic inputs by this yield, then multiply aniline by 3/2 for gross charge.

| kg per tonne dry gamma | Limiting case | Patent-yield case |
| --- | ---: | ---: |
| Ester charged | 820.46 | 910.41 |
| Aniline at two equivalents | 596.35 | 661.73 |
| Gross aniline including excess | 596.35 | 992.60 |
| Excess aniline available for recovery | 0 | 330.87 |
| Unrecovered organics as feed and intermediate equivalents | 0 | 149.49 |

**ASSUMED** assign synthesis losses to ester and stoichiometric aniline equivalents (8.6% of their combined charge, 135.20 kg) and oxidation losses to intermediate (1000 × 314.344 / 312.328 × (1/0.986 − 1) = 14.29 kg). This proxy excludes excess aniline. For reusable aniline fraction r, add 330.87 × (1 − r) kg to both losses and two-equivalent fresh demand. Actual byproducts, waste composition and recovery fractions remain **OPEN**.

Account separately for these streams in kg per tonne at steady operation.

| Stream | Accounting rule |
| --- | --- |
| Reference recovery | Separate methanol from washes and alkaline filtrate, high-boiling medium from synthesis liquor and aniline/catalyst from overheads. For each charge S and reusable fraction r, recycle rS and replace (1 − r)S. Plant charges, purity and recovery **OPEN**. |
| Acid-route solvent | Assess mineral spirits recovery from filtrate and retained cake liquor only for [4]. Split losses among purge, vents, residue and powder. Recovery **OPEN**. |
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

Review the grade and gate before drafting a block flow diagram with separate solvent loops. Obtain a linked thermal synthesis and direct-gamma oxidation trial with diffraction, particle sizing and isolated yield. Patent examples benchmark individual steps only. No integrated plant inventory has been verified.

- **OPEN** plant reactor phases, temperature, pressure, residence time, per-pass and overall yields, overoxidation, transfer agent loading and lifetime.
- **OPEN** validate an electrolyte activity model for alkaline liquor, solvent–water vapour and liquid equilibria, solids solubility and crystal growth kinetics.
- **OPEN** meter high-temperature heating, stripping steam, dryer heat, cooling and electrical loads per tonne. Review aniline containment, oxygen in flammable vapour, powder dust, acid quench duty and corrosion before equipment selection.

## Source register

1. [Ullmann’s, Pigments, Organic](https://doi.org/10.1002/14356007.a20_371), original 46-page edition, §2 pp. 380–382 and §8 pp. 406–409. Production sections reported read in #1661. Issue notes consulted here. Licensed pointer only, no numerical inputs or reproduced material.
2. [US3372184A](https://patents.google.com/patent/US3372184A/en), Example I with diethyl succinylsuccinate. Condensation medium and isolation.
3. [US5093497A](https://patents.google.com/patent/US5093497A/en), claim 7 and Examples 1 and 4. Phase and oxidation conditions.
4. [US6402829](https://patents.google.com/patent/US6402829B1/en), claim 6 and Example 1, description of gamma conversion in immiscible solvent. Finishing concept.
5. [EP0530143B1](https://patents.google.com/patent/EP0530143B1/en), claim 2. Particle size comparator.
6. [CA2199597C](https://patents.google.com/patent/CA2199597C/en), example charging dianilinoterephthalic acid to polyphosphoric acid. Acid route with additive.
7. [GB1103750A](https://patents.google.com/patent/GB1103750A/en), abstract. Partial oxidation to mixed crystals.
8. [US3007930A](https://patents.google.com/patent/US3007930A/en), description of microscopy during solid-state oxidation. Particle retention.

For entries 2–8, public patent excerpts reviewed at the indicated locations in unpaginated HTML. Only factual observations and original calculations used. Public access implies no licence to reproduce text or drawings and no assessment of freedom to operate.
