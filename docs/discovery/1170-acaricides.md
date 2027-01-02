---
stage: design-brief/v1
issue: 1170
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: agrochemicals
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
# Acaricides: technical amitraz from 2,4-xylidine, trimethyl orthoformate and methylamine

Discovery brief for [#1170](https://github.com/ChemE-as-Code/process-library/issues/1170), under coverage tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174), parent [#306](https://github.com/ChemE-as-Code/process-library/issues/306).
Library priority **P3**. **Proposed brief, unreviewed.** No process ID is reserved, no `coverage.yaml` entry is
created, and design maturity, calculation maturity and review status are **not assessed**.

Labels used throughout: **ASSUMED** marks a choice or estimate made here, *calculated* marks arithmetic done
here from cited inputs, and **OPEN** marks a quantity that no source read for this brief supplies. Numbers in
square brackets point to the [source register](#source-register), which records what was read, where, and on
what terms. Patent facts carry the printed **column:line** of the grant, read from the facsimile and located by
fitting the printed gutter line markers; a value printed inside a table carries no line marker and is labelled
as such. All sources were read on 2026-12-30.

## Choice

"Acaricides" is a product family, not a process: the chapter behind this issue catalogues active ingredients
across fermentation products, organophosphorus esters, carbamates, bridged diphenyls, pyrethroids and several
heterocyclic classes, and gives no unit sequence for any one of them. This brief therefore takes **one**
saleable active ingredient forward: **technical amitraz** (CAS 33089-61-1, C<sub>19</sub>H<sub>23</sub>N<sub>3</sub>,
293.41 g/mol [11]), a formamidine, made by condensing **2,4-xylidine** with **trimethyl orthoformate** and
**methylamine** and crystallising the product from isopropyl alcohol. Formulation is outside the boundary.

Why this one, against the alternatives screened:

- **Its feeds are already in the library.** `xylidines-1` makes 2,4-xylidine and `methylamines-1` makes
  methylamine [10]; no other acaricide candidate screened here has two feeds covered.
- **One open filing carries a closed per-tonne material balance and a step-by-step process description** for
  amitraz [1]. Nothing comparable was found for the other candidates screened here.
- **The saleable grade is fixed by public-domain records**: US registrations of technical amitraz carry
  assays from **93.0 %** to **99.5 %** active ingredient [3], and the identity of the companion impurities is
  named in EPA's own documents [2].
- **Deployment evidence is citable in both directions.** Plant-protection authorisations in the EU were
  withdrawn in 2004 [5], while US tolerances for cattle, hogs, milk, honey and honeycomb remain in force and
  the crop tolerances were revoked in 2015 [4]. The issue asks for deployment status to be marked explicitly,
  and for amitraz it can be, with instruments and dates.

Set aside, with the reason:

| Candidate | Why not here |
| --- | --- |
| **Abamectin** (avermectin B1, the fermentation-derived avermectin miticide) | Fermentation. Its route has no stoichiometry to check, no FAO/WHO specification exists for it, and no world or regional production tonnage was found under an open licence. It needs its own brief with a fermentation basis, not this one |
| **Propargite** | The same filing [1] carries a propargite balance (PDF p. 117), but that balance charges the ether-alcohol at 706 kg against a theoretical 708.7 kg/t (*calculated*) — i.e. at 99.6 % of theory with no excess at all — and charges 540 kg of thionyl chloride against a 339 kg requirement (*calculated*) without any output line for the 200 kg difference or for sulfur dioxide. Of its feeds, only thionyl chloride is in the library |
| **Cypermethrin** | Already the subject of [1047-insect-control.md](1047-insect-control.md); it is an insecticide with acaricidal activity, and repeating the pyrethroid class here would add nothing |
| **Carbamates / oxime carbamates** | [885-carbamates.md](885-carbamates.md) covers the carbamoyl chemistry |
| **Dithiocarbamates, mancozeb** | [957-dithiocarbamates.md](957-dithiocarbamates.md) and [1546-mancozeb.md](1546-mancozeb.md); fungicides, different chemistry |
| **Organochlorine and organotin acaricides** (dicofol, cyhexatin, fenbutatin oxide) | Withdrawn or heavily restricted; a brief built on them could not claim current deployment |

**Overlap check.** `coverage.yaml` has no entry for any pesticide active ingredient (searched for
`acaricid`, `pesticid`, `insecticid`, `agrochem`, `crop`); of the 341 folders under `processes/`, none makes a
crop-protection active — the nearest is `ortho-phenylphenol-1`, whose product is an approved active substance
used as a preservative and fungicide, not an acaricide; `chemicals/chemicals.yaml` holds `2-4-xylidine` but
no amitraz, abamectin or propargite; and the briefs under `docs/discovery/` that touch this space are the
five listed above plus
[1659-dialkyl-dithiophosphates.md](1659-dialkyl-dithiophosphates.md), which is a lubricant additive [10].
Nothing in the library overlaps the product proposed here.

## Product and boundary

**Reference product: 1,000 kg of technical amitraz, drummed.** The assay has to be stated, because the balance
below moves with it. US registrations covering the PC code for amitraz record technical and
manufacturing-use products at **93.0 %** ("U-36059 Technical"), **97.0 %**, **98.0 %**, **99.4 %** and
**99.5 %** active ingredient [3]; a 1975 technical grade at **93 %** and a single 1990s manufacturing-use
product at **97 %** are recorded in EPA's reregistration decision [2, PDF pp. 26, 28]. This brief takes
**970 g/kg (97 %)** as the functional unit (**ASSUMED**; it is a registered US grade [3] and the grade of
the single manufacturing-use product in EPA's reregistration decision [2, PDF p. 28]) and carries every
balance line twice — once per 1,000 kg of technical at that assay and once per 1,000 kg of contained amitraz —
so the grade never hides inside the yield.

What the remaining 3 % is, is **OPEN** as a quantity, but its *identity* is on the public record: EPA's
bibliography lists a gas-chromatographic method for the determination of **BTS 27919, BTS 27271, BTS 28037 and
BTS 24868 impurities in amitraz technical** [2, PDF p. 116], and elsewhere the same document identifies
**BTS-27271 as N-(2,4-dimethylphenyl)-N'-methylmethanimidamide** — the formamidine intermediate of the route,
DPMF — **BTS-27919 as 2,4-dimethylformanilide** and **BTS-24868 as 2,4-xylidine** [2, PDF pp. 54, 73, 128].
The intermediate and the feed amine are thus both specified impurities of the saleable grade, which is a
direct check on any future balance: whatever the process leaves unconverted has to fit inside that 3 %.

Physical data for the technical material, all from the same public-domain source [2, PDF pp. 23, 28]: melting
point **86–87 °C**, specific gravity **1.128 g/mL at 20 °C**, vapour pressure **3.4 × 10⁻⁴ Pa at 25 °C**,
solubility at 20–25 °C below **1 ppm in water** but **66.6 g/100 mL in xylene**, **50 g/100 mL in acetone** and
**2.38 g/100 mL in methanol**. The same document records that the parent degrades in the environment with a
half-life of about one day to DPMF, to the formanilide and then to 2,4-xylidine [2, PDF p. 54]; the
hydrolytic sensitivity of the product is therefore a design constraint on any aqueous wash, and the absence of
an aqueous wash from the plant description below [1] is consistent with it. Heat capacity, enthalpy of fusion,
enthalpy of formation and solubility in isopropyl alcohol are **OPEN**: no openly licensed source read here
gives them.

**Inside the boundary.** Purchased 2,4-xylidine, trimethyl orthoformate, triethyl orthoformate, methylamine,
isopropyl alcohol, sulfuric acid catalyst, decolourising carbon and filter aid arrive at the gate. The
operations are: acid-catalysed condensation of xylidine with trimethyl orthoformate while methanol distils;
cooling and a methylamine purge; a second heat-up with methanol distillate; cooling, addition of triethyl
orthoformate and a final hold; vacuum stripping of volatiles; and crystallisation from isopropyl alcohol
[1, PDF p. 118]. A carbon treatment with filtration over a filter aid is **ASSUMED** from the charge list,
which carries 140 kg of carbon and 150 kg of "Hyflow" in and the same masses out as spent solids
[1, PDF pp. 119–120]; the filing's process paragraph does not mention them, and the solid–liquid separation
and drying that must follow the crystalliser are **ASSUMED** too — no source read here names the equipment.
**The isopropyl alcohol and triethyl orthoformate recovery stills are inside** — the filing runs both on
recycle [1, PDF pp. 119–120]. Out of the
boundary go drummed technical amitraz, by-product methanol, recovered methylamine gas, spent carbon, spent
filter aid, the distillation residue and the isopropyl alcohol that is not recovered.

**Outside.** Manufacture of the feeds (2,4-xylidine from `xylidines-1`, methylamine from `methylamines-1`, the
orthoformates and the alcohol are gaps [10]); off-site treatment or incineration of the residue and the spent
solids; and **all formulation** — the emulsifiable concentrates at 12.5 % and 19.8 %, the 50 % wettable
powder, the 9 % impregnated dog collar and the 3.33 % beehive strip are each a separate registered product
[3] and a separate process block if the library ever wants one.

## Route and stoichiometry

Written on the reagents the filing names [1, PDF p. 118], with Ar = 2,4-dimethylphenyl:

1. **Formimidate.** Ar–NH₂ + HC(OCH₃)₃ → Ar–N=CH–OCH₃ + 2 CH₃OH
2. **Formamidine (DPMF).** Ar–N=CH–OCH₃ + CH₃NH₂ → Ar–N=CH–NH–CH₃ + CH₃OH
3. **Condensation.** 2 Ar–N=CH–NH–CH₃ → Ar–N=CH–N(CH₃)–CH=N–Ar + CH₃NH₂

Net: **2 Ar–NH₂ + 2 HC(OCH₃)₃ + 2 CH₃NH₂ → amitraz + 6 CH₃OH + CH₃NH₂**, so one molecule of methylamine is
chemically consumed per molecule of amitraz and one is released; the methyl group that survives is the central
N–CH₃ of the product. Step 3 has an open-patent alternative in which the formamidine condenses not with a
second formamidine but with a fresh molecule of the formimidate, releasing the alcohol instead of methylamine
[8, 9:1–16]; the filing's addition of triethyl orthoformate at that point [1, PDF p. 118] is consistent with
that variant, but the filing's own table shows the triethyl orthoformate going in and coming out unchanged, so
which variant it runs is **OPEN**.

Theoretical requirements, *calculated* here from the net equation with molar masses from the `chemicals`
package [11]:

| Per 1,000 kg of | contained amitraz | technical at 970 g/kg |
| --- | ---: | ---: |
| amitraz formed, kmol | 3.408 | 3.306 |
| 2,4-xylidine, kg | 826.0 | 801.2 |
| trimethyl orthoformate, kg | 723.4 | 701.7 |
| methylamine consumed (net), kg | 105.8 | 102.7 |
| methanol released, kg | 655.2 | 635.6 |
| DPMF through the middle of the route, kg | 1,105.9 | 1,072.7 |

## The plant case: one closed per-tonne table, and the three places it does not close

[1] is the environmental-clearance filing of a proposed multi-product plant at Dahej-III, Gujarat, whose
pesticide list runs to 31 lines — 30 named technicals plus intermediates — with amitraz as item 30. Its
amitraz pages carry a process description and a per-batch input/output table normalised on 1,000 kg of
product [1, PDF pp. 118–120]. The table is restated here in our own form, with the
theoretical column and every ratio *calculated* for this brief:

| Stream | Filing, kg per 1,000 kg product | Theory at 100 % assay (*calculated*) | Note |
| --- | ---: | ---: | --- |
| 2,4-xylidine in | 1,283 | 826.0 | 1.55 × theory |
| trimethyl orthoformate in | 1,306 | 723.4 | 98 kg leaves as "excess"; net 1,208, 1.67 × theory |
| triethyl orthoformate in | 444 recovered + 10 fresh | — | 444 leaves again; 2.2 % make-up |
| methylamine in | 200 | 211.7 gross | 168 leaves; **net 32** |
| isopropyl alcohol in | 4,200 recovered + 467 fresh | — | 4,200 recovered, 467 lost; **10.0 % loss on the charge** |
| sulfuric acid in | 6 | — | catalyst |
| carbon, filter aid in | 140 + 150 | — | both leave as spent solids |
| **amitraz out** | **1,000** | — | no assay stated in the filing |
| methanol out | 1,250 | 655.2 | 1.91 × theory |
| residue out | 289 | — | no composition given |

Both columns of the filing's own table add to **8,206 kg**, which is exact — checked here by re-adding both
columns of the original [1, PDF pp. 119–120]. The restatement above folds each recycle and each unconsumed
reagent into the note on its input row, so no line of either column of the original is left out. That closure is
by construction, not a measurement: three independent checks against the chemistry fail.

1. **The methylamine line cannot be right.** One tonne of contained amitraz holds 3.408 kmol of the central
   N–CH₃ group, which is **105.8 kg of methylamine equivalent** (*calculated*; 102.7 kg at 970 g/kg). The table
   consumes **32 kg net** (200 in, 168 out). Nitrogen cannot enter the product from anywhere else in the
   recipe, so either the inlet, the outlet or the product line is wrong by a factor of about three. No number
   in this brief is built on that line.
2. **The methanol line overshoots even full conversion of the amine.** If every one of the 10.588 kmol of
   xylidine charged went through steps 1 and 2, three methanols per amine would be released, i.e.
   **1,017.7 kg** (*calculated*). The table reports **1,250 kg**, leaving **232 kg** with no stated origin —
   and no methanol is charged as a wash or make-up anywhere in the recipe.
3. **The residue does not hold the unconverted amine.** The charge exceeds the stoichiometric requirement by
   **457 kg** of xylidine (*calculated*), while the only uncharacterised organic outlet is a **289 kg**
   residue. Even if that residue were pure aryl material the account would be 168 kg short.

What survives those checks is the **upper bound on utilisation**: on the filing's own charge, at most
**826.0/1,283 = 64.4 %** of the aryl amine reaches contained product, and **801.2/1,283 = 62.5 %** on the
970 g/kg technical basis (*calculated*). That is a bound on the yield, not a yield: the filing reports no
yield, no assay, no conversion and no temperature anywhere in the amitraz entry — its process paragraph
literally raises the "temperature to" with no value [1, PDF p. 118]. The **step yields of this route are
OPEN.**

The two numbers worth carrying forward from the filing are the **solvent loop** figures, because they are
internally consistent and stated on their own recycle basis: isopropyl alcohol is charged at
**4,667 kg/t** of which **467 kg/t (10.0 %, *calculated*)** is bought fresh and the rest is recovered
internally, and triethyl orthoformate is charged at **454 kg/t** with **10 kg/t (2.2 %, *calculated*)** fresh.
Where the 467 kg of alcohol goes — vent, effluent, residue — is **OPEN**: the filing gives it no destination.

The batch times, which the filing does give, set the cycle: about **11 h** of distillation on step 1, a
**3–4 h** methylamine purge, **13 h** of distillation plus a **4 h** hold on step 2, and a **2 h** stir after
the orthoformate addition [1, PDF p. 118], i.e. upwards of 33 h of reaction before stripping, carbon
treatment, crystallisation and drying. Hold-up, batch size and turnaround are **OPEN**.

## The patent case: conditions without yields

The open patent record for this chemistry is the Boots family. It gives charges, ratios and conditions, and —
checked in full on the printed facsimiles — **no isolated yield, no product mass and no assay anywhere**: every
example closes with a melting point and the sentence that a satisfactory elemental analysis was obtained.

- **The formamidine step, at kilogram scale, by a different reagent set.** US 3,729,565 Example 3 [7,
  8:42–58]: thionyl chloride **1,048 g** added to **968 g** 2,4-dimethylaniline and **543 g**
  N-methylformamide in **4 L** toluene under anhydrous conditions at **20–30 °C**, stirred 1 h, held at
  **65 °C for 16 h**, then air-sparged **2.5 h at 60 °C** to strip hydrogen chloride; cooling to 0–5 °C
  crystallises the formamidine hydrochloride, recrystallised twice from isopropyl alcohol, m.p. 166–168 °C.
  The molar ratios are **1 : 1.151 N-methylformamide : 1.103 thionyl chloride** on the amine (*calculated*).
  This is the thionyl-chloride route to DPMF, not the orthoformate route of the filing; it is the only
  kilogram-scale charge in the patents read here and it is worth carrying as the variant, with its own chloride and
  sulfur dioxide outlets.
- **Formamidine self-condensation (step 3 as written above).** US 3,864,497 Example 1 [8, 7:11–38]:
  **19.4 g** of the formamidine with **0.3 g** p-toluenesulphonic acid in **195 mL** dry xylene, refluxed
  **48 h** under anhydrous conditions with methylamine evolving; the xylene is distilled under reduced
  pressure and the product recrystallised twice from isopropyl alcohol, m.p. 88–89 °C. Example 3 [8, 7:64–8:1]
  records the same preparation **without** the acid, so the catalyst is optional and the 48 h is what it costs
  without it.
- **The orthoformate variant of step 3, which is what the plant appears to run.** US 3,864,497 Example 7
  [8, 9:1–16]: **55 g** 2,4-dimethylaniline added over **5 h** to a stirred mixture of **73.8 g** of the
  formamidine, **85 mL** ethyl orthoformate and **1.5 mL** glacial acetic acid on a steam bath, ethanol
  distilling as it forms, then a further **40 h** on the bath; strip, cool, recrystallise from isopropyl
  alcohol. Amine and formamidine are charged **equimolar to within 0.2 %** (*calculated*), which is the
  cleanest statement in the open record of how the two halves of the molecule are brought together.
  Example 6 [8, 8:41–56] runs the formamidine against the preformed ethyl formimidate for **25 h**.
- **Step 1, with its catalyst named.** The formimidate preparation printed after that example [8, 8:57–68]:
  **500 mL** ethyl orthoformate, **242 g** 2,4-dimethylaniline, **0.1 g** of the amine's hydrochloride as
  catalyst and **1,000 mL** acetonitrile, heated **5 h** on a steam bath while ethanol and acetonitrile distil
  off, excess orthoformate stripped under reduced pressure and the product distilled in high vacuum,
  **b.p. 65 °C at 0.3 mmHg**. The plant uses sulfuric acid in that role [1, PDF p. 118]; the patent uses the
  amine salt, which is the same acid catalysis without a foreign anion.

**Reaction temperatures are OPEN.** The patents give "reflux in xylene" and "on a steam bath"; the filing gives
none. Nothing read here states an operating temperature for any step in a plant.

Two documents that would close the yield gap exist and were **not used**: a Polish grant whose abstract is
reported to claim above 80 % on the formimidate, which could not be opened from this environment, and a
Chinese grant reported to give 70.96 % and 87.34 % at 98.9 % and 99.8 % purity. Both figures reached this
brief through search results, not through the documents. Chinese and Polish patent text has no established open
licence for this library, and neither document was read in the original here, so **no number from either enters
this brief**; they are recorded only as leads [9].

## Consumption, waste and utilities per tonne of technical amitraz

| Line | kg per 1,000 kg technical | Basis |
| --- | ---: | --- |
| 2,4-xylidine | 1,283 | filing [1]; theory 801.2 at 970 g/kg (*calculated*) |
| trimethyl orthoformate, net | 1,208 | filing [1]; theory 701.7 (*calculated*) |
| methylamine, net | 32 | filing [1]; **fails the nitrogen check** (102.7 required, *calculated*) |
| triethyl orthoformate, fresh | 10 | filing [1], 2.2 % of charge (*calculated*) |
| isopropyl alcohol, fresh | 467 | filing [1], 10.0 % of charge (*calculated*); destination **OPEN** |
| sulfuric acid | 6 | filing [1] |
| carbon + filter aid | 290 | filing [1]; both reappear as spent solids |
| methanol by-product | 1,250 | filing [1]; 1,017.7 at full conversion of the charged amine (*calculated*) |
| residue | 289 | filing [1]; composition **OPEN** |
| spent carbon + spent filter aid | 290 | filing [1] |
| aqueous effluent | — | none in the amitraz table; the route as described has no water wash |
| steam | **OPEN**; floor ≈4,280 MJ/t | latent heat of the stated distillate at zero reflux (*calculated*); see below |
| electricity, cooling, chilled water | **OPEN** | no duty of any kind is stated for amitraz; see below |

**Waste salt: none on this route, by construction.** Nothing in the orthoformate route carries a halide or a
neutralisation: the only acid is 6 kg/t of sulfuric catalyst and there is no base, no wash and no filter salt
in the filing's charge list [1, PDF pp. 119–120]. That is a point in its favour against the thionyl-chloride
variant [7, 8:42–58], which makes the formamidine as its **hydrochloride** and so brings hydrogen chloride,
sulfur dioxide and a neutralisation salt with it — a different waste profile and a different scrubber, and one
of the reasons the step-3 choice has to be made before any design (see [below](#before-building-the-process)).
Where the 6 kg of sulfuric acid ends up — the residue, the recovered alcohol or the methanol overhead — is
**OPEN**; the filing gives it no outlet line at all, which is one more place its table does not close.

**Mother liquor: the isopropyl alcohol filtrate, and it is the recycle.** The crystallisation runs on
4,667 kg/t of alcohol, of which the filing recovers **4,200 kg/t** and loses **467 kg/t** [1, PDF pp. 119–120];
the mother liquor is therefore not a waste stream in the filing's accounting but the feed of the alcohol
still, and the 467 kg/t is what the loop does not return. Two things about it are **OPEN** and both matter to a
balance: the **destination** of the 467 kg/t (vent, effluent or residue — the filing names none), and the
**amitraz dissolved in the liquor**, which is a direct yield loss and cannot be estimated here because the
solubility of amitraz in isopropyl alcohol and the crystallisation window are themselves **OPEN**. A purge off
the alcohol loop, which any real plant would need to keep the dissolved impurities from accumulating, appears
nowhere in the filing.

**Amitraz-specific utilities are OPEN; only a site-wide ceiling can be built.** The site is a campaign plant:
the pesticide list shares a nominal **12,000 MTPA** of the site's **20,100 MTPA** (with 8,000 MTPA of synthetic
organic and speciality chemicals and 100 MTPA of pilot-scale R&D) and carries no per-product split
[1, PDF pp. 60–61]. The utility, power and water figures are all site-wide: **4 TPH and 10 TPH steam boilers**
fired on **70.0 MT/day of coal**, **1,500 kVA of contracted power** (plus two 500 kVA standby sets on
214.0 L/h of diesel), a **2,500 TR cooling tower**, **50 TR of chilled water at 6 °C** and **50 TR of chilled
brine at −20 °C**, and a water balance of **1,308.1 KLD** in with **350.0 KLD** to process and **420.0 KLD** of
wastewater, against **441.0 KLD** of recycled water (RO permeate 179.0, treated effluent 250.0, treated sewage
12.0) and a net intake of **867.1 KLD** [1, PDF pp. 78–79].

Those divide into the site's output only as an **upper bound on the site average**, which is not the amitraz
figure and must not be used as one. On an **ASSUMED** 330 operating days a year, 20,100 MTPA is 60.9 t/day of
product (*calculated*); the two boilers at nameplate are 14 TPH, i.e. 336 t/day of steam, so the site average
cannot exceed **≈5.5 t of steam per tonne of product** (*calculated*), and 1,500 kVA at an **ASSUMED** 0.9
power factor and full load is 1,350 kW, i.e. **≈530 kWh/t** (*calculated*). Both are ceilings on a mix of 30
pesticide technicals, their intermediates and the site's speciality and performance chemicals, taken at
nameplate against nominal capacity and with the operating-day count assumed; the real amitraz duty could sit
anywhere below them.

A **floor** can be put under the steam duty from the distillate the filing does state, on a boiler-heat basis,
and it is worth having because it is the one utility number here that rests on the route rather than on the
site. Latent heats at the normal boiling point, from the `chemicals` package [11] (Riedel correlation, since
the package carries no measured value for either): **methanol 1,194 kJ/kg** at 337.6 K, **isopropyl alcohol
663 kJ/kg** at 355.4 K (*calculated*). Against the filing's own distillate quantities:

- methanol overhead, 1,250 kg/t × 1,194 kJ/kg = **1,493 MJ/t** (*calculated*)
- isopropyl alcohol recovered, 4,200 kg/t × 663 kJ/kg = **2,785 MJ/t** (*calculated*)
- **total ≈ 4,280 MJ/t of technical** (*calculated*), or about **2.0 t of steam per tonne** if saturated steam
  is taken at 2.1 MJ/kg of latent heat (**ASSUMED**; within the ≤11 bar(a) range of the library's
  `utility-steam-ng-boiler` [10], but no steam table is cited here)

That floor counts **latent heat only, at zero reflux**, and leaves out the heat of reaction, all sensible
heating of charges and solvent, the vacuum strip, the dryer and every heat loss — each of which only adds, and
a real reflux ratio multiplies the two distillation terms. So the per-tonne steam duty sits somewhere between
**≈4,280 MJ/t (≈2.0 t/t)** and the site ceiling of **≈5.5 t/t**, a factor of 2.75 (*calculated*) — wide enough
that the figure stays **OPEN** and must not be carried into a design as either bound.

Nothing better is allocable: the campaign share, the operating hours and the batch size are all **OPEN**, and
closing the gap between the floor and the ceiling needs a reflux ratio, a column pressure and a condenser duty
that no source read here supplies. **Electricity, cooling water and chilled water have no floor at all** — the
filing names no agitator, pump, centrifuge, dryer or condenser duty for amitraz — so those stay **OPEN**
outright, with only the site ceiling above them.

One trap for whoever reads the filing next: its raw-material table [1, PDF p. 69] repeats the amitraz
kg-per-batch figures verbatim under a column headed "Consumption (MT/Month)". They are the batch figures, not
a monthly consumption, and they must not be read as capacity.

## Deployment and regulatory status, as cited facts

- **United States — livestock, honey and pet uses only.** The registration data set [3] holds, for
  the amitraz PC code, technical and manufacturing-use products at 93.0 %, 97.0 %, 98.0 %, 99.4 % and 99.5 %
  active ingredient and end-use products at 2.0 %, 3.0 %, 3.33 %, 6.0 %, 9.0 %, 10.0 %, 12.5 %, 14.34 %,
  19.8 %, 22.1 % and 50.0 %. Tolerances in force under **40 CFR 180.287** cover cattle, hogs, milk, **honey
  (0.2 ppm)** and **honeycomb (9 ppm)** only; the section's amendment history ends at **80 FR 72598,
  20 November 2015** [4]. EPA's reregistration decision records that the technical product was **not produced
  domestically** [2, PDF p. 27] and that amitraz was first registered **in 1975 as a 93 % technical**
  [2, PDF p. 26].
- **European Union — not approved for plant protection.** Commission Decision **2004/141/EC** of 12 February
  2004 (OJ L 46, 17.2.2004, p. 35) did not include amitraz in Annex I to Directive 91/414/EEC; authorisations
  were to be withdrawn by **12 August 2004**, with the essential uses named in its Annex allowed, in the
  Member States listed there, until **30 June 2007**, and grace periods ending 12 August 2005 or 31 December
  2007. The stated reason is that it was not demonstrated that consumers would not be exposed above the acute
  reference dose [5].
- **Scale: no production tonnage exists in an open source.** Amitraz does not appear anywhere in the 2024
  Chemical Data Reporting public data set — a search of all four CSV files for the CAS number and for the name
  returned **zero rows** [6] — which is consistent with CDR covering TSCA substances rather than FIFRA
  actives (that reading is **ASSUMED**). The only usage figures found are EPA's 1989–1992 estimates for the
  then-registered crop uses [2, PDF pp. 25–26], which are pounds *applied*, not produced, and the proposed
  plant capacity in [1], which is a shared campaign figure. **Production volume is OPEN.**

No hazard, toxicity or exposure assessment has been made here. The RED and the registration documents contain
classifications and toxicological conclusions; this brief does not restate them, and nothing above should be
read as a statement that any stream in the boundary is safe or benign — that is **not assessed**.

## Before building the process

1. Fix the assay, then re-run the balance on contained active. Nothing in the open record states the grade the
   plant makes.
2. Find a yield. Without one, the only defensible statement is the 62.5–64.4 % bound on the aryl amine
   (*calculated*), and even that comes from a charge list that fails three stoichiometric checks.
3. Decide which step-3 variant the design runs — formamidine self-condensation with methylamine release
   [8, 7:11–38] or formimidate condensation with alcohol release [8, 9:1–16] — because the recycle gas and the
   alcohol duty differ between them.
4. Get a temperature for every step. No source read here gives one for a plant.
5. Account for the methanol. At the filing's own amine charge the route can release 1,017.7 kg/t
   (*calculated*); whether it is sold, burnt or recovered changes the process boundary.
6. Give the 467 kg/t of lost isopropyl alcohol a destination, and the 289 kg/t residue a composition.
7. Decide whether DPMF is purchased or made inside, and whether the thionyl-chloride route [7, 8:42–58] —
   which brings hydrogen chloride and sulfur dioxide outlets with it — is the variant worth carrying, since
   `thionyl-chloride-1` is already in the library [10].

## Open questions

- Operating temperatures, batch size, cycle time and campaign hours: **OPEN**.
- Steam per tonne: **OPEN** between a floor of ≈4,280 MJ/t (latent heat of the stated distillate at zero
  reflux, *calculated*) and a site-average ceiling of ≈5.5 t/t; a reflux ratio and a column pressure would
  close it. Electricity, cooling and chilled water per tonne: **OPEN** with no floor at all.
- Yield and conversion per step, and the assay of the plant's tonne: **OPEN**.
- Composition of the residue, destination of the solvent loss, and any vent or scrubber duty: **OPEN**.
- Solubility of amitraz in isopropyl alcohol, its crystallisation window, heat capacity and enthalpy of
  fusion: **OPEN**; no openly licensed source read here gives them.
- Whether the filing's triethyl orthoformate line is a true recycle or a bookkeeping entry: **OPEN**.

## Source register

| Key | Source | What was taken | Access and reuse |
| --- | --- | --- | --- |
| [1] | M/s **Shivalik Rasayan Limited**, Plot D-3/16, GIDC Dahej-III, Vagra, Bharuch (Gujarat) — *EIA/EMP Report for a proposed pesticides, intermediates and synthetic organic chemicals unit*, prepared by Eco Chem Sales and Services, Surat, ref. 2020_ECSS_EIAI2_2000004, filed on the MoEFCC/Parivesh environmental clearance portal. [PDF](https://environmentclearance.nic.in/DownloadPfdFile.aspx?FileName=kBjEfboy4Lal9q5NPk60NHe0GcVV2q3n2pk2q+1B/n5vcJOI1nh4lsi9RmZfdGOm&FilePath=93ZZBm8LWEXfg+HAlQix2fE2t8z/pgnoBhDlYdZCxzUeqEISsDpNmaozay3MPM7v) (339 pp.; the host serves an incomplete TLS chain, so `curl -sk` is needed; printed page = PDF page − 47) | Amitraz process description and batch times (PDF p. 118); the input/output table per 1,000 kg of amitraz (PDF pp. 119–120); the raw-material table and its mislabelled column (PDF p. 69); the propargite entry used in the comparison (PDF p. 117); the product list, the shared 12,000 MTPA pesticide campaign capacity and the 20,100 MTPA site total (PDF pp. 60–61); site power and standby sets, the two steam boilers, coal and diesel, the cooling tower, chilled water and chilled brine, and the water, recycle and wastewater balance (PDF pp. 78–79) | Public filing on an Indian government portal, downloaded and read here. Facts and numbers restated in our own form with page locators and with our own theoretical and ratio columns added; no table, figure or passage is reproduced. These are **proposed** figures of an application, not measured plant output, and the document is a Government of India publication with no open licence: it is used for facts and numbers with citation, as the library's other Indian clearance-filing sources are |
| [2] | US EPA, *Reregistration Eligibility Decision (RED) — Amitraz*, Case 0234, [PDF](https://archive.epa.gov/pesticides/reregistration/web/pdf/0234red.pdf) (182 pp.; printed page = PDF page − 21) | Identity, PC code and physical data (PDF pp. 23, 28); registered formulation types (PDF p. 24); the 1989–1992 use estimates (PDF pp. 25–26); first registration in 1975 as a 93 % technical and the statement that the technical product is not produced domestically (PDF pp. 26–27); the single 97 % manufacturing-use product (PDF p. 28); the environmental-fate paragraph identifying BTS-27271, BTS-27919 and BTS-24868 (PDF p. 54); the tolerance-expression paragraph naming BTS-27271 (PDF p. 73); the bibliography entries for the (unpublished, confidential) manufacturing-process study and for the GC determination of the four named impurities in amitraz technical (PDF pp. 115–116, 128) | US federal government work, public domain. Read as the PDF EPA publishes. The manufacturing-process study itself is unpublished and was not obtained; only the fact of its existence is used |
| [3] | US EPA, **Pesticide Product Information System**, bulk files `formula.txt` and `product.txt`, downloaded 2026-12-30 as the archives `https://www3.epa.gov/pesticides/PPISdata/formula.zip` and `.../product.zip` (the directory index itself answers 403 to a plain client, and the bare `.txt` paths answer 404, so the `.zip` names are the reproducible ones) | Every record carrying the amitraz PC code 106201: product names, registration numbers and percentage active ingredient. The join was done here — fixed-width fields, registration number at characters 1–11, PC code at 12–17, percentage at 18–24 with four implied decimals; the reading of the percentage field is corroborated by products of known strength in the same set (12.5 % Taktic EC, 50 % Mitac WP, 9 % Preventic collar, 3.33 % Apivar). The selection rule is stated here so it can be repeated | US federal government work, public domain. PPIS records registrations, **not volumes**. Registration status over time was not re-derived from this file and is not claimed |
| [4] | **40 CFR 180.287**, *Amitraz; tolerances for residues*, as served by the eCFR API for 2026-01-01 (`https://www.ecfr.gov/api/versioner/v1/full/2026-01-01/title-40.xml?part=180&section=180.287`, needs `--compressed`) | The commodities and tolerance levels in force, the residue definition, and the amendment history ending at 80 FR 72598 (20 November 2015) | US federal regulation, public domain |
| [5] | **Commission Decision 2004/141/EC** of 12 February 2004 concerning the non-inclusion of amitraz in Annex I to Council Directive 91/414/EEC and the withdrawal of authorisations for plant protection products containing this active substance, notified under C(2004) 332, OJ L 46, 17.2.2004, p. 35. Read as the authentic text served by the EU Publications Office at `http://publications.europa.eu/resource/celex/32004D0141` (content negotiation: the request needs both `Accept: text/html` and `Accept-Language: eng`, and the EUR-Lex HTML endpoint for the same CELEX number refuses a plain client) | Articles 1–3 (non-inclusion, withdrawal by 12 August 2004, essential uses until 30 June 2007, grace periods) and recital 8 (the acute reference dose finding) | EU legal text, reusable under Decision 2011/833/EU. Facts and dates restated in our own form; the Annex table of essential uses is referred to, not reproduced |
| [6] | US EPA, **2024 Chemical Data Reporting public data set**, [ZIP](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip) | The negative result only: a search of all four CSV files for `33089-61-1` and for `amitraz` returned zero rows (checked here) | US federal government work, public domain. The reason for the absence is our reading and is marked **ASSUMED** |
| [7] | [US 3,729,565 A](https://patents.google.com/patent/US3729565A/en), "Aphicidal and acaricidal compositions containing N-2,4-dimethylphenyl-N'-methylformamidine", Boots Pure Drug Company Limited, granted 24 April 1973 | Example 3 (8:42–58): charges, the 20–30 °C addition, the 65 °C/16 h hold, the 2.5 h air sparge at 60 °C, the 0–5 °C crystallisation and the melting point of the hydrochloride | Public patent document, read from the official facsimile mirrored by Google Patents. Column and line numbers were obtained here by fitting the printed gutter line markers of the page. Facts and numbers only, in our own form; no patent clearance or freedom to operate is implied or assessed |
| [8] | [US 3,864,497 A](https://patents.google.com/patent/US3864497A/en), "Acaricidal and insecticidal 1,5-diphenyl-3-methyl-1,3,5-triazapenta-1,4-dienes", Boots Pure Drug Company Limited, granted 4 February 1975 (divisional of US 3,781,355) | Example 1 (7:11–38), Example 3 (7:64–8:1), Example 6 (8:41–56), the formimidate preparation that follows it (8:57–68) and Example 7 (9:1–16): charges, solvents, catalyst, reflux and hold times, and the recrystallisation solvent. Example 10's selectivity table carries no printed line markers and no value from it is used | As [7]. US 3,781,355 and US 3,884,968 of the same family were also read; they repeat the same examples and add no yields |
| [9] | **PL 146200 B1** and **CN 107778200 B**, both named as amitraz process patents in search results | **Nothing.** Neither was read in the original here, and neither Polish nor Chinese patent text has an established open licence for this library. They are listed so the next reader knows they exist and that their reported yields (above 80 %, and 70.96 %/87.34 %) are *not* the basis of anything above | Not used for any number |
| [10] | This library: `processes/xylidines-1`, `processes/methylamines-1`, `processes/thionyl-chloride-1`, `chemicals/chemicals.yaml`, `coverage.yaml`, `lci/README.md` (the operating range of `utility-steam-ng-boiler`) and the discovery briefs named in the [choice](#choice) | The overlap check, the feed-availability statements and the steam level the library's own gas boiler serves | This library's own data and designs, CC BY 4.0 |
| [11] | The `chemicals` package, version 1.5.2 (MIT licence) | Molar masses of amitraz, 2,4-xylidine, trimethyl and triethyl orthoformate, methylamine, methanol, N-methylformamide, thionyl chloride and isopropyl alcohol, used in every *calculated* line; and the normal boiling points and Riedel-correlation enthalpies of vaporisation of methanol and isopropyl alcohol used for the steam floor (the package carries no measured enthalpy of vaporisation for either, so the correlation is named where the number is used). The molar mass of DPMF (162.23 g/mol) was computed here from its formula C₁₀H₁₄N₂, because the package does not hold that CAS number | Open-source package under the MIT licence |
| [12] | The encyclopedia cross-reference on [#1170](https://github.com/ChemE-as-Code/process-library/issues/1170) and tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174) | **Nothing but the scope of the issue.** The referenced encyclopedia article was **not** read, and no text, table, figure or value from it appears anywhere in this brief | Public issue text in this repository |

**Reuse terms for the numbers.** The two patents were read as the printed facsimiles published by the United
States Patent and Trademark Office; only facts and numbers are taken, in our own form, each with its
column:line locator. The EPA documents and data files [2, 3, 4, 6] are works of the US federal government and
are in the public domain; the joins and the counts drawn from the registration files are ours, and the rule
that produced them is stated so anyone can repeat it. The EU decision [5] is reusable under Decision
2011/833/EU. The Indian clearance filing [1] carries no open licence: its figures are restated in our own
form with page locators and extended with our own theoretical columns, and none of its tables is reproduced.
Nothing here comes from an encyclopedia, a market report or a licensed database.
