# Design decisions for issue #1507

## D-001 · Grade and evidence

[US 5216099 A](https://patents.google.com/patent/US5216099A/en) (1993), Examples
1 and 3, read online 2026-12-24, gives a direct comparison. Co-feeding base
in Example 1 gives lower Mw (2700 g/mol) and incorporates more phosphorus.
Example 3 delays neutralisation and gives Mw 4320 g/mol by aqueous GPC,
42 wt% solids, pH 6.5 and residual monomer below 0.01 wt%. Select the latter
sequence to separate the two exotherms. The ASSUMED target is Mw 4000–5000
g/mol for dispersant service. Molecular distribution, pH, viscosity and
application performance need measurements. Continuous withdrawal (Example 12)
would require a residence-time and startup model. Solvent precipitation, drying,
cross-linked absorbents (#814), thickeners and acrylamide (#1146) are excluded.
The coverage entry for acrylic acid (#475) supplies monomer. Dispersion (#955)
and surfactant formulation (#1252) are downstream or distinct operations.

Use the Example 3 charges including the Example 1 water heel and two separate
aqueous additive feeds. Treat glacial acid as pure equivalent, including trace
inhibitor mass in AA. ASSUMED conversion 99.98% leaves 0.1 kg/h AA or 58 ppm
on solution. All converted acid goes to repeat units. Each mole of caustic
replaces one acidic H by Na and releases one water. Allocate base to polymer
only, neglecting monomer dissociation and inorganic buffering. Degree on
converted units is (264/39.997)/(499.9/72.063) = 95.15%. Acid and salt
repeats together give 644.99 kg/h or 37.20 wt%. PS and HP carry the full
element inventories into S9 as residue equivalents, including hydration water.
They represent chain ends and inorganic species without predicting speciation
or intact reagent concentrations. Even counting all 41.8 kg/h as dry gives
only 39.61 wt%. The patent solids result therefore remains unmatched. Check
water losses and analytical basis before specifying any concentration step.
No evaporation, separation, recycle, by-product or purge is credited.

## D-002 · Dedicated train and model

ASSUMED scale multiplies patent grams by 6 to obtain kg per batch. A six-hour
cycle over 7920 h/a gives 1320 batches. Divide each batch charge by six for
the flowsheet. E101, R101, R102 and E102 represent successive duties of one
stirred vessel. Only the three-hour linear feeds and 90 °C (±2 °C) reaction
setpoint come from the patent. Charge, warm-up, finish, base addition, cooling
and discharge times are ASSUMED scheduling allowances. The endpoint model
takes about 0.47 h after addition within the 0.5 h allowance. No catalyst
replacement applies. Persulfate and hypophosphite are consumed reagents.

ASSUMED atmospheric liquid operation with additive volumes at 1100 kg/m³.
Formula weights in kg/kmol use rounded standard atomic weights. The pseudo
first-order rate 0.003/s is chosen to approach the residual target in half
an hour after dosing (remaining fraction approximately exp(-1800k)/(10800k)).
Zero activation energy holds that rate constant locally. It cannot describe
inhibition, radical generation, chain transfer, gel effects or thermal runaway.
Obtain conversion and GPC histories, solution calorimetry, electrolyte activity
and vapour pressure data before modelling boiling or a second phase.

## D-003 · Heat check

[Dow, Acrylic Acid](https://files.engineering.com/files/95201616-4159-4326-9c61-361359079e1e/Acrylic_acid_Dow.pdf#page=6),
section 3, Table 3-1 (PDF p. 6, online extract consulted 2026-12-24,
edition unverified), gives polymerisation and neutralisation heats. Use the
monomer neutralisation magnitude as an ASSUMED proxy for polymer acid sites.
Both heats apply without temperature correction. Assume water Cp 4.18 and
other feed Cp 2 kJ/(kg K), with salt repeat Cp reduced by 2.18 × 18.015/94.045
to conserve total heat capacity across neutralisation. Ignore dilution,
initiator decomposition, vessel heat and losses.

On kg/h averages, polymerisation releases 499.9/72.063 × 77500 kJ/h and
neutralisation 264/39.997 × 58200 kJ/h. LP steam supplies 566 × 4.18 × 65
kJ/h for heel heating. Subtract the net 5 K export on all feeds,
5 × (928 × 4.18 + 805.8 × 2) kJ/h. Dividing by 3600 gives 291.14 kW
removed, equal to 122.38 + 77.25 + 91.51 kW. ASSUMED LP steam at 350 kPa(a)
and cooling water at 288–298 K deliver 24.64 and remove 167.92 kWh/t solution
respectively. These averages cannot size the jacket or establish safe feed rates.

## D-004 · Thermal screen

Pinned core reactor-hazards gives R101 adiabatic rise 139.3 K and maximum
accumulation 3.09% at feed completion. The worst stopped-feed MTSR is earlier,
369.5 K at about 1330 s, when less water and polymer absorb the heat.
Only 3.6 K separates this from the ASSUMED 373.15 K water boiling screen.
TD24 and criticality class are unknown. R102 has two inlets and no computed
screen. Before scale-up require reaction and decomposition calorimetry,
loss-of-agitation and delayed-initiation studies, cooling failure and feed
isolation analysis, relief sizing and compatibility review for acid, oxidant
and caustic. Materials of construction and inhibitor management remain open.

## D-005 · Inventory and review boundary

Generic global site, purchased feeds at 298 K to bulk solution. Count glacial
acid and 50 wt% caustic kg for kg against acrylic-acid-1 and chlor-alkali-1.
Do not halve the caustic exchange. Additive solution backgrounds remain gaps.
No direct fuel is specified. Drives, wash water, cleaning waste, off-spec
disposal, vents, packaging and distribution remain unquantified. The next
deliverable is a reviewed inventory after confirming solids recovery, cycle
loads and electricity. Human acceptance and Project updates remain pending.

Sources above supply individual facts only. No rights to source documents
are conveyed. Ullmann's, DOI 10.1002/14356007.a21_143.pub2, pp. 4–5, 7–9,
11 and 13, is an issue pointer only, not consulted for this model.
