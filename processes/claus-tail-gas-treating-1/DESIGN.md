# Claus tail gas treating (SCOT type): design brief

Brief for [#1532](https://github.com/ChemE-as-Code/process-library/issues/1532), written 2026-12-27.
It selects a route, a boundary and a basis and closes a hand sulfur balance. It holds no flowsheet,
simulation or dataset, and a person has not accepted it yet. Values marked ASSUMED are estimates.
Calculated values come from `scripts/sulfur_balance.py` (D-005 to D-008).

**Result.** Behind the Claus section of [sulfur-recovery-1](../sulfur-recovery-1/) the unit returns
99.1 % of the tail gas's sulfur to the furnace. Overall recovery (Claus section plus unit) is
99.95 %, against 98.5 % with that entry's selective oxidation stage. SO2 after incineration falls
from 30.4 to 1.1 kg per t of sulfur. Two inputs decide whether this holds: the hydrolysis of COS
and CS2 at low temperature, and the reboiler steam, for which the open sources differ by a factor
of six.

## Sources

Facts are restated in our own words. All were read on 2026-12-27 unless noted.

| id | source | read | used for | reuse |
|---|---|---|---|---|
| S1 | Barthe et al. (2015), REF BREF, EUR 27140 EN, [doi 10.2791/010758](https://doi.org/10.2791/010758), read from the [INERIS copy](https://aida.ineris.fr/sites/default/files/documents-bref/REF_BREF_2015.pdf) | pp. 484, 487 to 495 (section 4.23.5.2, Tables 4.82, 4.83, 4.87 to 4.92) in full | process families, recovery, sour water, catalyst waste, relative cost and CO2 | EU publication, reuse with acknowledgement; facts only |
| S2 | [Decision 2014/738/EU](https://eur-lex.europa.eu/eli/dec_impl/2014/738/oj), OJ L 307, 28.10.2014, read from the legislation.gov.uk copy | BAT 54 and Table 17 (p. L 307/71) | recovery target and its definition | EU legal text; facts only |
| S3 | US EPA, [AP-42 section 8.13](https://www.epa.gov/sites/default/files/2020-09/documents/8.13_sulfur_recovery.pdf) (4/15) | pp. 8.13-1 to 8.13-6 | recovery class, emission limits | US government work; facts only |
| S4 | Wu et al. (2026), Separations 13 (10), 282, [doi 10.3390/separations13100282](https://doi.org/10.3390/separations13100282) | sections 2.1, 3.1, 3.2, Tables 1 to 4; the supplement was not read | plant data of an MDEA tail gas absorber and regenerator | open access; facts only. Its tables head mole fractions with "%"; the values are fractions |
| S5 | [US 11,136,511 B2](https://patents.google.com/patent/US11136511B2/en) | background and Examples 1 and 2 (text; the result tables are images, not read) | reactions, catalyst, temperatures, test gas | patent; facts only, no patent clearance implied |
| S6 | [US 6,506,349 B1](https://patents.google.com/patent/US6506349B1/en) | background and description of FIGS. 2 to 5 | standard, low-sulfur and two-stage stripping versions | as S5 |
| S7 | [US 4,001,386 A](https://patents.google.com/patent/US4001386A/en) | description and FIG. 1 | reactor and solvent ranges | as S5 |
| S8 | [US 5,676,921 A](https://patents.google.com/patent/US5676921A/en) and [US 6,214,311 B1](https://patents.google.com/patent/US6214311B1/en) | the background passages on tail gas processes | reduction followed by direct oxidation | as S5 |
| S9 | Bloemendal and Ticheler, [Low temperature SCOT catalyst pays off](https://www.digitalrefining.com/article/1000915/173) | the web summary only, not the full article | low-temperature operation, in-line burner limits | copyright; facts only. Written by the technology's contractor |
| S10 | Critchfield, Cantrell and Daniels, [Pushing Boundaries: Two Amine Regenerator Case Studies](https://bre.com/PDF/Pushing-Boundaries-Two-Amine-Regenerator-Case-Studies.pdf) | the steam-to-feed passages | specific regeneration steam | copyright; one fact |
| S11 | Polasek and Bullin, [Design and Optimization of Integrated Amine Sweetening, Claus Sulfur and Tail Gas Cleanup Units](https://bre.com/PDF/Design-and-Optimization-of-Integrated-Amine-Sweetening-Claus-Sulfur-and-Tail-Gas-Cleanup-Units-by-Computer-Simulation.pdf) | text, not the plots | effect of CO2 slip on circulation | copyright; facts only |
| S12 | [sulfur-recovery-1](../sulfur-recovery-1/DESIGN.md) of this library | D-001 to D-010 and the stream table | feed, comparison basis | this library |
| S13 | chemicals 1.5.2, thermo 0.6.1, CoolProp | single values queried | formation enthalpies, sulfur and water vapour pressure | open-source packages (library ADR 0037) |
| - | Ullmann's: [Sulfur](https://doi.org/10.1002/14356007.a25_507.pub2), section 7.2.2; [Natural Gas](https://doi.org/10.1002/14356007.a17_073.pub2), section 2.7 | **not read here** | pointer from the issue only | licensed; nothing taken |

## D-001 Overlap and boundary

- **No existing entry covers it.** [sulfur-recovery-1](../sulfur-recovery-1/DESIGN.md) (#623)
  rejected an amine-based unit in its D-001 and named it a candidate for a second entry; its
  `coverage.yaml` note says the same. No library process treats sour water.
- **Related issues.** #1449 (MDEA) is covered by [mdea-1](../mdea-1/), a possible solvent supplier.
  #181, #640, #1452 and the synthesis-gas acid gas removal candidate were not opened (this run had
  no GitHub access); check them before any child issue is created.
- **Separate entry, id `claus-tail-gas-treating-1`.** It can then sit behind other Claus trains.

Difference from sulfur-recovery-1's last stage: selective oxidation turns H2S into sulfur once
through, in the hot wet gas, and cannot convert SO2, COS or CS2. This unit turns every species into
H2S, removes the water, captures the H2S and sends it back to the furnace. It makes no sulfur itself.

| in | out | outside |
|---|---|---|
| Claus tail gas after the last sulfur condenser | acid gas to the Claus furnace | the Claus section |
| hydrogen at the battery limit | off-gas to the incinerator | incinerator and stack |
| HP and LP steam, power, cooling water | sour water to a stripper | sour water stripper |
| MDEA and water make-up | spent catalyst | utility generation |

**Functional output: the recycled acid gas**, per kg of contained sulfur. The unit's purpose is the
treated tail gas, but a treated gas has no registry chemical, and the acid gas carries the
recovered sulfur. When the unit is linked to a Claus section, the recycle becomes internal and the
functional unit should be the sulfur made. A person should confirm this choice.

## D-002 Route

| route | recovery, Claus plus tail gas unit | assessment |
|---|---|---|
| **Hydrogenation, selective amine absorption, recycle (selected)** | 99.5 to 99.95 % expected; 19 European data sets: 98.7 to 99.99 %, median 99.9 % (S1, Tables 4.87, 4.89) | The most used amine-based type (S1). Meets the EU level for new units (D-004). Relative capital 194 against 130 for direct oxidation, two-stage Claus = 100; 0.75 against 0.25 t CO2 per t of SO2 avoided (S1, Tables 4.92, 4.83). |
| Low-sulfur version: solvent additive, or two-stage stripping with a super-lean stream to the absorber top | off-gas down to 10 ppmv H2S or under 50 ppmv total sulfur; 30 % less steam claimed for two-stage stripping (S6) | Variant for a later study. It lowers H2S slip and perhaps steam, not COS and CS2, which are over half of the loss here (D-006). The steam claim is a patent's, without data. |
| Hydrogenation, quench, then direct catalytic oxidation (BSR/Selectox type) | 98.5 to 99 % (S8) | Rejected: no solvent loop or recycle, but no clear gain over the 98.5 % sulfur-recovery-1 already has, and below 99.5 %. |

## D-003 Reducing gas

| | in-line substoichiometric burner | **imported hydrogen (selected)** |
|---|---|---|
| reactor inlet | 260 to 300 °C (S5) | 220 to 230 °C with HP steam and a more active catalyst (S5) |
| gas added | +7 % of the tail gas at 0.85 of stoichiometric air (calculated) | about 2 % |
| hydrogen supplied when sized for the heat | 1.4, 0.7 and 0.2 times the demand at 0.75, 0.85 and 0.95 of stoichiometric air (calculated, methane) | set independently |
| limits | above 0.95: oxygen slip, reactor overheating, catalyst deactivation; below about 0.75 (natural gas) or 0.85 (refinery fuel gas): soot (S9) | needs a hydrogen source; weaker COS and CS2 hydrolysis (S9) |

Hydrogen is selected: sulfur-recovery-1 raises HP steam at 4500 kPa(a), which condenses at 257 °C and
can heat the gas to 230 °C, and heat and hydrogen are then controlled separately. The burner's narrow
air window ties them together. [hydrogen-1](../hydrogen-1/) could supply the 17 kg/h. S9 reports that
a tail gas normally already holds enough H2 and CO. sulfur-recovery-1 does not model them, so the
import here is an upper bound and may shrink to a start-up and trim supply.

## D-004 Targets

- **Overall sulfur recovery at least 99.9 %.** Basis: Claus section plus this unit, sulfur to the pit
  over sulfur in the fresh acid gas. This is the definition of BAT 54, which asks 99.5 to above
  99.9 % (monthly average) of new units and 98.5 % of existing ones (S2).
- **Off-gas at most 250 ppmv total reduced sulfur, H2S at most 100 ppmv** (wet). 250 ppmv is what a
  standard unit reaches (S6, S9). The H2S value is ASSUMED beside the 104 ppmv simulated and
  100 ppmv measured in S4.
- US rules cap SO2 at 250 ppmv, dry and at 0 % O2, for units above 20.32 Mg/d (S3). Not checked here:
  the incinerator is outside the boundary.

## D-005 Design basis

**Feed.** Stream S15 of sulfur-recovery-1: 10 351 kg/h at 433 K and 129 kPa(a), 1.50 % H2S,
0.07 % SO2, 33.6 % H2O, 3.8 % CO2, 60.3 % N2, 0.7 % Ar (mol). It is taken from the last Claus
condenser, before the oxidation air.

*Can it be used as it is? Yes.* The excess H2S that serves the oxidation stage passes the
hydrogenation unchanged and is absorbed. The low SO2 also keeps the hydrogen demand small, which S9
recommends. The costs are more H2S to the amine loop and 1 to 2 % less Claus conversion (S12, D-006).
Upstream, the oxidation stage (air blower, reheater, reactor, final condenser) is removed and the
furnace takes the recycle. Returning to the 2:1 ratio is an optimisation for the next step.

S15 lacks species this unit exists for, so the script adds them with the elements conserved:

| species | value | basis |
|---|---|---|
| COS, CS2 | 600 and 610 ppmv, formed from S15's CO2 and H2S | test gas meant to represent a tail gas (S5) |
| sulfur vapour | 483 ppmv as S8, taken from the last condenser's liquid | saturation at 433 K, 62 Pa (S13), all as S8, ASSUMED; no mist |
| H2, CO | none | not modelled upstream; 2.33 and 0.59 % in the test gas of S5 |

The resulting feed is 406.8 kmol/h (10 401 kg/h) with 255.0 kg/h of sulfur. The Claus section then
recovers 94.0 %, below the 95.2 % of sulfur-recovery-1, because the sulfur vapour is no longer
counted as condensed. S1 observed 92.4 to 97.8 % for two reactors.

| item | value | basis |
|---|---|---|
| Reactor inlet | 503 K (230 °C) | S5, steam-heated version |
| Catalyst | sulfided cobalt-molybdenum on alumina, low-temperature grade | S1, S5 |
| Space velocity | 1200 per hour | S5's test value, called realistic there; reactor not sized |
| Conversion of SO2 and sulfur | complete | ASSUMED; S5 reports above 98 % for SO2 |
| Conversion of COS and CS2 | 95 % | ASSUMED, sensitivity in D-006 |
| Hydrogen left in the quenched gas | 2.0 mol% | ASSUMED; the plant of S4 has 2.15 % |
| Quench | direct water contact to 313 K, 122 kPa(a), gas saturated | temperature from S4; pressure ASSUMED |
| H2S in the sour water | 50 mg/l | S1, Table 4.88 |
| Solvent | 25 wt% MDEA in water | S4; stronger solutions are an option to study |
| Absorber | lean solvent 313 K, 116 kPa(a) at the top, structured packing | S4 |
| CO2 absorbed | 8.2 % of the CO2 | S4, from its acid gas and feed |
| COS and CS2 absorbed | none | ASSUMED, conservative |
| Regenerator | 191 kPa(a), 389 K top, 394 K bottom | S4 |
| Acid gas return | 313 K, 170 kPa(a), saturated | ASSUMED, the pressure of the fresh acid gas (S12) |

Unknown: lean and rich loading, circulation, reboiler duty (D-007), pressure drops, solvent losses,
catalyst life. The feed offers only 13 kPa between the Claus condenser and the absorber top for
heater, reactor, cooler, quench and packing. Whether that needs a booster blower is open.

## D-006 Reactions and sulfur balance

| reaction | H2 per mol | heat, kJ/mol (298 K, ideal gas, S13) |
|---|---|---|
| SO2 + 3 H2 → H2S + 2 H2O | 3 | -207.4 |
| 1/8 S8 + H2 → H2S | 1 per S atom | -34.0 |
| COS + H2O → H2S + CO2 | 0 | -30.3 |
| CS2 + 2 H2O → 2 H2S + CO2 | 0 | -67.7 |

CO shifts with steam to H2 over the same catalyst (S5), so CO counts as hydrogen mole for mole.

**Hydrogen.** Stoichiometric demand 2.43 kmol/h: 0.85 for SO2 and 1.57 for sulfur vapour. With the
2 % residual the import is 8.33 kmol/h (16.8 kg/h, 4.2 kg per t of sulfur). The residual, not the
reaction, sets it.

**Sulfur, kg/h**

| stream | flow, kg/h | sulfur, kg/h | main composition, mol% |
|---|---|---|---|
| Tail gas in | 10 401 | 255.04 | see above |
| Recycle acid gas | 331 | 252.84 | H2S 82.5, CO2 13.1, H2O 4.3 |
| Off-gas to incinerator | 7 946 | 2.10 | H2S 0.010, COS 0.0043, CS2 0.0043, H2 2.1, CO2 4.9, H2O 6.4, N2 85.6 |
| Sour water | 2 154 | 0.10 | water with 50 mg/l H2S |

Out equals in within rounding (0.001 %); in the script every element closes to 1e-9. The total also
takes 17 kg/h of hydrogen and 13 kg/h of water make-up.

**Recovery.** The furnace's sulfur load is held at sulfur-recovery-1's 4 230 kg/h, so the recycle
displaces fresh acid gas; its small effect on the Claus section's composition is neglected.

| basis | recovery |
|---|---|
| Claus section alone | 93.97 % |
| Unit alone: sulfur recycled over sulfur in the tail gas | 99.14 % |
| **Claus section plus unit: 3 975.1 of 3 977.3 kg/h** | **99.945 %** |

The recycle is 6 % of the furnace's sulfur, so sulfur output falls from 100 to 95.4 t/d at the same
furnace load. A plant for 100 t/d needs a Claus section about 5 % larger.

**COS and CS2 decide the specification.** Off-gas sulfur is 229 ppmv in the balance case, of which
129 ppmv is unconverted COS and CS2.

| conversion of COS and CS2 | off-gas reduced sulfur | overall recovery |
|---|---|---|
| 70 % | 875 ppmv | 99.80 % |
| 90 % | 358 ppmv | 99.92 % |
| 95 % (balance case) | 229 ppmv | 99.945 % |
| 99 % | 126 ppmv | 99.97 % |

The 250 ppmv limit needs at least about 94.2 % conversion of both (calculated); 94 % gives 255 ppmv and
misses it. S5 found weak COS hydrolysis at 220 °C, and S9 advises a titania
layer in the first Claus converter that destroys more than 90 % of COS and CS2 there. Plan for that
layer, or for a hotter reactor, unless catalyst data show at least 94.2 % for both at 230 °C. The balance
case's 95 % leaves a margin of only 21 ppmv.

**Against sulfur-recovery-1.** 1.06 instead of 30.4 kg SO2 per t of sulfur (all off-gas sulfur burnt).
The extra inputs are hydrogen, reboiler steam and about 0.54 t/t of sour water (S1 gives about
1 m3/t). A comparison at equal recovery is not possible: selective oxidation is reported to at most
99.3 % (S1).

## D-007 Heat

- **Tail gas heater**, 433 to 503 K: 251 kW of HP steam (heat capacity from sulfur-recovery-1's third
  reheater, which this heater replaces at 216 kW).
- **Reactor**: 10 K adiabatic rise. This is small because SO2 is low, so a waste heat boiler is
  hardly worthwhile. S9 also reports modern low-temperature units without one. The issue's scope
  lists it; keep it as an option for the burner version.
- **Regenerator reboiler: not settled.**

| bound | circulation | reboiler | basis |
|---|---|---|---|
| low | 27 t/h | 1.5 MW (0.38 MWh/t S) | 1 wt% H2S in the rich solvent, inside S7's 0.5 to 1.5 %; 0.81 lb steam per US gal, one refinery case of S10; 2100 kJ/kg and 1 t/m3 ASSUMED |
| high | 64 t/h | 9.2 MW (2.3 MWh/t S) | S4's plant: 150 t/h and 21.35 MW, rich loading 0.068 mol acid gas per mol MDEA, scaled by acid gas |

sulfur-recovery-1 exports 5.3 MW of HP and 2.5 MW of LP steam; without the oxidation stage's
condenser 2.0 MW of LP remains. At the low bound that covers the reboiler; at the high bound the sulfur
plant becomes a net steam user. S11 adds that
circulation more than doubles when CO2 slip falls from 83 to 63 %.

## D-008 Blocks, reuse and hazards

| block | duty | reuse |
|---|---|---|
| 1 Heater | tail gas to 503 K with HP steam, hydrogen added | reheaters of sulfur-recovery-1; [hydrogen-1](../hydrogen-1/) |
| 2 Hydrogenation reactor | fixed bed, all sulfur to H2S | conversion steps of sulfur-recovery-1 |
| 3 Quench | circulated water with cooler, 2.2 t/h of condensate to the stripper | [utility-cooling-tower](../utility-cooling-tower/) |
| 4 Absorber | H2S into MDEA, off-gas to the incinerator | amine section of [natural-gas-processing-1](../natural-gas-processing-1/) |
| 5 Regenerator | lean/rich exchanger, reboiler, reflux drum, acid gas to the furnace | the same; [mdea-1](../mdea-1/); [utility-steam-ng-boiler](../utility-steam-ng-boiler/) |

Hazards, for screening only (no HAZOP; unreferenced statements are general engineering knowledge):

- **H2S**: about 83 mol% in the acid gas. Toxic and flammable; the regenerator overhead and the
  return line are the main inventories.
- **SO2 breakthrough**: if the furnace runs air-rich or hydrogen fails, SO2 reaches the quench and
  the amine, causing acid corrosion and solvent degradation. The residual hydrogen covers up to
  0.55 mol% SO2 in the tail gas, eight times the design value. Hydrogen analyser and quench pH are
  the natural alarms.
- **Reactor temperature**: each additional mol% of SO2 in the feed adds about 65 K and each mol% of
  oxygen about 153 K.
- **Sulfided catalyst** is pyrophoric: keep it from air, and passivate or purge it with nitrogen
  before unloading. S1 (Table 4.88) states this for spent Claus catalyst and gives 20 to 100 t/yr of
  spent tail gas catalyst for a 20 000 t/yr plant.
- **Trip**: a bypass to the incinerator sends the whole 255 kg/h of sulfur to the stack as SO2, about
  510 kg/h.

## Open items

1. COS and CS2 conversion at 220 to 240 °C (at least 94.2 % needed, D-006), and their real content and that of H2 and CO in the tail gas.
2. Circulation, loadings and reboiler duty; solvent strength (25 wt% or stronger); solvent losses.
3. Pressure profile and the possible booster blower.
4. Sour water stripper: outside the boundary, and no library process or known issue covers it.
5. Registry entries for Claus tail gas, treated off-gas and sour water; until then `process.yaml`
   names their main species only.
6. Property model: electrolyte NRTL with rate-based absorption for H2S, CO2 and MDEA (as S4), an
   ideal gas for the reactor. Interaction parameters and kinetics are not collected.
7. Catalyst life, materials of construction, power and cooling water.
8. Functional output (D-001) and the comparison basis with sulfur-recovery-1, for a person to decide.

## Next step

One bounded deliverable after acceptance: a balanced BFD/PFD concept flowsheet of this unit on stream
S15, target **Tier 2**, with the recycle closed by a specification and the absorber and regenerator
set to the sourced splits. Resolve items 1 and 2 first; without them its steam use would be a guess.
Coverage, benchmark, market and registry changes belong to that step. No 3D work follows from this
brief.
