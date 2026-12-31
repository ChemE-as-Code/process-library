# Road diesel for compression-ignition engines by refinery blending

[Issue #1397](https://github.com/ChemE-as-Code/process-library/issues/1397) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[refinery tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Maturity is not assessed and no process ID is reserved.
Deployment of the selected recipe at a named refinery remains **OPEN**.

## Product and release criteria

The saleable output is German summer B7 automotive diesel at the refinery loading meter.
[Germany's 10. BImSchV, § 4(1)](https://www.gesetze-im-internet.de/bimschv_10_2010/__4.html)
identifies DIN EN 590 (May 2022) for B7. Select temperate grade B for summer.
The following screening limits come from [DieselNet's EU automotive fuel review](https://dieselnet.com/standards/eu/fuel_automotive.php)
(tables 1–3 and German seasonal grades). The wider EU allowance for B10 does not change the B7 target.

- Fatty acid methyl esters (FAME) may occupy up to 7% of the volume. Leave dosing margin below that ceiling.
- Keep sulfur at or below 10 mg/kg and density at 15 °C within 820–845 kg/m³.
  More treated light cycle oil (LCO) raises both in this example.
- Require a cetane number of at least 51 and a cetane index of at least 46.
  Give no credit for ignition improver.
- For grade B, the cold filter plugging point (CFPP) must be at most 0 °C.
- Limit polycyclic aromatic hydrocarbons to 8 wt% (DieselNet, tables 1 and 2).

## Purchased stocks and balance

**ASSUMED** trial batch per tonne loaded, with no inventory change or handling loss.
The two refinery assays are laboratory examples from Blažek and Maxa,
[Paliva 4 (2012), pp. 90–91](https://doi.org/10.35933/paliva.2012.03.05),
as reported in the [heating oil brief](1028-heating-oil.md) under source H.
All quantities purchased and both remaining assays are **ASSUMED**.

| Purchased material | kg | Density at 15 °C (kg/m³) | Sulfur (mg/kg) |
| --- | ---: | ---: | ---: |
| Hydrotreated straight-run gas oil | 849.8 | 829 | 5 |
| Hydrotreated LCO | 80 | 919 | 23 |
| Neat FAME | 70 | 880 | 10 |
| Detergent and lubricity package including carrier | 0.2 | 900 | 10 |

- Mass in and out is 849.8 + 80 + 70 + 0.2 = 1,000 kg.
- With additive volumes **ASSUMED**, 849.8/829 + 80/919 + 70/880 + 0.2/900 = 1.19191 m³.
  Density is 1,000/1.19191 = 839.0 kg/m³ and FAME is 100 × (70/880)/1.19191 = 6.67 vol%.
- Sulfur is (849.8 × 5 + 80 × 23 + 70 × 10 + 0.2 × 10)/1,000 = 6.791 mg/kg.

### Ignition, cold flow and aromatics

[Blažek and Maxa, Table 4, p. 91](https://doi.org/10.35933/paliva.2012.03.05)
report the following values for the two hydrotreated oils.

| Property | Straight-run gas oil | LCO |
| --- | ---: | ---: |
| Cetane index | 60 | 26 |
| CFPP (°C) | −5 | −25 |
| Polycyclic aromatic hydrocarbons (wt%) | 1 | 8 |

- LCO is the main ignition penalty. Its cetane index of 26 is far below the minimum of 46.
  With a volume-linear mixing rule **ASSUMED**, the cetane index for the two oils alone is
  (60 × 849.8/829 + 26 × 80/919)/(849.8/829 + 80/919) ≈ 57.
  Cetane number, the FAME contribution and the finished blend ignition test remain **OPEN**.
- Both component CFPP values are below the grade B limit of 0 °C. Neither the component values
  nor their weighted average proves blend compliance. The FAME effect is **OPEN**.
  Test the finished mixture with its actual FAME lot and additive package.
- With zero polycyclic aromatics **ASSUMED** for FAME and the additive package, the blend contains
  an estimated (849.8 × 1 + 80 × 8)/1,000 ≈ 1.5 wt%, below the 8 wt% limit.

These screens leave room for the LCO despite its individual sulfur content.
Release still depends on full grade testing, including ignition quality, cold flow,
distillation, lubricity and oxidation stability. Batch results are **OPEN**.

## Finishing and exits

**ASSUMED** operation starts at the component receipt meters. Pump and meter the oils and FAME
through an inline mixer, inject the package, recirculate in a dedicated tank and sample.
Hold failed batches for internal reblending and retest before filtration and load-out.
Transport and engine use are outside the gate.

For an **ASSUMED** combined transfer and recirculation volume of twice the batch volume,
300 kPa pressure rise per pass and 70% overall efficiency, pump electricity is
2 × 1.19191 × 300 / (0.70 × 3,600) = 0.284 kWh/t. Ambient summer operation assumes
no steam or cooling water. Metered power, auxiliary loads and cleaning water are **OPEN**.

There is no saleable co-product. Actual tank and loading vapour emissions, oily drains
to wastewater treatment, unrecoverable slops and spent filters to waste management are
**OPEN**. The zero-loss assumption applies only to the trial arithmetic. Add measured
net fuel losses to gross purchases before using this balance for an inventory.

## Neighbouring boundaries

| Neighbour | Where the boundaries meet |
| --- | --- |
| `processes/refinery-distillation-1` | Straight-run gas oil goes to upstream treatment before purchase. |
| `processes/fcc-1` | Cracking supplies raw LCO for upstream treatment. No raw LCO enters the mixer. |
| `processes/hydrotreating-1` | Desulfurisation, hydrogen use and sulfur removal stay upstream. Confirm separate treated LCO availability with the supplier. |
| `processes/hydrocracking-1` | Hydrocracked distillate could replace part of the treated oil after qualification. It is absent from this batch. |
| `processes/biodiesel-1` | Buy finished FAME. Ester production and glycerol recovery stay upstream. |
| [Motor gasoline](858-motor-gasoline-blending.md) | Separate gasoline and ethanol pool with its own loading balance. |
| [Aviation turbine fuel](956-aviation-turbine-fuel-blending.md) | Keep jet kerosene segregated from the FAME blend. No kerosene diversion assumed. |
| [Marine fuel](1078-marine-fuel-blending.md) | Distillate sold as marine cutter stock leaves the available diesel pool before blending. |
| [Heating oil](1028-heating-oil.md) | Competes for both treated oils. Dye and tax marker dosing stay on the heating oil line. |

## Source gaps

**OPEN** — [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Diesel Fuels for Compression
Ignition Internal Combustion Engines*. The book page returned HTTP 403. Chapter edition,
DOI and sections remain unverified. No design values were taken from it.
The paid DIN EN 590 text was not consulted. [EUR-Lex, Directive 2009/30/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32009L0030)
returned an empty HTTP 202 response. Direct verification of the amended Fuel Quality
Directive and the applicable national seasonal schedule remains **OPEN**.
