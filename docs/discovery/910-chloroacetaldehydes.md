# Chloroacetaldehydes: 45 wt% aqueous monochloroacetaldehyde from vinyl acetate

[Issue #910](https://github.com/ChemE-as-Code/process-library/issues/910) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Proposed brief, unreviewed.** Calculation maturity is **not assessed**, no review has taken place
and no process ID is selected or reserved. This is a discovery brief, not a design: it proposes a
product, a route and a boundary, and lists what is still missing.

**Recommendation: take the 45 wt% aqueous solution of monochloroacetaldehyde, made by chlorinating
vinyl acetate in water and hydrolysing the chlorinated ester, as the reference case.** It is the only
member of the family for which a current producer, a published grade and a named route could be
sourced from open material. Chloral (trichloroacetaldehyde) is the plausible second case and has
better public volume data, but its largest historical use (DDT) is gone and its route data here is
older; dichloroacetaldehyde has no sourced commercial product at all.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice
without a source, **OPEN** a gap, *calculated* a value derived in this brief. t is a metric tonne,
MCA monochloroacetaldehyde (CAS 107-20-0), DCA dichloroacetaldehyde (CAS 79-02-7) and chloral
trichloroacetaldehyde (CAS 75-87-6).

## Which of the three chloroacetaldehydes

| Candidate | Saleable form found | Commercial evidence | Decision |
| --- | --- | --- | --- |
| **Monochloroacetaldehyde** | 45 wt% aqueous solution, drummed (230 kg net), CAS 107-20-0 (1) | A named supplier sells it today, calls itself one of the largest producers worldwide, states a scale of more than 500 t and states backward integration to vinyl acetate and chlorine (1) | **Selected** |
| Chloral (trichloroacetaldehyde) | Technical grade, 94–99 wt%, water the main impurity (2) | US production volume reported to EPA's CDR: 1,445,159 lb in 2023, about 656 t (*calculated* at 453.592 g/lb), and 1.5–2.0 million lb in 2020–2022 (2). IARC, through the same record, counts 14 producing companies in China, 7 in India and one each in Brazil, France, Japan, Mexico, Russia and the US (2) | **Second case**, not selected |
| Dichloroacetaldehyde | None found | No producer, grade or volume found in open sources | Not selected |
| Anhydrous monochloroacetaldehyde | Not found as a traded grade | Described only as made by azeotropic drying of the hemihydrate or by depolymerising its polymer at 145 °C with an acid catalyst (3) | Not selected: a specialty step, no market evidence |

**Why MCA and not chloral.** Chloral has the larger published volume, but the open route data found
for it is a dictionary-level description (chlorination of ethanol or of acetaldehyde, sulfuric acid
dehydration, distillation (2)), with no conditions, conversions or yields; its demand dropped with
the DDT bans (2, uses) and its remaining merchant uses are trichloroacetic acid, chloral hydrate and
insecticides (2). MCA, in contrast, has a living product with a stated grade, a stated scale, a
stated route (vinyl acetate and chlorine) and a described process chemistry (1, 3). The library also
already carries both its feeds, `vinyl-acetate-1` and `chlor-alkali-1`.

**It is a product, not only an intermediate.** The supplier sells it as a building block for
heterocycles (thiazoles, thiophenes, thiadiazoles, furans, triazines), for the amino acids cysteine
and serine, for pharmaceuticals such as sulfathiazole and for the pesticides fenfuram and thidiazuron
(1). Independently, it is listed as the raw material for 2-aminothiazole and as a bark-removal aid
(3). The underlying encyclopedia entry quoted in that record also names statine intermediates,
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

| Route | Net chemistry | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Chlorine and vinyl acetate in water, then hydrolysis of the 1,2-dichloroethyl acetate intermediate** | C4H6O2 + Cl2 + H2O → ClCH2CHO + CH3COOH + HCl | One named producer states more than 500 t and backward integration to vinyl acetate and chlorine (1). Described as giving concentrated aqueous solutions in nearly quantitative yield, the ester intermediate hydrolysed at raised temperature and the solution purified by distillation (3) | **Selected** |
| Chlorine and vinyl chloride fed together into water at about 20 °C | C2H3Cl + Cl2 + H2O → ClCH2CHO + 2 HCl | No plant or capacity found. Described as nearly quantitative **only while the product stays below about 5 wt% in the reaction liquor**; above that, 1,1,2-trichloroethane forms in growing amounts, so the route yields a dilute solution (3) | Not selected, see below |
| Chlorination of aqueous acetaldehyde with catalyst and temperature control to stop at the mono stage | CH3CHO + Cl2 → ClCH2CHO + HCl | Laboratory/patent claim only. A Chinese application, CN 102108045 A, claims control of catalyst, chlorine amount and temperature to suppress the di- and tri-chlorinated products, and argues the vinyl chloride route costs more and uses a toxic feed (5) | Variant. The patent text could not be read (see [what could not be read](#what-was-read-and-what-could-not-be-read)) |
| Chlorination of dry acetaldehyde or paraldehyde | as above | Not a production route for the mono compound: described as giving only a low yield of MCA (3) | Rejected |
| Chlorination in an alcohol, giving the dimethyl or diethyl acetal | C4H6O2 + Cl2 + 2 CH3OH → ClCH2CH(OCH3)2 + … | Patent literature exists for the acetals from vinyl acetate in methanol and from vinyl chloride in ethanol; only titles and search snippets could be read (6) | Different product (the acetal). Out of scope here |
| Pyrolysis of chloroethylene carbonate with quaternary ammonium salts | — | Described as high yield, no scale given (3) | Not selected |
| By-product of the Wacker route to acetaldehyde and of ethylene oxychlorination | — | Real but tied to another plant's output; see [library links](#links-to-the-library) | Not a supply route |
| **Chloral:** stepwise chlorination of acetaldehyde or of ethanol, sulfuric acid dehydration, distillation | CH3CHO + 3 Cl2 → CCl3CHO + 3 HCl | Commercial, see the table above (2). No conditions, conversions or yields found in open sources | Second case |

**Why not the vinyl chloride route**, although it is the one most often repeated in trade
literature: the 5 wt% ceiling on the product concentration (3) sets the water that must leave with
the product. Per tonne of contained MCA that is 19 t of water in the product liquor at 5 wt%,
against 1.22 t at 45 wt% (*calculated*). Concentrating an aldehyde–water system of this kind by
plain distillation is not available as an option, because the solution is the product form. The
route also feeds a carcinogenic gas (vinyl chloride) and, per the same source, makes
1,1,2-trichloroethane as soon as the concentration rises. One Chinese-language secondary account
describes a batch operation at 40–45 °C for 6–7 h to a 9–10 wt% liquor with trichloroethane
separated afterwards; that account has no verifiable primary source and **its numbers are not used
here**.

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
A specification sheet with assay limits, acidity and colour could not be obtained: **OPEN**.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of contained MCA, sold as 2.222 t of 45 wt% solution | Grade from (1) |
| Capacity | 2,000 t/a of contained MCA | **ASSUMED**, chosen as a few times the one published scale statement of "more than 500 t" (1), which does not even say whether it is annual |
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
| Yield on vinyl acetate | 95 mol% to MCA | **ASSUMED**. The only sourced statement is "nearly quantitative" for concentrated solutions from vinyl acetate (3); no number was found |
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
| Vinyl chloride | 796.2 kg VCM | 903.2 | 928.9 | Twice the acid, and 19 t of product water at the 5 wt% limit (3) |
| Aqueous acetaldehyde | 561.2 kg acetaldehyde | 903.2 | 464.5 | Cheapest feed on mass; selectivity is the whole problem (3), (5) |
| **Chloral** from acetaldehyde | 298.9 kg acetaldehyde | 1,443.2 | 742.1 | Per t of chloral; the sulfuric acid for dehydration is extra and **OPEN** |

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
  monomer on distillation (3). These are the reasons the sold form is a sub-50 wt% aqueous solution
  and why plain distillation cannot simply concentrate it.
- **Materials.** The supplier names iron, steel, zinc and light metals as unsuitable for storage and
  piping, and glass, enamel and titanium as suitable (1). Hot hydrochloric and acetic acid in the
  same aqueous phase is the harder materials problem; no sourced material selection for the reaction
  and distillation sections was found: **OPEN**.
- **Vinyl chloride.** Any variant on the vinyl chloride route handles a known human carcinogen as a
  gaseous feed; see `vcm-1` for how the library already treats it. This is one reason the vinyl
  acetate route is preferred here (and (5) makes the same argument about feed toxicity).
- **Chloral.** IARC placed chloral and chloral hydrate in Group 2A, probably carcinogenic to humans,
  in Volume 106 (2014), upgraded from earlier evaluations on genotoxicity evidence; this is from the
  summary of that volume, not from the monograph itself, which could not be downloaded here (10).
  Technical chloral may contain chloroform, hydrogen chloride, DCA and phosgene (2).
- **Effluent.** The product is biocidal in character (it is listed as a fungicide and a bark-removal
  agent, and is very toxic to aquatic life) (3), (7), so the aqueous effluent cannot go straight to a
  biological plant. Alkaline treatment before biological treatment is the approach named in the
  encyclopedia scope notes of #910; it was not verified against a primary source here and is
  **OPEN**. Under US rules it carries RCRA waste code P023 and appears on EPA's consolidated
  list of lists with a 1,000 lb threshold quantity (7).

## What is still missing

**For a Tier 1 entry** (sourced route, basis and mass balance):

1. A sourced yield and by-product spectrum for the vinyl acetate route. Today the yield is an
   assumption behind a qualitative "nearly quantitative" (3).
2. Reaction conditions: chlorinator temperature and pressure, the hydrolysis temperature and
   residence time, and whether the two steps are separate vessels.
3. The form and concentration of the acid outlet, and whether acetic acid is recovered, sold,
   recycled to `vinyl-acetate-1` or neutralised.
4. A capacity for a real plant. The only figure found is "more than 500 t" with no period (1).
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

**Read in full here:** the supplier product page (1); the PubChem records for MCA and chloral,
including their HSDB-derived manufacturing and use sections (2), (3), (7); the CAMEO Chemicals
datasheet (7); the PubMed bibliographic record of (4); and the library files named above.

**Not read:**

- The Ullmann article *Chloroacetaldehydes* (11). It is behind a paywall and nothing from it is
  reproduced here. What appears above as (3) is the HSDB record in PubChem, which cites that article;
  the facts are restated in our own words from that record.
- The IARC monographs on chloral and chloral hydrate: every PDF and NCBI Bookshelf page tried was
  blocked (a reCAPTCHA page or an HTML error page came back instead of the document). The IARC facts
  used here come from the PubChem record (2) and from the volume summary (10).
- Any patent full text. Google Patents answered 503 or 429 to every request from this machine, the
  mirrors tried were blocked, and the patent PDFs that could be downloaded are page images with no
  text layer and no OCR tool available here. CN 102108045 A (5) and the acetal patents (6) are
  therefore cited from search-result snippets and their titles only, and no number from them is used
  in the balance.
- EPA CDR aggregated production volume for CAS 107-20-0: the PubChem record carries CDR volumes for
  chloral but none for MCA, and the CDR database itself was not queried. US volume for MCA is
  **OPEN**; the only figures found are SRI estimates of under 454 kg for 1972 and 1975 (3), which are
  implausibly small for a merchant product and are not used.
- Any ECHA registration dossier (the tonnage band for MCA in the EU is **OPEN**).

## Sources

Facts and numbers only, restated in our own words; no text, table or figure from any third-party
source is reproduced, and no value from a licensed database is used.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Wacker Chemie AG, [Chloroacetaldehyde 45 % Solution (CLACH)](https://www.wacker.com/h/en-us/c/chloroacetaldehyde-45-solution-clach/p/000000148), read 2026-12-29 | Product, properties, scale, backward integration, applications, packaging and storage sections | Supplier product page; facts cited, nothing copied |
| 2 | PubChem, [Chloral, CID 6407](https://pubchem.ncbi.nlm.nih.gov/compound/6407), "Use and Manufacturing" section, read 2026-12-29 | Uses, methods of manufacture, impurities, CDR aggregated volumes 2020–2023, the IARC company counts | US government database; the entries used are HSDB and CDR records, which cite Kirk-Othmer, Hawley, Merck Index, Ullmann and IARC |
| 3 | PubChem, [Chloroacetaldehyde, CID 33](https://pubchem.ncbi.nlm.nih.gov/compound/33), "Use and Manufacturing" and "Experimental Properties", read 2026-12-29 | Methods of manufacture (vinyl chloride in water with its 5 wt% limit, vinyl acetate in water with the ester intermediate, dry acetaldehyde, carbonate pyrolysis, depolymerisation), uses, 45 wt% commercial form, properties, SRI volumes | Same. The manufacturing entries cite the Ullmann article (11); restated in our own words |
| 4 | Y. Shen and others, [Formation of chloroacetamides and chloroacetonitriles from chloroacetaldehydes and monochloramine reactions in drinking water](https://pubmed.ncbi.nlm.nih.gov/40916286/), J. Hazard. Mater. 497 (2025) 139731, doi:10.1016/j.jhazmat.2025.139731 | Bibliographic record only | Cited, not used as production evidence |
| 5 | [CN 102108045 A](https://patents.google.com/patent/CN102108045A/zh), a synthesis method for monochloroacetaldehyde | Search-result snippet only; the document could not be opened | Patent document; no number from it is used |
| 6 | US 4,642,389, US 4,642,390, US 4,440,959, US 4,130,592, EP 0 081 856 (chloroacetaldehyde acetals from vinyl acetate or vinyl chloride in alcohols) | Titles and search-result snippets only | Patent documents; cited as leads, not used |
| 7 | NOAA, [CAMEO Chemicals, 2-chloroethanal](https://cameochemicals.noaa.gov/chemical/2867), read 2026-12-29 | General description, reactivity (polymerisable, hemihydrate above 50 %), physical properties, IDLH, AEGLs, PACs, UN number, EPA list-of-lists entries | US government data; the third-party values it reserves (USCG, NTP) are credited where used |
| 8 | Standard atomic weights (IUPAC), as used throughout the library | C 12.011, H 1.008, O 15.999, Cl 35.45 | Reference values |
| 9 | NIOSH Pocket Guide entry for chloroacetaldehyde and the OSHA chemical data page for it | **Not reachable from here**; the 1 ppm ceiling comes from search snippets | To be verified before use |
| 10 | IARC Monographs Volume 106 (2014) and its summary in *The Lancet Oncology* 13 (2012) 1192–1193 | Group 2A classification of chloral and chloral hydrate, via search snippets of the summary; the monograph PDFs were blocked | Classification cited only |
| 11 | R. Jira and others, [Chloroacetaldehydes](https://doi.org/10.1002/14356007.a06_527.pub2), Ullmann's Encyclopedia of Industrial Chemistry | **Not accessed.** Named as the underlying source of (3) and as the validation target for the VLE in a later tier | Paywalled; nothing reproduced |
| 12 | This library: `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/vinyl-acetate-1/`, `processes/vcm-1/`, `processes/acetaldehyde-1/`, `processes/chlor-alkali-1/` | December 2026 | CC BY 4.0 |
