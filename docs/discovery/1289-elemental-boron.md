# Elemental boron by magnesium reduction of boric oxide

[Issue #1289](https://github.com/ChemE-as-Code/process-library/issues/1289) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Proposed, unreviewed discovery brief · priority P3.** No process ID, tier or maturity is
assigned. The selected product is amorphous boron powder with 90–92 wt% B. The selected route is
the batch reduction of boric oxide with magnesium (the Moissan process), followed by grinding and
hydrochloric acid leaching. Numbers in square brackets refer to the [source register](#source-register).
Every other number is marked ASSUMED, calculated or OPEN.

## What is settled and what is not

- **Route:** a US government profile names it the most widely used commercial process for boron and
  gives 90–92 % B for its product [1, p. 127].
- **Theoretical need:** 3.220 kg B₂O₃ and 3.373 kg Mg per kg of **fully reduced** elemental boron
  (calculated). The product is sold on **total assayed** boron, which is a
  [different basis](#two-boron-bases).
- **Boric oxide is charged in excess**, about three times the theoretical amount for this grade.
  In the idealised stoichiometric case, 32 % of the charged boron is reduced and 68 % stays in the
  slag (calculated). These are not bounds on the assayed boron recovered. How much slag boron is
  recovered strongly affects the boron demand of the plant.
- **Actual boron recovery, production yield, utilities, emissions and plant capacity:** OPEN. The
  best evidence is one worked patent example that made 11 kg of powder.

## Product

The product is the **element** (B, CAS 7440-42-8), sold as an amorphous powder. "Boron" in trade
statistics usually means borates, which are sold by their B₂O₃ content; the element itself has few
commercial uses [2].

| Item | Proposed limit | Evidence |
| --- | --- | --- |
| Boron | 90–92 wt% | SB Boron 90 [3]; Höganäs Grade II is at least 90.0 % [4] |
| Magnesium | at most 6.0 wt% | Grade II [4]; SB Boron 90 allows up to 8 % [3] |
| Oxygen | at most 4.5 wt% | Grade II [4] |
| Water-soluble boron | at most 0.5 wt% | [3], [4] |
| Insoluble in hydrogen peroxide | at most 1.0 wt% | Grade II [4]; SB Boron 90 below 0.5 % [3] |
| Moisture | at most 0.5 wt% | [3], [4] |
| Nitrogen | at most 0.3 wt% | Grade II [4] |
| Mean particle size | at most 0.8 µm | Grade II [4]; SB Boron 90 at most 1 µm, by another method [3] |
| Packing | 15 kg steel drum with polyethylene liner | Grade II [4] |

### Two boron bases

| Basis | Meaning | Used for |
| --- | --- | --- |
| **Fully reduced boron** | Boron in oxidation state zero, formed by the ideal reaction | Theoretical requirement, idealised charge balance, reaction heat |
| **Total assayed boron** ("contained boron") | All boron found in the powder: free element plus boron bound in magnesium borides, borates, oxides and suboxides | Product limits, reference flow, patent recoveries |

So 90 % B does not mean 90 % free element. We read the producers' limits as total boron (ASSUMED);
their assay methods, and the split between free and bound boron, are OPEN. **Reference flow:** 1 kg
of total assayed boron, which is 1.111 kg of powder at exactly 90.0 % B.

A laboratory study started from magnesium-reduced powder close to this grade: 90.18 % B, 5.67 % Mg
and 4.15 % O, with the acid-insoluble phases Mg₂B₂O₅ and MgB₄ [5, p. 228]. It would meet the three
matching limits above.

**Not this product:**

| Product | Where it is covered |
| --- | --- |
| Boron carbide, B₄C | [#746 brief](746-boron-carbide.md) |
| Boron nitride, BN | [#747 brief](747-boron-nitride.md) |
| Ferroboron and boron master alloys | [#1592 brief](1592-ferroboron-boron-master-alloys.md) |
| Titanium diboride, TiB₂ | [#1467 brief](1467-titanium-diboride.md) |
| Boric acid, the upstream feed | [#772 brief](772-boric-acid.md) |
| Boron halides | [#1290](https://github.com/ChemE-as-Code/process-library/issues/1290) |
| Boron of 95 % and above, crystalline or ¹⁰B-enriched boron | Different grades; the 95 % grade is an [optional extension](#optional-extension-to-95) |

## Route comparison

| Route | Evidence | Decision |
| --- | --- | --- |
| B₂O₃ with magnesium, acid leach | Most widely used commercially; 90–92 % B [1, p. 127] | **Selected** |
| Same, with chemical upgrading | Raises boron to 95–97 % [1, p. 127]; two patents give conditions [6], [7] | Extension |
| Boron trihalide reduction, or decomposition of halides or hydrides | For boron above 99.9 % [1, p. 127] | Not selected: another product, needs a halide chain |
| Electrolysis of KBF₄ in molten KCl–KF | Named as a method [1, p. 127]; commercial use OPEN | Not selected |

## Deployment evidence

| Evidence | What it shows | What it does not show |
| --- | --- | --- |
| US profile, 2010 [1, p. 127] | The route is commercial and is linked to the 90–92 % grade | Any single plant's flowsheet |
| Same profile [1, p. 131] | Eagle-Picher (Quapaw, Oklahoma) and SB Boron (Franklin Park, Illinois) listed as US manufacturers of boron | Route, capacity, or whether they still operate |
| SB Boron product pages [3] | A maker's 90–92 % grade, with argon used in all reactive stages; manufacture stated at Bellwood, Illinois | The reductant. The home page is dated 2014, and the site differs from the one in [1] |
| Höganäs data sheet, August 2025 [4] | Three grades on sale (at least 95, 90 and 86 % B) in lots of up to 600 kg | The route. Magnesium limits of 0.8 to 12 % suggest magnesium reduction, which is our inference |

**Status: the route is commercially demonstrated; no named plant is confirmed as using it.**
Current operation, capacity and annual output of any site are OPEN.

Not deployment evidence: the example in [6] (113 kg of charge) and the runs in [7] are patent
examples, and the calcination study [5] is laboratory work. An Italian laboratory made about 50 g
from freeze-dried boric oxide [8, p. 4].

## Process boundary

| Step | Inside the boundary | Crosses the boundary |
| --- | --- | --- |
| Feed preparation | Dry storage, weighing and mixing of B₂O₃ and Mg powder | In: boric oxide, magnesium |
| Reduction | Batch steel vessel, ignition, reaction and cooling under argon | In: argon, ignition energy. Out: vent gas, heat, spent vessel or liner |
| Comminution | Breaking, crushing, wet ball milling | In: water, electricity |
| First acid leach | Hot hydrochloric acid, filtration | In: hydrochloric acid, steam. Out: acid liquor with MgCl₂ and boric acid; hydrogen-bearing vent |
| Second leach and wash | Fresh acid, then water until chloride and soluble boron are low | In: acid, water. Out: wash liquor (reused in the first leach, ASSUMED) |
| Finishing | Vacuum drying, deagglomeration, screening, assay, packing under dry conditions | Out: packed boron; off-grade powder returns to the leach (ASSUMED) |
| Liquor treatment | Boric acid crystallisation, drying and fusion to B₂O₃ for recycle; scrubbing of vents | In: neutralising agent, steam. Out: MgCl₂-bearing bleed, filter solids |

**Purchased:** boric oxide, magnesium, hydrochloric acid, argon, neutralising agent, water, fuel or
steam, electricity and packaging. Boric acid can replace boric oxide if the fusion furnace
is sized for it.

**Outside:** borate mining and boric acid manufacture, [magnesium smelting](787-primary-magnesium.md),
hydrochloric acid manufacture, final wastewater treatment by others, and use of the powder.

**Conditions found.** All are from patent or laboratory work, not from a plant.

| Step | Value |
| --- | --- |
| Reduction | 150 lb B₂O₃ and 100 lb Mg in a thin-walled drum, lit locally with a torch; about 12 min to complete, then cooled overnight [6, col. 3, l. 43–58] |
| Grinding | Crushed below ½ inch, wet ball milled for 2 h; 90 % through 200 mesh [6, col. 3, l. 60–64] |
| First leach | 100 °C for 2 h, acid at 1.2 times the amount needed for all the magnesium [6, col. 3, l. 69–74] |
| Alternative leach | Boiling 1:1 technical hydrochloric acid for several hours, water wash, then both repeated [7, col. 3, l. 23–32] |

The patent example used ammonia as cover gas and then needed flotation to remove boron nitride
[6, col. 2, l. 57–59; col. 4, l. 20–24]. Its powder held 0.5 % nitrogen, above the 0.3 % limit
proposed here. Argon is therefore selected and flotation is left out.

## Co-products and waste

| Stream | Proposed treatment | Status |
| --- | --- | --- |
| Boric acid from the liquor | Internal recycle as B₂O₃, no credit | Shown in the patent example [6]; use in a present plant OPEN |
| Magnesium chloride liquor | Waste to treatment. A saleable brine would need its boron removed first | Outlet and boron limit OPEN |
| Unleached solids and filter residue | Waste; contain borates and borides | Amount OPEN |
| Vent from reduction | Dust filter, then scrubber | Composition OPEN |
| Vent from leaching | Scrubbed for HCl and kept outside the flammable range | Hydrogen amount OPEN |
| Steel vessels or liners | Reuse or scrap | Life OPEN |

There is **no saleable co-product** in the base case.

## Reaction and theoretical requirement

Reduction: **B₂O₃ + 3 Mg → 2 B + 3 MgO**

Leaching of the magnesia: **MgO + 2 HCl → MgCl₂ + H₂O**

Atomic weights in g/mol: B 10.81, O 15.999, Mg 24.305, H 1.008, Cl 35.45 [9]. So B₂O₃ is 69.617,
MgO 40.304, HCl 36.458, MgCl₂ 95.205, H₂O 18.015 and H₃BO₃ 61.831.

Per **1 kg of fully reduced elemental boron**, at 100 % reaction and 100 % recovery: 1000 / 10.81 = 92.507 mol B,
which needs 46.253 mol B₂O₃ and 138.760 mol Mg (all calculated).

| Reduction | kg | Calculation |
| --- | ---: | --- |
| B₂O₃ in | 3.220 | 46.253 × 69.617 / 1000 |
| Mg in | 3.373 | 138.760 × 24.305 / 1000 |
| **In** | **6.593** | |
| B out, fully reduced | 1.000 | basis |
| MgO out | 5.593 | 138.760 × 40.304 / 1000 |
| **Out** | **6.593** | |

If the feed is boric acid, 5.720 kg H₃BO₃ gives the 3.220 kg of B₂O₃ and releases 2.500 kg of water.
Dissolving the MgO takes 10.118 kg HCl (100 % basis) and gives 13.211 kg MgCl₂ and 2.500 kg water.

**These are idealised stoichiometric results, not consumption figures.** On the basis of total
assayed boron they mean different things:

- **Magnesium: 3.373 kg is not an absolute minimum.** Boron that stays bound to oxygen in the powder
  counts in the assay but was not fully reduced, so it needs less magnesium. Magnesium held in
  borides, or lost unreacted, raises the need.
- **Boron: 3.220 kg B₂O₃ holds exactly 1 kg of boron in any form.** It is therefore the least net
  boron input per kg of assayed boron, by conservation. Recycle and other boron feeds count in it.

*Size of the effect in one sample (calculated from the assay in [5]).* If all 4.15 % oxygen were
bound to boron, the powder would need 0.070 kg less Mg per kg of assayed boron (2.1 % of 3.373 kg).
If all 5.67 % magnesium were held as boride, it would need 0.063 kg more. The real split between
phases is OPEN, and one laboratory feed powder sets no limit for a product.

Actual magnesium and boric oxide consumption per kg of assayed boron is **OPEN**.

## Effect of the charge ratio

The theoretical B₂O₃ to Mg mass ratio is 0.955 (calculated). Practice uses more boric oxide.

| Charge ratio, kg B₂O₃/kg Mg | Reported result after acid leaching | Idealised share of charged boron fully reduced per pass (calculated) |
| ---: | --- | ---: |
| 1 | Upgradeable, but the reaction is quite violent [6, col. 1, l. 57–62] | 95 % |
| 1.5 | About 87 % B, free of suboxides; upgradeable to 95 % [6, col. 1, l. 25–28 and 50–57] | 64 % |
| 2 | 89.1 % B, 7.8 % Mg [7, col. 3, l. 19–36] | 48 % |
| 3 | About 90 % B, with suboxides; upgradeable only to 92 % [6, col. 1, l. 20–25 and 45–49] | 32 % |

The last column is 0.9548 divided by the ratio. It assumes that magnesium is the limiting reactant,
that it is used only to form fully reduced boron and MgO, and that nothing is lost.

**It is not a ceiling on assayed boron recovery.** At ratio 3 the ideal split is 32 % reduced and
68 % left in the slag. The powder can also keep some of that unreduced boron as borate, oxide or
suboxide, and the assay counts it. Recovery of assayed boron could then exceed 32 %, and the slag
share could fall below 68 %. Incomplete reaction, borides and losses act the other way. The
**actual recovery and slag share at ratio 3 are OPEN**.

**Selected ratio: 3** (ASSUMED for the 90–92 % grade). A second patent also reports that the
literature finds the highest purity near this ratio [7, col. 2, l. 62–66]. The idealised balance per
kg of **fully reduced** boron, with full use of the magnesium, no bound boron in the product and no
losses, is (calculated):

| Stream | In, kg | Out, kg |
| --- | ---: | ---: |
| B₂O₃ (3.220 reacted + 6.898 excess) | 10.118 | – |
| Mg | 3.373 | – |
| HCl, no excess | 10.118 | – |
| Net water consumed (5.355 to boric acid − 2.500 from MgO) | 2.855 | – |
| B, fully reduced | – | 1.000 |
| MgCl₂ | – | 13.211 |
| H₃BO₃ in the liquor | – | 12.253 |
| **Total** | **26.464** | **26.464** |

The excess is 2.14 mol B₂O₃ per 3 mol MgO. The slag must therefore be modelled as magnesium
borates with some glassy boric oxide, not as magnesia. Its phases and how fast they dissolve are
OPEN. The table assumes that all of it dissolves. It is a consistency check, not a plant balance.

## Yield evidence from the patents

These figures are **calculated** by us from reported masses and boron assays, so they count **total
assayed boron**, including any bound boron. They are not reduction yields or plant yields, and they
belong to other charge ratios than the selected one, so none is used as a design value.

| Case | Basis | Assayed boron ÷ ideal reduced boron from the magnesium | Assayed boron ÷ boron charged |
| --- | --- | ---: | ---: |
| [6], ratio 1.5, after first leach and flotation | 27.61 lb at 86.75 % B = 23.95 lb B, from 100 lb Mg and 150 lb B₂O₃ | 80.8 % | 51.4 % |
| [6], same batch after upgrading | 24.24 lb at 95.10 % B = 23.05 lb B | 77.7 % | 49.5 % |
| [7], ratio 2, after leaching | Solid is about 10 % of the charge, at 89.1 % B | about 90 % | about 43 % |

In the ideal reaction, 100 lb Mg gives 29.65 lb of fully reduced boron, which is the divisor in the
first ratio. That ratio compares two bases, so it is an index and 100 % is not a strict limit. The
second ratio counts only the B₂O₃ in the reduction charge. The recovery of assayed boron at ratio 3,
and its recovery through drying, screening and packing, are OPEN.

**Boron recycle in [6].** The boron-bearing liquors were neutralised with 246.9 lb of sodium
tetraborate pentahydrate. Cooling to 30 °C gave 645 lb of boric acid, and 13.8 lb was bought as
make-up [6, col. 3, l. 75 to col. 4, l. 18]. Together these make 370.9 lb B₂O₃ (calculated), against
357.1 lb used in the reduction and in the upgrading melt. The borate was therefore the main boron
feed. This loop includes the upgrading melt, so it cannot be scaled directly to the 90–92 % grade.

## Energy

**Reaction heat (calculated).** With formation enthalpies of −1273.5 kJ/mol for solid B₂O₃ [10] and
−601.6 kJ/mol for MgO [11], the reaction at 25 °C gives 3 × (−601.6) + 1273.5 = **−531.3 kJ/mol**,
or −24.6 MJ per kg of fully reduced boron. Heat from borate formation is not included.

| Charge ratio | Idealised heat released per kg of charge, MJ (calculated) |
| ---: | ---: |
| 0.955 | 3.73 |
| 1.5 | 2.92 |
| 3 | 1.82 |

The excess boric oxide dilutes the heat, so the ratio sets safety as well as purity and yield. The
reduction needs only ignition. Energy goes to the wet end: leaching, washing, evaporation, drying
and boric acid fusion. In [6] the pulp, first leach and melt extraction took 4,274 lb of water, or
185 kg per kg of assayed boron in the refined powder (calculated); part of that belongs to the upgrading step.

**Electricity, steam, fuel, argon and cooling per kg are OPEN.** No metered plant data were found.

## Emissions and hazards

- **Carbon dioxide:** the reaction forms none. Emissions come from fuel and purchased power, and
  their amounts are OPEN. Magnesium smelting is upstream and may dominate the footprint; this is
  not quantified here.
- **Fast exothermic reaction:** batch size, mixing and remote ignition need a hazard study before
  any design. This brief gives no safe charge size.
- **Hydrogen:** unreacted magnesium gives Mg + 2 HCl → MgCl₂ + H₂, or 0.083 kg H₂ per kg Mg
  (calculated). The amount of unreacted magnesium is OPEN.
- **Boranes:** acid on magnesium borides may release toxic boron hydrides. The review comment in
  the issue flags this hazard. No measured amount was found: OPEN.
- **Powder:** fine boron and magnesium are combustible dusts. Explosion limits are OPEN.
- **Health:** the Höganäs sheet classes its Grade II as toxic to reproduction, category 1B, H360FD [4].
- **Water:** boron and chloride in the bleed need limits from a permit. None was found.

## Optional extension to 95 %

The 95 % grade is a different product with its own reference flow. It starts from a charge ratio of
about 1.5, because boron suboxides formed at ratio 3 do not dissolve in the melt
[6, col. 1, l. 28–39].

| Method | Conditions | Result |
| --- | --- | --- |
| Molten boric oxide leach | 7.5 kg B₂O₃ per kg crude, 800 °C, 2 h; hot water, then 12 % HCl [6, col. 4, l. 44–57] | 86.75 → 95.10 % B; 11.15 → 2.24 % Mg |
| Fluoride roast | 100 % KBF₄ and 100 % KHF₂ by mass of crude, 1000 °C, about 40 min, then acid [7, col. 4, run F] | 89.1 → 97.0 % B; 7.8 → 0.7 % Mg |
| Calcination with B₂O₃ (laboratory) | 800 °C, 4 h; water, then HNO₃–HCl [5, pp. 228–229, 232–233] | 90.18 → 97.34 % B; 5.67 → 0.96 % Mg |

The first method kept 96 % of the assayed boron in the crude (calculated from [6]). Its product passes 95 %
B but not the 0.8 % magnesium limit of Höganäs Grade I [4]. The fluoride roast meets that limit but
adds a fluoride waste stream. Which method any producer uses is OPEN.

## First model

Model one batch campaign: mixing, sealed argon vessel, crusher and mill, two-stage acid leach,
filters, vacuum dryer, and a boric acid recovery loop with a bleed. Report boron, magnesium and
chloride balances separately, and track free and bound boron as separate components.

Data needed first, in order of effect:

1. Recovery of assayed boron at ratio 3 under argon, with free and bound boron in the powder and a
   slag analysis.
2. Boron recovered from the acid liquor, and the bleed composition.
3. Acid excess, wash water and evaporation duty.
4. Metered steam, electricity and argon use.
5. Plant capacity, batch size and cycle time.
6. A producer's confirmation of the route.

## Encyclopedia record

| Record | Status |
| --- | --- |
| Kirk-Othmer, "Boron, Elemental", Jansen, [10.1002/0471238961.0215181510011419.a01.pub3](https://doi.org/10.1002/0471238961.0215181510011419.a01.pub3), online 15 April 2011 | Latest of three versions found in Crossref (earlier: December 2000 and April 2003). Only bibliographic data were read; **chapter text and sections not reviewed** |
| Ullmann, "Boron and Boron Alloys", [10.1002/14356007.a04_281](https://doi.org/10.1002/14356007.a04_281) | Named in the issue; not read for this brief |

No value here was taken from either chapter. The profile [1] cites the 2003 Kirk-Othmer version for
its route description and purities, so it is not fully independent of that chapter. The patents
[6] and [7] are independent evidence for the reaction, the leach and the purities.

## Source register

Sources were read on 31 December 2026. Only facts are used, in our own words and tables.

| No. | Source | Used for |
| --- | --- | --- |
| 1 | ATSDR, [Toxicological Profile for Boron, chapter 5](https://www.atsdr.cdc.gov/toxProfiles/tp26-c5.pdf), printed pp. 127 and 131 | Commercial route, purities, manufacturers |
| 2 | USGS, [Mineral Commodity Summaries 2026, Boron](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-boron.pdf) | Trade meaning of "boron" |
| 3 | SB Boron Corporation, [SB Boron 90](https://www.sbboron.com/sb_90.html) and [home page](https://www.sbboron.com/) | Grade, argon, site |
| 4 | Höganäs, [data sheet PD-4031, issue 3, 8 August 2025](https://chinafytarget.hoganas.com/globalassets/downloads/stc/pd-4031.pdf) | Grade limits, packing, lot size, hazard class |
| 5 | Lv, Cao and Wu, *J. Min. Metall. Sect. B* 60 (2) (2024) 227–234, [PDF](https://jmmab.com/download/2024/2/1450-53392400022L.pdf) | Crude assay, laboratory upgrading |
| 6 | Mazza, Sawyer and Baier, [US 2,866,688](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2866688) (1958) | Charge ratio, worked example, recycle |
| 7 | Kroll, Nies and Fajans, [US 2,893,842](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2893842) (1959) | Second worked example, fluoride roast |
| 8 | Vignolo et al., [arXiv:1405.4112](https://arxiv.org/abs/1405.4112) | Laboratory comparison |
| 9 | CIAAW, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | Atomic weights |
| 10 | NIST Chemistry WebBook, [boron oxide](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1303862&Units=SI&Mask=2), CODATA value | Formation enthalpy |
| 11 | NIST Chemistry WebBook, [magnesium oxide](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1309484&Units=SI&Mask=2), CODATA value | Formation enthalpy |

**Not reached:** the Höganäs product page and a Rose Mill company page refused automated access
(HTTP 403), and a TÜBİTAK magazine article on the Turkish producer Pavezyum timed out. Their content
is OPEN.
