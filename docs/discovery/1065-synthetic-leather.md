---
stage: design-brief/v1
issue: 1065
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: web converting and coating
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: present
acceptance:
  brief:
    document: 1065-synthetic-leather.md
    issue: 1065
    author: codex
  sha256: 18d5a9af21d454eb01f9ca97e863f1daa9d011fa2f71fe627e3a1a80bb2ebe96
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and gate sets 1 m² of inspected, trimmed roll at a nominal 655 g. No annual
          capacity is claimed.
      feeds:
        state: present
        evidence: Product and gate buys polyester cloth, paste-grade PVC, DINP, additives, adhesive and
          release paper. Screening balance gives 126.9 g fabric, 320 g PVC and 180 g DINP.
      product_grade_state:
        state: present
        evidence: Product and gate describes a wound upholstery roll of 81% PVC compound and 19% polyester.
          Fire class M2 is a qualitative aim, not demonstrated.
      route:
        state: present
        evidence: Route evidence selects PVC plastisol transfer coating on release paper over three polyurethane
          routes.
      boundary:
        state: present
        evidence: Product and gate starts at converter receiving and ends at the finished roll, including
          oven exhaust treatment. Textile making, off-site waste treatment, furniture assembly and use
          are out.
      assumptions:
        state: present
        evidence: Screening balance assumes 2% trim, no rejects, 1 g of foaming gas, no process solvent
          and a 64/36 split of PVC and plasticiser.
      comparison:
        state: absent
        evidence: Route evidence lists linear capacities, but the brief says usable width is missing,
          so they are not comparable. The Gemini roll mass and composition are inputs to the balance,
          not a check on it.
      target:
        state: present
        evidence: Supply and next decision calls for a converter trial sheet reconciling layer weights,
          width, rejects, trim, exhaust and utilities for one run.
    consistency:
      confirmed: true
      evidence: Recomputed the 124.45 and 530.55 g split, the 542.161 g gross compound, 669.1 g on both
        sides, 56.25 phr and 33.3% DINP; all agree. Pvc-1 makes suspension resin, as the brief warns.
    sources:
      confirmed: false
      evidence: '[G] confirmed for 655 +/- 85 g/m2, 81% PVC compound and 19% polyester, 140 cm and the
        M2 rating; [H] for the wet DMF and dry release-paper plants, [C] for 350,000 m/month, [Z] for
        the 3,000 m order, the 2022 factory and over 10 million m, [M] and [J] for release-paper transfer
        coating and the 1.70 plus 1.80 million linear m/month with Jaitpura fully utilised. Unreachable:
        [V] (robots rule), which carries the selected route''s coating sequence from plastisol preparation
        to backing attachment and the face and foam thicknesses, and [R] with its legal notice (no content
        returned), which carries the REACH entry 52 limit on DINP.'
    open:
    - The selected PVC transfer route and its step sequence rest on a supplier brochure that could not
      be read, so the route description and the 0.1 mm face and 1 mm foam have no verified source; a readable
      description of plastisol transfer coating is needed.
    deferred:
    - Flame retardant choice and loading with a fire test of the composite.
    - Measured layer masses, paste viscosity, bond strength and plasticiser loss.
    - Oven heat, electricity, paper reuse and exhaust data.
---
# Synthetic leather for upholstery

Keep [#1065](https://github.com/ChemE-as-Code/process-library/issues/1065) at **P3**. Commercial coating is well evidenced. The missing link is a converter balance tied to a specified roll.

## Route evidence

Actual throughput and usable coating width are OPEN for each route. Converting linear capacity to area requires that usable width.

| Route | Named operation | Implication |
| --- | --- | --- |
| Wet polyurethane (PU) | Hyundai Chemical, Korea, Plant 1 [H]. Production line using PU in dimethylformamide (DMF), bath coagulation, washing and drying. Hyundai reports company capacity of 350,000 m/month [C]. The page does not allocate it between the wet and dry plants. Wet/dry split OPEN. | Requires a water and DMF separation balance. |
| Dry solvent PU | Hyundai Chemical Plant 2 [H]. Commercial release-paper skin coating, lamination and maturation [H]. Dry allocation of the 350,000 m/month company capacity [C] and solvent identity OPEN. | Verify oven vapour capture and residual solvent independently of the wet baths. |
| Waterborne PU | Zhejiang ZAKER, Lishui contact address [Z]. Reports a first 3,000 m order in 2016, large-scale production at an independent factory in 2022 and cumulative production and sales exceeding 10 million m. Annual output OPEN. | Water removal and any co-solvents need their own inventory. |
| PVC plastisol transfer | Mayur Uniquoters describes transfer coating with installed capacity of 1.70 (Jaitpura) + 1.80 (Dhodhsar) = 3.5 million linear m/month [J, M]. | Only Jaitpura is reported fully utilised. Site recipe and grade allocation OPEN. |

Select **PVC transfer** because [V] describes the sequence from mixing to backing attachment and [G] identifies a commercial upholstery application.

## Product and gate

Tissu markets skai Gemini as “Non Feu M2” with fire resistance M2 [G]. Use this as a qualitative performance target. The screening recipe has no demonstrated rating. Actual flame-retardant identity, loading and composite test results are OPEN.

The functional unit is **1 m² of inspected, trimmed roll**, excluding packaging. Tissu’s Gemini product description [G] lists 655 ± 85 g/m² (Poids), 81% PVC compound / 19% polyester by mass (Composition) and 140 cm width (Largeur). Calculated from [G] at nominal mass, the backing weighs 655 × 0.19 = 124.45 g and the retained compound weighs 655 × 0.81 = 530.55 g. The model includes adhesive in the compound.

From the exposed surface inward, assume a grained PVC face, expanded PVC foam, adhesive and polyester cloth. For context only, [G] lists 1.1 ± 0.2 mm overall and [V] describes about 0.1 mm face and 1 mm foam in a generic process. These separate references cannot establish backing thickness by subtraction. Model thicknesses and measured masses of all layers are OPEN. The balance pools the first three layers.

- Buy finished polyester cloth, paste-grade PVC, diisononyl phthalate (DINP, ASSUMED), additives, bonding compound and textured release paper. The gate starts at converter receiving because [V] starts with resin formulation and uses ready backing and paper. Textile manufacture stays outside even where integrated as at Mayur [J].
- Inside, mix resin into plasticiser and stabilisers, coat the face on paper, gel in the oven, overcoat and heat to expand the foam. Cool, apply adhesive, press on cloth, bake, strip and return paper. Grain transfers from the paper. Separate hot embossing, printing and lacquer finishing are excluded by assumption. Inspect, slit and wind to the finished roll outlet.
- Include oven extraction and exhaust treatment through the stack. Assume solvent-free bonding and no added process solvent, so no recovery plant. Count net process losses at the gate. Off-site waste treatment, furniture assembly and use are outside.

## Screening balance

Grams per functional unit. ASSUMED uniform trim equivalent to 2% of saleable area, no rejects, steady paper reuse with negligible wear and no captured waste. Exclude unchanged ventilation air. Decimal places preserve arithmetic only.

| Direction | Stream | g | Basis |
| --- | --- | ---: | --- |
| In | Polyester fabric | 126.939 | 124.45 × 1.02 |
| In | PVC resin solids | 320 | ASSUMED |
| In | DINP | 180 | ASSUMED |
| In | Pigment | 3.2 | ASSUMED |
| In | Stabiliser | 6.4 | ASSUMED |
| In | Blowing agent | 6.4 | ASSUMED |
| In | Flame retardant | 16 | ASSUMED budget only |
| In | Adhesive | 10.161 | Remainder after other additions |
| In | Filler | 0 | ASSUMED omitted |
| Out | Finished roll share | 655 | Nominal 655 g/m² × 1 m² [G] |
| Out | Composite trim | 13.1 | 655 × 0.02 |
| Out | Net stack emissions | 1 | ASSUMED foaming gas, negligible DINP loss |

Reserve roughly 40 g for additives and bonding from the gross compound requirement of 530.55 × 1.02 + 1 = 542.161 g. Split a rounded 500 g budget with PVC as the majority matrix (64%) and about one third plasticiser for flexibility (36%). This ASSUMED split gives 320 g PVC and 180 g DINP, or 100 × 180 / 320 = **56.25 parts per hundred resin (phr)**. Paste viscosity and flexibility still require trials.

The remaining 42.161 g accommodates 3.2 + 6.4 + 6.4 + 16 + 10.161 g respectively for pigment, stabiliser, blowing agent, flame retardant and adhesive. Assume 1 g escapes from the blowing agent as gas. Fillers listed by [V] would displace other inputs at fixed roll mass. Neither bond strength nor M2 performance follows from this allocation.

Input = 126.939 + 320 + 180 + 42.161 = 669.1 g. Output = 655 + 13.1 + 1 = 669.1 g. Residual = 669.1 − 669.1 = **0 g by construction**. The additive remainder cannot validate the recipe. Oven heat (MJ/m²), electricity (kWh/m²), paper replacement, measured emissions and their speciation are OPEN.

## EU market constraint

REACH Annex XVII entry 52 [R] prohibits DINP use above 0.1% by weight of plasticised material in toys and childcare articles that children can mouth, and prohibits marketing those articles above the limit. Even averaging over all compound gives 180 / (530.55 × 1.02) × 100 ≈ 33.3% DINP under the assumptions. Exclude those applications. This entry sets no general adult upholstery ceiling. Verify each layer, migration and customer restrictions before qualification.

## Supply and next decision

[PVC](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pvc-1) is suspension resin. The [paste-grade PVC brief](1666-paste-pvc.md) covers the dispersion resin input. No process folder makes it yet. [PET](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pet-1) stops before fibre spinning and fabric conversion. [Phthalic anhydride](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phthalic-anhydride-1) is a possible DINP precursor. Other gaps include DINP manufacture, formulated additives, adhesive and reusable release stock.

For PU alternatives, [MDI](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mdi-1) and [polyester polyols](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyester-polyols-1) are possible precursors. Coating resin formulation remains open. [DMF](https://github.com/ChemE-as-Code/process-library/tree/main/processes/dmf-1) could supply wet-route makeup. [Dispersion manufacture](1517-polyurethane-dispersions.md) ends upstream of coating. [Tanning](755-leather-tanning.md) converts hides and shares no feed boundary here.

Next deliver a reusable converter trial sheet reconciling weighed layer additions, paper cycles, accepted width and length, rejects, trim, exhaust measurements and metered utilities for the same run. Revisit priority once it closes independently against roll weight and verifies the intended plasticiser and upholstery performance.

## Source register

Commercial sources G, H, C, Z, M, J and V retain copyright. No open licence assumed. The balance uses the nominal mass and composition reported by [G] to calculate retained masses. Reported thicknesses, width and production scale provide context. The PVC/DINP split, additive and adhesive allocation, trim and emissions are modelling assumptions.

- G — [Tissu, Gemini](https://www.tissu.com/skai/6928-simili-cuir-skai-gemini-non-feu-m2-skai.html), product description (Composition, Poids, Largeur), overall thickness and fire classification.
- H — [Hyundai Chemical capabilities](https://www.hyundaichemical.com/capabilities), wet and dry plant descriptions. C — [company overview](https://www.hyundaichemical.com/), Production Capacity.
- Z — [ZAKER waterborne leatherette](https://www.zakernm.com/product/waterbased-leatherette/), introductory order history, factory scale, cumulative production and sales and footer address.
- M — [Mayur overview](https://www.mayuruniquoters.com/overview.php), opening production paragraph. J — [plants](https://www.mayuruniquoters.com/our-plant.php), Jaitpura and Dhodhsar sections.
- V — [Vestolit artificial leather](https://www.vestolit.com/wp-content/uploads/2022/10/Vestolit_BR_Artificial-Leather_web_EN_2022-10.pdf), Manufacturing, plastisol preparation through backing attachment.
- R — European Union, [Regulation (EC) No 552/2009](https://eur-lex.europa.eu/eli/reg/2009/552/oj/eng/pdf#page=20), CELEX 32009R0552, Annex replacing REACH Annex XVII, entry 52, paragraphs 1 and 2, paraphrased above. The [EUR-Lex copyright notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html) permits commercial and non-commercial reuse of legal documents unless otherwise specified under Decision 2011/833/EU.
- Library links above refer to process manifests and discovery notes, repository data and designs under CC BY 4.0.
