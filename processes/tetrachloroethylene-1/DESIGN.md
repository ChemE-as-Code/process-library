# Tetrachloroethylene and trichloroethylene | design brief for #1544

A brief only: no flowsheet, plant balance or inventory. PCE is tetrachloroethylene
(perchloroethylene), TCE trichloroethylene, EDC ethylene dichloride (1,2-dichloroethane), VCM vinyl
chloride. **ASSUMED** marks a choice or estimate without a source.

## 1. Overlap check (2026-12-27)

No process folder and no `coverage.yaml` entry made PCE or TCE. The registry had PCE but not TCE,
which this change adds.

| Entry | Relation |
|---|---|
| [ethylene-dichloride-1](../ethylene-dichloride-1/DESIGN.md) | Makes the EDC feed: 50.3 t/h; this brief needs 3.9 t/h |
| [vcm-1](../vcm-1/DESIGN.md) | Oxychlorinates ethylene to EDC, a different reaction at lower temperature. Burns 33.0 kg of light and heavy ends per t of VCM (9.9 kt/a at 300 kt/a), a possible chlorinolysis feed |
| [chlorinated-residue-incineration-1](../chlorinated-residue-incineration-1/DESIGN.md) | Burns EDC/VCM residues to 30 wt% hydrochloric acid. The alternative to chlorinolysis for the same residues, and a pattern for this unit's heavy ends |
| [chlor-alkali-1](../chlor-alkali-1/DESIGN.md) | Chlorine, if it replaces hydrogen chloride (D-002); caustic soda for scrubbing |
| [mdi-1](../mdi-1/DESIGN.md), [tdi-1](../tdi-1/DESIGN.md) | Export 12.0 and 11.0 t/h of hydrogen chloride gas. [chlorine-from-hcl-1](../chlorine-from-hcl-1/DESIGN.md) already takes all of tdi-1's |
| [butane-isomerisation-1](../butane-isomerisation-1/DESIGN.md), [catalytic-reforming-1](../catalytic-reforming-1/DESIGN.md) | Consume PCE as chloriding agent: 6.73 and 0.35 kg/h, together 0.14 % of the 5000 kg/h proposed here. They do not set the capacity |

Neighbouring issues:

- **#1543** (vinylidene chloride): compared with its brief on an unmerged branch, not with the issue
  text. It chlorinates EDC to 1,1,2-trichloroethane and removes hydrogen chloride with caustic soda. The
  two share the EDC feed and chlorinated C2 heavy ends. PCE and TCE stay here, vinylidene chloride there.
- **#1545** (methyl chloroform, 1,1,1-trichloroethane, as a fluorocarbon feedstock): compared below, from
  the public issue page (read 2026-12-27; no comments, its boundary still to be agreed).
- #907, #905, #912, #915, #1128, #1343, #883, #603 and #174 are named by #1544. #905 is the issue of
  ethylene-dichloride-1 and #603 that of vcm-1; the others were not compared.

### Comparison with #1545

| Point | #1545, methyl chloroform | This brief | Overlap |
|---|---|---|---|
| Product | 1,1,1-trichloroethane | PCE, with TCE | None |
| Routes | Vinyl chloride and HCl to 1,1-dichloroethane, then photochlorination or thermal chlorination; vinylidene chloride and HCl; ethane and chlorine | EDC, HCl and air (D-001); alternatives B to E | No shared route. Ethane can start both (S2 here), with different chemistry and products |
| Feeds | Vinyl chloride and HCl of an EDC cracker, chlorine | EDC, HCl from mdi-1, air | HCl. vcm-1 returns all its cracker HCl to its own oxychlorination, so #1545 must settle its supply. This unit leaves 9.6 of mdi-1's 12.0 t/h |
| By-products | 1,1,2-trichloroethane and tetrachloroethanes, which #1545 names as feeds for vinylidene chloride and TCE units | Recycles its own chlorinated ethanes | **The one real link**: #1545's by-products could feed this reactor |
| Equipment | Hydrochlorination and photochlorination reactors, stabilised distillation | Fluidised oxychlorination bed, acid recovery, distillation | Only the patterns for distillation, vents and residues |

**Consequence.** #1545 stays a separate candidate, and 1,1,1-trichloroethane is outside this boundary. Its
by-products may cross this boundary as an optional feed that replaces EDC. They already carry more
chlorine, so they need less HCl than the 2 mol per mol of EDC:

- C2H3Cl3 + HCl + O2 → C2Cl4 + 2 H2O
- C2H2Cl4 + 0.5 O2 → C2Cl4 + H2O

The basis in section 5 leaves this feed out: #1545 gives no rate or composition, and the S1 runs used here
fed EDC. If both units are developed for one site, the later brief defines the transfer stream, so that
the by-product is counted once.

## 2. Sources

All were opened on 2026-12-27 unless marked not read. Facts are used in our own words; no text, table
or figure is reproduced. Reading a patent gives no right to practise it.

| Id | Source and locator | Read | Used for |
|---|---|---|---|
| S1 | [US 4 463 200 A](https://patents.google.com/patent/US4463200A/en) (1984), description, Examples I-IV, claims | yes | Oxychlorination conditions, conversion and selectivities |
| S2 | [US 3 642 918 A](https://patents.google.com/patent/US3642918A/en) (PPG, 1972), description, Examples I-VIII | yes; some OCR formulas and one yield are illegible and not used | Two-stage oxychlorination |
| S3 | [US EPA, EPA-450/2-89-013](https://www.epa.gov/sites/default/files/2020-11/documents/perchloroethylene-trichloroethylene.pdf) (1989), pp. 9-14, 17-36 | yes, text; figures and equation images not extracted | US routes and producers in 1988, separation trains |
| S4 | [US 6 060 630 A](https://patents.google.com/patent/US6060630A/en) (2000), description and example | yes | Thermal chlorinolysis |
| S5 | [US RE34 761 E](https://patents.google.com/patent/USRE34761E/en), description, Examples 1-10 | yes | Hydrodechlorination |
| S6 | [US 5 476 979 A](https://patents.google.com/patent/US5476979A/en) (1995), Examples 1-2 | in part | Hydrodechlorination |
| S7 | [US 3 631 207 A](https://patents.google.com/patent/US3631207A/en) (Detrex, 1971), description | in part | Dehydrochlorination of tetra- and pentachloroethane |
| S8 | [US 2 898 383 A](https://patents.google.com/patent/US2898383A/en) (1959), description | in part | Catalytic dehydrochlorination of tetrachloroethane |
| S9 | EPA rules under TSCA: PCE, [89 FR 103560](https://www.federalregister.gov/documents/2024/12/18/2024-30117/perchloroethylene-pce-regulation-under-the-toxic-substances-control-act-tsca); TCE, [89 FR 102568](https://www.federalregister.gov/documents/2024/12/17/2024-29274/trichloroethylene-tce-regulation-under-the-toxic-substances-control-act-tsca); TCE proposal of [14 October 2026](https://www.federalregister.gov/documents/2026/10/14/2026-20964/trichloroethylene-tce-regulation-under-the-toxic-substances-control-act-tsca-compliance-date) | in part | US limits on use, TCE volume |
| S10 | [Regulation (EU) No 348/2013](https://www.legislation.gov.uk/eur/2013/348/data.html), entry for TCE | in part | EU authorisation |
| S11 | `chemicals` 1.5.2 (Python package), ideal-gas formation enthalpies: ATcT for EDC, HCl, H2O, CO2; CRC for PCE, TCE | computed | Reaction heats |
| - | Ullmann, [Chloroethanes and Chloroethylenes, pub2](https://doi.org/10.1002/14356007.o06_o01.pub2), sections 2.4.3 and 2.5.3 | **not read** here; locator from #1544 | No number |
| - | ATSDR toxicological profiles of TCE and PCE, chapter 5 | **not read** (server refused) | No number |
| - | NIOSH Pocket Guide pages for TCE and PCE | **not read** (no text obtained) | No number |

## 3. Routes

Molar masses, kg/kmol: EDC 98.954, HCl 36.458, Cl2 70.900, O2 31.998, H2O 18.015, PCE 165.822, TCE
131.380, CCl4 153.811, C2H2 26.038, C3H8 44.097, H2 2.016. Every equation balances by element. The
HCl column is stoichiometric, in kg per kg of the named product.

| Route | Overall reaction | HCl, kg/kg |
|---|---|---|
| **A** Oxychlorination of EDC | C2H4Cl2 + 2 HCl + 1.5 O2 → C2Cl4 + 3 H2O | consumes 2 x 36.458 / 165.822 = 0.440 |
| | C2H4Cl2 + HCl + O2 → C2HCl3 + 2 H2O | consumes 36.458 / 131.380 = 0.278 |
| A with chlorine | C2H4Cl2 + Cl2 + O2 → C2Cl4 + 2 H2O | 0 |
| | C2H4Cl2 + 0.5 Cl2 + 0.75 O2 → C2HCl3 + 1.5 H2O | 0 |
| **B** Chlorinolysis, propane as example | C3H8 + 8 Cl2 → C2Cl4 + CCl4 + 8 HCl | makes 8 x 36.458 / 165.822 = 1.759 |
| | 2 CCl4 ⇌ C2Cl4 + 2 Cl2 | 0 |
| **C** High-temperature chlorination of EDC | C2H4Cl2 + 3 Cl2 → C2Cl4 + 4 HCl | makes 4 x 36.458 / 165.822 = 0.879 |
| | C2H4Cl2 + 2 Cl2 → C2HCl3 + 3 HCl | makes 3 x 36.458 / 131.380 = 0.832 |
| **D** Acetylene, catalytic cracking | C2H2 + 2 Cl2 → C2H2Cl4 → C2HCl3 + HCl | makes 36.458 / 131.380 = 0.278 |
| | C2H2 + 3 Cl2 → C2HCl5 + HCl → C2Cl4 + 2 HCl | makes 2 x 36.458 / 165.822 = 0.440 |
| D with lime | C2H2Cl4 + 0.5 Ca(OH)2 → C2HCl3 + 0.5 CaCl2 + H2O | 0; the chloride is lost as salt |
| **E** Hydrodechlorination of PCE | C2Cl4 + H2 → C2HCl3 + HCl | makes 36.458 / 131.380 = 0.278 |

The pentachloroethane line of route D is a net of tetrachloroethane dehydrochlorination, chlorine
addition to TCE and a second dehydrochlorination.

**A, oxychlorination.** S3 describes a single fluidised bed at about 425 °C and slightly above
atmospheric pressure, fed with EDC, chlorine or hydrogen chloride, oxygen and recycled organics; the
feed ratio moves the product between PCE and TCE. The crude is 85 to 90 wt% PCE plus TCE. S1 gives
350 to 475 °C (400 to 430 °C preferred) and reports runs at about 5 atm. S2 splits the duty over two
beds, about 371 °C (700 °F) then about 413 °C (775 °F), to limit burning and corrosion; it also starts
from ethane or ethylene. By-products: carbon oxides, water, dilute hydrochloric acid, higher chlorinated
ethanes. Industry: one US plant in 1988, PPG at Lake Charles, making both products (S3).

**B, chlorinolysis.** Feeds are C1 to C3 hydrocarbons or their chlorinated residues. S3 describes a
fluidised bed at about 500 °C and says most US PCE came from this route in the late 1980s, with Dow and
Vulcan plants listed. S4 works without a catalyst at 500 to 700 °C and 5 to 25 s. Its example,
1.95 bar(a) with zones at 615 and 560 °C, recycles carbon tetrachloride to extinction and imports more:

| S4 example, t/h | In | Out |
|---|---|---|
| Chlorinated hydrocarbons (30.0 % C, 3.9 % H, 66.1 % Cl) | 1.000 | - |
| Carbon tetrachloride, external | 0.643 | - |
| Chlorine, fresh | 2.065 | - |
| PCE | - | 2.061 |
| HCl | - | 1.421 |
| By-products | - | 0.226 |
| Total | 3.708 | 3.708 |

Our check: HCl is 1.421 / 2.061 = 0.689 kg/kg PCE. Carbon in is 0.300 + 0.643 x 12.011 / 153.811 =
0.350 t/h, and PCE carries 2.061 x 24.022 / 165.822 = 0.299 t/h, 85 % of it. The rest, with the missing
chlorine, fits by-products of 23 % C and 77 % Cl. The route makes no TCE.

**C, high-temperature chlorination.** EDC and chlorine at 400 to 450 °C near 1 atm without a catalyst;
other C2 chlorides and recycles can be fed (S3). By-products: hydrogen chloride and tars. In 1988 Dow at
Freeport made TCE this way, with PCE as by-product, and Occidental at Deer Park made PCE (S3).

**D, acetylene.** Tetrachloroethane is dehydrochlorinated with lime, which loses the chloride as salt
(S7, S8), over activated carbon in the liquid phase at about 150 to 300 °C (S7), or over barium chloride
on carbon at about 177 to 371 °C (350 to 700 °F) with conversion held to 50 to 85 % (S8). Once the main
route for both products, it had no US plant left by the late 1980s because acetylene was expensive (S3).
Its use elsewhere today was not sourced.

**E, hydrodechlorination.** Gas phase over copper with a little rhodium or palladium on carbon at 150 to
250 °C and 1 to 10 bar(a) (S5). S5 holds 40 % conversion at 195 °C for 900 h. S6 reports 73.7 %
conversion with 95.5 % selectivity to TCE at 200 °C (platinum, tin, copper). Over-reduction gives
dichloroethylenes. It converts PCE to TCE and so needs a PCE plant first. Industrial status not sourced.

## 4. Decisions proposed

**D-001. Route: single-stage fluidised-bed oxychlorination of EDC (A), run PCE-rich.**

- It makes both products of #1544 in one reactor and consumes hydrogen chloride, of which the library
  has a surplus.
- Its feeds are library products, and S1 gives conversion and selectivities for the reactor.
- Weak point: 15 % of the EDC carbon burns to carbon oxides in the basis run.

| Rejected | Reason |
|---|---|
| B | Best closed open-literature example, but makes no TCE, 0.69 kg of HCl per kg of PCE, and depends on carbon tetrachloride recycle. **The first alternative** if the aim becomes a sink for vcm-1's residues |
| C | Half of the chlorine fed leaves as HCl at best for PCE (4 of 8 atoms); no yield found in an open source |
| D | Needs acetylene; lime loses chloride; no evidence of current economics found |
| E | A step downstream of a PCE plant, for a product whose main US use is being phased out (section 7) |
| A in two stages (S2) | Second reactor; final yields not legible in the source read. Keep as an option if carbon burning governs |

**D-002. Chlorinating agent: dry hydrogen chloride gas.** S1's runs of Example I feed it. mdi-1 exports
enough: 2.38 of 12.0 t/h. Its gas carries about 740 ppmv of monochlorobenzene, whose fate in the
reactor, including chlorinated aromatics, must be settled first. Chlorine from chlor-alkali-1 is the
alternative and closes the HCl balance without an import.

**D-003. Oxygen source: air**, as in S1. It costs a vent carrying about 7 t/h of nitrogen, with
chlorinated vapours to abate. Oxygen from asu-1 is the alternative (S3 names oxygen).

**D-004. Basis run: S1 Table IB, run series 1.** The TCE share is adjustable: with HCl/EDC at 1.38, 1.66
and 1.85, S1's Table IV gives PCE selectivities of 56.8, 76.8 and 80.1 % and TCE 22.0, 4.6 and 1.1 %.
The middle run is kept because TCE demand is falling and its data are the most complete.

## 5. Basis

| Item | Value | Status |
|---|---|---|
| Capacity | 40 kt/a PCE | ASSUMED; for scale, S3 uses 54 kt/a for a US TCE plant (1983) |
| Operating time | 8000 h/a, so 5000 kg/h | ASSUMED |
| Geography | Generic site beside an EDC and an isocyanate plant | ASSUMED |
| EDC feed | Liquid, 99.7 mol%, ethylene-dichloride-1's product; vaporised at the reactor | Library value |
| HCl feed | Dry gas, ≥ 99.9 mol% | ASSUMED; supplier's trace organics open (D-002) |
| Air | Ambient, dried, compressed | ASSUMED |
| Reactor | 413 °C, 5.0 atm(a), 0.62 ft/s (0.19 m/s) | S1, 2 inch bed |
| Catalyst | 15 wt% CuCl2, 10 wt% KCl on microspheroidal alumina, 190 m2/g, 60 µm | S1 |
| Feed ratio, mol per mol EDC | HCl 1.66, O2 1.68 | S1 |
| HCl conversion | 80.2 % | S1 |
| EDC selectivity | PCE 76.8, TCE 4.6, CO + CO2 15.2 %; the other 3.4 % not named | S1 |
| EDC conversion | 100 % | ASSUMED; S1 does not state it |
| PCE product | Liquid, 25 °C, ≥ 99.9 wt%, neutral, dry | ASSUMED. S1 notes fluorocarbon use often needs impurities below 50 ppm |
| TCE product | Liquid, 25 °C, ≥ 99.5 wt% | ASSUMED |
| Unknown | Catalyst life and losses, steam, power, cooling, stabilisers, impurity limits, abatement duty, land, cost | No value given |

**Boundary, gate to gate.** Inside: EDC vaporiser, air compression, reactor with steam generation,
condensers, decanter, HCl absorber, azeotropic drying, PCE/TCE column, TCE column, heavy-ends column, PCE
column, neutralisation and drying, recycle of light and heavy organics, vent abatement and product
storage. This sequence follows S3's description of the industrial plant. Outside, but counted in a later
inventory: feed production, utilities, incineration of tars and spent catalyst, wastewater treatment.
Excluded: product use and distribution.

**Separation notes.** S1 gives normal boiling points of 86.7 °C for TCE, 113.9 °C for
1,1,2-trichloroethane, 120.8 °C for PCE and 130.5 °C for 1,1,1,2-tetrachloroethane. The two chloroethanes
make the PCE cut hard, so their absence in the basis run matters.

## 6. Hand check of the basis run

Basis 1 mol EDC, once through, no recycle, all carbon oxides taken as CO2 (ASSUMED). PCE made:
0.768 x 165.822 = 127.351 g; the figures below are divided by it.

| In, kg/kg PCE | | Out, kg/kg PCE | |
|---|---|---|---|
| EDC 98.954 / 127.351 | 0.7770 | PCE | 1.0000 |
| HCl 1.66 x 36.458 / 127.351 | 0.4752 | TCE 0.046 x 131.380 / 127.351 | 0.0475 |
| O2 1.68 x 31.998 / 127.351 | 0.4221 | CO2 2 x 0.152 x 44.009 / 127.351 | 0.1051 |
| | | HCl unconverted 0.198 x 0.4752 | 0.0941 |
| | | Water 2.6013 x 18.015 / 127.351 | 0.3680 |
| | | O2 unconverted | 0.0189 |
| | | Other organics | 0.0408 |
| Total | 1.6743 | Total | 1.6744 |

- **What the balance infers, not S1:** the unnamed 0.034 mol of C2 organics takes the remaining chlorine,
  2 + 1.66 x 0.802 - 4 x 0.768 - 3 x 0.046 = 0.1213 mol, or 3.57 Cl per molecule. That is physically
  possible (tetrachloroethane has 4), so S1's figures are consistent with full EDC conversion. It is not
  proof. Water (2.6013 mol) and unconverted oxygen follow by difference with the others taken as
  saturated ethanes (C2H2.43Cl3.57).
- **Oxygen:** the two reactions need 0.5 + 0.5 x 1.66 = 1.33 mol, so 1.68 mol is 26 % excess, as S1 reports.
- **Rates at 5000 kg/h PCE:** EDC 3885, HCl 2376, O2 2111 and TCE 237 kg/h. Unconverted HCl (470 kg/h)
  with the reaction water (1840 kg/h) would make 470 / 2310 = 20 wt% acid if all of both condensed.
- **Chlorine use:** 3.072 of the 3.66 mol Cl fed ends in PCE, 84 %; with TCE 3.21, 88 %.
- **Heat (S11, ideal gas, 298 K):** -422 kJ/mol for EDC to PCE, -270 to TCE, -1083 for burning EDC to
  CO2, HCl and water. Weighted by the selectivities: 0.768 x 422 + 0.046 x 270 + 0.152 x 1083 =
  501 kJ/mol EDC, or 3.9 MJ/kg PCE (5.5 MW). A third comes from burning. Feed heating, the other organics
  and CO formation are left out, so this is not a steam credit.

## 7. Hazards and limits on use

- **Toxicity.** EPA describes PCE as neurotoxic and likely carcinogenic to humans (S9); the EU lists TCE as
  a category 1B carcinogen (S10). EDC is also toxic and flammable. Closed handling and leak control are
  design requirements: S3 names equipment leaks as the largest PCE source of all three US routes.
- **Reactor.** EDC with oxygen at 413 °C and 5 atm needs a flammability study, a feed interlock and relief
  sizing. Loss of cooling raises burning, which is the more exothermic reaction.
- **Corrosion.** Hot HCl, chlorine and water. S2's pilot used nickel; condensing sections need separate
  selection.
- **By-products to screen.** Phosgene and dichloroacetylene, as #1544 warns; S7 confirms that strong
  alkali can dehydrochlorinate the products further, so TCE is not to be contacted with strong caustic.
  Dioxins and hexachlorobenzene in heavy ends and spent catalyst are an ASSUMED concern by analogy with
  vcm-1's oxychlorination.
- **US.** The 2024 rules ban most PCE uses, including dry cleaning, by phase-out, but allow PCE to make
  HFC-125 and HFC-134a under workplace controls. TCE is to be banned; its use for HFC-134a, about 83.6 % of
  its volume, ends after 8.5 years. TCE's total US volume was 100 to 250 million lb/a (45 to 113 kt/a) in
  2016 to 2019 (S9). EPA proposed in October 2026 to move some TCE dates, so check the state in force.
- **EU.** TCE has needed authorisation since its sunset date of 21 April 2016 (S10). PCE's EU status was
  not checked.
- **Consequence.** The brief designs for PCE and treats TCE as a by-product to minimise. HFC phase-down
  also puts PCE feedstock demand at risk (S9).

## 8. The present Tier 0 estimates

`tetrachloroethylene-from-ethylene-chlorine` in `lci/open/chemicals-feeds-c2.yaml` uses
C2H4 + 4 Cl2 → C2Cl4 + 4 HCl: 1.710 kg Cl2 and 0.169 kg ethylene per kg, with ASSUMED 0.3 kWh of
electricity and 3.0 kWh of steam heat. This change leaves it and its mapping as they are. It omits:

- the use of 0.879 kg/kg of HCl, which gets no credit, so PCE carries all the chlorine;
- carbon loss, 15 % to carbon oxides in S1, and the direct CO2 of up to 0.105 kg/kg;
- the TCE co-product, other organics, tars, dilute acid and catalyst;
- emissions of PCE, TCE and EDC to air and water;
- any sourced energy figure.

A later dataset must replace the energy guesses, include recycle, state the allocation between PCE and TCE,
add the emissions, and link EDC and HCl to library producers. `trichloroethylene-ethylene-chlorination` in
`lci/open/chemicals-organics-b3.yaml` has the same gaps for TCE.

## 9. Gaps, open points and next deliverable

**Benchmark gaps.** No open value was found for steam, power, cooling, catalyst use or overall plant yield
with recycle. S3's emission factors date from 1983 and relate to capacity, so they bound a modern plant only
loosely. S1 is a 2 inch bed, not a plant.

**Model gaps.** No kinetics for the EDC oxychlorination network or the burning reactions. VLE of PCE, TCE,
EDC and the chloroethanes, and their liquid-liquid split with water, need measured data; an activity model
(NRTL) with checked parameters is suggested for the organics and an electrolyte model for aqueous HCl. Fluidised
bed scale-up, attrition and catalyst volatility are not modelled.

**Open for a person**

1. Accept or reject D-001 to D-004, the capacity and the product grades.
2. Confirm the split with #1543 and #1545 proposed in section 1; compare #907 and the others named there.
3. Decide whether a sink for vcm-1's residues matters more than TCE co-production; if so, choose route B.
4. Say whether mdi-1's gas can be fed, or whether chlorine is used.
5. Read the Ullmann sections and the LVOC BREF for plant figures that may be cited.

**Recommended next deliverable:** a block flow diagram with a balance of the basis run including organics
recycle and acid recovery, in hydrogen chloride and chlorine variants. It should come before any inventory
revision. Acceptance of this brief by a person stays open.
