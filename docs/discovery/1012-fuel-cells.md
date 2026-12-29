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
and 4.5 in the 7 % yield loss, total 64.4. How much of the last two is recovered is
**OPEN**. Virgin platinum supply is a gap, linked to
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

## Coating and drying electricity

Values are nameplate power divided by full-speed web area, multiplied by 0.126 m²
of membrane per kW. Continuous full-speed running at nameplate power and use of
the full web width are **ASSUMED**. Starts, idling and clean-room air are left out.

| Machine | Power, speed, web width | kWh/m², both sides | kWh/kW net |
| --- | --- | ---: | ---: |
| Horizontal, both sides at once [2, p. 127] | 500 kW, 25 m/min, 0.90 m | 0.370 | 0.047 |
| Vertical, both sides at once [2, p. 127] | 60 kW, 13 m/min, 0.50 m | 0.154 | 0.019 |
| One side at a time, two passes [2, p. 127] | 80 kW, 12 m/min, 0.30 m | 0.741 | 0.093 |
| Slot die and infrared oven, two passes [5, pp. 24–25] | 55 kW, 6 m/min, 0.45 m | 0.679 | 0.086 |

On the horizontal machine, 455 of the 500 kW heats drying air [2, p. 127, note 87],
which is 0.043 kWh/kW. Evaporating 6.05 g/kW takes at most 0.004 kWh/kW if all of it
is given water's latent heat (2,442 kJ/kg at 25 °C [10], an **ASSUMED** high
estimate, since alcohols need less). So most dryer heat leaves with the air, and air
recirculation matters more than the solvent's latent heat. The machines were
specified for other inks, so this comparison is indicative.

One horizontal line would coat the 378,000 m² a year in about 280 h, against the
3,360 operating hours in [1]. Coating is not the bottleneck at that scale, and
line idling may dominate its real energy use.

Electricity for mixing, hot pressing, stacking, clean rooms and testing is **OPEN**,
as are the hydrogen use and the power returned during conditioning.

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
3. Obtain metered electricity, clean-room load and conditioning hydrogen per stack.
4. Source solvent exhaust flow, abatement fuel, cleaning solvent and any recovery.
5. Source platinum recovery from rejects, and the supply split between new and
   recycled metal.
6. Decide the lifetime basis, which moves platinum from 0.37 to 0.92 g/kW.
7. Weigh the diffusion layer, seals and end hardware to complete the stack mass.

## Source register

Pages are printed page numbers unless stated. Only facts are used, restated and
recalculated here. DOE states that government information on its websites is in the
public domain and that contributed material may be protected
([web policies](https://www.energy.gov/web-policies)). Contractor reports below
carry no open licence that we found.

| No. | Source | Used for | Reuse status |
| --- | --- | --- | --- |
| 1 | US DOE, [Program Record 25001, 2030 Fuel Cell Stack Manufacturing Capacities](https://www.energy.gov/documents/record-25001-2030-fuel-cell-stack-manufacturing-capacities), 14 May 2026 | Tables 1–3, pp. 1 and 4: stack design, areas, yields, capacity | DOE document; public-domain policy |
| 2 | James, Huya-Kouadio, Houchins, DeSantis, Strategic Analysis, [Mass Production Cost Estimation of Direct H2 PEM Fuel Cell Systems: 2018 Update](https://www.energy.gov/sites/prod/files/2019/12/f70/fcto-sa-2018-transportation-fuel-cell-cost-analysis.pdf), December 2018 | pp. 88–90, 127, 130, 148–149, 168 | Contractor report for DOE; facts only |
| 3 | De Castro, Tsou, Liu, BASF Fuel Cell, [High Speed, Low Cost Fabrication of Gas Diffusion Electrodes](https://doi.org/10.2172/1093566), 2013 | pp. 1 and 50 (PDF pages): coated width and length | Contractor report for DOE; facts only |
| 4 | James, Huya-Kouadio, Houchins, Gomez, Strategic Analysis, [Mass Production Cost Estimation, 2017–2021 final report](https://doi.org/10.2172/2309724), December 2021 | p. 24 (PDF page): plate choice and service life | Contractor report for DOE; facts only |
| 5 | Wei et al., Lawrence Berkeley National Laboratory, [A Total Cost of Ownership Model for Low Temperature PEM Fuel Cells](https://doi.org/10.2172/1163271), LBNL-6772E, October 2014 | pp. 18, 24–25, 40–41, 47: abatement, oven power, plate masses | National laboratory report; facts only |
| 6 | Prugh and Tannenbaum, DuPont, [US 2009/0169950 A1, Production of catalyst coated membranes](https://patents.google.com/patent/US20090169950A1/en), 2 July 2009 | ¶0055–0058: ink, loadings, drying, cathode transfer | US patent text, typically free of copyright; no right to practise implied |
| 7 | US DOE, [Program Record 23002, Heavy-Duty Fuel Cell System Cost – 2022](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/23002-hd-fuel-cell-system-cost-2022.pdf), May 2023 | p. 2; Table 1, p. 3; Table 2, p. 9: membrane, loading, plate mass | DOE document; public-domain policy |
| 8 | Zimmerer, Quarz, Janning, Scharfer, Schabel, [Optimizing Drying Parameters for Crack-Free Catalyst Layers in PEM Fuel Cell Production](https://doi.org/10.1002/ceat.70192), Chem. Eng. Technol. 49(3), e70192, Wiley, 2026 | Secs. 2.1 and 3.2: ink, dryer recirculation | CC BY |
| 9 | Mauger, Neyerlin, Yang-Neyerlin, More, Ulsh, [Gravure Coating for Roll-to-Roll Manufacturing of PEM Fuel Cell Catalyst Layers](https://doi.org/10.1149/2.0091813jes), J. Electrochem. Soc. 165(11), F1012–F1018, ECS, 2018 | Experimental section: ink | CC BY 4.0 |
| 10 | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `iapws95_saturation` and `iapws95_properties` | Latent heat of water at 25 °C | MIT; IAPWS-95 formulation, original not read |

The Ullmann and Kirk-Othmer entries named in the issue are pointers only. No value
here comes from them.
