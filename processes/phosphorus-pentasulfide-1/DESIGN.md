# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Numbers
live in `process/flowsheet.yaml` and `scripts/balance.py`; this file keeps the reasons. Every
estimate is marked ASSUMED here and in the YAML; the list of them is at the end.

## D-001 Route: reaction in the boiling product, distilled by its own heat (2026-12-24)
Decision: molten white phosphorus and molten sulfur are fed continuously into a pool of boiling
phosphorus pentasulfide (P4 + 10 S -> P4S10). The reaction heat evaporates the product, which is
condensed, solidified and milled. The impurities of the feeds stay in the reactor as residue.
Reason: (1) US 5,198,202 A (Atochem, 1993) gives a complete continuous example of it: feeds,
temperatures, pressures, condenser cooling and heating power at 1000 kg/h; its phosphorus and
sulfur feeds (280 and 720 kg/h) are the stoichiometric ones within rounding. (2) US 2,794,705 A
(Monsanto, 1957) describes the same steps through to the mill, at 505-525 C. (3) The route takes
commercial feeds without a chemical pretreatment, so the inventory has no input left unknown.
Rejected: reaction of purified feeds below the boiling point without distillation. US 4,097,583 A
runs a stirred, cooled reactor at 365-400 C, but the feeds' impurities end up in the product, so
the phosphorus must be cleaned first: washed with sulfuric acid (US 3,342,552 A) or treated with
active carbon (US 4,664,896 A, which calls the acid wash corrosive and its spent acid a disposal
problem). No open source was found that gives the acid use and the spent acid of the wash per kg,
so that inventory would have a gap where this one has a sourced residue. It needs no reflux and a
less severe reactor; its heat has the same total, at a lower temperature.
Not covered: P4S3 and other phosphorus sulfides, dithiophosphates, the production of white
phosphorus.
Assumptions: the example is representative of an industrial plant (ASSUMED).

## D-002 Capacity, product and operating time (2026-12-24)
Decision: 18 kt/a (2250 kg/h) of packed P4S10 powder in 8000 h/a.
Reason: two of the three US plants of 1998 had 20,000 short t/a each (18.1 kt/a; US EPA 2000, table
1.2). The product is counted as pure P4S10 (27.87 wt% P); US 5,198,202 A reports 27.8-28.5 wt% P.
Assumptions: capacity and 8000 h/a ASSUMED for a generic plant.

## D-003 Feeds (2026-12-24)
Decision: phosphorus at 60 C and sulfur at 140 C, both liquid (US 5,198,202 A), in the ratio of
P4S10, at the battery limit; nitrogen from the site grid.
Reason: the example's conditions. Storage of phosphorus under water and of sulfur is outside.
Assumptions: feeds pure (ASSUMED). Commercial phosphorus holds organic impurities of the order of
100-3000 ppm (as organic carbon, US 4,664,896 A) and arsenic; they are not modelled (I-02).

## D-004 Reactor and condenser (2026-12-24)
Decision: a loop reactor at 520 C and about 1 bar absolute with a packed column on it; the vapour
condenses to liquid at 335 C against nitrogen of 4 bar entering at 320 C. All these values are
those of the example of US 5,198,202 A; the melting point is 288 C (561 K, Bulletin 689), so
the coolant cannot freeze the product.
Reason: a sourced and consistent set.
Rejected: a water-cooled or steam-raising condenser. A leak would put water on phosphorus
pentasulfide and give hydrogen sulfide (I-03 on steam from the nitrogen loop instead).
Assumptions: complete conversion of both feeds (ASSUMED); pressure drops neglected; loop nitrogen
leaving at 400 C (ASSUMED).

## D-005 Losses and solids (2026-12-24)
Decision: three explicit product losses, each also a stream:

| loss | per kg of product | basis |
|---|---|---|
| reactor residue (S6) | 0.23 g | still residue of one plant, 2.7 t/a (US EPA 2000, table 3.2) |
| off-spec product and dust (S18) | 2.9 g | scrap product of two plants, 6.55 and 61.2 t/a (table 3.3) |
| vapour with the vent nitrogen (S9) | 0.86 g | saturation at 335 C of the sweep (D-007) |

The flakes leave the roll at 208 C and are cooled to 80 C before milling (US 4,419,104 A, example
1); the powder is packed at 50 C.
Reason: the EPA's figures are the only open plant data. They are yearly amounts, and the document
gives capacities, not each plant's production; the 1998 demand (55,000 short t) over the sector's
capacity (85,000 short t) gives 11.7 kt/a for a 20,000 short t/a plant.
Assumptions: equal utilisation of the plants, demand equal to production, the two plants' scrap rates (which
differ almost tenfold) averaged, residue counted as P4S10, 50 C at packing (all ASSUMED). One cooling
curve; the slower cooling that gives low-reactivity grades is not modelled (I-04).

## D-006 Thermochemistry and heat balance (2026-12-24)
Decision: no property package (the toolchain has none for these substances). Enthalpies come from:

| state | source | value |
|---|---|---|
| P4S10, crystal, 298.15 K | US Bureau of Mines Bulletin 689, pp. 237-238 | formation from white phosphorus and orthorhombic sulfur -90.700 kcal/mol = -379.5 kJ/mol |
| P4S10, crystal and liquid | the same, enthalpy equations | fusion at 561 K 41.1 kJ/mol |
| P4S10, gas, 298.15 K | Kroeger and Karton (2019), computed | formation -215.4 kJ/mol |
| P4S10, gas, heat capacity | ASSUMED | 40 R times the share of the classical limit that JANAF P-017 gives for P4S3 |
| liquid P and S | JANAF P-004, S-001 | 60 and 140 C |

Other physical properties of `scripts/balance.py`:

| property | value | source | used for |
|---|---|---|---|
| nitrogen heat capacity, mill loop and its make-up, 25-65 C | 1.04 kJ/(kg K) | JANAF N-023: 29.12 J/(mol K) at 25 C, 29.17 at 77 C | flow of the mill's nitrogen, so K-201 and E-202 |
| nitrogen heat capacity, condenser loop, 320-400 C | 1.08 kJ/(kg K) | JANAF N-023, enthalpy difference, 30.32 J/(mol K) | flow of the loop, so K-101 |
| nitrogen heat capacity, sweep heated from 25 to 520 C | 1.07 kJ/(kg K) | the same, 29.96 J/(mol K) | reactor heat balance |
| nitrogen heat capacity, sweep cooled from 520 to 335 C | 1.10 kJ/(kg K) | the same, 30.77 J/(mol K) | condenser heat |
| liquid sulfur density, 140 C | 1788 kg/m3 | US Coast Guard CHRIS manual, sheet SXX (1999), table 9.20, interpolated | power of P-102 |
| liquid phosphorus density, 60 C | 1740 kg/m3 | ASSUMED: just below the 1745 kg/m3 at 44.4 C of KnowledgeDoor's Elements Handbook; no open value at 60 C was found | power of P-101 |

Nitrogen is taken as an ideal gas, at the loop's 4 bar too. The densities set only the feed pumps'
power, 0.4 kW of the plant's 179 kW: 5 % on the phosphorus density moves it by 0.006 kW.

Per mol of P4S10: the molten feeds to liquid product at 335 C release 280.5 kJ; vapour at 520 C to
liquid at 335 C releases 169.4 kJ. The reaction therefore gives more heat than the distillation
takes: 154 kW, taken up by returning 0.64 kg of condensate per kg distilled. US 2,794,705 A
describes the same means without a figure.
Checks: (1) the condenser's heat (0.175 kWh/kg) equals the enthalpy from feeds to condensate, less
the nitrogen, so it does not depend on the vapour's data; those only set the reflux. (2) The
derived heat of vaporisation at 520 C, 60 kJ/mol, is positive but about half of the 116 kJ/mol the slope of two
handbook vapour pressures gives; both have a weak basis, and dissociation of the vapour, if
any, is in neither (I-01). With 116 kJ/mol the reflux would be smaller.
Rejected: the enthalpy of formation -308.9 kJ/mol quoted in Gries et al. (2023), ACS Omega 8, 14034:
with the gas value it gives a negative heat of vaporisation at 520 C.
Heat use: 0.175 kWh/kg is available at 320 C and above, warm enough for steam. The base case
rejects it to cooling water. Steam sold from the plant would be a second product, whose allocation
belongs in a decision on the shared LCI mapping, outside #1457; inside the plant nothing needs
steam except the unmodelled tracing and sulfur melting (I-03).
Mill loop: the nitrogen circulated through the mill is its only coolant, so its flow follows from
the heat and the nitrogen's 1.04 kJ/(kg K): the mill's power (33.8 kW) and the solids from 80 to 50 C (13.0 kW), less the 0.8 kW the
make-up takes up. The nitrogen enters at 35 C, 10 K above the cooling water supply, and leaves with
the powder at 50 C. That takes 10.6 t/h, 4.7 kg per kg of product. The fan's 46.5 kW warm it further
to 65 C before the cooler, which removes all of it (92 kW). A fixed 1 kg/kg, used at first, would
have needed nitrogen at about -36 C.
Rejected for the mill: a water jacket (water next to the product, D-009) and chilled water (a second
utility, for a smaller fan); cooling the flakes below the sourced 80 C helps little, as the mill
makes most of the heat.
Assumptions: the reactor's electric heating equals its wall losses; heat of the scrubber and of
the residue left out; the mill loop's temperatures, gas and powder leaving at the same temperature,
no heat loss from the loop; the density of liquid phosphorus (all ASSUMED).

## D-007 Nitrogen and vent scrubbing (2026-12-24)
Decision: nitrogen of 10 kg/t through the reactor and 50 kg/t into the milling loop. Both leave
through a caustic scrubber, where P4S10 vapour becomes disodium phosphate and sodium
hydrosulfide; 1 % of its sulfur leaves as hydrogen sulfide (6.6 mg per kg of product). The
effluent is 93 g/kg, from the scrubber water of two plants (US EPA 2000, table 3.5).
Reason: US 2,794,705 A blankets the plant with nitrogen; the EPA document describes caustic
scrubbing; US 4,301,014 A describes the hydrolysis products.
Assumptions: both nitrogen rates, the split of products, 1 % slip, 20 % caustic excess, vent at 35 C
saturated with water, no dust and no sulfur dioxide in the vent (all ASSUMED).

## D-008 Utilities and electricity (2026-12-24)
Decision: electricity built up by equipment group, 0.0795 kWh per kg of product:

| group | kWh/kg | basis |
|---|---|---|
| reactor heating | 0.0250 | 20 + 5 kW installed at 1000 kg/h (US 5,198,202 A), taken as running |
| milling | 0.0150 | ASSUMED, impact mill on a brittle solid |
| condenser nitrogen loop fan | 0.0137 | 10 kPa, efficiency 0.65 (ASSUMED) |
| inert gas loop fan | 0.0207 | flow from the heat balance (D-006); 10 kPa, efficiency 0.60 (ASSUMED) |
| roll, flake cooler | 0.0040 | 3 + 1 kWh/t (ASSUMED) |
| scrubber, feed pumps | 0.0012 | heads and efficiencies ASSUMED |

The library's Tier 0 estimate `phosphorus-pentasulfide-phosphorus-sulfur` ASSUMES 0.1 kWh/kg; the
build-up gives about 80 % of it. Heat tracing of melt lines, lighting and storage are not in it (I-06).
Cooling water 25/35 C.
Assumptions: as marked; utility levels ASSUMED.

## D-009 Hazards (2026-12-24)
Decision: name the hazards that shaped the concept; no HAZOP at this stage.
- White phosphorus ignites by itself in air. It arrives molten under water; its lines are purged
  with nitrogen.
- Phosphorus pentasulfide reacts with water and moist air to hydrogen sulfide, toxic and flammable
  (NOAA CAMEO 7444). Hence the nitrogen-cooled condenser and nitrogen over all solids. The scrubber
  is the one place where water and vapour meet on purpose; back-flow of moisture must be prevented,
  and its liquor must never turn acid.
- The dust is explosive in air and the autoignition temperature is 142 C, below the 208 C of the
  flakes: roll, cooler, mill, filter and packing need nitrogen, oxygen monitoring and earthing. The
  chill roll is water-cooled; a leaking roll gives hydrogen sulfide.
- The reactor holds a boiling, flammable melt at 520 C; its leak ignites and forms sulfur dioxide and
  phosphorus oxides.

## D-010 LCI and mappings (2026-12-24)
Decision: gate-to-gate per kg of packed product, cut-off, preliminary. Sulfur links to
sulfur-recovery-1 (liquid sulfur; the library has no sulfur market), caustic soda to
chlor-alkali-1, phosphorus to the shared `phosphorus` entry (no library process makes it), water,
incineration and wastewater to shared entries, nitrogen to asu-1's gaseous product (grade
`nitrogen/gan-8barg-10ppm`; 10 ppm oxygen suits inerting), pinned because the shared entry is
liquid nitrogen by road. Nitrogen and water vapour in the vent
carry no burden; hydrogen sulfide is an emission to air.
Reason: each has a fitting producer or shared entry; reasons per exchange in `lca/mappings.yaml`.
The incineration entry counts support fuel and power only. The sulfur dioxide and phosphorus oxides
of burning 3.1 g of P4S10 per kg, and the reagents that catch them, are not in it: a gap (I-07).
Not done here: the shared mapping of `phosphorus-pentasulfide` still points to the Tier 0
estimate; replacing it is a follow-up (#1457 leaves `lci/` unchanged).
Assumptions: 25 a service life ASSUMED; no construction inventory; tote bins, their washing (US EPA
2000 reports it) and the storages outside the boundary.

## Assumed values (ASSUMED), with the decision that holds each

| # | value | decision |
|---|---|---|
| A-01 | the patent example stands for an industrial plant | D-001 |
| A-02 | 18 kt/a, 8000 h/a | D-002 |
| A-03 | pure feeds, exact feed ratio, complete conversion, product pure P4S10 | D-003, D-004 |
| A-04 | battery-limit pressures, ambient temperatures of nitrogen, caustic and water | D-003, D-007 |
| A-05 | loop nitrogen returns at 400 C | D-004 |
| A-06 | production of the US plants in 1998 from the sector's utilisation (scales residue, off-spec, effluent) | D-005 |
| A-07 | scrap rates of two plants averaged; residue counted as P4S10 | D-005 |
| A-08 | powder packed at 50 C | D-005 |
| A-09 | heat capacity of P4S10 vapour | D-006 |
| A-10 | electric heating equals the reactor's wall losses; heat of scrubber and residue left out | D-006 |
| A-11 | nitrogen 10 + 50 kg/t | D-007 |
| A-12 | hydrogen sulfide slip 1 %, caustic excess 20 %, hydrolysis products, vent 35 C | D-007 |
| A-13 | no dust and no sulfur dioxide in the vent | D-007 |
| A-14 | mill 15, roll 3, flake cooler 1 kWh/t | D-008 |
| A-15 | fan pressures and efficiencies; pump heads and efficiencies; scrubber circulation | D-008 |
| A-16 | cooling water 25/35 C, 5 K approach | D-008 |
| A-17 | 25 a service life | D-010 |
| A-18 | mill loop: nitrogen 35 C in, 50 C out with the powder, no heat loss | D-006 |
| A-19 | density of liquid phosphorus at 60 C, 1740 kg/m3 | D-006 |

How much rests on assumptions: phosphorus and sulfur are stoichiometry plus 0.4 % of losses, so
A-06 hardly moves them; the cooling rests on cited enthalpies except the electric part; the
electricity is ASSUMED except the reactor heating; nitrogen is ASSUMED entirely.

## Open items

- I-01 Measured vapour enthalpy and dissociation of P4S10 near its boiling point (reflux, column size).
- I-02 Impurities: organics and arsenic of the phosphorus, ash of the sulfur; the composition of the residue.
- I-03 Heat recovery: 0.175 kWh/kg at 320 C and above from the nitrogen loop could raise steam for
  tracing and sulfur melting or for export; needs the site's steam balance and an allocation.
- I-04 Reactivity grades: slow cooling of flakes (US 4,419,104 A) and blending (US 4,248,602 A).
- I-05 Control and safety: feed ratio, oxygen in the inert loops, back-flow from the scrubber,
  explosion protection; HAZOP.
- I-06 Heat tracing, storages, tote washing, buildings: not in the electricity or water.
- I-07 Combustion products (sulfur dioxide, phosphorus oxides) of the incinerated residue and scrap.
- I-08 Equipment sizes: the patent's reactor makes 1000 kg/h; two or three are needed, or a scale-up.
- I-09 Market data: only the US capacity and demand of 1998 were found in open sources.
