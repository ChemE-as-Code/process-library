# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Numbers
live in `process/*.yaml` with their provenance; this file keeps the reasons. Issue:
process-library#1887 (tracker), the MTBE half of #1909. Concept stage, unreviewed.

## Source register

Facts are restated in our own words; nothing is copied.

| id | source | read | used for |
|---|---|---|---|
| SRC-1 | US 4,198,530 A (Atlantic Richfield, 1980), Production of tertiary butyl methyl ether, <https://patents.google.com/patent/US4198530A/en> | description (page text, 2027-01-01) | methanol excess of 2 to 20 %, reactor at 90 to 170 °F (32 to 77 °C), column at 7 to 25 atm that takes all the methanol overhead with the unreacted C4, MTBE at the bottom without a wash (D-001, D-004, D-005) |
| SRC-2 | Murat, M.N., Mohamed, A.R., Bhatia, S. (2003), Modeling of a reactive distillation column: MTBE simulation studies, IIUM Engineering Journal 4(2), 13-30, <https://journals.iium.edu.my/ejournal/index.php/iiumej/article/download/371/319/1573> (open access) | equations 7 to 11 (2027-01-01) | equilibrium constant and activity-based rate law on the resin, after Rehfinger and Hoffmann (1990), not read here (D-004) |
| SRC-3 | The library's discovery brief `docs/discovery/1909-mtbe-from-tert-butanol.md` and the sources it read: Yong and Keys (2021), MIDDEN report on LyondellBasell Rotterdam (PBL and TNO), the refining BREF (2015) and US 4,918,244 A (1990) | the brief; its sources were not read again here | capacity, two beds in series at 45 to 90 °C and 14 bar(g), 99.5 mol% selectivity, the steam range of conventional units, the measured azeotrope (D-002, D-004, D-005, D-009) |
| SRC-4 | Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024), Representative model of the Port of Rotterdam input data, 4TU.ResearchData, DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0; node M6 | as read and restated in SRC-3 | comparison only (D-009, `NOTICE.md`) |
| SRC-5 | processes/isobutene-tba-1, processes/methanol-1 | their product streams and datasets | the feeds (D-003), the LCI links (D-008) |
| SRC-6 | processes/mtbe-1 | its DESIGN.md | the other MTBE route, comparison (D-001) |
| SRC-7 | Bell, C. et al.: chemicals 1.5.2 and thermo 0.6.1 (MIT) | queried 2027-01-01 | property values, see the property register below (library ADR 0037) |

### Property register (SRC-7)

Single facts from open-source packages, not open data; the underlying works were not read here.

| property | method the package selects |
|---|---|
| ideal-gas data, critical constants | named per component in `process/materials.yaml` (ATcT, CRC, NIST WebBook, Yaws, TRC, HEOS, IUPAC, Pina-Martines, PSRK, Joback) |
| liquid heat capacity | HEOS_FIT (isobutene, methanol, water), ZABRANSKY_SPLINE (MTBE), ZABRANSKY_SPLINE_C (tert-butanol), DADGOSTAR_SHAW (diisobutene, an estimate) |
| heat of vaporization | HEOS_FIT (isobutene, methanol, water), DIPPR_PERRY_8E (MTBE, tert-butanol), MORGAN_KOBAYASHI (diisobutene, an estimate) |
| vapour pressure | HEOS_FIT (isobutene, methanol), DIPPR_PERRY_8E (MTBE), WAGNER_POLING (tert-butanol), LANDOLT (diisobutene), IAPWS_PSAT (water) |
| activity coefficients | modified UNIFAC (Dortmund), parameter set DOUFIP2016, read at run time and never written into a file |

## D-001 Route and boundary (2027-01-01)

Decision: etherification of the isobutene of `isobutene-tba-1` with methanol over acidic resin in
two cooled beds, then one column that sends unreacted isobutene and methanol back to the reactor.
The boundary is this plant: isobutene and methanol in, MTBE out. The dehydration of tert-butanol is
a library link.

Reason: this is the two-step variant the discovery brief (SRC-3) proposes. The water leaves before
the ether is made, and the dehydration already exists in the library. The feed holds no inert C4.
`mtbe-1` has to let the C4 leave, so it washes methanol out of it and recovers the methanol in a
second column. Here nothing in the distillate needs to leave, so the wash and the second column
fall away.

Rejected:
- the direct reaction of tert-butanol and methanol: lower selectivity, water stays in the mixture
  (the brief works it out from US 5,243,091 A and US 4,918,244 A);
- a second product in `isobutene-tba-1`: the steps share one stream, and a joint entry would need
  an allocation;
- catalytic distillation as in `mtbe-1`: it is modelled there on a raffinate, and no open source
  with a column on pure isobutene was read.

The brief was marked as awaiting acceptance. This entry follows its proposed basis because the
tracker #1887 asks for the entry; it stays a concept and unreviewed, and accepting it is for a
person.

## D-002 Capacity and product (2027-01-01)

Decision: 150 kt/a of MTBE product in 8000 h (18.75 t/h), ASSUMED. Product at 313 K and 600 kPa(a).

Reason: the brief's figure, about what the 100 kt/a of `isobutene-tba-1` can feed: this plant
takes 95.8 kt/a of isobutene.

Result: 99.66 wt% MTBE, 0.26 wt% diisobutene, 0.08 wt% tert-butanol, a few ppm of methanol and
water. No commercial specification was read, so whether it meets one is open (I-04).

## D-003 Feeds (2027-01-01)

Decision: isobutene as stream S9 of `isobutene-tba-1` (99.997 wt%, 34 ppm(wt) water, 324 K,
800 kPa(a)) and methanol as stream S18 of `methanol-1` (500 ppm(wt) water, 313 K, 300 kPa(a)). Both
flows are solved.

Assumptions: the dissolved-gas traces of the methanol (about 1 ppm(mol)) are left out. Impurities
that neither library entry models (butanes, other butenes, peroxide residues) are not in the
balance; the purge is there for them (D-006).

## D-004 Reactors (2027-01-01)

Decision: 10 % methanol excess at the reactor inlet; R-101 at 343 K converts 88 % of the isobutene,
R-102 at 318 K converts 54 % of the rest, 94.5 % in total. Of the isobutene converted, 99.5 mol%
goes to MTBE. All ASSUMED.

Reason:
- The excess is inside SRC-1's 2 to 20 % and represses the dimer. Both temperatures are in SRC-1's
  range, and the pressure is about the 14 bar(g) of SRC-3.
- `scripts/limits_check.py` calculates the equilibrium from SRC-2's constant and modified UNIFAC:
  91.5 % at 343 K and 96.6 % at 318 K from this feed. The design values are 96 and 98 % of that.
  **A single pass cannot reach the 99 % that SRC-3 quotes for a plant.** Here the recycle brings
  the isobutene to 99.9 % overall.
- The reaction releases about 38 kJ/mol into a feed without inert C4. Uncooled it would heat the
  mixture by more than 100 K, so R-101 is drawn with resin in cooled tubes. SRC-1 names effluent
  recirculation as another way.
- By SRC-2's intrinsic rate law in plug flow the beds need about 0.7 and 2.6 t of resin. This is a
  lower bound: diffusion limits and ageing are left out. R-102 is the larger bed because it is
  cold and close to equilibrium.

By-products: the 0.5 % is booked as diisobutene, except for the tert-butanol that the feeds' water
forms. About 97 % of that water reacts (ASSUMED); the rest leaves with the MTBE. Dimethyl ether and
triisobutene are left out.

## D-005 MTBE column C-101 (2027-01-01)

Decision: 700 kPa(a) top, 30 equilibrium stages, reflux ratio 2, 16 % of the column's MTBE
overhead. ASSUMED, and checked by a stage calculation.

Reason: methanol and MTBE form a low-boiling azeotrope, so methanol can only leave overhead, and
only together with MTBE. The azeotrope becomes richer in methanol as the pressure rises. SRC-1
uses this on a C4 raffinate at 7 to 25 atm: the methanol goes overhead with the C4 and the MTBE
leaves the bottom without a wash. Here there is little C4, so some MTBE has to carry the methanol
and returns to the reactor with it.

`scripts/limits_check.py` (bubble-point method, modified UNIFAC, constant molar overflow):

| methanol/MTBE azeotrope | 101 kPa(a) | 700 kPa(a) | 2000 kPa(a) |
|---|---|---|---|
| methanol, wt% | 13.9 | 30.9 | 50.2 |

The atmospheric value can be checked: the brief reads 14 wt% from US 4,918,244 A. The values under
pressure have no such check (I-02).

| reflux ratio | stages | methanol in the product, ppm(wt) |
|---|---|---|
| 1.0 | 30 | 7910 |
| 1.5 | 30 | 69 |
| **2.0** | **30** | **4** |
| 3.0 | 30 | below 1 |
| 2.0 | 20 | 109 |

The flowsheet's split (6 ppm(wt) methanol) is on the safe side of the calculation at reflux 2.

Pressure: 700 kPa(a) is the lower end of the range SRC-1's description gives (7 to 25 atm); its
claims take 12 to 25 atm and prefer 12 to 20, so this is below the claimed range. The bottoms then boil at 404 K, 17 K below
LP steam. A higher pressure would shrink the recycle but need MP steam.

Assumptions: constant molar overflow (the molar heats of vaporization of isobutene, MTBE and
methanol differ by about a factor of two); ideal vapour at 7 bar; the feed taken as boiling in the
stage calculation although it enters 15 to 20 K colder; half of the water trace overhead.

## D-006 Recycle and purge (2027-01-01)

Decision: the distillate returns to the reactor; 0.5 % of it (27 kg/h) is purged to incineration,
ASSUMED.

Reason: with no outlet for light impurities they would build up. At 0.5 % an inert light impurity
of 100 ppm(mol) in the isobutene would settle near 5 mol% of the distillate. The purge costs
1.4 kg per t of MTBE. No impurity analysis is available to size it (I-03).

## D-007 Heat and power (2027-01-01)

Decision: Q1 and Q3 (the reactors) are core's conversion-step duties on the liquid basis; every
other duty, the temperatures and the pump powers come from `scripts/balance.py` (library ADR 0027).

- E-102 heats the column feed with the product, 0.85 MW, which would otherwise be steam.
- C-101: condenser 2.00 MW at reflux 2, reboiler 2.42 MW of LP steam from the column's balance.
  One unit of reflux is 0.67 MW, or 0.13 GJ per t of MTBE.
- All reaction heat (2.11 MW in the two reactors) goes to cooling water; 343 K is too cold to
  raise steam.

Result per t of MTBE: 0.465 GJ of LP steam, 256 kWh to cooling water, 0.9 kWh of electricity.

Assumptions: heats of mixing, pump heat and heat losses left out; electricity counts the process
pumps only (I-05); steam 450 kPa(a) at 421 K, cooling water 298/308 K.

## D-008 Preliminary gate-to-gate LCI (2027-01-01)

Decision: functional unit 1 kg of MTBE product, one product, no allocation. `lca/mappings.yaml`
links the isobutene to `isobutene-tba-1`, the methanol to `methanol-1`, the steam as heat and the
purge to incineration (63.8 wt% fossil carbon, level c60). Fugitive, storage and vent emissions are
excluded with reasons. The resin is cut off: about 5 t/a, margin and life ASSUMED.

**The chain is not yet the PO/TBA chain.** `isobutene-tba-1` takes its tert-butanol from
`tert-butanol-1`, which hydrates isobutene. The linked footprint therefore goes from isobutene to
tert-butanol to isobutene and overstates what MTBE from a PO/TBA plant would carry. The library
has that tert-butanol in `propylene-oxide-tba-1`, but it holds 0.7 wt% hydroperoxide, and the
dehydration entry neither removes it nor models it. Moving the link is a change to that entry and
its review (I-01). Until then the footprint should not be quoted for Rotterdam.

## D-009 Comparison with Rotterdam node M6 (2027-01-01)

Node M6 (Tan et al. 2024, DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0, an Aspen Plus
model) makes MTBE and isobutene from tert-butanol in one node. It is compared with this entry plus
`isobutene-tba-1` (0.638 t of isobutene per t of MTBE). No value of the node enters the design.

| per t of MTBE | this entry | with the dehydration | node M6 |
|---|---|---|---|
| methanol, t | 0.363 | 0.363 | 0.381 (calculated: 152.3 over 400.0 kt/a) |
| tert-butanol, t | – | 0.845 | 0.89 (calculated: 489.9 kt/a, times the 72 % of the product isobutene that leaves as MTBE, over 400.0) |
| steam, GJ | 0.465 | 5.14 | 1.90 net, all of it charged to the MTBE (calculated: 1070.6 TJ/a of LP, MP and HP steam in less 312.5 TJ/a of LLP steam exported, over 400.0 kt/a) |
| electricity, kWh | 0.9 | 5.3 | 29, isobutene included |
| MTBE purity, wt% | 99.66 | – | 99.6 |

- **Steam, about 2.7 times the node: the dehydration.** It is 91 % of the chain's steam and has no
  heat integration (`isobutene-tba-1` DESIGN.md D-012); the node is integrated and exports
  low-pressure steam. The etherification itself is small. (Corrected in review, 2027-01-01: the
  node's steam was first restated from the brief as 2.75 GJ/t, which does not follow from the
  node's steam balance; the figure above is calculated from the UNRAVEL workbook of the same node,
  `benchmarks/comparisons/unravel/reference.json`, Fossil_M6_MTBE_400kt, Zenodo
  10.5281/zenodo.14825922.)
- **Steam, against conventional MTBE units.** The brief converts the refining BREF's 1 to 2 t of
  steam per tonne to 2.9 to 5.7 GJ/t, 6 to 12 times this entry. Those units work on C4 streams, so
  they also distil the inert C4 and recover methanol from wash water. This plant does neither. Its
  reboiler also follows from an ideal stage calculation without losses, so read 0.465 GJ/t as a
  lower estimate.
- **Methanol, 5 % below the node.** The node loses about 5 % of its methanol; here only the purge
  leaves.
- **Electricity, a fifth of the node.** Only process pumps are counted (I-05).

The comparison is also run, per ADR 0080, as the pair `m6-mtbe-tba` of
`benchmarks/comparisons/unravel/` (independence `shared-basis`: the brief this entry follows had
read the node's values).

## D-010 Library registration (2027-01-01)

Coverage entry `methyl-tert-butyl-ether`, variant `tert-butanol-isobutene`. Two KPIs in
`benchmarks/oxygenates.yaml`: methanol per kg of MTBE (`mtbe-specific-methanol`, shared with
`mtbe-1`; no open plant figure, the stoichiometric floor is 0.3635 kg/kg), and steam against the
refining BREF's range as the discovery brief restates it. A single model value is not a registry
reference (ADR 0080), so node M6 is compared in `benchmarks/comparisons/unravel/` instead. No market of MTBE: no library process needs to choose between
this plant and `mtbe-1` (`isobutene-1` links `mtbe-1` directly, and feeding it from here would be a
circle), and no open statistic of production by route was read.

## ASSUMED items

- capacity, hours, product state (D-002);
- conversions, selectivity, methanol excess, temperatures, pressures, the fate of the water (D-004);
- the column's pressure, stages, reflux and split (D-005), the purge (D-006);
- the 338 K of the product after E-102, pump efficiency 0.65, steam and cooling-water levels (D-007);
- resin margin and life, the excluded emissions (D-008).

## Method and dependency table

| what | how | tool |
|---|---|---|
| flows, compositions, two design specifications, the recycle | `cheme process propagate --fill` | cheme-as-code 1.17.0 |
| duties of R101 and R102 | core's conversion-step duty | cheme-as-code 1.17.0 |
| other duties, temperatures, pumps | `scripts/balance.py` | thermo 0.6.1 |
| equilibrium, resin, azeotrope, column stages | `scripts/limits_check.py` (check script, library ADR 0069) | thermo 0.6.1 |
| LCI | `cheme assess lca --write` | cheme-as-code 1.17.0 |

Core limits hit: no stage-by-stage column for an azeotropic mixture, so C-101 is a component split
checked by a script; no property package for methanol, isobutene and MTBE.

## Open items

- I-01: link the chain to PO/TBA tert-butanol. `isobutene-tba-1` needs a peroxide decomposition step
  first (D-008).
- I-02: measured methanol/MTBE and methanol/isobutene equilibria at 5 to 10 bar, to replace UNIFAC
  in D-005.
- I-03: an impurity analysis of the isobutene, to size the purge.
- I-04: a product specification, with limits on diisobutene, tert-butanol, methanol and water.
- I-05: electricity of the cooling-water system and auxiliaries is not counted; a lower bound.
- I-06: R-101 is not sized: tube count, hot spot and resin temperature limit are open, and a loss of
  cooling has not been studied. The reaction is exothermic in a feed without inerts.
- No P&IDs, control, HAZOP or layout yet.
