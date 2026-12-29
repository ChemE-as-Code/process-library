# Fatty acids from coconut oil

Discovery brief for [#978](https://github.com/ChemE-as-Code/process-library/issues/978), tracker #174, P3.
Unreviewed. No process ID reserved. Calculation maturity and validation are unassessed.
**OPEN** identifies missing evidence, **ASSUMED** identifies screening choices and
*calculated* identifies results derived here.

## Product and gap

Target a bulk distilled cut containing **at least 99 wt% lauric acid (C12)**.
[IS 10931, foreword §0.2](https://law.resource.org/pub/in/bis/S06/is.10931.1984.pdf)
identifies coconut oil as a source and repeated fractionation as a path to 99% purity.
Gianazza §6 (PDF p. 15) reports 98–99% purity for individual coconut acid
fractions including C12, reaching 99.5% in some cases. We use 99 wt% as
the design minimum and evaluate the balance at that limit.

[Lee H. Smith, product sheet p. 1, typical composition and specifications](https://leehsmith.com/docs/spec_lauric-acid.pdf)
lists a typical composition of 98.5% C12, 0.5% C10 and 0.5% C14 for its
hydrogenated “99%” flakes and specifies no minimum C12 content.
Bulk delivery and the mass basis are **ASSUMED**. Buyer limits on colour,
unsaturation and adjacent homologues without hydrogenation remain **OPEN**.

The search across `processes/`, `docs/discovery/`, `coverage.yaml` and
`chemicals/chemicals.yaml` found a registered `lauric-acid` and downstream uses
but no producer of this cut or supplier of refined coconut oil. Buy the oil at the gate
pending an upstream entry (#977).

- `fatty-amines-1/process.yaml` (summary) takes lauric acid directly for nitrile synthesis.
  Confirm impurity tolerance before linking. `fatty-alcohol-ethoxylates-1/DESIGN.md`
  targets a C12–14 alcohol derivative. It would need acid reduction and blend adjustment first.
- `biodiesel-1/process.yaml` targets soybean methyl esters. Its glycerol stream shares
  a potential refinery destination, but the ester plant supplies neither this oil nor this acid.
- [Soap](1688-soap.md) consumes coconut oil in a blend and stops at sodium salts.
  [Margarine and shortening](804-margarine-shortening.md) retain the fats in food products.
  Neither supplies a separated free acid.

## Route evidence

[Gianazza, Fatty Acid Technology](https://www.gianazzainternational.com/wp-content/uploads/2024/11/Fatty-Acid-Technology.pdf)
is the equipment reference below. Its plant captions give separate capacities.
A named site demonstrating the complete coconut-to-C12 train is **OPEN**.

| Operation | Demonstrated scale and decision |
| --- | --- |
| Continuous high-pressure countercurrent splitting, Colgate–Emery type | Gianazza §3.1 (PDF p. 8), UNITOWER plant caption, 120 t/d, site **OPEN**. [CPM, Fat Splitting Column, opening paragraph](https://onecpm.com/product/fat-splitting-column/) identifies the process family and catalyst-free operation. |
| Twitchell splitting | Site and rate **OPEN**. Would need a reagent and removal balance. |
| Batch autoclave splitting | Gianazza §3.2 (PDF p. 9) recommends batch plants up to 30 t/d. Site and actual rate **OPEN**. Batch schedule and vessel count unresolved. |
| Saponification followed by acidulation | Site and rate **OPEN**. Neutralising the soap introduces a salt outlet. |
| Fractional distillation after splitting | Gianazza §6.1 (PDF p. 16), distillative fractionation plant caption, 180 t/d, site and C12 throughput **OPEN**. |
| Microbial production | Non-commercial option for this screen only. Scale **OPEN** ([issue review](https://www.sciencedirect.com/science/article/pii/S0960852425009964)). |

Select continuous splitting followed by repeated vacuum fractionation. The equipment
reference explicitly includes coconut oil under UNITOWER and describes direct steam
injection. Fractionation isolates the saleable homologue from the mixed splitter product.
The two capacities above do not establish an integrated plant rate.

## Battery limits

| Block | Inputs, transfers and outlets |
| --- | --- |
| Receipt | Receive refined coconut oil, filter and preheat. Oil extraction and refining upstream. Filter waste **OPEN**. |
| Splitting column | Feed oil from below, water from above and inject steam. Flash the upper acid phase and withdraw glycerol water below. |
| Water separation | Recover entrained fat for recycle. Send clarified sweet water to evaporation. Export crude glycerol and route condensate to water recovery. |
| Acid finishing | Dry and vacuum fractionate into light cuts, C12 product and heavier acids. Withdraw pitch separately. Collect flash and vacuum condensate and send noncondensable vents to treatment. |
| Exclusions | No hydrogenation, flaking, packing or glycerol refining. Whether the cut needs polishing to meet buyer specifications is **OPEN**. |

## Screening balance per tonne of product

**ASSUMED** dry neutral oil, complete hydrolysis, mean chain length C12.
Use saturated C12 equivalents for the average molecular mass of all acids, including
the combined shorter and longer cuts. This approximation preserves a separate cut yield.
Assume 49.5 mass% C12 in recovered acids and complete C12 recovery into a 99% cut.
For comparison, the coconut profile in the [soap brief](1688-soap.md) gives
48 mass% C12 and a mean acid molar mass of 206.52 g/mol. Using 49.5% reduces
the mixed acids required, while using 200.32 g/mol increases the calculated
glycerol per tonne of acids.
The oil assay and column recoveries are **OPEN**. Thus *calculated* mixed acids
= 1,000 × 0.99 / 0.495 = 2,000 kg. The other cuts carry 1,000 kg after
10 kg of non-C12 acids accompany the product.

One mole of triglyceride plus three waters gives three acids and one glycerol.
Using **ASSUMED** rounded atomic masses C 12.011, H 1.008 and O 15.999,
the *calculated* acid amount is 2,000 / 200.322 = 9.98393 kmol.
Reaction water = 9.98393 × 18.015 = 179.86 kg and glycerol =
9.98393 × 92.094 / 3 = 306.49 kg. Oil by difference = 2,126.63 kg.
The ideal glycerol yield is 306.49 / 2,126.63 = 14.4% of oil mass, above
the 12–13% Gianazza reports for lauric feedstock (§3.2, PDF p. 9, yield).

**ASSUMED** 1,450 kg excess water including condensed injection steam.
All excess reports to sweet water, giving *calculated* 306.49 / 1,756.49 =
17.4 wt% glycerol, within Gianazza §3.2’s typical 15–20% range for continuous
splitting (PDF p. 9, CONTIPERCOL and UNITOWER). Concentrate to **ASSUMED** 80 wt% glycerol with complete retention.
Neglect pitch, vents, filtration losses and separate flash losses for closure only.
Actual rates are **OPEN**.

| Inlet | kg/t | Outlet | kg/t |
| --- | ---: | --- | ---: |
| Coconut oil | 2,126.63 | C12 grade | 1,000.00 |
| Liquid water | 1,289.60 | Other acid cuts | 1,000.00 |
| Direct steam | 340.26 | Crude glycerol | 383.11 |
| | | Evaporator condensate | 1,373.38 |
| **Total** | **3,756.49** | **Total** | **3,756.49** |

*Calculated* residual (in less out) **0.00 kg/t**. Sweet water is internal.
Carry crude glycerol as a separate co-product. Check contaminants and pretreatment
before connecting to `glycerol-1`, whose manifest specifies biodiesel crude.
Defer allocation across glycerol and acid cuts until yields and destinations are verified.

## Splitting steam check

Select 250 °C and 50 bar gauge (CPM opening paragraph), approximately 51 bar absolute.
Gianazza §3.2 (PDF p. 9), specific requirements for UNITOWER, gives a typical tallow basis of
160 kg of 60 bar steam per tonne of fat. **ASSUMED** transfer to coconut oil gives
2.12663 × 160 = 340.26 kg direct steam per tonne of cut. **ASSUMED** 60 bar absolute and 300 °C,
with boiler feedwater at 100 °C at delivery pressure. *Calculated* enthalpies from
`iapws` 1.5.4, `IAPWS97(P=6, T=... ).h` (MPa, K), at 573.15 and 373.15 K
give boiler heat **340.26 × (2,885.49 − 423.53) / 10⁶ = 0.84 GJ/t** before boiler losses.

As a check, condensing to column liquid conditions (5.1 MPa, 523.15 K,
1,085.66 kJ/kg by the same method) supplies about 0.61 GJ/t.
With **ASSUMED** heat capacities of 2.0 and 4.2 kJ/(kg K) for oil and water,
that covers 612,000 / (2,126.63 × 2 + 1,289.60 × 4.2) ≈ 63 K of final heating.
This requires substantial feed preheat, consistent with the end zones in Gianazza §3.1.
Actual heat recovery, reaction duty, steam demand and separate duties for evaporation
and vacuum fractionation are **OPEN**.
