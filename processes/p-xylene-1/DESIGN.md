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
Assumptions: one design case; no clay treater on the isomerate and no desorbent rerun column
(D-002).

## D-002 Capacity and boundary (2026-12-12)
Decision: the plant takes btx-1's whole mixed-xylenes make, stream S32 (23 268 kg/h), at btx-1's
rundown conditions; 8000 h/a (ASSUMED, as btx-1). Inside the boundary: the four blocks and the
desorbent loop. Outside: product and feed storage, the site fuel gas header (the purge and
off-gas are exported), the steam, cooling-water, power and fuel systems, hydrogen-1.
Left out (ASSUMED, recorded as cut-offs in lca/lca.yaml): the isomerate clay treater (olefins are
not modelled), the desorbent rerun column (no desorbent degradation in the model), the water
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
Decision: make-up hydrogen S31 300 kg/h (ASSUMED) from hydrogen-1 at 2850 kPa(a) and 313.15 K
(its product stream S17), counted pure (hydrogen-1's 0.1 mol% nitrogen left out); 5 % of the
compressed recycle gas purged to fuel gas at the K-301 discharge (ASSUMED).
Reason: US 7,375,047 B2 (Example II) tests the catalyst at H2/hydrocarbon 4 mol/mol. With
300 kg/h and a 5 % purge the simulated reactor inlet S35 has 4.2 mol H2 per mol aromatics and a
recycle gas of about 70 mol% hydrogen and 29 mol% ethane. The dealkylation consumes 112 kg/h
(37 % of the make-up); the purge takes 185 kg/h of hydrogen, which is the price of rejecting
the ethane the dealkylation makes (55.7 kmol/h, 1.68 t/h) in a loop without a membrane or PSA.
Rejected: the first trial of 400 kg/h and 7 % purge (H2/hydrocarbon 4.65, 285 kg/h of hydrogen
to fuel gas); a hydrogen recovery unit on the purge (not justified at the concept stage).
Assumptions: the nitrogen of the make-up would build up slowly and leave with the purge; not
modelled.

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
desorbent; both bottoms return through the cooler E-203 and the drum D-201, whose make-up S24
(0.75 kg/h, ASSUMED) equals the desorbent the products and the C9+ cut carry out in the
simulation (about 0.7 kg/h).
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
pointers; no content used). Simulated: p-xylene 99.76 wt%, o-xylene 99.29 wt%.
Reason: the o-xylene make follows the library's demand (phthalic-anhydride-1) and the splitter
keeps the isomerisation from carrying all the o-xylene; columns at 120 to 160 kPa(a) so that
MP steam reboils them.
Assumptions: column pressures and pressure drops ASSUMED (about 0.6 kPa per stage); no fired
reboiler on the splitter (the BREF's xylene columns usually have one; here MP steam, D-012).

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
wt% overhead, a toluene cut in the bottoms: 91.5 wt% toluene with 7.7 wt% C8 aromatics).
Reason: the benzene from the ethylbenzene (4.25 t/h) is a saleable product. The BREF describes
returning the deheptaniser liquid to the reformer's debutaniser so that the benzene is
recovered in the aromatics extraction; btx-1 is a separate library process, so this plant
makes its own benzene instead. The toluene cut is small (0.35 t/h) and is a by-product.
Rejected: recycling the C7- liquid to btx-1 (would change btx-1's balance and create a loop
between two library processes).
Assumptions: key specs as mole fractions in the products (DWSIM's shortcut convention),
ASSUMED; C-402's tight C8 spec (0.05 mol% ethylbenzene overhead) keeps the C8 losses to the
toluene cut at 27 kg/h.

## D-010 Utilities, drives and approaches (2026-12-12)
Decision: HP steam 4200 kPa(a) (526.4 K) for reboilers with bottoms above about 470 K (C-201,
C-202, C-401); MP steam 1500 kPa(a) (471.4 K) for C-101, C-102, C-402 and the adsorber feed
heater E-201; LP steam 450 kPa(a) (420.8 K) for C-403; cooling water 298/308 K with 5 K least
approach; fired heat for H-301 counted as heat absorbed. Pumps at efficiency 0.65, the
recycle compressor at 0.75 isentropic; electric drives. All ASSUMED.
Reason: the library's usual concept utility levels (hda-1, btx-1).
Assumptions: p-xylene melts at 286.15 K (chemicals 1.5.2), below the cooling-water supply, so
the p-xylene condenser and cooler cannot freeze it at design (a minimum cooling-water
temperature control would be needed in winter, not designed). Only the pumps and the
compressor are counted as power; other consumers are a cut-off (lca/lca.yaml).

## D-011 Simulation model (2026-12-12)
Decision: the flowsheet is solved by DWSIM 9.0.5 (cheme process simulate) on Peng-Robinson.
Tears: S53 (isomerate), S32 (recycle gas), S34 (E-301 cold outlet). The desorbent drum D-201
is excluded from DWSIM, as cumene-1 does with its benzene drum: S12 is set, DWSIM computes the
recovered desorbent S23, and D-201's balance (68 000.9 in, 68 000 out, kg/h) checks the
make-up. Columns: C-101, C-202, C-401, C-402 and C-403 are shortcut columns (key specs are
mole fractions in the products); C-102 and C-201 are rigorous. Reflux ratios at least 1.3 x the
Underwood minimum DWSIM reports, more where lower ratios failed in the recycle iterations
(C-101 3.0 at a minimum of 1.38; C-402 12 at 7.4).
Why the mixed column models:
- C-201 as a shortcut returned no usable minimum reflux (m- and o-xylene traces between the
  keys); rigorous it converges (40 stages, reflux 2.3, 1.3 x a minimum of about 1.75 scaled from
  C-202, bottoms 175.3 kmol/h = the desorbent in the extract).
- C-102 as a shortcut returned bottoms whose mole fractions add up to 0.985; rigorous it
  converges.
- C-101 rigorous (66 to 80 stages, reflux 3.0 to 3.5) stopped on DWSIM's mass-balance
  tolerance for the toluene trace (relative error 0.04 to 0.05 against 0.001), so it stays a
  shortcut; its bottoms' fractions add up to 0.9991, which is why the plant closes within
  8 kg/h (0.04 %) and C-101 and C-102 each show about +5 kg/h inside the tolerance.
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

## D-012 No heat integration (2026-12-12)
Decision: every reboiler on steam and every condenser on cooling water; only the feed/effluent
exchanger E-301 recovers heat (18.8 MW).
Reason: concept stage; the integration is a design step of its own.
Consequence: 49.6 MW of steam (19.1 HP, 29.6 MP, 0.9 LP), 2.6 MW fired and 53.3 MW to cooling
water, about 3.0 MWh of steam per t of p- and o-xylene: above the LVOC BREF's 1757 to 2854 kWh
per t total for BB3 units (Table 4.3). Real xylene loops run the splitter at pressure and reboil
the extract and raffinate columns with its overhead (the splitter condenser alone rejects
21.5 MW); that integration would roughly halve the steam. The benchmark binding records this
(benchmarks/aromatics.yaml).

## D-013 LCI: functional unit, allocation, links and gaps (2026-12-12)
Decision: functional unit 1 kg p-xylene (S17); co-products o-xylene, benzene, the toluene cut,
the C9+ aromatics and the fuel gas; energy (LHV) allocation with mass as a comparison
(p-xylene 48.0 % by energy, 49.1 % by mass). LHVs from the formation enthalpies of
materials.yaml on a gas basis, by the simulated compositions (lca/lca.yaml).
Reason: docs/system-model.md: no subdivision (one loop serves all products); the fuel gas is an
exported fuel, which the system model allocates by energy; step 3 (WBCSD price ratio) needs
prices, and no open dated prices of the six outputs were sourced, so the choice is a recorded
deviation (allocation.deviation), as hda-1 (energy) and btx-1 (mass) record theirs.
Links in the Atlas (lca/mappings.yaml): mixed xylenes to btx-1 product:XYLENES (the stream
this feed is), make-up hydrogen to hydrogen-1 product:H2, fired heat to heat-natural-gas,
HP/MP/LP steam to steam-heat; electricity and cooling water through the shared mappings.
Gaps: the desorbent make-up (p-diethylbenzene, 0.065 g per kg p-xylene: no library producer,
no shared entry), the isomerisation catalyst and the adsorbent (not quantified, recorded as
cut-offs), the clay and the rerun column (left out, D-002).
Assumptions: the heater's combustion is inside the heat background; fugitive emissions not
estimated.

## D-014 Consumers linked to this producer (2026-12-12)
Decision: terephthalic-acid-1 feed:PX (0.655 kg/kg) links to this dataset's product:PX and
phthalic-anhydride-1 feed:OX (0.9495 kg/kg) to product:OX, through their own
lca/mappings.yaml (`dataset: {path, product}`), replacing the recorded gaps.
Reason: the grades match: terephthalic-acid-1 takes p-xylene of the 99.7 % grade, this plant
makes 99.76 wt%; phthalic-anhydride-1 takes o-xylene, this plant makes 99.29 wt%. No market
file: like the hydrogen-1 links, the products are linked at the plant gate.
