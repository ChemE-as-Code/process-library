---
stage: design-brief/v1
issue: 1078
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
  target: absent
acceptance:
  brief:
    document: 1078-marine-fuel-blending.md
    issue: 1078
    author: claude
  sha256: 06265756adc45f91d3e521f9a65123c9802ffa8ac261754a70327212cf22e1e7
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Boundary and functional unit sets 1 t of released VLSFO loaded into a bunker barge and
          an ASSUMED batch of 5,000 t (about 5,260 m3, some twelve average Rotterdam deliveries). The
          reference site's blending capacity and yearly output are OPEN.
      feeds:
        state: present
        evidence: Components tabulates the four streams with specific gravity, viscosity, sulfur, vanadium,
          carbon residue, catalyst fines, flash and pour point, and Recipe converts the 23.98/20.02/56.00
          vol% of vacuum residue, FCC slurry oil and low-sulfur VGO into 242.6, 225.7 and 531.7 kg/t.
      product_grade_state:
        state: present
        evidence: Limits sets residual marine fuel at at most 0.50 wt% sulfur sold as ISO 8217 RMG 380,
          with the eleven second-hand category limits listed and the standard itself recorded as not read.
      route:
        state: present
        evidence: The head and Boundary choose terminal batch blending in a heated tank with laboratory
          release, with in-line blending named as the variant and no source showing which mode dominates.
      boundary:
        state: present
        evidence: Boundary and functional unit starts at components arriving at the jetty and ends at
          barge loading; refinery units, delivery to the ship, on-board treatment and combustion are outside,
          and the tank heel is treated as an internal loop.
      assumptions:
        state: present
        evidence: 'Marked: 50 C for the component viscosities, the 5,000 t batch, tank blending, volume-average
          density with no volume change, four pump movements, three tank fillings for the vapour estimate,
          and every input of the heat-loss and pumping calculations.'
      comparison:
        state: present
        evidence: Comparison with the limits puts the calculated blend against the patent's certified
          analysis and the category limits (sulfur 0.417 against 0.401 and a 0.50 limit, viscosity 59.5
          against 62.51, fines 47 against 11.4 mg/kg), and the library streams are compared at the same
          mass shares, giving 1.51 wt% sulfur.
      target:
        state: absent
        evidence: Disagreeing with the header. The closing 'Recommended next step' is that a person decides
          between recipe (a) and recipe (b), followed by two tiers of data requests; no next work output
          such as a BFD, a stream table or a blend record is named, and the brief says not to reserve
          a process ID before that decision.
    consistency:
      confirmed: true
      evidence: 'Recomputed: the rescaling of the patent''s volume shares to 23.98/20.02/56.00% and the
        0.9510 mean specific gravity, hence 242.6/225.7/531.7 kg/t and 4.165 kg of sulfur, 0.417 wt%;
        all three Refutas indices (37.58, 34.74, 27.31), the mass-average 31.48 and its inversion to 59.5
        mm2/s; vanadium 18.5 mg/kg, carbon residue 5.03 wt% and aluminium plus silicon 46.8 mg/kg; the
        954 kg/m3 from 16.9 API; both check calculations (Example 5 at 0.544 wt% sulfur with shares adding
        to 97.8 vol%, Example 7 at 87 against 77.86 mm2/s); both sensitivity tables, including the 1.69
        wt% residue sulfur that reaches the limit and the 30.4 vol% residue ceiling, and the 0.197 wt%
        VGO and 0.67 wt% slurry oil limits; the library comparison 1.51 wt% and the 0.98 wt% from residue
        and slurry oil alone, the 2.35 wt% fcc-1 slurry oil and the 27 wt% residue ceiling against 10
        mg/kg diesel; case (b) at 0.42 wt%; the specific heat 1.90 kJ/(kg K) and 38 MJ/t, the 2,747 m2
        tank surface, 137 kW and 37 MJ/t; the pumping table (278 kW, 21.0 h, 1.17 kWh/t); all three vapour-pressure
        rows and the 7/17/37 g/t; the 1,500 ppm H2S bound; and 26,300 m3 against the 25,000 t threshold.
        All agree. The disagreements the brief reports between calculated and measured catalyst fines
        and carbon residue are between its sources, are named as such, and do not put the eight items
        in conflict.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [B] the 0.50 % rule and stability duties; [D] 60 °C flash point and control
        areas; [E] Rotterdam volumes, waste-oil fractions, sample findings and the court case; [F] every
        RMG 380 limit used; [I] 240,000 m³, heating, blending and a separate low-sulfur jetty; [J] the
        viscosity index; [K] and [L] equations and constants; [M] and [N] the Singapore case; [P] and
        [Q] hydrogen sulfide warnings. Not read: [G], the patent behind the recipe, and [H] (both excluded
        by robots.txt); [A], where the page showed no sales figures; [C], [O], [R] and [S], where metadata
        and no legal text came back. The library sulfur figures agree with our own files.'
    open:
    - 'The recipe is not settled: the brief ends by asking a person to choose between keeping the patent
      recipe, which needs a low-sulfur VGO the library cannot make and residue and slurry oil below its
      present sulfur, and switching to treated residue plus slurry oil, which depends on #1632 existing
      only as a brief. Needed: that decision, recorded, before the feed set for phase 2 is fixed.'
    - 'Aged sediment by ISO 10307-2 for the exact recipe is missing, and the brief says no blending rule
      it uses predicts stability; the one measured result is an accelerated test on a different blend.
      Needed: an aged-sediment figure for the chosen recipe, since stability is a release requirement
      that the calculated properties cannot stand in for.'
    - 'Unread sources: [G] (excluded by robots.txt) carries the whole recipe, the component properties
      and the certified blend analysis; [H] (excluded by robots.txt) carries the sediment data behind
      case (b) and the 60 °C blending temperature; [A] (page without figures) carries the 28.83 of 56.77
      Mt; [C], [O], [R] and [S] (no legal text returned) carry EU sulfur, waste, hazard and threshold
      rules. Needed: a person reads them, first Tables XII and XIII of [G].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Tank sizes, temperatures, circulation time and metered heat and electricity from a real terminal
      are later data.
    - Catalyst fines through the tanks, including settling, and sludge, water and vapour quantities with
      H2S belong to a Tier 2 entry.
    - Allocating refinery burdens to residue and slurry oil is LCI work on the upstream entries.
---
# Marine fuel: very low sulfur fuel oil by terminal blending

[Issue #1078](https://github.com/ChemE-as-Code/process-library/issues/1078) ·
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P2

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.
The reference product is residual marine fuel with at most 0.50 wt% sulfur (very low sulfur fuel oil, VLSFO),
sold as ISO 8217 category RMG 380. A tank terminal blends it in batches from vacuum residue, fluid
catalytic cracking (FCC) slurry oil and low-sulfur vacuum gas oil (VGO).

Letters in brackets refer to the source register at the end. ASSUMED marks our own choice, *calculated* our own
arithmetic. OPEN means no usable source was found.

**Main findings**

- The recipe comes from a patent example with a certified analysis. Our balance reproduces its sulfur within 4 %
  and its viscosity within 5 %, but not its catalyst fines.
- **The library cannot supply the recipe.** Its residue has 1.84 wt% sulfur, and no entry makes low-sulfur VGO.
- **Sediment stability is OPEN for this recipe.** No blending rule used here predicts it.

## Why this grade

Low-sulfur fuel oil was the largest class of ship fuel sold in Singapore in 2025, with 28.83 Mt of 56.77 Mt in total
(51 %, *calculated*) [A]. These are sales by class. They show neither recipes nor blending sites.

Distillate marine gas oil, high-sulfur fuel oil, bio-blends and fuel with at most 0.10 wt% sulfur are not covered.

## Limits

### Law

| Requirement | Limit | Source |
| --- | --- | --- |
| Sulfur, fuel used at sea worldwide | at most 0.50 wt% since 1 January 2020 | MARPOL Annex VI regulation 14.1.3, as cited in [B], p. 1 |
| Sulfur, fuel used in EU waters | at most 0.50 wt% | [C], Article 6(1) |
| Sulfur, fuel used in EU waters inside a SOx emission control area | at most 0.10 wt% | [C], Article 6(2) |
| Sulfur, ships at berth in EU ports | at most 0.10 wt% | [C], Article 7(1) |
| Flash point, general rule for ship fuel | at least 60 °C | SOLAS regulation II-2/4, as cited in [D], p. 3 |
| Composition | hydrocarbons from petroleum refining, apart from small amounts of additives; no inorganic acid, and no added substance or chemical waste that endangers ship or crew | MARPOL Annex VI, as summarised in [E], p. 149 |

The North Sea is a SOx emission control area ([D], p. 5). A ship that bunkers this fuel in Rotterdam therefore burns
it outside that area, or uses an approved abatement method. The MARPOL and SOLAS texts themselves were not read.

### ISO 8217, second-hand

ISO 8217 is a paid standard and was **not read**. The limits below are those of the 2017 edition for RMG 380, as shown
by a fuel supplier [F] and repeated in the patent [G] (Table XVI). They apply between buyer and seller.

| Property | Limit |
| --- | --- |
| Viscosity at 50 °C | at most 380 mm²/s |
| Density at 15 °C | at most 991.0 kg/m³ |
| Flash point | at least 60.0 °C |
| Total sediment, aged | at most 0.10 wt% |
| Aluminium plus silicon (catalyst fines) | at most 60 mg/kg |
| Hydrogen sulfide (H₂S) in the liquid | at most 2.00 mg/kg |
| Carbon residue | at most 18.00 wt% |
| Vanadium | at most 350 mg/kg |
| Pour point | at most 30 °C |
| Water | at most 0.50 vol% |
| Calculated carbon aromaticity index (CCAI) | at most 870 |

For sulfur the standard points to the law. A 2024 edition exists. For the related category RMG 180 it is reported
with the same density and CCAI limits ([H], p. 6). All other changes are OPEN.

## Reference site

**Service Terminal Rotterdam (STR), Botlek.** The operator describes two tank parks with 240,000 m³ for fuel oil, gas oil
and biofuels, with heating and blending, and a separate jetty for low-sulfur fuel oil [I]. That is about 228,000 t
of this blend if every tank held it (*calculated*), so it is an upper bound on stock and not a blending capacity.

The site documents that such a plant exists. It is **not** the source of the recipe. OPEN for this site: number
and size of heated tanks, blending method, batch size, yearly output, tank temperatures and energy use.

For scale, Rotterdam delivered 9 million m³ of ship fuel in about 20,000 deliveries in 2019 ([E], p. 147), or 450 m³
each (*calculated*).

## Boundary and functional unit

- **Functional unit:** 1 t of released VLSFO, loaded into a bunker barge at the terminal.
- **Start:** components arriving at the jetty. Their production and transport are upstream, as the issue asks.
- **Inside:** unloading lines, heated component tanks, metering, a heated blend tank with circulation, sampling and
  laboratory release, product storage, loading, slop and vapour handling.
- **Outside:** refinery units, barge delivery to the ship, fuel treatment on board and combustion.
- **Batch:** 5,000 t (ASSUMED), about 5,260 m³ or some twelve average Rotterdam deliveries (*calculated*).
- **Mode:** blending in the tank, because sediment and sulfur can be checked before release (our choice). In-line blending
  is the variant. No source read here shows which mode dominates.
- **Tank heel:** the oil left from the last batch. It is an internal loop and not a purchased component.
- **Leaving:** VLSFO, vented vapour, tank sludge, drained water and off-spec oil.

Proposed sequence: receive and test each component, heat, make a laboratory hand blend, test its aged sediment, transfer,
circulate, sample the tank at several levels, release, load. If the tank fails, correct and retest. The frequency of
corrections is OPEN.

## Components

All values are from [G], Example 6 (Table XII, col. 30).

| Component | Specific gravity | Viscosity, mm²/s | Sulfur, wt% | Vanadium, mg/kg | Carbon residue, wt% | Al + Si, mg/kg | Flash point, °C | Pour point, °C |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Vacuum residue | 0.962 | 510 | 1.35 | 72 | 16.5 | 15 | 67.8 | 9 |
| FCC slurry oil | 1.072 | 168 | 0.30 | 2 | 4.3 | 182 | 65.5 | 0 |
| Low-sulfur VGO | 0.903 | 20.9 | 0.04 | 1 | 0.1 | 4 | 110 | 30 |
| Tank heel | 0.973 | 60 | 0.415 | 13 | 3.9 | 14 | 96.7 | −9 |

- Specific gravity (60 °F) is used as density in kg/L. The error is about 0.1 %.
- The patent table does not state the temperature of the component viscosities. **ASSUMED 50 °C**, the
  temperature given for the blend.
- **The residue is unusually light and thin** for a vacuum residue. The library's has a density of 1,033 kg/m³. The
  stream in the patent may be partly diluted. Its origin is OPEN.

## Recipe and balance

The patent blends 23.6, 19.7, 55.1 and 1.6 vol% in the order above. The heel is a product of an earlier batch, so the
balance per tonne uses the three fresh components, scaled to 100 %.

Mass per tonne = volume share × density / 0.9510 × 1,000. Sulfur = mass × sulfur content.

| Component | vol% | kg per t | Sulfur, kg per t |
| --- | ---: | ---: | ---: |
| Vacuum residue | 23.98 | 242.6 | 3.275 |
| FCC slurry oil | 20.02 | 225.7 | 0.677 |
| Low-sulfur VGO | 56.00 | 531.7 | 0.213 |
| **Total** | **100.00** | **1,000.0** | **4.165** |

There is no reaction, so 4.165 kg of sulfur leaves in 1 t of product, or 0.417 wt%. The vapour loss
calculated below, 0.017 kg/t, raises the intake to 1,000.02 kg. Sludge, water and off-spec oil are OPEN and
not in the balance.

### Blending rules

- **Density:** volume average, no volume change on mixing (ASSUMED).
- **Sulfur, metals, carbon residue:** mass average.
- **Viscosity:** the Refutas index ([J], Table 1, Eq. 13), averaged by mass, with ν in mm²/s and logarithms to base 10:
  I = 23.097 + 33.469 log log (ν + 0.8).

The indices are 37.58, 34.74 and 27.31. The mean is 0.2426 × 37.58 + 0.2257 × 34.74 + 0.5317 × 27.31 = 31.48,
so ν = 59.5 mm²/s.

Vanadium, carbon residue and catalyst fines use the same mass shares:

- Vanadium: 0.2426 × 72 + 0.2257 × 2 + 0.5317 × 1 = 18.5 mg/kg.
- Carbon residue: 0.2426 × 16.5 + 0.2257 × 4.3 + 0.5317 × 0.1 = 5.03 wt%.
- Aluminium + silicon: 0.2426 × 15 + 0.2257 × 182 + 0.5317 × 4 = 46.8 mg/kg.

### Comparison with the limits

"Measured" is the certified analysis of the patent blend with its heel ([G], Table XIII). Adding the heel to our
calculation changes no result in the table by more than 1.5 %.

| Property | Calculated | Measured | Limit | Outcome |
| --- | ---: | ---: | ---: | --- |
| Sulfur, wt% | 0.417 | 0.401 | 0.50 | passes |
| Density, kg/m³ | 951 | 954 (from 16.9 °API) | 991.0 | passes |
| Viscosity at 50 °C, mm²/s | 59.5 | 62.51 | 380 | passes |
| Vanadium, mg/kg | 18.5 | 19 | 350 | passes |
| Carbon residue, wt% | 5.0 | 2.54 | 18.00 | passes, sources disagree |
| Aluminium + silicon, mg/kg | 47 | 11.4 | 60 | passes, **sources disagree** |
| Flash point, °C | no rule used | 110 | 60 | passes as measured |
| Pour point, °C | no rule used | −9 | 30 | passes as measured |
| Water, vol% | no component data | 0.05 | 0.50 | passes as measured |
| CCAI | not calculated | 836 | 870 | passes as reported |
| Sediment, aged, wt% | cannot be calculated | not reported | 0.10 | **OPEN** |
| H₂S in the liquid, mg/kg | no data | not reported | 2.00 | **OPEN** |

**What to trust.**

- **Catalyst fines.** The slurry oil alone brings 0.2257 × 182 = 41 mg/kg, but the finished blend was measured at 11.4. Settling
  in the tank or a different slurry batch could explain it. Design for the calculated value until this is resolved.
- **Carbon residue.** The vacuum residue alone brings 0.2426 × 16.5 = 4.0 wt%, more than the 2.54 measured in the blend. The patent gives
  the same 16.5 wt% and 72 mg/kg vanadium for the residue in Examples 5, 6 and 7, although Example 5 uses atmospheric residue. These may be
  typical values and not analyses of the batches used.
- **Flash point.** The measured 110 °C equals the best component, although two components are below 68 °C. The
  component and blend data may not be from the same samples.
- **Viscosity rule.** It was also tested on two other blends. For [G], Example 7, it gives 87 against 77.86 mm²/s measured (+12 %, inputs below).
  For 10 wt% slurry oil in hydrotreated residue, with components of 525.2 and 129.31 mm²/s, it gives 147 against 142 (+3 %) ([H], Table 1).
- **Example 5 of the patent was rejected as the reference.** It uses atmospheric residue. Its component data give 0.54 wt% sulfur
  (*calculated*, inputs below), against 0.299 reported, and its shares add up to only 97.8 vol%.

**Inputs of the two check calculations** ([G], Example 5: Table X, col. 29; Example 7: Table XIV, col. 31). Mass share = volume share × specific
gravity, divided by the sum over all components. For Example 5 this also scales the 97.8 vol% to 100 %.

| Example | Component | vol% | Specific gravity | Mass share (*calculated*) | Property used |
| --- | --- | ---: | ---: | ---: | --- |
| 5 | Atmospheric residue | 23.0 | 1.0 | 0.2398 | 1.74 wt% sulfur |
| 5 | FCC slurry oil | 28.0 | 1.1 | 0.3211 | 0.34 wt% sulfur |
| 5 | Low-sulfur VGO | 46.8 | 0.9 | 0.4391 | 0.04 wt% sulfur |
| 7 | Vacuum residue | 16.7 | 0.966 | 0.1648 | 510 mm²/s, index 37.58 |
| 7 | FCC slurry oil | 34.4 | 1.072 | 0.3766 | 168 mm²/s, index 34.74 |
| 7 | Low-sulfur VGO | 25.6 | 0.903 | 0.2361 | 24 mm²/s, index 27.93 |
| 7 | Tank heel | 23.3 | 0.935 | 0.2225 | 51.1 mm²/s, index 30.94 |

- Example 5: 0.2398 × 1.74 + 0.3211 × 0.34 + 0.4391 × 0.04 = 0.544 wt% sulfur.
- Example 7: 0.1648 × 37.58 + 0.3766 × 34.74 + 0.2361 × 27.93 + 0.2225 × 30.94 = 32.75, so ν = 87 mm²/s. As above, 50 °C is
  ASSUMED for the component viscosities.

The blend is far thinner than RMG 380 allows. It could also be tested against a lower viscosity category.

### Sensitivity

First, only the sulfur of the vacuum residue changes:

| Residue sulfur, wt% | Blend sulfur, wt% | Result |
| ---: | ---: | --- |
| 1.00 | 0.332 | passes |
| **1.35 (reference)** | **0.417** | passes |
| 1.50 | 0.453 | passes |
| 1.69 | 0.50 | at the limit |
| 1.84 (library residue) | 0.535 | **fails** |

Second, the residue replaces VGO, with slurry oil fixed at 20.02 vol%:

| Residue, vol% | Residue / slurry / VGO, kg per t | Sulfur, wt% | Density, kg/m³ | Viscosity, mm²/s |
| ---: | --- | ---: | ---: | ---: |
| 15 | 153 / 227 / 620 | 0.299 | 946 | 46 |
| **23.98** | **243 / 226 / 532** | **0.417** | **951** | **59** |
| 30 | 302 / 225 / 473 | 0.495 | 955 | 71 |
| 35 | 352 / 224 / 424 | **0.559** | 957 | 83 |

**Sulfur limits the residue share**, at 30.4 vol%. Density and viscosity stay well inside their limits. The recipe also needs VGO with at
most 0.197 wt% sulfur, or slurry oil with at most 0.67 wt%, if nothing else changes. A safety margin for test error is OPEN.

## Stability and compatibility

This is a **separate requirement**. The supplier must deliver a stable, homogeneous fuel ([B], 3.3.1.2, p. 4), and the reference test is
total potential sediment by ISO 10307-2 ([B], 3.3.1.5, p. 5). Stability concerns one batch. Compatibility concerns mixing two batches.

- **Not linear.** In hydrotreated residue, aged sediment peaked at 0.41 wt% with 10 wt% slurry oil and fell to 0.09 wt% with 25 wt% ([H],
  p. 7). Both blends were made of low-sulfur components. An average of component values would miss the peak.
- **Why.** Aromatics keep asphaltenes dispersed and paraffins do not ([B], p. 16). Low-sulfur diluents are often paraffinic.
- **This recipe.** The patent reports 0.01 wt% *accelerated* sediment and a compatibility rating of 1 for Example 6. The limit is
  read here as applying to the *aged* test, so the result does not settle it.
- **A near relative.** Example 7 has the same component types with 34.4 vol% slurry oil and 23.3 vol% heel. It
  reports below 0.01 wt% aged sediment ([G], Table XV). This is encouraging, but it is not evidence for a blend with less slurry oil.

Any change of recipe or supplier needs a new test. Compatibility with the heel must be tested as well.

## Energy

No plant data were found. These are screening values with ASSUMED inputs.

**Heating to blending temperature: 38 MJ/t.** Blending at 60 °C is taken from a laboratory procedure ([H], p. 4). Components arrive at 40 °C
(ASSUMED). The specific heat is c = (0.388 + 0.00045 t) / √d in Btu/(lb °F), with t in °F and d the specific gravity ([K], Eq. 5).
At 50 °C it is 1.90 kJ/(kg K), and 1.90 × 20 = 38 MJ/t. With arrival at 15 °C it is 84 MJ/t. The VGO has a pour point of 30 °C, so
cold arrival would not be practical.

**Heat loss from tanks: 37 MJ/t.** One insulated tank of 10,000 m³, 30 m in diameter and 14.1 m high, has a surface of 2,747 m² with roof and
floor. With 1 W/(m² K), 60 °C inside and 10 °C outside it loses 137 kW. Over 30 days and 9,510 t that is 37 MJ/t. All inputs are
ASSUMED. With 0.5 or 2 W/(m² K) the result is 19 or 75 MJ/t, and it grows in proportion to storage time.

Together this is **about 75 MJ/t of heat**. The steam or hot oil system and its efficiency are OPEN.

**Pumping: 278 kW while a pump runs, 1.2 kWh/t.** All inputs are ASSUMED: flow
Q = 1,000 m³/h, Δp = 5 bar and overall efficiency η = 0.50 from electricity to oil.

- **Power:** P = Q × Δp / η = (1,000 / 3,600) × 5×10⁵ / 0.50 = 278,000 W = **278 kW**.
- **Duration:** the 5,000 t batch is 5,000 / 0.951 = 5,258 m³, so one movement takes 5.26 h. Four movements are counted (ASSUMED): transfer to
  the blend tank, two tank volumes of circulation, and loading. One after the other they take 21.0 h.
- **Energy:** 278 kW × 21.0 h = 5,840 kWh per batch, or 1.17 kWh/t.

| Δp, bar | Power at 500 m³/h, kW | Power at 1,000 m³/h, kW | Power at 2,000 m³/h, kW | Energy, kWh/t |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 83 | 167 | 333 | 0.70 |
| **5** | 139 | **278** | 556 | **1.17** |
| 10 | 278 | 556 | 1,111 | 2.34 |

The flow sets the power and the duration, but not the energy per tonne as long as Δp stays the same. In a real pipe Δp rises with flow. Unloading
uses the ship's pumps. Laboratory, lighting and vapour treatment are OPEN.

## Emissions and wastes

**Tank vapour: about 17 g/t.** Three fillings are counted: component tank, blend tank and barge (ASSUMED). Each uses EPA's working loss method
with all factors set to 1 (ASSUMED; the method was not written for barges) ([L], Eqs. 1-24 and 1-37). For No. 6 fuel oil the vapour molar mass
is 130 and ln P(psia) = 10.781 − 8933 / T(°R) ([L], Table 7.1-2).

| Tank temperature | Vapour pressure, psia | Vapour density, g/m³ | Three fillings, g/t |
| --- | ---: | ---: | ---: |
| 40 °C | 0.0063 | 2.2 | 7 |
| **60 °C** | **0.0163** | **5.3** | **17** |
| 80 °C | 0.0379 | 11.6 | 37 |

The table entry is for a residue already mixed with a light distillate, so it is a proxy for the blend. **OPEN:** standing losses, light ends and
odorous compounds in real components, H₂S in the vapour, and the effect of vapour treatment.

**Wastes, all OPEN:** tank sludge, drained water, filter residues, laboratory slops and off-spec batches. Off-spec fuel can become legal waste, as
shown below.

## Contaminated and waste components

Meeting ISO 8217 does not prove that a fuel is clean.

- **Singapore, 2022.** Fuel oil with chlorinated organic compounds reached about 200 ships, and about 80 reported pump and engine trouble. The
  contaminated purchase, at about 15,000 ppm, met ISO 8217, which has no test for these compounds [M]. One supplier went on selling
  after its laboratory had reported 2,000 to 15,000 ppm, and its licence was suspended for two months [N].
- **Netherlands.** Investigators found that unpurified side fractions from waste oil recycling were blended into ship fuel at Dutch terminals, with
  safety data sheets that wrongly called them products ([E], p. 150). In a 2018 study of 50 fuel oil samples, trichloroethylene and lead compounds pointed to mixed-in waste ([E], p. 152).
- **Off-spec fuel as waste.** The Dutch Supreme Court (ECLI:NL:HR:2020:433) treated a rejected fuel with 0.91 wt% sediment as
  waste, among other reasons because it could not be used as it was and had not been reprocessed ([E], p. 153). The judgment itself was not read.
- **EU waste law.** A production residue is a by-product only if further use is certain, direct and lawful, and it is an integral part of the
  production process. Otherwise it needs end-of-waste status ([O], Articles 5 and 6).

**Rule proposed for this candidate:** accept only refinery streams with a named producer, a safety data sheet and a test that includes organic
halogens. Waste-derived components stay outside the case.

## Hazards

Not assessed for a design. What the sources show:

- **H₂S.** It can collect above slurry and residual fuel oils in tanks ([P], section 4.1). The British regulator warns that more than 1,000 ppm can
  cause immediate collapse [Q]. *Calculated* upper bound: if all 2 mg/kg allowed in the liquid went into an equal volume of gas at
  60 °C, the gas would hold about 1,500 ppm. **Fuel within the limit can still create a deadly tank atmosphere.** Measure the gas, not
  only the liquid.
- **Flammable vapour.** It can form above the oil even when the tank is below the flash point ([B], p. 17). Two components have flash points only 5 to 8 °C
  above the 60 °C blending temperature, so overheating is a real concern.
- **Water in hot tanks.** Water under oil heated towards 100 °C can boil and throw oil out. This is engineering judgement, with no source read.
- **Health.** Residual fuel oil is classified as carcinogen category 1B, H350 ([R], index 649-024-00-9).
- **Major accidents.** Heavy fuel oils count towards the petroleum product thresholds of 2,500 t and 25,000 t ([S], Annex I, part 2, entry 34).
  The upper value is about 26,300 m³ of this blend (*calculated*). STR states that it falls under the directive [I].

## Links to the library

| Component | Entry | Finding |
| --- | --- | --- |
| Vacuum residue | [refinery-distillation-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/refinery-distillation-1/DESIGN.md) (D-003) | Available, 208.6 kg per t of crude, but with 1.84 wt% sulfur. Viscosity not given |
| FCC slurry oil | [fcc-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fcc-1/DESIGN.md) (D-004) | Only as one stream with heavy cycle oil, 78.41 kg per t of feed. It carries 1.84 kg of sulfur, so 2.35 wt% (*calculated*). Catalyst fines not given |
| Low-sulfur VGO | none | **Missing.** The library's VGO has 1.00 wt% sulfur. A VGO hydrotreater is needed |
| Low-sulfur diluent | [hydrotreating-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrotreating-1/DESIGN.md) | Diesel with about 10 mg/kg sulfur. Possible diluent, but it is a finished road fuel. Density and stability effect not given |
| Unconverted oil | [hydrocracking-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrocracking-1/DESIGN.md) (D-005) | Bleed of 2.5 % of the feed with 76 mg/kg sulfur. Clean but small; the entry counts it as a co-product |
| Coker gas oils | [delayed-coking-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/delayed-coking-1/DESIGN.md) (D-004) | Untreated and cracked. Not proposed. The unit competes for the same residue |

*Calculated* consequences:

- The three library streams, at the reference mass shares, give 0.2426 × 1.84 + 0.2257 × 2.35 + 0.5317 × 1.00 = **1.51 wt% sulfur**, three times the limit.
- **A VGO hydrotreater alone would not be enough.** Residue and slurry oil bring 0.98 wt% before any VGO is added.
- Mixed only with 10 mg/kg diesel, the library residue could be at most 27 wt% of the blend. That passes sulfur only. All other properties are OPEN.

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no marine fuel entry. The chemical
registry has a `heavy-fuel-oil` slug, whose fit for VLSFO needs review.

### Interfaces to other briefs

- [#1028, heating oil](1028-heating-oil.md): light distillate for buildings. It excludes residual and marine fuel, so there is no overlap.
- [#858, petrol](858-motor-gasoline-blending.md): same boundary logic, but light products with vapour pressure limits and no heated tanks.
- [#1630, visbreaking](1630-visbreaking.md): could supply a thinner residue. It exports bottoms before any diluent is added, so
  dilution belongs here. Cracked residue makes the sediment test more important.
- [#1631, solvent deasphalting](1631-solvent-deasphalting.md): sends its oil to cracking and its pitch to partial oxidation. Neither is taken here.
- [#1632, residue hydroprocessing](1632-residue-hydroprocessing.md): its treated residue is meant as a low-sulfur fuel oil component. It is the
  most direct way to a library-based recipe, but it needs its own sediment tests, as [H] shows.

## Open points

**Before a Tier 1 entry**

1. A supplier for low-sulfur VGO, or a recipe based on treated residue from #1632.
2. Aged sediment (ISO 10307-2) for the exact recipe.
3. Metered heat and electricity from a blending terminal.
4. The current ISO 8217 limits, checked by someone with access to the standard.
5. Allocation of refinery burdens to residue and slurry oil, so that the components add up consistently.

**Before a Tier 2 entry**

1. Tank sizes, temperatures, circulation time, batch size and yearly output of one site.
2. Component viscosity at two temperatures, and matched analyses of components and blend.
3. Catalyst fines through the tanks, including settling.
4. Sludge, water and vapour quantities, with H₂S and treatment.
5. Variation of component quality, and the resulting sulfur margin and rework rate.

**Recommended next step:** a person decides between two cases.

- **(a) Keep the patent recipe.** The library would then need a VGO hydrotreater and also residue and slurry oil with less sulfur than it has now.
- **(b) Use treated residue plus slurry oil.** This needs an entry for residue hydroprocessing (#1632), which exists only as a brief. [H] gives
  openly licensed component and sediment data for this pair. At 25 wt% slurry oil the blend would hold 0.75 × 0.29 + 0.25 × 0.82 = 0.42 wt% sulfur
  (*calculated*), with 0.09 wt% aged sediment measured, just inside the limit.

Case (b) looks better, because its stability was measured and it needs fewer new streams. The sulfur of the library's own slurry oil (2.35 wt%) would still
be too high for it. Do not reserve a process ID before that decision.

## Source register

All sources were opened on 2026-12-29, only in the parts listed. Facts are cited and calculations are our own. No text, table or
figure is reproduced.

| Source | Locator used | Reuse position |
| --- | --- | --- |
| **A** Maritime and Port Authority of Singapore, [Bunker Sales Breakdown, Annual](https://data.gov.sg/datasets/d_0a76d48f3754aafd08f98629324a54c6/view) | Records for 2025; total is our sum | Published on data.gov.sg; licence text not opened. Single figures as facts |
| **B** IMO, [Resolution MEPC.320(74)](https://wwwcdn.imo.org/localresources/en/OurWork/Environment/Documents/Resolution%20MEPC.320%2874%29.pdf), 2019 | p. 1; 3.3.1, pp. 4–5; Appendix 2, pp. 16–17 | No open licence found, facts only |
| **C** European Union, [Directive (EU) 2016/802](http://publications.europa.eu/resource/celex/32016L0802), text as published in 2016 | Articles 6(1), 6(2), 7(1) | EU legal text, reuse under Decision 2011/833/EU. Later amendments not checked |
| **D** European Maritime Safety Agency, [sulphur inspection guidance](https://emsa.europa.eu/tags/download/5910/4501/23.html) | p. 3, flash point; p. 5, control areas | EU agency document, facts only |
| **E** Neve (ed.), for the Dutch Strategic Environmental Chamber, [Environmental Crime Threat Assessment 2021](https://www.om.nl/site/binaries/site-content/collections/documents/milieucriminaliteit/2021/07/environmental-crime-threat-assessment-netherlands-2021/Environmental%2BCrime%2BThreat%2BAssessment%2BNetherlands%2B2021.pdf) | Chapter 7, pp. 147–153 | No licence found, facts only |
| **F** Chevron Marine Products, [ISO 8217:2017 residual fuel limits](https://www.chevronmarineproducts.com/content/dam/chevron-marine/fuels-residual/ISO%208217%202017%20Residual%20Marine%20Fuels.pdf) | pp. 1–2, RMG 380 | Excerpt of a copyrighted standard. Selected limits as facts |
| **G** Marathon Petroleum, [US 11,667,858 B2](https://patentimages.storage.googleapis.com/91/f7/32/05f83ba7d2513b/US11667858.pdf), 2023 | Examples 5 to 7, cols. 29–32, Tables X to XVI | US patent text, facts only. No right to use the invention is implied |
| **H** Li and others, [FCC slurry oil in low-sulfur marine fuel](https://doi.org/10.3390/jmse13091713), J. Mar. Sci. Eng. 13 (2025) 1713 | pp. 4, 6, 7; Table 1 | CC BY 4.0. Values restated |
| **I** Service Terminal Rotterdam, [tank storage](https://www.serviceterminal.com/tank-storage) and [quality and safety](https://www.serviceterminal.com/quality-safety) | Page text | Operator web pages, facts only, not independently checked |
| **J** Maxa, [Determination of rheological properties of crude oil blends](https://doi.org/10.35933/paliva.2023.01.05), Paliva 15 (2023) 1, 29–36 | Table 1, Eq. 13, p. 30 | No licence notice in the file; [brief 1028](1028-heating-oil.md) records CC BY 4.0 for the journal. Equation restated |
| **K** Cragoe, [Thermal properties of petroleum products](https://nvlpubs.nist.gov/nistpubs/Legacy/MP/nbsmiscellaneouspub97.pdf), NBS Miscellaneous Publication 97, 1929 | Section VII, Eq. 5, p. 26 | US government publication |
| **L** US EPA, [AP-42 Section 7.1, Liquid Storage Tanks](https://www.epa.gov/sites/default/files/2020-10/documents/ch07s01.pdf) | Eqs. 1-24 and 1-37; Table 7.1-2, No. 6 fuel oil | US government document |
| **M** Maritime and Port Authority of Singapore, [preliminary findings on bunker contamination](https://www.mpa.gov.sg/media-centre/details/update-on-mpa-s-preliminary-findings-on-reported-bunker-fuel-contamination-in-singapore-port), 2022 | Paragraphs 2 to 4 | Press release, facts only |
| **N** Same authority, [completed investigation](https://www.mpa.gov.sg/media-centre/details/mpa-completes-its-investigations-into-bunker-fuel-contamination-in-singapore-port), 2022 | Paragraphs 6 to 10 | Press release, facts only |
| **O** European Union, [Directive 2008/98/EC, consolidated 18 February 2024](http://publications.europa.eu/resource/celex/02008L0098-20240218) | Articles 5 and 6 | As C |
| **P** Vitol, [safety data sheet, slurry oil and residual fuel oil](https://www.vitol.com/wp-content/uploads/2016/12/V2020-SLURRY_OIL-FUEL_OIL_RESIDUAL_ESDS_EN_V007.DOCX_.pdf) | Section 4.1 | No open licence, hazard statement as fact |
| **Q** UK Health and Safety Executive, [safety notice ED2-2023](https://www.hse.gov.uk/safetybulletins/hydrogen-sulphide.htm) | "Outline of the problem". Written for offshore oil storage | UK government page, facts only |
| **R** European Union, [Regulation (EC) No 1272/2008, consolidated 1 September 2025](http://publications.europa.eu/resource/celex/02008R1272-20250901) | Annex VI, Table 3 | As C |
| **S** European Union, [Directive 2012/18/EU](http://publications.europa.eu/resource/celex/32012L0018) | Annex I, part 2, entry 34 | As C |

**Not read:** any edition of ISO 8217, ISO 10307-2, the MARPOL and SOLAS texts, the Dutch judgment, and the Ullmann chapters
[Marine Fuels and Heating Oil](https://doi.org/10.1002/14356007), which the issue names. No values from the Ullmann chapters are used.
