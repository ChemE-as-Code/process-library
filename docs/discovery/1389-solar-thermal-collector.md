# Solar thermal collector manufacture (Apricus FPC-A26)

[Issue #1389](https://github.com/ChemE-as-Code/process-library/issues/1389) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

| Collector | Commercial evidence | Decision |
| --- | --- | --- |
| Glazed flat plate with selective absorber | [Apricus FPC-A26](https://www.apricus.com/FPC-A26-Flat-Plate-Collector-pd41127356.html) gives both dry mass and aperture. Its [FPC range](https://www.apricus.com/Flat-Plate-Solar-Collectors-pl3881275.html) identifies the metals and joining methods. | Keep. The assembly can be specified and weighed independently of heat delivery. |
| Evacuated tube | [Apricus ETC](https://www.apricus.com/Evacuated-Tube-Solar-Collectors-pl3681275.html) offers the ETC-30 with a manifold and individual heat pipes. | Defer. Evacuation, sealing and tube rejection need a separate production balance. |
| Unglazed polymer pool panel | [SunEarth](https://sunearthinc.com/solar-pool-heating/) markets polypropylene Oasis collectors for residential pools. Exact glazing configuration **OPEN**. | Defer. Forming polymer flow passages would replace the metal absorber fabrication line. |

These listings establish product offerings. Deployment and throughput of the particular
factory route below remain **OPEN**. Concentrating collectors would require a separate
reflector and receiver boundary. No mirror glass bending or silvering enters this module.

## Product and gate

The functional unit is one accepted, dry, unpackaged FPC-A26 at the factory gate.
Its aperture is 2.26 m², gross area 2.42 m² and dry mass 38.5 kg (A).
The corresponding mass per aperture area is 38.5 / 2.26 ≈ 17.0 kg/m² (*calculated*).
Use aperture for comparison across collectors. Actual sheet and glass cut sizes are **OPEN**.

Use the FPC family construction (B) for this model (**ASSUMED**). The plant buys
selectively coated aluminium coil, copper tubing, toughened glazing, extruded
aluminium rails, aluminium backing sheet, melamine foam and seals. It cuts the
absorber, fabricates the risers and headers, joins the absorber and assembles the
housing and module on site. This make-or-buy split is **ASSUMED**.
No heat-transfer fluid is supplied. Mounting hardware, external piping, pumps,
storage, installation, operation, heat output and end-of-life treatment are outside the gate.

## Bill of materials

Net retained masses per module exclude process losses. Only the total is reported.
The split is a screening estimate pending a teardown or supplier parts list (**OPEN**).

| Retained component | kg per module | Basis |
| --- | ---: | --- |
| Toughened cover | 19.4 | **ASSUMED** full gross footprint × 3.2 mm thickness × 2,500 kg/m³ density, rounded (*calculated* from A and assumed dimensions and density) |
| Aluminium absorber including selective film | 2.4 | **ASSUMED** near aperture area × 0.4 mm × 2,700 kg/m³, rounded (*calculated* using A and assumed gauge and density). Film mass separately **OPEN**. |
| Copper risers, headers and brazed joints | 6.0 | **ASSUMED** |
| Melamine foam | 1.0 | **ASSUMED** mass, material from A |
| Frame, back sheet, seals and fasteners | 9.7 | *calculated* residual from A less the **ASSUMED** lines above. Individual weights **OPEN**. |
| Dry module | 38.5 | A |

The residual enforces mass closure by construction. It cannot validate the estimates
or establish gross purchases without cutting yields and reject rates.

## Manufacturing sequence

B supports the two joining methods and layer arrangement. The remaining operations,
utilities and waste streams are **ASSUMED** for scoping. Quantities are **OPEN**.

1. Upstream, a supplier cleans aluminium strip, sputters a selective film and recoils the strip. Coating targets, process gases, cleaning chemistry, vacuum power, spent targets, wash effluent and pump exhaust belong to that supplier. Actual coating chemistry and deposition method are **OPEN**. Count the coated coil once.
2. Unwind and shear the absorber blanks. Cut and form copper tube, prepare header openings and braze the risers into the headers (B). Collect aluminium trim and copper cuttings separately. Account for purchased filler, flux and fuel gas, combustion exhaust, brazing fumes and flux residues.
3. Ultrasonically weld the aluminium plate to the copper risers (B). Track electricity for cutting, welding and extraction and segregate rejected mixed-metal absorbers.
4. Cut the rails, back panel and insulation. Fit the backing, foam and absorber into the frame, seal the tube penetrations and secure the purchased glazing. Collect metal and foam offcuts, seal waste and broken glass.
5. Pressure-test the circuit with water, inspect for leaks, drain and dry before release. Record test-water makeup and discharge, drying electricity, rework and unrecoverable rejects. Test pressure, hold time and acceptance limits are **OPEN**. The operating rating in A does not establish a factory test protocol.

## Source register

| Key | URL | Section consulted | Reuse |
| --- | --- | --- | --- |
| A | [Apricus FPC-A26](https://www.apricus.com/FPC-A26-Flat-Plate-Collector-pd41127356.html) | Product Description, Basic Specifications and following insulation note | Individual product facts in original wording only |
| B | [Apricus flat plates](https://www.apricus.com/Flat-Plate-Solar-Collectors-pl3881275.html) | Construction breakdown covering glass, absorber, insulation, back sheet, riser and header pipe, aluminium rails | Construction facts only, no diagram |
| C | [Apricus evacuated tubes](https://www.apricus.com/Evacuated-Tube-Solar-Collectors-pl3681275.html) | Heat pipe and manifold descriptions, ETC-30 manifold size discussion | Product facts only |
| D | [SunEarth pool heating](https://sunearthinc.com/solar-pool-heating/) | FAQ comparing copper and polypropylene collectors | Product facts only |

**OPEN** — [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Solar Energy Materials
For Thermal Applications*, chapter edition, DOI and sections unverified. The
[issue](https://github.com/ChemE-as-Code/process-library/issues/1389) points to
[Ullmann Solar Technology](https://doi.org/10.1002/14356007.a24_369.pub2) §2.3 and
[Mirrors](https://doi.org/10.1002/14356007.a16_641.pub2) §5.3. These are citation
leads only. No encyclopedia or licensed database values were used.

**OPEN** — Additional leads yielded no evidence. Magen's Heliocol page returned
an access challenge. The Energy Department water and pool heater pages, an older
Apricus link and the FAFCO pool heating path returned missing pages. Sunstar Solar
and Solar Mats failed DNS lookup and Solar Industries failed certificate verification.
