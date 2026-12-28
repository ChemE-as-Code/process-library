# Poly(4-methyl-1-pentene): monomer to stabilised pellets

[Issue #806](https://github.com/ChemE-as-Code/process-library/issues/806) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Unreviewed discovery brief. No process ID, tier or maturity is claimed.

**Recommendation: model continuous slurry copolymerisation in liquid monomer.** 4-Methyl-1-pentene (4MP1)
is both reactant and diluent, 1-decene is the comonomer, and the catalyst is titanium on magnesium chloride.
A Mitsui Chemicals patent gives a continuous 9.2 kg/h run from monomer to pellets [1, Example 1].

- About 28 % of the 4MP1 reacts per pass, so roughly **2.9 t of liquid is recycled per tonne of pellets**.
- One tonne of pellets needs about **1,051 kg of 99.5 % monomer** and 24 kg of 1-decene.
- **Monomer purity is the number to settle first.** Saturates and isomers do not polymerise and build up in the
  recycle. With 98 % monomer the demand rises to about 1,250 kg.

The reactor figures come from the patent run. The recovery section is our assumption, not plant data.

**ASSUMED** marks our own choices, *Calculated* marks arithmetic on this page, and **OPEN** marks what we could
not source. Numbers in brackets point to the [sources](#sources). "9:52" means column 9, line 52.

## Product, basis and boundary

| Item | Basis | Status |
|---|---|---|
| Product | Natural pellets of 4MP1/1-decene copolymer, additives included | Defined |
| Comonomer content | 2.1 mass% 1-decene [1, Table 1, Example 1], or 1.27 mol% | mol% *Calculated* |
| Molar mass measure | Intrinsic viscosity 3.1 dL/g in decalin at 135 °C [1, Table 1; 4:22–24] | Sourced |
| Other properties | Tensile modulus 1,670 MPa, Vicat softening point 182 °C [1, Table 1] | Sourced |
| Melt flow rate | Not reported for this run | **OPEN** |
| Functional unit | **1 t of pellets at the pelletiser discharge** | Defined |
| Feed | Liquid 4MP1, 99.5 mass%, the rest unreactive C6 | **ASSUMED** |
| Inside | Catalyst feeding, polymerisation, filtration, drying, monomer recovery, additive dosing, extrusion, pelletising, vent treatment | Defined |
| Outside | Monomer, 1-decene, catalyst and additive manufacture; packing; film, fibre, sheet and release-liner extrusion | Defined |
| Scale | 13,000 t/a, the capacity announced in 2004 [7]; 8,000 h/a, so 1.6 t/h | Hours **ASSUMED** |

**No match to a commercial TPX grade is claimed.** The patent does not name one.

**Film extrusion is a separate step.** It would take these pellets as feed and add its own energy, trim and yield.

### Why the monomer plant is outside

4MP1 is made by dimerising propylene, 2 C₃H₆ → C₆H₁₂, over an alkali metal on a solid carrier. One patent example ran
sodium on a potassium–aluminium oxide at 160 °C and 110 kg/cm² gauge. Propylene conversion peaked at 68 %, and
4MP1 made up 86 % of the products [5, 9:3–13].

- It is a different kind of plant: high-pressure gas, a reactive metal catalyst and a difficult C6 separation.
- 4MP1 is a liquid that can be stored and specified, so the hand-over is clean.
- The by-product isomers boil close to 4MP1 and need extensive fractionation [5, 1:45–50].

The upstream burden is not small. At 86 % selectivity the monomer needs about 1.22 t propylene per tonne of
pellets, before purification losses (*Calculated*: 1,046 / 0.86). A life-cycle inventory must include it.

### Library links

- [`linear-alpha-olefins-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/linear-alpha-olefins-1/DESIGN.md)
  already has 1-decene as a co-product.
- **No library process makes polymer-grade 4MP1.**
  [`isobutylbenzene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/isobutylbenzene-1/DESIGN.md)
  burns a light cut in which hexene isomers are lumped as 4MP1. It is not a qualified source.
- `polypropylene-1`, `polyethylene-1` and `lldpe-1` can serve as a later cross-check on extrusion and nitrogen use.
  None of their numbers are used here.

## Routes and commercial evidence

| Route | What the sources show | Decision |
|---|---|---|
| **Slurry in liquid monomer, supported titanium catalyst, continuous** | Mitsui: 200 L stirred reactor, 40 °C, 9.2 kg/h, filtered, dried and granulated [1, 9:48–65] | **Reference** |
| Slurry in liquid monomer, titanium trichloride, batch | Phillips Petroleum: 115 L reactor, 50 °C, 2 h, 26.85 % conversion, two heptane washes, pelletised [2, 3:65–4:13, Table 2] | Check case and washing variant |
| Slurry in an added diluent | Hexane and heptane are named as suitable [3, 3:4–9] | Variant; adds a second solvent to recover |
| Slurry with a metallocene catalyst | Mitsui: less dissolved polymer than with a Ziegler catalyst [4, 13:45–48], shown at 1 L scale in decane | Variant for high comonomer content |
| Solution | The solvent must be separated by heating; Mitsui calls slurry advantageous in cost [4, 1:45–55] | Not selected |
| Gas phase | Named as possible, without data [4, 1:45–47] | Not selected; no industrial evidence found |

**Mitsui Chemicals is the only commercial producer we found.** Its US product page says TPX is made only by Mitsui [8],
and a 2025 open-access review calls it the sole global supplier [6, §1]. The review dates ICI's semi-scale production to
1965, the sale of the technology to Mitsui to 1973, and large-scale production to 1975.

**Status and capacity.** Mitsui was still marketing TPX in an archived page of August 2026 [9]. In August 2004 it announced
an expansion at Iwakuni-Ohtake from 7,500 to 13,000 t/a, due in July 2005 [7]. We found no confirmation of completion
and no newer figure, so current capacity is **OPEN**.

**The plant process is not public.** A Mitsui patent shows what Mitsui ran at pilot scale. It does not show
that Iwakuni-Ohtake runs the same way.

## Process steps

1. **Prepare and feed the catalyst.** The solid holds 3.0 % titanium, 17.0 % magnesium and 57 % chlorine by mass
   [1, 9:20–22]. It is first coated with a little polymer of 3-methyl-1-pentene, then fed as a slurry in decane
   [1, 9:32–45]. Triethylaluminium and a diether electron donor are fed alongside.
2. **Polymerise.** 40 °C and about 2 h average residence time [1, 9:58–61]. The patent's general range for the gas-phase
   pressure is 1–10 kg/cm² [1, 7:31–33]; the value for this run is **OPEN**. Hydrogen controls the molar mass [1, 7:34–39].
   Heat is preferably removed as sensible heat [1, 7:47–50].
3. **Stop the reaction.** The reference run does not mention a deactivator. Other sources use *n*-butanol [3, 3:32–33]
   or propylene oxide with acetylacetone [2, 4:3–6]. The choice and dose here are **OPEN**.
4. **Filter.** Insoluble polymer stays on the filter. About 1.8 % of the polymer is dissolved [1, Table 1] and
   leaves with the liquid.
5. **Dry the cake.** Strip the monomer with warm nitrogen, condense it and return it. Cake moisture, dryer temperature and
   residual monomer are **OPEN**.
6. **Recover the monomer.** Distil the filtrate. 4MP1 goes overhead. Dissolved polymer, 1-decene, donor and
   aluminium compounds stay in the bottoms. A small overhead purge removes unreactive C6.
7. **Add stabilisers and pelletise.** The recipe is in the next section. Extrusion at 260 °C [4, 41:6–8] and 270 °C
   [3, 5:31–33] is reported.
8. **Treat vents.** Send dryer, condenser and extruder vents to an oxidiser.

**Pellet viscosity may need a cracking step.** Another producer's patent says high-molar-mass copolymers can be
unsuitable for moulding, and cuts the chains with heat or peroxide [3, 2:27–33]. Its pellets reached 2.3 dL/g
(in tetralin) and a melt flow rate of 4 g/10 min at 260 °C and 5 kg [3, 5:23–36]. Solvents differ, so this value
cannot be compared directly with the 3.1 dL/g above.

### Is catalyst removal needed?

Probably not for general grades with this catalyst. That is an inference from the amounts below, not a tested result.

| | Reference [1] | Batch check case [2] |
|---|---:|---:|
| Polymer per gram of solid catalyst | 4.6 kg | 2.6 kg |
| Solid catalyst per tonne of polymer | 0.22 kg | 0.39 kg |
| Aluminium alkyl per tonne of polymer | 1.24 kg triethylaluminium | 2.2 kg diethylaluminium chloride |
| Residue removal | None described | Two *n*-heptane washes |

All values are *Calculated*. The batch figures apply the 26.85 % conversion to all 50.64 kg of monomer (**ASSUMED**). If every trace stayed in the reference polymer, it would hold at most 7 ppm titanium,
37 ppm magnesium, 124 ppm chlorine and 293 ppm aluminium. Part leaves with the filtrate. Limits for optical,
electrical or food-contact grades are **OPEN**.

If washing is needed, heptane adds a second solvent loop. For alcohol deactivation, Phillips washes the recovered liquid with water,
because the alcohol and monomer can form an azeotrope [10, 1:26–30]. The same patent prefers not
to use that step when the catalyst contains magnesium [10, 3:14–18], as the reference catalyst does.

## Screening balance per tonne of pellets

### What the patent run gives

Feed rates are from [1, 9:51–60]. Densities are 0.665 kg/L for 4MP1 [11] and 0.741 kg/L for 1-decene [12].
The 4MP1 value has no stated temperature; 20 °C is **ASSUMED**.

| Step | Calculation | Result |
|---|---|---:|
| 4MP1 fed | 50 L/h × 0.665 | 33.25 kg/h |
| 1-Decene fed | 0.3 L/h × 0.741 | 0.222 kg/h |
| Dissolved polymer | 9.2 × 1.8 / 98.2 | 0.169 kg/h |
| All polymer | 9.2 + 0.169 | 9.369 kg/h |
| 1-Decene in polymer, same content in both parts **ASSUMED** | 0.021 × 9.369 | 0.197 kg/h |
| 4MP1 in polymer | 9.369 − 0.197 | 9.172 kg/h |
| **4MP1 conversion per pass** | 9.172 / 33.25 | **27.6 %** |
| **1-Decene conversion per pass** | 0.197 / 0.222 | **88.5 %** |

Three checks support these figures:

- The 1-decene found in the polymer is less than the 1-decene fed, although the two were measured separately.
- Polymer per litre of feed is 9.2 / 50.3 = 183 g/L, inside the patent's 50–300 g/L preferred range [1, 7:13–15].
- The independent Phillips batch reached 26.85 % after 2 h at 50 °C [2, Table 2].

Polymerisation adds repeat units without losing mass: *n* C₆H₁₂ → (C₆H₁₂)ₙ, 84.16 g/mol per unit. One tonne of
homopolymer therefore needs exactly 1,000 kg of 4MP1 if nothing is lost (*Calculated*).

### Assumptions for the recovery section

| Quantity | Value | Status |
|---|---:|---|
| Unreactive C6 in the fresh monomer | 0.5 mass% | **ASSUMED** |
| Unreactive C6 allowed in the recycled liquid | 10 mass% | **ASSUMED**; effect on rate and polymer is ignored |
| Light liquid (4MP1 and inert C6) lost to vents | 0.5 % of the unreacted liquid | **ASSUMED** |
| Light liquid left in the still bottoms | 1 kg per kg dissolved polymer | **ASSUMED** |
| Unreacted 1-decene | All to the bottoms, none recycled | **ASSUMED** |
| Off-spec pellets | 0.5 % of pellets made | **ASSUMED** |
| Stabilisers | 0.34 mass%: 0.1 % phenolic antioxidant, 0.2 % thioester, 0.04 % zinc stearate | [2, 4:9–10]; basis on pellets **ASSUMED** |

### Boundary balance

| In | kg | Out | kg |
|---|---:|---|---:|
| Fresh 4MP1 | 1,045.85 | Pellets | 1,000.00 |
| Unreactive C6 with it | 5.26 | Off-spec pellets | 5.03 |
| 1-Decene | 24.20 | Dissolved polymer in the bottoms | 18.36 |
| Stabilisers | 3.42 | Light liquid in the bottoms | 18.36 |
| | | 1-Decene in the bottoms | 2.78 |
| | | Light liquid to vents | 14.56 |
| | | Light-liquid purge | 19.63 |
| **Total** | **1,078.73** | **Total** | **1,078.72** |

The residual is **0.01 kg**, from rounding. It closes by construction and does not validate the assumed losses.

**Left out of the table**, per tonne of polymer (*Calculated* from [1, 9:51–59]): 0.22 kg solid catalyst, 1.24 kg
triethylaluminium, 1.10 kg electron donor and 0.49 kg hydrogen, 3.05 kg or 0.3 % of the inputs. The decane that
carries the catalyst, the deactivator and the nitrogen are **OPEN**.

### Reactor and recycle

| Quantity | kg | Origin |
|---|---:|---|
| 4MP1 built into all polymer | 998.55 | 0.979 × (1,001.61 powder + 18.36 dissolved) |
| 4MP1 fed to the reactor | 3,619.94 | 998.55 / 0.27585 |
| 4MP1 unreacted | 2,621.39 | Difference |
| Light liquid leaving the reactor | 2,912.66 | 2,621.39 / 0.90 |
| Lost with bottoms, vents and purge | 52.55 | 18.36 + 14.56 + 19.63 |
| **Light liquid returned to the reactor** | **2,860** | Difference |

Two checks:

- **Inert C6:** 10 % of 52.55 = 5.26 kg leaves, equal to the amount that enters.
- **4MP1:** 1,045.85 − 998.55 = 47.30 kg is lost, equal to 90 % of 52.55.

The reactor would hold about 19 m³ of liquid at 1.6 t/h and 2 h (*Calculated*, using 0.665 kg/L for all light
liquid and ignoring the polymer volume).

### Sensitivity

One input is changed at a time. All alternative values are **ASSUMED** except the two dissolved-polymer cases.
Where the other losses already hold the inerts below 10 %, the purge is zero.

| Case | Fresh monomer feed, kg | Recycle, kg | Purge, kg | Inerts in recycle |
|---|---:|---:|---:|---:|
| **Reference** | **1,051** | **2,860** | **20** | **10 %** |
| Monomer purity 99 % | 1,109 | 2,802 | 78 | 10 % |
| Monomer purity 98 % | 1,248 | 2,663 | 217 | 10 % |
| Monomer purity 97 % | 1,426 | 2,485 | 395 | 10 % |
| Inert limit 5 % | 1,109 | 2,648 | 79 | 5 % |
| Conversion per pass 20 % | 1,051 | 4,385 | 12 | 10 % |
| Conversion per pass 40 % | 1,051 | 1,612 | 26 | 10 % |
| Vent loss 2 % | 1,073 | 2,749 | 0 | 7 % |
| Dissolved polymer 4.3 % [1, Table 2, Example 9] | 1,084 | 2,898 | 0 | 9 % |
| Dissolved polymer 9.7 % [1, Table 2, Example 7] | 1,208 | 2,876 | 0 | 5 % |

- **Purity sets the monomer demand.** Each kilogram of inert C6 needs nine kilograms of 4MP1 to carry it out at the 10 %
  limit. The US Coast Guard data sheet lists a 97 % grade [11], which would not suit this loop without more purification.
- **The purge should go back to the monomer plant** for fractionation. No credit is taken here. The saving is **OPEN**.
- **Conversion sets the size of the recycle**, not the monomer demand.
- **Dissolved polymer costs monomer twice:** as lost polymer and as liquid held in the bottoms. The two cases
  apply only the dissolved share; their comonomer (1-octadecene) and feed ratio differ from the reference.

**Recovering 4MP1 by distillation has been shown in the laboratory.** Phillips distilled a reaction liquid in a packed
column at atmospheric pressure and a reflux ratio of 2:1. Later cuts reached 99.9 % 4MP1; the first were near 91 %
[10, 5:57–6:29, Table II]. That liquid held propylene oxide and a glycol ether. The test does not show separation from close-boiling C6 isomers.

## Utilities and emissions

No open source gives measured energy use for this process.

| Item | Per tonne of pellets | Status |
|---|---|---|
| Heat to vaporise the recovered light liquid once | About 1.0 GJ | Estimate, *Calculated* below |
| Same, at a reflux ratio of 2:1 | About 3.0 GJ | Estimate; the ratio is from the laboratory test [10, 6:10–11] |
| Total steam, electricity, cooling, nitrogen | **OPEN** | No source found |
| Heat of polymerisation and reactor cooling | **OPEN** | No open value found |

**Vaporisation estimate.** Trouton's rule with 88 J/(mol·K) (**ASSUMED**) and a boiling point of 327 K [11] gives
88 × 327 / 84.16 = 342 kJ/kg. The distillate, with the liquid from the dryer, is 2,912.66 − 14.56 − 18.36 =
2,879.74 kg, so 0.98 GJ. Three times as much vapour is raised at a reflux ratio of 2:1. Preheating, the separation of inert C6
and heat integration are not included.

**Vents.** The assumed 14.6 kg of light liquid would form about 46 kg CO₂ if fully burnt (*Calculated* as C₆H₁₂).
Fugitive losses, tank breathing, pellet degassing and oxidiser fuel are **OPEN**.

**Bottoms.** About 39.5 kg of dissolved polymer, 4MP1 and 1-decene leave together, plus aluminium and donor residues.
Whether this is burnt, sold as a soft polymer or treated as waste is **OPEN**.

**Hazards: not assessed.** The sources show these points for a later study:

- 4MP1 boils at 53–54 °C, flashes at −25 °F (−32 °C, closed cup) and has a lower flammable limit of 1.2 % [11].
- The process holds a large inventory of this liquid, plus hydrogen and an aluminium alkyl.
- Loss of polymer from the slurry into solution can thicken the reactor. One batch lost effective stirring after 1 h [2, 4:38–41].

## Still needed

1. **Monomer specification** from a dimerisation and fractionation design: isomers, saturates, dienes and water.
2. **Effect of inert C6** on rate, dissolved polymer and quality, to replace the 10 % limit.
3. **Grade:** melt flow rate at the pelletiser, and whether peroxide cracking is used.
4. **Filter and dryer data:** cake liquid, residual monomer in the powder, nitrogen flow.
5. **Deactivation** compatible with the magnesium-containing catalyst and the monomer recycle.
6. **Heat of polymerisation** from an open source, then reactor cooling at 40 °C.
7. **Vapour–liquid equilibrium** for 4MP1 with its isomers and 2-methylpentane.
8. **Outlet for the bottoms** and for the light-liquid purge.
9. **Current capacity** and an independent plant balance.
10. **Library files:** process ID, chemical records, flowsheet, inventory and named review.

**Next deliverable:** a block flow diagram and stream table for the reference case, run at 98, 99 and 99.5 % monomer
purity, with a separate brief for the propylene dimerisation plant.

## Sources

"Read" means the cited passage was opened for this brief on 2026-12-28. Facts are restated in our own words. No
third-party text, table or drawing is reproduced. US patent locators were checked on the printed scans.

| # | Source and passage | Access and reuse |
|---|---|---|
| 1 | [US 8,058,379 B2](https://patents.google.com/patent/US8058379B2/en), Mitsui Chemicals, 2011: columns 4, 7 and 9, Tables 1 and 2 | Public US patent, read. Facts only; no open licence claimed |
| 2 | [US 5,182,330](https://patents.google.com/patent/US5182330A/en), Phillips Petroleum, 1993: Examples 2 and 3, Table 2 | As 1 |
| 3 | [US 4,801,650](https://patents.google.com/patent/US4801650A/en), Sumitomo Chemical, 1989: columns 2, 3 and 5, Example 8 | As 1 |
| 4 | [US 11,485,815 B2](https://patents.google.com/patent/US11485815B2/en), 4MP1 polymer particle, Mitsui Chemicals, 2022: columns 1, 13 and 41 | As 1 |
| 5 | [US 4,388,480](https://patents.google.com/patent/US4388480A/en), Nippon Oil, 1983: column 1, Example 8 | As 1 |
| 6 | Tu et al., [High-Performance Polyolefin Material: Poly(4-Methyl-1-pentene)](https://doi.org/10.3390/ijms26020600), *Int. J. Mol. Sci.* 2025, 26(2), 600, §1 | CC BY 4.0, read |
| 7 | Mitsui Chemicals, [TPX capacity release](https://jp.mitsuichemicals.com/en/release/2004/pdf/040803e.pdf), 2 August 2004, pp. 1–2 | Open, read. Copyrighted, single facts only |
| 8 | Mitsui Chemicals America, [TPX product page](https://us.mitsuichemicals.com/service/product/tpx/index.htm) | Read in an Internet Archive copy. As 7 |
| 9 | Mitsui Chemicals, [TPX special site](https://web.archive.org/web/20260810080552/https://jp.mitsuichemicals.com/en/special/tpx/index.htm), archived 10 August 2026 | Read. As 7 |
| 10 | [US 4,940,833](https://patents.google.com/patent/US4940833A/en), Phillips Petroleum, 1990: columns 1, 3, 5 and 6, Tables II and III | As 1 |
| 11 | US Coast Guard, [CHRIS sheet MTN, 4-methyl-1-pentene](https://cameochemicals.noaa.gov/chris/MTN.pdf), June 1999, items 4.1, 4.2, 7.1, 9.3 and 9.7 | US government work, read |
| 12 | US Coast Guard, [CHRIS sheet DCE, 1-decene](https://cameochemicals.noaa.gov/chris/DCE.pdf), June 1999, item 9.7 | As 11 |
