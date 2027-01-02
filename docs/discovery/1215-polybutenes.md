---
stage: design-brief/v1
issue: 1215
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polyolefins
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Polybutenes (conventional polyisobutylene from raffinate-1)

[Issue #1215](https://github.com/ChemE-as-Code/process-library/issues/1215) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief · P3 · no process ID reserved** · calculation maturity *not
assessed*. Site, capacity and geography are **OPEN**. Numbers in brackets refer to the
[source register](#source-register); patents are cited as column:line. Values marked
"calculated" are ours. The Ullmann chapter "Polybutenes" is a reading pointer only and was not
used.

## Decision

Select **conventional polybutene of Mn about 950, made by polymerising the isobutene in a C4
raffinate-1 with an aluminium chloride type catalyst**. The n-butenes and butanes pass through
as the reaction medium and leave as a co-product.

- **Why this route:** a 2024 patent describes direct polymerisation of the isobutene in
  raffinate-1, without separating the other butenes, as current practice for conventional
  grades [1, 1:33–37].
- **Why this grade:** one patent example gives feed, catalyst dose, conversion, Mn and viscosity
  for the same run, on a reactor fed with about 13.4 m³/h [2, 13:40–15:42]. It is the basis of
  the balance below.
- **Result (calculated):** 1 t of product needs about **2.90 t of raffinate-1** at 38 wt%
  isobutene and returns about **1.82 t of C4**. More C4 leaves the plant than
  polymer, so any later assessment must state how that co-product is treated.

## Which polymer is meant

| Name | Monomer | Form | In this brief? |
|---|---|---|---|
| Polybutene, or low-molecular-weight polyisobutylene (PIB) | mostly isobutene, from a mixed C4 cut [3, 1:19–33] | viscous liquid; Mn about 300 to 5,000 [3, 1:22–23] | **yes** |
| Poly(1-butene) | 1-butene [4, (a)] | solid resin, density 0.904 to 0.920 g/cm³, specified by melt index [4, (b)(1)] | no: different monomer, catalyst and product |
| High-molecular-weight PIB and butyl rubber | isobutene, for butyl with a little isoprene | elastomer | no: see [1110](1110-butyl-rubber.md) for butyl rubber |

US chemical reporting lists two names separately: "butene, homopolymer"
(CAS 9003-29-6) and "1-propene, 2-methyl-, homopolymer" (CAS 9003-27-4) [5]. Which number a
given commercial grade carries is **OPEN**. `1-butene-1` makes the monomer of the *other*
polymer and is not a feed here.

## Product and functional unit

**1,000 kg of finished polybutene at the stripper outlet, before packaging**, with the
properties of the matched run [2, 15:36–42]:

| Property | Value |
|---|---|
| Number average molecular weight, Mn | about 950 |
| Viscosity at 100 °C | 190 to 240 cSt |
| Mw/Mn | about 1.80 to 1.90 |
| Residual chlorine | about 70 ppm |
| Polymer of Mn 500 or less | below 25 wt% (stated for the shared procedure [2, 15:4–7]) |
| End groups | **OPEN** for this run; commercial grades made with AlCl₃ or alkylaluminium chlorides generally had below 10 % vinylidene [6, 4:41–44] |

A named commercial specification, colour, flash point and water content are **OPEN**.

## Route comparison

| Route | Feed | Reported result | Decision |
|---|---|---|---|
| **Ethylaluminium dichloride (EADC) + HCl** | raffinate-1 type cut, 38 wt% isobutene | 98 % isobutene conversion, Mn about 950, 10 °C, about 30 min [2, 15:20–42] | **selected**: matched run |
| Solid AlCl₃ + HCl | refinery cut, 15 to 22 wt% isobutene | 98 % conversion, Mn about 900 to 1,300, about 10,000 US gal/h of feed, −2 to 0 °C [7, 6:27–53] | same flowsheet family; keep as the first variant |
| BF₃·ethanol, highly reactive PIB | raffinate, 38.0 % isobutene | 87 % conversion, Mn 955, 76 % vinylidene, 5 % light polymer, 1.1 kg/h [6, 3:44–4:41] | not first: different product, small scale, fluoride-bearing wash water |
| BF₃ on isobutene upgraded from raffinate | about 89 wt% isobutene after hydroisomerisation and distillation, diluted with recycled C4 [3, 5:7–52] | high vinylidene grade | not first: adds a feed-preparation plant |

BF₃ grades are the larger-volume low-molecular-weight product today [8, section 3.1], and
current methods for them need isobutene low in n-butenes [1, 1:38–46]. If the library wants the
fuel- and lubricant-additive intermediate instead, that is a **separate entry** fed by
high-purity isobutene. The two should not share one inventory.

**Deployment.** INEOS states that at Lavéra (France) the isobutene in the C4 cut left after
butadiene extraction is polymerised on site to polybutene [9]. That confirms the feed and
product at a named site. The page does not name the catalyst. A 1964 patent reports 60 barrels a
day over solid AlCl₃ [10, 7:57–60]. Current industrial use of the selected EADC/HCl
configuration is **unverified**, so the issue's deployment flag stays as it is.

## C4 feed

Composition in wt%, with two exceptions: source 6 prints "%" without a basis, and the library
stream is in mol% as its flowsheet records it.

| Component | Matched run [2, 13:40–43] | Raffinate in the BF₃ example [6, 3:44–50] | `butadiene-1` raffinate-1, stream S4 (mol%) |
|---|---:|---:|---:|
| Isobutene | 38 | 38.0 | 48.5 |
| 1-Butene | 30 | 27.9 | 16.1 |
| 2-Butenes | 18 (see note) | 20.1 | 20.2 |
| n-Butane | 10 | 11.0 | 11.0 |
| Isobutane | 4 | 3.0 | 2.6 |
| 1,3-Butadiene | below 0.2 | not listed | 0.31 |
| Propadiene | not listed | not listed | 1.24 |
| Water | below 40 ppm(wt) after drying | not listed | about 340 ppm(wt) (`DESIGN.md`) |

*Note.* The patent prints "butene-1" twice, at 30 % and at 18 %. We read the 18 % as 2-butenes
(**ASSUMED**), because the total is then 100 % and the cut resembles the neighbouring column.
The balance lumps the n-butenes, so it does not depend on this reading.

**Library supply.**

- `butadiene-1` makes `c4-raffinate` and is the natural supplier. Against the matched run it is
  too rich in butadiene and too wet, and it carries propadiene. Selective hydrogenation and drying
  are therefore needed between the two; their duty and the propadiene limit are **OPEN**.
- `mtbe-1` and `tert-butanol-1` draw on the same isobutene.
- `isobutene-1` and `isobutene-tba-1` make high-purity isobutene. They suit the BF₃ variant, not
  this route.
- The raffinate of `btx-1` is the non-aromatic residue of aromatics extraction. It shares only
  the word and is not a C4 feed.
- `chlor-alkali-1` supplies caustic. `aluminium-chloride-anhydrous-1` would supply the AlCl₃
  variant. `hydrogen-chloride-1` makes 33 wt% acid, not the anhydrous gas needed here.
- **Purchased, no library entry found:** EADC, its isoparaffin solvent, anhydrous HCl and desiccant.

## Boundary

From raffinate-1 at the battery limit to stripped polybutene in the rundown line. The sequence
follows [2, 8:34–9:12].

| Stage | In | Out | Status |
|---|---|---|---|
| 1. Feed conditioning | raffinate-1, desiccant (CaCl₂ in the example) | dry C4, spent desiccant or regeneration water | desiccant use **OPEN** |
| 2. HCl addition | dry C4, anhydrous HCl | C4 with tert-butyl chloride; below 0.1 ppm free HCl [2, 15:23–24] | sourced |
| 3. Polymerisation | treated C4, EADC as a 15 wt% solution | polymer in unreacted C4 | 10 °C, about 2.1 bar, about 30 min [2, 15:28–31] |
| 4. Quench and washes | water, caustic, water | washed organic layer, spent wash water with aluminium and chloride | water and excess caustic **OPEN** |
| 5. C4 removal | washed organic layer, heat | **C4 co-product**, polymer | no isobutene recycle is needed at 98 % conversion |
| 6. Light-polymer stripping | polymer, heat, steam if used | **light polymer**, finished polybutene, condensate | steam use **OPEN** |

**Outside:** cracker and butadiene extraction, catalyst manufacture, off-site wastewater
treatment, packaging, and conversion to succinic anhydride derivatives.

## Material screen for 1,000 kg of product

**Inputs:** 38 wt% isobutene in the feed; 98 % of it converted to polymer; EADC at 0.030 wt% of
the feed; HCl at 190 ppm of the feed [2, 15:20–35]. Light polymer is taken as 8 % of the finished
product. That figure belongs to the Mn 1,300 run of the same patent [2, 15:14–16]; using it at
Mn 950 is **ASSUMED**. The base case also **ASSUMES** that no n-butene reacts.

- Polymer formed = 1,000 × 1.08 = 1,080 kg
- Raffinate-1 = 1,080 / (0.38 × 0.98) = 2,900.1 kg

| In | kg | Out | kg |
|---|---:|---|---:|
| Isobutene | 1,102.04 | Finished polybutene | 1,000.00 |
| n-Butenes | 1,392.05 | Light polymer | 80.00 |
| Butanes | 406.02 | C4 co-product | 1,820.11 |
| EADC (active) | 0.87 | Catalyst solvent, leaving with the light polymer (**ASSUMED**) | 4.93 |
| Catalyst solvent | 4.93 | NaCl | 1.68 |
| HCl | 0.55 | Al(OH)₃, as a formal product | 0.53 |
| NaOH, stoichiometric | 1.15 | Ethane from the ethyl group | 0.21 |
| Water consumed in hydrolysis | 0.12 | Water formed in neutralisation | 0.27 |
| **Total** | **2,907.73** | **Total** | **2,907.73** |

The caustic line uses C₂H₅AlCl₂ + H₂O + 2 NaOH → Al(OH)₃ + 2 NaCl + C₂H₆ and
HCl + NaOH → NaCl + H₂O, with atomic masses from [11]. The real caustic use, the aluminium
species at the wash pH and the fate of the ethane are **OPEN**.

**What the zero residual means.** The table closes **by construction**: the C4 co-product is
found by difference, so this is not evidence of a closed plant balance. The patent prints no
outlet flows. Known gaps:

- **Chlorine:** 70 ppm in the product is 0.07 kg. The table counts all chlorine as NaCl and also
  counts the product as pure polymer, so 0.07 kg is double-counted.
- **n-Butenes in the polymer:** isobutene was measured to be about 543 times as reactive as
  1-butene and 294 times as reactive as cis-2-butene, with TiCl₄ in hexane at 0 °C [8, section 2.2].
  **ASSUMING** those ratios hold here and that trans-2-butene behaves like cis, conversion by
  1 − 0.02^(1/r) is 0.7 % and 1.3 %. That moves about 13 kg from the C4 to the polymer.
- **Water dissolved in the C4, vent losses and spent desiccant:** **OPEN**.

**A partial check on the n-butenes.** In a separate AlCl₃ run giving a polymer of molecular weight
950, a feed with 13.5 % isobutene, 8.3 % cis- and 7.9 % trans-2-butene left a C4 stream with about
2 %, 9.3 % and 8.9 % [12, 6:46–65]. If only isobutene had reacted, the 2-butenes would have risen
by 0.98/0.865 to 9.4 % and 9.0 %. The reported values agree within about 1 %, so 2-butene
uptake is small. 1-Butene is not reported for that stream.

### Sensitivity

| Case (one change from the base) | Raffinate-1, kg | C4 returned, kg | Light polymer, kg |
|---|---:|---:|---:|
| Base | 2,900 | 1,820 | 80 |
| 20 wt% isobutene in the feed (**ASSUMED**, lean cut) | 5,510 | 4,430 | 80 |
| 48.5 wt% isobutene (`butadiene-1`) | 2,272 | 1,192 | 80 |
| 95 % conversion (**ASSUMED**) | 2,992 | 1,912 | 80 |
| Light polymer 15 % of product (**ASSUMED**) | 3,088 | 1,938 | 150 |

Isobutene content matters far more than conversion. Lower-Mn grades are made warmer: one patent
reports about 100 units of molecular weight lost per °C [7, 6:22–24].

**Catalyst comparison.** The base case uses 0.87 kg of EADC per tonne. For solid AlCl₃, an
isobutene to catalyst mass ratio of 300:1 to 50:1 [7, 6:48–51] gives 3.7 to 22 kg on the same
isobutene (calculated). About one pound per barrel [10, 7:58–60] gives about 3.2 kg/t at an
**ASSUMED** density of 0.87 to 0.90 g/cm³. Aluminium and chloride in the wash water scale with this
choice.

**Scale.** Example 2 repeats the procedure of Example 1, whose feed rate is about 13.4 m³/h
[2, 13:55–57]. At a calculated liquid density of 607 kg/m³ [11] this is about 8.1 t/h of feed and
2.8 t/h of product, or 22 kt/a at an **ASSUMED** 8,000 h/a.

## Co-products and wastes

- **C4 co-product, 1,820 kg:** calculated 1.2 % isobutene, 76.5 % n-butenes and 22.3 % butanes.
  It resembles `c4-raffinate-2`. `butanone-1` uses such a cut, with 87 wt% n-butenes and 13 wt%
  butanes (its D-003). Organic chlorides, water and butadiene limits for that use are **OPEN**.
- **Allocation:** C4 leaves in larger mass than the product. The choice between mass, value and
  a returned-stream treatment changes the result strongly, and is left to the process entry.
- **Light polymer, 80 kg:** sold as a light grade or burned; **OPEN**.
- **Wash water:** contains aluminium, sodium chloride and emulsified hydrocarbon. Volume and load
  are **OPEN**. US effluent rules list polybutenes among the thermoplastic resins
  [13, 40 CFR 414.40].

## Screening energy

Heat at the process side only, per 1,000 kg of product. Property values are from [11].

| Load | Basis | GJ |
|---|---|---:|
| Heat of polymerisation, removed at 10 °C | 300 Btu/lb [14, 14:32] = 698 kJ/kg of isobutene converted (basis derived below); 1,080 kg | 0.75 |
| Feed cooling, 40 °C (**ASSUMED**) to 10 °C | 2,900 kg × 2.27 kJ/(kg K) × 30 K | 0.20 |
| **Refrigeration before heat recovery** | | **0.95** |
| Heating C4 from 10 to 60 °C | 1,820 kg × 2.27 kJ/(kg K) × 50 K | 0.21 |
| Vaporising C4 at 60 °C | 1,820 kg × 324 kJ/kg | 0.59 |
| Heating polymer from 10 to 149 °C | 1,080 kg × 2.1 kJ/(kg K) (**ASSUMED**) × 139 K | 0.32 |
| **Heating before heat recovery** | sum of unrounded values | **1.11** |

**Basis of the heat of polymerisation.** The source prints no mass basis, but its Tables 4 and 5
imply one: feed rate × density × isobutene fraction × conversion × 300 Btu/lb gives 604 and
20,559 Btu/min, which are the heats generated that the tables print [14]. The value is therefore
per pound of isobutene converted. It is a design input for a BF₃ process at 60 °F; using it here
is **ASSUMED**.

The flash temperatures follow a reported C4 flash with a top at about 49 to 77 °C and a base at
about 143 to 154 °C [12, 7:64–66]. At an **ASSUMED** coefficient of performance of 4, the
refrigeration needs about 66 kWh of electricity. Exchanging cold reactor product against feed
would cut both totals. Column reflux, light-polymer stripping, steam, vacuum, agitation, pumping,
water heating and boiler losses are **OPEN**, so neither total is a plant energy figure.

## Hazards

Listed facts only. No risk assessment was made; exposure, reactivity and inventory are
**not assessed**.

| Substance | Sourced fact |
|---|---|
| Isobutene (2-methylpropene) | US accident-prevention threshold 10,000 lb held in a process [13, 40 CFR 68.130] |
| Hydrogen chloride, anhydrous | threshold 5,000 lb [13, 40 CFR 68.130 and 29 CFR 1910.119]; workplace ceiling 5 ppm [13, 29 CFR 1910.1000] |
| Alkylaluminiums (we read EADC as one) | process-safety threshold 5,000 lb [13, 29 CFR 1910.119, Appendix A] |
| Boron trifluoride (variant only) | process-safety threshold 250 lb [13, 29 CFR 1910.119, Appendix A]; workplace ceiling 1 ppm [13, 29 CFR 1910.1000] |

Whether a threshold applies depends on the inventory in the plant, which is **OPEN**. Topics for a
later hazard review: loss of cooling during polymerisation, water contact with concentrated
catalyst solution, a liquefied flammable C4 inventory, and acid corrosion ahead of the caustic wash.

## Overlap with existing work

- The open estimate `polyisobutylene-cationic` in `lci/open/chemicals-organics-b3.yaml` charges
  high-purity isobutene from `isobutene-1`, an **ASSUMED** 97 % yield, and refrigeration for a
  high-molecular-weight grade. It does not describe this route. A process entry should add its own
  dataset, not overwrite the estimate without checking its users.
- [1523](1523-hydrocarbon-resins.md) covers hydrocarbon resins, with similar cationic chemistry on
  C5 and C9 feeds, and names this issue as the owner of polybutenes.
- [1110](1110-butyl-rubber.md) covers butyl rubber, a separate product made from isobutene and isoprene.

## Before a process folder

1. A plant or licensor source for the catalyst now used at a named raffinate-1 site.
2. Measured outlet flows and light-polymer yield at Mn 950.
3. Wash water, caustic excess, effluent load and desiccant use.
4. Diene, propadiene, oxygenate, sulfur and water limits for the feed.
5. Organic chloride in the C4 co-product, its buyer and the allocation rule.
6. Vapour–liquid equilibrium for C4 over polymer, and stripping steam or vacuum duty.
7. A measured heat of polymerisation for this catalyst and grade.

**Recommendation:** proceed to a concept entry for conventional polybutene on the raffinate-1 of
`butadiene-1` once items 1 to 3 are answered or explicitly assumed. Keep highly reactive PIB as a
separate candidate.

## Source register

Accessed 2026-12-30. Facts and numbers are restated in our own form; no text, tables or drawings
are reproduced. "US patent" means published by the USPTO, whose terms describe patent text as
typically free of copyright; this says nothing about whether the patented process may be used.

| No. | Source | Used for | Reuse |
|---:|---|---|---|
| 1 | [US 12,116,426 B1](https://patents.google.com/patent/US12116426B1/en) (2024), Processes for converting C4 feeds to isobutylene, polyisobutylene, or derivatives thereof | current practice by grade | US patent |
| 2 | [US 5,177,288](https://patents.google.com/patent/US5177288A/en) (1993), Polybutene process; Examples 1 and 2, flowsheet description | reference run, boundary | US patent |
| 3 | [US 9,683,060 B2](https://patents.google.com/patent/US9683060B2/en) (2017), Method for preparing polybutene | definition, molecular weight range, upgraded feed | US patent |
| 4 | [21 CFR 177.1570](https://www.ecfr.gov/current/title-21/section-177.1570), Poly-1-butene resins and butene/ethylene copolymers | identity of poly(1-butene) | US government work |
| 5 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data), nationally aggregated file | names and CAS numbers | US government work |
| 6 | [US 4,605,808](https://patents.google.com/patent/US4605808A/en) (1986), Cationic polymerization of 1-olefins; Example 1 | BF₃ variant, end groups of commercial grades | US patent |
| 7 | [US 4,558,170](https://patents.google.com/patent/US4558170A/en) (1985), Polyisobutylene process; Examples 2 and 3 | AlCl₃ variant, temperature effect | US patent |
| 8 | Nifant'ev, Korchagina, Chinova and Tavtorkin (2023), Polyisobutylenes with controlled molecular weight and chain-end structure: synthesis and actual applications, *Polymers* 15(16), 3415, [doi:10.3390/polym15163415](https://doi.org/10.3390/polym15163415) | relative reactivity, product families | CC BY 4.0 |
| 9 | INEOS Oligomers, [Sites](https://www.ineos.com/businesses/ineos-oligomers/sites/), Lavéra entry | named site, feed and product; no numbers used | company copyright, fact only |
| 10 | [US 3,119,884](https://patents.google.com/patent/US3119884A/en) (1964), Reactor and method for polymerizing olefins; Example | early AlCl₃ output and catalyst use | US patent |
| 11 | Python packages `chemicals` 1.5.2 (`elements.periodic_table`) and `thermo` 0.6.1 (liquid density, heat capacity and heat of vaporisation at 10 and 60 °C; HEOS_FIT for vaporisation) | atomic masses, C4 properties | MIT |
| 12 | [US 4,465,887](https://patents.google.com/patent/US4465887A/en) (1984), Process for producing butylene polymers; Example V, first polymerisation section | n-butene check, flash temperatures | US patent |
| 13 | [eCFR](https://www.ecfr.gov/), text of 2026-12-01: 29 CFR 1910.119 and 1910.1000, 40 CFR 68.130 and 414.40 | thresholds, exposure limits, effluent category | US government work |
| 14 | [US 7,056,990 B2](https://patents.google.com/patent/US7056990B2/en) (2006), Process for producing mid-range vinylidene content polyisobutylene polymer products | heat of reaction, Tables 4 and 5 | US patent |
