# Rare-earth permanent magnets (sintered Nd-Fe-B and Sm-Co)

**First model proposed for [#1636](https://github.com/ChemE-as-Code/process-library/issues/1636):** sintered Nd-Fe-B, from rare-earth metal, iron and ferroboron to a machined, nickel-coated, magnetised part. Sm-Co, bonded and melt-spun magnets are variants. `rare-earth-magnet-1` is a candidate name, not a reserved process ID. The brief is unreviewed and calculation maturity is not assessed.

Three results shape the next step:

- About **1.46 t of metal is charged per tonne of magnet** at a machining yield of 75%. Machining swarf is 72% of the loss, so its yield and its recovery route matter most.
- The per-step electricity figures found in open sources go back to one internal report from 1992. No open measured data for a current plant was found.
- Two published inventories appear to **overstate hydrogen use about a hundredfold** (see [Hydrogen check](#hydrogen-check)). Do not import that flow.

## Boundary at the gate

**Upstream, outside this boundary:** rare-earth mining, separation, and reduction of the oxide to metal ([#1228](https://github.com/ChemE-as-Code/process-library/issues/1228)); ferroboron production (its own candidate issue); iron, nickel and industrial gases.

**Inside:** vacuum induction melting and strip casting, hydrogen decrepitation, jet milling, pressing in an orienting field, vacuum sintering and heat treatment, machining, nickel plating and magnetising.

**Downstream, outside:** swarf and scrap recovery, packing, transport, motor assembly and end-of-life recycling.

| Feed at the gate | Specification | Evidence |
| --- | --- | --- |
| Rare-earth metal | Nd metal, at least 99.5 wt%, low in oxygen and carbon. Industrial feed is often Nd-Pr; Pr is counted as Nd here | ASSUMED |
| Iron | High-purity iron such as electrolytic iron | Practice in [3]; purity limit open |
| Ferroboron | 20 wt% B, balance Fe | ASSUMED; ferroboron as a boron source in [3] |
| Hydrogen | Dry, high purity, from cylinders or a small on-site unit | ASSUMED |
| Nitrogen and argon | Nitrogen for jet milling, argon for melting and furnace backfill; oxygen and moisture limits open | ASSUMED split; argon melting atmosphere in [3] |

## Route and variants

The reference sequence follows [1–3]. The conditions below come from one patent example [5]. They are laboratory scale and not a plant design basis.

| Step | Purpose | Example conditions [5] |
| --- | --- | --- |
| Melt and strip cast | Fast cooling suppresses free iron, which harms the magnet and the milling step [4] | Twin copper rolls, cast piece about 1 mm thick |
| Hydrogen decrepitation | Hydride expansion cracks the flakes | H2 at 3 kg/cm² (about 0.29 MPa) for 2 h, then vacuum at 500 °C for 5 h |
| Jet mill | Powder close to single-crystal particles | 3.5 µm mean size |
| Orient and press | Align the magnetic axis | 60 kOe pulse, then isostatic pressing at 2.5 t/cm² (about 245 MPa) |
| Sinter | Liquid-phase densification | 1,090 °C for 3 h |
| Heat treat | Develop coercivity | 600 °C for 1 h |
| Machine, coat, magnetise | Final shape, corrosion protection, function | Not covered by the example |

The US Department of Energy (DOE) gives 1,000–1,100 °C as the general sintering range [1]. Die pressing is the more common industrial choice [4]; isostatic pressing is the alternative.

| Variant | What changes | Use in the library |
| --- | --- | --- |
| Hot grades of Nd-Fe-B | Dy or Tb replaces part of the Nd, up to about 11 wt%; grain boundary diffusion lowers the need [1] | Second case, with an extra diffusion step |
| Sintered Sm-Co (2:17 type) | 20–30 wt% rare earth, mainly Sm, with Fe, Cu, Zr and balance Co. One example sinters in argon at 1,210 °C for 2 h, solution treats at 1,190 °C for 1 h, holds at 800 °C for 10 h and cools at 1 °C/min to 400 °C [6] | Separate case: other feeds, long ageing cycle, cobalt hazards |
| Bonded and melt-spun | Rapidly solidified ribbon is milled, mixed with a polymer binder and pressed or injection moulded [2]. No sintering | Separate product: a different specification and a polymer feed |
| Reduction-diffusion | Rare-earth oxide, iron and boron react with calcium, which bypasses rare-earth metal and strip casting | Alternative feed path, not selected |

**Reduction-diffusion.** The ideal overall reaction is Nd2O3 + 14 Fe + B + 3 Ca → Nd2Fe14B + 3 CaO. It needs 311 kg Nd2O3 and 111 kg Ca, and gives 156 kg CaO, per tonne of Nd2Fe14B (own stoichiometry, no excess). Laboratory work ran it at 1,000 °C for 3 h with calcium hydride [7]. CaO must then be washed out. The authors put typical oxygen at about 2% after ordinary water washing, against about 0.4% in commercial powder, and reached about 0.7% by washing in a glove box [7]. Oxygen pick-up is therefore the main question for this route.

## Overlap with the library

`coverage.yaml` has no entry for permanent magnets, rare-earth metals or ferroboron.

| Entry or issue | Relation |
| --- | --- |
| `iron-steel-1` | Makes crude steel, not the high-purity iron needed here. Do not link it as the iron feed without a purification step |
| `ferromolybdenum-1` | Comparable alloy entry and a design brief only. It is a metallothermic smelt with slag; this route is vacuum melting without a reduction step |
| `asu-1` | Possible nitrogen source. It has no argon column, so argon stays an unlinked feed |
| `hydrogen-1` | Makes 100,000 Nm³/h, far above this demand. Usable as a supply dataset, not as an on-site unit |
| [Electrical steel](1637-electrical-steel.md) | Another magnetic material; no shared process steps beyond heat treatment |
| #1075, #1220, #776 | Magnetic materials, powder metallurgy and cobalt refining. Share press and sinter operations with #1220; keep field alignment and magnetic acceptance here |

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t finished, coated, magnetised sintered Nd-Fe-B, grade N42 without a temperature suffix | ASSUMED choice. Such grades are rated to 80 °C, with about 29.5 wt% Nd+Pr and under 0.5 wt% Dy [1] |
| Alloy | 30.0 wt% Nd, 1.0 wt% B, 69.0 wt% Fe; no Dy, Co, Cu, Al or Ga | ASSUMED simplification; about 30% total rare earth in [1] |
| Capacity | 1,000 t/year of finished magnets | ASSUMED; same size as a US plant announced before 2022 [1] |
| Operating hours | Open; the furnaces and presses run in batches | Unknown |
| Geography | European plant, country and grid open | ASSUMED |
| Coating | Included: nickel at 1 wt% of the coated magnet, about 15 µm | [3]. DOE gives 5–10 µm [1], so this is on the high side |
| Part shape | Open. It sets the machining yield and the coated area | Unknown |
| Swarf | Leaves as a separate stream with no credit | ASSUMED |

At this composition, iron limits the magnetic phase. Ideal Nd2Fe14B (26.7 wt% Nd, 72.3 wt% Fe, 1.0 wt% B) would be about 95% of the alloy. About 4.5 wt% of the alloy is Nd left over for the grain-boundary phase that enables sintering.

## Ideal balance per tonne

Step yields are those DOE lists as typical first-pass values [1, 2]. For machining it gives 60–90%; the midpoint of **75% is ASSUMED**. All values are in kg per tonne of finished magnet.

| Step | Yield | In | Loss |
| --- | ---: | ---: | ---: |
| Melting and strip casting | 97% | 1,460.2 | 43.8 |
| Hydrogen decrepitation | 99% | 1,416.4 | 14.2 |
| Jet milling | 99% | 1,402.2 | 14.0 |
| Pressing | 99% | 1,388.2 | 13.9 |
| Sintering and heat treatment | 98% | 1,374.3 | 27.5 |
| Machining | 75% | 1,346.8 | 336.7 |
| Plating (1,010.1 alloy + 10.2 nickel) | 99% | 1,020.3 | 10.2 |
| Magnetising and final inspection | 99% | 1,010.1 | 10.1 |

| Input | Calculation | kg |
| --- | --- | ---: |
| Nd metal | 0.30 × 1,460.2 | 438.0 |
| Ferroboron, 20 wt% B | 0.01 × 1,460.2 / 0.20 | 73.0 |
| Iron | 0.69 × 1,460.2 − 0.80 × 73.0 | 949.1 |
| Nickel on parts | 0.01 × 1,020.3 | 10.2 |
| **Total in** | | **1,470.4** |

Outputs are 1,000.0 kg of magnet and 470.4 kg of losses. The **closure residual is 0.0 kg (0.0% of input)**. Neodymium also closes: 297.0 kg in the magnet and 141.0 kg in the losses. Closure tests the arithmetic only; it does not validate the yields.

The balance leaves out hydrogen, inert gas, oxygen uptake, cutting fluid, plating chemicals and nickel lost in the bath.

**Sensitivity to machining yield**

| Machining yield | Metal charged, kg | Nd metal, kg | Overall alloy yield |
| ---: | ---: | ---: | ---: |
| 60% | 1,825 | 548 | 54% |
| 75% | 1,460 | 438 | 68% |
| 90% | 1,217 | 365 | 81% |

The end points agree with the 54–81% that the US Department of Commerce derives from the same step yields [2]. A thesis inventory reports machining losses of 30–40% in China and 15–20% in western plants [4].

**Link to the oxide.** The Nd metal corresponds to 511 kg Nd2O3 by stoichiometry, or about 527 kg at the 97% electrolysis recovery used in [4]. That conversion belongs to #1228.

**Oxygen pick-up.** An ASSUMED uptake of 0.3 wt% on the pressed powder adds about 4.2 kg of oxygen. As Nd2O3 it would tie up 1.8 wt% of the alloy as Nd, about 40% of the Nd left over for the grain boundary. At 0.6 wt%, the upper level preferred for powder in [8], it would tie up 3.6 wt%, about 80%. A model must therefore track oxygen as its own component.

## Energy and gases

The electricity figures below are from [4], per kilogram of alloy. Applying them to the feed of each step is ASSUMED.

| Step | kWh/kg [4] | Step feed, kg | kWh per t magnet |
| --- | ---: | ---: | ---: |
| Hydrogen decrepitation | 0.1 | 1,416.4 | 142 |
| Jet milling | 1.8 | 1,402.2 | 2,524 |
| Pressing | 0.4 | 1,388.2 | 555 |
| Vacuum sintering | 2.4 | 1,374.3 | 3,298 |
| Machining | 1.4 | 1,346.8 | 1,886 |
| **Partial total** | | | **8,405** |

Read this as a partial, order-of-magnitude figure. It omits melting, plating, gas supply, cooling and building services, and it does not state whether ageing is included. The source attributes all five values to an internal report of 1992 [4]. Later inventories [3, 9] reuse the sintering value, so they are not independent checks.

### Hydrogen check

- The thesis gives 0.43 **wt%** hydrogen for decrepitation [4]. That is 6.1 kg per tonne of magnet here.
- Full hydriding gives about 5.4 g/kg of this alloy, or 0.54 wt%, if Nd2Fe14B takes up 5 H and the remaining Nd forms NdH3 (ASSUMED hydrides). This supports the thesis value.
- A US National Energy Technology Laboratory (NETL) inventory lists 0.878 **kg** per kg of magnet [9]. Its alloy input is about 2.04 kg/kg, and 0.43 × 2.04 = 0.88. The likely cause, inferred here, is that 0.43 wt% was read as 0.43 kg/kg.
- A Chalmers inventory lists 0.6 kg/kg and cites both sources [3], so it probably carries the same error.

Purge gas could raise real consumption above the uptake. Measure it.

**Inert gas.** Reference 3 estimates less than a gram of argon per kilogram of alloy, by analogy with steel casting. That does not cover furnace backfill, and jet-mill nitrogen make-up is not given. Both stay open.

## Evidence needed before simulation

| Topic | Available now | Still needed |
| --- | --- | --- |
| Alloy yield | Typical 97% for strip casting [1] | Crucible skull, slag and evaporation loss, and remelt share |
| Powder oxygen | Upper limit of 6,000 ppm by mass preferred in [8] | Oxygen, nitrogen and carbon after each step |
| Sintering cycle | One laboratory cycle [5], 2.4 kWh/kg [4] | Load size, full time-temperature-pressure cycle, metered furnace energy |
| Machining and swarf | 60–90% yield [1] | Loss for one real part; swarf oxygen, coolant content and recovery route |
| Coating line | Nickel 1 wt% [3] | Coated area, bath efficiency, rinse water, sludge and nickel emissions |
| Gases | Hydrogen uptake [4] | Purge, leakage and recycle for hydrogen, nitrogen and argon |
| Melting energy | No separate open value found | Metered energy per melt |

**Modelling.** Use a solids balance with Nd, Fe, B, Ni, O and H as components, plus a batch schedule. Vapour-liquid methods apply only to the gas side. Decrepitation needs hydride uptake and heat of reaction. Sintering density and coercivity need measured correlations; a mass balance cannot predict the magnet grade. No catalyst is involved.

**Swarf.** DOE describes acid digestion and separation of the rare earths as the internal recycling route, and puts the 2020 swarf stream at 9% of magnet output [1]. The balance here gives 34% for one part. The two figures are on different bases and should not be compared until the DOE basis is known.

**Hazards to review.** Fine Nd-Fe-B powder ignites in air [1]. Other topics are hydrogen explosion, asphyxiation by nitrogen and argon, wet swarf that may release hydrogen, strong magnetic fields, molten metal near cooling water, and nickel in plating effluent. Sm-Co adds cobalt dust.

**Next deliverable:** a block flow diagram with a stream table for one N42 part of stated shape. It should carry Nd, Fe, B, Ni and O, and show swarf, rejects and gas purges as separate streams. Accept it when each element closes and the machining loss follows from the part geometry. An inventory should wait for metered furnace and mill energy. No 3D work is proposed.

**Decisions for the reviewer:** accept N42 as the grade, name the part shape, and confirm that the gate is rare-earth metal rather than oxide.

## Source register

Facts are cited in our own form. Unless a licence is stated, reuse rights were not checked. Citing a patent implies no freedom to operate.

1. US Department of Energy (2022), [Rare Earth Permanent Magnets: Supply Chain Deep Dive Assessment](https://www.energy.gov/sites/default/files/2022-02/Neodymium%20Magnets%20Supply%20Chain%20Report%20-%20Final.pdf), §2.2.3 with Figure 8 and Table 2 (pp. 13–17), §2.2.5.3 (p. 22). Sections read.
2. US Department of Commerce, [Section 232 report on NdFeB magnets](https://www.bis.gov/media/documents/section-232-ndfeb-magnets-report-appendices-combined.pdf), production steps and §5.2 (pp. 26–28). Sections read. Its step yields come from [1].
3. Nordelöf et al. (2017), [A Scalable Life Cycle Inventory of an Electrical Automotive Traction Machine, report 2016:4, version 1.01](https://research.chalmers.se/publication/248692/file/248692_Fulltext.pdf), Chalmers University of Technology, "Fabrication of magnets", pp. 39–43, Tables 25–26. Section read. Its links to ecoinvent datasets were not used.
4. Sprecher, B. (2016), [When materials become critical](https://hdl.handle.net/1887/41312), doctoral thesis, Leiden University, chapter 3 and its inventory appendix (pp. 128–134). Relevant sections read. Only its own process figures are used, none based on ecoinvent.
5. [US 5,788,782 A](https://patents.google.com/patent/US5788782A/en), R-Fe-B permanent magnet materials, Embodiment 1. Example read.
6. [US 6,773,517 B2](https://patents.google.com/patent/US6773517B2/en), rare-earth alloy and sintered magnet, composition ranges and Example 1. Read in part.
7. [Four-step eco-friendly energy efficient recycling of contaminated Nd2Fe14B sludge](https://doi.org/10.1038/s41598-021-01382-4) (2021), Scientific Reports 11, 22255, synthesis and oxygen discussion. Read in part. CC BY 4.0.
8. [US 7,138,017 B2](https://patents.google.com/patent/US7138017B2/en), rare earth magnet and method for producing it, description of fine pulverisation. Read in part.
9. NETL (2014), [NdFeB Permanent Magnet Manufacturing, process documentation](https://netl.doe.gov/projects/files/DF_Stage1_O_NdFeB_Magnet_Manufacturing-2014-01.pdf), description and Table 2. Read. Its energy totals are not used, because part of the sintering data comes from ecoinvent.
10. [Magnetic Materials, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a16_001), original edition, §4.2 (pp. 94–104) and §6.1 (pp. 125–126). Scope pointer from #1636. Not consulted here, and no value is taken from it.
