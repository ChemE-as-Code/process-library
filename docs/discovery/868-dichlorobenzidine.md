# 3,3'-Dichlorobenzidine dihydrochloride: chloronitrobenzene to pigment intermediate

[Issue #868](https://github.com/ChemE-as-Code/process-library/issues/868) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Unreviewed discovery brief. No process ID, tier or maturity is claimed.

**Recommendation: model the catalytic-hydrogenation route to 3,3'-dichlorobenzidine dihydrochloride (DCB·2HCl),
batch alkaline hydrogenation of 2-chloronitrobenzene followed by acid rearrangement and salt crystallisation.**
Benzidine itself, the compound the encyclopedia record is named after, is **not** the reference product: its
production and use at work is prohibited in the EU above 0.1 % w/w [13, Annex III], so it cannot carry a published
reference design. DCB is the diphenyl base that is still made at scale, and it is sold as the dihydrochloride.

- **What is commercially produced and what is only demonstrated are two different lists.** Commercial
  production of the salt is documented at one Chinese site, Taizhou, with 5,000 t/a approved and 880.7 t actually
  made in 2022 [10, Tables 3.1-1 and 3.1-3]; by a national US volume of 1–10 million lb/a reported for the salt
  for 2012–2015 and 2.62 kt imported in 2018 [11, §§5.2.1–5.2.2]; and by an EU high-production-volume listing at
  10–50 kt [15, §1.6]. Two further Chinese projects are **planned capacity, not production**: at Yantai, four
  1,000 t/a lines in each of two phases, 4,000 t/a of salt per phase, whose environmental impact assessment (EIA)
  was approved on 2025-04-02 [20, pp. 1–2] and for which we found no record of construction, a discharge permit or
  operation; and a 30,000 t/a design basis in a filed feasibility study [8]. **Every flowsheet number in this brief, by contrast,
  comes from a patent example at laboratory or pilot scale** — the largest being a 1,100 lb (about 500 kg)
  hydrogenation batch [4, Example 2] and a 2.8 L continuous rearrangement cascade [1, Example]. No open source
  gives a commercial flowsheet with its own balance.
- One tonne of dry salt needs **about 1,150 kg of 2-chloronitrobenzene at the 84 % synthesis yield** of the
  30,000 t/a design basis [8, Table 2-6]; the stoichiometric floor is 966 kg (*Calculated*).
- **The acid is an inventory, not a consumption.** The rearrangement circulates roughly **2.1 t of H₂SO₄ per tonne
  of salt** ([1, col. 3, ll. 30–34; claim 5, col. 5, ll. 39–41], *Calculated* at the patent's own 88–89 % yield on
  DHB), while the cited plant buys only 49 kg/t of fresh acid
  [8, Table 2-6]. Whether that acid is reconcentrated or discarded decides the whole waste-water picture, and the
  sources disagree by an order of magnitude: a university technology offer reports **7 t of acidic effluent per
  tonne of product at 32–40 % H₂SO₄** [7], the design basis about 0.9 t/t [8, Table 4-1].
- **Containment is part of the process, not an add-on.** DCB and its salts are OSHA-regulated carcinogens in
  mixtures **at or above 1.0 %** by weight or volume, with regulated areas, closed systems and decontamination
  written into the rule [12, §1910.1003(a)(2)(ii)].

**ASSUMED** marks our own choices, *Calculated* marks arithmetic on this page, and **OPEN** marks what we could not
source. Numbers in brackets point to the [sources](#sources). Patent passages are located by column and line as
printed on the page scans; a line number can be off by one where a printed number falls between lines of text.
The Ullmann record named in #868 is cited only as the coverage record; no text, table, figure or value from it is
used here. Two of the agency sources restate that record for the production route, which is noted where they are
cited.

## Basis: dry salt, wet cake

This brief counts **one tonne of dry DCB·2HCl** throughout. The product leaves the plant as a filter cake with
**6–8 wt% residual moisture** [1, col. 4, l. 68], so one tonne of dry salt is about **1,075 kg of cake** at an
ASSUMED 7 % (1,064–1,087 kg over the stated range, *Calculated*). The cake moisture appears as its own line in the
[screening balance](#screening-balance) rather than being folded into the product.

The design basis's per-tonne consumption figures [8, Table 2-6] do not state a moisture basis, but its own yield
arithmetic does: it divides 30,000 t/a of product by 326 × 34,500 ÷ 315 = 35,704 t/a of theory [8, §2.3.2, part B],
that is, it equates the product with pure salt of molar mass 326 g/mol. Its figures are therefore **per tonne of
dry salt**, which is how they are used here (*Calculated*). The patent's 77.8 % diazo value is likewise quoted on
the dried salt [1, col. 5, ll. 1–2].

## Product, basis and boundary

| Item | Basis | Status |
|---|---|---|
| Product | 3,3'-Dichlorobenzidine dihydrochloride, white to off-white crystalline powder | [8, §1.3.3] |
| CAS | 612-83-9 (dihydrochloride); 91-94-1 (free base) | [2, p. 1]; [11, §5.2.1] |
| Formula, molar mass | C₁₂H₁₀Cl₂N₂·2HCl, 326.05 g/mol; free base C₁₂H₁₀Cl₂N₂, 253.13 g/mol | [8, §1.3.3] |
| **Functional unit** | **1 t of dry DCB·2HCl** | **ASSUMED** |
| Form at the gate | Filter cake, 6–8 wt% residual moisture, so about 1.075 t of cake per t of dry salt | [1, col. 4, l. 68]; *Calculated* |
| Assay | Diazo value 77.8 % on the free base, dried salt | [1, col. 5, ll. 1–2] |
| Feed | 2-Chloronitrobenzene (ONCB), ≥ 99 % | [7]; library co-product is 99.2 % [L1] |
| Inside the boundary | Reduction, phase split, o-chloroaniline wash, rearrangement, salt precipitation, filtration, solvent recovery, acid handling, waste gas and waste water pretreatment | Defined |
| Outside | ONCB, hydrogen, caustic, HCl and H₂SO₄ manufacture; catalyst manufacture; diazotisation to pigments (#1209) and azo dyes (#863) | Defined |
| Scale | Operating site (Taizhou): 5,000 t/a approved, 880.7 t made in 2022 [10]. Planned site (Yantai): 4,000 t/a per phase as four 1,000 t/a lines, EIA approved, operation not evidenced [20] | Sourced |
| Operating hours | 7,200 h/a, four shifts | [8, §1.1.7] |

**Free base ↔ dihydrochloride.** 326.05 / 253.13 = 1.288, so 1 t of free base is 1.288 t of salt and 1 t of salt
holds 776.4 kg of free base (*Calculated*). The patent's diazo value of 77.8 % therefore equals 100.2 % of the
theoretical free-base content of the dry salt, 77.64 % (*Calculated*) — the dry salt in that example is
essentially pure, and the 6–8 % moisture is separate from the assay.

**Why the salt and not the free base.** The commercial form is the dihydrochloride, because it is the more stable
of the two [11, §5.2.1], and only the salt is thought to be on the market at all [2, p. 1]; the rearrangement
delivers a mineral-acid salt anyway [1, Abstract]. The free base would need an extra alkaline liberation,
filtration and drying step and is not modelled.

### The title compound, benzidine, and the other derivatives

| Compound | Status in this brief | Reason |
|---|---|---|
| **Benzidine** (92-87-5) and its salts | **Out of scope** | EU: production, manufacture and use at work prohibited above 0.1 % w/w [13, Annex III]; placing on the market above 0.1 % also restricted [14, entry 13]. A derogation exists for production and earliest possible use *as an intermediate in a single closed system*, by individual authorisation [13, Art. 9(2)] — a licensing decision, not something a published reference design can assume |
| **3,3'-Dichlorobenzidine** (91-94-1) and its dihydrochloride | **Reference product** | Still produced and traded (see the commercial evidence above); it is the parent of the diarylide yellow pigments |
| **o-Tolidine** (3,3'-dimethylbenzidine, 119-93-7) | Out of scope, same flowsheet | Made from o-nitrotoluene by the same alkaline reduction (zinc dust, electrolytic or catalytic) and acid rearrangement [15, §1.6]; no library producer of o-nitrotoluene |
| **o-Dianisidine** (3,3'-dimethoxybenzidine, 119-90-4) | Out of scope | Same sequence from o-nitroanisole; no library producer |
| Tetrachlorobenzidine, benzidine carboxylic and sulfonic acids, tetraaminodiphenyl | Out of scope | No open process source found |

DCB is itself a restricted aromatic amine: it is listed among the amines whose release from azo colourants is
restricted in the EU [14, Appendix 8 No. 10], it is a US "13 carcinogens" substance [12], and NTP lists it and its
dihydrochloride as reasonably anticipated to be human carcinogens [2, p. 1]. **Being modellable is not being
permissible**: any real project needs its own legal review in its own jurisdiction.

## Routes: what was run, and at what scale

All routes share the same two reactions: alkaline reduction of ONCB to 2,2'-dichlorohydrazobenzene (DHB), then
acid-catalysed benzidine rearrangement of DHB to DCB, isolated as a salt.

| Reduction route | What the sources show | What was actually run | Decision |
|---|---|---|---|
| **Catalytic hydrogenation**, noble metal + quinone co-catalyst, aqueous caustic + aromatic solvent | 84 % DHB and 10 % o-chloroaniline on ONCB, 60 °C, 3→6 bar, 5 h, catalyst reused ≥ 10 times, dechlorination ≤ 4 % with Pd, ≤ 1.7 % with Pt and ≤ 0.7 % with sulfited Pt [3, Examples 1–3, col. 3, l. 36 to col. 4, l. 68] | **Laboratory**: 2 L autoclave, 630 g ONCB [3, col. 3, ll. 38–52]. **Pilot**: a 1,100 lb-ONCB batch (about 500 kg), 20 h at 65–70 °C and about 33 psia (2.3 bar(a)), repeated over several runs [4, Example 2, col. 3, l. 43 to col. 4, l. 14]. **Commercial**: the route implied by the hydrogen supply at the operating Taizhou site, 1,000 Nm³/h [10]. **Planned**: the Yantai project includes a hydrogen supply station [20, p. 1] | **Reference** |
| Hydrogenation with a hydrogen-donating solvent (tetralin) | 91.5 % DHB, 7.5 % o-chloroaniline, 0.8 % dechlorination, 5 h; hydrogen draw falls to about theory from the second batch, against 1.5 × theory without the donor solvent [6, col. 6, ll. 22–52; col. 7, ll. 1–59] | Laboratory: 1 L autoclave, 315 g ONCB [6, col. 7, ll. 2–15] | Variant worth a sensitivity case |
| Hydrogenation over a base-metal (nickel) catalyst | 70–80 % DHB, 40–50 °C, 0.6 MPa, 10–15 h; catalyst reused > 20 times [5, Examples 1–2] | Laboratory: 1 L batch and a 3 × 1 L cascade [5, Examples 1–2] | Not selected: lower yield |
| **Zinc dust with caustic soda** | Named as *the* commercial route by a US agency profile, which attributes the statement to the encyclopedia record of #868; the hydrazo compound is then rearranged with dilute HCl or H₂SO₄ [11, §5.2.1]. Named as a main industrial method in China [5, §Background] | **OPEN** — no open flowsheet, no stoichiometric or sludge data found | Not selected; see below |
| Formaldehyde–hydrazine hydrate | Named as a main industrial method in China, dominant there around 2004 together with zinc [5, §Background] | **OPEN** | Not selected |
| Electrochemical reduction | **OPEN** — only secondary indications of laboratory work were found; no primary source was read for this brief | **OPEN** | Not selected |

**Why not zinc, although a profile calls it the commercial route.** The zinc route consumes zinc dust
stoichiometrically and produces a zinc hydroxide/oxide sludge that must be worked up or returned to a zinc
producer. We found **no open source with the zinc charge, the caustic strength, the sludge quantity or its zinc
content**, so a Tier 2 balance cannot be written for it. The hydrogenation route has a complete, citable chain of
*demonstrations*: charge, temperature, pressure, time, yield, by-product split and dechlorination [3, 4, 6], and
a rearrangement example with acid strength, residence time and overall yield [1]. It also has *commercial*
corroboration of a different kind from the Taizhou EIA report — an approved capacity, a produced tonnage and a
co-product registration [10]. The Yantai EIA approval adds only planned capacity and planned abatement [20]. Neither
document gives us consumption figures, and the one consumption table we have [8, Table 2-6] belongs to a
feasibility study, not to an operating plant. **A patent example is not commercial evidence, an approval is not
operation, and neither is a balance.**

*Calculated* cross-check of the pilot batch [4, Example 2]: 1,100 lb of ONCB is 3.167 kmol, whose theory is 884 lb
of DHB; the 696–731 lb obtained per run, averaging about 715 lb, is therefore about **81 % of theory**, and the
60.5 lb of o-chloroaniline about 6.8 % — the same range as the 84 % and 10 % of the laboratory example [3].

### Rearrangement and isolation

| Option | Conditions | Yield | Source |
|---|---|---|---|
| **Sulfuric acid, continuous cascade, then HCl precipitation** | DHB in solvent naphtha; 62 % H₂SO₄, 6.1 mol per mol DHB; 36–40 °C; 60 min total residence over 3 stirred reactors; dilution to 40 % H₂SO₄, heat to 90–95 °C, phase split, 30 % HCl at 95–110 °C, cool to 30–35 °C, filter, wash to sulfate-free | ≥ 80 % on ONCB; 88–89 % on DHB | [1, Example, col. 4, l. 21 to col. 5, l. 9] |
| Same without the ether-sulfate surfactant | 88 % conversion after reactor 1, 97 % after reactor 2, complete after reactor 3, but the crystal habit flips to microcrystals within 15–20 h and the lines block | — | [1, col. 3, ll. 42–58] |
| Hydrochloric acid rearrangement of the isolated DHB | 24–26 % HCl, 0–40 °C, 6 h; crude at 95 % purity, then neutralise, redissolve in 5 % HCl at 85–95 °C and re-precipitate with 31 % HCl | Claims > 90 % overall | [16] |
| HCl gas into the organic DHB solution | Salt crystallises out of the solvent; low-viscosity suspension claimed | Claims > 95 % | [17] |

The continuous sulfuric-acid cascade [1] is selected because it is the only option whose example gives feed rates,
residence time, acid strength and a yield on both bases, and because the surfactant/viscosity finding
[1, col. 3, ll. 42–58] is a real operability constraint a design has to answer. All four are patent disclosures;
none is backed by an operating record.

## Reference case, feed to product outlet

1. **Hydrogenation (semi-batch, three-phase).** ONCB, 16–25 % caustic soda, aromatic solvent (solvent naphtha,
   toluene or xylene), hydroxy-anthraquinone co-catalyst at about 0.004 kg per kg ONCB
   [3, col. 2, ll. 25–29], emulsifier, and Pd/C or sulfited Pt/C at a nitro-compound-to-metal weight ratio near
   2,500:1 [3, col. 2, ll. 36–41]. 60 °C, hydrogen raised from 3 to 6 bar, about 5 h to the end of hydrogen uptake
   [3, col. 3, l. 36 to col. 4, l. 18]. Caustic is charged so that the reaction water dilutes it from 16–25 % to
   10–15 % [3, col. 2, ll. 42–45]. Reaction heat: **OPEN**.
2. **Catalyst filtration at 80 °C under nitrogen**, catalyst returned to the next batch, reused ≥ 10 times
   [3, col. 3, ll. 14–17; col. 3, ll. 60–62].
3. **Phase split**; the organic phase holds DHB and o-chloroaniline [3, col. 3, ll. 18–27].
4. **Acid wash of the organic phase** with 5 % hydrochloric acid, which takes out the o-chloroaniline
   [3, col. 3, ll. 22–24; col. 3, l. 67 to col. 4, l. 2]. At the Taizhou site this amine is an approved
   co-product [10, Table 3.1-1].
5. **Rearrangement**, as the table above: 62 % H₂SO₄, 6.1 mol/mol DHB, 36–40 °C, 60 min
   [1, col. 3, ll. 30–34; col. 4, ll. 21–40].
6. **Dilution to 40 % H₂SO₄ and heating to 90–95 °C** until everything dissolves, then solvent separation; the
   solvent is redistilled and reused [1, col. 2, l. 67 to col. 3, l. 2; col. 4, ll. 53–57].
7. **Salt precipitation** with about 30 % HCl at 95–110 °C, 1.5–2.5 times the stoichiometric amount, cooling to
   30–35 °C, filtration, HCl wash until sulfate-free [1, col. 3, ll. 3–13; claims 9–12, col. 5, l. 55 to col. 6,
   l. 11].
8. **Decolourising carbon** is used in the design basis, 0.189 t per t of product, and leaves as a hazardous
   waste [8, Table 2-6; §6.2.2].
9. **Spent acid work-up**: the patent points to conventional acid reconcentration and reuse
   [1, col. 3, ll. 25–27; col. 5, ll. 3–5]. The design basis buys 50 kg of 98 % H₂SO₄ per tonne
   [8, Table 2-6], which only makes sense with reconcentration.
10. **Waste gas**: the abatement planned for the Yantai project, as its EIA approval sets it out, would send the
    toluene-rich vent through membrane separation, three-stage caustic scrubbing and an RTO followed by carbon
    injection, bag filter, SCR and a final caustic wash; the workshop's acid vent through two-stage caustic
    scrubbing; and the dust vent through a bag filter [20, pp. 3–4]. No operating record of this train was found.
11. **Waste water**: the same project plans Fenton oxidation plus triple-effect evaporation of the high-salt
    stream [20, pp. 5–6], likewise not evidenced in operation.
    The design basis reports the DCB workshop effluent at COD ≈ 10,000 mg/L and ammonia-N ≈ 6,800 mg/L, 88 m³/d,
    treated physico-chemically and then biologically [8, Table 4-1].

## Screening balance

Everything below is **per tonne of dry DCB·2HCl**. Reagents that arrive as solutions are split into the active
compound and its water, because that water is a real stream: the tank farm proposed for the Yantai project is for 32 %
liquid caustic and 30 % hydrochloric acid [9], and the design basis buys 30 % liquid caustic, 98 % sulfuric acid and
30 % hydrochloric acid [8, Table 2-6].

### Theoretical minimum

2 C₆H₄ClNO₂ + 5 H₂ → C₁₂H₁₀Cl₂N₂(hydrazo) + 4 H₂O, then an intramolecular rearrangement (no mass change), then
salt formation with 2 HCl. Per tonne of **free base** (*Calculated*): 1,244.8 kg ONCB, 39.8 kg H₂, 284.7 kg water
out. Per tonne of **dry dihydrochloride** (*Calculated*): **966.4 kg ONCB, 30.9 kg H₂, 223.6 kg HCl in, 221.0 kg
water out**; in 1,220.9 kg, out 1,221.0 kg (rounding).

### At the sourced yield

The 30,000 t/a design basis consumes 1.150 t of ONCB per tonne of salt and states a synthesis yield of 84 % on
ONCB [8, Table 2-6; §2.3.2, part B]. That is consistent: 966.4 / 0.84 = 1,150.5 kg (*Calculated*). The patent route
reports ≥ 80 % on ONCB for the rearrangement stage counted back to the nitro compound
[1, col. 4, ll. 64–67], the pilot batch about 81 % for the reduction stage alone (*Calculated*, above), and a
university technology offer 70 % overall [7], so 84 % is at the optimistic end of what the open sources support.
Whether the 84 % is assay-corrected is not stated; its own arithmetic treats the product as pure dry salt, so
**treat it as gross on a dry basis**. The patent's own yield is "of theory", with the product's diazo value quoted
separately [1, col. 4, l. 64 to col. 5, l. 2], so that one is effectively assay-backed.

| In, per t of dry salt | kg | Source |
|---|---:|---|
| 2-Chloronitrobenzene | 1,150.5 | [8, Table 2-6]; *Calculated* check above |
| Hydrogen | 40.0 | [8, Table 2-6] — 1.29 × the stoichiometric 30.9 (*Calculated*) |
| Caustic soda, as 100 % | 213.9 | [8, Table 2-6]: 171 flake (taken as 100 %, **ASSUMED**) + 0.30 × 143 liquid |
| Water with the 30 % liquid caustic | 100.1 | *Calculated* from the same line |
| Sulfuric acid, as 100 % (make-up) | 49.0 | [8, Table 2-6]: 0.98 × 50 |
| Water with the 98 % sulfuric acid | 1.0 | *Calculated* from the same line |
| Hydrogen chloride, as 100 % | 440.7 | [8, Table 2-6]: 0.30 × 1,469 |
| Water with the 30 % hydrochloric acid | 1,028.3 | *Calculated* from the same line |
| Toluene (make-up) | 50 | [8, Table 2-6] |
| Activated carbon | 189 | [8, Table 2-6] |
| Nitrogen | 73 | [8, Table 2-6] |
| Process water | 4,000 | [8, Table 2-6] |
| **Total in** | **7,335.5** | |

| Out, per t of dry salt | kg | Source |
|---|---:|---|
| DCB·2HCl, dry | 1,000 | basis |
| Moisture in the filter cake (7 % **ASSUMED**, 6–8 % in the example) | 75 | [1, col. 4, l. 68]; *Calculated* |
| o-Chloroaniline, sold | 97.2 | [10, Table 3.1-1]: 486 t/a registered against 5,000 t/a DCB; the 2022 output ratio is 110.8 kg/t (*Calculated* from [10, Table 3.1-3]) |
| Reaction water | 248.5 | *Calculated*: 221.0 on the product path + 27.5 on the o-chloroaniline path |
| Spent decolourising carbon (dry basis **ASSUMED**) | 189 | [8, §6.2.2] |
| Nitrogen vent | 73 | inlet nitrogen leaves |
| Toluene, to vent treatment or effluent | 50 | make-up implies an equal loss |
| **Accounted out** | **1,732.7** | |
| **Residual, not accounted** | **5,602.8** | **OPEN** |

**The residual is not fitted to zero and is not small.** It is the spent acid, the neutralisation salt and the
water: 4,000 kg/t of process water plus 1,129.4 kg/t that arrives with the aqueous caustic and acids is already
5,129.4 kg/t, and 312.5 kg/t of sodium chloride would form if all the caustic ended up neutralised (*Calculated*).
Two sourced anchors bracket the aqueous effluent and are **an order of magnitude apart**: 7 t/t at 32–40 % H₂SO₄
and 3–4 % HCl in a university technology offer sized for 100–300 t/a [7], and 88 m³/d from a 30,000 t/a workshop
[8, Table 4-1], which is about 0.9 t/t at 7,200 h/a (*Calculated*). Settling this is the first Tier 2 task.

### Acid and hydrogen inventories

- **Rearrangement acid.** 6.1 mol H₂SO₄ per mol DHB [1, col. 3, ll. 30–34; claim 5, col. 5, ll. 39–41 gives the
  6–7 mol range]. The acid is charged on the **DHB fed**, not on the salt made, so the yield of the step has to be
  carried: at the patent's own 88–89 % on DHB [1, col. 4, ll. 64–67], one tonne of dry salt (3.067 kmol) needs
  3.45–3.49 kmol of DHB and therefore **about 2,070 kg of H₂SO₄ per tonne of dry salt** (2,060–2,085 kg over the
  yield range, *Calculated*). At 100 % rearrangement it would be 1,835 kg/t (*Calculated*) — that figure is
  theoretical and is not the inventory a plant would circulate. Against 49 kg/t of make-up [8], the acid loop
  turns over about 42 times per pass of product; the reconcentration duty, not the acid purchase, is what matters.
- **Precipitation acid.** 1.5–2.5 × stoichiometric HCl [1, claim 10, col. 5, ll. 59–62] is 335–559 kg/t
  (*Calculated*). The design basis's 440.7 kg/t [8] sits inside that band — an independent cross-check of two
  unrelated sources.
- **Hydrogen.** The design basis's 40 kg/t against the 30.9 kg/t floor (*Calculated*) is consistent with the
  by-product spectrum: o-chloroaniline takes 3 H₂ per mol (4.6 kg/t at 97.2 kg of amine, *Calculated*),
  dechlorination and solvent hydrogenation take the rest. One patent reports the hydrogen draw falling to about
  theory from the second batch when a hydrogen-donating solvent is used, against 1.5 × theory without it
  [6, col. 6, ll. 44–52]. The Taizhou site's own hydrogen unit cannot be used as a check: it serves the whole
  works, and its 3.17 million m³ of 2022 output [10, Table 3.1-3] would be 3,600 Nm³ per tonne of DCB if it were
  all attributed to this product, about eight times the design basis (*Calculated*).

### By-products

| Stream | Quantity per t of dry salt | Source |
|---|---|---|
| o-Chloroaniline | 97.2 kg registered, 110.8 kg on the 2022 output ratio, sold; patent examples give 6.8–10.8 % of theory on ONCB | [10]; [3, Example 1]; [4, Example 2]; [6, col. 7, ll. 37–54] |
| Aniline from dechlorination | ≤ 4 % of theory on ONCB with Pd, ≤ 1.7 % with Pt, ≤ 0.7 % with sulfited Pt, ≈ 0.8 % with the tetralin solvent | [3, col. 2, ll. 3–14; Examples 1–3]; [6, col. 7, ll. 37–44] |
| Chloride released by dechlorination | **OPEN** as a quantity; it is titrated in the aqueous phase in the patents and raises the caustic demand | [3, col. 4, ll. 15–18] |
| Rearrangement isomers and disproportionation products (diphenyline, monocyclic amines) | **OPEN**; the patent only states that they rise with reaction time and viscosity | [1, col. 1, ll. 26–35] |
| Unidentified organic loss | 51.5 kg, from the design basis's own "impurity loss" line | [8, Table 2-7] |
| Spent Pd or Pt catalyst and spent carbon | Catalyst: **OPEN** (0.15 kg/t of palladium chloride appears as a cost line [8, Table 12-7]); carbon 189 kg | [8] |
| Spent acid and salts | **OPEN**, see the residual above | — |

*Calculated* residual check: at 1,150.5 kg ONCB fed, 7.302 kmol, the product takes 6.134 kmol and
o-chloroaniline 0.762 kmol, leaving 0.406 kmol — 64.0 kg as ONCB — for isomers, dechlorinated products and tar.
That is the same order as the design basis's own 51.5 kg/t impurity loss [8, Table 2-7], from a different table.

**The published balance table does not close as we read it, and it contradicts its own consumption table.** Its
total row reads 39,618 t/a on both sides, which is what its three output lines sum to, while its five input lines
sum to 50,198 t/a (*Calculated* from [8, Table 2-7]); hydrogen, water, carbon and nitrogen are missing from the
input side altogether. On a 100 % basis it gives 142.6 kg/t of caustic soda, 32.7 kg/t of sulfuric acid and
298 kg/t of hydrogen chloride against the 213.9, 49.0 and 440.7 kg/t that follow from the consumption table —
up to 50 % apart (*Calculated* from [8, Tables 2-6 and 2-7]). Its hydrochloric acid in (8,940 t/a as 100 %) and
hydrogen chloride out (8,074 t/a) also cannot both be right: the difference, 866 t/a, is an eighth of the
6,708 t/a bound in 30,000 t/a of salt (*Calculated*). We use its per-tonne consumption table, not its balance
table, and say so.

### Utilities

| Item | Per t of dry salt | Status |
|---|---|---|
| Electricity | 500 kWh | [8, §9.5.2] |
| Coal | 1 t | [8, §9.5.2] — implausibly high for this duty; the same table's own total (490.62 kgce) contradicts its line items (*Calculated*: 61.45 + 714 + 0.77 = 776 kgce). **Treat as unresolved** |
| Fresh water | 5 t | [8, §9.5.2] |
| Steam, cooling water, nitrogen, refrigeration | **OPEN** | — |
| Heat of reduction and of rearrangement | **OPEN** | No open value found |

## Library links

| Need | Library entry | Note |
|---|---|---|
| 2-Chloronitrobenzene | [`chloronitrobenzenes-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chloronitrobenzenes-1/DESIGN.md) | Co-product stream OCNP, **99.2 wt% ortho**, 0.7 % para, 0.1 % dinitro, molten, 1.52 t/h [L1]. That meets the ≥ 99 % feed grade the technology offer names [7]. 1.52 t/h is about 11 kt/a at 7,200 h/a, enough for roughly 9.5 kt/a of dry DCB salt (*Calculated*) |
| Hydrogen | `hydrogen-1`, `hydrogen-pem-electrolysis-1` | The Taizhou project pairs its DCB line with a 1,000 Nm³/h hydrogen unit [10] |
| Caustic soda | `chlor-alkali-1` | 213.9 kg/t as 100 %: 171 kg as flake and 42.9 kg in a 30 % solution [8], against 32 % in the tanks proposed at Yantai [9]. The library entry delivers 50 wt% caustic, so neither form matches exactly; 100.1 kg/t of water comes with the liquid part |
| Hydrochloric acid | `hydrogen-chloride-1` (33 wt%), `chlorinated-residue-incineration-1` (30 wt%) | 440.7 kg/t as 100 %; the 30 wt% grade of the second entry is the strength used in the patent [1] and the feasibility study [8] and proposed for the Yantai tanks [9] |
| Sulfuric acid | `sulfuric-acid-1` | 98.5 wt%; 49 kg/t make-up, the ≈ 2.1 t/t loop is internal |
| **Aromatic solvent** (toluene, xylenes, solvent naphtha) | `btx-1`, also `p-xylene-1` and `toluene-disproportionation-1` for xylenes | `btx-1` delivers toluene at 99.88 wt% and mixed xylenes (C8 aromatics with ethylbenzene) at 99.86 wt%; "Solvent Naphtha" is an m-xylene/ethylbenzene mixture [1, col. 2, ll. 59–63], so the mixed-xylenes stream is the closest library match. 50 kg/t of make-up |
| **Decolourising carbon** | `activated-carbon-1` | A library producer exists, but it makes **granular** carbon from hard coal; the 189 kg/t here is a powdered decolourising grade, so the grade, not the existence of a producer, is the gap |
| Nitrogen | `asu-1` | 73 kg/t of inerting and blanketing gas |
| **Co-catalyst** (hydroxy-anthraquinone) | `anthraquinone-1` for the parent only | The library makes 9,10-anthraquinone, not the hydroxy derivative the reduction needs; the derivative has no producer |
| **Pd/C or Pt/C catalyst** | **none** | No library producer of a supported noble-metal catalyst |
| Residue incineration | `chlorinated-residue-incineration-1` | Candidate outlet for tars and spent solvent |

**Scope separation.** This brief stops at the isolated salt. Diazotisation and coupling to diarylide pigments
belongs to #1209, azo dyes to #863, and the chloronitrobenzene plant to #1525. The o-chloroaniline co-product
connects to the aniline family but is not a reason to widen the boundary.

## Hazards

**No assurance is made that this process is safe.** The sources show these points, which a Tier 2 entry would have
to address with its own HAZOP:

- **Carcinogenicity of the product.** US federal rules treat 3,3'-dichlorobenzidine and its salts as a regulated
  carcinogen: § 1910.1007 refers them to the 13-carcinogens standard, which exempts solid or liquid mixtures
  containing *less than* 1.0 % by weight or volume and therefore applies **at 1.0 % and above**
  [12, §1910.1003(a)(2)(ii)]; benzidine, by contrast, carries a 0.1 % threshold in the same paragraph
  [12, §1910.1003(a)(2)(i)]. Work happens in closed systems, isolated systems or regulated areas, and employees
  must wash on each exit and shower after the last exit of the day [12, §1910.1003(c)–(d)]. NTP lists both the
  base and the dihydrochloride as reasonably anticipated to be human carcinogens [2, p. 1]. Benzidine-based
  substances are also subject to a US significant-new-use rule [18].
- **Benzidine as an impurity and a photodegradation product.** DCB dechlorinates to monochlorobenzidine and
  benzidine on photolysis in water, with a half-life under 10 minutes in sunlight [19, §2.3.1]. Dechlorination
  also happens in the reactor [3]. An effluent and product specification therefore has to look for benzidine
  itself, which carries the 0.1 % EU prohibition threshold [13].
- **Exothermic reduction with a flammable solvent.** Hydrogen at up to 6 bar in a hot aromatic solvent over a
  noble-metal catalyst [3], with the catalyst filtered hot under nitrogen and reused — pyrophoric handling.
- **Unstable intermediates.** The reduction passes through azoxy and azo stages; the co-catalyst's purpose is to
  push them through to the hydrazo compound, and without it the reduction stalls at the azoxy stage until the
  temperature is raised [3, col. 4, ll. 19–34]. Hydrazo compounds oxidise in air.
- **Operability.** The rearrangement suspension can set solid: in continuous operation without the surfactant the
  crystal habit changes within 15–20 h and the lines block completely [1, col. 3, ll. 42–58].
- **Waste destruction.** For wastes bearing this compound, US practice names wet air oxidation, chemical or
  electrolytic oxidation, carbon adsorption and incineration for waste water, and **incineration only** for
  non-waste-water [11, §5.2.4].
- **Effluent load.** COD ≈ 10,000 mg/L and ammonia-N ≈ 6,800 mg/L from the DCB workshop in the design basis
  [8, Table 4-1]. The Yantai project plans Fenton oxidation plus triple-effect evaporation for its high-salt
  water and an RTO for its organic vents [20, pp. 3–6]; these are approved plans, not demonstrated performance. The
  Taizhou EIA report applies an explicit 0.1 ng TEQ/m³ dioxin limit to the off-gas of the Taizhou site's own RTO
  [10, Table 2.3-7].

## Open points

1. **The aqueous residual**: 7 t/t [7] versus about 0.9 t/t [8] of acidic effluent. Without this the balance has a
   5.6 t/t hole.
2. **Spent sulfuric acid**: reconcentrated and recycled, or neutralised and discarded? The answer moves both the
   utility and the waste inventory by more than a tonne per tonne.
3. **Reaction heats** of the reduction and the rearrangement, and the reactor cooling duty at 60 °C and 36–40 °C.
4. **Caustic stoichiometry**: what the reduction's caustic is actually spent on is **OPEN**. The one sourced
   statement is that it is charged at 16–25 % so that the reaction water dilutes it to 10–15 % by the end of the
   batch [3, col. 2, ll. 42–45] — a concentration window, which says nothing about how much alkali is consumed or
   recovered. The 213.9 kg/t consumption has not been split into reaction, dechlorination
   neutralisation and final neutralisation, and the design basis's own balance table says 142.6 kg/t instead.
5. **Catalyst**: metal loading, loss per batch, number of reuses in a plant (as opposed to ≥ 10 in the laboratory
   [3]) and the regeneration route.
6. **Decolourising carbon at 189 kg/t** — is this real plant practice or a conservative design figure? Its grade
   is also not the granular grade the library makes.
7. **Isomer and tar split** of the rearrangement, which the sources leave qualitative.
8. **Solvent inventory and loss**: 50 kg/t of make-up [8] against a large circulating solvent load.
9. **Utilities**: the coal figure is internally inconsistent in its own source; steam, cooling water and nitrogen
   are unsourced.
10. **The zinc and formaldehyde–hydrazine routes** have no open flowsheet at all, although one agency profile
    still calls zinc the commercial route [11] — on the authority of the encyclopedia record of #868.
11. **No consumption figures from an operating plant.** Everything per-tonne here comes from one feasibility
    study. From the Taizhou EIA report we have capacity and output [10], and from the Yantai EIA approval only
    planned capacity and abatement [20]; neither gives us inputs.
12. **Status of the Yantai project**: its EIA is approved [20], but whether it has been built, holds a discharge
    permit or has passed its completion acceptance is **OPEN**.
13. **The cake**: whether the 6–8 % moisture of the patent example is what a plant ships, and whether the product
    is dried at all.

### What a Tier 2 entry would still need

A process ID and `coverage.yaml` entry; chemical records for ONCB, DHB, DCB, DCB·2HCl, o-chloroaniline and the
solvent; a flowsheet with the reduction, phase splits, amine wash, rearrangement cascade, dilution/dissolution,
solvent split, precipitation, filtration and wash; a closed component balance with the recycles torn (solvent,
acid, catalyst) and one declared basis, dry salt, with the cake moisture as a stream; a balance script for the
acid reconcentration and the vent treatment; an energy balance once the reaction heats exist; an LCI with the
catalyst and the spent carbon as real inputs, not traces; and a named review. Because of the carcinogen rules
[12, 13], a design review would also have to state the containment concept explicitly rather than treat it as an
add-on.

## Sources

Every source below was opened for this brief on 2026-12-29 unless another date is given. Facts are restated in our
own words; no third-party text, table or drawing is reproduced. The Ullmann chapter named in #868 was not used;
where an agency source restates it, that is said in the row.

**Reuse of US patents.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that the
text and drawings of a patent are typically not subject to copyright restrictions, apart from material under a
copyright notice as allowed by 37 CFR 1.71(d)–(e) and 1.84(s). No such notice was found in the patents listed
here. This concerns reuse of the text, not the right to practise the invention.

The numbers in brackets are labels, not a reading order: sources 16–18 appear in the second table below, and
source 20 was added last.

### Sources of numbers

| # | Source | Read | Reuse |
|---|---|---|---|
| 1 | Hoechst AG, [US 5,208,376 A, Process for the continuous preparation of 3,3'-dichlorobenzidine dihydrochloride](https://patents.google.com/patent/US5208376A/en), filed 1990-11-03 (DE priority 1989-11-09), granted 1993-05-04 | Abstract; background and viscosity col. 1, ll. 26–35; acid stoichiometry col. 2, ll. 64–66; dilution col. 2, l. 67 to col. 3, l. 2; precipitation col. 3, ll. 3–13; solvent and acid work-up col. 3, ll. 14–27; 62 %, 1 h and 6.1-fold col. 3, ll. 30–34; surfactant-free cascade col. 3, ll. 42–58; surfactant dose col. 4, ll. 10–19; Example col. 4, l. 21 to col. 5, l. 9 (throughputs ll. 31–37, dilution water l. 54, yields ll. 64–67, moisture l. 68, diazo value col. 5, ll. 1–2); claims 5 and 9–12, col. 5, l. 39 to col. 6, l. 11 | US patent, see above |
| 2 | NTP, [Report on Carcinogens profile: 3,3'-Dichlorobenzidine and Its Dihydrochloride](https://ntp.niehs.nih.gov/sites/default/files/ntp/roc/content/profiles/dichlorobenzidine.pdf), 15th edition, 2021 | pp. 1–2: listing, CAS numbers, and that only the dihydrochloride is believed to be commercially available | US government work |
| 3 | Hoechst AG, [US 4,217,307 A, Process for the preparation of 2,2'-dichloro-hydrazobenzene](https://patents.google.com/patent/US4217307A/en), filed 1978-07-25 (DE priority 1977-07-27), granted 1980-08-12 | Dechlorination col. 2, ll. 3–14; co-catalyst dose col. 2, ll. 25–29; metal ratio col. 2, ll. 36–41; caustic strength col. 2, ll. 42–45; temperature and pressure col. 2, ll. 59–63; catalyst recycle col. 3, ll. 14–17; phase split and amine wash col. 3, ll. 18–27; Example 1 col. 3, l. 36 to col. 4, l. 18; comparative example col. 4, ll. 19–34; Examples 2 and 3 col. 4, ll. 35–68 | US patent, see above |
| 4 | Sterling Drug Inc. (Werner, Prichett, Brenner), [US 3,156,724 A, Preparation of 2,2'-dichlorohydrazobenzene](https://patents.google.com/patent/US3156724A/en), filed 1962-10-25, granted 1964-11-10 | Alkali strength col. 2, ll. 25–33; temperature col. 2, ll. 54–57; pressure col. 2, ll. 58–65; reaction time col. 2, ll. 66–69; Example 1 col. 3, ll. 19–41; Example 2, the 1,100 lb batch, col. 3, l. 43 to col. 4, l. 7; run-to-run yields col. 4, ll. 11–14 | US patent, see above |
| 5 | Jiangsu Yangnong Chemical Group, [CN 1594286 A, Process for preparing 2,2'-dichloro-hydrazobenzene](https://patents.google.com/patent/CN1594286A/en), filed 2004-06-18, published 2005-03-16, in Chinese | Background section (industrial methods in China around 2004) and Examples 1–2 (nickel catalyst, cascade) | Patent; facts only. Machine translation read alongside the Chinese text |
| 6 | Toyo Ink Mfg Co Ltd, [US 5,808,154 A, Process for the production of an aromatic hydrazo compound](https://patents.google.com/patent/US5808154A/en), priority 1989-04-05, granted 1998-09-15 | Chlorine elimination col. 6, ll. 18–21; hydrogen balance of the donor solvent col. 6, ll. 22–52; Example 1 col. 7, ll. 1–45; comparative example 1 col. 7, ll. 46–59; Example 2 col. 7, l. 60 to col. 8, l. 4 | US patent, see above |
| 7 | Dalian University of Technology, Office of Science and Technology, [technology offer: 3,3'-dichlorobenzidine (DCB) by hydrogenation](https://scidep.dlut.edu.cn/info/1092/22416.htm), page dated 2019-12-05, in Chinese | Conditions (0.8 % Pd/C, < 100 °C, < 1.0 MPa, 10 h; rearrangement < 50 °C then 30 % HCl < 95 °C), 70 % overall yield, feed grades, 7 t/t of acidic effluent at 32–40 % H₂SO₄ and 3–4 % HCl, equipment list and 100 and 300 t/a investment figures. The page offers **laboratory results**, with pilot or production equipment lists available on request, so it is not a plant record | Public web page, read in the original. Single facts only, in our own words |
| 8 | Ningxia Lanfeng Fine Chemical Co., [feasibility study for a 75,000 t/a fine-chemicals project](https://pdf.dfcfw.com/pdf/H2_AN201203280005081598_1.pdf), filed 2012, in Chinese | §1.1.7 operating hours; §1.3.3 product specification; §2.3.2 with Table 2-6 (per-tonne consumption for 30,000 t/a of DCB salt), the 84 % synthesis-rate arithmetic and Table 2-7 (balance); §4.2 route and equipment; Table 4-1 effluent; §6.2.2 solid waste; §9.5.2 energy; Table 12-7 cost items. Printed section and table numbers | Public filing, read in the original. Facts only; its balance table is reported as inconsistent, not reproduced |
| 9 | Yantai Municipal Government, [notice of intended EIA approval for Shandong Xianqiao New Materials](https://www.yantai.gov.cn/art/2025/3/26/art_43294_3245690.html), 2025-03-26, in Chinese | **A proposal under public comment until 2025-04-01, neither a final approval nor evidence of operation**; the decision is source 20. Cited only for the proposed tank contents, which the decision does not list. Phases 1 and 2 each proposed with a DCB workshop of four 1,000 t/a lines, 4,000 t/a of salt per phase; hydrogen supply station and an on-site nitrogen plant among the utilities; tank farm with 3 × 300 m³ o-nitrochlorobenzene, toluene, 2 × 98 m³ 32 % liquid caustic and 3 × 98 m³ 30 % hydrochloric acid tanks; the vent treatment train (membrane separation, three-stage caustic wash, RTO with carbon injection, bag filter, SCR and a final caustic wash) and the two-stage caustic wash of the acid vents; Fenton oxidation plus triple-effect evaporation of the high-salt waste water | Public government notice, read in the original. Facts only |
| 10 | Taizhou Qianjin Chemical (a subsidiary of Zhejiang Hisun Pharmaceutical), [EIA report for a 2,000 t/a DB70 and 1,200 t/a No. 60 Red revamp](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3519/site/attach/0/db31791b2eee468ea93657b647518c51.pdf), undated report, 2022 output data, in Chinese | Table 3.1-1: 5,000 t/a DCB salt approved with 486 t/a o-chloroaniline and a 1,000 Nm³/h hydrogen unit. Table 3.1-3: 2022 output of 880.728 t DCB, 97.56 t o-chloroaniline and 3,173,941 m³ of hydrogen for the whole works. Table 2.3-7 air limits including dioxins; Table 3.4-2 hazardous waste | Public EIA document, read in the original. Facts only |
| 11 | ATSDR, [Toxicological Profile for 3,3'-Dichlorobenzidine](https://www.atsdr.cdc.gov/toxprofiles/tp108-c5.pdf), June 2022, Chapter 5, §§5.2.1–5.2.4 | Production, import and disposal: zinc-dust route, the dihydrochloride as the commercial form, the 2016 CDR aggregate of 1–10 million lb/a for the salt in 2012–2015 (manufacture or import, not separable; the named reporters import or are confidential), 2,618,639 kg imported in 2018 from India and China, and the waste-treatment technologies. **Its route statement is attributed there to the encyclopedia record of #868 and to a 1989 trade-association document**, so it is not independent of that record | US government work |
| 12 | [29 CFR 1910.1003](https://www.ecfr.gov/current/title-29/section-1910.1003) (13 carcinogens) with [29 CFR 1910.1007](https://www.ecfr.gov/current/title-29/section-1910.1007), current eCFR text read 2026-12-29 | §1910.1007 refers 3,3'-dichlorobenzidine and its salts to §1910.1003; §1910.1003(a)(2)(i)–(ii) the 0.1 % and 1.0 % mixture exemptions; (b) definitions of closed, isolated and open-vessel systems; (c)–(d) regulated areas, the closed/isolated-system categories, washing and showering, respirators and the ban on dry sweeping | US government work |
| 13 | [Directive 98/24/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:01998L0024-20240408), consolidated text of 2024-04-08 | Article 9 and Annex III: benzidine and its salts prohibited in production, manufacture and use at work above 0.1 % w/w, with the closed-system intermediate derogation under Art. 9(2) | EU law, read. Official text, facts cited |
| 14 | REACH Annex XVII as assimilated in the UK, [entries and appendices](https://www.legislation.gov.uk/eur/2006/1907/annex/XVII) | Entry 13 (benzidine and its salts, 0.1 % limit for placing on the market) and Appendix 8 No. 10 (3,3'-dichlorobenzidine in the azocolourant amine list) | Open Government Licence, read. **Point-in-time UK copy**; the current EU consolidated text was not reachable for this brief and should be checked before any compliance claim |
| 15 | IARC, [Some Aromatic Amines, Organic Dyes, and Related Exposures](https://www.ncbi.nlm.nih.gov/books/NBK385437/), Monographs Vol. 99, Lyon, 2010, §1.6 | How the diphenyl bases are made (three stages: reduction to the hydrazo compound, benzidine rearrangement, isolation; alkaline reduction with zinc dust, electrolytic or catalytic for o-tolidine), the dihydrochloride as the stable commercial form, and the EU high-production-volume listing of DCB·2HCl at 10–50 kt. **Its route statements are attributed there to the encyclopedia record of #868**, so they are not independent of it | Read. Facts only, in our own words |
| 19 | Health Canada and Environment Canada, [Priority Substances List assessment report: 3,3'-Dichlorobenzidine](https://www.canada.ca/content/dam/hc-sc/migration/hc-sc/ewh-semt/alt_formats/hecs-sesc/pdf/pubs/contaminants/psl1-lsp1/3-dichlorobenzidine/3-dichlorobenzidine-eng.pdf), 1993 | §2.1 identity and properties; §2.3.1 photodegradation to monochlorobenzidine and benzidine, half-life under 10 minutes in sunlight | Canadian government work |
| 20 | Yantai Municipal Bureau of Ecology and Environment, [EIA approval 烟环审〔2025〕13号 for phases 1 and 2 of the Shandong Xianqiao New Materials project](https://www.yantai.gov.cn/api-gateway/jpaas-web-server/front/document/file-download?fileUrl=/cms_files/jcms1/web1/site/attach/0/6d2465b8b1e1409bb6d1fa1aab4199fe.pdf), 2025-04-02, in Chinese; listed in the bureau's [notice of decisions](https://www.yantai.gov.cn/art/2025/4/2/art_43294_3247121.html) of the same date | pp. 1–2: one DCB workshop of four 1,000 t/a lines and 4,000 t/a of salt in each phase, hydrogen supply station, nitrogen plant; pp. 3–4: vent treatment; pp. 5–6: Fenton oxidation plus triple-effect evaporation; pp. 8–9: discharge-permit formalities still due before start-up, acceptance after completion, and renewed review if construction is decided more than five years after approval. **It approves the environmental assessment of a planned project; it does not show construction or operation**, and a web search on 2026-12-29 found no record of either | Public government decision, read in the original. Facts only |
| L1 | This library: `processes/chloronitrobenzenes-1/process/flowsheet.yaml` stream OCNP and `DESIGN.md`; the manifests of `btx-1`, `activated-carbon-1`, `asu-1`, `anthraquinone-1`, `chlor-alkali-1`, `hydrogen-chloride-1`, `sulfuric-acid-1` and `chlorinated-residue-incineration-1`, December 2026 | Feed grade and rate; the library producers named in [Library links](#library-links) | This repository, CC BY 4.0 |

### Sources of context and of options not selected

No number in the reference case, the screening balance or the utilities comes from these. The conditions and
yields quoted from 16 and 17 are those patents' own claims for rearrangement options that were **not** selected.

| # | Source | Read | Reuse |
|---|---|---|---|
| 16 | CN 101643423 A, *Method for preparing 3,3'-dichlorobenzidine hydrochloride by hydrochloric acid translocation*, individual applicant (Chinese-language title and applicant name not transliterated here), application CN 200810139123, filed 2008-08-08, published 2010-02-10, in Chinese; [Google Patents record](https://patents.google.com/patent/CN101643423A/en) | Description and its single example: acid strength 24–26 % HCl, 0–40 °C, 6 h, crude at 95 % purity, neutralisation, redissolution in 5 % HCl at 85–95 °C and re-precipitation with 31 % HCl. The **> 90 % yield is the abstract's claim**; the example itself reports only a charge, a purity and a product weight, no yield. Legal status on the Google Patents record: deemed withdrawn after publication (2012-04-25), so it is a disclosure and not a right. Read 2026-12-29 via machine translation alongside the Chinese text | Patent publication of CNIPA; single facts only, restated in our own words, no text, table or drawing reproduced. The machine translation was used for reading only and is not quoted |
| 17 | Ningxia Lanfeng Fine Chemical Co., CN 104610072 A, *Method for preparing 3,3'-dichlorobenzidine hydrochloride through rearrangement*, application CN 201510085736.8, filed 2015-02-17, published 2015-05-13, in Chinese; [Google Patents record](https://patents.google.com/patent/CN104610072A/en) | Abstract, background and stated effects: hydrogen chloride gas passed into the organic DHB solution, the salt crystallising out of the solvent, the low-viscosity suspension, and the applicant's own claims of about 98 % selectivity, > 99 % conversion and > 95 % overall yield. Legal status on the Google Patents record: deemed withdrawn after publication (2016-12-07). Same applicant as source 8, so the two are not independent. Read 2026-12-29 via machine translation alongside the Chinese text | Patent publication of CNIPA; single facts only, restated in our own words, no text, table or drawing reproduced. The machine translation was used for reading only and is not quoted |
| 18 | US EPA, [40 CFR 721.1660, Benzidine-based chemical substances](https://www.ecfr.gov/current/title-40/section-721.1660), TSCA significant new use rules, current eCFR text read 2026-12-29 | Paragraph (a) and Tables 1 and 2: that significant-new-use reporting applies to benzidine-based substances. No numeric value from this source is used in the brief | US government work, not subject to copyright in the United States; eCFR text is in the public domain |

**Not used as evidence:** the Ullmann chapter named in #868 (never opened; sources 11 and 15 restate it, which is
flagged above) and any value from a licensed property or LCI database.
