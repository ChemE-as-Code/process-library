# Boron halides — boron trifluoride gas

[Issue #1290](https://github.com/ChemE-as-Code/process-library/issues/1290) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3 · Unreviewed discovery brief

**Select compressed BF₃ in returnable cylinders, minimum 99.5% BF₃ by mass**, from
boric acid and anhydrous HF with oleum for water removal. The grade has a commercial
precedent and the route has a named industrial project. **Operating deployment of
this exact combination remains OPEN.**

## Evidence and selection

- Wiley's [Boron Halides](https://doi.org/10.1002/0471238961.0215181501120113.a01),
  *Kirk-Othmer Encyclopedia of Chemical Technology*, first published 4 December 2000,
  identifies catalytic uses and industrial BBr₃ manufacture in the indexed abstract.
  **OPEN** — verify authorship, edition, subsequent revisions and the manufacturing,
  purification and grade sections against the full chapter. No chapter design values used.
- The [Ullmann cross-reference](https://doi.org/10.1002/14356007.a04_309),
  *Boron Compounds*, §§1.3–1.5, as indexed in #1290, points to BF₃, BCl₃ and BBr₃
  as commercial candidates and BI₃ as a small-scale specialty. The chloride and
  bromide would require separate halogen supply and purification studies. Aqueous
  fluoroboric acid (§2) and BF₃ complexes have different delivery boundaries.
- [Honeywell's BF₃ technical brochure](https://boreal-laser.com/wp-content/uploads/2016/01/Honeywell-BF3-technical-information-brochure-lr4-002.pdf)
  documents the Hi-Purity assay (grade comparison, Assay row), cylinder supply
  (shipping and cylinder sections) and catalyst applications including olefin
  polymerisation. This establishes a merchant product without assuming an electronics grade.
- [GB1216065A, abstract](https://patents.google.com/patent/GB1216065A/en)
  supports the anhydrous HF and oleum chemistry. [Navin Fluorine International's
  revised Dahej EIA](https://environmentclearance.nic.in/writereaddata/Online/EDS/14_Sep_2018_20005371390Q3H9LNRevisedEIAReport.pdf#page=258)
  (annex p. A-63, Misc. Fluoride, item a, steps 1–6) independently describes
  the route through product storage. This combination of evidence favours BF₃.
  The filing does not demonstrate commissioning or final assay, and Honeywell's
  product literature does not identify its synthesis route.

## Gate to gate

1. **Purchase** orthoboric acid ([#772](https://github.com/ChemE-as-Code/process-library/issues/772)),
   anhydrous HF (potential supply from `hydrogen-fluoride-1`), sulfuric acid
   and oleum. Feed manufacture, mining and elemental boron production are outside.
   No elemental boron is required.
2. **Convert and separate** following the EIA. Combine the boric acid/sulfuric
   acid and HF/oleum premixes in reactive distillation. Cool and collect the acid
   bottoms. Compress the overhead gas, distil and collect purified BF₃.
3. **Release and fill** after assay and impurity checks. Include cylinder filling
   through the factory gate. Exclude cylinder manufacture, distribution and use.
   **ASSUMED** — connect the EIA storage outlet to the merchant filling operation.
4. **Manage residuals.** Newly formed sulfuric acid leaves with carrier acid in
   the spent bottoms. **ASSUMED** — send these for external treatment as waste
   without coproduct credit pending contaminant analysis and a confirmed outlet.
   Include distillation rejects and off-spec material in waste accounting unless
   recovery is demonstrated. **ASSUMED** — collect process and filling vents in
   a water scrubber (Honeywell brochure, disposal discussion). Count purchased
   water, residual stack emissions and acidic boron/fluoride liquor to treatment.
   Treatment reagents, final discharge and sludge disposition remain **OPEN**.

## Theoretical balance

Basis of 1,000 kg **contained BF₃** at the gate. Assume complete conversion,
water capture and recovery for stoichiometry only. The minimum grade is a
release limit. Actual composition and yield remain OPEN.

- B(OH)₃ + 3 HF → BF₃ + 3 H₂O
- 3 SO₃ + 3 H₂O → 3 H₂SO₄
- Net B(OH)₃ + 3 HF + 3 SO₃ → BF₃ + 3 H₂SO₄

Using [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm)
(H, B, O, F and S rows), BF₃ has molar mass 10.81 + 3 × 18.998 =
67.804 kg/kmol. Each mass below equals 1,000 kg × stoichiometric coefficient
× species molar mass / 67.804, rounded to 0.1 kg.

| Component | kg/kmol | kmol per kmol BF₃ | kg on basis |
|---|---:|---:|---:|
| Boric acid in | 61.831 | 1 | 911.9 |
| HF in | 20.006 | 3 | 885.2 |
| Free SO₃ in oleum | 80.057 | 3 | 3,542.1 |
| Water formed and consumed internally | 18.015 | 3 | 797.1 |
| Sulfuric acid formed | 98.072 | 3 | 4,339.2 |

Net inputs and outputs each total 5,339.2 kg. For free SO₃ mass fraction
*w*, theoretical oleum demand is 3,542.1/*w* kg. Its remaining carrier acid
and separately charged sulfuric acid pass through in the ideal balance.
The acid formed therefore understates gross bottoms flow.

**OPEN before modelling** — obtain operating evidence, feed assays, oleum strength,
acid circulation and purge, validated temperatures and absolute pressures,
conversion, gas recovery, impurity splits, cylinder losses, utility duties,
abatement efficiency and measured waste flows. No industrial yield, emissions
factor or life-cycle inventory follows from this balance.
