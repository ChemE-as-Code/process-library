# Racemic malic acid from maleic anhydride

[Issue #1607](https://github.com/ChemE-as-Code/process-library/issues/1607) · P3 · Defined discovery brief, unreviewed.
`malic-acid-1` is provisional. Capacity, grade and boundary await agreement.

## Proposed battery limits

Use one tonne of anhydrous DL-malic acid equivalent in dry crystalline powder at the dryer outlet.
Report actual saleable mass separately using measured assay. No annual rate, operating
schedule or site selected. Use the EU as the reference market (ASSUMED).
For food acidulant screening, require at least 99.0% assay, at most 0.05% maleic
acid and at most 1.0% fumaric acid [1]. Verify all E 296 identity and contaminant
tests before claiming compliance. Moisture and particle size targets remain open.
Exclude packaging, pharmaceutical polishing and downstream use.

The coverage register has no malic acid entry. [#478](https://github.com/ChemE-as-Code/process-library/issues/478)
is represented by `processes/maleic-anhydride-1/DESIGN.md`, D-002 and D-008.
Take its S18 molten product at 343 K as the proposed interface. The upstream
99.5 wt% minimum is ASSUMED there. Its model predicts 99.99 wt% with 85 ppm
acrylic acid. Require a supplier analysis and trace acrylic acid and solvent
carryover through the loops. Upstream oxidation and refining stay outside.
Bring in liquid demineralised water for reaction, dilution and washing.
Water quality limits, feed rates and solution strength remain open.

`fumaric-acid-1` offers hydrolysis, cooling crystallisation, cake washing and
drying precedents. Its thiourea isomerisation and once-through liquor disposal
serve technical fumaric acid. Here fumaric acid stays internal with no sales credit.
Buying aqueous maleic acid would remove hydrolysis and change the water balance.
Resolution of DL material or stereoselective fumarate conversion (#1175) serves
a different optical specification. #923 and #734 are crystallisation analogues.
Overlap review used local files and the supplied issue links (#306, #174, #1037).
Live issue contents were not independently checked.

## Chemistry and benchmark limits

- Hydrolysis follows C4H2O3 + H2O → C4H4O4 (maleic).
- Maleic and fumaric acids interconvert (cis/trans C4H4O4).
  Net hydration of either follows C4H4O4 + H2O ⇌ C4H6O5 (DL-malic).

Adding the two water additions gives one mole of product per mole of
anhydride. With rounded formula masses, 98.06 + 2 × 18.015 = 134.09 g/mol
(product check [1]). Thus the ideal tonne requires 731.3 kg pure anhydride
and 268.7 kg net water, or 1.367 kg product per kg pure anhydride.
These exclude excess water, impurities and losses.

Screen uncatalysed pressurised aqueous tubular hydration first. Patent [2]
describes a reaction window of 135–195 °C and 11–15 bar. In Modes 1A/B,
the maleic solution test basis was 45% mass/volume at 185 °C and
12 bar (pressure reference unresolved). Turbulent operation without catalyst
took 90 minutes to equilibrium versus 200 without turbulence. Aluminium
borate shortened the turbulent case to 60 minutes but raises removal and
residue questions. Catalyst life is unknown. These times do not size a
continuous reactor. Compare stirred batch operation if solids limit circulation.

Across feed types, Table 3 of [2] reports the distribution of charged acid
equivalents after reaction. Malic acid accounts for 57–58%, fumaric acid
for 37–38% and residual maleic acid for 1.2–1.5%. The remaining 2–3% is
unaccounted for and needs resolution before closing the carbon balance.
For an all-maleic charge, the residual implies 98.5–98.8% single-pass
maleic disappearance. Most of that disappearance splits between hydration
to malic acid and isomerisation to fumaric acid. Only the malic fraction
counts toward product yield.

Before solubility losses, the estimated fumaric load is **0.55–0.58 kg
fumaric acid per kg malic acid formed per pass** (own calculation using
the molar mass ratio, (37/58 to 38/57) × 116.07/134.09). These bounds
combine pooled ranges across feeds. They cannot establish matched-run
selectivity or conversion of a mixed recycle. Overall isolated yield per
fresh anhydride remains unknown.

## Recovery and recycle decisions

1. Hydrolyse and dilute the melt, mix in returned fumaric solids and heat
   under pressure. Cool after pressure letdown and filter sparingly soluble
   fumaric acid [2]. Track dissolved fumaric acid forward and entrained
   liquor back with the cake.
2. Concentrate filtrate under vacuum, crystallise and centrifuge. In [3]
   Example 4, the estimated fraction of recovered malic acid in wet cake is
   (290 × 0.969) / (290 × 0.969 + 233 × 0.778) ≈ 61%.
   The outlet masses sum to 523 parts against 518 charged. Use this only
   as a rough split check. The cake still contains 0.31% maleic acid.
3. Wash, redissolve, clarify, recrystallise, separate, wash and dry.
   Example 2 [3] reports 0.10–0.30% final fumaric acid. Verify maleic acid
   and assay independently. No final recovery range was established.
4. Return clean recrystallisation liquor and washes to concentration.
   Test returning crude mother liquor to hydration with a controlled bleed
   to wastewater treatment. Measure acid losses in purge, discarded washes,
   fines and filter residues. Set purge by impurity accumulation and product
   limits. The fumaric load estimate gives a starting point for recovery.
   The design recycle ratio and wash displacement remain open.

## Next deliverable

After review, draw a BFD with separate recycle and purge streams. Before a
balanced PFD, obtain mixed-acid aqueous solubilities versus temperature,
solid phase identities, hydration kinetics and water activity or boiling data.
Screen electrolyte NRTL with acid dissociation and solid–liquid equilibria.
Parameters and validation data are missing. No liquid–liquid split proposed.

Quantify steam for heating, evaporation and drying, cooling water for
crystallisation and condensation, and power for circulation, vacuum and solids
handling. Specific duties, fuel basis and condensate reuse remain open.
Route vents, dryer dust and acidic waste to defined treatment interfaces.
Review hydrolysis heat release, hot acid containment, plugging, pressure
relief and corrosion before equipment selection. Titanium in [2] is a
test precedent only. No materials approval, inventory or 3D work implied.

## Evidence and reuse

Public sections read for this brief. Use factual observations and original
calculations only. Patent examples provide experimental comparisons without
a plant guarantee or permission to practise claims.

1. [Commission Regulation (EU) 231/2012](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02012R0231-20261108),
   consolidated 8 November 2026, Annex, E 296, p. 82, assay and purity.
2. [US 11613512 B2, Production of malic acid](https://patents.google.com/patent/US11613512B2/en),
   Examples, Modes 1A–2A, experimental procedures and Tables 2–3.
3. [US 3391187 A, Purification of malic acid](https://patents.google.com/patent/US3391187A/en),
   Examples 2 and 4, online patent text.

[Ullmann’s, Hydroxycarboxylic Acids, Aliphatic](https://doi.org/10.1002/14356007.a13_507),
original edition pp. 481–492, §5.4 pp. 489–490, is a discovery pointer
from #1607. Not independently read here. No licensed data used.
