# Design decisions

Fischer-Tropsch e-fuels (e-kerosene with e-diesel and naphtha) from CO2 and electrolytic
hydrogen, concept stage (issue ChemE-as-Code/process-library#650, coverage item `e-fuels`,
variant `rwgs-ft`, rank 45). This entry replaces the manifest-only Tier 1 dataset of the same
folder (D-013). One entry per decision: what was decided, why, what was rejected, and what it
assumes. The numbers live in the YAML files and in `scripts/balance.py`; this file keeps the
reasons.

## Source register

The sources read for this entry and the packages queried for property values. Facts and numbers
are restated in our own words with their locator; no table, figure or text is copied.

| id | source | access | what it gives here |
|---|---|---|---|
| SRC-1 | König, D.H., Baucks, N., Dietrich, R.-U., Wörner, A. (2015) Simulation and evaluation of a process concept for the generation of synthetic fuel from CO2 and H2. Energy 91:833-841, doi:10.1016/j.energy.2015.08.099; accepted manuscript, DLR elib 98357 (read 2026-12-03) | open manuscript, facts only; its tables and figures are not in the manuscript | Section 2: 100 MW (LHV) of hydrogen to the plant; CO2 at 0.1 MPa and 20 C compressed to 2.5 MPa; fresh feed, external recycle and steam to the RWGS; knock-out; internal recycle; FT feed heated to 225 C; flashes; hydrocracker; product condensates. Section 3: Aspen Plus, equilibrium-based reactions, 0.3 MPa recycle pressure drop, n-alkanes CH4 to C30 plus C32 and C36, Peng-Robinson. Section 3.2: RWGS in a reformer with nickel catalyst tubes, Gibbs reactor at 900 C and 2.5 MPa, 5 mol% steam against coking, knock-out at 30 C, burner fired with the plant's own gases (adiabatic Gibbs), flue gas out at 150 C, fuel-gas split set by the RWGS heat. Section 3.3: LTFT on cobalt, alkanes only, ASF eq. 7, the FT reaction eq. 8 (-152 kJ/mol per CH2), internal recycle set by the reactant share, H2/CO by the fresh CO2; flashes at 150, 70, 40 and -15 C; hydrocracker at 6.0 MPa and 350 C as a yield reactor. Section 4.1: 3.01 t/h hydrogen (33,370 Nm3/h) including the hydrocracker's; PEM at 4.3 kWh/Nm3, 144.1 MW DC, 150.1 MW AC; 22.9 t/h CO2; RWGS heat 11.5 MW from the burner, 3.9 t/h fuel gas, 24.2 t/h air, 28.1 t/h flue gas; 5.5 t/h (1260 bbl/d) of liquid fuels, 67.1 MW (LHV); FT heat 21.86 MW to 40.6 t/h of steam at 225 C and 2.0 MPa. Section 4.2: cooling 44.9 MW, 1.1 MW cooling-water pumping, 0.5 MW refrigeration. Section 4.3: PtL efficiency 43.3 %, carbon conversion 73.7 %, chemical conversion efficiency 66.8 %, R_FTS 5.44, R_TOTAL 6.03; utility losses 2.1 %. Conclusion: 25.7 MW of excess steam |
| SRC-2 | Albrecht, F.G., König, D.H., Baucks, N., Dietrich, R.-U. (2017) A standardized methodology for the techno-economic evaluation of alternative fuels - A case study. Fuel 194:511-526, doi:10.1016/j.fuel.2016.12.003; accepted manuscript, DLR elib 109190 (read 2026-12-03) | open manuscript, no licence stated; facts only | Manuscript p. 17: FT needs H2/CO above 2; ASF on moles, eq. 9. P. 20: cobalt LTFT modelled with alpha = 0.85, methane yield set to w1 = 0.12, alkanes C1 to C30 plus C32 and C34, 230 C and 25 bar, per-pass CO conversion 40 %, reactants (H2 + CO) in the FT feed limited to 50 % by the internal recycle (fixed bed); rWGS at 900 C, Gibbs. P. 21: hydrocracker at 350 C and 60 bar. Table 7 (p. 25): PtL X-to-liquid efficiency 50.6 %, overall plant 66.8 %, carbon conversion 98 % (oxy-fuel burner, tail gas recycled) |
| SRC-3 | Rojas Michaga, M.F., Michailos, S., Akram, M., Cardozo, E., Hughes, K.J., Ingham, D., Pourkashanian, M. (2022) Bioenergy with carbon capture and storage (BECCS) potential in jet fuel production from forestry residues: a combined techno-economic and life cycle assessment approach. Energy Convers. Manag. 255:115346, doi:10.1016/j.enconman.2022.115346; White Rose eprint 230536 (read 2026-12-03) | CC BY 4.0; facts only | Section 2 (hydrocracker of the FT wax): 50 bar, 277 C and 1.5 % of H2 in the reactor inlet stream for mild hydrocracking to middle distillates; complete wax conversion with an average product distribution of 50 % jet fuel, 30 % diesel, 15 % gasoline and 5 % light gases, by mass |
| SRC-4 | Rojas-Michaga, M.F., Michailos, S., Cardozo, E., Akram, M., Hughes, K.J., Ingham, D., Pourkashanian, M. (2023) Sustainable aviation fuel (SAF) production through power-to-liquid (PtL): A combined techno-economic and life cycle assessment. Energy Convers. Manag. 292:117427, doi:10.1016/j.enconman.2023.117427; White Rose eprint 232615 (read 2026-12-03) | CC BY 4.0; facts only | Section 2 (syncrude upgrading): naphtha C5 to C7, kerosene C8 to C16, diesel C17 to C20, C21+ to the hydrocracker. RWGS 700-1000 C in the literature, 850 C used; FT on cobalt at 240 C and 25 bar, 75 % CO per pass (kinetic model, no alpha). Section 3.1.1: carbon conversion 88.0 %, PtL 25.6 % (with DAC); its Table 4 prints 28.06 % for the same study and König et al.'s 73 % and 45 % |
| SRC-5 | Concawe (2022) E-Fuels: A techno-economic assessment of European domestic production and imports towards 2050. Report no. 17/22, https://www.concawe.eu/wp-content/uploads/Rpt_22-17.pdf (read 2026-12-03) | reproduction permitted with acknowledgement; facts only | P. 11: LTFT 190-250 C; LTFT with hydrocracking gives 37 % gasoline, 28 % diesel, 32 % kerosene and 3 % LPG; RWGS at 800 to 1,000 C and up to 30 bar, energy efficiency 83 %. Table 8 (p. 12), an allocated balance per kg of FT e-diesel: hydrogen 0.493 kg (RWGS 0.169, FT and hydrocracking 0.324), CO2 3.715 kg, gas burned 0.237 kg, water 2.971 kg, power 1.90 MJ, net heat 9.22 MJ. Executive summary (Figure I, p. 31 key messages): FT e-diesel and e-kerosene energy efficiency 42 % with DAC CO2 in 2050, up to 51 % with a concentrated CO2 source (fuel energy over all energy used, electrolysis and capture included) |
| SRC-6 | Zang, G., Sun, P., Elgowainy, A., Bafana, A., Wang, M. (2021) Environ. Sci. Technol. 55:3888-3897, doi:10.1021/acs.est.0c05893 (OSTI 1807679) | DOE public-access copy; facts only | The benchmarks that the Tier 1 entry recorded (benchmarks/synthetic-fuels.yaml), kept |
| SRC-7 | Swanson, R.M. et al. (2010) Techno-economic analysis of biofuels production based on gasification, NREL/TP-6A20-46587 | US government report; facts only | Printed p. 28: cobalt FT at 200 C and 25 bar, 40 % conversion per pass, alpha at least 0.85, H2/CO slightly above 2.1. A cross-check of D-003 and D-005 only |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (Caleb Bell, MIT) through `cheme chemistry thermo` and in scripts/balance.py | open-source packages; single values with their source (library ADR 0037) | Ideal-gas formation enthalpies (ATcT, CRC, API TDB), entropies and fitted heat capacities of process/materials.yaml; vapour pressures, heats of vaporization and liquid molar volumes of the lumps (thermo Chemical) for the flashes, liquid enthalpies and pumps |
| SRC-9 | Span, R., Wagner, W. (1996) J. Phys. Chem. Ref. Data 25, 1509 (CO2), and Wagner, W., Pruss, A. (2002) J. Phys. Chem. Ref. Data 31, 387 (IAPWS-95), as implemented in CoolProp 8.0.0 and chemicals 1.5.2 | open formulations, package values | The CO2 let-down (E-100), the process steam (E-106) and the water vapour pressure of the flashes |

Not read, so not used: the König et al. (2015) Fuel 159:289 supplement (its alpha and conversion
are in a table not in the open manuscript); de Klerk (2011) Fischer-Tropsch Refining and
Steynberg and Dry (2004), cited by SRC-1 for the process steps; Dieterich et al. (2020, Energy
Environ. Sci.), not reachable.

## Core and library models checked

- **Core's reactor models** (core 1.13.0): `reactor: equilibrium` is solved by propagate (as in
  hydrogen-1), and solves RWGS and methane reforming at 1173 K. With the hydrogenolysis of the
  C2+ hydrocarbons in the same equilibrium step it stops after 200 Newton steps (L-3), so those
  are a conversion step R101A ahead of it. The equilibrium step writes no duty (core#403, L-4).
  The FT reactor uses core's `selectivity:` model (key CO, per-pass conversion, kmol of each
  product per kmol of CO converted); with all eight lumps listed the system is overdetermined
  and core's exact check refuses the rounding, so the wax lump takes the remainder.
- **Petroleum pseudo-components**: core has none (core#44); the ASF product is carried as one real
  n-alkane per cut (D-005, L-2).
- **Library producers**: hydrogen-1 (SMR with PSA) and chlor-alkali-1 (by-product) make hydrogen;
  none makes it by water electrolysis. carbon-capture-1 makes dense-phase CO2 (15.3 MPa) in two
  datasets of the same grade: its MEA post-combustion plant and the high-purity vent dataset.
  demineralised-water-1 makes demineralised water. No library entry consumes kerosene, diesel or
  naphtha from this route (`processes/*/lca/mappings.yaml` searched).

## D-001 Route: RWGS, cobalt LTFT, wax hydrocracking, the DLR concept (2026-12-03)

Decision: the power-to-liquid concept of König et al. (SRC-1): CO2 and electrolytic hydrogen to a
reverse water-gas shift reformer at 900 C fired with the plant's own fuel gas, water knock-out,
cobalt low-temperature FT with internal and external tail-gas recycle, product recovery by
cooling and flashing, wax hydrocracking, and here a fractionator that delivers three cuts (D-007).
The electrolyser and the CO2 capture are outside the boundary (D-003).

Reason: the only open design read that states the whole flowsheet with its recycles, its
reformer and FT conditions, its capacity and its overall results (fuel, carbon conversion,
efficiencies, heats), so the model can be compared with it; the same DLR group's FT model
(SRC-2) gives the product distribution that the 2015 manuscript leaves in a table it does not
contain. It is the route of the coverage item's variant `rwgs-ft` and of the Tier 1 entry it
replaces.

Rejected:
- **Methanol to jet** (the coverage item's other variant `mtj`): another route and product slate;
  a separate entry.
- **Co-electrolysis (SOEC) to syngas**: it would move the RWGS into the electrolyser, which is
  outside the boundary here; no open balance of plant read.
- **Iron catalysts with direct CO2 hydrogenation or HTFT**: lighter, olefinic product, more CO2
  shift; the sources read model cobalt.
- **An electrically heated RWGS** (D-004).
- **Raw FT crude as the product** (D-007).

## D-002 Capacity and operating hours (2026-12-03)

Decision: 100 MW (LHV) of hydrogen to the synthesis, 3001.25 kg/h at the registry's 119.95 MJ/kg,
SRC-1's capacity basis; the hydrocracker's hydrogen comes on top (15.8 kg/h, D-006), as in SRC-1
section 4.1. 8000 h/a full-load equivalent (ASSUMED), with hydrogen storage between a fluctuating
electrolyser and the steady plant, as SRC-1's discussion proposes. Result: 4.99 t/h of fuels, 61.8
MW (LHV), 39.9 kt/a.

Rejected: a product-based capacity (SRC-1 sizes by hydrogen, which lets every figure be compared).

## D-003 Feeds: electrolytic hydrogen a gap, CO2 from carbon-capture-1's pipeline (2026-12-03)

Decision:
- **Hydrogen.** Dry electrolytic hydrogen at 3.0 MPa(a) and 313 K (ASSUMED; SRC-1 runs the PEM
  electrolyser at the plant's pressure). In the LCI it stays an open gap (`atlas: false`, D-011):
  the library has no electrolytic hydrogen producer. Revised 2026-12-13: the Atlas build links
  both hydrogen feeds to hydrogen-pem-electrolysis-1 (PEM water electrolysis on onshore wind,
  delivered at 3000 kPa(a), the pressure taken here; issue #117); core's own study still names no
  background for them.
- **CO2.** Dense-phase CO2 from carbon-capture-1 (99.95 mol%, 15.3 MPa, 303 K), let down to 2.9
  MPa(a) and heated to 313 K in E-100 with FT steam (isenthalpic let-down alone would end at
  about 266 K, Span-Wagner). In the Atlas build it links to the dataset on main,
  `co2-conditioning-ammonia-stripper-vent` (an ammonia plant's stripper vent, fossil carbon),
  as e-methane-1 does.
- **H2/CO = 2.1 in the FT feed**, held by the CO2 feed (design specification `co2`), as SRC-1
  sets it by the fresh CO2 (its value is in a table not in the manuscript; 2.1 ASSUMED, which
  SRC-7 gives as "slightly above 2.1" for cobalt).

Reason: pipeline CO2 needs no CO2 compressor (SRC-1 compresses from 0.1 MPa); letting it down to
the loop pressure costs only heat, which the FT steam supplies. carbon-capture-1 delivers the same
grade from its MEA post-combustion plant and from the high-purity vent dataset; the vent dataset
is linked, as e-methane-1 and salicylic-acid-1 do, and switching to the MEA dataset is a
consumer's choice (it carries about 3.6 GJ/t more steam). The Tier 1 entry kept the CO2 a gap because it took gas at 0.1 MPa; this design takes the
pipeline product instead.

Rejected:
- **hydrogen-1 as the hydrogen supply.** The task named it as the fallback when no electrolytic
  producer exists. It is steam methane reforming: linking it would make this an SMR-hydrogen FT
  fuel with roughly 10 kg CO2 per kg of hydrogen behind it, the wrong technology for an e-fuel.
  A correct gap is better than a doubtful link (CONTRIBUTING, "Gaps"), the same decision as
  e-methane-1 D-011 and as the Tier 1 entry. A library water-electrolysis entry would close it.
- **chlor-alkali-1's hydrogen**: a by-product of another process, not a supply for 100 MW.
- **The shared `hydrogen` market** (merchant, mostly fossil).
- **A CO2 gap** (the Tier 1 decision): the pipeline product fits this design.
- **CO2 at 0.1 MPa with compression** (SRC-1): no such library producer.

Assumptions: the electrolyser's traces of oxygen and water and the CO2's 500 ppm water are not
carried (the water is counted with the CO2).

## D-004 RWGS reformer: fired, equilibrium at 1173 K (2026-12-03)

Decision: the feed (CO2, hydrogen, external recycle, hydrocracker off-gas and 5 mol% steam,
design specification `steam`, SRC-1 section 3.2) is preheated in the feed-effluent exchanger E-101
to 653 K and in the furnace's convection coil E-102 to 873 K, and enters nickel-catalyst tubes in
the radiant section of a furnace H-101 fired with the loop purge and the fractionator's light ends
(D-008). In the tubes' inlet zone the recycled C2-C6 go to methane (R101A, conversion step,
complete); then RWGS and methane reforming reach their ideal-gas equilibrium at the outlet,
1173.15 K and 2700 kPa(a) (R101, core's equilibrium model). 70 % of the CO2 in the tubes is
converted; 5.1 mol% methane remains. The effluent is cooled in E-101, in the heat-recovery train
E-103 (hydrocracker feed heater, process steam generator, FT feed trim heater) and in the trim
cooler E-104, and the water is knocked out at 303.15 K (SRC-1: 30 C), V-101.

Reason: SRC-1 models the reformer as a Gibbs reactor at 900 C and the process pressure; the
equilibrium of RWGS and reforming is the same state for the species carried here (no coke, no
C2+ at 1173 K). Fired heating is SRC-1's and SRC-2's choice and the one that uses the purge that
the loop needs anyway; the hydrogenolysis step is an equivalent path to the same equilibrium
(L-3).

Rejected:
- **Electric heating of the reformer**: 15.3 MW more electricity, against which the purge would
  have no use except a flare or export; no open design read gives an electric RWGS at this
  scale. A sensible later case, since it would raise the carbon conversion (D-010).
- **Oxy-fuel firing with CO2 recycle** (SRC-2, 98 % carbon conversion): it needs the
  electrolyser's oxygen, outside the boundary, and a flue-gas recycle not modelled here.
- **An approach to equilibrium**: none read; SRC-1 cites equilibrium at high temperatures.

Assumptions: equilibrium reached (ASSUMED); no carbon formation (SRC-1: the steam suppresses
it); pressure drops ASSUMED (2.9 to 2.6 MPa(a) through the train).

## D-005 Fischer-Tropsch loop: cobalt slurry reactor, ASF alpha 0.85, recycles (2026-12-03)

Decision:
- **Reactor.** The fresh syngas and the internal recycle (M201) are heated against the FT
  overhead in E-204 and trimmed to 498.15 K (225 C, SRC-1) in E-201, and react in a cobalt
  slurry bubble column R-201 at 2.5 MPa(a) (SRC-1), cooled by boiling water.
- **Conversion and selectivity.** 40 % of the CO per pass (SRC-2) to n-alkane lumps with the
  ASF distribution of SRC-2: alpha = 0.85 on moles from C1, the methane yield set to 12 wt%, the
  other carbon numbers rescaled. Our split of that distribution over the cuts C1, C2, C3, C4,
  C5-C7, C8-C16, C17-C20 and C21+ (SRC-4's cut points) gives 12.0, 3.6, 4.5, 5.1, 16.1, 36.2,
  8.7 and 13.8 wt%. Each cut is one n-alkane lump whose carbon number is the cut's mole-average
  (n-hexane, n-undecane, n-octadecane, n-heptacosane); the selectivities carry each cut's
  carbon, so carbon and the cuts' masses are kept (L-2).
- **Feed composition.** 50 mol% H2 + CO in the FT feed, held by the internal recycle (design
  specification `loop`, SRC-2's rule), at H2/CO = 2.1 (D-003). Result: the internal recycle is
  4.41 times the fresh syngas by mass, R_FTS = 5.41 against SRC-1's 5.44.
- **Product recovery.** The wax is withdrawn at reaction conditions (V-201, the slurry
  filtration), the overhead cooled to 313.15 K (SRC-1's third flash at 40 C) and separated into
  tail gas, light oil and FT water (V-202). The split fractions of V-201 and V-202 come from an
  ideal flash in scripts/balance.py (Raoult's law over thermo's vapour pressures, the water an
  immiscible phase, the permanent gases, methane and ethane not dissolved, L-1); at 498 K and 2.5
  MPa 22 % of the wax lump leaves with the overhead and condenses in V-202.
- **Tail gas.** Recompressed by K-201 to 2.9 MPa(a) (SRC-1's 0.3 MPa loop pressure drop, rounded
  up) and split: 89.4 % internal recycle, 3.2 % purge to the fuel gas (D-008), the rest (7.4 %)
  external recycle to the reformer.

Reason: SRC-2 is the open model of the same DLR concept with its FT parameters stated; 0.85 lies in
SRC-1's 0.70-0.95 range for cobalt and is SRC-7's lower bound. A slurry bubble column is the
standard large cobalt LTFT reactor and holds the bed isothermal; the 50 % reactant rule is kept
because SRC-1's internal recycle ratio is reproduced with it.

Rejected:
- **A fixed bed** (SRC-2): the same model at this level; the slurry gives the isothermal reactor
  the model assumes.
- **SRC-1's chilled flash at -15 C and its column C-2**: the naphtha left in the tail gas returns
  to the reactor or the reformer, so no carbon is lost; the refrigeration (0.5 MW in SRC-1) is
  saved.
- **SRC-4's kinetic model** (75 % per pass): no alpha, a different reactor.

Assumptions: alkanes only, no olefins, alcohols or acids (SRC-1 and SRC-2 assume the same; L-2);
conversion independent of load and catalyst age.

## D-006 Wax hydrocracking to extinction (2026-12-03)

Decision: the wax (V-201's liquid and the fractionator's bottoms, P-301, P-302) with 1.5 wt%
hydrogen (design specification `hc-h2`; SRC-3's "1.5 % of H2 in the reactor inlet stream", read
as a mass fraction, ASSUMED reading) is heated to 550.15 K and hydrocracked in a fixed bed R-301 at
5.0 MPa (SRC-3: 277 C, 50 bar), completely, to 50 % kerosene, 30 % diesel, 15 % naphtha and 5 %
light gas by mass (SRC-3; the light gas as propane, ASSUMED). One lumped reaction carries these
yields on the lumps (its coefficients solved for C and H; 1.79 mol hydrogen per mol of wax,
0.95 wt% of the wax). The effluent is cooled to 313 K; its gas (96 mol% hydrogen) goes to the
reformer feed (V-301), its liquid to the fractionator. The hydrogen is compressed from 3.0 to 5.3
MPa(a) (K-301).

Reason: SRC-3 states conditions and yields for FT wax hydrocracking in an open, CC BY paper;
SRC-1's yield reactor takes its distribution from a paper not open. The off-gas to the reformer
keeps the excess hydrogen in the loop instead of burning it.

Rejected: SRC-1's 6.0 MPa and 350 C (no yields readable); a recycle-gas compressor (the off-gas is
small, 12.8 kg/h).

## D-007 Products: three cuts by a fractionator (2026-12-03)

Decision: the light oil and the hydrocracked liquid are heated to 573 K in the furnace's
convection coil E-303 and fractionated (T-301) into light ends (C3-C4 and the gases dissolved, to
the fuel gas), naphtha (C5-C7), kerosene (C8-C16) and diesel (C17-C20); the wax left in the oil
goes as bottoms back to the hydrocracker. Sharp cuts on the lumps (ASSUMED, each lump stands for
its cut); the condensers and product coolers reject 1.27 MW (scripts/balance.py: the feed's heat
less that of the cuts), no column model (L-1). Kerosene is the main product: synthetic paraffinic
kerosene before isomerisation, additives and certification (outside the boundary).

Reason: the task asks for e-kerosene, e-diesel and naphtha; the Tier 1 entry's single blend
could not be allocated. Upgrading at concept level follows SRC-1 and SRC-4.

Rejected: raw FT crude as the product (no defined fuel, and the cuts are what e-fuel studies
report); a column model (core has none for these lumps).

Result: 3060 kg/h kerosene (61.4 wt% of the fuels), 911 kg/h diesel (18.3 %), 1017 kg/h naphtha
(20.4 %). SRC-5 gives 32 % kerosene, 28 % diesel, 37 % gasoline and 3 % LPG for LTFT with
hydrocracking: our cuts (SRC-4's) put C8-C10 into kerosene, which SRC-5's split counts partly as
gasoline.

## D-008 Furnace, fuel gas and purge (2026-12-03)

Decision: the furnace H-101 burns the loop purge and the light ends completely with air (2 mol%
oxygen in the wet flue gas, design specification `air`, ASSUMED) preheated to 673 K in its
convection section (E-105). The purge fraction, 3.2 % of the tail gas, is set so that the radiant
section can deliver the tubes' heat (15.3 MW): the flue gas leaves it at about 1283 K, 110 K above
the tube outlet (ASSUMED approach), and the convection section takes it down through E-102,
E-303 and E-105 to a stack at about 428 K (SRC-1: 150 C). The feed-effluent exchanger stops at
653 K so that E-102 has enough duty. Core writes the convection heat to E-102 (Q2) from the
combustion balance; scripts/balance.py the radiant heat, the stack temperature and the bridgewall.

Reason: SRC-1 sets the fuel-gas split by the RWGS heat; a closed furnace balance alone allowed a
smaller purge (2.7 %, with the stack at 430 K) but left the flue gas at only about 1020 K after
the radiant section, below the 1173 K the tubes must reach. The bridgewall condition costs fuel,
and so carbon: it is the main reason why this design converts less carbon than SRC-1 (D-010).

Rejected: supplementary fuel (none on site in the boundary); electric reformer heating (D-004).

Assumptions: complete combustion; NOx and CO not estimated (emission exclusion
combustion-nox-co); the fuel gas, about 30 mol% CO2 and 12 mol% CO at 24.0 MW (LHV), burns
stably (to be checked with a burner vendor).

## D-009 Heat and electricity (2026-12-03)

Decision:
- **Heat.** The reformer effluent heats the reformer feed (E-101, 8.14 MW), the hydrocracker feed,
  the process steam and the FT feed trim (E-103, 3.45 MW); the FT overhead preheats the FT feed
  (E-204, 12.0 MW). The FT reaction heat (22.9 MW) raises steam, of which 1.49 MW heats the CO2
  let-down (E-100); the rest (21.4 MW) and the trim coolers' heat (E-104 17.5 MW from 749 K, E-202
  7.9 MW, hydrocracker and fractionator 1.5 MW) go to cooling water: 48.4 MW. The generic site
  has no steam user, so nothing is exported (as SRC-1's 25.7 MW of excess steam). A site that
  uses it would make that steam a co-product to allocate by energy (docs/system-model.md section
  2), never a credit.
- **Electricity.** Computed in scripts/balance.py: the recycle compressor K-201 1.06 MW
  (isentropic efficiency 0.75, drive 0.95, ASSUMED), the hydrogen compressor 5 kW, the wax pumps
  2.5 kW (efficiency 0.65), the air fan 48 kW: 1.12 MW, 0.224 kWh per kg of fuels. The
  cooling-water pumps and fans are in the cooling-water service of the LCI. No CO2 compressor
  (pipeline CO2) and no refrigeration (D-005).

Reason: concept-level heat integration on the sources' structure; a pinch study (skill
`heat-integration`) is the next step and would recover part of E-104's 749 K heat as steam.

Assumptions: exchanger approaches and pressure drops ASSUMED; the exchangers' heat-transfer
feasibility checked on terminal temperatures only (E-204 20 K at the hot end, 52 K at the cold
end).

## D-010 Key figures and comparison with the sources (2026-12-03)

| figure | this design | SRC-1 (König 2015) | others |
|---|---|---|---|
| hydrogen, t/h | 3.017 | 3.01 | |
| CO2, t/h | 23.04 | 22.9 | |
| liquid fuels, t/h (MW LHV) | 4.99 (61.8) | 5.5 (67.1) | |
| carbon in fuels / carbon in CO2 | 67.0 % | 73.7 % | SRC-2 98 % (oxy-fuel, tail gas recycled), SRC-4 88.0 % |
| fuel LHV / hydrogen LHV | 61.5 % | 66.8 % (chemical conversion efficiency) | |
| PtL efficiency with SRC-1's electrolyser (150.1 MW AC per 3.01 t/h) | 40.8 % | 43.3 % | SRC-5 up to 51 % with a concentrated CO2 source and 42 % with DAC (2050, capture included); SRC-2 50.6 % |
| reformer heat, MW | 15.3 radiant (+0.68 from the hydrogenolysis) | 11.5 | |
| furnace fuel, t/h | 4.77 | 3.9 | |
| FT heat, MW | 22.9 | 21.86 | |
| R_FTS | 5.41 | 5.44 | |
| cooling, MW | 48.4 | 44.9 (target) | |
| hydrogen per kg of fuels | 0.605 kg | 0.547 kg | SRC-5 0.493 kg per kg of e-diesel (allocated) |
| CO2 per kg of fuels | 4.62 kg | 4.16 kg | SRC-5 3.715 kg per kg of e-diesel (allocated) |

The design reproduces SRC-1's feed rates and FT loop and lies 9 % below its fuel output. The gap
is the furnace (D-008): the bridgewall condition burns 0.9 t/h more fuel gas than SRC-1's burner,
taken from the loop purge, and with it carbon and hydrogen. The PtL efficiency is ours, with
SRC-1's electrolyser figure and our plant power, not a value of any source. SRC-5's figures are
an allocated balance per kg of diesel with complete CO2 conversion assumed; SRC-2 recycles all
tail gas with an oxy-fuel burner. The benchmarks are in benchmarks/synthetic-fuels.yaml.

## D-011 LCI: per kg of kerosene, energy allocation, hydrogen a gap (2026-12-03)

Decision: a gate-to-gate foreground inventory per kg of kerosene (stream S41) from the design case,
cut-off system model. Three fuel co-products share the burdens by energy (LHV), the library's rule
for co-produced fuels (docs/system-model.md section 2, step 2; the curated entry
`allocation.e-fuels-1` in lci/mappings.yaml, rule physical-energy; ADR 0042: no output is linked to
a supply). The LHVs are those of the lumps from the formation enthalpies of process/materials.yaml
(kerosene 44.52, diesel 44.26, naphtha 45.10 MJ/kg): kerosene 61.3 %, diesel 18.1 %, naphtha
20.6 %; mass allocation gives almost the same. No steam or power is exported (D-009), so no utility
co-product. The hydrogen feeds stay open gaps of core's study; since 2026-12-13 the Atlas build
links them to hydrogen-pem-electrolysis-1 (D-003). The CO2 links to carbon-capture-1 and the
demineralised water to demineralised-water-1 in the Atlas build; electricity to the shared entry
(screened with the packaged UK factor as a proxy); the reaction water to the shared wastewater
entry by mass; cooling water as heat rejected. The furnace's CO2 is fossil (carbon-capture-1's
CO2 is from natural gas), declared in carbon_accounting; the products' carbon is reported as
carbon from captured CO2 (CCU).

Result: 1.57 kg CO2-eq per kg of kerosene (lca/results.md): 1.52 the furnace's CO2 and 0.04 the
electricity. It is not a footprint of e-kerosene: the hydrogen (0.98 kg per kg of kerosene before
allocation, about 50 kWh of electrolysis per kg of hydrogen at SRC-1's 4.3 kWh/Nm3 and 96 %
rectifier) and the captured CO2 are left out of the numbers here.

Open inputs (not inventoried, not cut off): the catalysts. The cobalt FT catalyst (cobalt is a
critical raw material, never cut off), the nickel reformer catalyst and the hydrocracking catalyst
have no open charge, life or make-up rate read; each is added once sourced.

Rejected: linking the hydrogen to hydrogen-1 (D-003); a single blended product (the Tier 1
decision, D-013); system expansion with credits (substitution variant only).

## D-012 Hazards (concept)

- **Hydrogen and syngas under pressure.** Hydrogen at 3.0-5.3 MPa, syngas and tail gas with up to
  26 mol% CO at 2.5-2.9 MPa: flammable over a wide range and, for CO, toxic. Fuel gas header (12
  mol% CO) the same. CO detection, a closed purge and flare system and hydrogen-rated materials
  are basic-engineering items.
- **Metal dusting and carbonyls.** CO-rich gas between about 700 and 1100 K (E-101, E-103) attacks
  steels by metal dusting; below about 470 K CO can form nickel carbonyl with the reformer
  catalyst during start-up and shutdown. Both set materials and purging procedures.
- **FT reactor.** Strongly exothermic (22.9 MW); a loss of cooling water raises the temperature,
  which shifts the selectivity to methane and raises the heat release further. The slurry's heat
  capacity slows this; independent high-temperature trips on the cooling and the feed are needed.
  Spent cobalt catalyst in wax is pyrophoric when exposed to air.
- **Reformer and furnace.** Tube rupture into the firebox releases syngas into flame; low-calorific
  fuel gas (30 mol% CO2) needs burner management with flame monitoring.
- **Dense CO2.** The 15.3 MPa supply and the let-down: a cold, heavier-than-air release that
  displaces oxygen; relief on the low-pressure side for a failed-open let-down valve.
- **Wax handling.** FT wax (the C21+ lump) solidifies below roughly 320-370 K: the wax withdrawal,
  the filters, P-301, P-302, the hydrocracker feed and the fractionator bottoms need trace heating
  and insulation, and a heating failure or a cold start plugs lines and filters (blocked outlets,
  overpressure on restart). Draining and flushing with a light oil before shutdown, and keeping the
  slurry suspended (catalyst settling) are procedures for basic engineering.
- **High-temperature hydrogen attack.** Hydrogen at 550 K and 5.0-5.3 MPa in the hydrocracker,
  and the hydrogen-rich reformer feed and effluent at up to 1173 K and 2.7-2.9 MPa, are in the
  range where carbon steels suffer high-temperature hydrogen attack: materials by API RP 941
  (Nelson curves) in basic engineering, not carbon steel by default.
- **Products.** Naphtha (flash point below ambient) and kerosene are flammable liquids; storage
  under the usual hydrocarbon rules.

HAZOP, relief and dispersion are not done at the concept stage.

## D-013 The Tier 1 dataset of the same product, removed (2026-12-03)

Decision: `lca/datasets/fischer-tropsch-fuel-rwgs-co2-h2.yaml` (a hand-written per-t dataset of the
blended FT fuel from SRC-1, with its burner flue gas closed over an ASSUMED n-dodecane) is
removed: it describes the same plant and product, now modelled and split into cuts. Its sources
(SRC-1, SRC-6) are kept above and its benchmarks rebound to the generated dataset. The registry
entry `fischer-tropsch-fuel` stays (no other product of the library replaces it).

## Core limits

- **L-1** No flash or column model for these lumps in core's propagate: V-101, V-201, V-202,
  V-301 and T-301 are component separators. Their fractions come from scripts/balance.py's ideal
  flash (Raoult's law, water immiscible, permanent gases not dissolved), iterated with propagate
  by hand until they agree to 1e-4; T-301 has sharp cuts. Gas solubility in the oil and water
  (CO2 in FT water) is neglected.
- **L-2** No pseudo-components (core#44, commented): the ASF distribution is carried as one
  n-alkane per cut at the cut's mole-average carbon number; no olefins or oxygenates; the heavy
  lumps' properties (C18, C27) are thermo's estimates (C27 heat capacity by Joback).
- **L-3** Core's equilibrium step does not converge (200 Newton steps) with the C2+ hydrogenolysis
  reactions at 1173 K; they are a conversion step ahead of it (core#420, opened for this).
- **L-4** The equilibrium step writes no duty (core#403): the reformer's radiant heat Q1 comes from
  scripts/balance.py on core's ideal-gas data.
- **L-5** No furnace model for a fired process heater: the bridgewall and stack temperatures and
  the radiant/convection split are the script's (D-008); the purge fraction is set by hand.
- **L-6** Steady state at one load point: no start-up, catalyst reduction, part load or
  electrolyser fluctuation (SRC-1's discussion).
