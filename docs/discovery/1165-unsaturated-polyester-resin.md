---
stage: design-brief/v1
issue: 1165
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polymers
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
---
# Unsaturated polyester resin: orthophthalic, batch melt condensation, cut in styrene

Discovery brief for [#1165](https://github.com/ChemE-as-Code/process-library/issues/1165), under [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306). Priority P3. The brief is unreviewed and calculation maturity is **not assessed**. No process ID is reserved, and no process folder or dataset is created. Sources were read on 2026-12-30. Numbers in brackets refer to the [source register](#sources-and-reuse). A value without a source is marked **ASSUMED**, *calculated* or **OPEN**.

**Proposed decision:** model a general-purpose orthophthalic resin. Phthalic anhydride (PA), maleic anhydride (MA), propylene glycol (PG) and some diethylene glycol (DEG) are condensed in one batch, finished under vacuum and dissolved in styrene. The vinyl ester named in the issue should become a separate process.

- **Feeds and water.** One tonne of resin takes about 710 kg of glycols and anhydrides and 356 kg of styrene, and releases about 55 kg of reaction water.
- **Best evidence.** One patent recipe gives charge, acid number, solids and viscosity together [1]. The EU reference document on polymers (BREF) describes the plant, cycle and consumption [2].
- **Weakest number.** Glycol loss is about 10 kg/t by difference, and an error of 0.5 points in the reported solids would move it by about 14 kg/t.

## Product and functional unit

**1,000 kg of liquid resin, filtered and filled into drums, at the plant gate.** The specification follows the weighed recipe in [1] (preparation of Resin A).

| Property | Value | Status |
| --- | --- | --- |
| Styrene | 35.5 wt% | *Calculated* as 100 minus the reported nonvolatile content of 64.5 wt% |
| Acid number of the polyester, before styrene | 16 mg KOH/g | The cook ran to below 16. The limit is used as the value (**ASSUMED**) |
| Acid number of the liquid resin | About 10 mg KOH/g | *Calculated*: 16 × 0.645 |
| Viscosity | 640 mPa·s at 23 °C | Reported. Method and shear rate **OPEN** |
| Inhibitor | 145 ppm | *Calculated*: 0.145 g of butylhydroquinones in 1,000 g of resin |
| Colour, gel time, water content | **OPEN** | Not given for the base resin |

Typical finished resins hold 30–50% styrene [2, p. 111], so the grade is ordinary. The issue plan names PG as the glycol. DEG is added here because no PG-only orthophthalic recipe read reports acid number and viscosity together with a stated styrene content. A PG-only variant is given below.

## Route choice

| Option | What the sources show | Decision |
| --- | --- | --- |
| **Orthophthalic, one-stage batch melt condensation** | All feeds are charged together and heated above 200 °C under inert gas. Water leaves through a column [2, p. 110]. Weighed recipes are open [1, 3] | **Selected** |
| Isophthalic, two-stage batch | Isophthalic acid reacts slowly, so it is condensed with excess glycol first and the anhydrides follow [2, p. 111]. One recipe needs about 7 h for the first stage alone and then adds make-up PG [4, Example 2] | First variant. `isophthalic-acid-1` can supply it |
| Solvent (azeotropic) batch | Xylene carries the water out and returns from a decanter [2, p. 110; 5, p. 87] | Variant. It adds a solvent loop |
| Continuous stirred-kettle cascade | Four kettles of 4.5 or 7.3 m³ make about 1.5 t/h of polyester at an acid number of 47 [6, Example 1] | Not selected: the reference acid number is 16. Used as a check |
| Dicyclopentadiene-modified | An added exothermic step with a runaway hazard and strong odour [2, pp. 112–113] | Out of scope |
| **Bisphenol A epoxy vinyl ester in styrene** | Methacrylic acid is added to liquid epoxy resin at 115–120 °C with an amine, phosphine or ammonium salt catalyst. It is an addition, so no reaction water forms [2, p. 113]. A weighed recipe is open [7, Reference Example 7] | **Rejected for this entry**, see below |

**Why not the vinyl ester.** It shares only the styrene tank with the polyester. It needs heat removal during acid dosing instead of heating and a water column, and its two main feeds have only discovery briefs in the library: [epoxy resin](972-epoxy-resins.md) and [methacrylic acid](1090-methacrylic-acid.md). The data are not the obstacle. In [7], 1,850 g of epoxy resin and 860 g of acid react at 120 °C for 10 h to an acid number of 3.5 and are dissolved in 1,800 g of styrene. That would be a sound start for its own entry.

**Deployment.** The selected route type is in commercial use:

- In 2002, 43 European installations made 471 kt of unsaturated polyester resin [2, p. 106].
- A US plant in Pryor, Oklahoma runs polyester kettles of 4,000–15,000 US gal (15–57 m³, *calculated*) and makes vinyl ester in other kettles [8, Table 5].
- No source shows the exact recipe in [1] at plant scale. That point stays **OPEN**.

## Plant boundary

| Step or stream | In or out | Basis |
| --- | --- | --- |
| Receipt, melting and charging of anhydrides; glycol metering | Inside | [2, p. 110] |
| Esterification kettle with agitator and nitrogen sparge | Inside | [2, p. 110] |
| Distillation column, condenser and receiver: glycol returns, water leaves | Inside | [2, p. 110] |
| Vacuum finish | Inside | [1]; vacuum system **ASSUMED** |
| Cooling and transfer to the styrene blend tank, with inhibitor | Inside | [1; 2, p. 111] |
| Filtration, intermediate storage, drum filling | Inside | [2, pp. 109–111] |
| Thermal oxidiser for kettle and tank vents and for reaction water | Inside | Combined burning is the most common practice [2, pp. 235, 269]. Selection **ASSUMED** |
| Manufacture of anhydrides, glycols, styrene, inhibitor and nitrogen | Outside | Linked below |
| Drums, thixotropic or pigmented grades, promoters | Outside | **ASSUMED** split |
| Moulding compounds, lamination and cure | Outside | Use phase |

**Flowsheet.** Glycols and anhydrides → kettle with column, condenser and receiver → vacuum finish → cooling → blend tank already holding inhibited styrene → filter → storage → drums. Vents and reaction water → oxidiser.

## Batch cycle

| Step | Reference value | Evidence |
| --- | --- | --- |
| Charge | Ambient temperature, inert atmosphere | [2, p. 110] |
| First ramp | 70–90 °C/h until water distils | [2, p. 110] |
| Second ramp | 15–25 °C/h | [2, p. 110] |
| Hold | 205 °C | [1]; the PG-only batch in [3] used the same temperature for 10 h, after 2 h at 160 °C |
| Column head | At most 105 °C | A plant recipe in [9, Embodiment 1] |
| Vacuum | To an acid number below 16 and a melt viscosity below 5 Pa·s at 100 °C | [1]. Pressure and time **OPEN** for this recipe |
| Cooling | 130 °C before transfer | [1] |
| Dissolving | Below 80 °C | [1]; the BREF gives about 70 °C [2, p. 111] |
| Whole batch | 15–25 h | [2, p. 111]. Split between steps **OPEN** |

Other recipes only indicate the vacuum step. One used 200 mbar, with other glycols [10]. A plant recipe pumped down for 1 h 40 min [9]; its final pressure is ambiguous in the machine translation. Reactors of 10–40 m³ [2, p. 109] and 15–50 m³ [2, p. 110] are called usual. Capacity, batch size and kettle occupancy are **OPEN**.

## Screening balance

**Reactions.** Each anhydride ring opens on one hydroxyl without water. The second acid group then releases one water, so the ideal yield is one water per anhydride:

    anhydride + 2 R–OH → diester + H2O

Molar masses in kg/kmol: PG 76.0944, DEG 106.1204, PA 148.1156, MA 98.0569, water 18.0153, KOH 56.1056.

1. **Scale.** The recipe uses 355 g of styrene, and the product holds 355 kg/t. One gram in [1] therefore equals 1 kg/t.
2. **Charge.** 2.429 kmol PG, 1.280 DEG, 1.459 PA and 1.762 MA. The glycol excess is 3.708 / 3.221 − 1 = 15.1% on the anhydrides.
3. **Free acid.** 645 × 16 / 56,105.6 = 0.184 kmol, all taken as unreacted second acid groups (**ASSUMED**).
4. **Water.** (3.221 − 0.184) × 18.0153 = 54.7 kg.
5. **Styrene vent.** 3.35 kg per t of styrene, uncontrolled [8, p. 11], × 0.355 = 1.2 kg. All styrene is assumed to pass the blend tank.
6. **Other overhead.** 709.5 − 645.0 − 54.7 = 9.8 kg by difference. Treated as glycol (**ASSUMED**), this is 3.1% of the glycol charge.

| Input | kg/t | Output | kg/t |
| --- | ---: | --- | ---: |
| Propylene glycol | 184.8 | Polyester in resin | 645.0 |
| Diethylene glycol | 135.8 | Styrene in resin | 355.0 |
| Phthalic anhydride | 216.1 | Reaction water | 54.7 |
| Maleic anhydride | 172.8 | Glycol and other organics overhead | 9.8 |
| Styrene | 356.2 | Styrene to vent treatment | 1.2 |
| **Total** | **1,065.7** | **Total** | **1,065.7** |

The residual is **0.0 kg/t**, but only because the overhead organics are found by difference. The 0.145 kg of inhibitor and the nitrogen are left out. Feeds are taken as pure and dry, and no filter, heel or off-specification loss is counted (**ASSUMED**).

### Independent checks

| Check | Result |
| --- | --- |
| Solids without any glycol loss | The charge would give 64.8 wt% nonvolatile; [1] reports 64.5 wt% |
| PG-only batch, water [3, Comparative Example 3] | 115.1 g *calculated* at its acid number of 26.4; 128 mL of water layer collected. The 13 mL surplus fits glycol in the water, but its composition was not measured |
| Continuous plant, water [6, Example 1] | 130.7 kg/h *calculated* from its feeds and acid number; 128 kg/h reported |
| Continuous plant, mass [6, Example 1] | Feeds 1,686 kg/h; polyester 1,540 and water 128 kg/h. 18 kg/h (1.1%) is unaccounted for |
| Chain length | End groups give about 1,190 g/mol if the loss is all PG; [6] reports about 1,000–1,200 for its own resin |

**Uncertainty of the glycol loss.** With styrene fixed at 355 g, a nonvolatile content of 64.0% instead of 64.5% raises the overhead organics from 9.8 to 23.6 kg/t. At 65.0% the balance would need −4.4 kg/t, which is impossible. The 9.8 kg/t is a placeholder and the real glycol loss is **OPEN**. A good column can hold organics in the effluent below 1.5 wt% [6], or under 1 kg/t here (*calculated*, reaction water only).

### Variant with propylene glycol only

Comparative Example 3 of [3], scaled to 645 kg of polyester without glycol loss (*calculated*), needs 291.3 kg PG, 206.2 kg PA and 204.7 kg MA per tonne and forms 57.2 kg of water. The glycol excess is 10% and the acid number 26.4. The patent cuts this polyester with 43% styrene for polymer concrete and gives no viscosity, so it does not define the product at 35.5% styrene.

### Side reactions not in the balance

Maleate must isomerise to the trans form for good reactivity in styrene, and glycol or water can add irreversibly to the double bond [6, description]. Neither changes the total mass. Adding glycol to the double bond does use up glycol and branches the chain. Extents and kinetics are **OPEN**.

## Emissions, water and energy

| Source | Factor | Per tonne of resin | Control |
| --- | --- | ---: | --- |
| Kettle, organic vapour | 2.4 kg per t of polyester [8, p. 16] | 1.5 kg | Uncontrolled |
| Blend tank, styrene | 3.35 kg per t of styrene [8, p. 11] | 1.2 kg | Uncontrolled |
| Later blending, styrene | 0.87 kg per t of styrene [8, p. 11] | 0.3 kg | Uncontrolled |
| Thinning tank, styrene | 0.08 kg/t [5, Table 18] | 0.08 kg | Tank vents are usually condensed |
| Blending, product and monomer tanks, styrene | 0.05, 0.05 and 0.02 kg/t [5, Table 18] | 0.12 kg | Not stated for each source |
| Whole plant, organic vapour | 40–100 g/t [2, p. 269] | 0.04–0.10 kg | With thermal oxidation |

Rows are *calculated* from the factors and must not be added together. The factors in [8] are converted from pounds per short ton and were taken by the permit from older US EPA documents not read here. The kettle factor refers to "resin produced"; applying it to the polyester alone is **ASSUMED**. That permit assumes 99.5% capture and control. The kettle vapour is already inside the 9.8 kg/t overhead, while the 0.3 kg/t from later blending is not in the balance.

- **Reaction water.** The 55 kg/t carries glycols and traces of acids. Burning it with the vent gas, with heat recovery, is the common on-site choice [2, p. 235]. Its organic load is **OPEN**.
- **Energy.** Two European plants reported 2.19 and 4.32 GJ/t [2, Table 6.6]. The range tied to best practice is 2–3.5 GJ/t [2, p. 269]. The split into heat, electricity and oxidiser fuel is **OPEN**.
- **Heat check.** The first kettle in [6] takes 290 MJ/h for 1,540 kg/h of polyester, or 188 MJ/t (*calculated*). The process duty is therefore small beside the plant figures, so utilities and water treatment need their own model.
- **Nitrogen** is 30–60 Nm³/t and **water** 1–5 m³/t [2, Table 6.5].
- **Waste.** Good practice is up to 7 kg/t of hazardous waste for external treatment [2, Table 6.5].

## Hazards to carry into a design

- **Anhydride exotherm.** On adding PG at 100 °C, the batch in [3] rose to 153 °C within 17 min. The heat of ring opening is **OPEN** and limits the charge size and order.
- **Styrene polymerisation.** Hot polyester meets monomer, so blend temperature, inhibitor and cooling need independent safeguards.
- **Flammable vapour and dust.** The BREF names styrene vapour in tanks and dust of solid anhydrides as main scenarios [2, p. 109]. Molten anhydride avoids the dust but not the vapour.

## Links to the library

| Entry | Relation |
| --- | --- |
| [`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1), [`phthalic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phthalic-anhydride-1) | Anhydride feeds |
| [`propylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/propylene-glycol-1) | Main glycol |
| [`ethylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-glycol-1) | DEG, as its co-product |
| [`styrene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/styrene-1) | Reactive diluent |
| [`isophthalic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isophthalic-acid-1), [`neopentyl-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/neopentyl-glycol-1) | Feeds of other grades |
| [`bisphenol-a-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bisphenol-a-1) | Upstream of epoxy resin, so only of the vinyl ester |
| [Hydroquinone](1036-hydroquinone.md) | Inhibitor family; the butylated grades used in [1] have no entry |
| [Alkyd resins](742-alkyd-resins.md) | Similar kettle, but thinned in mineral spirits |
| [Liquid crystalline polyesters](1512-liquid-crystalline-polyesters.md) | Also a melt polyester, but a thermoplastic that releases acetic acid. No shared stream |
| [Higher vinyl esters](1539-higher-vinyl-esters.md) | Name only: these are vinyl alcohol esters such as vinyl laurate, not epoxy vinyl ester resins |

`lci/open/polymers.yaml` already holds a screening activity, `unsaturated-polyester-resin`. It assumes one PA, one MA and 2.1 PG at 35% styrene, with no glycol or styrene loss, and takes its energy from the same BREF. This brief does not change it. A later process could replace its recipe with a weighed one.

## Open points before a process folder

1. Column split and measured glycol, acid and styrene losses, with the composition of the reaction water.
2. Vacuum pressure and duration, and the time between acid-number samples.
3. Esterification and isomerisation kinetics, heat of reaction and melt viscosity over the cook.
4. Batch size, kettle occupancy, cleaning between grades and annual capacity.
5. Heat, power and oxidiser fuel per step.
6. Whether reviewers prefer PG only. That needs a viscosity at the chosen styrene content.

## Sources and reuse

Only single facts are used, restated in our own words. No text, table or figure is reproduced. Patent text is cited without assuming any right to practise the claims, and legal status was not checked.

1. [US 9,902,805 B2](https://patents.google.com/patent/US9902805B2/en), preparation of Resin A: charge, cook, vacuum, inhibitor, styrene, solids and viscosity. Public patent text.
2. European Commission, *Reference Document on Best Available Techniques in the Production of Polymers*, August 2007, chapter 6 (pp. 105–117) and sections 12.5 and 13.5 (pp. 234–235, 269). [Official page](https://eippcb.jrc.ec.europa.eu/reference/polymer-production), unavailable on the reading date; read from the [archived PDF](https://web.archive.org/web/2022/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf). Printed page numbers. Reuse under Commission Decision 2011/833/EU, except third-party parts; chapter 6 credits CEFIC, so facts only.
3. [US 4,777,208 A](https://patents.google.com/patent/US4777208A/en), Comparative Example 3, part A: PG-only charge, temperatures, water layer and acid number; part B: styrene content. Public patent text.
4. [US 6,358,620 B1](https://patents.google.com/patent/US6358620B1/en), Example 2: two-stage isophthalic cook. Public patent text.
5. US EPA, *Locating and Estimating Air Emissions from Sources of Styrene*, EPA-454/R-93-011, 1993, [pp. 81–90](https://19january2021snapshot.epa.gov/sites/static/files/2020-11/documents/styrene.pdf), Table 18. US government report; the factors go back to a 1979 study.
6. [US 4,180,635 A](https://patents.google.com/patent/US4180635A/en), description and Example 1: continuous cascade, column, feeds, water and yield. Public patent text.
7. [US 5,084,508 A](https://patents.google.com/patent/US5084508A/en), Reference Example 7: epoxy methacrylate in styrene. Public patent text.
8. Oklahoma Department of Environmental Quality, [draft permit memorandum 98-215-C (M-7)](https://applications.deq.ok.gov/permitspublic/storedpermits/8172.pdf), Interplastic Corporation, Pryor, 22 March 2022: section II, Tables 5, 18, 19 and 33. Public record without a stated licence; single facts only.
9. [CN 102432769 B](https://patents.google.com/patent/CN102432769B/en), Embodiment 1, machine translation: column head temperature and vacuum time of a batch made with recovered glycol water. Public patent text.
10. [US 6,617,417 B1](https://patents.google.com/patent/US6617417B1/en), examples finished at 200 mbar. Public patent text.

The Ullmann chapters and the USLCI, Carbon Minds and ecoinvent listings named in the issue were leads only. No value was taken from them, and the databases were not opened.
