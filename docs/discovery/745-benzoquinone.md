# 1,4-Benzoquinone from hydroquinone

**Unreviewed discovery brief for [#745](https://github.com/ChemE-as-Code/process-library/issues/745)**
under #174. No process ID is reserved, no `coverage.yaml` entry is added and no tier is
assigned. Calculation maturity and review are *not assessed*. Numbers in brackets refer to the
source register at the end. **ASSUMED** marks our own choice, **OPEN** a value without a source.

## Decision

| Item | Proposal |
| --- | --- |
| Product | **1,4-Benzoquinone** (*p*-benzoquinone, "quinone", CAS 106-51-4), isolated, dried, yellow crystalline solid |
| Grade | 99.0% by liquid chromatography, the purity of the reference example [1]. **ASSUMED** to be saleable; a purchaser specification (assay, water, residual hydroquinone, iodine, chlorine) is **OPEN** |
| Isomer not covered | 1,2-Benzoquinone. The scope note on #745 describes it as unstable and of laboratory interest only; we found no commercial process for it |
| Route | Hydroquinone oxidised with aqueous hydrogen peroxide over an iodine catalyst in recycled isopropanol, batch, with direct crystallisation [1] |
| Feed boundary | Hydroquinone, hydrogen peroxide, iodine and isopropanol make-up at the battery limit |
| Product boundary | Dry crystals at the plant gate, before packing |
| Accounting basis | 1 t of dried product at the stated purity |
| Variants kept | Aniline with manganese dioxide and sulfuric acid [2–5]; phenol with air over copper [7, 8] |
| Capacity, hours, site, utilities | **OPEN** |

**Why hydroquinone first.**

- It is the route with evidence of present-day manufacture. A producer's product page says its
  benzoquinone is made by oxidising hydroquinone [10]. The same company's permit filing describes
  the selected chemistry, hydroquinone with hydrogen peroxide and iodine, then crystallisation,
  filtration and drying, with methanol as solvent instead of isopropanol [11].
- A US producer patent of 1993 explains the change: most commercial hydroquinone no longer
  passes through benzoquinone, so benzoquinone has to be made from hydroquinone
  [6, col. 1 l. 27–31].
- [1] is the only source read here that gives charge, isolated mass, measured purity and
  solvent reuse in one example.

The permit filing is evidence of a *planned and authorised* unit. A later filing says the
approval was only partly converted into an operating consent and shows no consented quantity
for benzoquinone [12]. Operation at that site is therefore **not shown**.

**Isolated product or intermediate?** The aniline route served both. Most of its benzoquinone was
reduced to hydroquinone [6, col. 1 l. 17–21], but [5] centrifuged and dried it as a product. This
brief covers only the isolated solid. Benzoquinone reduced in place belongs to hydroquinone, #1036.

## Route comparison

| Route and oxidant | Reported result | Waste and by-products | Position |
| --- | --- | --- | --- |
| **Hydroquinone + 35% H₂O₂, iodine, isopropanol** [1] | 91.6% isolated yield, 99.0% purity (Ex. 1, col. 2 l. 51 – col. 3 l. 3). Conversion and selectivity are not given separately | Water from the peroxide and the reaction; mother-liquor residue with iodine | **Reference** |
| Hydroquinone + sodium chlorate, vanadium oxide, dilute H₂SO₄ | No yield taken here | Chlorinated impurities that are hard to remove [6, col. 1 l. 32–46] | Not selected; shows how the oxidant sets the purification |
| **Aniline + MnO₂ + H₂SO₄**, 5–8 °C | 90–92% of theory [2, p. 2 left l. 66–67, right l. 1–3]; 73% or higher at 50–60 °C and 40 mmHg with continuous vapour removal [3, p. 1 right l. 31–50]. No separate conversion | Manganese and ammonium sulfates in acid liquor, ore residue; about 3.1 t MnSO₄ per t, calculated below | **Variant**, historical commercial route [9, col. 1 l. 53–54] |
| **Phenol + air, copper chloride**, acetonitrile/methanol, 13.8 MPa | 48% conversion at 75% selectivity (Ex. 6); 88% at 61% (Ex. 7) [7, Table 1, col. 3; definitions col. 2 l. 6–15] | Phenol-derived by-products, copper chloride and mixed solvent; amounts **OPEN** | Variant |
| Phenol + air, copper chloride with iron metal, acetonitrile, 100 bar, 65 °C | 100% conversion, 68% yield [8, Ex. 6, col. 4 l. 3–8] | As above. The medium attacks steel [8, col. 1 l. 55–63] | Variant |

[7] and [8] report analysed reaction mixtures, not isolated product. The routes are thus
**not compared on the same yield basis**. [7] calls selectivity "yield": moles of quinone
per mole of phenol consumed.

## Reference case to reproduce

US 4,973,720 [1], laboratory scale, 300 mL flask:

| Quantity | Value | Locator |
| --- | --- | --- |
| Charge | 55 g hydroquinone, 115 g isopropanol, 1 g iodine | col. 2 l. 53–56 |
| Oxidant | 58 g of 35% hydrogen peroxide, added over about 3 h at 30–35 °C | col. 2 l. 57–59 |
| Hold | about 45 °C for about 3 h | col. 2 l. 60–61 |
| Isolation | cooled to about 15 °C, filtered, washed with a little isopropanol, dried under reduced pressure | col. 2 l. 62–66 |
| Product | 49.5 g, yield 91.6%, melting point 111–112 °C, purity 99.0% | col. 2 l. 66 – col. 3 l. 3 |
| Solvent recovery | mother liquor distilled; isopropanol with about 12% water returned | col. 3 l. 4–10 |
| Second batch in that solvent | 49 g, 90.7%, purity 98.8% | Ex. 2, col. 3 l. 13–25 |
| In water instead of isopropanol | 46.5 g, 86.1%, purity 98.0% | Ex. 3, col. 3 l. 27–35 |
| In 3% sulfuric acid | 48.5 g, 89.8%, purity 98.5% | Ex. 4, col. 3 l. 37 – col. 4 l. 2 |
| Declared windows | peroxide 20–70%, 0.8–2.0 mol/mol; 10–80 °C, preferably 25–50 °C; iodine 0.01–20%, preferably 0.5–5%, of the hydroquinone | col. 2 l. 3–12, 27–28 |

The patent's yield is gross: 55 g ÷ 110.112 g/mol = 0.4995 mol, which is 53.99 g of quinone in
theory, and 49.5 ÷ 53.99 = 91.7%. Corrected for purity it is 49.5 × 0.990 ÷ 53.99 = **90.8%**.
The balance uses the masses and the purity, not the rounded yield.

## Stoichiometry and feed per tonne

```
C₆H₄(OH)₂ + H₂O₂  →  C₆H₄O₂ + 2 H₂O
110.112      34.014    108.096   36.030   g/mol
```

At full yield 1 t of quinone needs 110.112 ÷ 108.096 = 1.019 t of hydroquinone and
34.014 ÷ 108.096 = 0.315 t of hydrogen peroxide.

The table scales Example 1 by 1,000 ÷ 49.5 = 20.202 per kilogram. Feed hydroquinone is **ASSUMED**
100% pure, the peroxide strength is **ASSUMED** to be by weight and the purity by mass.

| kg per t of dried product | In | Out |
| --- | ---: | ---: |
| Hydroquinone, 55 g | 1,111.1 | — |
| Hydrogen peroxide, 58 g × 0.35 | 410.1 | — |
| Water with the peroxide, 58 g × 0.65 | 761.6 | 761.6 |
| Iodine, 1 g; recovery **OPEN** | 20.2 | — |
| Product: benzoquinone | — | 990.0 |
| Product: unidentified impurity | — | 10.0 |
| Water of reaction, for the quinone in the product only | — | 330.0 |
| **Total** | **2,303.0** | **2,091.6** |
| **Residual, in − out** | | **+211.4** |

Isopropanol, 2,323 kg per t in Example 1, circulates and is left out; its make-up is **OPEN**.
The residual is not fitted away. It consists of:

- 102.6 kg of hydroquinone equivalent that did not reach the crystals. It is unconverted feed,
  dissolved quinone, quinhydrone or oxidation products; [1] does not analyse the liquor.
- 98.6 kg of peroxide beyond the 311.5 kg needed for the product. The charge is
  1.19 mol per mol of hydroquinone. How much decomposes and how much survives is **OPEN**.
- 20.2 kg of iodine, less the 10.0 kg of product impurity already counted as an output.

## How feed and purification set the boundary

### Reference route

1. **Hydroquinone quality.** Everything not oxidised stays in the slurry and must leave with the
   liquor or the crystals. The feed specification and the residual hydroquinone limit are **OPEN**.
2. **Oxidant.** The chlorate route adds chlorine that needs an extra step: a 2 h slurry in
   heptane at 80 °C took a sample from 1,300 to 14 ppm chlorine and lost 1.5% of the product
   [6, col. 2 l. 42–45, 51–58]. Hydrogen peroxide adds no chlorine, so this step is left out.
   Iodine takes its place as the element to specify and measure (**OPEN**).
3. **Peroxide strength sets the water load.** With 35% peroxide, 761.6 + 330.0 = 1,092 kg of water
   per t must leave. The library's 50% grade would carry 410.1 kg instead of 761.6 kg, saving
   351 kg per t. It lies inside the declared window, but its effect on yield and safety is
   untested here, so it is a sensitivity case.
4. **Direct crystallisation.** The quinone is poorly soluble in the medium and is filtered near
   room temperature [1, col. 2 l. 36–40]. No steam distillation or recrystallisation is needed
   to reach 99.0%. This puts the filter, solvent wash and vacuum dryer inside the boundary.
5. **Mother-liquor loop.** Isopropanol recovery is inside. The patent shows one reuse, with
   a slightly lower yield and purity. The number of reuses, the build-up of iodine and
   by-products, and the purge are **OPEN**. The still bottoms, with water, iodine and organics, are
   a waste stream; their treatment is outside but the flow must be listed.

| Inside | Outside |
| --- | --- |
| Charge, oxidation, cooling crystallisation, filtration, wash, vacuum drying, vent scrubbing, isopropanol still | Making hydroquinone, peroxide, iodine and isopropanol; packing; residue and wastewater treatment |

### Aniline variant

Here the crude is an acid slurry, so purification dominates the boundary.

| Stage | What the source shows | Consequence |
| --- | --- | --- |
| Feed ore | 85% and 70% MnO₂ ores give the same yield, but a low grade needs up to 24 h of further stirring instead of 4 h [2, p. 2 left l. 70–75, right l. 1–4] | Ore grade sets gangue and tank volume, not the yield |
| Isolation | Steam stripping, 10–25 kg of steam per kg of quinone, about 20 most economical [4, p. 1 right l. 10–13, 33–35] | At 20 kg/kg, condensing the steam at 100 °C is 20 × 2.256 = **45 MJ per kg** of quinone [15] |
| Condensation | Vapour quenched in a cold quinone slurry; above 80 °F (26.7 °C) the product darkens in storage [5, col. 3 l. 7–23] | Refrigeration is inside the boundary |
| Finishing | 180.5 lb of wet cake gave 139 lb dry, melting at 113.8–115.8 °C [5, col. 5 l. 45–53]; dryer heating medium at 35 °C or below [5, col. 5 l. 63–74] | 0.30 kg of water evaporated per kg; assay not given (**OPEN**) |
| Mother liquor | Returned to the stripping column [5, col. 4 l. 33–37] | Internal recycle, no quinone-bearing liquor sold |
| Stripped liquor | No treatment in [2–5]. [13] reports ferrous sulfate in the manganese sulfate and limited uses for it [13, col. 1 l. 54–57] | Outlet and purity **OPEN** |

Net reaction, as [2, p. 2 left l. 7–9] gives it:

```
2 C₆H₅NH₂ + 4 MnO₂ + 5 H₂SO₄  →  2 C₆H₄O₂ + (NH₄)₂SO₄ + 4 MnSO₄ + 4 H₂O
```

Aniline at full yield is 93.129 ÷ 108.096 = 0.862 kg per kg of quinone. The charge of
[2, p. 1 right l. 17–43; p. 2 left l. 19–42] is 158.3 lb of aniline, which is
158.3 × 108.096 ÷ 93.129 = 183.7 lb of quinone in theory. At 91%, the middle of the reported range,
it makes 167.2 lb. **ASSUMED**: the patent's yield also holds after isolation, all aniline follows
the net reaction, and the ore residue is inert.

| kg per kg of quinone | Calculation (lb ÷ 167.2 lb) | Value |
| --- | --- | ---: |
| Aniline | 158.3 | 0.947 |
| Manganese dioxide ore, 85% | 75 + 308 = 383 | 2.29 |
| Sulfuric acid, as 100% | 442.7 + 221.35 = 664.05 | 3.97 |
| Manganese sulfate, MnSO₄ | 2 × 158.3 ÷ 93.129 × 150.99 = 513.3 | 3.07 |
| Ammonium sulfate | ½ × 158.3 ÷ 93.129 × 132.13 = 112.3 | 0.67 |
| Free sulfuric acid left | 664.05 − 2.5 × 158.3 ÷ 93.129 × 98.072 = 247.3 | 1.48 |
| MnO₂ left in the residue | 325.55 − 2 × 158.3 ÷ 93.129 × 86.936 = 30.0 | 0.18 |
| Ore gangue | 383 × 0.15 = 57.5 | 0.34 |

So the variant carries about four times its product mass in dissolved sulfates, plus the excess acid.
Manganese sulfate is a co-product only if a buyer takes it; otherwise it is waste. The
[manganese sulfate brief](1629-manganese-sulfate.md) treats this stream as a coupled-product case
and found no current producer. Any later inventory must state which case it models.

### Phenol variant

At the 61% and 75% selectivities of [7], with all unconverted phenol recycled (**ASSUMED**),
phenol use is 94.113 ÷ 108.096 ÷ 0.61 = 1.43 and ÷ 0.75 = 1.16 kg per kg. Separating quinone
from phenol, solvent and copper salts is not described in the parts read. That missing step,
not the reactor, is why this route cannot be bounded yet.

## Overlap in the library

Searched on 2026-12-28 in `coverage.yaml`, `chemicals/`, `lci/` and `processes/`:

| Item | Finding |
| --- | --- |
| Benzoquinone | No match for `benzoquinone` or `106-51-4` outside a trimethylbenzoquinone mention in the [vitamin E brief](1504-vitamin-e.md). No producer in `processes/`, no activity in `lci/open/`, no registry slug |
| Hydroquinone | Registry slug, but no library producer and no coverage entry of its own; `coverage.yaml` names it only as an inhibitor in the acrylic acid note. `lci/mappings.yaml` stands in an estimate proxy: the diisopropylbenzene route with acetone allocated |
| `acrolein-1`, `acrylic-acid-1` | Both use hydroquinone as inhibitor and link that proxy. A benzoquinone entry fed with hydroquinone is **another consumer and closes neither**. Only a hydroquinone producer (#1036) would replace the proxy |
| MEHQ (4-methoxyphenol) | Product stabiliser in `acrylic-acid-1`, an unmapped gap. Benzoquinone is an auxiliary input to one MEHQ process [11], so this entry could supply that input but **does not close the gap** |
| `aniline-1` | Can feed the aniline variant. Its sulfuric acid can come from `sulfuric-acid-1` |
| `hydrogen-peroxide-1`, `iodine-1`, `isopropanol-1` | Supply the other reference feeds: peroxide at 50 wt% as solution, iodine and isopropanol |
| Manganese ore | A background activity for contained manganese, no process. Relate the variant's sulfate to #1629 |

**Avoid a loop.** If #1036 is built on the aniline route, its hydroquinone is made *from*
benzoquinone. Feeding that back into this entry would oxidise what was just reduced. Pair this
reference route with hydroquinone from diisopropylbenzene or phenol. If the aniline variant is
modelled, build its oxidation and stripping once and share the block with #1036.

## Hazards

**Not assessed.** No hazard study was made. The sources show these points to carry into one:

- **Toxic and irritating vapour and dust.** EPA describes irritation and discolouration of the eye
  on acute inhalation, dermatitis on skin contact and visual disturbance on chronic inhalation [14]. The
  US workplace limit is 0.1 ppm, 0.4 mg/m³ [16]. Transport class is 6.1, packing group II, UN 2587
  [17]; the discarded commercial chemical is US hazardous waste U197 [18].
- **Sublimation.** The solid has an enthalpy of sublimation of about 63–68 kJ/mol [19] and
  its vapour deposits as scale that blocks condensers [4, p. 1 left l. 17–24]. Dryer vents, vacuum
  lines and scrubbers need review. Vapour pressure at the drying temperature is **OPEN**.
- **Peroxide with an organic solvent.** The charge has excess peroxide, and the liquor is then
  distilled. Peroxide accumulation while dosing, destruction before the still, oxygen in the
  headspace and organic peroxides in recycled isopropanol are all **OPEN**, as is the heat of reaction.
- **Thermal decomposition.** [5, col. 3 l. 15–17] states that quinone decomposes when held at 100 °C.
- **Variants.** Cold control of a manganese dioxide oxidation in strong acid; air over
  flammable solvent at about 10–14 MPa in the phenol route.
- Dust explosion, iodine corrosion and the aquatic hazard of the liquor are **OPEN**.

## Open points

1. An operating producer, its solvent, scale and grade. Neither [10] nor [11] shows current output.
2. Analysis of the mother liquor. It decides the hydroquinone loss, the purge and iodine recovery.
3. Peroxide fate, heat of reaction and safe dosing time at plant scale.
4. Isopropanol and iodine make-up, and yield and purity after many solvent reuses.
5. Product specification, including iodine, and storage stability.
6. Solubility of quinone, hydroquinone and quinhydrone in aqueous isopropanol.
7. For the aniline variant: product assay and the outlet for the manganese liquor.

## Next deliverable

After review, a block flow diagram and a batch mass balance of the reference route that reproduce
Example 1 (49.5 g of 99.0% product from 55 g of hydroquinone) and Example 2 with recycled solvent.
Carry the 211.4 kg residual as named unknowns. Before proposing a process ID, settle open points
1 to 3 and the hydroquinone source with #1036. The registry entry for benzoquinone and any
`coverage.yaml` entry belong to that later change.

## Source register

Read on 2026-12-28. Facts only, in our own words; no text, table or figure is copied. For US patents, the
[USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text
and drawings are typically not subject to copyright, with exceptions marked in the document. Lines were
counted on the page scans.

| # | Source | Used for | Reuse |
| ---: | --- | --- | --- |
| 1 | [US 4,973,720](https://patents.google.com/patent/US4973720A/en), Saito et al. (Sanko), 1990 | Reference route, all examples | US patent |
| 2 | [US 2,043,912](https://patents.google.com/patent/US2043912A/en), Von Bramer and Ruggles (Eastman Kodak), 1936 | Aniline oxidation charge and yield | US patent |
| 3 | [US 2,343,768](https://patents.google.com/patent/US2343768A/en), Gibbs (B. F. Goodrich), 1944 | Reduced-pressure aniline oxidation | US patent |
| 4 | [US 2,148,669](https://patents.google.com/patent/US2148669A/en), Zabriskie (Eastman Kodak), 1939 | Steam ratio, condenser scale | US patent |
| 5 | [US 2,624,747](https://patents.google.com/patent/US2624747A/en), Davy (Eastman Kodak), 1953 | Quench, centrifuge and drying | US patent |
| 6 | [US 5,180,842](https://patents.google.com/patent/US5180842A/en), 1993 | Change of feedstock, chlorine removal | US patent |
| 7 | [US 4,257,968](https://patents.google.com/patent/US4257968A/en), Reilly (Du Pont), 1981 | Phenol oxidation, Table 1 | US patent |
| 8 | [US 4,208,339](https://patents.google.com/patent/US4208339A/en), 1980 | Phenol oxidation with a metal, corrosion | US patent |
| 9 | [US 3,708,509](https://patents.google.com/patent/US3708509A/en), 1973 | Commercial history of the aniline route | US patent |
| 10 | [Camlin Fine Sciences product page](http://www.camlinfs.com/cfsna/Agrochemicals) | Present product and feedstock; no number used | No open licence; qualitative only |
| 11 | [Camlin Fine Sciences, Form 1, Dahej](https://environmentclearance.nic.in/writereaddata/formB/MODIEC/06082019O79EV0QOAnnexure-UpdatedForm1.pdf), 2019, pp. 31–34 | Industrial route; use in MEHQ. The filing has a material balance, not reproduced | No open licence found; qualitative only |
| 12 | Camlin Fine Sciences, pre-feasibility report for the Dahej expansion, 2020, printed p. 1 and Table 1, on the Indian [environmental clearance portal](https://environmentclearance.nic.in/) (generated download link, not stable) | Permit status | No open licence found; qualitative only |
| 13 | [US 3,432,273](https://patents.google.com/patent/US3432273A/en), Kono et al. (Fuji), 1969 | By-product manganese sulfate | US patent |
| 14 | [US EPA, Quinone hazard summary](https://www.epa.gov/sites/default/files/2016-09/documents/quinone.pdf), 2000 | Health effects | US Government work |
| 15 | `chemicals` 1.5.2, `chemicals.iapws`, IAPWS-95 (Wagner and Pruß 2002, not read here), Clapeyron equation on its saturation pressure slope and densities | Latent heat of water at 100 °C, 2.256 MJ/kg | Package MIT |
| 16 | [29 CFR 1910.1000, Table Z-1](https://www.ecfr.gov/current/title-29/section-1910.1000), entry Quinone | Workplace limit | US Government work |
| 17 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), entry Benzoquinone | Transport class | US Government work |
| 18 | [40 CFR 261.33](https://www.ecfr.gov/current/title-40/section-261.33), U197 | Waste code | US Government work |
| 19 | [NIST Chemistry WebBook, *p*-benzoquinone](https://webbook.nist.gov/cgi/cbook.cgi?ID=C106514&Mask=4) | Enthalpy of sublimation: Coolidge and Coolidge 1927; de Kruif 1981; Rojas-Aguilar et al. 2004 (not read here) | NIST Standard Reference Data; facts cited |

Molar masses follow the library registry (IUPAC 2021 abridged atomic weights).

Pointer only, not accessed for values: the discovery source
[Benzoquinone, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a03_571.pub2),
known here through the scope note on #745. The IARC link in the issue's deployment note
returned a "page does not exist" document on 2026-12-28, so IARC is not used.
