# 3,3'-Dichlorobenzidine dihydrochloride: chloronitrobenzene to pigment intermediate

[Issue #868](https://github.com/ChemE-as-Code/process-library/issues/868) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Unreviewed discovery brief. No process ID, tier or maturity is claimed.

**Recommendation: model the catalytic-hydrogenation route to 3,3'-dichlorobenzidine dihydrochloride (DCB·2HCl),
batch alkaline hydrogenation of 2-chloronitrobenzene followed by acid rearrangement and salt crystallisation.**
Benzidine itself, the compound the encyclopedia record is named after, is **not** the reference product: its
production and use at work is prohibited in the EU above 0.1 % w/w [13, Annex III], so it cannot carry a published
reference design. DCB is the diphenyl base that is still made at scale, and it is sold as the dihydrochloride.

- Two reduction routes are in commercial use. A Chinese patent names **zinc dust, formaldehyde–hydrazine hydrate
  and catalytic hydrogenation** as the industrial methods, with zinc and the formaldehyde route dominant in China
  around 2004 [5, §Background]. A US agency profile still describes **zinc dust with caustic soda** as the
  commercial route [11, §5.2.1]. Catalytic hydrogenation is the route with **sourced plant-scale evidence**:
  approved lines of 1,000–5,000 t/a with their own hydrogen supply [9, 10].
- One tonne of salt needs **about 1,150 kg of 2-chloronitrobenzene at the 84 % synthesis yield** of a 30,000 t/a
  Chinese design basis [8, Table 2-6]; the stoichiometric floor is 966 kg (*Calculated*).
- **The acid is an inventory, not a consumption.** The rearrangement circulates roughly **1.8 t of H₂SO₄ per tonne
  of salt** ([1, claim 5], *Calculated*), while the cited plant buys only 50 kg/t of fresh acid [8, Table 2-6].
  Whether that acid is reconcentrated or discarded decides the whole waste-water picture, and the two sources
  disagree: one route description reports **7 t of acidic effluent per tonne of product at 32–40 % H₂SO₄** [7].
- **Containment is part of the process, not an add-on.** DCB and its salts are OSHA-regulated carcinogens above
  1.0 % in a mixture, with regulated areas, closed systems and decontamination written into the rule [12].

**ASSUMED** marks our own choices, *Calculated* marks arithmetic on this page, and **OPEN** marks what we could not
source. Numbers in brackets point to the [sources](#sources). Patent passages are located by column, as printed on the scan; line numbers were not legible in the machine-read text, so none are given.
The Ullmann record named in #868 is cited only as the coverage record; no text, table, figure or value from it is
used here.

## Product, basis and boundary

| Item | Basis | Status |
|---|---|---|
| Product | 3,3'-Dichlorobenzidine dihydrochloride, white to off-white crystalline powder | [8, §1.3.3] |
| CAS | 612-83-9 (dihydrochloride); 91-94-1 (free base) | [2, p. 1]; [11, §5.2.1] |
| Formula, molar mass | C₁₂H₁₀Cl₂N₂·2HCl, 326.05 g/mol; free base C₁₂H₁₀Cl₂N₂, 253.13 g/mol | [8, §1.3.3] |
| Form at the gate | Filter cake, **6–8 wt% residual moisture** in the reference example | [1, Example] |
| Assay | Diazo value 77.8 % on the free base, dried salt | [1, Example] |
| Functional unit | **1 t of DCB·2HCl as filtered and washed, moisture included** | **ASSUMED** |
| Feed | 2-Chloronitrobenzene (ONCB), ≥ 99 % | [7]; library co-product is 99.2 % [L1] |
| Inside the boundary | Reduction, phase split, o-chloroaniline wash, rearrangement, salt precipitation, filtration, solvent recovery, acid handling, waste gas and waste water pretreatment | Defined |
| Outside | ONCB, hydrogen, caustic, HCl and H₂SO₄ manufacture; catalyst manufacture; diazotisation to pigments (#1209) and azo dyes (#863) | Defined |
| Scale | 4,000 t/a as four 1,000 t/a lines [9]; 5,000 t/a approved at a second site [10] | Sourced |
| Operating hours | 7,200 h/a, four shifts | [8, §1.1.7] |

**Free base ↔ dihydrochloride.** 326.05 / 253.13 = 1.288, so 1 t of free base is 1.288 t of salt and 1 t of salt
holds 776.4 kg of free base (*Calculated*). The patent's diazo value of 77.8 % therefore equals 100.2 % of the
theoretical free-base content of the dry salt, 77.64 % (*Calculated*) — the dry salt in that example is
essentially pure, and the 6–8 % moisture is separate from the assay.

**Why the salt and not the free base.** The commercial form is the dihydrochloride, because it is the more stable
of the two [11, §5.2.1], and the rearrangement delivers a mineral-acid salt anyway [1, Abstract]. The free base
would need an extra alkaline liberation, filtration and drying step and is not modelled.

### The title compound, benzidine, and the other derivatives

| Compound | Status in this brief | Reason |
|---|---|---|
| **Benzidine** (92-87-5) and its salts | **Out of scope** | EU: production, manufacture and use at work prohibited above 0.1 % w/w [13, Annex III]; placing on the market above 0.1 % also restricted [14, entry 13]. A derogation exists for production and earliest possible use *as an intermediate in a single closed system*, by individual authorisation [13, Art. 9(2)] — a licensing decision, not something a published reference design can assume |
| **3,3'-Dichlorobenzidine** (91-94-1) and its dihydrochloride | **Reference product** | Still produced and traded: 1–10 million lb/a US production plus imports reported for 2012–2015, 2.62 kt imported in 2018 from India and China [11, §§5.2.1–5.2.2]; it is the parent of the diarylide yellow pigments |
| **o-Tolidine** (3,3'-dimethylbenzidine, 119-93-7) | Out of scope, same flowsheet | Made from o-nitrotoluene by the same alkaline reduction (zinc dust, electrolytic or catalytic) and acid rearrangement [15, §1.6]; no library producer of o-nitrotoluene |
| **o-Dianisidine** (3,3'-dimethoxybenzidine, 119-90-4) | Out of scope | Same sequence from o-nitroanisole; no library producer |
| Tetrachlorobenzidine, benzidine carboxylic and sulfonic acids, tetraaminodiphenyl | Out of scope | No open process source found |

DCB is itself a restricted aromatic amine: it is listed among the amines whose release from azo colourants is
restricted in the EU [14, Appendix 8 No. 10], it is a US "13 carcinogens" substance [12], and NTP lists it and its
dihydrochloride as reasonably anticipated to be human carcinogens [2, p. 1]. **Being modellable is not being
permissible**: any real project needs its own legal review in its own jurisdiction.

## Routes and commercial evidence

All routes share the same two reactions: alkaline reduction of ONCB to 2,2'-dichlorohydrazobenzene (DHB), then
acid-catalysed benzidine rearrangement of DHB to DCB, isolated as a salt.

| Reduction route | What the sources show | Demonstrated scale | Decision |
|---|---|---|---|
| **Catalytic hydrogenation**, noble metal + quinone co-catalyst, aqueous caustic + aromatic solvent | 84 % DHB and 10 % o-chloroaniline on ONCB, 60 °C, 3→6 bar, 5 h, catalyst reused ≥ 10 times, dechlorination ≤ 4 % with Pd and ≤ 0.7 % with sulfited Pt [3, Examples 1–3] | A 1,100 lb-ONCB batch (about 500 kg) run repeatedly, 20 h at 65–70 °C and 2.3 bar(a) [4, Example 2]; plant lines of 1,000 t/a with a 1,000 Nm³/h hydrogen plant beside them [9, 10] | **Reference** |
| Hydrogenation with a hydrogen-donating solvent (tetralin) | 91.5 % DHB, 7.5 % o-chloroaniline, 0.8 % dechlorination, 5 h; claims lower hydrogen use after the first batch because the solvent carries hydrogen | 1 L autoclave, 315 g ONCB [6, Example 1 and comparative example] | Variant worth a sensitivity case |
| Hydrogenation over a base-metal (nickel) catalyst | 70–80 % DHB, 40–50 °C, 0.6 MPa, 10–15 h; catalyst reused > 20 times; also run in a three-reactor cascade | 1 L batch and a 3 × 1 L cascade [5, Examples 1–2] | Not selected: lower yield |
| **Zinc dust with caustic soda** | Named as *the* commercial route by a US agency profile; the hydrazo compound is then rearranged with dilute HCl or H₂SO₄ [11, §5.2.1]. Named as a main industrial method in China [5, §Background] | **OPEN** — no open flowsheet, no stoichiometric or sludge data found | Not selected; see below |
| Formaldehyde–hydrazine hydrate | Named as a main industrial method in China [5, §Background] | **OPEN** | Not selected |
| Electrochemical reduction | **OPEN** — only secondary indications of laboratory work were found; no primary source was read for this brief | **OPEN** | Not selected |

**Why not zinc, although a profile calls it the commercial route.** The zinc route consumes zinc dust
stoichiometrically and produces a zinc hydroxide/oxide sludge that must be worked up or returned to a zinc
producer. We found **no open source with the zinc charge, the caustic strength, the sludge quantity or its zinc
content**, so a Tier 2 balance cannot be written for it. The hydrogenation route has a complete, citable chain:
charge, temperature, pressure, time, yield, by-product split and dechlorination [3, 4, 6], a rearrangement example
with acid strength, residence time and overall yield [1], and plant-scale permits [9, 10]. **A patent example is
not commercial evidence**; the commercial evidence here is [4, Example 2] for the batch size and [9, 10] for the
line capacities.

### Rearrangement and isolation

| Option | Conditions | Yield | Source |
|---|---|---|---|
| **Sulfuric acid, continuous cascade, then HCl precipitation** | DHB in solvent naphtha; 62 % H₂SO₄, 6–7 mol per mol DHB; 36–40 °C; 60 min total residence over 3 stirred reactors; dilution to 40 % H₂SO₄, heat to 90–95 °C, phase split, 30 % HCl at 95–110 °C, cool to 30–35 °C, filter, wash to sulfate-free | ≥ 80 % on ONCB; 88–89 % on DHB | [1, Example] |
| Same without the ether-sulfate surfactant | 88 % conversion after reactor 1, 97 % after reactor 2, complete after reactor 3, but the crystal habit flips to microcrystals within 15–20 h and the lines block | — | [1, cols. 3-4] |
| Hydrochloric acid rearrangement of the isolated DHB | 24–26 % HCl, 0–40 °C, 6 h; crude at 95 % purity, then neutralise, redissolve in 5 % HCl at 85–95 °C and re-precipitate with 31 % HCl | Claims > 90 % overall | [16] |
| HCl gas into the organic DHB solution | Salt crystallises out of the solvent; low-viscosity suspension claimed | Claims selectivity 98 %, overall > 95 % | [17] |

The continuous sulfuric-acid cascade [1] is selected because it is the only option whose example gives feed rates,
residence time, acid strength and a yield on both bases, and because the surfactant/viscosity finding [1, cols. 3-4]
is a real operability constraint a design has to answer.

## Reference case, feed to product outlet

1. **Hydrogenation (semi-batch, three-phase).** ONCB, 16–25 % caustic soda, aromatic solvent (solvent naphtha,
   toluene or xylene), hydroxy-anthraquinone co-catalyst at about 0.004 kg per kg ONCB, emulsifier, and
   Pd/C or sulfited Pt/C at a nitro-compound-to-metal weight ratio near 2,500:1. 60 °C, hydrogen raised from 3 to
   6 bar, about 5 h to the end of hydrogen uptake [3, Examples 1–3]. Caustic is charged so that the reaction water
   dilutes it from 16–25 % to 10–15 % [3, cols. 1-2]. Reaction heat: **OPEN**.
2. **Catalyst filtration at 80 °C under nitrogen**, catalyst returned to the next batch, reused ≥ 10 times
   [3, Example 1].
3. **Phase split**; the organic phase holds DHB and o-chloroaniline [3, cols. 3-4].
4. **Acid wash of the organic phase** with 5 % hydrochloric acid, which takes out the o-chloroaniline
   [3, Example 1]. In a plant permit this amine appears as a registered saleable co-product [10].
5. **Rearrangement**, as the table above: 62 % H₂SO₄, 6.1 mol/mol DHB, 36–40 °C, 60 min [1, Example].
6. **Dilution to 40 % H₂SO₄ and heating to 90–95 °C** until everything dissolves, then solvent separation; the
   solvent is redistilled and reused [1, Example].
7. **Salt precipitation** with about 30 % HCl at 95–110 °C, 1.5–2.5 times the stoichiometric amount, cooling to
   30–35 °C, filtration, HCl wash until sulfate-free [1, claims 9–12].
8. **Decolourising carbon** is used in the plant version, 0.189 t per t of product, and leaves as a hazardous
   waste [8, Table 2-6; §6.2.2].
9. **Spent acid work-up**: the patent points to conventional acid reconcentration and reuse [1, cols. 5-6]. The cited
   plant buys 50 kg of 98 % H₂SO₄ per tonne [8, Table 2-6], which only makes sense with reconcentration.
10. **Waste gas**: in one permitted plant the toluene-rich vent goes through membrane separation, three-stage
    caustic scrubbing and an RTO with carbon injection, bag filter, SCR and a final caustic wash; the acid vent
    gets two-stage caustic scrubbing; the dust vent a bag filter [9].
11. **Waste water**: Fenton oxidation plus triple-effect evaporation of the high-salt stream in that plant [9].
    Another plant reports the DCB workshop effluent at COD ≈ 10,000 mg/L and ammonia-N ≈ 6,800 mg/L, 88 m³/d,
    treated physico-chemically and then biologically [8, Table 4-1].

## Screening balance

### Theoretical minimum

2 C₆H₄ClNO₂ + 5 H₂ → C₁₂H₁₀Cl₂N₂(hydrazo) + 4 H₂O, then an intramolecular rearrangement (no mass change), then
salt formation with 2 HCl. Per tonne of **free base** (*Calculated*): 1,244.8 kg ONCB, 39.8 kg H₂, 284.7 kg water
out. Per tonne of **dihydrochloride** (*Calculated*): **966.4 kg ONCB, 30.9 kg H₂, 223.7 kg HCl in, 221.0 kg water
out**; in 1,221.0 kg, out 1,221.0 kg.

### At the sourced yield

The 30,000 t/a design basis consumes 1.150 t of ONCB per tonne of salt and states a synthesis yield of 84 % on
ONCB [8, Table 2-6]. That is consistent: 966.4 / 0.84 = 1,150.5 kg (*Calculated*). The patent route reports
≥ 80 % on ONCB for the rearrangement stage counted back to the nitro compound [1, Example], so 84 % is at the
optimistic end of what the open sources support. **Whether the plant figure is gross or assay-corrected is not
stated — treat it as gross.** The patent's own yield is "of theory", with the product's diazo value quoted
separately [1, Example], so that one is effectively assay-backed.

| In, per t of salt | kg | Source |
|---|---:|---|
| 2-Chloronitrobenzene | 1,150.5 | [8, Table 2-6]; *Calculated* check above |
| Hydrogen | 40.0 | [8, Table 2-6] — 1.29 × the stoichiometric 30.9 (*Calculated*) |
| Caustic soda, as 100 % | 213.9 | [8, Table 2-6]: 171 flake + 0.30 × 143 liquid |
| Sulfuric acid, as 100 % (make-up) | 49.0 | [8, Table 2-6]: 0.98 × 50 |
| Hydrogen chloride, as 100 % | 440.7 | [8, Table 2-6]: 0.30 × 1,469 |
| Water entering with that acid | 1,028.3 | *Calculated* from the same line |
| Toluene (make-up) | 50 | [8, Table 2-6] |
| Activated carbon | 189 | [8, Table 2-6] |
| Nitrogen | 73 | [8, Table 2-6] |
| Process water | 4,000 | [8, Table 2-6] |
| **Total in** | **7,234.4** | |

| Out, per t of salt | kg | Source |
|---|---:|---|
| DCB·2HCl, moisture included | 1,000 | basis |
| o-Chloroaniline, sold | 97.2 | [10]: 486 t/a registered against 5,000 t/a DCB |
| Reaction water | 248.5 | *Calculated*: 221.0 on the product path + 27.5 on the o-chloroaniline path |
| Spent decolourising carbon (dry basis **ASSUMED**) | 189 | [8, §6.2.2] |
| Nitrogen vent | 73 | inlet nitrogen leaves |
| Toluene, to vent treatment or effluent | 50 | make-up implies an equal loss |
| **Accounted out** | **1,657.7** | |
| **Residual, not accounted** | **5,576.7** | **OPEN** |

**The residual is not fitted to zero and is not small.** It is the spent acid, the neutralisation salt and the
process water: about 4 t/t of water enters as such, 1.03 t/t more with the hydrochloric acid, and 313 kg/t of
sodium chloride would form if all the caustic ended up neutralised (*Calculated*). Two sourced anchors bracket
it — 7 t/t of acidic effluent at 32–40 % H₂SO₄ and 3–4 % HCl on one route description [7], and 88 m³/d from a
30,000 t/a workshop on the other [8, Table 4-1], which is roughly 1 t/t at 7,200 h/a (*Calculated*) and therefore
**an order of magnitude apart**. Settling this is the first Tier 2 task.

### Acid and hydrogen inventories

- **Rearrangement acid.** 6.1 mol H₂SO₄ per mol DHB [1, Example; claim 5 gives the 6-7 mol range] is **1,835 kg of H₂SO₄ per tonne of salt**
  (*Calculated*). Against 49 kg/t of make-up [8], the acid loop turns over about 37 times per pass of product;
  the reconcentration duty, not the acid purchase, is what matters.
- **Precipitation acid.** 1.5–2.5 × stoichiometric HCl [1, claim 10] is 335–559 kg/t (*Calculated*). The plant's
  440.7 kg/t [8] sits inside that band — an independent cross-check of two unrelated sources.
- **Hydrogen.** The plant's 40 kg/t against the 30.9 kg/t floor (*Calculated*) is consistent with the by-product
  spectrum: o-chloroaniline takes 3 H₂ per mol (4.6 kg/t at 97.2 kg of amine, *Calculated*), dechlorination and
  solvent hydrogenation take the rest. One patent reports the hydrogen draw falling to about theory from the
  second batch when a hydrogen-donating solvent is used [6].

### By-products

| Stream | Quantity per t of salt | Source |
|---|---|---|
| o-Chloroaniline | 97.2 kg, sold; patent examples give 7.5–10.8 % of theory on ONCB | [10]; [3, Example 1]; [6, Example 1] |
| Aniline from dechlorination | ≤ 4 % of theory on ONCB with Pd, ≤ 1.7 % with Pt, ≤ 0.7 % with sulfited Pt, ≈ 0.8 % with the tetralin solvent | [3, Examples 1–3]; [6, Example 1] |
| Chloride released by dechlorination | **OPEN** as a quantity; it is titrated in the aqueous phase in the patents and raises the caustic demand | [3, Example 1] |
| Rearrangement isomers and disproportionation products (diphenyline, monocyclic amines) | **OPEN**; the patent only states that they rise with reaction time and viscosity | [1, cols. 1-2] |
| Unidentified organic loss | 51.5 kg, from the design basis's own "impurity loss" line | [8, Table 2-7] |
| Spent Pd or Pt catalyst and spent carbon | Catalyst: **OPEN** (0.15 kg/t of palladium chloride appears as a cost line [8, Table 12-7]); carbon 189 kg | [8] |
| Spent acid and salts | **OPEN**, see the residual above | — |

*Calculated* residual check: at 1,150.5 kg ONCB fed, 7.302 kmol, the product takes 6.134 kmol and
o-chloroaniline 0.762 kmol, leaving 0.406 kmol — 64.0 kg as ONCB — for isomers, dechlorinated products and tar.
That is the same order as the design basis's own 51.5 kg/t impurity loss [8, Table 2-7], from a different source.

**The published balance table does not close as we read it.** Its input lines total about 50 kt/a against about
40 kt/a of outputs for 30,000 t/a of product, and its hydrochloric acid in (8,940 t/a as 100 %) and hydrogen
chloride out (8,074 t/a) cannot both be right against the 223.7 kg/t bound in the salt [8, Table 2-7;
*Calculated*]. We use its per-tonne consumption table, not its balance table, and say so.

### Utilities

| Item | Per t of salt | Status |
|---|---|---|
| Electricity | 500 kWh | [8, §9.5.2] |
| Coal | 1 t | [8, §9.5.2] — implausibly high for this duty; the same table's own total (490.62 kgce) contradicts its line items (*Calculated*: 61.45 + 714 + 0.77 = 776 kgce). **Treat as unresolved** |
| Fresh water | 5 t | [8, §9.5.2] |
| Steam, cooling water, nitrogen, refrigeration | **OPEN** | — |
| Heat of reduction and of rearrangement | **OPEN** | No open value found |

## Library links

| Need | Library entry | Note |
|---|---|---|
| 2-Chloronitrobenzene | [`chloronitrobenzenes-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chloronitrobenzenes-1/DESIGN.md) | Co-product stream OCNP, **99.2 wt% ortho**, 0.7 % para, 0.1 % dinitro, molten, 1.52 t/h [L1]. That meets the ≥ 99 % feed grade one route description names [7]. 1.52 t/h is about 11 kt/a at 7,200 h/a, enough for roughly 9.5 kt/a of DCB salt (*Calculated*) |
| Hydrogen | `hydrogen-1`, `hydrogen-pem-electrolysis-1` | Permitted plants pair a DCB line with a 1,000 Nm³/h hydrogen unit [10] |
| Caustic soda | `chlor-alkali-1` | 213.9 kg/t as 100 % |
| Hydrochloric acid | `hydrogen-chloride-1` | 440.7 kg/t as 100 % |
| Sulfuric acid | `sulfuric-acid-1` | 49 kg/t make-up; the 1.8 t/t loop is internal |
| Residue incineration | `chlorinated-residue-incineration-1` | Candidate outlet for tars and spent solvent |
| **Toluene / xylene / solvent naphtha** | **none** | No library producer of the aromatic solvent |
| **Co-catalyst** (hydroxy-anthraquinone, naphthoquinone) and **Pd/C or Pt/C** | **none** | No library producer |
| **Decolourising carbon** | **none** | 189 kg/t is not a trace input |

**Scope separation.** This brief stops at the isolated salt. Diazotisation and coupling to diarylide pigments
belongs to #1209, azo dyes to #863, and the chloronitrobenzene plant to #1525. The o-chloroaniline co-product
connects to the aniline family but is not a reason to widen the boundary.

## Hazards

**No assurance is made that this process is safe.** The sources show these points, which a Tier 2 entry would have
to address with its own HAZOP:

- **Carcinogenicity of the product.** US federal rules treat 3,3'-dichlorobenzidine and its salts as a regulated
  carcinogen: mixtures above 1.0 % by weight or volume are in scope, work happens in closed systems, isolated
  systems or regulated areas, and employees must wash and shower on exit [12]. NTP lists both the base and the
  dihydrochloride as reasonably anticipated to be human carcinogens [2, p. 1]. Benzidine-based substances are also
  subject to a US significant-new-use rule [18].
- **Benzidine as an impurity and a photodegradation product.** DCB dechlorinates to monochlorobenzidine and
  benzidine on photolysis in water, with a half-life under 10 minutes in sunlight [19, §2.3.1]. Dechlorination
  also happens in the reactor [3]. An effluent and product specification therefore has to look for benzidine
  itself, which carries the 0.1 % EU prohibition threshold [13].
- **Exothermic reduction with a flammable solvent.** Hydrogen at up to 6 bar in a hot aromatic solvent over a
  noble-metal catalyst [3], with the catalyst filtered hot under nitrogen and reused — pyrophoric handling.
- **Unstable intermediates.** The reduction passes through azoxy and azo stages; the co-catalyst's purpose is to
  push them through to the hydrazo compound, and without it the reduction stalls at the azoxy stage until the
  temperature is raised [3, comparative example]. Hydrazo compounds oxidise in air.
- **Operability.** The rearrangement suspension can set solid: in continuous operation without the surfactant the
  crystal habit changes within 15–20 h and the lines block completely [1, cols. 3-4].
- **Waste destruction.** For wastes bearing this compound, US practice names wet air oxidation, chemical or
  electrolytic oxidation, carbon adsorption and incineration for waste water, and **incineration only** for
  non-waste-water [11, §5.2.4].
- **Effluent load.** COD ≈ 10,000 mg/L and ammonia-N ≈ 6,800 mg/L from the DCB workshop in one permit
  [8, Table 4-1]; the other permitted site uses Fenton oxidation plus triple-effect evaporation and an RTO whose
  dioxin limit is set explicitly [9].

## Open points

1. **The aqueous residual**: 7 t/t [7] versus about 1 t/t [8] of acidic effluent. Without this the balance has a
   5.6 t/t hole.
2. **Spent sulfuric acid**: reconcentrated and recycled, or neutralised and discarded? The answer moves both the
   utility and the waste inventory by more than a tonne per tonne.
3. **Reaction heats** of the reduction and the rearrangement, and the reactor cooling duty at 60 °C and 36–40 °C.
4. **Caustic stoichiometry**: the reduction's caustic is partly regenerated as the reaction water dilutes it
   [3, cols. 1-2]; the 213.9 kg/t consumption has not been split into reaction, dechlorination neutralisation and
   final neutralisation.
5. **Catalyst**: metal loading, loss per batch, number of reuses in a plant (as opposed to ≥ 10 in the laboratory
   [3]) and the regeneration route.
6. **Decolourising carbon at 189 kg/t** — is this real plant practice or a conservative permit figure?
7. **Isomer and tar split** of the rearrangement, which the sources leave qualitative.
8. **Solvent inventory and loss**: 50 kg/t of make-up [8] against a large circulating solvent load.
9. **Utilities**: the coal figure is internally inconsistent in its own source; steam, cooling water and nitrogen
   are unsourced.
10. **The zinc and formaldehyde–hydrazine routes** have no open flowsheet at all, although one agency profile
    still calls zinc the commercial route [11].
11. **Yield definition**: whether the 84 % design yield [8] is on a dry, assay-corrected product.

### What a Tier 2 entry would still need

A process ID and `coverage.yaml` entry; chemical records for ONCB, DHB, DCB, DCB·2HCl, o-chloroaniline and the
solvent; a flowsheet with the reduction, phase splits, amine wash, rearrangement cascade, dilution/dissolution,
solvent split, precipitation, filtration and wash; a closed component balance with the recycles torn (solvent,
acid, catalyst); a balance script for the acid reconcentration and the vent treatment; an energy balance once the
reaction heats exist; an LCI with the catalyst and the spent carbon as real inputs, not traces; and a named review.
Because of the carcinogen rules [12, 13], a design review would also have to state the containment concept
explicitly rather than treat it as an add-on.

## Sources

"Read" means the cited passage was opened for this brief on 2026-12-29. Facts are restated in our own words; no
third-party text, table or drawing is reproduced. The Ullmann chapter named in #868 was not used.

| # | Source and passage | Access and reuse |
|---|---|---|
| 1 | [US 5,208,376](https://patents.google.com/patent/US5208376A/en), Hoechst AG, 1993, continuous preparation of 3,3'-dichlorobenzidine dihydrochloride: abstract, description and the Example; claims 9–12 | Public US patent, read. Facts only; no open licence claimed |
| 2 | NTP, [Report on Carcinogens profile: 3,3'-Dichlorobenzidine and Its Dihydrochloride](https://ntp.niehs.nih.gov/sites/default/files/ntp/roc/content/profiles/dichlorobenzidine.pdf), 15th edition, pp. 1–2 | US government work, read |
| 3 | [US 4,217,307](https://patents.google.com/patent/US4217307A/en), Hoechst AG, 1980, 2,2'-dichloro-hydrazobenzene by catalytic reduction with anthraquinone co-catalysts: description and Examples 1–3 with the comparative example | As 1 |
| 4 | [US 3,156,724](https://patents.google.com/patent/US3156724A/en), Sterling Drug Inc., 1964, preparation of 2,2'-dichlorohydrazobenzene: description and Examples 1–2 | As 1 |
| 5 | [CN 1594286 A](https://patents.google.com/patent/CN1594286A/en), 2005, preparation of 2,2'-dichlorohydrazobenzene over a nickel catalyst: background section and Examples 1–2 | As 1; machine translation read alongside the Chinese text |
| 6 | [US 5,808,154](https://patents.google.com/patent/US5808154A/en), Toyo Ink Mfg Co Ltd, 1998, aromatic hydrazo compounds with a hydrogen-donating solvent: description, Example 1 and comparative example 1 | As 1 |
| 7 | Dalian University of Technology, Office of Science and Technology, [technology offer: 3,3'-dichlorobenzidine by hydrogenation](https://scidep.dlut.edu.cn/info/1092/22416.htm) (in Chinese): process conditions, overall yield, acidic effluent quantity and composition, feed grades, equipment list, 100 and 300 t/a investment figures | Public web page, read in the original. Single facts only, in our own words |
| 8 | Ningxia Lanfeng Fine Chemical Co., [feasibility study for a 75,000 t/a fine-chemicals project](https://pdf.dfcfw.com/pdf/H2_AN201203280005081598_1.pdf) (in Chinese, filed 2012): §1.1.7 operating hours, §1.3.3 product specification, §2.3.2 with Tables 2-6 and 2-7 (consumption and balance for 30,000 t/a of DCB salt), §4.2 route and equipment, Table 4-1 effluent, §6.2.2 solid waste, §9.5.2 energy, Table 12-7 cost items | Public filing, read in the original. Facts only; its balance table is reported as inconsistent, not reproduced |
| 9 | Yantai Municipal Government, [EIA pre-approval notice for Shandong Xianqiao New Materials](https://www.yantai.gov.cn/art/2025/3/26/art_43294_3245690.html), 26 March 2025 (in Chinese): phase 1 and 2 each four 1,000 t/a DCB lines, 4,000 t/a output per phase, tank farm, vent treatment train, waste-water treatment | Public government notice, read in the original. Facts only |
| 10 | Taizhou Qianjin Chemical, [EIA report for a DB70 and No. 60 Red revamp](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3519/site/attach/0/db31791b2eee468ea93657b647518c51.pdf) (in Chinese): Tables 3.1-1 to 3.1-3 — 5,000 t/a DCB approved with 486 t/a o-chloroaniline and a 1,000 Nm³/h hydrogen unit, 880.7 t produced in 2022; Table 2.3-7 dioxin limit; Table 3.4-2 hazardous waste | Public EIA document, read in the original. Facts only |
| 11 | ATSDR, [Toxicological Profile for 3,3'-Dichlorobenzidine](https://www.atsdr.cdc.gov/toxprofiles/tp108-c5.pdf), Chapter 5, §§5.2.1–5.2.4 | US government work, read |
| 12 | [29 CFR 1910.1003](https://www.ecfr.gov/current/title-29/section-1910.1003) (13 carcinogens) with [29 CFR 1910.1007](https://www.ecfr.gov/current/title-29/section-1910.1007), which refers 3,3'-dichlorobenzidine and its salts to it: scope at 1.0 % by weight or volume, definitions of closed, isolated and open-vessel systems, regulated-area and decontamination requirements | US government work, read |
| 13 | [Directive 98/24/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:01998L0024-20240408) (consolidated), Article 9 and Annex III: benzidine and its salts prohibited in production, manufacture and use at work above 0.1 % w/w, with the closed-system intermediate derogation | EU law, read. Official text, facts cited |
| 14 | REACH Annex XVII as assimilated in the UK, [entries and appendices](https://www.legislation.gov.uk/eur/2006/1907/annex/XVII): entry 13 (benzidine and its salts, 0.1 % limit for placing on the market) and Appendix 8 No. 10 (3,3'-dichlorobenzidine in the azocolourant amine list) | Open government licence, read. **Point-in-time UK copy**; the current EU consolidated text was not reachable for this brief and should be checked before any compliance claim |
| 15 | IARC, [Some Aromatic Amines, Organic Dyes, and Related Exposures](https://www.ncbi.nlm.nih.gov/books/NBK385437/), Monographs Vol. 99, §1.6: how the diphenyl bases are made (alkaline reduction with zinc dust, electrolytic or catalytic reduction, then acid rearrangement) and their use as azo dye and pigment intermediates | Read. Facts only, in our own words |
| 16 | [CN 101643423 A](https://patents.google.com/patent/CN101643423A/en), 2010, DCB hydrochloride by hydrochloric acid rearrangement: description and its single example | As 1; withdrawn application, so a disclosure and not a right |
| 17 | [CN 104610072 A](https://patents.google.com/patent/CN104610072A/en), 2015, rearrangement with hydrogen chloride gas in organic solvent: abstract, background and stated effects | As 1 |
| 18 | [40 CFR 721.1660](https://www.ecfr.gov/current/title-40/section-721.1660), benzidine-based chemical substances: significant new use reporting, Tables 1 and 2 | US government work, read |
| 19 | Health Canada and Environment Canada, [Priority Substances List assessment report: 3,3'-Dichlorobenzidine](https://www.canada.ca/content/dam/hc-sc/migration/hc-sc/ewh-semt/alt_formats/hecs-sesc/pdf/pubs/contaminants/psl1-lsp1/3-dichlorobenzidine/3-dichlorobenzidine-eng.pdf), 1993: §2.1 identity, properties and production route, §2.3.1 photodegradation to benzidine | Canadian government work, read |
| L1 | Library: `processes/chloronitrobenzenes-1/process/flowsheet.yaml` stream OCNP and `DESIGN.md` | This repository, CC BY 4.0 |
