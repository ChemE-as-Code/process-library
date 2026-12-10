# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Allyl chloride by high-temperature chlorination of propylene, issue
ChemE-as-Code/process-library#1428, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties from a balance script, equipment list and a
preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-10): library `main` (162248c7) with the core pin 067587fa (cheme-as-code
1.14.0). Core solves a loop with design specifications on feeds and on a splitter's fraction
(core ADR 0070) together with a tear stream (ADR 0060), and converts a reactor's key with a
`selectivity:` over parallel reactions. Templates: `benzyl-chloride-1` (structure, balance
script, the HCl absorber and the acid's allocation), `acetic-anhydride-1` (layout of the files),
`vcm-1` (refrigeration as power plus heat to cooling water, an adiabatic step in
process/simulation.yaml).

This is a clean-room public build: only the open sources of the register below were read. The
issue names an encyclopedia chapter as its discovery lead (SRC-10); it was not read and nothing
here comes from it.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents text, PubChem PUG View, EBI OLS, the data packaged in `chemicals`
and `thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 6 011 186 A, H. Wang, J. Peenstra, P. J. M. Rek, P. J. J. Tromp, A. Van Mourik (Shell Oil Co.), priority EP 97201250, 1997-04-25, granted 2000-01-04: Process for manufacturing allylhalide and equipment to be used therefor, https://patents.google.com/patent/US6011186A/en | Example 1: a tubular loop reactor (0.3 m inside diameter, a propene ejector, seven groups of radial chlorine inlets, recycle ratio 3) followed by a pipe reactor (0.15 m, three groups); propene 6300 kg/h preheated to 340 C, chlorine 2536 kg/h at 70 C, propene : chlorine 4.2 mol/mol, 3.2 bar(a), outlet 505 C, 1.8 s in the loop and 0.2 s in the pipe; selectivities on propene converted (mol%): allyl chloride 89.37, 2-chloropropene 2.81, 1,2-dichloropropane 1.38, cis- and trans-1,3-dichloropropene 1.95 and 1.76, others 2.73. Claims: loop at 430-520 C, propene preheat 200-400 C (claim 7); chlorine 50-150 C in the description (preferably 60-110 or 80-110 C), 80-110 C in claim 5, so the example's 70 C lies below the claimed range. Prior art named: propene : chlorine 2.5-5 | read (Google Patents); patent, facts only | D-002, D-004, D-005 |
| SRC-2 | US 6 004 517 A (Dow Chemical Co.), priority 1995-05-24, granted 1999-12-21: Process to make allyl chloride and reactor useful in that process, https://patents.google.com/patent/US6004517A/en | background: chlorine conversion usually about 100 %, propylene conversion usually about 20-35 %, the crude after propylene removal 70-80 wt% allyl chloride; carbon builds up and forces shutdowns; propylene preheat 150-350 C with heat from the effluent; reactor 400-525 C, propylene : chlorine 2.5-5. Table 1, Examples 1-4 (444-504 C, 1 atm, ratio 3-4): allyl chloride 84.06-86.44 mol%, 1,2-dichloropropane 0.19-0.84, 1,3-dichloropropenes 3.80-6.14, 2-chloropropene 2.40-3.01 | read (Google Patents); patent, facts only | D-004, D-005, benchmark |
| SRC-3 | US 4 319 062 A, T. S. Boozalis, J. B. Ivy, G. G. Willis (Dow Chemical Co.), priority 1976-08-02, granted 1982-03-09: Allyl chloride process, https://patents.google.com/patent/US4319062A/en | thermal chlorination above 300 C, 425-480 C preferred against carbon; Table I (35 psig, 2 s, propylene : chlorine 4.3): allyl chloride yield 70.5-80.1 %, 1,2-dichloropropane 14.8 to 4.5 % and carbon rising from 431 to 528 C; Table II, a commercial plant's cuts per lb of allyl chloride: lights about 0.05 lb (propylene 4, 2-chloropropene 60, 2-chloropropane 20, 1-chloropropenes 14, allyl chloride 2 mol%), heavies about 0.33 lb (allyl chloride 3, 3,3-dichloropropene 7, 1,2-dichloropropane 25, 2,3-dichloropropene 5, 1,3-dichloropropenes 54, others 7 mol%); the 1,3-dichloropropenes are often taken off as a soil fumigant | read (Google Patents); patent, facts only | D-004, D-009 |
| SRC-4 | US 5 118 889 A, D. Muthusamy (Shell Oil Co.), filed 1991-10-21, granted 1992-06-02: Process for preparing allyl chloride, https://patents.google.com/patent/US5118889A/en | the chlorination effluent cooled in stages to about 10-50 C; HCl and propylene removed in a fractionating column, the propylene recycled, the HCl taken off or absorbed in water to hydrochloric acid; the chlorides distilled in two steps, low boilers overhead in the first column, allyl chloride from the second, heavy ends as bottoms; chlorination at 350-675 C (500-510 C most preferred), about 20 psig; propylene : chlorine 2 needs a propylene preheat of about 110 C, 4 about 340 C, for about 500 C; heavy ends (Table 1): 57.6 wt% 1,3-dichloropropene, 27.7 1,2-dichloropropane, 5.1 2,3-dichloropropene, 4.0 3,3-dichloropropene | read (Google Patents, characters 0-100 000 of the page); patent, facts only | D-001, D-006, D-007, D-009 |
| SRC-5 | US 3 085 117 A, D. Brown, J. W. Colton (Scientific Design Co.), filed 1960-12-22, granted 1963-04-09: Recovery of products in allyl chloride preparation, https://patents.google.com/patent/US3085117A/en | adiabatic reactors at about 500-510 C with 2-5 mol propylene per mol chlorine; the cooled effluent fractionated with dry propylene reflux, the overhead to an HCl absorber (condensate 32 % HCl in its examples), the absorber gas cooled to -40 C to dry the propylene (below 20 ppm water), HCl in the recycle propylene does not interfere; light ends and allyl chloride columns; prior art: the recycle propylene scrubbed with caustic and dried on alumina | read (Google Patents); patent, facts only | D-006 |
| SRC-6 | PubChem CID 7850, Allyl chloride (National Library of Medicine), https://pubchem.ncbi.nlm.nih.gov/compound/7850 | HSDB Methods of Manufacturing: high-temperature chlorination of propene at 300-600 C, a free-radical chain substituting the allylic hydrogen; GHS (first listed classification): H225, H302, H312, H315, H319, H332, H335, H341, H351, H373, H400; flash point -32 C closed cup (ICSC) | read (PUG View, 2026-12-10); the HSDB text cites handbooks not read here | D-001, D-011 |
| SRC-7 | PubChem (CIDs 7850, 24883, 11536) and ChEBI via EBI OLS | allyl chloride OSDWBNJEKMUWAV-UHFFFAOYSA-N, CHEBI:82379; 1,3-dichloropropene (CAS 542-75-6, cis/trans) UOORRWUZONOOLO-UHFFFAOYSA-N, CHEBI:18918; 1-chloropropene OWXJKYNZGFSVRC-UHFFFAOYSA-N | read (PUG REST, OLS API) | registry, materials |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | formation enthalpies of the gases (kJ/mol): propylene 20.37 (ATcT), HCl -92.173 (ATcT), allyl chloride -5.6 and 1-chloropropene -4.6 (NIST WebBook), 2-chloropropene -21.0 (CRC), 1,2-dichloropropane -165.69 (API TDB), 2,3-dichloropropene -47.9 (Yaws, estimate), 1,3-dichloropropene -19.51 (Joback, estimate); Poling et al. ideal-gas heat capacities of propylene, propane, chlorine, HCl and water; TRC (allyl chloride, 2-chloropropene, 1,2-dichloropropane) and Joback (the others) ideal-gas heat capacities, fitted here; vapour pressures (Wagner-McGarry, Landolt, Ambrose-Walton, HEOS, IAPWS), fitted here to Antoine equations; liquid heat capacities (Zabransky; Dadgostar-Shaw estimates) and heats of vaporization (Perry's DIPPR 106; Morgan-Kobayashi estimates); boiling and melting points | open-source packages queried 2026-12-10; single values, facts only, with their source (library ADR 0037); the underlying works not read here | materials, reactions, scripts/balance.py |
| SRC-9 | processes/propylene-pdh-1, chlor-alkali-1, benzyl-chloride-1 (this library) | the feeds: polymer-grade propylene 99.6 mol% with 0.39 mol% propane; dry chlorine at 400 kPa(a) and 313 K; benzyl-chloride-1's D-006: the NBS tables' integral heat of solution of HCl to 32 wt% acid, -61.56 kJ/mol (Wagman et al. 1982, p. 2-47, read there, not re-read here) | library | D-003, D-006, D-010 |
| SRC-10 | Ullmann's Encyclopedia of Industrial Chemistry, Allyl Compounds, doi 10.1002/14356007.a01_425 | - | not read (licensed); the issue's discovery lead only | none |

Searched and not usable: the EPA's Locating and Estimating document on epichlorohydrin
(EPA-450/4-84-007j) was fetched but is a scanned PDF without a text layer; a 2019 trade-magazine
technology profile and a university design problem on allyl chloride refused automated access.
No open sales specification of allyl chloride was found (only laboratory grades of 98 %).

## D-001 Route and boundary (2026-12-10)

Decided: the high-temperature (substitutive) chlorination of propylene in the gas phase without
a catalyst, in an adiabatic jet-mixed reactor, with the recovery train the open patents describe
(SRC-4, SRC-5): effluent cooling, a prefractionator taking propylene and HCl overhead, HCl
absorbed in water, the propylene dried and recycled, two columns for the chlorides. The boundary
is the plant gate: propylene and chlorine in by pipe, LP steam, cooling water and power from the
site; the light chlorides to the site's thermal oxidiser with HCl recovery and the propylene
purge to the fuel-gas header, both outside the boundary (gaps of the LCI, D-010).

Why: it is the industrial route every open source names (SRC-2, SRC-3, SRC-6: produced on a
large scale this way); its raw materials are the library's propylene and chlorine.

Rejected:
- **Catalytic or oxychlorination routes** (propylene with HCl and oxygen): proposed, not
  commercial (the issue's scope note); no open plant data.
- **Allyl alcohol with HCl or phosphorus chlorides**: SRC-6 names it as the first, historical
  preparation; allyl alcohol is itself made from allyl chloride or by other routes not in the
  library.
- **Anhydrous HCl recovery** (stripping the acid to dry HCl, SRC-5): no library consumer takes
  dry HCl by pipe from this plant; aqueous acid is the simpler concept outlet (D-006, D-009).
- **The dichloropropane upgrade** of SRC-3 (dark chlorination and cracking back to allyl
  chloride) and the **etherification and pyrolysis of the heavies** of SRC-4: improvements on
  the base route, left for a later variant.
- **Caustic scrubbing and alumina drying** of the recycle propylene (SRC-5's prior art): the
  absorber's HCl slip may stay in the recycle (SRC-5); chilling and molecular sieves dry it
  (D-006).

## D-002 Capacity, product and operating hours (2026-12-10)

One reactor train at the chlorine rate of SRC-1's Example 1, 2536 kg/h (given), with the
example's propene : chlorine ratio; the allyl chloride follows: 2285 kg/h, about 18.3 kt/a in
8000 h (ASSUMED hours). This is a normalisation basis for the inventory, sized by a published
reactor; a plant of the usual size runs several such trains. The product is the allyl chloride
column's distillate, calculated 99.80 wt% (0.18 wt% 1-chloropropene, 0.02 wt% dichlorides) from
the ASSUMED splits (D-007); no open sales specification was found.

## D-003 Feeds (2026-12-10)

- **Propylene** from propylene-pdh-1, its polymer grade (99.6 mol% propylene, 0.39 mol%
  propane), delivered as vapour at 700 kPa(a) and 303 K (ASSUMED; its vaporiser is outside the
  boundary). Propane is treated as inert (its chlorination to propyl chlorides is not modelled)
  and leaves with the purge and the lights (D-006).
- **Chlorine** from chlor-alkali-1, 400 kPa(a), 313 K, taken free of oxygen (ASSUMED: vaporised
  liquid chlorine). chlor-alkali-1's gas holds 0.81 wt% oxygen; in this plant oxygen would
  accumulate in the propylene loop or react to oxygenates, which no open source quantifies. The
  LCI links the chlorine kg for kg to chlor-alkali-1's gas, the liquefaction not counted (as
  bromine-1 does).
- **Demineralised water** for the absorber, set by the acid's strength (D-006).

## D-004 Reaction model and selectivities (2026-12-10)

Six parallel reactions from propylene (process/reactions.yaml): allyl chloride, 2-chloropropene,
1-chloropropene (each with one HCl), 1,2-dichloropropane (addition), 1,3- and
2,3-dichloropropene (two chlorine, two HCl). No open kinetics at plant conditions was found in
the sources read; the model is SRC-1's product distribution, not kinetics:

- **Selectivities (given):** SRC-1 Example 1, mol per mol of propene converted: allyl chloride
  89.37, 2-chloropropene 2.81, 1,2-dichloropropane 1.38, 1,3-dichloropropene 3.71 (cis 1.95,
  trans 1.76, one component here).
- **The unnamed others, 2.73 mol% (ASSUMED split):** SRC-3's commercial cuts list, besides the
  species SRC-1 names, light ones (1-chloropropene, 2-chloropropane) and heavy ones (2,3- and
  3,3-dichloropropene, other heavies); per mol of allyl chloride they are 0.017 and 0.043 mol,
  a share of 0.29 to 0.71. The others are split so: 0.79 to 1-chloropropene (CP1, standing for
  the light monochlorides) and 1.94 to 2,3-dichloropropene (D23, standing for the heavy
  dichlorides and trichlorides). 2-chloropropane (from HCl addition) is not modelled.
- **All the chlorine reacts** (conversion 1.0): SRC-2 gives a chlorine conversion of usually
  about 100 %. Per mol of chlorine the selectivities are SRC-1's divided by the 1.0565 mol of
  chlorine each mol of propene converted takes (R101's `selectivity:`).
- **Propylene conversion per pass** follows: 22.5 %, inside SRC-2's 20-35 %.
- **Heats of reaction** (gas, 298 K) from SRC-8's formation enthalpies, -118.1 kJ/mol for allyl
  chloride; those of the two dichloropropenes rest on group-contribution estimates (ASSUMED).
- **Carbon** (soot from pyrolysis, SRC-2, SRC-3) is not modelled: no open source gives its
  amount; it is removed at shutdowns (D-011, emission exclusion in lca/lca.yaml).

Design specifications (ADR 0070), solved with the tear by propagate:

| spec | varies | target | provenance |
|---|---|---|---|
| ratio | fresh propylene S1 | propylene : chlorine 4.2 mol/mol at the reactor (S4 per S5) | given (SRC-1) |
| inerts | X101's purge fraction | 10 mol% propane in the dried propylene S14 | ASSUMED (D-006) |
| acid | absorber water S11 | 32 wt% HCl in the acid S12 | ASSUMED grade (D-006) |

The chlorine S2 is given (SRC-1's 2536 kg/h); everything else follows.

## D-005 Reactor, preheat and energy check (2026-12-10)

- **R-101**: SRC-1's jet-mixed loop reactor with its pipe reactor, adiabatic (no cooling
  surface; `mode: adiabatic` in process/simulation.yaml), propylene preheated to 613.15 K,
  chlorine to 343.15 K, outlet 778.15 K at 320 kPa(a) (all given). The propylene jets need a
  driving pressure: the recycle is compressed to 700 kPa(a) and the fresh propylene arrives at
  it (ASSUMED; SRC-1 gives a jet velocity of 355 m/s but no supply pressure).
- **Energy check** (scripts/balance.py): the reactions release 1185 kW; with the feeds at the
  patent's preheats the adiabatic outlet is 793.4 K, 15 K above the patent's 778 K, so 96 kW
  (8 % of the heat) stay unclosed at the given outlet. It is reported, not fitted. Its
  sensitivities:
  - **Data**: allyl chloride's gas formation enthalpy is -5.6 kJ/mol in the NIST WebBook value
    used here and -0.63 kJ/mol in Yaws (both packaged in chemicals 1.5.2); with Yaws's the
    outlet is 786.8 K and the gap 55 kW, about 42 kW less. The dichloropropenes' formation
    enthalpies are group-contribution estimates (Joback, Yaws), as are some heat capacities.
  - **Propane**: the model's reactor feed is not Example 1's. It is 6894 kg/h of propylene with
    7.9 mol% propane (the recycle holds 10 mol%, D-006), where the example feeds about 6300 kg/h
    of propene, taken as nearly pure. The propane's heat capacity lowers the outlet: without it
    the same reactions give 809.4 K, 31 K above the patent's, and the gap would be 181 kW. The
    patent's outlet therefore implies a smaller heat release or some heat loss than these data
    give; a measured heat balance is an open input.
  - SRC-4's statement (a ratio of 4 needs about 340 C of preheat for about 500 C) is of the same
    order. The effluent is taken at the patent's 778.15 K. Only the chlorine rate, the ratio, the
    preheats and the outlet temperature are taken from Example 1, not its feed composition.
- **Feed-effluent exchanger E-101 (Q1)**: 1187 kW from the effluent (778 to 573 K) to the
  propylene (327 to 613 K), as SRC-2 preheats with the effluent's heat. Both of its sides are
  two steps of the flowsheet (E101, E102) joined by the energy stream Q1.
- **Chlorine heater E-103 (Q2)**: 10 kW of LP steam.
- **Effluent cooler E-104 (Q3)**: 1140 kW to cooling water, to 313 K (SRC-4: 10-50 C). At 313 K
  and 305 kPa(a) the chlorides stay in the gas with the propylene (dew point 306.7 K, Raoult);
  C-101 condenses them. A waste-heat boiler on the hot end (573 K) is a basic-engineering option.

## D-006 Prefractionator, HCl absorption and propylene recycle (2026-12-10)

- **C-101 prefractionator** (SRC-4, SRC-5): a column at 305-310 kPa(a) with a refrigerated
  partial condenser at 233.15 K (SRC-5 chills the propylene to -40 C), where part of the
  propylene condenses as the reflux that washes the chlorides out of the overhead gas. Split
  (ASSUMED): 99.5 % of the propylene and propane, 99.8 % of the HCl and 2 % of the
  2-chloropropene overhead; the rest of the chlorides to the bottoms at their bubble point,
  356.1 K at 310 kPa(a). The allyl chloride left in the gas (its vapour pressure at 233 K is
  about 1.5 kPa: below 0.01 mol% in the gas if the reflux holds 1 mol% of it, ASSUMED) is left
  out. Duties: the
  reboiler boils 0.3 kmol per kmol of bottoms to strip the propylene and HCl (ASSUMED), 73 kW;
  the condenser closes the column's balance, 459 kW at 233 K, by a refrigeration unit at a
  coefficient of performance of 1.5 (ASSUMED; 306 kW of power, P1) rejecting 765 kW to cooling
  water (Q5), the arrangement of vcm-1.
- **A-101 HCl absorber**: the overhead (72 wt% propylene, 19 wt% HCl) meets demineralised water;
  99.9 % of the HCl is absorbed (ASSUMED) to 32 wt% acid at 313 K, the strength of SRC-5's
  condensate; design specification `acid` sets the water. The gas leaves at 308.15 K saturated
  with water over the fresh water at 270 kPa(a) (A101's water split, checked by the script
  against water's vapour pressure within 2 %). Propylene dissolved in the acid is not modelled;
  an acid stripper is a basic-engineering item. Q6 = 344 kW: the integral heat of solution of
  HCl to 32 wt% acid, -61.56 kJ/mol (the NBS tables as benzyl-chloride-1 D-006 reads them,
  SRC-9), less the warming of the streams; acid heat capacity 2.5 kJ/(kg K) ASSUMED.
- **D-101 chiller and driers**: the wet propylene chilled to 278 K on glycol (coefficient of
  performance 4, ASSUMED; 26 kW, P2) and dried on molecular sieves; all its water and half the
  HCl slip leave with 50 kg/h of acidic condensate to wastewater treatment (ASSUMED); the rest of
  the HCl stays in the recycle (SRC-5). The sieves' regeneration (hot gas, a small purge) is
  not modelled.
- **X-101 purge and K-101 compressor**: the purge holds the propane at 10 mol% of the recycle
  (ASSUMED; 0.57 % of the dried gas, 31 kg/h); K-101 compresses 5.41 t/h from 250 to 700
  kPa(a), isentropic efficiency 0.75 and drive 0.95 (ASSUMED), 136 kW (P3), discharge 332.8 K.
- **Rejected**: anhydrous HCl (D-001); a caustic scrubber on the recycle (D-001); a purge-free
  loop with chemical-grade propylene (its propane would need a much larger purge or a C3
  splitter).

## D-007 Distillation (2026-12-10)

Two columns in series (SRC-4: low boilers in the first, allyl chloride from the second, heavy
ends as bottoms; SRC-5 the same order):

| column | top | split (ASSUMED, `recovery:`) | bottoms | duties (scripts/balance.py) |
|---|---|---|---|---|
| C-201 lights | 300 kPa(a), partial condenser at 313 K, vapour distillate | all the propylene, propane, HCl and 2-chloropropene, 80 % of the 1-chloropropene and 1 % of the allyl chloride overhead | 358.4 K at 320 kPa(a) | R = 52.5, reboiler 808 kW, condenser 799 kW |
| C-202 allyl chloride | 130 kPa(a), 325.4 K | all the 1-chloropropene, 99.5 % of the allyl chloride, 0.4 % of the 2,3-dichloropropene, 0.3 % of the 1,2-dichloropropane, 0.05 % of the 1,3-dichloropropene overhead | 374.5 K at 150 kPa(a): crude dichlorides | R = 0.42, reboiler 266 kW, condenser and product cooler 312 kW |

- Temperatures are the bubble points at those pressures (Raoult's law with SRC-8's vapour
  pressures; the dissolved propylene and HCl left out of the bubble points).
- Reflux R = 1.3 times Underwood's minimum for a saturated-liquid feed. C-201's key pair is
  1-chloropropene against allyl chloride (relative volatility 1.31 at 340 K, King's form of
  Underwood's equation): taking 80 % of a 0.8 mol% component that close to the product needs a
  large reflux, so C-201 is the largest steam user. Leaving more 1-chloropropene in the product
  (it is 0.18 wt% now) would cut it; the product's tolerance for it is not known (open input).
  C-202 separates allyl chloride from 2,3-dichloropropene (relative volatility 4.30). The boil-up
  is condensed at the top's temperature; the reboiler closes each column's energy balance on
  formation-basis enthalpies. Stages are not set (no column model in core, L-1).
- Losses of allyl chloride: 1 % with the lights (23 kg/h) and 0.5 % with the heavies (11 kg/h).

## D-008 Heat and power: every energy flow (2026-12-10)

| stream | what | kW | basis |
|---|---|---|---|
| Q1 | E-101 feed-effluent exchanger (internal) | 1186.9 | D-005 |
| Q2 | E-103 chlorine heater, LP steam | 10.2 | D-005 |
| Q3 | E-104 effluent cooler to cooling water | 1140.4 | D-005 |
| Q4 | C-101 reboiler, LP steam | 73.3 | D-006 |
| P1 | C-101 refrigeration power | 306.2 | D-006 |
| Q5 | C-101 condenser and refrigeration to cooling water | 765.4 | D-006 |
| Q6 | A-101 absorber to cooling water | 344.2 | D-006 |
| P2 | D-101 chiller power | 26.1 | D-006 |
| Q7 | D-101 chill and chiller to cooling water | 130.3 | D-006 |
| P3 | K-101 recycle compressor | 136.0 | D-006 |
| Q8 | C-201 reboiler, LP steam | 808.1 | D-007 |
| Q9 | C-201 condenser to cooling water | 798.9 | D-007 |
| Q10 | C-202 reboiler, LP steam | 265.9 | D-007 |
| Q11 | C-202 condenser and product cooler to cooling water | 311.8 | D-007 |
| P4 | liquid pumps (300 kPa at 50 %, ASSUMED) | 2.4 | script |

Per kg of allyl chloride (unallocated): LP steam 0.506 kWh (450 kPa(a), ASSUMED level),
cooling water 1.528 kWh, electricity 0.206 kWh (0.134 of it C-101's refrigeration). Enthalpies:
ideal gases on SRC-8's formation enthalpies and heat capacities (the chlorinated components' gas
heat capacities as cubic fits to thermo's TRC and Joback values, within 0.06 cp/R over 298-800
K); liquids at the gas enthalpy less the heat of vaporization of process/materials.yaml plus a
constant liquid heat capacity. The crude dichlorides leave hot (374 K) to their tank; their
cooler is not modelled (about 10 kW). No heat integration beyond E-101 at this stage.

## D-009 Co-products and their allocation (2026-12-10)

Decided: the hydrochloric acid and the crude dichlorides are **co-products**, not wastes.

- **Hydrochloric acid 32 wt%** (1.755 kg per kg of allyl chloride, 0.562 kg HCl): merchant or
  captive acid (SRC-4: absorbed in water to hydrochloric acid). Burden share 0, as
  benzyl-chloride-1 and benzoyl-chloride-1 give their acid: its price per kg is well below an
  organic chloride's, so the WBCSD rule (docs/system-model.md step 3) gives economic allocation
  with a small share; no open price is in the registry, so 0 stands for it (conservative for
  the organic products). Not linked to any consumer, for the reason benzyl-chloride-1 D-009
  gives.
- **Crude dichlorides** (0.121 kg/kg: 50 wt% 1,3-dichloropropene, 26 wt% 2,3-dichloropropene
  with the heavy others, 19 wt% 1,2-dichloropropane, 4 wt% allyl chloride): the raw material of
  1,3-dichloropropene soil fumigant, which SRC-3 says is often taken off from these bottoms.
  Shares with the allyl chloride by mass, 0.8922 / 0.1078 (2285.4 and 276.0 kg/h), the WBCSD
  rule's result for a price ratio below 5 (ASSUMED without a sourced price). Registered under
  the slug `1-3-dichloropropene` (its main component).
- **The light chlorides and the purge** are wastes to treatment outside the boundary (D-010).
- Rejected: the heavies as a waste to incineration (a sold product, SRC-3); substitution
  credits (not in the cut-off database).

## D-010 Preliminary gate-to-gate LCI (2026-12-10)

`cheme assess lca --write` builds the inventory from the design case per kg of allyl chloride
(S21), allocated as D-009. In the Atlas build (lca/mappings.yaml): propylene to
propylene-pdh-1, chlorine to chlor-alkali-1 (oxygen-free chlorine linked kg for kg to its gas,
D-003), LP steam as heat, the absorber water as deionised water; electricity, cooling water and
the condensate through the shared proxies. Gaps: the light chlorides' thermal oxidation (62 g/kg)
and the purge's combustion (13 g/kg), with their CO2. Not estimated (`emission_exclusions`):
fugitive losses, the tanks' breathing and the carbon removed at shutdowns. Benchmarks:
`alc-specific-propylene` against SRC-2's selectivities (0.636-0.654 kg/kg at full recycle; the
model's 0.649 includes its purge and column losses), `alc-specific-chlorine` without an open
reference (floor 0.9265 kg/kg; the model 1.110).

## D-011 Hazards (2026-12-10)

- **Allyl chloride** (SRC-6): highly flammable (flash point -32 C), harmful by all routes,
  suspected mutagen and carcinogen (H341, H351), organ damage (H373), very toxic to aquatic life;
  closed handling, nitrogen blanketing, vents to the thermal oxidiser.
- **Chlorine and propylene in the reactor**: chlorine with propylene is a flammable and, rich in
  chlorine, an explosive mixture; the jets mix it in milliseconds (SRC-1) so that the chlorine
  never meets the propylene unmixed. A hand screening (core's reactor-hazard screen needs one
  inlet stream; R101 has two): at the design ratio the adiabatic rise is about 198 K (595 to 793
  K); if the propylene falls while the chlorine runs on, the same selectivities give about 854 K
  at a ratio of 3 and 948 K at 2 (scripts/balance.py's enthalpies), where pyrolysis and carbon
  formation run away (SRC-2, SRC-3). These are lower bounds: the screening keeps the design
  selectivities, while a lower ratio over-chlorinates (more dichloropropenes, each releasing more
  heat per mol of propylene) and makes more carbon. So the ratio is the first protection layer:
  chlorine flow ratio-controlled to the propylene, a trip of the chlorine on low propylene flow,
  low ratio and high outlet temperature.
- **Unreacted chlorine downstream**: if the reactor runs cold (low preheat, start-up, a failed
  light-off) the chlorine does not react completely and reaches the prefractionator, where it
  meets liquid propylene at 233 K; chlorine dissolved in cold liquid propylene can react
  uncontrolled (addition to 1,2-dichloropropane) in the column or the refrigerated condenser.
  Protection: a trip of the chlorine on low reactor outlet temperature and low propylene
  preheat, a light-off sequence (propylene loop hot before chlorine, chlorine raised from a
  reduced ratio), and a chlorine analyser on the effluent (basic engineering).
- **Back-flow of propylene into the chlorine line**: the propylene side runs at a higher
  pressure (700 kPa(a) at the jets against 380 kPa(a) of chlorine); on a chlorine pressure loss
  propylene would flow back into the chlorine header and react there. Protection: check valves
  and automatic block valves (double block and bleed) on the chlorine inlets, a low chlorine
  pressure trip, a chlorine pressure kept above the reactor's.
- **Carbon** deposits in the reactor and on E-101's hot side force periodic shutdowns for
  cleaning (SRC-2); a decoking procedure and its vent are basic-engineering items.
- **HCl and wet chlorides**: corrosive with water; dry service up to the absorber, graphite or
  lined equipment for the acid; nickel alloys on the hot chloride side (ASSUMED, to be
  confirmed).
- **Refrigeration at 233 K**: propylene as the refrigerant (flammable), low-temperature steels
  for C-101's top.

## D-012 Linking consumers (2026-12-10)

- No library entry consumes allyl chloride yet; epichlorohydrin (#1119) would.
- The crude dichlorides feed no library entry (no 1,3-dichloropropene fumigant process).
- Hydrochloric acid: not linked (D-009).

## Method and dependency table

| quantity | method | where |
|---|---|---|
| fresh propylene, absorber water | core design specifications (ADR 0070) | flowsheet `specs:` |
| purge fraction | core design specification on a splitter | flowsheet `specs:` inerts |
| recycle propylene | core tear (ADR 0060) | flowsheet `tears:` |
| R101 outlet | core selectivity model over six reactions | flowsheet R101, reactions.yaml |
| separators | core component splits (`recovery:`), ASSUMED | C101, A101, D101, C201, C202 |
| A101's water split | saturation at 308 K, checked by the script | scripts/balance.py |
| reactor energy check, every duty and power, S3, S7, S10, S18, S20, S22 temperatures | balance script | scripts/balance.py |

## Core features used (core 1.14.0)

Design specifications on feeds and on a splitter's fraction with a tear (ADRs 0060, 0070), the
selectivity model of a conversion reactor with parallel reactions, component separators
(`recovery:`), an adiabatic step (process/simulation.yaml), energy streams between steps, the
generated BFD and PFD, `cheme assess lca` with a curated allocation, the balance-output contract
of the library (ADR 0027).

## Core limits hit (each a candidate core issue)

- L-1: no continuous column model or column duty: the reboilers and condensers come from the
  script's Underwood estimate.
- L-2: no property package covers the chlorinated C3 components or HCl-water: gas enthalpies on
  formation enthalpies and fitted heat capacities, Raoult's law for the bubble points, the
  absorber's heat of solution by hand. Core's conversion duty would need ideal-gas data of every
  component, which the open data only give as estimates for three of them.
- L-3: no adiabatic outlet temperature from propagate: the reactor's energy is checked by the
  script, not solved.
- L-4: no full reactor-hazard screening of a step with two inlet streams (as benzyl-chloride-1).
- L-5: no flash or partial-condenser separator at a temperature: C-101's and C-201's splits are
  assumed, the A101 water split checked by the script.

## ASSUMED list

1. Operating hours 8000 h/a (D-002).
2. Propylene delivered as vapour at 700 kPa(a), 303 K; propane inert (D-003).
3. Chlorine free of oxygen (vaporised liquid chlorine), linked to chlor-alkali-1's gas (D-003).
4. Split of SRC-1's others: 0.79 to 1-chloropropene, 1.94 to 2,3-dichloropropene (D-004).
5. Formation enthalpies of 1,3- and 2,3-dichloropropene from estimates (D-004).
6. Recycle at 700 kPa(a) for the jets (D-005).
7. C-101: splits, condenser at 233 K, boil-up 0.3, refrigeration COP 1.5 (D-006).
8. A-101: 99.9 % HCl absorbed, 32 wt% acid, acid at 313 K, gas at 308 K saturated (D-006).
9. D-101: chill to 278 K, COP 4, all water and half the HCl slip removed (D-006).
10. Purge at 10 mol% propane in the recycle (D-006).
11. K-101: isentropic efficiency 0.75, drive 0.95 (D-006).
12. C-201 and C-202 splits, pressures, R = 1.3 Rmin (D-007).
13. Pumps: 300 kPa at 50 % (D-008).
14. LP steam 450 kPa(a), cooling water 298/308 K (D-008).
15. Allocation: dichlorides by mass, acid 0 (D-009).
16. Acid heat capacity 2.5 kJ/(kg K) (D-006).
17. Every temperature and pressure the flowsheet marks assumed outside the reactor (D-005 to
    D-007).

## Open inputs

- An open product specification of allyl chloride (the tolerance for 1-chloropropene sets
  C-201's reflux, D-007).
- The amount of carbon and its removal (D-004, D-011).
- What the chlorinator does with oxygen in chlorine gas (D-003).
- Open prices of hydrochloric acid, allyl chloride and 1,3-dichloropropene for the allocation
  (D-009).
- The 15 K gap between the computed adiabatic outlet and the patent's (D-005): measured
  formation enthalpies of the dichloropropenes, the reactor's heat loss.
