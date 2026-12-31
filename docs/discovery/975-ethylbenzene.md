# Ethylbenzene for styrene production

**Unreviewed discovery brief** · [Issue #975](https://github.com/ChemE-as-Code/process-library/issues/975) · P1 shared feedstock · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174)

The industrial service is purified ethylbenzene (EB) delivered to storage or
to a styrene plant. The existing [ethylbenzene-1 design][design] models this
handoff at S22. Its simulated purity falls short of the commercial target below.

## Demonstrated routes

Capacities are annual nameplates in thousand metric tonnes of EB (kt/a).
Counts refer to the reporting dates of the sources.

| Feed and route | Evidence of operation and limits |
| --- | --- |
| Benzene and concentrated ethylene, liquid zeolite | [UOP][uop], p. 2, Commercial Experience (2016), reports commissioning a 250 kt/a Japanese unit in 1990 and 24 units operating worldwide by publication. The 65–1,250 kt/a range covers project awards including revamps. Actual output at either extreme is OPEN. |
| Benzene and pure ethylene, vapour phase | [Xue et al.][xue], §2, PDF p. 2, report a 160 kt/a plant built at Changzhou in 2005. |
| Benzene and dilute refinery ethylene | [Xue et al.][xue], §3, PDF pp. 2–3, report two commercial installations and typical capacity around 100 kt/a limited by off-gas supply. They separately count plants under construction. |
| Benzene and ethanol | [Xue et al.][xue], §4, PDF p. 3, report catalyst use at one 200 kt/a industrial plant. Independent confirmation of sustained throughput is OPEN. |
| Benzene and ethylene, liquid aluminium chloride | Industrial predecessor at Danhua, replaced by vapour-phase technology. Original capacity OPEN. [Xue et al.][xue], §§1–2, discuss corrosion and disposal. |
| Recovery from mixed C8 aromatics | The [OSTI abstract](https://www.osti.gov/biblio/6724133) documents commercial superfractionation and pilot evidence for adsorption. Capacities and commercial adsorption deployment are OPEN. |

**Select liquid-phase zeolite alkylation with separate transalkylation.**
The commissioned train and operating fleet establish industrial scale, and
the same licensor documents both feed acceptance and EB quality. This case
can supply a styrene unit independently of local refinery gas availability.
[Design D-001][design] records zeolites at four of five plants in the
[EU LVOC BREF][eu], Table 5.9. That sample establishes neither a liquid-phase
share nor an EU market share. **OPEN** direct verification of chapter 5.
The JRC link redirected to a service outage page. All BREF comparisons here
use the library's recorded readings.

## Commercial boundary

[UOP][uop], p. 2, Feedstock and Products, gives the following EBOne basis.

- Receive benzene at least 99.9 wt% pure. The separate EB entry lacks an
  explicit unit and limit direction. **OPEN** confirm allowable EB in benzene.
- Receive polymer-grade ethylene at least 99.9 vol% pure. Maximum impurities
  in ppm by volume are 10 acetylene, 1 dienes, 25 propylene and 100 total C3+.
- Deliver EB at least **99.97 wt%** with xylenes below detection. **OPEN**
  analytical detection limit and buyer-specific acceptance criteria. This
  is a licensor's styrene-feed specification.

Follow [UOP][uop], pp. 1–2, and the [design boundary memo][design].
R-101 adds ethylene to excess benzene. R-102 transfers ethyl groups from
polyethylbenzenes (PEB) to benzene. C-201 recovers benzene for both reactors.
C-202 sends overhead EB through cooling to S22. C-203 returns overhead PEB
to R-102 and discharges heavy flux oil to storage. **OPEN** flux oil
composition and final use. Keep it separate from product credit.

Include commercial recycle cleanup when counting vent gas, light
non-aromatics and separated water. The concept assumes dry pure feeds and
omits the lights column and vent treatment. **OPEN** discharge rates,
treatment destinations and spent catalyst disposal after regeneration.
Account for imported steam, electricity and cooling water and exported
steam separately. Feed manufacture, storage, utility generation, catalyst
regeneration and all [styrene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/styrene-1)
dehydrogenation and recovery lie outside. **ASSUMED** any benzene returned
from styrene crosses the inlet and displaces purchased benzene subject to
quality checks. Only the C-201 return is internal benzene recycle.

## Checks against the concept

- **ASSUMED** [D-002][design] sets 400 kt/a of product over 8,000 h/a
  (50 t/h), distinct from the preliminary 500 kt/a suggestion in #975.
- **Calculated** from C₆H₆ + C₂H₄ → C₈H₁₀, ideal consumption per tonne of
  pure EB is 78.11/106.16 ≈ 0.736 t benzene and 28.05/106.16 ≈ 0.264 t
  ethylene using rounded formula masses in kg/kmol. Recycles cancel.
- **Calculated purity check** using [D-014][design] S22 at 99.944 mol%
  EB and D-002's 20 mol ppm diethylbenzene, with the balance benzene.
  Weighting mole fractions by formula masses (134.22 kg/kmol for
  diethylbenzene) gives about **99.958 wt% EB**. **OPEN** tighter benzene
  separation and evidence on xylenes, which this composition omits.
- [D-005 and D-015][design] report 0.7374 t benzene and 0.2669 t ethylene
  per tonne EB versus BREF §5.3.4.1 ranges of 0.735–0.746 and
  0.254–0.265 t/t respectively. The heavy surrogate affects ethylene use.
  Tar at 4.30 kg/t was **ASSUMED** from the midpoint of 3–5.6 kg/t
  (§5.3.6.1.2), so agreement is built in. Electricity including D-020
  consumables is 7.8 kWh/t versus 25–32 kWh/t (§5.3.5). **OPEN** reconcile
  compression, drying and cooling duties before using this as a plant total.

[design]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethylbenzene-1/DESIGN.md
[eu]: https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/JRC109279_LVOC_Bref.pdf#page=274
[uop]: https://www.honeywell.com/content/dam/uop/en-us/documents/industry-solutions/petrochemicals/aromatic-derivatives/uop-lummus-EBOne-process-datasheet.pdf
[xue]: https://www.osti.gov/etdeweb/servlets/purl/22176058
