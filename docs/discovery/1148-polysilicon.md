---
stage: design-brief/v1
issue: 1148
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
    document: 1148-polysilicon.md
    issue: 1148
    author: claude
  sha256: a60828b58497b31f667439f3d17067e9266a14f3470213f073da5c7c062b6ef0
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product, capacity and boundary sets 1 kg of polysilicon chunks and an assumed 20,000
          t/a in 8,000 h/a (2,500 kg/h), equal to the Charleston capacity in the library record.
      feeds:
        state: present
        evidence: Our balance gives 1.1635 kg metallurgical silicon (99.27% Si), 0.3525 kg dry hydrogen
          chloride, 0.0633 kg hydrogen and 0.3632 kg sodium hydroxide per kg; Electricity sets 53 kWh/kg.
      product_grade_state:
        state: present
        evidence: Product table specifies solar-grade rod chunks with donors at most 2.5 × 10¹⁴ and acceptors
          at most 5 × 10¹³ atoms/cm³; the carbon limit is OPEN and electronic grade is a variant.
      route:
        state: present
        evidence: Route choice selects trichlorosilane deposition on heated rods with tetrachloride returned
          by hydrochlorination; gas-phase hydrogenation, selling tetrachloride, granules and silane are
          set aside.
      boundary:
        state: present
        evidence: Boundary puts hydrochlorination, solids removal, distillation, deposition, off-gas recovery,
          crushing and the vent scrubber inside; feed production, residue and liquor treatment, etching
          and wafers outside.
      assumptions:
        state: present
        evidence: 'Marked in place: capacity, grade choice, 31.5 mol% trichlorosilane (90% of equilibrium),
          hydrogen chloride as make-up, metals leaving as chlorides, complete scrubbing and the 40 plus
          13 kWh/kg split.'
      comparison:
        state: present
        evidence: Electricity compares 53 kWh/kg with 54.5 for the Chinese industry, 54 calculated for
          the Bintulu site and about 65 from summing a study's process steps; the balance is also checked
          against a published 1986 flow scheme.
      target:
        state: present
        evidence: 'Open points names the next deliverable: a block flow diagram with a converged recycle
          balance for silicon, hydrogen, hydrogen chloride and the chlorosilanes, followed by a column
          design.'
    consistency:
      confirmed: true
      evidence: Recomputed the silicon, hydrogen chloride, hydrogen and hydroxide make-up, scrubber products,
        metal chlorides, 11.8% yield, 33% conversion, 1.53 kg recovered hydrogen chloride, 27.0 kg recovered
        trichlorosilane, 22% tetrachloride conversion, both hydrogen circuits, impurity ratios, 132.5
        MW and site ratios. All agree. Library supplier rates and the module brief's 9,900 t/a match.
        The sensitivity rows and the published 1986 balance were not recomputed. The eight items fit together.
    sources:
      confirmed: false
      evidence: 'Confirmed: [6] 35,000 t/a, 1,893 GWh, two chlor-alkali plants, the fluidised-bed, distillation
        and bell-jar route with recycle, etching, water, wastewater and accidents; [7] grade limits, process
        electricity, 54.5 kWh/kg, heat recovery, growth rates and 92 to 124 kWh/kg; [8] the library deployment
        record; [10] the 2024 accident. Unread: [1] and [2] (host unreachable), [4] and [9] (rate limit),
        [5] (HTTP 404), [11] (robots.txt); [3] returned only its title page and [12] a project page. So
        the recycle flows, equilibrium and both design electricity limits are unverified. [7]''s own 2023
        total is 60 to 70 kWh/kg, above the 53 chosen, a gap the brief largely reports.'
    open:
    - 'Sources not confirmed. [1] (1986 economics paper, host unreachable) carries the deposition split,
      losses and recycle behind the balance; [2] (1983 hydrochlorination report, host unreachable) the
      equilibrium; [5] (2024 Chinese conditions, HTTP 404) the 40 and 53 kWh/kg; [4] and [9] (patents,
      host rate limit) the gas composition, growth data and chlorine check; [3] (review, title page only)
      the route comparison; [11] (US rules, robots.txt) the thresholds; [12] only a project page. Needed:
      a reading of [1] Fig. 6, [2] Table XX and [5] section 3 first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A modern deposition run with feed, yield, growth rate and power from one source would replace the
      1986 recycle.
    - Column pressures, reflux, impurity purges and use of recovered heat belong to the column design.
    - Chemical inventories, regulatory thresholds and the hazard study follow vessel sizing.
---
# Polysilicon by trichlorosilane deposition on rods (Siemens process)

**Discovery brief for [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148)** (trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174)). Unreviewed. No process ID is reserved, maturity is not assessed and no design is approved.

**Recommendation.** Model solar-grade polysilicon rods from metallurgical silicon, with all silicon tetrachloride returned to trichlorosilane by hydrochlorination inside the plant. The balance below takes **1.16 kg of metallurgical silicon, 0.35 kg of dry HCl, 0.06 kg of hydrogen and 0.36 kg of NaOH for the vent scrubber per kg of polysilicon**. Electricity is the dominant burden: at most **40 kWh/kg in the deposition reactors and 53 kWh/kg for the whole plant**, the 2024 Chinese limits for new plants [5].

How to read the numbers: [n] points to the source register. **ASSUMED** is our choice. *Calculated* follows from the inputs shown. **OPEN** means no usable source was found. TCS is trichlorosilane (SiHCl3), STC is silicon tetrachloride (SiCl4).

## Product, capacity and boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 kg of polysilicon chunks | **ASSUMED** |
| Capacity | 20,000 t/a in 8,000 h/a, 2,500 kg/h | **ASSUMED**; equal to Wacker's capacity at Charleston [8]. OCI TerraSus in Bintulu has 35,000 t/a [6] |
| Grade | Solar grade: donors (P, As, Sb) ≤ 2.5 × 10¹⁴ and acceptors (B, Al) ≤ 5 × 10¹³ atoms/cm³ | Limits from [7], Table 3, p. 10; choice of grade **ASSUMED** |
| Silicon feed | Si 99.27, Fe 0.48, Al 0.20, Ca 0.05 wt% | Product of `silicon-metal-1`; boron and phosphorus **OPEN** |
| Location | Beside a chlor-alkali plant | **ASSUMED**; OCI runs two on its polysilicon site [6] |

*Calculated*: with 4.99 × 10²² silicon atoms per cm³ (density 2.329 g/cm³ [4], 7:18), the limits are 5 atoms of donors and 1 atom of acceptors per 10⁹ silicon atoms.

**Electronic grade is a variant**, with donors ≤ 1.5 × 10¹³ and acceptors ≤ 5 × 10¹² atoms/cm³ for the lowest class, and ten times less for the best ([7], Table 3, p. 10). The line between the grades is moving: China now asks *new* solar polysilicon plants to meet at least class 3 of its electronic-grade standard, or the top class for granular silicon ([5], section 2(4), p. 3). The carbon limit for solar grade is **OPEN**, because the entry in [7] does not fit the comparison printed beside it.

**Inside:** hydrochlorination, dust and metal chloride removal, distillation, deposition, off-gas recovery, all recycles, rod crushing, and the scrubber for chlorosilane vents.

**Outside:** production of silicon, HCl, hydrogen and caustic soda; treatment of the solid residue and of the scrubber liquor, which crosses the boundary with its salt and silica; etching; crystal growth and wafers. OCI describes etching for its plants [6]; its acid use and product loss are **OPEN**, and it belongs in the electronic variant at the latest.

## Route choice

| Step | Option | Evidence | Decision |
| --- | --- | --- | --- |
| Tetrachloride return | Hydrochlorination: 3 SiCl4 + Si + 2 H2 ⇌ 4 SiHCl3 | About 500 °C, equilibrium measured up to 500 psig [2]; described as the more economical option ([3], p. 39) | **Reference** |
| | Gas-phase hydrogenation: SiCl4 + H2 ⇌ SiHCl3 + HCl | 0.7 to 3 kWh per kg of TCS ([3], p. 34). *Calculated*: the 11 kg of STC makes 8.77 kg of TCS, so 6 to 26 kWh per kg of polysilicon. Gives purer TCS ([3], p. 39) | Variant |
| | None, STC sold | 3.70 kg of silicon feed per kg of product and 13 kg of STC to sell ([1], Fig. 2, p. 66) | Rejected as reference |
| Fresh TCS | Si + 3 HCl → SiHCl3 + H2 in the same or a separate fluidised bed | Plants above 10,000 t/a combine it with hydrochlorination ([3], p. 40) | Included for the recovered and make-up HCl; one bed is **ASSUMED** |
| Deposition | TCS on heated rods in a bell jar | Used by OCI [6] and Wacker [8] | **Reference** |
| | Granules in a fluidised bed | REC Silicon's Moses Lake plant, now closed [8] | Variant |
| | Silane instead of TCS | Silane is covered by the [#1696 brief](1696-monosilane-disilane.md) | Variant |

OCI's plant matches the reference: silicon, tetrachloride and hydrogen react in a fluidised bed; TCS is distilled and deposited in bell jars; and hydrogen, HCl and chlorosilanes go back for reuse [6].

## Process outline

1. **Hydrochlorination.** Silicon powder reacts with STC, hydrogen and recovered HCl at 500 °C and 300 psig (about 21 atm). The measured equilibrium is 35.0 mol% TCS in the chlorosilanes at a hydrogen to STC feed ratio of 2.8; 500 psig gives 37.0 mol% ([2], Table XX, p. 74). We take 90% of the 300 psig value, **31.5 mol%** (**ASSUMED**). The data were measured without HCl in the feed, so using them here is also **ASSUMED**.
2. **Solids and metals.** Silicon dust and metal chlorides leave with a chlorosilane slurry. Its liquid content is **OPEN**.
3. **Distillation.** STC goes back to step 1. TCS is purified; [7] counts three distillation cycles for solar grade and five for electronic grade (Table 4, p. 11). Column pressures, reflux and the boron and phosphorus purge are **OPEN**.
4. **Deposition.** TCS and hydrogen pass over rods heated by direct current. A conventional run used 20 mol% TCS in the gas and a rod surface of 1030 °C ([4], 7:7–11).
5. **Off-gas recovery.** Cooling and absorption split hydrogen, HCl and chlorosilanes. All three return.
6. **Harvest.** Rods are cooled, removed and crushed. This step is a batch, so the plant needs many reactors in staggered operation. Number and cycle time are **OPEN**.

## Balance per kg of polysilicon

### The published balance and how well it closes

Shimizu of Osaka Titanium published flows for exactly this arrangement: TCS rods with tetrachloride recycle ([1], Fig. 6, p. 70). It is a **1986 paper study** for 1,000 t/a, which joins data of the conventional Siemens process to pilot data for the return step. It is not a plant measurement.

We checked it against the elements (*calculated*, kg per kg of product):

| Section | Silicon, in − out | Chlorine, in − out |
| --- | ---: | ---: |
| Deposition: 41.00 TCS in; 1.00 Si, 27.44 TCS, 11.00 STC and 1.51 HCl out | −0.01 | 0.00 |
| Whole plant up to the scrubber inlet: 1.06 Si and 0.58 STC in; 1.07 Si and 0.41 TCS out | 0.00 | **+0.16** |

Deposition closes, so we use its split. In the whole-plant row **0.16 kg of chlorine**, a third of the chlorine make-up, has no outlet in the figure. This is the open residual, tested as a case below.

### Our balance

Two reactions describe deposition: SiHCl3 + H2 → Si + 3 HCl, and SiHCl3 + HCl → SiCl4 + H2. From 41.00 kg of TCS fed and 11.00 kg of STC formed [1]:

- **Single-pass yield, silicon deposited over silicon fed: 11.8%.** The paper gives 10 to 20% as the usual range ([1], p. 58). TCS conversion is 33%, because most of what reacts turns into STC.
- STC formed is 11 kg here. A 2021 review gives 11 to 14 kg ([3], p. 33).
- HCl recovered is 1.53 kg and **deposition releases 0.059 kg of hydrogen**.

Inputs taken from [1], Fig. 6, p. 70: silicon dust lost 0.07 kg, TCS lost to the scrubber 0.41 kg, hydrogen lost 0.07 kg. Make-up chlorine enters as dry HCl instead of the paper's STC (**ASSUMED**). All iron, aluminium and calcium leave as FeCl3, AlCl3 and CaCl2, which is the upper bound for their chlorine (**ASSUMED**).

**Overall balance over the battery limits, scrubber included** (*calculated*). The 0.41 kg of TCS sent to the scrubber is an internal stream, so it does not appear here.

| kg per kg of polysilicon | In | Out |
| --- | ---: | ---: |
| Metallurgical silicon | 1.1635 | |
| Hydrogen chloride, dry, make-up | 0.3525 | |
| Hydrogen, make-up | 0.0633 | |
| Sodium hydroxide, as 100% NaOH | 0.3632 | |
| Polysilicon | | 1.0000 |
| Silicon dust, unreacted | | 0.0700 |
| Metal chlorides | | 0.0293 |
| Sodium chloride, in scrubber liquor | | 0.5307 |
| Silica, in scrubber liquor | | 0.1819 |
| Water formed in the scrubber | | 0.0545 |
| Hydrogen: 0.0700 process losses + 0.0061 from the scrubber | | 0.0761 |
| **Total** | **1.9425** | **1.9425** |

| Element, kg | In | Out |
| --- | ---: | --- |
| Silicon | 1.1550 | 1.0000 product + 0.0700 dust + 0.0850 silica |
| Chlorine | 0.3428 | 0.3219 sodium chloride + 0.0208 metal chlorides |
| Hydrogen | 0.0822: 0.0633 make-up + 0.0097 in HCl + 0.0092 in NaOH | 0.0761 hydrogen gas + 0.0061 in water |
| Sodium | 0.2088 | 0.2088 sodium chloride |
| Oxygen | 0.1453 | 0.0969 silica + 0.0484 water |
| Iron, aluminium, calcium | 0.0085 | 0.0085 metal chlorides |

**The scrubber on its own** (SiHCl3 + 3 NaOH → SiO2 + 3 NaCl + H2 + H2O, assumed complete and with silica as the only silicon product, **ASSUMED**):

| kg per kg of polysilicon | In | Out |
| --- | ---: | ---: |
| TCS in the vent gas | 0.4100 | |
| Sodium hydroxide | 0.3632 | |
| Sodium chloride | | 0.5307 |
| Silica | | 0.1819 |
| Water formed | | 0.0545 |
| Hydrogen | | 0.0061 |
| **Total** | **0.7732** | **0.7732** |

The paper's own caustic figure is 0.36 kg ([1], Table 1, p. 76). The water that carries the caustic and any caustic in excess enter and leave with the liquor. They would add equally to both sides, and their amounts are **OPEN**.

Differences of 0.0001 in the element table are rounding. The balances close **by construction**: silicon, HCl and hydrogen make-up are found by difference, and NaOH follows from the reaction. This is not evidence that a plant performs this way. Crushing loss, slim-rod preparation, the liquid lost with the slurry and the inert nitrogen are not counted and are **OPEN**.

### Recycles

These flows, not the feeds, set the size of the plant.

| Internal flow, kg per kg of polysilicon | Reference | Basis |
| --- | ---: | --- |
| TCS to deposition | 41.0 | [1], Fig. 6, p. 70 |
| – of which recovered from off-gas | 27.0 | *Calculated*, after the 0.41 kg loss |
| – of which newly made | 14.0 | *Calculated* |
| STC to hydrochlorination | 49.2 | *Calculated* at 31.5 mol% TCS; 22% of it converts per pass |
| Hydrogen to hydrochlorination | 1.6 | *Calculated* at a molar ratio of 2.8 |
| Hydrogen to deposition | 2.4 | *Calculated* at 20 mol% TCS [4]; 3.1 to 6.1 at the ratio of 5 to 10 in [1], Table 1, p. 76, read as molar |

**The hydrogen circuit nearly balances itself.** Hydrochlorination uses hydrogen, while deposition and the HCl reaction release it. With HCl as make-up the reactions leave a surplus of 0.007 kg, so the 0.063 kg of make-up only replaces losses.

### Sensitivity

Each row changes one input and solves the whole balance again (*calculated*). All changed inputs are **ASSUMED** unless a source is given.

| Case | Silicon feed | HCl make-up | NaOH | Hydrogen make-up | TCS to deposition | STC to hydro-chlorination |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **1.164** | **0.353** | **0.363** | **0.063** | **41.0** | **49.2** |
| Unplaced chlorine of [1] also lost, as 0.167 kg HCl to the scrubber | 1.164 | 0.520 | 0.546 | 0.063 | 41.0 | 49.2 |
| Vent loss halved to 0.205 kg TCS | 1.121 | 0.186 | 0.182 | 0.066 | 41.0 | 48.6 |
| Vent loss doubled to 0.82 kg TCS | 1.249 | 0.685 | 0.726 | 0.057 | 41.0 | 50.3 |
| Silicon dust halved to 0.035 kg | 1.128 | 0.352 | 0.363 | 0.063 | 41.0 | 49.2 |
| STC formed 14 kg ([3], p. 33) | 1.164 | 0.353 | 0.363 | 0.063 | 41.0 | 58.7 |
| Single-pass yield 10% ([1], p. 58) | 1.164 | 0.353 | 0.363 | 0.063 | 48.2 | 49.2 |
| Single-pass yield 20% ([1], p. 58) | 1.164 | 0.353 | 0.363 | 0.063 | 24.1 | 49.2 |
| Hydrochlorination gives 23.9 mol% TCS, as in [1], Fig. 6 | 1.164 | 0.353 | 0.363 | 0.063 | 41.0 | 66.9 |
| 1 kg of STC sold | 1.330 | 1.214 | 0.363 | 0.040 | 41.0 | 48.2 |
| Make-up as 0.409 kg STC instead of HCl | 1.095 | 0 | 0.363 | 0.073 | 41.0 | 49.6 |

Vent loss decides the use of HCl and NaOH. Yield and conversion decide the equipment size and the distillation duty.

**Outside check on chlorine.** The make-up is 0.27 mol of chlorine atoms per mol of product silicon. A closed-loop patent claims a range from about 2:1 down to 1:5 ([9], 10:10–20). Our value lies near the tight end. The patent deposits in a fluidised bed, so this is only an indication.

## Electricity

| Figure, kWh/kg | Scope | Vintage and type | Source |
| ---: | --- | --- | --- |
| **< 40** | **Deposition reactors only** | 2024, Chinese requirement for new and expanded plants | [5], section 3(2), p. 5 |
| < 46 | Deposition reactors only | 2024, same, existing plants | [5], p. 5 |
| 35 to 45 | Deposition reactors only | Table total for 2023; institute's data and literature | [7], Table 5, p. 14 |
| 90 | Deposition reactor only | Patent comparison run at 10 mol% TCS and 1.2 mm/h, following a 1990 handbook | [4], 7:27–43 |
| **< 53** | **Whole plant** | 2024, Chinese requirement for new and expanded plants | [5], p. 5 |
| < 60 | Whole plant | 2024, same, existing plants | [5], p. 5 |
| 54.5 | Whole industry, solar grade | 2024, Chinese industry roadmap, includes some granular silicon | [7], Table 6, p. 15, and p. 13 |
| 54 | Whole site, *calculated* | 1,893 GWh in 2024 over 35,000 t/a of capacity; includes two chlor-alkali plants | [6] |
| 100 to 150 | Conventional TCS process, scope not stated | Reported in 1984 to 1986 | [1], p. 62 |

**Design values: 40 kWh/kg for deposition and 13 kWh/kg for everything else** (**ASSUMED**, set at the limits for new plants [5]).

Scaling: 53 kWh/kg × 20,000,000 kg/a = 1,060 GWh/a. Over 8,000 h this is 132.5 MW on average, of which deposition takes 40/53, or 100 MW.

Four cautions:

- **The OCI figure is an indicator, not a consumption factor.** Its output in 2024 is not published in [6]. Lower output than capacity would raise the figure; taking out the chlor-alkali plants would lower it.
- **The 13 kWh/kg is tight.** Reference [7] gives 9 for TCS synthesis and 16 for gas recovery, hydrogen by electrolysis, scrubbing and site services (Table 5, p. 14), 25 in total. With 40 for deposition that is 65 kWh/kg.
- **Do not mix vintages.** The recycle flows come from a 1986 study, when plants used 100 to 150 kWh/kg. Fast deposition can need much more gas. One patent claims less than 40 kWh/kg at 460 kg/h of chlorosilane per m² of rod surface and more than 1.6 mm/h ([4], 6:8–12 and 6:27–33). At exactly 1.6 mm/h of radial growth (**ASSUMED** reading) and 2.275 g/cm³ (6:51), that is 3.64 kg of silicon deposited per 97.3 kg fed, a yield of only 3.7% (*calculated*). The real yield is higher by an unknown amount. A modern plant may therefore circulate more than 41 kg of TCS. **This is the weakest link in the brief.**
- **The scope of the Chinese whole-plant figure is OPEN**, in particular whether it includes purchased steam.

**Heat.** Reference [7] states that 70 to 85% of the deposition power can be recovered and that this covers distillation (Table 5, p. 14). *Calculated* at 40 kWh/kg: 28 to 34 kWh, or 101 to 122 MJ per kg of product. Whether that carries all columns depends on the reflux, so steam demand stays **OPEN** until the columns are designed.

**Electronic grade.** [7] estimates 92 to 124 kWh/kg for 2025 (p. 24). Slower growth, 1.0 instead of 1.9 mm/h, raises deposition from 35 to about 66 kWh/kg (p. 19). The study was commissioned by Wacker, a producer of that grade.

## Water, waste and emissions

- **Water.** OCI used 5,516,000 m³ in 2024 and discharges about 3,144 m³/d of industrial wastewater [6]. *Calculated* over capacity: 158 and 33 m³/t. Both cover the whole site with its chlor-alkali plants.
- **Scrubber liquor.** It carries 0.53 kg of sodium chloride and 0.18 kg of silica per kg of product, the salt being 10.6 kt/a (*calculated*). Its treatment is outside the boundary.
- **Solids.** Silicon dust, metal chlorides and the silica from that liquor, 0.28 kg/kg in total before water (*calculated*). OCI sends alkaline sludge from wastewater treatment to its own landfill [6].
- **Direct process CO2.** None from the reactions above. Emissions follow the electricity and the silicon feed.
- **Nitrogen, cooling and refrigeration.** All are needed inside the boundary; amounts are **OPEN**.

## Hazards

A hazard study is **not done**. What the sources show:

- **The hydrochlorination reactor has failed with loss of life.** An upset in one of these units at Bintulu on 14 August 2024 injured ten people, and two of them died later [10]. The lender's review records a fatal accident in 2024 and an explosion in 2025, and asks for new risk studies [6]. The unit combines hot silicon powder, hydrogen and chlorosilanes under pressure.
- **Regulated quantities in the United States: applicability OPEN.** Both rules compare a threshold with the quantity *held in a process*, not with a flow. The accident prevention rule (40 CFR 68.130) lists 10,000 lb for TCS and for dichlorosilane, and 5,000 lb for dry HCl. Process safety management (29 CFR 1910.119, Appendix A) lists 5,000 lb for TCS and 2,500 lb for dichlorosilane [11]. This brief has no inventory estimate for vessels, columns and storage, so it draws no conclusion.
- **Water ingress** releases HCl and hydrogen from TCS (see the scrubber reaction). Dichlorosilane hazards are described in the [#1696 brief](1696-monosilane-disilane.md).
- **Etching** uses nitric and hydrofluoric acid at OCI [6].

## Links to the library

Flows are for 20,000 t/a (*calculated*). All fits are **unconfirmed**.

| Process or brief | Role | Fit |
| --- | --- | --- |
| `silicon-metal-1` | Silicon feed | 2,909 kg/h, 97% of its 3,000 kg/h. Grinding is missing; boron and phosphorus are not specified |
| `hydrogen-chloride-1` | HCl make-up, 881 kg/h | **Does not fit as it is**: its product is 33 wt% acid and this plant needs dry gas. Take the gas before its absorber, or add drying |
| `chlor-alkali-1` | Chlorine for that HCl; caustic soda for the scrubber | 6.9 kt/a of chlorine, about 7% of its 100 kt/a. NaOH 908 kg/h (7.3 kt/a, as 100%), about 6% of the 14,104 kg/h its cells make |
| `hydrogen-1`, `hydrogen-pem-electrolysis-1` | Hydrogen make-up, 158 kg/h | Small against both; `hydrogen-pem-electrolysis-1` makes 2,071 kg/h. Purity limits for deposition are **OPEN** |
| [Silicon tetrachloride, #1695](1695-silicon-tetrachloride.md) | Make-up instead of HCl, or outlet for surplus | 0.409 kg/kg as make-up. It leaves the hydrogenation step to #1148 |
| [Monosilane, #1696](1696-monosilane-disilane.md) | Takes TCS, returns STC with boron and phosphorus bleeds | This plant must accept those impurities; limits **OPEN** |
| [Ultrapure water, #815](815-ultrapure-water-semiconductor.md) | Rinse after etching | Electronic variant only |
| [Thin-film modules, #1660](1660-thin-film-pv-modules.md) | Neighbouring solar technology | No polysilicon link found in that brief |
| [Organofunctional silanes, #1704](1704-organofunctional-silanes.md), [ethyl silicate, #1705](1705-ethyl-silicate.md) | Users of TCS and STC | Possible outlets |
| [Crystalline-silicon modules, #1152](1152-crystalline-silicon-pv-modules.md) | **Main user**: starts with purchased polysilicon | Its 5 GWp/a site needs about 9,900 t/a, half of this plant (*calculated*). It expects the product specification from #1148; whether the solar grade above suits its n-type cells is **OPEN** |
| [#1235](https://github.com/ChemE-as-Code/process-library/issues/1235) | Semiconductor wafers, user of the electronic variant | Still an issue |

If STC is sold as a co-product, each kg costs 0.17 kg of silicon feed and 0.86 kg of HCl (*calculated* from the sensitivity table). The allocation rule is **OPEN**.

## Open points

1. **A modern deposition run** with TCS feed, hydrogen, growth rate, yield and power from one source. This would replace the 1986 recycle.
2. **Losses in a modern plant**: vent, slurry, dust and hydrogen. Ours are from 1986.
3. **Boron and phosphorus**: content of the feed, removal per step, purge size.
4. **Distillation duty** and whether recovered heat covers it.
5. **Hydrochlorination with HCl in the feed**: approach to equilibrium, and heat balance.
6. **Definition of whole-plant electricity** in [5], and OCI's output in 2024.
7. **Refrigeration, nitrogen, cooling water and scrubber water.**
8. **Inventory of TCS, dichlorosilane and HCl** per process and in storage, to decide which of the rules under Hazards apply.

**Next deliverable:** a block flow diagram with a converged recycle balance for Si, H2, HCl, SiH2Cl2, SiHCl3 and SiCl4, followed by a column design to settle point 4. Accepting this brief stays with the maintainer.

**Priority.** The evidence supports raising #1148 from **P3 to P2**: rod deposition from TCS is recorded at two operating plants and the tetrachloride return at one of them (OCI) [6, 8], a balance with stated gaps exists, electricity has recent sources, and five existing briefs (#1152, #1695, #1696, #1704, #1705) and issue #1235 connect to it. The missing modern deposition run argues against P1. The decision is the maintainer's.

## Source register

Web sources were read on 2026-12-30. Only facts and numbers are used, in our own words and tables.

| No. | Source | Reuse terms and use |
| --- | --- | --- |
| [1] | Y. Shimizu (Osaka Titanium), *Economics of Polysilicon Process: A View from Japan*, in JPL Proceedings of the Flat-Plate Solar Array Project Workshop on Low-Cost Polysilicon, 1986, pp. 57–78, [NTRS 19860017210](https://ntrs.nasa.gov/citations/19860017210) | NTRS record: public use permitted. The author is not a US government employee, so nothing is reproduced. Figures and Table 1 read on the page images |
| [2] | J. Y. P. Mui (Solarelectronics), *Investigation of the Hydrochlorination of SiCl4*, final report, 1983, DOE/JPL-956061-7, [NTRS 19830025051](https://ntrs.nasa.gov/citations/19830025051) | NTRS record: public use permitted; contractor report. Table XX read on the page image. Laboratory reactor |
| [3] | T. V. Kritskaya et al., *Methods of trichlorosilane synthesis for polycrystalline silicon production. Part 2: Hydrochlorination and redistribution*, Modern Electronic Materials 7(2), 33–43, 2021, [doi:10.3897/j.moem.7.2.65572](https://doi.org/10.3897/j.moem.7.2.65572) | CC BY 4.0. A review; its numbers come from other work |
| [4] | [US 8,398,946 B2](https://patents.google.com/patent/US8398946B2/en), *Polycrystalline silicon and method for the production thereof*, 2013 | US patent; the [USPTO terms](https://www.uspto.gov/terms-use-uspto-websites) say patent text is typically free of copyright. Cited as column:line. Inventors' claims, not plant data |
| [5] | Ministry of Industry and Information Technology of China, *Specification Conditions for the Photovoltaic Manufacturing Industry (2024 edition)*, November 2024, in Chinese, [copy](https://www.nmgxny.com/static/upload/file/20241121/1732172962193372.pdf) | Official administrative document, which Article 5 of the Chinese Copyright Law leaves outside copyright. Read from a copy, not the ministry's site. The text calls itself guidance, not a mandatory permit |
| [6] | International Finance Corporation, *Environmental and Social Review Summary, project 51013, OCI TerraSus*, disclosed 30 January 2026, [page](https://disclosures.ifc.org/project-detail/ESRS/51013/oci-terrasus-loan) | Reuse terms not established; facts only |
| [7] | P. Brailovsky, E. Gervais, S. Nold (Fraunhofer ISE), *Analysis of the Electricity Consumption for the Production of Electronic-Grade Polysilicon*, 18 August 2025, [PDF](https://www.ise.fraunhofer.de/content/dam/ise/en/documents/publications/studies/25_en_ISE_Report_Analysis-of-the-Electricity-Consumption-for-the-Production-of-Electronic-Grade-Polysilicon.pdf) | No open licence shown; facts only. Commissioned by Wacker. The design electricity does not rest on it; the grade limits do |
| [8] | [`deployments/polysilicon.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/deployments/polysilicon.yaml): Wacker Charleston, REC Silicon Moses Lake, OCI TerraSus Bintulu | Library record with its own sources, which were not read again here except [6] |
| [9] | [US 9,394,180 B2](https://patents.google.com/patent/US9394180B2/en), *Production of polycrystalline silicon in substantially closed-loop systems*, 2016 | As [4]. Make-up ratio only |
| [10] | Bernreuter Research, *The accident at OCIM's polysilicon plant shouts for more safety*, [article](https://www.bernreuter.com/newsroom/polysilicon-news/article/the-accident-at-ocim-s-polysilicon-plant-shouts-for-more-safety/) | All rights reserved; facts of the accident only |
| [11] | [40 CFR 68.130](https://www.ecfr.gov/current/title-40/section-68.130) and [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), Appendix A | US federal regulations, public domain |
| [12] | [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table` | MIT. Atomic masses for every calculation: Si 28.0855, H 1.00794, Cl 35.453, Na 22.98977, O 15.9994, Fe 55.845, Al 26.98154, Ca 40.078 |

**Set aside, no values used**

- IEA PVPS, *Life Cycle Inventories and Life Cycle Assessments of Photovoltaic Systems*, T12-19:2020, ISBN 978-3-907281-14-7. Its polysilicon data go back to an environmental report of 2002, and it shares authors with the photovoltaic data of a licensed database.
- The IEA PVPS inventory of 2026, whose notice forbids data mining.
- ProBas and HiQLCD, named in #1148: not opened.
- Ullmann's Encyclopedia, articles [Silicon](https://doi.org/10.1002/14356007.a23_721.pub2) and [Silicon Compounds, Inorganic](https://doi.org/10.1002/14356007.a24_001): not read here. Only the scope notes in #1148 were used, without numbers.
