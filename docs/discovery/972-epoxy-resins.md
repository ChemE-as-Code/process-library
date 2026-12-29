# Epoxy resins — liquid bisphenol A grade

**Proposed brief, unreviewed** for [#972](https://github.com/ChemE-as-Code/process-library/issues/972) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID reserved. Calculation maturity and review status are **not assessed**.

## Product and priority

Keep **P2**. All three principal feeds have library entries and the product has industrial precedent. Grade control and losses in recovery remain too uncertain for a plant inventory.

Select unmodified liquid diglycidyl ether of bisphenol A (DGEBA) with its low oligomers. Use D.E.R. 331 as a commercial benchmark (1). Its typical epoxide equivalent weight (EEW) is 182–192 g per equivalent and viscosity is 11–14 Pa·s at 25 °C (*calculated* unit conversion). These are screening targets. Contract limits, including hydrolysable chloride, are **OPEN**.

## Routes and demonstrated scale

Westlake continued operating the liquid and solid resin units at Pernis after its July 2024 decision to mothball upstream allyl chloride and epichlorohydrin units. It approved site closure in June 2025 and stopped resin operations in October 2025 (2). Westlake reports combined Pernis capacity for base epoxy resins and intermediates of about 675 million lb/a (about 306 kt/a, *calculated*) (2). This figure does not isolate liquid resin capacity. The site recipe, grade split and liquid-only throughput are **OPEN**. EPA also distinguishes US basic liquid resin manufacture from blending (3). Its combined facility size range includes wet-strength resins and cannot size this train.

| Route | Demonstration and limit | Decision |
| --- | --- | --- |
| Quaternary ammonium coupling followed by staged caustic treatment (4) | Table 1 reports 9,400–9,900 cP at 25 °C (9.4–9.9 Pa·s, *calculated*), 50–100 ppm hydrolysable chloride and 1,500–1,900 ppm total chloride. Reactor size and production rate **OPEN**. | Select for the plant model because the example quantifies both caustic charges and describes salt separation between stages. Table 1 gives no EEW and viscosity falls below 11–14 Pa·s. Grade fit remains **OPEN**. |
| Gradual caustic addition with water removal (5) | Examples 1 and 9–13 are comparison runs. Examples 2–8 illustrate the invention. Example 27 removes NaCl continuously in an external centrifuge during reaction, before distilling off excess ECH. | Set aside despite lower hydrolysable chlorine in example 27. Examples 2–7 report EEW of about 170–181 g/eq, below the 182–192 target. Example 27 reports *n* = 0.014, implying about 172 g/eq (*calculated* using the ideal chain model below). |
| Advancement of liquid DGEBA with additional bisphenol A (6) | Bench fusion test with about 10 g precatalysed resin. The disclosed higher grades span roughly 500–7,000 g/eq. Industrial scale of this recipe **OPEN**. | Reject both intermediate and high EEW grades. Chain extension consumes the selected outlet. |
| Direct aqueous caustic synthesis of solid resin (taffy) (7) | Source (7) gives only a general description. Batch size and commercial deployment of the recipe **OPEN**. | Reject because solid resin requires a different endpoint and finishing basis. |

In (5), comparison example 1 gives EEW 190 g/eq, viscosity 10,700 cP and 0.68 wt% hydrolysable chlorine. With 5% excess NaOH, example 14 gives 0.3 wt% with other properties practically unchanged from example 1. At the same excess, examples 15–21 give 0.02–0.09 wt% and example 27 gives 0.003 wt% (30 ppm, *calculated*), below the 50–100 ppm in (4).

## Plant boundary

Functional unit **ASSUMED** to be **1 t of neat, washed and stripped liquid resin at the plant gate**. Use the staged sequence in (4) with continuous operation **ASSUMED**. No annual capacity assigned.

| Location | Included operations and crossings |
| --- | --- |
| Feed gate | Receive bisphenol A (BPA), epichlorohydrin (ECH), aqueous NaOH, benzyltrimethylammonium chloride, sodium carbonate, wash water and utilities. Exclude their production. |
| Reaction and salt removal | Couple BPA with excess ECH. Add caustic while evaporating water with ECH, centrifuge out salt, then treat the organic liquid with caustic and carbonate and separate the aqueous phase (4). |
| Finishing and solvent recovery | Include water washing and vacuum stripping. Condense and separate overheads. Return recovered ECH internally (**ASSUMED**, compare the condensate split in 5). No separate extraction solvent assumed. Send stripped bottoms to product storage. |
| Other outlets | Export salt cake, brine, wash effluent, aqueous condensate and residual vents. Allow an organic purge for heavies (**ASSUMED**). Keep saleable oligomers in product. Exclude waste treatment, brine reuse and disposal credits. |
| Downstream | Exclude advancement, dilution, hardeners, formulation and cure. |

## Screening balance

Use the typical mean repeat count of 0.15 reported for the benchmark (1). **ASSUMED** ideal linear chains with two terminal epoxides, complete conversion of BPA and no side reactions. Coupling opens two ECH rings per BPA to form a bis(chlorohydrin) ether. Two NaOH close those rings to DGEBA, releasing two NaCl and two water. For the oligomer correction, each additional BPA bridges two epoxy ends by ring opening without releasing water.

Each repeat adds one BPA and one glycidyl link, so the net balance is (*calculated*)

```text
1.15 BPA + 2.15 ECH + 2.15 NaOH → average chain + 2.15 NaCl + 2.15 H2O
```

**ASSUMED** rounded molar masses in equation order excluding resin are 228.29, 92.52, 40.00, 58.44 and 18.015 g/mol. By difference the mean chain mass is 383.07 g/mol and EEW is 191.54 g/eq (*calculated*). This checks functionality only.

| Reaction boundary | Input kg/t (*calculated*) | Output kg/t (*calculated*) |
| --- | ---: | ---: |
| BPA | 685.33 | |
| ECH consumed | 519.27 | |
| NaOH dry basis | 224.50 | |
| Resin | | 1,000.00 |
| NaCl across cake and aqueous streams | | 327.99 |
| Reaction water | | 101.11 |
| Total | 1,429.10 | 1,429.10 |

Residual (*calculated*, inputs minus outputs) **0.00 kg/t** at displayed precision. At **ASSUMED** 8 mol gross ECH per mol BPA, reactor feed is 2,221.99 kg/t including 1,702.72 kg/t excess (*calculated*). Perfect recovery **ASSUMED** makes fresh makeup equal consumption. Actual makeup must also replace purge, vent and aqueous losses.

For comparison, the example in (4) feeds 21.5 wt% BPA in ECH, or about 9.0 mol ECH per mol BPA (*calculated* as 78.5/21.5 × 228.29/92.52), versus the **ASSUMED** 8. The two caustic charges total 0.89 + 0.58 = 1.47 mol NaOH per phenolic OH. With two OH groups per BPA, this gives about 353 kg dry NaOH/t (*calculated* as 685.33/228.29 × 2 × 1.47 × 40.00), about 129 kg/t above the theoretical 224.50 kg/t.

The reaction balance omits carrier and wash water, catalyst, carbonate and excess caustic. Whole-plant closure, salt partition, purge composition, recovery duty, residence times and measured yield are **OPEN**. Obtain paired EEW, viscosity and chloride tests on finished material before fixing recycle and caustic rates.

## Library overlap

The open inventory already covers liquid epoxy demand. Mapping key `epoxy-resin-liquid` points to `epoxy-resin-liquid-bpa-epichlorohydrin` in [chemicals-organics-b3.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml). It uses pure DGEBA stoichiometry (n = 0) and **ASSUMED** utilities of 1.5 kWh/kg steam heat and 0.15 kWh/kg electricity. The cured epoxy dataset `epoxy-resin-cured` in [polymers.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml) uses 0.88 kg liquid resin per kg cured resin. [Brief #892](892-carbon-fiber-composites.md) cites the same liquid resin estimate for composites.

A validated process entry could replace the screening estimate behind that key while preserving downstream links. It would account for oligomers (mean n = 0.15), staged caustic use, ECH recovery losses and salt and wastewater flows, and replace assumed utilities with calculated separation and finishing duties.

| Existing process | Interface |
| --- | --- |
| `bisphenol-a-1` | [#510](https://github.com/ChemE-as-Code/process-library/issues/510) covers the feed. The open liquid resin estimate already draws finished BPA from this process. |
| `epichlorohydrin-1` | Take fresh ECH after allyl chloride conversion and lime ring closure. Only makeup crosses the gate. |
| `chlor-alkali-1` | Receive membrane-cell caustic solution. Keep electrolysis and chlorine allocation upstream. |
| `epoxidized-soybean-oil-1` | Performic acid epoxidation of oil produces a different material. No shared resin outlet. |

## Sources

1. Dow, [Liquid Epoxy Resins](https://www.nmt.edu/academics/mtls/faculty/mccoy/docs2/chemistry/DowEpoxyResins.pdf), Table 1 and discussion of average repeat count.
2. Westlake, [2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm), Pernis Facility Closure.
3. US EPA, [1994 proposed rule](https://www.govinfo.gov/content/pkg/FR-1994-05-16/html/94-10973.htm), source categories.
4. [US8461286B2](https://patents.google.com/patent/US8461286B2/en), liquid resin separation options, example and Table 1.
5. [US4132718A](https://patents.google.com/patent/US4132718A/en), examples 1–21 and 27.
6. [US4732958A](https://patents.google.com/patent/US4732958A/en), fusion products and storage stability experiments.
7. [US8399692B2](https://patents.google.com/patent/US8399692B2/en), epichlorohydrin manufacturing patent with a general description of the taffy process.
