# Motor-fuel alkylate from isobutane and light olefins

[Issue #1275](https://github.com/ChemE-as-Code/process-library/issues/1275) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
P3 · Unreviewed · No process ID reserved · Calculation maturity not assessed.

**Defer Tier 1.** Commercial operation is established. The missing evidence is a
common feed, product and acid balance. Combining the available examples leaves
about 9.46 kg more output than input per tonne (calculated below).

## Product and route choice

The functional unit is **1 t of stabilised liquid alkylate at the unit gate**
(ASSUMED basis). Sell it to the gasoline pool as a blend of branched paraffins.
The sulfuric route gives research octane number (RON) 92–99 [A].
The [gasoline blending brief](858-motor-gasoline-blending.md), component data,
uses RON 94.5, MON 92.3 and vapour pressure 14.5 kPa. The octane range is
compatible. Matching that particular low-aromatics, low-olefins composition,
MON, vapour pressure and sulfur content remains OPEN pending a product assay.

Scope is refinery C3–C5 olefins, mainly butenes (issue scope). The screen
below takes only the butenes as reactive feed. Aromatic substitution belongs
to [#1171](https://github.com/ChemE-as-Code/process-library/issues/1171)
(4-tert-butylphenol), `cumene-1`, `ethylbenzene-1`, `linear-alkylbenzene-1`
and `isobutylbenzene-1`.

| Catalyst | Demonstration and decision |
| --- | --- |
| Sulfuric acid | EPA reports 49 facilities using it [A]. Select this route because the library has a compatible fresh acid grade and a separate regeneration study, and USGS gives a make-up estimate [C]. |
| Hydrofluoric acid (HF) | EPA reports 59 facilities [A]. Internal HF recovery changes the waste balance [A]. The potential for off-site toxic exposure also changes containment needs [D]. |
| Ionic liquid | CSB confirms commercial ISOALKY operation at Chevron Salt Lake City [D]. Catalyst losses, regeneration and utilities for a comparable feed are OPEN. |

These are historical observations. The EPA counts describe catalyst use and
should not be added to estimate unique sites.

## Proposed unit boundary

The following equipment split is ASSUMED around the operations in [A, B].

- Buy a C4 cut after upstream C3 removal and supplemental isobutane.
  Leave cracking, gas recovery and butane isomerisation outside. Inside,
  remove residual sulfur contaminants and free water, dry the feed and send
  drains to refinery water treatment. Contaminant assays and removals are OPEN.
- Mix feed with recycled isobutane and circulating sulfuric acid under
  pressure sufficient to keep liquid phases. Refrigerate to 40–50 °F to
  limit polymerisation and maintain about 90% reactor acid [A].
  Reactor isobutane-to-olefin molar ratio including recycle is OPEN.
  Include refrigeration compression and fractionation reboilers. Electricity,
  refrigeration duty and steam per tonne are OPEN.
- Settle and recirculate the acid phase. Buy strong acid to replace the bleed.
  Keep initial fill and circulating inventory separate from make-up.
  Send spent acid for **external regeneration**. Wash the hydrocarbon with
  purchased caustic and water to neutralise acid carryover [A].
- Recover propane to LPG in a depropaniser, return deisobutaniser overhead
  to reaction and split normal butane from alkylate bottoms in a debutaniser.
  Treat on-spec propane and normal butane as refinery co-products [B].
  Outlet grades and off-spec routing are OPEN. Gasoline blending is outside.

## Screening balance

All rates below are **calculated kg per functional unit** unless marked otherwise.
This tests compatibility of separate sources. It cannot predict plant yield.

**Hydrocarbons.** ASSUMED complete addition of one mole each of butene
and isobutane to a representative octane isomer [D, reaction principle].
With ASSUMED rounded atomic masses C = 12 and H = 1, the formula masses
in g/mol give C4H8 (56) + C4H10 (58) → C8H18 (114).
Thus 1,000 × 56/114 = 491.23 butenes and 1,000 × 58/114 = 508.77
net isobutane. Internal recycle cancels.

Use the [fcc-1 design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fcc-1/DESIGN.md)
LPG yield breakdown (D-004). Raw LPG also contains propane and propylene,
so it fails the C4 feed specification. ASSUMED perfect upstream C3 removal
leaves butenes, isobutane and normal butane in mass proportions
50.60 : 34.79 : 12.68. Scale each by (1,000 × 56/114)/50.60.

| Stream | In | Out |
| --- | ---: | ---: |
| Purchased cut, 491.23 butenes + 337.74 isobutane + 123.10 normal butane | 952.07 | |
| Supplemental isobutane, 508.77 − 337.74 | 171.03 | |
| Alkylate | | 1,000.00 |
| Normal butane, ASSUMED inert and fully recovered | | 123.10 |
| Propane, ASSUMED absent after upstream separation with no cracking | | 0 |
| Hydrocarbon total | 1,123.10 | 1,123.10 |

[butane-isomerisation-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/butane-isomerisation-1/process.yaml)
reports 99.91 wt% isobutane. It is a near match for the supplemental stream,
represented here on a pure basis. Trace components still need routing.

**Acid and closure.** Use the blending brief's 0.71 kg/L as an ASSUMED
density proxy and 159 L per barrel (ASSUMED rounding). USGS reports about
10 kg acid per barrel [C]. Interpret this as solution mass (ASSUMED).
Fresh solution = 1,000 / (0.71 × 159) × 10 = 88.58 kg.
[sulfuric-acid-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sulfuric-acid-1/process.yaml)
matches the selected 98.5 wt% strength, as does the proposed regenerated
product. Count only one supply.

Adopt the [regeneration brief](1687-spent-sulfuric-acid-regeneration.md)
spent-feed example by assumption, 89 wt% acid, 4 wt% water and 7 wt%
organics. This matches that study by construction. A bleed assay is OPEN.
ASSUMED conservation of H2SO4 across make-up and bleed gives
88.5818 × 0.985 / 0.89 = 98.04 kg spent solution.
This lies within EPA's historical 13–30 lb/bbl [B], calculated as
52–121 kg/t using 0.4536 kg/lb (ASSUMED rounding) and the volume above.

- Total in = 1,123.10 + 88.58 = 1,211.68 kg.
  Total out = 1,123.10 + 98.04 = 1,221.14 kg.
  **Residual (in − out) = −9.46 kg** using displayed totals.
- The bleed contains 98.04 × 0.07 = 6.86 kg organics and carries
  98.04 × 0.04 − 88.58 × 0.015 = 2.59 kg extra water
  (components rounded separately). The ideal reaction already assigns
  all reactive feed to alkylate. It leaves no carbon for acid-soluble oil.
  Neither water ingress nor acid losses to washing are quantified.
  Wash inputs, wastewater, vents and other losses remain OPEN on both
  sides of this partial balance. No feed correction or waste credit is taken.

## Releases, hazards and Tier 1 requirements

Track hydrocarbon vents and fugitive emissions [B], spent acid, spent
caustic, sulfate-bearing wastewater, neutralisation sludge and exhausted
light-end sorbents if polishing is used [A]. Send aqueous waste to refinery
treatment and segregate solids for characterisation. Rates are OPEN.
Loss of pressurised flammable hydrocarbons can lead to fire and explosion.
HF can form a toxic airborne cloud and cause systemic injury. Less volatile
sulfuric acid presents severe local corrosive splash and burn hazards [D].
Review isolation, containment and loss of refrigeration before design.

For Tier 1, obtain a simultaneous cut analysis, conversion and selectivity,
light-end recoveries and saleable product assay. Reconcile carbon, sulfur
and water with measured fresh and spent acid strengths and rates, including
wash chemicals and waste. Then size recycle, cooling and separation from
operating data, verify utility and emissions rates and agree how the
refinery accounts for co-products and returned acid. Keep this unit separate
from blending and regeneration so neither loop is counted twice.

## Source register

Page references below identify the evidence used. Only isolated facts are
used from public federal reports. No third-party illustrations or text are reused.

| Key and title | Locator | Reuse |
| --- | --- | --- |
| A · US EPA, [Study of Selected Petroleum Refining Residuals, Industry Study, part 2](https://archive.epa.gov/epawaste/hazard/web/pdf/study_p2.pdf) (1996) | §3.6, printed pp. 73–75 | Public federal report, facts only |
| B · US EPA, [Profile of the Petroleum Refining Industry](https://archive.epa.gov/sectors/web/pdf/petrefsn.pdf) (1995) | Alkylation, printed pp. 27–28 | Public report with contractor contributions, facts only |
| C · J. A. Ober, USGS, [Materials Flow of Sulfur](https://pubs.usgs.gov/of/2002/of02-298/of02-298.pdf) (2002) | PDF p. 33, US acid demand | US federal work, public domain in the US |
| D · US CSB, [Fire and Explosions at Philadelphia Energy Solutions Refinery Hydrofluoric Acid Alkylation Unit](https://www.csb.gov/assets/1/20/pes_final_report_published_october_2022_r1.pdf?16845=) (2022) | PDF pp. 12–13, 71–73, reaction, release hazards and alternatives | US federal investigation, facts only |

Internal sources are the linked process summaries, FCC design and component
and feed tables of the linked discovery briefs (2026 repository snapshot,
CC BY 4.0 data and designs). Density and spent composition are secondary
scenario inputs from those briefs.

Set aside the licensed Kirk-Othmer *Alkylation* (chapter DOI, edition and
sections OPEN) and Ullmann [Oil Refining](https://doi.org/10.1002/14356007.a18_051.pub2)
(pub2, §§3.7.1–3.7.2 per issue). No encyclopedia values used.
Direct verification of the blending brief's US 10,059,639 B2 was refused,
the LSU alkylation manual link returned no document and access to
[the kinetic comparison](https://doi.org/10.3390/pr13051604) was denied.
These checks remain OPEN. No data were extracted from those sites.
