# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Numbers live
in `process/*.yaml` and `lca/`; this file gives the reasons. Every value marked ASSUMED has no
source; the ones that drive the result are listed in D-016. Concept stage, unreviewed.

Tools: cheme-as-code core main, commit 2513faf (2026-12-10, version 1.14.0 plus the changes merged
on 9 December: `cheme process columns`, antisolvent crystallisation and the hydrate dryer, batch
metrics, property and LCI estimates). Commands that pass: `cheme fmt`, `cheme validate` (0 errors, 0
warnings), `cheme process build`, `cheme process propagate --fill` (three recycles and seven
specifications converged), `cheme process streams`, `cheme process recipe`, `cheme process columns`,
`cheme process crystallizers`, `cheme process reactor-hazards`, `cheme assess metrics`,
`cheme assess lca --write`; `python scripts/balance.py` closes mass and the elements C, H, N, O, P, S,
Cl, Na over the plant boundary to better than 5e-6.

## Sources

- SRC-1 BASF (1991) US 5,047,223 (EP 0 385 379), Examples 1 to 3, claims and description (full text read on Google
  Patents, 2026-12-10): melt, hydrolysis, extraction, ion exchange, TMP recycle. The percentages of the melt and the
  hydrolysate are HPLC area shares; the patent says they are not molar yields.
- SRC-2 E. Merck (1961) US 2,991,284, Example 1 (via the issue's research notes, not re-read): the 2 kg thiamine batch, P2O5
  added over 2.5 to 3 h, exotherm to about 175 C, hold at 130 C until chloride-free.
- SRC-3 CN101787048B (2011), Example 4 (via the issue's notes): 20 kg thiamine per batch gives 9.5 kg tetrahydrate (32 % molar),
  the plant-scale reference; quality section: water 14.0 to 16.0 %.
- SRC-4 CN1887891A (2007): drying of the tetrahydrate at 25 C or less under at least 98 kPa vacuum (via the issue's notes).
- SRC-5 Pinchukova et al. (2013): melt composition independent of the polyacid's origin, batch energy (via the issue's notes).
- SRC-6 Euro Chlor 2022 eco-profile (updated September 2022): caustic soda 0.66 kg CO2 per kg, 100 % basis (read through the
  Euro Chlor news page and a search summary; the report was not opened).
- SRC-7 Gresik wet-process phosphoric acid carbon footprint (E3S Web Conf. 517, 08005, 2024): about 1378 kg CO2 per t of P2O5
  (a search summary of the paper, the full text not opened).
- SRC-8 thermo 0.6.1 and chemicals 1.5.2: formation enthalpies (P4O10 -3009.94 kJ/mol, H3PO4(l) -1271.7, H4P2O7(l) -2231.7,
  H2O(l) -285.825) and latent heats; package values, ADR 0037 of the library.
- Searched and not available: pyrophosphoric acid hydrolysis kinetics in strong acid (Mitra, Malhotra and Jain 1966, Trans. Faraday
  Soc. 62, 173, abstract only, paywalled); a thermal-route phosphoric acid or P2O5 footprint; any LCA of thiamine phosphates.

## D-001 Route (2026-12-10)
Decision: polyphosphoric acid melt (P2O5 in 85 % phosphoric acid) phosphorylation of thiamine chloride hydrochloride, quench and
partial hydrolysis, amine extraction of phosphoric acid, weak-base then strong-acid resin separation of ThDP from TMP, vacuum
concentration, antisolvent crystallisation of the tetrahydrate with methanol, vacuum drying at 25 C. The backbone is SRC-1.
Reason: the best quantified route (grams, volumes, compositions, a recycle), industrial since the 1950s (SRC-2) and used at pilot scale
in China (SRC-3). Rejected: the pyrophosphoric-acid variant (SRC-3, one patent family), the TMP-selective polymer adsorber and the
enzymatic route (no plant data).
Assumptions: the example's gram-scale chemistry scales to a plant (L-1).

## D-002 Brief and capacity (2026-12-10)
Decision: 2 t/a of cocarboxylase tetrahydrate, 7920 h/a, dedicated train (ADR 0035), site Germany, functional unit 1 kg of the dried
tetrahydrate; TMP recycled to the phosphorylation in the base case (no allocation); phosphate mother liquors neutralised and sent
to waste-water treatment (reported as an emission, not recovered); thiamine purchased.
Reason: the design brief decisions of 9 December 2026 on issue #1405.

## D-003 Basis of the flowsheet
Decision: all flows are year averages: the batch times the batches a year over 7920 h; feeds are solved by seven design specifications
(`specs:`) and three recycles are torn, per skill process-design; no value is scaled by hand.

## D-004 Recipe
Decision: one unit procedure per vessel or column, durations from the models where they exist (the semi-batch dosing 2.5 h, the
hydrolysis hold 1 h, the column cycles 3.6 h and 6.8 h), the rest ASSUMED. The 24 h vacuum drying is the bottleneck (cycle 26 h,
304.6 batches a year); the batch of 6.599 kg of S_PROD is the one that closes the flowsheet's rate (`cheme.recipe-basis`).
Reason: the brief expects about 200 batches of about 10 kg; the models give 305 of 6.6 kg because the cycle is set by the drying.
A faster dryer or a campaign pattern changes it: the flowsheet's rates do not.
Assumptions: all ASSUMED durations; the drying rate has no source (L-5).

## D-005 Melt chemistry and the polyphosphoric acid lump
Decision: polyphosphoric acid is the lump `PPA` with the formula of pyrophosphoric acid. Its formation from 85 % phosphoric acid and
P2O5 (reaction PPA_FORM) is written with the stoichiometry that conserves the elements at the patent's ratios (1.25 kg acid and
1.0 kg P2O5 per kg thiamine, SRC-1 Ex.1A): per mol of P2O5 1.0453 H3PO4 + 1.4774 H2O give 1.5226 H4P2O7, leaving 3.5 mol of
orthophosphoric acid per 10.7 mol of pyrophosphoric acid per 2.97 mol of thiamine. The esterification gives the four esters in the
ratio of Ex.1A (37.2 : 33.7 : 15.0 : 13.1 normalised to 1, HPLC area shares taken as mole shares of the thiamine units,
ASSUMED). It is a semi-batch (dosing 2.5 h, 403 K) with pseudo first-order rate laws (half-life of the sum 3 min, ASSUMED, an Ea of
60 kJ/mol, ASSUMED) and the HCl vented as formed to the absorber (`batch.vent`). The recycled TMP hydrochloride syrup is re-esterified
to the same distribution in the conversion step R101 (it keeps the TMP share 37.6 % and goes 34.0, 15.2 and 13.2 % to the di-, tri-
and tetraphosphate) and its HCl and water are flashed off before the dose (FL101). Thiamine decomposition in the melt is not
modelled (L-2). Heats: the dissolution of P2O5 -141 kJ/mol (from SRC-8, hand), the esterification -40 kJ/mol (ASSUMED, a conservative
bound; no thiamine thermochemistry exists).
Rejected: modelling the chain-length distribution of polyphosphoric acid (no data), a kinetic TMP recycle (the thiamine units already in
the melt are not distinguishable).
Assumptions: the feed has 1 wt% water; the acid strength is 85 wt% (the patent does not give it).

## D-006 Properties
The molecules' liquid volumes and heat capacities (needed by the batch models) are ASSUMED analogues (densities 1.4 to 1.7 g/cm3 and
2 kJ/(kg K) for the esters and acids); no property package covers these liquids, so absolute enthalpies are not evaluable
(`cheme process energy` reports that) and the duties come from the models' sensible and reaction terms or by hand (D-013).

## D-007 Quench and hydrolysis
Decision: the melt is run into 2 parts of water (spec `quench`) and held 1 h at 343 K (SRC-1 Ex.1B). The cascade TETP to TTP to ThDP to TMP
is a batch model with first-order rate laws, fitted by least squares to the 1 h composition (TMP 61.4, ThDP 31.5, TTP 2.6 %) and the
3.5 h one (94 % TMP, 3 % ThDP, Ex.3): 5.28, 2.91 and 0.763 per hour at 343 K (an Ea of 80 kJ/mol ASSUMED for the model's
temperature range). The pyrophosphoric acid is hydrolysed to the ortho acid with an ASSUMED 6.5 per hour (no kinetics could be
read, see Sources): it only moves phosphate between forms and does not change the thiamine yields.
Assumptions: first-order kinetics; the two time points come from different runs.

## D-008 Phosphoric acid removal
Decision: extraction with 75 wt% trioctylamine in methyl isobutyl carbinol (SRC-1 Ex.1C) at 1.5 kg per kg of aqueous solution (ASSUMED;
two extractions of 1 L per 1.09 kg in the example); 95 % of the phosphoric acid and 0.5 % of each ester go to the organic phase
(ASSUMED); back-extraction with NaOH (2.1 mol per mol, 5 % excess) to disodium phosphate, the extractant recycled (a tear) with
0.1 % of the TOA and 2 % of the MIBC lost. Effluents are collected and neutralised with NaOH to 0.05 wt% excess (spec `trim`); the
HCl off-gas is absorbed in 20 wt% NaOH (5 % excess).
Rejected: ion exchange only (the weak-base resin alone would need a bed of the phosphate load: 2.5 kg of P per kg of product).

## D-009 Reactor-hazard screen
`cheme process reactor-hazards`: R102 (phosphorylation) dT_ad 8.6 K with the ASSUMED -40 kJ/mol, accumulation 0.029, MTSR 403.4 K
against an MTT of 448 K (the highest melt temperature of the sources; not a decomposition onset), so a margin of 45 K; R201 dT_ad 5.9 K
(single reaction) to 8.3 K (network), MTSR 349 to 351.5 K against 373 K. No TD24 is sourced, so no Stoessel class is given. The
dissolution of P2O5 in the acid is the hazard of this plant (SRC-2: the temperature rose to about 175 C): by hand 141 kJ per mol of
P2O5 on 3.6 kg/h of melt at about 1.7 kJ/(kg K) gives about 140 K adiabatic; core screens no conversion step (candidate core issue).
The vent of R102 peaks at 0.66 m3/h of HCl (recipe), the vent capacity 10 m3/h is ASSUMED.

## D-010 Resin columns
Decision: two `column:` steps (`cheme process columns`). C401 weak-base resin, capacity 60 g H3PO4 per L (ASSUMED), 4 cycles a batch, regenerated
with 2 CV of 1.5 % NaOH, rinsed 3 CV. C402 strong-acid resin, capacity 45 g TMP per L (the example loads about 41 g/L: 3 L for 200 g of thiamine,
ASSUMED residence time 3 min), load ratio 0.8, 5 cycles a batch: head cut 0 to 0.1 CV (the example discards its first 0.3 L of 3 L), ThDP cut
0.1 to 0.5 CV (the example's 1.2 L, 99.5 % ThDP), strip with 2 CV of 10 % HCl (the example's 5 L per 3 L is 1.7 CV), rinse 6 CV
(20 L per 3 L). Yields (ASSUMED, anchored on the example's 61 % of the extract's ThDP to crystals): ThDP 0.80 to the cut, 0.05 to the
head, 0.10 to the strip; TMP 0.92 to the strip (the example isolates 153 g of TMP bishydrochloride from the spent acid, 62 % of the thiamine, 93 % of
its TMP), 0.005 to the ThDP cut; TTP and TETP 0.9 to the head. Resin life 200 cycles (ASSUMED).
Result per batch: beds 13 L and 84 L; resin used up 0.27 and 2.1 L; 8.4 m3 of deionised water and 0.84 m3 of 10 % HCl on C402. These
dominate the PMI (D-016); the volumes are the example's laboratory ratios scaled by bed volume.
Rejected: a displacement or gradient model (no isotherms exist, core#450 gives the step contract only).

## D-011 Concentration, crystallisation and drying
Decision: the ThDP cut is evaporated to about 40 wt% (the example: 1.2 L to 0.1 L), cooled and crystallised with 2.6 kg of methanol per kg
(4 volumes, ASSUMED density arithmetic) as the tetrahydrate: an imposed yield of 0.76 of the dissolved ThDP (no sourced solubility
table: the table form of core ADR 0091 needs data we do not have; the split of the example's 61 % is ASSUMED), filter with 99.5 %
solid recovery, 0.3 kg of liquor per kg of crystals and a wash of 15 % of the methanol (efficiency 0.9, ASSUMED). The dryer runs at 298 K, 3 kPa to
0.5 wt% free volatiles with the hydrate declared (`dryer.hydrate`), so the 14.4 wt% crystal water stays. TMP syrup: the strip eluate is evaporated
(97 % of the water and 95 % of the HCl off, ASSUMED) and recycled without the example's methanol precipitation (L-4).
Product check: the ThDP crystals carry 0.5 % of the cut's TMP and salts in their cake liquor; the 98 % HPLC purity is not modelled (L-6).

## D-012 Methanol recovery
90 % of the methanol by distillation (the brief's ASSUMED value), 1.5 % of the water overhead; make-up 1.2 kg/kg.

## D-013 Energy and utilities
Duties from the models: R101, R102, R201, R301, CR601, AB801, N801 (conversion steps and batch models, `propagate`). Hand arithmetic
(ASSUMED): flash FL101 0.8 kW, quench heat-up 0.15 kW, evaporators 3.9 and 23.6 kW (latent heat of 2430 kJ/kg at 303 K plus the desorption of
the HCl at about 60 MJ/kmol, not read), recovery column 3.2/2.5 kW, raffinate cooler 0.28 kW, dryer 0.0545 kW (from `cheme process crystallizers`).
Power per machine is an ASSUMED year average (6.7 kWh/kg in all). LP steam is 122 kWh/kg: 77 % of it is the evaporation of the HCl strip
eluate (E-502), the largest heat duty; the 450 MJ/kg total is above the issue's 100 to 200 MJ/kg indication because of it (D-016).
GMP finishing utilities (HVAC, WFI, clean steam) are NOT included (not requested for non-sterile bulk; `cheme assess facility-utilities` can add them).

## D-014 LCA
Decision: cradle-to-gate screening of 1 kg of tetrahydrate with `cheme assess lca`: purchased inputs with a published factor where one was read
(caustic soda, SRC-6; the P2O5 of phosphoric acid and P2O5, SRC-7, as a PROXY lower bound; mains water and gas-boiler steam, DESNZ 2026
as proxies for the German site; electricity DESNZ UK), the rest gaps. Result 58.9 kg CO2e/kg (partial, see lca/results.md): steam 49 %,
caustic soda 24 %, chilled water 8.5 %, P2O5 and phosphoric acid 14 %. Gaps: thiamine (1.29 kg/kg; thiamine-1 does not exist yet),
hydrochloric acid 10 % (134 kg/kg), methanol, the extractant, the resin and the disposal of the resin. The TfS PCF form is not
produced: the result is partial and the factors are proxies. Eutrophication: the library tools have no category; the phosphorus load
is in lca/README.md (hand calculation with the CML reference, 1 kg PO4-eq per kg PO4).
Allocation: none (one product); sensitivity with TMP sold in lca/README.md.
Publication: the two single published numbers (SRC-6, SRC-7) are quoted as facts with their sources; their terms were not checked and
the full texts were not opened: confirm before publication.

## D-015 Balances and cross-check
`scripts/balance.py` recomputes mass and elements from the written flowsheet; `scripts/thiamine_units_model.py` is an independent linear
model of the thiamine units (fixed point of the recycle): it gives 1.296 kg thiamine/kg of crystals and core's flowsheet 1.293 (the
difference is the 1 % water of the feed). Without the recycle the same model gives 19.2 % molar from thiamine (3.54 kg/kg) against 18.3 % in
SRC-1 Ex.1 (54 g from 0.593 mol), which supports the yield chain; SRC-3's pilot batch reaches 32 % (not modelled).
Elements per kg of crystals: P 2.686 in (0.125 in the product, 2.56 to the effluent); Cl 13.27 in, all to the effluent; N 0.215 (0.113 in the
product, 0.102 in the effluent); S 0.122 (0.065 and 0.057).

## D-016 Sensitivities and the assumptions that drive the result
`scripts/sensitivity.py` (scratch copies, rerun with core): the HCl strip at 1 CV instead of 2 cuts the partial footprint from 58.9 to 40.9
kg CO2e/kg and the PMI from 1079 to 976; the C402 rinse at 3 CV instead of 6 cuts the PMI to 876 and the effluent from 1050 to 848 kg/kg.
The five assumptions that drive the results: (1) the resin cycle volumes (strip, rinse, equilibration) and the cycles, scaled from the example's
bed ratios; (2) the HCl strip evaporation duty (no HCl recovery, hand arithmetic); (3) the TMP recycle and its recoveries (thiamine 1.29 against 3.5 kg/kg
without it); (4) the crystallisation yield and the cut yield (61 % over both is sourced, the split is not); (5) the missing backgrounds
(thiamine, HCl, methanol) and the proxy factors of phosphoric acid and caustic soda.

## Limits
- L-1 One gram-scale patent example scaled to a plant; no producer batch data (the open item of the brief).
- L-2 No thiamine thermochemistry or decomposition kinetics; melt degradation of thiamine not modelled; the 1 % feed water is ASSUMED.
- L-3 No heat of crystallisation; no solubility of ThDP in water-methanol (antisolvent table of ADR 0091 unused).
- L-4 TMP is recycled as an evaporated syrup, not as the example's crystallised bishydrochloride.
- L-5 The vacuum drying rate and time are not sourced.
- L-6 Purity (HPLC), endotoxin, TMP and thiamine limits of the cell-culture grade are not modelled.
- L-7 Absolute energy balances are not evaluable without a property package for these species.
- L-8 No P&IDs, layout, HAZOP, cost; the BFD and PFD layout is the generated one, not pinned.
