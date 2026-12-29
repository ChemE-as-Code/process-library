# Chitosan from shrimp shell

[Issue #904](https://github.com/ChemE-as-Code/process-library/issues/904) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: make technical-grade chitosan flake from wet shrimp shell by the chemical route: acid demineralisation, alkaline deproteinisation and deacetylation in hot concentrated caustic.** One Indian plant that runs this route has published its material and energy use under an open licence (1). Chitin is the intermediate. It can also be sold, as a second outlet after the first drying step.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne. DD is the degree of deacetylation: the share of chitin's acetyl groups that has been removed.

**Three results shape the case:**

- **Caustic is the main lever.** The plant uses 5.18 t of sodium hydroxide per t of chitosan for deacetylation, about 29 times what the reaction consumes. A patent example that reuses liquor needs 1.16 t of fresh caustic at the same chitin use.
- **The reported acid does not neutralise the reported caustic.** Before any calcium hydroxide precipitates, the gap is equivalent to 4.3 t of hydrogen chloride per t of chitosan; complete precipitation, an ideal limit, would still leave 2.6 t. The real demand, and how the plant meets it, are **OPEN**.
- **The route uses a lot of water.** Fresh water is 484 m³ per t of chitosan.

## Product and grade

Chitosan has CAS number 9012-76-4 (5). It is a family of polymers, not one compound.

| Property | Reference value | Source |
| --- | --- | --- |
| Form | White flakes, not ground | (2, col. 8, l. 50 to end) |
| DD | 83 mol%; limit at least 80% | Measured 82.85% (2, Table I); limit from (2, Table III) |
| Moisture | 9 wt%; limit below 10% | Measured 9.14% (2, Table I); limit from (2, Table III) |
| Ash | 0.1 wt%; limit 1% | Measured 0.097% (2, Table I); the limit is **ASSUMED** |
| Residual protein | Below 0.19 wt% | (2, Table I) |
| Molar mass or viscosity | **OPEN** | (2) reports 1.40 million g/mol by viscosity (Table I) but about 0.10 million by chromatography (Table II) |

The measured values belong to one trial batch made from 44 kg of shell (2, col. 8, l. 50 to end). They are **not** the specification of the Indian plant: (1) calls its product general-purpose chitosan, used for example in agriculture, and gives no DD, ash or moisture. Combining the two sources is **ASSUMED**.

**Why DD of at least 80%.** An older patent finds that 80–85% or more is needed for a product that dissolves in dilute acids (3, col. 1, ll. 34–39).

**Food grade is a later variant.** The EU novel-food entry read here covers chitosan extract from two fungi only, *Agaricus bisporus* and *Aspergillus niger*. It sets at most 3.0% ash, at most 10% loss on drying and 0–30% acetylation (5). The status of shellfish chitosan as food, and its allergen labelling, are **OPEN**.

## Routes and demonstrated scale

| Route | Industrial or pilot evidence | Laboratory evidence | Decision |
| --- | --- | --- | --- |
| **Shell, chemical, hot concentrated caustic** | **Industrial.** Mahtani Chitosan, Gujarat, India: 50 t/a of chitosan, from its own chitin (1, section 2.1). A second chain makes chitin from crab shell in China and chitosan in Europe; its capacity is not given (1, sections 2.1 and 3.3) | Conventional batch with full stage data (4, Table 1) | **Selected** |
| Same, with caustic reuse | 80 lb (36 kg) of chitin per batch, reusing liquor from an earlier batch (3, Examples 1 and 2). Use in a commercial plant today is **OPEN** | — | Main design option |
| Homogeneous deacetylation of dissolved alkali chitin | None found. A review calls the hot heterogeneous method the preferred one in industry (6, section 2.2) | Described in (6, section 2.2) | Not selected |
| Biological demineralisation and deproteinisation | 300 L fermentation, reported by a review (6, section 2.3); original paper not read. The report linked in the issue calls enzyme and fermentation routes not economically feasible at industrial scale (7, p. 18) | Protease treatment recovered 77% of the chitin, against 80% with alkali (8, Table 1) | Variant to watch |
| Enzymatic deacetylation | None found. Chemical methods dominate industry (6, section 7) | Scale **OPEN** | Not selected |
| Fungal biomass | Sold commercially, in smaller amounts than shell chitosan (9, abstract). One producer claims a capacity above 300 t/a (10); this is its own statement and was not verified | Yield of 5.5% of *A. niger* biomass at up to 89.6% purity (9, abstract) | Later variant, for non-animal and food grades |

**Deployment.** The selected route is commercial. The issue's own source says that both products are made commercially by chemical extraction from crab, shrimp and prawn waste, in a few industrial plants in the USA, Canada, Scandinavia and Asia (7, p. 18). World output was put at about 2,000 t/a in a 2005 market report cited by (1, section 1). That figure is old, and the current one is **OPEN**.

**Simulated plants are not evidence of scale.** Published flowsheet studies for Colombia assume far larger plants, for example 64,000 t/a of feed (11). They describe models, so their yields are not used here.

## Battery limits

**Functional unit:** 1 t of chitosan flake as sold, with 9 wt% moisture and 83 mol% DD.
**Capacity:** 50 t/a, the size of the plant in (1).

At that size the plant takes 2,310 t/a of wet shell and 24,190 m³/a of fresh water (*calculated* from the table below).

```text
wet shrimp shell ─►[1 Wash, crush]─►[2 Demineralise, HCl]─►[3 Deproteinise, dilute NaOH]
                                          │  │                        │
                                         CO2 └─ CaCl2 liquor          └─ protein liquor ─► sludge
                                                                      ▼
                        chitin (second outlet) ◄── [4 Press, dry chitin]
                                                                      ▼
              fresh NaOH 50% ─────────────────────►[5 Deacetylate, 40–50% NaOH, hot]
                    ▲                                                 │
                    └── reused liquor ◄─[6 Displacement wash]◄────────┘
                          │                         │
                          └─ sodium acetate         ▼
                                       [7 Wash, press, dry ≤ 65 °C]─► chitosan flake

all liquors and wash water ─►[8 Mix, neutralise, settle, biological treatment]─► discharge
```

This outline is our own arrangement of the steps in (1), (2) and (3).

| Step | Conditions with a source |
| --- | --- |
| 2 Demineralise | About 1 M acid at room temperature for 1 h, 4 L per kg of shell; the acid is metered over 20 min to limit foaming (2, col. 4, ll. 35–57) |
| 3 Deproteinise | 5% w/v caustic at about 70 °C for 6 h, 4 L per kg (2, col. 5, ll. 4–36) |
| 5 Deacetylate, hot | About 50 wt% caustic at about 100 °C for about 3 h, with 50 L per kg of chitin and liquor reuse (2, col. 6, ll. 37–63) |
| 5 Deacetylate, mild | 5 parts of 40% caustic per part of chitin, 70 °C, 72 h, air displaced by nitrogen (3, Example 1, col. 4) |
| 7 Dry | At most about 65 °C; hotter drying turns the product yellow (2, col. 7, ll. 18–22) |

**Order of steps 2 and 3.** Laboratory tests in (2, col. 6, ll. 10–17) favoured demineralising first. The plant in (1, section 2.1) lists the steps in the same order.

**Inside:** shell reception, all wet steps, both dryers, caustic reuse, effluent treatment on site.
**Outside:** shrimp processing, acid and caustic production, power, fuel, use or disposal of the sludge and calcium solids, grinding and medical purification. Bleaching and pigment (astaxanthin) recovery are left out.

**Odour.** Wet shell carries protein and spoils. Storage time, cooling and odour control are **OPEN**; no source here gives an emission.

### How the shell enters

Shell is not the product the fishery is run for: (1, section 2.2) treats the meat as the determining product. But the shell is not simply waste either. In Gujarat its other use is animal feed (1, section 2.2).

[`docs/system-model.md`](../system-model.md), section 3, counts a by-product sold for use as material recovery and cuts off at the point of recycling. On that rule the shell enters **without upstream burden**, and this process carries the haulage and everything after it. This assumes that the shrimp processor's dataset treats the shell the same way. That process (#1156) has no dataset yet, so the choice must be confirmed there; if the shell is priced as a co-product, allocation applies instead.

(1) uses another method: a consequential model with credits for displaced feed and fertiliser. Its impact results therefore do not fit this library's default model. They also rest on a licensed background database, so none are repeated here.

## Mass balance per tonne of chitosan

Atomic masses are from (12). The plant data are given per kg of chitin and scaled by 1.4 kg of chitin per kg of chitosan (1, section 3.2).

### What the plant reports

| Flow | Per kg chitin (1, section 3.2) | Chitosan step, per kg chitosan (1, section 3.2) | **Per t chitosan**, *calculated* |
| --- | ---: | ---: | ---: |
| Wet shell, 75% moisture | 33 kg | — | 46,200 kg |
| Hydrochloric acid, 32% | 8 kg | — | 11,200 kg |
| Sodium hydroxide | 1.3 kg | 5.18 kg | 7,000 kg |
| Fresh water | 167 L | 250 L | 483.8 m³ |
| Electricity | 1.3 kWh | 1.06 kWh | 2,880 kWh |
| Wood fuel | none listed | 31 MJ | 31 GJ |
| Protein sludge out, dry mass | 4 kg | — | 5,600 kg |
| Calcium solids out, water content not stated | 1.5 kg | — | 2,100 kg |
| Carbon dioxide out, from carbonate | 0.7 kg | — | 980 kg |

The article does not state the strength of the caustic or the moisture of chitin and chitosan. This brief takes the caustic as pure sodium hydroxide and the chitosan as product with 9% moisture; both are **ASSUMED**.

The acid is 32% solution. A reader who takes the 8 kg as pure hydrogen chloride overstates the acid threefold.

### Dry matter of the shell

| Part of the shell | Calculation | kg | Share, % |
| --- | --- | ---: | ---: |
| Dry shell in | 46,200 × 0.25 | 11,550 | 100.0 |
| Protein | 46,200 × 0.16 (feed-table value in 1, section 3.2) | 7,392 | 64.0 |
| Calcium carbonate | 980 / 44.010 × 100.087 | 2,229 | 19.3 |
| Chitin, as reported | 1,400 | 1,400 | 12.1 |
| **Not assigned** | difference | **529** | **4.6** |

The residual is open. It would hold fat, other minerals and lost chitin. If the chitin holds 10% moisture (**ASSUMED**), the residual is 669 kg, or 5.8%.

**Protein split.** (1, section 3.3) gives 75% protein recovery for this plant. Applied to the 7,392 kg above, 5,544 kg is recovered in the sludge and **1,848 kg is not recovered** (*calculated*). The 5,600 kg of sludge is total dry mass. Its protein content is not reported and is **OPEN**, so the sludge mass is not used to derive the split. It is only slightly more than the recovered protein, so the two figures do not conflict, but this does not confirm the recovery.

**Shell composition varies.** Washed tiger shrimp shell in a laboratory study had 48% protein, 34% chitin and 31% ash, with 65% moisture in the fresh shell (8, Table 1). The three solids add up to more than 100%, so the assays overlap and are not used in the balance. They still suggest that the plant's shell carries far more flesh, or loses more chitin, than clean shell would. In another laboratory run, 7.14 g of dried shell gave 1 g of chitosan (4, Table 1); the plant needs 11.55 g.

### Demineralisation

CaCO3 + 2 HCl → CaCl2 + H2O + CO2. The reported 980 kg of carbon dioxide is 22.27 kmol.

| Stream | Calculation | kg |
| --- | --- | ---: |
| Calcium carbonate in | 22.27 × 100.087 | 2,229 |
| Hydrogen chloride consumed | 22.27 × 2 × 36.461 | 1,624 |
| **In** | | **3,853** |
| Calcium chloride out | 22.27 × 110.984 | 2,471 |
| Water out | 22.27 × 18.015 | 401 |
| Carbon dioxide out | reported | 980 |
| **Out** | | **3,853** |

The columns agree to within 1 kg of rounding. This checks the arithmetic, not the plant: (1) derived the carbon dioxide from the shell's carbon by stoichiometry.

**Acid used:** 11,200 × 0.32 = 3,584 kg of hydrogen chloride, **2.2 times** the stoichiometric 1,624 kg. The excess is 1,960 kg. Part of it may dissolve phosphates or be taken up by protein; the split is **OPEN**.

### Deacetylation

Chitin unit C8H13NO5 (203.19 g/mol) + NaOH → glucosamine unit C6H11NO4 (161.16 g/mol) + sodium acetate (82.03 g/mol). The feed is taken as fully acetylated chitin (**ASSUMED**).

At 83% DD the average unit weighs 0.83 × 161.16 + 0.17 × 203.19 = 168.30 g/mol. **The polymer loses 17.2% of its mass**, so 1 kg of dry chitosan needs at least 1.207 kg of dry chitin.

| Per t of product with 9% moisture and 0.1% ash | Value |
| --- | ---: |
| Chitosan polymer | 909 kg = 5.401 kmol of units |
| Chitin needed by stoichiometry | 1,097 kg |
| Chitin used by the plant | 1,400 kg |
| Yield on chitin if the 1,400 kg is dry | 78% |
| Yield if it holds 10% moisture (**ASSUMED**) | 87% |
| Sodium hydroxide consumed, 5.401 × 0.83 = 4.483 kmol | 179 kg |
| Sodium acetate formed | 368 kg |
| Sodium hydroxide used by the plant | 5,180 kg, **29 times** the amount consumed |

For comparison, the patent run gave 60 lb of chitosan from 80 lb of dry chitin, reported as 94% of theory (3, Example 1). This matches full deacetylation: 60 / (80 × 161.16 / 203.19) = 94.6%.

**Effect of DD.** Moving DD from 80% to 90% raises the stoichiometric chitin need from 1.198 to 1.229 kg per kg of dry product and the caustic consumed from 189 to 218 kg per t of dry product. Both changes are small next to the caustic excess.

### Caustic reuse

| Per kg of chitin | Plant (1) | Patent (3, Example 2, col. 4) |
| --- | ---: | ---: |
| Fresh sodium hydroxide, kg | 5,180 / 1,400 = 3.70 | 133 lb × 0.50 / 80 lb = **0.83** |
| Recovered sodium hydroxide, kg | not reported | 267 lb × 0.35 / 80 lb = 1.17 |
| Charged in total, kg | not reported | 2.00 |

At the plant's 1,400 kg of chitin the patent recipe would need 1,164 kg of fresh sodium hydroxide per t of chitosan, 78% less than reported. Whether the plant's own figure is already net of some reuse is **OPEN**.

Reuse builds up sodium acetate. A liquor from repeated runs held 27% caustic and 20% acetate; cooling 100 lb to 15 °C for 16 h removed 19 lb of sodium acetate trihydrate (3, Example 3, cols. 4–5). The example's acetate balance closes to 96% (*calculated*). The number of cycles, the purge and the effect on product colour are **OPEN**.

Washings below about 30% caustic can serve the deproteinisation step (3, col. 4, ll. 26–31). That could also replace some of its 1,820 kg.

### Acid and alkali account

All values in kmol per t of chitosan, *calculated*.

| Item | As reported by the plant | With the patent's reuse rate |
| --- | ---: | ---: |
| Sodium hydroxide, deproteinisation | 45.5 | 45.5 |
| Sodium hydroxide, deacetylation | 129.5 | 29.1 |
| Taken by acetate | −4.5 | −4.5 |
| Excess acid from demineralisation, 98.3 − 44.5 | −53.8 | −53.8 |
| **Alkali left before calcium precipitates** | **116.8** | **16.4** |
| Upper bound on alkali removed as solid Ca(OH)2, from stoichiometry | 44.5 | 44.5 |
| **Residual alkalinity after precipitation** | **OPEN**, not below 72.2 in this account | **OPEN** |
| **Additional acid for neutralisation** | **OPEN** | **OPEN** |

Precipitating calcium hydroxide by mixing the acid and alkaline effluents is described in (2, col. 8, ll. 1–20). The pH falls only to about 10, and the source still neutralises the water afterwards.

**The upper bound is not a prediction.** It assumes that every calcium ion leaves as solid Ca(OH)2, two hydroxide ions each. Precipitation is limited by solubility equilibrium: it stops while calcium and hydroxide are both still dissolved. How far it goes depends on dilution, temperature, salt content and other calcium salts, and on removing the solids before acid is added. None of this was calculated, so the amount precipitated is **OPEN**.

- **As reported**, 116.8 kmol of alkali is left before precipitation, equal to 4,257 kg of hydrogen chloride or 13.3 t of 32% acid. Even at the upper bound, 72.2 kmol would remain, equal to 2,634 kg or 8.2 t of 32% acid. These amounts would come on top of the 11.2 t reported. (1, section 3.2) names neutralisation but lists no reagent for it.
- **With reuse**, 16.4 kmol is left before precipitation. The upper bound is larger than this, but that does not show that the alkali is removed: some stays in solution at equilibrium. The residual alkalinity and the additional acid are **OPEN**, and this account does not show that the plant's own acid effluent is sufficient.

Settling this needs an equilibrium calculation on the mixed effluent, or a measured titration curve.

Possible explanations for the gap in the reported data are reuse of caustic outside the reported figure, acid left out of the inventory, alkali bound by dissolved protein, or carbon dioxide taken up from the air. None could be tested. **This is the most important question to settle before a design.**

### Water and effluent

| Per t of chitosan | Value | Status |
| --- | ---: | --- |
| Fresh water, chitin steps | 233.8 m³ | (1, section 3.2), scaled |
| Fresh water, chitosan step | 250 m³ | (1, section 3.2) |
| Water in the shell | 34.7 m³ | *Calculated*, 75% moisture |
| Water in the 32% acid | 7.6 m³ | *Calculated* |
| **Total liquid** | **526 m³** | *Calculated*, before drying losses |
| Chloride, counted as sodium chloride | 5,745 kg, about 11 kg/m³ | *Calculated* from the acid |
| Protein not recovered | 1,848 kg, about 3.5 kg/m³ if all of it enters the effluent, before biological treatment | *Calculated* from 75% recovery (1, section 3.3); full transfer to the effluent is **ASSUMED** |

**Discharge practice.** The Indian plant treats its wastewater on site by neutralisation, primary settling, biological treatment and sand filtration (1, section 3.2), then discharges it to the sea (1, section 2.1). This reports what the plant does; it does not show that the effluent is suitable for marine discharge.

**Suitability for discharge is OPEN**, for the sea or any other receiving water. It depends on the performance of the treatment, the pollutant loads after it and the discharge limits that apply. None of these is established here. Chemical oxygen demand, nitrogen and phosphorus are in a supplement to (1) that could not be downloaded.

The split of water between process baths and washes is not reported. Countercurrent washing is the obvious saving, but no source here gives a figure for it.

### Second industrial data set

The Chinese supplier of the European chain uses, per kg of chitin, 10 kg of dried crab shell, 9 kg of hydrochloric acid "6% vol.", 8 kg of sodium hydroxide "4% vol.", 300 L of water, 1.2 kWh and 6 kg of coal, and releases 0.9 kg of carbon dioxide (1, section 3.3).

The basis of the acid figure is unclear. The carbon dioxide needs 1.49 kg of hydrogen chloride. If the 9 kg were a 6 wt% solution it would hold only 0.54 kg; if it were pure, it would be six times the need. These data support the order of magnitude of water and power, but are not used for reagents.

## Energy

Only the plant totals are sourced: 2,880 kWh of electricity and 31 GJ of wood per t of chitosan (1, section 3.2). The article lists the wood under the chitosan step alone. How the chitin is dried, or whether it is dried, is **OPEN**.

**Drying check.** Water removed per t of product is 0.91 / (1 − *x*) − 1 t, where *x* is the cake moisture. The heat is the latent heat only, 2,256.5 kJ/kg at 101.325 kPa (12). No source gives *x*, so three values are **ASSUMED**. Heating the solids, air losses and boiler losses are left out.

| Cake moisture *x* (**ASSUMED**) | Chitosan dryer: water, t | Heat, GJ | Chitin dryer, 1.4 t at 10% moisture: heat, GJ |
| ---: | ---: | ---: | ---: |
| 60% | 1.28 | 2.9 | 3.9 |
| 70% | 2.03 | 4.6 | 6.3 |
| 80% | 3.55 | 8.0 | 11.1 |

Both dryers together need 7–19 GJ of latent heat, below the 31 GJ of fuel. The rest would cover the hot caustic bath, dryer and boiler losses; the split is **OPEN**. Pressing the cakes drier is a strong lever: 60% instead of 80% moisture cuts the latent heat by almost two thirds.

## Main cost and impact drivers

No prices were collected, so costs are **OPEN**. The physical drivers are:

| Driver | Per t of chitosan | Range with a source |
| --- | --- | --- |
| Caustic for deacetylation | 5,180 kg | 1,164 kg with the patent's reuse rate, at the same chitin use |
| Caustic for deproteinisation | 1,820 kg | None found on the same basis |
| Acid | 3,584 kg of hydrogen chloride | Lower limit 1,624 kg by stoichiometry |
| Fresh water | 484 m³ | 167–300 m³ per t of **chitin** at the two industrial sites (1, sections 3.2 and 3.3) |
| Heat | 31 GJ of wood | None found for another chitosan plant |
| Carbon dioxide from carbonate | 980 kg | Mineral carbon; counted as fossil in (1, section 2.4) |

For the Indian chain, (1, section 5) names hydrochloric acid and caustic production as an important hot spot and the use of protein sludge as fertiliser as a further source of greenhouse gases and ammonia. For the crab chain it names energy use, mainly coal and electricity.

## Links to the library

Checked in this repository against `coverage.yaml`, `processes/` and `chemicals/`. No entry for chitin, chitosan or shell feed was found.

| Entry | Use | Fit |
| --- | --- | --- |
| `hydrogen-chloride-1` | Acid for demineralisation | Sells 33 wt% acid counted by mass of solution. 3,584 / 0.33 = 10,861 kg per t (*calculated*) |
| `chlor-alkali-1` | Caustic for both alkaline steps | Sells 50 wt% caustic counted by mass of solution. 7,000 / 0.50 = 14,000 kg per t (*calculated*) |
| `utility-steam-ng-boiler` | Heat for baths and dryers | Natural gas, not the wood of the Indian plant |
| `utility-wwtp` | Final effluent treatment | **Poor fit.** Its influent is municipal in type, without salt or a high protein load. The dataset would hide the neutralisation demand |
| `anaerobic-wastewater-pretreatment-1` | Protein liquor | **Not shown to fit.** Built on brewery wastewater; the salt here is a new condition |
| `water-softening-1`, `demineralised-water-1` | Wash water for higher grades | Water quality needed is **OPEN** |
| [Calcium chloride brief](741-calcium-chloride.md) (#741) | Outlet for the calcium liquor | Not proposed: the liquor is dilute, acidic and carries protein |
| Fish and seafood processing (#1156) | Shell supply | No dataset yet |

Sodium acetate has no producer or consumer entry in `processes/`. Until a buyer is shown it stays in the effluent.

## Hazards to address in a design

**Not assessed.** The points below are a starting list.

- **Hot concentrated caustic.** Baths run at 40–50% strength and about 100 °C (2, col. 6, ll. 37–41); one trial averaged 111 °C (2, col. 8, l. 50 to end). Splashes, pump leaks and opening the press are the obvious exposures. The US limit in workplace air is 2 mg/m³ (13).
- **Dilution heat.** Adding water to strong caustic, or strong caustic to water, releases heat. The displacement wash in step 6 does this on every batch. The temperature rise is **OPEN**.
- **Acid and carbon dioxide.** Fast dosing causes foaming (2, col. 4, ll. 46–53). The 980 kg of gas per t of product needs ventilation, because carbon dioxide collects in tanks and pits. US limits are 5 ppm (ceiling) for hydrogen chloride and 5,000 ppm for carbon dioxide (13).
- **Mixing acid and alkaline effluent** releases heat and, if carbonate is present, more gas.
- **Nitrogen** used to exclude air in the mild method (3, Example 1) is an asphyxiant.
- **Materials.** Hot strong caustic called for nickel or nickel-lined equipment in the older process (3, col. 2, ll. 22–24). The mild recipe used a polyethylene-lined drum and stainless steel (3, Example 1).
- **Dust and allergens.** Explosion data for chitosan dust, and exposure of workers to shellfish protein, are **OPEN**.

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. How the plant neutralises its caustic, and whether 5.18 kg per kg is fresh caustic or bath charge. Residual alkalinity after calcium hydroxide precipitation, and the additional acid, with and without caustic reuse.
2. Moisture and strength behind the reported chitin, chitosan and caustic figures.
3. DD, ash and viscosity of the plant's product, to replace the values from the patent trial.
4. A measured shell analysis on the plant's feed: protein, chitin, carbonate, phosphate and fat.
5. Effluent loads before and after treatment, treatment performance and the discharge limits that apply. The supplement to (1) should give the treated loads.
6. Protein content of the sludge, destination of the sludge and calcium solids, and their link to a treatment or recovery entry.
7. Agreement with #1156 on how the shell leaves the shrimp processor.

**For Tier 2** (flowsheet and simulation):

1. Deacetylation rate against temperature, strength and time. (3, cols. 2–3) gives a two-rate model and a temperature table, but not enough to fix DD for a new feed.
2. Loss of chain length against DD, which decides the grade.
3. Number of caustic reuse cycles, acetate purge and carbonate build-up.
4. Cake moisture after each press, and the number of wash stages.
5. Dryer type and duty, and the bath heating load.
6. Solids handling: shell size, screening losses and fines.
7. Prices for shell, acid, caustic and product by grade.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Columns and lines of (2) and (3) were read from the scans and can be off by a line or two.

**Reuse of US patents.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text and drawings are typically not subject to copyright restrictions, apart from material under a notice allowed by 37 CFR 1.71(d)–(e) and 1.84(s). This concerns reuse of the text, not the right to practise the invention; patent status was not analysed.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Muñoz, Rodríguez, Gillet, Moerschbacher, [Life cycle assessment of chitosan production in India and Europe](https://doi.org/10.1007/s11367-017-1290-2), Int. J. Life Cycle Assess. 23 (2018) 1151–1160. One author is from the Indian producer | Article, sections 1–5, from an archived copy. **Supplement with full inventory and effluent data: not read**, download failed | CC BY 4.0 |
| 2 | [US 8,318,913 B2, Chitosan manufacturing process](https://patents.google.com/patent/US8318913B2/en), 2012 | Description, cols. 3–10; Tables I–III, col. 9 | US patent, see above |
| 3 | [US 4,195,175 A, Process for the manufacture of chitosan](https://patents.google.com/patent/US4195175A/en), 1980 | Whole text, cols. 1–6 | US patent, see above |
| 4 | Bashiri and others, [Life cycle assessment of laboratory-scale chitosan production](https://doi.org/10.3176/proc.2025.1.01), Proc. Estonian Acad. Sci. 74 (2025) 1–14 | Sections 1–2 and Table 1. Laboratory data | CC BY 4.0 |
| 5 | [Commission Implementing Regulation (EU) 2018/1023](https://eur-lex.europa.eu/eli/reg_impl/2018/1023/oj/eng), correcting Regulation (EU) 2017/2470 | Annex, Table 2, chitosan extract from fungi. Later amendments not checked | EU law, reusable with acknowledgement (Decision 2011/833/EU) |
| 6 | Arnold and others, [Enzymatic Modification of Native Chitin and Conversion to Specialty Chemical Products](https://doi.org/10.3390/md18020093), Marine Drugs 18 (2020) 93 | Sections 2 and 7 | CC BY 4.0 |
| 7 | Groenendaal and others (Sioen Industries), [Biobased and/or biodegradable materials for the marine and maritime sector](https://www.vliz.be/imisdocs/publications/ocrd/359144.pdf#page=18), the report linked in the issue | Page 18 | Licence not established; qualitative statements only |
| 8 | Paul and others, [Production of chitin and bioactive materials from Black tiger shrimp shell waste](https://doi.org/10.1007/s13205-014-0245-6), 3 Biotech (2014) | Methods and Table 1. Laboratory data | CC BY 4.0 |
| 9 | Krake and others, [Production of chitosan from *Aspergillus niger* and quantitative evaluation of the process using adapted analytical tools](https://doi.org/10.1007/s12257-024-00124-3), Biotechnology and Bioprocess Engineering (2024) | Abstract and parts of the results. Laboratory data. The 2025 erratum was not read | CC BY 4.0 |
| 10 | Chibio Biotech, [company page](https://www.chibiotech.com/about/) | Archived copy | No open licence; one capacity claim cited as the company's own |
| 11 | Meramo and others, [Sustainable Design Approach for Modeling Bioprocesses from Laboratory toward Commercialization: Optimizing Chitosan Production](https://doi.org/10.3390/polym14010025), Polymers 14 (2022) 25 | Process description. Simulation, not a plant | CC BY 4.0 |
| 12 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Atomic masses; module `iapws` (IAPWS-95) for the latent heat of water. The IAPWS release was not read | MIT licence |
| 13 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Sodium hydroxide, hydrogen chloride, carbon dioxide | US federal regulation |

**Not accessed:** the Ullmann chapter [Chitin and Chitosan](https://doi.org/10.1002/14356007.a06_231). Only the scope notes in #904 were used, as leads. The US food-safety notice for shrimp chitosan (GRN 443) could not be downloaded.

**Read but set aside:** a life cycle study for [Ecuador](https://doi.org/10.1021/acsomega.1c01672) under a non-commercial, no-derivatives licence. None of its values are used.
