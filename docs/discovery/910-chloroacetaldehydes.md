# Chloroacetaldehydes: 45 wt% aqueous monochloroacetaldehyde from vinyl acetate

[Issue #910](https://github.com/ChemE-as-Code/process-library/issues/910) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Proposed brief, unreviewed.** Calculation maturity is **not assessed**, no review has taken place
and no process ID is selected or reserved. This is a discovery brief, not a design: it proposes a
product, a route and a boundary, and lists what is still missing.

**Recommendation: take the 45 wt% aqueous solution of monochloroacetaldehyde, made by chlorinating
vinyl acetate in water and hydrolysing the chlorinated ester, as the reference case.** It is the
member of the family whose current traded grade, named route and library feeds are all sourced.
**The selection is not based on the better scale evidence**: for the selected route the only scale
statement is a supplier's own product page (1), whereas the chloral and DCA routes have patent
descriptions of operating plants with stated equipment sizes and feed rates (13), (14). Chloral
(trichloroacetaldehyde) is the plausible second case and has both the larger published volume (2)
and that plant-level route data, but its largest historical use (DDT) is gone (2); for
dichloroacetaldehyde no current producer or traded grade could be sourced, only historical grades
and a 1977 US volume estimate (19).

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice
without a source, **OPEN** a gap, *calculated* a value derived in this brief. t is a metric tonne,
MCA monochloroacetaldehyde (CAS 107-20-0), DCA dichloroacetaldehyde (CAS 79-02-7) and chloral
trichloroacetaldehyde (CAS 75-87-6).

## Which of the three chloroacetaldehydes

Two different kinds of evidence are kept apart in this brief and in the tables below:

- **Supplier evidence** — a company's own product or corporate page: it shows that a grade is
  offered for sale and what the company says about its own scale. It is self-reported, undated in
  the sense that it carries no reporting period, and it does **not** show which route the company
  runs unless the page says so.
- **Verified route deployment** — a source outside the seller that describes a specific route
  running at a stated scale: a patent that gives equipment sizes and feed rates for a plant, a
  regulatory filing, or a government volume return. This is what a design basis needs.

| Candidate | Saleable form found | Supplier evidence | Verified route deployment | Decision |
| --- | --- | --- | --- | --- |
| **Monochloroacetaldehyde** | 45 wt% aqueous solution, drummed (230 kg net), CAS 107-20-0 (1) | Wacker Chemie's product page: on sale today; the company describes itself as among the largest producers worldwide, states a scale of more than 500 t, says the product is made in campaigns and says it is backward integrated to vinyl acetate and chlorine (1). All of this is the seller's own statement; the page gives no period for the 500 t and names no plant | **None for the vinyl acetate route.** No patent example, filing or government volume for it was found: **OPEN**. The same company's acetal patent (6) is by an inventor at Burghausen and claims an improved process for making the dimethyl acetal from vinyl acetate and chlorine on an industrial scale, so the feed pair is in that company's hands, but it is evidence about the acetal, not about MCA, and it gives bench quantities only. For the competing vinyl chloride route a 2020 Chinese application describes continuous operation of a two-tower plant, but only at the gram-per-minute rates of its own trials (17) | **Selected** |
| Chloral (trichloroacetaldehyde) | Technical grade, 94–99 wt%, water the main impurity (2); a current supplier's grade is ≥99.0 wt% assay with ≤0.30 wt% DCA and ≤0.02 wt% water (18) | Chloritech Industries (Vadodara, India) states a capacity of 6,000 t/a of chloral and publishes that specification; the pages name no route (18) | **Yes, for both chloral routes.** Ethanol chlorination: US 2,478,741 describes the process as run in a plant of about 90,600 lb of chloral per month, 41.1 t/month (*calculated*), with three chlorinators of 1,400/1,400/2,140 gal and an 800 gal acidulator (13, col. 6:38–53). Acetaldehyde chlorination: US 3,499,935 Example 1 runs three parallel chlorinators on 4,878 lb/h of chlorine and 1,115 lb/h of acetaldehyde (14, col. 7:16–30). US CDR volumes: 1,445,159 lb in 2023, about 656 t (*calculated* at 453.592 g/lb), and 1.5–2.0 million lb in 2020–2022 (2) | **Second case**, not selected |
| Dichloroacetaldehyde | No current grade found. Historically a solid hydrate of at least 82% anhydrous product and an aqueous solution of at least 65% (19) | **None found.** No current producer page, price list or distributor grade was found: **OPEN** | **Yes, historically.** DCA was made as the feed for the DDT analogue DDD, by two-stage chlorination of acetaldehyde or paraldehyde at 75–80 °C, with a typical crude of 84.5% DCA, 13.2% MCA, 2.0% chloral and 0.3% other chlorinated impurities (15, col. 1:15–32 and 1:60–67). US 3,499,935's plant-scale example (14, col. 7:16–40) makes DCA and chloral together. A 1977 US volume of 10–50 million lb is reported through an EPA review (19). The two routes named in the scope notes of #910 are evidenced differently: hypochlorination of 1,2-dichloroethylene has its own patent with a worked example and a third party's statement that it was once the commercial method (22), (16, col. 1:16–22), while for chlorination of ethanol only the stopping point inside a chloral run is sourced (23), with no DCA product, yield or plant: **OPEN**. Whether any DCA route survives today is **OPEN**: a 1995 Kureha patent states that producing DCA by chlorinating acetaldehyde was not being practised, because the chlorinated aldehydes cannot be separated efficiently, and that the dichloroethylene route had been dropped for want of feed (16, col. 1:16–34) | Not selected |
| Anhydrous monochloroacetaldehyde | Not found as a traded grade | None found | Described only as made by azeotropic drying of the hemihydrate or by depolymerising its polymer at 145 °C with an acid catalyst (3); no scale given: **OPEN** | Not selected: a specialty step, no market evidence |

**Why MCA and not chloral.** This is a choice about the product and the library, not about the
weight of evidence. Chloral has the larger published volume (2), a named current capacity (18) and
plant-level route descriptions in the patent literature (13), (14); its demand dropped with the DDT
bans and its remaining merchant uses are trichloroacetic acid, chloral hydrate and insecticides (2).
MCA was chosen because it has a traded grade on sale today, with a stated strength and packaging
(1), a named route whose chemistry is described step by step (3), and both feeds already in the
library (`vinyl-acetate-1`,
`chlor-alkali-1`). **The cost of that choice is that the selected route has no verified deployment
evidence at all**, so its yield, conditions and plant size are assumptions in this brief; the chloral
case would start from better-sourced numbers. The chloral route data is older (1949 and 1970 US
patents) and would need checking against present-day practice.

**It is a product, not only an intermediate.** The supplier sells it as a building block for
heterocycles (thiazoles, thiophenes, thiadiazoles, furans, triazines), for the amino acids cysteine
and serine, for pharmaceuticals such as sulfathiazole and for the pesticides fenfuram and thidiazuron
(1). Independently, it is listed as the raw material for 2-aminothiazole and as a bark-removal aid
(3). The underlying encyclopedia entry cited by that record also names statine intermediates,
2,5-dihydroxy-1,4-dithiane, dyestuffs and the dialkyl acetals used for agrochemicals and fragrances
(3). No open source gives the split of consumption between these uses: **OPEN**.

## The paper linked in the issue is not production evidence

Issue #910 links Shen and others, *Formation of chloroacetamides and chloroacetonitriles from
chloroacetaldehydes and monochloramine reactions in drinking water*, J. Hazard. Mater. 497 (2025)
139731 (4). That is drinking-water disinfection chemistry: chloroacetaldehydes there are
disinfection by-products in treated water, formed and transformed in a distribution system, not a
manufactured product. **It says nothing about a production route, a plant or a scale, and it is not
used as such here.** Only the title and bibliographic record were read (4); the full text was not.

## Routes and demonstrated scale

Each route gets its own line of demonstrated-scale evidence, or **OPEN** where none was found.
"Demonstrated scale" here means a source that names equipment sizes, feed rates or a capacity for
that specific route; a seller's statement about its own output is listed as supplier evidence in
the [table above](#which-of-the-three-chloroacetaldehydes), not here.

| Route | Net chemistry | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **MCA: chlorine and vinyl acetate in water, then hydrolysis of the 1,2-dichloroethyl acetate intermediate** | C4H6O2 + Cl2 + H2O → ClCH2CHO + CH3COOH + HCl | **OPEN.** No equipment size, feed rate or capacity for this route was found in any source outside the seller. The chemistry is described only qualitatively: concentrated aqueous solutions in nearly quantitative yield, the ester intermediate hydrolysed at raised temperature, the solution purified by distillation (3). The supplier statement of more than 500 t and of backward integration (1) is self-reported and carries no period | **Selected** |
| MCA: chlorine and vinyl chloride fed to water | C2H3Cl + Cl2 + H2O → ClCH2CHO + 2 HCl | **Laboratory/trial scale only.** CN 112778113 A describes continuous operation of two packed towers at ambient pressure and 15–25 °C, with chlorine first absorbed in water to hypochlorous acid and vinyl chloride contacted with that liquor in the second tower, product liquor partly drawn off and partly recycled; its stated flows are 0.41–0.45 g/min of chlorine, 0.39–0.42 g/min of vinyl chloride and about 3.5 g/min of make-up water, with recycle 45–46 times the draw-off (17, description §[0066]–[0078]). It claims above 10 wt% MCA and above 95% selectivity (17, abstract and §[0112]). No plant or capacity: **OPEN**. The older encyclopedia description of chlorine and vinyl chloride fed together at about 20 °C puts the ceiling at about 5 wt% before 1,1,2-trichloroethane grows (3) | Not selected, see below |
| MCA: chlorination of aqueous acetaldehyde with catalyst and temperature control to stop at the mono stage | CH3CHO + Cl2 → ClCH2CHO + HCl | **None: OPEN.** The only lead is CN 102108045 A, whose text could still not be read (5). Against it, the plant-scale acetaldehyde chlorinations that were read make DCA and chloral, not MCA, and treat MCA as the impurity to be suppressed (15, col. 1:60–73), (14, col. 7:16–40) | Variant, not selected |
| MCA: chlorination of dry acetaldehyde or paraldehyde | as above | Not a production route for the mono compound: described as giving only a low yield of MCA (3) | Rejected |
| MCA acetals: chlorination of vinyl acetate in an alcohol | C4H6O2 + Cl2 + 2 CH3OH → ClCH2CH(OCH3)2 + CH3COOH + HCl; with the excess methanol present the acid is esterified, so the form actually reported is C4H6O2 + Cl2 + 3 CH3OH → ClCH2CH(OCH3)2 + CH3COOCH3 + HCl + H2O (both balanced here) | **Bench scale, with yields.** US 4,440,959 (Wacker-Chemie, Burghausen) feeds 2.0 mol of vinyl acetate and 2.0 mol of chlorine simultaneously over one hour into 324 ml of methanol at 0–2 °C, distils off the low boilers, neutralises with 34 g of calcium oxide at 40–50 °C and fractionates the organic layer to 223.1 g of the dimethyl acetal, 89.5% of theory, or 92.1% with a methyl acetate extraction of the lower layer (6, col. 3:20–44). The patent states that 4–6 mol of methanol are used per mol of vinyl acetate, that 0–10 °C is preferred, and that hydrogen chloride and about 50–80 wt% of the methyl acetate by-product leave with the low boilers (6, col. 2:24–46). No plant: **OPEN** | Different product (the acetal). Out of scope here |
| MCA: pyrolysis of chloroethylene carbonate with quaternary ammonium salts | — | **None: OPEN.** Described as high yield, no conditions, equipment or scale given (3) | Not selected |
| MCA: by-product of the Wacker route to acetaldehyde and of ethylene oxychlorination | — | Real but tied to another plant's output; see [library links](#links-to-the-library) | Not a supply route |
| **DCA: two-stage chlorination of acetaldehyde or paraldehyde** | CH3CHO + 2 Cl2 → CHCl2CHO + 2 HCl | **Plant scale, historical.** Stoichiometric chlorine and paraldehyde in a first reactor at about 75–80 °C, the partly chlorinated product finished with excess chlorine in a second vessel; typical crude 84.5% DCA, 13.2% MCA, 2.0% chloral, 0.3% other chlorinated impurities, the product being the feed for the DDT analogue DDD (15, col. 1:15–32 and 1:60–67). The same chemistry at plant rates, with antimony trichloride and a three-column separation, is in (14, col. 7:16–40). Whether it still runs anywhere is **OPEN** (16, col. 1:25–34) | Not selected (no current product) |
| **DCA: hypochlorination of 1,2-dichloroethylene** (chlorine and water on the dichloroethylene; the scope notes of #910 name it) | ClCH=CHCl + Cl2 + H2O → CHCl2CHO + 2 HCl, the product being the hydrate in aqueous solution | **Bench scale, with a yield and a by-product split; plant OPEN.** The route's own patent is DE 23 06 335 A1, Consortium für elektrochemische Industrie GmbH, Munich, filed 9 February 1973, published 14 August 1974 (22); one of its two named inventors, W. Deinhammer, is also the inventor of the Wacker-Chemie acetal patent cited above (6), so this route and the selected one were worked on in the same house. Its single example stirs 30 L of water in a darkened 50 L glass flask at 35–40 °C, feeds chlorine through a dip tube and a 50:50 wt% cis/trans dichloroethylene mixture at 900 g/h side by side for 14 h at a slight molar chlorine excess, and separates the organic phase: 44 kg of aqueous solution at 25 wt% DCA and 17 wt% hydrochloric acid, a yield of 75% on the dichloroethylene charged, plus 5 kg of organic phase of about 88 wt% 1,1,2,2-tetrachloroethane and 10 wt% unconverted feed (22, p. 6–7). Stated operating window: 0–70 °C, preferably 20–70 °C, best 20–50 °C; dichloroethylene to chlorine 2:1 to 1:2 mol, preferably 1:1 to 1:1.5; the acid in the liquor to stay under 30 wt% and better under 20 wt%, because the yield falls as chloride builds up; feed 0.1–1000 g/h per litre of liquor, best 20–50; the two feeds separately dosed, the phases well mixed and light excluded, since even diffuse daylight cuts the yield (22, p. 3–5). Continuous operation is mentioned, with no rates (22, p. 5). **No plant, capacity or equipment list was found: OPEN.** That it once ran commercially is stated by a third party, without numbers: Kureha's 1995 patent says DCA hydrate used to be made by chlorinating 1,2-dichloroethylene by the method of DE 23 06 335, and is no longer, because the dichloroethylene is hard to obtain (16, col. 1:16–22). The encyclopedia record calls the route a source of pure DCA but gives it no scale (19) | Not selected (no current product); the better-evidenced of the two DCA routes in the scope notes |
| **DCA: controlled chlorination of ethanol**, stopped at the dichloroacetaldehyde stage (the second route in the scope notes of #910) | Through the alcoholate: 2 C2H5OH + 3 Cl2 → CHCl2CH(OH)OC2H5 + 4 HCl, the hydrolysis of which returns the second ethanol, so the net is C2H5OH + 3 Cl2 → CHCl2CHO + 4 HCl (both balanced here) | **Bench scale for the stopping point; no scale at all for DCA as the product: OPEN.** No source was found that makes DCA from ethanol as its product, at any size. What is sourced is that the industrial ethanol-to-chloral chlorination passes through a dichloroacetaldehyde stage that can be recognised and stopped at: US 2,616,929 (Jacob Rosin, assigned to Montrose Chemical) states that chlorine uptake is rapid until the liquor reaches a specific gravity of 1.33 ± 0.05 at 25 °C, that this point is the substantially complete formation of the DCA alcoholate, shown by the chlorine absorbed, the hydrogen chloride given off, the weight gain **and by actually isolating DCA from it by distillation with sulfuric acid**, and that chlorine is taken up only slowly, in large excess, from there on to chloral (23, col. 2:24–50). Its example reaches that point from 206 cm³ of 95.5 vol% alcohol (3.37 mol) with chlorine at 3.5 g/min for about 2.5 h, ending at 260–280 g of liquor, 1.29–1.35 specific gravity at 25 °C and about 245 g of hydrogen chloride, two moles per mole of alcohol (23, col. 3:55–73, col. 4:1–5); the example then adds water and goes on to chloral, so **no DCA yield, purity or recovery is given and no plant is described: OPEN**. The oldest description, a 1907 paper in the Berichte, is named by (22, p. 1) and was not read. For scale on the same chemistry one stage further, the ethanol-chlorination chloral plant of (13) is the sourced record | Not selected: no DCA product evidence |
| DCA: co-production with chloral, separating the hydrate by crystallisation | as above, then CHCl2CHO + H2O → CHCl2CH(OH)2 | **Bench scale, with a split.** Kureha's US 5,426,240 chlorinates 500 g of paraldehyde in a 3 L flask for 14 h to a chlorination degree of 2.3, distils 90–100 °C, crystallises the hydrate at 7–8 °C and chlorinates the mother liquor on to chloral: about 12% of the paraldehyde to DCA hydrate and about 83% to chloral, utilisation 95% (16, col. 3:10–52 and col. 4:7–10). No plant: **OPEN** | Not selected |
| **Chloral: chlorination of ethanol, acidulation with sulfuric acid, distillation** | C2H5OH + 4 Cl2 → CCl3CHO + 5 HCl (the chloral alcoholate and hydrate formed first are split by the sulfuric acid) | **Plant scale.** US 2,478,741 describes a continuous plant whose stated capacity is about 90,600 lb of chloral per month, 41.1 t/month (*calculated*), with three stirred chlorinators (1,400, 1,400 and 2,140 gal) in series counter-current to chlorine, an 800 gal acidulator fed 96% sulfuric acid, two fractionating columns, an HCl absorber making 36% acid and a caustic tower making hypochlorite; alcohol 0.196 gal/min, chlorine 3.21 lb/min, sulfuric acid 0.126 gal/min, chloral recovered at 2.5 lb/min (13, col. 6:38–53), the third chlorinator held at 122–195 °F (150 °F preferred), the acidulator at 175–195 °F and hydrogen chloride made at about 5 mol per mol of chloral, all at col. 5:3–30, and the HCl and caustic absorbers at col. 6:1–37. Arithmetic check below | **Second case** |
| Chloral: chlorination of acetaldehyde or paraldehyde over a chlorination catalyst | CH3CHO + 3 Cl2 → CCl3CHO + 3 HCl | **Plant scale.** US 3,499,935 Example 1: three chlorinators in parallel on 4,878 lb/h of chlorine and 1,115 lb/h of acetaldehyde, about 1.5 wt% antimony trichloride, 80 °C held by internal coils and by condensing the vapour, crude drawn at 6,583 lb/h, then three vacuum columns (14, col. 7:16–40 and col. 8:1–20). The crude analysis is printed as 0.511 chloral, 0.087 DCA and 0.399 high boilers under a "weight percent" heading; the three sum to 0.997, so they are read here as mass fractions, 51.1%, 8.7% and 39.9% (*calculated*). Example 2 gives the reactor volume: two chlorinators of 3,500 gal combined, fed 14,600 lb of chlorine and 3,360 lb of acetaldehyde over 7 h (14, col. 8:21–40) | Second case, alternative |

**Arithmetic checks on the two chloral plant records.** Neither can be used as a closed balance:

- US 2,478,741: 2.5 lb/min of chloral is 108,000 lb over a 30-day month against the stated capacity
  of 90,600 lb/month, so the plant is described at about 84% of continuous running (*calculated*).
  The stated feeds give 0.196 gal/min × 3.785 L/gal × 0.790 kg/L = 0.586 kg/min of ethanol, that
  is 0.517 kg per kg of chloral against a theoretical 0.313 (46.069/147.387), and 3.21 lb/min of
  chlorine, that is 1.28 kg per kg of chloral against a theoretical 1.92 (4 × 70.90/147.387)
  (*calculated*). The density is 0.790 kg/L for pure ethanol at 20 °C, evaluated here from the
  `chemicals` package, version 1.5.2, by the DIPPR equation 105 (`chemicals.dippr.EQ105`) with the
  coefficients its `rho_data_Perry_8E_105_l` table holds for CAS 64-17-5, which come from Perry's
  Chemical Engineers' Handbook, 8th edition (21). That the feed is pure ethanol at 20 °C is
  **ASSUMED**: the patent calls it alcohol and gives neither its strength nor its temperature. A
  denatured or watered alcohol would move the ethanol figure by a few per cent either way and
  would not change the conclusion, which rests on the chlorine shortfall: **the chlorine feed is
  below the stoichiometric minimum**, so the published rates do not describe one consistent steady
  state and no yield may be read off them. The capacity and the equipment sizes are used here only
  as evidence that the route ran at that scale.
- US 3,499,935 Example 1: in 4,878 + 1,115 = 5,993 lb/h, out 6,583 lb/h of crude liquid before any
  hydrogen chloride leaves (*calculated*), so the example's rates do not close either and are used
  only as scale evidence.

**Arithmetic checks on the two DCA routes of the scope notes.** Unlike the two chloral records
above, the dichloroethylene example very nearly closes on carbon, which is why its yield is quoted
here as a number and not only as a claim (all *calculated*, atomic masses as below; molar masses
1,2-dichloroethylene 96.938, 1,1,2,2-tetrachloroethane 167.838, DCA alcoholate 159.006 g/mol):

- DE 23 06 335, the example: 900 g/h over 14 h is 12.6 kg of dichloroethylene, 130.0 mol; the
  44 kg of liquor at 25 wt% hold 11.0 kg of DCA, 97.4 mol, which is 74.9% of the feed and so
  reproduces the stated 75%. The organic phase accounts for the rest: 4.4 kg of tetrachloroethane
  is 26.2 mol and the 0.5 kg of unconverted feed 5.2 mol, so 128.8 of the 130.0 mol fed, **99.1%,
  are accounted for**. The acid is consistent too: 2 mol of hydrogen chloride per mol of DCA is
  7.10 kg against the 7.48 kg the stated 17 wt% gives, 5% more acid than the DCA stoichiometry
  alone. The feed rate is 900 g/h into 30 L, that is 30 g/h per litre, inside the patent's own
  preferred 20–50 g/h per litre. What the example does **not** give is a chlorine rate: only "a
  slight molar excess" and an off-gas of about 1 mL/s, so no chlorine figure is read off it, and
  the total mass does not close either (in 30 kg of water and 12.6 kg of feed plus the 8.8 kg of
  chlorine the two products need, against 44 + 5 = 49 kg out), the difference leaving with the
  vented gas. Scale: a 50 L flask holding 30 L, 0.79 kg/h of DCA. **Bench.**
- US 2,616,929, the stopping point: 206 cm³ of 95.5 vol% alcohol is 155 g, 3.37 mol, at the 0.790
  kg/L of (21), matching the patent's own 3.37 mol. Two moles of hydrogen chloride per mole of
  alcohol is 246 g against the stated "about 245 grams", and that ratio is the alcoholate
  stoichiometry (4 HCl per 2 ethanol) rather than chloral's (5 per 2), so the stated acid does
  identify the stage. The alcoholate from 3.37 mol of alcohol would weigh 268 g, inside the stated
  260–280 g of liquor. The chlorine fed, 3.5 g/min for 2.5 h, is 525 g against the 359 g the
  alcoholate needs, so the example runs a large chlorine excess and gives no selectivity.

**Why not the vinyl chloride route**, although it is the one most often repeated in trade
literature. The comparison that matters is between liquors of the same kind, not between a reaction
liquor and a finished grade, and a liquor is not water.

A stated wt% of MCA fixes the mass of the rest of the liquor, not the mass of water in it: the
vinyl chloride route makes 2 mol of hydrogen chloride per mol of MCA, which is 0.929 t per t of
contained MCA (2 × 36.458/78.495, *calculated*), and that acid, the dissolved 1,1,2-trichloroethane
and any unconverted chlorine are part of the liquor too. Whether the acid leaves the chlorinator in
the liquor or as gas is **OPEN**, so the water column below is an upper bound when it stays
dissolved and equals the non-MCA column when it all leaves as gas.

| Stream, per t of contained MCA (*calculated*) | Stream, t | Non-MCA, t | Water, t, HCl dissolved |
| --- | ---: | ---: | ---: |
| Reaction liquor at the 5 wt% ceiling of the older description (3) | 20.0 | 19.0 | at most 18.1 |
| Reaction liquor at the above-10 wt% claimed by CN 112778113 A (17) | under 10.0 | under 9.0 | at most 8.1 |
| Reaction liquor of the vinyl acetate route | **OPEN** | **OPEN** | **OPEN** |
| Finished 45 wt% product (1) | 2.222 | 1.222 | 1.22 |

The vinyl acetate route's liquor strength is not stated anywhere — (3) describes the solutions only
as concentrated — and its non-MCA load is not water either: that route makes 0.465 t of hydrogen
chloride and 0.765 t of acetic acid per t of MCA at the stoichiometric minimum (*calculated*, from
the table below). The sold 45 wt% grade is a finished product, not a reaction liquor, and its
acidity is **OPEN** (1), so its 1.22 t of water is not comparable with the 18.1 t above. What can
be said is only this: the vinyl chloride route is sourced as making a dilute liquor, 5 wt% in the
encyclopedia description and above 10 wt% in the 2020 application, while for the vinyl acetate
route the liquor strength is unknown.

**On distillation.** The same source states that the solution from the vinyl acetate route *is*
purified by distillation (3), and that the anhydrous polymer reverts to monomer on distillation
(3), (7). No source read here says that an aqueous MCA liquor cannot be concentrated by
distillation; that claim is withdrawn. What is sourced is that above about 50 wt% in water the
insoluble hemihydrate separates (7), so a concentration target above that is ruled out, and that
the material is heat sensitive and polymerises (7). Whether a dilute liquor can be brought to
45 wt% economically, and at what column duty, is **OPEN**.

The route also feeds a carcinogenic gas (vinyl chloride) and makes 1,1,2-trichloroethane as the
concentration rises (3), (17, §[0005]–[0007]); Wacker's own acetal patent calls industrial
operation with vinyl chloride uneconomical because of the safety measures the highly toxic feed
needs, and notes the trichloroethane it brings (6, col. 1:12–16 and 1:26–30).

**Removed from an earlier draft of this brief:** a set of batch operating conditions for this route
taken from an unattributed Chinese-language secondary account. It had no traceable primary source,
so none of its figures are repeated here; the published application (17) stands in its place.

## Product and grade

| Item | Value | Source |
| --- | --- | --- |
| Product | Aqueous MCA solution, 45.0 wt%, clear, colourless to slightly yellow, pungent | (1) |
| Molecular mass | 78.5 g/mol | (1), (3) |
| Density | 1.19 g/cm³ at 25 °C (40 % solution) | (7) |
| Boiling point | 85–100 °C for the 40 % solution; 85.5 °C for the pure aldehyde | (3), (7) |
| Vapour pressure | 13.3 kPa at 20 °C | (3) |
| Packaging and storage | 205 L drum with a PE liner, 230 kg net; 15–30 °C, briefly up to 40 °C; under protective gas; stability 12 months | (1) |
| Materials of construction stated for storage and piping | Glass, enamel, titanium are named suitable; light metals and their alloys, iron, steel and zinc are named unsuitable | (1) |
| Regulatory status of the traded form | REACH: handled as an intermediate under strictly controlled conditions | (1) |

**The water is part of the product, not an impurity to remove.** Above about 50 wt% the solution
throws an insoluble hemihydrate (7); the pure aldehyde polymerises on standing and is recovered as
monomer only on distillation (3, 7). A 45 wt% grade therefore sits just below the hemihydrate limit.
A specification sheet with assay limits, acidity and colour could not be obtained for the MCA
solution: **OPEN**. For the second case there is one: a current supplier publishes an anhydrous
chloral grade of at least 99.0 wt% assay, at most 0.30 wt% DCA, at most 0.02 wt% water and at most
0.20 wt% acidity as HCl (18).

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of contained MCA, sold as 2.222 t of 45 wt% solution | Grade from (1) |
| Capacity | 2,000 t/a of contained MCA | **ASSUMED**, chosen as a few times the one published scale statement, the supplier's own "more than 500 t" (1), which names no period. No independent capacity for this route exists: **OPEN**. For scale, the sourced chloral plants are 41.1 t/month of chloral in 1949 (13, col. 6:38–53) and 6,000 t/a claimed by a current supplier (18) |
| Feeds | Vinyl acetate (taken as pure), chlorine (gaseous, taken as pure), demineralised process water | **ASSUMED** purities |
| Operating mode | Continuous chlorination and hydrolysis | **ASSUMED**; (3) describes the chemistry, not the equipment |

**Inside the boundary:** vinyl acetate and chlorine dosing into the aqueous chlorinator, the
hydrolysis step at raised temperature, distillative separation of hydrogen chloride and acetic acid
from the product solution, product cooling and drumming under protective gas, vent scrubbing, and
the alkaline pre-treatment of the aqueous effluent.

**Outside:** vinyl acetate manufacture (`vinyl-acetate-1`), chlorine manufacture
(`chlor-alkali-1`), utilities, the fate of the acid co-products beyond the battery limit, the
biological treatment of the pre-treated effluent, and all downstream chemistry.

```text
vinyl acetate ─►[1 Aqueous chlorination ]──► 1,2-dichloroethyl ──►[2 Hydrolysis ]──┐
chlorine ─────►[  (near ambient)        ]    acetate in water     [  (hot)      ]  │
water ────────►                                                                    ▼
                                                        ┌───────────────[3 Acid separation ]
   vent (Cl2, HCl, organics) ─►[5 Caustic scrubber]◄────┘                │           │
                                                                        │           ▼
   heavies / over-chlorinated purge ─────────────────────────────────── │   45 wt% MCA solution
                                                                        ▼           │
   effluent ─►[6 Alkaline dechlorination]─► to biological treatment   aqueous HCl    ▼
                                                                   + acetic acid   drums
```

This arrangement is our own; only the three chemical steps (chlorination in water, hydrolysis of the
ester, distillative purification) are sourced (3). The vent scrubber, the heavies purge and the
alkaline effluent step are **ASSUMED** engineering, not sourced to this process.

## Mass balance per tonne of contained MCA

Molar masses from the standard atomic weights C 12.011, H 1.008, O 15.999, Cl 35.45 (8):
MCA 78.495, vinyl acetate 86.090, chlorine 70.90, water 18.015, acetic acid 60.052,
hydrogen chloride 36.458, DCA 112.937 g/mol. 1,000 / 78.495 = 12.7397 kmol of MCA.

**Reactions.** Both steps are written as balanced equations:

1. Chlorine addition: CH2=CH-OOCCH3 + Cl2 → CH2Cl-CHCl-OOCCH3
2. Hydrolysis: CH2Cl-CHCl-OOCCH3 + H2O → ClCH2CHO + CH3COOH + HCl
3. Over-chlorination (the modelled by-product): CH2=CH-OOCCH3 + 2 Cl2 + H2O → CHCl2CHO + CH3COOH + 2 HCl

Net of 1 and 2: **C4H6O2 + Cl2 + H2O → ClCH2CHO + CH3COOH + HCl**.

### Stoichiometric minimum

| Stream | kg | C, kg | H, kg | O, kg | Cl, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vinyl acetate in | 1,096.8 | 612.1 | 77.0 | 407.6 | 0.0 |
| Chlorine in | 903.2 | 0.0 | 0.0 | 0.0 | 903.2 |
| Water in (reaction only) | 229.5 | 0.0 | 25.7 | 203.8 | 0.0 |
| MCA out | 1,000.0 | 306.0 | 38.5 | 203.8 | 451.6 |
| Acetic acid out | 765.0 | 306.0 | 51.4 | 407.6 | 0.0 |
| Hydrogen chloride out | 464.5 | 0.0 | 12.8 | 0.0 | 451.6 |

In 2,229.5 kg = out 2,229.5 kg; C, H, O and Cl each close to 0.0 kg. **Half of the chlorine atoms
fed leave as hydrogen chloride, not as product**, which is inherent to the chemistry and makes the
acid outlet a design question, not a detail.

### Screening case

| Input | Value | Status |
| --- | --- | --- |
| Yield on vinyl acetate | 95 mol% to MCA | **ASSUMED**. The only sourced statement for this route is the qualitative "nearly quantitative" of (3); no number was found. For comparison, not as evidence for this route: the same feed pair in methanol gives 89.5–92.1% to the dimethyl acetal (6, col. 3:20–44), and the vinyl chloride route is claimed at above 95% selectivity in a 2020 application (17, abstract) |
| Rest of the vinyl acetate | 5 mol% to DCA by reaction 3 | **ASSUMED** proxy for over-chlorination and condensation products; DCA is the by-product the chemistry makes first |
| Chlorine | Stoichiometric for reactions 1–3, no excess, no vent loss | **ASSUMED**, optimistic |
| Product solution | 45 wt% MCA | (1) |
| Acid co-product stream | All HCl and acetic acid in one aqueous stream at 30 wt% total acids | **ASSUMED**; no open source gives the acid concentration |
| Losses of MCA in distillation and vents | None | **ASSUMED**, optimistic |

| Per t of contained MCA | kg | C, kg | H, kg | O, kg | Cl, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vinyl acetate | 1,154.5 | 644.3 | 81.1 | 429.1 | 0.0 |
| Chlorine | 998.3 | 0.0 | 0.0 | 0.0 | 998.3 |
| Process water | 4,540.7 | 0.0 | 508.1 | 4,032.5 | 0.0 |
| **In** | **6,693.5** | **644.3** | **589.2** | **4,461.6** | **998.3** |
| Product: MCA | 1,000.0 | 306.0 | 38.5 | 203.8 | 451.6 |
| Product: water in the 45 wt% solution | 1,222.2 | 0.0 | 136.8 | 1,085.4 | 0.0 |
| Co-product: acetic acid | 805.3 | 322.1 | 54.1 | 429.1 | 0.0 |
| Co-product: hydrogen chloride | 513.4 | 0.0 | 14.2 | 0.0 | 499.2 |
| Co-product: water with the acids | 3,076.9 | 0.0 | 344.3 | 2,732.6 | 0.0 |
| Purge: dichloroacetaldehyde | 75.7 | 16.1 | 1.4 | 10.7 | 47.5 |
| **Out** | **6,693.5** | **644.3** | **589.2** | **4,461.6** | **998.3** |

**Residual 0.0 kg in total and for C, H, O and Cl** (*calculated*, before rounding). Closure is a
check of the arithmetic, not evidence that a plant performs this way: the yield, the by-product
identity, the acid concentration and the absence of losses are all assumptions.

**Result.** 1.155 t of vinyl acetate and 0.998 t of chlorine per t of contained MCA, or 0.520 t of
vinyl acetate and 0.449 t of chlorine per t of 45 wt% solution (*calculated*). Only 45.2% of the
chlorine atoms fed end up in the product.

### Sensitivity

One input changed at a time (*calculated*).

| Case | Vinyl acetate, kg | Chlorine, kg | Acetic acid, kg | HCl, kg | DCA, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base, 95 mol% | 1,154.5 | 998.3 | 805.3 | 513.4 | 75.7 |
| 90 mol% | 1,218.6 | 1,104.0 | 850.0 | 567.7 | 159.9 |
| 98 mol% | 1,119.1 | 940.1 | 780.7 | 483.4 | 29.4 |

| Acid stream strength (**ASSUMED**) | Process water in, kg | Acid stream out, kg |
| --- | ---: | ---: |
| 20 wt% acids | 6,738 | 6,593 |
| 30 wt% acids (base) | 4,541 | 4,396 |
| 40 wt% acids | 3,442 | 3,297 |

The water figure is therefore a declared parameter of the boundary, not a result. Whether the plant
is a net water user or runs on recycled condensate is **OPEN**.

### The other routes on the same basis

Stoichiometric minima per t of contained product (*calculated*; same atomic masses):

| Route | Feed | Chlorine, kg | HCl co-product, kg | Note |
| --- | --- | ---: | ---: | --- |
| Vinyl acetate (selected) | 1,096.8 kg vinyl acetate | 903.2 | 464.5 | Plus 765.0 kg acetic acid |
| Vinyl chloride | 796.2 kg VCM | 903.2 | 928.9 | Twice the acid. At the 5 wt% limit of (3) its **reaction liquor** is 20 t per t of MCA, of which at most 18.1 t is water once the 0.929 t of HCl is counted; at the above-10 wt% of (17), under 10 t of liquor and at most 8.1 t of water. The liquor strength of the vinyl acetate route is **OPEN** |
| Aqueous acetaldehyde | 561.2 kg acetaldehyde | 903.2 | 464.5 | Cheapest feed on mass; selectivity is the whole problem — uncatalysed two-stage chlorination runs to a crude of 84.5% DCA and 13.2% MCA (15, col. 1:60–67), the opposite of what is wanted here |
| **Chloral** from acetaldehyde | 298.9 kg acetaldehyde | 1,443.2 | 742.1 | Per t of chloral; the sulfuric acid for dehydration is extra and **OPEN** |
| **DCA** from 1,2-dichloroethylene | 858.3 kg 1,2-dichloroethylene | 627.8 | 645.6 | Per t of DCA, plus 159.5 kg of water consumed; the cheapest chlorine bill of any route here, because two of the three chlorine atoms arrive in the feed. The example of (22) reaches only 75% of it, the rest going to tetrachloroethane |
| **DCA** from ethanol | 407.9 kg ethanol | 1,883.4 | 1,291.3 | Per t of DCA, net of the ethanol the alcoholate gives back on hydrolysis. Three times the chlorine and twice the acid of the dichloroethylene route, for the cheapest feed; no sourced yield for DCA as the product (23) |

## Energy

**Not sourced.** No heat of reaction, heat of hydrolysis, heat of dilution or column duty for any of
these routes was found in open sources, and the formation enthalpies of MCA and of the
chlorinated ester were not retrieved here. Chlorine addition to a double bond and the hydrolysis of
a chlorinated ester are both exothermic, so cooling of the chlorinator is to be expected, but no
number is stated here. Steam, cooling water and power: **OPEN**.

## Links to the library

Checked against `coverage.yaml`, `processes/` and `docs/discovery/` on 2026-12-29.

| Entry | Relation |
| --- | --- |
| `vinyl-acetate-1` | **Upstream, the selected feed.** Gas-phase acetoxylation of ethylene, 200 kt/a, 99.99 wt% product (`processes/vinyl-acetate-1/process.yaml`). 1.155 t of it per t of contained MCA would be about 1.2% of that plant's output at the assumed 2 kt/a (*calculated*) |
| `chlor-alkali-1` | **Upstream.** Membrane chlorine, 100 kt/a (`coverage.yaml`). 0.998 t of chlorine per t of contained MCA |
| `vcm-1` | Alternative feed (vinyl chloride) for the rejected route, and the place where **chloral already appears in the library**: `process/reactions.yaml` models chloral formation in oxychlorination at 0.10 % selectivity on ethylene converted (US 6 180 841 B1, Example 3), and `DESIGN.md` and `lca/lca.yaml` carry about 0.8 g of chloral per kg of VCM in the pre-treated effluent, which accumulates in the quench water |
| `acetaldehyde-1` | Feed for the acetaldehyde routes, and the other place **chloroacetaldehyde already appears**: its `DESIGN.md` (D-004) lumps the chlorinated aldehydes as 2-chloroacetaldehyde at about 1.9 mol per 100 mol of ethylene fed, and its PFD/LCI review reports 443 mg/kg of chloroacetaldehyde in the waste water. The library already owns a component and property entry for it (`processes/acetaldehyde-1/process/materials.yaml`) |
| `acetic-acid-1` | The acetic acid co-product of the selected route (0.805 t/t) would compete with, or return to, this plant's product. Credit or burden: **OPEN** |
| `hydrogen-chloride-1`, `chlorine-from-hcl-1` | Possible sinks for the HCl co-product (0.513 t/t) |
| `chloroacetic-acid-1` | Neighbouring chemistry (chlorination with HCl co-product), not a producer or consumer of MCA |
| `chlorinated-residue-incineration-1` | Possible route for the over-chlorinated purge |
| `thiamine-1` | Builds a thiazole ring; whether its route goes through a chloroacetaldehyde derivative was not checked: **OPEN** |

**No library process makes or buys a chloroacetaldehyde today**, and `chemicals/chemicals.yaml` has
no registry entry for MCA, DCA or chloral (checked by CAS number). A Tier 1 entry would need those
entries added.

## Safety facts to carry into any design

All of these are sourced; none is a design conclusion.

- **Acute toxicity.** GHS classification notified to ECHA and shown in the PubChem record (3): fatal if inhaled (H330),
  toxic if swallowed and in contact with skin (H301, H311), causes severe skin burns and eye damage
  (H314), suspected of causing cancer (H351), very toxic to aquatic life (H400). It ships as UN 2232,
  a poison inhalation hazard (7).
- **Exposure limits.** IDLH 45 ppm, revised down from an earlier 100 ppm on human acute inhalation
  data; final AEGL-3 values of 44 ppm (10 min) falling to 1.8 ppm (8 h), AEGL-2 9.8 ppm (10 min) to
  0.39 ppm (8 h) (7). A 1 ppm (3 mg/m³) ceiling is reported for both the NIOSH REL and the OSHA PEL;
  the NIOSH and OSHA pages were blocked from this machine, so that value comes from search snippets
  only and must be re-checked (9).
- **Polymerisation and the hydrate.** The material is listed as a polymerisable compound and
  polymerises on standing; above 50 wt% in water it forms an insoluble hemihydrate; it is sensitive
  to heat and incompatible with acids and with oxidising agents (7). The anhydrous polymer reverts to
  monomer on distillation (3). The hemihydrate limit is why the sold form is a sub-50 wt% aqueous
  solution. Heat sensitivity and polymerisation make any thermal concentration step a question for
  the design rather than a given; (3) does say the product solution of the selected route is
  purified by distillation, so distillation of the aqueous system is not excluded by the sources.
- **Materials.** The supplier names iron, steel, zinc and light metals as unsuitable for storage and
  piping, and glass, enamel and titanium as suitable (1). Hot hydrochloric and acetic acid in the
  same aqueous phase is the harder materials problem; no sourced material selection for the reaction
  and distillation sections was found: **OPEN**.
- **Vinyl chloride.** Any variant on the vinyl chloride route handles a known human carcinogen as a
  gaseous feed; see `vcm-1` for how the library already treats it. This is one reason the vinyl
  acetate route is preferred here. An independent source makes the same argument: Wacker's acetal
  patent calls industrial operation on vinyl chloride uneconomical because of the safety measures
  the highly toxic feed requires (6, col. 1:26–30). CN 102108045 A is said to argue the same, but
  only its snippet was seen (5).
- **Chloral.** IARC placed chloral and chloral hydrate in Group 2A, probably carcinogenic to humans,
  in Volume 106 (2014), upgraded from earlier evaluations on genotoxicity evidence; this is from the
  summary of that volume, not from the monograph itself, which could not be downloaded here (10).
  Technical chloral may contain chloroform, hydrogen chloride, DCA and phosgene (2).
- **Effluent.** The product is biocidal in character (it is listed as a fungicide and a bark-removal
  agent, and is very toxic to aquatic life) (3), (7), so the aqueous effluent cannot go straight to a
  biological plant. Alkaline treatment before biological treatment is the approach named in the
  encyclopedia scope notes of #910; it was not verified against a primary source here and is
  **OPEN**.
- **US waste and release rules.** Chloroacetaldehyde is listed in 40 CFR 261.33 as acute hazardous
  waste **P023** when a discarded commercial chemical product, intermediate or off-specification
  material (20). The 1,000 lb (454 kg) figure is its **CERCLA reportable quantity** under
  40 CFR 302.4, **not a threshold quantity**: it is not an EPCRA section 302 threshold planning
  quantity, and no TPQ or CAA 112(r) threshold quantity is listed for it (20), (7). The duty it
  carries is in 40 CFR 302.6(a): the person in charge of the vessel or facility must notify the
  National Response Center immediately on knowledge of a release of a quantity **equal to or
  exceeding** the reportable quantity **in any 24-hour period** — so it is a release at the
  1,000 lb figure, not only above it, and the quantity is summed over 24 hours (20). Chloral is a
  different listing again: waste code U034 with a reportable quantity of 5,000 lb (2,270 kg) (20).

## What is still missing

**For a Tier 1 entry** (sourced route, basis and mass balance):

1. A sourced yield and by-product spectrum for the vinyl acetate route. Today the yield is an
   assumption behind a qualitative "nearly quantitative" (3), and the only measured yields for
   chlorine on vinyl acetate found anywhere are for the acetal product (6, col. 3:20–44).
   The liquor strength leaving the chlorinator is **OPEN** as well, so the duty of any
   concentration step cannot be bounded.
2. Reaction conditions: chlorinator temperature and pressure, the hydrolysis temperature and
   residence time, and whether the two steps are separate vessels.
3. The form and concentration of the acid outlet, and whether acetic acid is recovered, sold,
   recycled to `vinyl-acetate-1` or neutralised.
4. A capacity, equipment list or feed rate for a real plant on the **vinyl acetate** route. The
   only figure found is the supplier's own statement of more than 500 t, with no period (1);
   everything plant-level found in this screen belongs to the chloral and DCA routes (13), (14),
   (18).
5. Registry entries in `chemicals/chemicals.yaml` for MCA, DCA and chloral.
6. A product specification sheet with assay and impurity limits.

**For a Tier 2 entry** (flowsheet and simulation):

1. A property method that handles the aldehyde–water chemistry: hydrate and hemihydrate formation,
   and the resulting non-ideal vapour–liquid equilibrium of MCA with water. Ideal VLE will be wrong.
   The validation target named in #910 is the x–y and boiling diagram of the encyclopedia article,
   which was not read here.
2. Vapour–liquid equilibrium for the quaternary water / MCA / acetic acid / HCl system, with HCl
   electrolyte behaviour, before any column can be sized.
3. Heats of reaction and of dilution, and the cooling duty of the chlorinator.
4. Materials of construction for hot wet HCl plus acetic acid, and a hazard study covering chlorine
   dosing, loss of cooling and polymerisation.
5. Vent composition and scrubber duty; effluent flow, load and the dechlorination step.
6. A decision on whether the chloral case (#910's second chain) is opened as a separate process.

## What was read and what could not be read

**Read in full here:** the supplier product page (1); the PubChem records for MCA, DCA and chloral,
including their HSDB-derived manufacturing and use sections (2), (3), (19); the CAMEO Chemicals
datasheet (7); the PubMed bibliographic record of (4); the six US patent scans, the German
Offenlegungsschrift and the Chinese published application listed below (6), (13), (14), (15), (16),
(17), (22), (23); the Chloritech product and company pages (18); the eCFR texts of 40 CFR 302.4 and
261.33 (20); and the library files named above.

**Not read:**

- The Ullmann article *Chloroacetaldehydes* (11). It is behind a paywall and nothing from it is
  reproduced here. What appears above as (3) is the HSDB record in PubChem, which cites that article;
  the facts are restated in our own words from that record.
- The IARC monographs on chloral and chloral hydrate: every PDF and NCBI Bookshelf page tried was
  blocked (a reCAPTCHA page or an HTML error page came back instead of the document). The IARC facts
  used here come from the PubChem record (2) and from the volume summary (10).
- CN 102108045 A (5). patents.google.com answered 503 to every request from this machine and the
  web archive holds no copy, so this application is still cited by title only and no number from it
  is used. Patent full texts that **were** read, from the scans at
  `patentimages.storage.googleapis.com`: US 2,478,741 (13), US 3,499,935 (14), US 3,150,189 (15),
  US 5,426,240 (16), US 4,440,959 (6) and US 2,616,929 (23), all read as page images and cited by
  column and line. DE 23 06 335 A1 (22) is not on that server either; it was read page by page from
  the DEPATISnet viewer of the German Patent and Trade Mark Office, as page images, and is cited by
  page. The
  other acetal patents of (6) — US 4,642,389, US 4,642,390, US 4,130,592 — were downloaded but only
  skimmed; no number from them is used. CN 112778113 A (17) was read from the published application
  PDF and is cited by description paragraph.
- EPA CDR aggregated production volume for CAS 107-20-0: the PubChem record carries CDR volumes for
  chloral but none for MCA, and the CDR database itself was not queried. US volume for MCA is
  **OPEN**; the only figures found are SRI estimates of under 454 kg for 1972 and 1975 (3), which are
  implausibly small for a merchant product and are not used.
- Any ECHA registration dossier (the tonnage band for MCA in the EU is **OPEN**).
- The two older documents that (22) names: for the ethanol route to DCA, the 1907 paper in the
  *Berichte der Deutschen Chemischen Gesellschaft* 40, 212–218 (22, p. 1), and US 3,381,036, the
  dioxane–water hypochlorination whose example (22, p. 7) reproduces and contradicts. Neither was
  retrieved, so the comparative example of (22) is reported as that patent's own claim about a
  competitor's work, not as a checked result.

## Sources

Facts and numbers only, restated in our own words; no text, table or figure from any third-party
source is reproduced, and no value from a licensed database is used.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Wacker Chemie AG, [Chloroacetaldehyde 45 % Solution (CLACH)](https://www.wacker.com/h/en-us/c/chloroacetaldehyde-45-solution-clach/p/000000148), read 2026-12-29 | Product, properties, the scale statement of more than 500 t, backward integration, applications, packaging and storage sections | Supplier product page: **self-reported supplier evidence**, not verified route deployment. Facts cited, nothing copied |
| 2 | PubChem, [Chloral, CID 6407](https://pubchem.ncbi.nlm.nih.gov/compound/6407), "Use and Manufacturing" section, read 2026-12-29 | Uses, methods of manufacture, impurities, CDR aggregated volumes 2020–2023, the IARC company counts | US government database; the entries used are HSDB and CDR records, which cite Kirk-Othmer, Hawley, Merck Index, Ullmann and IARC |
| 3 | PubChem, [Chloroacetaldehyde, CID 33](https://pubchem.ncbi.nlm.nih.gov/compound/33), "Use and Manufacturing" and "Experimental Properties", read 2026-12-29 | Methods of manufacture (vinyl chloride in water with its 5 wt% limit, vinyl acetate in water with the ester intermediate, dry acetaldehyde, carbonate pyrolysis, depolymerisation), uses, 45 wt% commercial form, properties, SRI volumes | Same. The manufacturing entries cite the Ullmann article (11); restated in our own words |
| 4 | Y. Shen and others, [Formation of chloroacetamides and chloroacetonitriles from chloroacetaldehydes and monochloramine reactions in drinking water](https://pubmed.ncbi.nlm.nih.gov/40916286/), J. Hazard. Mater. 497 (2025) 139731, doi:10.1016/j.jhazmat.2025.139731 | Bibliographic record only | Cited, not used as production evidence |
| 5 | [CN 102108045 A](https://patents.google.com/patent/CN102108045A/zh), a synthesis method for monochloroacetaldehyde | Search-result snippet only; the document could not be opened | Patent document; no number from it is used |
| 6 | W. Deinhammer, [US 4,440,959 A](https://patents.google.com/patent/US4440959A/en), *Process for the manufacture of chloroacetaldehyde dimethyl acetal*, Wacker-Chemie GmbH, granted 3 April 1984 (scan read at `patentimages.storage.googleapis.com/pdfs/US4440959.pdf`, 2026-12-29). Leads only, not read: US 4,642,389, US 4,642,390, US 4,130,592, EP 0 081 856 | Read in full as page images: background on the vinyl chloride and vinyl ether routes (col. 1), process conditions (col. 2:24–46), the single Example (col. 3:20–44) | USPTO text and drawings are generally free of copyright (37 CFR 1.71(d)/(e), 1.84(s) excepted); facts restated in our own words, nothing copied. Patent expiry is a patent-law fact, not a copyright licence |
| 7 | NOAA, [CAMEO Chemicals, 2-chloroethanal](https://cameochemicals.noaa.gov/chemical/2867), read 2026-12-29 | General description, reactivity (polymerisable, hemihydrate above 50 %), physical properties, IDLH, AEGLs, PACs, UN number, EPA list-of-lists entries | US government data; the third-party values it reserves (USCG, NTP) are credited where used |
| 8 | Standard atomic weights (IUPAC), as used throughout the library | C 12.011, H 1.008, O 15.999, Cl 35.45 | Reference values |
| 9 | NIOSH Pocket Guide entry for chloroacetaldehyde and the OSHA chemical data page for it | **Not reachable from here**; the 1 ppm ceiling comes from search snippets | To be verified before use |
| 10 | IARC Monographs Volume 106 (2014) and its summary in *The Lancet Oncology* 13 (2012) 1192–1193 | Group 2A classification of chloral and chloral hydrate, via search snippets of the summary; the monograph PDFs were blocked | Classification cited only |
| 11 | R. Jira and others, [Chloroacetaldehydes](https://doi.org/10.1002/14356007.a06_527.pub2), Ullmann's Encyclopedia of Industrial Chemistry | **Not accessed.** Named as the underlying source of (3) and as the validation target for the VLE in a later tier | Paywalled; nothing reproduced |
| 12 | This library: `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/vinyl-acetate-1/`, `processes/vcm-1/`, `processes/acetaldehyde-1/`, `processes/chlor-alkali-1/` | December 2026 | CC BY 4.0 |
| 13 | A. Brothman, [US 2,478,741 A](https://patents.google.com/patent/US2478741A/en), *Manufacture of chloral*, Graver Tank & Mfg. Co., granted 9 August 1949 (scan read at `patentimages.storage.googleapis.com/pdfs/US2478741.pdf`, 2026-12-29) | Continuous ethanol-chlorination plant: capacity, chlorinator and acidulator sizes, feed rates (col. 6:38–53); temperatures and HCl make (col. 5:3–30); absorbers (col. 6:1–37) | As (6) |
| 14 | W. R. King, [US 3,499,935 A](https://patents.google.com/patent/US3499935A/en), *Production of dichloroacetaldehyde and trichloroacetaldehyde*, FMC Corporation, granted 10 March 1970 (scan read at `patentimages.storage.googleapis.com/pdfs/US3499935.pdf`, 2026-12-29) | Example 1 plant rates and crude composition (col. 7:16–40), column conditions (col. 8:1–20), Example 2 reactor volume and charge (col. 8:21–40) | As (6) |
| 15 | D. D. Centola and N. Racsok, [US 3,150,189 A](https://patents.google.com/patent/US3150189A/en), *Production of dichloroacetaldehyde*, FMC Corporation, granted 22 September 1964 (scan read at `patentimages.storage.googleapis.com/pdfs/US3150189.pdf`, 2026-12-29) | DDD end use and the two-stage 75–80 °C chlorination (col. 1:15–32); typical crude composition and the 3 °C boiling-point gap to MCA (col. 1:60–73) | As (6) |
| 16 | T. Wakasugi, T. Miyakawa and F. Suzuki, [US 5,426,240 A](https://patents.google.com/patent/US5426240A/en), *Process for the co-production of dichloroacetaldehyde hydrate and chloral*, Kureha Chemical Industry Co., granted 20 June 1995 (scan read at `patentimages.storage.googleapis.com/pdfs/US5426240.pdf`, 2026-12-29) | State of the DCA art (col. 1:13–34); chlorination degree and liquor composition (col. 2:16–30); Example 1 (col. 3:10–52) and its split (col. 4:7–10) | As (6) |
| 17 | Zhu Fachao, Lin Daobing and Mi Fuyuan, [CN 112778113 A](https://patents.google.com/patent/CN112778113A/en), *Device and method for producing chloroacetaldehyde*, Inner Mongolia Yize Pharmaceutical Co. and others, filed 31 December 2020, published 11 May 2021 (the published application PDF was read from a public mirror on 2026-12-29; patents.google.com answered 503) | Background on the chlorine/vinyl chloride route and its trichloroethane by-product (§[0002]–[0007]); two-tower apparatus and flows (§[0066]–[0078]); claimed concentration and selectivity (abstract, §[0112]) | Chinese published application; facts restated in our own words, nothing copied. The flows cited are the application's own trial values, not a plant |
| 18 | Chloritech Industries, Vadodara, [company page](http://chloritech.com/about.php) and [chloral anhydrous page](http://chloritech.com/Chloral-Anhydrous.php), read 2026-12-29 | Stated capacity of 6,000 t/a of chloral, founded 1977, glass-lined bulk chlorination; the anhydrous chloral specification | Supplier pages: **self-reported supplier evidence**; the pages name no route. Facts cited, nothing copied |
| 19 | PubChem, [Dichloroacetaldehyde, CID 6576](https://pubchem.ncbi.nlm.nih.gov/compound/6576), "Use and Manufacturing", read 2026-12-29 | Grades (solid hydrate min 82%, aqueous min 65%), the acetaldehyde/paraldehyde route, uses (trichlormethiazide, mitotane), the 1977 US volume of 10–50 million lb from an ITC/EPA review | US government database; the entries used are HSDB records citing Ullmann (5th ed.), Kirk-Othmer and ITC/USEPA Information Review 222 (1981) |
| 20 | US eCFR, [40 CFR 302.4](https://www.ecfr.gov/current/title-40/section-302.4) (designation of hazardous substances and reportable quantities), [40 CFR 302.6](https://www.ecfr.gov/current/title-40/section-302.6) (notification requirements) and [40 CFR 261.33](https://www.ecfr.gov/current/title-40/section-261.33) (discarded commercial chemical products), full XML of the 1 December 2026 edition, read 2026-12-29 | Chloroacetaldehyde 107-20-0: P023, RQ 1,000 lb (454 kg). Chloral 75-87-6: U034, RQ 5,000 lb (2,270 kg). The notification duty of 302.6(a): immediate notice to the National Response Center for a release equal to or exceeding the RQ in any 24-hour period | US federal regulation, public domain |
| 21 | [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, C. Bell and contributors, *Chemical properties component of Chemical Engineering Design Library (ChEDL)*, 2016–2026 (the version this library pins in `.github/workflows/validate.yml`): `chemicals.dippr.EQ105` with the `rho_data_Perry_8E_105_l` coefficients for CAS 64-17-5, run 2026-12-29 | Liquid ethanol density, 0.790 kg/L at 20 °C (17,155 mol/m³ × 46.068 g/mol) | MIT-licensed package; the coefficients are DIPPR-105 fits published in Perry's Chemical Engineers' Handbook, 8th edition, used here as a property value with its method named |
| 22 | E. Kopp and W. Deinhammer, DE 23 06 335 A1, *Verfahren zur Herstellung von Dichloracetaldehyd*, Consortium für elektrochemische Industrie GmbH, Munich, filed 9 February 1973, published 14 August 1974 (nine page images read from the DEPATISnet viewer at `depatisnet.dpma.de`, 2026-12-29) | Prior art, including the ethanol and acetaldehyde routes (p. 1); net equation, by-product and temperature window (p. 3); feed ratio, exclusion of light, phase mixing (p. 4); acid limit, feed rate per litre, work-up (p. 5); the example (p. 6–7); the comparative example against US 3,381,036 (p. 7) | German published application; facts and numbers restated in our own words, nothing copied, and the German text is not reproduced |
| 23 | J. Rosin, [US 2,616,929 A](https://patents.google.com/patent/US2616929A/en), *Process of manufacturing chloral*, assigned to Montrose Chemical Company, Newark, filed 4 September 1947, granted 4 November 1952 (scan read at `patentimages.storage.googleapis.com/pdfs/US2616929.pdf`, 2026-12-29) | The dichloroacetaldehyde alcoholate stage of ethanol chlorination and how it is recognised (col. 2:24–50); the example up to that point (col. 3:55–73 and col. 4:1–5) | As (6) |
