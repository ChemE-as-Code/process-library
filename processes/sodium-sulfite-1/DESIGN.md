# Sodium sulfite design basis

## Source register

[US 4,003,985](https://patents.justia.com/patent/4003985), Example I,
reports concurrent soda ash addition and SO2 absorption at pH 7.2–7.5
and 50–75 °C. Select 60 °C and target pH 7.35. Approximate the sampled
liquor by 24 mass % Na2SO3 and adopt the reported 98.2 mass % dry
product assay. The description of centrifuge 9, return line 11 and dryer
12 supports liquor recycle and thermal drying. The discussion of evaporative
purification before Example II gives 102–104 °C at boiling.

The patent crystallises directly during absorption. Applying the boiling
range to a separate concentrator at 103 °C is an ASSUMED adaptation.
The absorber discharge can already contain solids. The integrated train's
deployment is unverified. No industrial balance or numerical dryer setpoint
was established. All remaining operating values and splits below and in
scripts/balance.py are ASSUMED. No encyclopedia design data are used.

## Boundary and closure

One continuous train produces 1000 kg/h for 8000 h/a at nominal atmospheric
pressure. Supply light soda ash from soda-ash-1 as pure carbonate and
liquid sulfur from sulfur-recovery-1 as elemental S. Ignore feed impurities
and potential changes in dispersion relative to dense ash. Burn completely
in dry 21 mol % oxygen air with 25% excess, giving 16.8 mol % SO2.
Cool boiler exhaust from 350 to 80 °C. Capture 99% in R101. T101 captures
90% of the remainder using a diverted portion of the incoming ash and water
before mixing in R101. Return the resulting sulfite and vent 0.521 kg/h SO2.
Verify actual stack limits and the need for additional polishing before scale-up.

Electrolyte steps use specified splits. No equilibrium calculation establishes
pH, supersaturation, crystal size or bisulfite speciation. Represent all
non-assay solids as sodium sulfate from oxidation by residual oxygen.
Of 20 kg/h sulfate, 18 leave with product and 2 in a 100 kg/h purge
containing 24 kg/h sulfite. Recycle 1000 kg/h of the same liquor. The
centrifuge split includes cooling to 60 °C with passive losses. Lump cake
salts together and remove the last 50 kg/h water by indirect steam drying
to 80 °C solids. Ignore dust, entrainment and further oxidation in drying.
Confirm sulfur handling, gas containment and purge oxidation before design.

Rounded formula masses in the script give 0.841 kg ash, 0.254 kg S and
0.349 kg CO2 per kg pure Na2SO3 at perfect yield. Sulfate formation and
purge raise carbonate demand and CO2. Stack slip also raises sulfur use.
Per kg of saleable salt these become 0.861, 0.261 and 0.357 kg respectively.
The script checks every unit to 1e-8 kg/h total and 1e-8 kmol atoms/h
for Na, S, C and O. Water leaves as 74 kg/h purge water, 1476 kg/h
evaporator vapour and 50 kg/h dryer vapour from 1600 kg/h makeup.

## Heat and inventory

ASSUMED rounded thermal properties for screening. At 2260 kJ/kg the
evaporation floor is 927 kW. Heating the feed by 43 K at 3 kJ/kg/K for
retained slurry and 4.2 for evaporated water brings this to 1078 kW.
Recover 65% of 297 MJ/kmol sulfur burnt as 436 kW internal steam.
Remaining heat leaves with hot gas and boiler losses. No export or credit.
Use gas heat capacity 1.05 kJ/kg/K and scrubber duty 100 MJ/kmol SO2
absorbed. Main neutralisation heat and ambient losses are unresolved,
with no credit against evaporation. Dryer efficiency of 75% bundles
sensible heating and losses. Total imported steam is 0.684 kWh/kg,
below the ASSUMED 1.0 in the library's open Tier 0 activity
`sodium-sulfite-soda-ash-sulfur-dioxide` because of recovery (1.120
without it). Retain its ASSUMED 0.1 kWh/kg for all drives at R101.
Replace with equipment loads when available.

Report mineral carbonate carbon as non-biogenic CO2 under the fossil
inventory convention when liberated here. The feed carries upstream
manufacturing burdens only. No second charge for embedded carbon.
Purge treatment is generic and excludes dedicated pretreatment sizing.
The gate excludes delivery, packaging, construction and customer use.
