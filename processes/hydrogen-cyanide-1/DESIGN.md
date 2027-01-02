# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Liquid, acid-stabilised hydrogen cyanide (99.5 wt% HCN) by the Andrussow process, issue
ChemE-as-Code/process-library#1445. It is a continuous Tier 2 entry of the library. Concept
stage covers the design basis, a balanced BFD/PFD, duties from a balance script, the equipment
list and a preliminary gate-to-gate LCI. Out of scope: P&IDs, layout, HAZOP, TEA and datasheets.

Starting point (2026-12-12): library `main` at c3bfd11b with cheme-as-code 1.17.0. This plant is
the HCN section of `processes/sodium-cyanide-1`, taken with that entry's sources, feed ratios,
conversions, recoveries and estimates unchanged (its DESIGN.md D-001 to D-007, D-009 to D-012,
issue #150). Three things are new here:
- the boundary and the product (D-001, D-002);
- the product cooler E-203 (D-007);
- the hazard decision with the stabiliser (D-013).

## Source register

Facts are restated in our own words; nothing is copied. SRC-1 to SRC-5 are sodium-cyanide-1's
rows of the same ids. "Read in sodium-cyanide-1" means the passage was read there (2026-10-28)
and its values are reused here unchanged. SRC-6 and SRC-7 are new.

| id | source | locator | read status | reuse | used for |
|---|---|---|---|---|---|
| SRC-1 | US 6,596,251 B2, *Hydrogen cyanide synthesis process* (Degussa, 2003), https://patents.google.com/patent/US6596251 | background; detailed description sections 1-3; Table 2 (run 1) | read in sodium-cyanide-1 | patent, facts only, restated | converter feed ratios O2/NH3 1.15 and CH4/NH3 0.98 mol/mol and the HCN yield of 62.9 % on NH3 (air-only run 1); gauze and reaction temperature range; quench range; the two ammonia scrubbing options; HCN absorption in water to 2-3 wt% and rectification to above 99.5 wt%; tail gas hydrogen too dilute to recover; specific output per gauze area |
| SRC-2 | US 4,847,062 A, *Process for production of sodium cyanide* (Du Pont, 1989), https://patents.google.com/patent/US4847062A/en | Example 1 (commercial converter gas) | read in sodium-cyanide-1 | patent, facts only | by-product ratios of the converter gas (NH3, CH4, CO2 per HCN) |
| SRC-3 | Ullmann's Encyclopedia, *Cyano Compounds, Inorganic*, doi:10.1002/14356007.a08_159.pub2 | - | NOT read (licensed) | pointer only | no value |
| SRC-4 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | ideal-gas formation enthalpies and heat-capacity fits of process/materials.yaml (sodium-cyanide-1's SRC-4); new here: the liquid heat capacity of HCN, 70.6 J/(mol K) (`chemicals` CRC standard table, method CRCSTD), and its vapour pressure, 199.7 kPa at 318.15 K and 54.5 kPa at 283 K (thermo VaporPressure, method DIPPR_PERRY_8E), and its normal boiling point, 298.85 K (`chemicals`), queried 2026-12-12 | package queried; the underlying works not read | open-source package; single values, facts only, with their source; not open data (library ADR 0037) | materials, reactions, scripts/hcn_balance.py, E-203 (D-007) |
| SRC-5 | `cheme chemistry library hcn_andrussow` | - | tool output | packaged | stoichiometry and the catalyst entry |
| SRC-6 | PubChem, hydrogen cyanide, CID 768, https://pubchem.ncbi.nlm.nih.gov/compound/768: GHS classification (aggregated from ECHA C&L notifications), Stability/Shelf Life, Reactivity Profile (citing Bond, Loss Prev. Bull. 101 (1991) 3, and Wohler et al., Chem. Ztg. 50 (1926) 761, not read) | sections named | read 2026-12-12 (PUG View); GHS classes also read in dl-methionine-1's SRC-12 (2026-12-10) | public record; facts only | D-013: H224, H300, H310, H330. Anhydrous HCN keeps at or below room temperature when inhibited with acid (0.1 % sulfuric acid is the example given). Phosphoric acid is named as a stabiliser. Without one it may polymerise explosively, autocatalytically through the ammonia it forms, at 50-60 C or with traces of alkali. |
| SRC-8 | US 6,096,173 A, *Method of producing hydrogen cyanide* (Degussa, 2000), https://patents.google.com/patent/US6096173A/en | background section (the Andrussow method) | read 2026-12-12 (Google Patents) | patent, facts only, restated | D-012: typical gauze metal losses of the order of 3 % of the installed weight per cycle; a representative Andrussow gauze of 90 % Pt and 10 % Rh; reactors running 1 to 2 years before the catalyst is regenerated or replaced (said of the Andrussow and BMA methods together) |
| SRC-7 | processes/sodium-cyanide-1, processes/dl-methionine-1, processes/methyl-methacrylate-1, processes/acrylonitrile-1, processes/ammonia-1, processes/phosphoric-acid-1 (this library) | DESIGN.md and lca/ of each | library | library | the basis (D-001); the consumers' HCN feeds and states (D-002, D-012); the acrylonitrile-1 co-product and why it is not linked (D-001); the ammonia and phosphoric acid backgrounds (D-012) |

## D-001 Route, boundary and why a process of its own (2026-12-12)

Decision: a plant of its own for liquid HCN by the Andrussow process. It is the HCN section of
sodium-cyanide-1 (converter, waste heat boiler, ammonia recovery and recycle, HCN absorption in
chilled water, rectification, tail gas boiler), cut after the HCN rectifier C-202. The sourced
basis is reused unchanged:
- the patents (SRC-1, SRC-2);
- the converter feed ratios and HCN yield, and the fitted by-product conversions (D-004);
- the ammonia recovery and recycle splits (D-006);
- the absorber and rectifier recoveries and the purge (D-007);
- the boiler (D-009);
- the balance-script approach (D-011).

`scripts/hcn_balance.py` is sodium-cyanide-1's `scripts/nacn_balance.py` with the NaCN section
removed and the basis set on the HCN product. Its converter outlet and its splits are the same
numbers.

The boundary is the plant gate. Inputs are natural gas, liquid ammonia, air, power, cooling water
and chilled water. Outputs are liquid HCN to cooled, stabilised storage, exported MP steam, the
boiler flue gas, and process water to cyanide destruction and treatment. The H2-rich tail gas
(16 mol% H2, 4.8 mol% CO) is burned in the plant's own boiler B-301, as in sodium-cyanide-1. So
the off-gas is used as fuel inside the boundary (docs/system-model.md section 2): its CO2 is the
plant's stack emission and its heat is part of the steam export.

Reason: dl-methionine-1 (0.184 kg/kg) and methyl-methacrylate-1 (0.295 kg/kg) take liquid HCN as
a feed, and both had it as a gap. sodium-cyanide-1 already makes liquid HCN inside its own
boundary, but neutralises all of it. As for n-butyraldehyde-1 (its D-001), a design case of
sodium-cyanide-1 cannot carry the HCN as a reference product: a case keeps the study's product
and functional unit and changes only stream states. So a small process of its own is the way to
give the intermediate a dataset without new library mechanisms.

Rejected:
- A second case of sodium-cyanide-1: it cannot change the reference product (above).
- The BMA (Degussa) methane-ammonia process without air: a different route, with no sourced basis
  in the library.
- HCN as the co-product of propylene ammoxidation (acrylonitrile-1, product:HCNP). That entry
  allocates its burdens so that the HCN co-product carries none. Linking the consumers to it
  would give HCN without burden, which hides the feed's impact, so the consumers are not linked
  to it.

A production mix of on-purpose and by-product HCN is left for a later mix entry with sourced
shares.

Assumptions: those of sodium-cyanide-1, recorded under the decisions below.

## D-002 Capacity and product (2026-12-12)

Decision: 3.45 t/h of HCN contained (27.6 kt/a at 8000 h/a). The product is 3.467 t/h of liquid
HCN with 99.5 wt% HCN and 0.5 wt% water, at 283 K and 200 kPa(a), stabilised with phosphoric acid
(D-013).

Reason: ASSUMED. The capacity is sized for one consumer, dl-methionine-1's 150 kt/a plant, whose
liquid HCN feed is 3445 kg/h (its S10), rounded up. Andrussow plants are commonly built next to
their HCN consumer, because liquid HCN is hardly shipped. No open plant capacity was registered as
a source.

The purity is the rectifier product of SRC-1 (above 99.5 wt%), as in sodium-cyanide-1 D-007. Both
consumers take 99.5 wt% HCN and link to the HCN content (D-012).

Rejected: sodium-cyanide-1's HCN rate (3.43 t/h inside a NaCN plant): this plant is not sized for
a NaCN plant.

## D-003 Feed states (2026-12-12)

Decision, as sodium-cyanide-1 D-003:
- natural gas as pure methane at 400 kPa(a);
- anhydrous liquid ammonia at 1100 kPa(a) and 298 K;
- dry air 21/79 mol% O2/N2, with argon counted as nitrogen.

The caustic of sodium-cyanide-1 is not a feed here.

Assumptions: ASSUMED. Higher hydrocarbons of a real natural gas are not modelled.

## D-004 Converter model (2026-12-12)

Decision: sodium-cyanide-1 D-004 unchanged. R-101 is an adiabatic conversion reactor with the
Andrussow reaction and four side reactions:
- O2/NH3 = 1.15 and CH4/NH3 = 0.98 mol/mol, with an HCN yield of 62.9 % on the NH3 fed (SRC-1
  run 1);
- the other conversions fitted to the commercial converter gas of SRC-2 Example 1;
- 99.9 % of the O2 consumed.

`cheme process propagate` gives the converter gas as:
- 7.47 mol% HCN, 2.32 % NH3, 11.1 % H2, 3.28 % CO, 0.75 % CO2, 0.14 % CH4, 22.5 % H2O and 52.4 %
  N2;
- at 1429 K adiabatic from the unheated 349 K feed;
- with an R-101 duty of 0.07 kW.

The same, known `cheme.process-catalyst` warning (R101/S5, cold feed below the gauze window)
stays visible, as in sodium-cyanide-1.

Assumptions: as sodium-cyanide-1. The converter is adiabatic, so the outlet temperature, and with
it the steam export, are upper bounds (D-010).

## D-005 Feed preparation and pressures (2026-12-12)

Decision: sodium-cyanide-1 D-005 unchanged:
- air compressed to 180 kPa(a) by K-101 (isentropic efficiency 0.75, ASSUMED; 641 kW);
- ammonia vaporised in E-001 with LP steam;
- no feed preheat;
- converter at 170/160 kPa(a);
- the waste heat boiler E-101 cools the converter gas to 523 K and raises MP steam.

The mixed converter feed lies inside the flammable range (D-013).

## D-006 Ammonia recovery and recycle (2026-12-12)

Decision: sodium-cyanide-1 D-006 unchanged. The unconverted ammonia is absorbed in an ammonium
phosphate solution, stripped and rectified, and recycled (C-101, one lumped step):
- 99 % of the converter NH3 is recycled;
- 0.5 % goes to the process water S10;
- 0.5 % slips to the HCN absorber;
- 10 kg LP steam per kg NH3 recovered (3.92 MW).

With the recycle, 77.9 % of the fresh ammonia ends up in the HCN: 0.809 kg NH3 per kg HCN,
against 0.630 kg stoichiometric.

Reason (as there): it avoids an ammonium sulfate co-product, and an ammonia-free gas protects the
HCN against base-catalysed polymerisation downstream (D-013).

Assumptions: the splits, the steam rate and the phosphate make-up (D-012) are ASSUMED.

## D-007 HCN absorption, rectification and product cooling (2026-12-12)

Decision: absorption and rectification follow sodium-cyanide-1 D-007 unchanged:
- C-201 absorbs the HCN in chilled lean water (278 K) to 2.5 wt% (SRC-1: 2-3 wt%), with 99.9 %
  recovery;
- C-202 strips and rectifies it to 99.5 wt% HCN;
- the bottoms are cooled in E-202 and recycled, with 2.65 % purged as process water (S16, about
  470 ppm(wt) HCN).

New here, the product cooler E-203. C-202 runs at 200 kPa(a), where HCN condenses at 318 K
(SRC-4, DIPPR vapour pressure 199.7 kPa). sodium-cyanide-1 gave its rectified HCN at 288 K,
because it went straight to its neutraliser; that state is not consistent with a condenser on
cooling water at this pressure. Here the condensate leaves C-202 at 318 K, and E-203 cools it with
chilled water to 283 K for storage (88 kW; liquid heat capacity 70.6 J/(mol K), SRC-4).

Reason:
- Liquid HCN is stored cold and stabilised (D-013): 318 K is only 5-15 K below the range where it
  may polymerise (SRC-6).
- Both consumers take it at about 283 K.

Assumptions: recoveries, the purge loss and the duties are ASSUMED estimates of the script
(D-011). The rectifier duties are computed as in sodium-cyanide-1's script, for this HCN rate.

## D-008 No neutralisation section (2026-12-12)

sodium-cyanide-1 D-008 (neutralisation, crystallisation, drying) is not part of this plant. The
id is kept free so that the numbering stays aligned with sodium-cyanide-1.

## D-009 Tail gas boiler (2026-12-12)

Decision: sodium-cyanide-1 D-009 unchanged. The tail gas (27.9 t/h: 16.2 mol% H2, 4.8 mol% CO,
0.2 mol% CH4, 0.01 mol% HCN; LHV 17.7 MW) burns completely with 15 % excess air in B-301. The
flue gas leaves at 423 K, and the boiler raises 15.7 MW of MP steam (89 % of the LHV, the stack
loss only).

Reason: the hydrogen is too dilute to recover (SRC-1). Burning it makes the stack the plant's
single emission point to air.

Assumptions: complete combustion; the stack temperature and the efficiency are ASSUMED (an upper
bound). NOx and CO are not estimated (emission gap, D-012).

## D-010 Utilities and energy (2026-12-12)

Decision: E-101 raises 15.56 MW and B-301 15.75 MW of saturated MP steam at 1500 kPa(a). The
plant lets 8.27 MW down to LP: E-001 0.93 MW, C-101 3.92 MW and C-202 3.42 MW. It exports
23.04 MW (Q8 + Q9), which is 6.64 kWh per kg of product.

Power is 0.758 MW: K-101 0.641 MW, plus 0.117 MW for the pumps (rich and lean water at 300 kPa,
70 %), the boiler fan (5 kPa, 70 %) and a 50 kW ASSUMED lump. Cooling water (298/308 K) takes
12.86 MW; chilled water (275/283 K) takes 4.98 MW (C-201 1.70, E-202 3.18, E-203 0.09 MW).

The steam export is an UPPER BOUND, as in sodium-cyanide-1 D-010: the converter is adiabatic, and
E-101 and B-301 have no radiation or blowdown loss. It is probably 15-20 % lower.

The 0.758 MW does not include the chillers' power. That belongs to the chilled-water background
(product:CHW, a gap, D-012). At a COP of 4-6 (ASSUMED range) it would be roughly 0.8-1.2 MW more.

Assumptions: all duties are script estimates (D-011). No heat integration is applied beyond the
C-202 interchanger.

## D-011 Model basis (2026-12-12)

Decision: `cheme process propagate` calculates the mixer, pass-through, splitter, converter and
boiler outlets, and `cheme validate` checks every block's mass, component and element balance
(0 errors). The C-101, C-201 and C-202 outlets and all duties are ASSUMED values from
`scripts/hcn_balance.py`. They are cited in the flowsheet and re-checked by the library's
`scripts/check_balance_scripts.py` (balance-output contract, library ADR 0027).

Rejected: DWSIM (`cheme process simulate`), for three reasons:
- The separations are aqueous HCN/NH3 with an ammonium phosphate loop. That is an electrolyte
  system, which the DWSIM route refuses (`cheme process methods`: electrolytes unsupported).
- No qualified property package covers the converter gas with HCN at 1429 K.
- Solving only the coolers in DWSIM would mix two energy bases for one heat balance and break the
  link to sodium-cyanide-1's script, whose numbers this plant shares.

Assumptions: the energy closure of the separations cannot be evaluated in core, as in
sodium-cyanide-1 D-011.

## D-012 Preliminary gate-to-gate LCI (2026-12-12)

Decision: lca/lca.yaml, functional unit 1 kg of liquid HCN product (99.5 wt%) at the gate,
written as sodium-cyanide-1 D-012. The Atlas build links (lca/mappings.yaml):
- natural gas to the natural-gas market (background);
- ammonia to ammonia-1, pinned as in sodium-cyanide-1. The GLO ammonia market's coal, oil and
  electrolysis routes are gaps;
- power to the grid;
- cooling water, and process water to wastewater treatment by mass;
- boiler feed water to demineralised water, and its blowdown to wastewater;
- the phosphate make-up of C-101 (20 t/a, ASSUMED as in sodium-cyanide-1) and the HCN stabiliser
  (27.7 t/a, D-013) to phosphoric-acid-1's merchant-grade acid at its H3PO4 content (ADR 0043);
- the Pt/Rh metal lost from the gauze (consumable pt-rh-gauze-loss, 3 kg/a, about 0.11 g per t
  of HCN) to the shared pt-rh-gauze proxy (platinum and rhodium by mass), as nitric-acid-1 links
  its gauze loss. The loss is 3 % of the installed gauze per cycle, the order of the typical
  Andrussow loss that US 6,096,173 A (Degussa, background section; SRC-8) states, on the ASSUMED
  50 kg charge renewed twice a year (the cycle taken as the campaign; the patent's 1 to 2 year
  runs would give a 2 to 4 times smaller loss). No credit for metal caught in filters and
  refined (an upper bound; the recovery belongs to the refiner under cut-off). The charge itself
  is refined and returned: its weaving and refining services are the recorded cut-off
  `gauze-fabrication-refining` (revised 2026-12-12; before, the whole charge was a gap).

Chilled water: this plant's water is supplied at 2 C, because C-201 takes its lean water at
278 K (5 C). E-203 alone (283 K product) could take 6 C water, but it is 88 kW of the 4.98 MW,
all on one exchange. The shared chilled-water entry serves 6 C or warmer (utility-chiller,
library ADR 0048) and, since library ADR 0049, links a colder duty to the level that serves it:
here the 1 C ice water of utility-ice-water (COP 4.41 against the 6 C chiller's 5.46), so the
electricity of the colder cold is not understated.

Gaps, each named in lca/gaps.csv:
- the phosphate's load on the wastewater treatment;
- the HCN emission identity (0 kg);
- the emission exclusions: fugitive leaks, boiler NOx/CO, start-up and flaring, storage.

Allocation: shares 1/0 between the HCN and the exported steam, with the deviation recorded,
because the chemical exergy of HCN is not sourced and the export is an upper bound (D-010). This
puts all burdens on the HCN, which is conservative for its consumers.

Result per kg of product:
- inputs: natural gas 0.922 kg, ammonia 0.805 kg, power 0.219 kWh;
- outputs: steam export 6.64 kWh, cooling water 3.71 kWh, chilled water 1.44 kWh, process water
  1.94 kg to treatment;
- stack gas 13.9 kg with 0.907 kg fossil CO2.

Mass and carbon close: 0.690 kg C in = 0.442 kg in the product + 0.248 kg in the stack CO2.

Atlas GWP100 (`build_lci.py`, the library's own foreground only): 2.99 kg CO2-eq per kg of
product, 2.68 before the chilled water was linked to utility-ice-water (library ADR 0049; +11 %,
the ice water's electricity and ammonia, against main at 8bc9d149). That is preliminary, with
the gaps above.

Consumers: dl-methionine-1 and methyl-methacrylate-1 link their `feed:HCNF` to product:HCNP with
`content: {component: HCN, fraction: 0.995}`, counting the HCN content. Their GWP100 in the Atlas
build rises:
- dl-methionine-1 from 0.975 to 1.471 kg CO2-eq per kg (+51 %), against main at 82ffb72d;
- methyl-methacrylate-1 from 1.122 to 1.917 kg CO2-eq per kg (+71 %).
With the chilled water linked (ADR 0049) they rise again, to 1.527 (+3.8 %) and 2.007 (+4.7 %).

## D-013 Hazards and the stabiliser (2026-12-12)

GHS classes as PubChem aggregates them (SRC-6): hydrogen cyanide is an extremely flammable liquid
(H224) and fatal if swallowed, in contact with skin or inhaled (H300, H310, H330). It boils at
298.85 K (SRC-4), so a leak of the liquid flashes to a toxic, flammable vapour.

Polymerisation: anhydrous HCN may polymerise explosively at 50-60 C or with traces of alkali. The
polymerisation is autocatalytic, because it forms ammonia. It keeps at or below room temperature
when inhibited with acid (SRC-6). Decisions:
- **Stabiliser: phosphoric acid**, a stabiliser named by SRC-6, dosed into C-202's reflux and the
  product at about 0.1 wt% (the order SRC-6 gives for sulfuric acid; the H3PO4 dose itself is
  ASSUMED). It is counted as a consumable (D-012).

  SO2 and sulfuric acid are the alternatives. Rejected: H3PO4 keeps the sulfur out of the
  consumers' products, and the plant already handles phosphoric acid in the C-101 loop. The acid
  stays in the product (about 0.1 % of its mass, not in the stream composition). Both consumers
  feed the HCN into basic reaction media, which neutralise it.
- **Ammonia-free product:** the ammonia slip to the absorber is 0.5 % of the converter ammonia,
  and it stays in the rectifier bottoms, not in the product (D-006, D-007).
- **Cold product:** E-203 cools the product from 318 K (45 C, 5-15 K below the polymerisation
  range) to 283 K (D-007). Cold, stabilised storage with a short residence time, and its vents to
  a scrubber or the flare, are outside the boundary and not designed (D-012, emission exclusion
  `storage`).

Other hazards:
- The converter feed (13 mol% CH4, 13 mol% NH3 in air) lies inside the flammable range. Ratio
  trips, flashback protection and relief are basic-engineering items (D-005).
- The tail gas holds CO and traces of HCN.
- The process water holds HCN and NH3 and goes to cyanide destruction (D-012).

Containment, HCN gas detection, the flare and the HAZOP are basic-engineering work (open items).

## Open items

1. Converter basis from an open plant or licensor source: gauze area and charge, campaign
   length, heat loss, preheat; a sourced net Pt/Rh loss per kg HCN in place of the 3 % per cycle
   on the ASSUMED charge (D-012). Until then the steam export is an upper bound (D-004, D-010).
2. Ammonia recovery split, stripping steam and phosphate make-up (D-006, D-012).
3. HCN absorber and rectifier recoveries and duties, and the stabiliser dose (D-007, D-013).
4. The chemical exergy of HCN, for the exergy allocation of the exported steam (D-012).
5. Chilled water background: closed by library ADR 0049 (product:CHW links utility-ice-water's
   1 C ice water, D-012); a 2 C design of the chiller would charge it slightly less.
6. Boiler NOx and CO factors, fugitive and storage emissions (D-009, D-012).
7. A production mix with acrylonitrile-1's by-product HCN once an allocation that gives it a
   burden is sourced (D-001).
8. **C-202's reflux ratio of 1 is unverified** (D-011: an ASSUMED value of `scripts/hcn_balance.py`,
   never checked against a minimum). The library's minimum-reflux screen (#1885) flags it at a
   ratio of 0.19 to its ideal-solution minimum, as it does the same column in sodium-cyanide-1.
   That estimate is weak here in both directions: the feed is the absorber's cold lean-water
   liquor, and the screen treats a subcooled feed as saturated, which **overstates** the minimum;
   but HCN/water is an electrolyte-adjacent aqueous system that no qualified package of core
   covers (D-011), so Raoult is a poor basis for it either way. **No independent check has been
   made, and none is planned:** an agent asked to check it declined the work, and the refusal was
   accepted rather than passed to another (#3138, closed not planned). Until a person decides
   otherwise, treat the reboiler and condenser duties of C-202 as resting on an unverified reflux.
9. Next stage: P&IDs, HAZOP (HCN toxicity and polymerisation, flammable converter feed), storage.
