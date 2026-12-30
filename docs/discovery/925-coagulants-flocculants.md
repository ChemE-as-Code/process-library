# Anionic polyacrylamide flocculant powder

[Issue #925](https://github.com/ChemE-as-Code/process-library/issues/925) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: from the broad title "coagulants and flocculants", take a dry anionic polyacrylamide powder with about 28 mol% sodium acrylate, made by batch gel polymerisation in water, then granulation, gas-fired drying and milling.** The library has no polymeric flocculant. A public permit file for a 120 kt/a plant gives the process steps, yearly feeds and utility demand (1).

**The plant in that file is authorised, but no source read shows its polymer unit running.** The file says the same process already runs at the company's Andrézieux site (1, p. 8). The output there is **OPEN**.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne. Gas volumes in Nm³ are at normal conditions.

## Why this product

| Library entry | What it covers | Left for this issue |
| --- | --- | --- |
| `aluminium-sulfate-1` | Alum, an inorganic coagulant | Nothing |
| `ferric-chloride-1` | Ferric chloride, an inorganic coagulant | Nothing |
| [Brief for #842](842-polyaluminium-chloride.md) | Polyaluminium chloride solution | Nothing. That brief asks a maintainer to settle whether #842 or #925 owns it |
| `polyacrylic-acid-1` | Polyacrylate **dispersant** solution, which keeps solids apart | The opposite function. Its design file excludes acrylamide |
| [Brief for #814](814-superabsorbent-polymers.md) | Crosslinked polyacrylate that swells but does not dissolve | A soluble polymer. The gel, drying and milling steps are similar |
| **None** | Polymeric flocculant | **This brief** |

**Overlap to settle:** #1146 (polyacrylamide) and #999 (polymer flocculants) point to the same plant. One process should serve all three. A maintainer should choose the owner before a folder is opened.

### Selected grade

| Property | Basis | Status |
| --- | --- | --- |
| Polymer | Acrylamide and sodium acrylate copolymer, not crosslinked | Selected |
| Anionic charge | 28.0 mol%, or 34.0 wt% sodium acrylate | *Calculated* from yearly feeds, [below](#what-the-yearly-feeds-show). An average over all grades, not one sold grade |
| Water | 10 wt% | (1, p. 15) |
| Particle size | 0.1–1.5 mm, under 3% fines | (1, pp. 15–16) |
| Molar mass or viscosity | – | **OPEN**. It decides the flocculant's performance |
| Residual acrylamide | At most 0.05 wt% (500 mg/kg) | Design target, **ASSUMED**. Reason below |
| Packaging | Bags of 10–25 kg, big bags of 750–1,000 kg, or bulk | (1, p. 16) |

### Residual acrylamide

No specification for this exact product was found. Three open limits frame it:

- **US drinking water:** the monomer content times the dose must not exceed 0.05% at 1 ppm (2). This is the source of the 0.05 wt% target.
- **EU drinking water:** at most 0.10 µg/L, calculated from the maximum release from the polymer (3).
- **EU grouting use:** acrylamide is banned at 0.1 wt% or more (4).

If all monomer is released, a powder with 0.05 wt% may be dosed at up to 0.2 mg/L under the EU value. At 1 mg/L the powder would need 0.01 wt% or less (*calculated*). **So the 0.05% target does not make this a general EU drinking-water grade.**

## Routes and demonstrated scale

| Route | Demonstrated scale | Evidence | Decision |
| --- | --- | --- | --- |
| **Batch gel polymerisation in tubes, then drying to powder** | Two lines of 60 kt/a, authorised (1, p. 7; 5, p. 2). Operation at Andrézieux without a figure (1, p. 8) | Steps, temperatures, yearly feeds, gas, power and emissions (1, pp. 14–23) | **Selected** |
| Continuous gel polymerisation on a belt, then drying to powder | 3,000 kg/h of monomer solution at 43% monomer, or about 1.3 t/h of polymer (*calculated*) (6, col. 7, ll. 41–47). Whether this was a commercial line is **OPEN** | **Cationic** powder, 30 min on the belt, 570 ppm residual monomer (6, col. 7, ll. 46–58) | Main alternative |
| Inverse (water-in-oil) emulsion | About 370 kg in a 100 US gal reactor, at about 29% monomer (*calculated* from the charges) (7, Example 16, col. 28). Commercial emulsion lines run at Riceboro, USA (8, p. 3), capacity **OPEN** | **Cationic** recipe with oil, surfactants and initiator (7) | Variant for a liquid grade |
| Aqueous dispersion in salt solution | About 1 kg laboratory batch at 15% polymer (7, Example 4, cols. 13–14). Commercial scale **OPEN** | **Cationic** recipe with ammonium sulfate (7) | Not selected |
| Homopolymer, then partial hydrolysis with caustic | **OPEN** | Not researched | Other way to an anionic grade |

**Why the gel powder route:**

- It is the only route found with plant-size feeds and utilities.
- The powder carries no oil phase and little water to the user.
- Its drawback is drying: about 2 t of water per tonne of powder.

**Cationic grades matter too.** They are the type added to dewater sewage sludge (6, col. 1). They need a cationic monomer that the library does not make, so they are a later variant.

**Acrylamide supply.** The same file covers a 200 kt/a unit for 50% acrylamide with a biological catalyst (1, pp. 9 and 18). It stays outside the boundary here, because acrylamide is also sold as a product and deserves its own entry. No library process makes it.

### Status of the reference plant

- **Authorised** in October 2019 (9, p. 3). Inspectors still list 120 kt/a of polyacrylamide and 200 kt/a of 50% acrylamide in August 2026 (5, p. 2).
- **Commissioned:** the same report says the August 2024 start-up covered only one unit, for a different monomer (5, p. 2).
- **The numbers in (1) are therefore design estimates, not measurements.**

## What the yearly feeds show

The file lists the feeds of the polymer unit in tonnes per year (1, Table 8, p. 18). It withholds the name of the 90% liquid. We read it as **acrylic acid (inferred)**: the flow diagram shows a sodium acrylate step (1, p. 8), and the amounts fit.

| Feed | Solution, t/a | Pure, t/a | Mmol/a (*calculated*) |
| --- | ---: | ---: | ---: |
| Acrylamide, 50% | 142,680 | 71,340 | 1,003.7 |
| Acrylic acid, 90% (inferred) | 31,260 | 28,134 | 390.4 |
| Sodium hydroxide, 50% | 31,260 | 15,630 | 390.8 |

Three checks (*calculated*):

1. **Caustic matches the acid:** 390.8 / 390.4 = 1.001, so the acid is fully neutralised.
2. **Charge:** 390.4 / (1,003.7 + 390.4) = 28.0 mol%.
3. **Output:** 71,340 t of acrylamide plus 36,716 t of sodium acrylate give 108,056 t of polymer. At 10% water this is **120,062 t of powder, against a stated capacity of 120,000 t**.

**One figure does not fit.** The same table gives 100,000 t/a of polyacrylamide product. That is below both the dry polymer and the powder calculated here. The reason is **OPEN**; this brief uses the capacity.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of powder, 10% water, with 893.6 kg of active polymer | Selected |
| Per tonne of active polymer | Multiply by 1.119 | *Calculated* |
| Capacity | One line, 60 kt/a | (1, p. 7) |
| Operating time | 8,760 h/a, so 6.85 t/h | **ASSUMED**. It fits the 7 t/h in (1, p. 15) and the [emission table](#drying-air) |
| Acrylamide | 50 wt% in water | (1, p. 18). Inhibitor and impurity limits **OPEN** |
| Acrylic acid | 90 wt%, stored at 12 °C | (1, pp. 16–17); identity inferred |
| Caustic soda | 50 wt% | (1, p. 18) |
| Process water | Treated by reverse osmosis | (1, p. 20) |

**Inside:** acrylic acid dilution and neutralisation, monomer make-up and chilling, nitrogen purge, polymerisation, granulation, drying, milling, sieving, fines return, blending, packaging, dust filters.

**Outside:** acrylamide, acrylic acid and caustic production, water treatment, effluent treatment, and dissolving the powder at the user.

```text
acrylic acid 90% ─►[1 Neutralise]◄─ caustic soda 50%
                        │
acrylamide 50% ──►[2 Monomer make-up, chill to ~0 °C]◄── treated water
                        │
nitrogen ────────►[3 Purge, add initiators, batch tube reactor]
                        │ gel, 65–75% water, up to ~95 °C
                        ▼
lubricant ───────►[4 Pre-crush and granulate to 4–8 mm]◄──────┐
                        │                                     │
natural gas, air ►[5 Pre-dryer and fluid-bed dryers]─► exhaust│
                        │ powder, 10% water                   │
                        ▼                                     │
                  [6 Mill and sieve]────────── fines ─────────┘
                        │
flow aids ───────►[7 Blend and pack]─► 1 t powder
```

This outline is our own arrangement of the steps in (1, pp. 14–16).

1. **Neutralisation and make-up.** Water goes in first. External exchangers cool the solution to about 0 °C (1, p. 15).
2. **Polymerisation.** Nitrogen removes oxygen, then the initiators are added. The gel heats itself to about 95 °C, below the boiling point of water (1, p. 15). Batch time is **OPEN**.
3. **Residual-monomer control.** The feeds include 2.5 kg of the azo initiator AIBN per tonne of powder, far more than the peroxide and persulfate together (*calculated* from 1, p. 18). We take part of it to be there to burn out monomer late in the batch (**ASSUMED**). Whether a further treatment is needed to reach 0.05% is **OPEN**.
4. **Drying.** Product temperature is at most 100 °C (1, p. 15).
5. **Fines.** They return to the pre-crusher (1, p. 16).

## Mass balance per tonne

Base case: 28 mol% acrylate, gel with 30% solids (the middle of 65–75% water), 10% water in the powder.

**ASSUMED simplifications:**

- No polymer is lost.
- All additives stay in the powder, except the nitrogen that AIBN releases.
- The 0.5 kg of residual acrylamide is counted within the solids.

Additive rates are yearly feeds divided by 120,000 t (1, p. 18).

| Step | Calculation | Result |
| --- | --- | ---: |
| Nitrogen from AIBN | 2.50 × 28.014 / 164.21 | 0.43 kg |
| Solids from monomers | 1,000 − 100 − 3.78 − (2.50 − 0.43) − 0.02 | 894.1 kg |
| Average monomer unit | 0.72 × 71.078 + 0.28 × 94.045 | 77.509 kg/kmol |
| Monomer units | 894.1 / 77.509 | 11.536 kmol |
| Acrylamide | 11.536 × 0.72 × 71.078 | 590.4 kg |
| Acrylic acid | 11.536 × 0.28 × 72.063 | 232.8 kg |
| Sodium hydroxide | 11.536 × 0.28 × 39.997 | 129.2 kg |
| Water from neutralisation | 11.536 × 0.28 × 18.015 | 58.2 kg |
| Gel | (894.1 + 2.5) / 0.30 | 2,988.8 kg |

| Per t of powder | In, kg | Out, kg |
| --- | ---: | ---: |
| Acrylamide solution, 50% | 1,180.7 | |
| Acrylic acid, 90% | 258.6 | |
| Caustic soda, 50% | 258.4 | |
| Added water | 1,288.6 | |
| AIBN | 2.5 | |
| Peroxide and persulfate | 0.02 | |
| Lubricant oil | 3.8 | |
| Powder | | 1,000.0 |
| Water evaporated | | 1,992.2 |
| Nitrogen from AIBN | | 0.4 |
| **Total** | **2,992.6** | **2,992.6** |

**Residual: 0.0 kg, below the 0.5 kg/t limit.** Added water and evaporated water follow from the chosen gel strength, so this checks the arithmetic, not a plant.

**The powder holds** 893.6 kg of polymer, 0.5 kg of acrylamide, 100.0 kg of water, 3.8 kg of lubricant and 2.1 kg of initiator residue.

**Water account, kg:** 590.4 with acrylamide, 25.9 with acrylic acid, 129.2 with caustic, 1,288.6 added and 58.2 formed make 2,092.2 in the gel (rounded). Of this, 1,992.2 evaporates and 100.0 stays in the powder.

**Independent check:** the plant's own 142,680 t/a over 120,000 t is 1,189 kg of acrylamide solution per tonne, 0.7% above our figure.

**Not in the balance:**

- **Urea and sodium chloride** are prepared for the process (1, p. 8), and salts and silica are blended in as flow aids (1, p. 16). Amounts are **OPEN**. They would lower the polymer content.
- **Lubricant loss.** The file's maximum for aliphatic vapour is about 245 t/a for both lines (1, Table 10, p. 23), or 2.0 kg/t against 3.8 kg/t fed (*calculated*). Up to about half could evaporate.
- **Purge nitrogen:** **OPEN**.

### Sensitivity

| Case | Acrylamide solution, kg | Acrylic acid 90%, kg | Caustic 50%, kg | Water evaporated, kg |
| --- | ---: | ---: | ---: | ---: |
| Base | 1,180.7 | 258.6 | 258.4 | 1,992 |
| Gel with 25% solids | 1,180.7 | 258.6 | 258.4 | 2,590 |
| Gel with 35% solids | 1,180.7 | 258.6 | 258.4 | 1,565 |
| Powder with 8% water | 1,207.1 | 264.4 | 264.2 | 2,059 |
| Powder with 12% water | 1,154.3 | 252.8 | 252.6 | 1,926 |
| 20 mol% acrylate | 1,343.7 | 189.2 | 189.1 | 1,992 |
| 35 mol% acrylate | 1,044.3 | 316.7 | 316.4 | 1,992 |

All varied inputs other than the base case and the 25–35% gel range are **ASSUMED**.

| Residual acrylamide in the powder | Acrylamide conversion needed (*calculated*) |
| ---: | ---: |
| 0.1 wt% | 99.83% |
| **0.05 wt%** | **99.92%** |
| 0.01 wt% | 99.98% |

**Conversion hardly changes the feeds, but it decides whether the product can be sold.** Gel strength decides the drying load.

## Energy

### Natural gas

| Item | Calculation | Per t of powder |
| --- | --- | ---: |
| Plant file, both lines | 4,956 Nm³/h (1, p. 19) × 8,760 h / 120,000 t | 362 Nm³ |
| As heat | × 31.65 MJ/Nm³ (10) | 11.5 GJ |
| Direct CO₂ | × 56.1 kg/GJ (10) | 642 kg |
| Our estimate: evaporation | 1,992 kg × 2,441.7 kJ/kg at 25 °C (11) | 4.9 GJ |
| Our estimate: heating the air | 300,000 Nm³/h from 10 to 51 °C | 2.3 GJ |
| **Our estimate, total** | | **7.2 GJ** |

- **Treat 11.5 GJ/t as an upper value.** It assumes that the stated hourly rate runs all year. A later review of the project gives 3,600 instead of 5,415 Nm³/h for the whole first phase (9, p. 9). All of that lower rate would be 8.3 GJ/t.
- **A second source agrees on CO₂.** The same review puts the polyacrylamide units at 78,000 t/a (9, p. 9), or 650 kg/t. Our 642 kg/t rests on the higher gas rate.
- **Our estimate** uses air at 1.293 kg/Nm³ and 1.006 kJ/(kg K), and an inlet at 10 °C (**ASSUMED**). It leaves out dryer losses and the heat already in the gel.

### Drying air

**The stated exhaust flow is too small.** The file gives 30,000 m³/h at 51 °C (1, p. 15). One line must remove 13.6 t/h of water. Saturated air at 51 °C holds 0.091 kg of water per kg of dry air (*calculated* with 11), so 30,000 m³/h could carry only about 3 t/h.

**The emission table points to ten times more.** Its maximum yearly dust emission of 13,140 kg per line at 5 mg/Nm³ (1, p. 23) gives 300,000 Nm³/h over 8,760 h. The nitrogen oxide figures give the same flow. At that flow the exhaust holds about 0.035 kg of water per kg of air, which is possible. This brief uses 300,000 Nm³/h. The true flow is **OPEN**.

### Electricity and reaction heat

- **Electricity:** 9,400 kVA of connected demand for the polymer unit (1, p. 19). At full load all year and a power factor of 1 this is 686 kWh/t, an upper value. Real use is **OPEN**.
- **Reaction heat:** no open value for this copolymer was found. With 72.5 kJ/mol, measured for acrylic acid (12), as a stand-in for both monomers (**ASSUMED**), a 30% gel would warm by about 83 K. A 35% gel would warm by about 101 K. The file reports roughly 0 to 95 °C (1, p. 15), so the size is plausible. Gel heat capacity was **ASSUMED** as 4.18 kJ/(kg K) for water and 1.5 for solids.
- **Chilling** the monomer solution to 0 °C, and neutralisation heat: **OPEN**.

## Library links

Checked against `processes/`, `coverage.yaml` and `docs/discovery/`. No entry for acrylamide or polyacrylamide was found.

| Entry | Relation |
| --- | --- |
| `acrylonitrile-1` | Feed of the missing acrylamide step. By theory, 0.747 kg per kg of acrylamide, so at least 441 kg per t of powder (*calculated*). One 60 kt/a line needs about 26 kt/a, or 22% of that process |
| `acrylic-acid-1` | **Direct feed.** One line needs about 14 kt/a, or 14% of its 100 kt/a. It makes glacial acid, so dilution to 90% is added |
| `chlor-alkali-1` | **Direct feed** of 50% caustic soda, 258 kg/t |
| `aibn-1` | Initiator, 2.5 kg/t. Design brief only |
| `polyacrylic-acid-1` | Not a feed. Template for acrylic acid storage and neutralisation |
| `wwtp-a2o`, `wwtp-mle` | Possible users in primary treatment. A study used 0.5 mg/L of anionic polymer with 40 mg/L of ferric chloride (13). On 18,446 m³/d this is 9.2 kg/d (*calculated*). **Neither model has a primary settler**, so there is no place for it yet |
| `utility-wwtp` | Leaves out polymer for sludge dewatering. That use calls for a cationic grade |
| `ferric-chloride-1` | Coagulant used together with this polymer in (13) |
| `kraft-pulp-1` | Possible user in effluent treatment. Dose **OPEN** |
| `alumina-1`, `potassium-chloride-1`, `hard-coal-preparation-1` | Each names a flocculant without an amount. Whether this grade suits them is **OPEN** |

## Hazards to address in a design

**Not assessed.** Starting points:

- **Runaway polymerisation.** The batch has no cooling once it starts. The safeguard is the cold, dilute feed (1, p. 15). A warm or too concentrated batch could reach boiling: the estimate above gives about 101 K for a 35% gel.
- **Unwanted polymerisation in storage.** This applies to acrylamide and acrylic acid. Temperature limits, inhibitor and oxygen needs are **OPEN**.
- **Toxic monomer.** Acrylamide is classed in the EU as a category 1B carcinogen and mutagen (4, recitals). The permit file gives a maximum of 0.02 mg/Nm³ of acrylamide at the dryer stack (1, p. 23).
- **Hydrogen cyanide.** The file allows for up to 2 mg/Nm³ in the dryer exhaust (1, p. 23). It does not name the origin, so this is **OPEN**.
- **Dust.** The powder is combustible though hard to ignite (1, p. 16). Dust explosion data are **OPEN**.

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. A decision on ownership among #925, #999 and #1146, and on a separate acrylamide process.
2. Evidence of a running plant: output, measured gas, power and yield.
3. A sold grade with charge, molar mass or viscosity, and residual acrylamide.
4. Amounts of urea, salts and silica, and so the true polymer content.
5. The reason for 100,000 t/a in one table and 120,000 t/a elsewhere.
6. Water use, effluent and waste per tonne of powder. The file gives them for the whole site only.

**For Tier 2** (flowsheet and simulation):

1. Heat of copolymerisation and gel heat capacity.
2. Kinetics, or a fixed conversion with batch time, and the residual-monomer step.
3. Drying curve, water sorption of the polymer, air flow and temperatures.
4. Batch size and number of reactors, chilling duty.
5. Milling, sieving and fines recycle rate.
6. Off-gas treatment, dust explosion and runaway studies.

## Sources

Only facts are used, restated in our own form. No text, table or figure is reproduced. All sources were read on 29 December 2026.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Bertin Technologies for SNF, [permit application, part 3: site description, Gravelines](https://www.eib.org/attachments/registers/87921888.pdf), ref. 009441-101-DE003-A, undated, in French, from the public register of the European Investment Bank | Whole document; page numbers as printed | Company copyright, reproduction reserved. Facts only |
| 2 | [40 CFR 141.111](https://www.ecfr.gov/current/title-40/section-141.111) | Whole section | US government work |
| 3 | [Directive (EU) 2020/2184](https://www.legislation.gov.uk/eudr/2020/2184/annex/I), UK archive copy | Annex I, Part B, acrylamide | EU legal text |
| 4 | [Regulation (EU) No 366/2011](https://www.legislation.gov.uk/eur/2011/366/annex), entry 60 of REACH Annex XVII | Annex. The [recitals](https://eur-lex.europa.eu/eli/reg/2011/366/oj) were seen only as a search extract | EU legal text |
| 5 | DREAL Hauts-de-France, [inspection report for Flocryl, visit of 6 August 2026](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/fVdrscaNTfQrTcJvxwQA7PBmtwyBaovD), 26 August 2026, in French | Site description | French public authority. Facts only |
| 6 | [US 10,647,823 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10647823), adiabatic gel polymerization process, 2020 | Cols. 1–2 and 7–8 | US patent. Facts only |
| 7 | [US 6,605,674 B1](https://patentimages.storage.googleapis.com/pdfs/US6605674.pdf), structurally modified polymer flocculants, 2003 | Examples 4 and 16 | US patent. Facts only |
| 8 | Georgia EPD, [application review TV-220387, SNF Riceboro](https://epd.georgia.gov/document/document/17900011narpdf/download), 2018 | Table 1, pp. 2–3 | State document. Facts only |
| 9 | French environmental authority (Ae), [opinion 2020-45 on the Flocryl project](https://www.igedd.developpement-durable.gouv.fr/IMG/pdf/201104_flocryl-gravelines_59_delibere_cle224c37.pdf), 4 November 2020, in French | Summary and section 2.3 | French public authority. Facts only |
| 10 | Kortes and van Dril, [Decarbonisation options for the Dutch aluminium industry](https://pbl.nl/downloads/pbl-2019-decarbonisation-options-for-the-dutch-aluminium-industry-3479pdf), PBL and TNO, 2019 | Net heating value and CO₂ factor, p. 35 and footnote 32 on p. 40; taken from the [brief for #889](889-prebaked-carbon-anode.md), not reread | Free; parts may be reproduced with the source |
| 11 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, module `iapws` (IAPWS-95; Wagner and Pruß 2002, not read) | Heat of evaporation at 25 °C; vapour pressure at 51 °C (12.98 kPa); molar masses | MIT |
| 12 | [Isothermal heat flow calorimetry for one-step determination of polymerization heat and rate of poly(acrylic acid) at varying pH](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12915094/), RSC Advances, 2026 | Measured value and licence only | CC BY 3.0 |
| 13 | Johnson et al., [Enhanced Removal of Heavy Metals in Primary Treatment Using Coagulation and Flocculation](https://owp.csus.edu/research/papers/wastewater/Metals-Coag-KNO.pdf), copy at California State University, Sacramento, undated | Literature review and jar-test sections | No open licence found. Single facts only |

**Not read:** the [product catalogue linked in the issue](https://www.chamber.org.il/media/158309/catalogo-chemipol-aguas-ingl%C3%A9s-27-9-17.pdf#page=3) (vendor literature) and the Ullmann article [Coagulants and Flocculants](https://doi.org/10.1002/14356007.a11_251.pub2), a lead from the issue only.
