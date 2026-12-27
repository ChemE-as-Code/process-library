# Industrial silica sand design decisions

## D-001 — Product and boundary

For #1529 (parents #306 and #174), coverage had a quartz consumer in silicon-metal-1
and a distinct furnace silica-fume grade. That furnace needs lump quartz. The sand
here targets silicon-carbide-1 D-005 instead. Its assumed feed and our product both
contain 98.5% SiO2, 0.5% accessory oxides represented by Al2O3 and 1% H2O by wet mass.
Use one kg per kg at the plant gate. Ambient equilibration before use is outside the
model. Verify grain size, residual iron and handling losses before relying on that fit.

The line stops before silicate synthesis (#1158), fusion (#1363) or silicon production
and refining (#1148). Synthetic amorphous silica (#1236) has different origins and form.
Excluded variants include hard rock crushing, high-purity and semiconductor quartz,
acid leaching, ultrapure rinsing, hot chlorination, flour milling and coating.
Quarry diesel, electricity and transport are unsourced gaps upstream of reception.

## D-002 — Physical balance

ASSUMED continuous generic plant, 8000 h/y, 80 kt/y saleable sand. All numerical
design inputs below and in scripts/balance.py are ASSUMED except the EPA data
identified in D-004. The case is constructed backwards from the consumer assay and
plausible reject streams to expose the required separation performance. Wet feed at
25 °C and atmospheric pressure contains about 11.1 t/h dry solids (96.85% quartz
on dry basis) and 0.6 t/h water. Assume a nominal 0.1–1 mm sale cut. No measured
size distribution, liberation curve or partition data support this cut yet.

Scalping removes 500 kg/h dry oversize. Wash and scrub the undersize before
diluting for cyclone desliming. PULP represents the combined discharge after
dilution. Sizing, drainage and water clarification share one block. Of 320 kg/h
oxide entering, 270 leave with 330 kg/h quartz and 1100 kg/h water as wet tailings.
Clarified return carries 24.26 t/h water with negligible entrainment assumed.
Fresh water replaces tailings and oversize moisture, evaporation and shipped water
less raw moisture. The dry screen rejects 100 kg/h assumed dry quartz fines,
including recovered dust. Filter carryover is a separate loss. All rejects are
unsold wastes, with treatment gaps and no allocation.

This assumes most impurities are removable slimes. Test dense upcurrent classification
against cyclones if particle settling rates permit. Persistent liberated feldspar
would warrant flotation before drainage or dry triboelectric separation after drying.
Magnetic removal needs a susceptible iron-bearing fraction. Neither impurity has a
separate specification here. Assay and pilot splits should precede extra equipment.

## D-003 — Energy and emissions

Direct gas firing, no steam, refrigeration or recovered heat. The burner consumes
CH4 + 2 O2 → CO2 + 2 H2O completely in one pass with 20% excess air, no catalyst.
NG is a pure methane proxy. HOT is a nominal flame stream, not a calculated flame
temperature. The burner and dryer form one heat boundary. Z401 has no separate
utility (core warns), with fuel energy carried by material and fan power at Z501.

Use 50 MJ/kg LHV. Heat dry sand and retained water from 25 to 80 °C with respective
mean heat capacities 0.8 and 4.18 kJ/kg/K. Heat evaporated water to 100 °C, add
2257 kJ/kg latent heat and superheat to 120 °C at 2 kJ/kg/K. Add combustion gas
sensible heat at 1.1 kJ/kg/K from ambient to stack and lose 10% of firing to casing.
Ignore trace dust enthalpy. These constant-property estimates avoid applying fluid
equilibrium methods to solids. No kinetic, VLE or LLE calculation. At 4, 6 and 8%
inlet water (wet basis) the resulting methane rates are 30.17, 43.71 and 57.84 kg/h.
At design, about 538 kg/h evaporates and fuel carbon gives 119.91 kg/h fossil CO2
by the CO2/CH4 molecular mass ratio. On the 10.1 t/h dried basis before screening,
119.91 / 10.1 = 11.9 kg CO2/t dried, about 15% below the AP-42 Table 11.19.1-1
value of 14 kg CO2/t dried. Use this single factor as a cross-check only.

The model sends nominal 1800 °C burner gas at 20% excess air directly to the
dryer. Omitting tempering and leakage air biases fuel low. For example, an
assumed extra 1000 kg/h of ambient air heated from 25 to 120 °C adds 104.5 MJ/h
at the same gas heat capacity. Including casing loss and the additional combustion
gas load raises methane by 2.45 kg/h to 46.16 kg/h (+5.6%). Measure dilution
and leakage flows and confirm the mixed inlet temperature in the dryer trial.

Average electrical loads in kW are 12 for reception and conveying, 40 for attrition,
32 for slurry pumping and classification, 20 for dryer drives and extraction and
6 for dry screening. These are allowances with the largest loads assigned to
agitation and water circulation. Verify motor loads, pressure drops and utilization.
The resulting 0.011 kWh/kg is 0.019 below the shared 0.03 kWh/kg quarry/crusher
proxy. Loose feed bypasses crushing, quarry energy is missing and drying fuel is
separate. The difference cannot establish savings.

Respirable crystalline silica is the main occupational hazard. Review enclosure,
dust collection, exposure monitoring and filter maintenance before design approval.
Also assess hot surfaces, gas firing and slurry abrasion. Construction materials,
wear liners, residence times and burner controls remain open. No P&ID, layout or
independent review is claimed. Next step is to verify the assumed splits and heat
budget against a deposit assay, pilot dewatering test and metered dryer run.

## D-004 — Evidence and limits

- [US EPA AP-42, fifth edition, section 11.19.1, November 1995](https://www.epa.gov/sites/default/files/2020-10/documents/c11s19-1.pdf),
  public PDF read for industrial processing and emissions. Pages 11.19.1-3 to -4
  support the train and about 6% moisture after drainage (p. 3). The 1% discharge
  assumption is wetter than EPA's example to match SiC. Table 11.19.1-1, p. 6,
  SCC 3-05-027-20 gives 0.0053 kg filterable PM per tonne dried with a fabric
  filter (rating D). Apply to 10.1 t/h before final screening and conservatively
  represent as SiO2. The same table gives 0.016 kg NOx/Mg dried (rating D),
  unchanged by the fabric filter. Apply 0.016 × 10.1 = 0.1616 kg/h as a stack
  emission estimate in the LCA, outside the bulk combustion balance.
  Particle size, fugitive PM, CO and methane slip remain gaps.
- [OSHA, crystalline silica overview](https://www.osha.gov/silica-crystalline),
  public hazard context only. No exposure limits used.
- Ullmann leads from the issue only, without independent full-text access here.
  [Silica, pub4](https://doi.org/10.1002/14356007.a23_583.pub4), §2.2 pp. 24–26,
  [Elutriation, pub2](https://doi.org/10.1002/14356007.b02_16.pub2), §§1–2.1
  pp. 443–447, and [Electrostatic Separation, pub2](https://doi.org/10.1002/14356007.b02_20.pub2),
  §§3.3 and 5.1.4 pp. 4–8 and 23–25. Bibliographic pointers only. No licensed
  design data or reproduced text, tables or figures.
