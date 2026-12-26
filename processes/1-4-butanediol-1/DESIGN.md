# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
1,4-Butanediol (BDO) by the Reppe route, issue ChemE-as-Code/process-library#579, a continuous
Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by core,
duties, equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout,
HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` (ef715ff0) with the core pin v1.13.0 (b97a833).
Core 1.13 solves loops with design specifications and component separators (core ADR 0070)
together with tear streams (ADR 0060). This entry uses both, so the whole material balance is
calculated by `cheme process propagate` from the feeds' compositions, the reactions and the
specified splits. Templates: `vinyl-acetate-1` (structure, recycle loops with purges) and
`2-ethylhexanol-1` (a liquid hydrogenation with a hydrogen cycle, duties on the states of the
steps). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text, Wikipedia, MDPI, the data packaged in `chemicals` and
`thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 117 248 A, J. L. Prater, R. L. Hedworth (GAF Corp.), priority 1977-04-29, granted 1978-09-26: Continuous, low pressure ethynylation process for the production of butynediol, https://patents.google.com/patent/US4117248A/en | description, claims and Examples 1-3: three back-mixed, continuous stirred stages of about equal size; a complex cuprous acetylide catalyst made from a precursor with 5-35 wt% Cu and up to 3 wt% Bi (preferably 2-3) on magnesium silicate powder, 1-1000 um (preferably 1-200), slurried at 3-30 wt% (preferably 5-15) of the reactor contents; 80-110 C (preferably 85-105), acetylene partial pressure below 2 atm (preferably 0.4-1.5); fresh formaldehyde 20-50 wt% (preferably 30-40); effluent butynediol 20-60 wt% (preferably 35-50), propargyl alcohol 0.3-3 wt%, residual formaldehyde 0.1-10 wt%; Example 1: 105 C, 13 psig total, 9.7 psi acetylene, 31.6 wt% fresh formaldehyde, effluent 30.6 wt% butynediol, 0.7 wt% propargyl alcohol, 1.31 wt% formaldehyde; a rotating-plate filter-concentrator returns the catalyst as slurry; about 2 % of the catalyst replaced per day; acetylene starvation can reduce the acetylide to metallic copper, described as potentially dangerous and explosive; the filter must handle acetylene-saturated mixtures safely; vent condensers | read (Google Patents); patent, facts only | D-001, D-004, D-009, D-010 |
| SRC-2 | US 6 262 317 B1, R. Becker, F. J. Broecker, G. Kaibel, R. Pinkos, J. Wulff-Doering (BASF), priority DE 196 41 707, 1996-10-10, granted 2001-07-17: Process for preparing 1,4-butanediol by catalytic hydrogenation of 1,4-butynediol, https://patents.google.com/patent/US6262317B1/en | background: butynediol hydrogenated industrially as a 30-60 wt% aqueous solution; prior fixed-bed processes need more than 200 bar (250-259 bar, space-time yields about 0.3 kg/(l h)); suspended Raney nickel at 15-21 bar has low space-time yields; butenediol, 4-hydroxybutyraldehyde and its acetal with the product are hard to separate. Claims: liquid continuous, hydrogen dispersed, 20-300 C (preferably 120-180), 1-200 bar (preferably 5-100), kLa 0.1-1 1/s, hydrogen to butynediol at least 3:1 (preferably 4:1 to 100:1), liquid circulation 100:1 to 500:1 (preferably 200:1), circulation pump pressure rise about 2-5 bar. Example 1: Raney Ni/Mo (2 wt% Mo), 54 wt% technical butynediol, 35 bar, 140-149 C: 94.2 % butanediol, 1.3 % n-butanol, 3.3 % n-propanol. Example 5: packed tube with suspended Raney Ni/Mo, upflow with liquid circulation, 30 bar, 145-151 C, kLa 0.25 1/s: 93.3 % butanediol, 0.3 % 2-methylbutanediol, 1.5 % n-butanol, 4.2 % n-propanol, space-time yield about 0.25 kg/(l h); Examples 4 and 7: 0.7-2.7 % acetal; the propanol corresponds to the propargyl alcohol of the feed; a filter in the separator retains the catalyst; a substream of the gas is discarded against inerts | read (Google Patents, about 80 % of the text); patent, facts only | D-005, D-007, D-010 |
| SRC-3 | US 3 950 441 A, S. Rudoff, W. DeThomas (GAF Corp.), priority 1970-09-16: Process and catalyst for preparing 1,4-butanediol, https://patents.google.com/patent/US3950441A/en | two-stage hydrogenation of 35-40 % butynediol at pH 6-8: Raney nickel at 50-60 C and 200-300 psig, then Ni (12-20 %), Cu (1-10 %), Mn on alumina at 120-175 C and 1000-3000 psig; complete conversion at 150 C and 1000 or 2500 psig | read (Google Patents); patent, facts only | D-001 (rejected high-pressure variant), D-005 |
| SRC-4 | Wikipedia, 1,4-Butanediol, https://en.wikipedia.org/wiki/1,4-Butanediol | routes: acetylene with two formaldehyde to butynediol then hydrogenation; butane via maleic anhydride; the Davy process (maleic anhydride to its methyl ester, then hydrogenation); butadiene, allyl acetate, succinic acid; a commercial biological route via 4-hydroxybutyrate; about one million tonnes per year, BASF the largest producer; almost half of the production dehydrated to THF; melting point 20.1 C, boiling point 235 C, flash point 121 C, autoignition 350 C; H302, H336 | read 2026-12-02 (first 100 000 characters); CC BY-SA, facts only | D-001, D-002, D-009, coverage |
| SRC-5 | Wikipedia, Acetylene, https://en.wikipedia.org/wiki/Acetylene | acetylene can decompose explosively (to carbon and hydrogen) when its absolute pressure exceeds about 200 kPa, and can explode from 15 psig; copper catalyses its decomposition, so it is not transported in copper pipes; copper(I) and silver acetylides form easily from aqueous solutions; explosive limits in air 2.5-100 %, autoignition 300 C; Reppe ethynylation of formaldehyde gives butynediol with propargyl alcohol as the by-product, copper acetylide the catalyst | read 2026-12-02 (first 100 000 characters); CC BY-SA, facts only | D-004, D-009 |
| SRC-6 | processes/acetylene-1, formaldehyde-1, hydrogen-1, thf-1 (this library); acetylene-1's S-4 (BASF US 10 059 640 B2: a 1.4 bar acetylene partial pressure (absolute, the patent's convention) not to be exceeded without further safety precautions) | the feeds' grades and pressures (acetylene 99.55 mol% with CO2 and water at 120 kPa(a); formalin 50.0 wt% with 0.28 wt% methanol at 300 kPa(a), its heat of solution of formaldehyde, 62 kJ/mol, ASSUMED there; hydrogen 99.9 mol% with nitrogen at 2850 kPa(a)); thf-1's butanediol feed | library, internal | D-003, D-008, D-009, D-010 |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | formation enthalpies, kJ/mol: ideal gas acetylene 228.32, water -241.822, methanol -200.7, formaldehyde -109.16 (ATcT), 1,4-butanediol -428.7, 1-propanol -255.1, 1-butanol -274.9 (CRC), butynediol -155.0 and propargyl alcohol 42.2 (Yaws), the acetal -564.42 (Joback); liquid water -285.825, methanol -238.4 (ATcT), 1,4-butanediol -505.3, 1-propanol -302.6, 1-butanol -327.3 (CRC); heats of vaporization at 298.15 K by Morgan-Kobayashi (butynediol 100.33, propargyl alcohol 49.77, acetal 92.50); ideal-gas heat capacities (HEOS fits, TRCIG, Joback); liquid heat capacities (HEOS, Zabransky, CRC standard-state for 1,4-butanediol 200.1 J/(mol K), Dadgostar-Shaw estimates for the rest); vapour pressures (IAPWS for water, Landolt for butanediol and butynediol, Wagner-McGarry for the alcohols, Ambrose-Walton for the acetal); normal boiling points (CRC) | open-source packages queried 2026-12-02; single values, facts only, with their source and method; not open data (library ADR 0037); the underlying works (ATcT, the CRC Handbook, Yaws's handbook, the TRC tables, Zabransky et al.) were not read here, the printed (licensed) handbooks not at all | materials, reactions, scripts/balance.py, the bubble points of D-006 and D-007 |
| SRC-8 | Zhang, K.; Zhao, W.; Xu, L.; Li, Y. (2026) Advances in Bio-Based Production of 1,4-Butanediol. Processes 14(2), 221, doi:10.3390/pr14020221 (CC BY 4.0) | review of microbial routes: titres up to about 35 g/l (E. coli on glucose, 5 l fed batch, 0.35 g/g) and 5-17 g/l on glycerol, xylose, arabinose or galacturonate; current production relies on petroleum feedstocks | read 2026-12-02; CC BY 4.0, facts only | D-001 (rejected alternative) |
| SRC-9 | US 7 271 295 B1 (Lyondell), Hydroformylation process, https://patents.google.com/patent/US7271295 | allyl alcohol hydroformylated with CO/H2 over a rhodium catalyst to 4-hydroxybutyraldehyde, with the branched 3-hydroxy-2-methylpropionaldehyde as by-product; hydrogenated to butanediol (and 2-methyl-1,3-propanediol) | search abstract only (2026-12-02), not read | D-001 (rejected alternative) |
| SRC-10 | Ullmann's Encyclopedia of Industrial Chemistry (Butanediols, Butenediol and Butynediol; Acetylene); EIGA IGC Doc 123 (code of practice, acetylene); the Davy (maleic ester) and Mitsubishi (butadiene acetoxylation) licensor literature | - | not read (licensed, or not found openly); known leads for the route's full flowsheet, the acetylene pressure classes and the other routes | route leads only |

Searched and not found openly (2026-12-02): a plant's consumption of acetylene, formaldehyde or
hydrogen per tonne of butanediol; kinetics of the ethynylation or the hydrogenation; the
catalysts' lives and losses.

## D-001 Route and boundary (2026-12-02)

Decided: the Reppe route, as the BDO-from-acetylene chain the library can close: acetylene and
formaldehyde from the library's producers (acetylene-1, formaldehyde-1), ethynylation in the
low-pressure slurry process of SRC-1 to 2-butyne-1,4-diol, its hydrogenation over suspended
Raney nickel/molybdenum at 30 bar (SRC-2) with hydrogen from hydrogen-1, then evaporation and
vacuum distillation. The acetylene-formaldehyde route is the classical one and its largest
producer's (SRC-4: BASF), and two open patents describe the reactors with examples. The
boundary is the plant gate: acetylene, formalin and hydrogen in from the library's producers;
utilities from the site; the purges to the flare and the fuel gas, the effluent to biological
treatment and the residue to incineration.

Rejected:
- **Maleic anhydride via the Davy process** (maleic anhydride esterified to dimethyl maleate,
  vapour-phase hydrogenolysis to BDO with gamma-butyrolactone and THF as co-products, SRC-4).
  maleic-anhydride-1 exists, so the chain could be built. But the route has three co-products
  in a variable ratio, which needs an allocation the inventory cannot source. It also needs a
  methanol loop, and its process data are licensor information (SRC-10) with no open example
  read. It is the main alternative and the next BDO entry to add (Open inputs).
- **Propylene oxide via allyl alcohol** (isomerisation to allyl alcohol, rhodium
  hydroformylation to 4-hydroxybutyraldehyde, hydrogenation; SRC-9). propylene-oxide-1 exists,
  but the route also needs a 1:1 synthesis gas (no library producer, as 2-ethylhexanol-1
  records), rhodium with a costly ligand, and gives 2-methyl-1,3-propanediol as a co-product.
  Only search abstracts were read.
- **Butadiene acetoxylation** (butadiene, acetic acid and oxygen over Pd-Te to
  1,4-diacetoxy-2-butene, hydrogenation to 1,4-diacetoxybutane and hydrolysis; SRC-10). Few
  plants, an acetic acid recycle with oxygen in the feed, and no open process data read.
- **Bio-BDO by fermentation** of sugars (engineered E. coli via 4-hydroxybutyrate, SRC-4,
  SRC-8). The open titres, at most about 35 g/l, would make the work-up a different plant
  (cell separation, evaporation of a 3-4 % broth). The commercial strain's data are not
  public, and a biogenic feed changes the entry's basis. It is a candidate for its own entry.
- **The high-pressure two-stage hydrogenation** (Raney nickel, then a Ni-Cu fixed bed at 1000
  to 3000 psig, SRC-3; or fixed beds above 200 bar, SRC-2's background). SRC-2's suspended
  catalyst reaches complete conversion at 30 bar, so the hydrogen needs no compression beyond
  hydrogen-1's 2850 kPa(a) delivery and a cycle-gas booster.
- **The original high-pressure Reppe ethynylation** (acetylene at several bar in fixed beds):
  SRC-1's low-pressure slurry keeps the acetylene's partial pressure below 2 atm (D-009).

## D-002 Capacity, product and operating hours (2026-12-02)

100 kt/a of 1,4-butanediol in 8000 h (12.5 t/h), ASSUMED: a normalisation basis for the
inventory of the order of a single train, not an owner figure (world production is about
1 Mt/a, SRC-4). The product is C-302's distillate cooled to 313 K, above its 293 K melting point:
99.95 wt% butanediol with 0.05 wt% heavies and 50 ppm(wt) water, as the ASSUMED splits give
it (D-007). No customer specification was read; a commercial grade is usually stated at 99.5
wt% or more (not sourced).

## D-003 Feeds (2026-12-02)

The feeds are the library producers' products (SRC-6). Acetylene at 99.55 mol% with 0.25 mol%
CO2 and 0.2 mol% water at 120 kPa(a) and 313 K (acetylene-1's S18). Formalin with 50.0 wt%
formaldehyde and 0.28 wt% methanol at 300 kPa(a) and 333 K (formaldehyde-1's S14). Hydrogen at
99.9 mol% with 0.1 mol% nitrogen at 2850 kPa(a) and 313 K (hydrogen-1's S17). Their flows are
not given: core's design specifications solve them (D-004, D-005). The 50 wt% formalin goes to
the ethynylation undiluted: with the stripped recycle the reactor feed holds 44.8 wt%
formaldehyde, inside SRC-1's practical 20-50 wt%, and the degassed effluent 51 wt% butynediol
(SRC-1: practical 20-60 wt%, preferred 35-50 wt%; slightly above the preferred range).

## D-004 Ethynylation (2026-12-02)

R-101 is SRC-1's reactor: three back-mixed stirred stages in series with the cuprous acetylide
catalyst slurried in the liquor, at 368 K and 140 kPa(a), ASSUMED inside SRC-1's preferred
85-105 C. Example 1 ran at 105 C and 13 psig (191 kPa(a)); the lower pressure here holds the
compressed acetylene at the 1.4 bar partial-pressure limit at the design point (D-009), and the lower temperature lowers
the liquor's water vapour pressure so that the acetylene's partial pressure stays at Example 1's
(below). It is a conversion reactor (process/reactions.yaml): 92.0 % of the formaldehyde entering goes to
butynediol (EB) and 1.6 % to propargyl alcohol (EP). These are the shares of the third stage's
effluent of SRC-1 Example 1 (30.6 wt% butynediol, 0.7 wt% propargyl alcohol, 1.31 wt%
formaldehyde). Half the propargyl alcohol entering adds a second formaldehyde to butynediol
(EPB, ASSUMED: no rate read). With the recycle, 95.0 % of the formaldehyde entering R-101 reacts
per pass. Formic acid from the Cannizzaro reaction, the pH buffer it needs and the catalyst's
own losses are not modelled (L-4).

The acetylene is fed in excess: a design specification sets the fresh acetylene for 0.75 mol of
acetylene in R-101's gas feed per mol of formaldehyde in its liquid feed (`specs: acetylene`,
1.5 times the stoichiometric 0.5, ASSUMED; SRC-1 runs with excess acetylene but states no
ratio). 63 % of the acetylene fed reacts per pass. The rest leaves with the off-gas, which the
reactor saturates with water: at 368 K about 80 kmol/h of water vapour (Raoult's law on the
liquor's 76 mol% water, water's vapour pressure 84.6 kPa, SRC-7). The acetylene's partial
pressure is then about 66 kPa (0.65 atm): Example 1's 9.7 psi, inside SRC-1's preferred
0.4-1.5 atm (D-009).

The off-gas condenser E-101 (with V-101) cools the gas to 313 K and returns the water; the gas
leaves with 5.5 mol% water (V101's split, ASSUMED near saturation at 135 kPa(a)). 3 % of the
cycle gas is purged to the flare (X101, ASSUMED), which holds the CO2 of the acetylene at
12 mol% in the cycle gas and loses 1.7 % of the fresh acetylene. The liquid-ring compressor K-101
takes the fresh acetylene and the cycle gas from 115 to 150 kPa(a): water-sealed, near
isothermal (D-009). The dissolved acetylene and CO2 leave with the gas in the
model (L-5); in the plant they are degassed ahead of C-101 and returned.

C-101 strips the unreacted formaldehyde (80 %), the propargyl alcohol (95 %), the methanol (90 %)
and 15 % of the water from the crude, and the overhead goes back to R-101 (ASSUMED splits). Its
bottoms, 58 wt% butynediol, go to the hydrogenation; their bubble point at 130 kPa(a) is 387.8
K (Raoult's law, SRC-7). In the plant the formaldehyde is mostly methylene glycol, much less
volatile than the monomer: stripping it is harder than the split states (L-2). C-101's top is
taken at 370 K. The methanol of the formalin builds up to 2.4 wt% in R-101's feed and leaves
with the butynediol.

## D-005 Hydrogenation (2026-12-02)

R-201 follows SRC-2's Example 5: a packed tube with Raney nickel/molybdenum suspended in the
liquid, run upflow with the liquid circulated through a separator, here through a cooler that
raises LP steam. It runs at 3000 kPa(a) and 418-424 K (30 bar, 145-151 C). The butynediol is
converted completely: 97.6 % to 1,4-butanediol (HA), 1.9 % to n-butanol (HB: the example's
1.5 wt% in the anhydrous product, as moles 1.5/74.12 against 93.3/90.12) and 0.5 % to the heavies (HC, the acetal with water, ASSUMED inside the 0.7-2.7 % of
Examples 4 and 7 at lower temperatures). The residual propargyl alcohol goes to n-propanol (HD;
SRC-2: the feed's propynol appears as propanol). The residual formaldehyde goes to methanol in
the model (HE), standing for the 2-methyl-1,4-butanediol it forms in the plant (L-4).
Butenediol and 4-hydroxybutyraldehyde, the intermediates, are not left: the conversion is
complete.

A design specification sets the fresh hydrogen for 4 mol of hydrogen per mol of butynediol at
R-201's inlet (`specs: hydrogen`, the lower end of SRC-2's preferred 4:1 to 100:1). The cycle gas
is separated, cooled to 313 K and recompressed by K-201 from 2850 to 3100 kPa(a). 2 % of it is
purged to the fuel gas (X201, ASSUMED). That holds the nitrogen of the hydrogen at 2.5 mol% and
loses 1.9 % of the fresh hydrogen. The dissolved hydrogen is not modelled (L-5). The liquid is
circulated at 200 times the feed (SRC-2's preferred ratio) by a pump with a 3 bar rise. The
catalyst is held back by a filter in the separator (SRC-2) and does not leave as a stream.
Scaled at Example 5's space-time yield of about 0.25 kg/(l h), R-201 holds about 50 m3
(ASSUMED scale-up, equipment list).

## D-006 Evaporation (2026-12-02)

The crude (58 wt% butanediol, 40 wt% water) flashes from R-201's 421 K into the vacuum
evaporator EV-301 at 50 kPa(a). EV-301 is heated with R-201's LP steam and evaporates 85 % of the
water with 98 % of the methanol, 90 % of the propanol and 80 % of the butanol (ASSUMED split). A
short rectifying section holds the butanediol in the vapour to 0.1 % (ASSUMED). The concentrate
leaves at its bubble point, 383.6 K (Raoult's law, SRC-7), 23 K below the steam's 406.7 K. Its
vapour condenses near 354 K and is cooled to 323 K. The condensate goes to the effluent.

## D-007 Distillation (2026-12-02)

C-301 (top 20 kPa(a)) takes the rest of the water and the light alcohols overhead to the
effluent, with 0.1 % of the butanediol (ASSUMED). The bottoms (99.5 wt% butanediol, 0.45 wt%
heavies) boil at 460.6 K at 25 kPa(a). C-302 (top 5 kPa(a)) distils 99 % of the butanediol
overhead with 10 % of the heavies; the residue (71 wt% butanediol, 29 wt% heavies) goes to
incineration (ASSUMED splits). SRC-2 names the acetal as hard to separate. The relative
volatility of butanediol to the acetal at 433 K is about 3.4 (thermo's vapour pressures, the
acetal's an Ambrose-Walton estimate). Underwood's minimum reflux for this split is then about
0.4; the reflux is taken as 1 (ASSUMED). The distillate condenses at 421.3 K and the residue
boils at 435.9 K at 8 kPa(a) (Raoult's law).

The effluent, the condensates of EV-301 and C-301 (0.732 kg/kg), carries 1.6 wt% methanol,
2.2 wt% n-butanol, 0.3 wt% n-propanol and 0.3 wt% butanediol to biological treatment.
Recovering the butanol (16 g per kg of product) and the methanol is a next-stage option. Losses
of butanediol: 0.2 % with the effluent, 1.0 % with the residue.

## D-008 Heat and power: every energy flow (2026-12-02)

No property package of core covers these aqueous liquids (L-2). `scripts/balance.py` gives
every duty and power (balance-output contract, library ADR 0027) on one basis: the formation
enthalpies at 298.15 K, a liquid at Hf(liquid) + cp (T - 298.15), a vapour at Hf(ideal gas) + the
integral of its ideal-gas heat capacity (SRC-7). The heats of reaction are therefore inside
R-101's and R-201's balances; process/reactions.yaml states them on the same data. Dissolved
formaldehyde takes the gas value less its heat of solution, 62 kJ/mol, ASSUMED as
formaldehyde-1 does. Butynediol, propargyl alcohol and the acetal have only estimated gas
formation enthalpies packaged (Yaws, Joback) and estimated heats of vaporization
(Morgan-Kobayashi); their liquid values are ASSUMED. The heat of hydrogenation this gives,
-250.0 kJ/mol for butynediol to butanediol (liquids), sets R-201's duty. The script closes the
plant's energy balance (feeds, steam and power against products, cooling water and the drives'
losses) within 0.2 kW.

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 4314.4 | R-101's coils: the heats of EB, EP, EPB, the feeds to 368 K, the agitation, less the off-gas's water |
| Q2 | 1015.9 | E-101: the off-gas to 313 K, its water condensed; K-101's seal-water cooler |
| Q3 | 2459.4 | C-101's reboiler, LP steam 300 kPa(a) raised in R-201 |
| Q4 | 2253.2 | C-101's condenser, reflux 0.5 on the overhead (ASSUMED) |
| Q5 | 3908.2 | EV-301, LP steam raised in R-201 |
| Q6 | 3331.3 | R-201's trim cooler: its 9.70 MW less Q3 and Q5 |
| Q7 | 258.8 | E-201: the cycle gas to 313 K |
| Q8 | 5137.8 | EV-301's condenser |
| Q9 | 2267.0 | C-301's reboiler, MP steam 2000 kPa(a) |
| Q10 | 1760.0 | C-301's condenser, reflux 1 (ASSUMED) |
| Q11 | 5045.7 | C-302's reboiler, MP steam |
| Q12 | 5351.5 | C-302's condenser, reflux 1 (ASSUMED) |
| Q13 | 834.2 | E-302 product cooler |
| P1 | 110.3 | K-101, isothermal efficiency 0.45, drive 0.95 (ASSUMED) |
| P2 | 300 | R-101's agitators and the filters' slurry pumps (ASSUMED allowance) |
| P3 | 51.0 | K-201, isentropic efficiency 0.75, drive 0.95 (ASSUMED) |
| P4 | 532.1 | R-201's circulation pump and the feed pump P-201, pump efficiency 0.70 (ASSUMED) |
| P5 | 150 | vacuum and column pumps (ASSUMED allowance) |

R-201's heat raises LP steam at 300 kPa(a) (406.7 K), 11-17 K below the reactor, for C-101 and
EV-301; 3.33 MW are left to the trim cooler. C-302's condenser (5.35 MW at 421 K) could raise LP
steam too and C-302's reboiler could take R-201's surplus at a higher steam level; neither is
done at this stage (Open inputs). The script derives the temperatures of the mixers' outlets (S3,
S5, S14, S28) and of K-201's discharge (S15); the flowsheet takes them from it (L-6). The bubble
points of S12, S22, S24, S25 and S27 are design values from Raoult's law (D-004, D-006, D-007).
Per kg of product: 0.585 kWh MP steam, 1.94 kWh to cooling water, 0.091 kWh electricity.

## D-009 Hazards (2026-12-02)

- **Acetylene: decomposition and pressure.** Acetylene can decompose explosively without air
  when its absolute pressure exceeds about 200 kPa (SRC-5). acetylene-1's source sets a 1.4 bar
  acetylene partial pressure (absolute, the patent's convention) that is not to be exceeded
  without further safety precautions (SRC-6). SRC-1's process runs below 2 atm.
  - **Where the limit holds.** R-101 runs at 140 kPa(a) and 368 K, where the acetylene's partial
    pressure over the liquor is about 66 kPa (Example 1's 9.7 psi). The highest acetylene
    pressure is K-101's discharge: 150 kPa(a) total with about 93 mol% acetylene, so about
    139 kPa of acetylene, at the 1.4 bar limit and below 200 kPa absolute. That holds only at
    the design point: at the steady-state cycle-gas composition (12 mol% CO2), and with no
    more than about 1 m of sparger submergence and line losses within the 10 kPa between the
    discharge and R-101's top (slurry about 11-12 kPa per metre).
  - **Where it does not.** A stirred stage of realistic depth (2-4 m) fed through submerged
    spargers needs a discharge of about 165-190 kPa(a): 150-175 kPa of acetylene, over the
    limit. On start-up with fresh acetylene (99.55 mol%) before the cycle gas holds its CO2,
    the discharge at 150 kPa(a) holds about 149 kPa of acetylene, also over the limit.
  - **Open decision for the next stage**, not solved here: either feed the gas to the
    headspace (or a shallow sparger) with gas-inducing agitators, so that the discharge stays
    at R-101's top pressure plus line losses; or accept more than 1.4 bar with SRC-6's further
    precautions, i.e. decomposition-rated (pressure-resistant) acetylene lines and a
    decomposition-rated K-101, flame arresters and dilution, following the acetylene codes of
    practice (SRC-10, not read).
  - A first design had R-101 at Example 1's 191 kPa(a) and the discharge at 210 kPa(a), above
    both limits even at the design point, and was changed.
  - Next-stage list: R-101's liquid head at the gas inlet with the spargers' and lines'
    pressure drop; start-up on fresh acetylene (about 149 kPa of acetylene at 150 kPa(a), so a
    lower discharge setpoint or nitrogen dilution until the cycle gas holds its CO2); a
    discharge pressure trip; dilution with recycle gas at low load (the fresh acetylene is the
    purer stream); flame arresters; lines sized for decomposition. A liquid-ring compressor
    keeps the gas wet and near isothermal. Every acetylene line is purged with nitrogen before
    start-up and after shutdown.
- **Copper acetylide.** The catalyst is a copper(I) acetylide, which is explosive when dry and
  is formed from copper and acetylene in water (SRC-5). It must stay wet and under liquid; the
  filter-concentrator, the catalyst make-up and the spent-catalyst handling must never let it
  dry. Acetylene starvation reduces it to metallic copper, which SRC-1 calls potentially
  dangerous and explosive. A low acetylene flow therefore trips the formaldehyde feed. No
  copper, brass or silver is used in acetylene or acetylide service (SRC-5).
- **Flammability.** Acetylene burns at 2.5-100 % in air (SRC-5): every vent, the purge and the
  K-101 seal-water degassing go to the flare. Hydrogen at 3 MPa in R-201, V-201 and K-201 is a
  flammable and fire hazard; the hydrogen purge goes to the fuel gas. Raney nickel is
  pyrophoric when dry: it is handled wet.
- **Toxicity.** Formaldehyde is toxic and a carcinogen (formaldehyde-1); butynediol is toxic
  and corrosive; 1,4-butanediol is harmful if swallowed and may cause drowsiness (H302, H336;
  flash point 121 C, SRC-4).
- **Thermal.** R-101 releases 5.6 MW of reaction heat (to the coils and the off-gas), R-201 9.7
  MW. A loss of cooling with full feed lets the liquors heat up. In R-201 the liquid circulation
  is the heat sink: a circulation-pump trip must stop the butynediol feed. Core's thermal
  screening (`reactor-hazards`) needs kinetics; these are conversion reactors, so no screening
  is run (L-1).

## D-010 Preliminary gate-to-gate LCI (2026-12-02)

`lca/lca.yaml` takes every exchange of the design case per kg of product (`cheme assess lca
--write`). In the Atlas LCI (`scripts/build_lci.py`), lca/mappings.yaml links the acetylene to
acetylene-1 (its 99.55 mol% gas, kg for kg), the formalin to formaldehyde-1 (per kg of 50 wt%
solution, as mdi-1 links it), the hydrogen to hydrogen-1 and the MP steam as heat (kWh). The
shared lci/mappings.yaml links electricity (medium voltage), cooling water (its screening proxy
per kWh rejected) and the effluent (the wastewater proxy per kg). The Atlas gaps are the
acetylene purge's flaring, the hydrogen purge's combustion and the residue's incineration: the
shared vocabulary has no entry for these treatments. The purges carry no chemical slug in
process.yaml on purpose: as `hydrogen` the hydrogen purge was linked to the background's hydrogen
production as an input, a wrong link (seen in a first Atlas build). The core study (`cheme assess lca`,
lca/gaps.csv) links no background, so there every exchange is listed as missing with the
activity it should connect to. One product, no allocation. The LP steam R-201 raises is used
inside the plant (D-008), so the LCI holds only the MP steam import.

**The yields are upper bounds.** 94.5 % on acetylene, 95.3 % on formaldehyde and 92.6 % on
hydrogen count only the losses the model carries: the two purges, propargyl alcohol to
propanol, the residual formaldehyde, n-butanol, the heavies and the butanediol in the effluent
and the residue. Formic acid and methanol from the Cannizzaro reaction, cuprene and other
acetylene polymers, and the dissolved acetylene and hydrogen lost on degassing are not modelled
(L-4, L-5). No open plant consumption was found (benchmarks: `no_open_reference`), so the feeds
per kg are optimistic, not plant figures.

Inputs not in the inventory:
- **The ethynylation catalyst** (cuprous acetylide with bismuth on magnesium silicate): SRC-1
  replaces about 2 % of R-101's catalyst per day. R-101's volume is not sized (no open rate),
  so its copper and bismuth inventory, and with it the make-up, is unknown.
- **The Raney nickel/molybdenum** of R-201: no open life or loss read.
- **The pH buffer** of the ethynylation (not modelled).

Each is an open input; an amount would be a guess.

**thf-1 links this entry.** thf-1 dehydrates purchased butanediol (its feed:BDOF, 1.267 kg per kg
of THF). Until now that feed was a gap, with the candidate routes named and no library
producer. Its lca/mappings.yaml now links feed:BDOF to this entry's product:BDOP kg for kg. Grade:
thf-1 takes butanediol as a pure feed (D-003 there); this product is 99.95 wt% butanediol. The
0.05 wt% heavies and 50 ppm water count as butanediol, a 0.05 % overstatement accepted at the
concept stage.

## D-011 Open-data checks and a partial DWSIM model (2026-12-16)

**What was added.** `scripts/check_reactions.py` and `scripts/check_columns.py` (run under
`cheme run`, they supply no value and read only the flowsheet's own streams and the packages'
pure-component data, SRC-7), and `process/simulation.yaml`, a DWSIM model of part of the plant.
`process/flowsheet.yaml` is unchanged except for fingerprints; **no plant value was filled and
`cheme process simulate --fill` must never be run against this file**. Where a check and the
design disagree both numbers are recorded here (ADR 0113) and the design is left alone.
The checks need `thermo` and `chemicals`: no CI job runs them (library issue #1878). Run them
with `uv run --project <core> --extra props cheme run scripts/check_columns.py` (and
`check_reactions.py`).

**The route.** This entry models the Reppe route: acetylene and formaldehyde to 2-butyne-1,4-diol
(R-101, EB, EP, EPB), then liquid-phase hydrogenation over suspended Raney nickel in the aqueous
liquor (R-201, HA to HE). The hydrogenation is where a gas-phase enthalpy applied to a liquid
feed would double-count latent heat; the check below shows the entry does not do that.

**Checks that the published figures survive** (bases named; kJ/mol at 298.15 K, negative =
exothermic):
- *Phase basis of every heat of reaction.* `reactions.yaml` equals the liquid-phase set rebuilt
  from `chemicals` (measured liquid formation enthalpies where packaged, else gas less thermo's
  estimated heat of vaporization) to 0.01 kJ/mol. The all-gas values would be EB -165.0 (file
  -141.3), EP -77.0 (-64.7), EPB -88.0 (-76.6), HA -273.7 (-250.0), HB -361.7 (-357.8), HC -496.2
  (-432.1), HD -297.3 (-295.0), HE -91.5 (-67.2). The gas HA agrees with the same hydrogenation of
  the hydrocarbons, 2-butyne to butane, -271.6 (chemicals' ideal-gas values); HD -297.3 against
  propyne to propane -290.2.
- *Which basis the published duties are on.* `scripts/balance.py`'s R-101 and R-201 bookkeeping
  reproduced from the streams gives 4314.4 and 9698.8 kW, the published Q1 and the R-201 heat, to
  0.0 kW. With the organics' gas-phase enthalpies on the liquid streams the same bookkeeping would
  give R-201 10671.7 kW (+972.9 kW, +10.0 %) and R-101 5261.7 kW (+947.3 kW): the published
  figures are not on a wrong-phase basis. R-101's reaction heat is 5655 kW at 298.15 K (D-009: 5.6
  MW).
- *Energy balance round each column, independent basis* (thermo's temperature-dependent liquid heat
  capacities and heats of vaporization; formation enthalpies cancel in a non-reacting unit), the
  published duty against the one the stream temperatures require: C-101 condenser -2.2 % and
  reboiler -2.3 %; EV-301 condenser +0.3 % and steam +0.8 %; C-301 condenser +0.1 % and reboiler
  -1.1 %; C-302 condenser +7.6 % and reboiler +8.7 % (published above independent). C-302's gap is
  the heat of vaporization of butanediol at 421 K: the published condenser implies 69.4 kJ/mol,
  thermo's Morgan-Kobayashi gives 64.5 and Watson scaling of the measured 298 K value 67.4; thermo's
  own liquid heat capacity of butanediol is 169 J/(mol K) (estimate) against the 200.1 (CRC) used
  here. That is inside the spread of the estimators, so it is not a finding. The water removed by
  EV-301 and C-301, 485.7 kmol/h (8750 kg/h), needs 5598 kW of latent heat at 355 K alone, against
  6175 kW of steam to EV-301 and C-301's reboiler (ratio 1.10).
- *Minimum reflux (Underwood, root between the keys) on three vapour-pressure bases:* A thermo's
  default method per component (what the design used), B Lee-Kesler, C thermo's cubic-equation
  vapour pressure (what a Peng-Robinson package sees). C-302 (butanediol/acetal, feed q 0.87-0.89
  after the flash from 25 to about 6.5 kPa): Rmin 0.261 / 0.218 / 0.250 (alpha 3.57 / 3.93 / 3.66),
  design R = 1: margin +283 / +358 / +300 %, Fenske Nmin 5.3 / 5.0 / 5.2. D-007's "about 0.4 at
  alpha 3.4" is therefore conservative. C-301 (n-butanol/butanediol): Rmin 0.005-0.007 on all three
  bases, design R = 1; DWSIM's shortcut column gives 0.0111, Nmin 2.22 and 3.28 stages at R = 1
  (Fenske 2.2-2.3): the reflux is a generous assumption, not a requirement. EV-301: BDO in the
  vapour of a single-stage flash at the 383.6 K pot is 0.98 / 1.11 / 1.27 mol% of butanediol plus
  water against the specified 0.033 %, 29 to 38 times too much, so the "short rectifying section"
  must supply about 1.5 theoretical stages (Fenske) at a minimum reflux of about 0.003: negligible
  duty. The product S26 holds 99.95 wt% butanediol, 0.046 wt% acetal, 50 ppm water and 16 ppm
  n-butanol as the splits give it.
- *Acetylene partial pressure* at K-101's discharge: 0.9270 x 150 = 139.04 kPa against the 140 kPa
  limit cited in D-009 (margin 0.96 kPa); in R-101's gas space 66.2 kPa (D-004's "about 66").

**Published figures that do not survive, or only as estimates** (design left alone):
1. **C-101's split is not reachable, and its reflux is below the minimum.** The specified top
   recoveries are 95 % of the propargyl alcohol with only 15 % of the water. Propargyl alcohol is
   the less volatile of the two on every Raoult basis (alpha to water 0.59 / 0.49 / 0.48 at 377 K),
   and thermo's UNIFAC puts K(propargyl alcohol)/K(water) at 0.50-0.60 in the feed liquor. With
   alpha below 1 Fenske allows a distillate-to-bottoms ratio of the propargyl alcohol of at most
   that of the water, 0.15/0.85, so at most about 15 % of the propargyl alcohol can go overhead at
   any reflux and number of stages, against 95 % specified. Only a positive deviation (UNIFAC finds
   alpha 1.20 at infinite dilution, still needing about 26 stages at total reflux for 95 %; no
   measured vapour-liquid data for propargyl alcohol and water were read) would make it possible.
   With the formaldehyde left out (monomer volatility is not that of the methylene glycol it is in
   the liquor, L-2) the methanol/water Underwood minimum is 0.774 / 0.547 / 0.620 against the design
   0.5 (-35 / -9 / -19 %); DWSIM's shortcut column refuses the entry's reflux: "Defined Reflux Ratio
   (0.5) lower than calculated minimum (1.1150941718611704)". The recycle of propargyl alcohol to the
   ethynylation (ASSUMED conversion 0.5) therefore rests on a split that is probably far smaller.
2. **R-201 omits the latent heat of the water its gas carries.** At 421 K the liquid (x water
   0.766) holds the water at 451 kPa, so the 296 kmol/h of hydrogen leaves with y(water) 0.115: 38.6
   kmol/h, 695 kg/h, 409 kW of latent heat (38.2 kJ/mol), taken from R-201's liquid and returned in
   E-201. The balance keeps the effluent water liquid, so on this basis Q6 (3331.3 kW) would be about
   2922 kW and Q7 (258.8 kW) about 668 kW. The plant total is unchanged; the steam raised (Q3, Q5)
   is unaffected because the trim cooler absorbs it. Not changed (both numbers recorded).
3. **The liquid-phase heat of hydrogenation of butynediol rests on an estimated heat of
   vaporization.** HA = -250.0 kJ/mol needs the heat of vaporization of butynediol at 298 K, 100.3
   kJ/mol (thermo, Morgan-Kobayashi; the Riedel/Watson route gives 100.0), against 76.6 kJ/mol
   measured for butanediol, which has the same two hydroxyl groups and carbon number. The difference
   comes from butynediol's estimated critical temperature, 691.7 K (Tb/Tc 0.739 against 0.691 for
   butanediol): the same estimator reproduces butanediol itself (76.3 against 76.6). With Tc from
   butanediol's ratio (739 K) the heat of vaporization is 76.5 and HA -273.8, which is the gas-phase
   value, and R-201's duty rises by 930 kW (+9.6 % of 9698.8 kW). Butynediol is a solid at 298 K
   (melting point 329.7 K), so its "liquid" is also a supercooled one. The design value is an
   estimate with a spread of at least +-10 % in R-201's duty, not a basis error.

**Binary parameters (core#566).** The model is Peng-Robinson, so DWSIM's silent NRTL/UNIQUAC pair estimation does not apply, and `--check` surfaces no estimation line; the pairs with the three user-defined compounds have kij 0 (the run reports it) and the database pairs' kij were not inspected. No pair is a fitted aqueous-diol pair: treat the C-301 comparison as a screening figure, not validation (known weak spot).

**DWSIM model.** Peng-Robinson, a substitution (D-011's `method_selection`): propargyl alcohol,
butynediol and the acetal are not in DWSIM's database and are registered as user-defined compounds
from their constants (ADR 0106, `simulator_compound: user-defined`, `process/materials.yaml`; the
acetal's Antoine fit is our own to thermo's estimate, ASSUMED), which works only with a cubic
equation of state, and a cubic with kij 0 represents aqueous diols badly. Coverage: **6 of 17
steps (M101, M102, M201, K201, C301, M301) and 4.08 of 39.08 MW of duty and power (10.4 %)**:
C-301's reboiler 2267 kW and condenser 1760 kW and K-201's 51 kW. It fills no value, no run record
exists, and `process/simulation.yaml` is the plant's **primary** simulation slot, not ADR 0110's
labelled cross-check (`cheme process crosscheck` does not exist in the pinned core); no ADR 0110
compliance is claimed. Results against the entry (warnings of `--check`, which therefore exits 1):
K-201 48.9 kW shaft against 51.0 kW / 0.95 = 48.5 (two tools, one equation); C-301 reboiler 1955
against 2267 kW (-13.8 %), condenser 1788 against 1760 kW (+1.6 %), bottoms 453.8 against 460.6 K,
the distillate 333.2 K (the entry cools it to 323 K and pumps it, neither simulated); M102's
outlet 328.4 against 331.6 K. Left out, each tried on its own: R-101 and R-201, "2 material
stream(s) in, 1 out; the unit takes 1 in and 1 to 2 out"; EV-301, "has more than one energy energy
stream (Q5, Q8) -- keep one energy stream per duty"; C-302, "has more than one reboiler energy
stream (Q11, P5) -- keep one energy stream per duty"; C-101, a rigorous column did not converge
("Error calculating bubble point temperature for stage 7 with P = 127777.77777777778 Pa ...") and
the shortcut column returned "Invalid value for Distillate Rate: NaN (Parameter 'D')" for the
split's own keys and the refusal above for methanol/water; C-301 as a rigorous column did not
converge ("Failed to fulfill mass balance for Water: Relative Error = 0.006777129634807254
[Tolerance = 0.001]", then "Solver reached the maximum number of iterations without converging.",
then "PR EOS: Unable to calculate compressility factor at given conditions."), so the shortcut
column is simulated; E-302 runs but gives 3970.5 against 834.2 kW because DWSIM puts S25 (421.3 K
at 5 kPa, the entry's Raoult bubble point) in the two-phase region (bubble point 416.8 K on the
cubic-EOS basis), an artefact of a saturated feed, not a check. K-101 (isothermal liquid ring),
V-101, V-201 and the purge splitters X-101, X-201 are left out by choice: DWSIM has no
isothermal liquid-ring model, and the separators and splitters would only reproduce the fractions
the flowsheet specifies. The flash has no liquid-liquid split, there is no solid phase, and the
methylene-glycol equilibrium of formaldehyde is not represented.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| feeds S1, S2, S13 and every other flow and composition | propagate: specs, R101, R201, separators, purges, tears | reactions.yaml, the splits, the targets |
| Q1 to Q13, P1 to P5, the temperatures of S3, S5, S14, S15, S28 | scripts/balance.py | any stream (rerun the script after propagate) |
| bubble points of S12, S22, S24, S25, S27 | Raoult's law with thermo's vapour pressures (D-004, D-006, D-007) | the compositions or the pressures |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |
| open-data checks (D-011) | scripts/check_reactions.py, scripts/check_columns.py (`cheme run`, needs thermo and chemicals; no CI job, issue #1878) | any stream, reactions.yaml, materials.yaml |
| DWSIM results, partial (6 of 17 steps, 10.4 % of the duty), no value filled | process/simulation.yaml (`cheme process simulate --check`; never `--fill`) | the flowsheet, materials.yaml, the property package |

## Core features used (core 1.13.0)

- `specs:` with three design specifications on feeds, two of them `ratio` targets (ADR 0070)
- `recovery:` component separators on six steps (ADR 0070)
- `tears:` on three streams, converged with the specifications (ADR 0060)
- `reactor: conversion` with three and five reactions, several on one key component

## Core limits hit (each a candidate core issue)

- **L-1** No kinetics and no thermal screening for continuous conversion reactors:
  `reactor-hazards` needs a rate law; the conversions are specified, not predicted.
- **L-2** No property package covers aqueous formaldehyde (methylene glycol and its
  oligomers), butynediol and butanediol: the duties come from scripts/balance.py, the
  separators' volatilities are not checked by core, and formaldehyde's volatility in water is
  not represented (D-004, D-008).
- **L-3** Core's propagate has no continuous column or evaporator model (DWSIM has shortcut and
  rigorous columns: D-011 simulates C-301 as a shortcut column; C-101, EV-301 and C-302 are refused
  or do not converge there, with the messages quoted in D-011): C-101, EV-301, C-301 and C-302 are
  component splits, their duties hand-estimated from ASSUMED refluxes in the script (as
  vinyl-acetate-1 L-1 and 2-ethylhexanol-1 L-5). Core issue ChemE-as-Code/core#400 (opened
  for this entry).
- **L-4** By-products are lumped: the acetal stands for all heavies; 2-methyl-1,4-butanediol from
  the residual formaldehyde is modelled as methanol; formic acid from the Cannizzaro reaction,
  the buffer and butenediol or 4-hydroxybutyraldehyde are not modelled.
- **L-5** Gas solubility: a component separator cannot carry the dissolved acetylene, CO2 or
  hydrogen of a liquid at its solubility. They leave with the gas in the model, so the
  degassing ahead of C-101 and EV-301 (a hazard point for acetylene) is not in the balance.
- **L-6** Temperatures of mixers and compressors are not derived by propagate (no energy
  balance on a mixer, no compressor model): the script solves them, as vinyl-acetate-1 L-4.
  Core issue ChemE-as-Code/core#399 (commented).

## Open inputs

- Kinetics of the ethynylation and the hydrogenation from an open source, for reactor volumes,
  the catalyst inventories and the thermal screening.
- The catalysts' replacement rates (copper and bismuth, Raney nickel and molybdenum) for the LCI.
- The gas inlet decision of D-009 (headspace feed with gas-inducing agitators, or
  decomposition-rated lines and K-101) and the start-up dilution.
- The acetylene pressure and dilution limits of the compressor discharge from the codes of
  practice (D-009).
- Heat integration: C-302's condenser raising LP steam, R-201's surplus to C-302 (D-008).
- Butanol and methanol recovery from the effluent (D-007).
- The maleic anhydride (Davy) route as a second BDO entry, and a market for butanediol once two
  producers exist (D-001).
