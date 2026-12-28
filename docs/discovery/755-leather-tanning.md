# Leather tanning for shoe uppers

**Unreviewed discovery brief** for [#755](https://github.com/ChemE-as-Code/process-library/issues/755), tracked in [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID reserved. Maturity and validation remain unassessed.

Start with **1,000 kg of wet-salted cattle hides** delivered after curing. Stop at shaved **wet-blue grain leather for shoe uppers**. Chrome tanning gives a documented link between this grade, moisture, chemical offers and waste streams in UNIDO's conventional case [1]. Vegetable tanning is a separate variant using plant tannins. It needs its own grade, recipe and balance.

All quantities below refer to that tonne of incoming hides. Treat the UNIDO case as **ASSUMED** for screening. It combines industrial observations, literature and estimates in a hypothetical tannery. The EU BREF's threshold above 12 tonnes of finished products per day defines regulatory coverage [2]. Design capacity remains OPEN.

## Beamhouse and pickle

Soak and wash out curing salt. Lime and unhair by destroying the hair, then flesh and trim. Delime and enzyme-bate the unsplit pelt. Pickle it before adding chrome. The following charge calculations normalise [1, figures 3 and 7] to the weight entering each operation.

- On incoming hides, hydrated lime is 1,000 × 4% = **40 kg Ca(OH)₂** and sodium sulfide is 1,000 × 2.5% = **25 kg Na₂S** on the reported reagent basis.
- Deliming takes 27 kg ammonium salts (27 / 1,000 = 2.7% of feed). The beamhouse also uses 9 kg acids, 3 kg surfactant and 5 kg enzyme. Confirm the salt mixture before assigning any share to `ammonium-sulfate-1`.
- Water uptake changes the weighing basis. The 1,100 kg pelt takes 1,100 × 5% = **55 kg NaCl** and 1,100 × 1% = **11 kg combined sulfuric and formic acids**. The sulfuric share for `sulfuric-acid-1` remains OPEN. Keep the 200 kg incoming curing salt washed out of the hides separate from fresh pickle salt.

`lime-1` supplies quicklime and would need slaking before use. Check `hydrated-lime-1` for direct supply. `sodium-sulfite-1` supplies sulfite (Na₂SO₃), chemically distinct from the required sulfide. Leave the sulfide supplier OPEN.

## Tanning

Charge basic chromium sulfate at 8% of pelt weight, or 1,100 × 0.08 = **88 kg extract**. At 25% Cr₂O₃ equivalent this offers **22 kg Cr₂O₃ equivalent**. Basify with 8 kg total magnesium oxide and/or sodium bicarbonate [1, figures 7–8].

Use the chromium distribution in figure 8 throughout, in kg Cr₂O₃ equivalent. Grain retains 7.5, usable split 2.5 and chrome-bearing solid residues 6.5. Uptake before mechanical separation is therefore (7.5 + 2.5 + 6.5) / 22 = **75%**. Only 7.5 / 22 ≈ 34% reaches the reference product.

## Post-tanning and finishing boundary

Sammy to remove liquor, split in the blue state, shave and trim. Weigh the grain wet. The case yields **262 kg at 50% water**, so each kg sold represents 0.50 kg dry matter, or 131 kg dry matter per tonne of feed [1, figures 7, 11–12]. Keep 88 kg usable wet-blue split at the same moisture separate. Exclude retanning, dyeing, fatliquoring, drying to crust and all surface coating.

Track each stream separately pending a waste or co-product decision [1, figures 3–4 and 7].

- Hair has no recovered stream here. Its degradation products enter the beamhouse liquor.
- Fleshings weigh 300 kg before tanning.
- Trimmings weigh 100 kg before tanning and 20 kg after tanning. Keep them segregated.
- Chrome-bearing shavings weigh 99 kg. Unusable blue split adds another 107 kg.

Confirm outlets for usable split and residues before granting credits. A collagen balance still needs feed and residue assays. Wet mass alone cannot establish collagen recovery.

## Effluent and water balance

Collect sulfide-bearing beamhouse liquor separately from acidic and chromium-bearing streams. The chromium left in liquor is **22 − 16.5 = 5.5 kg Cr₂O₃ equivalent** per tonne before treatment. With no recovery and a fraction *f* transferred to sludge, sludge receives 5.5 × *f* and treated water carries 5.5 × (1 − *f*) on that same basis. Measure *f* before assigning either load. Assess sulfide and chromium pretreatment before considering `wwtp-a2o` or `wwtp-mle` for biological treatment.

Using the water and effluent entries in [1, figures 3 and 7], count sammying liquor once at the untreated outlet.

- Process water supplied = 17,000 + 1,300 = **18,300 kg**.
- Reported liquid returns = 16,300 + 1,650 + 200 = **18,150 kg**.
- **Process-water residual = +150 kg** (supply less returns). This is a net transfer to wet materials on the source's bookkeeping basis. A component balance needs incoming hide moisture, liquor analyses and moisture in each residue. The two usable wet-blue streams alone carry (262 + 88) × 0.50 = 175 kg water.

As a separate gross mass check, eliminate the internal pelt from both stage totals. Inputs total 1,000 kg hides + 18,300 kg water + 271 kg reagents = 19,571 kg. Outputs total 18,150 kg liquid returns + 350 kg usable wet blue + 626 kg other wet solids + 445 kg separately booked salts and chemical constituents = 19,571 kg, giving **0 kg total mass residual** under the source conventions.

## OPEN before modelling

Obtain a single plant record with batch float ratios and washes, reagent strengths, chrome uptake, product moisture, finishing extent and wastewater sampling boundary. Measure sulfide and chemical oxygen demand (COD) loads, confirm solid-waste routes and quantify drum energy. Drying energy belongs to a future crust or finished grade.

**Safety unassessed.** Screen hydrogen sulfide release from acidified sulfide liquors first [3].

## Sources and reuse

1. [UNIDO, Mass Balance in Leather Processing](https://www.unido.org/publications/ot/9654228/pdf), introduction and figures cited above. Public report, no open licence verified. Numerical facts and original calculations only.
2. [European Commission JRC, Tanning of Hides and Skins BREF](https://publications.jrc.ec.europa.eu/repository/handle/JRC83005), scope. EU copyright, public access. No licence for republication assumed.
3. [IFC, Environmental, Health, and Safety Guidelines for Tanning and Leather Finishing](https://www.ifc.org/content/dam/ifc/doc/2000/2007-tanning-leather-finishing-ehs-guidelines-en.pdf), sulfide emissions. Public guidance, no open licence verified.
4. [Ullmann’s, Leather](https://doi.org/10.1002/14356007.a15_259.pub2). Proprietary Wiley chapter, discovery pointer only.
