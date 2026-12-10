# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Mono-, di- and triethylamine (MEA, DEA, TEA here: the ethylamines, not the ethanolamines of
ethanolamines-1) by gas-phase amination of ethanol, issue ChemE-as-Code/process-library#1434, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties, reactor-hazard screen, equipment list and a preliminary gate-to-gate LCI. Out of
scope here: P&IDs, layout, HAZOP, cost, datasheets.

Clean-room build (2026-12-10): built only from open sources (patents read on Google Patents and
the patent office's PDF, PubChem, the open-source `chemicals` and `thermo` packages); no
encyclopedia, handbook or other licensed text was read or used. Library `main` at `162248c`,
core pinned at `067587f` (cheme-as-code 1.14.0, pyDEXPI 2.2.0) with the `props` extra
(chemicals 1.5.2, thermo 0.6.1). Templates: `ethanolamines-1` (specs, tears, selectivity step,
balance-output script), `methylamines-1` (three amines from ammonia with recycle, mass
allocation), `acetic-anhydride-1` (layout of an entry). Requires cheme-as-code 1.14 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4,314,084 A (Air Products; J. V. Martinez de Pinillos, R. L. Fowlkes; filed 1980-06-04, granted 1982-02-02): Synthesis of lower alkyl amines, https://patents.google.com/patent/US4314084A/en and the patent PDF | Example 1: a commercial cobalt catalyst (about 34 % Co) on alumina neutralised with an alkaline earth, 100 cm3 in a laboratory reactor at 420 F and 250 psig; Table I (the text before it describes its first column as "the percent conversion to monoethylamine based on the ethanol charged", its other columns as the molar yield in percent of MEA, DEA, TEA, acetonitrile, n-butylamine and the hydrocarbon content) over N/R/H (ammonia/ethanol/hydrogen) 2-16/1/0.25-2 and GHSV 1000-3000 h-1; two rows at 4/1/1 and GHSV 1000: the first 95.98 % conversion, MEA 52.43, DEA 40.47, TEA 6.86, acetonitrile 0.03, n-butylamine 0.21, hydrocarbons 2.67; the second (in the table's last group) 83.54 %, MEA 50.85, DEA 41.79, TEA 7.36, acetonitrile 0, n-butylamine 0, hydrocarbons 3.29; text after the table: the MEA share rises with the ammonia ratio, acetonitrile rises sharply near 16/1/1, better results near 8-10/1/1; more hydrogen gives more hydrocarbons; description: conventional 200-500 psig, N/R/H 2-20/1/0.25-4, GHSV 500-5000 (preferably 1000-3000); claim 1: 350-500 F; Table 2: nickel catalysts at 4/1/1 give less MEA and more hydrocarbons | read (Google Patents text; the PDF's scanned Table I checked line by line: its last two columns are misaligned, D-004) | R101 (D-004), catalyst window |
| SRC-2 | US 4,255,357 A (1981): Catalytic process for preparing ethyl amines, https://patents.google.com/patent/US4255357A/en | claim 1: reduced cobalt on a support, 140-195 C; description: 140-225 C, preferably 150-190 C, side reactions (dehydrogenation, tars) above 225 C, nickel damaged above 185 C; pressure above atmospheric, preferably 200-500 psig; alcohol/ammonia/hydrogen 1/1/1 to 1/3/5, hydrogen at least 10 mol% at all times; Examples 1-4 at 170 C, 235 psig, 1/1.1/1.4: 43-65 % conversion, carbon efficiency to ethylamines above 98 %, the rest largely methane; the hot product condensed and sent to a gas separator, the excess hydrogen and part of the unreacted ammonia recycled, the liquid to columns recovering ammonia (recycled), the amines and the unconverted alcohol (recycled), water from the last column discarded | read (Google Patents) | D-001, D-004 (methane), D-005, D-007, catalyst window and MTT |
| SRC-3 | EP 0 379 939 A1 (Air Products; L. S. Forester; 1990): Flexible process for the production of di- and trialkylamines, https://patents.google.com/patent/EP0379939A1/en | background: alkylation is equilibrium-controlled, the slate follows an equilibrium line set by temperature and the N/R ratio; conventional schemes separate the three amines and recycle them to reach the wanted slate; hydrogen keeps the catalyst active and suppresses olefins, 0.25-4 mol per mol alkanol; Table 1, runs 10-11 (ammonia and ethanol, R/N 1 and 1.25, H/R 1, 230 psig, hot spot about 380 F): MEA/DEA/TEA 0.48/1/0.40 mol, ethanol conversion 63-82 %, by-products 3.5 mol%; runs 1-29: diethylamine and ethanol to triethylamine over cobalt | read (Google Patents) | D-001, D-004 (the equilibrium check, the amine recycle not taken) |
| SRC-4 | US 4,152,219 A (1979): Separation of ethylamines, https://patents.google.com/patent/US4152219A/en | Example: crude feed 11 % MEA, 27.7 % DEA, 15.7 % TEA, 10 % ethanol, 36.2 % water; column 1 (40 theoretical plates, feed on plate 10, reflux 2.5) takes all the MEA and most DEA overhead (29.5 % MEA, 70.5 % DEA, 0.03 % water, 0.02 % TEA, ethanol below 0.01 %), bottoms 24.8 % TEA, 15.8 % ethanol, 2.2 % DEA, 57.2 % water; column 2 (27 plates, reflux 1.5, 3 bar) 99.9 % MEA overhead and 99.9 % DEA bottoms; preferred ranges 0.1-1.5 bar and 2-10 bar; TEA by adding water and decanting (preferred below 2.5 wt% DEA), the TEA layer distilled with the TEA-water and TEA-ethanol-water azeotropes overhead and pure TEA at the bottom | read (Google Patents) | D-006 |
| SRC-5 | US 4,407,703 A (1983): Amine separation process, https://patents.google.com/patent/US4407703A/en | ethanol and ammonia over nickel or copper; first column takes essentially all the ammonia overhead; second takes MEA and much DEA; MEA/DEA column; TEA by multistage water extraction (2-5 stages, 65-95 C) | read (Google Patents) | D-005, D-006 (alternative) |
| SRC-6 | US 5,840,987 A (Daicel, 1998): Process for the preparation of ethylamines, https://patents.google.com/patent/US5840987A/en | the TEA section after ammonia, MEA and DEA removal: column with water fed at the top (0.3-1.0 times the feed), decanter at 50-90 C (preferably 60-75 C), TEA column giving 99.9 wt% TEA with 0.04 wt% water (Example 1); ethanol recovered from the water and recycled; by-products between DEA and TEA (N-ethylisopropylamine, butylamines) purged at 10-20 % of the TEA column feed | read (Google Patents) | D-006, D-007, O-2 |
| SRC-7 | US 7,642,382 B2 (BASF, 2010): Processes for preparing ethylamines, https://patents.google.com/patent/US7642382B2/en | bioethanol amination over Cu/Co/Ni on zirconia at 66 bar and 175 C (Example), ammonia 1.4 mol/mol; gas-phase ranges (0.1-40 MPa, hydrogen 5-400 l per mol alcohol, 0.01-2 kg/(l h)); excess ammonia and hydrogen recycled; sulfur in bioethanol (0.6-49 ppm) | read (Google Patents, summary) | context, catalyst poisons |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT): ideal-gas formation enthalpies (ATcT for ethanol, ammonia, water, methane; CRC for the ethylamines), entropies (CRC; YAWS for DEA and TEA), Poling heat-capacity polynomials, vapour pressures, heats of vaporization, liquid heat capacities | `cheme chemistry thermo`; `thermo.Chemical` in `cheme run` | open-source packages queried 2026-12-10; single values with their source, not open data (library ADR 0037); the underlying works not read here | materials, reactions, scripts/balance.py, the column temperatures |
| SRC-9 | PubChem (PUG REST) | ethylamine CID 6341, CAS 75-04-7, CHEBI:15862, InChIKey QUSNBJAOOMFDIB-UHFFFAOYSA-N; diethylamine CID 8021, CAS 109-89-7, CHEBI:85259, InChIKey HPNMFZURTQLUMO-UHFFFAOYSA-N | read 2026-12-10 | registry |
| SRC-10 | Jeong, Y.-S.; Shin, C.-H. (2019) Korean Chem. Eng. Res. 57, 714-722, doi:10.9713/kcer.2019.57.5.714 (open access, CC BY-NC) | Ni catalysts on six supports for the reductive amination of ethanol with ammonia and hydrogen; selectivities to the ethylamines and acetonitrile similar on four supports | abstract read (the body is in Korean and was not read) | context only, no value used |

Not found open in this work: plant figures (steam, power, catalyst life, by-product yields),
the reactor's response to recycled amines, the ternary and binary azeotrope compositions, prices.

## D-001 Route and boundary (2026-12-10)
Decision: gas-phase amination of anhydrous ethanol with ammonia and hydrogen over a supported
cobalt catalyst (the hydrogenation-dehydrogenation route), one train, with recycle of hydrogen,
ammonia and ethanol. Boundary: from liquid ethanol, liquid ammonia, hydrogen gas and
demineralised water at the battery limit to the three amines to storage, the washed purge gas
to the flare and the reaction water to treatment. Inside: feed drum and pumps, vaporiser,
feed/effluent exchanger, reactor, effluent condenser, high-pressure separator, recycle-gas
compressor, purge scrubber, ammonia column, MEA/DEA column, MEA column, TEA recovery, ethanol
recovery. Outside: ethanol, ammonia and hydrogen production (ethanol-1, ammonia-1, hydrogen-1:
boundary feeds, never counted here), storage, steam and cooling-water systems, flare,
wastewater treatment, catalyst manufacture and regeneration.
Reason: the route SRC-1, SRC-2, SRC-3 and SRC-7 describe, with an open, quantitative per-pass
yield (SRC-1, Table I) and open separation trains (SRC-4 to SRC-6).
Rejected: the liquid-phase variant (SRC-7 covers both; no open yield for it); reductive
amination of acetaldehyde (a feed variant named in the issue, no open yields read); the
non-equilibrium two-reactor schemes of SRC-3 (more reactors, data only for the DEA-to-TEA step).

## D-002 Capacity and products (2026-12-10)
Decision: 4850 kg/h of fresh ethanol, which gives 4005 kg/h of ethylamines (1573 MEA, 1971 DEA,
462 TEA), 32 kt/a in 8000 h. The functional unit is 1 kg of diethylamine, the largest product.
Reason: a normalisation basis for the inventory (ASSUMED), of the order of a single train; the
slate follows from the reactor (D-004), not from a market study.
Assumptions: ASSUMED; products at 99.9 wt% (D-006).

## D-003 Feeds (2026-12-10)
Decision: anhydrous ethanol (ethanol-1's product; bioethanol-1 is the bio-based alternative),
anhydrous liquid ammonia (ammonia-1), hydrogen at 99.9 mol% taken as pure (hydrogen-1, let
down from 2850 kPa(a)), demineralised water for the scrubber. Ethanol and ammonia arrive at
1800 kPa(a) and 298 K into the feed drum.
Reason: library producers exist for all three; SRC-7 shows that bioethanol works with a
sulfur-tolerant catalyst; the sulfur and water traces are not modelled (ASSUMED).

## D-004 Reactor: conditions, yields and the split (2026-12-10)
Decision: R-101 is the first row N/R/H 4/1/1, GHSV 1000 h-1 of SRC-1's Table I: ammonia, ethanol and
hydrogen 4/1/1 mol at the reactor inlet (two design specifications on the fresh ammonia and the
fresh hydrogen), 420 F (488.7 K) at the outlet and 250 psig (1825 kPa(a)), cobalt on neutral
alumina; inlet 473 K (ASSUMED, 15 K below the outlet). A conversion step given by its
selectivities: 95.98 % of the ethanol converted per pass, per kmol of ethanol converted MEA
0.33147, DEA 0.25586, TEA 0.04337 and methane 0.0534 (2.67 % of the ethanol to hydrocarbons,
lumped as methane by R4). The per-pass split is 39.3/49.2/11.5 wt% MEA/DEA/TEA.
Which of the two 4/1/1 rows: Table I has two rows at 4/1/1 and GHSV 1000 h-1, 95.98 % conversion
with MEA/DEA/TEA 52.43/40.47/6.86 and 2.67 hydrocarbons, and 83.54 % with 50.85/41.79/7.36 and
3.29 (the second in a closing group of repeats at 2, 4 and 8/1/1). The first is taken. Their
amine slates agree within 1.6 points; the conversion mainly sets the ethanol recycle through
C-105 (at 83.5 % it would rise from 4.4 to about 21 kmol/h), and the hydrocarbons would take
0.6 % more of the ethanol. Averaging the two (about 90 % conversion) was not done: the
patent does not say whether the repeat is a replicate or a later, partly deactivated run (O-1).
Interpretation of the table (ASSUMED): the patent's text describes the "% Conv." column as "the
percent conversion to monoethylamine based on the ethanol charged". It is read as the ethanol
conversion to all products: read literally, 95.98 % of the ethanol charged would become MEA,
while the same row gives MEA as only 52 % of the nitrogen products, with DEA and TEA taking two
and three ethanol each; the column falls with the space velocity (88 to 70 % at 2/1/1 from GHSV
1000 to 3000) as a conversion does; and the text after the table speaks of "the percent
conversion" rising with the ammonia ratio alongside, not as, the MEA share. The nitrogen
products are mol % of the nitrogen products (they sum to 100.00 in this row once n-butylamine is
0.21); the hydrocarbon column is % of the ethanol converted. The scanned table's last two
columns are misaligned: 0.21 is the value that closes the row, 2.67 the value printed beside it
(a reading, not certain). Acetonitrile and n-butylamine (0.24 mol %) are dropped and the amines
renormalised; the methane stands for the hydrocarbons (SRC-2: the carbon balance closes largely
with methane).
How the recycle sets the split: in this route the split is set by the amount of ammonia (and
hydrogen) at the reactor inlet, which the ammonia recycle provides: SRC-1 states that the MEA
share rises with the ammonia ratio (its Table I gives 47 mol % MEA at 2/1/1 and 77 % at 8/1/1,
GHSV 1000, though not monotonically), at the cost of a larger ammonia recycle (here 3.3 t/h of
liquid ammonia and 3.1 t/h of ammonia in the recycle gas against 1.1 t/h fresh). 4/1/1 is taken
for its high conversion and DEA-rich slate; SRC-1 names 8-10/1/1 as its better level (more MEA,
less hydrocarbon, but lower conversion in its runs): a second case (O-1).
Rejected:
- the ideal-gas equilibrium reactor of the three ethylations (as methylamines-1): with the
  formation data of SRC-8 it gives MEA/DEA/TEA 0.24/1/0.19 mol at N/R 1 and 466 K, against the
  0.48/1/0.40 that SRC-3 reports as the equilibrium-controlled slate at about these conditions
  (runs 10-11, though at only 63-82 % ethanol conversion); the CRC and YAWS data of DEA and TEA
  or the kinetics are off by a factor of two, so the equilibrium model is not sourced;
- recycling the unwanted amines to the reactor to shift the slate, which SRC-3 says
  conventional equilibrium-controlled plants do: no open source gives the reactor's response to
  a recycled amine at these conditions (a conversion step on ethanol would carry it through
  unchanged, which is wrong). The DEA and TEA traces that do return with the recycle ethanol
  (S4, 1.4 kmol/h of DEA) pass R-101 unchanged in the model (ASSUMED; O-1).
Assumptions: the selectivities and conversion of a 100 cm3 laboratory bed at constant
conditions hold for the plant's bed, with the recycle's methane (14 mol% of the inlet) as an
inert diluent that the laboratory runs did not have (ASSUMED). R-101 is a cooled multitubular
reactor (a 16 K rise over the bed, ASSUMED) whose shell-side heat-transfer fluid takes the
0.41 MW that core calculates (Q1, ideal-gas basis) to the feed vaporiser.

## D-005 Recycle-gas loop, purge and ammonia recovery (2026-12-10)
Decision: the effluent is cooled in E-102 (to 419 K, 10 K above its dew point) and condensed in
E-103 to 313 K at 1750 kPa(a); V-101's split is a Raoult flash of the condensables with
thermo's vapour pressures (scripts/balance.py), with 1 % of the hydrogen and 3 % of the methane
ASSUMED dissolved. The gas (hydrogen, methane, half the ammonia, some MEA) is recompressed by
K-101 to 2200 kPa(a) and recycled; 5 % is purged (ASSUMED), which holds the methane at 14 mol%
of the reactor feed. The purge is washed in A-101 with 500 kg/h of demineralised water (99 % of
its ammonia and all the amines and ethanol to C-101, ASSUMED), the washed hydrogen and methane go
to the flare. C-101 at 1700 kPa(a) takes all the ammonia (with the dissolved hydrogen and
methane) overhead, condensed at 316 K with cooling water, reflux 0.5 (ASSUMED); its bottoms boil
at 449 K (MP steam).
Reason: SRC-2 (condenser, gas separator, hydrogen and part of the ammonia recycled, ammonia
column first) and SRC-5 (first column takes the ammonia). Without the scrubber the purge lost 8 %
of the fresh ammonia (a first run of this design); the scrubber cuts the loss to 0.1 %.
Rejected: no purge (the methane would accumulate); a larger purge (more hydrogen and ammonia
lost).
Assumptions: Raoult's law overstates ammonia's volatility over water and amines (a negative
deviation), so V-101 probably sends less ammonia to the gas; no property package can check it
(L-2).

## D-006 Amine separation (2026-12-10)
Decision: C-102 at 200 kPa(a) takes all the MEA and 96.5 % of the DEA overhead with traces of TEA
and water (SRC-4, column 1: 40 plates, reflux 2.5, the example's 95 % DEA raised so that the
bottoms keep the 2.5 wt% DEA under which SRC-4 prefers the phase separation; the pressure raised
from SRC-4's 0.1-1.5 bar so that cooling water condenses the MEA-rich top at 320 K). C-103 at 300
kPa(a) gives MEA 99.9 wt% overhead and DEA 99.9 wt% at the bottom (SRC-4, column 2: 3 bar, 27
plates, reflux 1.5). C-104 is the TEA recovery of SRC-6 and SRC-4 lumped as one step: decanter at
60-75 C, TEA column with the TEA-water and TEA-ethanol-water azeotropes overhead back to the
decanter, dry TEA (99.9 wt%, SRC-6) at the bottom; 0.5 % of the TEA and all the DEA leave with the
water-rich layer to C-105 (ASSUMED); its boil-up 1.5 kmol per kmol of TEA (ASSUMED).
Rejected: the water-extraction column of SRC-5 for the TEA (needs extraction water and an
extract column; SRC-4's decanting is simpler at below 2.5 wt% DEA); separate steps for the
decanter and the TEA column (their internal azeotrope recycle has no sourced composition).
Assumptions: sharp component splits; the azeotropes are not modelled (L-2), so C-104's duty is an
estimate. The by-products that accumulate between DEA and TEA (SRC-6) are not modelled (O-2).

## D-007 Ethanol recovery and reaction water (2026-12-10)
Decision: C-105 at 110 kPa(a) takes 99.5 % of the ethanol overhead with 0.5 % of the water and
the DEA and TEA traces (ASSUMED), reflux 2.0 (ASSUMED), and returns it to the feed drum (S4,
63 wt% ethanol, 33 wt% DEA); the water leaves at the bottom (about 400 ppm(wt) ethanol), cooled
to 313 K, to biological treatment.
Reason: SRC-2 (unconverted alcohol recovered and recycled, water from the last column
discarded) and SRC-6 (ethanol recovered from the water and recycled).

## D-008 Heat and power: every energy flow (2026-12-10)
Decision: R-101's heat Q1 is calculated by `cheme process propagate` on the ideal-gas basis from
the formation data of process/materials.yaml (415 kW: 606 kW of reaction heat less 191 kW to heat
the gas over the bed); scripts/balance.py calculates it again on its own basis and agrees. Every
other duty and power, and the temperatures of S5, S8, S9, S12 and S28, come from
scripts/balance.py on one basis: the ideal gas at 298.15 K, gases by the Poling heat capacities,
liquids as the gas less thermo's heat of vaporization at 298.15 K plus a constant liquid heat
capacity; condensers as (1 + reflux) times the distillate's heat of vaporization at its bubble
point; reboilers close each column's balance. The script's plant energy balance closes within
5 kW. Utilities: MP steam 1500 kPa(a) for E-101 (feed dew point 413 K, superheated to 450 K so
that E-102's hot side stays above the effluent's dew point) and the C-101 reboiler (449 K); LP
steam 450 kPa(a) for C-102 to C-105 (bottoms 366 to 393 K); cooling water 25/35 C; electric drives.
Per kg of ethylamines: MP steam 1.31 kWh, LP steam 0.54 kWh, cooling water 2.05 kWh, power
0.032 kWh. The ammonia recycle costs most of it: E-101 vaporises 4.4 t/h of ammonia with the
ethanol and C-101 re-distils 3.3 t/h.
Assumptions: no mixing or solution heat (ammonia in water and amines; the amines in water),
which the scrubber and C-101 have in reality; heat integration only by E-102 and the reactor-to-
vaporiser loop (the effluent condensing between 409 and 313 K could also preheat column feeds,
O-4). Duties +/-30 % at best.

## D-009 Hazards (2026-12-10)
Decision: screened with `cheme process reactor-hazards`: R-101 at 473 K with a hazard MTT of
498 K. That MTT is the onset of side reactions (dehydrogenation, tars) that SRC-2 reports above
225 C on the cobalt catalyst, taken as the bed's process limit; it is not a hardware limit (the
reactor's mechanical design temperature is not set yet). The amination alone (R1, complete
conversion of the feed's ethanol) has an adiabatic rise of 27 K and an MTSR of 500 K, already
2 K above that onset. The hydrocarbon side reaction R4, written as ethanol and hydrogen to
methane and water, gives 230 K (MTSR 703 K): a worst case, since the methanation is the most
exothermic way the ethanol can go; if the hydrocarbons formed by decarbonylation (ethanol to
methane, CO and hydrogen) or dehydrogenation instead, less heat would be released. A loss of the
shell-side cooling can thus take the bed beyond the side-reaction onset, and in the worst case
run it away by hydrogenolysis and methanation; the hydrogen ratio (1 mol/mol) and the 14 mol%
methane are the only moderators. Next stage: temperature trips on the
bed that cut the hydrogen and the feed and depressure the loop to the flare, the coolant's own
safeguards, and a calorimetric or kinetic check of R4 (no TD24: no decomposition is involved).
Other hazards (to be assessed with a HAZOP): ammonia (toxic) inventory in V-102, C-101 and the
loop; hydrogen at 2.2 MPa; ethanol and the ethylamines (flammable; MEA boils at 17 C and is
stored under pressure); amine-water corrosion and hot ammonia (nitriding above about 300 C is
not reached here).

## D-010 Preliminary gate-to-gate LCI and the allocation (2026-12-10)
Decision: per kg of diethylamine at the gate, the three amines co-products by mass (39.3, 49.2,
11.5 %); every exchange `missing:` in lca/lca.yaml; in the Atlas LCI lca/mappings.yaml links
ethanol to ethanol-1, ammonia to ammonia-1, hydrogen to hydrogen-1, the steam as heat, the
scrubber water to deionised water and the reaction water to treatment by mass; electricity and
cooling water by the shared mapping; the flaring of the purge gas (25.8 g per kg, whose methane
gives about 62 g of CO2 per kg of ethylamines when burnt) stays a gap. `cheme assess lca
--balance`: mass, C, H, N and O closed per hour.
Reason: one reactor and one train make all three; the split is set by one variable for all
three, so no subdivision; similar amines sold by mass.
Deviation: no open, dated prices for the WBCSD price-ratio test (O-5).
Cut off: fugitive losses, tank breathing, catalyst reduction, regeneration and replacement.

## ASSUMED values (summary)

1. Capacity 4850 kg/h of ethanol and 8000 h/a (D-002).
2. Pure feeds; ethanol and ammonia at 1800 kPa(a), 298 K; hydrogen at 2200 kPa(a), 313 K (D-003).
3. The reading of SRC-1's Table I (conversion, yield bases, the misaligned columns) (D-004).
4. Hydrocarbons lumped as methane; acetonitrile and n-butylamine dropped (D-004).
5. R-101 inlet 473 K; cooled multitubular bed; laboratory yields valid at plant scale with methane present (D-004).
6. Recycled DEA and TEA traces inert in R-101 (D-004).
7. V-101 by a Raoult flash; dissolved hydrogen 1 %, methane 3 % (D-005).
8. Purge 5 % of the recycle gas (D-005).
9. Scrubber water 500 kg/h and 99 % ammonia capture (D-005).
10. C-101 sharp ammonia split, 1700 kPa(a), reflux 0.5 (D-005).
11. C-102 DEA recovery 96.5 % and 200 kPa(a) (D-006).
12. C-103 recoveries for the source's purities (D-006).
13. C-104 lumped; 0.5 % TEA loss to the water layer; boil-up 1.5 kmol/kmol; azeotrope at 349 K (D-006).
14. C-105 splits, 110 kPa(a), reflux 2.0 (D-007).
15. All stream pressures, the drum at 1650 kPa(a), the temperatures not given as bubble or dew points (D-004 to D-007).
16. Pump and compressor efficiencies, the feed density, 30 kW of other pumps (D-008).
17. Constant liquid heat capacities; no mixing heat (D-008).
18. Steam levels and cooling-water temperatures (D-008).
19. Hazard MTT 498 K, the side-reaction onset of SRC-2 (D-009).
20. Mass allocation; 20 a service life (D-010).

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S2, S7 and every flow and composition | propagate: specs, R101's selectivities, separators, tears | reactions, splits, the targets |
| Q1 | propagate: R101's conversion duty on the ideal-gas basis | the reactor's streams or temperatures, the formation data |
| Q2 to Q14, P1 to P3, the temperatures of S5, S8, S9, S12, S28 | scripts/balance.py | any stream (rerun the script after propagate, then propagate again) |
| the typed bubble and dew points | checked by scripts/balance.py (prints a flag above 3 K) | the compositions or pressures |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.14.0)

- `specs:` with two design specifications on feed flows, both molar ratios at the reactor inlet
- `recovery:` component separators on seven steps, one of them (C-101) with two inlets
- `tears:` on three streams, converged with the specifications
- `selectivity:` on a conversion step with three series reactions and a parallel side reaction
- a gas conversion step's duty through `energy_port`, sent to another step (the vaporiser)
- `hazard:` and `cheme process reactor-hazards` with the step's selectivities
- `cheme chemistry thermo` for the ideal-gas data

## Core limits hit (each a candidate core issue)

- **L-1** No column model for continuous distillation: the columns are component splits, their
  duties estimated in the script from ASSUMED reflux ratios (as ethanolamines-1 L-1).
- **L-2** No property package covers ammonia, hydrogen, the ethylamines, ethanol and water
  (`cheme process methods`: the supported NRTL is benchmarked for ethanol-water only); V-101's
  flash, the bubble points and the azeotropes of C-104 rest on Raoult's law or assumptions.
- **L-3** `cheme maturity` counts a boundary feed solved by a design specification (S2, S7) as
  not given with a source, so `sourced.boundary` fails and no level is reached, though every
  requirement of the balanced level passes; the specs' targets are given and sourced. (Not
  reported to core from this run; ethanolamines-1 has the same pattern.)
- **L-4** A pass-through step has one inlet and one outlet, so a two-sided exchanger (E-102) is
  drawn as two steps linked by an energy stream; mixer, exchanger and compressor outlet
  temperatures are not derived by propagate (the script gives them).
- **L-5** No rate law: R-101 is not sized from kinetics (the catalyst volume is an estimate from
  the source's GHSV) and the hazard screen uses complete conversion of each reaction.

## Open inputs

- O-1 Which of SRC-1's two 4/1/1 rows holds (95.98 or 83.54 % conversion); a second reactor case at N/R/H 8-10/1/1 (SRC-1's better level), and an open source for the
  reactor's response to recycled DEA or TEA, to model the amine recycle that equilibrium plants
  use (SRC-3).
- O-2 By-products: acetonitrile, n-butylamine and the amines boiling between DEA and TEA (SRC-6)
  and their purge; the real hydrocarbon mix.
- O-3 Catalyst: life, reduction and regeneration; the bed's size and the GHSV basis.
- O-4 Heat integration of the effluent condenser with the column feeds and reboilers.
- O-5 Open prices of MEA, DEA and TEA for the allocation test (D-010).
- O-6 A property package for the ammonia-amine-water system and the azeotrope data (L-2).
- O-7 A reaction-hazard study of R-101's runaway by hydrogenolysis (D-009).
