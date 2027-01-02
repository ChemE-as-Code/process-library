# Coal ammonia design decisions

## D-1 Route and boundary

ASSUMED 1000 t/d liquid NH3 from issue #3090 for a single illustrative train.
GLO and 2027 denote a generic study and year of preparation. The
[IEA roadmap](https://www.fertilizer.org/wp-content/uploads/2023/03/2021_IEA_Ammonia-Technology-Roadmap.pdf),
chapter 1, PDF pp. 31 and 36, puts coal at
26% of 2020 output and describes oxygen supply, gasification, shift and acid gas
cleanup. No methanol-coal-1 exists in this revision. Adopt the slurry-fed,
oxygen-blown entrained gasifier, direct quench and cold methanol regeneration
of [brief 1305](../../docs/discovery/1305-coal-gasification.md), Product and route
and Screening balance. Full sour shift maximises hydrogen for ammonia.

No named urea consumer exists here, so all separated fossil CO2 vents even
though it could supply urea synthesis. External Claus takes the acid gas.
Slag disposal and sour water treatment are outside. No credits. The
[DOE polygeneration study](https://netl.doe.gov/sites/default/files/2020-05/AST_Coal%20First_Design_Basis_13May2020_PUBLIC.pdf)
p. 5 couples ammonia with dispatchable power, so its scale cannot establish
a dedicated plant basis. NETL Gasifipedia returned an error page. OPEN
are IPCC 2006 vol. 3 §3.2 (access challenge) and LVIC-AAF chapter 2
(empty response). Heavy-oil partial oxidation could inform downstream cleanup
but its hydrogen content and ash burden preclude transferring fuel demand.

## D-2 Balance

Retain the brief's ASSUMED dry bituminous surrogate and rounded atomic masses
(C 12, H 1, O 16, N 14, S 32 kg/kmol, plus Si 28 to represent inert ash as
silica). On 1650 kg dry feed, 150 kg ash exits unchanged. Of 120 kmol water,
21 react in the gasifier and 90 in shift. ASSUMED internal steam raising
from recovered heat replaces purchased steam to match the water-only boundary.
The brief's 90 CO and 60 H2 become 150 H2, with 100 CO2 in total.
All sulfur leaves as H2S.

The [DOE-hosted study, “Ammonia synthesis using Purox synthesis gas”](https://www.osti.gov/servlets/purl/6867642#page=116)
describes washing CO and hydrocarbons from coal-derived gas with liquid
nitrogen. Use that purification principle only. ASSUMED all makeup nitrogen
arrives as liquid to simplify supply accounting. Splitting the duty between
liquid wash and gaseous trim could reduce upstream liquefaction demand.
The Atlas export links both ASU feeds through their grade markets to
asu-1, without sizing the number of air separation trains.

The coal supplies one of the 50 kmol N2 needed
to make 100 kmol NH3. Ideal cold methanol removal and drying leave no
trace species for the nitrogen wash to reject, so its net effect is addition
of 49 kmol N2. ASSUMED pure feeds and complete recovery give a lower bound
on consumption. The script checks six elements and total mass per block.

## D-3 Conditions and energy

All stream conditions ASSUMED. Use ambient receipt and discharge (298 K,
101 kPa absolute), except hot slag and condensate after cooling and
slight acid gas overpressure for transfer. Use [asu-1](../asu-1/process.yaml)
GOXP and LIN as supply grades, approximating delivery at 3100 kPa and
cryogenic storage at 80 K and 150 kPa respectively. Pump LIN inside the wash.
Allow successive losses to 2800, 2700, 2500 and 2400 kPa to avoid gas
recompression before synthesis. S5 and S6 represent hot quenched gas and
intercooled shift discharge near 525 K to carry steam. S10 represents
cold scrubber discharge before deeper chilling, S12 warmed gas after cold recovery.

Reuse [ammonia-1](../ammonia-1/DESIGN.md) D-011 and D-002 inside LOOP.
Compress to 14.6 MPa, circulate at 15.5 MPa over iron, recover heat,
chill to 263 K, recycle uncondensed gas and flash to refrigerated liquid
at 240.15 K and 110 kPa. No purge in the inert-free limit. Conversion
is overall across the recycle boundary. ASSUMED aggregate electricity
600 kWh/t on LOOP covers the whole site. As a scale check, ideal isothermal
compression of 200 kmol at 298 K from 2.4 to 14.6 MPa takes about 146 kWh/t
(nRT ln pressure ratio divided by 1.7 t). Allow roughly four times this
for inefficiency, circulation, refrigeration and auxiliaries pending sizing.

Both indicators fall below the IEA chapter 1 BAT comparison (PDF p. 35).
Direct CO2 is 2.59 versus 3.2 t/t with perfect recovery and no fired utilities.
Power is 2.16 versus 3.7 GJ/t with air separation external. Neither difference
demonstrates better performance. Heat recovery, cooling and steam sufficiency
remain OPEN, including the unassigned GAS and WGS duties.
