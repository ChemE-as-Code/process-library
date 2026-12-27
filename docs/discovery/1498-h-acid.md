# H acid by the Koch acid route

[Issue #1498](https://github.com/ChemE-as-Code/process-library/issues/1498) · P3 · proposed discovery brief, unreviewed. Tier and calculation maturity unassessed. `h-acid-1` is a candidate name only.

## Product and boundary

Select isolated monosodium 1-amino-8-hydroxynaphthalene-3,6-disulfonate for azo dye manufacture. The coverage register has no matching H acid route. Using the related issue scopes in #1498, naphthalene (#1098) stops at feed supply, #867 shares sulfonation and liming technology, and #1330, #863 and #1332 cover the wider dye chain and downstream uses. J, gamma, K, Chicago and Tobias acids remain variants outside this balance. The 2-naphthol feed for Tobias acid links to the neighbouring `2-naphthol-1` brief.

| Decision | Basis and evidence |
|---|---|
| Functional unit | ASSUMED 1 t anhydrous monosodium active in dry cake at factory gate |
| Assay | 84.1 wt% in [3] example 3, ASSUMED benchmark giving 1/0.841 = 1.189 t cake. Customer impurity and moisture limits unknown |
| Batch size | [3] example 3 isolated 11.2 kg dry cake, or 9.42 kg active. Commercial batch size open |
| Geography and capacity | ASSUMED Indian site for comparison with [1], which reports 10–100 t/month for small and medium producers on unspecified assay. Site nameplate unknown |
| Campaign hours/year | Unknown pending cycle, cleaning and parallel autoclave schedule |
| Gate limits | ASSUMED purchased feeds through drying, including filtration, gas capture and waste segregation. Report residues at treatment inlet. Exclude feed production, final disposal and dye coupling |

## Batch sequence and alternatives

Examples below come from different sources. Their conditions do not establish an integrated operating window.

1. Sulfonate naphthalene (ASSUMED molten) in sulfuric acid with liquid oleum in stages. Target the 1,3,6-trisulfonic acid in an isomer mixture. The final sulfonation in [2] example 1 uses 65% oleum and seven hours at 90 °C. Confirm isomer distribution and acid strength before linking to nitration.
2. Nitrate at position 8. In [2] example 2 the cooled charge in 90% sulfuric acid receives nitric acid in the same medium over ten minutes at 20 °C (11 mmol per 10 mmol substrate). This is a dosing benchmark only. Check residual nitrating species before reduction.
3. Dilute and neutralise excess acid with hydrated lime and soda ash [1]. Filter and wash gypsum, retaining the aqueous nitro sulfonates. Determine organic loss and calcium carryover.
4. Select Béchamp reduction with iron powder and hydrochloric acid because [1] documents both plant losses and sludge. Filter iron oxide and wash. Recover Koch acid (1-aminonaphthalene-3,6,8-trisulfonic acid) by acid precipitation and filtration, then prepare its sodium salt for fusion. Compare feeding clarified amino liquor directly to avoid the intermediate isolation losses in [1]. Reduction temperature, residence time and isolation pH remain open.
5. For comparison, hydrogenation consumes three mol H₂ per nitro group ideally and forms two mol water. [4] claims aqueous salts at pH 7.5–12, 30–150 °C and 5–150 bar hydrogen with cobalt, palladium or platinum sulfides. It avoids iron sludge but requires pressure equipment, catalyst separation and evidence on poisoning, lifetime and hydrogen supply.
6. Fuse sodium Koch salt with aqueous NaOH in a stirred autoclave. [3] example 3 starts at 27 wt% alkali, reaches 195 °C in 35 minutes and reports 7.5 kgf/cm² gauge. After 20 minutes at temperature, evaporate water intermittently for 40 minutes. Competing products include W and chromotropic acids.
7. In that example the cooled melt at 110 °C is diluted, then added over one hour to 50% sulfuric acid at 80 °C. Heat at 100–105 °C for two hours to release SO₂, then cool the acidic slurry (pH ≤1) to 40 °C over four hours. Filter, cold wash and dry the monosodium salt. Include SO₂ scrubbing and segregate washings.

## Stoichiometric check per tonne active

ASSUMED ideal upstream conversion and selectivity. [3] example 3 reports 87.0% H acid after fusion and **83.5% isolated based on Koch acid**. No overall plant yield established. Assign 13 percentage points to reaction losses and 3.5 to work-up by difference. For closure only, represent both as unrecovered product equivalents with identical elemental composition (ASSUMED). This cannot predict COD or impurity composition.

Each aromatic molecule takes up three SO₃ and substitutes NO₂ for H with one H₂O formed. Reduction balances as ArNO₂ + 2 Fe + H₂O → ArNH₂ + Fe₂O₃. Three NaOH neutralise the sulfonic groups. Two more replace one SO₃Na by ONa, releasing Na₂SO₃ and water. Two H₂SO₄ protonate phenolate and one sulfonate and decompose sulfite, giving two Na₂SO₄, SO₂ and another water.

Using atomic weights [5], extent = 1000 / (341.284 × 0.835) = 3.5091 kmol. Each mass equals extent × coefficient × molar mass.

| Stream | Coefficient | kg/kmol | kg |
|---|---:|---:|---:|
| In C₁₀H₈ | 1 | 128.174 | 449.8 |
| In SO₃ equivalent | 3 | 80.057 | 842.8 |
| In HNO₃ | 1 | 63.012 | 221.1 |
| In Fe | 2 | 55.845 | 391.9 |
| In NaOH | 5 | 39.997 | 701.8 |
| In H₂SO₄ for work-up | 2 | 98.072 | 688.3 |
| Out C₁₀H₈NNaO₇S₂ | 1 | 341.284 | 1000.0 isolated + 197.6 lost |
| Out Fe₂O₃ dry equivalent | 1 | 159.687 | 560.4 |
| Out Na₂SO₄ | 2 | 142.036 | 996.8 |
| Out SO₂ before capture | 1 | 64.058 | 224.8 |
| Out net H₂O | 5 | 18.015 | 316.1 |

Rounded inputs and outputs each total 3295.7 kg (0% residual). This reactive balance counts salts before partition into cake and liquor. It excludes carrier acid, excess reagents, HCl promoter, lime/soda neutralisation, dilution and washing. Actual oleum demand depends on sulfuric acid participation and water uptake. For each kmol excess H₂SO₄ limed, Ca(OH)₂ + H₂SO₄ → CaSO₄·2H₂O adds one kmol gypsum. Measure free acid before sizing that stream.

## Environmental decision and next work

The dominant LCA question is whether to recover spent acid before liming or bear the sulfate and contaminated solids burden. [1] reports 11–12 t gypsum sludge and 3–3.5 t iron sludge per tonne product with uncertain moisture and assay. Do not equate these with dry equivalents. Compare acid extraction and recovery [1] including solvent losses and distillation heat against neutralisation without recovery credit.

Track salt- and sulfite-laden fusion liquors, acidic sulfate/chloride mother liquor and SO₂ scrubber bleed separately. [1] reports COD of 50,000 mg/L in second-stage filtrate and 40,000 mg/L in first centrifuge mother liquor. Segregation transfers load. Obtain matched flows, sulfate, sulfite, colour, COD and treatment fate per tonne before estimating emissions.

Reuse supply interfaces from `oleum-1`, `sulfuric-acid-1`, `nitric-acid-1`, `lime-1`, `chlor-alkali-1` and optionally `hydrogen-1`. Verify grades. Meter steam, cooling, evaporation, dryer fuel and agitator/filter power. Specific duties are unknown. Require calorimetry and cooling-failure review for nitration and acid dilution, relief and corrosion review for hot pressurised caustic fusion, and containment for NOx, SO₂ and aromatic residues.

Next after human review, prepare a batch block flow diagram with acid, sulfur and water splits. Obtain stage assays, kinetics, wet cake analyses and recycle purges. Screen electrolyte NRTL against measured salt solubilities and acid vapour data before modelling crystallisation or evaporation. No balanced plant PFD, project approval or 3D progression implied.

## Source register

Public access, selected sections read. No redistribution licence assumed for any source. Only factual observations and original calculations used.

1. [N. Venkatesan and A.K. Saxena, Pollution prevention strategy at an H-acid manufacturing unit](https://www.ircwash.org/sites/default/files/Venkatesan-1995-Pollution.pdf), UNEP Industry and Environment, January–March 1995, pp. 51–53. Plant description, wastewater characterisation, autoclave and sludge reduction sections.
2. [EP0041631A1](https://patents.google.com/patent/EP0041631A1/en), background and examples 1–2, German patent publication with machine translation.
3. [GB2073746A](https://patents.google.com/patent/GB2073746A/en), description and examples 2–3, fusion and isolated dry cake.
4. [EP0002691A1](https://patents.google.com/patent/EP0002691A1/en), English abstract only, hydrogenation ranges.
5. [CIAAW abridged standard atomic weights](https://www.ciaaw.org/abridged-atomic-weights.htm), H, C, N, O, Na, S and Fe entries. Formula masses calculated here.
