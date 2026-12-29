# Phase-change thermal storage media

[Issue #966](https://github.com/ChemE-as-Code/process-library/issues/966) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation.** Model bulk CMC11-90, a thickened Glauber's salt phase-change material (PCM) for cold storage. The **10–15 °C** screening band (**ASSUMED**) brackets the first-cycle melting onset of **10.75 °C** and peak of **14.19 °C**. The measured heat of fusion was **125 kJ/kg** [1, Table 3]. The peak does not establish the end of melting.

We selected this laboratory formulation because the same study reports preparation, composition and cycling. Rubitherm supplies commercial organic and inorganic media and lists a Berlin address [S1]. Its manufacturing location and annual output are **OPEN**. We have no evidence that it makes CMC11-90.

## Routes and demonstrated scale

| Route | Demonstration | Decision |
| --- | --- | --- |
| Fractionate paraffin and blend cuts to the target band | Laboratory paraffin blending for emulsions [4] and commercial organic PCM supply [S1]. The cut specification, fractionation route and throughput for this band are **OPEN**. | Defer until a blend recipe and separation yields can be linked to `linear-paraffins-1` or `lube-base-oils-1`. |
| Formulate sodium sulfate decahydrate with melting-point depressants, a nucleator and a thickener | 20 g vial preparation [1, §4] | Reference. Borax promotes nucleation and sodium carboxymethyl cellulose (CMC) limits segregation. |
| Blend fatty acids at a eutectic composition | Laboratory blends and thermal cycling [2] | Separate feed supply and transition specification. |
| Melt sugar alcohols | Laboratory ageing tests on erythritol [3] | Reject for this cold band. The study addresses medium-temperature storage. |
| Microencapsulate a PCM core | Commercial encapsulation offering [S1], production volume **OPEN** | Downstream variant requiring a shell inventory and core loading. |

## Basis and boundary

The proposed life-cycle inventory (LCI) supplies **1 kg of bulk medium at the plant gate**. The tonne below is a calculation basis. Industrial batch size and annual capacity remain **OPEN**.

Follow Method 1 [1, §4]. Heat distilled water to 50 °C, disperse CMC to form a gel, then stir in anhydrous sodium sulfate, ammonium chloride, potassium chloride and borax in sequence. Cool, refrigerate overnight and test a sample for thermal performance. Include these operations through bulk discharge (**ASSUMED**). Purchase the ingredients upstream.

Exclude packaging, storage vessels, heat exchangers and use cycles. A macroencapsulated panel or ball adds a container. A microencapsulated slurry adds both shell and carrier. Each needs its own mass balance before capacity can be quoted per kg of finished product.

## Balance per tonne of bulk medium

**Calculated** from [1, §§2, 4–5 and Table 1], assuming complete recovery (**ASSUMED**). Interpret the three salt additions as 15% of the final batch, leaving 95.07 − 15 = 80.07% sodium sulfate decahydrate equivalent. Split that hydrate into anhydrous salt and ten waters per formula unit. Borax enters hydrated.

| Purchased input | Mass % | kg/t |
| --- | ---: | ---: |
| Anhydrous sodium sulfate | 35.30 | 353.0 |
| Distilled water | 44.77 | 447.7 |
| Ammonium chloride | 7.72 | 77.2 |
| Potassium chloride | 4.28 | 42.8 |
| Borax decahydrate | 3.00 | 30.0 |
| Sodium CMC, 90 kg/mol | 4.93 | 49.3 |
| **Total to bulk product** | **100.00** | **1,000.0** |

**Recipe check.** The paper also describes additions relative to the hydrate. Our interpretation reproduces the Method 1 dose of 11% relative to water (49.3/447.7). Table 1 implies 0.986 g CMC per 20 g sample, whereas Table 5 lists 2.2 g. Confirm the weighing record before scale-up.

Screen [potassium-chloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/potassium-chloride-1) for KCl and the ammonium chloride co-product of [glycine-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/glycine-1) for NH₄Cl. Verify purity and any purification burden before linking these technical grades. The library registers `sodium-sulfate` in `chemicals/chemicals.yaml`. Supply inventories for anhydrous sulfate and borax remain **OPEN**.

### Heat and mixing

- **Calculated water preheat.** For a 20 °C inlet and constant heat capacity of 4.18 kJ/(kg·K) (both **ASSUMED**), 447.7 × 4.18 × (50 − 20) gives **56.1 MJ/t** before losses.
- **Calculated mixing time.** The lab sequence takes 30 + 4 × 20 = 110 minutes [1, §4]. At the same duration (**ASSUMED**), electricity in kWh/t equals mean mixer input in kW times 1.83 h divided by batch tonnes. Power and industrial mixing time are **OPEN**.
- **Calculated remelt duty.** One full melt of solid product absorbs 1,000 × 125 = **125 MJ/t** as latent heat alone. The process starts from separate ingredients. Adding this remelt duty to water preheat would misrepresent batch preparation. Hydration, dissolution, vessel heating, heat losses and refrigeration demand remain **OPEN**.

### Cycling and capacity

Thakkar et al. used differential scanning calorimetry on 5–10 mg samples over −35 to 45 °C at 2 °C/min, with intervening cycles outside the instrument [1, §3]. At cycle 15 the melting onset was 10.15 °C and heat of fusion was 130 kJ/kg [1, Table 3]. The endpoint was 4% above cycle 1. This short test cannot establish long-term retention or the fraction accessible within the narrower design band.

For comparing medium inventories, the first full melt gives **125/3,600 = 0.0347 kWh of latent capacity per kg**, or **28.8 kg per kWh**. Capacity is a secondary indicator. The dataset functional unit remains 1 kg. Delivered lifetime heat would also require usable temperature limits, losses and replacement frequency.

## Source register

1. Thakkar et al. (2024), [Glauber's salt formulations thickened with CMC](https://www.mdpi.com/1996-1944/17/10/2442), *Materials* 17, 2442, CC BY 4.0. Preparation, formulation and thermal tests.
2. [Binary fatty-acid eutectics](https://www.mdpi.com/2297-8739/10/1/49), *Separations* 10, 49 (2023), CC BY. Laboratory route screen.
3. [Erythritol stability under thermal exposure](https://www.mdpi.com/2076-3417/11/12/5448), *Applied Sciences* 11, 5448 (2021), CC BY. Laboratory route screen.
4. [Storage capacity and cycling of PCM emulsions](https://www.mdpi.com/2076-3417/11/8/3612), *Applied Sciences* 11, 3612 (2021), CC BY. Paraffin blend preparation.

**[S1] Commercial evidence only.** [Rubitherm Technologies, company profile](https://www.rubitherm.eu/en/about-us.html). No property or recipe values used.

## Open points

- **OPEN** — Reconcile the recipe bases and measure batch variation, full melting interval, freezing delay and segregation through extended cycling in representative containers.
- **OPEN** — Verify a manufacturing site, batch and annual output for this formulation. Meter agitation, heating and cooling and quantify evaporation, sampling, wash water and rejected batches.
