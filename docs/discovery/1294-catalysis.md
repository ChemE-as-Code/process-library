# Nickel steam-reforming catalyst (nickel oxide on alumina rings)

[Issue #1294](https://github.com/ChemE-as-Code/process-library/issues/1294) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Recommendation: model 1 t of shaped nickel oxide on alpha-alumina catalyst, made by impregnating fired rings with nickel nitrate.**
`ammonia-1` and `hydrogen-1` both use such a catalyst and count none of it today.

- **One tonne** holds 137.5 kg of nickel. Making the nitrate takes 394 kg of nitric acid (as 100% HNO3), and all of that nitrogen leaves as
  nitrogen oxides: 287 kg counted as NO2 (*calculated*).
- **Consumption is small.** An EU reference document gives replacement volumes that come to about 0.018 kg of catalyst per tonne of ammonia (*calculated*, bulk density **ASSUMED**).
- **Closing this gap hardly changes a carbon footprint:** about 0.003% for `ammonia-1` (*calculated*, screening). The reasons to count it are nickel supply, nickel-bearing waste and nitrogen oxides.
- **Largest gaps:** plant energy, nitrogen oxide treatment, product losses and any named plant's output.

This is an unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID is reserved.
Numbers in parentheses point to the [sources](#sources). **ASSUMED** marks our own choice, **OPEN** a gap, and *calculated*
our own arithmetic from the [script](#calculation). t is a metric tonne.

## Why this catalyst

"Catalysis" is a field, not a product. We looked for one solid catalyst that library processes consume and that open sources describe from raw material to finished shape.

| Candidate | Library consumer | Decision |
| --- | --- | --- |
| **Nickel oxide on alumina, for steam reforming** | `ammonia-1`, `hydrogen-1` | **Selected.** Open recipes (2, 3, 4) and an open replacement rate (1) |
| Vanadium oxide, for sulfur dioxide oxidation | `sulfuric-acid-1` | Next best. The entry leaves charge and replacement open; we did not search for a recipe |
| Copper/zinc oxide, for hydrogenation | `oxo-butanols-1` | Not selected. The entry found no open replacement rate |
| Iron, for ammonia synthesis | `ammonia-1` | Not selected. It is made by melting, a different plant. Source (1) gives a rate, so it can follow |
| Cobalt-molybdenum on alumina | `hydrotreating-1`, `methanethiol-1` | Not selected. A component estimate already stands for it |
| Rhodium with triphenylphosphine, dissolved | `oxo-butanols-1` | Covered by [brief #1181](1181-homogeneous-catalyst.md) |
| Supported metallocene | `lldpe-1` (possible) | Covered by [brief #1088](1088-metallocene-catalysts.md) |
| Regeneration or metal recovery of spent catalyst | `hydrotreating-1` | Services, not manufacture: [brief #960](960-spent-catalyst-regeneration.md), [brief #1495](1495-spent-hydroprocessing-catalyst-reclamation.md) |

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of finished catalyst, oxide form, packed, at the plant gate | Proposed |
| Nickel oxide | 17.5 wt%, so 13.75 wt% Ni | **ASSUMED**: middle of the 15–20% that (4, col. 7) calls typical of a commercial catalyst |
| Support | 82.5 wt% alpha-alumina | By difference; purity at least 98% in (3, col. 1) |
| Shape | Rings or multi-hole cylinders, 13–20 mm across and 10–20 mm high | (4, col. 4) |
| Total pore volume of the support | 0.29 mL/g | (3, Example 1): 0.22 + 0.07 |
| Promoters | None | **ASSUMED**; potassium, calcium and lanthanum are variants |

**Sold as oxide, not as metal.** The catalyst is usually supplied as nickel oxide and reduced in the customer's reformer at start-up (5). Pre-reduced catalyst exists: it is
reduced with hydrogen at 200–600 °C and then passivated with a thin oxide layer (6, col. 4). That is a variant outside the reference case.

**Main simplification.** The commercial catalysts described in (4) and (5) use calcium aluminate supports. We chose alpha-alumina because the open recipes (2, 3) use it and the library
already makes alumina. The nickel chemistry is the same, but the support's burden is not.

## Deployment evidence

| Evidence | Shows | Does not show |
| --- | --- | --- |
| EU reference document (1, Table 2.8, PDF p. 82) | Yearly replacement volumes for reforming catalyst in a conventional 1,500 t/d ammonia plant | Who makes it, or how |
| Clariant article, 2020 (5) | One product series runs in more than 130 ammonia, methanol and hydrogen reformers; nickel oxide is impregnated on the carrier | Site, output or yield. This is a supplier's own statement |
| US EPA, 1984 (7, PDF pp. 116–118) | Supported nickel catalysts made from nickel powder or briquettes; nine nickel catalyst producers listed | That any listed site made *reforming* catalyst, or still operates |

**Status: the product is in wide commercial use, and impregnation is an industrial route.** A named plant with capacity and measured inputs is **OPEN**. Danish permits for a catalyst
site at Frederikssund appeared in our search, but the server did not answer three attempts, so nothing from them is used.

## Boundary

| Stage or stream | Position | Treatment here |
| --- | --- | --- |
| Ring forming from alumina powder, drying, firing at about 1,300 °C | **Inside** | Binder, lubricant and scrap **OPEN** |
| Dissolving nickel briquettes in nitric acid | **Inside** | [Balance](#balance) |
| Impregnation, drying and calcination, three passes | **Inside** | [Balance](#balance) |
| Screening, dust collection, packing | **Inside** | Losses **ASSUMED** zero |
| Nitrogen oxide absorption or reduction | **Inside** | Type and performance **OPEN** |
| Nickel, nitric acid, alumina powder | Entering, purchased | Quantified below |
| Demineralised water, fuel, electricity, ammonia for the gas treatment | Entering, purchased | Screening values or **OPEN** |
| Catalyst in oxide form | Leaving, **product** | 1,000 kg |
| Treated gas with residual nitrogen oxides and nickel dust | Leaving, emission | Untreated amount below; residual **OPEN** |
| Off-size rings, fines, filter dust, nickel-bearing wash water | Leaving, waste or internal recycle | **OPEN** |
| Nickel refining ([#1194](1194-nickel-metal-and-alloys.md)), alumina and nitric acid making | **Outside** | `alumina-1`, `nitric-acid-1` |
| Reduction in the reformer; use | **Outside** | The consuming process |
| Spent catalyst | **Outside** | Metal recovery or controlled disposal (1, section 2.4.24). No library entry covers nickel on alumina |

There is no co-product. Nitric acid recovered from the gas would be an internal recycle, not a credit.

## Route

| Route | Evidence | Decision |
| --- | --- | --- |
| **A. Impregnate fired alpha-alumina rings with nickel nitrate** | Four dips, each calcined 3 h at 538 °C (1,000 °F), gave 14.2% Ni (2, Example 1) | **Selected** |
| B. Coprecipitate nickel with the support, then form | Described for nickel catalysts in general (7, PDF p. 115) | Not selected: other equipment, and a salt-bearing filtrate |
| C. Spray a nickel-bearing slurry onto a fired support | (6, cols. 3–4) | Not selected: commercial use **OPEN** |

Conditions in the recipes differ. We use them as ranges, not as a plant design.

| Step | Values found | Reference case |
| --- | --- | --- |
| Support firing | 1,250–1,350 °C preferred, 2–4 h (3, col. 2); 1,093–1,760 °C, up to 24 h (2, col. 2) | 1,300 °C |
| Solution strength | 195–200 g Ni/L (2, Examples 2–4); 1.3 kg of nitrate hexahydrate in 1 L, or 262 g Ni/L (3, Example 1; nickel *calculated*) | 192 g Ni/L (*calculated*) |
| Drying | 80–140 °C (4, col. 4); 120 °C for 6 h (3, Example 1) | 120 °C |
| Calcination | 350–650 °C, 1–4 h (4, col. 4); 538 °C, 3 h (2); 850–900 °C, 3 h (3, Example 1) | 500 °C, **ASSUMED** |

**The alumina grade matters.** Source (3, col. 2) states that alumina fired from gibbsite or by fusion lacks the needed fine pores, and starts from boehmite instead. Source (2, col. 2) starts from hydrated
and transitional alumina. The library's `alumina-1` makes smelter-grade alumina, so it is a **proxy** for the powder. `activated-alumina-1` may be closer; that is **OPEN**.

## Balance

**Basis:** 1,000 kg of catalyst, no losses, no nitric acid recovery. Dissolution is **ASSUMED** to give only NO, with no excess acid.

```text
3 Ni + 8 HNO3 → 3 Ni(NO3)2 + 2 NO + 4 H2O
2 Ni(NO3)2 → 2 NiO + 4 NO2 + O2
```

175 kg of NiO at 74.69 kg/kmol is 2.343 kmol. That needs 2.343 × 58.69 = 137.5 kg of nickel and 2.343 × 8/3 × 63.01 = 393.7 kg of HNO3.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Alumina, as Al2O3 | 825.0 | **Catalyst** | **1,000.0** |
| Nickel | 137.5 | NO from dissolution | 46.9 |
| Nitric acid, as 100% HNO3 | 393.7 | NO2 from calcination | 215.6 |
| | | Oxygen from calcination | 37.5 |
| | | Water from dissolution | 56.3 |
| **Total** | **1,356.2** | **Total** | **1,356.2** |

The total closes by stoichiometry, so it does not test the recipe. Solution water, moisture and the acid's own water are left out.

- **Nitric acid as bought:** 656 kg at 60 wt%, the strength of `nitric-acid-1`.
- **Nitrogen oxides before treatment:** 287 kg counted as NO2. Every nitrogen atom of the acid ends here. If an absorber returns part of it as acid, both numbers fall together.
- **Ammonia, if all of it is reduced catalytically:** 133 kg, at 1 mol per mol of NO and 4/3 mol per mol of NO2.
- **Losses:** if 5% of the product is scrapped without recovery (**ASSUMED**), every input rises by 1/0.95, or 5.3%.

**How many passes?** The solution that fills the pores sets the nickel per pass.

1. Check on (3, Example 1): 0.29 mL/g × 262 g Ni/L gives 8.8% NiO after one pass. The patent reports 8%, so the simple pore-filling picture works.
2. Reference case: 825 kg × 0.29 L/kg × 3 passes = 718 L of solution. It must hold 192 g Ni/L, close to the 195–200 g/L of (2).
3. Three passes are therefore enough. The estimate ignores pore volume lost to earlier nickel oxide; (2) used four dips for 14.2% Ni.

**Nickel loading is the main sensitivity** (*calculated*):

| NiO, wt% | Nickel, kg/t | HNO3, kg/t | Nitrogen oxides as NO2, kg/t |
| ---: | ---: | ---: | ---: |
| 12 | 94 | 270 | 197 |
| 15 | 118 | 337 | 246 |
| **17.5** | **138** | **394** | **287** |
| 20 | 157 | 450 | 328 |
| 25 | 196 | 562 | 411 |

The range of 12–25% is the preferred one in (4, col. 5).

## Energy and climate screening

No source gives plant energy. The heat below is a rough lower estimate, divided by an **ASSUMED** overall efficiency of 30%.

| Heat demand | GJ per t | Basis |
| --- | ---: | --- |
| Evaporating 613 kg of solution water | 1.38 | 2.26 MJ/kg; solution density of 1.45 kg/L **ASSUMED** |
| Heating the support to 1,300 °C | 1.16 | 1.1 kJ/(kg K) **ASSUMED** |
| Three calcinations at 500 °C | 1.43 | 1,000 kg and 1.0 kJ/(kg K) **ASSUMED** |
| **Sum, then fuel at 30% efficiency** | **3.97, then 13.2** | *Calculated* |
| Nitrate decomposition, solution heating, power, gas treatment | | **OPEN** |

| Contribution | kg CO2-eq per t | Basis |
| --- | ---: | --- |
| Nickel | 894 | 6.5 kg/kg, the library's open value (8) |
| Fuel | 742 | 56.1 kg CO2/GJ for natural gas, **ASSUMED** |
| Nitric acid | 448 | `nitric-acid-1`, 0.682 kg per kg of 60% acid |
| Alumina | 128 | `alumina-1`, 0.154 kg/kg |
| **Sum** | **about 2,200** | *Calculated* |

Both library results are partial footprints with declared gaps, so the sum is probably low. N2O from calcination is **OPEN** and could matter.

## Consumption in library processes

Source (1, Table 2.8) gives approximate yearly replacement for a gas-based plant of 1,500 t/d: **5 m³ for primary and 4 m³ for secondary reforming**. It warns that real plants may differ considerably.
`ammonia-1` has the same capacity and runs 8,000 h/a, so it makes 500,000 t/a.

| Consumer | Catalyst, kg/a | kg per t of product | Status |
| --- | ---: | ---: | --- |
| `ammonia-1`, primary reformer | 5,000 | 0.010 | *Calculated*; bulk density 1.0 t/m³ **ASSUMED** |
| `ammonia-1`, primary and secondary | 9,000 | 0.018 | The same |
| `hydrogen-1`, primary rate scaled by hydrogen output | about 4,100 | about 0.05 | **ASSUMED** scaling; see below |
| `hydrogen-1`, primary and secondary rates scaled | about 7,400 | about 0.10 | Upper case |

- **Order-of-magnitude check:** all catalysts in Table 2.8 sum to 57 m³/a, or 0.11 kg/t of ammonia at the same density. The document separately reports 0.07 and 0.09 kg of spent catalyst per tonne for two cases (1, Table 2.9).
- **`hydrogen-1` is weaker.** It has no secondary reformer, so its single reformer does all the reforming. The true rate should lie nearer the upper case, but catalyst life and heat flux differ.
- **Footprint effect:** 0.018 kg/t × 2.2 kg CO2-eq/kg = 0.04 kg per tonne of ammonia, against 1,468 kg in the entry's partial result. That is about 0.003%. The upper case for `hydrogen-1` gives a similar share.

## Library gaps this would close

| Process | Today | Suggested key or change |
| --- | --- | --- |
| `ammonia-1` | No catalyst key. D-020 lists catalysts as not quantified | New `consumable:steam-reforming-catalyst`, 9,000 kg/a |
| `hydrogen-1` | No catalyst key. `lca/README.md` lists the nickel reforming catalyst as an open vendor input | The same key, 4,100–7,400 kg/a, once the rate is better sourced |
| `hydrogen-iodide-1` | `cutoff:catalyst`: 273 kg/a of nickel on alumina, 0.27 kg/t, with charge and life **ASSUMED** | Could link here as a proxy after a check of its nickel loading |
| `ammonia-cracking-1` | A comment in `lca/lca.yaml` names the nickel catalyst; no key and no amount | Possible later link; volume and life **OPEN** |
| `methanol-1` | Reforming is outside its boundary | None |

`lci/mappings.yaml` has `nickel-silica-alumina-catalyst`, a component estimate at 30 wt% Ni for a hydrogenation catalyst. **Do not reuse it here:** the loading is twice as high, and it leaves out the nitrate route.
This brief changes no library file.

## Hazards

- **Nickel compounds:** nickel oxide and nitrate are hazardous by inhalation, and many nickel compounds are carcinogenic. Enclose dry handling. Source (7, PDF pp. 116–117) names nickel preparation and handling as the main emission point.
- **Nitrogen oxides** come off toxic and concentrated in dissolution and calcination. Loss of gas treatment must stop both steps (our judgement).
- **Nickel nitrate** is an oxidiser. Keep it away from organic binders and lubricants.
- **Pre-reduced catalyst** can self-heat in air (6, col. 4). The oxide reference product avoids this.

## Open questions

1. What do current plants use for energy, water and nitrogen oxide treatment per tonne, and how much acid do they recover?
2. What is the burden of a calcium aluminate support, the type described for commercial catalysts?
3. What are typical scrap rates, and how much nickel is recovered from them?
4. What are the charge, bulk density and life of the catalyst in a stand-alone hydrogen plant?
5. Where does spent nickel catalyst go, and how much nickel is recovered?

**Next step:** add the consumption rate to `ammonia-1` first, with nickel and alumina as a component estimate. Build a full process entry only if question 1 can be answered from a permit or plant report,
because the climate effect alone does not justify one.

## Calculation

```python
NI, N, O, H = 58.693, 14.007, 15.999, 1.008                      # g/mol
NIO, HNO3, NO, NO2, H2O = NI + O, H + N + 3*O, N + O, N + 2*O, 2*H + O
x = 0.175                                                        # NiO mass fraction
n, sup = 1000*x/NIO, 1000*(1 - x)                                # kmol Ni, kg support per t
acid = 8/3*n*HNO3
out = [2/3*n*NO, 2*n*NO2, n*O, 4/3*n*H2O]                        # NO, NO2, O2, H2O
print(n*NI, acid, acid/0.6, out, sup + n*NI + acid, 1000 + sum(out))
print("as NO2", 8/3*n*NO2, "NH3", (2/3*n + 8/3*n)*(N + 3*H))
ni_l = 1300*NI/(NI + 2*(N + 3*O) + 6*H2O)                        # source 3, example 1, g Ni/L
g = 0.29*ni_l*NIO/NI; print("check", ni_l, g/(1000 + g))
v = 0.29*sup*3; w = v*1.45 - n*(NI + 2*(N + 3*O)); print("solution", v, n*NI/v*1000, w)
q = [2.26e-3*w, sup*1.1e-6*1275, 3*1000*1e-6*475]; fuel = sum(q)/0.30
print("heat", q, sum(q), fuel)
c = [n*NI*6.5, fuel*56.1, acid/0.6*0.682493, sup/0.99*0.153619]; print("CO2", c, sum(c))
nh3, h2 = 62.5*8000, 9.07769                                     # t/a; t/h, design bases
h2_nh3 = 62.5*3*H/(N + 3*H)                                      # t/h H2 in ammonia
for m3 in (5, 9, 57):
    kg = m3*1000*h2/h2_nh3; print(m3, m3*1000/nh3, kg, kg/(h2*8400))
print("share", 9000/nh3*sum(c)/1000/1467.52)
for y in (0.12, 0.15, 0.175, 0.20, 0.25):
    k = 1000*y/NIO; print(y, k*NI, 8/3*k*HNO3, 8/3*k*NO2)
```

## Sources

Read on 2026-12-31. Facts are restated in our own words; no text, table or figure is copied. Patents are free to read, but no open content licence is assumed.
"PDF p." counts pages of the file.

| No. | Source | Used for | Reuse |
| ---: | --- | --- | --- |
| 1 | European Commission, [*Reference Document on BAT: Large Volume Inorganic Chemicals, Ammonia, Acids and Fertilisers*](https://aida.ineris.fr/sites/aida/files/documents-bref/lvic_bref_1206.pdf), file dated December 2006. Table 2.8 (PDF p. 82), Table 2.9 (PDF p. 83), section 2.4.24 (PDF p. 116) | Replacement volumes, spent catalyst | EU document; facts only |
| 2 | [US 4,233,179](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4233179), steam reforming of hydrocarbons. Cols. 2–4, Examples 1–4 | Dips, solution strength, firing | Patent; facts only |
| 3 | [US 4,990,481](https://patentimages.storage.googleapis.com/55/78/12/50a3135e0afb90/US4990481.pdf), Toyo Engineering, 1991. Cols. 1–4, Example 1 | Pore volume, solution, one-pass loading | Patent; facts only |
| 4 | [US 10,525,449 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10525449), Petrobras, 2020. Cols. 4–7 | Shape, loading range, drying, calcination | Patent; facts only |
| 5 | C. Librera (Clariant), [*Steam reforming catalysts raise production efficiency*](https://www.digitalrefining.com/article/1002472/steam-reforming-catalysts-raise-production-efficiency), July 2020. Web summary; no page numbers | Commercial use, oxide form, support type | Supplier article, no open licence; facts only |
| 6 | [US 9,511,351 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9511351), catalysts for steam reforming. Cols. 3–4 | Slurry route, reduction, passivation | Patent; facts only |
| 7 | US EPA, [*Locating and Estimating Air Emissions from Sources of Nickel*](https://19january2021snapshot.epa.gov/sites/static/files/2020-11/documents/nickel.pdf), EPA-450/4-84-007f, 1984. PDF pp. 115–118, Table 20 | Industrial route, producers, emission points | US Government work; facts only |
| 8 | Nuss and Eckelman (2014), [doi:10.1371/journal.pone.0101298](https://doi.org/10.1371/journal.pone.0101298), Table S38, as held in `lci/open/consumables-w7.yaml` | Nickel footprint | CC BY 4.0 |

**Library files read:** design and LCA files of the entries named above, `lci/mappings.yaml` and `lci/open/consumables-w7.yaml`.

**Not opened, no values used:** the Kirk-Othmer chapter *Catalysis* ([encyclopedia](https://doi.org/10.1002/0471238961)), known here only by its title; its edition, DOI and sections are **OPEN**. The Danish permits at
`dma.mst.dk` (connection timed out) are also **OPEN**.
