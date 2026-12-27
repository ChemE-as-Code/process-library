# Peroxodisulfates (ammonium, sodium and potassium persulfate) (#1620)

**Recommendation: brief ammonium peroxodisulfate first, made by anodic oxidation of ammonium
sulfate in a divided cell and recovered by vacuum crystallisation.** The sodium and potassium
salts follow as variants. The best open evidence for the first case is a set of laboratory
examples in patents: they give cell voltage, current efficiency and a crystalliser balance, but
no plant data. Direct-current demand is **1.0 to 2.2 kWh/kg**, with 1.62 kWh/kg as the working
value.

This is a discovery brief. It is not a plant design, and no process ID is reserved.

## Existing coverage

- `coverage.yaml` has no peroxodisulfate entry. The open background has a Tier-0 estimate,
  `ammonium-persulfate-electrolysis-of-ammonium-sulfate`
  (`lci/open/inorganics-gases-fertilisers.yaml`), which assumes 5.0 V and 75 % current efficiency.
- `polyacrylic-acid-1` buys sodium persulfate solution, and its LCA declares the salt as missing
  background. It is the first library consumer of the sodium variant.
- Peroxomonosulfate (Caro's acid and the potassium triple salt) belongs to #1621. Here it is only
  an impurity formed by hydrolysis.
- Parent trackers are #306 and #174.

## Boundary

**Basis:** 1 t of dry ammonium peroxodisulfate crystals, (NH4)2S2O8, at the plant gate. Annual
capacity, site, grade and operating hours are open.

| Crossing the boundary | Stream | State of knowledge |
| --- | --- | --- |
| In | ammonium sulfate, crystalline; candidate supplier `ammonium-sulfate-1` | stoichiometric rate below; purity limits open |
| In | sulfuric acid to the catholyte; candidate supplier `sulfuric-acid-1` | stoichiometric rate below; iron limit open |
| In | ammonia, to neutralise the recycled liquor | a loop make-up; net demand open |
| In | polariser (such as ammonium thiocyanate), water | about 0.03 wt% of the anolyte feed in S1 |
| In | electricity, cooling water, chilled water, steam | electricity and evaporation estimated below; the rest open |
| In | platinum, as anode wear | no open figure found |
| Out | product crystals | S6 reports 99.5 % as a typical commercial purity |
| Out | cathode hydrogen, wet | rate below; vented or used is open |
| Out | anode gas: oxygen with water vapour and possibly ozone (S13 purged traces from its anolyte) | upper bound below |
| Out | crystalliser condensate, dryer exhaust, liquor purge | condensate estimated; purge open |

Inside the boundary are electrolyte make-up, the cells and rectifiers, electrolyte cooling, the
vacuum crystalliser, centrifuge, dryer, neutralisation and the recycle of mother liquor and
catholyte to the anolyte feed. Peroxide manufacture by hydrolysis of the anolyte is outside.

### Variants

| Variant | Route | Why it is not first |
| --- | --- | --- |
| Sodium salt by conversion | Anolyte or redissolved ammonium salt plus caustic soda under vacuum; ammonia is stripped and recycled, the sodium salt crystallised | Adds a reactor, an ammonia loop and a sodium sulfate outlet to the same cell |
| Potassium salt by conversion | The same with potassium hydroxide | As above; its low solubility (about 6 g per 100 g water at 25 °C, against 85 for ammonium and 73 for sodium, S6) should ease crystallisation |
| Sodium salt by direct electrolysis | Sodium sulfate anolyte, usually with some ammonium ions | Comparative tests in S2 and S3 gave about 80 % current efficiency at 7.5 to 7.9 V, and needed extra washing to remove nitrogen |
| Potassium salt by direct electrolysis | Potassium sulfate in sulfuric acid; the salt crystallises from the recirculated electrolyte, which is topped up with sulfate and acid | No ammonia loop and no conversion, but the open examples use undivided cells, so hydrogen and oxygen leave together; the evidence on efficiency conflicts (see below) |

Ideal conversion, `(NH4)2S2O8 + 2 MOH -> M2S2O8 + 2 NH3 + 2 H2O`, in kg per t of product salt:

| Product | Ammonium salt | Hydroxide | Ammonia released | Water formed |
| --- | ---: | ---: | ---: | ---: |
| Na2S2O8 (238.09 g/mol) | 958.4 | 336.0 NaOH | 143.1 | 151.3 |
| K2S2O8 (270.31 g/mol) | 844.2 | 415.1 KOH | 126.0 | 133.3 |

S1 feeds the anolyte straight to the conversion, which avoids crystallising the ammonium salt
first. A later variant should start from that arrangement.

#### Potassium salt by direct electrolysis

Ideal reaction: `K2SO4 + H2SO4 -> K2S2O8 + H2`. Per t of product it takes 644.6 kg K2SO4 and
362.8 kg H2SO4 and releases 7.5 kg H2 (1007.5 kg on each side). The theoretical charge is
2 × 96 485 / (0.270308 × 3600) = 198.3 Ah/kg.

- **S14, example 1** is the best open case: 230 g/L K2SO4 and 200 g/L H2SO4 at 25 °C, a platinum
  anode and titanium cathode 6 mm apart without a divider, 5.4 V and about 75 % current efficiency
  over several months. Our result is 0.1983 × 5.4 / 0.75 = **1.43 kWh/kg** of direct current.
- **S15** (1942) also works without a divider. It keeps the product nearly insoluble in a potassium
  bisulfate and sulfuric acid electrolyte, which limits reduction at the cathode, and uses
  compressed air and upward flow to keep crystals off the anode. It claims 1.3 kWh/kg at 0.5 A/cm2.
- **Conflict:** S1 dismisses a Japanese application from the same patent family as S14 as
  impractical, because of very low current efficiency. S14 reports 75 %. Neither is independent
  plant data, so the efficiency stays open.

The low solubility is what makes this variant work: crystals form at the cell temperature, and
S14 separates them by settling and centrifuging, with cooling but no evaporation step described.
The mixed hydrogen and oxygen needs dilution or another explosion safeguard, which a brief for
this variant must settle first.

## Electrochemical balance

### Reactions

- Anode: `2 SO4^2- -> S2O8^2- + 2 e-`
- Cathode, acid catholyte: `2 H+ + 2 e- -> H2`
- Overall: `(NH4)2SO4 + H2SO4 -> (NH4)2S2O8 + H2`

Ammonium ions carry charge through the diaphragm, so the catholyte turns into an ammonium sulfate
solution. After neutralisation with ammonia it returns to the anode side (S1). The two electrolyte
loops therefore have to be solved together.

S4 describes a different net reaction with ammonium sulfate on both sides and a cation-exchange
membrane: `2 (NH4)2SO4 -> (NH4)2S2O8 + 2 NH3 + H2`. It needs 1158.1 kg of ammonium sulfate per t and
releases 149.3 kg of ammonia, with no sulfuric acid. It would suit a site with surplus by-product
ammonium sulfate and a use for ammonia, and is a sub-variant to compare later.

### Ideal materials

The [constants and molar masses](#constants-and-molar-masses) are listed with their sources below.
One tonne of product is 4.3823 kmol.

| kg per t (NH4)2S2O8 | In | Out |
| --- | ---: | ---: |
| (NH4)2SO4 | 579.05 | |
| H2SO4 | 429.78 | |
| (NH4)2S2O8 | | 1000.00 |
| H2 | | 8.83 |
| Total | 1008.83 | 1008.83 |

### Theoretical charge

Two electrons per ion, with F = 96 485 C/mol (S16):

- 2 × 96 485 / 0.228190 = 845 655 C/kg
- 845 655 / 3600 = 234.9 Ah/kg = **0.2349 kAh/kg**

Specific direct-current energy is then `w = 0.2349 × U / CE` in kWh/kg, with the cell voltage U in
volts and the current efficiency CE as a fraction.

### Energy range

| Case | U, V | CE | w, kWh/kg | Origin of U and CE |
| --- | ---: | ---: | ---: | --- |
| Reversible limit | 2.01 | 1.00 | 0.47 | Standard potential in S7 against a hydrogen cathode; not reachable |
| Low | 4.2 | 0.945 | 1.04 | S5, example 6: small cell, close electrodes, 75 A/dm2, only 88 g/L product |
| **Working value** | **6.0** | **0.87** | **1.62** | S1, examples 1 and 2: alumina diaphragm, ammonium sulfate anolyte |
| Acid anolyte | 6.2 | 0.81 | 1.80 | S1, comparative example 1 |
| High | 7.8 | 0.818 | 2.24 | S2, comparative example 2 |

U and CE are sourced in every row, but from laboratory tests. **ASSUMED:** that a production cell
falls inside this range. As an outside check, S8 reports 0.85 kWh/lb (1.87 kWh/kg) at 4.9 V for a
cell that had run for 12 months. The equation then implies a CE of 61 %.

With a rectifier efficiency of 0.97 (**ASSUMED**, as in `chlor-alkali-1`) the working value is
1.67 kWh/kg of alternating current. Pumps, vacuum, chilling and drying come on top and are not
estimated. The Tier-0 entry's 1.57 kWh/kg sits near the working value, although its voltage and
current efficiency are both lower than those of S1.

### Gases and cell size at the working value

- Hydrogen: 8.83 / 0.87 = 10.2 kg/t, about 113 Nm3/t.
- Oxygen: at most 10.5 kg/t, if the whole 13 % loss is oxygen evolution. Part of the loss is
  hydrolysis or cathodic reduction of the product, so the real figure is lower.
- Current: 1 t/h needs 234.9 / 0.87 = 270 kA in total. At 6 kA/m2 (**ASSUMED**, inside the 4 to 12
  kA/m2 claimed in S3) that is 45 m2 of anode.
- Heat: 1.62 - 0.47 = about 1.1 kWh/kg goes to the electrolyte. This is a rough figure that ignores
  entropy effects and the energy held in the oxygen. Cooling is therefore a main utility.

### Constants and molar masses

All values are openly published. The Faraday constant is 96 485.332 C/mol, exact in the SI and
truncated here, from the 2022 CODATA set (S16). The ideal-gas volume of 22.414 L/mol at 273.15 K
and 101.325 kPa is from the same set (S17). Molar masses are our own sums of the abridged
standard atomic weights (S18): H 1.0080, N 14.007, O 15.999, Na 22.990, S 32.06, K 39.098.

| Species | Sum | g/mol |
| --- | --- | ---: |
| (NH4)2S2O8 | 2 N + 8 H + 2 S + 8 O | 228.190 |
| Na2S2O8 | 2 Na + 2 S + 8 O | 238.092 |
| K2S2O8 | 2 K + 2 S + 8 O | 270.308 |
| (NH4)2SO4 | 2 N + 8 H + S + 4 O | 132.134 |
| K2SO4 | 2 K + S + 4 O | 174.252 |
| H2SO4 | 2 H + S + 4 O | 98.072 |
| NaOH | Na + O + H | 39.997 |
| KOH | K + O + H | 56.105 |
| NH3 | N + 3 H | 17.031 |
| H2O | 2 H + O | 18.015 |
| H2 | 2 H | 2.016 |
| O2 | 2 O | 31.998 |

## Why a high current density and a divided cell

Water oxidation needs a lower potential than sulfate oxidation, so oxygen is the product the anode
would prefer. Three measures shift the balance:

1. **Anode and polariser.** Platinum has a high oxygen overvoltage, and small additions such as
   thiocyanate raise it further. S7 states that hardly any product forms on platinum without an
   inhibitor.
2. **High current density.** It drives the anode to the potential where sulfate discharges fast
   enough to compete. S1 to S3 ask for at least 40 A/dm2 (4 kA/m2). The evidence is not uniform:
   S4 still found 93 % at 2.9 A/dm2 with a guanidine polariser and a cation-exchange membrane. The
   minimum depends on the additive and cell, and should not be fixed as a constant.
3. **Concentrated sulfate.** S1 prefers 40 to 44 wt% ammonium sulfate in the anolyte feed.

The divider keeps peroxodisulfate away from the cathode, where it would be reduced back to
sulfate. It also keeps hydrogen and oxygen apart. It costs voltage and lets ions and water migrate.
It is a choice, not a strict need: S14 ran undivided cells for all three salts, at about 65 to 70 %
for ammonium, 60 to 65 % for sodium and 75 % for potassium. The divided cell is kept for the
ammonium case because of its higher efficiency and separate gases.

Temperature is a compromise. Warm electrolyte conducts better and holds more salt, but the product
hydrolyses to peroxomonosulfate. S1 gives 15 to 40 °C and ran near 29 °C. In S5 a longer batch
raised both product and peroxomonosulfate concentration while efficiency fell from 85 to 80 %, so
conversion per pass is a design variable.

## Separation train

Order: cells, vacuum crystalliser, centrifuge, dryer. Mother liquor and catholyte are mixed,
topped up with ammonium sulfate and polariser, neutralised and returned to the anode side.

Our own reduction of S1, example 2, which crystallised at 30 °C and 20 mmHg (2.7 kPa):

- Water evaporated: 1615.9 g anolyte - 526.8 g wet crystals - 403.9 g mother liquor = 685.2 g for
  511.0 g of dry crystals, or **1.34 kg/kg**.
- Crystal yield per pass: 511.0 / 565.6 = **90 %**; the remaining 54.5 g returns in the mother
  liquor. The 99.9 % recovery quoted in the patent counts only the newly formed product.
- Water removed in the dryer: 15.8 / 511.0 = 0.03 kg/kg.
- Evaporation duty: 1.34 × 2.43 MJ/kg (latent heat near 30 °C, **ASSUMED**) = about 3.3 GJ/t in a
  single effect.

At 2.7 kPa water condenses near 22 °C, so ordinary cooling water may not be cold enough. Compare
chilled water with vapour compression. The cell heat is of similar size to the evaporation duty,
but at about 30 °C it is too cold to use without a heat pump or flash evaporation of the anolyte.

## Library precedents (read-only)

| Entry | Comparable | Not comparable |
| --- | --- | --- |
| `chlor-alkali-1` | Divided cell, Faraday balance with specified voltage and current efficiency, oxygen as the anodic side reaction, rectifier, hydrogen handling, similar current density (6 kA/m2) | Chlorine leaves as a gas while peroxodisulfate stays dissolved and can decompose; brine purification, chlorine drying and caustic evaporation do not carry over; the 3.0 V must not be reused |
| `hydrogen-peroxide-1` | A peroxygen product that decomposes with heat and metal contamination; vacuum concentration at low temperature | Anthraquinone autoxidation: no cell, no salt, no crystals, an organic working solution. The old electrolytic peroxide route shares the cell step but is not modelled there |

`sodium-chlorate-1` is a closer precedent for the back end: vacuum crystallisation, centrifuge,
dryer and mother-liquor recycle for an oxidising salt. Its cells are undivided.

## Hazards that set the design

- **Self-heating decomposition.** S9 gives a self-accelerating decomposition temperature of 130 °C
  for dry ammonium salt in a 25 kg bag, but 45 °C or less at 5 % moisture. The sodium
  salt falls from 180 to about 60 °C and the potassium salt from 170 to about 70 °C.
- **Drying.** Wet cake is thus the sensitive state. In S1 it held about 3 % water. The dryer needs
  a low product temperature, short hold-up, no hot surfaces with settled product and a safe stop
  on loss of air flow. A dryer temperature limit needs test data and is not set here.
- **Storage.** Those values are for one bag. Larger packages lose heat more slowly, so silos and
  big bags need their own value. S6 advises against storage above 45 °C; the ammonium salt data
  sheet S10 recommends below 30 °C. Keep the salt dry and away from combustibles.
- **Contamination.** Rust, dust, metals, reducing agents, acids, bases and organics can start
  decomposition (S6, S9). It releases oxygen and acid fumes, and only much water stops it (S6). Use
  stainless steel 304 or 316 or suitable plastics for solutions, never copper alloys or iron. Solution
  vessels must be vented.
- **Gases.** Keep hydrogen apart from anode oxygen and detect diaphragm failure. In the conversion
  variants, ammonia can form explosive mixtures with air or with oxygen from decomposition (S11).
- **Health.** The Australian regulator's assessment (S12) classes the salts as skin and
  respiratory sensitisers, so dust containment at the dryer and packing is part of the boundary.
  Exposure limits must be taken from the site's regulator; none is quoted here.

## Open points

1. Capacity, site, product grade and particle size.
2. Voltage, current efficiency and current density of an operating plant, measured together with
   anolyte composition and conversion.
3. Platinum wear per t of product and the anode life. Two searches of open sources found no figure.
4. Diaphragm or membrane choice, with ion and water transport numbers; for the potassium variant,
   the efficiency conflict between S1 and S14 and the safe handling of mixed cell gas.
5. Split of the current loss between oxygen, hydrolysis and cathodic reduction.
6. Fate of the polariser, and the purge that controls it and iron.
7. Net ammonia and sulfuric acid make-up once both loops close. The ideal balance fixes only the
   net reaction.
8. Hydrogen use or venting, and treatment of the anode gas.
9. Property model: solid-liquid equilibrium of ammonium sulfate, ammonium peroxodisulfate,
   sulfuric acid and water at 15 to 50 °C, plus hydrolysis kinetics. An electrolyte activity model
   (Pitzer or eNRTL) is the candidate; parameters for the peroxodisulfate ion were not looked up.
10. Dryer type and conditions, and decomposition data for wet cake.

## Next deliverable

A **block flow diagram with a stream register** for the ammonium salt, closing the anolyte,
catholyte and mother-liquor loops on 1 t of crystals. Use 6.0 V and 0.87 as specified cell inputs,
never as predictions, and test them over the range above. S1, example 2 is the first benchmark,
because it ran one full recycle. Move to a balanced PFD only after points 2, 4 and 7 have a sourced
or owner-given basis.

## Sources

All read on 2026-12-27. Numbers are restated and recalculated here; no text, table or figure is
copied.

| ID | Source | Read |
| --- | --- | --- |
| S1 | [US 6,214,197 B1](https://patents.google.com/patent/US6214197B1/en), process for producing persulfate | description, examples 1 to 3, comparative example 1 |
| S2 | [US 6,200,454 B1](https://patents.google.com/patent/US6200454B1/en), process for producing sodium persulfate | operating data of the examples and comparative examples |
| S3 | [US 6,491,807 B2](https://patents.google.com/patent/US6491807B2/en), process for producing sodium persulfate | operating data of the examples, claim 4 |
| S4 | [EP 3 569 739 B1](https://patents.google.com/patent/EP3569739B1/en), ammonium persulfate with ammonia co-production | description, examples 1 to 3 |
| S5 | [US 4,310,394 A](https://patents.google.com/patent/US4310394A/en), peroxydisulfates of alkali metals and ammonium | side reactions, examples 1 to 6 |
| S6 | [Evonik, persulfates technical brochure](https://products.evonik.com/assets/78/48/Evonik_Persulfates_Technical_Information_Brochure_EN_Asset_2237848.pdf) | solubility, typical analysis, handling and decomposition sections |
| S7 | [Zhang, Sun and Cui (2020), RSC Adv. 10, 33928](https://doi.org/10.1039/d0ra04669h) | introduction (PMC9056715) |
| S8 | [US 2,589,982 A](https://patents.google.com/patent/US2589982A/en), electrolytic ammonium persulfate solutions | worked example |
| S9 | [United Initiators, persulfates brochure (2025)](https://www.united-initiators.com/-/media/files/download-center/new-brochures/2025/united_initiators_persulfates.ashx) | analytical data, safe handling |
| S10 | [United Initiators, APS-5F data sheet](https://www.united-initiators.com/files/APS-5F/United_Initiators_APS-5F_TDS_COS_EN.pdf) | storage data |
| S11 | [US 4,144,144 A](https://patents.google.com/patent/US4144144A/en), electrolytic sodium persulfate | background |
| S12 | [Australian industrial chemicals regulator, persulfates, human health tier II assessment](https://www.industrialchemicals.gov.au/sites/default/files/Persulfates_Human%20health%20tier%20II%20assessment.pdf) | sensitisation sections, in the Internet Archive copy |
| S13 | [US 4,802,959 A](https://patents.google.com/patent/US4802959A/en), peroxydisulfate on glassy carbon anodes | experimental set-up |
| S14 | [CA 1,062,195 A](https://patents.google.com/patent/CA1062195A/en), alkali persulfates in a cell with a titanium cathode | description, examples for all three salts |
| S15 | [US 2,281,090 A](https://patents.google.com/patent/US2281090A/en), electrolytic manufacture of potassium persulphate | description and claims, machine-read text with errors; its cell voltage was not legible and is not quoted |
| S16 | [NIST, CODATA 2022, Faraday constant](https://physics.nist.gov/cgi-bin/cuu/Value?f) | value page |
| S17 | [NIST, CODATA 2022, molar volume of ideal gas](https://physics.nist.gov/cgi-bin/cuu/Value?mvolstd) | value page |
| S18 | [CIAAW, abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | entries H, N, O, Na, S and K |
| Index | [Peroxo Compounds, Inorganic, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a19_177.pub2), pub2: **section 5.2, pp. 308-310** (production), with sections 5.1 (properties) and 5.3 (uses) | indexed through issue #1620 only; not read for this brief, no number taken |

Patent examples describe what the applicant reports, not a licence to operate; patent status was
not checked. Issue review and Project acceptance remain pending, calculation maturity is not
assessed, and nothing here authorises plant design or 3D work.
