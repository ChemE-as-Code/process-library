# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Aluminium sulfate from aluminium hydroxide and sulfuric acid, issue
ChemE-as-Code/process-library#1430, a continuous Tier 2 entry of the library. Concept stage:
design basis, a balanced BFD/PFD solved by core, duties, an equipment list, a reactor-hazard
screen and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA,
datasheets.

**Clean-room build.** The entry is built only from open sources: the UN, US government and patent
documents and the open thermodynamic tables listed below, and the open-source property packages
of core's environment. The encyclopedia chapter the issue names as a pointer was not read, and
nothing from it is used. Starting point (2026-12-10): library `main` at 162248c7 with the core pin
v1.14.0 (067587fa); folder made with `cheme init` and the library template. Templates read:
`acetic-anhydride-1`, `ammonium-sulfate-1` (an acid-base salt plant whose heat of reaction
evaporates water, a balance-output script), `alumina-1` (the hydrate's origin), `silicon-metal-1`
and `propylene-glycol-1` (co-products, benchmarks, shared files).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | UNIDO (1991) Workshop on co-products and by-products of the Bayer alumina production, Budapest, 25 Nov - 6 Dec 1991, UNIDO Open Archive document 20020, https://downloads.unido.org/ot/48/04/4804520/20001-_20020.pdf | section 2.4 (printed pp. 96-102): uses (Table 2.4-1, paper 43 %, water treatment 34 % of Hungarian consumption 1990); three trade grades: iron-free (at least 17 % Al2O3, at most 0.005 % Fe, from hydrate, for paper), crystalline (17 % Al2O3, 0.5 % Fe, from low-iron ores, for water), and the iron-bearing bauxite product (for sewage); Table 2.4-2 Hungarian grades (I: 17.0 % Al2O3, 0.01 % free acid, 0.5 alkalinity, 0.035 % Fe, 0.3 % insolubles) and the MOTIM (Mosonmagyarovar) product (17.0-17.5 % Al2O3, free acid 0.00, alkalinity 0.2-0.4 % as Al2O3, Fe 0.004-0.006 %, insolubles 0.08-0.12 %); 2.4.2.1 the ore route (heat treatment 500-900 degC, 40-60 % acid, continuous digestion in series-connected reactors, counter-current washing of the residue, deironing); 2.4.2.2 the hydrate route (hydrate repulped with water, concentrated acid added in a lead or enamel lined digester, boiled with direct or indirect steam, evaporated to 17-18 % Al2O3, solidified on trays); 2.4.2.3 the MOTIM (Mosonmagyarovar) unit (the heat of reaction suffices to evaporate to the required strength); 2.4.3.1 the acid (93.5-95 %, Fe at most 0.005 %) and the hydrate (adhesive moisture 11-12 %, Al2O3 57.5-58.5 %, Fe 0.013-0.015 %); 2.4.4 other technologies (a rotary reactor at 145-160 degC, a pressure reactor at 170-180 degC for 10-12 min to 20 % Al2O3, spray granulation, Sandvik-type steel belt cooled from below with an 8-12 mm layer, prilling tower); section 4.1.12 case study (printed pp. 300-309): Table 4.1-1 raw materials (hydrate 11-12 % moisture, 57.5-58.5 % Al2O3; bauxite 25 % moisture, 55 % Al2O3; acid 98.0-98.5 %), Table 4.1-2 products (bauxite variant 16 %, hydrate variant 17-18 % Al2O3), Table 4.1-3 hydrate variant, 36 000 t/a, 167.4 t/d in 27 batches of 6.2 t: per batch 1885 kg hydrate, 1686 l acid, 1872 l water, 184 l washing water, 16 kg steam of 0.4 MPa, 0.6 kg NaClO3; Table 4.1-4 specific consumptions per t of 17 % product: 0.304 t hydrate (12 % moisture), 0.501 t acid (98.5 %), 0.332 m3 water, 0.003 t steam, 10 kWh; Table 4.1-5 main equipment (four lead-lined reactors with acid-resistant brick, 7.25 m3; cooling plates; crusher; silos); Figure 4.1-3 (the bauxite variant's flow: roll mills, lined reactors, filters or centrifuges, evaporator, cooling plates, crusher, dust filters) | read (scanned PDF: text layer and page images of printed pp. 96-102 and 300-309, 2026-12-10); UN document, openly downloadable, its fair-use note allows quoting with credit; facts only | D-001 to D-007, D-011, benchmarks |
| SRC-2 | US EPA (2022) Aluminum Sulfate Supply Chain Profile, EPA 817-F-22-011, https://www.epa.gov/system/files/documents/2023-03/Aluminum+Sulfate+Supply+Chain+Profile.pdf | p. 1-2: made from aluminium hydroxide and sulfuric acid, or ground bauxite; the reaction 3 H2SO4 + 2 Al(OH)3 -> Al2(SO4)3 + 6 H2O (Figure 1); liquid alum, the more commonly sold form, made by diluting the solution; the solid by evaporation and crystallisation; uses (water treatment about 45 % of US consumption, paper, dyeing); p. 2-3: US production about 796 M kg (2019), 62 sites (2015) | read (PDF text, 2026-12-10); US government work, facts only | D-001, D-002, D-006, coverage |
| SRC-3 | Hobday, R.W. (Allied Corporation) US 4 332 778 A (1982), Non-evaporative process for the production of aluminum sulfate, https://patents.google.com/patent/US4332778 | background: pure trihydrate digested with acid gives a pure product; crude alum liquors from bauxite or clay hold 6-11 % Al2O3, evaporated to about 17 %; detailed description: 66 Be acid in a standard digester at about 110-125 degC for several hours, insolubles settled; Examples 1-3: liquor of 8.3-11 % Al2O3 with 93.35 % acid and trihydrate at 126-142 degC to products of 17.0-17.6 % Al2O3 | read (Google Patents text, 2026-12-10); patent document, facts only | D-004, D-006 |
| SRC-4 | Garza, F.I., Garza, J.W. and Garza, J.L. (Chameleon Industries) US 10 954 135 B2 (2021), System and method of preparing aluminum sulfate, https://patents.google.com/patent/US10954135B2/en | background: liquid alum conventionally made with virgin 93-98 % acid and aluminium hydroxide, heated, then diluted with water and cooled; description: the reaction starts near 175 degF and is held below about 225 degF by water addition; Table 1: liquid alum 48-49 % dry alum, 8.0-8.4 % Al2O3, specific gravity about 1.33 | read (Google Patents text, first 100 000 characters, 2026-12-10); patent document, facts only | D-006 |
| SRC-5 | Wagman, D.D. et al. (1982) The NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11 Suppl. 2, https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf | Table 29:Al, p. 2-127: Al2O3.3H2O gibbsite, enthalpy of formation -2586.67 kJ/mol, Cp 183.47 J/(mol K); p. 2-129: Al2(SO4)3 crystalline -3440.84 (Cp 259.41), at infinite dilution -3791.0, 6-hydrate -5311.71, 18-hydrate -8878.9 kJ/mol; the H2SO4 (liquid, -813.989) and H2O (liquid, -285.830) values are the tables' well-known standard values | read (page images, 2026-12-10); NIST/AIP publication openly downloadable, single values, facts only | D-004, materials |
| SRC-6 | Hemingway, B.S. and Robie, R.A. (1977) Enthalpies of formation of low albite, gibbsite and NaAlO2; revised values, J. Res. U.S. Geol. Surv. 5, https://www.usgs.gov/publications/enthalpies-formation-low-albite-naalsi3o8-gibbsite-aloh3-and-naalo2-revised-values | the abstract: gibbsite -1293.13 +/- 1.19 kJ/mol | abstract read (2026-12-10); US government work | D-004 (cross-check: half of SRC-5's -2586.67 is -1293.34, 0.02 % apart) |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | CRC standard liquid heat capacity of H2SO4 (138.9 J/(mol K)); water's liquid heat capacity at 343.15 K (75.49) and heat of vaporization at 388.15 K (2216.0 kJ/kg); IAPWS-95 steam at 400 kPa(a) (saturation 416.76 K, 2632.9 kJ/kg over water at 298.15 K); no formation enthalpy or heat capacity for Al(OH)3 or Al2(SO4)3 in the packages | queried 2026-12-10; single values with the package named (library ADR 0037); the underlying works were not read here | materials, scripts/balance.py |
| SRC-8 | PubChem (NCBI) compound records CID 10176082 (aluminum hydroxide) and CID 24850 (aluminum sulfate) | formula, InChIKey, CAS | read (PUG REST, 2026-12-10); public domain | registry, materials |
| SRC-9 | processes/sulfuric-acid-1 and alumina-1 (this library) | sulfuric-acid-1's 98.5 wt% acid at 313.15 K; alumina-1 crystallises gibbsite and calcines all of it (no hydrate product) | library, internal | D-003, D-010 |

## D-001 Route, products and boundary (2026-12-10)

Decided: **aluminium hydroxide (Bayer hydrate) digested with 98.5 wt% sulfuric acid**, the hydrate
route (SRC-1 2.4.2.2, SRC-2), making two products from one melt: **solid iron-free aluminium
sulfate** ("dry alum", 17.5 wt% Al2O3) and **liquid alum** (8.3 wt% Al2O3). The boundary is the
plant gate: hydrate, acid and process water in; live steam, power and cooling water from the site;
the two products to storage. The plant has no waste stream: the hydrate route leaves no residue
and needs no iron removal (SRC-1 2.4.2.2).

Reason: the hydrate route is the one the issue's feeds point to (sulfuric-acid-1, and the Bayer
gibbsite of alumina-1), the one with an open plant inventory (SRC-1 Table 4.1-4), and the route of
the iron-free grade the paper industry asks for (SRC-1 2.4.1). Liquid alum is the form most sold in
the United States (SRC-2), solid alum the form of the open plant data, so both are made.

Rejected: **bauxite or clay digestion** (SRC-1 2.4.2.1; SRC-3's background), which gives an
iron-bearing product and needs grinding, often calcination, settling and counter-current washing
of an insoluble residue and sometimes deironing. SRC-1's case study gives its specific
consumptions too (Table 4.1-4, a 16 % product), but they do not close: the acid row (0.470 t
of 98.5 %) is the stoichiometric need of 0.16 t of Al2O3, while the bauxite row (0.285 t at 25 %
moisture and 55 % Al2O3, Table 4.1-1) carries only 0.118 t of it (our arithmetic), and no open
source gives the route's residue, extraction or washing; it stays a variant (coverage.yaml `bauxite-clay`). Not covered either: the
pressure process of SRC-1 2.4.4 (170-180 degC) and the non-evaporative process of SRC-3.

## D-002 Capacity, operation and the split between the forms (2026-12-10)

Decided: **36 000 t/a of solid product** (4.5 t/h), the capacity of SRC-1's case study, and
**72 000 t/a of liquid alum** (9.0 t/h), ASSUMED so that about half of the alumina (787 and 747
kg/h of Al2O3) goes to each form; **8000 h/a**, ASSUMED; **continuous** digestion in two stirred
digesters in series, ASSUMED. SRC-1's plant ran 27 batches a day in 5160 h/a; continuous digestion
in series-connected reactors is the practice SRC-1 names for the ore route (2.4.2.1), and a
continuous belt for the solid (2.4.4). A batch train would need a recipe (library ADR 0035) whose
cycle no open source gives. The US had 62 sites making about 0.8 Mt in 2019 (SRC-2), about 13 kt/a
per site on average, so 108 kt/a of products is a large plant.

## D-003 Feeds (2026-12-10)

Decided: the hydrate as **88 wt% Al(OH)3 and 12 wt% water** (SRC-1: 11-12 % adhesive moisture,
57.5-58.5 % Al2O3; 88 % Al(OH)3 holds 57.5 % Al2O3), its trace iron (0.013-0.015 %) left out; the
acid as sulfuric-acid-1's **98.5 wt%** product at 313 K (SRC-1 Table 4.1-1: 98.0-98.5 %); the feed
ratios of **SRC-1 Table 4.1-4**: 1.648 kg of acid and 1.102 kg of water (0.332 m3 of water and the
0.003 t of live steam's condensate) per kg of hydrate, held by the design specification `rate`'s
`with`. The 184 l of washing water per batch (Table 4.1-3) are inside Table 4.1-4's 0.332 m3 and
go into the digesters in the model. The 0.6 kg of sodium chlorate per 6.2 t batch (Table 4.1-3, an
oxidant, presumably for the iron; about 0.1 g per kg) is left out (lca/lca.yaml cutoff). The acid
comes from sulfuric-acid-1; the hydrate has no library producer (D-010).

## D-004 Reaction, conversion and heat (2026-12-10)

Decided: one reaction, **2 Al(OH)3 + 3 H2SO4 -> Al2(SO4)3 + 6 H2O** (SRC-2), as a conversion
step with the **acid as the limiting reagent, converted completely**: SRC-1's ratios put the
hydrate in a 2.2 % excess (1.467 mol of acid per mol of Al(OH)3 against 1.5), and the MOTIM (Mosonmagyarovar) product holds
no free acid and 0.2-0.4 % alkalinity as Al2O3 (Table 2.4-2). The model's product holds 0.38 % of
its Al2O3 as unreacted hydrate, inside that range. In the plant this alumina is partly dissolved
as basic sulfate; the inventory basis has no basic sulfates (L-1).

Digestion at **388.15 K** (115 degC), at the boil at atmospheric pressure, ASSUMED. No open source
read gives the temperature of a hydrate digestion; SRC-3's 110-125 degC is for crude liquors from
bauxite or clay and serves only as an analogue; SRC-4 keeps its (more dilute) liquid alum reaction
below about 380 K.

Heat of reaction: **-374.56 kJ per mol of Al2(SO4)3** at 298.15 K to the crystalline 14-hydrate,
from SRC-5's formation enthalpies (gibbsite, liquid acid and water) with the 14-hydrate
interpolated linearly in its water between the 6- and the 18-hydrate (-7689.84 kJ/mol, ASSUMED:
the tables have no 14-hydrate; the 6- to 18-hydrate step is -297.27 kJ per water, so each water
of crystallization adds 11.4 kJ/mol over liquid water). The melt is about Al2(SO4)3.13.9H2O, the
nominal 14-hydrate. For comparison, the same reaction gives -127.2 kJ/mol to the anhydrous salt
and -477.3 kJ/mol to the salt at infinite dilution (SRC-5). Core's conversion-step duty on the
liquid basis takes this heat with the heat capacities of process/materials.yaml.

## D-005 The water the heat of reaction boils off (2026-12-10)

Decided: **0.140 t of water per t of melt** leaves the digesters as vapour: SRC-1 Table 4.1-4's
inputs (0.304 + 0.501 + 0.332 + 0.003 = 1.140 t) give 1 t of 17 % product, so 0.140 t leaves, and
SRC-1 2.4.2.3 says the heat of reaction suffices to evaporate to the required strength. D101
sends 24.987 % of the water at the digester outlet to the vapour (scripts/balance.py prints the
share). The melt then has 17.485 wt% Al2O3 (17.10 % water-soluble), inside SRC-1's 17-18 %. The
vapour is condensed on cooling water (E-201) and all of it reused to dilute liquid alum, ASSUMED
free of acid (L-3).

Energy check (scripts/balance.py): the digesters' heat of reaction is 1531 kW; core's duty Q01,
965 kW, is what is left of it at 388.15 K after warming the feed from 305 to 388 K. Q01 less the
evaporation (756 kW at 2216 kJ/kg) leaves **209 kW, 13.6 % of the heat of reaction** (209/1531), 51 kJ
per mol of Al2(SO4)3 or 86 kJ/kg of melt. On the liquid basis the melt is counted like the
crystalline hydrate; the rest is the enthalpy the hot melt carries above that (its enthalpy of
melting) and the digesters' heat losses, which no open source read gives (L-2). The model hands
it with the melt to the cooling belt (Q02) and the liquid alum cooler (Q03), so it ends in cooling
water. That 86 kJ/kg is of the size of a salt hydrate's heat of fusion, and the balance is
consistent with SRC-1's statement that no steam is needed: the live steam is 1.3 % of the heat.

## D-006 Products: solidification and liquid alum (2026-12-10)

Decided:
- **Solid**: the melt is spread on a **steel belt cooled from below by cooling water** (SRC-1
  2.4.4, the Sandvik type), leaves it at 313 K (ASSUMED), is crushed and screened (SRC-1 Table
  4.1-5: crusher, silos; three grain fractions in 2.4.2.3); the crusher's dust is filtered and
  returned, ASSUMED without loss (Figure 4.1-3 shows dust filters). Product: 17.485 wt% Al2O3, no
  free acid, iron not modelled: the hydrate's 0.013-0.015 % Fe gives about 0.004 % in the
  product, the acid at its limit of 0.005 % (SRC-1 2.4.3.1) up to 0.0025 % more, against the
  iron-free grade's 0.005 % (SRC-1 2.4.1) and the MOTIM (Mosonmagyarovar) product's 0.004-0.006 % (our
  arithmetic; open item).
- **Liquid**: the rest of the melt is diluted in a stirred tank with the condensate and process
  water to **8.3 wt% Al2O3** (SRC-4 Table 1: 8.0-8.4 %), cooled to 308 K (ASSUMED) and stored.
  The melt carries 2.19 % of its alumina as unreacted hydrate; diluted, that would be 0.18 wt%
  of free Al2O3 as suspended solid, outside SRC-4 Table 1 (insolubles below 0.02 %). It is
  therefore **dissolved with an acid trim** in the same tank (R401, reaction TRIM): 98.5 wt% acid
  dosed at 1.501 mol per mol of the hydrate (design specification `trim`; the 0.07 % margin keeps
  the hydrate the key), 48 kg/h or 5.3 g per kg of liquid alum, ASSUMED complete in the hot
  (332 K), dilute, acidic liquor; its heat (17 kW, core's duty Q07) goes to E-401. The liquid
  alum then holds all its Al2O3 dissolved, about 5 ppm of free acid, 48 % as the 14-hydrate and
  49 water per Al2(SO4)3; the design specification `dilution` targets 0.27851 kg Al2(SO4)3 per
  kg. A clarifier or filter was rejected: it would leave a wet hydrate cake to recycle or dispose
  of, while the trim leaves no stream. SRC-4's background describes the same sequence (react,
  dilute, cool); SRC-2 says liquid alum is made by diluting the prepared solution.
- **Why one boiling melt for both forms.** The liquid alum's share of the melt is first boiled to
  17.5 % Al2O3 and then diluted again, so its part of the condenser duty (about 0.41 of the 0.85
  MW) looks wasted; reacting it dilute, as SRC-4 does, would keep that water in the liquor. The
  cooling water load is nearly the same either way: all the heat of reaction ends in cooling water
  (in SRC-4 by water addition and cooling instead of condensation). One digester train with
  SRC-1's sourced ratios and evaporation serves both forms; a separate dilute reactor would need
  ratios and a temperature that no open source read gives. Open item: a dedicated dilute train if
  liquid alum dominated.

## D-007 Utilities and duties (2026-12-10)

Decided (scripts/balance.py, on the liquid basis of process/materials.yaml):

| stream | what | kW | basis |
|---|---|---|---|
| Q00 | live steam 400 kPa(a) into the repulper | 19.3 | SRC-1 Table 4.1-4: 0.003 t per t of melt, over water at 298.15 K (IAPWS-95) |
| Q01 | the digesters' heat of reaction (1531 kW) net of warming the feed from 305 to 388 K | 965.0 | core's conversion-step duty (D-004) |
| Q02, Q03 | the melt's heat above the crystalline hydrate, to the belt and the liquid alum cooler | 107.2, 101.8 | D-005, by the melt each takes |
| Q04 | vapour condenser E-201 to cooling water | 848.9 | 1228 kg/h condensed at 388.15 K and cooled to 323.15 K |
| Q05 | cooling belt CB-301 to cooling water | 313.7 | 4500 kg/h from 388.15 to 313.15 K plus Q02 |
| Q06 | liquid alum cooler E-401 to cooling water | 309.0 | 9000 kg/h from 331.73 K (adiabatic mixing) to 308.15 K plus Q03 and Q07 |
| Q07 | heat of the acid trim R401 to E-401 | 16.6 | core's conversion-step duty (D-006) |
| P1 | agitators and pumps | 43.9 | 5 kWh per t of melt: half of SRC-1's 10 kWh/t, ASSUMED |
| P2 | belt drive, crusher, screens, elevators, dust filter fan | 22.5 | 5 kWh per t of solid: the other half |

Cooling water 298/308 K, ASSUMED. The live steam's use (warming the slurry, start-up) is
ASSUMED: SRC-1 gives only the amount; its condensate is counted in the process water. The plant's
energy balance closes by construction (the residual of D-005 is assigned to the melt); the heat of
dilution of the melt to liquid alum is left out (L-2). Per kg of solid product before allocation:
0.0043 kWh of steam, 0.0148 kWh of electricity, 0.327 kWh to cooling water.

## D-008 Model structure (2026-12-10)

Four blocks (digestion, vapour condensing, solid, liquid alum) and eleven steps. M102 joins the
slurry and the acid before R101, a model junction, so that the reactor has one inlet for core's
hazard screen. D101 is a component separator standing for the digesters' vapour space. SP201
splits the melt between the forms; R401 is the liquid alum's acid trim; four design
specifications (`rate`, `liquid`, `dilution`, `trim`) are solved by `cheme process propagate
--fill`, no tear. The temperatures of S03, S14, S16 and S17 and
the duties core does not derive come from scripts/balance.py, which follows the library's
balance-output contract (ADR 0027).

## D-009 Hazards at concept level (2026-12-10)

- **Concentrated sulfuric acid** (98.5 wt%): corrosive, violent heat of dilution with water; the
  acid is dosed into the hydrate slurry, never water into acid.
- **Boiling exothermic digestion.** `cheme process reactor-hazards` (screening values only):
  feed at 305.4 K, adiabatic temperature rise 241.5 K, MTSR 546.9 K against an MTT of 388.15 K,
  the boiling point (hazard.mtt): **warning cheme.reactor-hazard-mtsr**. The screen counts no
  evaporation; in the plant the digesters run at the boil, vented through the condenser, and the
  water boils off before the melt can heat further (a tempered system), as long as the vent and
  its line are open and sized for the boil-up of the whole heat of reaction (about 2.5 t/h of
  steam if the full 1.53 MW went to boiling). The hazards are foaming and boil-over when acid
  meets the slurry too fast, and a blocked vent. Measures for basic engineering: acid dosing
  limited by the digester temperature and level, a vent sized for the full boil-up, no
  dosing into a cold, unstirred charge (accumulation), relief. SRC-4 controls its liquid alum
  reaction by water addition below about 380 K. No TD24: no decomposition data were found in the
  open sources read; never estimated.
- **Acid trim R401** (liquid alum): the same screen gives an adiabatic rise of 2.1 K (MTSR 333.8 K
  against an MTT of 373 K, the dilute liquor's boiling point, ASSUMED): no finding.
- **Hot melt** (388 K) on the belt and in the lines: burns; lines traced and drained.
- **Dust** of hydrate and of the crushed product: nuisance dust; the crusher's dust filter.
Open items: HAZOP, relief and vent sizing, materials (lead or acid-proof brick linings, SRC-1).

## D-010 LCI (2026-12-10)

Preliminary gate-to-gate inventory per kg of solid product (lca/lca.yaml): the sulfuric acid
linked to sulfuric-acid-1 (lca/mappings.yaml), the live steam as heat, electricity, cooling water
and process water through the shared lci/mappings.yaml. **The aluminium hydroxide is a gap**: no
library entry makes it (alumina-1 calcines its gibbsite and sells none, SRC-9), and no estimate
proxy fits (calcined alumina is made from the hydrate, not the reverse); a correct gap is better
than a doubtful link (library ADR 0026). A hydrate dataset from alumina-1 (the Bayer process up to
the hydrate filter) would close it (open item). Cut off: sodium chlorate (0.01 % of the mass) and
the hydrate's iron; not estimated: acid mist in the vapour, crusher dust past the filter,
fugitive and tank emissions (no open emission factor found).

## D-011 Allocation between the solid and the liquid alum (2026-12-10)

Decided: **shares by Al2O3 content**, 0.51298 to the solid and 0.48702 to the liquid alum
(786.8 and 747.0 kg/h of Al2O3). Both are the same salt from one melt; they differ in the water
they carry, and both are dosed and traded by their alumina or dry alum content (SRC-2, SRC-4:
liquid alum stated as dry alum and Al2O3). Mass allocation would give each kg of liquid alum the
burden of a kg of solid with twice its alumina; exergy and energy would follow the water. No open,
dated prices of the two grades were sourced (SRC-1 Table 4.1-8 gives 1991 sales prices of 217 and
325 USD/t for the bauxite and the hydrate product, not for liquid alum), so the WBCSD price test
cannot be applied. Applied, it would likely give mass allocation: per kg the two forms should be
priced roughly in proportion to their alumina, a ratio near 2, below the rule's 5 (our estimate,
not a sourced price). Recorded as a deviation in lca/lca.yaml.

## Limits of the model

- **L-1 Inventory basis, no speciation.** The liquors are aluminium sulfate, unreacted hydrate and
  water; no basic sulfates, hydrolysis, ions or iron. No property package of core covers these
  salt melts and solutions, so no phase equilibrium, solubility or boiling point is calculated:
  the digester temperature and the water boiled off are set from the sources (D-004, D-005).
- **L-2 Heat.** The heat of reaction rests on an interpolated 14-hydrate (D-004); the melt's
  enthalpy above the crystalline hydrate (13.6 % of the heat) is a residual, not a property; the
  heat of dilution of the melt to liquid alum (exothermic: up to about 100 kJ per mol of
  Al2(SO4)3 at infinite dilution by SRC-5, less at 8.3 % Al2O3) is left out, so Q06 is a lower
  estimate. Heat capacities are constants (materials.yaml); the hydrate's water counts as liquid
  water.
- **L-3 Vapour and dust.** The digester vapour is taken as clean water; acid mist and a vent of
  non-condensables are not modelled. The crusher's dust is returned without loss.

## ASSUMED values

1. 72 kt/a of liquid alum beside UNIDO's 36 kt/a of solid; 8000 h/a; continuous operation (D-002).
2. Hydrate as 88/12 wt% Al(OH)3/water, iron left out (D-003).
3. Acid at 313.15 K from sulfuric-acid-1 (D-003); the liquid alum's acid trim at 1.501 mol per mol of hydrate, complete (D-006).
4. Sodium chlorate left out (D-003, cutoff).
5. Digesters at 388.15 K and atmospheric pressure (D-004).
6. The 14-hydrate's formation enthalpy interpolated between the 6- and 18-hydrates (D-004).
7. Water vapour taken as clean and all reused for liquid alum (D-005).
8. Condensate at 323.15 K (D-005).
9. Solid product off the belt at 313.15 K; no dust loss (D-006).
10. Liquid alum cooled to 308.15 K (D-006).
11. The live steam's use as start-up and slurry heat (D-007).
12. The power split, 5 + 5 kWh/t (D-007).
13. Cooling water 298/308 K (D-007).
14. The melt's residual heat assigned to the belt and the liquid alum cooler by melt mass (D-005).
15. Pressures of the pumped streams (300 and 200 kPa(a)).
16. 20 a service life (lca/lca.yaml).

## Open items

- Aluminium hydroxide producer for the LCI (D-010): a hydrate dataset from alumina-1.
- Iron: the product's 0.004-0.007 % Fe from the hydrate and the acid against the iron-free grade's
  0.005 % (D-006); the role and amount of the sodium chlorate (D-003).
- The melt's enthalpy of melting and the heat of dilution to liquid alum (L-2), to check the 13.6 %
  residual and Q06.
- Acid dosing control, vent and relief sizing, HAZOP, linings (D-009); control loops are not
  defined (process/narrative.md `unresolved`).
- Open prices of the two grades for the allocation test (D-011); a world production figure
  (coverage.yaml).
- The bauxite and clay variant (D-001).
