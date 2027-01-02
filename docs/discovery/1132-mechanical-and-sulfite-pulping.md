---
stage: design-brief/v1
issue: 1132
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
    document: 1132-mechanical-and-sulfite-pulping.md
    issue: 1132
    author: claude
  sha256: 8f8d147a7915a490942e2b99413b024d30ebeaad74b7e864941f75c242433e5e
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product table sets 1 air-dry tonne (900 kg dry). Evidence of commercial scale proposes
          280,000 ADt/a at 8,400 h/a, 33.3 ADt/h.
      feeds:
        state: present
        evidence: Wood balance takes 2,100 kg of dry spruce under bark. Chemicals lists sulfur dioxide
          (30 kg as sulfur), 16.75 kg of magnesium oxide, caustic soda, peroxide, oxygen, chelating agent
          and sulfuric acid.
      product_grade_state:
        state: present
        evidence: Product table sets bleached softwood sulfite pulp for paper, dried and baled at 90%
          solids. Brightness, strength and viscosity are OPEN.
      route:
        state: present
        evidence: Route choice selects acid magnesium bisulfite cooking at pH 1 to 2.5 in batch digesters,
          chlorine-free bleaching and magnesium and sulfur recovery. Thermomechanical pulp is the comparator.
      boundary:
        state: present
        evidence: Boundary and steps runs from debarking to baled pulp, with liquor burning, acid preparation
          and effluent treatment inside. Forestry, purchased chemicals and sludge disposal are outside.
      assumptions:
        state: present
        evidence: ASSUMED items include dry debarking, spruce basic density of 400 kg/m³, 1.4 kg COD per
          kg dissolved, 100% active chemicals and 80% boiler efficiency.
      comparison:
        state: present
        evidence: Contrast with kraft-pulp-1 sets 43.7% against 44% yield on chips, 11.0 against 11.6
          GJ of heat and 902 against 650 kWh on a common boundary.
      target:
        state: present
        evidence: 'The opening recommends modelling this pulp, and Open points closes by saying the data
          support a concept-level model. Thin: no diagram or stream table is named.'
    consistency:
      confirmed: true
      evidence: Recomputed the wood balance (+40 kg, 1.9%) and its sensitivity rows, liquor solids (932
        to 1,139 kg), sulfur balance (30.4 kg unexplained), sulfate load, cooking charge (182 kg sulfur,
        115 kg MgO), heat (10.99 GJ, 3,052 kWh), electricity (831, 902 and 928 kWh) and the thermomechanical
        balance (-13 kg). All agree. The sulfur gap is large but openly reported. Kraft yield, heat, power
        and export match that folder.
    sources:
      confirmed: false
      evidence: '[1] was read at the cited pages and supports the route table, Paskov output and effluent,
        wood, chemical and energy figures and the thermomechanical data. [3] supports about 90% and 94%
        magnesium recycling. [4] supports the 17.7% sulfur dioxide charge and the 12.1 to 20.7% span,
        but its pine density table is not legible in the copy read. [5] supports better than 95% recovery
        and the magnesium recovery factor. Mismatch: [1] gives two chlorine dioxide maxima for Paskov,
        not one. Not read: [2] FAOSTAT and [6] US limits (robots rules). In the library, kraft data match,
        but mechanical-pulp-1 now exists and the wood pulp market uses it, so mechanical pulp is no longer
        a gap there.'
    open:
    - 'Paskov bleaching: the brief says up to 4.2 kg/t of chlorine dioxide, while Table 4.2 of [1] gives
      4.2 kg/t (as active chlorine) for its near chlorine-free mode and 8.5 kg/t for its conventional
      mode. Needed: a corrected figure, and confirmation that a fully chlorine-free sequence still represents
      this market pulp.'
    - 'Sources not reachable or not legible: [2] FAOSTAT (robots rule) carries the 269,000 t check on
      Paskov, its move to dissolving pulp and the world and EU tonnages; [6] 40 CFR 430 subpart E (robots
      rule) the US limits; [4] the 458 to 460 kg/m³ pine density. Needed: a reading of these values, with
      [2] first because it supports the deployment claim.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Sulfur leaving in effluent, sludge and ash, to be measured at a magnesium mill.
    - Cooking acid composition, digester schedule, bleaching dose per stage and pulp quality limits.
    - Steam pressures, turbine output, support fuel and a market mill running today.
---
# Mechanical and sulfite pulping: bleached magnesium-sulfite market pulp

[Issue #1132](https://github.com/ChemE-as-Code/process-library/issues/1132) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3** · no process ID reserved · calculation maturity *not assessed*

**Recommendation: model bleached softwood market pulp from acid magnesium bisulfite cooking, with magnesium and sulfur
recovery.** One tonne takes about **2,100 kg of dry wood**, received under bark, and **30 kg of make-up sulfur**. The wood balance closes
to within 2%, sawdust included.
The sulfur balance does **not** close: 97% of the sulfur bought has no reported outlet. That is the main gap. Thermomechanical
pulp (TMP) stays a comparator here and needs its own entry.

**Check the market first.** The named reference mill ran this product in 2008 but has since moved to dissolving pulp, and the EU
reference document says no new sulfite mill had been built for decades [1, chapter 4, p. 369].

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* our
arithmetic, and **OPEN** what we could not source. "BREF" is the EU reference document for pulp, paper and board [1].

## Product

| Choice | Selected |
| --- | --- |
| Product | Bleached softwood sulfite pulp for paper, dried and baled |
| **Functional unit** | **1 air-dry tonne (ADt): 1,000 kg at 90% dry solids**, so 900 kg dry, at the mill gate |
| Wood | Spruce, debarked and chipped |
| Cooking | Acid magnesium bisulfite, in batch digesters |
| Bleaching | Totally chlorine-free (TCF): oxygen and peroxide |
| Brightness, strength, viscosity | **OPEN** |

## Route choice

| Route | Yield on wood | Decision |
| --- | ---: | --- |
| **Acid (bi)sulfite, magnesium, pH 1–2.5** [1, Table 4.1, p. 370] | 40–54% | **Selected** |
| Magnefite: magnesium bisulfite at pH 3–5 [1, Table 4.1, p. 370] | 50–65% | Variant. Same recovery loop. Two European mills, at Nymölla and Gratkorn [1, section 4.1.1.2, p. 371] |
| Calcium sulfite | Not compared | Rejected: the cooking chemicals cannot be recovered economically [1, section 4.1, p. 371] |
| **TMP** [1, Table 5.1, p. 487] | 93–97.5% | **Comparator** |
| Groundwood [1, Table 5.1, p. 487] | 95–98.5% | Not selected. Needs logs, not chips |
| Chemithermomechanical (CTMP) [1, Table 5.1, p. 487] | 90–94% | Not selected. The better start for a *market* mechanical pulp |

**Why sulfite, although mechanical pulp is the larger product.** In 2024 the world made 24.6 Mt of mechanical and semi-chemical
pulp (13% of wood pulp) and 2.9 Mt of sulfite pulp (1.6%) (*calculated* from [2]).

- **Clear product gate.** The BREF profiles a sulfite mill that sold its pulp [1, section 4.3.16, p. 447]. TMP is nearly always
  made inside a paper mill, which uses the refiner steam; only one mill sold it [1, section 5.1.4, p. 493].
- **New to the library.** The magnesium and sulfur loop is in no existing process. TMP is mostly refiners and a steam recovery unit.
- **Market size argues the other way.** If share is what counts, build CTMP or TMP first. That is a maintainer's choice.

## Evidence of commercial scale

**Biocel Paskov (Czechia), 2008.** The BREF gives 280,000 t/a of magnesium bisulfite market pulp, with 24,000 t/a of fodder yeast
and 87,000 t/a of lignosulfonate as by-products [1, section 4.3.16, p. 447].

- **The output is confirmed independently.** The mean of 737 ADt/d in 2008 [1, Table 4.21, p. 449] times 366 days is 269,700 t. FAOSTAT
  reports 269,000 t of bleached sulfite pulp for Czechia that year [2].
- **Acid cooking is our reading.** The BREF counts only two magnefite mills in Europe, and this is not one of them [1, section 4.1.1.2, p. 371].
- **The country has since left the product.** FAOSTAT shows the shift:

| Czechia, t/a [2] | 2008 | 2011 | 2012 | 2013 | 2014 | 2024 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sulfite paper pulp | 269,000 | 255,700 | 182,000 | 10,000 | 0 | 0 |
| Dissolving pulp | 0 | 55,000 | 100,000 | 230,000 | 260,000 | 270,000 |

Reading this as one mill changing product is our inference. FAOSTAT names no mills.

**Still made in 2024:** 1.62 Mt of sulfite pulp in the EU, of which 402,000 t in Germany and 281,000 t in Sweden [2]. The BREF
describes sulfite mills as mainly integrated with paper [1, section 4.1.3.5, p. 382].

Deployment can be recorded as **verified and commercial for 2008; a market mill running today is OPEN**. **Proposed size:** 280,000 ADt/a
at 8,400 h/a (hours ASSUMED), or 33.3 ADt/h.

## Boundary and steps

- **In:** wood, make-up sulfur dioxide and magnesium oxide, caustic soda, peroxide, oxygen if used, chelating agent, sulfuric acid,
  water and electricity.
- **Out:** baled pulp, surplus bark, sawdust, rejects, sludge and ash, treated effluent, flue gas.
- **Inside:** debarking and chipping, cooking, washing, screening, bleaching, drying, liquor evaporation, the recovery boiler, acid
  preparation and biological effluent treatment.
- **Outside:** forestry, making the purchased chemicals, sludge disposal, and the paper machine.
- **All spent liquor is burned** in the reference case. Paskov sold about 15% of it as lignosulfonate [1, p. 447]. That variant needs a
  co-product rule and loses the sulfur in the liquor sold.

| Step | Reference condition | Source |
| --- | --- | --- |
| 1. Wood handling | Dry debarking (ASSUMED), chipping | |
| 2. Cooking | pH 1–2.5, 125–155 °C. Kappa 12–15 before bleaching at the Czech mill | [1, Table 4.1, p. 370; Table 4.3, p. 382] |
| 3. Washing and screening | Multistage counter-current washing, pressure screens | [1, section 4.1.3.3, p. 379] |
| 4. Bleaching, first stage | Oxygen or oxygen–peroxide with caustic, 65–75 °C, 1–4 bar, 10–14% solids | [1, Table 4.16, p. 427] |
| 5. Acid wash | 50–70 °C, 3–5% solids, chelating agent | [1, Table 4.16, p. 427] |
| 6. Bleaching, last stage | Peroxide, 65–80 °C, 14–40% solids | [1, Table 4.16, p. 427] |
| 7. Drying and baling | To 90% solids | |
| 8. Evaporation | Weak liquor to 58–60% solids | [1, section 4.2.2.3, p. 392] |
| 9. Recovery boiler | Magnesium leaves as oxide dust, sulfur as sulfur dioxide | [1, section 4.1.4, p. 383] |
| 10. Acid preparation | Dust slaked to hydroxide, which absorbs the sulfur dioxide in venturi scrubbers. Fresh sulfur dioxide tops up the acid | [1, section 4.1.4, p. 383] |

**TCF is a simplification for market pulp.** The BREF says such mills may need one mild chlorine dioxide stage
[1, p. 428], and Paskov used up to 4.2 kg/t [1, Table 4.2, p. 380].

**The loop in four reactions**, after [3, p. 342–343]:

- Slaking: MgO + H₂O → Mg(OH)₂
- Absorption: Mg(OH)₂ + SO₂ → MgSO₃ + H₂O
- Acid making: MgSO₃ + H₂O + SO₂ → Mg(HSO₃)₂
- In the boiler, the liquor's magnesium and sulfur return as MgO and SO₂

## Wood balance

**Wood demand:** the BREF gives 1.8–2.1 t of dry wood per ADt [1, section 4.2.2.1, p. 391]. We take **2,100 kg**, the value for the
same three German mills that supply the chemical data below [1, Table 4.4, p. 390].

**Basis: wood received at the mill gate, dry and without bark.** The table lists wood as an input to the mill, so we read the 2,100 kg as
wood before chipping (ASSUMED; the table does not say, nor whether bark is excluded). Sawdust is then part of the 2,100 kg and must
appear as an outlet:

- Received under bark 2,100 kg − sawdust 40 kg = **2,060 kg of chips to cooking**.
- Yield: 900 / 2,100 = **42.9% on wood received**, or 900 / 2,060 = **43.7% on chips**.

| Dry, kg per ADt | Amount | Share of wood | Basis |
| --- | ---: | ---: | --- |
| **Wood in, received under bark** | **2,100** | 100% | [1, Table 4.4, p. 390] |
| Sawdust from wood handling, sold or burned outside the loop | 40 | 1.9% | Midpoint of 30–50 kg/t, one German mill, 1996 [1, Table 4.14, p. 418]. Taken as dry (ASSUMED) |
| Bleached pulp | 900 | 42.9% | Functional unit |
| Coarse and fine screen rejects | 31 | 1.5% | 23 + 8 kg/t, one German mill, 1996 [1, Table 4.14, p. 418]. Taken as dry (ASSUMED) |
| Dissolved in effluent | 39 | 1.9% | 54.9 kg COD at 1.4 kg COD per kg (ASSUMED) [1, Table 4.21, p. 449] |
| Burned with the spent liquor | 1,050 | 50% | "Around 50%" of incoming wood [1, section 4.2.2.3, p. 395] |
| **Total out** | **2,060** | 98.1% | |
| **Residual, in − out** | **+40** | **1.9%** | |

- **The liquor line is not fitted**, so the residual is a real test. It is a weak one, because "around 50%" is a round figure. The
  terms also come from different mills.
- **Second check on the liquor.** At Paskov, 87,000 t/a at 45–55% solids was about 15% of all thick liquor [1, p. 447]. That
  implies 930–1,140 kg of liquor solids per tonne of pulp (*calculated*). The figure includes cooking chemicals, and leaves out wood sugars
  already turned into yeast.
- **Fibre and fines loss** is not separate. Sludge is 24–29 kg/ADt at 90% solids [1, Table 4.4, p. 390], or 22–26 kg dry. It
  mixes lost fibre with sludge grown on the dissolved organics, so adding it would count some material twice.
- **Sawdust dryness is not given.** At 50% solids it would be 20 kg dry, and the residual +60 kg.
- **Bark** comes on top of the 2,100 kg: 90 kg/t, dryness not given [1, Table 4.14, p. 418].

**Wood volume**, on the same received basis: 2,100 kg / 400 kg/m³ = **5.25 m³ solid under bark**. Of this, 5.15 m³ becomes chips and
0.10 m³ sawdust. If the 2,100 kg were chips instead, the mill would receive 2,140 kg, or 5.35 m³. The basic density of 400 kg/m³ for spruce is ASSUMED: no openly
licensed *basic* density was found. For southern pine a public-domain report measured 458–460 kg/m³ [4, Table 1, p. 2], which would give 4.6 m³. The BREF warns that density
varies by ±15% within one species [1, section 5.2.2.1, p. 502].

## Chemicals

| Per ADt | Three German mills [1, Table 4.4, p. 390] | European range [1, Table 4.5, p. 392] | Used here |
| --- | ---: | ---: | ---: |
| Make-up sulfur dioxide, as sulfur | 28–32 kg | 20–40 kg, up to 90 | 30 kg, or 59.9 kg SO₂ |
| Make-up magnesium oxide | 9.5–24 kg | 15–25 kg | 16.75 kg |
| Caustic soda | 26–30 kg | 10–55 kg | 28 kg |
| Hydrogen peroxide | 21–26 kg | 10–40 kg | 23.5 kg |
| Chelating agent (DTPA) | 1.3–3 kg | 0–3 kg | 2.15 kg |
| Sulfuric acid | 4 kg | Not listed | 4 kg |
| Oxygen | Not listed | 0–15 kg | 7.5 kg |

"Used here" is the midpoint of the German range; for oxygen it is the midpoint of the European range (ASSUMED). The German table does not state
strengths, so all are read as 100% active (ASSUMED).

## Sulfur balance

| Sulfur, kg per ADt | Amount | Basis |
| --- | ---: | --- |
| In: make-up sulfur dioxide | 30.0 | [1, Table 4.4, p. 390] |
| In: sulfuric acid | 1.3 | 4 kg × 32.065 / 98.078 |
| In: wood | **OPEN** | |
| **Total in** | **31.3** | |
| Out: recovery boiler stack | 0.9 | 0.77–1.11 kg [1, Table 4.4, p. 390] |
| Out: effluent, sludge, ash, pulp, other vents | **OPEN** | Not reported |
| **Residual** | **30.4** | **97% of the sulfur in** |

**The balance does not close, and we have not forced it.** Air emissions cannot explain the gap. The older US factors, 4.5 kg SO₂ from the
recovery system and 6 kg from uncontrolled washers and screens per unbleached tonne [5, Table 10.2-8, p. 10.2-16], add up to only 5.3 kg of sulfur.

**Most likely outlet: sulfate and sulfonates in the effluent** (our inference).

- The unexplained 30.4 kg of sulfur equals 91.1 kg of sulfate. Dissolved in the **waste water discharged** by the same three German mills,
  43.5–65 m³ [1, Table 4.4, p. 390], it would mean **1.4–2.1 g/L** (*calculated*).
- At Paskov's discharge of 33–39 m³ [1, p. 447] the same load would mean 2.3–2.8 g/L. That mixes mills: Paskov's own sulfur use is not reported.
- **This can be tested.** Paskov measured sulfate in its effluent every day [1, p. 447]. The BREF does not print the values.
- **Magnesium alone cannot carry it.** As sulfate, the make-up magnesium binds 13.3 kg of sulfur, and the caustic soda binds another
  11.2 kg. Together that is 24.5 of 30.4 kg at the doses used. At the top of both dose ranges it is 31.1 kg.

### How much circulates

No open plant value for the cooking acid was found. As an **analogy**, US Forest Service pilot cooks of pine used 17.7% sulfur dioxide on dry
wood, with single cooks at 12.1–20.7% [4, Table 2, p. 3]. That liquor held equal parts of free and combined sulfur dioxide
[4, p. 2]. It is a bisulfite liquor, so an acid cook would need less magnesium for the same sulfur.

| Per ADt | Charged | Make-up | Make-up / charge |
| --- | ---: | ---: | ---: |
| Sulfur dioxide, as sulfur | 182 kg (125–213) | 30 kg | 16% (14–24%) |
| Magnesium oxide | 115 kg (78–134) | 16.75 kg | 15% (12–21%) |

Arithmetic, on the chips cooked: 2,060 × 0.177 = 365 kg SO₂. Half of it is combined, one mole per mole of magnesium:
182 / 64.064 × 40.304 = 115 kg MgO.

- **Magnesium is plausible.** A supplier reports about 90% recycling in the industry and 94% at one mill [3, p. 343 and 347].
- **Sulfur looks too high.** US EPA says absorption systems recover more than 95% of the sulfur [5, p. 10.2-14]. A 5% loss from this
  loop would be 9 kg, not 30 kg.
- **These figures need not conflict.** EPA describes the scrubbers only. Sulfur can also leave earlier, with washed pulp and
  condensates. The BREF's 97–98% is a recovery of *liquor* [1, section 4.1.4, p. 383], not of sulfur.

## Energy

| Per ADt | Steam heat, GJ | Electricity, kWh |
| --- | ---: | ---: |
| Wood handling | 0.19 | 14 |
| Cooking | 2.31 | 129 |
| Bleaching | 1.46 | 248 |
| Evaporation | 3.84 | 42 |
| Recovery boiler and flue-gas cleaning | 0.29 | 286 |
| Miscellaneous | – | 12 |
| **Subtotal, wet pulp** [1, Table 4.7, p. 394] | **8.09** | **731** |
| Pulp drying, 2.8–3 GJ [same table, remark] | 2.90 | 100 |
| **Partial subtotal, dried pulp** | **10.99** | **831** |

- **Heat fits** the indicative 2,900–3,200 kWh/ADt for sulfite market pulp [1, Table 4.32, p. 484]: ours is 3,052 kWh.
- **831 kWh is not the whole mill.** The reference mill gave no electricity figure for four steps. For three of them the BREF states normal
  values in the remarks of the same table [1, Table 4.7, p. 394]:

| Step without mill data | Normal range, kWh/ADt | Midpoint |
| --- | ---: | ---: |
| Washing and screening | 45–55 | 50 |
| Bleached pulp screening | 30–40 | 35 |
| Effluent treatment | 9–15 | 12 |
| **Added** | **84–110** | **97** |
| Making bleaching chemicals on site | Not given | **OPEN** |
| **Whole-gate estimate: 831 + added, without the open step** | **915–941** | **928** |

- **The whole-gate estimate is high.** It exceeds the indicative 500–800 kWh/ADt for sulfite market pulp [1, Table 4.32, p. 484], which covers
  the mill from wood yard to dryer with waste water treatment. It is 5% above a second mill that reported 880 kWh with drying, water
  treatment and bleaching chemicals [1, Table 4.8, p. 395]. The BREF expects newer mills to use less [1, p. 393].
- **The liquor nearly covers the heat.** Take the mean of 1,036 kg of liquor solids from the Paskov check, 59% solids and 7,000 kJ/kg of
  thick liquor [1, section 4.2.2.5, p. 410]. That gives 12.3 GJ of fuel, or 9.8 GJ of steam at 80% boiler efficiency (ASSUMED): 89% of the demand.
  The BREF says such mills are around 90% self-sufficient [1, p. 395].
- **OPEN:** own power generation, bark firing, support fuel and steam pressures. Turbine output would come on top of the heat above.

## Water and emissions

| Per ADt | Value | Source |
| --- | ---: | --- |
| Fresh water, three German mills | 43.5–65 m³ | [1, Table 4.4, p. 390] |
| Waste water discharged, same mills | 43.5–65 m³. Listed separately, with the same range as fresh water | [1, Table 4.4, p. 390] |
| Effluent, Paskov | 33–39 m³ normally; 44.3 m³ as the 2008 mean, with a three-week stop | [1, p. 447 and Table 4.21, p. 449] |
| COD before / after treatment, Paskov | 54.9 / 10 kg | [1, Table 4.21, p. 449] |
| BOD₅ after treatment, Paskov | 0.24 kg | [1, Table 4.21, p. 449] |
| Suspended solids after treatment, Paskov | 0.66 kg | [1, Table 4.21, p. 449] |
| COD after treatment, German mills | 21–25.5 kg | [1, Table 4.4, p. 390] |
| Nitrogen oxides, recovery boiler | 0.96–1.9 kg | [1, Table 4.4, p. 390] |
| Sulfur dioxide, recovery boiler | 1.5–2.2 kg | *Calculated* from 0.77–1.11 kg of sulfur |

**US limits for comparison:** 30-day averages for papergrade sulfite mills with acid liquor, blow-pit washing and surface condensers are 16.8 kg BOD₅ and
23.65 kg suspended solids per tonne of product [6, § 430.52]. They are legal ceilings, not measurements.

## TMP as comparator

| Per ADt | Value | Source |
| --- | ---: | --- |
| Wood, solid volume | 2.3–2.8 m³ | [1, section 5.2.2.1, p. 502] |
| Chips, dry, at 95% yield (ASSUMED) | 947 kg | 900 / 0.95 |
| Refining, over all grades | 1,800–3,600 kWh per *oven-dry* tonne, ±10% | [1, Table 5.10, p. 516] |
| Pulp mill, for newsprint, no drying or effluent treatment | 2,350 kWh, of which refining 2,110 | [1, Table 5.13, p. 517] |
| Effluent treatment, whole site with paper | 39 kWh per tonne of paper | [1, Table 5.13, p. 517] |
| Steam recovered from the refiners | 1.5 GJ (Sweden) or 3.45 GJ (Finland) | [1, Table 5.14, p. 518] |
| Peroxide / dithionite, for bleached grades | 0–50 / 0–12 kg | [1, Table 5.9, p. 515] |
| COD before treatment | 50–80 kg | [1, Table 5.5, p. 504] |
| COD after treatment, mills with paper | 2.5–7.2 kg | [1, Table 5.6, p. 505] |

**Wood balance, from chips:** 947 in; out 900 pulp, 14 rejects (1.5% [1, section 5.2.2.5, p. 513]) and 46 dissolved (65 kg COD at 1.4, ASSUMED). The residual is
**−13 kg, or −1.4%**. With the same 1.9% sawdust loss as above (ASSUMED), the mill receives 965 kg under bark. At 400 kg/m³ that is
2.4 m³, inside the BREF range.

## Contrast with `kraft-pulp-1`

The kraft values are that folder's own concept figures, read from its `process/design-basis.yaml` and `DESIGN.md`. Many are ASSUMED there.

| Per ADt | **Sulfite, this brief** | `kraft-pulp-1` | TMP |
| --- | ---: | ---: | ---: |
| Dry wood received, under bark | 2,100 kg | Not covered: starts from chips | 965 kg |
| Dry chips to pulping | 2,060 kg | 2,045 kg | 947 kg |
| Yield on chips | 43.7% | 44% | About 95% |
| Process heat | 11.0 GJ | 11.6 GJ | Net source of steam, before drying |
| Electricity, as reported | 831 kWh, **partial subtotal** | 650 kWh, without wood room and effluent treatment | 2,350 kWh, without drying and effluent treatment |
| **Electricity used, whole gate** | **928 kWh, estimate** (915–941), without making bleaching chemicals | **OPEN** in the folder; 600–800 kWh in the BREF [1, section 3.2.2.3, p. 215] | **OPEN** for dried pulp |
| Electricity across the gate | **OPEN**: own generation unknown | 263 kWh exported, before wood room and effluent treatment | Purchased |
| Energy carrier | Spent liquor | Black liquor | Purchased electricity |
| Recovery loop | Magnesium and sulfur, in the flue gas | Sodium and sulfur, in a smelt, with a lime kiln | None |
| Loop make-up of sulfur | 30 kg | 0.7 kg, as 3.3 kg of sodium sulfate | None |
| Bleaching | Peroxide 23.5 kg, no chlorine | Chlorine dioxide 10 kg, peroxide 3 kg | Peroxide or dithionite, lignin kept |

- **Wood demand is not what separates the two chemical pulps.** Make-up chemicals are: this loop buys about 40 times more sulfur.
- **Properties:** sulfite pulp is generally weaker than kraft pulp [1, chapter 4, p. 369], but starts brighter and needs fewer bleaching
  stages [1, section 4.1.2, p. 377]. TMP keeps its lignin, so it
  tends to yellow [1, chapter 5, p. 487], and paper made from it may need kraft pulp as reinforcement [1, section 5.2.2.7, p. 516].
- **Do not compare 831 with 650 kWh.** `kraft-pulp-1` starts from chips and leaves effluent treatment outside; this boundary starts from
  logs and includes treatment. On the kraft folder's boundary, sulfite needs 831 − 14 (wood room) + 50 + 35 (washing and screening) =
  **902 kWh against 650 kWh**, about 39% more (*calculated*). For the whole gate it is 928 kWh against the BREF's 600–800 kWh.
- **Use is not exchange.** These figures are gross use inside the mill. The 263 kWh is what kraft has left after its own 913 kWh of
  generation. No matching sulfite figure exists here.

## Sensitivity

| Case | Wood residual, kg | Other result |
| --- | ---: | --- |
| **Reference** | **+40 (1.9%)** | Yield 42.9% on wood received |
| Wood received 1,800 kg/ADt | −110 (−6.1%) | Yield 50% on wood received; 4.5 m³ |
| 2,100 kg read as chips, so 2,140 kg received | +60 (2.8%) | 5.35 m³ of wood |
| Sawdust 30 / 50 kg | +50 (2.4%) / +30 (1.4%) | Chips 2,070 / 2,050 kg |
| Sawdust at 50% solids | +60 (2.8%) | Chips 2,080 kg |
| Liquor takes 45% of the wood | +145 (6.9%) | |
| Liquor takes 55% of the wood | −65 (−3.1%) | |
| 1.2 kg COD per kg | +33 (1.6%) | 46 kg dissolved |
| 1.9 kg COD per kg | +50 (2.4%) | 29 kg dissolved |
| Rejects at 50% solids | +55 (2.6%) | |
| Make-up sulfur 28 / 32 kg | – | Sulfur residual 28.4 / 32.4 kg |
| Spruce density 380 / 420 kg/m³ | – | 5.5 / 5.0 m³ of wood |

With 50% of the wood in the liquor, the balance closes exactly at 2,020 kg of wood received, inside the BREF range. **No sulfur case comes near closing.**

## Hazards

**Not assessed.** Points to study:

- **Sulfur dioxide** is stored as a liquid, and the BREF calls it a risk of serious harm. It names a threshold of 200 t
  under the former Directive 96/82/EC [1, section 4.1.6, p. 387]. The proposed mill uses 2.0 t/h, so 200 t is about 100 hours of supply. Current law must be checked.
- **Scrubber cleaning** raises sulfur dioxide emissions. One mill cleans for about 12 to 18 hours, once or twice a month
  [1, section 4.3.21, p. 476].
- **Hydrogen peroxide and oxygen** in bleaching, and wood dust, also need study.

## Library links

Checked on 30 December 2026.

| Entry | Relation |
| --- | --- |
| `kraft-pulp-1` | Shares wood, washing, drying and boiler steps. **Not changed here** |
| [Dissolving wood pulp, #898](898-dissolving-wood-pulp.md) | Chose prehydrolysis kraft and compares it with acid sulfite. A sulfite entry could later serve both grades |
| `pulp-mechanical` in `lci/open/pulp-paper.yaml` | Its assumed 95% yield and 2.6 kWh/kg lie inside the TMP ranges above. It leaves out bleaching |
| `markets/wood-pulp.yaml` | Lists sulfite and mechanical pulp as gaps. This brief would fill the sulfite one |
| `hydrogen-peroxide-1`, `chlor-alkali-1`, `sulfuric-acid-1`, `asu-1` | Supply bleaching chemicals and oxygen |
| `sulfur-dioxide-liquid-from-sulfur-burning`, `magnesium-oxide-magnesite-calcination` in `lci/open` | Can supply the make-up. See also [magnesium compounds, #1074](1074-magnesium-compounds.md) |
| [Lignin recovery, #1066](1066-lignin-recovery.md) | Covers lignosulfonate, the by-product variant |
| [Recycled-fibre pulping, #1115](1115-recycled-fibre-pulping-deinking.md), `utility-wwtp` | No overlap; possible effluent treatment |

## Open points

1. **Sulfur in the effluent, sludge and ash.** One year of effluent sulfate from any magnesium mill would settle most of it.
2. **A running market mill**, with its capacity and pulp quality.
3. **Composition and amount of cooking acid**, digester schedule and gas relief for an acid magnesium cook.
4. **Matched wood, pulp and by-product data from one mill.** This brief mixes several mills.
5. Bleaching doses per stage, and whether a chlorine dioxide stage is needed.
6. Steam pressures, turbine output, bark and support fuel, and the electricity for making bleaching chemicals.
7. Basic density of the spruce used, from an open source.
8. For a TMP or CTMP entry: refiner motor load over time, freeness, and the share of steam a dryer can use.

**One lead needs a maintainer's decision.** Sylvamo publishes yearly environmental statements for its Nymölla magnefite mill. They hold wood, pulp, power
and emission figures for the same year, which would answer point 4 in part. They are marked "all rights reserved", so **no value was used**.

**Keep P3.** The data support a concept-level model. Points 1 and 3 limit anything more detailed.

## Source register

Read on 30 December 2026, in the parts cited. Only facts were taken, restated in our own words. No text, table or figure is copied.
Page numbers are the printed ones.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Suhr et al., *Best Available Techniques (BAT) Reference Document for the Production of Pulp, Paper and Board*, JRC, EUR 27235 EN (2015), [doi:10.2791/370629](https://doi.org/10.2791/370629) ([copy at INERIS](https://aida.ineris.fr/sites/aida/files/documents-bref/PP_revised_BREF_2015.pdf)). Sulfite data mostly from 2008; TMP energy from 1997 | Yields, doses, energy, water, emissions | Free re-use with acknowledgement, Commission Decision 2011/833/EU, except third-party parts |
| 2 | FAO, *FAOSTAT Forestry Production and Trade*, [bulk file](https://bulks-faostat.fao.org/production/Forestry_E_All_Data_(Normalized).zip), element Production. Items 1661 (sulfite, bleached, to 2016), 1686 (sulfite, from 2017), 1685 (mechanical and semi-chemical), 1667 (dissolving), 1875 (wood pulp). Several values are FAO estimates, among them the 2024 world and Swedish sulfite figures | Tonnages | CC BY 4.0 |
| 3 | Larissegger, Feichtenhofer and Flachberger, "Produktportfolio RHI Magnesita – Erweiterung durch MgO-basierte Produkte im Bereich Pulp & Paper", *Berg- und Hüttenmännische Monatshefte* 164 (2019) 341–348, [doi:10.1007/s00501-019-00891-0](https://doi.org/10.1007/s00501-019-00891-0). Written with the magnesia supplier | Loop chemistry, magnesium recycling | CC BY 4.0 |
| 4 | Keller and Fahey, *Magnesium Bisulfite Pulping and Papermaking with Southern Pine*, USDA Forest Service Research Paper FPL 78 (1967), [govinfo](https://www.govinfo.gov/content/pkg/GOVPUB-A13-PURL-gpo176110/pdf/GOVPUB-A13-PURL-gpo176110.pdf). Pilot scale | Cooking charge, pine density | US government work, public domain in the US |
| 5 | US EPA, *AP-42*, section [10.2 Chemical Wood Pulping](https://www.epa.gov/sites/default/files/2020-10/documents/c10s02.pdf) (1990, reformatted 1995) | Older US sulfur emissions | US government work, public domain in the US |
| 6 | [40 CFR part 430, subpart E](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-430/subpart-E), as of 1 December 2026 | US effluent limits | US government work, public domain in the US |
| 7 | Bell et al., `chemicals` 1.5.2, `elements.periodic_table` ([documentation](https://chemicals.readthedocs.io/chemicals.elements.html)) | Atomic masses in all molar conversions | MIT |

**Set aside, no values used:**

- Sylvamo, Nymölla Mill environmental statements 2022–2025: all rights reserved.
- Kvarnlöf and Germgård, *BioResources* 10(3) (2015) 3934–3947, with laboratory acid and bisulfite cooks of spruce: no open licence found.
- The ProBas, BAFU, LC-Inventories.ch and ecoinvent entries named on the issue: discovery leads only. None was opened.
- The two Ullmann articles named on the issue: not read for this brief.
