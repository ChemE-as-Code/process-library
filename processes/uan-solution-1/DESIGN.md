# UAN solution: design brief (#1538)

Status: proposed on 2026-12-27, unreviewed. This brief has no flowsheet, balance, simulation or
inventory. Values marked ASSUMED are ours; the others carry a source from the table below.

## Decision

Take the **integrated route**: ammonia, carbon dioxide and nitric acid in, UAN solution with
30 wt% N out. A partial-recycle CO2-stripping urea unit sends its unconverted ammonia to a
neutraliser, and the ammonium nitrate (AN) solution made there is mixed with the urea solution.
The rejected alternative is blending bought urea and AN. The library already has that as a Tier 0
estimate, and a Tier 2 entry of it would be little more than a mixer.

## Overlap with the library

| Existing item | What it covers | Relation to this entry |
|---|---|---|
| [`urea-1`](../urea-1/DESIGN.md) | Total recycle, evaporation, prilling, 2000 t/d | Synthesis and stripping assumptions can be reused. LP recirculation changes, and melt evaporation and prilling drop out. |
| [`ammonium-nitrate-1`](../ammonium-nitrate-1/DESIGN.md) | Pressure neutraliser, evaporation to melt, prilling, 500 kt/a | Neutraliser approach, heat of reaction and hazard notes can be reused. Its feed is pure ammonia, not CO2-bearing off-gas. |
| [`nitric-acid-1`](../nitric-acid-1/DESIGN.md) | 60 wt% acid, 1000 t/d HNO3 | Candidate supplier. |
| [`ammonia-1`](../ammonia-1/DESIGN.md) | Liquid ammonia, 1500 t/d | Candidate supplier. |
| `uan-solution-30-urea-ammonium-nitrate-mixing` in [lci/open](../../lci/open/inorganics-gases-fertilisers.yaml) | Tier 0: finished prills of `urea-1` and `ammonium-nitrate-1`, water, mixing energy | See below. |

No other UAN entry was found in `coverage.yaml` or the process manifests, and no child issue is
proposed.

The Tier 0 activity charges UAN with evaporation to melt and prilling of both salts, which an
integrated plant does not do. A later entry with an inventory would add the real feeds, the heat
integration, the CO2 vented with the neutraliser off-gas and that plant's ammonia losses. It would
then replace the Tier 0 activity as the library's UAN producer. Until then the activity stays.

## Sources

All were read on 2026-12-27 unless marked otherwise. Facts are restated in our words; no table,
figure or passage is copied, and no freedom to operate is implied for the patents.

| Id | Source and location | Access and read status | Used for | Reuse limits |
|---|---|---|---|---|
| S1 | European Commission JRC, LVIC-AAF BREF, August 2007, [PDF](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2022-03/LVIC-AAF.pdf): 8.1 (p. 323), 8.2.1 with Table 8.2 (p. 324), 8.2.2 (p. 326), Table 8.12 (p. 336), 8.4.14 (p. 361), 8.5 (p. 362) | Open. The JRC site was down, so the Internet Archive's copy of this URL was read. | Capacity range, urea conditions, UAN raw materials, routes | EU document, reuse with acknowledgement (Decision 2011/833/EU) |
| S2 | EFMA (2000), Booklet No. 5 of 8, Production of Urea and UAN, [PDF](https://www.fertilizerseurope.com/wp-content/uploads/2019/08/Booklet_5_final.pdf): 6.1 and 6.2, chapter 9 (pp. 29 to 32, figures 6 and 7) | Open, sections read. S1 takes its UAN data from here, so S1 and S2 are **not independent**. | Product analysis, utilities, emissions, materials | Copyright EFMA: cited facts only |
| S3 | [US 10,315,925 B2](https://patents.google.com/patent/US10315925B2/en), description (known process of figure 1, summary) and claims 7 and 8 | Open, sections read | Unit order of the integrated route, pressures, CO2 loss | Cited facts only |
| S4 | [US 10,550,075 B2](https://patents.google.com/patent/US10550075B2/en) (Casale), background and description of figure 1 | Open, sections read | Partial-recycle off-gas, neutraliser product strength | Cited facts only |
| S5 | CF Industries, UAN [product specification](https://www.cfindustries.com/globalassets/cf-industries/media/documents/product-specification-sheets---may-2022/urea-ammonium-nitrate-solution.pdf), May 2022, 1 page | Open, read in full | Composition range, density, salt-out, inhibitor | Cited facts only |
| S6 | NOAA [CAMEO Chemicals 8255](https://cameochemicals.noaa.gov/chemical/8255), ammonium nitrate-urea solution | Open, read | Hazards | Cited facts only |
| S7 | Ullmann's Encyclopedia, Urea, [pub2](https://doi.org/10.1002/14356007.a27_333.pub2), section 4.3.3, p. 680 | Licensed, **not read here**; the issue's pointer | Nothing | No number or text used |

## Routes

| | (a) Blending | (b) Integrated, selected |
|---|---|---|
| Feeds | Urea and AN, each solid or in solution, and water [S1 8.2.2, S2 9.2] | Ammonia, CO2, nitric acid; fresh ammonia to the neutraliser when the off-gas is not enough [S3] |
| Main units | Continuous: static mixers in series, cooler, tank. Batch: stirred vessel on load cells [S1 8.2.2] | Urea synthesis, stripper, carbamate dissociation, urea concentration, neutraliser, mixer, off-gas and condensate treatment [S2 figure 7, S3] |
| Steam and electricity | 10 to 11 kWh/t; see the reading note below [S1 Table 8.12, S2 9.4.2] | Unknown. S1 8.4.14 gives no operating data, only that omitted finishing steps save utilities. |
| Emissions and effluents | S2 9.4.3 and 9.8 give no gaseous emission from the mixing and no drain if spills are recycled. Those of the urea and AN plants come on top. | Neutraliser off-gas with inerts and the CO2 not recycled, cleaned before venting [S3]; urea process condensate. Amounts unknown. |
| Library producers | `urea-1` and `ammonium-nitrate-1`, both as prills; neither exports a solution | `ammonia-1` and `nitric-acid-1`; CO2 is a gap in `urea-1` too |
| Core can calculate | Mass, component and nitrogen balance of a mixer | Balances with conversion steps, specified splits, recycles and design specifications, as in `urea-1` and `ammonium-nitrate-1` |
| Core cannot calculate | Heat of solution, salt-out, density: no qualified property method | The same, and the NH3-CO2-urea-water equilibrium of stripper, dissociation and neutraliser |

Reasons for (b): it is the boundary the issue suggests, it uses feeds the library makes, and it is
where UAN differs from its two parent products. Its price is that no open plant consumption was
found, so a balance would rest on specified splits.

S3 also describes a variant that condenses part of the off-gas and returns the carbamate, which
cuts the CO2 loss. The first model should take the simpler known process and keep this as a case.

## Boundary and design basis

Gate to gate. Inside: CO2 compression, urea synthesis and stripping, dissociation, urea
concentration, neutralisation, mixing, cooling, inhibitor and pH dosing, off-gas and condensate
treatment. Outside: making the feeds and utilities, product storage, transport and field use.

| Item | Value | Basis |
|---|---|---|
| Capacity | 1000 t/d UAN solution, 8000 h/a (333 kt/a) | ASSUMED; S1 8.1 gives plants of 200 to 2000 t/d |
| Geography | Generic; the sources are mostly European | ASSUMED |
| Grade | 30 wt% N | S1 Table 8.12; grades run from 28 to 32 % |
| Composition | Urea 32.77, AN 42.57, water 24.49 wt% | S1 Table 8.12; inside the ranges of S5 for UAN-30 |
| Urea N to AN N | 1.03 | Calculated below; S2 9.1.1 puts the lowest salt-out temperature near 1 |
| Density | 1.30 kg/L at 16 °C | S5, typical value |
| Salt-out temperature | -9 °C | S5, typical value |
| pH | 7 to 7.5 | S2 9.1.1 |
| Free ammonia | at most 500 ppm | S5, typical value |
| Corrosion inhibitor | Use 1.4 kg/t [S1] for the screening balance | Keeps the complete S1 recipe on one basis. Treat the S5 typical range separately pending identification of the additive (open item 4). |
| Product state | Liquid to storage, 40 °C, 100 kPa(a) | ASSUMED |
| Ammonia | Liquid, pure, 20 °C, 2200 kPa(a) | ASSUMED, as `urea-1` |
| CO2 | 98.5 mol%, 40 °C, 160 kPa(a), with passivation air | ASSUMED, as `urea-1` |
| Nitric acid | 60 wt% | ASSUMED, as the product of `nitric-acid-1` |

### Reactions and reactor windows

- 2 NH3 + CO2 → NH2COONH4 → CO(NH2)2 + H2O. Typical urea reactors run at 140 to 250 bar and 180
  to 210 °C with an NH3/CO2 ratio of 2.8 to 4 and 20 to 30 min; CO2 conversion is usually
  50 to 80 % [S1 8.2.1, Table 8.2]. No catalyst is used.
- Side reactions: urea hydrolysis, biuret and isocyanic acid [S1 8.2.1]. A biuret limit for UAN
  was not found.
- NH3 + HNO3 → NH4NO3. The neutraliser runs between atmospheric pressure and 10 bar [S3]; S4 names
  an AN solution of 75 to 95 wt%. Temperature and residence time are open.
- Carbamate dissociation runs at 2 to 10 bar [S3, claim 7].

## Hand checks per tonne of UAN

### Mass and nitrogen of the grade

The amounts are those of S1 Table 8.12. The nitrogen contents are the elemental compositions in
`chemicals/chemicals.yaml`: urea 0.4665 and AN 0.3500 kg/kg.

| Component | kg/t | N, kg/t |
|---|---:|---:|
| Urea | 327.7 | 327.7 × 0.4665 = 152.9 |
| Ammonium nitrate | 425.7 | 425.7 × 0.3500 = 149.0 |
| Water | 244.9 | 0 |
| Corrosion inhibitor | 1.4 | not known, not counted |
| Ammonia for pH | 0.3 | 0.2, not counted |
| **Sum** | **1000.0** | **301.9** |

Urea and AN give 30.2 wt% N, which is 0.2 above the stated 30 wt% and inside the 0.5 tolerance.

### Pure substance or solution?

The remarks to the table give minimum concentrations of 75 % for urea and 85 % for AN. We read the
amounts as **pure substance**, for two reasons:

- **Nitrogen.** As 75 % and 85 % solutions, the same amounts would carry 0.75 × 152.9 +
  0.85 × 149.0 = 241.3 kg N, or 24.1 wt%. That misses the grade by 6 points. With the table's
  commercial nitrogen contents (46 %, and 33 to 34 %) they carry 29.1 to 29.5 wt%, so solid
  products fit as well as pure salts.
- **Mass.** The five amounts add up to 1000.0 kg, so 244.9 kg is all the water in the product. In
  the solution reading more water would sit inside the urea and AN rows.

So water that arrives with the solutions counts towards the 244.9 kg.

### Consequences for the Tier 0 activity

Nothing is changed here; these are points for its owner.

- Its amounts agree with the pure-substance reading. With the prills it links (46.5 % N in
  `urea-1`, 34.9 % N in `ammonium-nitrate-1`) it gives 327.7 × 0.465 + 425.7 × 0.349 = 301 kg N,
  or 30.1 wt%.
- Its note calls the AN amount "a mild upper bound" because of the 85 % solution, and checks the
  nitrogen with 33.5 % N to 29.3 %. By this check the amount is the AN itself, not an upper bound.
- It reads 10 to 11 kWh/t as steam and electricity together and halves the midpoint. S2 9.4.2,
  from which S1 takes the figure, says "respectively", which can mean 10 to 11 kWh/t of **each**.
  Both inputs may then be low by a factor of two. The wording does not settle it.

### Stoichiometric feeds of the selected route

**Theoretical minimum, not plant consumption**: full conversion, no loss, no vented CO2. Molar
masses in kg/kmol: urea 60.056, AN 80.043, NH3 17.031, CO2 44.009, HNO3 63.012, H2O 18.015.
Urea is 327.7 / 60.056 = 5.457 kmol and AN is 425.7 / 80.043 = 5.318 kmol.

| Feed or water | Arithmetic | kg/t UAN | t/d at 1000 t/d |
|---|---|---:|---:|
| Ammonia to urea | 2 × 5.457 × 17.031 | 185.9 | 186 |
| Ammonia to AN | 5.318 × 17.031 | 90.6 | 91 |
| **Ammonia, total** | with 0.3 kg for pH | **276.7** | **277** |
| **Carbon dioxide** | 5.457 × 44.009 | **240.1** | **240** |
| **Nitric acid (100 %)** | 5.318 × 63.012 | **335.1** | **335** |
| Water formed with urea | 5.457 × 18.015 | 98.3 | 98 |

Check: 185.9 + 90.6 + 240.1 + 335.1 - 98.3 = 753.4 kg = 327.7 + 425.7 kg.

What this says about the design:

- **Ammonia split.** AN takes 90.6 of 276.4 kg, or 33 %, of the reacting ammonia. The urea unit
  should pass on about a third of its ammonia; if it recycles more, fresh ammonia makes up the
  difference.
- **Water has to leave.** Acid of 60 wt% brings 223.4 kg water. With the 98.3 kg from urea that is
  321.7 kg, or 76.8 kg more than the product holds, before any scrubbing water. Without
  evaporation the acid would have to be at least 335.1 / (335.1 + 244.9 - 98.3) = 70 wt%.
- **Heat is available for it.** At the 104 MJ/kmol of `ammonium-nitrate-1` (gaseous ammonia, acid
  of similar strength) neutralisation releases 553 MJ/t, enough to evaporate about 245 kg at an
  ASSUMED 2.26 MJ/kg. This is an upper bound that ignores preheating and off-gas losses.
- **Size.** Urea is 328 t/d, against 2000 t/d in `urea-1`. The acid is a third of
  `nitric-acid-1`'s output. A side stream of a larger urea plant may be more realistic; the
  reviewer should decide.

## Hazards and materials for later stages

- **AN solution.** Heat, acidity, confinement and contamination (organics, chlorides, some metals)
  promote decomposition; `ammonium-nitrate-1` D-009 holds the sourced limits and safeguards. New
  here: urea and carbamate can reach the neutraliser. Limits for that are **open**.
- **UAN in a fire.** If the water boils off, the remaining solids may explode [S6].
- **Corrosion.** UAN attacks carbon steel; an inhibitor [S5] or a resistant coating [S2 9.1] allows
  its use for storage and transport. Carbamate service in the HP section needs stainless steel
  surfaces kept passive with oxygen [S2 6.1]. Neutraliser materials are **open**.
- **Explosive gas.** Inerts vents of a urea unit can form explosive mixtures of hydrogen, oxygen
  and ammonia [S2 6.2].
- **Ammonia releases.** Liquid ammonia at the gate, and off-gas ammonia if the acid feed to the
  neutraliser fails. Release quantities and trips are **open**.

## Open items

1. Consumption of steam, power, cooling water, ammonia, CO2 and acid of a real integrated plant.
2. Off-gas composition, share of CO2 vented, ammonia slip after the off-gas scrubber.
3. Condensate quantity and whether it can all return to the product. S2 9.4.1 allows
   nitrogen-bearing condensate as solvent.
4. Inhibitor: S1 and S2 give 1.4 kg/t, S5 gives 140 to 250 ppm. A formulated product against its
   active content would explain this, but no source says so. The substance is not named.
5. Neutraliser temperature, pH window and tolerated urea; biuret limit of the product.
6. Current world production. S1 8.1 gives only western Europe, 3.72 Mt of solution in 1998/99, so
   the band in `coverage.yaml` stays `n/a`.

## Next deliverable

After phase-2 acceptance, draw a BFD showing the off-gas transfer to the neutraliser.
Use it to develop a **balanced PFD at concept level** of the selected route, with
stoichiometric conversions and specified splits. A preliminary inventory follows from it. No step
to P&ID or 3D is implied.

- **Components:** NH3, CO2, H2O, CO(NH2)2, NH4NO3, HNO3, N2, O2, with biuret C2H5N3O2 optional.
  Carbamate is carried as NH3 + CO2, as in `urea-1`.
- **Property method:** an electrolyte activity model (extended UNIQUAC or electrolyte NRTL) for the
  NH3-CO2-urea-water and AN-water parts is our suggestion. Core has none qualified for them
  (`urea-1` D-008, `ammonium-nitrate-1` validation notes), so equilibrium data have not been
  collected and temperatures would be specified, not predicted.
- **Data gaps in the way:** open items 1, 2 and 5. Without them the ammonia split and the vented
  CO2 are ASSUMED and need a sensitivity range.

Values a balance can be compared with:

| Quantity | Value | Source |
|---|---|---|
| Urea, AN and water in the product | 327.7, 425.7 and 244.9 kg/t | S1 Table 8.12 |
| UAN-30 composition range | AN 38 to 45, urea 30.5 to 35.6 wt% | S5 |
| Mixing energy, route (a) only | 10 to 11 kWh/t, reading open | S1 Table 8.12, S2 9.4.2 |
| Feeds | 276.7 kg NH3, 240.1 kg CO2, 335.1 kg HNO3 per t, a lower bound | Calculated above |
