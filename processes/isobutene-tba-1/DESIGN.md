# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Numbers
live in `process/*.yaml` with their provenance; this file keeps the reasons. Issue:
process-library#1909, tracker #1887. Concept stage, unreviewed.

## Source register

Only open sources are used: patents, the openly licensed Rotterdam dataset and open Python
packages. No encyclopedia, licensed database or vendor document was read for a number.

| id | source | used for |
|---|---|---|
| SRC-1 | US 7,235,704 B2 (Oxeno Olefinchemie, 2007), Process for preparing isobutene from tert-butanol, <https://patents.google.com/patent/US7235704B2/en>; its Example 2 (one reactor, columns 4, 6, 9 and 16, decanter), which the patent labels a prophetic example: its figures are not reported as carried out | route, reactor conditions, per-pass conversion, C8 formation, column arrangement and splits, recycle composition, C-401's overhead vapour, product water target |
| SRC-2 | US 4,423,271 A (Chemische Werke Huels, 1983), Process for producing high purity isobutene by dehydrating tertiary butanol, <https://patents.google.com/patent/US4423271A/en> | cross-check: liquid phase over acidic resin, temperature range, isobutene selectivity above 99.9 %, the tert-butanol/water azeotrope near 88 wt% tert-butanol |
| SRC-3 | Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024), Representative model of the Port of Rotterdam input data, 4TU.ResearchData, DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0 (paper DOI 10.1007/s43615-024-00410-5); nodes M6 and P1 (`NOTICE.md`) | the order of the capacity, the product state, cross-checks of purity, yield, steam and electricity (D-012) |
| SRC-4 | the library's `tert-butanol-1` (its product stream S12 and its LCI dataset) | the feed's composition and state, the LCI link (D-003, D-010) |
| SRC-5 | Bell, C. et al.: chemicals 1.5.2 and thermo 0.6.1 (MIT), through cheme-as-code 1.17.0 | formation enthalpies, heat capacities, heats of vaporization, vapour pressures, liquid volumes, modified UNIFAC (Dortmund) groups and parameters, read at run time and never written into a file (D-009) |
| SRC-6 | Honkela, M. (2005), Dimerisation of isobutene on acidic ion-exchange resins, doctoral thesis, Helsinki University of Technology, ISBN 951-22-7931-2, <http://lib.tkk.fi/Diss/2005/isbn9512279312/>; section 4.3, eq. 4.11 (free to read, facts only) | cross-check: the equilibrium constant of the dehydration fitted at 60 to 90 degC (D-013) |

## D-001 Route and boundary (2026-12-17)

Decision: liquid-phase dehydration of tert-butanol over a strongly acidic sulfonic-acid
ion-exchange resin in a fixed bed, after SRC-1 Example 2, with the work-up of that example: an
isobutene column, a decanter with a drying column, a C8 column and a tert-butanol recovery
column whose wet distillate is recycled. The boundary is the plant: dry tert-butanol in;
high-purity isobutene, a C8 purge and process water out; LP and MP steam, cooling water and
power as utilities.

Reason: #1909 asks for isobutene (and MTBE) from tert-butanol dehydration; the route chosen here
is liquid-phase dehydration over an acidic resin with distillative water removal, because SRC-1
gives one complete, consistent (prophetic) example of it, with every stream of the work-up, and
SRC-2 confirms the conditions and the selectivity with experimental examples. The liquid phase
keeps the reaction selective at moderate temperature.

Rejected: gas-phase dehydration over alumina or silica-alumina at higher temperature (no open
source read with a complete example; more energy to evaporate the feed). MTBE co-production as
in Rotterdam's node M6 (SRC-3): #1909 names MTBE too, but this entry leaves MTBE synthesis from
tert-butanol out of scope and makes isobutene only; the library's `mtbe-1` makes MTBE by
another route (raffinate isobutene and methanol). The MTBE part of #1909 has a discovery brief,
`docs/discovery/1909-mtbe-from-tert-butanol.md`, and since 2027-01-01 the entry `mtbe-tba-1` (I-08).
Reactive distillation (no column model in core).

Assumptions: the resin's life and its acid release are not modelled (I-04).

## D-002 Capacity, product and operating hours (2026-12-17)

Decision: 100 kt/a of isobutene in 8000 h (12.5 t/h), ASSUMED; the product leaves the drying
column's bottom as a liquid and is delivered at 800 kPa(a).

Reason: of the order of Rotterdam node M6's isobutene product (Tan et al. 2024, 4TU dataset DOI
10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node M6, stream PS-IB: 97.1 kt/a), and a round
size like the library's other C4 plants (tert-butanol-1, isobutene-1). The delivery state follows
the same stream (node M6, PS-IB: liquid at 8 bar and about 61 degC). The product here leaves at
about 324 K without a cooler; storage is outside the boundary.

Rejected: a world-scale MTBE-cracking size (isobutene-1 has 50 kt/a by another route).

Assumptions: 8000 h/a; no turndown case.

## D-003 Feed (2026-12-17)

Decision: the feed is the dry tert-butanol of `tert-butanol-1` (its stream S12: 99.96 wt%,
0.04 wt% water, 313 K, 300 kPa(a)); its flow is solved for 100 kt/a.

Reason: the library has that producer, so the LCI can be linked kg for kg (D-010).

Deviation: Rotterdam node M6 takes wet tert-butanol from the PO/TBA plant P1 (Tan et al. 2024,
4TU dataset DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node M6, input FS-TBA from P1:
97.27 wt% tert-butanol, 2.38 wt% water, 90 degC), and SRC-1 Example 2 feeds about 90 wt%
tert-butanol. The water of the feed only shifts the recovery column's load: the reactor sees the
recycle's water either way (D-007). A PO/TBA feed (node P1) would add its own impurities, which
are not modelled.

## D-004 Reactor and reaction model (2026-12-17)

Decision: one fixed-bed reactor R-101 at 393.15 K and 1950 kPa(a) inlet, liquid only, heated with
LP steam so that the bed stays near isothermal. A conversion step: 26.8 % of the tert-butanol
entering converted per pass, and 2.26e-4 kmol of C8 olefin (as 2,4,4-trimethyl-1-pentene) per
kmol converted. Reactions DEH and DIM in `process/reactions.yaml`.

Reason: SRC-1 Example 2's reactor runs at 120 degC and about 19 bar(a) (the patent's range 80 to
150 degC, 5 to 25 bar, and the bed within 15 K), and its Table 2 gives 8.314 kg/h of
tert-butanol in and 6.088 kg/h out, a conversion of 26.8 %; the same example's C8 in the C8
column's distillate gives the dimer rate (about 99.95 % selectivity to isobutene; SRC-2 states
above 99.9 %). The effluent's bubble pressure by modified UNIFAC (Dortmund) is about 1550 kPa(a),
below the reactor's 1900 kPa(a) outlet, so no gas forms (scripts/balance.py prints the check).

Rejected: an equilibrium or kinetic model: no open kinetic data with the resin's activity was read,
and the conversion of one example is what is known.

Assumptions: SRC-1 labels Example 2 a prophetic example, so its conversion, its C8 rate, its
runback and its space-time yield are paper values the patent does not report as carried out;
they are ASSUMED here for that reason, and for a plant bed and this feed (the reactor feed here
holds about 12.3 wt% water against about 14.6 wt% in the example; less water helps the
equilibrium). D-013 compares the 26.8 % with SRC-2's experiments and an equilibrium estimate: it
is probably optimistic (I-07). The
endothermic duty (2.06 MW) is core's conversion-step duty on the liquid basis (D-009). Resin
volume about 2.2 m3 at SRC-1's space-time yield, a prophetic example's figure (I-04).

## D-005 Isobutene column C-401 and decanter V-131 (2026-12-17)

Decision: C-401 at about 600 kPa(a) top, 620 kPa(a) bottom, total condenser on cooling water,
MP steam reboiler; a component split: all but 10 ppm of the isobutene overhead with 4.1 % of the
water, no tert-butanol or C8 overhead (ASSUMED). The condensate joins the drying column's
overhead in the decanter V-131, which settles a water phase.

Reason: SRC-1 Example 2's column 4 runs at about 6 bar so that the isobutene condenses on cooling
water; its net water overhead over the reactor's water gives the 4.1 %.

Assumptions: the split is ASSUMED; stages are not counted (no column model, I-01).

## D-006 Drying column C-1601 and product purity (2026-12-17)

Decision: the decanter's isobutene phase (about 0.1 wt% dissolved water) goes to a stripping
column C-1601 without reflux; 22 % of its isobutene and 97.5 % of its water go overhead (towards
the water/isobutene azeotrope) back to the decanter; the bottoms is the product, 99.997 wt%
isobutene with about 34 ppm(wt) water (ASSUMED split, the arrangement of SRC-1 Example 2's
column 16).

Reason: SRC-1 aims at 99.9 % or more with below 250 ppm water and prefers below 50 ppm. A stripper
without reflux fed with water-saturated isobutene can send overhead at most the water of the
hetero-azeotrope, y(H2O) <= Psat(H2O, T top)/P top, about 1.97 mol% at 600 kPa(a) and 322 K (thermo
0.6.1); to take 97.5 % of the water overhead it therefore needs at least about 17 % of the
isobutene overhead, with infinite stages. 22 % is taken (ASSUMED), so the overhead holds
1.46 mol% water, about three quarters of that bound, leaving room for a finite column;
scripts/balance.py prints the check.

Deviation: SRC-1 Example 2's column 16 takes about 15 % of its feed overhead (0.300 of 1.988 kg/h)
with about 75 % of its water (0.5 wt% water overhead from a feed with 0.1 wt%); at that share the
bound would leave at least about 240 ppm(wt) water in the product, within the patent's below
250 ppm but not its preferred below 50 ppm. The patent gives no water figure for its product. The
larger overhead raises C-1601's reboiler from about 0.23 to 0.35 MW (D-008).

Deviation: Rotterdam node M6's isobutene is 99.76 wt% with 0.17 wt% tert-butanol and 0.07 wt%
methanol (Tan et al. 2024, 4TU dataset DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node M6,
stream PS-IB); this model has no tert-butanol in the product (C-401 takes none overhead) and no
methanol (no MTBE section), so its purity is higher than the node's. The patent's other trace
components (about 0.035 % in its product) are not modelled (I-06).

## D-007 C8 column C-601, recovery column C-901 and the wastes (2026-12-17)

Decision:
- C-601 (590/610 kPa(a), reflux 10 ASSUMED, MP steam) takes all the C8 and the isobutene trace
  overhead with 0.043 % of the tert-butanol and 0.027 % of the water of its feed, after SRC-1
  Example 2's column 6 (its distillate holds about 65 wt% tert-butanol, 12.5 wt% water). This
  purge (about 28 kg/h, about 68 wt% tert-butanol, 20 wt% C8, 11.5 wt% water) goes to
  incineration.
- C-901 (120/128/135 kPa(a), LP steam) takes 71.2 % of the water and practically all the
  tert-butanol overhead: its converged distillate, about 83.9 wt% tert-butanol and 16.1 wt%
  water, returns to the reactor, close to the 16.4 wt% water of SRC-1 Example 2's recycle (its
  column 9 distillate), on the water side of the azeotrope (about 88 wt% tert-butanol at normal
  pressure, SRC-2). Its bottoms keep about 50 ppm(wt) tert-butanol, ASSUMED equal to the
  0.005 wt% of other components (2-butanol, C12) in the example's column-9 bottoms (99.995 wt%
  water); the patent gives no tert-butanol figure for that stream. They join the decanter's
  water phase; E-901 cools them to 313 K (ASSUMED) for the site's biological wastewater
  treatment.

Reason: a recycle near the example's composition is what makes its conversion apply here
(D-004); a drier recycle would need far more boil-up against the azeotrope.

Deviation: SRC-1 Example 2 runs all its columns, column 9 included, at about 6 bar(a) at the top;
C-901 runs near atmospheric pressure (120/128/135 kPa(a), ASSUMED), so that its bottoms boil at
about 381 K and LP steam (421 K) heats its reboiler with a wide margin. Only the example's recycle
composition is taken over, not the column's pressure or its boil-up; the boil-up is calculated
here (D-008), and the azeotrope compared against (SRC-2) is also a normal-pressure figure.

Assumptions: the splits and C-901's pressures are ASSUMED (I-01).

## D-008 Heat and power: every energy flow (2026-12-17)

Decision: every duty is either core's or scripts/balance.py's (library ADR 0027, checked by
`scripts/check_balance_scripts.py`):
- R101 (Q2, 2.06 MW, LP steam): core's conversion-step duty; the script's own estimate, 2.10 MW,
  agrees within 2 %;
- E-101 (Q1, 3.27 MW, LP steam): the mixed feed from 347.6 K to 393.15 K;
- C-401 (Q3 6.80 MW MP steam, Q4 6.50 MW condenser): the overhead vapour per kg of product of
  SRC-1 Example 2's column 4 (runback 5.1 plus distillate 2.568 kg/h per 1.688 kg/h of product,
  4.54 kg/kg; the patent's own reflux is about 2.0 on its distillate), ASSUMED for the plant;
  with this model's larger distillate per kg of product it gives a reflux of about 3.4 here;
- C-601 (Q5 0.01 MW, Q6 0.05 MW): reflux 10, ASSUMED;
- C-901 (Q7 12.90 MW LP steam, Q8 15.98 MW condenser): the boil-up at 1.3 times its minimum
  (ASSUMED factor). The minimum comes from the pinches of the tert-butanol/water binary at the
  feed's adiabatic flash (128 kPa(a), about 22 % vapour): the stripping section governs (minimum
  V/B about 4.6), not the rectifying (minimum reflux about 0.08). The condenser also takes the
  feed's flashed vapour, so it exceeds the reboiler;
- C-1601 (Q9 0.35 MW LP steam, Q10 0.33 MW): no reflux, 22 % of its isobutene feed overhead
  (D-006);
- E-901 (Q11 0.28 MW): the wastewater to 313 K;
- pumps P1 to P3 (0.085 MW): V dP over an efficiency of 0.65, ASSUMED; the only electricity.

Steam levels: LP steam 450 kPa(a) (421 K) for E-101, R-101, C-901 and C-1601; MP steam
1500 kPa(a) (471 K) for C-401 and C-601, whose bottoms boil near 410 K, too close to LP steam's
421 K (ASSUMED levels). Cooling water 298/308 K.

Result per t of isobutene: 5.35 GJ LP and 1.96 GJ MP steam (7.32 GJ, condensing heat),
6.66 GJ to cooling water, 6.85 kWh electricity.

Share resting on assumptions: of the 25.4 MW of steam, only Q2 (2.06 MW, 8 %) is core's
calculation from the reaction; the other 92 % come from the script with ASSUMED column
parameters (C-401's runback from a prophetic example, C-901's factor 1.3, C-601's reflux,
C-1601's overhead share) and the preheat
target. C-901 alone is 51 % of the steam.

Checked and rejected: a feed/bottoms interchanger (S13 against S2): it lowers E-101's duty but
moves C-901's feed towards liquid, so the rectifying section's minimum then governs and the
reboiler rises by about as much as E-101 saves; no net gain in this model. Heat integration of
C-401's condenser (about 323 K) with anything is impossible at that level; other integration (for
example vapour recompression on C-901) is open (I-03).

Assumptions: no heat integration; heats of mixing left out; C-401's runback is a prophetic
example's, not a measured one, and probably high (I-01, I-03); electricity is a lower bound (I-05).

## D-009 Thermodynamic and property basis (2026-12-17)

Decision: heats of reaction on the liquid basis at 298.15 K from chemicals 1.5.2's ideal-gas
formation enthalpies less thermo 0.6.1's heats of vaporization (DEH +35.83 kJ/mol, DIM
-70.01 kJ/mol; the diisobutene heat of vaporization is an estimate); liquid heat capacities at
380 K in `process/materials.yaml` for core's conversion-step duty. Phase equilibrium in
scripts/balance.py: modified UNIFAC (Dortmund) with thermo's vapour pressures and an ideal vapour;
the group parameters are read from thermo at run time.

Reason: core has no property package benchmarked for tert-butanol, water, isobutene and C8
olefins (`cheme process methods`); UNIFAC (Dortmund) is the open predictive model that covers
all four.

Assumptions: UNIFAC (Dortmund) puts the tert-butanol/water azeotrope at about 37.5 mol% water at
120 kPa(a) against about 35 mol% (about 88 wt% tert-butanol at normal pressure, SRC-2), and behaves oddly (a near-flat
region, possibly a spurious liquid split) between about 70 and 95 mol% water (I-02).

## D-010 Preliminary gate-to-gate LCI (2026-12-17)

Decision: `lca/lca.yaml`, functional unit 1 kg of isobutene (product:IBP), cradle-to-gate,
no co-product (the C8 purge and the water are wastes); `lca/mappings.yaml`:
- feed:TBAF linked to `tert-butanol-1`'s dry tert-butanol, kg for kg;
- LP and MP steam counted as the heat they deliver (kWh), electricity and cooling water through
  the shared mappings;
- product:WW to wastewater treatment by mass; product:C8P to incineration at about 62 wt% fossil
  carbon (level c60, ADR 0054);
- fugitive, storage and vent emissions excluded with reasons (no P&ID yet); the resin
  replacement cut off (about 5 t/a, ASSUMED, I-04).

Result: `cheme assess lca --balance` closes mass, element and carbon balances; the dataset is
publishable. The screening footprint has gaps for every background exchange in a local run, as
for the library's other concept entries; the Atlas LCI build links them.

## D-011 Market, benchmarks and coverage (2026-12-17)

Decision: `markets/isobutene.yaml` holds a technology market
`market:isobutene:GLO:tert-butanol-dehydration` with this plant as its one supplier; no
production mix of isobutene, because no open statistic of isobutene production by route was read
and a share between this route and `isobutene-1` (MTBE cracking) would be a guess. Two KPIs in
`benchmarks/olefins.yaml` (tert-butanol per kg of isobutene, steam per t) record
`no_open_reference`: the patents are this dataset's own basis, and node M6 cannot be split from
its MTBE (D-012). Coverage entry `isobutene-tba` at rank 192, fed by `tert-butanol`.

Consumers: `mtbe-tba-1` takes this isobutene (since 2027-01-01). `tert-butanol-1` and `mtbe-1` take
the isobutene of a C4 raffinate and are not linked.

## D-012 Cross-check with the Rotterdam dataset and deviations (2026-12-17)

Rotterdam node M6 (Tan et al. 2024, 4TU dataset DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545,
node M6) dehydrates P1's tert-butanol and makes MTBE (399.95 kt/a, stream PS-MTBE) and isobutene
(97.10 kt/a, stream PS-IB) together. Its values are used for the order of the capacity and the
product state (D-002) and compared below; none sets a design value beyond those.

| quantity | this design | node M6 | comment |
|---|---|---|---|
| isobutene purity | 99.997 wt% | 99.76 wt% (PS-IB) | D-006: no tert-butanol or methanol in this model's product |
| isobutene yield on tert-butanol | 99.84 mol% | about 95 % as isobutene equivalent (calculated: PS-IB plus the isobutene of PS-MTBE, over the tert-butanol of FS-TBA) | the node loses tert-butanol and isobutene in its wastewater (WS-WTR1), a hydrocarbon purge (WS-WTR2) and a stack gas (WS-GAS1); this model has the patent's selectivity and loses only the C8 purge and about 45 ppm in the water |
| steam per t isobutene | 7.32 GJ/t (no integration) | about 2.2 GJ/t isobutene equivalent net, 3.1 GJ/t without its low-pressure steam export (calculated from the node's steam energies per year in its UNRAVEL workbook, `benchmarks/comparisons/unravel/reference.json`; corrected 2027-01-01 from 3.1 and 3.9, which that workbook does not reproduce) | the node's balance covers MTBE synthesis too and exports low-pressure steam, so it cannot be split; the gap points at heat integration and C-401's reflux (I-03, I-01) |
| electricity per t | 6.85 kWh/t (pumps) | about 33 kWh/t isobutene equivalent (calculated) | I-05: this model counts the pumps only |
| feed | dry tert-butanol, 313 K | 97.27 wt% tert-butanol, 90 degC, from P1 (FS-TBA) | D-003 |
| product state | liquid, 800 kPa(a), 324 K | liquid, 8 bar, 61.4 degC (PS-IB) | D-002 |

Node P1 (PO/TBA) sends 503.6 kt/a of wet tert-butanol (97.27 wt%, about 490 kt/a of
tert-butanol) to M6 (Tan et al. 2024, node P1, the link to
M6); the library's feed comes from isobutene hydration instead (`tert-butanol-1`), a different
upstream.

## D-013 Cross-check of the conversion per pass (2026-12-30)

Question (I-07): the 26.8 % per pass comes from one example that SRC-1 labels prophetic. Do
experiments and the equilibrium support it? `scripts/conversion_check.py` (a check script,
library ADR 0069) calculates both; it supplies the flowsheet no value.

| at 120 degC | tert-butanol in the reactor feed | conversion per pass |
|---|---|---|
| this design | 87.7 wt% | 26.8 % |
| equilibrium, ideal-gas data and modified UNIFAC (Dortmund) | 87.7 wt% | 23.4 % (15.4 to 33.4 % for 2 kJ/mol either way in the Gibbs energy of reaction, an ASSUMED error band) |
| equilibrium, SRC-6's fitted constant, extrapolated from 60 to 90 degC | 87.7 wt% | 21.6 % |
| SRC-2 Example 9, laboratory | 90 / 80 / 70 wt% | 23.1 / 20.2 / 18.4 % |
| SRC-2 Example 2, flow-sheet example | 80 wt% | 16.2 % |
| SRC-2 Examples 5 to 8, laboratory | 70 and 60 wt% | 8.1 to 14.8 % |

SRC-2 gives space-time yields, not conversions; the conversions are calculated here. Example 9's
feed is known only as a volume, taken at 298 K (ASSUMED). Taken at 393 K its first figure would
be 27.0 %, so this evidence does not exclude the design value.

Result: the conversion is probably optimistic. It lies above both equilibrium estimates, inside
the error band of the first, and above the 22 to 23 % that Example 9 suggests at this feed.
SRC-6 studied 60 to 90 degC, so its constant is an extrapolation here.

Effect: with 22 % per pass and the same recycle composition (C-901 then takes 76.24 % instead of
71.2 % of the water overhead) the same model gives 8.66 GJ of steam per t of isobutene instead of
7.32 (+18 %), 2.22 instead of 1.85 kWh/kg to cooling water and C-901's reboiler at 16.5 instead
of 12.9 MW; at 20 %, 9.41 GJ/t. The tert-butanol per kg of product hardly changes, because the
unconverted part is recycled. These are runs on a copy of this folder, not a stored case.

Decision: the design value stays at 26.8 % for now, and the steam and cooling figures are to be
read as a lower estimate in this respect. Which conversion to design for is left to the review:
the evidence points to about 22 %, but no source read gives a measured conversion at this feed.

## ASSUMED items

Every assumed value is marked in the YAML; in summary:
- capacity and operating hours (D-002); delivery pressure (D-002);
- the reactor's conversion and C8 rate for a plant bed (D-004); the bed's isothermal operation;
  resin volume and life (I-04);
- the splits of C-401, V-131, C-1601, C-601 and C-901 (D-005 to D-007), C-1601's 22 % of the
  isobutene overhead (D-006), C-901's pressures near atmospheric against the example's 6 bar
  (D-007), the 50 ppm(wt) tert-butanol in C-901's bottoms (D-007);
- C-401's overhead vapour (a prophetic example's), C-601's reflux 10, C-901's factor 1.3, the
  preheat to 393 K (D-008);
- every stream pressure and phase, the temperatures of S3, S4 and S17; steam and cooling-water
  levels; pump efficiency 0.65 (D-008);
- wastewater cooled to 313 K (D-007); the resin cut-off and the excluded emissions (D-010).

Count of stream values in `process/flowsheet.yaml`: 34 calculated by core (17 flows, 16
compositions, Q2), 4 given (the feed S1 from tert-butanol-1), 61 marked assumed, of which 26 are
outputs of scripts/balance.py (13 duties, 13 temperatures) that rest on the assumed column
parameters, and 35 engineering assumptions (16 pressures, 16 phases, 3 temperatures).

## Method and dependency table

| what | how | tool |
|---|---|---|
| flows and compositions, the feed for 100 kt/a, the recycles | `cheme process propagate --fill` (design specification and two tears solved together by Newton's method with Broyden's update; the flowsheet's `convergence.method` is not used when a specification is active) | cheme-as-code 1.17.0 |
| R101's duty | core's conversion-step duty on the liquid basis | cheme-as-code 1.17.0 |
| column, heater, cooler duties, temperatures, pump powers | scripts/balance.py on modified UNIFAC (Dortmund) | thermo 0.6.1 |
| BFD and PFD | `cheme process build` | cheme-as-code 1.17.0 |
| LCI | `cheme assess lca --write` | cheme-as-code 1.17.0 |

## Core limits hit (each a candidate core issue)

- L-1: no continuous column model: every column is a component split with ASSUMED shares, and the
  duties come from a script (I-01).
- L-2: no property package for tert-butanol, water, isobutene and C8 olefins in core.
- L-3: a heater step must be `ExchangingThermalEnergy` to pass compositions through; `Heating`
  stops the propagation (found while building, 2026-12-17).

## Open items

- I-01: no column model: stages, the real minimum reflux of C-401 and the splits are not
  calculated; C-401's runback, taken from a prophetic example, probably overstates its duty;
  C-1601's stages for 97.5 % water removal at 22 % overhead are not counted.
- I-02: UNIFAC (Dortmund) limits for tert-butanol/water (azeotrope shifted by about 2 mol%,
  odd water-rich region); C-901's minimum boil-up depends on them. A fitted NRTL from open VLE
  data would be the next step.
- I-03: no heat integration (feed preheat, C-901 vapour recompression or a pressure-shifted
  C-901, C-401's reboiler); the steam is more than twice node M6's net figure.
- I-04: resin volume (about 2.2 m3 at a prophetic example's space-time yield) and life are not designed;
  the replacement is cut off in the LCI.
- I-05: electricity counts the pumps only: a lower bound (node M6: about 33 kWh/t).
- I-06: the product's trace impurities (tert-butanol, C8, others) and a PO/TBA feed's impurities
  are not modelled.
- I-07: the conversion comes from one example that the patent labels prophetic (D-004) and is
  probably optimistic (D-013): decide whether to redesign for about 22 % per pass, which raises
  the steam by about 18 %. The C8 rate has only SRC-2's selectivities beside it (99.9 to 100 mol%
  at 120 degC, against about 99.95 % here).
- I-08 (closed 2027-01-01): #1909 also names MTBE from tert-butanol, as in Rotterdam node M6. The
  entry `mtbe-tba-1` makes it from this plant's isobutene (concept, unreviewed). For the PO/TBA
  chain this plant would have to take its tert-butanol from `propylene-oxide-tba-1`, which holds
  0.7 wt% hydroperoxide; a peroxide removal step ahead of the resin is not modelled here (I-09).
- I-09: take the tert-butanol of `propylene-oxide-tba-1`, with peroxide removal, in place of
  `tert-butanol-1`'s.
- No P&IDs, control, HAZOP or layout yet.
