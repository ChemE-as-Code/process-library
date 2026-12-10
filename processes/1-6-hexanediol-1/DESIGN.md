# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
1,6-Hexanediol (HDO) from adipic acid via dimethyl adipate (DMA), issue
ChemE-as-Code/process-library#1423, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-10): library `main` (162248c7) with the core pin v1.14.0 (067587f).
Built from open sources only (patents on Google Patents, Wikipedia, PubChem, the open-source
property packages): the licensed encyclopedia article the issue points to was not read. The
whole material balance is calculated by `cheme process propagate` from the feeds' compositions,
the reactions and the specified splits, with design specifications and tear streams (core ADRs
0060, 0070). Template: `1-4-butanediol-1` (structure, a hydrogen cycle, the balance script).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was
read in this work (Google Patents machine text, Wikipedia, PubChem, the data packaged in
`chemicals` and `thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 8 124 815 B2, R. Pinkos (BASF SE): Process for preparing 1,6-hexanediol, https://patents.google.com/patent/US8124815B2/en | Example 1: adipic acid (from nitric acid oxidation of KA) esterified with methanol over the acidic ion exchanger Amberlite IR 120, "complete esterification"; DMA distilled at 18 mbar, boiling point 115 C, 99.98 %; gas-phase hydrogenation at 60 bar and 195-210 C over a copper catalyst, 0.15 kg ester per l catalyst and h, vaporiser at about 195 C, fresh hydrogen 4.5 mol per mol DMA, cycle gas about 80 mol hydrogen per mol feed; DMA conversion about 99.9 %; crude about 30 wt% methanol, 68 % HDO, 0.5 % methyl 6-hydroxycaproate, 0.06 % the HDO ester of 6-hydroxycaproic acid, 0.3 % hexanol, 0.1 % DMA; methanol removed with the bottoms up to 140 C, then fractionation at 100 mbar, reflux 5, bottoms about 185 C: HDO 99.9 %, yield about 90 %. The patent's subject is the nitrogen content of the product | read (Google Patents, first 100 000 characters); patent, facts only | D-001, D-004, D-005, D-006, D-007, D-010 |
| SRC-2 | US 6 008 418 A, K. G. Baur, R. Fischer, R. Pinkos, F. Stein, H. Rust, B. Breitscheidel (BASF), priority 1996-03-01, granted 1999-12-28: Process for preparing 1,6-hexanediol with a level of purity over 99%, https://patents.google.com/patent/US6008418A/en | the cyclohexane-oxidation route: the dicarboxylic acid solution (DCS) of 10-40 % adipic acid, 10-40 % 6-hydroxycaproic acid, 1-10 % glutaric and 5-hydroxyvaleric acid, 1-5 % each of 1,2- and 1,4-cyclohexanediols, 2-10 % formic acid, with 20-80 % water; dewatering; esterification example with 8.3 kg/h methanol to 5.5 kg/h of dewatered acid (mass ratio 1.5), sulfuric acid, 2.7 h, acid number about 10 mg KOH/g; first distillation at 1015 mbar, top 65 C, bottom 125 C; the 1,4-cyclohexanediols removed with the high boilers at 1 mbar; liquid-phase hydrogenation at 220 bar and 220 C over CuO/ZnO/Al2O3, 99.5 % conversion, above 99 % selectivity; recovered methanol of purity above 99 %; HDO 99.8 %; overall yield claimed above 95 % | read (Google Patents); patent, facts only | D-001, D-004 |
| SRC-3 | US 8 236 996 B2, R. Pinkos (BASF SE), priority 2009-11-26: Process for preparing 1,6-hexanediol, https://patents.google.com/patent/US8236996B2/en | the same Example 1 as SRC-1; esterification with at least equimolar alcohol, a molar excess of at least 2 per carboxyl group preferred, sulfuric or sulfonic acids or sulfonic-acid ion exchangers, water removed by distillation and the alcohol recycled; gas-phase hydrogenation at 5-100 bar (gauge), liquid phase 100-330 bar; copper catalysts preferred; distillation 5-3000 mbar | read (Google Patents); patent, facts only | D-004, D-005 |
| SRC-4 | US 6 407 294 B1 (BASF): Method for producing 1,6-hexanediol, https://patents.google.com/patent/US6407294B1/en | gas-phase hydrogenation of DMA over CuO/Mn2O3/Al2O3: claimed window 10-70 bar and hydrogen to ester 150-300 (preferred 180-280), chosen so that the reaction mixture never liquefies; every inventive example runs at 1:280 (170-220 C, 15-100 bar, 0.1 kg/(l h)); at 1:280, 45 bar and 190 C (Example 3): 100 % conversion, 96.8 % HDO, 1.3 % 5-ring by-products (2-methylcyclopentanol and others), 0.5 % C12 esters (6-hydroxyhexyl 6-hydroxycaproate and 6-hydroxyhexyl methyl adipate); the comparative examples at 1:80, 1:100 and 1:140 give 5-9 % C12 esters (Comp. Ex. 11, 1:80 at 45 bar: 67.4 % selectivity, 7.4 % C12 esters) and Comp. Ex. 14 at 1:520 and 60 bar 85.2 % selectivity; the excess hydrogen recycled with a purge against inerts; a prior process at a ratio of 457 flagged for its energy cost; liquid-phase prior art at 220 bar | read (Google Patents; the results table partly garbled in the machine text); patent, facts only | D-005 |
| SRC-5 | US 8 629 306 B2 (BASF): Method for producing 1,6-hexanediol, https://patents.google.com/patent/US8629306B2/en | the DCS route with a pre-hydrogenation of the DCS; DCS composition only as ranges (1-5 % 1,4-cyclohexanediols, 0.5-5 % 4-hydroxycyclohexanone, 2-10 % formic acid); C6 ester fraction 4.3-5.5 kg from 6.8 kg of ester bottoms in its examples | read (first 100 000 characters); patent, facts only | D-001 (rejected route) |
| SRC-6 | Tsai, Y.-T. et al. (2010), esterification of adipic acid with methanol over Amberlyst 35 in a packed bed, J. Taiwan Inst. Chem. Eng. 41, 414-420, doi:10.1016/j.jtice.2009.12.001 | abstract (as a search result): two consecutive reversible steps through monomethyl adipate; 313-343 K, methanol to acid 15-20; equilibrium conversion nearly independent of temperature (a small heat of reaction) | abstract only, the paper not read | D-004, D-008 |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment with the props extra, C. Bell, MIT) | formation enthalpies, kJ/mol: liquid methanol -238.4, water -285.825 (ATcT), DMA -862.8 (NIST WebBook as packaged), HDO -548.6 and 1-hexanol -377.5 (CRC); gas methanol -200.7, water -241.822 (ATcT), HDO -461.2, 1-hexanol -315.9 (CRC); solid adipic acid -994.3 (CRC); adipic acid's heat of fusion 36.30 kJ/mol; Morgan-Kobayashi heats of vaporization at 298.15 K (DMA 66.56, MMA 96.02) and at 523.15 K (HDO 66.2); heat capacities at 400 K (HEOS, Zabransky, Dadgostar-Shaw, Joback, TRCIG); vapour pressures (Landolt for DMA and MMA, Ambrose-Walton for HDO, HEOS for methanol and water); normal boiling points (CRC) | open-source packages queried 2026-12-10; single values, facts only, with their source and method; not open data (library ADR 0037); the underlying works (ATcT, the CRC Handbook, the NIST WebBook, the TRC tables, Zabransky et al.) were not read here | materials, reactions, scripts/balance.py, D-005, D-008 |
| SRC-8 | Wikipedia, 1,6-Hexanediol, https://en.wikipedia.org/wiki/1,6-Hexanediol; PubChem CID 12374 (PUG REST) | made industrially by hydrogenation of adipic acid or its esters; melting point 42 C, boiling point 250 C, flash point 102 C; uses in polyesters, polyurethanes (chain extender), acrylates; low toxicity, an eye and respiratory irritant; identity (formula, InChIKey) | read 2026-12-10; CC BY-SA and public domain, facts only | D-001, D-002, D-008, D-009, registry |
| SRC-9 | BASF technical data sheets for 1,6-hexanediol (flakes and molten), as shown in a web-search result (Knowde store pages; the pages refused the fetch) | 1,6-hexanediol min. 96 % (GC), 1,4-cyclohexanediols max. 3 %, water max. 0.1 %, colour max. 15 APHA, acid number max. 0.1-0.3 mg KOH/g, C6 diols min. 99 % | search snippet only, not opened; facts only | D-002 (a grade from the cyclohexane route carries cyclohexanediols) |
| SRC-10 | Johnson Matthey, 1,6-hexanediol production technology (matthey.com, as shown in a web-search result; the page now redirects) | adipic acid esterified to DMA, vapour-phase hydrogenation over a base-metal catalyst; 60 kt/a licensed, two plants | search snippet only, not opened; vendor claim | D-001 (the route is licensed and run) |
| SRC-11 | processes/adipic-acid-1, methanol-1, hydrogen-1 (this library) | the feeds' grades: adipic acid crystals 99.87 wt% (0.09 wt% glutaric, 0.04 wt% succinic acid); methanol grade AA, 99.91 mol% with water, 300 kPa(a), 313 K; hydrogen 99.9 mol% with nitrogen, 2850 kPa(a), 313 K | library, internal | D-003, D-010 |
| SRC-12 | Ullmann's Encyclopedia of Industrial Chemistry, Alcohols, Polyhydric (the issue's pointer, doi:10.1002/14356007.a01_305.pub2) | - | not read (licensed; this is a clean-room entry from open sources) | none |

Searched and not found openly (2026-12-10): a plant's consumption of adipic acid, methanol,
hydrogen, steam or power per tonne of HDO; kinetics of the DMA hydrogenation; the catalysts' and
the ion exchanger's lives; an open DCS composition from a real plant; a sourced world production
volume of HDO.

## D-001 Route and boundary (2026-12-10)

Decided: adipic acid esterified with methanol, DMA distilled and hydrogenated in the gas phase
over a copper catalyst, the methanol recycled, the HDO distilled under vacuum: the route of
SRC-1 (and SRC-3), which an open patent describes end to end with one example (esterification,
DMA distillation, hydrogenation conditions and its crude composition, product distillation) and
which a licensor reports as running (SRC-10). Its feed is a defined substance that the library
makes (adipic-acid-1), as are methanol (methanol-1) and hydrogen (hydrogen-1), so the LCI links
all three raw materials. The boundary is the plant gate: adipic acid, methanol make-up and
hydrogen in; utilities from the site; the esterification water to biological treatment, the
purge to the fuel gas, the light ends and the residue to incineration.

Rejected, as the issue asked to choose the better-sourced base case:
- **The cyclohexane-oxidation acid mixture (BASF's DCS route)**: the aqueous by-product acids
  of KA oil manufacture dewatered, esterified with methanol, the 1,4-cyclohexanediols removed
  as high boilers, the C6 ester fraction hydrogenated at 220 bar in the liquid phase (SRC-2,
  SRC-5). Its patents give rich examples, but the feed is only given as ranges (10-40 %
  adipic acid, 10-40 % 6-hydroxycaproic acid, many minor acids and diols, 20-80 % water), no
  example states one composition, and every split and yield would hang on an invented feed.
  Its feed has no library producer either: cyclohexanone-1 makes cyclohexanone by phenol
  hydrogenation, not by cyclohexane oxidation, and an LCI would need an allocation of the KA
  plant's burdens to a waste-acid by-product that no open source sets. It is a candidate for
  its own entry once a cyclohexane-oxidation KA producer exists in the library.
- **Liquid-phase hydrogenation of DMA at 220-300 bar** (SRC-2, SRC-4's prior art): high
  selectivity, but SRC-4 and SRC-3 present the gas phase at 15-100 bar as the lower-pressure
  alternative, and SRC-1's only full example runs in the gas phase.
- **Direct hydrogenation of aqueous adipic acid** (Co, Re or Ru catalysts, SRC-3 mentions it):
  no open example with yields was read.
- **Bio-based routes** (from 5-hydroxymethylfurfural or bio-adipic acid): not read; they would
  change the entry's feedstock basis.

## D-002 Capacity, product and operating hours (2026-12-10)

30 kt/a of HDO in 8000 h (3.75 t/h), ASSUMED: a normalisation basis for the inventory of the
order of a single train (one producer reports more than 70 kt/a over two sites and a licensor
60 kt/a over two plants, both search snippets, SRC-10), not an owner figure. The product is
C-303's distillate cooled to 333 K and stored molten (18 K above its melting point, ASSUMED):
99.91 wt% HDO with 0.07 wt% methyl 6-hydroxyhexanoate and traces of DMA and hexanol, as the
ASSUMED splits give it (D-007); SRC-1 reaches 99.9 %. No customer specification was read beyond
SRC-9's grade (min. 96 % HDO with up to 3 % 1,4-cyclohexanediols, which come with the DCS route
and are absent here). The nitrogen content that SRC-1 is about is not modelled (the feeds carry
no nitrogen compounds in the model).

## D-003 Feeds (2026-12-10)

The feeds are the library producers' products (SRC-11). Adipic acid crystals at 313 K, taken as
pure: adipic-acid-1's 0.09 wt% glutaric and 0.04 wt% succinic acid would form their methyl
esters, which C-103 and C-302 would carry to the light ends; not modelled. Methanol grade AA
(99.91 mol%, the rest water) at 300 kPa(a). Hydrogen at 99.9 mol% with 0.1 mol% nitrogen at
2850 kPa(a). Their flows are not given: core's design specifications solve them (D-004,
D-005).

## D-004 Esterification and ester distillation (2026-12-10)

- **Dissolver and feed.** The adipic acid is dissolved in the methanol recycled from C-102 and
  C-301 and the half-ester recycle (V-101). The design specification `methanol` sets the
  make-up so that R-101 receives 1.5 kg of methanol per kg of acid. That is SRC-2's example
  ratio (8.3 kg/h methanol to 5.5 kg/h of dewatered acid), transferred to pure adipic acid: 6.8
  mol per mol, above SRC-3's preferred 2 mol per carboxyl group (ASSUMED transfer).
- **R-101.** Fixed beds of a sulfonic-acid cation exchanger (SRC-1: Amberlite IR 120) at 383 K
  and 500 kPa(a), ASSUMED inside SRC-2's preferred 90-200 C; the residence time of SRC-2's
  example (2.7 h) sizes it roughly (equipment list). Per pass 96.9 % of the acid goes to DMA (E1)
  and 3.1 % stays as the half ester monomethyl adipate (E2). That share comes from SRC-2's acid
  number after esterification, about 10 mg KOH/g: as half ester in an MMA/DMA mixture that is
  2.85 wt% MMA, 3.1 mol% (process/reactions.yaml). SRC-1 reports "complete esterification" without a
  number. The recycled half ester converts like the fresh acid (E3, 96.9 %, ASSUMED). The
  esterification is nearly thermoneutral (SRC-6; +0.35 kJ/mol on the formation enthalpies,
  D-008). The equilibrium is not checked: with the water of reaction in the liquid (2 mol per
  mol), the residual 3 % half ester implies an equilibrium constant of about 13 for the second
  step, which no open source read confirms (I-02).
- **C-101** strips the methanol and the water at about atmospheric pressure, the esters leave
  from the bottom at 398 K (SRC-2's first distillation: 1015 mbar, top 65 C, bottom 125 C);
  ASSUMED splits 99.5 % methanol and 98 % water overhead. Its overhead goes to C-102 as vapour.
- **C-102** recovers the methanol (99.9 % overhead, 0.2 % of the water with it) and leaves the
  esterification water with 0.4 wt% methanol from the bottom (SRC-2's alcohol recovery: methanol
  of purity above 99 % at 1015 mbar, 65 C); ASSUMED splits.
- **C-103** distils the DMA at 1.8 kPa(a) and 388 K (SRC-1's 18 mbar and 115 C): 99.5 % of
  the DMA overhead with 0.2 % of the half ester (about 23 times less volatile at 388 K by
  thermo's vapour pressures); the bottoms return to V-101 (ASSUMED splits).

## D-005 Hydrogenation (2026-12-10)

- **Conditions.** R-201 is an adiabatic fixed bed of a copper catalyst at 6100 kPa(a) inlet and
  6000 kPa(a) outlet, 473 K inlet (SRC-1: 60 bar, 195-210 C). The catalyst volume, about 38 m3,
  follows from SRC-1's 0.15 kg ester per l and h (ASSUMED scale-up).
- **Shares.** DMA converted 99.90 %: 98.72 % to HDO (H1), 0.59 % to methyl 6-hydroxyhexanoate
  (H2), 0.50 % to hexanol (H3), 0.09 % to the C12 ester (H4), as SRC-1's crude composition gives
  them as molar shares of the C6 units (process/reactions.yaml). The residual half ester
  is hydrogenated completely (H5, ASSUMED). SRC-4's 5-ring by-products (0.2-1.7 % in its
  examples) are not in SRC-1's crude and are not modelled (L-4).
- **Hydrogen.** The design specification `hydrogen` sets the fresh hydrogen at 4.5 mol per mol
  of DMA, SRC-1's figure; 3.99 mol are consumed, the rest leaves with the purge. The purge
  fraction, 0.148 % of the cycle gas (ASSUMED), then holds the reactor inlet at 349 mol of
  hydrogen per mol of DMA with 0.87 mol% nitrogen in the cycle gas.
- **Why 349 and not SRC-1's 80 mol per mol.** At 60 bar the reactor outlet carries about 1 mol of
  HDO per mol of DMA fed. Its partial pressure must stay below its vapour pressure for a
  gas-phase bed. SRC-1's cycle of about 80 mol per mol would put the DMA's partial pressure at
  about 70 kPa, above its 39-61 kPa vapour pressure at 468-483 K (thermo). The HDO's would be
  about 70 kPa at the outlet, against 17-29 kPa. So by these vapour pressures that feed would not be
  fully vaporised and the product would condense in the bed; the example's "per mol of feed"
  may count differently. SRC-4 claims 150-300 mol per mol (preferably 180-280) so that the mixture never liquefies, runs every inventive example at 1:280, and gets 67 % selectivity with 7.4 % C12 esters at 1:80 and 45 bar (its Comp. Ex. 11): so SRC-1's 98.7 % at "80" must be another regime or another basis of counting. Here 349 is chosen so that the outlet
  (481 K) holds 16.8 kPa of HDO, 0.64 of its vapour pressure. That vapour pressure is
  Clausius-Clapeyron through HDO's normal boiling point (523.15 K, SRC-8) with thermo's heat of
  vaporization there: thermo's default for HDO (Ambrose-Walton) gives only half the boiling
  point's pressure and is not used. At the inlet the DMA's partial pressure is 17.5 kPa,
  against 25 kPa at 453 K. 349 is above SRC-4's claimed maximum of 300, and SRC-4 calls a ratio
  of 457 too costly in energy. The real justification is the partial pressure: at 60 bar and
  349 mol per mol the ester holds about 17 kPa at the inlet, close to the about 16 kPa of
  SRC-4's 1:280 at 45 bar, so the gas is as dilute per mol of ester as in SRC-4's inventive
  examples. The shares are still SRC-1's (I-03).
- **Gas loop.** The feed/effluent exchanger E-201 vaporises the DMA into the cycle gas and
  heats it to 453 K; E-202 superheats it to 473 K on HP steam. The effluent leaves E-201 at
  354 K and E-203 cools it to 313 K. V-201 separates the cycle gas (hydrogen, nitrogen and 41 %
  of the methanol, the vapour share Raoult's law gives at 313 K and 5900 kPa(a), ASSUMED);
  K-202 recompresses it to 6400 kPa(a). The fresh hydrogen is compressed by K-201 from 2850 to
  6400 kPa(a). Dissolved hydrogen in the crude is not modelled (L-5).

## D-006 Methanol recovery after the hydrogenation (2026-12-10)

C-301 takes the methanol of the crude overhead at about atmospheric pressure and returns it to
the esterification. Its bottom is held at 413 K (SRC-1: bottoms up to 140 C, to protect the
product), where Raoult's law leaves about 9 mol% methanol in the hexanediol, so 95.2 % of the
methanol goes overhead (ASSUMED). The rest goes on to C-302's light ends; this is the main
methanol loss of the plant, 0.031 kg per kg of HDO, and a recovery from the light ends is an
open option (I-05).

## D-007 Product distillation (2026-12-10)

- **C-302** (10 kPa(a) top, reflux 5 as SRC-1's fractionation) takes the residual methanol and
  water, 99 % of the hexanol, 95 % of the DMA, 90 % of the methyl 6-hydroxyhexanoate and 0.3 %
  of the HDO overhead into the light ends (ASSUMED splits by the boiling order: hexanol 430 K
  and DMA 504 K below HDO's 523 K; methyl 6-hydroxyhexanoate has no boiling point read and is
  ASSUMED between).
- **C-303** (10 kPa(a) top, as SRC-1's 100 mbar; reflux 1, ASSUMED) takes 99 % of the HDO
  overhead at 454 K with the remaining light traces; the bottoms (1 % of the HDO with the C12
  esters, 458 K as SRC-1's about 185 C) go to incineration. The C12 esters could be
  transesterified with methanol and recycled, as SRC-2 does with its high boilers; not done at
  this stage (I-05).
- **Product.** 3753 kg/h, 99.91 wt% HDO, cooled to 333 K. Yield 97.4 % on adipic acid, an
  upper bound: only the modelled by-products, the HDO in the light ends and the residue are
  losses (D-010).

## D-008 Heat and power: every energy flow (2026-12-10)

No property package of core covers these esters and diols (L-2). R-101's duty (Q1) is core's
conversion duty (propagate, `calculated`). `scripts/balance.py` gives every other duty and
power (balance-output contract, library ADR 0027) on one basis: the formation enthalpies at
298.15 K. A liquid is at Hf(liquid) + cp (T - 298.15); a vapour at Hf(liquid) + Hvap(298.15 K) +
cp_ideal_gas (T - 298.15); hydrogen and nitrogen are ideal gases; heat capacities are constant
at 400 K (SRC-7). The script recomputes Q1 on the same data and agrees with core (828.9 kW).
Packaged gas values are used where they exist: methanol, water, HDO and hexanol, so their heats
of vaporization are the gas less the liquid value. For DMA and MMA the heat of vaporization is
thermo's Morgan-Kobayashi estimate. Group arguments, ASSUMED, fill what is not packaged: MMA
is the mean of adipic acid and DMA, methyl 6-hydroxyhexanoate the mean of DMA and HDO (the same
atoms as their average), and the C12 ester is MHC + HDO - methanol (a transesterification taken
as thermoneutral). The adipic acid feed is solid; dissolved in methanol it is counted as a liquid,
its heat of fusion (36.3 kJ/mol) standing for its heat of solution (ASSUMED), which cools the
dissolver to 297 K. The heats of reaction this gives: esterification +0.35 kJ/mol (liquid),
DMA to HDO -66.4 kJ/mol (gas). The script closes the plant's energy balance within 0.01 kW.

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 828.9 | R-101's feed heater on LP steam: the feed from 297 to 383 K and the heat of esterification (core) |
| Q2 | 3231.7 | C-101's reboiler, LP steam 450 kPa(a) |
| Q3 | 1144.0 | C-101's reflux condenser, reflux 0.5 (ASSUMED); the overhead to C-102 as vapour |
| Q4 | 810.4 | C-102's reboiler, LP steam |
| Q5 | 3075.5 | C-102's condenser, reflux 1.0 (ASSUMED) |
| Q6 | 88.9 | E-102, the water to 313 K |
| Q7 | 807.2 | C-103's reboiler, MP steam 2000 kPa(a) |
| Q8 | 834.0 | C-103's condenser, reflux 0.5 (ASSUMED) |
| Q9 | 12796.4 | E-201 feed/effluent exchanger (internal) |
| Q10 | 1924.4 | E-202 feed superheater, HP steam 4000 kPa(a) |
| Q11 | 4668.2 | E-203 effluent cooler |
| Q12 | 1199.4 | C-301's reboiler, MP steam |
| Q13 | 816.3 | C-301's condenser, reflux 0.3 (ASSUMED) |
| Q14 | 382.9 | C-302's reboiler, HP steam |
| Q15 | 251.1 | C-302's condenser, reflux 5 |
| Q16 | 1123.4 | C-303's reboiler, HP steam |
| Q17 | 1139.3 | C-303's condenser, reflux 1.0 (ASSUMED) |
| Q18 | 381.7 | E-301 product cooler |
| P1 | 2.3 | P-101, pump efficiency 0.70, drive 0.95 (ASSUMED) |
| P2 | 135.5 | K-201, one stage, isentropic efficiency 0.75, drive 0.95 (ASSUMED) |
| P3 | 14.4 | P-201 |
| P4 | 950.3 | K-202, isentropic efficiency 0.75, drive 0.95 (ASSUMED) |
| P5 | 80 | vacuum pumps and column pumps (ASSUMED allowance) |

Per kg of product: 1.298 kWh LP steam, 0.535 kWh MP steam, 0.914 kWh HP steam, 3.30 kWh to
cooling water, 0.315 kWh electricity. The esterification's methanol excess dominates the LP
steam (C-101 and C-102 evaporate about 5 t/h of methanol). C-303's condenser (1.14 MW at
454 K) could raise LP steam for C-102 or R-101; not done at this stage (I-06). The script
derives the temperatures of the dissolver's outlet (S3), the pumps' and compressors' discharges
(S4, S13, S14, S26), the hydrogenation feed (S15), R-201's adiabatic outlet (S18) and the
effluent after E-201 (S19, its hexanediol and esters counted as condensed, the methanol and
water as vapour); the flowsheet takes them from it.

## D-009 Hazards (2026-12-10)

- **Hydrogen at 6 MPa.** R-201, the gas loop, K-201 and K-202 hold about 27 t/h of a
  hydrogen-rich gas at 5900-6400 kPa(a): a flammable and fire hazard, and hydrogen
  embrittlement is a materials question for basic engineering. The purge goes to the fuel gas.
- **Thermal screening of R-201** (the script's numbers; core's `reactor-hazards` cannot screen
  R-201 without ideal-gas entropies of the esters, which no open source gave, L-1). At the design
  point the adiabatic rise is 7.5 K (473 to 481 K): the cycle gas is the heat sink. If the cycle
  gas is lost (K-202 trip) while the DMA and the fresh hydrogen keep coming, the hydrogenation's
  heat into the DMA and its 4.5 mol of hydrogen would raise the bed by about 165 K, to about
  640 K. That is far above the operating window and would damage the copper catalyst (sintering
  is a known risk of copper catalysts, not sourced here) and could start side reactions. So a
  K-202 trip or a low cycle-gas flow must stop the DMA feed (P-201) and the fresh hydrogen. A
  bed high-temperature trip does the same. Core's screen of R-101: thermoneutral (adiabatic rise
  0.0 K), no thermal hazard from the reaction.
- **Methanol.** About 7.1 t/h of methanol circulate (flammable and toxic); the light ends are
  mostly methanol.
- **Vacuum columns.** Air ingress into C-103, C-302 and C-303 at 1.8-12 kPa(a) with hot organics:
  leak testing and oxygen monitoring of the vacuum vents at the next stage.
- **Product.** HDO has low toxicity and irritates eyes and the respiratory tract; flash point
  102 C (SRC-8); stored molten at 333 K under nitrogen (ASSUMED).

## D-010 Preliminary gate-to-gate LCI (2026-12-10)

`lca/lca.yaml` takes every exchange of the design case per kg of product (`cheme assess lca
--write`). In the Atlas LCI (`scripts/build_lci.py`), lca/mappings.yaml links the adipic acid to
adipic-acid-1 (kg for kg: its 0.13 wt% glutaric and succinic acid are counted as adipic acid, a
0.13 % overstatement accepted at the concept stage), the methanol make-up to methanol-1, the
hydrogen to hydrogen-1 and the three steam levels as heat (kWh). The shared lci/mappings.yaml
links electricity (medium voltage), cooling water (its screening proxy per kWh rejected) and the
esterification water (the wastewater proxy per kg). The Atlas gaps are the purge's combustion,
the light ends' and the residue's incineration: the shared vocabulary has no entry for these
treatments. The purge, the light ends and the residue carry no chemical slug in process.yaml on
purpose: as `hydrogen` or `methanol` they would be linked to the background's production of that
substance as if bought. The core study (`cheme assess lca`, lca/gaps.csv) links no background,
so there every exchange is listed as missing with the activity it should connect to. One
product, no allocation (the light ends and the residue are wastes; their fuel value is not
credited).

**The yields are upper bounds.** 97.4 % on adipic acid and 88 % of the hydrogen in the products
count only the losses the model carries: the purge, the by-products, the HDO in the light ends and
the residue. Methanol decomposition or methylation over copper (SRC-4 mentions methanol as a
possible methylating agent), the 5-ring by-products, the dissolved hydrogen lost on letdown,
fugitive losses and the impurities of the adipic acid are not modelled. No open plant consumption
was found (benchmarks: `no_open_reference`), so the feeds per kg are optimistic, not plant
figures.

Inputs not in the inventory: the ion exchanger of R-101 and the copper catalyst of R-201 (no
open life or loss read); an amount would be a guess. Each is an open input (I-04).

## Method and dependency table

| value | from | changes when |
|---|---|---|
| feeds S1, S2, S12 and every other flow and composition | propagate: specs, R101, R201, separators, purge, tears | reactions.yaml, the splits, the targets |
| Q1 | propagate (conversion duty of R101) | S4, S5 or the heats of reaction |
| Q2 to Q18, P1 to P5, the temperatures of S3, S4, S13, S14, S15, S18, S19, S26 | scripts/balance.py | any stream (rerun the script after propagate) |
| column temperatures (S9, S10, S11, S29, S31, S32, S34) | design values from the sources or Raoult's law (D-004, D-006, D-007) | the compositions or the pressures |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.14.0)

- `specs:` with three design specifications on feeds, two of them `ratio` targets (ADR 0070)
- `recovery:` component separators on seven steps (ADR 0070)
- `tears:` on four streams, converged with the specifications (ADR 0060)
- `reactor: conversion` with three and five reactions; core's conversion duty for R101
- `process/simulation.yaml` declaring R201 adiabatic

## Core limits hit (each a candidate core issue)

- **L-1** No thermal screening of a gas-phase conversion reactor without ideal-gas entropies of
  every component: `reactor-hazards` reports R201's adiabatic rise as unknown. The esters have
  no packaged entropy, so the screening is in the script (D-009).
- **L-2** No property package covers DMA, the half esters, HDO and their mixtures with methanol
  and water: the duties come from scripts/balance.py, and the separators' volatilities and the
  dew point of R-201 are not checked by core. thermo's default vapour pressure of HDO disagrees
  with its normal boiling point (D-005).
- **L-3** No model of a continuous column: C-101 to C-103 and C-301 to C-303 are component
  splits, their duties hand-estimated from ASSUMED refluxes in the script (as 1-4-butanediol-1
  L-3, core issue ChemE-as-Code/core#400).
- **L-4** By-products are lumped: the C12 ester stands for every heavy; the 5-ring by-products,
  methanol side reactions and the esters of the adipic acid's impurities are not modelled.
- **L-5** Gas solubility: the hydrogen dissolved in the crude at 5900 kPa(a) is not carried by
  a component separator; it leaves with the cycle gas in the model.
- **L-6** Temperatures of mixers, pumps and compressors are not derived by propagate: the
  script solves them (as 1-4-butanediol-1 L-6, core issue ChemE-as-Code/core#399).

## Open inputs

- I-01 Product specification (purity, colour, acid number, nitrogen) and capacity: owner
  input.
- I-02 The esterification's equilibrium and the residual half ester for pure adipic acid at
  383 K (D-004): an open equilibrium constant or a reactive-distillation design.
- I-03 The hydrogenation's selectivity at the chosen hydrogen ratio (349 mol per mol): SRC-1's
  by-product shares are optimistic there (SRC-4 at 1:280: 96.8 % selectivity with 1.3 % 5-ring
  by-products, against SRC-1's 98.7 % HDO); and the catalyst's activity at 0.15 kg/(l h); kinetics for the bed and a hot-spot check (D-005).
- I-04 The lives of the ion exchanger and the copper catalyst, for the LCI (D-010).
- I-05 Recovery of the methanol from the light ends and transesterification of the C12 esters
  back to the hydrogenation (D-006, D-007).
- I-06 Heat integration: C-303's condenser raising LP steam; a cheaper esterification with
  less methanol excess (reactive distillation) (D-008).
- I-07 The cyclohexane-oxidation (DCS) route as a second entry once a KA producer by cyclohexane
  oxidation exists in the library (D-001).
