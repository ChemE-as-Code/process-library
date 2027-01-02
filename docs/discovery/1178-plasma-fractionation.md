---
stage: design-brief/v1
issue: 1178
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: pharmaceuticals
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Human plasma fractionation · albumin and immunoglobulin G from pooled source plasma

[Issue #1178](https://github.com/ChemE-as-Code/process-library/issues/1178) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not
assessed*. There is no process folder, no `coverage.yaml` entry and no reserved slug. Capacity,
site and geography are **OPEN**.

Numbers in brackets such as (1) point to the source register at the end, which states the reuse
basis of each source. Values without a source are **ASSUMED**; questions left open are **OPEN**;
arithmetic done here from sourced inputs is marked *calculated* and is a screening figure, never
a design value. **The Ullmann chapters named in #1178 are reading pointers only: no value, table,
figure or sentence of them is used or restated here.** Nothing in this brief is a grade, potency,
purity or medical claim, and none of it is a specification for a medicinal product.

## Scope, and what is out

Scope this candidate as **industrial fractionation of pooled human source plasma by cold-ethanol
(Cohn / Kistler-Nitschmann) precipitation with chromatographic polishing**, making albumin and
intravenous immunoglobulin G as the driving products. That is the route the industry still runs:
today's methods descend from the cold-ethanol precipitation developed by Cohn in the 1940s, and
ethanol fractionation remains in wide use among fractionators for recovering albumin (6). The
Cohn-Oncley variant dominates, with minor modifications from company to company, while the
Kistler-Nitschmann variant is run by one manufacturer and its licensees (1).

**Out of scope, and out of the library:** blood and plasma collection, donor selection and
testing, blood-component preparation in blood banks (a centrifugation and logistics chain, not a
chemical process), transfusion medicine and clinical use. The published carbon footprint of
blood-**component** manufacture (10) stops short of fractionation and is not a proxy for it.
Recombinant coagulation factors and haemoglobin-based oxygen carriers are separate candidates
(#1288). Slaughterhouse blood for food, feed and fertiliser (plasma powder, globin, blood meal) is
a different product family on a different boundary and should stay a separate candidate.

## Product, scale and functional unit

The reference products are **human serum albumin solution** and **intravenous immunoglobulin G**,
both made in the same train from the same pool. Because every yield, condition and economic figure
in the open literature is expressed per unit of plasma, and because the process is irreducibly
multi-output, take the functional unit on the feed side:

> **Functional unit: 1,000 L of source plasma pooled and fractionated, reported with the whole
> product slate it yields.** Report the batch alongside.

Scale and batch structure, sourced:

| quantity | value | source |
| --- | --- | --- |
| Plant throughput | 100,000 to over 1,000,000 L plasma a year | trade and workshop statements (8, 9); a 1.4 million L/a plant is under construction (9) |
| Minimum for contract fractionation | at least 30,000 L a year, lower by agreement | WHO (3) |
| Batch at pooling and bulk fractionation | typically 1,000 to 4,000 L | WHO (3) |
| Pool size in practice | 300 to 6,000 L | ISBT workshop (8) |
| Donations per pool | of the order of 20,000 for a 2,000 L pool | WHO (2) |
| Plasma share of product cost | about 45 % | WHO (4) |

So **one functional unit is roughly one batch**, and the plant is a campaign of 100 to 1,000 such
batches a year. Per [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) a later entry
would be a dedicated train and would multiply cycle demand by cycles per batch.

## Boundary

| | |
| --- | --- |
| **Inside** | Receipt and cold storage of frozen source plasma; pool thawing and pooling; cryoprecipitation and separation of the cryoprecipitate; anion-exchange adsorption of the coagulation-factor and inhibitor fractions from cryo-poor plasma; the cold-ethanol precipitation steps with their centrifugation or filter-aid filtration; resuspension of the pastes; chromatographic purification (ion exchange, affinity, size exclusion) of albumin and IgG; virus inactivation and removal (low pH, solvent/detergent, pasteurisation, nanofiltration); ultrafiltration and diafiltration; formulation, sterile filtration and filling; ethanol recovery by distillation; CIP and SIP of the train |
| **Outside** | Donation, donor testing, plasma logistics and the cold chain to the gate; manufacture of ethanol, buffer salts, filter aids and formulation excipients; generation of purified water, water for injection and clean steam; external waste-water and solvent-waste treatment; final-lot release testing; packaging and distribution; fill-finish if a later entry decides to cut there |

Two boundary facts are worth recording because they are product properties and not logistics
choices. Plasma for fractionation arrives and is held **frozen at −20 to −40 °C** (2), so the
plant carries a deep-cold store inside its battery limit even though the cold chain to the gate is
outside. And the fractionation itself must run cold throughout: at industrial scale the whole
sequence is housed in cold rooms or in self-cooled equipment, and the last Cohn step reaches
**−8 °C in the reactor** (1).

## It is a multi-output process, and the hierarchy does not resolve it

One pool feeds one shared precipitation train that yields albumin, IgG, cryoprecipitate-derived
factor VIII and fibrinogen, a prothrombin complex, antithrombin and alpha-1-antitrypsin. New
products have historically been won from the side fractions that this precipitation scheme throws
off (6), which makes them co-products rather than wastes. A later entry must state its
allocation in `lca/README.md` ([ADR 0070](../adr/0070-a-multi-output-process-states-its-allocation-in-lca-readme.md)).

Walking the hierarchy of [system-model.md](../system-model.md) §2, **without deciding it**:

1. **Subdivision fails.** The precipitation steps are serial and shared: every product but the
   cryoprecipitate passes through the same tanks and the same ethanol. There is no cut that gives
   one product.
2. **A physical relationship fails too.** This is not a separation whose products leave in
   different thermodynamic states (so exergy, `physical-exergy`, does not apply), and none of the
   products is a fuel (so `physical-energy` does not apply).
3. **The WBCSD rule of step 3 cannot be computed as written.** It needs every co-product in kg,
   and "a dataset with a co-product counted in another unit needs a curated rule". Factor VIII,
   factor IX, the prothrombin complex and antithrombin are sold and measured in **international
   units of activity**, not in kilogrammes — their protein mass is negligible (factor VIII is
   present in plasma at 0.3 mg/L (2)). So the hierarchy's own text sends this process to a
   **curated rule**.

Economic allocation is one candidate shape for that rule, on the expectation that the price per
gram of IgG and of albumin differ widely; but **no open price series was found for either
product**, so whether the ratio clears the factor of 5 the rule uses as its threshold is **OPEN**
and unevidenced here. The brief therefore rules nothing in and nothing out, mass allocation
included: the choice belongs to the curated allocation decision a reviewer makes once the prices
are in hand. The one input that decision will want from the mass side is recorded above — albumin
is about 85 % of the quantified product mass (25 of 29.3 kg, *calculated*) — and what that implies
for allocation is for that decision, not for this brief.

## Screening balance per functional unit

All figures are per **1,000 L of source plasma**. They are screening figures: yields differ
between plants, between plasma categories and between process generations, and the sources below
disagree with each other where noted.

### What comes in with the plasma

**Basis, stated once and used throughout:** the individual protein concentrations of (2) are
concentrations in **plasma itself**, and they sum to 57.1 g/L, which is consistent with the
roughly **60 g/L of total protein in undiluted plasma** (1) and *not* with the 50 g/L that (2)
sets as the **minimum specification for anticoagulated plasma for fractionation** — a floor on a
diluted stream, not a composition. Taking 50 kg of total protein together with the component
masses below would overstate the components by about 14 % and is the error an earlier draft of
this brief made. The table therefore runs on **1,000 L of undiluted plasma, 60 kg of total
protein**. The anticoagulant dilution factor that converts this to a litre of plasma as received
at the plant is **OPEN**; on a 50 g/L as-received basis every component mass below would fall by
about 17 % (50/60) and, at fixed product yields per 1,000 L, every recovery fraction would rise by
about 20 % relative (60/50).

| protein | kg per 1,000 L of plasma | basis |
| --- | ---: | --- |
| Total protein | 60 | undiluted plasma, about 60 g/L (1) |
| Albumin | 40 | (2) |
| Immunoglobulin G | 12.5 | (2) |
| Fibrinogen | 3.0 | (2) |
| Alpha-1-antitrypsin | 1.5 | (2) |
| Antithrombin | 0.10 | (2) |
| Factor VIII | 0.0003 | (2); about 700 to 1,000 IU of activity per litre (1, 2) |
| **Listed above** | **57.1** | ***calculated*** sum of the six entries |
| Not itemised here | about 2.9 | *calculated* by difference; other globulins, transferrin, haptoglobin, ceruloplasmin and the rest |

Nearly all of the protein in a litre of plasma has an established clinical use (1) — so almost
everything in the feed is in principle a product, and what is lost is lost to the process and not
to the raw material.

### What leaves as product

| product | per 1,000 L | recovery of what came in | source |
| --- | ---: | ---: | --- |
| Albumin | **25 kg** | **63 %** *calculated*, 25 / 40 | 25 g/L (8); 25 g/L industrial technical yield (11) |
| Immunoglobulin G | **3.5 to 4.2 kg** | **28 to 34 %** *calculated*, 3.5/12.5 and 4.2/12.5 | about 3.5 to 4.2 g per litre of plasma (1); 3 to 5 g/L (8) |
| Alpha-1-antitrypsin | 0.25 kg | 17 % *calculated*, 0.25 / 1.5 | (8) |
| Factor VIII | 100 to 200 kIU | 10 to 20 % of the activity present | routine final recovery 100-200 IU/L, with the greater part of the potential supply lost (1) |
| Factor IX / prothrombin complex | about 275 kIU | — | (8) |
| Antithrombin III | about 250 kIU | — | 250 IU/L (8); 250 IU/L technical yield (11) |

**A unit the table deliberately does not convert:** (12) declares yields of **25.2 g of albumin
and 3.6 g of IgG per kilogramme of plasma**. Those are per unit **mass**, where (1), (8) and (11)
report per unit **volume**, and converting between them needs a plasma density that **no source
read here states**. We do not assume one, so (12) is recorded as corroborating the order of
magnitude only and is excluded from the recovery arithmetic above. **A sourced density for plasma
as fractionated is OPEN**, and until it exists the per-kilogramme and per-litre literatures should
not be pooled.

**The disagreement to flag:** (8) gives 200 to 260 IU of factor VIII per litre where (1) gives 100
to 200 IU/L as the routine *final* recovery after high-purity concentration. The two are probably
measuring different places in the train — cryoprecipitation alone recovers 300 to 500 of every
1,000 IU theoretically present, and purification to a high-purity concentrate loses substantially
more (1). A later entry must say which step its number belongs to. Fibrinogen concentrate yield
per litre of plasma was **not found in any openly citable source** and is **OPEN**.

**Protein closure, *calculated* on the 60 kg basis set above.** Of the 60 kg of protein entering
with 1,000 L of plasma:

| fate | kg per 1,000 L | what it is |
| --- | ---: | --- |
| Quantified product | **29.3** (28.8 to 29.5) | albumin 25 + IgG 3.5-4.2 + alpha-1-antitrypsin 0.25; **49 %** of the feed protein |
| Co-products whose mass is not quantified | **OPEN, bounded by about 3.1** | fibrinogen concentrate (feed fibrinogen 3.0 kg bounds it; its yield is unsourced) and antithrombin (feed 0.10 kg). Sold and measured in IU or as concentrate mass nobody publishes per litre |
| Co-products whose mass is negligible | < 0.01 | factor VIII, factor IX and the prothrombin complex: real products, but milligramme-scale in protein mass (factor VIII enters at 0.3 mg/L (2)), so they cannot close the balance however much activity they carry |
| Unaccounted: losses plus unlisted side fractions | **at least about 27.4** | discarded pastes, side fractions with no product at that plant, and supernatants. The lower bound takes quantified product at the top of its range and every unquantified co-product at its ceiling: 60 − 29.5 − 3.1 = 27.4 |

So **roughly half** the feed protein leaves as quantified product and **most of the remainder is
loss, not unmeasured co-product** — the unquantified co-products can account for at most about
3 kg of the ~31 kg gap, and that ceiling assumes a 100 % recovery they certainly do not achieve.
Reading the whole gap as waste would be as wrong as reading it as product: the split between the
two is itself **OPEN** and plant-specific. That line is the engineering character of this process,
and it is why yield improvement, not throughput, drives the industry's investment (7).

### The ethanol and the process volume

| quantity | value | basis |
| --- | --- | --- |
| Ethanol in the final precipitation | 40 vol % | (1, 7) |
| Process volume at the last step | 1.5 × the starting plasma volume | (1) |
| Process volume, Cohn vs Kistler-Nitschmann | 2.2 × reduced to 1.7 × | (7) |
| **Ethanol inventory at the last step** | **0.6 to 0.9 m³ per 1,000 L plasma** | ***calculated***: 1.5 × 0.40 = 0.60 m³ and 2.2 × 0.40 = 0.88 m³ |
| Recovery | continuous distillation, 96 wt % distillate, about 1 wt % ethanol in the bottoms, reflux ratio 4.34, 23 ideal stages | modelled, not measured (5) |
| **Net ethanol make-up** | **OPEN** | see below |

The one published per-litre ethanol-consumption statement, (7), reports a reduction from about
2,000 to about 1,200 litres of ethanol per litre of plasma. **As printed the unit is wrong
by three orders of magnitude** — the paired process-volume ratios in the same sentence imply about
2.0 and 1.2 L of ethanol per litre of plasma. We do not use the figure. The underlying primary
(Kistler and Nitschmann 1962) is paywalled and was not read. The simulation study (5) reports a
campaign consuming about 1,500 kg of net ethanol over its scheduled batches, but the number of
batches in that campaign is not established in what was read, so it does not reduce to a figure
per functional unit. **A sourced net ethanol make-up per litre of plasma is the single most
important missing number in this brief.**

### Energy, water and the refrigeration question

**No life-cycle assessment, carbon footprint, energy inventory or water inventory of a plasma
fractionation plant has been published.** This was searched for deliberately — in the LCA
literature, in the sustainability reporting of five fractionators, and in the national blood
services — and the gap is real, not a search failure. The nearest published assessment (10) covers
blood-component manufacture and explicitly stops before fractionation.

What can be said:

- **Cold production is the dominant energy demand.** One fractionator states plainly that the
  biggest energy consumption is the production of cold, with natural gas driving steam and hot
  water and electricity driving refrigeration (13). It publishes group-wide absolutes with no
  plasma denominator, so no intensity can be derived.
- **The process sensible cooling duty is small, which is the useful finding.** Cooling the final
  mixture — about 1,373 kg *calculated*, 0.9 m³ of aqueous phase plus 0.6 m³ of ethanol at
  789 kg/m³ — from +2 °C to −5 °C over 7 K at an **ASSUMED** 3.6 kJ/(kg K) is 34.6 MJ, or
  **9.6 kWh of cold** *calculated*. At the library chiller's −15 °C brine level (0.396 kWh of
  electricity per kWh of cold) that is under 4 kWh of electricity per 1,000 L. Against (13)'s
  statement, the plant's real cold load must therefore sit in the **frozen-plasma store, the cold
  rooms and the jacket and vessel losses of holding 1.5 m³ at −8 °C for hours**, not in the
  process duty itself. Those are **OPEN** and a later entry must meter them, not calculate them.
- **The enthalpy of mixing ethanol into water is exothermic and is not negligible against the
  sensible duty.** The final mixture is about 10.3 kmol of ethanol and 50.0 kmol of water,
  60.3 kmol in all (*calculated* from the volumes above). An illustrative — **not sourced** —
  500 J per mole of mixture would be 30 MJ, the same order as the whole sensible duty. An
  ethanol-water excess-enthalpy correlation is needed before any cold balance is written: **OPEN**.
- **Clean utilities.** The only published sizing is modelled (5), for a plant on a 1,500 kg pool:
  cold water for injection 12,000 kg storage at 1,000 kg/h production and 4,500 kg/h peak; hot WFI
  25,000 kg at 3,000 kg/h and 8,500 kg/h peak; purified water 21,000 kg at 4,700 kg/h and
  8,500 kg/h peak; pure steam 1,000 kg/h instantaneous demand on about 100 kg/h production. These
  are **system capacities, not consumption per batch**, and they come from a simulation, not a
  meter. Consumption per functional unit is **OPEN**.
- **Cycle time.** The same study models Cohn fractionation at 85 h batch time and 23.5 h cycle
  time, bottlenecked on plasma pre-thawing, and albumin purification at 51 h and 24 h,
  bottlenecked on bulk pasteurisation (5). Modelled, and a useful order of magnitude only.

### Precipitation conditions

Stated in our own form from the sourced narrative of (1), which is published under a licence
compatible with this library. Every step is a precipitation from the previous step's supernatant,
separated by centrifugation or by filtration with a filter aid.

| step | ethanol (vol %) | pH | ionic strength | temperature | protein | what it carries |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Cryoprecipitation | 0 | — | — | thaw at 2-4 °C | — | factor VIII, von Willebrand factor, fibrinogen |
| Fraction I | 8 | 7.2 | 0.14 | −3 °C | 5.1 % | fibrinogen, vWF, factor VIII; 5-10 % of plasma protein |
| Fraction II+III | 25 | 6.9 | 0.09 | −5 °C | — | IgG, IgA, IgM, factors II/VII/IX/X; 25 % of plasma protein |
| Fraction IV-1 | 18 | 5.2 | 0.09 | −5 °C | 3 % | alpha and beta globulins, IgM, antithrombin III; 5-10 % |
| Fraction IV-4 | 40 | — | 0.11 | −5 °C | 1 % | ceruloplasmin, haptoglobin, transferrin; 5-10 % |
| Fraction V | 40 | 4.8 | 0.11 | −5 °C | 0.8 % | albumin, 85 to 98 % pure |

The sequence runs ethanol 8 → 25 → 40 vol %, pH 7.2 down to 4.6, and the temperature falls with
the ethanol from −3 to −7 °C, to avoid denaturation and aggregation (1). Fraction V precipitates
at pH 4.8, next to albumin's isoelectric point of 4.9 (1). The Kistler-Nitschmann variant replaces
Fractions I and II+III with a single Precipitate A at about 19 vol % ethanol and pH 5.85 (7).
Note two disagreements between (1) and (7): the Fraction IV-1 temperature (−5 vs −3 °C) and its
protein concentration (3 vs 1.6 %), and the Fraction IV-4 ionic strength (0.11 vs 0.09). The table
above follows (1) throughout for consistency; a later entry must resolve them against a primary.

Regulators do not set these values, but they do require that they be set and held: clear
specifications for ethanol and protein concentration, temperature, pH, ionic strength and
treatment time, with tolerances and the means of controlling them, are required (14). This makes
the operating window a **constraint on the design, not an optimisation variable** — the point #1178
raises about product requirements defining the outlet.

### Wastes

The streams leaving as waste are the ethanol-bearing supernatants and the distillation bottoms at
about 1 wt % ethanol (5), the pastes with no product (in the modelled Finnish case, Fraction I and
Fraction IV are both discarded (5)), spent filter aid, resin and membrane change-outs, and CIP
effluent. Waste treatment, and the ethanol and protein load in particular, is something the
process has to account for (1); at one fractionator's site, alcoholic waste water accounts for almost 83 % of hazardous waste (13).
Under [ADR 0054](../adr/0054-wastes-link-by-their-route-to-treatment-or-recovery.md) each of these
links by the route its dataset states first; the routes are **OPEN**.

## Library links

| stream or scope | library connection |
| --- | --- |
| Ethanol | `processes/ethanol-1` supplies the fractionation solvent. Confirm grade and whether the plant buys absolute or azeotropic ethanol before linking; the recovery column returns 96 wt % (5). |
| Cold at the reactor, −5 to −8 °C | `processes/utility-brine-minus-15` (glycol brine, −15 °C supply, 0.396 kWh electricity per kWh of cold, COP 2.86) is the right level under [ADR 0049](../adr/0049-cold-levels-link-the-closest-serving-refrigeration-utility.md). |
| Frozen plasma store, −20 to −40 °C | `processes/utility-brine-minus-30` (0.5692 kWh per kWh of cold, COP 1.95) covers −25 to −30 °C. **A duty below −30 °C has no library utility and stays a reported gap** — plasma held at −40 °C (2) is exactly that case. |
| Caustic for pH adjustment | `processes/chlor-alkali-1`, as `monoclonal-antibody-1` books it. The modelled case adjusts pH with sodium hydroxide at several points (5). |
| Process water | `processes/demineralised-water-1`; WFI and clean steam are a known understatement when booked as deionised water (`monoclonal-antibody-1` records this). |
| Effluent | `utility-wwtp` only after the ethanol and protein load is established; the alcoholic fraction is likely a hazardous-waste route, not a sewer. |
| Chromatography, virus filtration, UF/DF | `processes/monoclonal-antibody-1` already models ion exchange, low-pH virus inactivation, 20 nm virus filtration and 30 kDa UF/DF with buffer recipes, resin and membrane consumables and their disposal. **Reuse those blocks.** Its scale is the comparison point: 3,082 kg of water for injection per kg of antibody, 2,615 kg of it as chromatography buffers. Plasma fractionation makes 25 kg of albumin where that plant makes 2 kg of antibody a batch, so the buffer and WFI demand per batch is the question a later entry must answer, not the demand per kg. **Buffer consumption per functional unit — per 1,000 L of plasma — is OPEN**: nothing read here reports it, and the antibody plant's per-kg figures cannot be carried across, because the buffer volume follows the column volumes and the number of cycles, not the mass of product. |
| Medium, CIP and SIP | [#1460](1460-bioprocess-medium-cip-sip.md) scopes the cleaning and sterilisation service. There is no medium here — the feed is a purchased biological — but the CIP/SIP side applies in full. |
| Downstream siblings | [#1611](1611-vaccine-manufacture.md) cites this candidate and shares the chromatography, virus-inactivation and sterile-filtration operations; [#1613](1613-recombinant-protein-microbial.md) shares the chromatographic train on a recombinant feed. |
| Formulation and virus-inactivation reagents | **Not in `chemicals/chemicals.yaml`:** sodium caprylate (albumin, with pasteurisation at 60 °C for 10 h (7)), N-acetyl-DL-tryptophan, tri-n-butyl phosphate for solvent/detergent treatment, and the filter aids. `glycine`, `sodium-chloride`, `sucrose`, `polysorbate-80` and `tromethamine` already exist. Adding the missing four is a prerequisite for a Tier-1 entry. |

Searching `coverage.yaml` found **no entry for plasma, albumin, immunoglobulin or any blood
product**, and no `lci/open/` proxy for any of them. This candidate would be the library's second
biopharmaceutical entry after `monoclonal-antibody-1`.

## Open points

- **Net ethanol make-up per litre of plasma.** The most important gap. Needs the
  Kistler and Nitschmann 1962 primary, or a fractionator's disclosure.
- **The whole energy and water inventory.** Refrigeration duty at each level, cold-store holding
  load, cold-room air handling, WFI and purified-water consumption per batch, clean steam, and the
  distillation's reboiler duty. Nothing sourced. Metered, not calculated.
- **Ethanol-water enthalpy of mixing**, for the cold balance.
- **Chromatography buffer consumption per functional unit**, with it the water for injection and
  purified water that go into making the buffers, and the resin and membrane cycle lives that set
  them. Unsourced for fractionation; not transferable from `monoclonal-antibody-1` per kg of
  product.
- **Density of plasma as fractionated**, without which the per-kilogramme yield literature (12)
  and the per-litre literature (1, 8, 11) cannot be compared.
- **The anticoagulant dilution factor** between undiluted plasma and plasma as received, which
  sets whether the feed basis is about 60 or about 50 g/L of protein; at fixed product yields,
  going from 60 to 50 g/L raises every recovery fraction in this brief by about 20 % relative.
- **The split of the unaccounted protein** between genuine losses and side fractions that a given
  plant sells, which the closure table above can only bound.
- **Fibrinogen concentrate yield** per litre of plasma.
- **Prices** of albumin and IgG per gram, without which the allocation rule of §2 step 3 cannot
  even be evaluated. Then the curated allocation decision itself, which is a reviewer's: this
  brief excludes no allocation basis, mass included.
- **Which side fractions are products and which are waste at a given plant.** This changes the
  allocation and the waste inventory more than any process parameter does, and it is a commercial
  decision, not an engineering one.
- **Where the factor VIII recovery figure belongs** in the train (see the disagreement above).
- Two sources that were identified but not read and may close gaps: the 2026 IPFA/EBA symposium
  report in *Vox Sanguinis* (CC BY 4.0), which reportedly covers yield improvements in IgG
  recovery, and the version of record of (10).

## Source register

| source | licence and reuse limit |
| --- | --- |
| (1) [Expert Report to the Infected Blood Inquiry: Fractionation](https://www.infectedbloodinquiry.org.uk), February 2022, §§2, 6, 9A-9D | © Crown copyright 2022, **Open Government Licence v3.0**; compatible with CC BY 4.0. Facts restated in our own form here. |
| (2) [WHO Recommendations for the production, control and regulation of human plasma for fractionation](https://www.who.int/publications/m/item/annex4-ecbs-human-plasma-fractionation), WHO Technical Report Series 941, Annex 4 (2005), Table 2 and §§5.2, 5.4.5 | CC BY-NC-SA 3.0 IGO. **Cited facts only; nothing republished.** Carries no process conditions, yields or throughput figures. |
| (3) [WHO, Information Sheet — Plasma Contract Fractionation Program](https://www.who.int/publications/m/item/information-sheet-plasma-contract-fractionation-program), Feasibility Evaluation, Plasma volume | WHO, no licence stated, no date printed (internal evidence suggests about 2006). Facts only. |
| (4) [WHO, Guidance on increasing supplies of plasma-derived medicinal products in LMICs through fractionation of domestic plasma](https://iris.who.int/) (2021), ISBN 978-92-4-002181-5 | CC BY-NC-SA 3.0 IGO. Cited facts only. |
| (5) Valtavirta V, *Utilization of commercial batch process simulator for the process design of bio and pharmaceutical processes*, MSc thesis, Aalto University, 2016, §4.2 and Table 13 | Open-access thesis, author copyright. **Modelled, not measured**, and a student model. Every figure taken from it is labelled modelled. |
| (6) [Burnouf T, *Ann Blood* 2018;3:33](https://doi.org/10.21037/aob.2018.05.03) | Open access CC BY-NC-ND 4.0. Cited facts only, no table or figure reproduced. |
| (7) [Curling J, *Ann Blood* 2025;10:16](https://doi.org/10.21037/aob-25-31) | Open access CC BY-NC-ND 4.0. Cited facts only; its Table 1 is **not** reproduced. The ethanol-per-litre figure is flagged as misprinted and not used. |
| (8) Bult JM, *Plasma Fractionation Technologies: Benefits and Limitations*, ISBT Working Party for Global Blood Safety online workshop, 21 September 2021 | Publicly posted presentation, no licence stated. Facts only. The per-litre yields are attributed there to an earlier IPFA workshop. |
| (9) Curling J, *Fractionation in a nutshell*, 4th IPFA/EBA Symposium on Plasma Collection and Supply, Leuven, 11-12 February 2026 | Publicly posted presentation, no licence stated. Plant-scale facts only. |
| (10) [Heveran et al., *Transfusion*, 2026](https://doi.org/10.1111/trf.70495) | Version of record CC BY 4.0. **Blood components only; fractionation out of scope.** Only the scope statement is used; no per-unit value is taken, because the full text was not retrievable and secondary reports of its numbers disagreed. |
| (11) [Bocciardo et al., *Blood Transfus* 2007;5(2):85-92](https://doi.org/10.2450/2007.0033-06), Table I | Free to read, all rights reserved. Yield values cited as facts, table not reproduced. |
| (12) [Calizzani et al., *Blood Transfus* 2013;11(Suppl 4):s118-31](https://doi.org/10.2450/2013.018s) | Free to read, all rights reserved. Yield values cited as facts. Its yields are **per kilogramme of plasma** and are not converted to a volume basis here. |
| (13) Kedrion, *Sustainability Report 2023* | Corporate report, all rights reserved. Qualitative statements and the hazardous-waste share only; the absolute energy and water figures carry no plasma denominator and are not used. |
| (14) [EMA, Guideline on plasma-derived medicinal products](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-plasma-derived-medicinal-products_en.pdf), EMA/CHMP/BWP/706271/2010, §§5.4 and 6 | © European Medicines Agency 2011, reproduction authorised with acknowledgement. Sets requirements, specifies no values. |
| Cohn EJ et al., *J Am Chem Soc* 1946;68(3):459-475, [doi:10.1021/ja01207a034](https://doi.org/10.1021/ja01207a034); Kistler P, Nitschmann H, *Vox Sang* 1962;7:414-24 | **Paywalled, not read.** Cited as the primaries a later entry must obtain for the ethanol balance. |
| Ullmann chapters named in #1178 (Blood; Immunotherapy and Vaccines; Proteins) | Wiley copyright. **Scope pointer via the issue only. No chapter text, table, figure or value is used here.** |
