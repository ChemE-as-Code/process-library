# Sulfonyl hydrazide blowing agents

Sourcing brief for [#1605](https://github.com/ChemE-as-Code/process-library/issues/1605), under
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. No process ID is
reserved. Calculation maturity and review are **not assessed**. Nothing here is an operating
instruction. **ASSUMED** marks a proposal without a source; *calculated* marks our own arithmetic.
Numbers in square brackets refer to the source register.

## Decision

| Item | Proposal |
| --- | --- |
| Reference product | 4-methylbenzenesulfonyl hydrazide (p-toluenesulfonyl hydrazide, **TSH**, C7H10N2O2S, CAS 1576-35-8) |
| Route | p-Toluenesulfonyl chloride (TsCl) and aqueous hydrazine at or below 40 °C, with caustic soda added during the reaction [1] |
| Why this product | `p-toluenesulfonyl-chloride-1` and `hydrazine-1` already make both organic and nitrogen feeds. The other two members need a chloride the library does not make |
| Why this base | It needs about 1 mol hydrazine per mol chloride and leaves sodium chloride, not ammonium chloride, in the wastewater |
| Main open risk | The safe drying temperature. The patent's 60 °C ceiling is not supported by the calorimetry lead below |

Two variants stay named, outside the reference case:

- **Benzenesulfonyl hydrazide (BSH)** needs benzenesulfonyl chloride. It has the best-documented
  recipe, including a pilot batch [1, Examples I and VI].
- **4,4'-Oxybis(benzenesulfonyl hydrazide) (OBSH)** needs 4,4'-oxybis(benzenesulfonyl chloride),
  made from diphenyl ether and chlorosulfonic acid [3]. It has two reacting groups per molecule
  and decomposes at a higher temperature (about 160 °C against about 110 °C for TSH [5]), so its
  drying limit must be set separately.

## Overlap check

`coverage.yaml`, the chemicals registry and the process manifests hold none of the three products.
`azodicarbonamide-1` (#1526) is the other hydrazine-based blowing agent and explicitly excludes
this family. Hydrazine (#141) is upstream. Rubber compounding (#1231) and foamed plastics (#1006)
are downstream users. No child issue is proposed.

## Route alternatives

R is the tolyl group, C7H7.

| Acid binder | Net reaction | Hydrazine fed, mol per mol SO2Cl | Evidence |
| --- | --- | ---: | --- |
| Excess hydrazine | RSO2Cl + 2 N2H4 → RSO2N2H3 + N2H5Cl | 2 minimum; 2.0 in [3], 2.1–2.4 preferred in [4] | OBSH only |
| Ammonia | RSO2Cl + N2H4 + NH3 → RSO2N2H3 + NH4Cl | 1.025 | TSH at 30 °C for 5 h, 81% of theory at 96% assay [2, Example 4] |
| **Caustic soda** | RSO2Cl + N2H4 + NaOH → RSO2N2H3 + NaCl + H2O | 1.00 | Toluene grade, about 550 parts from 591 parts of chloride [1, Example III] |

- The ammonia result is lower than it looks. Correcting for assay gives 77% TSH on chloride
  (*calculated*). The feed ratios are those of Examples 1 and 2, to which Example 4 refers.
- For caustic, 550 parts is 95% of theory (*calculated*). The patent calls the yield close to 100%
  and gives no assay, and it does not name the toluene isomer.
- Both bases also attack the sulfonyl chloride. Ammonia can form the sulfonamide, and caustic can
  form the sulfonate. This is why the order of addition matters.
- Reject excess hydrazine for the reference: half of an expensive, toxic feed leaves as its salt.
  Keep ammonia as the fallback if caustic hydrolysis proves worse at scale.

## Reference sequence

Batch, stirred, atmospheric, liquid with suspended solids. No catalyst.

1. **Charge** dilute hydrazine and most of the water, then cool. The BSH pilot batch started at
   about 58 °F (14 °C) and used ice as part of the water [1, Example VI].
2. **First half of the chloride**, dosed as fast as cooling allows, near 40 °C at most [1]. Half of
   the hydrazine becomes hydrazinium chloride.
3. **Second half of the chloride and the caustic**, in two separate simultaneous streams, so that
   neither meets the other at high concentration. Same temperature limit. Final pH is about 10 [1].
4. **Trim** with hydrochloric acid to below pH 9.5, preferably below 7, because the product
   dissolves in strong base. A trace of surfactant helps wash out unreacted chloride [1].
5. **Filter or centrifuge, and wash** with water [1, 4]. Wash ratio **ASSUMED** 2 t per t product.
6. **Dry under vacuum**, product at or below 35 °C (**ASSUMED**, see the hazard section). Cake
   moisture **ASSUMED** 30 wt%; residual moisture taken as zero in the balance.
7. **Size and pack.** Median 20 µm (**ASSUMED**, to be agreed with a customer). Prefer reaching the
   size by crystallisation and gentle deagglomeration over fine milling.

The sizing preference rests on OBSH data: adding the chloride slurry to the hydrazine gave
38–53 µm crystals, and the reverse order gave 12–20 µm. The finer products also decomposed a few
kelvin lower [4]. Whether TSH behaves the same way is unknown.

Batch time, residence time for the caustic route, reaction heat and kinetics are **not sourced**.
Cooling capacity will probably set the dosing time.

## Boundary and basis

- **ASSUMED** 500 t/y of dry TSH, batch, generic European site. This is a planning size, not market
  evidence. It needs about half of the 1000 t/y made by `p-toluenesulfonyl-chloride-1` and under 1%
  of the 16 kt/y of `hydrazine-1`.
- **In:** purchased sulfonyl chloride, hydrazine hydrate, 50 wt% caustic soda (`chlor-alkali-1`),
  water, trim acid, nitrogen and utilities.
- **Out:** packed powder; salt-bearing wastewater to treatment; vent gas from the reactor, dryer
  and dust filters to a scrubber; off-specification solids to disposal.
- **Outside:** making the feeds, final wastewater treatment, compounding into masterbatch, foaming.
- **Product:** dry white powder in packages of at most 50 kg. Assay, moisture, chloride and residual
  hydrazine limits are open.

## Mass balance per tonne of TSH

*Calculated* with atomic masses from the `chemicals` package [8]. The product is taken as pure TSH.
Two cases:

- **Bound:** complete reaction, equimolar feeds. It is the stoichiometric minimum.
- **Example III:** recovery 550/577.3 = 95.3% on chloride and hydrazine, with 3.12 mol NaOH per
  3.10 mol chloride [1]. The missing 4.7% is **ASSUMED** to be chloride hydrolysed to
  toluenesulfonate, which leaves its hydrazine in the water. This is the worst case for
  hydrazine in the effluent. Loss as dissolved product is equally possible.

Process water is 6.0 t per t product in both cases, from the 3300 parts in Example I.

| Stream, kg | Bound | Example III |
| --- | ---: | ---: |
| TsCl (100%) | 1023.7 | 1074.6 |
| Hydrazine hydrate, 64 wt% N2H4 | 268.9 | 282.2 |
| — of which N2H4 | 172.1 | 180.6 |
| — of which water | 96.8 | 101.6 |
| Caustic soda, 50 wt% | 429.5 | 453.8 |
| Process water | 6000.0 | 6000.0 |
| Wash water (**ASSUMED**) | 2000.0 | 2000.0 |
| **Total in** | **9722.1** | **9810.6** |
| TSH, dry | 1000.0 | 1000.0 |
| Water evaporated in the dryer | 428.6 | 428.6 |
| Wastewater | 8293.5 | 8382.0 |
| — of which sodium chloride | 313.8 | 329.4 |
| — of which toluenesulfonate salts | 0 | 54.1 |
| — of which free hydrazine | 0 | 1.2 |
| **Total out** | **9722.1** | **9810.6** |

Total mass and each of C, H, N, O, S, Cl and Na close to zero before rounding in both cases.
Reaction water is 97 kg.

- The wastewater holds about 4 wt% sodium chloride.
- In the Example III case it also holds 8.5 kg of hydrazine per tonne of product, about 1.0 g/kg,
  counting the part bound as salt. That is the number to beat by assay and by a treatment step.
- **Trim acid is left out as a balance assumption** (**ASSUMED** zero in both cases), not because
  the balance shows that none is needed. The charge balance only fixes how the leftover hydrazine
  splits in the Example III case: 0.036 kmol free and 0.230 kmol protonated per tonne. With an
  **ASSUMED** pKa of 8.1 for the hydrazinium ion (25 °C, ideal solution), that ratio suggests about
  pH 7.3 (*calculated*), so near neutral and not acidic. TSH's own acidity is ignored.
- **The actual end point and the trim-acid demand are unresolved.** The patent reports about pH 10
  before trimming, which does not match this case and may mean less hydrolysis than assumed. Its
  pilot batch lists 30 lb of hydrochloric acid (about 36% grade) for 5.1 lb-mol of chloride. Any
  acid added would raise the chloride load above the table's value.
- The o-isomer and other impurities in the TsCl are ignored. At the library's modelled 99.7 wt%,
  the Example III feed is 1077.8 kg.

For the variants, the bound per tonne of product (*calculated*) is:

| Product | Sulfonyl chloride, kg | N2H4, kg | NaCl, kg |
| --- | ---: | ---: | ---: |
| BSH | 1025.6 | 186.1 | 339.4 |
| OBSH | 1024.6 | 178.8 | 326.1 |

## Supply-chain links

**Hydrazine (`hydrazine-1`): no concentration step is needed.** Its product is 64 wt% N2H4. The
process dilutes that at once. The BSH pilot batch was fed 22 wt% hydrazine plus ice [1, Example VI].

This opens an integration option. Before its last column, `hydrazine-1` has an intermediate stream
(S47) of 19.2 wt% N2H4. The Example III case would need 941 kg of it per tonne of TSH, bringing
760 kg of water, well inside the 6000 kg of process water. On a shared site that would avoid the
concentration column for this portion, about 1.6 kWh of steam per kg of 64 wt% hydrate or 460 kWh
per tonne of TSH (*calculated* from the 3247 kW duty in that model, itself an ASSUMED value). No
credit is taken here. S47's organic traces (butanone, pyrazolines) are not modelled there and need
an assay, because butanone would form a hydrazone with TSH.

**TsCl (`p-toluenesulfonyl-chloride-1`): grade fits.** It makes dried crystals, modelled at 99.7 wt%
para isomer, which that folder calls an upper bound. The reaction here is in water, so on a shared
site its washed wet cake might be used without drying. Check hydrolysis during storage and the
acid left in the cake, which would consume caustic. That process also sends out 12.6 kg of dilute
waste acid per kg TsCl, so it is likely to dominate the effluent of the chain.

**Reusable operations:** semi-batch dosing, filter, reslurry wash, vacuum paddle dryer and scrubber
from `p-toluenesulfonyl-chloride-1`. Its drying at 308 K is the model for the 35 °C limit here.
Utilities are chilled water or ice, low-temperature hot water, vacuum, nitrogen and power.
Evaporating the cake water takes about 1.0 GJ per tonne (*calculated*, latent heat about
2.42 MJ/kg). Power, chilled water and total steam are open.

## Thermal hazard

**Decomposition temperature.** TSH is listed at about 110 °C [5], which is also its reported melting
range of 109–111 °C [6]. These are short heating tests. They are not safe holding temperatures.

**Classification.** US transport rules list all three products by name at 100% concentration as
UN 3226, self-reactive solid type D, packing method OP7, with no control temperature [7]. Under
those rules OP7 limits a package to 50 kg of solid. For single packages, temperature control is not
required once the self-accelerating decomposition temperature (SADT) is above 50 °C. The missing
control temperature therefore suggests an SADT above 50 °C in such a package. It is not a
measurement, and it does not apply to a dryer or a silo.

**Drying limit.** Two statements conflict:

- The patent keeps BSH below 60 °C in drying and says the toluene grade followed the same
  procedure [1].
- A 2024 calorimetry paper on TSH [9] is closed access and was not read. A search-engine extract
  attributes to it a TD24 of 46.8 °C. TD24 is the temperature from which an adiabatic mass reaches
  runaway in 24 h. **This value is unconfirmed**: neither the abstract nor the paper could be opened.

If the extract is right, 60 °C is unsafe for a bulk hold. Use 35 °C (**ASSUMED**) as the product
limit until the paper is read or a sample is tested. The heating medium should be unable to exceed
the limit agreed from those tests, not merely controlled below it.

**No safe accumulation limit was found**, neither a mass of dry solid nor a holding time or silo
size. Do not infer one from the 50 kg package. Heat of decomposition, SADT and dust explosion data
are also missing.

**Gas release.** One mole of nitrogen per mole of TSH is 120 m³ (0 °C, 1 atm) per tonne
(*calculated*), so confinement is a pressure hazard as well as a fire hazard.

**Other hazards.** Hydrazine is toxic and a suspected carcinogen. Sulfonyl chlorides are corrosive
and react with water. Loss of cooling during dosing heats a slurry that already contains product.
Closed charging, a dosing stop on high temperature or stirrer failure, and wet filter cake as the
safe intermediate are the first design measures to evaluate. Materials of construction are open:
warm chloride liquor at changing pH argues against assuming plain stainless steel.

## Property model

Components: TsCl, TSH, N2H4, H2O, NaOH, NaCl, HCl, sodium toluenesulfonate, and N2 for the vent.
Treat both organics as solids with a small solubility in water, and the liquor as an electrolyte
solution. For a first balance, fixed splits are enough. TSH solubility against pH and temperature is
the most useful missing property, since it sets the product loss. No kinetic or solubility data were
found in the sources read.

## Weakest numbers

1. **35 °C drying limit:** assumed, and the reason for it is unconfirmed.
2. **95% yield:** one rounded patent example, without assay.
3. **8.5 kg/t hydrazine to wastewater:** follows from an assumed loss mechanism.
4. **6 t/t process water:** a 1950s laboratory recipe. The pilot batch suggests less is possible.
5. **Wash ratio, cake moisture, particle size and capacity:** assumed.

## Open questions

- What are the measured onset, heat of decomposition, TD24 and SADT of TSH, dry and as wet cake?
- What is the largest dry inventory and longest hold that those data allow?
- Which assay, particle size and residual hydrazine do buyers specify?
- How does yield split between dissolved product, sulfonate and unreacted chloride?
- What is the pH at the end of the reaction, and how much trim acid does the chosen filtration pH need?
- Which treatment removes hydrazine, and can the 4 wt% brine be discharged at the chosen site?
- Can the mother liquor be recycled to cut water before salt builds up in the cake?
- What are current production volumes and producers? None was sourced.

## Source register

Patent facts are restated in our own words. No clearance to use an invention is implied.

| No. | Source | Read | Terms |
| --- | --- | --- | --- |
| 1 | [US 2,830,086](https://patents.google.com/patent/US2830086A/en) (1958), description, Examples I–VII | Page text; Examples I–V and the table of Example VI checked on the scan | US patent text |
| 2 | [US 2,640,853](https://patents.google.com/patent/US2640853A/en) (1953), description, Examples 1–6 | Page text (machine-read) | US patent text |
| 3 | [US 2,552,065](https://patents.google.com/patent/US2552065A/en) (1951), description and example | Page text (machine-read) | US patent text |
| 4 | [JP 4887070 B2](https://patents.google.com/patent/JP4887070B2/en) (2012), description, Examples 1–2, Comparative Examples 1–4 | Machine translation | No open licence established; single facts only, none enters the balance |
| 5 | [US 6,355,698 B1](https://patents.google.com/patent/US6355698B1/en) (2002), list of blowing agents | That passage only | US patent text |
| 6 | [US 3,130,226](https://patents.google.com/patent/US3130226A/en) (1964), Example 4 | Page text (machine-read) | US patent text |
| 7 | 49 CFR [173.224](https://www.ecfr.gov/current/title-49/section-173.224) (table), [173.225(d)](https://www.ecfr.gov/current/title-49/section-173.225), [173.21(f)](https://www.ecfr.gov/current/title-49/section-173.21) | Those parts, 2026-12-28 | US federal regulation |
| 8 | [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, periodic table | Queried | MIT |
| 9 | Li et al. (2024), J. Therm. Anal. Calorim. 149, 6113–6124, [doi](https://doi.org/10.1007/s10973-024-13223-3) | **Not read.** Record confirmed in Crossref; one value from a search extract | Closed access |
| 10 | Hydrazine, Ullmann's Encyclopedia, original edition, sec. 9, pp. 87–89, [doi](https://doi.org/10.1002/14356007.a13_177) | **Not read here**; pointer from the issue | Licensed; no value used |
| 11 | Library folders `hydrazine-1`, `p-toluenesulfonyl-chloride-1`, `azodicarbonamide-1` | Manifests and relevant design sections | CC BY 4.0 |

The hazard statements on hydrazine and sulfonyl chlorides are general knowledge without a
source read here; check them against current safety data sheets before design.

## Next deliverable

After the brief is accepted, a **block flow diagram with this balance** for the caustic route.
Read source 9 or commission calorimetry before any dryer is specified. No automatic progression to
a process folder or 3D. Acceptance and project fields remain with the maintainers.
