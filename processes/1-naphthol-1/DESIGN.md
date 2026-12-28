# 1-Naphthol by air oxidation of tetralin | design brief for #1497

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a
balance of a plant or an inventory. Abbreviations: THP tetralin hydroperoxide (1,2,3,4-tetrahydronaphthalen-1-yl
hydroperoxide), tetralone 1-tetralone (3,4-dihydronaphthalen-1(2H)-one), tetralol 1-tetralol
(1,2,3,4-tetrahydronaphthalen-1-ol), DHN 1,2-dihydronaphthalene, MEP 2-methyl-5-ethylpyridine, DEG diethylene
glycol. **ASSUMED** marks a choice or estimate without a source. Figures marked * are calculated in section 7
from the stated stoichiometry and the sourced yields; nothing is taken from a licensed work.

## 1. Scope of this brief, and what is not in it

Issue #1497 opened on two products, 1-naphthylamine and 1-naphthol, and on two routes to 1-naphthol. The
maintainer narrowed it: **this entry is the tetralin route to 1-naphthol only**.

- **In**: naphthalene to tetralin, air oxidation of tetralin to tetralone (through THP, with tetralol beside
  it), dehydrogenation of the tetralone to 1-naphthol, recovery of the product.
- **Not covered here**: 1-naphthylamine, the nitration of naphthalene, the isomer removal from
  1-nitronaphthalene, the catalytic hydrogenation of the nitro compound and the acid hydrolysis of the amine to
  1-naphthol. That is the historical and still-used route and an ordinary industrial chemistry; it is left out
  **because the open sources for it were not available to this work**, and a brief that cannot be sourced
  cannot be written honestly. It is a decision for a person, with sources. No route comparison against it is
  attempted below, and no assumption fills the gap.
- Also not covered: the caustic fusion of naphthalene-1-sulfonic acid (historical), the downstream carbamate
  (carbaryl, #885), dyes (#863) and antioxidants (#853).

## 2. Overlap check (2026-12-27, re-checked against main on 2026-12-28)

No `coverage.yaml` entry, no process folder of the 341 in `processes/` and no registry chemical covered
1-naphthol, tetralin, 1-tetralone or 1-tetralol. Rates are the committed ones of each folder; needs are the
figures of section 7 at the ASSUMED 5 kt/a of 1-naphthol.

| Library entry | Role | Rate in its files | Need or supply here |
|---|---|---|---|
| (naphthalene) | Feedstock | **No library process makes it** (#1098); `coke-oven-1` makes crude tar, which nothing distils, and `pygas-hydrotreating-1` leaves its naphthalene inside a C9+ cut sold as fuel oil or resin feed, undistilled | 5.3 kt/a*: **a gap** |
| `hydrogen-1` | Hydrogen for the naphthalene hydrogenation | 100 000 Nm3/h (ASSUMED there) | 166 t/a* gross, about 230 Nm3/h: 0.2 % |
| `asu-1` | Oxygen, if the oxidation does not run on air | 500 t/d GOX | 1.3 kt/a* **gross** (case A, **ASSUMED**: one mole of O2 per mole of tetralin converted), about 112 Nm3/h: 0.8 %. An estimate, not a minimum; the net consumption is not established (section 7) |
| `2-naphthol-1` | The **other** isomer, a design brief as well | 10 kt/a (proposed) | None. Different product, different chemistry; the two briefs share only naphthalene |
| `hydrotreating-1`, `refinery-distillation-1`, `linear-paraffins-1` | Carry tetralin or methyltetralin as a **lumped** component of a refinery cut | - | No link: none of them makes or sells tetralin |
| `anthraquinone-1`, `phthalic-anhydride-1` | Name naphthalene routes as coverage variants | - | None; they would compete for the same naphthalene |
| `cyclohexanone-1`, `ortho-phenylphenol-1`, `acetone-1` | Comparable chemistry: autoxidation of a cycloalkane/alkylaromatic, and vapour-phase dehydrogenation over supported platinum | - | None; reusable **operations**, see section 6 |

The downstream issues #885 (carbamates, carbaryl), #853 (antioxidants) and #863 (azo dyes) have no process
folder and no coverage entry of their own, so there is no collision: 1-naphthol would be their feed, not part
of them. `aniline-1` and `nitrobenzene-1` are the benzene-series nitration/hydrogenation analogues named in
#1497; they have no bearing on the tetralin route, which has no nitration step. #1098 (naphthalene, with its
tetralin case B) stays the upstream gap.

## 3. Source register

All read 2026-12-27 and all open-access. Facts and numbers are used in our own form; no text, table or drawing
is reproduced, and no patent clearance is implied. Patents were read as Google Patents machine-read text; the
German ones through machine translation. No figure was checked on a scan.

| Id | Source | Read | Used for |
|---|---|---|---|
| S1 | [EP 0 087 597 B1](https://patents.google.com/patent/EP0087597B1/en), Ruhrchemie, 1985 | In part: description, Examples 1-2 | **Basis of the hydrogenation**: nickel catalyst, conditions, conversion and selectivity, sulfur limit, two-column work-up |
| S2 | [US 3 825 610](https://patents.google.com/patent/US3825610A/en), Sumitomo, 1974 | In part: description, Examples 9-10, comparison examples | Sulfided HDS catalyst for sulfur-rich naphthalene; the runaway of an undiluted feed |
| S3 | [US 4 473 711](https://patents.google.com/patent/US4473711A/en), Union Carbide, 1984 | In part: description, Examples 1-5, Table 1 | **Basis of the oxidation**: continuous pilot run, conversion, efficiencies to tetralone/tetralol/residue, THP level, amine modifier |
| S4 | [US 4 175 098](https://patents.google.com/patent/US4175098A/en), Shin-Etsu, 1979 | In part: description, Example 1 with Table 1 | Soluble chromium with an acid amide; the industrial context (dehydrogenation of tetralone is the modern route); comparison |
| S5 | [US 4 283 352](https://patents.google.com/patent/US4283352A/en), Kureha, 1981 | In part: description, Examples 1-13 with Table 1 | The uncatalysed-THP variant; why tetralol is the problem of this route |
| S6 | [US 4 960 944](https://patents.google.com/patent/US4960944A/en), 1990 | In part: description, Examples 1-10 | Insoluble copper catalyst, trickle bed, oxygen pressure and the hazard of holding THP |
| S7 | [US 2 462 103](https://patents.google.com/patent/US2462103A/en), Koppers, 1949 | In part: description, Examples 1-3 | Copper-salt decomposition of the peroxide; ketone/alcohol split |
| S8 | [US 3 378 591](https://patents.google.com/patent/US3378591A/en), Union Carbide, 1968 | In part: description, Examples 1-3 | **Basis of the recovery**: the 4:1 naphthol/tetralone ratio the crystallisation needs, the azeotrope, the tetralol pre-treatment, catalyst life and regeneration |
| S9 | [US 3 935 282](https://patents.google.com/patent/US3935282A/en), Sumitomo, 1976 | In part: description, Examples 1-4 with Tables 1-5 | **Basis of the dehydrogenation**: Pt/Na/Cr on gamma-alumina, temperature, LHSV, H2 ratio, conversion and selectivity over 500 h |
| S10 | [US 2 595 266](https://patents.google.com/patent/US2595266A/en), Koppers, 1952 | In full | Historical limestone/steam dehydrogenation of the tetralone-tetralol mixture, per-pass conversion and ultimate yield |
| S11 | [DE 1 144 733 B](https://patents.google.com/patent/DE1144733B/en), Progil, 1963 | In full (translation) | The naphthol-tetralone maximum-boiling azeotrope and azeotropic distillation with DEG as the alternative to crystallisation |
| S12 | [SCCP/1123/07](https://ec.europa.eu/health/ph_risk/committees/04_sccp/docs/sccp_o_125.pdf), European Commission, 2008 | In part: section 3.1 | **Product specification**: purity and impurity limits of commercial 1-naphthol batches, including the 2-naphthol and 1-naphthylamine limits |
| S13 | ILO/WHO [ICSC 1527](https://inchem.org/documents/icsc/icsc/eics1527.htm), 2004 | In full | Tetralin properties, flash point, explosive limits, peroxide formation |
| S14 | [NOAA CAMEO, tetralin hydroperoxide](https://cameochemicals.noaa.gov/chemical/8008) | In full | THP explodes on superheating |
| S15 | [Japan MoE initial environmental risk assessment, 1-naphthol](https://www.env.go.jp/chemi/report/h22-01/pdf/chpt1/1-2-2-15.pdf) | In part: section 1 (Japanese, with the [English summary](https://www.env.go.jp/content/900450518.pdf)) | Japanese production, export and import quantities 1999-2008; uses; melting and boiling point, solubility, pKa |
| S16 | [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/) | Phase-change and formation pages of naphthalene, tetralin, 1-naphthol, tetralone and tetralol | Melting and boiling points, enthalpies of formation and vaporisation |
| S17 | [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/7005) (PUG REST) and [ChEBI](https://www.ebi.ac.uk/chebi/) through the EBI OLS | Identity records of the five new chemicals | CAS, formula, InChIKey, PubChem CID and, where one exists, ChEBI id for `chemicals/chemicals.yaml`; both are listed in `process.yaml` |
| - | Ullmann's, Naphthalene Derivatives, [doi:10.1002/14356007.a17_009](https://doi.org/10.1002/14356007.a17_009) | **Not read here** (licensed) | Nothing. #1497 names it as a pointer; no value in this entry comes from it |
| - | BREFs | None opened. No BREF chapter on 1-naphthol is known to us; not searched systematically | Nothing |
| - | EPA compliance evaluation of a US plant making tetralone and 1-naphthol | **Not retrieved**: the NEPIS text could not be downloaded here, only a search snippet was seen | Nothing. Open point 10 |

## 4. Route comparison (within the tetralin route)

### 4.1 Oxidation of tetralin

THP is the primary product of every variant; what differs is how it is decomposed and how much tetralol comes
with the tetralone. Tetralol matters because it boils close to the tetralone and, in the dehydrogenation, goes
to DHN and on to naphthalene instead of to 1-naphthol (S5, S8).

| | A. Metal-exchanged resin with an amine modifier (**selected**) | B. Uncatalysed oxidation, then Fe/Cu decomposition | C. Soluble chromium with an acid amide | D. Insoluble copper |
|---|---|---|---|---|
| Source | S3 | S5 | S4 | S6 |
| Conditions | 130-150 °C preferred, oxygen partial pressure 15-30 psia preferred, 0.1-2 h, continuous; Cr(III) on a gelular carboxylic-acid resin, 4-6 wt%, with about 4 % MEP | Oxidation 70-90 °C preferred, no catalyst, to 25-35 wt% THP in tetralin; decomposition 0-50 °C preferred with soluble Fe and Cu salts in water | 50-130 °C preferred, Cr(acac)3 about 0.003-0.006 mol/L in DMF | 90-115 °C preferred, 100-200 psig oxygen, 45-90 min continuous, Cu(OH)2 or a copper fixed bed |
| Result read | Continuous pilot (Example 4): 9.1 % tetralin conversion, efficiency 88.6 % tetralone, 5.9 % tetralol, 5.5 % residue, tetralone/tetralol 11.3, THP 0.82 %; unchanged over 175 h | Example 1: THP essentially fully decomposed, tetralone/tetralol 37:1; over the 13 examples 21:1 to 42:1 | Example 1: about 30 % conversion, selectivity 76-81 % tetralone, 2.7-7.2 % tetralol, 4.3-9.7 % THP | Examples 1-10: 24-54 % conversion but tetralone/tetralol only 1.7-6.3 |
| Price | Lowest conversion per pass of the four, so a large tetralin recycle | Holds a 25-35 wt% peroxide inventory, which S4 calls dangerous and S14 says explodes on superheating; two steps; an aqueous metal-salt stream | Needs a large amount of amide solvent (recovered at >96.5 %, S4) and leaves 4-10 % THP in the product | Selectivity to tetralone too low for this product |
| Industrial evidence | None read. S3 is an assignee's patent with a pilot run | None read | S4 states that more and more 1-naphthol is made by dehydrogenating a tetralin oxidation product, without naming a plant | None read |

**D-001 The oxidation basis is S3 Example 4.** It is the only continuous run read that reports a full
efficiency split, a residue figure and a catalyst held for 175 h, it keeps the peroxide inventory at 0.82 %
instead of 25-35 wt%, and its tetralone/tetralol ratio of 11.3 is high enough that the tetralol can be dealt
with by the pre-treatment of S8 rather than by a separation. B gives the better ratio but builds the hazard in;
it stays a named variant in `coverage.yaml`. The 9.1 % conversion makes the tetralin loop the dominant flow of
the plant: open point 1.

### 4.2 Dehydrogenation of the tetralone

| | E. Pt/Na/Cr(Mn) on gamma-alumina (**selected**) | F. Pt/Na on alumina | G. Calcined limestone with steam |
|---|---|---|---|
| Source | S9 | S8 | S10 |
| Conditions | 330-410 °C preferred, atmospheric, 0.4-2.0 L feed per L catalyst per h, H2/tetralone 2-6 | 350-400 °C preferred, atmospheric, 0.4-1.0 L/L/h, H2/feed 2:1-6:1 | 500-650 °C, 0.5-2 s, with steam |
| Result read | Example 1: tetralone conversion 90 % at 10 h falling to 85 % at 500 h, selectivity to 1-naphthol 94 % rising to 98 %; without the chromium (comparative example) the conversion falls to 67 % by 500 h | First cycle 1300 h to the 4:1 limit; five cycles with regeneration, 5775 h of catalyst use; sodium is the only alkali metal that promotes | 33.5 % conversion per pass and 72 % ultimate yield on a charge of about 51 % tetralone and 47 % tetralol; 30-35 % per pass and 80-85 % ultimate yield on a 60:40 charge, over 3-6 passes with recycle |
| Price | Platinum, periodic air regeneration | Same, with a shorter life than E | Six times the temperature rise, large recycle; an old process |

**D-002 The dehydrogenation basis is S9 Example 1 at 500 h**: 85 % conversion, 98 % selectivity, 360 °C,
atmospheric, hydrogen as the carrier at the preferred molar ratio of 2-6 per mole of tetralone, with regeneration as in S8. Taking the end of
the run, not its start, keeps the basis conservative.

**D-003 Tetralol is dehydrogenated to tetralone before the platinum, not separated.** S8 prefers a mild
dehydrogenation over nickel or copper, because platinum dehydrates the tetralol to DHN (and on to naphthalene)
instead. Its conditions are **not stated in the part read**: open point 3. The alternative, distilling the
tetralol off, fails on the close boiling points (S5, S4).

That step is a reaction of the selected route and not a clean-up: it converts the 5.9 % of the oxidation that
goes to tetralol into feed for the platinum (R6 of section 7) and releases a mole of hydrogen with it.
Section 7 therefore carries **two cases**: the selected route with that conversion credited, and a
conservative case in which it is not credited at all. The brief quotes the conservative case wherever one
number is needed, because the conversion of this step is **unknown** (S8 names catalyst and purpose only).

**D-004 1-Naphthol is recovered by crystallisation, not distillation.** 1-Naphthol and the tetralone form a
maximum-boiling azeotrope: S11 puts it at 75 % 1-naphthol, boiling at 187 °C against 184 °C for 1-naphthol at
40 mmHg, and S8 says this precludes distillation. S8 crystallises the naphthol from a hydrocarbon such as
heptane and needs a 4:1 naphthol/tetralone weight ratio in the reactor effluent for that to work. **The 4:1
ratio is therefore a design constraint on the reactor, not a separation specification**: at the 85 % conversion
and 98 % selectivity of D-002 the effluent ratio is 5.5:1* by weight, above the limit. S11's azeotropic
distillation with DEG is the alternative and stays an open point (6).

**What S8 does not establish is the recycle.** It supports the crystallisation and the 4:1 ratio; it says
nothing about what becomes of the mother liquor, which carries the unconverted tetralone together with the
1-naphthol held in the azeotrope. **Returning that liquor to the dehydrogenation is ASSUMED here** (as is the
purge that must go with it, to keep the residue and the DHN from building up). It is the arrangement the 4:1
constraint implies - unconverted tetralone is worth more as feed than as waste - but no source read shows it,
and the solvent's fate in a recycle is unresolved. Section 7's tetralone reactor feed of 1217 kg/t depends on
it; the net consumption of 1035 kg/t does not. Open point 6.

## 5. Design basis (proposed)

| Item | Value | Status |
|---|---|---|
| Capacity | 5 kt/a of 1-naphthol, 8000 h/a: 625 kg/h | **ASSUMED**. No world production figure was found. S15 gives Japan alone: 350 t/a (1999-2002) falling to 60 t/a (2008), with 386 t imported; that is a national figure for one year, not a plant size |
| Operation | Continuous | S3 (oxidation), S8 and S9 (dehydrogenation) all describe continuous operation |
| Geography | Generic site, Europe | ASSUMED |
| Naphthalene | Refined, molten, at most 30 ppm sulfur | S1 (which uses 4-5 ppm). Above that, the sulfided HDS catalyst of S2 is needed instead: open point 2 |
| Hydrogenation | Nickel on silica (25-45 wt% Ni), 180-220 °C, 2-10 bar, naphthalene 10-60 wt% in a cyclic paraffin solvent, WHSV 0.3-10/h, H2/naphthalene 3-4 | S1. Basis: Example 1, 208 °C, 4.5 bar, 20 wt% in cyclohexane, WHSV 1.3, H2/naphthalene 3 |
| Hydrogenation result | 95 % conversion, 97.1 % selectivity; tetralin above 99 % after two columns, solvent recycled | S1 Example 1 |
| Oxidation | 140 °C, 140 psig, air, mean residence time about 26 min, Cr(III) on a gelular carboxylic-acid resin held in the reactor, about 4.8 wt% MEP in the feed | S3 Example 4 |
| Oxidation result | 9.1 % tetralin conversion per pass; efficiency 88.6 % tetralone, 5.9 % tetralol, 5.5 % residue; THP 0.82 wt% in the effluent | S3 Example 4 |
| Tetralol pre-treatment | Mild dehydrogenation over nickel or copper ahead of the platinum: C10H12O -> C10H10O + H2 (R6). Conditions and conversion **unknown**, so section 7 gives the plant with and without its credit | S8 (D-003) |
| Dehydrogenation | 360 °C, atmospheric, 0.67 L/L/h in that example (0.4-2.0 preferred), H2/tetralone 2-6 (the example's gas flow is stated in units that cannot be reconciled with its liquid feed, so the preferred ratio is taken instead), Pt 1 wt% with 1.3 wt% Na and 1 wt% Cr on gamma-alumina; air regeneration at 2 vol% O2, then 16 h of hydrogen | S9 Example 1; regeneration S8 |
| Dehydrogenation result | 85 % conversion, 98 % selectivity to 1-naphthol at 500 h on stream | S9 Example 1 (D-002) |
| Recovery | 1-Naphthol crystallised from a paraffinic solvent such as heptane, the reactor effluent held above a 4:1 naphthol/tetralone weight ratio | S8. The **recycle** of the mother liquor (unconverted tetralone with the 1-naphthol of the azeotrope) to the dehydrogenation, and its purge, are **ASSUMED**: S8 establishes the crystallisation and the ratio, not that arrangement (D-004) |
| Product | At least 99 wt% 1-naphthol, crystalline, melting point 95-96 °C; 2-naphthol below 1500 ppm, 1-naphthylamine below 100 ppm, 1,6-dihydroxynaphthalene below 100 ppm and 1,7-dihydroxynaphthalene below 200 ppm | S12 section 3.1 (batches of a commercial product, not a trade specification); melting point S15, S16 |
| Overall yield | **84.3 %*** on naphthalene consumed without crediting the tetralol pre-treatment, **89.9 %*** with it fully credited; the unconverted tetralin and tetralone return (the latter on the ASSUMED recycle). The brief quotes the 84.3 % | Calculated in section 7 from S1, S3 and S9, the two cases of D-003. **Not a plant figure**: no source read reports an overall yield for an integrated plant |

**Boundary**, gate to gate. Inside: melting and dissolving the naphthalene, hydrogenation and its two columns
with the solvent recycle, the oxidation loop with its tetralin recycle and off-gas treatment, the tetralol
pre-treatment, the dehydrogenation with the catalyst regeneration, the crystallisation and its mother-liquor
recycle, drying and packing, and the vent system. Outside: making naphthalene, hydrogen, oxygen or air and the
solvents, utility generation, working up the residue, wastewater treatment, storage beyond the day tank,
transport, and every downstream use (carbaryl, dyes, antioxidants).

**Effluents at the boundary**: oxidation residue (5.5 % efficiency, composition unknown); spent and regenerated
catalysts; water of reaction; vents from the oxidiser, containing oxygen, nitrogen, solvent and tetralin;
hydrogen-rich off-gas of the dehydrogenation; the carbon dioxide of the catalyst regeneration; crystallisation
mother-liquor purge.

## 6. Process outline, reusable operations and utilities

1. **Hydrogenation.** Naphthalene dissolved in a cyclic paraffin is hydrogenated over supported nickel; the
   solvent takes the heat of reaction (S1). Two columns return the solvent and give tetralin above 99 %.
2. **Oxidation.** Tetralin, with the amine modifier, is oxidised with air in a well-mixed reactor holding the
   resin catalyst. Only about 9 % converts per pass, so most of the tetralin returns.
3. **Tetralol pre-treatment.** The oxidate is dehydrogenated mildly over nickel or copper so that the tetralol
   becomes tetralone instead of being dehydrated on the platinum (D-003, R6). It adds to the hydrogen the plant
   makes, and how much of the tetralol it converts decides between the two cases of section 7.
4. **Dehydrogenation.** The tetralone is vaporised with hydrogen and passed over the platinum catalyst at
   360 °C; the catalyst is regenerated with dilute air on a cycle of hundreds of hours.
5. **Recovery.** 1-Naphthol is crystallised from a paraffinic solvent. The mother liquor, which carries the
   unconverted tetralone and the 1-naphthol of the azeotrope, is **ASSUMED** to return to the dehydrogenation
   with a purge (D-004); S8 does not establish that. The product is dried and packed.

**Reusable operations in the library**: liquid-phase autoxidation of a cycloalkane with an off-gas
(`cyclohexanone-1`); vapour-phase dehydrogenation over supported platinum in a fired heater and a
hydrogen-rich co-product gas (`ortho-phenylphenol-1`); melt or solvent crystallisation of a phenol
(`ortho-phenylphenol-1`); hydrogen supply and purification (`hydrogen-1`); oxygen (`asu-1`).

**Utilities needed**: heat at about 400 °C for the dehydrogenation and the catalyst regeneration (fired, steam
is too cold); steam for the columns and the vaporiser; cooling water and refrigeration for the crystalliser;
an air compressor for the oxidation at about 10 bar; power; nitrogen for purging the oxidiser and the
regeneration. **No open figure for any consumption was read, so none is given** (open point 5).

**Materials**: S3 uses stainless steel for the oxidation pilot; S9 a stainless-steel tube for the
dehydrogenation. Nothing else is named in the sources read.

## 7. Reactions and derived numbers

Molar masses from the IUPAC 2021 abridged atomic weights (g/mol): 1-naphthol 144.173, naphthalene 128.174,
tetralin 132.206, 1-tetralone 146.189, 1-tetralol 148.205, THP 164.204, H2 2.016, O2 31.998, H2O 18.015.

Reactions (each balances on C, H and O; there is no N and no S in this chemistry):

- R1 hydrogenation: C10H8 + 2 H2 -> C10H12 (C 10, H 12 on each side)
- R2 oxidation: C10H12 + O2 -> C10H12O2 (C 10, H 12, O 2)
- R3 decomposition to the ketone: C10H12O2 -> C10H10O + H2O (C 10, H 12, O 2)
- R3b decomposition to the alcohol: C10H12O2 -> C10H12O + 1/2 O2 (C 10, H 12, O 2)
- R4 dehydrogenation: C10H10O -> C10H8O + H2 (C 10, H 10, O 1)
- R5 the tetralol loss path on the platinum: C10H12O -> C10H10 + H2O, then C10H10 -> C10H8 + H2
  (C 10, H 12, O 1 over the two)
- **R6 the tetralol pre-treatment** (D-003, selected to keep the tetralol off R5): C10H12O -> C10H10O + H2
  (C 10, H 12, O 1 on each side). It makes hydrogen, like R4, and it returns the tetralol to the main path
- **Net, ideal**: C10H8 + H2 + O2 -> C10H8O + H2O (C 10, H 10, O 2 on each side), the 2 H2 of R1 less the 1 H2 of R4

**Theoretical minimum per t of 1-naphthol** (complete conversion, no side reactions, no losses). 1000 / 144.173
= 6.9361 kmol; each mass is mol x M / 144.173 x 1000.

| kg/t, ideal | In | Out |
|---|---|---|
| Naphthalene | 889.0 | - |
| Hydrogen (2 mol in R1) | 28.0 | 14.0 (1 mol from R4) |
| Oxygen | 221.9 | - |
| 1-Naphthol | - | 1000.0 |
| Water | - | 125.0 |
| **Sum** | **1138.9** | **1139.0** (rounding) |

Net hydrogen is one mole, 14.0 kg/t: the plant feeds 28.0 and gets 14.0 back.

**Design case.** Every step's unconverted material returns (the tetralin of the oxidiser by its own loop, the
tetralone of the dehydrogenation on the ASSUMED mother-liquor recycle of D-004), so what carries through is
each step's selectivity or efficiency. Two cases, because the conversion of the tetralol pre-treatment R6 is
unknown (D-003):

- **Case A, conservative, no credit for R6.** The 5.9 % of the oxidation that goes to tetralol is written off
  wherever it ends up. Yield on naphthalene = 0.971 (S1 selectivity) x 0.886 (S3 efficiency to tetralone) x
  0.98 (S9 selectivity) = **0.8431**. Tetralone needed 6.9361 / 0.98 = 7.0777 kmol/t; tetralin converted
  7.0777 / 0.886 = 7.9883 kmol/t; naphthalene 7.9883 / 0.971 = 8.2269 kmol/t.
- **Case B, the selected route, R6 crediting all of the tetralol.** The efficiency to the ketone becomes
  0.886 + 0.059 = 0.945 and the yield 0.971 x 0.945 x 0.98 = **0.8992**. Tetralone needed is the same
  7.0777 kmol/t; tetralin converted 7.4896 kmol/t; naphthalene 7.7133 kmol/t. R6 also makes 0.4419 kmol/t of
  hydrogen, on top of R4's.

The real plant lies between them, at the R6 conversion a person has yet to source (open point 3). **The brief
quotes case A.**

| kg per t of 1-naphthol | A: no R6 credit | B: R6 credited | Comment |
|---|---|---|---|
| Naphthalene | **1054.5*** | **988.6*** | 1.055 against 0.989 kg/kg; 5.27 against 4.94 kt/a at 5 kt/a |
| Hydrogen fed (R1, 2 mol per mol naphthalene) | 33.2* | 31.1* | Stoichiometric minimum; the 2.9 % that goes to decalin takes more (open point 2) |
| Hydrogen made (R4, and R6 in case B) | 14.0* | 14.9* | R4 14.0 in both; R6 adds 0.9* in B. Net hydrogen 19.2* against 16.2* |
| Oxygen, **gross** demand | 255.6* | 239.7* | **ASSUMED**: one mole per mole of tetralin converted (R2), the part that goes to residue included. An estimate, not a minimum |
| Oxygen returned by R3b | 7.5* | 7.1* | Half a mole per mole of tetralol formed. Whether it is taken up again in the oxidiser or leaves with the vent is not known |
| Oxygen, **net** consumption | **unknown** | **unknown** | Gross less R3b would be 248.1* and 232.6*, but only if the residue takes one mole per mole of tetralin; its oxygen demand is unknown, so the net figure can lie on either side |
| Tetralin **converted** in the oxidiser | 1056.1* | 990.2* | |
| Tetralin **fed** to the oxidiser | 11 606* | 10 881* | At 9.1 % conversion per pass (S3): the plant's largest flow, about 11 times the amount converted, and the reason the tetralin loop dominates the design |
| Tetralone **consumed** (net) | 1034.7* | 1034.7* | The same in both: it is set by the product and S9's 98 % selectivity, not by the oxidation |
| Tetralone **fed** to the dehydrogenation | 1217.3* | 1217.3* | At 85 % conversion per pass (S9): the net consumption plus 182.6* kg/t of tetralone returning in the mother liquor, which rests on the ASSUMED recycle of D-004 |
| Of that, made directly by R3 | 1034.7* | 970.1* | In case B the remaining 64.6* kg/t comes from the tetralol through R6 |
| Tetralol formed (5.9 %) | 69.9* | 65.5* | In A written off (as naphthalene down R5 it would be 60.4* kg/t); in B converted by R6 |
| Water of reaction (R3) | 127.5* | 119.5* | |
| Oxidation residue | **unknown** | **unknown** | 5.5 % efficiency (S3) but no composition is given, so no mass is stated |

**The 4:1 check of D-004**: at 85 % conversion and 98 % selectivity, 100 mol of tetralone gives 83.3 mol of
1-naphthol (12 011 g) and leaves 15 mol of tetralone (2193 g): a ratio of 5.5:1 by weight, above the 4:1 that
S8 requires for the crystallisation. At 75 % conversion it would be 2.9:1, below it; the ratio reaches 4:1 at
80.5 % conversion. **The conversion, not the crystalliser, sets the recycle**, and the 85 % of D-002 leaves
only 4.5 points of margin against the catalyst's ageing (S9: 90 % at 10 h, 85 % at 500 h). The recycle this
implies, 182.6* kg of tetralone per tonne of product, is the ASSUMED arrangement of D-004 and not S8's.

**Against the sources**: no source read gives a consumption per tonne of product, so there is nothing to
compare these figures with. The 84.3 % (A) and 89.9 % (B) overall yields may be set beside the 72-85 % ultimate
yield S10 reports for its (much older) limestone dehydrogenation of a tetralone-tetralol mixture, which also
recycles its unconverted ketone and alcohol; the steps are not the same, so this is a sanity check and nothing
more.

## 8. Safety, and the 2-naphthylamine point of #1497

#1497 required that a brief say how 2-naphthylamine, a proven human bladder carcinogen, is kept out. **In this
route it cannot arise.** The boundary holds naphthalene, hydrogen, oxygen, a paraffinic solvent, tetralin, its
hydroperoxide, tetralone, tetralol, DHN and 1-naphthol. There is no nitration, no nitro compound, no amination
and no aromatic amine anywhere in it, and no nitrogen-containing reagent except the pyridine-type modifier of
the oxidation (an alkylpyridine, which is not an aromatic amine of the naphthalene series) and the nitrogen
used for purging. Nor is there an alkali fusion or a sulfonation, the steps that make the 2-isomer a question
for the other naphthol route (S4 and S5 both name the beta-isomer as the defect of the sulfonation route).

That is a property of the chemistry, and the specification backs it up rather than carrying it: S12 reports
commercial 1-naphthol batches at below 1500 ppm of 2-naphthol and below 100 ppm of 1-naphthylamine, limits a
route that never makes either compound meets by construction. The product specification of section 5 keeps
both limits anyway, so that a later change of route cannot quietly drop them, and **any future variant that
reintroduces an amine or an alkali fusion must re-open this section**.

The real hazards of this route are different ones:

| Hazard | Evidence | First measures |
|---|---|---|
| **Tetralin hydroperoxide** | Explodes on superheating (S14). S4 calls its selective synthesis dangerous; S6 keeps the inventory small on purpose | The selected oxidation holds 0.82 wt% THP (S3), not 25-35 wt%. No distillation of a peroxide-bearing stream before it is decomposed; a relief and inerting study is needed |
| **Tetralin peroxides in storage** | Tetralin forms explosive peroxides (S13); check before distilling | Inhibited storage, nitrogen blanket, peroxide testing |
| **Oxidation with air under pressure** | Tetralin flash point 77 °C, explosive limits 0.8-5.0 vol%, autoignition 385 °C (S13); the oxidiser runs at 140 °C | Keep the vent gas outside the flammable range, oxygen analysers, a vent system sized for a deflagration |
| **Hydrogenation runaway** | S2: an undiluted naphthalene feed ran away from 280 to above 350 °C and broke the catalyst | The solvent of S1 is a safety measure, not only a heat-transfer one |
| **Catalyst regeneration** | S8 burns coke off the platinum; exothermic | Oxygen below 2 vol% at the start, bed thermocouples |
| **1-Naphthol** | Acutely toxic by the dermal route, causes serious eye damage and is hazardous to water (supplier classifications, not read in a primary source here); S15 gives a predicted no-effect concentration of 2 µg/L | Closed handling and packing; no release to drains. Open point 9 |

## 9. Property and model gaps

Components: naphthalene, hydrogen, the paraffinic solvent, tetralin, THP, 1-tetralone, 1-tetralol, DHN,
1-naphthol, the alkylpyridine modifier, water, oxygen, nitrogen. From S16: tetralin boils at 480 K and melts at
237 K; 1-naphthol melts at 368 K and boils at 552-561 K; naphthalene melts at 353 K and boils at 490 K.
Missing from the open sources read:

- the vapour-liquid equilibrium of 1-naphthol with the tetralone, which S11 says is azeotropic at 30-40 mmHg
  and which decides whether D-004 can ever be a distillation;
- the solubility of 1-naphthol in heptane or another paraffin against temperature, which sizes the
  crystalliser and sets the mother-liquor loss;
- the kinetics and the heat of the tetralin autoxidation, and the decomposition kinetics of THP in the
  reactor;
- the heats of R1 to R4 (only enthalpies of formation of naphthalene, tetralin and 1-naphthol were read, S16);
- the conditions and selectivity of the tetralol pre-treatment (D-003);
- the composition of the oxidation residue.

Method proposal (**ASSUMED**, unqualified): specified conversions and efficiencies for the reactors, an
activity model (NRTL or UNIQUAC) for the organic separations, a solid-liquid equilibrium for the crystalliser.
**Benchmarks**: none. No open plant balance, energy figure or LCI dataset for 1-naphthol was found, and the
yields above come from patent examples at laboratory and pilot scale.

## 10. Open points

1. Accept or change the capacity, the geography and the selected variants (D-001, D-002). Size the tetralin
   recycle at 9.1 % conversion per pass, and ask whether a higher conversion at a worse efficiency is better.
2. The naphthalene supplier (#1098) and its sulfur content, which decides between the catalyst of S1 and that
   of S2; and the hydrogen consumed by the 2.9 % that goes to decalin.
3. Conditions, catalyst and conversion of the tetralol pre-treatment R6 (D-003), which decides where the
   plant sits between case A and case B of section 7 and how much hydrogen it makes.
4. The amine modifier: how much MEP is lost, where it goes, and whether it ends up in the product or the
   effluent. S3 feeds 4.8 wt% of it and does not say.
5. Steam, fuel, power, cooling and compression per tonne; the amount and composition of the oxidation residue.
6. The recovery: crystallisation (S8) against azeotropic distillation with DEG (S11), the solvent inventory
   and its fate, and above all the **ASSUMED** mother-liquor recycle and purge of D-004, on which the 1217 kg/t
   tetralone reactor feed depends. A source for a worked-up recovery is wanted.
7. The hydrogen-rich off-gas: flow, purity and whether it can go back into the hydrogenation.
8. The heats of reaction and the relief case of the oxidiser; a peroxide hazard study.
9. A primary open source for the hazards and classification of 1-naphthol itself (no ICSC card was found).
10. The EPA compliance evaluation of a US plant that made tetralone and 1-naphthol, which could not be
    downloaded here; it may hold a plant-scale process description and effluent data.
11. A world production figure. S15's Japanese quantities are all that was read.
12. Whether the 1-naphthylamine route belongs in the library at all, with the sources a person supplies
    (section 1).

**Next bounded deliverable (recommended)**: a BFD with a closed component material balance of the three
reactors and the two recycles, without energy figures. Points 1, 3 and 5 come first.

## 11. Status against #1497

| Acceptance item of the issue | Status |
|---|---|
| Check existing entries and issues, select a canonical product/route boundary | Done, section 2; boundary in section 5 |
| Review design references, record edition/DOI/pages, access and reuse limits | Done, section 3 |
| Compare industrial route alternatives, identify reusable operations and utility dependencies | Done **within the tetralin route** (section 4) and section 6. The amine route is **not** compared: no sources (section 1) |
| Define capacity, feed state, product specification, geography and boundary, leaving unknowns explicit | Done, section 5; unknowns marked ASSUMED or unknown |
| Select the next deliverable, identify benchmarks and model gaps | Done, sections 9 and 10 |
| Review and accept the brief with limitations | **Open**: a person has not reviewed this |
| Simulation basis to collect | Partly: reactions, conditions, conversions and selectivities are in sections 4, 5 and 7. Utilities, property data, residue composition and the separation train's specifications are open (sections 9, 10) |
