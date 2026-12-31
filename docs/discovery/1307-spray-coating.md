# Spray coating of automotive panels with urethane clearcoat

[Issue #1307](https://github.com/ChemE-as-Code/process-library/issues/1307) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · Unreviewed discovery brief.** No process ID reserved. Calculation maturity unassessed.

## Service and scope

A refinisher returns a customer's prepared steel door panel with a transparent
urethane finish. The functional unit is **1 m² of accepted exterior surface**
(ASSUMED basis). Target **50 µm dry clearcoat**, the lower end of the
manufacturer's two-coat range
([AkzoNobel, Wanda 8000 technical sheet](https://www.genesisautobodysupply.com/pdf/Wanda_8000_Universal_Clearcoat.pdf#page=3),
p. 3). For screening, require a tack-free surface with no visible runs or
dust inclusions (ASSUMED acceptance criteria). Measure the added thickness
against the incoming basecoated panel at matching positions.

We interpret the title as liquid paint spraying because the
[#1307 chapter notes](https://github.com/ChemE-as-Code/process-library/issues/1307)
connect droplet generation with solvent release and booth waste.
The [Kirk-Othmer](https://doi.org/10.1002/0471238961) entry *Coating Processes, Spray*
is unread. Its edition, chapter DOI, sections and intended scope remain **OPEN**.
The Ullmann chapters [Paints and Coatings, 1](https://doi.org/10.1002/14356007.a18_359.pub3)
(§§8.1–8.3) and [Spraying and Atomizing of Liquids](https://doi.org/10.1002/14356007.b02_06.pub3)
(§3.2) are also unread. Section leads come from the issue comments only.

Route thermal spraying of metal or ceramic layers to a separate candidate
under [#306](https://github.com/ChemE-as-Code/process-library/issues/306),
including the referrals from #1244 and #1246. Bulk spray forming (#1244),
strip galvanising and coil coating (#1246), anodising (#1089), paint
formulation (#1135) and powder coating (#1306) are outside this service.

## Route and gate-to-gate boundary

Select a gravity-fed high-volume low-pressure (HVLP) gun. The
[EPA collision repair training example](https://www.epa.gov/sites/default/files/2015-08/documents/dfe-best-practices-in-collision-repair.pdf#page=38)
(p. 38, gun comparison) gives 65% transfer for HVLP versus 30% for conventional
compressed-air spraying. Higher transfer reduces overspray at equal film build.
[EPA's refinishing industry profile](https://www.epa.gov/sites/default/files/2014-01/documents/auto_refinishing_isocyanates_profile.pdf#page=27)
(PDF p. 27) documents shop use of HVLP. The Wanda sheet supports product
compatibility. Deployment of this exact combination at a named shop is **OPEN**.

- Receive a masked panel with flashed Wandabase HS basecoat. Exclude bodywork,
  surface preparation and basecoat application. Buy Wanda 8000 clearcoat,
  3093 Standard hardener and equipment cleaner (Wanda sheet, pp. 1–2, 4).
- Mix, spray two wet coats with an intervening flash, then dry at ambient
  temperature and inspect before release (Wanda sheet, p. 3). Include gun cleaning.
- Assume a dry-filter booth. Supply compressed atomising air, ventilation
  make-up air, replacement filters and electricity for fans and lighting.
  Compressed air crosses the gate as a utility. Air volumes, electricity,
  air-conditioning heat and associated fuel gas use are **OPEN**.
- Return the finished panel. Overspray collects on masking, booth surfaces
  and filters or escapes as aerosol. Send spent filters, contaminated masking,
  removed deposits, unused mixed paint and spent cleaner to off-site waste
  management. Track uncaptured particles and solvent vapours from mixing,
  spraying, flash-off, drying and cleaning in exhaust and fugitive releases.
  No saleable co-product or recovery credit is assumed.

## Screening balance per accepted square metre

Use **ASSUMED** dry density 1,100 kg/m³, zero porosity and 50% nonvolatile
mass in the mixed feed. Apply the EPA example's 65% to nonvolatile mass
(ASSUMED applicability). Assume complete volatile loss, no cure mass exchange,
no rework and no mixing or gun residue for this calculation. All results below
are **calculated**, rounded at the end.

- Deposited solids = 1 m² × 0.000050 m × 1,100 kg/m³ = **55.0 g**.
- Solids sprayed = 55.0 / 0.65 = **84.6 g**.
- Overspray solids = 84.6 − 55.0 = **29.6 g**, shared across deposits,
  filter waste and escaped particles.
- Mixed liquid sprayed = 84.6 / 0.50 = **169.2 g**. Volatiles released
  before any treatment = 169.2 − 84.6 = **84.6 g**.
- Coating closure = 55.0 + 29.6 + 84.6 = **169.2 g**. The unchanged panel
  cancels. Cleaner and filter media need separate inventories.

## Before starting a process folder

Keep **P3** pending confirmation of chapter scope and a commercial shop case.
Obtain measured cured density, mixed solids fraction, panel-specific transfer,
film tolerances, inspection protocol and reject rate. Reconcile purchases with
gun residue and cleaning losses. Measure particle capture, solvent speciation
and exhaust treatment, confirm waste destinations and allocate metered booth
energy and compressed air over accepted area.
