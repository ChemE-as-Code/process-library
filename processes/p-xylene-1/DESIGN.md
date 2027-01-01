# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Stream
values live in `process/flowsheet.yaml` (with their provenance), not here; numbers quoted below
are the simulated design case of 2026-12-12 unless a source is named.

## D-001 Scope and route: a xylene loop on btx-1's mixed xylenes (2026-12-12)
Decision: p-xylene (main product) and o-xylene (co-product) from mixed xylenes in one xylene
loop: xylene splitter C-101 and o-xylene column C-102 (block XFR), p-xylene recovery by
simulated-moving-bed adsorption with extract and raffinate columns (PXR, D-006), vapour-phase
isomerisation of the p-xylene-lean raffinate with hydrogen recycle (ISO, D-004, D-005, D-008),
and stabiliser, deheptaniser and benzene column (STB, D-009). Issue #1102 (P1).
Reason: this is the scheme the LVOC BREF describes for BB3 units (sections 4.2.2.3.1 to
4.2.2.3.3): fractionation, p-xylene recovery, isomerisation back to equilibrium, the isomerate
recycled to the xylene column. o-Xylene is taken at the splitter bottoms, as the BREF describes
when o-xylene is a product. The library needs p-xylene for terephthalic-acid-1 and o-xylene for
phthalic-anhydride-1 (D-014).
Rejected: toluene disproportionation or transalkylation to raise the xylene make (BB4, a
separate process); m-xylene recovery.
Assumptions: one design case; no clay treater on the isomerate, and the desorbent rerun column
only as an ideal split without duty (D-002, D-006).

## D-002 Capacity and boundary (2026-12-12)
Decision: the plant takes btx-1's whole mixed-xylenes make, stream S32 (23 268 kg/h), at btx-1's
rundown conditions; 8000 h/a (ASSUMED, as btx-1). Inside the boundary: the four blocks and the
desorbent loop. Outside: product and feed storage, the site fuel gas header (the purge and
off-gas are exported), the steam, cooling-water, power and fuel systems, hydrogen-1.
Left out (ASSUMED, recorded as cut-offs in lca/lca.yaml): the isomerate clay treater (olefins are
not modelled), the desorbent rerun column's duty (no desorbent degradation in the model; its
rejection of the C9 aromatics is an ideal split, D-006), the water
injected into the adsorber feed (LVOC BREF 4.2.2.3.2), drains and vents.
Reason: the issue asks for a producer that uses btx-1's xylenes; taking all of it makes the link
exact. The capacity that follows, about 93 kt/a p-xylene, is a small world-scale unit.
Rejected: a round p-xylene capacity with an outside xylenes purchase (no second library producer).

## D-003 Feed composition (2026-12-12)
Decision: S1 is btx-1 stream S32: flow, 350 kPa(a), 313.15 K, its toluene (0.0987 wt%) and C9
aromatics (0.0432 wt%), and its C8 cut (99.86 wt%) split by the registry composition of
`xylenes` (p-xylene 14.0, m-xylene 41.0, o-xylene 19.5, ethylbenzene 25.5 wt%; US DOE 2000,
Table 4-2), the btx-1 dataset giving only the lumped C8.
Reason: btx-1 models its C8 as one lump; the registry composition is the library's only sourced
split. The ethylbenzene content (25.5 % of the C8) is high for a reformate cut and drives the
benzene and ethane make (D-005).
Assumptions: the C9 aromatics of the feed and those formed are one component, C9A, modelled as
1,2,4-trimethylbenzene (ASSUMED).

## D-004 Hydrogen: make-up, purge and H2/hydrocarbon (2026-12-12)
Decision (revised 2026-12-12 on review): make-up hydrogen S31 191 kg/h (ASSUMED) from
hydrogen-1 at 2850 kPa(a) and 313.15 K (its product stream S17), counted pure (hydrogen-1's
0.1 mol% nitrogen left out); 2.2 % of the compressed recycle gas purged to the fuel gas at the
K-301 discharge (ASSUMED).
Reason: the purge is set by the hydrogen the reactor needs, not by a fixed fraction. The spec is
the reactor inlet ratio: US 7,375,047 B2 (Example II) tests the catalyst at H2/hydrocarbon
4 mol/mol. No open source gives a recycle-gas purity limit, so the purge is the least that
holds that ratio: it rejects the ethane the dealkylation makes (55.7 kmol/h), and the hydrogen
partial pressure falls as the ethane builds up. With 191 kg/h and a 2.2 % purge the simulated
reactor inlet S35 has 3.9 mol H2 per mol aromatics (4.0 on the alkylaromatics without the
benzene) and the recycle gas is about 56 mol% hydrogen and 43 mol% ethane. The dealkylation
consumes 112 kg/h (59 % of the make-up); the purge takes 76 kg/h of hydrogen (40 %) and the
separator liquid 2.4 kg/h. US 6,323,382 B1 states that a purge-free loop needs only about 60 %
of a conventional loop's make-up hydrogen, i.e. a conventional purge takes about 40 % of it:
the design is at that figure.
Rejected: the first design of 300 kg/h and a 5 % purge (H2/hydrocarbon 4.2, 70 mol% hydrogen in
the recycle gas, 185 kg/h of hydrogen to the fuel gas, 62 % of the make-up): a purer recycle gas
than the catalyst test asks for, bought with hydrogen; a hydrogen recovery unit on the purge
(membrane or PSA; not justified for 76 kg/h at the concept stage).
Consequences: the lower hydrogen purity raises the recycle gas flow, so the compressor power
(0.81 MW, was 0.70) and the charge heater duty (3.18 MW, was 2.61) rise; the make-up falls by
109 kg/h.
Assumptions: the nitrogen of the make-up would build up slowly and leave with the purge; not
modelled. A lower hydrogen partial pressure may shorten the catalyst cycle; not quantified.

## D-005 Isomerisation reactor model (2026-12-12)
Decision: R-301 is one adiabatic fixed bed at 400 C inlet and 790 kPa(a), modelled in two steps
of the same vessel (as hda-1's R-101): R301, a conversion step with ethylbenzene dealkylation
EB + H2 -> benzene + ethane at 0.75 conversion per pass (given: US 7,375,047 B2 Example II,
Table 1, catalyst A, molybdenum on an AlPO4-bound MFI zeolite at 400 C, 689 kPa(g), H2/HC 4)
and the xylene ring loss 2 m-xylene -> toluene + C9 aromatics at 0.024 of the m-xylene
(ASSUMED: the patent's toluene plus trimethylbenzene make of about 1.5 mass-% on the C8 feed,
spread on m-xylene, about 63 % of the C8 feed); and R301B, an isothermal equilibrium step that
brings the three xylenes to their gas-phase equilibrium (MX <-> PX, MX <-> OX).
Equilibrium constants: ln K = a + b/T fitted to the ideal-gas Gibbs energies of the chemicals
1.5.2 formation data in process/materials.yaml over 600-720 K (provenance given). At 673 K they
give p-xylene 23.0 % of the xylenes, against the patent's measured 23.2 to 23.9 % at the
reactor outlet; Chirico and Steele (1997, abstract) put the uncertainty of calculated
equilibrium distributions at about 2 %, which covers the difference.
Reason: no open rate law for this catalyst; the patent's conversions are adopted as design
values, so the catalyst volume is not predicted.
Rejected: ethylbenzene isomerisation to xylenes (the BREF's alternative when xylenes are
short): it needs a bifunctional Pt catalyst and naphthene recycle, and the dealkylation is the
most common technology (LVOC BREF 4.2.2.3.3).
Assumptions: no hydrocracking to methane or propane, no saturation of the ring, no coke. R301B
isothermal: its 19 kW (the isomerisation heats) has no energy stream; adiabatic it would cool
the gas by about 0.3 K, and DWSIM's adiabatic equilibrium step failed in its flash
(cheme.boundary-utility-unassigned stays, as in hda-1).

## D-006 p-Xylene recovery: simulated-moving-bed adsorption, not crystallisation (2026-12-12)
Decision: p-xylene is recovered by simulated-moving-bed adsorption (X-201) on a faujasite-type
zeolite with p-diethylbenzene (PDEB) as the desorbent, at 177 C and 0.8 MPa, liquid phase,
modelled as a specified component split: 99.0 % of the p-xylene and 0.06 % of each other C8
aromatic to the extract, 34.6 % of the desorbent with it; benzene, toluene and C9 aromatics
with the raffinate (ASSUMED). Source: US 8,791,039 B2 (Tosoh) Example 7: 24 columns, 177 C,
0.8 MPa, PDEB desorbent, 99.75 mass-% p-xylene at 99.0 % recovery; its flows (feed 1190 mL/h,
desorbent 1420 mL/h, extract 710 mL/h, raffinate 1900 mL/h) give the desorbent/feed ratio
1.19 by volume and the desorbent share of the extract (our arithmetic). The desorbent
circulation S12 is 68 000 kg/h of PDEB (ASSUMED: that ratio, taken as 1.186 by mass with the
thermo 0.6.1 densities at 25 C, on the hand balance's 57.4 t/h adsorber feed); the simulated
adsorber feed S11 is 57.1 t/h, so the simulated ratio is 1.19 by mass.
PDEB as the desorbent with X and Y zeolites goes back to US 3,686,342 (UOP).
The extract column C-201 (rigorous, 40 stages, reflux 2.3) gives p-xylene at 99.76 wt%
(simulated), the raffinate column C-202 the C8 raffinate to isomerisation with 10 ppm(mol)
desorbent; both bottoms return through the cooler E-203, the rerun C-203 and the drum D-201,
whose make-up S24 (1.17 kg/h, ASSUMED) equals the desorbent the p-xylene (0.16 kg/h) and the
C9+ aromatics (1.00 kg/h) carry out of the plant in the simulation. The rerun (X202, revised
2026-12-12) is an ideal split of the C9 aromatics (1.2 kg/h) to the C9+ product, outside DWSIM:
the pressurised splitter (D-012) lets a trace of C9 aromatics overhead, which boils between the
C8 aromatics and the desorbent, leaves the raffinate column with the desorbent and would build up
in the loop; its column is not sized and its duty not modelled.
Reason, adsorption against crystallisation:
- Per-pass recovery. Adsorption recovers 99 % of the p-xylene per pass (the patent). A
  crystalliser is limited by the temperature at which the other isomers start to crystallise
  (LVOC BREF 4.2.2.3.2 names the low per-pass recovery as the disadvantage of crystallisation).
  Our estimate for this plant's adsorber feed (S3: 20.4 mol% p-xylene, 50.1 % m-xylene, 15.5 %
  o-xylene, 13.8 % ethylbenzene): with ideal solid-liquid equilibrium and the chemicals 1.5.2
  melting points and heats of fusion (p-xylene 286.15 K, 17.12 kJ/mol; m-xylene 225.35 K,
  11.6 kJ/mol; o-xylene 248.15 K, 13.6 kJ/mol), m-xylene saturates at about 208 K, where at most
  72 % of the p-xylene has crystallised. Real crystallisers stop short of that.
- A lower per-pass recovery means a larger xylene loop: at 72 % the isomerisation, splitter and
  recycle would carry about 1.4 times the C8 per t of p-xylene, and the crystalliser needs
  refrigeration to about -65 C.
- The BREF notes crystallisation becomes attractive for p-xylene-rich feeds (from selective
  toluene disproportionation); this feed is an equilibrium-poor reformate cut (14 wt% p-xylene
  in the C8).
Rejected: low-temperature crystallisation (above); hybrid adsorption plus crystallisation (two
technologies for one product at the concept stage).
Assumptions: the recoveries hold at this plant's feed (the patent's feed had 18.5 mass-%
p-xylene against 20.4 here); adsorbent inventory, bed count and the rotary valve are not sized.

## D-007 Xylene fractionation and product grades (2026-12-12)
Decision: the splitter C-101 takes m- and p-xylene and ethylbenzene overhead with 15.5 mol%
o-xylene (a design choice: it sets the o-xylene make at about 5 t/h; the rest of the o-xylene
goes round the loop) and leaves 0.5 mol% m-xylene in the bottoms; the o-xylene column C-102
takes o-xylene from the C9+ aromatics (rigorous, 40 stages, reflux 1.64, bottoms 3.5 kmol/h:
the C9 aromatics with 0.35 % of the o-xylene). Grades: p-xylene at least 99.7 wt% and o-xylene
at least 98 wt%, the usual commercial grades (ASTM D5136 and D5471 'o-xylene 980', named as
pointers; no content used). Simulated: p-xylene 99.76 wt%, o-xylene 99.27 wt%.
Reason: the o-xylene make follows the library's demand (phthalic-anhydride-1) and the splitter
keeps the isomerisation from carrying all the o-xylene; columns at 120 to 160 kPa(a) so that
MP steam reboils them.
Since the heat integration (D-012) the splitter duty is shared by two columns in parallel, the
atmospheric C-101 and the pressurised C-103, each making the same three cuts; their bottoms join
before C-102 and their overheads before the adsorbers.
Assumptions: column pressures and pressure drops ASSUMED (about 0.6 kPa per stage in C-101,
0.4 in C-103); no fired reboiler on the splitters (the BREF's xylene columns usually have one;
here MP steam on C-101 and HP steam on C-103, D-012).

## D-008 Isomerisation loop (2026-12-12)
Decision: charge pump P-301 to 930 kPa(a); combined feed/effluent exchanger E-301 to 633 K
(40 K below the reactor inlet, 20 K least approach); fired charge heater H-301 to 673 K; reactor
790 kPa(a) outlet (the patent's 689 kPa(g)); trim cooler E-302 to 313 K; separator V-301 at
710 kPa(a); recycle compressor K-301 to 930 kPa(a) (isentropic 0.75); purge at its discharge.
Reason: the BREF's description of the loop (4.2.2.3.3) and the patent's reactor conditions;
pressure drops ASSUMED (50 kPa per exchanger side, 40 kPa in the reactor).
Assumptions: E-301 changes phase on both sides; its zones are not checked
(cheme.process-sim-exchanger-zones, info).

## D-009 Stabiliser, deheptaniser and benzene column (2026-12-12)
Decision: the separator liquid goes to the stabiliser C-401 (partial condenser, 600 kPa(a),
ethane and dissolved hydrogen to fuel gas), then the deheptaniser C-402 (benzene and toluene
overhead, C8+ isomerate S53 back to the splitter) and the benzene column C-403 (benzene 99.91
wt% overhead, a toluene-rich cut in the bottoms: 91.4 wt% toluene with 7.7 wt% C8 aromatics and
0.8 wt% benzene).
Reason: the benzene from the ethylbenzene (4.25 t/h) is a saleable product. The BREF describes
returning the deheptaniser liquid to the reformer's debutaniser so that the benzene is
recovered in the aromatics extraction; btx-1 is a separate library process, so this plant
makes its own benzene instead. The toluene-rich cut is small (0.35 t/h) and is a by-product,
not toluene of product purity: it goes back to an aromatics plant's benzene/toluene
fractionation (btx-1's toluene column in a combined complex) or to gasoline blending. It is
registered as its own grade, `toluene/rich-cut` (revised 2026-12-12 on review), so that no
consumer of toluene is linked to it; a toluene column that would make it a product (about 27
kg/h of C8 overhead to reject) is not added for 0.32 t/h of toluene.
Rejected: recycling the C7- liquid to btx-1 (would change btx-1's balance and create a loop
between two library processes).
Assumptions: key specs as mole fractions in the products (DWSIM's shortcut convention),
ASSUMED; C-402's tight C8 spec (0.05 mol% ethylbenzene overhead) keeps the C8 losses to the
toluene cut at 27 kg/h.

## D-010 Utilities, drives and approaches (2026-12-12)
Decision: HP steam 4200 kPa(a) (526.4 K) for reboilers with bottoms above about 470 K (C-103,
C-201, C-401); MP steam 1500 kPa(a) (471.4 K) for C-101, C-102 and C-402; LP steam 450 kPa(a)
(420.8 K) for C-403; cooling water 298/308 K with 5 K least approach; C-202 reboiled by C-103's
overhead and E-201 a cooling-water trim cooler (D-012); fired heat for H-301 counted as heat
absorbed. Pumps at efficiency 0.65, the
recycle compressor at 0.75 isentropic; electric drives. All ASSUMED.
Reason: the library's usual concept utility levels (hda-1, btx-1).
Assumptions: p-xylene melts at 286.15 K (chemicals 1.5.2), below the cooling-water supply, so
the p-xylene condenser and cooler cannot freeze it at design (a minimum cooling-water
temperature control would be needed in winter, not designed). The flowsheet's power is the
four simulated pumps and the compressor; since #1892 the consumers DWSIM does not give are
calculated outside it (D-016).

## D-011 Simulation model (2026-12-12)
Decision: the flowsheet is solved by DWSIM 9.0.5 (cheme process simulate) on Peng-Robinson.
Tears: S53 (isomerate), S32 (recycle gas), S34 (E-301 cold outlet). The desorbent drum D-201
is excluded from DWSIM, as cumene-1 does with its benzene drum, and so is the rerun X202 (an
ideal split, D-006): S12 is set, DWSIM computes the recovered desorbent S23, and D-201's
balance (67 994.5 in, 68 000 out, kg/h: 0.008 %, about the closure of the rigorous extract and
raffinate columns) checks the make-up. Columns: C-101, C-401, C-402 and C-403 are shortcut columns (key specs are mole
fractions in the products); C-102, C-103, C-201 and C-202 are rigorous (C-103 and C-202 must
be, for the condenser-reboiler link, D-012). Reflux ratios at least 1.3 x the Underwood minimum
DWSIM reports, more where lower ratios failed in the recycle iterations (C-101 3.0 at a minimum
of 1.38; C-402 12 at 7.4).
Why the mixed column models:
- C-201 as a shortcut returned no usable minimum reflux (m- and o-xylene traces between the
  keys); rigorous it converges (40 stages, reflux 2.3, 1.3 x a minimum of about 1.75 scaled from
  C-202, bottoms 175.3 kmol/h = the desorbent in the extract).
- C-102 as a shortcut returned bottoms whose mole fractions add up to 0.985; rigorous it
  converges.
- C-101 rigorous (66 to 80 stages, reflux 3.0 to 3.5) stopped on DWSIM's mass-balance
  tolerance for the toluene trace (relative error 0.04 to 0.05 against 0.001), so it stays a
  shortcut (an accepted limit, D-015); its bottoms' fractions add up to 0.9991, which is why the
  plant does not close exactly and C-101 and C-102 each show a few kg/h inside the tolerance.
- C-103 rigorous converges with 100 stages and the feed on stage 15 (from the top; Kirkbride
  for the light o-xylene-poor top section): a mid-column feed left 5 % m-xylene in its bottoms.
  Its bottoms flow is the atmospheric splitter's bottoms in the same proportion as the feed
  split (55 %), reflux 3.3 (ASSUMED: C-101's 3.0 raised for the lower relative volatility of m-
  and o-xylene at 600 kPa, 1.124 against 1.150 at 120 kPa, thermo 0.6.1, Raoult; C-101's
  Underwood minimum of 1.38 scales to about 1.7 by (alpha - 1)).
- C-202 rigorous (40 stages, reflux 1.54, bottoms the desorbent flow) converges as C-201 does.
Warnings kept: composition sums of the shortcut outlets (cheme.process-composition-sum and the
PFD's pydexpi_composition_fractions, up to 1e-3); cheme.process-sim-formation-data on R301:
DWSIM's ChemSep formation enthalpies differ from the declared chemicals 1.5.2 values (benzene
82 880 against 83 180 kJ/kmol ATcT), 5.9 kW on a dealkylation heat of about 475 kW against a
data tolerance of 4.75 kW. The design rests on the declared (ATcT/CRC) values for the reaction
heats in reactions.yaml and the LHVs (D-013); DWSIM's reactor duty (adiabatic R301, outlet
682 K) rests on its own, and the difference moves the outlet by well under 1 K. Not edited to
pass.
Assumptions: Peng-Robinson without checked interaction parameters for hydrogen and ethane with
the aromatics; core does not qualify it for this system (`cheme process methods`), so the values
are a concept balance.

## D-012 Heat integration: a pressurised splitter reboils the raffinate column (2026-12-12, revised on review)
Decision: the splitter feed S2 is divided (SPL101: 55 % to C-103, ASSUMED) between two splitters
in parallel making the same cuts: the atmospheric C-101 (120/160 kPa(a), MP steam) and a
pressurised C-103 (600/640 kPa(a), 100 stages, HP steam). C-103's overhead condenses at about
494 K, 15 K above the bottoms of the raffinate column C-202 (479 K), and reboils C-202 in one
condenser-reboiler (process/simulation.yaml `heat_integration`, 10 K least approach ASSUMED as in
D-010): C-202 takes no steam and C-103 rejects nothing to cooling water. The pressurised
overhead, pumped by P-203 to 900 kPa(a), is hot enough that the joined adsorber feed arrives at
463 K, so E-201 changes from an MP steam heater (0.96 MW) to a trim cooler on cooling water
(0.48 MW). The feed/effluent exchanger E-301 keeps recovering the reactor effluent's heat.
Reason: the LVOC BREF (section 4.2.2.3.1, p. 201) describes xylene columns run at elevated
pressure, up to about 11 bar, so that their condensing overhead reboils other columns. The
largest sink to match is the raffinate column's reboiler (10.9 MW at 479 K); the extract column
C-201 (3.8 MW at 479 K) would be the next. A pressurised second splitter, not C-101 itself at
pressure, because:
- core links one condenser to one reboiler with duties within 5 %; the whole splitter's
  condenser (21.5 MW before) is twice C-202's reboiler, so the feed is divided to size C-103's
  condenser to it;
- C-101 cannot be made rigorous (D-011, D-015), and the link needs both columns rigorous;
- 600 kPa(a) is the lowest pressure that gives the 10 K approach with margin (the m-/o-xylene
  relative volatility falls only from 1.150 at 120 kPa to 1.124, thermo 0.6.1, Raoult), and stays
  well under the BREF's 11 bar and below the HP steam's 526 K at the 505 K bottoms.
Result (design case; total energy = electricity + fired heat + steam per t of p- and o-xylene,
the benchmark's expression, 16.54 t/h):
- before: steam 49.6 MW (19.1 HP, 29.6 MP, 0.9 LP), fired 2.61 MW, electricity 0.77 MW: 52.9 MW,
  about 3200 kWh/t, above the BREF's 1757 to 2854 kWh/t for BB3 units (Table 4.3); 53.3 MW to
  cooling water;
- after: steam 38.1 MW (21.0 HP, 16.1 MP, 0.9 LP), fired 3.18 MW, electricity 0.88 MW: 42.1 MW,
  about 2550 kWh/t, inside the range; 42.6 MW to cooling water; 10.75 MW exchanged between C-103
  and C-202 and 22.3 MW in E-301 (33.2 MW recovered between process streams, `cheme process
  simulate`). The fired heat and the compressor power rose with the lower hydrogen purge (D-004),
  not with the integration.
- Electricity stays below the BREF's range (about 53 against 292 to 320 kWh/t): only the pumps
  and the recycle compressor are counted (D-010). Since #1892 the auxiliaries are calculated,
  63 kWh/t with them, and the rest of the gap is explained (D-016); the total moves from about
  2550 to 2560 kWh/t.
Remaining potential, not taken: `cheme process pinch --dt-min 10` on this run gives a minimum
hot utility of 37.2 MW against 41.2 MW used (a theoretical 4.0 MW, about 240 kWh/t; pinch at
417 K shifted). Above the pinch, the desorbent cooler E-203 (1.3 MW, 480 to 450 K) and the trim
cooler E-201 (0.5 MW) reject heat to cooling water that could reboil the benzene column C-403
(0.9 MW at 404 K, now LP steam) or preheat column feeds, and E-301 moves 1.5 MW across the
pinch. Each is another exchanger for a few per cent of the energy; left for basic engineering.
Rejected: raising LP steam on the splitter condensers (C-101's overhead condenses at about 419 K,
below the 421 K of the 450 kPa(a) LP steam level); a fired reboiler on the splitter (the BREF's
usual arrangement; it would move steam to fuel without lowering the total); reboiling C-201 from
C-103 as well (core links one condenser to one reboiler).
Assumptions: the split fraction, C-103's pressure, stages and reflux (D-011) are ASSUMED; the
start-up of C-202 before C-103 runs needs a steam trim reboiler, not designed.

## D-013 LCI: functional unit, allocation, links and gaps (2026-12-12)
Decision: functional unit 1 kg p-xylene (S17); co-products o-xylene, benzene, the toluene-rich cut,
the C9+ aromatics and the fuel gas; energy (LHV) allocation with mass as a comparison
(p-xylene 48.7 % by energy, 49.4 % by mass). LHVs from the formation enthalpies of
materials.yaml on a gas basis, by the simulated compositions (lca/lca.yaml).
Reason: docs/system-model.md: no subdivision (one loop serves all products); the fuel gas is an
exported fuel, which the system model allocates by energy; step 3 (WBCSD price ratio) needs
prices, and no open dated prices of the six outputs were sourced, so the choice is a recorded
deviation (allocation.deviation), as hda-1 (energy) and btx-1 (mass) record theirs.
Links in the Atlas (lca/mappings.yaml): mixed xylenes to btx-1 product:XYLENES (the stream
this feed is), make-up hydrogen to hydrogen-1 product:H2, fired heat to heat-natural-gas,
HP/MP/LP steam to steam-heat; electricity and cooling water through the shared mappings.
The desorbent make-up (p-diethylbenzene, 0.10 g per kg p-xylene) has no library producer; since
the review (2026-12-12) it is linked through a shared estimate proxy in lci/mappings.yaml (ADR
0039, `basis: stoichiometric`): C8H10 + C2H4 -> C10H14, 0.791 kg ethylbenzene (ethylbenzene-1)
and 0.209 kg ethylene (ethylene-1) per kg, the para-selective ethylation of ethylbenzene over a
modified ZSM-5 (US 4,086,287 A; US 5,530,170 A, both Mobil). The proxy leaves out the isomer
selectivity, the separation and the utilities, so it is low by an unknown amount; at 0.10 g/kg
it changes the result negligibly. A library producer, once one exists, takes precedence.
Gaps and cut-offs: the isomerisation catalyst and the adsorbent (not quantified, recorded as
cut-offs), the clay and the rerun column (left out, D-002); the electricity besides the
simulated machines is the consumable auxiliary-power, linked to electricity, and what is left
out a cut-off without an amount (D-016).
Assumptions: the heater's combustion is inside the heat background; fugitive emissions not
estimated.

## D-014 Consumers linked to this producer (2026-12-12)
Decision: terephthalic-acid-1 feed:PX (0.655 kg/kg) links to this dataset's product:PX and
phthalic-anhydride-1 feed:OX (0.9495 kg/kg) to product:OX, through their own
lca/mappings.yaml (`dataset: {path, product}`), replacing the recorded gaps.
Reason: the grades match: terephthalic-acid-1 takes p-xylene of the 99.7 % grade, this plant
makes 99.76 wt%; phthalic-anhydride-1 takes o-xylene, this plant makes 99.27 wt%. No market
file: like the hydrogen-1 links, the products are linked at the plant gate.

## D-015 Accepted limits of the model (2026-12-12)
Decision: two model limits found in the first build are accepted for the concept stage, not
worked around (review of 2026-12-12).
- R-301's heat of reaction. DWSIM computes R301's duty from its own (ChemSep) formation
  enthalpies, which differ from the declared chemicals 1.5.2 / ATcT values in
  process/materials.yaml (benzene 82 880 against 83 180 kJ/kmol): 5.9 kW on a dealkylation heat
  of about 475 kW, above core's 4.75 kW data tolerance, so cheme.process-sim-formation-data
  stays a warning (D-011). It moves the adiabatic outlet by well under 1 K and the plant's energy
  by about 0.01 %. Editing DWSIM's database or the declared values to make the warning pass
  would make one of them wrong.
- C-101 as a shortcut column. The rigorous model stops on DWSIM's mass-balance tolerance for the
  toluene trace (D-011). The heat integration (D-012) does not need C-101 rigorous: its condenser
  is not linked (the pressurised splitter C-103, rigorous, carries the link), so the effort was
  not repeated. Consequence: its bottoms' mole fractions add up to 0.9991 and the plant balance
  closes within about 0.03 % instead of exactly; its condenser and reboiler duties are
  Fenske-Underwood-Gilliland estimates.
Reason: both are below the accuracy of a concept balance on an unqualified property package
(Peng-Robinson for aromatics with hydrogen, D-011).
Revisit: in basic engineering, with a qualified property package and a rigorous splitter.

## D-016 Electricity besides the simulated machines, against the BREF's BB3 row (2026-12-17, #1892)
Decision: the consumers DWSIM does not give are calculated by scripts/auxiliary_power.py from the
simulated streams and carried in lca/lca.yaml as the consumable `auxiliary-power` (172 kW,
1.376 GWh/a, 10.4 kWh per t of p- and o-xylene), linked to electricity in lca/mappings.yaml as
feed:POWER is. With the simulated machines (877 kW, 53.0 kWh/t) the plant draws 1049 kW,
63 kWh/t. The rest of the distance to the LVOC BREF's BB3 minimum (292 kWh/t, Table 4.3),
3.78 MW or 30.3 GWh/a, is explained below, not added: the consumers left out are the cut-off
other-power without an amount.
Calculated (efficiencies and pressure rises ASSUMED, as D-010; the bed-circulation scaling
ASSUMED):
- the simulated moving bed's bed circulation, 87 kW: the prior-art unit of US 8,722,955 B2
  (IFP Energies nouvelles), Example 1, pumps four zone flows of 22.6 to 32.7 m3/min through
  24 beds of 7 m diameter at 0.0252 MPa per bed; with the bed pressure drop in proportion to
  the flow (Darcy, ASSUMED; the patent's Background calls the viscous term of the Ergun
  equation predominant in such beds), its friction power is about 290 kW (our arithmetic) for a
  feed of 6.79 m3/min (the step between zones 2 and 3: the patent gives no feed flow, so the
  usual port order is ASSUMED); scaled linearly by the feed volume (S11, x 0.195) and pump
  efficiency 0.65. The scaling holds the patent's bed count, bed height, per-bed pressure drop
  (0.0252 MPa applied to all 24 beds) and zone-to-feed ratios for this plant's Tosoh faujasite
  and p-diethylbenzene system (ASSUMED): they are the patent's, not designed here;
- the reflux pumps of seven columns, 65 kW: R x D, or (R + 1) x D where no simulated pump takes
  the distillate, at 300 kPa (reflux drum to column top through the control valve, as btx-1);
  C-401's partial condenser returns under 0.1 kW of liquid and is left out;
- the bottoms, isomerate and C-103 feed pumps, 16 kW (300 kPa; 440 kPa from the feed drum to
  the pressurised splitter);
- H-301's forced-draft (combustion-air) fan, 4.5 kW (fuel at a furnace efficiency of 0.90 with
  an air preheater, 15 % excess air, 2.5 kPa, as btx-1 D-014). A heater with an air preheater
  normally also has an induced-draft fan for the flue gas; it is not counted (in the cut-off),
  of the same order as the forced-draft fan.
Why the rest is not added as a consumer: the BREF's BB3 row comes from a few operators (data
collection 2012, section 4.3.4) and gives neither the configuration nor the drives. Part of it
is outside this boundary or already counted:
- the cooling tower's fans and pumps for the 42.6 MW rejected to cooling water, about 0.83 MW
  (50 kWh/t) at processes/utility-cooling-tower's 19.4 kWh per MWh, come in through the
  cooling-water link; a plant with air-cooled condensers counts that power on site;
- BREF 4.2.2.3.2 names crystallisation as the other p-xylene recovery, its feed cooled by an
  external low-temperature refrigeration system; that this refrigeration is electrically driven
  and a large load, which an operator using it would report in this row, is our assumption
  (ASSUMED);
- compressors on electric drives at some sites, steam turbines at others, change the split
  between the steam and electricity rows, not the total.
Not quantified (the cut-off other-power, without an amount: the 3.78 MW is a distance to a
benchmark, not a cut flow): the rotary valve, H-301's induced-draft fan, instrument air,
lighting and buildings.
Rejected:
- adding the 3.78 MW as a consumer: it would put a number without a consumer behind it into
  every downstream dataset (terephthalic-acid-1, phthalic-anhydride-1);
- air-cooled condensers in the flowsheet, as btx-1 has since #1892: the energy streams are
  DWSIM's, and DWSIM cannot be rerun on this machine, so the flowsheet is not edited; left for
  the next simulation (about 10 kW of fans per MW moved to air, as btx-1 finds, against the
  cooling tower's 19 kW per MW now in the cooling-water link).
Consequence: electricity per t of p- and o-xylene 52.9 -> 63.3 kWh (still below the BREF row,
now with a stated reason); total energy about 2550 -> 2560 kWh/t, inside the BREF's
1757 to 2854. Per kg p-xylene the electricity goes from 0.0368 to 0.0440 kWh.
Update 2027-01-01 (core v1.18.0 pin): the DWSIM run was recorded again with unchanged inputs; the
recycle gas compressor Q304 is 808.7 kW (was 807.6), the simulated machines 877 kW (53.0 kWh/t),
the plant 1049 kW (63.4 kWh/t) and the gap to 292 kWh/t 3.78 MW. The core pin before (c84e4d2)
gives the same values: the record of 2026-12-22 predates DWSIM worker changes that left its
fingerprint unchanged.
Revisit: with a sized adsorber (bed count, cycle, valve) and when the flowsheet is resimulated.

## D-017 The Aspen Plus cross-check (2026-12-19)
An Aspen Plus V14 model of the simulated part (`process/aspen/p-xylene-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It holds 27 units: the feed mixer, the atmospheric splitter C-101 (DSTWU with the D-006 recoveries, design specs on the key fractions), the pressurised splitter C-103 and the columns C-102, C-201 and C-202 (RADFRAC with the specs of D-011 and D-012; C-202's reboiler is C-103's condenser, solved on each column's own spec), the pumps, coolers and heaters, the isomerisation train (H-301, R-301 conversion reactor, R-301B equilibrium reactor, flash), the stabiliser C-401, the deheptaniser C-402 and the benzene column C-403 (DSTWU), and the recycle tears S53 and S32; Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: the C8 isomers are `P-XYLENE`, `M-XYLENE` and `O-XYLENE` (the draft refused the shared formula `C8H10`; EB is `C8H10-4` and p-diethylbenzene `C10H14-8`, both from core's known aliases). `C9A` (1,2,4-trimethylbenzene) is `C9H12-7`: probed with a flash at 101.3 kPa, `C9H12-D2` is not in the databank, `C9H12-6` boils at 449.4 K (1,2,3-trimethylbenzene), `C9H12-8` at 437.8 K (1,3,5-) and `C9H12-7` at 442.7 K, 1,2,4-trimethylbenzene (442.5 K measured). The feed S1 is written as mass fractions as the case gives them (the draft wrote mole fractions that the cross-check rejects: core#579), with the mapping's basis and token changed to match. The model has 0 input errors; the run reports 2 block messages, below.

Temperatures, pressures and the heater and cooler duties are authored by the case; what the check tests is the splitters and columns, the isomerisation equilibrium, the loops and the energy balance. Of 652 values compared, 64 compositions, 6 flows, 9 duties and 1 temperature are listed (largest: o-xylene -0.044 mole fraction in S53). Listed differences (ADR 0113):
- The isomerisation equilibrium (S37, R-301B outlet, 680.4 K): o-xylene 0.0207 against 0.0254 mole fraction (-19 %), p-xylene 0.0257 against 0.0233 (+10 %), m-xylene 0.0549 against 0.0529 (+4 %): o-xylene to p-xylene 0.81 in Aspen against 1.09 in DWSIM. **Property data**, cause found: DWSIM's R-301B uses ln K = a + b/T fitted to ideal-gas Gibbs energies and reproducing published equilibrium distributions to about 2 % (D-005), while Aspen's REQUIL takes the equilibrium from the Gibbs energies of formation of its databank (the draft's review note). The loop (S53 recycled to C-101) amplifies it: S53 o-xylene 0.1927 against 0.2364 (-0.044), p-xylene +0.023, m-xylene +0.021; the feed S2 o-xylene -0.027. The data settle it (ADR 0113): DWSIM's correlation is the one fitted to published data.
- Because of it, the o-xylene side is smaller in Aspen: S4 (C-101 bottoms) 1 528 against 2 421 kg/h (-36.9 %), S4B (C-102 feed) -16.6 %, S5 (o-xylene overhead) -18.0 %; Q103 and Q104 (C-102 reboiler and condenser) 863 against 1 079 kW (-20.1 %) and 1 033 against 1 258 kW (-17.9 %), Q105 (E-104) -18.5 %, Q202 (E-201 trim cooler) -15.2 %, S3 (C-101 overhead) +3.6 %, Q203, Q204 and Q205 (C-201 reboiler and condenser, E-202 p-xylene cooler) +6.9 %, +7.8 % and +7.1 %, S16 and S56 (+7.7 % and +1.5 % in flow, toluene +0.012 in S56). **Property data** (the same cause), critical for C-102, E-104 and E-201 (sized from them). Sizing takes DWSIM's duties for C-102, E-104 and E-201 and Aspen's for C-201 (the more demanding in each); no open item, since the cause is found and the sizing value set.
- Q401 and Q402 (C-401 reboiler, +17.9 %, 4 312 against 5 082 kW; condenser 19.7 against 785 kW, +3 893 %) and S50 (stabiliser off-gas) at 284.1 K in DWSIM against 302.9 K in Aspen (+18.8 K): **model choice** (shortcut column with a partial condenser and a vapour distillate; Aspen's Underwood minimum reflux is negative, "reset to 0.1", and its actual reflux is 0.5), the cause of the 770 kW that both duties differ by **not found**. A Peng-Robinson dew-point calculation (thermo 0.6.1) on S50's composition gives 314 K at 600 kPa, which matches neither. Critical (C-401 is sized from the reboiler; HPS). Sizing takes Aspen's 5.08 MW reboiler and 0.785 MW condenser, the more demanding. Open item, issue #1957.
- C-103's warning (feed pressure 180 kPa below the stage pressure of 606 kPa): **convention**: the case authors the feed pressure (S2A at 180 kPa) and Aspen flashes the feed at the column's stage pressure; whether that changes C-103's result was not tested.
- Everything else (the other columns' duties, the compressors, the adsorber streams S18 to S23, the reactor section other than the equilibrium above) agrees within 5 % in duty, 1 % in flow and 0.01 in fraction. The key fractions the design specs set (C-101, C-401 to C-403) are met in Aspen.

Open: C-401's condenser and reboiler (#1957). The tracker is #1942.

## D-018 C-101, C-401, C-402 and C-403 rigorous in Aspen RADFRAC; DWSIM keeps the shortcuts (2026-12-19)

ADR 0118 and 0119: the design models every column stage by stage. `cheme process rigorous-spec` seeded C-101, C-402 and C-403 from the shortcut run (D-009, D-011); C-401 (a partial condenser with a vapour distillate) it refuses and names the hand conversion. Each column was tried alone in DWSIM; none converges, so DWSIM keeps the shortcut and the Aspen model (D-017) carries the rigorous column. The key fractions are checked against D-009's.

**DWSIM attempts.** C-101: seed 72 stages, feed 10, reflux 3.0, bottoms 22.6257 kmol/h, and 108 stages, each at reflux 3, 4.5 and 7.5: 6 attempts, all end in a toluene mass-balance error of 0.066 (a trace component, core#591). C-402: seed 31/25/12, bottoms 369.148 kmol/h, and 47/38, at reflux 12, 18 and 24: 6 attempts (maximum iterations, a hydrogen balance error of 0.0034, a hung worker). C-403: seed 35/20/0.97, bottoms 3.80501 kmol/h, and 53/30, at reflux 0.97 and 1.455: 4 attempts (hung workers, maximum iterations). C-401: DWSIM's rigorous partial condenser needs a vapour, a liquid-distillate and a bottoms outlet; the flowsheet has the vapour off-gas and the bottoms only, so the column cannot be run rigorously without adding a liquid outlet to the flowsheet; not done. The shortcuts stay (C-101 condenser 9 672 kW, reboiler 10 149 kW; C-401 19.7 / 4 311 kW; C-402 6 411 / 4 908 kW; C-403 895 / 899 kW).

**Aspen RADFRAC designs** (the whole plant loop; the columns' ends are internal mole-fraction specifications that vary the bottoms flow, because the loops of this plant are neutral and a pinned flow drifts to another steady state). C-101: **72 stages, feed 10, reflux 3** (seed): m-xylene in the bottoms 0.0047 (limit 0.005), o-xylene in the distillate 0.131 (0.155); condenser 9 402 kW, reboiler 9 839 kW (shortcut 9 672 / 10 149, -2.8 % / -3.0 %). C-402: the seed misses the ethylbenzene key in Aspen at the shortcut's bottoms flow; **40 stages, feed 30, reflux 12**: toluene in the bottoms 0.0018 (0.002), ethylbenzene in the distillate 1e-08 (0.0005); condenser 6 360 kW, reboiler 4 942 kW (shortcut 6 411 / 4 908, -0.8 % / +0.7 %). C-403: seed 35/20/0.97 holds the keys only in a narrow window; **45 stages, feed 25, reflux 1.0, bottoms 3.5 kmol/h**: benzene in the bottoms 0.0043 (0.01), toluene in the distillate 1e-04 (0.0005); condenser 912 kW, reboiler 908 kW (shortcut 895 / 899, +1.4 % / +1.5 %). The feed is at 150 kPa(a) and the stage pressure at the feed stage 161 kPa(a): Aspen warns (convention: the case authors the feed pressure; the same warning as C-103's).

**C-401, the stabiliser, with its partial condenser (PARTIAL-V)**, 600/620 kPa(a): **10 stages, feed stage 5, reflux 0.5**, the vapour distillate is varied until benzene in it is 0.02 (limit 0.03; the shortcut's value is 0.03); ethane in the bottoms 1e-07 (limit 0.0001). Condenser **173 kW against the shortcut's 19.7 kW**, reboiler 4 218 kW (shortcut 4 311, -2.2 %). The shortcut condenses 19.7 kW at 284 K; the rigorous partial condenser cools the 600 kPa(a) vapour that carries benzene and the xylenes and returns a liquid reflux of 0.5, which the shortcut's energy balance does not count. This settles #1957: the condenser duty is 173 kW; the rest of the C-401 difference of D-017 (reboiler +17.9 %, off-gas 18.8 K) belonged to the shortcut-in-Aspen model and is gone. The off-gas temperature (S50) differs from DWSIM's 284 K because DWSIM's shortcut fixes the distillate at the condenser temperature of its model: **model choice**.

**The difference to DWSIM is model choice** for all four columns (DWSIM shortcut, Aspen rigorous). Sizing takes the more demanding value: C-101, C-402 and C-403 from DWSIM's duties (higher by 0 to 3 %) except C-403 (Aspen's 912 / 908 kW), and C-401's condenser from Aspen's 173 kW. Rerunning the rigorous design needs an AspenTech licence; the DWSIM model alone reproduces the shortcuts.

## D-019 C-401's off-gas at its dew point in DWSIM (2026-12-23)

DWSIM 9.0.5's shortcut column with a partial condenser flashed the vapour distillate at the bubble-point temperature of its composition, so S50 left partly condensed at 284.1 K (vapour fraction 0.976). core#596 (cheme-as-code PR #597, found on methanethiol-1) hands a partial condenser's distillate to DWSIM at vapour fraction 1. With it, S50 is 313.7 K, the 314 K Peng-Robinson dew point of D-017; C-401's reboiler (Q401), which DWSIM closes from the overall balance, is 4 330 kW (was 4 312 kW). No other stream or duty changed; HP steam 0.8843 kWh per kg (was 0.8835). Refilled from a solve with a longer limit: DWSIM needs about 30 min for this plant (151 iterations), beyond `simulate`'s fixed 900 s (core#600). The values were refilled after being marked stale by hand, because the fingerprint does not cover the worker (core#601). BFD, PFD, `lca/` and the Aspen cross-check were rewritten.

Against Aspen RADFRAC (D-018): Q401 4 330 against 4 218 kW (-2.6 %); S50 313.7 against 294.0 K (-19.8 K), flow -7.0 %, ethane +0.03: **model choice**: Aspen holds benzene at 0.02 in the off-gas, the shortcut at 0.03, so Aspen's off-gas is leaner and its dew point lower. The condenser (Q402 19.7 against 173 kW) is unchanged and sized from Aspen (D-018).
