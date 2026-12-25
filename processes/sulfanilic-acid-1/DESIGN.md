# Design decisions

## D-001 Route and boundary (2026-12-24)

The registry had no sulfanilic acid route. Issue #1466 separates the para
intermediate from the class in #867 and the wider uses in #863, #1200 and
#1330. The meta route through nitrobenzene reduction requires a separate study.

Select a continuously moving shallow bed in an indirectly heated tunnel.
A solvent slurry improves mixing but adds solvent recovery and carryover.
A fluid bed would require evidence that foaming salt stays free flowing.
A tunnel permits belt speed and layer depth to be varied independently.
The main scale-up risk is an insulating crust over incompletely converted salt.

[DE4038285A1](https://patents.google.com/patent/DE4038285A1/en), published
1992-06-04, description and comparative examples 1–2, read in open translation.
Comparative example 1 followed example 2 at 250 °C and reported 99%
conversion after four hours with visible carbon. The description identifies
230 °C as the onset of vigorous baking. At the selected 230 °C and atmospheric
pressure, both four hours of belt residence and complete conversion are
ASSUMED. The batch comparison supports neither assumption at that temperature.
Verify kinetics and selectivity in a shallow bed. No added catalyst. Ullmann, *Benzenesulfonic Acids and
Their Derivatives*, original edition, DOI 10.1002/14356007.a03_507,
§1.3.1 p. 273 and §2.6 pp. 289–293, is an issue pointer only, not independently
accessed. All calculations here are original. No source artwork or tables reused.

Generic site, gate to gate. ASSUMED continuous 10 kmol/h salt basis for easy
scaling, 8000 h/a, 12.858 kt/a dry technical solid targeting ≥99 wt% acid.
Represent it as pure and dry at 25 °C. Impurity, colour and moisture tests
are outstanding. All states, splits and rates below are ASSUMED or calculated
from assumptions except supplier concentrations. Molecular masses use rounded
formula weights made consistent across reactions (kg/kmol).

## D-002 Material balance (2026-12-24)

S1 counts pure aniline. The aniline-1 dataset reports 99.95 wt% ANL.
The LCI content link therefore requires 940.613/0.9995 kg/h of supplier
product. ASSUMED feed conditioning removes the accompanying 0.471 kg/h
water outside the balance. Conditioning energy and disposal are gaps.

Feed 10.1 kmol/h neat aniline equivalent from aniline-1 and 10 kmol/h H2SO4
from sulfuric-acid-1. The salt former binds all acid. The oven converts
all 10 kmol/h salt with 99% selectivity to acid and 1% to insoluble residue.
Count residue as an equal-formula surrogate for unrecovered baked organics,
including tar. Actual char composition and decomposition gases are unknown.
Both paths release one water per salt. Capture the 0.1 kmol/h excess aniline
with 1 kg/h water in a concentrate for external reclamation without recycle
credit. Remaining condensed water goes to treatment. This ideal separation
requires confirmation of aniline partition and stripping requirements.

Dissolve 9.9 kmol/h acid in 8000 kg/h water and 792 kg/h of 50 wt% caustic
from chlor-alkali-1, one NaOH per acid. Clarify to remove the dry residue
equivalent for hazardous incineration. Precipitate with 4.95 kmol/h H2SO4.
Both acid feeds use 98.5 wt% solution. Their delivered masses include water
at 0.015/0.985 kg per kg H2SO4. Discharge 4.95 kmol/h sodium sulfate and
0.62 kmol/h dissolved acid to brine treatment. Filter 9.28 kmol/h crystals
with 200 kg/h water, evaporated and condensed in finishing. No mother
liquor recycle. Verify caustic demand, crystal recovery and sulfate entrainment
with measured electrolyte solubilities and cake washing trials.

Yalkowsky in [PubChem CID 8479](https://pubchem.ncbi.nlm.nih.gov/compound/8479#section=Solubility)
reports water solubilities of 10.68 g/L at 20 °C and 14.68 g/L at 30 °C.
Prefer this temperature series for interpolation because the conflicting
NTP value (<1 mg/mL at 20 °C in the same record) gives only a single upper
bound. Linear interpolation gives 12.68 g/L at 25 °C. With water approximated
as 1 kg/L, 8381.8 kg/h water in S12 requires about 106.3 kg/h dissolved acid.
Round up to 0.62 kmol/h (107.38 kg/h), leaving 1607.2032 kg/h dry product
or 92.8% yield on salt. The effect of sodium sulfate on solubility remains
open pending measurements in actual mother liquor.

At full yield the mass ratios are 93.13/173.19 and 98.08/173.19 for aniline
and pure baking acid respectively. Divide by 0.928 isolated yield on salt,
then add 9.313 kg/h excess aniline and 485.496 kg/h pure precipitation acid
to the respective hourly totals. Gross aniline yield is 9.28/10.1 on moles.

## D-003 Heat screen (2026-12-24)

All thermal coefficients are ASSUMED sensitivity inputs, pending calorimetry.
Electric resistance heating at unit efficiency supplies 399.33 kW to the oven.
Sum these terms in kJ/h and divide by 3600.

- Heat 1912.1 kg/h salt from 80 to 230 °C at constant 1.5 kJ/(kg K).
- Allow 2600 kJ/kg for water heating, vaporisation and superheat on
  180.2 kg/h reaction water plus baking acid dilution water.
- Allow +50 MJ/kmol salt for endothermic rearrangement on a liquid-water
  reference. A 10 MJ/kmol change moves the duty by 27.8 kW.

Drying adds 150 kW at 2700 kJ/kg water removed, including a cake heating
allowance. This partial heating inventory excludes oven losses, excess aniline
heating, neutralisation heat, dissolution, cooling and condensation loads,
stripping steam, pumps, drives and fans. No heat recovery credited.

## D-004 Hazards and evidence gaps (2026-12-24)

[NIOSH aniline IDLH profile](https://www.cdc.gov/niosh/idlh/62533.html),
exposure and skin notation, reviewed for hazard identification. Enclose feed
and oven discharge against inhalation and skin exposure. Route oven vapour
to a condenser and phase separator with acid scrubbing of residual vapour.
Monitor breakthrough and stop feed and heat on extraction or cooling failure.
Segregate contaminated condensate and scrubber blowdown. Scrubber demand,
vent losses and fugitive emissions remain unquantified. Review corrosive
acid and caustic dosing, mixing exotherms, bed overheating, dust ignition,
plugging and relief before equipment selection. Materials await corrosion tests.

Use delivered solution masses for acid and caustic. Waste treatment and utility mapping
need site review. No benchmark range verified for either gross feed.
Next obtain bed temperature profiles and kinetics, aniline–water VLE/LLE
and salt solubility data for an electrolyte NRTL fit. The property adapter is
a placeholder. This specified balance has no equilibrium or kinetic simulation.
