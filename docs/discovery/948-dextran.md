# Clinical dextran 40 from sucrose by *Leuconostoc mesenteroides* fermentation

**Unreviewed discovery brief for [#948](https://github.com/ChemE-as-Code/process-library/issues/948) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**. **ASSUMED** marks a proposed modelling choice, **OPEN** a missing number or a pending decision. Every balance below is our own arithmetic from the stated sources.

## Answer

- **Product:** spray-dried **clinical dextran 40**, the injectable-grade α-(1→6)-glucan sold as a pharmacopoeial active ingredient and excipient. The European Pharmacopoeia grade is specified at **weight-average molar mass 35,000–45,000**, with the high 10% fraction at most 110,000 and the low 10% fraction at least 7,000 (8); USP sets the same window with Mn 16,000–30,000 and dispersity 1.4–1.9 (9). A plant operating this route sells 360 of its 600 t/a under the name dextran 40, but to the Chinese Pharmacopoeia and at a window shifted 3,000 lower (28) — the same product family, **not** the grade selected here.
- **Reference route:** batch fermentation of a **sucrose medium at about 100 g/L** by *L. mesenteroides* NRRL B-512, which secretes dextransucrase and builds the polymer outside the cell; **ethanol precipitation** of the native polymer, **partial acid hydrolysis** to cut the native chain into the clinical range, decolorisation and deionisation, **fractional ethanol precipitation** to the dextran 40 window, and drying, with the ethanol recovered by distillation. This is both what the European Medicines Agency states as the regulatory route (10) and, step for step, the train an operating Chinese plant declares in 2024 (28).
- **Main result:** 1 t of dried dextran 40 needs **3.64 t of sucrose** and releases **1.72 t of fructose** into the mother liquor, with **0.55 t of low-molar-mass dextran** leaving as an off-cut and **0.37 t of sucrose** going to cell metabolism (*calculated* from a chain of three sourced yields). A 1954 industrial patent puts the sucrose demand at **6.03 t/t** instead (3); both are printed below. Ethanol circulates at **6.4–16.1 t per tonne of product** with a make-up loss of **0.45–1.13 t/t** (28) — far below the 54.5 t/t a 1946 patent's ratio would give, and the single most important correction in this brief.
- **Deployment of the route: the issue's "unverified" flag can be lifted.** Shandong Jinyang Pharmaceutical, Jinyang Road 1, Gaoqing Economic Development Zone, Zibo, declares a dextran line approved in 2018 for **1,500 t/a** and running at **600 t/a** in its February 2024 environmental impact report, with the approved and actual figures tabulated side by side and the shortfall attributed to weaker demand (28). That report also gives the plant's ethanol balance, its process train and its waste streams. It is the only document found anywhere that states a dextran capacity in mass units.
- **Deployment of the selected grade: still unverified, and it is a different question.** The Zibo plant's declared standard is the Chinese Pharmacopoeia, 2015 edition, Part II; its dextran 40 window is 32,000–42,000 and its specification carries no endotoxin or sterility test, and nothing in the report says the product is for injection (28). So that plant demonstrates the **commercial route at scale as a GMP active ingredient**, not compliance with the Ph. Eur./USP injectable grade this brief selects. The only evidence for that grade is a company claim without a tonnage: Pharmacosmos asserts it is the sole FDA- and EMA-approved maker of dextran 40 and 70 active ingredients (11), and publishes the Ph. Eur. limits it applies (8). **Tonnage evidence and grade-compliance evidence come from two different companies and do not overlap anywhere.**
- **Recommendation:** **worth a process entry**, on the Zibo plant as the route-and-scale case and the open patent and thesis literature for the balance, with the Ph. Eur. grade carried as the product specification and the gap between the two stated in the entry. One gap blocks a Tier-1 entry: the report's raw-material consumption table, which would give the sucrose demand, did not survive text extraction and needs the rendered PDF.

**Why this variant.** Every source agrees on the chemistry: dextransucrase transfers the glucosyl half of sucrose onto a growing α-(1→6) chain and releases the fructose (1, 2, 29). Routes differ in whether the enzyme works inside a live culture or cell-free, and in how the native polymer — which starts at a molar mass of order 10⁷ (7) — is cut down to a saleable window. Whole-cell batch fermentation is the only variant any producer, regulator or permit describes as commercial (10, 16, 17, 28). For the finishing step, ethanol fractionation was the documented industrial practice in 1982 (7) and is still what the 2024 Zibo permit describes (28), so it carries the reference case — notwithstanding that the one named EU/US-approved producer claims a process with no organic solvents at all (20).

## Boundary and product

| Decision | Reference case |
| --- | --- |
| Product | Dried clinical dextran 40 powder, pharmacopoeial grade, in drums |
| Specification | Ph. Eur.: Mw 35,000–45,000; high 10% fraction Mw ≤ 110,000; low 10% fraction Mw ≥ 7,000; nitrogen-containing substances ≤ 110 ppm N; methanol ≤ 0.05% and ethanol or other solvents ≤ 0.5%; loss on drying ≤ 7.0%; sulphated ash ≤ 0.3%; specific rotation +195 to +201° (8). USP adds Mn 16,000–30,000, Mw/Mn 1.4–1.9, sulfate ≤ 0.03%, pH 4.5–7.0 (9). |
| Other grades of the same name | The Zibo plant's dextran 40 is specified to the Chinese Pharmacopoeia, 2015 edition, Part II: Mw **32,000–42,000**, high 10% fraction ≤ 120,000, low 10% fraction ≥ 5,000 (28). The window is **the same 10,000 wide but shifted 3,000 lower** than Ph. Eur. and USP, so material between 32,000 and 35,000 is saleable there and out of specification here; the two fraction limits happen to match USP exactly. Its dextran 20 is 16,000–24,000, and its dextran 70 is given as 64,000–76,000 as a product property with no standard attached and no row in the quality table at all (28). |
| Organism | *L. mesenteroides* NRRL B-512 or a substrain, fixed by the regulatory route statement (10) and named generically in the Zibo report (28). Its dextran is about 95% α-(1→6) with the balance α-(1→3) and α-(1→4) branches (16). |
| Feeds | Sucrose, yeast extract and peptone or casein hydrolysate, dipotassium phosphate, sodium chloride, trace manganese and iron salts, water |
| Other inputs | Hydrochloric or sulfuric acid for hydrolysis, alkali for neutralisation, activated carbon, ion-exchange regenerants, ethanol make-up, steam, cooling water, electricity, clean air |
| Out | Dried dextran 40 and the other molar-mass grades; a fructose-bearing alcoholic mother liquor; a low-molar-mass dextran off-cut; spent broth solids and cells; spent decolorising carbon; stills bottoms; dryer exhaust |
| Inside | Medium make-up and sterilisation, seed train, batch fermentation, precipitation of native dextran, acid hydrolysis, decolorisation and deionisation, fractional precipitation, powder blending, drying and packing, ethanol recovery by distillation, anaerobic treatment of the organic effluent |
| Outside | Sugar manufacture, nutrient manufacture, ethanol manufacture, iron-dextran and dextran-sulfate derivatisation, cross-linked gel media (Sephadex, Cytodex), and all infusion-solution filling — the polymer maker and the infusion maker are different companies (11, 18, 19) |
| Basis | **1 t of dextran 40 on the dried basis**, steady state. At the Ph. Eur. limit of 7.0% loss on drying the packaged mass is up to 1.075 t (*calculated* from (8)). |
| Capacity and site | Shandong Jinyang Pharmaceutical, Gaoqing, Zibo: **1,500 t/a approved (2018), 600 t/a actual (2024)**, split 200 dextran 20, 360 dextran 40 and 40 dextran 70 at the actual rate (28). Batch size 0.5 t. The site makes active ingredients under a class-D GMP clean area for the refining steps, with blending, drying and packing in a separate GMP workshop (28) — but to the Chinese grades above, so the capacity is evidence for the route and not for this product. A site making the Ph. Eur. grade at a known capacity is **OPEN**. |

```text
  nutrients, salts                       sterile air
        |                                     |
 sucrose|        water                        v
   |    v          |     +------------------------+
   +--->[medium make-up]-+-->[ seed train ]--> [ BATCH FERMENTER ]
            |                                  ~100 g/L sucrose
         clean steam                           25-28 C, 24-48 h
                                                     |
                                   broth: native dextran + fructose + cells
                                                     |
            ethanol, aqueous ----------->  [ PRECIPITATION ]
                                                 |         |
                               native dextran <--+         +--> mother liquor
                                     |                           (fructose,
                   acid ---> [ ACID HYDROLYSIS, ~85 C ]            mannitol,
                                     |                             lactate, cells)
                   alkali -> [ NEUTRALISE, CARBON, ION EXCHANGE ]      |
                                     |                                v
            ethanol, aqueous -> [ FRACTIONAL PRECIPITATION ]    [ ETHANOL
                              |        |          |              RECOVERY
             high cut --------+        |          +---> low cut   STILLS ]
             (back to hydrolysis)      |                (off-cut)   |  |
                                       v                    ethanol-+  +-> bottoms
                            [ CONCENTRATE, BLEND, DRY, MILL ]  back
                                       |
                                       v
                             DEXTRAN 40, Mw 35,000-45,000
```

## Routes and demonstrated scale

| Route | Evidence of scale | Use here |
| --- | --- | --- |
| **Whole-cell batch fermentation of sucrose by *L. mesenteroides*, then ethanol precipitation, acid hydrolysis and fractional ethanol precipitation** | **Shandong Jinyang Pharmaceutical, Gaoqing, Zibo: 1,500 t/a approved by permit 淄环审[2018]16号 of 12 April 2018, self-accepted June 2018, against 600 t/a actually produced as reported in February 2024 (28).** One production line, 0.5 t per batch, grades 20, 40 and 70 to the Chinese Pharmacopoeia. Its declared sequence — batching, seed culture, fermentation, precipitation and extraction, hydrolysis, decolorisation, fractional extraction, powder blending and drying, packing — matches the open literature step for step. Also the route EMA states for every dextran medicine in the EU (10) and the one two open-access reviews call commercial (16, 17). | **Reference route, and the evidence of its commercial scale.** Not evidence for the selected grade |
| Same route, to the Ph. Eur. and USP injectable grade | Pharmacosmos A/S, Holbæk, asserts in an EMA consultation that it is the only FDA- and EMA-approved maker of dextran 40 and 70 active ingredients and excipients (11) and publishes the Ph. Eur. limits it applies (8). **No capacity, output or vessel figure of any kind**; its Danish environmental approvals are public but were unreachable from here. | **Grade evidence, with no scale.** The selected specification rests on it |
| Same route, fermentation only | Largest openly documented vessel: a **200 L fermentor** giving about 42.5% of the sucrose as dextran in 24–30 h (5). Strain surveys at 20 g/L sucrose give 72–82% of the glucosyl theory for B-512-type strains (29) and 0.35 kg/kg (74% of theory) in a 1.2 L bioreactor (6). | Yield basis |
| Same route, 20 wt% sucrose medium, no recycle of the off-cuts | A 1954 patent describes a 16–40 h batch at 23–27 °C and states a final yield of hydrolysed dextran of about 35% of theory (3). No rate, vessel or site. | Alternative yield basis, printed below |
| **Cell-free dextransucrase on sucrose with an added primer** | Worked examples only, at 10% sucrose and 40 units/mL, 16 °C, 16–24 h (4). One Chinese supplier, Herbon International Polysaccharide Biotechnology (Heyuan), advertises an enzymatic route and holds an active US drug master file for dextran 1 filed in June 2026 (15, 26), but publishes no scale and does not say the enzyme is cell-free. A 2019 eco-design study models an in-vitro enzymatic route in detail but is not openly licensed and its background is a licensed database, so nothing is taken from it (30). | **Laboratory only.** Not chosen. Its published fractionation yields are nevertheless the best available (4). |
| **Fractionation by ethanol precipitation** (the finishing step that sets the molar mass) | A 1982 thesis sponsored by a UK pharmaceutical maker sets out the then-current industrial sequence as five successive alcohol stages and gives its split: of 100 parts of hydrolysate, 55 clinical dextran, 15 very-high-molar-mass returned to hydrolysis, 30 very-low-molar-mass off-cut (7). The Zibo plant still runs ethanol in 2024, with a tabulated ethanol balance and **no methanol at all** (28). | **Reference finishing step** |
| **Fractionation by gel-permeation chromatography and ultrafiltration** | Pilot work in the same thesis, 0.4–0.9 m² of membrane: chromatography removed 15–20% of the feed as the high cut and ultrafiltration 25–40% as the low cut, with yields the author calls similar to the alcohol route (7). Pharmacosmos states a manufacturing process without organic solvents (20), which points this way, and one Chinese supplier advertises ultrafiltration (26) — neither publishes a balance. | **Unquantified.** A real alternative, not a replacement yet |
| **Acceptor reaction with added sugars for low-molar-mass grades** | Named in the licensed encyclopedia record only. Dextran 1 (Mw 850–1150) exists as a USP monograph (9) and has an active US drug master file (15), so the grade is sold; no open plant evidence of how. | Out of scope for dextran 40 |
| Dextran as a sugar-mill contaminant, recovered from cane juice | A 1946 patent proposes it and claims 1 lb of gum per 2 lb of sucrose (1) — essentially the stoichiometric ceiling, so read as a claim and not an operating yield. No plant found. | Rejected |

**What the Zibo report settles, and what it does not.** It is the one source with both an approved capacity and an actual output, clearly labelled as such, and it kills the suggestion that ethanol fractionation is obsolete. Three things it does not do. It does **not** give the sucrose consumption: the raw-material table exists in the document but its body did not survive text extraction, so the single number a Tier-1 entry most needs is still **OPEN** pending the rendered PDF. It does **not** size the dextran fermenters — the only vessels dimensioned, six of 26 m³, belong to the amino-acid workshop, and the largest vessel it mentions anywhere is a 40 m³ precipitation tank without saying which product it serves. And it does **not** show the selected grade being made: its quality table cites the Chinese Pharmacopoeia 2015 Part II, puts dextran 40 at 32,000–42,000, lists no endotoxin or sterility test for either dextran grade — the ornithine hydrochloride beside it does carry an endotoxin limit marked for injection use — and never says the dextran is for injection or for export (28). Reading its 1,500 and 600 t/a as capacity for Ph. Eur. dextran 40 would be a category error.

**Everything else published about plants is a derivative or a dead end.** **Dextran Products Limited, 421 Comstock Road, Scarborough, Toronto**, acquired by BioSpectra in August 2023 (13), reports a **nameplate of up to 11,000 L/week of 10% and 20% iron dextran solution and 500 kg/month of dextran sulphate**, against an actual 10,000 L/week in the year to January 2008 and **6,000 L/week** in the year to January 2010 (12) — litres of a derivative, not tonnes of polymer, and no filing after May 2010. The **BioSpectra Dextran Powder MW 10,000** named in the issue is finished at Bangor, Pennsylvania (13). **Cytiva Sweden AB, Uppsala** holds a court permit for at most **250 t/a of organic chemicals** (2020), but its own application describes dextran there as a *purchased raw material* for gel matrices with no fermentation (14), so that ceiling is not dextran capacity. A **250 t/a dextran active-ingredient project** at Xi'an Wanlong Pharmaceutical (Yangling, Shaanxi), approved November 2017 and accepted August 2021, appears in a Chinese water-bureau document that is a scan without a text layer, so the figure could not be read from the document itself (23) — unverified. The Danish environmental approvals for **Pharmacosmos A/S, Rørvangsvej 30, Holbæk** and **pK Chemicals A/S, Køge** exist and are public but were unreachable from here; they remain the best unexploited source for a European tonnage.

**Who is registered to make it.** The US drug master file list current to 30 September 2026 carries one active file for **dextran powder** (Pharmacosmos, filed 2006) and one for **dextran 1** (Herbon International, filed 2026); the other active dextran files are all for iron dextran (15). Pharmacosmos asserts in an EMA consultation that it is the only FDA- and EMA-approved maker of dextran 40 and 70 active ingredients and excipients, and that it sells no finished medicines of its own (11). Historic, now inactive files include Dextran Corporation (1952), Pharmacia, Fisons (dextran 40 and 70 powder, 1968) and Pfeifer and Langen (1975) — a record of how few primary producers there have ever been.

## Balance per tonne of dried dextran 40

The chain has three yields and one stoichiometry. Molar masses are the library registry's: sucrose 342.297 and glucose 180.156 g/mol, so the anhydroglucose unit in the polymer is **162.141 g/mol** and the split is exact.

**Stoichiometry** (1, 2, 29). Each sucrose gives one glucosyl unit to the chain and releases one fructose:

```text
n C12H22O11  ->  (C6H10O5)n  +  n C6H12O6
   sucrose        dextran        fructose
```

The theoretical dextran yield is therefore 162.141 / 342.297 = **0.4737 kg per kg of sucrose**, equivalently **47.4 wt%** — the figure a 1954 patent states independently as about 47% of the original sucrose weight (3), and the basis a 1953 strain survey uses for its own percentages (29). A 1953 USDA patent reports that the fructose released matched the theoretical amount for the sucrose taken (2), so the transglucosylation itself runs clean; what does not is that part of the sucrose feeds the cells instead.

**Sourced yields.**

| Step | Yield | Status |
| --- | --- | --- |
| Fermentation, native dextran on sucrose charged | **0.425 kg/kg**, that is 89.7% of theory, at about 100 g/L sucrose in a 200 L fermentor (5) | *calculated* from (5); 200 L, the largest open scale |
| Recovery of native dextran by ethanol precipitation | **1.00** | **ASSUMED**; (1) calls two volumes of 95% alcohol complete precipitation, (28) gives no recovery |
| Acid hydrolysis | mass conserved to 0.15%, but fed 1.18× the fresh polymer because the high cut returns | *calculated*, see below |
| Fractionation to the dextran 40 window | **0.647 kg/kg of native dextran**: 55 parts product and 30 parts low off-cut per 85 parts of fresh polymer, the 15 parts of high cut being returned to hydrolysis (7) | *calculated* from (7) |
| **Overall** | **0.275 kg of dried dextran 40 per kg of sucrose**, 58.1% of theory | *calculated* |

**The fermentation yield is at the optimistic end of the literature.** Three independent sources now bracket it, and they agree once the medium strength is matched: at 20 g/L sucrose a 1953 survey of *L. mesenteroides* strains found 72–82% of the glucosyl theory for the three B-512-type strains it tested (29) and a 2001 bioreactor run gave 0.35 kg/kg, 74% of theory (6); at 100 g/L the same 2001 work gave 0.45 kg/kg, 95% of theory (6), against the 0.425 kg/kg, 89.7%, of the 200 L fermentor (5). The yield rises with the medium strength up to a limit, and the reference takes the middle of the two figures at 100 g/L. The 1953 survey warns that its own percentages over-read, because gum dried at 55 °C stays hydrated — one strain exceeded 100% of theory — so 72–82% is itself an upper reading (29).

**The high cut recirculates, so the hydrolyser is not fed the fresh polymer alone.** The fractionation returns 15 of every 100 parts of hydrolysate to hydrolysis (7). At steady state the hydrolyser therefore passes **1,818 kg per tonne of product** — the 1,545 kg of fresh native polymer plus **273 kg of returned high cut**, a recycle ratio of 0.176 on the fresh feed — and the fractionation train sees the same 1,818 kg. Equivalently, the hydrolyser throughput is the product divided by the 0.55 single-pass yield of (7). **Every acid, alkali and salt figure below is on that 1,818 kg, not on the 1,545 kg**; the balance table above is unaffected, because the recycle is internal to the loop and crosses no battery limit.

**Hydrolysis adds almost no mass.** Cutting a native chain of order 10⁷ (7) down to a product of number-average molar mass 23,000 — the middle of the USP window (9) — creates about 43.5 mol of chain ends per tonne of product, each consuming one water molecule, so the product gains **0.78 kg/t**. Counting the off-cut too, at an **ASSUMED** number-average molar mass of 5,000, the uptake is about **2.8 kg**, 0.15% of the polymer through the hydrolyser. It is dropped from the table either way (*calculated*).

### Main balance

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Sucrose | 3,636 | Dextran 40, dried | 1,000 |
| Peptone or casein hydrolysate | 36 | Low-molar-mass dextran off-cut | 545 |
| Dipotassium phosphate | 36 | Fructose, in the mother liquor | 1,717 |
| Sodium chloride | 36 | Products of the sucrose taken by the cells | **374, OPEN** |
| Yeast extract | 18 | Cells, nutrient residues, salts | **126, OPEN** |
| Water, acid, alkali, ethanol make-up | **OPEN** | Water, stills bottoms, dryer exhaust | **OPEN** |
| **Total of the sourced lines** | **3,762** | **Total of the sourced lines** | **3,762** |

**Closure residual: 0 kg, and it is not a check.** The 374 kg of sucrose and the 126 kg of nutrient residue are both by-difference terms, written so that the table closes. The sourced lines alone — 3,636 kg of sucrose against 1,000 + 545 + 1,717 = 3,262 kg — leave a **374 kg deficit on sucrose, 10.3% of the feed**, which is exactly the sucrose the fermentation does not transglucosylate. The three yields in the chain, 0.425, 1.00 and 0.647, come from three different decades and three different plants, so the table is a construction and not a reconciliation. The nutrient lines are the upper end of the medium of (5) at the reference broth volume.

How the sucrose divides (*calculated*):

- **3,262 kg is transglucosylated**, 89.7% of the feed, giving 1,545 kg of glucosyl units in the native polymer and releasing **1,717 kg of fructose**. These two sum to the sucrose exactly, because 162.141 + 180.156 = 342.297.
- **374 kg is consumed otherwise** — biomass, lactic and acetic acid, carbon dioxide, leucrose and levan. The acid is what drives the broth pH down during the batch (16). Its split is **OPEN**: the one survey that followed the sugar through a ten-day fermentation measured titratable acidity only, and quantified neither lactate, acetate, ethanol nor carbon dioxide (29).
- Of the 1,545 kg of native polymer, **1,000 kg leaves as product and 545 kg as the low off-cut**; the high cut, 273 kg at steady state, recirculates to hydrolysis and crosses no battery limit.

**One independent check exists, on the fructose.** A 2001 laboratory batch co-reports dextran and mannitol: at pH 6.0 and 100 g/L sucrose the yields were 0.45 and 0.35 kg per kg of sucrose, and the authors attribute the mannitol to reduction of the released fructose (6). Mannitol is 182.172 g/mol against the 162.141 of a glucosyl unit, so the ceiling on the mannitol-to-dextran mass ratio is 1.124; the observed 0.35/0.45 = 0.78 is **69% of that ceiling**. On the same ratio this plant's 1,717 kg of fructose would leave as about **1,202 kg of mannitol and 529 kg of unreduced fructose** (*calculated* from (6), **ASSUMED** transferable to the reference broth). A 1953 survey supports the direction: the strains that consumed the most invert sugar were the ones that crystallised mannitol out of their liquors (29). The fructose stream is therefore not inert sugar syrup — most of it is chemically changed, and the reducing equivalents come from oxidising the rest. A 1946 patent concentrated the liquor and sold it as levulose syrup after recovering the lactic acid as zinc lactate (1); that is the only disposal route any source names, and the Zibo plant instead sends its organic effluent to an anaerobic digester and flares the methane (28).

### The competing yield, and why the two differ by 1.7

| Basis | kg product per kg sucrose | Sucrose per tonne |
| --- | ---: | ---: |
| This brief: 0.425 fermentation (5) × 0.647 fractionation with the high cut recycled (7) | 0.275 | **3.64 t** |
| 1954 patent, stated end to end: 35% of a theory it puts at 47% (3) | 0.166 | **6.03 t** |

The 1954 chain is 40% worse. Three differences are visible in the sources: it ferments at **20 wt% sucrose** rather than about 10% (3 against 5), it names **no recycle** of the off-cuts, and it may count hydrolysis and clean-up losses that the 1982 fractionation balance excludes. Both figures should stand; 3.64 t/t is a floor and 6.03 t/t is the only end-to-end number an industrial document states. **The Zibo report would settle it** — a dextran plant of 600 t/a would buy either about 2,180 or about 3,620 t/a of sucrose on the two bases, a difference no raw-material table could hide (28).

### The sucrose concentration is the main lever, and it has a cliff

Broth volume per tonne of product falls with the medium strength, but the yield collapses above about 180 g/L:

| Sucrose in the medium | Dextran yield on sucrose | Sucrose per tonne | Broth per tonne |
| ---: | ---: | ---: | ---: |
| 20 g/L (6) | 0.35 | 4.42 t | 221 m³ |
| 100 g/L (6) | 0.45 | 3.43 t | 34 m³ |
| **100 g/L (5), the reference** | **0.425** | **3.64 t** | **36 m³** |
| 180 g/L (6) | 0.38 | 4.07 t | 23 m³ |
| 200 g/L (6) | 0.15 | 10.3 t | 52 m³ |
| 300 g/L (6) | 0.02 | 77 t | 258 m³ |

All *calculated*; the yields at 20–300 g/L are from a 1.2 L bioreactor (6), the 100 g/L reference from a 200 L one (5), and no plant datum confirms any of them. The practical window is **100–180 g/L** and the optimum sits at the edge of a cliff: between 180 and 200 g/L the reported yield falls by a factor of 2.5, which no source explains beyond broth viscosity, and a 1958 study independently reports the yield falling above 15% sucrose (5). The reference deliberately takes the conservative side. A flowsheet must treat the medium strength as a decision with a documented downside, not a free parameter.

**This is consistent with the one plant batch size on record.** At the reference strength, the 0.5 t batch of the Zibo line (28) needs about 1.82 t of sucrose in roughly **18 m³ of broth** (*calculated*) — which would fit a vessel of the 26 m³ class the same report dimensions for its amino-acid workshop. That is a coincidence of magnitudes, not evidence: the report does not size the dextran fermenters (28).

### Ethanol: the plant figure, and why the patent ratio is wrong

The Zibo report tabulates an ethanol balance for each of its three products. For dextran it gives an **annual consumption of 680 t, a circulating throughput of 9,645 t, and 80 cycles of a 120 t inventory**, recovered in a continuous tray column rated 10 t/h and a batch packed column of 2 t per charge, returning about 95% ethanol with less than 0.6% ethanol in the stills bottoms. It uses **no methanol** (28). Normalising is ambiguous because the report does not say whether the ethanol balance describes the 600 t/a actual output or the 1,500 t/a approved capacity, so both are printed:

| Item, per tonne of product | On 600 t/a actual | On 1,500 t/a approved | Status |
| --- | ---: | ---: | --- |
| Ethanol circulating through all precipitation stages | 16.1 t | 6.4 t | *calculated* from (28) |
| Ethanol make-up, that is the net loss | 1.13 t | 0.45 t | *calculated* from (28) |
| Floor on the stills duty: one vaporisation of the circulating ethanol | 13.5 GJ | 5.4 GJ | *calculated*, 38.56 kJ/mol at 351.5 K (24) |
| Ethanol lost to the product | ≤ 5 kg | ≤ 5 kg | Ph. Eur. limit of 0.5% (8), an upper bound |
| Actual reboiler duty, vent losses | **OPEN** | **OPEN** | |

**The 1946 patent's ratio cannot be what a plant uses.** Two volumes of 95% alcohol per volume of broth (1) would put **54.5 t of ethanol** per tonne of product through the first precipitation alone — three to eight times the plant's whole circulating inventory across every stage. A vessel check says the same thing: 0.5 t of product comes from about 18 m³ of broth, and the patent ratio would add 36 m³ of alcohol to it, whereas the plant's own ratio adds 4–10 m³, and the largest vessel the report mentions is a 40 m³ precipitation tank (28). **The plant figure is used; the patent ratio is recorded as an upper bound for complete precipitation.** A 1953 USDA table shows why the patent over-reads: 91% of the dextran from a 100 g/L sucrose synthesis already precipitates at 36% ethanol (2), well short of the two volumes "for complete precipitation".

Even on the plant's own numbers the ethanol loop is the largest energy item, and its 0.45–1.13 t/t of make-up is a real purchase — about half to one and a half times the product mass. It is why the 1982 author calls ethanol a fire hazard and very expensive to recover and was testing membranes (7), and why the solvent-free claim of the one named EU/US-approved producer (20) matters: it would remove this loop and replace it with an unquantified membrane and chromatography train.

### Hydrolysis, neutralisation and the ash limit

The reference conditions are **pH about 1.04 at 85 °C for 35–40 min**, then alkali to pH 6.8–7.0 while hot, activated carbon and ion exchange (3); the Zibo train has the same hydrolysis and decolorisation steps in the same order (28). The acid demand follows from the pH, the dilution and the recycle-corrected throughput of 1,818 kg:

| Item, per tonne of product | Value | Status |
| --- | ---: | --- |
| Polymer through the hydrolyser, fresh plus recycled high cut | 1,818 kg | *calculated* from (7) |
| Hydrolysis volume at an **ASSUMED** 100 g/L of dextran | 18.2 m³ | **ASSUMED** concentration; neither (3) nor (28) gives one |
| Hydrochloric acid to pH 1.04 (0.0912 mol/L) | 60 kg | *calculated* from (3) |
| Sodium hydroxide to pH 6.9 | 66 kg | *calculated* |
| Sodium chloride so formed | 97 kg | *calculated* |
| Spent decolorising carbon | 53 kg | *calculated* from (28), site-wide over three products, so an upper bound for dextran |

**The recycle costs reagent.** Ignoring it would understate the acid, the alkali and the salt by 18%, because the returned high cut is re-acidified and re-neutralised on every pass. Two things would reduce that: hydrolysing the high cut in a separate, smaller step at its own concentration, as a 1955 patent does for the cell-free route (4), or neutralising less deeply between passes. Neither is documented for the fermentation route, so the figures above take the whole loop through one hydrolyser at one pH — the conservative reading.

**That salt cannot stay in the product.** The Ph. Eur. sulphated-ash limit of 0.3% caps the ash at 3 kg/t (8), so deionisation must remove at least **96.9%** of the 97 kg — which is why both the 1954 patent and the 1982 flowsheet put ion exchange between hydrolysis and drying (3, 7). The regenerant demand and the resulting brine are **OPEN**, and they scale with the assumed hydrolysis concentration: at 50 g/L the salt load doubles.

**The nitrogen limit bites the same way.** The medium carries 36 kg of peptone and 18 kg of yeast extract per tonne of product, about 5.4 kg of nitrogen at an **ASSUMED** 10 wt% N. The Ph. Eur. limit of 110 ppm N caps the product at 0.11 kg (8), so **over 98% of the medium nitrogen must leave with the liquors** — a constraint on the alcohol washes and the carbon treatment, not a free pass.

### Drying

The thesis concentrates to **250–300 g/L before the spray dryer** (7); the Zibo train dries after a powder-blending step and does not say how (28). At 275 g/L and an **ASSUMED** solution density of 1.1 kg/L, 1 t of solids arrives in 3.64 m³ carrying **3.0 t of water**.

| Item | Value | Status |
| --- | ---: | --- |
| Water evaporated | 3.0 t/t | *calculated* from (7) |
| Latent heat floor, 2.442 MJ/kg at 25 °C | 7.3 GJ/t | *calculated* (25) |
| Fuel at an **ASSUMED** 4.0 MJ per kg evaporated | 12.0 GJ/t | **ASSUMED**, the figure of [#714](714-guar-gum.md); `bioethanol-1` measures 3.1 MJ/kg on its dryer |
| Electricity, exhaust, product fines | **OPEN** | |

The product may leave with up to 7.0% water within the specification (8), so the figures above, which are for the dried basis, overstate the duty by up to 7%.

### Site utilities and effluent at the reference plant

These are **site-wide over three products** — dextran 600, hydroxyproline 250 and ornithine hydrochloride 3 t/a actual — so they bound dextran rather than measure it. Dextran is 70% of that tonnage (28).

| Item, whole site | Value |
| --- | ---: |
| Fresh water | 128,544 m³/a |
| Steam, design | 137.4 t/d, with 14,874 of 18,591 t/a of condensate returned |
| Electricity | 5.10 GWh/a |
| Cooling water | 800 m³/h, blowdown 96 m³/d |
| Purified water | 25,334 m³/a |
| Process wastewater generated, of which waste ethanol | 84,938 m³/a, 25,416 t/a |
| Process wastewater discharged | 74,389 m³/a, measured at 366 m³/d |

The treatment train is screening, equalisation, hydrolytic acidification, primary settling, an internal-circulation anaerobic reactor, three-stage anoxic-oxic, and three settling stages, uprated from 600 to 800 m³/d in 2020 (28). One internal consistency point is worth recording: the **25,416 t/a of waste ethanol stream exceeds the 12,346 t/a of ethanol circulating across all three products**, so that stream is an aqueous liquor of roughly half alcohol by mass — which is what a precipitation mother liquor should be, and what the stills are fed (*calculated* from (28)).

### What the data do and do not show

- **Only the plant-level figures come from an operating dextran plant.** The capacity, output, grade split, ethanol balance, process train and waste streams are from a 2024 permit document (28). Every yield in the balance is from a 200 L fermentor in 1958 (5), a 1982 thesis describing someone else's plant (7), a 1954 patent (3) or a 1946 one (1).
- **The two yield chains disagree by 1.7 and neither can yet be audited.** The one table that would settle it is in (28) and was not readable.
- **The reference finishing step is current after all.** The 1982 thesis was already replacing alcohol with membranes, and the licensed encyclopedia record says the same, but the 2024 Chinese permit describes an ethanol loop with no membranes and no methanol (28). The solvent-free claim of (20) is a third, unexplained practice. All three should be treated as live.
- **The fructose co-product has no sourced outlet.** 1.72 t/t leaves with the mother liquor, most of it probably as mannitol (6). A 1946 patent sold it as levulose syrup (1); the Zibo plant appears to digest it (28). Whether it is a product or an effluent decides whether this process has one product or three, and with it the whole allocation question.
- **One regulatory document contradicts two pharmacopoeias.** An EMA guideline lists dextran 70 at an average relative molar mass of about 60,000 (10), against 64,000–76,000 in the applied Ph. Eur. limits (8) and 63,000–77,000 in USP (9). It reads like a repeat of the dextran 60 line. The pharmacopoeial figures are used here.
- **The grade name is not one specification, and the scale evidence is for the other one.** Ph. Eur. and USP put dextran 40 at 35,000–45,000 (8, 9); the Chinese Pharmacopoeia grade the plant with the tonnage makes is 32,000–42,000 (28). A library entry must name which pharmacopoeia its product meets, and must not borrow the capacity of a plant making the other. The shift also moves the fractionation cut: the 0.647 yield used in the balance is from a thesis aimed at a dextran 40 of about 40,000 with 85% between 12,000 and 98,000 (7), so it is the yield of the selected grade, and the yield to a window 3,000 lower is **OPEN** — probably higher, since more of a hydrolysate lies below the cut than above it.
- **Nothing was found on the fermenter itself.** Aeration, agitation of a broth that becomes very viscous, the heat of fermentation and the sterilisation duty are all **OPEN**; the last is the shared service of [#1460](1460-bioprocess-medium-cip-sip.md).
- **A batch count does not reconcile with one line.** At 0.5 t per batch, 600 t/a is 1,200 batches and the approved 1,500 t/a is 3,000, against a fermentation the literature puts at 24–48 h (3, 5). The "one production line" of (28) must therefore hold several fermenters in parallel, and the report does not say how many.

## Library overlap

Checked against `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/mappings.yaml` on **29 December 2026**.

**No library process makes dextran, `coverage.yaml` has no entry for it, and `chemicals/chemicals.yaml` has no `dextran` slug.** This brief describes a way to close that gap; it does not close it.

| Library item | Role | What it means here |
| --- | --- | --- |
| `sucrose` in `chemicals/chemicals.yaml` | Feed, registered | Exists with CAS 57-50-1 and 342.297 g/mol. No new chemical is needed for the feed. |
| `sucrose` in `lci/mappings.yaml` | Feed, weakly backed | Its only open target is a global-mean cane-sugar climate footprint, climate change only, with no agricultural inventory, serving `monoclonal-antibody-1` feed:SUCF. At 3.64 t of sucrose per tonne of product a dextran entry would be by far the library's largest sucrose consumer and would make that proxy the dominant term in its footprint. **It would close a real feed gap, but it would expose the sucrose background before it fixes it.** |
| [`lactic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lactic-acid-1/DESIGN.md) | Nearest fermentation neighbour | Sugar in, polymer-grade acid out, at 1.77 kg of glucose per kg. Its medium, sterilisation and effluent accounting are the closest template for a dextran folder. Lactic acid is also a by-product of this fermentation (16). |
| [`bioethanol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/bioethanol-1/DESIGN.md) | Precipitant supplier, and a dryer datum | Sells anhydrous fuel ethanol, 71,300 t/a. The make-up a dextran plant needs is 0.45–1.13 t per tonne of product (28), so a 600 t/a plant would buy 270–680 t/a — a real but small link. Its DDGS dryer is the library's one measured drying figure, 3.1 MJ per kg of water evaporated. |
| [`bioethanol-sugarcane-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/bioethanol-sugarcane-1/DESIGN.md) | Sugar-side neighbour | Already handles glucose and fructose as one lump in its vent and flue-gas templates, so the registry's silence on fructose has a precedent to break. |
| [Xanthan gum (#713)](713-xanthan-gum.md) | Closest analogue | The same train: fermentation, alcohol precipitation, pressing, drying, closed solvent recovery. Its distinction between **net** and **circulating** water and alcohol is adopted here unchanged, and a dextran folder should reuse its recovery section. The difference is that xanthan is sold as the whole polymer and dextran as a cut of it, so dextran carries a fractionation train xanthan does not. |
| [Gellan gum (#717)](717-gellan-gum.md) | Same pattern | Another alcohol-recovery polysaccharide; the same reusable section. |
| [Guar gum (#714)](714-guar-gum.md) | Drying precedent | Source of the ASSUMED 4.0 MJ per kg evaporated used above. |
| [Citric acid (#923)](923-citric-acid.md) | Fermentation precedent | Purchased sugar in, crystalline product out, with a named site; the model for how to write an unreserved fermentation candidate. |
| [Bioprocess medium, CIP and SIP (#1460)](1460-bioprocess-medium-cip-sip.md) | Shared service | Medium make-up, sterilisation and cleaning stay in the consuming entry for now; a dextran folder would carry its own block on that pattern. |
| [Anaerobic wastewater pretreatment](https://github.com/ChemE-as-Code/process-library/blob/main/processes/anaerobic-wastewater-pretreatment-1/DESIGN.md) | Effluent service | The Zibo plant's organic effluent goes to an internal-circulation anaerobic reactor with a flare (28); this entry is the library's existing treatment of that duty. |
| [Vaccine manufacture (#1611)](1611-vaccine-manufacture.md) | Downstream consumer | Buys dextran microcarriers (Cytodex 1) and records about 21.6 kg per batch as solid waste with no sourced route. A dextran producer would be upstream, though the bead is a cross-linked derivative and not this product. |
| `glucose`, `beet-molasses` in `lci/mappings.yaml` | Alternative feeds | Both are mapped. Neither is the feed here: dextransucrase needs the glycosidic energy of sucrose, so glucose cannot substitute. |
| `fructose`, `mannitol`, `dextran` | **Absent from the registry** | All three would be new chemicals: the product, the main co-product and its reduction product. The co-product stream is larger than the product. |
| `ethanol`, `lactic-acid` in `chemicals/chemicals.yaml` | Registered | The precipitant and a by-product both already exist. |

## Open points

- **OPEN:** any site making **Ph. Eur. or USP dextran 40** at a stated capacity or output. The plant with the tonnage makes the Chinese Pharmacopoeia grade and shows no injectable specification (28); the company claiming the EU and US approvals publishes no tonnage (11). Until these meet, the selected grade has a specification but no demonstrated scale, and the route has a demonstrated scale but at another specification.
- **OPEN:** the fractionation yield to the Ph. Eur. window rather than to the Chinese one, and whether the off-cut split changes with it.
- **OPEN, and it blocks a Tier-1 entry:** the sucrose consumption of the reference plant. Table 2.1-4 of (28) carries it, but the body of that table did not survive text extraction; the rendered PDF would give it, and with it the choice between 3.64 and 6.03 t of sucrose per tonne.
- **OPEN:** the number and volume of the dextran fermenters at the reference plant, and therefore the batch structure behind 1,200 to 3,000 batches a year on "one line" (28).
- **OPEN:** which fractionation technology an EU- or US-approved plant runs. (20) claims no organic solvents; (7) balances an alcohol train and calls membranes its replacement; (28) still runs alcohol in 2024.
- **OPEN:** the fate of 1.72 t/t of fructose, and whether its mannitol fraction is a product, a digester feed or an effluent.
- **OPEN:** the split of the 374 kg/t of sucrose the cells take — biomass, lactate, acetate, CO₂, leucrose, levan. The one survey that followed it measured titratable acidity only (29).
- **OPEN:** ethanol ratios stage by stage through the fractionation (7), the reflux the recovery stills need, and vent losses.
- **OPEN:** whether the returned high cut is hydrolysed in the main hydrolyser or in a separate step of its own. The reference takes the first, which costs 18% more acid, alkali and salt than the fresh feed alone would; a 1955 patent hydrolyses the high cut separately in the cell-free route (4), and no source says what the fermentation route does.
- **OPEN:** dextran concentration during hydrolysis, and with it the acid, alkali and ion-exchange regenerant demand and the brine.
- **OPEN:** fermenter aeration, agitation power for a strongly non-Newtonian broth, heat of fermentation, and sterilisation duty.
- **OPEN:** utilities attributable to dextran rather than to the whole Zibo site, whose steam, power and water cover three products.
- **OPEN:** world production volume. No trade statistic resolves dextran: US customs classify it under the shared HS line 3913.90 for other polysaccharides and their derivatives (22). The market-report figures found are paywalled, mutually inconsistent and were not used.
- **OPEN:** whether the low-molar-mass off-cut, 0.55 t per tonne of product, has a market. (4) recycles its tails as primer in the cell-free route; no source says what the fermentation route does with them. At the Zibo plant the three grades share one line, so some of the off-cut may simply be another grade.
- **Not assessed:** sterility and cross-contamination control, endotoxin limits and their consequences for equipment, fire and explosion hazard at a 120 t ethanol inventory (28), and the property model — no vapour-liquid equilibrium or viscosity data for dextran, ethanol and water were found in open sources.

**Next deliverable:** the raw-material consumption table of (28), read from the rendered PDF. With the sucrose figure the reference case becomes a sourced plant balance rather than a chain of historical yields, and a process folder is justified. Equal priority, because it closes the other half of the gap: the Danish environmental approval for Pharmacosmos at Rørvangsvej 30, Holbæk — public, but unreachable from here — which would put a tonnage behind the Ph. Eur. grade this brief selects and may describe the solvent-free route of (20). Until one of those two documents is read, the entry has a sourced specification and a sourced scale that belong to different products.

## Source register

Patents were read as published full text, the thesis and the 1953 survey as open repository and archived copies, and regulatory documents as their issuing authority's PDF. The Chinese report was read in Chinese through a text proxy, its figures checked against the tables that carry them. Facts and numbers are restated in our own words; **no table, figure, flowsheet or monograph text is reproduced.** The two flow diagrams in (7) and the monograph wording of (8) and (9) are deliberately not copied: the flowsheet above is drawn from our own description of the sequence, and only the limit values of the monographs are used.

1. [US 2,392,258](https://patents.google.com/patent/US2392258A/en), Owen and Owen, 1946. Page 1 for the stoichiometry and the 1 lb per 2 lb yield claim; page 3 for the 2:1 ratio of 95% alcohol to broth, the alcohol distillation, the zinc-lactate and levulose-syrup recovery, and the analysis of a spray-dried crude gum.
2. [US 2,660,551](https://patents.google.com/patent/US2660551A/en), Koepsell, Tsuchiya and Hellman, US Department of Agriculture, 1953. Example 1 for the enzyme-production medium and for the finding that the fructose released matched theory; Table I for the cumulative ethanol-precipitation profile against synthesis strength.
3. [US 2,687,368](https://patents.google.com/patent/US2687368A/en), Stoycos, Commonwealth Engineering Company of Ohio, 1954. Column 1 for the 16–40 h batch at 23–27 °C and the target molar-mass band; Example I and claim 1 for the hydrolysis conditions and their ranges; column 3 for the 47% theoretical and 35%-of-theory yields and for isopropanol precipitation and spray drying.
4. [US 2,726,985](https://patents.google.com/patent/US2726985A/en), Hellman, Tsuchiya, Rogovin, Jackson and Senti, US Department of Agriculture, 1955. Example I and claim 2 for the cell-free conditions; Tables I, III and IV for the bulk and fractional methanol precipitation yields; column 2 for the recycle of heads and tails.
5. Shinoda, A. (1958) "Studies on dextran fermentation", [*Journal of General and Applied Microbiology* 4(2), 85–101](https://www.jstage.jst.go.jp/article/jgam1955/4/2/4_2_85/_article), free access. Abstract: the 200 L fermentor, the 24–30 h peak, the yield of about 42.5% of the sucrose, the medium, and the fall in yield above 15% sucrose. The PDF is a scan without a text layer; only the abstract was read.
6. Yoo, Kim and Day (2001) "Co-production of dextran and mannitol by *Leuconostoc mesenteroides*", [*Journal of Microbiology and Biotechnology* 11(5), 880–883](https://koreascience.kr/article/JAKO200111920911767.pdf), free PDF. Page 880 for the medium, Table 1 on page 882 for the dextran and mannitol yields against pH and sucrose, pages 880 and 882 for the attribution of the mannitol to the released fructose. A 1.2 L bioreactor.
7. Vlachogiannis, G. J. (1982) *Dextran polymer fractionation by production scale chromatography and ultrafiltration*, PhD thesis, University of Aston in Birmingham, [open repository copy](https://publications.aston.ac.uk/id/eprint/10190/1/Vlachogiannis_G._J._1982_reduced.pdf). Section 1.0 for the native and hydrolysate molar masses and the cost and fire objections to ethanol; section 7.1 for the dextran 40 target; section 7.3 for a real hydrolysate's dispersity; section 10.0 and its figures for the industrial alcohol split, the chromatography and ultrafiltration selectivities, and the 250–300 g/L spray-dryer feed. Work sponsored by a pharmaceutical maker; the figures are the author's drawings of a plant he does not name. **Its diagrams are not reproduced.**
8. Pharmacosmos A/S batch release certificates, [Dextran 40 EP, specification 40012](https://dextran.com/media/dextran-40-ep_40012_new.pdf) and [Dextran 70 EP, specification 40014](https://dextran.com/media/dextran-70-ep-40014.pdf). Used only as the openly published statement of the European Pharmacopoeia limits the producer applies; the Ph. Eur. text itself is licensed and was not read.
9. United States Pharmacopeia monographs for [Dextran 40](https://www.drugfuture.com/Pharmacopoeia/USP35/data/v35300/usp35nf30s0_m23770.html), [Dextran 70](https://www.drugfuture.com/pharmacopoeia/usp35/data/v35300/usp35nf30s0_m23855.html) and [Dextran 1](https://www.drugfuture.com/pharmacopoeia/usp35/data/v35300/usp35nf30s0_m23750.html), USP35-NF30 (2012), as reproduced by a third-party host. Limit values only. The current official text is subscriber-only and was not read; the limits must be re-checked against a current edition before any process entry cites them.
10. [EMA/CHMP/187129/2016](https://www.ema.europa.eu/en/documents/scientific-guideline/information-package-leaflet-regarding-dextrans-used-excipients-medicinal-products-human-use_en.pdf), *Information for the package leaflet regarding dextrans used as excipients in medicinal products for human use*, adopted 12 December 2024. Section 1.2 for the route statement and the European Pharmacopoeia molar masses; section 2.2 for metabolism.
11. [EMA/CHMP/429695/2019](https://www.ema.europa.eu/en/documents/comments/overview-comments-received-information-package-leaflet-regarding-dextrans-used-excipients-medicinal-products-human-use-ema-chmp-187129-2016_en.pdf), overview of comments on (10), dated 12 December 2024, pages 3–4. Pharmacosmos's own statement that it is the only FDA- and EMA-approved manufacturer of dextran 40 and 70 active ingredients and excipients and markets no finished medicines. A company assertion published by EMA, not an EMA finding.
12. Polydex Pharmaceuticals Limited annual reports on Form 10-K, [year to 31 January 2008](https://www.sec.gov/Archives/edgar/data/0000317158/000120445908000873/polydex10k.htm) and [year to 31 January 2010](https://www.sec.gov/Archives/edgar/data/317158/000120445910000960/form10k.htm), Item 2. Nameplate of up to 11,000 L/week of iron dextran and 500 kg/month of dextran sulphate, against an actual 10,000 and 6,000 L/week respectively. The last 10-K was filed in May 2010.
13. BioSpectra Inc., [corporate overview](https://www.biospectra.us/corporate-overview) for the Scarborough and Bangor sites, and [supply chain statement for Dextran Powder MW 10,000, revision 1, 13 June 2025](https://www.biospectra.us/media/rhhhsocn/supply_chain_statement_dextran_powder_mw_10-000_gmp_v1.pdf) for the manufacturing location of the grade named in the issue.
14. Uppsala kommun, Miljö- och hälsoskyddsnämnden, [opinion of 11 June 2025 on Cytiva Sweden AB's application for a time-limited derogation](https://www.uppsala.se/contentassets/50c1ba7db8c44f0a8a8516b1055d43f8/11.-yttrande-over-ansokan-om-tidsbegransad-dispens-enligt-industriutslappsforordningen-for-cytiva-sweden-ab-bolanderna-12-6.pdf), in Swedish, with the company's application annexed. The permit ceiling of at most 250 t/a of organic chemicals (judgment M 1141-19 of 18 November 2020), the declining volatile-organic-compound conditions, and the description of dextran and agarose as the raw materials of about fifty base matrices.
15. US Food and Drug Administration, [list of drug master files](https://www.fda.gov/drugs/drug-master-files-dmfs/list-drug-master-files-dmfs), third-quarter 2026 file, content current 13 October 2026, covering filings to 30 September 2026. The active and inactive dextran entries and their holders.
16. Dahiya and Nigam (2023) "Dextran: a microbial exopolysaccharide", [*Applied Sciences* 13(22), 12526](https://www.mdpi.com/2076-3417/13/22/12526), open access. Section 2 for the linkage composition of NRRL B-512F dextran; section 4.2 for the batch culture and the lactic-acid pH fall.
17. Díaz-Montes (2021) "Dextran: sources, structures and properties", [*Polysaccharides* 2(3), 554–565](https://www.mdpi.com/2673-4176/2/3/33), CC BY 4.0. The statement that industrial dextran comes from culture of NRRL B-512 on sucrose, and the 10–20% sucrose optimum.
18. [LMD in dextrose and LMD in sodium chloride (dextran 40) injection, Hospira](https://labeling.pfizer.com/ShowLabeling.aspx?id=5407), structured product label last published 25 May 2026, found by a full DailyMed search for dextran. The only dextran plasma-expander infusion still marketed in the United States; no dextran 70 infusion remains there.
19. [RescueFlow solution for infusion](https://docetp.mpa.se/LMF/RescueFlow%20solution%20for%20infusion%20PL_09001bee83959cdb.pdf), Swedish Medical Products Agency leaflet, revised 5 June 2024. Dextran 70 at 60 g/L with hypertonic saline; marketing authorisation in Denmark, manufacture in France — the polymer maker is neither.
20. Pharmacosmos A/S, [dextran.com](https://dextran.com/about-dextran/) and its [manufacturing facilities page](https://www.dextran.com/about-dextran/manufacturing-facilities), read 29 December 2026: the fermentation route of sucrose media by *L. mesenteroides* B512F, and the claim of a manufacturing process meeting cGMP without the use of organic solvents. A producer self-description with no number.
21. Pharmacosmos, [groundbreaking press release of 6 October 2025](https://pharmacosmos.com/news-media/news-press/pharmacosmos-breaks-ground-on-major-expansion) and [annual report press release of 1 July 2026](https://pharmacosmos.com/news-media/news-press/pharmacosmos-holding-annual-report-2025-26). About DKK 300 million of investment, 5,200 m² of laboratories and offices and a 1,400 m² warehouse to mid-2027, and group revenue of DKK 3,827 million for the year to 30 April 2026. No production volume in either.
22. US Customs and Border Protection ruling N092744 (2010), classifying dextran under heading 3913.90 for other natural polysaccharides and their derivatives. Cited for the absence of a dextran-specific trade statistic, not for any volume.
23. Yangling water bureau, [soil and water conservation document](https://swj.yangling.gov.cn/upload/swj/2022/01/14/202201140907492593.pdf) covering a 250 t/a dextran active-ingredient project of Xi'an Wanlong Pharmaceutical, approval of 28 November 2017 and acceptance of 5 August 2021. **Unverified:** the PDF is a scan without a text layer and the capacity figure could not be read from the document itself.
24. [NIST Chemistry WebBook, ethanol, phase change data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64175&Mask=4). Enthalpy of vaporisation 38.56 kJ/mol at 351.5 K, credited to Majer and Svoboda (1985).
25. [CoolProp](https://github.com/CoolProp/CoolProp), water, enthalpy of vaporisation at 298.15 K, 2.442 MJ/kg. MIT licence. The same value and use as [#714](714-guar-gum.md).
26. Herbon International Polysaccharide Biotechnology (Heyuan) Company, supplier self-description on a third-party catalogue host, claiming an enzymatic synthesis route and ultrafiltration. Corroborated as a dextran supplier only by its active US drug master file for dextran 1 in (15). No scale.
27. [Ullmann's Dextran](https://doi.org/10.1002/14356007.a08_449.pub2) and the Kirk-Othmer treatment of microbial polysaccharides, licensed discovery pointers only. Not consulted for any value, and nothing is taken from them. The issue's cross-reference notes that the article covers acceptor-steered low-molar-mass grades, continuous processes and immobilised dextransucrase, none of which the open sources above quantify.
28. Shandong Jinyang Pharmaceutical Company, environmental impact report for the hydroxyproline and other biological active-ingredient revamp project, public-consultation draft, prepared by Qingdao Standard Henry Environmental Technology Research Institute, **February 2024**, in Chinese, 407 pages. Issued by the Zibo ecology and environment bureau at `epb.zibo.gov.cn`; the host refuses connections from outside China, and the text was read through a public text proxy. Table 2.1-2 for the approved 1,500 t/a against the actual 600 t/a and the 0.5 t batch, tables 2.1-3 and 2.1-7 for the grade split and the process sequence, section 2.1.6 for the product description and its molar-mass ranges, **table 2.1-8 for the product quality standards**, section 2.2.1.1 for the ethanol balance and its recovery columns, sections 2.1.7.6 and 2.1.7 for the active-ingredient classification and the GMP clean areas, and the wastewater, solid-waste and utility sections for the figures used above. Approval 淄环审[2018]16号 of 12 April 2018. Table 2.1-8 attributes both dextran grades to the national quality standard of the 2015-edition pharmacopoeia, part II, and gives dextran 40 as Mw 32,000–42,000 with the 10% high fraction not above 120,000 and the 10% low fraction not below 5,000; it has no row for dextran 70, whose 64,000–76,000 appears only as a product property in section 2.1.6, and no endotoxin or sterility row for either dextran. **The raw-material consumption table (2.1-4) did not survive text extraction and was not read.**
29. Giglio and McCleskey (1953) "The fermentation of sucrose by *Leuconostoc mesenteroides*", *Journal of Bacteriology* 65(1), 75–78, read from an [archived copy](https://web.archive.org/web/20200509234534id_/https://jb.asm.org/content/jb/65/1/75.full.pdf) of the publisher's free PDF. Tables 1 and 2 on page 77 for dextran as a percentage of the glucosyl theory and invert sugar remaining, by strain and day; the summary on page 78 for the 72–82% band, for the hydration artefact that lets one strain exceed 100%, and for the link between invert-sugar consumption and mannitol. Acidity is plotted, not tabulated, so no acid or gas figure is available from it.
30. Ahmadi, Severac, Monties, Claverie, Remaud-Simeon, Moulis and Tiruta-Barna (2019) "An eco-design approach for an innovative production process of low molar mass dextran", *Green Chemistry* 21(16), 4512–4531, DOI [10.1039/C9GC01583C](https://doi.org/10.1039/C9GC01583C); author copy deposited as hal-04335208. **Not used.** The deposit carries the repository's hosting authorisation and no open licence, and its inventory is built on a licensed background database, so neither its results nor its figures may enter this library. It is recorded here because it is the only detailed process inventory that exists for any dextran route, and because it models an in-vitro enzymatic route with no conventional-fermentation comparison, so it would not answer this brief's question even if it could be used.
