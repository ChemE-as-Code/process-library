# Equipment, reactors and energy utilities

[P3 bibliography review #860](https://github.com/ChemE-as-Code/process-library/issues/860)
for the [inventory #174](https://github.com/ChemE-as-Code/process-library/issues/174).

Follow the output across the plant boundary. A specified material needs a
production route. Delivered energy or a site service belongs with utilities.
Keep hardware inside the consuming process unless its manufacture is itself
the subject. Methods and broad surveys stay in the bibliography.

## Record register

Numbers follow issue order within [Ullmann](https://doi.org/10.1002/14356007)
(U) and [Kirk-Othmer](https://doi.org/10.1002/0471238961) (K). The issue supplies
the title metadata. Each record has one primary disposition below. There are
no exact repeated titles. Grouped records share a review question, sometimes
only in part. Whether similar articles are revisions is **OPEN**.

### Production leads

| Record | Title | Follow-up |
|---|---|---|
| U1 | Aviation Turbine Fuels | Conventional Jet A-1 |
| U11 | Heat Storage Media | Formulated storage material |
| K19 | Diesel Fuels for Compression Ignition Internal Combustion Engines | Finished road diesel |

### Utility leads

| Record | Title | Service to investigate |
|---|---|---|
| U3 | Combustion | Boiler steam, shared with K1 |
| U16 | Nuclear Technology, 2. Power Reactors, Survey | Electricity, shared with K8 |
| U21 | Thermoelectricity | Electricity recovered from waste heat |
| U26 | Vacuum Technology | Central vacuum supply |
| K1 | Combustion Science and Technology | Same boiler screen as U3 |
| K8 | Nuclear Reactors | Same fission screen as U16 |
| K17 | Fusion Energy Harnessing, Reactor Technology, and Sustainability | Separate electricity route, deployment OPEN |

### Reusable equipment

| Records | Titles in record order | Where to use them |
|---|---|---|
| U2, U6 | Catalytic Fixed-Bed Reactors · Fixed-Bed Reactors | Share a packed-bed review for the catalytic case in `hydrotreating-1` |
| U4 | Continuous Mixing of Fluids | Continuous subset of K7 |
| U5 | Electrochemical Reactors | Cell boundary in `hydrogen-pem-electrolysis-1` |
| U12, U19, U20 | Loop Reactors · Stirred Tank Reactors · Stirred-Tank and Loop Reactors | U20 overlaps both circulation and agitation topics |
| U13, U15 | Membrane Reactors · Microreactors | Separate membrane function from channel geometry |
| U14, K2, K3 | Metallurgical Furnaces · Furnaces, Electric · Furnaces, Fuel-Fired | Match metallurgical duty to heat source before counting furnace alternatives |
| U17, U23 | Radial-Flow Packed-Bed Reactors · Three-Phase Trickle-Bed Reactors | Extend U6 by flow direction or phase contact respectively |
| U22 | Thin-Film Reactors | Film contact and residence time |
| U24, U25 | Tubular Plug Flow Reactors · Tubular Reactors | Check the plug-flow assumption within the tube family |
| K7 | Mixing and Blending | Blend preparation for K19 |
| K9, K10 | Piping Systems · Pumps | Distribution and circulation within a utility loop |
| K12, K18 | Tanks and Pressure Vessels · Pressure Vessels | Review pressure containment once, retain tank storage separately |
| K13, K15 | Multiphase Reactors for Cell Culture Technology · Two- and Three-Phase Chemical Reactors | Shared phase-contact question with U23, distinct applications |

### General references

| Records | Titles in record order | Scope |
|---|---|---|
| U7–U10 | Heat Exchangers, 1. Fundamentals and General Design Methodology · 2. Heat Transfer for Heat Exchanger Design · 3. Phase Change in Heat Exchanger Design · 4. Auxiliary Issues in Heat Exchanger Design | Complementary parts of one design series |
| U18, K11 | Reactor Types and Their Industrial Applications · Reactor Technology | Overlapping selection surveys |
| K4 | Heat Exchanger Network Design | Site integration across units |
| K5, K16 | Heat Transfer · Heat Transfer and Heat Exchangers | Shared fundamentals with U8, equipment overlap with U7–U10 |
| K6 | Mass Transfer | Transport across phases |
| K14 | Bioreactor Scale-Up | Method applicable to K13 |

**Reconciliation** from the register, counting each title before merging follow-up work.

| Encyclopedia | Production | Utility | Equipment | General | Total |
|---|---:|---:|---:|---:|---:|
| Ullmann | 2 | 4 | 15 | 5 | 26 |
| Kirk-Othmer | 1 | 3 | 9 | 6 | 19 |
| Total | 3 | 7 | 24 | 11 | 45 |

## Coverage decisions

The following keys refer to the repository's `coverage.yaml`. The titles
supply no scale, design inputs or evidence of product qualification.

- **Jet A-1.** Carry straight-run kerosene hydrotreating in
  [#859](859-aviation-fuels.md) through to the blending boundary in
  [#956](956-aviation-turbine-fuel-blending.md). The
  [KNPC project booklet](https://www.knpc.com/getmedia/09a27b40-c0da-4c36-829b-f940ad777a15/cfp-booklet.pdf?ext=.pdf#page=14)
  provides a refinery lead. Check stream compatibility with the
  `hydrocracking` case `hydrocracking-1`. The `e-fuels` model `e-fuels-1`
  follows a separate synthetic route. Final blend qualification remains **OPEN**.
- **Road diesel.** The `hydrotreating` case `hydrotreating-1` supplies a
  low-sulfur diesel stream. Keep ester production under `biodiesel`
  (`biodiesel-1`). Follow [#1397](1397-diesel-fuels.md) for blending and
  release. A named plant using the proposed recipe remains **OPEN**.
- **Storage medium.** Reuse [#966](966-phase-change-storage-media.md)
  for preparing thickened Glauber's salt. Its experimental evidence applies
  to that formulation. Commercial production is **OPEN**. Charging and
  discharging a store would require a separate heat delivery balance.
- **Steam.** Reuse `steam-generation` and `utility-steam-ng-boiler` for
  gas firing. Check `utility-chp-gas` for joint heat and power. The
  `electric-boiler` variant remains a gap for a comparison at the same
  steam header. [BASF’s Ludwigshafen announcement](https://www.basf.com/global/en/media/news-releases/2026/12/p214-26)
  describes planned integration into a site steam network. Commissioning,
  measured duty and condensate return are **OPEN**.
- **Electricity.** Under `power-generation`, distinguish `power-generation-1`
  (gas combined cycle) and `power-generation-coal-1` from the uncovered
  pressurized-water route. The [EIA reactor overview](https://www.eia.gov/energyexplained/nuclear/nuclear-power-plants-types-of-reactors.php)
  supports the primary coolant to secondary steam to turbine-generator
  sequence. Trace net export after plant loads. A matched plant balance is
  **OPEN**. [Fuel fabrication](2860-nuclear-fuel-fabrication.md) ends upstream.
  Keep fusion separate. For thermoelectric recovery, the host heat stream,
  cooling demand and demonstrated net output remain **OPEN**.
- **Vacuum.** Screen a shared liquid-ring pump station serving process
  vents. Define service at the suction header and include seal-water cooling
  and discharge separation. A documented shared installation, suction
  conditions and gas load are **OPEN**. Keep dedicated pumps with their host.
