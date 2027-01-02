---
stage: design-brief/v1
issue: 1053
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
family_note: ''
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
    document: 1053-iron-compounds.md
    issue: 1053
    author: codex
  sha256: 71cf81ccf54ee71d346845bd1a52a10fc2b7a711dfaa2bdac1429c87b0e71fc1
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Grade and boundary sets the functional unit at 1 t of damp copperas crystals in bulk
          at the plant gate. The 165 t/day rating of the Travancore plant is context, not a design rate.
      feeds:
        state: present
        evidence: Grade and boundary, purchased row, names acidic titanium sulfate liquor with dissolved
          ferrous sulfate from the host plant, wash and cooling water, and power. The liquor assay is
          unknown and the balance carries R, V and W as symbols.
      product_grade_state:
        state: present
        evidence: Grade and boundary gives light green damp FeSO4·7H2O, moisture below 10% and assay above
          90%, read provisionally as heptahydrate. The balance uses 8.5% moisture.
      route:
        state: present
        evidence: Why this product selects vacuum crystallisation of copperas from sulfate-route titanium
          dioxide liquor over roasting, Laux oxide, ferric sulfate, ferric chloride and carbonyl iron.
      boundary:
        state: present
        evidence: The boundary table holds vacuum cooling, thickening, centrifuging, water wash and bulk
          loadout inside. Digestion, clarification, hydrolysis, liquor treatment, drying, bagging and
          transport are outside.
      assumptions:
        state: present
        evidence: Mass balance per tonne marks as ASSUMED an ideal wash, full condensation and return
          of all titanium, acid and unrecovered salt to the host. It also takes wash water of at least
          85 kg/t.
      comparison:
        state: present
        evidence: Energy, water and wastes sets the library activity's 0.0972 kWh/kg of gas heat against
          LVIC-S Table 7.18 at 0.1 to 0.6 GJ/t. The library value is the midpoint of that same table,
          so this is a traceability check and not an independent benchmark.
      target:
        state: present
        evidence: 'Before building the process, step 3, asks to close the vacuum and condenser balance
          from measured temperatures, evaporation and utility meters. Thin: steps 1 and 2 are data requests.'
    consistency:
      confirmed: true
      evidence: 'Product, route, boundary and balance agree. Recomputed: 54.64% anhydrous equivalent in
        the pure hydrate, 915 kg crystals with 415 kg bound water and 500 kg FeSO4, zero overall residual
        for any R, V and W, and 0.35 GJ/t = 97.2 kWh/t. The copperas activity, the 278.006 hydrate mass
        and the 20 kt/year in ferric-chloride-1 D-001 match the local files.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] 165 t/day, bulk sale, moisture and assay limits. [2] process steps, liquor
        returns, Table 7.18 energy and water, Table 7.26 total of 332,000 t/year, Table 7.33 at 12,000
        t/year. [3] expansion of over 5,000 t/year and the Laux process. [5] checked in the local files.
        Unreachable: [4] BASF page, HTTP 404, which alone carries carbonyl iron powder production since
        1924. No figure mismatched. The site menu of [1] still lists copperas under upcoming products
        although the page text reports a commissioned plant.'
    open:
    - 'Source [4] (BASF, HTTP 404) could not be read. It is the only support for commercial carbonyl iron
      powder production at Ludwigshafen since 1924, a rejected route. Needed: a reachable source for the
      date, or removal of the claim.'
    deferred:
    - Host liquor assay, hydrate solubility and the iron removal limit before hydrolysis are needed for
      sizing and for replacing R, V and W.
    - Crystalliser cooling duty, electricity and the energy split with the host titanium dioxide plant
      belong to the utility balance.
---
# Iron compounds: bulk copperas

[Issue #1053](https://github.com/ChemE-as-Code/process-library/issues/1053) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recover damp ferrous sulfate heptahydrate from sulfate-route titanium dioxide liquor.**
Travancore Titanium Products (TTPL) reports commissioning a vacuum crystallisation plant
rated at 165 t/day and offers bulk crystals for water treatment [1]. Actual output is **OPEN**.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our
choices, *calculated* marks arithmetic and **OPEN** marks missing evidence. Tonnes are metric.

## Why this product

Capacities below describe the cited installations or surveys. They do not establish current output.

| Candidate and route | Evidence of scale | Open engineering evidence and decision |
| --- | --- | --- |
| Copperas by vacuum crystallisation | TTPL, 165 t/day [1] | Selected. One producer ties feed, separation and bulk specification together. [2] adds utilities and liquor returns. |
| Red iron oxide by roasting copperas | Czech pigment plant, 12,000 t/year capacity [2, Table 7.33], red share **OPEN** | [2, §7.5.6] covers dehydration, calcination and overall energy. A red grade tied to these conditions is **OPEN**. |
| Laux iron oxide | Krefeld-Uerdingen expanded black pigment capacity by over 5,000 t/year [3] | Commercial evidence, but no material or utility balance in [3]. |
| Ferric sulfate from copperas | Four European solution sites totalling 332,000 t/year [2, Table 7.26] | [2, §7.5.4.2] describes alternative oxidation routes. Capacity split by oxidant is **OPEN**. |
| Iron(III) chloride by chlorination | Shuaiba, 20 kt/year on the basis reported in [5, ferric chloride D-001] | Existing scrap dissolution and chlorination design includes the 40 wt% solution. |
| Iron carbonyl through to powder | Commercial powder production at Ludwigshafen since 1924 [4], throughput **OPEN** | Historical product evidence. Sponge feed and CO recycle already scoped in #1598 [5]. |

## Library links and overlap

- `titanium-dioxide-1` models the chloride route. Its DESIGN.md lists sulfate digestion and copperas
  crystallisation among the deferred operations. This brief isolates the separation and returns
  titanium to the host. A future sulfate model must count this step once.
- [Pickling acid regeneration](1599-pickling-acid-regeneration.md) defers FeSO4·7H2O
  crystallisation here. Sulfuric pickle liquor is a possible second feed. Its acid recycle and
  impurities need separate data. The TTPL rating applies only to titanium liquor.
- `ferric-chloride-1` makes the chloride solution above.
  [Hexacyanoferrates](1446-hexacyanoferrates.md) proposes iron(II) chloride feed to make
  sodium ferrocyanide decahydrate. [Iron pentacarbonyl](1598-iron-pentacarbonyl.md)
  takes the volatile intermediate through to metal powder.
- In `lci/open/inorganics-gases-fertilisers.yaml` [5],
  `ferrous-sulfate-heptahydrate-copperas-processing` charges heat only, with upstream liquor
  cut off. It lacks a grade, crystal balance and mother liquor return.
  `iron-oxide-pigment-red-from-copperas` consumes this salt downstream. Stop before roasting.

## Grade and boundary

**Functional unit: 1 t of light green damp crystals in bulk at the plant gate.**
TTPL specifies moisture below 10% and an assay above 90% labelled FeSO4 [1].
The latter cannot literally be anhydrous salt by mass in the wet product.
Even pure heptahydrate contains only (278.006 − 7 × 18.015) / 278.006 = 54.64%
anhydrous equivalent (*calculated*, hydrate mass from [5, red pigment activity],
water molar mass **ASSUMED** rounded to 18.015 g/mol).
Use hydrate equivalent provisionally (**ASSUMED**). Confirm assay basis before claiming compliance.

| Boundary | Operations or streams |
| --- | --- |
| Inside | Vacuum cooling and crystallisation [1], thickening, centrifugation and optional water wash [2, §7.5.1.2]. Select water wash and bulk loadout (**ASSUMED**). |
| Purchased or transferred in | Acidic titanium sulfate liquor containing dissolved ferrous sulfate from the host, wash and cooling water, electricity and any thermal utility [1, 2]. |
| Outside | Ore digestion, clarification, subsequent titanium hydrolysis, treatment of returned liquor, drying, bagging, transport and dosing. |

## Mass balance per tonne

FeSO4(aq) + 7 H2O(l) → FeSO4·7H2O(s). Use TTPL's typical 8.5% moisture [1]
as free water and treat the rest as pure crystals with complete displacement of acid
(**ASSUMED** ideal wash). Thus 1,000 × 0.915 = 915 kg crystals contain
915 × 7 × 18.015 / 278.006 ≈ 415 kg bound water and 915 − 415 = 500 kg
FeSO4 (*calculated*, nearest kg). This idealisation omits other solids.

The balance below keeps the unknown circulation explicit. Let R be residual process liquor
before washing, V evaporated water and W wash water, all in kg/t and **OPEN**.
Assume W ≥ 85 and no dissolution or entrainment losses. The stream destinations follow [2, §7.5.1.4.1].

| Stream | In, kg | Out, kg | Basis |
| --- | ---: | ---: | --- |
| Host liquor | R + V + 915 | | *calculated*, residual liquor plus evaporated water and crystal constituents |
| Wash | W | | **ASSUMED** water only |
| Bulk cake | | 1,000 | 915 crystals + 85 free water, *calculated* |
| Acid mother liquor to host | | R | **ASSUMED** all titanium, acid and unrecovered salt return |
| Wash filtrate to host | | W − 85 | *calculated* after cake retention |
| Vacuum condensate | | V | **ASSUMED** complete condensation |

Residual = R + V + 915 + W − (1,000 + R + W − 85 + V) = **0 kg/t**
(*calculated*). Net withdrawal from host liquor after condensate recovery is 915 kg/t.
Gross throughput and recovery cannot be inferred from this closure.

## Energy, water and wastes

[2, Table 7.18] gives **0.1–0.6 GJ/t** for copperas production. This supports
the magnitude of the Tier-0 midpoint (0.1 + 0.6)/2 = 0.35 GJ/t ≈ 97.2 kWh/t
(*calculated*, dividing GJ by 0.0036), from the same source. The activity's
0.097222 kWh/kg as natural gas heat [5] is **ASSUMED**. Crystalliser cooling duty
and electricity per tonne for vacuum, pumps and centrifuge are separately **OPEN**.
Do not add this allowance to the inclusive sulfate TiO2 energy in [2, §7.5.1.3].

The same table reports 2 m³/t water, rising to 20–30 m³/t with once-through cooling.
The wash fraction and cooling blowdown are **OPEN**. Integrated operation returns both
acid and wash liquor [2]. Assume no routine direct liquid discharge or solid reject.
Condensate quality, cleaning waste and off-spec cake amounts are **OPEN**.
No calciner is inside the gate, so no roasting SO2 or SO3 arises.

## Before building the process

1. Obtain paired feed and return analyses for iron, titanium and free acid, plus hydrate
   solubility and the allowable iron removal before hydrolysis becomes unstable [2, §7.5.1.2].
2. Verify the assay method, residual acidity and impurity limits with the buyer. Measure
   wash demand, dissolved losses and wet cake composition together.
3. Close the vacuum and condenser balance with measured temperatures, evaporation and
   utility meters. Agree the host energy allocation before replacing the screening estimate.

## Source register

1. [TTPL, Copperas](https://travancoretitanium.com/?p=669), Description, Application,
   Chemical name and Characteristics / Chemical composition. Feed, capacity, use and grade.
   Producer copyright, facts only.
2. European Commission, [LVIC-S BREF, 2007](https://eipie.eu/wp-content/uploads/2025/06/lvic-s_bref_0907.pdf),
   §§7.5.1.2–7.5.1.4.1 (pp. 381–382, Table 7.18), Table 7.26 and §7.5.4.2,
   §§7.5.6.1–7.5.6.3 (Tables 7.33–7.34) and §7.5.6.4.1 Example plants.
   Separation, utilities, recycling and competing routes. EU reuse under Commission
   Decision 2011/833/EU with acknowledgement. Individual facts only.
3. [LANXESS, black pigment expansion](https://lanxess.com/-/media/project/lanxess/corporate-internet/media/press-releases/2020/11/201130_ipg_black_pigment_capacity_en.pdf?hash=E07F2852D0849C364CEBFD6DCBE36B61&original=true),
   p. 1, opening announcement and Laux discussion. Scale only. Company copyright, facts only.
4. [BASF, Magnetic Audio Tape](https://www.basf.com/hu/hu/who-we-are/History/chronology/1925-1944/1934),
   paragraph on telephone coils. Historical production only. Company copyright, facts only.
5. [Process library](https://github.com/ChemE-as-Code/process-library), DESIGN.md for
   ferric-chloride-1 D-001 and titanium-dioxide-1 rejected sulfate route, linked discovery
   briefs (route choices and sulfuric pickling paragraph), and the two named YAML activities
   (inputs and provenance). Overlap, scale, molar mass and energy comparison. Library data
   and designs under CC BY 4.0.
