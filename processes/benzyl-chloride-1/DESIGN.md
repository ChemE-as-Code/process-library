# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Benzyl chloride by continuous photochlorination of toluene, issue
ChemE-as-Code/process-library#590, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` with the core pin 1.13.0. Core solves a loop with
design specifications and component separators (core ADR 0070) together with tear streams (ADR
0060), converts a reactor's key with a `selectivity:` over series reactions, and writes a
conversion step's duty on its energy stream (ADR 0059). This entry uses all of them, so the whole
material balance is calculated by `cheme process propagate` from the feeds' compositions, the
selectivities and the specified splits. Templates: `vinyl-acetate-1` (structure, balance-output
script), `benzyl-bromide-1` (the light-driven side-chain halogenation of toluene, batch) and
`benzoyl-chloride-1` (the HCl absorber and the acid's allocation). Requires cheme-as-code 1.13
(plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text and machine translation, PubChem, the data packaged in
`chemicals` and `thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | EP 0 612 707 B1, C. Ribaldo, G. Contardi, V. Messori (EniChem Synthesis), priority IT MI930346, 1993-02-24, granted 1997-06-18: Process for the photochlorination of alkyl-aromatic compounds, https://patents.google.com/patent/EP0612707B1/en | background: in the photochlorination of toluene to benzyl chloride the toluene is normally converted only in part, to limit the products chlorinated beyond the degree wanted; the limited selectivity forces separation and recycle of the unconverted feed; vessel reactors are stirred by the bubbling chlorine and the HCl formed; its own tubular reactor with mercury or xenon lamps (300-400 nm preferred) | read (Google Patents); patent, facts only | D-001, D-004 |
| SRC-2 | CN 107473931 A, T. Wang, Z. Sun, J. Li, S. Song, P. Qiao (Weifang Binhai Petroleum Chemical), filed 2017-09-12: Production method of benzyl chloride, https://patents.google.com/patent/CN107473931A/en | continuous free-radical side-chain chlorination of toluene with light; chlorination depth benzyl chloride : benzal chloride : benzotrichloride = 45 : 4.5 : 0.45, benzal chloride kept below about 4 %; toluene stripping column at -0.086 MPa(g) with the toluene overhead recycled to the chlorinator; rectifying column at -0.096 MPa(g); product at least 99.5 %; background: prior art limits the toluene conversion below 50 % | read (Google Patents, English machine translation); patent application (rejected 2021), facts only | D-004, D-007, benchmark |
| SRC-3 | PubChem CID 7503, Benzyl chloride (National Library of Medicine), https://pubchem.ncbi.nlm.nih.gov/compound/7503 | HSDB Methods of Manufacturing: thermal or photochemical chlorination of toluene at 65-100 C (more ring chlorination at lower temperatures), usually to no more than about 50 % toluene conversion to limit benzal chloride, toluene recycled and the over-chlorinated products distilled off, overall yield on toluene above 90 %; additives such as PCl5 or amides complex metallic impurities and reduce ring chlorination; batch or continuous. Stability: unstabilised benzyl chloride may decompose violently, rupturing its container, with copper, aluminium, iron, zinc, magnesium and other catalysts. GHS: H302, H315, H318, H331, H335, H350, H373. Benzal chloride (CID 7411): H302, H315, H318, H331, H335, H351 | read (PUG View, 2026-12-02); the HSDB text cites handbooks not read here | D-001, D-004, D-011, benchmark |
| SRC-4 | US 3 816 287 A, W. Bockmann, R. Hornung (Bayer AG), priority DE 2152608, 1971-10-22, granted 1974-06-11: Photochlorination of toluene to benzotrichloride, https://patents.google.com/patent/US3816287A/en | a continuous cascade of enamel vessels, each with a 2000 W high-pressure mercury immersion lamp; section 1, five 0.4 m3 vessels with 129 m3/h of chlorine at 80-160 C, cooled by jacket water; the stepwise chlorination through benzyl and benzal chloride; ring-chlorinated by-products limited by the chlorine excess | read (Google Patents); patent, facts only | D-004, D-005 (lamp power, volume), D-011 |
| SRC-5 | CN 101219927 A, Tianjin University with Shandong Liaocheng Zhongsheng Lanrui Chemical, filed 2008-01-07: Continuous process and device for the separation of benzyl chloride, https://patents.google.com/patent/CN101219927A/en | two structured-packing columns in series (toluene column, benzyl chloride column) at 5-50 kPa, tops 30-100 C and 40-150 C; recycle toluene above 98 %, benzyl chloride above 99.5 %, yield above 95 %, toluene recovery 98 % or more; heavies to a residue tank; o-chlorotoluene side draw when ring chlorination is high | read (Google Patents, English machine translation); patent, facts only | D-007 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT): ATcT and CRC formation enthalpies and entropies, Poling et al. (5th ed.) ideal-gas heat-capacity polynomials, vapour pressures (toluene HEOS fit and Perry's DIPPR 101; benzyl chloride VDI PPDS; benzal chloride and benzotrichloride NIST Antoine), liquid heat capacities (HEOS fits; Dadgostar-Shaw estimates for the chlorinated toluenes), heats of vaporization (HEOS, VDI PPDS; Morgan-Kobayashi estimates for the heavies), normal boiling and melting points | formation enthalpies (kJ/mol): toluene (l) 12.36 (ATcT), benzyl chloride (l) -32.5 (CRC), HCl (g) -92.173 (ATcT); vapour pressures giving the bubble points of D-005 and D-007 and the relative volatilities toluene/benzyl chloride 15.1 at 330 K to 8.1 at 390 K, benzyl chloride/benzal chloride 2.34 | open-source packages queried 2026-12-02; single values, facts only, with their source (library ADR 0037); the underlying works (ATcT, the CRC Handbook, Poling et al., VDI, Perry's) not read here | materials, reactions, scripts/balance.py, D-005, D-007 |
| SRC-7 | PubChem CID 7411 (PUG REST), ChEBI (EBI OLS) | benzal chloride: formula C7H6Cl2, InChIKey CAHQGWAXKLQREW-UHFFFAOYSA-N, CHEBI:82273, CAS 98-87-3 | read | registry |
| SRC-8 | processes/btx-1, chlor-alkali-1 (this library) | the feeds: toluene from reformate extraction; dry chlorine 99.19 wt% with 0.81 wt% oxygen at 400 kPa(a) and 313 K (chlor-alkali-1, stream S42) | library, internal | D-003, D-010 |
| SRC-9 | Wagman, D. D. et al. (1982) The NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11, Suppl. 2, https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf | p. 2-47, Table 10 (Cl), HCl: dfH at 298.15 K of the gas -92.307 kJ/mol and of HCl in n H2O, -152.917 at n = 4.0 and -154.503 at n = 4.5 (-167.159 at infinite dilution) | read (the scanned page, 2026-12-03); facts only | D-006 (the integral heat of solution, scripts/balance.py) |
| SRC-10 | Ullmann's Encyclopedia of Industrial Chemistry, Chlorinated Toluenes; Kirk-Othmer, Benzyl Chloride, Benzal Chloride, and Benzotrichloride | - | not read (licensed); the HSDB summary (SRC-3) cites such handbooks | route lead only |

## D-001 Route and boundary (2026-12-02)

Decided: the continuous free-radical side-chain chlorination of liquid toluene with chlorine,
started by the light of mercury immersion lamps, at a low chlorination depth, as SRC-2, SRC-3 and
SRC-4 describe it. The HCl formed leaves as gas and is absorbed in water to 32 wt% hydrochloric
acid; the unconverted toluene is stripped under vacuum and recycled; benzyl chloride is distilled
overhead from the over-chlorinated heavies, which leave as crude benzal chloride. The boundary is
the plant gate: toluene and chlorine in by pipe, LP steam, cooling water, brine and power from the
site, the tail gas to the site's vent scrubber and thermal oxidiser (outside the boundary, a gap
of the LCI, D-010).

Why: it is the route the open sources name for industrial benzyl chloride (SRC-3: thermal or
photochemical chlorination, batch or continuous), with an open continuous example (SRC-2) and an
open lamp and vessel arrangement (SRC-4). Its only raw materials are the library's toluene and
chlorine.

Rejected:
- **Thermal (dark) chlorination** at the same temperatures: SRC-3 names it beside the
  photochemical one, but no open source read gives its rates or selectivity; the light gives the
  chain a controlled start and a fast stop (the lamps off, D-011).
- **Chemical initiators** (azo compounds, peroxides) and side-chain catalysts (PCl5, SRC-3): a
  consumable and its residue in the heavies; no open plant data.
- **Batch chlorination** in one vessel: SRC-3 names both; a continuous cascade at a constant
  chlorination depth suits 30 kt/a and keeps the chlorine hold-up small.
- **Chloromethylation of benzene** (formaldehyde, HCl, zinc chloride): forms the potent
  carcinogen bis(chloromethyl) ether; not a commercial route for benzyl chloride.
- **Benzyl alcohol with HCl**: benzyl alcohol is made from benzyl chloride (benzyl-alcohol-1).
- **Toluene with sulfuryl chloride**: SO2 as a second off-gas; no advantage at scale.
- **Higher chlorination depth** (more benzyl chloride per pass): more benzal chloride (SRC-1,
  SRC-3); the source's depth is kept (D-004).

## D-002 Capacity, product and operating hours (2026-12-02)

30 kt/a of benzyl chloride in 8000 h (3.75 t/h), ASSUMED: a normalisation basis for the
inventory, of the order of a single-train plant, not a claim about a real one. The product is the
benzyl chloride column's distillate, calculated 99.86 wt% (0.11 wt% toluene, 0.03 wt% benzal
chloride) from the ASSUMED splits (D-007), above the at least 99.5 % of SRC-2 and SRC-5. It is
stored dry and cool in nickel, glass-lined or lined tanks, stabilised against metal-catalysed
decomposition as merchant benzyl chloride is (the stabiliser not modelled, D-011).

## D-003 Feeds (2026-12-02)

- Toluene from btx-1 (reformate extraction), taken as pure toluene: btx-1's Tier 1 dataset gave no
  impurity; its Tier 2 dataset (2026-12-03) gives 99.86 wt% with benzene, xylenes and non-aromatics. Sulfur compounds and water would inhibit or corrode; a toluene drier is a
  basic-engineering item.
- Dry chlorine gas from chlor-alkali-1 (stream S42): 99.19 wt% chlorine, 0.81 wt% oxygen, 400
  kPa(a), 313 K. The oxygen passes through the chlorinators (it inhibits the radical chain, which
  the lamps' power covers, ASSUMED) and leaves with the tail gas.
- Demineralised water for the absorber, set by the acid's strength (D-006).

## D-004 Reaction model, chlorination depth and the design specifications (2026-12-02)

Three series reactions on one radical chain: toluene to benzyl chloride, benzyl chloride to
benzal chloride, benzal chloride to benzotrichloride, each releasing one HCl
(process/reactions.yaml). No open kinetics of the photochlorination at plant scale was found:
its rate is set by the absorbed light, not by a thermal rate law (L-3). The model is therefore
the product distribution of SRC-2, not kinetics:

- **Chlorination depth (given):** benzyl chloride : benzal chloride : benzotrichloride = 45 :
  4.5 : 0.45, read as wt% of the chlorinated liquid with the rest toluene (ASSUMED reading; the
  source gives no basis). The design specification `depth` varies the chlorine feed until the
  degassed crude S6 holds 45 wt% benzyl chloride. The reading matters: read as mol%, 90.1 % of
  the toluene converted would go to benzyl chloride (92.2 % as wt%), the toluene conversion per
  pass would be 50 %, and the plant would use about 0.82 kg of toluene per kg (yield about 89 %,
  scaling this design's losses), outside the 0.728-0.809 kg/kg that the entry's own HSDB
  benchmark (above 90 % yield) allows; the wt% reading is the one consistent with it.
- **Selectivities:** per kmol of chlorine converted 0.849872 kmol benzyl chloride, 0.066808
  benzal chloride and 0.005504 benzotrichloride, the source's ratio in moles (header of
  process/reactions.yaml); core solves the three extents from them (`selectivity:` on R101).
  The crude then holds 4.50 wt% benzal chloride and 0.45 wt% benzotrichloride, as the source.
- **All the chlorine reacts** (conversion 1.0, ASSUMED): a radical chlorination in the liquid
  takes the dissolved chlorine as fast as it dissolves while the lamps run; SRC-4 runs its first
  section at 96 % of the stoichiometric chlorine without a chlorine excess in the off-gas. A
  chlorine slip into the absorber would contaminate the acid: an off-gas chlorine analyser is a
  basic-engineering item (D-011).
- **Toluene conversion per pass** follows: 41.5 % (S3 to S6), below the "about 50 %" of SRC-3
  and SRC-1's background.
- **Heats of reaction:** -137.0 kJ/mol for the first step from the formation enthalpies (liquids,
  HCl as gas; SRC-6); the series steps ASSUMED equal (no open liquid formation enthalpy of benzal
  chloride or benzotrichloride; the Yaws and Joback gas estimates packaged in chemicals give
  about -98 and -118 kJ/mol, smaller, so the ASSUMED value is not optimistic for the cooling).
- **Ring chlorination is not modelled:** it needs a Lewis acid (iron chloride) and the plant
  keeps iron out (D-011). SRC-5 provides an o-chlorotoluene side draw on the toluene column for
  when it happens; the model has none.

Design specifications (ADR 0070), solved with the tear by propagate:

| spec | varies | target | provenance |
|---|---|---|---|
| rate | fresh toluene S1 | 30 000 t/a benzyl chloride in S12 (8000 h) | ASSUMED (D-002) |
| depth | chlorine S2 | 45 wt% benzyl chloride in the degassed crude S6 | given (SRC-2) |
| acid | absorber water S7 | 32 wt% HCl in the acid S8 | ASSUMED grade (D-006) |

## D-005 Photochlorinators, condensers and degassing (2026-12-02)

- **R-101**: a cascade of glass-lined stirred vessels with mercury immersion lamps in quartz
  wells, chlorine through dip pipes, at 363 K (inside SRC-3's 65-100 C) and 115 kPa(a) (ASSUMED,
  enough for the gas to flow through the condensers and the absorber). Its liquid volume, about
  12 m3, is scaled on the chlorine from SRC-4's first section (2 m3 of vessels for 129 m3/h of
  chlorine), e.g. six vessels of 2 m3; one lumped step in the model (`selectivity:` on R101).
- **Lamps P1**: 61.2 kW, SRC-4's 10 kW of lamps per 129 m3/h of chlorine (taken at normal
  conditions, 5.76 kmol/h; ASSUMED) scaled to 35.2 kmol/h. Their power ends as heat in the
  liquid; propagate takes it into R101's duty (an energy stream into the step).
- **Heat removal Q1**: 1186 kW to cooling water through the jackets, external loop coolers and the
  reflux condensers on each vessel's vent. The HCl leaving at 363 K carries toluene vapour (the
  crude's partial pressure about 33 kPa), which the reflux condensers return at 308 K: an
  internal evaporative cooling of R-101 inside Q1, not modelled separately (L-5).
- **Vent condenser E-101 (Q2)**: the HCl gas from the reflux condensers cooled on brine to 258.15
  K, toluene condensed to its saturation there (0.327 kPa at 110 kPa(a), thermo): 10.0 kg/h of
  toluene stay in the gas, 0.2369 % of R101's toluene. V101's `recovery:` takes that share; the
  script recomputes the saturation from the propagated gas and stops if the share in the
  flowsheet differs by more than 1 % (L-5). The chlorinated toluenes condense (below 0.01 kPa at
  258 K). Q2 = 40.3 kW.
- **Degassing V-101**: all the HCl and the oxygen go to the gas (the crude degassed before the
  columns; a nitrogen strip is a basic-engineering option, not modelled).

## D-006 HCl absorption (2026-12-02)

- A falling-film absorber on cooling water with a tail column (graphite), adiabatic acid of
  32 wt% (ASSUMED grade: chlor-alkali-1 buys 32 wt% acid, acetaldehyde-1 30 wt%) at 313 K;
  design specification `acid` sets the water.
- 99.95 % of the HCl absorbed (ASSUMED); the oxygen, the toluene and 0.64 kg/h of HCl leave with
  the tail gas S9 (31.1 kg/h) to the site's caustic vent scrubber and thermal oxidiser.
  Toluene dissolved in the acid is not modelled (its solubility in strong acid is small); an
  organics stripper or carbon bed on the acid is a basic-engineering option.
- **Q3 = 548 kW**: the integral heat of solution of HCl gas to the 32 wt% acid (4.30 mol of
  water per mol of HCl), -61.56 kJ/mol, from the NBS tables (SRC-9): the formation enthalpies of
  HCl in 4.0 and 4.5 H2O (-152.917 and -154.503 kJ/mol) interpolated linearly to 4.30
  (-153.870), less HCl (g) -92.307 kJ/mol. Acid heat capacity 2.5 kJ/(kg K) ASSUMED; the duty
  is hand arithmetic in the script (L-2, core#405).
- **Anhydrous HCl** (rejected for the base case): a desorption of the acid to dry HCl gas (an
  azeotropic HCl-water column) for an oxychlorination or a hydrochlorination consumer; no library
  consumer takes anhydrous HCl by pipe from this plant (D-009).

## D-007 Distillation (2026-12-02)

Two packed vacuum columns in series (SRC-5's arrangement, SRC-2's pressures):

| column | top | split (ASSUMED, `recovery:`) | bottoms | duties (scripts/balance.py) |
|---|---|---|---|---|
| C-201 toluene | 15 kPa(a), 327.9 K (toluene's bubble point) | 99.9 % of the toluene and 0.1 % of the benzyl chloride overhead: recycle 99.91 wt% toluene (SRC-5: above 98 %) | 394.7 K at 17 kPa(a) | R = 0.22, reboiler 539 kW, condenser 560 kW |
| C-202 benzyl chloride | 5 kPa(a), 362.0 K | all the toluene, 99 % of the benzyl chloride and 0.3 % of the benzal chloride overhead | 387.3 K at 6.5 kPa(a): crude benzal chloride | R = 1.05, reboiler 718 kW, condenser and product cooler 858 kW |

- Temperatures are the bubble points of the compositions at those pressures (Raoult's law with
  SRC-6's vapour pressures; chlorinated toluenes form near-ideal mixtures, ASSUMED). Both
  bottoms stay below 395 K, where benzyl chloride is kept in the vacuum columns to limit its
  decomposition and self-condensation (D-011).
- Reflux R = 1.3 times Underwood's minimum for a saturated-liquid feed and the key pair
  (toluene against the rest in C-201, relative volatility 11.1, the geometric mean of 15.1 at the
  top and 8.1 at the bottom; benzyl chloride against benzal chloride in C-202, 2.34). The boil-up
  is (R + 1) D; the condenser condenses it at the top's bubble point (and C-202's cools the
  product to 313.15 K); the reboiler closes each column's energy balance on liquid enthalpies
  from 298.15 K. C-201's very low reflux follows from the high relative volatility; a packing's
  minimum wetting may need more (basic engineering). The stages are not set (core's Fenske check
  needs a column model, L-1).
- The 1 % of benzyl chloride left in the heavies (37.9 kg/h) is a yield loss the source's 95 %
  separation yield (SRC-5) allows; the heavies are a co-product (D-009).

## D-008 Heat and power: every energy flow (2026-12-02)

| stream | what | kW | basis |
|---|---|---|---|
| P1 | R-101's mercury lamps | 61.2 | scaled on chlorine from SRC-4 (D-005) |
| Q1 | R-101 cooling to cooling water | 1186.1 | `cheme process propagate`: reaction 1340.2, less 215.3 to warm the feeds to 363 K, plus the lamps |
| Q2 | vent condenser E-101 to brine | 40.3 | script (D-005) |
| Q3 | HCl absorber A-101 to cooling water | 548.3 | script, NBS heat of solution (D-006) |
| Q4 | C-201 reboiler, LP steam | 539.1 | script (D-007) |
| Q5 | C-201 condenser to cooling water | 559.5 | script (D-007) |
| Q6 | C-202 reboiler, LP steam | 718.1 | script (D-007) |
| Q7 | C-202 condenser and product cooler to cooling water | 858.2 | script (D-007) |
| P2 | vacuum pumps (2 x 15 kW, ASSUMED) and liquid pumps (300 kPa at 50 % efficiency, ASSUMED) | 33.8 | script |

Per kg of benzyl chloride (unallocated): LP steam 0.335 kWh (450 kPa(a), ASSUMED level),
cooling water 0.839 kWh, brine 0.011 kWh (253 K supply), electricity 0.025 kWh. The mixed toluene
S3 (315.52 K) is the adiabatic mix of the fresh toluene and the recycle (script, L-4). The
crude benzal chloride leaves hot (387 K) to its tank; its cooler is not modelled (it would add
about 13 kW of cooling water to 313 K). No heat integration at this stage: C-202's condenser at 362 K
could preheat C-201's feed or raise nothing useful; R-101's heat at 363 K is too cold for LP
steam.

## D-009 Co-products and their allocation (2026-12-02)

Decided: both side streams are **co-products**, not wastes.

- **Hydrochloric acid 32 wt%** (1.068 kg per kg of benzyl chloride, 0.342 kg HCl): merchant
  acid, the usual outlet of an organic chlorination's HCl (as benzoyl-chloride-1's acid). Burden
  share 0: its price per kg is well over five times below a chlorinated toluene's, so the WBCSD
  rule (docs/system-model.md step 3) gives economic allocation, under which its share is a few
  per cent; no open price is in the registry, so 0 stands for it (conservative for the organic
  products), as in benzoyl-chloride-1 (its D-012). Not linked to any consumer: chlor-alkali-1's
  and acetaldehyde-1's acid feeds stay on the shared hydrochloric-acid proxy, because a link to a
  co-product with a share of 0 would hand them a burden-free acid; that is a database decision
  for the LCA practitioner (an allocation by price first).
- **Crude benzal chloride** (0.121 kg/kg: 83 wt% benzal chloride, 8 wt% benzotrichloride, 8 wt%
  benzyl chloride): the feed of benzaldehyde (by hydrolysis) and of benzoyl chloride and benzoic
  acid makers; SRC-3 and SRC-4 describe the over-chlorinated toluenes as products of the same
  chain. Shares with the benzyl chloride by mass, 0.8923 / 0.1077 (3755.4 and 453.4 kg/h), the
  WBCSD rule's result for a price ratio below 5 (the two chlorinated toluenes are priced in the
  same order per kg, ASSUMED without a sourced price). It is not linked to benzoyl-chloride-1's
  benzotrichloride feed: it is mostly benzal chloride; a benzotrichloride producer is another
  entry (deeper chlorination, as SRC-4).
- Rejected: **the heavies as a waste** to incineration (a wasted product and a larger burden on
  benzyl chloride; plants sell or convert them, SRC-3, SRC-4); **substitution credits** (not in
  the cut-off database).

The study records the shares as `allocation: method: shares` with the deviation in
lca/lca.yaml. Revisit when open prices are in the registry.

## D-010 Preliminary gate-to-gate LCI (2026-12-02)

`cheme assess lca --write` builds the inventory from the design case per kg of benzyl chloride
(S12), allocated as D-009. In the Atlas build (lca/mappings.yaml): toluene to btx-1, chlorine to
chlor-alkali-1, LP steam as heat, the absorber water as deionised water; electricity and cooling
water through the shared proxies. Q2 needs -20 degC brine, so Atlas links the -30 degC
level (ADR 0049). The tail gas's treatment links to the shared
thermal-oxidation entry (ADR 0054); its caustic scrubbing is not counted. Not estimated
(`emission_exclusions`): fugitive losses, the vacuum pumps' exhaust and the tanks' breathing, all
to the vent scrubber. The benzyl chloride stabiliser and a toluene drier are not modelled.

## D-011 Hazards (2026-12-02)

- **Chlorine** (toxic gas, oxidiser) and **HCl** (toxic, corrosive with moisture): dry service
  in the feed and off-gas lines; the chlorine fed through a ratio control to the toluene; an
  off-gas chlorine analyser and the lamps' monitoring trip the chlorine on lamp failure or
  chlorine in the off-gas, so that no unreacted chlorine accumulates in the dark liquid and
  reacts at once when the light returns. The absorber's tail gas to a caustic scrubber.
- **Benzyl chloride**: lachrymator, toxic by inhalation (H331), carcinogen category 1B (H350),
  H373, eye damage (H318) (SRC-3); closed handling, vapour return, nitrogen blanketing,
  scrubbed vents. Benzal chloride and benzotrichloride are suspected or presumed carcinogens too.
- **Metals: keep iron out.** Iron (as FeCl3) and other metals catalyse ring chlorination and the
  Friedel-Crafts self-condensation of benzyl chloride to polybenzyls with HCl release; SRC-3
  records violent decomposition of unstabilised benzyl chloride with iron, aluminium, zinc and
  copper. Every wetted part is glass-lined steel, glass, PTFE, graphite or tantalum (the
  reboilers too: tantalum or graphite tubes), no carbon steel downstream of the chlorine; rust
  from a utility leak is a cause to study. The columns' bottoms are held below 395 K (D-007);
  the product is stabilised.
- **Runaway**: the chlorination releases 1.34 MW; hand screening (core cannot screen a
  continuous step with two inlets and a light-limited rate, L-3): with cooling lost and the
  chlorine still fed, R-101's about 12 t of liquid (heat capacity about 1.8 kJ/(kg K)) heats at
  about 3.7 K/min and reaches the crude's bubble point at 115 kPa(a), about 405 K (thermo,
  Raoult), in some 11 min; there the boiling toluene and the reflux condensers absorb the heat.
  The chlorine trip on high temperature (and on the lamps) is the first layer; the adiabatic rise
  of the whole conversion, about 320 K, is never reached while the chlorine is stopped, as the
  reaction stops with it. Water ingress gives HCl and corrosion.
- **Toluene**: flammable (flash point 4 C closed cup, PubChem CID 1140, as benzyl-bromide-1
  records it); the chlorinators are
  inerted by the HCl they make, the vents blanketed with nitrogen.

## D-012 Linking consumers (2026-12-02)

- **benzyl-alcohol-1** buys benzyl chloride as a gap. PR #588 (open on 2026-12-02) upgrades that
  entry and renames the exchange to `feed:BCLF`; this PR does not touch benzyl-alcohol-1, and the
  link (`dataset: {path: processes/benzyl-chloride-1/lca/dataset.yaml, product:
  "product:BNCLP"}`) follows once #588 is merged. benzyl-chloroformate-1 then reaches toluene and
  chlorine through benzyl-alcohol-1.
- benzoyl-chloride-1 needs benzotrichloride, which this plant does not make as a product (D-009).
- benzyl-bromide-1 makes its product from toluene and bromine, not from benzyl chloride.
- Hydrochloric acid: not linked (D-009).

## Method and dependency table

| quantity | method | where |
|---|---|---|
| feeds | core design specifications (ADR 0070) | flowsheet `specs:` |
| recycle toluene | core tear (ADR 0060) | flowsheet `tears:` |
| R101 outlet | core selectivity model over three series reactions | flowsheet R101, reactions.yaml |
| R101 duty Q1 | core conversion duty (ADR 0059) | Q1 |
| separators | core component splits (`recovery:`), ASSUMED | V101, A101, C201, C202 |
| V101's toluene split | saturation at 258 K, checked by the script | scripts/balance.py, L-5 |
| S3 temperature | adiabatic mix, script | L-4 |
| column duties | Underwood Rmin x 1.3, energy balance, script | L-1 |
| absorber duty | NBS integral heat of solution, script | L-2 |
| lamps | scaled from SRC-4, script | L-3 |

## Core features used (core 1.13.0)

Design specifications with a tear (ADRs 0060, 0070), the selectivity model of a conversion
reactor with series reactions, the conversion duty with another energy stream into the step
(ADR 0059), component separators (`recovery:`), the generated BFD and PFD, `cheme assess lca`
with a curated allocation, the balance-output contract of the library (ADR 0027).

## Core limits hit (each a candidate core issue)

- L-1 (core#400): no continuous column model or column duty: C-201's and C-202's reboilers and
  condensers come from the script's Underwood estimate.
- L-2: no property package covers the chlorinated toluenes or HCl-water: liquid enthalpies at
  constant heat capacities, Raoult's law for the bubble points, and the absorber's heat of
  solution by hand. A continuous absorber that is a component separator has no heat-of-solution
  term (core ADR 0063 gives one only to a batch's dose): core#405.
- L-3: no photochemical rate law (the rate set by the absorbed photon flux, lamp power and
  quantum yield), so the reactor is a product-distribution model, the lamps a scaled estimate,
  and no thermal screening applies (`cheme process reactor-hazards`: no full screening without
  one inlet stream, core#398); the photon-flux rate, the lamps' heat and a lamp-failure
  screening: core#404.
- L-4 (core#399): propagate derives no adiabatic mixer temperature (S3 from the script).
- L-5 (core#397): no flash or vent-condenser separator at a temperature: V101's toluene in the
  gas is a split the script checks against saturation, and R-101's evaporative cooling with its
  reflux condensers is inside Q1.

## Open inputs

- Prices of 32 wt% hydrochloric acid, benzal chloride and benzyl chloride from an open source for
  the allocation (D-009).
- Photochlorination kinetics or a pilot with calorimetry and lamp power (D-004, D-005, L-3).
- The basis (wt% or GC area) of SRC-2's chlorination depth.

## Amendment 2026-12-03: btx-1 upgraded to Tier 2 (process-library#633)

btx-1's hand-written Tier 1 dataset (`lca/datasets/btx-reformate-extraction.yaml`) is replaced
by the dataset of its concept flowsheet. The toluene link in `lca/mappings.yaml` now names
`processes/btx-1/lca/dataset.yaml`, `product:TOLUENE`: the same product of the same route, kg for kg,
still a co-product by mass allocation; its stated grade is 99.86 wt% toluene with traces of benzene, xylenes and non-aromatics, taken as pure here as
before (btx-1 DESIGN.md D-011). This plant's own study does not read the link; `cheme assess
lca --check` is current.
