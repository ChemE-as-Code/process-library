# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Single-stage hydrocracking of vacuum gas oil (VGO) with recycle of the unconverted oil, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, energy balance, equipment list and a preliminary gate-to-gate LCI. Out of scope here:
P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 94a8836e with the core pin v1.13.0, and the Tier 1
entry of this folder (`process.yaml`, `README.md`, a hand-written dataset
`hydrocracking-vgo-single-stage-recycle` per t of unsplit hydrocracked products from the REF BREF's
midpoints and model formulas C225H395S, C14H30, C30H62 and ethane). This change keeps the entry's
id, coverage rank (47), family and route, splits the products into cuts, replaces the Tier 1
dataset by the one generated from the flowsheet (D-013), and keeps the H2S on the cut-off
exclusion `acid-gas-to-sulfur-recovery` that sulfur-recovery-1 introduced (#630, merged). Template:
`hydrotreating-1` on open PR #645 (surrogate lumps, balance-output script, energy allocation,
cut-offs for the energy gaps). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (2026-12-03; the BREF, the assay, PRELIM and the patents by a research session of this
work, the key figures re-read in the PDF text or page images).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Barthe, P., Chaugny, M., Roudier, S., Delgado Sancho, L. (2015) Best Available Techniques (BAT) Reference Document for the Refining of Mineral Oil and Gas (REF BREF), EUR 27140 EN, doi 10.2791/010758 | section 2.13 (p. 79-86: hydrocracking under high hydrogen partial pressure; main feed the heavy vacuum distillate; products LPG, gasoline, jet fuel and diesel, practically sulfur-free; methane and ethane "normally less than 1 %"; single-stage recycle with overall conversion around 97 to 98 % and a bleed of about 2 to 3 % on fresh feed against polyaromatic build-up; first beds for nitrogen and sulfur removal and partial aromatic saturation, then cracking; LP separator vapour to refinery fuel after amine treating; debutaniser, LPG amine wash, a first fractionator and a second at mild vacuum for diesel and the recycled unconverted oil; Figure 2.20 with wash water, HP and LP separators, sour water; Table 2.9 after Meyers 1997: high-pressure hydrocracking 100 to 200 barg, LHSV 0.5 to 2.0, average reactor temperature 340 to 425 degC, hydrogen circulation 650 to 1700 Nm3/m3, conversion 70 to 100 % w/w); section 2.14 and 8.1.3 (a catalytic reformer does not normally make enough hydrogen for a hydrocracker; PSA hydrogen 99.9 to 99.999 % v/v); section 3.13 Table 3.62 p. 192 (hydrocracking VGO with 2 to 3 % S w/w: 260 to 400 Nm3 H2/t; table after Meyers 1997 and VROM 1999); section 3.13.2 p. 195 (Table 3.66 after Sema, Sofres 1991 and VROM 1999: fuel 400 to 1200 MJ/t, electricity 20 to 150 kWh/t, steam produced 30 to 300 kg/t, cooling water 10 to 300 m3/t at 17 K; waste water 50 to 110 l/t with H2S and NH3; catalyst 57.4 t/Mt of feedstock, regenerated off site every one to four years; air emissions named without figures; "hydrocracking is an exothermic process"); section 4.23.5.1 p. 481 (amine treating, per t of H2S removed: 70 to 80 kWh, 1500 to 3000 kg steam, 25 to 35 m3 cooling water at 10 K); section 4.24 p. 543 (sour water stripper: 2 to 3 kWh/t, 100 to 200 kg/t of steam); Table 5.1 p. 587 (reference oxygen 3 % for liquid and gaseous fuels) | read (JRC PDF, text extracted, tables 3.62 and 3.66 checked on the page images, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001, D-002, D-005 to D-012, benchmarks |
| SRC-2 | TotalEnergies, crude oil data sheet Johan Sverdrup (assay 01-Apr-2021, sheet Jul-21) | vacuum distillate 375-565 degC: 30.1 wt% / 28.5 vol% of crude, 931 kg/m3, 1.00 wt% S, 0.17 wt% total N, 517 mg/kg basic N, Conradson carbon 0.5 wt%, aniline point 82 degC, Ni and V 0 mg/kg, pour point 33 degC, UOP K 11.8; no hydrogen or hydrocarbon types; crude TBP vol% at 360 to 580 degC | read (PDF, 2026-12-03); manufacturer literature without guarantee, facts only | D-003, L-1 |
| SRC-3 | ChemE-as-Code core 1.13.0, `cheme process assay` (ADR 0026) | the 375-565 degC cut (TBP from the crude's vol% points, 931 kg/m3) split into eight pseudocomponents, all refused: normal boiling points 661 to 823 K above 616.5 K, molar masses of cuts 4 to 8 448 to 629 g/mol above 300 | run in a scratch repository, 2026-12-03 | D-003, L-1 |
| SRC-4 | UOP LLC (Kalnes, Gates), EP 1326948 A1, Hydrocracking process, Example 1 | Table 1: 80/20 straight-run VGO and coker gas oil, SG 0.928, 351 to 565 degC, 3.01 wt% S, 1256 ppm N; Table 2, base case (conventional single-stage hydrocracker): HP separator 16 MPa, LHSV 2.18 (hydrotreating zone), 0.93 (hydrocracking zone), 0.65 overall, combined feed ratio 1.5, H2/fresh feed 1955 m3/m3, conversion per pass 60 %, total conversion 100 % to a 382 degC end point, 3 gas quench points, maximum reactor temperature rise 30/18 degC (HT/HC); Table 3, base case, wt% on fresh feed at start of run: NH3 0.15, H2S 3.20, C1-C4 3.68, light naphtha C5-C6 6.32, heavy naphtha C7-127 degC 10.38, kerosine 127-288 degC 50.16, diesel 288-382 degC 28.72, C4+ 98.20, C5+ 95.58, chemical hydrogen 2.61 wt% (284 m3/m3) | read (Google Patents text, Tables 1 to 3, 2026-12-03); patent, facts only | D-004, D-005, D-006, benchmarks |
| SRC-5 | UOP LLC, US 6,387,245 B1 | base case (stated as prospective): heavy VGO 2.33 wt% S, HP separator 1960 psig, per pass 65 %, total 90 %; wt% of feed C1-C4 4.46, light naphtha 9.52, heavy naphtha 19.06, kerosene 25.52, diesel 31.55, lube range 10.00, chemical hydrogen 1645 SCFB | read (Google Patents, research session); cross-check only, not independent of SRC-4 (same licensor) | D-005 |
| SRC-6 | Chevron, US 4,313,817 A | the organic nitrogen of the feed brought to 10 ppmw or less before it meets the zeolite (ZSM-5) layer | read (Google Patents, research session); facts only | D-004 |
| SRC-7 | US 9,347,006 B2, Example 2 | a feed of 85 V% VGO and 15 V% demetallised oil, SG 0.918, 2.2 wt% S, 751 ppmw N, 12.02 wt% hydrogen | read (Google Patents, 2026-12-03); facts only | D-003 |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | critical constants, acentric factors (Lee-Kesler where missing: benzonaphthothiophene), ideal-gas heat capacities and formation enthalpies of the components, Peng-Robinson flashes with all kij zero | open-source packages queried 2026-12-03; single values with their source (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py, D-007, D-008, D-010 |
| SRC-9 | IPCC (2006) Guidelines, Vol. 2, chapter 1, Table 1.2, and chapter 2, Table 2.2 | net calorific values: gas/diesel oil 43.0, jet kerosene 44.1, naphtha 44.5, LPG 47.3 TJ/Gg; CH4 1 kg/TJ and N2O 0.1 kg/TJ for gaseous fuels in energy industries | as the library's refining entries and the Tier 1 dataset cite them; facts only | D-010, D-011 |
| SRC-10 | Energetics for US DOE ITP (2007) Energy and Environmental Profile of the U.S. Petroleum Refining Industry | p. 61: hydrocracking at 1200 to 2000 psig; Table 4-4: sour water 2 gal/bbl; Table 4-10 p. 69 (2005, per bbl of oil, an average over licensed technologies including residue hydrocrackers): electricity 38.9, natural gas 32.9, refinery gas 59.0, coke 21.7, oils 4.0, other 2.4, net process energy 158.9 thousand Btu; energy export (mostly 600 psig steam) 71.8; hydrogen 1000 to 3000 scf/bbl, 1500 on average | read (PDF text, 2026-12-03); US government report | benchmarks only |
| SRC-11 | Abella, J.P., Motazedi, K., Bergerson, J.A. (2015) PRELIM v1.0 documentation, University of Calgary | Table 4 p. 31 (per bbl of unit feed, after Gary et al. 2007): gas oil hydrocracker with less than 2000 scf/bbl of make-up hydrogen 106 MJ fuel, 8.0 kWh, 50.0 lb steam; Table 5 p. 34: gas oil hydrocracking 2.41 to 7.22 kg H2/bbl | read (PDF, research session); open documentation, facts only | benchmarks only |
| SRC-12 | Sadighi, S. et al. (2018) Int. J. Technology 9(1), 99-109, doi 10.14716/ijtech.v9i1.44 | an operating VGO hydrocracker: recycle gas 86.3 mol% H2, make-up 96.5 mol%, four beds with hydrogen quench after the first three | read (research session); open access; yields only in figures, not used | D-006 |
| SRC-13 | Core skill `tech-refining-hydroprocessing` (after Parkash 2003 and Gary et al. 2007) | the hydroprocessing line-up (recycle gas loop with an amine absorber and quench, wash water ahead of the air cooler, heater with an oil bypass), per-bed temperature limits tighter for hydrocracking, from the reactor datasheet | read in `.claude/skills/`; the books it cites were not read | D-001, D-008, D-014 |

## D-001 Route and boundary (2026-12-03)

Decided: single-stage hydrocracking of VGO with recycle of the unconverted oil in maximum
middle-distillate operation, the hydrocracker service SRC-1 section 2.13 describes and the Tier 1
entry chose. Fresh VGO, hot recycle oil and treat gas through a feed/effluent exchanger and a
fired charge heater; a pretreat reactor (sulfided NiMo on alumina: HDS, HDN, aromatic saturation)
and a cracking reactor (zeolite with silica-alumina), each with hydrogen quench; the effluent heats
the fractionator feed, the reactor feed and the stripper feed, takes wash water and is cooled in an
air cooler to a cold three-phase HP separator; an amine absorber on the recycle gas, a recycle
compressor, make-up hydrogen by its own three-stage compressor; an LP flash, a steam stripper with
overhead condenser and reflux drum (off-gas, LPG, sour water), a fired fractionator feed heater and
one main fractionator with side strippers (light naphtha, heavy naphtha, kerosene, diesel); the
fractionator bottoms recycled by a pump, less the bleed. The LP gases lose their H2S in an LP amine
absorber, the LPG in an amine wash. Boundary: the unit from the VGO inlet to the products to
storage; the amine regenerator, the sour water stripper and the Claus unit are outside (shared
refinery units, D-010, D-012).

Rejected: once-through hydrocracking (80 to 90 % conversion, SRC-1 2.13: the unconverted oil
becomes a large co-product of another grade); two-stage hydrocracking (for heavy, refractory feeds;
two reactor sections and an interstage separation); mild hydrocracking (moderate pressure, 20 to
70 % conversion, SRC-1 Table 2.9); residue hydroconversion. Within the route, rejected: a hot HP
separator (less heat to air, but a hot flash of heavy surrogates that the Peng-Robinson model
without kij does not represent well; a basic-engineering option, as in hydrotreating-1); a reboiled
debutaniser and a second fractionator at mild vacuum (SRC-1's line-up; one steam stripper and one
fractionator stand for them, L-6).

## D-002 Capacity and operating hours (2026-12-03)

200 t/h of VGO, 1.6 Mt/a in 8000 h, ASSUMED (about 34 000 bbl per stream day at 931 kg/m3, a
mid-size unit; SRC-1 gives no capacity range). The design case is start of run.

## D-003 Feed: Johan Sverdrup vacuum distillate on seven surrogate lumps (2026-12-03)

The feed is the 375-565 degC vacuum distillate of the Johan Sverdrup assay (SRC-2), the cut the
Tier 1 entry and refinery-distillation-1's vacuum unit use: 931 kg/m3, 1.00 wt% S, 0.17 wt% total N
(517 mg/kg basic), UOP K 11.8, Ni and V 0 mg/kg.

Core cannot carry it as pseudocomponents (L-1): its assay characterisation refuses every one of
the cut's eight pseudocomponents (SRC-3), and the flowsheet takes only defined components anyway.
So the VGO is seven defined surrogates (process/materials.yaml); each stands for a family, its
formula sets the hydrogen and the stoichiometry, not the boiling curve:

| lump | surrogate | wt% | basis |
|---|---|---|---|
| paraffins | n-octacosane C28H58 | 22.0 | ASSUMED |
| naphthenes | n-hexadecylcyclohexane C22H44 | 28.0 | ASSUMED |
| monoaromatics | n-hexadecylbenzene C22H38 | 20.0 | ASSUMED, the same skeleton as the naphthene lump |
| di- and polyaromatics | 1-decylnaphthalene C20H28 | 19.91 | the rest |
| sulfides | di-n-decyl sulfide C20H42S | 2.94 | 30 % of the 1.00 wt% S, ASSUMED |
| thiophenic sulfur | benzo[b]naphtho[2,1-d]thiophene C16H10S | 5.12 | 70 % of the S, ASSUMED |
| nitrogen | carbazole C12H9N | 2.03 | all 0.17 wt% N (SRC-2) |

Saturates 50 % and aromatics 50 % with the heteroatom lumps, ASSUMED (the assay gives no types).
The lumps give 12.63 wt% H, recorded; no open source states the hydrogen of this cut, and the
only open VGO figure found is 12.02 wt% for a heavier, sulfur-richer VGO/DMO blend (SRC-7: SG 0.918,
2.2 wt% S), so the feed hydrogen is ASSUMED. It sets the chemical hydrogen together with the
reactions (D-006). The surrogates' boiling points (628 to 726 K) lie inside or just below the cut's
648 to 838 K; n-hexadecylcyclohexane and 1-decylnaphthalene (652 K) boil at the diesel/unconverted
oil cut point: the fractionator splits by lump (D-007), not by volatility.

## D-004 Reactions (2026-12-03)

Two conversion steps (L-2): the pretreat reactor R101 with four reactions and the cracking reactor
R102 with eight (process/reactions.yaml), each lumped and written to product surrogates:

- R101: the sulfide lump to two n-decanes and H2S (2 H2); the thiophenic lump with ring saturation
  and opening to bicyclohexyl, isobutane and H2S (12 H2); carbazole to bicyclohexyl and NH3 (8 H2);
  70 % of the monoaromatics saturated to the naphthene lump (3 H2).
- R102: the paraffin lump to diesel and kerosene, to kerosene and heavy naphtha, and to diesel and
  light ends; the naphthene lump to a diesel naphthene and light naphtha, to heavy naphtha and LPG,
  and to a kerosene naphthene and n-decane; the monoaromatic lump to a diesel alkylbenzene and
  isobutane; the polyaromatic lump with saturation to bicyclohexyl and n-octane.

Conversions per pass, ASSUMED: 99.9 % of the sulfides, 99.5 % of the thiophenic lump and of
carbazole (so that the organic nitrogen into the cracking beds stays near 10 mg/kg, SRC-6: about 6
mg/kg N in the model's R-102 inlet) and 70 % monoaromatic saturation in R101; the eight cracking
conversions are fitted to the yield slate (D-005). The unreacted lumps recycle; the heteroatom
remainders leave with the bleed (76 mg/kg S, 17 mg/kg N in it), so the distillates carry no sulfur
or nitrogen in the model. Not modelled: kinetics, inhibition by H2S, NH3 and organic nitrogen,
catalyst deactivation (L-3).

Heats of reaction from thermo's formation enthalpies (SRC-8), 41 to 106 kJ per mol of H2 (the
cracking reactions 41 to 59).

## D-005 Yield slate and bleed (2026-12-03)

Design basis: UOP's conventional single-stage recycle base case (SRC-4), the one open,
complete and balanced slate found for this route, with its cut points (light naphtha C5-C6, heavy
naphtha C7 to 127 degC, kerosene 127 to 288 degC, diesel 288 to 382 degC). Its feed differs (3.01 wt%
S, 1256 ppm N, a coker gas oil share) and it converts to 100 % at the 382 degC end point. This entry
takes SRC-1's bleed instead: 2.5 % of the fresh feed (the midpoint of "about 2 to 3 %"), held by the
spec `bleed` on the split of SPL103 (4.9 % of the fractionator bottoms), so the overall conversion is
97.5 %, inside SRC-1's "around 97 to 98 %".

The eight cracking conversions (process/reactions.yaml) were fitted with a steady-state model of the
recycle (ideal cuts) to SRC-4's slate scaled to 97.5 % conversion and this feed's H2S and NH3, then
rounded and checked on the flowsheet. Result (per t of fresh feed, scripts/balance.py), against SRC-4
in wt%:

| cut | this model | SRC-4 base case |
|---|---|---|
| C1-C4 (off-gas hydrocarbons and LPG) | 3.65 % (C1-C2 0.56 %) | 3.68 % |
| light naphtha | 5.06 % | 6.32 % |
| heavy naphtha | 10.60 % | 10.38 % |
| kerosene | 50.79 % | 50.16 % |
| diesel | 28.50 % | 28.72 % |
| bleed | 2.50 % | none (100 % conversion) |
| chemical hydrogen | 2.51 % | 2.61 % |

The light naphtha is 1.3 points below SRC-4 (the fractionator and stripper splits carry part of the
C6 lump to the LPG and heavy naphtha); the other cuts lie within 0.7 points. C1-C2 is 0.56 % of the
feed, below SRC-1's "normally less than 1 %" (the Tier 1 entry took the 1 % bound). Combined feed
ratio 1.48 and conversion per pass of the heavy lumps in R-102 62.9 %, against SRC-4's 1.5 and 60 %.
The recycle oil is 57 wt% naphthene lump, 13 % monoaromatic and 16 % polyaromatic lump; the
polyaromatics build up there (18 mol%), which is what the bleed limits. Not modelled: the
products' properties (density, smoke point, cetane, cold flow), which need pseudocomponents (L-1).

## D-006 Hydrogen loop (2026-12-03)

Treat gas 1500 Nm3 of H2 per m3 of fresh feed (feed and both quenches together), ASSUMED inside SRC-1
Table 2.9's 650 to 1700 Nm3/m3 for high-pressure hydrocracking and below SRC-4's 1955 m3/m3; spec
`treat-gas` varies the make-up S24. Make-up: hydrogen-1's PSA product (99.9 mol% H2, 0.1 % N2,
2850 kPa(a), 313 K); SRC-1 (2.14) notes that nitrogen is usually removed from the hydrogen of a very
high-pressure unit such as a hydrocracker, so the 0.1 % N2 of the link is a small deviation, kept.
Loop pressures ASSUMED: compressor discharge 17 500 kPa(a), pretreat inlet 17 000 (inside SRC-1's
100 to 200 barg), cracking outlet 16 500, HP separator 16 000 (SRC-4's 16 MPa), amine absorber
outlet 15 900. Quench: 12 % of the treat gas to R-101 and 30 % to R-102, ASSUMED for the reactor
temperatures of D-008.

No continuous purge: with PSA make-up the light ends leave the loop dissolved in the HP liquid, and
the recycle gas holds 96.0 mol% H2 (SRC-12's operating unit: 86.3 mol% with 96.5 mol% make-up; a purge
line for off-normal operation belongs to the P&ID). The two loops are torn at S21 and S3 and
converge in 3 iterations with the four specs. Recorded: make-up 29.1 kg/t of fresh feed, of
which 28.7 kg is hydrogen (about 320 Nm3/t) and 0.4 kg the nitrogen of hydrogen-1's product; 25.1 kg of
the hydrogen react (279 Nm3/t, 260 Nm3/m3) and 3.6 kg leave dissolved with the 0.4 kg of N2, mostly in
the off-gas.
The chemical hydrogen lies inside SRC-1 Table 3.62's 260 to 400 Nm3/t (stated for feeds of 2 to 3 %
S; this feed has 1.00 %) and near SRC-4's 284 m3/m3; it follows from the reactions on the assumed
feed (D-003, D-004), not from a fit to either.

## D-007 Separations (2026-12-03)

Component splits (`recovery:`) instead of hand-typed outlets, so that propagate carries both loops
(core ADR 0070):

- V-101 cold HP separator at 323 K and 16 000 kPa(a): the light components' shares in the lighter
  phase of a Peng-Robinson flash of the cooled effluent (SRC-8; at this pressure PR labels both
  phases liquid, the lighter is taken as the vapour; scripts/balance.py prints the flash), rounded.
  NH3 to the sour water with 25 % of the H2S as ammonium hydrosulfide (about 0.9 mol H2S per mol
  NH3), ASSUMED; water and the heavy lumps to their own phases.
- V-102 LP flash at 2800 kPa(a) after the isenthalpic letdown (332 K): the same, rounded.
- C-101, C-104 and C-105 amine contactors: 99.5, 99.95 and 99.9 % of the H2S, ASSUMED; the off-gas
  leaves with about 19 ppm(mol) H2S, the LPG with about 5 ppm. The H2S stands for the rich amine
  (L-4).
- C-102 steam stripper at 1050 kPa(a): hydrogen, C1 and H2S overhead as off-gas, C3-C4 condensed
  as LPG (it stays liquid at 1000 kPa and 313 K, its bubble pressure being lower), steam and NH3 as
  sour water, ASSUMED splits. Feed 483 K after E-103, 10 kg/t of MP steam (1400 kPa(a), 523 K).
  It stands for SRC-1's stripper and debutaniser (L-6).
- C-103 main fractionator: splits by cut, about 93 to 97 % of each lump to its cut, ASSUMED; feed
  643 K from F-102, 20 kg/t of MP steam, bottoms 613 K, products to 313 K. It stands for SRC-1's two
  fractionators (L-6).
- Wash water 50 kg/t and stripping steam 30 kg/t, ASSUMED: the sour water is 85 kg/t, inside SRC-1's
  50 to 110 l/t (SRC-10: 2 gal/bbl, about 51 l/t at 931 kg/m3, our arithmetic). Because the wash
  water was chosen with SRC-1's range in view, the sour water is not an independent check.

## D-008 Energy balance (2026-12-03)

scripts/balance.py on the propagated streams, Peng-Robinson without kij and thermo's ideal-gas
data with formation enthalpies (SRC-8), so the reactors' heat release is that of D-004. Free water
(S16, S17, S20, S33, S41) is a phase of its own. ASSUMED: pumps 70 %, compressors 75 % isentropic,
motors 95 %; K-102 three equal stages with intercoolers to 313 K; air cooler fans 1 % of their duty;
ambient air and cooling water 298 K, cooling water back at 315 K (SRC-1 Table 3.66's 17 K); the
fractionator's heat to air down to 333 K, the trim to 313 K on cooling water.

Heat integration: the effluent heats first the fractionator feed (E-104, to 583 K), then the
reactor feed (E-101, to 603 K) and then the stripper feed (E-103, to 483 K); the script checks
every approach (at least 25 K hot end and 10 K cold end; the smallest are 35 K at E-101 and 36 K at
E-103). The charge heater F-101 takes the combined feed from 603 to 643 K, keeping margin for the
end of run (SRC-13: an oil bypass keeps the heater's control authority). The stripper and the
fractionator are adiabatic; the letdown from V-101 to V-102 is isenthalpic (the dissolved hydrogen
warms it from 323 to 332 K). Start of run, no heat losses.

Results (per t of fresh feed): heaters absorb 770 MJ (F-101 246, F-102 524); R-101 643 to 685 K,
R-102 652 to 697 K (average temperatures 391 and 401 degC, inside SRC-1 Table 2.9's 340 to 425 degC;
the per-bed rises of SRC-4, at most 30 and 18 K, need more quench points than the model's two, L-2);
electricity 60.0 kWh (P-101 11.9, P-102 7.2, K-101 6.5, K-102 29.5, fans 5.0); cooling water 23.4
kWh; heat to air 518 kWh (effluent air cooler 169, fractionator 331, K-102 intercoolers 18). Closure:
in and out agree within 100 kW, the split of V-101 (108 kW) being the residual, against about 145 MW
of fired and recovered duties. End-of-run check: with the pretreat inlet 30 K higher and E-101
unchanged, F-101 absorbs 442 MJ/t, 1.8 times the start of run.

## D-009 Fired heaters (2026-12-03)

Fuel taken as methane (natural gas or refinery fuel gas, ASSUMED; the library has no refinery fuel
gas producer), 2.5 mol% O2 in the wet flue gas (specs `air-f101` and `air-f102`, about 3 % dry,
SRC-1 Table 5.1's reference oxygen), flue gas to the stack at 473 K, wall losses 2 % of the fuel's LHV,
ASSUMED. scripts/balance.py solves the fuels S52 and S55 for Q1 and Q6. Recorded: 17.1 kg CH4 per t of
fresh feed, 856 MJ LHV, 47.0 kg CO2/t.

## D-010 Functional unit and multi-functionality (2026-12-03)

Functional unit: 1 kg of diesel (S40). The seven products are co-produced fuels and fuel
feedstocks, so they share the burdens by energy (LHV, hierarchy step 2 of docs/system-model.md
section 2), as the library's other refining entries do: diesel 43.0, kerosene 44.1, naphthas 44.5,
LPG 47.3 MJ/kg (SRC-9 defaults; the surrogates give 43.89, 43.90, 44.74 and 45.10, and 45.69 for the
LPG, as checks), the off-gas 65.65 MJ/kg from its composition (SRC-8, 84.6 mol% H2), the bleed 43.0
(gas/diesel oil, ASSUMED as in Tier 1; its surrogates give 43.39). Shares: diesel 27.3 %, kerosene
49.9 %, heavy naphtha 10.5 %, light naphtha 5.0 %, LPG 3.0 %, off-gas 1.9 %, bleed 2.4 %. Curated in
lci/mappings.yaml `allocation: hydrocracking-1` (rule physical-energy), whose reason is updated for the
split products.

The off-gas is an exported fuel and therefore a co-product (ADR 0042), not a burden-free residue.
The H2S is a residue sent to material recovery: the cut-off exclusion `acid-gas-to-sulfur-recovery`
(lci/mappings.yaml, sulfur-recovery-1 D-010). The sour water goes to wastewater treatment (shared
mapping); its H2S (2.6 kg/t) and NH3 (2.1 kg/t) and the sour water stripper are a cut-off (D-012).

Only the diesel (`product:DSL`, slug diesel) and the bleed (`product:UCO`, slug unconverted-oil, which
no other entry makes) carry inventory keys: kerosene, naphtha, LPG and refinery fuel gas have other
Atlas producers of other grades (straight-run cuts, cracked LPG), and a key would offer this unit
as one of them (as hydrotreating-1 does for its naphtha).

Rejected: mass allocation (the co-products are fuels, step 2 comes first); a functional unit of the
unsplit products (the Tier 1 basis; a user who needs diesel or jet fuel needs the split);
kerosene as the functional unit (it is the larger cut in this maximum-jet slate, but diesel is the
cut every library refinery entry names; both carry their energy share).

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet (lca/lca.yaml): links in the Atlas LCI as the Tier 1
entry had them (VGO to refinery-distillation-1's vacuum unit, hydrogen to hydrogen-1, fuel to
natural gas), steam by mass. Heater CH4 and N2O from SRC-9 Table 2.2 per TJ of fuel (as Tier 1);
heater NOx, SO2 and CO are an emission exclusion, because SRC-1 names them for hydrocracking without
a figure and no other open source was read for them. Catalyst 91.84 t/a (57.4 t/Mt, SRC-1 3.13.2) as
a consumable with its spent catalyst to regeneration (a reported gap, as in Tier 1). Emission
exclusions: heater NOx/SO2/CO, fugitives, vacuum ejector VOC, off-site regeneration, relief and flare.

## D-012 What the energy balance leaves out (2026-12-03)

Against SRC-1 Table 3.66 and the independent cross-checks, and recorded as cut-offs with their
size in lca/lca.yaml, not only here:

| item | model, per t of fresh feed | SRC-1 (Table 3.66, 3.13.2) | cut-off |
|---|---|---|---|
| fuel | 856 MJ | 400 to 1200 MJ | inside; heater-margin-and-losses (start of run, no losses) |
| electricity | 60.0 kWh | 20 to 150 kWh | inside; other-pumps (HP lean amine, wash water, reflux, product pumps) |
| steam produced | none | 30 to 300 kg | steam-export: the heat goes to air (518 kWh/t) |
| steam consumed | 30 kg | not given for the unit | vacuum-fractionator (ejector steam); amine-regeneration, about 12 to 24 kg (26 to 51 MJ) and 0.6 kWh for the 7.96 kg of H2S (REF BREF 4.23.5.1: 1500 to 3000 kg steam and 70 to 80 kWh per t of H2S); sour-water-stripping, about 8.5 to 17 kg (18 to 36 MJ) and 0.2 kWh for the 85 kg of sour water (REF BREF 4.24: 100 to 200 kg steam and 2 to 3 kWh per t); our arithmetic, 2.14 MJ/kg of condensing heat at 140 degC (thermo 0.6.1) |
| cooling water | 23.4 kWh (1.2 m3 at 17 K) | 10 to 300 m3 at 17 K | below: the model rejects most heat to air; with the air cooling, 541 kWh/t (27 m3/t at 17 K, our arithmetic) |
| hydrogen, chemical | 279 Nm3 | 260 to 400 Nm3 | inside |
| sour water | 85 kg | 50 to 110 l | inside (not independent, D-007) |

Independent cross-checks (per bbl, so not bound; at 931 kg/m3, 0.1480 t/bbl, our arithmetic): SRC-10
Table 4-10, 120.0 thousand Btu of fuels (855 MJ/t) and 38.9 thousand Btu of electricity (77 kWh/t),
with 71.8 thousand Btu of steam exported; SRC-11 Table 4 for under 2000 scf/bbl of make-up hydrogen
(this unit: about 1800 scf/bbl), 106 MJ of fuel (716 MJ/t), 8.0 kWh (54 kWh/t) and 50.0 lb of steam
(153 kg/t). The model's fuel and electricity lie between them; the missing steam export is the
largest gap and would lower the products' burden.

## D-013 Tier 1 to Tier 2 (2026-12-03)

The Tier 1 dataset `hydrocracking-vgo-single-stage-recycle` is removed (the same products, now split;
its sources stay in the source register: SRC-1 Tables 3.62 and 3.66 and section 3.13.2, SRC-2, SRC-9).
Per t of fresh feed, Tier 1 (per t of product, converted at 1.017 t of feed per t) to Tier 2:
chemical hydrogen 29.7 kg (the Table 3.62 midpoint) to 25.1 kg, plus 3.6 kg of make-up hydrogen lost
dissolved (Tier 1 counted none); fuel 800 MJ (the Table 3.66 midpoint) to 856 MJ; electricity 85 to
60 kWh; sour water 80 to 85 kg; C1-C2 gas 10 kg (the 1 % bound) to 5.6 kg in a hydrogen-rich off-gas
of 13 kg; bleed 25 kg unchanged; H2S 10.9 kg all to sulfur recovery to 8.0 kg by amine and 2.6 kg in
the sour water; heater CO2 43.9 to 47.0 kg; products unsplit to five cuts; allocation by energy
among three to seven products. The Tier 1 feed formula's 12.7 wt% H (ASSUMED) becomes 12.63 wt% from
the lumps.

## D-014 Hazards and operability (2026-12-03)

For the HAZOP of the next stage, not a safety assessment:

- **Hydrogen at 16 to 17.5 MPa and up to 700 K**: leaks ignite easily and may self-ignite; the
  reactor loop steels are set against high-temperature hydrogen attack (HTHA) and hydrogen
  embrittlement (basic engineering, against the Nelson curves of API 941); hot-wall reactors and the
  hot effluent exchangers are the critical items. The recycle gas is 96 mol% H2, the sweet off-gas 85.
- **Temperature runaway in the cracking beds**: hydrocracking is exothermic (SRC-1), and the
  cracking rate rises steeply with temperature, so a hot spot can accelerate itself. The layers to
  examine: hydrogen quench between the beds on each bed inlet temperature (the model has two quench
  points; SRC-4's base case three, with per-bed rises of at most 30 and 18 K), bed temperature
  monitoring at several positions, heater trip on high reactor temperature, cutting the feed, and
  emergency depressuring of the loop to the flare at a rate set to stop the reactions (the per-bed
  limits and the depressuring rate come from the reactor datasheet and the licensor; SRC-13 says
  the hydrocracking limits are tighter than hydrotreating's). Depressuring itself cools and must
  respect the steels' minimum temperature.
- **H2S**: the HP gas carries 0.25 mol% before C-101 and the stripper off-gas 12 mol% before C-104;
  both are acutely toxic at far lower concentrations, so these lines, the reflux drum, the sour LPG
  and the sour water are toxic-release sources, and no H2S-bearing stream may be vented. Sour water
  and rich amine release H2S on flashing.
- **HP/LP interface**: loss of level in V-101 sends 16 MPa gas into V-102 and the stripper (a
  sixfold pressure ratio); the LP side's relief must take the gas blow-by, a governing case.
- **Ammonium salts**: NH4HS (2.1 kg/t of NH3 with the H2S) fouls and corrodes the effluent air cooler;
  the wash water must not fully evaporate at the injection point.
- **Fired heaters**: tube rupture with hydrogen-rich feed (F-101), firebox explosion on relight
  (burner management); coking of the fractionator feed at low flow (F-102).
- **Catalyst handling**: sulfided catalyst and iron sulfide scale are pyrophoric in air; unloading
  under nitrogen; the reactors opened only inerted; nickel compounds in the spent catalyst.

## Method and dependency table

| value | from | depends on |
|---|---|---|
| every flow and composition but the feeds' | `cheme process propagate --fill` (four specs, two tears, two conversion steps, seven component splits) | the conversions, the splits, the specs, the feed composition |
| the splits of V-101 and V-102 | rounded from scripts/balance.py's flash check | the propagated inlet; rerun when the reactions change |
| the cracking conversions | a steady-state fit to SRC-4's slate (D-005), then rounded | the feed lumps, the bleed |
| S2 to S6, S9 to S14, S16, S23, S25 to S28, S34, S59 temperatures; Q1 to Q10; P1 to P6; S52 and S55 flows | scripts/balance.py | the propagated streams (rerun the script, write its values, propagate again for the air and flue gas) |
| the energy shares of lca/lca.yaml | lca/lca.yaml properties | IPCC defaults, S46's composition |

## Core features used (core 1.13.0)

Design specifications on a feed flow with a ratio and a mole fraction as targets and one on a
splitter fraction (the bleed) (ADR 0070), two tears solved with them (Broyden), two conversion steps
with twelve lumped reactions, component separators with `recovery:` and several outlets,
`emission_estimates` per t of a stream, a catalyst consumable with its disposal, energy allocation
with per-product properties, the assay characterisation (to find its limit).

## Core limits hit (each a candidate core issue)

- **L-1: no petroleum fraction in a flowsheet.** `cheme process assay` refuses every pseudocomponent
  of the VGO cut (661 to 823 K, up to 629 g/mol; SRC-3), and pseudocomponents are not accepted by the
  flowsheet, the property packages or the simulation; the feed is seven and the products eleven
  defined surrogates (D-003). Commented on core#44 with this case (no new issue).
- **L-2: one conversion step per reactor, no bed-by-bed quench.** The two reactors with two quench
  feeds stand for SRC-4's three quench points; the overall balance is the same, the per-bed
  temperatures are not computed. A workaround inside the entry, no issue.
- **L-3: no kinetics for the lumps.** The cracking conversions are fitted to a published slate (D-005)
  with an external steady-state model; a design specification cannot vary a reaction's conversion for
  a product yield (as hydrotreating-1 commented on core#401). No new issue.
- **L-4: no amine absorber model.** The contactors are H2S splits; the amine circulation and
  regeneration are outside (cut-off). Modelling choice of the concept stage, no issue.
- **L-5: no enthalpies and adiabatic temperatures for this mixture in core.** No property package
  covers the hydrocarbon surrogates with hydrogen; the temperatures, duties, powers and the heater
  fuels come from scripts/balance.py (core#399, core#409, core#411, as hydrotreating-1 recorded).
  No new issue.
- **L-6: no rigorous column.** The stripper and the main fractionator are component splits by cut with
  an adiabatic energy balance; the BREF's debutaniser and second (vacuum) fractionator are folded
  into them. Modelling choice of the concept stage, no issue.

## Open inputs

- An open yield slate for a VGO of this sulfur and nitrogen, ideally at 97 to 98 % conversion, and
  kinetics for the lumps; the hydrocarbon types and hydrogen of this VGO.
- Steam generation from the effluent and fractionator heat, and its allocation (cut-off
  steam-export).
- A design amine circulation and regenerator duty for this unit (the cut-off is sized from the REF
  BREF's range per t of H2S); the HP lean amine pump; the sour water stripper's own balance.
- Heater NOx, SO2 and CO per t of feed for hydrocracking from an open source.
- Product properties beyond sulfur need a pseudocomponent model (L-1).
