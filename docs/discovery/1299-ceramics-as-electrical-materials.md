# Ceramics as electrical materials — A96 alumina substrates

**P3 · unreviewed** discovery brief for [#1299](https://github.com/ChemE-as-Code/process-library/issues/1299)
under #174 and #306. No process entry proposed yet.

## Product and evidence

Use **1 kg of accepted, bare, single-layer fired substrate** at final inspection.
The commercial benchmark is Unipretec A96, nominally 96% alumina, selecting
0.635 mm finished thickness for thick-film circuits. The [supplier catalogue](https://www.unipretec-ceramic.com/wp-content/uploads/2023/01/Ceramic-Substrate-catalogue.pdf)
identifies tape casting as the usual route for this grade.
[Laser-Cut-Processing](https://www.lcpgmbh.de/en/services/materials/ceramics-glass-silicon)
independently describes downstream processing of commercial ceramic blanks with
as-fired surfaces for thick films. This supports a market for the blank before
circuit fabrication. Plant throughput and deployment of the exact formulation
and kiln sequence below remain **OPEN**.

The [Kirk-Othmer](https://doi.org/10.1002/0471238961) title identifies the family.
Its chapter DOI, edition and sections remain **OPEN**. The issue's pointers to
[Ullmann, Ceramics, Electronic](https://doi.org/10.1002/14356007.a06_079.pub2)
§3.1 and [Insulation, Electric](https://doi.org/10.1002/14356007.a14_321)
§§3.1.2.4–5 distinguish substrates from subsequent metal bonding. No encyclopedia
design values are used. This is a monolithic dielectric with no fibre preform,
reinforcement or matrix infiltration. The [porcelain insulator route](782-technical-ceramics.md)
uses a different mineral body and forming process.

## Purchased powder to inspected sheet

The European Commission's [2007 ceramics BREF](https://mepr.gov.ua/wp-content/uploads/2023/05/cer_bref_eng.pdf)
§§2.3.8.2–7 describes technical ceramic forming and thermal treatment.
The [experimental alumina control](https://pmc.ncbi.nlm.nih.gov/articles/PMC5234029/)
in the zinc aluminate–titania substrate study (table 1 and figure 3b) supplies
a solvent-based tape example. The following combination is **ASSUMED** for screening.

1. Buy sized calcined alumina and a compatible inorganic sintering aid blend.
   Powder production is upstream. Qualify particle distribution and impurities
   before linking to `alumina-1`. Mill with ethanol, xylene and fish oil dispersant.
   Mix in polyvinyl butyral binder, polyethylene glycol and benzyl butyl phthalate
   plasticisers and cyclohexanone. These are laboratory inputs. Commercial
   substitutions, aid chemistry and fresh solvent purchases are **OPEN**.
2. De-air, doctor-blade cast onto a reusable carrier, hot-air dry, strip and cut
   oversize blanks. Determine cutting allowance from measured directional shrinkage.
   Return clean trim to mixing only after checking slurry viscosity and contamination.
   Collect dryer vapours for recovery or abatement. Recovered solvent reused on site
   displaces purchases. Purges and spent carrier leave as waste.
3. Burn out organics progressively in air, then pressureless sinter on setters
   and cool. Vent treated exhaust including carbon dioxide, water and residual
   organic emissions. Record powder dust at extraction filters separately from
   stack releases. Send contaminated fines, wash sludge and spent filters to waste
   treatment and route wash liquid to effluent treatment (BREF §3.3.8.1).
4. Remove loose debris and inspect thickness, flatness, surface finish, cracks
   and electrical insulation. Acceptance limits and sampling plan are **OPEN**.
   Segregate fired rejects for external mineral recovery or disposal without
   product credit. No saleable co-product identified. Exclude polishing, glazing,
   lamination, metallisation, copper bonding, assembly and packaging.

## Mass per accepted kilogram

Let Y be accepted mass divided by all cooled fired mass, and G the fraction of
fresh ceramic solids reaching the kiln after internal trim returns. Both are **OPEN**.
Assume the grade denotes fired mass fraction, all inorganics survive firing
and dry green tape loses 11% on heating (**ASSUMED** transfer of the study's
approximate loss over 190–550 °C to the whole burnout cycle).
The last column is a loss-free handling and inspection limit, G = Y = 1,
with burnout retained.

| Stream | kg per kg accepted | Limiting case |
| --- | ---: | ---: |
| Fresh alumina | 0.96 / (G × Y) | 0.960 |
| Other retained oxides purchased | 0.04 / (G × Y) | 0.040 |
| Unrecovered solids before firing | (1/G − 1) / Y | 0 |
| Dry green blanks entering heating | 1 / (0.89 × Y) | 1.124 |
| Mass leaving the body on heating | 0.11 / (0.89 × Y) | 0.124 |
| Gross fired sheets | 1 / Y | 1.000 |
| Fired rejects | 1/Y − 1 | 0 |

Dry green to accepted yield is **0.89 × Y**. Dimensional shrinkage contributes
no additional mass loss. Burnout loss excludes dryer evaporation and cannot
give total exhaust mass without combustion air. The study's alumina slurry
entries sum to about 103%, so wet feed and solvent recovery need a reconciled
batch sheet. Direct verification of patent CN121362033A was blocked by the
host and remains **OPEN**.

## Energy and qualification

BREF §3.3.8.2, p. 133 reports 12–20 MJ/kg thermal for an electrical insulator
shuttle kiln. **ASSUMED** gross fired denominator gives **12/Y to 20/Y MJ per
kg accepted** for that comparison, or 12–20 at full acceptance. The weighing
point is unclear. The BREF supplies no corresponding substrate duty.
Thin sheets and setter loading can change the mass heated per kilogram sold.

Keep A96 energy **OPEN**. Obtain cycle fuel and electricity readings including
heat-up and idle time, setter load, atmosphere, burnout and sintering profiles,
and accepted mass for the same campaigns. Divide fuel MJ and electrical kWh
separately by accepted kg. Include dryer and abatement heat, mill, vacuum,
fans, cooling water pumps and inspection power once each. Reconcile trim,
dust and reject weights against powder receipts before sizing the line.
