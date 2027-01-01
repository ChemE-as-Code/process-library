# Pharmaceutical active ingredients and dosage forms

**P3 · Unreviewed · 2027-01-01** · [Issue #838](https://github.com/ChemE-as-Code/process-library/issues/838) · [Inventory #174](https://github.com/ChemE-as-Code/process-library/issues/174)

The issue lists 84 titles from [Ullmann](https://doi.org/10.1002/14356007)
and [Kirk-Othmer](https://doi.org/10.1002/0471238961). Chapter scope and edition remain **OPEN**.
Only title metadata was used. Related titles retain separate IDs in issue order.

## How to read the matches

Active ingredient manufacture ends here at the isolated substance or salt.
Formulation takes an active into a finished form such as a tablet or capsule.
A therapeutic class alone specifies neither. Each match covers **one product only**.
Examples are the author's choices from the library for later sourcing.
They imply no chapter contents, class-wide coverage or evidence of industrial or laboratory scale.

A linked issue points to existing product work by process ID or brief.
A route under an existing issue keeps a production lead with that product's brief.
An operation lead isolates a formulation step. Unmatched classes stay deferred.
The deferred/historical label makes no claim about a title's age.

## Reconciliation

| Disposition | Ullmann | Kirk-Othmer | Total |
| --- | ---: | ---: | ---: |
| linked issue | 12 | 4 | 16 |
| route under an existing issue | 2 | 0 | 2 |
| operation lead | 1 | 1 | 2 |
| deferred/historical | 51 | 12 | 63 |
| out of scope | 0 | 1 | 1 |
| **Total** | **66** | **18** | **84** |

## Ullmann

| ID | Encyclopedia | Title | Disposition | Reason |
| --- | --- | --- | --- | --- |
| U01 | Ullmann | All Other Therapeutic Products – Antidotes, Detoxifying Agents (V03), and Contrast Media (V08). | deferred/historical | The two codes span distinct product groups without selecting a substance. |
| U02 | Ullmann | Anabolic Agents for Systemic Use (A14). | deferred/historical | Systemic use leaves the anabolic compound unspecified. |
| U03 | Ullmann | Analgesics and Antipyretics | linked issue | One active, `paracetamol-1`. See U04–05 for the numbered records. |
| U04 | Ullmann | Analgesics and Antipyretics, 1. Introduction | deferred/historical | Introductory context for U03 and U05 gives no separate manufacturing target. |
| U05 | Ullmann | Analgesics and Antipyretics, 2. Nonsteroidal Anti-inflammatory Drugs | linked issue | One active, `ibuprofen-1`. Compare U03–04 and U10. |
| U06 | Ullmann | Analgesics, Centrally Acting | linked issue | One product, the [celecoxib–tramadol hydrochloride co-crystal](1319-crystal-engineering.md). The process purchases tramadol hydrochloride and excludes its synthesis. |
| U07 | Ullmann | Anesthetics (N01). | deferred/historical | N01 leaves both anesthetic identity and physical form open. |
| U08 | Ullmann | Anthelmintics | deferred/historical | No individual anthelmintic compound is selected. |
| U09 | Ullmann | Anti-Dementia Drugs (N06D) | deferred/historical | N06D identifies a group without a named active. |
| U10 | Ullmann | Anti-inflammatory–Antirheumatic Drugs | linked issue | One active, `acetylsalicylic-acid-1`. Compare U05. |
| U11 | Ullmann | Anti-Obesity Drugs | deferred/historical | Same subject as K02, with no compound to distinguish the records by route. |
| U12 | Ullmann | Anti-Parkinson Drugs (N04) | deferred/historical | N04 does not select a substance or combination. |
| U13 | Ullmann | Antiallergic Agents | deferred/historical | No antiallergic molecule or preparation is identified. |
| U14 | Ullmann | Antiarrhythmic Drugs | deferred/historical | The broader cardiovascular match in U43 does not establish a member here. |
| U15 | Ullmann | Antiasthmatic Agents | deferred/historical | No active or delivery form to compare with U62. |
| U16 | Ullmann | Antibiotics | linked issue | One active, benzylpenicillin potassium (`penicillin-g-1`). See U17–19 and K01. |
| U17 | Ullmann | Antibiotics, 1. General | deferred/historical | General context for U16 and U18 supplies no additional product. |
| U18 | Ullmann | Antibiotics, 2. Production | route under an existing issue | One product, [benzylpenicillin](1541-benzylpenicillin.md). Keep production review with #1541. See U16–17 and U19. |
| U19 | Ullmann | Antibiotics, Production | route under an existing issue | One product, [tetracycline hydrochloride](1162-tetracyclines.md). Keep this second production lead with #1162. Compare U18. |
| U20 | Ullmann | Antidepressants | deferred/historical | No compound distinguishes this heading from U21. |
| U21 | Ullmann | Antidepressants (N06A). | deferred/historical | N06A narrows the indexing of U20 without naming an active. |
| U22 | Ullmann | Antidiabetic Drugs | deferred/historical | No specific ingredient across the broader group containing U55. |
| U23 | Ullmann | Antidiarrheals, Intestinal Antiinflammatory and Antiinfective Agents (A07). | deferred/historical | A07 groups several functions without a common product specification. |
| U24 | Ullmann | Antiemetics | deferred/historical | No substance or formulation to separate from U25. |
| U25 | Ullmann | Antiemetics and Antinauseants (A04). | deferred/historical | A04 expands U24’s wording without selecting a product. |
| U26 | Ullmann | Antihypotensives | deferred/historical | No named member supports a link to the broader U43 inventory. |
| U27 | Ullmann | Antiinfectives for Systemic Use, 1. Antibacterials | linked issue | One antibacterial, [tetracycline hydrochloride](1162-tetracyclines.md). See U19, U28–29 and K01. |
| U28 | Ullmann | Antiinfectives for Systemic Use, 2. Antimycotics (Antifungals) and Antimycobacterials | deferred/historical | Neither branch selects an active. Compare U27, U29 and U30. |
| U29 | Ullmann | Antiinfectives for Systemic Use, 3. Antivirals | deferred/historical | Systemic use adds no molecular identity to K03. See U27–28. |
| U30 | Ullmann | Antimycotics | deferred/historical | The narrower subject within U28 still leaves the antifungal unspecified. |
| U31 | Ullmann | Antineoplastic Agents, 1. Nonhormonal | deferred/historical | Excluding hormonal agents leaves multiple possible actives. See U32–33 and U41. |
| U32 | Ullmann | Antineoplastic Agents, Hormonally Acting | deferred/historical | The hormonal branch of U33 names no compound. Compare U31. |
| U33 | Ullmann | Antineoplastic and Immunomodulating Agents (L) | linked issue | One product, [interferon alfa](1613-recombinant-protein-microbial.md) (ATC L03). Generic IgG1 in `monoclonal-antibody-1` identifies no specific L product. See U31–32 and U41. |
| U34 | Ullmann | Antiparasitics (PC) | deferred/historical | The group gives no individual substance for comparison with U08. |
| U35 | Ullmann | Antipsychotics | deferred/historical | No named molecule distinguishes the general heading from U36. |
| U36 | Ullmann | Antipsychotics (Neuroleptics, N05A) | deferred/historical | The synonym and code add no product identity to U35. |
| U37 | Ullmann | Antiulcer Drugs | deferred/historical | No particular antiulcer ingredient or salt is selected. |
| U38 | Ullmann | Anxiolytics | deferred/historical | No compound to match independently of U39. |
| U39 | Ullmann | Anxiolytics (N05B) | deferred/historical | N05B indexes U38’s subject without resolving a substance. |
| U40 | Ullmann | Bile and Liver Therapy (A05) | deferred/historical | The combined A05 heading specifies no ingredient. |
| U41 | Ullmann | Cancer Chemotherapy | deferred/historical | No agent selected among the overlapping subjects U31–33 and U45. |
| U42 | Ullmann | Cardiac Glycosides and Synthetic Cardiotonic Drugs | deferred/historical | Neither the glycoside nor synthetic branch identifies a molecule. |
| U43 | Ullmann | Cardiovascular Drugs | linked issue | One active, [crystalline nifedipine](882-calcium-antagonist.md). See U44 and K05. |
| U44 | Ullmann | Cardiovascular System (C) | linked issue | One C-group product, [nifedipine](882-calcium-antagonist.md), shared with U43 and K05. |
| U45 | Ullmann | Chemotherapeutics | deferred/historical | The heading does not establish the narrower scope of U41 or a product. |
| U46 | Ullmann | Contraception | deferred/historical | No choice of active, device or finished preparation. |
| U47 | Ullmann | Dermatologicals (D), 3. Antipsoriatics (D05), Antibiotics and Chemotherapeutics (D06), and Corticosteroids (D07) for Dermatological Use | deferred/historical | The three groups identify no skin preparation. U16 alone cannot establish one. |
| U48 | Ullmann | Diuretics | deferred/historical | No individual diuretic for a product-level link to U43. |
| U49 | Ullmann | Drugs for Constipation (A06) | linked issue | One product, [lactulose concentrate](1602-lactulose.md) (ATC A06), shared with U53. |
| U50 | Ullmann | Drugs for Functional Gastrointestinal Disorders (A03) | deferred/historical | No named ingredient to test for overlap with U66. |
| U51 | Ullmann | Drugs for the Musculo-Skeletal System (M). | linked issue | One product, `ibuprofen-1`, shared with U05. See also U10 and U65. |
| U52 | Ullmann | Hypnotics and Sedatives (N05C) | deferred/historical | Neither branch names a compound. Compare U63. |
| U53 | Ullmann | Laxatives | linked issue | One product, [lactulose concentrate](1602-lactulose.md) (ATC A06), shared with U49. |
| U54 | Ullmann | Ophthalmological Preparations | deferred/historical | No finished eye product or physical form is specified. See U64. |
| U55 | Ullmann | Oral Antidiabetic Drugs | deferred/historical | Oral administration narrows U22 without identifying an ingredient. |
| U56 | Ullmann | Parasympathomimetics, Anti-Addiction Drugs, Anti-Vertigo Drugs, and Other Nervous System Drugs (N07) | deferred/historical | The N07 grouping leaves several unrelated product choices. |
| U57 | Ullmann | Pharmaceutical Dosage Forms | operation lead | Use [metoprolol succinate tablet compression](1328-drug-delivery-systems.md) as one formulation example. See K06 and K18. |
| U58 | Ullmann | Pharmaceuticals, General Survey | deferred/historical | Survey heading only, with no manufacturing target. See U59 and K11. |
| U59 | Ullmann | Pharmaceuticals, General Survey and Development | deferred/historical | Development broadens U58 without selecting a product or operation. See K11. |
| U60 | Ullmann | Prostaglandins | deferred/historical | The family name leaves the specific molecular structure open. |
| U61 | Ullmann | Protein Kinase Inhibitors | deferred/historical | No inhibitor selected within the broader K07 subject. |
| U62 | Ullmann | Respiratory Disorders, 5. Oral Drugs for Obstructive Airway Diseases (R03) | deferred/historical | Oral delivery alone selects neither a compound nor a dosage form. Compare U15. |
| U63 | Ullmann | Sedatives | deferred/historical | No individual sedative within the overlap with U52. |
| U64 | Ullmann | Sensory Organs – Ophthalmologicals (S01) | deferred/historical | S01 adds an index code to the subject of U54 without a named preparation. |
| U65 | Ullmann | Skeletal Muscle Relaxants | deferred/historical | No specific relaxant follows from the wider U51 match. |
| U66 | Ullmann | Spasmolytics | deferred/historical | No named substance establishes a shared product with U50. |

## Kirk-Othmer

| ID | Encyclopedia | Title | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K01 | Kirk-Othmer | Antibacterial Agents, Overview | linked issue | One product, `penicillin-g-1`. See U16 and U27 for related groupings. |
| K02 | Kirk-Othmer | Antiobesity Drugs | deferred/historical | Spelling differs from U11 but supplies no product distinction. |
| K03 | Kirk-Othmer | Antiviral Agents | deferred/historical | No antiviral compound or production route is specified. See U29. |
| K04 | Kirk-Othmer | Blood Coagulation and Anticoagulant Drugs | deferred/historical | No coagulation product is named. Chirality in K17 cannot establish this match. |
| K05 | Kirk-Othmer | Cardiovascular Agents | linked issue | One product, [nifedipine](882-calcium-antagonist.md), already indexed at U43–44. See also the [metoprolol succinate API brief](767-metoprolol.md) for the active in K06. |
| K06 | Kirk-Othmer | Drug Delivery Systems | linked issue | One finished product, [metoprolol succinate extended-release tablets](1328-drug-delivery-systems.md). Compare U57 and K18. |
| K07 | Kirk-Othmer | Enzyme Inhibitors | deferred/historical | No molecule selected across the target groups in U61 and K15. |
| K08 | Kirk-Othmer | Macrolide Antibiotics | deferred/historical | The U16 penicillin example does not identify a macrolide. |
| K09 | Kirk-Othmer | Oxazolidinones, Antibacterial | deferred/historical | No oxazolidinone is selected by the broader K01 match. |
| K10 | Kirk-Othmer | Packaging, Cosmetics and Pharmaceuticals | out of scope | Packaging falls outside both active manufacture and dosage-form preparation. |
| K11 | Kirk-Othmer | Pharmaceuticals | deferred/historical | Umbrella heading without a product boundary. Compare U58–59 and K12. |
| K12 | Kirk-Othmer | Pharmaceuticals, Large-Scale Synthesis | deferred/historical | The scale adjective identifies no compound or demonstrated route. See K11 and K17. |
| K13 | Kirk-Othmer | Polyether Antibiotics | deferred/historical | No named polyether follows from the production leads U18–19. |
| K14 | Kirk-Othmer | Quinolone Antibacterials | deferred/historical | The antibacterial match at U27 supplies no quinolone. |
| K15 | Kirk-Othmer | Enzyme Inhibitors, Aspartic Proteases | deferred/historical | The enzyme target narrows K07 without identifying the inhibitor. |
| K16 | Kirk-Othmer | Veterinary Drugs | deferred/historical | The veterinary designation selects neither a substance nor a formulation. |
| K17 | Kirk-Othmer | Chiral Pharmaceuticals | linked issue | One active salt, [(S)-clopidogrel hydrogen sulfate](1393-chiral-pharmaceuticals.md). See K12. |
| K18 | Kirk-Othmer | Controlled-Release Technology: Pharmaceutical | operation lead | [Pellet coating and capsule filling](1395-controlled-release-pharmaceutical.md) provide one formulation example with a placeholder active. Compare U57 and K06. |
