# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Heat rejection from site cooling water in an open recirculating system with a wet cooling tower,
a site utility of the library (issues ChemE-as-Code/process-library#45 and #123). Concept stage,
Tier 2: design basis, a balanced BFD/PFD with a balance script for the tower's heat and water
balance, and a preliminary gate-to-gate LCI that replaces the hand-written Tier 1 dataset of the
same id, product and basis. Out of scope: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 13392768 with the core pin 1.13.0. The entry was a
manifest with a Tier 1 dataset (`lca/datasets/cooling-tower-evaporative-25-35.yaml`, version
0.1.0: the same air-side energy balance, every design parameter ASSUMED: 4 cycles, 0.01 % drift,
30 m pump head, 150 Pa fan). Template: `power-generation-1` (its wet cooling tower step) and
`demineralised-water-1` (a utility as an engineering project).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission (2001) Integrated Pollution Prevention and Control, Reference Document on the application of Best Available Techniques to Industrial Cooling Systems (ICS BREF), December 2001; read in the copy at https://aida.ineris.fr/sites/aida/files/documents-bref/cvs_bref_1201.pdf | Executive summary p. x: BAT is drift eliminators that keep drift below 0.01 % of the recirculating flow. Section 3.2.2, p. 68: a once-through reference of 100 m3/h per MWth at 3 bar needs about 10 kWe/MWth at 75 % pumping efficiency; a cooling tower system needs about 4.5 bar more (a lift of e.g. 8 m and about 7 mwg over the nozzles) and 15 kWe/MWth; fans 15 kWe/MWth, 5 kWe/MWth a year when run 4 summer months. Table 3.2, p. 69: open wet cooling tower, pumps 15 (13-17), fans 5, direct total 20 kWe/MWth; the table's data are an example, not exact. Table 3.3, p. 72: open wet cooling tower 2 m3/h per MWth of water use at a 10 K range and 2 to 4 cycles of concentration. p. 77: a 10 K rise needs about 86 m3/h per MWth; the latent heat of evaporation about 2500 kJ/kg at 20 degC. Annex V, p. 192: evaporation 1.8 % of the circulation per 10 K of cooling. Annex XI.3.1, pp. 253-255: a 152 MWth open recirculating system, evaporation 1.3 m3/h per MWth, blowdown about 0.3 m3/h per MWth with a side-stream filter; sodium hypochlorite shock dosing of 1 litre of 15 % solution per MWth. Table 3.8, p. 83 (a Dutch inventory): active chlorine used as hypochlorite in wet cooling systems, kg per MWth per year: recirculating systems on fresh or salt water 200 (20-850), on other water sources 400 (20-1825); once-through systems on fresh water 85 (10-155) | read; EU document, facts only | D-002 to D-006, D-008, benchmarks |
| SRC-2 | Wagner and Pruss (2002), IAPWS-95, and Herrmann, Kretzschmar and Gatley (2009), ASHRAE RP-1485 humid air, both evaluated with CoolProp 8.0.0 (Bell et al. 2014) | water at 25 and 35 degC 105.058 and 146.853 kJ/kg (250 kPa(a)), 15 degC 63.267 kJ/kg (300 kPa(a)); air at 20 degC, 60 % RH 42.375 kJ/kg dry air, w 0.008773; saturated at 30 degC 100.011 kJ/kg dry air, w 0.027333 | computed in this work (scripts/balance.py) | D-003 |
| SRC-3 | processes/utility-wwtp, asu-1 (this library) | the blowdown's treatment; asu-1's 25/35 degC cooling water, the Tier 1 basis | library, internal | D-002, D-008 |

Searched and not found openly (2026-12-03): a full cooling water treatment programme (scale and
corrosion inhibitor and acid doses per m3 of make-up or per MWh) with its conditions. For the
biocide, SRC-1 Table 3.8 bounds the hypochlorite: 200 (20-850) kg of active chlorine per MWth
per year in recirculating systems, which at full load for 8760 h a year (ASSUMED) is about 0.023
(0.002 to 0.097) kg of active chlorine per MWh of heat rejected; SRC-1 also gives one worked
example of shock dosing.

## D-001 Route and boundary (2026-12-03)
Decision: an open recirculating cooling water system with a mechanical-draught wet cooling tower
(film fill, drift eliminators, fans), circulating pumps and the users' supply and return headers;
raw-water make-up, blowdown to the site's wastewater treatment. Boundary: the tower, its basin,
the pumps and the headers; the users' coolers are where the service is delivered (U101, lumped).

Why: the Tier 1 dataset's route and basis, which 223 consumer exchanges link (D-008); SRC-1
names the open wet tower the common choice where water is limited.

Rejected: once-through cooling (needs a river, 86 m3/h per MWth withdrawn, SRC-1 Table 3.3),
hybrid and dry towers (more electricity, less water): variants with their own datasets.

## D-002 Duty, temperatures and the product (2026-12-03)
Decision: 10 MW taken from the users (ASSUMED size; the LCI is per kWh), cooling water supplied
at 25 degC and returned at 35 degC (the Tier 1 basis, as asu-1; the 10 K range of SRC-1's
references), 8000 h/a. Circulating 861 333 kg/h (86.4 m3/h per MWth, SRC-1: about 86).
The product is the service, heat rejected in kWh (D-007).

## D-003 Heat and water balance of the tower (2026-12-03)
Decision: the dry air flow follows from the tower's heat balance (scripts/balance.py): the
users' 10 MW and the pumps' work (which ends up in the water) leave with the air, which enters at
the design ambient (20 degC, 60 % RH, ASSUMED, TODO the site's design wet bulb) and leaves
saturated at 30 degC (ASSUMED, 5 K below the return water, TODO a tower rating); make-up enters
at 15 degC, blowdown and drift leave at 25 degC. Evaporation is the air flow times its humidity
pick-up: 11.92 t/h, 1.19 kg per kWh, 1.38 % of the circulation per 10 K. 78 % of the heat leaves
as latent heat, the rest as the air's sensible heat; SRC-1's 1.8 % per 10 K and its 1.3 m3/h per
MWth example are higher (benchmarks/utilities.yaml): a warmer or more humid design day raises the
evaporation toward the all-latent value.

## D-004 Cycles, make-up and blowdown (2026-12-03)
Decision: 3 cycles of concentration (make-up over blowdown plus drift), the middle of SRC-1's 2
to 4 for an open wet tower (Table 3.3) (Tier 1: 4, ASSUMED). Make-up = evaporation x 3 / 2 =
17.88 t/h, 1.79 kg per kWh (SRC-1 Table 3.3: 2 m3/h per MWth); blowdown 5.88 t/h, 0.59 kg per
kWh. The make-up is raw surface water at 15 degC, a water resource of unspecified natural origin
(as Tier 1); its pretreatment and its salts are not modelled (a cut-off and an emission
exclusion in lca/lca.yaml).

## D-005 Drift (2026-12-03)
Decision: drift 0.01 % of the circulation, SRC-1's BAT limit with drift eliminators (Tier 1: the
same value, ASSUMED): 86.1 kg/h, 8.6 g per kWh, to air as water. The salts and biocide the
droplets carry are not modelled (an emission exclusion).

## D-006 Pumps and fans (2026-12-03)
Decision: circulating pumps at 450 kPa (SRC-1 section 3.2.2: about 4.5 bar for a tower system) and
0.75 (SRC-1's pumping efficiency): 144.0 kW, 14.4 kWe/MWth, inside SRC-1 Table 3.2's 13 to 17;
fans 5 kWe/MWth, the year average of SRC-1 Table 3.2 (15 kWe/MWth while running, 4 summer months
a year). Together 19.4 kWh per MWh (Tier 1: 13.1, from an ASSUMED 30 m head and 150 Pa fan; the
BREF's direct total is 20).

The fans' 5 kWe/MWth is a year average of a Dutch climate, while the evaporation is taken at one
design day (D-003): a site where the fans run all year would add up to 10 kWh per MWh.

Rejected: the fans' 15 kWe/MWth all year (it would assume a hot climate for the fans but not for
the evaporation), and a fan power from an ASSUMED pressure rise (Tier 1), now that SRC-1 gives a
figure.

## D-007 The service as the reference product (2026-12-03)
Decision: the reference product is the heat rejected for the users, kWh, an energy stream Q1 from
the tower to the terminal `heat-rejected` (category utility, cooling water 25/35 degC, carrier
cold at 25 degC), key `product:heat-rejected` as in the Tier 1 dataset; the users' heat enters as
the energy feed USERS (Q0, equal to Q1), `free` in the LCA. The pumps' work, rejected with it, is
not part of the service.

Why: consumers count their cooling as an output of heat to cooling water in kWh (`product:CW`
with the registry slug cooling-water), which the build links to this dataset's product per kWh;
the key, unit and carrier must stay as they were. The flowsheet draws the service as a flow out of
the tower to the users' terminal (core's terminals are sinks for products, L-2).

## D-008 Preliminary gate-to-gate LCI and its links (2026-12-03)
Decision: `cheme assess lca --write` from the flowsheet (lca/lca.yaml), per MWh rejected, keeping
the dataset id `cooling-tower-evaporative-25-35` (the flowsheet title "Cooling tower evaporative
25-35"), the product key and unit. The Tier 1 dataset of the same product is removed (its basis
is the Starting point above). Links in the Atlas build: feed:POWER to grid electricity (medium
voltage); product:BD to wastewater (with prefer_atlas the library's utility-wwtp); the make-up as
the elementary resource `Water, unspecified natural origin`; evaporation and drift as water to
air. Consumers: 223 exchanges in 221 activities of 130 processes (the other utilities among them)
link it through the slug cooling-water, the same set before and after; none pins it by path.

The water treatment chemicals (biocide such as sodium hypochlorite, scale and corrosion inhibitors,
acid for pH) are a recorded cut-off in the dataset (`cutoff:treatment-chemicals`), not a zero: no
full treatment programme was found openly (Source register). The biocide is bounded by SRC-1 Table
3.8 at about 0.023 (0.002 to 0.097) kg of active chlorine per MWh of heat rejected (8760 h a year
ASSUMED), small beside the 19.4 kWh of electricity per MWh; it stays a documented exclusion rather
than an exchange, because the dose depends on the make-up water and the inhibitors and acid have no
open figure.

What changes per kWh rejected (Tier 1 0.1.0 -> Tier 2 0.2.0): electricity 13.09 -> 19.40 Wh
(+48 %), make-up 1.571 -> 1.788 kg (+14 %, 3 instead of 4 cycles), evaporation 1.178 -> 1.192 kg
(+1.2 %, the pumps' heat), drift unchanged 8.6 g, blowdown 0.384 -> 0.588 kg (+53 %).

## D-009 Id and family (2026-12-03)
Kept: id `utility-cooling-tower`, family utilities, coverage entry cooling-water (tier 1 -> 2),
publication public CC-BY-4.0.

## D-010 Hazard screening (2026-12-03)
Concept-stage screening, not a HAZOP: Legionella in the drift is the main public health hazard of
a wet tower (SRC-1 lists drift eliminators and a biocide programme as its control); biocides and
acid are hazardous chemicals to store and dose; rotating fans and work at height on the tower;
no flammable or toxic process fluid is in the circuit unless a user's cooler leaks into it, which
the return water's monitoring has to detect.

## Method and dependency table

| quantity | how | provenance |
|---|---|---|
| pump outlet and return flows | core pass-through | calculated |
| water and humid-air states, air flow, evaporation, drift, blowdown, make-up, powers | scripts/balance.py | assumed, script named |

## Core features used (core 1.13.0)

Pass-through propagation, utility terminals with a cold carrier, energy streams as a product,
`cheme assess lca --write` with cut-off entries and dataset documentation.

## Core limits hit (each a candidate core issue)

- L-1 No property package for water or humid air and no cooling-tower step: the tower's heat and
  water balance comes from scripts/balance.py (IAPWS-95 and ASHRAE RP-1485 via CoolProp). Core
  issue #414 covers water-steam steps; a comment for a cooling-tower step was prepared but could
  not be posted (permission denied in the run).
- L-2 A service whose object enters the plant (heat taken from users) can only be a product as a
  flow to a sink: drawn as the service delivered (D-007).

## Open inputs

The site's design wet bulb and climate; a tower rating (approach, air flow, fan power); the make-up
analysis and the treatment programme (cycles, chemicals).
