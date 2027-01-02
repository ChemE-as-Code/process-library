---
stage: design-brief/v1
issue: 1051
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Ion exchange resins for industrial softening

[Issue #1051](https://github.com/ChemE-as-Code/process-library/issues/1051) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Priority P2

**Proposed brief, unreviewed.** No process ID is reserved and no maturity is claimed.

## Route evidence and selection

| Route | Demonstrated scale and limits |
| --- | --- |
| Strong-acid cation gel, sulfonation without swelling solvent | Commercial Lewatit S 1567 [F, B]. DQS lists ion exchange resin manufacture and application technology at IAB Bitterfeld in Greppin [C]. Site throughput and recipe OPEN. The specific calculation below has laboratory support only [P]. |
| Sulfonation with a swelling solvent | Industrial scale OPEN. Would add solvent recovery, residual solvent testing and vent losses. |
| Weak-acid acrylic cation beads | Commercial acrylonitrile-based grades including CNP P [B]. Scale of the separate acrylic ester suspension and hydrolysis route [D] OPEN. |
| Strong-base anion beads | Chloromethylation followed by trimethylamine gives quaternary sites [D]. Plant scale OPEN. Scale of the alternative phthalimide route raised in the issue also OPEN. |

**Select the solvent-free sulfonation route.** It has a commercial precedent and a measured
sodium-form yield. The acrylic route changes the backbone and acid strength, while the
anion route removes different ions and needs separate functionalisation equipment.

Use **AmberLite HPR1100 Na** as the saleable specification [A, pp. 1–2].
These moist spherical styrene–divinylbenzene gel beads carry sodium sulfonate sites.
Target total capacity ≥2.0 eq/L, water retention 42–48%, diameter 585 ± 50 µm,
uniformity coefficient ≤1.10 and ≥95% intact, uncracked beads. Neither producer's
recipe is inferred from the patent.

**Functional unit** is one litre of screened, drained Na beads at packing.
ASSUMED shipping weight represents the same bed volume as the capacity test and
retention represents wet-basis moisture. Thus 850 g/L [A] gives 0.850 kg sold,
or 0.442–0.493 kg dry per litre (*calculated* as 0.850 times the solids fraction).
Divide litre-based inputs by 0.850 for a moist kilogram or by the corresponding
dry mass for a dry kilogram.

## Proposed gate boundary

Follow [P, example 1, col. 4 lines 46–67 through col. 5 lines 1–3,
and example 3, col. 5 lines 51–67 through col. 6 lines 1–22].
Packing and final size control are ASSUMED to deliver the saleable form.

- Suspend the purchased monomer blend in water with cellulose stabiliser and
  phosphate, initiate polymerisation under nitrogen, finish under pressure,
  wash, sieve and dry. The 470 µm mean is for precursor beads only [P, col. 5].
- Wet the beads with sulfuric acid, without separate solvent swelling. Raise
  acid strength, sulfonate and cool. Displace liquor with successively weaker
  acid to hydrate gradually, then rinse the H form.
- Exchange H for Na with dilute caustic, rinse, remove fines, classify, drain
  and pack wet. Export segregated acid, alkaline and sulfate-bearing rinses,
  mother liquor, rejects and vents for recovery or treatment.

Exclude feed and packaging manufacture, external acid reconcentration, downstream
waste treatment, distribution, use, regeneration and disposal. This boundary
combines documented operations with proposed plant interfaces. The certificate
does not establish these battery limits.

## Screening balance

All results below are *calculated* in g per litre from [P] at the locations above.
Example 3 converts 185 mL of the 230 mL H bed from 50 g beads into 168 mL Na bed.
ASSUMED representative aliquot gives B = 50 × 185 / 230 / 0.168 = 239.39 g beads.
Apply example 1's 93.4% yield to the nominal 1250 g monomer blend, giving
scale factor f = B / (1250 × 0.934) = 0.205044.

| Input | Calculation | g |
| --- | --- | ---: |
| Technical cross-linker | D = 193.18 × 0.55 / 0.54, charge D × f | 40.34 |
| Styrene | (1250 − D − 37.50) × f | 208.27 |
| Methyl acrylate | 37.50 × f | 7.69 |
| Dibenzoyl peroxide initiator and tert-butyl benzoate as printed | 3.75 × f each | 1.54 combined |
| Suspension water including stabiliser carrier | (1119.04 + 125 × 0.98) × f | 254.57 |
| Cellulose derivative and hydrated phosphate | (125 × 0.02 + 5.69) × f | 1.68 |
| Sulfonation liquor | (103.5 + 193) × B / 50 | 1419.58 |
| Conversion liquor | 800 / 0.168, ASSUMED 1 g/mL for dilute solution | 4761.90 |

The library's technical grade [L] contributes 21.79 g DVB, 16.94 g
ethylvinylbenzene and 1.61 g remainder (54%, 42% and balance).
ASSUMED substitution preserves active DVB and total charge by reducing styrene.
Confirm inhibitor removal, copolymerisation of ethylvinylbenzene, impurity fate
and yield before accepting this substitute for the patent's 55% grade.

**Capacity check.** ASSUMED one site per retained aromatic ring at full
substitution and proportional retention for a ceiling estimate. With ASSUMED
rounded formula masses for screening (g/mol), the ceiling is
0.934 × (208.27/104 + 21.79/130 + 16.94/132) = 2.15 eq/L.
The measured 2.02 mol/L Na [P, col. 6] corresponds to 2.02 eq/L for monovalent
sites, about 94% of that ceiling and above [A]'s minimum. Use the measured
loading for the balance. Uniformity and final diameter remain OPEN.

For each site, ArH + H₂SO₄ + NaOH → ArSO₃Na + 2 H₂O.
ASSUMED rounded masses of 98, 40 and 18 g/mol respectively for acid, base
and water give a dry gain of 102 g/eq. Ignore side reactions and further
screen losses to isolate the stoichiometric check.

| Outlet before mixing or treatment | Calculation | g |
| --- | --- | ---: |
| Packed resin | B + 102 × 2.02 = 445.43 dry plus 404.57 water (47.60% wet basis, within [A]) | 850.00 |
| Mother liquor solids, organic losses and initiator residues, lumped by difference | (1250 + 7.5 + 2.5 + 5.69) × f − B | 20.13 |
| Spent acid as H₂SO₄ | (103.5 × 0.78 + 193) × B / 50 − 98 × 2.02 | 1112.60 |
| Excess NaOH | 4761.90 × 0.04 − 40 × 2.02 | 109.68 |
| Water across aqueous outlets and dryer | 254.57 + 103.5 × 0.22 × B / 50 + 4761.90 × 0.96 + 36 × 2.02 − 404.57 | 4603.17 |

Inputs and outputs both total **6695.58 g** within rounding.
This is gross throughput for quantified streams. Additional displacement liquor
and wash water enter and leave as equal unquantified totals, with water retention
already deducted above. Nitrogen (example 1 sweep of 20 L/h for 15 min, hence
5f L per functional unit) passes through. Packaging mass OPEN and excluded.
The residual solids term cannot distinguish evaporation from off-size beads.

## Utilities, risks and decisions before modelling

- Polymerisation water is shown above. Bead washing and dryer evaporation OPEN.
  Resolve droplet control, size rejection, additive identity and residual styrene.
  Quantify styrene vapour in purge and drying gas.
- Sulfonation charge includes 109.02 g water by difference. Example 3 uses two
  bed volumes each at 78, 70, 55 and 30 wt% acid [P, cols. 5–6]. Bed expansion,
  transfer liquor, recovered fraction, net acid demand and rinse volumes OPEN.
  Establish acid mist and SO₂ loads and sulfate disposal after neutralisation.
- Conversion solution contains 4571.43 g water by difference. Final rinse,
  classification recycle and packing water demand OPEN.
- Heat, cooling duty and power for each step are OPEN. Obtain calorimetry and
  loss-of-cooling assessments for polymerisation and sulfonation exotherms,
  acid dilution and neutralisation before scale-up. Confirm pressure relief,
  materials compatibility, batch cycle, plant capacity and saleable yield.

## Library interfaces

Use `styrene-1`, `divinylbenzene-1`, `sulfuric-acid-1`, `chlor-alkali-1`
and `demineralised-water-1` [L]. Reconcile acid strength with the patent's
100% acid addition and credit carrier water when diluting the library's
50 wt% caustic. Source the minor additives separately.

The `ion-exchange-resin` proxy [L] counts 1.0 kg styrene/kg resin.
Here 208.27/850 = **0.245 kg/kg moist** or 208.27/445.43 = **0.468 kg/kg dry**
(*calculated*). A later inventory should match each consumer's moisture basis
and functionality, add technical DVB, additives, polymerisation, functionalisation,
utilities and treatment, and distinguish net consumption from circulating acid.
Keep separate proxies for membranes, adsorbents and other ionic forms.

## Source register

- [A] [DuPont HPR1100 Na](https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/IER-AmberLite-HPR1100-Na-PDS-45-D01220-en.pdf), pp. 1–2, application and properties.
- [B] [LANXESS Scopeblue](https://lanxess.com/-/media/project/lanxess/corporate-internet/products-and-solutions/brands/lewatit/service-center-product-literature/lewatit_scopeblue_brochure_en_2025.pdf), pp. 8 and 10, monomers, grades and Bitterfeld.
- [C] [Earlier DQS annex](https://lanxess.com/-/media/Project/Lanxess/Corporate-Internet/Responsibility/References/Certifications/LXS-AG-ISO-14001/004312-9001-UM15-2021-06-04-englisch-logo.pdf#page=5), p. 5, IAB scope. The [issue certificate](https://lanxess.com/-/media/Project/Lanxess/Corporate-Internet/Products-and-Solutions/Brands/Lewatit/Service-Center-Certificates/ISO_Certificate_14001_2015_2024.pdf#page=6) returned a missing-resource message and remains unverified.
- [D] [DuPont fundamentals](https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/IER-Fundamentals-TechFact-45-D01462-en.pdf), p. 6, manufacturing alternatives.
- [F] [LANXESS S 1567](https://lanxess.com/-/media/Project/Lanxess/Corporate-Internet/Products-and-Solutions/Brands/Lewatit/Service-Center-Product-Literature/Flyer_Lewatit_S1567_EN.pdf), pp. 1–2, solvent-free process statements.
- [P] [US 6750259 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6750259), examples 1 and 3, laboratory charges, work-up and results.
- [L] [Library manifests](https://github.com/ChemE-as-Code/process-library/tree/main/processes), especially `divinylbenzene-1/process.yaml` summary and `chlor-alkali-1/process.yaml` caustic output, and [LCI mappings](https://github.com/ChemE-as-Code/process-library/blob/main/lci/mappings.yaml), resin proxy inputs.
