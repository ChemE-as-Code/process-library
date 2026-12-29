# Propylene chlorohydrin to propylene oxide (chlorohydrins)

[Issue #914](https://github.com/ChemE-as-Code/process-library/issues/914) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: take propylene chlorohydrin as the reference chlorohydrin, but end the boundary at propylene oxide.** Propylene, chlorine and water give a dilute chlorohydrin liquor, which caustic soda turns into the oxide and a sodium chloride brine. Milk of lime, which gives calcium chloride brine, is carried as the comparison case. The library makes propylene oxide by two other routes; this route is not covered.

This is an unreviewed discovery brief, not a design. No process ID is selected or reserved. Calculation maturity and review are both **not assessed**.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. Patent locations are column:line. PCH is propylene chlorohydrin (both isomers), PO propylene oxide and DCP 1,2-dichloropropane.

## Why the boundary ends at the epoxide

- **The chlorohydrin is hardly a product.** PubChem's use entry for 1-chloro-2-propanol says essentially all of it is consumed as a chemical intermediate (1). No open tonnage or sales specification for isolated PCH was found (**OPEN**).
- **It leaves the reactor as a weak solution**, 1–4 wt% in the conventional tower (2, 1:47–50). That solution can feed the oxide step directly (2, 10:39–41), so isolating it would add a separation the industrial route does not have.
- **The environmental burden appears in the second step.** Base turns the acid liquor into the chloride brine. A boundary at the chlorohydrin would leave out the main feature of the route.

The liquor stays visible as an intermediate: 1.67 t of PCH in 40.3 t of liquor per tonne of PO (*calculated* below).

**Functional unit:** 1 t of propylene oxide (CAS 75-56-9) at the plant gate, counted as pure. The sales specification is **OPEN**.

## What the library already covers

| Entry | What it covers | Relation to this brief |
| --- | --- | --- |
| `propylene-oxide-1` | PO with hydrogen peroxide (HPPO) | **Same product, different route.** It once held a Tier 0 chlorohydrin dataset with lime, removed when the route changed. Its `DESIGN.md` (D-001) says a later chlorohydrin entry would be a separate producer |
| `propylene-oxide-sm-1` | PO with styrene from ethylbenzene | Same product, different route |
| `epichlorohydrin-1` | Hypochlorination of allyl chloride, ring closure with lime | **Same chemistry, different olefin.** The dichlorohydrin family is covered here, except from glycerol |
| `allyl-chloride-1` | Hot chlorination of propylene | Same feeds. Substitution instead of addition; supplies `epichlorohydrin-1` |
| [Epichlorohydrin elastomers](1549-epichlorohydrin-elastomers.md) | Rubber from epichlorohydrin | Downstream of the other branch; no overlap |
| [Allyl alcohol](839-allyl-alcohol.md) | Allyl alcohol | Its alternative route starts from PO; no overlap |

**New here:** hypochlorination of propylene, dehydrochlorination to PO, the DCP by-product and the chloride brine per tonne of PO. **Not new:** the product, its purification target and the general chlorohydrin chemistry. `propylene-oxide-1` rejected this route partly because it had found no open conditions for the two reaction steps (its `DESIGN.md`, D-001). Patents (2), (3) and (4) partly fill that gap.

## Route screen and demonstrated scale

| Chlorohydrin route | Evidence of scale | Decision |
| --- | --- | --- |
| **Propylene, chlorine and water to PCH, then PO** | **Industrial, large.** Dow raised its Stade PO plant from 550 to 590 kt/a in 2004 and said it continued to use chlorohydrin technology (5). In China the route peaked in 2017 at more than 2 Mt/a of PO (6, section on the transition from peak production) | **Selected** |
| – with caustic soda | **Industrial.** A 1981 UNIDO mission report says Dow at Freeport, Texas, used caustic soda (7, section A.3). A 2024 trade article gives 550 kt/a of PO capacity there, without naming the route (8) | **Reference case** |
| – with milk of lime | **Industrial.** A 1975 patent calls milk of lime the normal agent (4, 2:30–34). The UNIDO report describes the lime plant at Tuzla (7, section A); its capacity was not found (**OPEN**). China's catalogue names the lime step for both PO and epichlorohydrin (9, p. 110, item 3) | Comparison case |
| Propylene with chloride-free hypochlorous acid | **Bench only in the source read:** a 2-litre reactor (3, 36:27–31), 97–98 % PCH selectivity (3, 37:1–14, Table 3) | Variant for less DCP |
| Allyl chloride to dichlorohydrins, then epichlorohydrin | Industrial; plant scale not screened here | Covered by `epichlorohydrin-1` |
| Glycerol and hydrogen chloride to dichlorohydrins, then epichlorohydrin | **Industrial.** 100 kt/a of epichlorohydrin at Map Ta Phut, Thailand (10) | Not covered; belongs to the epichlorohydrin entry |
| Ethylene to ethylene chlorohydrin, then ethylene oxide | **Historical.** 75 % of ethylene oxide in 1950, then displaced by direct oxidation (11, p. 150) | Rejected: obsolete |

**The route is in decline.**

- Dow's 2025 annual report records the shutdown of a PO and propylene glycol plant at Freeport (12, p. 44).
- China's 2024 catalogue restricts chlorohydrin PO plants (9, p. 87). It also lists the *lime* step for elimination with the date 31 December 2025, except where fresh water is at most 15 t and waste residue at most 100 kg per tonne of product (9, p. 110, item 3).
- A market report puts the route at 15.3 % of Chinese PO capacity in 2025, down from nearly 60 % in 2015 (13).

Which plants run today, and with which base, is **OPEN**. An entry would describe a legacy route for comparison, not a recommended new plant.

**Why caustic is the reference.** An open patent gives a complete feed list and yield for the caustic step (4, 6:64 to 7:29), while no equally complete lime example was found. The base also matches the library: electrolysis makes two moles of NaOH per mole of chlorine, which is what the route needs (14, 1:52–67). `chlor-alkali-1` could supply both. This choice does not rest on lower impact: the chloride load is the same with either base.

## Process and boundary

```text
 propylene ─┐
 chlorine ──┼─► HYPOCHLORINATION ─► PCH liquor, 4.1 wt% ─► SAPONIFIER + ─► crude PO ─► DISTILLATION ─► PO
 water ─────┘         │             (with dissolved HCl)   STEAM STRIPPER                   │
                      ▼                                       ▲       │                     ▼
                vent (propylene)             caustic or lime ─┤       ▼           dichloropropane,
                                                       steam ─┘   chloride brine  ethers, water cut
                                                                  to treatment
```

1. **Hypochlorination.** Chlorine dissolves in water to hypochlorous and hydrochloric acid, and the former adds to propylene (11, p. 150). The tower runs at about 50 °C (11, p. 150). Chlorohydrin is kept below 6 % to limit by-products (11, p. 151).
2. **Saponification and stripping.** Base neutralises the hydrochloric acid and closes the ring. In the reference example the liquor and caustic enter at 90 °C and leave the stripper at 105 °C and pH 12 (4, 7:4–18). PO must leave quickly, because it hydrolyses to propylene glycol (4, 1:15–33).
3. **Distillation.** Water and by-products are removed from the crude oxide (11, p. 151). Conditions are **OPEN**.
4. **Brine treatment.** The organics must be removed before discharge or reuse. Performance is **OPEN**.

**Inside:** the four steps, lime slaking in the comparison case, vent scrubbing and PO storage.

**Outside:** production of propylene, chlorine, caustic and lime; steam raising; concentration of the brine for reuse; use or destruction of DCP and the ethers; PO derivatives.

**In:** propylene, chlorine, water, base, steam. **Out:** PO, DCP, other chlorinated organics, vent gas and the chloride brine.

## Screening balance per tonne of propylene oxide

**Inputs**

| Input | Value | Basis |
| --- | --- | --- |
| Propylene to products, mol% | PCH 90.9, DCP 6.5, dichloroisopropyl ether 1.5, dichloropropanol 0.9, trichloropropane 0.1, chloroacetone 0.1 | Tubular reactor fed with chlorine gas (3, 39:1–16). Read as shares of propylene (**ASSUMED**). They add up to 100.0 |
| PCH in the liquor | 4.14 wt% | *Calculated* from the same run: 140 ml/min of water (taken as 140 g), 3 g/min of propylene and 5.06 g/min of chlorine (3, 38:66 to 39:1), assuming complete conversion |
| Propylene converted | 97.8 % | Tower alone, Comparative Example 1 (2, Table 1). The rest leaves in the vent (**ASSUMED**) |
| PCH to PO | 98.5 % | Example 1 (4, 7:21–24). Used for lime too (**ASSUMED**) |
| Rest of the PCH | Propylene glycol | **ASSUMED**; see the check below |
| PO recovered in distillation | 99 % | **ASSUMED** |
| Caustic | 50 wt% NaOH, 1.3 % excess | Example 1 (4, 6:64 to 7:2); excess *calculated* |
| Lime | 10 % milk, 10 % excess | Milk (11, p. 151), read as wt% Ca(OH)2 (**ASSUMED**); excess (15, 2:42–46) |
| Live steam | 1.24 kg/kg PO, plus 27.6 kg per tonne of liquid | Example 1 (4, 7:8–29): 13.5 kg/h in all, of which 7.5 kg/h stays uncondensed. Second term *calculated*; scaling to other strengths **ASSUMED** |

Dichloropropanol, trichloropropane and chloroacetone are counted as leaving unchanged, so their small base demand is left out (**ASSUMED**). All water ends in the brine. Molar masses use rounded IUPAC atomic weights (16).

**Reactions**

- C3H6 + Cl2 + H2O → C3H7ClO (PCH) + HCl
- C3H6 + Cl2 → C3H6Cl2 (DCP)
- 2 C3H6 + 2 Cl2 + H2O → C6H12Cl2O (ether) + 2 HCl
- C3H7ClO + NaOH → C3H6O (PO) + NaCl + H2O
- HCl + NaOH → NaCl + H2O

**Result** (*calculated*, kg per tonne of PO)

| In | Caustic | Lime | Out | Caustic | Lime |
| --- | ---: | ---: | --- | ---: | ---: |
| Propylene | 836 | 836 | **Propylene oxide** | **1,000** | **1,000** |
| Chlorine | 1,392 | 1,392 | DCP | 143 | 143 |
| Water to the reactor | 38,131 | 38,131 | Dichloroisopropyl ether | 25 | 25 |
| NaOH (100 %) | 1,460 | – | Other chlorinated organics | 27 | 27 |
| CaO (100 %) | – | 1,111 | Propylene in the vent | 18 | 18 |
| Water with the base | 1,460 | 13,572 | PO lost in distillation | 10 | 10 |
| Live steam | 2,446 | 2,771 | **Brine** | **44,502** | **56,589** |
| **Total** | **45,725** | **57,813** | **Total** | **45,725** | **57,812** |

Differences of 1 kg are rounding. The brine is found by difference, and a separate count of its water, salt, excess base and glycol gives the same mass. This shows that the arithmetic closes, not that a plant performs this way.

## The defining feature: the chloride brine

| Per tonne of PO (*calculated*) | Caustic | Lime |
| --- | ---: | ---: |
| Brine, t | 44.5 | 56.6 |
| Dissolved salt, t | 2.11 NaCl | 2.00 CaCl2 |
| Salt in the brine, wt% | 4.7 | 3.5 |
| **Chloride ion, t** | **1.28** | **1.28** |
| Excess base, kg | 19 NaOH | 133 Ca(OH)2 |
| Propylene glycol, kg | 20 | 20 |
| Fresh water, t | 39.6 | 51.7 |

**About 92 % of the chlorine fed leaves as dissolved chloride** (1,277 of 1,392 kg, *calculated*). The other 8 % is in DCP and the other chlorinated organics. None of it is in the product.

**Reported magnitude**

- A 1985 patent gives 2 t of calcium chloride in 43 t of waste water, with 0.1–0.2 t of DCP, per tonne of PO (17, 1:48–52). The balance gives 2.00 t of salt and 0.143 t of DCP. Its larger lime brine follows from slaking all lime with fresh water; at 6 wt% PCH it falls to 43.7 t.
- Another patent, citing a 1978 article, gives more than 40 kg of water per kg of PO (3, 3:36–46).
- The EU reference document gives about 40 t of waste water and 2 t of salt, as recorded in `propylene-oxide-1` (`DESIGN.md`, SRC-3). It was not re-read: the publisher's site was unavailable on 2026-12-29.

**Dilution sets the volume, not the salt** (*calculated*)

| PCH in the liquor, wt% | Brine, caustic (t) | NaCl (wt%) | Brine, lime (t) | CaCl2 (wt%) |
| ---: | ---: | ---: | ---: | ---: |
| 2.2, tower with tubular stage (2, 12:53–56) | 81.0 | 2.6 | 93.1 | 2.1 |
| 4.14, base case | 44.5 | 4.7 | 56.6 | 3.5 |
| 5 | 37.4 | 5.6 | 49.4 | 4.0 |
| 6, upper limit (11, p. 151) | 31.6 | 6.7 | 43.7 | 4.6 |

Selectivity is held constant in this table, although it falls as strength rises. A design needs a sourced link between the two (**OPEN**).

**Consequences**

- The lime case would need about 71 % less fresh water to reach China's 15 t limit (*calculated*: 1 − 15 / 51.7), so water reuse is not optional there.
- **Biological treatment does not remove chloride.** It leaves with the water unless the brine is reused.
- **Reuse is possible in principle for NaCl only.** The brine is too dilute for direct use in chlorine cells (17, 1:53–64) and carries organics. The energy to concentrate and clean it is **OPEN**.
- **Diaphragm-cell liquor raises the salt.** With liquor of 11.5 % NaOH and 14.8 % NaCl (4, 7:33–38), the brine carries 3.98 kg of NaCl per kg of PO made, of which 1.88 kg came with the liquor (*calculated* from Example 2).
- **Adsorbable organic halogen (AOX): actual load OPEN.** German rules build a site's AOX limit from a value of 3.0 mg/l for waste water of PO, epichlorohydrin and butylene oxide production (18, part D, paragraph 2, no. 1). At 44.5 m³ that is about 134 g per tonne of PO (*calculated*, taking 1 t as 1 m³). It is a permitting figure, not a measurement.
- **Chemical oxygen demand, lime grit and sludge: OPEN.**

## Checks and sensitivity

- **Base.** Example 1 feeds 105.8 mol/h of PCH and 111.4 mol/h of HCl against 220.0 mol/h of NaOH, an excess of 1.3 %. Its 6,045 g/h of PO is 98.4 % of theory, against 98.5 % stated (*calculated* from 4, 6:64 to 7:24).
- **Glycol does not explain the lost PCH.** About 0.004 % glycol in the discharge (4, 7:16–18) is only 0.1 % of the PCH, but 1.5 % is missing (*calculated*). The balance books all of it as glycol, so 20 kg/t is an upper estimate. The true fate is **OPEN**.
- **Selectivity.** The tower alone gave 95.1 % PCH (2, Table 1, Comparative Example 1). With all by-product counted as DCP (**ASSUMED**), propylene falls to 799 kg, chlorine to 1,316 kg and DCP to 103 kg per tonne; chloride falls only to 1.25 t (*calculated*). The patent is inconsistent for its Example 1: 95.5 % in the text (2, 12:57–59) and 96.5 % in Table 1.
- **Older plant data are higher.** US figures of 1980 give 0.94 t of propylene, 1.59 t of chlorine and 1.09 t of lime per tonne (11, Fig. 4.58, p. 154), against 0.84, 1.39 and 1.11 t here. A design should test this range.
- **The stoichiometric minimum** is 725 kg of propylene, 1,221 kg of chlorine and 1.22 t of chloride per tonne (*calculated*). Better selectivity cannot remove the brine.

## Energy

- **Live steam** to the saponifier and stripper is about 2.4 t per tonne of PO (*calculated* above). It assumes feeds already at 90 °C, which the hot brine is meant to provide in part (4, 6:7–9).
- **Feed preheating, PO distillation, pumping and brine treatment: OPEN.** The single 1980 process-energy figure (11, Fig. 4.58, p. 154) is labelled as electricity and its scope is unclear, so it is not used.
- **Chlorine and caustic** carry most of the upstream electricity and should link to `chlor-alkali-1`.

## Library links for a later entry

| Stream | Candidate | Remark |
| --- | --- | --- |
| Propylene | `propylene-pdh-1` | Polymer grade; the route accepts less pure gas (2, 2:14–20) |
| Chlorine and caustic | `chlor-alkali-1` | Membrane cells, so its caustic brings little salt |
| Lime | `lime-1`, `hydrated-lime-1` | Comparison case only |
| Brine | `utility-wwtp` | **Does not fit as it is:** a municipal-type plant that passes chloride through; tolerance to this salt level is **OPEN** |
| Calcium chloride brine | [Calcium chloride](741-calcium-chloride.md) | Possible outlet; the brine is far more dilute than that brief's feed |
| DCP and ethers | `chlorinated-residue-incineration-1` | Built for other residues; a different feed mix needs its own balance |
| Method | `epichlorohydrin-1` | Hypochlorinator and saponifier with lime |

## Safety and environment

**Not assessed.** A design must cover at least:

- chlorine and propylene in one reactor, with control of their ratio and of the vent composition;
- PO, with a flash point of −37 °C and IARC group 2B (`propylene-oxide-1`, `DESIGN.md`, SRC-5), and exposure to the chlorohydrins and chlorinated ethers, whose limits are **OPEN**;
- corrosion by wet chlorine and hydrochloric acid. One patent proposes titanium lined with fluoropolymer, and a fluoropolymer chlorine nozzle because titanium reacts with chlorine (2, 10:29–37).

## Open items before a process folder

1. A plant operating today, with its capacity and base.
2. PCH selectivity against liquor strength and temperature, for a stated reactor type.
3. A lime saponifier example with yield, steam and solids.
4. PO distillation: vapour–liquid data, by-product cuts and specification.
5. Brine organics, AOX, oxygen demand and treatment performance; energy to reuse the salt.
6. Outlet of DCP and the ethers: sale, chlorine recovery or incineration.
7. Heat of reaction and the vent rate and composition.

**Stop rule:** if items 1 and 5 cannot be sourced, keep this route as a comparison inventory for `propylene-oxide-1` and do not build a plant model.

## Sources

US patents were read as page scans or from their text layer. Only facts are restated.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | PubChem, [1-Chloro-2-propanol, CID 31370](https://pubchem.ncbi.nlm.nih.gov/compound/31370), section Use and Manufacturing, Consumption Patterns, read 2026-12-29 | Use as intermediate | US government database; the entry comes from a contributed record |
| 2 | [US 7,157,609 B2](https://patents.google.com/patent/US7157609B2/en) (2007), Process for producing propylene chlorohydrin | Tower, selectivity, conversion, materials | US patent |
| 3 | [US 5,532,389](https://patents.google.com/patent/US5532389A/en) (1996), Process for preparing alkylene oxides | Full product split, low-chloride variant, brine volume | US patent. Values it takes from an encyclopedia are not used |
| 4 | Bartholome, E. et al. (1975), [US 3,886,187](https://patents.google.com/patent/US3886187A/en), Continuous manufacture of propylene oxide from propylene chlorohydrin | Saponifier examples, yield, steam | US patent |
| 5 | chemeurope.com (2004), [Dow adjusts its nameplate propylene oxide production capability in Germany](https://www.chemeurope.com/en/news/37965/dow-adjusts-its-nameplate-propylene-oxide-production-capability-in-germany.html) | Stade capacity and technology | Copyrighted company news; facts only |
| 6 | Spyra, T. (3 July 2024), [The potential ban of PO chlorohydrin](https://chemicalmarketanalytics.com/insights/potential-ban-of-po-chlorohydrin/), Chemical Market Analytics | Chinese peak | Copyrighted; one fact |
| 7 | desRosiers, P. E. (1981), [Evaluation of propylene oxide manufacturing, Tuzla](https://downloads.unido.org/ot/47/92/4792243/10001-15000_11439.pdf), UNIDO project YUG 78/006 | Lime plant at Tuzla, caustic at Freeport | UNIDO fair-use policy with credit; facts only |
| 8 | Echemi (25 October 2024), [Dow plans to close Texas PO facility](https://www.echemi.com/cms/2102826.html), citing S&P Global | Freeport capacity | Copyrighted; one fact, second-hand |
| 9 | National Development and Reform Commission of China, [Guidance catalogue for industrial restructuring, 2024 edition](https://www.shantou.gov.cn/attachment/0/125/125760/2395472.pdf), copy of the Shantou city government, in Chinese | Restriction, elimination entry and its limits | Government document; own translation |
| 10 | Technip Energies (2021), [Epicerol flysheet](https://www.ten.com/sites/energies/files/2021-03/Flysheet_Epicerol.pdf) | Scale of the glycerol route | Copyrighted; one fact |
| 11 | Gaines, L. L., Shen, S. Y. (1980), [Energy and materials flows in the production of olefins and their derivatives](https://www.osti.gov/servlets/purl/7013430), Argonne National Laboratory, ANL/CNSV-9, section 4.3.2.2 | Process outline, older consumptions, ethylene oxide history | US Department of Energy report |
| 12 | Dow (2026), [2025 annual report](https://s23.q4cdn.com/981382065/files/doc_financials/2025/ar/Dow-2025-Annual-Report_final.pdf) | Freeport shutdown | Copyrighted; one fact. It does not name the route |
| 13 | SunSirs (10 June 2026), [Propylene oxide industry](https://www.sunsirs.com/uk/detail_news-33548.html) | Share of Chinese capacity | Copyrighted; read through a summary, one fact |
| 14 | [US 10,883,184 B2](https://patents.google.com/patent/US10883184B2/en) (2021), Method and apparatus for treatment of effluents from production plants of epoxy compounds | Chlorine to caustic ratio | US patent |
| 15 | [US 5,453,204](https://patents.google.com/patent/US5453204A/en) (1995), Treatment of hydrolyzer systems in propylene oxide production | Excess alkali | US patent, citing older literature not read here |
| 16 | Prohaska, T. et al. (2022), [Standard atomic weights of the elements 2021](https://doi.org/10.1515/pac-2019-0603), Pure Appl. Chem. 94, 573 | Molar masses | Facts only |
| 17 | Nielsen, K. A. (1985), [US 4,560,451](https://patents.google.com/patent/US4560451A/en), Electrolytic process for the production of alkene oxides | Waste water, salt and DCP per tonne; limits of brine reuse | US patent |
| 18 | German Waste Water Ordinance, [Annex 22](https://www.gesetze-im-internet.de/abwv/anhang_22.html), in German | AOX basis | Official text |

The encyclopedia entries named in the issue were not opened, and no value from them or from a licensed database is used.
