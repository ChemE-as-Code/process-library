---
stage: design-brief/v1
issue: 1110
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
    document: 1110-butyl-rubber.md
    issue: 1110
    author: claude
  sha256: fd144e63c5b8d8e05b372c0af660f59d461605f94697f119876d155e1f3f1955
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of regular butyl rubber in dried bales as functional unit; Routes
          and industrial evidence adds an ASSUMED 50 kt/a over 8,000 h/a, 6.25 t/h.
      feeds:
        state: present
        evidence: 'Plant balance per tonne of bales: 966.6 kg isobutene, 34.0 kg isoprene, 5.6 kg methyl
          chloride make-up, 0.8 kg AlCl3, 0.7 kg NaOH, 10 kg calcium stearate, 1 kg antioxidant and 1,169
          kg strip steam, with library producers mapped for most of them.'
      product_grade_state:
        state: present
        evidence: 'Product table: 1.85 mol% isoprene units, Mooney 51 at 125 °C, at most 0.3 wt% volatiles
          and ash, the ARLANXEO RB 301 grade, as dried bales. Halobutyl is excluded.'
      route:
        state: present
        evidence: Routes table selects cationic slurry polymerisation in methyl chloride with AlCl3 at
          -96 °C; solution and extruder routes are rejected with reasons.
      boundary:
        state: present
        evidence: Boundary lists nine inside steps from feed drying to baling and vent collection, including
          refrigeration and reactor washing; monomer, methyl chloride and additive making, steam raising
          and treatment units are outside.
      assumptions:
        state: present
        evidence: 'Marked ASSUMED in Reactor basis and Plant balance: pilot conversion of 87% paired with
          25 wt% slurry, 2% purge of unreacted isobutene, 0.2% methyl chloride loss, no isoprene recycle,
          stoichiometric caustic, 50% and 10% crumb moisture.'
      comparison:
        state: present
        evidence: Reactor basis compares with Exxon pilot Example 11A (3 wt% isoprene feed, 87% conversion,
          14 against 25 wt% slurry), and the recycle gas check sets 5.0 wt% hydrocarbons against a published
          1-9 wt%.
      target:
        state: present
        evidence: Thin. Priority calls the reactor balance good enough for a concept model, which is the
          only next output named; no diagram or stream table is specified.
    consistency:
      confirmed: true
      evidence: 'Reran the printed script: all six sensitivity cases, both balance tables, the heat duties
        (0.95, 0.87 and 2.17 GJ) and the 209 + 71 kWh/t minimum work reproduce. Hand checks: 22.1 kg isoprene
        in 986 kg polymer is 1.85 mol%; 65% and 88% monomer uptake; 147.3 kg of hydrocarbon in the unreacted
        stream is 5.0 wt%; 606 Mg/a at 64% implies about 950 Mg/a. The purity and capacity figures quoted
        for isobutene-tba-1, isobutene-1, chloromethane-1 and the isoprene brief match those files. The
        eight items agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: 4 (6 GJ plus about nine tonnes of steam per tonne, no basis given), 6 (RB
        301 figures), 7 (120 kt/a, 2019 and 2021 start-ups, R1675 ranges, stearate limit), 10 (150, 100
        and 150 kt/a; it says output at Zwijndrecht had already stopped in 2023), 16 (one butyl and one
        halobutyl source, 606 Mg/a, 64%). Unreachable: patents 1, 2, 3, 8, 9, 11, 12 and 13 (HTTP 429),
        5, 15 and 17 (robots rule). Source 14 was seen only as repository pages, which do not show the
        property values. The selected route, reactor balance and operating conditions rest on the unread
        patents.'
    open:
    - 'Unreachable sources: US 4,252,710 [1] carries the reactor balance, conversion and slurry strength;
      US 5,035,794 [2] the route, flash and isoprene practice; US 3,005,808 [3] the recycle gas and poisons;
      US 7,960,491 [8] the commercial sequence; EP 0 209 253 [9] the extruder route and refrigeration
      share; US 2,995,544 [11], US 2,844,569 [12] and US 5,527,870 [13] the columns, crumb moisture and
      heat of polymerisation (all HTTP 429); the RFF paper [5], 40 CFR 63 subpart U [15] and 29 CFR 1910.1000
      [17] (robots rule) the lack of energy data and the US limits. The property values from the packages
      in [14] were not checked either. Needed: a reading of these at the cited columns, first [1], [2]
      and [8].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured methyl chloride loss, metered electricity and steam, and the ethylene refrigeration cascade,
      which the brief wants closed before any emission or energy result is published.
    - Poison limits for water, methanol and ethers in the feeds, flash pressure, stripping stages and
      reactor washing cycle.
    - Hazard study, including loss of cooling, fouling and relief.
---
# Butyl rubber by cationic slurry polymerisation

**Unreviewed discovery brief** for
[#1110](https://github.com/ChemE-as-Code/process-library/issues/1110) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity and review: **not assessed**.

**Recommendation: one entry for regular butyl rubber.** Isobutene and a little isoprene polymerise
in liquid methyl chloride at about −96 °C. The rubber leaves as a slurry, is flashed into hot water,
dried and baled. Methyl chloride and unreacted isobutene go round again.

What the evidence supports:

- **Reactor balance: usable for screening.** An Exxon pilot run gives all feeds and the effluent [1].
- **Flash and recycle: partly.** Patents give flash conditions and one recycle gas flow [2, 3].
- **Losses, purge and wastewater: OPEN.** The values below are our own choices.
- **Energy: OPEN.** One trade article gives totals without a basis [4]. A 2022 study of rubber
  carbon footprints found no public figure and used polybutadiene instead [5].

Numbers in brackets point to the [sources](#sources). *Calculated* values come from the
[script](#calculation), **ASSUMED** marks our own choices, and **OPEN** marks a gap. t is a metric
tonne.

## Product

**Functional unit: 1,000 kg of regular butyl rubber in dried bales at the plant gate.** Packaging is
not included.

| Property | Target | Basis |
|---|---|---|
| Isoprene units | 1.85 mol% | ARLANXEO X_Butyl RB 301, nominal unsaturation [6] |
| Mooney viscosity, ML (1+8) at 125 °C | 51 | The same grade [6] |
| Volatiles; ash | At most 0.3 wt% each | The same grade [6] |
| Antioxidant, non-staining | Above 0.03 wt% | The same grade [6]; 0.1 wt% used here, **ASSUMED**, inside Lanxess's 0.02–0.15 wt% [8, cols. 9–10] |
| Calcium stearate | 1.0 wt% | **ASSUMED**; Reliance Sibur allows up to 1.2 wt% in its butyl grades [7] |

Reliance Sibur's grade R1675 is close: Mooney 46–56 and 1.4–1.8 mol% unsaturation [7].

**Halobutyl rubber is out of scope.** It is made from butyl rubber in a further step: dissolve,
react with chlorine or bromine, neutralise, strip again. It needs its own functional unit and halogen
balance, so it should be a later variant downstream of this entry. Compounding and tyre making are
also excluded.

## Routes and industrial evidence

| Route | Evidence | Decision |
|---|---|---|
| **Slurry in methyl chloride with AlCl3** | Exxon calls it the general commercial method [2, col. 3]. Lanxess describes the same equipment as the commercial standard [8, col. 1] | **Selected** |
| Solution polymerisation | Reaches only about 8–12 wt% polymer, against about 30 wt% in slurry [1, background]. It could feed halogenation without dissolving bales | Rejected for this brief |
| Boiling polymerisation in an extruder, −70 to +15 °C | Enichem patent application with a 10 kg/h example [9] | Rejected: no plant found |

| Site | Capacity, kt/a | Note |
|---|---:|---|
| ARLANXEO, Sarnia, Canada | 150 | [10] |
| ARLANXEO, Singapore | 100 | [10] |
| ARLANXEO, Zwijndrecht, Belgium | 150 | Closure announced [10] |
| Reliance Sibur, Jamnagar, India | 120 | Butyl from 2019, halobutyl from 2021 [7] |

These are listed site capacities, and regular and halogenated grades are not separated. **No source
read ties a named site to the slurry route**, so the deployment evidence in the issue stays
unverified at site level. The link from Lanxess's patent [8] to the sites ARLANXEO now runs is our
inference.

**Model capacity: 50 kt/a over 8,000 h/a, 6.25 t/h** (**ASSUMED**). Exxon's isoprene patent uses a
plant of 50,000 "ton/yr" as its example [2, col. 1]. Present sites are two to three times larger.

## Boundary

**Inside**

1. **Feed preparation.** Mix isobutene, isoprene and recycled methyl chloride; dry and chill.
   Dissolve AlCl3 in pure methyl chloride.
2. **Polymerisation** at −96 °C, the temperature of the pilot run [1, col. 24]. The usual range is
   −90 to −100 °C, in a draft-tube reactor with a circulation pump [2, col. 3].
3. **Refrigeration.** Ethylene boils in the reactor jacket [8, cols. 5–6]. The compressors and the
   warmer refrigerant stage that condenses the ethylene (**ASSUMED** layout) are inside too.
4. **Flash** into hot water with steam at 65–75 °C and 140–1,180 kPa [2, col. 3]. Sodium hydroxide
   added to the water neutralises the catalyst [8, cols. 9–10]. No separate short-stop agent was found
   for this route; whether one is used is **OPEN**.
5. **Steam stripping** of the crumb slurry in one or more further vessels, where needed
   [8, cols. 1 and 9–10].
6. **Recycle.** Cool, compress and dry the gas. One column takes pure methyl chloride overhead for the
   catalyst; a second removes oligomers, C4 impurities and isoprene at the bottom [11].
7. **Finishing.** Screen, dewatering extruder, drying extruder, cooling conveyor [8, cols. 9–10], then
   baling.
8. **Reactor washing.** Reactors foul and are washed in turn; Exxon describes three reactors with one
   being cleaned [11]. Capacity must be averaged over this cycle. Solvent use and cycle time: **OPEN**.
9. **Vent and wastewater collection** up to the treatment units.

**Outside:** monomer, methyl chloride, AlCl3 and additive production, steam raising, treatment units.

## Reactor basis

The pilot run is Example 11A: continuous, one-gallon reactor, no slurry stabiliser [1, cols. 23–24].

| Item | Example 11A | This brief |
|---|---:|---:|
| Isoprene in the monomer feed | 3 wt% | 3 wt% |
| Monomer conversion per pass | 87% | 87% |
| Polymer in the slurry | 14 wt% | **25 wt%** |
| Temperature | −96 °C | −96 °C |
| AlCl3 per tonne of polymer | 0.83 kg | 0.83 kg |

- **Why 25 wt%:** the patent says pilot reactors stop at 12–14 wt% because of narrow passages, while
  commercial 1,700-gallon reactors ran at 25–30 wt% [1, col. 24]. Lanxess gives about 25 wt% for the
  commercial process [8, cols. 9–10].
- **ASSUMED combination.** We pair the pilot conversion with the commercial slurry strength and the
  RB 301 isoprene content. No source shows all three together.
- **Consequence for isoprene:** 3 wt% in the feed and 1.85 mol% in the rubber mean that only 65% of the
  isoprene reacts, against 88% of the isobutene (*calculated*). The patent does not report the isoprene
  content of its rubber, so this is **not verified**.

## Mass balance

**Basis: 1,000 kg of bales** = 986 polymer + 10 calcium stearate + 1 antioxidant + 3 water.

### Reactor loop

| kg per 1,000 kg | To reactor | In polymer | Unreacted |
|---|---:|---:|---:|
| Isobutene | 1,099.3 | 963.9 | 135.4 |
| Isoprene | 34.0 | 22.1 | 11.9 |
| Methyl chloride | 2,810.7 | 0 | 2,810.7 |
| AlCl3 | 0.8 | 0 | 0.8 |
| **Total** | **3,944.8** | **986.0** | **2,958.8** |

**The methyl chloride loop is 2.8 times the product.** It sets the flash, compressor and column sizes.

**Check on the recycle gas.** Hydrocarbons are 5.0 wt% of the dry flash gas here. Exxon gives 1–9 wt%
for this stream [3, cols. 3–4].

### Plant balance

Assumptions, all **ASSUMED**:

- 2% of the unreacted isobutene leaves in the C4 purge.
- 0.2% of the circulating methyl chloride is lost.
- Unreacted isoprene is not recycled. In 1991 plants still discarded it, because tert-butyl chloride
  collects with it and spoils the rubber; hot alumina can remove that [2, cols. 1–3].
- Caustic is exactly stoichiometric, AlCl3 + 3 NaOH → Al(OH)3 + 3 NaCl, and all of it leaves with the
  liquor. The real dose, and the water it is dissolved in, are **OPEN**.
- No rubber fines are lost.

| In | kg | Out | kg |
|---|---:|---|---:|
| Isobutene, fresh | 966.6 | **Butyl rubber bales** | **1,000.0** |
| Isoprene, fresh | 34.0 | Isobutene in purge | 2.7 |
| Methyl chloride make-up | 5.6 | Isoprene in purge | 11.9 |
| AlCl3 | 0.8 | Methyl chloride lost | 5.6 |
| Sodium hydroxide, as 100% | 0.7 | Al(OH)3 and NaCl in the liquor | 1.6 |
| Calcium stearate | 10.0 | Stripping liquor, water | 757.6 |
| Antioxidant | 1.0 | Condensate from the recycle gas | 301.0 |
| Strip steam | 1,169.3 | Dryer vapour | 107.8 |
| **Total** | **2,188.2** | **Total** | **2,188.2** |

Printed rows can add up 0.2 kg differently because of rounding.

**Residual: zero by construction.** The losses are our choices, so closure proves nothing. A measured
loss of methyl chloride is the most important missing number.

### Water, stream by stream

| Stream | kg | Basis |
|---|---:|---|
| Strip steam | 1,169 | *Calculated* [below](#heat-and-refrigeration) |
| Water carried over with the flash gas | 301 | Saturated gas at 70 °C and 140 kPa |
| Water on screened crumb | 997 | 50% moisture, **ASSUMED**. An Exxon patent gives 20–80% after the strainer [12] |
| Water expelled and returned to the flash | 886 | Difference between crumb before and after the expeller |
| Water into the dryer | 111 | 10% moisture, **ASSUMED** |
| Dryer vapour | 108 | 111 less 3 left in the bale |
| Liquor to treatment | 758 | 1,169 − 301 − 111 |

- The steam is counted as live steam that condenses in the slurry. The hot-water loop itself is closed.
- **Flash pressure matters.** At 140 kPa the gas carries 301 kg of water. At 1,180 kPa it carries much
  less and steam falls to 910 kg. Exxon's recycle gas holds only 0.4–1.0 wt% water [3, cols. 3–4],
  which points to higher pressure or upstream condensation.
- Fresh water for washing, salts and dissolved organics in the liquor: **OPEN**.

### Sensitivity

| Case | Fresh isobutene, kg | Fresh isoprene, kg | Methyl chloride loop, kg | Make-up, kg | Strip steam, kg |
|---|---:|---:|---:|---:|---:|
| **Base** | **967** | **34** | **2,811** | **5.6** | **1,169** |
| 30 wt% slurry | 967 | 34 | 2,153 | 4.3 | 938 |
| Example 11B: 75.5% conversion, 22 wt% slurry [1, col. 25] | 970 | 39 | 3,176 | 6.4 | 1,362 |
| 98% of unreacted isoprene recycled | 967 | 22 | 2,811 | 5.6 | 1,169 |
| Methyl chloride loss 1% | 967 | 34 | 2,811 | 28.1 | 1,169 |
| Flash at 1,180 kPa | 967 | 34 | 2,811 | 5.6 | 910 |

Slurry strength is the choice that matters most. Example 11B ran with 2.38 wt% isoprene in the feed; the
sensitivity keeps 3 wt%.

## Heat and refrigeration

All values are *calculated* and are **minimum duties, not plant consumption**.

| Duty per 1,000 kg | GJ | At 6.25 t/h | Basis |
|---|---:|---:|---|
| Heat of polymerisation | 0.95 | 1.65 MW | 13 kcal/mol for isobutene [13]; the same for isoprene, **ASSUMED** |
| Chilling the feeds from 30 to −96 °C | 0.87 | 1.52 MW | Liquid heat capacities [14]; no cold recovery |
| Flash and heating to 70 °C | 2.17 | 3.76 MW | Sensible and latent heat [14] |
| Evaporating 108 kg in the dryer | 0.25 | 0.44 MW | Latent heat only |

- **Two loads of similar size.** Chilling warm recycle takes almost as much cold as the reaction. In the
  usual process the cold slurry goes straight to the flash and its cold is lost [8, cols. 1–2]. Lanxess
  claims up to about 30% less energy if the cold liquid is squeezed out and reused [8, cols. 5–6].
- **Smallest possible work: 280 kWh/t.** This is the reversible work with heat rejected at 30 °C: 209 for
  the reaction, with ethylene boiling at 1 atm (−104 °C), and 71 for the feeds. Real compressors need more.
- **Not included:** pump heat in the reactor, heat gains, recycle compression, columns, drier
  regeneration and dryer air. All **OPEN**.
- **No library utility fits.** `utility-chiller` gives chilled water at 6 °C and `utility-ice-water` gives 1 °C.
  The entry needs its own ethylene cascade.

**Published totals, for orientation only.** A 2013 trade article gives 6 GJ of energy plus about 9 t of
steam per tonne of butyl rubber [4]. It names no plant, basis or source, and does not say whether the
6 GJ is electricity or fuel. An Enichem patent application puts refrigeration at about 75% of energy cost
and 35% of capital cost [9]. Our strip steam is only 1.2 t. The rest may lie in the columns, dryers and
turbine drives, but nothing read confirms that. **Do not use these figures as design data.**

## Feeds and library producers

| Feed | Need at 50 kt/a | Library producer | Fit |
|---|---:|---|---|
| Isobutene | 48.3 kt/a | [`isobutene-tba-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/isobutene-tba-1/DESIGN.md), 100 kt/a, 99.997 wt% | **Preferred.** About 34 ppm water |
| | | [`isobutene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/isobutene-1/DESIGN.md), 50 kt/a, 99.97 wt% | Takes 97% of its output. Holds 176 ppm MTBE, 58 ppm dimethyl ether and 26 ppm methanol |
| Isoprene | 1.7 kt/a | None yet; [brief #1057](1057-isoprene.md) proposes 30 kt/a at 99.5 wt% or better | Allows 200 ppm water and carries an inhibitor |
| Methyl chloride | 0.28 kt/a make-up | [`chloromethane-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chloromethane-1/DESIGN.md), 100 kt/a, 99.994 wt% | Holds 56 ppm dimethyl ether |
| AlCl3 | 0.04 kt/a | `aluminium-chloride-anhydrous-1`, 20 kt/a | Purity needed: **OPEN** |
| Ethylene | Refrigerant make-up **OPEN** | `ethylene-1` | Closed loop, not a reactant |
| Caustic | 0.04 kt/a | `chlor-alkali-1` | Small demand |
| Calcium stearate, antioxidant | 0.55 kt/a | None mapped | |

**Purity is the point to settle.** Exxon names alcohols and ethers as polymerisation poisons in the
recycle gas [3]. MTBE, dimethyl ether and methanol belong to those families. The tolerated levels are
**OPEN**. Feed drying is needed in any case, since water also takes part in starting the reaction.

## Emissions and hazards

**Hazards are not assessed.** These points must go into a hazard study.

- **Air rule.** Butyl rubber falls under the US rule for elastomers, 40 CFR 63 subpart U. Its back-end
  limit is set from each plant's own 2009 emissions, so it gives no general factor [15].
- **Size of the problem.** In 1995 EPA counted one US butyl and one halobutyl source. It expected its rule
  to cut the butyl source by 606 Mg/a, or 64% [16, Tables 1 and 7]. That implies about 950 Mg/a of hazardous
  air pollutants before the rule (*calculated*). Output is not given, so no kg/t follows.
- **Methyl chloride** has US workplace limits of 100 ppm over 8 h, a 200 ppm ceiling and a 300 ppm peak for
  5 minutes in any 3 hours [17].
- **Hydrolysis.** Alumina driers turn some methyl chloride into methanol and HCl [2, col. 3]. Corrosion and
  HCl in vents need a material choice.
- **Fouling.** When the slurry stabiliser was cut off at 22 wt% slurry, the pilot reactor warmed and plugged
  within about 20 minutes [1, cols. 25–26]. Loss of cooling and relief need study.
- **Inventory.** The plant holds liquefied flammable methyl chloride, isobutene and ethylene.

## Library overlap

| Entry | Relation |
|---|---|
| [Brief #1524](1524-rubber-finishing.md), rubber finishing | Covers the shared crumb train. It treats butyl as a case whose diluent flash must be checked separately; this brief gives that flash |
| [Brief #1057](1057-isoprene.md), isoprene | Supplies the comonomer |
| `polybutadiene-1` | Template for crumb dewatering, drying and baling. Its hexane loop does not transfer |
| Coverage | No butyl rubber entry was found in `coverage.yaml` |

## Open points

1. **Methyl chloride loss** per tonne, from a permit or emission report with known output.
2. **Energy:** measured electricity and steam, and the ethylene cascade with its warmer stage.
3. **Isoprene uptake:** feed content, conversion and rubber content from one and the same run.
4. **Purge:** normal butenes, oligomers and isoprene, and whether isoprene is recycled today.
5. **Poison limits** for water, methanol and ethers in all three feeds.
6. **Flash pressure** and the number of stripping stages.
7. **Finishing:** crumb moisture after screen and expeller, dryer duty, fines.
8. **Reactor count,** run length and wash solvent.
9. **Site evidence** that links a named plant to this route.

## Priority

**Keep P3.** The feeds exist or are planned, and the reactor balance is good enough for a concept model.
Close points 1 to 3 before publishing any emission or energy result.

## Calculation

```python
# python3 butyl.py; no packages needed. kg and kJ per 1,000 kg of bales.
from math import log
IB, IP, MC, W = 56.106, 68.117, 50.488, 18.015      # g/mol

def run(X=0.87, x=0.0185, s=0.25, isoprene_recycled=0.0, mc_loss=0.002, P=140.0):
    poly = 1000 - 10 - 1 - 3                         # stearate, antioxidant, water
    ip = poly * x * IP / (x * IP + (1 - x) * IB)
    ib = poly - ip
    mono = poly / X
    u_ip, u_ib = 0.03 * mono - ip, 0.97 * mono - ib  # unreacted
    mc = poly / s - mono
    fresh = ib + 0.02 * u_ib, ip + (1 - isoprene_recycled) * u_ip, mc_loss * mc
    q_rx = (ib / IB + ip / IP) * 13 * 4184           # 13 kcal/mol
    T0, T1, Te = 303.15, 177.15, 169.4               # K; Te: ethylene at 1 atm
    c = 1.62 * mc + 2.10 * mono                      # kJ/K, liquid feeds
    w_rx = q_rx * (T0 / Te - 1) / 3600               # kWh, reversible
    w_fd = c * (T0 * log(T0 / T1) - (T0 - T1)) / 3600
    # flash to 70 C: heat liquid, evaporate, heat vapour; 1.9 kJ/kg/K for rubber (ASSUMED)
    h_mc = 1.62 * (249.2 - T1) + 428 + 0.85 * (343.15 - 249.2)
    h_u = 2.0 * (266 - T1) + 392 + 1.6 * (343.15 - 266)
    h = mc * h_mc + (u_ib + u_ip) * h_u + poly * 1.9 * 166
    n = mc / MC + u_ib / IB + u_ip / IP
    carry = n * 31.2 / (P - 31.2) * W                # water vapour, 31.2 kPa at 70 C
    steam = (h + carry * (2626 - 293)) / (2748 - 293)
    dryer_in = (poly + 11) * 0.10 / 0.90
    cat = poly * 0.02 / 24.1                         # AlCl3, Example 11A
    return dict(fresh=fresh, alcl3=cat, naoh=cat / 133.34 * 3 * 39.997, loop=mc,
                q_rx=q_rx, q_feed=c * (T0 - T1), h_flash=h, w_rx=w_rx,
                w_feed=w_fd, carry=carry, steam=steam, liquor=steam - carry - dryer_in)

for case in ({}, {"s": 0.30}, {"X": 0.755, "s": 0.22}, {"isoprene_recycled": 0.98},
             {"mc_loss": 0.01}, {"P": 1180.0}):
    print(case, run(**case))
```

Steam is taken as saturated at about 500 kPa (2,748 kJ/kg). Mean heat capacities and latent heats are
rounded from [14]; those of vapours are **ASSUMED**.

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US patent
text is usually free of copyright unless it carries a notice; none was seen. Patent expiry was not
checked. **†** marks sources for which no open licence was found: only single facts are cited from them.

| No. | Source | Used for | Reuse terms |
|---|---|---|---|
| 1 | Exxon Research and Engineering, [US 4,252,710 A](https://patents.google.com/patent/US4252710A/en), 24 February 1981, *Stabilized slurries of isoolefin polymers*. Example 11, cols. 23–27 | Reactor balance, slurry strength, fouling | US patent text |
| 2 | Exxon Chemical, [US 5,035,794 A](https://patents.google.com/patent/US5035794A/en), 30 July 1991, *Isoprene recovery in the butyl rubber process*. Cols. 1–4 | Conditions, flash, isoprene recycle | US patent text |
| 3 | Exxon Research and Engineering, [US 3,005,808 A](https://patents.google.com/patent/US3005808A/en), 24 October 1961, *Treating recycle gas* | Recycle gas, poisons | US patent text |
| 4 | PROCESS Worldwide, [*Signs of Life from the Lab*](https://process-worldwide.com/signs-of-life-from-the-lab-how-innovative-is-the-process-industry-a-402095/index3.html), 29 April 2013 | Energy totals, orientation only | † Trade article |
| 5 | Resources for the Future, [*Greenhouse Gas Index for Products in 39 Industrial Sectors: Synthetic Rubber*](https://media.rff.org/documents/WP_22-16_M23.pdf), Working Paper 22-16, module 23, section 4 | Lack of public energy data | † Working paper |
| 6 | ARLANXEO, [product finder, X_Butyl RB 301](https://www.arlanxeo.com/en/products/finder?q=X_Butyl%20RB%20301) | Product specification | † Company data |
| 7 | Reliance Sibur Elastomers, [product brochure](https://reliancesibur.com/pdf/RSEPL-Brochure.pdf) | Second specification, capacity | † Company data |
| 8 | Lanxess, [US 7,960,491 B2](https://patents.google.com/patent/US7960491B2/en), 14 June 2011, *Isoolefin-diolefin production process and apparatus therefore* | Commercial process, ethylene cooling, cold recovery | US patent text |
| 9 | Enichem Elastomers, [EP 0 209 253 A1](https://patents.google.com/patent/EP0209253A1/en), *Manufacture of butyl rubber* | Extruder route, share of refrigeration cost | † EPO publication |
| 10 | European Rubber Journal, [*Arlanxeo set to close 150ktpa butyl rubber plant*](https://www.european-rubber-journal.com/article/2094198/arlanxeo-set-to-close-butyl-rubber-plant) | Site capacities | † Trade article |
| 11 | Exxon Research and Engineering, [US 2,995,544 A](https://patents.google.com/patent/US2995544A/en), 8 August 1961, *Control of butyl rubber polymerization reaction* | Recycle columns, reactor rotation | US patent text |
| 12 | Exxon Research and Engineering, [US 2,844,569 A](https://patents.google.com/patent/US2844569A/en), 22 July 1958, *Solution process for making isobutylene-diolefin synthetic rubber* | Crumb moisture | US patent text |
| 13 | Kanegafuchi, [US 5,527,870 A](https://patents.google.com/patent/US5527870A/en), 18 June 1996, *Process for the preparation of isobutylene polymer*, background | Heat of polymerisation | US patent text |
| 14 | Python packages [`chemicals`](https://github.com/CalebBell/chemicals) and [`thermo`](https://github.com/CalebBell/thermo), C. Bell and contributors | Heat capacities, latent heats, boiling points | MIT |
| 15 | [40 CFR 63 subpart U](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-U), §§ 63.482 and 63.494(a)(4), issue of 1 December 2026 | Air rule | US Government work, public domain |
| 16 | US EPA, [proposed Group I polymers and resins rule](https://www.govinfo.gov/content/pkg/FR-1995-06-12/html/95-13924.htm), *Federal Register* 60 (112), 12 June 1995, pp. 30803 and 30815 | Source count, emission reduction | US Government work, public domain |
| 17 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-2, issue of 1 December 2026 | Methyl chloride limits | US Government work, public domain |

**Set aside, no values used.** The Carbon Minds listing named in the issue is a lead, not data, and was not
opened. The two Ullmann chapters were not opened either; the issue thread carries summaries, and no number
here comes from them. The polymers BREF was not read.
