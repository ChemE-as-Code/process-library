---
stage: design-brief/v1
issue: 1137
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
    document: 1137-polybutylene-terephthalate.md
    issue: 1137
    author: claude
  sha256: 5672b9414e1a222e0937c4e349d98a98c8e0582aeb3c07649956fef31838a4e6
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 66.7 kt/a (200 t/d at an assumed 8,000 h/a, 8.33 t/h) and a functional
          unit of 1,000 kg of unfilled pellets at the gate.
      feeds:
        state: present
        evidence: Reference case lists 758.2 kg terephthalic acid and 473.4 kg fresh butanediol per tonne,
          761 kg recycled butanediol and 0.82 kg tetrabutyl titanate at 115 ppm titanium.
      product_grade_state:
        state: present
        evidence: Product specifies unfilled base resin pellets at 0.78 to 0.82 dL/g intrinsic viscosity
          and at most 40 mmol/kg carboxyl end groups, melting at 223 °C; additives and residual tetrahydrofuran
          are OPEN.
      route:
        state: present
        evidence: Routes selects continuous direct esterification of terephthalic acid, then melt polycondensation;
          the dimethyl terephthalate route is a variant. Process steps gives seven stages.
      boundary:
        state: present
        evidence: 'Boundary lists inside, entering, leaving and outside: paste mixing to pellet drying,
          butanediol recycle and tetrahydrofuran purification inside; feed manufacture, compounding, solid-state
          polymerisation and off-site waste treatment outside.'
      assumptions:
        state: present
        evidence: 'Marked in place: 8,000 h/a, pellet drying and tetrahydrofuran recovery details, 200
          °C recycle temperature and dust hazard. The residual is closed on butanediol by construction.'
      comparison:
        state: present
        evidence: Comparison with the screening dataset sets 0.758 against 0.762 kg acid, 0.473 against
          0.458 kg butanediol and 1.31 against 1.5 MJ heat per kg, and quotes pet-1 at 1,284 MJ/t and
          194 kWh/t.
      target:
        state: present
        evidence: Next tier names a concept flowsheet derived from pet-1, starting from the Davy McKee
          recipe with tetrahydrofuran as an input, and calculating the butanediol column and tetrahydrofuran
          section.
    consistency:
      confirmed: true
      evidence: 'Recomputed the worked example (998.0 in, 990.7 out), 1.151 fresh, 0.1315 tetrahydrofuran
        and 1.85 recycle mol/mol, all reference-case rows with the 8.0 kg residual, the four sensitivity
        rows, stoichiometry, titanate mass, the 20 wt% crude stream, 4.1% mass share, heat sum and annual
        link demands. All agree; the heat-property values were taken as printed. The library screening,
        pet-1 and supplier figures match. One wrinkle: the reference flows come from a 1.16 dL/g product
        while the grade is 0.80 dL/g, which the brief states.'
    sources:
      confirmed: false
      evidence: 'Confirmed: (7) saleable tetrahydrofuran from terephthalic acid plants; (8) 223 °C and
        130 cm³/g; (9) 60 kt/a; (10) 80 kt/a, December 2003; (11) 63 kt/a, 1 July 2018; (12) flash point,
        flammable range and peroxides; (13) flash point and freezing point. Unread: patents (1), (2),
        (2b), (3), (4) and (5) (host rate limit) and thesis (6) (robots.txt). They carry the whole balance,
        grade, conditions, capacity anchor and tetrahydrofuran range. (7) also says the dimethyl terephthalate
        route is hardly used now, which bears on the route split the brief leaves OPEN.'
    open:
    - 'Sources not confirmed. Patents (1) US 4,680,376, (2) US 6,812,321, (2b) US 6,657,040, (3) US 7,550,552,
      (4) US 10,899,875 and (5) US 4,499,261 hit the host''s rate limit and thesis (6) is excluded by
      robots.txt. (1) and (2) carry the reference flows and acid use, (4) the product grade, (2b) and
      (3) the tetrahydrofuran range, (5) the alternative route and (6) the 200 t/d plant behind the capacity.
      Needed: a reading of (1) Example 33, the (2) examples, (4) Table 1 and (6) p. 9 first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Finisher residence time for 0.80 dL/g and polymerisation kinetics belong to the reactor model.
    - Plant heat, electricity, emissions and wastewater load are needed for the inventory, not for the
      flowsheet.
    - Prices for the co-product rule and feed limits for p-toluic acid and butanediol impurities can follow.
---
# Polybutylene terephthalate (PBT)

[Issue #1137](https://github.com/ChemE-as-Code/process-library/issues/1137) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: model continuous direct esterification of purified terephthalic acid (PTA) with 1,4-butanediol (BDO),
then melt polycondensation.** One patent describes the whole line with feeds, recycle, tetrahydrofuran (THF) and
product (1, Example 33).

- **One tonne of pellets** takes about 758 kg of PTA and 473 kg of fresh BDO, and gives about 43 kg of THF and 175 kg of
  water (*calculated*).
- **THF is the main uncertainty.** Direct-esterification sources report 0.05 to 0.55 mol per mol of acid in their preferred examples.
  The reference uses 0.13.
- **THF is a co-product**, about 4% of the output mass, so the burden has to be allocated.
- **Main differences from `pet-1`:** a THF recovery section, a titanium catalyst, and no solid-state step.
- **Largest gaps:** measured heat and electricity, emissions, and the purity limits for the feeds.

This is a proposed, unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID is reserved.

Numbers in parentheses point to the [sources](#sources). **ASSUMED** marks our own choice, **OPEN** a gap, and
*calculated* a value from the [script](#calculation) or from arithmetic shown here. t is a metric tonne.

## Product

| Item | Reference grade | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of unfilled base resin pellets at the plant gate, without packaging | Proposed |
| Intrinsic viscosity | 0.78–0.82 dL/g | Target of grade "PBT 5" (4, Table 1) |
| Carboxyl end groups | At most 40 mmol/kg | Same grade (4, Table 1) |
| A direct-esterification product in this range | 0.80 dL/g with 12 mmol/kg | (3, Example 1) |
| Melting temperature | 223 °C | Ultradur B 4500, a sold unfilled grade (8, p. 2) |
| Additives, residual THF, oligomers, colour | | **OPEN** |

**Do not compare viscosities across sources without care.** Source (3) measures in phenol/tetrachloroethane 1:1 at 30 °C, and (1) in a
60:40 mixture at 25 °C. BASF gives a viscosity number instead: 130 cm³/g for Ultradur B 4500 (8, p. 2). We made no conversion.

**Capacity: 66.7 kt/a**, or 8.33 t/h. This is the 200 t/d of the PTA-based Zimmer plant at Nantong, China (6, p. 9), at 8,000 h/a
(**ASSUMED**). A producer's patent designs for a similar 7–10 t/h (4, steps b to e).

## Routes

| Question | Direct esterification of PTA | Transesterification of dimethyl terephthalate (DMT) |
| --- | --- | --- |
| First-stage by-products | Water and THF | Methanol and THF |
| Acid or ester, stoichiometric | 754.4 kg/t | 881.8 kg/t |
| THF | 0.13 mol/mol acid in (1); about 13% in (6, p. 48) | 5.1 mol% in (5, Specific Example), or 16.8 kg/t; about 6% in (6, p. 48) |
| Fresh BDO | 1.15 mol/mol, 470 kg/t (1, Example 33) | 50 kg per 100 kg DMT, about 441 kg/t (5, Specific Example) |
| Feed handling | Solid acid, hardly soluble in BDO, fed as a paste (6, p. 9) | Molten ester, fully miscible (6, p. 9) |
| By-product recovery | THF from water | Harder: THF and methanol form an azeotrope (2, col. 1) |
| Industrial evidence | Nantong, 200 t/d (6, p. 9) | Used by most commercial plants in 2007 (6, p. 20); the "method of choice" for 30 years (4, background) |
| Decision | **Selected** | Variant |

**Why PTA?**

- It needs no methanol loop, and it links two existing library entries.
- It has a complete worked flowsheet (1).
- DMT supply is shrinking: some makers are leaving the market (4, background).

**What this choice costs:** about twice the THF, and so more BDO. In a side-by-side batch test under equal conditions, the first stage gave
10.9 mol% THF with PTA and 1.2 mol% with DMT (6, p. 99).

**The split between the routes today is OPEN.** The 2007 thesis calls PTA the exception outside Asia. The issue thread reports that
Ullmann's encyclopedia calls it dominant. We did not settle this.

### Plants

| Plant | Capacity | Route shown by the source |
| --- | --- | --- |
| Nantong, China, Zimmer technology | 200 t/d | PTA (6, p. 9) |
| Toray and BASF, Kuantan, Malaysia | 60 kt/a, started | Not stated (9) |
| DuPont and Bayer, Hamm-Uentrop, Germany | 80 kt/a, started December 2003 | Not stated (10) |
| Sipchem, Jubail, Saudi Arabia | 63 kt/a, commercial since 1 July 2018 | Not stated; BDO from an affiliate (11) |

The last three show plant size only. No named DMT-based plant with a capacity was found (**OPEN**).

## Boundary

- **Inside:** PTA unloading and paste mixing; catalyst solution; esterification; prepolymerisation; finishing under vacuum;
  pelletising and drying; BDO recovery and recycle; THF and water separation; THF purification; vacuum system; vent and wastewater pretreatment.
- **Entering:** PTA, BDO, titanium catalyst, nitrogen, water, heat, power.
- **Leaving:** pellets, THF, wastewater, polymer waste, vents.
- **Outside:** making PTA, BDO and catalyst; compounding with glass fibre, flame retardants or colour; off-site waste treatment.
- **Variant, not included:** solid-state polymerisation. It is mostly used for very high molar mass (6, p. 8). Melt
  polycondensation alone reached 1.16 dL/g (1, Example 33).

### Process steps

1. **Paste.** Mix PTA with fresh BDO and dissolved titanate.
2. **Esterification.** Esterify under slight vacuum while water, THF and excess BDO boil off.
3. **BDO column.** Return BDO from the bottom to the esterifier. Water and THF leave at the top.
4. **Prepolymerisation.** Strip BDO at lower pressure and condense it in a BDO spray condenser.
5. **Finishing.** Build molar mass in a ring-disc reactor at about 1 mbar. The BDO vapour is condensed and recycled.
6. **Pelletising.** Extrude strands, cool, cut and dry them.
7. **THF recovery.** Separate THF from water and purify it.

Steps 1 to 5 follow (1, Example 33). Drying and the details of step 7 are **ASSUMED**.

## Operating conditions

**Each column is a separate recipe. Do not mix them into one plant.**

| Condition | Davy McKee (1, Example 33) | BASF (2, Example 1) | Mitsubishi (3, Example 1) |
| --- | --- | --- | --- |
| BDO:acid in the paste | 1.125 mol/mol | 1.2 | 1.80 |
| BDO:acid in total | 3.0 (*calculated*) | 2.2 (*calculated* from 450 + 370 g/h) | 3.34 |
| Titanium, on polymer | 394 ppm (*calculated*) | 115 ppm (see note) | 30 ppm |
| Esterification | 240 °C, 0.44 bar, 71 min | Three vessels at 215 °C; 0.80, 0.60, 0.40 bar; 182, 63, 40 min | 228 °C, 0.65 bar, 3.3 h |
| Acid conversion after it | 95% | 97.8% | 96.5–97% |
| Prepolymerisation | 240 °C, 40 mbar, 24 min | 247 to about 256 °C, down to 30 mbar, 56 min | 241 °C, 21 mbar, 120 min |
| Finishing | 240 to 250 °C, 1.6 mbar, 165 min | 257 °C, 0.4 mbar, 115 min | 243 °C, 1.3 mbar, 80 min |
| Product viscosity | 1.16 dL/g | 125 ml/g | 0.80 dL/g |
| Carboxyl end groups | **OPEN** | 25 (as meq/kg) | 12 mmol/kg |
| THF | 0.13 mol/mol, whole process | 2.14 wt% of polymer, or 0.065 mol/mol | 0.36 mol/mol |
| Scale | 613 parts/h acid, no unit | 0.91 kg/h polymer | 41 kg/h paste |

**Note on titanium in (2).** Table 1 prints 15 and 100 without a unit. We read them as ppm of metal on polymer, as in the description.

**Proposed starting point:** the Davy McKee recipe, because it is the only one with a full set of flows. Its product is more viscous than
the reference grade, so the finisher residence time for 0.80 dL/g is **OPEN**.

## THF formation

BDO loses water and closes to a ring: C₄H₁₀O₂ → C₄H₈O + H₂O. There are two sources (6, p. 11):

- **BDO itself.** Acid catalyses this reaction, which is why PTA gives more THF than DMT.
- **Hydroxybutyl chain ends.** They split off THF and leave a carboxyl end group.

| Source | Reported | mol/mol acid | kg/t PBT |
| --- | --- | ---: | ---: |
| BASF, falling temperature and pressure (2b, Table 2, Examples 1–6) | 1.62–2.21 wt% of polymer | 0.05–0.07 | 16–22 |
| BASF, falling pressure (2, Table 1, Examples 1–6) | 2.01–2.53 wt% | 0.06–0.08 | 20–25 |
| BASF, falling temperature at 1 bar (2b, Table 1, Examples 1–5) | 3.25–3.83 wt% | 0.10–0.12 | 33–38 |
| **Davy McKee, whole process** (1, Example 33) | 35 parts per 814 parts polymer | **0.13** | **43** |
| PTA route in general (6, p. 48, citing a handbook) | About 13% | 0.13 | 43 |
| Mitsubishi, inventive (3, Table 2, Examples 1–4) | 0.25–0.55 mol/mol | 0.25–0.55 | 82–180 |
| Mitsubishi, more BDO (3, Table 3, Comparative Example 4) | 0.84 mol/mol | 0.84 | 275 |

Conversions use the repeat unit: 1 mol/mol equals 327 kg/t (*calculated*).

**Why 0.13?** It covers the whole process, belongs to the recipe with the full balance, and agrees with the general figure in (6). It is
patent data, not a plant measurement. The BASF values come from a unit making under 1 kg/h.

**What lowers THF:** lower pressure and quick conversion of the acid. At 1 bar, (1, Table I) found two to three times as much THF.

## Mass balance

### Stoichiometry

n C₈H₆O₄ + n C₄H₁₀O₂ → (C₁₂H₁₂O₄)ₙ + 2n H₂O. End groups are ignored.

| Per repeat unit | g/mol | kg/t PBT |
| --- | ---: | ---: |
| Terephthalic acid | 166.13 | 754.4 |
| 1,4-Butanediol | 90.12 | 409.2 |
| Water formed | 2 × 18.015 | 163.6 |
| **PBT unit** | **220.22** | **1,000.0** |

### Check of the worked example

| Parts per hour (1, Example 33) | In | Out |
| --- | ---: | ---: |
| Terephthalic acid | 613.0 | |
| Fresh BDO: 328 plus 96% of 57 parts catalyst solution | 382.7 | |
| Titanate in that solution | 2.3 | |
| PBT | | 814.0 |
| THF | | 35.0 |
| Water, *calculated* from acid and THF | | 141.7 |
| **Total** | **998.0** | **990.7** |

The residual is 7.3 parts, or 0.7% of the feed. The polymer is 0.2% above what the acid can give, so rounding hides any polymer loss.

### Reference case, per 1,000 kg of pellets

| kg/t | In | Out | Basis |
| --- | ---: | ---: | --- |
| Terephthalic acid | 758.2 | | 690 g/h acid for 910 g/h polymer (2, Examples) |
| Fresh BDO | 473.4 | | 1.151 mol/mol (1, Example 33) |
| PBT pellets | | 1,000.0 | |
| Polymer waste | | 5.1 | *Calculated* from the acid excess; 0.5% |
| THF | | 43.3 | 0.1315 mol/mol (1, Example 33) |
| Water formed | | 175.3 | 2 mol per mol acid, plus 1 per mol THF |
| **Residual** | | **8.0** | By difference; 0.6% of the feed |
| **Total** | **1,231.6** | **1,231.6** | |

- Rows are rounded, so they may add up to 0.1 more than the total.
- **The residual is BDO** by construction. Its fate is **OPEN**: wastewater, THF impurities, extra diol end groups or rounding.
- **The 0.5% polymer loss is weak.** It is as small as the rounding of the 910 g/h.
- **Recycled BDO:** 761 kg/t, from 1.85 mol/mol (1, Example 33). It circulates inside the boundary.
- **Catalyst, outside the table:** at 115 ppm titanium, 0.82 kg/t of tetrabutyl titanate, which can release 0.71 kg/t of butanol (*calculated*).
  The three recipes span 30–394 ppm.
- **2,5-Dihydrofuran:** 0.03–0.15 kg/t (2b, Table 2, Examples 1–6). It is hard to separate from THF (2, col. 1).

### Sensitivity to THF

| THF, mol/mol acid | THF, kg/t | Fresh BDO, kg/t |
| ---: | ---: | ---: |
| 0.05 | 16 | 440 |
| 0.065 | 21 | 446 |
| **0.13** | **43** | **473** |
| 0.36 | 118 | 567 |

Acid use and the 8 kg/t residual stay the same in every row.

## THF as a co-product

**It can be sold after purification.** An engineering contractor says so for PTA-based plants (7), and a producer's patent agrees (4). The crude
stream is only about 20 wt% THF in water (*calculated*), so it is not a product yet.

What this means under the [system model](../system-model.md):

1. **Subdivide first.** The THF purification serves THF alone, so its energy belongs to THF.
2. **Allocate the shared steps.** THF is about 4.1% of the product mass (*calculated*), above the 1% limit, so it counts.
3. **Choose the method by price.** At a price ratio up to 5 the rule is mass: 95.9% to PBT and 4.1% to THF. Above 5 it is economic.
   Prices are **OPEN**.

There is no credit for avoided THF in the default build. If a site burns or discards its THF, PBT carries the whole burden.

## Energy

**No measured heat or electricity use for a PBT plant was found in an open source. Both are OPEN.**

The heat below is a *calculated partial demand*, not a plant value:

| Reactor heat, reference case | MJ/t |
| --- | ---: |
| Heat PTA from 25 to 240 °C | 223 |
| Heat fresh BDO from 25 to 240 °C | 230 |
| Reheat recycled BDO from 200 °C (**ASSUMED**) to 240 °C | 77 |
| Evaporate recycled BDO, 761 kg/t | 465 |
| Evaporate water, 175 kg/t | 309 |
| Evaporate THF, 43 kg/t | 9 |
| **Sum** | **1,312** |

- **Left out:** heat of reaction and of dissolving the acid, column reflux, THF purification, vacuum jets, pellet drying and heat losses.
- **No heat recovery is counted.** Using hot vapours to warm the feeds would lower the sum.
- **BDO recycle drives the result.** Source (1) also warns that a higher BDO ratio costs distillation energy.
- **Temperature matters.** Reactors at 240–257 °C need a heat-transfer fluid. The 224 °C steam of `pet-1` is too cold.

For orientation, `pet-1` carries 1,284 MJ/t of such heat and 194 kWh/t of electricity, of which 123 kWh/t are assumed site services.
That is another polymer, with a solid-state step.

## Comparison with the screening dataset

`polybutylene-terephthalate` in `lci/open/polymers.yaml`, per kg. **This brief does not change it.**

| Input | Dataset | Evidence here | Verdict |
| --- | ---: | --- | --- |
| PTA, kg | 0.761926 | 0.753 (1) and 0.758 (2) | **Supported**, within about 1% |
| BDO, kg | 0.458334 | 0.470 (1); 0.473 in the reference | **Supported for the Davy McKee case**, 3% low |
| THF loss, share of stoichiometric BDO | 12% | 5–12% (2, 2b), 13% (1), 25–55% (3) | **Plausible**, but it depends on the recipe |
| Steam heat, MJ | 1.5 | 1.31, partial and calculated | **Right order only.** The carrier should be a heat-transfer fluid |
| Electricity, kWh | 0.277778 | None | **Not supported**, OPEN |
| THF output | Not counted | 0.043 kg | **Differs:** the system model asks for allocation |

## Library links

| Link | Fit today |
| --- | --- |
| **`terephthalic-acid-1`** | Exists. Needs 50.5 kt/a of its 1,000 kt/a. It models 99.99 wt% with about 5 ppm 4-carboxybenzaldehyde and 70 ppm p-toluic acid. Source (4) asks for at least 99%. p-Toluic acid has one acid group and can end chains; the limits for PBT are **OPEN** |
| **`1-4-butanediol-1`** | Exists. Needs 31.6 kt/a of its 100 kt/a. It models 99.95 wt% with 0.05 wt% heavies. Limits for water, colour and cyclic acetals are **OPEN** |
| **`thf-1`** | Makes THF from BDO on purpose. This plant would add 2.9 kt/a, against its 50 kt/a. Its azeotrope-breaking columns are a template, but its condensate holds 80 wt% THF, not 20 wt%. Dihydrofuran is not modelled there |
| **`pet-1`** | **The template** for paste, esterifier, prepolymeriser, finisher, spray condensers, pelletising and the polymer rule. Replace the glycol, catalyst and conditions; add THF; remove solid-state polymerisation |
| [DMT brief, #732](732-dimethyl-terephthalate.md) | Feed for the DMT variant: 882 kg/t, returning 291 kg/t of methanol (*calculated*, stoichiometric) |

## Emissions and hazards

| Topic | What is known | Gap |
| --- | --- | --- |
| Air | THF, BDO and dihydrofuran in vacuum and column vents | Amounts **OPEN** |
| Water | 175 kg/t of reaction water, with traces of THF and BDO | Load after stripping, cutter water: **OPEN** |
| Waste | About 5 kg/t of polymer; column residues | Residues **OPEN** |
| THF | Flash point −14 °C (6 °F); flammable at 1.8–11.8% in air; stored THF can form explosive peroxides (12) | Inhibitor and tank inerting to be designed |
| BDO | Combustible; flash point above 121 °C (250 °F); freezes at 20 °C (68 °F) (13) | Reactors run far above the flash point, under vacuum: air leaks matter |
| Hot polymer | Above 250 °C it degrades and forms butadiene (6, p. 11) | Rate and vent treatment **OPEN** |
| PTA | Combustible dust (**ASSUMED**) | Dust data and inerting **OPEN** |

## Open points

1. **Plant energy:** heat, electricity and vacuum demand.
2. **THF at plant scale** for a 0.80 dL/g grade, and the fate of the residual BDO.
3. **Prices** of PBT and THF, for the allocation rule.
4. **Feed limits:** p-toluic acid, water, and butanediol impurities.
5. **THF purity** and the removal of dihydrofuran.
6. **Kinetics.** Source (6, Table 2-3) gives apparent activation energies for model compounds only.
7. **Emissions and wastewater.**
8. **Today's split** between PTA and DMT.

## Next tier

**Go ahead with a concept flowsheet** derived from `pet-1`. The balance is good enough for that.

- Start from the Davy McKee recipe, with THF as an input of 0.05–0.36 mol/mol.
- Calculate the BDO column and the THF section. They decide most of the missing heat.
- Keep electricity marked **ASSUMED** until a plant figure is found.
- Settle the allocation before the entry replaces the screening dataset.

## Calculation

Run with Python 3.12, `thermo` 0.6.1 and `chemicals` 1.5.2. Heat capacities, vapour pressures and heats of vaporisation come from `thermo`.

```python
from thermo import Chemical
M = dict(pta=166.132, bdo=90.121, h2o=18.015, thf=72.106, unit=220.224)
# US 4,680,376 Example 33, parts per hour; catalyst solution is 4 wt% titanate in butanediol
acid, bdo, thf, pbt, recycle = 613, 328 + 0.96 * (46 + 11), 35, 814, 615
n = acid / M["pta"]
fresh, ring, back = bdo / M["bdo"] / n, thf / M["thf"] / n, recycle / M["bdo"] / n
print("mol/mol acid: fresh", fresh, "THF", ring, "recycle", back)
water = (2 * n + thf / M["thf"]) * M["h2o"]
print("Ex. 33 in", acid + bdo + 0.04 * 57, "out", pbt + thf + water)
# Reference case, kg per t; acid use from US 6,812,321 (690 g/h acid, 910 g/h PBT)
A = 690 / 0.910 / M["pta"]; P = 1000 / M["unit"]
out = dict(pbt=1000, waste=(A - P) * M["unit"], thf=ring * A * M["thf"], water=(2 + ring) * A * M["h2o"])
feed = dict(pta=A * M["pta"], bdo=fresh * A * M["bdo"])
print(feed, out, "in", sum(feed.values()), "out", sum(out.values()), "gap", sum(feed.values()) - sum(out.values()))
print("BDO in polymer, waste, THF, rest", [x * M["bdo"] for x in (P, A - P, ring * A, (fresh - 1 - ring) * A)], "recycle", back * A * M["bdo"])
for r in (0.05, 0.065, 0.13, 0.36): print("THF", r, r * A * M["thf"], "BDO", (1 + r) * A * M["bdo"], "with rest", (1 + r + fresh - 1 - ring) * A * M["bdo"])
print("THF wt% in water", out["thf"] / (out["thf"] + out["water"]), "mass share", out["thf"] / (1000 + out["thf"]))
# Heat, MJ/t: feeds from 25 to 240 C, vapours at 240 C, recycle reheated from 200 C
def dh(name, cp, a, b, k=50):
    return sum(getattr(Chemical(name, T=a + (b - a) * (i + .5) / k), cp) for i in range(k)) * (b - a) / k / 1e6
B, T = "butane-1,4-diol", 513.15
q = dict(acid=feed["pta"] * dh("terephthalic acid", "Cps", 298.15, T), bdo=feed["bdo"] * dh(B, "Cpl", 298.15, T),
         reheat=back * A * M["bdo"] * dh(B, "Cpl", 473.15, T), vap_bdo=back * A * M["bdo"] * Chemical(B, T=T).Hvap / 1e6,
         vap_water=out["water"] * Chemical("water", T=T).Hvap / 1e6, vap_thf=out["thf"] * Chemical("tetrahydrofuran", T=T).Hvap / 1e6)
print(q, "total", sum(q.values()))
print("Ti 115 ppm as titanate", 0.115 * 340.32 / 47.867, "butanol", 0.115 / 47.867 * 4 * 74.12, "Ex33 ppm", .04*57*47.867/340.32/814e-6)
c = 200 / 24 * 8; print("kt/a", c, "PTA", c * feed["pta"] / 1e3, "BDO", c * feed["bdo"] / 1e3, "THF", c * out["thf"] / 1e3)
```

## Sources

Read on 2026-12-30. Facts are restated in our own form; no text, table or figure is copied.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [US 4,680,376](https://patents.google.com/patent/US4680376A/en), Davy McKee, 14 July 1987. Read in full | Reference flows, conditions, THF | US patent text † |
| 2 | [US 6,812,321 B1](https://patents.google.com/patent/US6812321B1/en), BASF, 2 November 2004. Read in full; (2b) [US 6,657,040 B1](https://patents.google.com/patent/US6657040B1/en), BASF, 2 December 2003, description and Tables 1 and 2 | Acid use, conditions, THF, dihydrofuran | US patent text † |
| 3 | [US 7,550,552 B2](https://patents.google.com/patent/US7550552B2/en), Mitsubishi Chemical, 23 June 2009. Examples and Tables 2 and 3 | Product at 0.80 dL/g, conditions, THF | US patent text † |
| 4 | [US 10,899,875 B2](https://patents.google.com/patent/US10899875B2/en), SABIC, 26 January 2021. Background, process steps, Table 1 | Grade, routes, throughput | US patent text †. Its background calls PTA a liquid at ambient conditions, which is wrong; its remarks on handling were not used |
| 5 | [US 4,499,261](https://patents.google.com/patent/US4499261A/en), Davy McKee, 12 February 1985. Description and Specific Example | DMT route | US patent text † |
| 6 | J. Devroede, [Study of the THF formation during the TPA-based synthesis of PBT](https://doi.org/10.6100/IR630627), PhD thesis, TU Eindhoven, 2007. Chapter 1 and parts of chapters 2 and 4; printed page numbers | THF mechanism, routes, Nantong plant | Copyright with the author; single facts |
| 7 | EPC Engineering & Technologies, [polyester page](https://epc.com/?p=20681) | THF can be sold | No open licence; contractor's statement |
| 8 | BASF, [Ultradur B 4500 product information](https://download.basf.com/p1/8a8081c57fd4b609017fd66449853d71/en/ULTRADUR%25C2%25AE_B4500), September 2026 | A sold unfilled grade | No open licence; single facts |
| 9 | chemeurope.com, [BASF and Toray start up PBT plant](https://www.chemeurope.com/en/news/54241/basf-and-toray-start-up-pbt-plant-in-kuantan-malaysia.html) | Capacity | No open licence; single facts |
| 10 | Industrialinfo.com, [DuBay PBT venture starts up](https://www.industrialinfo.com/news/article/dubay-80000-ton-pbt-venture-starts-up-in-germany-looking-at-growth-market--36814) | Capacity | As 9 |
| 11 | Chemical Engineering, [Sipchem begins commercial operation of PBT plant](https://www.chemengonline.com/sipchem-begins-commercial-operation-of-pbt-plant/) | Capacity | As 9 |
| 12 | US Coast Guard CHRIS data sheet, hosted by NOAA: [tetrahydrofuran](https://cameochemicals.noaa.gov/chris/THF.pdf) | Hazards | US government work |
| 13 | The same: [1,4-butanediol](https://cameochemicals.noaa.gov/chris/BDO.pdf) | Hazards | US government work |

† The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text is typically not under copyright, apart
from marked exceptions. Whether a patent is still in force was not checked, nor was freedom to operate.

**Not read, no values used:** the Ullmann article and the Carbon Minds dataset named in the issue, and an
[LCA of three thermoplastics including PBT](https://doi.org/10.1039/d5su00615e), whose publisher page refused access. The LCA may hold energy data, but the
origin of its inventory must be checked first.
