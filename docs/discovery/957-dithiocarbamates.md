# Dithiocarbamates: aqueous sodium dimethyldithiocarbamate (SDDC)

Sourcing brief for [#957](https://github.com/ChemE-as-Code/process-library/issues/957) under #306 and
#174. Priority P3. **No process ID is reserved, no folder or dataset is created, and calculation
maturity and review are not assessed.** Sources were read on 2026-12-29; numbers in brackets point to
the [source register](#source-register), which also records each source's reuse position.
*Calculated* marks a value derived on this page from cited inputs; **ASSUMED** marks our own choice;
**OPEN** marks a quantity no source read here supplies.

**Proposed decision: take the aqueous sodium salt, sodium dimethyldithiocarbamate at about 40 wt% in
water, as the reference product of the dithiocarbamate family.** It is sold as that solution (no
filtration, no dryer, no milling): EPA registers it as a microbiocide for cooling towers, paper mills
and beet sugar mills at 41.00 wt% active ingredient [3], and EPA's Chemical Data Reporting database
names three US sites that report manufacturing the substance as a liquid in that concentration band
[1]. The route proposed for it — dimethylamine, carbon disulfide and caustic soda in one stirred
aqueous step — is the route of the only published recipe found, a 500 mL laboratory batch [2].

Three findings matter most:

- **Industrial deployment of the selected route is OPEN, and the issue's "unverified" stays
  unverified.** The substance is demonstrably manufactured in the United States [1], but **no source
  read here states which route any of those sites runs**, and the only recipe found is a laboratory
  one [2, col. 18:28–46]. See [Scale](#scale-commercial-volumes-and-route-evidence-kept-apart), where
  commercial volume and route evidence are listed separately and neither is read as the other.
- **The recipe and the sold strength are consistent.** The patent charges water, 60 % aqueous
  dimethylamine, carbon disulfide and 50 % caustic soda and reports 40–41 % activity [2,
  col. 18:28–46]. Recomputed from its own charge masses at full conversion, the solution would be
  **40.47 wt%** (*calculated*), and the registered product is 41.00 wt% [3, p. 3] — so the balance
  below is built on a recipe that lands at a real commercial strength. What that agreement does and
  does not prove is set out [under the balance](#what-the-agreement-with-the-assay-does-not-prove).
- **No water is removed and no salt is co-produced.** One mole of reaction makes one mole of water and
  nothing else; the only by-products of a clean run are the water of reaction and the small excess of
  amine. That makes this the cheapest member of the family to model and the right first entry.
- **The reaction enthalpy is the missing number.** Every solid member of the family (thiram, ziram,
  mancozeb) adds a precipitation, a filter and a dryer, but all of them start with this same reactor,
  and its cooling duty is **OPEN** — see [Heat of reaction](#heat-of-reaction-and-cooling-duty).

## Why this product, and what the family alternatives are

Ullmann's *Dithiocarbamic Acid and Derivatives* is a family article: the issue needs one chain
selected. The chain chosen here is the shortest one that ends at a sold grade.

| Candidate first product | Route | Decision |
|---|---|---|
| **Sodium dimethyldithiocarbamate solution, ~40 wt%** | dimethylamine + CS2 + NaOH, one aqueous step | **Reference case**, on product grounds: it is a sold grade with a registered service [3], it needs no solids handling, and both organic feeds are in the library |
| Metam sodium (sodium *methyl*dithiocarbamate) | methylamine + CS2 + NaOH, same step | **Largest variant by volume.** Same reactor, a different amine; it is also the feed of brief [#1709](1709-isothiocyanates.md) |
| Thiram (tetramethylthiuram disulfide) | this solution, then oxidation, filtration, washing, drying | Variant; adds an oxidant, a filter and a dryer |
| Ziram (zinc dimethyldithiocarbamate) | this solution, then precipitation with a zinc salt | Variant; adds a zinc feed and a solid train |
| Mancozeb and the EBDC fungicides | ethylenediamine + CS2 + NaOH, then two metals | **Out of scope here by the issue plan**; covered by brief [#1546](1546-mancozeb.md) |
| Potassium dimethyldithiocarbamate | as the reference, with KOH | Variant |

The routes in the middle column are the chemistry each product implies, not a statement that any
named plant runs it; the evidence for that is the subject of the next section.

## Scale: commercial volumes and route evidence kept apart

Two different questions are often run together in a brief, and here they have different answers.

### a. Commercial volume of the substance

These figures say how much of a substance is made or imported. They say nothing about how it is made.

| Substance (CAS where a source read here gives one) | Figure | What the figure is |
|---|---|---|
| Sodium dimethyldithiocarbamate (128-04-1) | **2,500,000 – <4,000,000 lb** for each of 2020, 2021, 2022 and 2023, i.e. 1.13–1.81 kt/a (*calculated*, 1 lb = 0.45359237 kg) | CDR *per-chemical nationally aggregated production volume*, which the database dictionary defines as a calculated value or range built from site volumes that are themselves **domestic manufacture plus imports** [1, dictionary p. 2] |
| Thiram (137-26-8) | 850,000 – <1,000,000 lb for 2023; 4,000,000 – <5,500,000 lb for 2022 | same column, same definition [1] |
| Ziram (137-30-4) | 207,084 lb for 2023; 245,458 lb for 2022 | same column; an exact value rather than a band [1] |
| Potassium dimethyldithiocarbamate (128-03-0) | **OPEN** | absent from all four CDR files [1] |
| Metam sodium | potatoes 31.7, carrots 9, tomatoes 7, onions 1.7 and peanuts 1.1 million lb of active ingredient a year; metam sodium and metam potassium together the most used US soil fumigants by weight | **Use on crops**, not production, averaged over 2002–2004 survey data [4, p. 17] |

None of these is read here as "US production": the CDR column mixes domestic manufacture with
imports by its own definition and neither file splits the aggregate band into the two [1, dictionary
p. 2], and the metam figures are agricultural use in a given year. **No capacity figure for any
plant was found, for any member of the family.**

### b. Sites that report manufacturing the reference substance

This is the closest thing to deployment evidence found, and it is about the substance, not the route.
All three rows carry ACTIVITY = *Manufacture*, physical form *Liquid*, and a maximum concentration
band of 30 % – <60 %, which brackets the ~40 % sold grade [1]:

| Site | Location | Volume as reported for 2023 |
|---|---|---|
| Tessenderlo Kerley, Inc. | Kennewick, WA | CBI (withheld), as are 2020–2022 |
| Buckman Laboratories Incorporated | Cadet, MO | CBI (withheld), as are 2020–2022 |
| Tiarco Chemical Dalton | Dalton, GA | **838,885 lb domestic** (380.5 t, *calculated*), with 15,868 lb exported; 983,944 lb in 2022, 1,090,635 lb in 2021 and 930,091 lb in 2020 |

### c. Demonstrated scale of the selected route: OPEN

**No source read for this brief documents the dimethylamine + carbon disulfide + caustic soda route
operating at industrial scale.** The route evidence is one 500 mL laboratory flask in a patent whose
subject is corrosion inhibition, not manufacture [2, col. 18:28–46]. CDR records that the three sites
above manufacture the substance, but it carries no process, route or technology field at all. The
issue's deployment evidence therefore stays **unverified for the selected route**, and the brief
claims no industrial deployment of it. The same holds for every variant in the table above: the
thiram, ziram and metam volumes are substance volumes, and no route evidence for them was read here.

Closing this is the first task of whoever takes the brief further: a permit file, an environmental
report or a technical description for one of the three named sites would convert the route from
plausible to demonstrated.

## The saleable grade and its service

| Item | Value | Status |
|---|---|---|
| Product | SDDC, EPA Reg. No. 45728-29, registrant Taminco, Inc., Atlanta GA; stamped 12 June 2009 | sourced [3, p. 1] |
| Active ingredient | sodium dimethyldithiocarbamate **41.00 %**, inert ingredients 59.00 % | sourced [3, p. 3] |
| Signal word and hazards on the label | DANGER / PELIGRO; causes skin and eye irritation, harmful or fatal if swallowed, harmful if absorbed through skin; toxic to fish, NPDES conditions on discharge | sourced [3, p. 3] |
| Service 1 | microbiocide in industrial recirculating cooling towers and evaporative condensers: initial slug dose 13.6 fl oz per 1,000 gal (125 ppm), maintenance 2.2–4.4 fl oz per 1,000 gal (20–40 ppm) every three days | sourced [3, p. 4] |
| Service 2 | slime control in paper mills: 0.25–1.0 lb (3.3–13 fl oz) per ton of finished paper, dry basis | sourced [3, p. 4] |
| Service 3 | slime control in beet sugar mills: 15–30 ppm of product on raw beets sliced, metered into the pulp press water tank | sourced [3, p. 4] |
| Service 4 (non-pesticidal) | heavy-metal precipitant and reducing agent: CDR reports the substance used as a *solids separation (precipitating) agent* in utilities, in oil and gas extraction and in fluid treatment, and as a *reducing agent* in services [1] | sourced |
| Product density, freezing point, pH of the sold grade, residual CS2 and amine, shelf life | — | **OPEN**; the patent gives only pH 12.0–14.0 for its own batch [2, col. 18:45] |

The 41.00 % of the label and the 40–41 % of the patent are the same commercial strength; **this brief
balances on the patent's own 40.47 wt% solution** so that every row is traceable to one charge sheet,
and states the per-tonne-of-active figures alongside.

## Boundary

- **In:** liquid carbon disulfide; dimethylamine; 50 wt% caustic soda; process water; electricity;
  cooling (chilled water or brine); nitrogen for inerting (**ASSUMED**); scrubbing medium.
- **Out:** the ~40 wt% product solution to drums or bulk; reactor and tank vents (carbon disulfide and
  dimethylamine) to a scrubber or thermal unit; vessel and line wash water; no mother liquor, no
  filter cake, no dryer exhaust.
- **Included:** feed receipt and metering, the stirred reactor with its condenser and cooling, the
  digestion hold, strength adjustment, the vent system, product storage and drumming.
- **Excluded:** manufacture of the three feeds, nitrogen supply, off-site effluent treatment and vent
  gas destruction (linked, not modelled), formulation into branded biocide blends, and all downstream
  use.

## Library links

| Library entry | Supplies / receives | State today, and the mismatch to resolve |
|---|---|---|
| `carbon-disulfide-1` (#891) | carbon disulfide | Makes industrial **liquid** CS2 at 7.53 t/h (ASSUMED capacity), with an LCA dataset. A plant of the size implied below would take a fraction of a percent of it; **fit** |
| `methylamines-1` (#166, #171) | dimethylamine | Delivers **anhydrous** dimethylamine, liquefied to pressurised storage, 4.4 t/h. The route here uses a **60 wt% aqueous** amine [2, col. 18:28–29]. **Concentration mismatch**: either the library product is diluted on site (water is a feed of this process anyway, so dilution costs nothing but a mixing step and its heat) or the reactor is fed anhydrous amine under pressure. The second changes the vent system and is not what the sourced recipe does |
| `chlor-alkali-1` | caustic soda | Delivers **50 wt% caustic soda**, exactly the strength the recipe uses [2, col. 18:34–35]. **No mismatch** |
| `coverage.yaml` | — | Contains **no dithiocarbamate, thiuram or dithiocarbamate-biocide entry**. Searching it for *dithiocarbamate*, *thiram*, *ziram* and *metam* returns only `thiamine-1`, which forms a dithiocarbamate as an internal intermediate of its own synthesis and does not sell one, and `dmf-1` and `dmapa-1`, which are the other dimethylamine consumers. So there is no route overlap and nothing to extend |
| `chemicals/chemicals.yaml` | — | Has `dimethylamine` and `carbon-disulfide`; **no entry for sodium dimethyldithiocarbamate**, which a process folder would have to add |
| [#1527](1527-rubber-chemicals.md) rubber chemicals | — | Chose CBS through MBT and explicitly leaves "thiurams and dithiocarbamates" to this issue. Its sulfur-recovery and carbon-disulfide handling notes transfer; its chemistry does not |
| [#1546](1546-mancozeb.md) mancozeb | — | Same first reaction with a **diamine**: its nabam step is this reactor with ethylenediamine. Its reagent-excess and liquor discussion is the nearest precedent for the solid members of this family |
| [#1709](1709-isothiocyanates.md) isothiocyanates | **receives** | Buys aqueous **metam sodium** and oxidises it to methyl isothiocyanate. If the metam variant were built instead of the dimethyl reference, this process would be its upstream feed; the brief explicitly points back here |
| [#1710](1710-alkyl-xanthates.md) xanthates | — | The alcohol analogue of the same CS2 chemistry (R–OH + NaOH + CS2). Its reactor-cooling and carbon-disulfide-vent treatment transfer directly; note that it needs **solid** caustic while this route needs the 50 % solution |

No child issue is proposed: the sodium, potassium and metam grades are variants of one process, and
the solid salts are a second section on top of it.

## Reference sequence

The sequence is the patent's own, and it is a 500 mL laboratory batch [2, col. 18:28–46]. **Whether
any plant runs it, and batchwise or continuously, is OPEN**: the sequence below is the chemistry a
plant would have to carry out, scaled on nothing but that flask.

| Step | Operation | Evidence |
|---|---|---|
| 1. Charge | water and the aqueous dimethylamine to the stirred vessel; the vessel has a condenser and a thermocouple | [2, col. 18:28–31] |
| 2. Heat | bring the charge to 30 °C with stirring | [2, col. 18:36] |
| 3. Dose CS2 | start the carbon disulfide feed slowly at 30 °C | [2, col. 18:37–38] |
| 4. Dose caustic | start the 50 % caustic soda five minutes later, also slowly; **both additions complete in about one hour** | [2, col. 18:38–42] |
| 5. Hold temperature | regulate both feeds so the batch **does not exceed 45 °C** | [2, col. 18:40–41] |
| 6. Digest | hold 30 minutes at 40 °C; the batch is then a clear yellow-green solution | [2, col. 18:42–44] |
| 7. Check and fill | pH 12.0–14.0, activity 40–41 % by acid decomposition analysis | [2, col. 18:45–46] |

Two consequences of step 5 for a plant, drawn here and not from the patent: carbon disulfide boils at
**46.2 °C** [7], one degree above the stated ceiling, so the ceiling is a containment limit as much as
a chemistry limit, and the dose rate — not the vessel volume — sets the cooling duty.

## Mass balance

Molar masses are from the `chemicals` package 1.5.2 (`molecular_weight` on
`simple_formula_parser`) [6]: dimethylamine (C2H7N) 45.0837, carbon disulfide (CS2) 76.1407, sodium
hydroxide 39.9971, sodium dimethyldithiocarbamate (C3H6NNaS2) **143.2062**, water 18.0153 g/mol.

**Reaction** (one step, balanced):

```
(CH3)2NH + CS2 + NaOH  ->  (CH3)2N-CS-SNa + H2O
```

### The sourced batch, recomputed

The patent charges 59.6 g of city water, 39.0 g of 60 % aqueous dimethylamine (0.52 mol), 38.0 g of
carbon disulfide (0.50 mol) and 40.0 g of 50 % caustic soda (0.50 mol) [2, col. 18:28–35]. Recomputed
from those masses (*calculated* throughout):

- carbon disulfide 0.49908 mol, sodium hydroxide 0.50004 mol, dimethylamine 0.51903 mol;
- **carbon disulfide is limiting**; the amine excess is **4.00 %** and the caustic excess **0.19 %**;
- at full conversion of the limiting reagent, product 71.47 g in a 176.60 g batch = **40.47 wt%**,
  against the 40–41 % activity the patent reports [2, col. 18:46]. **The patent states no yield.**

#### What the agreement with the assay does not prove

The computed 40.47 wt% and the reported 40–41 % are consistent, and that is all. The computed figure
**assumes** what a yield would measure, so the agreement cannot be read back as evidence of complete
conversion:

- the assay is a concentration, a ratio of product to the mass actually in the flask, not a yield on
  the charge; reading a conversion out of it would need the final batch mass as well, and the patent
  reports none, so the charge masses alone cannot say how much of the carbon disulfide ended up in
  the product;
- the reported range, 40–41 %, is a full percentage point wide, about 2.5 % of the value, which is
  itself wider than several of the losses a plant would care about;
- "acid decomposition analysis" [2, col. 18:46] measures what the method measures; neither its
  procedure nor its uncertainty is given, and no replicate is reported.

So the balance below is **not** a demonstrated-yield balance. It is the stoichiometric balance of a
sourced recipe whose product strength matches a commercial grade, and its yield assumption is
declared as such in the next paragraph.

### Per tonne of product solution and per tonne of active substance

Scaling that batch. **Yield is taken as quantitative on carbon disulfide: ASSUMED**, because no
source read here gives a yield for this reaction. A real plant will lose carbon disulfide and amine
to the vent and the wash, so every feed row below is a **lower bound** on what it would buy, and
measuring that loss is the first correction a Tier 1 inventory needs.

| | kg per t of 40.47 wt% solution | kg per t of active substance |
|---|---:|---:|
| **In** | | |
| Process water | 337.49 | 833.91 |
| Dimethylamine solution, 60 wt% | 220.84 | 545.68 |
| *of which dimethylamine* | *132.50* | *327.41* |
| Carbon disulfide | 215.18 | 531.69 |
| Caustic soda, 50 wt% | 226.50 | 559.67 |
| *of which NaOH* | *113.25* | *279.83* |
| **Total in** (sum of the four feed rows as printed) | **1000.01** | **2470.95** |
| **Out** | | |
| Sodium dimethyldithiocarbamate | 404.70 | 1000.00 |
| Water (feed water + solution water + water of reaction) | 589.98 | 1457.81 |
| Free dimethylamine (the 4.00 % excess) | 5.10 | 12.59 |
| Free sodium hydroxide (the 0.19 % excess) | 0.22 | 0.54 |
| **Total out** (sum of the four product rows as printed) | **1000.00** | **2470.94** |
| **Residual (in − out), as printed** | **+0.01** | **+0.01** |

**The residual is rounding, and the balance is exact before it.** Both columns are the same quantity
scaled two ways: the exact totals are **1000.0000 kg** per tonne of solution and **2470.9395 kg**, so
**2470.94 kg**, per tonne of active substance, on both sides. Rounding each row to 0.01 kg leaves the
feed column one hundredth high on both bases. One tonne of active substance leaves in **2470.94 kg of
solution** at this strength (*calculated*), i.e. 2.47094 t.

The exactness is **by construction**: no stream here is obtained by difference, every row is a molar
quantity times a molar mass, so the closure proves the arithmetic and nothing else. The checks that
are not circular are the element balances below, and the limits of the assay comparison are set out
above.

**Ideal stoichiometry, for comparison:** 1 t of active substance needs 314.82 kg of dimethylamine,
531.69 kg of carbon disulfide and 279.30 kg of sodium hydroxide and makes 125.80 kg of water of
reaction (*calculated*). The patent recipe therefore uses 4.0 % more amine and 0.19 % more caustic
than that, and exactly the stoichiometric carbon disulfide.

### Element checks

Per tonne of solution, **computed from the rounded kilogram rows printed in the table above**, so that
a reader can repeat every line with those numbers. Atomic masses: S 32.065, Na 22.9898, N 14.0067,
from the same package [6].

| Element | In | Out | Difference |
|---|---|---|---|
| Sulfur | **181.237 kg**, all from the carbon disulfide: 215.18 × 2 × 32.065 / 76.1407 | **181.231 kg**, all in the product: 404.70 × 2 × 32.065 / 143.2062 | −0.006 kg. No sulfur leaves in any other form: there is no sulfide, thiosulfate or elemental sulfur in this reaction, unlike in the oxidation steps of the thiuram and isothiocyanate variants |
| Sodium | **65.095 kg** from the caustic: 113.25 × 22.9898 / 39.9971 | **65.096 kg** = 64.969 in the product (404.70 × 22.9898 / 143.2062) + 0.126 as free caustic (0.22 × 22.9898 / 39.9971); the two parts as printed add to 65.095, the unrounded sum is 65.0955 | +0.001 kg |
| Nitrogen | **41.165 kg** from the amine: 132.50 × 14.0067 / 45.0837 | **41.167 kg** = 39.583 in the product (404.70 × 14.0067 / 143.2062) + 1.584 as free amine (5.10 × 14.0067 / 45.0837) | +0.002 kg |

Every difference is below 0.01 kg in 65 to 181 kg; relative to the element flow each is under
0.005 % (sulfur 0.003 %, sodium 0.001 %, nitrogen 0.005 %), and all three come from the rounding of
the mass rows, not from an unaccounted stream. On the active-substance basis the same three checks
scale by 2.47094 and read: sulfur 447.819 in against 447.816 out, sodium 160.843 against 160.847
(160.536 + 0.310), nitrogen 101.720 against 101.719 (97.808 + 3.911) kg per tonne of active substance
(*calculated*).

**These element checks are not independent evidence either**: they test the arithmetic of a balance
built from one reaction equation, and they would close just as well if the real plant lost a tenth of
its carbon disulfide to the vent. What would be independent is a measured yield or a measured feed
rate from a plant; neither was found, and that is recorded as the first Tier 1 gap.

### What the balance does not show

- **Vent losses.** Carbon disulfide is dosed into a hot stirred liquid under a condenser; the share
  that leaves with the vent is **OPEN**, and it is charged to the amine and the carbon disulfide rows
  above as if it were zero.
- **Wash water** for the vessel and the lines is **OPEN**, and so is whether it is recycled into the
  next batch (which it can be, since water is a feed) or discharged.
- **Make-up to final strength.** A plant standardises the solution to a label strength; the water or
  concentrate used for that is **OPEN**.
- **Impurities of the feeds.** The amine and the caustic carry carbonate, chloride and higher amines;
  no specification for either was sourced, so the product impurity profile is **OPEN**.

## Heat of reaction and cooling duty

**The reaction enthalpy is OPEN.** No standard enthalpy of formation for sodium
dimethyldithiocarbamate and no calorimetric heat of reaction for carbon disulfide with a secondary
amine was found in an openly reusable source; published solution-reaction calorimetry covers metal
dithiocarbamate complexes, not this salt, and no value from it is used here. The same gap was recorded
for the xanthate analogue in [#1710](1710-alkyl-xanthates.md).

What can be stated is the **sensitivity**, which is what a design would need next. One tonne of the
40.47 wt% solution carries **2.826 kmol of reaction** (*calculated*). With the heat capacity of the
batch **ASSUMED** at 3.5 kJ/(kg·K), a value a measurement must replace:

| If ΔHr is | Heat released per t of solution | Adiabatic rise of the batch | Mean duty if released over the 1 h dosing period [2, col. 18:42] |
|---:|---:|---:|---:|
| −50 kJ/mol | 141 MJ | 40 K | 39 kW per t of batch |
| −100 kJ/mol | 283 MJ | 81 K | 79 kW per t of batch |
| −150 kJ/mol | 424 MJ | 121 K | 118 kW per t of batch |

The patent's own window — start at 30 °C, never exceed 45 °C [2, col. 18:36 and 18:40–41] — is 15 K
wide. Against the middle row that is **under a fifth of the adiabatic rise**, so essentially all the
reaction heat must be removed as it is generated; loss of cooling during dosing drives the batch past
the boiling point of carbon disulfide, 46.2 °C [7]. Cooling medium, jacket area and the dosing-rate
interlock are **OPEN** and should be the first calculation after the enthalpy is measured or found.

No steam, electricity or cooling-water figure for this process was sourced: **all utilities are OPEN.**
The duties to quantify are feed metering and amine dilution, the reactor cooling above, the condenser
on the vent line, and the scrubber.

## Hazards

Stated as topics to assess with their sourced basis, not as assurances. **No hazard assessment of this
process has been made here.**

- **Carbon disulfide fire and explosion.** Flash point −22 °F (−30 °C), explosive limits 1.3 % to
  50.0 % in air, vapour pressure 297 mmHg, NIOSH classes it a Class IB flammable liquid and warns that
  its vapours may be ignited by contact with an ordinary light bulb [5]. The receipt, metering and
  dosing of 215 kg per tonne of product solution is therefore the dominant fire risk of the plant, and
  it sits on a vessel whose ceiling temperature is one degree below the liquid's boiling point [7].
- **Carbon disulfide toxicity.** NIOSH REL 1 ppm TWA with a 10 ppm short-term limit and a skin
  notation; OSHA PEL 20 ppm TWA, 30 ppm ceiling, 100 ppm 30-minute peak; IDLH 500 ppm; target organs
  the central and peripheral nervous systems, cardiovascular system, eyes, kidneys, liver, skin and
  reproductive system [5]. NIOSH also lists **amines** among the incompatibilities of carbon disulfide
  [5] — which is the reaction this plant runs on purpose, and the reason the dose rate is the control.
- **Release of carbon disulfide and amine from the product in acid.** A dithiocarbamate is the salt of
  a weak acid that is itself unstable, and acidifying the solution reverses the reaction. The only
  pH read here is the patent's own 500 mL batch, checked at pH 12.0–14.0 [2, col. 18:45]; **the pH at
  which the commercial product is held is OPEN**, and whether a plant works to that window is not
  sourced. The quantitative decomposition rate against pH is **OPEN** too, and it governs storage
  specification, spill response, the choice of what may share a drain, and the wastewater pH limit.
  No source read here quantifies it.
- **Residual carbon disulfide and amine in the product and in the vents.** The recipe leaves a 4.00 %
  amine excess in the solution (5.10 kg of free dimethylamine per tonne, *calculated*), and free amine
  in a finished biocide is both an odour and a nitrosamine question. **No measured residual carbon
  disulfide or amine content of a commercial solution was found: OPEN.**
- **Nitrosamine formation.** Secondary amines and their dithiocarbamates are discussed in the
  literature as N-nitrosamine precursors, and the Ullmann article recorded on #957 covers nitrosamine
  formation in this family. **The Ullmann article was not read for this brief and no study of it was
  read either**, so this stays a flagged topic with no number attached: it bears on both the product
  specification and the cooling-water service, where the product meets chlorine and chloramine.
- **Aquatic toxicity and discharge.** The registered label states the product is toxic to fish and
  conditions any effluent discharge on an NPDES permit and prior notification of the sewage treatment
  authority [3, p. 3]. Dithiocarbamates are *used* to precipitate heavy metals [1], so plant effluent
  carrying the product will also carry whatever metal it has picked up.
- **Acute handling.** Signal word DANGER; the label requires goggles or face shield and rubber gloves,
  calls the product harmful or fatal if swallowed and harmful through the skin, and notes possible
  mucosal damage [3, p. 3].

## Missing data

**Before either tier: route evidence.** A document tying one of the three named sites [1] — or any
other plant — to this reaction would settle what §c leaves **OPEN**. Until it exists, every number
below the recipe describes a chemistry, not an operating plant.

**For a Tier 1 (screening) inventory:**

1. Reaction enthalpy and batch heat capacity, hence the cooling duty.
2. Electricity (agitation, pumps), cooling medium and its temperature, and any steam for amine
   dilution or heating to 30 °C.
3. Vent rate and composition, and what treats it (scrubber medium and its consumption, or a thermal
   unit and its fuel).
4. Wash water per batch and its fate.
5. Plant capacity and operating hours. Nothing here fixes either: the only site volume in the open is
   838,885 lb of domestic volume reported by one site for 2023 [1], which is a *reported volume* for
   one year, not a capacity, and not evidence of this route.
6. Whether the amine arrives anhydrous (as `methylamines-1` makes it) or as a 60 % solution, and the
   dilution step if the former.

**For a Tier 2 (balanced flowsheet) inventory, additionally:**

7. Measured yield on carbon disulfide and on amine, separating reaction loss from vent loss.
8. Decomposition rate of the product against pH and temperature, and its shelf life.
9. Residual carbon disulfide, amine and nitrosamine content of a commercial solution.
10. Feed specifications: amine assay and higher-amine content, caustic carbonate and chloride,
    carbon disulfide purity.
11. Solution properties for the model: density, heat capacity, freezing point and viscosity against
    concentration; vapour–liquid equilibrium for carbon disulfide and dimethylamine over the alkaline
    aqueous liquor. None of these were found for this salt.
12. Materials of construction: an alkaline sulfur-bearing liquor with free amine, handled with carbon
    disulfide; **OPEN**, needs its own corrosion review.

## Open questions for the reviewer

- Is the ~40 % sodium salt solution the right first entry, or should the library go straight to a
  solid (thiram or ziram) so that the filter and dryer are covered too?
- Should the reference amine be dimethylamine (library feed present, biocide service documented) or
  methylamine (far larger agricultural use volume as metam sodium [4, p. 17], and it feeds
  [#1709](1709-isothiocyanates.md))?
- **Is a brief whose route has no industrial evidence (§c) worth carrying forward at all, or should
  #957 stay a family pointer until a plant document is found?** A 500 mL flask is the whole of the
  process evidence here, and the plant mode and capacity are unsourced as well.
- Should `methylamines-1` grow an aqueous amine grade, or should this process carry the dilution?

## Next deliverable

After review of product and amine: **a block flow diagram with a stream register** for the reference
case, per tonne of product solution until capacity and operating hours are settled, carrying metam
sodium as a named second grade through the same equipment. A Tier 1 inventory needs items 1 to 6
above first. There is no automatic step to a balanced PFD or to 3D work.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | What was read | Reuse position |
|---|---|---|---|
| 1 | US EPA, *2024 Chemical Data Reporting public database* (CSV release, [access page](https://www.epa.gov/chemical-data-reporting/access-cdr-data), file `2024-cdr-public-csv-data.zip`, April 2026) | *Nationally Aggregated Production Volumes* for CAS 128-04-1, 137-26-8 and 137-30-4; *Manufacture-Import Information* rows for 128-04-1 (three sites, activity, domestic and import columns, exported volume, concentration band, physical form); *Industrial Processing and Use Information* rows for 128-04-1; and **p. 2 of the `2024 CDR Public Database Dictionary.pdf` inside the same archive**, for the definitions of the production-volume columns. CAS 128-03-0 is absent from all four CSV files. The database carries no route, process or technology field | Work of the US federal government; no copyright asserted |
| 2 | E. C. Ward et al. (Nalco), *Sulfur based corrosion inhibitors*, [US 8,123,982 B2](https://patents.google.com/patent/US8123982B2/en), granted 28 February 2012 | Example 1 in full, col. 18:22–46, read from the patent scan at `patentimages.storage.googleapis.com/pdfs/US8123982.pdf`, page 26; line numbers taken from the printed 5/10/…/65 markers in the gutter of that page. Example 2 (the diethyl salt) seen but not used | Patent note below |
| 3 | US EPA Office of Pesticide Programs, Antimicrobials Division, *Notice of Pesticide Registration and accepted label, SDDC, EPA Reg. No. 45728-29*, registrant Taminco, Inc., stamped [12 June 2009](https://www3.epa.gov/pesticides/chem_search/ppls/045728-00029-20090612.pdf) | PDF pages 1, 3 and 4 (label pages 1 and 2 of 3): registration notice, ingredient statement, precautionary and environmental hazard statements, directions for use and Table 1. PDF page 5 not read | Work of the US federal government; the label text was submitted by the registrant, so only facts are restated |
| 4 | US EPA, Biological and Economic Analysis Division, memorandum *Overview of the Use and Usage of Soil Fumigants*, [15 June 2005](https://archive.epa.gov/pesticides/reregistration/web/pdf/soil_fumigant_use.pdf) | PDF p. 2 (cover memorandum), p. 5 (list of tables and figures) and **p. 19 = document p. 17**, "Metam Sodium and Potassium — Use and Usage". Tables 1 to 3 and Figures 4 and 5 not read | Work of the US federal government; no copyright asserted |
| 5 | NIOSH, *Pocket Guide to Chemical Hazards*, [carbon disulfide](https://www.cdc.gov/niosh/npg/npgd0104.html) (page last reviewed 30 October 2019) | Exposure limits, IDLH, flash point, explosive limits, vapour pressure, incompatibilities, target organs, flammable-liquid class | Work of the US federal government; no copyright asserted |
| 6 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) **1.5.2** (2026), `chemicals.elements.molecular_weight` and `simple_formula_parser` | Molar masses only | MIT licence |
| 7 | Normal boiling point of carbon disulfide, **319.35 K (46.2 °C)**, from `chemicals` 1.5.2 `chemicals.phase_change.Tb` for CAS 75-15-0 [6] | One value | MIT-licensed code; the underlying datum is a tabulated literature boiling point, restated as a fact |
| 8 | *Dithiocarbamic Acid and Derivatives*, Ullmann's Encyclopedia of Industrial Chemistry, [DOI 10.1002/14356007.a09_001.pub2](https://doi.org/10.1002/14356007.a09_001.pub2) | **Not read here.** The cross-reference comment on #957 records which sections it covers | Read record only; no value from it is used on this page |

**Patent note.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that US
patent text is typically not under copyright unless it carries a notice under 37 CFR 1.71(d); no such
notice was seen on the pages read. Single facts and numbers are used. The charge masses and the assay
are the patentee's own laboratory report for a 500 mL flask, **not plant data**, and patent validity
was not checked. Patent expiry is a question of patent law, not of copyright reuse.

**Found but not read:** S. Padhye, C.-H. Kim and C.-H. Huang, on dithiocarbamates as nitrosamine
precursors with chloramine and ozone (*Water Research*, 2012), seen as a search result only; it would
bear on the nitrosamine question above and on the cooling-water service.
