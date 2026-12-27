# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Issue: ChemE-as-Code/process-library#1739 (cyclohexane by catalytic hydrogenation of benzene).
Run of 2026-12-17 (concept: design basis to a balanced and simulated PFD and a preliminary
gate-to-gate LCI). Starting library commit 147b2e55 (origin/main), cheme-as-code 1.17.0 at core
commit b20bbccd (the commit pinned in .github/workflows/validate.yml), DWSIM 9.0.5 (Docker image),
thermo 0.6.1 and chemicals 1.5.2 as bundled with cheme.

## Sources

The documents read for this entry are open (the BREF, the EPA report, the patents, PubChem and,
since the review of 2026-12-17, the CC BY 4.0 Rotterdam dataset with its attribution in NOTICE.md):
facts and numbers, in our own words, each cited where it is used. Two further kinds of source are
single facts with their source, not open data: the property values the `chemicals`/`thermo`
packages carry from licensed works (SRC-CHEM, library ADR 0037) and the standard chemical
exergies of Szargut et al. (SRC-SZ, a licensed book; values known, not re-read; ADR 0056). No
encyclopedia (Ullmann's, Kirk-Othmer or other Wiley works), no licensed database and no
published flowsheet was opened for data.

| id | source | used for |
|---|---|---|
| SRC-BREF | European Commission JRC (2017) LVOC BREF, JRC109279 / EUR 28882 EN, chapter 4 (cyclohexane) | route, temperature and pressure window, catalysts, excess hydrogen with recycle compressor and purge, stabiliser, off-gas to fuel, spent catalyst to metal reclaiming |
| SRC-EPA | US EPA (1998) EPA-454/R-98-011, section 5.2 (cyclohexane production) | reactors with steam generation, nickel and platinum catalysts, stabiliser, product above 99.9 %, US plant sizes |
| SRC-P912 | US 4,108,912 A (Idemitsu Petrochemical, 1978), Two-stage hydrogenation of benzene to form cyclohexane using nickel catalyst | multitubular nickel reactors with steam on the shell, about 160 C and 20 kg/cm2 g, hydrogen 1.8 times the theoretical, product purity |
| SRC-P805 | US 6,153,805 A (YPF, 2000), Process for obtaining cyclohexane by catalytic benzene hydrogenation | gas phase over platinum on alumina (its background), inlet 200 C, 30 kg/cm2, methylcyclopentane growing above 300 C, methylcyclohexane from the toluene of the feed |
| SRC-P049 | US 3,387,049 A (Air Products, 1968), Catalytic hydrogenation of aromatic hydrocarbons | adiabatic zones with liquid cyclohexane recycle (the rejected alternative heat removal); its worked example (363 mol benzene and a make-up of 1200 mol hydrogen per 362 mol cyclohexane) as an unbound check of the feeds per kg (D-013, benchmarks/aromatics.yaml) |
| SRC-P489 | US 3,597,489 A (IFP, 1971), Manufacture of naphthenic hydrocarbons by hydrogenation of the corresponding aromatic hydrocarbons | liquid-phase main reactor with vapour finishing (the rejected route), per-pass conversion above 99 % |
| SRC-P187 | US 3,146,187 A (Phillips Petroleum, 1964), Catalytic hydrogenation of benzene | vapour phase over nickel, heat of reaction |
| SRC-P496 | US 4,731,496 A (Chinese Petroleum Corp., 1988), Process for the hydrogenation of benzene to cyclohexane | its background: liquid-phase nickel and platinum processes need benzene with below 1 ppm sulfur; taken as ASSUMED for this gas-phase nickel bed (design basis, D-012) |
| SRC-RDAM | Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024) Representative model of the Port of Rotterdam input data, 4TU.ResearchData, doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545 (CC BY 4.0; paper doi:10.1007/s43615-024-00410-5), node A2 "Cyclohexane" of node_data.json and its links in material_links.json, read 2026-12-17 | comparison per kg (D-015) and the benzene and hydrogen benchmarks; attribution in NOTICE.md |
| SRC-CHEM | chemicals 1.5.2 and thermo 0.6.1 packages of core's environment (C. Bell and contributors, MIT), through `cheme chemistry thermo`: gas formation enthalpies from chemicals' Active Thermochemical Tables data (`ATCT_G`: benzene, toluene, H2, N2, cyclohexane) and its packaged CRC Handbook table (`CRC`: methylcyclohexane, methylcyclopentane); standard entropies from the CRC Handbook table (`CRC`: benzene, H2, N2), the Yaws table (`YAWS`: toluene, methylcyclopentane) and the NIST WebBook (`WEBBOOK`: cyclohexane, methylcyclohexane); ideal-gas cp fitted to thermo's TRC ideal-gas correlation (`TRCIG`) or to CoolProp's Helmholtz fits (`HEOS_FIT`: H2, N2); critical constants from CoolProp (`HEOS`), IUPAC and PSRK tables; steam from IAPWS-95; the CRC Handbook and Yaws are licensed books and the other underlying works were not read here | printed per component in process/materials.yaml; formation enthalpies, ideal-gas heat capacities, IAPWS-95 steam, equilibrium (scripts/hand_balance.py) | open-source packages queried 2026-12-17; single values, facts only; not open data (library ADR 0037); the underlying works were not read here |
| SRC-SZ | Szargut, J., Morris, D. R., Steward, F. R. (1988) Exergy analysis of thermal, chemical and metallurgical processes, Hemisphere (a licensed book) | standard chemical exergies of C and H2 for the exergy allocation; values known, not re-read in this run; facts (ADR 0056) |

## Route and boundary memo

**Route.** C6H6 + 3 H2 -> C6H12, strongly exothermic (-205 kJ/mol in the ideal gas at 298 K,
about 2.4 MJ per kg of cyclohexane) and with its equilibrium far on the product side below about
530 K at the loop pressure (scripts/hand_balance.py). Side reactions are the isomerisation to
methylcyclopentane (MCP), which grows with temperature, and the hydrogenation of the toluene that
comes with the benzene to methylcyclohexane (MCH).

**Plant boundary (battery limits).** From benzene (hda-1 grade) and make-up hydrogen (hydrogen-1
PSA grade, at the loop pressure) at the battery limit to liquid cyclohexane, a loop purge and a
stabiliser off-gas to the site fuel gas, and 600 kPa(a) steam exported to the site header.
Outside: benzene and hydrogen production, storage, the fuel-gas users, utility generation, flare.
Utilities cross the boundary as energy streams (power and LP steam in, export steam and cooling
water out).

```
 benzene ─> P-101 ─┐
 hydrogen ─────────┤ M-101 ─> E-101 ─> R-101 (steam raised) ─> E-101 ─> E-102 ─> V-101
                   │                                                         │gas   │liq
                   └──────── K-101 <─ SP-101 (96 % recycle, 4 % purge) <─────┘      │
                                                                                    v
           product <─ E-201 <─ M-201 <─ V-201 <─ E-202 (LP steam) <─ VLV-101 <──────┘
                                  ^        │gas
                                  └ V-202 <┘ E-203 ─> off-gas
```

## Decisions

### D-001 Gas-phase hydrogenation over nickel in a steam-raising multitubular reactor (2026-12-17)
Decision: one base case, the gas-phase route: benzene and excess hydrogen vaporised and passed
through the catalyst-filled tubes of a multitubular reactor, boiling water on the shell taking
the reaction heat as steam (SRC-BREF, SRC-EPA, SRC-P912, SRC-P805).
Reason: the open sources describe this arrangement with the most numbers (conditions, hydrogen
ratio, steam raising, product purity); it maps onto DWSIM unit operations without approximation
(a conversion reactor with a duty, a flash, a recycle compressor); and the shell-side steam is a
clean co-product for the LCI.
Rejected: the liquid-phase route with a slurry or trickle main reactor and a vapour-phase
finishing reactor (SRC-P489): two-phase reactor models are not available in DWSIM's conversion
reactor and the open detail on its heat removal is thinner. Adiabatic beds with cyclohexane
recycle as the heat sink (SRC-P049): no steam export, larger recycle; kept as a known variant.

### D-002 Capacity and product specification (2026-12-17)
Decision: 100 kt/a cyclohexane at 8000 h/a (12.5 t/h; 12.51 t/h solved), ASSUMED; product at
least 99.8 wt% cyclohexane (ASSUMED floor), solved 99.86 wt%.
Reason: 100 kt/a hydrogenates the benzene of a plant the size of hda-1 and lies within the US
plant sizes of SRC-EPA (about 90 to 300 kt/a). The purity is set by the feed: the 0.1 mol%
toluene of hda-1's benzene leaves as MCH (0.12 wt%), which no stabiliser removes.
Rejected: the 99.9 % and more of SRC-EPA and SRC-P912 as the design value: they need a purer
benzene than hda-1 gives (open item I-02).

### D-003 Feeds and grades (2026-12-17)
Decision: benzene 99.9 mol% with 0.1 mol% toluene, 150 kPa(a), 40 C, from hda-1 (its product
grade); make-up hydrogen 99.9 mol% with 0.1 mol% nitrogen, 2850 kPa(a), 40 C, from hydrogen-1
(PSA product, delivery pressure ASSUMED at the loop pressure so no make-up compressor is needed).
Reason: these are the library's own suppliers, so the LCI links to them; SRC-BREF asks for
benzene of at least 98 wt% with low sulfur, which hda-1's product meets. Nitrogen stands for the
inerts of a PSA product and is what the purge has to remove.
Assumptions: sulfur-free benzene (nickel poisons on sulfur; no guard bed in the model, I-06).

### D-004 Reactor conditions and hydrogen ratio (2026-12-17)
Decision: reactor inlet 443 K (170 C) after the feed/effluent exchanger, outlet 503 K (230 C),
2800 kPa(a) at the inlet; hydrogen at the inlet about 1.75 times the stoichiometric need (aimed
at 1.8, SRC-P912; the converged loop gives 1.75, stream S6), all ASSUMED within the sources.
Reason: SRC-BREF gives 80 to 300 C and about 30 bar; SRC-P912 runs at about 160 C and
20 kg/cm2 g, SRC-P805 at 200 C inlet and 30 kg/cm2. Keeping the outlet below about 230 C keeps
the MCP isomerisation low (SRC-P805) and the equilibrium benzene in the ppm range. A 443 K inlet
leaves a 60 K approach on the hot side of E-101 (the first trial at 453 K was tighter than
needed).

### D-005 Conversion and selectivity (2026-12-17)
Decision: 0.9999 of the benzene converted per pass, of which 1 in 10 000 to MCP; toluene 0.9999
to MCH (process/reactions.yaml), ASSUMED.
Reason: SRC-P489 reports more than 99 % per pass and ppm benzene after finishing; SRC-EPA puts
the benzene in the product below 500 mg/l; SRC-P805 reports MCP below 100 ppm with inhibition and
above 700 ppm without it, rising above 300 C. At 503 K the equilibrium allows about 1.5e-6 of the
benzene (scripts/hand_balance.py), so the conversion is the catalyst's, not the equilibrium's.
Result: about 90 ppm benzene and 100 ppm MCP in the product.

### D-006 Hydrogen loop and purge (2026-12-17)
Decision: high-pressure separator V-101 at 313 K and 2600 kPa(a); 96 % of its gas recompressed by
K-101 to the loop pressure and recycled, 4 % purged to fuel gas (ASSUMED).
Reason: SRC-BREF names a recycle compressor and a purge to hold the inerts; the 4 % purge holds
nitrogen at about 2.5 mol% in the loop at the 1.75 ratio, and loses about 3 % of the make-up
hydrogen (2.9 %; about 3.5 % with the stabiliser off-gas, 0.55 %, and the hydrogen dissolved in
the product, 0.03 %; scripts/hand_balance.py: hydrogen used/fed 0.9655). The make-up of 0.0757 kg
per kg of cyclohexane is the mass of the 99.9 mol% gas, of which 1.4 wt% is nitrogen: 0.0746 kg
is hydrogen, 3.8 % above the stoichiometric 0.0719 kg (amended 2026-12-17 after review: the
earlier "about 5 %" compared the gas mass with pure hydrogen). Purge recovery (a membrane or PSA
back to hydrogen-1) is not modelled (I-04).

### D-007 Stabilisation as one heated flash (2026-12-17)
Decision: the HP separator liquid is let down to 320 kPa(a) (VLV-101), heated on LP steam to
385 K (E-202), flashed (V-201), the flash vapour cooled to 313 K (E-203) and separated (V-202);
the V-202 liquid joins the V-201 liquid (M-201) and the product is cooled to 313 K (E-201).
Reason: the stabiliser of SRC-BREF and SRC-EPA strips the dissolved hydrogen and nitrogen. One
equilibrium stage with a partial condenser on its vapour stands for it. DWSIM's shortcut column
placed the hydrogen-rich overhead condenser at 25 K, and its rigorous column did not converge
(D-011), so the column is replaced by the flash pair, which converges and closes.
Result: 19 ppm hydrogen in the product, an off-gas of 30 kg/h with 9 mol% cyclohexane.
Rejected: keeping the unconverged column; a pure hydrogen strip with no condenser (it would lose
far more cyclohexane to fuel gas).

### D-008 Steam export at 600 kPa(a) (2026-12-17)
Decision: the reactor shell raises saturated steam at 600 kPa(a) (432 K) with a 10 K minimum
approach to the reactor inlet, exported in full (product STX); the stabiliser heater takes
450 kPa(a) site LP steam (feed LPS).
Reason: SRC-P912 and SRC-EPA raise steam on the reactor shell; with the tube side between 443 K
and 503 K, 600 kPa(a) is the highest common header the inlet end still drives. The first trial at
1000 kPa(a) (453 K) was dropped because it pinched the inlet end.
Assumptions: the steam is counted as the reactor duty at one level; the boiler feed water
pre-heat and blowdown are outside the boundary. Using part of the export in E-202 would net
the LP steam import off (I-03); it is kept as import and export for a clear inventory.

### D-009 Utilities and approaches (2026-12-17)
Decision: cooling water 25/35 C with a 10 K minimum approach, so process coolers end at 313 K;
LP steam 450 kPa(a), 420.8 K; electric drives (ASSUMED).
Reason: common concept-stage utility levels; none is critical for the balance.

### D-010 Machines (2026-12-17)
Decision: P-101 at 65 % and K-101 at 75 % isentropic efficiency, motors 95 %, ASSUMED; pressure
drops of 50 kPa per exchanger side in the loop, 100 kPa over the catalyst tubes and 10 kPa in the
stabiliser exchangers, ASSUMED (process/simulation.yaml).
Reason: the power is 0.4 % of the energy streams; the error does not move the inventory.

### D-011 DWSIM model, trials and limits (2026-12-17)
Decision: Peng-Robinson for the whole flowsheet; two tears (S4 recycle gas, S7 reactor outlet);
R-101 a conversion reactor at a fixed outlet temperature with its duty sent to STX.
Trials recorded: (1) shortcut column for the stabiliser: condenser at 25 K, unphysical with a
hydrogen-rich overhead; (2) rigorous column, no condenser, duty and flow specifications:
mass-balance error 0.42 on hydrogen and failed convergence; partial condenser with vapour flow:
reboiler 600 kW left 0.26 % benzene error, 620 kW hit the iteration limit, 700 kW boiled 1.2 t/h
overhead; replaced by the flash pair (D-007). (3) E-101 cold outlet 453 K -> 443 K (D-004).
(4) export steam 1000 -> 600 kPa(a) (D-008).
Known limits: the binary interaction parameters were not set by hand; DWSIM uses its own
Peng-Robinson table. The table embedded in DWSIM 9.0.5 (the ChemSep set, read from
DWSIM.Thermodynamics.dll of the cheme-dwsim:9.0.5 image on 2026-12-17) holds kij for H2/N2,
H2/toluene, N2/benzene and benzene/cyclohexane, and none for H2 or N2 with cyclohexane,
methylcyclohexane or methylcyclopentane, nor for H2/benzene: those pairs run at kij = 0 (so
simulation.yaml keeps `interaction_parameters_available: false`). Peng-Robinson is not
benchmarked here for hydrogen in C6 hydrocarbons, so the dissolved hydrogen, the purge and the
off-gas compositions are approximate (I-01). The core check
`sim-utility-level` still flags R-101 against STX: it reads the cooled reactor (443 K in, 503 K
out) as a stream being heated, as for cumene-1 and ethylbenzene-1; the steam level is physically
below the whole tube side except at the inlet end, where the 10 K approach holds. The
formation-data note (38 kW) is inside the 85 kW tolerance. Plant energy closure 0.1 kW, reactor
closure 0, mass 12 592.5 kg/h in and 12 592.3 kg/h out.

### D-012 Catalyst (2026-12-17)
Decision: supported nickel, about 6 t charge, 6-year life, about 1 t/a on average (ASSUMED),
counted in the LCI as nickel metal (an upper bound on the nickel content) and sent to a metals
reclaimer at its end of life (SRC-BREF: spent hydrogenation catalysts go to metal recovery).
Reason: no open source read here gives a charge per tonne of product, so the charge and life are
an ASSUMED order of magnitude; at 0.01 g per kg of cyclohexane the choice does not move the
inventory beyond the nickel line itself. The benzene is taken as sulfur-free: US 4,731,496 A
(background) reports that liquid-phase nickel and platinum processes need benzene with below
1 ppm sulfur; the same limit is ASSUMED for this gas-phase nickel bed, and a sulfur guard is
outside the boundary (I-06).

### D-013 LCA: functional unit, allocation, cut-offs, benchmarks (2026-12-17)
Decision: gate-to-gate, 1 kg cyclohexane (product CYHP); exergy allocation between cyclohexane
(46 413 kJ/kg, SRC-CHEM and SRC-SZ) and the exported steam (1098 kJ per kWh delivered at
600 kPa(a), IAPWS-95, scripts/hand_balance.py): 98.5 % and 1.5 %. Purge and off-gas go to the
site fuel gas: the energy-recovery cut-off. Fugitive leaks, storage tanks and non-routine releases
are declared exclusions (I-05). Benchmarks in benchmarks/aromatics.yaml (benzene, hydrogen,
steam export per kg): no open plant or licensor figure was found, but two open modelled or
worked-example figures exist (amended 2026-12-17 after review). The benzene and hydrogen KPIs are
bound to the Rotterdam cluster model (SRC-RDAM, node A2: 0.930 kg benzene and 0.0734 kg hydrogen
per kg), with the worked example of US 3,387,049 A (SRC-P049: 0.931 kg benzene and 0.079 kg
hydrogen per kg) recorded beside it, unbound. This entry gives 0.931 kg benzene and 0.0746 kg
hydrogen (0.0757 kg of make-up gas); the hydrogen KPI is evaluated on the hydrogen in the make-up
(its 98.63 wt%), so both bindings compare like with like. The steam export stays
`no_open_reference`: the Rotterdam node raises steam at two low levels but imports more MP steam
than it raises, so it is no reference for an export (D-015).
Reason: ADR 0056 and the cumene-1 and aniline-1 precedent for exported steam.

### D-014 Consumers (2026-12-17)
Decision: isopropanol-1's `feed:CYH` (cyclohexane as entrainer make-up) is linked to this
dataset's `product:CYHP` (isopropanol-1 lca/mappings.yaml).
Reason: it was a gap waiting for a cyclohexane producer; the strict LCI build stays green.
isopropanol-1's lca.yaml, DESIGN.md (D-010, L-6), process.yaml and LCA outputs follow the link
(amended 2026-12-17 after review).

### D-015 Comparison with the Port of Rotterdam cluster model (2026-12-17)
Decision: compare the per-kg figures with node A2 "Cyclohexane" of the open TU Delft dataset of
the Port of Rotterdam cluster (SRC-RDAM, an Aspen Plus V12 model of a plant of about 273 kt/a,
not plant data), as tracker #1887 asks; keep the design as it is.
Comparison per kg of cyclohexane (Rotterdam: node A2 in TJ/y and kt/y divided by its 273.4 kt/y
of product; this entry: lca/dataset.yaml):

| quantity | this entry | Rotterdam A2 | ratio |
|---|---|---|---|
| benzene, kg | 0.931 | 0.930 | 1.00 |
| hydrogen in the make-up, kg | 0.0746 | 0.0734 | 1.02 |
| steam raised, kWh | 0.660 (600 kPa(a), exported) | 0.0785 (LLPS 0.0218, LPS 0.0566) | 8.4 |
| steam used, kWh | 0.045 (LP) | 0.0876 (MP) | 0.51 |
| electricity, kWh | 0.0038 | 0.0303 | 0.13 |
| cooling water, kWh | 0.072 | 0.287 | 0.25 |
| purge and off-gas, kg | 0.0065 | 0.0030 | 2.2 |
| product purity, wt% | 99.86 | 99.91 | |

Reason for the differences above a factor of 1.5:
- Steam raised and cooling water: the two models remove the same reaction heat (about 0.68 kWh
  per kg) in different ways. Here all of it raises 600 kPa(a) steam on the reactor shell
  (D-001, D-008, as SRC-P912 and SRC-EPA describe); the Rotterdam node raises only about 12 % of
  it as low-level steam and rejects a large part to cooling water (0.287 kWh/kg). Its raised
  steam and cooling together (0.37 kWh/kg) are below the reaction heat; the node data do not show
  where the rest goes (process-to-process heat exchange inside the node is not reported).
- Steam used: the Rotterdam node uses MP steam (0.0876 kWh/kg, more than it raises); the node
  data do not say where, a stabiliser reboiler is one possibility. Here a one-stage flash on LP
  steam stands for the stabiliser column (D-007, I-01), which needs less heat.
- Electricity: the Rotterdam node has eight times more power. Its make-up hydrogen arrives at
  15 bar and must be compressed to the loop; here the make-up is delivered at the loop pressure
  (D-003, ASSUMED) and only the recycle compressor and the benzene pump use power. The rest is
  not explained by the node data (drives, air coolers or a larger recycle are possible).
- Purge and off-gas: here 0.0065 kg/kg (the 4 % purge holding the 0.1 mol% nitrogen of the
  make-up, D-006, and an off-gas with 9 mol% cyclohexane, D-007); the Rotterdam make-up is pure
  hydrogen, so its purge is smaller.
- Product: the Rotterdam benzene carries 70 ppm toluene by mass, this entry's 0.1 mol% (hda-1's grade),
  which ends as methylcyclohexane (D-002, I-02).
The feeds agree within 2 %, which supports the balance; the energy figures differ by design
choices that are open in both models. Open item I-09 records the energy differences for a later
check.

### D-016 The Aspen Plus cross-check (2026-12-23)
An Aspen Plus V14 model of the DWSIM flowsheet (`process/aspen/cyclohexane-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`, record `process/simulation-run.aspen-plus.json` and `.md`; ADR 0109, 0110) was drafted by `cheme process aspen-input` and run unchanged except for the isomer aliases, which the draft cannot choose: cyclohexane `C6H12-1`, methylcyclopentane `C6H12-2`, methylcyclohexane `C7H14-6`. Each was checked by the name Aspen's databank prints for it. Peng-Robinson (PENG-ROB) as in DWSIM; R-101 is an RSTOIC with the three conversions applied in parallel on the inlet, as `process/reactions.yaml` defines them; the tears S4 and S7 converged in 17 iterations, with no error or warning. Of 202 values, the product S17 agrees within 0.1 % in flow and 2 K in temperature, R-101's heat (Q1) within 0.0 % and E-102 (Q2) within 2 %. Listed differences (ADR 0113):
- **Stabiliser flash V-201, property data.** At 385.15 K and 310 kPa(a) the crude cyclohexane sits just above its bubble point: DWSIM flashes 6.3 % of it (S21, 784 kg/h), Aspen 3.3 % (417 kg/h, -46.8 %). The vapour then follows: E-203 (Q4) 102 against 54 kW, the off-gas S15 -40.7 % and its condensate S18 -47.0 %; the heater E-202 (Q3) -5.9 %. So close to the bubble point, small differences in cyclohexane's vapour pressure (Aspen's databank constants put its normal boiling point at 354.6 K under PR) halve or double the vapour. Not critical for the product; E-203, V-202 and the off-gas line are sized on DWSIM's larger values, and the cyclohexane lost to fuel gas (D-007) is an upper value.
- **Recycle loop, property data.** The separator gas S10 to S12 and the recycle S4 are 3.7 % larger in Aspen (H2 +0.0028), K-101 (P2) +9.1 %: less hydrogen and nitrogen stay dissolved in the separator liquid S13 at 313 K and 2600 kPa(a) in Aspen, so more circulates. K-101 is sized for Aspen's 34.5 kW (DWSIM 31.6 kW).
No open item: the causes are known and the sizing takes the more demanding value of each.

## ASSUMED values

Capacity and hours (D-002); delivery pressure of the hydrogen (D-003); reactor inlet and outlet
temperatures, pressure and hydrogen ratio (D-004); conversion and MCP share (D-005); separator
conditions and purge fraction (D-006); stabiliser pressure, temperature and the one-stage model
(D-007); steam level and approach (D-008); utility levels and approaches (D-009); efficiencies
and pressure drops (D-010); catalyst charge and life (D-012). In the flowsheet 17 stream values
are assumed and 87 calculated by DWSIM; every assumed value carries its reason in its `source:`.

## Open items

- I-01 Stabiliser as a column: replace the flash pair by a converged rigorous column (or a
  qualified property method with H2/N2 interaction parameters) and recheck the off-gas loss.
- I-02 Product purity: 99.86 wt% is below the 99.9 % the sources report, because of the toluene
  in hda-1's benzene; a purer benzene grade or a toluene cut upstream would close it.
- I-03 Heat integration: E-202 could take export steam instead of site LP steam; the
  feed/effluent exchanger and steam export are the only integration modelled.
- I-04 Hydrogen recovery from the purge (about 3 % of the make-up hydrogen; 3.5 % with the
  off-gas and the dissolved hydrogen, D-006) is not modelled.
- I-05 Fugitive and storage emissions of benzene and cyclohexane, and non-routine releases, are
  not estimated (declared exclusions in lca/lca.yaml).
- I-06 Sulfur guard bed and catalyst activation/regeneration are not modelled.
- I-07 Coverage rank 192 is provisional (coverage.yaml).
- I-08 No P&IDs, lists beyond the equipment list, layout, estimate or HAZOP (concept stage).
- I-09 Energy against the Rotterdam cluster model (D-015): steam raised 8 times, cooling a quarter
  and power an eighth of node A2's per kg. The reaction heat supports this entry's steam export;
  the stabiliser heat and the power should be rechecked when the stabiliser becomes a column
  (I-01) and if the hydrogen is delivered below the loop pressure. The comparison row is for
  tracker #1887.
