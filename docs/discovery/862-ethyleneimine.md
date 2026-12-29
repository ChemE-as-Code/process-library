# Aziridines: ethyleneimine by gas-phase dehydration of monoethanolamine

**Reference case proposed for [#862](https://github.com/ChemE-as-Code/process-library/issues/862)**: 1 t of
distilled ethyleneimine (aziridine, EI, CAS 151-56-4), made from monoethanolamine (MEA) over a fixed
oxide catalyst under vacuum, with the unconverted MEA recycled. The parent trackers are
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) (process development) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) (future-process catalogue).

This is an unreviewed brief. **No process ID is selected or reserved**, nothing is added to
`coverage.yaml`, `lci/` or the schemas, and **calculation maturity and review are not assessed**.
Numbers in parentheses such as (1) point to the [source register](#source-register). Every value
without a source is **ASSUMED**, *calculated* here, or **OPEN**.

**Main results:**

- **Route: catalytic gas-phase dehydration.** It is the only route with a sourced plant size: 3,000 t/a,
  started in autumn 1990 (6, p. 1216). The competing sulfate-ester (Wenker) route is also in
  production (7), but no open tonnage was found for it.
- **About 1,860 kg of MEA per tonne of EI** (76% of theory), of which 1,803 kg reacts and 59 kg is assumed
  lost in the residue. The range from the unidentified by-product is 1,690 to 1,860 kg.
- **The reactor converts only about 42% of the MEA per pass**, so some 4.2 t of MEA is vaporised for each
  tonne of EI. That recycle, and the four vacuum columns behind it, is the engineering content of
  this process. Its energy use is **OPEN**.
- **No salt.** The outlets are an acetaldehyde-bearing water stream (about 540 kg/t), a heavy residue and
  light amines. The Wenker route would make at least 4.1 t of sodium sulfate per tonne of EI at 80% yield.
- **The feed is covered**: `ethanolamines-1` makes MEA.
- **The monomer looks mostly captive.** The two producers named in (7) turn it into
  polyethyleneimine. The polymer is a separate scope and is explicitly **out** here.

## Why this product

"Aziridines" is a family of three-membered cyclic amines. The brief takes its parent compound.

| Candidate | Decision |
| --- | --- |
| **Ethyleneimine** | **Reference.** The compound with a documented plant and complete patent examples for reaction and distillation |
| 2-Methylaziridine (propyleneimine) | Out. Made by the same patents from monoisopropanolamine (1, Example 16, col. 15, l. 50 to col. 16, l. 28); no plant found, and the library has no isopropanolamine feed |
| Polyethyleneimine (PEI) | **Out, separate scope.** It is the main outlet, made by ring-opening polymerisation of EI (7, Introduction). A PEI entry would take this product as its feed |
| Polyfunctional aziridine crosslinkers | Out. Derivatives of the monomer; no balance collected |

### Is the monomer sold?

| Evidence | What it shows | Source |
| --- | --- | --- |
| Japan, fiscal year 2009 | 162 t manufactured (as shipments) plus imported. The figure **excludes use within the same site**. For 2010 and 2011 the figure is withheld because there were at most two notifiers | (8), p. 2, Table 1.1 |
| Uses given with it | Feedstock for other chemicals such as agrochemicals, and for polyethyleneimine | (8), p. 2 |
| Producer's own account | EI is a raw material for the company's PEI and other polymers | (9) |
| Transport rule | US rules list "Ethyleneimine, stabilized", UN 1185, packing group I, class 6.1 with subsidiary hazard 3. Carriage by passenger and cargo aircraft is forbidden | (10) |

So some monomer did leave the producing sites, but 162 t is small beside the 3,000 t/a at which the plant
started in 1990. That comparison sets a shipment figure against a capacity from another year, so it
**suggests, and does not prove, mostly captive use**. A process entry should treat EI as an intermediate
delivered over the fence. No open sales specification or price was found.

## Routes and demonstrated scale

| Route | Demonstrated scale | Salt | Decision |
| --- | --- | --- | --- |
| **MEA → EI + water, gas phase, fixed catalyst** | **3,000 t/a**, Kawasaki, Japan, first commercial operation in autumn 1990 and running when the 1993 paper was written (6, p. 1216). The company's undated page says the facility was completed in October 1990 and is still in use (9). Pilot plant: 10 to 20 times the bench scale (6, p. 1215) | None | **Reference** |
| MEA + sulfuric acid → 2-aminoethyl hydrogen sulfate; ring closure with caustic soda (Wenker) | In production at BASF (7, Introduction); **tonnage OPEN**. The Kawasaki producer also ran a liquid-phase process commercially from 1969 and gives its waste liquid as the reason for the change (9) | Sodium sulfate | Not selected; compared below |
| MEA + hydrochloric acid → 2-chloroethylamine hydrochloride; ring closure with caustic soda | One batch example at 70–75% of theory on MEA (5, p. 2, left column); no plant found | Sodium chloride | Out |

**Why the gas-phase route.** It has the sourced plant size, it needs no acid or caustic, and its patents
give a gas composition at the reactor outlet and compositions around four distillation columns. The
Wenker patent found (4) gives operating ranges but **no worked example**.

**What speaks against it.** The producer itself first declined the process: the page (9) names high
capital and utility costs, and records that capital cost had to be halved before it was built. An
energy balance is therefore the first thing a Tier 1 entry has to add.

## Boundary

**Inside:** MEA receipt and vaporisation; the vacuum reactor and its periodic regeneration with air;
absorption of the reaction gas in MEA; the vacuum system; light-amine removal; EI distillation; MEA
recovery, including release of acetaldehyde; MEA purification with a heavy residue; product
stabilisation and storage.

**Outside:** manufacture of MEA (`ethanolamines-1`) and of the catalyst; treatment of the aqueous
stream, vents and residue; polymerisation to PEI; all other derivatives and downstream uses.

```text
fresh MEA ──> vaporiser ──> reactor ──────> absorber ──> column 1 ──> column 2 ──> column 3 ──> EI
    ^         (vacuum)      390-420 °C      MEA wash     400 hPa      760 hPa      400 hPa    99.80 %
    │                       air/N2 regen.      ^            │            │            │
    │                                          │            │            v            │
    │                                          │            │       light amines       │
    │                                          │            └──────────┬──────────────┘
    │                                          │                       v
    │                                          │                   column 4 ──> water, acetaldehyde
    │                                          │                   200 hPa
    │                                          │                       │
    └──────────────── recovered MEA ───────────┴──────── MEA purification ──> heavy residue
```

Columns 1 to 4 and their pressures are those of (2); the MEA purification column with a tar outlet
is shown in the producer's flow sheet (6, p. 1216, Fig. 14).

## Reported operation

### Reaction

| Item | Value | Location |
| --- | --- | --- |
| Catalyst, reference | Oxides of Al, P and Ba, atomic ratio 1 : 1 : 0.2, 5 mm pellets | (3), col. 9, l. 11–21 |
| Conditions, reference | 420 °C; 100 mmHg (133 hPa) at the outlet; space velocity 400 h⁻¹; undiluted MEA; 1 L of catalyst in a 25 mm tube | (3), col. 9, l. 24–30; (1), Example 17, col. 16, l. 35–38 |
| Outlet gas, vol% | MEA 42.4, EI 24.7, water 27.1, acetaldehyde 1.8, small amounts of ammonia and MEA dimer | (1), col. 16, l. 38–43. (3), col. 9, l. 30–34 repeats it with MEA 42.2 |
| EI obtained | 267 g/h at 98.3% purity, 99.0% of the EI formed | (1), col. 16, l. 62–65 |
| Same catalyst, higher pressure | 400 mmHg, 1,000 h⁻¹: MEA 67.6, EI 12.7, water 15.6, acetaldehyde 1.35 vol%; 291 g/h at 98.1% | (1), Example 15, col. 15, l. 18–45 |
| General range | 300–500 °C, preferably 350–450 °C; 20–400 hPa when under vacuum | (2), col. 4, l. 29–34 |
| Longest catalyst test found | Si–Ba–Cs–B–Sn oxide, 370 °C, 5% MEA in nitrogen: 57.0% conversion and 89.2% selectivity after 1,000 h | (11), Example 15, col. 10, l. 10; dilution from Example 1, col. 4, l. 7–10 |
| Regeneration | Carbon deposit burnt off at fixed intervals with a gas containing air | (6), p. 1216; interval **OPEN** |
| Fouling | Tar blocks the outlet line when it is held at 150 °C; none was seen in one week at 340 °C. The claim is to keep it at 200 °C or above | (3), col. 9, l. 39–48; col. 9, l. 53 to col. 10, l. 5 |

**One inconsistency in the source.** Example 17 of (1) says the pressure and space velocity were changed
"from" 500 mmHg and 100 h⁻¹, but the Example 15 it refers to states 400 mmHg and 1,000 h⁻¹. The
production rate of Example 15 supports 1,000 h⁻¹ (279 g/h *calculated* against 285 g/h of EI reported).
The values for Example 17 itself are confirmed by (3).

### Separation

All from (2), Example 1, a continuous four-column unit fed with 2 kg/h and run for one month (col. 7, l.
38 to col. 8, l. 41). Its reactor used a different catalyst (Li–P oxide, 390 °C).

| Point | Pressure, top / bottom temperature | Composition, mass% |
| --- | --- | --- |
| Liquid from the absorber | — | EI 22.05, MEA 52.79, water 10.89, Schiff base 5.20, light amines 0.91, acetaldehyde 0.01, other 8.15 |
| Column 1 | 400 hPa, 40 / 110 °C | Top: EI 95.82, light amines 4.18. Bottom: MEA 68.55, water 14.15, Schiff base 6.76, other 10.64 |
| Column 2, after adding MEA | 760 hPa, 45 / 60 °C | Top: light amines. Bottom: EI 81.25, MEA 17.86, other amines 0.89 |
| Column 3 | 400 hPa, 40 / 130 °C | Top: **EI 99.80**. Bottom: MEA with 2.30 EI |
| Column 4, fed with the bottoms of 1 and 3 | 200 hPa, 70 / 130 °C | Top: water 63.5, acetaldehyde 18.01, EI 1.00, other 17.94. Bottom: MEA 88.08, Schiff base 0.83, other 11.09 |

**Why MEA is the absorbent.** The by-product acetaldehyde would react with EI. MEA binds it first, as a
Schiff base (N-ethylidene-2-aminoethanol), and an amine also slows the polymerisation of EI (1, col.
3, l. 39–50). In column 4 water splits the Schiff base again, which returns the MEA and sends the
acetaldehyde overhead (2, col. 6, l. 19–40). Purification and recovery need **separate vacuum systems**:
with a common pump, solids formed from amines and acetaldehyde stopped the unit after seven hours (2,
col. 8, l. 43–59).

## Proposed basis

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of distilled EI, 99.80 mass% | Purity: (2), col. 8, l. 11 |
| Rest of the product (0.20%) | Light amines | **ASSUMED**; (2) does not say |
| Stabiliser | The transport name requires a stabilised product (10). Substance and dose are **OPEN** | (1) shows that amines inhibit polymerisation in the process, not what the sold product contains |
| Capacity | 3,000 t/a | (6), p. 1216 |
| Operating hours | 8,000 h/a | **ASSUMED**; gives 375 kg/h, or 342 kg/h at 8,760 h/a |
| Feed | MEA from `ethanolamines-1` (99.7 mass%), counted as pure | Purity from that entry, unreviewed; counting it as pure is **ASSUMED** |
| Reaction | 420 °C, 133 hPa at the outlet, 400 h⁻¹, undiluted | (1), (3) as above |
| Conversion per pass | 42.5 mol% | *Calculated* below |
| Selectivity to EI | 78.9 mol% (range 78.9–85.5) | *Calculated* below |
| EI recovery in distillation | 99.5% | *Calculated* below from (2); (1) reports 99.0% |
| MEA in the heavy residue | 20 mass% | **ASSUMED**; sensitivity below |
| Catalyst volume | About 1.4 m³ | *Calculated*: 376 kg/h of EI formed at 0.265 kg/h per litre, the rate of (1), Example 17. No allowance for regeneration, ageing or a larger tube |
| Site | Generic, next to an ethanolamines or PEI plant | **ASSUMED** |
| Steam, electricity, cooling, catalyst use | — | **OPEN** |

## Material balance

Molar masses from the `chemicals` package (12): EI 43.068, MEA 61.083, water 18.015, ammonia 17.031,
acetaldehyde 44.053, 2-(2-aminoethylamino)ethanol 104.151, Schiff base 87.120 g/mol.

| No. | Reaction | Note |
| --- | --- | --- |
| R1 | C₂H₇NO → C₂H₅N + H₂O | MEA to EI |
| R2 | C₂H₇NO → C₂H₄O + NH₃ | MEA to acetaldehyde |
| R3 | 2 C₂H₇NO → C₄H₁₂N₂O + H₂O | "Dimerised product" of MEA, counted as 2-(2-aminoethylamino)ethanol: **ASSUMED** |

### Step 1: conversion and selectivity from the outlet gas

(1) gives the gas but not the conversion. Basis: 100 volumes of gas of Example 17.

| Quantity | Arithmetic | Result |
| --- | --- | ---: |
| Water beyond R1 | 27.1 − 24.7 | 2.4 |
| Dimer, one per water in R3 | | 2.4 |
| MEA consumed | 24.7 + 1.8 + 2 × 2.4 | 31.3 |
| MEA fed | 42.4 + 31.3 | 73.7 |
| **Conversion** | 31.3 / 73.7 | **42.5%** |
| **Selectivity** | 24.7 / 31.3 | **78.9%** |
| **Yield per pass** | 24.7 / 73.7 | **33.5%** |

Two checks that were not used in the calculation:

- **Gas total**: 42.4 + 24.7 + 27.1 + 1.8 + 1.8 (ammonia, equal to acetaldehyde by R2) + 2.4 = **100.2** vol%.
- **Production rate**: 267 g/h × 0.983 / 0.99 = 265 g/h of EI formed, or 6.16 mol/h. The feed is
  1 L × 400 h⁻¹ / 22.414 = 17.85 mol/h (space velocity taken at 0 °C and 1 atm, **ASSUMED**). The yield per
  pass is then **34.5%**, 1 point above the table.

If the by-product were piperazine (2 MEA → C₄H₁₀N₂ + 2 H₂O) instead, the same steps give 40.5%
conversion, **85.5%** selectivity, 34.6% per pass and a gas total of 99.0%. The rate check favours this
case and the gas total the first one, so the by-product's identity stays **OPEN**. The reference uses the
lower selectivity.

### Step 2: does the distillation example close?

Example 1 of (2), recomputed from its compositions at 2,000 g/h.

| Section | Arithmetic | Finding |
| --- | --- | --- |
| Column 1 | EI 441.0 g/h; top 441.0 / 0.9582 = 460.2; bottom by difference 1,539.8 | Bottom recomputed: MEA 1,055.5 against 1,055.8 fed, water 217.9 / 217.8, Schiff base 104.1 / 104.0, other 163.8 / 163.0. **Closes within 1%** |
| Column 3 | MEA added 96.9; bottom 96.9 / 0.977 = 99.2, holding 2.3 of EI | EI to product 438.7, or **99.5% of the feed** |
| Column 4 feed | 1,539.8 + 99.2 = 1,639.0 | MEA 70.3% against 69.66% stated, water 13.3 / 13.2, Schiff base 6.35 / 6.31 |
| Column 4, acetaldehyde | MEA and Schiff base balances give 1,382 g/h of bottom, 257 of top and 1.06 mol/h of Schiff base split | Acetaldehyde 46.8 released against 46.2 in the top. **Closes within 2%** |
| Column 4, water and "other" | 217.8 fed − 19.1 used to split the Schiff base = 198.7 expected | Only 162.9 in the top: **35.8 g/h of water missing**. "Other" is 199.3 out against 163.0 in: **36.3 g/h too much**. The two offset each other; the source does not explain it |
| Light amines | 18.2 fed | 4.8 leave column 2 with the EI, 0.9 fits in the product. The rest of the split is **OPEN** |

The example supports the EI recovery and the acetaldehyde outlet. It does **not** settle how much heavy
by-product leaves with the water, nor the composition of "other".

It also gives an independent look at the reaction: 0.117 mol of acetaldehyde per mol of EI, against 0.073
in Example 17 of (1). The catalysts differ, so the acetaldehyde load is a catalyst choice.

### Step 3: closed process balance

Basis: 1,000 kg of product (998 kg of EI), steady state, recovered MEA returned to the vaporiser. The
ratios are those of step 1.

| Quantity | Arithmetic | kmol |
| --- | --- | ---: |
| EI in the product | 998 / 43.068 | 23.173 |
| EI formed | 23.173 / 0.995 | 23.289 |
| Acetaldehyde, and ammonia | 23.289 × 1.8 / 24.7 | 1.697 |
| Dimer | 23.289 × 2.4 / 24.7 | 2.263 |
| Water | 23.289 + 2.263 | 25.552 |
| MEA consumed | 23.289 + 1.697 + 2 × 2.263 | 29.512 (1,802.7 kg) |
| MEA in the residue | 235.7 kg of dimer × 0.20 / 0.80 | 0.964 (58.9 kg) |

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Fresh MEA | 1,861.6 | **Product** (998.0 EI, 2.0 light amines) | **1,000.0** |
| | | Light amines to vent treatment, counted as ammonia | 26.9 |
| | | Aqueous overhead: water | 460.3 |
| | | Aqueous overhead: acetaldehyde | 74.8 |
| | | Aqueous overhead: EI lost | 5.0 |
| | | Heavy residue: dimer | 235.7 |
| | | Heavy residue: MEA | 58.9 |
| **Total** | **1,861.6** | **Total** | **1,861.6** |

**Residual: 0.0 kg/t, by construction.** All outlets are built from the same reactions, so this tests the
arithmetic, not a plant. The evidence is in the open checks of steps 1 and 2.

**The reactor loop**, on the same basis:

| Stream | kg/t |
| --- | ---: |
| MEA to the vaporiser (1,861.6 fresh + 2,383.1 recycled) | 4,244.7 |
| Reactor outlet: MEA 2,442.0, EI 1,003.0, water 460.3, dimer 235.7, acetaldehyde 74.8, ammonia 28.9 | 4,244.7 |
| MEA recovered (2,442.0 − 58.9 to residue) | 2,383.1 |

**ASSUMED** in this balance: one steady state built from two patents with different catalysts; recovered
MEA free of water; all acetaldehyde released and none returned as Schiff base; all dimer in the
residue; no loss of MEA in the water or during regeneration; no water added to column 4; the 2.0 kg of
light amines in the product drawn from the ammonia. The MEA that circulates through the absorber is extra
to the loop and is not included. Without a residue outlet the heavies would build up: the recovered MEA
in (2) already carries 11.09% of "other substances".

### Sensitivity

| Case | Fresh MEA, kg/t | Heavies, kg/t |
| --- | ---: | ---: |
| Theory, no losses | 1,415 | 0 |
| By-product is piperazine, 85.5% selectivity | 1,689 | 98 |
| **Reference: 78.9% selectivity, 20% MEA in the residue** | **1,862** | **236** |
| Reference with 10% MEA in the residue | 1,829 | 236 |
| Reference with 40% MEA in the residue | 1,960 | 236 |

At the 89.2% selectivity of (11) the MEA *reacted* would be 1,595 kg/t. That catalyst was tested on dilute
MEA in nitrogen, which the producer gave up: the company's page (9) traces a loss of MEA to the carrier gas,
and (1, col. 6, l. 39–52) names product loss and off-gas treatment. It is a target, not a design value.

### Comparison: the Wenker route

*Calculated* from stoichiometry with the yield floor of (4): at least 80% on the ester (col. 5, l. 3–4).
The sulfation is taken as complete, which is **ASSUMED**; its real yield is **OPEN**.

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| MEA, 23.173 / 0.80 = 28.966 kmol | 1,769.3 | EI in the product | 998.0 |
| Sulfuric acid (100%), 1 mol/mol | 2,840.9 | Organic by-products, counted as uncollected EI | 249.5 |
| Caustic soda (100%), 2 mol/mol | 2,317.1 | **Sodium sulfate** | **4,114.4** |
| | | Water formed, 3 mol/mol | 1,565.5 |
| **Total** | **6,927.4** | **Total** | **6,927.4** |

The balance closes by construction (rounded lines re-add to within 0.1) and excludes process water and excess caustic. At 100% yield the salt
would still be 3,292 kg/t. The reaction solution holds 10–25 mass% of the ester's sodium salt (4, col. 2, l.
33–36), so 4,725 kg of that salt means **19 to 47 t of solution per tonne of EI** to be heated to 160–210 °C (4,
col. 2, l. 42–43). The effluent carries the sulfate, excess caustic and organic by-products (4, col. 5, l. 1–3).

The two routes use similar amounts of MEA on these figures. **The difference is 5.2 t of acid and caustic
and 4.1 t of salt, against the energy of a vacuum recycle loop.** Which one has the lower footprint
cannot be said until that energy is known.

## Hazards

**Not assessed.** Reactivity and toxicity data would need an engineering review before any entry. What the
sources state:

- US workplace rules list ethyleneimine among their regulated carcinogens, for mixtures of 1.0% or more. They
  require it to be labelled for cancer, mutagenicity, skin and eye, liver and kidney effects, acute toxicity
  and flammability (13).
- US accident-prevention rules set a threshold quantity of 10,000 lb (4,536 kg) for it (14). The reference
  plant makes that amount in about 12 hours.
- EI polymerises. (1, col. 4, l. 34–38) reports it when the gas is absorbed in water without enough amine;
  (5, p. 2, left column) describes a sudden, violent polymerisation started by 2-chloroethylamine.
- The reactor runs under vacuum above 400 °C with organic vapour and is regenerated with air.

**OPEN:** the runaway behaviour and storage limits of EI, the stabiliser, air ingress and the changeover to
regeneration, vent scrubbing, materials, and the treatment of the aqueous acetaldehyde stream and residue.

## Library interfaces and overlap

Checked on 2026-12-29 against `main` at commit `f0580d63a`.

| Entry or brief | Relation |
| --- | --- |
| `ethanolamines-1` (#589) | **Feed supplier.** `coverage.yaml` entry `ethanolamines`. Makes MEA by ethylene oxide and ammonia; does not make EI |
| `ethyleneamines-1` | Uses the same feed by another reaction: reductive amination with ammonia and hydrogen. Makes 2-(2-aminoethylamino)ethanol and piperazine, the two candidates for the heavy by-product here. Does not make EI |
| `morpholine-1` | Gas-phase amination of diethylene glycol. Shares only the type of equipment (fixed bed, vacuum amine column). Does not make EI |
| `sodium-hypophosphite-1` | No shared product, feed or step. Does not make EI |
| [Polyurethane dispersions](1517-polyurethane-dispersions.md) (#1517) | Names aziridine crosslinkers as an additive; a possible downstream use, outside this boundary |

**Checked and not found:** no `coverage.yaml` entry, process or discovery brief covers ethyleneimine,
2-methylaziridine or polyethyleneimine as a product.

## Open questions

1. **Energy**: duties for vaporising 4.2 t of MEA per tonne, the reactor, four columns, the MEA purification
   and the vacuum system. The heat of R1 is also needed.
2. **The heavy by-product**: identity, amount and how much MEA leaves with it. It moves the feed
   by about 270 kg/t.
3. **Catalyst**: life, regeneration interval, loss of activity and make-up for the plant's catalyst. The
   patents name several; none is identified as the one in the plant.
4. **The missing 36 g/h of water** in column 4 of (2), and the split of the light amines.
5. **Vapour–liquid data** for EI, water and MEA, including the Schiff base equilibrium. None was found openly.
6. **Stabiliser, sales specification and price.**
7. **Scale**: a present-day capacity for the gas-phase plant and any tonnage for the Wenker route.
8. **Hazards**, as listed above.

**For a Tier 1 entry**, points 1 to 3 need sourced or clearly assumed values, and the wastewater and residue
need a named treatment. **For Tier 2**, point 5 is also needed, with a simulated recycle and columns. If the
polymer is wanted as the saleable product, PEI should get its own scope with this process as its supplier.

## Source register

Accessed 2026-12-29. A patent example shows what was tried, not what a plant runs. US patent text and
drawings are typically free of copyright under the
[USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites), except the notices of 37 CFR
1.71(d)/(e) and 1.84(s). Column and line numbers follow the printed margin markers.

| No. | Source | Used for | Reuse status |
| ---: | --- | --- | --- |
| 1 | [US 4,966,980](https://patentimages.storage.googleapis.com/pdfs/US4966980.pdf), *Process for producing aziridines*, T. Kamei, Y. Shimasaki, H. Tsuneki, K. Yamamoto, Y. Morimoto and M. Ueshima, granted 30 October 1990 | **Reference reaction** (Example 17), Example 15, role of the amine | US patent |
| 2 | [US 6,924,378 B2](https://patentimages.storage.googleapis.com/pdfs/US6924378.pdf), *Method for production of aziridines and N-vinylamides*, Y. Oka and K. Takematsu, Nippon Shokubai, granted 2 August 2005 | **Reference separation** (Example 1), vacuum arrangement | US patent |
| 3 | [US 6,566,534 B2](https://patentimages.storage.googleapis.com/pdfs/US6566534.pdf), *Processes for the preparation of aziridine compounds and vapor-phase reaction processes*, Y. Oka and K. Takematsu, Nippon Shokubai, granted 20 May 2003 | Catalyst, repeat of the reference reaction, fouling | US patent |
| 4 | [US 7,683,216 B2](https://patentimages.storage.googleapis.com/pdfs/US7683216.pdf), *Continuous process for the preparation of alkyleneimines*, T. Knebel, G. Saas, W. Schreieck, H. Schroeder and M. Winter, BASF SE, granted 23 March 2010 | Wenker ring closure: yield floor, concentration, temperature, effluent | US patent |
| 5 | [US 2,212,146](https://patentimages.storage.googleapis.com/pdfs/US2212146.pdf), *Preparation of alpha-alkylenimines, e.g., ethylenimine*, G. J. Berchet, E. I. du Pont de Nemours, granted 20 August 1940 | Chloroethylamine route: yield, polymerisation warning | US patent |
| 6 | H. Tsuneki, Y. Shimasaki, K. Ariyosi, Y. Morimoto and M. Ueshima, *Development of Process for Ethylenimine Production* (in Japanese), Nippon Kagaku Kaishi 1993 (11) 1209–1216, [doi:10.1246/nikkashi.1993.1209](https://doi.org/10.1246/nikkashi.1993.1209) | **Plant scale and start**, pilot scale, regeneration, order of the columns (pp. 1215–1216) | Chemical Society of Japan copyright, free access, no open licence. Single facts restated; its catalyst data are not used |
| 7 | C. N. Brodie, M. J. Goodfellow, M. J. Andrews, A. E. Owen, M. Bühl and A. Kumar, *Direct synthesis of partially ethoxylated branched polyethylenimine from ethanolamine*, Nature Communications **15** (2024), [doi:10.1038/s41467-024-50403-z](https://doi.org/10.1038/s41467-024-50403-z), Introduction | The two producers and their routes; that both convert EI to PEI | CC BY 4.0 |
| 8 | Ministry of the Environment, Japan, *Environmental Risk Assessment of Chemicals, Volume 12*, [chapter on ethyleneimine](https://www.env.go.jp/content/900411120.pdf) (in Japanese), March 2014, p. 2 | Shipments and uses in Japan | [Public Data License 1.0](https://www.env.go.jp/mail.html), source to be named; restated by us |
| 9 | Nippon Shokubai, *Revolutionizing Ethyleneimine Production*, [company column](https://en.www.solution.shokubai.co.jp/column/001/), undated | Company's account of both processes, dates and reasons; captive use | Company copyright; single facts restated. Self-reported |
| 10 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table, entry UN 1185 | Transport name, class and air ban | US federal regulation, public domain |
| 11 | [US 4,841,060](https://patentimages.storage.googleapis.com/pdfs/US4841060.pdf), *Vapor-phase intramolecular dehydration reaction of alkanolamines*, Y. Hino, Y. Shimasaki and M. Ueshima, Nippon Shokubai, granted 20 June 1989 | 1,000 h catalyst test | US patent |
| 12 | [`chemicals` 1.5.2](https://pypi.org/project/chemicals/1.5.2/), Python package, Caleb Bell, 2024, function `MW` | Molar masses | MIT |
| 13 | [29 CFR 1910.1003](https://www.ecfr.gov/current/title-29/section-1910.1003), 13 carcinogens, paragraphs (a) and (e) | Workplace status | US federal regulation, public domain |
| 14 | [40 CFR 68.130](https://www.ecfr.gov/current/title-40/section-68.130), list of substances | Threshold quantity | US federal regulation, public domain |

**Set aside, no values taken.** The Ullmann article named in #862 and the corresponding Kirk-Othmer article:
leads only. The issue's own cross-reference comment is the only part relied on, for scope.
