---
stage: design-brief/v1
issue: 1118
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
    document: 1118-ethylene-propylene-rubber.md
    issue: 1118
    author: claude
  sha256: b3994f3e88a472a6068dccd1f909eefb00d56a74cda88996607171ca53c16b64
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of EPDM in dried bales; Routes and industrial evidence adds an
          ASSUMED 50 kt/a over 8,000 h/a, 6.25 t/h.
      feeds:
        state: present
        evidence: 'Plant balance per tonne of bales: 491.7 kg ethylene, 469.7 kg propylene with 1.9 kg
          propane, 49.5 kg ENB, 11.3 kg solvent make-up, 1 kg stabiliser and 0.2 kg hydrogen; catalyst
          and activator are listed separately.'
      product_grade_state:
        state: present
        evidence: 'Product table: amorphous, oil-free EPDM of 49.1/46.1/4.8 wt% ethylene, propylene and
          ENB, Mooney 73.9, with 0.2 wt% residual solvent ASSUMED, as dried bales.'
      route:
        state: present
        evidence: Routes table selects solution polymerisation with a single-site catalyst at 90 and 131
          °C in two reactors and water-free solvent removal; vanadium solution is a variant, liquid propylene
          suspension the alternative, gas phase rejected.
      boundary:
        state: present
        evidence: Boundary numbers seven inside steps from feed purification to vent collection, with
          lists of what enters, leaves and stays outside.
      assumptions:
        state: present
        evidence: 'Marked ASSUMED: 98% return of unreacted monomers, 0.2% solvent loss, propane content
          of the propylene, the ppm reading of catalyst strengths, octane standing in for the solvent,
          and a devolatilising extruder.'
      comparison:
        state: present
        evidence: Production-scale run table sets the reference run against the 6.6 t/h run B (15.7 against
          10.1 wt% polymer, conversions), and monomer use of 1,011 kg/t is compared with 1,030 kg/t from
          Versalis and 1,015-1,043 kg/t for linear polyethylene.
      target:
        state: present
        evidence: Thin. Priority calls the reactor balance good enough for a concept model with ENB as
          purchased feed; no diagram or stream table is specified.
    consistency:
      confirmed: true
      evidence: 'Reran the printed script with its two packages: reactor table, polymer share 15.7 wt%,
        727 kg/m³ density match in both runs, catalyst efficiencies 0.21 and 0.38, Al/Hf 31, all four
        plant cases, 2.7 GJ reaction heat, 1.4 GJ evaporation and 2.6 t steam reproduce. Plant table closes
        at 1,025.4 kg. 2,087 Mg/a at 62% gives about 3,370. The propylene-pdh-1 purity and capacity, the
        EPDM screening activity and the 0.549 steam ratio in the finishing brief match the library. The
        eight items agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: 2 (60, 100 and 48 kt/a steps at Ferrara, 1,030 kg monomer, power, steam and
        cooling water), 6 (110 kt/a gas phase, closure for 2009, carbon black blend), 7 (200 and 100 kt/a),
        8 (160 kt/a), 9 (solution process, metallocene product), 10 (purification beds, external cooling,
        Table 3.13), 17 (28 kt/a), 19 (five sources, 2,087 Mg/a, 62%). Latent heat of 15 recomputed at
        0.301 MJ/kg. Unreachable: patents 1, 3, 4, 5, 11, 13, 14 and 16 (HTTP 429), 18 (robots rule).
        The ENB boiling point from 12 is unchecked. The selected route and reactor balance rest on unread
        patent 1.'
    open:
    - 'Unreachable sources: US 9,422,383 [1] carries the selected route, both reactor runs, the product
      composition and catalyst use; US 6,686,419 [3] the commercial grades and second pilot table; US
      6,384,162 [4] and US 5,527,951 [5] the vanadium variant; US 6,545,088 [11] the water-free solvent
      removal; US 11,866,530 [13], US 10,487,247 [14] and US 3,804,912 [16] the aluminium ratio, heats
      of polymerisation and ENB step (all HTTP 429); 40 CFR 63.494 [18] the residual pollutant limit (robots
      rule). The ENB boiling point from [12] is also unchecked. Needed: a reading at the cited columns,
      first [1], Tables 3a, 3b and 4.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - 'If the solution polyethylene route of #1514 is to be built, the brief wants it done first so that
      EPDM can reuse its solvent loop.'
    - Real monomer return, solvent loss, electricity and steam, to be closed before any emission or energy
      result is published.
    - ENB supply process, poison limits, solvent column layout and the hazard study.
---
# Ethylene-propylene-diene rubber (EPDM) by solution polymerisation

**Unreviewed discovery brief** for
[#1118](https://github.com/ChemE-as-Code/process-library/issues/1118) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity and review: **not assessed**.

**Recommendation: one entry for an amorphous, oil-free EPDM with 5% ethylidene norbornene (ENB).**
Ethylene, propylene and ENB polymerise in a C8–C10 solvent with a single-site catalyst. The solvent is
flashed off without steam stripping, and the rubber is baled. Solvent and unreacted monomers go round again.

What the evidence supports:

- **Reactor balance: usable for screening.** A Dow pilot run gives all feeds, the output and the polymer
  composition [1]. It passes three checks. A second run in the same patent reaches 6.6 t/h.
- **Recycle, purge and losses: OPEN.** The values below are our own choices.
- **Energy: OPEN.** We calculate minimum duties. One licensor gives totals, but for another route [2].
- **ENB supply: OPEN.** No library process makes it.

Numbers in brackets point to the [sources](#sources); "19:7–14" means column 19, lines 7 to 14 of a patent.
*Calculated* values come from the [script](#calculation), **ASSUMED** marks our own choices, and **OPEN** marks
a gap. t is a metric tonne.

## Product

**Functional unit: 1,000 kg of EPDM in dried bales at the plant gate.** Packaging is not included.

| Property | Target | Basis |
|---|---|---|
| Ethylene : propylene : ENB | 49.1 : 46.1 : 4.8 by weight | Run EPDM03 [1, Table 4]; propylene by difference |
| Mooney viscosity | 73.9 | The same run [1, 20:52–53]. ML (1+4) at 125 °C is stated for other runs [1, 19:40–45] and **ASSUMED** here |
| Extender oil | None | **ASSUMED** |
| Stabilisers | 0.1 wt% | About 0.1 wt% of phosphorus stabiliser and phenolic antioxidant [1, 19:14–18] |
| Residual solvent | 0.2 wt% | **ASSUMED** |
| Ash, crystallinity | **OPEN** | "Amorphous" is our reading of the low ethylene content |

Commercial grades listed in an ExxonMobil patent are close: Buna AP 641 has 53.5% ethylene, 5.5% ENB and Mooney 88;
Keltan 8340A has 55.5%, 5.7% and 80 [3, Table 2].

**Variants, not covered here:**

- **EPM** has no diene.
- **Dicyclopentadiene** can replace ENB. Vinyl norbornene was not assessed.
- **Oil-extended grades** take typically 10 to 150 parts of oil per 100 of polymer [3, 1:45–47; 8:1–4]. The oil goes into the
  polymer solution before the solvent is removed [3, 7:64–67]. Count it as a feed and state the balance per tonne of extended rubber.
- **Semi-crystalline grades** have about 70% ethylene, like run B [1, Table 4].

## Routes and industrial evidence

| Route | Main features | Demonstrated scale | Decision |
|---|---|---|---|
| **Solution, single-site catalyst** | 90–175 °C, C8–C10 solvent, under 1 g of titanium or about 4 g of hafnium per tonne; no steam stripping needed | 6.6 t/h in a 5,200-gallon reactor (run B) [1, Tables 3a and 3b] | **Selected** |
| Solution, vanadium catalyst | VOCl3 with ethylaluminium sesquichloride. The usual choice for solution EPDM according to a Bayer patent [4, 1:49–54]. Vanadium normally has to be washed out [5, 1:66 to 2:6] | Commercial; plant and capacity **OPEN** | Variant |
| Suspension in liquid propylene, Ziegler-Natta | No solvent to recover. Steam stripping in three stages | Versalis, Ferrara: 60 kt/a from 1974, 100 kt/a from 1991, one more line of 48 kt/a in 2018 [2, pp. 4–5] | Alternative |
| Gas phase | No solvent. The product was pellets blended with carbon black [6] | Dow, Seadrift: listed at 110 kt/a. Closure announced for 2009 [6] | Rejected: no running plant found |

**Why the single-site solution route:**

- It has the only matched feed and product data we found that closes. An ExxonMobil pilot table also gives feeds, but in its
  Example 2 the polymer holds 8% more ethylene than was fed (*calculated* from [3, Table 1]).
- The catalyst residue is small enough to stay in the rubber, so there is no washing step.
- It avoids a stripping-water stream.

**Plants**

| Site | Capacity, kt/a | Note |
|---|---:|---|
| Dow, Plaquemine, USA | 200 | Nameplate, announced 2017 [7]. An older Dow plant there had 100 kt/a [7] |
| ARLANXEO, Changzhou, China | 160 | [8]. Route not stated there |
| Versalis, Ferrara, Italy | See above | Suspension [2] |

Dow announced its new plant as a solution process with a metallocene product [9]. **No source ties the catalyst of our
reference run to a named plant.** The size of run B shows production-scale equipment, but the patent does not name the site.

**Model capacity: 50 kt/a over 8,000 h/a, 6.25 t/h** (**ASSUMED**). That is close to run B.

## Boundary

**Inside**

1. **Feed purification.** Polar compounds poison the catalyst, so BREF practice for solution polyethylene is to pass all feeds
   and recycles through purification beds [10, p. 50]. Regeneration of these beds is inside too.
2. **Polymerisation** in two reactors in series, a loop at 90 °C and a stirred tank at 131 °C, both near 42 bar gauge
   [1, Table 3a; 20:29–32].
3. **Catalyst kill** with a small amount of water [1, 19:7–8]. Stabiliser is added before devolatilisation.
4. **Solvent removal.** A first flash at least doubles the solids content [1, 19:8–11]. A second, also water-free, stage
   follows [11, 4:1–8]. A devolatilising extruder is **ASSUMED** for it.
5. **Recovery.** Condense, remove water, separate light gas, purge propane, return solvent and monomers. ENB boils at about
   148 °C [12], so part of it will probably stay with the C8–C10 solvent. Column layout: **OPEN**.
6. **Finishing:** cooling and baling.
7. **Vent and waste collection** up to the treatment units.

**Entering:** ethylene, propylene, ENB, solvent make-up, hydrogen, catalyst, borate activator, modified aluminoxane, stabilisers,
kill water, utilities.

**Leaving:** bales; monomer purge; propane; solvent losses; water from drying; spent beds; oligomers (**OPEN**).

**Outside:** production of monomers, ENB, solvent and catalyst; packaging; steam raising; waste treatment; compounding and vulcanisation.

**No catalyst-residue wash and no extender oil** in the reference case. The vanadium and oil-extended variants need them.

## Reactor balance

Run EPDM03, both reactors together, scaled from lb/h to 1,000 kg of polymer [1, Tables 3a, 3b and 4].

| kg per 1,000 kg of polymer | Fed | In polymer | Unreacted | Conversion |
|---|---:|---:|---:|---:|
| Ethylene | 599.5 | 491.0 | 108.5 | 82% |
| Propylene | 967.9 | 461.0 | 506.9 | 48% |
| ENB | 130.8 | 48.0 | 82.8 | 37% |
| Solvent (C8–C10, Isopar E) | 4,669.1 | 0 | 4,669.1 | |
| **Total** | **6,367.3** | **1,000.0** | **5,367.3** | |

- The solution leaves with **15.7 wt% polymer**.
- **Our reading of the table:** the production rates of the two reactors, 22.86 and 23.86 lb/h, are added. In run EPDM02 the second
  rate is lower than the first, so it cannot be a running total.
- We take the listed feeds as total feeds, including any recycle.

### Checks

| Check | From the feeds and flows | Stated in the patent |
|---|---:|---:|
| Catalyst efficiency, reactor 1, million kg per kg of metal | 0.21 | 0.21 |
| Catalyst efficiency, reactor 2 | 0.38 | 0.39 |
| Solution density that turns our unreacted ethylene into the stated 12.40 g/L | 727 kg/m³ | Not stated |

- **The density is plausible,** and run B needs the same 727 kg/m³. This suggests that the patent used one fixed density.
  A hot solution would be lighter, so the stated g/L may be nominal.
- **Third check:** aluminium to hafnium comes out at 31 mol/mol. A later Dow patent states 30 for a similar process [13, Table 2].
- **Run EPDM02 fails.** Its first reactor gives 0.19 against the stated 0.27. We do not use it.

### Production-scale run

| | EPDM03 (reference) | Run B |
|---|---:|---:|
| Output | 21 kg/h | 6.6 t/h |
| Reactors | 26 and 27 gallons | One, 5,200 gallons |
| Temperature | 90 and 131 °C | 94 °C |
| Ethylene in polymer | 49.1% | 70.3% |
| Conversion of ethylene / propylene / ENB | 82 / 48 / 37% | 74 / 52 / 42% |
| Polymer in solution | 15.7 wt% | 10.1 wt% |
| Solvent per kg of polymer | 4.7 kg | 8.3 kg |

Run B is the comparative example, with a titanium catalyst and a more crystalline product. It confirms the size and the order of
conversion, **not** the solvent ratio of the reference case.

### Catalyst, activator and hydrogen

| Item | Per tonne of polymer | Status |
|---|---:|---|
| Hafnium | 3.7 g | *Calculated* from flow and solution strength [1, Table 3b] |
| Borate activator | 48 g | The same |
| Aluminium in modified aluminoxane (MMAO-3A) | 17 g | The same |
| Hydrogen | 0.24 kg | *Calculated* from the hydrogen to ethylene ratios [1, Table 3b] |
| Mass of the whole catalyst complex and of the aluminoxane | | **OPEN** |
| Titanium, run B | 0.75 g | *Calculated* from 1.33 million lb of polymer per lb of metal [1, Table 3b] |
| Vanadium, VOCl3 route | 28 g | *Calculated* from 1,840 g of EPDM per mmol of vanadium in a laboratory test [5, 12:49–57]; the patent reports 27.7 ppm |

**Units:** the patent prints no unit for the solution strengths of EPDM03. We read ppm, as printed for run 2 (**ASSUMED**). The
efficiency and aluminium checks support this.

**Catalyst solvent:** the pilot solutions are so thin that they bring 116 kg of liquid per tonne. Run B brings 3.7 kg. Neither is in the
balance. A plant should be modelled with strong solutions.

## Plant balance

**Basis: 1,000 kg of bales** = 997 polymer + 1 stabiliser + 2 residual solvent.

All **ASSUMED**:

- 98% of each unreacted monomer returns to the reactors; 2% leaves in purges.
- 0.2% of the circulating solvent is lost.
- Propylene brings 0.39 mol% propane, as in [`propylene-pdh-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/propylene-pdh-1/DESIGN.md)
  (D-002). No propane reacts.
- All hydrogen leaves with the light gas. In reality some ends up in the polymer.

| In | kg | Out | kg |
|---|---:|---|---:|
| Ethylene | 491.7 | **EPDM bales** | **1,000.0** |
| Propylene | 469.7 | Monomers in purges | 13.9 |
| ENB | 49.5 | Propane in purge | 1.9 |
| Propane in the propylene | 1.9 | Solvent lost | 9.3 |
| Solvent make-up | 11.3 | Hydrogen | 0.2 |
| Stabilisers | 1.0 | | |
| Hydrogen | 0.2 | | |
| **Total** | **1,025.4** | **Total** | **1,025.4** |

Printed rows can add up 0.1 kg differently because of rounding.

**Residual: zero by construction.** The losses are our choices, so closure proves nothing. Kill water, catalyst and oligomers are not counted.

- **Monomer use is 1,011 kg/t.** For comparison, the BREF gives 1,015 to 1,043 kg/t for polyethylene plants [10, Table 3.13], and
  Versalis gives 1,030 kg/t for suspension EPDM [2, p. 6]. **Our 98% is probably optimistic.**
- **ENB must be recycled.** Without it, use rises from 49.5 to 130 kg/t.
- **Propane builds up.** With a 2% purge the reactor feed carries 96 kg of propane per tonne. A cleaner propylene or a splitter would cut this.

| Case | Monomers, kg | Solvent make-up, kg | Propane in reactor feed, kg |
|---|---:|---:|---:|
| **Base: 98% return, 0.2% solvent loss** | **1,010.9** | **11.3** | **96** |
| 95% return | 1,031.8 | 11.3 | 40 |
| 99% return | 1,004.0 | 11.3 | 191 |
| 1% solvent loss | 1,010.9 | 48.6 | 96 |

The solvent inventory of the plant is **OPEN**. The loop carries 4.7 t per tonne of rubber.

## Energy

All values are *calculated* and are **minimum duties, not plant consumption**.

| Duty per 1,000 kg | GJ | At 6.25 t/h | Basis |
|---|---:|---:|---|
| Heat of polymerisation | 2.7 | 4.7 MW | 3,489 kJ/kg of ethylene and 2,009 kJ/kg of propylene [14, 25:35–39]; ENB as propylene, **ASSUMED** |
| Evaporating the solvent | 1.4 | 2.4 MW | 0.301 MJ/kg, n-octane at its boiling point [15]; octane for the solvent is **ASSUMED** |
| Evaporating it at the solids content of run B | 2.5 | | The same |

- **Polymer content is the main lever.** Going from 10 to 16 wt% saves 1.1 GJ/t of evaporation. The BREF says the same for solution polyethylene:
  external cooling allows more polymer in the reactor, so less solvent has to be evaporated [10, p. 50].
- **The reaction heat leaves near 90 to 131 °C.** How much can be reused is **OPEN**.
- **Not included:** feed cooling, evaporation of monomers, melt heating, extruder power, solvent columns, compression, pumps, bed
  regeneration. All **OPEN**.

**If the solution were steam-stripped instead:** 2.6 t of steam per tonne, using 0.549 kg of steam per kg of solvent from
[brief #1524](1524-rubber-finishing.md). That ratio was derived for styrene-butadiene rubber in hexane. A heavier solvent would need more.
The wet train also adds dewatering, hot-air drying and a wastewater stream.

**Published totals, for orientation only:**

| Source | Electricity | Steam | Cooling water |
|---|---:|---:|---:|
| Versalis, suspension EPDM, per dry tonne [2, p. 6] | 1.2 MWh | 6.0 t | 370 m³ |
| Versalis, suspension EPM, per dry tonne [2, p. 6] | 1.0 MWh | 3.5 t | 370 m³ |

These are a licensor's figures for the other route. **Do not use them as design data for the solution route.** Eight European plants making linear
polyethylene averaged 680 kWh/t of direct energy, but the BREF does not split gas-phase from solution plants [10, Table 3.13].

## Library links

| Feed | Need at 50 kt/a | Library source | Fit |
|---|---:|---|---|
| Ethylene | 24.6 kt/a | [`ethylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethylene-1/DESIGN.md), 1,000 kt/a | 99.95 mol%. Limits for water, CO and oxygenates **OPEN** |
| Propylene | 23.5 kt/a | `propylene-pdh-1`, 480 kt/a | 99.6 mol%; brings propane. Poison limits not modelled there |
| **ENB** | 2.5 kt/a | **None. OPEN** | See below |
| Solvent, C8–C10 isoparaffins | 0.6 kt/a | None found | **OPEN** |
| Hydrogen | 12 t/a | Any hydrogen entry | Small |
| Catalyst, borate activator | | None | [Brief #1088](1088-metallocene-catalysts.md) covers a zirconocene on silica for polyethylene. **Do not use it here** |
| Modified aluminoxane | | None | Made with triisobutylaluminium. [`triethylaluminium-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/triethylaluminium-1/DESIGN.md) does not make it. Owner: [#1432](https://github.com/ChemE-as-Code/process-library/issues/1432) |

**ENB** is made from vinyl norbornene, the adduct of butadiene and cyclopentadiene. By stoichiometry, 1 kg needs 0.45 kg of butadiene and
0.55 kg of cyclopentadiene (*calculated*).

- A laboratory test over magnesium oxide converted 98.1% of the vinyl norbornene in one hour, with no by-product detected [16, 4:57–61].
- INEOS runs a 28 kt/a plant in Antwerp [17]. Our model plant would take 9% of that.
- `butadiene-1` exists. Cyclopentadiene belongs to [#1321](https://github.com/ChemE-as-Code/process-library/issues/1321); see also
  [brief #942](942-cyclopentadiene-cyclopentene.md).

| Related entry | Relation |
|---|---|
| [`lldpe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lldpe-1/DESIGN.md) | **Gas phase, so it shares no solution hardware.** The solution route named in [#1514](https://github.com/ChemE-as-Code/process-library/issues/1514) is not built. It would share the reactors, flash and solvent recovery |
| [`polybutadiene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polybutadiene-1/DESIGN.md) | Template for baling and, for the vanadium variant, for steam stripping and drying |
| [Brief #1524](1524-rubber-finishing.md) | Lists EPDM as a wet-finishing case. That fits the vanadium variant, not this one |
| `ethylene-propylene-diene-rubber` in `lci/open/chemicals-organics-b3.yaml` | Existing screening dataset for the hexane route with steam stripping. **ASSUMED** 20 kg of solvent, 3 kWh/kg of steam heat and 0.6 kWh/kg of electricity. Nothing here is good enough to replace it yet |

## Emissions and hazards

**Hazards are not assessed.** These points must go into a hazard study.

- **US air rule.** Solution EPDM may leave the stripper, or the reactor if there is none, with at most 5 kg of organic hazardous air pollutants per tonne in new
  plants and 8 kg in existing ones, as a monthly average [18]. Whether this solvent contains listed pollutants is **OPEN**.
- **Older emissions.** In 1995 EPA counted five US sources and expected its rule to cut 2,087 Mg/a, or 62% [19, Tables 1 and 7]. That implies about
  3,370 Mg/a before the rule (*calculated*). Output is not given, so no kg/t follows.
- **Inventory.** The plant holds flammable ethylene, propylene and hot solvent under pressure.
- **Aluminoxane solutions** can react with water and air; [brief #1088](1088-metallocene-catalysts.md) discusses their transport class.
- **Runaway and fouling.** Loss of cooling, a very viscous solution and relief of a two-phase mixture need study.
- **Waste:** spent purification beds, purges and oligomers. Amounts **OPEN**.

## Open points

1. **Monomer return and solvent loss** from a real plant, with known output.
2. **Energy:** measured electricity and steam for a solution EPDM plant.
3. **ENB supply:** a process, its impurities and the limits this catalyst accepts.
4. **Poison limits** in ethylene, propylene and recycle, and how propane is purged.
5. **Solvent recovery:** the split of solvent, ENB and oligomers.
6. **Residual solvent and ENB** in the bale.
7. **Scale-up:** an amorphous grade in a production-size reactor. Run B made a more crystalline one.
8. **Catalyst in use today** at a named plant.
9. **Vanadium variant:** a full run with solvent ratio, wash water and residue.

## Priority

**Keep P3.** The two main monomers exist in the library, and the reactor balance is good enough for a concept model. ENB can start as a purchased feed
under 5% of the monomer mass. Close points 1 and 2 before publishing any emission or energy result. If the solution route of #1514 is built, do that
first, because EPDM can reuse its solvent loop.

## Calculation

```python
# uv run --with chemicals==1.5.2 --with CoolProp==8.2.0 python epdm.py
from chemicals.elements import periodic_table as P
from CoolProp.CoolProp import PropsSI
MON = "ethylene", "propylene", "ENB"

def run(name, solvent, feed, made, w, c2):          # lb/h; mass fractions; g/L ethylene
    f = 1000 / made
    F, Q, S = [x * f for x in feed], [1000 * x for x in w], solvent * f
    U = [a - b for a, b in zip(F, Q)]
    print(name, "solvent", S, "total", S + sum(F), "polymer share", 1000 / (S + sum(F)))
    for row in zip(MON, F, Q, U, [b / a for a, b in zip(F, Q)]): print("  ", *row)
    print("   density that matches the ethylene", c2 * (S + sum(F)) / U[0])
    return S, F, Q, U

S, F, Q, U = run("EPDM03", 159.08 + 59.06, (16.69 + 11.32, 23.68 + 21.54, 5.19 + .92),
                 22.86 + 23.86, (.491, .461, .048), 12.40)
run("EPDM02", 141.37 + 49.33, (14.8 + 9.99, 20.98 + 15.12, 4.61 + 1.39),
    20.09 + 19.41, (.502, .447, .051), 12.61)
run("B", 120940, (13803, 6960, 1606), 14504, (.703, .250, .047), 18.3)
print("B, t/h", 14504 * .45359237 / 1e3)

# Catalyst of EPDM03, g/t: flow x strength; strengths ASSUMED to be ppm of Hf, borate and Al
hf = (1.09 + .62) * 99.98 / 46.72
bo = (1.32 * 1078.69 + .75 * 1099.58) / 46.72
al = (.99 * 480.74 + .63 * 498.03) / 46.72
print("Hf", hf, "borate", bo, "Al", al, "Al/Hf", al / P.Al.MW / (hf / P.Hf.MW))
for n, made, cat in ("03-R1", 22.86, 1.09), ("03", 23.86, .62), ("02-R1", 20.09, 1.06), ("02", 19.41, .56):
    print("efficiency", n, made / (cat * 99.98))
print("carrier, kg/t: 03", (1.71 + 2.07 + 1.62) / 46.72 * 1e3, "B", (21.4 + 13.9 + 18.5) / 14504 * 1e3)
print("Ti in B, g/t", 1 / 1.33, "V, g/t", P.V.MW / 1840 * 1e3)
h2 = (16.69 * .0047 + 11.32 * .0069) * 2.016 / 28.054 / 46.72 * 1e3

# Plant, per 1,000 kg of bales: 997 polymer + 1 additives + 2 solvent
k, x = .997, .0039 * 44.097 / (.0039 * 44.097 + .9961 * 42.080)     # x: propane in propylene, mass
def plant(rec=.98, loss=.002):
    fr = [k * (q + (1 - rec) * u) for q, u in zip(Q, U)]
    c3 = fr[1] * x / (1 - x)
    inn = [*fr, c3, k * loss * S + 2, 1, k * h2]
    out = [1000, k * (1 - rec) * sum(U), c3, k * loss * S, k * h2]
    print(rec, loss, "in", [round(v, 1) for v in inn], round(sum(inn), 1), "out", [round(v, 1) for v in out],
          round(sum(out), 1), "monomers", round(sum(fr), 1), "propane in loop", round(c3 / (1 - rec), 1))
for a in (.98, .002), (.95, .002), (.99, .002), (.98, .01): plant(*a)
print("no ENB recycle", k * F[2], "ENB t/a at 50 kt/a", 50 * k * (Q[2] + .02 * U[2]))

# Heat, GJ per 1,000 kg of bales; hv in MJ/kg
T = PropsSI("T", "P", 101325, "Q", 0, "Octane")
hv = (PropsSI("H", "T", T, "Q", 1, "Octane") - PropsSI("H", "T", T, "Q", 0, "Octane")) / 1e6
q = k * (Q[0] * 3.489 + (Q[1] + Q[2]) * 2.009) / 1e3
print("reaction", q, "octane", T - 273.15, hv, "solvent", k * S, "evaporation", k * S * hv / 1e3)
print("B", k * 120.940 / 14.504 * hv, "steam by hexane ratio", .549 * k * S)
print("MW at 6.25 t/h", q * 6.25 / 3.6, k * S * hv * 6.25 / 3600)
print("EPR air baseline, Mg/a", 2087 / .62)
```

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US patent text is usually free of copyright
unless it carries a notice; none was seen. Patent expiry and freedom to operate were not checked. **†** marks sources for which no open licence was found:
only single facts are cited from them, and none enters a balance.

| No. | Source | Used for | Reuse terms |
|---:|---|---|---|
| 1 | Dow Global Technologies, [US 9,422,383 B2](https://patents.google.com/patent/US9422383B2/en), *Ethylene/alpha-olefin/nonconjugated polyene interpolymers and processes to form the same*. Cols. 17–22, Tables 3a, 3b and 4 checked on the page images | Reactor balance, product, catalyst, process steps | US patent text |
| 2 | Versalis, [*EP(D)M proprietary process technology*](https://versalis.eni.com/assets/documents/versalis/it/documentazione/licensing/2024/EPDM_20x29.pdf), licensing brochure, 2024. Cited by PDF page | Suspension route, plants, utilities for orientation | † Company brochure |
| 3 | ExxonMobil, [US 6,686,419 B2](https://patents.google.com/patent/US6686419B2/en), *Multimodal ethylene, alpha-olefin and diene polymers* | Commercial grades, extender oil, second pilot table | US patent text |
| 4 | Bayer, [US 6,384,162 B1](https://patents.google.com/patent/US6384162B1/en), *Process for production of olefin polymer with long chain branching*. Background | Vanadium catalyst as usual choice | US patent text |
| 5 | Uniroyal Chemical, [US 5,527,951 A](https://patents.google.com/patent/US5527951A/en), *Polymerization catalyst and process* | Vanadium use and removal | US patent text |
| 6 | European Rubber Journal, [*Dow to close Seadrift EPDM plant*](https://www.european-rubber-journal.com/article/2082807/dow-to-close-seadrift-epdm-plant), 12 December 2008 | Gas-phase plant | † Trade article |
| 7 | European Rubber Journal, [*Dow increasing EPDM rubber production at US site*](https://www.european-rubber-journal.com/article/2097692/dow-increasing-epdm-production-in-us), 14 July 2025 | Plaquemine capacity | † Trade article |
| 8 | European Rubber Journal, [*Arlanxeo to increase EPDM production in China*](https://www.european-rubber-journal.com/article/2091154/arlanxeo-to-increase-epdm-production-in-china) | Changzhou capacity | † Trade article |
| 9 | Dow announcement, reprinted by [Digital Refining](https://www.digitalrefining.com/news/1001428/dow-announces-plans-for-a-new-nordel-ip-hydrocarbon-rubber-plant) | Solution process at the new plant | † Press release |
| 10 | European Commission, *Reference Document on Best Available Techniques in the Production of Polymers*, final draft of October 2006, [copy at INERIS](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf). Printed pp. 50–51 and Table 3.13. It has no EPDM chapter | Solution polyethylene as an analogue | EU publication; reuse with source |
| 11 | Dow Global Technologies, [US 6,545,088 B1](https://patents.google.com/patent/US6545088B1/en), *Metallocene-catalyzed process for the manufacture of EP and EPDM polymers* | Water-free solvent recovery | US patent text |
| 12 | Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, C. Bell and contributors | Atomic masses, ENB boiling point | MIT |
| 13 | Dow Global Technologies, [US 11,866,530 B2](https://patents.google.com/patent/US11866530B2/en), *Ethylene/propylene/nonconjugated diene interpolymer composition*. Table 2 | Aluminium to metal ratio | US patent text |
| 14 | Dow Global Technologies, [US 10,487,247 B2](https://patents.google.com/patent/US10487247B2/en), *Adhesive composition* | Heats of polymerisation, also used in `polypropylene-1`. Its 2,009 kJ/kg is printed beside 900 BTU/lb, which is 2,093 kJ/kg | US patent text |
| 15 | [CoolProp](https://github.com/CoolProp/CoolProp) 8.2.0 | Latent heat of n-octane | MIT |
| 16 | Stamicarbon, [US 3,804,912 A](https://patents.google.com/patent/US3804912A/en), preparation of ethylidene norbornenes, 1974 | Vinyl norbornene to ENB | US patent text |
| 17 | Chemical Engineering, [Ineos expands ENB capacity at Antwerp](https://www.chemengonline.com/ineos-expands-capacity-for-ethylidene-norborene-at-antwerp-site) | ENB capacity | † Trade article |
| 18 | [40 CFR 63.494(a)(3)](https://www.ecfr.gov/current/title-40/section-63.494), issue of 1 December 2026 | Residual pollutant limit | US Government work, public domain |
| 19 | US EPA, [proposed Group I polymers and resins rule](https://www.govinfo.gov/content/pkg/FR-1995-06-12/html/95-13924.htm), *Federal Register* 60 (112), 12 June 1995 | Source count, emission reduction | US Government work, public domain |

**Set aside, no values used.** The ProBas and Carbon Minds listings named in the issue are leads, not data, and were not opened. The Ullmann chapter
was not opened; the issue thread carries a summary, and no number here comes from it.
