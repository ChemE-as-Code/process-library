# Dimethyl sulfoxide · defined brief for #1634

[Issue #1634](https://github.com/ChemE-as-Code/process-library/issues/1634) · P3 · parents
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · `dimethyl-sulfoxide` is a candidate name,
not a reserved process ID. No maturity is claimed. **Acceptance of this brief by a person is still open.**

**Proposal.** Oxidise dimethyl sulfide (DMS) in the liquid phase with nitrogen dioxide dissolved in recycled
dimethyl sulfoxide (DMSO). Turn the nitric oxide back into nitrogen dioxide with oxygen in a separate vessel, and
wash it out of the gas with product DMSO. The DMS comes from a dedicated methanol and hydrogen sulfide unit,
because the by-product of the library's methanethiol plant covers only about 12 % of the need. Dimethyl sulfone
is a waste of this process. Saleable sulfone is a separate process.

Numbers in brackets refer to the source register at the end. "Calculated" values are our own arithmetic.

## Basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of DMSO (100 % basis) in solvent-grade liquid at the plant gate | proposed |
| Capacity | 10 kt/a, the capacity announced for a DMSO joint venture in Cangzhou, China [1] | sourced size, choice open |
| Operating time | 8000 h/a, so 1.25 t/h | ASSUMED |
| Geography | generic site, dataset location GLO. An East Asian site is the natural variant, because [1] describes one | ASSUMED |
| Product | at least 99.9 wt% DMSO, at most 0.1 wt% water, no free acid | ASSUMED; [2] uses general industry-grade DMSO of 99.9 wt% as its feed |
| Odour | a limit is needed but not set. [2] rates its industry-grade feed 3 on a scale of 0 to 5 | open |
| Product state | liquid, kept above its melting point of about 18.5 °C (291.65 K [3]) in tanks and lines | sourced |
| DMS feed | liquid, taken as pure in the balance | ASSUMED; methanethiol, water and methanol limits open |
| Oxygen | 90 % O₂ from pressure swing adsorption (PSA), as used in [4] and [5] | proposed; a pipeline supply from `asu-1` is the variant |

**Inside the boundary:** DMS storage, oxidation, nitric oxide reoxidation, nitrogen dioxide absorption, degassing,
acid neutralisation, vacuum distillation, final off-gas scrubbing, and the oxygen supply if made on site.

**Outside, but linked:** DMS production, nitrogen oxide make-up, utilities, and treatment of the scrubber liquor and
the distillation residue. Their burdens count in a cradle-to-gate result. Pharmaceutical grade, packaging, use and
solvent recovery at customers are out of scope.

## Route comparison

| Route | What the open sources show | Decision |
|---|---|---|
| **A. Liquid phase, NO₂ in DMSO, separate reoxidation** | Continuous laboratory plant, 97.3 % yield of pure DMSO, less than 0.2 vol% nitrogen oxides in the waste gas [4] | **Reference** |
| B. Liquid phase, oxygen fed to the reactor, NOx as catalyst | Patent of a DMSO producer: 10 to 50 °C, about atmospheric pressure, 99 % conversion to DMSO in laboratory examples; it calls NOx-catalysed liquid-phase oxidation the conventional process [5] | Variant with the strongest industrial link |
| C. Gas phase, oxygen or air with a little NOx | 85 % yield with oxygen and 75 % with air, with methanesulfonic acid as by-product [6]. A later unit with cooled surfaces reports 98 to 100 % at about 50 kg/h [7] | Not selected: DMS vapour and oxygen are mixed on purpose |
| D. Hydrogen peroxide over titanium silicalite | Best listed example: 92 % DMS conversion, 98 % selectivity, 94 % peroxide use [8] | Not selected: laboratory evidence only |
| E. Nitric acid | Named as an oxidant in the background of [8]; no data read | Not selected |
| F. Ozone, electrochemical, oxygen without NOx | No open process source read | Not selected |

**Industrial or laboratory?** [1] shows that Toray Fine Chemicals made DMSO at scale, and [5] is that company's
patent. Together they support the NOx and oxygen route as industrial, but neither says which flowsheet a plant runs.
All yields above are patent claims, not plant data.

**The two Ullmann notes in the issue.** One lists oxygen as an alternative without evidence of industrial use, the
other lists it as industrial. Route B explains part of this: oxygen is fed to the reactor and is the net oxidant, but
NOx is needed as the catalyst. We found no open source for a plant that uses oxygen under pressure without NOx, so
that claim stays unconfirmed.

**Why A and not B.** In A the DMS is washed out of the gas before oxygen is added, which [4] presents as the way to
rule out explosive gas mixtures, and A has a yield on DMS. B needs fewer vessels. The choice between them is the
main question for the reviewer.

## Where the dimethyl sulfide comes from

[`methanethiol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanethiol-1) (50 kt/a
methanethiol, 8000 h/a) gives 128.267 kg/h of by-product at 94.5 mol% DMS, which is 96.2 wt%.

```text
DMS available   128.267 × 0.96209 = 123.4 kg/h  =  987 t/a
DMS needed      1.25 t/h × 817.29 kg/t = 1021.6 kg/h  = 8173 t/a   (97.3 % yield, table below)
Share covered   123.4 / 1021.6 = 12.1 %
DMSO from it    987 × (78.129 / 62.130) × 0.973 = 1208 t/a
```

About 8.3 such plants would be needed, so this by-product is a small extra feed at most. The mass fraction is the
one used in `lci/open/chemicals-organics-b3.yaml`.

**Selected: a dedicated unit** for 2 CH₃OH + H₂S → (CH₃)₂S + 2 H₂O over gamma-alumina.

- Laboratory tests at 360 to 400 °C gave a DMS selectivity of 94 to 99 % among the sulfur products [9, p. 7]. At
  400 °C and a feed ratio of 1.7 to 1.8 mol methanol per mol H₂S, 94 % of the methanol became sulfur products
  [9, p. 8].
- At stoichiometry, 1 t of DMS takes 1031 kg methanol and 548 kg H₂S and gives 580 kg water (calculated). The
  10 kt/a DMSO case then needs at least 8.4 kt/a methanol and 4.5 kt/a H₂S.
- The joint venture in [1] took over an existing DMS plant and added DMSO production, so one site for both steps has
  a precedent.
- The hydrogen sulfide source belongs to [#1033](https://github.com/ChemE-as-Code/process-library/issues/1033).

**Not selected: kraft pulping.** [6] names sulfate pulping as a possible DMS source. `kraft-pulp-1` does not estimate
its reduced sulfur gases, so it cannot supply a quantity.

## Reactions and mass balance

```text
Oxidation        (CH3)2S + NO2    → (CH3)2SO + NO
Reoxidation      NO + 1/2 O2      → NO2
Net              (CH3)2S + 1/2 O2 → (CH3)2SO
Over-oxidation   (CH3)2SO + 1/2 O2 → (CH3)2SO2        (net, through the same NO2 loop)
```

Molar masses in kg/kmol, from standard atomic weights: DMS 62.130, O₂ 31.998, DMSO 78.129, sulfone 94.128.

The second case uses the 97.3 % yield of [4, Example 1]. **ASSUMED:** all the missing 2.7 % becomes sulfone. This is
a bounding case for oxygen use and residue. The patent does not say where the loss goes, and [6] reports
methanesulfonic acid in the gas-phase product. It also assumes no further loss in distillation.

| kg per t DMSO | Stoichiometric | 97.3 % yield |
|---|---:|---:|
| DMS in | 795.22 | 817.29 |
| O₂ consumed | 204.78 | 216.14 |
| **Total in** | **1000.00** | **1033.43** |
| DMSO out | 1000.00 | 1000.00 |
| Dimethyl sulfone out | 0 | 33.43 |
| **Total out** | **1000.00** | **1033.43** |
| Closure error | 0.00 % | 0.00 % |

```text
DMSO     1000 / 78.129 = 12.799 kmol
DMS fed  12.799 / 0.973 = 13.155 kmol      sulfone  13.155 − 12.799 = 0.355 kmol
O2       12.799 / 2 + 0.355 × 1 = 6.755 kmol
```

Excess oxygen, inert gas and nitrogen oxide make-up are left out of the table.

**Check of the patent examples.** Example 1 of [4] feeds 266 g/h DMS and about 54.3 L/h O₂ (reading 90 % as vol%).
That is 1.04 to 1.13 times the stoichiometric oxygen, for gas volumes at 25 or 0 °C, so the example is plausible. The
examples of [5] do not close: 100 g/h DMS at 99 % conversion needs 25.5 g/h O₂, but feed minus off-gas gives only
18 to 19 g/h. Its conversion is usable as a claim, its gas rates are not a design basis.

## Reaction heat

Formation enthalpies at 298 K from [3]: DMS liquid −65.4, DMSO liquid −203.4, NO gas +90.29, NO₂ gas +33.10, sulfone
solid −449.82 kJ/mol, O₂ gas 0.

| Step | Calculation | kJ/mol |
|---|---|---:|
| Oxidation, DMS(l) + NO₂(g) → DMSO(l) + NO(g) | (−203.4 + 90.29) − (−65.4 + 33.10) | −80.8 |
| Reoxidation, NO(g) + ½ O₂(g) → NO₂(g) | 33.10 − 90.29 | −57.2 |
| **Net, DMS(l) + ½ O₂(g) → DMSO(l)** | −203.4 + 65.4 | **−138.0** |
| DMS(l) + O₂(g) → sulfone(s) | −449.82 + 65.4 | −384.4 |

- Net duty: 138.0 × 12.799 = 1766 MJ/t DMSO, or 613 kW at 1.25 t/h. With the sulfone case it is 1903 MJ/t, or
  661 kW. Heats of dissolution, of N₂O₄ formation and of mixing are not included.
- About 59 % is released in the liquid reactor and 41 % in the reoxidiser.
- With a liquid heat capacity of 0.47 cal/(g·K) [10], undiluted reaction would nominally heat the product by about
  900 K. Cooling and dilution are therefore safety functions. The heat leaves at 20 to 45 °C, so it goes to cooling
  or chilled water and cannot raise steam.

## Process blocks

1. **Oxidation.** DMS in excess meets NO₂ dissolved in DMSO at about 20 to 45 °C, with cooling [4].
2. **DMS stripping.** The product is heated and stripped with NO-rich gas or nitrogen. Most DMS is condensed and
   returned [4].
3. **Gas clean-up before oxygen.** The remaining DMS vapour is oxidised with excess NO₂ solution [4].
4. **Reoxidation.** Oxygen converts NO to NO₂. [5] prefers below 30 °C and at least 20 wt% O₂ left in the off-gas.
5. **Absorption.** Product DMSO washes NO₂ from the gas and carries it back to the oxidation step. [4] returns about
   20 % of its product for this.
6. **Off-gas.** The absorber vent still holds up to 0.2 vol% nitrogen oxides [4]. Final alkali scrubbing is the
   conventional treatment according to [5]. It gives a nitrite and nitrate liquor that needs an outlet.
7. **Purification.** Remove dissolved NOx, neutralise acids, then distil under vacuum: water and light ends first,
   DMSO overhead second, sulfone and salts as residue. [5] degasses with nitrogen at 50 to 80 °C, and [6]
   neutralises with lime before vacuum distillation. The split into two columns is our proposal.

**Nitrogen oxide loop.** If each NO₂ molecule is used once per pass, 589 kg NO₂ circulates per t DMSO (calculated).
The loop is closed except for make-up. The only loss figure found is laboratory data from [5]: 0.6 g NOx per 100 g
DMS with recovery, or about 4.8 kg per t DMSO at 99 % conversion. Without recovery the same patent uses about ten
times more. The split of this loss between vent, liquor and product is a gap, and so is any N₂O.

**Purification limits.** [2] prefers a liquid temperature of at most 130 °C and a pressure of at most 14.2 kPa, and
its examples run at 6.7 kPa. Sulfone boils at about 511 K and melts at about 382 K [3], against about 463 K boiling
for DMSO. It therefore collects in the residue, which must stay hot or diluted with DMSO to flow. That DMSO loss is
not yet counted.

## Dimethyl sulfone

**Decision: a waste of this process**, about 33 kg/t DMSO or 334 t/a in the bounding case, with no credit. It leaves
mixed with salts and DMSO, and no source read shows it being sold from this stream.

Sulfone on purpose is **outside** this brief. [11] states that it was made at plant scale from DMSO with 50 % hydrogen
peroxide and a molybdate and sulfuric acid catalyst: (CH₃)₂SO + H₂O₂ → (CH₃)₂SO₂ + H₂O. At stoichiometry, 1 t takes
830 kg DMSO and 361 kg H₂O₂ (calculated). It can become its own candidate, with this process and
`hydrogen-peroxide-1` as suppliers.

## Hazards to carry into the design

- **DMS fire and odour.** Flash point −36 °F (−38 °C), flammable from 2.2 to 19.7 vol% in air, with a disagreeable
  odour [12]. Limits in oxygen and in NOx mixtures were not found. All DMS vents need collection.
- **DMSO decomposition.** Near its boiling point of 189 °C DMSO can decompose rapidly in a self-accelerating way, and
  its acidic products catalyse it [13]. A producer expects 0.1 to 1.0 % loss in 24 h at 150 °C [10], and [11] also
  notes that acids speed it up. So neutralise before heating and limit temperature and hold-up. Onset data for this
  plant's residue, with nitrates present, are a gap.
- **Nitrogen tetroxide and water.** In 1995 a tank car of nitrogen tetroxide contaminated with water corroded and
  failed at the Gaylord Chemical plant in Bogalusa. 4710 people were treated and about 3000 evacuated [14]. Keep the
  make-up dry and the inventory small, and do not use carbon steel where it can get wet.
- **Incompatible materials.** The issue's Ullmann note lists nitrates among hazardous partners of DMSO. Residue and
  scrubber liquor need testing for this.

## Utilities

No open plant data were found for steam, power or cooling. The open activity's 1 kWh steam heat and 0.2 kWh
electricity per kg are ASSUMED. As a check, evaporating the DMSO once takes 52.9 kJ/mol [3] × 12.799 kmol = 677 MJ/t,
or 0.19 kWh/kg. This leaves out reflux, stripping, water removal and losses, so it is a partial figure, not an
estimate.

## Overlap with the library

- [`coverage.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no DMSO, sulfone or
  dimethyl sulfide entry, and no process folder makes DMSO.
- [`lci/open/coverage/candidates.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/coverage/candidates.yaml)
  lists `dimethyl-sulfoxide` as `open-activity` with an ASSUMED volume of 0.1 Mt/a. For comparison, [1] puts global
  demand at about 60 kt in 2008.
- [`lci/open/chemicals-organics-b3.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml)
  has the Tier-0 activity `dimethyl-sulfoxide-dimethyl-sulfide-oxidation`. It takes all its DMS from `methanethiol-1`
  at 100 % yield. A process dataset would replace it and should use dedicated DMS. This brief changes nothing there.
- `nitric-acid-1` handles the same NO oxidation, but absorbs in water. Its gas-side method can be reused, its
  absorber cannot. `asu-1` and `hydrogen-peroxide-1` are possible suppliers.
- [#1635](https://github.com/ChemE-as-Code/process-library/issues/1635) (methanesulfonic acid) shares methyl-sulfur
  feeds and [#1441](https://github.com/ChemE-as-Code/process-library/issues/1441) (methionine) uses methanethiol.
  [#1700](https://github.com/ChemE-as-Code/process-library/issues/1700) covers methanethiol and its relatives, and is
  the place to discuss a dedicated DMS unit. No duplicate and no child issue is proposed now.

## Next deliverable and gaps

**Next: one block flow diagram of route A with a balanced stream table** for 1.25 t/h, including inert gas, NOx
make-up, neutralisation and the residue. A simulated PFD should wait for the first three gaps below.

| Gap | Needed for |
|---|---|
| Plant yield and by-product split (sulfone, methanesulfonic acid) | feed use, residue |
| NOx solubility in DMSO, and rates of both oxidation steps | absorber and reactor size |
| Vapour-liquid data for DMS and sulfone in DMSO. [10] tabulates water and DMSO at 1 atm; vacuum data are needed | columns, property model |
| Steam, power and cooling per tonne | energy benchmark |
| NOx loss by outlet, N₂O, DMS emissions | emissions |
| Flammability of DMS with O₂ and NOx, and decomposition tests on real residue | safety basis |
| Materials for wet NOx, acids and hot DMSO | equipment |
| Producer specification with odour, acid and water limits | product grade |
| Performance of a dedicated DMS unit, including catalyst life | upstream dataset |

**Questions for the reviewer:** route A or B; DMS as a linked upstream unit or inside the boundary; 10 kt/a and
location; the odour limit.

## Source register

All sources below were read online on 2026-12-27 in the parts named. Only facts are used, in our own words, with no
text, table or figure copied. Patents are used as technical literature; freedom to operate was not assessed.

1. Toray Industries and Toray Fine Chemicals,
   [joint venture announcement](https://www.torayfinechemicals.com/english/topics/20090629.html), 29 June 2009. Read:
   whole page. Company copyright, facts only. It announces a plan; later operation was not checked.
2. Toray Fine Chemicals, [US 2016/0083340 A1](https://patents.google.com/patent/US20160083340A1/en), purification of
   DMSO. Read: description on distillation conditions and the first examples.
3. NIST Chemistry WebBook, SRD 69: [DMS](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75183&Units=SI&Mask=FFFF),
   [DMSO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67685&Units=SI&Mask=FFFF),
   [dimethyl sulfone](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67710&Units=SI&Mask=FFFF),
   [NO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C10102439&Units=SI&Mask=1),
   [NO₂](https://webbook.nist.gov/cgi/cbook.cgi?ID=C10102440&Units=SI&Mask=1). Read: thermochemistry and phase change
   sections. Values from McCullough 1957 (DMS), Masuda 1994 (DMSO), Busfield 1961 (sulfone), Chase 1998 (NO, NO₂),
   Douglas 1948 (DMSO vaporisation). Copyrighted compilation, single values cited.
4. F. Hübenett, Union Rheinische Braunkohlen Kraftstoff,
   [US 2,935,533 A](https://patents.google.com/patent/US2935533A/en) (1960). Read: description and Example 1.
   Laboratory scale, glass.
5. Y. Fukui, K. Aburai, K. Sakamoto, Toray Fine Chemicals,
   [US 6,414,193 B1](https://patents.google.com/patent/US6414193B1/en) (2002). Read: description and all examples.
   Laboratory scale.
6. T. H. Smedslund, [US 2,581,050 A](https://patents.google.com/patent/US2581050A/en) (1952). Read: description and
   both examples, from machine-read text. Digits that were garbled there are not used.
7. T. H. Smedslund, Stepan Chemical, [US 2,825,744 A](https://patents.google.com/patent/US2825744A/en) (1958). Read:
   description and the example (109.5 lb/h, 49.7 kg/h). Machine-read text.
8. Sinopec, [US 2015/0284322 A1](https://patents.google.com/patent/US20150284322A1/en), DMSO preparation. Read: background,
   parts of the description, Table 1 (Working Example 15). Laboratory scale.
9. K. M. Dooley, C. P. Plaisance,
   [Zeolite and metal oxide catalysts for the production of dimethyl sulfide and methanethiol](https://skoge.folk.ntnu.no/prost/proceedings/aiche-2005/non-topical/Non%20topical/papers/113b.pdf),
   AIChE meeting 2005, paper 113b. Read: pp. 1 and 4 to 8. No open licence seen, facts only.
10. Gaylord Chemical,
    [DMSO physical properties](https://web.archive.org/web/20210116081106/https://www.gaylordchemical.com/products/literature/physical-properties/),
    archived 16 January 2021. Read: Figure 1 (property list) and the stability section. Company copyright, facts only.
11. Sloss Industries, [US 6,552,231 B2](https://patents.google.com/patent/US6552231B2/en) (2003), dimethyl sulfone from DMSO and
    hydrogen peroxide. Read: background and summary.
12. NOAA CAMEO Chemicals, [dimethyl sulfide](https://cameochemicals.noaa.gov/chemical/590). Read: general description
    and physical properties.
13. M. Peplow, [DMSO poses decomposition danger](https://cen.acs.org/safety/DMSO-poses-decomposition-danger/98/i36),
    *C&EN* 98 (36), 2020. Read: the freely visible article. ACS copyright, facts only.
14. NTSB, [Hazardous Materials Accident Brief DCA-96-MZ-001](https://www.ntsb.gov/investigations/AccidentReports/Reports/HZB9801.pdf),
    HZB-98-01, 1998. Read: all 4 pages. It does not say what the plant used the nitrogen tetroxide for.

**Pointers, not read here:** Ullmann's Encyclopedia chapters
[Oxidation](https://doi.org/10.1002/14356007.a18_261.pub2),
[Sulfones and Sulfoxides](https://doi.org/10.1002/14356007.a25_487) and
[Thiols and Organic Sulfides](https://doi.org/10.1002/14356007.a26_767), known only through the notes in the issue.
Yang et al. on [DMSO explosion hazards](https://doi.org/10.1021/acs.oprd.0c00159) (2020) could not be opened and is the
next hazard source to read. None of them supplies a number here.
