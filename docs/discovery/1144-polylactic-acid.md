---
stage: design-brief/v1
issue: 1144
author: claude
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
  target: present
acceptance:
  brief:
    document: 1144-polylactic-acid.md
    issue: 1144
    author: claude
  sha256: e06c301859a676a41ab84a79849ebaa68deb12221636e18139b3e96589c0046c
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of pellets. Routes and industrial evidence sets the model at 75
          kt/a over 8,000 h/a, 9.4 t/h, the size of Rayong.
      feeds:
        state: present
        evidence: Plant balance takes 1,286.7 kg of lactic acid (as 100%) in a solution of 88.1 wt%, with
          tin octoate for cracking and polymerisation and 1.0 kg of deactivator.
      product_grade_state:
        state: present
        evidence: Product table sets amorphous film grade pellets with 96% L-units, melt flow index 8,
          at most 0.3 wt% lactide and at most 400 ppm water.
      route:
        state: present
        evidence: Route condenses lactic acid to oligomer, cracks it to lactide, distils, polymerises
          in the melt at 95% conversion, strips and recycles lactide. Direct and solvent polycondensation
          are rejected.
      boundary:
        state: present
        evidence: Ten steps are inside, from acid concentration to finishing and the vacuum system. Fermentation,
          catalyst production, steam raising, wastewater treatment and compounding are outside.
      assumptions:
        state: present
        evidence: ASSUMED items include the 3% acid loss and its split, 10% of stripped lactide to residue,
          Mn of 100,000 and combining data from three rigs.
      comparison:
        state: present
        evidence: Feeds and library links sets 1.287 kg of lactic acid per kg beside 1.325 kg in the library's
          screening activity. Capacity is compared with five named plants.
      target:
        state: present
        evidence: 'Priority says the conversions are good enough for a concept model, with open points
          1 to 3 to close before results are published. Thin: no diagram or stream table is named.'
    consistency:
      confirmed: true
      evidence: Ran the calculation in the brief. It returns 1,462.3 kg in and out, 2,066 kg of oligomer,
        1,653 kg of crude lactide, 50 kg stripped, 0.12 GJ/t of polymerisation heat and all four sensitivity
        cases. All agree. Plant capacities match the deployment file, and the acid composition matches
        lactic-acid-1. The 11.8% meso-lactide of one pilot run against the 8% this grade holds is stated
        as an open point.
    sources:
      confirmed: false
      evidence: '[1] supports lactide from purified acid, its polymerisation, removal and recycle at Rayong,
        without oligomer or condition details. [5] supports the grade values, [8] the route ranking, [10]
        the two-phase 160 kt/a plant and licence scope, [11] the grade list and dust warning, [13] 17.8
        ± 1.4 kJ/mol, [14] about 30 MJ/kg and [15] the small polymerisation step. The library links hold.
        Not read: [2], [3], [4], [6], [7], [9] and [12], all patents (rate limit). They carry every conversion,
        temperature, pressure and column split in the balance.'
    open:
    - 'Seven patents were not reachable (rate limit): [2] the process chain, 95% conversion and 40 ppm
      tin; [3] 80% cracking, catalyst dose and the loss range; [4] the column split and 11.8% meso-lactide;
      [6] stripping conditions, deactivator and molar mass; [7] 4 to 8% meso-lactide, acid metals and
      the ester route; [9] equilibrium lactide; [12] lactide recycle and melting point. Needed: a reading
      of the cited examples, with [2] to [4] first because the balance uses them.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Site steam, heat-transfer oil and electricity, and the heat of cracking and evaporating lactide.
    - Overall yield and the meso-lactide share at a running plant, which decides whether a meso-lactide
      outlet is needed.
    - Limits for polymer-grade lactic acid, the deactivator substance and the residue treatment inputs.
---
# Polylactic acid (PLA) by ring-opening polymerisation of lactide

**Unreviewed discovery brief** for
[#1144](https://github.com/ChemE-as-Code/process-library/issues/1144) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity and review: **not assessed**.

**Recommendation: one entry for an amorphous film grade with 96% L-units.** Lactic acid from
`lactic-acid-1` is condensed to an oligomer, cracked to lactide, distilled, and polymerised in the melt.
Leftover lactide is stripped off under vacuum and goes round again.

What the evidence supports:

- **Route: good.** The operator describes these steps for its Rayong plant [1], and patents give the conditions.
- **Conversions and lactide column: usable for screening.** They come from pilot and laboratory examples [2–4].
- **Overall yield: OPEN.** Our 3% loss is a choice inside a range from one patent [3].
- **Energy: OPEN.** No source read separates the site's steam and electricity for these steps.

Numbers in brackets point to the [sources](#sources). *Calculated* values come from the
[script](#calculation), **ASSUMED** marks our own choices, and **OPEN** marks a gap. t is a metric tonne.

## Product

**Functional unit: 1,000 kg of PLA pellets at the plant gate.** Packaging is not included.

| Property | Target | Basis |
|---|---|---|
| L-units | 96% | Luminy LX175 data sheet, typical value [5] |
| Melt flow index, 210 °C, 2.16 kg | 8 g/10 min | The same sheet [5] |
| Residual lactide | At most 0.3 wt% | The same sheet [5]; the balance uses the limit |
| Water | At most 400 ppm | The same sheet [5]; the balance uses the limit |
| Catalyst deactivator | 0.1 wt% | **ASSUMED**, inside Cargill's preferred 0.01–0.2 wt% [6] |
| Molar mass, Mn | 100,000 g/mol | **ASSUMED**, inside Cargill's preferred 75,000–125,000 [6] |

**Why this grade.** A 96% L polymer can hold up to 8% meso-lactide units, since each meso-lactide carries one
D-unit (*calculated*, with no D-lactide present). A Cargill pilot unit made lactide with 4–8% meso
[7, Example 17]. The grade can therefore, in principle, take up all the meso-lactide. A high-heat grade would need
a meso-lactide outlet and should be a later variant.

## Routes and industrial evidence

| Route | Evidence | Decision |
|---|---|---|
| **Lactide, then melt ring-opening polymerisation** | Used at Rayong [1]; Uhde Inventa-Fischer and Cargill describe the full chain [2, 7] | **Selected** |
| Direct polycondensation of lactic acid | A 2024 plant study ranks it second [8, section 3.1] | Rejected: no such plant in the deployment file |
| Azeotropic condensation in a solvent | The same study ranks it last [8, section 3.1] | Rejected: no such plant in the deployment file |
| Lactide from lactate esters | Cargill claims it [7, claim 10] | Rejected: the library already makes the acid |

The plants are those in
[`deployments/polylactic-acid.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/deployments/polylactic-acid.yaml).

| Plant | Capacity | Match with this brief |
|---|---:|---|
| **TotalEnergies Corbion, Rayong** | 75 kt/a | **Reference plant.** Bought-in lactic acid, lactide, polymerisation, lactide removal and recycle, pellets [1, pp. 3–4] |
| NatureWorks, Blair | 330 million lb/a, about 150 kt/a | Makes its own lactic acid. The link to the Cargill patents [6, 7, 9] is **our inference** |
| NatureWorks, Nakhon Sawan | 75 kt/a | Same boundary difference as Blair |
| Emirates Biotech, KEZAD | 160 kt/a in two phases | Announced. Sulzer licence covers lactide making, purification and polymerisation [10] |
| TotalEnergies Corbion, Grandpuits | 100 kt/a | Cancelled |

**What is inferred for Rayong.** The operator gives no temperatures, pressures or yields. Applying the Uhde,
Sulzer and Cargill patent conditions to this plant is **our inference**. The LX175 sheet dates from 2016, before the
plant started; a 2020 safety data sheet from the joint venture still lists the grade [11].

**Model capacity: 75 kt/a over 8,000 h/a, 9.4 t/h** (hours **ASSUMED**), the size of Rayong.

## Boundary

**Inside**

1. **Concentration.** A vacuum column takes water off the 88 wt% acid, to above 99 wt% acid. It also recovers acid from
   the vapours of step 2 [2, process description].
2. **Oligomer.** Two reactors in series, the second hotter and at lower pressure, to 500–2,000 g/mol [2].
3. **Lactide reactor.** The oligomer is cracked with tin octoate and lactide evaporates. Laboratory runs used 200 °C and
   20 mbar [3, Examples 1 and 2]. Cargill prefers 180–250 °C and a short residence time [7].
4. **Partial condenser and lactide column.** Water and part of the acid stay in the vapour. A dividing-wall column
   gives pure lactide as a side draw at 22 mbar head pressure and 164 °C in the sump [4, Example 2].
5. **Residue treatment.** The residue is hydrolysed with aqueous lactic acid near 100 °C, the tin is precipitated and
   filtered off, and the liquor goes back [3].
6. **Polymerisation.** A stirred reactor, then a tubular reactor, with tin octoate [2, Example 2].
7. **Lactide removal.** The catalyst is deactivated first. Then vacuum strips the melt, preferably at 200–260 °C and below
   10 mmHg [6].
8. **Lactide recycle.** The vapour is condensed, purified by melt crystallisation and fed back to the polymerisation
   [12, Example 1].
9. **Finishing.** Pelletising, crystallisation, drying [2].
10. **Vacuum system, heat-transfer oil and wastewater collection.**

**Outside:** fermentation and lactic acid purification (`lactic-acid-1`), catalyst and additive production, steam raising,
wastewater treatment, compounding, fibre, film and moulding.

## Reaction basis

| Item | Value | Basis |
|---|---:|---|
| Oligomer converted per pass | 80% | Laboratory batch, 2.5 h [3, Example 2] |
| Catalyst for cracking | 0.3 kg tin octoate per t of oligomer | The same example; applied to fresh material only, **ASSUMED** |
| Lactide column: side draw, sump, head | 1,523, 764 and 209 g/h | Pilot column [4, Example 2]; adds up to 2,496 against a stated feed of about 2,500 |
| Lactide converted | 95% | Pilot reactor at 2 kg/h: 20 samples gave 93.8–95.6% [2, Example 2] |
| Catalyst for polymerisation | 40 ppm tin | The same example; 137 ppm as tin octoate (*calculated*) |
| Stripped lactide lost to the crystalliser residue | 10% | **ASSUMED**; sent to residue treatment |

- **95% is close to the limit.** Cargill gives 3.6 wt% lactide at equilibrium at 180 °C [9, melt-stability test]. A better reactor
  cannot remove the need for step 7.
- **Lactide comes back.** At 260 °C Cargill expects 8–10 wt% at equilibrium [6, examples]. This is why the
  catalyst is deactivated before stripping.
- **ASSUMED combination.** The data come from three separate rigs. No source shows them working together.

**Reactions**

- Condensation and cracking: 2 C3H6O3 → C6H8O4 + 2 H2O
- Polymerisation: n C6H8O4 → (C3H4O2)2n
- Overall: 1.250 kg of lactic acid gives 1 kg of polymer and 0.250 kg of water (*calculated*).

## Mass balance

**Basis: 1,000 kg of pellets** = 995.5 polymer + 3.0 lactide + 1.0 deactivator + 0.4 water + 0.1 catalyst.

### Loss of lactic acid

**3% of the feed is lost** (**ASSUMED**). Uhde Inventa-Fischer calls a yield to lactide of 95% or more achievable and
claims over 99% with residue recycle [3, description]. We split the 3% as follows, also **ASSUMED**:

- 2% with the tin sludge and residue purge
- 0.5% as acid in the wastewater
- 0.5% as polymer scrap

### Internal streams

| Stream, kg per 1,000 kg | Flow |
|---|---:|
| Oligomer into the lactide reactor | 2,066 |
| Residue to hydrolysis and recycle | 413 |
| Crude lactide to the column | 1,653 |
| Column sump, returned | 506 |
| Column head, returned | 138 |
| Pure lactide from the column | 1,009 |
| Lactide into the polymerisation, with recycle | 1,053 |
| Lactide stripped from the melt | 50 |

Oligomer streams are counted as lactic acid units without their end-group water.

**The lactide section handles about twice the product.** Column recycle matters more for equipment size than the 5% of
lactide stripped from the melt.

### Plant balance

| In | kg | Out | kg |
|---|---:|---|---:|
| Lactic acid, as 100% | 1,286.7 | **PLA pellets** | **1,000.0** |
| Water in the acid | 163.6 | Water from the acid | 163.6 |
| Ethyl lactate in the acid | 8.8 | Water of condensation | 256.0 |
| Acetic acid in the acid | 1.5 | Lactic acid to wastewater | 6.4 |
| Tin octoate, cracking | 0.3 | Ethyl lactate and acetic acid | 10.2 |
| Tin octoate, polymerisation | 0.1 | Residue purge, with catalyst | 20.9 |
| Deactivator | 1.0 | Polymer scrap | 5.1 |
| Water picked up by the pellets | 0.4 | | |
| **Total** | **1,462.3** | **Total** | **1,462.3** |

Printed rows can add up 0.1 kg differently because of rounding.

- **Closure proves little.** The losses are our choices, so the table closes by construction.
- **Known residual: about 0.2 kg.** Each polymer chain keeps one molecule of water in its end groups. At Mn 100,000 this
  is 0.18 kg (*calculated*), and the table leaves it out.
- **Feed.** 1,460 kg of solution with 88.1 wt% lactic acid, 0.6 wt% ethyl lactate and 0.1 wt% acetic acid, as
  `lactic-acid-1` models it. All impurities are sent to wastewater (**ASSUMED**).
- **Not counted (OPEN):** water and sulphide for the residue treatment, any antioxidant, nitrogen, cooling-water
  make-up, vent losses.

### Sensitivity

| Case | Lactic acid, kg | Oligomer to the lactide reactor, kg | Stripped lactide, kg |
|---|---:|---:|---:|
| **Base** | **1,287** | **2,066** | **50** |
| Loss 1% | 1,261 | 2,059 | 49 |
| Loss 5% | 1,314 | 2,074 | 50 |
| Polymerisation stops at 90% | 1,287 | 2,078 | 108 |
| 95% of the oligomer converted per pass | 1,287 | 1,740 | 50 |

Only the loss changes the lactic acid demand. High conversion per pass saves recycle but costs optical purity: the
residue held 2.5% D-units at 80% conversion, and Uhde reports a sharp rise above 95% [3].

## Energy

**Site steam and electricity: OPEN.** What can be said:

- **Water to evaporate: 420 kg/t** (*calculated*), without reflux or the water of the residue treatment.
- **Heat of polymerisation: about 0.12 GJ/t released** (*calculated*), from 17.8 ± 1.4 kJ/mol measured for D,L-lactide with a
  zirconium catalyst [13]. Using it for this grade and tin is **ASSUMED**.
- **Heat of cracking and lactide evaporation: OPEN.** No open value for L-lactide was found. It applies to about 1.65 t of
  crude lactide per tonne of PLA, so it is the first number to find.
- **Vacuum, melt pumps, stirrers and extruder: OPEN.**

**Published totals, for orientation only**

- Argonne lists 30 MJ/kg of process energy for PLA from corn [14, Table 1]. This includes fermentation and lactic acid
  purification, so it is **not** a value for this boundary.
- Purac's 2010 study says the step from lactide to polymer adds little steam and electricity and has a yield close to
  100% [15, section 3.1].
- The Rayong study splits primary energy between lactide and polymerisation [1, Table 4]. Those results rest on ecoinvent
  background data, so **we do not repeat them here**. They are not site steam and electricity either.

## Feeds and library links

| Feed | Need at 75 kt/a | Library producer | Fit |
|---|---:|---|---|
| Lactic acid, as 100% | 96.5 kt/a | [`lactic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lactic-acid-1/DESIGN.md), 100 kt/a, 88 wt% | Takes 96% of its output. **Purity not proven** |
| Tin octoate | 0.03 kt/a | None mapped | Two uses |
| Deactivator | 0.08 kt/a | None mapped | Substance **OPEN** |

**Check the acid before linking it.** `lactic-acid-1` does not model optical purity, colour, sugars or metals. It also
carries 0.6 wt% ethyl lactate. Hydroxyl groups in the lactide limit the molar mass [2], and metals reduce lactide yield
[7, Example 7]. The limits for polymer-grade acid are **OPEN**.

**Open screening activity.** `polylactic-acid` in
[`lci/open/polymers.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml) covers the same
step. This brief does not change it.

| Per kg of PLA | Screening activity | This brief |
|---|---:|---:|
| Lactic acid | 1.325 kg (6% extra, assumed) | 1.287 kg (3% loss, **ASSUMED**) |
| Steam heat | 2.4 MJ, assumed | **OPEN** |
| Electricity | 0.167 kWh, assumed | **OPEN** |
| Catalyst and additives | Left out | Included |

Nothing read here confirms or refutes its energy values. A process entry could replace it once they are sourced.

## Wastes and hazards

**Hazards are not assessed.** These points must go into a hazard study.

- **Tin sludge** from the residue treatment. Uhde precipitates tin with sodium sulphide in some examples and
  says that this step gives off hydrogen sulphide [3], which is highly toxic.
- **Dust.** The supplier warns that PLA dust can form explosive mixtures with air [11].
- **Plugging.** L-lactide melts at 97.7 °C [12, Example 2], so vapour lines, condensers and vacuum pumps can block.
- **Corrosion.** Hot lactic acid attacks equipment; iron, nickel and chromium were found in reactor residue
  [7, Example 18].
- **Wastewater** carries lactic acid and the feed impurities. Its load is only as good as our assumed losses.

## Open points

1. **Site energy:** steam, heat-transfer oil and electricity for lactide and for polymerisation.
2. **Heat of cracking and evaporation** of L-lactide, and its vapour pressure.
3. **Overall yield** and where the losses go, from an operating plant or a permit.
4. **Meso-lactide:** a Uhde pilot run gave 11.8% in the crude lactide [4], more than the 8% this grade can hold. Then a
   meso-lactide draw and an outlet are needed.
5. **Polymer-grade lactic acid:** limits for D-acid, metals, sugars, ethyl lactate and acetic acid.
6. **Residue treatment:** water, sulphide and filter cake per tonne.
7. **Deactivator:** substance, dose and fate.
8. **Finishing:** crystallisation and drying duties.

## Priority

**Keep P3.** The upstream process exists, the route is documented at a named plant, and the conversions are good enough for
a concept model. Close points 1 to 3 before publishing any energy or emission result.

## Calculation

```python
# python3 pla.py; no packages needed. kg per 1,000 kg of pellets.
LA, W, U = 90.078, 18.015, 72.063      # g/mol: lactic acid, water, lactoyl unit

def run(loss=0.03, X=0.95, depol=0.80, split=(1523, 764, 209)):
    lactide, water, additive = 3.0, 0.4, 1.0           # in the pellets
    # polymer P, lactide fed to polymerisation F, catalyst at 40 ppm Sn
    scrap_share, acid_share = loss / 6, loss / 6       # rest: residue purge
    P = 1000 - lactide - water - additive
    scrap = 0.0
    for _ in range(50):                                # catalyst is part of the pellet
        F = (P + scrap) / X
        cat = F * 40e-6 * 405.12 / 118.71
        P = 1000 - lactide - water - additive - cat
        fresh = (P + lactide) / (1 - loss)             # lactoyl units fed
        scrap = scrap_share * fresh                    # taken as polymer
    vapour = (1 - X) * F - lactide                     # devolatilisation
    column = F - 0.9 * vapour                          # 10% of it rejected to hydrolysis
    crude = column * sum(split) / split[0]
    oligomer = crude / depol
    residue = oligomer - crude
    purge = fresh * (loss - scrap_share - acid_share)
    acid_lost = acid_share * fresh * LA / U
    acid = fresh * LA / U
    solution = acid / 0.881
    ester, acetic = 0.006 * solution, 0.001 * solution
    feed_water = solution - acid - ester - acetic
    formed = (acid - acid_lost) * W / LA
    cat1 = 0.3e-3 * fresh                              # depolymerisation catalyst
    ins = solution + cat1 + cat + additive + water
    outs = 1000 + feed_water + formed + acid_lost + ester + acetic + purge + cat1 + scrap
    return dict(P=P, F=F, conv=X * F, vapour=vapour, column=column, crude=crude,
                bottoms=crude * split[1] / sum(split), tops=crude * split[2] / sum(split),
                oligomer=oligomer, residue=residue, purge=purge, scrap=scrap, acid=acid,
                solution=solution, feed_water=feed_water, formed=formed, acid_lost=acid_lost,
                ester=ester, acetic=acetic, cat1=cat1, cat=cat, ins=ins, outs=outs,
                units_check=fresh + (crude - column) + 0.1 * vapour + residue - purge
                            - acid_lost * U / LA - oligomer,
                heat_GJ=X * F / 144.126 * 17.8e-3)

for case in ({}, {"loss": 0.01}, {"loss": 0.05}, {"X": 0.90}, {"depol": 0.95}):
    print(case, {k: round(v, 3) for k, v in run(**case).items()})
```

Molar masses use standard atomic weights; tin octoate is 405.12 g/mol with tin at 118.71 g/mol. In `heat_GJ` the
enthalpy is taken per mole of lactide.

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. Patents were read as web text
without column numbers, so we point to examples or sections. US patent text is usually free of copyright unless it
carries a notice; none was seen. Patent expiry was not checked. **†** marks sources that are not openly licensed for reuse here:
only single facts are cited from them.

| No. | Source | Used for | Reuse terms |
|---|---|---|---|
| 1 | Morão, A.; de Bie, F. (2019), [*Life Cycle Impact Assessment of Polylactic Acid (PLA) Produced from Sugarcane in Thailand*](https://www.corbion.com/-/media/corbion/files/pr-pdf-8-of-9/life-cycle-impact-assessment-of-polylactic-acid-pla-2019_840080.pdf), J. Polym. Environ., doi 10.1007/s10924-019-01525-9, pp. 3–7 | Route at Rayong | CC BY 4.0 |
| 2 | Uhde Inventa-Fischer, [US 8,399,602 B2](https://patents.google.com/patent/US8399602B2/en), 19 March 2013. Process description, steps 1–7; Example 2 | Process chain, conversion, catalyst | US patent text |
| 3 | Uhde Inventa-Fischer, [US 9,428,484 B2](https://patents.google.com/patent/US9428484B2/en), 30 August 2016. Description; Examples 1–3 and the later sulphide example | Cracking, residue recycle, yield range | US patent text |
| 4 | Uhde Inventa-Fischer, [EP 2 031 009 A1](https://patents.google.com/patent/EP2031009A1/en), 4 March 2009. Experimental set-up; Example 2 | Lactide column, meso content | † EPO publication |
| 5 | Corbion, [Luminy LX175 product data](https://cdn.shopify.com/s/files/1/0236/7897/files/TDS_Luminy_LX175_Filabot.pdf), rev. 3, print of 13 October 2016, p. 1, reseller copy | Product specification | † Company data |
| 6 | Cargill, [US 6,114,495 A](https://patents.google.com/patent/US6114495A/en), 5 September 2000. Detailed description; reformation example at 260 °C | Deactivation, lactide removal, molar mass | US patent text |
| 7 | Cargill, [US 6,326,458 B1](https://patents.google.com/patent/US6326458B1/en), 4 December 2001. Description; Examples 7, 17 and 18; claim 10 | Lactide reactor, meso content, metals | US patent text |
| 8 | Panaligan et al. (2024), [plant feasibility study](https://cetjournal.it/cet/24/113/009.pdf), Chem. Eng. Trans. 113, doi 10.3303/CET24113009, section 3.1 | Route comparison | † No licence seen in the file |
| 9 | Cargill, [US 5,338,822 A](https://patents.google.com/patent/US5338822A/en), 16 August 1994. Melt-stability test | Equilibrium lactide | US patent text |
| 10 | Emirates Biotech, [press release](https://emiratesbiotech.com/emirates-biotech-selects-sulzer-technology-to-build-worlds-largest-polylactic-acid-production-facility/), 10 December 2024 | Licence scope | † Company page |
| 11 | Total Corbion PLA, [Luminy safety data sheet](https://cdn.shopify.com/s/files/1/0236/7897/files/luminy-pla-neat-resin_usa_en_17062020.pdf), 17 June 2020, sections 1, 2.3 and 7.1, reseller copy | Grade list, dust hazard | † Company data |
| 12 | Sulzer Chemtech, [US 9,637,587 B2](https://patents.google.com/patent/US9637587B2/en), 2 May 2017. Examples 1 and 2 | Lactide recycle, melting point | US patent text |
| 13 | [Study of D,L-lactide polymerisation with zirconium acetylacetonate](https://pmc.ncbi.nlm.nih.gov/articles/PMC7552909), ChemistryOpen (2020), doi 10.1002/open.202000101, abstract and results | Heat of polymerisation | † CC BY-NC-ND 4.0 |
| 14 | Benavides, P. T.; Lee, U.; Zarè-Mehrjerdi, O. (2020), [life cycle study of PLA and polyethylene](https://www.osti.gov/servlets/purl/1797915), J. Clean. Prod. 277, 124010, Table 1 | Energy total, orientation only | † CC BY-NC-ND 4.0 |
| 15 | Groot, W. J.; Borén, T. (2010), [life cycle study of lactide and PLA](https://corbion.com/-/media/corbion/files/pr-pdf-8-of-9/life-cycle-assessment-pla_569560.pdf), Int. J. Life Cycle Assess., section 3.1 | Size of the polymerisation step | † Publisher's copyright |

**Site data.** Capacities and status in the plant table come from the deployment file, which lists its own sources.

**Set aside, no values used.** The USLCI and ProBas listings named in the issue are leads, not data, and were not
opened. The Ullmann chapter was not opened either. No value comes from a licensed database.
