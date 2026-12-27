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
own entries, and one US federal regulation (public domain). No encyclopedia (Ullmann's,
Kirk-Othmer), no licensed database and no value from a non-public source was used. Facts are restated in our own words; no table, figure or text is
copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Yonemitsu, E. et al. (Mitsubishi Edogawa Kagaku), US 3,678,107 A (1972), process for the production of oxalic acid, https://patents.google.com/patent/US3678107A/en | claims; Examples 4, 5 and 7 (Google Patents prints no column numbers) | full text | glycol oxidised by nitric acid in sulfuric acid with oxygen; Example 4: liquor 36.5 / 23.4 / 40.1 wt% H2SO4 / HNO3 / H2O, 80 C, 4 kg/cm2 gauge, 91.1 % yield, about 6 % of the carbon to CO2; Example 5: 94.4 % at 10 kg/cm2 gauge; Example 7: recycled mother liquor 37.5 wt% H2SO4, 24.0 wt% HNO3, 3.0 wt% oxalic acid; water 20 to 50 wt% in the claims; crystallisation by cooling, separation by filtration or centrifuge, mother liquor recycled with small make-ups; the description states that no nitric acid is consumed and none is substantially lost; Example 4 (41.4 g glycol fed over 7 h into 89.5 g of liquor holding 0.332 mol HNO3) found no nitrogen gas and no nitrogen oxide that cannot be recovered as nitric acid, found all the nitric acid charged again as nitric acid, and consumed 31 l of oxygen; Example 7 makes the same statement (D-001, D-004, D-005, D-006) |
| SRC-2 | Mitsubishi Edogawa Kagaku, US 3,691,232 A (1972), process for producing oxalic acid, https://patents.google.com/patent/US3691232A/en | claims; Example 2 | full text | at least 3 mol nitric acid per mol glycol; 60 to 100 C; no metal catalyst needed; continuous Example 2: 3.1 h residence, 80 % yield in one vessel and 92 % with two vessels in series; NO absorbed in the filtration mother liquor; unrecoverable nitrogen gases scarcely form in the claimed mode (none in Examples 1 and 2); the comparative examples with too little nitric acid and no oxygen (under helium) lost 19 % of the nitric acid as an unrecoverable nitrogen oxide and 5 % as N2 (D-004, D-005) |
| SRC-3 | Ministry of the Environment, Japan: National GHG Inventory methodology, category 2.B.4.c (glyoxylic acid production, N2O), https://www.env.go.jp/content/000429700.pdf | section on 2.B.4.c | read | glyoxylic acid made by nitric acid oxidation of glyoxal, the N2O formed where glyoxylic acid over-oxidises to oxalic acid; a country-specific emission factor of 99 kg N2O per t of glyoxylic acid produced, from one producer's measured off-gas flow and N2O concentration (no Japanese production since 2012); a sensitivity case for the N2O, not the base (D-005) |
| SRC-4 | the library's entries ethylene-glycol-1, nitric-acid-1, sulfuric-acid-1, asu-1 | their `process/flowsheet.yaml` product streams | used | feed compositions and conditions (D-002) |
| SRC-5 | PubChem, oxalic acid (CID 971) and its dihydrate | compound pages | read | formula, dihydrate CAS 6153-56-6, melting point of the dihydrate about 101 C, hazards (D-006, D-011) |
| SRC-6 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors, MIT), Python API | formation enthalpies, heat capacities, heats of vaporization and of fusion | used | reactions.yaml, materials.yaml, scripts/balance.py (D-009) |
| SRC-7 | ChemE-as-Code/process-library#1618 | issue text | read | product, consumers (oxalyl-chloride-1, tris-1) |
| SRC-8 | US EPA, 40 CFR Part 98 Subpart YY (caprolactam, glyoxal and glyoxylic acid production), Table 1 (N2O generation factors), eCFR, https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-98/subpart-YY | Table 1 | read (version of 2025-06-01) | US federal regulation, public domain: N2O generation factors per t of product, 9.0 kg/t for caprolactam, 520 kg/t for glyoxal and 100 kg/t for glyoxylic acid; oxalic acid not listed; confirms SRC-3's basis (per t of glyoxylic acid) (D-005) |

The IPCC 2006 guidance page on glyoxal and glyoxylic acid was refused to the automated reader
(HTTP 403); its text was not read, and SRC-8 is cited for the per-tonne factors instead.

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
and no open process data read; sodium formate fusion: no open process data read. The library's
open background holds a Tier-0 stoichiometric estimate of the sodium formate route
(lci/open/chemicals-feeds-b.yaml, `oxalic-acid-sodium-formate-route`, about 2.1 kg CO2-eq per kg
of anhydrous acid in the open build), a screening value, not a design; it was the consumers'
fallback before this entry (D-014).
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
The split 0.8986 / 0.0124 between OXN and OXN2O follows from the N2O bound of D-005; their sum is
the 91.1 % yield.
Reason: the example gives the combination of conditions with a stated yield; the higher pressure
of Example 5 (94.4 %) and the two-vessel 92 % of SRC-2 show the range.
Rejected: Example 5's 10 kg/cm2 gauge (no other data at that pressure).
Assumes: the yield of one laboratory example holds at scale with recycled mother liquor (I-03);
no glycolic or glyoxylic acid intermediates leave the reactor.

## D-005 Nitrogen chemistry: NO regeneration and N2O (2026-12-17; revised after review)
Decision: NO is re-oxidised and absorbed as nitric acid (REG / ABS: 4 NO + 3 O2 + 2 H2O ->
4 HNO3): 95 % in the reactor liquor (R102) and 96 % of the remaining NO in the absorber C-201
(R201) fed with the concentrated mother liquor. Both ASSUMED. Oxygen 10 % above consumption
(design specification SP-OXY on the tail gas's oxygen, ASSUMED). N2O: 0.0124 mol per mol of
glycol (reaction OXN2O), 6.7 kg per t of anhydrous oxalic acid (4.8 g per kg of dihydrate,
5.96 kg/h), ASSUMED, bounded by SRC-1's nitric acid balance: Example 4, whose yield and conditions
this design takes, found no nitrogen gas and no nitrogen oxide that cannot be recovered as nitric
acid and found all the nitric acid charged (0.332 mol for 0.668 mol of glycol fed) again as
nitric acid, and the description states that no nitric acid is consumed (SRC-2: such gases
scarcely form, none in its Examples 1 and 2). Every mole of N2O destroys two moles of nitric acid,
so the N2O is limited by how exactly that recovery was measured; the patent states no detection
limit. Taking 0 to 5 % of the charge as the closure's uncertainty bounds the N2O at 0 to 6.7 kg/t;
the base case takes the upper end. N2O is not re-oxidised and leaves with the tail gas. The tail
gas holds no nitrogen (pure-oxygen oxidant), so no N2 is formed in the model. No N2O abatement.
Check against SRC-1's oxygen: Example 4 consumed 31 l of oxygen for 0.668 mol of glycol, 1.90
(at 25 C) to 2.07 (at 0 C) mol per mol; the model consumes 2.02 mol per mol (0.563 kg per kg of
dihydrate). An N2O-forming share replaces oxygen by nitric acid as the oxidant: the earlier
base case of 99 kg/t consumed only 1.68 mol per mol, below the measured range.
Reason: the patents' own nitrogen and oxygen balances are the only open, process-specific
evidence on the N2O of this route; the analogue factor contradicts them (at 99 kg/t, Example 4
would have destroyed 74 % of its nitric acid charge).
Sensitivity (gate-to-gate climate change per kg of dihydrate, N2O and CO2 only; CO2 0.068 kg):

| N2O case | kg N2O per t anhydrous acid | kg CO2-eq per kg dihydrate |
|---|---|---|
| none | 0 | 0.07 |
| base: 5 % slack of SRC-1's nitric acid closure (ASSUMED) | 6.7 | 1.37 |
| SRC-3 moved to oxalic acid per mol of product (0.167 mol N2O per mol) | 81 | 15.9 |
| SRC-3 moved per kg of product (the earlier base case) | 99 | 19.3 |
| SRC-3 moved per oxidation electron (2 e per glyoxylic acid, 9.0 e per oxalic acid here) | about 330 to 370 | about 64 to 72 |
| ceiling: every electron of the oxidation to N2O | about 550 | about 107 |

SRC-3 is 99 kg N2O per t of glyoxylic acid produced by nitric acid oxidation of glyoxal, measured
at one Japanese plant until 2011; SRC-8 gives 100 kg/t for glyoxylic acid and 520 kg/t for
glyoxal. Moving it to a t of oxalic acid from glycol needs a basis, and none is common to the two
chemistries: the three bases above give 81 to about 370 kg/t. All the cases above the base
contradict SRC-1's nitric acid closure and are kept as a stated sensitivity only. Each kg of N2O
also takes 2.86 kg of nitric acid (4.77 kg of 60 wt% acid) out of the loop, which the make-up
replaces, and lowers the oxygen use (D-012); the cradle-to-gate results rise further by that
nitric acid's own burden.
Rejected: the SRC-3 analogue as the base case (it contradicts SRC-1's nitric acid and oxygen
balances, and its transfer basis is arbitrary); zero N2O (a laboratory closure without a stated
detection limit does not prove zero, so the 5 % slack is counted); the adipic acid factor of the
IPCC guidance (another substrate and process, not read here); a catalytic
or thermal N2O abatement (no open data for this plant; at the base case's 4.8 g per kg it would
save at most 1.3 kg CO2-eq per kg, I-02).
Assumes: SRC-1's laboratory nitric acid closure holds at scale with recycled mother liquor (I-02,
I-03); NO2 is not modelled separately (NO stands for NOx).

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
Assumes: all of the steam (0.61 kWh/kg) and power (0.075 kWh/kg) rest on these assumptions; the
heats of solution and dilution, of the order of the duties at stake, are open (I-04).

## D-010 Preliminary LCI (2026-12-17)
Decision: `lca/lca.yaml` is a gate-to-gate foreground inventory per kg of dihydrate (`cheme
assess lca --write`). In the Atlas the glycol links ethylene-glycol-1 (product:MEG), the nitric
acid nitric-acid-1 (product:ACID, per kg of 60 wt% solution), the sulfuric acid sulfuric-acid-1,
the oxygen asu-1 (product:GOXP); the steam is counted as heat, the wash water as deionised water,
the purge and the condensate as wastewater by mass. One product, no allocation. The
gate-to-gate screening footprint is 1.37 kg CO2-eq per kg, 95 % of it from the N2O of D-005
(1.30) and the rest the CO2 of the over-oxidation; D-005 gives it at the other N2O cases. The
Atlas build with the open background gives about 2.71 kg CO2-eq per kg of dihydrate cradle to gate (3.81 per kg of the anhydrous acid it contains)
(IPCC AR6 GWP100, build of 2026-12-17 after the review). The emission:N2O exchange keeps the default pedigree
lognormal (basic 1.5) of a calculated flow, which understates its range: SRC-1's closure allows
0 to the base value, and the analogue cases of D-005 lie far above it. A per-flow uniform range
was not used because the Atlas export carries only lognormal uncertainties (scripts/build_lci.py
--strict refuses it); the range is stated in D-005. Exclusions are listed in lca.yaml (fugitive losses, tank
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
60 wt% nitric acid 0.065 kg (0.039 kg HNO3), sulfuric acid 0.034 kg, oxygen 0.628 kg (0.563 kg
consumed, 2.02 mol per mol of glycol), wash water 0.298 kg; N2O 4.8 g, CO2 68.4 g; LP steam
0.61 kWh, power 0.075 kWh, cooling water 2.96 kWh. Mother liquor circulation about 11 t/h. The
nitric acid make-up replaces the nitrogen that leaves the loop: about 53 % with the purge, 35 %
as the N2O of D-005, the rest with the condensate, the NO in the tail gas and the dryer vent; so
it follows from the N2O assumption and the purge, not from an independent figure (at the SRC-3
analogue of 99 kg/t it would be 0.38 kg of 60 wt% acid per kg, with 0.52 kg of oxygen).
`scripts/balance.py` is checked by CI (ADR 0027).

## D-013 Family and benchmarks (2026-12-17)
Family oxygenates. Four KPIs in benchmarks/oxygenates.yaml: the specific glycol consumption has
an open reference (SRC-2's continuous Example 2: 80 % and 92 % yield give 0.615 and 0.535 kg
glycol per kg dihydrate; this entry's 0.542 kg lies inside); the specific N2O, nitric acid and
steam are `no_open_reference`: the patents state qualitatively that no nitric acid is consumed
and that unrecoverable nitrogen gases scarcely form (SRC-1, SRC-2), which this dataset's N2O
bound is built on, so they are no independent numeric check; SRC-3 and SRC-8 cover another
chemistry; no open source gives a plant's nitric acid make-up or steam use.

## D-014 Consumer links (2026-12-17)
oxalyl-chloride-1 (feed:OXAF) and tris-1 (consumable:oxalic-acid) count anhydrous oxalic acid;
their mappings link this dataset with `content:` (ADR 0043) at the product's OXA mass fraction
0.713419, so that 1 kg of their anhydrous acid draws 1.402 kg of dihydrate. oxalyl-chloride-1
needs the anhydrous acid (its route runs dry in POCl3); the energy to dehydrate the dihydrate is
not counted in either entry (an open gap, recorded in oxalyl-chloride-1's lca.yaml). Effect on the
consumers in the open Atlas build: before this entry they fell back on the open Tier-0 sodium
formate estimate (about 2.1 kg CO2-eq per kg of anhydrous acid, D-001); this dataset gives about
3.81 kg CO2-eq per kg of anhydrous acid cradle to gate, so oxalyl-chloride-1's product moves
from 6.01 to about 6.91 kg CO2-eq per kg (0.53 kg of anhydrous acid per kg); tris-1's stays at
8.57 (2.7 g of acid per kg, a change of 0.005) (open build of 2026-12-17; with the earlier 99 kg/t
base the oxalyl chloride was 20.4).

## Calculated and ASSUMED (summary)
Stream values of the design case: 44 calculated by propagate (flows, compositions of every
internal stream, Q1 to Q3), 4 given (reactor temperature and pressure, SRC-1), the rest assumed
(feed and outlet conditions, the 11 values of scripts/balance.py on assumed parameters). Of the
energy streams (about 4.6 MW in all), Q1 to Q3 (2.82 MW of cooling) are calculated from
formation enthalpies on assumed conversions; the remaining 1.74 MW, including all steam and
power, rest on the assumed parameters of D-009. No open figure for the steam or power of an
oxalic acid plant was found (benchmark oxa-specific-steam, no_open_reference).
- 10 kt/a, 8000 h/a (D-003).
- 4 mol HNO3 per mol glycol; 8.9 % of the glycol to CO2 (2.9 points of it unaccounted in the
  source) (D-004).
- NO re-oxidation 95 % in the reactor and 96 % in the absorber; 10 % oxygen excess; N2O 6.7 kg/t,
  the upper end of what SRC-1's nitric acid closure allows (D-005).
- Crystallisation at 313 K; 0.8 % adhering liquor; wash 0.55 kg/kg glycol with 99 % acid removal
  and 3 % oxalic acid dissolved; dryer at 323 K to 0.1 % free water (D-006).
- Concentrator at 15 kPa(a), reflux 1.0, 0.5 wt% HNO3 in the condensate (D-007).
- 1 % purge (D-008).
- Energy basis, utility levels, powers, dryer efficiency, heat of fusion as a stand-in (D-009).
- Feed and product temperatures and pressures (design-basis.yaml).

## Open items
- I-01: the water removal (D-007): the nitric acid's volatility over the sulfuric acid liquor is
  not modelled; a VLE model of H2SO4-HNO3-H2O would fix the condensate's acid and the reflux.
- I-02: the N2O (D-005): bounded by a laboratory nitric acid closure without a stated detection
  limit; measure it at scale. If a plant's N2O came near the SRC-3 analogue cases (81 to 99 kg/t,
  15.9 to 19.3 kg CO2-eq per kg gate to gate), N2O abatement (catalytic decomposition) would be
  the first improvement.
- I-03: the yield comes from one laboratory example; the two-vessel continuous result (92 %) and
  the higher pressure (94.4 %) are not modelled as cases.
- I-04: heats of solution, dilution and crystallisation of the acids and the dihydrate.
- I-05: materials of construction for hot sulfuric / nitric acid with oxalic acid.
- I-06: the purge's neutralisation (lime, gypsum) and the condensate's treatment are outside the
  boundary and not counted.
- I-07: the crystallisation temperature and the solubility of oxalic acid in the liquor are not
  sourced; 313 K and 3 wt% (Example 7) are taken together.
