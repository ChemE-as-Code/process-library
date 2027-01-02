# Diaphragm design decisions

## D1 · Throughput and liquor

ASSUMED 100 kt/a Cl2 over 8000 h for comparison with chlor-alkali-1.
Use non-asbestos diaphragms and once-through brine. EU JRC
[Chlor-alkali BREF (2014)](https://publications.jrc.ec.europa.eu/repository/bitstream/JRC91156/cak_bref_102014.pdf)
§2.3 (discussion preceding Fig. 2.5) gives 10–12% NaOH and 15–17% salt.
ASSUMED 10.5 and 15% respectively to keep inlet brine near saturation.
Use three effects with crystal withdrawal and recycle, leaving 1% salt
in 50% caustic (§2.7, discussion of triple-effect evaporation). Table 3.11
median 2.627 kg steam/kg dry NaOH sets the duty. ASSUMED MP steam
at 10 bar delivers 2000 kJ/kg as a rounded condensation allowance.

## D2 · Primary treatment, cell and gas trains

Reuse [the membrane design](../chlor-alkali-1/DESIGN.md) at reduced resolution.
Component masses and reaction definitions follow its materials and reactions files.
ASSUMED 3 g CaSO4/kg pure salt as a single hardness surrogate for rock salt.
Apply stoichiometric soda ash and perfect filtration (BREF §2.5.3).
Carry sulfate through to separate dry solids in the final effect (§2.7).
No resin polishing or depleted anolyte loop. Both solid cuts are ASSUMED
dry to avoid guessing cake entrainment. Return all process condensates.

ASSUMED 97% chlorine current efficiency with the balance splitting water
to give about 1.5 mol% oxygen in dry gas, within §2.3's 0.5–2%.
Independent open paper for this efficiency OPEN. Use measured fleet
statistics directly for AC rather than inferring power from efficiency.
BREF Table 3.9 gives 2.9–3.6 V across diaphragm installations and
2621–3134 AC kWh/t. Use the median 2770 including rectification.
Table 3.12 adds 177 kWh/t median for auxiliaries (lumped at saturation
except ASSUMED 10 for the low pressure hydrogen blower) and 8–200
for liquefaction. ASSUMED 60 for refrigeration near its median of 53.
These include compressor loads. No independent heat balance.

ASSUMED 363 K cell outlets and 105 kPa near atmospheric operation,
308 K elsewhere as a cooled battery limit placeholder, except liquid
chlorine at 263 K and 400 kPa for refrigerated delivery. Use membrane
route discharge pressures (hydrogen 140 kPa). ASSUMED 4 and 3 t/h
water on chlorine and hydrogen as comparable wet gas loads for similar
molar production. Return all but 200 kg/h from chlorine cooling to
the dissolver. ASSUMED 200 kg/h 98% drying acid (16 kg/t, comparable
to the membrane allowance) takes this remainder to about 49% strength.
Ideal dry H2 and complete chlorine condensation with pure oxygen vent
are limiting splits. Actual moisture, tail gas absorption and purge
losses OPEN. BREF Table 3.23 covers chlorine releases after absorption.
Zero routine chlorine loss is optimistic.

## D3 · Unallocated inventory and screening shares

ASSUMED generic 2026 comparison year and 20 years service following
the membrane case. Shared mappings cover salt, water, power, steam
heat and the soda ash and sulfuric acid markets. ASSUMED inert landfill
proxy for both solid cuts. Spent acid leaves without credit.
[Euro Chlor 2022](https://eurochlor.org/app/uploads/2022/02/2022-Euro-Chlor-Eco-profile.pdf),
Calculation Rules, Allocation Rules, apportions salt by stoichiometry
and other exchanges by mass. For a sector study split salt between
chlorine and base by Cl and Na mass (35.453 to 22.990), none to H2.
The local screening study has one vector and uses dry contained mass
for all exchanges as in chlor-alkali-1. Thus it overassigns salt to
hydrogen. Use the unallocated dataset for the two-rule calculation.
