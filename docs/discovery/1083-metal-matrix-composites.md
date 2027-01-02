---
stage: design-brief/v1
issue: 1083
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
    document: 1083-metal-matrix-composites.md
    issue: 1083
    author: claude
  sha256: f9a36a72cf2720a4558fc518ad5d153fddb3d999f932f13b59e67520c92508bb
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and boundary gives 1 t of accepted composite foundry ingot at the plant gate
          as the functional unit and 16,000 t/a over ASSUMED 8,000 h/a, or 2.0 t/h, from the 1992 Dubuc
          Works capacity.
      feeds:
        state: present
        evidence: 'Balance table per tonne: fresh feed of 784.6 kg of alloy metal and 234.2 kg of SiC,
          broken down into 688.5 Al, 78.5 Si, 7.8 Fe, 5.1 Mn and 4.7 Mg, plus argon of about 1 kg.'
      product_grade_state:
        state: present
        evidence: Foundry ingot of an alloy with 10.0 Si, 1.0 Fe, 0.65 Mn, 0.60 Mg and balance Al carrying
          20 vol% (23.17 wt%) SiC particles, taken from the midpoints of a commercial grade's ranges;
          particle size 10-20 um is ASSUMED and the grade's real size is OPEN.
      route:
        state: present
        evidence: Routes table selects stir casting under vacuum in an induction-heated vessel over pressure
          infiltration of a preform and powder metallurgy, because it is the only one with a sourced plant
          capacity, batch size and batch time.
      boundary:
        state: present
        evidence: 'Inside: drying the SiC, melting and alloying, gas treatment, adding and mixing SiC,
          ingot casting, inspection and return of rejected ingot; metal and SiC manufacture, SiC grinding
          and sizing, and all customer-side remelting and shaping are outside.'
      assumptions:
        state: present
        evidence: 'The balance is closed by ASSUMED losses: 4% rejects all returned, 2% metal loss and
          1% SiC loss in the vessel, lost metal of matrix composition, volumes adding without voids, a
          718 C melt and beta SiC standing for the alpha form.'
      comparison:
        state: present
        evidence: The calculated composite density of 2.788 g/cm3 is set against the 2.71 the die-casting
          standard lists for the same grade, a 2.8% gap, and the 333 kWh theoretical melting heat against
          370 kWh at 90% induction efficiency and about 2.5 kWh/kg for ordinary secondary ingot casting.
      target:
        state: present
        evidence: 'Recommended next step names one producer batch record with weights in and out, dross,
          rejects, cycle time and electricity. Thin: a record to obtain. A concept model on the assumed
          losses is the fallback.'
    consistency:
      confirmed: true
      evidence: Recomputed the element densities from the molar data (2.70, 2.33, 7.87, 7.47, 1.74), the
        matrix at 2.677, the composite at 2.788 and the SiC fraction at 23.17 wt%; the balance (768.3/0.96
        = 800.3, /0.98 = 816.6 and 231.7/0.96 = 241.4, /0.99 = 243.8, with 16.3 + 2.4 of loss and 41.7
        of returns) closes in both columns; the NASA-based heat rows (1.137, 2.406, 0.628, 0.688, 1.174
        and 0.708 MJ/kg) sum to 1,199 MJ = 333 kWh; the liquid extrapolations for Si, Fe and Mn reproduce
        exactly, as do the 147 MJ solid-silicon case, the +/-5.5 MJ heat-capacity case, the 29,466 mol
        basis with -34 and +23 to +52 MJ of mixing, the carbide illustration (2.08 Al, 2.77 Al4C3, 1.62
        Si), the 12.7 kg oxygen bound, the batch count 2,625 at 3.0 h, both loss sensitivities (776 and
        838 kg) and the 11,000 and 3,750 t/a library draws.
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: [1] the F3N.20S ranges, 20 vol% SiC, 2.71 density and Dubuc Works;
        [2] 16,000 t/a in 1992 and 27,000 in 2005; [4] 30-63% and thousands of parts a week; [5, 6] the
        powder route and 15 vol% grade; [7] 10-20 µm; [8] the SiC density and exposure limits; [9] the
        five molar volumes; [14] 96% yield, 1-8% melt loss, induction above 90% and 2.5 kWh/kg; [15] the
        recycling abstract; [17] the wet scrap hazard; [20] -1,154 J/mol. Not read: [3, 10, 11, 12, 13]
        (host rate limit), [16] (page shell without the data; its manual''s host not reachable), [18]
        (robots rule), [19] (abstract page only). No mismatch found.'
    open:
    - 'Sources that could not be read: [3] the vacuum stir-casting description with the 6.35 t batch,
      1-5 torr and 60-75 min addition, [11] the 8.5 and 9.5 wt% silicon limits, [10] mixing temperature,
      SiC drying and argon, [12] scrap treatment and [13] pre-oxidation (all host rate limit); [16] the
      enthalpy records behind the 1,199 MJ heat (page without the data); [18] the fibre classification
      (robots rule); [19] the measured silicon alloys (abstract page only). [3] and [11] carry the selected
      process conditions. Needed: readable copies of the five patents and the data records.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A measured yield, reject rate, dross mass and SiC loss from one plant over one period, in place
      of the assumed 4/2/1 per cent.
    - Metered electricity for melting, stirring, vacuum and holding, the full batch cycle and vessel count,
      and argon per batch with a treatment that avoids SF6 (LCI and sizing work).
    - SiC particle size, purity and fibre content with the milling and sizing step that supplies them,
      which the brief says should be defined before a model.
---
# Metal matrix composites: stir-cast aluminium with silicon carbide particles

**Unreviewed discovery brief for [#1083](https://github.com/ChemE-as-Code/process-library/issues/1083) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model one tonne of foundry ingot made of an aluminium alloy with 10% silicon and 20 vol% silicon carbide (SiC) particles, mixed under vacuum in an induction-heated vessel.** The composition is that of a commercial grade, Duralcan F3N.20S [1]. It was made at Alcan's Dubuc Works in Quebec, which had 16,000 t/a of composite capacity in 1992 [2].

Numbers in brackets point to the [source register](#source-register). Patent locations are column:line. **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data.

**Main results, per tonne of accepted ingot:**

- **Feeds:** 785 kg of alloy metal and 234 kg of SiC (*calculated*, with ASSUMED losses).
- **Heat:** 1.20 GJ in theory to melt the metal and heat the SiC (*calculated*).
- **Gaps:** no open source gives this plant's yield, reject rate, dross or measured energy. Whether the grade is still made is also OPEN.

## Routes and evidence of scale

| Route | Named producer | Scale | Decision |
| --- | --- | --- | --- |
| **Stir casting under vacuum** | Alcan, later Rio Tinto Alcan, Dubuc Works, Chicoutimi [1, p. 3-12] | 16,000 t/a composite capacity in 1992 [2, Table 1.5]. A 14,000 lb (6.35 t) batch is described [3, 7:26–33] | **Selected** |
| Pressure infiltration of a SiC preform | CPS Technologies, Norton, Massachusetts [4, p. 1] | Thousands of parts per week [4, p. 2]. Tonnage **OPEN** | Not selected: makes net-shape parts, with 30–63 vol% reinforcement [4, p. 1] |
| Powder metallurgy: mechanical alloying, then hot isostatic pressing | Materion Aerospace Metal Composites, Farnborough, UK [5, pp. 1–2] | Commercial grade with 15 vol% SiC sold as billet, forgings and extrusions [6]. Tonnage **OPEN** | Not selected: needs alloy powder, with no open plant data |

**Why stir casting.** It is the only route here with a sourced plant capacity, batch size and batch time. Its product is a plain ingot, so the boundary is simple.

**The capacity is historical.** In 2005 the site listed 27,000 t/a, but 23,000 t/a of that was a line for busbar. The other 4,000 t/a was a casting pit shared by lithium alloys, automotive products and composites [2, Table 1.5]. A 2015 die-casting standard still names the site as the producer [1, p. 3-12]. Later production is **OPEN**.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1 t of accepted composite foundry ingot at the plant gate | Proposed |
| Matrix, wt% | 10.0 Si, 1.0 Fe, 0.65 Mn, 0.60 Mg, balance (87.75) Al | Midpoints of the F3N.20S ranges [1, p. 3-13]. Impurities left out |
| Reinforcement | 20 vol% SiC particles, not fibres or whiskers | [1, p. 3-13] |
| Particle size | 10–20 µm | **ASSUMED** from a lecture on a similar alloy [7, slides 13–15]. The size used in F3N.20S is **OPEN** |
| Capacity | 16,000 t/a over 8,000 h/a, or 2.0 t/h | Capacity from [2]; hours **ASSUMED** |

**Inside:** drying the SiC, melting and alloying, gas treatment, adding and mixing the SiC, ingot casting, inspection, and return of rejected ingot.

**Outside:** making the metals and SiC, grinding and sizing the SiC, remelting at the customer's foundry, shaped casting, heat treatment and machining.

### From volume to mass fraction

The density of SiC is 3.23 g/cm³ [8]. Those of the metals are molar mass divided by molar volume, both from one US Geological Survey table [9, pp. 5–9]:

| At 25 °C | Al | Si | Fe | Mn | Mg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Molar mass, g/mol | 26.982 | 28.086 | 55.847 | 54.938 | 24.305 |
| Molar volume, cm³/mol | 9.999 | 12.056 | 7.092 | 7.354 | 13.996 |
| **Density, g/cm³** (*calculated*) | **2.70** | **2.33** | **7.87** | **7.47** | **1.74** |

Volumes are ASSUMED to add without voids.

- Matrix: 100 / (87.75/2.70 + 10/2.33 + 1/7.87 + 0.65/7.47 + 0.60/1.74) = **2.677**
- Composite: 0.20 × 3.23 + 0.80 × 2.677 = 0.646 + 2.142 = **2.788**
- SiC mass fraction: 0.646 / 2.788 = **23.17 wt%**

**Check:** the standard lists 2.71 for this grade [1, p. 3-14], 2.8% below our value. With that density the SiC fraction would be 0.646 / 2.71 = 23.8 wt%. Voids or rounded data could explain the gap. The cause is OPEN.

## Process steps

| Step | Conditions | Source |
| --- | --- | --- |
| 1. Dry the SiC | 200 °C | Laboratory example [10, 7:5–6] |
| 2. Melt and alloy | Induction furnace inside a vacuum vessel; melt is also degassed | [3, 6:12–13] |
| 3. Evacuate | 1–5 torr. Staying above 0.1–1 torr limits magnesium loss | [3, 6:37] |
| 4. Add SiC | Impeller at 400–500 rpm; 60–75 min for a 6.35 t batch | [3, 6:56 and 7:26–30] |
| 5. Mix | Up to about 60 min more | [3, 7:30–31] |
| 6. Cast | Vent the vessel, then cast ingot | [3, 7:31–33] |

**Melt temperature: 718 °C (1,325 °F), ASSUMED for the model.**

**Batches.** At an ASSUMED 96% accepted yield, a batch gives 6.35 × 0.96 = 6.10 t. The plant then needs 2,625 batches a year, one every 3.0 h (*calculated*). Adding and mixing SiC alone take up to 2.25 h. One vessel leaves only 0.8 h for everything else, so the number of vessels is OPEN.

## Wetting and the carbide reaction

Molten aluminium attacks SiC: 4 Al + 3 SiC → Al₄C₃ + 3 Si. The carbide makes the remelted composite less fluid and harms its properties [11, 5:13–18; 12, 3:53–58]. Two limits control it.

| Limit | Value | Source |
| --- | --- | --- |
| Silicon in the matrix | Above about 8.5 wt% the carbide is much reduced; above about 9.5 wt% none forms | [11, 5:13–18] |
| Same alloy type with 7 wt% Si | Acceptable for about 1 h near 718 °C, but not for 24 h at 788 °C (1,450 °F) | [11, 4:52–64] |
| Temperature when treating returns with 7 wt% Si | No more than 750 °C | [12, 3:53–56] |
| SiC content | Above about 35 vol% the melt is too viscous to cast | [11, 4:26–28] |

**The selected matrix has 10 wt% Si, so it meets the 9.5 wt% limit.** That margin matters because customers remelt the ingot and may hold it for up to 24 hours [11, 2:8–12]. Both silicon limits are findings in the producer's own patent.

**Wetting.** An early patent gives 680–725 °C as the best mixing range. Hotter melt wets SiC faster but oxidises faster too [10, 4:3–5 and 4:59]. Vacuum and high shear remove the gas film around the particles [3, 2:28–40].

**Pre-oxidising the SiC is not in the base case.** Roasting in air at 800–1,300 °C forms a protective silica layer [13, 4:49–53]. It helps most in low-silicon alloys [13, 10:29–32].

**Size of the effect** (*calculated*): if 1% of the SiC in a tonne of ingot reacted (2.32 kg), it would use 2.08 kg of Al and form 2.77 kg of Al₄C₃ and 1.62 kg of Si. This is an illustration, not a prediction.

## Balance per tonne of accepted ingot

**No plant balance was found.** These ASSUMED values close the case:

- **Rejects: 4% of cast ingot**, all returned to the mixing vessel. This matches the 96% typical yield of ordinary secondary aluminium casting [14, p. 77]. It is not composite data.
- **Metal loss: 2% of the metal in the vessel.** The range for ordinary aluminium melting is 1–8% [14, p. 73].
- **SiC loss: 1% of the SiC in the vessel.** No source.
- Lost metal has the matrix composition.

| Flow, kg | Metal | SiC | Total |
| --- | ---: | ---: | ---: |
| Fresh feed | 784.6 | 234.2 | 1,018.8 |
| Returned rejects | 32.0 | 9.7 | 41.7 |
| **Into the vessel** | **816.6** | **243.8** | **1,060.4** |
| To dross and dust | 16.3 | 2.4 | 18.8 |
| Rejected ingot | 32.0 | 9.7 | 41.7 |
| **Accepted ingot** | **768.3** | **231.7** | **1,000.0** |

Totals may differ by 0.1 because of rounding.

**Arithmetic.** Metal: 768.3 / 0.96 = 800.3 cast; 800.3 / 0.98 = 816.6 into the vessel. SiC: 231.7 / 0.96 = 241.4 cast; 241.4 / 0.99 = 243.8 into the vessel.

| Fresh metal, kg | Al | Si | Fe | Mn | Mg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pure-element equivalent | 688.5 | 78.5 | 7.8 | 5.1 | 4.7 |

The form of the iron and manganese additions (master alloy or other) is OPEN.

**Open residuals.** The two balances close only because the losses are assumed. They leave out:

- **Oxygen in the dross.** If all the lost aluminium (14.3 kg) became Al₂O₃, it would take up 12.7 kg of oxygen (*calculated* upper bound). The real dross mass is OPEN.
- **Extra magnesium loss** by evaporation and oxidation.
- **Transfer between metal and SiC** through the carbide reaction.
- **Metal and SiC left in the vessel** between batches.

**Sensitivity.** Metal loss of 1% or 8% changes fresh metal to 776 or 838 kg. If no rejects were returned, fresh feed would be 817 kg of metal and 244 kg of SiC.

**Process gas.** Plant use is OPEN. A laboratory batch of 2.06 kg of metal took 100 cm³/min of argon for 15 min [10, 7:15–25]. Scaled by mass this is about 0.6 m³, or 1 kg, per tonne of ingot (*calculated*, gas at 0 °C and 1 atm ASSUMED). It does not cover purging a large vessel.

## Reinforced scrap

| Scrap | Destination | Evidence |
| --- | --- | --- |
| Rejected ingot in the plant | Back to the mixing vessel | Shown for wrought composite scrap [15, abstract]. **ASSUMED** to work for this foundry grade |
| Gates and risers from customers | Gas treatment, then reuse as composite | Confirmed at commercial foundries [15, abstract]. Outside the boundary |
| Scrap no longer fit for reuse | Rotary salt furnace, which separates the SiC from the metal | Large trials reported [15, abstract]. Recovery and salt use **OPEN** |

**Customer returns are large.** Permanent-mould casting may lose 40–70% of the incoming metal, much of it as gates and risers [12, 4:20–25]. Keep this loss out of the ingot plant's balance.

**Avoid copying the patent's gas.** Its example treats 300 kg with argon containing 15% SF₆, at 6 L/min for 10 min [12, 5:22–35]. That is 30 L of SF₆ per tonne treated (*calculated*). SF₆ is a strong greenhouse gas. The patent also allows chlorine, which is toxic. A present-day treatment is OPEN.

## Energy

**Theoretical heat, 25 °C to 718 °C (298.15 K to 991.483 K)** (*calculated* from NASA enthalpy equations [16]):

| Material in the vessel | kg | kJ/mol | g/mol | MJ/kg | MJ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Aluminium, liquid | 716.6 | 30.683 | 26.982 | 1.137 | 815 |
| Silicon, liquid below its melting point | 81.7 | 67.565 | 28.086 | 2.406 | 196 |
| Iron, liquid below its melting point | 8.2 | 35.068 | 55.845 | 0.628 | 5 |
| Manganese, liquid below its melting point | 5.3 | 37.822 | 54.938 | 0.688 | 4 |
| Magnesium, liquid | 4.9 | 28.529 | 24.305 | 1.174 | 6 |
| SiC, solid | 243.8 | 28.389 | 40.096 | 0.708 | 173 |
| **Total** | **1,060.4** | | | | **1,199 MJ = 333 kWh** |

Heat of mixing is left out of the total and estimated below. Hot metal from a smelter would lower the total.

### How the enthalpies were calculated

**Equation.** The NASA file gives coefficients a₁ to a₇ and b₁ for each substance and temperature range. With R = 8.31451 J/(mol K):

H(T) = R × (−a₁/T + a₂ ln T + a₃T + a₄T²/2 + a₅T³/3 + a₆T⁴/4 + a₇T⁵/5 + b₁)

The heat needed is H(T) − H(298.15 K). H(298.15 K) is zero for the elements and −73,000 J/mol for SiC.

**Inside the valid range.** These records cover 991.48 K directly: `AL(L)` from 933.61 K, `Mg(L)` from 923 K, and `SiC(b)` from 298.15 to 3,105 K. The file has only the beta form of SiC. Using it for the abrasive (alpha) form is ASSUMED.

**Outside the valid range.** Silicon, iron and manganese melt far above 718 °C, but here they dissolve in liquid aluminium. Their liquid records start at the melting point Tₘ. The liquid is therefore followed down from Tₘ, with its heat capacity ASSUMED constant:

H(T) = H(Tₘ) − Cₚ × (Tₘ − T)

| Record | Tₘ, K | H(Tₘ) of the liquid, J/mol | Cₚ of the liquid, J/(mol K) | H(991.483 K), J/mol |
| --- | ---: | ---: | ---: | ---: |
| `Si(L)` | 1,690 | 86,565 | 27.200 | **67,565** |
| `Fe(L)` | 1,809 | 72,693 | 46.024 | **35,068** |
| `Mn(L)` | 1,519 | 62,100 | 46.024 | **37,822** |

For silicon: 86,565 − 27.200 × (1,690 − 991.483) = 67,565 J/mol, and 67,565 / 28.0855 = 2,406 J/g.

**Why this is acceptable for silicon:**

- **The end state is a real liquid.** Silicon is 9.9 atom% of the aluminium and silicon in the vessel. The US Bureau of Mines measured liquid alloys with 7.4 and 11.6 atom% silicon from 984 K and 971 K upwards [19, Table 2].
- **The reference state is the usual one.** That study also takes pure liquid silicon as its reference at these temperatures [19, pp. 2 and 9].
- **Counting silicon as a solid would be wrong.** It leaves out the heat of melting. Solid silicon at 991.48 K has 16,888 J/mol (`Si(cr)`, within its range), which would lower the total by 147 MJ.

**How much the assumptions matter** (*calculated*):

| Change | Effect on the 1,199 MJ total |
| --- | ---: |
| Take the heat of melting at 1,690 K (50,210 J/mol) as unchanged at 991.48 K, and add it to solid silicon: 67,098 J/mol | −1.4 MJ (−0.1%) |
| Liquid silicon heat capacity 10% lower or higher over the whole 699 K | ±5.5 MJ (±0.5%) |
| Heat of mixing from a critical review: −1,154 J/mol at 10 atom% silicon and 1,700 K [20, Table 21] | −34 MJ (−2.8%) |
| Heat of mixing from the Bureau of Mines data: +190 to +420 cal/mol at 5–15 atom% silicon and 1,100 K [19, Table 5] | +23 to +52 MJ (+2% to +4%) |

The mixing rows use the 29,466 mol of aluminium and silicon in the vessel, and 1 cal = 4.184 J.

**The two sources disagree on the sign of the heat of mixing.** The review's values agree with calorimetry, including a measurement at 962 K that also found heat release [20, p. 120]. The Bureau of Mines derived its values indirectly, from how cell voltage changes with temperature. We therefore expect a small release of heat, but keep it out of the total. Mixing of iron, manganese and magnesium is also left out and OPEN.

**The extrapolation is a minor uncertainty.** It changes the total far less than the missing plant data do.

### Plant energy

**Plant energy is OPEN.** Two figures for ordinary aluminium give a sense of scale and must not be added together:

- Induction furnaces are typically over 90% efficient [14, p. 75]. At 90%, melting would take 333 / 0.90 = **370 kWh per tonne** (*calculated*). Stirring, vacuum pumps, holding and SiC drying are extra and OPEN.
- Secondary ingot casting used about 2.5 kWh per kg in the United States, mostly from fuel [14, p. 77]. This covers whole plants without composite mixing.

## Library feeds and neighbouring briefs

| Feed | Fit |
| --- | --- |
| [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1) | **Good.** Supplies unalloyed ingot. The case needs about 11,000 t/a |
| [`silicon-carbide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-carbide-1) | **Not directly usable.** Supplies crushed crude SiC at 98 wt%. Milling, purifying and sizing to 10–20 µm are missing. The 3,750 t/a needed is 9% of its 40,000 t/a |
| [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1) | **Likely.** Supplies metallurgical-grade silicon; check its iron against the alloy limit |
| [`alumina-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/alumina-1) | **Not used.** Alumina particles belong to the wrought composite grades [15, abstract]. This process makes smelter-grade alumina, and its fit as reinforcement is OPEN |
| Magnesium, manganese and iron | No library process supplies the alloying form. Primary magnesium is covered by the [#787 brief](787-primary-magnesium.md) |

**Scope limits:**

- [**#841, aluminium alloys**](841-aluminium-alloys.md) ends at unreinforced ingot from scrap. That metal could feed this process if its copper and zinc are low enough. AlSi9Cu3 is not suitable, because this grade allows at most 0.20 wt% Cu [1, p. 3-13].
- [**#962, cermets**](962-cermets.md) and [**#1609, cemented carbides**](1609-cemented-carbides.md) cover hard phases with a small share of cobalt binder, made by pressing and sintering powder. Here metal is the main phase and is cast from the melt.

## Hazards

| Hazard | What to control |
| --- | --- |
| Molten metal and water | Water carried into molten metal can cause an explosion, most often from wet scrap in a furnace [17]. Dry the returns, SiC, tools and moulds |
| SiC dust | US limits as 8-hour averages: 5 mg/m³ respirable (NIOSH and OSHA), and 10 (NIOSH) or 15 mg/m³ (OSHA) total dust [8]. Enclose the feeder and extract dust |
| SiC fibres and whiskers | IARC rates whiskers as probably carcinogenic (Group 2A) and fibrous SiC as possibly carcinogenic (Group 2B). Work at the Acheson furnace, upstream, is Group 1 [18, Section 6]. **Specify particles only, and ask suppliers for the fibre content** |
| Aluminium powder | Only in the powder route. It can ignite with halogens [8] and react with air [10, 2:20–22] |
| Dross with aluminium carbide | The carbide reacts with water: Al₄C₃ + 12 H₂O → 4 Al(OH)₃ + 3 CH₄ (textbook reaction, no source read). Keep dross dry and ventilated. The amount of carbide is OPEN |

## Open points

1. **Present production:** whether any plant still makes this grade, and how much.
2. **Yield:** reject rate, dross mass and SiC loss, measured on one plant over the same period.
3. **Particles:** size range, purity and fibre content of the SiC, and the milling step that supplies it.
4. **Energy:** metered electricity for melting, stirring, vacuum and holding.
5. **Batch cycle:** full cycle time and number of vessels.
6. **Gas:** argon per batch and a treatment without SF₆.
7. **Scrap:** how often rejects can be returned before the metal and SiC must be separated.

**Recommended next step.** Ask a producer or a foundry that uses the ingot for one batch record: weights in and out, dross, rejects, cycle time and electricity. **Keep the issue at P3 until such a record exists.** If it cannot be found, a concept model can use the assumed losses above, clearly marked. SiC milling and sizing should be defined first.

## Source register

Accessed 2026-12-29. Only single facts are used, in our own words. No text, tables or figures are reproduced. "Facts only" means that no licence to reproduce the source was found.

1. North American Die Casting Association, [*Product Specification Standards for Die Castings*, 2015](http://fortrecoveryindustries.com/wp-content/uploads/2016/04/A-3-1.pdf), pp. 3-12 to 3-14. Copyright; facts only.
2. M.-U. Proulx, [*Le Complexe Jonquière dans l'industrie mondiale de l'aluminium*, chapter 1](https://constellation.uqac.ca/id/eprint/1853/2/030268595T2.pdf), Université du Québec à Chicoutimi, 2010, pp. 1-23 and 1-24. It cites Alcan's press guides of 1993 and 2006. Copyright; facts only.
3. [US 6,106,588](https://patents.google.com/patent/US6106588A/en), mixing at atmospheric pressure. Its background section describes the Duralcan process; it is not a record from the producer. Patent; facts only.
4. CPS Technologies, [*AlSiC* brochure, 2025](https://cpstechnologysolutions.com/wp-content/uploads/2025/09/CPS-Alsic-2025-Final.pdf). Copyright; facts only.
5. Falsafi et al., [*Lower cost automotive piston from 2124/SiC/25p metal-matrix composite*, 2017](https://strathprints.strath.ac.uk/59452/1/Falsafi_etal_WCX17_2017_Lower_cost_automotive_piston_from_2124_SiC_25p_metal_matrix_composite.pdf). Copyright; facts only.
6. Materion, [*SupremEX 215XK* data sheet, 2023](https://hkvxni.files.cmp.optimizely.com/download/54086104ed1f11ee8e68025e5b46caea). Copyright; facts only.
7. European Aluminium Association, [TALAT Lecture 2110.01, 1994](https://www.slideshare.net/slideshow/talat-lecture-211001-automobile-brake-rotor-lca-in-product-design/2318179), slides 13–15. The energy table could not be read reliably and is not used. Reuse terms not found; facts only.
8. NIOSH Pocket Guide: [silicon carbide](https://www.cdc.gov/niosh/npg/npgd0555.html), [aluminium](https://www.cdc.gov/niosh/npg/npgd0022.html), [silicon](https://www.cdc.gov/niosh/npg/npgd0554.html). US federal work; no reuse statement on the pages.
9. R. A. Robie and B. S. Hemingway, [*Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar Pressure and at Higher Temperatures*](https://pubs.usgs.gov/bul/2131/report.pdf), US Geological Survey Bulletin 2131, 1995, printed pp. 5 (Al), 7 (Fe), 8 (Mg, Mn) and 9 (Si). US federal work, public domain. It gives no separate reference for the volumes. Its predecessor, [Bulletin 1452](https://pubs.usgs.gov/bul/1452/report.pdf) (1978, reprinted 1979), says they come mainly from Bulletin 1248 (Robie and others, 1967, not read here) and later X-ray cell measurements.
10. [US 4,759,995](https://patents.google.com/patent/US4759995A/en), early stir-casting patent with laboratory examples. Patent; facts only.
11. [US 5,394,928](https://patents.google.com/patent/US5394928A/en), high-silicon matrix, Alcan. Patent; facts only.
12. [US 4,992,241](https://patents.google.com/patent/US4992241A/en), recycling of composite scrap. Patent; facts only.
13. [US 4,865,806](https://patents.google.com/patent/US4865806A/en), roasted carbide particles. Patent; facts only.
14. US Department of Energy, [*U.S. Energy Requirements for Aluminum Production*, 2007](https://www.energy.gov/sites/prod/files/2013/11/f4/al_theoretical.pdf), printed pages. US federal report; facts only.
15. Schuster et al., [*The Recycling and Reclamation of Metal-Matrix Composites*, SAE 930182, 1993](https://saemobilus.sae.org/content/930182). Abstract only, written by the producer. Copyright; facts only.
16. NASA Glenn Research Center, [`thermo.inp`](https://github.com/nasa/cea/blob/985fd33368b2334c4162a586c499e0ab41d12bd3/data/thermo.inp) in the CEA repository, version of 22 June 2026 (commit `985fd33`), Apache License 2.0. Records `AL(L)`, `Si(cr)`, `Si(L)`, `Fe(L)`, `Mn(L)`, `Mg(L)` and `SiC(b)`. The equation and R are documented in McBride, Zehe and Gordon, [NASA/TP-2002-211556](https://ntrs.nasa.gov/citations/20020085330), 2002, equations 1 and 2 and appendix A. The records name their own sources, not read here: Cox 1989 (Al), Gurvich 1991 (Si, SiC), Chase 1998 (Fe, Mn) and Alcock 1993 (Mg).
17. UK Health and Safety Executive, [*Molten metals: safety topics*](https://www.hse.gov.uk/moltenmetals/safety-topics.htm). Open Government Licence v3.0.
18. IARC, [Monograph 111, silicon carbide chapter](https://publications.iarc.who.int/download/mono111-03.pdf), 2017, PDF pp. 63–64. All rights reserved; facts only.
19. S. C. Schaefer, [*Thermodynamics of the Al-Si System*](https://stacks.cdc.gov/view/cdc/233950), US Bureau of Mines Report of Investigations 7895, 1974, printed pages. US federal work, marked public domain by the repository.
20. P. D. Desai, [*Thermodynamic Properties of Selected Binary Aluminum Alloy Systems*](https://srd.nist.gov/jpcrdreprint/1.555788.pdf), Journal of Physical and Chemical Reference Data 16, 109–124, 1987. Copyright; facts only. Used for the check on heat of mixing, not in the total.

**Not read:** the Ullmann and Kirk-Othmer chapters and the ScienceDirect review named in the issue. Scope notes on the Ullmann chapter come from the issue comment.
