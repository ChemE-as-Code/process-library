# Sodium alkenylsulfonate comonomers

Sourcing brief for [#1699](https://github.com/ChemE-as-Code/process-library/issues/1699)
under #306 and #174. No process ID reserved. Calculation maturity and review
are unassessed. This proposal awaits human acceptance.

## Reference choice and overlap

Start with **sodium allylsulfonate**. It has a specified upstream allyl chloride
grade and a public reaction benchmark shared with the methallyl variant.
The free acids are unstable. Scope the sold form as aqueous sodium salt
(Ullmann, §1), with **30 wt% active ASSUMED** for the reference case.
No customer acceptance of this grade is established.

No matching salt route was found in `coverage.yaml` or local discovery briefs.
Epichlorohydrin shares the feed only. The issue's related sulfonic acid leads
#1635 and #867 need a live scope check before splitting off children.
The following supply links are based on the named library process manifests.

- **Confirmed supplier** `allyl-chloride-1` models liquid ALCP at 99.80 wt%
  allyl chloride including 0.18 wt% 1-chloropropene in the stream.
- **Confirmed grade** `chlor-alkali-1` supplies 50 wt% NaOH solution.
  Return of contaminated brine is speculative pending organics, sulfur
  species and cell-feed limits. There is no net HCl product for
  `hydrogen-chloride-1` in the reference reaction.
- **Reference supplier** `sodium-sulfite-1` supplies anhydrous Na2SO3.
  Dissolving it matches the patent feed and avoids a neutralisation step.
  No library process supplies sodium bisulfite. The alternative in the
  issue's Ullmann notes would require NaHSO3 + NaOH → Na2SO3 + H2O
  before allowing for additional caustic to control pH.
- **Candidate demand** [acrylic fibre #994](https://github.com/ChemE-as-Code/process-library/issues/994)
  could incorporate ionic sites for dye uptake. Confirm the monomer,
  dosage and allowable chloride, residual sulfite and volatile organics.

## Route evidence and boundary

[GB1580236A](https://patents.google.com/patent/GB1580236A/en)
(description, Examples 1–5 and Table 1) supports both substitutions.

- Allyl chloride follows Na2SO3 + C3H5Cl → C3H5SO3Na + NaCl.
- Methallyl chloride follows Na2SO3 + C4H7Cl → C4H7SO3Na + NaCl.
  Examples 3b–5 report 0.6–0.9% methallyl chloride hydrolysis.
- Competing allyl chloride hydrolysis consumes caustic overall via
  C3H5Cl + NaOH → C3H5OH + NaCl.

For allyl, disperse 10–40 mol% excess chloride in preheated 23.5–28 wt%
Na2SO3 solution by vigorous stirring to form an emulsion. Meter NaOH to
hold pH 7–11 (preferably 9–10). Acid from hydrolysis slows substitution
markedly around pH 3–4 and almost stops it below 4. Above 11, hydrolysis
accelerates. Without continued dosing, comparison 1a missed the aqueous
Na2SO3 endpoint of about 0.03 wt% even after 330 minutes.

The allyl chloride/water azeotrope boils near 44 °C at atmospheric pressure,
so the reported 1.0–2.3 bar range is absolute. Its vapour pressure sets
the reflux temperature. Across the 33–70 °C operating window, the patent
reports about 240 min at 44–45 °C, 155 min at 50 °C (1.3 bar), 75 min at
60 °C (1.8 bar) and 40 min at 70 °C (about 2.3 bar) to reach the endpoint.
Heating from 44 to 60 °C in Example 2 took the total to 85 min.
Hydrolysis consumed 0.3–1.4% of charged allyl chloride across Table 1.
Selectivity on converted chloride exceeded 99% through 60 °C.

Distil off excess chloride for reuse. The remaining NaCl-bearing liquor
typically contains 23.5–27.3 wt% sodium allylsulfonate, 2.7–6.5 percentage
points below the ASSUMED 30 wt% dispatch grade. Allow for concentration
and desalting before final adjustment.

Both vinyl routes below rely solely on the issue's Ullmann §2 notes.
These are derived net balances for separate process boundaries.

- Ethylene addition to SO3 followed by alkaline cleavage of the cyclic
  adduct gives C2H4 + 2 SO3 + 3 NaOH → C2H3SO3Na + Na2SO4 + 2 H2O.
- Base elimination from sodium 2-chloroethanesulfonate gives
  ClCH2CH2SO3Na + NaOH → CH2=CHSO3Na + NaCl + H2O.
  The precursor can come from ethyl chloride sulfochlorination with
  subsequent workup or vinyl chloride/bisulfite addition.

## Screening inventory

ASSUMED single site in Germany, 1,000 t/y active for scaling only.
Gate covers feed mixing through aqueous dispatch and segregated wastes.
Exclude upstream manufacture, final waste treatment and polymerisation.

Use Example 1 at 50 °C and pH 9.5 per 1,000 kg **100% active equivalent**.
Approximate the trace sulfite endpoint as complete conversion of limiting
Na2SO3. With rounded masses in kg/kmol, charge 1000/144.12 kmol sulfite
at 25.7 wt% and 1.20 times that molar amount of allyl chloride.
Of 637.14 kg pure chloride charged, 3.50 kg hydrolyses (0.55% of charge)
and 530.95 kg forms active. ASSUME all remaining chloride (102.69 kg)
returns internally at steady state. Fresh chloride replaces both reactions.
Allow one mole NaOH per mole hydrolysed with no initial pH trim.
Use the supplier's 50 wt% basis before dilution in place of the patent's
1 N dosing solution. Count any dilution within makeup water.

| Gate stream | kg per tonne active | Accounting split (kg) |
| --- | ---: | --- |
| Fresh liquid chloride feed | 535.52 | 534.45 allyl chloride and 1.07 impurities |
| Anhydrous sodium sulfite | 874.55 | Na2SO3 |
| Dissolution water | 2528.37 | sulfite feed preparation |
| Aqueous caustic | 3.66 | 1.83 NaOH and 1.83 water |
| Additional makeup water, ASSUMED | 1500.00 | dilution and washing |
| Product solution | 3333.33 | 1000 active and 2333.33 water |
| Waste brine | 2105.04 | 408.17 NaCl and 1696.87 water |
| Organic purge | 3.73 | 2.66 allyl alcohol and 1.07 feed impurities |

Inputs and outputs each total **5442.10 kg** at displayed precision.
The net reactions produce no water. ASSUME complete active recovery,
all salt in brine and quantitative removal of alcohol and feed impurities
to a separate waste stream. These ideal splits require experimental checks.

## Weakest numbers and next decision

The weakest figures are the perfect salt split, product strength, chloride
recovery and wash demand. A filter alone cannot separate dissolved salts.
Next deliverable after review is a **BFD** testing stirred contact,
volatile stripping and condensation, evaporative NaCl crystallisation,
solid separation, cake dissolution to brine and liquor dilution.
Measure residual chloride and active losses before accepting that sequence.
Hold condensate recycle pending assay. Reuse evaporator and crystalliser
concepts from sodium sulfite production subject to solubility tests.

Screen electrolyte NRTL against measured mixed-salt solubility and
organic/water VLE and LLE. Missing data include a rate law, mixed-salt
separation data, active losses in workup, recycle purge requirements, polymerisation stability,
chloride corrosion and containment of volatile feed. Check inerting,
reaction cooling and relief before equipment selection. Steam, cooling
water, nitrogen and power duties and any fuel demand remain unquantified.
No plant consumption benchmark or basis for 3D work.

## Source register and reuse

- [Ullmann, Sulfonic Acids, Aliphatic](https://doi.org/10.1002/14356007.a25_503),
  original four-page edition, §1 pp. 2–3 and §2 pp. 3–4. Read by issue
  author per #1699. Only issue notes consulted here. No numerical inputs.
- [GB1580236A](https://patents.google.com/patent/GB1580236A/en),
  full text read including description, Examples 1–5, comparisons 1a
  and 3a, Table 1 and claims. Example 1 supplies the screening conditions.
- Local coverage and supplier process.yaml entries reviewed for interfaces.
  Original notes and calculations only. No third-party passages, figures,
  tables or licensed database values reused.
