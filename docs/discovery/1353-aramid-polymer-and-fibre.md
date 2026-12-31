# Aramid polymer and fibre: PPTA powder for spinning

[Issue #1353](https://github.com/ChemE-as-Code/process-library/issues/1353) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed. No process ID is reserved.

**Select 1 t of dry poly(p-phenylene terephthalamide) (PPTA) powder at the polymer plant gate**
(**ASSUMED** functional unit, pure polymer equivalent). This fills the purchased polymer input in
[the yarn brief for #1029](1029-high-performance-fibres.md). Its boundary discussion [1] identifies
separate polymer and spinning sites at Delfzijl and Emmen. That supports the handoff but leaves
commercial deployment of the specific batch recipe **OPEN**.

## Where polymer production ends

The route distinctions follow the qualitative scope notes in [2]. Scale refers to the particular
route, not total sales of the fibre family.

| Product and route | Polymer production and handoff | Separate solution spinning step | Demonstrated polymer scale |
| --- | --- | --- | --- |
| Meta-aramid, poly(m-phenylene isophthalamide) (MPIA), solution | React m-phenylenediamine with isophthaloyl chloride in an amide solvent. Lime neutralisation leaves dissolved salt in the spinning solution | Dry spin into hot gas or wet spin into a salt bath, wash and draw | **OPEN** |
| MPIA, interfacial | Same monomers, recover precipitated polymer | Prepare a new spinning solution before forming fibre | **OPEN** |
| Para-aramid, PPTA, batch (**selected**) | React p-phenylenediamine with terephthaloyl chloride in NMP with calcium chloride. Coagulate in water, wash and dry | Redissolve in sulfuric acid and spin across an air gap into water [1] | 160 L mixer [3, Example VI] |
| PPTA, continuous | Twin-screw reactor handles the gel. Wash and dry the crumb | Same downstream boundary as batch | **OPEN** |

The batch example gives a charge basis through isolation. The continuous option still needs throughput
and residence time evidence. A neutralised MPIA solution would require a handoff specification for
salt, solvent and solids and cannot supply the PPTA spinner.

## Gate and library overlap

- Purchase p-phenylenediamine (PPD, [#1505](https://github.com/ChemE-as-Code/process-library/issues/1505)).
  `m-phenylenediamine-1` supplies the meta isomer for MPIA only.
- Buy terephthaloyl chloride (TPC). Both TPC and the meta route's isophthaloyl chloride lack library
  processes. Exclude upstream p-xylene photochlorination and conversion to TPC [2], including their HCl.
- Buy N-methyl-2-pyrrolidone (NMP, `n-methyl-2-pyrrolidone-1`), dry calcium chloride, wash water
  and calcium oxide. Include mixing, cooling, isolation, drying, liquor treatment and NMP recovery.
  **ASSUMED** neutralise the acidic wash liquor with CaO after polymer separation. Example VI [3]
  does not specify effluent treatment. No free HCl export or salt credit is assumed.
- Dispatch dry powder. Export rejected solids, chloride wastewater, dryer vapour and unrecovered NMP.
  Keep acid preparation and all fibre operations in [1]. Its incoming powder averages 0.20% NMP
  [1, polymer feed discussion citing permit p. 42]. Thus 1,000 kg dry PPTA corresponds to
  1,000 / 0.998 = 1,002.0 kg delivered (*calculated*, neglecting other impurities). Count the
  carried NMP once as solvent loss when linking plants.

## Screening balance

**ASSUMED** pure equimolar feeds, complete reaction, negligible chain ends and hydrolysis.
Example VI [3] uses a slight TPC excess. Here yield means the fraction of formed polymer recovered
as saleable powder. All other polymer leaves as dry fines.

Per repeat, *calculated* from the monomer structures [3, Example VI], both amide bonds release
HCl, giving **2 mol HCl per mol of repeats**.

```text
C6H8N2 + C8H4Cl2O2 → C14H10N2O2 + 2 HCl
2 HCl + CaO → CaCl2 + H2O
```

The net atom counts on each side are C 14, H 12, N 2, Cl 2, O 3 and Ca 1 (*calculated*).
For reproducibility use rounded atomic masses (**ASSUMED** calculation convention, kg/kmol)
C 12.011, H 1.008, N 14.007, Cl 35.450, O 15.999 and Ca 40.078.
The resulting mass equations in kg per kmol of repeats are *calculated*:

```text
108.144 + 203.018 = 238.246 + 72.916
72.916 + 56.077 = 110.978 + 18.015
```

At **ASSUMED** recovery y = 98%, the extent is 1,000 / (238.246 × 0.98) = 4.2830 kmol
(*calculated*). Multiply each mass coefficient by the extent and subtract saleable powder from
total polymer to obtain fines. All masses below are *calculated* kg per functional unit,
rounded independently. Recovery cases are **ASSUMED**, including the lossless limit.

| Recovery | PPD in | TPC in | CaO in | HCl intermediate | Powder | Fines | New CaCl₂ | New water |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 95% | 477.81 | 896.99 | 247.76 | 322.16 | 1,000 | 52.63 | 490.33 | 79.59 |
| 98% | 463.18 | 869.53 | 240.18 | 312.30 | 1,000 | 20.41 | 475.32 | 77.16 |
| 100% | 453.92 | 852.14 | 235.37 | 306.05 | 1,000 | 0 | 465.81 | 75.62 |

Base case reactive inputs and outputs each total **1,572.89 kg** (*calculated*). The HCl column
is internal. Water added for isolation leaves in wastewater or vapour in addition to reaction water.
Their split and wash demand are **OPEN**.

## Circulation and make-up

Example VI [3] charges 40 kg NMP and 4.9 kg calcium chloride for 1.343 kg PPD.
Scaling gross charges by nominal PPD mass (**ASSUMED**, ignoring purity differences) gives:

- NMP circulation = 463.181 × 40 / 1.343 = **13,795 kg** (*calculated*). At steady state,
  fresh NMP equals gross charge times the fraction not returned, including powder carryover,
  wastewater, vents and residues. Recovery fraction and make-up are **OPEN**.
- Calcium chloride charge = 463.181 × 4.9 / 1.343 = **1,690 kg** (*calculated*).
  With **ASSUMED** once-through salt, this is also the purchase. Wastewater carries
  1,690 + 475 = **2,165 kg** dissolved salt equivalent (*calculated*). Recycling salt would
  reduce purchases and discharge together.

These unchanged carrier flows add equal masses and elements to both sides of the balance.
No solvent degradation is included (**ASSUMED**).

## Decision before opening a folder

**Keep P3.** Polymer crosses a plant gate, but the gross solvent charge makes
recovery performance decisive for fresh inputs. Obtain the following before opening a folder:

- Evidence of the selected route at production scale, throughput, isolated yield and spinning-grade
  acceptance limits for inherent viscosity, moisture, residual salt and NMP.
- Reaction calorimetry, mixing power during gel formation, cooling duty and batch cycle.
- Wash ratios, measured acid disposition and neutraliser demand, salt purge, wastewater composition,
  solvent recovery and emissions. Confirm whether recovered NMP meets feed dryness requirements.
- Electricity, drying heat and solvent purification duties per tonne, all **OPEN**.

## Source register

1. [#1029 discovery brief](1029-high-performance-fibres.md), polymerisation boundary and polymer
   feed notes, citing its sources 7 (p. 26) and 1 (pp. 27, 42). Secondary evidence for the handoff.
2. [#1353 scope notes](https://github.com/ChemE-as-Code/process-library/issues/1353) on
   [High-Performance Fibers](https://doi.org/10.1002/14356007.a13_001.pub2), §§2.1 and 3.1,
   and [Photochemistry](https://doi.org/10.1002/14356007.a19_573.pub2), §4.1.
   Qualitative route pointers only. No encyclopedia design values used.
3. [US4308374A](https://patents.google.com/patent/US4308374A/en), Example VI, batch equipment,
   feed charges, cooling and aqueous isolation through drying.
