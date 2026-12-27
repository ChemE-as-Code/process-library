# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Aqueous ammonia (ammonium hydroxide) by absorbing liquid ammonia in demineralised water, issue
ChemE-as-Code/process-library#158, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list, the hazards and a
preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` at ef715ff0 with the core pin v1.13.0, and the
Tier 0 entry of this folder (`process.yaml`, `README.md`, the hand-written dataset
`lca/datasets/ammonium-hydroxide-25wt-dilution.yaml`; PR #394). This change keeps that entry's
id, route, grade, registry slug, its link to ammonia-1 and its heat-of-solution source, and
replaces its dataset with one written from a flowsheet (D-010 lists what changed). Templates:
`tert-butanol-1` (an in-place Tier 0 to Tier 2 upgrade, the balance-output script),
`vinyl-acetate-1` (structure and register). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 752 452 A, B. A. Harbolt and P. L. Murata (Union Oil Company of California), granted 1988-06-21: Aqueous ammonia process and mixing apparatus therefor, https://patents.google.com/patent/US4752452A/en | Background of the Art: aqueous ammonia of 20 to 30 wt% made by diluting anhydrous ammonia with water; the heat of dilution is large and must be removed. Description and example: metered liquid ammonia and softened water mixed in a nozzle under pressure, the solution cooled (an evaporative cooler, then an exchanger in which the cold liquid ammonia takes the last heat), a relief valve, a vapour return line and a hose bleed named; about 91 US gal/min of liquid ammonia at 40 to 70 degF with 174 US gal/min of water | read by the Tier 0 entry (2026-11-05), not re-read; patent, facts only | D-001, D-002, D-004 |
| SRC-2 | Wagman, D. D. et al. (1982) The NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11, Suppl. 2, Table 18:N, p. 2-64 | enthalpies of formation at 298.15 K: NH3 ideal gas -46.11; NH3 in 1.0, 2.0, 5.0 and 10 H2O -75.358, -77.655, -79.266, -79.806; NH3 undissociated in water at infinite dilution (ao) -80.29 kJ/mol | read by the Tier 0 entry (2026-11-05) and checked in this PR's review on the NIST scan (https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf, p. 2-64): every value matches; the 10 H2O row (not used in the fit) is a check of it (D-006) | D-006, scripts/balance.py |
| SRC-3 | Tillner-Roth, R., Friend, D. G. (1998) A Helmholtz free energy formulation of the thermodynamic properties of the mixture {water + ammonia}, J. Phys. Chem. Ref. Data 27, 63-96; adopted as IAPWS G4-01 (2001), https://www.iapws.org/relguide/nh3h2o.pdf | the reference equation of state of ammonia-water, evaluated with teqp 0.23.2 (I. H. Bell et al., NIST licence: public domain in the US, a permissive grant elsewhere; model kind `AmmoniaWaterTillnerRoth`) by scripts/vle_basis.py: bubble pressures, vapour compositions and liquid densities of the solution, and its residual enthalpy | the equation's coefficients are in the package, not copied; single values computed, with the package named (library ADR 0037); the paper itself not read here | D-005, D-006 |
| SRC-4 | Gao, K., Wu, J., Bell, I. H., Lemmon, E. W. (2020) the ammonia equation of state, and IAPWS-95 for water, as evaluated with CoolProp 8.0.0 (MIT); CoolProp's INCOMP::MAM aqueous ammonia (Melinder 2010) | liquid ammonia at 240.15 K and 110 kPa(a) less the ideal gas at 298.15 K: -25.590 kJ/mol; its heat capacity and density; water's vapour pressure; the 25 wt% solution's heat capacity 4.22 kJ/(kg K) and density at 293 to 303 K | open-source package queried 2026-12-02; single values (ADR 0037) | D-004, D-006, scripts/balance.py |
| SRC-5 | ILO and WHO, International Chemical Safety Card ICSC 0215 Ammonia solution (10-35 %), May 2018, https://inchem.org/documents/icsc/icsc/eics0215.htm | 25 %: boiling point 38 degC, melting point -58 degC, relative density 0.9, vapour pressure 48 kPa at 20 degC; notes: melting points -3 degC (4 %) to -69 degC (28 %), boiling point 25 degC (32 %); TLV 25 ppm TWA, STEL 27 mg/m3; MAK 20 ppm; very toxic to aquatic life | read (2026-12-02); facts only | D-005, D-009 |
| SRC-6 | ILO and WHO, ICSC 0414 Ammonia (anhydrous), October 2013, https://inchem.org/documents/icsc/icsc/eics0414.htm | explosive limits 15 to 33.6 vol% in air; auto-ignition 630 degC; attacks copper, aluminium, zinc and their alloys; TLV 25 ppm, STEL 35 ppm | read (2026-12-02); facts only | D-009 |
| SRC-7 | Merck KGaA, safety data sheet of ammonia solution 25 % (product 105432) | vapour pressure 483 hPa at 20 degC; boiling point 37.7 degC at 1013 hPa; density 0.903 g/cm3 at 20 degC | read through a search summary (2026-12-02), not the sheet itself; a supplier's data, facts only | D-005 (check only) |
| SRC-8 | Sander, R. (2023) Compilation of Henry's law constants (version 5.0.0) for water as solvent, Atmos. Chem. Phys. 23, 10901-12440, doi 10.5194/acp-23-10901-2023, entry for ammonia (https://www.henrys-law.org) | Hcp 0.59 mol/(m3 Pa) at 298.15 K with d ln Hcp / d(1/T) = 4200 K, the first (literature-review) entry, Burkholder et al. (2019) | read (2026-12-02); facts only | D-005, D-007 |
| SRC-9 | ATSDR (2004) Toxicological Profile for Ammonia, chapter 4 | the most common commercial aqueous ammonia is 28 to 30 wt% (benchmark reference) | read by the Tier 0 entry, not re-read | benchmarks |
| SRC-10 | processes/ammonia-1, power-generation-1, waste-incineration-1 (this library) | ammonia-1's product stream S60 (240.15 K, 110 kPa(a), its composition from cheme process simulate); the consumers' aqueous ammonia | library, internal | D-003, D-010 |
| SRC-11 | The `chemicals` 1.5.2 package (core's environment) | normal boiling points of process/materials.yaml | single values (ADR 0037) | materials |

## D-001 Route and boundary (2026-12-02)

Decided (kept from the Tier 0 entry): aqueous ammonia by dissolving anhydrous liquid ammonia in
water, the route SRC-1 describes for making the solution on purpose. The boundary is the plant
gate: refrigerated liquid ammonia from ammonia-1's storage, demineralised water and utilities
from the site; the product leaves at the road tanker bay.

Rejected:
- **Absorbing ammonia gas** (the liquid vaporised first, with steam or ambient air). It wastes
  the refrigeration the liquid carries: from the ideal gas at 298.15 K the heat to reject is
  about 126 kWh/t instead of 22 (D-006), and the vaporiser adds equipment. A gas absorber is the
  right design only where the ammonia arrives as gas.
- **Absorbing an ammonia plant's purge or flash gas** (an ammonia-plant co-product) and
  **ammonia liquor from coke ovens or from wastewater stripping**: recovered ammonia needs an
  allocation in its own process (the Tier 0 entry made the same choice); they are other
  producers of the same substance, not this one.
- **Batch dilution in a tank at a dealer's site**: the same chemistry with worse heat removal;
  the per-tonne inventory would be the same, so the continuous plant stands for it.
- **On-site generation from urea** (urea hydrolysis for SCR): a different product and feed.

## D-002 Grade, capacity, product temperature (2026-12-02)

**Grade: 25.0 wt% NH3** (kept from the Tier 0 entry; a design specification, `strength`). Why
this grade and not 28 to 30 wt%:
- It is the technical grade the library's consumers take: waste-incineration-1's SNCR uses 25 %
  ammonia water (its source, the WI BREF), power-generation-1's SCR uses 19 wt%, which is the
  25 wt% grade diluted (D-010). The 24.5 wt% SCR grade is within 1 K of it in every number below.
- It can be stored in a low-pressure tank. At atmospheric pressure the 25 wt% solution boils at
  37.2 degC; the 28 and 30 wt% solutions boil at 31.4 and 27.7 degC (D-005), so in a warm climate
  they need a pressure vessel or cooled storage. At a tank design pressure of 150 kPa(a) the
  25 wt% solution boils at 47.8 degC, the 30 wt% at 37.8 degC.
- It is the midpoint of SRC-1's 20 to 30 wt%.
The modelled product is NH3 and water only: no commercial specification was read, so its limits
on metals, carbonate and evaporation residue are not modelled.

**Capacity: 20 kt/a** of solution (2.5 t/h in 8000 h), ASSUMED: no open source read here sizes a
plant of this kind (SRC-1's example is a loading station of about 50 t/h, run on demand); the
per-tonne results do not depend on it.

**Product temperature: 303.15 K** into storage (5 K above the cooling water's supply, D-004).
At 303.15 K the product's bubble pressure is 75.9 kPa(a), 25 kPa below the atmosphere. The
Tier 0 entry took 298.15 K, which cooling water cannot reach; D-006 gives the effect.

## D-003 Feeds (2026-12-02)

- **Ammonia**: ammonia-1's product as it is (its stream S60, SRC-10): refrigerated liquid at
  240.15 K and 110 kPa(a), 99.9978 mol% NH3 with 19.6 ppm(mol) methane, 0.83 ppm argon, 0.87 ppm
  hydrogen and 0.21 ppm nitrogen (the last two counted with the argon). The dissolved inerts come
  out in this plant: they leave with the tank's vapour through the scrubber (D-007). The feed is
  only 7 kPa above its saturation pressure (102.9 kPa(a) at 240.15 K, SRC-4), which sets the
  feed pump (D-009). The flow is solved by the spec `rate` (20 kt/a).
- **Water**: the site's demineralised water at 298.15 K and 300 kPa(a), ASSUMED (SRC-1 only
  softens its water; demineralised water keeps hardness and carbonate out of the product). All
  of it passes the vent scrubber first (D-007). The flow is solved by the spec `strength`.
- **Air**: the air the storage tank draws in when it is emptied (D-007).

**Update 2026-12-27**: S1 follows ammonia-1's S60 after its rerun with the fitted gas-NH3 interaction
parameters (ammonia-1 D-060 to D-062): 22 ppm(mol) of dissolved gas instead of 188 ppm. The air drawn in
(D-007), the vent and the LCI were recalculated with it; the duties and the product did not change.

## D-004 Absorber, cooler and circulation (2026-12-02)

The liquid ammonia is pumped (P-101) to 450 kPa(a) and injected through a nozzle into a
circulating stream of cooled product; the scrubber liquor (the make-up water, D-007) joins it
there. In-line absorber A-101 (M101): the ammonia flashes and dissolves in a static mixer at
400 kPa(a). Cooler E-101 (plate exchanger on cooling water) takes the solution to 303.15 K; X101
returns half of it to A-101 through P-102 (circulation 1 kg per kg of product, ASSUMED), the rest
is the product, let down into T-101.

Why this shape:
- SRC-1 mixes liquid ammonia and water in a nozzle under pressure and then cools; the
  circulation is added here so that the ammonia meets a solution of product strength, not water
  (the 25 wt% solution melts at -58 degC, SRC-5, while weak solutions freeze near 0 degC, so the
  240 K jet cannot freeze the liquid it meets), and so that the temperature rise is halved.
- **No gas phase**: A-101's outlet (312.6 K, D-006) has a bubble pressure of about 110 kPa(a)
  (D-005), so at 400 kPa(a) the solution is subcooled by a factor of 3.6 in pressure and all the
  ammonia dissolves; the absorber has no vent in normal operation. Local zones of higher
  strength at the nozzle have a higher bubble pressure; the margin covers them (ASSUMED, to be
  checked with the nozzle's design).
- **E-101's approaches**: hot side 312.6 -> 303.15 K, cooling water 298.15 -> 308.15 K
  (ASSUMED); 4.4 K at the hot end, 5.0 K at the cold end, LMTD 4.7 K, about 5 m2 at 2.5 kW/(m2 K)
  (ASSUMED). Without the circulation the outlet would be about 9 K hotter and the bubble pressure
  higher; with a larger circulation the cooler's hot end would fall below the cooling water's
  return (a temperature cross), which limits the circulation at this cooling-water rise.
- The product leaves at 303 K. SRC-1's exchanger with the cold feed could take it to 298 K;
  not done here (one more exchanger with a refrigerated stream); D-006 gives the duty it moves.

## D-005 Phase equilibrium and the vapour-pressure basis (2026-12-02)

The phase equilibrium of the solution is Tillner-Roth and Friend's equation of state (SRC-3)
in teqp 0.23.2, run by `scripts/vle_basis.py` outside core's environment (teqp is a compiled
package core does not ship; L-2). Its values for 25.0 wt% NH3:

| T, K | bubble pressure, kPa(a) | vapour NH3, mol% | NH3 partial, kPa | liquid density, kg/m3 |
|---|---|---|---|---|
| 293.15 | 49.58 | 97.04 | 48.11 | 910.1 |
| 298.15 | 61.60 | 96.74 | 59.59 | 907.1 |
| 303.15 | 75.90 | 96.42 | 73.18 | 903.9 |
| 308.15 | 92.80 | 96.08 | 89.16 | 900.7 |
| 313.15 | 112.62 | 95.72 | 107.80 | 897.2 |
| 318.15 | 135.71 | 95.34 | 129.39 | 893.7 |
| 323.15 | 162.45 | 94.94 | 154.23 | 890.1 |

Bubble temperatures (degC) at 101.325, 150 and 200 kPa(a): 19 wt% 49.6, 60.4, 69.0; 24.5 wt%
38.2, 48.8, 57.1; 25 wt% 37.2, 47.8, 56.0; 28 wt% 31.4, 41.7, 49.9; 30 wt% 27.7, 37.8, 45.9;
32 wt% 24.0, 34.0, 42.0.

Checks against published facts (not fitted):
- 25 wt% at 20 degC: 49.6 kPa against 48 kPa (ICSC 0215, SRC-5) and 48.3 kPa (SRC-7): +3 %;
- 25 wt% boils at 37.2 degC against 38 degC (SRC-5) and 37.7 degC (SRC-7);
- 32 wt% boils at 24.0 degC against 25 degC (SRC-5);
- density at 20 degC 910 kg/m3 against 903 (SRC-7) and 907 (CoolProp INCOMP::MAM, SRC-4);
- dilute end: at 5 wt% and 25 degC the ammonia's partial pressure is 5.08 kPa against 5.24 kPa
  from Henry's law (SRC-8) with an activity coefficient of 1.
A Peng-Robinson equation with thermo's ChemSep binary parameter (kij -0.255) was tried first and
rejected: it gives 75.6 kPa at 20 degC, 57 % above the data.

Used in the design: the tank's vapour at 303.15 K (D-007), the margin of A-101 (D-004), the
grade (D-002) and the storage limits (D-009). Speciation (NH4+ and OH-) is left out: below 1 %
of the dissolved ammonia at this strength, and the equation of state is fitted to the real
mixture.

## D-006 Heat of solution and the energy balance (2026-12-02)

**Heat of solution.** The NBS tables (SRC-2) give the enthalpy of formation of NH3 dissolved in
n mol of water. The product holds 2.836 mol of water per mol of NH3, between the rows at 2 and 5.
The Tier 0 entry interpolated linearly, a lower bound since the rows are convex. Here the three
rows at n = 1, 2 and 5 are fitted exactly by dHf(n) = c + a / (n + b) (c = -80.458, a = 6.2248,
b = 0.22045 kJ/mol), which gives -78.422 kJ/mol at the product's dilution: a heat of solution of
the ideal gas of **-32.31 kJ/mol NH3** at 298.15 K (linear: -31.99). The fit gives -79.85 kJ/mol
at 10 mol water against the tables' row of -79.806 (not used in the fit). Its limit at infinite
dilution, c = -80.46 kJ/mol, is within 0.17 kJ/mol of the tables' own ao value (-80.29), and
within 1 kJ/mol of the -34.9 kJ/mol that Henry's law's temperature dependence implies (SRC-8):
an independent check of the fit's shape. The equation of state (SRC-3) gives -33.64 kJ/mol at
25 wt%, 4 % more; it is used for the phase equilibrium only, since its heat of solution grows
towards infinite dilution past both the NBS and the Henry's-law values (-36.2 kJ/mol at
8.5 mol water).

**Energy balance** (`scripts/balance.py`; reference: NH3 ideal gas and liquid water at 298.15 K).
The refrigerated feed (-25.59 kJ/mol against the ideal gas, SRC-4) takes up 79 % of the heat of
solution as it warms and evaporates; the rest, 6.72 kJ/mol, warms the circulating solution.
A-101 is adiabatic: its outlet is 312.58 K. E-101 removes **55.27 kW, 22.1 kWh per t of
product**: the net heat of solution (27.4 kWh/t) and the three pumps' work in the loop
(0.28 kWh/t), less what the product carries out at 303 K instead of 298.15 K (5.7 kWh/t, heat it
loses in storage and transport). The plant's energy balance closes within 0.06 kW (the vent's
water vapour and the inerts' sensible heat left out). The solution's heat capacity is
INCOMP::MAM's 4.22 kJ/(kg K) (SRC-4).

| sensitivity (per t of product) | E-101, kWh/t |
|---|---|
| design | 22.1 |
| heat of solution from the equation of state (-33.64 kJ/mol) | 27.5 |
| NBS rows interpolated linearly (the Tier 0 entry's) | 20.8 |
| product cooled to 298.15 K (chilled water or SRC-1's feed exchanger) | 27.8 |
| feed as pressurised liquid at 293 K (SRC-1's example) | about 39 |
| feed as gas at 298 K (D-001, rejected) | about 126 |

| stream | duty, kW | what |
|---|---|---|
| Q1 | 55.27 | E-101, to cooling water |
| W1 | 0.173 | P-101, ammonia feed |
| W2 | 0.154 | P-102, circulation |
| W3 | 0.363 | P-103, scrubber liquor |
| W4 | 0.459 | P-104, loading |

## D-007 Storage breathing and the vent scrubber; the losses (2026-12-02)

**T-101** is a low-pressure tank about 1 kPa above the atmosphere (102.3 kPa(a), ASSUMED), its
vapour space open to the scrubber C-101. As it fills, it breathes out one volume of vapour per
volume of product; as it is emptied into road tankers, it draws in air. The vapour is in
equilibrium with the product at 303.15 K (D-005): 71.5 mol% NH3, 2.7 % water and 25.8 % air and
inerts. Per t of product (1.106 m3): 44.9 mol of vapour with 32.1 mol (0.55 kg) of NH3; the
non-condensable part (11.6 mol) is the feed's inerts (0.32 mol) and air (11.27 mol, 0.326 kg, the
spec `breathing`). The road tankers' displaced gas is returned to T-101 by a vapour line
(ASSUMED); an empty tanker returns air at most, so counting the whole volume as air drawn in is
the conservative case. Thermal breathing (day and night) is not counted. The tank's recovery
shares (0.218 % of the NH3 and 0.0029 % of the water to the vapour) are the script's.

**C-101** takes the whole make-up water (1.875 t/h) from the top against the tank's vapour.
On Henry's law (SRC-8; the liquor holds 0.07 wt% NH3, so the dilute law applies) the slope is
m = 0.926 at 298 K and the absorption factor on the carrier gas is about 3900. Two theoretical
stages (ASSUMED, a short packed bed): the bottom stage leaves 0.071 mol% NH3 in the gas, the top
stage 1.8e-7 mol per mol of carrier. **The vent carries about 0.04 mg of NH3 per t of product**
(6.6e-8 of the vapour's NH3); one stage would leave 0.14 g/t, about 540 mg/Nm3 of carrier gas, which is why two
are taken. The vent is saturated with water at 298.15 K. The absorbed NH3 returns to A-101 with
the make-up water, a loop torn at S14.

**The vent's methane**: the 20 ppm(mol) of methane in ammonia-1's product (D-003) leaves here,
4.6 g per t of aqueous ammonia (19 g per t of NH3), with 5.5 g of argon (most of it the air's). It is an emission to
air (lca/lca.yaml), 0.14 kg CO2-eq per t of product at the GWP100 of IPCC AR6.

**Losses not in the balance** (lca/lca.yaml `emission_exclusions`): the loading arm's and hose's
ammonia at disconnection (SRC-1 names a hose bleed and a vapour return, no amount), fugitive
leaks, and start-up, off-strength product and a warm tank (above 37.2 degC the product boils
into the scrubber, D-009). None is quantified in a source read here.

## D-008 Pumps and electricity (2026-12-02)

Four pumps at 50 % wire-to-fluid efficiency (ASSUMED, the Tier 0 entry's value): P-101
110 -> 450 kPa(a), P-102 350 -> 450, P-103 103.3 -> 450, P-104 102.3 -> 400 (ASSUMED pressures);
0.46 kWh per t of product. The loading pump is counted at the plant's mean rate. The cooling
water's own pumps and fans are in the shared cooling-water proxy. No open figure for the
process's electricity was found (benchmarks).

## D-009 Hazards (2026-12-02)

- **Toxic release.** Ammonia is the hazard: TLV 25 ppm (TWA), 35 ppm STEL (SRC-6). The product
  itself carries 73 kPa of ammonia partial pressure at 30 degC (D-005), so a spill of solution
  releases ammonia gas quickly; the solution is very toxic to aquatic life (SRC-5). The
  anhydrous inventory is the feed line from ammonia-1's storage only. Next stage: a bunded tank
  with a water curtain, ammonia detectors at the pumps, A-101 and the loading bay, the bay's
  emergency shut-off; whether a store of about 420 t of solution falls under the Seveso III
  Directive (aquatic toxicity) is to be checked.
- **Storage pressure.** The tank is safe while the product stays below its bubble temperature
  at the tank's pressure: 37.2 degC at the atmosphere's, 47.8 degC at a design of 150 kPa(a)
  (50 kPa(g), ASSUMED). A high-temperature alarm at 35 degC on T-101, a white or insulated shell
  and the product at 30 degC (D-002) hold it; the 28 to 30 wt% grades would not (D-002).
- **Loss of cooling.** Without E-101 the product would leave at about 49 degC (the 55 kW into
  2.5 t/h): bubble pressure 160 kPa(a), above the tank's design. Interlock (to be specified): a
  high temperature at E-101's outlet or a low cooling-water flow stops P-101.
- **Loss of water.** Without the make-up (or the scrubber liquor) the loop's strength rises and
  its bubble pressure with it (32 wt% boils at 24 degC). Ratio control of ammonia to water, a
  strength measurement (density) on the product and a trip of P-101 on low water flow; the same
  low flow leaves the tank's vent unscrubbed.
- **A-101's pressure.** 400 kPa(a) is 3.6 times the bubble pressure at its outlet (D-004); a
  blocked outlet with the feed pump running is the relief case (design 1000 kPa(g), ASSUMED).
- **Cold feed.** The feed line, P-101 and the nozzle see 240 K: low-temperature carbon steel or
  stainless steel. P-101 is a seal-less pump with a flooded suction (the feed is subcooled 7 kPa
  only). Air in anhydrous ammonia promotes stress corrosion cracking of carbon steel (a known
  issue of the feed's storage, ammonia-1's).
- **Materials.** Ammonia attacks copper, zinc, aluminium and their alloys (SRC-6): no brass,
  bronze or galvanised parts.
- **E-101 leak.** The process side runs above the cooling water's pressure: a leak takes ammonia
  into the cooling water (and its tower); monitor the return (pH or conductivity).
- **Flammability.** Ammonia burns between 15 and 33.6 vol% in air (SRC-6). The tank's vapour
  (71.5 % NH3) is above the upper limit, but inside C-101 the gas passes through the flammable
  range as the NH3 is absorbed; ammonia is hard to ignite (auto-ignition 630 degC), but the
  scrubber and the tank's vapour space belong in the area classification.

## D-010 Preliminary LCI, the Tier 0 to Tier 2 changes and the consumers (2026-12-02)

The LCI is written by `cheme assess lca --write` from the flowsheet (lca/lca.yaml): per kg of
25.0 wt% solution, 0.2500 kg of ammonia (linked to ammonia-1), 0.7500 kg of demineralised water
(deionised water), 0.46 Wh of electricity and 22.1 Wh to cooling water (the shared proxies),
22.1 mg of methane and 3.6e-11 kg of NH3 to air; the air and the vent's air, argon and water are
free. One product, no allocation. The Atlas build reports no gap for it once ammonia-1 is linked.

| per t of product | Tier 0 (hand-written dilution) | Tier 2 (this flowsheet) |
|---|---|---|
| ammonia | 250.19 kg (product modelled as (NH3)6(H2O)17, 25.02 wt%) | 250.08 kg (25.00 wt%, a spec; 0.08 kg are the feed's inerts and the vent's trace) |
| water | 749.81 kg | 750.01 kg (0.01 kg leaves with the vent) |
| cooling water | 26.0 kWh (linear NBS rows, product at 25 degC) | 22.1 kWh (fitted rows +1.3, product at 30 degC -5.7, pumps' heat +0.3) |
| electricity | 0.62 kWh (three pumps, 5 bar) | 0.46 kWh (four pumps at their own heads) |
| emissions | none counted (losses a TODO) | 4.6 g CH4 (the feed's), 0.04 mg NH3 (the scrubbed vent) |
| model | stoichiometry and an enthalpy formula | core's balance with three specs and two tears; the phase equilibrium (Tillner-Roth and Friend) for the tank and the scrubber |

Kept from the Tier 0 entry: the id, route, grade, registry slug `ammonium-hydroxide`, the link
of the ammonia to ammonia-1, SRC-1 and SRC-2 and their reading. Removed: the hand-written
dataset (`lca/datasets/ammonium-hydroxide-25wt-dilution.yaml`); benchmarks/ammonia.yaml now
binds the KPIs to the new dataset (`feed:NH3`, `product:CW`, `feed:POWER` per `product:AQ`).

**Consumers.**
- `power-generation-1` booked its SCR's 19 wt% aqueous ammonia as NH3 (linked to ammonia-1's
  anhydrous ammonia) and 81 % water; it now books the 25 wt% solution that holds the NH3
  (737,973 kg/a, linked to this dataset's `product:AQ`) and the water that dilutes it to 19 wt%
  (233,044 kg/a). Its lca.yaml, mappings, DESIGN D-011, process.yaml, README and test are
  updated and its LCI regenerated.
- `waste-incineration-1` (manifest-only, Tier 1) books the NH3 of its SNCR's 25 % ammonia water
  (0.5625 kg/t of waste, linked to ammonia-1) inside a closed element balance whose flue-gas water
  is a formula of that NH3. Linking this product kg for kg would need its exchange re-based on
  the solution (2.25 kg) and its water emission and balance recomputed, a change of that entry's
  own model: left as it is, a follow-up for that entry (process-library#595). The anhydrous proxy
  undercounts its reagent by the absorption's cooling and the water only.
  **Update 2026-12-03 (#595):** waste-incineration-1 is now a Tier 2 entry whose flowsheet carries
  the SNCR's ammonia water as a feed stream of the 25 wt% solution (2.25 kg per t of waste, its
  water evaporating into the flue gas, the element balance core's); its `feed:NH3W` links this
  dataset's `product:AQ` kg for kg (its DESIGN.md D-006, D-011). Both library consumers of
  aqueous ammonia now link this product.
- No other library entry maps aqueous ammonia (searched for the slug and its synonyms in every
  lca/mappings.yaml).

## D-011 What core solves (2026-12-02)

`cheme process propagate --fill` solves the whole material balance: three design
specifications (core ADR 0070) - `rate` (S1 for 20 kt/a of S13), `strength` (S3 for 25.0 wt% NH3
in S13), `breathing` (S4 at 0.25573 kg per t of S13) - with two tears (ADR 0060): the
circulation S10 and the tank's vapour S14 (converged in one Broyden step to 1.6e-6 kg/h). T101
and C101 are component separators (`recovery:`) with the script's shares; X101 splits 0.5 to
the circulation. Core writes no duty or temperature here (L-1); every temperature and duty the
script gives is cited as `scripts/balance.py` and re-checked by the library's
`scripts/check_balance_scripts.py` (12 values).

## Core limits (L-n)

- **L-1: no heat of solution on a continuous step.** ADR 0063's `heat_of_solution` is a batch
  dose's term; a continuous mixer gets no outlet temperature and a cooler no duty from it. A-101's
  outlet temperature and E-101's duty come from the script. Core issue #399 (adiabatic mixer
  temperatures on a liquid basis, with an optional heat of mixing) covers it; commented there
  with this case.
- **L-2: no property package for liquid ammonia-water.** `syngas-pr-vapor` takes NH3 only as a
  dilute vapour. The phase equilibrium is Tillner-Roth and Friend in teqp, run outside core's
  environment (scripts/vle_basis.py), its values entered as constants in the balance script.
  Commented on core #9 (property packages).
- **L-3: no equilibrium model for a tank's breathing.** The tank's vapour and the scrubber's split
  are computed in the script and typed as recovery shares; a change of the product's temperature
  or strength needs the script re-run and the shares re-typed. Core issue #17 (emissions not in
  the stream table, storage among them) covers the storage-tank case; commented there.
- **L-4: the pumps' work as energy streams only.** The pumps' temperature rises (0.01 to 0.2 K)
  are the script's.

## Open inputs

- The nozzle and static mixer of A-101 (pressure margin at the jet, mixing length).
- The loading's and the hose's losses (D-007); thermal breathing of T-101.
- A commercial specification for the 25 wt% grade (metals, carbonate, residue).
- The plant's real capacity and whether it runs continuously or on demand (SRC-1).
