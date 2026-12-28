# Naphthalenesulfonate-formaldehyde condensates for concrete

[Candidate #1499](https://github.com/ChemE-as-Code/process-library/issues/1499)
under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).
P3 discovery brief. Calculation maturity, tier and review are unassessed. No process ID reserved.

## Product and overlap

Select aqueous sodium condensate for bulk concrete admixture dosing. Caustic can
neutralise both acids without a lime slurry, and liquid delivery avoids the
evaporation load calculated below. This choice depends on acceptance of dissolved
sulfate. Calcium and ammonium salts, spray powder, alkylated wetting agents and
grades for tanning or other dispersant uses remain variants.

No matching condensate route appears in `coverage.yaml`. Based on the issue's
umbrella descriptions, #955 covers dispersants generally, #1098 stops at
naphthalene and #867 shares acid handling for a different aromatic. Live issue
status remains unchecked. Concrete batching is downstream of cement production
and outside both this boundary and `cement-clinker-1`.

The `2-naphthol-1` design shares hot sulfonation and selective hydrolysis.
Divert the acid liquor before sodium salt isolation and caustic fusion.
[H acid](1498-h-acid.md) requires multiple substitutions and nitration.
The `coke-oven-1` manifest identifies tar recovery. Tar fractionation and
naphthalene purification would still be needed upstream.

**ASSUMED planning basis** — 10,000 t/y total dry solids in Europe, equivalent
to 25,000 t/y at 40 wt% solids (calculated). No site or demonstrated capacity.
Battery limits run from purchased melt, aqueous reagents and water through
filtered bulk liquid storage, with vents, residues and wastewater handed to
site treatment. Exclude upstream manufacture, transport, concrete trials and
optional drying from reference utilities.

## Batch route and evidence

[CN109279803B](https://patents.google.com/patent/CN109279803B/en), English
translation, Example two read. The following operating points belong to that
example. The balance below uses independent charge ratios.

1. Sulfonate molten naphthalene with 98 wt% sulfuric acid at 160 °C for 3 h.
   Target the 2-acid. At 110 °C add water and stir for 10 min. The rationale
   from `2-naphthol-1/DESIGN.md` is preferential reversal of 1-sulfonation
   to naphthalene and acid. Neither a final isomer assay nor recovery of
   liberated aromatic is established here.
2. Start dosing 37 wt% formalin at 95 °C over 1.5 h, keeping the charge at
   or below 110 °C during addition. Condense at 115 °C in the acidic liquid,
   thin with warm water as agitator load rises and continue at 115–117 °C.
   Motor current depends on equipment. Obtain viscosity and molecular weight
   against time before assigning a hold or pressure.
3. Dilute and neutralise below 95 °C to pH 7–9 with 32 wt% alkali in the
   example. **ASSUMED finishing** — cool, polish-filter insolubles and store.
   Retain dissolved sodium sulfate. For lower sulfate investigate partial
   liming, gypsum filtration and caustic finishing, including cake liquor losses.
   For powder, spray-dry clarified solution and collect fines. Dryer temperatures,
   outlet moisture and recovery remain open.

Feed interfaces from the respective `process.yaml` titles are 98.5 wt% acid
(`sulfuric-acid-1`), 50 wt% formalin (`formaldehyde-1`) and 50 wt% NaOH
(`chlor-alkali-1`). Allow for dilution to the chosen inlet assays and check
methanol stabiliser. The 32 wt% oleum concept (`oleum-1`) could reduce water
input but requires a new free SO3 balance, heat release and polysulfonation check.

## Calculated dry basis

**ASSUMED** ideal linear chain of ten monosulfonated rings, nine methylene
bridges, no methylol ends. Each internal ring is C10H5(SO3Na), each terminal
ring C10H6(SO3Na), with one extra aromatic H at each end relative to internal
rings. Repeat including a bridge is C11H7NaO3S. Assume complete net conversion
to the 2-isomer and complete bridge formation, 10 mol% excess acid, no losses,
no recycle and zero free formaldehyde solely for closure. Actual residual
formaldehyde and its release limit are unknown.

Calculated reactions per chain, with A = C10H7SO3H and P = C109H70Na10O30S10.

- 10 C10H8 + 10 H2SO4 → 10 A + 10 H2O
- 10 A + 9 CH2O → C109H80O30S10 + 9 H2O
- C109H80O30S10 + 10 NaOH → P + 10 H2O
- H2SO4 + 2 NaOH → Na2SO4 + 2 H2O

Use ASSUMED integer atomic masses C/H/O/S/Na = 12/1/16/32/23.
Multiply kmol coefficients by 1000/(2408 + 142) for one tonne dry blend.
All masses below are calculated kg, with water as the sole feed diluent.

| Inlet | kg |
| --- | ---: |
| Pure naphthalene melt | 501.961 |
| Sulfuric acid solution, 98 wt% | 431.373 |
| Formalin, 37 wt% | 286.169 |
| Caustic solution, 50 wt% before dilution | 376.471 |
| Water for hydrolysis, thinning and dilution by difference | 904.028 |

Liquid output contains 944.314 kg P, 55.686 kg Na2SO4 (5.57% dry,
2.23% wet) and 1500 kg water. Reaction water contributes 218.824 kg,
including 63.529 kg from condensation. Ideal drying to anhydrous powder
evaporates all 1500 kg and leaves 1000 kg solids.

Calculated inlet and outlet totals on each side before display rounding
are 2500 kg overall, 138.039 kg S, 108.235 kg Na and 512.941 kg C.
Both sides contain respectively 11 S, 12 Na and 109 C atoms per chain
including sulfate. All four relative discrepancies are zero before rounding.

## Limits and next decision

The weakest inputs are excess acid and chain length. Example two charges
1300 kg naphthalene and 1100 kg of 32% alkali. Interpreted as NaOH this
provides 352 kg versus a calculated 406.25 kg minimum for complete
monosulfonation alone (1300 × 40/128), even before sulfate. Verify alkali
identity, assays and conversion before using that batch as a yield benchmark.
[US5101007A](https://patents.google.com/patent/US5101007A/en), abstract
excerpt read, suggests hot alkaline treatment for residual formaldehyde.
Check formate and methanol formation if adopted.

For simulation obtain per-pass and overall conversion, isomer and disulfonate
splits, acid-catalysed condensation kinetics (acid consumed at neutralisation,
no replaceable catalyst assumed), branching and molecular weight distribution.
Test electrolyte NRTL for aqueous acid and salts against sulfate solubility,
measure aromatic phase partition and formaldehyde vapour equilibrium, and
fit nonvolatile oligomer properties and viscosity. Quantify vent condensate,
filter cake, sulfate and organic load in washes, and any aromatic return.
Require calorimetry, corrosion tests across acid dilution, agitation power,
steam or hot oil and cooling duties per dry tonne, plus dryer fuel and fan
power for powder. Confirm storage stability and concrete water reduction,
slump retention and setting against a specified cement.

Screen for [naphthalene exposure and ignition](https://www.cdc.gov/niosh/npg/npgd0439.html),
[formaldehyde cancer risk](https://www.osha.gov/formaldehyde/hazards) and
[combustible dust](https://www.osha.gov/combustible-dust/) (NIOSH and OSHA
search excerpts only). Evaluate closed transfer, vent capture, heat removal
and relief for hot acid dilution and caustic addition. Test powder explosibility
before specifying collection equipment.

Issue-only leads, unread here, original Ullmann editions:
[Naphthalene Derivatives](https://doi.org/10.1002/14356007.a17_009),
§§2.2 and 2.5, pp. 674–675 and 677, and
[Disperse Systems and Dispersants](https://doi.org/10.1002/14356007.a08_577),
§5.1.2, pp. 12–14 (ammonium example). Citation only.
Use open patent facts with attribution, without reproducing source material.

**One next deliverable** — a batch block flow diagram showing acid and water
allocation, sulfate fate and sampling points. Brief acceptance and Project
updates remain with maintainers. No automatic progression to 3D.
