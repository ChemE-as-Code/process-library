# Benzylpenicillin (penicillin G)

[Issue #1541](https://github.com/ChemE-as-Code/process-library/issues/1541) · P3 · Unreviewed
discovery brief · [Coverage trackers #306](https://github.com/ChemE-as-Code/process-library/issues/306)
and [#174](https://github.com/ChemE-as-Code/process-library/issues/174)

Maturity and review are unassessed here. Nothing in this brief is a design decision.

## What this brief is for

The library already carries this route. `penicillin-g-1` is a **concept** design of 2000 t/a of
benzylpenicillin potassium, non-sterile bulk crystalline, with a basic-stage drawing package and
a HAZOP (source 13). So the issue's first acceptance item — select a canonical product and route
boundary — was answered when that folder was written, and this brief does not reopen it.

What the folder does **not** have is a sound source register. Its own `DESIGN.md` says so: open
item OI-1 records that part of the bibliographic record was lost, that the register is incomplete,
and that no citation in it should be reproduced before being checked (source 13, §6). This brief
is therefore a *source* brief: an independent, openly licensed evidence base for the route, the
boundary, the product grade and the fermenter basis, assembled from sources read here, with the
arithmetic shown. Two of the folder's load-bearing source claims do not survive that check, and a
third gap in its register is closed (§"What this changes for `penicillin-g-1`").

The issue's own discovery leads are three *Ullmann's* articles. They are **not readable from
here** and nothing in this brief rests on them; they are listed, with their bibliographic
details, read status and reuse limits, at sources 14 to 16, because one of them holds the
per-batch balance this brief could not find in the open record.

Every number below comes from a source whose reuse terms are stated in §Sources. Values marked
*calculated* were computed here from cited inputs, with the arithmetic printed. Atomic masses are
`chemicals` 1.5.2 `elements.periodic_table` (MIT) throughout; molar masses
(g/mol, *calculated*): benzylpenicillin 334.390, its sodium salt 356.372, its potassium salt
372.480, phenylacetic acid 136.148, glucose 180.156, CO₂ 44.010.

## Product, grade and boundary

Take the saleable product as **1,000 kg of benzylpenicillin potassium, non-sterile bulk
crystalline**, the traded intermediate that is cleaved enzymatically to 6-aminopenicillanic acid.
The sodium salt is the same process with a different precipitating cation and is not treated
separately here. Sterile bulk, aseptic finishing and the clean-room qualification a sterile grade
needs stay outside.

The grade now has a public-domain specification, which the earlier work did not record. Until the
antibiotic-certification regulations were repealed in 1998, 21 CFR § 440.80(a)(1) (1997 edition,
printed p. 525) required certified **penicillin G potassium** to have a potency of not less than
1,440 and not more than 1,680 units per milligram, a loss on drying of not more than 1.5 %, a pH
between 5.0 and 7.5 in an aqueous solution of 60 mg/mL, a penicillin G content between 80.8 and
94.3 %, and to be crystalline (source 3). Sterile penicillin G sodium was held to 1,500–1,750
units/mg at § 440.81a(a)(1). The parts are repealed, so this is a historical US specification, not
a current one; it is cited because it is the only openly publishable full specification found. The
potency convention itself is § 430.6(a)(1)(i) (printed p. 329): a *unit* of penicillin G is the
activity contained in **0.600 microgram of the penicillin G master
standard**, which is 1,666.7 units per milligram of that standard (*calculated*, 1 mg ÷ 0.600 µg).

Two cross-checks tie that convention to a salt, which the CFR itself does not do — § 430.5(a)(1)(i)
defines the master standard only as a lot of crystalline penicillin G.

- US 2,684,363 states at col. 1 that pure **sodium** benzylpenicillin has a potency of 1,667
  units/mg (source 6). On that premise (**ASSUMED**: the master standard is the sodium salt), the
  potassium salt's theoretical potency is 1,666.7 × 356.372/372.480 = **1,594.6 units/mg**
  (*calculated*), inside the CFR band.
- The same patent's Example 4 (col. 6) isolated a potassium salt that **assayed 1,595 units/mg**
  and contained 96 % benzylpenicillin. The agreement to four figures is a coincidence: a salt at
  96 % benzylpenicillin would not assay the pure value unless the balance carried comparable
  activity, so this is not a measurement of the theoretical potency.
- The CFR's penicillin G content window, 80.8–94.3 %, brackets the stoichiometric
  334.390/372.480 = **89.77 %** of the potassium salt (*calculated*), so that specification is a
  mass-fraction window about the pure salt, not an activity window.

**Boundary.** Start at purchased, unsterilised medium components (a sugar, a complex nitrogen
source, mineral salts, an oil, the phenylacetic acid precursor), purchased acid, base, extraction
solvent and crystallising reagents, and utility water, air and electricity. Include medium
make-up and sterilisation, the seed train, the aerobic fed-batch production fermenters with their
air supply and off-gas, mycelium filtration and wash, acidification, solvent extraction,
concentration, salt crystallisation, filtration, drying, and **solvent recovery with its purge**.
End at a dried bulk solid going to packing, and at the hand-over of spent broth, mother liquors,
mycelium cake and vent gas. Production of the medium components, of the solvents and of the
precursor stays outside; so do 6-APA manufacture and all formulation.

Solvent recovery and mycelium separation belong **inside** that boundary on a regulatory ground,
not only an economic one. 40 CFR § 439.12(a)(2)–(3) (subpart A, Fermentation Products) requires
that the BOD₅ base to which the BPT percent reduction is applied **exclude** the load associated
with separable mycelia and solvents, except the residues left after recovery, separate disposal or
reuse, and names physical separation of mycelia, solvent recovery from waste streams, incineration
of concentrated solvent streams and broth concentration as the practices meant (source 4). The
rule does not forbid discharging them, but a flowsheet that does gets no relief from the base it
is judged against, so recovery is the practice the rule assumes.

## The route, and what each step rests on

The route is: aerobic fed-batch culture of a high-yielding *Penicillium* strain with a
phenylacetic-acid precursor → filtration of the mycelium → acidification of the filtrate →
extraction of the free acid into an ester or ketone solvent, cold → transfer back into an aqueous
or alcoholic phase → crystallisation of the alkali salt → wash, filter, dry → solvent recovery.

The step sequence, at a named plant, is in the public-domain record. EPA 330/1-75-001 (printed
p. 26) describes Bristol Laboratories at Syracuse, New York: deep-vat fermentation vessels that
grew from 4.5 m³ (1,200 gal) to 114 m³ (30,000 gal) or larger in the late 1940s and early 1950s;
corn steep liquor, lactose, lime and mineral salts sterilised with heat or steam before
inoculation; incubation near room temperature under intense agitation and aeration for about
three days, stated there as a 73 h incubation; the growth inhibited with formaldehyde at harvest;
mycelium removed by vacuum filtration of the whole ferment liquor and then burned, buried, used as
a fertiliser or dried into animal feed; the filtered broth acidified and extracted with amyl
acetate or other solvents; the solvent separated by centrifugation and the penicillin values
transferred to an aqueous buffered solution; and the **spent broth passed through a solvent
recovery column**, neutralised with caustic and sent to the plant sewer (source 1). The report
attributes that description to accounts of the early 1950s, not to 1975 practice.

Two steps have usable numbers in US patents.

- **Extraction.** US 2,488,559 (Shell Development, 1949; source 5) reports two **plant runs**, one
  of a month on amyl acetate and one of sixteen days on methyl isobutyl ketone. Filtered broth was
  acidified with about 6 vol% aqueous sulfuric acid to pH 2 and mixed continuously with an **equal
  volume** of solvent; the dispersion was separated in a centrifuge; the settled extract was washed
  in a two-stage countercurrent extractor with one-twentieth of its volume of water, sodium
  bicarbonate entering both stages to hold pH 6.8–7.0 in the first and about 8.5 in the second; all
  of it at 0 to +5 °C; the washed solvent was then distilled under slight vacuum (col. 4). The
  results (col. 5): **the efficiency of the penicillin recovery into the sodium bicarbonate solution
  was about 91 % in both runs, and the efficiency of the distillation recovery about 98 %**. The
  patent does not say what the distillation recovers, and the sentence sits immediately after a
  table of solvent losses, so read it as the solvent-recovery figure only with that caveat. The
  solvent lost in the rejected aqueous phase — emulsion and dissolution together — averaged **4.0
  for amyl acetate and 2.0 for methyl isobutyl ketone**, which the table reports as the
  solvent's volume percentage in the discarded aqueous stream (col. 5). Its general envelope (col. 4): solvent-to-aqueous ratios usually between 1:20 and 5:1, with operation
  kept near 0 °C because the penicillin loses activity when warmer.
- **Crystallisation of the potassium salt.** US 2,684,363 (Schenley, 1954) Example 4 (col. 6):
  100 g of triethylammonium penicillin at 1,350 u/mg containing 89 % benzylpenicillin, dissolved
  in 250 mL of chloroform; 480 mL — a stated 50 % excess — of cold (5 °C) reagent made of 75 g of
  potassium acetate per litre of n-butanol containing approximately 1.5 % water; precipitate at
  once, stirred 15 minutes, filtered by suction, washed with a little n-butanol then a little
  acetone, dried in vacuo; **75.3 g of white salt assaying 1,595 u/mg and containing 96 %
  benzylpenicillin, a recovery of 95 % on a benzylpenicillin basis and 88 % on a total penicillin
  basis** (source 6). The same patent gives potassium acetate's solubility in n-butanol as about
  30 g/L anhydrous, about 104 g/L at about 2.0 vol% water and about 315 g/L at as much as 9 vol%
  water, with lower precipitation efficiency at the high water content (col. 4) — the constraint
  that sets the reagent strength.

Fed-batch control has one openly readable worked example at bench scale. US 4,164,445 (Squibb,
1979; source 7), col. 3: two 14-litre stirred fermentors each holding 10 litres, medium adjusted
to pH 6.1 before inoculation, cultured 120 h at 25 °C with aeration of **8 litres per minute** and
agitation at **700 rpm**, pH held between 5.8 and 7.1 with 10 % sodium hydroxide or 10 % sulfuric
acid; a salt feed added as required to keep the broth supernatant at **at least 300 mg NH₃-N/L and
300 mg P/L**; and a **precursor feed of 12.5 % potassium phenylacetate started at 12 h at 10 cc
per 8 hours**, with withdrawals as needed to hold the 10-litre working volume. By 119 h the
ethanol-fed culture reached **3,950 u/mL of penicillin G** against 250 u/mL in the unfed control
(col. 3–4) — 2.37 g/L on the 1,666.7 u/mg convention (*calculated*). That is a factor of about 12
below the simulated modern titre in §Scale (*calculated*, 27.3/2.37 = 11.5), and the example is
cited for the **control structure** (continuous precursor,
residual N and P held above a floor, pH band, withdrawal to hold volume), not for a titre.

A batch medium for benzylpenicillin, in g/L, is tabulated in EPA 330/1-75-001 (printed p. 21,
after Lines 1968): lactose 35, glucose 10, corn steep liquor 35, KH₂PO₄ 4, CaCO₃ 10, vegetable oil
2.5 (source 1). It is a charge composition from British practice of the 1960s, not a fed-batch
feed schedule, and the report gives no feed profile.

## Scale and the fermenter basis

Three independent open statements of industrial scale, none of them a single plant's record:

| Statement | Source |
| --- | --- |
| Deep-vat vessels grew to 114 m³ (30,000 gal) or larger by the early 1950s | EPA 330/1-75-001, printed p. 26 (source 1) |
| Fermenter vessels are between 10,000 and 50,000 gallons — 37.9 to 189.3 m³ (*calculated*) — against 500 to 5,000 gallons elsewhere in the industry; from the 1992 §114 information request | EPA pharmaceutical NESHAP basis and purpose document, §3.1.1.3, printed p. 3-15 (source 2) |
| A 100,000 litre penicillin fermentation system (the scale the IndPenSim simulator represents) | Mendeley dataset description, CC BY 4.0 (source 9) |

The **CC BY 4.0 IndPenSim batch dataset** (source 9) was downloaded and parsed here; it is 100
simulated batches at 0.2 h resolution. Rows are not in time order inside a batch, and a batch
boundary is a reset of the time column, not the "Batch ID" column; the separate statistics file's
headers say kg but hold grams. Median over the 100 batches, with the range in brackets, all
*calculated* here from that file:

| Quantity | Median [min–max] |
| --- | --- |
| Batch length | **230 h** [167–290] |
| Final penicillin concentration | **27.3 g/L** [3.2–36.2] |
| Maximum broth volume | **84.2 m³** [80.4–95.7] |
| Peak penicillin in the vessel (P·V) | **2,239 kg** [668–3,008] |
| Total penicillin per batch, harvests during the batch included | **3,142 kg** [891–4,448] |
| Agitator speed | **100 rpm**, constant in every batch |
| Temperature | 296.8 to 302.2 K across all batches |
| Sugar-feed solution fed | 17.6 m³ [12.6–22.4] |
| Oil fed | 6.05 m³ [4.60–7.43] |
| Precursor solution fed | 1.75 m³ [1.13–2.58] |

Ten of the 100 batches are flagged as faults in the statistics file. **The dataset gives feed
*volumes* only.** Its feed concentrations live in the simulator's own parameter file, which is not
openly licensed (§"What this changes"), so a kilogram of glucose per kilogram of penicillin cannot
be built from these open numbers alone, and none is claimed here. The aeration column is labelled
L/h and carries values of 60–75 for an 84 m³ vessel, which that unit cannot describe; it is not
used here. These are simulator outputs calibrated against plant records, not plant measurements.

For the oxygen-transfer, power and cooling basis the issue asks about, the only openly licensed
industrial-scale geometry found is the 54 m³ *P. chrysogenum* vessel of the TU Delft CFD work,
which is CC BY 4.0. Haringa et al. 2016, §2.2 (printed p. 654): effective volume 54 m³, height
H = 7.7 m, diameter T = 3.0 m, two Rushton turbines (8-blade bottom, 6-blade top) of diameter
D = 1.3 m at N = 1.63 s⁻¹, four baffles of width T/10, broth density 1000 kg/m³ and biomass 55 g
per kg of broth (source 10). Wei et al. 2023, §2.2.1: the same vessel aerated at a **superficial
gas velocity of 0.05 m/s** at standard conditions, single bubble size 6.4 mm, with the liquid
treated as water because the broth rheology could not be integrated (source 11). The same paper's
§2.2 gives the correlations it uses: kLa = 0.026 (P_sG/V_L)^0.4 v_G^0.5 (Van 't Riet) with
P_sU = 0.5 c π⁴ ρ N³ D⁵ at a blade-height coefficient c = 0.21, and the gassed/ungassed power ratio
of Cui et al. 1996, R = 1 − 9.9 X for X ≤ 0.055 and R = 0.48 − 0.62 X above it, with
X = Q_G N^0.25/D².

Worked through on those published inputs, step by step (every line *calculated* here):

| Step | Arithmetic | Result |
| --- | --- | ---: |
| Cross-section | π × 3.0² / 4 | 7.0686 m² |
| Gas rate | 0.05 × 7.0686 | 0.35343 m³/s = 21.21 m³/min |
| Specific aeration | 21.21 / 54 | **0.393 vvm** (STP) |
| Lumped power number | 0.5 × 0.21 × π⁴ | 10.228 |
| Ungassed power | 10.228 × 1000 × 1.63³ × 1.3⁵ | 164.5 kW = 3.05 kW/m³ |
| Flow group | 0.35343 × 1.63^0.25 / 1.3² | X = 0.2363 |
| Power ratio | 0.48 − 0.62 × 0.2363 | R = 0.3335 |
| Gassed power | 164.5 × 0.3335 | **54.8 kW = 1.02 kW/m³** |
| Gassed specific power | 54 800 / 54 | 1 016 W/m³ |
| Mass transfer | 0.026 × 1016^0.4 × 0.05^0.5 | **0.0927 s⁻¹ = 334 h⁻¹** |
| Impeller tip speed | π × 1.63 × 1.3 | 6.66 m/s |

The coefficient c = 0.21 in the paper's power form gives a lumped power number of 10.23 for this
two-impeller vessel; the form is the paper's and is not resolved per impeller here. These are
**the correlations' outputs for this geometry, not measurements**. Wei et al. acknowledge
in §3.1.4 that they had no measurements from this vessel to compare against (source 11). Treat
334 h⁻¹ as the design-basis kLa of a model, and note that the same section reports the estimate
moving substantially with stirring speed, bubble size and broth rheology — and that the rheology
used was water's.

Against this, `penicillin-g-1` runs nine fermenters at 242.5 m³ of broth, 0.6 vvm, 230 h and
32 kg/m³, with 4,104 kW of agitator power, which is **1.88 kW/m³** on its harvest volumes
(*calculated*, 4104/(9 × 242.5); the design's broth volume rises from 170 m³, so the figure over
the cycle is higher). The design's titre is 1.17 times the dataset's median and inside its range;
its 230 h matches the dataset's median exactly, which is unsurprising, since the folder says it
was calibrated to the same simulator. Its specific power is 1.8 times the 1.02 kW/m³ this brief
derives for the 54 m³ vessel, and its 0.6 vvm is 1.5 times the 0.393 vvm derived there. Whether
those margins are right is **OPEN**: no open source read here gives a measured kLa, oxygen uptake
rate, agitator power draw or cooling duty for any industrial penicillin fermenter.

## An independent inventory per tonne of product

One openly licensed foreground inventory for penicillin G manufacture was found: Olsen et al.
2026, *Sustainable Chemistry and Pharmacy* 50, 102346, CC BY 4.0, supplementary **Table 5**,
"Life Cycle Inventory: manufacturing of raw penicillium G", per 1 kg of product (source 12). Its
inputs are acetone 0.22 kg, ammonium sulfate 0.32 kg, butyl acetate 0.18 kg, electricity
21.98 kWh, glucose 5.18 kg, heat from steam 6.72 MJ, liquid oxygen 4.02 kg, pharmamedia 1.30 kg,
phenylacetic acid 17.86 g, sodium acetate 0.26 kg, sodium hydroxide (50 % solution basis) 0.11 kg,
sulfuric acid 10.00 g and deionised water 19.10 kg, with a self-loop of 39.50 g of its own product
and a credit of 1.07 kg of biowaste. Its released flows are acetic acid 0.17 kg, acetone 0.22 kg,
butyl acetate 0.18 kg, carbon dioxide (listed as fossil) 6.58 kg, glucose 60 g, phenylacetic acid
10 g, sodium hydroxide 0.11 kg and sulfuric acid 10 g. Its medium sub-inventory (Table 2, per kg
of pharmamedia) is calcium carbonate 10 g, cottonseed meal 30 g, refined soybean oil 3.2 mL, whey
30 g and deionised water 927 g. The paper's §2.2 (printed pp. 4–5) states the envelope: continuous
sterilisation at 140 °C; a biomass phase of 50 h then a production phase of 106 h, both at 32 °C
with glucose fed continuously; rotary vacuum filtration with a water wash; sulfuric acid to about
pH 3; butyl acetate extraction; centrifugation; crystallisation in sodium acetate, acetone and
water over 12 h; wash, centrifuge and fluidised-bed air drying; liquors neutralised with sodium
hydroxide to industrial wastewater. The main text states 22 kWh and 3.3 kg of steam per kilogram,
both from Table 3.5 of Harding (2008), which the authors treat as valid for penicillin G and
penicillin V alike; 3.3 kg of steam against 6.72 MJ implies about 2.0 MJ/kg of steam, which is the
right order for low-pressure steam.

Set beside `penicillin-g-1`'s per-kilogram figures (source 13):

| Per kg of product | `penicillin-g-1` (K salt, 99.5 wt%) | Olsen et al., CC BY (raw penicillin G) |
| --- | ---: | ---: |
| Glucose | 5.83 kg | 5.18 kg |
| Oil | 2.08 kg soybean oil | 3.2 mL per kg of pharmamedia, i.e. ~4 g |
| Phenylacetic acid | 0.50 kg | 17.86 g |
| Electricity | 34.7 kWh | 21.98 kWh |
| Steam | 7.3 kWh = 26.3 MJ (*calculated*) | 6.72 MJ |
| Process water | 24.9 kg | 19.10 kg deionised |
| Butyl acetate | 0.161 kg make-up (*calculated*, 40/248) | 0.18 kg, all of it released |
| Second solvent | 0.048 kg methanol make-up (*calculated*, 12/248) | 0.22 kg acetone, all of it released |
| Oxygen | 344 kg of process air | 4.02 kg of liquid oxygen |

Glucose and butyl acetate agree to about 11 % of the design's figure, and water to 23 %
(*calculated*) — a real if weak corroboration, because the two were built from different sources
at different times. Electricity differs by a factor of 1.58 and steam by 3.9 (*calculated*), and
neither brief nor folder has a measured plant figure to settle them. Three features of the
published inventory need flagging before anyone reuses it:

- **The precursor line is below stoichiometry.** One kilogram of benzylpenicillin potassium needs
  at least 136.148/372.480 = **0.3655 kg of phenylacetic acid** (*calculated*); on the free acid
  it is 0.4072 kg and on the sodium salt 0.3820 kg. The inventory's 17.86 g/kg is **4.9 % of that
  floor** (*calculated*) and the same paper's §2.2 text says 0.1 kg/kg, which is 27.4 %
  (*calculated*). The two disagree with each other and both fall short of the carbon the molecule
  contains, whichever salt the unnamed "raw penicillium G" is. The precursor demand of this process
  is therefore **OPEN** in the open literature. `penicillin-g-1`'s 0.50 kg/kg, by contrast, is what
  its own chain of assumptions gives: 0.3655 / 0.995 purity / 0.85 incorporation / 0.87 overall
  recovery = **0.4968 kg/kg** (*calculated*), so that line is internally consistent — but the 85 %
  incorporation is its own ASSUMED value (its L-5), not a measurement, and this brief found none.
- **No solvent recovery is modelled.** The released flows carry 100 % of the acetone and 100 % of
  the butyl acetate to the environment, and the solvent input equals the released amount to the
  digit. That is a modelling choice; as §Boundary notes, 40 CFR § 439 is written around the
  expectation that solvents are recovered, so the inventory's solvent line is a purchase figure
  for a plant without recovery, not a make-up figure.
- **The carbon dioxide is listed as fossil.** Full oxidation of 5.18 kg of glucose would give
  5.18 × 6 × 44.010/180.156 = **7.59 kg of CO₂** (*calculated*), so the 6.58 kg listed is 86.7 %
  of complete combustion (*calculated*) — internally consistent with carbon leaving in product and
  biomass, and a useful check that the inventory's own numbers hang together. But the carbon
  entered as glucose and pharmamedia, so the emission is biogenic by origin; a user of this
  inventory has to decide that, and the entry's label does not.

A further caution for any reuse: the paper's characterised results are computed on ecoinvent,
which this library may not reproduce. Only the foreground inventory above, which is the authors'
own and published under CC BY, is used here.

## Wastes and the effluent boundary

Spent broth, not the fermentation itself, is the load. EPA 330/1-75-001 (printed p. 47) reports,
for Bristol Laboratories at Syracuse: spent penicillin broth with a **BOD of 4,000 to
13,000 mg/L** depending on the food left at the end of fermentation and on in-plant control and
recovery of solvents and mycelia; individual contaminated batches as high as 30,000 mg/L BOD and
20,000 mg/L TSS; and, at the municipal works, **35,000 mg/L of BOD and TSS recorded in the
pharmaceutical plant's penicillin sewer before the plant started mycelium recovery and solvent
stripping, later reduced to 5,000 and 3,000 mg/L** (source 1). That before-and-after pair is the
clearest open evidence of what the two in-boundary recovery steps are worth at the fence.

The present limits are 40 CFR § 439 subpart A (source 4). BPT (§ 439.12) is a percent reduction —
not less than 90 % of the long-term average daily raw BOD₅ load, times a variability factor of
3.0 — on a base that excludes separable mycelia and solvents. BAT (§ 439.14) and NSPS (§ 439.15)
add concentration limits, in mg/L as maximum daily and maximum monthly average, that bear directly
on the solvents of this route: **n-butyl acetate 1.3 / 0.5, n-amyl acetate 1.3 / 0.5,
4-methyl-2-pentanone 0.5 / 0.2, acetone 0.5 / 0.2, methanol 10.0 / 4.1, isopropanol 3.9 / 1.6 and
ammonia as N 84.1 / 29.4**; NSPS adds BOD₅ 267 / 111, TSS 472 / 166 and COD 1675 / 856. Whether a
given design meets them is **not assessed** here: no wastewater composition for this route was
read from an open source, and the EPA 1975 figures are concentrations in a raw stream, not after
treatment.

Air emissions from fermentation are dominated by solvent. EPA's NESHAP basis and purpose document,
Table 3-2 (printed pp. 3-9/3-10), summarises 20 reported fermentation processes over 3,954
operating days a year with uncontrolled hazardous air pollutant emissions of 8,387,329 lb/yr
against baseline emissions of 1,608,065 lb/yr, an average 81 % reduction, an average of 407 lb per
batch, and an **average of 43.19 lb of HAP per lb of product** — by far the highest of the four
manufacturing categories (chemical synthesis 0.23, extraction 13.75, formulation 0.44)
(source 2). Three caveats are printed with the table: the ratio was calculated only with non-zero
data points, the table is based on a subset of data points, and it does not say whether the ratio
is on the uncontrolled or on the baseline basis. The same section (printed p. 3-18) names methanol
and methyl isobutyl ketone as the commonest hazardous solvents in fermentation. The figure covers
every fermentation product reported, not penicillin alone, so it is an order-of-magnitude bound on
the solvent duty of this kind of plant and nothing finer.

The mycelium's fate is open in the sources read: EPA 330/1-75-001 (printed p. 26) lists burning,
burial, use as a fertiliser, and drying and mixing with animal feed, without a split between them.

## What this changes for `penicillin-g-1`

Three points in the folder's register were checked against the sources themselves. All three are
the kind of defect OI-1 exists to clear, and none of them changes a number in the design.

1. **IndPenSim is not BSD-licensed.** `DESIGN.md` SRC-1 describes the simulator's released code as
   carrying a BSD licence and takes three yield parameters out of its `Parameter_list.m`. The
   distributed archive `IndPenSim_V2.01.zip` was downloaded here: it contains 23 entries, **no
   licence file of any kind**, and nine of its fourteen `.m` files — including `Parameter_list.m`
   and `indpensim_ode.m` — carry the header "All rights reserved. Copyright (c) Newcastle
   University, University of Manchester and Perceptive Engineering" (source 8). What **is** openly
   licensed is the separate **batch dataset on Mendeley Data, CC BY 4.0** (source 9), which carries
   no parameters. So the parameter values the design took from the code are not ours to reuse, and
   the yield constants of the design's D-006 need a replacement source or an ASSUMED label.
2. **The penicillin V thesis's licence is not established.** SRC-10 is described as open access.
   A research pass for this brief reports that the repository record for Harding's 2008 UCT thesis
   carries no rights statement at all, that the hosting site's end-user terms grant personal
   non-commercial use only, and that the thesis itself states no licence. That check was not
   repeated here, so read it as *licence unestablished* rather than as proof; either way it is not
   a basis for reusing the thesis's numbers, and SRC-10 should be qualitative only. The
   22 kWh and 3.3 kg of steam per kilogram that the thesis's Table 3.5 holds are, however, restated
   in the CC BY paper above (source 12, printed p. 6), which is a citable route to the same two
   figures.
3. **The product specification now has a source.** SRC-14 and SRC-15 are "pharmacopoeial
   monographs … the specific pharmacopoeias and editions were not recorded". 21 CFR § 440.80(a)(1)
   (1997) supplies the whole specification in the public domain, including the 1.5 % loss on drying
   the folder recorded without its source (source 3). Neither the WHO International Pharmacopoeia
   nor Ph. Eur. was consulted here; a research pass for this brief reports that both state content
   as a percentage of the salt rather than in units and that neither carries open publication
   terms, so the repealed CFR is the better citation for a library that must publish its sources.

The folder's SRC-6 collision — one label carrying both a kLa correlation and a benzylpenicillin
stability measurement — is **not resolved here**. The CC BY 54 m³ papers above (sources 10, 11) are
a sound replacement for the kLa half, with the arithmetic in §Scale. The stability half, the
95.8 % remaining after 60 min at 277 K against 71.4 % at 285 K that justifies chilling the
extraction, was not found in any open source read for this brief; it remains **OPEN**, and
US 2,488,559's advice to keep the extraction near 0 °C to limit loss of activity (col. 4) and its
plant runs at 0 to +5 °C support the design choice without supplying the number.

## What is still open

- **No measured industrial fermenter performance.** kLa, oxygen uptake rate, agitator power draw,
  cooling duty and broth rheology at scale are all **OPEN**; the openly licensed record carries
  correlations and simulator outputs, and in one case says explicitly that no experimental data
  exists for the vessel it models (source 11, §3.1.4).
- **No closed mass balance from one source.** Fermentation titre, filtration loss, extraction
  recovery and crystallisation yield come from four different decades and four different sources;
  chaining 91 % (source 5) and 95 % (source 6) with an unsourced filtration and drying loss would
  be an assembled figure, not a plant yield, and is not done here.
- **Precursor demand**, as above.
- **Mycelium split** between fuel, landfill, fertiliser and feed, and the cake's moisture.
- **Sterilisation**: no open source read gives a holding time or a Del factor at vessel scale.
- **Hazards and inventories are not assessed.** Nothing here establishes a threshold quantity under
  40 CFR 68.130 or 29 CFR 1910.119 for the solvent inventories this route holds; that needs an
  inventory estimate, which no source read here provides.
- **Two encyclopedia reads are outstanding**, both named in the issue and neither available here:
  the per-batch raw-material, product and energy balance of the Antibiotics chapter (source 14,
  §1.4.2, Table 1) and the potassium-salt extraction flow sheet of the Bioseparation chapter
  (source 16, Figure 2). They would check the inventory of §An independent inventory per tonne
  of product and the extractor sizing respectively. Whoever reads them must restate what they
  find in their own words with the citation: none of it may be copied into this library.

**Next bounded deliverable.** Not a new process folder — the route is covered. The useful next
step is a source-register repair in `penicillin-g-1` closing OI-1 against this brief: replace
SRC-1's licence claim and its parameters, retire SRC-10 to qualitative, point SRC-14/15 at
21 CFR § 440.80, split SRC-6 into the CC BY mass-transfer source and an open item for the stability
number, and add the CC BY inventory of source 12 as an independent per-tonne cross-check. That is
a documentation change in a process folder and belongs to its own issue.

## Sources and reuse

1. **EPA 330/1-75-001**, *Waste Treatment and Disposal Methods for the Pharmaceutical Industry*,
   US EPA Office of Enforcement, National Field Investigations Center–Denver, February 1975.
   `https://nepis.epa.gov/Exe/ZyPDF.cgi/9101OJJ3.PDF?Dockey=9101OJJ3.PDF`. Pages read as rendered
   images (the scan has no text layer): printed p. 21 = PDF p. 26 (benzylpenicillin medium table);
   printed p. 26 = PDF p. 31 (Bristol Laboratories route description); printed p. 47 = PDF p. 52
   (spent-broth BOD and the Syracuse sewer record). US Government work, public domain. The
   PDF-to-printed page offset drifts through the scan; each page cited was rendered and read.
2. **EPA**, *Pharmaceutical Production NESHAP — Basis and Purpose Document*, January 1997.
   `https://www.epa.gov/sites/default/files/2015-06/documents/pharmabid.pdf` (needs a browser
   user-agent). §3.1.1.3, printed p. 3-15 = PDF p. 22 (fermenter vessel sizes); Table 3-2, printed
   pp. 3-9/3-10 = PDF pp. 16/17, with its two printed footnotes. US Government work, public domain.
3. **21 CFR parts 430 and 440, 1997 edition** (the antibiotic-certification regulations, repealed
   by 63 FR 26066 in 1998). `https://www.govinfo.gov/content/pkg/CFR-1997-title21-vol5/pdf/CFR-1997-title21-vol5-part430.pdf`
   and `…-part440.pdf`. § 430.6(a)(1)(i) and § 430.5(a)(1)(i), printed p. 329; § 440.80(a)(1),
   printed p. 525; § 440.81a(a)(1). US Government work, public domain.
4. **40 CFR part 439 subpart A**, current text, via the eCFR API
   (`https://www.ecfr.gov/api/versioner/v1/full/2026-01-01/title-40.xml?part=439&subpart=A`, which
   answers only with `curl --compressed`). §§ 439.12, 439.14, 439.15. US Government work, public
   domain.
5. **US 2,488,559**, "Penicillin extraction process", Mott Souders Jr., Shell Development Company,
   patented 22 November 1949. `https://patentimages.storage.googleapis.com/pdfs/US2488559.pdf`.
   Col. 4 (the Example's conditions) and col. 5 (the solvent-loss table and the two recovery
   efficiencies), read from the PDF's text layer and confirmed against the rendered page image.
6. **US 2,684,363**, "Production of alkali salts of penicillin", Wachtel, Croley & Murtaugh,
   Schenley Industries, patented 20 July 1954.
   `https://patentimages.storage.googleapis.com/pdfs/US2684363.pdf`. Col. 1 (the 1,667 units/mg
   statement), col. 4 (potassium acetate solubility in n-butanol) and col. 6 (Example 4).
7. **US 4,164,445**, "Ethanol as the major source of carbon and energy in penicillin production",
   Sheehan, Baymiller & Eltz, E. R. Squibb & Sons, issued 14 August 1979.
   `https://patentimages.storage.googleapis.com/pdfs/US4164445.pdf`. Col. 3 and col. 4 (Example 1).
   Sources 5–7 are US patent disclosures, used for individual facts and independent calculations
   only; no licence to reproduce their text or drawings is assumed.
8. **IndPenSim V2.01 distribution**, `http://www.industrialpenicillinsimulation.com/IndPenSim_V2.01.zip`,
   downloaded and its file list and headers inspected here. **All rights reserved** per the header
   of nine of its fourteen `.m` files; no licence file. Cited only for the fact of its licence; no
   value is taken from it.
9. **IndPenSim 100-batch dataset**, Mendeley Data, doi:10.17632/pdnjz7zz5x.2, **CC BY 4.0**
   (verified in the DataCite record's `rightsList`), `https://data.mendeley.com/datasets/pdnjz7zz5x/2`.
   The 100,000-litre statement is the dataset's own description. The medians in §Scale were
   computed here from `100_Batches_IndPenSim_V3.csv` and `100_Batches_IndPenSim_Statistics.csv`.
10. **Haringa, C. et al.** (2016), "Euler-Lagrange computational fluid dynamics for (bio)reactor
    scale down: an analysis of organism lifelines", *Engineering in Life Sciences* **16**(7),
    652–663, doi:10.1002/elsc.201600061, **CC BY** (licence statement on the article's first page).
    Read from the TU Delft repository copy. §2.2, printed p. 654 (vessel geometry); printed p. 653
    (the 150 m³ vessel's dissolved-oxygen observation).
11. **Wei, Haringa, Portela & Noorman** (2023), *Chemical Engineering Science* **276**, 118770,
    doi:10.1016/j.ces.2023.118770, **CC BY** (statement on the article's first page). Read from the
    TU Delft repository copy. §2.2.1 (aeration and bubble size), §2.2 equations (7)–(9) (the kLa,
    power and gassing-ratio correlations), §3.1.4 (the absence of experimental data).
12. **Olsen, R. W. F. et al.** (2026), "The greener prescription: Life cycle environmental impact
    of oral and IV penicillin treatments", *Sustainable Chemistry and Pharmacy* **50**, 102346,
    doi:10.1016/j.scp.2026.102346, **CC BY 4.0** (statement on the article's first page). Article
    read from the author copy at
    `https://web.archive.org/web/20261205055702id_/https://findresearcher.sdu.dk/ws/files/306923762/thegreenerprescription.pdf`;
    supplementary information from `https://ars.els-cdn.com/content/image/1-s2.0-S2352554126000380-mmc1.pdf`.
    SI Table 5 (p. 6 of the SI) and SI Table 2; main text §2.2, printed pp. 4–5, and the energy
    sentence on printed p. 6. Only the foreground inventory is used; the paper's characterised
    results rest on ecoinvent and are not reproduced.
13. **Library design material**: `processes/penicillin-g-1/README.md` and `DESIGN.md` (§1, §5, §6,
    §7) of this repository, CC BY 4.0. Its own warning applies: the source register there is under
    repair and its citations should be checked before reuse.

### Encyclopedia leads: read in the issue, not read here, nothing reusable

Issue #1541 and its two cross-reference comments name three *Ullmann's Encyclopedia of Industrial
Chemistry* articles as the discovery lead for this topic. They are listed here for completeness
and as reading for whoever takes the next step. **None of them was read for this brief** — the
encyclopedia is behind a subscription and no access was available in this session — so **no
statement, number or section summary anywhere above rests on them**, and nothing is reproduced
from them. Their reuse limit is absolute for this repository: all three are © Wiley-VCH, all
rights reserved, and the root `CLAUDE.md` forbids copying encyclopedia text, tables, figures or
values into the library at all. The two Crossref licence records that exist point only at Wiley's
text-and-data-mining licence, which is not an open content licence. The section maps quoted in the
issue are the issue author's own reading, not mine; bibliographic details below are from the
Crossref record for each DOI, checked here.

14. **Öppinger, H.; Hoffmann, H.; Sukatsch, D.** (updated by Staff), "Antibiotics, Production"
    (the issue titles it "Antibiotics, 2. Production"), *Ullmann's Encyclopedia of Industrial
    Chemistry*, Wiley-VCH, published online 25 July 2016, pp. 1–14,
    doi:10.1002/14356007.o02_o08.pub2 (edition `pub2`, ISBN 9783527306732). The issue records the
    sections that matter: the seed train and production fermenter with medium sterilisation and
    air filtration (§1.4), fed-batch control with precursor, sugar, ammonia, antifoam and pH
    (§1.3), a raw-material, product and energy balance for the **sodium** salt with its utility
    demand (§1.4.2, Table 1), mycelium and spent-broth disposal and reuse (§1.4.2, Table 2),
    filtration, solvent extraction and salt precipitation (§2.1), and sterile bulk finishing
    (§2.2). Status: **read by the issue author, not read here.** Its §1.4.2 Table 1 is the one
    independent per-batch raw-material and utility balance anyone has pointed at for this product,
    and it would be the natural check on §An independent inventory per tonne of product — but it
    cannot be reproduced here, and anyone who reads it must restate what they learn in their own
    words with the citation, never copy it.
15. **Zlokarnik, M.**, "Stirring", *Ullmann's Encyclopedia of Industrial Chemistry*, Wiley-VCH,
    published online 15 January 2003, doi:10.1002/14356007.b02_25 (original edition, ISBN
    9783527303854 / 9783527306732). The Crossref record carries no page range; the issue gives
    40 pp. and its section references fall between printed pp. 438 and 468 — gas–liquid dispersion
    in stirred tanks (§6), gassed stirrer power (§6.3), the flooding limit (§6.4), heat removal
    against the stirrer's own heat input (§3.4) and shear damage to mycelial morphology (§1.4).
    Status: **read by the issue author, not read here.** It covers the same ground as the
    correlations used in §Scale and the fermenter basis, which were taken instead from the CC BY
    papers at sources 10 and 11 precisely so that the arithmetic could be published.
16. **Shaeiwitz, J. A.; Henry, J. D.; Ghosh, R.**, "Bioseparation", *Ullmann's Encyclopedia of
    Industrial Chemistry*, Wiley-VCH, published online 15 April 2012,
    doi:10.1002/14356007.b03_11.pub2 (edition `pub2`, ISBN 9783527303854 / 9783527306732; the
    issue gives 22 pp.; the Crossref record carries no page range). The issue points at one item:
    Figure 2, an extraction flow sheet for the **potassium** salt with a stated batch basis,
    product mass and centrifugal-extractor throughput in its footnote, and a quaternary-ammonium
    emulsion breaker. Status: **read by the issue author, not read here.** It is the obvious
    independent cross-check on the extraction and extractor sizing that §What is still open
    records as missing, and the same no-copying limit applies.

Harding, K. G. (2008), PhD thesis, University of Cape Town, and the IndPenSim journal papers
(doi:10.1016/j.jbiotec.2014.10.029 and doi:10.1016/j.compchemeng.2019.05.037, the latter
CC BY-NC-ND) were examined for their licences and **no value is taken from any of them**. No
encyclopedia text, table, figure or value is reproduced anywhere in this brief.
