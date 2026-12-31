# Chemical vapour deposition: low-emissivity tin oxide coating on float glass

Discovery brief for [#1302](https://github.com/ChemE-as-Code/process-library/issues/1302) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

Chemical vapour deposition (CVD) is a technique, not a product. This brief selects one product made
with it: **4 mm float glass with a 320 nm coating of fluorine-doped tin oxide (SnO₂:F), deposited at
atmospheric pressure on the hot glass ribbon of a float line**. The coating reflects heat, and the
glass is sold for insulating windows.

The brief is unreviewed, its maturity is not assessed and no process ID is reserved.
**ASSUMED** marks a screening choice, **OPEN** a missing fact and *calculated* a result worked out
here. Numbers in square brackets refer to the [source register](#source-register).

**Main results per 1,000 m² of coated glass** (*calculated*):

- The film weighs only **2.2 kg**, on 10,000 kg of glass.
- It takes **8.2 kg of dimethyltin dichloride**, because only about **40% of the tin** ends up on the
  glass. This yield comes from one patent example, not from plant data.
- The other 60% leaves in the exhaust. After oxidation and scrubbing that means **3.4 kg of tin oxide
  dust and 2.7 kg of hydrogen chloride** to capture.

## Which CVD product?

| Product | Decision | Reason |
| --- | --- | --- |
| **Low-emissivity coated float glass** | **Selected** | Sold by area with a clear acceptance test. Continuous, and a patent example gives enough data for a tin balance. No brief covers it |
| Coated cutting insert | Not selected | An optional step in the [cemented carbides brief](1609-cemented-carbides.md) |
| Epitaxial silicon wafer | Not selected | Next to [semiconductor fabrication](1235-semiconductor-fabrication.md). No open data on gas use per wafer was found in a short search |
| Diamond, boron nitride, optical fibre, thin-film absorbers | Not selected | See the briefs for [diamond](778-industrial-diamond.md), [boron nitride](747-boron-nitride.md), [optical fibre](985-optical-fibre.md) and [thin-film PV](1660-thin-film-pv-modules.md) |
| Bulk polysilicon | Not selected | A deposited solid, not a coating. See [polysilicon](1148-polysilicon.md) |

## Product specification

| Item | Screening value | Basis |
| --- | --- | --- |
| Substrate | Clear soda-lime float glass, 4 mm, 10 kg/m² | Thickness as in the reference product of [1, p. 1]. Mass *calculated* at 2,500 kg/m³ [2, p. 8] |
| Topcoat | SnO₂:F, 320 nm | [3, col. 7]; also the preferred thickness in [4, col. 5] |
| Undercoat | Silicon oxycarbide, 75 nm | Middle of the 70–80 nm range preferred in [5, col. 9–10]. It suppresses interference colours |
| Emissivity | Below 0.20 | Preferred limit in [4, col. 5]. A 320 nm film reached 0.17 [4, col. 7] |
| Sheet resistance | About 14 ohms per square | Average in the example used for the balance [3, col. 7] |
| Product standard | EN 1096 | Named by a manufacturer [1, p. 3]. The standard itself was not read, and its limits are **OPEN** |

**Functional unit:** 1,000 m² of coated glass, 4 mm thick, with a 320 nm topcoat, before cutting
losses.

## Which CVD variant?

| Variant | Decision | Reason |
| --- | --- | --- |
| **Thermal, atmospheric pressure, on the float line** | **Selected** | The ribbon is already at 593–649 °C [3, col. 7], so the glass needs no reheating or vacuum |
| Aerosol-assisted, atmospheric pressure | Second case | Suits precursors that are hard to vaporise. An open scale-up model exists [6], but with a generic reaction scheme. It predicts large droplet losses in the feed pipes |
| Low-pressure thermal | Not selected | Needs a vacuum chamber, which a continuous ribbon cannot enter without being cut (own judgement) |
| Plasma-enhanced | Not selected | Its advantage is a cool substrate, for example 200–300 °C for [amorphous silicon](1660-thin-film-pv-modules.md). Here the glass is already hot |

**The main competitor is not CVD.** Sputtering is done off-line, in vacuum chambers [7, p. 119]. It
belongs with [#1367](https://github.com/ChemE-as-Code/process-library/issues/1367).

**Precursor.** The base case is dimethyltin dichloride with hydrogen fluoride, because that example
has the data for a balance. Monobutyltin trichloride with trifluoroacetic acid [4, col. 4; 5, col. 10]
and tin tetrachloride with hydrogen fluoride [7, p. 281] are alternatives.

## Route and boundary

| Step | What happens | Evidence |
| --- | --- | --- |
| 1. Undercoat | Silane, carbon dioxide and ethylene in nitrogen react on the ribbon in the float bath | [5, col. 9–11] |
| 2. Vaporise | Tin compound evaporated into helium at about 177 °C. Hydrogen fluoride solution and water evaporated separately at about 204 °C | [3, col. 6] |
| 3. Mix | Oxygen is added to the tin stream, then the two streams join just before the coater | [3, col. 4, 6] |
| 4. Topcoat | The gas reacts on the ribbon, which moves at 11.8 m/min | [3, col. 7] |
| 5. Exhaust | Slots beside the nozzle draw off unused reactant and by-products | [4, col. 4–6] |
| 6. Clean the undercoat gas | Thermal incinerator, cooling, bag filter for silica | [7, p. 281] |
| 7. Clean the topcoat gas | High-temperature reactor, electrostatic precipitator for tin oxide, packed scrubber for halides | [7, p. 281] |

Steps 1 to 5 combine several patents. Steps 6 and 7 describe one real installation, which used tin
tetrachloride. No single plant is documented from end to end.

| Gate | Included | Outside |
| --- | --- | --- |
| **In** | Hot glass ribbon, tin compound, hydrogen fluoride, silane, carbon dioxide, ethylene, oxygen, helium, nitrogen, water, caustic soda, gas, power | Glass melting and forming, making the precursors |
| **Process** | Vaporising, mixing, both coaters, **all exhaust abatement**, coater cleaning | Annealing, cutting, tempering, assembly into windows |
| **Out** | Coated ribbon | Delivery and use |
| **Waste** | Tin oxide dust, silica dust, spent scrubber liquor, cleaned exhaust | Off-site treatment. Tin recovery from the dust is **OPEN** |

There is no co-product. No chamber cleaning gas is used in the base case, because the coater is open
to the ribbon (**ASSUMED**). How often it is cleaned, and with what, is **OPEN**.

## Screening balance for the topcoat

### Tin yield

All values are from the hydrogen fluoride example in [3, col. 6–7], per metre of coated width:

- **Gas:** 395 standard L/min with 2.5 mol% tin compound. At 22.414 L/mol that is 0.4406 mol Sn/min.
- **Glass:** 466 in/min = 11.84 m/min, so 11.84 m²/min.
- **Film:** 320 nm × 6.95 g/cm³ [8] = 2.224 g/m². Divided by 150.71 g/mol, that is 14.76 mmol/m².
- **Tin on the glass:** 14.76 × 11.84 / 1,000 = 0.1747 mol/min.
- **Tin yield:** 0.1747 / 0.4406 = **39.6%**.

The patent does not define its standard litre. With gas at 20 °C the yield would be 42.5%. The film is
taken as dense, pure SnO₂ (**ASSUMED**), so a porous film would mean a lower yield. The comparative
example in the same patent, with trifluoroacetic acid, gives 40.3%.

### Precursor and exhaust

Everything that leaves the coater is taken as fully oxidised (**ASSUMED**):

(CH₃)₂SnCl₂ + 4 O₂ → SnO₂ + 2 CO₂ + 2 HCl + 2 H₂O

- **Stoichiometric demand:** 14.757 mol × 219.68 g/mol = 3.24 kg per 1,000 m².
- **Actual demand:** 3.242 / 0.3965 = **8.18 kg**.
- **Tin not deposited:** 37.22 − 14.76 = 22.46 mol, or 2.67 kg Sn.

| In, per 1,000 m² | kg | Out, per 1,000 m² | kg |
| --- | ---: | --- | ---: |
| Dimethyltin dichloride | 8.18 | SnO₂ on the glass | 2.22 |
| Oxygen | 20.44 | SnO₂ dust | 3.39 |
| Water | 6.60 | Hydrogen chloride | 2.71 |
| Helium | 1.75 | Hydrogen fluoride | 0.21 |
| Hydrogen fluoride | 0.21 | Carbon dioxide | 3.28 |
| | | Water | 7.94 |
| | | Oxygen | 15.67 |
| | | Helium | 1.75 |
| **Total** | **37.17** | **Total** | **37.17** |

- **Fluorine in the film** is neglected, so hydrogen fluoride leaving is an upper limit.
- **Neutralisation:** the acids need 3.39 kg NaOH and give 4.35 kg NaCl and 0.44 kg NaF.
- **Helium** is 9.8 m³ (0 °C, 1 atm). It is scarce, and the patent also allows nitrogen
  [3, col. 4]. Check whether the yield holds with nitrogen.
- **Bath gas and air** drawn into the exhaust are not counted. Their flow is **OPEN** and sets the size
  of the abatement plant.

**Undercoat.** At 75 nm and 2.2 g/cm³, treated as SiO₂ (both **ASSUMED**), it weighs 0.17 kg and needs
at least 0.09 kg of silane. The actual silane demand is **OPEN**.

### Sensitivity to the tin yield

| Tin yield | Tin compound, kg | SnO₂ dust, kg | HCl, kg |
| ---: | ---: | ---: | ---: |
| 30% | 10.81 | 5.19 | 3.59 |
| **39.6%** | **8.18** | **3.39** | **2.71** |
| 60% | 5.40 | 1.48 | 1.79 |

If only 85% of the coated area is sold (**ASSUMED**), the tin compound rises from 8.18 to 9.62 kg per
1,000 m² sold.

### Checks

- **Film mass:** both layers make up 0.024% of 4 mm glass. A manufacturer states less than 0.02% for
  its range of coated glasses [1, p. 3]. The size is right, but this film is slightly above that
  limit, so commercial films may be thinner.
- **Line rate:** a 3.5 m coated width (**ASSUMED**) at 11.84 m/min gives 2,490 m²/h, or 597 t/d of
  glass. That fits the 400–700 t/d of most European float tanks, as cited in the
  [glass brief](1019-glass-manufacture.md). The coater would use about 20 kg/h of tin compound.

### Energy

The heat for the reaction comes from the glass. Gas and power for vaporising, thermal oxidation, fans
and scrubbing are **OPEN**: no metered data was found, and the oxidiser load depends on the unknown
exhaust flow. How far the coater cools the ribbon is also **OPEN**.

## Emissions and safety

- **Reported emission levels** after the abatement in steps 6 and 7: particulates 15, hydrogen chloride
  5, fluorides (as HF) below 1 and metals below 5 mg/Nm³ [7, p. 281]. They cannot be turned into kg per
  1,000 m² without the exhaust flow.
- **Dimethyltin dichloride** is toxic if swallowed, fatal if inhaled and corrosive to skin [9].
  Hydrogen fluoride and silane, which can ignite in air, also need dedicated gas handling.

## Deployment

- **Commercial use is documented.** Pilkington sells an on-line coated low-emissivity glass [10], and
  AGC declares a range of coated glasses made by releasing reactive gases onto the ribbon [1, p. 3].
- **Share:** Pilkington states that its plants make about half of all pyrolytic glass sold [11]. This
  is an undated company claim.
- **Few lines have it.** The EU reference document says that very few flat glass plants coat on-line
  [7, p. 58].
- **OPEN:** which plants use dimethyltin dichloride today, how many days a year they coat, and their
  output.

## Links to the library

| Item | Connection |
| --- | --- |
| Open activity `glass-flat-float` | Supplies the substrate: 10,000 kg per 1,000 m². It states that coatings are not counted, so adding this process does not count them twice |
| [Glass brief](1019-glass-manufacture.md) | Lists float glass as its second case. A float model there would supply the ribbon |
| [Organotin brief](1703-organotin-compounds.md) | Makes dimethyltin dichloride as an intermediate. A purified grade could be the feed here |
| [Monosilane brief](1696-monosilane-disilane.md) and `hydrogen-fluoride-1` | Supply silane and hydrogen fluoride |
| [Helium brief](1126-helium-recovery.md) | Supplies the carrier gas |
| [Thin-film PV brief](1660-thin-film-pv-modules.md) | Buys glass with a conductive oxide coating, about 0.5 µm thick. Scale the tin use by thickness only as a first estimate |

The coating is a tiny part of the product by mass. The glass will probably dominate most footprint
results, so this process matters mainly for tin use, toxic feed handling and exhaust treatment.

## Before a process folder

| Gap | Needed |
| --- | --- |
| Tin yield | Plant or pilot tin balance: tin fed, on the glass and in the dust. Drives feed and waste |
| Exhaust flow | Measured flow and composition for both coaters. Sets oxidiser fuel, fan power and emissions |
| Undercoat | Silane yield, film density and composition |
| Carrier gas | Helium or nitrogen in current practice |
| Reaction kinetics | Rate data for the tin compound with water and oxygen, to replace the fixed yield |
| Saleable area | Edge trim, colour rejects and changeover losses |
| Dust and cleaning | Fate of the tin oxide, cleaning interval and coater deposits |
| Deployment | A permit or operator statement naming precursor, abatement and capacity |

**Recommendation: keep P3.** The product and boundary are clear, but the balance rests on one patent
example. Start a process folder once the tin yield and exhaust flow have a second source, and
preferably after a float glass model exists. It would then be a coating module on that line.

## Source register

Links were read on 2026-12-31. Only facts are used, in our own words. No text, table or figure is
copied, and no licensed database was used. Patents were read as scans.

| Key | Source | Parts used | Reuse basis |
| --- | --- | --- | --- |
| 1 | AGC Glass Europe (2016), [environmental product declaration for pyrolytic coated glasses](https://www.glasgruppen.se/wp-content/uploads/2023/02/AGC-EPD-HARD-COATED-vEN.pdf), distributor copy | pp. 1, 3 | Copyrighted, facts cited |
| 2 | Cebrace (2022), [environmental product declaration for on-line coated glass](https://sostenido.com.co/sites/default/files/webform/ficha_de_producto/484/CEBRACE_-_EPD_Online_coatings__Pyrolytic_process__-_3_to_10_mm_EN.pdf), third-party copy | p. 8, density | Copyrighted, one value cited |
| 3 | [US 5,698,262](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5698262) (1997), tin oxide coating on glass | col. 3–7, both examples | Patent, facts cited |
| 4 | [US 4,853,257](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4853257) (1989), tin oxide on float glass in the tin bath | col. 3–7 | Patent, facts cited |
| 5 | [US 9,487,438](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9487438) (2016), insulating glass with a tin oxide coating | col. 9–11 | Patent, facts cited |
| 6 | Filho, Carmalt, Angeli and Fraga (2020), Ind. Eng. Chem. Res. 59, 1249–1260, [doi:10.1021/acs.iecr.9b05869](https://doi.org/10.1021/acs.iecr.9b05869) | **Paper not read.** Known here from the summary in #1302 | CC BY |
| 7 | Scalet et al., JRC (2013), Best Available Techniques Reference Document for the Manufacture of Glass, EUR 25786 EN, [JRC78091](https://publications.jrc.ec.europa.eu/repository/handle/JRC78091). Read in a [copy of the March 2012 text](https://mepr.gov.ua/wp-content/uploads/2023/05/GLS_Adopted_03_2012_0_ENG.pdf) | Printed pp. 58, 119, 281 | EU reuse with acknowledgement |
| 8 | PubChem, [tin(IV) oxide](https://pubchem.ncbi.nlm.nih.gov/compound/16747781#section=Density) | Density, 6.95 g/cm³ | Fact cited |
| 9 | PubChem, [dimethyltin dichloride](https://pubchem.ncbi.nlm.nih.gov/compound/12955) | Molar mass, hazard classes | Facts cited |
| 10 | Pilkington, [K Glass page](https://www.pilkington.com/en-gb/united-kingdom/architectural-and-technical-glass/product-categories/thermal-insulation/pilkington-k-glass-n) | Product description | Copyrighted, facts cited |
| 11 | Pilkington, [coating technology sheet](https://my.pilkington.com/-/media/pilkington/site-content/global-website/about/education/datasheet4coatingtechnologyproducts.pdf), undated | p. 1 | Copyrighted, one claim cited |

**Encyclopedia chapters.** The Kirk-Othmer record is Chiu, "Chemical Vapor Deposition" (2003),
[doi:10.1002/0471238961.0308051303080921.a01](https://doi.org/10.1002/0471238961.0308051303080921.a01).
Only its Crossref metadata was read. The Ullmann chapter "Thin Films" is known only from the summary in
the issue. No value here comes from either, and their relevant sections are **OPEN**.

**Not reached.** The Illinois Pollution Control Board site, which holds the air permit case for
Pilkington's Ottawa plant, answered that its service was unavailable. University College London's copy
of [6] refused access. Neither was tried again, and their content is **OPEN**.
