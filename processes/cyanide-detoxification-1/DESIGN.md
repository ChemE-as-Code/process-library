# Cyanide detoxification before biological treatment

## Decision and evidence boundary

Propose peroxide oxidation of the segregated aqueous S16 purge from
[hydrogen-cyanide-1](../hydrogen-cyanide-1/process/flowsheet.yaml). This stream
has a quantified molecular HCN load, no modelled solids and a defined takeoff
before dilution with S10. Use the upstream design case of 3640.01 kg/h,
278.15 K and 300 kPa, with mole fractions HCN 0.000316419, NH3 0.000982404
and water 0.998701177. The upstream state is assumed and the split calculated.
These are inlet conditions only. Site, annual hours, variability, pH,
alkalinity, metals, thiocyanate and competing organic demand remain open.

ASSUMED for screening, count the HCN component as free cyanide equivalent.
Free means HCN plus CN⁻. Weak-acid-dissociable (WAD) includes free plus
cyanide released from labile complexes. Total also targets strong complexes
such as iron cyanides, subject to method recovery. Never add these overlapping
results. Obtain matched free, WAD and total assays as CN on inlet and outlet
with reporting limits, preservation and solids basis agreed. No WAD or total
assay follows from the molecular balance.

### Other proposed interfaces

The following mole fractions are model components from the linked flowsheets,
not analytical measurements.

- [sodium-cyanide-1](../sodium-cyanide-1/process/flowsheet.yaml) S16 has the
  same HCN mole fraction at 3563.69 kg/h. S10 lists ammonia and water.
  S26 omits possible hydrolysis traces. Reuse on S16 is plausible after sampling.
- [acrylonitrile-1](../acrylonitrile-1/process/flowsheet.yaml) S24 explicitly
  gives zero HCN with dissolved nitriles. [adiponitrile-1](../adiponitrile-1/process/flowsheet.yaml)
  S9 lists nitriles without a cyanide assay. Neither establishes a positive
  free cyanide load. Screen plating wastes separately for metal complexes.
- [cyanocobalamin-1](../cyanocobalamin-1/process/flowsheet.yaml) S39 has
  NaCN mole fraction 7.13797e-07 before R301. Its [design](../cyanocobalamin-1/DESIGN.md)
  already assumes peroxide destruction. Avoid double counting this operation.

[Coverage](../../coverage.yaml) separates chemical production from wastewater
treatment. No dedicated cyanide pretreatment route was found. Keep the related
production and treatment scopes listed in [#1447](https://github.com/ChemE-as-Code/process-library/issues/1447)
(including #936, #124, #45, #958, #791, #1023 and #1406) as interfaces.
Only the supplied issue context was reviewed. No children or coverage claim.
Gold tailings require a separate slurry case with entrained liquor, solids
assays, mineral oxidant demand, settling and impoundment boundaries.

## Route screen

Original atom and charge balances below use ASSUMED rounded atomic masses
in g/mol (H 1.008, C 12.011, N 14.007, O 15.999, Na 22.990, S 32.06,
Cl 35.45). Demand is the reagent coefficient times molar mass divided by
the CN coefficient times 26.018, in kg active reagent per kg CN⁻ converted.
Practical ranges in parentheses are Botz's mining experience [A] on the
same mass basis, with no transfer of dose or removal guarantees to S16.

| Route | Ideal reaction | Demand and decision |
|---|---|---|
| Copper-catalysed peroxide | CN⁻ + H₂O₂ → OCN⁻ + H₂O | 1.31 H₂O₂ (2–8). Preferred for clear liquor because it adds no chloride or sulfate from the oxidant and avoids gas transfer. Verify Cu requirement and removal. |
| Alkaline chlorine | CN⁻ + Cl₂ + 2OH⁻ → OCN⁻ + 2Cl⁻ + H₂O | 2.73 Cl₂ (3–8). Ammonia competes and chloramines may persist [B]. |
| Alkaline hypochlorite | CN⁻ + OCl⁻ → OCN⁻ + Cl⁻ | 2.86 NaOCl. Both chlorine routes increase salt load. Control toxic cyanogen chloride intermediate and screen organics for adsorbable organic halogens (AOX). |
| INCO, Cu and air | CN⁻ + SO₂ + O₂ + 2OH⁻ → OCN⁻ + SO₄²⁻ + H₂O | 2.46 SO₂ (3.5–4.5) plus 1.23 O₂. Slurry precedent [B], with aeration, sulfate and base demand. |
| Caro's acid | CN⁻ + H₂SO₅ + 2OH⁻ → OCN⁻ + SO₄²⁻ + 2H₂O | 4.38 H₂SO₅ (5–15). Candidate for slurry without added Cu [A]. Compare INCO followed by Caro polishing only if residual WAD justifies extra acid handling. |
| Ozone | CN⁻ + O₃ → OCN⁻ + O₂ | 1.84 O₃. On-site generation, gas transfer and off-gas destruction complicate scale-up [C]. |
| Pressure hydrolysis | CN⁻ + 2H₂O → HCOO⁻ + NH₃ | No oxidant. Heating dilute water under pressure and treating ammonia and formate weigh against this option [D]. |
| Legacy iron capture | 4Fe³⁺ + 3[Fe(CN)₆]⁴⁻ → Fe₄[Fe(CN)₆]₃(s) | No oxidant. Illustrative precipitation of existing ferrocyanide transfers cyanide to sludge [A]. |

Cyanate retains nitrogen. Hydrolysis can give OCN⁻ + H⁺ + 2H₂O →
HCO₃⁻ + NH₄⁺. Further chlorination can instead give 2OCN⁻ + 3OCl⁻ +
H₂O → 2HCO₃⁻ + N₂ + 3Cl⁻, raising ideal overall NaOCl demand to
7.15 kg/kg CN⁻ by the same calculation. Bicarbonate partitions with CO₂
according to pH. Credit neither downstream reaction in the reference case.
Assume no destruction of strong iron complexes. Copper may precipitate them
[A], so reconcile total cyanide in both water and solids.

## Treatment boundary and release decision

Include enclosed equalisation, alkaline conditioning, mixed liquid oxidation,
metal hydroxide precipitation and clarification where needed, oxidant removal
and a release hold. Falling pH shifts free cyanide toward volatile HCN [A].
Segregate acid, require pH alarms and isolation, HCN detection, captured
vents and assessed abatement before any pressure change or final pH trim.
Account for peroxide decomposition to oxygen and water, heat release and
materials compatibility. Keep contaminated sludge, vent residues and spent
quench within the waste balance through handoff for authorised management.
Dissolved salts and ammonia travel with the water.

Prefer batch verification for variable loads. Consider continuous stirred
tanks with diversion on excursions only after characterising peaks and
analyser delay. Hold off-spec liquor for reassessment. No routine recycle
or saleable co-product assumed. The reference flow is clarified aqueous
effluent for [utility-wwtp](../utility-wwtp/README.md), conditional on site
agreement for free, WAD and total cyanide separately, pH, residual peroxide,
cyanate, ammonia, metals, salinity and biological inhibition. All limits and
outlet rates remain open. No direct discharge or automatic wastewater link.
Upstream manufacture, biological treatment and final disposal lie outside.

Proposed supply links are `hydrogen-peroxide-1` (convert active mass to
solution using its manifest), `chlor-alkali-1` for caustic or alternative
chlorine, `hydrated-lime-1` for neutralisation, `sulfuric-acid-1` for Caro
generation, `asu-1` for oxygen if needed, `utility-cooling-tower` for cooling
and `utility-steam-ng-boiler` for hydrolysis heat. Grid power, process air,
copper sulfate, iron salts, hypochlorite, SO₂, ozone generation, quench and
sludge treatment need supply or site models. Utility intensities are open.

## Evidence and next decision

| Source | Year and locator | Access, reading and reuse |
|---|---|---|
| A. M. Botz, [Overview of Cyanide Treatment Methods](https://www.911metallurgist.com/wp-content/uploads/2016/07/Cyanide-Destruction-Methods-and-Process.pdf) | 1999 Gold Institute booklet, SO₂/air through iron precipitation and stripping sections | Open reprint, relevant sections read. Copyright retained, facts only. |
| B. US EPA, [Treatment of Cyanide Heap Leaches and Tailings](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/cyanide.pdf) | 1994, EPA530-R-94-037 §§3.3–3.6 | Open report, process and mine examples read. Facts only. |
| C. US EPA, [Development Document for Metal Products & Machinery Effluent Guidelines](https://www.epa.gov/sites/default/files/2015-11/documents/mp-m_dd_2003.pdf#page=235) | 2003, chapter 8, ozone oxidation of cyanide | Open, relevant passage read. Facts only. |
| D. [High-cyanide-content wastewater treatment system and treatment method](https://patents.google.com/patent/CN106629878A/en) | 2017, CN106629878A, method sequence | Open translated search excerpt read only. Chemistry pointer, no performance or patent clearance inferred. |
| [Cyano Compounds, Inorganic, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a08_159.pub3) | pub3, year unverified, §2.1.5 pp. 685–686, §2.4 p. 696, §3 pp. 697–698 | Licensed pointer from issue only. Not consulted or used for values. |

Mine examples [B] distinguish WAD removal from total removal but provide
no matched S16 benchmark. Next deliverable after human acceptance is a
feed and outlet assay brief with paired treatability results and a nitrogen
balance. Require an aqueous electrolyte model for HCN and ammonia partitioning
and metal complexation, verified vapour equilibria, kinetics, catalyst losses,
residence time, temperature and pressure window, conversion, selectivity,
solids splits and energy data before sizing. Human review remains open.
No flowsheet, inventory or progression to 3D is authorised by this brief.
