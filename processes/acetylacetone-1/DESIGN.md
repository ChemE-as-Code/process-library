# Design decisions

Acetylacetone (2,4-pentanedione, CAS 123-54-6) by the isopropenyl acetate route, issue
ChemE-as-Code/process-library#1492. Concept stage: design basis, balanced BFD/PFD solved by core,
duties, column limits, equipment list and a preliminary LCI. Not here: P&IDs, sizes, HAZOP, cost.

Clean-room build (2026-12-27): open patents, an open OECD report, public databases and the open-source
packages `chemicals` 1.5.2 and `thermo` 0.6.1. Ullmann's article on ketones (doi
10.1002/14356007.a15_077.pub2, Sec. 6.1, p. 20-21), named in the issue, is cited as a pointer to the
route only; no text, table, figure or number of it was used.

**Existing work checked.** No entry of the library made acetylacetone, isopropenyl acetate or ketene
as a product. `acetic-anhydride-1` contains the same ketene step; `acetone-1`, `acetic-acid-1`,
`sulfuric-acid-1` and `ammonia-1` make the feeds. Reused: that ketene step's patent data, the
utility levels and the liquid-ring pump and lumped acid recovery assumptions of `acetic-anhydride-1`.

## Source register

Facts restated in our own words. All read on Google Patents or the publisher's page unless noted.

| id | source | used for |
|---|---|---|
| SRC-1 | US 4,455,439 (Hoechst), https://patents.google.com/patent/US4455439A/en ; not read again, taken as `acetic-anhydride-1` D-005 reports it | cracking at 700 C and 358 mbar, 84 % conversion, 92 % ketene on acid reacted, crude ketene at -5 C and 266 mbar, by-products named (D-004) |
| SRC-2 | US 3,142,700 A (Hoffmann-La Roche, 1964), https://patents.google.com/patent/US3142700A/en | Example 1: 1500 g/h ketene to 3090 ml/h acetone, 50-60 C, 1.4 wt% sulfuric acid, 96.9 % of the ketene **fed** converted (no ester yield given); product stream 55-65 wt% ester, 10-30 wt% acetone, 10-15 wt% residues; by-products named; stainless steel (D-006) |
| SRC-3 | US 2,476,860 A, https://patents.google.com/patent/US2476860A/en | Example 1: 2 mol of ketene passed into excess acetone give 71 % of the ketene **fed** as distilled isopropenyl acetate, with acetylsulfoacetic acid; 42 % when drops of sulfuric acid replace it (D-006) |
| SRC-4 | US 2,481,669 A, https://patents.google.com/patent/US2481669A/en | continuous process, 1.4 wt% sulfuric acid in the acetone; stream weights that give, by our arithmetic, 43 % ester on ketene fed, and 91 % on acetone consumed (D-006) |
| SRC-5 | US 6,310,258 B1 (Wacker, 2001), https://patents.google.com/patent/US6310258B1/en | Example 1: 500 kg/h of ester in a 26.4 m tube, 108 kW, no promoter, 530 C outlet, quench to 128 C at 1:3, yield 65.4 % on ester fed and 85.2 % on ester reacted; quench at 50-80 C; stainless steel; added water hydrolyses the product and corrodes (D-008, D-010) |
| SRC-6 | US 3,794,686 A (Wacker, 1974), https://patents.google.com/patent/US3794686A/en | 520 C with a lead promoter: 87.4 % conversion, 82 % yield on ester converted; gas of carbon dioxide, methane and ketene; acetone, acetic acid and anhydride and acetone condensation products in the liquid (D-008) |
| SRC-7 | CN 103333063 A (2013, machine translation), https://patents.google.com/patent/CN103333063A/en | the whole route: temperatures of still and columns, acetone fed and product made (D-006, D-007) |
| SRC-8 | CN 101514151 B (machine translation), https://patents.google.com/patent/CN101514151B/en | vacuum refining: about 50 theoretical plates, reflux 5-12, 99.9 % from a side draw (D-009) |
| SRC-9 | OECD SIDS (2003), 2,4-pentanedione | made by this route; about 10,000 t/a worldwide, 2,900 t/a at one producer; 99.2 % purity; flash point 35.5 C, explosive limits 2.4-11.4 vol% (D-002, D-010) |
| SRC-10 | US 2,395,800 A, https://patents.google.com/patent/US2395800A/en | 45 % per pass at 500 C, 86 % efficiency; boiling point of the diketone at 100 mmHg (D-008, D-011) |
| SRC-11 | CN 102775286 A (machine translation), https://patents.google.com/patent/CN102775286A/en | the Claisen route (D-001) |
| SRC-12 | `chemicals` 1.5.2 and `thermo` 0.6.1 (MIT); NIST WebBook; PubChem; ChEBI | formation enthalpies, heat capacities, vapour pressures, identities; single values (library ADR 0037) |

Not found open: a plant's consumption of acetic acid or steam per kg, kinetics of either organic
reaction, vapour-liquid data of acetylacetone with acetic acid or acetic anhydride.

## D-001 Route and boundary (2026-12-27)
Decision: isopropenyl acetate route, from glacial acetic acid and acetone at the battery limit to
distilled acetylacetone to storage. The boundary buys acetic acid and cracks it on site, so ketene, a
toxic gas that polymerises, is never bought or stored. `acetic-anhydride-1` is not changed or linked:
it uses its ketene itself.

| route | why (not) chosen |
|---|---|
| isopropenyl acetate, thermal rearrangement | chosen: SRC-9 names it as the industrial route; SRC-5 gives a plant-scale example |
| Claisen condensation of acetone and ethyl acetate | variant: a liquid route at 125-138 C with a strong base and a salt to dispose of; yields up to about 93 % are claimed (SRC-11) |
| acetylation of an acetoacetate, then decarboxylation | variant: no open plant-scale balance was found |
| metal acetylacetonates | variant, downstream of this boundary: metal salt and acetylacetone; out of scope |

## D-002 Capacity and product (2026-12-27)
Decision: 625 kg/h of product, 5 kt/a in 8000 h. Functional unit 1 kg of product.
Assumptions: ASSUMED. It is a normalisation of the inventory, of the order of the single producers in
SRC-9, not a plant claim. No location is chosen.

## D-003 Feeds (2026-12-27)
Decision: glacial acetic acid as made by `acetic-acid-1` and acetone as made by `acetone-1`, both taken
as pure. Assumptions: water and other impurities of the feeds are not modelled; each mole of water in
the acetone would destroy one mole of ketene to acetic acid.

## D-004 Ketene (2026-12-27)
Decision: SRC-1's cracking: 973 K, 36 kPa(a) at the outlet, 84 % conversion, 92 % of the reacted acid to
ketene; condensation to 268 K at 27 kPa(a). Reactions:
C2H4O2 -> C2H2O + H2O; C2H4O2 -> CH4 + CO2; 2 C2H2O -> C2H4 + 2 CO.
Assumptions: SRC-1 names the by-products but not their amounts: half of the lost selectivity is ASSUMED
to go to methane and carbon dioxide, half to ethylene and carbon monoxide. Triethyl phosphate at
0.2 wt% and ammonia at 2 mol per mol of phosphorus are ASSUMED; both leave with the wastewater. No
ketene is lost in the condensers (optimistic, O-3).

## D-005 Dilute acid (2026-12-27)
Decision: the condensate (40 wt% acetic acid) is worked up to 99.8 wt% acid with 99 % recovery and
returned; the reaction water leaves as wastewater with 0.65 wt% acid.
Assumptions: extraction and azeotropic dehydration are one lumped block, C-101, with 3.0 MJ of LP steam
per kg of water, ASSUMED as in `acetic-anhydride-1` D-009 (O-4).

## D-006 Isopropenyl acetate (2026-12-27)
Decision: ketene gas is compressed to 120 kPa(a) and absorbed in acetone at 1.17 mol per mol of ketene
(SRC-2; a design specification) with sulfuric acid at 1.4 wt% of the acetone (SRC-4), at 328 K.
C3H6O + C2H2O -> C5H8O2.

Basis of the yield: both patent figures are per mole of ketene **fed**, so they are not multiplied.

| per mole of ketene fed | value | from |
|---|---|---|
| converted | 0.969 | SRC-2 |
| to isopropenyl acetate (yield) | 0.710 | SRC-3: 71 % of the 2 mol passed in |
| to acetone condensation products | 0.048 | ASSUMED, 5 % of the converted ketene |
| to ketene oligomers | 0.211 | ASSUMED, the rest of the converted ketene |
| unconverted, to the furnace | 0.031 | SRC-2 |

The selectivity on converted ketene follows as 0.710 / 0.969 = 73.3 %. Corrected 2026-12-27: the first
version took 71 % as this selectivity, which counted the unconverted ketene twice (yield 68.8 %).
Oligomers are counted as dehydroacetic acid, condensation as isophorone with its water taken up by ketene
as acetic anhydride; SRC-2 names these families without amounts.

Why 0.71 with sulfuric acid: SRC-3 reached it with acetylsulfoacetic acid, which can be made from
sulfuric acid and two moles of ketene (SRC-3); here the acid is ASSUMED to become that catalyst in the ketene-rich
absorber (its ketene, about 2 % of the feed, lies within the oligomer lump). SRC-3's own run with raw
sulfuric acid gave only 42 %, and SRC-4 gives 43 %. SRC-2 speaks for the higher value: it uses sulfuric
acid at our acetone ratio, and our balance meets all three of its typical ranges (55-65 wt% ester, 10-30
acetone, 10-15 residues) only for yields of about 0.65 to 0.70. At 0.71 the liquor holds 65.2 wt% ester,
22.1 wt% acetone and 12.7 wt% rest: the ester is just above SRC-2's upper end. So 0.71 is a measured
yield at the optimistic end, not a mean; no source gives yield and conversion for one run (O-2).

Sensitivity (scripts/balance.py with one input changed), per kg of product; yields are on ketene fed at 96.9 % conversion:

| case | acetic acid, kg | acetone, kg | residue, kg | steam, kWh |
|---|---|---|---|---|
| base, 0.71 ester on ketene fed | 1.184 | 0.755 | 0.461 | 2.54 |
| 0.65, lower end that fits SRC-2 | 1.293 | 0.760 | 0.535 | 2.65 |
| 0.43, SRC-4 | 1.955 | 0.789 | 0.979 | 3.33 |
| 0.90, ASSUMED upper case | 0.934 | 0.744 | 0.294 | 2.28 |
| rearrangement as SRC-6 (0.874 and 0.82) | 1.226 | 0.774 | 0.497 | 2.31 |

SRC-7's examples use 0.91-0.99 kg of acetone per kg, more than ours. They do not say where the excess
goes; our recoveries are ASSUMED and high, so our figure is more likely too low (O-2).

## D-007 Crude still and ester columns (2026-12-27)
Decision: the still V-202 at 363 K takes the volatile part overhead; sulfuric acid and heavy ends stay in
its residue. C-201 returns acetone to the absorber and also takes the light-ends distillate of C-301;
C-202 sends ester vapour of 99.4 wt% to the reactor (SRC-7: more than 98 %). Temperatures from SRC-7.
Assumptions: no neutralisation of the catalyst: SRC-2 adds an amine, which was left out as another feed.
Splits ASSUMED. Reflux 3.2 (C-201, minimum 2.8) and 1.0 (C-202).

## D-008 Rearrangement, quench and light ends (2026-12-27)
Decision: SRC-5, Example 1: 803 K, no promoter, 76.8 % conversion (its two yields divided), 85.2 % of the
converted ester to acetylacetone, 0.216 kWh of electricity per kg of ester, quench with 3 kg of liquid
per kg of gas. Two tubes in parallel, each at the example's load. The quench is C-301's bottoms cooled
to 343 K, the middle of the preferred range. C-301 sends ketene, methane and carbon dioxide to the
furnace and the unconverted ester to C-201.
CH2=C(CH3)OCOCH3 -> CH3COCH2COCH3, an isomerisation: no mass and no carbon is gained or lost.
Assumptions: the 14.8 % lost is ASSUMED as 5.0 % back to acetone and ketene, 4.8 % to isophorone with
acetic anhydride and acid, and 5.0 % to isophorone with acetic anhydride, methane and carbon dioxide.
SRC-6 names these products. The shares were chosen so that the gas is 2.4 % of the ester fed; SRC-6's
example, at higher conversion with a promoter, makes 3.2 %. Tetraethyl lead, SRC-6's promoter, is
rejected for its toxicity. The products' formation enthalpies ask for 166 kW; the patent's electricity
scales to 221 kW, and the 54 kW between them is taken as heat loss.
C-301 needs a high reflux (17, minimum 14.2): it condenses mostly the vapour of its own quench.

## D-009 Product distillation (2026-12-27)
Decision: C-302 takes acetic acid and light ends overhead and C-303 the product overhead, both at
15 kPa(a), so that no reboiler is above 373 K. The product is 99.86 wt% acetylacetone, 0.12 wt% acetic
anhydride and 0.02 wt% acetic acid. Cut points: 98 % of the acetic acid and 2 % of the diketone leave
over the top of C-302; 97 % of the diketone and 3 % of the anhydride over the top of C-303. Purity
target at least 99.5 wt%, ASSUMED; SRC-9 reports 99.2 %.
Assumptions: these splits are ASSUMED. Raoult volatilities (1.40 acid/diketone, 1.45 diketone/anhydride)
give a minimum reflux of 82 in C-302 (110 used, on a distillate of 20 kg/h) and 2.2 in C-303 (5 used), and
23 and 19 minimum stages, below SRC-8's 50 plates. Acetic acid associates in the vapour and may form an
azeotrope: the largest unknown of the train (O-1). SRC-8 draws its best product from the side and gets
only 97.9-99.2 % overhead when light ends are present; here C-302 removes them first.

## D-010 Utilities, wastes, materials and hazards (2026-12-27)
Decision, by-products: both vents (light gases with ketene) burn in the furnace F-101; natural gas covers
the rest of its 824 kW coil duty (15 % excess oxygen, stack 443 K, 2 % loss, ASSUMED). The still residue,
ester column bottoms, acetic acid cut and product column bottoms go to hazardous-waste incineration,
288 kg/h. Recovering the acetic anhydride (18 wt%) and acetylacetone (14 wt%) in it is not studied (O-5).
SRC-9 also reports burned off-gas.
Decision, utilities: LP steam 450 and MP steam 1500 kPa(a), cooling water, brine at -10 C, electricity.
No heat integration; reboilers and condensers add up to 2.5 and 3.8 kWh per kg. ASSUMED.
Decision, materials: acetylacetone that is or can become moist touches no bare metal, stainless steel
included. The issue (#1492) requires lined, non-metallic storage because the product corrodes metals when
moist; a chelating diketone dissolves metal as acetylacetonate. The calculated streams hold no water, so
moist service means every place that air, a vent, washing or acid can wet:

| service | wetted surfaces |
|---|---|
| product storage T-401, with nozzles, dip pipe and vent | glass- or PTFE/PFA-lined steel, dry nitrogen blanket |
| product rundown and loading (AA-303, AA-401), their pumps and valves | PTFE/PFA-lined |
| C-302 and C-303 with condensers, receivers, reboilers and vacuum lines (air leaks in at 15 kPa(a)) | glass- or PTFE/PFA-lined shells and drums, ceramic or PTFE internals, impervious graphite or glass heat exchangers |
| crude diketone to C-302 (AA-302) | PTFE/PFA-lined |
| residue drum V-401 and line RS-401 (diketone with sulfuric acid) | glass-lined drum, PTFE/PFA-lined pipe |
| R-301, Z-301, C-301, E-301, QU-301; C-201, C-202 (traces) | dry service only: stainless steel, as SRC-5 |

Instruments in lined service have non-metallic wetted parts; gaskets are PTFE. The last row stays metal
because no lining survives 803 K and SRC-5 ran the reaction and quench in stainless steel. It holds only while dry:
no water quench or steam-out, dried and purged with nitrogen before start-up, and a cooling-water leak
in E-301 is a reason to stop. Linings insulate electrically and the liquid is flammable: earthing points or
conductive grades, and the blanket, are part of the specification. V-202 (sulfuric acid, 363 K, no
diketone) is glass-lined. The requirement is the issue's; the choice of glass, PTFE/PFA, ceramic and
graphite and the borders of the table are ASSUMED: no open corrosion data was found (O-7).
Hazards: ketene is acutely toxic and polymerises, so it is made and used without storage; the
crude ketene runs below atmospheric pressure, where a leak draws in air. Acetylacetone is flammable
(flash point 35.5 C, 2.4-11.4 vol%, SRC-9) and toxic; acetone and the ester are flammable. The tubes run
at 803 K, probably above the autoignition of their content (ASSUMED). No hazard study was made.

## D-011 Property model and calculation (2026-12-27)
Decision: mass balance by core (tears S3, S15, S27, S30; specifications `rate` and `acetone`); duties
from formation enthalpies and heat capacities in scripts/balance.py, which also solves the balance on its
own. Reason: no packaged property method covers ketene, isopropenyl acetate and acetylacetone. No
simulator was run. Test: the vapour pressure of the diketone is 13.4 kPa at 342.7 K, SRC-10 gives 13.3 kPa.
Assumptions: Raoult's law, no mixing heats, isophorone's enthalpy by the Joback method, dehydroacetic
acid's taken as twice diketene's.

## D-012 LCI (2026-12-27)
Decision: gate-to-gate per kg of product, one product, no allocation. Acetic acid, acetone, sulfuric acid
and ammonia are linked to their library producers; utilities, triethyl phosphate, wastewater and
residue to shared entries (lca/mappings.yaml). The stack's 0.404 kg of carbon dioxide per kg is an
emission of this plant and taken as fossil (ASSUMED for the vents).
Left out, not negligible: nitrogen oxides and unburnt organics, fugitive losses, tank breathing, and the
incineration's carbon dioxide in this study (the Atlas link carries it).

## Benchmarks
Acetone per kg against SRC-7 (out of range, D-006); acetic acid and steam per kg have no open reference
(benchmarks/oxygenates.yaml).

## Open items
- O-1 Measured vapour-liquid data of acetylacetone with acetic acid and acetic anhydride; then a rigorous
  simulation of C-301 to C-303 (D-009).
- O-2 A plant consumption of acetone and acetic acid; the ester yield on ketene fed, 0.42 to 0.71 in the
  patents, and the yield and conversion of one run with sulfuric acid (D-006).
- O-3 Ketene lost to acetic anhydride and polymer in the condensers and the pump (D-004).
- O-4 Design of the dilute acid recovery (D-005).
- O-5 Recovery of anhydride and diketone from the residue; heat integration (D-010).
- O-6 Emission factors of the furnace, fugitive and tank losses (D-012).
- O-7 An open corrosion source for acetylacetone: the water content at which stainless steel fails, and
  the resistance of the chosen linings, graphite and seals at up to 415 K (AA-302) (D-010).
- O-8 Kinetics of enolisation and rearrangement, coking and the cleaning interval of the tubes (D-008).
