# Silicon tetrachloride

Sourcing brief for [#1695](https://github.com/ChemE-as-Code/process-library/issues/1695), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. No process ID is reserved. Calculation maturity and review are **not assessed**, and no design is approved.

**Recommendation.** Take chlorination of lump metallurgical silicon with dry chlorine as the reference route: a fixed bed, a quench with recycled liquid product, dry removal of iron chloride, a wash with liquid product, condensation and distillation to a technical grade. The library already has concept producers of both feeds, and the route brings in no carbon and forms no carbon monoxide.

## Route comparison

Reaction enthalpies are calculated here at 298 K, per mol of SiCl4 vapour, from the formation enthalpies in S9.

| Route | Reaction and heat | What the open source shows | Decision |
| --- | --- | --- | --- |
| Silicon or ferrosilicon | Si + 2 Cl2 → SiCl4, −663 kJ/mol | S1, columns 1–4 and Example 1: continuous lump bed with product quench and wash. S2, description: silicon and chlorine or HCl at 260–1200 °C, gas cooled to 40–130 °C, then filtered. | **Reference**, with silicon metal. Ferrosilicon is a feed variant. |
| Silicon carbide, chlorine only | SiC + 2 Cl2 → SiCl4 + C, −591 kJ/mol | S3, Example 1: shaft furnace on an 18 h chlorine and 4 h air cycle, because carbon fills the bed. | Not selected: cyclic operation, and 71 kg of carbon residue per tonne of SiCl4 (calculated). |
| Silicon carbide, oxygen in the chlorine | SiC + 2 Cl2 + ½ O2 → SiCl4 + CO, −702 kJ/mol | S4, column 5 and Example 2: 0.2 mol O2 per mol Cl2. Solid residue is 10–15 % of the charge, against 50–60 % in conventional operation. | Best alternative if low-grade carbide is cheap. Adds a CO off-gas. |
| Silica sand and carbon | SiO2 + 2 C + 2 Cl2 → SiCl4 + 2 CO, +27 kJ/mol | S5, Example 4: fluidised bed near 2800 °F (about 1540 °C) with resistance heating and a little carbide, 97.5 % yield on chlorine. S6, Example: arc-heated bed, about 220 lb/h of SiCl4. | Not selected: needs heat at high temperature, and forms 330 kg CO per tonne of SiCl4 (calculated). |
| By-product of methylchlorosilane synthesis | No dedicated reaction | S7, description: SiCl4 and trimethylchlorosilane form a nearly equimolar azeotrope at about 54.5 °C. Changing the pressure does not help in practice; distillation with a nitrile splits it. | Not a primary route. An allocation input to a later variant. |

The heat of the silica route is small at 298 K, but the solids and gas must also be heated to reaction temperature. The 298 K value is therefore not a furnace duty.

Tetrachloride from trichlorosilane and polysilicon plants, and its hydrogenation back to trichlorosilane, stay with [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148).

**Why silicon metal and not ferrosilicon.** S1 describes commercial ferrosilicon with 89–91 % Si, 6–7 % Fe and 2–3 % Al. That feed gives about 14 times more metal chloride than silicon metal (calculated below), and the library has no high-silicon ferrosilicon producer. Ferrosilicon may still win on cost, which is not assessed here.

## Boundary and basis

| Item | Value | Status |
| --- | --- | --- |
| Capacity | 10 kt/a of SiCl4 in 8000 h/a, 1250 kg/h | **ASSUMED**. S1's example makes 345 kg/h of chlorosilanes. |
| Geography | Generic EU site next to a chlorine producer | **ASSUMED** |
| Product | Technical grade liquid, at least 99.5 wt% SiCl4, dry, under nitrogen | **ASSUMED**; no open specification was found |
| Silicon | Lump, wt%: Si 99.27, Fe 0.48, Al 0.20, Ca 0.05 | Product of `silicon-metal-1`. Lump size is open. |
| Chlorine | Dry gas, 400 kPa(a) | Product of `chlor-alkali-1`. The balance takes it as pure. |

**Inside:** silicon charging, chlorination, quench, iron chloride removal, wash and slurry separation, condensation, distillation, recovery of SiCl4 from the slurry, and scrubbing of the vent.

**Outside:** silicon and chlorine production, final treatment of residues, hydrogenation to trichlorosilane, flame hydrolysis, glass and fibre manufacture, transport.

**Grades.** The gate stops at technical grade. Semiconductor and fibre grades are later finishing modules:

- Fibre grade: S8 treats the liquid with a little water, so that the silica gel formed takes up impurities, and then refluxes it. In its example trichlorosilane fell from 2526 to 25 ppm and iron from 12 to 1 ppb, both by weight. About 170 mL of 1800 mL SiCl4 was lost to the gel, 9 % (calculated).
- Hydrolysis alone raised the hydroxyl impurities in that example from 2 to 90 ppm. The reflux step brought them back to 3 ppm, so the two steps belong together.
- Boron and phosphorus halides: S8 mentions adsorption on dried activated silica gel as earlier practice. No removal data were collected.

## Process concept

1. Charge dry lump silicon through a lock onto a grate. Feed chlorine from below, mixed with recycled SiCl4 vapour as a diluent. In S1's Example 1 the diluent prevents sintering of a 1.5 m ferrosilicon bed at about 1300 °C.
2. Spray liquid SiCl4 into the top of the reactor. S1's example cools the gas to about 280 °C, so that iron chloride leaves as a solid in a cyclone.
3. Wash the gas with circulating liquid SiCl4 in a venturi (about 53 °C in S1's example). This collects aluminium chloride and titanium tetrachloride with the remaining dust. S2's jacketed cooler and filter at 60–80 °C is the dry alternative.
4. Wash the gas in a packed column with clean product, condense it, and return part of the condensate as quench and wash liquid.
5. Distil the net product to remove light gases and heavier chlorides such as hexachlorodisiloxane.
6. Dry the slurry, recover its SiCl4, and send the metal chlorides to hydrolysis or disposal. Scrub the vent for chlorine and HCl.

S1's example feeds **hydrogen chloride**, not chlorine, although its text and claim 14 also cover chlorine. It uses 300 kg/h of diluent vapour and about 1200 kg/h of quench liquid for 345 kg/h of product. These flows must not be scaled to this case: chlorine releases more heat per mol of silicon and forms no hydrogen.

S1 gives 672 °C as the upper limit for the quenched gas. The normal boiling point of FeCl3 in S9 is about 316 °C, so the example's 280 °C is the safer target until the iron chloride vapour pressure is checked.

## Balance per tonne of SiCl4

No open yield was found for silicon with chlorine, so this is the **stoichiometric bound**: all silicon leaves as product, all metals are fully chlorinated, and there is no excess chlorine, vent or slurry loss (all **ASSUMED**).

- Si + 2 Cl2 → SiCl4
- 2 Fe + 3 Cl2 → 2 FeCl3
- 2 Al + 3 Cl2 → 2 AlCl3
- Ca + Cl2 → CaCl2

| kg per t SiCl4 | In | Out |
| --- | ---: | ---: |
| Silicon metal | 166.524 | |
| Chlorine | 837.674 | |
| SiCl4 | | 1000.000 |
| FeCl3 | | 2.322 |
| AlCl3 | | 1.646 |
| CaCl2 | | 0.231 |
| **Total** | **1004.198** | **1004.198** |

The total agrees to 0.001 kg, the rounding of the entries. Element balances, in kg:

- Si: 165.308 in the metal, 165.308 in SiCl4.
- Cl: 837.674 in, and 834.692 + 1.522 + 1.313 + 0.147 = 837.674 out in the order of the table.
- Fe 0.799, Al 0.333 and Ca 0.083, each equal in and out.

At 1250 kg/h this is 208 kg/h of silicon and 1047 kg/h of chlorine. The reaction heat alone, for solid silicon and chlorine gas to SiCl4 **vapour** at 298 K, is 3.90 MJ/kg, about 1.35 MW. It is not the plant's cooling duty: the product leaves as a liquid, so its condensation heat must be removed as well. Total heat rejection, including the quench and wash recycles and distillation, stays open until the heat balance proposed as the next deliverable is made. Heat recovery is open too.

**Sensitivities (calculated, not predictions)**

- *Silicon loss.* Each 1 % of the silicon feed lost unreacted as dust or grate residue adds about 1.7 kg of silicon metal per tonne.
- *Ferrosilicon.* With Si 90.5, Fe 7.0 and Al 2.5 wt% (**ASSUMED** inside S1's ranges), the bound is 182.7 kg of alloy and 877.0 kg of chlorine, giving 37.1 kg FeCl3 and 22.6 kg AlCl3. Metal chlorides rise from 4.2 to 59.7 kg.
- *Oxygen in the chlorine.* `chlor-alkali-1` delivers chlorine with 1.8 vol% O2. If all of it oxidised silicon, it would use 6.1 kg of silicon and form 13 kg of silica per tonne. Where the oxygen really goes is unknown.

## Library links

Checked on this branch: `coverage.yaml` and the process manifests list no silicon tetrachloride producer. None of the links below is implemented, and all fits are **unconfirmed**.

| Process | Possible role | To confirm |
| --- | --- | --- |
| `silicon-metal-1` | Silicon supplier; this case takes about 7 % of its 3000 kg/h | Lump size, fines, titanium, boron and phosphorus |
| `chlor-alkali-1` | Chlorine supplier; about 8 % of its 100 kt/a | Oxygen and moisture limits |
| `methylchlorosilanes-1` | By-product SiCl4 supplier | Its model has no SiCl4; its light silanes cut would need an added azeotrope split |
| `silicon-carbide-1` | Feed for the carbide variant | Suitability of its lower grade |
| `quartz-sand-1` | Sand for the silica variant | Purity and particle size |

Possible consumers are the open candidates for synthetic amorphous silica [#1236](https://github.com/ChemE-as-Code/process-library/issues/1236), fused silica [#1363](https://github.com/ChemE-as-Code/process-library/issues/1363), optical fibre [#985](https://github.com/ChemE-as-Code/process-library/issues/985), silicon nitride [#1471](1471-silicon-nitride-powder.md) and polysilicon [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148). `ferric-chloride-1` and `aluminium-chloride-anhydrous-1` make the pure chlorides; the mixed residue here is not credited against them.

## Hazards

- Chlorine is toxic and oxidising. SiCl4 reacts violently with water and releases HCl, so feeds, nitrogen and equipment must be dry, and vents need an alkaline scrubber.
- Loss of quench or diluent can overheat the bed and grate. Chlorine feed should trip on both.
- Hot dry chlorine attacks steel. Materials for the reactor, quench zone and cyclone are open.
- Solid aluminium and iron chlorides block coolers and filters (S2), and release HCl when opened to moist air.
- The carbide and silica variants add carbon monoxide.

## Weakest numbers and open questions

1. **Yield and chlorine slip.** No open value for silicon with chlorine. The balance is a lower bound on feed use.
2. **Reactor heat removal.** Bed temperature, diluent and quench flows for chlorine are unsourced. Total heat rejection, with condensation, is not calculated. A heat balance comes first.
3. **By-products.** Hexachlorodisilane and hexachlorodisiloxane rates are unknown.
4. **Product specification, capacity and site** are ASSUMED.
5. **Residue.** The amount of SiCl4 left in the slurry, and the disposal route, are open.
6. **Utilities.** No open figures for power, cooling, refrigeration, steam or nitrogen per tonne were found.
7. **Property data.** Vapour–liquid equilibrium of SiCl4 with Cl2, HCl, TiCl4 and Si2OCl6 is needed, with vapour pressures of FeCl3 and AlCl3. An ideal liquid model is a starting assumption only.

**Next deliverable:** a block flow diagram of the reference route with a heat balance over the reactor, quench and product condensation. Accepting this brief and updating the Project fields remain with the maintainer. No automatic progression to 3D.

## Source register

| ID | Source | Read status and use |
| --- | --- | --- |
| S1 | [US 3 878 291 A](https://patents.google.com/patent/US3878291A/en), Keller et al., Degussa, 1975 | Description, Example 1 and claims read; columns 1–4 checked on the scan. Feed composition, process sequence and example conditions. |
| S2 | [US 4 130 632 A](https://patents.google.com/patent/US4130632A/en) | Abstract and description read. Temperature ranges and dry separation. |
| S3 | [US 2 739 041 A](https://patents.google.com/patent/US2739041A/en), Andersen, Stauffer, 1956 | Full text read. Carbide cycle, Example 1. |
| S4 | [US 2 843 458 A](https://patents.google.com/patent/US2843458A/en), Beattie et al., Cabot, 1958 | Description read; columns 5–6 checked on the scan. Oxygen co-feed, Example 2. |
| S5 | [US 3 173 758 A](https://patents.google.com/patent/US3173758A/en), Secord, Cabot, 1965 | Description read; columns 5–6 checked on the scan. Example 4 only: the solids use in Examples 1 and 3 needs about 9 % more chlorine than they report feeding. |
| S6 | [US 3 010 793 A](https://patents.google.com/patent/US3010793A/en), Secord, Cabot, 1961 | Full text read; the Example checked on the scan. |
| S7 | [US 2 388 575 A](https://patents.google.com/patent/US2388575A/en), Sauer and Reed, General Electric, 1945 | Passages on the azeotrope and nitrile distillation read in the machine text. The temperature agrees with [US 2 381 139 A](https://patents.google.com/patent/US2381139A/en). |
| S8 | [US 4 282 196 A](https://patents.google.com/patent/US4282196A/en) | Description and example read. Partial hydrolysis and reflux. |
| S9 | [`chemicals`](https://github.com/CalebBell/chemicals) Python package (MIT) | Atomic weights, the FeCl3 boiling point and its WEBBOOK formation enthalpies in kJ/mol: SiCl4 gas −662.75, SiC −71.55, SiO2 quartz −910.86, CO −110.53. |
| S10 | [Silicon Compounds, Inorganic, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a24_001), Sections 3.1–3.3, pp. 619–624 | **Not accessed** for this brief. Scope pointers come from the issue text; no values used. |

**Reuse.** S1–S8 are United States patents, cited for facts restated in our own words; no text, tables or drawings are copied. S10 is not openly licensed and supplies no number. Library data come from the manifests and design notes of the processes named.
