# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Values are
in `process/flowsheet.yaml` (design case) and `process/design-basis.yaml`; this file keeps the
reasons. Every value marked ASSUMED is an engineering choice of this concept study.

Library issue ChemE-as-Code/process-library#1887: this is the PO/TBA plant that the comparison of the
library with the Port of Rotterdam dataset found missing (node P1). It is also one of the routes of
issue #1520.

## Sources

"Read" says what was read for this entry on 2027-01-01. The only works cited without being read are
those behind the package values of SRC-8; the property register below says so for each.

| id | source | read | used for |
|---|---|---|---|
| SRC-1 | US 5,149,885 A, isobutane oxidation with circulation | full text, example | oxidation, vent, circulation (D-003, D-009) |
| SRC-2 | US 5,436,375 A, isobutane oxidation | full text | ranges, by-products (D-003) |
| SRC-3 | US 5,274,138 A, epoxidation in two zones | full text, experiment 6685-30 | epoxidation (D-005) |
| SRC-4 | US 5,133,839 A, propylene oxide purification | full text | impurities and sequence (D-007) |
| SRC-5 | EP 0 671 394 A1, integrated process with a mass balance | full text | comparison (D-005, D-012) |
| SRC-6 | MIDDEN: Yong and Keys (2021), Decarbonisation options for large volume organic chemicals production, LyondellBasell Rotterdam, PBL and TNO, https://publications.tno.nl/publication/34638347/XNBvJD/yong-2021-decarbonisation.pdf | process and energy sections, table 10 | comparison (D-012) |
| SRC-7 | Rotterdam dataset: Tan et al. (2024), 4TU.ResearchData, doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0 (`NOTICE.md`) | node P1 (PO/TBA) | scale, catalyst loss, octane make-up, comparison (D-002, D-008, D-010, D-012). An Aspen Plus model, not plant data |
| SRC-8 | the `chemicals` 1.5.2 and `thermo` 0.6.1 packages (Caleb Bell, MIT), with CoolProp 8.0.0 called by thermo; methods, tables and underlying works in "Property register" below | open-source package queried; single values, facts only. The underlying works were not read here | boiling points in `process/materials.yaml`; enthalpies, vapour pressures, liquid volumes and critical constants in `scripts/balance.py` (D-003, D-004, D-005, D-006, D-007, D-008, D-010, D-011) |
| SRC-9 | CODATA Key Values for Thermodynamics, https://codata.info/resources/databases/key1.html | the web table, two values | formation enthalpies of CO2 (-393.51 kJ/mol) and water vapour (-241.826 kJ/mol) for the heating values (D-010) |

The patents were read on Google Patents. No Ullmann or licensed-database number is used. The handbook
values that the packages carry are facts from those handbooks (library ADR 0037).

### Property register (SRC-8)

The methods are the ones the packages select by default for each CAS number, read from the property
objects while `scripts/balance.py` ran (2027-01-01). **For every row only the package was consulted.**
The works are cited as the packages' documentation names them and were not read here. No coefficients
or tables are copied. Components as in `process/materials.yaml`.

| property, where used | components | method or table | underlying work |
|---|---|---|---|
| normal boiling point, printed in `process/materials.yaml` | IC4, PO, C3, ACE, MEOH, O2, AR | `chemicals.Tb`, HEOS | W-1 |
| | TBA | `chemicals.Tb`, CRC_ORG | W-2 |
| formation enthalpy, ideal gas (D-005, D-010, D-011) | IC4, C3, ACE, MEOH; O2 and AR are zero | `Hfgm`, ATCT_G | W-3 |
| | TBHP, TBA | `Hfgm`, CRC | W-2 |
| | PO | `Hfgm`, WEBBOOK | W-4 |
| ideal-gas heat capacity (D-011) | IC4, PO, C3, ACE, MEOH, O2, AR | `HeatCapacityGas`, HEOS_FIT | W-1 |
| | TBA | TRCIG | W-5 |
| | TBHP | JOBACK, a group-contribution **estimate** | W-6 |
| heat of vaporisation (D-010, D-011) | IC4, PO, C3, ACE, MEOH | `EnthalpyVaporization`, HEOS_FIT | W-1 |
| | TBA | DIPPR_PERRY_8E | W-7 |
| | TBHP | MORGAN_KOBAYASHI, a corresponding-states **estimate** | W-8 |
| vapour pressure (D-003, D-004, D-006, D-007, D-008, D-011) | IC4, PO, C3, ACE, MEOH | `VaporPressure`, HEOS_FIT | W-1 |
| | TBA | WAGNER_POLING | W-9 |
| | TBHP | LANDOLT | W-10 |
| liquid volume at saturation, for the pumps (D-011) | PO | `VolumeLiquid`, HEOS_FIT | W-1 |
| | TBA | DIPPR_PERRY_8E | W-7 |
| | TBHP | MMSNM0, a corresponding-states **estimate** | W-11 |
| liquid volume at pressure, for the pumps (D-011) | IC4, C3, ACE, MEOH | COOLPROP | W-12 |
| | PO, TBA, TBHP | COSTALD_COMPRESSED, a correction of the saturated volume | W-13 |
| critical temperature, pressure and acentric factor (inputs of the estimates and of Peng-Robinson; 0.9 of the critical temperature caps the liquid volumes) | IC4, PO, C3, ACE, MEOH, O2 | `Tc`, `Pc`, `omega`, HEOS | W-1 |
| | TBA | `Tc`, `Pc`: IUPAC; `omega`: PSRK | W-14, W-15 |
| | TBHP | `Tc`, `Pc`, `Vc`: PINAMARTINES; `omega`: YAWS | W-16, W-17 |
| oxygen and propylene equilibrium (D-006) | O2, C3 | `PRMIX`, interaction parameter 0 (ASSUMED) | W-18 |

Underlying works, none of them read here:

- **W-1.** Helmholtz-energy equations of state as calculated with NIST REFPROP: Huber et al., Ind. Eng.
  Chem. Res. 61 (2022) 15449, doi:10.1021/acs.iecr.2c01427. HEOS_FIT is thermo's own fit to such
  results. The packages do not say which equation stands behind each fluid, so none is cited.
- **W-2.** CRC Handbook of Chemistry and Physics, Haynes, Bruno and Lide (eds.), 95th ed., CRC Press,
  2014. The documentation of `Hfg` gives the year but no edition number. A licensed book.
- **W-3.** Active Thermochemical Tables, version 1.112: Ruscic et al., J. Phys. Conf. Ser. 16 (2005)
  561, doi:10.1088/1742-6596/16/1/078.
- **W-4.** NIST Chemistry WebBook, doi:10.18434/T4M88Q.
- **W-5.** Thermodynamics of Organic Compounds in the Gas State, vol. II, 1994, which thermo cites under
  Kabo and Roganov.
- **W-6.** Joback and Reid, Chem. Eng. Commun. 57 (1987) 233, doi:10.1080/00986448708960487.
- **W-7.** Perry's Chemical Engineers' Handbook, 8th ed., Green and Perry (eds.), McGraw-Hill, 2007, which
  draws on the DIPPR 801 database. A licensed book; DIPPR 801 itself was not consulted.
- **W-8.** Morgan and Kobayashi, Fluid Phase Equilib. 94 (1994) 51, doi:10.1016/0378-3812(94)87051-9.
- **W-9.** Poling, The Properties of Gases and Liquids, 5th ed., McGraw-Hill, 2000. A licensed book.
- **W-10.** Landolt-Börnstein volumes on vapour pressure and Antoine constants, Hall and Dykyj,
  Springer, 1999 to 2000. thermo names three volumes and not the one used per compound; the volume on
  oxygen-containing compounds (Dykyj and Hall, 2000) is the likely one. A licensed book.
- **W-11.** Mchaweh, Alsaygh, Nasrifar and Moshfeghian, Fluid Phase Equilib. 224 (2004) 157,
  doi:10.1016/j.fluid.2004.06.054.
- **W-12.** CoolProp: Bell et al., Ind. Eng. Chem. Res. 53 (2014) 2498, doi:10.1021/ie4033999. Its
  bibliography names the equations of state: isobutane, Bücker and Wagner, J. Phys. Chem. Ref. Data 35
  (2006) 929; acetone, Lemmon and Span, J. Chem. Eng. Data 51 (2006) 785; methanol, de Reuck and Craven,
  International Thermodynamic Tables of the Fluid State 12, Blackwell, 1993; propylene, Lemmon,
  Overhoff, McLinden and Wagner, unpublished (personal communication to CoolProp).
- **W-13.** Thomson, Brobst and Hankinson, AIChE J. 28 (1982) 671, doi:10.1002/aic.690280420.
- **W-14.** Vapor-Liquid Critical Properties of Elements and Compounds, the review series in J. Chem.
  Eng. Data. The package cites all twelve parts together; part 4, aliphatic alkanols (Gude and Teja, 40
  (1995) 1025, doi:10.1021/je00021a001), is the likely one.
- **W-15.** Horstmann et al., Fluid Phase Equilib. 227 (2005) 157, doi:10.1016/j.fluid.2004.11.002.
- **W-16.** Piña-Martinez, Privat and Jaubert, AIChE J., e17518, doi:10.1002/aic.17518, supporting material.
- **W-17.** Yaws, Thermophysical Properties of Chemicals and Hydrocarbons, 2nd ed., Gulf, 2014. A
  licensed book; the package warns that its data points carry no source.
- **W-18.** Peng and Robinson, Ind. Eng. Chem. Fundam. 15 (1976) 59, doi:10.1021/i160057a011.

Values used. The script evaluates the temperature-dependent properties at the temperatures of the
flowsheet; the two middle columns show them at 298.15 K, the basis of the heats of reaction and of the
heating values.

| component | formation enthalpy, gas, kJ/mol | heat of vaporisation, kJ/mol | ideal-gas heat capacity, J/(mol K) | critical temperature, K; pressure, MPa; acentric factor |
|---|---|---|---|---|
| IC4 | -135.36 | 19.12 | 96.6 | 407.81; 3.629; 0.184 |
| TBHP | -245.9 | 49.44 (estimate) | 125.2 (estimate) | 552.0; 4.34; 0.668 |
| TBA | -312.5 | 46.88 | 113.9 | 506.2; 3.972; 0.618 |
| PO | -95.35 | 28.09 | 73.0 | 488.11; 5.437; 0.249 |
| C3 | 20.37 | 14.09 | 64.4 | 364.211; 4.555; 0.146 |
| ACE | -216.07 | 31.03 | 74.6 | 508.1; 4.692; 0.307 |
| MEOH | -200.70 | 37.46 | 44.0 | 513.38; 8.216; 0.563 |
| O2 | 0 | not used | 29.4 | 154.581; 5.043; 0.0222 |
| AR | 0 | not used | 20.8 | not used |

Outside the range of a method the packages extrapolate:

- TBHP's vapour pressure ends at 388 K. C-101's bottom is at 393.2 K, so it is extrapolated by 5 K there.
- TBA's vapour pressure, heat of vaporisation and liquid volume start at 298.97 K. They are extrapolated
  at C-102's top (291.3 K), for the vent condensate of V-101 (283 K, heat of vaporisation) and, by less
  than 1 K, at 298.15 K (heat of vaporisation).
- Propylene above 350 K (vapour pressure), and propylene above 340 K and isobutane above 385 K (heat of
  vaporisation), follow the script's own rules (D-011, docstring of `scripts/balance.py`).

The hydroperoxide is the weak point: its heat capacity, heat of vaporisation and liquid volume are
estimates. For its formation enthalpy the packages also hold a NIST WebBook value, -236.2 kJ/mol, 9.7 above
the CRC value used. The heat of its formation (D-011) is as uncertain as that.

## D-001 Route: liquid-phase oxidation, molybdenum-catalysed epoxidation (2027-01-01)

**Decision.**
1. Isobutane is oxidised with oxygen to tert-butyl hydroperoxide and tert-butanol (R-101).
2. The unreacted isobutane is distilled off and returned (C-101, C-102, K-101, E-101).
3. The hydroperoxide, in its tert-butanol, epoxidises propylene with soluble molybdenum (R-201).
   Propylene is recycled (C-201, K-201, E-201).
4. Propylene oxide is distilled off and purified (C-301, C-302).
5. The tert-butanol is freed from light oxygenates (C-401) and evaporated off the catalyst (E-402).

**Reason.** All the patents read and SRC-6 describe this sequence. The tert-butanol made in the
oxidation is the solvent of the epoxidation, so it needs no separation in between.

**Not covered.** Dehydration of the tert-butanol to isobutene, and its etherification to MTBE or
ETBE: these are plants of their own (issue #1909 for MTBE from tert-butanol).

## D-002 Capacity: 250 kt/a of propylene oxide (2027-01-01)

**Decision.** 31.25 t/h of propylene oxide in 8000 h/a, ASSUMED. The tert-butanol, 73.2 t/h or
585 kt/a, follows from the chemistry; it is not a second specification.

**Reason.** Node P1 of SRC-7 is of this size (246.8 kt/a). The amounts per kg do not depend on it.

## D-003 Oxidation and vent (2027-01-01)

**Decision.**
- 410 K (SRC-1's example, 137 °C). 3000 kPa(a), ASSUMED: inside the 400 to 450 psig SRC-1 prefers,
  and 1 bar below the oxygen of `asu-1`, which then needs no compressor. The example ran at 435 psig.
- The oxidate of SRC-1's example holds 62 mol% isobutane, 20 hydroperoxide, 15 tert-butanol and 3 of
  others. This gives 37 % conversion per pass, 55 mol% of it to the hydroperoxide and 41 to
  tert-butanol.
- The others are taken as acetone and methanol in equal moles, ASSUMED. SRC-2 names both, with methyl
  formate, di-tert-butyl peroxide and water, which are left out (L-4).
- *Vent.* Oxygen of 99.7 mol% brings argon, which must leave. The vent holds oxygen and inerts in the
  ratio 1 to 12 (SRC-1's example). V-101 cools it to 283 K on chilled water, ASSUMED, and returns the
  isobutane. What the vent still carries is isobutane at saturation (Raoult's law).
- *Circulation.* 20 times the net oxidate (SRC-1's example), pumped over 300 kPa, ASSUMED.

**Assumptions.** The patent's isobutane feed, oxygen and circulation figures are design figures of one
example. SRC-2 gives a representative product with 66 wt% isobutane and a little more tert-butanol than
hydroperoxide, so the split between the two is uncertain (D-012).

## D-004 Isobutane recovery at two pressures (2027-01-01)

**Decision.** C-101 at 600 kPa(a) takes 90 % of the isobutane, which condenses on cooling water without
compression. C-102 at 150 kPa(a) takes the rest, which K-101 compresses to the same condenser. Its top
is at 291 K, too cold for cooling water, so its reflux is condensate of E-101 and K-101 also carries
that loop.

**Reason.** The hot oxidate brings most of the heat: both reboilers together need 1.4 MW. All the
isobutane at 600 kPa(a) would need a much hotter bottom with concentrated hydroperoxide in it.

**Result.** A solution of 59 wt% hydroperoxide. SRC-3 fed hydroperoxide and tert-butanol at 55 to 45 by
weight. C-101's bottom at 393 K and C-102's at 380 K are the main open hazard of this design (D-013).

## D-005 Epoxidation (2027-01-01)

**Decision.** From SRC-3, experiment 6685-30: 2.56 mol propylene per mol hydroperoxide, 99 % overall
conversion, 93.5 % to propylene oxide and 96.1 % to tert-butanol, about 500 psig. The patent runs two
zones at 120 and 130 °C with a separation between them; here they are one step at 393 K, ASSUMED. The
hydroperoxide ends as:

| product | share | source |
|---|---|---|
| propylene oxide and tert-butanol | 0.926 | SRC-3 |
| tert-butanol and oxygen | 0.026 | SRC-3, ASSUMED to release oxygen |
| acetone and methanol | 0.039 | the rest of the converted, ASSUMED |
| not converted | 0.010 | SRC-3 |

**Catalyst.** SRC-3's primary charge has 262 ppm of molybdenum, 1.12 g per kg of propylene oxide or
281 t/a. SRC-5 works with 25 ppm, about a tenth. The higher figure is recorded in the LCI as a cut-off
record, because it belongs to the experiment whose yields are used.

**Heat.** 24.6 MW to cooling water (Q7). At 393 K it could raise low-pressure steam or reboil columns:
not done (I-2).

## D-006 Propylene recovery and vent (2027-01-01)

**Decision.** C-201 at 400 kPa(a) takes the propylene overhead, K-201 compresses it to 1800 kPa(a) and
E-201 condenses it at 313 K. C-201's top is at 263 K, so its reflux is condensate of E-201, let down,
and K-201 carries that loop.

**Vent.** As in `propylene-oxide-sm-1` (its D-006): the oxygen made in R-201 can only leave from E-201's
drum. A reflux condenser E-202 cools the drum vapour to 300.15 K on chilled water, ASSUMED. The vent
then holds 23.6 mol% oxygen and 1.0 t/h of propylene, 4.3 % of the fresh propylene. Peng-Robinson with
interaction parameter 0, ASSUMED. `scripts/balance.py` stops when the flowsheet's fractions differ from
the equilibrium by more than 1 %.

**Rejected.** A colder vent condenser: it saves propylene but makes the vent richer in oxygen (D-013).

## D-007 Propylene oxide purification as one step (2027-01-01)

**Decision.** C-301 takes crude propylene oxide with 0.37 wt% acetone, 0.34 wt% methanol and 0.09 wt%
tert-butanol, splits ASSUMED to match SRC-4's crude (at least 3000 ppm acetone, at least 1500 ppm
methanol, up to 1000 ppm tert-butanol). C-302 gives the product at 99 % recovery with a reflux ratio of
5, both ASSUMED.

**What it stands for.** SRC-4 distils and then extracts with octane in two columns. The solvent loop is
not modelled; its make-up, 5.43 g of octane per kg of propylene oxide from node P1 of SRC-7, is a
cut-off record. The purity is an outcome of assumed splits, not a prediction.

**Product cooling.** To 313 K on cooling water, then to 298 K on chilled water in E-302.

## D-008 tert-Butanol recovery (2027-01-01)

**Decision.**
- C-401 takes acetone and methanol overhead, with 0.5 % of the tert-butanol, ASSUMED. Methanol over
  tert-butanol is the harder split and sets the reflux ratio of 11: the largest consumer of bought
  steam, 13.0 of 25.8 MW.
- E-402 evaporates the tert-butanol in one stage. 1.5 % stays with the catalyst, ASSUMED, as in node P1
  of SRC-7 (9.1 of about 596 kt/a). The residue is incinerated.
- The product is 99.2 wt% tert-butanol with 0.7 wt% hydroperoxide. Node P1 has 0.2 wt% hydroperoxide
  and 2.4 wt% water.

**Consequence.** The unconverted hydroperoxide boils with the tert-butanol. A user who needs
peroxide-free tert-butanol must decompose it; this step is not modelled (I-3).

**Not modelled.** Water, and so the water and tert-butanol azeotrope; di-tert-butyl peroxide (L-4).

## D-009 Heat of the oxidation raises steam for the plant (2027-01-01)

**Decision.** E-102 in the circulation of R-101 raises 34.6 MW of steam at 150 kPa(a), 384.5 K, ASSUMED
level: 13.6 K below the 125 °C to which SRC-1 cools the circulation. It reboils C-302 (24.2 MW), C-301
(9.3 MW) and part of C-401 (1.2 MW), whose bottoms are at 371 K or less.

**Reason.** SRC-1 raises low-pressure steam this way. It is the largest heat source of the plant and
its level fits the columns that hold propylene oxide and tert-butanol.

**Consequence.** The steam is not an exchange of the LCI. All of it is used, so none is exported.

## D-010 LCA: two products, mass allocation (2027-01-01)

**Decision.** Mass allocation between propylene oxide (29.9 %) and tert-butanol (70.1 %), following
`docs/system-model.md` section 2, as in `propylene-oxide-sm-1`:
1. *Subdivision:* only the last steps of each product could be separated.
2. *Physical relationship:* the products are neither fuels nor cuts of one separation.
3. *WBCSD rule:* economic allocation above a price ratio of 5, mass below. The registry holds no
   price of either, and none was sourced here, so the rule's fallback, mass, is used. `lca/lca.yaml`
   records this as a `deviation`.

**Sensitivity.** Burden per kg relative to the mass basis:

| basis | share of propylene oxide | per kg propylene oxide | per kg tert-butanol |
|---|---|---|---|
| mass (used) | 29.9 % | 1.00 | 1.00 |
| energy (LHV 30.7 and 32.7 MJ/kg) | 28.6 % | 0.96 | 1.02 |
| economic, propylene oxide at 1.5 times the tert-butanol price | 39.1 % | 1.30 | 0.87 |
| economic, propylene oxide at 2 times the tert-butanol price | 46.1 % | 1.54 | 0.77 |

The price ratios are illustrations, not sourced.

**Links** (`lca/mappings.yaml`): isobutane to butane-isomerisation-1, oxygen to asu-1, propylene to
propylene-pdh-1; steam and chilled water to shared entries.

**Fuels.** The acetone and methanol cut and both vents are burnt on site. By the library's cut-off rule
(ADR 0054) they leave without burden and without credit. Their CO2, about 0.53 kg per kg of propylene
oxide before allocation (cut 0.43, propylene vent 0.10), is therefore not in this dataset (L-5).

**Cut-off records.** Molybdenum 281 t/a (D-005) and octane 1358 t/a (D-007), with their amounts.

## D-011 Energy balance: scripts/balance.py (2027-01-01)

**Decision.** Temperatures, duties and powers come from `scripts/balance.py` and are cited in the
flowsheet with provenance `assumed`. The balance-output contract (ADR 0027) checks them.

- *Enthalpies:* ideal gas with formation enthalpies, less the heat of vaporisation for liquids
  (SRC-8). The reaction heats are inside the balances, so `process/reactions.yaml` states none.
- *Heats of reaction* (liquid, 298 K): hydroperoxide -141, tert-butanol -205, epoxidation
  -194 kJ/mol. SRC-6 gives -251.5 kJ/mol for the hydroperoxide. That does not fit the formation
  enthalpies, so it is not used. With it, E-102 would raise about 18 MW more steam.
- *Phase equilibrium:* Raoult's law; Peng-Robinson for oxygen and propylene in E-201 and E-202.
- *Columns:* 1.3 times the Underwood minimum reflux, at least 0.3; C-302 has its own value (D-007).
- *Machines:* compressors 75 % isentropic, pumps 65 %, ASSUMED.
- *Utilities:* LP steam 450 kPa(a), cooling water 25/35 °C, chilled water 279 K, ASSUMED.

**Checks.** Core converges the two recycles; C, H, O and argon close over each step and the plant. The
plant's energy balance closes to 0.05 MW. `scripts/audit/minimum_reflux_screen.py` finds all six columns
above their estimated minimum reflux, by 1.3 times or more.

## D-012 Results compared with open sources (2027-01-01)

Per t of propylene oxide, before allocation:

| | this design | MIDDEN (SRC-6) | Rotterdam node P1 (SRC-7, a model) |
|---|---|---|---|
| tert-butanol, t | 2.34 | - | 2.38 (without its water) |
| isobutane, t | 1.99 | 1.94 | 2.22 |
| oxygen, t | 0.88 | 0.79 | 1.07 |
| propylene, t | 0.77 | 0.72 | 0.77 |
| light oxygenates, t | 0.21 | - | 0.33 |
| steam bought, GJ | 2.97 | - | - |
| steam used, with that raised on site, GJ | 6.96 | 17.58 | 22.85 |
| power, kWh | 167 | 769 | 166 |
| cooling water, GJ | 12.7 | - | 23.6 |
| chilled water, GJ | 0.20 | - | 10.4 |

Whether the two sources' steam is net of steam raised on site is not stated in what was read.

**Materials.** They lie at or between the two sources. SRC-6's figures are themselves approximations
from selectivities: its propylene is the stoichiometric 0.72 t and all isobutane is converted. Its
steam and electricity come from a published process model. SRC-5's balance (140 kt propylene for 175 kt propylene oxide) gives
0.80. Node P1 makes more by-products: it uses 11 % more isobutane.

**Steam is far below both sources.** The design is optimistic:
- one lumped purification instead of a distillation and an octane extraction with solvent recovery;
- no wash, no water, no peroxide decomposition, no second epoxidation separation;
- ideal thermodynamics at 1.3 times the minimum reflux, and no losses, tracing or stand-by use.

**Decision.** Keep the concept design's bought steam in the LCI as a lower bound even though
[UNRAVEL node P1](../../benchmarks/comparisons/unravel/comparison.md), an independent Aspen model
of this route, needs about three times our total steam including steam raised on site.
The result is a lower estimate, not evidence of a better plant.
The lognormal distribution is two-sided, but the omitted duties mean that true bought
steam demand lies above the published value.

**Power** agrees with node P1. That is partly chance, since the refrigeration differs widely. SRC-6's
figure is over four times higher; what it includes is not stated in what was read.

**Chilled water** is a fiftieth of node P1's: the model there condenses on chilled water what this
design compresses and condenses on cooling water.

**Not run.** Neither Aspen Plus nor DWSIM was run for this entry.

## D-013 Hazards (2027-01-01)

This is a list for the later HAZOP, not a safety assessment. No trip, relief or layout is designed.
Limits must be measured or taken from a safety data source before any use; none is sourced here.

**Hydroperoxide decomposition.** tert-Butyl hydroperoxide decomposes exothermically, and the gas formed
raises the pressure.
- *Where:* R-101 (20 mol% at 410 K, a large hold-up), the bottoms of C-101 (393 K) and C-102 (59 wt%
  at 380 K), the feed of R-201, and what reaches C-401 and E-402 unconverted.
- *Triggers:* loss of cooling or circulation, long hold-up in a hot reboiler, acids, and metals,
  first of all the molybdenum catalyst flowing back.
- *To work out:* low hold-up reboilers, a lower pressure in C-102, temperature limits with independent
  trips, a dump or quench of R-101, relief sized for the decomposition (I-3).

**Oxygen and isobutane.** Oxygen is sparged into a hot flammable liquid. The vent of R-101 is rich in
isobutane, but V-101 takes the isobutane out and leaves 7.1 mol% oxygen in argon with 7.6 mol%
isobutane. The composition at start-up, shutdown or loss of reaction, when oxygen breaks through, is not
assessed: oxygen analysers, an oxygen trip and an inert purge are needed (I-4).

**Propylene and oxygen vent of E-201 and E-202.** 23.6 mol% oxygen in propylene at 300 K and
1700 kPa(a). It gets richer in oxygen if the condenser runs colder. Its flammability is not sourced;
dilution with nitrogen or methane may be needed (I-4).

**Other.**
- Propylene oxide is toxic, a suspected human carcinogen and very flammable, and it polymerises with
  alkalis and some metal salts.
- Large inventories of liquefied isobutane and propylene, at up to 3.6 MPa(a).
- R-101 runs near the critical temperature of isobutane (408 K); the liquid level there is uncertain.

## D-014 Library entries (2027-01-01)

- *Coverage:* the `po-tba` variants of propylene-oxide (rank 36, added) and tert-butanol (rank 109) name
  this entry in `covered_by`.
- *Registry:* no new chemical. The hydroperoxide does not cross the boundary as a product; no slug is
  claimed for the oxygenates cut or the residue.
- *Consumers:* none is moved. Processes that take propylene oxide or tert-butanol stay on
  propylene-oxide-1 and tert-butanol-1.
- *Benchmarks:* `benchmarks/oxygenates.yaml` holds the isobutane, steam and electricity KPIs.

## Limits

- **L-1.** Separations are specified recoveries, and no isobutane is left in the hydroperoxide solution.
  The purification of propylene oxide is one step. Feed impurities (n-butane, propane) are left out, so
  there is no purge.
- **L-2.** Conversions and selectivities are two patent examples. They do not respond to temperature,
  residence time or catalyst amount.
- **L-3.** Ideal thermodynamics. Alcohols with acetone and propylene oxide, and isobutane and propylene
  near their critical points, are far from ideal. Gas dissolved in the oxidate is left out.
- **L-4.** Not modelled: water, methyl formate, di-tert-butyl peroxide, glycols, the catalyst and the
  octane loop, fugitive and storage losses.
- **L-5.** The acetone and methanol cut (6.7 t/h, about 49 MW of heating value) could raise all the
  bought steam (26 MW). The cut-off leaves both its use and its CO2 out.

## Open items

- **I-1.** Rigorous columns with a fitted activity-coefficient model, water and the octane loop (D-007).
- **I-2.** Use of R-201's 24.6 MW, and the oxygenates cut as boiler fuel (D-005, L-5).
- **I-3.** Decomposition data of the hydroperoxide, and with it C-101's and C-102's pressures, the
  relief basis and a peroxide removal from the tert-butanol (D-008, D-013).
- **I-4.** Flammability limits for the two vents (D-013).
- **I-5.** Open, dated prices of propylene oxide and tert-butanol for the allocation test (D-010).
- **I-6.** Why SRC-6 and SRC-7 use two to three times as much steam (D-012).
