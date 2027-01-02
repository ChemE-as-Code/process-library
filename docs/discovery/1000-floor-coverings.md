---
stage: design-brief/v1
issue: 1000
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: web converting and coating
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1000-floor-coverings.md
    issue: 1000
    author: codex
  sha256: 24e6917257047d567bc8ed9ced0c1293e1340fff4f5fd897c7ac55d9fbd3b2c8
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and gate sets one functional unit as 1 m2 of inspected sheet in a packed roll,
          3.00 kg/m2, equal to 333 1/3 m2 per tonne. Site nameplate stays OPEN.
      feeds:
        state: present
        evidence: Product and gate lists purchased oils, rosin, wood flour, mineral filler, pigments,
          jute and lacquer; Recipe and reconciliation gives the fresh charges per m2, e.g. linseed oil
          0.4767 + 0.0980 kg/m2.
      product_grade_state:
        state: present
        evidence: Product and gate selects Forbo Marmoleum Sheet 2.5 mm, counted as finished, trimmed,
          inspected covering in a packed roll at dispatch, packaging tare excluded.
      route:
        state: present
        evidence: Industrial evidence and selection picks calendered linoleum on jute and defers both
          PVC sheet routes, so one sequence (oil oxidation, compounding, calendering, 14-day curing, finishing)
          is chosen.
      boundary:
        state: present
        evidence: Product and gate splits In, Inside, Out and Outside; PVC manufacture (pvc-1), weaving,
          coating manufacture, laying and end of life are outside, internal returns are metered separately.
      assumptions:
        state: present
        evidence: 'Marked: the retained-mass recipe from the declaration, cooling and packing arrangements,
          the 14-day tower residence with a four-week sensitivity, and the assumption that the internal
          return comes from the declared 0.364 kg/m2 of waste.'
      comparison:
        state: present
        evidence: Recipe and reconciliation sets the assumed retained recipe against the declaration's
          own fresh charges (binder 0.9158 against 0.90 kg/m2, flour plus limestone 1.3741 against 1.41)
          and the curing time against the 2-4 weeks of the factory visit.
      target:
        state: absent
        evidence: Read the whole file. Open points lists four data tasks (grade, waste return, submetering,
          permit) and no section names a next output such as a BFD, a stream table or a campaign record.
    consistency:
      confirmed: true
      evidence: 'Recomputed: 3,000 g/m2 = 3.00 kg/m2 and 1,000/3 = 333 1/3 m2/t; every recipe row (0.03p
        kg/m2) and its zero residual; the fresh charge sums 0.9158 and 1.3741; Table 5 adding to 0.6112
        against the declared 0.610; layers 2.110+0.610+0.240+0.035 = 2.995; product plus waste 3.364 and
        the 10.82% waste share; the -0.369 kg/m2 (-123 kg/t) residual on both the listed and the gate
        balance including the 0.0172 kg/m2 remainder; packaging 0.0799 kg/m2; and the utilities 7.33/3.6
        = 2.04 kWh/m2 = 679 kWh/t and 13.55 MJ/m2 = 4,517 MJ/t. All agree. The input-output residual of
        -0.369 kg/m2, about 12% of the product, does not close, but the brief states it as such and assigns
        it to Open points rather than hiding it, so the eight items do not contradict each other.'
    sources:
      confirmed: false
      evidence: 'Confirmed: A (EPD) gives the 3,000 g/m2 mass, the composition shares, every fresh charge
        in its Tables 4-7, the 2.110/0.610/0.240/0.035 kg/m2 layers, 0.364 kg/m2 waste, 7.33 and 13.55
        MJ/m2, the packaging masses, about 14 days of curing and the reuse of trimmings and rejects. C
        names Assendelft as a linoleum factory. D gives 30 million m2/year for the heterogeneous-only
        Serbian plant, and 114 million m2/year with four heterogeneous lines, one homogeneous and one
        modular line at Otradny. Unreachable: B (HTTP 403) and E (robots.txt excludes the page). The Ullmann
        chapter is a pointer and carries no claim.'
    open:
    - 'Sources not reachable: B, the 2006 factory visit (HTTP 403), carries the annual output range that
      demonstrates the selected route''s scale and the 2-4 week curing range behind the sensitivity case;
      E, the OSHA wood dust page (excluded by robots.txt), carries the 15 and 5 mg/m3 dust limits. Needed:
      a person''s reading of both, or another citable source for the linoleum output and curing range.'
    deferred:
    - Allocating the declared electricity and gas between oxidiser, curing rooms and finishing needs submetered
      plant data.
    - Stack VOC, plasticiser and effluent limits wait on the site permit and a dust assessment.
    - Explaining the -0.369 kg/m2 residual needs a campaign trial over the tower residence time, which
      is plant work, not brief work.
---
# Floor coverings — 2.5 mm linoleum sheet

**Keep P3.** Commercial production is documented. The missing evidence for a
process model is a matched line balance, particularly the return of production
scrap and the heat required during extended curing.

## Industrial evidence and selection

| Route | Plant and evidence year | Demonstrated scale and capacity | Decision |
| --- | --- | --- | --- |
| Calendered linoleum on jute | Forbo, Krommenie/Assendelft, Netherlands, 2006 [B, C] | Reported annual output in the tens of millions of m². Exact nameplate and grade split OPEN. | Select for the documented sequence from oil oxidation through roll winding and the matching product family in A. |
| Heterogeneous PVC sheet | Tarkett, Backa Palanka, Serbia, 2021–22 catalogue [D] | 30 million m²/year at a heterogeneous-only plant. | Defer pending a coating line balance. |
| Homogeneous PVC flooring | Tarkett, Otradny, Russia, same catalogue [D] | One commercial homogeneous line. Site maximum 114 million m²/year includes four heterogeneous lines and modular products. | Separate capacity OPEN. Defer until a grade and its milling or pressing sequence can be tied to that line. |

These dates identify evidence years. Use site figures only for plant scale.

## Product and gate

Use **Forbo Marmoleum Sheet, 2.5 mm**, on the historical declaration basis
[A]. One functional unit is 1 m² of inspected, finished covering in a packed
roll at dispatch. Net mass is 3,000 g/m² × 0.001 kg/g = 3.00 kg/m².
The equivalent tonne basis is 1,000 / 3 = 333⅓ m² per tonne of covering.
Exclude packaging tare from both denominators.

- **In** — Purchased oil and resin ingredients, wood flour, mineral filler,
  pigments, woven jute and lacquer [A], plus air, utilities and packing
  supplies. Meter internal returns separately.
- **Inside** — Heat and oxidise the oil, compound the binder with powders,
  calender onto jute and cure in drying towers [A, B]. Use about **14 days**
  to reach the required hardness [A, p. 6] because A covers the selected
  sheet. This matches the low end of the **2–4 weeks** reported in the
  2006 factory visit [B]. Use four weeks to test tower capacity sensitivity.
  Apply the finish, inspect, trim edges, cut to length and wind rolls.
  Reuse trimmings and rejects [A, pp. 5–7]. Cooling and packing arrangements
  are ASSUMED. No plastisol spreading, PVC gelling oven or embossing
  step is specified for
  this case.
- **Out** — Packed rolls, any unrecovered waste, exhaust
  from oxidation, curing and finishing, collected dust and any cleaning
  effluent. Record packaging separately on both sides.
- **Outside** — Oil extraction, rosin recovery, filler and plasticiser
  production, PVC manufacture (`pvc-1`), weaving, manufacture of coatings
  and packaging, distribution, laying, maintenance and end of life.

## Recipe and reconciliation

Use A's rounded product shares as an **ASSUMED retained-mass recipe** for
this thickness. Group by operation. For a share of p percent, the retained
mass is 0.03p kg/m² or 10p kg/t.

| Retained group | Share calculation (%) | kg/m² | kg/t |
| --- | ---: | ---: | ---: |
| Binder (linseed oil + tall oil + gum rosin) | 19 + 9 + 2 | 0.90 | 300 |
| Wood flour + calcium carbonate | 24 + 23 | 1.41 | 470 |
| Titanium dioxide + other colourants | 2 + 1 | 0.09 | 30 |
| Jute + lacquer | 8 + 1 | 0.27 | 90 |
| Internally reused covering | 11 | 0.33 | 110 |

Composition residual = 3.00 − (0.90 + 1.41 + 0.09 + 0.27 + 0.33)
= **0 kg/m²**, or 1,000 − (300 + 470 + 30 + 90 + 110) = **0 kg/t**.
The 11% internal share describes retained material. It does not measure
edge trim or fresh makeup. A (pp. 5–7) identifies internal regrind and
documents reuse of both trimmings and rejected sheet.

### Production balance for 2.5 mm sheet

Use A's declared fresh charges for makeup (PDF pp. 32–33, Tables 4–5).
The following comparison with the assumed retained recipe uses kg/m².

| Group | Fresh charges in surface and intermediate layers | Fresh total | Assumed retained |
| --- | --- | ---: | ---: |
| Binder | Linseed oil (0.4767 + 0.0980) + tall oil (0.2370 + 0.0384) + gum rosin 0.0657 | 0.9158 | 0.90 |
| Wood flour + calcium carbonate | Wood flour 0.7093 + limestone (0.5368 + 0.1280) | 1.3741 | 1.41 |

Table 5 starts on PDF p. 32 and ends on p. 33. Its last row, 0.3468 kg/m²
of linoleum for recycling, is already included in the declared 0.610 kg/m²
intermediate layer. The recipe sums to 0.1280 + 0.0980 + 0.0384 + 0.3468
= 0.6112 kg/m². Use the declared layer total for the balance.

A (PDF p. 33, Tables 6–8) gives the following masses per m².

- Surface, intermediate and jute layers plus wet lacquer total
  2.110 + 0.610 + 0.240 + 0.035 = **2.995 kg/m²**. The lacquer includes
  0.021 kg/m² water and 0.014 kg/m² dispersion.
- Product plus waste total 3.000 + 0.364 = **3.364 kg/m²**.
- The listed input minus output residual is **−0.369 kg/m²** (−123 kg/t).
  Waste represents 0.364 / 3.364 = **10.82%** of listed output.
  The edge trim fraction alone remains unknown.

**Gate balance.** Assume the internal return comes from the declared
0.364 kg/m² of waste. Cancel it on both sides.

- Fresh inputs = 2.995 − 0.3468 ≈ **2.648 kg/m²**.
- Outputs = 3.000 + (0.364 − 0.3468) ≈ **3.017 kg/m²**.
- Residual = 2.648 − 3.017 = **−0.369 kg/m²**.

The remaining 0.0172 kg/m² of waste depends on that assumption.
Check oxygen uptake, moisture and volatile losses, external waste and
inventory changes before assigning the residual.

Table 9 lists 0.0568 kg/m² of corrugated board boxes and 0.0231 kg/m² of
kraftliner paper for both thicknesses. Record **0.0799 kg/m²** separately
as packaging input and outgoing tare.

## Utilities and release limits

A (PDF p. 33, Table 8) reports identical production utilities per m² for
2.0 and 2.5 mm sheet using 2016 foreground data. For 2.5 mm sheet, multiply
unrounded area intensities by 1,000 / 3 m²/t.

| Utility | Per m² | Per tonne of finished sheet |
| --- | ---: | ---: |
| Electricity | 7.33 MJ/m² ÷ 3.6 MJ/kWh ≈ 2.04 kWh/m² | ≈ 679 kWh/t |
| Heat from natural gas | 13.55 MJ/m² | ≈ 4,517 MJ/t |

Only the split among the oxidiser, curing rooms and other operations
remains **OPEN** for these utilities.

Site limits for stack VOCs, plasticiser releases and effluent are **OPEN**.
A lists no separate plasticiser charge. This supplies no zero-emission
claim. For wood flour handling, OSHA's US nuisance-dust comparison limits
[E] are 15 mg/m³ total and 5 mg/m³ respirable as eight-hour averages.
These occupational values have no standing as Dutch stack or workplace
limits. No release factors are inferred.

## Open points

1. Confirm current grade specification, line capacity, operating hours and
   the applicability of the historical recipe at Assendelft.
2. Confirm how much declared waste returns as regrind. Track trim,
   rejects, external waste, oxygen uptake, drying losses and inventory
   changes over a campaign spanning the tower residence time to explain
   the −0.369 kg/m² residual.
3. Use submetered electricity, fuel, steam and condensate data to allocate
   the declared totals among the oxidiser, curing rooms and other operations.
4. Obtain the site permit, coating safety data and dust assessment. Check
   exhaust and wastewater limits, averaging periods and monitoring points.

## Source register and reuse

- **A** — [Forbo, Marmoleum Sheet EPD, issued 5 January 2018](https://forbo.blob.core.windows.net/forbodocuments/809324/Marmoleum%20Sheet%202%20%26%202.5%20mm-EPD.pdf#page=5).
  The bound LCA report dates from November 2017. See pp. 5–7 for operations and PDF pp. 32–33 for layer recipes, production and packaging (Tables 4–9).
- **B** — [MT/Sprout, Made in holland – Forbo, 9 February 2006](https://mtsprout.nl/leiderschap/management/made-in-holland-forbo).
  Factory visit, output range and operations.
- **C** — [Forbo, Assendelft factory](https://www.forbo.com/flooring/en-uk/about-us/organisation/assendelft/p4k6fx).
  Dutch linoleum site identity.
- **D** — [Tarkett, Russian PVC catalogue 2021–22, pp. 16–17](https://media.tarkett-image.com/docs/BR_RU_Tarkett_vinyl.pdf#page=10).
  Site capacity and line counts.
- **E** — [US OSHA, Wood Dust eTool](https://www.osha.gov/etools/woodworking/production/wood-dust).
  Federal agency guidance, exposure limits only.

Treat A–D as copyrighted with no redistribution licence assumed. Only
individual facts inform the calculations and original descriptions here.
For E use only US government factual guidance, excluding third-party works.
[Ullmann, Floor Coverings](https://doi.org/10.1002/14356007.a11_263.pub2)
is a discovery pointer only. No values or content taken from it.
