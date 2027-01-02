---
stage: design-brief/v1
issue: 1029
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
  target: present
acceptance:
  brief:
    document: 1029-high-performance-fibres.md
    issue: 1029
    author: claude
  sha256: fd0885fef91ee674800a88fcdb8f1aa276655c1f73383045ed5e5bbc8be39359
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of yarn on bobbins at 4.5% water. A 10,000 t/a plant is used only
          as an illustration.
      feeds:
        state: present
        evidence: Boundary and feed takes dry PPTA powder (inherent viscosity 5.6, 0.20% NMP), oleum with
          30% free SO3, caustic, peroxide and finish. Whole process quantifies them.
      product_grade_state:
        state: present
        evidence: Product is untwisted para-aramid filament yarn, 1,667 dtex, 1,000 filaments, 2,050 mN/tex,
          94.5% polymer and 1.0% finish.
      route:
        state: present
        evidence: Dry-jet wet spinning from sulfuric acid with three evaporation steps and oleum make-up
          is the reference. Gel-spun polyethylene is second.
      boundary:
        state: present
        evidence: Boundary starts at purchased polymer and ends at bobbins with acid recovery inside.
          Polymerisation, pulp and biological sulfate treatment are outside.
      assumptions:
        state: present
        evidence: Inputs we chose lists 30 kg waste yarn, 12% wash acid, 96% recycled acid and the upper
          estimate of 58.6 kg acid neutralised.
      comparison:
        state: present
        evidence: Energy sets a calculated 6.6 kg steam per kg yarn beside 6.8 from the 2019 Emmen site
          use at permitted capacity.
      target:
        state: present
        evidence: Next deliverable is a process folder for spinning and acid recovery with a rigorous
          evaporation model.
    consistency:
      confirmed: true
      evidence: Recomputed polymer (976.95 kg), dope acid (4,058.9), oleum (1,510.2), surplus acid (1,618.3),
        totals of 15,479.7 kg, sulfur (527.0 kg each way), caustic (47.8 kg), evaporation (33.3 t of acid)
        and steam (6.6 kg/kg). All agree. The library confirms 98.5% acid from sulfuric-acid-1 and an
        oleum entry at 32% free SO3.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] 40,000 and 4,200 t/a, oleum limits, acid strengths, 2019 energy including
        the steam figure as printed, sulfate and ethanol limits, NMP content; [2] 19.4% dope in 100.1%
        acid, spinning conditions and the Example XI yarn row; [3] yarn classes and moisture; [4] the
        acid recovery stages, oleum and surplus; [5] decalin ratio and recycle; [7] 258 t of sulfate in
        2019; [11] 20% dope and 0.8% caustic; [12] steam at 160 °C; [14] 8.7 kg CO2e; and the capacities
        in [6], [8]-[10], [13], [16]-[21] and [23]-[27]. [22] supports commercial production. Patents
        [2], [4], [5], [11] and [12] were read from page images at the cited passages. Unreachable: [15],
        excluded by robots.txt.'
    open:
    - 'Source not read: [15] Directive 2009/161/EU (robots.txt), which carries the workplace limits for
      sulfuric acid mist, NMP and hydrogen sulfide. No balance or scope figure depends on it. Needed:
      a reader who confirms the three limits in the annex.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - The brief puts the PPTA polymer entry first. Its specification is defined well enough here for a
      purchased feed, so the upstream dataset can follow in its own work.
    - Fate and credit of the 1.6 t of surplus acid must be decided before any footprint.
    - Metered yarn output, electricity by step, finish recipe and hazard review.
---
# High-performance fibres: para-aramid filament yarn from sulfuric acid

[Issue #1029](https://github.com/ChemE-as-Code/process-library/issues/1029) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model para-aramid (PPTA) filament yarn, 1,670 dtex, spun from bought polymer.** One tonne of yarn
takes about **977 kg of polymer**, which is dissolved in **4.1 t of sulfuric acid** (*calculated*
[below](#polymer-and-acid)).

**The acid loop is not closed, and that is the main finding.** Almost all the acid is recovered, but only as 96% acid.
Spinning needs about 100% acid, and oleum is added to get there [4, 2:6–12]. We calculate **1.5 t of oleum in and 1.6
t of surplus 96% acid out per tonne of yarn**. How that surplus is credited will strongly affect any footprint.

**Energy is known for one whole site, not for one tonne of yarn.** The site's 2019 use is public, but its 2019 output is
not [1, p. 64]. It works out at 2.3 kWh of electricity and 6.8 kg of steam per kg (*calculated*) if the site ran at its
permitted capacity, and more if it did not.

Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line, other
documents by PDF page, and web articles by paragraph of the article text (¶). **ASSUMED** marks our own choices,
*calculated* marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric; where a source
writes "tons" without saying which, we take metric tonnes (**ASSUMED**). Molar masses are standard atomic-weight sums.
PPTA is poly(p-phenylene terephthalamide).

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Yarn | Untwisted para-aramid filament yarn, standard modulus | Commercial class [3, p. 9] |
| Linear density | 1,667 dtex (1,500 denier), 1,000 filaments | [2, Table III, Example XI, Tray F, cols. 11–12]. Commercial yarns start at 400 dtex [3, p. 9] |
| Tenacity | 2,050 mN/tex | *Calculated* from 23.2 g/denier [2, same row]. The commercial class spans 1,650–2,250 mN/tex [3, p. 9] |
| Elongation at break | 3.8% | [2, same row]. Commercial class 3–5% [3, p. 9] |
| Water | 4.5% | The moisture at which the patent states linear density [2, 4:48–50]. Commercial grades hold 2–7% [3, p. 15] |
| Finish | 1.0% | **ASSUMED**. The plant applies a finish that contains alcohols [1, p. 37]. Recipe and amount are **OPEN** |
| Polymer | 94.5% | *Calculated* by difference. Sulfur and sodium left in the yarn are neglected (**ASSUMED**) |
| **Functional unit** | **1,000 kg of yarn on bobbins at the plant gate, at 4.5% water** | Bobbin not included |

## Which fibre, and why

| | **Para-aramid yarn** | Gel-spun polyethylene yarn |
| --- | --- | --- |
| Capacity reported as existing | 15,310 t/a at Kolon, South Korea, on completion of its expansion in December 2023 [8, ¶2]. The new lines were still in test runs [8, ¶3] | 2,400 t/a at Nippon Dyneema, Japan, before its 2011 expansion: *calculated* as 3,200 − 800 [17, p. 1] |
| Capacity permitted or planned | 40,000 t/a of yarn requested in the permit for one site [1, p. 34]. How much is built is **OPEN** | 3,200 t/a at Nippon Dyneema, planned from December 2011 [17, p. 1] |
| Solvent per kg of polymer | 4.2 kg of sulfuric acid, *calculated* from [2, 6:37–40] | 9.0 kg of decalin, *calculated* from 1,112 and 123 kg/h [5, 9:10–13] |
| Solvent recovery | Three evaporation steps, then oleum [4, 2:29–43] | Condensed from nitrogen, over 99% recycled [5, 10:26–27] |
| Plant energy | Site totals for 2019 [1, p. 64] | **OPEN** |
| Effluent data | Site permit [1, pp. 47–53] and yearly report [7, p. 56] | **OPEN** |
| Polymer in the library | Missing | Missing. `polyethylene-1` makes ordinary high-density polyethylene |
| Decision | **Reference** | Second choice |

**Why para-aramid.** A patent and a public permit describe the same process: the permit lists evaporators for 20, 78 and
96% acid [1, p. 38], and the patent concentrates the acid to 20–25%, 78% and 96% [4, 2:37–43]. No polyethylene plant we
found is documented like this. That process has a good patent flowsheet and deserves its own brief once plant energy is
found.

### Polyethylene fibre: what existed and what was planned

| Producer and site | Existing when reported | Planned expansion |
| --- | --- | --- |
| DSM, Heerlen, the Netherlands | 1,500 t/a in February 2001 [16, ¶4] | 2,600 t/a with a fourth line [16, ¶4]; then 3,200 t/a by the end of 2002 with a fifth line of 600 t/a [6, ¶1 and ¶4] |
| DSM, Greenville, USA | 600–750 t/a, first yarn line, opened in May 2004 [18, ¶1] | One more unit, the company's tenth fibre line, announced in September 2006 [27, ¶1]; its size is **OPEN** |
| Nippon Dyneema, Tsuruga, Japan | 2,400 t/a in January 2011, *calculated* [17, p. 1] | 800 t/a more from December 2011, for 3,200 t/a in total [17, p. 1] |

We found no confirmation that the Heerlen and Tsuruga expansions reached the planned figures, so they are **not**
counted as demonstrated. Current capacity and output are **OPEN**. The two totals of 3,200 t/a belong to different
companies.

### Other fibres in this topic

| Fibre | Demonstrated scale | Planned, or not confirmed | Where it belongs |
| --- | --- | --- | --- |
| Meta-aramid | About 20,000 t/a at DuPont and 7,000 t/a at Tayho, trade press, April 2019 [9, ¶4] | 12,000 t/a at Tayho [9, ¶4] | [#1353](https://github.com/ChemE-as-Code/process-library/issues/1353) |
| Copolyaramid | About 1,400 t/a at Teijin, Matsuyama, Japan, in June 2001: *calculated* as 2,000 − 600 [19, ¶4] | 2,000 t/a by November 2001 [19, ¶4]. Later capacity **OPEN** | [#1353](https://github.com/ChemE-as-Code/process-library/issues/1353) |
| Polyamide-imide | About 1,500 t/a at Kermel, Colmar, France, in 2005 [20, p. 4] | Later capacity **OPEN** | **No issue found** |
| Polyimide | 2,000 t/a stated by Aoshen, China, in an undated company profile [21, introduction] | Evonik's plant in Austria is commercial [22, ¶1]; its tonnage is **OPEN** | [#1216](https://github.com/ChemE-as-Code/process-library/issues/1216) |
| Polybenzimidazole (PBI) | **OPEN**. The Rock Hill plant, USA, has run since 1983, but its tonnage is not given [23, ¶1] | 50% more capacity, announced in November 2008 [23, ¶1] | **No issue found** |
| Polyoxadiazole | 500 t/a at SvetlogorskKhimvolokno, Belarus, in March 2016 [24, ¶1] | None found | **No issue found** |
| Polybenzoxazole (PBO) | 380 t/a at Chengdu Xinchen, China, started at the end of 2018, trade press; 200 t/a at Toyobo, Japan, in October 1998 [25, ¶1 and ¶2] | 1,000 t/a at Toyobo by 2008 [25, ¶3]. Not confirmed | **No issue found** |
| Liquid-crystalline polyester | 1,000 t/a at Kuraray, Saijo, Japan, since November 2007 [10, ¶1] | None found | [#1512](https://github.com/ChemE-as-Code/process-library/issues/1512) |
| PEEK, melt-spun | **OPEN**. We found polymer capacity only | **OPEN** | [#1139](https://github.com/ChemE-as-Code/process-library/issues/1139) |
| PPS, melt-spun | **OPEN**. We found polymer capacity only | **OPEN** | [#1151](https://github.com/ChemE-as-Code/process-library/issues/1151) |
| Cross-linked phenolic | **OPEN** | **OPEN** | **No issue found** |
| Cross-linked melamine | **OPEN**. Start-up not confirmed | About 1,360 t/a at BASF, Enka, USA, planned for early 1996: *calculated* from 3 million lb [26, ¶2] | **No issue found** |
| Carbon fibre and its composites | Not covered here | – | [#990](https://github.com/ChemE-as-Code/process-library/issues/990) and the [composites brief, #892](892-carbon-fiber-composites.md) |
| PTFE, glass, ceramic and metal fibres | Not covered here | – | Briefs [#986](986-ptfe-fibre.md), [#987](987-glass-fibre.md), [#988](988-ceramic-fibre.md), [#989](989-metal-fibres.md) |

**Demonstrated** here means that a source reports the capacity as existing. It is not output, which is **OPEN** for
every fibre above. Most figures are old, and the producers' own statements are unaudited.

## Boundary and feed

**Polymerisation is outside the boundary.** The reference producer makes its polymer at Delfzijl and spins it at Emmen
[7, p. 26; 1, p. 27], so polymer crosses a real plant gate.

**In:** PPTA powder, oleum, caustic soda, hydrogen peroxide, finish, water, electricity, steam and natural gas.
**Out:** yarn, waste yarn, surplus sulfuric acid, sulfate effluent and moist air.
**Outside:** polymer and monomers, twisting, pulp, staple fibre, bobbins and the biological sulfate treatment. The
treatment is on the same site, so its ethanol demand is given [below](#effluent-treatment).

**The polymer is a gap in the library.** No process or open data set for PPTA was found. It belongs to
[#1353](https://github.com/ChemE-as-Code/process-library/issues/1353), with its diamine under
[#1505](https://github.com/ChemE-as-Code/process-library/issues/1505). What a spinner needs to know:

- Inherent viscosity of 5.6 for the reference yarn [2, Table III, cols. 11–12], and at least 4.0 [2, 1:56–57].
- It carries 0.20% of N-methyl-2-pyrrolidone (NMP) on average and 0.5% at most [1, p. 42].
- Its water content is **OPEN**. We take it as dry (**ASSUMED**), and test 0.5% below.

## Process chain

| Step | What happens | Reference value |
| --- | --- | --- |
| Polymer handling | Air blows the powder into silos; filters catch dust [1, p. 36] | Air flow **OPEN** |
| Acid make-up | 96% acid and oleum are mixed to about 100% [4, 2:6–7] | Oleum with 30% free SO₃ (**ASSUMED**), the permit's maximum [1, p. 15] |
| Dope | Polymer dissolves in the acid | 19.4% polymer in 100.1% acid [2, 6:37–40] |
| Spinning | Dope passes through a spinneret and an air gap | 70–80 °C [2, 6:43], 6.35 mm gap and 686 m/min [2, Table III, Example XI, cols. 11–12] |
| Coagulation | Cold, dilute acid sets the filaments | 0–5 °C, 0–4% acid [2, 6:46–48]. 102 kg of liquid per kg of polymer [2, Table III, Example XI, cols. 11–12] |
| Washing | Water removes the acid, preferably in counter-current [4, 2:2–3] | Leaves at 10–15% acid [4, 1:15–17] |
| Neutralising | Caustic soda removes the last acid, then a second wash follows [1, p. 37] | 0.8% caustic soda in a related patent [11, 8:36–38] |
| Drying, finish | Steam-heated rolls dry the yarn | Saturated steam at 160 °C [12, 5:46–47] |
| Winding | Yarn on bobbins | 6.9 kg/h per thread line (*calculated* below) |
| Acid recovery 1 | Vapour recompression, 10–15% to 20–25% acid | [4, 2:42–45] |
| Acid recovery 2 | Triple-effect evaporator to 55–65%, then one stage to 78% | [4, 2:58–62] |
| Acid recovery 3 | 78% to about 85%, then to 96%. Peroxide destroys organics | [4, 3:7–26] |

Thread line output is 1,500 g / 9,000 m × 686 m/min = 114 g/min [2, Table III, Example XI]. At 8,000 h/a (**ASSUMED**)
that is 55 t/a. An illustrative plant of 10,000 t/a (**ASSUMED**, not a real or proposed plant) would run about 180
lines (*calculated*).

**The coagulation liquid must be recirculated.** About 100 kg per kg of polymer passes the bath
[2, Table III, Example XI, cols. 11–12], but the wash acid leaving
the process is only about 33 kg per kg of yarn (*calculated* below).

## Material balance

All values are *calculated* per 1,000 kg of yarn, from unrounded numbers.

### Inputs we chose

| Item | Value | Basis |
| --- | ---: | --- |
| Waste yarn | 30 kg | **ASSUMED**, taken as dry polymer. The producer reports waste only for all its sites together [7, p. 55] |
| Dope solvent | 100% acid | Rounded (**ASSUMED**) from 100.1% [2, 6:39–40] |
| Wash acid | 12% | Chosen (**ASSUMED**) from the 10–15% range [4, 1:15–17]; also the feed in [4, Fig. 2] |
| Recycled and surplus acid | 96% | Preferred value [4, 2:7–12], taken for both streams (**ASSUMED**). The plant ships surplus acid at 78% and 96% [1, p. 36] |
| Acid lost to neutralising | 58.6 kg | From permit limits, see below. **An upper estimate** |
| Water on yarn entering the dryer | 1 kg per kg of fibre | **ASSUMED** |
| Sulfate effluent | 11.9 t | 60 m³/h [1, p. 52] × 8,760 h / 44,200 t, at 1 t/m³ (**ASSUMED**). Upper estimate |

The divisor of 44,200 t/a is the permitted 40,000 t of yarn plus 4,200 t of sliver from the site's second spinning
process [1, p. 34]. Both send acid effluent to the same treatment [1, pp. 47–48].

### Polymer and acid

1. Polymer in yarn: 1,000 − 45 − 10 = **945 kg**. With 30 kg of waste and 0.2% NMP [1, p. 42]:
   975 / 0.998 = **976.95 kg** of feed.
2. Acid in the dope: 976.95 × 80.6 / 19.4 = **4,058.9 kg**, from the 19.4% dope [2, 6:37–40].
3. Acid to recovery: 4,058.9 − 58.6 = **4,000.3 kg**, or 98.6% of the acid used.
4. The 96% acid brings water: 0.04 kg/kg. SO₃ needed to bind it: 0.04 × 80.06 / 18.015 = 0.1778 kg/kg.
   At 30% free SO₃ that is 0.5925 kg of oleum per kg of 96% acid.
5. 96% acid reused: 4,058.9 / 1.5925 = **2,548.7 kg**. Oleum: 4,058.9 − 2,548.7 = **1,510.2 kg**.
6. Surplus: (4,000.3 − 0.96 × 2,548.7) / 0.96 = **1,618.3 kg** of 96% acid, holding 1,553.6 kg of H₂SO₄.

**Why there must be a surplus.** Oleum brings acid as well as SO₃, so the loop gains acid on every pass. The patent says
so [4, 2:7–12], and the permit describes the surplus leaving in the emptied oleum trucks [1, p. 36].

### Neutralisation

The acid that reaches the caustic bath is not published. We estimate it from what the effluent treatment may handle:

1. Ethanol feeds the sulfate-reducing bacteria. The permit allows 1,500 m³/a of 60% ethanol [1, p. 17]. Read as volume
   percent, with 0.789 kg/L (**ASSUMED**), that is 710 t/a, or 16.1 kg/t.
2. Full use of ethanol reduces 1.5 mol of sulfate per mol: 12 electrons against 8. That gives 50.3 kg of sulfate per tonne.
3. Sulfate still discharged: the 36 kg/h limit [1, p. 53] × 8,760 h / 44,200 t = 7.1 kg/t.
4. Total 57.4 kg of sulfate, or **58.6 kg of H₂SO₄**. It needs **47.8 kg of NaOH** and gives 84.8 kg of Na₂SO₄.

Bacterial growth uses some ethanol and the plant stays below its limits, so the real figure is probably lower. Some
caustic may also be neutralised with carbon dioxide [1, p. 50]; its amount is **OPEN**.

### Whole process

| Inputs | kg | Outputs | kg |
| --- | ---: | --- | ---: |
| PPTA polymer, with 1.95 kg of NMP | 977.0 | **Yarn** | **1,000.0** |
| Oleum, 30% free SO₃ | 1,510.2 | Waste yarn, dry | 30.0 |
| Caustic soda, 25% solution | 191.2 | **Surplus sulfuric acid, 96%** | **1,618.3** |
| Hydrogen peroxide, 50% solution | 16.1 | Sulfate effluent, with 84.8 kg of Na₂SO₄ | 11,891.4 |
| Finish | 10.0 | Water evaporated from the yarn | 930.0 |
| Fresh water | 12,775.3 | Oxidation products of NMP | 10.0 |
| **Total** | **15,479.7** | **Total** | **15,479.7** |

**The residual is zero because fresh water is found by difference.** Sulfur is a partial check: 527.0 kg enters in the
oleum, and 527.0 kg leaves in surplus acid and sulfate.

- Peroxide is the minimum to oxidise all the NMP: 12 mol H₂O₂ per mol, 8.0 kg as pure peroxide (*calculated*, with
  nitrogen left as ammonia). The real dose is **OPEN**.
- Acid strengths of 25% for caustic and 50% for peroxide follow the plant's tanks [1, p. 15].
- Finish losses, cooling water, air and acid vapour are left out.

**Water recycled inside the plant: 29.2 t.** The evaporators turn 33.3 t of 12% acid into 4.2 t of 96% acid. The
condensate returns as wash water [4, 2:23–25].

### Checks

**Surplus acid: plausible, at the top of the range.** At 44,200 t/a our balance gives 71,500 t/a of surplus. The
permit allows at most six trucks a day [1, p. 36], or 2,190 over 365 days (**ASSUMED**), so each would carry 33 t
(*calculated*). That is a heavy load. The plant probably makes less yarn than permitted, uses less oleum per tonne, or
both.

**Sulfate in the effluent: plausible.** The balance gives 4.8 g/L before treatment, against 0.35 g/L after it
[1, p. 52].

**Discharge: below the limit.** Emmen reported 258 t of sulfate to water in 2019 [7, p. 56]. The limit used above,
36 kg/h [1, p. 53], equals 315 t/a (*calculated*).

### Sensitivity

Every changed input below is **ASSUMED**. The last column says what guided the choice. Results are *calculated*.

| Changed input (**ASSUMED**) | Polymer, kg | Oleum, kg | Surplus acid, kg | Guide for the input |
| --- | ---: | ---: | ---: | --- |
| **None: reference** | **977** | **1,510** | **1,618** | Inputs above |
| No waste yarn | 947 | 1,464 | 1,567 | Lower limit |
| 100 kg of waste yarn | 1,047 | 1,619 | 1,739 | Our own high case |
| Oleum with 20% free SO₃ | 977 | 1,910 | 2,018 | Below the permit's 30% maximum [1, p. 15] |
| Dope with 20% polymer | 977 | 1,454 | 1,556 | Used for a related copolymer [11, 9:29–30] |
| Polymer with 0.5% water | 977 (dry) | 1,554 | 1,667 | Our own test value |
| 10 kg of acid neutralised instead of 58.6 | 977 | 1,510 | 1,669 | Our own low case |
| Surplus shipped at 78% | 977 | 1,510 | 1,992 | The plant ships both strengths [1, p. 36] |

**Oleum strength matters most.** It decides how much acid circulates through the supplier rather than through the plant.

## Energy

### What the site used

The permit gives use for the whole Emmen site in 2019 [1, p. 64]. Its steam figure is printed as "300.00 ton"; we read
it as 300,000 t (**ASSUMED**), because 300 t would not dry the yarn.

| Carrier | Site, 2019 [1, p. 64] | Per kg at 44,200 t/a | Per kg at 23,000 t/a |
| --- | ---: | ---: | ---: |
| Electricity | 100,000 MWh | 2.3 kWh | 4.3 kWh |
| Steam, 3 and 30 bar | 300,000 t | 6.8 kg | 13 kg |
| Natural gas | 2.5 million Nm³ | 0.057 Nm³ | 0.11 Nm³ |

The per-kg columns are *calculated*. The permit lists the 100,000 MWh without naming the carrier; we read it as
electricity (**ASSUMED**). The lower divisor is a rounded capacity announced in April 2005 for the second half of 2006
[13, ¶2 and ¶3]. Using it for 2019 is our illustration (**ASSUMED**).

**Do not use these as yarn data yet.** Three things are mixed in:

- **Output in 2019 is OPEN.** The permitted capacity dates from 2022 [1, p. 34], so the first column is a lower bound.
- **The site also makes** sliver, pulp, staple fibre and polyethylene tape [1, p. 34], and treats its own effluent.
- **Steam appears to come from the industrial park**, which takes condensate back [1, p. 48]. How it is raised is
  **OPEN**.

### Does the process explain the steam?

| Step, acid strengths from [4, 2:42–62 and 3:7–26] | Water evaporated, kg per kg of yarn | Steam, kg per kg of yarn |
| --- | ---: | ---: |
| 12% to 22.5% acid, vapour recompression | 15.6 | None: runs on electricity |
| 22.5% to 60%, three effects | 11.1 | 3.7 |
| 60% to 78%, one stage | 1.5 | 1.5 |
| 78% to 85%, steam heated | 0.4 | 0.4 |
| 85% to 96%, fired heater | 0.5 | None: natural gas |
| Drying the yarn | 0.9 | 0.9 |
| **Total** | **30.1** | **6.6** |

This is our own estimate, *calculated* from the acid balance. Midpoints of the patent's ranges, 22.5% and 60%, are
**ASSUMED**. That a fired heater drives the last step is read from the plant's two furnaces [1, p. 38]. The estimate
takes 1 kg of steam per kg of water in each single stage and a third of that in three effects (**ASSUMED**). It leaves
out preheating, heat losses and the extra heat needed to separate water from strong acid, so it is **low**.

**Result: 6.6 kg/kg agrees with the site's lower bound of 6.8 kg/kg.** It supports reading the permit figure as
300,000 t. It also shows where the heat goes: 5.7 of the 6.6 kg, or 86%, is acid recovery, not spinning. The match
does not prove the yarn value, since other products use steam as well.

**Electricity by step is OPEN.** Vapour recompression, chilling the coagulation bath to 0–5 °C, pumping and air handling
are the likely large users.

**Footprint, for comparison only.** The producer declares 8.7 kg CO₂e per kg of average yarn, from cradle to factory
gate and with polymer included [14, p. 1]. It gives no split, so it cannot check the energy above.

## Effluent treatment

Neutral sulfate water goes to a two-step biological plant that turns sulfate into sulfur [1, p. 50]. At the limits used
above it would take 16.1 kg of ethanol and could yield up to 16.8 kg of sulfur per tonne of yarn (*calculated*). The
sulfur's outlet is **OPEN**. Residual sulfate passes through the downstream water treatment unchanged [1, p. 52].

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| PPTA polymer | **Missing**, see [#1353](https://github.com/ChemE-as-Code/process-library/issues/1353) |
| `sulfuric-acid-1` | Makes 98.5% acid ([process.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sulfuric-acid-1/process.yaml), title), **not oleum**. Could supply the acid part of the oleum |
| Oleum | The open entry `oleum-32-from-so3-and-sulfuric-acid` in `lci/open/chemicals-feeds-c2.yaml` has 32% free SO₃, close to our 30%. A plant that makes oleum is **missing** |
| `chlor-alkali-1`, `hydrogen-peroxide-1` | Caustic soda and peroxide |
| `ethanol-1` or `bioethanol-1` | Ethanol for sulfate removal |
| `demineralised-water-1` | Wash water, if that quality is needed. The required quality is **OPEN** |
| `n-methyl-2-pyrrolidone-1` | Solvent of the polymer step, upstream of this boundary |
| `ethylene-1`, `polyethylene-1` | Relevant only to the polyethylene fibre variant |

**Surplus acid needs a decision before any footprint.** It can be a co-product, or it can go back to the oleum maker in
exchange for fresh oleum. The second option looks natural, because the same trucks carry both, but we found no source
that says what happens to it. Follow the [system model](../system-model.md).

## Hazards and emissions

- **Hot, strong acid and oleum.** The permit allows up to 323 t of oleum on site [1, p. 15]. Oleum releases SO₃ fume,
  which is scrubbed with 100% acid [1, p. 36]. The site falls under the Dutch major-accident rules, lower tier
  [1, p. 27].
- **Acid mist.** The EU limit at work is 0.05 mg/m³ over eight hours for the thoracic fraction
  [15, entry 7664-93-9 and note i]. Workplace levels
  are **OPEN**. In stack gas, the truck-loading scrubber exceeded the 3 mg/Nm³ limit for sulfuric acid [1, p. 36].
- **Incompatible chemicals.** Acid, caustic soda and peroxide are stored on one site and react with heat if mixed
  [1, p. 63].
- **NMP.** It arrives with the polymer and is listed as a substance of very high concern [1, p. 42]. The EU limit at
  work is 40 mg/m³ over eight hours [15, entry 872-50-4].
- **Hydrogen sulfide** forms in the sulfate treatment and is scrubbed [1, p. 39]. The EU limit at work is 7 mg/m³ over
  eight hours [15, entry 7783-06-4].
- **Sulfate in water.** The operator of the shared treatment plant cannot reach a target of 100 mg/L by itself, and the
  permit orders a study to cut the load [1, p. 53].
- **Respirable fibre dust** from cutting and pulping, and fast rolls and winders, are **not assessed**.
- **Decalin**, in the polyethylene variant, is flammable. The patent keeps its vapour below 0.7 vol% in nitrogen
  [5, 9:30–34].

## Open points

1. Yarn output at Emmen in 2019, or energy per tonne from the plant's energy audit.
2. Oleum strength in use, and tonnes of oleum bought and surplus acid shipped per tonne of yarn.
3. What happens to the surplus acid.
4. Acid carried into the caustic bath, and caustic soda used.
5. Waste yarn from spinning alone, and its outlet.
6. Water on the yarn before drying, and the finish recipe and amount.
7. Electricity for vapour recompression and chilling.
8. A PPTA polymer data set, including water content.
9. Whether the final permit changed any value of the draft we read, and how much of the 40,000 t/a is built.
10. Present capacity of the polyethylene fibre plants, and the scales marked **OPEN** in the fibre table.

**Next deliverable.** Settle the polymer in [#1353](https://github.com/ChemE-as-Code/process-library/issues/1353) first.
Then start one process folder for spinning and acid recovery, with a rigorous acid evaporation model in place of the
steam estimate above.

**Priority: keep P3.** The route is commercial and its acid balance can be modelled now. The missing polymer and the
undecided surplus acid would leave a footprint without a firm basis.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Province of Drenthe, [draft environmental permit for Teijin Aramid BV, Emmen](https://repository.officiele-overheidspublicaties.nl/Bijlagen/TerInzageLegging/2022/til-2022-3628/1/bijlage/ONTWERPBESLUIT_revisievergunning_Eerste_Bokslootweg_17_te_Emmen.pdf), Z2021-004332, 11 August 2022, in Dutch. **A draft decision** | Capacity, plant steps, energy, effluent, hazards | Dutch government publication, facts only |
| 2 | DuPont, [US 4,340,559](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4340559), spinning process for aromatic polyamide filaments, 1982 | Dope, spinning, yarn | US patent text, typically free of copyright (USPTO) |
| 3 | Teijin Aramid, [Twaron product brochure](https://www.teijinaramid.com/en/brochure/products/Twaron%C2%AE%20product%20brochure) | Commercial yarn classes, moisture | Company copyright, facts only |
| 4 | [US 8,273,134 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8273134), Method for spinning and washing aramid fiber and recovering sulfuric acid, 25 September 2012 | Acid recovery | US patent text, typically free of copyright (USPTO) |
| 5 | [US RE41,268 E](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/RE41268), Solution spinning of UHMW poly(alpha-olefin) with recovery and recycling of volatile spinning solvent. Example 1 | Polyethylene variant | US patent text, typically free of copyright (USPTO) |
| 6 | [DSM to build fifth Dyneema yarn production line](https://www.chemeurope.com/en/news/6033/dsm-to-build-fifth-dyneema-yarn-production-line.html), chemeurope.com, 21 November 2001 | Polyethylene fibre scale | Publisher copyright, facts only |
| 7 | Teijin Aramid, [Sustainability Report 2020](https://www.teijinaramid.com/sites/default/files/2023-07/Sustainability-Report-2020-Teijin%20Aramid.pdf) | Sites, waste, sulfate | Company copyright, facts only |
| 8 | Kolon, [news release](https://www.kolon.com/en/media/newsDtl?detailsKey=8180), 20 December 2023 | Para-aramid scale | Company copyright, facts only |
| 9 | Yicai Global, [Tayho to build meta-aramid plant](https://www.yicaiglobal.com/news/china-tayho-to-build-usd1788-million-meta-aramid-plant-to-rival-us-dupont), 23 April 2019. Trade press | Meta-aramid scale | Publisher copyright, facts only |
| 10 | Kuraray, [news release](https://www.kuraray.com/global-en/news/2007/1113/), 13 November 2007 | Liquid-crystalline polyester scale | Company copyright, facts only |
| 11 | [US 8,826,636 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8826636), Method for obtaining high-tenacity aramid yarn. A copolymer, not PPTA | Caustic bath strength | US patent text, typically free of copyright (USPTO) |
| 12 | [US 4,726,922](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4726922), Yarn drying process | Drying | US patent text, typically free of copyright (USPTO) |
| 13 | European Rubber Journal, [Teijin to expand Twaron capacity again](https://www.european-rubber-journal.com/article/2089122/teijin-to-expand-twaron-capacity-again), 2005. Trade press | Earlier capacity | Publisher copyright, facts only |
| 14 | Teijin Aramid, [Twaron eco-datasheet](https://www.teijinaramid.com/sites/default/files/2024-02/Twaron_Eco-datasheet_Update_FEB2024.pdf), February 2024 | Footprint | Reproduction needs the company's consent. One figure cited, none used in a calculation |
| 15 | [Directive 2009/161/EU](https://www.legislation.gov.uk/eudr/2009/161/annex), Annex | Exposure limits | EU law, reuse under Decision 2011/833/EU |
| 16 | [DSM builds fourth Dyneema production line](https://www.chemeurope.com/en/news/1210/dsm-builds-fourth-dyneema-production-line-in-the-netherlands-and-second-dyneema-ud-production-line-in-the-usa.html), chemeurope.com, 8 February 2001 | Existing and planned polyethylene fibre capacity | Publisher copyright, facts only |
| 17 | Toyobo, [Expansion plan of Dyneema at Nippon Dyneema](https://www.toyobo-global.com/news/pdf/2011/06/press12012011.pdf), 11 January 2011 | Existing and planned polyethylene fibre capacity | Company copyright, facts only |
| 18 | [DSM Dyneema opens new production line in U.S.](https://www.chemeurope.com/en/news/37692/dsm-dyneema-opens-new-production-line-in-u-s.html), chemeurope.com, 18 May 2004 | Existing polyethylene fibre capacity | Publisher copyright, facts only |
| 19 | [Teijin to boost production of para-linked aramid fibers](https://www.chemeurope.com/en/news/3566/teijin-to-boost-production-of-para-linked-aramid-fibers-to-secure-more-than-half-the-world-market.html), chemeurope.com, 20 June 2001 | Copolyaramid scale | Publisher copyright, facts only |
| 20 | Société Chimique de France, [history of Kermel fibre](https://new.societechimiquedefrance.fr/wp-content/uploads/2021/05/b_5_500_000.vfx2_sav.pdf), in French | Polyamide-imide scale | No open licence found, facts only |
| 21 | Jiangsu Aoshen Hi-Tech Materials, [company profile](https://www.chinaaseantrade.com/index.php?homepage=a2101051020036), undated, on a trade portal | Polyimide scale | Company copyright, facts only |
| 22 | Evonik, [new production facility for P84 fibers](https://publications.evonik.com/en/media/press-releases/corporate/evonik-opens-new-production-facility-for-p84-fibers-106545.html), 17 June 2010 | Polyimide plant | Company copyright, facts only |
| 23 | WBTV, [PBI Performance Products in Rock Hill expanding](https://www.wbtv.com/story/9371015/pbi-performance-products-in-rock-hill-expanding/), state press release of 18 November 2008 | PBI plant | Publisher copyright, facts only |
| 24 | Belchemoil, [article on Arselon](https://belchemoil.by/news/staryj-sajt/takoj-udivitelnyj-arselon), 31 March 2016, in Russian. Trade press | Polyoxadiazole scale | Publisher copyright, facts only |
| 25 | Polymer.cn, [PBO fibre starts production in China](http://www.polymer.cn/polymernews/2019-3-15/_20190315130522505.htm), 15 March 2019, in Chinese. Trade press | PBO scale | Publisher copyright, facts only |
| 26 | WWD, [Swatches](https://wwd.com/fashion-news/textiles/swatches-hot-stuff-a-regal-deal-1157536/), 14 June 1994. Trade press | Melamine fibre plan | Publisher copyright, facts only |
| 27 | DSM, [additional production capacity for Dyneema](https://www.pressreleasefinder.com/Dyneema/DYNPR072/en/), 27 September 2006 | Planned polyethylene fibre capacity | Company copyright, facts only |

**Set aside, no values used:**

- [Conversion of Waste PET Plastic to Aramid Fiber](https://www.osti.gov/servlets/purl/3022589) (accepted manuscript)
  gives footprints for aramid fibres, but the text we read holds no inventory per kg.
- [High-Performance Fibers](https://doi.org/10.1002/14356007.a13_001.pub2), Ullmann's Encyclopedia, was not read and is
  a discovery pointer only.
