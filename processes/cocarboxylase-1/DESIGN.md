# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Numbers live
in `process/*.yaml` and `lca/`; this file gives the reasons. Every value marked ASSUMED has no
source; the ones that drive the result are listed in D-016. Concept stage, unreviewed.

Tools: the library's pinned core, ChemE-as-Code/core commit 067587fa (cheme-as-code 1.14.0); nothing newer is needed.
Commands that pass: `cheme fmt`, `cheme validate` (0 errors, 0 warnings), `cheme process build`,
`cheme process propagate --fill` and `--check` (three recycles and seven specifications converged), `cheme process streams`,
`cheme process recipe`, `cheme process columns`, `cheme process crystallizers`, `cheme process reactor-hazards`,
`cheme assess metrics`, `cheme assess lca --write` and `--check`; `cheme run scripts/lca_chain.py` and `python scripts/lca_range.py` (D-019), `scripts/evaporator_options.py` (D-018, with core's `props` and `cantera` extras); `python scripts/balance.py` closes mass and the elements
C, H, N, O, P, S, Cl, Na over the plant boundary to better than 5e-6.

## Sources

- SRC-1 BASF (1991) US 5,047,223 (EP 0 385 378), Examples 1 to 3, claims and description (full text read on Google Patents, 2026-12-10, and
  re-read by the review): melt, hydrolysis, extraction, ion exchange, TMP recycle. Example 1A adds the thiamine to the phosphoric acid at 100 C
  for 1 h and then adds the P2O5 at 120 C (the order of the patent); the model keeps its ratios (1.25 kg acid and 1.0 kg P2O5 per kg thiamine)
  but the order and the temperature of SRC-2 (P2O5 first, thiamine into the cooled melt at 130 C). The percentages of the melt and the
  hydrolysates are HPLC area shares; the patent says they are not molar yields. The patent states 57 % for the 153 g of TMP bishydrochloride; the
  same mass is 0.367 mol or 61.8 % of the 0.593 mol of thiamine.
- SRC-2 E. Merck (1961) US 2,991,284, Example 1 (re-read by the review): 4.5 kg of 89 % acid and 3.5 kg of P2O5 for 2 kg of thiamine (2.25 and
  1.75 kg per kg, above SRC-1's 1.25 and 1.0; 89 % is the one sourced acid strength, 85 % is ASSUMED here), P2O5 added over 2.5 to 3 h with the
  mass rising to about 175 C, cooled to 130 C, thiamine added over 2 to 3 h, held until AgNO3 shows no chloride; the tetrahydrate sinters with water
  loss at about 140 C and decomposes at 220 to 225 C.
- SRC-3 CN101787048B (2011), Example 4 (re-read by the review): 20 kg of thiamine gives 9.5 kg, 99.22 % HPLC, 32 % molar by the folder's
  derivation; its moisture, 16.04 %, is above the patent's own quality range of 14.0 to 16.0 %. The machine translation is garbled
  ("vanadium pentoxide" stands for P2O5, "tetra-sodium" for pyrophosphoric acid).
- SRC-4 CN1887891A (2007; re-read by the review): ratios 1 : 2 to 3 : 1 to 3, P2O5 at 175 C or less, held at 165 to 175 C, yield 20.0 %, drying below 25 C
  under a vacuum above -0.098 MPa until the loss on drying is under 0.2 %.
- SRC-5 Pinchukova et al. (2013): melt composition independent of the polyacid's origin, batch energy (via the issue's notes).
- SRC-6 Euro Chlor, Eco-profile of the European chlor-alkali industry, update of September 2022 (report PDF read in full): Table 11 (EF method) gives
  caustic soda 0.66 kg CO2-eq per kg NaOH "in solution but excluding water" (the 100 % basis), mass allocation, European 2019 grid; the same table
  gives 5.0E-4 kg P-eq (freshwater eutrophication) per kg NaOH. The report states no licence terms; one value is quoted as a fact with its citation.
- SRC-7 Alimatun, Inggrid, Novianti and Farkhan (2024), E3S Web Conf. 517, 08005 (CC BY 4.0; abstract read in full): 1378.25 kg CO2 per t of P2O5 for one
  wet-process plant in Indonesia, CO2 only, coal-fired captive power, 36.8 % of it the sea transport of the rock.
- SRC-8 thermo 0.6.1 and chemicals 1.5.2: formation enthalpies (P4O10 -3009.94 kJ/mol, H3PO4(l) -1271.7, H4P2O7(l) -2231.7, H2O(l) -285.825) and
  latent heats; package values, ADR 0037 of the library.
- SRC-9 Persson, Persson and Astrom (2021), Sustainability 13(13), 7416, doi 10.3390/su13137416 (CC BY 4.0), section 4, last paragraph: 0.395 kg CO2 per kg FeCl3
  for virgin iron chloride (from the Sydvatten Climate Account Report 2020; boundary and method not stated). A producer's press release (Ferr-Tech via Water Alliance,
  4 September 2025) gives 0.34 kg CO2-eq per kg of 40 % solution, basis not stated: used for the range only.
- SRC-10 LANXESS, Lewatit Scopeblue brochure 02/2025, p. 9: 2.30 kg CO2-eq per litre of the acrylic weak-acid resin Lewatit S 8227 (2022, cradle to gate, ISO 14067
  PCF engine); for polystyrene resins only relative savings are published. One value quoted as a fact (the brochure reserves all rights).
- SRC-11 ESIG/OSPA eco-profile of the oxo alcohols (22 November 2021), section 1.4.2 p. 7 and Table 13 p. 31: n-butanol 2.48 kg CO2-eq per kg (EF 3.0, European
  average 2018); the practitioner's background is a commercial database, the result is published openly.
- SRC-12 HCl-water azeotrope: Bonner and Titus (1930), J. Am. Chem. Soc. 52, 633, as reprinted in US 9,663,427 B2 (Description, the table after "partially reprinted in
  the Table hereafter"): 23.42 wt% HCl at 50 Torr (48.74 C) to 20.22 wt% at 760 Torr (108.58 C). US EPA, TRI guidance for hydrochloric acid, EPA 745-B-19-017 (2019),
  section 3 p. 5 (20.222 wt%, 108.584 C at 101 kPa) and Appendix A, Tables A-1 and A-2 (vapour over 9.86 wt% acid at 40 to 50 C: 0.04 to 0.06 mol% HCl).
- SRC-13 EU Best Available Techniques Reference Document for the Food, Drink and Milk Industries (JRC 2019, EUR 29978 EN): steam per t of water evaporated 1.1 to 1.2
  (single effect), 0.6 to 0.7 (two), 0.4 (three) (Annex, p. 745); MVR about 10 kWh per t of water (section 2.3.2.2.4.1, p. 95) and 0.015 kWh/kg in Table 2.41 (p. 94).
  EU Energy Efficiency BREF (2009), section 3, pp. 170 to 172: MVR compressor energy 5 to 10 % of the heat delivered, COP 10 to 30.
- Searched and not available: pyrophosphoric acid hydrolysis kinetics in strong acid (Mitra, Malhotra and Jain 1966, Trans. Faraday Soc. 62, 173, abstract
  only, paywalled); a thermal-route phosphoric acid or P2O5 footprint; any LCA of thiamine phosphates; a solubility of ThDP in water-methanol; an absolute PCF of a polystyrene ion-exchange resin; an open case of MVR on hydrochloric acid.

## D-001 Route (2026-12-10)
Decision: polyphosphoric acid melt (P2O5 in 85 % phosphoric acid) phosphorylation of thiamine chloride hydrochloride, quench and
partial hydrolysis, amine extraction of phosphoric acid, weak-base then strong-acid resin separation of ThDP from TMP, vacuum
concentration, antisolvent crystallisation of the tetrahydrate with methanol, vacuum drying at 25 C. The backbone is SRC-1.
Reason: the best quantified route (grams, volumes, compositions, a recycle), industrial since the 1950s (SRC-2) and used at pilot scale
in China (SRC-3). Rejected: the pyrophosphoric-acid variant (SRC-3, one patent family), the TMP-selective polymer adsorber and the
enzymatic route (no plant data). An alternative worth costing: buy commercial polyphosphoric acid (105 to 118 % H3PO4 equivalent) instead of
making the melt from P2O5: it removes the handling of solid P2O5 and its dissolution exotherm (D-009); SRC-5 supports that the melt does not
depend on the polyacid's origin.
Assumptions: the example's gram-scale chemistry scales to a plant (L-1).

## D-002 Brief and capacity (2026-12-10)
Decision: 2 t/a of cocarboxylase tetrahydrate, 7920 h/a, dedicated train (ADR 0035), site Germany, functional unit 1 kg of the dried
tetrahydrate; TMP recycled to the phosphorylation in the base case (no allocation); phosphate mother liquors neutralised, their phosphorus
precipitated on site (D-017) and the effluent sent to waste-water treatment; thiamine chloride hydrochloride purchased from thiamine-1.
Reason: the design brief decisions of 9 December 2026 on issue #1405.

## D-003 Basis of the flowsheet
Decision: all flows are year averages: the batch times the batches a year over 7920 h; feeds are solved by seven design specifications
(`specs:`) and three recycles are torn, per skill process-design. Two dependencies are stated rather than hidden: the P2O5 and acid feeds follow the
fresh thiamine by fixed factors (2.69 and 3.363 kg per kg, from the converged recycle, so that the acid's water is exactly what the P2O5 consumes
and each kg of thiamine units sees the ratios of SRC-1); a sensitivity that changes the recycle (no recycle, another strip yield) needs these two
factors recomputed. The make-up flows of the strip acid (33 % HCl 0.511 kg/h, water 0.569 kg/h) are hand arithmetic from the streams (D-017).

## D-004 Recipe
Decision: one unit procedure per vessel or column, durations from the models where they exist (the semi-batch dosing 2.5 h, the
hydrolysis hold 1 h, the column cycles 3.6 h and 6.8 h), the rest ASSUMED. The melt vessel does charge syrup, dry the syrup, charge acid, dose P2O5,
cool, dose thiamine, hold. The 24 h vacuum drying is the bottleneck (cycle 26 h, 304.6 batches a year); the batch of 6.599 kg of S_PROD closes the
flowsheet's rate (`cheme.recipe-basis`). The brief expects about 200 batches of about 10 kg; the models give 305 of 6.6 kg because the cycle is set by
the drying. A faster dryer or a campaign pattern changes it: the flowsheet's rates do not.
Assumptions: all ASSUMED durations; the drying rate and time have no source (L-5).

## D-005 Melt chemistry and the polyphosphoric acid lump
Decision: polyphosphoric acid is the lump `PPA` with the formula of pyrophosphoric acid. Its formation from 85 % phosphoric acid and
P2O5 (reaction PPA_FORM) is written with the stoichiometry that conserves the elements at SRC-1's ratios: per mol of P2O5 1.0453 H3PO4 + 1.4774 H2O give
1.5226 H4P2O7, leaving 3.5 mol of orthophosphoric acid per 10.7 mol of pyrophosphoric acid per 2.97 mol of thiamine. The esterification gives the four
esters in the ratio of Ex.1A (37.2 : 33.7 : 15.0 : 13.1 normalised to 1). It is a semi-batch (dosing 2.5 h, 403 K) with pseudo first-order rate laws
(half-life of the sum 3 min, an Ea of 60 kJ/mol, both ASSUMED) and the HCl vented as formed to the absorber (`batch.vent`).
The recycled TMP syrup is dried FIRST: step FL101 (393 K, vacuum) drives off its HCl and its water (55 wt% of the syrup, 8 times the P2O5 on a molar
basis) from the syrup alone, before the acid and the P2O5 are charged, because water that met the P2O5 would hydrolyse it and the polyacid
(hydration -181 kJ/mol of P2O5, SRC-8), and removing water from phosphoric acid does not re-form polyphosphoric acid. The dried TMP is then
re-esterified in R101 to the same distribution as fresh thiamine (it keeps the TMP share 37.6 % and goes 34.0, 15.2 and 13.2 % to the di-, tri- and
tetraphosphate). Thiamine decomposition in the melt is not modelled (L-2). Heats: the dissolution of P2O5 -141 kJ/mol (SRC-8, hand), the esterification
-40 kJ/mol (ASSUMED; no thiamine thermochemistry exists, so it is a placeholder of the order of an ester formation, not a bound).
Area % read as mole %: all four esters carry the same thiamine chromophore and the phosphate chain does not absorb at the usual 235 nm, so a UV
area tracks the moles of thiamine units; the patent's "not molar yields" then means relative shares, not yields on thiamine. The reading is ASSUMED:
the patent's own repeat (Ex.2, run as Ex.1) gives an extract of 72.7 / 23.4 % TMP / ThDP against 66.9 / 30.2 % in Ex.1C, a swing of about 25 % in the ThDP share.
Rejected: modelling the chain-length distribution of polyphosphoric acid (no data), a kinetic TMP recycle (the thiamine units already in the melt are not
distinguishable). Impurity build-up in the recycle is not modelled (L-9).
Assumptions: the feed has 1 wt% water (humidity pick-up of the dried salt; thiamine-1's product has 0.18 wt%); the acid strength is 85 wt%.

## D-006 Properties
The molecules' liquid volumes and heat capacities (needed by the batch models) are ASSUMED analogues (densities 1.4 to 1.7 g/cm3 and
2 kJ/(kg K) for the esters and acids); no property package covers these liquids, so absolute enthalpies are not evaluable
(`cheme process energy` reports that) and the duties come from the models' sensible and reaction terms or by hand (D-013).

## D-007 Quench and hydrolysis
Decision: the melt is run into 2 parts of water (spec `quench`) and held 1 h at 343 K (SRC-1 Ex.1B). The cascade TETP to TTP to ThDP to TMP
is a batch model with first-order rate laws, fitted by least squares to the 1 h composition (TMP 61.4, ThDP 31.5, TTP 2.6 %) and the
3.5 h one (94 % TMP, 3 % ThDP, Ex.3): 5.28, 2.91 and 0.763 per hour at 343 K (an Ea of 80 kJ/mol ASSUMED for the model's
temperature range). The raw Ex.1B values sum to 95.5 %: the 4.5 % unidentified is ignored. The pyrophosphoric acid is hydrolysed to the ortho acid with an ASSUMED
6.5 per hour (no kinetics could be read, see Sources): it only moves phosphate between forms and does not change the thiamine yields.
Assumptions: first-order kinetics; the two time points come from different runs.

## D-008 Phosphoric acid removal and effluent
Decision: extraction with 75 wt% trioctylamine in methyl isobutyl carbinol (SRC-1 Ex.1C) at 1.5 kg per kg of aqueous solution (ASSUMED;
two extractions of 1 L per 1.09 kg in the example); 95 % of the phosphoric acid and 0.5 % of each ester go to the organic phase
(ASSUMED); back-extraction with NaOH (2.1 mol per mol, 5 % excess) to disodium phosphate, the extractant recycled (a tear) with
0.1 % of the TOA and 2 % of the MIBC lost. The HCl off-gas is absorbed in 20 wt% NaOH (5 % excess). The effluent neutralisation is in D-017.
Rejected: ion exchange only (the weak-base resin alone would need a bed of the phosphate load: 2.5 kg of P per kg of product).

## D-009 Reactor-hazard screen
`cheme process reactor-hazards`: R102 (phosphorylation) dT_ad 8.6 K with the ASSUMED -40 kJ/mol, accumulation 0.029, MTSR 403.4 K
against an MTT of 448 K (the highest melt temperature of the sources; not a decomposition onset), so a margin of 45 K; R201 dT_ad 5.9 K
(single reaction) to 8.3 K (network), MTSR 349 to 351.5 K against 373 K. No TD24 is sourced, so no Stoessel class is given.
The dissolution of P2O5 in the acid is the hazard of this plant (SRC-2: the temperature rose to about 175 C): by hand 141 kJ per mol of
P2O5 (6.19 mol/h) on the 2.5 kg/h of dried melt (about 1.7 kJ/(kg K)) gives about 200 K adiabatic; core screens no conversion step
(candidate core issue). Dosed over 3 h the load is about 2.1 kW, small for a 0.08 m3 jacketed vessel; the real hazards are (i) P2O5 lumps that skin over
and then dissolve at once (accumulation), (ii) water ingress from wet feed, the recycled syrup (D-005) or a steam or cooling-water jacket leak (the model
heats FL101 with 11 bar steam and cools R101 with cooling water), (iii) P2O5 dust and HCl. Plant practice is a closed, nitrogen-blanketed solids feeder with
rate and temperature interlocks and a thermal-oil jacket, or commercial polyphosphoric acid (D-001). The vent of R102 peaks at 0.67 m3/h of HCl (recipe);
the vent capacity 10 m3/h is ASSUMED.

## D-010 Resin columns
Decision: two `column:` steps (`cheme process columns`). C401 weak-base resin, capacity 60 g H3PO4 per L (ASSUMED), 4 cycles a batch, regenerated
with 2 CV of 1.5 % NaOH, rinsed 3 CV, bed 0.6 m high at 8 m/h (D 0.17 m, H/D 3.6). C402 strong-acid resin, capacity 45 g TMP per L (the example loads about 41 g/L:
3 L for 200 g of thiamine, ASSUMED residence time 3 min), load ratio 0.8, 5 cycles a batch, bed 1.0 m high at 10 m/h (D 0.33 m, H/D 3.0; a pancake bed
cannot separate cuts; the pressure drop at 10 m/h is not checked): head cut 0 to 0.1 CV (the example discards its first 0.3 L of 3 L), ThDP cut
0.1 to 0.5 CV (the example's 1.2 L, 99.5 % ThDP), strip with 2 CV of 10 % HCl (the example's 5 L per 3 L is 1.7 CV), rinse 6 CV (20 L per 3 L). Yields (ASSUMED,
anchored on the example's 61 % of the extract's ThDP to crystals, which holds under the area = mole reading of D-005): ThDP 0.80 to the cut, 0.05 to
the head, 0.10 to the strip; TMP 0.92 to the strip (the example isolates 153 g of TMP bishydrochloride, 57 % by the patent's figure and 61.8 % of the thiamine,
93 % of its TMP), 0.005 to the ThDP cut; TTP and TETP 0.9 to the head. Resin life 200 cycles (ASSUMED).
Result per batch: beds 13 L and 84 L; resin used up 0.27 and 2.1 L; 8.4 m3 of deionised water and 0.88 m3 of 10 % HCl on C402. These
dominate the PMI (D-016); the volumes are the example's laboratory ratios scaled by bed volume.
Rejected: a displacement or gradient model (no isotherms exist, core#450 gives the step contract only).

## D-011 Concentration, crystallisation and drying
Decision: the ThDP cut is evaporated to about 29 wt% ThDP (stream S_CONC; the example: 1.2 L to 0.1 L), cooled and crystallised with 2.6 kg of methanol per kg
(4 volumes, ASSUMED density arithmetic) as the tetrahydrate: an imposed yield of 0.76 of the dissolved ThDP (no sourced solubility
table: the table form of core ADR 0091 needs data we do not have; the split of the example's 61 % is ASSUMED), filter with 99.5 %
solid recovery, 0.3 kg of liquor per kg of crystals and a wash of 15 % of the methanol (efficiency 0.9, ASSUMED). The dryer runs at 298 K, 3 kPa to
0.25 wt% free volatiles, mostly methanol (about 2500 ppm, below the ICH Q3C(R9) class 2 limit of 3000 ppm; at 0.5 wt% it would have been 5000 ppm), with the hydrate
declared (`dryer.hydrate`), so the 14.5 wt% crystal water stays (a total-water specification of 14.0 to 16.0 % as in SRC-3 is the loss on drying plus the crystal water).
The time to reach 0.25 % at 25 C is not sourced (L-5). TMP syrup: the strip eluate is evaporated (97 % of the water and 95 % of the HCl off, ASSUMED) and
recycled without the example's methanol precipitation (L-4); the TMP isolation of the example would add about 13 kg of methanol per kg of TMP bishydrochloride (2 L per 153 g) before recovery.
Product check: the ThDP crystals carry 0.5 % of the cut's TMP and salts in their cake liquor; the 98 % HPLC purity is not modelled (L-6).

## D-012 Methanol recovery
90 % of the methanol by distillation (the brief's ASSUMED value), 1.5 % of the water overhead; make-up 1.2 kg/kg.

## D-013 Energy and utilities
Duties from the models: R101, R102, R201, R301, CR601, AB801, N801 (conversion steps and batch models, `propagate`). Hand arithmetic
(ASSUMED): the syrup drying FL101 0.8 kW, quench heat-up 0.15 kW, evaporators 3.9 and 23.6 kW (latent heat of 2430 kJ/kg at 303 K plus the desorption of
the HCl at about 60 MJ/kmol, not read), recovery column 3.2/2.5 kW, raffinate cooler 0.28 kW, dryer 0.0547 kW (from `cheme process crystallizers`).
Power per machine is an ASSUMED year average (6.7 kWh/kg in all). LP steam is 122 kWh/kg: 76 % of it is the evaporation of the HCl strip
eluate (E-502), the largest heat duty (336 of the 450 MJ/kg); the recycle of its condensate (D-017) does not remove it, the levers are a smaller or
counter-current strip (1 to 1.5 CV), two or three effects or vapour recompression (D-018), a TMP-selective resin (Lewatit OC1060, 7.5 % HCl, US 4,999,112 in the issue) or not recovering the TMP. Running E-502
warmer (TMP as the stable end product of the 70 C hydrolysis, ASSUMED stable at 60 to 80 C) would let cooling water replace chilled water at its condenser.
GMP finishing utilities (HVAC, WFI, clean steam) are NOT included (not requested for non-sterile bulk; `cheme assess facility-utilities` can add them).

## D-014 LCA
Decision: cradle-to-gate screening of 1 kg of tetrahydrate with `cheme assess lca`: purchased inputs with a published factor where one was read
(caustic soda, SRC-6; the P2O5 of phosphoric acid and P2O5, SRC-7, as a PROXY lower bound; mains water and gas-boiler steam, DESNZ 2026
as proxies for the German site; electricity DESNZ UK), proxies for the consumables (revision of 2026-12-10, SRC-9 to SRC-11): ferric chloride 0.395 kg CO2 per kg
FeCl3 (SRC-9), the two resins 2.875 and 3.286 kg CO2-eq per kg (SRC-10's acrylic resin, 2.30 per litre, over 0.8 and 0.7 kg/L), their incineration 1.2 per kg
(the carbon burnt, ESTIMATE), the extractant 3.05 per kg (Tier 0 stoichiometry on SRC-11's oxo-alcohol profile). Result **58.2 kg CO2e/kg** (lca/results.md; 49.7 before
the consumables had factors): LP steam 28.8, ferric chloride 7.2, chilled water 5.0, P2O5 4.8, caustic soda 5.1, phosphoric acid 3.7, electricity 1.2, resins 1.2.
It stays a LOWER BOUND: thiamine (1.29 kg/kg), hydrochloric acid 33 % (3.0 kg/kg) and methanol are gaps in this folder's core run (linked to thiamine-1,
hydrogen-chloride-1 and methanol-1 in `lca/mappings.yaml` for the Atlas build, where core cannot resolve them), and so is the disposal of the ferric phosphate sludge.
The best estimate with these three linked is the screening chain of D-019. phosphoric-acid-1 is not linked: it makes the 54 wt% P2O5 wet-process acid,
not the purified 85 % grade. The EF method of SRC-6 and SRC-11, the CO2-only factors of SRC-7 and SRC-9 differ from the IPCC 2021 GWP100 of the other factors (the method mix is flagged);
the P2O5 and acid proxies are unrepresentative in kind (fertiliser grade, coal-fired power, 37 % sea transport) as well as in size; the resin proxy is an acrylic, not a polystyrene, resin.
The TfS PCF form is not produced: the result is partial and the factors are proxies. Allocation: none (one product); sensitivity with TMP sold in lca/README.md.
Eutrophication: the library tools have no category; the phosphorus load is in lca/README.md (hand calculation, CML and EF).

## D-015 Balances and cross-check
`scripts/balance.py` recomputes mass and elements from the written flowsheet; `scripts/thiamine_units_model.py` is an independent linear
model of the thiamine units (fixed point of the recycle): it gives 1.296 kg thiamine/kg of crystals and core's flowsheet 1.293 (the
difference is the 1 % water of the feed), 53 % molar. Without the recycle the same model gives 19.2 % molar from thiamine (3.54 kg/kg; the review's
recomputation 19.4 %) against 18.3 % in SRC-1 Ex.1 (54 g from 0.593 mol), which supports the yield chain; SRC-3's pilot batch reaches 32 % (not modelled).
Elements per kg of crystals: P 2.686 in (0.125 in the product, 2.56 to the effluent); Cl 1.23 in (the strip acid is recycled), all to the effluent; N 0.215
(0.113 in the product, 0.102 in the effluent); S 0.122 (0.065 and 0.057).

## D-016 Sensitivities and the assumptions that drive the result
`scripts/sensitivity.py` (scratch copies, rerun with core, table in lca/README.md). The five assumptions that drive the results: (1) the resin cycle
volumes (strip, rinse, equilibration) and the cycles, scaled from the example's bed ratios; (2) the HCl strip evaporation duty (hand arithmetic, no HCl
recovery by distillation); (3) the TMP recycle and its recoveries (thiamine 1.29 against 3.5 kg/kg without it); (4) the crystallisation yield and the cut
yield (61 % over both is sourced, the split is not); (5) the thiamine's footprint (35.7 % of the best estimate, D-019) and the proxy factors of phosphoric acid, ferric chloride and caustic soda.

## D-017 HCl strip acid recycled, effluent neutralised to the buffer, phosphorus precipitated
Decision (review F2, F6): the condensate of E-502 (about 9.8 wt% HCl, 95 % of the strip's HCl) is the next strip acid: a tank M402 mixes it with 33 wt% HCl
and water so that C402 sees 10 wt% (the make-up flows are hand arithmetic from the streams, D-003). The once-through flowsheet of the first version, where this condensate
was neutralised, is kept as a sensitivity: with the other changes of this revision it gave PMI 1079, a partial footprint of 59.0 kg CO2e/kg, 71 kg NaOH 20 % per kg,
13 kg Cl per kg in the effluent. Recycled: PMI 880, 49.7 kg CO2e/kg, the 71 kg NaOH per kg of trim gone, Cl 1.2 kg/kg. The effluent is alkaline from the resin regenerant and the
back-extraction excess; 33 wt% HCl (1.0 kg/kg) neutralises it to the NaH2PO4 / Na2HPO4 buffer at about pH 7 (reactions NEUT_P and NEUT_P1, half each) with no free NaOH, which
meets a sewer limit of pH 6 to 9. The effluent is a high-strength stream (about 3 g P/L): the P is precipitated on site with ferric chloride at an ASSUMED 1.5 mol Fe per mol of P removed and 90 %
removal, 18.1 kg FeCl3 per kg of product, about 15 kg of dry sludge, 12 kg of chloride returned to the effluent; this is counted as a consumable in lca/lca.yaml, not in the flowsheet.
The back-extract (S_PHAQ, about 15 wt% Na2HPO4) is a candidate for sale or crystallisation instead. Below the 20 wt% azeotrope the condensate strength drifts over a batch, so M402 is a hold tank.

## D-018 E-502: single effect kept as the base, two and three effects and MVR simulated (2026-12-10)
E-502 (the TMP strip eluate, 34.3 kg/h at 10 wt% HCl, 32.7 kg/h of vapour) takes 23.6 of the 30.9 kW of LP steam and condenses the same heat on chilled water:
26.5 kg CO2e per kg of product, 46 % of the library result. Core has no multiple-effect or vapour-recompression model (skill unit-ops-evaporation) and its
`process pinch` needs a recorded simulation run, which this plant cannot have (L-7), so `scripts/evaporator_options.py` writes the hand models on core's data
(stream table, core's HCl-H2O electrolyte route for the feed's water activity 0.862 at 298 K, IAPWS-95 water from `chemicals`) to
`lca/screening/evaporator-options.md`. Results per kg of product (the base duty kept, each option scaled by the base's ratio of flowsheet to model duty):

| E-502 | LP steam kWh | electricity kWh | E-502 kg CO2e | |
|---|---|---|---|---|
| single effect, 303 K, chilled-water condenser (base) | 93.2 | 1.2 | 26.5 | |
| two effects, 353 K to 313 K, cooling-water condenser | 57.5 | 1.6 | 14.0 | -12.6 |
| three effects | 40.7 | 2.0 | 10.0 | -16.5 |
| MVR at 333 K, 8 K driving difference, isentropic 0.70 (ASSUMED), 69 kWh per t of water, COP 10.5 | 17.0 (trim) | 9.2 | 5.7 | -20.8 |

The economies (1.18, 0.73 and 0.52, as heat over the latent heat of water at 303 K; about 1.34, 0.83 and 0.59 as LP-steam mass at 350 kPa) are at or above SRC-13's 1.1 to 1.2 (or 1.2 to 1.4), 0.6 to 0.7 and 0.4 t/t, so they are not optimistic; the MVR's 69 kWh/t and COP 10.5 sit above SRC-13's 10 to 15 kWh/t for
dairy because the acid's boiling-point rise (up to 10.6 K at the azeotrope, SRC-12) raises the lift. Three effects leave 12 K per effect between 353 and 313 K (falling film).
Decision: the single-effect batch evaporator stays the base case. Multiple effects and MVR are standard for large continuous duties (SRC-13), but E-502 handles
33 kg/h of vapour a year on average, batch-wise, in hot HCl service (graphite or fluoropolymer; no open case of MVR on hydrochloric acid was found), and the
options assume a buffer tank and continuous operation. They are the largest lever on the footprint after the thiamine: two effects take 12.6 kg CO2e/kg
off, MVR 20.8 (lca/screening/chain-range.md applies them to the lower bound and the best estimate). Not modelled: fouling, the batch-wise rise of the boiling point,
materials and cost.
Azeotrope check (SRC-12): HCl-water has a maximum-boiling azeotrope at 20.2 wt% (101.3 kPa) to 23.4 wt% (6.7 kPa). The feed (10.0 wt%) and the condensate
(9.8 wt%) are below it, so the condensate can be the strip acid (D-017); below it the vapour is leaner in HCl than the liquid (SRC-12: 0.04 to 0.06 mol% over
5.14 mol% at 40 to 50 C), so the first vapour of a batch is nearly water and the residue concentrates towards the azeotrope. With 97 % of the water off and the
esters as bishydrochlorides, a residue at the azeotrope keeps more HCl than the ASSUMED split of D-011: 88 % of the HCl leaves, not 95 % (0.91 kg HCl per kg
of product more to FL101's vent and the absorber, more strip make-up): +0.9 kg CO2e/kg, a sensitivity (lca/screening/chain-range.md); the split is kept (L-11).

## D-019 Screening chain: thiamine, HCl and methanol linked; lower bound, best estimate and range (2026-12-10)
`scripts/lca_chain.py` builds in a scratch copy (build/chain/) what core cannot resolve from this folder: thiamine-1's screening chain (its D-019: 25.6 kg CO2-eq
per kg of thiamine chloride hydrochloride, Chinese grid, ten stoichiometric proxies, its gaps listed), hydrogen-chloride-1 and methanol-1 with what their mappings
link (chlor-alkali-1, hydrogen-1) on this study's factors (UK grid for the German site). Outputs in `lca/screening/`: chain-results.md (core's report),
chain-contributions.csv; `scripts/lca_range.py` writes chain-range.md. Results per kg of tetrahydrate:
- lower bound **58.2** (the library result, D-014; 49.7 in the first version);
- best screening estimate **92.5**: thiamine 33.0 (1.29 kg x 25.6), LP steam 28.8, ferric chloride 7.2, chilled water 5.0, P2O5 4.8, caustic soda 5.1, phosphoric acid 3.7,
  methanol 0.97, hydrochloric acid 0.29;
- range **80.0 to 137.4** (thiamine at its own range 17.5 to 42.4; P2O5 and acid x1 to x2; ferric chloride 0.34 to 0.85 per kg; resins x0.5 to x3; HCl and methanol
  x0.8 to x1.3; the German grid instead of the UK one; all ASSUMED or as SRC-9 to SRC-11 give).
With MVR on E-502 the best estimate is 71.7 (two effects 79.9). Gaps left (none in any number): the ferric phosphate sludge's disposal, the thiamine chain's gaps
(salt landfill, incinerator fuel, upstream catalysts and wastes) and the HCl and methanol entries' own. Not a supplier PCF and not a complete LCA.

## Limits
- L-1 One gram-scale patent example scaled to a plant; no producer batch data (the open item of the brief).
- L-2 No thiamine thermochemistry or decomposition kinetics; melt degradation of thiamine not modelled; the 1 % feed water is ASSUMED.
- L-3 No heat of crystallisation; no solubility of ThDP in water-methanol (antisolvent table of ADR 0091 unused).
- L-4 TMP is recycled as an evaporated syrup, dried before the P2O5, not as the example's crystallised bishydrochloride.
- L-5 The vacuum drying rate and time are not sourced.
- L-6 Purity (HPLC), endotoxin, TMP and thiamine limits of the cell-culture grade are not modelled; ICH Q3D elemental impurities need pharma or food grade phosphoric acid and P2O5 (not the wet-process proxy of the LCA).
- L-7 Absolute energy balances are not evaluable without a property package for these species.
- L-8 No P&IDs, layout, HAZOP, cost; the BFD and PFD layout is the generated one, not pinned.
- L-9 The TMP recycle is a recovery or reprocessing under ICH Q7 section 14: it returns 10 % of the ThDP and of the TTP/TETP of the strip and every degradant, with no
  purge but the column cuts; the model has no impurity species, so build-up cannot be assessed (open item).
- L-10 GMP: non-sterile bulk only; Purified Water for the final steps, endotoxin and bioburden control of the resin beds for a parenteral grade, a classified area for crystallisation,
  drying and packing, and HVAC are not modelled.
- L-11 The HCl split of E-502 (95 % of the HCl with 97 % of the water) is ASSUMED; the azeotrope (D-018) bounds it at about 88 % unless the syrup is boiled further down.
