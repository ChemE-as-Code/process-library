# Urea by ammonia self-stripping — design decisions

## Evidence

* [EC JRC, LVIC-AAF BREF (2007), chapter 8](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2022-03/LVIC-AAF.pdf).
  The direct link redirected to a service outage. Read the indexed PDF,
  §8.4.3 Table 8.15 (p. 341) and Tables 8.4–8.6 (pp. 328–330).
  The first defines the route and the others give the Brunsbüttel comparisons.
* [US8129565B2, Description §2, Prior Art](https://patents.google.com/patent/US8129565B2/en).
  The steam-heated thermal stripper needs no added gas. The cited typical
  150–160 bar supports the pressure. Use the BREF example's 3.5 molar
  NH3/CO2 even though this exceeds the patent's usual 3.2–3.4.
* OPEN — no independent open paper verified for conversion at this composition.
  [IPCC 2006 Vol. 3 Ch. 3](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/3_Volume3/V3_3_Ch3_Chemical_Industry.pdf)
  returned HTTP 403. Carbon below follows the element balance.

## D-001 to D-004 — comparison boundary

Use the requested 2,000 t/d and the [urea-1 basis](../urea-1/DESIGN.md)
(D-001 to D-004) to isolate synthesis changes. ASSUMED 8,000 h/a allows
maintenance. Site, 60% turndown and 25-year life are planning placeholders.
Retain its ASSUMED 0.8% biuret and 0.3% moisture for a comparable grade.
Buy pure liquid NH3 and wet CO2 (98.5 mol%, remainder water and inert gas)
at the same battery limits. Passivation air is an ASSUMED allowance for
corrosion control. Gas impurities and passivation requirements remain OPEN.

## D-005 and D-006 — synthesis and recovery

Set 150 bar, 170 °C and N/C 3.5 from Table 8.15. ASSUMED 65% conversion
is the midpoint of the general 50–80% interval in §8.2.1, p. 324.
Retain H2O/C 0.45 to compare at fixed dilution. On a molar basis divide
gross urea formation by conversion to size S15. Carry dissolved carbamate
as NH3 and CO2 equivalents. E102 lumps feed mixing and condensation.
S6 enters there, leaving only S11 as material feed to E101.

ASSUMED E101 retains 25% of residual NH3 and 32% of residual CO2
to represent preferential loss of excess volatile ammonia with most
carbamate recovered at pressure. Retain 85% of water as in the common
wet loop. Lump pre-decomposition into the 17 bar flash. Assign 60% of the
remaining removal to this first large pressure drop and the rest to the
heated 4.5 bar rectifier. These splits give substantial recycle at both
levels without fitting plant data. S17 and S22 let down to common 3 bar
recovery in E201. S30 returns through P102 and the HP scrubber. Separate
MP ammonia recovery and its heat integration are OPEN. All intermediate
temperatures and pressure margins are ASSUMED for hot flashes, cooling
before absorption and positive pump head. The balance carries ppm urea
back with absorber water and subtracts it from gross reactor production.
The HP loop closes within 1e-9 kmol/h per component before rounding.

## D-007 to D-009 — shared downstream model

Adopt [urea-1 D-006 to D-009](../urea-1/DESIGN.md) and its script assumptions
for comparable downstream equipment. These include the HP scrubber slip
fractions to purge inerts, 70% solution to vacuum evaporation, 95% after
the first effect, formation of all biuret in the final effect, and a
prill cooling air balance with half the air heating available for scrubber
evaporation. ASSUMED heat capacities and latent heats approximate sensible
and phase duties. No qualified reactive property model is used.
The condensate target (BREF Table 8.8) and 70 g/t LP ammonia slip
(Table 8.10) are ASSUMED CO2-route proxies for similar cleanup. Two
desorbers and hydrolysis target 1 ppm each of ammonia and urea in treated
water. Scrubbed dust and ammonia targets of 35 and 30 mg/Nm³ are ASSUMED
within the §8.5 BAT intervals (Table 8.20). Fugitive losses remain OPEN.

## D-010 and D-016 — utilities per tonne of prills

* Steam matches by construction at reported precision. The strict KPI
  falls outside by 0.00034 kg/t because S51 rounds to 83,333.3 kg/h. Table 8.5 gives 850 kg/t. ASSUMED
  saturated 24 bar as in urea-1 for comparable heat delivery (1,836 kJ/kg).
  Charge the second effect and hydrolyser first and assign the rest to E101.
* Electricity is outside Table 8.6 at 98.8 versus 115 kWh/t including CO2
  compression. The four intercooled stages account for 83.7 kWh/t. The
  remaining 15.1 is below the reported 21–23 without compression. The
  shaft estimates omit motor losses, vacuum and scrubber drives.
* Cooling falls below Table 8.4 at 71.6 versus 75 m³/t. ASSUMED 10 K rise
  and 4.18 MJ/(m³ K). The reported volume would need about 9.54 K.
  Transfer the 24.891 MW material enthalpy release from urea-1 D-016
  because external material states and flows are unchanged. Add imported
  heat and shaft work. Q15 assigns the unlocated 16.39 MW to cooling.
  ASSUMED adiabatic MP flash and LP heat recovery from E102 give no
  export credit. Drive efficiencies, decomposition heat, feed heating and
  condensate duties use the same screening approximations as urea-1
  D-010 and D-016. Temperature feasibility and equipment duties remain OPEN.

## D-011, D-014 and D-018 — inventory

One kg of prills at storage is the reference flow. Treated water earns
no credit. Atlas links NH3 to ammonia-1. Its CO2V is a vent, so use the
shared CO2 background for bought gas. Resolving ammonia-plant vent
diversion is OPEN before combining the plants in a physical site model.
No negative emission is booked. Product carbon corresponds to
44.0095 × (0.989 / 60.0553 + 2 × 0.008 / 103.0798) kg CO2 per kg of
prills, about 0.732. Only vented CO2 is a direct CO2 emission. Field
release is outside this boundary. Core's unlinked flows remain visible
in the gap report. Uncertainty factors follow urea-1 for comparability.
