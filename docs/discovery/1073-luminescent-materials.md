---
stage: design-brief/v1
issue: 1073
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: inorganic-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1073-luminescent-materials.md
    issue: 1073
    author: codex
  sha256: dfa0f4e5630656637c6a848cb8c65f41645084c696b9494de5e865a48d6ca98d
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and evidence of scale sets one tonne of dry, classified powder at the plant
          gate as the basis. No annual capacity is given.
      feeds:
        state: present
        evidence: Screening balance gives 567 kg Y₂O₃, 17.7 kg CeO₂, 436 kg Al₂O₃ and 31 kg BaF₂, with
          hydrogen, nitrogen, water and dilute HCl per tonne.
      product_grade_state:
        state: present
        evidence: Product section defines uncoated YAG:Ce with an assumed 2 mol% Ce on rare-earth sites
          and a D50 of 15 µm. Customer acceptance is open.
      route:
        state: present
        evidence: Preparation table and text select flux-assisted solid-state firing at 1,500 °C for 2
          h in diluted hydrogen over wet co-precipitation. Industrial deployment is open.
      boundary:
        state: present
        evidence: Boundary and operations runs from purified oxides to classified, dried and tested powder.
          Mining, oxide separation and LED encapsulation are excluded.
      assumptions:
        state: present
        evidence: 'Labelled: dopant level, omitted coating, complete conversion, 20 kg fines and 100 kg
          recycle, gas rates, wash water and furnace load.'
      comparison:
        state: present
        evidence: Product section compares the patent sample with a named commercial powder on D50 (13-15
          against 15 ± 1 µm) and emission peak (555 against 548 nm).
      target:
        state: absent
        evidence: Checked the whole brief. It closes on keeping P3 until a producer confirms several data,
          which is a list of gaps and not a next output.
    consistency:
      confirmed: true
      evidence: Recomputed the garnet molar mass (597.24), oxide feeds, hydrogen use, steam, Y and Ce
        balances, the 6,326.47 kg closure, 345 kWh/t ideal heat and 104,000 kWh/t for the laboratory furnace.
        All agree within rounding. The 99.0 wt% grade matches alumina-1, and the brief states that it
        uses pure oxides instead.
    sources:
      confirmed: false
      evidence: 'Confirmed: [S] (LMY-4652H-B at D50 15 ± 1 µm and a 548 nm peak, 450-470 nm excitation);
        [A] (Y 88.906, Ce 140.12, Al 26.982, O 15.999, H 1.0080, Cl 35.45, so the garnet mass used here
        follows); [F] (3 kW, 1,600 °C continuous, 5 °C/min recommended); [H] (hydrogen fluoride inhalation
        and skin effects). [W] is excluded by robots rules, which matches the brief treating it as an
        abstract, and the market listing it declares as no evidence of scale was refused.'
    open:
    - 'The patent [P] could not be read: the host returned a rate limit. It carries every process-defining
      figure of this brief - the 13-15 µm size range, the 1,500 °C firing for 2 h in diluted hydrogen,
      the flux-to-oxide ratio behind the 31 kg of barium fluoride, the 0.1 mol/L pickle, the 7 and 22
      µm classification cuts and the 555 nm emission. Needed: a person opens it and confirms the charge,
      the firing and the washing and classification steps, since the balance and the route rest on them.'
    deferred:
    - Yield by size cut, batch size and milling, settling and drying times belong to equipment design.
    - Metered furnace power, gas use, cooling and dryer duty are needed before an inventory.
    - Optical-grade impurity limits, and fluoride and barium effluent analysis, follow in specification
      and HAZOP work.
---
# Luminescent materials — yellow YAG:Ce powder for white LEDs

[Issue #1073](https://github.com/ChemE-as-Code/process-library/issues/1073) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

## Product and evidence of scale

Use **one tonne of dry, uncoated, classified cerium-activated yttrium aluminium garnet**
at the powder plant gate. Target D50 of 15 µm, where the patent's 13–15 µm range
[P] overlaps the commercial LED powder LMY-4652H-B (15 ± 1 µm, [S]).
The proposed composition is Y₂.₉₄Ce₀.₀₆Al₅O₁₂, **ASSUMED** 2 mol% Ce³⁺ on the
rare-earth sites. This family has both a commercial particle specification and a
worked preparation. The supplier lists modified YAG with a 548 nm peak [S].
Its dopant assay is OPEN. The treated patent sample peaks at 555 nm under
460 nm excitation [P]. Equivalence and customer acceptance remain OPEN.

| Preparation | Demonstration | Scale still OPEN |
| --- | --- | --- |
| Oxides with BaF₂ flux | Fujian Changting Jinlong Rare Earth, patent [P], example 1. Calculated 395.34 g total charge in a 1.5 L mixing jar | Recovered mass, commercial batch size and deployment |
| Wet precursor | Laboratory comparison [W] reports ammonium bicarbonate co-precipitation followed by thermal conversion to YAG:Ce | Batch mass, yield into the required size cut and commercial deployment |

Select **flux-assisted solid-state firing** because [P] follows the powder through size
classification. The wet route needs further evidence on precursor filtration, liquor
losses and particle growth. Neither the [market listing](https://www.indexbox.io/store/united-kingdom-luminescent-materials-market-analysis-forecast-size-trends-and-insights/)
nor a supplier listing establishes manufacturing scale.

## Boundary and operations

Start at receipt of purified oxides, flux, furnace gases, hydrochloric acid and
deionised water. Follow [P], example 1 and preparation steps, with the exceptions below.

1. Weigh Y₂O₃, Al₂O₃, CeO₂ and BaF₂. Mix with zirconia balls for 3 h, screen and charge covered alumina crucibles.
2. Fire in hydrogen diluted with nitrogen at 1,500 °C for 2 h. Cool, crush, screen, ball mill and wet screen.
3. Pickle for 30 min in 0.1 mol/L HCl and rinse. The patent uses a sodium phosphate and calcium nitrate surface treatment. Omit this optional coating in the **ASSUMED** base case.
4. Classify by settling, separating particles below 7 µm and above 22 µm. Return coarse solids to milling (**ASSUMED**). Rinse, dewater, dry at 120 °C and screen. Milling, settling and drying times are OPEN. Release requires particle distribution, phase purity and optical tests.

Exclude mining, oxide separation, LED encapsulation and [organic fluorescent pigments (#1001)](1001-fluorescent-dyes-pigments.md).
See [#1636](1636-rare-earth-magnets.md) for the upstream rare-earth boundary.
Y₂O₃, CeO₂ and BaF₂ have no dedicated library producer.
[alumina-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/alumina-1/DESIGN.md)
specifies 99.0 wt% smelter grade under its design decision. Further purification
and optical-grade trace impurity limits are OPEN. The calculation uses pure oxides.

## Screening balance

All quantities below are calculated kg per functional unit unless marked ASSUMED.
Using rounded atomic weights [A], the patent charge gives Al/(Y + Ce) ≈ 1.76
against the garnet ratio 5/3. Do not infer yield from that charge. Use the ideal reaction

    1.47 Y₂O₃ + 0.06 CeO₂ + 2.5 Al₂O₃ + 0.03 H₂ → Y₂.₉₄Ce₀.₀₆Al₅O₁₂ + 0.03 H₂O

**ASSUMED** complete conversion and equal composition across cuts. At steady state,
1,020 fresh garnet plus 100 circulating coarse powder gives 1,120 through classification.
Take 1,000 product, 20 fines and return 100 internally (both reject rates ASSUMED).

| External stream | In | Out |
| --- | ---: | ---: |
| Y₂O₃ / CeO₂ / Al₂O₃ | 567.42 / 17.65 / 435.74 | |
| BaF₂ (ASSUMED rounded from [P] example 1 flux/oxide ratio) | 31 | |
| H₂ / N₂ (ASSUMED once through) | 1 / 270 | |
| Water including acid dilution / HCl equivalent (ASSUMED 1,000 L pickle at [P] strength within 5,000 kg water allowance) | 5,000 / 3.65 | |
| Product / separated dry fines | | 1,000 / 20 |
| Furnace vent before treatment, N₂ / residual H₂ / steam | | 270 / 0.897 / 0.924 |
| Dryer vapour (ASSUMED retained cake water) | | 200 |
| Combined wash liquor and sludge, including all flux and acid equivalents (ASSUMED) | | 4,834.65 |
| **Total before rounding individual streams** | **6,326.47** | **6,326.47** |

Metal checks (feed = product + fines) give **Y 446.81 = 438.05 + 8.76**
and **Ce 14.37 = 14.09 + 0.28**. Dissolved metals, dust losses, media wear
and fluoride volatilisation are ASSUMED zero for closure only.

## Furnace and environmental checks

- **Ideal sensible heat**, calculated for oxides and flux alone, is about 345 kWh/t
  using ASSUMED mean heat capacity 0.8 kJ/(kg K), initial 25 °C and
  1,052 kg × 0.8 × (1,500 − 25) / 3,600. Reaction heat, gas, crucibles and losses are excluded.
- **Electrical scenario** using a real laboratory furnace [F] rated 3 kW,
  continuous limit 1,600 °C. At the recommended 5 °C/min ramp, heating takes
  4.92 h before the [P] hold. ASSUMED 50% average power over ramp and hold
  and 0.10 kg accepted powder per cycle give about 104,000 kWh/t
  (3 × 0.5 × 6.92 × 10,000). This illustrates the penalty of small loads.
  Metered industrial consumption, cooling auxiliaries and dryer duty are OPEN.
- **Gas basis** is ASSUMED 0.10 g H₂ and 27 g N₂ per laboratory cycle including purge,
  scaled by the same cycle count. Reduction consumes a calculated 0.103 kg H₂/t.
  Verify atmosphere, purge and leak protection independently before operation.
- Contain milling dust and acid mist. Assess hydrogen ignition and nitrogen
  displacement hazards, isolate hot equipment and monitor exhaust. Acidic fluoride
  streams warrant HF exposure review [H]. Test stack gas and segregate barium-
  and fluoride-bearing liquor for treatment. Measure sludge composition and
  rare-earth recovery before assigning disposal or recycling credits.

**Keep P3** until a producer confirms an uncoated grade, optical acceptance,
batch recovery by size, wash and stack analyses, and metered power and gas per accepted mass.

## Source register

- [P] [CN104046356A](https://patents.google.com/patent/CN104046356A/en), background on D50, preparation steps and example 1. Patent evidence.
- [S] [Stanford Advanced Materials, aluminate phosphor](https://www.samaterials.com/phosphor-materials/2854-aluminate-phosphor.html), specification row LMY-4652H-B, peak and D50 columns.
- [W] [Comparative investigation on synthesis and photoluminescence of YAG:Ce phosphor](https://www.sciencedirect.com/science/article/abs/pii/S0921510703004720), open abstract, laboratory methods.
- [A] [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), element rows H, O, Al, Cl, Y and Ce. Oxygen rounded to 16.
- [F] [MTI GSL-1700X-S60HG](https://mtixtl.com/products/gsl-1700x-s60hg), power, continuous temperature and heating rate specifications.
- [H] [CDC hydrogen fluoride fact sheet](https://www.cdc.gov/chemical-emergencies/chemical-fact-sheets/hydrogen-fluoride.html), exposure and health effects.
