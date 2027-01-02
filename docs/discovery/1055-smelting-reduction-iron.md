---
stage: design-brief/v1
issue: 1055
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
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
    document: 1055-smelting-reduction-iron.md
    issue: 1055
    author: claude
  sha256: 5480d60e2c15eebb6bb484631d3df658c80d0ce2bbb55fed084d2b6af7d13414
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1 t of liquid hot metal at the plant gate. No plant rate is chosen for
          the case.
      feeds:
        state: present
        evidence: 'Flows per tonne gives three sets: 1,464 kg lump ore and 890 kg coal (C-3000 model),
          1,000 kg coal (Pretoria) and 1,481 kg burden with 250 kg coke (Toranagallu).'
      product_grade_state:
        state: present
        evidence: Product is liquid hot metal with 4.5% C, 0.3% Si, 0.05% S and 0.15% P. Tapping temperature
          is OPEN.
      route:
        state: present
        evidence: Routes selects COREX over FINEX, HIsmelt, HIsarna and Hy4Smelt.
      boundary:
        state: present
        evidence: Process and boundary includes shaft, gasifier, tapping, scrubbing and dust return. Pelletising,
          coke making, air separation and gas use are outside.
      assumptions:
        state: present
        evidence: ASSUMED items include no methane in the Pretoria gas, 0.2% iron loss to slag, 66% Fe
          pellets and 95% Fe metal at Toranagallu.
      comparison:
        state: present
        evidence: Flows per tonne sets plants side by side, such as 500, 566 and 489 Nm³ oxygen. Fit with
          the library compares metal demand with iron-steel-1.
      target:
        state: absent
        evidence: No next work output is named. The text describes where a later entry should end and
          lists missing plant data.
    consistency:
      confirmed: false
      evidence: The selected flows do not agree with each other. The model's 1,464 kg ore misses its own
        iron by 17.6 kg, slag comes out at 365 or 453 kg, and flux is lime or limestone. Recomputed iron,
        carbon (+30.8 or -5.2 kg), CO2 (2,585 and 2,178 kg), 1,442 kg pellets and heating values match
        the text. The iron-steel-1 and asu-1 figures are confirmed.
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: [B] every Pretoria value used (both burdens), the site table,
        the 1998 dismantling and the 0.8 Mt/a Kwinana design; [X] Saldanha idled in January 2020 and Hazira
        off-gas use; [Y] and [P] No. 3 restart, 2 and 1.5 Mt/a, planned closure of No. 2; [E] 6 t/h and
        near 18 h; [A] the 2009 stop; [T] the 1 Mt/a plan; [V] the end-2027 start and the Donawitz pilot.
        [H] Kwinana operation 2005-2008, the Molong start in August 2016 and its output and operating
        days for 2016 to 2018. Not read: [M], [S], [R] (robots rule), [J] (host not reachable), [G] (HTTP
        403), [K] and [D] (abstract pages only), [I] (site reported itself unavailable). No mismatch found.'
    open:
    - Choose one reference case. Fix lump ore or pellets, coke rate and flux identity, because the brief
      forbids combining its three plant sets and selects none of them.
    - Obtain one matched set of burden, coal, flux, slag and gas, or state how the C-3000 iron and flux
      mismatches are to be corrected.
    - 'Sources that could not be read: [M] and its supplement (robots rule), which carry the whole C-3000
      stream set and both balances; [K] (abstract page only), the Toranagallu inputs with 250 kg coke;
      [D] (abstract page only), the 31 and 36 MW design power; [J] (host not reachable), COREX in use
      in 2024-25; [S] and [R] (robots rule), the Luojing, Bayi and HIsmelt status; [G] (HTTP 403), the
      HIsarna pilot; [I] (site reported itself unavailable), the 3 t/h Linz capacity. Needed: readable
      copies, first of [M] and [K].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Electricity split between COREX, gas compression and air separation.
    - Allocation of export gas and slag.
    - Water, dust and sludge data and the safety study for CO-rich gas and molten metal.
---
# Hot metal by smelting reduction (COREX)

**Unreviewed discovery brief for [#1055](https://github.com/ChemE-as-Code/process-library/issues/1055) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Proposed only. No process ID is reserved and no maturity is claimed. Letters in brackets point to the [source register](#source-register). *Calculated* marks our own arithmetic, ASSUMED an estimate and **OPEN** a missing value.

## Product

Select **liquid hot metal for oxygen steelmaking**, tapped from the melter gasifier and weighed at the plant gate. The functional unit is **1 t of liquid hot metal (t HM)**. Cast pig iron would add a casting machine and is left out.

The composition reported for the COREX plant at Iscor's Pretoria works is 4.5% C, 0.3% Si, 0.05% S and 0.15% P by mass [B, Table 10.3, p. 527]. Iron by difference is 95.0% (*calculated*, other elements neglected). A buyer's specification and the tapping temperature are **OPEN**.

## Routes and demonstrated scale

| Route | Site and capacity | Status found | Class |
| --- | --- | --- | --- |
| COREX (reduction shaft and melter gasifier) | Iscor Pretoria, South Africa, 45–53 t/h [B, Table 10.3] | Operating from 1989 [D, p. 10], dismantled in 1998 [B] | Commercial, closed |
| COREX | Toranagallu (Vijayanagar), India, 2 × 0.8 Mt/a, 1997 and 2001 [B, Table 10.4, p. 528] | COREX furnaces named as current coke users in the 2024–25 annual report [J] | Commercial |
| COREX | Saldanha, South Africa, 0.65 Mt/a, 1999 [B, Table 10.4] | The direct reduction plant running on its export gas was idled in January 2020 [X]. Present state of the COREX unit **OPEN** | Commercial, present state open |
| COREX | Hazira, India, 2 × 0.8 Mt/a, 2007 [B, Table 10.4] | Supplied off-gas to direct reduction modules in 2020 [X]. Later status **OPEN** | Commercial |
| COREX C-3000 | Baosteel Luojing, Shanghai, two units of 1.5 Mt/a [B, Table 10.4] | Shut for high fuel use and raw material cost, moved to Bayi Steel, Xinjiang, from 2013. Production resumed in 2015 [S, §1]. A 2026 review lists the modified "Ouye" furnace as commercial [R, §3.2 and Table 1]. Its present capacity is **OPEN** | Commercial |
| FINEX (fluidised beds and melter gasifier) | POSCO Pohang, South Korea, No. 3 at 2 Mt/a, built 2014 [Y]. No. 2 at 1.5 Mt/a [P] | No. 3 restarted in December 2025 after a fire [Y]. Closure of No. 2 planned [P] | Commercial |
| HIsmelt (iron bath, hot blast) | Kwinana, Australia, 0.8 Mt/a design [B, p. 530] | Operated 2005–2008 [H]. Care and maintenance announced in March 2009 [A] | Demonstration, stopped |
| HIsmelt | Shandong Molong, China, design 80 t/h [H]. Above 2,000 t/d, year not stated [R, §3.3] | Started August 2016. About 60,000 t over 80 operating days in 2016, 180,000 t over 150 days in 2017 and 420,000 t over 280 days in 2018. Still running in February 2019 [H]. A 2026 review calls it stable without giving years [R, Table 1], so operating years after February 2019 are **OPEN** | One Chinese industrial unit |
| HIsarna (cyclone and iron bath) | IJmuiden, Netherlands, 8 t/h nominal [G]. Campaign C reached 6 t/h and nearly 18 h of steady running [E] | Trial campaigns from 2011, with runs also reported in 2012 and 2013 [G]. Joint trials also took place in the few years before December 2025 [T]. Exact years, operating days and tonnage of the later campaigns are **OPEN**. No year of continuous production found. Engineering approved for a demonstration plant of about 1 Mt/a at Jamshedpur, India [T] | **Pilot**, larger plant announced |
| HYFOR / Hy4Smelt (hydrogen fluidised beds and electric smelter) | Linz, Austria, 3 t/h of hot metal [I] | Construction began in September 2025. First production due at the end of 2027 [V]. A HYFOR pilot has run at Donawitz since 2021 [V] | **Demonstration under construction** |

FINEX has the largest single unit, but we found no open set of its feeds, gas and slag. HIsarna and Hy4Smelt lack industrial operation. Hy4Smelt, the source named in the issue, replaces coal with hydrogen and electricity and makes no fuel gas for export. It needs its own case if it is ever modelled.

**Select COREX.** Units have run in South Africa, South Korea, India and China, and it has both reported plant data and an openly licensed stream set for the larger design. It is a coal-based process and not a low-carbon choice.

## Process and boundary

Lump ore or pellets and flux descend through a reduction shaft against gas from the melter gasifier. The sponge iron falls into the gasifier, where coal and oxygen supply heat and gas and finish the reduction. Metal and slag are tapped. Raw gas is cooled to about 850 °C and dedusted before the shaft. Top gas and surplus gas are scrubbed and leave as export gas. The process may run at up to 5 bar [B, pp. 526–527].

- **Inside:** charging, reduction shaft, melter gasifier, tapping, hot cyclones, scrubbers, dust return and closed cooling water.
- **Entering:** screened burden, flux, coal, any coke, oxygen, nitrogen, power and make-up water.
- **Leaving:** hot metal, liquid slag, cleaned export gas, sludge, scrubber blowdown and stack emissions.
- **Outside:** mining, pelletising, coke making, air separation, slag granulation, use of export gas and steelmaking.

Oxygen and power cross the boundary as purchased utilities even when made on site. Slag and export gas are reported as physical flows. Their allocation or credit is left to a later library decision.

## Flows per tonne of hot metal

The columns describe **different plants and years**. Do not average or combine them. The first is the reported Pretoria operation on pellets. The second is a published static model based on Baosteel's C-3000 with lump ore [M, §2.1.2 and Figure S2]. The third is plant data from Toranagallu [K, Table 1, p. 660].

| Flow per t HM | Pretoria, pellets [B] | C-3000 model [M] | Toranagallu [K] |
| --- | ---: | ---: | ---: |
| Iron burden, kg | **OPEN** | 1,464 lump ore | 1,340 pellets + 141 ore fines |
| Coal, kg | 1,000 (570 fixed C) | 890 | 691 |
| Coke, kg | **OPEN** | none shown | 250 |
| Oxygen, Nm³ | 500 | 566 at 99.5% O₂ | 363 + 126 = 489 |
| Flux, kg | **OPEN** | 307, labelled lime | **OPEN** |
| Electricity, kWh | **OPEN** | **OPEN** | **OPEN** |
| Slag, kg | 300 | mass not given | **OPEN** |
| Export gas, Nm³ | 1,710 | 1,728 | **OPEN** |
| CO / CO₂ / H₂, vol% | 45 / 32 / 16 | 41.4 / 21.8 / 21.7 | **OPEN** |
| CH₄ in export gas, vol% | not reported, **ASSUMED** 0 | 1.0 [M, Table S14 and Figure S2] | **OPEN** |
| Export gas heating value, GJ | 12.8 (*calculated* at 7.5 MJ/Nm³) | 13.7 (*calculated*) | **OPEN** |

With lump ore, Pretoria reports 1,080 kg coal, 540 Nm³ oxygen, 450 kg slag and 1,750 Nm³ gas. Table 10.3 prints the heating value in MJ/t HM. We read it as MJ/Nm³ because p. 526 gives 7.5 MJ/Nm³ and the listed composition gives 7.41 (*calculated* [C]).

The process is often described as coke-free, yet Toranagallu charges 250 kg/t HM of coke. A design basis must state coke explicitly.

**Electricity, design figure only.** The 3,000 t/d COREX project planned for Utah in 1996 allowed 31 MW for the COREX unit together with export gas compression for a gas turbine, and 36 MW for air separation [D, p. 12]. At 125 t/h these are 248 and 288 kWh/t HM (*calculated*). They cannot fill the table because the compression share is not separated.

## Iron balance

C-3000 model only, kg Fe per t HM, all *calculated* from [M, Tables S9–S12 and S15]:

| Term | Arithmetic | In | Out |
| --- | --- | ---: | ---: |
| Lump ore | 1,464 × 0.635 | 929.6 | |
| Coal ash | 890 × 0.1281 × 0.0362 × 0.6994 | 2.9 | |
| Flux | 307 × 0.001 | 0.3 | |
| Hot metal | 1,000 × 0.9485 | | 948.5 |
| Slag | 948.5 × 0.002 / 0.998 | | 1.9 |
| Total | | 932.8 | 950.4 |

The residual is 932.8 − 950.4 = **−17.6 kg Fe (−1.9% of input)**. The published ore rate is too low for its own assay. Closure needs about 1,492 kg ore. The printed oxides (85.00% Fe₂O₃ and 3.10% FeO) contain only 61.9% Fe against the stated 63.5%, which would widen the gap. Iron lost in dust and sludge is **OPEN** and would add to it.

For Pretoria, 950 kg Fe in metal, an ASSUMED 0.2% loss to slag and ASSUMED 66% Fe pellets give 950 / 0.998 / 0.66 = **1,442 kg pellets** (*calculated* estimate, not plant data). At Toranagallu the 1,481 kg burden must average at least 950 / 1,481 = 64.1% Fe if its metal also holds 95% Fe (ASSUMED).

## Carbon balance and direct CO₂

Molar volume is 22.414 Nm³/kmol and carbon in gas is Nm³ / 22.414 × 12.0107 × (CO + CO₂ + CH₄), with volume fractions. All results are *calculated*, in kg C per t HM.

**Methane.** The C-3000 model prints **1.0 vol% CH₄** [M, Table S14 and Figure S2], and the calculations use it. The Pretoria table does not report methane [B, Table 10.3]. It is **ASSUMED to be 0 vol%** here in the carbon, CO₂ and heating value calculations. The three reported gases sum to 93%, so methane could be part of the unstated 7%.

- Pretoria gas carbon: 1,710 / 22.414 × 12.0107 × (0.45 + 0.32 + 0) = 705.6 kg
- C-3000 gas carbon: 1,728 / 22.414 × 12.0107 × (0.414 + 0.218 + 0.010) = 594.5 kg

| Term | Pretoria, pellets | C-3000 model |
| --- | ---: | ---: |
| Carbon in coal | **OPEN** (570 fixed C, volatile C not given) | 890 × 0.711 = 632.8 |
| Carbon in flux | **OPEN** | 36.0 if carbonate, 0 if burnt lime |
| Carbon in export gas | 705.6 (CH₄ ASSUMED 0) | 594.5 |
| Carbon in hot metal | 45.0 | 43.5 |
| Known carbon out | 750.6 | 638.0 |
| In − out | **OPEN** | **+30.8 (4.6%)** or **−5.2 (−0.8%)** |

- The model labels 307 kg as lime but gives assays for limestone and dolomite with about 43% ignition loss. The two residuals show both readings. The carbon balance is closer for burnt lime, which does not prove that reading. Flux identity is **OPEN**.
- Pretoria would need 750.6 kg C from coal and flux together. If flux carbon were zero, the coal would hold 75% C and its volatile matter 181 kg C. Dust, sludge and slag carbon are **OPEN** and would raise the need.
- Each 1 vol% CH₄ actually present in the Pretoria gas would add 1,710 × 0.01 / 22.414 × 12.0107 = 9.2 kg C to that need.

**Direct CO₂ depends on where the export gas is burnt.** Each fraction gives gas volume / 22.414 × fraction × 44.0095 kg CO₂, since CO, CO₂ and CH₄ each hold one carbon atom:

| kg CO₂ per t HM | Pretoria, pellets | C-3000 model |
| --- | ---: | ---: |
| CO₂ already in the export gas | 1,074 | 740 |
| CO₂ from burning its CO | 1,511 | 1,405 |
| CO₂ from burning its CH₄ | 0 (CH₄ ASSUMED 0) | 34 |
| **Total including export gas combustion** | **2,585** | **2,178** |

The totals **include** complete combustion of all export gas and exclude carbon in the metal, flares and stacks inside the boundary, oxygen, power and upstream supply. Without combustion, the first row still leaves within the gas and is released by the user unless captured. Each 1 vol% CH₄ in the Pretoria gas would add 34 kg CO₂ to its total. The model total moves with its printed gas composition and is no better than its carbon closure.

## Slag, emissions and hazards

The model gives no slag mass. Its iron split and 0.67% FeO imply 365 kg/t HM. Its lime balance implies 453 kg if all flux is limestone (*calculated* from [M, Tables S9–S11, S13 and S15]). Resolve that spread before sizing slag handling.

Pretoria's reported emissions are 39–139 g dust, 26–333 g SO₂ and 21–33 g NOₓ per t HM. Export gas holds 10–70 ppmv H₂S. Most sludge can be recycled to the gasifier or sent to cement works, but the part disposed of is not quantified [B, pp. 526–527]. Water make-up, blowdown quality and slag assays are **OPEN**.

Process safety is **not assessed**. A later study must cover CO-rich gas under pressure, oxygen injection, molten metal and slag near water, lock hoppers, and loss of the export gas user.

## Fit with the library

| Entry | Possible link | What does not match |
| --- | --- | --- |
| [iron-steel-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-steel-1) | Hot metal to its converter. Its metal holds 95.0% Fe, 4.5% C and 0.5% Si | Decision D-001 leaves smelting reduction out. At 848 kg/t steel and 500 t/h it needs 424 t/h, eight Pretoria-size units (*calculated*). It carries no phosphorus. Blast furnace gas heats its stoves and feeds its power plant, so that energy system cannot be reused unchanged |
| [iron-ore-pellets-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-ore-pellets-1) | Pellet burden at 65.47% Fe | A concept for blast furnace pellets without a flowsheet or dataset. Strength, swelling and reducibility limits are open there |
| [coke-oven-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/coke-oven-1) | Coke, if the design uses it | It converts coking coal. Its coal and gas data cannot stand in for the non-coking coal or export gas |
| [asu-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | Oxygen of at least 99.5% purity | It delivers 14,600 Nm³/h at 30 barg. Pretoria needs 53 × 500 = 26,500 Nm³/h, about 1.8 such plants (*calculated*), at far lower pressure |

A later entry should end at hot metal, slag and export gas and link to these processes without copying them.

## Open points

1. One campaign with matching burden, coal and flux assays, coke rate, oxygen, slag, dust, sludge and gas.
2. Total coal carbon and flux at Pretoria. Flux identity, ore rate and slag mass for the C-3000 model. Its coal oxygen is printed as 49.5%, although the assay sums to about 100% only with 4.95%.
3. Metered electricity split between the COREX unit, gas compression and air separation.
4. Water vapour basis of the gas. The model lists 13.6% H₂O. The three gases listed for Pretoria sum to 93%, with the rest, including any methane, unstated.
5. Tapping temperature. The model prints 1,450 K for hot metal (1,177 °C), while `iron-steel-1` uses 1,470 °C.
6. Current output and coke use at Toranagallu, Hazira and Bayi. Molong's operating years after February 2019 and the dates and tonnage of HIsarna's later campaigns.
7. A library decision on export gas and slag allocation.

## Priority recommendation

**Keep P3.** The route is commercially proven and distinct from `iron-steel-1`, but it has few sites, and Baosteel's units were moved after missing their fuel and cost targets. The open data support a boundary and a screening balance, not a closed design basis. Raise the priority if open point 1 is met or if a user needs a coal-based reference beside direct reduction ([#1054](https://github.com/ChemE-as-Code/process-library/issues/1054)).

## Source register

Accessed 29 December 2026. Facts are restated in our own words. No text, table or figure is reproduced.

| ID | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| B | Remus et al., *BAT Reference Document for Iron and Steel Production*, JRC EUR 25521 EN, 2013, [doi:10.2791/97469](https://doi.org/10.2791/97469). Read as a [web archive copy](https://web.archive.org/web/2022id_/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf), §10.2, pp. 526–530 | Pretoria data, sites, process | Reproduction authorised with acknowledgement. Table 10.3 cites 1993–94 literature, so facts only |
| M | Song et al., "Comparison of Energy Consumption and CO₂ Emission for Three Steel Production Routes", *Metals* 2019, 9, 364, [doi:10.3390/met9030364](https://doi.org/10.3390/met9030364), with [supplement](https://www.mdpi.com/2075-4701/9/3/364/s1) | C-3000 model streams and assays | CC BY 4.0 |
| K | Srishilan, Vivek and Shukla, "Operating Line Prediction of COREX Iron-making Process Using RIST Diagram", *ISIJ International* 60 (2020) 656–661, [doi:10.2355/isijinternational.ISIJINT-2019-429](https://doi.org/10.2355/isijinternational.ISIJINT-2019-429) | Toranagallu inputs, comparison only. Data year not stated | CC BY-NC-ND 4.0, individual facts only |
| D | US Department of Energy, *Clean Power from Integrated Coal/Ore Reduction*, report to Congress, October 1996, [doi:10.2172/393352](https://doi.org/10.2172/393352), pp. 10 and 12 | Pretoria start, design power | US federal agency report |
| S | Shi et al., "Research on the Preparation of Sinter for COREX Reduction Process", *Minerals* 2022, 12, 207, [doi:10.3390/min12020207](https://doi.org/10.3390/min12020207), §1 | Luojing and Bayi history | CC BY 4.0 |
| R | Liu et al., "Research Progress on Low-Carbon Ironmaking Technologies for China's Iron and Steel Industry", *Materials* 2026, 19, 3163, [doi:10.3390/ma19153163](https://doi.org/10.3390/ma19153163), §§3.2–3.3, Table 1 | Ouye and HIsmelt status | CC BY 4.0 |
| J | [JSW Steel, annual report 2024–25](https://www.msei.in/SX-Content/Listing/Annual-Reports/2025/JSWSTEEL-2025.pdf), PDF p. 377 | COREX still in use | No open licence found, facts only |
| X | [Midrex, 2020 operations summary](https://www.midrex.com/tech-article/midrex-direct-reduction-plants-2020-operations-summary/), read as a web archive copy | Saldanha and Hazira | No open licence found, facts only |
| Y | [Yieh Corp, 16 December 2025](https://www.yieh.com/en/News/poscos-no-3-finex-plant-in-pohang-resumes-operations/158321) | FINEX No. 3 | Trade news, facts only |
| P | [MEsteel, 18 December 2025](https://mesteel.com/news/posco-advances-hydrogen-steelmaking-plans-at-pohang-steelworks) | FINEX No. 2 | Trade news, facts only |
| G | [Global Energy Monitor, HIsarna process](https://www.gem.wiki/HIsarna_process), 2024 archive copy | Pilot capacity and first campaigns | Secondary source, facts only |
| E | European Commission, [*Hisarna experimental campaigns B and C*](https://op.europa.eu/en/publication-detail/-/publication/2a1c611b-97f6-11e5-983e-01aa75ed71a1), final report, 2015. Only the publication page's abstract was read | Pilot rate and run length | CC BY 4.0 under the Commission legal notice, facts only |
| H | Goodman, "Operation of the First HIsmelt Plant in China", AISTech 2019, doi:10.33313/377/063, read as an [archived author copy](https://web.archive.org/web/2024id_/https://www.researchgate.net/publication/333063447_Operation_of_the_First_HIsmelt_Plant_in_China). The author is a consultant (Smelt Tech Consulting) writing with the plant owner's permission | HIsmelt operating years and output | No open licence found, facts only |
| A | [AIST, 27 March 2009](https://www.aist.org/partners-place-hismelt-plant-on-12-month-maintenance-plan-(1)) | Kwinana stop | Trade news, facts only |
| T | [Tata Steel board statement, December 2025](https://www.tatasteel.com/newsroom/press-releases/india/2025/tata-steel-board-affirms-the-long-term-strategy-for-growth-in-india/), item 6 | HIsarna plan | No open licence found, facts only |
| I | [INCITE, HYFOR / HY4SMELT](https://innovation-centre-for-industrial-transformation.ec.europa.eu/innovative-techniques/hydrogen-based-ultra-fine-ore-reduction-combined-continuous-powered-electric), 2025 archive copy | Hy4Smelt capacity | CC BY 4.0 under the Commission legal notice |
| V | [voestalpine, 25 September 2025](https://www.voestalpine.com/group/en/media/press-releases/2025-07-29-voestalpine-hy4smelt-construction-on-Austrias-largest-climate-action-research-project-starts-at-the-voestalpine-site-in-Linz/) | Hy4Smelt schedule, HYFOR pilot | No open licence found, facts only |
| C | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), gas formation enthalpies (Active Thermochemical Tables, `ATCT_G`) and atomic masses | Heating values, element balances | MIT |

**Set aside.** The COREX sheets in the US DOE *Ironmaking Process Alternatives Screening Study* (2000), [Appendix C-12](https://www.energy.gov/sites/default/files/2013/11/f4/appendix_c.pdf), give 0.014 t oxygen per t HM and two different iron contents for the slag (3.61% and 32.41%). No value is taken from them. The Ullmann chapters named in the issue were not opened.
