# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Aliphatic polyester polyol by batch melt polycondensation, issue
ChemE-as-Code/process-library#1511. Concept stage: design basis, batch recipe, balanced BFD/PFD,
thermal screening and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP,
TEA, datasheets. The issue points to an encyclopedia article (Ullmann, Polyesters); nothing in
this folder comes from it.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means that the passage named was
read in this work on 2026-12-24 (patents: the text on Google Patents).

| id | source | what is used | access |
|---|---|---|---|
| SRC-1 | US 4 845 266 A (BASF, published 1989), Process for the preparation of polyester polyols, https://patents.google.com/patent/US4845266A/en | Comparative Example A: charge of 92.28 parts adipic acid, 28.94 ethanediol, 20.99 1,4-butanediol; 210 C; 10 ppm tin dioctoate; normal pressure to an acid number of 30, then 60 mbar; 24 h; product with hydroxyl number 55.2, acid number 0.8, 650 mPa s at 75 C. Example 1: filling temperature 85 C | read; patent, facts only |
| SRC-2 | US 4 018 815 A (BASF Wyandotte, 1977), Process for the preparation of polyester polyols, https://patents.google.com/patent/US4018815A/en | water starts to distil at about 140 C (Example I); the same three monomers without catalyst at 180 to 225 C and 10 mm Hg, 16 h, hydroxyl number 56, acid number 0.5; charges and product amounts of both runs of Example II | read; patent, facts only |
| SRC-3 | US 3 907 863 A (Voss, 1975), Process for making polyester polyols having a low acid number, https://patents.google.com/patent/US3907863A/en | adipate polyols with 0.04 wt% water (Examples 1 and 2); 150 to 300 C as the esterification's range; excess glycol distilled off under vacuum | read; patent, facts only |
| SRC-4 | CS 200 893 B1, Method of production of polyester polyols, https://patents.google.com/patent/CS200893B1/en | glycol in the reaction water behind a packed column: 0.15 wt% with the same three monomers and the head at 105 C (Example 3), below 0.1 wt% (Example 1) and 1.4 wt% with a third of the packing (Example 2) | read (Slovak text and its machine translation); facts only |
| SRC-5 | US 3 716 523 A, polyester polyols with a stannous salt catalyst, https://patents.google.com/patent/US3716523A/en | an efficient fractionating column to take off water without substantial loss of alcohol, then vacuum with at least about 5 ppm of a stannous salt | read in extracts; facts only |
| SRC-6 | the `chemicals` 1.5.2 and `thermo` 0.6.1 Python packages (C. Bell), queried for single values (library ADR 0037) | heats of fusion, formation enthalpies, vapour pressures, heats of vaporisation, heat capacities, IAPWS-95; methods named in process/materials.yaml and scripts/balance.py | queried; the underlying works not read |
| SRC-7 | PubChem PUG REST and EBI OLS (ChEBI) | CAS 26570-73-0 of the copolyester (substance records), CAS 301-10-0 and CID 9318 of the catalyst | queried; identifiers only |
| SRC-8 | PU Europe (2021) Eco-profile of aromatic polyester polyols, https://www.pu-europe.eu/wp-content/uploads/2023/06/Eco_profile_full_report_for_Aromatic_Polyester_Polyols__APP.pdf | only that it covers aromatic polyols and publishes no gate-to-gate steam or power figure (D-012) | searched; no value used |

## D-001 Product, route and boundary (2026-12-24)

**Decided.** One grade: a linear diol of adipic acid with ethylene glycol and 1,4-butanediol (2:1
molar), hydroxyl number 55.2, made by one-pot batch melt polycondensation: esterification at
normal pressure with a glycol return column, then vacuum (SRC-1). SRC-1 states the charge, the
conditions and the analysis of the same batch, so the balance needs no assumed yield.
The boundary runs from the monomers, nitrogen and utilities at the battery limit to the polyol in
storage and the reaction water at the wastewater treatment.

**Rejected.** *Poly(ethylene adipate)*: the library's screening estimate covers it (D-012), and no
open example with charge and analysis was as complete. *Two-step glycol addition* (SRC-2): more
product per batch, but 1.1 mol of glycol per mol of acid is reached either way. *Azeotropic
dewatering with xylene* (SRC-4): a solvent to remove again. *Aromatic polyols, recycled PET,
polycaprolactone*: other products (issue scope).

## D-002 Capacity and hours (2026-12-24)

5000 t/a in 7920 h/a (330 days), both ASSUMED: about one 31.5 m3 reactor.

## D-003 Batch, recipe and vessel (2026-12-24)

`process/recipe.yaml`: a 30 h cycle of R-101, 264 batches a year, 18 939 kg of polyol a batch, 631.3
kg/h year average. The 24 h of polycondensation are SRC-1's; 8 h of them at atmospheric pressure
and 16 h under vacuum, and 1.5 h each for charging, melting, cooling and discharging, are ASSUMED.
SRC-2's 14 to 17 h for similar polyols and its general range of 6 to 48 h show how much a plant's
cycle may differ; a shorter one raises the capacity of the reactor and lowers only the agitator's
and the vacuum pump's energy per kg. The charge is 22 650 kg, about 21 m3 at an ASSUMED 1080
kg/m3: 31.5 m3 is 67 % full. SRC-1 is a laboratory recipe; that it holds at 23 t is ASSUMED.

## D-004 Recipe balance and end groups (2026-12-24)

The polyol's numbers agree with each other: Mn = 56 100 x 2 / (55.2 + 0.8) = 2004 g/mol.
`scripts/balance.py` closes the balance of SRC-1's charge on the end groups. The polyester is
counted per repeat unit C26H40O12 (3 AA + 2 EG + BDO - 6 H2O). A chain with n repeat units and two
hydroxyl ends is those units plus one glycol, so the glycol in the polyol streams (1.87 wt%
ethylene glycol, 1.72 wt% butanediol) is **bound as chain ends**, not free, and the 0.10 wt%
adipic acid is the carboxyl ends.

- The acid number of 0.8 gives 0.998657 of the carboxyl groups esterified; the acid number of 30,
  where the vacuum starts, gives 0.948924 in R101, so R102 converts 0.973711 of what is left.
- The hydroxyl number of 55.2 fixes the glycol in the ends. What the charge holds beyond the units
  and ends has left the mass: **5.26 g of glycol per kg of polyol**, 1.25 % of the glycol charged.
  It is taken as ethylene glycol, the more volatile (ASSUMED).
- Per kg of polyol: 0.776 kg adipic acid, 0.243 kg ethylene glycol, 0.177 kg butanediol, 0.191 kg of
  reaction water.

The loss is a small difference of large numbers: one unit of hydroxyl number moves it by about
0.6 g/kg. The same calculation on SRC-2's two runs of Example II (the same monomers) gives 3.3 and
4.6 g/kg; on SRC-4's Example 1 it gives none within its error (-1.4 g/kg). So 5 g/kg is a plausible
order for a vacuum process, not a design value. SRC-1 does not say whether glycol was made up.

## D-005 Reactor steps (2026-12-24)

R-101 is several steps of the flowsheet: M101 (charge), H101 (to 413.15 K, where SRC-2 sees water
distil), R101 (to 483.15 K, SRC-1's 210 C, and an acid number of 30), X101 (the water boiled off),
R102 and X102 (6 kPa(a), SRC-1) and H102 (cooling). R101 and R102 are conversion steps: the times and
the vacuum are SRC-1's, not calculated (L-1). The mass keeps 0.2 wt% of water when the vacuum starts
(ASSUMED) and the polyol 0.04 wt% (SRC-3). Heat of esterification: -4.5 kJ per mol of ester links,
from the formation enthalpies of liquid acetic acid, ethanol, ethyl acetate and water (SRC-6),
ASSUMED to hold for the adipate; it is 8 kW against the plant's 196 kW of hot oil, so its error matters little.

The catalyst, 10 ppm of tin(II) 2-ethylhexanoate on the charge (SRC-1; the basis is ASSUMED),
0.23 kg a batch, stays in the polyol and is a consumable of the LCA, not a stream.

## D-006 Glycol return column C-101 (2026-12-24)

- **Vapour from the mass.** Raoult's law over the free glycol of a random esterification of equally
  reactive hydroxyl groups, the mass heated from 413 to 483 K in proportion to the conversion
  (ASSUMED). Average: 89.0 mol% water, 9.5 % ethylene glycol, 1.5 % butanediol.
- **Distillate.** 0.15 wt% ethylene glycol (SRC-4, Example 3). All butanediol returns.
- **Reflux.** The column is a rectifier over the reactor. Its minimum reflux ratio, with the pinch at
  the entering vapour, is 0.168; 1.5 times that, 0.251, is ASSUMED. The return is 0.111 kg per kg of
  polyol, 45 mol% water, at its bubble point of 395.7 K.

In the batch the return flows back during the same phase; in the year averages it is a recycle (tear
S9). Of the 5.26 g/kg of glycol lost, 0.27 leaves with this distillate and 4.99 under vacuum, where
the column must let the excess glycol go. A poorer column (SRC-4, Example 2: 1.4 wt%) would lose
2.5 g/kg here, and less glycol would then be left to take off under vacuum.

## D-007 Cooling and filtration (2026-12-24)

Cooled in R-101 to 358 K, SRC-1's filling temperature of 85 C, and pumped through the filter F-101.
Between SRC-1's 650 mPa s at 75 C and less at 85 C it pumps easily. No loss with the filter (ASSUMED).

## D-008 Utilities and heat (2026-12-24)

Year averages; core writes Q2, `scripts/balance.py` the others.

| duty | kW | what |
|---|---|---|
| Q1 | 78.7 | charge heated to 413 K, 36.3 kJ/mol heat of fusion of the acid |
| Q2 | 29.6 | mass and return heated to 483 K less the heat of reaction |
| Q3 | 83.4 | water and glycol evaporated in the esterification, the column's reflux included |
| Q6 | 4.3 | evaporation under vacuum, less R102's 0.4 kW of reaction heat (Q9) |
| **hot oil** | **196.0** | **0.311 kWh/kg** |
| Q4, Q5, Q7, Q8 | 32.4, 79.0, 6.6, 39.6 | reflux, distillate and vacuum condensers, polyol cooling: 0.250 kWh/kg of cooling water |

- Hot oil 553/533 K from a gas-fired heater (ASSUMED). The vapour is taken at the final 483 K, an
  upper bound.
- Power 15.5 kW, 0.025 kWh/kg, all ASSUMED: agitator 10 kW over 28.5 of 30 h (P1), a 7.5 kW
  liquid-ring vacuum pump over 16 h (P2, 4.0 kW), small pumps (P3, 2 kW). The ideal isothermal power
  to lift an ASSUMED 5 kg/h of leakage air with its water vapour from 6 kPa(a) is 0.84 kW, so P2 has
  a wide margin.
- **Not counted (cut flows).** The steel of R-101, an ASSUMED 12 t cycled over 125 K: 0.011 kWh/kg.
  Heat losses, an ASSUMED 5.5 kW through 55 m2 of insulated surface over 25.5 hot hours: 0.007
  kWh/kg. The agitator's heat, about 9 kW, is not credited and more than covers those losses.
  Together the two are 6 % of the hot oil.
- **Cooling water, two returns (ASSUMED).** One supply at 298.15 K. E-101, E-102 and the polyol
  cooling return it at 308.15 K (terminal CW, 0.239 kWh/kg); E-103 returns it at 303.15 K (terminal
  CWV, 0.011 kWh/kg). The minimum approach is 5 K for both.
- **E-103 condenses at 6 kPa(a).** Water saturates there at 309.31 K (IAPWS-95), 6.2 K above the
  303.15 K water outlet; a return at 308.15 K would leave 1.2 K, below the minimum. The glycol only
  raises the condensing temperature. The condensate at 303.15 K is 5.0 K above the 298.15 K inlet:
  no margin beyond the minimum. Over the 16 h under vacuum the duty averages 12.4 kW and takes 2.2
  m3/h of water, twice the flow of a 10 K rise.
- **Leakage air.** With the ASSUMED 5 kg/h, Raoult's law and gas and water in counter-current, the
  smallest approach is again the 5.0 K at the cold end. The air carries 34 % of the water vapour (0.2
  % of the glycol) at 303.15 K on to P-101, which draws 178 m3/h; the liquid ring condenses it, on
  the same cooling water. So E-103 itself takes 9.7 kW of the 12.4, and Q7 and S18 cover the
  condenser and the pump together. The ideal isothermal power with this vapour is 0.84 kW of the
  pump's 7.5 kW. The air must leave at the cold end, so counter-current flow is required.
- *Rejected for E-103:* the common 308.15 K return (above); chilled water in the design case, a
  refrigeration unit for 4 % of the cooling, which the 298.15 K supply does not need. A supply
  warmer than 298.15 K breaks the approach, so a warm season does need it (open input).
  `scripts/balance.py` stops, and `tests/test_polyester_polyols_1.py` fails, when an approach falls
  below the minimum.
- Nitrogen, 80 kg a batch (ASSUMED, arithmetic in lca/lca.yaml).
- No heat integration: the distillate condenser or the hot polyol could preheat the charge (open
  input).

## D-009 Wastes, by-products and emissions (2026-12-24)

The two condensates, 0.196 kg/kg with 2.7 wt% ethylene glycol, go to biological treatment. The
vacuum condensate alone holds 31 wt% glycol in 0.016 kg/kg; a plant may return it to the next
charge, which would save most of the lost glycol (open input). By-products known for these monomers
(tetrahydrofuran from butanediol, dioxane and diethylene glycol from ethylene glycol) are not
modelled: no open amount was read for this grade, and SRC-1's balance would count what forms as
part of the glycol lost. They would leave with the water and the vents.

## D-010 Thermal screening (2026-12-24)

`cheme process reactor-hazards`: R101 has an adiabatic rise of 16 K and an MTSR of 484 K, R102 of 1 K
and 484.5 K, against an ASSUMED MTT of 523 K (SRC-3 esterifies up to 300 C; no decomposition data
read). The reaction is not the hazard. What needs safeguards (open inputs): the hot oil at 553 K above
the MTT (a high-temperature trip), a blocked column or condenser with the heating on (relief),
foaming at the start of the vacuum, air drawn into the hot vacuum system, and adipic acid dust while
charging (inerted).

## D-011 Preliminary gate-to-gate LCI (2026-12-24)

`cheme assess lca --write` on the year averages. `lca/mappings.yaml` links the monomers to
`adipic-acid-1`, `ethylene-glycol-1` and `1-4-butanediol-1`, the nitrogen to `asu-1` and the hot oil to
heat from natural gas; the shared mappings link power, cooling water and wastewater. **Gap:** the
catalyst (0.012 g/kg): the library makes none and no open background is curated. ISIC 2013. No
rinses: one grade on a dedicated train (library ADR 0035).

## D-012 The library's screening estimate and benchmarks (2026-12-24)

`lci/open` holds `polyester-polyol-poly-ethylene-adipate`, a Tier 0 estimate that stays as it is. The
two are different things:

| per kg | lci/open estimate | this entry |
|---|---|---|
| product | poly(ethylene adipate) diol, 1956 g/mol by formula | poly(ethylene-co-butylene adipate) diol, 2004 g/mol by end groups |
| adipic acid | 0.822 kg (11 per chain) | 0.776 kg (butanediol units are heavier) |
| glycol | 0.381 kg ethylene glycol | 0.243 kg ethylene glycol and 0.177 kg butanediol |
| glycol lost | none | 5.26 g |
| heat | 1.2 kWh, an ASSUMED order of magnitude | 0.311 kWh from the duties, without losses |
| power | 0.12 kWh, ASSUMED | 0.025 kWh, ASSUMED drives |

This entry's heat is a lower bound: process duties only, no heater efficiency (in the linked
background), no losses, tank heating or start-ups.

Benchmarks (`benchmarks/polymers.yaml`): the adipic acid per t is compared with the product weighed
in SRC-2's Example II (0.795 t/t in both runs). This entry's 0.776 lies 2.4 % below: its yield
is the balance's, while SRC-2 weighed about 5 % less product than its own balance gives (hold-up and
handling, our reading). SRC-2's polyol also holds more butanediol (1:1 molar), which works the other
way, by about 2.5 %. For the energy no open reference was found: SRC-8 covers aromatic polyols and
gives no gate-to-gate split.

## Core limits hit

- **L-1** No step-growth polymerisation model with water removal: the conversions come from acid
  numbers, not from kinetics, and the times are not checked.
- **L-2** Core sizes no vessel over conversion steps and separators: R-101 is sized by hand.
- **L-3** No property package for the acid, the glycols and the polyester (`property_method` a
  placeholder); constant heat capacities, the polyester's ASSUMED.

## Open inputs

- Plant data: cycle time, glycol loss, energy use, by-products, catalyst practice.
- Kinetics, to replace the assumed split of the 24 h, and calorimetry with a decomposition onset.
- Return of the vacuum condensate; heat recovery.
- The site's cooling-water temperature over the year: above 298.15 K E-103 needs chilled water; the
  leakage air, which sets what passes on to P-101 (D-008).
- The hot-oil high-temperature trip, relief of R-101, foaming (D-010).
- Aromatic (phthalic) and recycled-PET polyols: separate entries.
