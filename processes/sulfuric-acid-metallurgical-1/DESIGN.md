# Copper smelter gas to sulfuric acid

## D-001 — Boundary and scale

Use the [EC LVIC-AAF BREF (2007)](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2022-03/LVIC-AAF.pdf)
chapter 4, discussion around Table 4.4 (copper converter cycling, cooling, washing
and electrostatic removal of dust and SO3), §4.4.15 and Table 4.20 (purified
gas reheating at 1000 t/d on a pure basis). Adopt that scale, ASSUMED 98 wt%
dispatch for #3094, 8000 h/y allowing outages and 25 years as a screening
life. The example uses 8.5 vol% SO2. Here select **4 dry mol% ASSUMED**
to examine operation at the low end of the 4–4.5% autothermal threshold
in §4.4.15. One steady blended case cannot establish turndown.

Apply [library system model §3](../../docs/system-model.md) at material
recovery. ASSUMED waste status at the quench inlet. The smelter carries
mining, smelting and upstream heat and dust recovery. Its SO2 arrives free,
without an avoided emission credit or a purchased sulfur link. Acid carries
all subsequent cleaning and conversion burdens. Both cleaning residues need
treatment, with no sale or credit. Site electricity and process water need
background supply. No steam crosses the boundary.

[USGS MCS 2024, Sulfur](https://pubs.usgs.gov/periodicals/mcs2024/mcs2024-sulfur.pdf),
Domestic Production and Use, gives about 7% of 2023 US sulfur production
(all forms, sulfur basis) from byproduct acid. No global mix inferred.
OPEN 2017 NFM BREF (JRC107041_NFM_bref2017.pdf redirected to temporary
unavailability). LVIC-AAF read via indexed PDF.

## D-002 — Cleaning and water

All assay details beyond D-001 are ASSUMED pending plant samples. Take
9 mol% O2 dry to model excess air, balance N2 including inerts. Add water
at 2 mol per 100 dry before cleaning, 3 after for humidification near
ambient saturation. Represent residual mist by 100 kg/h H2SO4 equivalent
and dust by 50 kg/h inert SiO2 (small round trace loads to exercise separate
waste sinks). Quench and scrub with enough water for evaporation, a 10 wt%
weak acid bleed and 50 wt% solids sludge, ASSUMED dilute wash and thickened
cake. Wet ESP catches remaining mist. Assume complete capture and no SO2
loss to liquor for a recovery ceiling. Dryer transfers all moisture into
the acid circuit. Water streams within that circuit represent net transfers
in circulating acid, with carrier acid cancelled around each tower. No
direct addition of water to gaseous SO3 is implied.

## D-003 — Double contact

Reuse [sulfuric-acid-1](../sulfuric-acid-1/) D-005's 3+1 vanadium bed
arrangement and intermediate and final strong acid absorption. Lump the
first three cooled beds at 95% cumulative conversion, then convert 96%
of the remainder, ASSUMED to target 99.8% within Table 4.24 (other DCDA).
ASSUMED 99.9% intermediate and 99.8% final capture for efficient absorption
with a small mist allowance. Report residual SO3 as anhydride.
Use IUPAC abridged atomic weights rounded consistently for exact closure.
ASSUMED state markers in K and kPa absolute for diagrams only. Wet cleaning
cools partially cooled gas from 473 to 298, drying warms to 323, blower
raises near-atmospheric pressure to 130 to cover train losses, gas reheated
to 693 for conventional contact, cooled to 453 before acid contact and
353 on tower exit. Liquids near ambient to warm circuit conditions.
No electrolyte, kinetics or pressure drop calculation.

## D-004 — Electricity

Screen compression by ideal isothermal work at dryer outlet divided by
70% ASSUMED overall efficiency for losses. Add 10% ASSUMED for pumps and
wet ESP as a minor auxiliary allowance. Model recuperation within the
contact sections, with electric trim for the last 15 K on first contact
and 5 K after intermediate absorption (ASSUMED shortfalls near autothermal
operation with better heat matching on the second pass). Use 30 kJ/kmol/K,
ASSUMED near diatomic ideal gas heat capacity for nitrogen-rich gas, unity
resistance heating efficiency. These are scenario imports, not a heat
balance. Cooling demand, actual exchanger approaches and startup are OPEN.

## D-005 — Benchmark interpretation and omissions

The dry tail volume is 224285 normal m³/h, from the sum of TAIL component
mass rates divided by their molar masses and multiplied by 22.414 m³/kmol
(ideal gas, 273.15 K and 101.325 kPa). LVIC-AAF §4.5 Table 4.24 gives
200–680 mg/Nm³ for SO2 for other double contact plants. The calculated
243 is inside. Conversion of 99.8% is inside 99.7–99.92% by design.
Table 4.25 gives 10–35 mg/Nm³ as H2SO4. Hydrating the SO3 slip by the
98.072/80.057 mass ratio gives 18.2, inside. Neither comparison establishes
annual performance. For example, a 0.3 percentage point conversion penalty
as in Table 4.4 for strong hourly fluctuations would raise SO2 roughly
2.5-fold at unchanged inlet rate and similar tail volume.

Electricity per tonne of pure H2SO4 (POWER divided by 0.98 times the
ACID solution rate) is about 127 kWh/t, above the 35–50 kWh/t in
[LVIC-AAF §4.4.15](https://aida.ineris.fr/sites/aida/files/documents-bref/lvic_bref_1206.pdf)
(Operational data, printed p. 195). Lean gas increases gas volume per tonne.
ASSUMED compression from 98 to 130 kPa at 70% efficiency consumes 77 kWh/t.
With 8 for auxiliaries the plant already uses 85 before the ASSUMED
electric trim adds 42 (D-004).

At 4% SO2 the feed falls below the LVIC-AAF §4.4.2 double-contact
applicability range of 5–12% (or above 4.5%). Below 4.5% the process
is not autothermal and needs external heat. This lean case
probably overstates electricity for typical smelter acid in the five
[markets](../../markets/sulfuric-acid.yaml) it supplies. **OPEN** Run
a typical-strength case at 8.5% SO2 (Table 4.20).

The LCI uses ASSUMED treatment proxies by wet mass for both residues.
Generic wastewater treatment for weak acid omits neutralisation reagents
and metal removal. Hazardous landfill for sludge allows for possible metal
contamination despite the silica surrogate. Actual routes remain OPEN.

ASSUMED 90% of mist mass and corresponding bleed leaves the scrubber and
10% the wet ESP to represent polishing. RAW and SCRUBBED use the carrier
phase for entrained particles and droplets, CAKE the liquid phase for wet
sludge. The pump and precipitator allowance is booked at W101. CAS numbers
follow the SO2 and SO3 entries of sulfuric-acid-1. ASSUMED generic 2026
inventory vintage for comparison with that entry. Cooling at both converter
sections and absorbers remains unquantified, hence the utility warnings.
SO2 and SO3 are explicit emissions without GWP factors in the study.
