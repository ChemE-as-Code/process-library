# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Concept stage, unreviewed (issue ChemE-as-Code/process-library#1502). All facts and numbers are
in our own words with the source named; estimates are marked ASSUMED.

## Sources

| id | source | locator | access | used for |
|---|---|---|---|---|
| SRC-1 | US 10,787,409 B1 (China Petrochemical Development, 2020), method for preparing 2-(1-cyclohexenyl)cyclohexanone | description and examples: 3 wt% tungsten oxide on Y zeolite, 180 degC, 1 h, 63.9 % conversion of cyclohexanone at 95.5 % selectivity; a continuous form at WHSV 1 to 10 h-1 with a water-removal unit and cyclohexanone reflux | Google Patents | the condensation catalyst family, its temperature, conversion and selectivity, and the continuous water removal (D-004, D-005) |
| SRC-2 | US 4,052,458 A and US 4,171,326 A (Stamicarbon, 1977/1979), preparation of 2-(1-cyclohexenyl)cyclohexanone | description and examples: sulfonated styrene-divinylbenzene resin, 75 to 115 degC, the conversion deliberately held below about 35 % per pass to keep the selectivity, water taken off continuously; a batch comparison at 64.3 % conversion leaves 93 g of residue from 600 g of ketone | Google Patents | the trade-off between conversion per pass and heavies, the recycle philosophy, the order of magnitude of the condensation residue (D-004, D-005) |
| SRC-3 | Stamate A.-E., Pavel O.D., Zavoianu R., Marcu I.-C. (2021), Molecules 26, 6191, doi:10.3390/molecules26206191 (CC BY 4.0); Peng Y. et al. (2020), R. Soc. Open Sci. 7, 200123 (CC BY 4.0) | their sections on cyclohexanone self-condensation | open access | the di-condensation products are named (2,6-dicyclohexylidenecyclohexanone and 2,6-di(1-cyclohexenyl)cyclohexanone), which is what the lumped heavy TRI stands for; no quantified split is given (D-005) |
| SRC-4 | US 9,669,395 B2 (2017), catalyst for preparing o-phenylphenol and method for preparing the same | description and examples: platinum with chromium and potassium sulfate on gamma-alumina, feed vaporised at 240 degC, hydrogen carrier, 1 atm, 360 degC, WHSV 1.0 h-1, complete conversion of the dimer at 91.89 % selectivity; 2400 h of life at WHSV 0.3 h-1 and 90.69 % selectivity | Google Patents | the dehydrogenation catalyst, temperature, pressure, carrier gas, conversion, selectivity and catalyst life (D-006) |
| SRC-5 | US 4,088,702 A (Sugai Chemical, 1978), process for producing o-phenylphenol | description and examples: platinum with potassium sulfate and a sulfur promoter, 300 to 400 degC, LHSV about 0.45 h-1, complete conversion over 2000 h at 92 to 95 % selectivity | Google Patents | confirmation of the temperature window, the selectivity range and the catalyst life of the dehydrogenation step (D-006) |
| SRC-6 | US 4,080,390 A (Agency of Industrial Science and Technology, 1978), process for the production of o-phenylphenol | description: platinum-iridium, 0.5 to 5 mol of hydrogen per mol of feed, dibenzofuran and biphenyl named as the by-products | Google Patents | the carrier-gas ratio and the identity of the dehydrogenation by-products (D-006) |
| SRC-7 | DE 2 102 476 C3 (Bayer), Verfahren zur Reinigung von o-Phenylphenol | description and Example 1: a crude of 31.5 parts o-phenylphenol with 4.24 dibenzofuran, 3.0 o-cyclohexylphenol, 1.37 biphenyl, 0.37 phenol, 0.5 light ends and 0.4 other; distillation over 30 theoretical plates at a reflux ratio of 30 to a bottoms of 81 wt% o-phenylphenol; a three-stage melt crystallisation to 99.9 wt% with the mother liquor recycled between stages | Google Patents | the molar ratio between the three by-products, the purification sequence, the melt-crystallisation stage count and the 99.9 wt% grade (D-006, D-007) |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | methods queried: formation enthalpies WEBBOOK and CRC; standard entropies WEBBOOK and YAWS where tabulated, otherwise the group estimate described in `process/materials.yaml`; ideal-gas heat capacities fitted to thermo's TRCIG, HEOS_FIT or, for the C12 and C18 species, Joback; heats of vaporisation and vapour pressures from thermo's correlations (Ambrose-Walton where no table exists) | open-source packages queried 2026-12; single values, facts only, not open data (library ADR 0037); the underlying works (CRC Handbook, Yaws, TRC, Perry's 8th ed. / DIPPR 801, the NIST WebBook entries behind them) were not read here | all component properties in `process/materials.yaml`, the heats of reaction and every duty and temperature of `scripts/balance.py` (D-004 to D-010) |
| SRC-9 | University of Hertfordshire, Pesticide Properties DataBase, record 1340 (2-phenylphenol) | the EU approved active substance entry | open web page | the 998 g/kg minimum purity the product grade is set above (D-002). Its one-sentence claim that the substance is made by a Friedel-Crafts reaction contradicts the patent literature and is **not** used |
| SRC-10 | NIST Chemistry WebBook, SRD 69 | the 2-phenylphenol entry | open web page | melting point 331.2 K, boiling point and heat of vaporisation (D-002, D-007) |
| SRC-11 | library process `cyclohexanone-1` | its process.yaml and lca dataset | this repository | the feed grade and the LCA link (D-003) |

Not used: Ullmann's, Kirk-Othmer and other licensed encyclopedias or databases; no ecoinvent or
other licensed LCI values. No BREF covering 2-phenylphenol was found.

## D-001 Route: cyclohexanone self-condensation and dehydrogenation (2026-12-24)

Decision: two steps, 2 C6H10O -> C12H18O + H2O over a solid acid catalyst and
C12H18O -> C12H10O + 4 H2 over a supported noble metal, with the unconverted cyclohexanone
recycled and the product distilled and melt-crystallised. Process id `ortho-phenylphenol-1`.

Reason: issue #1502 asks for this route, and it is the one the open patent literature describes
in full, from catalyst to purification (SRC-1, SRC-2, SRC-4 to SRC-7). It makes the product from a
single feedstock the library already produces (`cyclohexanone-1`) and gives hydrogen as the only
gaseous co-product.

Rejected and recorded as **not covered**: the sodium salt (sodium 2-phenylphenolate), which is a
neutralisation step downstream of this plant and a separate entry if it is ever wanted; and the
route that recovers 2-phenylphenol from the high boilers of chlorobenzene hydrolysis to phenol,
which is a by-product cut of another plant, not a process of its own, and for which no open
quantitative description was found.

Assumptions: neither catalyst is chosen as a product; their life, regeneration and fill are not
modelled (O-1, O-2).

## D-002 Capacity and product grade (2026-12-24)

Decision: 5 kt/a, 625 kg/h in 8000 h/a (ASSUMED operating time); product 99.9 wt%
2-phenylphenol with 0.1 wt% dibenzofuran and a trace of 2-cyclohexylphenol, flaked and cooled to
313 K.

Reason: no open source gives the capacity of a real 2-phenylphenol plant, so the size is this
study's own: a single train of the order the cited space velocities give (SRC-4's WHSV 1 h-1 over
a few hundred litres of catalyst), and small enough that one fired heater and four small vacuum
columns are a consistent set. The grade follows SRC-7, whose three-stage melt crystallisation
reaches 99.9 wt%, and sits above the 998 g/kg minimum of the EU approved active substance
(SRC-9).

Rejected: a world-scale size (nothing open to anchor it).

Assumptions: 8000 h is a usual figure, not sourced; no commercial sales specification was read.

## D-003 Feed: cyclohexanone from cyclohexanone-1 (2026-12-24)

Decision: the fresh feed is the 99.95 wt% cyclohexanone of `cyclohexanone-1` (SRC-11), taken as
pure in the balance, 890 kg/h at 298 K and 300 kPa(a), mixed in the feed drum V-101 with the
recycle from C-201 and preheated with HP steam.

Reason: the library has a cyclohexanone producer, so the LCA link is a real dataset rather than a
market proxy.

Rejected: a market or proxy feed.

Assumptions: `cyclohexanone-1` is used as it stands and is **not** edited by this work; the
0.05 wt% of impurities in its product are left out of the component list.

## D-004 Condensation step: conditions, conversion and water removal (2026-12-24)

Decision: R-101 runs liquid-phase at 453 K and 250 kPa(a) with 63.9 % of the cyclohexanone
converted per pass (conversion specification keyed on cyclohexanone), the water of reaction boiled
out with the vapour and decanted in V-102, and the aqueous phase (88 kg/h, 1.3 mol% cyclohexanone)
sent to biological treatment.

Reason: SRC-1 reports exactly 63.9 % conversion at 95.5 % selectivity over 3 wt% WO3 on Y zeolite
in 1 h, and describes the continuous form with a water-removal unit and cyclohexanone reflux; the
water must leave because the condensation is an equilibrium that water pushes back.

Rejected: the resin catalyst of SRC-2 at 75 to 115 degC, which has to be held below about 35 %
conversion per pass to keep its selectivity and would roughly double the recycle; and running
without water removal.

Assumptions: 453 K is above SRC-1's 180 degC so that the water boils at the chosen pressure --
SRC-1 gives no pressure, and the temperature is this study's choice; the 250 kPa(a) and the
120 kPa(a) of the decanter are ASSUMED; the phase split in V-102 (99.5 % of the water and 1.2 % of
the cyclohexanone to the aqueous phase) is ASSUMED, with no measured liquid-liquid data; the net
reactor duty, 11 kW to cooling water, is core's conversion-step duty on the enthalpies of SRC-8
and depends on the estimated entropy of the dimer.

## D-005 Condensation by-product, recycle and the two vacuum columns (2026-12-24)

Decision: 95.5 % of the converted cyclohexanone goes to the dimer (reaction CON, conversion key
CHN 0.610245) and 4.5 % to a single lumped condensation heavy, C18H26O (reaction TRM, key CHN
0.028755); C-201 at 20/30 kPa(a) returns 99.5 % of the unconverted ketone to V-101 and C-202 at
2.5/4 kPa(a) takes 99 % of the dimer overhead and draws the heavy at the bottom.

Reason: SRC-1 gives the 95.5 % selectivity. SRC-3 names the di-condensation products of
cyclohexanone, which are C18 species, so one C18H26O lump is the honest way to carry the remaining
4.5 % with the right carbon and hydrogen count; SRC-2's batch comparison (93 g of residue from
600 g of ketone at 64 % conversion) is the same order of magnitude. Vacuum is needed because the
dimer boils at 538 K at atmospheric pressure (SRC-8).

Rejected: naming a specific di-condensation isomer, which would claim a selectivity the sources do
not report; and an atmospheric recovery column, which would hold the dimer near its boiling point.

Assumptions: the identity of the lump and **every one of its properties** are ESTIMATED (Joback
and Ambrose-Walton through SRC-8, see `process/materials.yaml`), so C-202's bottoms temperature
(444 K) and duty (92 kW) are the least certain figures in the plant; the column pressures, the
component recoveries and the 1.3 factor over the minimum reflux are ASSUMED; no open source gives
the vacuum levels of a real unit.

## D-006 Dehydrogenation step, by-product split and the gas loop (2026-12-24)

Decision: the dimer is vaporised to 513 K in H-301's convection coil, mixed with 0.99 mol of
recycle hydrogen per mol of dimer and fully converted at 633 K and 140 kPa(a) in catalyst-filled
radiant tubes: 91.89 % to 2-phenylphenol (DHY), the remaining 8.11 % split between dibenzofuran
(DBF, 3.445 %), 2-cyclohexylphenol (CHP, 2.326 %) and a biphenyl-lumped light cut (BIP, 2.339 %).
The effluent is condensed to 313 K and flashed in V-301; 20 % of the gas returns as carrier through
K-301, and of the net gas 46.7 % fires H-301 and 53.3 % leaves as co-product.

Reason: SRC-4 gives the conditions, the carrier gas, complete conversion and the 91.89 %
selectivity; SRC-5 and SRC-6 agree on the window (300 to 400 degC, 92 to 95 % selectivity) and
SRC-6 names dibenzofuran and biphenyl as the by-products. No open source quantifies the split, so
it is taken from the molar ratio of the three species in the crude of SRC-7, Example 1
(dibenzofuran 42.5 %, o-cyclohexylphenol 28.7 %, biphenyl and lighter 28.8 % of the three).

Rejected: steam dilution instead of a hydrogen carrier (none of the sources uses it); and raising
the carrier ratio into SRC-6's 0.5 to 5 range, which would enlarge the loop without changing the
chemistry in this model.

Assumptions: the by-product split is ASSUMED, because SRC-7's crude comes from an unnamed route;
the biphenyl lump stands for biphenyl, phenol and the light ends SRC-7 lists together; the split
fractions of SP-301 and SP-302 are ASSUMED; V-301's component splits are the gas shares of a
Raoult flash at 313 K and 110 kPa(a) (thermo 0.6.1 vapour pressures, hydrogen solubility in the
crude neglected, `scripts/balance.py`); the heats of reaction, +236.5 kJ/mol for DHY and +302.9,
+42.0 and +159.1 kJ/mol for the three by-product reactions, rest on SRC-8 formation enthalpies, of
which the dimer's entropy and 2-cyclohexylphenol's whole set are estimated.

## D-007 Purification: two vacuum columns, melt crystallisation, flaking (2026-12-24)

Decision: C-401 at 8/12 kPa(a) takes the water, the cyclohexanone and the light cut overhead;
C-402 at 3/6 kPa(a) takes 2-phenylphenol overhead and leaves the 2-cyclohexylphenol cut in the
bottoms; X-401, a three-stage melt crystalliser, recovers 95 % of the 2-phenylphenol as a melt
remelted at 343 K; FL-401 solidifies that melt to flakes at 313 K. The C-202 heavies, the C-401
light ends, the C-402 bottoms and X-401's last mother liquor are combined in V-501 (142 kg/h,
0.228 kg per kg of product) and sent off site to a hazardous-waste incinerator.

Reason: SRC-7 is the open description of this duty: distillation first, then a three-stage melt
crystallisation with the liquor recycled between stages, reaching 99.9 wt%. Distillation alone
cannot do it -- 2-phenylphenol and 2-cyclohexylphenol differ by a relative volatility of 1.60
(SRC-8 vapour pressures), which is why C-402 is the plant's largest duty, and dibenzofuran is
closer still.

Rejected: the caustic extraction of US 3,997,615 A, which would add a sodium salt loop and a salt
effluent; and distillation to product purity, which the volatilities refuse.

Assumptions: the column pressures, the component recoveries, the crystalliser's 95 % recovery and
its stage temperatures are ASSUMED; stage counts are not calculated (SRC-7's 30 plates at a reflux
ratio of 30 are for a crude of another origin). The product stays above its 331 K melting point
(SRC-10) from C-402's condenser (446 K) through the crystalliser's remelt (343 K) to the flaker
belt. C-401's overhead bubble point is low (335 K) because the flash leaves water in the crude; a
real unit would decant it, which is an open item (O-4).

## D-008 Heat supply: a fired heater on the plant's own gas (2026-12-24)

Decision: H-301 is a fired heater whose radiant section holds the reactor tubes and whose
convection section carries the dimer vaporiser E-301; its burners run on 16 kg/h of the plant's own
net gas (525 kW LHV), with the combustion air trimmed to 3 mol% O2 in the flue gas and the stack at
523 K. No natural gas is imported.

Reason: the endothermic duty is 363 kW at 633 K, which is a fired duty; the cited patents heat
their reactors electrically or in a bath and say nothing about plant scale, so the choice is the
library's. Firing the plant's own hydrogen avoids importing fossil fuel and makes the only CO2
emission the 0.0002 kg/kg that comes from the organics the gas carries.

Rejected: electric heating (no open basis at this scale, and it would move the burden to the grid);
molten salt (an extra loop); burning the whole net gas, which would produce more heat than the
plant can use and only move the export problem to steam.

Assumptions: 3 mol% O2, the 523 K stack (above the dew point of a flue gas that is 30 mol% water)
and the split between fuel and export are ASSUMED. The casing loss, 7.9 kW or 1.5 % of the fired
heat, is the residual of the heater's energy balance in `scripts/balance.py`; 89.1 % of the fired
heat reaches the tubes and the vaporiser. No air preheat and no flue-gas heat recovery (O-5).

## D-009 What the balance script computes, and its checks (2026-12-24)

Decision: `cheme process propagate --fill` solves the material balance, the two tears and the two
design specifications and writes the duties of the two reactors; everything else -- the stream
temperatures, the exchanger, column, crystalliser and flaker duties, the pump and compressor
powers, the flash split and the heater's casing loss -- comes from `scripts/balance.py` and is
re-checked against the flowsheet by `scripts/check_balance_scripts.py` (library ADR 0027).

The script also prints the checks the issue asks for. Each vacuum column gets a minimum-stage
(Fenske) and minimum-reflux (Underwood) figure on the chosen key pair, and is run at 1.3 times the
minimum reflux:

| column | p top / bottom, kPa(a) | T top / bottom, K | alpha LK | N min | R min | R | reboiler, kW | steam dT, K |
|---|---|---|---|---|---|---|---|---|
| C-201 | 20 / 30 | 374 / 484 | 18.4 | 4.2 | 0.10 | 0.14 | 97 | 40 |
| C-202 | 2.5 / 4 | 404 / 444 | 3.59 | 7.7 | 0.39 | 0.51 | 92 | 80 |
| C-401 | 8 / 12 | 335 / 476 | 13.2 | 3.6 | 1.57 | 2.04 | 30 | 48 |
| C-402 | 3 / 6 | 446 / 469 | 1.60 | 19.5 | 1.62 | 2.10 | 235 | 54 |

Every bottoms temperature stays at least 40 K below the 523.5 K saturation of the 4000 kPa(a) HP
steam (D-010), so the heating medium fits.

Closure of the design case: total mass closes to 0.0001 %, and carbon, hydrogen, oxygen and
nitrogen each to better than 0.001 % -- well inside the 0.1 % the issue asks for. Core's own duty
for R-301 (363.4 kW) and the script's (362.6 kW) agree to 0.2 %.

Reason: core cannot calculate bubble points of these mixtures, column duties or a Raoult flash;
putting them in one script keeps them reproducible and checked in CI.

Assumptions: ideal-gas enthalpies with a Watson-corrected heat of vaporisation for the liquids, no
excess enthalpy, Raoult's law for every vapour-liquid equilibrium, and a constant relative
volatility in the Underwood step. The script is **not** a column model: it gives the minimum
stages and the minimum reflux, not a stage count (O-3).

## D-010 Utilities (2026-12-24)

Decision: HP steam at 4000 kPa(a) (523.5 K saturated) for the preheater and all four reboilers;
cooling water 298/308 K; electric power for two pumps and one compressor. Per kg of product:
1.423 kg cyclohexanone, 0.895 kWh HP steam, 1.186 kWh to cooling water, 0.0029 kWh electricity;
0.0288 kg of hydrogen-rich gas exported and 0.228 kg of residue.

Reason: the 4000 kPa(a) header is the one `cyclohexanone-1` (SRC-11) already uses, so a site that
has both plants has it; C-402's 469 K bottoms needs it.

Rejected: a lower steam level (C-402 and C-201 would not reach their bottoms temperatures).

Assumptions: the utility levels, the cooling-water temperatures, the 0.65 pump efficiency and the
0.75/0.95 compressor efficiencies are ASSUMED.

## D-011 The hydrogen-rich gas is a co-product, allocated by energy (2026-12-24)

Decision: after the carrier recycle and the heater's fuel draw, 18.2 kg/h of gas (99.9 mol% H2,
98.6 wt%, 110 kPa(a), 313 K) leaves as a co-product, registered as the grade
`hydrogen/phenylphenol-dehydrogenation-gas`. The burdens are allocated between it and the product
by lower heating value (`docs/system-model.md`, the energy rule for co-produced fuels): the
product carries about 91 % (6.07 MW LHV) and the gas about 9 % (0.60 MW LHV). Mass allocation is
shown alongside as a sensitivity, and `lca/README.md` carries the allocation note of ADR 0070.

Reason: `docs/system-model.md` puts subdivision first, and the two outputs cannot be subdivided --
they come from the same reaction; the next rule is a physical one, and for a fuel gas that is its
energy content. The same rule and the same wording are used for the hydrogen co-product of
`acetone-ipa-1`, so the two entries stay comparable.

Rejected: burning all of the gas in H-301, which produces more heat than the plant can use;
treating the gas as a waste (it is a useful fuel leaving the gate, so ADR 0054 makes it a
co-product, not a cut-off); and economic allocation (no open price for a 110 kPa(a) undried
hydrogen stream).

Assumptions: the gas leaves undried and uncompressed, so a user who needs pure hydrogen must
purify it; this is a distinct registry grade and **not** the PSA hydrogen of `hydrogen-1`, so it
creates no ambiguity for the library's existing hydrogen consumers in the strict build -- no
consumer pins or resolves to this grade.

## D-012 What the inventory counts and what it reports as a gap (2026-12-24)

Decision: the inventory counts the cyclohexanone, the HP steam, the cooling water, the electricity,
the combustion air, the CO2 and water of the flue gas, the reaction water to treatment and the
residue to incineration. The noble-metal make-up of the dehydrogenation catalyst and the acid
catalyst of the condensation step are **reported gaps**, not omissions: each is declared under
`cutoff:` in `lca/lca.yaml` with its reason and no amount, and carried into `lca/dataset.yaml`,
because no open source gives a loss rate. Neither is silently left out, and neither is counted
as zero burden.

Reason: SRC-4 and SRC-5 report 2000 to 2400 h of catalyst life but say nothing about metal loss,
reclaim or make-up, and inventing a figure would be worse than naming the gap. The residue's fate
(off-site incineration as hazardous waste) is counted as a burden, not cut off: the LCI links it
to the shared 90 wt%-carbon incineration entry at its own carbon content of 0.840 kg/kg (ADR
0054), and no credit is taken for energy recovery. The reaction
water goes to biological treatment and is counted as wastewater.

Assumptions: no catalyst inventory, no fugitive emissions beyond the stoichiometric flue gas, no
vacuum-system ejector steam or liquid-ring seal water (O-6).

## ASSUMED values (summary)

Operating time 8000 h; the capacity itself; the reaction pressures and the condensation
temperature; the identity and every property of the lumped condensation heavy; the phase split in
V-102; the column pressures and every component recovery; the 1.3 factor over the minimum reflux;
the by-product split of the dehydrogenation; the carrier-gas and fuel-gas split fractions; the
crystalliser's recovery and temperatures; 3 mol% O2, the 523 K stack and the heater's 1.5 % casing
loss; the utility levels and the machine efficiencies. Of the 895 kW of HP steam, the four
reboilers (454 kW, or 51 %) rest on ASSUMED splits and the reflux factor; the preheater, the two
reactor duties and the condensers are calculated from SRC-8 data at sourced or stated conditions.

## Open items

- O-1 Condensation catalyst not chosen as an item; its volume, life, regeneration and LCI open.
- O-2 Dehydrogenation catalyst volume, noble-metal loading and make-up unknown (reported gap,
  D-012).
- O-3 No rigorous column model (no DWSIM run): splits are ASSUMED and only minimum stages and
  minimum reflux are checked.
- O-4 The water the flash leaves in the crude goes overhead in C-401 into the residue; a real unit
  would decant it ahead of the column and send it to the wastewater header.
- O-5 No flue-gas heat recovery below E-301 and no air preheat: the stack stays at 523 K. A coil
  would cut the fuel draw and leave more gas for export.
- O-6 No vacuum system is modelled (ejectors or liquid-ring pumps and their steam or seal water).
- O-7 No open figure was found for a real plant's capacity, overall yield, cyclohexanone
  consumption, column pressures, or for flaking as a described unit operation; those are this
  study's own numbers and are marked as such.
- O-8 No consumer of 2-phenylphenol exists in the library yet, so the entry has no downstream link.

## Limits

- L-1 Component-split separators; the energy balance comes from a script on open property
  packages, not from a rigorous simulation. No DWSIM run was made (the issue allows this; it is
  recorded here).
- L-2 Ideal-gas reactor and heater enthalpies; liquid enthalpies without excess enthalpy; Raoult's
  law throughout.
- L-3 The dimer's standard entropy, and the whole property set of the lumped condensation heavy and
  of 2-cyclohexylphenol, are estimated; duties that depend on them carry that uncertainty.
- L-4 No emissions estimate beyond the combustion CO2 and the stoichiometric flue gas.
