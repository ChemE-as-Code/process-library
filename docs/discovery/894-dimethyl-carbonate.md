# Industrial dimethyl carbonate from ethylene carbonate

**Unreviewed discovery brief · P3** · [Candidate #894](https://github.com/ChemE-as-Code/process-library/issues/894) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174)

No process ID assigned. Calculation maturity and review are both **not assessed**.

Target bulk liquid dimethyl carbonate (DMC) for solvent use, with a minimum
content of **99.9%** (G, industrial grade, second industrial column). DMC has
a merchant solvent market (U), a connection to the library's oxalate chemistry
and a potential downstream use in diphenyl carbonate. The assay is a screening
criterion. Release requires the remaining supplier tests and confirmation of
the assay basis. Battery qualification is outside scope.

## Route screen

| Feed and chemistry | Evidence of operation | Limitation |
| --- | --- | --- |
| Methanol, CO and oxygen over copper salts | N reports historical Ravenna production up to 12,000 t/year | Historical output gives no current operating rate or grade guarantee. |
| Methyl nitrite carbonylation with CO over palladium | N identifies the UBE chemistry. U reports commercial Japanese manufacture and nitrite technology. | No verified throughput found for an operating line in these sources. |
| Ethylene carbonate (EC) and methanol by reactive distillation | P reports 3.1 t/h of bottoms at ≥99.99 wt% DMC and operating observations through 6,000 h. | Patent example only. Independent commercial deployment of this configuration remains unverified. |

Select **EC methanolysis** because P connects feed, recycle and product assay
in one run. It also exposes a joint glycol outlet absent from the existing
DMC estimate. The evidence supports screening the separation but leaves
fresh feed demand open.

## Library overlap

Checked against `coverage.yaml` variants, the named folders under `processes/`
and the entries in `lci/open/chemicals-organics-b3.yaml` (L). No dedicated
DMC production folder or covered DMC producer was found.

| Record | Relationship to this boundary |
| --- | --- |
| `ethylene-glycol-syngas-1/DESIGN.md`, issue links and DMC disposition | The methyl nitrite loop targets dimethyl oxalate. Recovery or hydrolysis of incidental DMC remains open. |
| `ethylene-glycol-1` | Hydrates ethylene oxide on site. The coverage variant `omega` concerns glycol via EC. Here methanol opens the ring and DMC leaves alongside monoethylene glycol (MEG). |
| `propylene-glycol-1` | Hydrates propylene oxide. Switching to propylene carbonate would change the glycol outlet to propylene glycol. |
| `polycarbonate-1` | Uses interfacial phosgenation. The melt variant still needs a separate diphenyl carbonate producer downstream of DMC. |
| L, `ethylene-carbonate-ethylene-oxide-co2` and `propylene-carbonate-propylene-oxide-co2` | Tier 0 estimates for upstream cyclic carbonates. Only EC would enter this case. |
| L, `dimethyl-carbonate-oxidative-carbonylation` | Tier 0 comparator for a different route, retained unchanged. |

## Proposed battery limits

Receive EC, fresh methanol, catalyst make-up and utilities at the plant gate.
Exclude oxide manufacture, carbonation, transport, packaging and downstream
conversion. The following outline uses P for the reaction and DMC recovery.
Glycol finishing and waste routing are ASSUMED design choices.

- Combine EC and methanol with returned overhead and KOH in glycol. React
  while distilling. Send volatile DMC and methanol to pressure distillation
  and retain glycol and catalyst in the heavy stream.
- Use the shift of the methanol–DMC azeotrope toward methanol at elevated
  pressure (V). With the feed on the DMC-rich side of that limit, withdraw
  DMC at the base (P reports about 1.46 MPa bottom pressure). Return the
  methanol-rich overhead with its remaining DMC to reaction. Cool, test
  and transfer the DMC bottoms to bulk storage.
- Strip residual methanol from the heavy stream for recycle. Vacuum-finish
  MEG for a separate tank, bleed catalyst and heavies to treatment and
  account for vents and condensate. Verify MEG quality before treating it as
  saleable. Which shared burdens should follow DMC and MEG by mass or by
  value? Meter dedicated finishing duties separately before allocation.

## Balance per tonne of contained DMC

Calculated from the EC reaction in P. ASSUMED rounded atomic masses in
kg/kmol are C 12.011, H 1.008 and O 15.999. The ideal minimum assumes
complete selectivity and recovery, with no impurities or catalyst losses.

`C3H4O3 + 2 CH4O → C3H6O3 + C2H6O2`

Multiply each stoichiometric mass by the extent `1000 / 90.078` kmol.

| Stream | Calculation | kg |
| --- | --- | ---: |
| EC in | 88.062 × 1000 / 90.078 | 977.619 |
| Methanol in | 2 × 32.042 × 1000 / 90.078 | 711.428 |
| DMC out | 90.078 × 1000 / 90.078 | 1000.000 |
| MEG out | 62.068 × 1000 / 90.078 | 689.047 |

Calculated input minus output is **0.000 kg** at displayed precision.
Element checks below use the same extent on both sides.

| Element | Atoms in = atoms out | kg in = kg out | Residual kg |
| --- | --- | ---: | ---: |
| C | 3 + 2 = 3 + 2 | 666.700 | 0 |
| H | 4 + 8 = 6 + 6 | 134.284 | 0 |
| O | 3 + 2 = 3 + 2 | 888.064 | 0 |

**Reported circulation (P, Example 1 only).** The reactor feed ratio is
8.4 mol methanol/mol EC including recycle. On the rounded reported rates,
the separator closes at `8.18 − 5.08 − 3.10 = 0 t/h`. DMC recovery per pass
is approximately `(3.536 − 0.436) / 3.536 = 87.7%`. Per tonne of nominal
bottoms, `0.436 / 3.10 = 0.141 t` of DMC returns with
`4.644 / 3.10 = 1.498 t` of methanol. Dividing fresh feeds by that recovery
would count recycled DMC as lost. P gives neither reaction selectivity nor
net fresh consumption for this example. Actual plant closure remains unknown.

**Tier 0 comparison.** Multiplying L's DMC input amounts by 1000 gives
711.43 kg methanol and 345.5 kg CO per tonne. L assumes 90% CO selectivity,
so its rounded ideal CO demand becomes `310.95 / 0.90 = 345.5 kg` including
oxidation to CO₂. L excludes oxygen supply from its inventory. The EC case
has the same ideal methanol demand within rounding and imports 977.619 kg
EC instead of direct CO and oxygen. Its additional mass leaves largely as
MEG. Comparing environmental burdens requires upstream EC and a joint-product
decision.

## Evidence needed next

- **Tier 1** needs a consistent operating period with net feeds, conversion,
  selectivity, purge analyses, catalyst losses, utilities, emissions, saleable
  yields and an allocation basis. Confirm both product specifications.
- **Tier 2** needs reaction equilibrium and rate data, side reactions, heat
  effects and measured vapour–liquid equilibrium across operating pressures
  for methanol/DMC and under vacuum for EC/MEG. Fit and check mixture
  parameters against independent data, then close recycles and energy
  balances with column pressure profiles, efficiencies and measured duties.

## Source register

External sources support individual facts and qualitative interpretation only.
No third-party text, graphics, datasets or property-model coefficients are
reused. The encyclopedia reference in #894 served only as a lead.

- **G** — [Unilong DMC technical sheet](https://www.unilongmaterial.com/uploads/TDS-of-Dimethyl-carbonate-CAS-616-38-6.pdf),
  specification, content row. Supplier grade target only.
- **N** — [Ca’ Foscari thesis](https://iris.unive.it/retrieve/8c26e885-479e-4030-8ed0-02325aa6a1a2/noe_955619_tesi.pdf#page=30),
  discussion of Scheme 1.4, reactions b and c. Secondary historical evidence.
- **U** — [UBE DMC product page](https://www.ube.com/ube/en/contents/chemical/fine/dimethyl_carbonate.html),
  product introduction and Life Science Chemicals paragraph. Manufacturer claims only.
- **P** — [US8049028B2](https://patents.google.com/patent/US8049028B2/en),
  Example 1, columns A and B through the extended run. Reported operating
  facts only, without inference of independent verification or patent rights.
- **V** — [University of Twente design report](https://www.utwente.nl/en/tnw/spt/files-for-people-pages/ppd207-dmc-final-report-pdf.pdf#page=32),
  discussion around Figure 9. Qualitative pressure trend only, no simulator values.
- **L** — Repository file and entry IDs in the overlap table, DMC inputs,
  emissions and data-quality notes. Library screening assumptions only.
