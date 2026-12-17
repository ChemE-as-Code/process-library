# Design decisions

Oxalic acid dihydrate, library issue ChemE-as-Code/process-library#1618. Concept stage: route and
boundary, design basis, a PFD whose material balance is solved by `cheme process propagate`
(design specifications and one tear stream), the energy terms core cannot model in
`scripts/balance.py`, closed mass, component and element balances, preliminary gate-to-gate LCI.
One entry per decision: what was decided, why, what was rejected, what it assumes. The numbers
live in the YAML files (`process/*.yaml`, `lca/lca.yaml`) and `scripts/balance.py`; this file
keeps the reasons. Run of 2026-12-17.

**Open sources only.** Everything here comes from patents read on Google Patents, a Japanese
government inventory report, PubChem, the open `chemicals`/`thermo` packages and the library's
own entries. No encyclopedia (Ullmann's, Kirk-Othmer), no licensed database and no value from a
non-public source was used. Facts are restated in our own words; no table, figure or text is
copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Yonemitsu, E. et al. (Mitsubishi Edogawa Kagaku), US 3,678,107 A (1972), process for the production of oxalic acid, https://patents.google.com/patent/US3678107A/en | claims; Examples 4, 5 and 7 (Google Patents prints no column numbers) | full text | glycol oxidised by nitric acid in sulfuric acid with oxygen; Example 4: liquor 36.5 / 23.4 / 40.1 wt% H2SO4 / HNO3 / H2O, 80 C, 4 kg/cm2 gauge, 91.1 % yield, about 6 % of the carbon to CO2; Example 5: 94.4 % at 10 kg/cm2 gauge; Example 7: recycled mother liquor 37.5 wt% H2SO4, 24.0 wt% HNO3, 3.0 wt% oxalic acid; water 20 to 50 wt% in the claims; crystallisation by cooling, separation by filtration or centrifuge, mother liquor recycled with small make-ups (D-001, D-004, D-006) |
| SRC-2 | Mitsubishi Edogawa Kagaku, US 3,691,232 A (1972), process for producing oxalic acid, https://patents.google.com/patent/US3691232A/en | claims; Example 2 | full text | at least 3 mol nitric acid per mol glycol; 60 to 100 C; no metal catalyst needed; continuous Example 2: 3.1 h residence, 80 % yield in one vessel and 92 % with two vessels in series; NO absorbed in the filtration mother liquor (D-004, D-005) |
| SRC-3 | Ministry of the Environment, Japan: National GHG Inventory methodology, category 2.B.4.c (glyoxylic acid production, N2O), https://www.env.go.jp/content/000429700.pdf | section on 2.B.4.c | read | a country-specific emission factor of 99 kg N2O per t of product, from measured off-gas concentrations (Tier 3), for the nitric acid oxidation of glyoxal / glyoxylic acid; used as an analogue for the N2O (D-005) |
| SRC-4 | the library's entries ethylene-glycol-1, nitric-acid-1, sulfuric-acid-1, asu-1 | their `process/flowsheet.yaml` product streams | used | feed compositions and conditions (D-002) |
| SRC-5 | PubChem, oxalic acid (CID 971) and its dihydrate | compound pages | read | formula, dihydrate CAS 6153-56-6, melting point of the dihydrate about 101 C, hazards (D-006, D-011) |
| SRC-6 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors, MIT), Python API | formation enthalpies, heat capacities, heats of vaporization and of fusion | used | reactions.yaml, materials.yaml, scripts/balance.py (D-009) |
| SRC-7 | ChemE-as-Code/process-library#1618 | issue text | read | product, consumers (oxalyl-chloride-1, tris-1) |

An IPCC guidance page on N2O from glyoxal / glyoxylic acid production was refused to the
automated reader (HTTP 403) and is not cited; no value of it is used.

## D-001 Route and boundary (2026-12-17)
Decision: oxalic acid from ethylene glycol oxidised by nitric acid in a circulating sulfuric /
nitric acid liquor under oxygen, which regenerates the nitric acid in the liquor and in an
off-gas absorber (the Mitsubishi Edogawa process of SRC-1 and SRC-2); the dihydrate is
crystallised by cooling, centrifuged, washed and dried. Boundary: glycol, 60 wt% nitric acid,
98.5 wt% sulfuric acid, gaseous oxygen and demineralised water in; dried dihydrate, tail gas,
mother liquor purge, process condensate and dryer vent out; LP steam, cooling water and power as
terminals.
Reason: it is the route with the best open support (two patents with continuous and recycle
examples, operating conditions and yields), every feed is a library entry (ethylene-glycol-1,
nitric-acid-1, sulfuric-acid-1, asu-1), and oxygen is the net oxidant, so the nitric acid is a
carrier rather than a consumable.
Rejected: nitric acid oxidation of carbohydrates (sugar, starch): the feed is undefined, the open
examples read give lower yields and the library has no glucose or starch producer; the CO /
dialkyl oxalate route (carbonylation then hydrolysis): no library producer of dimethyl oxalate
and no open process data read; sodium formate fusion: no open data read.
Assumes: the patents' laboratory and pilot results scale to a continuous plant (I-03).

## D-002 Feeds and their producers (2026-12-17)
- Ethylene glycol: ethylene-glycol-1's product (99.83 mol% MEG, 0.14 mol% water, 350 ppm(mol)
  DEG), 313 K, 300 kPa(a). The diethylene glycol is counted as glycol in the flowsheet's component
  list (ASSUMED; it would be oxidised too).
- Nitric acid: nitric-acid-1's product, 60 wt%, 313 K, 500 kPa(a).
- Sulfuric acid: sulfuric-acid-1's product, 98.5 wt%, 313 K, 300 kPa(a).
- Oxygen: asu-1's gaseous oxygen (99.71 mol% O2, 0.29 mol% Ar), 31 bar(a), 313 K, let down to the
  reactor.
- Demineralised water for the cake wash (site utility).

## D-003 Capacity (2026-12-17)
Decision: 10 kt/a of dihydrate in 8000 h/a, 1250 kg/h. ASSUMED.
Reason: no open plant capacity was read; the size is a modest single train for a speciality
acid. The design specification SP-RATE sets the glycol feed for this rate.
Rejected: a larger train (no source).

## D-004 Reaction conditions, yield and stoichiometry (2026-12-17)
Decision: one oxidation reactor R-101 at 353 K and 493.6 kPa(a) (SRC-1 Example 4: 80 C, 4 kg/cm2
gauge), liquid residence 3.1 h (SRC-2 Example 2); 4 mol HNO3 per mol glycol in the reactor feed
(design specification SP-NIT, ASSUMED above SRC-2's minimum of 3). Of the glycol, 91.1 % goes to
oxalic acid (SRC-1 Example 4) and 8.9 % burns to CO2 (the example measures about 6 %; the rest
of the loss is not accounted for there and is counted as CO2, ASSUMED). Reactions
(process/reactions.yaml):
- OXN: 3 C2H6O2 + 8 HNO3 -> 3 C2H2O4 + 8 NO + 10 H2O
- OXN2O: C2H6O2 + 2 HNO3 -> C2H2O4 + N2O + 3 H2O (the share that forms N2O, D-005)
- BURN: 3 C2H6O2 + 10 HNO3 -> 6 CO2 + 10 NO + 14 H2O
The split 0.7271 / 0.1839 between OXN and OXN2O follows from the N2O target of D-005; their sum is
the 91.1 % yield.
Reason: the example gives the combination of conditions with a stated yield; the higher pressure
of Example 5 (94.4 %) and the two-vessel 92 % of SRC-2 show the range.
Rejected: Example 5's 10 kg/cm2 gauge (no other data at that pressure).
Assumes: the yield of one laboratory example holds at scale with recycled mother liquor (I-03);
no glycolic or glyoxylic acid intermediates leave the reactor.

## D-005 Nitrogen chemistry: NO regeneration and N2O (2026-12-17)
Decision: NO is re-oxidised and absorbed as nitric acid (REG / ABS: 4 NO + 3 O2 + 2 H2O ->
4 HNO3): 95 % in the reactor liquor (R102) and 96 % of the remaining NO in the absorber C-201
(R201) fed with the concentrated mother liquor. Both ASSUMED. Oxygen 10 % above consumption
(design specification SP-OXY on the tail gas's oxygen, ASSUMED). N2O is not re-oxidised and
leaves with the tail gas: 99 kg per t of anhydrous oxalic acid (88.3 kg/h), the measured
country-specific factor of SRC-3 for the nitric acid oxidation of glyoxylic acid to oxalic acid
in Japan, used here as an analogue (ASSUMED). The tail gas holds no nitrogen (pure-oxygen
oxidant), so no N2 is formed in the model. No N2O abatement in the base case.
Reason: the patents state that NO is absorbed in the liquor (SRC-2) but give neither an
absorption efficiency nor any N2O figure; the only open, measured N2O factor found for a nitric
acid oxidation to an organic acid of this kind is SRC-3. The N2O dominates the carbon footprint
(D-010), so it is stated openly rather than left out.
Rejected: zero N2O (not credible for a nitric acid oxidation); the adipic acid factor of the
IPCC guidance (a different substrate, not read here); a catalytic or thermal N2O abatement (no
open data for this plant; the obvious first improvement, I-02).
Assumes: the N2O per t of product of a glyoxal / glyoxylic acid oxidation applies to glycol
oxidation (I-02); NO2 is not modelled separately (NO stands for NOx).

## D-006 Crystallisation, wash, drying and product (2026-12-17)
Decision: the reactor liquor is cooled to 313 K in K-301 (ASSUMED; SRC-1 gives no temperature)
and the dihydrate centrifuged. The mother liquor is held at SRC-1 Example 7's composition (37.5
wt% H2SO4 by design specification SP-SUL; 24.0 wt% HNO3 and 3.0 wt% oxalic acid met by the
hand-set separator fractions). The cake carries 0.8 % of the liquor (ASSUMED). The wash W301 uses
0.55 kg water per kg glycol (ASSUMED), removes 99 % of the adhering acids and dissolves 3 % of the
oxalic acid; the filtrate returns to the reactor. The dryer D-401 dries with warm air at 323 K,
below the dihydrate's melting point of about 101 C (SRC-5), to 0.1 wt% free water (ASSUMED). The
product is modelled as oxalic acid plus water at the dihydrate's ratio (2.006 mol/mol): 71.34
wt% anhydrous acid, about 240 ppm H2SO4.
Reason: SRC-1 crystallises by cooling and recycles the liquor but describes no wash or drying; a
saleable technical grade needs both.
Rejected: selling the wet cake; drying above 101 C (the hydrate would melt and lose water).
Assumes: the solubility of oxalic acid in the liquor at 313 K is that of Example 7's 3 wt% (I-07).

## D-007 Mother liquor concentration (2026-12-17)
Decision: water enters with the 60 wt% nitric acid and the wash, and the reaction makes more than
the hydrate takes, so the recycled liquor passes a vacuum concentrator E-301 (15 kPa(a), top at
water's saturation 327 K) with a short rectifying section, reflux 1.0 (mol per mol distillate,
ASSUMED); the condensate carries 0.5 wt% HNO3 (ASSUMED) to effluent treatment.
Reason: neither patent describes how the water balance is closed. A concentrator is the plain
choice; the vacuum keeps the oxalic acid and the liquor cool.
Rejected: concentrating the reactor feed instead (more nitric acid in the vapour); buying
stronger nitric acid (nitric-acid-1 makes 60 wt%).
Assumes: the volatility of nitric acid over the sulfuric acid liquor allows 0.5 wt% in the
condensate at reflux 1.0; not checked with a VLE model (I-01).

## D-008 Purge (2026-12-17)
Decision: 1 % of the mother liquor (100 kg/h) is purged to neutralisation outside the boundary
(ASSUMED), to hold soluble impurities (metal corrosion products, organic by-products) down.
Reason: SRC-1 recycles the liquor with small make-ups and gives no purge rate; any long-run loop
needs one.
Assumes: neutralisation (lime, gypsum) is outside the boundary and not counted (I-06).

## D-009 Energy basis (2026-12-17)
Decision: propagate writes the duties of the conversion steps R101, R102 and R201 (Q1 to Q3, to
cooling water) on the liquid basis from formation enthalpies (SRC-6, core ADR 0059). Every other
duty and power is in `scripts/balance.py` on constant liquid heat capacities from 298.15 K, the
heat of vaporization of water and nitric acid at 298.15 K and ideal-gas permanent gases:
crystalliser Q4, concentrator steam Q5 and condenser Q6, dryer steam Q7 (efficiency 0.65,
ASSUMED), powers P1 to P4. The heat of fusion of oxalic acid (21.2 kJ/mol, SRC-6) stands in for
the heat of crystallisation and hydration (ASSUMED). Heats of solution and dilution of the acids
are not counted. LP steam 450 kPa(a), cooling water 298 / 308 K (ASSUMED). Powers (ASSUMED, no
open source): agitation 1 kW per m3 of liquor at 3.1 h residence and 1400 kg/m3, liquor pumps
400 kPa at efficiency 0.70, centrifuge and crystalliser circulation 30 kW, vacuum pump 15 kW,
dryer fan and solids handling 15 kW, drives 0.95.
Reason: no property package of core covers concentrated sulfuric / nitric acid liquors with a
crystallising solid; a constant-heat-capacity balance is the honest level for a concept.
Assumes: all of the steam (0.80 kWh/kg) and power (0.073 kWh/kg) rest on these assumptions; the
heats of solution and dilution, of the order of the duties at stake, are open (I-04).

## D-010 Preliminary LCI (2026-12-17)
Decision: `lca/lca.yaml` is a gate-to-gate foreground inventory per kg of dihydrate (`cheme
assess lca --write`). In the Atlas the glycol links ethylene-glycol-1 (product:MEG), the nitric
acid nitric-acid-1 (product:ACID, per kg of 60 wt% solution), the sulfuric acid sulfuric-acid-1,
the oxygen asu-1 (product:GOXP); the steam is counted as heat, the wash water as deionised water,
the purge and the condensate as wastewater by mass. One product, no allocation. The
gate-to-gate screening footprint is about 19 kg CO2-eq per kg, 99.6 % of it from the N2O of
D-005; the Atlas build with the open background gives about 21 kg CO2-eq per kg cradle to gate
(IPCC AR6 GWP100, build of 2026-12-17). Exclusions are listed in lca.yaml (fugitive losses, tank
breathing, dust); the neutralisation of the purge is outside the boundary (D-008).
Assumes: NO is reported as NO (characterised only where the profile covers it); the oxalic acid
in the purge and condensate is not characterised.

## D-011 Hazardous substances (2026-12-17)
Hot nitric / sulfuric acid liquor under oxygen with an organic feed: an oxidiser-fuel and runaway
hazard; the glycol is dosed into an excess of acid, never acid into glycol, and the reactor
cooling must exceed the oxidation heat. NOx (toxic) and N2O in the off-gas. Concentrated sulfuric
and nitric acids are corrosive; oxalic acid and its dihydrate are harmful if swallowed or in
contact with skin and cause serious eye damage (SRC-5). Classification codes to be taken from
ECHA at the next stage; no HAZOP at the concept stage.

## D-012 Balance and key figures (2026-12-17)
Closed mass balance per block and step and the element balances of the reactions (`cheme process
streams`, `cheme validate`). Per kg of dihydrate: glycol 0.542 kg (stoichiometric floor 0.492),
60 wt% nitric acid 0.377 kg, sulfuric acid 0.031 kg, oxygen 0.521 kg, wash water 0.298 kg; N2O
70.6 g, CO2 68.4 g; LP steam 0.80 kWh, power 0.073 kWh, cooling water 3.09 kWh. Mother liquor
circulation about 10 t/h. `scripts/balance.py` is checked by CI (ADR 0027).

## D-013 Family and benchmarks (2026-12-17)
Family oxygenates. Four KPIs in benchmarks/oxygenates.yaml: the specific glycol consumption has
an open reference (SRC-2's continuous Example 2: 80 % and 92 % yield give 0.615 and 0.535 kg
glycol per kg dihydrate; this entry's 0.542 kg lies inside); the specific N2O, nitric acid and
steam are `no_open_reference` (SRC-3's factor is this dataset's own basis and another
technology, not an independent check; the patents give no nitric acid or steam consumption).

## D-014 Consumer links (2026-12-17)
oxalyl-chloride-1 (feed:OXAF) and tris-1 (consumable:oxalic-acid) count anhydrous oxalic acid;
their mappings link this dataset with `content:` (ADR 0043) at the product's OXA mass fraction
0.713419, so that 1 kg of their anhydrous acid draws 1.402 kg of dihydrate.

## Calculated and ASSUMED (summary)
Stream values of the design case: 44 calculated by propagate (flows, compositions of every
internal stream, Q1 to Q3), 4 given (reactor temperature and pressure, SRC-1), the rest assumed
(feed and outlet conditions, the 11 values of scripts/balance.py on assumed parameters). Of the
energy streams (about 4.9 MW in all), Q1 to Q3 (2.74 MW of cooling) are calculated from
formation enthalpies on assumed conversions; the remaining 2.2 MW, including all steam and power,
rest on the assumed parameters of D-009.
- 10 kt/a, 8000 h/a (D-003).
- 4 mol HNO3 per mol glycol; 8.9 % of the glycol to CO2 (2.9 points of it unaccounted in the
  source) (D-004).
- NO re-oxidation 95 % in the reactor and 96 % in the absorber; 10 % oxygen excess; N2O 99 kg/t
  as an analogue (D-005).
- Crystallisation at 313 K; 0.8 % adhering liquor; wash 0.55 kg/kg glycol with 99 % acid removal
  and 3 % oxalic acid dissolved; dryer at 323 K to 0.1 % free water (D-006).
- Concentrator at 15 kPa(a), reflux 1.0, 0.5 wt% HNO3 in the condensate (D-007).
- 1 % purge (D-008).
- Energy basis, utility levels, powers, dryer efficiency, heat of fusion as a stand-in (D-009).
- Feed and product temperatures and pressures (design-basis.yaml).

## Open items
- I-01: the water removal (D-007): the nitric acid's volatility over the sulfuric acid liquor is
  not modelled; a VLE model of H2SO4-HNO3-H2O would fix the condensate's acid and the reflux.
- I-02: the N2O (D-005): an analogue factor; measure it or find a glycol-specific open value, and
  study N2O abatement (catalytic decomposition), which would cut the footprint by most of its 19
  kg CO2-eq/kg.
- I-03: the yield comes from one laboratory example; the two-vessel continuous result (92 %) and
  the higher pressure (94.4 %) are not modelled as cases.
- I-04: heats of solution, dilution and crystallisation of the acids and the dihydrate.
- I-05: materials of construction for hot sulfuric / nitric acid with oxalic acid.
- I-06: the purge's neutralisation (lime, gypsum) and the condensate's treatment are outside the
  boundary and not counted.
- I-07: the crystallisation temperature and the solubility of oxalic acid in the liquor are not
  sourced; 313 K and 3 wt% (Example 7) are taken together.
