# Nitrilotriacetic acid and trisodium nitrilotriacetate

[Issue #1626](https://github.com/ChemE-as-Code/process-library/issues/1626) · #306 / #174 · P3 · proposed brief, pending review. No process ID, plant approval or maturity assessment.

## Route and battery limits

Select **one-stage aqueous alkaline cyanomethylation to bulk Na₃NTA solution**. Receive feeds, dissolve NaCN, react ammonia with formaldehyde and NaCN, hydrolyse in the same liquor and strip ammonia continuously during hydrolysis. Condense and capture overheads, test recovered ammonia for reuse, purge contaminants to treatment and adjust product water content before storage. Include vent scrubbing and wastewater treatment through monitored discharge. Exclude upstream manufacture, distribution and downstream use.

This route uses existing salt supply and avoids a separate HCN feed and solid intermediate isolation. Its key uncertainty is whether ammonia removal can suppress glycine, iminodiacetate, glycolate and hexamethylenetetramine formation sufficiently for direct solution sale. The staged alkaline patent below retains ammonia initially. Its feed grades and ammonia removal sequence provide comparison points only.

The two-stage alternative makes hexamethylenetetramine from ammonia and formaldehyde, reacts it with additional formaldehyde and HCN in sulfuric acid, filters and washes the trisnitrile, then saponifies it with NaOH. Isolation could reject soluble impurities. Reconsider if solution purity requires it, accounting for HCN containment, corrosion, filtration, sulfate-bearing mother liquor and wash water.

Optional separate finishes are evaporation, crystallisation, separation and controlled drying to Na₃NTA·H₂O, or sulfuric acid adjustment and crystallisation of free NTA (C₆H₉NO₆), leaving sodium sulfate liquor. Exclude chloroacetate and triethanolamine routes and the biodegradable glutamic acid and methylglycine diacetates.

No matching NTA route appeared in coverage.yaml. The supplied issue descriptions distinguish EDTA (#976, shared chemistry), glycine (#1443, possible impurity), chloroacetic acids (#911) and HCN (#1445). Revisit common ammonia recovery with #976. No live issue audit or child creation.

## Ideal reactive balance

ASSUMED complete conversion and selectivity, no losses or recycle credit. Basis is 1,000 kg anhydrous salt contained in solution. These formal steps track atoms without requiring an isolable intermediate in alkaline liquor.

```text
NH3 + 3 CH2O + 3 NaCN → N(CH2CN)3 + 3 NaOH
N(CH2CN)3 + 3 NaOH + 3 H2O → C6H6NNa3O6 + 3 NH3
Net after NH3 cancellation
3 CH2O + 3 NaCN + 3 H2O → C6H6NNa3O6 + 2 NH3
```

Using [CIAAW abridged standard atomic weights, 2024](https://ciaaw.org/abridged-atomic-weights.htm) (read rows H, C, N, O and Na), salt molar mass in kg/kmol is
6×12.011 + 6×1.008 + 14.007 + 3×22.990 + 6×15.999 = 257.085.
Thus n = 1,000/257.085 = 3.889764 kmol. Rounded masses in kg follow.

| Component | Calculation | kg |
| --- | --- | ---: |
| NH₃ charged | n × 17.031 | 66.25 |
| HCHO | 3n × 30.026 | 350.38 |
| NaCN | 3n × 49.008 | 571.89 |
| Water consumed | 3n × 18.015 | 210.22 |
| NaOH formed and consumed internally | 3n × 39.997 | 466.74 |
| NH₃ liberated | 3n × 17.031 | 198.74 |

Gross closure is 1,198.74 kg in and 1,000 + 198.74 kg out. Net ammonia generation is 132.49 kg. Theoretical external NaOH is zero for NaCN feed. Initial alkalinity, purge losses and pH trim require independent makeup data. Isolated trisnitrile needs the full 466.74 kg external NaOH before any acid neutralisation. Count feed water toward consumption. For active mass fraction w, shipped solution weighs 1,000/w kg. Close remaining water across product, overheads and purge once w and feed assays are agreed.

## Supply interfaces

Proposed receiving grades follow local process.yaml summaries and descriptions and the ammonia DESIGN.md product decision. Confirm actual assays before coupling.

- [formaldehyde-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/formaldehyde-1/process.yaml) supplies 50 wt% aqueous formalin. Check methanol and dilution needs.
- [sodium-cyanide-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-cyanide-1/process.yaml) supplies 98 wt% dry NaCN. Verify free alkali and insolubles. Its internal 45 wt% liquor would require a separate transfer agreement.
- [ammonia-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ammonia-1/DESIGN.md) supplies refrigerated liquid ≥99.5 wt% NH₃ for aqueous preparation and makeup.
- [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlor-alkali-1/process.yaml) supplies 50 wt% aqueous NaOH for alkalinity control or saponification.
- [hydrogen-cyanide-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-cyanide-1/process.yaml) supplies acid-stabilised 99.5 wt% liquid HCN for the acid alternative only. Check stabiliser compatibility. NaCN already includes upstream HCN production.

## Release constraints and evidence

Acid contact with cyanide can evolve highly toxic, flammable HCN. Require segregated acid handling, closed containment, pH monitoring, HCN detection and reviewed vent treatment. Hold acid finishing until residual cyanide clearance. Include ammonia-bearing liquor, scrubber blowdown and cyanide residues in treatment. **Discharge remains unresolved** pending site, receiving system, permit limit for residual cyanide, analytical definition (free or total), averaging period and validated detection limit. Hold off-spec water for retreatment. Occupational limits cannot establish effluent compliance.

Open sources consulted for facts only, with original calculations and scope. No rights to republish source material assumed.

- [US2631165A](https://patents.google.com/patent/US2631165A/en), Example 1 opening and sodium-specific reduced-pressure claim read in excerpts. The example uses 28 wt% aqueous NaCN and 30 wt% formaldehyde. No yield transferred.
- [GB1152896A](https://patents.google.com/patent/GB1152896A/en), abstract read, steps (a)–(e) and subsequent saponification and acidification discussion.
- [NIOSH Pocket Guide, sodium cyanide](https://www.cdc.gov/niosh/npg/npgd0562.html), physical hazards and exposure limits read.
- [Ullmann’s, pub3](https://doi.org/10.1002/14356007.a17_377.pub3), §3 pp. 2–3, issue pointer only, not independently accessed. No numerical inputs. No ECHA dossier relied upon.

## Next deliverable

Prepare a block flow diagram with water, ammonia recycle and treatment streams after brief review. Site, geography, shared-plant campaign capacity, product assay, pH and impurity limits remain open. Obtain a matching continuous benchmark for reactor type, temperature, pressure, residence time, per-pass and overall conversion, side yields, kinetics and catalyst requirement. Validate aqueous electrolyte speciation and NH₃/HCN vapour equilibrium against data before predicting stripping, recovery and purge splits. Check materials compatibility and quantify steam, cooling, electricity and any fuel per tonne. The ideal balance alone cannot validate a plant inventory or balanced PFD. No automatic 3D progression.
