# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Gas oil hydrodesulfurisation to ultra-low-sulfur diesel (ULSD) in a fixed-bed CoMo hydrotreater,
a continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved
by core, energy balance, equipment list and a preliminary gate-to-gate LCI. Out of scope here:
P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 31ba5464 with the core pin v1.13.0, and the Tier 1
entry of this folder (`process.yaml`, `README.md`, a hand-written dataset
`gas-oil-hydrodesulfurisation` per t of ULSD from the REF BREF's utility midpoints, Tian et al.'s
make-up hydrogen and two model formulas, C470H848S and C470H897). This change keeps the entry's
id, coverage rank (30), family and route, replaces the Tier 1 dataset by the one generated from
the flowsheet (D-013), and takes the H2S to the cut-off exclusion that sulfur-recovery-1 (open
PR #630, its D-010) introduces. Templates: `sulfur-recovery-1` on PR #630 (balance-output script,
conversion steps, design specifications, energy allocation by curated rule) and
`propylene-oxide-1` (an upgrade in place). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Barthe, P., Chaugny, M., Roudier, S., Delgado Sancho, L. (2015) Best Available Techniques (BAT) Reference Document for the Refining of Mineral Oil and Gas (REF BREF), EUR 27140 EN, doi 10.2791/010758 | section 2.13 (distillate HDS: reactor 40 to 70 barg and 330 to 390 degC, wash water injected into the effluent for nitrogen-rich feeds, ammonium salts removed by the water wash, stripper overhead to sour water and a light hydrocarbon phase sent to the crude unit or naphtha hydrotreater, distillate dried to 50 ppm water by a vacuum column or coalescer and sieve; deep HDS limited by 4,6-dimethyldibenzothiophene; hydrofining at about 45 bar to 8 ppm; Figure 2.19 the scheme with HP/LP separators, stripper and drier; Table 2.5 ULSD revamp examples with recycle gas amine scrubbers and 75 to 91.3 mol% H2 purity; Table 2.6 partial pressures of 46 to 58 kg/cm2 for 30 to 10 ppm; Table 2.8 H2/HC 170 Nm3/m3 for light and 337 Nm3/m3 for heavy gas oil, LHSV 1.0 to 5.0 and 0.75 to 3.0, 300 to 400 and 350 to 425 degC); section 3.13.1 (H2 0.3 % on feed typical for distillates; Table 3.63, distillate processed: fuel 300 to 500 MJ/t, electricity 10 to 20 kWh/t, steam consumed 60 to 150 kg/t, cooling water 2 to 3 m3/t at 10 K, wash water 30 to 40 kg/t, H2 1 to 15 kg/t; Table 3.64 CoO/MoO3/Al2O3, 1 year, 46 t/Mt; Table 3.65 the middle-distillate units of OMV Schwechat, 1 780 000 t/yr, 135.8 GWh/yr of fuel, 0.005/0.019/0/15 kg/t SO2/NOx/CO/CO2, and TOTAL Mitteldeutschland, 3 000 000 t/yr, 205.9 GWh/yr, 0.002/0.007/0.007/13 kg/t; waste water 30 to 55 l/t; spent catalyst back to the suppliers) | read (JRC PDF, text extracted, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-011, benchmarks |
| SRC-2 | TotalEnergies, crude oil data sheet Johan Sverdrup (assay 01-Apr-2021, sheet Jul-21) | TBP curve (wt% and vol% distilled at 220 to 380 degC: 26.2, 29.3, 32.7, 36.3, 40.3, 44.5, 48.5, 52.1, 55.0 vol% at 220, 240, ... 380 degC); gas oil 230-375 degC: yield 26.5 wt% / 26.6 vol%, 877 kg/m3 at 15 degC, 0.49 wt% S, aniline point 61 degC, cetane index 45.0, UOP K 11.5; the 175-400 and 230-400 degC cuts 0.44 and 0.54 wt% S; crude total nitrogen 0.17 wt% (no gas oil nitrogen given) | read (PDF, text extracted, 2026-12-03); manufacturer literature without guarantee, facts only | D-003 |
| SRC-3 | ChemE-as-Code core 1.13.0, `cheme process assay` and docs/framework/assay.md (ADR 0026) | characterisation refused outside normal boiling points of 80 to 650 degF (299.8 to 616.5 K) and molar masses of 70 to 300 g/mol; pseudocomponents not accepted by the flowsheet or the simulation | run on the SRC-2 cut, 2026-12-03 | D-003, L-1 |
| SRC-4 | Abella, J.P., Motazedi, K., Bergerson, J.A. (2015) PRELIM v1.0 documentation, University of Calgary | section 4.2.4.2 (hydrotreater fuel gas taken as 0.2 wt% of the liquid feed, after Parkash 2003, with 22 wt% H); Table 8 (hydrotreated diesel 40 API / 825 kg/m3, 11 ppm S, 13.8 wt% H; the text of 4.2.4.2 says 12.8 wt%); Table 4 (hydrotreating with 150 to 400 scf/bbl of make-up H2: 158 MJ/bbl fuel, 3.0 kWh/bbl, 8.0 lb/bbl steam, after Gary et al. 2007); Table 5 (diesel hydrotreating 0.120 to 0.963 kg H2/bbl, 34.8 to 158 MJ/bbl fuel gas) | read (PDF, text extracted, 2026-12-03); open documentation, facts only | D-005, benchmarks |
| SRC-5 | Tian, R., Xu, W., Li, Y., Tian, J., Wu, L. (2022) Processes 10, 2055, doi 10.3390/pr10102055 (CC BY 4.0) | Tables 2 to 4 as the Tier 1 entry and benchmarks/refining.yaml record them (make-up H2 33,443 Nm3/h, 380.9 t/h of feed, three main drives 7104 kW) | not re-read: the publisher's site refused access on 2026-12-03; figures as recorded on 2026-11-05 | benchmarks only |
| SRC-6 | Miki, Y., Sugimoto, Y., Tanaka, M., Wu, Z. (2002) J. Japan Petroleum Institute 45(2), 117-122, doi 10.1627/jpi.45.117 | abstract: a straight-run gas oil of about 12 000 ppm S holds 4000 ppm of total dibenzothiophenes | abstract read (J-STAGE, 2026-12-03); facts only | D-003 |
| SRC-7 | US 8,741,127 B2, Table 1 | light and heavy gas oils of Arabian Light: nitrogen 42 and 225 ppmw, hydrogen 13.07 and 12.62 wt% | read (Google Patents, 2026-12-03); patent, facts only | D-003 |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | critical constants, acentric factors (Lee-Kesler where missing: 2-propylbenzothiophene), ideal-gas heat capacities and formation enthalpies of the components, Peng-Robinson flashes with all kij zero, combustion LHVs | open-source packages queried 2026-12-03; single values with their source (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py, D-007, D-008, D-010 |
| SRC-9 | IPCC (2006) Guidelines, Vol. 2, chapter 1, Table 1.2 | net calorific values: gas/diesel oil 43.0 TJ/Gg, naphtha 44.5 TJ/Gg | as the library's refining entries cite them; facts only | D-010 |
| SRC-10 | Parkash, S. (2003) Refining Processes Handbook, Elsevier; Gary, J.H., Handwerk, G.E., Kaiser, M.J. (2007) Petroleum Refining, 5th ed. | through core's `tech-refining-hydroprocessing` skill (heater keeps control authority with an oil bypass; quench sized on the heat released per hydrogen consumed) and SRC-4 | not read (licensed); named as the skill and PRELIM cite them | D-006, D-008 |

## D-001 Route and boundary (2026-12-03)

Decided: the distillate hydrodesulfuriser of SRC-1 section 2.13 and Figure 2.19, as the Tier 1
entry chose: feed with treat gas through a feed/effluent exchanger and a fired heater, a
downflow fixed-bed reactor of sulfided CoMo/alumina in trickle flow with two beds and recycle-gas
quench, effluent cooling with wash water, a cold three-phase HP separator, an amine absorber on
the recycle gas, a recycle compressor, make-up hydrogen by its own compressor, an LP flash, a
steam stripper with overhead condenser and reflux drum (off-gas, wild naphtha, sour water), a
vacuum drier and the product cooler. The LP gases lose their H2S in an LP amine absorber and go
to the fuel gas header. Boundary: the unit from the gas oil inlet to the ULSD to storage; the
amine regenerator, the sour water stripper and the Claus unit are outside (shared refinery
units, D-010, D-012).

Rejected: a hot HP separator scheme (hot liquid straight to the stripper; less heat lost to air,
but one more flash on surrogates whose hot-flash behaviour the PR model without kij does not
represent well; a basic-engineering option); NiMo catalyst (more hydrogenation and HDN, for
cracked feeds and aromatics specifications; not needed for straight-run gas oil to 10 mg/kg);
two-stage deep HDS with a noble-metal second stage; once-through hydrogen without a recycle
compressor (a light-cut variant); non-hydrogen desulfurisation (adsorption, oxidation; SRC-1
Table 2.7 lists them mostly for naphtha or at pilot stage).

## D-002 Capacity and operating hours (2026-12-03)

187.5 t/h of gas oil, 1.5 Mt/a in 8000 h, ASSUMED: between the REF BREF's two middle-distillate
units of 1.78 and 3.0 Mt/yr (SRC-1 Table 3.65). The design case is start of run (fresh catalyst,
reactor inlet 340 degC).

## D-003 Feed: Johan Sverdrup gas oil on eight surrogate lumps (2026-12-03)

The feed is the 230-375 degC cut of the Johan Sverdrup assay (SRC-2), the cut the Tier 1 entry
and refinery-distillation-1 use: 0.49 wt% S, 877 kg/m3, UOP K 11.5.

Core cannot carry it as pseudocomponents (L-1): its assay characterisation refuses the cut
(SRC-3: the two heaviest of eight cuts have normal boiling points of 617.7 and 637 K and the
heaviest a molar mass of 306.8 g/mol, outside the fitted range), and the flowsheet takes only
defined components anyway. Its 230-335 degC part is characterised: C/H weight ratios of 6.72 to
6.85, about 12.8 wt% H.

So the gas oil is eight defined surrogates (process/materials.yaml). Each stands for a family;
its formula sets the hydrogen and the stoichiometry, not the boiling curve:

| lump | surrogate | wt% | basis |
|---|---|---|---|
| paraffins | n-hexadecane | 33.08 | ASSUMED equal to the naphthenes |
| naphthenes | bicyclohexyl | 33.08 | ASSUMED |
| monoaromatics | n-decylbenzene | 20.60 | ASSUMED twice the diaromatics by mass |
| diaromatics | 1-methylnaphthalene | 10.30 | fitted: the four lumps give 12.8 wt% H overall |
| benzothiophenes, sulfides, thiols | 2-propylbenzothiophene | 1.80 | two thirds of the 0.49 wt% S (SRC-6: a third in dibenzothiophenes) |
| dibenzothiophenes without 4,6-substitution | dibenzothiophene | 0.65 | the rest of the dibenzothiophene third |
| 4,6-substituted (refractory) | 4,6-dimethyldibenzothiophene | 0.33 | 500 mg/kg S, ASSUMED |
| nitrogen | carbazole | 0.16 | 130 mg/kg N, ASSUMED between SRC-7's 42 and 225 ppmw; SRC-2 gives no gas oil nitrogen |

The hydrogen target of 12.8 wt% is ASSUMED for the whole cut from core's characterisation of its
lighter part (SRC-3); SRC-7's light and heavy gas oils have 13.07 and 12.62 wt%. Total
aromatics (with the sulfur and nitrogen lumps) come to about 34 wt%. The surrogates' boiling
points (480 to 628 K) roughly span the cut; their densities are not used (thermo's estimates
for them scatter by more than 10 %). Recorded: S 0.490 wt% and N 130 mg/kg, from the
compositions.

## D-004 Reactions and conversions (2026-12-03)

One conversion step (R101) with eight reactions (process/reactions.yaml): the three sulfur lumps
to their hydrocarbons and H2S (benzothiophene lump with 3 H2, the dibenzothiophenes by direct
desulfurisation with 2 H2), carbazole to cyclohexylbenzene and NH3 (5 H2), one ring of the
diaromatics saturated (2 H2), and three lumped cracking reactions (D-005).

Conversions, ASSUMED: 99.98 % of the benzothiophene lump, 99.9 % of dibenzothiophene and 98.4 % of
4,6-dimethyldibenzothiophene, so that the ULSD carries 9.9 mg/kg S, nearly all of it as the
refractory lump, as SRC-1 says sets the depth of deep HDS; 90 % of the carbazole (13 mg/kg N
left); 60 % of the diaromatics saturated. No open source for these conversions on this feed was
found; the diaromatic saturation sets most of the chemical hydrogen (60 % of it). Not modelled:
the hydrogenation route of 4,6-DMDBT, monoaromatic saturation, olefins (a straight-run feed
has few), inhibition by H2S and nitrogen, catalyst deactivation (L-3).

Heats of reaction from thermo's formation enthalpies (SRC-8); the reactor's adiabatic rise is
13 K with 10 % of the treat gas as quench (D-008). Recorded: chemical hydrogen 2.82 kg/t of feed.

## D-005 Light ends and wild naphtha (2026-12-03)

Three lumped cracking reactions of the paraffin lump give C1-C4 of 0.2 wt% of the feed, the
hydrocarbon fuel gas PRELIM takes for hydrotreaters (SRC-4, after Parkash 2003), and about 1 wt%
of naphtha-range n-heptane and n-nonane (ASSUMED; no open yield found). Recorded: 10.2 kg/t of
wild naphtha (with some pentylbenzene and butane) and 2.66 kg/t of off-gas (87.6 mol% H2).

## D-006 Hydrogen loop (2026-12-03)

Treat gas 250 Nm3 H2 per m3 of oil (feed and quench together), ASSUMED between SRC-1 Table 2.8's
170 (light gas oil) and 337 Nm3/m3 (heavy gas oil); spec `treat-gas` varies the make-up S22.
Make-up: hydrogen-1's PSA product (99.9 mol% H2, 0.1 % N2, 2850 kPa(a), 313 K). Loop pressures
ASSUMED: compressor discharge 7000 kPa(a), reactor inlet 6500 (inside SRC-1's 40 to 70 barg),
HP separator 5800, amine absorber outlet 5700. Quench 10 % of the treat gas, ASSUMED.

No continuous purge: with PSA make-up the light ends leave the loop dissolved in the HP liquid,
and the recycle gas holds 98.8 mol% H2 (higher than the 75 to 91.3 % of SRC-1's revamp
examples, which take reformer hydrogen; a purge line for off-normal operation belongs to the
P&ID). A purity specification with a purge was tried first and needed a negative purge, so it
was dropped. The loop is torn at S17 and converges in 4 iterations. Recorded: make-up 3.55 kg/t
of feed, of which 2.82 kg react and 0.73 kg leave dissolved, mostly in the off-gas.

## D-007 Separations (2026-12-03)

Component splits (`recovery:`) instead of hand-typed outlets, so that propagate carries the
loop (core ADR 0070):

- V-101 cold HP separator at 323 K and 5800 kPa(a), and V-102 LP flash at 323 K and 1500
  kPa(a): the light components' vapour shares of a Peng-Robinson flash of the inlet (SRC-8;
  scripts/balance.py prints the flash as a check), rounded. NH3 to the sour water with 5 % of the
  H2S as ammonium hydrosulfide, ASSUMED; water and the gas oil lumps to their own phases.
- C-101 and C-103 amine absorbers: 99.5 % and 99.95 % of the H2S, ASSUMED; the off-gas leaves
  with about 90 ppm(mol) H2S. The H2S stands for the rich amine (L-4).
- C-102 steam stripper with its condenser and reflux drum: light gases and 97 % of the H2S
  overhead, the naphtha-range lumps to wild naphtha, the steam to sour water, ASSUMED. Feed 503 K
  (230 degC), 12 kg/t of MP steam (1000 kPa(a), 523 K), ASSUMED so that wash water (35 kg/t,
  SRC-1 Table 3.63 midpoint), stripping and ejector steam give 52 kg/t of sour water, inside
  SRC-1's 30 to 55 l/t.
- V-104 vacuum drier at 20 kPa(a) with 5 kg/t of ejector steam: 99 % of the dissolved water off,
  so the ULSD carries 52 mg/kg (SRC-1: 50 ppm).

## D-008 Energy balance (2026-12-03)

scripts/balance.py on the propagated streams, Peng-Robinson without kij and thermo's ideal-gas
data with formation enthalpies (SRC-8), so the reactor's heat release is that of D-004. Free
water (S12, S13) is a phase of its own (the vapour-liquid flash would dissolve it in the oil).
ASSUMED: pump 70 %, compressors 75 % isentropic, motors 95 %; air cooler fans 1 % of their duty;
K-102 two stages with an intercooler to 313 K; ambient air and cooling water 298 K (cooling water
returns at 308 K, a 10 K rise as in SRC-1 Table 3.63).

Heat integration: the effluent heats first the stripper feed (E-103, to 503 K) and then the
reactor feed (E-101); the dried ULSD preheats the stripper feed (E-106, to 487 K) and is cooled
to 353 K, then on cooling water to 313 K. E-101's cold outlet is ASSUMED at 573 K (300 degC) so
that the fired heater keeps 40 K at start of run and the margin to raise the reactor inlet
towards SRC-1's 390 degC as the catalyst ages (the oil bypass of SRC-10); the script checks the
hot-end approach (at least 25 K, it is 44 K). The stripper is adiabatic with its overhead at its
dew point (410 K). Start of run, no heat losses.

Results (per t of feed): heater 157 MJ absorbed (8.2 MW), E-101 35.4 MW, reactor 613 to 626 K;
electricity 8.5 kWh (charge pump 3.7, recycle compressor 2.5, make-up compressor 1.7, fans
0.6); cooling water 30.3 kWh; air 61.8 kWh. Closure: in and out agree within 231 kW, the
throttling of the HP liquid to the LP drum at constant temperature (about 275 kW) being the main
residual. End-of-run check: with the reactor inlet at 663 K and E-101 unchanged the heater
absorbs 385 MJ/t, about 2.5 times the start of run.

## D-009 Fired heater (2026-12-03)

Fuel taken as methane (natural gas or refinery fuel gas, ASSUMED; the library has no refinery
fuel gas producer), 2.5 mol% O2 in the wet flue gas (spec `air`, about 3 % dry, SRC-1's
reference oxygen), flue gas to the stack at 473 K, wall losses 2 % of the fuel's LHV, ASSUMED.
scripts/balance.py solves the fuel (S43) for Q1. Recorded: 3.49 kg CH4 per t of feed, 174 MJ
LHV, 9.6 kg CO2/t.

## D-010 Functional unit and multi-functionality (2026-12-03)

Functional unit: 1 kg of stabilised, dried ULSD (S36). The wild naphtha and the off-gas are
co-produced fuels and fuel feedstocks, so they share the burdens by energy (LHV, hierarchy step
2 of docs/system-model.md section 2), as the library's other refining entries do: ULSD 43.0 and
naphtha 44.5 MJ/kg (SRC-9; the surrogates give 43.08 and 44.56 as a check), off-gas 64.36 MJ/kg
from its composition (SRC-8, H2S not counted). Shares: ULSD 98.6 %, naphtha 1.1 %, off-gas 0.4 %.
Curated in lci/mappings.yaml `allocation: hydrotreating-1` (rule physical-energy).

The H2S is a residue sent to material recovery: it goes to the cut-off exclusion
`acid-gas-to-sulfur-recovery` that sulfur-recovery-1 introduces (PR #630, its D-010, an open
maintainer decision). This PR carries the same three blocks of lci/mappings.yaml as #630 (the
exclusion, its substitution credit and proxy), word for word, so that either PR can merge first.
The sour water goes to wastewater treatment (shared mapping).

Rejected: mass allocation (the co-products are fuels, step 2 comes first); treating the off-gas
as a burden-free fuel gas residue (an exported fuel is a co-product, ADR 0042 and
docs/system-model.md section 3).

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet (lca/lca.yaml): links in the Atlas LCI as the Tier
1 entry had them (gas oil to refinery-distillation-1, hydrogen to hydrogen-1, steam by mass, fuel
to natural gas). Heater NOx, SO2 and CO from SRC-1 Table 3.65 per t of feed (midpoints of the two
units, as Tier 1). Catalyst 69 t/a (46 t/Mt, SRC-1 Table 3.64) as a consumable with its spent
catalyst to regeneration. Emission exclusions: fugitives, off-site regeneration, relief and
flare. The gaps of the energy balance are cut-offs in lca/lca.yaml (D-012).

Revised 2026-12-12 (library catalyst proxies): the catalyst links, in the Atlas build, the shared
estimate proxy cobalt-molybdenum-catalyst (ADR 0039): 14 wt% MoO3 and 3.5 wt% CoO, the midpoints
of the 12-16 and 2-5 wt% that US 4,097,413 A (Union Oil, 1978) gives for virtually all commercial
CoMo-alumina catalysts (ASSUMED), the rest alumina from alumina-1, the support counted (MoO3 and
cobalt oxide names confirmed in ecoinvent's public correspondence file v3.10.1 - v3.11). Not
counted: the impregnation, forming and calcination, and the spent catalyst's regeneration or
metal reclamation (still a gap).

## D-012 What the energy balance leaves out (2026-12-03)

Against SRC-1 Table 3.63 for distillates the model is low on three utilities, and lca/lca.yaml
records each gap as a cut-off with its size, not only this text:

| utility | model, per t of feed | SRC-1 Table 3.63 | cut-off |
|---|---|---|---|
| fuel | 174 MJ | 300 to 500 MJ | heater-margin-and-losses: start of run, no losses; end of run 385 MJ/t absorbed |
| electricity | 8.5 kWh | 10 to 20 kWh | hp-lean-amine-pump: HP lean amine, wash water, product, naphtha and sour water pumps, instruments |
| steam | 17 kg | 60 to 150 kg | other-steam, amine-regeneration: tracing, amine regenerator, sour water stripper |
| cooling water | 30.3 kWh | 2 to 3 m3 at 10 K (23 to 35 kWh) | inside |
| wash water | 35 kg | 30 to 40 kg | inside |
| hydrogen | 3.55 kg | 1 to 15 kg (0.3 % typical) | inside |

## D-013 Tier 1 to Tier 2 (2026-12-03)

The Tier 1 dataset `gas-oil-hydrodesulfurisation` is removed (the same product; its sources stay
in the source register: SRC-1 Tables 3.63 to 3.65, SRC-2, SRC-4 Table 8, SRC-5, SRC-9). Per t of
feed, Tier 1 to Tier 2: make-up hydrogen 7.87 kg (one operating unit with a harder feed) to
3.55 kg (the reactions on the surrogate feed and the solution losses); fuel 400 MJ (the Table 3.63
midpoint) to 174 MJ (start-of-run balance); electricity 15 to 8.5 kWh; steam 105 to 17 kg; cooling
water 29 to 30.3 kWh; heater CO2 21.9 to 9.6 kg; H2S 5.2 kg per t of product to 4.9 kg per t of
feed; liquid yield 100 % by carbon to 98.5 % ULSD with 1.0 % wild naphtha and 0.27 % off-gas (they
were TODO exclusions); allocation none to energy. The product formula's 13.8 wt% H (PRELIM's
hydrotreated diesel) becomes 13.05 wt% from the reactions: the model saturates less than PRELIM
assumes.

## D-014 Hazards and operability (2026-12-03)

For the HAZOP of the next stage, not a safety assessment:

- **Hydrogen at 6 to 7 MPa and up to 630 K**: leaks ignite easily; high-temperature hydrogen
  attack and hydrogen embrittlement set the steels of the reactor loop (basic engineering, against
  the Nelson curves of API 941). The sweet off-gas is 88 mol% H2.
- **H2S**: the recycle gas carries about 0.6 mol% before C-101, and the stripper off-gas about
  36 mol% before C-103; both are acutely toxic at far lower concentrations, so these lines,
  the reflux drum and the sour water are toxic-release sources, and the off-gas must not be
  vented. Sour water and rich amine release H2S on flashing.
- **Reactor temperature**: the reactions are exothermic; the design rise is 13 K, but loss of
  quench, a feed with more cracked stock or hot spots raise it. The per-bed limit comes from the
  reactor datasheet; quench, heater trip and depressuring to the flare are the layers to
  examine (core skill tech-refining-hydroprocessing).
- **HP/LP interface**: loss of level in V-101 sends HP gas into V-102 and the stripper; the LP
  side's relief must take the gas blow-by, a classic sizing case for this unit.
- **Ammonium salts**: NH4HS and NH4Cl foul and corrode the effluent air cooler; the wash water
  must not fully evaporate at the injection point (SRC-1).
- **Fired heater**: tube rupture with hydrogen-rich feed, firebox explosion on relight (burner
  management); coking at low flow.
- **Catalyst handling**: sulfided catalyst and iron sulfide scale are pyrophoric when exposed to
  air; unloading under nitrogen or wet; the reactor opened only inerted.
- **Vacuum drier**: air ingress into the vacuum system with hydrocarbon vapour; the ejector
  off-gas goes to a closed system (open input).

## Method and dependency table

| value | from | depends on |
|---|---|---|
| every flow and composition but the feeds' and S11, S28, S33 | `cheme process propagate --fill` (two specs, one tear, a conversion step, seven component splits) | the conversions, the splits, the specs, the feed composition |
| the splits of V-101 and V-102 | rounded from scripts/balance.py's flash check | the propagated inlet; rerun once when the reactions change |
| S2 to S4, S7 to S10, S12, S21, S23, S24, S32, S35, S46 temperatures; Q1 to Q8; P1 to P4; S43 flow | scripts/balance.py | the propagated streams (rerun the script, write its values, propagate again for S44 and S45) |
| the energy shares of lca/lca.yaml | lca/lca.yaml properties | IPCC defaults, S38's composition |

## Core features used (core 1.13.0)

Design specifications on a feed flow with a ratio and a mole fraction as targets (ADR 0070), a
tear solved with them (Newton-Broyden), a conversion step with eight reactions, component
separators with `recovery:` and several outlets, `emission_estimates` per t of a stream, a
catalyst consumable with its disposal, energy allocation with per-product properties, the
assay characterisation (to find its limit).

## Core limits hit (each a candidate core issue)

- **L-1: no petroleum fraction in a flowsheet.** `cheme process assay` refuses the gas oil cut
  above 616.5 K and 300 g/mol, and pseudocomponents are not accepted by the flowsheet, the
  property packages or the simulation; the feed is eight defined surrogates (D-003). Commented on
  core#44 with this case.
- **L-2: one conversion step for a two-bed reactor with quench.** A bed-by-bed model would need
  the quench as a feed between two steps with split conversions; the overall balance is the same.
  A workaround inside the entry, no issue.
- **L-3: no kinetics for the lumps.** The conversions are set for the product sulfur (D-004); a
  design specification cannot vary a reaction's conversion for a product purity (the analogue of
  core#401 for separators). Commented on core#401.
- **L-4: no amine absorber model.** The absorbers are H2S splits; the amine circulation and
  regeneration are outside (cut-off). Modelling choice of the concept stage, no issue.
- **L-5: no enthalpies and adiabatic temperatures for this mixture in core.** No property package
  covers the hydrocarbon surrogates with hydrogen; the temperatures, duties and powers come from
  scripts/balance.py (core#399 for adiabatic outlet temperatures, core#411 for compressor power).
  The heater fuel for an absorbed duty is computed in the script, the case of core#409; commented
  there.

## Open inputs

- A measured or licensor gas oil composition (types, sulfur species, nitrogen) and HDS kinetics
  for the conversions; the end-of-run case.
- Wild naphtha and light-end yields from an open source (D-005).
- The amine circulation and regenerator duty per kg of H2S; the HP lean amine pump.
- Heater efficiency, losses and the stripper reboiler question; the hot separator alternative.
- Product properties beyond sulfur (density, cetane, cold flow) need a pseudocomponent model.
