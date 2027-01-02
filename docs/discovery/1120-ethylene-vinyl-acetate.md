---
stage: design-brief/v1
issue: 1120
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
    document: 1120-ethylene-vinyl-acetate.md
    issue: 1120
    author: claude
  sha256: 1dca84a5c64b5b35236dcb09d50d0a64c5a52a22434021180d9b5b220c9c78d4
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of pellets at the plant gate; Plants notes that the 24.4 t/h reference
          run equals 195 kt/a at an ASSUMED 8,000 h/a.
      feeds:
        state: present
        evidence: 'Plant balance: 836.4 kg ethylene and 183.6 kg vinyl acetate fresh per tonne, 2,914
          kg returned; Other feeds lists propene 0.5-2 kg, peroxides 0.2-0.5 kg and 2.8 m³ water.'
      product_grade_state:
        state: present
        evidence: 'Product table: pellets with 18 wt% vinyl acetate and melt flow rate 2.6 g/10 min, matched
          to a sold grade. Residual monomer and gel limits are OPEN.'
      route:
        state: present
        evidence: Routes table selects the high-pressure tubular reactor at 270 MPa with four peroxide
          injections; autoclave is a variant, solution and emulsion routes are not selected.
      boundary:
        state: present
        evidence: Boundary lists inside units from booster compressor to degassing and vent treatment,
          including vinyl acetate distillation and drying, plus what enters, leaves and stays outside.
      assumptions:
        state: present
        evidence: 'Marked ASSUMED: loss with the product''s composition, 15% of gas staying in the melt,
          LDPE peroxide use as stand-in, compressor efficiencies and 8,000 h/a.'
      comparison:
        state: present
        evidence: Energy compares 688-738 kWh/t calculated compression with 1,250 kWh/t total power reported
          for European EVA lines; Library links compares conversion, peak temperature and chain-transfer
          agent with ldpe-1.
      target:
        state: present
        evidence: 'Priority recommendation names the next work: extend the ldpe-1 flowsheet with vinyl
          acetate at one conversion of 25.4%, two columns and a dryer, and test it against 1,020 kg/t
          and 1,250 kWh/t.'
    consistency:
      confirmed: true
      evidence: 'Reran the printed script: conversions of 25.4, 23.0, 28.4 and 25.5%, every plant balance
        row, 9.2 kg/t unlocated loss, 195 kt/a, all compressor figures at three recycle splits, the sensitivity
        table, 3.3 GJ/t reaction heat and the 28% illustrations reproduce. Compression 688-738 plus 70
        kWh leaves 442-492 of 1,250. The recycle split, efficiencies and heat of polymerisation match
        ldpe-1, the 90 ppm water and 200 kt/a match vinyl-acetate-1, and the library EVA activity uses
        the same monomer and power figures. The eight items agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: 2 (Tables 3.4, 3.10, 12.7, 12.8 and 13.3, adiabatic conversion rule, line
        sizes, degassing time, relief to air), 8 (density, heat of polymerisation, flash point, flammable
        limits, UN1301), 9 (18% vinyl acetate, 0.941 g/cm³), 10 (up to 40% vinyl acetate and 100 kt/a
        by autoclave, tubular and autoclave offers), 11 (200 kt/a of EVA and LDPE), 12 (200 kt/a), 13
        (300 and 100 kt/a, mainly EVA). Unreachable: patents 1, 3, 4, 4b, 5, 6 and 7 (HTTP 429). Patent
        1 alone carries the reference run, reactor conditions and vinyl acetate purification, so the scope-defining
        evidence is unread.'
    open:
    - 'Unreachable sources, all HTTP 429: US 10,005,862 [1] carries the reference run, its monomer flows,
      reactor conditions and the purification scheme; US 11,591,421 [3] the 28% tubular grade; US 11,584,814
      [4] the autoclave data and US 4,091,200 [4b] the decomposition trials; US 5,135,988 [5], US 3,325,460
      [6] and US 6,245,851 [7] the limits of the other routes. Needed: a reading at the cited columns,
      first [1], columns 7 to 11.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Vinyl acetate flow in the low-pressure recycle, column duties and the purge, which the later flowsheet
      has to settle.
    - A mixture equation of state for ethylene, vinyl acetate and copolymer up to 270 MPa.
    - Safety review of runaway decomposition and relief, acetic acid corrosion, and the 28% grade as second
      case.
---
# Ethylene-vinyl acetate copolymer (EVA)

[Issue #1120](https://github.com/ChemE-as-Code/process-library/issues/1120) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: model an 18 wt% vinyl acetate grade made in a high-pressure tubular reactor.** A patent gives both
monomer flows and the output of a plant-size reactor for this grade (1, 10:38–53).

- **One tonne of pellets** takes about 836 kg of ethylene and 184 kg of vinyl acetate.
- **Only 25% of the monomer reacts per pass.** Each tonne sends 3.9 t through the reactor, and 2.9 t come back.
- **Compression to 270 MPa needs roughly 690–740 kWh/t** (*calculated*). European EVA lines report 1,250 kWh/t of total
  direct power (2, Table 3.10).
- **Main difference from `ldpe-1`:** vinyl acetate condenses in the low-pressure recycle and must be distilled and dried.
- **Largest gaps:** the flow through that purification, the purge, and about half of the monomer loss.

This is a proposed, unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID
is reserved.

Numbers in parentheses point to the [sources](#sources); "10:38" means column 10, line 38 of a patent.
**ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* a value from the [script](#calculation).
VA is vinyl acetate; t is a metric tonne.

## Product

| Item | Reference grade | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of pellets at the plant gate, without packaging | Proposed |
| Vinyl acetate units | 18 wt% | (1, 10:47–49) |
| Melt flow rate, 190 °C, 2.16 kg | 2.6 g/10 min | (1, 10:47–49) |
| A sold grade that matches | Elvax 460: 18% VA, melt index 2.5, 0.941 g/cm³, for footwear foam, packaging and sealing | (9); its route is not stated |
| Residual vinyl acetate, additives, gel limits | | **OPEN** |

**Why 18% and not the 28% solar-cell grade?** Three sources meet at 18%: the plant-size run (1), the European consumption data
(2, Table 3.10) and the library's screening entry `ethylene-vinyl-acetate`. For 28% we found temperatures and output, but
no monomer flow. It stays as the [first variant](#variant-28-wt-vinyl-acetate), because hot melts and solar cells use it.

## Routes

| Route | Vinyl acetate range | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **High pressure, tubular reactor** | 10% and 18% in the runs of (1); 28% is sold (3, 11:41–47 and Table 2) | 24.4 t/h (1, 10:50–53) | **Selected** |
| High pressure, stirred autoclave | Up to 40% in one licensor's range (10); 28% is sold (3, Table 2) | Single lines up to 100 kt/a offered (10) | Variant for high-VA and speciality grades |
| Solution in tert-butanol, 50–700 bar | Above 30% (5, 1:55–58); rubber grades 40–75% (6, 1:45–48) | Vessels of 0.1–5 m³ (6, 2:24–26); plant scale **OPEN** | Not selected: another product, and a solvent loop |
| Emulsion in water, about 40–80 atm | 65–95%, a dispersion (7, 3:13–25) | Commercial, 54–56% solids (7, 1:19–20); capacity **OPEN** | Not selected. It belongs with [#1369](https://github.com/ChemE-as-Code/process-library/issues/1369) |

### How the reactor limits the vinyl acetate content

- **Tubular:** the licensor offers it for "standard" EVA and points to the autoclave for very high VA (10). It gives no limit
  for the tube. Our sources prove about 28% (3, Table 2). Anything higher is **OPEN**.
- **Autoclave:** up to 40% in the same licensor's range (10).
- **High pressure in general:** economical up to about 50%. Good rubber above 60% cannot be made this way, because the
  temperature needed keeps the molar mass too low (5, 1:39–54).
- **Handling:** from about 40% the pellets tend to stick together (5, 2:9–12).

### Why the tube

- It has the only complete feed and output data we found.
- It converts more per pass: for LDPE up to 36%, against about 20% in an autoclave (2, Table 3.4, p. 42). A producer also
  reports lower conversion in autoclaves for copolymers (3, 1:63–67).
- `ldpe-1` already models this hardware.

The autoclave gives broader molar mass distribution and more long branches (3, 1:58–63), so it is a real product variant,
not just an older design.

### Plants

| Plant | Capacity | Evidence |
| --- | --- | --- |
| Sipchem and Hanwha, Jubail, Saudi Arabia | 200 kt/a, EVA **and** LDPE | Commercial operation announced in 2015, ExxonMobil technology (11). We saw "tubular" only in a trade headline |
| Levima Green, Zaozhuang, China | 200 kt/a, EVA, tubular | Licence only (12). Start-up **OPEN** |
| Zhejiang Petroleum & Chemical, China | 300 kt/a tubular and 100 kt/a autoclave, mainly EVA | Licence only (13). Start-up **OPEN** |
| European lines around 2005 | Typically 20–100 kt/a | (2, section 3.3.2, p. 62) |

The reference run equals **195 kt/a** at 8,000 h/a (*calculated*; hours **ASSUMED**). That is the size of the new lines and above
the older European ones. The share of EVA in any plant's output is **OPEN**.

## Boundary

- **Inside:** booster, primary and high-pressure compressors; preheater and tube; high- and low-pressure separators; both recycles; wax
  removal; VA distillation and drying; purge; extrusion, underwater cutting, degassing; vent treatment.
- **Entering:** ethylene, vinyl acetate, propene, peroxides in isododecane, stabiliser, nitrogen, water, power.
- **Leaving:** pellets; wax; column residues; purge gas; silo air; wastewater; steam, if raised.
- **Outside:** making ethylene, vinyl acetate, propene and peroxides; foam, film and adhesive making; off-site waste treatment.

| Step | Conditions | Source |
| --- | --- | --- |
| Primary compression, ethylene and recycle | 4.0 to about 28 MPa | (1, 7:64–67) |
| Fresh VA and propene | VA enters at the high-pressure compressor; propene with the fresh ethylene | (1, 10:24–28) |
| Reactor | 270 MPa at the inlet; 1,700 m, 62 mm bore; four peroxide injections; peaks 240–250 °C | (1, 10:17–21, 10:37–38, 10:50–53) |
| Start temperature | 120–180 °C | (1, 8:5–7) |
| High-pressure recycle | 28 MPa, back to the high-pressure compressor | (1, 8:42–48) |
| Low-pressure recycle | 0.1–0.4 MPa, boosted to about 4 MPa | (1, 8:53–63) |
| VA recovery | VA condenses after each booster stage | (1, 9:3–14) |
| VA purification | Column 1 removes heavy ends, acetic acid and tert-butanol. Column 2 removes acetaldehyde, acetone and methanol. A molecular sieve removes water | (1, 9:31–50) |

**The purification pays off in output.** Without it the same reactor made 22.1 instead of 24.4 t/h, because the peaks had to be 5 °C
lower to hold the melt flow rate (1, 10:55 to 11:3).

## Balance

### Reactor: what the patent runs show

| Run | Ethylene, t/h | VA, t/h | Output, t/h | VA in feed | VA in product | Conversion |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Example 1** (1, 10:37–53) | 78.7 | 17.3 | 24.4 | 18.0% | 18% | **25.4%** |
| Comparative A (1, 10:55 to 11:3) | 78.7 | 17.3 | 22.1 | 18.0% | 18% | 23.0% |
| Example 2 (1, 11:5–18) | 86.4 | 9.6 | 27.3 | 10.0% | 10% | 28.4% |
| Comparative B (1, 11:20–34) | 86.4 | 9.6 | 24.5 | 10.0% | 10% | 25.5% |

Conversion and feed composition are *calculated*. **Feed and product have the same composition.** Both monomers therefore react at nearly the
same rate, and a first model can use one conversion for both. An autoclave patent agrees: 28% in the feed gave 28.0–28.7% in
the product (4, 8:19–24 and Table 2).

### Plant: 1,000 kg of pellets

Total monomer use is 1,020 kg/t, for an 18% grade (2, Table 3.10). **ASSUMED:** the 20 kg/t loss has the composition of the product.

| kg/t | Ethylene | Vinyl acetate | Total |
| --- | ---: | ---: | ---: |
| **Fresh feed** | **836.4** | **183.6** | **1,020.0** |
| Returned from the recycles | 2,389.0 | 525.4 | 2,914.4 |
| **Reactor feed** | **3,225.4** | **709.0** | **3,934.4** |
| Built into the polymer | 820.0 | 180.0 | 1,000.0 |
| Leaves the reactor unreacted | 2,405.4 | 529.0 | 2,934.4 |
| of which lost | 16.4 | 3.6 | 20.0 |

| Where the 20 kg/t goes | kg/t | Status |
| --- | ---: | --- |
| Organic vapours to air | 4.5 | (2, Table 3.10) |
| Hazardous and inert waste | 6.3 | (2, Table 3.10); **ASSUMED** to come from monomer |
| Purge, column residues, wax to fuel, other | 9.2 | By difference; split **OPEN** |

**The totals close by construction,** because returned monomer is found by difference. The equal feed and product compositions above are
the only independent check. The small feeds below are not counted.

### Other feeds

| Feed | kg/t | Status |
| --- | ---: | --- |
| Propene, chain-transfer agent | 0.5–2 | (1, 10:21–23). Part of it joins the polymer |
| Peroxides | 0.2–0.5 | LDPE in tubes (2, Table 3.4), used as a stand-in (**ASSUMED**). EVA value **OPEN** |
| Isododecane, peroxide carrier | | **OPEN**. It leaves with the heavy ends of column 1 |
| Stabiliser, nitrogen | | **OPEN** |
| Water | 2,800 | 2.8 m³/t (2, Table 3.10) |

### Recycle split

- **ASSUMED:** 15% of the unreacted gas stays in the melt at the high-pressure separator, as in `ldpe-1` (D-006). That sends 440 kg/t to the
  low-pressure recycle and 2,494 kg/t to the high-pressure one (*calculated*). The melt then holds 31 wt% of gas.
- **At equal composition** the low-pressure recycle carries 79 kg/t of VA. The real value is probably higher, since VA dissolves better in
  the polymer (2, section 3.3.2, p. 62). This flow sets the size of the columns and is **OPEN**.

### Sensitivity to conversion

| Conversion | Reactor feed, t/t | Returned, t/t | High-pressure compressor, kWh/t |
| ---: | ---: | ---: | ---: |
| 15% (**ASSUMED**) | 6.67 | 5.65 | 1,068 |
| 20% (**ASSUMED**) | 5.00 | 3.98 | 801 |
| **25.4%** (Example 1) | **3.93** | **2.91** | **630** |
| 28.4% (Example 2, a 10% grade) | 3.52 | 2.50 | 563 |

Same pressure and monomer use in every row, and VA counted as ethylene. **Conversion drives the energy use more than any other input.**

## Energy

| Consumer | kWh/t | Basis |
| --- | ---: | --- |
| Booster, 0.15 to 4 MPa, three stages | 52 | *Calculated*, 440 kg/t |
| Primary, 4 to 28 MPa, two stages | 56 | *Calculated*, 836 kg/t fresh and 361 kg/t returned ethylene |
| High pressure, 28 to 270 MPa, two stages | 580–630 | *Calculated*, 3,934 kg/t |
| **Compression** | **688–738** | |
| Extrusion and cutting | 60 | An LDPE homopolymer line, EUR 3/t at EUR 0.05/kWh (2, Table 12.8, p. 217). With degassing extruder: 78 |
| Silo air | 10 | Same table, EUR 0.5/t. EVA needs three to four times the degassing time (p. 62), so more is likely |
| Cooling, refrigeration, columns, pumps, smaller or older lines | 442–492 | By difference; split **OPEN** |
| **Total direct power reported** | **1,250** | (2, Table 3.10); the same value is the BAT level (Table 13.3, p. 260) |

**Method.** Ethylene follows the reference equation of state in CoolProp. **ASSUMED**, as in `ldpe-1`: isentropic efficiencies of 0.80, 0.82
and 0.85, a drive efficiency of 0.95, 110 MPa between the high-pressure stages, and gas cooled to 40 °C before each stage.

- **High value:** VA is counted as ethylene, kilogram for kilogram.
- **Low value:** the same, but in the high-pressure compressor VA is compressed like a liquid of 934 kg/m³ (8, item 9.7).
- These are two simple cases, not limits. A real design needs a mixture equation of state.
- With 10% or 25% of the gas in the low-pressure recycle, the two values become 665–715 or 734–784 kWh/t.

**Heat of reaction:** about 3.3 GJ/t, against 3.8 GJ/t for LDPE (*calculated* from 107.6 kJ/mol for ethylene, `ldpe-1` D-004, and 1.02 MJ/kg for
VA (8, item 9.16)). How much becomes steam is **OPEN**.

## Variant: 28 wt% vinyl acetate

A producer ran this grade in a tube at 14.3–15.7 thousand lb/h, or 6.5–7.1 t/h, and 248–275 MPa. Peaks were 213–221 °C, with a melt index of
25–30 (3, Table 1, cols. 11–12). The propylene feed was 0.25–1 wt% of the product.

| Quantity | Tubular (3) | Autoclave (4) |
| --- | --- | --- |
| Conversion reported | **OPEN** | **OPEN** |
| Illustration: LDPE rule, 0.075% per °C (2, section 3.2.2.1, p. 41) | 18–21%, from the four temperature rises | 13.5%, from 40 to 220 °C |
| Same, corrected for the lower heat of reaction | 22–26% | 17% |
| Peroxides | **OPEN** | 60–170 ppm of the monomers (4, 7:44–50), or 0.4–1.3 kg/t at 13.5% |

**These conversions are illustrations, not data.** The rule is for ethylene in an adiabatic vessel. The tube also loses heat while it reacts,
and the autoclave's outlet temperature is not given: 220 °C is the top of its range (4, 8:27–30).

At the same 1,020 kg/t, the grade needs 734 kg of ethylene and 286 kg of VA (*calculated*; the loss is **ASSUMED** unchanged).

**Degassing matters more here.** One plant found 6,200 ppm of VA in 28% pellets, and 1,500 ppm with a degassing extruder
(2, Table 12.7, p. 217). That is 6.2 and 1.5 kg/t.

## Library links

| Link | Fit today |
| --- | --- |
| **`ethylene-1`** | Exists. Needs 163 kt/a of its 1,000 kt/a. It delivers at 1.9 MPa, not 4 MPa, which adds about 20 kWh/t (*calculated*) |
| **`vinyl-acetate-1`** | Exists. Needs 36 kt/a of its 200 kt/a. Its 90 ppm of water is above the 30 ppm wanted here (1, 7:46–51), so the sieve stays. Its inhibitor is not modelled |
| **`ldpe-1`** | **The template.** See below |
| `polyethylene-1` | Low-pressure slurry process for HDPE. Only the polymer rule and pellet finishing carry over |
| `polyvinyl-alcohol-1` | No feed link. It is another user of VA, and handles it with methanol at low pressure |
| `tert-butanol-1` | Solvent for the solution variant only |
| Propene | `propylene-pdh-1` or `fcc-1` |
| **Peroxides** | **Gap.** [Brief #1663](1663-organic-peroxides.md) models dibenzoyl peroxide; the peroxyesters and peroxydicarbonate used here (1, 10:30–32) are variants without a process |
| `ethylene-vinyl-acetate` in `lci/open/polymers.yaml` | Same monomer and power figures from the same source (2), so it is **not** an independent check. This entry could replace it |
| [Brief #954](954-hot-melt-adhesive.md), hot melts | Would use the **28%** variant, not the reference grade |

**What changes from `ldpe-1`:**

| Item | `ldpe-1` | EVA, 18% |
| --- | --- | --- |
| Conversion per pass | 31% (**ASSUMED** there) | 25.4% |
| Peak temperature | About 289 °C | 240–250 °C |
| Chain-transfer agent | Propionaldehyde, 2.7 kg/t | Propene, 0.5–2 kg/t |
| Low-pressure recycle | Gas only | VA condenses; two columns and a dryer |
| Materials | Not studied | Acetic acid corrosion (1, 2:17–22) |
| Pellet degassing | Air-swept silos | Three to four times longer (2, p. 62), or a degassing extruder |

## Safety and waste

**Not assessed.** Points for a later review:

- **Runaway decomposition is the main hazard.** Hot VA and EVA form acetic acid and other products that build up in the recycle. In autoclave
  trials with 4% VA in the feed, two runs without a stabiliser decomposed explosively after one and five hours. A phenolic
  stabiliser added after the reactor prevented it during a 21-hour run (4b, 2:22–37, 4:36–68).
- **Let-down heats the mixture.** In those trials it rose from at most 490 °F (254 °C) to 574–603 °F (301–317 °C) (4b, 4:43–50).
- **Emergency relief goes to the air** in LDPE plants, because it must act so fast (2, section 3.2.2, p. 39). For EVA the release would also carry VA.
- **Vinyl acetate** is a class 3 flammable liquid, UN1301, with a flash point of −8 °C and flammable limits of 2.6–13.4% (8, items 2.3, 4.1, 4.2 and 8.2).
- **Silo air** holds too little VA to burn without extra fuel (2, p. 62). VOC emissions of 4.5 kg/t compare with a BAT level
  of 2 kg/t, plus 1.5 kg/t for an 18% grade (2, Tables 3.10 and 13.3).
- **Wastes to follow:** wax, heavy ends with acetic acid and isododecane, light ends with acetaldehyde and methanol, spent
  molecular sieve, off-grade polymer.

## Open points

1. VA in the low-pressure recycle, and column duties and losses.
2. Purge rate, what it holds and where it goes; the 9 kg/t of unexplained loss.
3. Peroxide and isododecane use for EVA in a tube.
4. Conversion and monomer flows for a 28% grade, in both reactors.
5. A mixture equation of state for ethylene, VA and EVA up to 270 MPa.
6. The split of the 1,250 kWh/t, and steam raised.
7. Start-up, reactor type and EVA share of a named plant.
8. Acetic acid formation rate and materials of construction.

## Priority recommendation

**Keep P3, but this is a well-supported candidate.** Both monomers exist in the library, and `ldpe-1` supplies most of the flowsheet.

1. Start from `ldpe-1`: add VA as a second monomer with one common conversion of 25.4%.
2. Add VA condensation, two columns and a dryer. Test the result against 1,020 kg/t and 1,250 kWh/t.
3. Then add the 28% grade, which the hot-melt and solar-cell users need.

## Calculation

```python
# uv run --with CoolProp==8.0.0 python eva.py
from CoolProp.CoolProp import PropsSI

# Reactor runs, t/h: ethylene, VA, output (1, cols. 10-11)
runs = {"Ex 1": (78.7, 17.3, 24.4), "Comp A": (78.7, 17.3, 22.1),
        "Ex 2": (86.4, 9.6, 27.3), "Comp B": (86.4, 9.6, 24.5)}
for k, (e, v, p) in runs.items():
    print(k, "VA in feed", v / (e + v), "conversion", p / (e + v))

# Plant balance, kg per t of pellets
e, v, p = runs["Ex 1"]
feed, prod = {"E": 1e3 * e / p, "VA": 1e3 * v / p}, {"E": 820.0, "VA": 180.0}
for k in feed:
    fresh = 1.02 * prod[k]
    print(k, "fresh", fresh, "returned", feed[k] - fresh, "feed", feed[k], "unreacted", feed[k] - prod[k])
print("loss not located", 20 - 4.47 - 5 - 1.3)
F = sum(feed.values())
print("kt/a", 8 * p, "ethylene", 8 * p * .8364, "VA", 8 * p * .1836)

# Compression, kWh per t of gas
def work(ps, eta, T=313.15):
    w = 0
    for a, b in zip(ps, ps[1:]):
        s = PropsSI("S", "T", T, "P", a * 1e6, "Ethylene")
        lo, hi = 200.0, 700.0                              # isentropic outlet temperature
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if PropsSI("S", "T", m, "P", b * 1e6, "Ethylene") < s else (lo, m)
        w += PropsSI("H", "T", lo, "P", b * 1e6, "Ethylene") - PropsSI("H", "T", T, "P", a * 1e6, "Ethylene")
    return w / eta / 0.95 / 3.6e3
def steps(a, b, n): return [a * (b / a) ** (i / n) for i in range(n + 1)]
boost, prim = work(steps(.15, 4, 3), .80), work(steps(4, 28, 2), .82)
hyper = work([28, 110, 270], .85)
liquid = (270 - 28) * 1e3 / 934 / .85 / .95 / 3.6          # VA as a liquid
for split in (.10, .15, .25):
    lp = split * (F - 1000)
    b, m = lp * boost / 1e3, (836.4 + lp * e / (e + v)) * prim / 1e3
    h = F * hyper / 1e3, (feed["E"] * hyper + feed["VA"] * liquid) / 1e3
    print("LP share", split, "LP gas", lp, "VA in it", lp * v / (e + v), "gas in melt", lp / (lp + 1000),
          "kWh/t", b, m, h, "total", b + m + h[1], b + m + h[0])
for x in (.15, .20, p / (e + v), 27.3 / 96): print("conversion", x, 1 / x, 1 / x - 1.02, hyper / x)
print("ethylene from 1.9 to 4 MPa", .8364 * work([1.9, 4], .82))

# Heat of polymerisation, MJ/t
hE, hV = 107.6e3 / 28.054, 1020.0
q = {w: (1 - w) * hE + w * hV for w in (0, .18, .28)}
print("heat", q)

# 28% grade: temperatures in F from (3, Table 1); LDPE rule (2, p. 41)
for inlet, peak in (((276, 345, 275, 290), (430, 426, 415, 415)), ((275, 367, 283, 276), (430, 425, 415, 415)),
                    ((315, 340, 310, 293), (430, 425, 415, 415))):
    x = .075 * sum(b - a for a, b in zip(inlet, peak)) / 1.8
    print("tube, 28%:", x, "corrected", x * q[0] / q[.28])
x = .075 * (220 - 40)
print("autoclave, 28%:", x, "corrected", x * q[0] / q[.28], "peroxide kg/t", .060 / x * 100, .170 / x * 100)
```

## Sources

Read on 2026-12-30. Facts are restated in our own form; no text, table or figure is copied. CoolProp 8.0.0 (I. Bell and contributors, MIT
licence) implements the ethylene equation of Smukala, Span and Wagner (2000), doi 10.1063/1.1329318, which was not read here.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [US 10,005,862 B2](https://patents.google.com/patent/US10005862B2/en), Basell Polyolefine, 26 June 2018. Read in full | Reference run, flowsheet, VA purification | US patent text † |
| 2 | European Commission JRC, Reference Document on Best Available Techniques in the Production of Polymers. Read in the [final draft of October 2006](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf); printed page numbers. The [adopted edition of August 2007](https://eippcb.jrc.ec.europa.eu/reference/polymer-production) could not be opened. Sections 3.2.2, 3.3.2, 12.2.3.5 and 13.2 | Monomer, power, emissions, LDPE technical data | Reuse under Commission Decision 2011/833/EU, except third-party parts |
| 3 | [US 11,591,421 B2](https://patents.google.com/patent/US11591421B2/en), ExxonMobil, 28 February 2023. Description and Examples 1 to 3 | 28% grade, tube against autoclave | US patent text † |
| 4 | [US 11,584,814 B2](https://patents.google.com/patent/US11584814B2/en), LG Chem, 21 February 2023. Columns 7 to 10; (4b) [US 4,091,200](https://patents.google.com/patent/US4091200A/en), Dart Industries, 23 May 1978, read in full | Autoclave data; (4b) decomposition | US patent text † |
| 5 | [US 5,135,988](https://patents.google.com/patent/US5135988A/en), Bayer, 4 August 1992. Columns 1 and 2 | Limits of high-pressure and solution routes | US patent text † |
| 6 | [US 3,325,460](https://patents.google.com/patent/US3325460A/en), Farbenfabriken Bayer, 13 June 1967. Columns 1 and 2 | Solution route | US patent text † |
| 7 | [US 6,245,851 B1](https://patents.google.com/patent/US6245851B1/en), Air Products Polymers, 12 June 2001. Columns 1 to 4 | Emulsion route | US patent text † |
| 8 | US Coast Guard CHRIS data sheet, hosted by NOAA: [vinyl acetate](https://cameochemicals.noaa.gov/chris/VAM.pdf), June 1999 | Density, heat of polymerisation, hazards | US government work |
| 9 | Dow, [Elvax 460 product page](https://www.dow.com/en-us/pdp.elvax-460-ethylene-vinyl-acetate-copolymer.1893117z.html) | A sold 18% grade | No open licence; single facts |
| 10 | LyondellBasell, [Lupotech brochure](https://www.lyondellbasell.com/globalassets/lyb/our-solutions/technologies/petrochemical/polyethylene/cta/Lupotech.pdf), two pages | Reactor types, VA range, line sizes | No open licence; licensor's statements, single facts |
| 11 | M. Bailey, [Sipchem starts up manufacturing facility for EVA and LDPE](https://www.chemengonline.com/sipchem-starts-manufacturing-facility-eva-ldpe/?printmode=1), Chemical Engineering, 1 April 2015 | Operating plant | No open licence; single facts |
| 12 | LyondellBasell, [licence to Levima Green](https://www.lyondellbasell.com/en/news-events/products--technology-news/lyondellbasell-licenses-lupotech-t-technology-to-levima-green-advanced-materials-co.-ltd) | Licensed capacity | As 10 |
| 13 | LyondellBasell, [licence to Zhejiang Petroleum & Chemical](https://lyondellbasell.com/en/news-events/products--technology-news/zhejiang-petroleum--chemical-co.-ltd.-again-selected-lyondellbasells-high-pressure-ldpe-technology) | Licensed capacity | As 10 |

† The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text is typically not under copyright, apart
from marked exceptions. Whether a patent is still in force was not checked, nor was freedom to operate.

**Not read, no values used:** the Ullmann articles named in the issue, and the ProBas and Carbon Minds datasets. The issue's
notes on them served only as pointers.
