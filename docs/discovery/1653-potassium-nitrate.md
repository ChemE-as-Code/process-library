# Potassium nitrate · defined brief for #1653

[Issue #1653](https://github.com/ChemE-as-Code/process-library/issues/1653) · P3 · parents
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · `potassium-nitrate` is a candidate name,
not a reserved process ID. No maturity or review is claimed. **Acceptance of this brief by a person is still open.**

**Proposal.** Make crystalline fertiliser-grade potassium nitrate (KNO₃) from potassium chloride (KCl) and ammonium
nitrate (NH₄NO₃), with solid ammonium chloride (NH₄Cl) as co-product. The two salts crystallise in turn from one
circulating liquor. A patent gives a complete balance for this loop [1].

**Boundary.** Nitric acid is outside, because it is already contained in the purchased ammonium nitrate. Melting
and prilling are outside too: the product is dried crystals.

**Main weakness.** No usable plant energy figure was found for this route. The heat demand below is calculated.

Numbers in brackets refer to the source register at the end. "Calculated" values are our own arithmetic.

## Route alternatives

Amounts are stoichiometric, in kg per tonne of pure KNO₃ (calculated).

| Route | Feeds | Conditions from open sources | Chloride leaves as | Decision |
|---|---|---|---|---|
| **A. Double decomposition** KCl + NH₄NO₃ → KNO₃ + NH₄Cl | KCl 737, NH₄NO₃ 792 | KNO₃ crystallised at 40 °C, NH₄Cl at 60 °C under about 150 mmHg (20 kPa) [1] | 529 NH₄Cl, solid | **Reference** |
| B. Nitric acid with solvent extraction KCl + HNO₃ → KNO₃ + HCl | KCl 737, HNO₃ 623 | About 15 °C with 60 % acid; amyl alcohol takes up the acids [2] | 361 HCl, as 13 to 15 % acid [2] | Main alternative |
| C. Nitric acid with chlorine formation 3 KCl + 4 HNO₃ → 3 KNO₃ + Cl₂ + NOCl + 2 H₂O | KCl 737, HNO₃ 831 before recovery | Column with a base at 75 to 125 °C [4] | 234 Cl₂ and 216 NOCl; up to 351 Cl₂ if all NOCl is converted | Later variant |
| D. Ion exchange, K⁺ from KCl and NO₃⁻ from HNO₃ | KCl 737, HNO₃ 623 | Product liquor of only 20 to 25 % KNO₃ must be evaporated [5] | Dilute chloride; one plant discharges 3 m³/t of CaCl₂ solution [6] | Benchmark for energy |

Conversion of sodium nitrate with KCl, and of calcium nitrate with potassium sulfate (gypsum co-product), were not
compared in depth. The issue notes name both routes, and sodium and calcium nitrate have their own candidate issues.

**Why route A**

- It has the best open data: feeds, products, recycle, water and temperatures for a closed cycle [1].
- The chloride leaves as a dry salt. There is no hydrochloric acid, chlorine or extraction solvent on site.
- Both feeds have a library entry.
- It is in industrial use. A patent text says most Chinese producers use it and credits the French company Auby with
  the first development [7].

**What speaks against it.** Each tonne brings about half a tonne of NH₄Cl. It suits chloride-tolerant crops such as rice [1],
but a Russian patent text calls its market demand low [8]. If NH₄Cl cannot be sold, route B or C should be
reconsidered.

**Notes on the other routes**

- **B.** The first plant started at Haifa in 1968. Its acid by-product had only 5 to 8 % HCl and needed
  multiple-effect evaporation. An improved version adds tributyl phosphate to recover the nitric acid [2].
  This answers the issue's question on the solvent: C₄ and C₅ alcohols, recycled after washing with water [2, 3].
- **C.** NOCl can be oxidised with more nitric acid to chlorine and NO₂, and the NO₂ returned to nitric acid
  production [9]. Severe corrosion is the known difficulty [4].
- **D.** An IFA conference paper of 1998 treats ion exchange as the general route outside Chile [5].

## Basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of dried crystals, 99.0 % KNO₃, 0.8 % NH₄NO₃, 0.2 % KCl, dry basis | ASSUMED |
| Resulting nutrients | 14.0 % N, 46.2 % K₂O, 0.95 g chloride per kg | calculated |
| Chloride limit | below 30 g/kg dry matter to be called "poor in chloride" in the EU | sourced [10] |
| Capacity | 50 000 t/a (6.25 t/h) | ASSUMED; a Spanish plant on this route is reported at 15 804 t/a [11] |
| Operating time | 8 000 h/a | ASSUMED; the Spanish plant runs with the season [11] |
| Geography | generic European site | ASSUMED |
| KCl feed | 98.63 % KCl, as in `potassium-chloride-1`; the rest taken as NaCl | purity from the library; the NaCl ASSUMED |
| NH₄NO₃ feed | 95 % solution, delivered hot | ASSUMED; delivery as a solution avoids handling the solid [12] |
| Technical grade | above 99.0 % KNO₃ [7]; needs recrystallisation | outside, later variant |

**Inside:** feed dissolving, KNO₃ cooling crystalliser, centrifuge, reslurry wash and dryer, NH₄Cl evaporator-crystalliser,
centrifuge and dryer, liquor and condensate loops, liquor purge, dust collection, vacuum
system, and the coolers and condensers with their cooling-water piping.

**Outside, but linked:** potassium chloride, ammonium nitrate with its ammonia and nitric acid, steam, electricity,
cooling-water supply, use of NH₄Cl and treatment of the purge. **Outside:** melting, prilling, coating, bagging and transport.

**Cooling water** crosses the boundary as a utility. The plant takes it from a site network and returns it warmer. The
cooling tower or river intake, circulation pumps, make-up, blowdown and water treatment belong to that network and are
outside. An inventory therefore records the cooling duty and links it to a cooling-water supply. This water never
mixes with the process, so it is not in the mass balance. The "make-up water" there is process water only.

## Process blocks

1. **Dissolve KCl** in the warm NH₄Cl mother liquor and add water, at 60 °C [1].
2. **Crystallise KNO₃** by cooling to 40 °C. The patent notes that river water can do the cooling [1]. The raw
   crystals hold only 93 % KNO₃, because ammonium nitrate enters the crystal [1].
3. **Purify.** Reslurry at 25 °C with water and a little KCl, centrifuge and wash. The patent reports pure KNO₃ after
   this step, and the liquor returns to block 1 [1]. Then dry. In warm seasons cooling water may not reach 25 °C, so
   this step may need chilled water. That is open.
4. **Add ammonium nitrate** to the KNO₃ mother liquor at 60 °C [1].
5. **Evaporate and crystallise NH₄Cl** at 60 °C, centrifuge, wash and dry. The liquor returns to block 1 [1].
6. **Purge** some liquor to remove sodium.

**Colder crystallisation is a trade-off** (calculated from Examples II and III of [1], per tonne of contained KNO₃):

| KNO₃ crystallisation | Circulating liquor | Water evaporated |
|---|---:|---:|
| 40 °C | 9.4 t | 1.49 t |
| 0 °C | 2.8 t | 2.08 t |

There is no catalyst. The exchange is limited by solubility, not by reaction rate. Conversion per pass is set by the
circulating liquor, and overall yield by the purge.

## Mass balance per tonne of product

**Check of the source.** Example II of [1], with the ammonium nitrate use corrected by Example V, takes in
1171 KCl + 1256 NH₄NO₃ = 2427 parts and gives 1587 KNO₃ + 840 NH₄Cl = 2427 parts. This agrees with the
stoichiometry within 0.1 %.

**Assumptions for our balance**

- Molar masses: KCl 74.551, NH₄NO₃ 80.043, KNO₃ 101.103, NH₄Cl 53.491 kg/kmol.
- All NaCl leaves with the purge, which holds 5 % NaCl. ASSUMED.
- The rest of the purge has the composition of the NH₄Cl mother liquor in Example I of [1]: 17.9 % NH₄Cl, 18.3 % NH₄NO₃,
  32.0 % KNO₃ and 31.7 % water.
- Dust and other losses are zero, and the dried products hold no water. ASSUMED.

**Arithmetic, kg**

| Step | Calculation | Result |
|---|---|---:|
| Purge | 10.86 / 0.05 | 217.3 |
| KNO₃ in the purge | 217.3 × 0.95 × 0.3203 | 66.1 |
| KNO₃ formed | 990.0 + 66.1 | 1056.1 |
| KCl needed | 1056.1 × 0.73738 + 2.0 | 780.8 |
| KCl feed | 780.8 / 0.98628 | 791.6 |
| NaCl in the feed | 791.6 − 780.8 | 10.86 |
| NH₄NO₃ needed | 1056.1 × 0.79170 + 8.0 + 37.8 (purge) | 882.0 |
| NH₄NO₃ solution | 882.0 / 0.95 | 928.4 |
| NH₄Cl to sale | 1056.1 × 0.52908 − 37.0 (purge) | 521.8 |
| Make-up water | 65.5 (purge) − 46.4 (with NH₄NO₃) | 19.1 |

The purge depends on the feed and the feed on the purge, so the first six lines were solved together.

**Overall balance, kg per 1000 kg of product**

| In | kg | Out | kg |
|---|---:|---|---:|
| KCl feed (780.8 KCl, 10.9 NaCl) | 791.6 | KNO₃ product | 1000.0 |
| NH₄NO₃ solution, 95 % | 928.4 | NH₄Cl co-product | 521.8 |
| Make-up water | 19.1 | Liquor purge | 217.3 |
| **Sum** | **1739.1** | **Sum** | **1739.1** |

**Residual: 0.0 kg (0.00 %).** The balance closes because it is built from stoichiometry and assumed losses. It is not
a measured plant yield.

**Fate of the chloride.** Of the 371.3 kg of chloride that enters as KCl, 345.8 kg leave with NH₄Cl, 24.5 kg with the purge and
1.0 kg with the product. The NaCl adds 6.6 kg, which goes to the purge.

**The purge matters.** It carries 66 kg of KNO₃ and lowers the potassium yield to 93.5 %. At 10 % NaCl it would be half as
large. It is a chloride-bearing NK solution, so sale as a liquid fertiliser is an option. Its destination is open.

**At 50 000 t/a** (calculated): 39 600 t/a of KCl feed, 44 100 t/a of ammonium nitrate (as 100 %) and 26 100 t/a of NH₄Cl.

## Energy

**Route A, calculated.** The loop evaporates 1.4858 × 1056.1 = 1569 kg of water from block 1, plus 46 kg from the feed
solution: **1616 kg per tonne**. The latent heat of pure water at 60 °C is 2608.8 − 251.2 = 2358 kJ/kg, from the
saturation enthalpies in [14]. This gives **3.8 GJ/t, or 1058 kWh/t**.

| Evaporator | Steam, t per t product | Status |
|---|---:|---|
| Single effect | about 1.9 | 0.85 t of water per t of steam ASSUMED |
| Two effects | about 0.95 | 1.7 t of water per t of steam ASSUMED; a two-effect layout is described in [12] |

These figures leave out boiling-point rise, heats of crystallisation, reheating of the liquor, dryers and vacuum
ejectors.

**Cooling duty, calculated.** Condensing the vapour of a single effect gives about 3.8 GJ/t to the cooling water, or about
91 t of water per tonne at a 10 K rise (ASSUMED). With two effects it is about half. Cooling of the KNO₃ crystalliser
comes on top and is not yet calculated.

**No reliable open figure was found for electricity or dryer fuel in route A.**

**Published figures, for context only**

| Source | Figures per t KNO₃ | Why not used |
|---|---|---|
| Spanish plant, route A [11, Table S1] | 5.97 t steam, 4 200 kWh electricity, 1 260 kWh natural gas | The feeds do not fit the stated unit, see below |
| Jordanian plant, route D [6] | 174.5 kWh electricity, 51 kg heavy fuel oil (2.1 GJ at the paper's 40.5 MJ/kg) | Another route; includes nitric acid made on site |
| Ion exchange in general, route D [5] | 6 GJ in total | Another route; model value from 1998 |

**Why the Spanish inventory is set aside.** It lists 0.5176 kg of KCl and 0.6947 kg of 80 % NH₄NO₃ for 1 kg of KNO₃. Both amounts
suffice for only 0.70 kg (calculated). The paper says that about half of the KNO₃ is sold mixed with NH₄Cl, so the unit may include
mixed product. Its electricity cost over 30 years also gives only about 0.01 €/kWh with this consumption (calculated).
The authors should be asked before any use.

## Overlap with the library

| Entry | What it covers | What it leaves out |
|---|---|---|
| [`coverage.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) | **Gap:** no potassium nitrate entry, and no process folder makes it | everything |
| [Tier-0 estimate](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml) `potassium-nitrate-potassium-chloride-nitric-acid` | Route B at stoichiometry: 0.737 kg KCl and 0.623 kg HNO₃ per kg, with ASSUMED 1.0 kWh steam heat and 0.1 kWh electricity | Route A, HCl credit or treatment, solvent, losses |
| `potassium-chloride-1` | KCl from sylvinite, 1.2 Mt/a | Any conversion of KCl. Can supply this process |
| `ammonium-nitrate-1` | Prilled ammonium nitrate, 500 kt/a | Sale of its internal 95 % solution, which this brief would need |
| `nitric-acid-1` | 60 % nitric acid | Any nitrate salt. Upstream here; direct feed for routes B to D |
| `sodium-nitrite-1` | Sodium nitrite, with sodium nitrate | Potassium salts |
| `chlorine-from-hcl-1` | Chlorine from anhydrous HCl | Dilute acid, as route B makes it |
| `npk-fertilizers-1` | Compound fertiliser in which some KNO₃ forms | Separate KNO₃ |

The issue also names [#1601](https://github.com/ChemE-as-Code/process-library/issues/1601) as related. We did not read it for
this brief. No child issue is proposed. An open Tier-0 estimate for made-for-purpose NH₄Cl exists in
[`chemicals-feeds-w7.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-feeds-w7.yaml). It could serve
for a substitution check, not as this plant's burden.

**Reusable parts:** crystalliser, centrifuge and dryer from `potassium-chloride-1`; vacuum evaporation from
`ammonium-nitrate-1`.

## Hazards, wastes and materials

Points without a number are our engineering judgement and need a safety review.

- **Oxidisers.** KNO₃ and ammonium nitrate feed fires. Keep fuels, oils and organic additives away from dryers and stores.
- **Ammonium nitrate with chloride.** Chloride makes ammonium nitrate less stable. The library's
  [`ammonium-nitrate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ammonium-nitrate-1/DESIGN.md) keeps
  chlorides below 300 ppm for this reason, while this liquor is rich in chloride by design. Temperature, acidity, dry-out
  and backflow into the ammonium nitrate supply are the first questions of a hazard study.
- **NOx.** Decomposing nitrate liquor releases nitrogen oxides. Only in route C are they a normal process stream,
  because NOCl and NO₂ form there and are recycled [9]. Ion exchange (route D) only swaps ions in solution and
  forms no NOx itself. NOx at a route D site comes from other units: a nitric acid plant, or the digestion of phosphate
  rock in nitric acid. The Jordanian plant has both, and adds urea to the digester to reduce NOx [6].
- **Security.** In the EU, KNO₃ is a reportable explosives precursor; ammonium nitrate and nitric acid are restricted
  above concentration limits [13].
- **Air and water.** KNO₃ and NH₄Cl dust from dryers, ammonia from warm liquor, and nitrate, ammonium and chloride in the
  purge. No emission figures were found.
- **Materials.** Warm chloride and nitrate liquor can pit stainless steel. The alloy is open. Routes B and C are harsher because they add
  free acid; PVC with stabilised solvent is reported for route B [2].

## Property model

Components: K⁺, NH₄⁺, Na⁺, Cl⁻, NO₃⁻ and water, with solid KNO₃, NH₄Cl, KCl, NH₄NO₃ and NaCl. An electrolyte activity
model (Pitzer or electrolyte NRTL) with solid-liquid equilibrium is suggested. It must also describe NH₄NO₃ in the KNO₃
crystal, which an ideal pure-solid model misses. The diagram in [1] covers 0 to 60 °C, but the patent calls it
illustrative, so it must not be used as solubility data.

Route B would also need liquid-liquid data for water, HCl, HNO₃ and amyl alcohol.

## Weakest numbers and open questions

| Weak number | Effect |
|---|---|
| NaCl in the purge (5 %, ASSUMED) | sets potassium yield and waste volume |
| Heat demand (calculated, no plant check) | likely the largest utility |
| Electricity and dryer fuel (no value) | inventory cannot be completed |
| Example balance of a 1971 patent | not known to be a plant measurement |
| Product purity after one reslurry | sets the washing step and the water balance |

**Questions for the reviewer**

1. Is NH₄Cl a sellable co-product at the chosen site? If not, should route B or C lead?
2. Is ammonium nitrate available as a hot solution, or only as prills?
3. Are 50 000 t/a and the 99.0 % grade acceptable?
4. How should burdens be shared between KNO₃ and NH₄Cl: by mass, nutrient content or price?

**Next deliverable:** one block flow diagram of route A with this balance as its stream table. A solubility model for the
K-NH₄-Cl-NO₃-water system comes next, since it decides liquor circulation, purge and steam. An inventory should wait
for electricity and dryer data.

## Source register

Read online on 2026-12-28 in the parts named. Only facts are used, in our own words, with no text, table or figure
copied. Patents are used as technical literature; freedom to operate was not assessed.

1. L. J. Beckham, Allied Chemical, [US 3,595,609 A](https://patents.google.com/patent/US3595609A/en) (1971). Read:
   description, Examples I to VI. Open; the text is machine-read, with some errors. Patent text not reused.
2. Haifa Chemicals, [US 4,364,914 A](https://patents.google.com/patent/US4364914A/en) (1982). Read: description, Table 1,
   Examples 1 to 5. Open; facts only.
3. A. Baniel, R. Blumberg, [US 2,894,813 A](https://patents.google.com/patent/US2894813A/en) (1959). Read: first part of the
   description, on solvents and washing. Open; facts only.
4. H. A. Beekhuis, [US 3,214,240 A](https://patents.google.com/patent/US3214240A/en) (1965). Read: description, Example I.
   Its examples add nitric oxide, so NOCl rather than chlorine is the main gas. Open; facts only.
5. G. Kongshaug, [Energy Consumption and Greenhouse Gas Emissions in Fertilizer
   Production](https://www.fertilizer.org/wp-content/uploads/2023/01/1998_ifa_marrakech_kongshaug.pdf), IFA Technical
   Conference, Marrakech, 1998. Read: summary, section 6.4. Open PDF, no open licence seen; facts only.
6. A. Al-Refaie, N. Lepkova, [Applying Cleaner Production Methodology and the Analytical Hierarchical
   Process](https://www.mdpi.com/2227-9717/13/9/2815), *Processes* 13 (2025) 2815. Read: section 4, on the production line,
   energy and waste. CC BY 4.0. It gives several differing production totals; we cite its per-tonne values.
7. Hunan Danhua, [CN 105060317 A](https://patents.google.com/patent/CN105060317A/en) (2015). Read: background, in machine
   translation. Open; facts only.
8. A. L. Olifson, N. N. Kapustinskii, [RU 2739569 C1](https://patents.google.com/patent/RU2739569C1/en) (2020). Read: background,
   in machine translation. Open; facts only.
9. Enichem Agricoltura, [US 4,776,930 A](https://patents.google.com/patent/US4776930A/en) (1988). Read: background. Open; facts only.
10. Regulation (EU) 2019/1009, [Annex III](https://www.legislation.gov.uk/eur/2019/1009/annex/III), Part I, point 9. Read in the
    UK-hosted copy; check against EUR-Lex before a product claim.
11. H. Leiva and others, [Sustainable Potassium Nitrate Production Through Industrial Symbiosis
    Approach](https://doi.org/10.3390/su17093866), *Sustainability* 17 (2025) 3866. Read: sections 3 and 4, Table 5,
    supplement Tables S1 and S2. CC BY 4.0. Its impact results use ecoinvent and are not used here.
12. Yunnan Eurochem, [CN 109437250 B](https://patents.google.com/patent/CN109437250B/en) (2020). Read: description, in machine
    translation. Open; facts only.
13. Regulation (EU) 2019/1148, [Annexes I and II](https://www.legislation.gov.uk/eur/2019/1148/annexes/2020-12-31). Read in the
    UK-hosted copy as of 31 December 2020; later changes not checked.
14. NIST Chemistry WebBook, SRD 69, [saturation properties of water at 60 °C](https://webbook.nist.gov/cgi/fluid.cgi?Action=Data&Wide=on&ID=C7732185&Type=SatP&Digits=5&THigh=60&TLow=60&TInc=1&RefState=DEF&TUnit=C&PUnit=MPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa*s&STUnit=N%2Fm).
    Read: enthalpy of liquid and vapour. Free to read; two values used as facts.

**Pointer, no number used:** [Nitrates and Nitrites](https://doi.org/10.1002/14356007.a17_265), Ullmann's Encyclopedia, section 2.
Known here only through the notes in the issue. Paywalled; not reusable.
