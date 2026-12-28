# Tall oil recovery and fractionation · unreviewed discovery brief for #810

Tracker #174 · proposed priority P2 · established commercial process family [1].
No process ID reserved. Maturity and review have not been assessed.

## Reference boundary and functional unit

Choose fractionation because the public study gives a complete product split [2].
Crude tall oil (CTO) is the transfer stream. All masses below are kg per tonne
of CTO fed to fractionation, including the upstream quantities needed to supply it.

| Scope | Inlet and operations | Outlet and limit |
| --- | --- | --- |
| Functional unit [2, §5.1.2] | 1,000 kg CTO, dry basis ASSUMED | No transfer loss ASSUMED |
| Reference stage [1, PDF p. 4] | Receive CTO, dehydrate and fractionate under vacuum [2, §5.1.3] | Tall oil fatty acids (TOFA), rosin, distilled tall oil (DTO), heads, pitch and a volatile cut at the separator gates. Exclude resin manufacture, fuel use and sterol recovery. |
| Upstream context [2, §5.1.3] | At a kraft mill, skim soap from black liquor and acidulate with sulfuric acid and water. Start the numerical balance at the skimmings. | CTO to fractionation, spent liquor and lignin to mill handling. Exclude pulping and liquor recovery. |

Kraton's Savannah permit documents three distillation columns and a continuous
acidulation reactor followed by centrifuges feeding the distillation operation
[1, PDF pp. 4–5]. Locating acidulation at the supplying mill is a modelling
choice (ASSUMED). The EU study [2, §5.1.3] describes dehydration at
3–6 kPa and up to 200 °C, followed by fractionation at 130–1,300 Pa and
270–330 °C. The first vacuum tower removes pitch and the second separates
the remaining products. Use these conditions and yields for screening only.
Savannah operating data remain unverified.

## Vacuum-distillation utilities

Per tonne of CTO, the EU life cycle assessment (LCA) inventory [2, Table 5-7,
PDF p. 42] assigns **2,230 MJ of heat as steam** and **173 kWh of electricity**
to distillation. The study credits both inputs to Cashman et al. (2015).
These inventory estimates do not establish measured plant consumption.
The background model uses 3,280 MJ of fuel at 68 % boiler efficiency to
supply that steam. Counting the fuel again would double-count the heat.

## Screening mass balance

The EU inventory [2, PDF pp. 38–39] gives **270 rosin + 320 TOFA + 40 DTO
+ 370 pitch = 1,000**. The first three cuts sum to 630, or 63% of feed,
consistent with [2, §5.1.3]. The **0 % residual** is by construction.
The study assumes all CTO becomes fractions without waste and identifies
the fraction amounts as internal data [2, PDF p. 42]. Closing the mass
balance therefore does not validate the yields.
Heads and volatiles have no separate allowance in this inventory. A Savannah
balance would need measured light cuts and corresponding reductions elsewhere.

Product weights alone cannot establish composition. For an illustrative
acidulation calculation, use these mutually exclusive bookkeeping groups.
All assignments and purities are **ASSUMED**. Pitch includes any neutrals
retained in the residue.

| Group | Derivation from cuts | kg per tonne CTO |
| --- | --- | ---: |
| Rosin acids | Rosin plus one quarter of DTO | 270 + 10 = 280 |
| Fatty acids | TOFA plus half of DTO | 320 + 20 = 340 |
| Unsaponifiables outside pitch | Remaining quarter of DTO | 10 |
| Pitch | Entire residue carried through as inert material | 370 |
| Total | 280 + 340 + 10 + 370 | 1,000 |

### Upstream acidulation check

Use the sodium soap reaction implied by [1, PDF p. 5] and [2, §5.1.3].

`2 RCOONa + H2SO4 → 2 RCOOH + Na2SO4`

ASSUMED for transparent arithmetic: mean monocarboxylic acid mass 290 kg/kmol,
rounded Na-for-H increment 22 kg/kmol, sulfuric acid 98 kg/kmol and sodium
sulfate 142 kg/kmol. Assume complete conversion, no excess acid or competing
alkalinity, and complete organic recovery. The 620 kg of acids require
620 / 290 = 2.138 kmol of soap equivalents. The permit also identifies
sulfide consumption of acid [1, PDF p. 5], so this calculation cannot set
a mill dose.

| Stream or constituent | Calculation (kg per tonne CTO) |
| --- | ---: |
| Dry sodium soaps | 620 + 22 × 620 / 290 = 667.03 |
| Other organics | 10 + 370 = 380 |
| Entrained dry lignin | 20 ASSUMED |
| Total water in skimmings and dilution | 500 ASSUMED |
| Sulfuric acid demand, pure equivalent | 98 × 620 / (2 × 290) = 104.76 |
| CTO out | 620 + 380 = 1,000 |
| Spent acid liquor, excluding lignin | 500 water + 142 × 620 / (2 × 290) sulfate salt = 651.79 |
| Lignin out, dry equivalent | 20 ASSUMED |

Inputs = 667.03 + 380 + 20 + 500 + 104.76 = **1,671.79**.
Outputs = 1,000 + 651.79 + 20 = **1,671.79** (0% residual).
The centrifuge discharges the liquor and lignin together [1, PDF p. 5].
Free acid in that discharge is zero by the stoichiometric assumption.
Water and lignin quantities only illustrate closure pending a wet soap assay.

## Decisions and measurements still needed

The intended upstream supplier, `kraft-pulp-1`, currently burns extractives
with black liquor and excludes soap skimming
([DESIGN.md, §2, D-001](https://github.com/ChemE-as-Code/process-library/blob/main/processes/kraft-pulp-1/DESIGN.md)).
Recovering soap would remove that
material and its heating value from recovery. How much shared kraft burden
should soap carry as a co-product? Under the [system model](../system-model.md)
§2, first separate skimming costs, then assess the applicable physical or
price-based rule for shared production using mill output masses and prices.
Leave allocation open pending those data.

Obtain paired CTO and cut assays, wet soap flow, residual alkalinity and spent
liquor analyses before sizing. For distillation, obtain measured plant
utility consumption per tonne of CTO, including steam header conditions
and kg of steam. Meter the vacuum system separately at a stated suction
pressure to identify its share of total consumption (kg of ejector steam
or kWh of vacuum-pump electricity) and avoid counting motive steam twice.

## Sources

1. Georgia EPD, [Kraton Chemical, Savannah, Title V permit 2821-051-0148-V-05-0](https://www.epa.gov/system/files/documents/2025-02/kraton-chemical-permit-pdf-vf-785791.pdf#page=4), 2025, PDF pp. 4–5. Public state permit hosted by EPA. No reuse licence assumed.
2. Fraunhofer UMSICHT, [EU CTO – Added Value Study](https://circulareconomy.europa.eu/platform/sites/default/files/eu_cto_added_value_study_fin.pdf#page=33), 2016, §§5.1.2–5.1.3 and PDF pp. 38–39, 42. Publicly accessible on the EU platform, copyright Fraunhofer UMSICHT. The copyright page prohibits reproduction without written consent.
