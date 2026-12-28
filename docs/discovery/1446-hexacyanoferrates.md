# Hexacyanoferrates (prussiates) · defined brief for #1446

**Recommendation: model sodium hexacyanoferrate(II) decahydrate, Na4[Fe(CN)6]·10H2O (yellow
prussiate of soda), as the one reference product.** Start from hydrogen cyanide, iron(II) chloride
and lime, and convert the calcium salt with soda ash. **The product choice is firm; the route choice
needs a reviewer.** On this page's balance, the direct sodium cyanide route makes the same salt brine,
no calcium carbonate, and has the better open data.

This P3 proposal (parents #306 and #174) is unreviewed. It reserves no process ID and claims no
maturity or design approval. Numbers marked [n] come from the source register at the end. ASSUMED
marks our own choices. Numbers without either mark are calculated on this page.

## Why the sodium salt

| Candidate | For | Against | Decision |
|---|---|---|---|
| Sodium salt, decahydrate | only soda ash needed for conversion; no potassium; one patent gives a full crystallisation balance [1] | ten waters per formula: 37 % of the product is water | **reference** |
| Potassium salt, trihydrate | an insoluble double salt lets calcium chloride be washed out before the last step [2] | needs potassium chloride and potassium carbonate; an extra solid step; lower yield in the one paired test (90 % against 97 %, see below) | first variant |
| Calcium salt | shortest route; already the intermediate here | mostly an intermediate; its solution still holds one mole of calcium chloride per mole [3] | hand-over point, not a product |
| Potassium hexacyanoferrate(III) | separate uses as an oxidant | starts from the potassium salt and adds an oxidation plant | follow-on |

All three yellow salts are EU food additives (E 535, E 536, E 538) with nearly the same purity
limits [4], so grade does not decide between them.

## Proposed basis

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of Na4[Fe(CN)6]·10H2O, dry crystals at the plant gate | proposed |
| Grade | at least 99.0 %; at most 1.0 % free moisture, 0.03 % insolubles, 0.2 % chloride, 0.1 % sulfate and 5 mg/kg lead; no detectable free cyanide or ferricyanide | EU food-additive limits as reported in [4] |
| Capacity | 5 kt/a over 8000 h/a, so 625 kg/h | ASSUMED |
| Geography | European Union, on a site that makes HCN | ASSUMED |
| Operation | batch reaction and filtration, continuous crystallisation | ASSUMED |

The capacity needs 216 kg/h of HCN. A patent for a continuous plant describes HCN gas feeds of
200–1200 kg/h at 40–90 wt% [5], so the size is plausible. It is not evidence of a real plant.

**Iron(II) chloride source.** Use the liquor from dissolving steel scrap in hydrochloric acid,
`Fe + 2 HCl -> FeCl2 + H2`. No chlorine is involved. One patent does this with 17 % acid and gets a
26.3 % solution [1]. Both patents also allow spent pickling liquor [1, 2]. Keep it as an
option, but its zinc, chromium and lead must be checked against the food grade. Do not feed finished
iron(III) chloride: it brings no iron(II) for the complex, and iron(III) forms blue pigment.

## Boundary

**Inside:** HCN unloading and vent scrubbing; lime slurry; complexing; conversion with soda ash;
filtration and cake washing; vacuum evaporation and crystallisation; centrifuge; low-temperature drying;
recovery of hexacyanoferrate from purges; cyanide checks on every outlet.

**Outside:** production of HCN, iron(II) chloride, lime and soda ash; blending of anticaking agents or
any other formulation; **all pigment production (iron blue)**; final disposal of cake and brine.

| Outlet | Where it arises |
|---|---|
| Product crystals | dryer |
| Calcium carbonate cake, with iron hydroxide | conversion filter |
| Mother liquor: sodium chloride brine with dissolved product | centrifuge |
| Calcium chloride liquor | **only** in the potassium and Berlin-white variants, or if soda ash is fed short |
| Vent gas with possible HCN | reactor and HCN handling |

## Overlap with the library

`coverage.yaml` has no entry for any of these products. We searched it for `hexacyano`, `cyanoferrate`,
`ferrocyan`, `ferricyan`, `prussi` and `iron blue`, ignoring case, with no hits. Outside this brief, the
only process file that mentions the complex is the `cyanide-detoxification-1` design, as a treatment
step. The general cyano-compounds issue #936 names no product. #150 covers sodium cyanide. #1208 covers
pigments and would be a customer.

Needs below use the loss case at 5 kt/a.

| Library entry | Role | Check |
|---|---|---|
| [hydrogen-cyanide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-cyanide-1) | supplies HCN, 99.5 wt% | 1.73 kt/a, 6 % of its 27.6 kt/a. It is stabilised with phosphoric acid, which would end up as calcium phosphate in the cake |
| [lime-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) | supplies quicklime | 388 kg/t at 93.6 wt% CaO, slaked on site. [hydrated-lime-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrated-lime-1) is the alternative. Magnesia and inerts go to the cake |
| [soda-ash-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/soda-ash-1) | supplies soda ash | 3.4 kt/a, about 1 % of its output. Its 0.5 wt% NaCl is harmless here |
| [ferric-chloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ferric-chloride-1) | pattern for the iron(II) liquor | its digester makes a liquor of about 30 wt% FeCl2 before chlorination. We need 1.4 kt/a of FeCl2, about 9 % of that stream. Today it is internal, not a product |
| [sodium-cyanide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sodium-cyanide-1) | feeds the direct route | 607 kg/t at full yield, about 6 % of its 50 kt/a. Not used by the reference route |
| [potassium-hydroxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/potassium-hydroxide-1) | potash for the potassium variant | a brief only, and it leaves potassium carbonate outside its boundary. No process makes the carbonate; `lci/open` has only an estimate |
| [cyanide-detoxification-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cyanide-detoxification-1) | free cyanide in vents and water | **not a fit for the mother liquor**: it assumes that strong iron complexes are not destroyed |

## Routes and variants

| Route | What it adds or removes | Evidence | Decision |
|---|---|---|---|
| **HCN, FeCl2 and lime, then soda ash** | lime replaces purchased caustic; makes 0.62 t of calcium carbonate per tonne | complexing example with chloride [2]; sodium conversion shown only from a sulfate liquor [6] | **reference, subject to review** |
| Direct: NaCN (or HCN and NaOH) with FeCl2 | removes the lime, the soda ash and the carbonate cake; needs 496 kg/t of NaOH or 607 kg/t of NaCN | full example with crystalliser balance [1] | main challenger |
| Iron powder with HCN and alkali [5] | no chloride, so no salt brine; releases hydrogen | above 98.5 % yield claimed | second challenger; not in #1446 |
| Double salt: calcium salt, KCl, then K2CO3 | gives the potassium salt; adds a precipitation and wash; makes calcium chloride liquor | paired laboratory test [6] | variant |
| Berlin white: calcium salt and FeCl2, then alkali cyanide [2] | cuts calcium waste to one third; can use pickling liquor; adds a slow wash (10 h in one press) and still needs NaCN or KCN | two examples | variant, and a way to recover purges |
| Iron(II) sulfate in place of chloride [6] | calcium leaves as gypsum; sodium sulfate can replace soda ash | laboratory yields | not selected: sulfate limit in the product |
| Hexacyanoferrate(III) by anodic oxidation [7] | divided cell, nickel anode, 40–50 °C; one mole of KOH per mole to remove or reuse | process description, no energy use found | follow-on |
| Hexacyanoferrate(III) by hydrogen peroxide | no cell; needs acid and leaves a potassium salt | named in #1446; no open process data found | follow-on |

## Reactions

```text
Reference route
  Complex      6 HCN + FeCl2 + 3 Ca(OH)2 -> Ca2[Fe(CN)6] + CaCl2 + 6 H2O
  Convert      Ca2[Fe(CN)6] + CaCl2 + 3 Na2CO3 -> Na4[Fe(CN)6] + 2 NaCl + 3 CaCO3
  Crystallise  Na4[Fe(CN)6] + 10 H2O -> Na4[Fe(CN)6]·10H2O
  Overall      6 HCN + FeCl2 + 3 Ca(OH)2 + 3 Na2CO3 + 4 H2O
               -> Na4[Fe(CN)6]·10H2O + 2 NaCl + 3 CaCO3
Side
  Spare iron   FeCl2 + Ca(OH)2 -> Fe(OH)2 + CaCl2
Variants
  Direct       6 NaCN + FeCl2 -> Na4[Fe(CN)6] + 2 NaCl
  Iron powder  Fe + 6 HCN + 4 KOH -> K4[Fe(CN)6] + 4 H2O + H2
  Double salt  Ca2[Fe(CN)6] + 2 KCl -> CaK2[Fe(CN)6] + CaCl2
               CaK2[Fe(CN)6] + K2CO3 -> K4[Fe(CN)6] + CaCO3
  Berlin white Ca2[Fe(CN)6] + 2 FeCl2 -> Fe2[Fe(CN)6] + 2 CaCl2
               Fe2[Fe(CN)6] + 12 NaCN -> 3 Na4[Fe(CN)6]
  Anodic       2 K4[Fe(CN)6] + 2 H2O -> 2 K3[Fe(CN)6] + 2 KOH + H2
  Peroxide     2 K4[Fe(CN)6] + H2O2 + 2 HCl -> 2 K3[Fe(CN)6] + 2 KCl + 2 H2O
```

**Three moles of soda ash, not two.** The chloride liquor carries one mole of calcium chloride beside
the calcium salt [3]. Both release the same calcium ion, and sodium has no insoluble double salt to
separate them. Clearing all the calcium therefore takes three moles, and the chloride leaves as sodium
chloride. With only two moles, one mole of calcium stays with the product. We found no test of whether
clean crystals can be grown from that liquor.

## Feed table

Formula mass of the product, with ten waters of crystallisation (atomic weights from [8]):

```text
4 Na       4 × 22.990             =  91.960
Fe                                =  55.845
6 CN       6 × (12.011 + 14.007)  = 156.108
Na4[Fe(CN)6]                      = 303.913
10 H2O     10 × 18.015            = 180.150   (37.2 % of the product)
Na4[Fe(CN)6]·10H2O                = 484.063
```

| Loss-case input | Value | Status |
|---|---|---|
| Overall yield on HCN | 97 % | ASSUMED: 97.0 % recalculated from a laboratory sulfate route [6]; 96.8 % per pass from the direct route [1] |
| HCN to iron | 5.76 mol/mol | calculated from the complexing example [2]; the spare iron leaves as Fe(OH)2 |
| Fate of lost cyanide | all as the dissolved complex | ASSUMED; no analysis found |
| Lime and soda ash | exactly what the reactions need | ASSUMED; the example [2] used about 3 % more lime |

| kg per t of decahydrate | Ideal | With losses |
|---|---:|---:|
| In: HCN | 335.0 | 345.3 |
| In: FeCl2 | 261.8 | 281.2 |
| In: Ca(OH)2 | 459.2 | 480.0 |
| In: Na2CO3 | 656.9 | 686.6 |
| In: water, net, into the crystals | 148.9 | 142.0 |
| **Total in** | **1861.7** | **1935.0** |
| Out: product | 1000.0 | 1000.0 |
| Out: CaCO3 | 620.3 | 648.4 |
| Out: NaCl | 241.5 | 259.3 |
| Out: Fe(OH)2 | 0 | 8.0 |
| Out: product lost, as Na4[Fe(CN)6] | 0 | 19.4 |
| **Total out** | **1861.7** | **1935.0** |

Both columns close to within rounding, far below 0.1 %, and the script checks each element. Water
carried by the feeds and later evaporated is left out.

**Comparison at full yield, kg per tonne of each hydrate**

| | Sodium, reference | Sodium, direct | Potassium trihydrate, double salt |
|---|---:|---:|---:|
| Cyanide feed | 335.0 HCN | 607.5 NaCN, or 335.0 HCN and 495.8 NaOH | 383.9 HCN |
| FeCl2 | 261.8 | 261.8 | 300.1 |
| Ca(OH)2 | 459.2 | 0 | 526.2 |
| Carbonate | 656.9 Na2CO3 | 0 | 327.2 K2CO3, plus 353.0 KCl |
| CaCO3 out | 620.3 | 0 | 237.0 |
| Chloride salt out | 241.5 NaCl | 241.5 NaCl | 525.5 CaCl2 |

The potassium salt has formula mass 422.390 with three waters, so tonnes of the two products are not
equivalent.

<details>
<summary>Script for the balances</summary>

```python
H, C, N, O, Na = 1.008, 12.011, 14.007, 15.999, 22.990  # atomic weights [8]
Cl, Ca, Fe, K = 35.45, 40.078, 55.845, 39.098
W = {"H": H, "C": C, "N": N, "O": O, "Na": Na, "Cl": Cl, "Ca": Ca, "Fe": Fe, "K": K}
F = {
    "HCN": dict(H=1, C=1, N=1), "FeCl2": dict(Fe=1, Cl=2), "CaOH2": dict(Ca=1, O=2, H=2),
    "Na2CO3": dict(Na=2, C=1, O=3), "H2O": dict(H=2, O=1), "NaCN": dict(Na=1, C=1, N=1),
    "NaOH": dict(Na=1, O=1, H=1), "KCl": dict(K=1, Cl=1), "K2CO3": dict(K=2, C=1, O=3),
    "Na4": dict(Na=4, Fe=1, C=6, N=6), "Na10": dict(Na=4, Fe=1, C=6, N=6, H=20, O=10),
    "K3": dict(K=4, Fe=1, C=6, N=6, H=6, O=3), "CaCO3": dict(Ca=1, C=1, O=3),
    "NaCl": dict(Na=1, Cl=1), "CaCl2": dict(Ca=1, Cl=2), "FeOH2": dict(Fe=1, O=2, H=2),
}
M = {s: sum(W[e] * k for e, k in f.items()) for s, f in F.items()}


def show(name, feeds, outs):  # kmol per t of product
    for e in W:
        d = sum(n * F[s].get(e, 0) for s, n in feeds.items())
        d -= sum(n * F[s].get(e, 0) for s, n in outs.items())
        assert abs(d) < 1e-9, (name, e, d)
    for side in (feeds, outs):
        kg = {s: round(n * M[s], 1) for s, n in side.items()}
        print(name, kg, "total", round(sum(n * M[s] for s, n in side.items()), 1))


p = 1000 / M["Na10"]
for y, r in ((1, 6), (0.97, 5.76)):  # yield on HCN, mol HCN per mol FeCl2
    n = p / y  # complex formed
    fe = 6 * n / r
    x = fe - n  # spare iron
    ca = 3 * n + x
    show(f"reference y={y}",
         {"HCN": 6*n, "FeCl2": fe, "CaOH2": ca, "Na2CO3": ca, "H2O": 10*p - 6*n},
         {"Na10": p, "CaCO3": ca, "NaCl": 2*fe, "FeOH2": x, "Na4": n - p})
show("direct, NaCN", {"NaCN": 6*p, "FeCl2": p, "H2O": 10*p}, {"Na10": p, "NaCl": 2*p})
show("direct, HCN", {"HCN": 6*p, "NaOH": 6*p, "FeCl2": p, "H2O": 4*p},
     {"Na10": p, "NaCl": 2*p})
q = 1000 / M["K3"]
show("double salt", {"HCN": 6*q, "FeCl2": q, "CaOH2": 3*q, "KCl": 2*q, "K2CO3": q},
     {"K3": q, "CaCO3": q, "CaCl2": 2*q, "H2O": 3*q})
```

</details>

## What the open data say

| Step | Finding |
|---|---|
| Complexing with lime and chloride [2] | Two stages at 60–70 °C: part of the HCN with calcium carbonate at pH 4, then the rest with lime to pH 10. The solution held 312 g/l of the calcium salt counted with 12 waters, at 1.19 g/ml. We calculate 99.7 % of the HCN in the complex. |
| Conversion [6] | Sodium salt at 65–85 °C. The patent states 97.7 % on the calcium salt; we calculate 97.0 % on HCN. Potassium salt: 93.4 % stated on the calcium salt, 90.2 % calculated on HCN. |
| Direct reaction [1] | 50–90 °C, pH above 10, HCN to iron between 5.7 and 6.1. Spare caustic drops leftover iron as hydroxide, which prevents blue colour. |
| Crystallisation [1] | Two vacuum stages at 55 and 20 °C. Below 81.5 °C the sodium salt forms as the decahydrate; the matching limit for the potassium trihydrate is 87.3 °C. |
| Salt limit [1] | Keep sodium chloride in the mother liquor below about 21 %, or it crystallises with the product. |

## Design drivers

**1. Cyanide in the outlets.** The loss case sends **10.0 kg of cyanide (as CN) per tonne of product**
out of the plant, all bound in the complex. That is 50 t/a.

| Outlet | kg CN per t | Basis |
|---|---:|---|
| Mother liquor | 4.7 | 0.9 lb of dissolved salt per 98.5 lb of product in the direct route [1]; ASSUMED to hold here |
| Cakes and washings | 5.3 | by difference |
| Free cyanide, liquid and vent | **open point** | no measurement found |

- Spare iron should keep free cyanide low, but that is a design intent, not data.
- Bound cyanide still matters. Light and low pH speed up its breakdown to HCN [4], so ponds and acid drains
  are ruled out. Measure free and total cyanide separately.
- Peroxide is the usual treatment for free cyanide [9], but it cannot be assumed to destroy the complex.
  Precipitate the purge with iron(II) as Berlin white instead. A 1918 patent returns purge liquor this way [10].
  Turning the solid back into product needs alkali cyanide [2] or an alkali.
- For scale: European plants making alkali cyanides send 0.4–6 g of CN per tonne to their wastewater plant
  [9]. That range is not a limit for this product, but our purge is more than a thousand times larger.
- No release limit was set or found for this plant.

**2. Evaporation: about 1.8 t of water per tonne of product, ASSUMED.** The complexing example [2] brings
3.1 t of water per tonne if soda ash is added dry. The crystals take 0.37 t and the mother liquor about
0.96 t, using the brine composition in [1]. Cake washing would add to this.

- At an ASSUMED 2.37 MJ/kg, that is 4.2 GJ/t in a single effect. A second effect or vapour recompression
  would cut it.
- The direct route evaporates 1.07 t/t by the balance of its example [1], because its liquor is stronger.
- No measured steam or power use was found for any route.

**3. Solid waste.** The cake is about 0.66 t dry per tonne of product. It holds hexacyanoferrate, so take no
credit for selling it.

**4. HCN safety.** The reactor meets HCN and an acidic iron liquor. Keep alkali in excess, except where a
closed, scrubbed first stage at pH 4 is chosen on purpose [2]. Dose HCN below the surface under nitrogen, as
in [1]. Provide HCN detection and an alkaline vent scrubber. HCN can also polymerise and colour the product
[1].

**5. Drying.** Keep it mild, near 40 °C [1], or the crystals lose water and the assay basis changes.

## Simulation basis and gaps

**Components:** HCN, FeCl2, FeCl3, Ca(OH)2, CaCO3, CaCl2, Na2CO3, NaCl, NaOH, water; the calcium, sodium and
iron(II) hexacyanoferrates; the decahydrate; Fe(OH)2; nitrogen.
**Methods:** reactors by specified yield; solids splits by specified cake moisture; crystalliser by a measured
solubility curve; an electrolyte model later. Kinetics can wait, because the yields are set. No catalyst is
used.

| Missing | Why it matters |
|---|---|
| Soda-ash conversion tested on a chloride liquor | the reference route joins two patents that were never run together |
| Solubility of Na4[Fe(CN)6] in NaCl brine, 20–80 °C | evaporation, yield and purge size |
| Free and total cyanide in brine and cake | release route and waste class |
| Cake moisture and wash ratio | product loss and extra evaporation |
| Heats of complexing and crystallisation | cooling and crystalliser duty |
| Residence times at plant scale | equipment size; the lime example took about one hour [2] |
| Materials of construction | acidic chloride on one side, alkaline chloride on the other |
| Metals in pickling liquor against the food grade | whether waste liquor can be used |
| Steam and power, market size, a current producer | no benchmark for energy or capacity |

**Values we rejected**

- The first Berlin-white example in [2] reports more sodium in the product than its sodium cyanide supplies:
  2.85 mol against 2.55 mol. We use its chemistry, not its yield.
- The sulfate example in [6] feeds 2.7 mol of iron per mole of complex if its salt is anhydrous, or 1.5 if it
  is the heptahydrate. We use its yields only.
- [1] claims an overall yield above 99 %. Its feeds and product give 96.8 % on HCN in one pass, so the claim
  probably counts recycled fines.
- [4] prints an equation for the potassium salt with one calcium carbonate. It needs two.

## Next deliverable

A block flow diagram with a stream table at 625 kg/h that closes Fe, CN, Na, Ca, Cl and water, **with the
lime and direct routes side by side**. Compare evaporation, solid waste and cyanide purge, then fix the route.
A balanced PFD should wait for brine solubility and a cyanide analysis of the cake.

Acceptance by a person is still open. That person should confirm:

1. the sodium decahydrate as reference product, and food grade as the specification;
2. lime or direct route;
3. scrap or pickling liquor as the iron source;
4. the capacity, and the cyanide release criterion.

Project fields and child issues stay with the maintainers. No 3D work is proposed.

## Source register

Read on 2026-12-28. Facts are restated in our own words. "Part" means the named sections only. Patents show
what was described or claimed, not current plant performance. No reuse licence was found for their text, so
nothing is copied. The Chinese patents were read in machine translation.

| No. | Source | Read | Reuse |
|---|---|---|---|
| 1 | [US 3,695,833](https://patents.google.com/patent/US3695833A/en), alkali ferrocyanide from cyanide and iron(II) chloride, 1972, Description and Example; columns 5–8 checked on the scan | full | facts only |
| 2 | [US 3,864,453](https://patents.google.com/patent/US3864453A/en), alkali ferrocyanides through iron(II) ferrocyanide, 1975, Description and Examples 1–3 | full | facts only |
| 3 | [US 4,046,861](https://patents.google.com/patent/US4046861A/en), ferrocyanide blue, 1977, Description, for the calcium salt solution | part | facts only |
| 4 | EFSA ANS Panel (2018), *EFSA Journal* 16(7), 5374, [doi:10.2903/j.efsa.2018.5374](https://doi.org/10.2903/j.efsa.2018.5374), Sections 3.1.2 and 3.1.3 and the passage on decomposition | part | CC BY-ND 4.0; facts only |
| 5 | [CN 106348317 A](https://patents.google.com/patent/CN106348317A/en), continuous process from iron powder, 2017, Description | part | facts only |
| 6 | [CN 87106254 A](https://patents.google.com/patent/CN87106254A/en), ferrocyanides from HCN and lime, 1988, Description, both examples and claims | full | facts only |
| 7 | [US 2,353,781](https://patents.google.com/patent/US2353781A/en), electrolytic ferricyanides, 1944, Description | part | facts only |
| 8 | IUPAC Commission on Isotopic Abundances and Atomic Weights, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm); values as used in earlier library work, page not reopened | not reopened | facts only |
| 9 | European Commission, [Reference Document on BAT for Speciality Inorganic Chemicals](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/sic_bref_0907.pdf), August 2007, Section 6.5.4.1 (p. 270) and Section 6.5.5 (pp. 286–287). It covers sodium and potassium cyanide, not hexacyanoferrates | part | facts only |
| 10 | [US 1,252,742](https://patents.google.com/patent/US1252742A/en), sodium ferrocyanide from coal gas, 1918, Description | full | facts only |
| – | *Cyano Compounds, Inorganic*, Ullmann's Encyclopedia of Industrial Chemistry, [doi:10.1002/14356007.a08_159.pub3](https://doi.org/10.1002/14356007.a08_159.pub3), pub3: Section 2.3.1, pp. 689–693; Section 6, p. 703. Edition, sections and pages as given in #1446, where the article is recorded as read. The issue takes the route family from it | not read here | pointer only; no value used |
