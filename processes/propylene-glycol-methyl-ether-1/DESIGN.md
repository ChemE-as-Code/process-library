# Design decisions

Propylene glycol methyl ether (PGME, 1-methoxy-2-propanol) from methanol and propylene oxide,
library issue ChemE-as-Code/process-library#1888, one of the processes of the TU Delft Port of
Rotterdam model (tracker #1887). Concept stage: route and boundary, design basis, a PFD whose
material balance core solves, duties from a balance script, closed mass and element balances,
preliminary gate-to-gate LCI. One entry per decision: what was decided, why, what was rejected,
what it assumes. The numbers live in the YAML files (`process/*.yaml`, `lca/lca.yaml`) and
`scripts/balance.py`; this file keeps the reasons. Run of 2026-12-17 (cheme-as-code 1.17.0).

**Open sources only.** Everything here comes from the CC BY 4.0 dataset of Tan et al. (2024),
patents read on Google Patents, a TU Delft student pre-design in the university's open
repository, the NIST WebBook and PubChem. Property values are single facts read through the MIT
`chemicals`/`thermo` packages with the method and underlying work named (SRC-7, library ADR
0037); they are not open data and the underlying works were not read. No encyclopedia
(Ullmann's, Kirk-Othmer) and no licensed database was used. Facts are restated in
our own words; no table, figure or text is copied. NOTICE.md records the dataset's licence and
attribution.

## Source register

| id | source | locator | used for |
|---|---|---|---|
| SRC-1 | Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024) Representative model of the Port of Rotterdam input data, 4TU.ResearchData, DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0 (Aspen Plus V12 results); paper DOI 10.1007/s43615-024-00410-5 | node P3 (propylene glycol methyl ether, company I, site 3): inputs (propylene oxide from P1, methanol FS-MEOH), outputs PS-PGME, PS-DPGME, WS-IPGME, WS-PURGE, WS-WST, energy by steam level, electricity and cooling water, steam use | capacity (D-002), product split (D-004), column shares (D-005, D-006), product temperatures, the energy comparison (D-010), three benchmarks |
| SRC-2 | van den Eijnden, M.G., IJsebaert, J.C., Regenbogen, B.R., Wieland, F.A.M. (1998) The production of methoxy-propanol and methoxy-propoxy-propanol from propylene oxide and methanol, TU Delft preliminary plant design FVO 3206, https://repository.tudelft.nl/file/File_0cbbb448-04a4-4c45-8c0a-b497b4fe9b58 | chapter 2 (capacity 85 kt/a PGME and 15 kt/a DPGME, 50 weeks on stream, product specification, catalyst, steam conditions), section 2.1.1 (heats of reaction), section 2.2 (catalyst selection), section 3.1.1 (reactor), Table 2.2 (feeds), Appendix E1.2 (reactor feed and first-reactor split), Appendix E1.3 (reactor R5 data), Appendix F.1 (column data T7, T12, T21, T28), Appendix E4 (utilities) | catalyst and its dose, methanol ratio, reactor arrangement and limits, heats of reaction, column pressures and refluxes, the energy comparison (D-003 to D-007, D-010) |
| SRC-3 | Lyondell Chemical Technology, US 9,187,392 B2 (2015), Production of propylene glycol monoalkyl ether, https://patents.google.com/patent/US9187392B2/en | description and examples (Google Patents prints no column numbers) | alkali alkoxide catalyst, methanol excess of 1.5 to 5 (about 2), 100 to 180 degC, a methanol column followed by a PGME column (D-001, D-003) |
| SRC-4 | BASF AG, US 6,846,961 B2 (2005), Preparation of 1-methoxy-2-propanol, https://patents.google.com/patent/US6846961B2/en | background of the invention | the industrial NaOH process with methanol in large excess gives about 90 % PGME, 5 % 2-methoxy-1-propanol and 5 % DPGME; the 2-isomer is teratogenic and kept out of the product (D-001, D-004) |
| SRC-5 | NIST Chemistry WebBook, SRD 69, 2-Propanol, 1-methoxy- (CAS 107-98-2) | phase change data | PGME's heat of vaporization 46.2 kJ/mol over 331 to 373 K (Antosik et al. 2004), 46.4 kJ/mol (Chylinski et al. 2004) (D-007) |
| SRC-6 | PubChem (PUG REST) | CIDs 7900, 14846, 25484, 30111, 6378, 887, 10942334 | identities, InChIKeys (registry, materials.yaml); DPGME's CID 25484 (WGYZMNBUZFHYRX-UHFFFAOYSA-N) is PubChem's record for the mixture CAS 34590-94-8, the main isomer; SRC-7's `chemicals` maps that CAS to the minor isomer 2-(2-methoxypropoxy)propan-1-ol (CID 25485), so the registry keeps PubChem's (chemicals/chemicals.yaml, docs/registry.md) |
| SRC-7 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors, MIT), Python API; single values with the method and underlying work named (ADR 0037), not open data, the underlying works not read here | normal boiling points: the CRC Handbook organic table (PGME, 2-isomer, DPGME), Yaws (TPGME), CoolProp HEOS fits (oxide, methanol); vapour pressures: HEOS fits (oxide, methanol), LANDOLT (Landolt-Boernstein, PGME), Ambrose-Walton estimates (the heavier ethers, replaced by Lee-Kesler refits); liquid heat capacities: HEOS fits and Dadgostar-Shaw estimates; heats of vaporization (Morgan-Kobayashi, compared only for PGME); critical constants; Joback ideal-gas formation enthalpy of PGME; modified UNIFAC (Dortmund) groups and parameters (DOUFSG, DOUFIP2016) | scripts/balance.py (D-004, D-007); materials.yaml records the single normal boiling points and the liquid heat capacities at 400 K it reads |
| SRC-8 | the library's processes propylene-oxide-1, methanol-1 and propylene-glycol-1 | their process.yaml and lca/ | feed grades, the structure of the balance script and the LCI (D-003, D-008) |

## D-001 Route and boundary (2026-12-17)
Decision: PGME from propylene oxide and methanol in the liquid phase with dissolved sodium
methoxide as the base catalyst, in methanol excess; the excess methanol is distilled off and
recycled; vacuum columns take PGME, then an isomer cut, then DPGME; the heavy ethers leave with
the catalyst as a residue. Boundary: propylene oxide, fresh methanol and the catalyst solution
at the battery limit in; PGME and DPGME to storage, the isomer cut, the methanol purge and the
residue to incineration; LP and MP steam, cooling water and power as utility terminals.
Reason: base catalysis opens the epoxide at its less substituted carbon, so it gives mostly the
secondary alcohol PGME and little of the primary 2-isomer, which is teratogenic and must be kept
out of the product (SRC-4). Sodium methoxide rather than sodium hydroxide: hydroxide makes
propylene glycols (from the water it forms or brings) whose boiling points sit close to DPGME's
(SRC-2). An alkali alkoxide and the two-column sequence are also SRC-3's process. The
issue (#1888) asks for this base case.
Rejected: sodium hydroxide (glycols in the DPGME; SRC-2); acid or heterogeneous catalysts (acids
give about equal amounts of PGME and the 2-isomer, SRC-2 section 2.2; solid bases have no open
plant data read);
a stoichiometric methanol feed (more DPGME and TPGME).
Assumes: the product is PGME of the solvent grade; PGME acetate and the other downstream
products are not covered.

## D-002 Capacity and products (2026-12-17)
Decision: 90.0 kt/a of PGME in 8000 h/a, 11.25 t/h, with DPGME as co-product (1.41 t/h, 11.3
kt/a). given: the capacity of the Rotterdam node's PGME product PS-PGME (SRC-1, 89.999 kt/a).
The products leave at 313 K (the node's 40 degC) and 300 kPa(a) (ASSUMED, pumped to storage).
Reason: the brief asks the Rotterdam node to be used where it fits; one train of this size is
plausible (SRC-2 designs 85 kt/a).
Rejected: SRC-2's 85 kt/a (the node is newer and is the library's reference for #1887).
Assumes: 8000 h/a (ASSUMED; SRC-2 uses 50 weeks, 8400 h; the node gives annual totals only).

## D-003 Feeds, reactor feed and reactor (2026-12-17)
- Propylene oxide (S1) from `propylene-oxide-1` (HPPO, 99.99 wt%) taken as pure, 298 K, 300 kPa(a)
  (ASSUMED). The Rotterdam node takes 99.99 wt% oxide from a PO/TBA plant (node P1); the library
  has the HPPO route only, so the LCI links HPPO (a deviation, D-010).
- Fresh methanol (S2) from `methanol-1` (grade AA) taken as pure; the node's methanol holds 0.15 wt%
  water, which is not modelled (water would make propylene glycol, I-04).
- Catalyst (S3): sodium methoxide 30 wt% in methanol (the commercial strength; SRC-2 doses a 25 wt%
  solution), at 0.554 mol per 100 mol propylene oxide: SRC-2's dose (38 kg/h of NaOCH3 for 7377
  kg/h of oxide, Table 2.2), a design specification. The catalyst is not consumed by the
  reactions; it leaves with the column bottoms and is incinerated with the residue, so it is a
  consumable in the LCI. The Rotterdam node has no catalyst stream (D-010).
- Methanol ratio: 6.1 mol per mol propylene oxide at the reactor inlet, SRC-2's ratio (777
  kmol/h methanol and 127 kmol/h oxide into its reactor, Appendix E1.2); a design specification
  on the fresh methanol. SRC-3 prefers about 2 (1.5 to 5); SRC-4 names a large excess.
- Reactor R-101: a multitubular reactor whose cold feed (326 K after mixing) flows through the
  shell and takes up the reaction heat before it enters the tubes, so the reactor is adiabatic
  overall (`process/simulation.yaml` R101 mode adiabatic). SRC-2 designs it this way (feed heated
  in the shell from 55 to 140 degC, outlet 152 degC, maximum 170 degC, 27.5 bar) and names
  200 degC as the products' degradation limit. Complete conversion of the oxide (SRC-2 and the
  node leave none in any product).
- Feed pressure 3200 kPa(a), outlet 3000 kPa(a), ASSUMED: the outlet at 450 K has a bubble
  pressure of 2164 kPa(a) (scripts/balance.py), so 32 bar keeps it liquid with margin.
Reason: SRC-2's ratio and dose are the only open plant-scale values read for sodium methoxide.
Assumes: the outlet temperature, 450 K (177 degC), is the complete-conversion adiabatic balance
on thermo's liquid heat capacities (about 2.97 kJ/(kg K) over the rise) with the heats of
reaction carried to 298.15 K (D-004, D-007): a 125 K rise, 7 K above SRC-2's 170 degC limit and
below its 200 degC degradation limit (I-02). The split is not the cause: the node's split
releases 93.8 kJ per mol of oxide, SRC-2's first-reactor split (Appendix E1.2) and pure PGME
92.1, which would give 449 K, about 1 K lower (scripts/balance.py prints all three). SRC-2
reports a 97 K overall rise (feed 55 to 140 degC in the shell, outlet 152 degC, section 3.1.1)
at the same ratio and nearly the same heat (-98.63 kJ/mol oxide overall, Appendix E1.2); this
model does not reproduce it (I-02).

## D-004 Reactions and the product split (2026-12-17)
Decision: four reactions (`process/reactions.yaml`): methanol and propylene oxide to PGME and to
2-methoxy-1-propanol, PGME and oxide to DPGME, DPGME and oxide to TPGME; R-101 is a conversion
step with `selectivity:` on the oxide: 81.7 % to PGME, 0.8 % to 2-methoxy-1-propanol, 12.5 % to
DPGME (2 mol oxide each, 0.0625 kmol per kmol) and 5.0 % to TPGME (3 mol each, 0.01667 kmol per
kmol). given: derived from the node's five outputs (SRC-1): the PGME, 2-isomer, DPGME and TPGME
of PS-PGME, PS-DPGME, WS-IPGME and WS-WST in kmol, with the oxide each contains, over the oxide
fed; the node's split closes on its oxide input within 0.1 %. Core solves the extents exactly.
DPGME formed from the 2-isomer is lumped with DPGME, TPGME with the heavier ethers; DPGME and
TPGME are each one component (the commercial isomer mixtures).
Heats of reaction: -98.36 kJ/mol for PGME (SRC-2, section 2.1.1, Benson groups at 157 degC);
-112.58 kJ/mol for the second oxide at 177 degC (SRC-2's value for the 2-isomer and oxide,
ASSUMED for PGME and DPGME). SRC-2 does not state the phase basis; the values are taken as liquid
values at their temperatures and carried to the 298.15 K liquid basis of scripts/balance.py by
Kirchhoff on thermo's liquid heat capacities (ASSUMED reading): -92.08 and -109.46 kJ/mol.
Cross-check: the Joback ideal-gas formation enthalpy of PGME (chemicals 1.5.2) with the liquid
values of the reactants gives -104.0 kJ/mol on the liquid basis at 298.15 K with PGME's
NIST-anchored heat of vaporization (D-007) and -97.9 kJ/mol with thermo's own estimate
(scripts/balance.py prints both): 6 to 13 % more exothermic than SRC-2's value at 298.15 K, so
the heat of reaction is uncertain by about that much (each 6 % is about 7 K on R-101's outlet,
I-02).
Reason: the brief makes the node a primary source; it is the newest open model of a running
plant's class and fixes the products the LCI needs.
Rejected: a consecutive-reaction model fitted to the ratio (as propylene-glycol-1 does): with one
relative rate fitted to the node's DPGME (r = 0.916 at 6.1 mol/mol) it gives TPGME/DPGME of 0.052
in moles against the node's 0.267 (scripts/balance.py prints it), so the node's split is not
the kinetic outcome of SRC-2's ratio. It puts about 12 times more of the converted oxide into
heavy ethers than SRC-2's first reactor (17.5 % against 1.4 %; SRC-2: 89.2 % to PGME, 9.3 % to
the 2-isomer, 1.4 % to DPGME, i.e. 0.69 kmol DPGME per 100 kmol oxide, Appendix E1.2) and about
3.5 times SRC-4's 5 % DPGME; it has about 12 times less 2-isomer than SRC-2 (9.3 %) and about 6
times less than SRC-4 (about 5 %). The model of the node is not published; this entry takes
its split as given and keeps SRC-2's ratio for the recycle and the duties (I-01).
Sensitivity: with SRC-4's 90/5/5 split the plant would need 0.724 kg oxide per kg PGME instead
of 0.794 and would send about 0.05 kg/kg of 2-isomer to the isomer cut.

## D-005 Methanol recovery and purge (2026-12-17)
Decision: the methanol column C-201 at 101.3 kPa(a) top and 131.3 kPa(a) bottom with reflux 0.22
(SRC-2's T7, 25 theoretical stages) takes 99.98 % of the methanol and all traces of oxide
overhead (ASSUMED, so that the PGME product holds about 480 ppm(wt) methanol as the node's
PS-PGME does); the glycol ethers and the catalyst stay at the bottom. The distillate returns to
the reactor (tear S4); a 0.16 % liquid bleed (X201) goes to incineration, sized to the node's
WS-PURGE (0.341 kt/a; this plant 0.328 kt/a). LP steam (450 kPa(a), 421 K) boils the bottoms at
404 K.
Reason: the recycle is the largest stream of the plant (2.27 kg/kg PGME); SRC-2 and SRC-3 put
the methanol column first.
Rejected: a vapour purge as the node's (99.7 wt% methanol, 99.9 mol%, at 64.5 degC; SRC-1, node
P3 WS-PURGE): a liquid bleed is the same
mass with no vent system to model (D-010).
Assumes: the purge removes light impurities (aldehydes from the oxide, water); none is modelled.

## D-006 Purification columns (2026-12-17)
Decision: three component-split columns with the node's shares (SRC-1):
- C-301 takes 99.0 % of the PGME, 29.4 % of the 2-isomer and the methanol left after C-201
  overhead as the product (99.66 wt% PGME, 0.29 wt% 2-isomer, 0.05 wt% methanol); reflux 4.93
  (SRC-2's T12, 64 theoretical stages);
- C-302 takes 99.7 % of the rest of the PGME, 99.0 % of the 2-isomer and 1.0 % of the DPGME
  overhead as the isomer cut to incineration (the node's WS-IPGME: 55 wt% PGME, 38 wt% 2-isomer,
  7 wt% DPGME); reflux 2.28 ASSUMED by analogy with SRC-2's T21;
- C-303 takes 99.15 % of the DPGME and 2.5 % of the TPGME overhead as the DPGME product (99.0 wt%,
  0.92 wt% TPGME, the node's PS-DPGME); reflux 0.16 (SRC-2's T28); the TPGME and the catalyst
  leave at the bottom to incineration.
Column pressures ASSUMED: C-301 50/70, C-302 20/30, C-303 5/10 kPa(a) (top/bottom), so that MP
steam (1500 kPa(a), 471 K) boils every bottoms (443, 449 and 454 K). SRC-2 runs its product
columns near atmospheric pressure; with this split their bottoms would boil at 481 to 491 K,
above MP steam, because the node's bottoms hold more heavy ethers.
Reason: the node's shares fix the products the LCI needs; SRC-2 gives the only open refluxes.
Rejected: SRC-2's own split (its PGME spec is above 99.9 % with under 0.1 % 2-isomer; the node's
product is 99.6 % PGME with 0.29 % 2-isomer; the node is followed here).
Assumes: the shares are reachable at these refluxes and pressures (stage counts not checked, I-03).

## D-007 Energy model, properties and utilities (2026-12-17)
Decision: `scripts/balance.py` (library ADR 0027) gives the temperatures core does not derive
and every duty; its results are written into the flowsheet as `provenance: assumed` with the
script named. Phase equilibrium: modified UNIFAC (Dortmund) on the salt-free liquid, ideal
vapour, the catalyst non-volatile. Vapour pressures: thermo's correlations for the oxide,
methanol and PGME; for the 2-isomer and DPGME thermo's estimates miss the normal boiling point
in pressure (by -45 % and +71 %), so the Lee-Kesler correlation is used with chemicals' critical
constants and an acentric factor refitted to the normal boiling point; TPGME's estimate is within
3 % and is refitted the same way for consistency (one correlation and one Clausius-Clapeyron
heat of vaporization for all the heavier ethers; its acentric factor moves from 1.125 to 1.151).
Heats of vaporization: thermo's for the oxide and methanol; PGME's anchored to NIST's 46.2 kJ/mol at 352 K (SRC-5,
the middle of its 331 to 373 K range) with Watson's rule (thermo's estimate is 13 % lower);
Clausius-Clapeyron on the refitted curves for the other three. Enthalpies on liquid heat
capacities from 298.15 K; the heats of reaction are carried to that basis (Kirchhoff, D-004),
which lowers the heat released in R-101 from 4.26 to 4.01 MW and its outlet by 6 K. The normal boiling points are chemicals 1.5.2's; SRC-2 lists DPGME 15 K
lower (188 degC, the mixture against one isomer).
Column duties: condenser = (reflux + 1) times the distillate's latent heat at its bubble point;
reboiler from the column's energy balance. Utilities: LP steam 450 kPa(a) for C-201, MP steam
1500 kPa(a) for C-301 to C-303, cooling water 298/308 K (ASSUMED levels); pumps V dP at an
efficiency of 0.65 (ASSUMED), 10 kW per vacuum system (ASSUMED, no source read). No heat
integration (I-05). The plant's energy balance closes (scripts/balance.py prints 0.000 %).
Per kg of PGME: steam 1.391 kWh (5.01 GJ/t; LP 0.566, MP 0.825, of which C-301 0.801), cooling
water 1.737 kWh, power 0.0093 kWh.
Reason: DWSIM is not available here (L-1) and no property package of core covers these liquids
(L-2); the script follows propylene-glycol-1's.
Assumes: no heats of mixing, the catalyst's heat capacity left out (under 0.3 wt% of every stream
but the residue), no heat losses.

## D-008 LCA scope (2026-12-17)
Decision: preliminary gate-to-gate inventory per kg of PGME (`lca/lca.yaml`), every exchange from
the flowsheet. Links (`lca/mappings.yaml`): the oxide to `propylene-oxide-1`, the methanol to
`methanol-1`, the catalyst to the shared sodium methoxide 30 % entry, the LP and MP steam as heat,
the isomer cut and the residue to incineration at 60 wt% fossil carbon (53.6 and 55.3 wt% by their
compositions, the nearest level), the purge at 30 wt% (37.5 wt%, halfway, 0.01 points nearer
c30); electricity and cooling water through the shared entries. Fugitive, storage, vacuum-vent
and condenser-vent emissions are excluded with reasons.
Reason: the library's practice for a concept plant (propylene-glycol-1, ethyl-acetate-1).
Assumes: the residue's sodium leaves as salt in the incinerator, not modelled.

## D-009 Allocation (2026-12-17)
Decision: mass allocation between PGME (88.84 %) and DPGME (11.16 %); the three wastes carry
none.
Reason: one reactor and one train make both, set by one variable (the methanol ratio), so
subdivision is not possible; both are glycol ether solvents of similar price class (no open,
dated price sourced).
Rejected: economic allocation (no open price, I-06); system expansion (no DPGME route in the
library).
Deviation from the library hierarchy: the WBCSD price-ratio test is not shown (no open prices).

## D-010 Comparison with the Rotterdam node and FVO 3206 (2026-12-17)
Per year at 8000 h, this plant against the node P3 (SRC-1):

| | this plant | node P3 | note |
|---|---|---|---|
| propylene oxide | 71.47 kt/a | 71.43 kt/a | split derived from the node (D-004) |
| methanol (fresh and in the catalyst) | 36.02 kt/a | 36.07 kt/a | the node's has 0.15 wt% water |
| sodium methoxide | 0.37 kt/a | none | the node has no catalyst stream |
| PGME | 90.0 kt/a | 90.0 kt/a | given (D-002) |
| DPGME | 11.30 kt/a | 11.29 kt/a | |
| isomer cut | 1.64 kt/a | 1.64 kt/a | |
| methanol purge | 0.33 kt/a, liquid | 0.34 kt/a, vapour | D-005 |
| residue | 4.59 kt/a | 4.22 kt/a | ours holds the catalyst |
| steam | 5.01 GJ/t PGME (LP 2.04, MP 2.97) | 6.11 GJ/t (LLPS 0.44, MPS 5.61, HPS 0.05) | -18 % |
| cooling water | 6.25 GJ/t | 7.37 GJ/t | -15 % |
| electricity | 9.3 kWh/t | 3.9 kWh/t | +140 %, mostly the ASSUMED vacuum |

SRC-2 lists 5.91 MW of LP and 7.56 MW of MP steam to its reboilers for 85 kt/a of PGME in 8400 h,
1331 kWh/t (4.79 GJ/t), and 0.156 MW of electricity, 15.4 kWh/t; this plant's steam is 5 % above
SRC-2's and 18 % below the node's. The node's columns are not published, so the gap to it is not
explained; heat losses, tracing and start-up are not counted here. The benchmarks
(`benchmarks/oxygenates.yaml`) bind the node's values and explain each difference.
Where this design deviates from the node: the oxide comes from the library's HPPO plant, not a
PO/TBA plant; a catalyst is fed and incinerated; the purge is a liquid; methanol is taken as dry;
the product columns run under vacuum on MP steam where the node uses mostly MP steam with a
little HP and lowest-pressure steam.

## Core and tool limits

- L-1: DWSIM does not run here (no .NET runtime on this machine), so `cheme process simulate` was
  not used; a DWSIM cross-check of C-201 and C-301 is open (I-07).
- L-2: no benchmarked property package of core covers these oxygenated liquids with a dissolved
  salt, so `cheme process props --fill` is not used; materials.yaml's property method is a
  placeholder.

## ASSUMED items

Flowsheet values: 80 `assumed`, 12 `given`, 37 `calculated` (`process/flowsheet.yaml`; every
duty and the script's temperatures count as assumed by ADR 0027). The engineering assumptions:
1. 8000 h/a (D-002).
2. Feed purities: the oxide and the methanol taken as pure (D-003).
3. Feed and product pressures 300 kPa(a), feed temperatures 298 K (D-003, D-002).
4. Reactor pressure 3200/3000 kPa(a) (D-003).
5. Heats of reaction of the 2-isomer, DPGME and TPGME transferred from SRC-2's values, and SRC-2's
   values read as liquid values at their temperatures and carried to 298.15 K (D-004).
6. C-201 recovers 99.98 % of the methanol (D-005).
7. Purge fraction 0.16 % sized on the node (D-005).
8. Column pressures of C-301, C-302 and C-303 (D-006).
9. C-302's reflux 2.28 by analogy (D-006).
10. Utility levels: LP 450 kPa(a), MP 1500 kPa(a), cooling water 298/308 K (D-007).
11. Pump efficiency 0.65 and 10 kW per vacuum system (D-007).
12. No heat integration, heat losses or heats of mixing (D-007).
13. Mass allocation without the price-ratio test (D-009).

Share of energy resting on assumptions: every duty is a script estimate; its inputs are sourced
for the C-201 and C-301 refluxes and splits (SRC-1, SRC-2), which carry 98.3 % of the steam. Of
the steam, 0.6 % (C-302) rests on an assumed reflux and 1.1 % (C-303) on SRC-2's T28 reflux;
the vacuum pressures of C-301 to C-303 (ASSUMED) move their latent heats by a few per cent. Of
the electricity, 29 % is the ASSUMED vacuum power.

## Open items

- I-01: the product split is the node's, not a kinetic result; an open kinetic source for the
  sodium methoxide route would let the split follow the methanol ratio (D-004).
- I-02: the adiabatic outlet (450 K) is 7 K above SRC-2's 170 degC limit (D-003). The node's
  split adds only about 1 K (SRC-2's split gives 449 K), so a different split is no remedy; a feed
  below 316 K (scripts/balance.py), a cooled reactor or staged oxide addition would be. The model
  rises 125 K where SRC-2 reports 97 K (55 to 152 degC) at the same 6.1 mol/mol and nearly the
  same heat; SRC-2's path implies either about 3.9 kJ/(kg K) if its full -98.63 kJ/mol is
  released, or about 78 to 88 kJ/mol oxide released on the 3.1 to 3.5 kJ/(kg K) of its ChemCad
  reactor sheet (Appendix E1.3), against about 2.97 kJ/(kg K) and 93.8 kJ/mol here. Not
  reconciled: the heat-capacity and enthalpy model, the phase and temperature basis of SRC-2's
  heats (D-004) and the cross-check's 6 to 13 % spread are to be checked. Applying the heats as
  quoted, without the Kirchhoff step, would give 456 K.
- I-03: stage counts and the reachability of the node's shares are not checked (D-006).
- I-04: water in the methanol and the oxide, and the propylene glycol it would make, are not
  modelled (D-003).
- I-05: no heat integration (the reactor effluent at 450 K could heat C-201's feed or reboiler).
- I-06: open, dated prices of PGME and DPGME for the allocation test (D-009).
- I-07: a DWSIM cross-check of the methanol and PGME columns where DWSIM runs (L-1).
- I-08: the PubChem record for TPGME is the main isomer's (CID 30111, filed under CAS 20324-33-8);
  the mixture's CAS 25498-49-1 has no PubChem record. DPGME carries PubChem's record for its
  mixture CAS (CID 25484, the main isomer), not the chemicals package's minor isomer (SRC-6).
