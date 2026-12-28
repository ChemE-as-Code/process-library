# Ethyl tert-butyl ether and tert-amyl ethers

[Issue #1647](https://github.com/ChemE-as-Code/process-library/issues/1647) ·
[refinery tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed, awaiting human acceptance.** The reference product is
ethyl tert-butyl ether (ETBE) from the isobutene of a C4 raffinate and dehydrated
bioethanol. A fixed-bed resin reactor does most of the conversion and a catalytic
distillation column finishes it. The tert-amyl ethers TAME and TAEE are named
variants, outside the balance. No process ID, capacity or plant design is approved.

Letters in brackets refer to the source register at the end.

## Proposed basis

| Item | Proposal | Status |
| --- | --- | --- |
| Reference product | Fuel-grade ETBE with 5.0 wt% ethanol; quantities per tonne of contained ETBE | 5 wt% is the design target of the simulated cases in [C]; the sales specification is open |
| Capacity | 100 kt/a contained ETBE in 8000 h/a, 12.5 t/h | ASSUMED |
| C4 feed | Steam-cracker raffinate-1, 48.5 wt% isobutene | Product of `butadiene-1`; [C] gives 33–50 wt% as typical |
| Ethanol feed | Bioethanol, 99.0 wt%, the rest water | Purity used in [C]; the bio origin is a choice of this brief |
| Isobutene conversion | 97 % overall | ASSUMED, see below |
| Isobutene selectivity to ETBE | 98.5 % | Derived below from [C], a simulation |
| Geography | Generic European site beside a C4 supplier | ASSUMED |
| Delivery states | Pressures and temperatures of feeds and products | Open |

ETBE is preferred over TAME and TAEE as the reference because it has one defined olefin,
a feed the library already makes, a published case with stream rates [C], and
an existing MTBE entry to build on. The amyl ethers need a naphtha cut whose reactive
olefin assay is not yet sourced.

## Overlap with the library

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
has no ETBE, TAME or TAEE entry. The open inventory data hold one screening
estimate for ETBE ([chemicals-organics-b3.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml)),
by stoichiometry with ASSUMED energy and no flowsheet.

| Entry | Relation to a future ETBE entry |
| --- | --- |
| [mtbe-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mtbe-1) ([#509](https://github.com/ChemE-as-Code/process-library/issues/509)) | Structural template: catalytic distillation, water wash, alcohol recovery. Not a feed. Competes for the same raffinate. |
| [butadiene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-1) | **C4 feed link.** Exports raffinate-1, already linked to `mtbe-1` and `tert-butanol-1`. |
| [bioethanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bioethanol-1) | **Ethanol feed link.** Corn dry grind, 99.55 wt%. |
| [ethanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethanol-1) | Fossil ethanol alternative from ethylene. Loses the renewable share. |
| [isobutene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isobutene-1) | Not a proposed feed: it cracks MTBE to pure isobutene, so ETBE from it would break one ether to make another. |
| [isobutene-tba-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isobutene-tba-1) | Possible pure-isobutene feed, but purity beyond what etherification needs. |
| [tert-butanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tert-butanol-1) | Competing use of the raffinate; feed only for the tert-butanol route below. |

At the assumed capacity the plant needs 14.8 t/h of raffinate and 6.4 t/h of ethanol.
`butadiene-1` makes 19.7 t/h (12.5 t/h butadiene × 1.573) and `bioethanol-1` 9.0 t/h,
so one plant of each could supply it, if no other user draws on them.

Sugarcane ([#1478](https://github.com/ChemE-as-Code/process-library/issues/1478)) and
lignocellulosic ethanol ([#1477](https://github.com/ChemE-as-Code/process-library/issues/1477))
are later options for the ethanol link. Gasoline blending belongs to
[#858](https://github.com/ChemE-as-Code/process-library/issues/858), butanols to
[#878](https://github.com/ChemE-as-Code/process-library/issues/878).

## Route comparison

| Configuration | Evidence | Decision |
| --- | --- | --- |
| One fixed-bed stage, then an ether column | 95.2 % conversion, equilibrium at 50 °C [C, variant A] | Benchmark. Simplest, but leaves isobutene in the raffinate. |
| Two fixed-bed stages, ether removed between them | 99.8 % conversion [C, variant B] | Benchmark. Distils the C4 stream overhead twice. |
| Fixed bed, then catalytic distillation | Up to about 85 % of the isobutene in the first bed, most of the rest in the column [D]; two-reactor layout described for MTBE, ETBE and TAME [B, p. 395] | **Reference.** One main column, and closest to a converted MTBE plant. |
| Catalytic distillation alone | The layout of `mtbe-1` | Rejected as reference: no conversion read for ETBE, and the column resin has no guard bed. |
| tert-Butanol with ethanol | Seen only as search results for this brief, not read | Not assessed. Forms a mole of water per mole of ether. |

**Conversion.** The refining BREF gives 98 % of the isobutene as typical for catalytic
distillation on refinery feeds and says ETBE is slightly lower than MTBE [B, p. 395]. It
gives no ETBE figure. 97 % is therefore ASSUMED. The abstract of a simulation study
of a converted MTBE plant reports 98 wt% conversion for ETBE [F].

**Selectivity.** In variant B of [C], 2793.4 kg/h of isobutene react and could give
5087 kg/h of ETBE. The product holds 5340 × 0.938 = 5009 kg/h, or 98.5 %. Variant A
gives the same 98.5 %. This is a simulated value on rounded data, not a plant measurement.

**Equilibrium and temperature.** The measured liquid-phase fit is
ln K = 4860/T − 11.46 (T in K, activity basis, 313–383 K) with a reaction enthalpy of
−40.4 ± 1.7 kJ/mol [E]. It gives K of about 36 at 50 °C, 15 at 70 °C and 7 at 90 °C,
so the last conversion must happen cool or with ether removal. [C] prefers 30–80 °C and
5–20 bar absolute in the fixed beds, and 65–85 °C and 8–11 bar absolute in the
catalyst zone of a reactive column. The heat released is about 0.40 GJ/t ETBE
(9.787 kmol × 40.4 MJ/kmol). The screening inventory entry above says about 1.0 MJ/kg;
check that figure when the entry is next revised.

**Side reactions.** Isobutene and water give tert-butanol, which water in the ethanol or
the C4 feeds [C, D]. Isobutene dimers were the largest by-products in one set of batch
runs [E]. Diethyl ether forms from two ethanol molecules. The split between them at
plant conditions is not sourced.

**Work-up.** Two azeotropes shape the separation.

- Ethanol leaves overhead with the C4, at about 2 wt% of the C4 stream at column
  conditions [D]. It is washed out with water and recovered by distillation for recycle [C].
- Ethanol and ETBE form an azeotrope with 21 wt% ethanol at 66.6 °C and atmospheric
  pressure [G]. Excess ethanol that does not go overhead therefore stays in the product.
  [G] gives 0.5–10 wt% as the general range and about 2 wt% as preferred.

The 5 wt% grade avoids a separate ether and ethanol separation. A 2 wt% grade may need
one, such as the water extraction with heteroazeotropic distillation of [G].

## Balance per tonne of contained ETBE

Main reaction: C₄H₈ + C₂H₅OH ⇌ (CH₃)₃COC₂H₅.
Molar masses: isobutene 56.108, ethanol 46.069, ETBE 102.177 kg/kmol.
One tonne of ETBE is 9.787 kmol, so the stoichiometric need is 549.1 kg isobutene and
450.9 kg ethanol, in a 1:1 molar ratio.

At 98.5 % selectivity and 97 % conversion:

1. Isobutene reacted: 549.1 / 0.985 = 557.5 kg. Isobutene fed: 557.5 / 0.97 = 574.7 kg.
2. The 8.4 kg of isobutene lost to side reactions is booked as tert-butanol (ASSUMED,
   C₄H₈ + H₂O → C₄H₁₀O): 11.0 kg, which takes 2.7 kg of water.
3. Product: (1000 + 11.0) / 0.95 = 1064.3 kg, holding 53.2 kg of ethanol.
4. Ethanol: 450.9 + 53.2 = 504.1 kg, or 509.2 kg at 99.0 wt%. Recovery from the wash is
   ASSUMED complete.
5. Raffinate: 574.7 / 0.485 = 1185.0 kg, of which 610.3 kg are other C4.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Raffinate-1 | 1185.0 | ETBE product (94.0 wt% ETBE) | 1064.3 |
| Ethanol, 99.0 wt% | 509.2 | Raffinate-2 (2.7 wt% isobutene) | 627.5 |
| | | Water left from the ethanol | 2.4 |
| **Total** | **1694.2** | **Total** | **1694.2** |

The net molar ratio of ethanol to isobutene fed is 1.07. [C] prefers 1.0–1.2 at the first
reactor. The product's 94.0 wt% ETBE compares with 93.8 wt% in variant B, but part of
that agreement is built in, because the selectivity and the ethanol content come from [C].

Wash-water make-up and bleed, dissolved C4, resin and vent losses are left out. The
real bleed is much larger than 2.4 kg: [B, p. 190] reports 1–2 m³/t of waste water.
With the 99.55 wt% ethanol of `bioethanol-1`, only 2.3 kg of water would enter, less than
the 2.7 kg booked to tert-butanol, so the by-product split must be revised for that link.

**Renewable share.** Two of the six carbon atoms come from ethanol, so 33 % of the carbon
is biogenic. Directive (EU) 2018/2001, Annex III, sets 37 % of the energy content as
renewable, at 36 MJ/kg [A]. Do not mix the two bases.

## Utilities

No measured ETBE plant data were found. These figures bound the later model.

| Quantity | Value | Applies to |
| --- | --- | --- |
| Steam | 1000–2000 kg/t | MTBE [B, p. 190] |
| Electricity | 12–20 kWh/t | MTBE [B, p. 190] |
| Cooling water, 10 °C rise | 2–8 m³/t | MTBE [B, p. 190] |
| Heat, one stage | 0.28 kWh/kg ETBE product | Simulated, variant A: (1284 + 126) kW / 5113 kg/h [C] |
| Heat, two stages | 0.50 kWh/kg ETBE product | Simulated, variant B: (1287 + 1267 + 122) kW / 5340 kg/h [C] |

The simulated heats cover only the ether and ethanol columns, at 28 wt% isobutene in the
C4 feed. The 1-butene columns of [C] are left out. [B, p. 395] also gives ranges per cubic
metre by licensor, including 1.3–3.1 kWh of electricity, far below its own p. 190 range.
Resolve that difference before using either.

## Boundary and dependencies

**Inside:** C4 and ethanol feed pumps and guard bed, reactors with heat removal, catalytic
distillation column, C4 water wash, ethanol recovery column and recycle, product cooling.

**Outside:** butadiene extraction, ethanol production, separation of raffinate-2 into
butenes and butanes, gasoline blending, waste-water treatment, steam and power supply.

- **Raffinate-2 matters.** At 2.7 wt% isobutene it does not suit polymer-grade 1-butene:
  [C] allows 2000 ppm in the 1-butene. That use needs the 99.8 % case.
- **Feed poisons.** Nitrogen compounds such as N-methylpyrrolidone can carry over from
  butadiene extraction [C], which is the solvent in `butadiene-1`. A water wash or guard
  bed upstream of the acidic resin is ASSUMED necessary.
- **Reusable from `mtbe-1`:** the wash, the alcohol recovery and the column concept. Its
  splits are for methanol and must be replaced. Ethanol and water also form an azeotrope,
  so recovered ethanol returns wet unless dried.
- **Resin.** [B, p. 190] reports replacement every two years and no regeneration.
- **Hazards to assess.** Flammable liquefied C4 and ethanol, reactor runaway on loss of
  cooling, relief loads, and ether leaks. Ethers dissolve in water and can contaminate
  groundwater [B, p. 396]. Materials of construction are open.

**Property model to test.** [C] used Dortmund-modified UNIFAC for the reactors and ether
columns and Peng–Robinson for the C4 columns. Use the equilibrium fit of [E] with a
consistent activity model. Rate data on a resin at 40–90 °C exist [H]; the rate
constants have not been read.

## Variants, not balanced

- **Converted MTBE plant.** [B, p. 74] says an MTBE unit can make ETBE with minor changes:
  more column and cooler capacity, a hotter catalytic column bottom and new ethanol/water
  column temperatures. For the same isobutene reacted, ETBE mass is 102.18 / 88.15 = 1.16
  times that of MTBE.
- **Catalytic-cracker C4.** With 14–16 wt% isobutene [C], the feed grows to about
  3.8 t C4 per tonne ETBE at 15 wt% and the same yield.
- **TAME.** C₅H₁₀ + CH₃OH ⇌ C₆H₁₄O, stoichiometrically 686 kg reactive isoamylenes and
  314 kg methanol per tonne. [B, p. 74] describes a C5 side cut of light cracked naphtha, a guard
  bed, and hydrogen over palladium-loaded resin to remove dienes. [B, p. 395] gives over
  95 % isoamylene conversion as achievable.
- **TAEE.** C₅H₁₀ + C₂H₅OH ⇌ C₇H₁₆O, stoichiometrically 604 kg isoamylenes and 396 kg
  ethanol per tonne. Annex III counts 29 % of its energy as renewable [A].
- **Whole light cracked naphtha.** Etherifies C6 and higher olefins too. No open source
  was read for its conversion or product assay.

## Gaps and next deliverable

After review, the next bounded deliverable is a **block flow diagram with a stream
ledger** for the reference case. Test it first against variants A and B of [C]
(10 t/h C4 at 28 wt% isobutene) for conversion, ETBE rate and ether-column duty.

Still open:

- measured conversion, by-product split and utilities of an ETBE plant;
- catalytic column stages, reflux and resin volume for ETBE, and resin space velocity;
- C4 and ethanol wash and recovery splits, and phase-equilibrium data to check them;
- the product specification, including water, tert-butanol and C4 limits;
- raffinate-2 use, which decides between 97 % and 99.8 % conversion;
- the reactive-olefin assay of cracked naphtha for the amyl ethers.

A person decides on acceptance and the project fields. No automatic progression to 3D.

## Source register

Facts and own calculations only. No text, table or figure is reproduced, and no patent
clearance is implied.

- **A** — [Directive (EU) 2018/2001](https://eur-lex.europa.eu/eli/dir/2018/2001/oj),
  Annex III, rows for ETBE and TAEE. Read in the
  [legislation.gov.uk copy](https://www.legislation.gov.uk/eudr/2018/2001/annexes/data.htm),
  not in the consolidated EU text; check later amendments before use. Copy: Open
  Government Licence.
- **B** — European Commission, JRC,
  [Best Available Techniques Reference Document for the Refining of Mineral Oil and Gas](https://publications.jrc.ec.europa.eu/repository/handle/JRC94879)
  (2015), Sections 2.11, 3.11 and 4.11, printed pp. 73–74, 190 and 395–396. Read in the
  [INERIS copy](https://aida.ineris.fr/sites/default/files/documents-bref/REF_BREF_2015.pdf).
  EU publication, facts cited with attribution.
- **C** — Evonik Oxeno GmbH,
  [Process for preparing ethyl tert-butyl ether from technical mixtures of C4 hydrocarbons](https://patents.google.com/patent/US8269050B2/en),
  US 8 269 050 B2 (2012), description and Examples, Tables 1–5. The examples are Aspen
  Plus calculations with reactors at equilibrium and no reactive distillation; the patent
  itself says they are not precise enough for plant design. Patent text, facts only.
- **D** — Chemical Research and Licensing Co.,
  [Process for the preparation of ETBE](https://patents.google.com/patent/US5248836A/en),
  US 5 248 836 A (1993), description. Its 97+ % total yield refers to MTBE, so it is not used for
  ETBE. Patent text, facts only.
- **E** — Badia, Fité, Bringué, Ramírez, Cunill, Thermodynamic analysis of the experimental
  equilibria for the liquid-phase etherification of isobutene with C1 to C4 linear primary
  alcohols, [doi:10.1021/acs.jced.5b00557](https://doi.org/10.1021/acs.jced.5b00557).
  Read as the [University of Barcelona repository manuscript](https://diposit.ub.edu/dspace/bitstream/2445/96442/1/658053.pdf),
  Eq. 8 and the ETBE results. Free to read, reuse licence not confirmed, facts only.
- **F** — Medina, Montiel-Maldonado, Technical re-conversion of an MTBE plant to produce
  ETBE, *International Journal of Chemical Reactor Engineering* 5, S3 (2007).
  [Abstract only](https://heronext.epa.gov/reference/1249192). Simulation.
- **G** — Institut Français du Pétrole,
  [Process for separating ethyl tert-butyl ether and ethanol](https://patents.google.com/patent/US5348624A/en),
  US 5 348 624 A (1994), description. Patent text, facts only.
- **H** — Fité et al., Kinetics of the liquid-phase synthesis of ethyl tert-butyl ether
  (1994), [doi:10.1021/ie00027a015](https://doi.org/10.1021/ie00027a015).
  [Abstract only](https://www.osti.gov/biblio/7207833).
- **Discovery pointer only** — [Octane Enhancers](https://doi.org/10.1002/14356007.a18_037.pub3),
  Ullmann's Encyclopedia of Industrial Chemistry, pub3, Sections 5.1.1–5.1.3, pp. 10–17.
  Reading reported in #1647, not consulted here. No content or values reused.
