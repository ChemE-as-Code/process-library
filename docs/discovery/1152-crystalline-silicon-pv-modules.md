---
stage: design-brief/v1
issue: 1152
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
    document: 1152-crystalline-silicon-pv-modules.md
    issue: 1152
    author: claude
  sha256: cf477ebeb85eb82aeb7b98e507dbc6b3914e10eb10b15fb86b7887730a6b170f
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Reference case sets 1 m² of module, also per kWp at 228 Wp/m², and an ASSUMED 5 GWp/y
          on one site, or 21.9 million m²/y.
      feeds:
        state: present
        evidence: Silicon balance and Bill of materials give 452 g polysilicon, 10.0 kg glass, 0.875 kg
          encapsulant and 2.13 kg aluminium per m². Chemicals, water, emissions and waste lists the cell
          chemicals.
      product_grade_state:
        state: present
        evidence: Reference case defines a packed, framed glass-glass module with n-type TOPCon cells,
          2.279 m × 1.134 m with 144 half cells and 22.8% efficiency.
      route:
        state: present
        evidence: Decision and Options select TOPCon cells on Czochralski n-type wafers over PERC, heterojunction,
          back contact, cast wafers and glass-backsheet modules.
      boundary:
        state: present
        evidence: Boundary runs from purchased polysilicon through ingot, wafer and cell to the packed
          module, with wastewater and exhaust treatment inside. Polysilicon, glass, films, pastes, profiles
          and use are outside.
      assumptions:
        state: present
        evidence: 'Marked: capacity, site, glass density, remelting of crop ends, use of the wafer format
          in this module, and a residual of 30.5 g/m² that closes the silicon balance.'
      comparison:
        state: present
        evidence: Silicon balance compares 1.98 g/Wp with an industry figure of 2.1 and 2.0. Electricity
          sets 31.8 beside 53.5 kWh/m² in an older inventory, and the mass is 13.8 against 12.1 kg/m²
          on a data sheet.
      target:
        state: present
        evidence: Missing before a process entry names a block flow diagram with this balance as its stream
          table, after two data points are settled.
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Running the printed script gives the stated values: 452.5, 7.9,
        123.1, 30.5, 8.5 and 282.5 g/m² silicon, 31.8 and 53.5 kWh/m², 139 and 274 kWh/kWp, 11.7 and 13.8
        kg/m², 9,900 t/y polysilicon, 700 GWh/y, 72 t/y silver and 25 g/m² calcium fluoride. The 1.75
        kg/m² excess over the data sheet is stated, not hidden. The gate matches the thin-film brief with
        its 18.0% efficiency.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [B] Tables 9, 12, 16 and 19, 32 and 17.7 kWh, 4.76 against 4.92 kWh/m² and
        crucible loss; [C] 22.3 kWh/kg and 79,000 kWh per million wafers; [E] size, 22.64-22.83%, 31.2
        and 27.0 kg; [R] 22.8%, 55 µm kerf, 64% PERC, 83%, 90% and 74% shares, 15 mg/W silver; [T] shares,
        outputs, capacities, 130 µm wafer, 2.0 mm glass and 9,704 kgce. [A] was read, but its supplementary
        tables and data are not in the text. Unreachable: [D], excluded by robots.txt. No mismatch found.'
    open:
    - 'The brief holds the block flow diagram until a current module line record (electricity, materials,
      rejects) and a second TOPCon cell source are found, and leaves the entry split and the gate shared
      with #1660 to a person. Needed: these two records and the two decisions.'
    - 'Sources not read: the supplementary tables and data of [A] (not in the retrieved article), which
      carry 5.83 kWh/m² cell electricity, all cell chemicals, 471 g/m² polysilicon and 3.50 g/m² silver;
      [D] (excluded by robots.txt), which carries 9.53 kWh/m². Needed: a check of the supplementary files
      of [A], then of [D].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured TOPCon emissions of fluoride, nitrogen oxides, nitrous oxide and organic vapours.
    - Ingot yield, remelted share and breakage from one plant and year, to replace the residual.
    - 'Polysilicon specification from #1148.'
---
# Crystalline-silicon photovoltaic modules

**Unreviewed discovery brief** for [#1152](https://github.com/ChemE-as-Code/process-library/issues/1152), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is reserved. Calculation maturity is **not assessed**.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value for which no usable open source was found, and *calculated* our own arithmetic, reproduced by the [script](#calculation).

## Decision

**Reference case: a framed glass-glass module with n-type TOPCon cells on Czochralski (Cz) wafers.** TOPCon stands for tunnel oxide passivated contact. The chain starts with purchased polysilicon and ends at the packed module.

- **It is what the industry makes now.** TOPCon had about 75% of the cell market in 2025 [T, p. 48], and double-glass bifacial modules about 70% of the module market [T, p. 51].
- **It has open cell data.** One openly licensed inventory uses figures from a TOPCon manufacturer [A].

Main findings:

1. **Silicon: 452 g of polysilicon per m² of module ends as at most 283 g in the cells** (62%, *calculated*). Sawing alone takes 123 g.
2. **Electricity: about 32 kWh/m², or 139 kWh/kWp, without polysilicon** (*calculated*). An older data set gives 53 kWh/m². The module step is the weakest part: its 14 kWh/m² dates from 2018.
3. **Mass: glass is 72% of the 13.8 kg/m² bill of materials** (*calculated*). That total is 15% above a product data sheet, so some older entries are too high.
4. **Emissions: no usable measured set was found for TOPCon cells.** The open inventory reuses the figures of an older cell type.

## Reference case

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | **1 m² of module**, also stated **per kWp** | – |
| Module efficiency | **22.8%**, so 228 Wp/m² and 4.386 m²/kWp at 1,000 W/m² | **Roadmap forecast** for 2024, the average of mass-produced TOPCon modules, from a survey of 2023 [R, p. 48]; not a measured average. The data sheet in the next row gives 22.64–22.83% [E]. Conversion *calculated* |
| Module | 2.279 m × 1.134 m, 144 half cells, aluminium frame | One 585–590 W data sheet [E]. 2.584 m² and 589 Wp (*calculated*) |
| Glass | 2.0 mm front and back | 2.0 mm is the mainstream thickness [T, p. 51] |
| Wafer | n-type, 182.2 mm × 183.75 mm, 130 µm | A traded format [T, p. 47]; its use in this module is ASSUMED |
| Cell area | 0.933 m² per m² of module | *Calculated* for square corners; an older inventory uses 0.935 [B, Table 19] |
| Capacity | 5 GWp/y, all stages on one site | ASSUMED. 21.9 million m²/y (*calculated*) |
| Site | China | ASSUMED; it made 96.6% of all wafers in 2025 [T, p. 46] |

## Boundary

| Stage | Main feeds | Intermediate or product | Main losses |
| --- | --- | --- | --- |
| **1. Ingot** | Polysilicon, phosphorus dopant, argon, crucibles | Cz ingot | Crucible residue, crop ends |
| **2. Wafer** | Ingot, diamond wire, water, cleaning chemicals | Wafer, m² | Kerf (saw dust), broken wafers |
| **3. Cell** | Wafer, etchants, process gases, silver paste | Tested cell, m² | Broken cells, fluoride sludge, exhaust |
| **4. Module** | Cells, glass, encapsulant, ribbon, junction box, frame | **Packed module** | Rejected laminates, film trim |

- **Outside:** polysilicon, which stays with [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148); making glass, films, pastes and aluminium profiles; mounting, inverter, use and recycling.
- **Inside:** on-site wastewater and exhaust treatment.
- **Remelting:** crop ends are remelted inside stage 1. Kerf leaves as waste. Both are ASSUMED.
- **Thin film** stays with the [cadmium telluride brief](1660-thin-film-pv-modules.md).

**Same gate as the thin-film brief.** That brief proposes the packed module with laminate, junction box and frame inside, and results with and without the frame. This brief accepts both. The two can be compared per m² and per Wp, but its reference efficiency is 18.0%, not 22.8%.

## Process steps

| Step | What happens | Evidence |
| --- | --- | --- |
| Crystal growth | Polysilicon is melted and pulled. Recharged Cz (several ingots from one crucible) leads | [R, p. 9] |
| Squaring and sawing | The ingot is cut into blocks and sliced by diamond-coated wire. Wire with a **tungsten core** had replaced wire with a **steel core** in over 90% of slicing by 2025; wire diameter 29 µm | [T, p. 47]. It writes only "tungsten" and "diamond" wire; that both carry diamond and differ in the core is our reading |
| Texturing | Potassium hydroxide with additives | [R, p. 18] |
| Emitter | Boron diffusion, about 90% with boron trichloride in 2023 | [R, p. 21] |
| Edge and rear etch | Oxide removed with hydrogen fluoride, silicon with potassium hydroxide; about 83% share. It avoids nitric acid and its fumes | [R, p. 21] |
| Rear contact | Thin tunnel oxide and phosphorus-doped silicon layer. Low-pressure deposition had about 74% in 2023 | [A, introduction; R, p. 24] |
| Passivation | Aluminium oxide on the front, silicon nitride on both sides | [A, introduction] |
| Metal contacts | Silver paste, screen printed and fired; laser-assisted firing is widespread | [R; T, p. 48] |
| Module | Cells are cut, connected with ribbon, laminated between glass, framed and tested | [T, p. 51]; order ASSUMED |

Temperatures, pressures, cycle times and lamination conditions are **OPEN**.

## Options

Shares and output are for 2025 unless stated. **Capacity is not output.**

| Option | Demonstrated scale | Why not the reference |
| --- | --- | --- |
| **TOPCon, Cz n-type** | About 75% of cells [T, p. 48] | **Reference** |
| PERC (passivated emitter and rear cell), Cz p-type | 64% in 2023 [R, p. 32]; at most about 14% in 2025 (*calculated* remainder) | Being replaced |
| Heterojunction | About 5% [T, p. 48] | Thinner wafer (110 µm), different coating line |
| Back contact | About 6% [T, p. 48] | No open inventory found |
| Cast multicrystalline wafer | Under 1% in 2023 [R, p. 12] | Practically gone |
| Ribbon or shaped growth | Present output **OPEN** | No current open data found |
| Glass-backsheet module | Up to about 30% of modules (*calculated* remainder) | A useful variant; the same data sheet lists 27.0 kg against 31.2 kg [E] |

**World scale.** All figures are from T, pp. 46–49. The cell and module totals include thin film.

| | Output 2024 | Output 2025 | Capacity, end of 2025 |
| --- | ---: | ---: | ---: |
| Wafers | 804 GW | 742 GW | 1,319 GW/y |
| Cells | – | 779 GW | 1,405 GW/y |
| Modules | 726 GW | 722 GW | 1,531 GW/y |

## Silicon balance

Basis: 1 m² of module, which needs 0.933 m² of cells and 0.961 m² of wafers (*calculated*).

| Silicon | g/m² module | Share | Basis |
| --- | ---: | ---: | --- |
| **In: polysilicon** | **452.5** | **100%** | 471 g per m² of wafer, roadmap forecast for 2024 [A, Suppl. Table 5, from R] |
| Crucible residue | 7.9 | 1.7% | 1.5–2% of the feed [B, section 3.2.5]; midpoint |
| Kerf | 123.1 | 27.2% | 55 µm, 2023 [R, p. 9] |
| Other ingot and wafer loss | 30.5 | 6.7% | *Calculated* **residual** |
| Wafers lost in the cell line | 8.5 | 1.9% | 1.03 m² of wafer per m² of cell [B, Table 16] |
| **Out: silicon in cells** | **282.5** | **62.4%** | 130 µm [T, p. 47] |

- **The balance closes only through the residual.** It covers crop ends that are not remelted, squaring, sawing rejects and the mismatch between data years (2023 to 2025). The 3% cell-line loss traces back to 2011 data.
- **The cell figure is an upper limit.** Silicon etched away in texturing is not deducted; the amount is **OPEN**.
- **Cell breakage in the module line** is taken as zero; **OPEN**.
- **Cross-check.** The feed equals 1.98 g/Wp (*calculated*). The industry figure is 2.1 g/W for 2024 and 2.0 g/W for 2025 [T, p. 46].

At 5 GWp/y the site needs about 9,900 t/y of polysilicon and produces 2,700 t/y of kerf, counted as dry silicon (*calculated*).

## Bill of materials

| Material | kg/m² module | g/Wp | Basis |
| --- | ---: | ---: | --- |
| Glass, front and back | 10.0 | 43.9 | 2 × 2.0 mm; density 2,500 kg/m³ ASSUMED |
| Encapsulant film | 0.875 | 3.8 | [B, Table 19], glass-backsheet module |
| Silicon in cells | 0.283 | 1.24 | Balance above |
| Junction box plastic | 0.295 | 1.29 | [B, Table 19] |
| Silicone sealant | 0.122 | 0.54 | [B, Table 19] |
| Copper | 0.103 | 0.45 | [B, Table 19] |
| Solder (tin and lead) | 0.0136 | 0.060 | [B, Table 19] |
| Bypass diodes | 0.0028 | 0.012 | [B, Table 19] |
| Silver | 0.0033 | 0.014 | 3.50 g per m² of cell, roadmap forecast for 2024 [A, Suppl. Table 5, from R] |
| **Total without frame** | **11.7** | **51.3** | *Calculated* |
| Aluminium frame | 2.13 | 9.3 | [B, Table 19] |
| **Total with frame** | **13.8** | **60.6** | *Calculated* |

- **Mass check: the total is 1.75 kg/m² too high.** The data sheet gives 31.2 kg, or 12.1 kg/m² [E]. The rows from B describe smaller modules of about 2011, with relatively more frame and junction box per m². The sheet does not state its glass thickness. A current bill of materials is **OPEN**.
- **Backsheet variant.** One glass pane is replaced by a polymer sheet. B lists 0.346 kg/m² of polyester and 0.112 kg/m² of polyvinyl fluoride film for it.
- **Encapsulant type.** EVA-based film had 53.4% of the market in 2025 and co-extruded EVA-polyolefin film 41% [T, p. 51].
- **Silver.** 14.3 mg/Wp (*calculated*), against about 15 mg/W at cell level for 2023 [R, p. 16]. The site would use about 72 t/y.
- **Rejects** and film trim are not included; **OPEN**.

## Electricity

Two sets are shown side by side, not averaged. All values are kWh per m² of module, converted with the yields above.

| Stage | Reference | Source value | Older set [B], China |
| --- | ---: | --- | ---: |
| Ingot | 10.1 | 22.3 kWh/kg silicon, 2024 average in China [C] | 18.3 |
| Wafer | 2.3 | 79,000 kWh per million wafers, 2024 [C] | 4.6 |
| Cell | 5.4 | 5.83 kWh per m² of cell, one manufacturer [A, Suppl. Data 1] | 16.5 |
| Module | 14.0 | Same value as the older set | 14.0 |
| **Total per m²** | **31.8** | | **53.5** |
| **Total per kWp** | **139** | At 22.8% | **274**, at 19.5% |

- **Ingot.** The 22.3 kWh is applied to each kg of polysilicon fed (ASSUMED). B uses 32 kWh/kg.
- **Wafer.** The wafer size behind the average is not stated; ours is ASSUMED. The same year's average energy use, 9,704 kg of coal equivalent per million wafers [T, p. 47], gives the same electricity at 0.1229 kg/kWh (*calculated*; factor ASSUMED).
- **Cell: a threefold spread.** B gives 17.7 kWh/m² for an older cell type. A third paper uses 9.53 kWh/m² for TOPCon, but that is its own scaling of a PERC value [D, Table 1]. It is not known whether 5.83 kWh includes clean rooms, cooling and waste treatment.
- **Module.** 14.0 kWh/m² comes from a 2018 cost study cited by B. A newer open value is **OPEN**.
- **The frame does not change these totals**, since its assembly is not reported separately.

The 5 GWp/y site would need about 700 GWh/y (*calculated*).

## Chemicals, water, emissions and waste

**Cell chemicals**, in g per m² of cell, from the TOPCon manufacturer [A, Suppl. Data 1]:

| Input | g/m² | Use (our reading) |
| --- | ---: | --- |
| Hydrogen fluoride | 12.9 | Oxide removal |
| Potassium hydroxide | 7.6 | Texturing, silicon removal |
| Hydrogen peroxide | 21.6 | Cleaning |
| Hydrochloric acid | 5.5 | Cleaning |
| Boron trichloride | 16.4 | Emitter |
| Silane | 3.1 | Nitride and silicon layers |
| Ammonia | 6.7 | Nitride layers |
| Nitrous oxide | 8.9 | Oxide layers |
| Trimethylaluminium | 0.15 | Aluminium oxide |
| Phosphine | 0.026 | Doping |
| Oxygen / nitrogen / hydrogen | 159 / 112 / 46 | Furnace and purge gases |

These are lower than for PERC in the same source, which lists 74.7 g of hydrogen fluoride. We cannot tell whether the TOPCon line recycles acid or the reporting differs.

**Water**

| Stage | Amount | Source |
| --- | --- | --- |
| Ingot | 4.0 kg deionised and 5.1 m³ cooling water per kg | [B, Table 9], data of about 2011 |
| Wafer | 56 kg deionised per m² of wafer | [B, Table 12], data of about 2011 |
| Cell | 3.0 kg deionised and 106 kg cooling water per m² of cell | [A, Suppl. Data 1]. The PERC list has 39.4 kg deionised, so 3.0 kg looks low |
| Module | 5.0 kg per m² of module | [B, Table 19], data of about 2011 |

**Emissions and waste**

| Flow | Estimate | Status |
| --- | --- | --- |
| Fluoride to treatment | At most 25 g of calcium fluoride per m² of cell | *Calculated* from all hydrogen fluoride fed; dry, without excess lime. Fluoride left in treated water is **OPEN** |
| Hydrogen fluoride to air | 4.9 mg per m² of cell | [A], copied from PERC |
| Nitrogen oxides, cell | 50 mg per m² of cell | [A], copied from PERC. A line without nitric acid may emit less |
| Nitrogen oxides, ingot | 34 g per kg of ingot | [B, Table 9], data of about 2011 with nitric acid cleaning; probably out of date |
| Silicon sludge | 123 g of dry silicon per m² of module | Silicon balance. Water and wire debris **OPEN** |
| Fluorinated gases | 0.25 g of CF₄ and 0.12 g of C₂F₆ per m² of cell | [A], copied from PERC. **No fluorinated gas is among the inputs**, so not used here |
| Organic vapours | **OPEN** | A lists 194 g per m² of cell, far more than any solvent it lists. Not used |
| Nitrous oxide, unreacted | **OPEN** | A strong greenhouse gas; it depends on the exhaust abatement |

A states that its TOPCon and PERC cells are given the same waste outputs [A, Suppl. Table 1]. This is why no emission figure above counts as TOPCon evidence.

## Links in this library

| Item | Relation |
| --- | --- |
| [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148) polysilicon | **Direct feed**, still an open issue |
| `silicon-metal-1` | Two steps upstream. Its product is 99.27% silicon, so it cannot feed the ingot directly |
| [Thin-film modules](1660-thin-film-pv-modules.md) | Shares the module gate |
| [Glass](1019-glass-manufacture.md) | Module glass; the open LCI file also has `glass-solar-low-iron` |
| [EVA](1120-ethylene-vinyl-acetate.md) | Its solar grade is a variant; film making is missing |
| [Monosilane](1696-monosilane-disilane.md) | Silane for the cell line |
| [Silver recovery](798-silver-recovery-refining.md) | Silver; paste making is missing |
| [Fluorinated gases](1122-fluorinated-specialty-gases.md) | Only if a line uses them |
| [Ultrapure water](815-ultrapure-water-semiconductor.md) | Quality is set for chips; need for cells unchecked |
| `hydrogen-fluoride-1`, `hydrogen-peroxide-1`, `ammonia-1`, `hydrated-lime-1`, `asu-1` | Chemicals and gases; purity grades unchecked |
| `aluminium-1`, `copper-sx-ew-1` | Metal for frame and ribbon; shaping not included |
| [#1235](https://github.com/ChemE-as-Code/process-library/issues/1235) | Chip making has similar steps but a different product |

## Missing before a process entry

1. **Module line:** current electricity, bill of materials and reject rate for a large glass-glass module.
2. **Cell line:** a second TOPCon source for electricity and water, with a stated boundary.
3. **Emissions:** measured fluoride, nitrogen oxides, nitrous oxide and organic vapours for a TOPCon line.
4. **Silicon:** ingot yield, remelted share and breakage from one plant and one year, to replace the residual.
5. **Ingot:** argon, crucible and cooling water use with recharged pulling.
6. **Polysilicon:** the product specification from #1148.
7. **Decisions for the maintainers:** the shared gate with #1660, and one entry or a chain of three (wafer, cell, module). We suggest three linked stages, because wafers and cells are traded.

This is mostly a discrete-parts line. A mass and energy balance per m² fits it better than a flowsheet; only crystal growth, furnaces and wastewater treatment need unit models.

**Next deliverable:** a block flow diagram with this balance as its stream table, once points 1 and 2 are settled.

## Calculation

Python 3, no packages needed.

```python
module = 2.279 * 1.134                 # m2 [E]
cell = 72 * 0.1822 * 0.18375 / module  # m2 cell per m2 module, square corners
wafer = 1.03 * cell                    # [B, Table 16]
rho, watt = 2.33, 228                  # g/(m2 um) [B]; Wp/m2 [R]

# Silicon, g per m2 module
poly = 471 * wafer
melt = 0.0175 * poly
kerf = 55 * rho * wafer
cells = 130 * rho * cell
broken = 130 * rho * (wafer - cell)
other = poly - melt - kerf - broken - cells
print([round(x, 1) for x in (poly, melt, kerf, other, broken, cells)], poly / watt)

# Electricity, kWh per m2 module
new = [poly / 1000 * 22.3, 0.079 / (0.1822 * 0.18375) * wafer, 5.83 * cell, 14.0]
old = [0.595 * 1.03 * 0.935 * 32, 4.76 * 1.03 * 0.935, 17.7 * 0.935, 14.0]
print(new, sum(new), sum(new) / watt * 1000)
print(old, sum(old), sum(old) / 195 * 1000)

# Mass, kg per m2 module
silver = 3.50e-3 * cell
laminate = (2 * 2.0 * 2.5 + 0.875 + cells / 1000 + 0.295 + 0.122
            + 0.103 + 0.0129 + 0.000725 + 0.00281 + silver)
print(laminate, laminate + 2.13, 31.2 / module, silver / watt * 1e6)

# Site of 5 GWp/y: m2, t polysilicon, t kerf, GWh, t silver
area = 5e9 / watt
print(area, poly * area / 1e6, kerf * area / 1e6, sum(new) * area / 1e6, silver * area / 1000)
print(12.9 * 78.07 / (2 * 20.006))     # g CaF2 per m2 cell
print(9704 / 0.1229)                   # kWh per million wafers
```

## Source register

Read on 2026-12-30. "Facts only" means that single values are restated with their source and nothing is copied. Page numbers are the printed ones.

| Key | Source | Part read, use and terms |
| --- | --- | --- |
| A | [Maximising environmental savings from silicon photovoltaics manufacturing to 2035, Nature Communications, 2026](https://doi.org/10.1038/s41467-026-69165-x) | Introduction, methods, Supplementary Tables 1, 5, 8 and 11, Supplementary Data 1 and 2. **CC BY 4.0.** Only the inventory amounts are used, no impact results. Its background data come from ecoinvent, from which nothing is taken. Its per-Wp factors include performance ratio and first-year degradation, so we do not use them. It takes silver and polysilicon use from the 2024 edition of R |
| B | [IEA PVPS Task 12, Life Cycle Inventories and Life Cycle Assessments of Photovoltaic Systems, 2020](https://iea-pvps.org/wp-content/uploads/2020/12/IEA-PVPS-LCI-report-2020.pdf), T12-19 | Sections 2.1 and 3.2.5–3.2.7, Tables 9, 11, 12, 16 and 19. **No licence statement and no data-mining ban found.** Facts only. Many amounts trace to a 2014 report on 2011 plants, electricity to 2018–2020 sources. Wafer electricity is 4.92 kWh/m² in Table 11 and 4.76 in Table 12; we use the latter |
| C | [TaiyangNews, China updates solar PV energy consumption and efficiency standards, 17 September 2025](https://taiyangnews.info/technology/china-updates-solar-pv-energy-consumption-efficiency-standards) | Article read through a page-reading tool. Secondary report of averages from the China Photovoltaic Industry Association; the original was not read. Facts only |
| D | [A Comparative Environmental Life Cycle Assessment of Solar PV Modules, Sustainability 18, 5729, 2026](https://doi.org/10.3390/su18115729) | Inventory section and Table 1. **CC BY.** Comparison only |
| E | [Isola, data sheet for 585–590 W TOPCon modules](https://cdn.enfsolar.com/z/pp/2025/6/d2278fleay0/topcon-585w-590w-2279x1134x30.pdf) | Size, weight, cell count. Manufacturer document, no reuse terms seen; facts only |
| R | [International Technology Roadmap for Photovoltaics, 15th edition, VDMA, 2024](https://www.qualenergia.it/wp-content/uploads/2024/06/ITRPV-15th-Edition-2024-2.pdf) | Passages on wafers, cells and modules. Industry survey for 2023 with forecasts. **Copyright VDMA**; facts only, no chart reproduced |
| T | [IEA PVPS Task 1, Trends in Photovoltaic Applications 2026](https://iea-pvps.org/wp-content/uploads/2026/09/Trends-In-PV-Applications-2026.pdf) | Passages on pages 2, 8, 44, 46–49 and 51. **Free to use, copy and redistribute with credit**, except some images. |
| – | [IEA PVPS Task 12, Life Cycle Inventories of Photovoltaic Systems, 2026](https://iea-pvps.org/key-topics/t12-lci-pv-systems-2026/), T12-33 | **Not used; no value taken.** The [thin-film brief](1660-thin-film-pv-modules.md) records terms of CC BY-NC-SA 4.0 with a ban on text and data mining. It is the obvious source for the gaps above, if its publisher gives permission |
| – | Ullmann's chapters [Crystal Growth](https://doi.org/10.1002/14356007.a08_099.pub2) and [Photovoltaic Cells](https://doi.org/10.1002/14356007.a20_161) | **Not accessed**; known only through the scope notes in #1152. No value taken |
| – | HiQLCD | Named in #1152 as a discovery lead. **Not accessed** |

No text, table, figure or licensed-database value is reproduced. Patent status and freedom to operate were not checked.
