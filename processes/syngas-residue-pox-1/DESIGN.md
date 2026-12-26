# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Synthesis gas by non-catalytic partial oxidation of vacuum residue, issue
ChemE-as-Code/process-library#1481. No encyclopedia or licensed database value is used: the
encyclopedia chapter named in the issue was not read for this design and no number comes from it.

## Source register

| id | source | what is used |
|---|---|---|
| SRC-1 | Barthe et al. (2015) REF BREF, EUR 27140 EN, doi 10.2791/010758 | section 2.10, p. 70 (gasifier at about 1300 C and 65 bar, steam from the hot gas, water scrubbing of the carbon); section 3.10, p. 180 (an IGCC unit: 58 t/h residue to 130 t/h gas, H2/CO 1:1, 160 to 400 kg/h dry filter cake to metals recovery); Table 3.69, p. 197 (ash of a gasifier bitumen); sections 4.10.3.4 and 4.14.3 (quench against heat exchange, cake moisture, grey water, COS hydrolysis); section 4.23.5.1 (utilities of amine treating per t H2S) |
| SRC-2 | US 4,483,690 A (Texaco, 1984), example and Table I | two gas generators on a vacuum residue: feeds, outlet temperatures, soot, gas analyses (D-006). A patent example, perhaps calculated, not a measured plant record |
| SRC-3 | EFMA (2000) Best Available Techniques, Booklet 1, Production of Ammonia, section 2.2.5 | above 50 bar and around 1400 C; soot recycle or filtration in the main stream; V, Ni and Fe recovered; H2S to a Claus unit |
| SRC-4 | Ximenez Bruidegom, N. (2010) The merits of heavy residue gasification in today's world, Shell, IChemE conference, on netl.doe.gov | train sizes (Pernis 3 x 550, Sannazzaro 2 x 600 t/d); more than 2600 Nm3 H2 + CO per t of feed; manufacturer literature |
| SRC-5 | KIER study of vacuum residue in an oxygen-blown entrained-flow gasifier (JAKO200311921621437, koreascience.or.kr), abstract only | pilot at 1100 to 1250 C, 1 to 6 kg/cm2(g): oxygen 0.8 to 0.9 and steam 0.4 to 0.5 kg/kg, carbon conversion 65 to 92 %, cold gas efficiency 60 to 70 % |
| SRC-6 | Channiwala and Parikh (2002) Fuel 81, 1051, doi 10.1016/S0016-2361(01)00131-4 | heating value from the elemental analysis |
| SRC-7 | processes/refinery-distillation-1 and processes/asu-1 | analysis and state of the residue and the oxygen |
| SRC-8 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Bell et al., MIT) | ideal-gas data, water vapour pressure (IAPWS); single values (library ADR 0037) |

## D-001 Route, configuration and boundary (2026-12-24)
Decision: oxygen-blown, non-catalytic partial oxidation in an empty refractory-lined reactor, in
the **boiler configuration**: the hot gas raises HP steam in a synthesis gas cooler. Then a water
scrubber takes out soot and ash, COS is hydrolysed on the saturated gas, and a selective amine
wash removes the H2S. In: residue, oxygen, water, power, cooling water. Out: desulfurised gas,
HP steam, acid gas, filter cake, soot water. Outside: CO shift, hydrogen purification, Claus unit,
air separation, water treatment.
Reason: the product is a CO-rich gas. A water quench loads the gas with steam, which is of use
only when a shift follows; here that water would be condensed again and the high-temperature heat
lost as steam. SRC-1 (4.10.3.4) finds heat exchange more efficient than quench, at a higher capital
cost and with a risk of fouling. SRC-2 shows the difference: its quenched gas carries 1.57 mol
of water per mol of dry gas, its boiler-cooled gas 0.09.
Rejected: quench configuration (the choice for a hydrogen product, a possible second entry); steam
reforming (cannot take residue; hydrogen-1); air-blown gasification (nitrogen in the product);
solid feeds (#1305); petroleum coke or visbreaker tar as the design feed (no library producer).
Assumptions: the vanadium and soot deposits a fire-tube boiler must stand are not assessed (O-3).

## D-002 Capacity (2026-12-24)
Decision: one train of 600 t/d residue, 25 t/h, for 8000 h/a: 54.8 t/h or 438 kt/a of gas.
Reason: the train size of the Sannazzaro plant (SRC-4). refinery-distillation-1 makes 208.6 t/h of
vacuum residue. The oxygen, 25.9 t/h, is more than one asu-1 train makes (20.9 t/h): a real site
needs a larger air separation unit; the LCI link is per kg.
Assumptions: 8000 h/a ASSUMED.

## D-003 Residue and oxygen (2026-12-24)
Decision: the residue is the pseudo-component C505H726N3S4 (C 87.1, H 10.5, S 1.84, N 0.60 wt%; an
elemental formula, not a molecule), the elemental analysis of refinery-distillation-1's vacuum
residue lumps (C 87.08, H 10.50, S 1.84, N 0.58 wt%), plus 0.05 wt% ash (SRC-1 Table 3.69) taken
as V2O5. LHV 40.65 MJ/kg by SRC-6 (registry default for vacuum residue: 40.4). 180 C and 5 bar(a)
as that plant delivers it, preheated to 250 C. The oxygen is asu-1's: 99.7 mol%, rest argon, 31
bar(a), 40 C.
Reason: the links then carry one residue and one oxygen, so carbon and sulfur agree.
Assumptions: heat capacity 2.4 kJ/(kg K). The ash as pure V2O5 is a stand-in: metals of this
crude's residue were not read. This residue is light and low in sulfur; typical gasifier feeds have
less hydrogen (8.1 wt% in SRC-1 Table 3.69) and 3.5 to 7 % sulfur (SRC-1 section 3.10), which
lowers H2/CO and raises the acid gas.

## D-004 Thermodynamics and what is left out (2026-12-24)
Decision: ideal gas, with the data of `process/materials.yaml` in core and in scripts/balance.py;
water and steam enthalpies as IAPWS single values.
Left out: non-ideality (at 65 bar small at 1573 K, larger in the cold section, where it also moves
the water content); gases dissolved in condensate and soot water; NH3 and HCN, whose nitrogen is
carried as N2; metal carbonyls; chlorides. Core has no property package for the pseudo-component or
the soot. **DWSIM was not run**, so nothing beyond this script and core's own balance and
equilibrium solver confirms the heat duties.

## D-005 Gasifier model (2026-12-24)
Decision: outlet at 1573 K and 65 bar(a) (SRC-1). Moderator steam 0.40 kg/kg, ASSUMED near the 0.39
to 0.40 of SRC-2. Soot 0.45 wt% of the residue (0.52 % of its carbon), so that soot and ash make
0.5 wt% dry cake, inside the 0.28 to 0.69 wt% of SRC-1 section 3.10. CH4 0.72 % of the carbon. Water-gas
shift and COS hydrolysis at equilibrium at 1478 K (an approach of -95 K, D-006). The oxygen is the
one that closes the adiabatic energy balance with a heat loss of 1 % of the residue's LHV
(ASSUMED). Core reproduces the outlet with a conversion step and an equilibrium step.

Result: 1.035 kg oxygen stream per kg residue; raw gas CO 46.0, H2 42.7, H2O 7.2, CO2 3.1, H2S 0.38,
CH4 0.36, COS 0.02 mol%. The energy balance closes within 0.2 kW of 282 MW (the oxygen rounded to
0.1 kg/h); C, H, O, N, S and total mass close over the plant to rounding.
Rejected: a Gibbs reactor (it gives no soot; the CH4 slip and the frozen shift would still have to
be set); kinetics (no open rate data for this feed).
Assumptions: all oxygen consumed. The CH4 slip is close to the reforming equilibrium at the outlet
(0.38 mol%).

Sensitivity of the raw gas (scripts/balance.py):

| case | oxygen, kg/kg | H2/CO | H2 + CO, Nm3/t residue |
|---|---|---|---|
| design | 1.035 | 0.928 | 2894 |
| outlet 1200 C / 1400 C | 1.000 / 1.070 | 0.941 / 0.915 | 2942 / 2844 |
| steam 0.30 / 0.50 kg/kg | 1.020 / 1.050 | 0.889 / 0.966 | 2915 / 2873 |
| soot 1.7 wt% (as SRC-2, once through) | 1.025 | 0.939 | 2861 |
| heat loss 2.5 % | 1.075 | 0.914 | 2837 |

## D-006 Check against US 4,483,690 A (2026-12-24)
Decision: the same model is run on the two gas generators of SRC-2 (vacuum residue with C 83.45, H
10.10, S 5.5 wt%). Two of its parameters come from there: the temperature at which the shift
equilibrium holds in the two gases (1478 and 1477 K, although the outlets are at 1698 and 1646 K, so
the composition looks frozen during cooling) and the CH4 share (0.71 and 0.72 % of the carbon).

| | generator 1, model / patent | generator 2, model / patent |
|---|---|---|
| CO, mol% | 43.97 / 44.87 | 44.68 / 44.25 |
| H2, mol% | 39.79 / 39.51 | 40.79 / 40.23 |
| CO2, mol% | 4.44 / 4.33 | 3.89 / 4.21 |
| H2O, mol% | 10.01 / 9.51 | 8.84 / 9.53 |
| H2 + CO, Nm3/t residue | 2623 / 2599 | 2664 / 2638 |
| oxygen needed at the stated outlet temperature | 96.9 % of the patent's | 98.0 % of the patent's |

Reading: the oxygen and the yield were not fitted; the CH4 and the shift temperature were, so the
CO, H2 and CO2 agreement is partly by construction. At the patent's oxygen the model is 60 to 90 K
hotter than stated, so it may understate the oxygen by 2 to 3 %.

## D-007 Heat recovery and steam (2026-12-24)
Decision: the synthesis gas cooler cools the gas to 623 K and raises saturated steam at 100 bar(a)
(32.5 MW); an economiser heats its feed water and cools the gas to 473 K (4.7 MW). Of this the
plant uses 6.3 MW for the moderator steam, 1.2 MW for the residue preheat, 0.3 MW for the gas superheat
and 1.6 MW for the amine reboiler; 27.7 MW (43.8 t/h) is exported.
Reason: the moderator steam must be above the gasifier's pressure; 100 bar(a) is ASSUMED.
Assumptions: feed water at 105 C; condensate of the exported steam returns, so its water is not an
exchange; no blowdown or boiler losses, so the export is an upper bound.

## D-008 Soot, water loop and COS hydrolysis (2026-12-24)
Decision: the scrubber C-201 washes the gas with the returned condensate and saturates it at 428 K
(adiabatic, scripts/balance.py). The soot water (4.8 t/h, 2.7 wt% solids) is cooled and filtered; the
cake (625 kg/h, 80 wt% water) goes to a metals reclaimer, the filtrate (4.2 t/h) to water treatment.
The saturated gas is superheated by 10 K and passes a COS hydrolysis bed at equilibrium: 38 to 0.09
kg/h of COS. Then it is cooled to 313 K; its condensate returns to the scrubber.
Reason: filtration in the main stream is practised (SRC-3) and gives the metals an outlet. The
hydrolysis stands before the cooler because the water it needs (about 8 mol%) is still in the gas.
Rejected: recycling the soot with the feed (also common, SRC-3): it raises the carbon use by 0.5 %
at most here, needs an extraction or pelletising section and builds up ash without a purge.
Assumptions: all solids are caught; a real gas needs a second scrubbing stage; the filtrate leaves at
its full rate without re-use, and its dissolved NH3, HCN, H2S and metals are not quantified (O-4).

## D-009 Acid gas removal as a specified split (2026-12-24)
Decision: a selective amine (MDEA type) takes 99.9 % of the H2S and 15 % of the CO2 (ASSUMED); no
H2, CO or CH4 is lost (ASSUMED). The gas keeps 2.9 mol% CO2 and about 4 mol ppm H2S. Acid gas: 1269
kg/h with 43.6 mol% H2S. Reboiler 2250 kg steam and 75 kWh per t of acid gas (H2S + CO2): the
midpoints SRC-1 section 4.23.5.1 gives per t of H2S (1500 to 3000 kg, 70 to 80 kWh), applied to both gases.
Reason: the plan asks for a specified split; no open selectivity at this gas composition was read.
Rejected: cold methanol or other physical solvents (deeper removal, also of COS, but refrigeration
and no open duty read).
Assumptions: cooling equal to the reboiler duty; no amine make-up counted. A catalyst user needs a
zinc oxide guard bed and, for most uses, less CO2.

## D-010 Power (2026-12-24)
Decision: 1.50 MW: oxygen compressor 824 kW (31 to 75 bar(a), one stage, 430 K at the outlet),
residue pump 77 kW, other drives 602.3 kW: feed water pumps 259.0 kW; amine unit 93.3 kW (75 kWh per
t on the 1.244 t/h of H2S and CO2, D-009); slurry, filters and fans 250.0 kW (10 kWh per t of residue,
ASSUMED).
Assumptions: efficiencies 0.75 (compressor), 0.70 (pumps), 0.95 (motors).

## D-011 LCI: allocation, outputs, links (2026-12-24)
Decision: functional unit 1 kg of synthesis gas. The exported steam is a co-product by exergy
(library ADR 0056): 95.0 % of the burdens to the gas (15 327 kJ/kg chemical exergy), 5.0 % to the
steam; curated rule `syngas-residue-pox-1` in lci/mappings.yaml, the note in lca/README.md.
- Residue: refinery-distillation-1's vacuum residue. Oxygen: asu-1's gaseous oxygen. Water, power,
  cooling water: the shared entries.
- Acid gas: cut-off at material recovery, burden-free (sulfur-recovery-1 takes acid gas free). Its CO2
  passes the Claus unit into the air, so it is counted here as an emission, 756 kg/h. Not the shared
  exclusion acid-gas-to-sulfur-recovery: its substitution credit is per kg of H2S, and this flow is
  the whole acid gas (38 wt% H2S).
- Filter cake: cut-off at material recovery. Soot water: the shared wastewater treatment, a unit
  proxy.
- Not counted, stated in lca/lca.yaml: flaring at start-up and trips, heat-up fuel, fugitives, amine
  make-up, hydrolysis catalyst.
The carbon of the gas is released by its user, not here.

## D-012 Hazards to carry forward (2026-12-24)
The gas is about half carbon monoxide at 60 bar, with H2S before the wash: toxic and flammable, and a
leak is dangerous before it is ignitable. Loss of residue feed with oxygen still flowing puts oxygen
into a hot gas system: the oxygen shut-off is the first interlock to design. Oxygen compression to 75
bar(a) needs oxygen-clean, ignition-resistant materials. Nickel and iron carbonyls can form in the
cold CO-rich section. The dry filter cake is a toxic dust (vanadium, nickel). No HAZOP was held and
no interlock is defined.

## D-013 Comparison with open sources (2026-12-24)

| figure | this design | open source |
|---|---|---|
| H2/CO, product | 0.928 | 0.88 and 0.91 (SRC-2); 1:1 (SRC-1 section 3.10) |
| oxygen, kg per kg residue | 1.035 | 1.051 and 1.020 (SRC-2); 0.8 to 0.9 in a pilot with poorer carbon conversion (SRC-5) |
| H2 + CO, Nm3 per t residue | 2894 | 2599 and 2638 (SRC-2, 5.5 wt% S); more than 2600 (SRC-4) |
| gas, kg per kg residue | 2.19 | 2.24 (SRC-1 section 3.10: 130 t/h from 58 t/h) |
| cold gas efficiency, LHV | 84.6 % | 78.8 and 79.9 % (from SRC-2's gas analyses and SRC-6); 60 to 70 % (SRC-5 pilot) |

Per kg of product gas: 0.456 kg residue, 0.472 kg oxygen stream, 0.182 kg moderator steam. The yield
above SRC-2's follows from the feed: more carbon (87.1 against 83.45 wt%) and hydrogen, less sulfur,
and less soot.

## D-014 Use in the library (2026-12-24)
The product is a new registry grade, `synthesis-gas/residue-pox`; the grades `h2-co-1-1` and
`acetylene-pox` and the proxies `synthesis-gas-h2-co-1-1` and `synthesis-gas-methanol` are unchanged.
Could it replace the oxo proxy of n-butyraldehyde-1, 2-ethylhexanol-1 and oxo-butanols-1? In
principle: H2/CO 0.93 is near their 1:1, and partial oxidation of residue is a usual source of
oxo gas. But the 2.9 mol% CO2 must come out, H2S and COS must go to trace level for the rhodium
catalyst, and a little hydrogen must be added or CO removed. That conditioning is a follow-up in those
processes; they are not edited here. For methanol (methanol-1) the gas would need shift and CO2
removal.

## D-015 Line and instrument lists at concept level (2026-12-24)
Decision: `piping/line-list.yaml` has one line per physical material stream of the PFD, plus the feed
water and HP steam lines behind the duties Q2 to Q6; `control/instrument-list.yaml` has the main
measurements and controls the process needs, with where each one measures. Diameters are first-pass sizes
from velocity (ASSUMED; the ranges and densities are in the file's header).
Reason: the lists give basic engineering a start and show which controlled quantity sits where, before a
P&ID exists.
Left out: cooling water, condensate of the heating steam, the amine circuit, vents, drains, flare and
relief lines; piping classes and design conditions; set points, alarms, final elements. S7 and S8 are
calculation steps (D-005) and the filter cake S20 is a solid: neither is a line. The gasifier outlet
RG-101 is a refractory-lined duct and has a free bore, not a DN.
Assumptions: all feed water passes E-103, 58.8 t/h: 10.0 for the moderator steam, 43.8 for the export
and 4.9 for the plant's own heating steam, whose condensate returns at the feed water temperature. The
feed water pump power of D-010 covers the first two (53.8 t/h); the 4.9 t/h would add about 24 kW. The
instruments are PROPOSED; no loop, interlock or safeguard follows from the list (D-012).

## ASSUMED items
8000 h/a; residue heat capacity and preheat; ash as V2O5; moderator steam 0.40 kg/kg; soot 0.45 wt%;
shift equilibrium at 1478 K and CH4 slip (read from SRC-2); heat loss 1 %; steam level 100 bar(a);
gas temperatures after the boiler, economiser and cooler; pressures along the train; complete solids
capture; cake moisture; acid gas split and its duties; efficiencies; other drives; condensate return
of the exported steam; 25 a service life; line diameters and velocities.

## Open items
- O-1 Reactor size, burner and refractory: no residence time or kinetics here.
- O-2 A heavier, high-sulfur feed (visbreaker tar, asphalt) as a second case.
- O-3 Fouling, vanadium corrosion and metal dusting in the synthesis gas cooler.
- O-4 NH3, HCN, H2S and metals in the soot water; its re-use and a sour water stripper.
- O-5 Start-up and trip flaring, heat-up fuel.
- O-6 Amine circulation, selectivity and make-up; COS hydrolysis bed and catalyst; both by a rate or
  equilibrium model.
- O-7 The quench configuration with sour shift for hydrogen, and vanadium recovery from the cake.
- O-8 No P&IDs and no independent simulation (DWSIM) yet; the line and instrument lists (D-015) are to be
  checked against the P&IDs once drawn.
