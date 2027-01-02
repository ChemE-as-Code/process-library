---
stage: design-brief/v1
issue: 1204
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: mineral products
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Peat processing · baled horticultural growing medium

[Issue #1204](https://github.com/ChemE-as-Code/process-library/issues/1204) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not
assessed*. There is no process folder, no `coverage.yaml` entry and no reserved slug.
Site and geography are **OPEN**. Capacity is **ASSUMED**.

Numbers in parentheses refer to the open source register. **ASSUMED** marks screening
choices and **OPEN** marks missing evidence. The [Ullmann Peat chapter](https://doi.org/10.1002/14356007.a19_015)
in #1204 is a reading pointer only. No data or content from it enter this brief.

## Product and harvest quality

Select a limed, fertilised peat growing medium for potting. **Fuel peat is a separate
candidate** with its own moisture, ash and heating-value requirements. Neither fuel
briquettes nor combustion provide a proxy for this product.

Canadian vacuum harvesting (1) and commercial white peat fractions and substrate mixes
(2) support the individual steps. Deployment of the complete reference line at one
site remains **OPEN**. Use these **ASSUMED** acceptance criteria for a first balance.

- Receive field-dried, nutrient-poor Sphagnum peat at the stockpile at 50% water by
  wet mass. Select lightly decomposed material in the commercial H2–H4 range (2)
  on the von Post scale. Limit ash to 5% of oven-dry mass before liming.
  Record humification by harvest lot and check moisture and ignition residue on
  representative samples. Actual distributions and test protocols are **OPEN**.
- Bale a nominal 0–20 mm fraction (size class offered in (2)) at 45% water by wet
  mass with a target pH in water of 5.5–6.5. Confirm pH after mixing. Lime demand,
  fertiliser formulation, electrical conductivity limit and expanded bale volume
  remain **OPEN**. This is a proposed grade, without a crop performance claim.

## Route and boundary

| Stage | Inside the proposed production balance | Outside or tracked separately |
| --- | --- | --- |
| Field | Clear and prepare the surface, cut and maintain drains, lower the water table and mill thin layers (1, 3). Track equipment fuel and drained area by year. | Sod cutting and dredging are alternative routes. Track prior land use and post-closure restoration separately. |
| Drying and collection | Harrow and turn in sun and wind, check moisture, vacuum collect and haul to stockpile (1). Track evaporation, rain uptake and stock changes. | No fired dryer. Soil carbon losses require a separate inventory. |
| Finishing | Recheck stockpile moisture, screen out wood, separate size fractions and weigh rejects. Blend selected material with lime and fertiliser, condition moisture, compress and wrap bales. Include power, additives and packaging as inputs. | Upstream manufacture of inputs, downstream freight, cultivation and disposal lie beyond the equipment boundary. |

Use an annual balance over seasonal harvest cycles. Rain can interrupt a drying pass
and delay collection by days (1). Obtain paired layer moisture and elapsed time with
rainfall, turning frequency and collected dry mass per hectare. Check whether field
drying can reach the finishing target after storage. The receipt and bale targets
alone cannot establish evaporation or drying duty.

**ASSUMED functional unit** is one tonne of finished dry matter at the bale gate,
including dry amendments and excluding wrap. **ASSUMED capacity** is 10,000 t of
finished dry matter per year. At 45% water, *calculated* wet output is
1 / (1 − 0.45) = 1.818 t per unit, including 0.818 t water, or about
18,182 t wet per year. At receipt, 1 t dry peat requires 1 / (1 − 0.50) = 2 t
wet peat. For each unit, subtract dry amendments from finished dry mass and divide
by dry peat recovery before applying that receipt conversion. Recovery is **OPEN**.

## Carbon inventory remains open

Drainage exposes soil carbon to oxidation. Harvest transfers other carbon into the
substrate, where decomposition can continue after sale. These are land-use and
biogenic-carbon accounting decisions. Neither flux follows from dryer water loss.

- For boreal and temperate extraction land, the 2013 IPCC Wetlands Supplement,
  chapter 2, Table 2.1 gives 2.8 t CO₂-C per drained hectare per year for on-site
  soil emissions (3, 4). Ireland's 2023 inventory uses a country-specific
  1.68 t C per hectare per year for the nutrient-poor extraction bogs described
  there (4). These are alternative estimates for the same flux. Dissolved carbon,
  ditch methane and soil nitrous oxide require separate treatment.
- For off-site oxidation of horticultural peat, the 2006 IPCC Guidelines, volume 4,
  chapter 7, equation 7.5 and Table 7.5 use peat production and carbon content.
  The weight factors reported in (3) are 0.45 t C per tonne of air-dry nutrient-poor
  peat and 0.40 for nutrient-rich peat in boreal and temperate regions. These express
  carbon mass. Multiply by 44/12 for the corresponding CO₂ mass under complete
  oxidation. Neither finished wet bales nor oven-dry blend tonnes match that denominator.
- Ireland scales export statistics to include domestic use and flags uncertainty
  in reconciling weight and volume estimates (4). Trade quantities supply activity
  data. They do not measure product decay.

**OPEN** for a later LCI entry is how to attribute drained hectare-years across
production and closure, reconcile air-dry mass with measured peat carbon, and report
carbon leaving the gate and the timing of subsequent oxidation without counting it
twice. Keep carbonate in lime distinct from peat carbon. No accounting rule is selected.

## Recommendation

A later entry is warranted if site data can connect land occupation to saleable
output. First obtain one site's seasonal dry-matter and water balance for one grade,
including drained area, drying observations, stock changes, screen yields, amendment
doses and metered fuel and electricity. Reconcile one year of bale shipments against
that balance before commissioning a flowsheet.

## Open source register

1. Premier Tech, [Canadian sphagnum production](https://www.pthorticulture.com/en-us/training-center/sphagnum-peat-moss-production-and-sustainability-in-canada),
   harvesting discussion around Photo 1. Public producer account, qualitative operating facts only.
2. UAB Laveksa, [product catalogue](https://www.laveksa.lt/our-products/),
   white peat H2–H4 and substrate fractions. Public supplier listing, individual grade facts only.
3. FAO, [EX-ACT technical description v7](https://www.fao.org/fileadmin/templates/ex_act/pdf/Technical_guidelines/EX-ACT_technicaldescription_EN_v7.pdf#page=95),
   active peat extraction, OM-5 and OM-9. Public technical guidance, individual factors
   and IPCC locators used as facts. IPCC values cited through this compilation.
4. Ireland Environmental Protection Agency, [National Inventory Report 2023](https://www.epa.ie/publications/monitoring--assessment/climate-change/air-emissions/NIR-2023-Final_v3.pdf#page=286),
   section 6.6 on extraction soils and 6.6.6 on horticultural peat. Public national
   inventory, factual comparison and independent summary of methods only.
