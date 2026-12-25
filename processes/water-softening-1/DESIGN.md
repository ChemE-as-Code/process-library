# Sodium-cycle make-up water

## D1 · Scope and evidence

All operating values, feed analysis, equipment choices, physical approximations
and performance targets below are **ASSUMED** or derived from those assumptions.
No plant or resin performance data were available for this case.

Generic site, 8,000 h/a and 20 years for screening. The gate starts with raw river
water, dry salt and electricity and ends at the softened header and saline
drain. Potential users include cooling-tower make-up and the biodiesel-1 ester
wash, subject to quality review. No consumer links change. Steam generation,
condensate return and conditioning stay outside. The RO and mixed beds in
demineralised-water-1 (#470) remove dissolved salts for a different specification.
This route retains chloride. #1051 concerns resin manufacture. Weak-acid
softening for saline feeds, upstream lime decarbonation and condensate polishing
(including conditioning form and external regeneration) remain separate questions.

Evidence checked 2026-12-24, facts only. No third-party artwork or design
curves used.

- [Nebraska Extension G1491, 2026 edition](https://extensionpubs.unl.edu/publication/g1491/2026/pdf/view/g1491-2026.pdf#page=3),
  read in part on 2026-12-25, regeneration discussion and Equipment item 3.
  This residential guide supports alternating beds for continuous delivery
  during brine regeneration. Industrial loading and dose remain assumptions.
- [US4722797A](https://patents.google.com/patent/US4722797A/en), description
  discussing Fig. 2 and claim 8, read in part. Residual capacity affects the
  salt needed to regenerate. The fixed dose here simplifies that operation.
  Its salt efficiency of at least 2,850 grains of hardness per lb of salt
  corresponds to at most about 123 g NaCl/eq (453.6 g divided by
  2,850 × 0.0648 g CaCO₃ / 50.045 g per eq), consistent with our 121 g/eq.
- [Penn State Extension, Water Softening](https://extension.psu.edu/water-softening),
  indexed excerpts on exhaustion and timed regeneration only. Full page
  inaccessible. Qualitative support for sodium exchange only. The suggested
  TU Delft industrial thesis could not be identified reliably and was unused.
- [PubChem CID 5360315](https://pubchem.ncbi.nlm.nih.gov/compound/Magnesium-chloride),
  indexed identity and CAS excerpts checked for anhydrous MgCl2. Other identifiers
  follow the library registry. [CIAAW abridged weights](https://ciaaw.org/abridged-atomic-weights.htm),
  element entries for H, O, Na, Mg, Cl and Ca, used for rounded formula masses.
  Water boiling point follows the demineralised-water-1 materials convention.
- No encyclopedia inputs. No verified comparable open KPI range for this feed
  and regeneration sequence. Both benchmarks are internal consistency metrics.

## D2 · Average balance and bed sizing

Use neutral formula units for fully dissociated salts. Each kg of liquid
contains 2 mmol Ca, 1 mmol Mg, 1 mmol Na and 7 mmol Cl. Positive charge
2×2 + 2×1 + 1 equals 7 meq/kg. See process/design-basis.yaml for all mass
fractions. Filter solids, alkalinity, iron and silica are zero in this synthetic
case. Real analyses, fouling, pH and temperature sensitivity need site data.
No VLE or kinetic model is fitted. The thermo placeholder supplies no exchange
prediction. Obtain breakthrough curves and electrolyte activity data for a
future column model.

At 25 °C and 1,000 kg/m³, split 10,500 kg/h into 10,000 service and 500 for
regeneration. For M = Ca or Mg, 2 RNa + MCl2 ⇌ R2M + 2 NaCl. Apply 99% capture
to each divalent ion, with the reverse exchange during regeneration. No catalyst,
side reactions or resin inventory change over a complete cycle. Hardness falls
from 6 to 0.06 meq/kg (about 3 mg/kg as CaCO3). The gross exchange releases
59.4 mol/h sodium, exactly the 2 × (19.8 + 9.9) equivalents captured per hour.
Service chloride stays in solution.

For the product take 20/21 of incoming water, 0.01 × 20/21 of each hardness
salt and 0.5844 + 59.4 × 0.05844 = 4.055736 kg/h NaCl. The drain takes each
remainder, including the hardness in the wash supply. Product mass is
10,000 − 0.99 × 3.1717 + 3.471336 = 10,000.331353 kg/h. Drain mass is
10,507.2 less product, or 506.868647 kg/h. These component balances preserve
Ca, Mg, Na and Cl independently. Core rounds the stream table. The regression
test checks the exported mass fractions and flows within that precision.

One bed handles 200 m³ over 20 h (8.33 bed volumes/h, 7.2 min empty-bed
contact). At 1.0 eq/L usable capacity the 1,188 eq load fits 1,200 L with
only 1% margin. Select two lined steel vessels, each 1.2 m internal diameter
and 2 m straight side. Bed depth is 1.2 / (π × 0.6²) = 1.06 m, leaving
0.94 m for expansion and internals. Verify expansion and hydraulic losses.
At 120 g/L resin, 144 kg NaCl per cycle gives 121.2 g/eq versus 58.44
stoichiometric. Regeneration consumes 2 m³ backwash, 1.296 m³ dilution
water (10 mass % brine with dry salt), 2.4 m³ slow displacement and 4.304 m³
fast rinse. Total 10 m³ per switch. At 10, 2.4, 2.4 and 10 m³/h respectively
the sequence takes about 2.23 h using 1.44 m³ approximate brine volume.
Size the feed train for 20 m³/h instantaneous combined demand.

## D3 · Power, inventory and limitations

Pump rise 100 to 400 kPa absolute at 70% overall efficiency gives
10.5 × 300 / (3600 × 0.70) = 1.25 kW average, 2.38 kW at peak.
Allow 20 kPa for filtration and 80 kPa for piping and service bed.
The eductor uses feed pressure. Verify suction and regeneration hydraulics.
No heating, steam, fuel or cooling duty assumed. Controls are unquantified.

Per kg of delivered water the foreground requires 1.050 kg site water,
0.720 g salt and 0.125 Wh electricity. The combined drain is 50.69 g/kg.
The local assessment leaves backgrounds open. The Atlas can match salt and
electricity by registry key. Raw water is a river withdrawal including naturally dissolved salts.
For screening, assume S10 reaches fresh surface water without salt removal.
The inventory releases H2O, NaCl, CaCl2 and MgCl2 separately. Atlas counts
each salt as dissolved solids by mass. This preserves the chloride load
without double counting the drain as generic wastewater. Collection and
site-specific treatment burdens remain outside this estimate.
The drain carries 3.5 mol/h chloride from the 500 kg/h wash supply plus
7,200 / 58.44 mol/h from salt. At 35.45 g/mol this gives 4.492 kg/h Cl⁻,
or 0.449 g per kg delivered. The 89.8 kg per switch is intermittent.
Do not size the discharge connection from the cycle average alone.

Send washes to a segregated sump for utility-wwtp acceptance review. Carry
all drain chloride through any biological treatment to final disposal unless
a separate removal step is demonstrated. Salinity, shock loads and permits
need review. Resin replacement and spent resin solid waste are unquantified
gaps pending service life and wet density. The zero annual quantity flags
missing data for both replacement and disposal. Cartridge disposal is also open.
Check chloride corrosion, pressure isolation, brine containment and salt dust
before equipment selection. Next work is verification of dose, leakage,
wash hydraulics and disposal with site and supplier evidence.

The product mapping disables automatic sourcing of unqualified water from
this dataset. Consumers must select the softened grade explicitly after review.
