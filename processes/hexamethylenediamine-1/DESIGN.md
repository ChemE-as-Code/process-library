# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Hexamethylenediamine (HMDA) by hydrogenation of adiponitrile, issue
ChemE-as-Code/process-library#577, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` at ef715ff0 with the core pin 1.13.0. Core 1.13
solves design specifications with component separators (core ADR 0070) and tear streams (ADR
0060), and writes a conversion step's duty from declared heats of reaction and the streams'
sensible heats (ADR 0059). This entry uses all three, so the whole material balance and the
reactor's duty are calculated by `cheme process propagate` from the feeds' compositions, the
selectivities and the specified splits. Templates: `vinyl-acetate-1` (structure, source register,
balance-output script), `aniline-1` (a hydrogenation with a recycle gas and purge). Requires
cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text, Wikipedia, PubChem, the data packaged in `chemicals`
and `thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 3 821 305 A, G. Bartalini, M. Giuggioli (Montedison Fibre), priority IT 53940/69 of 1969-11-07, granted 1974-06-28: Process for the manufacture of hexamethylenediamine, https://patents.google.com/patent/US3821305A/en | continuous liquid-phase hydrogenation of adiponitrile in a medium of HMDA, water and caustic alkali with finely divided Raney nickel (pure or with a little chromium), 60-100 C, 20-50 atm; catalyst above 1 part per 100 parts of liquid (preferably 3-20), alkali 0.2-12 mol per kg of catalyst (preferably 1-3), water 2-130 mol per mol of alkali; a vertical tubular vessel stirred by an internal ejector with the hydrogen, gas-liquid separation and clarified-product draw at the top, gas recycled by a pump and partly vented to hold its hydrogen content; Example 1 (800 h): 75 C, 30 atm, Cr-Raney nickel 12 parts per 100 parts of liquid, NaOH 1.25 mol per kg of catalyst, water 14.9 mol per mol of NaOH (about 4 wt% of the medium), adiponitrile 30 kg/h, catalyst suspension 0.87 kg/h (26 parts catalyst per 100 parts water), caustic solution 0.66 kg/h at about 2 %, HMDA yield 99.2 % on adiponitrile, ammonia, hexamethyleneimine and aminocapronitrile together about 400 ppm (as ammonia), non-distillable residue and high boilers 0.3 %, fresh catalyst 0.6 parts per 100 parts of adiponitrile (0.3 with reused catalyst); comparative Examples 2-5 with less or more caustic or water give lower yields and more impurities | read (Google Patents machine text; the OCR is garbled in places, e.g. the product flow "3 l .9 kg/h") ; patent, facts only | D-001, D-004, D-005, D-006 |
| SRC-2 | US 9 446 373 B2 (Radici Chimica), priority 2011-04-15: Process for the production of hexamethylenediamine, https://patents.google.com/patent/US9446373B2/en | gas-lift reactor with Raney catalyst, water and an inorganic base (NaOH preferred), 60-100 C (preferably 70-90), hydrogen partial pressure 10-50 bar (preferably 20-35), water 2-130 mol per mol of base, base 0.2-12 mol per kg of catalyst, catalyst 1-35 wt% of the medium; the catalyst drawn off continuously, washed counter-currently with water (0.1-10 kg per kg of medium) and returned; the wash water mixed with raw HMDA separates the alkali into an aqueous phase to disposal (about 76 % of the sodium in Example 2); overall HMDA recovery better than 98 %; fresh catalyst 0.3-2 kg per t of HMDA (preferably 0.4-0.9), 0.65 kg per t in Example 1 | read (Google Patents, first 100 000 characters); patent, facts only | D-001, D-004, D-005, D-010 |
| SRC-3 | US 12 415 775 (BASF SE), priority EP 20165605.5 of 2020-03-25: Process for the preparation of hexamethylenediamine by hydrogenation of adiponitrile, https://patents.google.com/patent/US12415775 | two industrial routes: with ammonia at high pressure over iron (or ruthenium) catalysts, and at lower temperature over Raney nickel with a basic compound (e.g. 25 bar and 80 C); 1,2-diaminocyclohexane (DCH) troublesome because it boils close to HMDA; reference example 0.1939 wt% DCH, 0.2540 wt% total impurities; Raney nickel keeps 2-10 wt% aluminium after leaching | read (Google Patents); patent, facts only | D-001, D-004, D-007 |
| SRC-4 | US 3 758 584 A (E. I. du Pont de Nemours), priority 1970-12-23: Hydrogenation of adiponitrile, https://patents.google.com/patent/US3758584A/en | the high-pressure route: granular iron (or cobalt) oxide activated by hydrogen and ammonia, fixed bed, about 70-260 C (preferably 90-200), hydrogen at about 250-400 atm (examples 2500-5000 psig), ammonia at least about 1.8 kg per kg of adiponitrile (preferred); continuous examples 98.1-99.0 % HMDA yield | read (Google Patents); patent, facts only | D-001 (rejected alternative), benchmark |
| SRC-5 | US 8 436 212 B2 (Rhodia Operations), priority FR 0707134 of 2007-10-11: Purification of impure hexamethylenediamines, https://patents.google.com/patent/US8436212B2/en | HMDA distilled at 10-300 mbar top pressure, 120-170 C bottom temperature, 10-50 theoretical plates (preferably 15-35), short residence time; the product taken at or near the top, heavies at the bottom | read (Google Patents); patent, facts only | D-007 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | formation enthalpies: adiponitrile liquid +85.1 kJ/mol (CRC), HMDA solid -205.0 kJ/mol (CRC), hexamethyleneimine liquid -89.3 kJ/mol (NIST WebBook), ammonia gas -45.56 kJ/mol (ATcT); Joback estimates (HMDA's heat of fusion 21.7 kJ/mol, the ideal-gas formation enthalpies of DCH, ACN and BHMT); normal boiling points HMDA 477.7 K (WebBook), adiponitrile 568.15 K and hexamethyleneimine 409.15 K (CRC), 6-aminocapronitrile 508.65 K (CAS Common Chemistry); melting points; liquid heat capacities at 353 K by the DADGOSTAR_SHAW estimation method (ADN 202.4, HMDA 262.6, DCH 249.6, HMI 221.7, ACN 235.3, BHMT 484.4 kJ/(kmol K)), water's by IAPWS-95; heats of vaporization (water at 342 K 42.07 kJ/mol, IAPWS-95; HMDA 57.0 kJ/mol at 398 K and HMI 39.6 kJ/mol at 343 K, MORGAN_KOBAYASHI estimates); HMDA's vapour pressure (LANDOLT correlation): bubble points 398.15 K at 10 kPa, 409.6 K at 15 kPa, 434.9 K at 35 kPa, 472.59 K at 101.325 kPa (a Clausius-Clapeyron slope of 48.67 kJ/mol); DCH's packaged boiling points 365.65 K (CAS 694-83-7) and 496.82 K (the cis and trans CAS numbers); the gases' Poling et al. heat-capacity polynomials | open-source packages queried 2026-12-02; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (the CRC Handbook, NIST WebBook, ATcT, Joback's method, Dadgostar-Shaw, Morgan-Kobayashi, Landolt-Boernstein, Poling et al.) were not read here | materials, reactions, scripts/balance.py |
| SRC-7 | INVISTA, Dytek DCH-99 product page, https://dytek.invista.com/products/dytek-dch-99/ (via a web search summary) | 1,2-diaminocyclohexane, about 30 % cis and 70 % trans, boils at 191 C at 760 mmHg | read as a search-result summary; manufacturer literature, one fact | materials (DCH's boiling point), D-007 |
| SRC-8 | Wikipedia, Hexamethylenediamine, https://en.wikipedia.org/wiki/Hexamethylenediamine, and Adiponitrile, https://en.wikipedia.org/wiki/Adiponitrile | HMDA: hydrogenation of molten adiponitrile diluted with ammonia over cobalt or iron, or over Raney nickel with HMDA as the solvent, without ammonia, at lower pressure; side products 1,2-diaminocyclohexane, hexamethyleneimine and the triamine; melting point 39-42 C, boiling point 204.6 C, flash point 80 C, explosive limits 0.7-6.3 %, H302, H312, H314, H335; the 2007 Seal Sands release. Adiponitrile: most made by nickel-catalysed hydrocyanation of butadiene (DuPont), the other by electrolytic coupling of acrylonitrile (Monsanto); about 1 Mt in 2005; density 0.951 g/mL, melting point 1-3 C, flash point 93 C, H301, H315, H319, H330, H335 | read; CC BY-SA, facts only | D-001, D-003, D-009 |
| SRC-9 | PubChem (PUG REST) CIDs 8128, 16402, 4610, 8119, 17079, 8924; ChEBI (EBI OLS) | formulas, InChIKeys, IUPAC names; CHEBI:760698 hexanedinitrile; boiling points 295 C (adiponitrile), 205 C (HMDA), 138 C (hexamethyleneimine) | read | registry, materials |
| SRC-10 | processes/hydrogen-1, chlor-alkali-1, polyamide-66-1 (this library) | the feeds' grades: hydrogen 99.9 mol% with nitrogen at 2850 kPa(a), 313 K (hydrogen-1 S17); caustic soda 50 wt% (chlor-alkali-1); the consumer's molten HMDA at 333 K (polyamide-66-1, T-101) | library, internal | D-003, D-010 |
| SRC-11 | Ullmann's Encyclopedia of Industrial Chemistry, Amines, Aliphatic; Polyamides; Kirk-Othmer | - | not read (licensed); known leads for the by-product spectrum, the distillation train and plant consumptions | route lead only |

## D-001 Route and boundary (2026-12-02)

Decided: the **low-pressure liquid-phase hydrogenation over Raney nickel with caustic** (SRC-1,
SRC-2, SRC-3): adiponitrile is fed into a gas-lift slurry reactor holding chromium-promoted Raney
nickel in a medium of HMDA, about 4 wt% water and a little sodium hydroxide, at 353 K and
2500 kPa(a); NC(CH2)4CN + 4 H2 -> H2N(CH2)6NH2. Hydrogen stirs the slurry and is recycled with a
purge. The clarified crude is let down, the withdrawn catalyst washed and returned, the alkali
separated as an aqueous phase, and the crude distilled under vacuum: water and ammonia, then the
lights (hexamethyleneimine, 1,2-diaminocyclohexane), then HMDA overhead from the triamine.

Why this route and not the high-pressure one:
- **Open process data.** SRC-1 gives a continuous 800 h run with every feed (adiponitrile,
  caustic, water, catalyst), the yield and the impurity levels; SRC-2 gives the catalyst's
  washing and consumption and the alkali's separation; SRC-3 the DCH level. For the high-pressure
  route SRC-4 gives conditions and yields but no by-product spectrum, and the ammonia loop's
  recovery is not described in a source read here.
- **Pressure and recycle.** 25 bar instead of 250-400 atm (SRC-4) and no ammonia solvent: the
  high-pressure route circulates at least 1.8 kg of ammonia per kg of adiponitrile, which must be
  flashed, recompressed or distilled and recycled. That is a large refrigeration and compression
  duty and a toxic inventory at 300+ bar, all of which the low-pressure route avoids.
- **Yield.** 99.2 % (SRC-1) against 98.1-99.0 % (SRC-4).
- **What it costs.** The Raney nickel is consumed (0.65 kg per t, SRC-2) and pyrophoric; the
  caustic leaves as an alkaline effluent; DCH forms and must be distilled off (SRC-3).

Rejected and recorded:
- **High-pressure fixed-bed hydrogenation over iron or cobalt with liquid ammonia** (SRC-4, SRC-8,
  SRC-3's first route). The brief named it as an option with "ammonia handling" and ammonia from
  `ammonia-1`. In the chosen route ammonia is not a feed: it is a by-product (one mole per mole
  of imine and triamine, 6 kg/h), handled in the gas loop's purge, the let-down flash and the
  dewatering column (D-006). `ammonia-1` is therefore not linked. The high-pressure route is the
  candidate for a second entry (e.g. `hexamethylenediamine-2`) once its ammonia loop is sourced.
- **Sponge cobalt without caustic at low pressure** (US 5 900 511, only seen in a search
  summary): not read.

**Boundary.** The plant gate: adiponitrile bought in, hydrogen from `hydrogen-1`, caustic soda
from `chlor-alkali-1`, demineralised water and utilities from the site; off-gas, lights, residue
and effluent to the site's treatment. **Adiponitrile is a boundary feed.** Most of it is made by
nickel-catalysed hydrocyanation of butadiene (SRC-8). `butadiene-1` exists, but hydrogen cyanide
has no library entry: `sodium-cyanide-1` makes HCN by the Andrussow process only as an internal
intermediate it neutralises, and `methyl-methacrylate-1` buys HCN in. Hydrocyanation needs a
zero-valent nickel phosphite catalyst, a Lewis-acid promoter and an isomerisation step, for
which no open source with process data was read here; including it would make the entry rest on
unsourced chemistry. The other route, the electrolytic hydrodimerisation of acrylonitrile
(`acrylonitrile-1` exists), was not read either. Adiponitrile stays an Atlas gap (D-010); an
adiponitrile entry is the next step of the chain.

Update (2026-12-03): `adiponitrile-1` (electrohydrodimerisation of acrylonitrile, US 4 789 442 A)
now makes adiponitrile, and the LCI links feed:ADNF to its product (D-010). This entry's
flowsheet keeps the adiponitrile as a pure boundary feed; the 24 ppm(wt) trimer of
adiponitrile-1's product is not modelled here. A correction to the paragraph above:
`acrylonitrile-1` exports hydrogen cyanide as a co-product (product:HCNP, 0.036 kg per kg of
acrylonitrile), so the library does hold HCN as a product, though far less than a
hydrocyanation plant would need (adiponitrile-1 D-001).

## D-002 Capacity, product and operating hours (2026-12-02)

100 kt/a of HMDA in 8000 h (12.5 t/h), ASSUMED: a normalisation basis for the inventory, not an
owner figure. The product is the HMDA column's distillate cooled to 333 K and stored molten
under nitrogen (above its 314 K melting point; `polyamide-66-1` takes it molten at 333 K):
99.985 wt% HMDA with 100 ppm(wt) DCH and 47 ppm(wt) 6-aminocapronitrile, as the ASSUMED splits
give it (D-007). No open product specification was read; polyamide grades are known to need low
DCH, which is why the lights column takes it (D-007).

## D-003 Feeds (2026-12-02)

- **Adiponitrile** (S1), taken as pure (its impurities, e.g. methylglutaronitrile from the
  hydrocyanation, are not modelled), pumped to 2700 kPa(a) at 298 K. Its flow is solved by the
  rate specification (D-004).
- **Hydrogen** (S2), `hydrogen-1`'s product: 99.9 mol% H2, 0.1 mol% N2 at 2850 kPa(a) and 313 K
  (SRC-10), let down into the 2600 kPa(a) loop, so no make-up compressor is needed. Its flow is
  solved by the hydrogen specification (D-006).
- **Caustic soda 50 wt%** (S3), `chlor-alkali-1`'s product, and **demineralised water** (S4): they
  follow the adiponitrile at SRC-1 Example 1's ratios (D-005).

## D-004 Reaction, selectivities and the rate specification (2026-12-02)

R101 is a conversion step with selectivities (`selectivity:` on the step): the adiponitrile is
converted completely (SRC-1 states the yield on adiponitrile; no unconverted nitrile is
reported), and per mole converted:

| product | mol per mol ADN | basis |
|---|---|---|
| HMDA (HYD) | 0.992 | SRC-1 Example 1, 99.2 % yield |
| 1,2-diaminocyclohexane (CYC) | 0.002 | SRC-3, 0.19 wt% DCH in the reference example (0.2 mol% of the adiponitrile) |
| bis(hexamethylene)triamine (TRI, 2 ADN each) | 0.00175 (0.35 % of the ADN) | SRC-1's 0.3 % high boilers: 0.33 wt% of the HMDA here |
| hexamethyleneimine (IMI) | 0.0015 | ASSUMED share of the remainder |
| 6-aminocapronitrile (HALF) | 0.001 | ASSUMED share of the remainder |

The five shares use up the adiponitrile exactly. Check against SRC-1's impurity sum: the imine
and the aminocapronitrile in the crude make 0.0025 mol per mol of HMDA, 370 ppm by weight when
counted as ammonia, against the source's about 400 ppm for ammonia, imine and aminocapronitrile
together. The ammonia the imine and the triamine release (0.33 mol%) mostly leaves with the
reactor gas and the flash (D-006), so the crude keeps little of it. The split between the imine
and the aminocapronitrile is not sourced.

Heats of reaction (process/reactions.yaml), liquid basis at 298.15 K: HYD -268.4 kJ/mol from the
CRC formation enthalpies of liquid adiponitrile and solid HMDA with Joback's heat of fusion
(SRC-6; -67 kJ per mol of H2), IMI -220.0 kJ/mol from data, CYC, HALF and TRI ASSUMED estimates
(together 0.8 % of the extent). Core writes R101's duty from these heats and the streams'
sensible heats on the liquid heat capacities and the gases' ideal-gas data (core ADR 0059):
Q1 = 7.74 MW to cooling water, 0.62 kWh per kg of HMDA. Operating point 353 K and 2500 kPa(a),
inside SRC-1's 60-100 C and 20-50 atm and SRC-2's preferred 70-90 C and 20-35 bar, and SRC-3's
example (80 C, 25 bar).

Three design specifications (`specs:`, core ADR 0070) close the plant: `rate` varies the
adiponitrile S1 (with the caustic S3 and the water S4 following at fixed ratios) for 100 kt/a of
HMDA in S22; `hydrogen` and `purge` are D-006's. They are solved with the recycle-gas tear S10
(core ADR 0060) by Broyden's method in two iterations.

The reactor's size: no residence time is given in the sources read. About 1 h of liquid
hold-up (17 m3) and SRC-1's 12 parts of catalyst per 100 parts of liquid (about 2 t of Raney
nickel) are ASSUMED for the equipment list.

## D-005 Caustic, water, catalyst and the caustic separation (2026-12-02)

SRC-1 Example 1 feeds per 30 kg/h of adiponitrile 0.66 kg/h of caustic solution at about 2 %
(0.0132 kg/h NaOH, 0.647 kg/h water) and 0.87 kg/h of catalyst suspension (0.690 kg/h water);
together 0.44 kg NaOH and 44.6 kg water per t of adiponitrile, which keeps the medium at the
example's about 4 wt% water (the water leaves with the crude). Here: 50 wt% caustic S3 at
0.88 kg per t of adiponitrile and demineralised water S4 at 44.1 kg per t (the specification's
followers). The caustic solution's concentration in the OCR text ("about 2 %") is uncertain; a
stronger solution would bring more NaOH at the same water, which the D-005 split would pass to
the effluent.

The catalyst is not a stream component: it stays in R-101 except for the withdrawal and
washing loop of SRC-2, and its make-up is an LCI consumable (D-010). The washing loop is
modelled as one separator X102 on the flashed crude: the alkaline aqueous phase takes 76 % of the
NaOH (SRC-2 Example 2's sodium separation), 25 % of the water and 0.2 % of the HMDA (both
ASSUMED; SRC-2's overall recovery is better than 98 %). The wash water itself is not modelled
(it circulates between the wash column and the decanter). The rest of the NaOH goes with the
crude and ends in the distillation residue.

## D-006 Hydrogen loop, purge and the ammonia (2026-12-02)

The reactor gas (V101, the gas-liquid separation at the reactor top) takes 99.8 % of the
hydrogen, 99.5 % of the nitrogen and 30 % of the ammonia, ASSUMED; the liquid keeps the rest
dissolved. The amine and water vapour of the gas are condensed in the loop and returned (not
modelled). The circulator K-101 returns the gas from 2450 to 2600 kPa(a) (16 kW).

- **Hydrogen circulation** (spec `hydrogen`): 6 mol of hydrogen per mol of adiponitrile at the
  reactor's gas inlet, 1.5 times the stoichiometric 4, ASSUMED. The fresh hydrogen follows: 909
  kg/h, 0.0727 kg per kg of HMDA, against the stoichiometric 0.0694. In a gas-lift reactor the
  gas circulation is set by the agitation; the ratio sets K-101's flow and power, not the
  consumption.
- **Purge** (spec `purge`): SRC-1 vents part of the recycle gas to keep its hydrogen content
  above a set value; here 95 mol% (ASSUMED), which takes 3.42 % of the reactor gas. The nitrogen
  of the hydrogen (12.5 kg/h) leaves with it; 15.1 kg/h of hydrogen go with it (1.7 % of the
  fresh hydrogen).
- **Ammonia handling.** The side reactions IMI and TRI release 0.355 kmol/h (6.0 kg/h) of
  ammonia. The let-down flash V-102 (2500 to 150 kPa(a), ASSUMED to release all dissolved
  hydrogen and nitrogen and 70 % of the dissolved ammonia) and the purge send 4.3 kg/h of it
  with the off-gas (S13: 49 wt% hydrogen, 38 wt% nitrogen, 13 wt% ammonia) to the site's thermal
  oxidiser; the rest (1.8 kg/h) goes over the dewatering column into the aqueous effluent. The
  off-gas is too small for an ammonia recovery: at 4.3 kg/h a water scrubber would make about
  30 kg/h of 15 % ammonia water, so the oxidiser is chosen; its NOx is an open question of the
  next stage (D-010).

## D-007 Distillation (2026-12-02)

Three vacuum columns, modelled as component splits (`recovery:`, core ADR 0070) with ASSUMED
shares; pressures and temperatures are ASSUMED inside SRC-5's ranges, the bubble points from
SRC-6:

| column | top / bottom | split (share of each component's inlet) | checked against |
|---|---|---|---|
| C-201 dewatering | 30 / 35 kPa(a); bottoms 435 K | water 99.95 %, ammonia 100 %, imine 50 %, HMDA 0.05 % overhead | water boils at 342 K at 30 kPa(a), HMDA at 435 K at 35 kPa(a) |
| C-202 lights | 10 / 15 kPa(a); bottoms 410 K | imine and water 100 %, DCH 95 %, HMDA 0.4 % overhead | product DCH 100 ppm |
| C-203 HMDA | 10 / 20 kPa(a); bottoms 443 K | HMDA 99.8 %, DCH 100 %, aminocapronitrile 4.8 % overhead | SRC-5: 10-300 mbar top, 120-170 C bottom |

- **DCH.** DCH boils at 464 K (SRC-7), HMDA at 477.7 K (SRC-6). From the two normal boiling
  points by Clausius-Clapeyron, with the heat of vaporization that HMDA's packaged LANDOLT
  vapour pressure implies (its slope between 10 kPa at 398.15 K and 101.325 kPa at 472.59 K,
  48.67 kJ/mol, SRC-6), the relative volatility is 1.43, ASSUMED. No open source gives a measured
  value (SRC-3 only says DCH boils close to HMDA). The packaged DCH vapour pressures cannot
  decide it: thermo 0.6.1 gives CAS 694-83-7 a boiling point of 365.65 K (a reduced-pressure
  value taken as the normal one), on which DCH is about 5 times as volatile as HMDA at 398 K, and
  the cis and trans CAS numbers 496.8 K (Joback), on which it is about 0.4 times; neither is
  used. This is the entry's largest uncertainty and an open input: at 1.43, Fenske's minimum is
  about 24 stages for the split above and Underwood's minimum reflux about 330 on the 82 kg/h
  distillate, so C-202's reboiler takes 5.1 MW, more than half of the plant's steam. The plant's
  MP steam per kg of HMDA against the relative volatility (same split, 1.2 times the minimum
  reflux, scripts/balance.py with the volatility fixed):

  | DCH/HMDA relative volatility | C-202 reflux | plant MP steam, kWh/kg |
  |---|---|---|
  | 1.43 (this design) | 391 | 0.75 |
  | 1.30 | 561 | 0.94 |
  | 1.20 | 842 | 1.24 |

  Taking more HMDA overhead (a larger lights cut, sold or burnt) trades steam for yield; SRC-3's
  DCH suppression by a CO2-modified catalyst would reduce both. Until 2026-12-02 (PR #580's
  review) the volatilities used 57 kJ/mol (the MORGAN_KOBAYASHI latent heat at 398 K), which is
  not consistent with the packaged HMDA curve and gave 1.52 and 0.65 kWh/kg. The imine boils
  70 K below HMDA and is split between C-201's water (an azeotrope with water is likely but not
  sourced; ASSUMED half) and C-202's lights.
- **The heavies.** Aminocapronitrile (509 K) and the triamine stay at the bottom of C-203 with
  the NaOH left (24 %) and 0.2 % of the HMDA, ASSUMED recovered by a residue evaporator in the
  sump; the relative volatility HMDA/aminocapronitrile is 2.11 on the same basis, so C-203 runs
  at a reflux of 0.98 (1.2 times Underwood's minimum).
- **Losses.** HMDA leaves with the alkaline phase (25 kg/h), C-201's water (6 kg/h), the lights
  cut (50 kg/h) and the residue (25 kg/h): 0.85 % of the HMDA formed. With the reactor's 99.2 %,
  98.4 % of the adiponitrile ends as product HMDA: 0.946 kg of adiponitrile per kg (the
  stoichiometric floor is 0.931).
- **Cuts.** The lights cut (6.6 g/kg) and the residue (6.3 g/kg) go to incineration (ASSUMED);
  selling the imine, the DCH and the triamine as co-products is an option for the next stage,
  not taken here because no market data were read.

## D-008 Heat and power: every energy flow (2026-12-02)

R-101's duty is written by `cheme process propagate` (D-004). Every other duty and power comes
from `scripts/balance.py` (balance-output contract, library ADR 0027), on liquid heat capacities
from 298.15 K (SRC-6, ASSUMED estimates for the organics), ideal-gas enthalpies for the gases and
the heats of vaporization of SRC-6 at the column tops:

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 7736.3 | propagate: R101's heats of reaction and the feeds' warming to 353 K, to cooling water |
| Q2, Q3 | 1035.5, 393.5 | C-201 reboiler (MP steam) and condenser: reflux 0.5 on the water distillate (ASSUMED), the feed heated from 353 to 435 K |
| Q4, Q5 | 5118.7, 5320.8 | C-202: reflux 1.2 times Underwood's minimum (DCH/HMDA at 1.43) |
| Q6, Q7 | 3275.2, 3366.6 | C-203: reflux 1.2 times the minimum (HMDA/aminocapronitrile at 2.11), the distillate condensed at its bubble point |
| Q8 | 510.1 | E-201: product from 398 to 333 K |
| P1 | 16.4 | K-101: isentropic, efficiency 0.70, drive 0.95 (ASSUMED) |
| P2 | 135.8 | adiponitrile pump (16 kW: 2600 kPa, efficiency 0.6) and 120 kW for the three vacuum systems and the column pumps (ASSUMED) |

The script also gives the temperatures the flowsheet does not state as a design choice: the
circulator's discharge S10 (361.8 K), the reactor's gas feed S5 (329.4 K, adiabatic mixing) and
the effluent S24 (332.0 K); the flowsheet takes them from it. C-202's and C-203's condensers and
the product cooler run on tempered water above the amines' melting points (HMDA 314 K, DCH 327 K),
cooled by cooling water; the LCI counts their heat as cooling water. MP steam at 1300 kPa(a)
(465 K) heats all three reboilers; the reaction heat at 353 K is too cold to raise useful steam
and goes to cooling water (a heat integration with C-201's feed is a next-stage option). Per kg
of HMDA: 0.75 kWh of MP steam (2.72 MJ), 1.39 kWh to cooling water, 0.012 kWh of electricity.
The condensers take HMDA's latent heat at the columns' 398 K top (57.0 kJ/mol, SRC-6); the
relative volatilities take the packaged vapour-pressure curve's mean slope near the normal
boiling points (48.67 kJ/mol; the same estimate gives 50.3 kJ/mol at 470 K).

## D-009 Hazards (2026-12-02)

- **Hydrogen at 25 bar** in the reactor, the gas loop and the circulator; the off-gas carries
  hydrogen and ammonia to the oxidiser. Next stage: area classification, the loop's relief and
  depressurisation to the flare.
- **Thermal.** The hydrogenation releases 268 kJ/mol. With the cooling lost and the feeds
  running, the reaction heat (7.7 MW) would warm R-101's roughly 14 t of slurry at about 15 K
  per minute (2.26 kJ/(kg K) for HMDA, SRC-6); the hydrogen supply limits the rate, so the trips
  are on the hydrogen and adiponitrile feeds at high temperature. A slowing catalyst lets
  adiponitrile accumulate (SRC-1's comparative examples show the medium's sensitivity), which a
  later hydrogen surge could convert at once: the hydrogen uptake against the adiponitrile feed
  is the measure to watch. Core's screening (`reactor-hazards`) needs one inlet stream; R101 has
  four (L-3), so none is run.
- **Raney nickel** is pyrophoric when dry: kept wet under water or HMDA in the withdrawal,
  washing and the spent-catalyst drums.
- **The chemicals.** Adiponitrile is acutely toxic (H301, H330) and flammable above its 93 C
  flash point; HMDA is corrosive (H314), flash point 80 C, explosive limits 0.7-6.3 % (SRC-8; a
  2007 release at a UK plant injured 37 people); the caustic and the alkaline effluent are
  corrosive; ammonia in the off-gas is toxic.

## D-010 Preliminary gate-to-gate LCI (2026-12-02)

`lca/lca.yaml` takes every exchange of the design case per kg of HMDA (`cheme assess lca
--write`). In the Atlas LCI (`scripts/build_lci.py`), lca/mappings.yaml links the hydrogen to
`hydrogen-1`, the caustic soda to `chlor-alkali-1`, the MP steam as heat (kWh) and the water to
deionised water; the shared lci/mappings.yaml links electricity (medium voltage), cooling water
(its screening proxy per kWh rejected) and the effluent (the wastewater treatment proxy per kg).
The Atlas gaps:
- ~~the adiponitrile~~: linked since 2026-12-03 to `adiponitrile-1` (product:ADNP,
  electrohydrodimerisation of acrylonitrile), kg for kg, 0.946 kg/kg; it carries most of the
  footprint of HMDA and is itself preliminary (its off-gas, cuts and electrolyte salts are
  gaps there);
- **the off-gas's** thermal oxidation (no mapping for a hydrogen and ammonia vent gas), with the
  NOx from its ammonia;
- **the incineration** of the lights cut and of the residue (no mapping for hazardous organic
  liquid waste);
- **the Raney nickel** make-up: 0.65 kg per t of HMDA (SRC-2 Example 1, 65 t/a), declared as a
  consumable with its nickel (90 % ASSUMED) and its disposal to nickel recovery; no background
  for a Raney catalyst.

The core study (`cheme assess lca`, lca/gaps.csv) links no background at all, so there every
feed, utility and waste is listed as missing with the activity it should connect to. There is
no direct emission: the off-gas, the cuts and the effluent go to treatment. One product, no
allocation (the lights cut and the residue are wastes here, D-007). Not inventoried: the
nitrogen for tank blanketing and catalyst handling (no flowsheet stream; its amount is not
estimated at concept) and the fugitive and breathing losses (emission exclusions).

The consumer `polyamide-66-1` links its diamine (feed:HMDAF) to this entry's product HMDAP in
the same change (its lca/mappings.yaml), so its diamine is no longer an Atlas gap.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| feeds S1 to S4, every other flow and composition | propagate: specs, R101's selectivities, separators, tear S10 | the selectivities, the splits, the targets |
| Q1 | propagate: R101's conversion duty | the heats of reaction, the streams' temperatures |
| Q2 to Q8, P1, P2, the temperatures of S5, S10 and S24 | scripts/balance.py | any stream (rerun the script after propagate, then propagate again for Q1) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with three design specifications, two on feeds (one with followers) and one on a
  splitter's fraction (ADR 0070)
- `selectivity:` on a conversion step with five reactions on one key
- `recovery:` component separators on six steps (ADR 0070)
- `tears:` on the recycle gas, converged with the specifications (ADR 0060)
- the conversion step's duty from heats of reaction on the liquid basis, with
  `liquid_heat_capacity` for the liquids and ideal-gas data for the gases (ADR 0059)

## Core limits hit (each a candidate core issue)

- **L-1** No column model for a continuous distillation: C-201, C-202 and C-203 are component
  splits, their duties hand-estimated in the script from Underwood's minimum reflux and ASSUMED
  reflux factors (as vinyl-acetate-1's L-1).
- **L-2** No property package covers the amines, adiponitrile and caustic water: the liquid and
  phase-change duties stay outside core, on estimated heat capacities and heats of vaporization;
  the DCH/HMDA relative volatility rests on boiling points (D-007).
- **L-3** No thermal screening for a continuous reactor with several inlets: `reactor-hazards`
  screens a conversion step only with one inlet stream ("no full screening without one inlet
  stream"); R101 has four (adiponitrile, caustic, water, gas). A mixer ahead of it would allow
  the screening, but the adiabatic rise of the undiluted feed converting completely says nothing
  about a back-mixed slurry whose hold-up is mostly HMDA and whose rate the hydrogen supply
  limits; D-009 reasons the hazard instead (related to methylchlorosilanes-1's L-6). Opened as
  ChemE-as-Code/core#398.
- **L-4** Temperatures of mixers and compressors are not derived by propagate: the script solves
  K-101's discharge, the gas mixer M101 and the effluent mixer M201, and the flowsheet takes them
  from it; a change of these needs a second propagate for Q1 (as vinyl-acetate-1's L-4).
- **L-5** A catalyst that is inventoried in the reactor and drawn off for washing has no stream
  model: the Raney nickel is not a component, its make-up an LCI consumable only (D-005).

L-1, L-2 and L-4 are limits earlier entries recorded (column model, property packages, mixer
temperatures); no new core issue is opened for them. L-3 is new in its form (a multi-inlet
conversion step) and is core#398. L-5 is specific to a slurry catalyst and stays here.

## Open inputs

- The DCH/HMDA relative volatility from measured vapour pressures (D-007), and an open DCH
  specification of polyamide-grade HMDA.
- The split of the remaining by-products between the imine and the aminocapronitrile, and the
  imine-water azeotrope (D-004, D-007).
- The reactor's residence time and the catalyst inventory (D-004).
- A background for Raney nickel (D-010). (A library entry for adiponitrile: done, adiponitrile-1;
  the butadiene hydrocyanation route remains without an entry.)
- The high-pressure iron/cobalt route with its ammonia loop, as a second entry (D-001).
