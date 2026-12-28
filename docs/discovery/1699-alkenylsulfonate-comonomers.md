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
- **Alternative supplier** `sodium-sulfite-1` makes anhydrous sodium sulfite.
  Dissolve it for direct sulfite substitution. It cannot replace aqueous
  bisulfite mass for mass.
- **Candidate demand** [acrylic fibre #994](https://github.com/ChemE-as-Code/process-library/issues/994)
  could incorporate ionic sites for dye uptake. Confirm the monomer,
  dosage and allowable chloride, residual sulfite and volatile organics.

## Route evidence and boundary

Ullmann §2 as summarized in #1699 points to allyl chloride with aqueous
bisulfite. Add caustic to supply the second sodium and generate sulfite.
For methallyl chloride use aqueous sulfite directly. Uncomplexed SO3 risks
further sulfonation. GB1580236A (description) supports stirred aqueous
sulfite substitution for both chlorides, with metered caustic for pH control.
For allyl it describes 33–70 °C, 1–2.3 bar and pH 7–11 with **10–40 mol%
excess chloride reagent**. Verify pressure reference and phase behavior.
Competing hydrolysis consumes base and produces allyl alcohol
(C3H5Cl + NaOH → C3H6O + NaCl).

Vinyl requires a separate boundary (Ullmann §2). Either hydrolyse the
cyclic ethylene/SO3 adduct under alkaline conditions or eliminate HCl
from sodium 2-chloroethanesulfonate with base. Source that intermediate
via ethyl chloride sulfochlorination or vinyl chloride/bisulfite addition.
The ethylene route needs a sulfate balance in place of the chloride balance.

## Screening inventory

ASSUMED single site in Germany, 1,000 t/y active for scaling only.
Gate covers feed mixing through aqueous dispatch and segregated wastes.
Exclude upstream manufacture, final waste treatment and polymerisation.
Per 1,000 kg **100% active equivalent**, use the net reaction

C3H5Cl + NaHSO3 + NaOH → C3H5NaO3S + NaCl + H2O

ASSUMED limiting case with complete conversion, selectivity and recovery,
no catalyst, 5 mol% excess bisulfite and one equivalent of caustic.
This reverses the patent's excess to test sulfur carryover. Rounded
formula masses in equation order are 76.52, 104.06, 40.00, 144.12,
58.44 and 18.02 kg/kmol (ASSUMED calculation precision).

| Gate stream | kg per tonne active | Accounting split (kg) |
| --- | ---: | --- |
| Liquid chloride feed | 532.01 | 530.95 reactive and 1.06 impurities |
| Aqueous bisulfite, 25 wt% ASSUMED | 3032.56 | 758.14 reagent and 2274.42 water |
| Aqueous caustic | 555.09 | 277.55 base and 277.54 water |
| Makeup water, ASSUMED | 1500.00 | dilution and washing |
| Product solution | 3333.33 | 1000 active and 2333.33 water |
| Waste brine | 2285.27 | 405.50 NaCl, 36.10 NaHSO3 equivalent and 1843.67 water |
| Organic purge | 1.06 | feed impurities only |

Inputs and outputs each total **5619.66 kg** at displayed precision.
Water includes about 125.03 kg formed. All dissolved impurities assigned
to brine is an ideal split. Route organic by-products to the purge when
measured. Their generation is zero only in this limiting case.

## Weakest numbers and next decision

The weakest figures are the perfect salt split, product strength, excess
and wash demand. A filter alone cannot separate dissolved salts.
Next deliverable after review is a **BFD** testing stirred contact,
volatile stripping and condensation, evaporative NaCl crystallisation,
solid separation, cake dissolution to brine and liquor dilution.
Measure residual chloride and active losses before accepting that sequence.
Hold condensate recycle pending assay. Reuse evaporator and crystalliser
concepts from sodium sulfite production subject to solubility tests.

Screen electrolyte NRTL against measured mixed-salt solubility and
organic/water VLE and LLE. Missing data include residence time, kinetics,
per-pass and overall yields, recycle purge, polymerisation stability,
chloride corrosion and containment of volatile feed. Check inerting,
reaction cooling and relief before equipment selection. Steam, cooling
water, nitrogen and power duties and any fuel demand remain unquantified.
No plant consumption benchmark or basis for 3D work.

## Source register and reuse

- [Ullmann, Sulfonic Acids, Aliphatic](https://doi.org/10.1002/14356007.a25_503),
  original four-page edition, §1 pp. 2–3 and §2 pp. 3–4. Read by issue
  author per #1699. Only issue notes consulted here. No numerical inputs.
- [GB1580236A](https://patents.google.com/patent/GB1580236A/en),
  description of reaction conditions and concurrent hydrolysis, public
  indexed excerpt read. Full pagination and examples unverified.
- Local coverage and supplier process.yaml entries reviewed for interfaces.
  Original notes and calculations only. No third-party passages, figures,
  tables or licensed database values reused.
