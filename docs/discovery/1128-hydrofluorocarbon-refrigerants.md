---
stage: design-brief/v1
issue: 1128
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
    document: 1128-hydrofluorocarbon-refrigerants.md
    issue: 1128
    author: claude
  sha256: 604e59c6254d69754e6426a928d533a694e7144b26d6156df87372e6aa779de7
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product decision sets 1 t of R-134a in bulk storage at the plant gate; Evidence of scale
          proposes an ASSUMED 20 kt/a.
      feeds:
        state: present
        evidence: 'Screening balance per tonne: 1,357.7 kg trichloroethylene and 834.3 kg HF; caustic,
          water, catalyst, air and utilities are named in the boundary.'
      product_grade_state:
        state: present
        evidence: 'R-134a liquefied under pressure, refrigerant grade of AHRI 700-2016: at most 0.5 wt%
          other volatiles, 10 ppm water, 1 ppm acidity.'
      route:
        state: present
        evidence: Route decision selects trichloroethylene and HF to R-133a, then R-134a, in the gas phase
          over chromium catalyst with two parallel reactors; the perchloroethylene route is a later variant
          and the liquid-phase first step is not pursued.
      boundary:
        state: present
        evidence: Boundary and operations lists in, out and outside (feed making, HCl marketing, cylinder
          filling, use) with ten numbered operations from vaporising to catalyst regeneration.
      assumptions:
        state: present
        evidence: 'Marked ASSUMED: transfer of the 95.8% selectivity from a series reactor test to the
          parallel loop, equal by-product moles, 0.5% product loss, 1% HF loss and 20 kt/a.'
      comparison:
        state: present
        evidence: 'Library fit compares with the library''s own R-134a estimate: HF 0.834 against 0.784
          kg/kg and trichloroethylene 1.358 against 1.288 kg/kg. Product decision also compares R-134a
          with R-32.'
      target:
        state: present
        evidence: 'Recommendation names the next output: a block flow diagram of the loop at 20 kt/a.'
    consistency:
      confirmed: true
      evidence: 'Recomputed: all kmol steps and flows, 2,192.0 kg in and out, element totals equal within
        0.1 kg; 1,423/875/1,183/95 kg at 91.4% selectivity; the ideal 1,287.7/784.3/1,072.1 kg; 5.0 and
        3.8 t recycles and 23% per pass; all loss rows; 15.0 t, 0.07% and 0.03%; HCl condensing at -51.6
        and -42.9 °C with 403.6 and 391.2 kJ/kg, and 0.58-0.99 MWh ideal power; 16.7 kt/a HF as 91% of
        hydrogen-fluoride-1. The selectivity comes from another reactor arrangement, which the brief states
        and tests. The eight items agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: A (Table 1A, R-134a), E (49,582 and 22,486 t), F1 (phase-out steps to June
        2033, no simple retrofit), F2 (perchloroethylene as feedstock), G (GWP values), I (0.04, range
        0.001-0.2), N (74%, 7.2, 2.1 and 0.6 wt%), P4 (arrangement, conditions, and Table 1 read as an
        image), S (21,398 and 29,769 t in 2023), T (0.1 kg/t or less), W (1997, conversion). H recomputed.
        Unreachable: P1, P2, P3, P5, F3 and R (robots rule), U (damaged file). The recycle loop, the reactor
        conditions and the named plant using the selected route rest on P1, P2 and U.'
    open:
    - 'Unreachable sources: US 5,345,015 [P1] carries the parallel arrangement, recycle table and column
      conditions; US 5,395,998 [P2] the single-pass conversions and reaction limits; US 5,608,125 [P3]
      the liquid-phase route and by-product identity; US 5,744,659 [P5] the R-32 loop; the TCE date extension
      [F3] the December 2027 step and the exemption request; 40 CFR 98 Table A-1 [R] the reporting GWP
      (all robots rule); USITC Publication 4679 [U] the named plant on this route and US capacity (damaged
      file). Needed: a reading at the cited places, first [P1] and [U].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Selectivity of the parallel reactors with recycle, by-product identity and phase equilibria with
      HF.
    - Steam, power and refrigeration use, fluorinated gas losses and the HCl allocation, before an inventory.
    - The perchloroethylene route, needed for US production after 2033, and the hazard review.
---
# Hydrofluorocarbon refrigerants: R-134a from trichloroethylene and hydrogen fluoride

[Issue #1128](https://github.com/ChemE-as-Code/process-library/issues/1128) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

Discovery brief only. No process ID is reserved. Letters in square brackets point to the
[source register](#source-register). *Calculated* values are our arithmetic from the printed
inputs, **ASSUMED** values are our choices and **OPEN** means no usable source was found.

Names used here: R-134a is 1,1,1,2-tetrafluoroethane (HFC-134a), R-133a is
2-chloro-1,1,1-trifluoroethane (HCFC-133a), R-1122 is 2-chloro-1,1-difluoroethylene, R-32 is
difluoromethane, TCE is trichloroethylene and PCE is tetrachloroethylene.

## Product decision

**Functional unit: 1 t of R-134a, liquefied under pressure, in bulk storage at the plant gate.**
The grade is the refrigerant grade of AHRI 700-2016 [A, Table 1A, p. 8]: at most 0.5 wt% other
volatile impurities, 10 ppm water and 1 ppm acidity as HCl, by weight. The balance treats the
product as pure (**ASSUMED**). The current edition of the standard was not read, and the limit for
R-1122 in it is **OPEN**.

| | R-134a | R-32 |
| --- | --- | --- |
| US production in 2023 [E] | 49,582 t | 22,486 t |
| Named plant with its route | Yes, see [below](#evidence-of-scale) | **OPEN** |
| Open flow data for the recycle loop | Relative stream table for the whole loop [P1, Table 1] | Loop compositions only, no flow rates [P5, Table 5] |
| Use in the library | Refrigerant of [utility-chiller](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-chiller/DESIGN.md) | Only a component of the open R-410A estimate |
| GWP100, IPCC AR6 [G, p. 17] | 1,530 | 771 |
| Decision | **Selected** | Later variant |

**What speaks against R-134a:** the United States is ending TCE as its feedstock (next section), and its
GWP is twice that of R-32. The case is still the better first model because its plant and its
recycle loop are documented. R-32 is the natural second case. Its
stoichiometry is CH₂Cl₂ + 2 HF → CH₂F₂ + 2 HCl, with antimony in the liquid phase [P5].

HCFC-22 is a separate product and outside this brief, although
[tetrafluoroethylene-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/tetrafluoroethylene-1/DESIGN.md)
buys it (its D-003). Its chloroform feed is covered in the [chloromethanes brief](915-chloromethanes.md).

## Route decision

| Route | Evidence | Verdict |
| --- | --- | --- |
| **A. TCE + HF to R-133a, then R-134a**, gas phase, chromium catalyst | Named US plant [U, pp. I-9 to I-10]. A model of atmospheric data attributes 74% (60–85%) of world output in 2004–2019 to it [N, Results] | **Selected** |
| **B. PCE + Cl₂ + HF to CFC-113, then CFC-114a, then R-134a with hydrogen** | The other US feedstock [U, p. V-1; F2, p. 103563]. The same study infers losses of 7.2 wt% CFC-113 and 2.1 wt% CFC-114 per R-134a made this way in 2015–2019 [N, Results] | Later variant. Ozone-depleting intermediates and a hydrogen supply |
| **C. TCE to R-133a in the liquid phase**, then gas phase | Described as needing two plants with two technologies [P3, col. 2, ll. 8–15] | Not pursued |

Net equations of A and B:

```text
A   C₂HCl₃ + 4 HF → C₂H₂F₄ + 3 HCl
B   C₂Cl₄ + Cl₂ + 4 HF + 2 H₂ → C₂H₂F₄ + 6 HCl
```

**Route A has an end date in the United States.** R-134a makers may use 75% of their baseline TCE from
31 December 2027 (moved from 7 June 2027), 50% from June 2029 and 25% from June 2031. The use is
prohibited after 18 June 2033 [F1, § 751.305 and § 751.307; F3, pp. 4, 10 and 19]. EPA expects PCE-based or imported R-134a to fill the gap
and says TCE plants cannot simply be retrofitted [F1, p. 102597]. A US dataset built on route A
is therefore time-limited. The feedstock split in other countries is **OPEN**.

## Evidence of scale

| Plant | What is documented | What is missing |
| --- | --- | --- |
| Mexichem Fluor (now Orbia), St. Gabriel, Louisiana | R-134a producer [U, Table III-1]. Two gas-phase stages from TCE, R-133a recycle, R-134a separated by distillation, aqueous HCl sold or disposed of [U, p. I-10]. Orbia asked EPA in June 2026 for an exemption to keep using TCE there [F3, reference 10, p. 13] | Capacity and output: **OPEN** |
| Chemours, Corpus Christi, Texas | R-134a producer [U, Table III-1] | Feedstock withheld in [U]; capacity **OPEN** |
| Arkema, Calvert City, Kentucky | Made R-134a from 1997; by August 2025 converted to another product [W] | Capacity **OPEN** |

US capacity was 88,078 short tons in 2015, or 79,900 t/a (*calculated*), down from 114,363 short tons in 2013
[U, p. II-4]. National output in 2023 was 49,582 t [E]. Route A is thus
commercial, but no plant tonnage is public in the sources read.

**Proposed model capacity: 20 kt/a (ASSUMED).** It needs 16.7 kt/a HF, which is 91% of the 18.4 kt/a made
by [hydrogen-fluoride-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-fluoride-1/DESIGN.md) (its D-002).

## Boundary and operations

**In:** TCE, anhydrous HF, caustic, water, catalyst, air for regeneration, fuel, steam, power, refrigeration.
**Out:** R-134a, HCl, organic by-products to thermal oxidation, spent catalyst, vents, fluoride
effluent. **Outside:** making TCE, HF and caustic, HCl marketing, filling of small cylinders, use and end of life.

The two reactors stand in parallel, as in [P1, col. 2]: each has its own feed, and their product gases meet only at
the HCl column. The balance below takes its selectivity from a different reactor arrangement, which is **ASSUMED** to
transfer ([reaction data](#reaction-data)).

1. Vaporise TCE and HF and heat them against reactor gas.
2. **Reactor 1:** TCE to R-133a. Exothermic, about 30 kcal/mol [P2, col. 1, ll. 45–48].
3. **Reactor 2:** R-133a to R-134a. Endothermic [U, p. I-10] and limited by equilibrium. HCl in the
   feed suppresses it, so HCl must leave the loop first [P2, col. 1, ll. 57–64].
4. **HCl column** on the combined gas of both reactors. HCl leaves at the top.
5. **Product column.** Crude R-134a at the top, R-133a and HF as a side draw to reactor 2, HF
   with TCE at the bottom to reactor 1.
6. Destroy R-1122 over chromia with the HF present, at 150–250 °C [P4, p. 3, ll. 26–29]. It boils close to
   R-134a and forms an azeotrope with it [P2, col. 1, ll. 49–54].
7. Wash with water and caustic, dry and condense [P4, p. 2, ll. 53–56]. Final distillation removes light and heavy impurities.
8. Absorb HCl in water after removing HF and organics from it. The acid grade is **OPEN**.
9. Send vents and the organic purge to a thermal oxidiser with a scrubber. Precipitate fluoride from the effluent.
10. Regenerate the catalyst with air at 300–500 °C [P4, p. 3, ll. 1–4]. Consumption and disposal are **OPEN**.

The library's `hydrogen-chloride-1` burns hydrogen and chlorine, so it does not
take in this HCl. Its absorber design may be reused for step 8.

## Reaction data

| | Reactor 1 | Reactor 2 | Source |
| --- | --- | --- | --- |
| Temperature | 200–350 °C, example 250 °C | 300–380 °C, example 350 °C | [P1, col. 3, ll. 31–46] |
| Pressure | 0–6 kg/cm² gauge, example 4 | Same | [P1, col. 3, ll. 31–46] |
| HF per mole organic | 4–20, example 6 | 2–10, example 4 | [P1, col. 3, ll. 31–46] |
| Conversion per pass | TCE 98% at 250 °C, 97% selectivity | R-133a 30% at 360 °C, 97% to R-134a and 2% to R-1122 | [P2, col. 5, ll. 25–47], laboratory tubes |

Patent [P4] reverses the reactor order: the R-134a reactor first, TCE added between the two.
Its Table 1 (p. 4) compares both orders at 13.5 bar gauge, 366 °C and about 275 °C:

| Order | TCE converted | Selectivity to R-134a + R-133a | R-1122 in organics |
| --- | ---: | ---: | ---: |
| TCE reactor first | 99.5% | 91.4% | 933 ppm |
| **R-134a reactor first** | 97.8% | **95.8%** | 16 ppm |

These are test runs with a simulated recycle, not plant data. **Neither row is the arrangement proposed here.** In both, the
reactors are in series and the whole product gas of the first, with its HCl, passes through the second [P4, p. 3, ll. 35–53].
The proposed loop has them in parallel, so neither reactor receives the other's product gas directly, and the example of [P1] runs at a lower pressure. No source read gives a
loop selectivity for that arrangement. The balance uses the second row, and its transfer to the proposed
reactors is **ASSUMED**. The real value is **OPEN**; the first row serves as a less favourable case.

The first row does not agree with its own yields:
R-133a 16.7% plus R-134a 76.3% over 99.5% converted is 93.5% (*calculated*), not the printed 91.4%. The second row,
used in the balance, does agree: 93.7 / 97.8 = 95.8%.

### The recycle loop

[P1, cols. 5–6, Table 1] gives relative flows by weight, with the gas entering the HCl column as 100.
All results below are *calculated* from it.

| Quantity | Calculation | Result |
| --- | --- | ---: |
| R-133a recycle per tonne of R-134a | 44.0 / 8.8 | 5.0 t |
| HF recycle per tonne of R-134a | (7.5 + 26.1) / 8.8 | 3.8 t |
| R-134a made per R-133a fed to reactor 2 | (8.8 / 102.03) / (44.1 / 118.49) | 23% |

**The loop moves nearly 9 t of recycle per tonne of product.** It sets the size of
the columns and most likely the energy use.

The table does not close exactly. Fresh feed against HCl plus crude product (streams 11 and 12
against 16 and 18), leaving out the unidentified "others":

| | Mass | C | F | Cl |
| --- | ---: | ---: | ---: | ---: |
| In | 18.8 | 2.12 | 6.84 | 9.39 |
| Out | 18.5 | 2.23 | 7.13 | 8.70 |
| Out / in | 98% | 105% | 104% | 93% |

Flows are printed to one decimal and the HCl is about 0.7 low against the chlorine released. The table
is good enough to size recycles, but not to set a yield. The selectivity below is taken from [P4] and its transfer to this loop is **ASSUMED**.

## Screening balance per tonne of R-134a

Atomic masses from the `chemicals` package [C]: C 12.0107, H 1.00794, F 18.9984, Cl 35.453.
Molar masses: TCE 131.388, HF 20.006, R-134a 102.031, R-133a 118.485, HCl 36.461, HFC-125
120.021, HFC-143a 84.040.

Basis:

- **Selectivity 95.81%** of converted TCE: by-products 4.1 of 97.8 converted in the reverse-order series run of [P4, Table 1].
  Its transfer to the parallel reactors proposed here is **ASSUMED**, not measured.
  Unconverted TCE and R-133a return without other loss (**ASSUMED**).
- **By-products:** equal moles of HFC-125 and HFC-143a (**ASSUMED**). Both are named, without a split, as most of the
  minor products of a TCE run [P3, col. 4, ll. 15–16]. The pair forms by 2 C₂HCl₃ + 8 HF → C₂HF₅ + C₂H₃F₃ + 6 HCl.
- **R-133a lost:** 6 kg, the 0.6 wt% (0.4–0.9) inferred from atmospheric data [N, Results].
- **R-134a lost** from vents and leaks: 5 kg, 0.5% (**ASSUMED**).
- **HF lost** to the washes: 1% of the HF fed (**ASSUMED**).

| Step | Calculation | kmol |
| --- | --- | ---: |
| R-134a made | (1,000 + 5) / 102.031 | 9.850 |
| R-133a lost | 6 / 118.485 | 0.051 |
| TCE consumed | (9.850 + 0.051) / 0.9581 | 10.334 |
| TCE to by-products | 10.334 − 9.901 | 0.433 |
| HF reacted | 4 × (9.850 + 0.433) + 3 × 0.051 | 41.284 |
| HF fed | 41.284 / 0.99 | 41.701 |
| HCl made | 3 × (9.850 + 0.433) + 2 × 0.051 | 30.950 |

| Flow, kg | Mass | C | H | F | Cl |
| --- | ---: | ---: | ---: | ---: | ---: |
| **TCE in** | 1,357.7 | 248.2 | 10.4 | – | 1,099.1 |
| **HF in** | 834.3 | – | 42.0 | 792.3 | – |
| **Sum in** | **2,192.0** | **248.2** | **52.4** | **792.3** | **1,099.1** |
| R-134a, product | 1,000.0 | 235.4 | 19.8 | 744.8 | – |
| R-134a, lost | 5.0 | 1.2 | 0.1 | 3.7 | – |
| R-133a, lost | 6.0 | 1.2 | 0.1 | 2.9 | 1.8 |
| HFC-125 | 26.0 | 5.2 | 0.2 | 20.6 | – |
| HFC-143a | 18.2 | 5.2 | 0.7 | 12.3 | – |
| HCl, 100% basis | 1,128.5 | – | 31.2 | – | 1,097.3 |
| HF to washes | 8.3 | – | 0.4 | 7.9 | – |
| **Sum out** | **2,192.0** | **248.2** | **52.5** | **792.2** | **1,099.1** |
| **Residual, in − out** | 0.0 | 0.0 | −0.1 | 0.1 | 0.0 |

The residuals are rounding. The balance closes by construction because it
follows the equations, so closure does not confirm the assumed selectivity or the losses.

- Without any loss the reaction needs 1,287.7 kg TCE and 784.3 kg HF and gives 1,072.1 kg HCl.
- **The plant makes more HCl than R-134a.**
- **Sensitivity to the assumed selectivity.** With the 91.4% of the TCE-first series run and the same losses, the figures become 1,423 kg TCE, 875 kg HF,
  1,183 kg HCl and 95 kg by-products. With the 93.5% from the yields of that run they are 1,392, 855, 1,157 and 71 kg.
- Neutralising 8.3 kg HF takes 16.7 kg NaOH. Caustic for HCl left in the crude product is **OPEN**.

## Losses of fluorinated gases

GWP100 values are from IPCC AR6 [G, p. 17]. Results are *calculated*, per tonne of R-134a.

| Case | Loss | t CO₂-eq |
| --- | --- | ---: |
| Balance above: product loss | 5 kg R-134a × 1,530, amount **ASSUMED** | 7.7 |
| Balance above: intermediate loss | 6 kg R-133a × 388, amount from [N] | 2.3 |
| IPCC default without abatement, all taken as R-134a (**ASSUMED**) | 40 kg × 1,530 | 61 |
| IPCC range, same assumption | 1 to 200 kg × 1,530 | 1.5 to 306 |
| All by-products vented instead of destroyed, split as above | 26.0 kg × 3,740 + 18.2 kg × 5,810 | 203 |

- The IPCC factor is 0.04 kg fluorinated gas per kg product, with a range of 0.001 to 0.2. It covers vents, leaks and
  container heels for any fluorochemical without its own factor [I, pp. 3.27–3.28]. It comes from many kinds of plant, not from R-134a alone.
- **Site evidence, not a loss rate.** St. Gabriel reported 21,398 t CO₂-eq of HFCs in 2023 [S], as one total for the facility without
  a split by compound. It therefore sets neither a lower nor an upper limit on the R-134a loss.
- **Conditional R-134a-equivalent scenario.** *If* the whole total were R-134a (**ASSUMED**), at the reporting GWP of 1,430 [R]
  (its use in the database is **ASSUMED**), it would be 15.0 t. *If* the site also made 20 kt in that year (**ASSUMED**, our model capacity, not
  its output), that would equal 0.07% of output; with the national 49,582 t as output, 0.03%. Other HFCs in the total would lower the R-134a mass, and a
  smaller output would raise the rate. Neither figure is used in the balance.
- **HFC-23** may form at 0.1 kg/t or less [T, p. 39]. At a GWP of 14,600 that is up to 1.5 t CO₂-eq if vented. It is not in the balance.
- Destruction efficiency, container heels and the by-product split are **OPEN**. They decide the climate result.

## Energy

No source read gives the steam or power use of an R-134a plant: **OPEN**. Two checks show the likely size.

**1. Refrigeration of the HCl column.** The patent prefers 4–6 kg/cm² gauge, a top temperature of −52 to −43 °C and a
reflux ratio of 14–20 [P1, col. 3, ll. 58–64]. Pure HCl condenses at −51.6 °C and −42.9 °C at these pressures, with latent heats of
403.6 and 391.2 kJ/kg [H]. The HCl product leaves as vapour, so only the reflux is condensed (**ASSUMED**).

| | Lowest case | Highest case |
| --- | ---: | ---: |
| Pressure, reflux ratio | 6 kg/cm², 14 | 4 kg/cm², 20 |
| Cooling = ratio × 1,128.5 kg × latent heat / 3.6 × 10⁶ | 1.72 MWh | 2.53 MWh |
| Ideal COP, heat rejected at 35 °C (**ASSUMED**) | 2.96 | 2.56 |
| Ideal power | 0.58 MWh | 0.99 MWh |
| Power at half the ideal COP (**ASSUMED**) | 1.2 MWh | 2.0 MWh |

A higher column pressure would condense HCl at a warmer level and lower this demand. The patent's range is therefore not a design choice.

**2. Fuel at a real site.** St. Gabriel reported 29,769 t CO₂ from stationary combustion in 2023 [S]. *If* all
of it served R-134a and the site made the whole national output of 49,582 t (both **ASSUMED**), this would be 0.60 t CO₂ per tonne of R-134a.
A smaller output would raise the figure and fuel for other products would lower it, so it is not a limit either.

## Library fit

- **HF:** `hydrogen-fluoride-1` supplies the anhydrous grade. **TCE:** the [trichloroethylene brief](912-trichloroethylene.md) proposes
  a route but no process exists, so the feed starts as a gap or the open estimate.
- **Open Tier-0 activity `r134a-from-ethylene-chlorine-hf`** (`lci/open/chemicals-tier0.yaml`), used for the
  refrigerant make-up of `utility-chiller`. This brief does not edit it.

| Point in the estimate | Finding of this brief |
| --- | --- |
| Route by TCE and R-133a | **Confirmed** for a named plant |
| HF 0.784 kg/kg, no loss | 0.834 kg/kg here, 6% more, with the **ASSUMED** selectivity |
| TCE at stoichiometry, 1.288 kg/kg inside the estimate | 1.358 kg/kg here, 5% more, with the **ASSUMED** selectivity |
| No fluorinated gas emitted | **Largest gap.** The losses in the balance add 10 kg CO₂-eq/kg. The R-32 estimate in the library does count a 0.5% loss |
| Electricity 0.5 kWh/kg, ASSUMED | Probably low: the HCl column alone needs 0.58 kWh/kg even with ideal refrigeration at the patent's pressures |
| Steam heat 2.0 kWh/kg, ASSUMED | Not confirmed |
| All burden on R-134a, none on HCl | Depends on the allocation below |

- **Effect on `utility-chiller`:** small. Its make-up is 1.7266 g per MWh of cold, so 10 kg CO₂-eq/kg adds 17 g, while the
  leak itself counts 2.64 kg CO₂-eq (1.7266 g × 1,530).
- **Allocation of HCl: OPEN.** The [system model](../system-model.md#2-multi-functionality) asks for the price ratio first: economic allocation above
  5, mass allocation otherwise. By mass, R-134a would carry 1,000 / 2,128.5 = 47% of the shared burden, less than half of what
  the estimate charges now. Prices for both on a 100% basis are needed. If the HCl is neutralised, it is
  a waste and R-134a carries everything.
- **Safety: not assessed.** HF, TCE, R-1122 and HCl all need a hazard review before any design.

## Recommendation and missing evidence

**Keep P3 and take R-134a by route A as the first case.** The route is proven at a named plant, and the feeds, HCl and recycles
can be estimated from open sources. Energy, abatement and plant output are missing, so an inventory made now would stay
a screening estimate. Start with a block flow diagram of the loop at 20 kt/a. Add route B before using the dataset for US production after 2033.

Still **OPEN**, most important first:

1. Fluorinated gas losses of an R-134a plant by compound, and the destruction efficiency of its oxidiser.
2. Steam, power and refrigeration use, with the real pressure of the HCl column.
3. Selectivity of the proposed parallel reactors with recycle, and the identity and amount of the organic by-products.
4. Output and capacity of any one plant, and the feedstock split outside the United States.
5. Fate, grade and price of the HCl, for the allocation.
6. Phase equilibria of HF with R-134a, R-133a and TCE. They fix the recycle and the HF left in the product.
7. Catalyst life, chromium in the spent catalyst, and fluoride sludge.
8. HF and TCE purity limits for the reactors.
9. For the R-32 variant: a named plant with its route, and a flow balance with recycle of chlorofluoromethane.

## Source register

All links were opened on 2026-12-30. Only facts are used, in our own words.

| Key | Source and place used | Reuse terms |
| --- | --- | --- |
| [A] | [AHRI Standard 700-2016](https://web.archive.org/web/2020id_/http://www.ahrinet.org/App_Content/ahri/files/STANDARDS/AHRI/AHRI_Standard_700-2016.pdf), archived copy, Table 1A, p. 8, column R-134a | Copyright AHRI, no open licence. Facts only |
| [C] | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `elements.periodic_table` | MIT |
| [E] | [US EPA, Expanded HFC Data, reporting year 2023](https://19january2025snapshot.epa.gov/climate-hfcs-reduction/hfc-data-hub/expanded-hfc-data), table "2023 HFC Production", column "Reported Production (MT)" | US government data |
| [F1] | [US EPA, TCE rule, 89 FR 102568](https://www.govinfo.gov/content/pkg/FR-2024-12-17/pdf/2024-29274.pdf), 17 December 2024, pp. 102596–102597, §§ 751.305 and 751.307 | US government work |
| [F2] | [US EPA, PCE rule, 89 FR 103560](https://www.govinfo.gov/content/pkg/FR-2024-12-18/pdf/2024-30117.pdf), 18 December 2024, p. 103563 | US government work |
| [F3] | [US EPA, TCE compliance date extensions](https://public-inspection.federalregister.gov/2026-26112.pdf), FR Doc. 2026-26112, pre-publication copy, pp. 4, 10, 13 and 19 | US government work |
| [G] | [IPCC AR6 WG I, Chapter 7 Supplementary Material](https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter07_SM.pdf), metrics table, p. 17, GWP-100 | Copyright IPCC. Facts only |
| [H] | [CoolProp 8.2.0](http://www.coolprop.org/), fluid HydrogenChloride: dew temperature and latent heat at 4.936 and 6.897 bar absolute. Equation of state of Thol et al., J. Chem. Eng. Data 2018, as the package names it; not read here | MIT (software) |
| [I] | [IPCC 2019 Refinement, Volume 3, Chapter 3](https://web.archive.org/web/2022id_/https://www.ipcc-nggip.iges.or.jp/public/2019rf/pdf/3_Volume3/19R_V3_Ch03_Chemical_Industry.pdf), archived copy, section 3.10.2.2 and Table 3.28a, pp. 3.27–3.28 | Copyright IPCC. Facts only |
| [N] | S. Bourguet and M. Lickley, [Bayesian modeling of HFC production pipeline](https://www.nature.com/articles/s41467-024-55250-6), Nature Communications 15, 10883 (2024), Results | CC BY 4.0 |
| [P1] | [US 5,345,015](https://patentimages.storage.googleapis.com/pdfs/US5345015.pdf), 1994, col. 2 (reactor and column arrangement), cols. 3–4 (conditions), cols. 5–6 (Example 1, Table 1) | Patent text, no reuse licence assumed. Facts only |
| [P2] | [US 5,395,998](https://patentimages.storage.googleapis.com/pdfs/US5395998.pdf), Daikin, 1995, cols. 1 and 5 (Examples 2 and 3) | As [P1] |
| [P3] | [US 5,608,125](https://patentimages.storage.googleapis.com/pdfs/US5608125.pdf), 1997, cols. 2 and 4 (Example 2) | As [P1] |
| [P4] | [EP 0 449 617 A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP0449617NWA2/document.pdf), Imperial Chemical Industries, 1991, pp. 2–3 (reactor sequence, Example 1) and Table 1, p. 4 | As [P1] |
| [P5] | [US 5,744,659](https://patentimages.storage.googleapis.com/pdfs/US5744659.pdf), Daikin, 1998, Example 5 and Table 5 | As [P1] |
| [R] | [40 CFR Part 98, Table A-1 to Subpart A](https://www.ecfr.gov/on/2024-12-01/title-40/part-98), text in force on 1 December 2024, HFC-134a | US government work |
| [S] | [US EPA Envirofacts, greenhouse gas emissions by facility and subpart](https://data.epa.gov/efservice/PUB_FACTS_SUBP_GHG_EMISSION/FACILITY_ID/1006675/JSON), facility 1006675 (Mexichem Fluor Inc., St. Gabriel), 2023, subparts C and L. HFCs are one aggregate figure | US government data |
| [T] | [TEAP, September 2026, Volume 3](https://ozone.unep.org/system/files/documents/TEAP-reponse-to-decision-XXXVII-2.pdf), printed p. 39 | Copyright UNEP. Facts only |
| [U] | [US International Trade Commission, Publication 4679](https://web.archive.org/web/2020id_/https://www.usitc.gov/publications/701_731/pub4679.pdf), 1,1,1,2-Tetrafluoroethane (R-134a) from China, final, archived copy, pp. I-9 to I-10, p. II-4, Table III-1, p. V-1 | US government work |
| [W] | [WEKU, Arkema plant in Calvert City](https://www.weku.org/the-commonwealth/2025-08-26/arkema-cuts-ribbon-on-retrofitted-chemical-production-facility-in-calvert-city), 26 August 2025 | Copyright of the broadcaster. Facts only |

Pointers only, not read and not used for any value:
[Ullmann's, Fluorine Compounds, Organic](https://doi.org/10.1002/14356007.a11_349.pub3), the Kirk-Othmer chapter of
[#1343](https://github.com/ChemE-as-Code/process-library/issues/1343), and the life cycle inventory
["From mine to refrigeration"](https://iifiir.org/en/fridoc/from-mine-to-refrigeration-a-life-cycle-inventory-analysis-of-the-121385) of R-134a production, which may answer open points 1 and 2.
ProBas was not opened.
