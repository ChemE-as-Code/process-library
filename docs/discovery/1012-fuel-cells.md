---
stage: design-brief/v1
issue: 1012
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: null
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
    document: 1012-fuel-cells.md
    issue: 1012
    author: claude
  sha256: cf06d44e5b187e4b52f4225d3f7c476b5dc75ae9362fdc7630b2cb7f66ba6a7e
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and functional unit sets 1 kW net of a 150 kW stack at the plant gate. Checks
          use the 20,000 stacks per year assumed in [1].
      feeds:
        state: present
        evidence: Boundary lists Pt/C catalyst, ionomer, alcohols, bought membrane, diffusion layer and
          plates. Bill of materials quantifies them, such as 0.430 g Pt and 0.126 m² membrane per kW.
      product_grade_state:
        state: present
        evidence: Product is a conditioned, tested hydrogen/air PEM stack of 400 cells with 400 cm² active
          area, rated 150 kW net at end of life.
      route:
        state: present
        evidence: Routes selects a catalyst-coated membrane with flexible graphite plates. Use of the
          pair at one site is declared unverified.
      boundary:
        state: present
        evidence: Boundary runs from ink mixing to the power test. Membrane and plate manufacture, platinum
          refining and system assembly are outside.
      assumptions:
        state: present
        evidence: ASSUMED items include the membrane density, the plate mass per assembly, use of the
          patent ink and linear scaling of conditioning power.
      comparison:
        state: present
        evidence: Platinum table compares 0.373 g/kW with 0.376 for the Mirai stack and 0.923 for a truck
          system sized for 25,000 h.
      target:
        state: absent
        evidence: No next work output is named. Open points lists data to find and decisions to take,
          and the opening says what is missing before a folder.
    consistency:
      confirmed: false
      evidence: 'Product duty and platinum basis disagree. Graphite plates are chosen for service beyond
        25,000 h in heavy-duty or stationary use, while the 0.373 g/kW loading is said not to suit a 25,000
        h stack without a check. Recomputed arithmetic agrees: bill of materials, ink table (6.873 g/kW),
        51.8 g H2/kW and the three platinum cases.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] stack design, areas, yields and rounded annual demand; [2] Mirai platinum,
        output and patch coating, both sets of coater powers, hot press, sub-gasket and conditioning figures;
        [5] coater, plate masses, hydrogen flows, 90 % platinum return and 34 kW for 3 h; [6] ink recipe,
        loadings and decal transfer; [7] truck loading, 56.4 m², 20 µm membrane and 0.5 kg/m² plates,
        without saying per plate or pair. Not read: [3] and [4], where only the repository record page
        was obtained; [8] (HTTP 403); [9] (excluded by robots.txt). For [10] only the project page was
        read, so its water and hydrogen values are unchecked.'
    open:
    - Choose the lifetime and duty of the stack. It decides whether platinum is near 0.37 or 0.92 g/kW
      and whether the reason for graphite plates holds (open point 8).
    - The brief holds the process folder until a named plant with this membrane and plate combination
      and metered plant energy are found. Supply both, or decide to start on the modelled design without
      them.
    - 'Unread sources: [4] (record page only) carries the 25,000 h life that decides the choice of graphite
      plates; [3] (record page only) carries the scale of the rejected coated-substrate route; [8] (HTTP
      403) and [9] (excluded by robots.txt) carry the two alternative inks. Needed: a person reads the
      cited pages, first [4, p. 24].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Solvent abatement, cleaning solvent and conditioning hydrogen measurements.
    - Mass of diffusion layer, seals and end hardware for the inventory.
    - Explosion, hydrogen and platinum dust hazard review.
---
# PEM fuel-cell stack, 150 kW, from bought-in components

[Issue #1012](https://github.com/ChemE-as-Code/process-library/issues/1012) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Proposed, unreviewed

**Keep P3.** The platinum, membrane, gas diffusion layer and plate areas of one
defined stack can be calculated from public data. The selected combination of
coated membrane and graphite plates has no named plant with published output, and
no metered plant energy was found. Both are needed before a process folder.

## Product and functional unit

The product is a hydrogen/air proton-exchange membrane (PEM) stack for heavy-duty
or stationary use, rated **150 kW net at end of life**, with 400 cells of 400 cm²
active area [1, Table 2]. The functional unit is **1 kW net of this stack,
conditioned and tested, at the plant gate**. One stack is 150 functional units.
Packaging and the balance of plant are excluded.

This brief covers making the stack, not running it. Solid oxide, phosphoric acid,
molten carbonate and alkaline cells are different products made by different
processes. Their production scale was not researched and is **OPEN**.

[1] is a set of modelling assumptions for a planned capacity of 20,000 stacks a
year, not a plant record. It calls them representative rather than absolute. It
puts present industrial capacity below 2,000 stacks a year [1, p. 1].

## Routes and demonstrated scale

| Step | Option | Demonstrated scale found | Evidence limit |
| --- | --- | --- | --- |
| Catalyst layer | **Catalyst-coated membrane (CCM)**: ink coated on the membrane, or on a film and transferred | Toyota coated catalyst in patches on the membrane for the Mirai stack [2, p. 130]. Reported output was about 3,000 cars a year in 2016 [2, p. 88] | A cost study citing a Toyota talk and a newspaper. It reports patch coating as shown only at 1,000–3,000 systems a year, not at high volume [2, p. 130]. Plant and line data OPEN |
| | Catalyst-coated substrate, also called gas diffusion electrode: ink coated on the diffusion layer, then pressed to the membrane | BASF Fuel Cell coated cloth 1.17 m wide and about 300 m long, and sold a product from the programme in March 2012 [3, pp. 1, 50] | High-temperature membrane product, not this stack type. Annual output OPEN |
| Bipolar plate | **Flexible graphite**, embossed, resin-impregnated and glued | Described as the only known plates with more than 25,000 h of service [4, p. 24] | Plates made per year OPEN |
| | Coated metal, stamped and welded or gasketed | Titanium plates in the Mirai stack [2, p. 90]: 370 cells × 3,000 stacks ≈ 1.1 million cells a year (calculated) | Same source limits as the first row. The reference design in [2] is steel, not titanium |
| | Moulded graphite composite | Used by plate developers [5, p. 40] | Quantity OPEN |

**Select the CCM.** It is the option with evidence from a low-temperature PEM stack
in series production, and it has a patent example that gives ink masses, loadings
and drying conditions for one roll [6].

**Select flexible graphite plates.** Service life decides for a heavy-duty or
stationary stack. The cost study moved its medium-duty design from steel to
graphite for that reason [4, p. 24]. Evidence for CCM and for graphite plates comes
from different products, so deployment of the pair at one site stays **unverified**.

## Boundary

- **In:** carbon-supported platinum catalyst, ionomer dispersion, alcohols and
  water, reinforced membrane, gas diffusion layer, bipolar plates, seals, end
  hardware, electricity, and hydrogen and air for conditioning. The membrane, the
  diffusion layer and the plates are bought in.
- **Process:** ink mixing and milling; slot-die coating of both electrodes;
  drying; inspection; edge framing; hot pressing with the diffusion layers;
  cutting; stacking and compression; leak test; conditioning and power test.
- **Out:** tested stack; dryer exhaust to a thermal oxidiser; rejected coated
  membrane and ink residues to platinum recovery; other scrap; vented or burnt
  conditioning hydrogen; product water.
- **Outside:** platinum mining and refining, catalyst synthesis, ionomer and
  membrane manufacture, plate manufacture, system assembly, use and recycling.

Hot pressing at 160 °C for 90 s and 2 h of conditioning are assumptions of the cost
study for a car stack [2, pp. 148–149, 168]. They are starting points only.

## Bill of materials

All areas and yields are from [1, Tables 2 and 3]. The divisor 150 converts one
stack to 1 kW.

| Item | Arithmetic per stack | Per stack | Per kW net |
| --- | --- | ---: | ---: |
| Platinum on active area | 0.35 mg/cm² × 400 cm² × 400 cells | 56.0 g | 0.373 g |
| Platinum charged | 56.0 g × 1.07 coated border ÷ 0.93 yield | 64.4 g | 0.430 g |
| Membrane | 0.04 m² × 1.10 × 400 ÷ 0.93 | 18.9 m² | 0.126 m² |
| Gas diffusion layer | 0.04 m² × 2 × 400 ÷ 0.99 | 32.3 m² | 0.215 m² |
| Plate assemblies | 400 ÷ 0.99 | 404 | 2.69 |
| Plate assembly area | 0.0615 m² × 400 ÷ 0.99 | 24.8 m² | 0.166 m² |

**Checks.** Multiplied by 20,000 stacks, the charge is 1,289 kg of platinum,
378,000 m² of membrane and 646,000 m² of diffusion layer a year. The source rounds
these to 1,300 kg, 370,000 m² and 650,000 m². They repeat the source's own formulas
and are not independent evidence. Gross power, 1.100 W/cm² × 160,000 cm² = 176 kW,
agrees with its table.

**Where the platinum goes (g per stack):** 56.0 on active area, 3.9 on the border
and 4.5 in the 7 % yield loss, total 64.4. The border is **ASSUMED** to stay in the
stack. For rejects, [5] assumes that a recovery firm returns 90 % of the platinum
and that the other 10 % pays for the work [5, pp. 22, 26, 38]. This is a cost-model
assumption, stated once as material and once as value, not a measured yield. Applied
to the 4.5 g, it returns 4.1 g and leaves a net demand of 60.4 g per stack, or
0.402 g/kW. The charge stays 0.430 g/kW. Measured recovery is **OPEN**. Virgin platinum supply is a gap, linked to
[#1141](https://github.com/ChemE-as-Code/process-library/issues/1141).

**Platinum depends on the design basis.** All three rows are active-area platinum
before border and yield.

| Design | Arithmetic | g Pt/kW net |
| --- | --- | ---: |
| This brief [1] | 3.5 g/m² × 16 m² ÷ 150 kW | 0.373 |
| Mirai stack, figures estimated in [2, p. 89] | 3.65 g/m² × 9.9 m² ÷ 96 kW | 0.376 |
| Truck system sized for 25,000 h [7, Table 1] | 4.5 g/m² × 56.4 m² ÷ 275 kW | 0.923 |

The truck design needs about 2.5 times as much, because it is oversized for ageing
and carries a higher loading. A stack sold with a 25,000 h life should not be given
the 0.373 g/kW figure without checking this.

### Masses that need a further assumption

| Item | Basis | g/kW net |
| --- | --- | ---: |
| Membrane, 20 µm | Thickness from [7, p. 2]; density 2.0 g/cm³ **ASSUMED**; 0.126 m² | 5.0 |
| Flexible graphite plates | 0.5 kg/m² (range 0.4–0.6) [7, Table 2], **ASSUMED** to be per plate assembly | 83 (66–99) |
| Same, if the figure is per single plate | Two plates per assembly | 166 (133–199) |
| Metal plates, for comparison | 51.5 g on 362.5 cm² [5, p. 47] = 1.42 kg/m² | 235 |
| Moulded composite, for comparison | 137.4 g on 362.5 cm² [5, p. 41] = 3.79 kg/m² | 628 |

[7] does not say whether its plate mass is for one plate or for the glued pair.
Resolve this first, since it doubles the largest mass in the table. Mass of the
diffusion layer, seals, frames, current collectors, end plates and compression
hardware is **OPEN**, so no total stack mass is given.

## Ink, solvent and recovery

The reference ink is the patent example [6, ¶0055]. It uses 87 g of 67 wt% Pt/C
(58.29 g Pt, 28.71 g carbon) and 117 g of dispersion at 21.3 % solids (24.92 g
ionomer), diluted to 12 % solids. The solids are 111.9 g, so the liquid is
111.9 × 0.88 ÷ 0.12 = 820.8 g, or 14.08 g per g Pt. Use of this ink at the loading
of [1] is **ASSUMED**. The patent coats only the anode directly on
the membrane, at 0.1 mg Pt/cm² [6, ¶0057]. The cathode, at 0.5 mg Pt/cm², is coated
on a release film and transferred by hot lamination [6, ¶0056, ¶0058]. The film is
not counted below.

| Coating step, g/kW net | In | Out |
| --- | ---: | ---: |
| Pt/C catalyst (0.430 g Pt, 0.212 g carbon) | 0.641 | |
| Ionomer solids | 0.184 | |
| Liquid in the bought dispersion, composition OPEN | 0.679 | |
| 2-Propanol | 2.528 | |
| 1-Propanol | 2.165 | |
| Dipropylene glycol methyl ether | 0.604 | |
| Added water | 0.073 | |
| Dry layer on good product (93 %) | | 0.767 |
| Dry layer on rejects (7 %) | | 0.058 |
| Vapour to exhaust, complete drying **ASSUMED** | | 6.048 |
| **Total** | **6.873** | **6.873** |

The table closes by construction, because the vapour equals the liquid charged. The
solvent split follows the patent's order of addition. Glycol ether is one tenth of
the solvent before dilution, and the 166 g dilution blend is taken as
43 : 42 : 10 : 6 by mass, which the patent prints although it adds to 101. The 93 %
yield is applied to the whole ink. Cleaning solvent is **OPEN** and could be a
large addition.

The ink recipe changes the solvent demand by a factor of about 4.5.

| Ink | Pt/C, ionomer : carbon, solids | Liquid, g/kW net |
| --- | --- | ---: |
| Patent, slot die [6] | 67 % Pt, 0.87, 12 % | 6.0 |
| KIT, blade coating [8, Sec. 2.1] | 47 % Pt **ASSUMED**, 1.0, 10 % | 12.6 |
| NREL, gravure roll coating [9, Experimental] | 47 % Pt, 0.9, 4.7 % (3.2 % catalyst plus 1.5 % ionomer) | 27.2 |

**No solvent recovery is documented for this step.** The sources describe thermal
oxidisers on the exhaust [5, p. 18] and partial recirculation of dryer air
[8, Sec. 3.2], which is not solvent recovery. The base case is therefore oxidation
with no credit. At 20,000 stacks (3 GW) a year the patent ink gives about 18 t of
vapour a year, and at 2,000 stacks about 1.8 t. Burnt completely (**ASSUMED**), the
vapour forms 11.6 g CO₂/kW, or 13.1 g if the undefined dispersion liquid were all
propanol. Oxidiser fuel, exhaust flow and destruction efficiency are **OPEN**.

## Electricity

All figures are calculated from nameplate power and times in two cost models. None
is metered. Running at nameplate power is **ASSUMED**. Starts, idling and clean-room
air are left out.

### Coating and drying

Values are power divided by full-speed web area, multiplied by 0.126 m² of membrane
per kW. Use of the full web width is **ASSUMED**.

| Machine | Power, speed, web width | kWh/m², both sides | kWh/kW net |
| --- | --- | ---: | ---: |
| Horizontal, both sides at once [2, p. 127] | 500 kW, 25 m/min, 0.90 m | 0.370 | 0.047 |
| Same, power from the machine-rate tables [2, p. 131] | 1,020 kW, 25 m/min, 0.91 m | 0.747 | 0.094 |
| Vertical, both sides at once [2, p. 127] | 60 kW, 13 m/min, 0.50 m | 0.154 | 0.019 |
| Same, power from the machine-rate tables [2, p. 131] | 121 kW, 13 m/min, 0.50 m | 0.310 | 0.039 |
| One side at a time, two passes [2, p. 127] | 80 kW, 12 m/min, 0.30 m | 0.741 | 0.093 |
| Same, power from the machine-rate tables [2, p. 131] | 87 kW, 12 m/min, 0.26 m | 0.929 | 0.117 |
| Slot die and infrared oven, two passes [5, pp. 24–25] | 55 kW, 6 m/min, 0.45 m | 0.679 | 0.086 |

**Source [2] contradicts itself.** Its equipment table (p. 127) and its machine-rate
tables (p. 131) give different power for what appear to be the same three machines,
matched here by web width. The two larger machines differ by a factor of two, and
the source gives no reason. The speeds are from p. 127, because p. 131 rounds them
to 0.1 m/s. Use the range: **0.047–0.094 kWh/kW** for the horizontal line and
0.02–0.12 for all machines.

In the 500 kW case, 455 kW heats drying air [2, p. 127, note 87],
which is 0.043 kWh/kW. The heater share of the 1,020 kW is not given.
Evaporating 6.05 g/kW takes at most 0.004 kWh/kW if all of it
is given water's latent heat (2,442 kJ/kg at 25 °C [10], an **ASSUMED** high
estimate, since alcohols need less). So most dryer heat leaves with the air, and air
recirculation matters more than the solvent's latent heat. The machines were
specified for other inks, so this comparison is indicative.

One horizontal line would coat the 378,000 m² a year in about 280 h, against the
3,360 operating hours in [1]. Coating is not the bottleneck at that scale, and
idling could add much to the coater's own energy use.

### Other steps

| Step | Basis | Arithmetic | kWh/kW net |
| --- | --- | --- | ---: |
| Ink mixing and pumping | 4 kW [5, p. 142], running as long as the slot die (**ASSUMED**) | 4 ÷ 162 m²/h × 2 passes × 0.126 m² | 0.006 |
| Coating inspection and web tension | 15 and 10 kW [5, pp. 143–144], same basis | 25 ÷ 162 × 2 × 0.126 | 0.039 |
| Hot press, roll-fed | 16 kW, 95 s cycle [2, p. 150]; platen 1.0 × 1.5 m [2, p. 149] | 0.281 kWh/m² × 0.126 m², full platen **ASSUMED** | 0.036 |
| Cutting and slitting | 18 kW, 1.3 m/s [2, p. 151]; 1.0 m web [2, p. 150] | 0.0038 kWh/m² × 0.126 m² | 0.0005 |
| Framing with hot press, cell by cell | 17.5 kW, 30 s per cell for the press; other machines 2–15 kW, 2–20 s [5, pp. 37, 159–162] | 0.353 kWh per cell × 2.67 cells | 0.94 |
| Sub-gasket and printed seal | 101 and 166 kW, line counts and utilisation at 500,000 systems a year [2, pp. 146–147] | See below; per kW of an 80 kW car stack | 0.24 |
| Stack assembly, semi-automatic | 10 kW, 49.5 min per 100 kW stack [5, p. 57] | 10 × 0.825 ÷ 100 | 0.083 |
| Stack assembly, automatic | 20 kW, 8.8 min per 100 kW stack [5, p. 57] | 20 × 0.147 ÷ 100 | 0.029 |
| Stack assembly, semi-automatic, car stack | 7 kW, 21 min per 80 kW stack [2, pp. 166–167] | 7 × 0.35 ÷ 80 | 0.031 |
| **Conditioning and testing** | **34 kW, 3 h, 100 kW system [5, p. 174]** | 34 × 3 ÷ 100 | **1.0** |
| Conditioning, car stack | 2 kW for one stack, 3 kW for two, 9 kW for eight; 2 h; 80 kW stack [2, pp. 169–170] | 2 × 2 ÷ 80 to 9 × 2 ÷ (8 × 80) | 0.03–0.05 |

- **Hot press.** If the platen must cover the 0.166 m² plate footprint instead of
  the membrane area, the result is 0.047 kWh/kW.
- **Framing.** The press is 0.39 of the 0.94 kWh/kW. Carrying the time per cell over
  to this stack, and counting three equal roll cutters, are **ASSUMED**. Source [5]
  needs 1,587 cells for 100 kW [5, p. 24], so its own stack would take 5.6 kWh/kW.
  This line includes the hot press, so it replaces the roll-fed press and is not
  added to it.
- **Sub-gasket.** The printer uses 17 lines × 95.3 % × 166 kW and the former
  2 lines × 78.7 % × 101 kW, over 3,360 h a year (**ASSUMED**; these hours reproduce
  the number of assembly lines in [2, p. 167]). The divisor is 500,000 × 80 kW.
- **Assembly.** The 40 kW in [5, p. 57] is for two automatic lines.
- **Conditioning.** The 34 kW is a cost-model assumption for a 100 kW system, and
  linear scaling to 150 kW is **ASSUMED**. The energy cost in the same table, at
  0.1 $/kWh [5, p. 15], implies 1.2 kWh/kW up to 10,000 systems a year and 2.4 at
  50,000. The source does not explain either gap. Elsewhere it says a load bank
  serves three stacks at once [5, p. 58]. If the 34 kW covered all three, the result
  would be 0.34. It does not say what draws the power.
- **Conflict on conditioning.** The two models differ by a factor of 20 or more. The
  2–9 kW in [2] may cover only the load bank's own supply. This is our reading, not
  stated there. The number of stacks for the 2 kW case is **ASSUMED** to be one.

**What this says about the main load.** Coating is not the main load in either model.
With [5], conditioning and framing take about 1.0 and 0.9 of a listed total of
2.1 kWh/kW, and coating takes 0.09. Its conditioning figure alone is about 9 to 50
times the coating range. With [2], the listed total is only 0.35–0.49 kWh/kW, and
framing (0.24) is the largest item. Meter conditioning and framing first. Metered
use, clean-room load, leak testing and idling are **OPEN**, so neither total is a
plant total.

## Conditioning hydrogen and power returned

No metered hydrogen use was found. The two models give very different amounts.

| Basis | Arithmetic | g H₂/kW net |
| --- | --- | ---: |
| Flow in [5, p. 56]: 9.08 standard L/min for 100 kW, 3 h, 0.089 g/L | 9.08 × 180 × 0.089 ÷ 100 | 1.5 |
| Cycling in [2, p. 169]: hydrogen stoichiometry 1.5, mean 0.43 A/cm², 2 h | Faraday's law, 400 cells of 400 cm² | 52 |
| Same, at the lowest and highest current, 0.1 and 0.85 A/cm² | As above | 12–102 |
| Rated power for 2 h at the 50 % efficiency used in [2, p. 169] and [5, p. 58] | 2 kWh ÷ 0.5 ÷ 33.3 kWh/kg | 120 |

The mean current **ASSUMES** equal time in the six cycling steps, each at the middle of
its range. The heating value, 33.3 kWh/kg (lower), follows from the formation
enthalpy of water vapour [10]. Source [5] also lists 0.80, 0.91, 4.54 and
22.7 standard L/min for 1, 10, 50 and 250 kW. From 10 kW up this is the same
1.5 g/kW; at 1 kW it is 13 g/kW.

The flow in [5] cannot carry a full-power test: 9.08 L/min at 50 % efficiency makes
about 0.8 kW, under 1 % of the 100 kW rating. Use **52 g/kW as the provisional
value**, with 12–102 g/kW as its range. At 20,000 stacks a year this is about 155 t
of hydrogen. One third of the feed leaves unreacted at a stoichiometry of 1.5 without
recirculation, and its venting or burning needs a design.

**Power returned.** At the mean current and the 0.1–0.4 V per cell in [2, p. 169],
the stack makes 0.09–0.37 kWh/kW over 2 h. The 50 % efficiency does not fit these low
voltages, so the two bases should not be combined. Source [5] says it is
often dumped into a resistor but could be sold [5, p. 58]. Source [2] expects only a small
benefit from selling it, against considerable electrical equipment [2, p. 169]. No credit
is taken.
Measured hydrogen use and recovered power are **OPEN**.

## Safety and emissions

**Not assessed.** Points the sources raise: volatile or explosive solvents need
control [5, p. 18], and the patent mixes catalyst into the alcohol ink at about
2 °C under nitrogen [6, ¶0055]. **OPEN:** ignition risk of dry Pt/C with alcohol vapour,
exhaust concentration against explosion limits, hydrogen handling at the test
stands, exposure to platinum and carbon dust, and fluorinated releases from ionomer
scrap and from burning it.

## Open points

1. Find a named low-temperature PEM stack plant with annual output, coating method
   and plate type.
2. Establish whether the 0.5 kg/m² graphite figure is for one plate or two.
3. Obtain metered electricity, starting with conditioning (0.03–0.05 against
   1.0 kWh/kW) and framing (0.24 against 0.94), then the clean-room load, for which
   no figure was found.
4. Obtain measured conditioning hydrogen (1.5 against 52 g/kW) and recovered power.
5. Settle the coater power, for which [2] gives two sets of values.
6. Source solvent exhaust flow, abatement fuel, cleaning solvent and any recovery.
7. Replace the assumed 90 % platinum recovery with a measured yield, and source the
   supply split between new and recycled metal.
8. Decide the lifetime basis, which moves platinum from 0.37 to 0.92 g/kW.
9. Weigh the diffusion layer, seals and end hardware to complete the stack mass.

## Source register

Pages are printed page numbers unless stated. Only facts are used, restated and
recalculated here. DOE states that government information on its websites is in the
public domain and that contributed material may be protected
([web policies](https://www.energy.gov/web-policies)). Contractor reports below
carry no open licence that we found.

| No. | Source | Used for | Reuse status |
| --- | --- | --- | --- |
| 1 | US DOE, [Program Record 25001, 2030 Fuel Cell Stack Manufacturing Capacities](https://www.energy.gov/documents/record-25001-2030-fuel-cell-stack-manufacturing-capacities), 14 May 2026 | Tables 1–3, pp. 1 and 4: stack design, areas, yields, capacity | DOE document; public-domain policy |
| 2 | James, Huya-Kouadio, Houchins, DeSantis, Strategic Analysis, [Mass Production Cost Estimation of Direct H2 PEM Fuel Cell Systems: 2018 Update](https://www.energy.gov/sites/prod/files/2019/12/f70/fcto-sa-2018-transportation-fuel-cell-cost-analysis.pdf), December 2018 | pp. 88–90, 127, 130–131: scale and coaters; pp. 146–151: framing, hot press, cutting; pp. 166–170: assembly, conditioning | Contractor report for DOE; facts only |
| 3 | De Castro, Tsou, Liu, BASF Fuel Cell, [High Speed, Low Cost Fabrication of Gas Diffusion Electrodes](https://doi.org/10.2172/1093566), 2013 | pp. 1 and 50 (PDF pages): coated width and length | Contractor report for DOE; facts only |
| 4 | James, Huya-Kouadio, Houchins, Gomez, Strategic Analysis, [Mass Production Cost Estimation, 2017–2021 final report](https://doi.org/10.2172/2309724), December 2021 | p. 24 (PDF page): plate choice and service life | Contractor report for DOE; facts only |
| 5 | Wei et al., Lawrence Berkeley National Laboratory, [A Total Cost of Ownership Model for Low Temperature PEM Fuel Cells](https://doi.org/10.2172/1163271), LBNL-6772E, October 2014 | p. 15: electricity price; p. 18: abatement; pp. 22, 26, 38: platinum recovery; pp. 24–25: coater, oven, cell count; pp. 40–41, 47: plates; pp. 37, 159–162: framing; pp. 56–58: assembly, hydrogen; pp. 142–144: mixing, inspection, web tension; p. 174: conditioning | National laboratory report; facts only |
| 6 | Prugh and Tannenbaum, DuPont, [US 2009/0169950 A1, Production of catalyst coated membranes](https://patents.google.com/patent/US20090169950A1/en), 2 July 2009 | ¶0055–0058: ink, loadings, drying, cathode transfer | US patent text, typically free of copyright; no right to practise implied |
| 7 | US DOE, [Program Record 23002, Heavy-Duty Fuel Cell System Cost – 2022](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/23002-hd-fuel-cell-system-cost-2022.pdf), May 2023 | p. 2; Table 1, p. 3; Table 2, p. 9: membrane, loading, plate mass | DOE document; public-domain policy |
| 8 | Zimmerer, Quarz, Janning, Scharfer, Schabel, [Optimizing Drying Parameters for Crack-Free Catalyst Layers in PEM Fuel Cell Production](https://doi.org/10.1002/ceat.70192), Chem. Eng. Technol. 49(3), e70192, Wiley, 2026 | Secs. 2.1 and 3.2: ink, dryer recirculation | CC BY |
| 9 | Mauger, Neyerlin, Yang-Neyerlin, More, Ulsh, [Gravure Coating for Roll-to-Roll Manufacturing of PEM Fuel Cell Catalyst Layers](https://doi.org/10.1149/2.0091813jes), J. Electrochem. Soc. 165(11), F1012–F1018, ECS, 2018 | Experimental section: ink | CC BY 4.0 |
| 10 | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `iapws95_saturation`, `iapws95_properties` and `Hfg` | Latent heat of water at 25 °C; heating value of hydrogen from `Hfg` | MIT; IAPWS-95 and ATcT values, originals not read |

The Ullmann and Kirk-Othmer entries named in the issue are pointers only. No value
here comes from them.
